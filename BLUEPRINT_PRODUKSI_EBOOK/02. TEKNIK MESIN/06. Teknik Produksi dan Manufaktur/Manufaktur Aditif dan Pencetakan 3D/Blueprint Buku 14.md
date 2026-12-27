<h1>Blueprint Buku 14: Powder Bed Fusion Logam: SLS dan SLM</h1>

<ul>
<li><strong>Bidang:</strong> 02. TEKNIK MESIN</li>
<li><strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur</li>
<li><strong>Rumpun:</strong> Manufaktur Aditif dan Pencetakan 3D</li>
<li><strong>Nomor Buku:</strong> 14</li>
<li><strong>Judul Kerja:</strong> <em>Powder Bed Fusion Logam: SLS dan SLM</em></li>
<li><strong>Target Pembaca:</strong> Insinyur manufaktur aditif, desainer mekanikal (<em>DfAM</em>), operator mesin <em>SLM/SLS</em>, insinyur kualitas, serta manajer produksi yang menerapkan atau mengevaluasi proses <em>powder bed fusion</em>.</li>
<li><strong>Batas Cakupan:</strong> <em>Powder bed fusion</em> (PBF): <em>selective laser sintering</em> (SLS, polimer) dan <em>selective laser melting</em> (SLM, logam); parameter laser (<em>power</em>, <em>scan speed</em>, <em>hatch spacing</em>, <em>orientation</em>); sifat serbuk praktis (ukuran, bentuk, <em>flowability</em>) — produksi dan karakterisasi serbuk mendalam berada di rumpun Metalurgi Serbuk dan Material Maju (cabang Material dan Metalurgi); <em>post-processing</em> (<em>stress relief</em> dan <em>HIP</em> sekilas); aplikasi dan biaya. <strong>TIDAK</strong> membahas metalurgi serbuk dan produksi serbuk (milik rumpun Metalurgi Serbuk dan Material Maju), tidak membahas <em>heat treatment</em> penuh (milik rumpun Perlakuan Panas dan Pengerasan), dan tidak membahas DED serta <em>binder jetting</em> (milik Buku 15 di rumpun yang sama).</li>
<li><strong>Sumber Rujukan Utama (terverifikasi per Desember 2026):</strong>
  <ol>
    <li>ISO/ASTM 52900:2021 (dikonfirmasi 21 Agustus 2025), <em>Additive manufacturing — General principles — Fundamentals and vocabulary</em>.</li>
    <li>ISO/ASTM 52904:2024, <em>Additive manufacturing of metals — Process characteristics and performance — Metal powder bed fusion process to meet critical applications</em> (menggantikan edisi 2019).</li>
    <li>ISO/ASTM 52907:2019, <em>Additive manufacturing — Feedstock materials — Methods to characterize metal powders</em>.</li>
    <li>ISO/ASTM TS 52930:2021, <em>Additive manufacturing — Qualification principles — Installation, operation and performance (IQ/OQ/PQ) of PBF-LB equipment</em>.</li>
    <li>ISO 17295:2023, <em>Additive manufacturing — General principles — Part positioning, coordinates and orientation</em>.</li>
    <li>Literatur LPBF / Agrawal &amp; Thoma mengenai <em>Volumetric Energy Density</em> (<em>E_v = P/(v·h·t)</em>) dan klasifikasi cacat <em>lack of fusion</em>, <em>keyhole</em>, serta <em>balling</em>.</li>
  </ol>
</li>
<li><strong>Struktur:</strong> 18 bab, 91 subbab (variasi jumlah subbab per bab: 5–6). Setiap subbab memiliki Brief lengkap dengan 7 label wajib + 1 label opsional berurutan.</li>
</ul>

<h2>Daftar Bab Buku 14</h2>

<details>
<summary><h2>Bab 1: Peta Powder Bed Fusion (PBF): SLS Polimer vs SLM Logam</h2></summary>
<p><strong>Catatan:</strong> Menetapkan fondasi terminologi resmi ISO/ASTM 52900:2021 serta batas cakupan antara PBF polimer, PBF logam, dan proses aditif lain.</p>
  <details>
  <summary><h3>A. Definisi Resmi PBF dalam Tujuh Kategori Manufaktur Aditif</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Powder Bed Fusion (PBF) secara akurat sesuai klasifikasi ISO/ASTM 52900:2021.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme penggabungan material PBF dari enam kategori AM lain dan menegaskan batas cakupan Buku 14.</p>
  <h4>Poin bahasan</h4><p>PBF adalah proses AM di mana energi termal melebur secara selektif area tertentu di atas hamparan serbuk (<em>powder bed</em>); Kode resmi ISO/ASTM 52900:2021: PBF-LB/P (laser polimer/SLS) dan PBF-LB/M (laser logam/SLM/LPBF); Berbeda dari DED (serbuk disemprot saat dilelehkan) dan BJT (serbuk direkatkan <em>binder</em> cair) — keduanya milik <strong>Buku 15</strong>; Buku ini tidak membahas produksi/metalurgi serbuk maupun <em>heat treatment</em> penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>PBF = Powder Bed Fusion; PBF-LB/M = Laser Beam PBF untuk logam (SLM/DMLS); PBF-LB/P = Laser Beam PBF untuk polimer (SLS).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi wujud bahan baku awal (hamparan serbuk diam vs semprotan/filamen). 2) Pastikan sumber energi berupa termal terfokus (laser/berkas elektron). 3) Gunakan kode baku ISO/ASTM 52900:2021 pada dokumen teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen braket titanium berongga yang dicetak di atas hamparan serbuk dengan laser serat termasuk PBF-LB/M (1 dari 7 kategori AM = 14,3% klasifikasi). Latihan: sebutkan kode resmi ISO/ASTM 52900:2021 untuk proses SLM logam berbasis laser. (Kunci: PBF-LB/M). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas DED, <em>binder jetting</em> (milik <strong>Buku 15</strong>), maupun MEX/VPP (buku AM polimer terkait).</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk seluruh istilah baku di Bab 2 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan <em>Selective Laser Sintering</em> polimer (SLS) dengan <em>Selective Laser Melting</em> logam (SLM) seolah suhunya sama.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Mekanis SLS (Polimer) vs SLM (Logam)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan cara penyatuan partikel, suhu ruang cetak, kebutuhan <em>support</em>, dan tegangan sisa antara kedua proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara SLS dan SLM berdasarkan sifat termal, densitas target, dan beban struktur.</p>
  <h4>Poin bahasan</h4><p>SLS (polimer, misal PA12): bed dipanaskan dekat titik leleh; serbuk tak leleh bertindak sebagai <strong>penopang alami</strong> (sering tanpa <em>support</em>); SLM (logam, misal Ti-6Al-4V, SS316L): lebur penuh membentuk kolam leleh (<em>melt pool</em>) dengan pendinginan sangat cepat; SLM <strong>wajib</strong> memakai <em>support</em> logam untuk menahan distorsi termal dan menyalurkan panas (<em>heat sink</em>); Densitas relatif target: SLM struktural umumnya di atas 99,5%.</p>
  <h4>Definisi &amp; notasi</h4><p>T_bed = suhu hamparan serbuk [°C]; ρ_rel = densitas relatif terhadap logam padat [%]; <em>support</em> = struktur penjangkar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan kebutuhan mekanis komponen (fleksibel/ringan vs struktural logam). 2) Tentukan apakah rongga internal memerlukan pembuangan <em>support</em> logam. 3) Verifikasi ketersediaan gas inert (Argon/Nitrogen) untuk logam reaktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumah sensor PA12 dapat ditumpuk 3 dimensi di ruang SLS dengan utilisasi volume ruang 18% tanpa <em>support</em>, sedangkan impeler Inconel 718 di SLM wajib terjangkar ke <em>build plate</em> baja sehingga penumpukan 3D terbatas. Latihan: sebutkan dua fungsi utama <em>support</em> logam pada SLM. (Kunci: menahan distorsi termal dan bertindak sebagai <em>heat sink</em>). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup <em>electron beam</em> PBF (PBF-EB/M) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perbandingan parameter cetak Bab 3 dan dukungan <em>support</em> Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mendesain komponen logam SLM berongga tertutup dengan <em>overhang</em> datar sambil mengira serbuk bisa menahannya seperti SLS.</p>
  </details>
  <details>
  <summary><h3>C. Anatomi Mesin PBF-LB/M (SLM) Industri</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sub-sistem utama mesin cetak logam agar pembaca memahami sumber variasi kualitas cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan enam subsistem inti mesin SLM: laser &amp; optik, <em>recoater</em>, <em>build plate</em>, sistem serbuk, aliran gas inert, dan sensor.</p>
  <h4>Poin bahasan</h4><p>Sumber laser (serat Yb ~1.064–1.070 nm) &amp; cermin <em>galvanometer</em> (<em>galvo</em>) pengarah sinar; <em>Recoater blade/roller</em> yang meratakan lapisan tipis serbuk (t = 20–60 μm); <em>Build platform/plate</em> berpemanas yang menjadi jangkar termal selama cetak; Sirkulasi gas inert (Argon/Nitrogen) untuk mencegah oksidasi dan menyapu percikan/asap (<em>spatter/plume</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>λ = panjang gelombang laser [nm]; t = tebal lapisan (<em>layer thickness</em>) [μm]; O2_cham = kadar oksigen ruang [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi kebersihan jendela laser (<em>optical window</em>) sebelum mulai cetak. 2) Periksa kerataan dan kondisi <em>recoater blade</em>. 3) Pastikan kadar oksigen ruang turun di bawah ambang aman (< 0,1% atau sesuai paduan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang cetak dengan volume 0,25 m³ membutuhkan beberapa siklus <em>purging</em> gas Argon hingga kadar O2 turun dari 21% ke 0,05% (pengurangan faktor 420×). Latihan: berapa kali lipat pengurangan kadar oksigen dari 21% menjadi 0,1%? (Kunci: 210 kali). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan elektronik <em>driver galvo</em> internal mesin.</p>
  <h4>Keterkaitan</h4><p>Mendasari prosedur persiapan ruang cetak di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi bilah <em>recoater</em> yang sompel hingga memicu garis cacat di seluruh tinggi benda.</p>
  </details>
  <details>
  <summary><h3>D. Alur Kerja Produksi End-to-End PBF Logam</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tahapan digital (CAD/slice), cetak fisik, <em>post-processing</em>, hingga inspeksi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan tujuh tahap baku produksi komponen SLM sesuai ISO/ASTM 52904:2024.</p>
  <h4>Poin bahasan</h4><p>Tahap 1–2: Persiapan CAD/STL/orientasi + <em>support</em> + <em>slicing</em> &amp; parameter; Tahap 3–4: Persiapan serbuk/mesin (<em>sieving, purging</em>) → proses cetak lapis demi lapis; Tahap 5–6: <em>Depowdering</em> → <em>stress relief</em> sebelum potong dari <em>build plate</em> → pemotongan <em>support</em>; Tahap 7: <em>Post-processing</em> permukaan/<em>HIP</em> bila perlu → inspeksi mutu &amp; ketertelusuran.</p>
  <h4>Definisi &amp; notasi</h4><p>t_total = waktu siklus total [jam]; <em>depowdering</em> = pembersihan serbuk sisa; <em>stress relief</em> = pelepas tegangan termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Estimasi waktu tiap tahap secara terpisah (bukan waktu laser saja!). 2) Masukkan jadwal <em>stress relief</em> sebelum pemotongan kawat (<em>wire EDM</em>). 3) Catat lot serbuk dan log mesin pada <em>traveler</em> komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: waktu cetak laser sebuah braket hanya 14 jam, tetapi total waktu <em>end-to-end</em> (<em>setup</em> 3 jam + cetak 14 jam + <em>depowdering</em> 2 jam + <em>stress relief</em> 6 jam + EDM/lepas <em>support</em> 4 jam + inspeksi 3 jam) = 32 jam (porsi cetak laser hanya 43,8%!). Latihan: hitung porsi waktu cetak jika cetak 10 jam dan total siklus 25 jam. (Kunci: 40%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Rincian siklus <em>heat treatment</em> metalurgi dibahas di rumpun Perlakuan Panas dan Pengerasan.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka pemetaan biaya produksi di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjanjikan waktu kirim 1 hari hanya berdasarkan durasi cetak mesin di perangkat lunak <em>slicer</em>.</p>
  </details>
  <details>
  <summary><h3>E. Kapan PBF Layak Dipilih vs Pemesinan CNC atau Pengecoran</h3></summary>
  <p><strong>Catatan:</strong> Membantu insinyur memilih proses manufaktur paling ekonomis dan tepat secara teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kompleksitas geometri dan volume produksi sebagai penentu kelayakan SLM/SLS.</p>
  <h4>Poin bahasan</h4><p>SLM unggul pada geometri internal rumit (<em>conformal cooling</em>, <em>lattice</em>, <em>topology optimization</em>) dan integrasi banyak part jadi satu; CNC unggul pada komponen prismatik sederhana, permukaan presisi ketat, dan paduan murah; Pengecoran/<em>MIM</em> unggul pada volume produksi tinggi (ratusan hingga ribuan unit serupa); Gunakan kombinasi hibrida: cetak bentuk kompleks di SLM, lalu <em>finish machining</em> hanya pada permukaan kontak kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>N_breakeven = jumlah unit titik impas biaya [unit]; <em>buy-to-fly ratio</em> = rasio massa bahan awal terhadap massa akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi apakah fitur geometri mustahil dibuat dengan CNC 3–5 sumbu. 2) Bandingkan <em>buy-to-fly ratio</em>. 3) Bandingkan biaya per unit untuk target volume pesanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen dirgantara titanium dengan <em>buy-to-fly</em> CNC = 12:1 (12 kg bahan terbuang menjadi beram untuk 1 kg part) turun menjadi 1,5:1 dengan SLM — penghematan bahan baku mencapai 87,5%. Latihan: hitung persen pengurangan massa bahan awal jika <em>buy-to-fly</em> turun dari 8:1 menjadi 2:1. (Kunci: 75%). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan pemrograman CNC (cabang lain di Buku 73–82).</p>
  <h4>Keterkaitan</h4><p>Diteruskan pada analisis biaya dan studi kasus aplikasi di Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Mencetak kubus baja pejal berlubang lurus memakai SLM yang biayanya 10 kali lebih mahal daripada CNC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Dasar Kolam Leleh (Melt Pool) dan Cacat Internal</h2></summary>
