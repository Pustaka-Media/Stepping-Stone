<h1>Mutu di Rantai Pasok: Supplier dan Incoming Inspection</h1>

<h2>Daftar Bab Buku 60</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas manajemen mutu pemasok dan pemeriksaan barang datang secara menyeluruh: dampak bisnis kegagalan pemasok dan segmentasi risiko, seleksi/kualifikasi serta tangga pengembangan SMM IATF 16949 klausul 8.4.2.3, perjanjian mutu tertulis (SQA), karakteristik khusus (SC/CC), perubahan 4M/PCN, ketertelusuran lot dan CoA, metrik PPM/OTD dan <em>supplier scorecard</em>, APQP Edisi ke-3 (2024), <em>Control Plan</em> mandiri dan <em>Safe Launch</em>, PPAP Edisi ke-4, alur kerja pos IQC, sampling penerimaan atribut ANSI/ASQ Z1.4 dan ISO 2859-1:2026 beserta <em>switching rules</em>, alternatif $c=0$/<em>skip-lot</em>/<em>ship-to-stock</em>, integritas data, disposisi NCR/RTV/konsesi/CS1-CS2/<em>chargeback</em>, SCAR/8D, audit proses pihak kedua, program pengembangan pemasok dan kontrol Tier 2, studi kasus lokal komponen otomotif Indonesia, serta peta jalan digitalisasi 90 hari. TIDAK membahas manajemen pengadaan dan negosiasi komersial penuh (di luar cakupan seri ini), TIDAK membahas penurunan matematis teori sampling statistik mendalam (milik Bidang 01 MATEMATIKA — rumpun Statistika), TIDAK membahas audit sertifikasi pihak ketiga ISO 9001 dan IATF 16949 penuh (milik Buku 59), serta TIDAK membahas manajemen logistik, pergudangan, dan transportasi penuh (milik rumpun Sistem Produksi dan Penanganan Material).</p>

<details>
<summary><h2>Bab 1: Peran Strategis Mutu Rantai Pasok dan Lanskap Pemasok</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memetakan mengapa mutu produk akhir ditentukan oleh kualitas bahan baku dan komponen dari pemasok eksternal serta posisi kontrol pemasok dalam rantai nilai manufaktur.</p>

  <details>
  <summary><h3>A. Biaya Kegagalan Pemasok dan Efek Bola Salju ke Lini Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan dampak finansial dan operasional ketika komponen cacat lolos ke lini produksi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jalur eskalasi biaya ketika satu lot komponen pemasok yang cacat baru terdeteksi di stasiun perakitan akhir atau pelanggan.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan 1-10-100 biaya mutu; efek penghentian lini (<em>line stop</em>); biaya sortir darurat (<em>containment</em>), pengerjaan ulang, dan klaim garansi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Line-stop cost</em>: total kerugian finansial per menit akibat lini perakitan berhenti karena kekurangan komponen baik. <em>Containment</em>: aktivitas isolasi dan sortir 100% terhadap stok berisiko di gudang maupun transit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis dampak: (1) identifikasi jumlah unit terpengaruh di gudang, WIP, dan pelanggan; (2) hitung biaya inspeksi darurat dan waktu henti lini; (3) jumlahkan dengan ongkos penggantian dan klaim denda pelanggan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen braket dari pemasok Tier 2 mengalami retak 3% dan menghentikan lini stamping 45 menit (biaya Rp2.500.000/menit), menimbulkan kerugian henti Rp112.500.000 sebelum biaya sortir. Latihan: hitung total kerugian bila lini berhenti 30 menit ditambah biaya sortir 2.000 unit @ Rp3.500/unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akuntansi biaya pabrik penuh atau negosiasi penalti hukum pengadaan.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka kerangka urgensi manajemen mutu pemasok sebelum masuk ke segmentasi pemasok. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai mutu pemasok hanya dari harga satuan termurah di dokumen penawaran tanpa memperhitungkan risiko cacat.</p>
  </details>


  <details>
  <summary><h3>B. Perbedaan Deteksi (Incoming Inspection) versus Pencegahan (Supplier Development)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi gerbang pemeriksaan barang datang dengan pembinaan kapabilitas proses pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tujuan jangka pendek inspeksi barang datang dan tujuan jangka panjang pengembangan sistem mutu pemasok.</p>
  <h4>Poin bahasan</h4>
  <p><em>Incoming inspection</em> sebagai jaring pengaman sementara; keterbatasan inspeksi atribut 100%; pergeseran menuju <em>zero incoming inspection</em> melalui kapabilitas proses pemasok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Incoming Quality Control (IQC)</em>: verifikasi mutu lot barang masuk sebelum dirilis ke stok produksi. <em>Ship-to-stock</em>: status pemasok terverifikasi yang kirimannya langsung masuk produksi tanpa inspeksi rutin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta kematangan: (1) Inspeksi 100% → (2) Sampling AQL ANSI/ASQ Z1.4 → (3) Verifikasi CoA dan audit berkala → (4) <em>Ship-to-stock</em> berbasis bukti SPC pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok baut berkemampuan $C_{pk} = 1{,}67$ selama 12 bulan berturut-turut dialihkan dari sampling normal ke inspeksi tereduksi atau verifikasi sertifikat lot. Latihan: sebutkan 3 bukti yang wajib ada sebelum mencabut inspeksi barang datang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman statistik $C_{pk}$ dan bagan kendali SPC tidak diulang di buku ini (dirujuk ke rumpun SPC/Statistika).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi benang merah keseluruhan Buku 60 antara Bab 2–7 (pencegahan/pengembangan) dan Bab 8–12 (inspeksi penerimaan). Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira inspeksi barang datang yang ketat mampu memperbaiki proses produksi pemasok yang tidak stabil.</p>
  </details>


  <details>
  <summary><h3>C. Segmentasi Pemasok Berdasarkan Risiko dan Kekritisan Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menentukan intensitas pengendalian berdasarkan dampak komponen terhadap keselamatan, fungsi, dan kelangsungan pasokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan pemasok ke dalam matriks risiko kritis, strategis, standar, dan non-kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria kekritisan produk (keselamatan, regulasi, fungsi utama); volume dan ketersediaan pemasok alternatif; tingkat pengendalian proporsional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Critical-to-Quality (CTQ) supplier</em>: pemasok yang memasok komponen berkarakteristik khusus keselamatan atau regulasi. <em>Single-source risk</em>: ketergantungan mutlak pada satu pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks 2×2 (Dampak Mutu × Risiko Pasokan): hitung skor risiko $R = \text{Dampak} \times \text{Kemungkinan}$ (skala 1–5); prioritaskan audit proses dan PPAP penuh untuk kuadran skor $R \ge 15$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok <em>wiring harness</em> sistem rem (Dampak 5, Risiko 4 → skor 20) wajib sertifikasi IATF 16949 dan audit tahunan, sedangkan pemasok kardus polos (skor 4) cukup verifikasi visual berkala. Latihan: kategorikan 4 komponen (baut roda, stiker kemasan, kampas rem, pelumas umum).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi pembelian global atau manajemen kontrak komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar prioritas seleksi pemasok di Bab 2 dan frekuensi audit di Bab 15. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan standar audit dan dokumen PPAP yang sama beratnya kepada seluruh pemasok tanpa memandang risiko komponen.</p>
  </details>


  <details>
  <summary><h3>D. Ekosistem Rantai Pasok Otomotif dan Manufaktur di Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Mengontekstualisasikan struktur Tier 1, Tier 2, dan Tier 3 beserta tantangan rantai pasok lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran dan alur tanggung jawab mutu antara OEM, Tier 1, Tier 2, dan sub-pemasok lokal di Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur piramida OEM–Tier 1–Tier 2–Tier 3; fenomena <em>flow-down requirements</em>; karakteristik industri komponen lokal (stamping, plastik injeksi, karet, permesinan) dan tantangan SDM/laboratorium.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Flow-down requirement</em>: kewajiban menurunkan spesifikasi pelanggan dan syarat standar mutu dari OEM ke seluruh rantai sub-pemasok. <em>OEM</em>: Original Equipment Manufacturer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur tanggung jawab: OEM menetapkan syarat khusus pelanggan (CSR) → Tier 1 menerjemahkan ke <em>Supplier Quality Manual</em> → Tier 2 membuktikan melalui PPAP dan CoA → Tier 3 memasok material dasar bersertifikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perakitan mobil di Karawang/Cikarang mewajibkan Tier 1 merakit kursi dengan persyaratan uji bakar; Tier 1 menurunkan uji tersebut ke Tier 2 pemasok busa dan kain. Latihan: gambar rantai alur dokumen mutu dari OEM ke pemasok resin plastik lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan perdagangan impor, tarif kepabeanan, atau logistik pelabuhan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi konteks nyata untuk studi kasus lokal di Bab 17. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan pemasok Tier 2 atas ketidaksesuaian ketika Tier 1 sendiri gagal meneruskan spesifikasi tertulis terbaru.</p>
  </details>


  <details>
  <summary><h3>E. Peran Engineer Mutu Pemasok (SQE) dalam Organisasi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kompetensi inti, kewenangan, dan antarmuka kerja seorang Supplier Quality Engineer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci tanggung jawab SQE dari fase pemilihan pemasok hingga penanganan keluhan di produksi massal.</p>
  <h4>Poin bahasan</h4>
  <p>Tugas SQE (evaluasi awal, APQP/PPAP, audit proses, manajemen 8D/SCAR, <em>scorecard</em>); antarmuka dengan Purchasing, Engineering, Produksi, dan IQC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>SQE (Supplier Quality Engineer)</em>: insinyur yang bertanggung jawab memastikan produk/jasa dari pemasok eksternal memenuhi spesifikasi teknis dan sistem mutu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembagian peran RACI ringkas: Purchasing memimpin komersial/negosiasi; Engineering memegang spesifikasi gambar; SQE memegang otoritas teknis persetujuan mutu pemasok dan eskalasi SCAR; IQC mengeksekusi inspeksi lot masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat terjadi lonjakan cacat dimensi pada rumah pompa impor, SQE memimpin investigasi 8D dan pembekuan lot sementara Purchasing mengelola klaim biaya dengan vendor. Latihan: buat matriks RACI untuk keputusan penahanan lot pemasok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur organisasi HR atau skema remunerasi karyawan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab orientasi dan menyiapkan kerangka seleksi pemasok di Bab 2. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan target efisiensi biaya pembelian dan kewenangan penolakan mutu di satu orang yang sama tanpa pemisahan kepentingan.</p>
  </details>


</details>


<details>
<summary><h2>Bab 2: Seleksi, Kualifikasi, dan Pengembangan Sistem Mutu Pemasok</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas gerbang penyaringan pemasok baru, persyaratan sistem mutu IATF 16949 klausul 8.4.2.3, serta audit kapabilitas awal.</p>

  <details>
  <summary><h3>A. Kriteria Kualifikasi Awal Pemasok Baru (Supplier Assessment)</h3></summary>
  <p><strong>Catatan:</strong> Menilai kesiapan teknis, kualitas, kapasitas, dan keuangan sebelum kontrak diberikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa evaluasi awal pemasok baru berbasis risiko teknis dan kapasitas.</p>
  <h4>Poin bahasan</h4>
  <p>Validasi legalitas & sertifikasi; kapabilitas mesin/tooling; ketersediaan alat ukur terkalibrasi; kapasitas produksi puncak; kesiapan rencana kontinjensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Self-assessment questionnaire (SAQ)</em>: kuesioner penilaian mandiri yang diisi calon pemasok sebelum audit langsung. <em>Go/No-Go gate</em>: syarat mutlak yang tidak dapat ditawar untuk lolos tahap seleksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi: (1) kirim SAQ dan kumpulkan sertifikat ISO 9001/IATF 16949; (2) verifikasi kecocokan ruang lingkup sertifikat dengan proses; (3) lakukan audit lokasi awal (<em>on-site assessment</em>); (4) terbitkan keputusan <em>Approved</em>, <em>Conditional</em>, atau <em>Rejected</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: calon pemasok <em>die casting</em> memiliki mesin 400 ton yang sesuai, tetapi tidak memiliki alat ukur CMM atau laboratorium kalibrasi terakreditasi; status ditetapkan <em>Conditional</em> sampai uji luar disepakati. Latihan: susun 5 kriteria <em>Go/No-Go</em> untuk pemasok komponen presisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis laporan keuangan korporat mendalam atau hukum kontrak pengadaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan segmentasi Bab 1 dengan progres pengembangan sistem mutu di Subbab B. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Meluluskan calon pemasok hanya karena presentasi penjualan rapi tanpa verifikasi langsung mesin dan alat ukur di lantai produksi.</p>
  </details>


  <details>
  <summary><h3>B. Tahapan Pengembangan SMM Pemasok (IATF 16949 Klausul 8.4.2.3)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tangga wajib peningkatan kematangan sistem manajemen mutu pemasok otomotif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan urutan progres pengembangan SMM pemasok sesuai IATF 16949 klausul 8.4.2.3.</p>
  <h4>Poin bahasan</h4>
  <p>Kepatuhan ISO 9001 melalui audit pihak kedua; sertifikasi ISO 9001 pihak ketiga; sertifikasi IATF 16949 untuk pemasok strategis; pengecualian tertulis dari pelanggan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>QMS development progression</em>: tahapan sistematis memajukan pemasok dari kepatuhan dasar ISO 9001 menuju sertifikasi penuh IATF 16949.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan wajib (kecuali ditentukan lain oleh pelanggan): (a) kepatuhan ISO 9001 melalui audit pihak kedua → (b) sertifikasi ISO 9001 pihak ketiga oleh lembaga terakreditasi → (c) pengembangan menuju sertifikasi IATF 16949 bagi organisasi yang memenuhi syarat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel permesinan CNC lokal skala kecil yang baru masuk rantai pasok Tier 2 menjalani audit pihak kedua oleh Tier 1, diberi tenggat 12 bulan untuk meraih sertifikasi ISO 9001:2015. Latihan: tentukan jalur pengembangan untuk pemasok logam lembaran baru yang belum bersertifikat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail audit sertifikasi pihak ketiga ISO 9001 (milik Buku 59).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung syarat eksternal dengan perjanjian mutu di Bab 3. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamaratakan syarat sertifikasi IATF 16949 pada pemasok bahan habis pakai non-produk (MRO) yang tidak relevan.</p>
  </details>


  <details>
  <summary><h3>C. Daftar Pemasok yang Disetujui (Approved Supplier List / ASL)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola daftar pemasok resmi secara terkendali agar pembelian tidak memakai pemasok liar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang struktur data ASL dan prosedur pemutakhiran serta pembekuan pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Atribut wajib ASL (nama, lokasi pabrik, ruang lingkup komponen, status, masa berlaku sertifikat); status <em>Approved</em>, <em>Conditional</em>, <em>Probation</em>, dan <em>Blocked/Inactive</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>ASL (Approved Supplier List)</em>: registri terkendali yang memuat pemasok yang telah melewati kualifikasi resmi untuk memasok material/proses tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kendali ASL: setiap penerbitan PO wajib merujuk nomor vendor aktif di ASL; sistem ERP mengunci otomatis pemasok yang sertifikatnya kedaluwarsa lebih dari 30 hari atau berstatus <em>Blocked</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok pelapisan nikel memiliki dua pabrik (Bekasi dan Surabaya); persetujuan ASL hanya berlaku untuk pabrik Bekasi sehingga pesanan ke pabrik Surabaya wajib melalui kualifikasi ulang. Latihan: sebutkan 6 kolom wajib dalam tabel ASL.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi teknis perangkat lunak ERP/SAP.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan operasional pembelian dan IQC di Bab 8. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui pemasok di tingkat nama perusahaan tanpa mengunci lokasi pabrik spesifik tempat proses dilakukan.</p>
  </details>


  <details>
  <summary><h3>D. Verifikasi Kapasitas dan Rencana Kontinjensi Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemasok sanggup memenuhi lonjakan permintaan dan memulihkan operasi saat darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi klaim kapasitas efektif pemasok serta kelengkapan rencana kontinjensi gangguan.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kapasitas (<em>run-at-rate</em>); cadangan cetakan/tooling kritis; rencana kontinjensi listrik, kegagalan mesin utama, bencana alam, dan kelangkaan bahan baku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Run-at-Rate (R@R)</em>: uji produksi berkelanjutan pada kecepatan penuh untuk membuktikan kapasitas dan kualitas aktual pemasok. <em>Contingency plan</em>: rencana pemulihan darurat guna menjaga kontinuitas pasokan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: $\text{Kapasitas Efektif} = \text{Output per Jam} \times \text{Jam Operasi Bersih} \times \text{OEE}$. Pastikan kapasitas efektif $\ge 1{,}15 \times \text{Peak Weekly Demand}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin injeksi menghasilkan 120 pcs/jam, beroperasi 20 jam/hari × 5 hari dengan OEE 0,80 → kapasitas 9.600 pcs/minggu; memadai untuk permintaan puncak 8.000 pcs/minggu ($1{,}20\times$). Latihan: uji kelayakan kapasitas bila OEE turun ke 0,65.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan rinci OEE (milik rumpun Manajemen Perawatan dan RCM).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan fase validasi peluncuran produksi di Bab 6 (APQP/PPAP). Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima angka kapasitas teoretis brosur mesin tanpa mengalikan dengan efisiensi aktual (OEE) dan waktu pergantian cetakan.</p>
  </details>


  <details>
  <summary><h3>E. Daftar Periksa Kualifikasi Laboratorium Eksternal Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil uji material dan kalibrasi yang diserahkan pemasok dapat dipercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelayakan laboratorium pengujian/kalibrasi yang digunakan pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Persyaratan ISO/IEC 17025; kecocokan ruang lingkup akreditasi dengan parameter uji; sertifikat uji material (MTC) dan ketertelusuran kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>ISO/IEC 17025</em>: standar kompetensi laboratorium pengujian dan kalibrasi. <em>MTC (Mill Test Certificate)</em>: dokumen resmi hasil uji komposisi kimia dan sifat mekanis bahan baku dari pabrik pembuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi lab: (1) minta sertifikat akreditasi KAN/ILAC yang masih berlaku; (2) pastikan parameter uji (misal tarik, kekerasan, spektrometer) tertulis di lampiran ruang lingkup; (3) bila belum terakreditasi, wajibkan persetujuan tertulis pelanggan atau audit lab pihak kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok baja mengklaim labnya terakreditasi ISO/IEC 17025, tetapi saat diperiksa ruang lingkupnya hanya uji kekerasan Rockwell, bukan uji tarik; maka hasil uji tarik harus dialihkan ke lab terakreditasi penuh. Latihan: sebutkan 3 informasi wajib di dalam sertifikat MTC baja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur perhitungan ketidakpastian pengukuran GUM (milik rumpun Metrologi).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prasyarat keandalan data sebelum masuk ke perjanjian mutu Bab 3. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima sertifikat ISO 9001 umum sebagai pengganti akreditasi kompetensi teknis laboratorium ISO/IEC 17025.</p>
  </details>


</details>


