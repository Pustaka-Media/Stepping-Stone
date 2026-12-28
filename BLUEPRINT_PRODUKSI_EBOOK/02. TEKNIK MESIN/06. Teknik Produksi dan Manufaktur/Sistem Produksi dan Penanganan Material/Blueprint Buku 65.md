<h1>Stok Pengaman dan EOQ: Mengelola Persediaan</h1>

<h2>Daftar Bab Buku 65</h2>

<p><strong>Batas Cakupan:</strong> Manajemen persediaan independen: empat jenis stok (raw, WIP, finished goods, MRO); biaya simpan, biaya pesan, dan biaya stockout; analisis ABC dan akurasi IRA; EOQ, EPQ, sensitivitas biaya, dan diskon kuantitas; Reorder Point (ROP), safety stock (permintaan acak dan lead time acak), service level, serta sistem P vs Q; inventory turnover, DOS, dan siklus kas; transisi EOQ ke JIT dan VMI; cycle counting; pemesanan gabungan multi-item; model newsvendor dasar; bullwhip effect dan risk pooling; penataan kapasitas gudang; aspek keuangan persediaan; konsinyasi/drop-shipping/retur; serta peta jalan implementasi 90 hari. TIDAK membahas manajemen pemasok penuh (milik Buku 60), tidak membahas logistik dan transportasi penuh (milik Buku 69), tidak membahas MRP penuh (milik Buku 07), dan tidak membahas diskonto bunga majemuk (milik Matematika Keuangan, 01 MATEMATIKA).</p>