<p><strong>Catatan:</strong> Memahami fenomena termal sangat cepat di bawah sinar laser untuk mencegah cacat porositas dan retak.</p>
  <details>
  <summary><h3>A. Interaksi Laser–Serbuk dan Pembentukan Kolam Leleh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perpindahan energi sangat lokal yang memanaskan partikel logam dari suhu ruang ke ribuan derajat dalam mikrodetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan penyerapan laser (<em>absorptivity</em>), konduksi, dan laju pendinginan terhadap bentuk kolam leleh.</p>
  <h4>Poin bahasan</h4><p>Logam memiliki <em>absorptivity</em> laser serat yang berbeda-beda (titanium/baja lebih mudah menyerap daripada tembaga/aluminium murni); Laju pendinginan SLM sangat ekstrem (10^5–10^7 K/s) menghasilkan struktur butir halus namun tegangan sisa tinggi; Aliran cairan di dalam kolam leleh dipengaruhi tegangan permukaan (<em>Marangoni flow</em>); Geometri kolam leleh (W lebar, D kedalaman) menentukan tumpang tindih antar-lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>W = lebar kolam leleh [μm]; D = kedalaman penetrasi [μm]; dT/dt = laju pendinginan [K/s]; A = absorptivity [desimal].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan penetrasi D lebih besar dari ketebalan lapisan t agar terjadi fusi antar-lapisan. 2) Periksa rasio aspek D/W agar tetap berada pada mode konduksi stabil (bukan <em>keyhole</em> liar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila tebal lapisan t = 30 μm, kedalaman kolam leleh D = 90 μm menghasilkan rasio penetrasi D/t = 3,0 (ikatan antar-lapisan kuat). Jika D hanya 25 μm (D/t = 0,83), lapisan tidak menyatu. Latihan: hitung rasio D/t jika D = 75 μm dan t = 30 μm. (Kunci: 2,5). (Sumber: Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Simulasi fisika kolam leleh CFD tiga dimensi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman parameter laser Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan parameter laser untuk baja tahan karat bisa disalin langsung ke paduan aluminium reflektif tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Cacat Lack of Fusion (LoF) Akibat Kurang Energi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali rongga tajam berisi serbuk tak meleleh yang sangat melemahkan kekuatan lelah (<em>fatigue</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis penyebab LoF dari tumpang tindih <em>hatch spacing</em> dan kedalaman penetrasi.</p>
  <h4>Poin bahasan</h4><p>Ciri mikroskopis LoF: bentuk tak beraturan, bersudut tajam, sering memuat partikel serbuk belum meleleh; Pemicu utama: daya laser terlalu rendah, kecepatan <em>scan</em> terlalu cepat, <em>hatch spacing</em> terlalu lebar, atau lapisan terlalu tebal; Sangat berbahaya terhadap beban lelah (<em>fatigue</em>) karena sudut tajam memicu konsentrasi tegangan; Solusi: naikkan daya P, turunkan kecepatan v, atau persempit jarak h.</p>
  <h4>Definisi &amp; notasi</h4><p>LoF = <em>lack of fusion</em>; h = jarak antar-lintasan (<em>hatch spacing</em>) [μm]; W = lebar <em>melt track</em> [μm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi syarat tumpang tindih: h < W (umumnya <em>overlap</em> 20–40%). 2) Periksa potongan melintang metalografi untuk mencari rongga memanjang horizontal antar-lapisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila lebar jejak leleh W = 120 μm dan dipakai h = 100 μm, maka <em>overlap</em> = (120 - 100) / 120 = 16,7% (terlalu tipis saat ada variasi lokal). Menurunkan h ke 85 μm memberi <em>overlap</em> 29,2%. Latihan: hitung persen <em>overlap</em> bila W = 100 μm dan h = 70 μm. (Kunci: 30%). (Sumber: Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Analisis metalografi fraktografi penuh dirujuk ke bidang Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas bawah <em>process window</em> di Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengejar kecepatan cetak maksimum dengan melebarkan h melebihi lebar kolam leleh W.</p>
  </details>
  <details>
  <summary><h3>C. Cacat Keyhole Porosity Akibat Energi Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Memahami mekanisme terperangkapnya gelembung uap logam saat energi laser terlalu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pori <em>keyhole</em> (bulat/halus di bagian bawah jejak) dari pori LoF (tajam).</p>
  <h4>Poin bahasan</h4><p>Daya/kepadatan energi berlebih mendidihkan permukaan logam dan menekan ke bawah membentuk lubang uap (<em>vapor depression</em>); Ketidakstabilan dinding lubang menyebabkan ujung bawah menutup mendadak dan memerangkap gelembung gas/uap; Pori <em>keyhole</em> umumnya berbentuk bulat atau tetes air di kedalaman <em>melt pool</em>; Solusi: turunkan daya P atau naikkan kecepatan <em>scan</em> v untuk keluar dari rezim <em>keyhole</em> dalam.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Keyhole</em>; <em>vapor depression</em>; D/W = rasio kedalaman terhadap lebar kolam leleh [tanpa dimensi].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa rasio D/W pada potongan melintang satu lintasan (<em>single track</em>). 2) Waspadai bila D/W > 0,8–1,0 karena berisiko menjebak pori uap. 3) Atur kembali daya dan kecepatan <em>scan</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kolam leleh dengan kedalaman D = 140 μm dan lebar W = 110 μm memiliki D/W = 1,27 (masuk rezim <em>keyhole</em> dalam dan rawan pori bulat). Menurunkan daya sehingga D = 80 μm dan W = 115 μm (D/W = 0,70) mengembalikan ke zona stabil. Latihan: bila D = 90 μm dan W = 120 μm, berapa rasio D/W? (Kunci: 0,75). (Sumber: Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan <em>ray-tracing</em> laser multipantulan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas atas <em>process window</em> di Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan bahwa menaikkan daya laser setinggi mungkin selalu membuat komponen makin padat.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena Balling dan Percikan (Spatter)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ketidakstabilan permukaan yang merusak kerataan lapisan dan memicu cacat berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis penyebab <em>balling</em> (kolam leleh pecah jadi butiran bulat) dan <em>spatter</em> (percikan logam cair).</p>
  <h4>Poin bahasan</h4><p><em>Balling</em> terjadi karena tegangan permukaan (<em>Plateau–Rayleigh instability</em>) pada jejak terlalu panjang/tipis dan kurang membasahi substrat; Butiran <em>balling</em> yang menonjol dapat membentur <em>recoater blade</em> pada lapisan berikutnya; <em>Spatter</em> adalah percikan partikel cair/panas akibat semburan uap yang jatuh kembali dan mengotori serbuk; Aliran gas inert laminar yang tepat sangat penting menyapu <em>spatter</em> keluar zona cetak.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Balling</em>; <em>spatter</em>; <em>plume</em> = awan asap/uap logam di atas kolam leleh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Amati rekaman kamera ruang cetak atau tanda goresan pada <em>recoater</em>. 2) Pastikan arah aliran gas menyapu berlawanan arah lintasan laser agar <em>plume</em> tidak menghalangi sinar. 3) Koreksi kecepatan <em>scan</em> bila lintasan tampak putus-putus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kecepatan <em>scan</em> dinaikkan dari 800 mm/s ke 1.800 mm/s pada daya tetap 200 W menyebabkan energi per satuan panjang turun dari 0,250 J/mm menjadi 0,111 J/mm (-55,6%), memicu <em>balling</em> parah. Latihan: hitung energi linear (P/v) bila P = 250 W dan v = 1.000 mm/s. (Kunci: 0,25 J/mm). (Sumber: Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Karakterisasi kimia oksidasi <em>spatter</em> berada pada rumpun Metalurgi Serbuk.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas gas inert (Bab 9) dengan cacat lapisan.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan jalur cetak melintasi asap <em>plume</em> sendiri sehingga daya laser efektif terhalang.</p>
  </details>
  <details>
  <summary><h3>E. Tegangan Sisa Termal, Warping, dan Delaminasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa komponen logam SLM dapat melengkung atau patah dari <em>build plate</em> selama pencetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme gradien suhu ekstrem (<em>Temperature Gradient Mechanism</em>) serta cara menguranginya.</p>
  <h4>Poin bahasan</h4><p>Lapisan atas yang baru meleleh menyusut saat mendingin sementara lapisan bawah dingin menahannya → timbul <strong>tegangan tarik</strong> di permukaan atas; Tegangan sisa menumpuk dari ratusan lapisan hingga sanggup membengkokkan pelat baja tebal atau memutus <em>support</em>; Strategi pengurangan: pemanasan awal <em>build plate</em> (preheat), strategi <em>scan</em> pulau (<em>chessboard</em>), orientasi optimal, dan <em>stress relief</em>; Hati-hati: memotong komponen dari pelat <strong>sebelum</strong> <em>stress relief</em> berisiko menyebabkan <em>warping</em> ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_res = tegangan sisa termal [MPa]; T_preheat = suhu pemanasan awal <em>build plate</em> [°C]; <em>warping</em> = pelengkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi area penampang luas solid yang rawan menarik ujung komponen ke atas. 2) Naikkan T_preheat sesuai batas mesin/paduan. 3) Wajib jalankan <em>stress relief</em> sebelum proses pemotongan <em>wire EDM</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen Ti-6Al-4V panjang 200 mm tanpa <em>stress relief</em> dapat melengkung di ujungnya hingga 2,5 mm saat dipotong dari pelat (deviasi 1,25% dari panjang), sedangkan setelah <em>stress relief</em> distorsi turun di bawah 0,2 mm. Latihan: hitung persen deviasi jika komponen 100 mm melengkung 0,5 mm. (Kunci: 0,5%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Rincian siklus pemanasan metalurgi <em>stress relief</em> berada pada rumpun Perlakuan Panas dan Pengerasan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke strategi <em>scan</em> (Bab 4) dan <em>post-processing</em> (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Langsung memotong bagian baja/titanium tebal dari <em>build plate</em> tanpa <em>stress relief</em> terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Parameter Laser Inti dan Volumetric Energy Density (VED)</h2></summary>
<p><strong>Catatan:</strong> Menguasai empat parameter utama proses SLM/LPBF serta batas kritis penggunaan rumus VED dalam merancang <em>process window</em>.</p>
  <details>
  <summary><h3>A. Empat Parameter Utama: Daya (P), Kecepatan (v), Hatch (h), Tebal Lapisan (t)</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran fisik dan rentang operasional umum keempat tombol kendali laser SLM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus <em>Volumetric Energy Density</em> (VED) dengan satuan baku konsisten.</p>
  <h4>Poin bahasan</h4><p>Rumus baku: E_v = P / (v × h × t) dalam satuan [J/mm³]; Satuan wajib: P dalam <strong>Watt (W = J/s)</strong>, v dalam <strong>mm/s</strong>, h dalam <strong>mm</strong>, t dalam <strong>mm</strong>; Rentang tipikal paduan umum: SS316L sering di ~50–90 J/mm³, Ti-6Al-4V ~45–75 J/mm³, AlSi10Mg ~35–65 J/mm³; Perhatian: nilai h dan t dari mesin lazim berunit μm — <strong>wajib dibagi 1.000</strong> ke mm!.</p>
  <h4>Definisi &amp; notasi</h4><p>E_v = Volumetric Energy Density [J/mm³]; P = daya laser [W]; v = kecepatan <em>scan</em> [mm/s]; h = <em>hatch spacing</em> [mm]; t = tebal lapisan [mm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Konversikan h dan t dari mikrometer ke milimeter. 2) Kalikan v × h × t untuk mendapat laju volume pindai [mm³/s]. 3) Bagi daya P dengan laju volume tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: P = 200 W, v = 800 mm/s, h = 0,10 mm (100 μm), t = 0,03 mm (30 μm). Laju volume = 800 × 0,10 × 0,03 = 2,40 mm³/s, sehingga E_v = 200 / 2,40 = 83,3 J/mm³. Latihan: hitung E_v bila P = 280 W, v = 1.000 mm/s, h = 0,10 mm, dan t = 0,04 mm. (Kunci: 70,0 J/mm³). (Sumber: Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup korelasi profil sinar non-Gaussian (<em>ring beam</em>).</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai alat hitung inti di Bab 3B–3E.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi t = 30 μm ke 0,03 mm sehingga nilai E_v meleset faktor 1.000 kali.</p>
  </details>
  <details>
  <summary><h3>B. Keterbatasan VED: Mengapa Angka Sama Bisa Menghasilkan Cacat Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Membongkar jebakan paling populer di literatur pemula AM: menganggap satu angka E_v menjamin kepadatan 99,9%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara matematis bahwa kombinasi P, v, h, t berbeda dengan E_v identik memberi perilaku kolam leleh berlainan.</p>
  <h4>Poin bahasan</h4><p>E_v tidak memasukkan diameter fokus sinar (<em>spot size</em>), konduktivitas termal, maupun waktu pendinginan; Riset terbaru (Agrawal &amp; Thoma) menunjukkan kriteria dua variabel (misal energi linear + tebal lapisan + kekasaran) jauh lebih akurat dibanding VED tunggal; Menaikkan P dan v secara bersamaan menjaga E_v tetap sama, tetapi memperpanjang kolam leleh dan menaikkan risiko <em>keyhole/balling</em>; Gunakan E_v hanya sebagai <strong>indikator penyaring awal</strong>, bukan pengganti validasi potongan metalografi.</p>
  <h4>Definisi &amp; notasi</h4><p>E_L = P / v = Linear Energy Density [J/mm]; d_beam = diameter titik fokus laser [μm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan dua pasangan parameter yang memiliki E_v sama. 2) Periksa perbedaan rasio P/v dan h. 3) Selalu uji sampel kubus kepadatan (<em>density cubes</em>) untuk memvalidasi kombinasi spesifik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Set A (P=100 W, v=400 mm/s) dan Set B (P=400 W, v=1.600 mm/s) dengan h=0,10 mm, t=0,03 mm sama-sama memberi E_v = 83,3 J/mm³, namun Set B memicu kolam leleh jauh lebih panjang dan potensi <em>balling</em> tinggi. Latihan: bila P=300 W, v=1.200 mm/s, berapa energi linear E_L? (Kunci: 0,25 J/mm). (Sumber: Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan diferensial distribusi panas Rosenthal penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman parameter inti Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai E_v = 60 J/mm³ dari satu mesin ke mesin lain yang ukuran <em>spot laser</em>-nya berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Memetakan Peta Jendela Proses (Process Window)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan zona aman kombinasi daya dan kecepatan yang menghasilkan kepadatan di atas 99,5%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks eksperimen kecil (P vs v) untuk menemukan pulau proses bebas LoF, <em>keyhole</em>, dan <em>balling</em>.</p>
  <h4>Poin bahasan</h4><p>Batas kiri bawah (<em>energi rendah</em>): zona <strong>Lack of Fusion</strong>; Batas kanan atas (<em>energi sangat tinggi</em>): zona <strong>Keyhole Porosity</strong>; Batas kecepatan terlalu tinggi: zona <strong>Balling</strong>; Zona tengah (<em>optimal process window</em>): target kepadatan ρ_rel ≥ 99,5% dan permukaan stabil.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Process window</em> = peta kombinasi parameter (P, v) valid; ρ_rel = densitas relatif [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat grid uji misalnya 3 level P × 3 level v (= 9 kubus uji kecil 10×10×10 mm). 2) Ukur densitas (metode Archimedes atau potong melintang). 3) Tandai batas zona cacat dan pilih titik tengah dengan margin aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam uji 9 kubus (3×3), 2 kubus daya rendah gagal (LoF, densitas 97,8%), 2 kubus daya tinggi berpori <em>keyhole</em> (98,6%), dan 5 kubus di tengah mencapai 99,6–99,8% (tingkat lulus 55,6%). Latihan: berapa total kubus uji pada desain matriks 4 level daya × 5 level kecepatan? (Kunci: 20 kubus). (Sumber: Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Metode optimasi <em>Design of Experiments</em> (DoE) statistik mendalam dirujuk ke cabang Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk kualifikasi material di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih parameter tepi kanan atas <em>process window</em> tanpa margin keamanan terhadap <em>drift</em> daya laser.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Laju Bangun (Build Rate) dan Trade-Off Produktivitas vs Mutu</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kecepatan cetak demi biaya lebih murah tanpa mengorbankan kepadatan struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>volumetric build rate</em> (BR = v × h × t) serta memahami pengaruh ketebalan lapisan t.</p>
  <h4>Poin bahasan</h4><p>Rumus laju bangun: BR = v × h × t [mm³/s]; konversi ke [cm³/jam]: kalikan <strong>3,6</strong>; Menaikkan t dari 30 μm ke 60 μm menggandakan laju bangun (+100%), tetapi memperkasar permukaan (<em>stair-stepping</em>) dan menuntut daya laser lebih besar; Solusi praktis: gunakan lapisan tebal untuk isi bagian dalam (<em>bulk</em>) dan lapisan tipis hanya untuk kulit luar (<em>contour/skin</em>); Mesin multi-laser (2–4 laser) mengalikan BR namun butuh pengelolaan zona tumpang tindih (<em>stitching</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>BR = build rate [cm³/jam]; BR (cm³/jam) = 3,6 × v × h × t (dengan v mm/s; h, t mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung BR dalam mm³/s. 2) Kalikan 3,6 untuk mendapat cm³/jam. 3) Bagi volume total komponen [cm³] dengan BR untuk estimasi kasar waktu paparan laser murni (belum termasuk waktu <em>recoating</em>!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: v = 1.000 mm/s, h = 0,10 mm, t = 0,03 mm → BR = 3,0 mm³/s = 10,8 cm³/jam. Untuk komponen volume 108 cm³, waktu laser murni ≈ 10 jam. Latihan: hitung BR [cm³/jam] bila v = 1.200 mm/s, h = 0,10 mm, dan t = 0,05 mm. (Kunci: 21,6 cm³/jam). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup estimasi waktu <em>recoating</em> detail tiap merek mesin.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam perhitungan biaya cetak di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung waktu cetak hanya dari volume dibagi BR tanpa menambahkan jeda <em>recoating</em> 8–12 detik per lapisan.</p>
  </details>
  <details>
  <summary><h3>E. Parameter Laser Khusus SLS (Polimer) sebagai Pembanding</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti perbedaan rentang parameter dan satuan praktis pada SLS polimer dibanding SLM logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan energi SLS (PA12) dan pentingnya suhu ruang cetak (T_bed).</p>
  <h4>Poin bahasan</h4><p>Pada SLS, ketebalan lapisan lazim lebih besar (t = 100–120 μm vs 20–60 μm logam); Suhu <em>powder bed</em> dijaga presisi di jendela sintering (<em>sintering window</em>, di antara titik kristalisasi T_c dan titik leleh T_m); Jika T_bed terlalu rendah → terjadi <em>curling</em> tepi lapisan; jika terlalu tinggi → serbuk menempel (<em>caking</em>) sulit dibersihkan; Rasio energi area (E_A = P / (v × h)) dalam [J/mm²] lebih umum dipakai pada SLS dibanding logam.</p>
  <h4>Definisi &amp; notasi</h4><p>E_A = Area Energy Density [J/mm²]; T_c = suhu kristalisasi [°C]; T_m = suhu leleh [°C].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan <em>sintering window</em> polimer teridentifikasi dari data DSC pemasok. 2) Hitung E_A untuk menilai energi per luas permukaan. 3) Pantau keseragaman suhu permukaan bed dengan kamera termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada SLS PA12 dengan P = 40 W, v = 4.000 mm/s, dan h = 0,25 mm, maka E_A = 40 / (4.000 × 0,25) = 0,040 J/mm². Latihan: hitung E_A jika P = 50 W, v = 5.000 mm/s, dan h = 0,20 mm. (Kunci: 0,050 J/mm²). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>
  <h4>Batas Cakupan</h4><p>Kimia sintesis polimer PA11/PA12/TPU tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan SLS vs SLM dari Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan jendela energi logam (J/mm³ tinggi) ke mesin SLS polimer yang akan menghanguskan serbuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Strategi Pemindaian (Scan Strategy), Contour, dan Multi-Laser</h2></summary>
<p><strong>Catatan:</strong> Mengatur pola lintasan sinar laser untuk meratakan distribusi panas, memperhalus permukaan, dan menekan tegangan sisa.</p>
  <details>
  <summary><h3>A. Pola Infill: Bidirectional, Stripes, dan Chessboard (Island)</h3></summary>
  <p><strong>Catatan:</strong> Memilih lintasan pemindaian internal yang mengurangi penumpukan tegangan sisa dalam satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakter termal dan produktivitas pola <em>stripes</em> vs <em>chessboard</em>.</p>
  <h4>Poin bahasan</h4><p><em>Stripes</em>: membagi bidang menjadi jalur-jalur selebar 5–10 mm agar vektor <em>scan</em> pendek dan pendinginan lebih merata; <em>Chessboard/Island</em>: membagi menjadi kotak kecil (misal 5×5 mm) dengan urutan pemindaian acak antar-pulau untuk meminimalkan <em>warping</em>; Kelemahan <em>island</em>: terlalu banyak titik sambungan (<em>stitch</em>) berpotensi memicu porositas bila <em>overlap</em> kurang pas; Rotasi sudut antar-lapisan (misal 67°) mencegah penumpukan tegangan satu arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar <em>stripe</em> = w_s [mm]; sudut rotasi lapisan = θ_rot [°]; <em>overlap</em> pulau [μm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan <em>stripes</em> (5–10 mm) sebagai pengaturan dasar yang seimbang. 2) Beralih ke <em>chessboard</em> untuk penampang pejal luas yang rawan melengkung. 3) Tetapkan rotasi sudut non-pembagi 360° (seperti 67°).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotasi lapisan 90° mengulang arah lintasan yang sama setiap 2 lapisan, sedangkan rotasi 67° baru mendekati arah yang hampir sama setelah banyak lapisan (memecah anisotropi). Latihan: jika lebar <em>stripe</em> = 5 mm untuk bidang lebar 100 mm, berapa jumlah <em>stripe</em> yang terbentuk? (Kunci: 20 <em>stripe</em>). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma <em>path planning</em> kode sumber <em>slicer</em>.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pengendalian <em>warping</em> Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu lintasan lurus panjang melintasi seluruh pelat 200 mm tanpa pemecahan <em>stripe</em>.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan Parameter Contour (Perimeter), Hatch, dan Up-Skin/Down-Skin</h3></summary>
  <p><strong>Catatan:</strong> Mencapai permukaan halus sekaligus mempertahankan laju cetak internal yang cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur parameter terpisah untuk kulit luar (<em>contour</em>), isi (<em>core/hatch</em>), dan permukaan menghadap atas/bawah.</p>
  <h4>Poin bahasan</h4><p><em>Hatch/core</em>: fokus pada kepadatan ≥ 99,5% dan laju bangun tinggi; <em>Contour/border</em>: daya/kecepatan disetel agar pinggiran rapi dan kekasaran Ra/Sa turun; <em>Down-skin</em> (di atas serbuk tanpa logam padat di bawah): daya <strong>wajib diturunkan</strong> agar panas tidak terjebak dan merembes (<em>dross</em>); <em>Up-skin</em> (lapisan teratas): bisa memakai <em>double scan</em> ringan untuk memperhalus permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Contour</em> = lintasan keliling; <em>down-skin</em> = lapisan menghadap ke bawah; <em>dross</em> = lelehan kasar merembes ke serbuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan ketebalan <em>skin</em> (misal 2–3 lapisan teratas/terbawah). 2) Turunkan energi <em>down-skin</em> ~20–40% dibanding <em>core</em>. 3) Uji kekasaran samping vs atas setelah cetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika <em>core</em> memakai P = 280 W dan energi <em>down-skin</em> diturunkan 30%, maka daya <em>down-skin</em> sekitar 280 × 0,70 = 196 W sehingga mencegah lelehan menembus ke serbuk longgar. Latihan: berapa daya <em>down-skin</em> bila daya <em>core</em> 200 W diturunkan 25%? (Kunci: 150 W). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik <em>polishing</em> pasca-cetak kimia/elektrolitik secara rinci.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan sudut <em>overhang</em> Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai parameter <em>core</em> berdaya penuh pada permukaan <em>overhang</em> menghadap ke bawah.</p>
  </details>
  <details>
  <summary><h3>C. Skywriting dan Keterlambatan Cermin Galvanometer</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kelebihan energi di ujung lintasan ketika cermin laser melambat lalu berbalik arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi <em>skywriting</em> dalam mencegah pori <em>keyhole</em> dan penebalan tepi komponen.</p>
  <h4>Poin bahasan</h4><p>Saat laser berbelok tanpa <em>skywriting</em>, kecepatan sesaat turun mendekati nol sementara laser tetap menyala → <strong>lonjakan energi lokal</strong>; Dampak: tepi komponen menebal (<em>edge swelling</em>) dan muncul garis pori <em>keyhole</em> tepat di dekat kontur; Dengan <em>skywriting</em>, laser dimatikan sejenak saat cermin berakselerasi/melambat di luar batas komponen; Sedikit menambah waktu cetak namun meningkatkan keseragaman kepadatan tepi secara drastis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Skywriting</em> = mekanisme jeda laser saat akselerasi cermin; <em>edge swelling</em> = penebalan tepi [μm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan opsi <em>skywriting</em> aktif untuk komponen presisi struktural. 2) Periksa potongan melintang di jarak 0,2–0,5 mm dari tepi komponen untuk mengecek ada tidaknya deretan pori belok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penonaktifan <em>skywriting</em> pada bagian tepi memicu penumpukan energi hingga 2× lipat dan <em>edge swelling</em> setinggi 80 μm (2,7× tebal lapisan 30 μm), yang berisiko membentur <em>recoater</em>. Latihan: hitung rasio tinggi <em>swelling</em> 60 μm terhadap tebal lapisan 30 μm. (Kunci: 2,0×). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi elektronik <em>scan head</em> pabrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kualitas pinggiran Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mematikan fitur <em>skywriting</em> semata-mata demi mengejar pengurangan waktu cetak beberapa menit.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi dan Overlap pada Mesin Multi-Laser</h3></summary>
  <p><strong>Catatan:</strong> Mengelola tantangan khusus mesin 2–4 laser saat dua sinar bekerja pada satu benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan cacat sambungan (<em>stitch line</em>) dan gangguan asap (<em>plume interference</em>) antar-laser.</p>
  <h4>Poin bahasan</h4><p>Penentuan zona bagi (<em>stitching</em>) membagi satu komponen besar antar-laser 1 dan laser 2; Aturan arah angin: laser yang berada di sisi <strong>hilir</strong> (<em>downstream</em>) harus memindai lebih dulu, atau dipisahkan jarak cukup agar tidak terhalang asap laser hulu; Uji keselarasan koordinat antar-laser wajib dilakukan sebelum mencetak komponen kritis; Stagger <em>offset</em> garis <em>stitch</em> antar-lapisan agar tidak menumpuk menjadi satu bidang lemah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Stitch line</em> = garis sambungan antar-laser; <em>downstream/upstream</em> = arah relatif aliran gas inert.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Lakukan kalibrasi <em>laser alignment</em> antar-kepala optik sebelum <em>build</em> kritis. 2) Atur urutan <em>scan</em> sesuai arah aliran gas inert. 3) Geser posisi batas zona <em>stitch</em> tiap lapisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika posisi batas <em>stitch</em> selalu tetap lurus di seluruh tinggi 100 mm dengan selisih energi 10%, terbentuk satu garis lemah vertikal; menggeser garis <em>stitch</em> sebesar 2 mm tiap lapisan menyebarkan sambungan secara merata. Latihan: laser mana yang sebaiknya memindai lebih dulu relatif terhadap arah aliran gas inert? (Kunci: laser sisi hilir/<em>downstream</em>). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kontrol servo optik paralel internal pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dengan kualifikasi mesin Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan batas zona dua laser tumpang tindih terlalu lebar sehingga terjadi dua kali peleburan (<em>remelting</em>) berlebih.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Strategi Scan Menurut Jenis Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan cepat pemilihan pola <em>scan</em> bagi operator <em>slicer</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan bentuk komponen (berdinding tipis, pejal besar, <em>lattice</em>) dengan strategi pemindaian optimal.</p>
  <h4>Poin bahasan</h4><p>Dinding tipis / <em>lattice</em>: prioritaskan ketelitian <em>contour</em> dan <em>skywriting</em> untuk menghindari penebalan berlebih; Blok pejal berluas penampang besar: <em>chessboard/stripes</em> pendek (5 mm) + rotasi 67°; Saluran pendingin internal (<em>conformal cooling</em>): turunkan energi <em>down-skin</em> untuk menghindari sumbatan <em>dross</em>; Simpan profil parameter tervalidasi per paduan dan mesin (bukan ubah acak per pekerjaan).</p>
  <h4>Definisi &amp; notasi</h4><p>Profil parameter baku (<em>parameter set</em>); <em>lattice</em>; <em>conformal cooling</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kelompokkan komponen berdasarkan ketebalan dinding dominan. 2) Terapkan profil <em>scan</em> tervalidasi yang paling sesuai. 3) Dokumentasikan perubahan parameter apa pun pada lembar kerja <em>build</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencetak dinding tipis 0,5 mm dengan <em>hatch</em> dan <em>contour</em> penuh berisiko menimbulkan penebalan hingga 0,65 mm (+30%); beralih ke <em>contour</em> terkalibrasi menjaga akurasi mendekati desain. Latihan: hitung persen kesalahan jika dinding desain 0,8 mm tercetak 0,92 mm. (Kunci: +15%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok parameter laser sebelum beralih ke sifat serbuk di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu profil <em>scan</em> yang sama untuk dinding tipis 0,4 mm dan blok pejal 50 mm.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Uji Kesiapan Parameter Build Sebelum Slicing Final</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan input parameter fatal sebelum puluhan jam waktu mesin dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan ceklis 6 butir parameter inti <em>slicer</em>.</p>
  <h4>Poin bahasan</h4><p>1) Satuan P, v, h, t dan E_v sudah sesuai profil tervalidasi paduan; 2) Rotasi sudut antar-lapisan (67°) &amp; lebar <em>stripe</em> aktif; 3) <em>Skywriting</em> aktif untuk komponen presisi; 4) Parameter <em>down-skin</em> terpisah untuk permukaan <em>overhang</em>; 5) <em>Stitch offset</em> aktif bila menggunakan multi-laser; 6) Nama berkas mencantumkan versi parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>Ceklis pra-<em>slicing</em>; pengendalian versi (<em>version control</em>) parameter.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi keenam butir oleh <em>engineer</em> kedua (<em>peer check</em>) sebelum mengirim berkas ke mesin. 2) Arsipkan berkas <em>build</em> lengkap untuk keterlacakan ISO/ASTM 52904:2024.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>peer check</em> menemukan t = 0,06 mm tidak sengaja terpilih padahal profil P/v dibuat untuk 0,03 mm (memangkas E_v sebesar 50% menjadi <em>lack of fusion</em> parah!). Latihan: jika t digandakan dari 0,03 mm ke 0,06 mm sementara P, v, h tetap, berapa persen nilai E_v turun? (Kunci: 50%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada tahap persiapan digital sebelum pencetakan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan transisi ke Bab 5 (Sifat Serbuk).</p>
  <h4>Kesalahan umum</h4><p>Mengirim langsung file <em>build</em> tanpa catatan versi dan tanda tangan pemeriksa kedua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sifat Serbuk untuk PBF (Ukuran, Bentuk, dan Flowability)</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana karakteristik fisik serbuk memengaruhi kualitas hamparan lapisan tanpa mengambil alih metalurgi produksi serbuk.</p>
  <details>
  <summary><h3>A. Distribusi Ukuran Partikel (PSD) untuk SLM vs SLS</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa ukuran partikel harus cocok dengan tebal lapisan t agar hamparan padat dan rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca nilai D10, D50, D90 dan menghubungkannya dengan spesifikasi lapisan SLM maupun SLS.</p>
  <h4>Poin bahasan</h4><p>D10, D50, D90: diameter partikel pada persentil 10%, 50% (median), dan 90% distribusi volume; Rentang lazim SLM (PBF-LB/M): umumnya <strong>15–45 μm</strong> (atau 10–45 μm untuk lapisan tipis 20–30 μm); Rentang lazim SLS (PBF-LB/P, PA12): umumnya sekitar <strong>45–60 μm</strong>; Batas tegas: teknik atomisasi &amp; metalurgi produksi serbuk berada pada rumpun <strong>Metalurgi Serbuk dan Material Maju</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>PSD = <em>Particle Size Distribution</em>; D10, D50, D90 [μm]; <em>span</em> = (D90 - D10) / D50.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan D90 dari sertifikat serbuk (CoA) dengan ketebalan lapisan t mesin. 2) Hitung indeks lebar sebaran (<em>span</em>) untuk memeriksa keseragaman. 3) Tolak lot yang melenceng jauh dari spesifikasi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serbuk Ti-6Al-4V dengan D10 = 18 μm, D50 = 31 μm, dan D90 = 44 μm memiliki nilai <em>span</em> = (44 - 18) / 31 = 0,84 (distribusi sempit dan rapi untuk lapisan 30–50 μm). Latihan: hitung nilai <em>span</em> bila D10 = 15 μm, D50 = 30 μm, dan D90 = 45 μm. (Kunci: 1,00). (Sumber: ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders).</p>
  <h4>Batas Cakupan</h4><p>Proses atomisasi gas/plasma produksi serbuk berada pada rumpun Metalurgi Serbuk dan Material Maju.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi kualitas serbuk sebelum masuk ruang cetak Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai serbuk berukuran 50–150 μm (untuk DED) pada mesin SLM berlapisan 30 μm.</p>
  </details>
  <details>
  <summary><h3>B. Morfologi Partikel: Mengapa Bentuk Sferis Lebih Disukai</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kebulatan partikel (<em>sphericity</em>) dengan kemudahan penyebaran serbuk dan kepadatan hamparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan serbuk sferis dari partikel tak beraturan atau bersatelit.</p>
  <h4>Poin bahasan</h4><p>Partikel sferis (bulat) memiliki gesekan antar-partikel rendah sehingga mengalir mulus dan memberi <em>packing density</em> tinggi; Partikel tak beraturan (<em>irregular</em>) atau penuh satelit cenderung saling mengunci (<em>interlocking</em>) dan meninggalkan rongga udara di bed; Cacat serbuk (<em>internal gas pore</em> dari proses produksi) berisiko terbawa menjadi pori bulat di benda cetak; Rujukan metode uji karakterisasi: ISO/ASTM 52907:2019.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Sphericity</em> = kebulatan [0–1]; <em>satellites</em> = partikel kecil menempel pada partikel besar; <em>packing density</em> [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tinjau foto SEM sampel serbuk dari pemasok sesuai ISO/ASTM 52907:2019. 2) Periksa persentase partikel bersatelit atau lonjong. 3) Simpan sampel retensi (<em>retain sample</em>) untuk setiap lot baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serbuk bulat hasil <em>gas atomization</em> mencapai <em>apparent/packing density</em> sekitar 58–62% di hamparan, dibanding serbuk tak beraturan yang hanya ~40–45% (lebih berisiko porositas!). Latihan: sebutkan dua masalah penyebaran lapisan jika serbuk penuh partikel bersatelit dan tak beraturan. (Kunci: gesekan tinggi/<em>flowability</em> buruk dan <em>packing density</em> rendah). (Sumber: ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders).</p>
  <h4>Batas Cakupan</h4><p>Detail metalurgi pembentukan serbuk dibahas di rumpun Metalurgi Serbuk dan Material Maju.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi langsung kinerja <em>flowability</em> Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Memilih serbuk logam termurah berbentuk tidak beraturan demi menghemat biaya awal per kilogram.</p>
  </details>
  <details>
  <summary><h3>C. Flowability dan Apparent/Tap Density</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah serbuk dapat menyebar rata di atas pelat tanpa menggumpal atau meninggalkan garis kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami uji corong (<em>Hall/Carney flowmeter</em>) dan rasio Hausner untuk memeriksa sifat alir serbuk.</p>
  <h4>Poin bahasan</h4><p>Hall flowmeter: mengukur waktu [detik] yang dibutuhkan 50 g serbuk melewati lubang standar; <em>Apparent density</em> (ρ_app) = densitas curah bebas; <em>tap density</em> (ρ_tap) = densitas setelah diketuk; <strong>Rasio Hausner</strong> (HR = ρ_tap / ρ_app): makin mendekati 1,0 makin baik sifat alirnya (HR ≤ 1,25 umumnya baik); Serbuk lembap atau terlalu banyak partikel halus (< 10 μm) menaikkan gaya kohesi dan memperburuk alir.</p>
  <h4>Definisi &amp; notasi</h4><p>HR = Rasio Hausner = ρ_tap / ρ_app [tanpa dimensi]; ρ_app [g/cm³]; waktu alir Hall [s/50 g].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur ρ_app dan ρ_tap sesuai ISO/ASTM 52907:2019. 2) Hitung HR = ρ_tap / ρ_app. 3) Bila HR > 1,25, periksa kelembapan serbuk atau kontaminasi partikel halus/<em>spatter</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serbuk SS316L memiliki ρ_app = 4,20 g/cm³ dan ρ_tap = 4,83 g/cm³ → HR = 4,83 / 4,20 = 1,15 (sifat alir sangat baik untuk SLM). Latihan: hitung rasio Hausner bila ρ_app = 2,50 g/cm³ dan ρ_tap = 3,25 g/cm³, lalu nilai mutunya. (Kunci: 1,30 — alir kurang baik/kohesif). (Sumber: ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teori mekanika fluida reologi serbuk lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mendasari prosedur pengayakan &amp; penyimpanan serbuk Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji serbuk baru saat datang tanpa pernah menguji ulang serbuk daur ulang yang sudah menyerap kelembapan.</p>
  </details>
  <details>
  <summary><h3>D. Kontaminasi, Oksigen, dan Daur Ulang Serbuk (Sieving &amp; Refreshing)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga efisiensi biaya bahan baku tanpa menurunkan mutu mekanis komponen kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan pengayakan (<em>sieving</em>), pemantauan oksigen, dan pencampuran serbuk baru (<em>refreshing</em>).</p>
  <h4>Poin bahasan</h4><p>Serbuk yang tidak dilebur pada SLM dapat disaring (<em>sieve</em>, misal 63 μm) untuk membuang <em>spatter</em> dan gumpalan; Pemakaian berulang cenderung menaikkan kadar oksigen permukaan (kritis untuk titanium dan aluminium) dan menggeser PSD sedikit ke atas; Pada SLS polimer (PA12), serbuk daur ulang (<em>used powder</em>) wajib dicampur serbuk baru (<em>virgin</em>), lazimnya rasio 30–50% <em>virgin</em>; Rujukan persyaratan serbuk bekas: ISO/ASTM 52907:2019.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Refresh ratio</em> = persen serbuk baru dicampur [%]; sieve mesh [μm]; pickup oksigen [ppm/%].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Saring 100% serbuk sisa <em>build</em> dengan ayakan tertutup sebelum dipakai ulang. 2) Catat jumlah siklus daur ulang (<em>reuse count</em>) di lembar lot. 3) Uji kadar oksigen dan PSD secara berkala sesuai risiko komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu <em>build</em> SLS membutuhkan 40 kg serbuk dan memakai <em>refresh ratio</em> 40% <em>virgin</em>, maka dicampurkan 16 kg serbuk baru + 24 kg serbuk daur ulang terayak. Latihan: berapa kg serbuk baru dan daur ulang untuk muatan 50 kg dengan rasio 30% <em>virgin</em>? (Kunci: 15 kg baru, 35 kg daur ulang). (Sumber: ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Metalurgi penghilangan oksigen atau <em>plasma spheroidization</em> ulang berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh besar pada biaya bahan per komponen di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencampur serbuk berbeda lot atau berbeda paduan ke dalam satu corong penyimpanan tanpa label.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Penanganan Serbuk Logam Halus (Debu &amp; Reaktivitas)</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan bahaya kebakaran/ledakan debu logam dan paparan pernapasan saat mengelola serbuk SLM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip dasar penyimpanan kedap udara, <em>grounding</em>, dan APD di area serbuk.</p>
  <h4>Poin bahasan</h4><p>Serbuk halus titanium dan aluminium bersifat mudah terbakar (<em>combustible/pyrophoric</em> saat menjadi awan debu); Gunakan penyedot debu (<em>wet/explosion-proof vacuum</em> kelas D), <strong>bukan</strong> sapu kering atau vakum rumah tangga; Wajib <em>grounding</em> wadah logam dan alat ayak untuk mencegah percikan listrik statis; Gunakan APD sesuai lembar SDS (respirator partikulat, sarung tangan, kacamata pelindung).</p>
  <h4>Definisi &amp; notasi</h4><p><em>SDS</em> = Safety Data Sheet; pemadam <strong>Kelas D</strong> = khusus logam terbakar; <em>grounding</em> = pembumian statis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan wadah serbuk selalu tertutup rapat di tempat kering sejuk. 2) Periksa kabel <em>grounding</em> terpasang sebelum mengayak. 3) Jangan pernah menyemprotkan air ke api logam aktif (risiko ledakan hidrogen!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 500 g serbuk titanium yang tertumpah wajib dibersihkan memakai sistem vakum <em>explosion-proof</em> terisi cairan inert penekan debu, lalu dicatat sebagai limbah B3. Latihan: kelas alat pemadam api apa yang wajib tersedia di ruang serbuk logam reaktif? (Kunci: Kelas D). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Catatan: ISO/ASTM 52907:2019 tidak mengatur keselamatan secara penuh; ikuti regulasi K3 dan SDS pabrikan setempat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek keselamatan ruang cetak di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan tumpahan serbuk aluminium memakai kompresor udara bertekanan (membuat awan debu mudah meledak!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Orientasi Cetak, Penempatan di Build Plate, dan Koordinat (ISO 17295)</h2></summary>
<p><strong>Catatan:</strong> Memahami mengapa cara memiringkan satu benda 3D menentukan kekuatan mekanis, jumlah <em>support</em>, kekasaran permukaan, dan waktu cetak.</p>
  <details>
  <summary><h3>A. Sistem Koordinat Baku AM Menurut ISO 17295:2023</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan bahasa posisi dan orientasi cetak agar tim desain, operator mesin, dan penguji mekanis tidak salah komunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sumbu X, Y, Z resmi di mana Z selalu merupakan sumbu tumpukan lapisan.</p>
  <h4>Poin bahasan</h4><p>Z = arah bangun lapisan (<em>build direction</em>), tegak lurus <em>build platform</em>; X-Y = bidang hamparan serbuk (dengan X sejajar depan mesin atau sesuai definisi <em>build platform</em>); Penulisan orientasi komponen penting dicatat untuk <strong>keterlacakan uji mekanis</strong> (spesimen XY vs Z); Rujukan mutakhir: ISO 17295:2023.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu X, Y, Z; <em>build direction</em> (Z); orientasi XY (horizontal) vs Z (vertikal).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan arah beban tarik utama komponen pada gambar CAD. 2) Catat sudut rotasi Rx, Ry, Rz terhadap build platform. 3) Cantumkan informasi koordinat dalam <em>Manufacturing Plan</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang tarik horizontal (XY) memiliki lapisan sejajar arah gaya tarik, sedangkan batang vertikal (Z) menarik tegak lurus batas antar-lapisan (lebih peka terhadap cacat LoF). Latihan: sumbu mana yang selalu mewakili arah tumpukan lapisan pada ISO 17295:2023? (Kunci: sumbu Z). (Sumber: ISO 17295:2023, Part positioning, coordinates and orientation; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman kinematika koordinat CNC pasca-cetak.</p>
  <h4>Keterkaitan</h4><p>Mendasari konsep anisotropi (Bab 6B) dan penempatan <em>build</em> (Bab 6D).</p>
  <h4>Kesalahan umum</h4><p>Menguji kekuatan tarik hanya pada spesimen XY padahal beban kritis komponen aktual bekerja di sumbu Z.</p>
  </details>
  <details>
  <summary><h3>B. Anisotropi Sifat Mekanis dan Arah Beban Utama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kekuatan dan keuletan benda SLM berbeda antara arah horizontal dan vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orientasi yang menempatkan gaya tarik/lelah utama pada arah paling kuat.</p>
  <h4>Poin bahasan</h4><p>Struktur butir memanjang (<em>columnar grains</em>) umumnya tumbuh searah gradien panas vertikal (Z); Batas antar-lapisan di sumbu Z kerap memiliki keuletan/kekuatan lelah lebih rendah dibanding XY (sebelum <em>heat treatment</em>); Orientasi miring (misal 45°) menjadi kompromi antara sifat mekanis, <em>overhang</em>, dan waktu cetak; Untuk komponen kritis, wajib cetak <em>witness coupon</em> pada arah XY dan Z sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Anisotropy</em> = perbedaan sifat menurut arah; <em>columnar grains</em> = butir memanjang arah Z; <em>witness coupon</em> = spesimen uji pendamping.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Petakan arah tegangan kerja maksimum pada komponen. 2) Hindari menumpuk bidang lemah lapisan tegak lurus terhadap beban tarik berulang (<em>fatigue</em>). 3) Sertakan kupon uji searah sumbu terlemah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kondisi <em>as-built</em>, kekuatan luluh arah XY sebuah paduan terukur 650 MPa sedangkan arah Z terukur 590 MPa (-9,2% lebih rendah). Latihan: hitung persen selisih bila XY = 500 MPa dan Z = 460 MPa. (Kunci: -8,0%). (Sumber: ISO 17295:2023, Part positioning, coordinates and orientation; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Rekayasa tekstur kristalografi penuh berada pada rumpun Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6A dengan kualifikasi komponen Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memutar komponen tanpa mempertimbangkan arah beban utama hanya demi memadatkan ruang cetak.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Orientasi terhadap Kekasaran Permukaan (Stair-Stepping)</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan efek anak tangga (<em>stair-stepping</em>) pada permukaan fungsional dan saluran fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara sederhana tinggi tangga efektif pada bidang miring terhadap sudut permukaan.</p>
  <h4>Poin bahasan</h4><p>Efek <em>stair-stepping</em> terjadi saat permukaan melengkung/miring dipotong menjadi lapisan datar setebal t; Tinggi cusp/tangga pendekatan: c = t × cos(α), dengan α = sudut permukaan terhadap bidang horizontal XY; Permukaan hampir datar (α kecil, misal 10–20°) menunjukkan efek tangga paling jelas; Permukaan vertikal penuh (α = 90°) bebas <em>stair-stepping</em> geometris.</p>
  <h4>Definisi &amp; notasi</h4><p>c = tinggi cusp/tangga [μm]; t = tebal lapisan [μm]; α = sudut kemiringan permukaan dari bidang XY [°].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi permukaan kontak atau saluran fluida presisi. 2) Putar agar permukaan tersebut sedekat mungkin vertikal (α besar) atau diberi <em>machining allowance</em> untuk CNC. 3) Hitung c untuk memperkirakan kekasaran awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lapisan t = 30 μm, permukaan miring α = 15° memiliki c = 30 × cos(15°) = 29,0 μm, sedangkan pada α = 75° nilai c = 30 × cos(75°) = 7,8 μm (-73% lebih halus!). Latihan: hitung tinggi cusp c untuk t = 50 μm dan α = 60°. (Kunci: 25,0 μm). (Sumber: ISO 17295:2023, Part positioning, coordinates and orientation).</p>
  <h4>Batas Cakupan</h4><p>Kekasaran akhir bergantung pula pada <em>partially melted powder</em> yang menempel di sisi samping.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh langsung pada <em>post-processing</em> permukaan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencetak kubah mulus menghadap ke atas pada lapisan tebal 60 μm lalu mengharapkan hasil semulus bubut.</p>
  </details>
  <details>
  <summary><h3>D. Tata Letak Multi-Part di Build Plate (Nesting &amp; Arah Recoater)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah benturan <em>recoater blade</em> serta gangguan asap antar-komponen saat mencetak banyak bagian sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan komponen dengan sedikit kemiringan terhadap <em>recoater</em> dan urutan berdasar aliran gas.</p>
  <h4>Poin bahasan</h4><p>Jangan sejajarkan sisi panjang lurus tajam komponen tegak lurus arah gerak <em>recoater</em> — miringkan 5–15° agar benturan tersebar bertahap; Berikan jarak antar-komponen cukup (lazim ≥ 5–10 mm) agar tidak saling mengunci panas; Hindari menempatkan dua benda tinggi sejajar persis di satu garis aliran gas (<em>plume shadowing</em>); Gunakan orientasi rendah (<em>low Z-height</em>) untuk memotong jumlah lapisan dan waktu cetak total.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Nesting</em> = penataan multi-part; sudut <em>skew</em> = kemiringan terhadap <em>recoater</em> [°]; <em>plume shadowing</em> = tertutup asap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Atur seluruh part dalam tampilan atas (<em>top view</em>). 2) Miringkan tepi lurus 5–15° terhadap sumbu gerak <em>recoater</em>. 3) Sebar penampang masif merata di pelat agar panas seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotong tinggi total Z sebuah tumpukan part dari 150 mm menjadi 90 mm pada lapisan 30 μm memangkas jumlah lapisan dari 5.000 menjadi 3.000 lapisan (hemat 40% waktu <em>recoating</em>!). Latihan: berapa jumlah lapisan bila tinggi part 60 mm dan t = 30 μm? (Kunci: 2.000 lapisan). (Sumber: ISO 17295:2023, Part positioning, coordinates and orientation; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Algoritma <em>auto-nesting</em> 3D perangkat lunak komersial tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung saat estimasi waktu &amp; biaya Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk tepi datar panjang tepat di garis tabrak <em>recoater blade</em> hingga memicu <em>build crash</em>.</p>
  </details>
  <details>
  <summary><h3>E. Meminimalkan Tinggi Bangun (Z-Height) vs Risiko Support</h3></summary>
  <p><strong>Catatan:</strong> Memilih titik keseimbangan terbaik antara biaya cetak cepat dan biaya lepas <em>support</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua kandidat orientasi berdasarkan volume <em>support</em>, waktu Z, dan kebutuhan <em>finishing</em>.</p>
  <h4>Poin bahasan</h4><p>Orientasi tidur: waktu Z singkat (murah di mesin) namun kadang butuh area <em>support</em> besar (mahal saat potong/gerinda); Orientasi berdiri/miring 45°: <em>support</em> minimal namun tinggi Z bertambah (waktu mesin naik); Hitung biaya <strong>total</strong> (biaya mesin + biaya lepas support), bukan hanya biaya cetak!; Selalu pastikan <em>support</em> tetap bisa dijangkau pahat/tangan saat pelepasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya total = C_build + C_support_removal [Rp]; <em>self-supporting</em> = sudut ≥ 45° tanpa <em>support</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat dua skenario orientasi di perangkat lunak <em>slicer</em>. 2) Bandingkan jam mesin dan volume <em>support</em>. 3) Pilih skenario dengan biaya <em>end-to-end</em> terendah dan mutu terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Orientasi 1 butuh 10 jam cetak (Rp2 jt) + lepas <em>support</em> 4 jam (Rp1,2 jt) = Rp3,2 jt. Orientasi 2 butuh 13 jam cetak (Rp2,6 jt) + lepas <em>support</em> 1 jam (Rp0,3 jt) = <strong>Rp2,9 jt</strong> (lebih hemat Rp300 rb!). Latihan: bila waktu cetak turun 2 jam (@Rp200 rb/jam) tetapi lepas <em>support</em> naik 2 jam (@Rp300 rb/jam), apakah biaya total naik atau turun? (Kunci: naik Rp200 rb). (Sumber: ISO 17295:2023, Part positioning, coordinates and orientation).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok orientasi sebelum masuk ke desain <em>support</em> Bab 7.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke Bab 7 (Desain untuk Manufaktur Aditif — DfAM).</p>
  <h4>Kesalahan umum</h4><p>Hanya meminimalkan volume <em>support</em> di layar <em>slicer</em> sambil mengabaikan lonjakan jam mesin 2 kali lipat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Prinsip Desain untuk PBF Logam (DfAM Dasar)</h2></summary>