<details>
<summary><h2>Bab 3: Supplier Quality Agreement (SQA) dan Pengendalian Spesifikasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan komponen teknis perjanjian mutu pemasok, matriks karakteristik khusus, serta aturan pengendalian perubahan (ECN/PCN).</p>

  <details>
  <summary><h3>A. Anatomi Dokumen Supplier Quality Agreement (SQA)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kesepakatan tertulis yang mengikat standar mutu operasional di luar kontrak harga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi klausul teknis inti yang wajib tercantum di dalam SQA.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang lingkup komponen; target PPM dan OTD; kewajiban audit dan akses lokasi; persyaratan APQP/PPAP; aturan manajemen cacat (8D/SCAR); retensi rekaman mutu dan ketertelusuran lot.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>SQA (Supplier Quality Agreement)</em>: kontrak teknis yang menetapkan hak, kewajiban, metrik kinerja, dan prosedur eskalasi mutu antara pembeli dan pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 8 klausul minimum: (1) definisi standar & gambar; (2) target PPM & denda administratif; (3) metode sampling & AQL; (4) kewajiban pemberitahuan perubahan (PCN); (5) waktu respons 8D (24 jam/5 hari/14 hari); (6) hak audit mendadak; (7) tanggung jawab biaya sortir; (8) masa simpan arsip mutu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SQA menetapkan batas respons penahanan lot (<em>containment</em>) maksimal 24 jam sejak notifikasi cacat dikirim dan laporan akar masalah 8D dalam 10 hari kerja. Latihan: rancang klausul waktu retensi dokumen untuk komponen otomotif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan tinjauan penasihat hukum untuk klausul ganti rugi perdata atau arbitrase.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi payung hukum teknis bagi indikator PPM (Bab 4) dan eskalasi SCAR (Bab 14). Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pesanan produksi massal tanpa SQA tertandatangani karena terburu-buru mengejar jadwal peluncuran.</p>
  </details>


  <details>
  <summary><h3>B. Penurunan Spesifikasi Teknis dan Karakteristik Khusus (SC/CC)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menerjemahkan gambar teknik dan simbol karakteristik khusus ke instruksi inspeksi pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan karakteristik kritis keselamatan (CC) dan karakteristik signifikan (SC) pada dokumen teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi SC (<em>Significant Characteristic</em>) dan CC (<em>Critical Characteristic</em>); konsistensi antara gambar teknik, DFMEA/PFMEA, <em>Control Plan</em>, dan instruksi IQC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Special Characteristic</em>: karakteristik produk atau parameter proses yang variasinya memengaruhi keselamatan, kepatuhan regulasi, atau fungsi utama sehingga memerlukan kendali khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyelarasan: tandai simbol SC/CC pada gambar → petakan ke baris PFMEA dengan <em>Severity</em> tinggi → tetapkan inspeksi SPC ($C_{pk} \ge 1{,}33$ atau $1{,}67$) di <em>Control Plan</em> pemasok → masukkan ke checksheet IQC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diameter lubang baut dudukan mesin berstatus SC ($\pm 0{,}05\,\text{mm}$) wajib diukur memakai <em>air gauge</em> dengan pemantauan SPC, bukan hanya jangka sorong biasa. Latihan: jelaskan risiko jika simbol SC tercantum di gambar tetapi tidak muncul di <em>Control Plan</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan penulisan toleransi geometrik GD&amp;T makro (milik rumpun Metrologi).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pemilihan tabel AQL di Bab 8–9 dan tinjauan PPAP di Bab 7. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pemasok mengabaikan simbol khusus pelanggan dengan alasan tidak tertera di lembar Purchase Order.</p>
  </details>


  <details>
  <summary><h3>C. Prosedur Pemberitahuan Perubahan Produk dan Proses (PCN / 4M Change)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah cacat tersembunyi akibat perubahan sepihak oleh pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan alur pengajuan, evaluasi, dan persetujuan perubahan 4M (Man, Machine, Material, Method) dari pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori perubahan wajib lapor (lokasi pabrik, sub-pemasok, bahan baku, cetakan/mesin baru, metode inspeksi); jendela waktu pengajuan sebelum kirim; kewajiban resubmisi PPAP.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>PCN (Process Change Notification)</em>: pemberitahuan tertulis formal dari pemasok sebelum melakukan perubahan yang dapat memengaruhi mutu, keandalan, atau dimensi produk. <em>4M Change</em>: perubahan pada manusia, mesin, material, atau metode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur persetujuan: (1) pemasok kirim formulir PCN 60–90 hari sebelum eksekusi; (2) SQE menilai tingkat risiko & kebutuhan uji ulang; (3) jika kritis, wajib PPAP ulang dan persetujuan pelanggan; (4) kirim batch pertama dengan label khusus <em>Change Point Identification</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok plastik mengganti resin virgin ke resin merek alternatif tanpa melapor (<em>silent change</em>), menyebabkan getas di lapangan 3 bulan kemudian. Latihan: tentukan kategori risiko dan waktu tunggu PCN untuk pemindahan mesin cetak ke gedung baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan desain rekayasa internal oleh pemilik merek (ECN).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kepatuhan perubahan dengan kewajiban PPAP Level 3 di Bab 7. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima pengiriman komponen pasca-perubahan material sebelum sampel uji validasi disetujui secara tertulis.</p>
  </details>


  <details>
  <summary><h3>D. Ketertelusuran Lot dan Sistem Pelabelan Kemasan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap produk cacat dapat dilacak cepat hingga ke batch bahan baku dan tanggal produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang persyaratan identitas lot (<em>lot traceability</em>) yang membatasi lingkup penarikan produk (<em>recall containment</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Elemen label wajib (kode barang, nomor PO, nomor lot/heat, tanggal produksi, kuantitas, status inspeksi); aturan FIFO di pemasok dan gudang penerima; pemindaian barcode/QR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Lot traceability</em>: kemampuan melacak riwayat, bahan baku, mesin, dan operator suatu produk melalui kode identitas unik per lot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip pembatasan lot: definisikan satu lot produksi maksimum satu shift, satu mesin, dan satu batch bahan baku; pastikan nomor lot di kemasan terhubung langsung ke laporan uji CoA dan MTC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat ditemukan 1 baut retak di lini perakitan, nomor lot pada karton memungkinkan isolasi tepat pada 5.000 unit dari satu heat baja alih-alih menahan 100.000 unit stok bulanan. Latihan: susun daftar 7 elemen wajib pada label pengiriman pemasok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat keras printer barcode atau integrasi WMS gudang.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan pelaksanaan isolasi darurat di Bab 13 dan investigasi 8D di Bab 14. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan pemasok mencampur sisa produksi dari dua batch berbeda di dalam satu kotak tanpa pemisah label.</p>
  </details>


  <details>
  <summary><h3>E. Sertifikat Analisis (CoA) dan Dokumen Pengiriman Wajib</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kelengkapan bukti mutu tertulis yang harus menyertai setiap kedatangan barang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi validitas CoA/CoC sebelum barang diterima secara fisik di dermaga bongkar.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan CoC (<em>Certificate of Conformance</em>) dan CoA (<em>Certificate of Analysis</em>); pemeriksaan kesesuaian nomor lot fisik terhadap CoA; aturan penolakan otomatis tanpa dokumen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>CoA</em>: laporan berisi data hasil pengukuran kuantitatif aktual dari lot yang dikirim. <em>CoC</em>: pernyataan tertulis pemasok bahwa lot memenuhi seluruh persyaratan spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gerbang penerimaan dokumen: cocokkan (1) nomor PO & part number; (2) nomor lot fisik = nomor lot di CoA; (3) setiap angka uji aktual berada di dalam batas toleransi gambar; (4) tanda tangan pengesah mutu pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: truk bahan baku kimia tiba tanpa CoA nomor batch terbaru; petugas gudang menaruh barang di area karantina kuning dan dilarang membongkar ke tangki utama sebelum CoA tervalidasi. Latihan: sebutkan perbedaan bukti hukum teknis antara CoC dan CoA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dokumen ekspor-impor bea cukai (packing list, bill of lading).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama prosedur inspeksi penerimaan di Bab 8. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui CoA bertuliskan kata generik 'OK' atau 'PASS' tanpa mencantumkan angka hasil uji aktual pada parameter kritis.</p>
  </details>


</details>


<details>
<summary><h2>Bab 4: Metrik Kinerja Pemasok: PPM, OTD, dan Supplier Scorecard</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menghitung indikator kuantitatif kinerja pemasok secara adil, menganalisis tren bulanan, dan menerjemahkannya ke peringkat scorecard.</p>

  <details>
  <summary><h3>A. Perhitungan PPM (Parts Per Million) dan Aturan Penghitungan Cacat</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tingkat cacat pemasok dalam skala sejuta unit secara seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung PPM bulanan dan membedakan PPM penerima (incoming) dengan PPM lini produksi/pelanggan.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus PPM; penanganan unit yang disortir di gudang vs ditolak penuh; perbedaan cacat unit (<em>defective</em>) vs jumlah ketidaksesuaian (<em>defect</em>); target PPM industri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>PPM (Parts Per Million)</em>: jumlah unit cacat yang ditemukan dari setiap satu juta unit yang diterima atau dipasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $\text{PPM} = \left(\frac{\text{Total Unit Cacat}}{\text{Total Unit Diterima}}\right) \times 1.000.000$. Catatan konsistensi: sepakati di SQA apakah satu lot ditolak dihitung berdasarkan sampel cacat atau seluruh isi lot yang dikembalikan (<em>full lot rejection</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam sebulan diterima 250.000 unit konektor dan ditemukan 15 unit cacat fungsi → $\text{PPM} = (15 / 250.000) \times 1.000.000 = 60\,\text{PPM}$. Latihan: hitung PPM bila dari 80.000 unit baut terdapat 12 unit berulir rusak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan DPMO Six Sigma multi-peluang cacat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi indikator mutu utama di dalam Supplier Scorecard Subbab D. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur cara hitung PPM antar-pemasok sehingga pemasok dengan volume kirim kecil tampak ekstrem hanya karena 1 cacat.</p>
  </details>


  <details>
  <summary><h3>B. Indikator Ketepatan Pengiriman (OTD) dan Kepatuhan Kuantitas</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keandalan logistik pemasok agar mutu tidak rusak akibat percepatan produksi darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung On-Time Delivery (OTD) dan In-Full Delivery serta memetakan korelasinya terhadap risiko mutu.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus OTD dan OTIF (<em>On-Time In-Full</em>); jendela toleransi pengiriman (misal $-1$ hingga $0$ hari); risiko mutu dari keterlambatan dan <em>expedited freight</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>OTIF</em>: persentase pesanan yang tiba tepat waktu dan tepat jumlah tanpa kekurangan maupun kelebihan di luar toleransi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $\text{OTD}(\%) = \left(\frac{\text{Jumlah Baris PO Tepat Waktu}}{\text{Total Baris PO Jatuh Tempo}}\right) \times 100\%$. Evaluasi juga rasio <em>premium freight</em> akibat kesalahan pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 40 jadwal pengiriman bulanan, 36 tiba sesuai tanggal kesepakatan, 2 terlambat 2 hari, dan 2 dikirim kurang jumlahnya → $\text{OTD} = 36/40 = 90\%$. Latihan: hitung OTD jika pengiriman terlalu awal 5 hari dihitung melanggar jendela.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi rute transportasi atau perhitungan safety stock gudang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi dimensi mutu di tabel scorecard Subbab D. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pemasok mengirim barang lebih awal tanpa izin lalu memaksa area bongkar menumpuk stok tanpa inspeksi.</p>
  </details>


  <details>
  <summary><h3>C. Tren PPM, Analisis Pareto Pemasok, dan Indikator Responsivitas</h3></summary>
  <p><strong>Catatan:</strong> Membaca pergerakan kinerja lintas bulan dan memprioritaskan pembinaan pemasok terburuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun grafik tren PPM 12 bulan serta diagram Pareto kontribusi cacat lintas pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Tren <em>rolling 3-month</em> vs tahunan; Pareto 80/20 pemasok penyumbang cacat terbesar; metrik ketepatan waktu penutupan SCAR/8D (<em>On-Time 8D</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pareto pemasok</em>: pemeringkatan pemasok dari kontribusi cacat tertinggi ke terendah untuk memfokuskan sumber daya SQE.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis bulanan: (1) rekap seluruh tiket NCR/SCAR per pemasok; (2) urutkan total unit cacat dan biaya sortir; (3) fokuskan kunjungan pembinaan pada 20% pemasok yang menyumbang ~80% masalah mutu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 45 pemasok aktif, hanya 3 pemasok (pengecoran, pelapisan, dan karet seal) menyumbang 78% dari seluruh kejadian <em>line stop</em> triwulan ini. Latihan: susun urutan prioritas kunjungan dari data 5 pemasok dengan jumlah NCR dan biaya sortir berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peramalan statistik deret waktu lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan target program pengembangan pemasok di Bab 15–16. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat angka rata-rata PPM satu kuartal yang terlihat rendah padahal bulan terakhir sedang melonjak tajam.</p>
  </details>


  <details>
  <summary><h3>D. Merancang Sistem Bobot Supplier Scorecard yang Objektif</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan metrik mutu, pengiriman, responsivitas, dan komersial ke satu skor bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang formula bobot <em>supplier scorecard</em> dan ambang peringkat A/B/C/D.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen bobot umum (Mutu 40–50%, Pengiriman/OTD 25–30%, Responsivitas/8D 15%, Sistem/Audit 10–15%); ambang warna hijau/kuning/merah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Supplier Scorecard</em>: kartu rapor kinerja berkala yang menjadi dasar evaluasi bisnis, alokasi volume baru, dan sanksi pembinaan pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formula skor komposit: $\text{Skor Total} = \sum_{i} (w_i \times s_i)$ dengan $\sum w_i = 1{,}00$ dan $s_i \in [0, 100]$. Kelas A $\ge 90$ (layak bisnis baru); B $80–89$ (pemantauan); C $70–79$ (wajib rencana perbaikan); D $< 70$ (<em>probation/de-sourcing</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok memperoleh Mutu 80 (bobot 0,45), OTD 95 (0,30), 8D 90 (0,15), Audit 85 (0,10) → $36 + 28{,}5 + 13{,}5 + 8{,}5 = 86{,}5$ (Kelas B). Latihan: hitung skor total jika mutu turun menjadi 50 akibat satu <em>line stop</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus evaluasi harga pembelian oleh departemen finansial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input utama tinjauan bisnis triwulanan (QBR) di Subbab E. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah formula bobot penilaian di tengah tahun tanpa pemberitahuan resmi kepada pemasok.</p>
  </details>


  <details>
  <summary><h3>E. Tinjauan Kinerja Triwulanan (QBR) dan Umpan Balik Tertulis</h3></summary>
  <p><strong>Catatan:</strong> Mengkomunikasikan hasil scorecard secara transparan dan mengubah data menjadi komitmen perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelenggarakan rapat evaluasi pemasok (QBR) yang menghasilkan rencana aksi terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Agenda QBR 60 menit; penyajian tren 3 bulan vs target; tinjauan SCAR terbuka; kesepakatan batas waktu dan penanggung jawab; konsekuensi alokasi volume (<em>new business hold</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>QBR (Quarterly Business Review)</em>: pertemuan formal pembeli dan pemasok untuk meninjau scorecard, risiko rantai pasok, dan strategi perbaikan bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur risalah QBR: catat setiap indikator merah, akar masalah yang disepakati, aksi korektif spesifik, tanggal jatuh tempo, dan kriteria verifikasi penutupan pada pertemuan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok Kelas C mendapat peringatan tertulis <em>New Business Hold</em> selama 90 hari sampai PPM turun di bawah 100 PPM dan dua SCAR lama tertutup efektif. Latihan: susun agenda QBR untuk pemasok strategis yang skor mutunya turun dua kuartal beruntun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik negosiasi harga kontrak tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok tata kelola metrik sebelum masuk ke APQP di Bab 5. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim PDF scorecard lewat email tanpa diskusi tindak lanjut sehingga angka merah berulang tanpa tindakan nyata.</p>
  </details>


</details>


<details>
<summary><h2>Bab 5: Perencanaan Mutu Produk Lanjutan (APQP Edisi ke-3, 2024)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah 5 fase APQP sesuai edisi ke-3 AIAG (efektif Maret 2024) yang memisahkan Control Plan menjadi manual tersendiri.</p>

  <details>
  <summary><h3>A. Pembaruan Utama APQP Edisi ke-3 (Maret 2024)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan evolusi standar APQP terkini dan pemisahan manual Control Plan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan perubahan kunci antara APQP Edisi ke-2 (2008) dan APQP Edisi ke-3 (2024).</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan <em>Control Plan</em> menjadi manual mandiri edisi ke-1; penambahan fokus <em>part traceability</em>; penguatan <em>due diligence</em> risiko; penambahan konsep <em>Safe Launch</em> di tahap produksi awal; kesiapan elektrifikasi dan otomasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>APQP (Advanced Product Quality Planning)</em>: kerangka kerja terstruktur 5 fase untuk memastikan produk baru memenuhi kebutuhan pelanggan tepat waktu dan bebas cacat. <em>Safe Launch</em>: pengendalian tambahan pada masa peluncuran awal produksi massal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan transisi: periksa manual lama perusahaan yang masih merujuk satu buku gabungan APQP/CP 2008; perbarui daftar periksa gerbang (<em>gate review</em>) dan templat <em>Control Plan</em> sesuai rujukan Maret 2024.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada proyek komponen baterai kendaraan listrik baru, pemasok diwajibkan menyertakan rencana <em>Safe Launch</em> selama 90 hari pertama atau 3 batch awal di dalam dokumen <em>Production Control Plan</em>. Latihan: sebutkan 3 perbedaan utama APQP-3 dibanding APQP-2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isi lengkap setiap halaman manual hak cipta AIAG; merujuk prinsip operasional resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perencanaan peluncuran di Bab 6 dan pengesahan PPAP di Bab 7. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan formulir dan daftar periksa APQP edisi lama ketika kontrak pelanggan secara eksplisit mensyaratkan Edisi ke-3.</p>
  </details>


  <details>
  <summary><h3>B. Fase 1–2: Perencanaan Program dan Desain Produk</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan suara pelanggan (VoC) menjadi spesifikasi teknis dan DFMEA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan keluaran utama Fase 1 (<em>Plan and Define</em>) dan Fase 2 (<em>Product Design and Development</em>).</p>
  <h4>Poin bahasan</h4>
  <p>VoC dan target mutu/biaya/jadwal; <em>Design Goals</em>; <em>DFMEA</em>; <em>Design for Manufacturing (DFM)</em>; daftar awal karakteristik khusus dan BOM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>DFMEA (Design Failure Mode and Effects Analysis)</em>: analisis sistematis potensi kegagalan desain produk dan dampaknya sebelum cetakan/tooling dibuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur gerbang Fase 1–2: (1) kunci spesifikasi dan target keandalan; (2) tinjau desain bersama pemasok (<em>feasibility commitment</em>); (3) tandatangani <em>Team Feasibility Commitment</em> setelah seluruh risiko geometri kritis terselesaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sudut tajam pada desain dinding tipis rumah plastik dideteksi pemasok saat tinjauan DFM dan direvisi menjadi radius $R1{,}5\,\text{mm}$ guna mencegah retak tegangan. Latihan: sebutkan 4 keluaran wajib sebelum menutup gerbang Fase 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan CAD 3D atau simulasi elemen hingga FEA.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk desain proses manufaktur di Subbab C. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menandatangani kelayakan produksi (<em>feasibility</em>) tanpa melibatkan tim produksi dan mutu pemasok.</p>
  </details>


  <details>
  <summary><h3>C. Fase 3: Desain dan Pengembangan Proses Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Merancang alur proses, PFMEA, tata letak lantai produksi, dan standar pengemasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keterkaitan berantai antara <em>Process Flow Diagram</em>, <em>PFMEA</em>, dan <em>Control Plan</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram alir proses (PFD); PFMEA (referensi AIAG &amp; VDA); standar pengemasan dan transportasi; instruksi kerja operator; spesifikasi alat ukur awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Process Flow Diagram (PFD)</em>: peta visual urutan langkah manufaktur, transportasi, penyimpanan, dan inspeksi dari bahan masuk hingga barang kirim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan benang merah (<em>linkage rule</em>): setiap nomor langkah proses di PFD harus muncul berurutan di PFMEA dan memiliki metode pengendalian yang cocok di <em>Control Plan</em>; tidak boleh ada langkah inspeksi yatim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: langkah 040 (Pengelasan Spot) pada PFD harus terhubung ke risiko las kurang penetrasi di PFMEA langkah 040 dan uji pukul/uji kupas berkala di <em>Control Plan</em> langkah 040. Latihan: periksa satu kesenjangan jika proses perlakuan panas ada di PFD tetapi hilang dari PFMEA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan tata letak pabrik secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan fase validasi produk dan proses di Subbab D. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun PFMEA dan Control Plan secara terpisah hanya untuk formalitas dokumen setelah mesin sudah terpasang.</p>
  </details>


  <details>
  <summary><h3>D. Fase 4–5: Validasi Produk/Proses dan Umpan Balik Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesiapan proses sebelum produksi massal dan mengelola pelajaran yang dipetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa validasi Fase 4 (<em>Product and Process Validation</em>) serta tinjauan Fase 5.</p>
  <h4>Poin bahasan</h4>
  <p><em>Significant Production Run</em>; studi MSA dan kapabilitas awal ($P_{pk}$); pengujian validasi produksi; persetujuan PPAP; pengurangan variasi berkelanjutan dan <em>lessons learned</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Significant Production Run</em>: uji jalan produksi dengan peralatan, operator, lini, dan siklus waktu produksi massal sesungguhnya (bukan sampel prototipe lab).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah gerbang Fase 4: (1) lakukan <em>production trial run</em> minimal 1–8 jam sesuai kesepakatan; (2) jalankan MSA dan hitung $P_{pk}$ awal; (3) uji kemasan dengan simulasi pengiriman; (4) serahkan paket PPAP untuk disetujui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 300 unit pertama dari cetakan produksi akhir diuji dimensinya, menghasilkan $P_{pk} = 1{,}72$ pada dimensi SC sebelum gerbang peluncuran dibuka. Latihan: sebutkan 3 alasan sampel prototipe mesin CNC tidak boleh dipakai sebagai dasar PPAP.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus derivasi statistik MSA atau $P_{pk}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani langsung ke manual Control Plan Bab 6 dan paket PPAP Bab 7. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup buku APQP pada hari peluncuran tanpa mendokumentasikan <em>lessons learned</em> untuk proyek produk berikutnya.</p>
  </details>


  <details>
  <summary><h3>E. Manajemen Jadwal, Gerbang (Gate Review), dan Risiko Peluncuran</h3></summary>
  <p><strong>Catatan:</strong> Mengawal keterlambatan proyek pemasok lebih dini dengan indikator status gerbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memimpin tinjauan status proyek pemasok berbasis sistem lampu merah-kuning-hijau (R-Y-G).</p>
  <h4>Poin bahasan</h4>
  <p>Matriks pemantauan tenggat APQP; kriteria eskalasi status Merah (<em>late/critical risk</em>); rapat status mingguan menjelang SOP (<em>Start of Production</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Open Issues List</em>: daftar masalah terbuka beserta penanggung jawab, rencana mitigasi, dan tanggal target penyelesaian yang dipantau di setiap <em>gate review</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan eskalasi: setiap item kritis yang terlambat $> 7$ hari dari jadwal utama otomatis berstatus Merah dan wajib menampilkan rencana pemulihan (<em>recovery plan</em>) kepada manajemen puncak pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembuatan cetakan baja tertunda 10 hari akibat revisi dimensi; SQE menandai status Merah pada Gerbang 3 dan menuntut jadwal kerja lembur serta uji sementara agar tanggal PPAP tidak meleset. Latihan: susun 4 kategori risiko jadwal yang wajib dipantau di Fase 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak manajemen proyek MS Project atau Primavera.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan keteraturan eksekusi menuju Bab 6 (Control Plan). Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu sampai seminggu sebelum tanggal pengiriman massal untuk menyadari bahwa alat ukur pemasok belum selesai dikalibrasi.</p>
  </details>


</details>


<details>
<summary><h2>Bab 6: Control Plan Mandiri (Edisi ke-1, 2024) dan Safe Launch</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan struktur Control Plan mandiri terbaru AIAG (2024), keterkaitan dengan PFMEA, serta penerapan Safe Launch untuk menekan cacat awal.</p>

  <details>
  <summary><h3>A. Tiga Tahap Control Plan: Prototype, Pre-Launch, dan Production</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kedalaman dan frekuensi pemeriksaan sesuai kematangan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan isi dan fungsi <em>Prototype</em>, <em>Pre-Launch</em>, dan <em>Production Control Plan</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan masing-masing tahap digunakan; peningkatan ukuran sampel dan frekuensi saat <em>Pre-Launch</em>; transisi terkendali menuju <em>Production Control Plan</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Control Plan</em>: dokumen ringkas terstruktur yang merangkum metode pengendalian karakteristik produk dan proses beserta rencana reaksi saat terjadi penyimpangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Progres frekuensi: <em>Prototype</em> (inspeksi 100% sesuai gambar) → <em>Pre-Launch</em> (frekuensi tinggi/100% tambahan di area rawan) → <em>Production</em> (frekuensi stabil berbasis bukti kapabilitas SPC/sampling).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dimensi jarak lubang pada <em>Pre-Launch</em> diukur 100% pada 500 unit awal; setelah stabil 30 hari tanpa cacat, diturunkan ke 5 unit setiap 2 jam pada <em>Production Control Plan</em>. Latihan: tentukan dokumen Control Plan yang berlaku untuk uji coba cetakan pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan instruksi kerja operator (SOP/WIS) secara visual rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman APQP-3 Bab 5 sebelum masuk paket PPAP Bab 7. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dokumen <em>Production Control Plan</em> secara prematur sebelum validasi <em>Pre-Launch</em> tuntas.</p>
  </details>


  <details>
  <summary><h3>B. Anatomi Kolom Control Plan dan Rencana Reaksi yang Operasional</h3></summary>
  <p><strong>Catatan:</strong> Memastikan operator lantai produksi tahu persis apa yang harus dilakukan ketika hasil ukur keluar batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kolom metode pengendalian dan <em>Reaction Plan</em> yang spesifik dan bebas kata kabur.</p>
  <h4>Poin bahasan</h4>
  <p>Nomor proses; nama mesin/alat; karakteristik produk/proses & simbol SC/CC; spesifikasi toleransi; teknik evaluasi/alat ukur; ukuran sampel & frekuensi; metode kontrol; rencana reaksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Reaction Plan</em>: instruksi tindakan korektif segera (hentikan mesin, tahan produk sejak cek terakhir yang baik, lapor supervisor) saat terjadi penyimpangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kualitas Reaction Plan: larang kalimat kabur seperti 'lapor bos' atau 'perbaiki'. Gunakan pola aksi 3 langkah: (1) Hentikan/sesuaikan proses; (2) Karantina seluruh unit sejak pemeriksaan baik terakhir; (3) Eskalasi ke penanggung jawab dan verifikasi ulang sebelum jalan kembali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tekanan injeksi keluar dari $85 \pm 5\,\text{bar}$, operator menghentikan siklus otomatis, memisahkan seluruh shot sejak pengecekan 1 jam sebelumnya ke kotak merah, dan memanggil teknisi proses. Latihan: perbaiki rencana reaksi kabur 'atur ulang mesin jika dimensi salah'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan manual hak cipta AIAG Control Plan 1st Edition secara utuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung saat audit proses di lantai produksi pemasok (Bab 15). Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan alat ukur generik 'alat ukur standar' alih-alih nama dan resolusi spesifik seperti 'mikrometer digital 0,001 mm'.</p>
  </details>


  <details>
  <summary><h3>C. Mengendalikan Parameter Proses (Input) bukan Hanya Dimensi (Output)</h3></summary>
  <p><strong>Catatan:</strong> Mendorong kontrol preventif pada variabel proses yang memicu cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan karakteristik produk (Y) dengan karakteristik proses (X) di dalam <em>Control Plan</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter input kritis (suhu, tekanan, kecepatan, waktu tahan, torsi, arus las); hubungan sebab-akibat $Y = f(X)$; keunggulan pencegahan real-time.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Process characteristic</em>: variabel operasi mesin/proses yang dapat dikendalikan langsung untuk menjamin karakteristik produk akhir tetap di dalam toleransi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keseimbangan: untuk setiap karakteristik produk kritis (misal kekuatan las), wajib cantumkan minimal satu parameter proses pengendali utamanya (misal arus las, durasi siklus, dan tekanan elektroda).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pengecoran tekan aluminium, suhu logam cair ($680 \pm 10\,^\circ\text{C}$) dan waktu pendinginan dikendalikan per siklus agar porositas produk tidak terjadi. Latihan: sebutkan 2 parameter proses pengendali untuk proses pelapisan cat oven.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan PID controller atau otomasi PLC mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat efektivitas PFMEA dan audit proses Bab 15. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi Control Plan hanya dengan daftar dimensi barang jadi tanpa mengendalikan suhu, tekanan, atau waktu proses pembuatnya.</p>
  </details>


  <details>
  <summary><h3>D. Implementasi Safe Launch pada Masa Awal Produksi Massal</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pelanggan dari lonjakan cacat pada fase transisi peluncuran (ramp-up).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kriteria masuk, inspeksi tambahan, dan kriteria keluar (<em>exit criteria</em>) program <em>Safe Launch</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Latar belakang penambahan <em>Safe Launch</em> di APQP-3; inspeksi penyaringan berlapis (GP-12 / Early Production Containment); lokasi stasiun inspeksi terpisah; kriteria keluar kuantitatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safe Launch</em>: mekanisme pemeriksaan perlindungan tambahan sementara (misal 100% visual/dimensi kritis) selama volume awal produksi untuk menangkap cacat tak terduga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keluar (<em>Exit Criteria</em>): pemasok baru boleh menghentikan <em>Safe Launch</em> setelah memenuhi durasi minimum (misal 30 hari atau 3 batch pengiriman) dengan **0 cacat kritis** dan izin tertulis dari SQE pelanggan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok bumper plastik menjalankan stasiun <em>Safe Launch</em> terpisah di akhir lini dengan pengecekan celah klip dan warna selama 1.500 unit pertama; 4 cacat awal tertangkap sebelum terkirim ke OEM. Latihan: susun 3 syarat tertulis untuk mengakhiri <em>Safe Launch</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi biaya tenaga kerja tambahan inspeksi awal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan gerbang produksi baru dengan inspeksi penerimaan awal di Bab 8. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan program <em>Safe Launch</em> otomatis setelah 30 hari kalender meskipun masih ditemukan cacat pada minggu keempat.</p>
  </details>


  <details>
  <summary><h3>E. Audit Kepatuhan Control Plan dan Pemutakhiran Berbasis Data</h3></summary>
  <p><strong>Catatan:</strong> Memastikan dokumen di kantor sama persis dengan praktik operator di lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan <em>layered audit</em> kecocokan <em>Control Plan</em> terhadap praktik aktual serta memicu revisi pasca-keluhan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemicu revisi Control Plan (pasca-8D/SCAR, perubahan 4M, temuan audit); verifikasi alat ukur di stasiun kerja; keterlibatan operator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Living document</em>: dokumen yang wajib diperbarui setiap kali terjadi perubahan proses, bahan baku, atau ditemukannya modus kegagalan baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit cepat: (1) bawa <em>Control Plan</em> terbaru ke mesin; (2) cocokkan nomor revisi dengan instruksi kerja terpasang; (3) amati apakah operator benar-benar mengukur dengan alat dan frekuensi sesuai tabel; (4) cek catatan hasil pengukuran 3 shift terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah ditemukan cacat goresan akibat keranjang kotor, Control Plan diperbarui untuk menambahkan pemeriksaan kebersihan keranjang setiap awal shift. Latihan: sebutkan 3 kejadian yang wajib memicu pembaruan Control Plan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit sistem mutu ISO 9001 menyeluruh (milik Buku 59).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab perencanaan kontrol sebelum menyusun berkas pengesahan PPAP di Bab 7. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan Control Plan rapi di lemari manajer mutu sehingga operator tidak pernah mengetahui adanya pembaruan frekuensi inspeksi.</p>
  </details>


</details>


<details>
<summary><h2>Bab 7: Production Part Approval Process (PPAP Edisi ke-4)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penyiapan, peninjauan, dan persetujuan dokumen PPAP sebagai bukti kontraktual bahwa pemasok mampu memproduksi komponen sesuai spesifikasi.</p>

  <details>
  <summary><h3>A. Tujuan PPAP dan Lima Level Pengajuan (Level 1–5)</h3></summary>
  <p><strong>Catatan:</strong> Memilih tingkat kedalaman bukti pengajuan PPAP sesuai risiko komponen dan kebutuhan pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan isi kewajiban pengajuan antara PPAP Level 1 hingga Level 5.</p>
  <h4>Poin bahasan</h4>
  <p>Kontrak teknis PPAP; default **Level 3** di industri otomotif; kapan Level 1 (PSW saja) atau Level 4–5 digunakan; kewajiban menyimpan 18 elemen di lokasi pemasok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>PPAP (Production Part Approval Process)</em>: proses standar AIAG untuk memastikan seluruh persyaratan gambar teknik dan spesifikasi pelanggan dipahami dan mampu dipenuhi secara konsisten pada laju produksi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan level: Level 1 = PSW saja; Level 2 = PSW + sampel & data pendukung terbatas; **Level 3** = PSW + sampel + paket data lengkap (default); Level 4 = sesuai ketetapan pelanggan; Level 5 = lengkap + tinjauan langsung di lokasi pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen braket suspensi baru diajukan pada PPAP Level 3, sedangkan perubahan alamat email penanggung jawab cukup PSW atau konfirmasi administratif. Latihan: tentukan level pengajuan untuk komponen plastik baru berkode keselamatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan manual hak cipta AIAG PPAP 4th Edition.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi muara seluruh aktivitas APQP Bab 5 dan Control Plan Bab 6. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pengajuan PPAP Level 1 membebaskan pemasok dari kewajiban menyusun dan menyimpan 18 elemen PPAP di pabriknya.</p>
  </details>


  <details>
  <summary><h3>B. Membedah 18 Elemen Inti Paket PPAP</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi fungsi setiap elemen dari catatan desain hingga Part Submission Warrant (PSW).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelengkapan 18 elemen PPAP Level 3 tanpa melewatkan bukti teknis krusial.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan 18 elemen: Desain & Rekayasa (1–3, 4); Risiko & Kontrol (5–7); Pengukuran & Kemampuan (8–11); Laboratorium & Material (12–14); Dokumentasi Akhir & Sampel (15–18).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>PSW (Part Submission Warrant)</em>: dokumen ringkasan resmi yang ditandatangani pemasok dan disetujui pelanggan sebagai akta persetujuan produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan cek cepat SQE: (1) pastikan tanda tangan dan bobot aktual komponen di PSW; (2) cocokkan nomor revisi gambar (Elemen 1) dengan laporan dimensi balon (Elemen 9); (3) cek konsistensi PFD–PFMEA–Control Plan (5–7); (4) verifikasi MSA (8) dan $P_{pk}$ (11).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket PPAP ditolak karena nomor revisi gambar di PSW tertulis Rev.C sementara laporan hasil ukur dimensi masih memakai Rev.B. Latihan: kelompokkan elemen PPAP nomor 8, 9, 10, dan 11 beserta bukti wajibnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas contoh lengkap seluruh formulir kosong 18 elemen.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kompetensi peninjauan dokumen mutu sebelum rilis produksi massal. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui PPAP berdasarkan kelengkapan jumlah tab folder saja tanpa memverifikasi kesesuaian angka hasil uji di dalamnya.</p>
  </details>


  <details>
  <summary><h3>C. Laporan Dimensi Penuh (Ballooned Drawing) dan Bukti Material</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi setiap dimensi gambar teknik tanpa terkecuali pada sampel PPAP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesesuaian <em>ballooned drawing</em> terhadap tabel hasil ukur dimensi dan uji material.</p>
  <h4>Poin bahasan</h4>
  <p>Penomoran balon semua dimensi dan catatan gambar; pelaporan hasil aktual untuk multi-cavity (misal 4 rongga cetakan); uji material (komposisi, kekerasan, kekuatan tarik) dan uji kinerja.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ballooned drawing</em>: salinan gambar teknik yang setiap dimensi, toleransi, dan catatannya diberi nomor urut lingkaran guna ditautkan 1-ke-1 ke tabel inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan multi-cavity: untuk cetakan injeksi/die casting multi-rongga, wajib ukur dan laporkan hasil dimensi dari **setiap rongga secara terpisah** (bukan dicampur dalam satu kolom rata-rata).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cetakan 4-cavity dilaporkan memiliki dimensi rata-rata $20{,}01\,\text{mm}$, tetapi pemeriksaan per rongga mengungkap rongga #3 menyimpang ke $20{,}18\,\text{mm}$ (di luar toleransi $20{,}00 \pm 0{,}10\,\text{mm}$). Latihan: sebutkan 3 informasi wajib di kepala tabel hasil dimensi PPAP.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan mesin CMM secara teknis (milik rumpun Metrologi).</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi keakuratan dimensi dasar sebelum menilai kapabilitas proses di Subbab D. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur hanya dimensi bertanda toleransi ketat sambil melewatkan dimensi referensi, sudut, dan catatan perlakuan permukaan.</p>
  </details>


  <details>
  <summary><h3>D. Verifikasi Awal MSA dan Kapabilitas Proses Awal ($P_{pk}$)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sistem ukur pemasok layak dan prosesnya sanggup memenuhi toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan ambang persetujuan Gage R&amp;R dan indeks kapabilitas awal $P_{pk}$ pada dokumen PPAP.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang penerimaan %GRR ($< 10\%$ baik, $10–30\%$ kondisional, $> 30\%$ ditolak); kriteria awal $P_{pk} \ge 1{,}67$ untuk karakteristik khusus dan tindakan bila $1{,}33 \le P_{pk} < 1{,}67$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Initial Process Study ($P_{pk}$)</em>: evaluasi kapabilitas jangka pendek pada sampel uji produksi awal (biasanya 100 unit atau minimal 25 subgrup) untuk memastikan variasi awal terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keputusan PPAP berbasis $P_{pk}$: jika $P_{pk} \ge 1{,}67$ → lulus; jika $1{,}33 \le P_{pk} < 1{,}67$ → dapat disetujui sementara dengan catatan peningkatan inspeksi/rencana aksi; jika $P_{pk} < 1{,}33$ → tidak memenuhi syarat, wajib perbaikan proses dan inspeksi 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diameter poros SC menunjukkan $P_{pk} = 1{,}18$ karena penyetelan pahat belum terpusat; SQE menolak rilis penuh dan mewajibkan 100% sortir otomatis sampai proses terpusat mencapai $P_{pk} \ge 1{,}67$. Latihan: tentukan keputusan untuk proses dengan %GRR = 18% dan $P_{pk} = 1{,}82$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus ANOVA Gage R&amp;R (milik buku MSA di rumpun ini).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan gerbang PPAP dengan keputusan pelepasan produksi massal di Subbab E. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima laporan $P_{pk}$ yang dihitung dari hanya 10 buah sampel buatan tangan tanpa uji normalitas atau stabilitas.</p>
  </details>


  <details>
  <summary><h3>E. Keputusan Status PPAP: Approved, Interim Approval, dan Rejected</h3></summary>
  <p><strong>Catatan:</strong> Mengelola persetujuan akhir serta batasan waktu persetujuan sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih status keputusan PSW yang tepat dan mengendalikan risiko <em>Interim Approval</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria <em>Full Approval</em>; syarat ketat <em>Interim Approval</em> (alasan terdokumentasi, batas waktu/kuantitas, rencana <em>containment</em>); pemicu <em>Rejected</em> dan resubmisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Interim Approval</em>: izin pengiriman terbatas dalam jumlah dan/atau waktu tertentu bagi komponen yang memiliki ketidaksesuaian minor non-keselamatan sambil menunggu perbaikan final.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kendali Interim: cantumkan tanggal kedaluwarsa jelas (misal 60 hari) dan jumlah maksimum unit; aktifkan inspeksi tambahan 100% atas biaya pemasok; blokir otomatis penerimaan barang bila masa berlaku habis tanpa persetujuan perpanjangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: warna tekstur plastik sedikit berbeda dari master warna akibat pigmen sementara; diberikan <em>Interim Approval</em> untuk 1.000 unit pertama dengan syarat pengiriman berikutnya memakai master pigmen final. Latihan: sebutkan 3 risiko jika <em>Interim Approval</em> dibiarkan tanpa tanggal kedaluwarsa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum kontrak penerimaan barang secara perdata.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok perencanaan pemasok sebelum masuk ke eksekusi Incoming Inspection di Bab 8. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan komponen berjalan bertahun-tahun dengan status <em>Interim Approval</em> karena lupa menagih penutupan tindakan perbaikan.</p>
  </details>


</details>


<details>
<summary><h2>Bab 8: Dasar-Dasar Incoming Inspection dan Pengambilan Sampel Acak</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka blok operasional pemeriksaan barang datang dengan menekankan representativitas sampel, alur kerja gudang penerima, dan penggolongan cacat.</p>

  <details>
  <summary><h3>A. Alur Kerja Fisik dan Area Karantina di Gudang Penerimaan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah barang belum terinspeksi tercampur ke lini produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur pergerakan fisik barang masuk menggunakan status zona merah-kuning-hijau.</p>
  <h4>Poin bahasan</h4>
  <p>Penerimaan & pemeriksaan dokumen (PO, surat jalan, CoA); zona karantina menunggu inspeksi (kuning); zona lulus siap pakai (hijau); zona tolak/NCR (merah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Receiving hold / Quarantine</em>: pemisahan fisik dan sistem terhadap lot barang datang agar tidak dapat diambil operator produksi sebelum dirilis resmi oleh IQC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 5 langkah: (1) periksa kemasan luar & segel kendaraan; (2) cocokkan PO/CoA/nomor lot; (3) tempel label 'HOLD — MENUNGGU INSPEKSI' dan letakkan di zona kuning; (4) ambil sampel & uji; (5) ubah label menjadi 'OK' (zona hijau) atau 'REJECT' (zona merah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2 palet lembaran baja datang tanpa stiker status dan langsung diambil operator stamping karena stok menipis, mengakibatkan 800 panel retak. Latihan: buat tata letak zona hijau/kuning/merah sederhana untuk gudang penerimaan komponen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rak gudang atau manajemen forklift (milik rumpun Sistem Produksi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka fisik sebelum menerapkan rencana sampling di Bab 9. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan hanya label kuning kertas kecil tanpa mengunci status stok di sistem inventaris (ERP/WMS).</p>
  </details>


  <details>
  <summary><h3>B. Prinsip Pengambilan Sampel Acak yang Representatif</h3></summary>
  <p><strong>Catatan:</strong> Menghindari bias inspeksi akibat mengambil barang hanya dari bagian paling atas kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan metode <em>stratified random sampling</em> pada lot berpalet banyak atau berkotak banyak.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa sampel bias menggagalkan statistik AQL; cara mengambil sampel merata lintas palet, lapisan atas-tengah-bawah, dan rongga cetakan; larangan <em>convenience sampling</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Random sampling</em>: metode pemilihan sampel sehingga setiap unit di dalam satu lot memiliki peluang yang sama untuk terpilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah praktis: jika lot berjumlah 4.000 pcs dalam 20 kotak dan ukuran sampel $n = 200$, ambil tepat $200/20 = 10$ pcs dari **setiap kotak** secara acak dari posisi atas, tengah, dan dasar kotak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inspektur mengambil 80 sampel seluruhnya dari kotak pertama yang sudah terbuka di tepi pintu palet, sehingga gagal mendeteksi cacat penyok di 10 kotak bagian belakang yang jatuh saat pengiriman. Latihan: rancang rencana pengambilan $n = 125$ unit dari 5 palet @ 10 kotak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian matematis distribusi hipergeometrik (milik Bidang 01 Statistika).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keabsahan angka keputusan Ac/Re di Bab 9–10. Sumber: [S2] AAR / ANSI Z1.4 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil sampel hanya dari satu kotak paling mudah dijangkau untuk menghemat waktu bongkar palet.</p>
  </details>


  <details>
  <summary><h3>C. Klasifikasi Cacat: Critical, Major, dan Minor</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tingkat keparahan ketidaksesuaian agar nilai AQL proporsional terhadap risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan jenis cacat produk ke dalam kategori Critical, Major, dan Minor dengan nilai AQL yang lazim.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Critical (keselamatan/hukum, lazimnya AQL 0 / 0,065), Major (fungsi/perakitan gagal, lazimnya AQL 0,65–1,5), Minor (kosmetik ringan, lazimnya AQL 2,5–4,0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Critical defect</em>: cacat yang berpotensi membahayakan keselamatan pengguna atau melanggar regulasi. <em>Major defect</em>: cacat yang mengurangi fungsi atau kegunaan produk secara berarti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan baku: satu jenis barang dapat memiliki beberapa nilai AQL sekaligus dalam lembar inspeksi (misal Critical: 0, Major: 1,0, Minor: 2,5). Nilai AQL selalu ditentukan berdasarkan kesepakatan gambar/SQA, bukan dipilih sepihak oleh inspektur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada botol kemasan farmasi, serpihan kaca di dalam botol = Critical ($AQL = 0$); ulir tutup dol sehingga bocor = Major ($AQL = 0{,}65$); sedikit goresan label luar = Minor ($AQL = 2{,}5$). Latihan: klasifikasikan 3 cacat pada soket listrik rumah tangga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur uji medis atau regulasi BPOM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung penentuan Ac/Re di tabel ANSI/ASQ Z1.4 Bab 9. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan cacat keselamatan dan cacat gores kosmetik ke dalam satu kolom AQL yang sama.</p>
  </details>


  <details>
  <summary><h3>D. Inspeksi Atribut versus Inspeksi Variabel di Pos IQC</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode pengukuran yang tepat antara lulus/gagal cepat dan pembacaan angka kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan menggunakan instrumen go/no-go (atribut) vs alat ukur kontinu (variabel).</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan/kelemahan inspeksi atribut (cepat, murah, butuh sampel besar) vs inspeksi variabel (sampel kecil, memberi informasi jarak ke batas toleransi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Attribute inspection</em>: penilaian biner (OK/NG, ada/tidak ada, go/no-go). <em>Variable inspection</em>: pengukuran nilai numerik kontinu pada skala alat ukur (mm, N, $\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pemilihan: gunakan atribut untuk cacat visual, kelengkapan komponen, dan pengecekan cepat ulir (<em>go/no-go plug gauge</em>); gunakan variabel untuk karakteristik SC/CC yang harus dipantau tren pergeseran rata-rata dan standar deviasinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lubang poros presisi, pengecekan <em>go/no-go pin gauge</em> cepat memisahkan barang buruk, tetapi pengukuran mikrometer/<em>bore gauge</em> memberi sinyal awal keausan pahat sebelum barang menjadi cacat. Latihan: pilih atribut atau variabel untuk 4 pemeriksaan (warna cat, diameter bantalan, adanya baut pengunci, gaya tarik las).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rencana sampling variabel ANSI/ASQ Z1.9 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan detail sistem atribut ANSI/ASQ Z1.4 dan ISO 2859-1 di Bab 9. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah data hasil ukur variabel yang sudah mahal-mahal diukur hanya menjadi tanda centang 'OK' sehingga kehilangan informasi tren.</p>
  </details>


  <details>
  <summary><h3>E. Standardisasi Instruksi Inspeksi dan Checksheet IQC</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan perbedaan persepsi antar-inspektur menggunakan standar visual dan lembar periksa baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun <em>Incoming Inspection Standard (IIS)</em> yang mudah diikuti oleh inspektur baru.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen IIS (nomor part, revisi gambar, titik ukur bernomor, alat ukur & resolusi, jumlah sampel/AQL, gambar batas cacat <em>boundary sample</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Boundary sample (limit sample)</em>: contoh fisik atau foto teresah yang menunjukkan batas paling ekstrem yang masih boleh diterima versus mulai ditolak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kejelasan: uji instruksi pada inspektur baru tanpa penjelasan lisan; jika masih ada pertanyaan 'seberapa dalam goresan dianggap reject', tambahkan foto pembanding ukuran skala milimeter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inspektur shift pagi meloloskan goresan 0,5 mm sedangkan shift malam menolaknya; masalah tuntas setelah <em>limit sample</em> dipasang tepat di atas meja inspeksi dengan pencahayaan standar. Latihan: sebutkan 6 elemen wajib pada satu halaman lembar IIS.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi alat ukur (milik rumpun Metrologi).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab fondasi IQC sebelum pendalaman tabel sampling Bab 9. Sumber: [S2] AAR / ANSI Z1.4 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan inspektur memeriksa komponen hanya dengan membaca gambar teknik utuh tanpa menandai prioritas titik pemeriksaan.</p>
  </details>


</details>


<details>
<summary><h2>Bab 9: Sampling Penerimaan: ANSI/ASQ Z1.4 dan ISO 2859-1:2026</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara operasional standar sampling penerimaan atribut utama di industri manufaktur beserta perbandingan edisi ISO 2859-1:2026.</p>

  <details>
  <summary><h3>A. Konsep AQL dan Salah Tafsir Probabilitas Lot</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan pemahaman tentang Acceptance Quality Limit agar tidak salah diartikan sebagai batas nol cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan definisi teknis AQL dan mengapa lot dengan cacat sedikit tetap memiliki probabilitas diterima maupun ditolak.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi resmi AQL sebagai indeks pemilihan skema sampling; sifat probabilistik penerimaan; kurva OC (<em>Operating Characteristic</em>) secara konseptual; risiko produsen ($\alpha$) dan risiko konsumen ($\beta$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>AQL (Acceptance Quality Limit)</em>: persentase cacat maksimum (atau cacat per 100 unit) yang untuk keperluan pemeriksaan sampling dianggap memuaskan sebagai rata-rata proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tujuh langkah standar ANSI/ASQ Z1.4: (1) tentukan AQL; (2) pilih level inspeksi; (3) catat ukuran lot ($N$); (4) cari huruf kode ukuran sampel (Tabel I); (5) pilih jenis rencana (Single/Double/Multiple); (6) baca $n$, $Ac$, $Re$ (Tabel II/III/IV); (7) terapkan <em>switching rules</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menetapkan $AQL = 1{,}0$ **tidak berarti** pelanggan mengizinkan 1% cacat pada setiap lot yang diterima, melainkan menentukan skema tabel yang akan menolak sebagian besar lot bila rata-rata proses pemasok memburuk di atas 1%. Latihan: jelaskan mengapa lot kecil bisa lolos meski mengandung 2% cacat pada rencana sampling longgar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan integral distribusi kurva OC secara kalkulus (milik Bidang 01 Statistika).</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan salah kaprah terbesar sebelum membaca tabel sampel di Subbab B–C. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim 'lot ini dijamin 100% bebas cacat karena lulus inspeksi AQL'.</p>
  </details>


  <details>
  <summary><h3>B. Memilih Level Inspeksi: General (G-I, G-II, G-III) dan Special (S-1 s.d. S-4)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan ukuran sampel terhadap risiko biaya dan sifat destruktif pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih level inspeksi yang tepat antara level standar G-II, ketat G-III, dan khusus S-1 s.d. S-4.</p>
  <h4>Poin bahasan</h4>
  <p>Default industri G-II; penggunaan G-I untuk risiko rendah/proses stabil; G-III untuk komponen berisiko tinggi atau pemasok baru; penggunaan S-1 hingga S-4 untuk pengujian merusak (<em>destructive test</em>) atau sangat mahal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Inspection level</em>: parameter yang menentukan hubungan antara ukuran lot ($N$) dengan ukuran sampel ($n$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pemilihan cepat: mulai dari G-II kecuali ada ketentuan kontrak lain; gunakan G-III saat peluncuran produk baru atau pemasok bermasalah; gunakan S-2/S-3 khusus untuk uji tarik, uji potong, atau uji kebocoran destruktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengujian gaya cabut terminal kabel bersifat merusak sampel sehingga dipilih level S-3 ($n = 8$ atau $13$), sedangkan pemeriksaan visual luarnya memakai G-II ($n = 125$ atau $200$). Latihan: pilih level inspeksi untuk pengujian semprot garam (<em>salt spray</em>) yang memakan waktu 96 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain eksperimen DOE.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal membaca kode huruf sampel di Subbab C. Sumber: [S2] AAR / ANSI Z1.4 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan level khusus S-1 hanya untuk mempercepat pekerjaan gudang pada inspeksi visual non-destruktif komponen penting.</p>
  </details>


  <details>
  <summary><h3>C. Membaca Rencana Single Sampling (Tabel II-A Normal) dan Panah</h3></summary>
  <p><strong>Catatan:</strong> Melatih akurasi membaca huruf kode ukuran sampel serta aturan panah atas/bawah di tabel master.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $n$, $Ac$, dan $Re$ secara tepat untuk berbagai kombinasi lot dan AQL termasuk kasus panah.</p>
  <h4>Poin bahasan</h4>
  <p>Membaca Tabel I (ukuran lot → huruf kode A–R); membaca Tabel II-A untuk menemukan $n$, angka terima ($Ac$), dan angka tolak ($Re$); arti panah mengarah ke bawah dan ke atas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ac (Acceptance Number)</em>: jumlah maksimum unit cacat dalam sampel untuk meluluskan lot. <em>Re (Rejection Number)</em>: jumlah minimum unit cacat dalam sampel untuk menolak lot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan panah: jika pertemuan kode huruf dan kolom AQL menunjukkan panah (↓ atau ↑), ikuti arah panah hingga menemukan pasangan angka $Ac/Re$ pertama, lalu **gunakan ukuran sampel ($n$) dari baris tempat angka $Ac/Re$ tersebut berada** (bukan baris huruf awal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kode huruf menghasilkan panah ke bawah menuju angka $Ac=0, Re=1$ pada baris berukuran sampel $n=125$, maka inspektur wajib menarik 125 unit sampel (dan jika $n > N$, periksa 100% seluruh lot). Latihan: jelaskan tindakan yang benar saat ukuran sampel hasil panah melebihi ukuran lot.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyalin ulang seluruh matriks tabel berhak cipta ANSI/ASQ secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penggunaan <em>switching rules</em> di Bab 10. Sumber: [S2] AAR / ANSI Z1.4 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikuti panah untuk mengambil angka $Ac/Re$ baru tetapi tetap menggunakan angka ukuran sampel ($n$) dari baris lama.</p>
  </details>


  <details>
  <summary><h3>D. Single, Double, dan Multiple Sampling Plan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi inspeksi dan kemudahan operasional ketiga jenis rencana sampling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kapan lebih menguntungkan memakai <em>Single Sampling</em> vs <em>Double Sampling</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur keputusan Single (1 tahap), Double (tahap 1 lalu opsi tahap 2 jika hasil di zona abu-abu), dan Multiple; rata-rata ukuran sampel (ASN) yang lebih rendah pada Double/Multiple vs kerumitan administrasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>ASN (Average Sample Number)</em>: rata-rata jumlah unit yang harus diperiksa sebelum keputusan terima/tolak tercapai pada suatu tingkat cacat tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Logika Double Sampling: ambil $n_1$; terima jika cacat $\le Ac_1$; tolak jika cacat $\ge Re_1$; jika $Ac_1 < \text{cacat} < Re_1$, ambil sampel kedua $n_2$ dan putuskan berdasarkan total cacat gabungan terhadap $Ac_2 / Re_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pabrik dengan lot sangat baik (hampir selalu 0 cacat), Double Sampling sering berhenti di sampel pertama $n_1$ yang lebih kecil daripada $n$ Single Sampling sehingga menghemat waktu inspeksi 20–30%. Latihan: sebutkan alasan sebagian besar pabrik padat karya tetap memilih Single Sampling.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva ASN matematis rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pilihan rencana sebelum mempelajari aturan perpindahan di Bab 10. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil sampel kedua $n_2$ secara diam-diam saat jumlah cacat tahap pertama sudah mencapai atau melampaui $Re_1$.</p>
  </details>


  <details>
  <summary><h3>E. Perbandingan ANSI/ASQ Z1.4 vs ISO 2859-1:2026</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak terjadi kesalahan substitusi standar ketika kontrak pelanggan menyebut edisi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi persamaan struktural serta kewajiban kehati-hatian edisi antara ANSI/ASQ Z1.4 dan ISO 2859-1:2026.</p>
  <h4>Poin bahasan</h4>
  <p>Kesamaan prinsip (lot size, inspection level, AQL, normal/tightened/reduced, switching rules); pembaruan ISO 2859-1:2026 termasuk prosedur <em>skip-lot</em> dan panduan strategi sampling; larangan substitusi sepihak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>ISO 2859-1:2026</em>: edisi terbaru standar internasional skema sampling penerimaan berbasis AQL untuk inspeksi atribut lot demi lot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kepatuhan kontrak: periksa teks gambar, SQA, atau PO. Jika tertulis eksplisit 'ISO 2859-1', rujuk edisi yang berlaku dan jangan otomatis menggantinya dengan tabel ANSI/ASQ Z1.4 tanpa persetujuan tertulis pelanggan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelanggan Eropa mencantumkan 'ISO 2859-1:2026' sementara prosedur internal pabrik masih mengutip 'MIL-STD-105E (dicabut 1995)'; SQE wajib memperbarui rujukan prosedur dan mengkonfirmasi kesesuaian tabel. Latihan: sebutkan 2 hal yang perlu diperiksa saat meninjau rujukan standar sampling di SQA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan perbandingan sel-demi-sel seluruh lampiran berhak cipta ISO 2859-1:2026.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab inti tabel sampling sebelum masuk ke switching rules di Bab 10. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'AQL 1,0' di dokumen PO tanpa mencantumkan standar rujukan (ANSI/ASQ Z1.4 atau ISO 2859-1) dan level inspeksinya.</p>
  </details>


</details>


<details>
<summary><h2>Bab 10: Aturan Pengalihan (Switching Rules): Normal, Tightened, dan Reduced</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mekanisme dinamis yang membuat sistem sampling penerimaan bereaksi otomatis terhadap riwayat kualitas pemasok.</p>

  <details>
  <summary><h3>A. Mengapa Switching Rules Wajib dalam Sistem ANSI/ASQ Z1.4</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa tabel sampling saja tanpa aturan pengalihan bukan sistem ANSI/ASQ Z1.4 yang utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi perlindungan konsumen dan penghematan biaya dari <em>switching rules</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga tingkat keparahan inspeksi: <em>Normal</em> (Tabel II-A), <em>Tightened</em> (Tabel II-B), <em>Reduced</em> (Tabel II-C); mengapa banyak pabrik gagal memanfaatkan <em>switching rules</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Switching rules</em>: aturan transisi berbasis riwayat penerimaan/penolakan lot berurutan yang otomatis memperketat atau melonggarkan inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip inti: inspeksi selalu dimulai di tingkat <strong>Normal</strong>; beralih ke <strong>Tightened</strong> saat kualitas memburuk untuk melindungi konsumen; beralih ke <strong>Reduced</strong> saat kualitas terbukti sangat stabil untuk menekan biaya inspeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik terus memeriksa pemasok baut yang sudah 50 lot berturut-turut nol cacat dengan ukuran sampel Normal penuh, membuang 3 jam kerja inspeksi per minggu yang seharusnya dapat dialihkan ke inspeksi Reduced. Latihan: jelaskan risiko utama jika pemasok yang gagal 3 lot berurutan tetap diperiksa pada level Normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan biaya tenaga kerja IQC secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung prosedur langkah 7 Bab 9. Sumber: [S2] AAR / ANSI Z1.4 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu tabel Normal (II-A) statis sepanjang tahun tanpa mencatat riwayat lot untuk memicu perubahan status.</p>
  </details>


  <details>
  <summary><h3>B. Normal ke Tightened dan Penghentian Inspeksi (Discontinuation)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi lini produksi dari rangkaian lot berkualitas buruk yang dikirim pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan perpindahan Normal → Tightened dan aturan penghentian penerimaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemicu **Normal → Tightened**: 2 dari 5 lot berturut-turut (atau lebih sedikit, misal 2 dari 2/3/4) ditolak; pemicu **Discontinuation**: 5 lot berturut-turut ditolak pada inspeksi Tightened.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Discontinuation of inspection</em>: penghentian sementara penerimaan barang dengan skema sampling sampai pemasok membuktikan tindakan perbaikan proses yang efektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah eksekusi: catat urutan status Lulus/Tolak (P/F) di kartu riwayat pemasok; begitu muncul pola seperti <code>P-F-P-P-F</code> (2 gagal dalam 5 lot), ubah status lot berikutnya menjadi Tightened (Tabel II-B) dan kirim notifikasi peringatan ke pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok paking karet menunjukkan urutan <code>Lulus, Tolak, Lulus, Lulus, Tolak</code> → wajib masuk Tightened. Jika tetap gagal 5 lot berturut-turut, penerimaan sampling dihentikan dan wajib sortir 100% di lokasi pemasok. Latihan: evaluasi urutan <code>P-P-F-P-P-P-F</code> apakah memicu Tightened.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur hukum pemutusan kontrak pemasok.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan penurunan kualitas langsung dengan eskalasi SCAR di Bab 14. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang urutan dari nol setiap pergantian bulan kalender sehingga pola 2 gagal dalam 5 lot terlewat.</p>
  </details>


  <details>
  <summary><h3>C. Tightened Kembali ke Normal</h3></summary>
  <p><strong>Catatan:</strong> Menentukan syarat pembuktian pemulihan kualitas sebelum melonggarkan inspeksi ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan syarat pemulihan status dari Tightened kembali ke Normal.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan baku: **5 lot berturut-turut diterima** selama berada pada inspeksi Tightened; kewajiban memverifikasi konsistensi tanpa ada 1 pun lot gagal di tengahnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Recovery proof</em>: bukti berturut-turut bahwa tindakan perbaikan proses pemasok benar-benar telah menstabilkan mutu di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan hitung: jika lot 1–4 pada Tightened diterima tetapi lot ke-5 ditolak, penghitung kembali ke **0** dan pemasok harus memulai kembali dari lot berikutnya hingga mencapai 5 lot berturut-turut lulus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah perbaikan cetakan, pemasok berhasil meloloskan 5 pengiriman beruntun pada skema Tightened; status di sistem dikembalikan ke Normal mulai pengiriman ke-6. Latihan: berapa lot lulus tambahan yang diperlukan jika pemasok gagal di lot ke-4?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peninjauan laporan 8D secara detail (dibahas di Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus kendali ke arah atas dan bawah di Subbab D. Sumber: [S2] AAR / ANSI Z1.4 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembalikan pemasok ke Normal hanya setelah 2 lot pertama lulus karena tidak sabar dengan antrean inspeksi.</p>
  </details>


  <details>
  <summary><h3>D. Normal ke Reduced dan Kembali ke Normal</h3></summary>
  <p><strong>Catatan:</strong> Menghemat sumber daya inspeksi bagi pemasok berkinerja unggul secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keempat syarat wajib sebelum mengizinkan transisi ke inspeksi Reduced.</p>
  <h4>Poin bahasan</h4>
  <p>4 syarat wajib (ANSI/ASQ Z1.4): (1) 10 lot berturut-turut diterima di Normal; (2) total cacat 10 lot $\le$ <em>Limit Number</em> (Tabel VIII); (3) produksi stabil/teratur; (4) disetujui otoritas bertanggung jawab.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Reduced inspection</em>: inspeksi dengan ukuran sampel lebih kecil (~40% dari Normal) untuk pemasok dengan rekam jejak sangat konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kembali dari Reduced → Normal: segera kembali ke Normal jika (a) 1 lot ditolak; (b) hasil berada di antara $Ac$ dan $Re$ (lot diterima tetapi tidak memuaskan); (c) produksi menjadi tidak teratur/terhenti lama; atau (d) muncul risiko lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok pelat seng lulus 10 lot beruntun dengan total 0 cacat (jauh di bawah batas Tabel VIII) dan produksi rutin mingguan → disetujui masuk Reduced. Pada lot ke-14 ditemukan 1 cacat melampaui $Ac$ namun masih di bawah $Re$ → lot diterima tetapi lot ke-15 wajib kembali ke Normal. Latihan: sebutkan 4 syarat untuk masuk Reduced.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skip-lot ISO 2859-3 secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rekam jejak baik dengan efisiensi biaya QC di Bab 17. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Melonggarkan inspeksi ke Reduced otomatis tanpa mengecek syarat batas total cacat pada Tabel VIII.</p>
  </details>


  <details>
  <summary><h3>E. Merancang Kartu Riwayat Status Sampling per Komponen</h3></summary>
  <p><strong>Catatan:</strong> Mendigitalisasi pencatatan riwayat lot agar switching rules benar-benar berjalan di lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat format log sederhana (spreadsheet/ERP) yang memicu status Normal/Tightened/Reduced secara otomatis.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom log wajib (tanggal, nomor lot, ukuran lot, status aktif N/T/R, $n$, jumlah cacat, putusan P/F, penghitung beruntun); integrasi peringatan visual bagi inspektur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Lot history card</em>: catatan berurutan per pasangan (Pemasok + Nomor Part) yang mengendalikan transisi status inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip pemisahan: pencatatan riwayat wajib dipisahkan per **nomor part dan pemasok**. Jika satu pemasok memasok 3 nomor part berbeda, masing-masing nomor part memiliki penghitung switching rules sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada spreadsheet IQC, kolom rumus mengecek 5 baris terakhir setiap nomor part; sel berubah warna merah otomatis dengan teks 'SWITCH TO TIGHTENED' ketika syarat 2 dari 5 gagal terpenuhi. Latihan: sebutkan 5 kolom minimum log riwayat switching rules.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan skrip makro VBA atau pemrograman ERP.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok teknis ANSI/ASQ Z1.4 sebelum membahas alternatif khusus di Bab 11. Sumber: [S2] AAR / ANSI Z1.4 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan riwayat lulus/gagal semua komponen berbeda dari pemasok yang sama ke dalam satu penghitung.</p>
  </details>


</details>


<details>
<summary><h2>Bab 11: Alternatif Sampling: Zero-Defect (c=0) dan Skip-Lot Testing</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pendekatan alternatif selain ANSI/ASQ Z1.4 ketika toleransi terhadap cacat sangat rendah atau pemasok telah sangat matang.</p>

  <details>
  <summary><h3>A. Sampling Rencana c=0 (Zero Acceptance Number)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan dan ketegasan rencana terima 0 cacat (Squeglia c=0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan rencana sampling $Ac = 0, Re = 1$ dipilih dan konsekuensinya bagi pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep Squeglia $c=0$ dibanding AQL tradisional; ukuran sampel umumnya lebih kecil untuk indeks sama namun sangat tegas (1 cacat langsung tolak lot); adopsi luas di otomotif dan alat kesehatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Zero acceptance number plan (c=0)</em>: skema sampling yang menetapkan angka penerimaan $Ac = 0$ dan penolakan $Re = 1$ untuk setiap ukuran lot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah operasional: jika dari seluruh sampel $n$ ditemukan $\ge 1$ unit cacat, lot **wajib ditolak**. Tidak ada toleransi cacat di dalam sampel yang diperbolehkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pengikatan baut keselamatan, inspektur tidak boleh mengatakan 'cuma 1 yang dol dari 50 sampel, masih boleh diterima'. Rencana $c=0$ menolak lot seketika dan memicu pemeriksaan akar masalah. Latihan: sebutkan 1 keunggulan dan 1 kelemahan rencana $c=0$ bagi pemasok kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mereproduksi tabel indeks Squeglia berhak cipta.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi alternatif lebih ketat dibanding rencana Normal Bab 9. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rencana $c=0$ pada cacat kosmetik minor berisiko rendah sehingga memicu penolakan lot berlebih.</p>
  </details>


  <details>
  <summary><h3>B. Konsep Skip-Lot Sampling untuk Pemasok Matang</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi beban inspeksi penerimaan dengan melewati beberapa pengiriman berturut-turut secara terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip <em>skip-lot sampling</em> dan syarat kelayakan pemasok (berkaitan dengan pembaruan ISO 2859-1:2026).</p>
  <h4>Poin bahasan</h4>
  <p>Penghematan inspeksi 1 dari setiap $k$ lot (misal 1 dari 3, 1 dari 5); perbedaan antara <em>Reduced</em> (tetap periksa tiap lot dengan sampel kecil) vs <em>Skip-Lot</em> (beberapa lot tidak diperiksa sama sekali).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Skip-lot sampling</em>: strategi pemeriksaan penerimaan yang hanya menginspeksi sebagian lot dari aliran pengiriman berkelanjutan suatu pemasok berkualitas tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat dasar: proses produksi stabil jangka panjang, sistem mutu pemasok efektif (misal tersertifikasi ISO 9001/IATF), tidak ada perubahan 4M signifikan, dan persetujuan tertulis kualitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok pelat aluminium memenuhi 25 lot berturut-turut tanpa cacat; pabrik beralih ke skip-lot 1 dari 4 pengiriman, sementara 3 pengiriman sisanya masuk produksi hanya bermodalkan verifikasi CoA. Latihan: jelaskan tindakan otomatis jika 1 lot yang diperiksa pada skema skip-lot ternyata gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur statistik penuh ISO 2859-3.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kematangan pemasok dari Bab 10 dengan efisiensi IQC. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan inspeksi sama sekali tanpa tetap memeriksa secara acak berkala sehingga perubahan mutu mendadak lolos berminggu-minggu.</p>
  </details>


  <details>
  <summary><h3>C. Inspeksi 100% dan Penyaringan (Containment / Sorting)</h3></summary>
  <p><strong>Catatan:</strong> Memahami keterbatasan manusia pada inspeksi 100% serta kapan ia tetap wajib digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi situasi darurat yang mewajibkan penyaringan 100% serta cara mengurangi kelelahan inspektur.</p>
  <h4>Poin bahasan</h4>
  <p>Situasi wajib 100% (lot ditolak, cacat keselamatan kritis, awal peluncuran/<em>Safe Launch</em>); realitas efektivitas inspeksi visual manusia (~80–90% akibat kelelahan); peran mesin sortir otomatis/<em>vision camera</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Sorting / 100% inspection</em>: pemeriksaan seluruh unit di dalam satu lot untuk memisahkan produk baik dari produk cacat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengendalian efektivitas sortir: terapkan rotasi inspektur tiap 2 jam, pencahayaan memadai, standar batas jelas, serta lakukan audit silang (<em>over-inspection</em>) pada sebagian kotak yang telah dinyatakan lolos.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat sortir 100% mur berkarat dilakukan tanpa jeda selama 8 jam, kelelahan mata menyebabkan ~12% barang cacat tetap lolos ke lini perakitan. Latihan: sebutkan 3 langkah untuk meningkatkan akurasi sortir manual pada situasi darurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan perangkat keras visi komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan penanganan lot ditolak dengan manajemen NCR di Bab 13. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan inspeksi 100% sebagai solusi permanen tahunan alih-alih memperbaiki akar masalah di proses pemasok.</p>
  </details>


  <details>
  <summary><h3>D. Verifikasi Berbasis Sertifikat (Ship-to-Stock / Dock-to-Stock)</h3></summary>
  <p><strong>Catatan:</strong> Mengalihkan sumber daya inspeksi menuju pemantauan data proses langsung dari pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun syarat kualifikasi dan audit acak tahunan bagi pemasok berstatus <em>ship-to-stock</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Manfaat reduksi lead time gudang; syarat mutlak (CoA akurat, SPC stabil, nol keluhan 12 bulan); audit kejutan berkala untuk memastikan integritas pemasok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ship-to-stock (STS)</em>: pengaturan kemitraan di mana kiriman dari pemasok tertentu langsung ditempatkan di area stok produksi tanpa pemeriksaan fisik di pos IQC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mekanisme pengaman: meskipun berstatus STS, wajib jadwalkan verifikasi audit lot acak (misal 1 kali per kuartal atau 1 dari 20 lot) untuk memastikan tidak ada penyimpangan bertahap atau pemalsuan data CoA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok pegas presisi yang menyerahkan bagan SPC digital per lot dan memiliki 0 NCR selama 18 bulan masuk program STS sehingga memangkas waktu bongkar-ke-lini dari 2 hari menjadi 2 jam. Latihan: sebutkan 3 kejadian yang otomatis mencabut status STS pemasok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi EDI digital antar-perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan puncak kematangan hubungan pembeli–pemasok di rantai pasok modern. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan status STS atas dasar lama bekerja sama atau kedekatan personal tanpa bukti statistik kapabilitas proses.</p>
  </details>


  <details>
  <summary><h3>E. Matriks Keputusan Pemilihan Strategi Inspeksi Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh pilihan strategi inspeksi dari 100% hingga Ship-to-Stock dalam satu panduan praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi inspeksi optimal berdasarkan kombinasi kekritisan produk dan tingkat kematangan pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks 4 kuadran (Risiko Komponen × Kematangan Pemasok); pemetaan transisi bertahap yang terdokumentasi di <em>Control Plan</em> IQC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Dynamic inspection strategy</em>: kebijakan inspeksi yang terus menyesuaikan alokasi usaha QC seiring berubahnya kinerja aktual pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan peta: Risiko Tinggi + Pemasok Baru → 100% / <em>Safe Launch</em> + $c=0$; Risiko Sedang + Pemasok Standar → ANSI/ASQ Z1.4 + <em>switching rules</em>; Risiko Rendah/Sedang + Pemasok Matang → Reduced / Skip-Lot / STS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen baru yang mulai stabil berpindah dari <em>Safe Launch</em> 100% → ANSI Normal (3 bulan) → Reduced (setelah 10 lot bersih) → Skip-Lot. Latihan: petakan strategi inspeksi yang sesuai untuk 4 skenario komponen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan persyaratan khusus pelanggan tertulis (CSR).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok strategi sampling sebelum masuk ke penanganan ketidaksesuaian di Bab 12–13. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu kebijakan inspeksi seragam untuk seluruh pemasok tanpa memandang risiko maupun sejarah kinerja.</p>
  </details>


</details>


<details>
<summary><h2>Bab 12: Pelaksanaan Inspeksi di Pos IQC dan Integritas Data</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas disiplin eksekusi pemeriksaan harian oleh inspektur, manajemen alat ukur IQC, dan pencegahan manipulasi data inspeksi.</p>

  <details>
  <summary><h3>A. Pengaturan Ruang, Pencahayaan, dan Alat Ukur di Pos IQC</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lingkungan kerja standar agar hasil pengukuran akurat dan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelayakan lingkungan kerja serta status kalibrasi alat ukur di meja inspeksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pencahayaan minimum inspeksi visual; kebersihan meja dan perlindungan komponen sensitif (ESD untuk elektronik); verifikasi label kalibrasi aktif dan pengecekan harian (<em>daily verification check</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Daily verification check</em>: pemeriksaan cepat menggunakan balok ukur atau sampel master pada awal shift untuk memastikan alat ukur tidak mengalami pergeseran (<em>drift</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur awal shift: (1) bersihkan rahang alat ukur; (2) cek tanggal jatuh tempo stiker kalibrasi; (3) nolkan (<em>zero check</em>) atau ukur sampel master; (4) jika menyimpang, hentikan pemakaian dan beri tanda rusak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mikrometer digital yang terjatuh di meja produksi masih menampilkan angka normal tetapi bergeser $+0{,}04\,\text{mm}$; verifikasi harian dengan balok ukur menangkap penyimpangan tersebut sebelum puluhan lot keliru ditolak. Latihan: sebutkan 4 item daftar periksa pembukaan pos IQC tiap pagi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur kalibrasi internal laboratorium ISO/IEC 17025 (milik rumpun Metrologi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin validitas angka inspeksi sebelum keputusan lot di Bab 13. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan inspektur memakai jangka sorong yang stiker kalibrasinya sudah habis masa berlakunya selama 'terasa masih bagus'.</p>
  </details>


  <details>
  <summary><h3>B. Mencegah Pencatatan Palsu dan Bias Inspeksi (Data Integrity)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kejujuran rekaman mutu agar keputusan rilis lot benar-benar berbasis fakta terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola indikasi data inspeksi yang direkayasa dan menerapkan pencegahan operasional.</p>
  <h4>Poin bahasan</h4>
  <p>Pola angka mencurigakan (semua identik, pembulatan ekstrem tepat di tengah nominal, pengisian di akhir shift sekaligus); pengawasan acak; pencatatan langsung (<em>contemporaneous</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Data integrity (ALCOA+)</em>: prinsip bahwa rekaman data harus dapat diatribusi, terbaca, tepat waktu, asli, dan akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit integritas cepat: bandingkan sebaran angka hasil ukur antar-shift; jika satu inspektur selalu mencatat angka tepat sama (misal semua 10,00 mm) sementara alat memiliki resolusi 0,01 mm dan inspektur lain merekam variasi normal, lakukan pengamatan langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ditemukan 20 lembar laporan IQC minggu lalu diisi dengan bolpoin dan pola angka berulang identik tanpa perubahan sedikit pun; pimpinan mutu segera melatih ulang staf dan mewajibkan perekaman otomatis dari alat ukur digital. Latihan: sebutkan 3 ciri fisik laporan manual yang berisiko direkayasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak LIMS atau forensik TI.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan data yang masuk ke indikator PPM Bab 4 bebas bias. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa inspektur menyelesaikan terlalu banyak lot per jam sehingga mendorong mereka menyalin angka CoA pemasok tanpa mengukur fisik.</p>
  </details>


  <details>
  <summary><h3>C. Mengelola Inspeksi Barang Sensitif, Kimia, dan Kemasan Rusak</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan teknik pemeriksaan ketika barang tidak dapat dibuka sembarangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani inspeksi awal terhadap bahan cair/kimia, komponen ESD, dan kemasan yang mengalami kerusakan transit.</p>
  <h4>Poin bahasan</h4>
  <p>Pengambilan sampel zat cair/bubuk sesuai prosedur K3; inspeksi tanpa merusak segel steril/kelembapan; dokumentasi foto kerusakan palet sebelum bongkar muat sebagai bukti klaim ekspedisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Transit damage documentation</em>: perekaman foto bertanggal atas kondisi kemasan luar, segel truk, dan sudut benturan sebelum barang dipindahkan dari kendaraan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerimaan kemasan rusak: (1) foto kondisi di dalam bak truk; (2) catat kerusakan pada surat jalan yang ditandatangani pengemudi; (3) pisahkan barang ke zona karantina untuk verifikasi apakah kerusakan memengaruhi fungsi produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 gulung lembaran baja tipis basah terkena hujan di truk tanpa terpal utuh; foto langsung dikirim ke pemasok dan ekspedisi sebelum gulungan dipindahkan ke dalam gudang. Latihan: sebutkan 3 hal yang wajib didokumentasikan pada kerusakan kemasan transit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum klaim asuransi maritim/pengangkutan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi alur penerimaan barang dari Bab 8. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Membongkar seluruh palet rusak dan membuang kardus penyok sebelum memotret bukti untuk klaim pemasok.</p>
  </details>


  <details>
  <summary><h3>D. Dokumentasi Foto Cacat dan Bukti Penolakan yang Jelas</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perdebatan berkepanjangan dengan pemasok karena bukti cacat yang kabur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil foto bukti cacat yang layak teknis dan terukur sebagai lampiran laporan penolakan.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan penggaris/skala referensi; pencahayaan bebas silau; foto makro dan foto lokasi keseluruhan komponen; pencantuman nomor lot dan identitas pengambil foto.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Evidence-based rejection</em>: penolakan lot yang disertai bukti visual, angka hasil ukur, alat ukur terkalibrasi, dan perbandingan langsung terhadap batas toleransi spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Standar 3 foto wajib per kasus: (1) foto label lot & surat jalan; (2) foto tampilan penuh komponen untuk menunjukkan lokasi cacat; (3) foto jarak dekat cacat dengan penggaris milimeter atau hasil layar alat ukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: email keluhan bertuliskan 'barang berkarat parah' dibantah pemasok; setelah disertai 3 foto makro berdampingan dengan penggaris dan nomor lot kemasan, pemasok langsung menyetujui penarikan kembali lot. Latihan: sebutkan 4 informasi wajib di dalam lampiran laporan NCR.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fotografi studio komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat respons penahanan lot di Bab 13 dan 8D di Bab 14. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim foto buram dari jarak jauh tanpa skala sehingga pemasok sulit membedakan cacat fisik dengan debu permukaan.</p>
  </details>


  <details>
  <summary><h3>E. Koordinasi Harian antara IQC, PPIC, dan Lini Produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengelola prioritas inspeksi saat kebutuhan lini produksi mendesak tanpa mengorbankan standar mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan mekanisme <em>priority queue</em> inspeksi secara transparan dan aman.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan FIFO vs antrean darurat; SLA waktu inspeksi standar (misal 24 jam kerja); penolakan tekanan 'paksa lulus' dari lini produksi; prosedur eskalasi resmi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>SLA IQC</em>: batas waktu layanan yang disepakati sejak barang fisik masuk zona kuning hingga status OK/REJECT diterbitkan di sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan eskalasi mendesak: jika stok produksi kritis dan membutuhkan barang cepat, PPIC memindahkan antrean ke prioritas 1 — **bukan** melewatkan inspeksi. Keputusan menggunakan barang menyimpang hanya boleh melalui mekanisme izin konsesi resmi di Bab 13.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen motor listrik tiba pukul 10.00 saat lini akan habis pukul 15.00; PPIC mengajukan tiket prioritas 1 sehingga IQC memeriksa lot tersebut lebih dahulu dan merilis hasil sah pukul 12.30. Latihan: sebutkan risiko jika operator produksi diizinkan mengambil barang langsung dari zona kuning.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan mesin produksi (milik rumpun Sistem Produksi).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab eksekusi harian IQC sebelum manajemen lot ditolak di Bab 13. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerah pada desakan target output pabrik dengan mengizinkan barang belum terinspeksi masuk lini tanpa persetujuan tertulis.</p>
  </details>


</details>


<details>
<summary><h2>Bab 13: Penanganan Lot Ditolak: NCR, Karantina, RTV, dan Konsesi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan proses terkendali setelah lot dinyatakan gagal inspeksi: isolasi barang, pilihan disposisi teknis, dan pembebanan biaya.</p>

  <details>
  <summary><h3>A. Penerbitan Non-Conformance Report (NCR) dan Isolasi Fisik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan lot cacat terkunci rapat dan terdokumentasi resmi sejak detik penolakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerbitkan dokumen NCR yang akurat serta mencegah barang ditolak kembali tercampur ke stok baik.</p>
  <h4>Poin bahasan</h4>
  <p>Isi wajib NCR (nomor tiket, tanggal, pemasok, part/revisi, nomor lot, kuantitas lot & sampel cacat, spesifikasi vs aktual, foto bukti); pelabelan merah dan kunci sistem ERP.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>NCR (Non-Conformance Report)</em>: catatan resmi yang mendokumentasikan penyimpangan produk/bahan baku terhadap persyaratan spesifikasi yang telah ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penolakan cepat: (1) hentikan bongkar/rilis; (2) pasang stiker merah 'REJECT — NCR#XXX'; (3) pindahkan fisik ke kandang karantina terkunci; (4) ubah status sistem menjadi <em>Blocked</em>; (5) kirim notifikasi NCR ke pemasok dalam 1 hari kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 lot rumah saklar gagal uji celah tutup; stiker merah dipasang di seluruh 8 kotak lot terkait (bukan hanya 3 unit sampel cacat) sehingga tidak ada kotak tersisa yang terpakai tidak sengaja. Latihan: sebutkan 3 perbedaan antara menandai sampel cacat saja vs mengkarantina seluruh lot.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur konfigurasi software QMS komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pemicu resmi alur disposisi Subbab B dan penerbitan SCAR Bab 14. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan lot yang sudah ditolak tetap terparkir di lorong umum gudang tanpa pembatas atau penanda merah yang jelas.</p>
  </details>


  <details>
  <summary><h3>B. Empat Opsi Disposisi: RTV, Sortir 100%, Rework, dan Use-As-Is</h3></summary>
  <p><strong>Catatan:</strong> Memilih jalan keluar paling aman, legal, dan ekonomis untuk lot yang ditolak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kriteria dan kewenangan persetujuan bagi keempat jenis disposisi ketidaksesuaian.</p>
  <h4>Poin bahasan</h4>
  <p><em>Return to Vendor (RTV)</em>; <em>Sort/100% inspection</em> (internal atau pihak ketiga atas biaya pemasok); <em>Rework</em> sesuai instruksi resmi; <em>Use-As-Is / Concession</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>MRB (Material Review Board)</em>: tim lintas fungsi (Engineering, Quality, PPIC/Purchasing) yang berwenang menetapkan keputusan disposisi atas barang tidak sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kewenangan: RTV dan Sortir dapat disetujui SQE/Quality Manager; **Rework** wajib memiliki instruksi kerja terdokumentasi dan inspeksi ulang penuh; **Use-As-Is** pada karakteristik khusus atau perubahan desain wajib mendapat izin tertulis pelanggan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cacat warna ringan pada sisi dalam yang tertutup penuh komponen lain dapat diajukan <em>concession</em> satu kali untuk 500 unit agar lini tidak berhenti, sementara cacat retak pada titik beban mutlak RTV. Latihan: tentukan disposisi tepat untuk lot baut dengan 2% panjang kurang 1 mm pada bagian kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur hukum arbitrase pengembalian barang impor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketegasan batas konsesi pelanggan sesuai IATF 16949. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui pemakaian barang cacat (<em>Use-As-Is</em>) hanya oleh supervisor produksi tanpa tinjauan Engineering atau izin pelanggan.</p>
  </details>


  <details>
  <summary><h3>C. Mengendalikan Izin Penyimpangan Sementara (Concession / Deviation Permit)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah konsesi darurat berubah menjadi penurunan standar mutu permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola batasan kuantitas, batas waktu, dan identifikasi lot pada setiap izin konsesi.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen wajib formulir konsesi (alasan, analisis risiko, batas jumlah pcs, batas tanggal, tanda tangan Engineering & Pelanggan, rencana perbaikan permanen); label khusus identifikasi lot konsesi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Concession (Deviation Permit)</em>: otorisasi tertulis terbatas untuk menggunakan atau melepas produk yang tidak sepenuhnya memenuhi persyaratan yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Empat pagar pengaman: (1) tidak boleh menyentuh aspek keselamatan/regulasi; (2) tetapkan batas keras jumlah atau tanggal; (3) pisahkan fisik dengan label warna berbeda; (4) laporkan konsesi ke catatan scorecard pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelanggan mengizinkan celah karet gasket melonggar $+0{,}05\,\text{mm}$ khusus untuk 200 unit batch <code>L-2026-11</code> setelah uji kebocoran dinyatakan lulus. Batch berikutnya wajib kembali ke gambar asli. Latihan: sebutkan 2 dampak buruk jika izin konsesi diberikan 'berlaku seterusnya sampai pemberitahuan lebih lanjut'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengajuan ECN permanen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kepatuhan klausul otorisasi pelanggan di IATF 16949. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan konsesi tertulis untuk satu batch sebagai alasan mengabaikan standar mutu pada batch-batch pengiriman selanjutnya.</p>
  </details>


  <details>
  <summary><h3>D. Mekanisme Containment Pihak Ketiga (Controlled Shipping Level 1 & 2)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi lini produksi ketika pemasok gagal menahan barang cacat berulang kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penerapan <em>Controlled Shipping Level 1 (CS1)</em> dan <em>Level 2 (CS2)</em>.</p>
  <h4>Poin bahasan</h4>
  <p>CS1 (inspeksi tambahan 100% di lokasi pemasok oleh staf pemasok sendiri di luar lini rutin); CS2 (inspeksi tambahan 100% oleh pihak ketiga independen atas biaya pemasok); tanda verifikasi hijau pada setiap kotak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>CS2 (Controlled Shipping Level 2)</em>: mekanisme eskalasi penyaringan darurat oleh organisasi inspeksi independen saat CS1 terbukti gagal menahan lolosnya cacat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat keluar CS1/CS2: tetapkan target misalnya 30 hari berturut-turut atau 3 pengiriman penuh dengan **0 cacat** di stasiun penyaringan, ditambah verifikasi langsung perbaikan akar masalah oleh SQE di pabrik pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah 2 kali mengirim baut berulir cacat meski sudah berjanji sortir mandiri (CS1), pemasok diwajibkan menyewa tim sortir pihak ketiga (CS2) selama 6 minggu sebelum diizinkan kembali ke jalur normal. Latihan: sebutkan perbedaan penanggung jawab dan penanggung biaya antara CS1 dan CS2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail kontrak penyedia jasa sortir pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kegagalan berulang dengan eskalasi 8D di Bab 14. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencabut status CS2 begitu pemasok menyerahkan laporan PDF perbaikan tanpa membuktikan nihil cacat di data penyaringan.</p>
  </details>


  <details>
  <summary><h3>E. Pembebanan Kembali Biaya Mutu Pemasok (Chargeback / Cost Recovery)</h3></summary>
  <p><strong>Catatan:</strong> Mendorong akuntabilitas pemasok atas kerugian langsung yang ditimbulkan oleh cacat komponennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan mendokumentasikan komponen biaya <em>chargeback</em> secara adil dan berbasis bukti.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen biaya terukur (tenaga kerja sortir, biaya pengiriman pulang-pergi/ekspedisi kilat, biaya uji tambahan, biaya administrasi NCR, biaya henti lini yang terbuktikan); transparansi bukti pendukung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Chargeback</em>: penagihan kembali biaya langsung yang timbul akibat ketidaksesuaian mutu pemasok berdasarkan kesepakatan tertulis di dalam SQA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formula dasar: $\text{Total Chargeback} = (\text{Jam Sortir} \times \text{Tarif/Jam}) + \text{Biaya Kirim/Scrap} + \text{Biaya Administrasi NCR}$. Lampirkan absen lembur sortir, foto, dan faktur pihak ketiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sortir 5.000 unit braket memakan waktu 25 jam kerja @ Rp50.000/jam (Rp1.250.000) ditambah biaya administrasi NCR Rp500.000 dan ongkos kirim balik Rp750.000 → total tagihan Rp2.500.000. Latihan: hitung total chargeback jika 150 pcs harus dibongkar ulang dari unit rakitan @ Rp12.000/pcs.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pajak PPN atau pembukuan akuntansi piutang usaha.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat konsekuensi finansial dengan klausul SQA di Bab 3. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim tagihan penalti bulat tanpa rincian bukti jam kerja atau tanpa klausul yang disepakati terlebih dahulu di SQA.</p>
  </details>


</details>


<details>
<summary><h2>Bab 14: Tindakan Korektif Pemasok: SCAR dan Investigasi 8D</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pengelolaan Supplier Corrective Action Request (SCAR) dengan metode Eight Disciplines (8D) guna memastikan akar masalah tuntas dan tidak terulang.</p>

  <details>
  <summary><h3>A. Kapan SCAR Diterbitkan dan Standar SLA Respons 8D</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kejadian minor satu kali dengan masalah berisiko yang mewajibkan investigasi 8D penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan pemicu penerbitan SCAR serta batas waktu respons 24 jam, 5 hari, dan 14–30 hari.</p>
  <h4>Poin bahasan</h4>
  <p>Pemicu wajib SCAR (cacat keselamatan/kritis, penghentian lini, kegagalan berulang, lonjakan PPM); jadwal standar respons (D3 containment 24 jam; D4–D5 akar masalah & aksi korektif 7–10 hari; D6–D8 verifikasi & penutupan 30 hari).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>SCAR (Supplier Corrective Action Request)</em>: permintaan formal tertulis kepada pemasok untuk melakukan isolasi segera, menemukan akar masalah sistemik, dan mencegah terulangnya ketidaksesuaian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan respons bertahap: jangan menunggu laporan D8 selesai untuk bertindak! Wajib terima laporan D3 (isolasi stok di pemasok, transit, dan gudang pembeli) maksimal dalam **24 jam** sejak notifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen poros mengalami retak saat perakitan (mengancam keselamatan); SCAR diterbitkan hari Senin pukul 10.00 dengan tenggat D3 Selasa 10.00 dan penutupan penuh D8 dalam 30 hari. Latihan: tentukan apakah satu goresan kosmetik ringan yang belum pernah terjadi wajib memicu 8D penuh atau notifikasi tren bulanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas software ticketing CRM pelanggan.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti dokumen NCR yang dibuka di Bab 13. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup SCAR hanya karena pemasok mengirim balasan email berisi permintaan maaf dan janji 'akan lebih hati-hati'.</p>
  </details>


  <details>
  <summary><h3>B. Meninjau D1–D3: Tim, Definisi Masalah (5W2H), dan Containment</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemasok mengerti masalah secara tepat dan segera menghentikan aliran barang cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kualitas penulisan D2 (<em>Is/Is-Not</em> &amp; 5W2H) serta kelengkapan penyaringan D3.</p>
  <h4>Poin bahasan</h4>
  <p>Tim lintas fungsi (D1); pernyataan masalah spesifik tanpa menebak solusi (D2); jangkauan D3: gudang bahan baku, WIP lini, barang jadi, dalam perjalanan (<em>in-transit</em>), dan stok pelanggan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Containment (D3)</em>: tindakan darurat sementara guna melindungi pelanggan dari ketidaksesuaian hingga tindakan korektif permanen diterapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit D3: periksa apakah pemasok mencantumkan **angka eksak** (misal: diperiksa 4.200 unit di gudang, ditemukan 18 cacat, nomor lot bersih pertama yang dikirim adalah <code>LOT-089</code> bertanda titik hijau di sudut kotak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok melaporkan 'kami sudah mengecek gudang dan hasilnya aman' tanpa jumlah angka → D3 ditolak. Setelah diperiksa ulang, terungkap 600 unit dalam truk transit belum tersortir. Latihan: periksa 4 pertanyaan 5W2H yang wajib terjawab di D2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode statistika pemecahan masalah tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi sebelum menggali akar masalah D4 di Subbab C. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima laporan D3 tanpa menyertakan identitas nomor lot bersih pertama (<em>clean point / break point</em>).</p>
  </details>


  <details>
  <summary><h3>C. Meninjau D4: Membedakan Akar Masalah Terjadinya vs Lolosnya (3-Legged 5 Why)</h3></summary>
  <p><strong>Catatan:</strong> Mencari alasan teknis mengapa cacat terjadi dan mengapa sistem QC pemasok gagal menangkapnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa validitas analisis <em>5-Why</em> ganda (occurrence &amp; escape) berbasis bukti.</p>
  <h4>Poin bahasan</h4>
  <p><em>Occurrence root cause</em> (mengapa proses membuat cacat?); <em>Escape root cause</em> (mengapa inspeksi/poka-yoke tidak mendeteksi?); <em>Systemic root cause</em>; uji logika 'sebab → maka' terbalik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>3-Legged 5-Why</em>: teknik penelusuran akar masalah tiga jalur — terjadinya cacat, lolosnya deteksi, dan lemahnya sistem manajemen yang memungkinkannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji validitas D4: tolak jawaban berhenti pada 'human error' atau 'operator kurang teliti'. Teruskan pertanyaan 'mengapa sistem mengizinkan kesalahan tersebut terjadi?' hingga menemukan celah prosedur, alat, atau desain jig.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (Occurrence) sensor posisi jig kendor sehingga lubang meleset; (Escape) pengukur lubang hanya memeriksa 5 pcs/shift tanpa penahan otomatis; (Systemic) tidak ada jadwal pengecekan kekencangan baut jig di daftar perawatan harian. Latihan: teruskan satu rantai 5-Why yang berhenti di 'operator lupa memasang ring'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji hipotesis statistik DOE (dibahas di Buku 61).</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan tindakan perbaikan di D5 benar-benar menyentuh akar, bukan gejala. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima daftar panjang kemungkinan di diagram tulang ikan (Fishbone) tanpa membuktikan satu penyebab utama dengan data atau reproduksi cacat.</p>
  </details>


  <details>
  <summary><h3>D. Meninjau D5–D7: Aksi Korektif Permanen, Verifikasi, dan Pencegahan</h3></summary>
  <p><strong>Catatan:</strong> Mengutamakan solusi anti-salah (poka-yoke) serta perluasan perbaikan ke proses serupa (horizontal deployment).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tindakan koreksi lemah (retraining saja) dari perbaikan permanen tangguh (D5/D7).</p>
  <h4>Poin bahasan</h4>
  <p>Hierarki efektivitas perbaikan (desain/poka-yoke &gt; perubahan mesin/alat &gt; pembaruan PFMEA/Control Plan &gt; briefing/training); bukti verifikasi 30 hari/3 lot (D6); <em>horizontal deployment</em> (D7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Horizontal deployment (yokoten)</em>: penerapan ulang perbaikan yang terbukti berhasil pada satu komponen ke seluruh lini, mesin, atau komponen lain yang memiliki proses serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gerbang penutupan D6–D7: (1) pastikan foto bukti perbaikan fisik terpasang; (2) periksa pembaruan dokumen PFMEA, Control Plan, dan instruksi kerja; (3) periksa apakah lini/part sejenis ikut diperbarui; (4) pantau data 3 pengiriman berturut-turut pasca-perbaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alih-alih sekadar menempel stiker 'pasang ring dengan benar', pemasok memasang sensor optik pada jig yang mengunci mesin pres jika ring belum terpasang (<em>poka-yoke</em>), lalu menerapkannya ke 4 lini sejenis lainnya. Latihan: susun satu contoh <em>poka-yoke</em> sederhana untuk mencegah komponen terbalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan rangkaian elektronik sensor otomasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbaikan dengan pembaruan Control Plan Bab 6. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap revisi dokumen 8D selesai ketika tanda tangan disetujui tanpa menuntut bukti fisik pembaruan PFMEA dan Control Plan.</p>
  </details>


  <details>
  <summary><h3>E. Meninjau D8: Verifikasi Efektivitas dan Penutupan SCAR</h3></summary>
  <p><strong>Catatan:</strong> Memastikan masalah benar-benar tuntas sebelum menghapus tiket dari daftar pantau terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit penutupan SCAR berbasis bukti lapangan dan menutup siklus pembelajaran.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi efektivitas berbasis data tren pasca-implementasi; kunjungan verifikasi untuk SCAR berisiko tinggi; pengakuan tim (D8); pembaruan pustaka <em>lessons learned</em> untuk proyek APQP baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>SCAR effectiveness verification</em>: pengujian bukti bahwa tindakan korektif benar-benar menghilangkan modus kegagalan dalam kondisi produksi aktual selama periode tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria tutup resmi: (1) seluruh item D1–D7 lengkap dan terverifikasi bukti; (2) minimal 3 lot berturut-turut atau 30 hari produksi bebas cacat yang sama; (3) revisi Control Plan terverifikasi saat audit; (4) tiket ditutup dan dicatat di skor responsivitas pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SCAR kebocoran tangki tidak ditutup saat dokumen dikirim tanggal 10, melainkan diberi status 'Pending Verification' hingga 3 pengiriman bulan berikutnya menunjukkan 0 kebocoran dan audit lapangan mengkonfirmasi alat uji baru bekerja. Latihan: sebutkan 3 alasan utama SQE menolak menutup laporan 8D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelaporan regulator keselamatan konsumen nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok tindakan korektif sebelum masuk ke audit proses pemasok di Bab 15. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup SCAR sebelum tenggat hanya demi mempercantik grafik persentase ketepatan waktu di rapat manajemen.</p>
  </details>


</details>


<details>
<summary><h2>Bab 15: Audit Proses Pemasok (Second-Party Audit)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara merencanakan, mengeksekusi, dan menindaklanjuti audit langsung di lantai produksi pemasok dengan pendekatan proses.</p>

  <details>
  <summary><h3>A. Program Audit Tahunan Pemasok Berbasis Risiko</h3></summary>
  <p><strong>Catatan:</strong> Memprioritaskan waktu kunjungan SQE kepada pemasok dengan risiko tertinggi dan kinerja terendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kalender audit tahunan pemasok menggunakan skor risiko dan hasil scorecard.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan audit sistem (ISO 9001), audit proses (VDA 6.3 / alur manufaktur), dan audit produk; frekuensi audit berdasarkan peringkat (A: 2–3 tahun/remote, B: tahunan, C/D: semesteran atau pasca-SCAR).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Second-party audit</em>: audit yang dilakukan oleh perusahaan pembeli (atau pihak yang ditunjuknya) terhadap sistem atau proses pemasoknya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritas penjadwalan: urutkan pemasok berdasarkan gabungan (a) status komponen kritis SC/CC; (b) skor scorecard $< 80$; (c) riwayat SCAR berulang; (d) belum pernah diaudit $> 24$ bulan; (e) perubahan 4M besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan 2 SQE dan 60 pemasok aktif, program tahunan menjadwalkan 12 audit proses mendalam untuk pemasok Kelas C/kritis dan tinjauan dokumen jarak jauh bagi pemasok Kelas A. Latihan: tentukan prioritas audit dari 4 profil pemasok berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit sertifikasi pihak ketiga ISO 9001 (milik Buku 59).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data scorecard Bab 4 dengan kunjungan fisik lapangan. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaudit pemasok terdekat dan paling ramah secara berulang sementara pemasok kritis berkinerja buruk tidak pernah dikunjungi.</p>
  </details>


  <details>
  <summary><h3>B. Menyiapkan Rencana Audit dan Daftar Periksa Berbasis Proses</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kunjungan audit fokus pada bukti fisik berisiko tinggi, bukan dokumen seremonial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rencana audit (<em>audit plan</em>) satu hari dan daftar periksa terarah sesuai proses spesifik pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Penelusuran pra-audit (scorecard, SCAR terbuka, riwayat PPAP, keluhan lama); fokus proses (<em>turtle diagram</em>: input, peralatan, kompetensi, metode, metrik); alokasi waktu 70% lantai pabrik vs 30% ruang rapat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Process trail audit</em>: teknik audit yang mengikuti aliran satu komponen fisik dari gudang bahan baku hingga dermaga pengiriman untuk menguji konsistensi seluruh pengendalian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur rencana 1 hari: 09.00 Pembukaan; 09.30 Tinjauan tren mutu & SCAR terbuka; 10.30–14.30 Telusur lantai produksi (penerimaan, proses inti, alat ukur, karantina, pengiriman); 15.00 Konfirmasi bukti; 16.00 Penutupan & rangkuman temuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat mengaudit pemasok <em>heat treatment</em>, daftar periksa memprioritaskan verifikasi kalibrasi termokopel tungku, catatan kurva suhu-waktu, dan pemisahan keranjang <em>before/after heat treat</em>. Latihan: susun 5 pertanyaan audit khusus untuk proses injeksi plastik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan buku penuh standar VDA 6.3 berhak cipta.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik pelaksanaan wawancara di Subbab C. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan 6 jam di ruang rapat hanya memeriksa tanda tangan dokumen manual mutu tanpa menyentuh lantai produksi.</p>
  </details>


  <details>
  <summary><h3>C. Teknik Bukti Objektif dan Telusur Mundur (Traceability Drill)</h3></summary>
  <p><strong>Catatan:</strong> Menguji keaslian sistem mutu melalui latihan pelacakan waktu nyata di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan <em>traceability drill</em> (uji telusur maju/mundur) untuk memverifikasi ketangguhan rekaman lot pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip 'tunjukkan buktinya' (<em>show me</em>); memilih sampel acak sendiri di lini (bukan yang disiapkan pemasok); menguji pelacakan mundur dari satu unit barang jadi hingga MTC baja dan operator shift.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Objective evidence</em>: data, catatan, pengamatan fisik, atau hasil pengukuran terverifikasi yang mendukung kebenaran atau kegagalan suatu persyaratan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan telusur: (1) pilih 1 kotak acak siap kirim di dermaga; (2) catat nomor lot kemasan; (3) minta pemasok menunjukkan catatan inspeksi akhir, log proses mesin, hasil uji lab, dan sertifikat MTC bahan baku dalam target waktu (misal $< 30$ menit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok mengklaim ketertelusuran penuh, tetapi saat diuji telusur mundur mereka gagal menemukan catatan suhu oven untuk batch 2 minggu lalu karena log kertas hilang. Latihan: sebutkan 4 dokumen yang wajib terhubung saat <em>traceability drill</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan laporan audit ISO 19011 penuh (milik Buku 59).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji klaim ketertelusuran Bab 3 dan integritas data Bab 12 secara nyata. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tim pemasok yang memilihkan satu folder sampel terbaik yang sudah mereka siapkan semalam sebelumnya.</p>
  </details>


  <details>
  <summary><h3>D. Menulis Temuan Audit yang Jelas, Adil, dan Dapat Ditindaklanjuti</h3></summary>
  <p><strong>Catatan:</strong> Menghindari temuan kabur yang memicu perdebatan dan sulit ditutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pernyataan ketidaksesuaian (NC) audit dengan formula persyaratan–bukti–kesenjangan.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori temuan (Major NC, Minor NC, OFI/Observasi); formula P-B-K (Persyaratan yang dilanggar, Bukti objektif spesifik, Kesenjangan yang ditemukan); larangan menulis asumsi atau opini pribadi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Major Non-Conformity</em>: kegagalan sistemik atau tidak adanya pengendalian yang dapat menyebabkan pengiriman produk cacat ke pelanggan atau melanggar syarat keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formula penulisan: '[Persyaratan] Control Plan rev.2 mensyaratkan verifikasi mikrometer tiap awal shift. [Bukti] Pada mesin CNC-04 tanggal 12 Nov pukul 10.00, ditemukan mikrometer M-12 tanpa catatan cek harian selama 4 hari berturut-turut. [Kesenjangan] Kontrol alat ukur tidak dijalankan.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: temuan buruk berbunyi 'gudang berantakan'; temuan baik merinci 'ditemukan 3 kotak tanpa stiker status (OK/HOLD) berada di area stok siap pakai dekat jalur perakitan'. Latihan: ubah pernyataan kabur 'operator tidak kompeten' menjadi pernyataan P-B-K yang objektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penilaian skor numerik spesifik merek OEM.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah verifikasi penutupan temuan pada Subbab E. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur opini pribadi atau saran cara memperbaiki yang memaksa ke dalam pernyataan temuan ketidaksesuaian.</p>
  </details>


  <details>
  <summary><h3>E. Tindak Lanjut Penutupan Temuan Audit dan Verifikasi Efektivitas</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil kunjungan lapangan menghasilkan peningkatan nyata di pabrik pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola tenggat penutupan rencana tindakan korektif (CAP) hasil audit beserta verifikasi buktinya.</p>
  <h4>Poin bahasan</h4>
  <p>Batas waktu pengajuan rencana aksi (misal 14 hari) dan bukti penutupan (30–60 hari); perbedaan bukti dokumen vs verifikasi kunjungan ulang; pemutakhiran skor audit di scorecard.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>CAP (Corrective Action Plan)</em>: jadwal tertulis berisi akar masalah, tindakan perbaikan, penanggung jawab, dan target penyelesaian atas setiap temuan audit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gerbang tutup temuan: audit belum dianggap tuntas pada hari penutupan kunjungan; status tetap terbuka sampai SQE memvalidasi foto, dokumen revisi, dan data operasional bukti penutupan seluruh temuan Major dan Minor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: temuan Major berupa ketiadaan pembatas area karantina wajib ditutup dengan foto pemasangan pagar/garis merah, prosedur tertulis revisi, dan bukti audit ulang 30 hari berikutnya. Latihan: tentukan batas waktu penutupan wajar bagi temuan Major vs OFI.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencabutan sertifikasi resmi oleh lembaga sertifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus audit menuju program pengembangan pemasok di Bab 16. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan follow-up laporan audit setelah pulang sehingga temuan sama persis ditemukan kembali satu tahun kemudian.</p>
  </details>


</details>


<details>
<summary><h2>Bab 16: Program Pengembangan Pemasok (Supplier Development)</h2></summary>

<p><strong>Catatan:</strong> Bab ini beralih dari sekadar menilai dan menolak menjadi membangun kemampuan teknis serta kemandirian kualitas pemasok jangka panjang.</p>

  <details>
  <summary><h3>A. Memilih Pemasok Sasaran Pengembangan (Pareto &amp; Strategis)</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan investasi pembinaan SQE pada pemasok yang memberi dampak perbaikan terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeleksi kandidat program pengembangan pemasok berbasis potensi bisnis dan tingkat keparahan masalah.</p>
  <h4>Poin bahasan</h4>
  <p>Beda <em>supplier corrective action</em> (reaktif) vs <em>supplier development</em> (proaktif membangun sistem); kriteria pemilihan (berulang di 5 besar Pareto cacat, komponen strategis tanpa alternatif mudah, komitmen pimpinan pemasok).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Supplier development</em>: kolaborasi terstruktur pembeli dan pemasok untuk meningkatkan kapabilitas proses, kompetensi SDM, dan daya saing mutu/biaya pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gerbang komitmen awal: pastikan pimpinan puncak pemasok menandatangani piagam proyek bersama dan menyediakan tim internal yang berdedikasi — jangan melakukan proyek sepihak bila pemilik pabrik tidak peduli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok komponen plastik lokal strategis mengalami cacat sink mark 2,5% tetapi memiliki harga kompetitif dan pemilik yang kooperatif; dipilih untuk proyek pembinaan 6 bulan bersama SQE. Latihan: sebutkan 3 tanda bahwa pemasok belum siap dibina (lebih baik diganti).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema pendanaan modal kerja atau pinjaman pembelian mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah temuan scorecard Bab 4 dan audit Bab 15 menjadi rencana aksi bersama. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan berbulan-bulan membina pemasok yang tidak mau mengalokasikan waktu stafnya sendiri untuk belajar.</p>
  </details>


  <details>
  <summary><h3>B. Workshop Bersama: PFMEA, Control Plan, MSA, dan Dasar SPC</h3></summary>
  <p><strong>Catatan:</strong> Mentransfer kompetensi Core Tools kepada tim produksi dan mutu pemasok lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang modul pelatihan praktis satu hari di lokasi pemasok berbasis komponen nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Mengajar pakai contoh part asli pemasok (bukan teori abstrak); lokakarya pemetaan PFMEA ulang; latihan Gage R&amp;R langsung dengan alat ukur pemasok; pengenalan bagan kendali sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>On-the-job coaching</em>: metode pelatihan langsung di lantai produksi menggunakan mesin, produk, dan alat ukur nyata milik pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan 4 sesi praktis: (1) pahami cacat utama & PFD; (2) perbaiki deteksi & risiko di PFMEA; (3) uji kelayakan alat ukur lewat MSA sederhana; (4) terapkan pemantauan SPC/checksheet langsung di mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim SQE mendampingi operator bengkel bubut menghitung sendiri rata-rata dan rentang (X-bar/R) dari 25 buah poros nyata sehingga mereka memahami batas peringatan sebelum barang menjadi scrap. Latihan: susun agenda pelatihan 4 jam paling efektif untuk pemasok Tier 2 berskala UKM.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas silabus sertifikasi instruktur profesional.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kompetensi pemasok dengan standar APQP/Control Plan Bab 5–6. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan presentasi slide teori 150 halaman berbahasa asing kepada operator dan supervisor yang butuh panduan kerja sederhana.</p>
  </details>


  <details>
  <summary><h3>C. Proyek Perbaikan Kapabilitas Bersama (Kaizen / QCC Pemasok)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PPM secara nyata melalui proyek perbaikan terukur 90–180 hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan sasaran proyek perbaikan mutu bersama dengan target angka awal dan akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi masalah & baseline PPM; pengumpulan data stratifikasi (mesin, shift, bahan, rongga); eksperimen perbaikan bertahap; standardisasi hasil ke instruksi kerja.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Baseline vs Target</em>: perbandingan kuantitatif kondisi sebelum proyek dimulai terhadap tujuan akhir yang terukur dalam rentang waktu tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format evaluasi proyek: pantau perkembangan mingguan dengan grafik sederhana — misalnya penurunan persentase cacat dari 4,2% menjadi &lt; 0,5% dan peningkatan $C_{pk}$ dari 0,85 ke &gt; 1,33 dalam 12 minggu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek bersama di pemasok stamping memperbaiki sudut penjepit die dan pelumasan sehingga cacat sobek turun dari 3,8% menjadi 0,3% dan menghemat biaya scrap Rp35.000.000/bulan. Latihan: rumuskan sasaran SMART untuk proyek perbaikan dimensi pada mesin injeksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang studi kasus terpadu penuh lintas DOE (milik Buku 61).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan hasil praktis pembinaan sebelum memasuki sub-pemasok di Subbab D. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai proyek perbaikan bersama tanpa mencatat angka baseline awal sehingga keberhasilan akhir tidak dapat dibuktikan.</p>
  </details>


  <details>
  <summary><h3>D. Mengelola Risiko Sub-Pemasok (Tier 2 &amp; Tier 3 Management)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas pengawasan mutu melewati pemasok langsung hingga ke sumber bahan baku/proses khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang persyaratan kontrol yang harus dijalankan pemasok Tier 1 terhadap sub-pemasok khususnya.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko proses khusus (<em>heat treatment</em>, <em>electroplating</em>, pengecatan, pengecoran) yang sering disubkontrakkan; kewajiban persetujuan sub-pemasok; hak audit berlapis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Sub-tier supplier</em>: pemasok tingkat kedua atau ketiga yang menjual bahan baku, komponen, atau proses khusus kepada pemasok langsung (Tier 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengendalian 3 lapis: (1) minta daftar seluruh sub-pemasok komponen kritis di paket PPAP; (2) larang pemindahan subkontrak tanpa izin PCN; (3) audit proses khusus berkala oleh SQE Tier 1 atau bersama OEM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah pengelupasan krom pada gagang pintu ternyata berasal dari bengkel pelapisan Tier 3 baru yang dipakai diam-diam oleh Tier 1; solusi permanen dilakukan dengan mengunci daftar sub-pemasok resmi. Latihan: sebutkan 3 proses khusus yang wajib dipantau hingga tingkat Tier 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen rantai pasok komoditas tambang internasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep <em>flow-down</em> Bab 1 dengan kontrol PCN Bab 3. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bahwa audit terhadap pemasok Tier 1 otomatis menjamin mutu proses yang disubkontrakkan keluar pabrik.</p>
  </details>


  <details>
  <summary><h3>E. Strategi Dual-Sourcing dan De-Sourcing Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan jalan keluar aman bila pembinaan pemasok gagal memulihkan kinerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang transisi pemindahan pesanan (<em>de-sourcing</em>) tanpa memutus pasokan produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan beralih ke pemasok kedua (<em>dual-source</em>); membangun stok penyangga transisi (<em>safety bank</em>); kualifikasi & PPAP pemasok pengganti sebelum memutus pemasok lama; penarikan kembali cetakan/tooling milik pembeli.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safety bank / transition stock</em>: persediaan pengaman sementara yang dibangun guna menjembatani waktu tunggu saat pemindahan cetakan atau perpindahan pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan transisi aman: (1) kualifikasi dan luluskan PPAP pemasok baru; (2) bangun stok penyangga 4–8 minggu di gudang; (3) alihkan pesanan bertahap (misal 25% → 50% → 100%); (4) tarik aset tooling dan dokumentasi teknis secara resmi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum memutus pemasok cetakan karet yang terus gagal PPM selama 4 kuartal, perusahaan meluluskan pemasok pengganti dan menimbun stok 6 minggu sehingga lini perakitan tetap berjalan mulus tanpa henti satu menit pun. Latihan: sebutkan 2 risiko fatal jika cetakan ditarik sebelum PPAP pemasok baru disetujui.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sengketa kepemilikan aset tooling secara hukum perdata.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus hidup pemasok secara utuh sebelum masuk studi kasus lokal Bab 17. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan kontrak pemasok lama secara emosional sebelum pemasok baru siap memproduksi pada kapasitas dan mutu penuh.</p>
  </details>


</details>


<details>
<summary><h2>Bab 17: Studi Kasus Rantai Pasok Industri Manufaktur Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan seluruh prinsip Buku 60 ke dalam skenario realistis industri komponen otomotif dan manufaktur lokal di Indonesia.</p>

  <details>
  <summary><h3>A. Profil Kasus: Komponen Braket Stamping dari Pemasok Tier 2 Lokal</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan konteks masalah berulang pada pemasok komponen logam lokal bervolume menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis konteks data baseline, struktur rantai pasok, dan keluhan mutu pada studi kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Data volume kirim 50.000 pcs/bulan; keluhan dimensi lubang bergeser & tepi tajam (<em>burr</em>); PPM awal 1.800 PPM; ketiadaan inspeksi akhir sistematis di Tier 2; target penurunan menjadi &lt; 100 PPM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Case baseline</em>: potret kuantitatif awal (PPM, OTD, tingkat keluhan, dan biaya sortir) sebelum intervensi manajemen mutu dijalankan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diagnosa cepat: petakan alur dari OEM → Tier 1 perakitan → Tier 2 stamping → pemasok gulungan baja. Tandai titik mana saja yang tidak memiliki verifikasi terukur (CoA, checksheet, dan batas <em>burr</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh data kasus: selama 3 bulan terakhir ditemukan 270 unit cacat dari 150.000 unit diterima ($\text{PPM} = 1.800$), memicu 2 kali henti lini dan biaya sortir Rp18.000.000. Latihan: hitung proyeksi kerugian tahunan jika tren cacat ini tidak dihentikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Data studi kasus disusun sebagai simulasi edukatif berbasis pola umum industri otomotif nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, Bab 4, dan Bab 8 dalam satu skenario nyata. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan pemasok 'tidak mampu' tanpa memeriksa terlebih dahulu apakah gambar dan batas toleransi <em>burr</em> sudah jelas di SQA.</p>
  </details>


  <details>
  <summary><h3>B. Penyelarasan SQA, Standar Sampling, dan Peningkatan Gerbang IQC</h3></summary>
  <p><strong>Catatan:</strong> Membangun perlindungan cepat di lini penerima sembari menertibkan perjanjian mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan skema ANSI/ASQ Z1.4 Tightened dan instrumen ukur tepat untuk menghentikan lolosnya cacat ke perakitan.</p>
  <h4>Poin bahasan</h4>
  <p>Revisi batas teknis <em>burr</em> di gambar/IIS; penerapan <em>switching rule</em> ke Tightened (lot $N=10.000$, G-II, kode L, $AQL=0{,}65$); penambahan CoA nomor coil baja per pengiriman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Stabilization phase</em>: fase awal 30 hari pertama yang fokus menahan arus barang cacat sambil menyiapkan investigasi akar masalah di lokasi pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transisi: aktifkan pemberitahuan NCR dan pasang aturan Tightened di log IQC; lakukan peninjauan <em>boundary sample</em> batas maksimum <em>burr</em> yang disepakati bersama antara inspektur Tier 1 dan supervisor Tier 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah batas <em>burr</em> $0{,}10\,\text{mm}$ disepakati dengan foto makro dan verifikasi awal coil baja diwajibkan, persentase cacat yang lolos ke lini perakitan langsung turun 90% dalam 2 minggu pertama. Latihan: jelaskan mengapa <em>boundary sample</em> wajib ditandatangani kedua pihak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi perubahan harga komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Bab 3, Bab 9, dan Bab 10. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Meningkatkan pemeriksaan IQC secara permanen tanpa menetapkan target pemulihan ke proses produksi Tier 2.</p>
  </details>


  <details>
  <summary><h3>C. Audit Proses Bersama dan Penemuan Akar Masalah di Lantai Stamping</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan kunjungan audit terarah dan teknik 5-Why di pabrik Tier 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keterkaitan temuan lapangan (keausan die, pemeliharaan molor, tanpa verifikasi coil) dengan angka PPM tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Temuan kunci: jadwal pengasahan <em>punch/die</em> tidak berbasis jumlah pukulan (<em>stroke count</em>); tidak ada <em>coil straightener check</em>; ukuran lubang diukur memakai penggaris baja kasar alih-alih <em>pin gauge</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Gap finding</em>: perbedaan nyata antara proses yang diasumsikan berjalan dengan praktik operasional aktual di lantai produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rantai 5-Why lapangan: (1) tepi tajam terjadi karena celah pisau die membesar; (2) die aus melewati batas karena diasah hanya 'kalau sudah kelihatan tajam'; (3) tidak ada penghitung <em>stroke</em> atau jadwal preventif; (4) alat ukur di mesin tidak memadai untuk deteksi awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inspektur Tier 2 sebelumnya hanya mengecek dimensi awal shift dan tidak pernah mengecek ulang saat pergantian gulungan baja baru; audit mengidentifikasi celah tersebut di baris PFMEA. Latihan: tulis satu temuan audit P-B-K untuk ketiadaan jadwal pengasahan die.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi desain geometri cetakan progresif.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan metode investigasi Bab 14 dan audit proses Bab 15. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan operator tekan atas terjadinya <em>burr</em> padahal mata pisau die sudah melewati batas masa pakai.</p>
  </details>


  <details>
  <summary><h3>D. Implementasi Perbaikan, Revisi Control Plan, dan Uji Pemulihan</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan perbaikan sistematis dan membuktikan hasil melalui tren penurunan PPM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi keberhasilan paket perbaikan (jadwal <em>stroke</em> die, <em>pin gauge</em>, SPC sederhana, dan verifikasi 5 lot).</p>
  <h4>Poin bahasan</h4>
  <p>Pemasangan penghitung <em>stroke</em> otomatis (servis tiap 25.000 pukulan); pengadaan <em>go/no-go pin gauge</em> terkalibrasi; pembaruan <em>Control Plan</em> &amp; instruksi awal shift; monitoring 5 lot Tightened.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Sustainment proof</em>: konsistensi hasil mutu yang melampaui periode uji coba awal berkat perubahan permanen pada sistem pemeliharaan dan kontrol proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pemulihan: pantau 5 lot pengiriman beruntun pada skema Tightened; catat jumlah cacat aktual (0 cacat kritis, PPM turun dari 1.800 ke 40 PPM) lalu kembalikan ke inspeksi Normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam 4 bulan pasca-perbaikan, OTD naik dari 82% menjadi 96%, PPM turun menjadi 40 PPM, dan total biaya sortir/henti lini turun dari Rp18.000.000 menjadi nol. Latihan: hitung persentase penurunan PPM dari 1.800 menjadi 40 PPM.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi data sensor IoT pabrik pintar.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sinergi Bab 6, Bab 10, dan Bab 16 dalam praktik nyata. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pelatihan ulang operator pengganti saat personel lama pindah shift sehingga praktik cek awal hilang lagi.</p>
  </details>


  <details>
  <summary><h3>E. Pelajaran yang Dipetik (Lessons Learned) dan Replikasi Sistemik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah satu kasus sukses menjadi standar baku bagi seluruh pemasok serupa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rangkuman <em>lessons learned</em> yang dapat direplikasi ke pemasok stamping maupun plastik lainnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pola masalah umum pemasok lokal (ketergantungan individu, alat ukur kurang, jadwal servis reaktif); 3 aturan pencegahan yang dimasukkan ke checklist kualifikasi pemasok baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Horizontal replication</em>: memanfaatkan pembelajaran satu proyek untuk mencegah masalah serupa muncul di pemasok baru lainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembaruan standar: (1) tambahkan cek keberadaan penghitung <em>stroke</em> ke SAQ Bab 2; (2) wajibkan <em>boundary sample</em> visual sejak tahap PPAP; (3) masukkan pemantauan revisi Control Plan ke agenda QBR triwulanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah pelajaran kasus braket dimasukkan ke formulir kualifikasi pemasok baru, 2 calon pemasok stamping lain langsung meningkatkan kontrol pemeliharaan die sebelum produksi perdana dimulai. Latihan: rumuskan 3 poin pelajaran terpenting dari studi kasus Bab 17.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas publikasi ilmiah eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ringkasan komprehensif implementasi pada bab penutup Bab 18. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan laporan penutupan kasus di arsip folder lama tanpa pernah memperbarui formulir kualifikasi pemasok baru.</p>
  </details>


</details>


<details>
<summary><h2>Bab 18: Digitalisasi Mutu Pemasok dan Peta Jalan Implementasi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup membahas pemanfaatan portal pemasok digital untuk mempercepat aliran data, plus peta jalan 90 hari membangun sistem mutu pemasok dari nol.</p>

  <details>
  <summary><h3>A. Arsitektur Dasar Portal Pemasok dan Aliran Data Digital</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi kesalahan salin manual dan keterlambatan email melalui satu sumber data bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi modul inti sistem manajemen mutu pemasok digital (SQM portal).</p>
  <h4>Poin bahasan</h4>
  <p>Modul utama: repositori sertifikat/ASL dengan pengingat kedaluwarsa otomatis; pengunggahan CoA/PPAP digital; alur tiket NCR/SCAR/8D terpantau; dasbor scorecard real-time.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Supplier Quality Management (SQM) Portal</em>: platform terpusat tempat pembeli dan pemasok bertukar dokumen mutu, data inspeksi, dan status tindakan korektif secara daring.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kesiapan digitalisasi: pastikan proses manual (formulir SQA, nomor lot, dan aturan switching rules) **sudah rapi dan konsisten** terlebih dahulu sebelum mengotomasi ke perangkat lunak agar tidak mempercepat kekacauan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengingat otomatis H-30 hari sebelum sertifikat ISO 9001 pemasok habis mencegah pembelian tidak sengaja dari pemasok tidak patuh tanpa harus mengecek spreadsheet satu per satu. Latihan: pilih 3 modul SQM yang paling mendesak bagi pabrik berkapasitas 50 pemasok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mempromosikan merek vendor perangkat lunak komersial tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh alur dokumen Bab 2–15 dalam satu arsitektur. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli perangkat lunak SQM mahal padahal definisi PPM, alur NCR, dan batas wewenang disposisi belum disepakati di internal pabrik.</p>
  </details>


  <details>
  <summary><h3>B. Digitalisasi Data IQC dan Integrasi Pengukuran Langsung</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat perekaman data inspeksi dan mengurangi risiko salah ketik manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur integrasi sederhana dari alat ukur digital menuju log inspeksi terpusat.</p>
  <h4>Poin bahasan</h4>
  <p>Koneksi mikrometer/kaliper USB/Bluetooth; pemindaian barcode label lot; perhitungan otomatis pass/fail terhadap batas toleransi; peringatan otomatis <em>switching rules</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Paperless IQC</em>: pelaksanaan pemeriksaan barang masuk menggunakan tablet atau komputer terhubung ke alat ukur tanpa formulir kertas bertumpuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahapan bertahap: (1) mulai dari formulir tablet/spreadsheet terkunci dengan validasi batas angka; (2) tambahkan pembaca barcode nomor lot; (3) integrasikan keluaran alat ukur langsung ke kolom data untuk parameter SC/CC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat inspektur menekan tombol kirim pada kaliper digital, angka langsung terisi di sel; jika di luar toleransi, sel menyala merah dan otomatis membuka draf tiket NCR tanpa perlu mengetik ulang. Latihan: sebutkan 2 manfaat langsung <em>paperless IQC</em> terhadap integritas data Bab 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur basis data SQL atau pengembangan aplikasi seluler.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kepastian data real-time untuk Bab 4 dan Bab 10. Sumber: [S1] Plast Plastics (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti formulir kertas dengan spreadsheet tanpa mengunci rumus batas toleransi sehingga mudah tertimpa secara tidak sengaja.</p>
  </details>


  <details>
  <summary><h3>C. Menggunakan Data Mutu Pemasok untuk Prediksi Risiko</h3></summary>
  <p><strong>Catatan:</strong> Beralih dari reaktif setelah barang cacat menjadi deteksi dini berbasis tren pergeseran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi 4 indikator peringatan dini (<em>leading indicators</em>) kegagalan mutu pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran bertahap nilai rata-rata CoA; peningkatan frekuensi revisi/keterlambatan pengiriman; pergantian staf mutu pemasok; pengajuan PCN mendadak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Leading indicator</em>: sinyal awal yang memberi tahu adanya peningkatan risiko cacat sebelum unit cacat benar-benar membanjiri lini produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjauan bulanan proaktif: pantau pemasok yang nilai PPM-nya masih 0 tetapi memiliki **2 sinyal dini sekaligus** (misal keterlambatan OTD turun drastis + manajer mutu lama mengundurkan diri); jadwalkan komunikasi preventif atau audit singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data CoA kekerasan poros dari pemasok perlahan bergeser mendekati batas bawah selama 4 batch berturut-turut meski belum keluar spesifikasi; SQE menghubungi pemasok untuk kalibrasi tungku sebelum cacat terjadi. Latihan: sebutkan 3 sinyal dini selain PPM yang wajib diawasi SQE.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan machine learning kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah antara pengawasan reaktif dan pencegahan proaktif. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau <em>lagging indicator</em> (jumlah keluhan dan line stop) saat kerugian besar sudah terlanjur terjadi.</p>
  </details>


  <details>
  <summary><h3>D. Peta Jalan 90 Hari Membangun Sistem Mutu Pemasok dari Nol</h3></summary>
  <p><strong>Catatan:</strong> Memberikan rencana aksi praktis terstruktur bagi pabrik yang belum memiliki sistem SQM formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan prioritas implementasi 30-60-90 hari untuk menertibkan mutu pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Hari 1–30 (Fondasi: ASL, segmentasi risiko, zona karantina kuning/hijau/merah, lembar NCR); Hari 31–60 (Operasional: standar IIS, tabel AQL + switching rules, pelacakan PPM & OTD); Hari 61–90 (Pencegahan: SQA resmi, SLA 8D, audit awal 5 pemasok kritis).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>90-day implementation roadmap</em>: jadwal bertahap terukur yang memprioritaskan stabilitas pengendalian cepat sebelum sistem pencegahan jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keberhasilan: tetapkan satu pemilik tugas (SQE/Quality Lead) dan tinjauan kemajuan setiap Jumat; fokus selesaikan 5 pemasok penyumbang risiko terbesar terlebih dahulu daripada seluruh 100 pemasok sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik komponen baru yang menerapkan peta jalan 90 hari berhasil menata zona karantina, menerbitkan SQA ke 10 pemasok inti, dan menurunkan keluhan barang datang sebesar 45% pada bulan ketiga. Latihan: sesuaikan prioritas Hari 1–30 untuk pabrik perakitan elektronik kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rencana anggaran belanja modal tahunan (CAPEX).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh langkah praktis dari Bab 1 hingga Bab 17. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengaktifkan seluruh program (PPAP penuh, skip-lot, portal digital, audit besar) serentak di minggu pertama hingga tim kewalahan.</p>
  </details>


  <details>
  <summary><h3>E. Daftar Periksa Kematangan Mutu Pemasok Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat evaluasi diri untuk mengukur kemajuan tata kelola mutu rantai pasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai tingkat kematangan manajemen mutu pemasok organisasinya dalam skala 1–4.</p>
  <h4>Poin bahasan</h4>
  <p>Lima pilar penilaian: (1) Seleksi & SQA; (2) APQP/PPAP & Control Plan; (3) IQC & Switching Rules; (4) NCR/SCAR & Chargeback; (5) Audit & Pengembangan Pemasok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Maturity matrix</em>: tabel evaluasi berjenjang dari tingkat Reaktif (Level 1), Terkelola (Level 2), Proaktif (Level 3), hingga Kemitraan Unggul (Level 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengukuran tahunan: beri skor 1–4 pada masing-masing pilar berdasarkan bukti nyata di lapangan (bukan asumsi); prioritaskan investasi sumber daya tahun depan pada pilar dengan skor terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik meraih skor 3 pada IQC/AQL tetapi masih skor 1 pada APQP/PPAP dan skor 1 pada audit Tier 2; rencana tahun depan difokuskan membangun gerbang APQP-3 dan program audit pemasok kritis. Latihan: lakukan penilaian mandiri jujur 1–4 untuk 5 pilar di tempat kerja atau studi kasus Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit eksternal sertifikasi ISO 9001 atau IATF 16949.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 60 dan mengarahkan pembaca ke studi kasus terpadu Buku 61. Sumber: [S4] IATF 16949:2016.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai tingkat kematangan sendiri tinggi (Level 4) hanya karena seluruh formulir tersedia di komputer meski jarang dijalankan di lapangan.</p>
  </details>


  <details>
  <summary><h3>F. Rujukan Silang Menuju Studi Kasus Terpadu dan Rumpun Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan batas akhir Buku 60 secara tegas dalam peta kurikulum seri Teknik Produksi dan Manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan topik lanjutan yang dirujuk ke buku tetangga tanpa tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <p>Jembatan menuju Buku 61 (studi kasus terpadu penurunan cacat 8% ke &lt;1%: SPC + DOE + supplier + audit Tier 2); rujukan ke Buku 59 (audit sertifikasi ISO 9001 &amp; IATF 16949 penuh), rumpun Metrologi (kalibrasi/GUM), dan rumpun Sistem Produksi (logistik &amp; penanganan material).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Scope handoff</em>: penyerahan eksplisit pembahasan lanjutan ke buku pasangan guna menjaga fokus dan mencegah duplikasi materi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta baca: setelah menguasai pengendalian pemasok di Buku 60, lanjutkan ke studi kasus penurunan cacat menyeluruh di Buku 61 untuk melihat interaksi langsung antara pemasok, SPC, dan DOE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembaca yang membutuhkan prosedur audit sertifikasi pihak ketiga ISO 9001 langsung diarahkan ke Buku 59, bukan mengulang di Buku 60. Latihan: sebutkan buku pasangan yang tepat untuk topik ketidakpastian kalibrasi dan topik tata letak gudang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ulang isi detail buku tetangga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan global seri Pengendalian Mutu dan Six Sigma. Sumber: [S3] AIAG APQP-3 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur pembahasan penuh teknik logistik gudang dan negosiasi pengadaan ke dalam lingkup manajemen mutu pemasok.</p>
  </details>


</details>


<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah ini dapat ditelusuri langsung dan mendukung isi Brief pada Bab 1–18.</p>
<ol>
<li><strong>[S1]</strong> Plast Plastics Editorial. (2026, 18 Oktober). <em>ANSI/ASQ Z1.4 vs ISO 2859-1: Sampling Explained</em>. <a href="https://plastplastics.com/insights/ansi-asq-z1-4-vs-iso-2859-1-what-manufacturers-need-to-know-about-sampling">https://plastplastics.com/insights/ansi-asq-z1-4-vs-iso-2859-1-what-manufacturers-need-to-know-about-sampling</a></li>
<li><strong>[S2]</strong> Geneva, S. (2023). <em>ANSI/ASQ Z1.4-2003 (R2018): Sampling Procedures and Tables for Inspection by Attributes</em>. Association of American Railroads (AAR) QA Conference Presentation. <a href="https://aar.com/standards/pdfs/2023QAConferencePresentations/6%20-%20ANSI%20Z1.4%20Sample%20Methodology%20-%20Steve%20Geneva.pdf">https://aar.com/standards/pdfs/2023QAConferencePresentations/6%20-%20ANSI%20Z1.4%20Sample%20Methodology%20-%20Steve%20Geneva.pdf</a></li>
<li><strong>[S3]</strong> Automotive Industry Action Group (AIAG). (2024, Maret). <em>Advanced Product Quality Planning (APQP), 3rd Edition &amp; Control Plan, 1st Edition</em>. <a href="https://www.aiag.org/training-and-resources/manuals/details/APQP-3">https://www.aiag.org/training-and-resources/manuals/details/APQP-3</a></li>
<li><strong>[S4]</strong> International Automotive Task Force (IATF). (2020). <em>IATF 16949:2016 — Sanctioned Interpretations (Clause 8.4.2.3 Supplier Quality Management System Development &amp; External Laboratories)</em>. <a href="https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf">https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf</a></li>
</ol>
</details>
