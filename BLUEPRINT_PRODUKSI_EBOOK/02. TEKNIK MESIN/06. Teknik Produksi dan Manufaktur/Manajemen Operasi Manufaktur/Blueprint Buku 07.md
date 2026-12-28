<h1>MRP ke Scheduling: Otak Perencanaan Pabrik</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> Perencanaan material: master production schedule (MPS), bill of materials (BOM), dan routing; material requirements planning (MRP) dan lot-sizing; penjadwalan terbatas (finite) versus tak terbatas (infinite); backward versus forward scheduling; aturan prioritas lantai pabrik dan shop floor control; ERP sebagai integrator (pengantar konseptual, tanpa detail implementasi atau pemilihan perangkat lunak); serta contoh perhitungan MRP bertingkat sederhana. TIDAK membahas implementasi ERP penuh dan pemilihan software (di luar cakupan seri ini), tidak membahas kapasitas sebagai subjek utama (milik Buku 02 Teknik Produksi dan Manufaktur), dan tidak membahas manajemen inventori penuh (milik Buku 65 Teknik Produksi dan Manufaktur).</p>

<p><strong>Peta Bab:</strong> 18 bab / 92 subbab / 644 Brief wajib (distribusi subbab per bab: [5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 5, 5]).</p>

<h3>Daftar Pustaka Utama</h3>
<ul>
  <li><strong>[S1]</strong> Ptak, C. A., &amp; Smith, C. (2011). <em>Orlicky's Material Requirements Planning</em> (ed. ke-3). McGraw Hill. ISBN 978-0-07-175563-4.</li>
  <li><strong>[S2]</strong> Jacobs, F. R., Berry, W. L., Whybark, D. C., &amp; Vollmann, T. E. (2011). <em>Manufacturing Planning and Control for Supply Chain Management</em> (ed. ke-6). McGraw Hill. ISBN 978-0-07-175032-5.</li>
  <li><strong>[S3]</strong> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (ed. ke-3). Waveland Press.</li>
  <li><strong>[S4]</strong> ASCM / APICS (2022). <em>ASCM Supply Chain Dictionary</em> (ed. ke-17). APICS, Inc. d/b/a ASCM.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Perencanaan dan Pengendalian Manufaktur (MPC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan MRP dan penjadwalan produksi dalam arsitektur hierarki Manufacturing Planning and Control (MPC) dari rencana strategis hingga lantai pabrik, serta menegaskan batas cakupan terhadap manajemen kapasitas penuh (Buku 02) dan inventori penuh (Buku 65).</p>
  <details>
  <summary><h3>A. Hierarki MPC dari S&amp;OP hingga Eksekusi Lantai Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada hierarki mpc dari s&amp;op hingga eksekusi lantai pabrik dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Memetakan lima tingkat keputusan perencanaan (S&amp;OP, MPS, MRP, penjadwalan rinci, dan eksekusi lantai pabrik) beserta horizon waktu dan tingkat agregasi produknya. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>S&amp;OP menetapkan target keluarga produk bulanan; MPS memecahnya ke SKU mingguan; MRP menghitung kebutuhan komponen per hari/minggu; penjadwalan mengatur urutan kerja per mesin; SFC (shop floor control) memantau progres aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>MPC = Manufacturing Planning and Control; S&amp;OP = Sales and Operations Planning; MPS = Master Production Schedule; MRP = Material Requirements Planning; SFC = Shop Floor Control; horizon H (minggu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) identifikasi unit agregasi (keluarga, SKU, komponen, operasi); (2) tetapkan horizon H dan bucket waktu Δt; (3) tentukan rasio H/Δt untuk jumlah periode perencanaan; (4) verifikasi aliran umpan balik dari SFC ke MPS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik katup industri merencanakan keluarga katup bola 50 mm–150 mm. Horizon MPS H = 12 minggu dengan bucket Δt = 1 minggu menghasilkan 12/1 = 12 periode aktif. Jika pesanan komponen impor memiliki lead time LT = 16 minggu, horizon H wajib diperpanjang minimal 16 minggu agar sinyal pemesanan tidak terpotong. Latihan: Sebuah lini pompa memiliki H = 20 minggu dan Δt = 2 minggu, sementara LT bahan pengecoran = 24 minggu. Hitung jumlah bucket saat ini dan kekurangan horizon. Kunci: 20/2 = 10 bucket aktif; kekurangan horizon = 24 − 20 = 4 minggu (minimal perlu tambah 2 bucket).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik peramalan statistik lanjutan atau negosiasi finansial S&amp;OP; fokus pada keterkaitan hierarki menuju MPS dan MRP.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan struktur bagi seluruh buku; berlanjut ke Subbab 1.B (permintaan bebas vs terikat).</p>
  </details>
  <details>
  <summary><h3>B. Permintaan Bebas versus Permintaan Terikat</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada permintaan bebas versus permintaan terikat dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membedakan permintaan bebas (independent demand) yang diramalkan dan permintaan terikat (dependent demand) yang dihitung secara deterministik dari produk induk. Rujukan utama: [S1] [S4].</p>
  <h4>Poin bahasan</h4><p>Ciri permintaan bebas (produk jadi, suku cadang servis), permintaan terikat (sub-perakitan, baut, pelat, bahan baku), prinsip Orlicky mengapa metode reorder point gagal pada permintaan terikat, serta kasus hibrida (suku cadang layanan).</p>
  <h4>Definisi &amp; notasi</h4><p>D_ind = permintaan bebas (unit/periode); D_dep = permintaan terikat = q × N_induk (unit/periode); q = rasio pemakaian komponen per unit induk; N_induk = jumlah produksi induk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi item: (1) periksa apakah item dijual langsung ke pelanggan; (2) periksa apakah item tercantum pada BOM induk; (3) hitung D_dep = q × N_induk; (4) jika item memiliki kedua jenis permintaan, jumlahkan D_total = D_ind + D_dep sebagai gross requirement.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu unit gearbox memakai q = 4 bantalan bola 6205. Rencana perakitan gearbox minggu ke-5 adalah N_induk = 30 unit, ditambah pesanan suku cadang servis D_ind = 15 bantalan. Maka D_dep = 4 × 30 = 120 bantalan, dan D_total = 120 + 15 = 135 bantalan. Latihan: Satu rangka mesin memerlukan q = 6 baut M12. Jika MPS rangka minggu ke-3 = 25 unit dan penjualan baut eceran = 10 buah, hitung D_dep dan D_total. Kunci: D_dep = 6 × 25 = 150 buah; D_total = 150 + 10 = 160 buah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peramalan permintaan bebas deret waktu ataupun model persediaan statistik EOQ penuh (milik Buku 65).</p>
  <h4>Keterkaitan</h4><p>Memakai konsep hierarki Subbab 1.A; menjadi dasar pemisahan input MPS dan MRP pada Bab 2–4.</p>
  </details>
  <details>
  <summary><h3>C. Lingkungan Manufaktur: MTS, ATO, MTO, dan ETO</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada lingkungan manufaktur: mts, ato, mto, dan eto dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membandingkan posisi titik pemisahan pesanan pelanggan (CODP) dan lokasi penyusunan MPS pada lingkungan Make-to-Stock, Assemble-to-Order, Make-to-Order, dan Engineer-to-Order. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Perbedaan waktu tunggu pelanggan terhadap cumulative lead time (CLT), penempatan MPS pada level produk jadi (MTS), modul (ATO), bahan baku (MTO), atau desain proyek (ETO), serta risiko persediaan usang.</p>
  <h4>Definisi &amp; notasi</h4><p>CODP = Customer Order Decoupling Point; CLT = cumulative lead time (minggu); P:D ratio = rasio waktu tunggu produksi terhadap waktu tunggu pengiriman yang diterima pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Menentukan rezim MRP: hitung rasio P:D = CLT / LT_pelanggan. Jika P:D lebih besar dari 1, perusahaan harus menyimpan stok sebelum CODP (MTS/ATO) agar pengiriman tepat waktu; jika P:D ≤ 1, produksi dapat mengikuti pesanan aktual (MTO).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik kompresor memiliki CLT = 10 minggu dan pelanggan bersedia menunggu LT_pelanggan = 4 minggu. Rasio P:D = 10/4 = 2,5 (lebih besar dari 1), sehingga pabrik harus beralih ke strategi ATO dengan stok modul kompresor. Latihan: Sebuah bengkel fabrikasi tangki memiliki CLT = 3 minggu dan pelanggan menerima LT_pelanggan = 5 minggu. Hitung rasio P:D dan tentukan rezim yang sesuai. Kunci: P:D = 3/5 = 0,6 (≤ 1), sesuai untuk rezim MTO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan safety stock finansial per rezim (milik Buku 65).</p>
  <h4>Keterkaitan</h4><p>Membangun di atas Subbab 1.B; menentukan bentuk MPS pada Bab 2 dan BOM modular pada Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Evolusi MRP, MRP II, hingga ERP sebagai Integrator</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada evolusi mrp, mrp ii, hingga erp sebagai integrator dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menjelaskan evolusi fungsional dari kalkulator kebutuhan material (MRP), perencanaan sumber daya manufaktur tertutup (closed-loop MRP/MRP II), hingga integrasi lintas fungsi ERP. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Keterbatasan MRP generasi awal yang mengabaikan kapasitas, penambahan umpan balik kapasitas pada MRP II, integrasi keuangan, penjualan, pembelian, dan akuntansi biaya dalam ERP, serta posisi penjadwalan APS.</p>
  <h4>Definisi &amp; notasi</h4><p>Closed-loop MRP = MRP dengan verifikasi kapasitas (CRP) dan umpan balik lantai pabrik; ERP = Enterprise Resource Planning; APS = Advanced Planning and Scheduling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kematangan perencanaan pabrik: (1) cek apakah kalkulasi BOM/netting otomatis; (2) cek apakah beban kerja (CRP) diuji sebelum rilis pesanan; (3) cek apakah transaksi gudang, pembelian, dan keuangan terintegrasi satu basis data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik logam memproses 120 order kerja/minggu. Dengan MRP manual tanpa integrasi gudang, rata-rata 18 order tertahan karena selisih stok sistem dan fisik. Rasio keterlambatan material = 18/120 × 100% = 15,0%. Setelah pencatatan ERP real-time memotong selisih menjadi 3 order, rasionya turun ke 3/120 × 100% = 2,5%. Latihan: Dari 80 order kerja bulanan, 12 tertahan akibat keterlambatan informasi pembelian. Jika integrasi ERP menurunkan penahanan ke 2 order, hitung penurunan persentase order tertahan. Kunci: Awal = 15,0%, akhir = 2,5%, penurunan = 12,5 poin persentase.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual ERP saja; tidak membahas pemilihan vendor, implementasi, konfigurasi modul, atau anggaran proyek ERP (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4><p>Merangkum konteks historis sebelum masuk ke prasyarat data Subbab 1.E dan Bab 15 (integrasi ERP).</p>
  </details>
  <details>
  <summary><h3>E. Prasyarat Akurasi Data Master (IRA, BOM, Routing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada prasyarat akurasi data master (ira, bom, routing) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung indeks akurasi catatan persediaan (IRA) dan akurasi BOM serta menilai kelayakan pabrik sebelum menjalankan MRP secara andal. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Dampak kesalahan catatan stok (phantom inventory, negative on-hand), kesalahan kuantitas BOM, dan kesalahan lead time pada MRP; ambang praktik industri IRA ≥ 95% dan akurasi BOM ≥ 98%.</p>
  <h4>Definisi &amp; notasi</h4><p>IRA = Inventory Record Accuracy (%); N_cocok = jumlah item yang hitungan fisik dan sistemnya dalam toleransi; N_total = total item yang diaudit; E_rel = |fisik − sistem| / fisik × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit cycle count: (1) pilih sampel N_total item; (2) hitung fisik tanpa melihat angka sistem; (3) bandingkan selisih terhadap toleransi kelas ABC; (4) hitung IRA = (N_cocok / N_total) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 200 SKU yang dihitung pada cycle count, 184 SKU sesuai toleransi. IRA = (184/200) × 100% = 92,0% (di bawah ambang 95%, sehingga MRP berisiko menghasilkan saran pembelian keliru). Untuk satu item baut, fisik = 980 buah dan sistem = 1.000 buah, sehingga E_rel = |980 − 1.000|/980 × 100% = 2,04%. Latihan: Audit 150 SKU menemukan 144 SKU cocok dalam toleransi. Hitung IRA dan nilai apakah siap menjalankan MRP ketat. Kunci: IRA = (144/150) × 100% = 96,0% (≥ 95%, memenuhi ambang dasar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur audit akuntansi keuangan atau desain perangkat pemindai gudang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutu data bagi seluruh perhitungan MPS (Bab 2), BOM (Bab 3), dan netting MRP (Bab 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Master Production Schedule (MPS) dan Janji Pengiriman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penyusunan Master Production Schedule (MPS) sebagai masukan utama MRP, perhitungan Projected Available Balance (PAB), Available to Promise (ATP), serta pengelolaan time fence agar jadwal tetap stabil.</p>
  <details>
  <summary><h3>A. Peran MPS dan Sumber Permintaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada peran mps dan sumber permintaan dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun baris permintaan kotor MPS dengan menggabungkan ramalan penjualan dan pesanan pelanggan aktual secara benar tanpa penghitungan ganda. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Aturan consume the forecast, perbedaan pesanan di dalam dan di luar horizon permintaan, pemetaan SKU MPS terhadap keluarga produk S&amp;OP, serta penguncian jadwal mingguan.</p>
  <h4>Definisi &amp; notasi</h4><p>F_t = ramalan permintaan periode t (unit); CO_t = pesanan pelanggan aktual periode t (unit); D_eff,t = maks(F_t, CO_t) bila CO_t mengonsumsi F_t; ΣMPS = total produksi terencana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah agregasi permintaan: (1) masukkan F_t dan CO_t per bucket t; (2) di zona yang masih memakai ramalan, ambil nilai terbesar maks(F_t, CO_t); (3) jumlahkan ΣMPS dalam satu bulan dan rekonsiliasi dengan target S&amp;OP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada minggu ke-4, ramalan pompa sentrifugal F_4 = 40 unit dan pesanan aktual CO_4 = 48 unit. Karena pesanan mengonsumsi ramalan, permintaan efektif D_eff,4 = maks(40, 48) = 48 unit (bukan 88 unit). Jika pada minggu ke-5 F_5 = 40 dan CO_5 = 25, maka D_eff,5 = 40 unit. Latihan: Minggu ke-6 memiliki F_6 = 60 unit dan CO_6 = 52 unit; minggu ke-7 memiliki F_7 = 60 unit dan CO_7 = 74 unit. Hitung total D_eff kedua minggu. Kunci: 60 + 74 = 134 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik statistik peramalan F_t (moving average, exponential smoothing).</p>
  <h4>Keterkaitan</h4><p>Menggunakan pemisahan permintaan Bab 1.B; menjadi input langsung tabel MPS Subbab 2.B.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Projected Available Balance (PAB) pada MPS</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada perhitungan projected available balance (pab) pada mps dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung saldo persediaan proyeksi (PAB) minggu demi minggu dan memicu lot MPS tepat ketika saldo turun di bawah batas safety stock. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan rumus PAB sebelum dan sesudah demand time fence (DTF), ukuran lot tetap (FOQ), serta verifikasi agar PAB tidak negatif di seluruh horizon perencanaan.</p>
  <h4>Definisi &amp; notasi</h4><p>PAB_t = Projected Available Balance akhir periode t; PAB_0 = stok awal di tangan; MPS_t = penerimaan jadwal induk periode t; SS = stok pengaman (safety stock); Q = ukuran lot MPS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus rekursif: sebelum DTF, PAB_t = PAB_{t−1} + MPS_t − CO_t; sesudah DTF, PAB_t = PAB_{t−1} + MPS_t − maks(F_t, CO_t). Jika nilai sementara kurang dari SS, jadwalkan MPS_t sebesar kelipatan lot Q hingga PAB_t ≥ SS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Stok awal PAB_0 = 35 unit, SS = 10 unit, lot Q = 50 unit. Pada minggu 1 (di dalam DTF), CO_1 = 20 sehingga PAB_1 = 35 − 20 = 15 unit (≥ 10, tidak perlu MPS). Pada minggu 2 (di luar DTF), F_2 = 30 dan CO_2 = 18 sehingga saldo tanpa MPS = 15 − 30 = −15 unit (di bawah SS). Dipicu MPS_2 = 50 unit, maka PAB_2 = 15 + 50 − 30 = 35 unit. Latihan: Dari PAB_2 = 35, F_3 = 28, CO_3 = 32, SS = 10, Q = 50. Tentukan MPS_3 dan PAB_3. Kunci: 35 − 32 = 3 (kurang dari 10), maka MPS_3 = 50 dan PAB_3 = 35 + 50 − 32 = 53 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi biaya penyimpanan untuk menentukan nilai SS (milik Buku 65).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 2.A; menjadi dasar perhitungan ATP pada Subbab 2.C.</p>
  </details>
  <details>
  <summary><h3>C. Available to Promise (ATP) Diskrit dan Kumulatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada available to promise (atp) diskrit dan kumulatif dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung nilai ATP diskrit dan kumulatif agar tim penjualan dapat menjanjikan tanggal pengiriman yang akurat tanpa merusak komitmen pesanan lain. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Perhitungan ATP periode pertama (stok awal + MPS_1 dikurangi pesanan hingga sebelum MPS berikutnya), ATP periode dengan MPS baru, serta ATP kumulatif yang tidak boleh negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>ATP_1 = PAB_0 + MPS_1 − ΣCO (sampai periode sebelum MPS berikutnya); ATP_t = MPS_t − ΣCO (sejak periode t sampai sebelum MPS berikutnya); ATP_kum,t = ATP_kum,t−1 + ATP_t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ATP: (1) tandai seluruh periode t yang memiliki MPS_t lebih besar dari 0 (plus periode 1); (2) jumlahkan CO dari periode tersebut hingga tepat sebelum MPS berikutnya; (3) kurangkan dari stok tersedia/MPS untuk memperoleh ATP diskrit; (4) jumlahkan berurutan untuk ATP kumulatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PAB_0 = 20, MPS_1 = 50, MPS_4 = 60. Pesanan CO_1 = 25, CO_2 = 15, CO_3 = 18, CO_4 = 20, CO_5 = 10. Maka ATP_1 = 20 + 50 − (25+15+18) = 12 unit; ATP_4 = 60 − (20+10) = 30 unit; ATP kumulatif minggu 4 = 12 + 30 = 42 unit. Latihan: Jika ada permintaan baru 15 unit untuk pengiriman minggu 2, apakah dapat dipenuhi tanpa menggeser MPS? Kunci: Tidak, karena ATP_1 hanya 12 unit (kurang 3 unit); pesanan penuh dapat dijanjikan paling cepat minggu 4 dari ATP kumulatif 42 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan harga jual dinamis atau klausul penalti keterlambatan kontrak.</p>
  <h4>Keterkaitan</h4><p>Memakai tabel PAB Subbab 2.B; mengendalikan batas janji pelanggan sebelum zona beku pada Subbab 2.D.</p>
  </details>
  <details>
  <summary><h3>D. Time Fence (DTF dan PTF) dan Pengendalian Nervousness</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada time fence (dtf dan ptf) dan pengendalian nervousness dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menetapkan zona beku (frozen), zona berlumpur (slushy), dan zona cair (liquid) menggunakan demand time fence dan planning time fence untuk menekan nervousness jadwal. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Definisi DTF (biasanya sama dengan waktu perakitan akhir), PTF (biasanya sama dengan CLT), prosedur persetujuan perubahan di setiap zona, serta pengukuran indeks stabilitas MPS.</p>
  <h4>Definisi &amp; notasi</h4><p>DTF = Demand Time Fence (minggu); PTF = Planning Time Fence (minggu); S_MPS = tingkat stabilitas jadwal (%) = (1 − perubahan volume / total volume MPS) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penetapan pagar waktu: (1) hitung waktu perakitan akhir untuk DTF; (2) hitung jalur terpanjang BOM untuk PTF; (3) tetapkan otoritas persetujuan: di dalam DTF butuh direktur operasi, antara DTF–PTF butuh manajer PPIC, di luar PTF otomatis oleh perencana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik motor listrik memiliki total MPS 400 unit selama 4 minggu. Dalam revisi mingguan, 24 unit mengalami perubahan jumlah atau tanggal di zona slushy. Indeks stabilitas S_MPS = (1 − 24/400) × 100% = 94,0%. Latihan: Total MPS 500 unit; perubahan di dalam horizon 4 minggu sebanyak 40 unit. Hitung S_MPS. Kunci: (1 − 40/500) × 100% = 92,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma damping otomatis pada perangkat lunak APS komersial.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 2.C; mengantisipasi isu system nervousness pada Bab 12.</p>
  </details>
  <details>
  <summary><h3>E. Rough-Cut Capacity Planning (RCCP) sebagai Cek Kelayakan Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada rough-cut capacity planning (rccp) sebagai cek kelayakan awal dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung beban sumber daya kritis dari MPS menggunakan bill of resources sederhana untuk memastikan MPS realistis sebelum dilepas ke MRP. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Identifikasi work center leher botol, perhitungan jam mesin terbeban versus kapasitas efektif, deteksi overload pada horizon MPS, serta opsi penyeimbangan awal (lembur, subkontrak, geser lot).</p>
  <h4>Definisi &amp; notasi</h4><p>L_t = beban jam mesin periode t (jam) = Σ(MPS_i,t × t_i); K_eff = kapasitas efektif tersedia (jam/periode); U_t = tingkat utilisasi (%) = (L_t / K_eff) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah RCCP: (1) kalikan rencana MPS setiap produk dengan jam kerja di stasiun kritis; (2) jumlahkan per periode t; (3) bandingkan L_t terhadap K_eff; (4) jika U_t lebih besar dari 100%, MPS dinyatakan tidak layak dan harus direvisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Stasiun bubut CNC memiliki kapasitas efektif K_eff = 160 jam/minggu. Produk A (MPS = 40 unit, t_A = 2,2 jam/unit) dan Produk B (MPS = 35 unit, t_B = 2,4 jam/unit). Beban total L = 40(2,2) + 35(2,4) = 88 + 84 = 172 jam. Utilisasi U = (172/160) × 100% = 107,5% (overload 12 jam). Latihan: Jika K_eff dinaikkan lewat lembur menjadi 180 jam/minggu, hitung utilisasi baru. Kunci: (172/180) × 100% = 95,6% (layak).</p>
  <h4>Batas Cakupan</h4><p>Cek awal kelayakan MPS saja; analisis kapasitas rinci dan penyeimbangan lintasan penuh adalah cakupan Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus MPS sebelum masuk ke struktur BOM (Bab 3) dan ledakan MRP (Bab 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Bill of Materials (BOM) dan Low-Level Coding</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas arsitektur data produk berupa BOM tunggal dan bertingkat, low-level coding, phantom BOM, modul opsi, serta rekonsiliasi engineering BOM (EBOM) ke manufacturing BOM (MBOM).</p>
  <details>
  <summary><h3>A. Struktur BOM Single-Level dan Indented Multi-Level</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada struktur bom single-level dan indented multi-level dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun pohon produk (product structure tree) bertingkat dan menerjemahkannya ke format indented BOM lengkap dengan rasio pemakaian dan faktor scrap. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan level 0 (produk jadi), level 1 (sub-perakitan), level 2–n (komponen dan bahan baku); format single-level vs indented vs summarized BOM; dampak pemakaian per induk terhadap kebutuhan total.</p>
  <h4>Definisi &amp; notasi</h4><p>q_{i,j} = kuantitas komponen j per 1 unit induk i; s_j = faktor scrap komponen j (desimal); Q_req = N_induk × q_{i,j} / (1 − s_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ledakan pohon produk: (1) gambar level 0 di puncak; (2) cantumkan seluruh anak level 1 beserta q_{0,1}; (3) ulangi hingga bahan baku terbawah; (4) untuk menghitung kebutuhan bruto termasuk scrap, bagi dengan (1 − s_j).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meja kerja (level 0) membutuhkan 1 rangka atas (level 1); setiap rangka membutuhkan 4 kaki baja (level 2). Untuk membuat 50 meja, kebutuhan kaki = 50 × 1 × 4 = 200 batang. Jika proses potong kaki memiliki scrap s = 4% (0,04), kebutuhan bahan baku = 200 / (1 − 0,04) = 208,33 dibulatkan ke atas menjadi 209 batang. Latihan: 1 pompa memakai 2 segel mekanis, dan scrap pemasangan segel = 5%. Hitung kebutuhan segel untuk 80 pompa. Kunci: (80 × 2) / 0,95 = 168,42 → 169 segel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen perubahan desain CAD/PDM rinci di tingkat geometri.</p>
  <h4>Keterkaitan</h4><p>Meneruskan hasil MPS Bab 2; menjadi fondasi perhitungan LLC pada Subbab 3.B.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Low-Level Coding (LLC) dalam Ledakan MRP</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada aturan low-level coding (llc) dalam ledakan mrp dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menentukan kode level terendah (LLC) setiap komponen yang muncul pada beberapa tingkat pohon produk agar proses netting MRP hanya dijalankan sekali secara akurat. Rujukan utama: [S1] [S4].</p>
  <h4>Poin bahasan</h4><p>Mengapa MRP gagal jika komponen diproses dua kali di level berbeda (double netting atau stok awal terpakai ulang); algoritma penetapan LLC terbesar bagi item yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>LLC(j) = nilai maksimum dari seluruh nomor level kemunculan item j pada seluruh pohon produk aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur LLC: (1) daftar semua kemunculan item j di seluruh BOM aktif; (2) catat level masing-masing kemunculan (produk jadi = 0); (3) tetapkan LLC(j) = maks(level kemunculan); (4) proses MRP berurutan dari LLC = 0 ke LLC terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baut M8 muncul di produk jadi A pada level 1 (qty 4) dan di dalam sub-perakitan C (anak dari A) pada level 2 (qty 6). Maka LLC(M8) = maks(1, 2) = 2. Jika A dibuat 10 unit dan C dibuat 10 unit, MRP menunda netting M8 hingga level 2 sehingga gross requirement = 10(4) + 10(6) = 100 baut secara sekaligus. Latihan: Pelat pengunci muncul di level 1 (qty 2), level 2 (qty 3), dan level 3 (qty 1). Tentukan LLC dan total kebutuhan jika setiap induk butuh 20 unit. Kunci: LLC = 3; total = 20 × (2 + 3 + 1) = 120 buah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur basis data graf atau optimasi kueri SQL untuk penelusuran BOM.</p>
  <h4>Keterkaitan</h4><p>Wajib dipahami sebelum algoritma ledakan bertingkat pada Bab 4.B.</p>
  </details>
  <details>
  <summary><h3>C. Phantom BOM dan Sub-perakitan Transient</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada phantom bom dan sub-perakitan transient dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menerapkan kode phantom BOM untuk sub-perakitan sementara yang tidak pernah masuk gudang sehingga menyederhanakan perintah kerja tanpa memutus akurasi kebutuhan bahan. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Ciri item phantom (lead time = 0, stok normal = 0, tidak diberi work order terpisah), kapan phantom boleh dipakai (kit perakitan, penyederhanan struktur), dan kapan harus tetap menjadi item riil.</p>
  <h4>Definisi &amp; notasi</h4><p>LT_phantom = 0 periode; N_anak = N_induk × q_phantom × q_anak; bila masih ada sisa stok phantom di lantai S_ph lebih besar dari 0, MRP tetap menguranginya dulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemrosesan phantom: (1) kurangi kebutuhan kotor dengan sisa stok phantom yang ada; (2) langsung teruskan sisa kebutuhan ke level anak tanpa membuat planned order untuk phantom; (3) nolkan waktu tunggu phantom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan rumah bantalan (phantom) berisi 2 bantalan dan 1 sil oli. Stok phantom di lantai = 3 set. Untuk 25 unit induk, kebutuhan kotor phantom = 25 set; kebutuhan bersih = 25 − 3 = 22 set. Sistem langsung meminta 22 × 2 = 44 bantalan dan 22 × 1 = 22 sil tanpa menerbitkan WO rumah bantalan. Latihan: Phantom kit baut terdiri atas 4 mur dan 4 ring. Jika induk = 40 unit dan sisa stok phantom = 5 kit, hitung kebutuhan mur dan ring. Kunci: Net phantom = 35 kit; mur = 140 buah, ring = 140 buah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencatatan akuntansi biaya WIP per stasiun (milik Buku 08).</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 3.A; digunakan pada perencanaan produk varian di Subbab 3.D.</p>
  </details>
  <details>
  <summary><h3>D. Modular, Planning, dan Super BOM untuk Produk Varian</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada modular, planning, dan super bom untuk produk varian dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Merancang planning BOM dengan persentase pilihan opsi untuk memangkas jumlah kombinasi SKU di MPS pada lingkungan Assemble-to-Order (ATO). Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Ledakan kombinatorial SKU saat varian opsi berjumlah banyak; penggunaan percentage planning bill; perhitungan kebutuhan modul opsi berdasarkan proporsi historis ditambah buffer over-planning.</p>
  <h4>Definisi &amp; notasi</h4><p>N_opsi = MPS_keluarga × p_opsi × (1 + b_over); p_opsi = proporsi historis pemilihan opsi; b_over = faktor penyangga opsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur super BOM: (1) pisahkan modul umum (100%) dari modul opsi; (2) estimasi p_opsi tiap varian dari data penjualan historis; (3) hitung jumlah perencanaan tiap modul = MPS × p_opsi; (4) tambahkan buffer kecil pada opsi yang berisiko lonjakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin generator 20 kVA memiliki 2 jenis panel (manual 60%, otomatis 40%), 3 jenis tangki, dan 2 jenis kanopi = 2 × 3 × 2 = 12 SKU jadi. Dengan planning BOM, MPS hanya mengelola 1 keluarga (100 unit/bulan) plus opsi. Untuk panel otomatis dengan buffer b_over = 5%, kebutuhan = 100 × 0,40 × 1,05 = 42 panel. Latihan: Jika suatu produk punya 3 warna, 4 ukuran motor, dan 2 jenis roda, berapa kombinasi SKU penuh? Jika MPS = 200 unit dan warna merah dipilih 35% (tanpa buffer), berapa modul merah direncanakan? Kunci: 3 × 4 × 2 = 24 SKU; modul merah = 70 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peramalan probabilitas bauran pasar lanjut atau konfigurator CPQ perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan rezim ATO Bab 1.C dengan MPS Bab 2 dan BOM Subbab 3.A.</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi EBOM ke MBOM dan Pengendalian Revisi (ECO)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada rekonsiliasi ebom ke mbom dan pengendalian revisi (eco) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyelaraskan Engineering BOM (EBOM) hasil desain dengan Manufacturing BOM (MBOM) lantai pabrik melalui tanggal efektif (effectivity date) dan Engineering Change Order (ECO). Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan sudut pandang EBOM (berdasarkan fungsi desain) vs MBOM (berdasarkan urutan perakitan dan pengadaan), jenis efektivitas perubahan (berdasarkan tanggal atau nomor seri), serta pembersihan stok komponen lama.</p>
  <h4>Definisi &amp; notasi</h4><p>T_eff = tanggal efektif berlakunya revisi baru; S_lama = sisa stok komponen revisi lama; W_habis = S_lama / laju pemakaian mingguan (minggu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah eksekusi ECO: (1) identifikasi semua induk yang terdampak lewat where-used list; (2) hitung minggu habis stok lama W_habis = S_lama / d_mingguan; (3) tetapkan T_eff agar stok lama tidak menjadi usang (kecuali isu keselamatan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Komponen braket revisi A masih tersisa S_lama = 180 buah di gudang dan terpakai rata-rata d = 45 buah/minggu. Waktu habis stok lama W_habis = 180 / 45 = 4 minggu. Jika revisi B bukan perbaikan keselamatan, T_eff dijadwalkan mulai minggu ke-5. Latihan: Sisa stok katup lama = 240 unit, laju pemakaian = 60 unit/minggu, dan ada stok dalam pesanan terbuka 120 unit yang tidak bisa dibatalkan. Berapa minggu hingga habis total? Kunci: (240 + 120) / 60 = 6 minggu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian desain produk atau standar manajemen dokumen ISO 9001 rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola BOM sebelum masuk ke pembahasan Routing pada Subbab 3.F.</p>
  </details>
  <details>
  <summary><h3>F. Routing, Work Center, dan Standar Waktu Operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada routing, work center, dan standar waktu operasi dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun data routing operasi lengkap dengan waktu setup, waktu proses per unit, waktu antre, dan waktu pindah untuk menjembatani MRP dengan penjadwalan. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Peran BOM (apa dan berapa) versus Routing (di mana, urutan, dan berapa lama); komponen lead time manufaktur; hubungan waktu proses standar terhadap efisiensi dan utilisasi stasiun.</p>
  <h4>Definisi &amp; notasi</h4><p>T_op = t_setup + (Q × t_run) (menit); LT_mfg = t_antre + t_setup + (Q × t_run) + t_tunggu + t_pindah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung waktu operasi: (1) jumlahkan waktu setup t_setup dan waktu lari total Q × t_run; (2) bagi dengan faktor efisiensi operator e jika diketahui; (3) tambahkan waktu antre dan pindah untuk estimasi lead time manufaktur per batch Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Operasi milling pelat memerlukan t_setup = 45 menit, t_run = 6 menit/unit, ukuran batch Q = 30 unit, t_antre = 120 menit, dan t_pindah = 15 menit. Maka T_op = 45 + (30 × 6) = 225 menit (3,75 jam). Total lead time stasiun = 120 + 225 + 15 = 360 menit (6 jam). Latihan: Operasi bubut Q = 40 unit, t_setup = 30 menit, t_run = 4 menit/unit, efisiensi operator e = 0,80. Hitung jam kerja efektif aktual operasi tersebut. Kunci: (30 + 160) / 0,80 = 237,5 menit = 3,96 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik time study stopwatch atau MTM (Methods-Time Measurement) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3; menjadi input waktu tunggu bagi MRP (Bab 4) dan beban stasiun penjadwalan (Bab 6–8).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Mekanisme Inti Material Requirements Planning (MRP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jantung komputasi MRP: tabel record standar, aturan netting gross-to-net, offsetting lead time, pelepasan pesanan terencana, hingga penanganan action message dan pegging.</p>
  <details>
  <summary><h3>A. Anatomi Tabel MRP Standar dan Enam Baris Utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada anatomi tabel mrp standar dan enam baris utama dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membaca dan menyusun enam baris wajib tabel MRP (GR, SR, POH, NR, PORec, POR) untuk satu item komponen secara konsisten. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Arti masing-masing baris: Gross Requirements (kebutuhan kotor), Scheduled Receipts (penerimaan terjadwal terbuka), Projected On-Hand (stok proyeksi akhir periode), Net Requirements (kebutuhan bersih), Planned Order Receipts (penerimaan pesanan terencana), dan Planned Order Releases (pelepasan pesanan terencana).</p>
  <h4>Definisi &amp; notasi</h4><p>POH_t = POH_{t−1} + SR_t − GR_t (bila ≥ SS); NR_t = GR_t − SR_t − POH_{t−1} + SS (bila positif); POR_t = PORec_{t+LT}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pengisian kolom t = 1..H: (1) catat POH_0 awal dan SS; (2) hitung stok sementara = POH_{t−1} + SR_t − GR_t; (3) jika kurang dari SS, hitung NR_t = SS − stok sementara; (4) terbitkan PORec_t sesuai aturan lot; (5) hitung ulang POH_t = stok sementara + PORec_t; (6) geser mundur PORec_t sejauh LT periode ke baris POR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Item poros baja punya POH_0 = 25, SS = 5, LT = 2 minggu, lot-for-lot (L4L). Pada minggu 1: GR_1 = 15, SR_1 = 0 → POH_1 = 25 − 15 = 10 (≥ 5). Pada minggu 2: GR_2 = 20, SR_2 = 0 → stok sementara = 10 − 20 = −10 (kurang dari 5), maka NR_2 = 5 − (−10) = 15, PORec_2 = 15, POH_2 = 5, dan POR pada minggu 2−2 = minggu 0 (segera/past due) sebesar 15. Latihan: Lanjutkan minggu 3 dengan GR_3 = 18 dan SR_3 = 10. Hitung NR_3, PORec_3, POH_3, dan kapan POR dilepas. Kunci: Stok sementara = 5 + 10 − 18 = −3; NR_3 = 5 − (−3) = 8; PORec_3 = 8; POH_3 = 5; POR minggu 1 = 8.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu item; ledakan induk-ke-anak dibahas pada Subbab 4.B.</p>
  <h4>Keterkaitan</h4><p>Memakai input MPS Bab 2 dan prasyarat IRA Bab 1.E; berlanjut ke ledakan bertingkat Subbab 4.B.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma Ledakan Bertingkat (Gross-to-Net Explosion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada algoritma ledakan bertingkat (gross-to-net explosion) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menjalankan perhitungan MRP bertingkat dari level 0 menuju level terbawah dengan menghubungkan baris POR induk menjadi baris GR anak. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa baris Planned Order Releases (POR) induk—bukan GR atau PORec induk—yang diteruskan ke GR anak; konversi rasio pemakaian q; penanganan item yang punya beberapa induk sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>GR_anak,t = Σ_i (POR_induk_i,t × q_{i,anak}) + D_ind,anak,t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ledakan level-by-level: (1) urutkan seluruh item berdasarkan LLC naik (0, 1, 2, ...); (2) selesaikan netting dan offsetting seluruh item pada level k; (3) kalikan POR level k dengan q_{i,j} untuk mengisi GR level k+1 pada kolom periode t yang sama; (4) lanjutkan sampai level terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda gigi induk (LLC 0) melepaskan POR = 40 unit pada minggu 2 dan 60 unit pada minggu 4. Setiap roda gigi memakai 2 pen pasak (LLC 1). Maka GR pen pasak = 80 pada minggu 2 dan 120 pada minggu 4. Jika ada tambahan pesanan servis 10 pen pada minggu 2, GR minggu 2 menjadi 80 + 10 = 90 pen. Latihan: Induk A melepas POR = 25 (minggu 1) dengan q = 3 baut; Induk B melepas POR = 15 (minggu 1) dengan q = 4 baut. Hitung GR baut minggu 1. Kunci: 25(3) + 15(4) = 75 + 60 = 135 baut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembulatan otomatis yield di perangkat lunak tertentu.</p>
  <h4>Keterkaitan</h4><p>Menggunakan LLC Bab 3.B dan mekanisme tabel tunggal Subbab 4.A.</p>
  </details>
  <details>
  <summary><h3>C. Lead Time Offsetting dan Komponen Waktu Tunggu</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada lead time offsetting dan komponen waktu tunggu dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menggeser waktu pelepasan pesanan (POR) mundur sejauh lead time total serta memecah lead time menjadi komponen pengadaan, produksi, dan inspeksi. Rujukan utama: [S1] [S3].</p>
  <h4>Poin bahasan</h4><p>Perbedaan lead time pembelian (po, kirim, terima, inspeksi) dan manufaktur (antre, setup, run, pindah); konsep safety lead time (SLT) untuk item berisiko keterlambatan pengiriman.</p>
  <h4>Definisi &amp; notasi</h4><p>t_POR = t_PORec − (LT + SLT); bila t_POR kurang dari periode 1, pesanan dikategorikan past due (tindakan darurat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah offsetting: (1) hitung total hari kerja dari komponen LT; (2) bulatkan ke atas ke satuan bucket MRP (misalnya 1 minggu = 5 hari kerja); (3) tambahkan SLT jika variabilitas pemasok tinggi; (4) kurangkan dari minggu kebutuhan PORec.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengecoran aluminium memiliki waktu proses pemasok 12 hari kerja, pengiriman 4 hari kerja, dan inspeksi masuk 2 hari kerja. Total LT = 18 hari kerja = 18/5 = 3,6 minggu → dibulatkan ke 4 minggu. Jika PORec jatuh di minggu 9, maka POR = minggu 9 − 4 = minggu 5. Latihan: Jika pemasok tersebut sering terlambat sehingga ditambah SLT = 1 minggu dan PORec dibutuhkan minggu 7, kapan POR dilepas? Kunci: 7 − (4 + 1) = minggu 2.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan waktu tunggu tetap di MRP dasar; penyesuaian beban dinamis dibahas pada Bab 6–8.</p>
  <h4>Keterkaitan</h4><p>Memakai struktur routing Bab 3.F; berhubungan erat dengan ukuran lot Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Scheduled Receipts (SR), Order Terbuka, dan Pegging</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada scheduled receipts (sr), order terbuka, dan pegging dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membedakan pesanan terbuka (SR) dari rencana sistem (PORec) serta menggunakan pegging dua arah untuk melacak sumber kebutuhan saat terjadi gangguan bahan. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa SR sudah merupakan komitmen pabrik/pemasok (tidak digeser otomatis); single-level vs full pegging; pemecahan masalah kekurangan komponen dengan melacak pesanan pelanggan terdampak.</p>
  <h4>Definisi &amp; notasi</h4><p>R_dampak = jumlah unit induk yang terdampak keterlambatan komponen = ΔS_komp / q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pegging saat komponen kurang: (1) identifikasi nomor PO/WO yang terlambat dan jumlah ΔS_komp; (2) jalankan telusur where-used/pegging ke induk; (3) tentukan order pelanggan mana yang berisiko terlambat; (4) ajukan prioritas ulang atau pengiriman parsial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah PO pasokan motor servo terlambat 2 minggu sehingga stok minggu ke-4 turun sebesar ΔS_komp = 12 unit. Setiap mesin pengemas membutuhkan q = 2 motor servo. Jumlah mesin induk yang terdampak = 12 / 2 = 6 unit mesin. Latihan: Keterlambatan pasokan 30 buah bantalan mengganggu perakitan kipas industri yang masing-masing memakai 3 bantalan. Berapa unit kipas yang tertahan? Kunci: 30 / 3 = 10 unit kipas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi hukum kontrak pemasok akibat force majeure.</p>
  <h4>Keterkaitan</h4><p>Mendukung eksekusi pengendalian jadwal dan manajemen pengecualian pada Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Pesan Pengecualian (Action Messages) pada MRP</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada pesan pengecualian (action messages) pada mrp dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menafsirkan lima pesan pengecualian utama MRP (Release, Expedite, De-expedite, Cancel, Increase/Decrease Qty) agar perencana fokus pada penyimpangan kritis. Rujukan utama: [S1] [S4].</p>
  <h4>Poin bahasan</h4><p>Prinsip management by exception; pemicu pesan Expedite (SR datang terlambat dibanding tanggal butuh), De-expedite (SR datang terlalu cepat sehingga menumpuk stok), dan Cancel (kebutuhan hilang).</p>
  <h4>Definisi &amp; notasi</h4><p>Δt = t_SR − t_butuh; bila Δt lebih besar dari 0 → Expedite; bila Δt kurang dari 0 → De-expedite; bila Δt = 0 → tepat waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan triase harian perencana: (1) selesaikan seluruh pesan Past Due / Expedite terlebih dahulu; (2) verifikasi kelayakan kapasitas pesan Release minggu berjalan; (3) tinjau pesan Cancel dan De-expedite untuk mencegah penumpukan modal kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PO nomor 412 berisi 100 unit flensa dijadwalkan tiba (t_SR) minggu ke-6, namun kebutuhan bersih akibat lonjakan pesanan bergeser menjadi minggu ke-4 (t_butuh). Maka Δt = 6 − 4 = +2 minggu → sistem mengeluarkan pesan Expedite 2 minggu. Latihan: PO nomor 509 berisi 50 poros dijadwalkan tiba minggu ke-3, tetapi pesanan pelanggan diundur sehingga baru dibutuhkan minggu ke-6. Hitung Δt dan tentukan pesan MRP. Kunci: Δt = 3 − 6 = −3 minggu → pesan De-expedite 3 minggu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas otomasi workflow e-mail/EDI pada ERP tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4; mempersiapkan transisi ke aturan ukuran lot pada Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teknik Lot-Sizing pada MRP</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemilihan ukuran lot pemesanan (L4L, FOQ, POQ, Silver-Meal) serta trade-off antara biaya setup/pesan dan biaya simpan di lingkungan MRP.</p>
  <details>
  <summary><h3>A. Lot-for-Lot (L4L) dan Fixed Order Quantity (FOQ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada lot-for-lot (l4l) dan fixed order quantity (foq) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung jadwal penerimaan pesanan serta total biaya gabungan setup dan simpan untuk metode L4L dan FOQ. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Kelebihan L4L (nol stok berlebih, ideal untuk item bernilai tinggi atau mahal disimpan) dan keterbatasan biaya setup tinggi; aturan kelipatan FOQ untuk kemasan standar pemasok atau beban mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>TC = Σ(n_setup × S) + Σ(POH_t × h); S = biaya pesan/setup per lot (Rp); h = biaya simpan per unit per periode (Rp/unit·minggu); Q = ukuran lot tetap FOQ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) susun tabel NR selama horizon H; (2) terapkan PORec = NR (untuk L4L) atau kelipatan terkecil Q ≥ NR (untuk FOQ); (3) hitung jumlah setup dan total unit-minggu POH; (4) jumlahkan TC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kebutuhan bersih 4 minggu berturut-turut: [20, 35, 15, 30] unit. S = Rp200.000/setup, h = Rp2.000/unit·minggu. Metode L4L: 4 setup, POH = 0 → TC = 4(200.000) + 0 = Rp800.000. Jika FOQ = 50 unit: minggu 1 pesan 50 (sisa 30), minggu 2 pesan 50 (sisa 45), minggu 3 sisa 30, minggu 4 sisa 0 → 2 setup, total POH = 30+45+30+0 = 105 unit·minggu → TC = 2(200.000) + 105(2.000) = Rp610.000. Latihan: Jika FOQ dinaikkan menjadi 100 unit (pesan di minggu 1 saja), hitung total POH dan TC. Kunci: POH = [80, 45, 30, 0], total = 155 unit·minggu; TC = 200.000 + 310.000 = Rp510.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi EOQ kontinu dengan permintaan konstan penuh (milik Buku 65).</p>
  <h4>Keterkaitan</h4><p>Memakai baris NR dari Bab 4.A; dibandingkan dengan POQ pada Subbab 5.B.</p>
  </details>
  <details>
  <summary><h3>B. Period Order Quantity (POQ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada period order quantity (poq) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menentukan interval pemesanan tetap P periode dengan metode POQ berdasarkan rasio permintaan rata-rata terhadap EOQ. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Mengapa POQ lebih luwes daripada FOQ pada permintaan berfluktuasi karena ukuran lot berubah mengikuti kebutuhan aktual dalam P periode; pembulatan P ke bilangan bulat ≥ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>EOQ = akar(2 × D_tahunan × S / H_tahunan); P = bulat(EOQ / d_periode); PORec_t = Σ_{k=0}^{P−1} NR_{t+k}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah POQ: (1) hitung rata-rata kebutuhan per periode d_periode; (2) hitung EOQ sebagai referensi siklus; (3) tentukan interval P = bulat(EOQ / d_periode); (4) setiap kali NR positif, gabungkan kebutuhan P periode ke depan ke dalam satu lot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rata-rata kebutuhan d = 25 unit/minggu (D = 1.300/tahun), S = Rp200.000, h = Rp2.000/unit·minggu (H = Rp104.000/tahun). EOQ = akar(2 × 1.300 × 200.000 / 104.000) = akar(5.000) = 70,7 unit. P = bulat(70,7 / 25) = bulat(2,83) = 3 minggu. Untuk NR [20, 35, 15, 30], lot 1 (minggu 1–3) = 70 unit, lot 2 (minggu 4) = 30 unit. Latihan: Jika NR = [10, 20, 40, 25, 15, 30] dan P = 2 minggu, tentukan ukuran masing-masing lot. Kunci: Lot minggu 1 = 30, lot minggu 3 = 65, lot minggu 5 = 45.</p>
  <h4>Batas Cakupan</h4><p>Asumsi biaya simpan h linear terhadap unit akhir periode.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 5.A; dibandingkan dengan heuristik biaya dinamis pada Subbab 5.C.</p>
  </details>
  <details>
  <summary><h3>C. Heuristik Silver-Meal (Minimum Biaya per Periode)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada heuristik silver-meal (minimum biaya per periode) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menjalankan algoritma heuristik Silver-Meal untuk memilih jumlah periode cakupan lot T yang meminimalkan rata-rata biaya total per periode. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Prinsip menghentikan penambahan periode begitu biaya total per periode C(T) mulai naik; keunggulan Silver-Meal terhadap EOQ ketika permintaan sangat tidak merata (lumpy demand).</p>
  <h4>Definisi &amp; notasi</h4><p>C(T) = [S + h × Σ_{k=1}^{T} (k − 1) × NR_{t+k−1}] / T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah Silver-Meal: (1) mulai T = 1: C(1) = S; (2) tambah periode T = 2, hitung C(2); (3) teruskan selama C(T) ≤ C(T−1); (4) berhenti saat C(T) lebih besar dari C(T−1) dan tetapkan lot meliputi T−1 periode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: NR = [10, 25, 40, 15], S = Rp150.000, h = Rp2.000. Mulai t = 1: C(1) = 150.000/1 = Rp150.000. C(2) = (150.000 + 25×1×2.000)/2 = 200.000/2 = Rp100.000 (turun). C(3) = (200.000 + 40×2×2.000)/3 = 360.000/3 = Rp120.000 (naik). Maka lot 1 mencakup 2 periode: Q_1 = 10 + 25 = 35 unit. Latihan: Lanjutkan dari t = 3 untuk sisa [40, 15] dengan S dan h yang sama. Kunci: C(1) = Rp150.000; C(2) = (150.000 + 15×2.000)/2 = Rp90.000 (turun), jadi lot 2 = 40 + 15 = 55 unit.</p>
  <h4>Batas Cakupan</h4><p>Silver-Meal adalah heuristik lokal sehingga tidak selalu menjamin optimum global.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan solusi lebih hemat pada permintaan berfluktuasi dibandingkan POQ Subbab 5.B.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Kinerja L4L, FOQ, POQ, dan Silver-Meal</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada perbandingan kinerja l4l, foq, poq, dan silver-meal dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun matriks evaluasi biaya, rata-rata stok, jumlah setup, dan kemudahan operasional antar-empat aturan lot-sizing. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Dampak variabilitas koefisien variasi permintaan (CV) terhadap performa lot-sizing; aturan praktis bahwa item A bernilai tinggi cocok L4L, item B cocok Silver-Meal/POQ, item C cocok FOQ.</p>
  <h4>Definisi &amp; notasi</h4><p>CV = σ_NR / rata-rata_NR; penghematan (%) = (TC_acuan − TC_terpilih) / TC_acuan × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) hitung CV dari NR historis; (2) jalankan uji simulasi 2–3 aturan lot; (3) bandingkan TC, frekuensi setup, dan puncak kebutuhan gudang; (4) dokumentasikan aturan terpilih pada master item.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset NR [20, 35, 15, 30] di Subbab 5.A, L4L menghasilkan TC = Rp800.000 dan FOQ = 50 menghasilkan TC = Rp610.000. Penghematan = (800.000 − 610.000) / 800.000 × 100% = 23,75%. Jika Silver-Meal pada dataset yang sama memberi TC = Rp530.000, penghematannya mencapai (800.000 − 530.000) / 800.000 × 100% = 33,75%. Latihan: Rata-rata NR = 25 unit dengan simpangan baku σ = 15 unit. Hitung CV dan tentukan apakah permintaan tergolong stabil (CV kurang dari 0,3) atau berfluktuasi. Kunci: CV = 15/25 = 0,60 (berfluktuasi, hindari EOQ statis).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman dinamis Wagner-Whitin skala besar multi-produk.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Subbab 5.A–5.C; memperhitungkan kendala batching fisik di Subbab 5.E.</p>
  </details>
  <details>
  <summary><h3>E. Kendala Praktis Lot-Sizing: MOQ, Kelipatan, dan Umur Simpan</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada kendala praktis lot-sizing: moq, kelipatan, dan umur simpan dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyesuaikan ukuran lot hasil perhitungan dengan Minimum Order Quantity (MOQ), kelipatan kemasan pemasok (order multiple), dan batas maksimum umur simpan (shelf life). Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa lot optimal teoretis harus dibulatkan ke kelipatan palet/drum; risiko kedaluwarsa pada bahan kimia, resin, dan perekat bila lot melebihi konsumsi selama umur simpan.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_final = maks(MOQ, ceil(Q_calc / M) × M); Q_maks = d_rata × T_shelf; valid bila Q_final ≤ Q_maks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah validasi: (1) terapkan MOQ; (2) bulatkan ke atas ke kelipatan M; (3) bandingkan Q_final terhadap batas konsumsi umur simpan Q_maks; (4) jika melebihi Q_maks, negosiasikan kemasan kecil atau kirim bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MRP menghitung Q_calc = 135 liter cat epoksi. Pemasok menetapkan MOQ = 100 liter dan kelipatan drum M = 40 liter. Maka Q_final = maks(100, ceil(135/40) × 40) = 4 × 40 = 160 liter. Jika pemakaian d = 25 liter/minggu dan umur simpan T_shelf = 8 minggu, maka Q_maks = 200 liter (aman karena 160 ≤ 200). Latihan: Q_calc = 210 kg resin, M = 50 kg, d = 30 kg/minggu, T_shelf = 6 minggu. Hitung Q_final dan cek kelayakan umur simpan. Kunci: Q_final = 250 kg; Q_maks = 180 kg → berisiko kedaluwarsa 70 kg (perlu pengiriman parsial).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata cara penyimpanan bahan berbahaya B3 di gudang.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5; menjadi input ukuran lot aktual saat memuat kapasitas kerja di Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penjadwalan Terbatas (Finite) vs Tak Terbatas (Infinite)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana MRP yang bersifat infinite capacity berinteraksi dengan beban kerja nyata di lantai pabrik serta membedakan infinite loading dan finite capacity scheduling (FCS).</p>
  <details>
  <summary><h3>A. Capacity Requirements Planning (CRP) dan Beban Tak Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada capacity requirements planning (crp) dan beban tak terbatas dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung beban kerja per work center dari gabungan order terbuka (SR) dan rencana MRP (POR) untuk mengidentifikasi periode overload dan underload. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Prinsip infinite loading yang menumpuk seluruh pekerjaan tanpa membatasi kapasitas mesin; perbedaan beban setup vs beban run; profil beban (load profile) mingguan.</p>
  <h4>Definisi &amp; notasi</h4><p>L_wc,t = Σ [t_setup,j + (Q_j × t_run,j)]; rasio beban = L_wc,t / K_eff,wc × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah CRP: (1) kumpulkan seluruh SR dan POR; (2) petakan ke work center berdasarkan routing; (3) jumlahkan jam beban per periode; (4) tampilkan histogram beban terhadap garis kapasitas efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Work center Milling memiliki kapasitas efektif K_eff = 80 jam/minggu. Pada minggu 3 terdapat 3 order: A (setup 2 jam, 20 × 0,8 = 16 jam), B (setup 1,5 jam, 30 × 1,1 = 33 jam), C (setup 2,5 jam, 25 × 1,6 = 40 jam). Total L = 18 + 34,5 + 42,5 = 95 jam. Rasio beban = 95/80 × 100% = 118,8% (overload 15 jam). Latihan: Jika order B dipecah dan setengahnya (15 unit run = 16,5 jam) digeser ke minggu 4, hitung beban baru minggu 3. Kunci: 95 − 16,5 = 78,5 jam (98,1%, layak).</p>
  <h4>Batas Cakupan</h4><p>Pengenalan integrasi CRP untuk penjadwalan; analisis kapasitas strategis penuh milik Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan POR Bab 4 dengan realitas keterbatasan mesin pada Subbab 6.B.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Finite Capacity Scheduling (FCS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada konsep finite capacity scheduling (fcs) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menerapkan logika penjadwalan kapasitas terbatas (finite loading) yang menolak penumpukan pekerjaan melebihi kapasitas mesin pada slot waktu tertentu. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Perbedaan pendekatan order-driven vs resource-driven; cara FCS menggeser tanggal selesai order ketika slot kapasitas penuh; keunggulan visibilitas janji kirim realistis vs kompleksitas komputasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{j∈slot_t} waktu(j) ≤ K_eff,t; selisih keterlambatan T_j = maks(0, C_j − d_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penjadwalan terbatas sederhana: (1) urutkan order berdasarkan prioritas; (2) alokasikan order pertama ke slot kapasitas terdekat yang tersedia; (3) kurangi sisa kapasitas slot; (4) jika slot tidak cukup, teruskan sisa operasi ke slot berikutnya dan hitung keterlambatan T_j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin bubut berkapasitas 8 jam/hari. Ada 3 job: J1 (4 jam, due hari 1), J2 (6 jam, due hari 1), J3 (3 jam, due hari 2). Dengan FCS: hari 1 diisi J1 (4 jam) + separuh J2 (4 jam) = 8 jam; hari 2 diisi sisa J2 (2 jam) + J3 (3 jam) = 5 jam. J2 selesai hari 2 sehingga terlambat T_2 = 1 hari. Latihan: Jika tersedia lembur 2 jam di hari 1 (total 10 jam), kapan J2 selesai dan berapa beban hari 2? Kunci: J1 (4 jam) + J2 (6 jam) = 10 jam selesai hari 1 (T_2 = 0); hari 2 hanya J3 (3 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma metaheuristik (genetic algorithm, simulated annealing) untuk FCS skala besar.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan infinite loading Subbab 6.A dengan alokasi slot riil; berlanjut ke perbandingan sistematis Subbab 6.C.</p>
  </details>
  <details>
  <summary><h3>C. Memilih Pendekatan Finite vs Infinite berdasarkan Tipe Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada memilih pendekatan finite vs infinite berdasarkan tipe pabrik dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Mengevaluasi kapan pabrik cukup memakai infinite loading dengan penyesuaian manual versus kapan harus mengadopsi FCS. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Faktor penentu: jumlah bottleneck, stabilitas routing, frekuensi perubahan pesanan darurat, serta kualitas akurasi data waktu operasi; bahaya menerapkan FCS dengan data routing buruk.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio utilisasi puncak ρ_maks = maks(L_t / K_eff); indikator sensitivitas jadwal terhadap overload.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks keputusan: jika utilisasi stabil di bawah 80% dan sedikit bottleneck → infinite loading cukup; jika utilisasi sering lebih dari 90% dengan banyak urutan setup → terapkan FCS setidaknya di stasiun leher botol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik perakitan sederhana memiliki 4 stasiun dengan utilisasi rata-rata 65% dan puncak 74%, tanpa setup panjang. Infinite loading ditambah cek harian membutuhkan 20 menit/hari. Sebaliknya, bengkel job shop dengan 15 mesin CNC dan utilisasi leher botol 94% memerlukan FCS agar keterlambatan rata-rata turun dari 4,2 hari ke 1,5 hari (turun 64,3%). Latihan: Jika pabrik memiliki 1 mesin CNC dengan utilisasi 96% dan 6 stasiun manual dengan utilisasi 55%, stasiun mana yang wajib dijadwalkan finite? Kunci: Hanya 1 mesin CNC leher botol (Drum-Buffer-Rope sederhana).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan vendor software APS/FCS.</p>
  <h4>Keterkaitan</h4><p>Membangun kriteria pemilihan sebelum membahas penjadwalan leher botol Subbab 6.D.</p>
  </details>
  <details>
  <summary><h3>D. Bottleneck Scheduling dan Prinsip Drum-Buffer-Rope (DBR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada bottleneck scheduling dan prinsip drum-buffer-rope (dbr) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun jadwal berpusat pada sumber daya kendala (drum), memasang penyangga waktu (buffer), dan menyinkronkan pelepasan bahan (rope). Rujukan utama: [S3] [S4].</p>
  <h4>Poin bahasan</h4><p>Mengapa 1 jam hilang di stasiun bottleneck adalah 1 jam hilang bagi seluruh pabrik; ukuran time buffer di depan bottleneck; mencegah penumpukan WIP berlebihan di lantai.</p>
  <h4>Definisi &amp; notasi</h4><p>R_lepas = t_mulai_bottleneck − T_buffer − LT_hulu; throughput sistem ≤ kapasitas bottleneck.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah DBR: (1) identifikasi stasiun dengan utilisasi tertinggi (drum); (2) jadwalkan drum secara finite; (3) tetapkan buffer waktu 2–4× simpangan waktu tempuh hulu; (4) tahan pelepasan bahan baku hingga tepat waktu R_lepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Stasiun laser cutting (bottleneck) dijadwalkan memotong order X pada hari ke-10. Waktu proses hulu (pemilihan pelat dan shearing) adalah LT_hulu = 2 hari, dan buffer waktu T_buffer = 1 hari. Maka pelepasan bahan (rope) ditetapkan hari ke-10 − 1 − 2 = hari ke-7. Latihan: Jika bottleneck menerima order Y hari ke-14, LT_hulu = 3 hari, dan T_buffer = 1,5 hari, kapan pelepasan bahan dilakukan? Kunci: 14 − 1,5 − 3 = hari ke-9,5 (dibulatkan ke awal hari ke-9).</p>
  <h4>Batas Cakupan</h4><p>Pengantar konsep DBR sebagai jembatan FCS; tidak membahas Theory of Constraints keuangan penuh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Subbab 6.B–6.C; menjadi konteks bagi strategi arah jadwal Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Utilisasi Tinggi terhadap Waktu Antre (Hukum Kingman)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada dampak utilisasi tinggi terhadap waktu antre (hukum kingman) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung estimasi lonjakan waktu antre saat utilisasi mesin mendekati 100% menggunakan pendekatan Kingman untuk memahami kegagalan jadwal kaku. Rujukan utama: [S3].</p>
  <h4>Poin bahasan</h4><p>Hubungan non-linear antara utilisasi u, variabilitas kedatangan c_a, variabilitas proses c_s, dan waktu antre CT_q; mengapa FCS wajib menyisakan kapasitas penyangga (capacity cushion).</p>
  <h4>Definisi &amp; notasi</h4><p>CT_q ≈ [(c_a² + c_s²) / 2] × [u / (1 − u)] × t_e; t_e = waktu proses efektif rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) tentukan utilisasi u (desimal kurang dari 1); (2) tentukan koefisien variasi c_a dan c_s; (3) hitung faktor utilisasi u / (1 − u); (4) kalikan dengan faktor variabilitas dan waktu proses t_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah mesin bubut punya t_e = 20 menit, c_a = 1,0, c_s = 1,0. Pada utilisasi u = 0,80: CT_q = 1 × (0,8/0,2) × 20 = 80 menit. Jika utilisasi dinaikkan ke u = 0,95: CT_q = 1 × (0,95/0,05) × 20 = 380 menit (melonjak 4,75 kali lipat). Latihan: Hitung CT_q bila utilisasi dijaga pada u = 0,85 dengan parameter yang sama. Kunci: 1 × (0,85/0,15) × 20 = 113,3 menit.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan stasioner antrean satu server G/G/1 untuk intuisi perencanaan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas fisik penjadwalan finite Subbab 6.B dan pentingnya waktu tunggu realistis di Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Backward Scheduling versus Forward Scheduling</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dua arah penentuan tanggal operasi—mundur dari tanggal jatuh tempo (backward) dan maju dari tanggal mulai tercepat (forward)—serta penjadwalan hibrida untuk menangani order past due.</p>
  <details>
  <summary><h3>A. Algoritma Backward Scheduling dari Tanggal Jatuh Tempo</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada algoritma backward scheduling dari tanggal jatuh tempo dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung tanggal mulai dan selesai terbaru setiap operasi dari tanggal pengiriman pelanggan ke belakang untuk meminimalkan persediaan WIP. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Cara kerja penjadwalan mundur (dimulai dari due date D); aturan lead time operasi; keuntungan (pelepasan bahan tepat waktu, WIP rendah); kelemahan (tidak memiliki kelonggaran jika muncul gangguan).</p>
  <h4>Definisi &amp; notasi</h4><p>LF_n = D (tanggal selesai terbaru operasi terakhir); LS_k = LF_k − T_op,k; LF_{k−1} = LS_k − t_pindah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mundur: (1) tetapkan tanggal akhir operasi terakhir = due date D; (2) kurangi durasi operasi terakhir untuk mendapat LS_n; (3) kurangi waktu pindah/antre untuk LF_{n−1}; (4) ulangi sampai operasi 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Order selesai wajib D = hari 15. Operasi 3 (assembly) = 2 hari; pindah = 0,5 hari; Operasi 2 (cat) = 1,5 hari; pindah = 0,5 hari; Operasi 1 (las) = 2,5 hari. Maka LF_3 = 15, LS_3 = 13; LF_2 = 12,5, LS_2 = 11; LF_1 = 10,5, LS_1 = 8. Bahan harus dilepas hari 8. Latihan: Jika ada operasi 0 (potong pelat) selama 1 hari dengan pindah 0,5 hari sebelum las, kapan tanggal mulai terbarunya? Kunci: LF_0 = 8 − 0,5 = 7,5; LS_0 = 6,5 (mulai pertengahan hari ke-6).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan proyek CPM/PERT dengan banyak jalur paralel kompleks.</p>
  <h4>Keterkaitan</h4><p>Menerapkan offsetting MRP Bab 4.C ke tingkat operasi routing Bab 3.F.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma Forward Scheduling dari Tanggal Mulai Tercepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada algoritma forward scheduling dari tanggal mulai tercepat dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung tanggal selesai tercepat (earliest finish) dari tanggal rilis saat ini ke depan untuk melihat apakah pesanan mampu memenuhi janji pelanggan. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Kapan forward scheduling dipakai (pesanan mendesak, mesin sudah siap, atau hasil backward jatuh di masa lalu); risiko menumpuk barang jadi lebih awal sebelum diambil pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>ES_1 = t_sekarang; EF_k = ES_k + T_op,k; ES_{k+1} = EF_k + t_pindah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah maju: (1) mulai dari ES_1 = tanggal tersedia bahan/hari ini; (2) tambahkan durasi operasi untuk EF_1; (3) tambahkan waktu pindah/antre untuk ES_2; (4) bandingkan EF_n terakhir terhadap due date D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bahan tersedia ES_1 = hari 2. Operasi 1 = 2 hari, pindah = 0,5 hari, Operasi 2 = 3 hari, pindah = 0,5 hari, Operasi 3 = 1,5 hari. Maka EF_1 = 4, ES_2 = 4,5, EF_2 = 7,5, ES_3 = 8, EF_3 = 9,5. Jika janji pelanggan D = hari 10, order aman dengan sisa 0,5 hari. Latihan: Jika bahan terlambat tiba sehingga ES_1 = hari 4, kapan EF_3 dan berapa keterlambatannya terhadap D = hari 10? Kunci: EF_3 = 4 + 2 + 0,5 + 3 + 0,5 + 1,5 = 11,5 (terlambat 1,5 hari).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengiriman bertahap atau split-order otomatis.</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap alami bagi backward scheduling Subbab 7.A.</p>
  </details>
  <details>
  <summary><h3>C. Slack Time dan Deteksi Order Past Due</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada slack time dan deteksi order past due dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung sisa waktu longgar (slack) untuk setiap order dan mendeteksi otomatis order yang berisiko terlambat sebelum mulai dikerjakan. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Definisi total slack dan slack per operasi; arti slack positif (aman), slack nol (kritis), dan slack negatif (past due); penggunaan slack untuk menyusun prioritas lantai pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Slack = D − t_sekarang − ΣT_sisa; Slack/op = Slack / n_sisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penilaian: (1) hitung total waktu operasi, setup, dan pindah tersisa ΣT_sisa; (2) hitung Slack = D − t_sekarang − ΣT_sisa; (3) bila Slack kurang dari 0, segera tandai past due dan lakukan eskalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hari ini t_sekarang = hari 5, due date D = hari 12, sisa total waktu kerja ΣT_sisa = 5,5 hari (3 operasi tersisa). Maka Slack = 12 − 5 − 5,5 = +1,5 hari, atau Slack/op = 1,5 / 3 = +0,5 hari/operasi. Jika pesanan lain punya ΣT_sisa = 8,5 hari, Slack = 12 − 5 − 8,5 = −1,5 hari (past due). Latihan: t_sekarang = hari 3, D = hari 9, sisa 4 operasi dengan total ΣT_sisa = 4,8 hari. Hitung Slack dan Slack/op. Kunci: Slack = +1,2 hari; Slack/op = +0,3 hari/operasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan dinamis berbasis kecerdasan buatan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Subbab 7.A–7.B dengan aturan prioritas dispatch di Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Penjadwalan Hibrida (Backward lalu Forward)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada penjadwalan hibrida (backward lalu forward) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menggabungkan penjadwalan mundur untuk menentukan tanggal rilis dengan penjadwalan maju ketika tanggal mulai jatuh di masa lalu. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Mengapa mayoritas sistem APS/ERP memakai metode dua arah; langkah kompresi waktu (overlapping batch/lot splitting) ketika hasil forward melewati due date.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan transfer batch: T_overlap = T_op,1 + T_op,2 − (Q − Q_t) × min(t_run,1, t_run,2); Q_t = ukuran batch transfer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hibrida: (1) jalankan backward dari D; (2) jika LS_1 ≥ t_sekarang, kunci jadwal tersebut; (3) jika LS_1 kurang dari t_sekarang, reset ES_1 = t_sekarang lalu jalankan forward untuk memberi estimasi selesai realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batch Q = 20 unit melewati dua operasi: Op1 = 0,2 jam/unit (4 jam), Op2 = 0,3 jam/unit (6 jam). Tanpa overlap total = 10 jam. Jika dipakai transfer batch Q_t = 5 unit, Op2 sudah dapat mulai setelah 5 × 0,2 = 1 jam sehingga total waktu ≈ 1 + 6 = 7 jam (hemat 3 jam atau 30%). Latihan: Q = 40 unit, Op1 = 3 menit/unit, Op2 = 5 menit/unit, transfer batch Q_t = 10 unit. Hitung estimasi total waktu dengan overlap dibanding tanpa overlap. Kunci: Tanpa overlap = 120 + 200 = 320 menit; dengan overlap ≈ 10(3) + 200 = 230 menit (hemat 90 menit).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan waktu pindah antar-mesin kecil yang dapat ditambahkan secara proporsional.</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi operasional saat backward scheduling Subbab 7.A mengalami keterlambatan.</p>
  </details>
  <details>
  <summary><h3>E. Kompresi Lead Time dan Pengaruh Ukuran Lot terhadap Arah Jadwal</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada kompresi lead time dan pengaruh ukuran lot terhadap arah jadwal dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung pengaruh pengurangan ukuran batch produksi terhadap lamanya antrean dan kelayakan pemenuhan janji pengiriman pada penjadwalan maju maupun mundur. Rujukan utama: [S1] [S3].</p>
  <h4>Poin bahasan</h4><p>Hubungan linear antara waktu proses batch dan ukuran lot; mengapa mengurangi ukuran lot memangkas lead time tanpa menambah jam mesin (kecuali setup tambahan); batas bawah lot ekonomis.</p>
  <h4>Definisi &amp; notasi</h4><p>LT_batch = t_setup + (Q × t_run); persen pangkas = (LT_lama − LT_baru) / LT_lama × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: (1) hitung LT_batch untuk ukuran lot lama dan lot baru (yang terbagi dua); (2) pastikan tambahan waktu setup tidak memicu overload stasiun; (3) evaluasi ulang tanggal selesai forward.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Operasi milling t_setup = 0,5 jam, t_run = 0,15 jam/unit. Batch lama Q = 100 unit butuh LT = 0,5 + 15 = 15,5 jam. Bila dibagi dua menjadi batch Q = 50 unit, batch pertama selesai dalam LT = 0,5 + 7,5 = 8 jam (turun 48,4% untuk pengiriman parsial awal). Latihan: Jika t_setup = 1 jam dan t_run = 0,2 jam/unit, bandingkan waktu selesai lot Q = 80 vs lot parsial Q = 40. Kunci: Lot 80 = 17 jam; lot 40 = 9 jam (hemat 8 jam atau 47,1%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi tambahan setup masih di bawah kapasitas kosong stasiun.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan lot-sizing Bab 5 dengan jadwal operasi Bab 7; membuka aturan prioritas Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aturan Prioritas dan Dispatching di Lantai Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan urutan pekerjaan (dispatching rules) di satu mesin—FIFO, SPT, EDD, Critical Ratio—dan pemilihannya berdasarkan metrik kinerja waktu aliran dan keterlambatan.</p>
  <details>
  <summary><h3>A. Aturan FIFO dan SPT serta Pengukuran Mean Flow Time</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada aturan fifo dan spt serta pengukuran mean flow time dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Mengurutkan antrean pekerjaan dengan aturan FIFO dan SPT serta menghitung rata-rata waktu aliran (mean flow time) dan jumlah WIP rata-rata. Rujukan utama: [S3] [S4].</p>
  <h4>Poin bahasan</h4><p>Perbedaan urutan kedatangan (FIFO) terhadap urutan waktu proses terpendek (SPT); teorema bahwa SPT selalu meminimalkan mean flow time di satu mesin; risiko kelaparan (starvation) pada job panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>F_j = C_j − r_j; Mean Flow Time = ΣF_j / n; rata-rata jumlah job di sistem = ΣF_j / Σp_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) urutkan job sesuai aturan (kedatangan untuk FIFO, p_j naik untuk SPT); (2) hitung waktu selesai kumulatif C_j; (3) hitung rata-rata flow time dan bandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga job tiba di t = 0: J1 (p = 8 jam), J2 (p = 2 jam), J3 (p = 5 jam). Urutan FIFO (J1, J2, J3): C = [8, 10, 15], rata-rata F = 33/3 = 11,0 jam. Urutan SPT (J2, J3, J1): C = [2, 7, 15], rata-rata F = 24/3 = 8,0 jam (turun 27,3%). Latihan: Hitung rata-rata flow time untuk 3 job [6, 4, 10] jam menggunakan FIFO vs SPT. Kunci: FIFO C = [6, 10, 20], rata-rata = 12,0 jam; SPT (4, 6, 10) C = [4, 10, 20], rata-rata = 11,33 jam.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada penjadwalan satu mesin statis tanpa jeda mesin rusak.</p>
  <h4>Keterkaitan</h4><p>Menerapkan ukuran sisa waktu Bab 7.C ke pengurutan antrean nyata di lantai pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Aturan EDD (Earliest Due Date) dan Lateness Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada aturan edd (earliest due date) dan lateness maksimum dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Mengurutkan pekerjaan berdasarkan tanggal jatuh tempo terawal (EDD) untuk meminimalkan keterlambatan maksimum (L_maks). Rujukan utama: [S3] [S4].</p>
  <h4>Poin bahasan</h4><p>Definisi lateness (L_j = C_j − d_j, bisa negatif) vs tardiness (T_j = maks(0, L_j)); pembuktian empiris mengapa EDD lebih melindungi reputasi pengiriman daripada SPT.</p>
  <h4>Definisi &amp; notasi</h4><p>L_j = C_j − d_j; T_j = maks(0, C_j − d_j); L_maks = maks(L_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) urutkan job menurut d_j naik; (2) hitung C_j kumulatif; (3) hitung L_j dan T_j tiap job; (4) catat L_maks dan rata-rata keterlambatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga job di t = 0: J1 (p = 4, d = 6), J2 (p = 3, d = 9), J3 (p = 5, d = 5). Urutan EDD (J3, J1, J2): C = [5, 9, 12]; L = [5−5, 9−6, 12−9] = [0, 3, 3]; T = [0, 3, 3]; L_maks = 3 jam. Latihan: Untuk 3 job J1 (p = 2, d = 8), J2 (p = 6, d = 7), J3 (p = 3, d = 11), susun urutan EDD dan hitung T_j serta L_maks. Kunci: EDD (J2, J1, J3): C = [6, 8, 11]; L = [−1, 0, 0]; T = [0, 0, 0]; L_maks = 0 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan bobot penalti finansial berbeda antar-pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menyandingkan metrik ketepatan waktu terhadap metrik kecepatan aliran Subbab 8.A.</p>
  </details>
  <details>
  <summary><h3>C. Critical Ratio (CR) untuk Prioritas Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada critical ratio (cr) untuk prioritas dinamis dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung rasio kritis (Critical Ratio) harian untuk mengurutkan pekerjaan secara dinamis mengikuti sisa waktu dibandingkan sisa kerja. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Arti CR kurang dari 1 (di belakang jadwal/kritis), CR = 1 (tepat waktu), dan CR lebih dari 1 (lebih cepat dari jadwal); keunggulan CR dalam memutakhirkan prioritas saat terjadi gangguan.</p>
  <h4>Definisi &amp; notasi</h4><p>CR = (d_j − t_sekarang) / ΣT_sisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dispatch harian: (1) hitung sisa hari ke jatuh tempo (d_j − t_sekarang); (2) bagi dengan total waktu sisa ΣT_sisa (termasuk antre/setup); (3) kerjakan job dengan CR terkecil terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada hari ke-10, Job A punya d = 14 dengan sisa kerja 5 hari → CR_A = (14−10)/5 = 0,80 (terlambat). Job B punya d = 16 dengan sisa kerja 4 hari → CR_B = (16−10)/4 = 1,50 (aman). Job C punya d = 12 dengan sisa kerja 2 hari → CR_C = (12−10)/2 = 1,00. Urutan prioritas: A, C, B. Latihan: Hari ke-5, Job X (d = 8, sisa = 4), Job Y (d = 11, sisa = 5). Hitung CR dan tentukan mana didahulukan. Kunci: CR_X = 3/4 = 0,75; CR_Y = 6/5 = 1,20 → dahulukan Job X.</p>
  <h4>Batas Cakupan</h4><p>Jika (d_j − t_sekarang) negatif, gunakan angka terkecil (paling negatif) sebagai prioritas utama.</p>
  <h4>Keterkaitan</h4><p>Mengubah konsep slack statis Bab 7.C menjadi indikator rasio prioritas harian.</p>
  </details>
  <details>
  <summary><h3>D. Minimasi Waktu Setup Bergantung Urutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada minimasi waktu setup bergantung urutan dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun urutan kerja di mesin proses/pengecatan/injeksi untuk menekan total waktu changeover yang bergantung pada pasangan produk sebelumnya. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Konsep matriks setup asimetris (mis. cat putih ke hitam = 15 menit, hitam ke putih = 60 menit); strategi pengelompokan warna/material (family scheduling); trade-off setup kecil vs risiko terlambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Total_setup = Σ s_{i,j}; efisiensi = (Total_awal − Total_optimasi) / Total_awal × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah heuristik terdekat (nearest neighbor): (1) pilih job awal; (2) pilih job berikutnya dengan waktu setup terpendek dari job saat ini; (3) periksa apakah masih memenuhi due date.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin injeksi memproses 3 warna: Putih (P), Abu-abu (A), Hitam (H). Urutan acak H → P → A memiliki setup 60 + 20 = 80 menit. Jika diurutkan P → A → H, setup hanya 20 + 20 = 40 menit (hemat 40 menit atau 50%). Latihan: Jika waktu setup 4 jenis baja A→B = 10, B→C = 15, C→D = 15, sedangkan urutan terbalik butuh 40 + 40 + 30 = 110 menit, hitung persentase penghematan urutan A→B→C→D. Kunci: (110 − 40) / 110 × 100% = 63,6%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan Travelling Salesman Problem eksak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran batch Bab 5 dengan pelaksanaan jadwal di stasiun bottleneck Bab 6.D.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Komparatif Aturan Dispatch pada Daftar Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada evaluasi komparatif aturan dispatch pada daftar kerja dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membandingkan hasil akhir FIFO, SPT, EDD, dan CR pada satu daftar kerja yang sama untuk memilih aturan yang selaras dengan sasaran pabrik. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Keseimbangan antar-KPI (mean flow time, jumlah job terlambat, rata-rata tardiness, utilisasi mesin); mengapa tidak ada satu aturan yang menang di semua metrik sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>n_late = jumlah job dengan T_j lebih besar dari 0; rata-rata T = ΣT_j / n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) susun tabel p_j dan d_j; (2) hitung urutan masing-masing aturan; (3) rekap Mean Flow Time, L_maks, dan n_late; (4) pilih aturan yang sesuai KPI layanan pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 4 job (J1: p=5, d=7; J2: p=2, d=10; J3: p=6, d=8; J4: p=3, d=6), urutan SPT (J2, J4, J1, J3) memberi C = [2, 5, 10, 16] → Mean F = 8,25 jam, namun J1 terlambat 3 jam dan J3 terlambat 8 jam (L_maks = 8). Urutan EDD (J4, J1, J3, J2) memberi C = [3, 8, 14, 16] → Mean F = 10,25 jam, tetapi L_maks turun ke 6 jam. Latihan: Dari perbandingan di atas, berapa kenaikan Mean Flow Time saat beralih dari SPT ke EDD? Kunci: 10,25 − 8,25 = +2,00 jam (+24,2%).</p>
  <h4>Batas Cakupan</h4><p>Simulasi deterministik satu mesin sebagai dasar; untuk jaringan kompleks diperlukan simulasi diskrit.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8; mempersiapkan penyusunan jadwal multi-mesin Flow Shop pada Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Penjadwalan Flow Shop dan Job Shop Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas urutan kerja pada lintasan multi-mesin menggunakan aturan Johnson untuk dua mesin flow shop serta visualisasi jadwal dengan diagram Gantt.</p>
  <details>
  <summary><h3>A. Algoritma Johnson untuk Flow Shop Dua Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada algoritma johnson untuk flow shop dua mesin dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menentukan urutan optimal pada dua mesin seri (M1 lalu M2) yang meminimalkan makespan total menggunakan aturan Johnson. Rujukan utama: [S3] [S4].</p>
  <h4>Poin bahasan</h4><p>Ciri flow shop (semua job melewati urutan mesin yang sama); pengertian makespan (C_maks); peran waktu idle di mesin kedua; syarat penerapan algoritma Johnson.</p>
  <h4>Definisi &amp; notasi</h4><p>C_maks = waktu selesai job terakhir pada M2; Idle_2 = total waktu tunggu M2 tanpa pekerjaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah Johnson: (1) daftar p_1 dan p_2 tiap job; (2) cari nilai waktu terkecil di seluruh tabel; (3) jika ada di M1, taruh job di slot awal kosong; jika ada di M2, taruh di slot akhir kosong; (4) coret job tersebut dan ulangi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga job di M1 (bubut) lalu M2 (gerinda): J1 (4, 5), J2 (2, 6), J3 (7, 3). Minimum = 2 (J2 di M1 → depan). Sisa J1, J3: minimum = 3 (J3 di M2 → belakang). Urutan optimal: [J2, J1, J3]. Hitung C_maks: J2 M1 [0–2], M2 [2–8]; J1 M1 [2–6], M2 [8–13]; J3 M1 [6–13], M2 [13–16]. C_maks = 16 jam. Latihan: Untuk A (5, 2), B (3, 6), C (4, 3), tentukan urutan Johnson. Kunci: A di akhir (2), B di depan (3), C di tengah → [B, C, A].</p>
  <h4>Batas Cakupan</h4><p>Tepat optimal untuk dua mesin; lebih dari dua mesin membutuhkan pendekatan heuristik.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan jadwal satu mesin Bab 8 menuju aliran lintasan dua tahap.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Gantt dan Analisis Waktu Idle Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada diagram gantt dan analisis waktu idle mesin dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Memetakan hasil urutan penjadwalan ke tabel waktu mulai/selesai berbasis diagram Gantt untuk menghitung utilisasi mesin dan identifikasi celah waktu kosong. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Anatomi bagan Gantt mesin (horizontal waktu, vertikal mesin); membedakan idle time akibat starvation (menunggu bahan) vs blocking (mesin hilir penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>U_M = (Σp_j / C_maks) × 100%; Idle_total = C_maks − Σp_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bagan Gantt: (1) isi interval M1 berurutan tanpa jeda; (2) pada M2, waktu mulai = maks(EF_M1 job tersebut, EF_M2 job sebelumnya); (3) hitung total waktu idle dan utilisasi tiap mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari hasil urutan Johnson Subbab 9.A [J2, J1, J3], total kerja M1 = 2+4+7 = 13 jam dan M2 = 6+5+3 = 14 jam, dengan C_maks = 16 jam. Idle M1 (pasca selesai) = 16 − 13 = 3 jam; Idle M2 (awal tunggu J2) = 2 jam. Utilisasi M2 = (14/16) × 100% = 87,5%. Latihan: Jika ada job J4 dengan p_1 = 2, p_2 = 1 di belakang sehingga C_maks = 17 jam dan total kerja M2 = 15 jam, hitung utilisasi M2. Kunci: (15/17) × 100% = 88,2%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi logika waktu Gantt manual, bukan tutorial aplikasi perangkat lunak tertentu.</p>
  <h4>Keterkaitan</h4><p>Memvisualisasikan hasil Subbab 9.A; dipakai sebagai alat bantu eksekusi lantai di Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik Job Shop dan Tantangan Routing Beragam</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada karakteristik job shop dan tantangan routing beragam dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Mengidentifikasi perbedaan penjadwalan job shop (routing acak per order) terhadap flow shop (routing seragam) serta penyebab tingginya WIP di bengkel permesinan. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Kompleksitas ledakan kombinasi urutan pada job shop; fenomena re-entrant flow (order kembali ke mesin yang sama); pentingnya visibilitas kapasitas antar-mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi urutan teoritis untuk n job pada m mesin = (n!)^m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyederhanaan job shop: (1) pisahkan mesin kritis dari non-kritis; (2) jadwalkan mesin kritis dengan aturan EDD/CR; (3) selaraskan mesin non-kritis dengan backward/forward dari jadwal mesin kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel cetakan memiliki n = 4 job dan m = 3 mesin dengan routing berbeda. Jumlah kemungkinan jadwal teoretis = (4!)^3 = 24^3 = 13.824 kombinasi. Karena itu, perencana tidak mencari optimum global manual melainkan memakai aturan dispatch per mesin. Latihan: Hitung jumlah kombinasi teoretis untuk n = 3 job dan m = 3 mesin. Kunci: (3!)^3 = 6^3 = 216 kombinasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma branch-and-bound untuk penyelesaian optimum job shop.</p>
  <h4>Keterkaitan</h4><p>Membandingkan terhadap struktur teratur Flow Shop Subbab 9.A.</p>
  </details>
  <details>
  <summary><h3>D. Batching dan Split-Order pada Lini Multi-Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada batching dan split-order pada lini multi-mesin dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menentukan apakah satu batch besar perlu dipecah ke dua mesin paralel atau ditransfer bertahap untuk menekan waktu tunggu total. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Perbedaan process batch (jumlah yang diproses sekali setup) dan transfer batch (jumlah yang langsung dipindah ke mesin berikutnya); risiko kenaikan biaya setup bila process batch terlalu kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>T_paralel = t_setup + (Q / k) × t_run; k = jumlah mesin identik paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur split-order: (1) cek ketersediaan k mesin identik; (2) bagi beban Q/k ke masing-masing mesin; (3) bandingkan waktu selesai terhadap due date dan hitung tambahan jam setup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Order 120 poros membutuhkan t_setup = 0,5 jam dan t_run = 0,1 jam/unit. Di 1 mesin CNC butuh 0,5 + 12 = 12,5 jam. Bila dibagi rata ke k = 2 mesin identik, tiap mesin selesai dalam 0,5 + 6 = 6,5 jam (hemat waktu tempuh 6 jam atau 48%, dengan tambahan setup 0,5 jam). Latihan: Order 90 unit, t_setup = 1 jam, t_run = 0,2 jam/unit. Hitung waktu selesai dengan 1 mesin vs 3 mesin paralel. Kunci: 1 mesin = 19 jam; 3 mesin = 1 + 6 = 7 jam.</p>
  <h4>Batas Cakupan</h4><p>Asumsi semua mesin paralel memiliki kecepatan dan akurasi identik.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep transfer batch Bab 7.D ke konfigurasi mesin paralel.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan KPI Jadwal Produksi Harian</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada ringkasan kpi jadwal produksi harian dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung KPI kinerja penjadwalan harian: Schedule Adherence (kepatuhan jadwal), On-Time In-Full (OTIF), dan rata-rata waktu keterlambatan. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Mengapa kepatuhan jadwal per stasiun berbeda dengan OTIF pelanggan; penyebab umum kegagalan jadwal (bahan telat, mesin rusak, absen operator); batas target industri.</p>
  <h4>Definisi &amp; notasi</h4><p>SA = (order selesai sesuai jadwal / total order terjadwal) × 100%; OTIF = (kiriman tepat waktu dan lengkap / total kiriman) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi mingguan: (1) catat seluruh order yang dijadwalkan selesai minggu ini; (2) hitung berapa yang benar-benar selesai sesuai jam/hari; (3) pisahkan akar masalah keterlambatan (material, mesin, mutu, tenaga kerja).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Minggu ini dijadwalkan 50 work order. Sebanyak 44 selesai tepat waktu (SA = 44/50 × 100% = 88,0%). Dari 40 pengiriman ke pelanggan, 38 tepat waktu dan lengkap kuantitasnya (OTIF = 38/40 × 100% = 95,0%). Latihan: Minggu depan 60 WO dijadwalkan dan 51 selesai tepat waktu; 48 pengiriman dilakukan dan 42 OTIF. Hitung SA dan OTIF. Kunci: SA = 85,0%; OTIF = 87,5%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem insentif bonus operator.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9; menjadi ukuran kinerja umpan balik bagi Bab 10 (Shop Floor Control).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Eksekusi Lantai Pabrik (Shop Floor Control)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penghubung antara rencana jadwal dan lantai pabrik: rilis work order, pengecekan ketersediaan bahan (kitting), pelaporan progres aktual, dan pelacakan WIP.</p>
  <details>
  <summary><h3>A. Pengecekan Ketersediaan Bahan (Availability Check &amp; Kitting)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada pengecekan ketersediaan bahan (availability check &amp; kitting) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Melaksanakan uji kesiapan material (soft/hard allocation) dan kitting sebelum work order dilepas ke lantai pabrik untuk menghindari order setengah jalan. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Bahaya melepas WO tanpa bahan lengkap (menumpuk WIP, merusak jadwal, menghambat mesin); perbedaan hard pegging stok terhadap reservasi sementara.</p>
  <h4>Definisi &amp; notasi</h4><p>K_siap = min_j (floor(S_tersedia,j / q_j)); status rilis siap bila K_siap ≥ Q_WO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kitting: (1) baca daftar komponen dari BOM WO; (2) periksa stok bebas gudang; (3) hitung jumlah rakitan maksimum yang bisa dibuat dari tiap komponen; (4) jika K_siap kurang dari Q_WO, tahan rilis atau lakukan partial release yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: WO perakitan 40 motor membutuhkan 1 stator (stok 45), 2 bantalan (stok 90), dan 1 poros (stok 36). Hitung K_siap: stator 45/1=45, bantalan 90/2=45, poros 36/1=36. Maka K_siap = min(45, 45, 36) = 36 unit (kurang 4 poros). Latihan: WO 50 lampu panel butuh 2 sekering (stok 120) dan 3 kabel (stok 135). Berapa maksimum unit siap rakit? Kunci: min(120/2, 135/3) = min(60, 45) = 45 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak rak gudang atau sistem AGV.</p>
  <h4>Keterkaitan</h4><p>Mencegah order tertahan sebelum masuk ke antrean dispatch Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Siklus Hidup Work Order dan Titik Lapor (Backflushing vs Diskrit)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada siklus hidup work order dan titik lapor (backflushing vs diskrit) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Memilih metode pencatatan pemakaian bahan (issue diskrit vs backflushing otomatis) sesuai kestabilan proses dan disiplin lantai pabrik. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Tahapan status WO: Planned → Released → In-Process → Completed → Closed; kapan backflushing aman (lini repetitif cepat, akurasi BOM tinggi, scrap rendah) vs kapan issue manual wajib (job shop).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih konsumsi (%) = (aktual − standar_BOM) / standar_BOM × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi backflushing: (1) setiap pelaporan unit jadi N, sistem otomatis memotong stok komponen sebesar N × q; (2) lakukan rekonsiliasi fisik mingguan; (3) bila selisih lebih dari 2%, hentikan backflush untuk item tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu lini perakitan memproduksi 200 unit sakelar, tiap unit memakai standar 4 baut M4 (total standar = 800 baut). Pada akhir minggu, penghitungan aktual menemukan pemakaian 824 baut. Selisih = (824 − 800)/800 × 100% = +3,0% (melebihi batas 2%, indikasi scrap jatuh tidak tercatat). Latihan: Standar pemakaian pelat = 1,5 kg/unit untuk 300 unit jadi (450 kg). Aktual = 454,5 kg. Hitung selisih persen. Kunci: (454,5 − 450)/450 × 100% = +1,0% (dalam batas).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jurnal akuntansi variance biaya bahan baku (milik Buku 08).</p>
  <h4>Keterkaitan</h4><p>Mendukung akurasi stok hidup (IRA) Bab 1.E bagi eksekusi MRP berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Pelacakan WIP dengan Hukum Little (WIP, Throughput, Cycle Time)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada pelacakan wip dengan hukum little (wip, throughput, cycle time) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menggunakan Hukum Little untuk memeriksa kewajaran jumlah WIP di lantai pabrik dan mengukur estimasi waktu tinggal rata-rata sebuah order. Rujukan utama: [S3].</p>
  <h4>Poin bahasan</h4><p>Makna fisik WIP = TH × CT; cara menekan waktu siklus (CT) dengan membatasi jumlah WIP yang dilepas ke lantai pabrik tanpa mengurangi throughput mesin bottleneck.</p>
  <h4>Definisi &amp; notasi</h4><p>WIP = TH × CT; sehingga CT = WIP / TH.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis lantai: (1) hitung rata-rata WIP (unit atau order aktif di lantai); (2) catat rata-rata throughput TH (unit/hari); (3) hitung waktu siklus CT = WIP / TH; (4) bandingkan CT terhadap total waktu proses murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lantai permesinan memiliki 120 order aktif (WIP = 120) dan rata-rata menyelesaikan TH = 15 order/hari. Waktu siklus rata-rata CT = 120 / 15 = 8,0 hari. Padahal waktu proses murni hanya 1,5 hari (efisiensi aliran = 1,5/8,0 = 18,8%). Jika WIP dibatasi ke 75 order dengan TH tetap 15, CT turun menjadi 75/15 = 5,0 hari. Latihan: Pabrik menargetkan CT = 4 hari dengan laju keluaran TH = 25 unit/hari. Berapa batas maksimum WIP di lantai? Kunci: WIP = 25 × 4 = 100 unit.</p>
  <h4>Batas Cakupan</h4><p>Hukum Little berlaku pada kondisi rata-rata sistem stabil jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa pembatasan rilis WO (Subbab 10.A) memangkas waktu tunggu.</p>
  </details>
  <details>
  <summary><h3>D. Input/Output (I/O) Control pada Work Center</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada input/output (i/o) control pada work center dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menganalisis selisih antara rencana input jam kerja, realisasi input, dan output aktual untuk mengendalikan tinggi antrean di depan mesin. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Mengapa jika input melebihi output terus-menerus maka backlog dan lead time membengkak; cara membaca deviasi kumulatif input/output.</p>
  <h4>Definisi &amp; notasi</h4><p>Backlog_t = Backlog_{t−1} + Input_aktual,t − Output_aktual,t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah I/O control: (1) catat jam kerja masuk aktual dan selesai aktual tiap minggu; (2) perbarui saldo antrean backlog; (3) jika deviasi output negatif 2 minggu berturut-turut, tahan input atau tambah kapasitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Backlog awal minggu 1 = 40 jam. Minggu 1: Input = 90 jam, Output = 80 jam → Backlog = 40 + 90 − 80 = 50 jam. Minggu 2: Input = 85 jam, Output = 75 jam → Backlog = 50 + 85 − 75 = 60 jam (membengkak 50% dalam dua minggu). Latihan: Minggu 3 input dipangkas menjadi 65 jam dan output dinaikkan menjadi 85 jam. Hitung backlog akhir minggu 3. Kunci: 60 + 65 − 85 = 40 jam (kembali normal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik lembur SDM dan perencanaan shift penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi CRP Bab 6.A dengan pengendalian antrean mingguan aktual.</p>
  </details>
  <details>
  <summary><h3>E. Penutupan Work Order dan Rekonsiliasi Yield</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada penutupan work order dan rekonsiliasi yield dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyelesaikan penutupan WO secara bersih untuk menghapus sisa komitmen terbuka di MRP dan menghitung yield aktual untuk perbaikan faktor scrap. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Dampak WO yang lupa ditutup (phantom SR atau reservasi bahan terkunci); pembaruan faktor scrap BOM secara periodik berdasarkan data yield historis.</p>
  <h4>Definisi &amp; notasi</h4><p>Yield = (Q_baik / Q_mulai) × 100%; Scrap_aktual = 100% − Yield.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penutupan: (1) pastikan Q_baik sudah masuk gudang barang jadi; (2) catat scrap/rework; (3) tutup sisa alokasi bahan tak terpakai; (4) perbarui tabel faktor scrap BOM bila penyimpangan lebih dari 2% selama 3 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: WO pemotongan 500 braket dimulai dari bahan 500 pelat; hasil baik = 482 buah, scrap = 18 buah. Yield = (482/500) × 100% = 96,4%; scrap aktual = 3,6%. Jika BOM masih memakai asumsi scrap 1%, setiap 500 unit pabrik kekurangan sekitar 13 pelat. Latihan: WO pengecoran mulai 200 buah, hasil lolos uji = 186 buah. Hitung yield dan scrap aktual. Kunci: Yield = 93,0%; scrap aktual = 7,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit akar cacat kualitas Six Sigma (milik rumpun Pengendalian Mutu).</p>
  <h4>Keterkaitan</h4><p>Menutup siklus eksekusi Bab 10; memberi data balik ke BOM Bab 3.A dan MPS Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Penanganan Gangguan, Rescheduling, dan Manajemen Pengecualian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prosedur pemulihan jadwal saat terjadi mesin rusak, pemasok terlambat, pesanan kilat, dan pembatalan mendadak tanpa memicu kekacauan sistemik.</p>
  <details>
  <summary><h3>A. Pemulihan Jadwal Akibat Mesin Rusak (Breakdown)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada pemulihan jadwal akibat mesin rusak (breakdown) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung dampak kehilangan jam kapasitas akibat breakdown dan merancang urutan pemulihan (overtime, subkontrak, atau rerouting ke mesin alternatif). Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Estimasi durasi henti (MTTR), identifikasi order terdampak di jendela kerusakan, penggunaan routing alternatif (mesin sekunder lebih lambat), serta pembaruan janji kirim pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔQ_hilang = t_henti / t_run; biaya tambahan lembur = Δt × (tarif_lembur − tarif_normal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah tanggap darurat: (1) estimasi jam henti t_henti; (2) tandai seluruh job pada rentang waktu henti; (3) cek kapasitas mesin cadangan atau lembur akhir pekan; (4) komunikasikan tanggal revisi hanya untuk job yang tetap melewati due date.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin CNC rusak selama t_henti = 6 jam. Waktu proses rata-rata t_run = 0,25 jam/unit, sehingga kapasitas hilang ΔQ = 6 / 0,25 = 24 unit. Jika 2 jam dapat dialihkan ke mesin cadangan (waktu 0,3 jam/unit) dan 4 jam ditutup lembur akhir pekan, dampak keterlambatan ke pelanggan dapat dinolkan. Latihan: Breakdown berlangsung 10 jam pada mesin berkecepatan t_run = 0,5 jam/unit. Berapa unit kapasitas hilang dan berapa jam lembur diperlukan jika 1 shift tambahan berdurasi 8 jam? Kunci: 20 unit hilang; sisa 2 jam masih harus digeser ke hari berikutnya atau subkontrak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik perbaikan perawatan mesin (milik rumpun Manajemen Perawatan).</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip bottleneck Bab 6.D dan diagram Gantt Bab 9.B.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Keterlambatan Pemasok dan Expediting Terukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada penanganan keterlambatan pemasok dan expediting terukur dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung jendela ketahanan stok (days of supply) saat pemasok terlambat serta memutuskan kapan harus mengaktifkan pemasok darurat atau pengiriman udara. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Menghindari panic expediting yang menghabiskan biaya kirim ekstra; perbandingan biaya kirim darurat versus penalti keterlambatan pelanggan/hentinya lini.</p>
  <h4>Definisi &amp; notasi</h4><p>DOS = S_bebas / d_harian; celah kekurangan = LT_terlambat − DOS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) hitung DOS dari stok bebas saat ini; (2) bandingkan terhadap perkiraan keterlambatan pemasok; (3) jika celah lebih dari 0, bandingkan biaya ekspedisi ekstra terhadap kerugian henti lini; (4) jalankan opsi biaya terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik memiliki S_bebas = 350 baut khusus dengan pemakaian d_harian = 50 baut/hari, maka DOS = 350/50 = 7 hari. Pemasok mengabarkan pengiriman terlambat 9 hari (celah = 9 − 7 = 2 hari, butuh 100 baut darurat). Jika biaya kirim udara untuk 100 baut = Rp1.500.000 sedangkan kerugian henti lini = Rp8.000.000/hari, kirim udara menghemat Rp14.500.000. Latihan: S_bebas = 180 kg bahan kimia, d_harian = 45 kg/hari, pemasok terlambat 6 hari. Hitung DOS dan jumlah kekurangan kg. Kunci: DOS = 4 hari; celah = 2 hari; kekurangan = 90 kg.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan pemasok strategis jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pesan Expedite Bab 4.E dan pegging Bab 4.D.</p>
  </details>
  <details>
  <summary><h3>C. Mengevaluasi Pesanan Kilat (Rush Order) di Zona Beku</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada mengevaluasi pesanan kilat (rush order) di zona beku dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung dampak penerimaan pesanan kilat terhadap order pelanggan yang sudah dijadwalkan beserta tambahan biaya setup dan lembur. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Aturan golden rule: pesanan kilat tidak boleh masuk diam-diam di dalam DTF tanpa persetujuan manajemen; identifikasi order mana yang akan dikorbankan atau biaya kapasitas ekstra.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin_bersih = (harga_jual − biaya_var) − (biaya_setup_ekstra + biaya_lembur + penalti_geser).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) cek ketersediaan bahan lewat ATP/pegging; (2) hitung tambahan biaya lembur dan setup; (3) pastikan margin bersih positif dan risiko reputasi pelanggan lain terkendali; (4) dokumentasikan keputusan di log perubahan MPS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pesanan kilat 20 unit menawarkan margin kontribusi Rp10.000.000, namun membutuhkan lembur 12 jam (Rp150.000/jam = Rp1.800.000) dan 1 setup ekstra Rp700.000. Margin bersih = 10.000.000 − 2.500.000 = +Rp7.500.000 (layak secara finansial bila tidak menggeser pelanggan prioritas). Latihan: Jika pesanan kilat hanya memberi margin Rp4.000.000 tetapi menuntut lembur 20 jam (Rp150.000/jam) dan penalti geser Rp1.500.000, hitung margin bersih. Kunci: 4.000.000 − (3.000.000 + 1.500.000) = −Rp500.000 (tolak atau naikkan harga).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan struktur harga jual penuh (milik Buku 08).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pagar waktu DTF Bab 2.D dengan penjadwalan ulang Subbab 11.A.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Pembatalan Pesanan dan Kelebihan Stok Sementara</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada menangani pembatalan pesanan dan kelebihan stok sementara dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menjalankan prosedur pembekuan, pengurangan, atau pengalihan komponen saat pesanan pelanggan dibatalkan untuk menekan persediaan mati. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Urutan tindakan: hentikan POR, nego pembatalan/penundaan PO terbuka, alihkan komponen umum ke produk lain lewat where-used list, lalu tandai komponen khusus sebagai stok excess.</p>
  <h4>Definisi &amp; notasi</h4><p>R_aman = jumlah komponen yang dapat diserap ulang; S_sisa = Q_batal − R_aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembatalan: (1) hapus atau turunkan permintaan di MPS; (2) jalankan MRP atau cek pesan Cancel; (3) cek kontrak pemasok untuk batas waktu pembatalan tanpa denda; (4) laporkan S_sisa ke bagian keuangan/penjualan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pesanan 30 unit panel dibatalkan. Komponen khusus Q_batal = 60 braket unik, namun 15 braket masih dibutuhkan untuk order lain minggu depan (R_aman = 15). Sisa berisiko usang S_sisa = 60 − 15 = 45 braket. Jika harga satuan Rp120.000, eksposur nilai stok = Rp5.400.000. Latihan: Pembatalan 20 unit pompa membebaskan 80 segel; order aktif lain menyerap 52 segel. Hitung S_sisa dan eksposur nilai bila harga satuan Rp40.000. Kunci: S_sisa = 28 segel; nilai = Rp1.120.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode akuntansi penghapusan buku persediaan usang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pesan Cancel Bab 4.E dan rekonsiliasi ECO Bab 3.E.</p>
  </details>
  <details>
  <summary><h3>E. Rapat Harian Tier-1 dan Pengendalian Revisi Jadwal</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada rapat harian tier-1 dan pengendalian revisi jadwal dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Merancang agenda rapat harian 15 menit (tier meeting) untuk menyelaraskan perencana, gudang, produksi, dan pemeliharaan terhadap deviasi jadwal. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Struktur papan visual (KPI kemarin, isu bahan hari ini, isu mesin, tindakan perbaikan dengan PIC dan tenggat); larangan mengubah jadwal berulang kali dalam satu hari.</p>
  <h4>Definisi &amp; notasi</h4><p>R_selesai = (jumlah tindakan perbaikan selesai tepat waktu / total tindakan terbuka) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur rapat 15 menit: (1) 3 menit review SA dan output kemarin; (2) 4 menit isu kekurangan bahan; (3) 4 menit isu mesin/mutu; (4) 4 menit penugasan tindakan hari ini tanpa perdebatan panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam satu bulan (22 hari kerja), rapat harian mencatat 40 tindakan perbaikan jadwal dan 34 selesai sesuai tenggat (R_selesai = 34/40 × 100% = 85,0%). Dari 6 yang tertunda, 4 berasal dari konfirmasi pemasok. Latihan: Dari 30 isu mingguan, 27 selesai tepat waktu. Hitung R_selesai dan jumlah isu terbuka. Kunci: 90,0%; 3 isu terbuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode fasilitasi SDM atau kepemimpinan organisasi luas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11; menjaga stabilitas sistem sebelum membahas System Nervousness di Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: System Nervousness, Safety Stock vs Safety Lead Time</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas masalah ketidakstabilan rencana MRP (system nervousness), pemicunya, serta perbandingan strategis penggunaan safety stock terhadap safety lead time sebagai peredam ketidakpastian.</p>
  <details>
  <summary><h3>A. Penyebab dan Pengukuran System Nervousness MRP</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada penyebab dan pengukuran system nervousness mrp dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Mengukur indeks nervousness jadwal MRP dan membedakan penyebab internal (lot-sizing, perubahan kecil MPS) dari penyebab eksternal (pembatalan mendadak). Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Bagaimana perubahan 1 unit di MPS level 0 berlipat ganda menjadi pergeseran besar tanggal dan kuantitas POR pada komponen level 2–3 (amplifikasi bullwhip di dalam pabrik).</p>
  <h4>Definisi &amp; notasi</h4><p>N_idx = Σ|POR_baru,t − POR_lama,t| / ΣPOR_lama,t × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit nervousness: (1) simpan snapshot POR minggu lalu; (2) bandingkan dengan POR hasil run MRP terbaru pada horizon 4 minggu ke depan; (3) hitung N_idx; (4) jika N_idx lebih dari 15%, telusuri item pemicu utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada horizon 4 minggu, total POR lama = 200 unit [50, 50, 50, 50]. Setelah revisi MPS kecil, POR baru menjadi [65, 35, 60, 40]. Selisih absolut = 15 + 15 + 10 + 10 = 50 unit. Maka N_idx = (50/200) × 100% = 25,0% (nervousness tinggi). Latihan: POR lama [40, 40, 40, 40] berubah menjadi [44, 36, 42, 38]. Hitung N_idx. Kunci: (4+4+2+2)/160 × 100% = 7,5% (stabil).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika sistem non-linear rantai pasok global.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi pagar waktu Bab 2.D ke seluruh level pohon produk.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Damping: Firm Planned Orders (FPO) dan Bucket Pagar</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada teknik damping: firm planned orders (fpo) dan bucket pagar dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menggunakan Firm Planned Order (FPO) untuk mengunci kuantitas dan tanggal pesanan kritis agar tidak diubah otomatis oleh MRP saat terjadi fluktuasi kecil. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan FPO (dikunci manual oleh perencana, tetap dibaca sebagai pasokan oleh MRP) vs Planned Order normal (bebas digeser) vs Scheduled Receipt (sudah dilepas ke lantai/pemasok).</p>
  <h4>Definisi &amp; notasi</h4><p>R_FPO = (jumlah order yang di-firm / total order dalam PTF) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemakaian FPO: (1) batasi FPO hanya di dalam zona slushy (antara DTF dan PTF) atau untuk order leher botol; (2) tinjau pesan pengecualian jika perubahan melebihi toleransi; (3) jangan membiarkan FPO melewati horizon tanpa tinjauan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di dalam horizon PTF 6 minggu terdapat 25 order perencanaan komponen utama. Perencana mengunci 8 order besar menggunakan FPO (R_FPO = 8/25 × 100% = 32,0%). Hasilnya indeks nervousness komponen terkait turun dari 22% menjadi 9%. Latihan: Dari 40 order di PTF, 10 dikunci FPO. Hitung R_FPO. Kunci: 25,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fitur damping otomatis vendor ERP spesifik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 12.A; dibandingkan dengan peredam berbasis buffer pada Subbab 12.C.</p>
  </details>
  <details>
  <summary><h3>C. Safety Stock (Kuantitas) versus Safety Lead Time (Waktu)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada safety stock (kuantitas) versus safety lead time (waktu) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menentukan kapan pabrik harus memasang safety stock (menghadapi ketidakpastian jumlah permintaan) versus safety lead time (menghadapi ketidakpastian waktu pasok). Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Prinsip klasik Whybark &amp; Williams: ketidakpastian kuantitas diredam dengan buffer kuantitas (SS), sedangkan ketidakpastian waktu kedatangan diredam dengan buffer waktu (SLT).</p>
  <h4>Definisi &amp; notasi</h4><p>SS = z × σ_d × akar(LT); SLT ≈ z × σ_LT (dibulatkan ke atas ke bucket MRP).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemilihan: (1) analisis akar keterlambatan historis: apakah sering meleset pada jumlah pesanan atau tanggal datang; (2) hitung σ_d dan σ_LT; (3) pasang SS untuk risiko lonjakan jumlah dan SLT untuk risiko telat kirim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemasok pelat selalu mengirim tepat 1.000 kg sesuai PO, tetapi tanggal tibanya bervariasi dengan simpangan σ_LT = 0,8 minggu. Untuk tingkat layanan 95% (z = 1,65), SLT = 1,65 × 0,8 = 1,32 → dibulatkan 2 minggu (tanpa menambah SS berlebih). Sebaliknya, item dengan permintaan acak σ_d = 10 unit/minggu dan LT tetap 4 minggu memakai SS = 1,65 × 10 × akar(4) = 33 unit. Latihan: σ_d = 15 unit/minggu, LT = 9 minggu, z = 1,65. Hitung SS. Kunci: 1,65 × 15 × 3 = 74,25 → 75 unit.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan fungsi buffer dalam konteks MRP; teori persediaan probabilistik penuh ada di Buku 65.</p>
  <h4>Keterkaitan</h4><p>Memakai konsep offsetting Bab 4.C; dilanjutkan dengan pengurangan double buffering Subbab 12.D.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Double Buffering pada BOM Bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada menghindari double buffering pada bom bertingkat dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung penumpukan persediaan pengaman yang berlebihan ketika setiap level BOM memasang SS dan SLT secara sendiri-sendiri. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa memasang buffer di level 0, 1, dan 2 sekaligus menggandakan modal kerja tanpa menaikkan layanan secara proporsional; konsep posisi buffer strategis di titik pemisahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai_buffer_total = Σ(SS_j × biaya_j); penghematan = (lama − terpusat) / lama × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit buffer: (1) petakan seluruh item yang memiliki SS lebih besar dari 0 atau SLT lebih besar dari 0; (2) tandai jalur induk-anak yang keduanya dibuffer; (3) pusatkan buffer pada produk jadi atau komponen leher botol yang memiliki LT terpanjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah rakitan memakai SS di level 0 (Rp50.000.000), level 1 (Rp30.000.000), dan level 2 (Rp20.000.000) dengan total Rp100.000.000. Setelah dipusatkan hanya di level 0 dan komponen impor kritis (total Rp62.000.000), modal kerja turun (100−62)/100 × 100% = 38,0%. Latihan: Total buffer di 3 level = Rp80 juta; setelah dirampingkan jadi Rp56 juta. Hitung persentase penghematan modal kerja. Kunci: (80−56)/80 × 100% = 30,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma optimasi DDMRP multi-echelon rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Subbab 12.C; menjadi dasar desain sistem tarik di Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Biaya Sistem Buffer terhadap Tingkat Layanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada evaluasi biaya sistem buffer terhadap tingkat layanan dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membandingkan tambahan biaya simpan buffer terhadap penurunan biaya kekurangan bahan (stockout/henti lini) untuk menetapkan target tingkat layanan realistis. Rujukan utama: [S1] [S3].</p>
  <h4>Poin bahasan</h4><p>Kurva eksponensial biaya SS saat tingkat layanan naik dari 95% ke 99,9% (z naik dari 1,65 ke 3,09); pentingnya membedakan target layanan item kritis vs non-kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔSS = (z_baru − z_lama) × σ_d × akar(LT); ΔBiaya = ΔSS × h_tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung ΔSS saat target layanan dinaikkan; (2) kalikan dengan biaya simpan tahunan per unit; (3) bandingkan dengan potensi penghematan biaya stockout.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk item dengan σ_d = 10 unit/minggu, LT = 4 minggu, h = Rp100.000/unit·tahun. Naik dari 95% (z = 1,65 → SS = 33) ke 99% (z = 2,33 → SS = 47) menambah ΔSS = 14 unit, biaya tambahan = Rp1.400.000/tahun. Naik lagi ke 99,9% (z = 3,09 → SS = 62) menambah 15 unit lagi (Rp1.500.000/tahun) hanya untuk 0,9% kenaikan layanan. Latihan: Hitung ΔSS bila z naik dari 1,65 ke 2,33 untuk σ_d = 20, LT = 4. Kunci: (2,33 − 1,65) × 20 × 2 = 27,2 → 28 unit.</p>
  <h4>Batas Cakupan</h4><p>Asumsi distribusi permintaan mendekati normal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12; menghubungkan MRP berbasis push dengan hibrida pull pada Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sistem Push (MRP), Pull (Kanban), dan Hibrida</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengontraskan perencanaan dorong berbasis jadwal (MRP) dengan kendali tarik berbasis konsumsi (Kanban/CONWIP), serta merancang arsitektur hibrida di pabrik modern.</p>
  <details>
  <summary><h3>A. Karakteristik Operasional Push versus Pull</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada karakteristik operasional push versus pull dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membandingkan mekanisme pemicu rilis kerja, batas WIP, dan respons terhadap gangguan antara sistem dorong (MRP) dan sistem tarik (Kanban). Rujukan utama: [S3] [S4].</p>
  <h4>Poin bahasan</h4><p>Prinsip utama Hopp &amp; Spearman: sistem pull secara eksplisit membatasi jumlah WIP, sedangkan sistem push menetapkan jadwal rilis tanpa batas WIP keras.</p>
  <h4>Definisi &amp; notasi</h4><p>WIP_maks_kanban = n_kartu × ukuran_wadah; WIP_push tidak berbatas atas tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi kecocokan: (1) periksa stabilitas permintaan (CV); (2) periksa variasi SKU; (3) periksa konsistensi lead time pemasok; (4) terapkan pull pada item repetitif stabil dan push pada item kustom/musiman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lini baut standar menggunakan 8 kartu kanban dengan ukuran wadah 250 buah. WIP maksimum di lantai terkunci pada 8 × 250 = 2.000 buah. Sebaliknya, pada sistem push tanpa batas, ketika mesin hilir macet 2 hari, input terus mendorong masuk hingga WIP mencapai 4.500 buah (naik 125%). Latihan: Sistem kanban memakai 6 wadah berisi 100 unit. Hitung WIP maksimumnya. Kunci: 600 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain visual kartu fisik atau e-kanban.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pemahaman batas WIP Hukum Little dari Bab 10.C.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Jumlah Kartu Kanban Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada perhitungan jumlah kartu kanban sederhana dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung jumlah kartu kanban yang diperlukan untuk menyangga konsumsi selama waktu siklus pengisian ulang ditambah faktor pengaman. Rujukan utama: [S3] [S4].</p>
  <h4>Poin bahasan</h4><p>Perbedaan kanban produksi dan kanban penarikan; dampak pemangkasan lead time isi ulang terhadap penurunan jumlah kartu (penurunan WIP).</p>
  <h4>Definisi &amp; notasi</h4><p>K = ceil([d × LT × (1 + α)] / C); d = laju permintaan/hari; LT = lead time isi ulang (hari); α = faktor pengaman; C = kapasitas wadah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) hitung kebutuhan selama waktu isi ulang d × LT; (2) kalikan (1 + α) untuk penyangga; (3) bagi dengan kapasitas wadah C; (4) bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Permintaan braket d = 120 unit/hari, LT isi ulang = 1,5 hari, α = 0,20, kapasitas kotak C = 50 unit. Maka K = ceil([120 × 1,5 × 1,20] / 50) = ceil(216 / 50) = ceil(4,32) = 5 kartu. Latihan: Jika LT berhasil dipangkas menjadi 1 hari dengan parameter lain tetap, berapa jumlah kartu baru? Kunci: ceil(144 / 50) = 3 kartu (WIP turun 40%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi permintaan cukup rata untuk menjaga aliran stabil.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 13.A; menjadi dasar arsitektur hibrida MRP+Kanban pada Subbab 13.C.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Hibrida: MRP untuk Pengadaan, Kanban untuk Lantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada arsitektur hibrida: mrp untuk pengadaan, kanban untuk lantai dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Merancang model hibrida di mana MRP merencanakan pembelian bahan jangka panjang sementara Kanban mengendalikan pergerakan di lini perakitan harian. Rujukan utama: [S1] [S3].</p>
  <h4>Poin bahasan</h4><p>Mengapa banyak pabrik manufaktur diskrit menggabungkan keduanya (MRP kuat melihat ke depan, Kanban kuat mengeksekusi cepat tanpa birokrasi WO harian).</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan transaksi WO = N_WO_harian_awal − N_WO_harian_hibrida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain hibrida: (1) tetap jalankan MPS dan MRP untuk bahan baku impor/lead time panjang; (2) tetapkan titik pemisah (supermarket) di hulu perakitan; (3) gunakan kartu kanban/two-bin dari supermarket ke stasiun kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik memiliki 450 SKU komponen. Sebanyak 300 SKU adalah baut/mur murah (nilai 10% biaya bahan) yang diubah ke kanban two-bin, sedangkan 150 SKU utama tetap dikelola MRP. Beban transaksi perencanaan harian turun dari 120 WO/hari menjadi 36 WO/hari (hemat 70,0%). Latihan: Dari 600 SKU, 420 pindah ke kanban dan 180 tetap MRP. Hitung persentase SKU yang disederhanakan. Kunci: 420/600 × 100% = 70,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi fisik tata letak rak supermarket lean.</p>
  <h4>Keterkaitan</h4><p>Memadukan kekuatan MRP Bab 4 dengan disiplin tarik Subbab 13.B.</p>
  </details>
  <details>
  <summary><h3>D. CONWIP (Constant Work-in-Process) sebagai Alternatif Pull</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada conwip (constant work-in-process) sebagai alternatif pull dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membandingkan mekanisme kartu umum CONWIP terhadap kartu spesifik per SKU (Kanban) pada pabrik dengan bauran produk tinggi. Rujukan utama: [S3].</p>
  <h4>Poin bahasan</h4><p>Mengapa CONWIP hanya mengizinkan satu job baru masuk setiap kali satu job selesai keluar (menjaga WIP total konstan tanpa perlu stok khusus tiap SKU); cocok untuk lini MTO.</p>
  <h4>Definisi &amp; notasi</h4><p>WIP_CONWIP = TH_target × CT_target; kartu kembali ke awal lintasan saat job selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penetapan kartu CONWIP: (1) hitung throughput sasaran lini; (2) ukur waktu siklus efektif tanpa antre berlebih; (3) kalikan untuk menentukan jumlah total slot/kartu CONWIP aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lini fabrikasi kustom melayani 50 jenis produk sehingga tidak cocok memakai supermarket kanban. Target TH = 8 order/hari dan target CT = 3 hari → batas CONWIP = 8 × 3 = 24 order aktif. Setiap kali 1 order dikirim, 1 order baru boleh dirilis dari antrean MRP. Latihan: Jika TH naik ke 10 order/hari dan target CT tetap 3 hari, berapa kartu CONWIP yang dibutuhkan? Kunci: 30 kartu.</p>
  <h4>Batas Cakupan</h4><p>Konsep kontrol aliran CONWIP tingkat perencanaan; tidak membahas rekayasa otomasi tag RFID.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi pull Subbab 13.B–13.C untuk lingkungan MTO Bab 1.C.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Strategi Perencanaan per Kelas Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada memilih strategi perencanaan per kelas produk dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun matriks penugasan sistem (MRP murni, MRP+Kanban, atau MRP+CONWIP) berdasarkan kombinasi volume dan keragaman produk pabrik. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Strategi diferensiasi dalam satu atap: tidak semua produk di satu pabrik harus memakai mekanisme eksekusi yang sama; tata kelola peninjauan bauran tiap semester.</p>
  <h4>Definisi &amp; notasi</h4><p>Porsi nilai SKU = (nilai konsumsi kelas / total nilai konsumsi pabrik) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur segmentasi: (1) klasifikasi SKU berdasarkan volume tahunan dan CV permintaan; (2) tugaskan MRP+Kanban untuk volume tinggi/CV rendah; (3) tugaskan MRP+CONWIP untuk volume sedang/banyak varian; (4) tugaskan MRP penuh untuk proyek/kustom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari total belanja bahan Rp10 miliar/tahun: Kelas X (stabil, volume tinggi) bernilai Rp6 miliar (60%) memakai MRP+Kanban; Kelas Y (sedang, banyak varian) Rp2,5 miliar (25%) memakai MRP+CONWIP; Kelas Z (kustom jarang) Rp1,5 miliar (15%) memakai MRP murni. Latihan: Total belanja Rp8 miliar dengan distribusi Kelas X Rp4 miliar, Kelas Y Rp2,4 miliar, Kelas Z Rp1,6 miliar. Hitung porsi persen masing-masing. Kunci: X = 50,0%, Y = 30,0%, Z = 20,0%.</p>
  <h4>Batas Cakupan</h4><p>Segmentasi konseptual operasi; analisis klasifikasi ABC persediaan rinci ada di Buku 65.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13; menjadi pengantar menuju studi kasus perhitungan MRP terintegrasi di Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Perhitungan MRP Terintegrasi (Multi-Level)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan satu studi kasus perhitungan MRP bertingkat dari ujung ke ujung—dari MPS produk jadi hingga bahan baku level 2, termasuk lot-sizing, offsetting, dan cek kapasitas CRP.</p>
  <details>
  <summary><h3>A. Definisi Produk Kasus, Pohon BOM, dan Data Master</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada definisi produk kasus, pohon bom, dan data master dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menetapkan struktur produk lengkap sebuah unit Pompa Sentrifugal Mini (PSM-100) dengan 2 level BOM, data stok awal, LT, SS, dan aturan lot. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Komposisi PSM-100 (level 0): 1 Rakitan Rumah Pompa (level 1), 1 Poros Baja (level 1), dan 2 Baut Pengikat M10 (level 1). Rakitan Rumah Pompa membutuhkan 1 Pelat Cor (level 2) dan 2 Baut M10 (sehingga LLC Baut M10 = 2).</p>
  <h4>Definisi &amp; notasi</h4><p>LLC(PSM-100) = 0; LLC(Rumah) = 1; LLC(Poros) = 1; LLC(Pelat) = 2; LLC(Baut M10) = 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah validasi input kasus: (1) pastikan seluruh item memiliki LT, lot rule, POH_0, SS; (2) verifikasi LLC terbesar bagi Baut M10; (3) periksa MPS horizon 6 minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MPS PSM-100 selama 6 minggu adalah [0, 20, 0, 30, 10, 40] unit. Stok awal POH_0 = 20, SS = 0, LT = 1 minggu, L4L. Maka kebutuhan kotor minggu 1–6 langsung menghasilkan kebutuhan bersih di minggu 4 (30), minggu 5 (10), dan minggu 6 (40), sehingga POR dilepas minggu 3 (30), 4 (10), dan 5 (40). Latihan: Jika ada tambahan SR = 10 unit PSM-100 di minggu 4, hitung ulang NR minggu 4–6. Kunci: NR minggu 4 = 20, minggu 5 = 10, minggu 6 = 40.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus simulasi edukatif dengan angka bulat untuk kemudahan verifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan struktur Bab 2, 3, dan 4 ke dalam satu kasus terpadu.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan MRP Level 0 (PSM-100) dan Level 1 (Rumah Pompa)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada perhitungan mrp level 0 (psm-100) dan level 1 (rumah pompa) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung baris GR, SR, POH, NR, PORec, dan POR secara lengkap untuk produk jadi PSM-100 dan sub-perakitan Rumah Pompa. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Penerusan POR PSM-100 minggu [3, 4, 5] = [30, 10, 40] menjadi GR Rumah Pompa pada minggu yang sama; penerapan lot FOQ = 40 unit dan LT = 1 minggu pada Rumah Pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>POH_t = POH_{t−1} + SR_t + PORec_t − GR_t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung level 1: (1) salin POR PSM-100 ke GR Rumah Pompa; (2) gunakan POH_0 = 15, SR = 0, SS = 5; (3) picu FOQ = 40 setiap stok sementara kurang dari 5; (4) geser mundur LT = 1 minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rumah Pompa GR [0, 0, 30, 10, 40, 0], POH_0 = 15, SS = 5, FOQ = 40. Minggu 1–2: POH = 15. Minggu 3: 15 − 30 = −15 (kurang dari 5) → PORec = 40, POH = 25, POR minggu 2 = 40. Minggu 4: 25 − 10 = 15. Minggu 5: 15 − 40 = −25 → PORec = 40, POH = 15, POR minggu 4 = 40. Minggu 6: POH = 15. Latihan: Jika SS Rumah Pompa dinaikkan ke 10, apakah POH minggu 4 (15) masih aman? Kunci: Ya, 15 ≥ 10 (tidak memicu lot baru).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan faktor scrap tambahan pada tahap awal ini (dibahas terpisah di Subbab 14.F).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 14.A; meledakkan POR ke level 2 pada Subbab 14.D.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan MRP Level 1: Poros Baja dengan Safety Stock</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada perhitungan mrp level 1: poros baja dengan safety stock dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun tabel MRP Poros Baja (q = 1 per PSM-100) dengan aturan L4L, LT = 2 minggu, dan adanya Scheduled Receipt terbuka. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Interaksi SR terbuka dengan pengurangan kebutuhan bersih; identifikasi apakah ada pelepasan pesanan past due (sebelum minggu 1).</p>
  <h4>Definisi &amp; notasi</h4><p>POR_t = PORec_{t+2}; jika t+2 = 2, maka POR = minggu 0 (segera).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) isi GR [0, 0, 30, 10, 40, 0]; (2) masukkan POH_0 = 10, SR minggu 2 = 20, SS = 5; (3) hitung netting dan offset LT = 2 minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Minggu 1: POH = 10. Minggu 2: POH = 10 + 20 = 30. Minggu 3: GR = 30 → POH = 0 (kurang dari SS = 5) → NR = 5, PORec = 5, POH = 5, POR minggu 1 = 5. Minggu 4: GR = 10 → NR = 10, PORec = 10, POR minggu 2 = 10. Minggu 5: GR = 40 → NR = 40, PORec = 40, POR minggu 3 = 40. Latihan: Jika SR minggu 2 turun menjadi 15 unit, hitung ulang PORec minggu 3. Kunci: POH minggu 2 = 25; stok sementara minggu 3 = 25 − 30 = −5; NR = 5 − (−5) = 10 → PORec = 10.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan satu pemasok baja tanpa pemecahan kuantitas.</p>
  <h4>Keterkaitan</h4><p>Berdampingan dengan Rumah Pompa Subbab 14.B; memasok data beban CRP Subbab 14.E.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan MRP Level 2: Pelat Cor dan Baut M10 (Multi-Induk)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada perhitungan mrp level 2: pelat cor dan baut m10 (multi-induk) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menghitung MRP level 2 untuk Pelat Cor dan menggabungkan kebutuhan Baut M10 dari dua induk berbeda pada LLC = 2. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Demonstrasi nyata mengapa LLC = 2 mencegah kesalahan netting ganda pada Baut M10 (2 baut dari PSM-100 + 2 baut dari Rumah Pompa).</p>
  <h4>Definisi &amp; notasi</h4><p>GR_Baut,t = 2 × POR_PSM,t + 2 × POR_Rumah,t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah gabung multi-induk: (1) kalikan POR Rumah Pompa [0, 40, 0, 40, 0, 0] dengan 1 untuk GR Pelat Cor; (2) jumlahkan kontribusi POR PSM [0, 0, 30, 10, 40, 0]×2 dan POR Rumah×2 untuk GR Baut M10.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: GR Baut M10: minggu 2 = 0 + 2(40) = 80; minggu 3 = 2(30) + 0 = 60; minggu 4 = 2(10) + 2(40) = 100; minggu 5 = 2(40) + 0 = 80. Total 6 minggu = 320 baut. Dengan POH_0 = 150, FOQ = 100, LT = 1 minggu: minggu 2 POH = 70; minggu 3 POH = 10; minggu 4 butuh 100 (sisa −90) → PORec = 100, POH = 10, POR minggu 3 = 100; minggu 5 → PORec = 100, POH = 30, POR minggu 4 = 100. Latihan: Hitung total baut yang tersisa di akhir minggu 6. Kunci: 30 baut.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kemasan kotak pemasok baut adalah 100 buah/kotak.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung aturan LLC Bab 3.B dalam kalkulasi multi-level.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Kelayakan Kapasitas (CRP) atas Hasil Kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada verifikasi kelayakan kapasitas (crp) atas hasil kasus dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Memeriksa beban jam mesin bubut dan perakitan atas seluruh POR kasus PSM-100 untuk memvalidasi kelayakan jadwal sebelum dieksekusi. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Penerjemahan POR Rumah Pompa dan Poros Baja ke jam mesin menggunakan routing sederhana; penemuan potensi overload pada minggu ke-3.</p>
  <h4>Definisi &amp; notasi</h4><p>L_t = Σ(t_setup + POR_j,t × t_run,j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah CRP: (1) gunakan data routing: Rumah Pompa butuh 0,8 jam/unit di Perakitan (setup 1 jam); Poros butuh 0,5 jam/unit di Bubut (setup 0,5 jam); (2) hitung beban minggu 1–5; (3) bandingkan dengan kapasitas efektif 35 jam/minggu (Perakitan) dan 20 jam/minggu (Bubut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di Perakitan (K_eff = 35 jam), minggu 2 memuat POR Rumah Pompa = 40 unit → beban = 1 + 40(0,8) = 33 jam (utilisasi 94,3%, aman). Di Bubut (K_eff = 20 jam), minggu 3 memuat POR Poros = 40 unit → beban = 0,5 + 40(0,5) = 20,5 jam (utilisasi 102,5%, overload 0,5 jam). Latihan: Jika setup bubut berhasil dipersingkat menjadi 0,25 jam, berapa utilisasi minggu 3? Kunci: (0,25 + 20) / 20 × 100% = 101,3% (masih perlu lembur 0,25 jam).</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan kelayakan satu mesin kritis per stasiun.</p>
  <h4>Keterkaitan</h4><p>Menguji hasil Subbab 14.B–14.D dengan metode CRP Bab 6.A.</p>
  </details>
  <details>
  <summary><h3>F. Uji Sensitivitas: Pengaruh Perubahan Scrap dan Lead Time</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada uji sensitivitas: pengaruh perubahan scrap dan lead time dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menguji seberapa besar lonjakan kebutuhan bahan dan pergeseran tanggal rilis bila scrap Pelat Cor naik 5% atau LT impor bertambah 1 minggu. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Pemahaman bahwa ketidakakuratan parameter kecil pada BOM/master item menghasilkan kekurangan kronis yang sulit dideteksi bila tidak diaudit.</p>
  <h4>Definisi &amp; notasi</h4><p>GR_baru = ceil(GR_lama / (1 − s)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji sensitivitas: (1) naikkan scrap Pelat Cor s = 5% pada GR = 40 unit; (2) tambah LT menjadi 2 minggu; (3) bandingkan POR baru terhadap POR lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa scrap, PORec Pelat Cor = 40 unit pada minggu 2 dan 4. Dengan scrap s = 5% (0,05), kebutuhan bruto = ceil(40 / 0,95) = ceil(42,11) = 43 unit (+3 pelat per lot, +6 pelat untuk 2 lot). Jika LT naik dari 1 ke 2 minggu, pelepasan minggu 2 bergeser menjadi minggu 0 (segera/past due). Latihan: Jika scrap = 10% pada lot 40 unit, berapa kebutuhan bruto pelat? Kunci: ceil(40 / 0,90) = 45 pelat.</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas lokal satu parameter pada satu waktu.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 14; menyiapkan pembahasan integrasi sistem pada Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: ERP sebagai Integrator Perencanaan (Pengantar Konseptual)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana ERP menyatukan data master, MPS, MRP, pembelian, gudang, dan penjadwalan dalam satu basis data terpadu tanpa membahas detail implementasi perangkat lunak atau pemilihan vendor.</p>
  <details>
  <summary><h3>A. Satu Sumber Kebenaran (Single Source of Truth) Data Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada satu sumber kebenaran (single source of truth) data manufaktur dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menjelaskan aliran transaksi terpadu antara modul penjualan, PPIC, pembelian, gudang, produksi, dan keuangan sehingga menghilangkan spreadsheet terpisah. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Mengapa duplikasi spreadsheet lokal memicu bentrok versi BOM, stok ganda, dan jadwal tidak sinkron; konsep transaksi real-time bagi akurasi IRA dan ATP.</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi informasi L_info = t_catat − t_kejadian; target operasi sehat mendekati 0 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit integrasi konseptual: (1) petakan perpindahan data manual antar-departemen; (2) hitung jam jeda L_info; (3) identifikasi titik salah ketik ulang data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum integrasi, transaksi pemakaian bahan dicatat di kertas lalu diketik ulang ke spreadsheet setiap 3 hari (L_info = 72 jam). Dalam 3 hari tersebut, laju pemakaian 40 unit/hari membuat catatan stok sistem meleset 120 unit. Dengan pencatatan real-time, selisih jeda waktu turun ke mendekati 0. Latihan: Jika pabrik memproses 600 transaksi/minggu dan 3% mengalami salah ketik manual, berapa transaksi rusak per bulan (4 minggu)? Kunci: 600 × 4 × 0,03 = 72 transaksi rusak.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; tidak membahas arsitektur server, kode program, atau merek ERP tertentu.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan konteks evolusi ERP Bab 1.D menjadi peta aliran informasi.</p>
  </details>
  <details>
  <summary><h3>B. Siklus Order-to-Cash (O2C) dan Procure-to-Pay (P2P)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada siklus order-to-cash (o2c) dan procure-to-pay (p2p) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Memetakan bagaimana pesanan pelanggan (O2C) memicu MPS/MRP dan melahirkan kebutuhan pembelian (P2P) dalam satu rantai transaksi otomatis. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Titik temu O2C dan P2P di mesin MRP; konversi otomatis Purchase Requisition (PR) hasil MRP menjadi Purchase Order (PO) setelah persetujuan pembelian.</p>
  <h4>Definisi &amp; notasi</h4><p>Lead time administrasi PR-to-PO = t_PO − t_PR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penelusuran: (1) pesanan masuk mengurangi ATP; (2) MRP memicu PR pada tanggal POR; (3) bagian pembelian memverifikasi harga dan merilis PO; (4) penerimaan barang memperbarui SR menjadi stok bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Waktu proses internal dari PR terbit hingga PO dikirim ke pemasok adalah 4 hari kerja. Bila komponen punya LT total 20 hari kerja, 4/20 = 20,0% waktu tunggu habis hanya di meja administrasi. Pemangkasan persetujuan menjadi 1 hari menghemat 3 hari lead time total. Latihan: Jika LT fisik pemasok 12 hari dan administrasi PR-to-PO 3 hari, berapa persen porsi administrasi? Kunci: 3 / (12 + 3) × 100% = 20,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fitur persetujuan finansial akuntansi atau integrasi pajak e-faktur.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ATP Bab 2.C dan POR Bab 4.A ke alur kerja lintas bagian.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan ERP dengan APS dan MES (Posisi Lapisan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada hubungan erp dengan aps dan mes (posisi lapisan) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membedakan peran lapisan ERP (perencanaan menengah/transaksi), APS (optimasi penjadwalan terbatas cepat), dan MES (eksekusi dan pencatatan lantai real-time). Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Keterbatasan mesin penjadwalan standar ERP yang sering masih infinite; alasan pabrik kompleks menambahkan modul APS dan menghubungkan mesin lewat MES.</p>
  <h4>Definisi &amp; notasi</h4><p>Horizon kerja: ERP (minggu–bulan), APS (hari–minggu), MES (detik–shift).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan lapisan: (1) tempatkan transaksi stok, PO, dan MRP pada ERP; (2) tempatkan pengurutan slot finite pada APS/papan jadwal; (3) tempatkan pencatatan mulai/selesai job dan status mesin pada MES.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pabrik mengolah 180 order aktif. Pemutakhiran jadwal manual dari laporan shift membutuhkan 2 jam setiap pagi (10 jam/minggu). Dengan jembatan umpan balik MES ke papan jadwal, pemutakhiran berlangsung otomatis sehingga waktu perencana bergeser ke analisis deviasi. Latihan: Tentukan lapisan tepat (ERP, APS, atau MES) untuk: (a) penerbitan PO bahan, (b) optimasi urutan warna cat, (c) hitungan siklus otomatis sensor mesin. Kunci: (a) ERP, (b) APS, (c) MES.</p>
  <h4>Batas Cakupan</h4><p>Batas arsitektur fungsional; tidak membahas protokol OPC-UA/MQTT rinci atau pemilihan vendor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 (FCS) dan Bab 10 (Shop Floor Control).</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan MRP Regeneratif versus Net Change</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada perbedaan mrp regeneratif versus net change dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membandingkan frekuensi dan beban komputasi eksekusi MRP regeneratif (hitung ulang seluruh pohon produk) terhadap MRP net change (hitung ulang hanya item yang berubah). Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa MRP regeneratif biasanya dijalankan mingguan saat akhir pekan untuk stabilitas, sedangkan net change dapat dijalankan harian untuk item kritis namun rentan memperparah nervousness.</p>
  <h4>Definisi &amp; notasi</h4><p>R_ubah = (jumlah item berubah / total item aktif) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan mode: (1) bila R_ubah lebih dari 20% dalam sehari, regeneratif lebih efisien dan konsisten; (2) bila R_ubah di bawah 5% dan butuh respons cepat, net change layak dipakai dengan pagar DTF/FPO ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik memiliki 4.000 item aktif. Dalam satu hari terjadi perubahan pada 160 item. R_ubah = (160/4.000) × 100% = 4,0% (cocok untuk net change harian bila DTF terkunci). Pada akhir pekan ketika jadwal baru turun, perubahan mencapai 1.200 item (30,0%) sehingga dijalankan regeneratif penuh. Latihan: Dari 2.500 item, 625 item berubah akibat revisi MPS bulanan. Hitung R_ubah dan mode yang tepat. Kunci: 25,0% → jalankan MRP regeneratif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi teknis job scheduler basis data ERP.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas sistem Bab 12 dengan mekanisme eksekusi komputer.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Organisasi Sebelum Otomasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada daftar periksa kesiapan organisasi sebelum otomasi dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun checklist pra-kondisi non-teknis (akurasi data, kejelasan aturan lot, disiplin penutupan WO, pagar waktu) yang wajib lulus sebelum pabrik memercayai keluaran MRP terintegrasi. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Prinsip garbage in, garbage out: ERP secanggih apa pun akan mempercepat kesalahan jika IRA rendah, BOM usang, dan tidak ada disiplin DTF.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kesiapan = (jumlah kriteria lulus / total kriteria wajib) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah asesmen mandiri: (1) uji IRA ≥ 95%; (2) uji akurasi BOM ≥ 98%; (3) uji ketepatan routing ≥ 90%; (4) pastikan ada aturan lot dan pagar DTF terdokumentasi; (5) pastikan rapat pengecualian berjalan rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik menilai 10 kriteria pra-kondisi dan baru memenuhi 7 kriteria (skor 70,0%), dengan kekurangan pada IRA (89%), akurasi BOM (93%), dan aturan DTF belum disepakati. Tiga hal tersebut wajib diperbaiki sebelum beralih ke otomasi MRP. Latihan: Dari 12 kriteria pra-kondisi, 9 lulus dan 3 gagal. Hitung skor kesiapan. Kunci: (9/12) × 100% = 75,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek implementasi ERP, RFP, atau migrasi server.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15; menjadi jembatan ke pengukuran kinerja dan tata kelola data di Bab 16.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Audit Kualitas Data dan KPI Perencanaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan indikator kinerja utama (KPI) fungsi perencanaan produksi, prosedur cycle count berkelanjutan, serta audit akurasi BOM dan lead time.</p>
  <details>
  <summary><h3>A. Cycle Counting Berbasis Kelas ABC untuk Menjaga IRA</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada cycle counting berbasis kelas abc untuk menjaga ira dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Merancang jadwal perhitungan fisik bergilir (cycle counting) berbasis nilai dan frekuensi gerak barang untuk menjaga IRA ≥ 95% tanpa menutup pabrik. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan physical inventory tahunan (menghentikan operasi, mahal, rawan salah) terhadap cycle counting harian; frekuensi hitung lebih tinggi bagi item kelas A.</p>
  <h4>Definisi &amp; notasi</h4><p>N_hitung/hari = Σ(N_i × f_i) / H_kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penjadwalan: (1) kelompokkan item ke kelas A, B, C; (2) tetapkan frekuensi tahunan f_A = 12×, f_B = 4×, f_C = 1×; (3) bagi total hitungan tahunan dengan hari kerja setahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gudang memiliki 100 item A (hitung 12×/thn = 1.200), 300 item B (4×/thn = 1.200), dan 1.000 item C (1×/thn = 1.000). Total = 3.400 hitungan/tahun. Dengan 250 hari kerja/tahun, beban tim gudang = 3.400 / 250 = 13,6 → 14 item/hari. Latihan: Item A = 80 (12×), B = 200 (4×), C = 600 (1×), hari kerja = 240. Hitung target hitungan per hari. Kunci: (960+800+600)/240 = 2.360/240 = 9,8 → 10 item/hari.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan operasional cycle count untuk menjaga input MRP; tidak membahas akuntansi valuasi persediaan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan ambang IRA Bab 1.E dengan sistem pemeliharaan berkelanjutan.</p>
  </details>
  <details>
  <summary><h3>B. Audit Akurasi BOM dan Pembersihan Phantom Error</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada audit akurasi bom dan pembersihan phantom error dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Melaksanakan audit sampel perakitan fisik dibandingkan struktur BOM sistem untuk menekan kesalahan kuantitas, komponen hilang, atau duplikasi phantom. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Metode teardown audit atau pendampingan perakitan satu unit contoh; definisi kesalahan kritis (menghentikan lini) vs minor (toleransi kecil).</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi BOM = (N_BOM_cocok / N_BOM_audit) × 100%; target ≥ 98%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) pilih 25–50 BOM produk aktif secara acak atau dari daftar WO bermasalah; (2) periksa daftar barang fisik di lantai terhadap sistem; (3) catat setiap selisih item/qty/satuan ukur; (4) terbitkan ECO koreksi bila ditemukan cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 50 BOM sub-perakitan yang diaudit bersama supervisor, 47 cocok sempurna dan 3 memiliki selisih kuantitas baut atau salah kode revisi. Akurasi BOM = (47/50) × 100% = 94,0% (perlu program perbaikan menuju ≥ 98%). Latihan: Audit 40 BOM menemukan 39 akurat penuh. Hitung akurasi BOM. Kunci: 97,5% (masih selisih 0,5 poin di bawah target 98%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gambar teknik detail CAD.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan ledakan bertingkat Bab 3 dan 4.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi Lead Time Aktual versus Lead Time Sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada kalibrasi lead time aktual versus lead time sistem dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Membandingkan lead time historis aktual pemasok dan produksi terhadap angka statis pada master item untuk menghilangkan bias pengiriman. Rujukan utama: [S1] [S3].</p>
  <h4>Poin bahasan</h4><p>Bahaya lead time terlalu optimistis (order selalu telat) maupun terlalu pesimistis (stok membengkak, WIP naik); metode rata-rata bergerak berbobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias LT = LT_aktual − LT_sistem; simpangan relatif = (LT_aktual − LT_sistem) / LT_sistem × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kalibrasi kuartalan: (1) tarik tanggal rilis PO/WO dan tanggal masuk gudang 10 transaksi terakhir; (2) hitung rata-rata dan simpangan baku LT aktual; (3) perbarui master item bila selisih relatif lebih dari 15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Komponen impor tercatat LT_sistem = 20 hari kerja. Dari 10 kedatangan terakhir, rata-rata LT_aktual = 25 hari kerja. Bias = +5 hari (+25,0%, melebihi batas 15%) sehingga master item wajib diperbarui menjadi 25 hari kerja (atau ditambah SLT). Latihan: Master item mencatat LT = 10 hari, rata-rata aktual 12 hari. Hitung bias dan simpangan relatif. Kunci: +2 hari (+20,0%, perlu revisi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penalti finansial SLA pemasok.</p>
  <h4>Keterkaitan</h4><p>Memperbaiki parameter offsetting Bab 4.C dan buffer SLT Bab 12.C.</p>
  </details>
  <details>
  <summary><h3>D. KPI Fungsi Perencanaan: MPS Adherence, Inventory Turns, dan OTIF</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada kpi fungsi perencanaan: mps adherence, inventory turns, dan otif dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun dasbor KPI terintegrasi yang menyeimbangkan pelayanan pelanggan (OTIF), stabilitas jadwal (MPS Adherence), dan efisiensi modal kerja (Inventory Turns). Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Mengapa mengejar satu KPI saja merusak keseimbangan (mis. mengejar OTIF 100% dengan menumpuk stok besar sehingga Inventory Turns hancur).</p>
  <h4>Definisi &amp; notasi</h4><p>Inventory Turns = HPP_tahunan / rata-rata_nilai_persediaan; MPS_Adh = (aktual / rencana) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah rekap bulanan: (1) hitung OTIF dari tanggal janji ATP; (2) hitung MPS Adherence per minggu; (3) hitung Inventory Turns dari nilai bahan + WIP + barang jadi; (4) bahas tren tiga bulan terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: HPP tahunan pabrik = Rp36 miliar dan rata-rata persediaan = Rp6 miliar, maka Inventory Turns = 36 / 6 = 6,0 kali/tahun (setara 365/6 = 60,8 hari persediaan). Jika rencana MPS = 500 unit dan aktual selesai = 475 unit, MPS Adherence = 95,0%. Latihan: HPP = Rp24 miliar, rata-rata persediaan = Rp3 miliar. Hitung Inventory Turns dan hari persediaan (asumsi 365 hari). Kunci: 8,0 kali/tahun; 45,6 hari.</p>
  <h4>Batas Cakupan</h4><p>Rasio efisiensi operasional perencanaan; tidak membahas analisis rasio likuiditas akuntansi penuh.</p>
  <h4>Keterkaitan</h4><p>Menyambung KPI harian lantai Bab 9.E ke level manajemen perencanaan.</p>
  </details>
  <details>
  <summary><h3>E. Standar Operasional dan Pelatihan Ulang Perencana (PPIC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada standar operasional dan pelatihan ulang perencana (ppic) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun rutinitas kerja standar (daily/weekly/monthly) perencana produksi agar keputusan jadwal konsisten lintas individu dan shift. Rujukan utama: [S2] [S4].</p>
  <h4>Poin bahasan</h4><p>Daftar tugas harian (eksekusi action message, cek bahan WO besok), mingguan (MPS, CRP, audit FPO), dan bulanan (kalibrasi LT, review aturan lot, rekonsiliasi S&amp;OP).</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan rutinitas (%) = (cek terjadwal yang terlaksana / total cek) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah standarisasi: (1) dokumentasikan prosedur penanganan tiap pesan pengecualian; (2) siapkan cadangan perencana (cross-training) untuk menghindari ketergantungan satu orang; (3) lakukan tinjauan silang mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam satu bulan (20 hari kerja), perencana menjalankan 18 dari 20 cek action message harian (kepatuhan = 90,0%) dan 4 dari 4 tinjauan CRP mingguan (100%). Dua hari yang terlewat bertepatan dengan cuti sebelum cross-training dijalankan. Latihan: Jika dari 22 hari kerja hanya 16 cek harian dijalankan, hitung kepatuhan rutinitas. Kunci: 72,7%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur remunerasi atau evaluasi HR umum.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16; memperkuat dasar praktik terbaik sebelum melihat perangkap nyata di Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Diagnosis Kegagalan Umum dan Perangkap Perencanaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kegagalan paling sering pada implementasi MRP dan penjadwalan di pabrik nyata beserta cara mendiagnosis gejala dan memulihkannya secara bertahap.</p>
  <details>
  <summary><h3>A. Sindrom Spreadsheet Bayangan (Shadow Spreadsheets)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada sindrom spreadsheet bayangan (shadow spreadsheets) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Mengidentifikasi alasan perencana meninggalkan sistem MRP resmi menuju spreadsheet pribadi dan menyusun langkah pemulihan kepercayaan terhadap data master. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Gejala (angka ERP dan spreadsheet selalu beda), akar masalah (IRA rendah, LT ngawur, aturan lot tidak disetel), dan bahaya duplikasi data saat personel pindah kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio bypass = (keputusan beli/produksi dari luar sistem / total keputusan) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemulihan: (1) inventarisasi semua spreadsheet perencanaan yang aktif; (2) identifikasi fitur atau data yang dianggap kurang di ERP; (3) perbaiki akar data tersebut dalam 30 hari; (4) hentikan penggunaan spreadsheet bayangan secara bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 80 keputusan PO bulanan, 28 dihitung ulang manual di spreadsheet pribadi karena tim ragu dengan stok gudang. Rasio bypass = 28/80 × 100% = 35,0%. Setelah cycle count mengangkat IRA ke 96%, rasio bypass turun menjadi 4/80 = 5,0%. Latihan: 120 keputusan produksi, 48 memakai hitungan luar sistem. Hitung rasio bypass. Kunci: 40,0%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada disiplin proses perencanaan, bukan audit keamanan TI.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung dengan kesiapan organisasi Bab 15.E.</p>
  </details>
  <details>
  <summary><h3>B. Lead Time Membengkak dan Lingkaran Setan (Lead Time Syndrome)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada lead time membengkak dan lingkaran setan (lead time syndrome) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menganalisis bagaimana reaksi menaikkan parameter LT saat terjadi keterlambatan justru memicu kelebihan order dan antrean makin panjang di lantai pabrik. Rujukan utama: [S1] [S3].</p>
  <h4>Poin bahasan</h4><p>Mekanisme lingkaran setan: telat → perencana perbesar LT di MRP → MRP merilis order lebih cepat → WIP lantai menumpuk → antrean makin lama → kembali telat.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔWIP_tambahan = d_harian × ΔLT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memutus siklus: (1) bekukan kenaikan parameter LT sementara; (2) gunakan kendali I/O dan pembatasan WIP (Bab 10.C–D); (3) perbaiki efisiensi bottleneck sebelum mengkalibrasi LT realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik memproses 10 order/hari. Karena khawatir telat, perencana menaikkan LT sistem dari 12 menjadi 16 hari (ΔLT = +4 hari). Dampaknya, sistem melepas ΔWIP = 10 × 4 = 40 order tambahan ke lantai pabrik sekaligus, sehingga antrean justru membengkak. Latihan: Laju rilis 15 order/hari dan LT ditambah 3 hari. Berapa tambahan order yang membanjiri lantai? Kunci: 45 order tambahan.</p>
  <h4>Batas Cakupan</h4><p>Analisis umpan balik kualitatif-kuantitatif; tidak membahas simulasi stokastik penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Hukum Little Bab 10.C dan kalibrasi LT Bab 16.C.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Batas Kapasitas Saat Merilis POR</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada mengabaikan batas kapasitas saat merilis por dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menilai kerusakan yang timbul akibat langsung mengubah seluruh saran POR MRP menjadi WO/PO tanpa lolos saringan RCCP atau CRP. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara saran rencana (planned order) dan komitmen eksekusi; akibat menumpuknya WO yang mustahil dikerjakan oleh tenaga kerja atau mesin tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>Gap beban = Σjam_WO_dilepas − K_eff_mingguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) wajibkan tanda tangan cek beban mingguan sebelum merilis WO; (2) bila gap positif, pecah lot, alihkan subkontrak, atau geser tanggal mulai sebelum WO menyentuh lantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MRP menyarankan rilis 12 WO minggu depan senilai total 215 jam mesin bubut, sementara kapasitas efektif hanya 160 jam. Gap beban = 215 − 160 = +55 jam (+34,4%). Tanpa saringan, 3–4 WO pasti gagal selesai minggu itu. Latihan: Saran rilis = 185 jam, kapasitas efektif = 150 jam. Hitung gap beban dan persen overload. Kunci: +35 jam (+23,3%).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan operasional mingguan; analisis kapasitas pabrik penuh ada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali pentingnya CRP Bab 6.A dan RCCP Bab 2.E.</p>
  </details>
  <details>
  <summary><h3>D. Bencana Data Negatif dan Pemesanan Ganda</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada bencana data negatif dan pemesanan ganda dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Mendeteksi kesalahan stok negatif sistem (negative on-hand) dan pencatatan penerimaan ganda yang membuat MRP gagal membaca kebutuhan bersih dengan benar. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Penyebab stok negatif (barang sudah keluar produksi sebelum transaksi penerimaan barang dicatat), sehingga MRP memicu pembelian panik atau membatalkan kebutuhan riil.</p>
  <h4>Definisi &amp; notasi</h4><p>Error absolut = |S_fisik − S_sistem|; bila S_sistem negatif, error selalu lebih besar dari atau sama dengan S_fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi harian: (1) jalankan laporan item bersaldo negatif setiap pagi; (2) lacak transaksi GRN (goods receipt) yang tertunda; (3) selesaikan pencatatan penerimaan sebelum MRP berikutnya berjalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fisik di gudang menyimpan 20 pelat baja, namun karena transaksi terima belum diinput sementara pemakaian 35 pelat sudah dipotong, saldo sistem menunjukkan −15. Error absolut = |20 − (−15)| = 35 pelat, sehingga MRP melihat kekurangan palsu 35 pelat. Latihan: Fisik = 50 buah, sistem = −10 buah. Hitung error absolut yang terbaca MRP. Kunci: 60 buah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman validasi database ERP.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pentingnya disiplin transaksi real-time Bab 15.A.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Pemulihan 90 Hari untuk Pabrik Bermasalah</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada rencana pemulihan 90 hari untuk pabrik bermasalah dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun peta jalan pemulihan bertahap 90 hari (stabilisasi data, disiplin pagar waktu, integrasi cek kapasitas) bagi pabrik yang perencanaannya sedang kacau. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Tahap 1 (hari 1–30): cycle count item A/B, bersihkan stok negatif &amp; WO gantung; Tahap 2 (hari 31–60): kunci DTF/PTF, rapikan BOM, rapat tier-1 harian; Tahap 3 (hari 61–90): terapkan CRP sederhana &amp; evaluasi KPI.</p>
  <h4>Definisi &amp; notasi</h4><p>Target milestone: IRA ≥ 95%, stok negatif = 0, SA ≥ 85%, OTIF ≥ 90%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah eksekusi: (1) batasi cakupan awal pada satu lini produk utama sebagai percontohan; (2) ukur baseline hari ke-1; (3) evaluasi kenaikan KPI setiap 30 hari sebelum menggulirkan ke seluruh pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baseline hari 1 sebuah lini pompa: IRA = 82%, stok negatif = 24 SKU, OTIF = 68%. Setelah 30 hari fokus pembersihan data, IRA naik ke 92% (+10 poin), stok negatif turun ke 3 SKU (−87,5%), dan OTIF awal mulai naik ke 76%. Latihan: Hitung persentase penurunan stok negatif jika dari 40 SKU turun menjadi 6 SKU. Kunci: (40−6)/40 × 100% = 85,0%.</p>
  <h4>Batas Cakupan</h4><p>Panduan praktis manajerial awal; tidak membahas restrukturisasi keuangan perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17; mempersiapkan sintesis akhir dan tren modern pada Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Demand-Driven MRP (DDMRP) Pengantar, dan Tren</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh rantai keputusan dari MPS ke lantai pabrik, memperkenalkan konsep pengantar Demand-Driven MRP (DDMRP) sebagai perkembangan modern Orlicky, serta mengarahkan studi lanjutan di buku serumpun.</p>
  <details>
  <summary><h3>A. Peta Jalan Lengkap dari Sinyal Pelanggan hingga Barang Jadi</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada peta jalan lengkap dari sinyal pelanggan hingga barang jadi dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyintesis alur terpadu MPS → BOM/LLC → MRP → Lot-Sizing → CRP/FCS → Backward/Forward Scheduling → Dispatching → Eksekusi SFC &amp; KPI dalam satu diagram logika keputusan. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Rangkuman hubungan input-proses-output antar-bab; pengingat bahwa perencanaan pabrik adalah siklus tertutup yang selalu mengoreksi diri lewat umpan balik data aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus tertutup: Rencana → Eksekusi → Umpan Balik → Penyesuaian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist tinjauan menyeluruh: (1) pastikan MPS layak secara RCCP; (2) pastikan BOM/LLC/IRA akurat; (3) jalankan netting dan lot-sizing; (4) validasi CRP/FCS di leher botol; (5) kendalikan lantai lewat dispatch dan laporan real-time.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pabrik merangkum penghematan setelah menutup lingkaran tertutup 12 bulan: OTIF naik dari 74% ke 93% (+19 poin persentase), nilai WIP turun dari Rp4,0 miliar ke Rp2,6 miliar (−35,0%), dan rasio lembur turun dari 18% ke 7% jam kerja. Latihan: Jika nilai WIP awal Rp5,0 miliar berhasil turun 28%, berapa nilai WIP akhir dan modal kerja yang bebas? Kunci: WIP akhir = Rp3,6 miliar; modal bebas = Rp1,4 miliar.</p>
  <h4>Batas Cakupan</h4><p>Sintesis konseptual tanpa mengulang detail perhitungan bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–17 sebagai kesatuan sistem perencanaan.</p>
  </details>
  <details>
  <summary><h3>B. Pengantar Demand-Driven MRP (DDMRP): Posisi dan Buffer Tiga Warna</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada pengantar demand-driven mrp (ddmrp): posisi dan buffer tiga warna dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Memahami lima komponen inti DDMRP (positioning, buffer profiles, dynamic adjustments, demand-driven planning, visible execution) sebagai evolusi MRP klasik Orlicky edisi ke-3. Rujukan utama: [S1] [S4].</p>
  <h4>Poin bahasan</h4><p>Mengapa DDMRP menempatkan buffer stok strategis (hijau, kuning, merah) pada titik pemisahan untuk memutus transmisi nervousness dan memangkas lead time kumulatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Net Flow = On-Hand + On-Order − Qualified Demand; order dipicu bila Net Flow berada di zona kuning atau merah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah sederhana evaluasi buffer DDMRP: (1) hitung ADU (average daily usage); (2) hitung zona kuning = ADU × DLT; (3) hitung zona hijau dan merah; (4) bandingkan Net Flow terhadap puncak kuning (TOY).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Komponen memiliki ADU = 10 unit/hari, decoupled lead time DLT = 5 hari → zona kuning = 10 × 5 = 50 unit. Bila zona merah = 30 unit dan zona hijau = 40 unit, puncak kuning TOY = 30 + 50 = 80 unit, dan puncak hijau TOG = 80 + 40 = 120 unit. Jika Net Flow = 72 unit (di bawah TOY 80), DDMRP memicu pesan sebesar TOG − Net Flow = 120 − 72 = 48 unit. Latihan: Jika Net Flow = 85 unit pada parameter yang sama, apakah order dipicu? Kunci: Tidak, karena 85 lebih besar dari TOY (80).</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; implementasi DDMRP penuh dan sertifikasi ada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep pengurangan nervousness Bab 12 dan decoupling Bab 1.C.</p>
  </details>
  <details>
  <summary><h3>C. Digital Twin Jadwal dan Prediksi Berbasis Data Historis</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada digital twin jadwal dan prediksi berbasis data historis dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menjelaskan secara ringkas bagaimana simulasi skenario (what-if analysis) sebelum merilis jadwal membantu perencana menguji dampak gangguan tanpa mengganggu lantai pabrik nyata. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan log data historis (durasi operasi aktual, frekuensi breakdown, keterlambatan pemasok) untuk menghasilkan estimasi tanggal selesai rentang (probabilistik) bukan sekadar satu tanggal statis.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang selesai = [P50, P90]; selisih buffer risiko = P90 − P50.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji skenario sederhana: (1) siapkan dua opsi jadwal (mis. tanpa lembur vs lembur 8 jam); (2) jalankan simulasi beban dan tanggal selesai; (3) bandingkan OTIF proyeksi dan biaya tambahan; (4) pilih opsi terbaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 20 histori order sejenis, median durasi (P50) = 6,0 hari dan persentil ke-90 (P90) = 8,2 hari. Selisih buffer risiko = 8,2 − 6,0 = 2,2 hari. Untuk pelanggan kontrak penalti ketat, janji kirim dipasang pada P90 (9 hari), bukan rata-rata 6 hari. Latihan: Jika P50 = 10 hari dan P90 = 13,5 hari, berapa buffer risiko yang disarankan? Kunci: 3,5 hari.</p>
  <h4>Batas Cakupan</h4><p>Pengantar tren analitik perencanaan; tidak membahas pemrograman machine learning rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengawasan KPI Bab 16 dan pemulihan gangguan Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Buku Serumpun: Kapasitas (02), Biaya (08), dan Inventori (65)</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada jembatan ke buku serumpun: kapasitas (02), biaya (08), dan inventori (65) dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyusun peta navigasi belajar agar pembaca memahami tepat ke mana harus melangkah bila membutuhkan pendalaman kapasitas, biaya manufaktur, atau optimasi stok. Rujukan utama: [S2] [S3].</p>
  <h4>Poin bahasan</h4><p>Penegasan batas cakupan: perencanaan kapasitas penuh ada di Buku 02; costing, machine hour rate, dan break-even ada di Buku 08; EOQ, safety stock lanjut, dan manajemen inventori penuh ada di Buku 65.</p>
  <h4>Definisi &amp; notasi</h4><p>Rute lanjut: Buku 07 → Buku 02 (kapasitas), Buku 08 (biaya), Buku 65 (inventori).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan bacaan lanjut: (1) bila masalah utama adalah mesin sering penuh → buka Buku 02; (2) bila masalah utama adalah harga pokok dan margin order → buka Buku 08; (3) bila masalah utama adalah stok mati dan klasifikasi ABC-XYZ → buka Buku 65.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tim PPIC menghadapi masalah gabungan: OTIF rendah 72% akibat overload bubut (isu kapasitas → Buku 02) sekaligus modal persediaan tinggi Rp12 miliar (isu inventori → Buku 65). Pengaturan prioritas perbaikan dimulai dari jadwal leher botol (Buku 07) sebelum optimasi biaya simpan. Latihan: Tentukan buku rujukan serumpun jika pabrik perlu menghitung machine hour rate untuk penawaran pelanggan. Kunci: Buku 08 (Biaya Manufaktur: Dari Mesin ke Harga Jual).</p>
  <h4>Batas Cakupan</h4><p>Peta navigasi antar-buku dalam kelompok Manajemen Operasi Manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin anti-overlap terhadap buku tetangga dalam rumpun yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Mandiri Akhir untuk Perencana Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus operasional pada daftar periksa audit mandiri akhir untuk perencana pabrik dalam kerangka perencanaan material dan penjadwalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu: Menyajikan checklist verifikasi 10 butir akhir untuk menilai apakah sebuah pabrik sudah menguasai alur MRP hingga penjadwalan secara utuh dan terukur. Rujukan utama: [S1] [S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan checklist: MPS bebas double-count, pagar DTF/PTF aktif, akurasi BOM &amp; LLC, IRA ≥ 95%, aturan lot terdokumentasi, CRP/FCS di bottleneck, aturan dispatch konsisten, transaksi WO bersih, rapat tier-1, dan review KPI bulanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor penguasaan = (butir hijau / 10) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penilaian mandiri: (1) beri nilai 1 bila praktik berjalan rutin dengan bukti; (2) beri 0 bila belum atau masih tidak konsisten; (3) jadikan 3 butir bernilai 0 sebagai proyek perbaikan triwulan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Evaluasi akhir sebuah pabrik komponen otomotif mencatat 8 butir bernilai 1 dan 2 butir bernilai 0 (kalibrasi LT belum rutin dan belum ada cross-training). Skor = (8/10) × 100% = 80,0% (status berkembang, target triwulan depan 100%). Latihan: Jika evaluasi awal hanya 5 butir bernilai 1 dan naik menjadi 9 butir setelah perbaikan, hitung kenaikan persentasenya. Kunci: Naik dari 50,0% ke 90,0% (+40 poin persentase).</p>
  <h4>Batas Cakupan</h4><p>Alat evaluasi mandiri konseptual penutup buku.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab dan 92 subbab Blueprint Buku 07.</p>
  </details>
</details>