<p><strong>Catatan:</strong> Menyajikan aturan geometri praktis agar komponen mudah dicetak, bebas distorsi, dan serbuk sisa mudah dibersihkan.</p>
  <details>
  <summary><h3>A. Aturan Sudut Overhang dan Fitur Self-Supporting</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi ketergantungan pada <em>support</em> logam yang sulit dilepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan ambang batas sudut <em>overhang</em> dan geometri <em>teardrop/diamond</em> untuk lubang horizontal.</p>
  <h4>Poin bahasan</h4><p>Aturan umum SLM: permukaan miring dengan sudut ≥ 45° dari bidang horizontal XY umumnya <strong>self-supporting</strong>; Permukaan datar < 45° membutuhkan <em>support</em> atau perubahan bentuk menjadi <em>chamfer/arch</em>; Lubang horizontal berdiameter > 6–8 mm cenderung melesak di puncak — ubah ke bentuk tetes air (<em>teardrop</em>) atau belah ketupat (<em>diamond</em>); Untuk SLS polimer, batas <em>overhang</em> jauh lebih longgar karena serbuk menopang alami.</p>
  <h4>Definisi &amp; notasi</h4><p>θ_overhang = sudut permukaan terhadap bidang horizontal XY [°]; <em>teardrop</em> = profil lubang puncak lancip.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan analisis <em>overhang</em> di <em>slicer</em> dengan ambang 45°. 2) Ubah sudut tajam bawah menjadi <em>chamfer</em> 45°. 3) Modifikasi lubang horizontal besar menjadi bentuk <em>teardrop</em> bila fungsi memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saluran pendingin horizontal berdiameter 10 mm yang diubah ke bentuk <em>teardrop</em> 45° terbebas dari <em>support</em> internal yang mustahil dibongkar. Latihan: pada sudut 30° dari bidang XY, apakah permukaan logam SLM tergolong <em>self-supporting</em>? (Kunci: tidak, kurang dari 45°). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Nilai batas sudut bervariasi antar-paduan dan mesin; selalu validasi dengan <em>benchmark artifact</em>.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pembahasan <em>support</em> Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mendesain jembatan datar horizontal sepanjang 30 mm di udara pada komponen SLM tanpa <em>support</em>.</p>
  </details>
  <details>
  <summary><h3>B. Ketebalan Dinding Minimum, Celah, dan Fitur Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menghindari dinding tipis yang melengkung, sobek saat <em>recoating</em>, atau lubang kecil yang tersumbat serbuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas aman dimensi fitur minimum pada SLM dan SLS.</p>
  <h4>Poin bahasan</h4><p>Dinding tipis vertikal SLM: umumnya aman ≥ 0,5–0,8 mm (tergantung rasio tinggi terhadap tebal); Dinding tipis SLS (PA12): umumnya aman ≥ 0,8–1,2 mm untuk kekuatan layak; Celah antar-bagian bergerak (<em>clearance</em>): SLM sulit mencetak mekanisme rakit jadi karena <em>support</em>/serbuk menyatu; SLS dapat memberi celah ≥ 0,5 mm; Tambahkan <em>fillet</em> pada transisi tebal–tipis untuk mencegah konsentrasi tegangan termal.</p>
  <h4>Definisi &amp; notasi</h4><p>t_min = ketebalan dinding minimum [mm]; <em>clearance</em> = celah bebas antar-komponen [mm]; rasio aspek H/t.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa seluruh ketebalan dinding dan sirip di CAD. 2) Pastikan rasio tinggi/tebal tidak berlebihan pada sirip tipis tanpa pengaku. 3) Tambahkan <em>fillet</em> ≥ 1 mm di sudut dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip tipis setebal 0,4 mm setinggi 40 mm memiliki rasio aspek H/t = 100 (sangat rawan patah/terseret <em>recoater</em>); menebalkannya menjadi 1,0 mm menurunkan rasio menjadi 40 dan stabil dicetak. Latihan: hitung rasio aspek H/t untuk dinding tinggi 30 mm tebal 1,5 mm. (Kunci: 20). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain mikro-PBF khusus medis sub-milimeter.</p>
  <h4>Keterkaitan</h4><p>Menjaga keberhasilan cetak sebelum masuk ke Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mendesain pin tipis 0,3 mm menjulang tinggi tepat di jalur <em>recoater blade</em>.</p>
  </details>
  <details>
  <summary><h3>C. Lubang Pembuangan Serbuk (Powder Escape Holes)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh serbuk sisa di dalam rongga tertutup dapat keluar tuntas pasca-cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan minimal dua lubang <em>escape</em> berdiameter memadai pada komponen berongga.</p>
  <h4>Poin bahasan</h4><p>Rongga tertutup total akan menjebak serbuk mahal selamanya (menambah berat komponen &amp; membuang bahan!); Prinsip aliran: pasang minimal <strong>2 lubang</strong> agar udara bisa masuk dan serbuk mengalir keluar; Diameter minimum aman umumnya ≥ 3–5 mm untuk SLM (makin besar makin mudah dibersihkan); Pastikan lubang dapat disumbat atau ditutup sekrup bila fungsi akhir menuntut ruang kedap.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Escape hole</em> = lubang pembuangan serbuk [mm]; <em>trapped powder</em> = serbuk terjebak di rongga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari semua ruang kosong (<em>internal cavity</em>) di model 3D. 2) Tambahkan minimal 2 lubang berseberangan. 3) Periksa kemudahan mengosongkan serbuk saat orientasi <em>depowdering</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rongga silinder bervolume 50 cm³ pada komponen baja (ρ ≈ 7,9 g/cm³, <em>packing density</em> 60%) dapat menjebak 50 × 7,9 × 0,60 = 237 gram serbuk mahal jika tidak diberi lubang buang! Latihan: berapa gram serbuk Ti-6Al-4V (ρ = 4,43 g/cm³, <em>packing</em> 58%) yang terjebak dalam rongga 20 cm³? (Kunci: ≈ 51,4 gram). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik penyegelan las khusus pasca-pembuangan serbuk.</p>
  <h4>Keterkaitan</h4><p>Mempermudah proses <em>depowdering</em> di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mendesain struktur berongga ringan yang lupa diberi satu pun lubang keluaran serbuk.</p>
  </details>
  <details>
  <summary><h3>D. Machining Allowance pada Permukaan Kritis Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa komponen SLM jarang langsung memenuhi toleransi ketat IT6–IT7 atau kekasaran cermin tanpa CNC akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan kelebihan daging logam (<em>stock allowance</em>) pada bidang kontak, ulir, dan lubang <em>bearing</em>.</p>
  <h4>Poin bahasan</h4><p>Toleransi lazim <em>as-built</em> SLM: sekitar ±0,1–0,2 mm (atau ~0,2% dimensi besar); kekasaran samping Ra ≈ 6–12 μm; Tambahkan <em>machining allowance</em> sebesar <strong>0,5–1,5 mm</strong> pada permukaan yang akan di-<em>CNC</em> akhir; Jangan cetak ulir halus (< M6) secara langsung — cetak lubang awal lebih kecil lalu <em>tap/drill</em> pasca-cetak; Sertakan datum pemegang (<em>clamping pads</em>) bila bentuk komponen terlalu organik untuk dijepit ragum.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Machining allowance</em> = tambahan material untuk pemesinan [mm]; Ra = kekasaran rata-rata [μm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tandai semua permukaan ber-GD&amp;T ketat pada gambar kerja. 2) Offset permukaan tersebut +0,8 hingga +1,0 mm pada model CAD cetak. 3) Cantumkan lokasi datum penjepitan CNC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang <em>bearing</em> Ø20,00 mm H7 dicetak dengan diameter awal Ø18,4 mm (allowance radial 0,8 mm per sisi) lalu di-<em>bore</em> presisi menjadi Ø20,00 mm. Latihan: bila diameter desain luar Ø50,0 mm diberi allowance radial 1,0 mm per sisi, berapa diameter cetak di CAD? (Kunci: Ø52,0 mm). (Sumber: ISO 17295:2023, Part positioning, coordinates and orientation; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Rincian pemotongan CNC akhir dibahas di cabang Teknologi Pemesinan dan CNC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan DfAM dengan <em>post-processing</em> Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencetak lubang ulir M4 halus dengan harapan bisa langsung dipasang baut tanpa <em>tapping</em>.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Struktur Lattice untuk Pengurangan Berat (Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan keunggulan unik PBF untuk mengganti isi pejal dengan kisi berongga yang kuat dan ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ukuran sel kisi dan rasio densitas relatif secara wajar untuk tetap mudah dicetak dan dibersihkan.</p>
  <h4>Poin bahasan</h4><p><em>Lattice</em> (misal <em>gyroid</em>, <em>octet</em>, <em>cubic</em>) memangkas berat hingga 40–70% tanpa mengorbankan kekakuan signifikan; Periksa ketebalan batang (<em>strut diameter</em>): umumnya ≥ 0,5–0,8 mm agar tidak rapuh; Pastikan bukaan pori kisi cukup besar agar serbuk sisa tidak macet terjebak di tengah; Untuk <em>TPMS</em> (<em>gyroid</em>), banyak bentuk yang bersifat <em>self-supporting</em> tanpa <em>support</em> tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Lattice</em> = struktur kisi periodik; <em>TPMS</em> = <em>Triply Periodic Minimal Surface</em>; ρ_rel_kisi = fraksi densitas kisi [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi zona pejal bertegangan rendah. 2) Isi dengan <em>lattice</em> ber-strut aman (≥ 0,6 mm). 3) Verifikasi celah antar-<em>strut</em> lebih besar dari 2–3 mm agar serbuk mudah mengalir keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti inti pejal 100 cm³ dengan struktur <em>gyroid</em> berdensitas relatif 30% langsung menurunkan volume bahan dan waktu lebur inti menjadi 30 cm³ (hemat massa 70%!). Latihan: bila komponen 400 g memiliki inti 200 g yang diubah ke kisi 25%, berapa berat komponen baru? (Kunci: 250 g). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Optimasi topologi elemen hingga (FEA) penuh berada pada cabang Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai tambah ekonomi unik PBF di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merancang <em>lattice</em> terlalu rapat sehingga serbuk tersangkut di dalam seperti spons padat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Desain dan Strategi Struktur Penopang (Support Structures)</h2></summary>
<p><strong>Catatan:</strong> Mengelola <em>support</em> logam sebagai penahan distorsi, penyalur panas, dan pengurang biaya <em>post-processing</em>.</p>
  <details>
  <summary><h3>A. Tiga Fungsi Kritis Support Logam pada SLM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa <em>support</em> SLM tidak sama dengan <em>support</em> plastik FDM atau SLS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan ketiga fungsi <em>support</em> dengan ketahanan terhadap <em>warping</em> dan <em>dross</em>.</p>
  <h4>Poin bahasan</h4><p>1) <strong>Penopang mekanis</strong>: menahan permukaan <em>overhang</em> datar agar tidak jatuh ke serbuk; 2) <strong>Penjangkar termal</strong>: menahan tegangan sisa tarik agar ujung komponen tidak melengkung naik (<em>curl</em>) menabrak <em>recoater</em>; 3) <strong>Penyalur panas (heat sink)</strong>: mengalirkan panas laser menuju <em>build plate</em> baja agar tidak terjadi <em>overheating/dross</em>; Tanpa <em>support</em> yang kuat di tepi bawah, komponen logam bisa terangkat dan merusak bilah <em>recoater</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Heat sink</em>; <em>anchoring</em>; <em>curl</em> = tepi melengkung ke atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pasang <em>support</em> solid/kaku di seluruh tepi bawah kritis yang rawan melengkung. 2) Pastikan sambungan <em>support</em> ke <em>build plate</em> kuat dan tidak lepas saat <em>recoating</em>. 3) Evaluasi luas kontak terhadap kemudahan pemotongan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen balok panjang 100 mm dengan overhang tepi tipis sering terangkat di 5 mm pertama; penambahan <em>block support</em> bergigi menambatkan tepi dengan aman hingga selesai cetak. Latihan: sebutkan perbedaan paling mendasar fungsi <em>support</em> di SLM dibanding FDM plastik. (Kunci: menahan tegangan sisa logam dan berfungsi sebagai <em>heat sink</em>). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi termomekanik tegangan <em>support</em> tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip DfAM dari Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <em>support</em> berbatang sangat tipis pada paduan titanium bertegangan sisa tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Jenis Support Umum: Block, Cone/Pin, Tree, dan Solid</h3></summary>
  <p><strong>Catatan:</strong> Memilih bentuk <em>support</em> paling pas sesuai akses pemotongan dan kebutuhan kekuatan termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan dan kemudahan pelepasan keempat tipe <em>support</em> logam.</p>
  <h4>Poin bahasan</h4><p><em>Block/grid support</em>: paling umum, cepat dibuat, kuat menahan <em>warping</em> namun meninggalkan jejak garis saat dilepas; <em>Cone/pin support</em>: hemat material dan mudah dipatahkan untuk area ringan; <em>Tree/branch support</em>: akses baik di ruang sempit dan meminimalkan luas kontak permukaan; <em>Solid/extruded support</em>: dipakai pada beban termal ekstrem untuk penyaluran panas maksimal (sering dipotong <em>wire EDM</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Block support</em>; <em>tree support</em>; <em>teeth</em> = gigi penyambung tipis ke komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih <em>block</em> dengan <em>teeth</em> tipis untuk area luas mudah dijangkau gerinda. 2) Gunakan <em>tree</em> di sekitar saluran kompleks agar mudah dicapai. 3) Hindari <em>solid support</em> kecuali sangat diperlukan karena mahal saat pemotongan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti <em>solid support</em> seluas 400 mm² menjadi <em>block support</em> berkerapatan garis 20% memangkas volume material <em>support</em> hingga 80% dan mempercepat pemotongan manual secara drastis. Latihan: tipe <em>support</em> mana yang paling sulit dilepas dengan tangan sehingga umumnya butuh <em>wire EDM</em>? (Kunci: <em>solid support</em>). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lisensi modul perangkat lunak generator <em>support</em> komersial.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi biaya pelepasan <em>support</em> di Bab 12 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menaruh <em>block support</em> rapat tepat di dalam lekukan dalam yang tidak terjangkau tang atau gerinda.</p>
  </details>
  <details>
  <summary><h3>C. Desain Gigi Support (Teeth) dan Perforasi Pembuangan Serbuk</h3></summary>
  <p><strong>Catatan:</strong> Memudahkan pemisahan <em>support</em> dari komponen tanpa merobek permukaan benda asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur parameter tinggi gigi, celah, dan lubang perforasi pada dinding <em>block support</em>.</p>
  <h4>Poin bahasan</h4><p><em>Teeth</em> memperkecil luas sambungan tepat di titik temu dengan komponen agar mudah dipatahkan/digerinda; Tinggi <em>offset</em> dari <em>build plate</em> (umumnya 3–5 mm) memberi ruang potong aman untuk gergaji pita/<em>wire EDM</em>; Berikan lubang perforasi pada dinding <em>block support</em> agar serbuk tak leleh dapat keluar tuntas saat <em>depowdering</em>; Jangan menempelkan <em>support</em> langsung ke <em>build plate</em> jika bagian bawah akan dipotong kawat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Teeth height/width</em> [mm]; <em>plate offset</em> [mm]; <em>perforation</em> = lubang keluar serbuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan tinggi <em>build offset</em> minimal 3–5 mm untuk kelonggaran potong <em>wire EDM</em>. 2) Pastikan perforasi aktif di dinding <em>support</em> tertutup. 3) Sesuaikan lebar kontak gigi (0,2–0,4 mm) menurut sifat paduan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan <em>build offset</em> 4 mm dan tebal kawat EDM 0,25 mm, terdapat ruang sisa 3,75 mm yang aman sehingga kawat tidak menyentuh dasar komponen maupun <em>build plate</em> terlalu rapat. Latihan: mengapa komponen struktural jarang dicetak langsung menempel 0 mm di atas <em>build plate</em>? (Kunci: sulit dipotong tanpa menggerus dimensi dasar komponen). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Parameter <em>teeth</em> optimal bergantung pada merek perangkat lunak <em>prep</em> (Magics/Netfabb).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pelepasan bersih di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa melubangi <em>block support</em> sehingga puluhan gram serbuk mahal terjebak di dalamnya.</p>
  </details>
  <details>
  <summary><h3>D. Aksesibilitas Pelepasan Support (Design for Removal)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah jebakan klasik: <em>support</em> sukses mencetak komponen tetapi mustahil dibersihkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap <em>support</em> memiliki jalur pandang dan jalur alat potong (<em>line-of-sight</em>).</p>
  <h4>Poin bahasan</h4><p>Gunakan prinsip <em>line-of-sight</em>: bila Anda tidak bisa melihatnya dari luar dengan mata/lampu, alat potong juga sulit menjangkaunya; Hindari menempatkan <em>support</em> pada permukaan kosmetik atau toleransi ketat tanpa <em>machining allowance</em>; Periksa apakah komponen cukup kaku menahan gaya dorong pahat/gerinda saat melepas <em>support</em>; Dokumentasikan urutan pemotongan <em>support</em> untuk tim <em>post-processing</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Line-of-sight</em> = jalur akses alat lurus; <em>fixture risk</em> = risiko bengkok saat pemotongan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Putar model 3D bersama operator <em>post-processing</em> sebelum mencetak. 2) Hapus atau pindahkan <em>support</em> yang terjebak di dalam rongga tak terjangkau. 3) Tambahkan ruang kerja minimum untuk kawat EDM atau pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang desainer memangkas waktu lepas <em>support</em> dari 3 jam menjadi 25 menit (-86,1% waktu!) hanya dengan memutar orientasi sehingga <em>support</em> pindah ke sisi datar luar. Latihan: hitung penghematan menit jika waktu pelepasan turun dari 120 menit menjadi 30 menit. (Kunci: 90 menit / -75%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO 17295:2023, Part positioning, coordinates and orientation).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pemrograman <em>wire EDM</em> 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 langsung dengan <em>post-processing</em> Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui desain <em>support</em> otomatis dari perangkat lunak tanpa meninjau jalur akses pelepasan.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Support pada SLS Polimer (Umumnya Supportless)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan mengapa SLS polimer nyaris tidak memakai <em>support</em> namun tetap punya perhatian khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep <em>powder cage/sintered frame</em> saat dibutuhkan pada SLS.</p>
  <h4>Poin bahasan</h4><p>Hamparan serbuk PA12 padat hangat bertindak sebagai penyangga merata di bawah permukaan datar; Komponen kecil sangat banyak bisa dikelompokkan dalam sangkar tipis (<em>sinter box</em>) agar mudah diangkat saat pembersihan; Jaga jarak antar-part ≥ 2–3 mm agar tidak terjadi peleburan tidak sengaja (<em>thermal bleed</em>); Tanpa <em>support</em>, biaya <em>post-processing</em> SLS jauh lebih murah daripada SLM logam.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Thermal bleed</em> = panas berlebih menyatukan part berdekatan; <em>sinter box</em> = wadah jaring cetak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Atur jarak <em>nesting</em> 3D antar-part minimal 2–3 mm. 2) Hindari menumpuk penampang masif tepat di atas bagian tipis yang rentan melengkung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam satu ruang cetak SLS dapat diletakkan 60 klip kecil dalam satu <em>sinter box</em> yang sekaligus menjaga tidak ada bagian kecil hilang saat <em>blasting</em>. Latihan: sebutkan jarak aman minimum antar-part yang disarankan untuk mencegah <em>thermal bleed</em> pada SLS. (Kunci: 2–3 mm). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>
  <h4>Batas Cakupan</h4><p>Penutup blok desain &amp; <em>support</em> sebelum masuk ke operasi ruang cetak Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke Bab 9 (Persiapan Mesin &amp; Ruang Cetak).</p>
  <h4>Kesalahan umum</h4><p>Menyalin struktur <em>block support</em> logam SLM ke berkas cetak SLS polimer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Persiapan Mesin, Build Plate, dan Atmosfer Ruang Cetak</h2></summary>