<details>
<summary><h2>Bab 1: Fondasi dan Jenis-Jenis Persediaan</h2></summary>
<p><em>Catatan:</em> Memahami fungsi strategis persediaan di pabrik sekaligus mengenali biaya tersembunyinya.</p>
  <details>
  <summary><h3>A. Mengapa Pabrik Menyimpan Persediaan</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran persediaan sebagai penyangga terhadap ketidakpastian permintaan dan waktu tunggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai rupiah persediaan yang tertahan di gudang dan lantai pabrik.</p>
  <h4>Poin bahasan</h4><p>Stok melindungi layanan pelanggan, meratakan jadwal produksi, dan memungkinkan diskon pembelian volume.</p>
  <h4>Definisi &amp; notasi</h4><p>Total Nilai Stok = jumlah (Q_i x c_i) dalam rupiah.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Inventaris semua kategori stok aktif. (2) Kalikan jumlah unit dengan biaya pokok per unit. (3) Bandingkan terhadap modal kerja perusahaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Gudang menyimpan 1.000 unit bahan A (@Rp 50 rb = Rp 50 jt) dan 500 unit produk B (@Rp 200 rb = Rp 100 jt), sehingga total modal tertahan = Rp 150 jt. Latihan: bila stok A dipangkas 20% dan stok B dipangkas 30%, berapa total kas yang bebas? (kunci: Rp 10 jt + Rp 30 jt = Rp 40 jt).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akuntansi valuasi FIFO/LIFO pajak.</p>
  <h4>Keterkaitan</h4><p>Landasan utama seluruh bab Buku 65. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Empat Jenis Stok: Raw, WIP, Finished Goods, dan MRO</h3></summary>
  <p><strong>Catatan:</strong> Membedakan karakteristik biaya, risiko usang, dan kendali tiap kelompok persediaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan nilai rupiah stok ke dalam empat pos utama.</p>
  <h4>Poin bahasan</h4><p>Raw material menunggu diproses; WIP sedang berada di lantai; Finished Goods siap kirim; MRO mendukung pemeliharaan mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Porsi kategori (%) = (nilai_kategori / total_stok) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan pencatatan gudang menjadi 4 pos terpisah. (2) Hitung proporsi nilai tiap pos. (3) Prioritaskan pengurangan pada pos bernilai terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari total stok Rp 1 M: Raw Rp 350 jt (35%), WIP Rp 250 jt (25%), Finished Goods Rp 300 jt (30%), dan MRO Rp 100 jt (10%). Latihan: jika WIP ditekan sebesar 40% melalui sel manufaktur (Buku 64), berapa nilai stok total baru? (kunci: Rp 900 jt).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen suku cadang RCM mendalam (rumpun Manajemen Perawatan).</p>
  <h4>Keterkaitan</h4><p>Peta awal audit persediaan pabrik. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Biaya Simpan (Holding Cost) yang Sering Diremehkan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bahwa menyimpan barang di gudang menelan 15-30% nilai barang setiap tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya simpan tahunan per unit (H) dari harga barang dan suku bunga/biaya gudang.</p>
  <h4>Poin bahasan</h4><p>Biaya simpan mencakup biaya modal, sewa gudang, asuransi, penyusutan, dan risiko usang/rusak.</p>
  <h4>Definisi &amp; notasi</h4><p>H = i x C (Rp/unit/tahun), dengan i adalah persentase biaya simpan tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan biaya modal, asuransi, sewa, dan risiko usang sebagai persen tahunan i. (2) Kalikan dengan harga pokok unit C. (3) Gunakan nilai H di rumus EOQ.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen seharga Rp 100 rb/unit dengan biaya simpan i = 20%/tahun menelan H = Rp 20.000/unit/tahun; menyimpan 500 unit rata-rata memakan Rp 10 jt/tahun. Latihan: hitung H bila harga unit Rp 250 rb dan i = 24%/tahun (kunci: Rp 60.000/unit/tahun).</p>
  <h4>Batas Cakupan</h4><p>Diskonto bunga majemuk dibahas pada Matematika Keuangan (01 MATEMATIKA).</p>
  <h4>Keterkaitan</h4><p>Input langsung penyebut rumus EOQ Bab 3. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Biaya Pesan (Ordering/Setup Cost)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya tetap setiap kali menerbitkan Purchase Order atau menyetel ulang mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan biaya tetap per pesan (S) dari harga beli barang.</p>
  <h4>Poin bahasan</h4><p>Biaya pesan mencakup administrasi PO, verifikasi masuk, bongkar muat, dan pengiriman tetap (atau setup mesin internal).</p>
  <h4>Definisi &amp; notasi</h4><p>Total biaya pesan tahunan = (D / Q) x S.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung waktu staf pembelian + biaya kirim tetap per PO (S). (2) Bagi permintaan tahunan D dengan ukuran lot Q untuk mendapat frekuensi pesan. (3) Kalikan dengan S.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika D = 12.000 unit/tahun, Q = 1.000 unit/pesan (12 pesanan/tahun), dan S = Rp 500 rb/pesan, maka biaya pesan tahunan = 12 x Rp 500 rb = Rp 6 jt/tahun. Latihan: bila Q diperbesar menjadi 2.000 unit/pesan, berapa biaya pesan tahunannya? (kunci: 6 x Rp 500 rb = Rp 3 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi kontrak jangka panjang pemasok (Buku 60).</p>
  <h4>Keterkaitan</h4><p>Input langsung pembilang rumus EOQ Bab 3. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Biaya Kehabisan Stok (Stockout Cost)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi kerugian saat bahan baku kosong menghentikan lini produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kehilangan margin dan biaya kirim darurat akibat kehabisan stok.</p>
  <h4>Poin bahasan</h4><p>Stockout cost memicu hilangnya penjualan, denda keterlambatan, dan lembur darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya stockout = (jam_henti x rugi_per_jam) + premi_expediting.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat frekuensi kehabisan stok per tahun. (2) Kalikan durasi henti lini dengan kerugian margin per jam. (3) Tambahkan biaya kargo udara kilat bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu kali kehabisan bantalan menghentikan lini 4 jam (rugi Rp 10 jt/jam) plus ongkos kirim kilat Rp 5 jt = total kerugian Rp 45 jt per kejadian. Latihan: bila terjadi 3 kejadian serupa dalam setahun, berapa total biaya stockout tahunan? (kunci: Rp 135 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Alasan utama mengapa safety stock tetap dibutuhkan (Bab 5).</p>
  <h4>Keterkaitan</h4><p>Menyeimbangkan biaya simpan vs risiko kosong. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>F. Batas Buku 65 terhadap MRP, Pemasok, dan Logistik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan ruang lingkup manajemen persediaan independen vs sistem produksi terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan EOQ/ROP (permintaan independen) dari MRP (permintaan dependen, Buku 07).</p>
  <h4>Poin bahasan</h4><p>Buku 65 fokus pada EOQ, ROP, safety stock, ABC, dan turnover; tidak membahas MRP penuh, negosiasi vendor, atau armada truk.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta seri: Buku 65 (Inventaris) -> Buku 04 (JIT) -> Buku 07 (MRP) -> Buku 60 (Pemasok) -> Buku 69 (Logistik).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan EOQ untuk barang independen/stabil. (2) Rujuk Buku 07 untuk jadwal komponen BOM. (3) Rujuk Buku 04 saat beralih ke sistem tarik JIT.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 SKU bahan baku, 12 suku cadang MRO/umum memakai EOQ/ROP (60%, Buku 65), sedangkan 8 komponen perakitan terjadwal diatur MRP (40%, Buku 07). Latihan: bila 14 dari 20 SKU stabil memakai EOQ, berapa persen cakupan metode Buku 65? (kunci: 70%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen pemasok penuh (Buku 60) maupun logistik transportasi (Buku 69).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan membuka analisis ABC di Bab 2. Sumber: Hopp &amp; Spearman (2008), Bab 2-3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Analisis ABC (Prinsip Pareto Persediaan)</h2></summary>
<p><em>Catatan:</em> Memusatkan energi pengawasan pada sedikit item bernilai rupiah paling besar.</p>
  <details>
  <summary><h3>A. Menghitung Nilai Pemakaian Tahunan (Annual Dollar Usage)</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan SKU berdasarkan perkalian permintaan tahunan dan harga satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan mengelompokkan SKU hanya dari harga satuan tanpa melihat volume.</p>
  <h4>Poin bahasan</h4><p>Baut murah bervolume jutaan bisa memiliki nilai tahunan lebih besar dari suku cadang mahal yang jarang dipakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai Pemakaian Tahunan = D_i x C_i (Rp/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil volume pemakaian tahunan D_i tiap SKU. (2) Kalikan dengan biaya satuan C_i. (3) Urutkan daftar dari nilai terbesar ke terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Baut M8 (D = 100.000, C = Rp 1.000) bernilai Rp 100 jt/th, sedangkan sensor khusus (D = 10, C = Rp 5 jt) bernilai Rp 50 jt/th; baut M8 dua kali lebih penting secara nilai tahunan. Latihan: hitung nilai tahunan SKU dengan D = 2.000 unit dan C = Rp 45.000 (kunci: Rp 90 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Analisis kekritisan teknis mesin (VED) dibahas di Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Dasar pengelompokan prioritas kendali stok. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Membagi Kelas A, B, dan C Secara Proporsional</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pola klasik 20% item = 80% nilai untuk membagi fokus tim gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase kumulatif SKU dan nilai tahunan.</p>
  <h4>Poin bahasan</h4><p>Kelas A (~15-20% SKU, ~70-80% nilai); Kelas B (~30% SKU, ~15% nilai); Kelas C (~50% SKU, ~5-10% nilai).</p>
  <h4>Definisi &amp; notasi</h4><p>Kumulatif (%) = (jumlah nilai hingga item i / total nilai semua item) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung total nilai tahunan seluruh gudang. (2) Hitung persen kumulatif tiap baris dari atas. (3) Potong Kelas A di ~75-80%, Kelas B hingga ~95%, sisanya Kelas C.</p>
  <h4>Contoh &amp; latihan</h4><p>Gudang 100 SKU senilai Rp 10 M/tahun: 18 SKU teratas menyumbang Rp 7,8 M (78% -> Kelas A), 32 SKU berikut Rp 1,6 M (16% -> Kelas B), dan 50 SKU terbawah Rp 0,6 M (6% -> Kelas C). Latihan: bila 12 SKU dari 80 SKU total masuk Kelas A, berapa persen populasi SKU Kelas A? (kunci: 15%).</p>
  <h4>Batas Cakupan</h4><p>Ambang batas persen dapat disesuaikan dengan struktur tiap industri.</p>
  <h4>Keterkaitan</h4><p>Membuat kebijakan pemesanan lebih tajam dan hemat biaya. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Strategi Kendali Berbeda untuk Kelas A, B, dan C</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan frekuensi review, safety stock, dan metode pesan sesuai kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan jam hitung fisik gudang melalui kebijakan cycle counting.</p>
  <h4>Poin bahasan</h4><p>Kelas A dihitung fisik tiap bulan dengan stok tipis; Kelas C cukup sistem 2-bin sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban hitung tahunan = (SKU_A x 12) + (SKU_B x 4) + (SKU_C x 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terapkan review ketat mingguan/harian pada Kelas A. (2) Terapkan EOQ standar pada Kelas B. (3) Gunakan pesanan besar/otomatis pada Kelas C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 SKU (20 A, 30 B, 50 C), cycle counting bertingkat butuh 20(12) + 30(4) + 50(1) = 410 hitungan/tahun dibanding menghitung semua tiap bulan (1.200 hitungan, hemat 65,8%). Latihan: berapa total hitungan/tahun jika 10 A dihitung 12x, 20 B 4x, dan 70 C 1x? (kunci: 270 hitungan/tahun).</p>
  <h4>Batas Cakupan</h4><p>Audit akuntansi akhir tahun tetap mengikuti kebijakan auditor.</p>
  <h4>Keterkaitan</h4><p>Optimalisasi tenaga kerja gudang sehari-hari. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan ABC dengan Kekritisan Operasional (XYZ/VED)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus langka barang murah Kelas C yang bisa menghentikan pabrik bila habis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan matriks 3x3 ABC vs VED (Vital, Essential, Desirable) agar tidak kecolongan.</p>
  <h4>Poin bahasan</h4><p>Seal O-ring seharga Rp 5.000 (Kelas C) bisa berstatus Vital jika menghentikan turbin bernilai miliaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas tertinggi = AX, AY, dan CZ-Vital.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Beri label V (Vital), E (Essential), atau D (Desirable) pada tiap SKU. (2) Pastikan seluruh item Vital punya stok pengaman memadai meski murah. (3) Pantau item AV paling ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 50 SKU Kelas C, 3 item ternyata berstatus Vital (6%); menaikkan stok pengaman ketiga item ini hanya menambah biaya Rp 1,5 jt tetapi melindungi risiko downtime Rp 100 jt. Latihan: bila 4 dari 80 SKU total berstatus CV (murah tapi vital), berapa persen populasi SKU tersebut? (kunci: 5%).</p>
  <h4>Batas Cakupan</h4><p>Detail RCM pemeliharaan berada pada rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Mencegah jebakan hanya melihat angka rupiah. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Akurasi Catatan Persediaan (IRA)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kecocokan jumlah fisik di rak dengan angka di sistem komputer/ERP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Record Accuracy setelah pelaksanaan cycle counting.</p>
  <h4>Poin bahasan</h4><p>Rumus EOQ dan ROP tidak berguna jika angka komputer salah 20%.</p>
  <h4>Definisi &amp; notasi</h4><p>IRA (%) = (SKU cocok dalam toleransi / total SKU dihitung) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung fisik sampel SKU tanpa melihat layar komputer (blind count). (2) Bandingkan dengan saldo sistem. (3) Selidiki selisih dan perbaiki akar penyebab.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 40 SKU Kelas A yang dihitung acak, 38 cocok sempurna dengan ERP (IRA = 95%); 2 SKU selisih karena lupa mencatat barang keluar shift malam. Latihan: bila target IRA Kelas A adalah 98% pada 50 SKU, berapa maksimum SKU yang boleh berselisih? (kunci: 1 SKU).</p>
  <h4>Batas Cakupan</h4><p>Prosedur ERP transaksi masuk-keluar dibahas pada manajemen gudang.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan kepastian data sebelum masuk rumus EOQ. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Economic Order Quantity (EOQ) Dasar</h2></summary>
<p><em>Catatan:</em> Menemukan ukuran pemesanan paling ekonomis yang menyeimbangkan biaya pesan dan biaya simpan.</p>
  <details>
  <summary><h3>A. Asumsi Dasar dan Turunan Rumus EOQ</h3></summary>
  <p><strong>Catatan:</strong> Memahami logika titik potong tempat biaya pesan tahunan sama dengan biaya simpan tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran pesanan optimal Q* dengan rumus Wilson.</p>
  <h4>Poin bahasan</h4><p>Permintaan konstan, lead time tetap, harga satuan tetap, dan seluruh pesanan tiba sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>EOQ (Q*) = akar((2 x D x S) / H).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil permintaan tahunan D, biaya per pesan S, dan biaya simpan per unit per tahun H. (2) Hitung (2 x D x S) / H. (3) Tarik akar kuadratnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika D = 10.000 unit/th, S = Rp 200.000/pesan, dan H = Rp 4.000/unit/th, maka Q* = akar((2 x 10.000 x 200.000) / 4.000) = akar(1.000.000) = 1.000 unit/pesan. Latihan: hitung Q* bila D = 18.000, S = Rp 100.000, dan H = Rp 2.500 (kunci: akar(1.440.000) = 1.200 unit).</p>
  <h4>Batas Cakupan</h4><p>Varian diskon kuantitas dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Rumus inti seluruh buku manajemen persediaan. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Biaya Total Persediaan Tahunan (TC)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa pada Q*, biaya pesan tahunan tepat sama dengan biaya simpan tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total biaya pesan + simpan untuk ukuran lot tertentu.</p>
  <h4>Poin bahasan</h4><p>Sifat simetris di titik Q* adalah alat pengecekan instan apakah hitungan benar.</p>
  <h4>Definisi &amp; notasi</h4><p>TC = (D / Q) x S + (Q / 2) x H (belum termasuk harga beli D x C).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung frekuensi pesan N = D / Q. (2) Hitung stok rata-rata = Q / 2. (3) Jumlahkan N x S ditambah (Q / 2) x H.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh D = 10.000, S = Rp 200 rb, H = Rp 4 rb, dan Q* = 1.000: biaya pesan = 10 x Rp 200 rb = Rp 2 jt; biaya simpan = 500 x Rp 4 rb = Rp 2 jt (TC = Rp 4 jt/tahun). Latihan: berapa TC jika perusahaan memesan Q = 2.000 unit? (kunci: 5 x 200 rb + 1.000 x 4 rb = Rp 5 jt/tahun, +25% lebih mahal).</p>
  <h4>Batas Cakupan</h4><p>Kurva TC di sekitar Q* relatif landai (dibahas di Subbab 3E).</p>
  <h4>Keterkaitan</h4><p>Bukti matematis optimalitas EOQ. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi Pemesanan (N) dan Jarak Antar-Pesan (T)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hasil Q* menjadi jadwal kalender pembelian praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa kali membeli dalam setahun dan berapa hari jarak antar-PO.</p>
  <h4>Poin bahasan</h4><p>Staf pembelian butuh angka jadwal hari/minggu, bukan sekadar ukuran lot.</p>
  <h4>Definisi &amp; notasi</h4><p>N = D / Q*; T = Hari_kerja_per_tahun / N.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bagi D dengan Q* untuk mendapat jumlah pesanan N/tahun. (2) Bagi jumlah hari kerja (mis. 250 atau 300 hari) dengan N. (3) Bulatkan ke jadwal minggu terdekat agar praktis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 10.000 dan Q* = 1.000: N = 10 pesanan/tahun; dengan 250 hari kerja/tahun, jarak antar-pesan T = 250 / 10 = 25 hari kerja (~5 minggu). Latihan: bila N = 20 pesanan/tahun pada 300 hari kerja, berapa hari jarak antar-pesan? (kunci: 15 hari kerja).</p>
  <h4>Batas Cakupan</h4><p>Jika pemasok hanya kirim kelipatan kotak, bulatkan Q* ke kelipatan terdekat.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan rumus ke jadwal pengadaan nyata. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Model EPQ (Economic Production Quantity)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan rumus EOQ ketika barang diproduksi sendiri bertahap, bukan tiba sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran batch produksi optimal saat laju produksi p lebih besar dari laju permintaan d.</p>
  <h4>Poin bahasan</h4><p>Saat mesin memproduksi sambil barang dipakai, puncak stok lebih rendah dari Q.</p>
  <h4>Definisi &amp; notasi</h4><p>EPQ = akar((2 x D x S) / (H x (1 - d / p))).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil laju produksi harian p dan laju permintaan harian d. (2) Hitung faktor koreksi (1 - d/p). (3) Masukkan ke penyebut rumus akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika D = 10.000, S = Rp 200 rb, H = Rp 4 rb, d = 40 unit/hari, dan p = 200 unit/hari (1 - d/p = 0,8): EPQ = akar(1.000.000 / 0,8) = 1.118 unit (lebih besar 11,8% dari EOQ). Latihan: hitung stok maksimum EPQ memakai rumus Q x (1 - d/p) (kunci: 1.118 x 0,8 = 894 unit).</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan mesin multi-produk dibahas di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Penting bagi ukuran lot bengkel internal pabrik. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas EOQ: Mengapa Kurva Biaya Landai</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa meleset 20% dari Q* hanya menaikkan biaya total sekitar 2%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membebaskan tim pengadaan membulatkan Q* ke kelipatan palet/truk dengan tenang.</p>
  <h4>Poin bahasan</h4><p>Sifat datar (robustness) membuat EOQ sangat praktis di dunia nyata meski parameter hanya taksiran.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio biaya = 0,5 x (Q / Q* + Q* / Q).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung rasio penyimpangan lot aktual terhadap Q* (mis. 1,2 atau 0,8). (2) Masukkan ke rumus rasio biaya. (3) Cek berapa persen penalti biaya total.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Q* = 1.000 tetapi pemasok mewajibkan kelipatan palet 1.250 (Q/Q* = 1,25), rasio biaya = 0,5 x (1,25 + 0,80) = 1,025 (+2,5% saja pada biaya pesan+simpan!). Latihan: hitung rasio biaya jika Q aktual = 2 x Q* (kunci: 0,5 x (2 + 0,5) = 1,25 atau +25%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menghindari obsesi angka desimal pada EOQ. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Diskon Kuantitas dan Variasi Biaya EOQ</h2></summary>
<p><em>Catatan:</em> Menentukan apakah tawaran diskon pemasok untuk pembelian besar benar-benar menguntungkan.</p>
  <details>
  <summary><h3>A. Membandingkan Biaya Total Termasuk Harga Beli</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan komponen D x C ke rumus TC agar evaluasi diskon adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari total biaya terendah di antara beberapa tingkatan harga (price breaks).</p>
  <h4>Poin bahasan</h4><p>Pada EOQ tanpa diskon, D x C konstan sehingga diabaikan; saat ada diskon, D x C wajib dihitung.</p>
  <h4>Definisi &amp; notasi</h4><p>TC_lengkap = (D x C) + (D / Q) x S + (Q / 2) x H (dengan H = i x C).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung EOQ pada harga diskon termurah terlebih dahulu. (2) Bila Q* di bawah batas minimum diskon, naikkan ke batas minimum layak. (3) Bandingkan TC_lengkap semua tingkatan harga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 5.000, S = Rp 200 rb, i = 20%: Harga Rp 100 rb (EOQ = 316 -> TC = Rp 500 jt + 6,32 jt = Rp 506,32 jt); Harga diskon Rp 95 rb min 1.000 unit (TC = Rp 475 jt + 1 jt + 9,5 jt = Rp 485,5 jt, hemat Rp 20,8 jt/th!). Latihan: hitung penghematan harga beli murni dari diskon 5% pada 5.000 unit @Rp 100 rb (kunci: Rp 25 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk biaya risiko barang kedaluwarsa.</p>
  <h4>Keterkaitan</h4><p>Alat negosiasi praktis bagi bagian pembelian. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Mendeteksi Diskon Palsu yang Menumpuk Gudang</h3></summary>
  <p><strong>Catatan:</strong> Menguji kasus saat kenaikan biaya simpan melebihi potongan harga beli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas maksimum Q diskon sebelum total biaya berbalik rugi.</p>
  <h4>Poin bahasan</h4><p>Diskon kecil 1-2% untuk syarat beli 1 tahun sekaligus sering kali merugikan karena biaya simpan melonjak.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih = TC_diskon - TC_normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tambahan biaya simpan (Q_baru/2 - Q_lama/2) x H. (2) Bandingkan dengan potongan harga D x (C_lama - C_baru). (3) Tolak diskon jika tambahan biaya simpan lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Diskon 1% (Rp 5 jt/th) yang menuntut pembelian 1 tahun penuh menambah biaya simpan sebesar Rp 18 jt/th sehingga merugikan bersih Rp 13 jt/th! Latihan: bila potongan harga Rp 10 jt/th tetapi tambahan biaya simpan Rp 14 jt/th, ambil atau tolak diskon? (kunci: tolak, rugi bersih Rp 4 jt/th).</p>
  <h4>Batas Cakupan</h4><p>Pemasok juga dapat memberi opsi pengiriman bertahap (blanket PO).</p>
  <h4>Keterkaitan</h4><p>Melindungi ruang gudang dari pembelian spekulatif. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Membatasi Ukuran Lot dengan Kapasitas Gudang</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan Q* ketika ruang rak fisik tidak sanggup menampung lot optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penalti biaya akibat pembatasan ruang Q_max.</p>
  <h4>Poin bahasan</h4><p>Bila Q* melampaui ruang rak, Anda cukup memesan sebesar kapasitas rak maksimum Q_max.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_pakai = min(Q*, Q_max_rak).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung luas/volume 1 unit beserta palet. (2) Tentukan jumlah maksimum Q_max yang muat di rak. (3) Gunakan Q_max bila Q* &gt; Q_max dan cek kembali TC.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah produk ber-Q* = 2.000 unit tetapi rak gudang hanya muat 1.000 unit; memesan Q = 1.000 unit menaikkan frekuensi pesan 2x namun menjaga lantai lorong tetap aman. Latihan: bila 1 palet berisi 50 unit dan tersedia 16 slot rak, berapa batas Q_max? (kunci: 800 unit).</p>
  <h4>Batas Cakupan</h4><p>Desain rak gudang vertikal dibahas pada Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan teori EOQ dengan kendala fisik gudang. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Membatasi Lot oleh Umur Simpan (Shelf Life)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerugian barang kedaluwarsa pada bahan kimia, lem, cat, atau karet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jarak antar-pesan T terhadap batas umur simpan maksimum.</p>
  <h4>Poin bahasan</h4><p>Tidak boleh memesan untuk kebutuhan 6 bulan jika bahan hanya tahan 2 bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_max_umur = d_harian x Umur_simpan_aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil umur simpan produk (mis. 60 hari) dan beri margin aman 20% (48 hari). (2) Kalikan dengan pemakaian harian d. (3) Batasi Q &lt;= Q_max_umur.</p>
  <h4>Contoh &amp; latihan</h4><p>Lem industri tahan 60 hari (aman 45 hari) dengan pemakaian 10 liter/hari memiliki batas Q_max_umur = 450 liter; jika EOQ = 600 liter, turunkan ke 450 liter. Latihan: bila umur simpan aman 30 hari dan pemakaian 8 unit/hari, berapa Q maksimum yang aman? (kunci: 240 unit).</p>
  <h4>Batas Cakupan</h4><p>Aturan FEFO (First Expired First Out) diterapkan di gudang.</p>
  <h4>Keterkaitan</h4><p>Penting bagi industri makanan, farmasi, dan elastomer. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Kontrak Blanket PO (Kunci Harga, Kirim Bertahap)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keuntungan harga diskon tahunan dengan pengiriman lot kecil EOQ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan gabungan antara diskon beli dan biaya simpan rendah.</p>
  <h4>Poin bahasan</h4><p>Blanket PO adalah solusi menang-menang bagi pabrik maupun pemasok.</p>
  <h4>Definisi &amp; notasi</h4><p>Total hemat = Diskon_harga + Hemat_biaya_simpan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Negosiasikan komitmen volume 1 tahun dengan harga diskon. (2) Jadwalkan pengiriman tiap bulan/minggu sesuai EOQ. (3) Pantau kepastian pasokan melalui SLA pengiriman.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengunci harga diskon 5% untuk 10.000 unit (@Rp 100 rb -> hemat Rp 50 jt) sambil tetap mengirim tiap bulan (hemat biaya simpan Rp 25 jt vs kirim sekaligus) memberi manfaat total Rp 75 jt/tahun. Latihan: bila biaya simpan turun dari Rp 40 jt menjadi Rp 10 jt berkat kirim bertahap, berapa persen penghematan biaya simpan? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4.</p>
  <h4>Keterkaitan</h4><p>Praktik terbaik bagian pembelian modern. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Reorder Point (ROP), Safety Stock, dan Service Level</h2></summary>
<p><em>Catatan:</em> Menentukan kapan tepat harus memesan ulang dan berapa stok penyangga untuk menahan ketidakpastian.</p>
  <details>
  <summary><h3>A. Reorder Point Dasar Tanpa Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung titik pemesanan ulang ketika permintaan dan waktu tunggu konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin barang baru tiba tepat saat stok lama mencapai nol.</p>
  <h4>Poin bahasan</h4><p>ROP menjawab pertanyaan 'kapan memesan', sedangkan EOQ menjawab 'berapa banyak'.</p>
  <h4>Definisi &amp; notasi</h4><p>ROP = d x L (dengan d = permintaan per hari, L = lead time dalam hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Konversi permintaan tahunan D menjadi rata-rata harian d = D / hari_kerja. (2) Ambil waktu tunggu pemasok L dalam hari. (3) Kalikan d x L.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika permintaan d = 40 unit/hari dan lead time pemasok L = 5 hari kerja, maka ROP = 40 x 5 = 200 unit (terbitkan PO begitu stok di sistem menyentuh 200 unit). Latihan: bila D = 6.000 unit/tahun (300 hari kerja) dan L = 8 hari, hitung ROP dasar (kunci: 20 x 8 = 160 unit).</p>
  <h4>Batas Cakupan</h4><p>Untuk permintaan/lead time acak wajib ditambah Safety Stock (Subbab 5B-D).</p>
  <h4>Keterkaitan</h4><p>Pasangan wajib dari rumus EOQ. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Safety Stock Saat Permintaan Bervariasi (Lead Time Tetap)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bantalan stok pengaman dari standar deviasi permintaan harian dan target layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai Z-score yang sesuai dengan service level (90%, 95%, 99%).</p>
  <h4>Poin bahasan</h4><p>Stok pengaman meningkat mengikuti akar waktu tunggu L.</p>
  <h4>Definisi &amp; notasi</h4><p>SS = Z x sigma_d x akar(L); ROP = d x L + SS.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung simpangan baku permintaan harian sigma_d. (2) Pilih Z dari target service level (95% -> 1,65; 99% -> 2,33). (3) Kalikan Z x sigma_d x akar(L).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan d = 50 unit/hari, sigma_d = 10 unit/hari, L = 4 hari, dan target service level 95% (Z = 1,65): SS = 1,65 x 10 x akar(4) = 33 unit; ROP = 200 + 33 = 233 unit. Latihan: hitung SS bila target naik menjadi 99% (Z = 2,33) (kunci: 2,33 x 10 x 2 = 46,6 -> 47 unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk biaya penalti keterlambatan khusus.</p>
  <h4>Keterkaitan</h4><p>Rumus inti manajemen risiko stok. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Non-Linear Service Level vs Biaya Safety Stock</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa mengejar 99,9% jauh lebih mahal daripada 95%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan lonjakan nilai Z antara 90%, 95%, 98%, dan 99%.</p>
  <h4>Poin bahasan</h4><p>Kenaikan 4% terakhir (dari 95% ke 99%) menuntut tambahan stok pengaman sekitar 41%.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_90 = 1,28; Z_95 = 1,65; Z_98 = 2,05; Z_99 = 2,33; Z_99,9 = 3,09.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung SS pada beberapa tingkat layanan (90, 95, 99%). (2) Kalikan dengan biaya simpan tahunan H. (3) Pilih tingkat layanan optimal per kelas ABC (mis. A=98%, B=95%, C=90%).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sigma_d = 10 dan L = 4 hari, 95% butuh 33 unit, 99% butuh 47 unit (+42%), dan 99,9% butuh 62 unit (+88% dari 95%!). Latihan: bila H = Rp 100 rb/unit/th, berapa tambahan biaya simpan tahunan saat naik dari 95% (33 unit) ke 99,9% (62 unit)? (kunci: 29 x Rp 100 rb = Rp 2,9 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Kurva biaya ini menjadi dasar diskusi realistis dengan tim penjualan.</p>
  <h4>Keterkaitan</h4><p>Menghindari target layanan seragam 99,9% yang memboroskan modal. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Safety Stock Saat Permintaan dan Lead Time Keduanya Acak</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan variasi permintaan dan ketidakpastian keterlambatan pemasok dalam satu rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan akar jumlah kuadrat varians dari dua sumber ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Pemasok yang sering terlambat memaksa gudang menahan stok jauh lebih banyak daripada variasi permintaan.</p>
  <h4>Definisi &amp; notasi</h4><p>SS = Z x akar(L x sigma_d^2 + d^2 x sigma_L^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Siapkan d, sigma_d, rata-rata L, dan simpangan baku waktu tunggu sigma_L. (2) Hitung kedua suku varians di dalam akar. (3) Tarik akar dan kalikan Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan d = 50, sigma_d = 10, L = 4 hari, sigma_L = 1 hari, Z = 1,65: SS = 1,65 x akar(4(100) + 2500(1)) = 1,65 x akar(2900) = 88,9 -> 89 unit (melonjak 2,7x dibanding SS 33 unit saat L konstan!). Latihan: bila sigma_L turun ke 0,5 hari, hitung suku kedua d^2 x sigma_L^2 (kunci: 2500 x 0,25 = 625).</p>
  <h4>Batas Cakupan</h4><p>Untuk distribusi permintaan sangat miring/jarang dipakai distribusi Poisson.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa keandalan pemasok lebih penting dari sekadar harga murah. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Review Berkelanjutan (Q-System) vs Review Berkala (P-System)</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara memantau stok terus-menerus atau memeriksa tiap tanggal tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan safety stock pada sistem Q (berbasis ROP) vs sistem P (berbasis interval).</p>
  <h4>Poin bahasan</h4><p>Sistem P butuh safety stock lebih besar karena harus melindungi rentang (T_review + L).</p>
  <h4>Definisi &amp; notasi</h4><p>SS_P = Z x sigma_d x akar(T_review + L).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan Q-System (perpetual) untuk barang mahal Kelas A. (2) Gunakan P-System (tiap Senin/awal bulan) untuk pemasok multi-item agar kirim bareng. (3) Bandingkan tambahan SS sistem P.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sigma_d = 10, L = 4 hari, Z = 1,65: Q-System butuh 1,65(10)akar(4) = 33 unit; P-System dengan review tiap 5 hari butuh 1,65(10)akar(9) = 49,5 -> 50 unit (+51,5% lebih besar). Latihan: hitung SS untuk P-System bila T_review = 12 hari dan L = 4 hari (kunci: 1,65 x 10 x 4 = 66 unit).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5.</p>
  <h4>Keterkaitan</h4><p>Panduan memilih kebijakan operasi gudang harian. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Inventory Turnover dan Kesehatan Modal Kerja</h2></summary>
<p><em>Catatan:</em> Mengukur seberapa cepat persediaan berputar menjadi penjualan dan uang kas perusahaan.</p>
  <details>
  <summary><h3>A. Menghitung Inventory Turnover (Perputaran Stok)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur efisiensi modal kerja dengan membagi COGS terhadap nilai persediaan rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kecepatan putaran stok antar-kuartal dan terhadap tolok ukur industri.</p>
  <h4>Poin bahasan</h4><p>Makin tinggi rasio perputaran, makin sedikit modal mengendap di gudang.</p>
  <h4>Definisi &amp; notasi</h4><p>Turnover = COGS_tahunan / Nilai_stok_rata_rata (kali/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil harga pokok penjualan (COGS) selama 12 bulan. (2) Hitung rata-rata saldo stok awal dan akhir. (3) Bagi COGS dengan rata-rata stok.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik dengan COGS Rp 12 M/tahun dan rata-rata nilai stok Rp 2 M memiliki Turnover = 12 / 2 = 6 kali/tahun. Latihan: jika stok berhasil dipangkas menjadi Rp 1,5 M pada COGS sama, hitung Turnover baru (kunci: 8 kali/tahun).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan harus dilakukan dalam jenis industri yang sebanding.</p>
  <h4>Keterkaitan</h4><p>Metrik eksekutif utama laporan manajemen persediaan. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Days of Supply (DOS / Hari Persediaan)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rasio turnover menjadi angka hari yang lebih mudah dipahami tim operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui berapa hari pabrik dapat terus berjalan jika seluruh pengiriman berhenti.</p>
  <h4>Poin bahasan</h4><p>Angka DOS langsung memperlihatkan apakah stok saat ini gemuk atau kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>DOS = 365 / Turnover (atau Stok_saat_ini / Pemakaian_harian).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil angka Turnover tahunan. (2) Bagi 365 (atau 300 hari kerja) dengan Turnover. (3) Bandingkan terhadap target perusahaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Turnover 6 kali/tahun, DOS = 365 / 6 = 60,8 hari (~2 bulan stok). Latihan: jika Turnover naik menjadi 10 kali/tahun, berapa hari nilai DOS-nya? (kunci: 36,5 hari).</p>
  <h4>Batas Cakupan</h4><p>Gunakan angka hari kerja jika menghitung tingkat lantai pabrik.</p>
  <h4>Keterkaitan</h4><p>Indikator harian bagi manajer PPIC. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Mendeteksi Slow-Moving dan Dead Stock</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi barang yang tidak bergerak selama 6-12 bulan agar tidak memakan ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase modal beku di gudang akibat stok mati.</p>
  <h4>Poin bahasan</h4><p>Dead stock terus menelan biaya simpan, asuransi, dan menyempitkan rak barang laku.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio dead stock (%) = (nilai_tanpa_gerak_12bln / total_nilai_stok) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tarik laporan tanggal keluar terakhir tiap SKU. (2) Pisahkan SKU &gt; 6 bulan (slow-moving) dan &gt; 12 bulan (dead stock). (3) Susun rencana obral, substitusi, atau scrap.</p>
  <h4>Contoh &amp; latihan</h4><p>Gudang senilai Rp 3 M menemukan Rp 240 jt barang tidak bergerak &gt; 12 bulan (8% dead stock) yang memakan 15% slot rak aktif. Latihan: bila barang tersebut dijual diskon 50% (dapat Rp 120 jt tunai) dan membebaskan biaya simpan Rp 48 jt/th, berapa kas masuk tahun pertama? (kunci: Rp 168 jt).</p>
  <h4>Batas Cakupan</h4><p>Kebijakan akuntansi penghapusan stok berada di departemen keuangan.</p>
  <h4>Keterkaitan</h4><p>Cara cepat membebaskan ruang dan kas tanpa proyek besar. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Cash-to-Cash Cycle Time Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lama stok mengendap (DOS) dengan kecepatan perputaran uang perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana menurunkan DOS langsung memperbaiki arus kas.</p>
  <h4>Poin bahasan</h4><p>Stok adalah uang tunai yang sementara berubah bentuk menjadi baja atau kardus di rak.</p>
  <h4>Definisi &amp; notasi</h4><p>C2C = DOS + DSO (piutang) - DPO (utang pemasok).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil angka DOS dari gudang. (2) Tambahkan hari penagihan pelanggan (DSO) dan kurangkan hari bayar pemasok (DPO). (3) Pantau pengurangan C2C tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika DOS = 45 hari, DSO = 30 hari, dan DPO = 35 hari, maka C2C = 45 + 30 - 35 = 40 hari uang berputar di luar kas. Latihan: bila DOS turun menjadi 30 hari dengan DSO dan DPO tetap, berapa hari C2C baru? (kunci: 25 hari).</p>
  <h4>Batas Cakupan</h4><p>Rincian analisis keuangan korporat berada di bidang Manajemen Keuangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pekerjaan gudang ke laporan direksi. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Menyeimbangkan Perputaran Tinggi vs Risiko Kosong</h3></summary>
  <p><strong>Catatan:</strong> Menghindari obsesi memangkas stok terlalu ekstrem hingga lini sering berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan rentang target Turnover dan OTD secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>Menaikkan Turnover 2x lipat sambil membiarkan OTD jatuh ke 70% justru merusak kepercayaan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan KPI wajib: (Turnover &amp; Service Level / Fill Rate).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tampilkan Turnover berdampingan dengan tingkat pemenuhan pesanan (Fill Rate). (2) Turunkan stok hanya setelah lead time atau variabilitas membaik. (3) Jaga Fill Rate minimal &gt;= 95%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik yang menaikkan Turnover dari 6 ke 8 sambil mempertahankan Fill Rate 97% dinyatakan sehat; jika Fill Rate jatuh ke 85%, berarti pemangkasan stok terlalu agresif. Latihan: dari 200 pesanan bulan ini, 192 terpenuhi penuh dari stok; berapa persen Fill Rate pesanan? (kunci: 96%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6.</p>
  <h4>Keterkaitan</h4><p>Pandangan seimbang efisiensi modal dan kepuasan pelanggan. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kapan JIT Menggantikan EOQ dan Stok Pengaman</h2></summary>
<p><em>Catatan:</em> Memahami transisi bertahap dari sistem push ber-lot besar ke sistem tarik JIT yang ramping.</p>
  <details>
  <summary><h3>A. Asumsi yang Berbeda antara EOQ dan JIT</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tujuan EOQ (menerima biaya setup apa adanya) vs JIT (menurunkan biaya setup menuju nol).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan rumus EOQ bahwa saat S mendekati nol, ukuran lot Q* ikut mendekati 1.</p>
  <h4>Poin bahasan</h4><p>JIT tidak menolak matematika EOQ; JIT justru mengubah parameter input S dan L di dalamnya!</p>
  <h4>Definisi &amp; notasi</h4><p>Jika S -&gt; 0, maka Q* = akar(2DS/H) -&gt; 0 (one-piece flow).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung Q* dengan biaya setup S awal. (2) Pangkas S sebesar 75% atau 90% lewat SMED. (3) Hitung ulang Q* untuk melihat penurunan ukuran lot alami.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat S turun dari Rp 400 rb menjadi Rp 10 rb (turun 97,5%) pada D = 10.000 dan H = Rp 4 rb, Q* jatuh dari 1.414 unit menjadi 224 unit (-84,2%). Latihan: bila S dipangkas lagi menjadi Rp 2.500, hitung nilai Q* (kunci: akar(12.500) = 112 unit).</p>
  <h4>Batas Cakupan</h4><p>Penerapan lengkap sistem tarik JIT/Kanban dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menyatukan jembatan teoritis antara EOQ dan Lean. Sumber: Groover (2022), Bab 26.</p>
  </details>
  <details>
  <summary><h3>B. Prasyarat Wajib Sebelum Memangkas Stok ke JIT</h3></summary>
  <p><strong>Catatan:</strong> Menilai kesiapan kestabilan permintaan, mutu pemasok, dan jarak logistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kehancuran produksi akibat memaksa JIT saat pemasok belum andal.</p>
  <h4>Poin bahasan</h4><p>Memotong stok pengaman tanpa memperbaiki sigma_L dan mutu pemasok hanya akan menghentikan pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Target minimum pra-JIT: OTD pemasok &gt;= 98% dan defect &lt; 1%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Audit ketepatan waktu pengiriman pemasok 6 bulan terakhir. (2) Perpendek lead time lewat kontrak lokal. (3) Kurangi stok bertahap 10-20% per kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasok lokal yang mampu mengirim tiap hari dengan OTD 99% layak beralih ke JIT; pemasok impor ber-lead time 60 hari +/-15 hari tetap wajib memakai EOQ + safety stock. Latihan: bila dari 50 pengiriman pemasok hanya 42 tepat waktu (84%), apakah sudah layak beralih ke JIT tanpa safety stock? (kunci: belum layak).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi vendor penuh dibahas pada Buku 60.</p>
  <h4>Keterkaitan</h4><p>Melindungi pabrik dari risiko 'lean ekstrem' yang rapuh. Sumber: Hopp &amp; Spearman (2008), Bab 4 &amp; 10.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Hibrida: JIT untuk Kelas A, EOQ untuk Kelas C</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan dua pendekatan secara bersamaan sesuai nilai SKU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoptimalkan perhatian tim logistik agar paling efisien.</p>
  <h4>Poin bahasan</h4><p>Sangat jarang satu pabrik menerapkan 100% JIT murni untuk semua barang termasuk baut mur.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan = biaya simpan Kelas A turun + biaya pesan Kelas C rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kirim harian/mingguan (JIT) untuk 15-20% item Kelas A termahal. (2) Gunakan EOQ/2-bin otomatis untuk 50% item Kelas C termurah. (3) Review berkala tiap 6 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan hibrida memangkas modal stok Kelas A sebesar 50% (bebas Rp 400 jt) sekaligus menjaga biaya administrasi pembelian Kelas C turun 40%. Latihan: jika 100 SKU dibagi 20 JIT dan 80 EOQ, berapa persen SKU yang dikelola lot ekonomis sederhana? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Penggabungan praktis dengan Analisis ABC (Bab 2).</p>
  <h4>Keterkaitan</h4><p>Strategi paling realistis bagi industri manufaktur Indonesia. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Vendor-Managed Inventory (VMI) untuk Barang Standar</h3></summary>
  <p><strong>Catatan:</strong> Menyerahkan pengisian ulang baut, mur, dan pelumas langsung kepada pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan jam administrasi staf pembelian pabrik.</p>
  <h4>Poin bahasan</h4><p>Pemasok memeriksa rak tiap minggu dan mengisi sesuai batas min-max yang disepakati.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat admin = jumlah_PO_dihapus x biaya_per_PO.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih SKU Kelas C standar bernilai kecil dan konsumsi stabil. (2) Sepakati batas min-max dan harga tahunan. (3) Biarkan pemasok menagih bulanan berdasarkan pemakaian aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengalihkan 60 SKU baut/mur ke VMI menghapus 180 PO/tahun (@Rp 150 rb/PO = hemat Rp 27 jt/tahun) dan menekan kejadian kehabisan baut menjadi nol. Latihan: bila 1 staf menghemat 20 jam/bulan dari pengurangan PO dan tarif Rp 60 rb/jam, berapa penghematan tahunannya? (kunci: Rp 14,4 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan topik stok dengan manajemen pemasok (Buku 60).</p>
  <h4>Keterkaitan</h4><p>Cara modern menyederhanakan Kelas C. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Meningkatkan Kematangan Sistem Persediaan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perjalanan dari tebak-tebakan -> EOQ/ROP -> ABC hibrida -> JIT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai posisi gudang perusahaan saat ini di 4 tangga kematangan.</p>
  <h4>Poin bahasan</h4><p>Perbaikan dilakukan bertahap tanpa melompati fondasi akurasi data (IRA).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kematangan = (level aktif / 4) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci IRA &gt;= 95% dulu (Level 1). (2) Terapkan EOQ/ROP dan safety stock (Level 2). (3) Pisahkan strategi ABC/hibrida (Level 3) lalu JIT di SKU siap (Level 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Gudang yang sudah mencapai IRA 96% dan menerapkan EOQ/ROP namun belum menjalankan ABC berada di Level 2 (50%); langkah berikut yang paling menguntungkan adalah klasifikasi ABC. Latihan: berapa persen skor bila sudah mencapai Level 3? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7.</p>
  <h4>Keterkaitan</h4><p>Peta jalan transformasi gudang realistis. Sumber: Hopp &amp; Spearman (2008), Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Studi Kasus Hitungan Lengkap: EOQ hingga ROP</h2></summary>
<p><em>Catatan:</em> Menyatukan seluruh rumus inti dalam lima latihan numerik bertahap.</p>
  <details>
  <summary><h3>A. Kasus 1: Komponen Bantalan Standar Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung EOQ, TC, N, T, dan ROP lengkap dari satu paket data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan seluruh rantai hitungan persediaan tanpa salah satuan.</p>
  <h4>Poin bahasan</h4><p>Pastikan D, H, dan L menggunakan satuan waktu yang konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>D = 12.000/th (300 hari); S = Rp 250 rb; H = Rp 6.000/unit/th; L = 5 hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) EOQ = akar(2 x 12.000 x 250.000 / 6.000) = 1.000 unit. (2) N = 12 kali/th; T = 25 hari. (3) d = 40/hari -> ROP = 200 unit.</p>
  <h4>Contoh &amp; latihan</h4><p>TC pada Q* = 12(250 rb) + 500(6 rb) = Rp 3 jt + Rp 3 jt = Rp 6 jt/tahun (terbukti seimbang tepat!). Latihan: hitung ulang ROP jika L molor menjadi 7 hari kerja (kunci: 40 x 7 = 280 unit).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan safety stock.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 3 dan Bab 5A sekaligus. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Menambahkan Safety Stock 95% dan 99%</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kenaikan ROP dan biaya simpan ekstra ketika permintaan berfluktuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan opsi layanan 95% vs 99% secara finansial.</p>
  <h4>Poin bahasan</h4><p>Keputusan layanan adalah kompromi antara biaya simpan dan rasa aman.</p>
  <h4>Definisi &amp; notasi</h4><p>d = 40/hari; sigma_d = 8/hari; L = 5 hari; H = Rp 6.000/unit/th.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) akar(L) = akar(5) = 2,236. (2) 95% (Z=1,65): SS = 1,65 x 8 x 2,236 = 29,5 -> 30 unit. (3) 99% (Z=2,33): SS = 41,7 -> 42 unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Naik dari 95% ke 99% hanya menambah 12 unit stok (Rp 72 rb/tahun), sangat murah untuk melindungi lini dari stockout jutaan rupiah! Latihan: hitung ROP untuk service level 99% (kunci: 200 + 42 = 242 unit).</p>
  <h4>Batas Cakupan</h4><p>Gunakan rumus gabungan Bab 5D bila sigma_L &gt; 0.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 5B-C secara nyata. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Menilai Tawaran Diskon Pemasok 3%</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah potongan harga 3% layak bila harus memesan 3.000 unit sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung TC lengkap termasuk harga beli D x C.</p>
  <h4>Poin bahasan</h4><p>Bandingkan Q* normal terhadap syarat minimum diskon.</p>
  <h4>Definisi &amp; notasi</h4><p>D = 12.000; S = Rp 250 rb; i = 20%; C_normal = Rp 30 rb (H = Rp 6 rb).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Normal (Q* = 1.000): TC = Rp 360 jt + Rp 6 jt = Rp 366 jt. (2) Diskon 3% (C = Rp 29,1 rb; H = Rp 5,82 rb; Q = 3.000): pesan = Rp 1 jt, simpan = Rp 8,73 jt, beli = Rp 349,2 jt.</p>
  <h4>Contoh &amp; latihan</h4><p>TC diskon = Rp 358,93 jt, menghemat Rp 7,07 jt/tahun dibanding normal (diskon layak diterima bila gudang cukup). Latihan: berapa tambahan biaya simpan tahunan pada skenario diskon dibanding normal? (kunci: Rp 8,73 jt - Rp 3 jt = Rp 5,73 jt).</p>
  <h4>Batas Cakupan</h4><p>Cek ruang rak dan umur simpan sebelum setuju.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 4A-B. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Dampak Keterlambatan Pemasok (sigma_L = 1,5 Hari)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lonjakan safety stock akibat jadwal kirim pemasok yang tidak pasti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan argumen angka untuk menekan vendor memperbaiki ketepatan kirim.</p>
  <h4>Poin bahasan</h4><p>Pemasok murah yang sering telat sering kali lebih mahal secara total karena memaksa safety stock tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>d = 40; sigma_d = 8; L = 5; sigma_L = 1,5; Z = 1,65.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Suku 1: 5 x 64 = 320. (2) Suku 2: 1.600 x 2,25 = 3.600. (3) SS = 1,65 x akar(3.920) = 103,3 -> 104 unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketidakpastian vendor sigma_L = 1,5 hari meledakkan safety stock dari 30 unit menjadi 104 unit (+247%!), mengunci tambahan modal 74 x Rp 30 rb = Rp 2,22 jt per SKU. Latihan: bila sigma_L turun ke 0,5 hari, berapa nilai suku kedua d^2 x sigma_L^2? (kunci: 400).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 5D.</p>
  <h4>Keterkaitan</h4><p>Bukti kuantitatif pentingnya evaluasi OTD pemasok. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Evaluasi Total Turnover dan Kas Bebas Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dampak penerapan EOQ/ABC terhadap laporan keuangan tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan manfaat finansial dalam bahasa direksi.</p>
  <h4>Poin bahasan</h4><p>Setiap penurunan stok rata-rata langsung melepaskan uang tunai.</p>
  <h4>Definisi &amp; notasi</h4><p>COGS = Rp 24 M; Stok lama = Rp 6 M; Target stok baru = Rp 4 M.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Turnover lama = 24 / 6 = 4x (DOS 91 hari). (2) Turnover baru = 24 / 4 = 6x (DOS 61 hari). (3) Kas bebas = Rp 2 M.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan biaya modal 12%/th, membebaskan Rp 2 M kas menghasilkan penghematan biaya bunga Rp 240 jt/tahun di luar penghematan ruang gudang. Latihan: bila biaya modal 15%/th, berapa penghematan bunga dari kas bebas Rp 2 M? (kunci: Rp 300 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 6A-B. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kesalahan Umum dalam Mengelola Persediaan</h2></summary>
<p><em>Catatan:</em> Mengenali 5 jebakan harian yang menggerus modal kerja atau memicu berhentinya produksi.</p>
  <details>
  <summary><h3>A. Lupa Mencampur Satuan Waktu (Tahunan vs Harian)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan fatal mengalikan D tahunan dengan L harian dalam rumus ROP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh satuan konsisten sebelum menekan tombol kalkulator.</p>
  <h4>Poin bahasan</h4><p>Kesalahan satuan adalah penyebab 80% salah hitung EOQ/ROP pada spreadsheet baru.</p>
  <h4>Definisi &amp; notasi</h4><p>D (unit/tahun) / hari_kerja = d (unit/hari); H harus per tahun jika D per tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Beri label satuan jelas di setiap sel header Excel. (2) Cek kewajaran angka akhir (apakah Q* lebih besar dari stok 1 tahun?). (3) Lakukan cek silang TC pesan = TC simpan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengalikan D = 12.000/th dengan L = 5 hari memberi ROP konyol 60.000 unit (5 tahun stok!) dibanding angka benar 40 x 5 = 200 unit. Latihan: bila H dinyatakan Rp 500/unit/bulan, berapa nilai H per tahun? (kunci: Rp 6.000/unit/tahun).</p>
  <h4>Batas Cakupan</h4><p>Audit satuan wajib sebelum PO otomatis diaktifkan.</p>
  <h4>Keterkaitan</h4><p>Mencegah pembelian berlebih yang memalukan. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Membiarkan Parameter ROP dan EOQ Beku Bertahun-Tahun</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa permintaan pasar berubah sehingga Q* lama menjadi usang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjadwalkan pembaruan ulang parameter D, L, dan sigma tiap 6 bulan.</p>
  <h4>Poin bahasan</h4><p>Parameter statis untuk produk yang penjualannya naik 50% akan memicu stockout beruntun.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang revisi: bila permintaan bergeser &gt;= +/-20% dari data lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tinjau tren pemakaian 6 bulan terakhir untuk Kelas A dan B. (2) Perbarui angka D, sigma_d, dan L di ERP. (3) Cek ulang apakah kapasitas rak masih cukup.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat permintaan naik dari 10.000 ke 14.400 (+44%), Q* seharusnya naik 20% (akar 1,44 = 1,2); memakai Q* lama menaikkan frekuensi pesan dan risiko kosong. Latihan: bila permintaan naik dari 10.000 ke 40.000 (4x), berapa kali lipat Q* naik? (kunci: akar 4 = 2x lipat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma peramalan deret waktu penuh.</p>
  <h4>Keterkaitan</h4><p>Menjaga sistem persediaan selalu aktual. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpan Stok Pengaman Ganda di Setiap Level</h3></summary>
  <p><strong>Catatan:</strong> Menghapus kebiasaan 'menyembunyikan stok pribadi' di bengkel dan gudang sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memusatkan safety stock yang terhitung di gudang resmi agar tidak ganda.</p>
  <h4>Poin bahasan</h4><p>Bila PPIC menyimpan 50 unit dan tiap supervisor diam-diam menyembunyikan 20 unit, modal pabrik bengkak tak terkendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Stok siluman = stok_aktual_total - stok_tercatat_ERP.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bangun kepercayaan bahwa gudang mampu melayani permintaan cepat. (2) Tarik kembali cadangan tidak resmi ke sistem ERP. (3) Jaga satu angka safety stock transparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyatukan 3 tumpukan cadangan tidak resmi memangkas total stok di pabrik dari 300 unit menjadi 180 unit (-40%, bebas modal Rp 60 jt). Latihan: bila 40 unit stok siluman (@Rp 500 rb) ditemukan saat sidak 5S, berapa nilai kas tersembunyi? (kunci: Rp 20 jt).</p>
  <h4>Batas Cakupan</h4><p>Terkait erat dengan disiplin 5S dan IRA.</p>
  <h4>Keterkaitan</h4><p>Masalah budaya paling sering di gudang pabrik. Sumber: Hopp &amp; Spearman (2008), Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Menganggap Lead Time Rata-Rata sebagai Kepastian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya mengabaikan variasi keterlambatan pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat tanggal janji vs tanggal tiba aktual setiap PO.</p>
  <h4>Poin bahasan</h4><p>Pemasok ber-rata-rata 5 hari bisa saja mengirim 3 hari lalu 7 hari; tanpa sigma_L, ROP selalu telat.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih = T_tiba_aktual - T_pesan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Simpan riwayat minimal 10 pengiriman terakhir tiap pemasok. (2) Hitung rata-rata L dan standar deviasi sigma_L. (3) Masukkan sigma_L ke rumus safety stock.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 5 pengiriman tercatat 4, 5, 6, 4, dan 6 hari (rata-rata 5 hari, rentang 2 hari); memperhitungkan sigma_L mencegah kekosongan di hari ke-6. Latihan: jika 10 pengiriman terdiri dari 8 tepat waktu dan 2 telat 3 hari, berapa persen keandalan OTD vendor tersebut? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Terkait erat dengan Bab 5D.</p>
  <h4>Keterkaitan</h4><p>Menyelamatkan produksi dari janji manis pemasok. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Tidak Membedakan Barang Konsumsi Rutin dari Spare Part</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penggunaan rumus EOQ biasa untuk suku cadang mesin yang jarang rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa suku cadang asuransi (insurance spares) memakai analisis risiko henti.</p>
  <h4>Poin bahasan</h4><p>Memakai EOQ pada motor khusus yang hanya rusak 1 kali per 5 tahun akan memberi hasil aneh.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas keputusan: stok min=1 jika lead time &gt; sisa P-F dan rugi henti sangat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan suku cadang slow-moving kritis ke daftar khusus. (2) Evaluasi biaya simpan tahunan vs biaya downtime 1 kali gagal. (3) Gunakan rumus EOQ hanya untuk item bergerak teratur.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu motor cadangan Rp 40 jt dengan biaya simpan Rp 8 jt/th tetap wajib disimpan bila risiko gagal tanpa stok menghentikan pabrik senilai Rp 200 jt. Latihan: bila rasio rugi gagal terhadap biaya simpan tahunan adalah 200/8, berapa rasio perlindungan modalnya? (kunci: 25x).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam spare part RCM ada pada Buku 26-27 (Manajemen Perawatan).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9. Mencegah penyalahgunaan rumus EOQ di luar asumsinya. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Cycle Counting dan Disiplin Akurasi Gudang</h2></summary>
<p><em>Catatan:</em> Menjaga keakuratan saldo ERP secara berkelanjutan tanpa menghentikan pabrik untuk stock opname tahunan.</p>
  <details>
  <summary><h3>A. Kelebihan Cycle Counting dibanding Stock Opname Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih gangguan operasi saat pabrik berhenti total vs hitung bertahap harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan penghematan jam lembur dan kecepatan koreksi kesalahan transaksi.</p>
  <h4>Poin bahasan</h4><p>Stock opname setahun sekali baru mengungkap salah catat 11 bulan kemudian; cycle counting harian menangkap kesalahan dalam hitungan hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat henti = hari_opname_dihapus x margin_harian.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hentikan kebijakan tutup gudang 2 hari setahun setelah IRA stabil &gt;= 95%. (2) Jadwalkan 5-15 SKU per pagi hari. (3) Investigasi akar selisih segera.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus 2 hari penutupan pabrik (margin Rp 100 jt/hari) menghemat Rp 200 jt kapasitas produksi/tahun dengan beban hanya 30 menit hitung/pagi. Latihan: bila tim menghitung 10 SKU/hari selama 250 hari kerja, berapa total hitungan per tahun? (kunci: 2.500 hitungan).</p>
  <h4>Batas Cakupan</h4><p>Audit fisik akuntansi eksternal tetap mengikuti peraturan pajak.</p>
  <h4>Keterkaitan</h4><p>Memastikan data masukan EOQ/ROP selalu bersih. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Toleransi Selisih (Count Tolerance)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas selisih jumlah/persen yang masih diterima tanpa penelusuran panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan toleransi ketat Kelas A (0%) dari toleransi timbang baut Kelas C (+/-5%).</p>
  <h4>Poin bahasan</h4><p>Menghitung ribuan mur satu per satu membuang waktu; timbangan hitung (counting scale) lebih ekonomis.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi nilai = |fisik - sistem| x harga_unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan toleransi 0% untuk Kelas A dan barang berharga tinggi. (2) Gunakan toleransi +/-2% untuk Kelas B dan +/-5% untuk baut/mur timbang Kelas C. (3) Catat setiap penyesuaian di jurnal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Kelas C (baut @Rp 500), selisih 10 buah dari 500 (2%, nilai Rp 5.000) lolos toleransi +/-5%; pada Kelas A (@Rp 1 jt), selisih 1 buah wajib langsung diinvestigasi. Latihan: bila saldo sistem 1.000 buah dengan toleransi +/-2%, berapa rentang fisik yang dianggap lulus? (kunci: 980 hingga 1.020 buah).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan rekonsiliasi faktur pemasok.</p>
  <h4>Keterkaitan</h4><p>Menghemat waktu petugas gudang tanpa kehilangan kontrol. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Metode Blind Count untuk Menghilangkan Bias</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penghitung tidak menyontek angka layar sistem sebelum menghitung fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan risiko 'penyesuaian asal cocok' yang menyembunyikan pencurian atau salah rak.</p>
  <h4>Poin bahasan</h4><p>Jika kertas kerja mencetak angka saldo ERP, penghitung lelah cenderung langsung mencentang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Persen temuan nyata = (selisih ditemukan blind / total sampel) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cetak lembar tugas hitung tanpa kolom jumlah sistem. (2) Minta petugas menulis hasil murni dari rak. (3) Bandingkan di kantor dan lakukan recount bila berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan blind count mengungkap 6 selisih nyata dari 50 SKU (12%) yang sebelumnya selalu tampak 100% cocok. Latihan: bila dari 80 SKU blind count terdapat 76 cocok, berapa persen IRA aktualnya? (kunci: 95%).</p>
  <h4>Batas Cakupan</h4><p>Software WMS mendukung blind count otomatis via barcode.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kejujuran metrik IRA gudang. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Analisis Akar Penyebab Selisih (Transaction Audit)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri apakah selisih berasal dari salah terima, salah ambil shift malam, atau salah BOM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan frekuensi selisih dalam diagram Pareto bulanan.</p>
  <h4>Poin bahasan</h4><p>Memperbaiki angka ERP tanpa memperbaiki proses penyebab hanya akan membuat selisih berulang minggu depan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi penyebab (%) = (kejadian penyebab / total selisih) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek 10 transaksi terakhir SKU yang berselisih. (2) Tandai apakah akibat lupa scan keluar, salah unit ukur (pcs vs box), atau salah rak. (3) Lakukan perbaikan sistemik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 selisih bulan ini, 12 kasus (60%) akibat lupa scan keluar shift malam, 5 (25%) salah konversi box-ke-pcs, dan 3 (15%) salah rak. Latihan: jika memperbaiki konversi satuan menghapus 5 kasus/bulan, berapa persen total selisih yang turun? (kunci: 25%).</p>
  <h4>Batas Cakupan</h4><p>Integrasi sensor RFID berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mengubah gudang dari reaktif menjadi preventif. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Biaya Kerugian Akibat Data Salah</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan IRA rendah ke rupiah biaya ekspedisi darurat dan kelebihan stok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun dukungan manajemen untuk penataan barcode dan SOP gudang.</p>
  <h4>Poin bahasan</h4><p>Ketika sistem mengira stok ada 100 padahal fisik 20, produksi mendadak berhenti kehabisan bahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya salah data = jumlah_stockout_palsu x biaya_darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat setiap kasus 'sistem ada tetapi rak kosong' selama 1 kuartal. (2) Hitung biaya kirim kilat dan jam henti mesin. (3) Bandingkan dengan biaya implementasi barcode.</p>
  <h4>Contoh &amp; latihan</h4><p>Enam kejadian 'stok hantu' per tahun masing-masing merugikan Rp 15 jt (total Rp 90 jt/tahun) jauh melebihi biaya sistem barcode Rp 40 jt (payback 5,3 bulan). Latihan: bila 4 kejadian dicegah dengan nilai Rp 12 jt/kejadian, berapa penghematan tahunan? (kunci: Rp 48 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Fondasi data sebelum menerapkan EOQ otomatis. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pemesanan Multi-Item dan Pengiriman Gabungan</h2></summary>
<p><em>Catatan:</em> Menghemat biaya truk dan administrasi dengan menggabungkan beberapa SKU dari pemasok yang sama.</p>
  <details>
  <summary><h3>A. Joint Replenishment (Pemesanan Bersama Satu Vendor)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan beberapa SKU dalam satu PO dan satu pengiriman truk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan biaya kirim tetap S saat 4 SKU dikirim bersamaan.</p>
  <h4>Poin bahasan</h4><p>Ongkos truk tidak selalu naik 4x lipat jika 4 jenis barang muat dalam 1 kontainer yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>S_efektif = S_utama + jumlah s_i_kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kelompokkan SKU yang berasal dari pemasok yang sama. (2) Satukan siklus pemesanan pada tanggal sama (mis. tiap awal bulan). (3) Hitung total biaya pesan gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat SKU masing-masing butuh truk Rp 1 jt (total Rp 4 jt/siklus); digabung dalam 1 pengiriman biaya menjadi Rp 1,3 jt (hemat Rp 2,7 jt atau -67,5% per siklus). Latihan: bila gabungan dilakukan 12 kali/tahun, berapa penghematan logistik tahunan? (kunci: Rp 32,4 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Optimasi rute truk penuh dibahas di Buku 69.</p>
  <h4>Keterkaitan</h4><p>Praktik harian departemen pembelian industri. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Menyesuaikan Ukuran Lot ke Kelipatan Palet atau Truk</h3></summary>
  <p><strong>Catatan:</strong> Membulatkan EOQ agar ruang angkutan penuh dan tidak merusak kemasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan kurva landai EOQ untuk membenarkan pembulatan ke kapasitas muat.</p>
  <h4>Poin bahasan</h4><p>Memesan 940 unit saat 1 palet berisi 500 unit memicu pengiriman palet setengah kosong yang rawan rusak.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi truk (%) = (jumlah_palet_kirim / kapasitas_maks_truk) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung EOQ teoritis. (2) Bulatkan ke kelipatan palet terdekat (100, 500, dst.). (3) Verifikasi penalti biaya TC menggunakan rumus sensitivitas Bab 3E.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Q* = 940 dan 1 palet = 500 unit, membulatkan ke Q = 1.000 (2 palet penuh) hanya menaikkan biaya total 0,2% sambil memangkas risiko kerusakan 50%. Latihan: bila 1 truk muat 12 palet dan dikirim 9 palet, berapa persen utilisasi ruang truknya? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Pengaturan susunan kontainer 3D di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menyatukan matematika EOQ dengan realitas angkutan. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Mengatasi Kendala Anggaran Pembelian Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Membagi jatah kas terbatas ketika nilai seluruh Q* melebihi pagu bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pengali skala proporsional agar seluruh SKU tetap seimbang.</p>
  <h4>Poin bahasan</h4><p>Bila kas gudang dibatasi Rp 500 jt, Anda tidak boleh membiarkan 2 SKU memakan seluruh anggaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor skala = Pagu_anggaran / Total_nilai_EOQ_awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung total nilai uang semua stok rata-rata (Q*/2 x C). (2) Bandingkan dengan pagu kas maksimum. (3) Skalakan semua Q* turun secara proporsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika total nilai stok rata-rata awal Rp 600 jt sedangkan pagu hanya Rp 480 jt, faktor skala = 480/600 = 0,80 (seluruh ukuran lot Q* dikurangi 20%). Latihan: bila SKU A awalnya Q* = 500 unit, berapa ukuran lot barunya setelah skala 0,80? (kunci: 400 unit).</p>
  <h4>Batas Cakupan</h4><p>Optimasi Lagrange lanjutan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Solusi praktis saat perusahaan memperketat arus kas. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Kesalahan Min-Order Quantity (MOQ) Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menilai biaya tersembunyi ketika pemasok memaksa MOQ jauh di atas EOQ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tambahan bulan stok mengendap akibat syarat MOQ.</p>
  <h4>Poin bahasan</h4><p>Harga murah dengan MOQ 2 tahun pemakaian sering kali merusak arus kas dan risiko usang.</p>
  <h4>Definisi &amp; notasi</h4><p>Bulan stok = MOQ / pemakaian_per_bulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan MOQ pemasok terhadap pemakaian bulanan. (2) Hitung biaya simpan selama barang habis terpakai. (3) Negosiasikan MOQ lebih kecil atau cari vendor alternatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemakaian 100 unit/bulan dengan syarat MOQ 1.200 unit mengunci 12 bulan stok (@Rp 50 rb = Rp 60 jt; biaya simpan Rp 6 jt untuk rata-rata 6 bulan). Latihan: bila pemasok B menawarkan harga sama dengan MOQ 300 unit, berapa bulan stok rata-rata (MOQ/2 / 100)? (kunci: 1,5 bulan).</p>
  <h4>Batas Cakupan</h4><p>Strategi negosiasi pemasok dibahas pada Buku 60.</p>
  <h4>Keterkaitan</h4><p>Menjaga likuiditas pabrik kecil dan menengah. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Konsolidasi Pemasok untuk Mengurangi Kompleksitas SKU</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan jumlah pemasok barang sejenis agar volume gabungan lebih kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan administrasi PO dan peningkatan daya tawar harga.</p>
  <h4>Poin bahasan</h4><p>Membeli baut dari 5 toko berbeda menyulitkan pengawasan mutu dan menaikkan ongkos kirim.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan = (PO_lama - PO_baru) x biaya_per_PO.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Petakan SKU sejenis yang tersebar di banyak vendor. (2) Pilih 1 vendor utama + 1 cadangan. (3) Satukan jadwal kirim mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengurangi vendor kemasan dari 4 menjadi 1 memangkas PO tahunan dari 96 menjadi 24 (hemat 72 PO x Rp 150 rb = Rp 10,8 jt/th) plus diskon volume 3%. Latihan: berapa persen penurunan jumlah PO dari 96 menjadi 24? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11.</p>
  <h4>Keterkaitan</h4><p>Sinergi pengadaan dan pengendalian stok. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Persediaan Musiman dan Model Newsvendor Dasar</h2></summary>
<p><em>Catatan:</em> Menentukan jumlah pesan optimal untuk barang yang hanya laku satu musim atau cepat basi.</p>
  <details>
  <summary><h3>A. Kapan EOQ Tidak Berlaku (Single-Period Model)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan barang berulang tahunan dari barang sekali pesan (musiman/event).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali risiko sisa tak terjual (overage) vs risiko kurang stok (underage).</p>
  <h4>Poin bahasan</h4><p>Produk musiman, kalender, atau suku cadang proyek khusus tidak bisa disimpan ke tahun depan tanpa diskon besar.</p>
  <h4>Definisi &amp; notasi</h4><p>C_u = biaya kekurangan (rugi margin); C_o = biaya kelebihan (harga beli - nilai sisa).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung keuntungan margin yang hilang jika kurang 1 unit (C_u). (2) Hitung kerugian bersih jika sisa 1 unit tak terjual (C_o). (3) Gunakan kedua angka di rasio kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kaos acara dijual Rp 100 rb, modal Rp 60 rb, dan sisa dijual obral Rp 30 rb: C_u = 100 - 60 = Rp 40 rb; C_o = 60 - 30 = Rp 30 rb. Latihan: hitung C_u dan C_o bila harga jual Rp 150 rb, modal Rp 90 rb, dan nilai sisa Rp 10 rb (kunci: C_u = Rp 60 rb; C_o = Rp 80 rb).</p>
  <h4>Batas Cakupan</h4><p>Derivasi integral probabilitas penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi EOQ untuk skenario pesanan satu kali. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Critical Ratio (Rasio Kritis)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan target service level optimal secara finansial pada model newsvendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan seberapa mahal kehabisan stok dibanding kelebihan stok.</p>
  <h4>Poin bahasan</h4><p>Jika margin tinggi dan barang sisa masih laku, Anda boleh berani memesan lebih banyak.</p>
  <h4>Definisi &amp; notasi</h4><p>CR = C_u / (C_u + C_o).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung C_u dan C_o. (2) Bagi C_u dengan (C_u + C_o). (3) Gunakan CR sebagai peluang kumulatif target pada distribusi permintaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh C_u = Rp 40 rb dan C_o = Rp 30 rb, CR = 40 / (40 + 30) = 0,571 (57,1% target service level optimal). Latihan: bila C_u = Rp 80 rb dan C_o = Rp 20 rb, hitung nilai Critical Ratio (kunci: 0,80 atau 80%).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari target 95% seragam yang sering dipakai tanpa analisis.</p>
  <h4>Keterkaitan</h4><p>Inti keputusan pembelian berbasis margin. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Menentukan Jumlah Pesan Optimal Newsvendor (Q*)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah Critical Ratio menjadi jumlah unit pesan menggunakan Z-score.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Q* = rata-rata + Z x sigma.</p>
  <h4>Poin bahasan</h4><p>Jika CR &lt; 0,50 maka nilai Z negatif sehingga Q* berada di bawah rata-rata permintaan!</p>
  <h4>Definisi &amp; notasi</h4><p>Q* = mu + Z(CR) x sigma.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Estimasi rata-rata permintaan mu dan simpangan baku sigma. (2) Cari Z sesuai CR (CR=0,50 -> Z=0; CR=0,80 -> Z=0,84; CR=0,84 -> Z=1,0). (3) Hitung Q* = mu + Z x sigma.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mu = 500 unit, sigma = 100 unit, dan CR = 0,84 (Z = 1,0), maka Q* = 500 + 1,0(100) = 600 unit. Latihan: bila CR = 0,50 (Z = 0) dengan mu = 400 dan sigma = 80, berapa Q* optimal? (kunci: 400 unit).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini mengasumsikan distribusi permintaan mendekati normal.</p>
  <h4>Keterkaitan</h4><p>Menjawab secara ilmiah 'berapa banyak stok untuk promo/musim'. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Nilai Sisa (Salvage Value) yang Mengubah Q*</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana saluran cuci gudang mengubah keberanian memesan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan C_o saat nilai jual sisa dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Semakin tinggi nilai sisa, semakin rendah risiko overage sehingga Q* boleh naik mendekati puncak permintaan.</p>
  <h4>Definisi &amp; notasi</h4><p>C_o = Biaya_beli - Nilai_sisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cari opsi daur ulang, retur, atau jual grosir untuk stok sisa. (2) Perbarui nilai C_o. (3) Hitung ulang CR dan Q*.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan nilai sisa dari Rp 0 ke Rp 40 rb (biaya beli Rp 60 rb, C_u Rp 40 rb) menurunkan C_o dari Rp 60 rb ke Rp 20 rb sehingga CR melonjak dari 40% menjadi 66,7%. Latihan: hitung CR jika nilai sisa naik lagi menjadi Rp 50 rb (C_o = 10 rb, C_u = 40 rb) (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemasaran e-commerce obral.</p>
  <h4>Keterkaitan</h4><p>Kunci mengurangi risiko stok mati pada barang musiman. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Mengevaluasi Akurasi Ramalan Pasca-Musim</h3></summary>
  <p><strong>Catatan:</strong> Mengukur selisih realisasi penjualan terhadap Q* awal guna memperbaiki musim berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase bias peramalan.</p>
  <h4>Poin bahasan</h4><p>Mencatat apakah musim ini kekurangan (stockout) atau kelebihan (sisa) memperbaiki estimasi mu dan sigma.</p>
  <h4>Definisi &amp; notasi</h4><p>Error (%) = (Aktual - Q*) / Aktual x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekam total permintaan nyata (termasuk pesanan yang ditolak karena habis). (2) Bandingkan terhadap Q*. (3) Perbarui data historis untuk tahun depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Q* = 600 unit tetapi permintaan aktual mencapai 650 unit (kurang 50 unit), terjadi stockout 7,7%. Latihan: jika sisa tak terjual 60 unit dari Q* = 600 unit, berapa persen kelebihan stoknya? (kunci: 10%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menciptakan siklus belajar berkelanjutan tahunan. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Bullwhip Effect dan Koordinasi Rantai Pasok</h2></summary>
<p><em>Catatan:</em> Memahami mengapa perubahan kecil pesanan pelanggan membesar menjadi gelombang liar di pabrik.</p>
  <details>
  <summary><h3>A. Pengertian Bullwhip Effect dalam Persediaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana varians pesanan membesar dari ritel -> grosir -> pabrik -> bahan baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio pembesaran varians antar-eselon rantai pasok.</p>
  <h4>Poin bahasan</h4><p>Perubahan permintaan konsumen 5% bisa berubah menjadi ayunan pesanan bahan baku 40% di pemasok hulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio Bullwhip = Varians_Pesanan / Varians_Permintaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan simpangan baku pesanan masuk pabrik vs penjualan akhir toko. (2) Kuadratkan rasio keduanya. (3) Cari penyebab utamanya (batching, panik, promo).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika variasi penjualan toko adalah +/-10 unit (varians 100) tetapi pesanan ke pabrik berayun +/-30 unit (varians 900), rasio Bullwhip = 9,0x lipat! Latihan: bila simpangan baku pesanan 20 dan penjualan akhir 10, berapa rasio Bullwhip variansnya? (kunci: 20^2 / 10^2 = 4,0x).</p>
  <h4>Batas Cakupan</h4><p>Simulasi Beer Game penuh berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber masalah 'bulan ini lembur, bulan depan sepi'. Sumber: Hopp &amp; Spearman (2008), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Empat Penyebab Utama Bullwhip Effect</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kesalahan peramalan, batching pesanan, fluktuasi harga, dan permainan jatah (rationing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tindakan pencegahan paling tepat untuk tiap penyebab.</p>
  <h4>Poin bahasan</h4><p>Setiap kali pabrik menaikkan batch bulanan atau menggelar promo dadakan, bullwhip memburuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor amplifikasi naik tajam seiring bertambahnya lead time L.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi praktik promo dadakan dan batching besar. (2) Bagi data penjualan riil (POS) langsung ke pemasok. (3) Terapkan harga stabil harian (everyday low price).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengurangi lead time pengiriman dari 16 hari ke 4 hari dan menghilangkan batching bulanan memangkas ayunan pesanan sebesar 60%. Latihan: jika 1 rantai memiliki 4 penyebab bullwhip dan 3 sudah dikendalikan, berapa persen kemajuan mitigasi? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Kontrak rantai pasok legal dibahas pada Manajemen Rantai Pasok.</p>
  <h4>Keterkaitan</h4><p>Menjaga pabrik bekerja dengan irama tenang dan terprediksi. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Berbagi Data Penjualan Riil (Information Sharing)</h3></summary>
  <p><strong>Catatan:</strong> Mengganti pesanan tebakan perantara dengan data pemakaian aktual hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengurangan safety stock saat ketidakpastian permintaan berkurang.</p>
  <h4>Poin bahasan</h4><p>Satu sumber kebenaran data menghilangkan lapisan 'tebak-tebakan' di setiap gudang.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat SS = SS_tanpa_data - SS_dengan_data.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kirim laporan pemakaian harian/mingguan kepada pemasok utama tiap Jumat. (2) Minta pemasok menyesuaikan jadwal produksi dengan pemakaian riil. (3) Evaluasi penurunan stok.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbagi data pemakaian mingguan memangkas sigma permintaan yang dilihat pemasok dari 25 unit menjadi 10 unit (-60%), menurunkan stok pengaman pemasok dari 82 unit ke 33 unit. Latihan: berapa unit stok pengaman yang berhasil dipangkas? (kunci: 49 unit).</p>
  <h4>Batas Cakupan</h4><p>Integrasi EDI/API komputer dibahas pada sistem informasi.</p>
  <h4>Keterkaitan</h4><p>Fondasi kolaborasi modern dengan pemasok kunci. Sumber: Hopp &amp; Spearman (2008), Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Stok Tersentralisasi vs Terdesentralisasi (Risk Pooling)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan pengurangan total safety stock saat stok beberapa cabang digabung di satu pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan akar-N dari penggabungan gudang wilayah.</p>
  <h4>Poin bahasan</h4><p>Kekurangan di satu kota sering kali bisa ditutup oleh kelebihan di kota lain bila stok digabung.</p>
  <h4>Definisi &amp; notasi</h4><p>SS_pusat = SS_cabang_gabungan / akar(n) (untuk n cabang independen identik).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung total safety stock jika disimpan terpisah di n gudang cabang. (2) Bagi dengan akar(n) untuk estimasi stok terpusat. (3) Bandingkan dengan tambahan ongkos kirim ke pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggabungkan 4 gudang cabang (masing-masing SS = 100 unit -> total 400 unit) menjadi 1 gudang pusat memangkas SS menjadi 400 / akar(4) = 200 unit (-50% stok!). Latihan: bila 9 gudang identik digabung menjadi 1 pusat (total awal 900 unit), berapa estimasi SS terpusat? (kunci: 900 / 3 = 300 unit).</p>
  <h4>Batas Cakupan</h4><p>Biaya pengiriman akhir (last mile) tetap harus dihitung terpisah.</p>
  <h4>Keterkaitan</h4><p>Rumus strategis penting bagi jaringan distribusi. Sumber: Hopp &amp; Spearman (2008), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Jadwal Pengiriman Merata (Level Delivery)</h3></summary>
  <p><strong>Catatan:</strong> Mengganti 1 truk besar akhir bulan menjadi 4 truk kecil tiap minggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan beban bongkar muat dermaga gudang dan ruang lantai.</p>
  <h4>Poin bahasan</h4><p>Pengiriman menumpuk di akhir bulan membuat gudang macet lalu kosong 3 minggu sisanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Puncak ruang rak turun sebanding penurunan ukuran pengiriman.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bagi kebutuhan bulanan menjadi 4 kali kirim mingguan sama besar. (2) Sepakati hari kirim berbeda untuk tiap pemasok (Senin, Selasa, dst.). (3) Pantau kestabilan ruang rak.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengirim 250 unit/minggu (vs 1.000 unit/bulan) memangkas kebutuhan area penerimaan gudang dari 80 m^2 menjadi 20 m^2 (-75%) dan memangkas antrean truk dari 6 jam ke 45 menit. Latihan: bila rata-rata stok siklus adalah Q/2, berapa penurunan stok siklus dari Q=1.000 ke Q=250? (kunci: dari 500 ke 125 unit, turun 75%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas pengiriman ke efisiensi gudang. Sumber: Groover (2022), Bab 26.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kapasitas Penyimpanan dan Penataan Fisik Gudang</h2></summary>
<p><em>Catatan:</em> Memastikan stok hasil hitungan EOQ dan safety stock benar-benar muat aman di dalam rak gudang.</p>
  <details>
  <summary><h3>A. Menghitung Kebutuhan Posisi Palet dari Q* dan SS</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan angka unit persediaan menjadi jumlah slot rak fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada barang bernilai tinggi menumpuk di lantai lorong.</p>
  <h4>Poin bahasan</h4><p>Gudang yang kelebihan kapasitas (&gt; 85% penuh) menjadi sangat lambat saat mencari barang.</p>
  <h4>Definisi &amp; notasi</h4><p>Slot_palet = ceil((SS + Q*/2) / unit_per_palet); puncak = ceil((SS + Q*) / unit_per_palet).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung stok puncak (SS + Q*). (2) Bagi dengan kapasitas unit per palet. (3) Tambahkan margin 15% untuk pergerakan aman forklift.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan SS = 200 unit, Q* = 1.000 unit (puncak 1.200 unit), dan isi 1 palet = 100 unit, dibutuhkan 12 slot palet puncak (rata-rata 7 slot). Latihan: bila 10 SKU serupa masing-masing butuh 8 slot puncak, berapa total slot termasuk margin 15%? (kunci: ceil(80 x 1,15) = 92 slot).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan struktur baja rak dibahas di Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan PPIC dengan tim gudang fisik. Sumber: Groover (2022), Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Golden Zone untuk Barang Fast-Moving</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan SKU paling sering diambil (Kelas A) di dekat pintu keluar setinggi pinggang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghemat waktu jalan kaki dan mengurangi kelelahan angkat operator.</p>
  <h4>Poin bahasan</h4><p>Prinsip Pareto berlaku di ruang: 20% SKU menyumbang 80% kunjungan picking harian.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat waktu picking = jumlah_kunjungan x delta_jarak / kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urutkan SKU berdasarkan frekuensi ambil harian (bukan hanya nilai rupiah). (2) Taruh 20% teratas di rak bawah/tengah dekat area packing. (3) Pindahkan barang jarang laku ke rak atas/belakang.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan 10 SKU teraktif lebih dekat 20 meter memangkas jalan 400 meter/shift per picker (untuk 3 picker = 1,2 km/shift). Latihan: jika waktu ambil turun 10 detik/item untuk 300 item/shift, berapa menit dihemat? (kunci: 50 menit/shift).</p>
  <h4>Batas Cakupan</h4><p>Sistem gudang otomatis AS/RS dibahas di Groover Bab 11.</p>
  <h4>Keterkaitan</h4><p>Efisiensi langsung tanpa investasi perangkat lunak. Sumber: Groover (2022), Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. FIFO vs FEFO vs LIFO dalam Penataan Rak</h3></summary>
  <p><strong>Catatan:</strong> Memilih aturan pengeluaran fisik agar barang lama tidak membusuk di belakang rak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penandaan tanggal kedatangan atau tanggal kedaluwarsa yang terlihat jelas.</p>
  <h4>Poin bahasan</h4><p>FIFO (First In First Out) mencegah stok usang; FEFO (First Expired First Out) wajib bagi bahan kimia/lem/cat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan FIFO = (batch keluar sesuai urutan / total batch keluar) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan rak alir atau 2 lorong (isi belakang, ambil depan) untuk FIFO alami. (2) Tempel label warna per bulan masuk. (3) Audit rak tiap minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan label warna per bulan memangkas kerugian bahan kedaluwarsa dari Rp 35 jt/tahun menjadi Rp 3 jt/tahun (-91,4%). Latihan: bila dari 50 pengambilan bahan kimia, 48 mengikuti urutan FEFO, berapa persen kepatuhannya? (kunci: 96%).</p>
  <h4>Batas Cakupan</h4><p>Valuasi keuangan FIFO/LIFO terpisah dari aliran fisik.</p>
  <h4>Keterkaitan</h4><p>Melindungi nilai persediaan dari penyusutan fisik. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Utilisasi Ruang Gudang (Honeycombing Loss)</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa tidak semua meter kubik udara gudang dapat terisi barang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas bersih setelah dikurangi lorong, area terima, dan celah tumpukan.</p>
  <h4>Poin bahasan</h4><p>Kapasitas bersih rak biasanya hanya 35-50% dari luas lantai kotor gedung.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi ruang = (slot terisi / total slot tersedia) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung total slot palet terpasang. (2) Hitung slot terisi saat pemeriksaan mingguan. (3) Segera bersihkan dead stock bila utilisasi melampaui 85%.</p>
  <h4>Contoh &amp; latihan</h4><p>Gudang 1.000 slot dengan 900 slot terisi (90%) memaksa operator memindah 2-3 palet setiap kali mengambil 1 barang (produktivitas jatuh 25%); menurunkan ke 780 slot (78%) memulihkan kecepatan. Latihan: bila dead stock memakan 120 slot, berapa persen utilisasi baru jika 120 slot dibersihkan dari 900 terisi? (kunci: 78%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14.</p>
  <h4>Keterkaitan</h4><p>Membuat perencanaan ruang gudang realistis. Sumber: Groover (2022), Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Keamanan Rak dan Pencegahan Kerusakan Stok</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas beban rak, pelindung tiang forklift, dan segregasi barang berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan biaya penyusutan akibat tertabrak, lembap, atau jatuh.</p>
  <h4>Poin bahasan</h4><p>Satu kali tabrakan forklift di rak tidak berpelindung dapat meruntuhkan stok jutaan rupiah.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kerusakan (%) = (nilai rusak / total nilai keluar) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang label kapasitas beban maksimum (kg) di tiap balok rak. (2) Pasang pelindung baja di kaki tiang sudut lorong. (3) Simpan bahan cair kimia di atas palet penampung tumpahan (spill pallet).</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang 10 pelindung kaki rak (Rp 5 jt) mencegah kerusakan 1 kolaps rak senilai Rp 150 jt plus risiko cedera. Latihan: bila barang bernilai Rp 1 M/bulan keluar gudang dengan rasio rusak 0,5%, berapa kerugian tahunan? (kunci: Rp 60 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Aturan K3 penyimpanan bahan kimia dirujuk ke rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas fisik aset persediaan. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aspek Keuangan dan Biaya Modal Persediaan</h2></summary>
<p><em>Catatan:</em> Memahami sudut pandang direktur keuangan ketika menilai besarnya stok di neraca pabrik.</p>
  <details>
  <summary><h3>A. Merinci Komponen Persentase Biaya Simpan (i%)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun angka i% yang jujur agar EOQ tidak terlalu besar atau terlalu kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan biaya modal, sewa/depresiasi, asuransi, pajak, dan risiko usang/susut.</p>
  <h4>Poin bahasan</h4><p>Banyak pabrik keliru mengira biaya simpan hanya bunga bank 8%, padahal totalnya sering mencapai 20-28%.</p>
  <h4>Definisi &amp; notasi</h4><p>i% = biaya_modal + ruang + asuransi + risiko_usang/rusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Minta data biaya modal (WACC) dari tim keuangan. (2) Tambahkan biaya sewa gudang dibagi nilai stok. (3) Tambahkan persen historis barang rusak/usang tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika WACC = 12%, ruang &amp; energi = 5%, asuransi = 2%, dan usang/rusak = 5%, maka total biaya simpan i = 24%/tahun (jauh lebih tinggi dari 12%). Latihan: hitung biaya simpan tahunan untuk stok rata-rata Rp 5 M pada i = 24% (kunci: Rp 1,2 M/tahun).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan WACC penuh berada di Manajemen Keuangan.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketepatan rumus EOQ perusahaan. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Dampak Penurunan Stok terhadap Arus Kas (Free Cash Flow)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa pemangkasan stok satu kali langsung menjadi uang tunai bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbaikan likuiditas ketika DOS diturunkan 15 hari.</p>
  <h4>Poin bahasan</h4><p>Menurunkan stok lebih cepat menghasilkan uang tunai dibanding mencari tambahan omzet penjualan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kas bebas = (DOS_lama - DOS_baru) x COGS_harian.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung COGS per hari (COGS tahunan / 365). (2) Kurangkan DOS baru dari DOS lama. (3) Kalikan keduanya untuk mengetahui tambahan kas bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada COGS Rp 36,5 M/th (Rp 100 jt/hari), memangkas DOS dari 60 hari ke 45 hari (-15 hari) melepaskan kas tunai Rp 1,5 M seketika! Latihan: bila DOS dipangkas lagi 10 hari ke 35 hari, berapa tambahan kas yang bebas? (kunci: Rp 1,0 M).</p>
  <h4>Batas Cakupan</h4><p>Laporan arus kas akuntansi dibahas di Keuangan.</p>
  <h4>Keterkaitan</h4><p>Argumen utama saat mengajukan proyek optimasi gudang. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Return on Assets (ROA) dan Pengaruh Persediaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara persediaan gemuk memperburuk efisiensi total aset perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan ROA ketika nilai stok turun pada laba operasi tetap.</p>
  <h4>Poin bahasan</h4><p>Persediaan tergolong aset lancar sehingga menimbunnya membesarkan penyebut rasio ROA.</p>
  <h4>Definisi &amp; notasi</h4><p>ROA = (Laba_bersih / Total_aset) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat laba bersih dan total aset awal (termasuk stok). (2) Kurangkan nilai pengurangan stok dari total aset. (3) Bandingkan persentase ROA sebelum dan sesudah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan laba Rp 2 M dan total aset Rp 20 M (ROA 10%), memangkas stok sebesar Rp 4 M (aset jadi Rp 16 M) mendongkrak ROA ke 12,5% (+2,5 poin persen!). Latihan: bila laba Rp 3 M dan aset turun dari Rp 30 M menjadi Rp 25 M, hitung kenaikan ROA (kunci: dari 10% menjadi 12%).</p>
  <h4>Batas Cakupan</h4><p>Rasio keuangan korporat lanjutan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Bahasa eksekutif bagi manajer teknik industri. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Biaya Kesempatan Ruang Gudang</h3></summary>
  <p><strong>Catatan:</strong> Menilai alternatif memakai ruang stok untuk mesin produksi baru beromzet tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penghematan menyewa gudang tambahan vs merapikan stok lama.</p>
  <h4>Poin bahasan</h4><p>Banyak pabrik merasa butuh gudang baru padahal 30% ruang lamanya terisi stok berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat modal = biaya_bangun_gudang_yang_ditunda.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung luas lantai yang saat ini dimakan dead stock dan lot terlalu besar. (2) Cek apakah cukup menampung pertumbuhan 2 tahun ke depan. (3) Tunda belanja sewa gedung baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Merapikan 250 m^2 area dead stock dan lot berlebih menunda sewa gudang luar sebesar Rp 25 jt/bulan (Rp 300 jt/tahun). Latihan: jika biaya bangun ekstensi gudang Rp 1,5 M dapat ditunda 3 tahun, berapa biaya bunga yang dihemat pada 10%/tahun? (kunci: Rp 450 jt).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15.</p>
  <h4>Keterkaitan</h4><p>Nilai tambah tersembunyi pengendalian persediaan. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Laporan Bulanan Nilai Persediaan Satu Halaman</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan saldo 4 pos stok, Turnover, DOS, IRA, Fill Rate, dan Dead Stock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan gambaran tajam tanpa membebani direksi dengan ribuan baris Excel.</p>
  <h4>Poin bahasan</h4><p>Laporan 1 halaman yang konsisten mempercepat keputusan pembelian dan penjualan.</p>
  <h4>Definisi &amp; notasi</h4><p>Target: selesai terbit maksimal H+3 awal bulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil data penutupan saldo akhir bulan dari ERP. (2) Hitung ke-5 metrik utama dan bandingkan dengan target. (3) Tulis 3 tindakan perbaikan prioritas bulan depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan ringkas yang menyorot lonjakan DOS dari 45 ke 58 hari pada H+2 memicu penghentian PO Kelas A berlebih tepat waktu sebelum kas tergerus Rp 400 jt. Latihan: bila 4 dari 5 KPI berada di zona hijau, berapa persen kesehatan inventaris bulan tersebut? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas software BI eksekutif.</p>
  <h4>Keterkaitan</h4><p>Disiplin pelaporan bulanan tim PPIC. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Konsinyasi, Drop-Shipping, dan Barang Retur</h2></summary>
<p><em>Catatan:</em> Mengelola model persediaan khusus di mana kepemilikan barang atau arah alirannya berbeda.</p>
  <details>
  <summary><h3>A. Stok Konsinyasi di Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan barang milik pemasok yang dititipkan di rak pabrik dan baru dibayar saat dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan modal kerja tanpa kehilangan keamanan stok di lokasi.</p>
  <h4>Poin bahasan</h4><p>Konsinyasi sangat populer untuk suku cadang mahal, pelumas, dan bahan kimia kemasan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kas bebas = nilai_rata_rata_stok_yang_ditanggung_pemasok.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi SKU bervolume besar dan pemasok tepercaya. (2) Sepakati batas min-max dan pencatatan pemakaian mingguan. (3) Terbitkan tagihan bulanan hanya atas barang yang terpakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan stok pelumas dan bahan kimia Rp 300 jt ke skema konsinyasi membebaskan kas Rp 300 jt (hemat bunga modal Rp 36 jt/th pada 12%). Latihan: bila 20% nilai gudang Rp 2 M diubah ke konsinyasi, berapa nilai modal kerja bebas? (kunci: Rp 400 jt).</p>
  <h4>Batas Cakupan</h4><p>Aspek kontrak hukum konsinyasi berada di tim legal.</p>
  <h4>Keterkaitan</h4><p>Cara elegan menekan modal kerja tanpa meningkatkan risiko stockout. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Drop-Shipping untuk Pesanan Khusus Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Mengirim barang langsung dari pemasok ke pelanggan tanpa mampir di gudang pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan biaya bongkar-muat dan simpan ganda.</p>
  <h4>Poin bahasan</h4><p>Cocok untuk produk besar, jarang dipesan, atau aksesori tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat = biaya_bongkar_muat + biaya_simpan + biaya_kirim_ekstra.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek apakah pemasok mampu mengirim langsung dengan label rapi. (2) Teruskan alamat pelanggan langsung ke PO. (3) Lacak bukti terima pengiriman.</p>
  <h4>Contoh &amp; latihan</h4><p>Drop-shipping 50 pesanan panel besar/tahun menghemat Rp 400 rb biaya bongkar-muat ganda per unit (Rp 20 jt/tahun) dan memangkas lead time 3 hari. Latihan: bila biaya kirim langsung Rp 600 rb dibanding 2 tahap Rp 950 rb, berapa penghematan untuk 40 pengiriman? (kunci: Rp 14 jt).</p>
  <h4>Batas Cakupan</h4><p>Koordinasi layanan pelanggan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjaga gudang tetap ramping dari barang numpang lewat. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Stok Barang Retur (Reverse Logistics)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan zona karantina retur agar tidak tercampur dengan stok siap jual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur waktu pemrosesan disposisi barang retur (restock, repair, atau scrap).</p>
  <h4>Poin bahasan</h4><p>Barang retur yang dibiarkan menumpuk berbulan-bulan menggerus nilai jual kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pemulihan = (nilai_layak_jual_kembali / total_nilai_retur) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sediakan rak karantina bertanda khusus. (2) Periksa kondisi fisik dalam &lt;= 7 hari kerja. (3) Segera kembalikan yang baik ke stok ERP atau lakukan scrap bagi yang rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari retur bulanan senilai Rp 100 jt, inspeksi cepat memulihkan Rp 65 jt layak restock (65%), Rp 20 jt diperbaiki (20%), dan Rp 15 jt scrap (15%). Latihan: bila percepatan inspeksi menaikkan pemulihan dari 65% ke 75%, berapa tambahan nilai rupiah diselamatkan per bulan? (kunci: Rp 10 jt/bulan).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan garansi konsumen dibahas pada layanan purnajual.</p>
  <h4>Keterkaitan</h4><p>Menutup celah kebocoran nilai pada alur balik barang. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Cadangan Transisi Saat Perubahan Desain (Phase-In / Phase-Out)</h3></summary>
  <p><strong>Catatan:</strong> Menghabiskan stok revisi lama sebelum komponen revisi baru masuk produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerugian pembuangan komponen usang bila transisi tidak direncanakan.</p>
  <h4>Poin bahasan</h4><p>Mengganti desain mendadak saat masih ada 1.000 stok versi lama menciptakan dead stock instan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanggal cut-off = tanggal_hari_ini + (stok_lama / pemakaian_harian).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hentikan PO versi lama sebelum ECN diaktifkan. (2) Hitung sisa hari habis pakai stok lama. (3) Jadwalkan masuknya versi baru tepat saat stok lama mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan stok lama 600 unit dan pemakaian 20 unit/hari, tanggal cut-off aman adalah 30 hari dari sekarang; mencegah pembuangan 600 unit (@Rp 50 rb = Rp 30 jt). Latihan: jika stok lama 450 unit dan pemakaian 15 unit/hari, berapa hari masa habis pakai sebelum cut-off? (kunci: 30 hari).</p>
  <h4>Batas Cakupan</h4><p>Administrasi dokumen ECN dibahas di Manajemen Operasi.</p>
  <h4>Keterkaitan</h4><p>Melindungi perusahaan dari pemborosan akibat perubahan rekayasa. Sumber: Groover (2022), Bab 24.</p>
  </details>
  <details>
  <summary><h3>E. Stok Subkontrak di Luar Pabrik (Subcontract Inventory)</h3></summary>
  <p><strong>Catatan:</strong> Melacak bahan baku milik sendiri yang dikirim ke vendor pelapisan atau permesinan luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah hilangnya aset perusahaan di bengkel subkontraktor.</p>
  <h4>Poin bahasan</h4><p>Stok di pihak ketiga tetap harus tercatat sebagai aset aktif dan direkonsiliasi tiap bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih rekonsiliasi = |saldo_ERP_vendor - laporan_fisik_vendor|.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat perpindahan ke lokasi virtual 'Vendor X' di ERP saat dikirim. (2) Potong otomatis saat barang jadi diterima kembali. (3) Lakukan cek fisik acak tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekonsiliasi rutin mengungkap selisih 40 kg bahan baku hilang (@Rp 150 rb/kg = Rp 6 jt) di vendor bubut luar sehingga segera diklarifikasi. Latihan: bila 98 dari 100 ton bahan terkirim cocok kembali sebagai produk jadi + scrap wajar, berapa persen akurasi pengawasan subkontrak? (kunci: 98%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelusuran stok hingga ke luar pagar pabrik. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Implementasi Bertahap di Pabrik Menengah</h2></summary>
<p><em>Catatan:</em> Peta jalan 90 hari mengubah gudang yang reaktif menjadi sistem persediaan terukur.</p>
  <details>
  <summary><h3>A. Hari 1-30: Bersih-Bersih Data dan Klasifikasi ABC</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan akurasi saldo awal dan mengidentifikasi 20% SKU terpenting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membekukan pembelian barang dead stock dan memulai blind cycle count.</p>
  <h4>Poin bahasan</h4><p>Bulan pertama berfokus pada visibilitas dan penghentian kebocoran.</p>
  <h4>Definisi &amp; notasi</h4><p>Target Hari-30: IRA Kelas A &gt;= 95% dan 100% SKU terlabel A/B/C.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tarik daftar seluruh SKU beserta D dan C. (2) Selesaikan analisis ABC. (3) Mulai hitung fisik mingguan khusus Kelas A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pabrik 500 SKU, fokus ke 80 SKU Kelas A (78% nilai) di bulan pertama langsung meningkatkan keakuratan saldo dari 76% menjadi 95%. Latihan: jika 100 SKU Kelas A diperiksa 25 per minggu, berapa minggu satu putaran penuh selesai? (kunci: 4 minggu).</p>
  <h4>Batas Cakupan</h4><p>Tanpa mengganti ERP di bulan pertama.</p>
  <h4>Keterkaitan</h4><p>Kemenangan cepat paling aman di awal transformasi. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Hari 31-60: Penerapan EOQ, ROP, dan Safety Stock</h3></summary>
  <p><strong>Catatan:</strong> Menghitung parameter ilmiah baru untuk seluruh SKU Kelas A dan B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti angka pemesanan 'kira-kira' dengan hasil rumus terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Bulan kedua menurunkan kejadian pembelian panik dan stok berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Target Hari-60: 100% Kelas A punya Q*, ROP, dan SS tercatat di sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan data S, i%, L, dan sigma_d. (2) Masukkan ke kalkulator template. (3) Terapkan angka baru dan pantau PO yang terbit.</p>
  <h4>Contoh &amp; latihan</h4><p>Menerapkan parameter ilmiah pada 80 SKU Kelas A memangkas pesanan darurat (expediting) dari 15 kali/bulan menjadi 4 kali/bulan (-73,3%). Latihan: bila 1 pengiriman darurat memakan premi Rp 1,5 jt, berapa penghematan per bulan? (kunci: Rp 16,5 jt/bulan).</p>
  <h4>Batas Cakupan</h4><p>Menjaga disiplin review setiap 6 bulan.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan perubahan sistemik berbasis angka. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Hari 61-90: Konsolidasi Vendor dan Pelaporan Bulanan</h3></summary>
  <p><strong>Catatan:</strong> Mengaktifkan kontrak blanket PO, VMI Kelas C, dan dashboard satu halaman direksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur hasil kuartal pertama terhadap baseline Hari-0.</p>
  <h4>Poin bahasan</h4><p>Bulan ketiga mengunci keberhasilan ke dalam kebiasaan kerja bulanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Target Hari-90: DOS turun &gt;= 15% dan Fill Rate &gt;= 96%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Negosiasikan pengiriman bertahap untuk 10 pemasok terbesar. (2) Uji coba VMI pada 1 kelompok baut/mur. (3) Presentasikan hasil kas bebas ke manajemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 90 hari, satu pabrik komponen menengah menurunkan DOS dari 62 hari menjadi 49 hari (-21%, membebaskan kas Rp 650 jt) dengan Fill Rate naik dari 91% ke 97%. Latihan: jika target penurunan DOS 15% dari awal 60 hari, berapa hari target maksimumnya? (kunci: 51 hari).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17.</p>
  <h4>Keterkaitan</h4><p>Rencana eksekusi konkret bagi pembaca industri. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>D. Risiko Umum Saat Transisi dan Mitigasinya</h3></summary>
  <p><strong>Catatan:</strong> Mengantisipasi perlawanan tim pembelian lama dan ketidaksesuaian sistem ERP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji paralel 2 minggu sebelum sepenuhnya bergantung pada parameter otomatis.</p>
  <h4>Poin bahasan</h4><p>Pendampingan singkat mencegah kepanikan saat angka ROP baru terlihat lebih kecil dari kebiasaan lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan tim = (staf paham rumus &amp; SOP / total staf) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gelar workshop 2 jam menjelaskan alasan logis di balik angka EOQ/SS baru. (2) Beri akses tinjauan manual sebelum PO terkirim di bulan pertama. (3) Dokumentasikan penyesuaian khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji paralel 2 minggu menangkap 3 kesalahan satuan (box vs pcs) sebelum PO Rp 150 jt sempat terkirim ke pemasok. Latihan: bila 6 dari 8 staf PPIC dan gudang lulus uji simulasi SOP, berapa persen kesiapan tim? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen perubahan HR korporat penuh.</p>
  <h4>Keterkaitan</h4><p>Menjamin kelancaran implementasi di lapangan. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Mengukur ROI Total Proyek Optimasi Persediaan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum manfaat bunga modal, hemat ruang, hemat expediting, dan penurunan dead stock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti finansial kuat atas kerja keras tim PPIC dan gudang.</p>
  <h4>Poin bahasan</h4><p>Optimasi persediaan adalah salah satu proyek teknik industri dengan ROI tercepat.</p>
  <h4>Definisi &amp; notasi</h4><p>ROI = (Total_manfaat_tahunan - Biaya_proyek) / Biaya_proyek x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan penghematan bunga modal, premi kirim darurat, dan biaya simpan. (2) Kurangkan biaya pelatihan, label barcode, dan konsultan. (3) Bagi dengan biaya proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek internal berbiaya Rp 80 jt yang menghasilkan penghematan tahunan Rp 320 jt memberi ROI = 300% dengan masa balik modal tepat 3,0 bulan. Latihan: hitung payback dalam bulan jika biaya proyek Rp 100 jt dan manfaat tahunan Rp 400 jt (kunci: 3,0 bulan).</p>
  <h4>Batas Cakupan</h4><p>Validasi angka keuangan akhir bersama bagian akuntansi.</p>
  <h4>Keterkaitan</h4><p>Menutup blok implementasi praktis. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Template Praktis, Audit, dan Sintesis</h2></summary>
<p><em>Catatan:</em> Menyediakan instrumen kerja siap pakai serta menyintesis keterkaitan seluruh cabang Sistem Produksi.</p>
  <details>
  <summary><h3>A. Template 1: Kalkulator EOQ, ROP, dan Safety Stock</h3></summary>
  <p><strong>Catatan:</strong> Satu lembar kerja terpadu dengan input D, S, i, C, L, sigma_d, sigma_L, dan Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat alat hitung otomatis yang bebas salah satuan.</p>
  <h4>Poin bahasan</h4><p>Satu lembar spreadsheet yang bersih mampu mengelola ratusan SKU sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek validitas: Biaya_pesan(Q*) = Biaya_simpan(Q*).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci rumus pada sel output agar tidak terhapus. (2) Tambahkan validasi tanda warna jika stok fisik &lt;= ROP. (3) Tinjau ulang tiap semester.</p>
  <h4>Contoh &amp; latihan</h4><p>Menerapkan kalkulator otomatis untuk 50 SKU Kelas A memangkas waktu hitung ulang dari 2 hari menjadi 15 menit (-98%). Latihan: bila 48 dari 50 SKU lulus cek validasi biaya seimbang, berapa persen akurasi lembar kerja? (kunci: 96%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fungsi MRP penuh pada ERP besar.</p>
  <h4>Keterkaitan</h4><p>Siap langsung dipakai di departemen PPIC. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>B. Template 2: Lembar Klasifikasi ABC dan Cycle Count</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan daftar SKU otomatis dan menyusun jadwal hitung fisik mingguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan SKU bernilai tinggi dihitung paling sering tanpa menguras tenaga.</p>
  <h4>Poin bahasan</h4><p>Pekerjaan 15 menit tiap Jumat pagi menjaga akurasi IRA tetap di atas 95%.</p>
  <h4>Definisi &amp; notasi</h4><p>Jadwal mingguan = jumlah_hitungan_tahunan / 50 minggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urutkan SKU berdasarkan D x C. (2) Beri label A, B, C. (3) Bagi total hitungan tahunan rata ke 50 minggu kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 400 hitungan tahunan, tim gudang cukup menghitung 8 SKU per minggu (~30 menit kerja). Latihan: bila terdapat 600 hitungan/tahun dibagi 50 minggu, berapa SKU dihitung per minggu? (kunci: 12 SKU/minggu).</p>
  <h4>Batas Cakupan</h4><p>Menutup celah selisih fisik vs komputer.</p>
  <h4>Keterkaitan</h4><p>Pasangan praktis Bab 2. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>C. Sintesis Alur Buku 63, 64, dan 65</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan irama perakitan (63), efisiensi sel (64), dan pengendalian stok (65).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana perbaikan satu area memperkuat dua area lainnya.</p>
  <h4>Poin bahasan</h4><p>Ketiga buku ini membentuk fondasi Sistem Produksi ramping yang terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor integrasi = (sistem berjalan / 3) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Stabilkan laju perakitan (Buku 63). (2) Pangkas lead time dan WIP komponen lewat U-cell (Buku 64). (3) Turunkan safety stock dan optimalkan EOQ gudang (Buku 65).</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik yang mengintegrasikan ketiganya mencatat penurunan total modal kerja 35%, percepatan lead time 50%, dan kenaikan OTD ke 97%. Latihan: bila nilai kesiapan masing-masing buku adalah 90%, 80%, dan 85%, hitung rata-rata kesiapan sistem produksi (kunci: 85%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas armada transportasi eksternal (Buku 69).</p>
  <h4>Keterkaitan</h4><p>Rangkuman besar cabang Sistem Produksi. Sumber: Groover (2022); Hopp &amp; Spearman (2008).</p>
  </details>
  <details>
  <summary><h3>D. Latihan Akhir Terpadu Buku 65</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan menghitung ABC, EOQ, TC, ROP, SS, Turnover, dan DOS dalam satu kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi pemahaman menyeluruh pembaca sebelum beralih topik.</p>
  <h4>Poin bahasan</h4><p>Seluruh metrik saling terhubung dalam satu siklus pengadaan tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>EOQ = akar(2DS/H); ROP = dL + SS; DOS = 365/Turnover.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) D = 9.000/th (300 hari), S = Rp 200 rb, H = Rp 4.000/unit/th -> hitung EOQ dan N. (2) L = 4 hari, sigma_d = 5, Z = 1,65 -> hitung ROP. (3) Jika COGS = Rp 10 M dan stok rata-rata Rp 2 M -> hitung Turnover dan DOS.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: EOQ = akar(900.000) = 949 unit (N = 9,5 kali/th); d = 30/hari, SS = 1,65(5)(2) = 17 unit, ROP = 137 unit; Turnover = 5x/th, DOS = 73 hari. Latihan: jika biaya simpan naik menjadi Rp 9.000/unit/th, hitung EOQ baru (kunci: akar(400.000) = 632 unit).</p>
  <h4>Batas Cakupan</h4><p>Kasus rantai pasok multi-eselon berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Evaluasi penguasaan penuh Buku 65. Sumber: Heizer, Render, &amp; Munson (2020).</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Pembaca Buku 65</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi 5 kompetensi inti manajemen persediaan telah dikuasai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring kesiapan dalam Analisis ABC, EOQ/EPQ, evaluasi diskon, ROP/safety stock, serta Turnover/DOS.</p>
  <h4>Poin bahasan</h4><p>Pembaca yang lulus 5/5 siap langsung mengelola persediaan gudang pabrik secara profesional.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan = (kompetensi terpenuhi / 5) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji diri mengelompokkan 10 SKU ke kelas A/B/C. (2) Uji diri menghitung EOQ dan mengecek TC pesan = TC simpan. (3) Uji diri menghitung SS untuk service level 95% dan 99%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca dengan skor 5/5 (100%) siap memimpin optimasi stok gudang; bila 3/5 (60%), ulangi Bab 2, Bab 3, dan Bab 5. Latihan: bila 4 dari 5 kompetensi telah tuntas, berapa persen kesiapan saat ini? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Blueprint Buku 65.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi buku persediaan dan EOQ. Sumber: Hopp &amp; Spearman (2008), Bab 2.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Heizer, J., Render, B., &amp; Munson, C. (2020).</strong> <em>Operations Management: Sustainability and Supply Chain Management</em> (13th ed., Global Edition). Harlow: Pearson. ISBN <code>978-1-292-29503-9</code>. <a href="https://www.pearson.com/nl/en_NL/higher-education/subject-catalogue/decision-science/Heizer-Operations-management-sypply-chain-management-13e.html">https://www.pearson.com/nl/en_NL/higher-education/subject-catalogue/decision-science/Heizer-Operations-management-sypply-chain-management-13e.html</a></li>
  <li><strong>Hopp, W. J., &amp; Spearman, M. L. (2008).</strong> <em>Factory Physics</em> (3rd ed.). Long Grove, IL: Waveland Press. ISBN <code>978-1-57766-739-1</code>. <a href="https://globalacademicsupply.co.uk/book/9781577667391">https://globalacademicsupply.co.uk/book/9781577667391</a></li>
  <li><strong>Groover, M. P. (2022).</strong> <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (5th ed.). Hoboken, NJ: Pearson. ISBN <code>978-0-13-751857-9</code>. <a href="https://www.pearson.com/en-us/pearsonplus/p/9780137518579">https://www.pearson.com/en-us/pearsonplus/p/9780137518579</a></li>
</ol>