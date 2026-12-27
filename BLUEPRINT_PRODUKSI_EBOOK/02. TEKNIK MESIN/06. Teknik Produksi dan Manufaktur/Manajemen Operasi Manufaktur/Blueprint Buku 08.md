<h1>Biaya Manufaktur: Dari Mesin ke Harga Jual</h1>

<p><strong>Identitas Buku:</strong> Bidang <code>02. TEKNIK MESIN</code> · Cabang <code>06. Teknik Produksi dan Manufaktur</code> · Rumpun <code>Manajemen Operasi Manufaktur</code> · Slot <code>Blueprint Buku 08.md</code> (ID Master Tracker: <code>#415</code>) · Level pembaca: mahasiswa teknik mesin/industri, insinyur produksi, estimator biaya (RFQ), dan manajer pabrik skala kecil–menengah.</p>

<p><strong>Batas Cakupan:</strong> Costing manufaktur: biaya bahan baku langsung, tenaga kerja langsung, overhead pabrik (FOH); tarif jam mesin (<em>machine hour rate</em> / MHR) dan perbandingan <em>absorption</em> versus <em>variable costing</em>; estimasi biaya cepat untuk penawaran (RFQ); pengaruh <em>scrap</em> dan <em>rework</em> terhadap biaya unit baik; margin, markup, dan titik impas (<em>break-even</em>); serta hubungan biaya operasional dengan keputusan <em>make vs buy</em> dan investasi mesin. <strong>TIDAK</strong> membahas akuntansi biaya keuangan lengkap dan implementasi perangkat lunak ERP (di luar 12 bidang: akuntansi keuangan dan sistem informasi), <strong>TIDAK</strong> membahas <em>Cost of Quality</em> (CoQ) penuh (milik Buku 57, Teknik Produksi dan Manufaktur), <strong>TIDAK</strong> membahas rincian tarif energi dan utilitas pabrik (milik rumpun Manajemen Energi dan Utilitas Pabrik di Rekayasa Terapan dan Keandalan), dan <strong>TIDAK</strong> membahas derivasi lengkap diskonto/NPV/IRR (milik rumpun Matematika Keuangan, Bidang 01 Matematika).</p>

<h2>Daftar Pustaka Kunci</h2>
<ul>
<li><strong>Boothroyd, G., Dewhurst, P., &amp; Knight, W. A. (2011).</strong> <em>Product Design for Manufacture and Assembly</em> (3rd Ed.). Boca Raton, FL: CRC Press. ISBN <code>9781420089271</code>. (<a href="https://www.routledge.com/Product-Design-for-Manufacture-and-Assembly/Boothroyd-Dewhurst-Knight/p/book/9781420089271">Routledge/CRC Press</a>)</li>
<li><strong>Datar, S. M., &amp; Rajan, M. V. (2021).</strong> <em>Horngren's Cost Accounting: A Managerial Emphasis</em> (17th Global Ed.). Harlow: Pearson. ISBN <code>9781292363165</code>. (<a href="https://www.pearson.com/nl/en_NL/higher-education/subject-catalogue/accounting-and-taxation/Horngrens-Cost-Accounting-Datar-Rajan-17e.html">Pearson</a>)</li>
<li><strong>Groover, M. P. (2019).</strong> <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (5th Ed.). Pearson. ISBN <code>9780134605463</code>. (Rujukan pendamping: <em>Fundamentals of Modern Manufacturing</em>, 4th Ed., Wiley, 2010, ISBN <code>9780470467008</code>)</li>
<li><strong>Kalpakjian, S., &amp; Schmid, S. R. (2023).</strong> <em>Manufacturing Engineering and Technology</em> (8th Ed. in SI Units). Pearson Education. ISBN <code>9781292422244</code> (eBook <code>9781292422299</code>). (<a href="https://www.pearson.com/en-us/subject-catalog/p/manufacturing-engineering-and-technology/P200000003217/9780135211427">Pearson</a>)</li>
</ul>

<h2>Daftar Bab Buku 08</h2>
<p>Peta struktur dirancang bervariasi (5–7 subbab per bab) untuk membangun alur logis dari anatomi biaya lantai pabrik, perhitungan bahan–tenaga kerja–FOH–MHR, perkakas, rekonsiliasi <em>absorption</em> vs <em>variable costing</em>, kualitas operasional (<em>scrap/rework</em>), kuotasi cepat, sistem akumulasi dan varians, analisis CVP/BEP, strategi harga jual, keputusan investasi mesin, DFM/DFA, logistik, studi kasus terpadu rumah bantalan (<em>bearing housing</em>), hingga tata kelola pembaruan tarif biaya.</p>

<details>
<summary><h2>Bab 1: Anatomi dan Struktur Biaya Manufaktur</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan komponen biaya dari bahan baku hingga harga pokok produksi (COGM) serta membedakannya dari biaya periode non-produksi.</p>
  <details>
  <summary><h3>A. Klasifikasi Biaya Langsung dan Tidak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan biaya langsung (direct cost) dan biaya tidak langsung (indirect cost) berdasarkan keterlacakan terhadap objek biaya produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan biaya langsung (direct cost) dan biaya tidak langsung (indirect cost) berdasarkan keterlacakan terhadap objek biaya produk.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Bahan baku langsung (direct material), tenaga kerja langsung (direct labor), overhead pabrik (FOH), biaya primer (prime cost), biaya konversi (conversion cost), serta objek biaya (cost object).</p>
  <h4>Definisi &amp; notasi</h4><p>DM = biaya bahan baku langsung (Rp/unit); DL = tenaga kerja langsung (Rp/unit); FOH = overhead pabrik (Rp/unit); Prime = DM + DL; Conv = DL + FOH.</p>
  <h4>Rumus &amp; prosedur</h4><p>COGM_unit = DM + DL + FOH; Prime Cost = DM + DL; Conversion Cost = DL + FOH. Langkah: (1) tetapkan objek biaya (batch/unit/mesin), (2) pisahkan biaya yang dapat ditelusuri langsung, (3) kelompokkan sisanya ke FOH.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja berbiaya DM Rp120.000, DL Rp45.000, dan FOH alokasi Rp85.000. Prime Cost = Rp165.000; Conversion Cost = Rp130.000; COGM_unit = Rp250.000. Latihan: Hitung Prime, Conversion, dan COGM untuk komponen dengan DM Rp78.000, DL Rp32.000, FOH Rp60.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjurnalan akuntansi keuangan penuh atau penyusunan laporan laba rugi eksternal.</p>
  <h4>Keterkaitan</h4><p>Fondasi klasifikasi untuk Bab 2–4; mengarah ke perhitungan COGM dan harga jual Bab 14. Sumber: Datar &amp; Rajan (2021), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gaji mandor atau pelumas mesin ke dalam tenaga kerja langsung/bahan langsung.</p>
  </details>
  <details>
  <summary><h3>B. Perilaku Biaya: Tetap, Variabel, dan Semi-Variabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengklasifikasikan perilaku biaya terhadap perubahan volume produksi guna membangun model biaya yang akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan perilaku biaya terhadap perubahan volume produksi guna membangun model biaya yang akurat.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Biaya tetap (fixed cost), biaya variabel (variable cost), biaya semi-variabel (mixed cost), rentang relevan (relevant range), serta biaya tetap bertahap (step-fixed cost).</p>
  <h4>Definisi &amp; notasi</h4><p>TC = total biaya (Rp); FC = biaya tetap total (Rp/periode); v = biaya variabel per unit (Rp/unit); Q = volume produksi (unit).</p>
  <h4>Rumus &amp; prosedur</h4><p>TC(Q) = FC + v × Q. Metode high-low: v = (TC_tinggi - TC_rendah) / (Q_tinggi - Q_rendah); FC = TC_tinggi - v × Q_tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya listrik dan pelumas tercatat Rp42.000.000 pada Q=1.000 unit dan Rp66.000.000 pada Q=2.200 unit. v = Rp24.000.000 / 1.200 = Rp20.000/unit; FC = Rp42.000.000 - Rp20.000.000 = Rp22.000.000. Latihan: Tentukan FC dan v bila TC(800)=Rp30.000.000 dan TC(1.600)=Rp46.000.000.</p>
  <h4>Batas Cakupan</h4><p>Analisis linier berlaku hanya dalam rentang relevan kapasitas pabrik saat ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 8 (variable costing) dan Bab 14 (analisis titik impas). Sumber: Datar &amp; Rajan (2021), Bab 2 &amp; Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap depresiasi garis lurus sebagai biaya variabel per unit saat memproyeksikan total biaya.</p>
  </details>
  <details>
  <summary><h3>C. Dari Biaya Produksi ke Harga Pokok Penjualan (COGS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun alur akumulasi biaya dari persediaan bahan baku, barang dalam proses (WIP), barang jadi, hingga COGS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun alur akumulasi biaya dari persediaan bahan baku, barang dalam proses (WIP), barang jadi, hingga COGS.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Persediaan awal dan akhir (bahan baku, WIP, finished goods), harga pokok produksi (COGM), dan perbedaan biaya produk versus biaya periode (SG&amp;A).</p>
  <h4>Definisi &amp; notasi</h4><p>COGM = DM_used + DL + FOH + WIP_awal - WIP_akhir; COGS = FG_awal + COGM - FG_akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>DM_used = RM_awal + Pembelian - RM_akhir; COGM = DM_used + DL + FOH + (WIP_awal - WIP_akhir); COGS = COGM + (FG_awal - FG_akhir).</p>
  <h4>Contoh &amp; latihan</h4><p>DM_used Rp300 jt, DL Rp120 jt, FOH Rp180 jt, WIP_awal Rp40 jt, WIP_akhir Rp60 jt. COGM = 600 + 40 - 60 = Rp580 jt. Jika FG_awal Rp50 jt dan FG_akhir Rp30 jt, COGS = Rp600 jt. Latihan: Hitung COGM dan COGS bila WIP_akhir naik menjadi Rp90 jt.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode penilaian persediaan FIFO/LIFO/average secara perpajakan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut dari 1.A; digunakan untuk rekonsiliasi margin laba kotor pada Bab 15. Sumber: Datar &amp; Rajan (2021), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan biaya komisi penjualan atau iklan ke dalam COGM pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Biaya Manufaktur dan Biaya Periodik Non-Produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan biaya konversi pabrik dari beban penjualan, administrasi umum (SG&amp;A), dan riset pengembangan (R&amp;D).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan biaya konversi pabrik dari beban penjualan, administrasi umum (SG&amp;A), dan riset pengembangan (R&amp;D).</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Batas pagar pabrik (factory gate), klasifikasi gaji teknisi produksi versus staf pemasaran, kemasan primer produksi versus distribusi ekspedisi.</p>
  <h4>Definisi &amp; notasi</h4><p>C_total = COGM_unit + SG&amp;A_unit; Gate = titik pemisah biaya inventoriable dan biaya periode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Harga Pokok Penuh = COGS + SG&amp;A + R&amp;D teralokasi. Rasio SG&amp;A = (SG&amp;A / Penjualan) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit katup memiliki COGM Rp180.000, kemasan pengiriman Rp8.000, dan beban SG&amp;A teralokasi Rp22.000. Biaya penuh sebelum laba adalah Rp210.000. Latihan: Klasifikasikan 6 pos biaya bengkel bubut CNC ke produksi atau periode.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akuntansi pajak penghasilan atau konsolidasi laporan keuangan korporat.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan penetapan harga jual penuh di Bab 14. Sumber: Groover (2019), Bab 1 &amp; Datar &amp; Rajan (2021), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membebankan sewa kantor pusat langsung ke dalam tarif jam mesin CNC.</p>
  </details>
  <details>
  <summary><h3>E. Peta Aliran Biaya pada Lantai Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan keterkaitan fisik antara aliran material, mesin, tenaga kerja, dan pembentukan nilai tambah biaya di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan keterkaitan fisik antara aliran material, mesin, tenaga kerja, dan pembentukan nilai tambah biaya di lantai produksi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Titik pengumpulan biaya (cost pool), pelacakan waktu siklus di stasiun kerja, penentuan nilai tambah (value-added) terhadap pemborosan (non-value-added).</p>
  <h4>Definisi &amp; notasi</h4><p>VA = biaya operasi pengubah bentuk/fungsi; NVA = biaya tunggu, transportasi berlebih, inspeksi ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio VA = (Biaya_VA / Total_Biaya_Konversi) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari total konversi Rp100.000/unit, Rp62.000 berasal dari permesinan dan perakitan (VA), sisanya Rp38.000 dari pemindahan antar-area dan antrean (NVA). Rasio VA = 62%. Latihan: Petakan 4 pos NVA pada lini stamping pelat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pemetaan VSM secara mendalam (milik Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 ke perincian bahan (Bab 2), tenaga kerja (Bab 3), dan FOH (Bab 4). Sumber: Groover (2019), Bab 1–3.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh biaya inspeksi dan transportasi internal menambah nilai bagi pelanggan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Perhitungan Biaya Bahan Baku Langsung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penghitungan kebutuhan bahan kotor terhadap berat bersih produk, faktor susut potongan, harga bersih pembelian, dan nilai kredit skrap.</p>
  <details>
  <summary><h3>A. Berat Bersih, Berat Kotor, dan Faktor Sisa Bahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung kebutuhan bahan baku kotor (gross material) dari berat bersih komponen (net weight) beserta kelonggaran potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kebutuhan bahan baku kotor (gross material) dari berat bersih komponen (net weight) beserta kelonggaran potong.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Berat bersih komponen, kerf potong gergaji/laser, sisa ujung batang (bar end), flashing tempa, serta faktor utilisasi material.</p>
  <h4>Definisi &amp; notasi</h4><p>W_net = berat jadi (kg); W_gross = berat bahan masuk (kg); U_mat = utilisasi material (%); C_mat = harga bahan (Rp/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>U_mat = (W_net / W_gross) × 100%; W_gross = W_net / (U_mat / 100); DM_gross = W_gross × C_mat.</p>
  <h4>Contoh &amp; latihan</h4><p>Braket baja W_net = 1,40 kg dipotong dari pelat dengan utilisasi 70% seharga Rp22.000/kg. W_gross = 1,40 / 0,70 = 2,00 kg; DM_gross = Rp44.000/unit. Latihan: Hitung W_gross dan biaya bahan bila utilisasi naik menjadi 80%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi algoritma nesting CAD secara komputasional.</p>
  <h4>Keterkaitan</h4><p>Prasyarat perhitungan scrap/rework Bab 11 dan estimasi cepat Bab 10. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 2 &amp; 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung biaya bahan hanya berdasarkan berat akhir di gambar teknik (W_net).</p>
  </details>
  <details>
  <summary><h3>B. Komponen Beli (Purchased Parts) dan Sub-Rakitan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung kontribusi biaya komponen standar (baut, bantalan, seal) dan komponen subkontrak ke dalam BOM biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kontribusi biaya komponen standar (baut, bantalan, seal) dan komponen subkontrak ke dalam BOM biaya.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup BOM berjenjang (indented BOM), harga landed cost (CIF + bea masuk + angkut lokal), dan kelonggaran kehilangan komponen kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>C_landed = Harga_fob + Ongkos_kirim + Asuransi + Bea + Penanganan; k_loss = faktor kehilangan (1–3%).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_komponen = Σ(n_i × C_landed,i × (1 + k_loss,i)).</p>
  <h4>Contoh &amp; latihan</h4><p>Rakitan pompa memakai 4 baut M10 (@Rp3.500, k_loss 2%) dan 2 bantalan (@Rp65.000, k_loss 0%). C_komponen = 4×3.500×1,02 + 2×65.000 = Rp14.280 + Rp130.000 = Rp144.280. Latihan: Tambahkan 1 seal seharga Rp18.000 (k_loss 1%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi tender pemasok atau kontrak pembelian jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Mendukung penyusunan Bill of Materials berbiaya pada Bab 10. Sumber: Kalpakjian &amp; Schmid (2023), Bab 40.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ongkos kirim dan bea impor dalam menentukan harga komponen impor.</p>
  </details>
  <details>
  <summary><h3>C. Kredit Nilai Jual Sisa Bahan (Scrap Recovery Credit)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperhitungkan potongan biaya bahan dari penjualan geram logam atau sisa potongan yang masih bernilai ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperhitungkan potongan biaya bahan dari penjualan geram logam atau sisa potongan yang masih bernilai ekonomis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Harga jual sisa logam (chip/offcut), tingkat kemurnian campuran logam, biaya pemilahan/pengeringan geram, dan nilai bersih kredit skrap.</p>
  <h4>Definisi &amp; notasi</h4><p>W_scrap = W_gross - W_net (kg); P_scrap = harga jual bersih skrap (Rp/kg); DM_net = DM_gross - W_scrap × P_scrap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kredit = (W_gross - W_net) × P_scrap; DM_net = W_gross × C_mat - Kredit.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros bubut aluminium W_gross = 3,2 kg (Rp55.000/kg), W_net = 1,8 kg, P_scrap = Rp18.000/kg. DM_gross = Rp176.000; Kredit = 1,4 × Rp18.000 = Rp25.200; DM_net = Rp150.800. Latihan: Hitung DM_net jika P_scrap turun menjadi Rp12.000/kg karena tercampur baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengolahan limbah B3 cair seperti emulsi pendingin (milik Bidang 09).</p>
  <h4>Keterkaitan</h4><p>Membedakan sisa proses normal dari scrap cacat produksi di Bab 11. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengkredit sisa bahan dengan harga beli bahan baku baru.</p>
  </details>
  <details>
  <summary><h3>D. Biaya Bahan Pembantu dan Bahan Habis Pakai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilah bahan habis pakai (consumables) yang praktis dibebankan langsung per produk versus yang masuk FOH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilah bahan habis pakai (consumables) yang praktis dibebankan langsung per produk versus yang masuk FOH.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Kawat las, gas pelindung argon/CO2, pelapisan cat, bahan abrasive, serta ambang materialitas biaya.</p>
  <h4>Definisi &amp; notasi</h4><p>C_weld = m_kawat × P_kawat + Q_gas × t_las × P_gas; ambang materialitas biasanya 1% dari total DM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya cat/m² = (P_cat_liter / Daya_sebar_m2_liter) × Jumlah_lapisan × (1 + Faktor_overspray).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengelasan membutuhkan 0,4 kg kawat (@Rp45.000/kg) dan gas 15 L/menit selama 10 menit (@Rp120/L). C_weld = Rp18.000 + Rp18.000 = Rp36.000. Latihan: Hitung biaya cat 2 lapis untuk luas 4 m², daya sebar 10 m²/L, harga Rp150.000/L, overspray 25%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metalurgi las atau formulasi kimia cat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi DM Bab 2.A dan menentukan batas masuk ke FOH Bab 4. Sumber: Groover (2019), Bab 30 &amp; 31.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor overspray saat mengestimasi kebutuhan cat semprot.</p>
  </details>
  <details>
  <summary><h3>E. Risiko Fluktuasi Harga Bahan dan Diskon Kuantitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis dampak perubahan harga komoditas logam serta diskon pembelian massal terhadap biaya per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis dampak perubahan harga komoditas logam serta diskon pembelian massal terhadap biaya per unit.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Sensitivitas harga baja/aluminium/tembaga, diskon volume (quantity break), serta biaya simpan tambahan (carrying cost).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔCOGM = W_gross × ΔC_mat; Penghematan_net = Diskon_total - ΔBiaya_simpan.</p>
  <h4>Rumus &amp; prosedur</h4><p>% Dampak harga = (ΔDM / COGM_awal) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Harga baja naik 10% dari Rp20.000 ke Rp22.000/kg pada komponen dengan W_gross = 2,5 kg dan COGM awal Rp100.000. ΔDM = Rp5.000, menaikkan COGM menjadi Rp105.000 (+5,0%). Latihan: Evaluasi diskon 4% pembelian 5 ton vs tambahan biaya simpan Rp6.000.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrak berjangka komoditas (hedging) keuangan.</p>
  <h4>Keterkaitan</h4><p>Terkait analisis sensitivitas margin harga jual di Bab 15. Sumber: Kalpakjian &amp; Schmid (2023), Bab 40.</p>
  <h4>Kesalahan umum</h4><p>Mengambil diskon volume terbesar tanpa menghitung biaya simpan dan risiko usang.</p>
  </details>
  <details>
  <summary><h3>F. Contoh Perhitungan Terpadu Bahan Baku Komponen Pemesinan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengintegrasikan seluruh komponen biaya bahan (potong, komponen beli, kredit skrap, dan bahan habis pakai).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengintegrasikan seluruh komponen biaya bahan (potong, komponen beli, kredit skrap, dan bahan habis pakai).</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Studi kasus blok manifold aluminium dari pelat 6061-T6 termasuk anodizing subkontrak dan fitting kuningan.</p>
  <h4>Definisi &amp; notasi</h4><p>DM_total = DM_gross - Kredit_scrap + C_komponen + C_habis_pakai + C_subkontrak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total = (W_gross × C_mat) - ((W_gross - W_net) × P_scrap) + ΣC_beli + C_surface.</p>
  <h4>Contoh &amp; latihan</h4><p>W_gross 4,0 kg (Rp60.000/kg), W_net 2,2 kg, P_scrap Rp20.000/kg, 4 fitting @Rp15.000, anodizing Rp35.000. DM_total = 240.000 - 36.000 + 60.000 + 35.000 = Rp299.000. Latihan: Hitung ulang bila berat W_gross turun menjadi 3,4 kg dengan ekstrusi mendekati bentuk akhir.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada biaya bahan; waktu mesin dan FOH dihitung pada bab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 ke Bab 3 (tenaga kerja) dan Bab 10 (estimasi cepat). Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ganda biaya bahan saat proses finishing subkontrak juga mencantumkan komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Biaya Tenaga Kerja Langsung dan Waktu Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penetapan waktu baku operasi, faktor efisiensi operator, tarif upah bermuatan tunjangan, serta pengaruh kurva belajar terhadap biaya per unit.</p>
  <details>
  <summary><h3>A. Waktu Normal, Kelonggaran, dan Waktu Baku Operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan waktu baku (standard time) sebagai dasar perhitungan biaya tenaga kerja langsung per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan waktu baku (standard time) sebagai dasar perhitungan biaya tenaga kerja langsung per unit.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Waktu observasi (observed time), faktor penyesuaian kinerja (rating factor), waktu normal (normal time), kelonggaran (allowance: pribadi, lelah, tunda).</p>
  <h4>Definisi &amp; notasi</h4><p>OT = waktu observasi (menit); RF = rating factor (desimal); NT = OT × RF; A = allowance (%); ST = waktu baku (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>ST = NT × (1 + A) atau ST = NT / (1 - A) sesuai konvensi perusahaan. (Di sini digunakan standar industri ST = NT / (1 - A) untuk keandalan pada A besar).</p>
  <h4>Contoh &amp; latihan</h4><p>OT = 4,0 menit, RF = 1,05, allowance A = 15% (0,15). NT = 4,20 menit; ST = 4,20 / 0,85 = 4,94 menit/unit. Latihan: Hitung ST jika OT = 6,5 menit, RF = 0,95, A = 12%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengukuran waktu MTM-1 rinci atau ergonomi stasiun kerja.</p>
  <h4>Keterkaitan</h4><p>Input langsung bagi biaya DL di Bab 3.B dan jam mesin di Bab 5. Sumber: Groover (2019), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waktu observasi tercepat saat operator diawasi sebagai waktu baku produksi.</p>
  </details>
  <details>
  <summary><h3>B. Tarif Upah Tenaga Kerja Bermuatan (Burdened Labor Rate)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung tarif upah efektif per jam yang sudah memuat tunjangan wajib, lembur rata-rata, dan hari libur berbayar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tarif upah efektif per jam yang sudah memuat tunjangan wajib, lembur rata-rata, dan hari libur berbayar.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Gaji pokok bulanan, tunjangan tetap, iuran jaminan sosial/ketenagakerjaan, THR proporsional, jam kerja efektif setahun (net productive hours).</p>
  <h4>Definisi &amp; notasi</h4><p>W_gross_thn = total kompensasi tahunan (Rp/thn); H_eff = jam produktif aktual setahun (jam/thn); C_L = tarif upah bermuatan (Rp/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_L = W_gross_thn / H_eff. DL_unit = C_L × (ST / 60).</p>
  <h4>Contoh &amp; latihan</h4><p>Kompensasi tahunan operator Rp78.000.000 dengan H_eff = 1.800 jam/thn. C_L = Rp43.333/jam. Untuk ST = 12 menit, DL_unit = Rp43.333 × 0,20 = Rp8.667/unit. Latihan: Hitung C_L bila kompensasi naik 8% dan H_eff turun menjadi 1.750 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hukum ketenagakerjaan rinci atau skema pajak penghasilan PPh 21.</p>
  <h4>Keterkaitan</h4><p>Dipakai bersama waktu baku Bab 3.A dan model multi-mesin Bab 3.D. Sumber: Datar &amp; Rajan (2021), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membagi gaji bulanan hanya dengan 160 jam nominal tanpa memasukkan THR dan cuti berbayar.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Persiapan (Setup) dan Pengaruh Ukuran Batch</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengalokasikan biaya tenaga kerja persiapan (setup) terhadap ukuran lot produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengalokasikan biaya tenaga kerja persiapan (setup) terhadap ukuran lot produksi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Setup internal versus eksternal, biaya setup tetap per batch, dilusi biaya setup pada ukuran lot besar versus biaya simpan persediaan.</p>
  <h4>Definisi &amp; notasi</h4><p>T_su = waktu setup (menit); Q_batch = ukuran batch (unit); C_su_unit = (T_su / 60 × C_L) / Q_batch.</p>
  <h4>Rumus &amp; prosedur</h4><p>DL_total_unit = C_L × (T_su / (60 × Q_batch) + ST / 60).</p>
  <h4>Contoh &amp; latihan</h4><p>T_su = 90 menit, C_L = Rp45.000/jam, ST = 6 menit/unit. Pada Q=10 unit, DL_unit = (1,5×45.000)/10 + 4.500 = Rp11.250. Pada Q=100 unit, DL_unit = Rp5.175. Latihan: Tentukan ukuran batch agar porsi setup &lt;= Rp1.000/unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metodologi SMED teknis secara menyeluruh (milik Buku 03).</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan estimasi harga pesanan kecil vs besar di Bab 10. Sumber: Groover (2019), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu setup mesin saat menghitung penawaran pesanan prototipe berjumlah kecil.</p>
  </details>
  <details>
  <summary><h3>D. Multi-Machine Manning dan Rasio Operator-Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung biaya tenaga kerja per unit saat satu operator melayani beberapa mesin semi-otomatis secara paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung biaya tenaga kerja per unit saat satu operator melayani beberapa mesin semi-otomatis secara paralel.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Waktu pelayanan operator (loading/unloading + jalan), waktu siklus mesin otomatis, jumlah mesin optimal per operator (n_opt).</p>
  <h4>Definisi &amp; notasi</h4><p>T_m = waktu jalan otomatis mesin; T_s = waktu muat/bongkar; T_r = waktu jalan kaki antar-mesin; n_opt = jumlah mesin dilayani.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_opt = (T_m + T_s) / (T_s + T_r). Chourly = C_L + n × C_M.</p>
  <h4>Contoh &amp; latihan</h4><p>T_m = 222 s, T_s = 30 s, T_r = 12 s. n_opt = 252 / 42 = 6 mesin. Dengan C_L Rp45.000/jam dan C_M Rp90.000/jam, Chourly = Rp585.000/jam. Pada laju 85,7 unit/jam, biaya konversi = Rp6.826/unit (dibanding 1 operator-1 mesin pada laju 14,29 unit/jam dan tarif Rp135.000/jam = Rp9.450/unit). Latihan: Hitung n_opt bila T_m = 180 s.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan mesin identik tanpa gangguan acak selama siklus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tenaga kerja Bab 3 dengan tarif jam mesin Bab 5. Sumber: Groover (2019), Bab 4 &amp; 15.</p>
  <h4>Kesalahan umum</h4><p>Membebankan 100% upah operator penuh pada masing-masing mesin dalam klaster.</p>
  </details>
  <details>
  <summary><h3>E. Efek Kurva Belajar (Learning Curve) pada Tenaga Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memproyeksikan penurunan waktu tenaga kerja langsung per unit seiring bertambahnya produksi kumulatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memproyeksikan penurunan waktu tenaga kerja langsung per unit seiring bertambahnya produksi kumulatif.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Model Wright (rata-rata kumulatif), tingkat belajar (learning rate 80–90%), relevansi pada perakitan manual kompleks versus proses otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Y_x = waktu unit ke-x; a = waktu unit pertama; b = ln(LR)/ln(2); LR = tingkat belajar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Y_x = a × x^b. Untuk LR = 80%, b = -0,3219; untuk LR = 85%, b = -0,2345.</p>
  <h4>Contoh &amp; latihan</h4><p>Perakitan kabin pertama memakan 100 jam dengan LR = 85% (b = -0,2345). Unit ke-8 membutuhkan 100 × 8^(-0,2345) = 61,4 jam. Jika C_L = Rp50.000/jam, DL unit ke-8 turun dari Rp5.000.000 ke Rp3.070.000. Latihan: Hitung waktu unit ke-16 pada LR = 80%.</p>
  <h4>Batas Cakupan</h4><p>Tidak relevan untuk waktu siklus mesin CNC yang kaku dan otomatis penuh.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada estimasi biaya produk baru di Bab 10 dan harga bertahap di Bab 14. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kurva belajar 80% pada operasi pemotongan otomatis yang sudah stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Overhead Pabrik (Factory Overhead / FOH)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan klasifikasi komponen biaya tidak langsung pabrik, penyusunan cost pool, pemilihan pemicu biaya (cost driver), serta analisis varians pembebanan FOH.</p>
  <details>
  <summary><h3>A. Komponen Utama Factory Overhead (FOH)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi seluruh pos biaya produksi tidak langsung yang harus dikumpulkan dalam anggaran FOH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi seluruh pos biaya produksi tidak langsung yang harus dikumpulkan dalam anggaran FOH.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Tenaga kerja tidak langsung (supervisor, QA, logistik), bahan tidak langsung (oli, majun, perkakas kecil), depresiasi gedung/mesin, pemeliharaan, asuransi pabrik, dan utilitas dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>FOH_total = FOH_tetap + FOH_variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>FOH_total = Σ(Pos FOH tetap tahunan) + Σ(Pos FOH variabel sesuai tingkat aktivitas).</p>
  <h4>Contoh &amp; latihan</h4><p>FOH bulanan terdiri atas gaji supervisor Rp35 jt, depresiasi gedung Rp25 jt, perawatan mesin Rp20 jt, bahan tidak langsung Rp12 jt, dan utilitas pabrik Rp28 jt. Total FOH = Rp120 jt/bulan. Latihan: Pisahkan komponen tetap dan variabel dari daftar tersebut.</p>
  <h4>Batas Cakupan</h4><p>Rincian biaya energi/utilitas spesifik berada di rumpun Manajemen Energi dan Utilitas Pabrik.</p>
  <h4>Keterkaitan</h4><p>Basis data penyusunan tarif FOH di Bab 4.B dan tarif jam mesin di Bab 5. Sumber: Datar &amp; Rajan (2021), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan depresiasi mesin atau biaya perawatan rutin dari perhitungan FOH produk.</p>
  </details>
  <details>
  <summary><h3>B. Tarif FOH Ditentukan di Muka (Predetermined Overhead Rate)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung tarif FOH tahunan agar biaya produk dapat dihitung tepat waktu sepanjang tahun tanpa menunggu akhir bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tarif FOH tahunan agar biaya produk dapat dihitung tepat waktu sepanjang tahun tanpa menunggu akhir bulan.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Anggaran FOH tahunan, pemilihan aktivitas denominator (jam tenaga kerja, jam mesin, atau biaya DM), serta risiko distorsi volume rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>POHR = Predetermined Overhead Rate (Rp/dasar alokasi); B_FOH = anggaran FOH tahunan; B_act = anggaran aktivitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>POHR = B_FOH / B_act. FOH_dibebankan = POHR × Aktivitas_aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Anggaran FOH tahunan Rp1,8 miliar; anggaran jam mesin = 15.000 jam. POHR = Rp120.000/jam mesin. Pesanan yang memakan 4,5 jam mesin dibebani FOH Rp540.000. Latihan: Hitung POHR bila dasar alokasi diganti jam tenaga kerja langsung (20.000 jam).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan estimasi satu periode fiskal; wajib direkonsiliasi setiap akhir periode.</p>
  <h4>Keterkaitan</h4><p>Mengarah ke analisis over/under-applied FOH di Bab 4.E. Sumber: Datar &amp; Rajan (2021), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai aktivitas aktual bulanan yang fluktuatif sehingga biaya produk naik tajam saat sepi pesanan.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Cost Driver: Tradisional vs Departemental</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan akurasi alokasi FOH menggunakan satu tarif pabrik (plantwide) terhadap tarif per departemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan akurasi alokasi FOH menggunakan satu tarif pabrik (plantwide) terhadap tarif per departemen.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Distorsi subsidi silang (cross-subsidization) antara lini manual padat karya dan lini otomatis padat modal.</p>
  <h4>Definisi &amp; notasi</h4><p>R_plant = FOH_total / J_total; R_dept,k = FOH_k / J_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih biaya = |FOH_dept - FOH_plant| per unit produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Departemen CNC memiliki FOH Rp900 jt (6.000 jam mesin → Rp150.000/jam), departemen perakitan Rp300 jt (6.000 jam kerja → Rp50.000/jam). Tarif gabungan Rp100.000/jam akan membebani terlalu rendah produk CNC sebesar Rp50.000/jam. Latihan: Hitung selisih pada produk yang memakai 2 jam CNC dan 0,5 jam rakit.</p>
  <h4>Batas Cakupan</h4><p>Tidak masuk ke desain arsitektur sistem informasi akuntansi ERP.</p>
  <h4>Keterkaitan</h4><p>Menjembatani alokasi FOH tradisional ke Activity-Based Costing (ABC) di Bab 4.D. Sumber: Datar &amp; Rajan (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai jam tenaga kerja langsung sebagai dasar pembebanan pada pabrik serba otomatis.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Activity-Based Costing (ABC) di Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan konsep pemicu aktivitas untuk membebankan biaya setup, inspeksi, dan penanganan material secara adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep pemicu aktivitas untuk membebankan biaya setup, inspeksi, dan penanganan material secara adil.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Hirarki biaya (unit-level, batch-level, product-sustaining, facility-sustaining) serta perbandingan biaya batch kecil terhadap batch besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Rate_aktivitas = Cost_pool / Total_driver; FOH_produk = Σ(Rate_i × Driver_produk,i).</p>
  <h4>Rumus &amp; prosedur</h4><p>FOH_per_unit_ABC = (Biaya_unit + Biaya_batch/Q_batch + Biaya_produk/Q_produk).</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya pool setup Rp200 jt untuk 500 kali setup = Rp400.000/setup. Pesanan 10 unit menanggung Rp40.000/unit, sedangkan pesanan 1.000 unit hanya Rp400/unit. Latihan: Tambahkan aktivitas inspeksi Rp150.000/lot untuk 2 lot inspeksi.</p>
  <h4>Batas Cakupan</h4><p>Penerapan ABC penuh membutuhkan pencatatan data ERP; di sini fokus pada logika biaya rekayasa.</p>
  <h4>Keterkaitan</h4><p>Memperjelas alasan biaya pesanan kustom bervolume kecil jauh lebih mahal di Bab 10. Sumber: Datar &amp; Rajan (2021), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemicu tingkat batch saat menjual variasi produk berjumlah kecil.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Pembebanan Lebih dan Kurang (Over/Under-Applied FOH)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur selisih antara FOH yang dibebankan berdasarkan POHR terhadap FOH aktual yang terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur selisih antara FOH yang dibebankan berdasarkan POHR terhadap FOH aktual yang terjadi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Varians pengeluaran (spending variance), varians volume kapasitas (volume variance), dan dampak koreksi terhadap COGS.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔFOH = FOH_dibebankan - FOH_aktual. Jika ΔFOH &gt; 0 (over-applied); jika ΔFOH &lt; 0 (under-applied).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔFOH = (POHR × Jam_aktual) - FOH_aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>POHR Rp120.000/jam mesin, jam aktual 1.150 jam → dibebankan Rp138 jt. FOH aktual bulan itu Rp145 jt. Terjadi under-applied FOH sebesar Rp7 jt yang harus ditambahkan ke COGS. Latihan: Hitung ΔFOH bila jam aktual mencapai 1.300 jam dengan FOH aktual Rp148 jt.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjurnalan penutup buku besar bulanan.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi FOH sebelum masuk perhitungan Machine Hour Rate Bab 5. Sumber: Datar &amp; Rajan (2021), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap under-applied FOH selalu berarti pemborosan, padahal bisa akibat rendahnya utilisasi.</p>
  </details>
  <details>
  <summary><h3>F. Biaya Kapasitas Menganggur (Idle Capacity Cost)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung beban biaya kapasitas tak terpakai agar tidak mendistorsi harga pokok produk yang sedang dijual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beban biaya kapasitas tak terpakai agar tidak mendistorsi harga pokok produk yang sedang dijual.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Kapasitas teoretis, kapasitas praktis (practical capacity), kapasitas normal, dan death spiral penetapan harga.</p>
  <h4>Definisi &amp; notasi</h4><p>U = Aktivitas_aktual / Kapasitas_praktis; C_idle = FOH_tetap × (1 - U).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarif_praktis = FOH_tetap / Kapasitas_praktis.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin dengan FOH tetap Rp200 jt/thn memiliki kapasitas praktis 2.000 jam (Rp100.000/jam). Tahun ini hanya terpakai 1.200 jam. Biaya kapasitas menganggur = 800 × Rp100.000 = Rp80 jt. Jika dibebankan ke produk, tarif melonjak ke Rp166.667/jam dan memicu death spiral. Latihan: Hitung tarif pada utilisasi 85%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis pasar eksternal penyebab rendahnya permintaan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat penentuan denominator jam efektif pada Bab 5. Sumber: Datar &amp; Rajan (2021), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membebankan seluruh biaya depresiasi lini yang kosong ke produk yang masih laku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Tarif Jam Mesin (Machine Hour Rate / MHR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur rekayasa lengkap untuk menghitung tarif jam mesin dari investasi awal, umur ekonomis, ruang lantai, utilitas daya, dan pemeliharaan.</p>
  <details>
  <summary><h3>A. Komponen Tetap MHR: Depresiasi, Bunga Modal, dan Ruang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung porsi biaya tetap tahunan per jam mesin yang timbul dari kepemilikan aset dan ruang lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung porsi biaya tetap tahunan per jam mesin yang timbul dari kepemilikan aset dan ruang lantai.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Depresiasi garis lurus (straight-line), biaya bunga modal tertanam (opportunity cost of capital), asuransi aset, serta sewa ruang lantai (footprint mesin + area operator).</p>
  <h4>Definisi &amp; notasi</h4><p>P = harga beli + instalasi (Rp); S = nilai sisa (Rp); N = umur ekonomis (thn); r = tingkat bunga (%/thn); A_m = luas lantai (m²); C_space = tarif sewa (Rp/m²·thn).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dep = (P - S)/N; Bunga = ((P + S)/2) × r (pendekatan rata-rata); Sewa = A_m × C_space. MHR_tetap = (Dep + Bunga + Asuransi + Sewa) / H_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin CNC P = Rp1,2 M, S = Rp200 jt, N = 8 thn, r = 10%, asuransi Rp15 jt/thn, luas 20 m² (@Rp600.000/m²·thn), H_eff = 2.000 jam. Dep = Rp125 jt; Bunga = Rp70 jt; Sewa = Rp12 jt; Total = Rp222 jt → MHR_tetap = Rp111.000/jam. Latihan: Hitung ulang bila H_eff naik ke 3.600 jam (2 shift).</p>
  <h4>Batas Cakupan</h4><p>Dasar diskonto arus kas/NPV dibahas pada Matematika Keuangan (Bidang 01).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke komponen variabel MHR di Bab 5.B. Sumber: Groover (2019), Bab 3 &amp; Boothroyd, Dewhurst &amp; Knight (2011), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung bunga modal hanya dari nilai sisa atau mengabaikan biaya instalasi fondasi.</p>
  </details>
  <details>
  <summary><h3>B. Komponen Variabel MHR: Energi, Perkakas, dan Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung porsi biaya operasional mesin yang timbul hanya ketika mesin berproduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung porsi biaya operasional mesin yang timbul hanya ketika mesin berproduksi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Daya listrik rata-rata saat beban (load factor), tarif listrik kWh, konsumsi cairan pendingin/pelumas, keausan pahat/insert, serta biaya pemeliharaan tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>P_kW = daya terpasang (kW); LF = load factor (0,4–0,8); T_kWh = tarif listrik (Rp/kWh); C_tool = biaya perkakas per jam; C_maint = biaya perawatan per jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_elec = P_kW × LF × T_kWh; MHR_var = C_elec + C_tool + C_coolant + C_maint.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 15 kW, LF 0,6, tarif Rp1.500/kWh → C_elec = Rp13.500/jam. Perkakas Rp25.000/jam, pendingin Rp4.500/jam, perawatan Rp18.000/jam. MHR_var = Rp61.000/jam. Latihan: Hitung MHR_var untuk mesin laser 40 kW dengan LF 0,7 dan perkakas Rp40.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain tarif listrik puncak (WBP/LWBP) utilitas secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Digabung dengan MHR_tetap pada Bab 5.C. Sumber: Groover (2019), Bab 3 &amp; Kalpakjian &amp; Schmid (2023), Bab 40.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 100% daya nameplate motor seolah mesin bekerja pada beban puncak setiap detik.</p>
  </details>
  <details>
  <summary><h3>C. Penggabungan Tarif Jam Mesin Total dan Biaya per Operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun MHR total (tanpa dan dengan operator) untuk membebankan biaya operasi secara langsung ke part.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun MHR total (tanpa dan dengan operator) untuk membebankan biaya operasi secara langsung ke part.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup MHR mesin saja (machine only), MHR terintegrasi dengan operator (all-in MHR), dan cara mengkonversi waktu siklus menjadi biaya operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>MHR_total = MHR_tetap + MHR_var + (C_L / n_mesin); C_op = MHR_total × (T_c / 60).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_c = T_setup/Q + T_load + T_mach + T_unload (menit/unit).</p>
  <h4>Contoh &amp; latihan</h4><p>MHR_tetap Rp111.000 + MHR_var Rp61.000 + C_L Rp45.000 (1 mesin/operator) = Rp217.000/jam. Untuk T_c = 15 menit (0,25 jam), C_op = Rp54.250/unit. Latihan: Hitung C_op jika 1 operator memegang 2 mesin identik.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan ketersediaan mesin normal tanpa breakdown katastropik.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin hitung utama bagi estimasi biaya cepat di Bab 10. Sumber: Groover (2019), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kembali biaya operator ketika sudah memakai tarif all-in MHR.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Shift Kerja dan Utilisasi terhadap MHR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai sensitivitas penurunan tarif jam mesin ketika jam operasi tahunan diperpanjang dari 1 shift ke 2 atau 3 shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai sensitivitas penurunan tarif jam mesin ketika jam operasi tahunan diperpanjang dari 1 shift ke 2 atau 3 shift.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Jam tersedia vs jam produktif (setelah dikurangi perawatan terencana, istirahat, setup), batas kelelahan aset, serta insentif upah shift malam.</p>
  <h4>Definisi &amp; notasi</h4><p>H_eff = Hari_kerja × Jam_shift × N_shift × Efisiensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>MHR_tetap(N_shift) = FC_mesin_tahunan / H_eff(N_shift).</p>
  <h4>Contoh &amp; latihan</h4><p>FC mesin Rp222 jt/thn. Pada 1 shift (2.000 jam), MHR_tetap = Rp111.000/jam. Pada 2 shift (3.800 jam), MHR_tetap turun ke Rp58.421/jam (-47%). Latihan: Hitung tarif pada 3 shift (5.400 jam) dengan tambahan premi shift malam Rp10.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi batas jam lembur tenaga kerja secara hukum.</p>
  <h4>Keterkaitan</h4><p>Digunakan saat meninjau investasi mesin baru di Bab 15. Sumber: Groover (2019), Bab 3 &amp; 4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan 3 shift = 8.760 jam/tahun (lupa libur, perawatan, dan waktu ganti shift).</p>
  </details>
  <details>
  <summary><h3>E. Studi Perbandingan MHR: Bubut Konvensional vs CNC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan efisiensi biaya per unit antara mesin murah berwaktu siklus lambat dan mesin mahal berwaktu siklus cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efisiensi biaya per unit antara mesin murah berwaktu siklus lambat dan mesin mahal berwaktu siklus cepat.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Trade-off CAPEX vs waktu siklus, titik volume impas (cross-over quantity) antara dua pilihan proses mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_cross = (C_su,2 - C_su,1) / (v_1 - v_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_total(Q) = C_su + Q × (MHR × T_c / 60).</p>
  <h4>Contoh &amp; latihan</h4><p>Bubut manual (MHR Rp120.000/jam, setup Rp60.000, T_c 15 mnt → v=Rp30.000/unit) vs CNC (MHR Rp240.000/jam, setup Rp240.000, T_c 4 mnt → v=Rp16.000/unit). Q_cross = (240.000 - 60.000) / (30.000 - 16.000) = 12,9 ≈ 13 unit. Latihan: Tentukan mesin lebih murah untuk order 8 unit dan 50 unit.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kedua mesin memenuhi toleransi geometri dan kekasaran permukaan gambar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 ke strategi pemilihan proses manufaktur di Bab 16. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih mesin CNC hanya karena waktu siklus lebih cepat tanpa mengecek volume batch.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Biaya Perkakas, Cetakan, dan Perlengkapan Bantu (Tooling)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pembebanan biaya cetakan injeksi, dies stamping, jig/fixture, dan pahat potong berdasarkan umur pakai serta ukuran produksi.</p>
  <details>
  <summary><h3>A. Amortisasi Biaya Cetakan (Mold) dan Dies</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung porsi biaya perkakas khusus (dedicated tooling) per unit produk berdasarkan estimasi volume seumur hidup produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung porsi biaya perkakas khusus (dedicated tooling) per unit produk berdasarkan estimasi volume seumur hidup produk.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Perkakas berumur terbatas versus berumur panjang, amortisasi tetap per unit, dan risiko penulisan ulang jika pesanan berhenti di tengah jalan.</p>
  <h4>Definisi &amp; notasi</h4><p>C_tool_init = biaya desain &amp; fabrikasi mold/die (Rp); Q_life = volume produksi yang direncanakan (unit); C_amort = biaya perkakas per unit (Rp/unit).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_amort = C_tool_init / Q_life.</p>
  <h4>Contoh &amp; latihan</h4><p>Cetakan injeksi 2 rongga seharga Rp300.000.000 ditargetkan memproduksi 150.000 unit. C_amort = Rp2.000/unit. Jika pesanan hanya terealisasi 30.000 unit, beban per unit melonjak ke Rp10.000/unit. Latihan: Hitung C_amort untuk dies stamping Rp120 jt dengan umur 200.000 stroke.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanikal detail saluran pendingin mold atau pelat die.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke biaya perawatan dan perbaikan dies di Bab 6.B. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 8 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Membebankan seluruh biaya mold pada harga jual lot pertama sehingga harga tidak kompetitif.</p>
  </details>
  <details>
  <summary><h3>B. Biaya Pemeliharaan, Pengasahan Ulang, dan Umur Pahat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memasukkan biaya pengasahan ulang (regrinding) serta penggantian sisipan pahat (carbide insert) ke dalam biaya per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasukkan biaya pengasahan ulang (regrinding) serta penggantian sisipan pahat (carbide insert) ke dalam biaya per unit.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Kriteria keausan pahat, jumlah mata potong per insert, waktu ganti pahat, dan biaya pengasahan ulang dies stamping.</p>
  <h4>Definisi &amp; notasi</h4><p>C_insert = harga per insert (Rp); k = jumlah mata potong; n_part = jumlah produk per mata potong; C_edge = biaya pahat per unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_edge = (C_insert / k + C_ganti) / n_part; dengan C_ganti = (T_chg / 60) × MHR.</p>
  <h4>Contoh &amp; latihan</h4><p>Insert karbida Rp120.000 memiliki 4 sisi potong (Rp30.000/sisi), menghasilkan 50 komponen/sisi. Waktu ganti 3 menit pada MHR Rp200.000/jam (C_ganti = Rp10.000). C_edge = (30.000 + 10.000) / 50 = Rp800/unit. Latihan: Hitung C_edge jika kecepatan potong dinaikkan sehingga n_part turun jadi 25 unit.</p>
  <h4>Batas Cakupan</h4><p>Persamaan umur pahat Taylor rinci dibahas pada rumpun Proses Pemesinan.</p>
  <h4>Keterkaitan</h4><p>Terkait optimasi kecepatan potong berbiaya minimum di Bab 6.E. Sumber: Kalpakjian &amp; Schmid (2023), Bab 21 &amp; 23.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu berhenti mesin untuk mengganti pahat saat menghitung biaya insert.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Jumlah Rongga (Cavities) Optimal pada Mold</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan keseimbangan antara biaya mold multi-rongga yang lebih mahal terhadap penurunan biaya jam mesin per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan keseimbangan antara biaya mold multi-rongga yang lebih mahal terhadap penurunan biaya jam mesin per unit.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Biaya mold naik non-linier terhadap jumlah rongga, waktu siklus cetak injeksi, serta penentuan titik minimum biaya total per unit.</p>
  <h4>Definisi &amp; notasi</h4><p>n_c = jumlah rongga; C_mold(n_c) = biaya cetakan; C_molding(n_c) = (MHR × T_c) / (3600 × n_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_unit(n_c) = C_mold(n_c) / Q_total + C_molding(n_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Volume 500.000 unit, T_c = 30 detik, MHR Rp360.000/jam (Rp100/detik). Mold 1-rongga Rp150 jt → C_unit = Rp300 + Rp3.000 = Rp3.300. Mold 4-rongga Rp400 jt → C_unit = Rp800 + Rp750 = Rp1.550. Latihan: Bandingkan dengan mold 8-rongga seharga Rp720 jt.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan mesin cetak yang tersedia mampu menampung gaya jepit (clamping force) mold multi-rongga.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan investasi perkakas di Bab 15. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan biaya cetakan 4 rongga tepat 4 kali lebih mahal atau sama dengan 1 rongga.</p>
  </details>
  <details>
  <summary><h3>D. Biaya Jig, Fixture, dan Perlengkapan Ukur (Gauging)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengalokasikan biaya alat bantu pencekaman (workholding) dan gauge pemeriksaan khusus ke biaya batch atau produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengalokasikan biaya alat bantu pencekaman (workholding) dan gauge pemeriksaan khusus ke biaya batch atau produk.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Modular fixture yang dapat dipakai ulang versus fixture khusus sekali pakai, serta frekuensi kalibrasi alat ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>C_fix_unit = C_fixture / Q_produk (khusus) atau biaya sewa/depresiasi tahunan (modular).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_gauge_unit = (C_kalibrasi_thn + Dep_gauge) / Q_tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Fixture pengelasan khusus Rp18.000.000 untuk proyek 6.000 unit menghasilkan beban Rp3.000/unit. Go/no-go gauge Rp4.000.000 dengan kalibrasi Rp800.000/thn pada 6.000 unit menambah Rp800/unit. Latihan: Hitung biaya unit jika pesanan diperpanjang menjadi 12.000 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan toleransi mekanik jig atau GD&amp;T.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan estimasi biaya proyek kustom di Bab 10. Sumber: Groover (2019), Bab 3 &amp; 4.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan fixture umum (yang harus masuk FOH) ke satu pesanan pelanggan pertama.</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan Potong untuk Biaya Pemesinan Minimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan konsep trade-off antara biaya mesin yang turun saat kecepatan naik terhadap biaya pahat yang naik tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep trade-off antara biaya mesin yang turun saat kecepatan naik terhadap biaya pahat yang naik tajam.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Kurva biaya berbentuk U (U-shaped cost curve), kecepatan potong produksi maksimum versus kecepatan biaya minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>v_min_cost = kecepatan potong biaya minimum; v_max_prod = kecepatan potong laju produksi maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_mach_unit = C_o·T_h + C_o·T_m + (T_m/T)·(C_o·T_chg + C_t). Syarat minimum terjadi di bawah v_max_prod.</p>
  <h4>Contoh &amp; latihan</h4><p>Asumsikan tarif mesin C_o = Rp200.000/jam (Rp3.333/mnt) dan biaya penggantian plus insert C_t = Rp45.000/sisi. Saat kecepatan dinaikkan dari 120 ke 180 m/mnt, waktu potong turun dari 4,0 ke 2,67 mnt sehingga biaya mesin hemat (4,0 − 2,67) × Rp3.333 = Rp4.433/unit, tetapi umur pahat anjlok dari 60 ke 12 mnt sehingga biaya pahat naik (2,67/12 − 4,0/60) × Rp45.000 = Rp7.011/unit. Total biaya bersih justru naik Rp2.578/unit. Latihan: Bandingkan pada kecepatan 150 m/mnt.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan parameter operasi stasioner tanpa mempertimbangkan keterbatasan getaran (chatter).</p>
  <h4>Keterkaitan</h4><p>Melengkapi optimasi MHR Bab 5 dan estimasi pemesinan Bab 10. Sumber: Kalpakjian &amp; Schmid (2023), Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan mesin selalu pada kecepatan potong katalog maksimum demi mengejar output.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Evaluasi Biaya Perkakas untuk Penawaran Harga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan format pemisahan biaya perkakas (NRE - Non-Recurring Engineering) dan biaya satuan berulang dalam surat penawaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan format pemisahan biaya perkakas (NRE - Non-Recurring Engineering) dan biaya satuan berulang dalam surat penawaran.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Skema pembayaran NRE di muka oleh pelanggan versus amortisasi dalam harga jual per unit (piece-price amortization).</p>
  <h4>Definisi &amp; notasi</h4><p>NRE = biaya sekali bayar (mold, die, fixture, program CNC); Piece_Price = DM + DL + FOH + Margin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Harga_dengan_amortisasi = Piece_Price + (NRE / Q_komitmen) × (1 + Biaya_dana).</p>
  <h4>Contoh &amp; latihan</h4><p>NRE mold Rp200 jt, piece price Rp15.000/unit. Jika pelanggan bayar NRE terpisah, harga unit Rp15.000. Jika diamortisasi pada komitmen 100.000 unit, harga unit menjadi Rp17.000 (ditambah klausul pelunasan sisa jika Q &lt; 100.000). Latihan: Buat dua opsi penawaran untuk NRE Rp90 jt dan Q=30.000 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan klausul kontrak hukum kepemilikan mold.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 6 ke penyusunan quotation Bab 10 dan harga jual Bab 14. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 1 &amp; 8.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan hak kepemilikan cetakan kepada pelanggan sebelum biaya amortisasi lunas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Absorption Costing (Full Costing)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip perhitungan biaya penuh yang memasukkan seluruh FOH tetap ke dalam nilai persediaan serta dampaknya terhadap laba ketika volume produksi berubah dari penjualan.</p>
  <details>
  <summary><h3>A. Konsep Pembebanan Penuh pada Biaya Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung biaya per unit menggunakan metode absorption costing sesuai praktik pelaporan inventori standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung biaya per unit menggunakan metode absorption costing sesuai praktik pelaporan inventori standar.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Penyertaan FOH tetap dalam nilai barang jadi, pembebanan biaya produk ke neraca (persediaan) hingga barang terjual.</p>
  <h4>Definisi &amp; notasi</h4><p>C_abs = DM + DL + FOH_var + FOH_tetap_per_unit; FOH_tetap_per_unit = FOH_tetap_total / Q_normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_abs = v_mfg + (FOH_tetap / Q_prod).</p>
  <h4>Contoh &amp; latihan</h4><p>DM Rp50.000, DL Rp20.000, FOH_var Rp15.000, FOH_tetap Rp600 jt/bln. Pada Q_prod = 10.000 unit, FOH_tetap/unit = Rp60.000 sehingga C_abs = Rp145.000/unit. Latihan: Hitung C_abs jika Q_prod turun menjadi 8.000 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelaporan audit keuangan eksternal (PSAK/IFRS rinci).</p>
  <h4>Keterkaitan</h4><p>Pembanding utama terhadap Variable Costing pada Bab 8. Sumber: Datar &amp; Rajan (2021), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira C_abs tetap konstan saat volume produksi berubah drastis.</p>
  </details>
  <details>
  <summary><h3>B. Laporan Laba Rugi Format Fungsional (Absorption)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun ringkasan laba rugi pabrik dengan format fungsional (Penjualan - COGS = Laba Kotor - SG&amp;A = Laba Operasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ringkasan laba rugi pabrik dengan format fungsional (Penjualan - COGS = Laba Kotor - SG&amp;A = Laba Operasi).</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Pemisahan biaya produksi dan non-produksi, perhitungan COGS berbasis absorption, dan penyesuaian varians volume produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Laba_Kotor = Penjualan - COGS_abs; Laba_Operasi = Laba_Kotor - SG&amp;A.</p>
  <h4>Rumus &amp; prosedur</h4><p>COGS_abs = (FG_awal + Q_prod - FG_akhir) × C_abs.</p>
  <h4>Contoh &amp; latihan</h4><p>Harga jual Rp200.000/unit, terjual 9.000 unit, Q_prod 10.000 unit (FG_awal 0, FG_akhir 1.000 unit), C_abs Rp145.000, SG&amp;A Rp250 jt. Penjualan Rp1,8 M; COGS Rp1,305 M; Laba Kotor Rp495 jt; Laba Operasi Rp245 jt. Latihan: Hitung laba jika FG_akhir = 2.000 unit (Q_prod = 11.000 unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pajak penghasilan badan dan beban bunga bank.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan laba format kontribusi di Bab 8.B. Sumber: Datar &amp; Rajan (2021), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan biaya SG&amp;A variabel ke dalam nilai persediaan akhir.</p>
  </details>
  <details>
  <summary><h3>C. Efek Penimbunan Persediaan terhadap Laba Semu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa produksi melebihi penjualan dalam absorption costing dapat meningkatkan laba operasi tanpa menambah arus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa produksi melebihi penjualan dalam absorption costing dapat meningkatkan laba operasi tanpa menambah arus kas.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Kapitalisasi FOH tetap ke dalam persediaan akhir (deferred fixed overhead), insentif salah bagi manajer pabrik untuk memproduksi berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>FOH_tertunda = (Q_prod - Q_jual) × (FOH_tetap / Q_prod).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔLaba_semu = (FG_akhir - FG_awal) × FOH_tetap_per_unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Produksi 12.000 unit tetapi hanya terjual 9.000 unit (+3.000 unit ke gudang). Dengan FOH tetap Rp50.000/unit, sebesar Rp150 jt biaya tetap bulan ini tertahan di gudang sebagai aset sehingga laba terlihat lebih tinggi Rp150 jt. Latihan: Hitung efeknya saat stok gudang diturunkan 2.000 unit pada bulan berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi manajerial; tidak membahas pencegahan fraud audit.</p>
  <h4>Keterkaitan</h4><p>Argumen utama perlunya laporan Variable Costing internal di Bab 8. Sumber: Datar &amp; Rajan (2021), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memuji manajer pabrik atas kenaikan laba saat gudang penuh barang tak terjual.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan dan Keterbatasan Absorption Costing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi kapan absorption costing tepat digunakan dan kapan berpotensi menyesatkan keputusan jangka pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kapan absorption costing tepat digunakan dan kapan berpotensi menyesatkan keputusan jangka pendek.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Kesesuaian untuk pelaporan keuangan, penetapan harga jangka panjang (memulihkan seluruh biaya tetap), serta kelemahan pada pesanan khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio cakupan penuh = Harga_jual / C_abs (target &gt; 1,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Markup_penuh = ((Harga_jual - C_abs) / C_abs) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>C_abs Rp145.000 dengan harga jual Rp200.000 memberikan markup 37,9%. Namun jika ada pesanan ekspor khusus menawar Rp120.000, absorption costing menolak karena di bawah Rp145.000, padahal biaya variabel hanya Rp85.000. Latihan: Sebutkan 2 situasi ketika absorption costing wajib dipakai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi harga penetrasi pasar jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Membuka bahasan perbandingan terhadap Variable Costing di Bab 8.C. Sumber: Datar &amp; Rajan (2021), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan biaya penuh sebagai batas mutlak penolakan pesanan saat kapasitas mesin menganggur.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan Tingkat Denominator Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan dampak pemilihan denominator (teoretis, praktis, normal, dan anggaran) terhadap tarif FOH tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dampak pemilihan denominator (teoretis, praktis, normal, dan anggaran) terhadap tarif FOH tetap.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Denominator kapasitas praktis sebagai rekomendasi untuk menjaga stabilitas biaya per unit dari tahun ke tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Rate_tetap = FOH_tetap_thn / Denominator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Varians_volume = (Denominator - Q_aktual) × Rate_tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>FOH tetap Rp1,2 M/thn. Kapasitas praktis = 20.000 unit (Rp60.000/unit); anggaran penjualan = 15.000 unit (Rp80.000/unit). Selisih Rp20.000/unit muncul karena menanggung kapasitas kosong sebesar 5.000 unit. Latihan: Hitung varians volume jika Q_aktual = 16.000 unit pada denominator praktis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peramalan permintaan pasar multi-tahun.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan biaya kapasitas menganggur pada Bab 4.F. Sumber: Datar &amp; Rajan (2021), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengubah denominator setiap kuartal mengikuti turunnya penjualan sehingga memicu kenaikan harga jual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Variable Costing (Direct Costing) dan Rekonsiliasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemisahan biaya variabel dari biaya tetap untuk menghasilkan margin kontribusi serta rekonsiliasi sistematis terhadap absorption costing.</p>
  <details>
  <summary><h3>A. Prinsip Variable Costing dan Margin Kontribusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung biaya produksi variabel per unit dan margin kontribusi untuk evaluasi profitabilitas produk jangka pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung biaya produksi variabel per unit dan margin kontribusi untuk evaluasi profitabilitas produk jangka pendek.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Hanya biaya variabel produksi (DM, DL variabel, FOH variabel) yang masuk inventori; seluruh FOH tetap diperlakukan sebagai biaya periode.</p>
  <h4>Definisi &amp; notasi</h4><p>v_mfg = DM + DL_var + FOH_var; CM_unit = P - v_mfg - v_sga; CMR = CM_unit / P.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin_Kontribusi_Total = Penjualan - Total_Biaya_Variabel; Laba_Operasi = CM_Total - FC_Total.</p>
  <h4>Contoh &amp; latihan</h4><p>Harga jual Rp200.000, v_mfg Rp85.000, komisi penjualan variabel Rp10.000. CM_unit = Rp105.000/unit; CMR = 52,5%. Pada 9.000 unit dan total FC (FOH tetap Rp600 jt + SG&amp;A tetap Rp160 jt = Rp760 jt), Laba Operasi = 9.000×105.000 - 760 jt = Rp185 jt. Latihan: Hitung CMR bila v_mfg turun Rp5.000.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk analisis internal manajemen, bukan laporan pajak eksternal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi analisis titik impas (BEP) di Bab 13. Sumber: Datar &amp; Rajan (2021), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan komisi penjualan variabel saat menghitung margin kontribusi akhir.</p>
  </details>
  <details>
  <summary><h3>B. Laporan Laba Rugi Format Kontribusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun laporan laba rugi format kontribusi untuk memperlihatkan sensitivitas laba terhadap perubahan volume jual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun laporan laba rugi format kontribusi untuk memperlihatkan sensitivitas laba terhadap perubahan volume jual.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Struktur baris Penjualan, Biaya Variabel Produksi, Margin Manufaktur, Biaya Variabel Non-Produksi, Margin Kontribusi, Biaya Tetap, Laba Operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>CM_mfg = Penjualan - (Q_jual × v_mfg); Laba_vc = CM_mfg - Biaya_var_sga - FC_total.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔLaba_vc = ΔQ_jual × CM_unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan data Bab 8.A, jika penjualan naik 1.000 unit (dari 9.000 ke 10.000 unit) tanpa mengubah FC, laba operasi langsung bertambah 1.000 × Rp105.000 = Rp105 jt menjadi Rp290 jt. Latihan: Hitung laba operasi pada Q_jual = 8.000 unit.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tidak ada kenaikan biaya tetap bertahap (step-fixed cost).</p>
  <h4>Keterkaitan</h4><p>Memudahkan perbandingan langsung dengan format fungsional Bab 7.B. Sumber: Datar &amp; Rajan (2021), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan biaya tetap pabrik dan biaya tetap kantor ke dalam harga pokok per unit.</p>
  </details>
  <details>
  <summary><h3>C. Rekonsiliasi Laba Absorption vs Variable Costing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara matematis selisih angka laba antara kedua metode berdasarkan perubahan tingkat persediaan barang jadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara matematis selisih angka laba antara kedua metode berdasarkan perubahan tingkat persediaan barang jadi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Kondisi Q_prod = Q_jual (laba sama), Q_prod &gt; Q_jual (laba absorption lebih besar), Q_prod &lt; Q_jual (laba variable lebih besar).</p>
  <h4>Definisi &amp; notasi</h4><p>Laba_abs - Laba_vc = (FG_akhir - FG_awal) × Rate_FOH_tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih = ΔUnit_Persediaan × (FOH_tetap / Q_prod).</p>
  <h4>Contoh &amp; latihan</h4><p>Q_prod 10.000 unit, Q_jual 9.000 unit (ΔFG = +1.000 unit). FOH tetap Rp600 jt → Rp60.000/unit. Laba_abs (Rp245 jt) - Laba_vc (Rp185 jt) = Rp60 jt = 1.000 × Rp60.000 (cocok tepat). Latihan: Buktikan rekonsiliasi jika Q_prod 8.000 unit dan Q_jual 9.000 unit.</p>
  <h4>Batas Cakupan</h4><p>Berlaku dengan asumsi tidak ada perubahan biaya per unit dari persediaan periode sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan konseptual antara Bab 7 dan Bab 8. Sumber: Datar &amp; Rajan (2021), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira selisih laba antara absorption dan variable costing merupakan kesalahan perhitungan akuntansi.</p>
  </details>
  <details>
  <summary><h3>D. Keputusan Pesanan Khusus (Special Order) Berbasis CM</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi apakah pesanan tambahan di bawah harga normal layak diterima saat pabrik memiliki kapasitas menganggur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah pesanan tambahan di bawah harga normal layak diterima saat pabrik memiliki kapasitas menganggur.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Biaya relevan (inkremental), batas harga minimum jangka pendek, serta risiko kanibalisasi harga pelanggan reguler.</p>
  <h4>Definisi &amp; notasi</h4><p>P_min_order = v_mfg + v_tambahan_order.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔLaba = Q_order × (P_order - v_mfg) - Biaya_setup_khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik memiliki 2.000 jam kosong. Pelanggan ekspor menawar 500 unit @Rp115.000 (normal Rp200.000). v_mfg = Rp85.000, setup khusus Rp5 jt. ΔLaba = 500×(115.000-85.000) - 5 jt = +Rp10 jt (layak selama pasar tidak bocor). Latihan: Hitung harga impas pesanan khusus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh dilakukan jika menggeser pesanan reguler yang bermargin penuh.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke keputusan Make vs Buy di Bab 15. Sumber: Datar &amp; Rajan (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerima pesanan khusus jangka panjang di bawah biaya penuh hingga seluruh kapasitas terisi rugi.</p>
  </details>
  <details>
  <summary><h3>E. Prioritas Bauran Produk saat Ada Kapasitas Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih produk yang harus diprioritaskan ketika pabrik dibatasi oleh satu sumber daya leher botol (bottleneck machine).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih produk yang harus diprioritaskan ketika pabrik dibatasi oleh satu sumber daya leher botol (bottleneck machine).</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Margin kontribusi per jam mesin terbatas (CM per bottleneck hour) dibanding CM per unit.</p>
  <h4>Definisi &amp; notasi</h4><p>CM_jam = CM_unit / Jam_mesin_bottleneck.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan prioritas produksi dari CM_jam tertinggi hingga jam bottleneck habis.</p>
  <h4>Contoh &amp; latihan</h4><p>Produk X (CM Rp100.000/unit, perlu 2 jam CNC → Rp50.000/jam) vs Produk Y (CM Rp75.000/unit, perlu 1 jam CNC → Rp75.000/jam). Produk Y wajib diprioritaskan karena menghasilkan laba 50% lebih tinggi per jam mesin. Latihan: Tentukan bauran untuk 100 jam CNC jika maks pasar Y=60 unit.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk kendala tunggal; kendala jamak memerlukan pemrograman linier.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan biaya variabel dengan teori kendala operasional. Sumber: Datar &amp; Rajan (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih memproduksi barang ber-CM/unit terbesar tanpa memeriksa konsumsi waktu mesin.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Pemilihan Metode untuk Manajemen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun panduan praktis penggunaan absorption vs variable costing secara berdampingan dalam operasional pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun panduan praktis penggunaan absorption vs variable costing secara berdampingan dalam operasional pabrik.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Pemakaian ganda (dual-purpose): variable costing untuk pengambilan keputusan dan penetapan lantai harga taktis; absorption untuk laporan keuangan dan harga jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Lantai_Taktis = v_mfg; Target_Strategis = C_abs + Target_Laba.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang negosiasi sehat berada di antara Lantai_Taktis dan Harga_Target.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan v_mfg Rp85.000, C_abs Rp145.000, dan markup 25% atas biaya penuh (Rp181.250, setara margin 20% dari harga jual), sales memiliki panduan tegas: harga normal ≥Rp181.250, batas bawah proyek jangka panjang Rp145.000, dan batas darurat pesanan khusus &gt;Rp85.000. Latihan: Buat matriks kebijakan harga untuk satu produk utama.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai kerangka pengambilan keputusan biaya internal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 ke Bab 14 (strategi penetapan harga jual). Sumber: Datar &amp; Rajan (2021), Bab 9 &amp; 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih hanya satu metode dan membuang manfaat analitis metode lainnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Biaya Kualitas Operasional: Scrap, Rework, dan Yield</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada dampak langsung kegagalan proses berupa unit cacat (scrap), pengerjaan ulang (rework), dan penurunan yield terhadap biaya produksi per unit baik (good unit).</p>
  <details>
  <summary><h3>A. Pengaruh Tingkat Scrap terhadap Biaya per Unit Baik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung kenaikan efektif biaya produksi per unit yang lolos inspeksi akibat adanya sebagian output yang dibuang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kenaikan efektif biaya produksi per unit yang lolos inspeksi akibat adanya sebagian output yang dibuang.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Scrap normal (inheren dalam batas kapabilitas proses) versus scrap abnormal, serta pengurangan yield lini produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>s = laju scrap (desimal); Y = 1 - s (yield); C_good = biaya efektif per unit baik (Rp/unit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_input = Q_baik / (1 - s); C_good = (C_unit - s × P_scrap) / (1 - s).</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya pembuatan poros Rp100.000/unit dengan laju scrap 5% (0,05) dan nilai jual skrap Rp10.000/unit. C_good = (100.000 - 500) / 0,95 = Rp104.737/unit (+4,74%). Latihan: Hitung C_good bila laju scrap melonjak menjadi 12%.</p>
  <h4>Batas Cakupan</h4><p>Kerangka manajemen Cost of Quality (PAF: Prevention, Appraisal, Failure) penuh dibahas di Buku 57.</p>
  <h4>Keterkaitan</h4><p>Prasyarat perhitungan biaya operasi berantai (rolled yield) di Bab 9.C. Sumber: Groover (2019), Bab 3 &amp; 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap scrap 5% hanya menambah biaya 5% tepat tanpa pembagi (1 - s) dan tanpa kredit skrap.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Biaya Pengerjaan Ulang (Rework Cost)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur tambahan biaya tenaga kerja, mesin, dan bahan saat produk cacat diperbaiki agar memenuhi spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur tambahan biaya tenaga kerja, mesin, dan bahan saat produk cacat diperbaiki agar memenuhi spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Rework in-line versus off-line, kapasitas mesin yang tergerus oleh siklus rework, dan batas ekonomis antara rework vs scrap.</p>
  <h4>Definisi &amp; notasi</h4><p>r_w = laju rework (desimal); C_rw = biaya perbaikan per unit cacat; ΔC_rw_unit = r_w × C_rw.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keputusan Rework layak jika C_rw &lt; (C_baru - P_scrap).</p>
  <h4>Contoh &amp; latihan</h4><p>Casing aluminium berbiaya Rp150.000 (nilai skrap Rp20.000). Jika cacat ulir dapat diperbaiki dengan heli-coil seharga Rp35.000, maka rework menghemat Rp95.000 dibanding membuang dan membuat baru. Latihan: Tentukan batas maksimum biaya rework agar tetap ekonomis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur teknis perbaikan las atau pemesinan ulang.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama scrap untuk menghitung biaya cacat gabungan di Bab 9.D. Sumber: Datar &amp; Rajan (2021), Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melakukan rework tanpa mencatat jam mesin terpakai yang sebenarnya dapat memproduksi unit baru.</p>
  </details>
  <details>
  <summary><h3>C. First Pass Yield (FPY) dan Rolled Throughput Yield (RTY)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung biaya akumulatif pada lini produksi multi-stasiun ketika setiap stasiun memiliki potensi cacat tersendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung biaya akumulatif pada lini produksi multi-stasiun ketika setiap stasiun memiliki potensi cacat tersendiri.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Efek majemuk (compounding) cacat berantai pada lini 3–5 stasiun kerja, penempatan gerbang inspeksi lebih awal.</p>
  <h4>Definisi &amp; notasi</h4><p>FPY_i = unit lolos pertama / unit masuk di stasiun i; RTY = Π(FPY_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_awal = Q_akhir / RTY.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini 4 stasiun masing-masing memiliki FPY 96%. RTY = 0,96^4 = 84,9%. Untuk menghasilkan 1.000 unit baik, pabrik harus melepas 1.000 / 0,849 = 1.178 unit bahan baku di stasiun pertama. Latihan: Hitung penghematan unit input bila setiap FPY naik menjadi 99%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bagan kendali SPC (milik Buku tentang Pengendalian Kualitas).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pentingnya inspeksi dini untuk memutus biaya konversi sia-sia (Bab 9.E). Sumber: Groover (2019), Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase cacat secara sederhana atau hanya memantau yield stasiun terakhir.</p>
  </details>
  <details>
  <summary><h3>D. Kerugian Nilai Tambah pada Cacat Tahap Akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan secara numerik bahwa cacat yang terdeteksi di tahap akhir jauh lebih mahal daripada di tahap awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara numerik bahwa cacat yang terdeteksi di tahap akhir jauh lebih mahal daripada di tahap awal.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Akumulasi biaya konversi yang terbuang (sunk conversion cost), biaya uji akhir, dan biaya pembongkaran (teardown).</p>
  <h4>Definisi &amp; notasi</h4><p>C_loss(k) = DM + Σ(C_op,1..k) - P_scrap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan_deteksi_dini = C_loss(akhir) - C_loss(awal).</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen memiliki DM Rp80.000. Operasi 1 (Rp15.000), Operasi 2 (Rp40.000), Operasi 3 (Rp35.000), Perakitan (Rp30.000). Jika gagal di Operasi 1, rugi bersih Rp95.000 - Rp10.000 = Rp85.000. Jika gagal di Perakitan, rugi melonjak ke Rp190.000. Latihan: Hitung rasio kerugian akhir vs awal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada nilai moneter; metode poka-yoke teknis dibahas pada buku lean.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 ke penentuan allowance risiko penawaran di Bab 10. Sumber: Groover (2019), Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Hanya melakukan inspeksi di akhir jalur karena dianggap lebih hemat biaya tenaga inspektur.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitas Efektif yang Hilang Akibat Scrap dan Rework</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur dampak cacat terhadap berkurangnya kapasitas jual pabrik ketika pasar sedang penuh permintaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur dampak cacat terhadap berkurangnya kapasitas jual pabrik ketika pasar sedang penuh permintaan.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Biaya peluang (opportunity cost) hilangnya margin kontribusi dari unit baik yang gagal diproduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>H_hilang = Q_cacat × (T_c / 60); CM_hilang = H_hilang × CM_per_jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya_Total_Cacat = Biaya_langsung_scrap_rework + CM_hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Cacat 4% pada lini penuh menghabiskan 80 jam mesin/bulan. Jika CM per jam mesin Rp300.000, maka kerugian kapasitas mencapai Rp24.000.000/bulan di luar biaya bahan yang terbuang. Latihan: Hitung dampak jika jam cacat dipangkas setengah.</p>
  <h4>Batas Cakupan</h4><p>Biaya peluang hanya dihitung jika pabrik benar-benar beroperasi pada kapasitas penuh.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan konsep bottleneck di Bab 8.E. Sumber: Datar &amp; Rajan (2021), Bab 11 &amp; 18.</p>
  <h4>Kesalahan umum</h4><p>Menilai kerugian scrap hanya dari harga bahan baku mentah saat lini penuh pesanan.</p>
  </details>
  <details>
  <summary><h3>F. Akuntansi Sederhana Scrap Normal vs Abnormal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan perlakuan biaya scrap rutin yang masuk standar produk dari lonjakan cacat akibat gangguan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perlakuan biaya scrap rutin yang masuk standar produk dari lonjakan cacat akibat gangguan mesin.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Alokasi scrap normal ke HPP/harga penawaran versus pencatatan scrap abnormal sebagai kerugian periode terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>s_abn = s_aktual - s_normal (jika s_aktual &gt; s_normal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerugian_Abnormal = Q_prod × s_abn × C_unit_saat_terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Scrap normal stamping adalah 2%. Bulan ini akibat keausan die, scrap naik ke 6% pada produksi 10.000 unit (@Rp50.000). Scrap abnormal = 400 unit × Rp50.000 = Rp20.000.000 yang tidak boleh dibebankan ke harga pelanggan. Latihan: Tentukan berapa scrap normal yang boleh masuk quotation.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur klaim asuransi atau garansi hukum produk.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9 sebagai input ke penyisihan risiko Bab 10. Sumber: Datar &amp; Rajan (2021), Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan inefisiensi kerusakan die ke dalam standar harga jual sehingga produk tidak laku.</p>
  </details>
  <details>
  <summary><h3>G. Studi Kasus Mini: Menghitung Dampak Perbaikan Yield</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mensimulasikan nilai ekonomis dari proyek perbaikan kualitas yang menurunkan scrap dari 6% menjadi 2%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mensimulasikan nilai ekonomis dari proyek perbaikan kualitas yang menurunkan scrap dari 6% menjadi 2%.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Penghematan bahan, penghematan kapasitas konversi, serta perhitungan waktu pengembalian biaya perbaikan fixture.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔC_tahunan = Q_tahunan × (C_good_awal - C_good_baru).</p>
  <h4>Rumus &amp; prosedur</h4><p>Payback = Biaya_Investasi_Perbaikan / Penghematan_Bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Volume 5.000 unit/bln, C_unit Rp100.000, P_scrap Rp10.000. Turun dari 6% (C_good Rp105.745) ke 2% (C_good Rp101.837) menghemat Rp3.908/unit = Rp19,54 jt/bln. Biaya modifikasi jig Rp78 jt balik modal dalam 4,0 bulan. Latihan: Hitung payback bila volume turun ke 3.000 unit/bln.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan nilai waktu uang (diskonto NPV).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 ke keputusan investasi perbaikan di Bab 15. Sumber: Groover (2019), Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menolak proyek perbaikan jig Rp78 jt karena dianggap tidak menambah output nominal mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Estimasi Biaya Cepat untuk Penawaran (Quotation)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik estimasi biaya dari tahap kasar hingga rinci guna merespons permintaan penawaran (RFQ) secara cepat dan akurat.</p>
  <details>
  <summary><h3>A. Spektrum Metode Estimasi Biaya Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih metode estimasi biaya sesuai ketersediaan informasi gambar teknik dan tenggat waktu RFQ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode estimasi biaya sesuai ketersediaan informasi gambar teknik dan tenggat waktu RFQ.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Estimasi analogi/pendapat ahli (±25–40%), parametrik/regresi (±15–25%), serta bottom-up detail (±5–10%).</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi relatif (%) dan waktu persiapan estimasi (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode yang menyeimbangkan risiko kesalahan harga vs biaya tenaga kerja estimator.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk konsep awal tanpa gambar 3D, gunakan parametrik berbasis berat dan kompleksitas (15 menit). Untuk tender kontrak tahunan bernilai miliaran, wajib hitung bottom-up berbasis rute operasi dan MHR (8–16 jam). Latihan: Tentukan metode yang tepat untuk 4 skenario RFQ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengembangan perangkat lunak estimasi biaya otomatis.</p>
  <h4>Keterkaitan</h4><p>Rincian bottom-up dibahas pada Bab 10.C. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 1 &amp; 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan estimasi tebak-tebakan cepat untuk menawar kontrak pasokan multi-tahun.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Parametrik Berbasis Berat dan Kompleksitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun model perkiraan harga cepat menggunakan hubungan historis antara berat, material, dan waktu proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun model perkiraan harga cepat menggunakan hubungan historis antara berat, material, dan waktu proses.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Faktor biaya per kg (Rp/kg) untuk proses pengecoran, stamping, dan fabrikasi las; koreksi faktor kompleksitas geometri.</p>
  <h4>Definisi &amp; notasi</h4><p>C_est = W_part × C_kg_ref × K_kompleksitas × K_volume.</p>
  <h4>Rumus &amp; prosedur</h4><p>K_kompleksitas umumnya 1,0 (sederhana), 1,3 (sedang), hingga 1,8 (toleransi ketat/banyak fitur).</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen coran besi kelabu seberat 12 kg dengan tarif referensi Rp35.000/kg, kompleksitas sedang (1,3), volume normal (1,0). C_est = 12 × 35.000 × 1,3 = Rp546.000/unit. Latihan: Estimasi biaya bracket las 8 kg (Rp42.000/kg, K=1,15).</p>
  <h4>Batas Cakupan</h4><p>Hanya sah sebagai estimasi saringan awal (budgetary quote), bukan kontrak harga mengikat.</p>
  <h4>Keterkaitan</h4><p>Validasi lanjutan dilakukan dengan bottom-up di Bab 10.C. Sumber: Kalpakjian &amp; Schmid (2023), Bab 40.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan tarif Rp/kg komponen sederhana ke komponen tipis bertoleransi presisi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Lembar Estimasi Bottom-Up (Cost Sheet)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun lembar hitung RFQ terstruktur dari bahan baku, tiap operasi routing, perkakas, pengemasan, hingga margin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun lembar hitung RFQ terstruktur dari bahan baku, tiap operasi routing, perkakas, pengemasan, hingga margin.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Urutan baris: DM bersih + komponen beli + subkontrak + setup/lot + waktu operasi × MHR + scrap allowance + kemasan + SG&amp;A + margin.</p>
  <h4>Definisi &amp; notasi</h4><p>Total_COGM = DM_net + Σ(C_op_i) + C_su/Q + C_scrap_allow.</p>
  <h4>Rumus &amp; prosedur</h4><p>Harga_Penawaran = Total_COGM × (1 + %SG&amp;A) / (1 - %Margin_Target).</p>
  <h4>Contoh &amp; latihan</h4><p>DM Rp80.000, operasi bubut/frais Rp65.000, setup/lot Rp15.000, scrap 3% (Rp4.800), total COGM Rp164.800. SG&amp;A 10% (Rp16.480) → Biaya penuh Rp181.280. Target margin 20% → Harga = 181.280 / 0,80 = Rp226.600/unit. Latihan: Hitung ulang untuk ukuran lot 5× lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada manufaktur komponen diskrit (batch/job shop).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh Bab 2–6 dan 9 ke dalam satu dokumen penawaran. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampur markup di atas biaya dengan margin dari harga jual (memberi margin lebih kecil dari target).</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Cepat Berbasis Peta Proses dan Tabel Waktu Standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mempercepat penghitungan waktu siklus operasi tanpa harus menjalankan simulasi CAM penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempercepat penghitungan waktu siklus operasi tanpa harus menjalankan simulasi CAM penuh.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Estimasi waktu pemesinan dari volume buangan geram (MRR), waktu potong laser dari panjang keliling kontur, dan waktu las dari panjang kampuh.</p>
  <h4>Definisi &amp; notasi</h4><p>MRR = Material Removal Rate (cm³/menit); t_cut = V_removed / MRR.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_total = panjang kontur potong (mm); t_laser = L_total / V_potong + n_pierce × t_pierce.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat baja 6 mm memiliki total panjang potong 2.400 mm dan 8 lubang piercing. Kecepatan laser 1.800 mm/mnt, waktu pierce 1,5 detik (0,025 mnt). t_laser = 1,33 + 0,20 = 1,53 mnt. Dengan MHR Rp300.000/jam (Rp5.000/mnt), biaya potong = Rp7.650. Latihan: Hitung waktu potong blok dengan volume buangan 120 cm³ pada MRR 40 cm³/mnt.</p>
  <h4>Batas Cakupan</h4><p>Waktu gerak cepat (rapid traverse) ditambahkan sebagai faktor kelonggaran ~15–20%.</p>
  <h4>Keterkaitan</h4><p>Memberikan input akurat bagi lembar bottom-up Bab 10.C. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan waktu piercing atau loading/unloading saat menghitung estimasi laser cutting.</p>
  </details>
  <details>
  <summary><h3>E. Cadangan Risiko (Contingency) dan Validitas Penawaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengelola ketidakpastian harga bahan baku, nilai tukar, dan risiko proses baru dalam dokumen penawaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelola ketidakpastian harga bahan baku, nilai tukar, dan risiko proses baru dalam dokumen penawaran.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Persentase cadangan risiko berbasis tingkat kematangan desain, masa berlaku harga (price validity 14–30 hari), dan klausul eskalasi bahan.</p>
  <h4>Definisi &amp; notasi</h4><p>C_risk = COGM × k_risk (biasanya 3–10% untuk desain baru/toleransi ketat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Harga_Quoted = (COGM + C_risk + SG&amp;A) / (1 - Margin_target).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pesanan baja tahan karat impor bermasa kirim 4 bulan dengan COGM Rp200.000/unit, tambahkan contingency C_risk = 5% (Rp10.000/unit) dan SG&amp;A Rp20.000/unit pada target margin 20%: Harga_Quoted = (200.000 + 10.000 + 20.000) / (1 − 0,20) = Rp287.500/unit, disertai masa berlaku penawaran 14 hari dan klausul eskalasi bila kurs naik &gt;3%. Latihan: Tentukan struktur validity dan contingency untuk prototipe titanium.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lindung nilai valas perbankan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mempersiapkan pembahasan strategi harga jual di Bab 14. Sumber: Kalpakjian &amp; Schmid (2023), Bab 40.</p>
  <h4>Kesalahan umum</h4><p>Mengirim penawaran harga tanpa masa berlaku sehingga terikat harga lama saat bahan melonjak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Job Order Costing vs Process Costing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua arsitektur akumulasi biaya produksi utama berdasarkan jenis operasi pabrik: pesanan unik (job shop) versus aliran berkelanjutan (proses/massa).</p>
  <details>
  <summary><h3>A. Arsitektur Job Order Costing untuk Pesanan Kustom</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan cara melacak DM, DL, dan FOH ke setiap lembar perintah kerja (job cost sheet) pada industri job shop dan batch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara melacak DM, DL, dan FOH ke setiap lembar perintah kerja (job cost sheet) pada industri job shop dan batch.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Nomor pekerjaan (job order number), kartu jam kerja (time ticket), permintaan bahan (materials requisition), dan penutupan biaya saat pesanan selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>C_job = DM_job + DL_job + (POHR × Aktivitas_job); C_unit = C_job / Q_job.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total_WIP_job = Σ biaya seluruh job yang belum selesai di akhir periode.</p>
  <h4>Contoh &amp; latihan</h4><p>Job #402 (25 unit poros kustom): DM Rp18 jt, DL Rp6 jt, jam mesin 50 jam @POHR Rp120.000/jam (FOH Rp6 jt). C_job = Rp30 jt → Rp1.200.000/unit. Latihan: Hitung biaya unit jika Job #403 (10 unit) memiliki DM Rp9 jt, DL Rp3 jt, 30 jam mesin.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada struktur data biaya teknik, bukan implementasi modul ERP.</p>
  <h4>Keterkaitan</h4><p>Pembanding langsung bagi Process Costing di Bab 11.B. Sumber: Datar &amp; Rajan (2021), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mencampur biaya beberapa pesanan kecil menjadi satu angka rata-rata.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Process Costing dan Unit Ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung biaya per unit pada produksi massal kontinu dengan memperhitungkan tingkat penyelesaian barang dalam proses (WIP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung biaya per unit pada produksi massal kontinu dengan memperhitungkan tingkat penyelesaian barang dalam proses (WIP).</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Konsep Equivalent Units of Production (EUP) terpisah untuk bahan baku dan biaya konversi (DL + FOH).</p>
  <h4>Definisi &amp; notasi</h4><p>EUP = Unit_selesai + (WIP_akhir × %Penyelesaian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya_per_EUP = Total_Biaya_Pool / EUP_total.</p>
  <h4>Contoh &amp; latihan</h4><p>9.000 unit selesai, WIP akhir 2.000 unit (100% bahan, 50% konversi). EUP_bahan = 11.000 unit; EUP_konversi = 10.000 unit. Dengan biaya bahan Rp220 jt dan konversi Rp150 jt, biaya/EUP = Rp20.000 + Rp15.000 = Rp35.000/unit. Latihan: Hitung nilai WIP akhir tersebut.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan metode rata-rata tertimbang (weighted-average) yang paling praktis.</p>
  <h4>Keterkaitan</h4><p>Cocok untuk lini pengecoran kontinu, ekstrusi, atau kimia. Sumber: Datar &amp; Rajan (2021), Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membagi total biaya periode hanya dengan jumlah unit jadi tanpa menghitung WIP akhir.</p>
  </details>
  <details>
  <summary><h3>C. Hybrid Costing (Operation Costing) untuk Produksi Bervariasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan gabungan job costing (untuk bahan berbeda) dan process costing (untuk operasi standar yang sama).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan gabungan job costing (untuk bahan berbeda) dan process costing (untuk operasi standar yang sama).</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Contoh pada pabrik sepatu, garmen, atau perakitan panel yang melewati stasiun potong/cat identik tetapi memakai bahan berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>C_produk = DM_spesifik_batch + Σ(Biaya_konversi_per_EUP_operasi_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total_batch = Q_batch × (DM_batch_unit + Konversi_stasiun).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua batch katup melewati pemesinan standar (konversi Rp40.000/unit). Batch A memakai baja karbon (DM Rp60.000 → total Rp100.000); Batch B memakai baja tahan karat (DM Rp150.000 → total Rp190.000). Latihan: Tambahkan biaya poles khusus Rp25.000 hanya untuk Batch B.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem ERP hibrida secara perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Memperkaya opsi pemilihan sistem biaya di Bab 11.E. Sumber: Datar &amp; Rajan (2021), Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membebankan rata-rata biaya bahan untuk dua lini berbahan baja dan titanium.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Struktur Akumulasi pada Job Shop, Batch, dan Massal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan keterkaitan antara tata letak pabrik (layout) dan kebutuhan granularitas pencatatan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan keterkaitan antara tata letak pabrik (layout) dan kebutuhan granularitas pencatatan biaya.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Perbandingan biaya administrasi pencatatan vs akurasi penetapan biaya produk di tiga tipe produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kompleksitas pelacakan terhadap nilai pesanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode yang biaya administrasi pengumpulan datanya jauh di bawah manfaat koreksi harga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik baut standar berproduksi 2 juta unit/bln cukup memakai process costing/standard costing; bengkel cetakan presisi yang membuat 15 mold unik/bln wajib memakai job costing. Latihan: Tentukan sistem biaya untuk 4 profil pabrik (otomotif, mold, furnitur kustom, ekstrusi aluminium).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesesuaian sistem biaya operasional.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke standard costing dan varians di Bab 12. Sumber: Groover (2019), Bab 1 &amp; Datar &amp; Rajan (2021), Bab 4 &amp; 17.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan job order costing per baut pada lini produksi massal berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan Waktu dan Material di Lantai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan disiplin pengumpulan data aktual (jam kerja, jam mesin, bahan terpakai) agar job cost sheet tidak melenceng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan disiplin pengumpulan data aktual (jam kerja, jam mesin, bahan terpakai) agar job cost sheet tidak melenceng.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Barcode/QR scan perintah kerja, pencatatan alasan downtime, pemisahan jam kerja produktif vs jam tunggu material.</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi_data = 1 - (|Biaya_aktual - Biaya_tercatat| / Biaya_aktual).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekonsiliasi rutin jam mesin tercatat vs hour-meter aktual mesin (target deviasi &lt;5%).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin CNC mencatat 160 jam di hour-meter namun kartu kerja hanya mencatat 120 jam, ada 40 jam (25%) biaya tak terlacak yang memicu under-applied FOH. Latihan: Susun daftar 5 data minimum pada kartu perintah kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instalasi perangkat keras MES atau SCADA.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi evaluasi varians biaya di Bab 12. Sumber: Groover (2019), Bab 25.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kartu jam kerja di akhir minggu berdasarkan perkiraan ingatan operator.</p>
  </details>
  <details>
  <summary><h3>F. Penutupan Pekerjaan dan Evaluasi Laba per Pesanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan estimasi awal (quotation) terhadap biaya aktual selesai guna memperbaiki akurasi penawaran berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan estimasi awal (quotation) terhadap biaya aktual selesai guna memperbaiki akurasi penawaran berikutnya.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Analisis post-mortem job (estimated vs actual), identifikasi deviasi terbesar (DM, jam setup, atau scrap), dan pembaruan basis data tarif.</p>
  <h4>Definisi &amp; notasi</h4><p>Varians_Job% = ((Biaya_Aktual - Estimasi) / Estimasi) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin_Aktual% = ((Harga_Jual - Biaya_Aktual) / Harga_Jual) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Job #402 diestimasi Rp26 jt dan dijual Rp35 jt (target margin 25,7%). Aktual selesai Rp30 jt (varians +15,4%), sehingga margin aktual turun ke 14,3%. Akar masalah: waktu setup 3× lebih lama dari standar. Latihan: Hitung penyesuaian harga jika order serupa berulang.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada umpan balik biaya untuk tim estimator.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 langsung ke siklus perbaikan estimasi Bab 10. Sumber: Datar &amp; Rajan (2021), Bab 4 &amp; 7.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah membandingkan biaya aktual selesai terhadap lembar RFQ awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Standard Costing dan Analisis Varians Biaya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penetapan biaya standar sebagai tolok ukur kinerja pabrik dan dekomposisi selisih (varians) harga serta efisiensi bahan dan tenaga kerja.</p>
  <details>
  <summary><h3>A. Penyusunan Kartu Biaya Standar (Standard Cost Card)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun rincian kuantitas standar dan harga standar per unit untuk bahan baku, tenaga kerja, dan FOH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rincian kuantitas standar dan harga standar per unit untuk bahan baku, tenaga kerja, dan FOH.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Standar ideal (teoretis) versus standar dapat dicapai (currently attainable standard), keterlibatan teknik produksi dan pengadaan.</p>
  <h4>Definisi &amp; notasi</h4><p>SP = Standard Price; SQ = Standard Quantity; Standard_Cost = SP × SQ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya_Standar_Unit = (SP_m × SQ_m) + (SR_L × SH_L) + (POHR × SH_m).</p>
  <h4>Contoh &amp; latihan</h4><p>Kartu standar komponen: DM 2,0 kg @Rp25.000 (Rp50.000), DL 0,5 jam @Rp45.000 (Rp22.500), FOH 0,5 jam @Rp120.000 (Rp60.000). Total = Rp132.500/unit. Latihan: Susun kartu standar untuk produk dengan 2 komponen bahan.</p>
  <h4>Batas Cakupan</h4><p>Standar diperbarui setiap tahun atau saat terjadi perubahan desain/proses besar.</p>
  <h4>Keterkaitan</h4><p>Tolok ukur utama analisis varians pada Bab 12.B–D. Sumber: Datar &amp; Rajan (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan standar ideal tanpa toleransi kelelahan atau susut potong normal.</p>
  </details>
  <details>
  <summary><h3>B. Varians Harga dan Varians Kuantitas Bahan Baku</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan deviasi biaya bahan akibat perubahan harga beli (tanggung jawab pengadaan) dari pemborosan pemakaian (tanggung jawab produksi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan deviasi biaya bahan akibat perubahan harga beli (tanggung jawab pengadaan) dari pemborosan pemakaian (tanggung jawab produksi).</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Material Price Variance (MPV) dan Material Usage/Efficiency Variance (MUV), makna label F (Favorable) dan U (Unfavorable).</p>
  <h4>Definisi &amp; notasi</h4><p>AP = harga aktual; AQ = kuantitas aktual; SP = harga standar; SQ = kuantitas standar untuk output aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>MPV = (AP - SP) × AQ_beli; MUV = (AQ_pakai - SQ_allow) × SP.</p>
  <h4>Contoh &amp; latihan</h4><p>Produksi 1.000 unit (SQ = 2.000 kg @Rp25.000). Dipakai 2.150 kg dengan AP Rp24.000/kg. MPV = (24.000-25.000)×2.150 = -Rp2,15 jt (F); MUV = (2.150-2.000)×25.000 = +Rp3,75 jt (U). Netto: Rp1,60 jt (U). Latihan: Analisis penyebab jika MPV Favorable tetapi MUV sangat Unfavorable.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi teknik operasional bahan baku.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke varians tenaga kerja pada Bab 12.C. Sumber: Datar &amp; Rajan (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan departemen produksi atas kenaikan harga komoditas baja dunia.</p>
  </details>
  <details>
  <summary><h3>C. Varians Tarif dan Varians Efisiensi Tenaga Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan deviasi upah per jam dari deviasi produktivitas jam kerja aktual terhadap standar waktu baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan deviasi upah per jam dari deviasi produktivitas jam kerja aktual terhadap standar waktu baku.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Labor Rate Variance (LRV) dan Labor Efficiency Variance (LEV), faktor penyebab (lembur, operator baru, kerusakan mesin).</p>
  <h4>Definisi &amp; notasi</h4><p>AR = tarif aktual; SR = tarif standar; AH = jam aktual; SH = jam standar untuk output aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>LRV = (AR - SR) × AH; LEV = (AH - SH) × SR.</p>
  <h4>Contoh &amp; latihan</h4><p>Output 1.000 unit (SH = 500 jam @Rp45.000). Aktual AH = 540 jam dengan AR Rp46.000/jam. LRV = +Rp540.000 (U); LEV = 40×45.000 = +Rp1.800.000 (U). Total = Rp2.340.000 (U). Latihan: Hitung varians bila operator baru memakan 580 jam dengan upah Rp40.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain skema bonus insentif SDM.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi biaya konversi bersama Bab 12.D. Sumber: Datar &amp; Rajan (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan korelasi antara bahan baku bermutu rendah (MPV F) dan lambatnya jam kerja (LEV U).</p>
  </details>
  <details>
  <summary><h3>D. Anggaran Fleksibel (Flexible Budget) untuk FOH</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi pengendalian biaya overhead pabrik secara adil pada tingkat volume produksi aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pengendalian biaya overhead pabrik secara adil pada tingkat volume produksi aktual.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Perbandingan anggaran statis vs anggaran fleksibel, varians pengeluaran FOH (spending variance) dan varians volume produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>FB_FOH = FOH_tetap_anggaran + (FOH_var_std × Q_aktual).</p>
  <h4>Rumus &amp; prosedur</h4><p>Spending_Var = FOH_aktual - FB_FOH.</p>
  <h4>Contoh &amp; latihan</h4><p>Anggaran statis 1.000 unit: FC Rp60 jt + VC Rp20.000/unit = Rp80 jt. Produksi aktual 1.200 unit → FB_FOH = 60 jt + 24 jt = Rp84 jt. Jika aktual Rp82 jt, kinerja sebenarnya hemat (F) Rp2 jt, bukan boros Rp2 jt terhadap anggaran statis. Latihan: Hitung FB_FOH pada Q=850 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekomposisi 4-way overhead variance secara akuntansi penuh.</p>
  <h4>Keterkaitan</h4><p>Mengurangi bias evaluasi pada manajer produksi. Sumber: Datar &amp; Rajan (2021), Bab 7 &amp; 8.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan FOH aktual pada volume 120% langsung dengan anggaran statis volume 100%.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Investigasi Varians (Management by Exception)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan ambang batas materialitas kapan sebuah varians biaya harus diinvestigasi secara teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan ambang batas materialitas kapan sebuah varians biaya harus diinvestigasi secara teknis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Ambang persentase dan nominal absolut (mis. &gt;5% atau &gt;Rp5 jt), pembedaan fluktuasi acak normal vs tren penyimpangan sistemik.</p>
  <h4>Definisi &amp; notasi</h4><p>Investigasi jika |Varians| &gt; max(Ambang_Rp, Ambang_% × Biaya_Standar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio varians = |Varians| / Biaya_Standar × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batas &gt;5% dan &gt;Rp5 jt: varians Rp6 jt pada pos Rp50 jt (12%) wajib diinvestigasi; varians Rp800.000 pada pos Rp10 jt (8%) diabaikan karena di bawah batas nominal Rp5 jt. Latihan: Evaluasi 4 temuan varians menggunakan aturan ambang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian statistik control chart rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan evaluasi varians ke tindakan korektif lantai pabrik. Sumber: Datar &amp; Rajan (2021), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu teknik untuk menyelidiki selisih acak 0,5% pada semua komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Analisis Biaya-Volume-Laba (CVP) dan Titik Impas (BEP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas model hubungan antara biaya tetap, biaya variabel, harga jual, dan volume produksi untuk menentukan titik impas, target laba, dan batas keamanan operasi.</p>
  <details>
  <summary><h3>A. Rumus Titik Impas (BEP) dalam Unit dan Rupiah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung jumlah penjualan minimum agar pabrik menutup seluruh biaya tetap dan variabel tanpa rugi maupun laba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah penjualan minimum agar pabrik menutup seluruh biaya tetap dan variabel tanpa rugi maupun laba.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Asumsi linieritas harga dan biaya, titik impas unit (BEP_Q), dan titik impas penjualan (BEP_Rp).</p>
  <h4>Definisi &amp; notasi</h4><p>P = harga jual/unit; v = biaya variabel/unit; CM = P - v; CMR = CM / P; FC = biaya tetap total.</p>
  <h4>Rumus &amp; prosedur</h4><p>BEP_Q = FC / (P - v); BEP_Rp = FC / CMR.</p>
  <h4>Contoh &amp; latihan</h4><p>P = Rp200.000, v = Rp110.000 (CM = Rp90.000, CMR = 45%), FC = Rp450 jt/bln. BEP_Q = 450 jt / 90.000 = 5.000 unit; BEP_Rp = Rp1,0 M/bln. Latihan: Hitung BEP baru jika harga jual dinaikkan 5%.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rentang relevan kapasitas satu periode tanpa perubahan bauran produk.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke target laba dan margin of safety di Bab 13.B–C. Sumber: Datar &amp; Rajan (2021), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh FC hanya berupa FOH tetap dan melupakan SG&amp;A tetap.</p>
  </details>
  <details>
  <summary><h3>B. Target Laba Operasi dan Target Penjualan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan volume produksi/penjualan yang wajib dicapai untuk menghasilkan target laba operasi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan volume produksi/penjualan yang wajib dicapai untuk menghasilkan target laba operasi tertentu.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Integrasi target laba sebelum pajak ke dalam rumus CVP dan konversi target laba sesudah pajak.</p>
  <h4>Definisi &amp; notasi</h4><p>TP_sebelum = Target laba operasi; TP_sesudah = Target laba bersih; t = tarif pajak badan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_target = (FC + TP_sebelum) / CM; TP_sebelum = TP_sesudah / (1 - t).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan data Bab 13.A (FC Rp450 jt, CM Rp90.000) dan target laba bersih Rp156 jt pada pajak 22%, TP_sebelum = 156 jt / 0,78 = Rp200 jt. Q_target = (450 jt + 200 jt) / 90.000 = 7.223 unit. Latihan: Hitung Q_target untuk laba operasi Rp180 jt.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perencanaan pajak korporat lanjutan.</p>
  <h4>Keterkaitan</h4><p>Input penetapan target kapasitas dan kuota penjualan. Sumber: Datar &amp; Rajan (2021), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan target laba sesudah pajak langsung tanpa dibagi (1 - t).</p>
  </details>
  <details>
  <summary><h3>C. Margin of Safety (Batas Keamanan Penjualan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur seberapa besar penurunan penjualan yang masih dapat ditahan pabrik sebelum jatuh ke area rugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur seberapa besar penurunan penjualan yang masih dapat ditahan pabrik sebelum jatuh ke area rugi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Margin of safety dalam rupiah, unit, dan persentase terhadap penjualan yang direncanakan.</p>
  <h4>Definisi &amp; notasi</h4><p>MOS_Rp = Penjualan_Rencana - BEP_Rp; MOS% = (MOS_Rp / Penjualan_Rencana) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>MOS_unit = Q_rencana - BEP_Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Rencana penjualan 7.000 unit (Rp1,4 M) dengan BEP 5.000 unit (Rp1,0 M). MOS = 2.000 unit (Rp400 jt) atau 28,6%. Penjualan boleh turun hingga 28,6% sebelum rugi. Latihan: Hitung MOS% bila biaya tetap naik menjadi Rp540 jt.</p>
  <h4>Batas Cakupan</h4><p>Indikator risiko statis pada struktur biaya tetap saat ini.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan Operating Leverage di Bab 13.D. Sumber: Datar &amp; Rajan (2021), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira pabrik ber-MOS 10% memiliki risiko sama dengan pabrik ber-MOS 40%.</p>
  </details>
  <details>
  <summary><h3>D. Operating Leverage (DOL) dan Risiko Struktur Biaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami trade-off antara pabrik otomatis berbiaya tetap tinggi terhadap pabrik manual berbiaya variabel tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami trade-off antara pabrik otomatis berbiaya tetap tinggi terhadap pabrik manual berbiaya variabel tinggi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Degree of Operating Leverage (DOL), efek pengganda kenaikan/penurunan laba saat volume berfluktuasi.</p>
  <h4>Definisi &amp; notasi</h4><p>DOL = Margin_Kontribusi_Total / Laba_Operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>%ΔLaba_Operasi = DOL × %ΔPenjualan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Q=7.000 unit, CM Total = 7.000×Rp90.000 = Rp630 jt, Laba Operasi = Rp180 jt. DOL = 630 / 180 = 3,5. Jika penjualan naik 10%, laba melonjak 35% (menjadi Rp243 jt); jika turun 10%, laba jatuh 35%. Latihan: Bandingkan DOL pabrik otomatis (FC tinggi) vs manual (FC rendah).</p>
  <h4>Batas Cakupan</h4><p>DOL berlaku hanya pada titik volume tertentu dan berubah setiap volume bergeser.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju keputusan otomasi di Bab 15. Sumber: Datar &amp; Rajan (2021), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menambah biaya tetap otomasi besar-besaran saat permintaan pasar sangat tidak stabil.</p>
  </details>
  <details>
  <summary><h3>E. BEP Multi-Produk dengan Bauran Penjualan Tetap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung titik impas gabungan pada pabrik yang memproduksi lebih dari satu jenis produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung titik impas gabungan pada pabrik yang memproduksi lebih dari satu jenis produk.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Margin kontribusi rata-rata tertimbang (weighted-average CM) berdasarkan porsi bauran penjualan (sales mix).</p>
  <h4>Definisi &amp; notasi</h4><p>w_i = proporsi unit produk i; CM_avg = Σ(w_i × CM_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>BEP_Q_total = FC / CM_avg; BEP_i = w_i × BEP_Q_total.</p>
  <h4>Contoh &amp; latihan</h4><p>Produk A (bobot 60%, CM Rp100.000) dan B (bobot 40%, CM Rp50.000). CM_avg = 0,6×100.000 + 0,4×50.000 = Rp80.000. Untuk FC Rp400 jt, BEP total = 5.000 unit (3.000 A dan 2.000 B). Latihan: Hitung ulang jika bauran bergeser ke 40% A dan 60% B.</p>
  <h4>Batas Cakupan</h4><p>Asumsi bauran tetap tidak selalu stabil saat kondisi ekonomi berubah.</p>
  <h4>Keterkaitan</h4><p>Digunakan saat meninjau profitabilitas lini produk gabungan. Sumber: Datar &amp; Rajan (2021), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan CM secara sederhana (tanpa pembobotan volume) saat bauran tidak 50:50.</p>
  </details>
  <details>
  <summary><h3>F. Analisis Sensitivitas Harga, Biaya Variabel, dan Volume</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengurutkan tuas ekonomi (harga jual, biaya bahan, FC, volume) yang memberikan dampak laba paling besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan tuas ekonomi (harga jual, biaya bahan, FC, volume) yang memberikan dampak laba paling besar.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Efek perubahan 10% pada harga jual dibanding 10% pada volume atau 10% pada biaya variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Elastisitas laba terhadap P, v, Q, dan FC.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔLaba_P = Q × ΔP; ΔLaba_v = -Q × Δv; ΔLaba_Q = ΔQ × CM.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Q=7.000, P=Rp200.000, v=Rp110.000, Laba=Rp180 jt: kenaikan harga 5% (+Rp70 jt) jauh lebih kuat dibanding kenaikan volume 5% (+Rp31,5 jt) atau efisiensi FC 5% (+Rp22,5 jt). Latihan: Hitung penurunan biaya variabel yang setara kenaikan harga 5%.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kenaikan harga 5% tidak menyebabkan penurunan volume penjualan.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan perhatian ke strategi penetapan harga di Bab 14. Sumber: Datar &amp; Rajan (2021), Bab 3 &amp; 12.</p>
  <h4>Kesalahan umum</h4><p>Memberi diskon harga 10% tanpa menghitung lonjakan volume yang diperlukan untuk mempertahankan laba.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Dari Biaya ke Harga Jual: Margin, Markup, dan Strategi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme penerjemahan biaya pokok produksi menjadi harga jual yang kompetitif, menguntungkan, dan konsisten dengan struktur pasar.</p>
  <details>
  <summary><h3>A. Perbedaan Matematis Markup dan Gross Margin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghilangkan kekeliruan fatal antara persentase markup atas biaya terhadap persentase margin atas harga jual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghilangkan kekeliruan fatal antara persentase markup atas biaya terhadap persentase margin atas harga jual.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Basis pembagi berbeda (biaya vs harga jual), tabel konversi cepat markup ke margin, dan rumus timbal balik.</p>
  <h4>Definisi &amp; notasi</h4><p>C = biaya penuh/COGS; P = harga jual; m_k = markup (desimal); m_g = margin (desimal).</p>
  <h4>Rumus &amp; prosedur</h4><p>P = C × (1 + m_k) = C / (1 - m_g); m_g = m_k / (1 + m_k); m_k = m_g / (1 - m_g).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika C = Rp100.000 dan diinginkan margin 25%, harga jual = 100.000 / 0,75 = Rp133.333 (markup 33,3%). Jika salah mengalikan 100.000 × 1,25 = Rp125.000, margin aktual hanya 20%! Latihan: Hitung harga jual untuk target margin 30% dan 40%.</p>
  <h4>Batas Cakupan</h4><p>Harga belum termasuk PPN (pajak pertambahan nilai) keluaran.</p>
  <h4>Keterkaitan</h4><p>Fondasi bagi seluruh penetapan harga jual di Bab 14.B–E. Sumber: Datar &amp; Rajan (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap markup 25% otomatis menghasilkan laba kotor 25% dari omzet.</p>
  </details>
  <details>
  <summary><h3>B. Cost-Plus Pricing: Kapan Efektif dan Kapan Gagal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan metode cost-plus pricing dengan tepat serta mengenali keterbatasannya di pasar kompetitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode cost-plus pricing dengan tepat serta mengenali keterbatasannya di pasar kompetitif.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Penentuan basis biaya (biaya penuh, biaya manufaktur, atau biaya variabel) dan penambahan margin target.</p>
  <h4>Definisi &amp; notasi</h4><p>P = Base_Cost × (1 + Markup_Factor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Markup_Factor disesuaikan agar menutup biaya non-basis (mis. SG&amp;A) dan target pengembalian modal (ROI).</p>
  <h4>Contoh &amp; latihan</h4><p>COGM Rp150.000, SG&amp;A 12%, target laba bersih operasi 15% dari harga. Harga = (150.000 × 1,12) / 0,85 = Rp197.647. Kelemahan: jika pesaing menjual Rp175.000, produk tidak laku; jika pelanggan bersedia bayar Rp250.000, perusahaan kehilangan potensi laba. Latihan: Tentukan markup atas COGM yang setara margin 20% penuh.</p>
  <h4>Batas Cakupan</h4><p>Lebih sesuai untuk kontrak kustom/pemerintah yang berbasiskan transparansi biaya.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan Target Costing di Bab 14.C. Sumber: Datar &amp; Rajan (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan harga jual tanpa memeriksa harga pasar pesaing maupun nilai bagi pelanggan.</p>
  </details>
  <details>
  <summary><h3>C. Target Costing (Dari Harga Pasar Mundur ke Mesin)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan logika harga pasar terlebih dahulu untuk menentukan batas biaya produksi yang diizinkan (allowable cost).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan logika harga pasar terlebih dahulu untuk menentukan batas biaya produksi yang diizinkan (allowable cost).</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Konsep target price, target profit, allowable cost, drifting cost, serta kesenjangan biaya (cost gap) yang harus ditutup lewat rekayasa nilai (value engineering).</p>
  <h4>Definisi &amp; notasi</h4><p>C_allow = P_pasar - Laba_target; Gap = C_drift - C_allow.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cost_Reduction_Needed = C_drift - (P_pasar × (1 - m_target)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pasar menerima harga mesin pemotong mini Rp2.000.000. Target margin 25% → C_allow = Rp1.500.000. Desain awal berbiaya C_drift = Rp1.720.000. Tim teknik harus memangkas cost gap sebesar Rp220.000 melalui penyederhanaan komponen. Latihan: Hitung C_allow bila target margin 20%.</p>
  <h4>Batas Cakupan</h4><p>Rincian metode Value Engineering dan DFMA terhubung ke Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan biaya manufaktur langsung ke desain produk (DFM). Sumber: Datar &amp; Rajan (2021), Bab 12 &amp; Boothroyd, Dewhurst &amp; Knight (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membangun produk dengan biaya tinggi terlebih dahulu lalu memaksa pasar menerima harga mahal.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Diskon Harga terhadap Volume Impas Laba</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung seberapa besar tambahan volume penjualan yang wajib diraih untuk mempertahankan laba kotor setelah memberi diskon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar tambahan volume penjualan yang wajib diraih untuk mempertahankan laba kotor setelah memberi diskon.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Sensitivitas diskon pada margin kotor tipis vs margin kotor tebal.</p>
  <h4>Definisi &amp; notasi</h4><p>d = persentase diskon harga; m_g = margin kotor awal; %ΔQ_wajib = d / (m_g - d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika d &gt;= m_g, tambahan volume berapapun tidak akan mampu menutup kerugian.</p>
  <h4>Contoh &amp; latihan</h4><p>Produk bermargin awal 30% (P Rp100.000, v Rp70.000) diberi diskon 10% (P baru Rp90.000, CM baru Rp20.000). %ΔQ_wajib = 10% / (30% - 10%) = +50% volume ekstra hanya untuk balik ke laba yang sama! Latihan: Hitung %ΔQ_wajib jika diskon 5% pada margin 20%.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kapasitas pabrik mencukupi untuk memenuhi lonjakan volume tanpa lembur mahal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis sensitivitas Bab 13.F. Sumber: Datar &amp; Rajan (2021), Bab 3 &amp; 12.</p>
  <h4>Kesalahan umum</h4><p>Memberi diskon 10% dengan asumsi cukup menambah 10% volume penjualan.</p>
  </details>
  <details>
  <summary><h3>E. Penetapan Harga Berjenjang (Tiered Volume Pricing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun struktur harga bertingkat berdasarkan kuantitas pesanan (MOQ, lot sedang, kontrak besar) sesuai kurva dilusi biaya setup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun struktur harga bertingkat berdasarkan kuantitas pesanan (MOQ, lot sedang, kontrak besar) sesuai kurva dilusi biaya setup.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Menghubungkan biaya setup tetap, kurva belajar, dan diskon bahan pada tabel harga jual bertingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>P(Q) = (C_su/Q + v_unit) × (1 + SG&amp;A%) / (1 - Margin_Target).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan 3–4 jenjang kuantitas (mis. 10, 50, 200, 1.000 unit) agar pelanggan melihat insentif logis memesan lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>C_su = Rp2.000.000, v_unit = Rp80.000, SG&amp;A 10%, margin 20%: pada Q=10 unit, P = Rp385.000; Q=50 unit, P = Rp165.000; Q=500 unit, P = Rp115.500. Latihan: Susun tabel harga 3 jenjang untuk C_su Rp1,5 jt dan v_unit Rp50.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi harga penetrasi pasar ritel B2C.</p>
  <h4>Keterkaitan</h4><p>Menyatukan biaya setup Bab 3.C dengan kuotasi Bab 10. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 1 &amp; 7.</p>
  <h4>Kesalahan umum</h4><p>Menawarkan satu harga datar untuk pesanan 5 unit maupun 500 unit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Keputusan Biaya Operasional: Make vs Buy dan Investasi Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas analisis biaya inkremental untuk keputusan membuat sendiri versus subkontrak (make or buy) serta evaluasi awal investasi penggantian mesin.</p>
  <details>
  <summary><h3>A. Analisis Biaya Relevan untuk Make vs Buy</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memutuskan apakah komponen sebaiknya diproduksi di dalam pabrik atau dibeli dari pemasok luar dengan mengisolasi biaya yang benar-benar berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan apakah komponen sebaiknya diproduksi di dalam pabrik atau dibeli dari pemasok luar dengan mengisolasi biaya yang benar-benar berubah.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Pemisahan biaya relevan (terhindarkan/avoidable) versus biaya tak terhindarkan (unavoidable/sunk fixed overhead).</p>
  <h4>Definisi &amp; notasi</h4><p>C_make_rel = DM + DL + FOH_var + FOH_tetap_terhindarkan; C_buy = Harga_pemasok + Logistik + Inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih_net = C_buy - (C_make_rel + CM_peluang_ruang_mesin).</p>
  <h4>Contoh &amp; latihan</h4><p>C_abs internal Rp120.000 (terdiri DM+DL+FOH_var Rp80.000, FOH tetap tak terhindarkan Rp40.000). Pemasok menawarkan Rp100.000 termasuk kirim. Jika mesin yang kosong tidak bisa dipakai hal lain, MEMBUAT lebih murah Rp20.000/unit karena Rp40.000 tetap keluar! Latihan: Hitung keputusan jika mesin kosong dapat menghasilkan CM Rp30.000/unit untuk produk lain.</p>
  <h4>Batas Cakupan</h4><p>Faktor strategis seperti kerahasiaan IP dan keandalan pasokan dibahas sebagai pertimbangan kualitatif pendamping.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke evaluasi penggantian mesin di Bab 15.B. Sumber: Datar &amp; Rajan (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga penawaran pemasok langsung terhadap biaya penuh absorption yang memuat sewa gedung tetap.</p>
  </details>
  <details>
  <summary><h3>B. Biaya Terbenam (Sunk Cost) dan Penggantian Mesin Lama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghindari jebakan biaya terbenam (sunk cost fallacy) saat mengevaluasi penggantian mesin tua dengan mesin baru yang lebih hemat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari jebakan biaya terbenam (sunk cost fallacy) saat mengevaluasi penggantian mesin tua dengan mesin baru yang lebih hemat.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Nilai buku mesin lama adalah sunk cost; yang relevan hanyalah nilai jual pasar sekarang (salvage value), harga mesin baru, dan penghematan biaya operasi tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>I_net = Harga_mesin_baru - Nilai_jual_pasar_lama; ΔC_op = Penghematan_operasi_tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simple Payback = I_net / ΔC_op.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin lama bernilai buku Rp400 jt (sunk), hanya laku dijual Rp150 jt. Mesin baru Rp950 jt → I_net = Rp800 jt. Penghematan listrik, tenaga kerja, dan scrap = Rp320 jt/thn. Payback = 800 / 320 = 2,5 tahun. Latihan: Evaluasi ulang jika nilai jual mesin lama Rp200 jt.</p>
  <h4>Batas Cakupan</h4><p>Dasar diskonto arus kas, NPV, dan IRR dibahas pada rumpun Matematika Keuangan (Bidang 01).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan biaya MHR Bab 5 ke keputusan investasi modal. Sumber: Datar &amp; Rajan (2021), Bab 11 &amp; 21.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan mesin boros energi semata karena nilai bukunya di akuntansi belum habis.</p>
  </details>
  <details>
  <summary><h3>C. Titik Impas Otomasi (Manual vs Semi-Otomatis vs Otomatis)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih tingkat otomasi mesin yang paling ekonomis berdasarkan proyeksi volume produksi tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tingkat otomasi mesin yang paling ekonomis berdasarkan proyeksi volume produksi tahunan.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Garis biaya total tiga alternatif: manual (FC rendah, v tinggi), semi-otomatis (menengah), dan otomatis penuh (FC tinggi, v rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>TC_k(Q) = FC_k + v_k × Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_cross(1,2) = (FC_2 - FC_1) / (v_1 - v_2).</p>
  <h4>Contoh &amp; latihan</h4><p>Manual (FC Rp100 jt, v Rp25.000) vs Semi-otomatis (FC Rp300 jt, v Rp15.000) vs Otomatis (FC Rp800 jt, v Rp7.000). Q_cross(1,2) = 20.000 unit; Q_cross(2,3) = 62.500 unit. Latihan: Tentukan pilihan terbaik untuk target 15.000, 40.000, dan 100.000 unit/thn.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan fleksibilitas variasi desain produk.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode cross-over Bab 5.E pada skala investasi lini. Sumber: Groover (2019), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Berinvestasi pada lini robotik otomatis ketika volume pasar tahunan masih di bawah titik silang.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Kelayakan Penambahan Shift vs Beli Mesin Baru</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan efisiensi penambahan kapasitas lewat jam kerja shift malam terhadap pembelian mesin kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efisiensi penambahan kapasitas lewat jam kerja shift malam terhadap pembelian mesin kedua.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Premi lembur/shift malam dan biaya pengawasan tambahan vs beban depresiasi dan ruang lantai mesin baru.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔC_shift = Jam_tambahan × Premi_upah + Supervisor_shift; ΔC_mesin = FC_mesin_thn.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambah shift lebih murah selama ΔC_shift &lt; ΔC_mesin dan ketersediaan operator mencukupi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin baru memiliki FC Rp220 jt/thn (depresiasi + bunga + ruang). Menambah 1 shift malam membutuhkan premi upah dan supervisor Rp150 jt/thn. Selama keandalan mesin terjaga, penambahan shift menghemat Rp70 jt/thn. Latihan: Hitung titik impas jam lembur terhadap pembelian mesin baru.</p>
  <h4>Batas Cakupan</h4><p>Memperhitungkan kelelahan mesin jika dijalankan tanpa jendela perawatan preventif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5.D (shift kerja) dengan perencanaan kapasitas. Sumber: Groover (2019), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membeli mesin baru untuk permintaan puncak musiman sementara yang hanya berlangsung 2 bulan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Outsourcing Proses Khusus (Surface Treatment/Heat Treat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai kapan proses pendukung seperti anodizing, elektroplating, atau heat treatment lebih ekonomis disubkontrakkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kapan proses pendukung seperti anodizing, elektroplating, atau heat treatment lebih ekonomis disubkontrakkan.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Biaya instalasi, perizinan limbah lingkungan, utilisasi batch minimum, dan waktu tunggu pengiriman (lead time).</p>
  <h4>Definisi &amp; notasi</h4><p>TC_inhouse = FC_instalasi + FC_lingkungan + v_kimia_energi × Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Subkontrak layak hingga volume melewati titik silang investasi instalasi &amp; kepatuhan limbah.</p>
  <h4>Contoh &amp; latihan</h4><p>Instalasi lini anodizing in-house memerlukan FC tahunan Rp600 jt (termasuk pengolahan limbah) dengan v Rp10.000/unit. Harga subkontrak Rp25.000/unit (termasuk kirim). Titik silang = 600 jt / 15.000 = 40.000 unit/thn. Latihan: Hitung ulang jika volume hanya 18.000 unit/thn.</p>
  <h4>Batas Cakupan</h4><p>Regulasi teknis pengolahan limbah cair B3 dibahas pada Bidang 09 Ilmu Lingkungan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan biaya subkontrak Bab 2.F. Sumber: Kalpakjian &amp; Schmid (2023), Bab 40.</p>
  <h4>Kesalahan umum</h4><p>Membangun lini pelapisan logam internal tanpa memasukkan biaya pengolahan limbah ke dalam perhitungan.</p>
  </details>
  <details>
  <summary><h3>F. Batas Analisis Biaya Rekayasa vs Evaluasi Keuangan (NPV/IRR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggarisbawahi kapan analisis biaya sederhana (payback, cross-over) sudah cukup dan kapan harus diteruskan ke analisis keuangan NPV/IRR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggarisbawahi kapan analisis biaya sederhana (payback, cross-over) sudah cukup dan kapan harus diteruskan ke analisis keuangan NPV/IRR.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Proyek berumur pendek (&lt;2 tahun) dapat disaring dengan payback sederhana; proyek besar berumur panjang (&gt;3–5 tahun) wajib memperhitungkan nilai waktu uang.</p>
  <h4>Definisi &amp; notasi</h4><p>NPV = Σ(CF_t / (1+r)^t) - I_0 (konsep pengantar saja).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur eskalasi keputusan dari insinyur produksi ke tim keuangan korporat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembelian jig Rp40 jt ber-payback 4 bulan langsung disetujui tingkat manajer pabrik. Pengadaan lini permesinan fleksibel (FMS) Rp15 miliar berumur 10 tahun wajib dianalisis NPV/IRR bersama divisi keuangan. Latihan: Klasifikasikan 4 usulan belanja modal ke kategori payback atau NPV.</p>
  <h4>Batas Cakupan</h4><p>Derivasi lengkap arus kas terdiskonto, WACC, dan NPV berada pada Matematika Keuangan (Bidang 01).</p>
  <h4>Keterkaitan</h4><p>Mematuhi batas cakupan buku dan menjembatani ke Bab 16–19. Sumber: Datar &amp; Rajan (2021), Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan investasi miliaran rupiah hanya bermodal payback sederhana tanpa memperhitungkan inflasi dan bunga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengaruh Desain Produk terhadap Biaya (DFM/DFA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana keputusan pada tahap gambar teknik menentukan 70–80% biaya manufaktur yang akan terkunci sepanjang umur hidup produk.</p>
  <details>
  <summary><h3>A. Aturan Penguncian Biaya pada Tahap Desain (Cost Lock-In)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami perbedaan antara biaya yang dikeluarkan (incurred cost) dan biaya yang sudah terkunci (committed cost) sejak gambar dirilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami perbedaan antara biaya yang dikeluarkan (incurred cost) dan biaya yang sudah terkunci (committed cost) sejak gambar dirilis.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Proporsi 70–80% biaya manufaktur terkunci pada fase desain produk, jauh sebelum pembelian bahan atau pemesinan dimulai.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio biaya perubahan desain (rule of ten) antar-fase konsep, detail, perkakas, dan produksi massal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Leverage reduksi biaya = (Potensi penghematan desain) / (Biaya rekayasa ulang).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah ketebalan dinding rumah pompa dari 3,5 mm menjadi 3,0 mm saat masih di CAD memakan biaya rekayasa Rp500.000 tetapi menghemat Rp12.000/unit × 50.000 unit = Rp600 jt. Mengubahnya setelah cetakan dibuat memerlukan revisi mold Rp80 jt. Latihan: Identifikasi 3 keputusan desain yang mengunci biaya terbesar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada implikasi biaya; metodologi CAD detail dibahas pada rumpun Metodologi Perancangan Produk.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Target Costing Bab 14.C ke prinsip teknis DFM di Bab 16.B–E. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Meminta bagian produksi memangkas biaya 20% setelah desain dan perkakas sudah telanjur dikunci.</p>
  </details>
  <details>
  <summary><h3>B. Penyeragaman Toleransi dan Kekasaran Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur lonjakan biaya pemesinan eksponensial akibat spesifikasi toleransi geometri dan kekasaran permukaan (Ra) yang terlalu ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur lonjakan biaya pemesinan eksponensial akibat spesifikasi toleransi geometri dan kekasaran permukaan (Ra) yang terlalu ketat.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Hubungan antara kelas toleransi IT (IT11–IT6), kebutuhan operasi tambahan (gerinda, lapping, honing), serta waktu inspeksi CMM.</p>
  <h4>Definisi &amp; notasi</h4><p>K_tol = faktor pengali biaya relatif terhadap toleransi standar pemesinan kasar/sedang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya_fitur = Biaya_dasar × K_tol + Biaya_proses_finishing.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang berdiameter 25 mm dengan toleransi ±0,2 mm cukup dibor (Rp8.000). Jika diperketat menjadi ±0,01 mm (H7) tanpa fungsi kritis, wajib melalui bor → reaming → gerinda dalam → inspeksi CMM sehingga biaya melonjak ke Rp38.000 (+375%). Latihan: Tinjau 3 dimensi pada poros transmisi yang bisa dilonggarkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi stack-up toleransi mekanikal.</p>
  <h4>Keterkaitan</h4><p>Input langsung bagi estimasi waktu mesin Bab 10.D. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 7 &amp; Kalpakjian &amp; Schmid (2023), Bab 40.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan toleransi umum title block ±0,05 mm pada seluruh permukaan non-fungsional komponen.</p>
  </details>
  <details>
  <summary><h3>C. Reduksi Jumlah Komponen (Part Count Reduction / DFA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung penghematan biaya bahan, komponen beli, perakitan, dan logistik melalui penyederhanaan jumlah bagian dalam produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan biaya bahan, komponen beli, perakitan, dan logistik melalui penyederhanaan jumlah bagian dalam produk.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Tiga kriteria efisiensi Boothroyd-Dewhurst (gerak relatif, beda material, kebutuhan bongkar-pasang) untuk mengeliminasi atau menggabung komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>E_a = (N_min × t_ideal) / t_total_aktual (efisiensi desain perakitan).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔBiaya_DFA = Δ(DM + N_baut×C_baut + t_assembly × C_L_asm).</p>
  <h4>Contoh &amp; latihan</h4><p>Braket penutup awalnya terdiri dari 4 pelat las dan 8 baut (waktu rakit 180 detik, biaya Rp45.000). Didesain ulang menjadi 1 komponen pelat tekuk (sheet metal) tanpa baut (waktu rakit 35 detik, biaya Rp21.000), menghemat Rp24.000/unit (-53%). Latihan: Evaluasi apakah dua tutup plastik yang tidak bergerak relatif perlu disatukan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail ergonomi lini perakitan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan biaya tenaga kerja perakitan Bab 3. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengoptimalkan biaya tiap komponen secara terpisah sehingga jumlah pengencang justru membengkak.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Material Alternatif Berdasarkan Indeks Biaya-Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan total biaya jadi antara dua material berbeda (termasuk kemudahan pemesinan/machinability).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan total biaya jadi antara dua material berbeda (termasuk kemudahan pemesinan/machinability).</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Material yang lebih murah per kg bisa berujung lebih mahal per unit jika waktu pemesinannya jauh lebih lama atau laju keausan pahatnya tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>C_total_mat = DM_net + (T_mach × MHR) + C_tool.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi indeks rasio kekuatan/kekakuan terhadap harga per kg dan faktor machinability.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja paduan Rp24.000/kg memerlukan 10 menit CNC (Rp35.000) dan pahat Rp5.000 → total Rp64.000. Baja free-machining Rp30.000/kg hanya butuh 6 menit CNC (Rp21.000) dan pahat Rp2.000 → total Rp53.000 (hemat Rp11.000 meski harga/kg lebih mahal 25%). Latihan: Bandingkan aluminium 6061 vs baja karbon untuk casing ringan.</p>
  <h4>Batas Cakupan</h4><p>Asumsi kedua material memenuhi faktor keamanan kekuatan dan korosi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2.E (harga bahan) dan Bab 5.C (MHR). Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 2 &amp; 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih bahan baku semata berdasarkan harga Rp/kg terendah di daftar pemasok.</p>
  </details>
  <details>
  <summary><h3>E. Keselarasan Desain dengan Kapasitas Proses Pabrik (DFM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghindari fitur geometri sulit (kantong dalam berjari-jari sudut tajam, undercut tak perlu) yang memaksa pemakaian mesin khusus mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari fitur geometri sulit (kantong dalam berjari-jari sudut tajam, undercut tak perlu) yang memaksa pemakaian mesin khusus mahal.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Radius sudut dalam kantong frais (end mill), orientasi setup tunggal (single-setup machining), serta pencegahan proses EDM yang lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>L/D = rasio kedalaman kantong terhadap diameter pahat (target L/D &lt;= 4 untuk frais standar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penambahan 1 kali setup ulang menambah waktu T_su/Q + T_load/unload + risiko salah datum.</p>
  <h4>Contoh &amp; latihan</h4><p>Kantong sedalam 40 mm dengan radius sudut 1 mm memaksa penggunaan pahat Ø2 mm (L/D=20) yang sangat lambat atau proses EDM mahal. Mengubah radius sudut menjadi 5 mm memungkinkan pahat Ø10 mm (L/D=4) sehingga waktu frais turun 80%. Latihan: Identifikasi 3 fitur mahal pada desain blok hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman CAM 5-sumbu secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan rekayasa biaya desain sebelum masuk struktur harga pokok, logistik, dan pengemasan manufaktur di Bab 17. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Merancang sudut dalam tajam 90° pada komponen hasil frais CNC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Struktur Harga Pokok, Logistik, dan Pengemasan Manufaktur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen biaya di luar mesin produksi seperti pengemasan industri, transportasi masuk/keluar, biaya penyimpanan, serta dampaknya terhadap harga jual akhir (landed price).</p>
  <details>
  <summary><h3>A. Biaya Pengemasan Primer, Sekunder, dan Ekspor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung kontribusi biaya bahan kemasan (karton, palet, peti kayu, foam pelindung) terhadap biaya siap kirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kontribusi biaya bahan kemasan (karton, palet, peti kayu, foam pelindung) terhadap biaya siap kirim.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Kemasan tahan karat (VCI), perlakuan panas peti kayu ekspor (ISPM-15), dan pengemasan kembali (returnable dunnage) untuk pelanggan OEM.</p>
  <h4>Definisi &amp; notasi</h4><p>C_pack_unit = (C_box + C_pallet/n_box + C_proteksi) / n_unit_per_box.</p>
  <h4>Rumus &amp; prosedur</h4><p>Returnable_dunnage = (C_rack / Jumlah_siklus_pakai) + Biaya_cuci_kirim_balik.</p>
  <h4>Contoh &amp; latihan</h4><p>1 peti kayu ekspor Rp450.000 memuat 30 unit pompa (Rp15.000/unit), plus plastik VCI dan busa Rp8.000/unit → C_pack = Rp23.000/unit. Latihan: Hitung biaya per unit untuk palet baja pakai ulang Rp2.400.000 berumur 200 siklus muat 20 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain grafis kemasan ritel.</p>
  <h4>Keterkaitan</h4><p>Menambah presisi quotation eks-pabrik vs terkirim di Bab 10 &amp; 14. Sumber: Kalpakjian &amp; Schmid (2023), Bab 40.</p>
  <h4>Kesalahan umum</h4><p>Melupakan biaya peti kayu ISPM-15 saat menawarkan harga ekspor (FOB/CIF).</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Incoterms terhadap Penentuan Harga Jual</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan perpindahan beban biaya pengiriman, asuransi, dan bea dari EXW, FOB, CIF, hingga DDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan perpindahan beban biaya pengiriman, asuransi, dan bea dari EXW, FOB, CIF, hingga DDP.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Biaya angkut pabrik ke pelabuhan, penanganan terminal (THC), angkutan laut/udara, asuransi, dan pajak impor.</p>
  <h4>Definisi &amp; notasi</h4><p>P_FOB = P_EXW + Angkut_lokal + THC; P_CIF = P_FOB + Freight + Asuransi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_DDP = P_CIF + Bea_Masuk + Biaya_Clearance + Angkut_ke_Gudang_Pembeli.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin dijual EXW Rp100 jt. Angkut lokal Rp3 jt, THC Rp2 jt → FOB Rp105 jt. Freight laut Rp12 jt, asuransi Rp1 jt → CIF Rp118 jt. Latihan: Tentukan selisih harga FOB terhadap EXW untuk kontainer 20 kaki.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas legalitas kepabeanan dan klasifikasi HS code secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Wajib diselaraskan dalam penawaran B2B lintas kota/negara (Bab 14). Sumber: Datar &amp; Rajan (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengutip harga EXW padahal pembeli meminta harga DDP sampai gudang tujuan.</p>
  </details>
  <details>
  <summary><h3>C. Biaya Penyimpanan Persediaan (Inventory Carrying Cost)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur biaya tersembunyi dari modal kerja yang tertahan dalam bentuk stok bahan baku, WIP, dan barang jadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur biaya tersembunyi dari modal kerja yang tertahan dalam bentuk stok bahan baku, WIP, dan barang jadi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Biaya modal (bunga), sewa ruang gudang, asuransi stok, kerusakan/karat, dan keusangan (obsolescence) yang lazim mencapai 15–25%/tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>h = persentase carrying cost tahunan (%/thn); I_avg = nilai rata-rata stok (Rp).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_carry = I_avg × h; C_carry_unit = (C_unit × h × Hari_simpan) / 365.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen berbiaya Rp200.000 mengendap 90 hari di gudang dengan h = 20%/thn. C_carry_unit = 200.000 × 0,20 × (90/365) = Rp9.863/unit (~4,9% biaya ekstra). Latihan: Hitung penghematan tahunan bila stok rata-rata Rp2 M dipangkas 30%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model EOQ secara menyeluruh (milik Buku 65).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan biaya setup batch besar (Bab 3.C) dengan beban biaya gudang. Sumber: Groover (2019), Bab 24.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menumpuk bahan baku setahun penuh tidak memiliki biaya selain harga belinya.</p>
  </details>
  <details>
  <summary><h3>D. Total Cost of Ownership (TCO) untuk Pelanggan B2B</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami biaya penuh kepemilikan produk dari sisi pembeli guna mendukung argumen harga jual premium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami biaya penuh kepemilikan produk dari sisi pembeli guna mendukung argumen harga jual premium.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Komponen TCO: harga beli awal + ongkos kirim + instalasi + pemakaian energi + perawatan berkala + downtime - nilai sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>TCO = Harga_beli + PV(Biaya_operasi_dan_perawatan) - Nilai_sisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih TCO dua merek mesin selama umur pakai 5 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin A seharga Rp100 jt memakan perawatan/listrik Rp40 jt/thn (5 thn: Rp300 jt). Mesin B seharga Rp125 jt hanya Rp25 jt/thn (5 thn: Rp250 jt). Mesin B lebih murah Rp50 jt secara TCO meski harga belinya 25% lebih tinggi. Latihan: Susun perbandingan TCO dua pompa industri.</p>
  <h4>Batas Cakupan</h4><p>Analisis sederhana tanpa diskonto NPV mendalam.</p>
  <h4>Keterkaitan</h4><p>Menguatkan strategi value-based pricing di Bab 14. Sumber: Datar &amp; Rajan (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan harga jual mati-matian tanpa mengedukasi pembeli soal penghematan biaya pakai.</p>
  </details>
  <details>
  <summary><h3>E. Biaya Penanganan Keluhan, Garansi, dan Pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyisihkan cadangan biaya pasca-penjualan (warranty accrual) ke dalam harga jual penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyisihkan cadangan biaya pasca-penjualan (warranty accrual) ke dalam harga jual penuh.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Persentase klaim garansi historis, biaya penggantian unit, ongkos kirim balik, dan dukungan teknisi lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>C_garansi_unit = Prob_klaim × Rata_rata_biaya_per_klaim.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persentase penyisihan garansi = (Total biaya garansi tahunan / Total penjualan) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10.000 pompa terjual, rata-rata 1,5% diklaim dalam masa garansi dengan biaya perbaikan &amp; kirim Rp400.000/unit. C_garansi_unit = 0,015 × 400.000 = Rp6.000/unit wajib masuk biaya penuh. Latihan: Hitung dampaknya jika tingkat klaim turun jadi 0,5%.</p>
  <h4>Batas Cakupan</h4><p>Analisis manajemen biaya kualitas total (CoQ) penuh berada pada Buku 57.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penyisihan harga penuh di Bab 14.B. Sumber: Datar &amp; Rajan (2021), Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan biaya klaim garansi saat menghitung profitabilitas produk baru.</p>
  </details>
  <details>
  <summary><h3>F. Contoh Perhitungan Harga Terkirim Lengkap (Factory-to-Door)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggabungkan seluruh biaya dari bahan mentah di mesin hingga barang tiba di gudang pelanggan beserta margin laba bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan seluruh biaya dari bahan mentah di mesin hingga barang tiba di gudang pelanggan beserta margin laba bersih.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Lembar rangkuman menyeluruh: DM + DL + MHR/FOH + Tooling + Scrap + Pengemasan + SG&amp;A + Garansi + Freight + Margin.</p>
  <h4>Definisi &amp; notasi</h4><p>P_door = (COGM_plus_pack + SG&amp;A + Garansi + Freight) / (1 - Margin_Target).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa porsi persentase masing-masing pos biaya terhadap total harga jual.</p>
  <h4>Contoh &amp; latihan</h4><p>COGM Rp160.000, kemasan Rp12.000, SG&amp;A Rp20.000, garansi Rp6.000, ongkos kirim Rp10.000 → total biaya penuh terkirim Rp208.000. Target margin 20% → Harga jual terkirim = Rp208.000 / 0,80 = Rp260.000/unit. Latihan: Buat diagram batang persentase struktur harga tersebut.</p>
  <h4>Batas Cakupan</h4><p>Belum termasuk pajak pertambahan nilai (PPN).</p>
  <h4>Keterkaitan</h4><p>Gladi resik sebelum studi kasus terpadu penuh di Bab 18. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 1 &amp; Datar &amp; Rajan (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung margin hanya dari COGM sehingga laba bersih tergerus oleh biaya kirim dan garansi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Dari Mesin ke Harga Jual</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh rumus dan prosedur Bab 1–17 pada satu kasus nyata komponen rumah bantalan (bearing housing) baja tuang dan pemesinan CNC.</p>
  <details>
  <summary><h3>A. Profil Produk, Spesifikasi, dan Permintaan Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan seluruh parameter input rekayasa dan komersial untuk kasus rumah bantalan (bearing housing) industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan seluruh parameter input rekayasa dan komersial untuk kasus rumah bantalan (bearing housing) industri.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Bahan baku coran besi kelabu FC250 (W_gross 6,0 kg, W_net 4,8 kg), volume pesanan tahunan 4.000 unit dalam 8 batch (@500 unit/batch), target margin bersih operasi 20%.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_thn = 4.000 unit; Q_batch = 500 unit; N_batch = 8 kali/thn.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekap seluruh parameter input ke dalam satu lembar asumsi terverifikasi sebelum memulai perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Harga bahan baku coran kasar Rp22.000/kg, nilai jual geram Rp4.000/kg, baut &amp; seal beli Rp18.000/unit, waktu setup mesin CNC 120 menit, waktu siklus CNC 10 menit/unit, laju scrap normal 3%. Latihan: Identifikasi parameter mana yang paling berisiko berubah.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus representatif skala industri menengah Indonesia.</p>
  <h4>Keterkaitan</h4><p>Titik awal rangkaian hitung Bab 18.B–E. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 7 &amp; Groover (2019), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung harga tanpa mencatat asumsi ukuran batch dan nilai skrap secara eksplisit.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Bahan Baku, Skrap, dan Komponen Beli</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun rincian biaya bahan langsung bersih termasuk kredit geram dan komponen standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rincian biaya bahan langsung bersih termasuk kredit geram dan komponen standar.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Biaya coran kotor, kredit geram hasil pemesinan CNC, komponen beli (seal + grease fitting + baut), serta biaya cat antikarat.</p>
  <h4>Definisi &amp; notasi</h4><p>DM_net = (W_gross×C_mat) - ((W_gross-W_net)×P_scrap) + C_beli + C_cat.</p>
  <h4>Rumus &amp; prosedur</h4><p>DM_net = (6,0×22.000) - (1,2×4.000) + 18.000 + 7.800.</p>
  <h4>Contoh &amp; latihan</h4><p>Coran kotor Rp132.000 - kredit geram Rp4.800 = Rp127.200 + komponen beli Rp18.000 + cat Rp7.800 = Rp153.000/unit. Latihan: Hitung penghematan DM jika berat coran kotor berhasil diturunkan jadi 5,4 kg.</p>
  <h4>Batas Cakupan</h4><p>Harga cat diasumsikan sudah termasuk faktor overspray.</p>
  <h4>Keterkaitan</h4><p>Memakai metode Bab 2.A–F. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengkredit selisih berat dengan harga beli coran kasar Rp22.000/kg.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan MHR, Tenaga Kerja, Setup, dan Scrap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung biaya konversi penuh dari tarif jam mesin CNC, upah operator, dilusi setup per batch, dan allowance scrap 3%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung biaya konversi penuh dari tarif jam mesin CNC, upah operator, dilusi setup per batch, dan allowance scrap 3%.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup MHR mesin CNC (all-in termasuk operator 1:1) Rp240.000/jam (Rp4.000/mnt), setup 120 mnt/batch, waktu siklus 10 mnt/unit, scrap 3%.</p>
  <h4>Definisi &amp; notasi</h4><p>C_op = MHR × (T_c/60); C_su_unit = (MHR × T_su/60) / Q_batch.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_good = (DM_net + C_op + C_su_unit - s×P_scrap_unit) / (1 - s).</p>
  <h4>Contoh &amp; latihan</h4><p>C_op = 10 × Rp4.000 = Rp40.000; C_su_unit = (120 × Rp4.000)/500 = Rp960. Subtotal sebelum scrap = 153.000 + 40.000 + 960 = Rp193.960. Dengan s=3% dan nilai jual skrap unit Rp19.200 (4,8×4.000): C_good = (193.960 - 576) / 0,97 = Rp199.365/unit. Latihan: Hitung ulang bila Q_batch turun ke 50 unit.</p>
  <h4>Batas Cakupan</h4><p>Perkakas karbida sudah masuk ke dalam komponen MHR variabel Rp240.000/jam.</p>
  <h4>Keterkaitan</h4><p>Memakai metode Bab 3, 5, dan 9. Sumber: Groover (2019), Bab 3 &amp; Datar &amp; Rajan (2021), Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi pembagi (1 - s) saat memasukkan laju scrap 3%.</p>
  </details>
  <details>
  <summary><h3>D. Penetapan Harga Jual, Margin, dan Titik Impas Pesanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan biaya produksi baik (COGM) menjadi harga penawaran resmi serta menghitung BEP lini tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan biaya produksi baik (COGM) menjadi harga penawaran resmi serta menghitung BEP lini tersebut.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Tambahan biaya kemasan Rp8.000, ongkos kirim lokal Rp5.000, alokasi SG&amp;A Rp15.000, penyisihan garansi Rp2.635, dan target margin 20%.</p>
  <h4>Definisi &amp; notasi</h4><p>C_full = C_good + Pack + Freight + SG&amp;A + Garansi; P_jual = C_full / (1 - m_g).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_full = 199.365 + 8.000 + 5.000 + 15.000 + 2.635 = Rp230.000; P_jual = 230.000 / 0,80 = Rp287.500/unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika porsi biaya variabel per unit = Rp180.000 (CM = Rp107.500/unit) dan biaya tetap teralokasi lini = Rp200 jt/thn, maka BEP = 200 jt / 107.500 = 1.861 unit/thn. Pada target 4.000 unit, MOS = 53,5% (sangat sehat). Latihan: Susun harga penawaran untuk target margin 25%.</p>
  <h4>Batas Cakupan</h4><p>Harga belum termasuk PPN keluaran.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 13, 14, dan 17. Sumber: Datar &amp; Rajan (2021), Bab 3 &amp; 12.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan Rp230.000 × 1,20 = Rp276.000 karena keliru menyamakan markup dan margin.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Sensitivitas dan Negosiasi Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan ruang negosiasi harga jual serta langkah efisiensi rekayasa jika pelanggan menawar di bawah harga penawaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan ruang negosiasi harga jual serta langkah efisiensi rekayasa jika pelanggan menawar di bawah harga penawaran.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Skenario pelanggan menawar Rp265.000/unit (-7,8%), opsi trade-off (memperbesar ukuran batch, melonggarkan toleransi minor, atau menggunakan skema amortisasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin_baru = (P_tawar - C_full) / P_tawar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin_baru = (265.000 - 230.000) / 265.000 = 13,2% (masih untung tetapi di bawah target 20%).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kembali ke margin 20% pada harga Rp265.000, C_full harus turun ke Rp212.000 (cost gap Rp18.000). Langkah: optimasi berat coran (hemat Rp11.000), penurunan scrap dari 3% ke 1% (hemat Rp3.800), dan 1 operator pegang 2 CNC (hemat Rp3.500) → total hemat Rp18.300! Latihan: Hitung margin akhir pasca-efisiensi.</p>
  <h4>Batas Cakupan</h4><p>Efisiensi tidak boleh menurunkan kekuatan struktural maupun keandalan seal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan negosiasi komersial dengan rekayasa biaya Bab 16. Sumber: Boothroyd, Dewhurst &amp; Knight (2011), Bab 1 &amp; Datar &amp; Rajan (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyetujui diskon harga tanpa mengimbangi dengan rekayasa penurunan biaya atau perubahan syarat batch.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Tata Kelola Biaya, Audit Tarif, dan Peta Jalan Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum disiplin pembaruan tarif MHR/POHR berkala, pengelolaan sistem data biaya pabrik yang ramping, serta agenda peningkatan margin berkelanjutan.</p>
  <details>
  <summary><h3>A. Siklus Pembaruan Tarif MHR, Upah, dan FOH</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan jadwal pembaruan berkala agar model biaya penawaran tidak menggunakan angka usang yang menggerus laba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan jadwal pembaruan berkala agar model biaya penawaran tidak menggunakan angka usang yang menggerus laba.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Revisi tahunan untuk depresiasi/MHR tetap/gaji, revisi kuartalan untuk listrik/utilitas, dan revisi bulanan/mingguan untuk bahan komoditas logam.</p>
  <h4>Definisi &amp; notasi</h4><p>Drift_tarif = |Tarif_baru - Tarif_lama| / Tarif_lama × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib kalibrasi ulang RFQ template jika harga bahan berubah &gt;5% atau kurs bergerak &gt;3%.</p>
  <h4>Contoh &amp; latihan</h4><p>Bengkel yang memakai tarif listrik dan gaji 2 tahun lalu tanpa pembaruan berpotensi mengutip harga terlalu rendah 10–15% dan merugi tanpa sadar di tengah ramainya pesanan. Latihan: Susun kalender pembaruan tarif biaya pabrik 12 bulan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata kelola teknik produksi, bukan kebijakan akuntansi audit eksternal.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran kontrol biaya dari Bab 4 dan Bab 5. Sumber: Datar &amp; Rajan (2021), Bab 4 &amp; 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perhitungan MHR selesai sekali seumur hidup pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Indikator Kinerja Utama (KPI) Biaya Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih sekumpulan kecil indikator biaya yang relevan dan dapat ditindaklanjuti di lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih sekumpulan kecil indikator biaya yang relevan dan dapat ditindaklanjuti di lantai pabrik.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Biaya konversi per unit, rasio scrap terhadap penjualan, varians estimasi vs aktual RFQ, utilisasi kapasitas praktis, dan hari persediaan (DIO).</p>
  <h4>Definisi &amp; notasi</h4><p>Conversion_Cost_Ratio = (DL + FOH) / Penjualan; Quote_Accuracy = 1 - |ΔBiaya|/Aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau tren bulanan setiap KPI terhadap baseline dan target perbaikan tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Target pabrik presisi: Quote Accuracy ≥92%, laju scrap ≤2%, utilisasi mesin kritis ≥80%, dan DIO bahan baku ≤30 hari. Latihan: Tentukan 3 KPI prioritas untuk pabrik stamping logam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem Balanced Scorecard korporat penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metrik operasi harian dengan laporan laba rugi bulanan. Sumber: Groover (2019), Bab 3 &amp; Datar &amp; Rajan (2021), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melacak puluhan metrik akuntansi rumit tetapi tidak memiliki satu pun metrik scrap atau akurasi quotation.</p>
  </details>
  <details>
  <summary><h3>C. Digitalisasi Data Biaya Tanpa ERP Raksasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun alur pencatatan biaya sederhana namun disiplin bagi pabrik skala kecil hingga menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun alur pencatatan biaya sederhana namun disiplin bagi pabrik skala kecil hingga menengah.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Standarisasi spreadsheet lembar biaya (BOM + Routing + MHR), pencatatan barcode/form digital jam kerja aktual, dan rekonsiliasi mingguan.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur 4 tabel inti: Master Material, Master Mesin (MHR), Routing Produk, dan Log Aktual Job.</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi silang total jam log operator terhadap total absensi &amp; hour-meter mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>UKM permesinan dengan 12 mesin CNC menaikkan margin kotor dari 14% menjadi 22% dalam 6 bulan cukup dengan merapikan 4 tabel master biaya dan melakukan post-mortem setiap job besar selesai. Latihan: Buat skema kolom tabel Master Mesin (MHR).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi perangkat lunak ERP komersial atau pemrograman basis data.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca agar mampu mempraktikkan seluruh isi buku secara mandiri. Sumber: Groover (2019), Bab 25.</p>
  <h4>Kesalahan umum</h4><p>Menunda pencatatan biaya yang rapi hingga perusahaan mampu membeli sistem ERP mahal.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Perangkap Umum dalam Penetapan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum tujuh kesalahan paling sering terjadi yang membuat pabrik sibuk berproduksi namun tetap rugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum tujuh kesalahan paling sering terjadi yang membuat pabrik sibuk berproduksi namun tetap rugi.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup (1) Lupa setup &amp; scrap, (2) Salah markup vs margin, (3) Memakai denominator penuh semu, (4) Mengabaikan biaya modal mesin, (5) Sunk cost fallacy, (6) Mengutip tanpa validitas bahan, (7) Tidak pernah mengecek aktual vs estimasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist pra-kirim penawaran (pre-flight quote audit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi 7 poin wajib sebelum setiap surat penawaran bernilai besar ditandatangani.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit pra-kirim terhadap satu RFQ menemukan bahwa estimasi lupa memasukkan biaya setup 3 jam dan memakai markup 20% bukan margin 20%, menyelamatkan potensi kerugian Rp18 jt per lot. Latihan: Gunakan checklist 7 poin untuk mengaudit satu lembar quotation lama.</p>
  <h4>Batas Cakupan</h4><p>Rangkuman reflektif dari seluruh bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Merangkum `Kesalahan umum` lintas Bab 1–18. Sumber: Datar &amp; Rajan (2021), Bab 2–12 &amp; Boothroyd, Dewhurst &amp; Knight (2011), Bab 1 &amp; 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesibukan mesin 100% otomatis menjamin perusahaan mencetak keuntungan sehat.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Program Reduksi Biaya Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun tahapan prioritas proyek penurunan biaya manufaktur dari dampak tercepat (quick wins) hingga perubahan desain struktural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tahapan prioritas proyek penurunan biaya manufaktur dari dampak tercepat (quick wins) hingga perubahan desain struktural.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Tahap 1 (bulan 1–3): pangkas scrap/rework &amp; rapikan quotation; Tahap 2 (bulan 4–9): optimasi batch, setup, &amp; multi-machine manning; Tahap 3 (bulan 10–18): proyek DFM/DFA &amp; evaluasi investasi mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas berdasarkan matriks Dampak Biaya (Rp/thn) terhadap Kemudahan Implementasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan proyek dari rasio Penghematan / Upaya tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan scrap dari 5% ke 2% dan mengoreksi kesalahan markup pada 5 produk terlaris langsung menaikkan laba 2× lebih cepat daripada menunggu proyek otomasi robotik 18 bulan. Latihan: Petakan 5 ide penghematan biaya ke dalam peta jalan 3 tahap.</p>
  <h4>Batas Cakupan</h4><p>Strategi perubahan organisasi SDM dibahas pada rumpun manajemen terkait.</p>
  <h4>Keterkaitan</h4><p>Memberikan arah implementasi praktis pasca-membaca buku ini. Sumber: Groover (2019), Bab 3 &amp; Kalpakjian &amp; Schmid (2023), Bab 40.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli mesin otomatis mahal sementara pemborosan scrap dan kesalahan harga dasar belum dibereskan.</p>
  </details>
  <details>
  <summary><h3>F. Sintesis dan Batas Lintas Bidang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan posisi buku ini terhadap buku-buku tetangga di bidang Teknik Mesin serta disiplin terkait di luar 12 bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan posisi buku ini terhadap buku-buku tetangga di bidang Teknik Mesin serta disiplin terkait di luar 12 bidang.</p>
  <h4>Poin bahasan</h4><p>Pembahasan mencakup Rekap keterkaitan ke Buku 07 (MRP/scheduling), Buku 09 (studi kasus lintas industri), Buku 57 (Cost of Quality), Matematika Keuangan (NPV/IRR di Bidang 01), serta Akuntansi Keuangan &amp; ERP.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta navigasi bacaan lanjutan bagi insinyur produksi, estimator biaya, dan manajer pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerangka terpadu: Kapasitas → Biaya → Harga → Laba → Reinvestasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah menguasai struktur biaya dan kuotasi pada buku ini, pembaca dapat melanjutkan ke Buku 09 untuk melihat penerapan nyata biaya pada studi kasus otomotif, elektronik, dan mebel. Latihan: Tentukan satu topik lanjutan yang paling relevan dengan peran kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan kembali batas cakupan buku tanpa melanggar wilayah buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi seluruh rangkaian 19 bab Blueprint Buku 08. Sumber: Groover (2019), Bab 1; Datar &amp; Rajan (2021), Bab 1–21; Boothroyd, Dewhurst &amp; Knight (2011), Bab 1–9; Kalpakjian &amp; Schmid (2023), Bab 40.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu buku rekayasa biaya menggantikan seluruh fungsi akuntansi keuangan atau audit pajak.</p>
  </details>
</details>