<p><strong>Catatan:</strong> Menjalankan daftar periksa pra-cetak sesuai standar ISO/ASTM 52904:2024 agar pekerjaan berdurasi puluhan jam tidak gagal di tengah jalan.</p>
  <details>
  <summary><h3>A. Inspeksi dan Kalibrasi Build Plate &amp; Recoater Blade</h3></summary>
  <p><strong>Catatan:</strong> Memastikan bidang dasar cetak rata, bersih, dan bebas kontaminasi sebelum serbuk pertama ditebarkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan prosedur perataan (<em>leveling</em>) dan inspeksi <em>recoater</em> sebelum memulai setiap <em>build</em>.</p>
  <h4>Poin bahasan</h4><p>Permukaan <em>build plate</em> wajib bebas oli, gemuk, sidik jari, dan bekas goresan dalam (ISO/ASTM 52904:2024); Periksa kerataan <em>plate</em> (umumnya <em>flatness</em> < 0,05–0,10 mm) agar lapisan pertama melekat merata; Inspeksi visual <em>recoater blade</em>: bebas gompal, retak, atau sisa percikan logam; Catat komposisi material <em>build plate</em> (wajib kompatibel secara metalurgi dengan serbuk!).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Flatness</em> = kerataan permukaan pelat [mm]; <em>recoater clearance</em> = jarak nol bilah terhadap pelat [μm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bersihkan <em>plate</em> dengan pelarut bersih (misal isopropanol) sebelum dipasang. 2) Lakukan <em>zeroing</em> kerataan <em>recoater</em>. 3) Uji satu-dua lapisan sebaran serbuk kering (<em>dry spread</em>) untuk memastikan mulus tanpa garis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah <em>recoater</em> gompal selebar 0,2 mm akan meninggalkan garis kosong terus-menerus di sepanjang tinggi komponen 50 mm; mengganti bilah seharga kecil menyelamatkan <em>build</em> bernilai puluhan juta rupiah. Latihan: mengapa material <em>build plate</em> harus kompatibel dengan serbuk cetak SLM? (Kunci: agar lapisan pertama dapat menyatu baik tanpa retak/kontaminasi). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemesinan perataan ulang <em>build plate</em> bekas pakai.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kesiapan alat dari Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Memakai <em>build plate</em> berdebu atau berminyak bekas pemotongan gergaji tanpa pembersihan.</p>
  </details>
  <details>
  <summary><h3>B. Atmosfer Gas Inert (Argon/Nitrogen) dan Kontrol Oksigen</h3></summary>
  <p><strong>Catatan:</strong> Mencegah oksidasi kolam leleh yang membuat komponen rapuh dan berlubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis gas inert sesuai paduan dan memverifikasi kestabilan kadar O2 sepanjang cetak.</p>
  <h4>Poin bahasan</h4><p>Paduan reaktif (Titanium Ti-6Al-4V, Aluminium AlSi10Mg): wajib <strong>Argon</strong> (Titanium bisa bereaksi dengan Nitrogen!); Baja tahan karat (SS316L) dan beberapa baja perkakas: sering dapat memakai <strong>Nitrogen</strong> yang lebih ekonomis; Target kadar oksigen ruang cetak umumnya <strong>< 0,1% (1.000 ppm)</strong> bahkan < 0,05% untuk Titanium kritis; Pantau tekanan positif ringan ruang cetak untuk mencegah udara luar merembes masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>O2_lim = batas kadar oksigen ruang [% atau ppm]; <em>purging</em> = pembilasan gas inert.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi silinder/jaringan gas inert cukup untuk seluruh durasi cetak (+cadangan 25%). 2) Bilas ruang sampai O2 stabil di bawah batas. 3) Verifikasi tidak ada kebocoran <em>seal</em> pintu ruang cetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk <em>build</em> berdurasi 20 jam dengan konsumsi gas 10 L/menit, dibutuhkan 20 × 60 × 10 = 12.000 L (12 m³) gas; dengan cadangan 25%, siapkan minimal 15 m³. Latihan: gas inert mana yang wajib dipakai untuk Ti-6Al-4V? (Kunci: Argon). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan jaringan perpipaan gas kriogenik pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjaga kualitas kimia selama proses cetak Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengganti Argon dengan Nitrogen saat mencetak Titanium demi menghemat biaya gas.</p>
  </details>
  <details>
  <summary><h3>C. Arah dan Kecepatan Aliran Gas Laminar</h3></summary>
  <p><strong>Catatan:</strong> Memastikan asap (<em>plume</em>) dan percikan (<em>spatter</em>) langsung tersapu bersih keluar dari jalur laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kondisi <em>filter</em> gas resirkulasi dan keseragaman kecepatan aliran melintasi hamparan serbuk.</p>
  <h4>Poin bahasan</h4><p>Aliran terlalu lambat: asap <em>plume</em> menggantung menghalangi laser → terjadi LoF lokal; Aliran terlalu kencang: serbuk halus beterbangan mengacaukan kerataan lapisan; Filter <em>condensate/soot</em> yang jenuh menurunkan tekanan aliran dan wajib diganti tepat waktu; Arah <em>scan</em> ideal bergerak berlawanan arah tiupan gas agar laser selalu menembak area bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>v_gas = kecepatan aliran gas laminar [m/s]; ΔP_filter = penurunan tekanan filter gas [mbar/Pa].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek pembacaan ΔP_filter sebelum mulai cetak. 2) Pastikan kipas resirkulasi stabil pada kecepatan spesifikasi mesin. 3) Pastikan <em>nozzle</em> aliran gas bebas tumpukan debu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan ΔP_filter dari 5 mbar ke 35 mbar menandakan filter sudah kotor; penggantian filter mencegah turunnya kecepatan aliran gas dan menjaga kepadatan tetap di atas 99,5%. Latihan: apa dampak langsung bila aliran gas inert di atas bed terlalu lambat? (Kunci: asap/<em>plume</em> menghalangi sinar laser dan memicu porositas lokal). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi aerodinamika ruang cetak penuh.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pencegahan <em>spatter</em> Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan filter gas kotor melampaui batas agar tidak perlu membeli elemen filter baru.</p>
  </details>
  <details>
  <summary><h3>D. Pemanasan Awal Build Plate (Preheating) dan Stabilisasi Suhu</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi perbedaan suhu antara kolam leleh dan dasar cetak sehingga tegangan sisa turun drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan waktu tunggu stabilisasi termal (<em>soak time</em>) sebelum laser pertama ditembakkan.</p>
  <h4>Poin bahasan</h4><p>Suhu <em>preheat</em> umum SLM: 80–200°C (tergantung paduan dan kapasitas mesin; baja perkakas tertentu bisa lebih tinggi); Jangan langsung mencetak begitu angka sensor baru menyentuh target — beri <em>soak time</em> 15–30 menit agar suhu pelat merata; Pada SLS polimer, <em>warm-up</em> bertahap bisa memakan 1,5–3 jam untuk menstabilkan seluruh hamparan bed; Catat suhu aktual awal dan tren selama <em>build</em> di log mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>T_preheat = suhu dasar pelat [°C]; <em>soak time</em> = waktu stabilisasi termal [menit].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Aktifkan pemanas pelat sesuai resep paduan. 2) Tunggu hingga suhu stabil ±2°C selama <em>soak time</em>. 3) Baru jalankan penyebaran lapisan pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan <em>preheat</em> pelat baja perkakas dari 30°C menjadi 180°C menurunkan gradien suhu puncak hingga ~150 K dan mengurangi risiko retak dingin secara signifikan. Latihan: mengapa waktu tunggu stabilisasi (<em>soak time</em>) diperlukan setelah sensor suhu baru mencapai angka target? (Kunci: agar distribusi panas di seluruh permukaan pelat merata). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Rincian metalurgi transformasi fasa martensit berada pada rumpun Perlakuan Panas.</p>
  <h4>Keterkaitan</h4><p>Mendukung pencegahan <em>warping</em> Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Melewati fase <em>preheat</em> karena ingin cepat memulai proses cetak.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Akhir Pra-Cetak (Go / No-Go Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada satu pun syarat kritis terlewat sebelum menekan tombol <em>Start Build</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan verifikasi 6 poin <em>Go/No-Go</em> yang ditandatangani operator sebelum cetak malam/akhir pekan.</p>
  <h4>Poin bahasan</h4><p>1) Berkas <em>build</em> terverifikasi versi terbaru &amp; <em>build plate</em> bersih/rata; 2) Bilah <em>recoater</em> baik &amp; <em>dry spread</em> serbuk 2 lapisan mulus; 3) Jumlah serbuk cukup (+cadangan minimal 20% tinggi total komponen); 4) Gas inert cukup (+cadangan 25%) &amp; O2 sudah di bawah ambang aman; 5) Filter gas &amp; <em>optical window</em> bersih; 6) Suhu <em>preheat</em> stabil.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Go/No-Go gate</em>; cadangan serbuk (+20%); cadangan gas (+25%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung estimasi kebutuhan serbuk = volume ruang <em>build</em> × ρ_app × 1,2. 2) Centang keenam poin. 3) Simpan daftar cek bersama log produksi untuk keterlacakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tinggi total <em>build</em> 100 mm pada pelat 250×250 mm = volume bed 6.250 cm³; dengan ρ_app SS316L 4,2 g/cm³, butuh 26,25 kg serbuk (+20% cadangan → siapkan 31,5 kg). Latihan: berapa kg serbuk disiapkan untuk volume bed 4.000 cm³ dengan ρ_app = 2,5 g/cm³ (+20% cadangan)? (Kunci: 12,0 kg). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment).</p>
  <h4>Batas Cakupan</h4><p>Menutup tahap persiapan menuju pemantauan cetak Bab 10.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memulai cetak <em>unattended</em> Jumat sore tanpa memastikan kecukupan gas inert sampai Senin pagi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemantauan In-Situ Selama Proses Cetak dan Penanganan Masalah</h2></summary>
<p><strong>Catatan:</strong> Mengawasi jalannya pencetakan lapis demi lapis untuk mendeteksi cacat sebaran serbuk atau gangguan laser sedini mungkin.</p>
  <details>
  <summary><h3>A. Pemantauan Kamera Hamparan Serbuk (Powder Bed Monitoring)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan garis kosong, gumpalan, atau bagian mencuat sebelum <em>recoater</em> menabrak dan merusak pekerjaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan foto lapisan (<em>pre-</em> dan <em>post-exposure</em>) untuk memverifikasi kerataan tiap lapisan.</p>
  <h4>Poin bahasan</h4><p>Deteksi cacat <em>short-feed</em> (serbuk kurang sehingga bagian belakang pelat tak tertutup penuh); Deteksi goresan garis <em>recoater</em> akibat bilah gompal atau partikel <em>spatter</em> besar; Deteksi bagian menonjol (<em>curl/edge lifting</em>) yang tampak berkilau saat terkena cahaya samping; Bila cacat meluas beruntun, hentikan <em>build</em> lebih awal guna menghemat jam mesin &amp; serbuk.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Short-feed</em> = kekurangan serbuk satu lapisan; <em>pre/post-exposure image</em> = citra sebelum dan sesudah tembak laser.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Aktifkan perekaman foto otomatis pada tiap lapisan. 2) Periksa beberapa lapisan pertama (0–20) secara langsung sebelum meninggalkan mesin. 3) Simpan log foto sebagai bukti kualitas komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lapisan ke-120 dari 3.000 lapisan (4% selesai), kamera mendeteksi <em>short-feed</em> 30% permukaan pelat; menghentikan proses saat itu menghemat 24 jam waktu mesin dan puluhan kg serbuk leleh terbuang! Latihan: berapa % waktu cetak terbuang jika gangguan terdeteksi di lapisan 300 dari 3.000? (Kunci: 10%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengembangan model <em>deep learning</em> visi komputer penuh.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti kesiapan pra-cetak Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan cetak tanpa memantau 10–20 lapisan awal di mana mayoritas kegagalan <em>setup</em> terjadi.</p>
  </details>
  <details>
  <summary><h3>B. Pemantauan Emisi Kolam Leleh (Melt Pool Monitoring — Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali peran sensor <em>photodiode</em> dan pirometer koaksial dalam menangkap fluktuasi energi laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja sinyal intensitas cahaya kolam leleh untuk melacak anomali lokal.</p>
  <h4>Poin bahasan</h4><p><em>Photodiode</em> koaksial merekam intensitas radiasi kolam leleh ribuan kali per detik; Lonjakan sinyal berlebih dapat menandakan <em>overheating/keyhole</em> atau <em>edge swelling</em>; Penurunan sinyal tajam dapat menandakan <em>plume</em> menghalangi laser atau daya <em>drift</em>; Gunakan sebagai indikator penapisan (<em>screening</em>) lokasi yang perlu dicek <em>CT scan</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Photodiode</em> = sensor cahaya kolam leleh; <em>coaxial</em> = searah sumbu sinar laser; <em>drift</em> = pergeseran daya [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan peta warna intensitas lapisan terhadap rata-rata <em>golden build</em>. 2) Tandai titik anomali berulang di koordinat (X, Y, Z) yang sama. 3) Verifikasi dengan uji <em>NDT</em> pasca-cetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: anomali intensitas rendah terdeteksi berulang pada kuadran kanan belakang pelat (Z = 15–20 mm); inspeksi mengungkap <em>optical window</em> mulai kotor di sisi tersebut. Latihan: sebutkan satu penyebab optis jika intensitas radiasi kolam leleh turun di seluruh permukaan bed. (Kunci: <em>optical window</em> kotor atau <em>drift</em> daya laser). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pengolahan sinyal sensor frekuensi MHz internal pabrikan.</p>
  <h4>Keterkaitan</h4><p>Mendukung evaluasi mutu <em>in-process</em> di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peta <em>melt pool</em> hijau berarti komponen 100% bebas cacat tanpa validasi <em>NDT/density</em>.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Log Mesin: Oksigen, Tekanan, dan Daya Laser</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi gangguan lingkungan ruang cetak yang langsung merusak sifat mekanis paduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas peringatan untuk parameter log waktu-nyata (O2, ΔP_filter, suhu plate, P_actual).</p>
  <h4>Poin bahasan</h4><p>Fluktuasi O2 di atas batas (misal > 0,1%) dapat membuat komponen titanium rapuh (<em>embrittlement</em>); Kenaikan ΔP_filter mendadak menandakan filter gas mulai penuh debu; Turunnya daya laser terukur dibanding <em>set-point</em> mengubah E_v menuju rezim LoF; Seluruh log mesin wajib diarsipkan bersama nomor lot serbuk.</p>
  <h4>Definisi &amp; notasi</h4><p>O2_log = tren oksigen ruang [%]; P_act/P_set = rasio daya aktual terhadap <em>set-point</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Atur batas alarm kuning dan merah pada panel kontrol mesin. 2) Cek kembali seluruh grafik log segera setelah <em>build</em> selesai. 3) Tulis laporan penyimpangan bila ada parameter melewati batas selama lebih dari beberapa menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lonjakan O2 sesaat menjadi 0,35% akibat silinder gas habis pada jam ke-18 berpotensi mengoksidasi lapisan tersebut menjadi bidang lemah; log membantu menentukan apakah part perlu diuji <em>NDT</em> ekstra atau ditolak. Latihan: berapa rasio P_act/P_set bila daya aktual turun ke 270 W dari <em>set-point</em> 300 W? (Kunci: 0,90 atau -10%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemeliharaan kalibrasi internal <em>laser power meter</em> pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterlacakan ISO/ASTM 52904:2024.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sistem lanjut mencetak berjam-jam setelah muncul peringatan kebocoran gas atau O2 tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Recoater Crash dan Gangguan Listrik Sesaat</h3></summary>
  <p><strong>Catatan:</strong> Mengambil keputusan tepat apakah sebuah <em>build</em> masih aman dilanjutkan atau wajib diulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan protokol penanganan berhenti darurat (<em>build pause</em>) tanpa menyembunyikan garis cacat.</p>
  <h4>Poin bahasan</h4><p>Bila <em>recoater</em> menabrak tepi melengkung (<em>curl</em>), periksa tinggi tonjolan sebelum melanjutkan; Mengikis tonjolan tipis kadang berhasil, tetapi bila <em>stop</em> berlangsung lama, terjadi garis dingin (<em>witness line</em>) antar-lapisan; Pada komponen kritis dirgantara/medis, <em>build interruption</em> di luar batas standar sering memicu penolakan part; Selalu catat nomor lapisan Z tempat <em>pause</em> terjadi beserta durasinya.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Recoater crash</em> = benturan bilah; <em>witness line</em> = garis bekas jeda antar-lapisan; <em>build interruption</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi apakah penyebab benturan berupa <em>curl</em> termal atau serbuk menggumpal. 2) Ganti bilah <em>recoater</em> bila sompel. 3) Dokumentasikan lapisan Z dan putuskan <em>lanjut untuk non-kritis</em> atau <em>abort untuk kritis</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jeda listrik selama 45 menit pada lapisan 1.000 (Z = 30 mm) menurunkan suhu pelat dari 150°C ke 65°C — menyebabkan risiko delaminasi tepat di garis Z = 30 mm. Latihan: mengapa lokasi ketinggian lapisan Z saat jeda wajib dicatat pada laporan produksi? (Kunci: agar area rawan cacat dapat difokuskan saat inspeksi <em>NDT</em>). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur darurat kebakaran logam penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemantauan Bab 10 dengan keputusan mutu Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan cetak diam-diam setelah listrik padam lama tanpa mencatatnya di laporan komponen.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Awal Hasil Cetak Sebelum Depowdering</h3></summary>
  <p><strong>Catatan:</strong> Merekam informasi penting begitu pintu mesin dibuka agar akar masalah mudah dilacak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan dokumentasi visual kondisi permukaan hamparan dan komponen tepat setelah <em>build</em> selesai.</p>
  <h4>Poin bahasan</h4><p>Periksa apakah ruang cetak sudah dingin aman (< 40°C) sebelum pintu dibuka penuh (mencegah oksidasi/kebakaran!); Foto seluruh pelat dari beberapa sudut sebelum serbuk disedot; Amati warna permukaan: warna pelangi/hitam gelap di area logam menandakan oksidasi atau <em>overheating</em>; Tandai posisi komponen (X, Y) sesuai peta <em>build</em> sebelum dilepas.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cool-down</em> = pendinginan aman ruang cetak [°C]; <em>heat tint</em> = perubahan warna oksida permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tunggu suhu ruang turun aman di bawah ambang paduan. 2) Ambil foto dokumentasi pelat. 3) Periksa apakah ada tanda <em>warping</em>, <em>curl</em>, atau <em>support</em> patah sebelum masuk ruang <em>depowdering</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen Ti-6Al-4V yang keluar dengan warna kuning keemasan–biru menandakan kebocoran oksigen selama cetak atau ruang dibuka terlalu panas. Latihan: mengapa komponen Titanium tidak boleh langsung terkena udara saat suhu masih 300°C? (Kunci: cepat teroksidasi/rapuh dan berisiko kebakaran debu). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Menutup tahap proses cetak menuju <em>depowdering</em> dan <em>post-processing</em> Bab 12.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke Bab 11 (Kualifikasi &amp; Standar).</p>
  <h4>Kesalahan umum</h4><p>Langsung menyedot serbuk dan memotong komponen tanpa pernah memotret posisi awal pada <em>build plate</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kualifikasi Peralatan, Proses, dan Aplikasi Kritis (ISO/ASTM 52904 &amp; TS 52930)</h2></summary>
<p><strong>Catatan:</strong> Memahami syarat agar komponen PBF logam dipercaya untuk sektor dirgantara, medis, energi, dan keselamatan kritis.</p>
  <details>
  <summary><h3>A. Prinsip IQ, OQ, dan PQ pada Mesin PBF-LB/M (ISO/ASTM TS 52930:2021)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketiga tahap kualifikasi mesin agar pengoperasian konsisten dan dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tujuan <em>Installation</em>, <em>Operational</em>, dan <em>Performance Qualification</em> pada lini cetak logam.</p>
  <h4>Poin bahasan</h4><p>IQ (<em>Installation Qualification</em>): verifikasi mesin terpasang sesuai spesifikasi (gas, listrik, <em>grounding</em>, lingkungan); OQ (<em>Operational Qualification</em>): uji parameter kunci mesin (akurasi daya laser, fokus, Z-axis, kontrol O2, <em>optical alignment</em>); PQ (<em>Performance Qualification</em>): membuktikan mesin + serbuk + parameter menghasilkan komponen memenuhi syarat mutu secara berulang; Rujukan: ISO/ASTM TS 52930:2021 dan ISO/ASTM 52904:2024.</p>
  <h4>Definisi &amp; notasi</h4><p>IQ/OQ/PQ = tiga tahap kualifikasi mesin PBF-LB; <em>repeatability</em> = keterulangan hasil antar-<em>build</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Selesaikan IQ saat mesin baru tiba. 2) Lakukan OQ berkala (terutama pasca-perbaikan laser/optik). 3) Jalankan PQ dengan kupon uji di beberapa lokasi pelat (tengah &amp; 4 sudut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam uji PQ, 3 <em>build</em> berturut-turut masing-masing mencetak 5 kupon kepadatan (1 tengah + 4 sudut = 15 sampel); seluruh 15/15 sampel wajib mencapai ρ_rel ≥ 99,5%. Latihan: bila 14 dari 15 kupon lulus uji PQ, berapa persen tingkat kelulusannya? (Kunci: 93,3%). (Sumber: ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aturan sertifikasi khusus FAA/EASA atau FDA medis penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kesiapan mesin Bab 9 dengan standar aplikasi kritis.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencetak komponen produksi kritis setelah servis ganti laser tanpa melakukan uji ulang OQ.</p>
  </details>
  <details>
  <summary><h3>B. Pemeliharaan Preventif Terjadwal Mesin PBF (ISO/ASTM 52904:2024)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kestabilan daya laser, akurasi sumbu Z, dan atmosfer agar mutu komponen tidak meluncur turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa verifikasi berkala energi laser, <em>optical alignment</em>, O2, dan gerakan sumbu Z.</p>
  <h4>Poin bahasan</h4><p>Verifikasi berkala daya laser aktual dengan <em>power meter</em> terkalibrasi (bukan hanya angka perangkat lunak); Pengecekan keselarasan bidang laser (<em>laser field alignment</em>); Kalibrasi sensor oksigen dan kerataan gerak sumbu Z; Mesin yang melewati jadwal pemeliharaan preventif tidak boleh dipakai untuk komponen kritis (ISO/ASTM 52904:2024).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Laser power check</em> [W]; <em>field alignment</em> [μm]; <em>preventive maintenance</em> (PM).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan interval PM harian, bulanan, dan tahunan sesuai manual + ISO/ASTM 52904:2024. 2) Catat hasil ukur daya aktual tiap kuartal. 3) Kunci status mesin ke <em>out of service</em> bila PM kritis jatuh tempo.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukuran <em>power meter</em> menemukan daya aktual 268 W saat layar software menunjukkan 300 W (<em>drift</em> -10,7% akibat lensa kotor/penuaan sumber) — pembersihan memulihkan daya ke 297 W (-1%). Latihan: hitung persen <em>drift</em> bila daya terukur 190 W dari target 200 W. (Kunci: -5,0%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur bongkar sumber laser pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi E_v Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan mesin produksi kritis melewati jadwal kalibrasi laser tahunan.</p>
  </details>
  <details>
  <summary><h3>C. Manufacturing Plan dan Keterlacakan Penuh (Traceability)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun dokumen riwayat yang memungkinkan setiap komponen dilacak balik hingga ke lot serbuk dan log mesinnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur <em>Manufacturing Plan</em> dan <em>batch record</em> untuk produksi SLM.</p>
  <h4>Poin bahasan</h4><p>Catat nomor lot serbuk (<em>virgin</em> maupun <em>reuse count</em>), komposisi bilah <em>recoater</em>, dan material <em>build plate</em>; Simpan <em>screenshot</em> atau arsip parameter perangkat lunak <em>build processor</em>; Rekam lokasi (X, Y, Z) komponen di pelat dan daftar <em>witness coupon</em> pendamping; Tautkan riwayat <em>post-processing</em> (<em>stress relief</em>, HIP, inspeksi NDT) ke nomor seri part.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Manufacturing Plan</em>; <em>reuse count</em> = jumlah daur ulang serbuk; <em>batch traceability</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat satu kode <em>build job</em> unik (misal SLM-2026-042). 2) Lampirkan sertifikat serbuk (CoA), log parameter, foto pelat, dan hasil uji kupon. 3) Simpan arsip terindeks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu batch komponen ditemukan gagal uji lelah, keterlacakan penuh memungkinkan tim mengisolasi tepat 12 komponen dari <em>build</em> SLM-2026-042 saja — bukan menarik seluruh 500 komponen tahun berjalan! Latihan: sebutkan empat informasi wajib yang dicatat pada <em>Manufacturing Plan</em> ISO/ASTM 52904:2024. (Kunci: lot serbuk, komposisi bilah <em>recoater</em>, parameter mesin, dan lokasi komponen). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem ERP manajemen mutu penuh ISO 9001/AS9100.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan uji mekanis Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampur komponen dari dua <em>build</em> berbeda di satu kotak tanpa penandaan kode produksi.</p>
  </details>
  <details>
  <summary><h3>D. Peran Witness Coupon (Kupon Uji Pendamping) di Setiap Build</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat material aktual tiap <em>build</em> tanpa harus merusak komponen produksi asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan spesimen densitas, tarik, dan kimia pada posisi representatif di atas <em>build plate</em>.</p>
  <h4>Poin bahasan</h4><p>Cetak minimal 1–2 kubus kepadatan (<em>density cube</em>, misal 10×10×10 mm) pada setiap <em>build</em> kritis; Untuk produksi bersertifikasi, sertakan batang tarik pada orientasi XY dan Z sekaligus; Proses kupon uji <strong>bersamaan</strong> dengan komponen (termasuk siklus <em>stress relief</em> dan HIP yang sama!); Jangan menempatkan seluruh kupon di satu sudut yang paling baik saja.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Witness coupon</em> = spesimen uji pendamping; <em>density cube</em> [10×10×10 mm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Sebar kupon di zona berbeda pelat (<em>tengah</em> dan <em>sudut berseberangan</em>). 2) Beri kode timbul kecil pada tiap kupon sesuai posisinya. 3) Masukkan ke tungku <em>stress relief</em> bersama part asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah <em>build</em> berisi 6 braket titanium menyertakan 2 kubus densitas dan 4 batang tarik (2 XY + 2 Z); volume kupon hanya ~3% dari total <em>build</em> tetapi menjamin bukti mutu 100% batch! Latihan: mengapa <em>witness coupon</em> wajib ikut masuk ke tungku <em>stress relief</em> bersama komponen asli? (Kunci: agar riwayat termal dan sifat mekanisnya identik). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Prosedur uji tarik ASTM E8 dibahas di bidang Material dan Pengujian.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan rilis mutu Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memotong dan menguji kupon <em>as-built</em> terpisah dari komponen yang sudah mengalami <em>stress relief</em>.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Uji Kepatuhan Standar Utama PBF Logam</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh acuan standar yang dikutip pada dokumen proyek sudah tepat dan mutakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek konsistensi penggunaan ISO/ASTM 52900:2021, 52904:2024, 52907:2019, TS 52930:2021, dan ISO 17295:2023.</p>
  <h4>Poin bahasan</h4><p>Terminologi baku: ISO/ASTM 52900:2021 (dikonfirmasi 2025); Proses kritis PBF logam: ISO/ASTM 52904:2024 (menggantikan 2019); Karakterisasi serbuk logam: ISO/ASTM 52907:2019; Kualifikasi mesin: ISO/ASTM TS 52930:2021; koordinat/orientasi: ISO 17295:2023.</p>
  <h4>Definisi &amp; notasi</h4><p>Edisi standar aktif; <em>revision control</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Audit templat SOP perusahaan terhadap daftar edisi di atas. 2) Ganti rujukan lama (seperti 52900:2015 atau 52904:2019). 3) Verifikasi persyaratan tambahan spesifik sektor pelanggan (misal dirgantara/medis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memperbarui 4 dari 4 rujukan standar di dokumen kualifikasi internal (100% mutakhir) menghilangkan temuan ketidaksesuaian saat audit pelanggan. Latihan: sebutkan nomor standar pengganti ISO/ASTM 52904:2019. (Kunci: ISO/ASTM 52904:2024). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders; ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment; ISO 17295:2023, Part positioning, coordinates and orientation).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok kualifikasi menuju <em>post-processing</em> Bab 12.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengutip ISO/ASTM 52900:2015 yang sudah ditarik pada spesifikasi pengadaan baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Post-Processing Tahap 1: Depowdering, Stress Relief, &amp; Lepas Support</h2></summary>
<p><strong>Catatan:</strong> Mengeluarkan komponen dari ruang serbuk dengan aman dan melepaskan tegangan sisa sebelum pemotongan agar bebas distorsi.</p>
  <details>
  <summary><h3>A. Prosedur Depowdering dan Pemulihan Serbuk Bersih</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan seluruh serbuk tak meleleh dari permukaan dan rongga internal tanpa kontaminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan langkah <em>depowdering</em> tertutup (<em>glove box</em> atau <em>vacuum station</em>) secara aman.</p>
  <h4>Poin bahasan</h4><p>Sedot serbuk sisa dari sekeliling komponen terlebih dahulu sebelum mengangkat <em>build plate</em>; Gunakan getaran ringan, putaran, dan hembusan gas inert (untuk logam reaktif) guna mengeluarkan serbuk dari rongga <em>escape hole</em>; Timbang komponen sebelum dan sesudah pembersihan rongga untuk mendeteksi <em>trapped powder</em>; Kirim serbuk bekas ke mesin ayak tertutup (<em>sieving</em>) untuk daur ulang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Depowdering</em> = pembersihan serbuk sisa; <em>glove box</em> = kotak sarung tangan inert.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan APD lengkap &amp; sistem vakum <em>explosion-proof</em>. 2) Kosongkan seluruh rongga dalam melalui lubang <em>escape</em> (Bab 7C). 3) Pastikan berat aktual mendekati berat CAD teoritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berat teoritis CAD sebuah <em>manifold</em> titanium 420 g, namun pasca-<em>depowdering</em> awal terbaca 475 g (+55 g selisih!) — tanda masih ada serbuk terjebak di saluran dalam yang wajib dibilas lagi. Latihan: bila berat CAD 300 g dan berat awal 336 g, berapa gram indikasi serbuk masih terjebak? (Kunci: 36 gram). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan kabin <em>depowdering</em> otomatis industri.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan lubang pembuangan serbuk yang didesain di Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Meniup serbuk titanium di ruang terbuka menggunakan udara bertekanan biasa.</p>
  </details>
  <details>
  <summary><h3>B. Stress Relief (Sekilas): Wajib Sebelum Potong dari Build Plate</h3></summary>
  <p><strong>Catatan:</strong> Mencegah komponen melengkung atau retak saat tegangan sisa internal dilepaskan secara mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan peran <em>stress relief</em> di urutan <em>post-processing</em> tanpa masuk ke metalurgi perlakuan panas penuh.</p>
  <h4>Poin bahasan</h4><p><em>Stress relief</em> dilakukan <strong>ketika komponen masih menempel di atas build plate</strong>; Fungsi: menurunkan tegangan sisa termal akibat pendinginan cepat SLM tanpa mengubah dimensi utama; Untuk paduan reaktif (Titanium), wajib memakai tungku <strong>vakum atau atmosfer gas inert</strong> (cegah oksidasi!); Batas tegas: diagram fasa, kurva TTT/CCT, dan <em>heat treatment</em> penuh berada pada rumpun <strong>Perlakuan Panas dan Pengerasan</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Stress relief</em> = pelepas tegangan sisa; <em>alpha-case</em> = lapisan oksida rapuh pada titanium.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan <em>depowdering</em> tuntas agar tidak ada serbuk tersinter di dalam rongga saat dipanaskan! 2) Masukkan komponen + pelat + <em>witness coupon</em> ke tungku sesuai resep paduan. 3) Dinginkan terkendali hingga suhu aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melewatkan <em>stress relief</em> pada komponen titanium sepanjang 180 mm menimbulkan pelengkungan ujung hingga 2,2 mm saat dipotong kawat, sedangkan komponen yang di-<em>stress relief</em> melengkung kurang dari 0,15 mm (-93% distorsi!). Latihan: mengapa <em>depowdering</em> wajib tuntas sebelum pelat masuk ke tungku <em>stress relief</em>? (Kunci: agar serbuk sisa di rongga tidak ikut tersinter menempel permanen). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Siklus suhu dan metalurgi perlakuan panas lengkap dirujuk ke rumpun Perlakuan Panas dan Pengerasan.</p>
  <h4>Keterkaitan</h4><p>Menjawab risiko <em>warping</em> Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan komponen ke tungku <em>stress relief</em> saat serbuk masih mengisi saluran pendingin internal.</p>
  </details>
  <details>
  <summary><h3>C. Pemotongan dari Build Plate: Wire EDM vs Bandsaw</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode pemisahan komponen dari pelat baja sesuai tingkat presisi dan kekerasan paduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan akurasi, lebar potongan (<em>kerf</em>), dan biaya antara <em>wire EDM</em> dan gergaji pita (<em>bandsaw</em>).</p>
  <h4>Poin bahasan</h4><p><em>Wire EDM</em>: sangat presisi, bebas gaya potong mekanis, lebar <em>kerf</em> tipis (~0,2–0,3 mm), cocok untuk paduan keras (Ti, Inconel) &amp; part kompleks; <em>Bandsaw</em>: jauh lebih cepat dan murah untuk bagian sederhana/kokoh atau baja lunak; Pastikan tinggi <em>build offset</em> (3–5 mm di Bab 8C) mencukupi agar potongan tidak memakan dasar part; <em>Build plate</em> bekas dipotong lalu diratakan ulang (<em>surface grinding</em>) untuk dipakai kembali.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Wire EDM</em> = pemotongan kawat pelepasan listrik; <em>kerf</em> = lebar celah potong [mm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan <em>wire EDM</em> untuk komponen kritis, tipis, atau bertegangan sisa tinggi. 2) Gunakan <em>bandsaw</em> bila toleransi dasar longgar dan ada <em>stock</em> tebal. 3) Bersihkan pelat dari sisa geram/air sebelum disimpan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>build plate</em> setebal 25 mm dapat diratakan ulang sebesar 0,5 mm tiap selesai cetak; sebelum mencapai batas tipis 15 mm, pelat tersebut dapat dipakai ulang (25 - 15) / 0,5 = 20 siklus cetak! Latihan: berapa siklus pakai ulang pelat 30 mm (batas min 20 mm) bila tiap <em>grinding</em> memakan 1,0 mm? (Kunci: 10 siklus). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup panduan pemrograman mesin <em>wire EDM</em> detail.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan <em>plate offset</em> yang disiapkan di Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Memotong komponen titanium tipis menggunakan gergaji pita kasar hingga terpelintir.</p>
  </details>
  <details>
  <summary><h3>D. Pelepasan Support Manual vs Mekanis dan Risiko Kerusakan</h3></summary>
  <p><strong>Catatan:</strong> Melepaskan sisa <em>support</em> dengan rapi tanpa meninggalkan lekukan (<em>gouge</em>) atau merusak fitur halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih perkakas tangan atau pemesinan sesuai kekuatan dan aksesibilitas <em>support</em>.</p>
  <h4>Poin bahasan</h4><p><em>Block support</em> ber-<em>teeth</em> tipis biasanya dilepas bertahap dengan tang potong, pahat datar, lalu dihaluskan gerinda halus; Jangan menarik paksa <em>support</em> besar searah fitur dinding tipis (berisiko merobek part); Untuk <em>solid support</em>, gunakan <em>milling CNC</em> atau <em>wire EDM</em>; Gunakan kacamata pelindung dan vakum debu logam saat menggerinda sisa <em>support</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Gouge</em> = bekas cukilan/lecet permukaan; <em>witness mark</em> = sisa bekas titik <em>support</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Potong <em>support</em> bertahap dari sisi luar menuju tengah. 2) Hindari menggerinda terlalu dalam ke permukaan datum presisi. 3) Periksa visual di bawah cahaya terang setelah selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada area berluas 1.000 mm², pelepasan manual <em>teeth support</em> memakan ~30 menit, sedangkan <em>solid support</em> butuh 2 jam <em>milling</em> (biaya 4× lebih tinggi). Latihan: sebutkan satu risiko utama saat mencongkel paksa <em>support</em> yang menempel di dekat dinding tipis 0,8 mm. (Kunci: dinding bengkok atau sobek). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik pengelasan perbaikan cacat permukaan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti akses <em>line-of-sight</em> dari Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan debu hasil penggerindaan paduan aluminium/titanium menumpuk di bawah meja kerja.</p>
  </details>
  <details>
  <summary><h3>E. Hot Isostatic Pressing (HIP) — Sekilas untuk Aplikasi Kritis</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran HIP dalam menutup pori internal mikro dan meningkatkan ketahanan lelah (<em>fatigue</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan investasi tambahan HIP benar-benar diperlukan pada komponen SLM.</p>
  <h4>Poin bahasan</h4><p>HIP memanaskan komponen pada suhu tinggi (di bawah titik leleh) sekaligus menekan merata dengan <strong>gas Argon bertekanan sangat tinggi</strong> (~100 MPa / 1.000 bar); Menutup porositas internal tertutup (gas/<em>keyhole</em>/<em>LoF</em> kecil) sehingga densitas mendekati <strong>99,99%</strong>; Tidak mampu menutup pori yang terhubung langsung ke permukaan (<em>surface-connected pores</em>); Batas tegas: metalurgi penuh &amp; standar ASTM F3301/<em>heat treatment</em> lanjutan dirujuk ke bidang Material.</p>
  <h4>Definisi &amp; notasi</h4><p>HIP = Hot Isostatic Pressing; tekanan tipikal ~100 MPa (~1.000 bar) dalam gas Argon.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi apakah komponen bekerja pada beban <em>high-cycle fatigue</em> atau keselamatan nyawa (dirgantara, implan medis). 2) Bila ya, pertimbangkan HIP sebelum <em>finish machining</em> akhir. 3) Verifikasi ulang densitas kupon pendamping pasca-HIP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: densitas relatif komponen Inconel meningkat dari 99,6% (<em>as-built</em>, 0,4% pori) menjadi ~99,99% pasca-HIP — memangkas volume rongga internal sebesar ~97,5%! Latihan: apakah HIP mampu menutup retak yang terbuka langsung hingga ke permukaan luar komponen? (Kunci: tidak, gas bertekanan masuk ke dalam celah tersebut). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Siklus metalurgi HIP dan <em>aging</em> penuh berada pada rumpun Perlakuan Panas dan Pengerasan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian <em>post-processing</em> tahap 1 menuju <em>finishing</em> Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira HIP dapat memperbaiki geometri benda yang sudah melengkung (<em>warped</em>) parah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Post-Processing Tahap 2: Permukaan, Toleransi, &amp; Finishing</h2></summary>
<p><strong>Catatan:</strong> Meningkatkan kekasaran permukaan <em>as-built</em> dan memproses ulang bidang presisi agar komponen siap dirakit.</p>
  <details>
  <summary><h3>A. Karakteristik Kekasaran Permukaan As-Built SLM vs SLS</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan permukaan hasil PBF terasa lebih kasar dibanding permukaan bubut atau cetak injeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rentang Ra <em>as-built</em> antara SLM, SLS, dan proses CNC.</p>
  <h4>Poin bahasan</h4><p>SLM <em>as-built</em> samping: Ra ≈ 6–12 μm (akibat serbuk setengah meleleh menempel &amp; <em>stair-stepping</em>); SLS PA12 <em>as-built</em>: Ra ≈ 5–10 μm (bertekstur pasir halus); Pembanding CNC <em>milling/turning</em>: lazim Ra ≈ 0,8–3,2 μm; Permukaan <em>down-skin</em> (<em>overhang</em>) hampir selalu lebih kasar daripada dinding vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>Ra = kekasaran rata-rata aritmetika [μm]; <em>partially melted powder</em> = partikel menempel separuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan kekasaran target di gambar kerja dengan kemampuan <em>as-built</em>. 2) Tandai area mana saja yang benar-benar membutuhkan penghalusan agar biaya tidak membengkak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen SLM ber-Ra 10 μm yang dituntut memiliki dudukan <em>O-ring</em> (Ra ≤ 1,6 μm) membutuhkan penurunan kekasaran minimal 84% melalui pemesinan akhir/<em>polishing</em>. Latihan: hitung persen penurunan Ra bila permukaan diperhalus dari 10 μm menjadi 2 μm. (Kunci: 80%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO 17295:2023, Part positioning, coordinates and orientation).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran metrologi profilometer rinci berada pada rumpun Metrologi dan Inspeksi Teknik.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti prediksi <em>stair-stepping</em> Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menuntut seluruh permukaan organik luar memiliki Ra = 0,8 μm tanpa menyebut cara <em>finishing</em>-nya.</p>
  </details>
  <details>
  <summary><h3>B. Penghalusan Permukaan Mekanis: Media Blasting, Tumbling, &amp; Polishing</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode penghalusan paling ekonomis untuk permukaan luar maupun saluran dalam sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan <em>sand/bead blasting</em>, <em>mass finishing</em>, dan <em>chemical/electro polishing</em>.</p>
  <h4>Poin bahasan</h4><p><em>Shot/bead blasting</em>: cepat membuang serbuk menempel lepas dan menyeragamkan tekstur <em>matte</em>; <em>Mass finishing/tumbling</em>: efisien menghaluskan banyak part kecil sekaligus di dalam drum bergetar; <em>Chemical / abrasive flow machining (AFM)</em>: mampu menghaluskan saluran pendingin internal yang tak terjangkau tangan; Hati-hati: <em>blasting</em> berlebihan dapat menumpulkan sudut tajam atau mengikis dinding tipis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Bead blasting</em>; <em>AFM</em> = Abrasive Flow Machining; <em>matte finish</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan <em>blasting</em> ringan untuk seluruh part pasca-lepas <em>support</em>. 2) Pilih AFM atau <em>chemical polishing</em> hanya bila saluran internal butuh aliran fluida lancar. 3) Ukur ulang dimensi kritis setelah penghalusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>bead blasting</em> dapat menurunkan Ra SLM dari ~10 μm ke ~5–6 μm dalam 5–10 menit, sedangkan <em>polishing</em> mekanis lanjutan menurunkannya di bawah 1,0 μm. Latihan: metode penghalusan apa yang mampu menjangkau saluran pendingin internal melengkung pada cetakan SLM? (Kunci: <em>Abrasive Flow Machining</em>/AFM atau <em>chemical polishing</em>). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup formulasi kimia asam <em>electropolishing</em> berbahaya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi <em>finishing</em> di Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <em>shot blasting</em> bertekanan ekstrem pada sirip pendingin tipis 0,5 mm.</p>
  </details>
  <details>
  <summary><h3>C. Pemesinan Akhir CNC (Hybrid Finish Machining)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kebebasan bentuk SLM dengan ketepatan dimensi dan ulir standar CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan datum dan pemotongan tipis pada <em>machining allowance</em> yang sudah disiapkan (Bab 7D).</p>
  <h4>Poin bahasan</h4><p>Gunakan datum/lubang pengikat yang sudah dirancang pada model CAD cetak; Lakukan pemotongan tipis bertahap pada <em>allowance</em> 0,5–1,5 mm (waspada paduan keras seperti Ti/Inconel); Gunakan <em>tapping/threading</em> atau <em>reaming</em> untuk ulir dan lubang pasak presisi; Catat waktu set-up CNC (sering lebih mahal daripada pemotongannya sendiri karena bentuk organik!).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Finish machining</em>; datum penjepitan; <em>allowance</em> [0,5–1,5 mm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan <em>probe</em> CNC memindai posisi fisik komponen hasil cetak sebelum pahat memotong. 2) Potong <em>allowance</em> hingga dimensi nominal &amp; GD&amp;T terpenuhi. 3) Bersihkan beram dan cairan pendingin tuntas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen braket ber-allowance +1,0 mm pada 2 dudukan baut hanya membutuhkan 20 menit pemesinan CNC untuk mencapai toleransi ketat ±0,02 mm (dibanding ±0,15 mm <em>as-built</em>). Latihan: mengapa pemeriksaan <em>probing</em> awal di mesin CNC penting untuk komponen hasil SLM? (Kunci: memastikan offset cetak/distorsi kecil tidak membuat pahat memotong meleset). (Sumber: ISO 17295:2023, Part positioning, coordinates and orientation; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Rincian parameter kecepatan potong CNC dibahas di cabang Teknologi Pemesinan dan CNC.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan tambahan daging logam dari Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Langsung memotong tanpa memverifikasi kesesuaian datum antara model cetak dan mesin CNC.</p>
  </details>
  <details>
  <summary><h3>D. Finishing Khusus SLS Polimer (Dyeing, Vapor Smoothing, &amp; Coating)</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki estetika, kerapatan air/gas, dan ketahanan aus permukaan SLS PA12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode <em>finishing</em> polimer sesuai kebutuhan fungsional produk.</p>
  <h4>Poin bahasan</h4><p><em>Dyeing</em> (pewarnaan celup): populer untuk membuat part PA12 abu-abu menjadi hitam/warna solid tahan gores; <em>Vapor smoothing</em>: meratakan permukaan berpori SLS agar mengilap dan kedap air/mudah dibersihkan; <em>Clear/PU coating</em> atau sisipan ulir (<em>heat-set/threaded insert</em>) untuk sambungan baut berulang; Tidak meninggalkan <em>support marks</em> sehingga waktu <em>finishing</em> SLS jauh lebih cepat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Dyeing</em> = pewarnaan celup; <em>vapor smoothing</em> = penghalusan uap pelarut; <em>threaded insert</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bersihkan debu PA12 dengan <em>bead blast</em> terlebih dahulu. 2) Lakukan <em>dyeing</em> atau <em>vapor smoothing</em> sesuai fungsi. 3) Pasang sisipan ulir kuningan bila baut akan sering dibuka-pasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proses <em>vapor smoothing</em> dapat menurunkan kekasaran permukaan SLS PA12 dari Ra ≈ 7 μm menjadi Ra ≈ 1,5 μm (-78,6%) sekaligus menutup pori permukaan mikro. Latihan: sebutkan dua keuntungan utama <em>vapor smoothing</em> pada komponen SLS medis/pangan. (Kunci: permukaan halus mudah dibersihkan dan lebih kedap air). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup panduan bahan kimia pelarut bertekanan khusus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan SLS vs SLM dari Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mencetak ulir polimer kecil lalu membongkar-pasang baut logam berulang hingga dol.</p>
  </details>
  <details>
  <summary><h3>E. Pembersihan Akhir, Pelabelan, dan Pengemasan Komponen</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan atau pencampuran komponen bernilai tinggi setelah seluruh proses selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pemeriksaan kebersihan akhir dan penandaan seri sebelum pengiriman.</p>
  <h4>Poin bahasan</h4><p>Pastikan tidak ada serbuk/cairan <em>cutting oil</em> tersisa di saluran dalam (uji bilas/hembus kering); Beri penandaan permanen (<em>laser marking</em> nomor seri/lot) pada area non-kritis; Gunakan busa pelindung agar permukaan hasil <em>polishing/CNC</em> tidak tergores; Lampirkan dokumen <em>CoC</em> (<em>Certificate of Conformance</em>) dan riwayat <em>build</em> sesuai ISO/ASTM 52904:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><em>CoC</em> = Certificate of Conformance; <em>laser marking</em> = penandaan seri permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi kebersihan visual dan dimensi kritis. 2) Cocokkan nomor seri dengan lembar <em>traveler</em>. 3) Kemas dengan pelindung lembap bila komponen sensitif korosi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengiriman 10 komponen titanium bernilai puluhan juta rupiah dilengkapi 10 nomor seri terukir dan 1 berkas <em>CoC</em> merujuk <em>build</em> SLM-2026-042. Latihan: sebutkan dua informasi yang wajib tercantum pada paket dokumentasi pengiriman komponen kritis. (Kunci: nomor seri/lot dan referensi <em>build/CoC</em>). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok <em>post-processing</em> menuju pemilihan material Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengirim part SLM tanpa membersihkan sisa cairan pendingin dan serbuk dari lubang dalam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Material Utama untuk PBF Logam dan Polimer</h2></summary>
<p><strong>Catatan:</strong> Mengenali karakter cetak, keunggulan, dan perhatian khusus dari lima paduan logam dan dua polimer utama industri.</p>
  <details>
  <summary><h3>A. Baja Tahan Karat (SS316L) dan Baja Perkakas (Maraging/H13)</h3></summary>
  <p><strong>Catatan:</strong> Memilih baja SLM yang seimbang antara ketahanan korosi, kekuatan, dan kemudahan cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan <em>preheat</em> dan risiko retak antara SS316L dan baja perkakas keras.</p>
  <h4>Poin bahasan</h4><p>SS316L: sangat ramah cetak, ulet, tahan korosi; cocok untuk komponen kimia, pangan, dan prototipe fungsional; Maraging Steel (18Ni-300): kekuatan sangat tinggi pasca-<em>aging</em>; favorit untuk cetakan injeksi (<em>conformal cooling</em>); H13: tahan panas tinggi namun rawan retak tegangan sisa — wajib <em>preheat</em> lebih tinggi; Semua baja SLM umumnya dapat memakai gas <strong>Nitrogen</strong> (kecuali spesifikasi khusus meminta Argon).</p>
  <h4>Definisi &amp; notasi</h4><p>SS316L = austenitik tahan karat; Maraging = baja nikel kuat tinggi; σ_y = kekuatan luluh [MPa].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan SS316L sebagai material awal pembelajaran/validasi mesin. 2) Pilih Maraging untuk <em>mold insert</em> berkanal pendingin dalam. 3) Cek resep <em>stress relief</em> dan <em>aging</em> bersama ahli metalurgi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>yield strength</em> SS316L hasil SLM (<em>as-built</em>) umumnya mencapai 450–550 MPa — jauh lebih tinggi dibanding SS316L anil tempa (~200–250 MPa) berkat butir sangat halus pendinginan cepat! Latihan: berapa kali lipat kekuatan luluh 500 MPa dibanding 250 MPa? (Kunci: 2,0 kali). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders).</p>
  <h4>Batas Cakupan</h4><p>Perlakuan panas <em>aging</em> penuh berada pada rumpun Perlakuan Panas dan Pengerasan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat material dengan parameter Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mencetak baja perkakas karbon tinggi tanpa <em>preheat</em> hingga muncul retak sepanjang dasar pelat.</p>
  </details>
  <details>
  <summary><h3>B. Titanium (Ti-6Al-4V) untuk Dirgantara dan Medis</h3></summary>
  <p><strong>Catatan:</strong> Mengelola paduan ringan berketahanan tinggi yang sangat sensitif terhadap oksigen dan tegangan sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami syarat wajib Argon, kontrol O2 ketat, dan stress relief pada Ti-6Al-4V.</p>
  <h4>Poin bahasan</h4><p>Rasio kekuatan-ke-berat sangat unggul (ρ ≈ 4,43 g/cm³), biokompatibel untuk implan ortopedi/dental; Reaktivitas tinggi: <strong>wajib Argon</strong> dengan kadar O2 sangat rendah (sering < 0,05–0,1%); Tegangan sisa sangat tinggi → <em>support</em> kokoh dan <em>stress relief</em> vakum wajib sebelum pemotongan; Harga serbuk tinggi sehingga pemulihan/pengayakan serbuk sangat krusial.</p>
  <h4>Definisi &amp; notasi</h4><p>Ti-6Al-4V (Grade 5 / Grade 23 ELI); ρ = 4,43 g/cm³; <em>ELI</em> = Extra Low Interstitial.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi pasokan Argon murni dan keutuhan <em>seal</em> ruang cetak. 2) Gunakan tungku vakum untuk <em>stress relief</em> (cegah <em>alpha-case</em>). 3) Terapkan disiplin <em>powder traceability</em> (ISO/ASTM 52907).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti braket baja (ρ = 7,9 g/cm³) menjadi Ti-6Al-4V (ρ = 4,43 g/cm³) dengan volume sama memangkas berat sebesar (7,9 - 4,43) / 7,9 = 43,9%! Latihan: berapa berat komponen titanium bervolume 50 cm³? (Kunci: 221,5 gram). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders).</p>
  <h4>Batas Cakupan</h4><p>Persyaratan regulasi implan medis berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keselamatan debu Bab 5E dan HIP Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Memanaskan Ti-6Al-4V pada tungku udara biasa saat <em>stress relief</em> sehingga permukaan menjadi rapuh.</p>
  </details>
  <details>
  <summary><h3>C. Paduan Aluminium (AlSi10Mg) untuk Komponen Ringan &amp; Termal</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi sifat pantul laser tinggi dan konduktivitas panas cepat pada paduan aluminium cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kebutuhan daya laser, bahaya kelembapan serbuk, dan keunggulan AlSi10Mg.</p>
  <h4>Poin bahasan</h4><p>Sangat ringan (ρ ≈ 2,67 g/cm³) dan konduktivitas termal baik — favorit untuk <em>heat exchanger</em>, otomotif, dan <em>drone</em>; Reflektivitas tinggi menuntut daya laser cukup stabil dan parameter terkontrol; Sangat higroskopis (mudah menyerap uap air yang memicu <strong>porositas hidrogen</strong>!); Wajib penyimpanan kering dan pembersihan debu kelas D ekstra hati-hati.</p>
  <h4>Definisi &amp; notasi</h4><p>AlSi10Mg; ρ = 2,67 g/cm³; <em>hydrogen porosity</em> = pori akibat kelembapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Simpan serbuk aluminium di ruang/wadah kering tertutup rapat. 2) Pastikan sistem <em>exhaust</em> gas laminar kuat karena <em>spatter/plume</em> aluminium cukup intens. 3) Gunakan pemadam Kelas D di dekat area mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen <em>heat sink</em> aluminium 100 cm³ hanya berbobot 267 g, jauh lebih ringan dibanding tembaga (896 g, hemat berat 70,2%!). Latihan: hitung berat komponen AlSi10Mg bervolume 200 cm³. (Kunci: 534 gram). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup paduan aluminium tempa 7075/6061 yang rawan retak panas pada SLM standar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek keselamatan Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kaleng serbuk aluminium terbuka semalaman di ruang lembap.</p>
  </details>
  <details>
  <summary><h3>D. Superalloy Nikel (Inconel 718/625) untuk Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan keunggulan SLM untuk mencetak geometri kompleks yang sangat sulit dimesin dengan CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami tantangan <em>work hardening</em>, kerapatan tinggi, dan biaya <em>post-processing</em> paduan nikel.</p>
  <h4>Poin bahasan</h4><p>Tahan suhu ekstrem (> 600°C) dan korosi berat — andalan turbin gas, nosel roket, dan minyak/gas; Sangat sulit dimesin secara konvensional (<em>hard-to-machine</em>), sehingga <em>near-net-shape</em> SLM menghemat banyak pahat CNC; Densitas tinggi (ρ ≈ 8,19 g/cm³ untuk IN718) membuat berat serbuk di pelat cukup besar; Wajib <em>stress relief</em> dan <em>precipitation hardening</em> sesuai spesifikasi suhu kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>IN718 / IN625; ρ ≈ 8,19 g/cm³; <em>near-net-shape</em> = bentuk hampir jadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan SLM untuk bentuk rumit internal dan minimalkan luas <em>support</em> karena sangat keras saat dipotong. 2) Jadwalkan <em>wire EDM</em> untuk pemisahan pelat. 3) Ikuti resep perlakuan panas pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencetak nosel berkanal dalam dari IN718 memangkas pemakaian bahan awal sebesar 65% dibanding membubut blok pejal IN718 yang mahal. Latihan: berapa berat 100 cm³ IN718 pejal? (Kunci: 819 gram). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Metalurgi presipitasi fasa γ'/γ" berada di rumpun Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kelayakan ekonomi pada Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Mengira <em>support</em> IN718 mudah dipatahkan dengan tang tangan biasa seperti aluminium.</p>
  </details>
  <details>
  <summary><h3>E. Polimer Utama SLS: PA12 (Nylon 12), PA11, dan TPU</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi gambaran material dengan opsi polimer fungsional tanpa <em>support</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara PA12, PA11, dan TPU menurut kekakuan, keuletan, dan kelenturan.</p>
  <h4>Poin bahasan</h4><p>PA12 (<em>Nylon 12</em>): standar industri SLS, serbaguna, penyerapan air rendah, stabil secara dimensi; PA11 (<em>Nylon 11</em>): berbasis hayati, jauh lebih ulet (<em>impact resistant</em>), cocok untuk <em>living hinge</em> &amp; komponen tahan bentur; TPU (<em>elastomer</em>): fleksibel/karet untuk <em>gasket</em>, <em>duct</em> lentur, dan bantalan; Semua memakai prinsip <em>refresh ratio</em> serbuk baru (<em>virgin</em>) yang terkelola (Bab 5D).</p>
  <h4>Definisi &amp; notasi</h4><p>PA12; PA11; TPU = <em>Thermoplastic Polyurethane</em>; <em>refresh ratio</em> [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih PA12 untuk casing/braket fungsional umum. 2) Pilih PA11 bila komponen rawan benturan. 3) Uji kembali <em>refresh ratio</em> secara konsisten untuk menjaga permukaan halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PA12 dengan campuran 40% <em>virgin</em> dan 60% <em>used</em> menjaga keseimbangan mutu dan biaya pada produksi <em>batch</em> menengah. Latihan: polimer SLS mana yang paling cocok untuk engsel lentur tipis (<em>living hinge</em>)? (Kunci: PA11). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok material menuju inspeksi &amp; uji mutu Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai PA12 daur ulang 100% tanpa serbuk baru hingga permukaan menjadi kasar seperti kulit jeruk (<em>orange peel</em>).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Inspeksi Mutu, Densitas, dan Uji Non-Destruktif (NDT)</h2></summary>
<p><strong>Catatan:</strong> Memastikan komponen hasil cetak benar-benar memenuhi kepadatan, dimensi, dan bebas cacat internal sebelum dipakai.</p>
  <details>
  <summary><h3>A. Pengukuran Densitas: Metode Archimedes vs Potongan Metalografi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua metode standar untuk membuktikan komponen SLM mencapai target ≥ 99,5% padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung densitas relatif Archimedes serta memahami keterbatasannya dibanding analisis citra mikroskop.</p>
  <h4>Poin bahasan</h4><p>Metode <strong>Archimedes</strong>: menimbang sampel di udara (m_air) dan di dalam cairan (m_liq) — cepat, murah, non-destruktif untuk kubus kecil; Rumus: ρ_sampel = [m_air / (m_air - m_liq)] × ρ_liq; lalu ρ_rel = (ρ_sampel / ρ_teoritis) × 100%; Metode <strong>Metalografi</strong>: memotong, memoles, dan memotret penampang — dapat membedakan jenis cacat (LoF vs <em>keyhole</em>); Keduanya saling melengkapi pada kualifikasi OQ/PQ.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_rel = densitas relatif [%]; m_air = massa di udara [g]; m_liq = massa tercelup cairan [g].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan permukaan sampel bersih dari gelembung udara saat ditimbang tercelup. 2) Hitung ρ_sampel dan bandingkan dengan ρ_teoritis paduan. 3) Potong sampel bila dicurigai ada LoF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kubus SS316L (ρ_teoritis = 7,99 g/cm³) memiliki m_air = 7,96 g, m_liq = 6,96 g dalam air (ρ_liq = 1,00 g/cm³) → ρ_sampel = 7,96 / 1,00 = 7,96 g/cm³, maka ρ_rel = (7,96 / 7,99) × 100% = 99,6% (lulus!). Latihan: hitung ρ_rel bila ρ_sampel = 4,40 g/cm³ untuk Ti-6Al-4V (4,43 g/cm³). (Kunci: 99,3%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; Literatur LPBF / Agrawal &amp; Thoma, Volumetric Energy Density &amp; Defect Classification).</p>
  <h4>Batas Cakupan</h4><p>Persiapan kimia etsa metalografi penuh dirujuk ke bidang Material.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk memvalidasi <em>process window</em> Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan gelembung udara menempel pada kubus saat uji Archimedes sehingga densitas terbaca terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Uji Non-Destruktif (NDT): Radiografi, CT Scan, dan Dye Penetrant</h3></summary>
  <p><strong>Catatan:</strong> Menemukan cacat tersembunyi di dalam komponen mahal tanpa harus memotong atau merusaknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode NDT sesuai ukuran cacat, ketebalan dinding, dan kekritisan aplikasi.</p>
  <h4>Poin bahasan</h4><p><em>Dye Penetrant (PT)</em>: murah dan cepat untuk retak/pori terbuka di <strong>permukaan</strong> (perlu permukaan cukup halus!); <em>X-ray / Radiography (RT)</em>: cocok untuk mendeteksi rongga besar dan sisa serbuk terjebak; <em>Computed Tomography (CT scan)</em>: standar emas AM untuk memetakan pori mikro 3D dan geometri saluran internal rumit; Batas: CT scan mahal dan terbatas untuk komponen logam tebal besar (penetrasi sinar-X menurun).</p>
  <h4>Definisi &amp; notasi</h4><p>NDT = Non-Destructive Testing; CT = X-ray Computed Tomography; PT = Penetrant Testing.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan inspeksi visual &amp; PT pada permukaan luar. 2) Gunakan RT atau CT untuk memverifikasi komponen berongga/kritis. 3) Tetapkan batas ukuran pori terima/tolak dalam gambar kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemindaian CT komponen <em>manifold</em> mengungkap satu saluran pendingin Ø3 mm tersumbat 40% oleh <em>dross</em> — cacat internal yang mustahil terlihat dengan mata maupun <em>caliper</em> luar! Latihan: metode NDT mana yang paling cocok untuk memetakan geometri dan pori 3D di dalam komponen logam kompleks? (Kunci: CT scan). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kualifikasi operator NDT Level II/III (ISO 9712).</p>
  <h4>Keterkaitan</h4><p>Melengkapi hasil pemantauan <em>in-situ</em> Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <em>dye penetrant</em> pada permukaan <em>as-built</em> sangat kasar sehingga seluruh bagian tampak merah (<em>false indication</em>).</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi Dimensi: Caliper, CMM, dan 3D Optical Scanning</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi apakah komponen hasil cetak sesuai dengan toleransi geometri desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih alat ukur sesuai kompleksitas permukaan (prismatik vs organik bebas).</p>
  <h4>Poin bahasan</h4><p><em>Caliper/micrometer</em>: cepat untuk dimensi luar sederhana dan ketebalan dinding; CMM (<em>Coordinate Measuring Machine</em>): akurasi tinggi untuk bidang datum dan lubang hasil CNC; 3D Optical Scanner: ideal untuk membandingkan seluruh permukaan organik (<em>color deviation map</em>) terhadap model CAD; Suhu ruang ukur standar (20°C) penting untuk toleransi ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>CMM = Coordinate Measuring Machine; <em>color map</em> = peta deviasi warna 3D [mm].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Lakukan pengukuran cepat sebelum dan sesudah CNC akhir. 2) Pada bentuk organik, gunakan <em>3D scan</em> untuk melihat apakah terjadi <em>warping</em> melebihi batas. 3) Lampirkan laporan inspeksi ke berkas <em>CoC</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peta deviasi <em>3D scan</em> menunjukkan deviasi +0,35 mm pada satu ujung sayap (melewati batas ±0,20 mm), membantu insinyur memutuskan penambahan <em>support</em> pada <em>build</em> berikutnya. Latihan: alat ukur mana yang paling praktis untuk memeriksa <em>warping</em> keseluruhan pada braket organik? (Kunci: <em>3D optical scanner</em>). (Sumber: ISO 17295:2023, Part positioning, coordinates and orientation; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Rincian kalibrasi CMM dibahas di rumpun Metrologi dan Inspeksi Teknik.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pasca-<em>post-processing</em> Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kerataan bidang tipis lentur dengan menekan rahang <em>caliper</em> terlalu kuat.</p>
  </details>
  <details>
  <summary><h3>D. Uji Mekanis Dasar: Tarik dan Lelah (Fatigue — Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa cacat kecil di dekat permukaan jauh lebih berbahaya bagi umur lelah daripada kekuatan tarik statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan hasil uji tarik XY vs Z dari <em>witness coupon</em> (Bab 11D).</p>
  <h4>Poin bahasan</h4><p>Kekuatan tarik statis (UTS/YS) dapat tetap tinggi meski ada sedikit pori kecil (< 1%); Sebaliknya, kekuatan <strong>lelah (fatigue)</strong> sangat sensitif terhadap kekasaran permukaan <em>as-built</em> dan cacat LoF di dekat kulit luar; Wajib menguji orientasi XY dan Z serta membandingkan terhadap standar minimum paduan; Penghalusan permukaan dan HIP sangat efektif mengangkat umur lelah komponen SLM.</p>
  <h4>Definisi &amp; notasi</h4><p>UTS = Ultimate Tensile Strength [MPa]; YS = Yield Strength [MPa]; EL = Elongation [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji kupon pendamping yang sudah mengalami siklus termal sama. 2) Catat nilai UTS, YS, dan EL untuk kedua arah. 3) Bandingkan terhadap persyaratan spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah paduan cetak mencapai UTS = 1.020 MPa (memenuhi syarat > 950 MPa) namun <em>elongation</em> di arah Z hanya 4% (di bawah target 8%) akibat cacat LoF mikro. Latihan: sifat mekanis mana yang paling cepat anjlok bila ada cacat tajam di dekat permukaan komponen? (Kunci: umur lelah/<em>fatigue</em>). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Pengujian mekanis lengkap mengikuti standar ASTM/ISO pada bidang Material.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan orientasi cetak Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa nilai kekuatan tarik (UTS) tanpa pernah mengecek keuletan (<em>elongation</em>).</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Terima / Tolak dan Disposisi Komponen (NCR)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun keputusan mutu yang objektif saat ditemukan cacat atau deviasi dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan alur <em>Non-Conformance Report</em> (NCR): Terima Bersyarat, <em>Rework</em>, atau <em>Scrap</em>.</p>
  <h4>Poin bahasan</h4><p><em>Accept</em>: seluruh dimensi, NDT, dan kupon uji memenuhi spesifikasi; <em>Rework</em>: cacat permukaan/dimensi masih bisa diperbaiki (misal <em>re-machine</em> atau <em>blasting</em> ulang); <em>Scrap</em>: cacat internal kritis, delaminasi, atau <em>build interruption</em> di luar batas — jangan dikirim!; Setiap keputusan <em>NCR</em> wajib mencatat akar penyebab untuk mencegah terulang.</p>
  <h4>Definisi &amp; notasi</h4><p>NCR = Non-Conformance Report; <em>rework</em> vs <em>scrap</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Isolasi part bermasalah di zona karantina agar tidak tercampur. 2) Lakukan analisis akar penyebab (parameter, serbuk, atau mesin). 3) Dokumentasikan disposisi resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 1 dari 10 komponen pada satu <em>build</em> memiliki bekas goresan <em>recoater</em> dalam sehingga masuk <em>scrap</em> (tingkat hasil/<em>yield</em> batch = 90%); 9 part lainnya tetap lulus setelah inspeksi CT. Latihan: bila 2 dari 20 part ditolak saat inspeksi akhir, berapa persen <em>yield</em> batch tersebut? (Kunci: 90%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok mutu menuju aplikasi industri Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki part retak struktural kritis secara asal lalu mengirimnya tanpa laporan <em>NCR</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Nyata SLS dan SLM di Berbagai Industri</h2></summary>
<p><strong>Catatan:</strong> Memperlihatkan contoh penggunaan yang benar-benar memberi keunggulan teknis maupun ekonomi dibanding metode konvensional.</p>
  <details>
  <summary><h3>A. Cetakan Injeksi dengan Conformal Cooling (SLM)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa industri cetakan plastik menjadi salah satu pengguna paling cepat balik modal SLM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung manfaat pengurangan waktu siklus pendinginan dari saluran melengkung mengikuti bentuk produk.</p>
  <h4>Poin bahasan</h4><p>Pengeboran lurus konvensional tidak bisa mengikuti kontur rumit <em>mold core</em> → timbul <em>hot spot</em> dan waktu tunggu lama; SLM mencetak saluran <em>conformal cooling</em> yang jaraknya merata terhadap permukaan rongga cetakan; Dampak langsung: waktu pendinginan turun 20–40%, cacat <em>warping</em> plastik berkurang; Material andalan: baja Maraging (18Ni-300).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Conformal cooling</em> = saluran pendingin mengikuti kontur 3D; t_cycle = waktu siklus injeksi [detik].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi area cetakan dengan pendinginan paling lambat. 2) Desain saluran melengkung berjarak rata. 3) Verifikasi diameter dan akses <em>depowdering</em> saluran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah <em>mold insert</em> memangkas waktu siklus injeksi dari 30 detik menjadi 21 detik (-30%!), sehingga kapasitas mesin injeksi naik dari 120 menjadi 171 unit/jam. Latihan: hitung kenaikan output per jam jika waktu siklus turun dari 40 detik menjadi 30 detik. (Kunci: dari 90 menjadi 120 unit/jam, +33,3%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan sistem <em>runner/gate</em> cetakan injeksi plastik penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan desain lubang <em>teardrop</em> Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Mendesain saluran <em>conformal</em> terlalu kecil (< 3 mm) hingga tersumbat serbuk permanen.</p>
  </details>
  <details>
  <summary><h3>B. Komponen Dirgantara dan Konsolidasi Perakitan (Part Consolidation)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan puluhan bagian las/baut menjadi satu komponen cetak tunggal yang lebih ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai manfaat pengurangan bobot dan penghilangan titik sambungan rawan bocor.</p>
  <h4>Poin bahasan</h4><p>Satu braket atau <em>fuel nozzle</em> cetak mampu menggantikan 10–20 komponen rakitan terpisah; Menghilangkan sambungan las, baut, <em>gasket</em>, dan waktu perakitan manual; Pengurangan berat signifikan menghemat bahan bakar selama puluhan tahun masa pakai pesawat; Wajib kualifikasi ketat sesuai ISO/ASTM 52904:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Part consolidation</em> = penggabungan banyak sub-part; <em>buy-to-fly</em> = rasio bahan awal/akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftar seluruh komponen dalam satu rakitan yang punya fungsi berdekatan. 2) Evaluasi apakah bisa digabung jadi satu model cetak. 3) Bandingkan total biaya rakit + inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konsolidasi 15 komponen rakitan menjadi 1 bagian SLM menghemat 12 sambungan las/baut, menurunkan bobot 25%, dan memotong waktu perakitan dari 4 jam menjadi 20 menit. Latihan: sebutkan dua keuntungan teknis penggabungan banyak komponen menjadi satu bagian cetak. (Kunci: menghilangkan titik bocor/sambungan dan mengurangi berat/waktu rakit). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>
  <h4>Batas Cakupan</h4><p>Regulasi sertifikasi penerbangan (FAA/EASA) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan lattice Bab 7E dengan nilai bisnis.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan komponen yang justru sering perlu diganti terpisah saat pemeliharaan (<em>serviceability</em>).</p>
  </details>
  <details>
  <summary><h3>C. Implan Medis dan Alat Kesehatan Kustom (Ti-6Al-4V &amp; PA12)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kebebasan bentuk PBF untuk produk satu-per-satu sesuai anatomi pasien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan pori <em>lattice</em> pada implan tulang dan panduan bedah <em>SLS</em>.</p>
  <h4>Poin bahasan</h4><p>Implan ortopedi titanium berstruktur <em>lattice</em> permukaan mendorong pertumbuhan tulang alami (<em>osseointegration</em>); Kesesuaian anatomi pasien (<em>patient-specific</em>) dibuat langsung dari data CT/MRI; SLS PA12 banyak dipakai untuk <em>surgical guide</em> dan <em>prosthetic socket</em> ringan; Wajib biokompatibilitas, kebersihan tuntas dari serbuk, dan keterlacakan penuh.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Osseointegration</em> = penyatuan tulang ke permukaan berpori; <em>patient-specific</em> = kustom sesuai pasien.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan seluruh celah pori <em>lattice</em> dirancang mudah dibersihkan sebelum sterilisasi. 2) Terapkan keterlacakan lot penuh per pasien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: biaya cetak satu implan kustom hampir sama dengan komponen seri karena tidak membutuhkan cetakan (<em>tooling</em>) baru — solusi ideal untuk produksi volume = 1. Latihan: sebutkan satu alasan mengapa PBF sangat unggul untuk produk <em>patient-specific</em>. (Kunci: tidak memerlukan biaya <em>tooling</em>/cetakan khusus). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan klinis bedah atau regulasi alat kesehatan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan Ti-6Al-4V Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Mencetak struktur berpori medis tanpa memvalidasi pembersihan tuntas sisa serbuk di dalamnya.</p>
  </details>
  <details>
  <summary><h3>D. Penukar Panas Kompak dan Energi (Turbin/Manifold)</h3></summary>
  <p><strong>Catatan:</strong> Mencetak dinding tipis dan jalur fluida rumit untuk menaikkan luas perpindahan panas per volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan SLM menembus batas manufaktur <em>heat exchanger</em> konvensional.</p>
  <h4>Poin bahasan</h4><p>Luas permukaan perpindahan panas per volume jauh lebih tinggi berkat dinding tipis dan jalur <em>TPMS</em> (<em>gyroid</em>); Menghilangkan sambungan braze/las yang berpotensi bocor pada tekanan tinggi; Tantangan utama: kebersihan sisa serbuk di dalam inti dan uji kedap tekanan (<em>leak test</em>); Material populer: AlSi10Mg, SS316L, dan IN718.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Compact heat exchanger</em>; A/V = rasio luas permukaan terhadap volume [m²/m³].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Rancang jalur aliran dua fluida tanpa sudut mati tempat serbuk bisa terjebak. 2) Jalankan <em>pressure/leak test</em> pasca-pembersihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penukar panas <em>gyroid</em> AlSi10Mg mampu mencapai rasio A/V 2–3× lebih besar dibanding tabung konvensional pada ruang kemasan yang sama. Latihan: sebutkan uji wajib pasca-cetak untuk memastikan tidak ada kebocoran antar-jalur fluida pada <em>heat exchanger</em> SLM. (Kunci: <em>pressure/leak test</em>). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan perpindahan panas NTU detail merujuk buku <strong>Termofluida/Heat Exchanger</strong> terkait.</p>
  <h4>Keterkaitan</h4><p>Menerapkan DfAM Bab 7C–E.</p>
  <h4>Kesalahan umum</h4><p>Mendesain celah dinding pemisah fluida terlalu tipis (< 0,4 mm) sehingga muncul kebocoran mikro.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi SLS Polimer: Suku Cadang Akhir, Ducting, &amp; Jig Produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan kecepatan dan kebebasan <em>supportless</em> SLS PA12 untuk produksi <em>batch</em> kecil–menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kasus terbaik SLS pada otomasi pabrik (<em>end-of-arm tooling</em>) dan <em>housing</em> elektronik.</p>
  <h4>Poin bahasan</h4><p><em>Gripper</em> ringan robot (<em>end-of-arm tooling</em>) memangkas beban lengan robot; <em>Housing/enclosure</em> elektronik tahan bentur tanpa perlu biaya cetakan injeksi puluhan ribu dolar; <em>Ducting</em> udara kompleks yang dirakit menjadi satu potongan utuh; Cocok untuk produksi 10 hingga beberapa ratus unit.</p>
  <h4>Definisi &amp; notasi</h4><p>EOAT = <em>End-of-Arm Tooling</em>; <em>bridge production</em> = produksi jembatan sebelum <em>tooling</em> jadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung perbandingan biaya cetakan injeksi vs cetak SLS untuk target jumlah unit. 2) Manfaatkan <em>nesting</em> 3D untuk menurunkan biaya per part.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 150 buah <em>housing</em> kustom, cetak SLS PA12 (@Rp250 rb = Rp37,5 jt) jauh lebih murah dibanding membuat <em>mold</em> injeksi (Rp150 jt + biaya cetak = > Rp160 jt). Latihan: pada volume berapa kira-kira cetak SLS Rp250 rb/unit mulai setara dengan <em>mold</em> Rp150 jt + Rp50 rb/unit? (Kunci: 750 unit). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok aplikasi menuju perhitungan biaya Bab 17.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih SLM logam mahal untuk prototipe wadah sensor yang cukup memakai SLS PA12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Struktur Biaya Produksi PBF dan Estimasi Harga per Komponen</h2></summary>
<p><strong>Catatan:</strong> Membongkar komponen biaya nyata SLM/SLS agar estimasi proyek realistis dan tidak hanya terpaku pada harga serbuk.</p>
  <details>
  <summary><h3>A. Empat Komponen Utama Biaya Cetak PBF</h3></summary>
  <p><strong>Catatan:</strong> Memetakan porsi biaya mesin, bahan serbuk, tenaga kerja/post-processing, dan overhead/inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total biaya satu <em>build</em> menggunakan formula C_tot = C_machine + C_material + C_post + C_qa.</p>
  <h4>Poin bahasan</h4><p><strong>Biaya mesin</strong> (sering 40–60% total): depresiasi mesin mahal, perawatan, listrik, &amp; gas inert × jam <em>build</em>; <strong>Biaya material</strong> (15–30%): massa part + <em>support</em> + kehilangan ayakan/oksidasi × harga serbuk/kg; <strong>Biaya post-processing</strong> (15–30%): <em>depowdering</em>, <em>stress relief</em>, EDM, lepas <em>support</em>, CNC, HIP; <strong>Biaya QA/NDT</strong> (5–15%): uji kupon, CT scan, dan dokumentasi <em>CoC</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>C_machine = biaya jam mesin [Rp/jam]; C_material = biaya bahan [Rp]; C_post = biaya pasca-cetak [Rp]; C_qa = biaya mutu [Rp].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Estimasi jam <em>build</em> total (termasuk <em>warm-up</em>, paparan laser, dan <em>recoating</em>). 2) Hitung massa total dilebur (part + support). 3) Tambahkan biaya seluruh tahap pasca-cetak dan inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah <em>build</em> menelan biaya mesin Rp6 jt (50%), serbuk Rp2,4 jt (20%), <em>post-processing</em> Rp2,4 jt (20%), dan QA Rp1,2 jt (10%) → total Rp12 jt. Latihan: bila 4 komponen identik dicetak sekaligus dalam <em>build</em> tersebut, berapa biaya per komponen? (Kunci: Rp3,0 jt/unit). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup struktur akuntansi pajak dan margin penjualan komersial.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti perhitungan <em>build rate</em> Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung harga jual komponen SLM hanya dari berat gram × harga serbuk per gram.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Kepadatan Packing (Nesting) terhadap Biaya per Unit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa mencetak 1 komponen sendirian jauh lebih mahal per unit dibanding mengisi penuh <em>build plate</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan biaya tetap (<em>setup, purging, warm-up, stress relief</em>) yang terbagi ke banyak part.</p>
  <h4>Poin bahasan</h4><p>Biaya <em>setup</em>, <em>purging</em> gas, <em>warm-up</em>, <em>stress relief</em>, dan waktu <em>recoating</em> bersifat <strong>tetap per build</strong>; Saat mencetak 1 part, seluruh biaya tetap ditanggung satu unit itu saja; Menaikkan jumlah part per pelat dari 1 menjadi 10 dapat memotong biaya per unit hingga 40–60%; Tetap perhatikan jarak aman dan arah <em>plume</em> (Bab 6D).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Packing efficiency</em> = porsi pelat terisi [%]; <em>fixed cost per build</em> [Rp/<em>build</em>].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung total biaya tetap satu <em>build</em> (setup + gas + stress relief). 2) Bagi dengan jumlah part N. 3) Tambahkan biaya variabel bahan &amp; laser per part.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: biaya tetap satu <em>build</em> Rp4 jt + biaya variabel Rp1 jt/unit. Jika mencetak 1 unit = <strong>Rp5,0 jt/unit</strong>, tetapi jika 8 unit dimuat sekaligus = Rp4 jt/8 + Rp1 jt = <strong>Rp1,5 jt/unit</strong> (-70% lebih murah!). Latihan: hitung biaya per unit bila N = 4 unit pada contoh yang sama. (Kunci: Rp2,0 jt/unit). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO 17295:2023, Part positioning, coordinates and orientation).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penjadwalan antrean pesanan pelanggan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan tata letak <em>nesting</em> Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Memulai satu <em>build</em> besar 250×250 mm hanya untuk mencetak satu baut kecil.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Biaya Serbuk: Reuse, Scrap, dan Support</h3></summary>
  <p><strong>Catatan:</strong> Menekan pemborosan bahan termahal pada SLM tanpa mengorbankan standar kualitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih biaya nyata antara volume <em>support</em> kecil vs besar serta efek daur ulang.</p>
  <h4>Poin bahasan</h4><p>Setiap gram <em>support</em> yang dilebur menjadi limbah logam bekas yang nilainya sangat kecil dibanding harga serbuk baru; Serbuk sisa tak terlebur tetap bernilai tinggi asalkan diayak rapi dan dikontrol <em>reuse count</em>-nya; Memakai DfAM (sudut ≥ 45°) langsung memotong biaya bahan <strong>sekaligus</strong> biaya potong <em>support</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Support waste ratio</em> = m_support / m_part [%]; harga serbuk [Rp/kg].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Timbang massa <em>part</em> dan massa <em>support</em> dari perangkat lunak <em>slicer</em>. 2) Hitung biaya <em>support</em> = m_support × harga_serbuk. 3) Revisi orientasi bila rasio <em>support</em> > 25–30%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen titanium seharga Rp3 jt/kg memiliki massa <em>part</em> 400 g dan <em>support</em> 200 g (rasio 50%); biaya <em>support</em> saja Rp600 rb! Memutar orientasi memangkas <em>support</em> ke 60 g (hemat Rp420 rb bahan saja per unit). Latihan: hitung biaya bahan <em>support</em> 150 g pada harga serbuk Rp2 jt/kg. (Kunci: Rp300 ribu). (Sumber: ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Harga pasar serbuk berubah mengikuti komoditas global.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan DfAM Bab 7–8 ke efisiensi biaya.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan berat <em>support</em> yang terbuang menjadi geram saat menghitung biaya material.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Titik Impas (Breakeven): PBF vs CNC / Casting</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui secara kuantitatif hingga volume berapa SLM/SLS tetap lebih ekonomis dibanding metode konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah unit impas N_BE = C_tooling / (C_PBF - C_conv).</p>
  <h4>Poin bahasan</h4><p>Konvensional (casting/injeksi) butuh biaya cetakan (<em>tooling</em>) tinggi di awal namun biaya per unit murah; PBF tanpa <em>tooling</em> (<em>tooling = 0</em>), namun biaya per unit relatif datar; Oleh karena itu, PBF paling ekonomis untuk produksi volume kecil (N < N_BE) atau geometri sangat kompleks; Ubah angka bila nilai tambah <em>part consolidation</em> atau pengurangan berat ikut dihitung.</p>
  <h4>Definisi &amp; notasi</h4><p>N_BE = <em>breakeven volume</em> [unit]; C_tooling = biaya cetakan awal [Rp].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Estimasi biaya cetakan &amp; per unit metode konvensional. 2) Estimasi biaya per unit PBF. 3) Bagi C_tooling dengan selisih biaya per unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengecoran butuh cetakan Rp100 jt + Rp200 rb/unit; SLM berbiaya Rp1,2 jt/unit tanpa cetakan. Titik impas N_BE = 100 jt / (1,2 jt - 0,2 jt) = 100 unit. Di bawah 100 unit, SLM lebih murah! Latihan: hitung N_BE jika C_tooling = Rp60 jt, C_SLS = Rp400 rb, dan C_injeksi = Rp100 rb. (Kunci: 200 unit). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup nilai waktu pengiriman (<em>time-to-market</em>).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan pemilihan proses Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan SLM akan otomatis murah untuk produksi 50.000 unit sederhana.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Penghematan Biaya Lewat Strategi Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara paling cerdas menggabungkan SLM dan pemesinan konvensional di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih area mana yang harus dicetak kompleks dan mana yang tetap dikerjakan dengan mesin standar.</p>
  <h4>Poin bahasan</h4><p>Cetak <em>hanya</em> bagian yang kompleks (misal <em>mold insert</em> atas dengan <em>conformal cooling</em>) lalu pasang di atas blok baja konvensional; Kurangi tinggi Z dengan menumpuk di atas substrat logam siap pakai (<em>hybrid build</em>); Strategi hibrida mampu memangkas biaya mesin SLM hingga 40–60%.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Hybrid manufacturing</em> = gabungan SLM di atas substrat mesin konvensional.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan geometri komponen menjadi bagian dasar sederhana vs bagian atas rumit. 2) Kerjakan dasar di CNC terlebih dahulu. 3) Gunakan dasar tersebut sebagai tempat menumpuk fitur SLM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah <em>mold insert</em> setinggi 100 mm hanya memiliki fitur pendingin rumit di 30 mm teratas; mencetak 30 mm di atas blok baja 70 mm memangkas waktu dan biaya SLM sebesar 70%! Latihan: berapa % tinggi SLM dihemat jika 60 mm dasar dikerjakan CNC dari total 100 mm? (Kunci: 60%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan kalibrasi posisi nol sangat presisi di atas substrat pra-mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup blok biaya menuju kesimpulan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencetak blok baja pejal raksasa di mesin SLM padahal fitur rumitnya hanya di ujung atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peta Jalan Adopsi PBF dan Daftar Uji Kesiapan Akhir Buku 14</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh materi Buku 14 menjadi panduan praktis memulai atau meningkatkan mutu produksi SLS dan SLM.</p>
  <details>
  <summary><h3>A. Tahapan Adopsi PBF Logam untuk Pabrik Baru (4 Langkah)</h3></summary>
  <p><strong>Catatan:</strong> Memandu organisasi mulai dari outsourcing jasa hingga mengoperasikan mesin SLM sendiri dengan risiko terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan bertahap: <em>Validasi Kasus Bisnis → Outsourcing → Kualifikasi IQ/OQ/PQ → Produksi Stabil</em>.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: Pilih 1–2 komponen bernilai tinggi (<em>high-margin/complex</em>) dan buktikan lewat perhitungan N_BE; Langkah 2: Gunakan biro jasa (service bureau) terlebih dahulu untuk menguji desain DfAM dan mutu; Langkah 3: Bila utilisasi mesin sudah tinggi, baru beli mesin + jalankan IQ/OQ/PQ (TS 52930:2021); Langkah 4: Bangun disiplin keselamatan serbuk, PM, dan <em>traceability</em> penuh (ISO/ASTM 52904:2024).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Service bureau</em> = penyedia jasa cetak luar; <em>machine utilization</em> = jam operasi mesin [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jangan membeli mesin sebelum jam cetak potensial tahunan terpetakan jelas. 2) Gunakan jasa cetak luar untuk belajar <em>post-processing</em> dan DfAM. 3) Siapkan anggaran infrastruktur gas, tungku, dan ruang aman serbuk sebelum mesin tiba.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: investasi total fasilitas SLM sering kali mencakup 30–40% tambahan di luar harga mesin (ruang serbuk, <em>sieving</em>, gas, tungku <em>stress relief</em>, EDM, APD Kelas D). Latihan: jika harga mesin Rp5 miliar dan biaya fasilitas pendukung 35%, berapa total anggaran awal yang harus disiapkan? (Kunci: Rp6,75 miliar). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup panduan pengajuan pembiayaan bank.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh alur Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Membeli mesin SLM semata karena tren tanpa menyiapkan tungku <em>stress relief</em> dan sistem vakum Kelas D.</p>
  </details>
  <details>
  <summary><h3>B. Mengatasi Lima Kesalahan Terbesar Proyek SLS &amp; SLM</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perangkap klasik yang paling sering menggagalkan komponen cetak logam dan polimer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek setiap proyek cetak aktif terhadap lima tanda bahaya (<em>red flags</em>).</p>
  <h4>Poin bahasan</h4><p>1) Menggunakan VED tunggal tanpa mengecek <em>process window</em> dan potensi LoF/keyhole; 2) Mendesain tanpa memperhatikan sudut <em>overhang</em> 45°, lubang buang serbuk, dan akses lepas <em>support</em>; 3) Mengabaikan kontrol oksigen (O2), gas inert sesuai paduan (Argon untuk Ti), dan keselamatan Kelas D; 4) Memotong komponen dari pelat <strong>sebelum</strong> <em>stress relief</em>; 5) Melupakan biaya <em>post-processing</em>, QA/NDT, dan <em>reuse count</em> serbuk saat menghitung harga.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Red flags</em> PBF; tinjauan rekan sejawat (<em>peer review</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan daftar 5 poin ini pada setiap desain komponen baru sebelum menekan <em>Start Build</em>. 2) Koreksi cacat desain di CAD — selalu jauh lebih murah daripada memperbaikinya di ruang mesin!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memperbaiki 1 lubang buang serbuk di CAD butuh 2 menit, sedangkan membuang part berongga gagal seberat 500 g menghabiskan jutaan rupiah. Latihan: sebutkan dua <em>red flags</em> yang paling berisiko menimbulkan bahaya keselamatan kerja. (Kunci: salah gas inert/buka ruang terlalu panas dan mengabaikan pemadam Kelas D/vakum <em>explosion-proof</em>). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications).</p>
  <h4>Batas Cakupan</h4><p>Rangkuman praktis lintas bab.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kendali mutu seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Mengulang desain cacat berkali-kali tanpa melakukan <em>peer review</em>.</p>
  </details>
  <details>
  <summary><h3>C. Peta Batas Cakupan Buku 14 vs Buku Tetangga AM &amp; Metalurgi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca tahu tepat ke buku mana harus beralih bila membutuhkan pendalaman disiplin lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi Buku 14 di dalam ekosistem Manufaktur Aditif dan Material dan Metalurgi.</p>
  <h4>Poin bahasan</h4><p>Buku 14 (buku ini): <strong>PBF (SLS polimer &amp; SLM logam)</strong>, parameter laser, sifat serbuk praktis, <em>post-processing</em> ringkas, aplikasi &amp; biaya; <strong>Buku 15</strong>: <em>Directed Energy Deposition</em> (DED) dan <em>Binder Jetting</em> (BJT); Rumpun <strong>Metalurgi Serbuk dan Material Maju</strong>: produksi/atomisasi serbuk dan karakterisasi mendalam; Rumpun <strong>Perlakuan Panas dan Pengerasan</strong>: siklus <em>heat treatment</em>, fasa, dan HIP metalurgi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan lintas buku; navigasi kurikulum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan Buku 14 untuk menguasai produksi komponen PBF harian. 2) Beralih ke buku tetangga apabila topik masuk ke atomisasi serbuk, <em>heat treatment</em> penuh, atau DED/BJT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk merancang struktur kisi <em>lattice</em> komponen titanium SLM, gunakan Buku 14; untuk mempelajari cara mencetak kawat logam dengan robot las DED, beralih ke <strong>Buku 15</strong>. Latihan: buku mana yang membahas proses <em>Binder Jetting</em> logam? (Kunci: Buku 15). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>
  <h4>Batas Cakupan</h4><p>Menjaga kejelasan batas cakupan seri.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan Batas Cakupan pada header berkas.</p>
  <h4>Kesalahan umum</h4><p>Mencari panduan produksi serbuk atomisasi gas penuh di Buku 14.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Kesiapan Standar Mutu Sebelum Produksi Komersial</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh tim memakai edisi standar mutakhir yang diakui industri global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek kelengkapan rujukan 5 standar inti pada SOP internal fasilitas.</p>
  <h4>Poin bahasan</h4><p>ISO/ASTM 52900:2021 (dikonfirmasi 2025) — terminologi resmi 7 kategori AM; ISO/ASTM 52904:2024 — karakteristik &amp; persyaratan proses PBF logam kritis; ISO/ASTM 52907:2019 — karakterisasi &amp; persyaratan serbuk logam bekas/baru; ISO/ASTM TS 52930:2021 (IQ/OQ/PQ) dan ISO 17295:2023 (koordinat &amp; orientasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian edisi standar; kesiapan audit pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa daftar standar acuan pada <em>Manufacturing Plan</em> dan kontrak pelanggan. 2) Perbarui segera bila masih tertulis edisi lama yang ditarik (52900:2015, 52904:2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit kepatuhan terhadap 5/5 standar mutakhir memastikan dokumen produksi lolos uji awal pelanggan industri dirgantara dan medis. Latihan: sebutkan standar resmi yang mengatur prinsip IQ/OQ/PQ mesin PBF-LB. (Kunci: ISO/ASTM TS 52930:2021). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders; ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment; ISO 17295:2023, Part positioning, coordinates and orientation).</p>
  <h4>Batas Cakupan</h4><p>Periksa selalu situs resmi ISO/ASTM saat menyusun dokumen kontrak berlisensi.</p>
  <h4>Keterkaitan</h4><p>Menjamin kredibilitas bibliografis seluruh Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai istilah tidak baku tanpa rujukan ISO/ASTM 52900:2021 dalam spesifikasi tender.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Uji Kesiapan Akhir dan Penutup Eksekutif Buku 14</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh alur kerja PBF dari desain hingga inspeksi dalam satu ceklis siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan evaluasi mandiri 7 titik sebelum melepas komponen SLM/SLS pertama Anda ke lapangan.</p>
  <h4>Poin bahasan</h4><p>1) Proses tepat (PBF-LB/M vs PBF-LB/P vs CNC/Casting) dan orientasi ISO 17295 jelas; 2) Parameter P, v, h, t berada di tengah <em>process window</em> bebas LoF/keyhole; 3) Serbuk memenuhi PSD, HR ≤ 1,25, <em>refresh/reuse count</em> tercatat, dan aman Kelas D; 4) DfAM terpenuhi (sudut ≥ 45°, lubang buang serbuk, <em>allowance</em> CNC, akses <em>support</em>); 5–7) Pra-cetak &amp; O2 lulus; <em>stress relief</em> sebelum potong; densitas, NDT, dan <em>CoC</em> tuntas.</p>
  <h4>Definisi &amp; notasi</h4><p>Asesmen kesiapan akhir Buku 14; standar mutu end-to-end.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nilai kesiapan 7 poin dengan status Lulus / Perlu Perbaikan. 2) Fokuskan pembenahan pada poin yang paling berisiko terhadap keselamatan atau kegagalan <em>build</em>. 3) Simpan catatan setiap proyek sebagai basis data <em>lessons learned</em> internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu bengkel AM yang menerapkan disiplin 7 titik ini berhasil menaikkan tingkat keberhasilan cetak (<em>first-pass yield</em>) dari 72% menjadi 94% (+22% poin!). Latihan: bila dari 50 <em>build</em>, 47 berhasil tanpa cacat, berapa persen <em>first-pass yield</em>-nya? (Kunci: 94%). (Sumber: ISO/ASTM 52904:2024, Metal powder bed fusion process to meet critical applications; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ISO/ASTM 52907:2019, Feedstock materials — Methods to characterize metal powders; ISO/ASTM TS 52930:2021, Qualification principles (IQ/OQ/PQ) of PBF-LB equipment; ISO 17295:2023, Part positioning, coordinates and orientation).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh ruang lingkup Buku 14 (<em>Powder Bed Fusion Logam: SLS dan SLM</em>) secara utuh dan terukur.</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan keseluruhan alur kerja Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada keberhasilan satu komponen tanpa mendokumentasikan parameter dan pelajaran untuk produksi berikutnya.</p>
  </details>
</details>

