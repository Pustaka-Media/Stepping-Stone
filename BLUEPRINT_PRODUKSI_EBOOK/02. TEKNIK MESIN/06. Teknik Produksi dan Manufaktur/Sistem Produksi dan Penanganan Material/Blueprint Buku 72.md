<h1>Studi Kasus Pabrik: Dari Coil Baja ke Pengiriman</h1>

<h2>Daftar Bab Buku 72</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memfokuskan bahasan pada integrasi sistem produksi dan penanganan material ujung ke ujung di pabrik pengolahan lembaran baja: penerimaan dan penyimpanan coil, slitting/blanking, tata letak fasilitas, armada penanganan material, keseimbangan lini stamping-las-cat, MRP/MPS/Kanban, hukum Little dan variabilitas, Value Stream Mapping, gerbang mutu, integrasi MES/OEE, pemeliharaan, pergudangan, pengiriman OTIF, biaya manufaktur, K3/lingkungan, hingga simulasi gangguan. Fisika penarikan lembaran dibahas di Buku 37 dan pemesinan/CNC dibahas mulai Buku 73.</p>

<p><strong>Rujukan Utama:</strong> Groover, M. P. (2016) <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed., Pearson); Hopp, W. J. &amp; Spearman, M. L. (2011) <em>Factory Physics</em> (3rd ed., Waveland Press); Kalpakjian, S. &amp; Schmid, S. R. (2023) <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units, Pearson).</p>

<details>
<summary><h2>Bab 1: Profil Pabrik dan Alur Nilai Ujung ke Ujung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Profil Pabrik dan Alur Nilai Ujung ke Ujung melalui rangkaian materi: Peta proses makro dari penerimaan coil hingga pengiriman, Spesifikasi produk akhir dan struktur Bill of Materials (BOM), Kapasitas terpasang, jam kerja efektif, dan target harian, Klasifikasi tipe produksi: job shop, batch, dan aliran kontinu, Indikator kinerja utama (KPI) pabrik terintegrasi.</p>

  <details>
  <summary><h3>A. Peta proses makro dari penerimaan coil hingga pengiriman</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan rangkaian stasiun utama mulai bongkar coil hingga muat truk barang jadi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan rangkaian stasiun utama mulai bongkar coil hingga muat truk barang jadi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peta proses makro dari penerimaan coil hingga pengiriman.</li><li>Alur verifikasi teknis: Identifikasi seluruh stasiun bernilai tambah dan titik tunggu antar-stasiun; kemudian Hitung total waktu alir (lead time) dari dermaga terima hingga dermaga kirim.</li><li>Langkah penentuan akhir: Hitung total waktu alir (lead time) dari dermaga terima hingga dermaga kirim.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur manufaktur lembaran baja mengikuti tahapan berurutan: penerimaan coil, penyimpanan bahan baku, slitting/blanking, stamping, pengelasan sub-rakitan, pengecatan, inspeksi akhir, pengemasan, dan pengiriman ke pelanggan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi seluruh stasiun bernilai tambah dan titik tunggu antar-stasiun; 2. Catat satuan produk (ton, coil, strip, atau pcs) pada tiap titik transisi; 3. Hitung total waktu alir (lead time) dari dermaga terima hingga dermaga kirim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik menerima coil $10\text{ ton}$ dan menghasilkan panel seberat $2{,}5\text{ kg}$ dengan rendemen bahan $80\%$. Berapa banyak panel bersih yang diperoleh dari $1$ coil? <em>Kunci singkat:</em> Massa bersih $8.000\text{ kg}$; jumlah panel $= 8.000 / 2{,}5 = 3.200\text{ pcs}$. <em>Latihan:</em> Hitung jumlah panel jika rendemen naik menjadi $85\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini membatasi pada pemetaan makro alur pabrik tanpa menguraikan fisika plastisitas penarikan lembaran (Buku 37).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan teknis langsung menuju <em>Spesifikasi produk akhir dan struktur Bill of Materials (BOM)</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur efisiensi hanya di satu mesin press cepat sambil membiarkan tumpukan barang setengah jadi menumpuk berminggu-minggu di gudang.</p>

  </details>

  <details>
  <summary><h3>B. Spesifikasi produk akhir dan struktur Bill of Materials (BOM)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca keterkaitan material induk dengan jumlah komponen per rakitan akhir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca keterkaitan material induk dengan jumlah komponen per rakitan akhir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Spesifikasi produk akhir dan struktur Bill of Materials (BOM).</li><li>Alur verifikasi teknis: Pecah unit akhir menjadi modul sub-rakitan utama; kemudian Jumlahkan total kebutuhan baja per unit produk jadi.</li><li>Langkah penentuan akhir: Jumlahkan total kebutuhan baja per unit produk jadi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BOM berjenjang menghubungkan produk jadi (Level 0) ke sub-rakitan (Level 1) dan bahan baku coil/pengencang (Level 2), menjadi dasar perencanaan kebutuhan material dan pengendalian biaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah unit akhir menjadi modul sub-rakitan utama; 2. Cantumkan kuantitas bersih dan faktor skrap per komponen; 3. Jumlahkan total kebutuhan baja per unit produk jadi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu rangka kabinet memakai $2$ panel samping ($3{,}0\text{ kg/pcs}$), $1$ panel atas ($4{,}0\text{ kg}$), dan faktor skrap stamping $15\%$. Berapa kebutuhan coil bruto per unit? <em>Kunci singkat:</em> Neto $10{,}0\text{ kg}$; bruto $= 10{,}0 / 0{,}85 \approx 11{,}76\text{ kg/unit}$. <em>Latihan:</em> Hitung kebutuhan coil untuk pesanan $500$ unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas BOM manufaktur dasar tanpa menguraikan skema database ERP korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta proses makro dari penerimaan coil hingga pengiriman</em> dengan penerapan di <em>Kapasitas terpasang, jam kerja efektif, dan target harian</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kebutuhan neto tanpa faktor skrap sehingga coil habis di tengah proses produksi massal.</p>

  </details>

  <details>
  <summary><h3>C. Kapasitas terpasang, jam kerja efektif, dan target harian</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kapasitas produksi bersih setelah dikurangi waktu henti terencana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas produksi bersih setelah dikurangi waktu henti terencana.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kapasitas terpasang, jam kerja efektif, dan target harian.</li><li>Alur verifikasi teknis: Kurangi durasi shift dengan waktu istirahat dan pengarahan harian; kemudian Bandingkan waktu takt dengan waktu siklus tiap stasiun kerja.</li><li>Titik kendali utama: membagi $A_t$ dengan target permintaan menghasilkan waktu takt (takt time).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tersedia bersih ($A_t$) per shift adalah total jam shift dikurangi istirahat, pemanasan, dan rapat awal; membagi $A_t$ dengan target permintaan menghasilkan waktu takt (takt time).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kurangi durasi shift dengan waktu istirahat dan pengarahan harian; 2. Bagi waktu bersih dengan permintaan pelanggan per shift; 3. Bandingkan waktu takt dengan waktu siklus tiap stasiun kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Shift $8\text{ jam}$ ($480\text{ menit}$) memiliki waktu non-produksi terencana $60\text{ menit}$ untuk permintaan $210\text{ unit/shift}$. Hitung takt time. <em>Kunci singkat:</em> $A_t = 420\text{ menit}$; takt $= 420 / 210 = 2{,}0\text{ menit/unit}$ ($120\text{ s/unit}$). <em>Latihan:</em> Berapa takt time bila permintaan naik ke $280\text{ unit/shift}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung target laju aliran makro tanpa membahas analisis antrean acak lanjut (Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Spesifikasi produk akhir dan struktur Bill of Materials (BOM)</em> agar siap dipakai pada analisis <em>Klasifikasi tipe produksi: job shop, batch, dan aliran kontinu</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan jam bayar shift $8\text{ jam}$ dengan jam efektif mesin sehingga target harian selalu gagal tercapai.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi tipe produksi: job shop, batch, dan aliran kontinu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan posisi sistem pabrik studi kasus berdasarkan variasi dan volume.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan posisi sistem pabrik studi kasus berdasarkan variasi dan volume.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Klasifikasi tipe produksi: job shop, batch, dan aliran kontinu.</li><li>Alur verifikasi teknis: Plot jumlah varian produk terhadap volume tahunan per varian; kemudian Pilih metode kendali produksi yang selaras.</li><li>Langkah penentuan akhir: Pilih metode kendali produksi yang selaras.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lini stamping dan perakitan otomotif skala menengah umumnya beroperasi sebagai sistem batch berulang (repetitive batch) atau sel terhubung yang menyeimbangkan fleksibilitas ganti cetakan dengan efisiensi aliran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot jumlah varian produk terhadap volume tahunan per varian; 2. Identifikasi apakah mesin disusun menurut fungsi (layout proses) atau urutan kerja (layout produk); 3. Pilih metode kendali produksi yang selaras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik memproduksi $4$ varian panel dengan volume total $120.000\text{ unit/tahun}$ ($250\text{ hari kerja}$). Berapa rata-rata produksi harian? <em>Kunci singkat:</em> $120.000 / 250 = 480\text{ unit/hari}$. <em>Latihan:</em> Jika setiap varian mendapat porsi sama, berapa rata-rata unit per varian per hari?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan klasifikasi produksi pabrik tanpa membahas sistem otomasi sel fleksibel FMS multi-robot.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Kapasitas terpasang, jam kerja efektif, dan target harian</em> utuh, parameter di sini diteruskan ke <em>Indikator kinerja utama (KPI) pabrik terintegrasi</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan tata letak job shop terpisah pada produk bervolume sangat tinggi sehingga jarak angkut material membengkak.</p>

  </details>

  <details>
  <summary><h3>E. Indikator kinerja utama (KPI) pabrik terintegrasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun metrik kinerja seimbang untuk mutu, kecepatan, biaya, dan keselamatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun metrik kinerja seimbang untuk mutu, kecepatan, biaya, dan keselamatan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Indikator kinerja utama (KPI) pabrik terintegrasi.</li><li>Alur verifikasi teknis: Definisikan rumus dan sumber data otomatis untuk setiap KPI; kemudian Hubungkan KPI operasional ke target kepuasan pelanggan.</li><li>Langkah penentuan akhir: Hubungkan KPI operasional ke target kepuasan pelanggan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>KPI inti studi kasus meliputi OEE (efektivitas peralatan keseluruhan), WIP (persediaan dalam proses), Lead Time, OTD (ketepatan pengiriman), dan tingkat cacat PPM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan rumus dan sumber data otomatis untuk setiap KPI; 2. Tentukan frekuensi pelaporan (per jam, shift, atau minggu); 3. Hubungkan KPI operasional ke target kepuasan pelanggan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $10.000$ panel terkirim dalam sebulan, ditemukan $25$ unit cacat oleh pelanggan. Berapa tingkat cacat dalam PPM (parts per million)? <em>Kunci singkat:</em> $(25 / 10.000) \times 1.000.000 = 2.500\text{ PPM}$. <em>Latihan:</em> Berapa batas maksimum unit cacat bila target pelanggan $500\text{ PPM}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum metrik tingkat pabrik tanpa membahas kalkulasi laporan akuntansi keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Klasifikasi tipe produksi: job shop, batch, dan aliran kontinu</em> dan mendasari keputusan pada <em>Penjadwalan kedatangan truk dan operasi dermaga bongkar</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan pabrik hanya dari volume output shift tanpa memantau cacat dan lonjakan WIP.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Penerimaan, Inspeksi, dan Penyimpanan Coil Baja</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Penerimaan, Inspeksi, dan Penyimpanan Coil Baja melalui rangkaian materi: Penjadwalan kedatangan truk dan operasi dermaga bongkar, Inspeksi masuk material dan verifikasi Mill Test Certificate (MTC), Penataan rak coil (coil cradle/saddle) dan keselamatan penyimpanan, Sistem pelacakan FIFO dengan barcode atau RFID, Penentuan titik pemesanan ulang (ROP) dan stok pengaman (safety stock).</p>

  <details>
  <summary><h3>A. Penjadwalan kedatangan truk dan operasi dermaga bongkar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengatur waktu sandar truk coil guna menghindari antrean panjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur waktu sandar truk coil guna menghindari antrean panjang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penjadwalan kedatangan truk dan operasi dermaga bongkar.</li><li>Alur verifikasi teknis: Tetapkan jendela kedatangan per pemasok per hari; kemudian Catat waktu tunggu truk sebagai bahan evaluasi logistik masuk.</li><li>Langkah penentuan akhir: Catat waktu tunggu truk sebagai bahan evaluasi logistik masuk.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dermaga bongkar khusus baja berat memerlukan slot kedatangan teratur, crane jembatan berkapasitas besar, serta verifikasi surat jalan dan berat timbang sebelum coil dipindahkan ke rak penyimpanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan jendela kedatangan per pemasok per hari; 2. Cocokkan kapasitas crane terhadap berat coil maksimum; 3. Catat waktu tunggu truk sebagai bahan evaluasi logistik masuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu truk membawa $3$ coil masing-masing $8\text{ ton}$. Jika bongkar dan pencatatan memakan $12\text{ menit/coil}$ plus $10\text{ menit}$ administratif, berapa total waktu dermaga per truk? <em>Kunci singkat:</em> $3(12) + 10 = 46\text{ menit/truk}$. <em>Latihan:</em> Berapa truk maksimum yang dapat dilayani dalam $6\text{ jam}$ efektif?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada operasi penerimaan di dermaga tanpa membahas sistem perencanaan rute truk jalan raya.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Indikator kinerja utama (KPI) pabrik terintegrasi</em>, uraian ini membuka jalan menuju <em>Inspeksi masuk material dan verifikasi Mill Test Certificate (MTC)</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan semua truk pemasok tiba bersamaan pada pagi hari sehingga crane kelebihan beban dan terjadi antrean.</p>

  </details>

  <details>
  <summary><h3>B. Inspeksi masuk material dan verifikasi Mill Test Certificate (MTC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan sifat mekanik dan kimia coil sesuai pesanan sebelum dilepas ke produksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan sifat mekanik dan kimia coil sesuai pesanan sebelum dilepas ke produksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Inspeksi masuk material dan verifikasi Mill Test Certificate (MTC).</li><li>Alur verifikasi teknis: Cocokkan nomor identitas fisik pada label coil dengan MTC; kemudian Periksa cacat visual karat, penyok tepi, atau kerusakan kemasan.</li><li>Langkah penentuan akhir: Periksa cacat visual karat, penyok tepi, atau kerusakan kemasan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap coil harus disertai MTC yang mencantumkan nomor leburan (heat number), komposisi kimia, kekuatan tarik, kekuatan luluh, perpanjangan, serta ketebalan terukur di tepi dan tengah pita.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan nomor identitas fisik pada label coil dengan MTC; 2. Ukur ketebalan dan lebar aktual dengan mikrometer dan meteran kalibrasi; 3. Periksa cacat visual karat, penyok tepi, atau kerusakan kemasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Coil baja nominal $t = 1{,}20\text{ mm}$ dengan toleransi $\pm 0{,}05\text{ mm}$ terukur $1{,}26\text{ mm}$ di tengah dan $1{,}23\text{ mm}$ di tepi. Apakah coil diterima? <em>Kunci singkat:</em> Ditolak sementara (hold), karena $1{,}26\text{ mm}$ melampaui batas atas $1{,}25\text{ mm}$. <em>Latihan:</em> Berapa persen deviasi maksimum yang terjadi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas inspeksi penerimaan fisik tanpa menguraikan pengujian laboratorium tarik universal (Buku Pengujian Material).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Penjadwalan kedatangan truk dan operasi dermaga bongkar</em> dengan penerapan di <em>Penataan rak coil (coil cradle/saddle) dan keselamatan penyimpanan</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan coil ke lini pemotongan tanpa mengecek kecocokan grade baja sehingga cetakan rusak.</p>

  </details>

  <details>
  <summary><h3>C. Penataan rak coil (coil cradle/saddle) dan keselamatan penyimpanan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merancang penyimpanan coil yang aman, mudah diakses, dan mencegah deformasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang penyimpanan coil yang aman, mudah diakses, dan mencegah deformasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penataan rak coil (coil cradle/saddle) dan keselamatan penyimpanan.</li><li>Alur verifikasi teknis: Hitung beban lantai maksimum ($\text{ton/m}^2$) sebelum menyusun tumpukan; kemudian Gunakan kode warna lantai untuk status lolos, tahan, dan karantina.</li><li>Langkah penentuan akhir: Gunakan kode warna lantai untuk status lolos, tahan, dan karantina.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Coil baja berat disimpan di atas saddle baja/kayu penahan dengan penataan FIFO berdasarkan arah mata gulungan (eye-to-the-wall atau eye-to-the-sky) agar bebas gelinding dan tidak melengkung akibat tumpukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung beban lantai maksimum ($\text{ton/m}^2$) sebelum menyusun tumpukan; 2. Sediakan ruang aman untuk manuver C-hook crane; 3. Gunakan kode warna lantai untuk status lolos, tahan, dan karantina.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gudang menyimpan $20$ coil masing-masing $10\text{ ton}$ di atas luas efektif $50\text{ m}^2$. Berapa beban lantai rata-rata? <em>Kunci singkat:</em> $200\text{ ton} / 50\text{ m}^2 = 4{,}0\text{ ton/m}^2$. <em>Latihan:</em> Jika batas lantai hanya $3{,}0\text{ ton/m}^2$, berapa luas minimum yang dibutuhkan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tata kelola lantai penyimpanan tanpa membahas perancangan struktur beton pondasi gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Inspeksi masuk material dan verifikasi Mill Test Certificate (MTC)</em> agar siap dipakai pada analisis <em>Sistem pelacakan FIFO dengan barcode atau RFID</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk coil sembarangan langsung di lantai beton basah tanpa ganjal sehingga memicu korosi tepi bawah.</p>

  </details>

  <details>
  <summary><h3>D. Sistem pelacakan FIFO dengan barcode atau RFID</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah penuaan regangan baja dengan memutar stok berdasarkan urutan kedatangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah penuaan regangan baja dengan memutar stok berdasarkan urutan kedatangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Sistem pelacakan FIFO dengan barcode atau RFID.</li><li>Alur verifikasi teknis: Cetak label tahan oli berisi nomor lot, tanggal masuk, grade, dan berat; kemudian Tinjau daftar stok berumur $>30\text{ hari}$ setiap minggu.</li><li>Langkah penentuan akhir: Tinjau daftar stok berumur $>30\text{ hari}$ setiap minggu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menempelkan kode batang atau tag RFID sejak penerimaan memungkinkan pemindaian masuk-keluar otomatis dan memastikan coil tertua digunakan lebih dulu guna menghindari strain aging.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cetak label tahan oli berisi nomor lot, tanggal masuk, grade, dan berat; 2. Wajibkan pemindaian saat pindah ke rak maupun menuju lini slitting; 3. Tinjau daftar stok berumur $>30\text{ hari}$ setiap minggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stok rata-rata gudang $180\text{ ton}$ dengan pemakaian harian $30\text{ ton/hari}$. Berapa hari cakupan persediaan (days of supply)? <em>Kunci singkat:</em> $180 / 30 = 6{,}0\text{ hari}$. <em>Latihan:</em> Jika stok diturunkan ke $120\text{ ton}$, berapa hari cakupan barunya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada logika identifikasi material tanpa membahas arsitektur server WMS.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Penataan rak coil (coil cradle/saddle) dan keselamatan penyimpanan</em> utuh, parameter di sini diteruskan ke <em>Penentuan titik pemesanan ulang (ROP) dan stok pengaman (safety stock)</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil coil terdepan yang paling dekat (LIFO) sehingga coil di baris belakang berkarat dan kedaluwarsa.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan titik pemesanan ulang (ROP) dan stok pengaman (safety stock)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kapan pemesanan coil baru wajib diterbitkan agar pabrik tidak kehabisan bahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapan pemesanan coil baru wajib diterbitkan agar pabrik tidak kehabisan bahan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penentuan titik pemesanan ulang (ROP) dan stok pengaman (safety stock).</li><li>Alur verifikasi teknis: Hitung konsumsi rata-rata harian dan waktu tunggu kirim pemasok dalam hari; kemudian Hitung $ROP = d \cdot L + SS$.</li><li>Langkah penentuan akhir: Hitung $ROP = d \cdot L + SS$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik pemesanan ulang ($ROP$) menjumlahkan permintaan selama waktu tunggu pemasok ($L$) ditambah stok pengaman ($SS$) untuk meredam ketidakpastian jadwal kirim dan fluktuasi konsumsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung konsumsi rata-rata harian dan waktu tunggu kirim pemasok dalam hari; 2. Tetapkan stok pengaman berbasis variabilitas kirim; 3. Hitung $ROP = d \cdot L + SS$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konsumsi coil $25\text{ ton/hari}$, waktu tunggu kirim $L = 4\text{ hari}$, dan stok pengaman $SS = 30\text{ ton}$. Berapa titik pemesanan ulang? <em>Kunci singkat:</em> $ROP = (25 \times 4) + 30 = 130\text{ ton}$. <em>Latihan:</em> Hitung $ROP$ baru bila waktu tunggu melambat menjadi $6\text{ hari}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai rumus stok deterministik sederhana tanpa menurunkan integral distribusi normal majemuk.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Sistem pelacakan FIFO dengan barcode atau RFID</em> dan mendasari keputusan pada <em>Perencanaan pemotongan slitting dari coil induk ke strip</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memesan ulang hanya ketika gudang kosong sehingga seluruh lini stamping berhenti menunggu pengiriman truk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Operasi Slitting, Blanking, dan Penanganan Scrap Awal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Operasi Slitting, Blanking, dan Penanganan Scrap Awal melalui rangkaian materi: Perencanaan pemotongan slitting dari coil induk ke strip, Pemotongan blanking dan kalkulasi efisiensi pemakaian pita, Penanganan material sisa (skeleton scrap) dengan konveyor bawah lantai, Penyusunan tumpukan blank (stacking) dan pergantian palet otomatis, Pengukuran waktu siklus dan kapasitas bottleneck awal.</p>

  <details>
  <summary><h3>A. Perencanaan pemotongan slitting dari coil induk ke strip</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengoptimalkan kombinasi lebar strip agar sisa potong tepi (edge trim) seminimal mungkin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoptimalkan kombinasi lebar strip agar sisa potong tepi (edge trim) seminimal mungkin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perencanaan pemotongan slitting dari coil induk ke strip.</li><li>Alur verifikasi teknis: Kelompokkan pesanan strip dengan grade dan ketebalan baja sama; kemudian Hitung persentase limbah tepi.</li><li>Langkah penentuan akhir: Hitung persentase limbah tepi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Coil induk lebar (misal $1.250\text{ mm}$) dibelah memanjang oleh pisau putar menjadi beberapa gulungan kecil (slit) sesuai lebar die lini stamping masing-masing produk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan pesanan strip dengan grade dan ketebalan baja sama; 2. Susun kombinasi lebar agar mendekati lebar coil induk dikurangi trim tepi wajib; 3. Hitung persentase limbah tepi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Coil lebar $1.220\text{ mm}$ dibelah menjadi $3$ strip selebar $395\text{ mm}$ dan $2$ trim tepi. Berapa lebar total trim tepi dan persentasenya? <em>Kunci singkat:</em> $1220 - 3(395) = 35\text{ mm}$ ($17{,}5\text{ mm}$ per sisi); persentase $= 35 / 1220 \approx 2{,}87\%$. <em>Latihan:</em> Hitung limbah bila hanya memotong $2$ strip $395\text{ mm}$ dan $1$ strip $380\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas optimasi lebar slit tanpa membahas mekanika ketajaman baja pisau slitter.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penentuan titik pemesanan ulang (ROP) dan stok pengaman (safety stock)</em>, uraian ini membuka jalan menuju <em>Pemotongan blanking dan kalkulasi efisiensi pemakaian pita</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih lebar strip secara terpisah per pesanan tanpa penggabungan sehingga banyak sisa potongan kecil tak terpakai.</p>

  </details>

  <details>
  <summary><h3>B. Pemotongan blanking dan kalkulasi efisiensi pemakaian pita</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan tata letak blank untuk memaksimalkan jumlah komponen per ton coil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tata letak blank untuk memaksimalkan jumlah komponen per ton coil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemotongan blanking dan kalkulasi efisiensi pemakaian pita.</li><li>Alur verifikasi teknis: Hitung luas satu blank bersih dan luas kisi pita per langkah (pitch kali lebar); kemudian Evaluasi opsi tata letak zig-zag.</li><li>Titik kendali utama: biaya bahan baku umumnya menyumbang lebih dari $50\%$ harga komponen sehingga peningkatan utilisasi $1\text{–}2\%$ sangat berarti.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi blanking mencetak bentuk luar lembaran sebelum ditarik; biaya bahan baku umumnya menyumbang lebih dari $50\%$ harga komponen sehingga peningkatan utilisasi $1\text{–}2\%$ sangat berarti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung luas satu blank bersih dan luas kisi pita per langkah (pitch kali lebar); 2. Bagi luas blank dengan luas kisi untuk memperoleh rasio utilisasi; 3. Evaluasi opsi tata letak zig-zag.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Blank seluas $45.000\text{ mm}^2$ dipotong dari kisi pita $250\text{ mm} \times 250\text{ mm}$. Berapa persen utilisasi bahan dan persen skrap? <em>Kunci singkat:</em> Utilisasi $= 45.000 / 62.500 = 72{,}0\%$; skrap $= 28{,}0\%$. <em>Latihan:</em> Jika lebar kisi ditekan menjadi $240\text{ mm}$, berapa utilisasi barunya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung utilisasi geometris blanking tanpa membahas desain celah potong pisau blanking.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Perencanaan pemotongan slitting dari coil induk ke strip</em> dengan penerapan di <em>Penanganan material sisa (skeleton scrap) dengan konveyor bawah lantai</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan margin jembatan minimal antarblank sehingga pita putus saat diumpankan ke mesin.</p>

  </details>

  <details>
  <summary><h3>C. Penanganan material sisa (skeleton scrap) dengan konveyor bawah lantai</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memisahkan dan memadatkan sisa lembaran secara kontinu tanpa menghentikan mesin press.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan dan memadatkan sisa lembaran secara kontinu tanpa menghentikan mesin press.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penanganan material sisa (skeleton scrap) dengan konveyor bawah lantai.</li><li>Alur verifikasi teknis: Rancang chute jatuh skrap terpisah per jenis logam; kemudian Timbang bal scrap per shift untuk memantau rasio skrap aktual.</li><li>Langkah penentuan akhir: Timbang bal scrap per shift untuk memantau rasio skrap aktual.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konveyor sabuk baja di bawah press mengalirkan potongan skrap ke mesin press pemadat (baler) agar volume angkut menyusut drastis dan lantai kerja tetap aman dari tepi tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang chute jatuh skrap terpisah per jenis logam; 2. Hubungkan konveyor utama ke unit baler otomatis; 3. Timbang bal scrap per shift untuk memantau rasio skrap aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini menghasilkan $600\text{ kg/shift}$ potongan skrap baja gembur bervolume $1{,}5\text{ m}^3$ yang dipadatkan baler hingga densitas naik $5$ kali lipat. Berapa volume bal akhir? <em>Kunci singkat:</em> $1{,}5 / 5 = 0{,}30\text{ m}^3$ per shift. <em>Latihan:</em> Berapa total massa skrap per minggu untuk $10$ shift?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas alur penanganan scrap internal tanpa membahas proses peleburan ulang di pabrik baja.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pemotongan blanking dan kalkulasi efisiensi pemakaian pita</em> agar siap dipakai pada analisis <em>Penyusunan tumpukan blank (stacking) dan pergantian palet otomatis</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk scrap tajam di wadah manual samping press sehingga mengganggu mobilitas operator dan rawan luka.</p>

  </details>

  <details>
  <summary><h3>D. Penyusunan tumpukan blank (stacking) dan pergantian palet otomatis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga keselarasan tumpukan blank sebelum dipindahkan ke lini stamping berikutnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga keselarasan tumpukan blank sebelum dipindahkan ke lini stamping berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyusunan tumpukan blank (stacking) dan pergantian palet otomatis.</li><li>Alur verifikasi teknis: Pasang pembatas tepi sejajar pada meja stacker; kemudian Pasang sensor deteksi lembar ganda di pintu masuk lini.</li><li>Titik kendali utama: tumpukan yang rapi dan bebas geram tajam mencegah terjadinya double-blanking yang dapat merusak cetakan mahal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Destacker dan magnetic fanner memisahkan lembaran satu per satu ke press; tumpukan yang rapi dan bebas geram tajam mencegah terjadinya double-blanking yang dapat merusak cetakan mahal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang pembatas tepi sejajar pada meja stacker; 2. Atur ketinggian maksimum palet agar stabil saat diangkat forklift; 3. Pasang sensor deteksi lembar ganda di pintu masuk lini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu blank beratnya $2{,}0\text{ kg}$ dan batas angkat forklift di lorong sempit adalah $1.200\text{ kg}$ (termasuk palet $25\text{ kg}$). Berapa jumlah maksimum blank per palet? <em>Kunci singkat:</em> $(1200 - 25) / 2 = 587{,}5 \rightarrow 587\text{ pcs}$. <em>Latihan:</em> Hitung jumlah palet untuk pesanan $3.000$ blank.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada logistik palet blank tanpa membahas sistem kendali magnetik sensor induktif.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Penanganan material sisa (skeleton scrap) dengan konveyor bawah lantai</em> utuh, parameter di sini diteruskan ke <em>Pengukuran waktu siklus dan kapasitas bottleneck awal</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Melebihi batas berat tumpukan palet sehingga pegas suspensi forklift tidak stabil saat berbelok.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran waktu siklus dan kapasitas bottleneck awal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan kecepatan slitting/blanking terhadap kebutuhan laju konsumsi lini stamping.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kecepatan slitting/blanking terhadap kebutuhan laju konsumsi lini stamping.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran waktu siklus dan kapasitas bottleneck awal.</li><li>Alur verifikasi teknis: Ukur waktu proses per coil ditambah waktu ganti pisau; kemudian Pastikan laju bersih melebihi total konsumsi harian seluruh lini hilir.</li><li>Langkah penentuan akhir: Pastikan laju bersih melebihi total konsumsi harian seluruh lini hilir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mesin slitting cepat dapat melayani beberapa lini stamping sekaligus, namun waktu ganti setelan pisau (changeover) harus diperhitungkan agar tidak menciptakan keterlambatan umpan blank.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur waktu proses per coil ditambah waktu ganti pisau; 2. Hitung kapasitas bersih harian dalam ton/hari; 3. Pastikan laju bersih melebihi total konsumsi harian seluruh lini hilir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu coil $10\text{ ton}$ selesai dipotong dalam $20\text{ menit}$ dengan waktu ganti pisau $40\text{ menit}$. Jika $1$ batch berisi $3$ coil, berapa laju efektifnya? <em>Kunci singkat:</em> Total waktu $60 + 40 = 100\text{ menit}$ untuk $30\text{ ton}$, laju $= 0{,}30\text{ ton/menit}$ ($18\text{ ton/jam}$). <em>Latihan:</em> Hitung laju jika ukuran batch dinaikkan ke $5$ coil.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pada perhitungan kapasitas slitter tunggal tanpa membahas penjadwalan dinamis multi-lini.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Penyusunan tumpukan blank (stacking) dan pergantian palet otomatis</em> dan mendasari keputusan pada <em>Desain layout U-shaped cell versus garis lurus</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu ganti pisau saat menghitung kapasitas harian sehingga pengiriman blank terlambat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Tata Letak Fasilitas dan Aliran Material Lantai Pabrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Tata Letak Fasilitas dan Aliran Material Lantai Pabrik melalui rangkaian materi: Desain layout U-shaped cell versus garis lurus, Analisis diagram From-To dan perhitungan momen jarak angkut, Lebar lorong (aisle width), marka lantai, dan pemisahan pejalan kaki, Perancangan area kerja ergonomis dan titik suplai point-of-use, Penentuan kebutuhan ruang buffer (WIP lane) antar-departemen.</p>

  <details>
  <summary><h3>A. Desain layout U-shaped cell versus garis lurus</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih susunan mesin yang memperpendek jarak jalan operator dan memudahkan komunikasi visual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih susunan mesin yang memperpendek jarak jalan operator dan memudahkan komunikasi visual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Desain layout U-shaped cell versus garis lurus.</li><li>Alur verifikasi teknis: Urutkan stasiun mengikuti aliran proses utama; kemudian Pastikan ruang cukup untuk akses forklift di sisi luar sel.</li><li>Langkah penentuan akhir: Pastikan ruang cukup untuk akses forklift di sisi luar sel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tata letak berbentuk U mendekatkan titik masuk bahan baku dan titik keluar barang jadi sehingga memudahkan satu operator menangani banyak stasiun serta langsung melihat penyimpangan kualitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan stasiun mengikuti aliran proses utama; 2. Evaluasi panjang jalan operator dan visibilitas antar-stasiun; 3. Pastikan ruang cukup untuk akses forklift di sisi luar sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada garis lurus $4$ stasiun sepanjang $24\text{ m}$, operator berjalan bolak-balik $24\text{ m}$ per siklus. Bila disusun bentuk U dengan jarak masuk-keluar $6\text{ m}$, berapa persen jarak balik terpangkas? <em>Kunci singkat:</em> $(24 - 6)/24 = 75\%$. <em>Latihan:</em> Hitung penghematan jarak jalan untuk $200$ siklus per shift.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada geometri sel produksi tanpa membahas rancangan ventilasi HVAC gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengukuran waktu siklus dan kapasitas bottleneck awal</em>, uraian ini membuka jalan menuju <em>Analisis diagram From-To dan perhitungan momen jarak angkut</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan jalur pasok bahan baku memotong jalur jalan operator sehingga menimbulkan risiko tabrakan.</p>

  </details>

  <details>
  <summary><h3>B. Analisis diagram From-To dan perhitungan momen jarak angkut</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur efisiensi tata letak melalui perkalian frekuensi perpindahan dengan jarak tempuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur efisiensi tata letak melalui perkalian frekuensi perpindahan dengan jarak tempuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Analisis diagram From-To dan perhitungan momen jarak angkut.</li><li>Alur verifikasi teknis: Catat jumlah trip material per shift pada matriks From-To; kemudian Jumlahkan total jarak angkut (trip-meter) untuk dibandingkan antar-alternatif.</li><li>Titik kendali utama: tata letak optimal menempatkan pasangan departemen berfrekuensi perpindahan tertinggi sedekat mungkin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks From-To merangkum jumlah trip per shift antar-departemen; tata letak optimal menempatkan pasangan departemen berfrekuensi perpindahan tertinggi sedekat mungkin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat jumlah trip material per shift pada matriks From-To; 2. Kalikan setiap entri dengan jarak antar-pusat departemen; 3. Jumlahkan total jarak angkut (trip-meter) untuk dibandingkan antar-alternatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari gudang ke stamping terjadi $40\text{ trip/shift}$ berjarak $30\text{ m}$, dan dari stamping ke las $60\text{ trip/shift}$ berjarak $20\text{ m}$. Hitung total trip-meter. <em>Kunci singkat:</em> $(40 \times 30) + (60 \times 20) = 2.400\text{ trip-m/shift}$. <em>Latihan:</em> Jika stamping digeser sehingga jarak ke las turun jadi $10\text{ m}$ dan ke gudang jadi $35\text{ m}$, apakah tata letak baru lebih baik?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai evaluasi matriks manual sederhana tanpa membahas algoritma genetika optimasi layout.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Desain layout U-shaped cell versus garis lurus</em> dengan penerapan di <em>Lebar lorong (aisle width), marka lantai, dan pemisahan pejalan kaki</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan posisi mesin hanya berdasarkan ketersediaan colokan listrik awal tanpa menghitung biaya angkut harian.</p>

  </details>

  <details>
  <summary><h3>C. Lebar lorong (aisle width), marka lantai, dan pemisahan pejalan kaki</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menetapkan dimensi jalur lalu lintas forklift yang aman bagi pergerakan dua arah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan dimensi jalur lalu lintas forklift yang aman bagi pergerakan dua arah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Lebar lorong (aisle width), marka lantai, dan pemisahan pejalan kaki.</li><li>Alur verifikasi teknis: Ukur dimensi terlebar muatan palet dan radius putar forklift; kemudian Cat marka batas kecepatan dan titik cermin cembung di persimpangan.</li><li>Titik kendali utama: jalur pejalan kaki ditandai hijau terang terpisah pagar atau pembatas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar lorong satu arah minimal sama dengan lebar beban/forklift ditambah kelonggaran aman kedua sisi ($\sim 0{,}6\text{–}1{,}0\text{ m}$); jalur pejalan kaki ditandai hijau terang terpisah pagar atau pembatas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur dimensi terlebar muatan palet dan radius putar forklift; 2. Tentukan apakah lorong satu arah atau dua arah; 3. Cat marka batas kecepatan dan titik cermin cembung di persimpangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Forklift selebar $1{,}2\text{ m}$ membawa palet $1{,}4\text{ m}$. Untuk lorong dua arah dengan margin $0{,}6\text{ m}$ di tepi kiri, kanan, dan tengah, berapa lebar minimum lorong? <em>Kunci singkat:</em> $2(1{,}4) + 3(0{,}6) = 4{,}6\text{ m}$. <em>Latihan:</em> Berapa lebar minimum jika lorong diubah menjadi satu arah?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tata letak lorong internal pabrik tanpa membahas marka jalan raya eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Analisis diagram From-To dan perhitungan momen jarak angkut</em> agar siap dipakai pada analisis <em>Perancangan area kerja ergonomis dan titik suplai point-of-use</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperkecil lebar lorong demi menambah area rak sehingga forklift sering menabrak tiang rak dan palet.</p>

  </details>

  <details>
  <summary><h3>D. Perancangan area kerja ergonomis dan titik suplai point-of-use</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menempatkan komponen kecil dan perkakas tepat dalam jangkauan nyaman operator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan komponen kecil dan perkakas tepat dalam jangkauan nyaman operator.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perancangan area kerja ergonomis dan titik suplai point-of-use.</li><li>Alur verifikasi teknis: Kelompokkan alat dan komponen berdasarkan frekuensi pakai per siklus; kemudian Rancang pengisian ulang dari belakang rak agar tak mengganggu operator.</li><li>Langkah penentuan akhir: Rancang pengisian ulang dari belakang rak agar tak mengganggu operator.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip point-of-use (POUS) menyuplai mur, baut, dan seal langsung ke rak miring (flow rack) di depan stasiun sehingga operator tidak perlu memutar punggung atau berjalan jauh mengambil stok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan alat dan komponen berdasarkan frekuensi pakai per siklus; 2. Tempatkan item paling sering di zona jangkauan depan setinggi pinggang-dada; 3. Rancang pengisian ulang dari belakang rak agar tak mengganggu operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika berjalan mengambil baut menghemat $4\text{ detik/siklus}$ pada produksi $450\text{ siklus/shift}$, berapa menit yang dihemat per shift? <em>Kunci singkat:</em> $4 \times 450 = 1.800\text{ s} = 30\text{ menit/shift}$. <em>Latihan:</em> Hitung penghematan dalam satu tahun ($250$ hari kerja, $2$ shift).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada penataan zona jangkau operator tanpa membahas analisis skor RULA/REBA rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Lebar lorong (aisle width), marka lantai, dan pemisahan pejalan kaki</em> utuh, parameter di sini diteruskan ke <em>Penentuan kebutuhan ruang buffer (WIP lane) antar-departemen</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan komponen berat di rak paling bawah atau paling atas sehingga meningkatkan risiko cedera punggung.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan kebutuhan ruang buffer (WIP lane) antar-departemen</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membatasi kapasitas jalur penyangga secara fisik agar persediaan setengah jadi tidak membludak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi kapasitas jalur penyangga secara fisik agar persediaan setengah jadi tidak membludak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penentuan kebutuhan ruang buffer (WIP lane) antar-departemen.</li><li>Alur verifikasi teknis: Hitung ukuran buffer aman berdasarkan waktu ganti alat dan variasi mesin; kemudian Tetapkan aturan eskalasi jika buffer hampir penuh atau kosong.</li><li>Langkah penentuan akhir: Tetapkan aturan eskalasi jika buffer hampir penuh atau kosong.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menandai kotak lantai khusus (kanban square/buffer lane) untuk jumlah palet maksimum berfungsi sebagai rem visual: jika semua kotak penuh, proses hulu berhenti memproduksi hingga ruang terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ukuran buffer aman berdasarkan waktu ganti alat dan variasi mesin; 2. Tandai batas fisik di lantai sesuai luas palet; 3. Tetapkan aturan eskalasi jika buffer hampir penuh atau kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Departemen las membutuhkan $20\text{ palet/jam}$ dan waktu ganti die stamping $30\text{ menit}$. Jika palet berukuran $1{,}2\text{ m} \times 1{,}0\text{ m}$, berapa minimum jumlah palet dan luas buffer lantai? <em>Kunci singkat:</em> Minimal $10$ palet; luas bersih $10 \times 1{,}2 = 12\text{ m}^2$ (sebelum kelonggaran akses). <em>Latihan:</em> Berapa penghematan luas buffer jika waktu ganti die turun ke $15\text{ menit}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung kapasitas penyangga lantai secara praktis tanpa menurunkan rumus teori antrean lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perancangan area kerja ergonomis dan titik suplai point-of-use</em> dan mendasari keputusan pada <em>Pemilihan peralatan angkut: forklift, AGV, crane, dan konveyor</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengosongkan seluruh area kosong untuk menumpuk WIP tanpa batas visual sehingga modal kerja terikat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sistem Penanganan Material (Material Handling)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sistem Penanganan Material (Material Handling) melalui rangkaian materi: Pemilihan peralatan angkut: forklift, AGV, crane, dan konveyor, Perhitungan jumlah forklift/kereta tunda (tugger train) yang dibutuhkan, Konsep milk run (rute pengantaran berkala) dengan kereta tugger, Standardisasi wadah (returnable bin/rack) dan proteksi komponen, Penyeimbangan beban energi, pengisian baterai, dan perawatan armada.</p>

  <details>
  <summary><h3>A. Pemilihan peralatan angkut: forklift, AGV, crane, dan konveyor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih moda transportasi internal berdasarkan bobot, jarak, dan frekuensi aliran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih moda transportasi internal berdasarkan bobot, jarak, dan frekuensi aliran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemilihan peralatan angkut: forklift, AGV, crane, dan konveyor.</li><li>Alur verifikasi teknis: Klasifikasikan bobot satuan, dimensi, dan pola rute perpindahan; kemudian Periksa kesiapan permukaan lantai dan keselamatan lintasan.</li><li>Titik kendali utama: forklift fleksibel untuk palet berpindah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Crane jembatan unggul untuk coil sangat berat ($>5\text{ ton}$) di area tetap; forklift fleksibel untuk palet berpindah; konveyor efisien untuk aliran tinggi berjarak pendek tetap; AGV ideal untuk pengantaran berulang tanpa awak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Klasifikasikan bobot satuan, dimensi, dan pola rute perpindahan; 2. Bandingkan biaya investasi awal terhadap biaya operator per tahun; 3. Periksa kesiapan permukaan lantai dan keselamatan lintasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu forklift dengan operator memakan biaya operasional Rp 120 juta/tahun. Dua AGV seharga Rp 400 juta/unit menghemat biaya $2$ operator. Berapa lama waktu balik modal sederhana (payback)? <em>Kunci singkat:</em> Investasi Rp 800 juta / penghematan Rp 240 juta/tahun $\approx 3{,}33\text{ tahun}$. <em>Latihan:</em> Hitung payback bila harga AGV turun menjadi Rp 300 juta/unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan moda angkut lantai pabrik tanpa membahas perancangan struktur balok crane girder.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penentuan kebutuhan ruang buffer (WIP lane) antar-departemen</em>, uraian ini membuka jalan menuju <em>Perhitungan jumlah forklift/kereta tunda (tugger train) yang dibutuhkan</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli AGV mahal untuk rute yang belum stabil dan masih penuh hambatan sementara di lantai pabrik.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan jumlah forklift/kereta tunda (tugger train) yang dibutuhkan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung armada angkut minimum dari total waktu siklus pengantaran dan utilisasi aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung armada angkut minimum dari total waktu siklus pengantaran dan utilisasi aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perhitungan jumlah forklift/kereta tunda (tugger train) yang dibutuhkan.</li><li>Alur verifikasi teknis: Hitung waktu satu perjalanan penuh (muat, jalan isi, bongkar, jalan kosong); kemudian Bagi dengan $60\text{ menit} \times$ efisiensi dan bulatkan ke atas.</li><li>Langkah penentuan akhir: Bagi dengan $60\text{ menit} \times$ efisiensi dan bulatkan ke atas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus kebutuhan armada membagi total waktu angkut yang diperlukan per jam (beban kerja) dengan waktu tersedia efektif per kendaraan dikalikan faktor efisiensi lalu lintas ($T_f \approx 0{,}85$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu satu perjalanan penuh (muat, jalan isi, bongkar, jalan kosong); 2. Kalikan dengan jumlah trip wajib per jam; 3. Bagi dengan $60\text{ menit} \times$ efisiensi dan bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dibutuhkan $18\text{ trip/jam}$ dengan waktu siklus $8\text{ menit/trip}$ dan faktor efisiensi lalu lintas $0{,}85$. Berapa forklift minimum yang diperlukan? <em>Kunci singkat:</em> $(18 \times 8) / (60 \times 0{,}85) = 144 / 51 \approx 2{,}82 \rightarrow 3\text{ unit}$. <em>Latihan:</em> Jika waktu siklus dipangkas ke $6\text{ menit}$, berapa forklift yang cukup?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penentuan jumlah armada deterministik tanpa membahas simulasi event-diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pemilihan peralatan angkut: forklift, AGV, crane, dan konveyor</em> dengan penerapan di <em>Konsep milk run (rute pengantaran berkala) dengan kereta tugger</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan kebutuhan armada ke bawah sehingga terjadi penumpukan tunggu di ujung lini saat jam puncak.</p>

  </details>

  <details>
  <summary><h3>C. Konsep milk run (rute pengantaran berkala) dengan kereta tugger</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengganti panggilan forklift mendadak dengan rute terjadwal berulang yang lebih aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti panggilan forklift mendadak dengan rute terjadwal berulang yang lebih aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Konsep milk run (rute pengantaran berkala) dengan kereta tugger.</li><li>Alur verifikasi teknis: Tetapkan lintasan melingkar searah dan durasi interval rute; kemudian Sinkronkan pengisian di supermarket dengan jadwal keberangkatan.</li><li>Langkah penentuan akhir: Sinkronkan pengisian di supermarket dengan jadwal keberangkatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tugger train membawa beberapa gerobak kecil mengikuti lintasan tetap tiap $30$ atau $60\text{ menit}$, mengambil wadah kosong dan menaruh stok penuh di tiap stasiun secara simultan sehingga memangkas trafik forklift.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan lintasan melingkar searah dan durasi interval rute; 2. Tentukan jumlah gerobak dan kapasitas standar per stasiun; 3. Sinkronkan pengisian di supermarket dengan jadwal keberangkatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu siklus rute milk run memakan $20\text{ menit}$ dan pabrik melayani $10$ stasiun, berapa kali tiap stasiun terlayani dalam $1$ shift ($420\text{ menit}$ efektif)? <em>Kunci singkat:</em> $420 / 20 = 21\text{ kali/shift}$. <em>Latihan:</em> Jika interval dilonggarkan jadi $30\text{ menit}$, berapa kali kunjungan per shift?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan logika operasi milk run tanpa membahas perancangan sistem pengait mekanis gerobak.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Perhitungan jumlah forklift/kereta tunda (tugger train) yang dibutuhkan</em> agar siap dipakai pada analisis <em>Standardisasi wadah (returnable bin/rack) dan proteksi komponen</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk beban melebihi batas tarik traktor pada tanjakan sehingga risiko gerobak terlepas meningkat.</p>

  </details>

  <details>
  <summary><h3>D. Standardisasi wadah (returnable bin/rack) dan proteksi komponen</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengurangi kerusakan penyok dan biaya kemasan sekali pakai antar-departemen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangi kerusakan penyok dan biaya kemasan sekali pakai antar-departemen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Standardisasi wadah (returnable bin/rack) dan proteksi komponen.</li><li>Alur verifikasi teknis: Sesuaikan dimensi wadah dengan ukuran standar palet ($1.200 \times 1.000\text{ mm}$); kemudian Gunakan kode warna untuk membedakan status komponen.</li><li>Langkah penentuan akhir: Gunakan kode warna untuk membedakan status komponen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rak khusus bersekat busa atau karet untuk panel cat dan komponen presisi mencegah benturan selama perpindahan, mempermudah penghitungan visual, dan mempercepat bongkar muat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sesuaikan dimensi wadah dengan ukuran standar palet ($1.200 \times 1.000\text{ mm}$); 2. Batasi berat isi wadah maksimal $15\text{ kg}$ bila diangkat manual; 3. Gunakan kode warna untuk membedakan status komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap kardus sekali pakai berharga Rp 15.000 untuk $10$ komponen pada produksi $100.000\text{ pcs/tahun}$. Jika diganti rak ulang-pakai berumur $3\text{ tahun}$, berapa biaya kardus yang dihemat per tahun? <em>Kunci singkat:</em> $(100.000 / 10) \times 15.000 = \text{Rp } 150\text{ juta/tahun}$. <em>Latihan:</em> Hitung jumlah kotak ulang-pakai jika $1$ siklus putar butuh $3$ hari dan produksi $400\text{ pcs/hari}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas manajemen wadah pabrik tanpa menguraikan desain cetakan injeksi plastik crate.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Konsep milk run (rute pengantaran berkala) dengan kereta tugger</em> utuh, parameter di sini diteruskan ke <em>Penyeimbangan beban energi, pengisian baterai, dan perawatan armada</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi komponen bodi cat polos saling bertumpukan dalam kotak baja sehingga seluruh batch lecet.</p>

  </details>

  <details>
  <summary><h3>E. Penyeimbangan beban energi, pengisian baterai, dan perawatan armada</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjamin ketersediaan armada angkut listrik melalui penjadwalan pengisian baterai aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjamin ketersediaan armada angkut listrik melalui penjadwalan pengisian baterai aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyeimbangan beban energi, pengisian baterai, dan perawatan armada.</li><li>Alur verifikasi teknis: Catat rata-rata konsumsi kWh per shift tiap unit; kemudian Lakukan inspeksi rem, garpu, dan klakson tiap awal shift.</li><li>Langkah penentuan akhir: Lakukan inspeksi rem, garpu, dan klakson tiap awal shift.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Forklift listrik membutuhkan ruang pengisian berventilasi baik untuk menghindari gas hidrogen serta jadwal tukar baterai atau pengisian peluang (opportunity charging) agar armada tidak berhenti di tengah shift.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat rata-rata konsumsi kWh per shift tiap unit; 2. Tentukan apakah memakai sistem baterai cadangan atau baterai lithium fast-charge; 3. Lakukan inspeksi rem, garpu, dan klakson tiap awal shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Armada $4$ forklift listrik masing-masing memakai energi $24\text{ kWh/shift}$ dengan efisiensi charger $85\%$. Berapa kWh listrik dari jaringan PLN per shift? <em>Kunci singkat:</em> $(4 \times 24) / 0{,}85 \approx 112{,}9\text{ kWh/shift}$. <em>Latihan:</em> Hitung konsumsi bulanan untuk $50$ shift.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengelolaan operasional armada listrik tanpa membahas desain rangkaian inverter charger.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Standardisasi wadah (returnable bin/rack) dan proteksi komponen</em> dan mendasari keputusan pada <em>Pengukuran waktu siklus stasiun dan identifikasi bottleneck</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi daya baterai timbal-asam di ruang tertutup tanpa ventilasi sehingga gas mudah terbakar terakumulasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Lini Stamping, Pengelasan Sub-Rakitan, dan Penyeimbangan Lini</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Lini Stamping, Pengelasan Sub-Rakitan, dan Penyeimbangan Lini melalui rangkaian materi: Pengukuran waktu siklus stasiun dan identifikasi bottleneck, Penyeimbangan lini (line balancing) dan efisiensi lintasan, Penerapan SMED untuk memangkas waktu ganti die/fixture, Perhitungan Overall Equipment Effectiveness (OEE), Penanganan sel las titik (spot welding) dan sinkronisasi dengan pengecatan.</p>

  <details>
  <summary><h3>A. Pengukuran waktu siklus stasiun dan identifikasi bottleneck</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menemukan stasiun paling lambat yang membatasi output keseluruhan pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan stasiun paling lambat yang membatasi output keseluruhan pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran waktu siklus stasiun dan identifikasi bottleneck.</li><li>Alur verifikasi teknis: Catat rata-rata waktu siklus tiap stasiun dari minimal $10$ pengamatan; kemudian Pastikan utilisasi bottleneck mendekati $100\%$ bebas gangguan.</li><li>Titik kendali utama: memperbaiki stasiun non-bottleneck tidak akan menambah pengiriman akhir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Output maksimum seluruh lini terintegrasi selalu ditentukan oleh stasiun dengan waktu siklus terlama (bottleneck); memperbaiki stasiun non-bottleneck tidak akan menambah pengiriman akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat rata-rata waktu siklus tiap stasiun dari minimal $10$ pengamatan; 2. Tandai stasiun dengan waktu siklus tertinggi sebagai bottleneck; 3. Pastikan utilisasi bottleneck mendekati $100\%$ bebas gangguan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat stasiun berurutan memiliki waktu siklus: Stasiun 1 ($45\text{ s}$), Stasiun 2 ($60\text{ s}$), Stasiun 3 ($40\text{ s}$), dan Stasiun 4 ($50\text{ s}$). Berapa output maksimum per jam lini? <em>Kunci singkat:</em> Bottleneck di Stasiun 2 ($60\text{ s}$); output $= 3600 / 60 = 60\text{ unit/jam}$. <em>Latihan:</em> Jika Stasiun 2 dipercepat menjadi $52\text{ s}$, di mana bottleneck berpindah?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada identifikasi bottleneck deterministik tanpa membahas teori kendala (TOC) finansial.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penyeimbangan beban energi, pengisian baterai, dan perawatan armada</em>, uraian ini membuka jalan menuju <em>Penyeimbangan lini (line balancing) dan efisiensi lintasan</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memfokuskan anggaran investasi perbaikan pada Stasiun 3 yang sudah memiliki waktu menganggur tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Penyeimbangan lini (line balancing) dan efisiensi lintasan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendistribusikan elemen kerja secara merata agar waktu menganggur tiap operator minimal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendistribusikan elemen kerja secara merata agar waktu menganggur tiap operator minimal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyeimbangan lini (line balancing) dan efisiensi lintasan.</li><li>Alur verifikasi teknis: Pecah pekerjaan rakitan menjadi elemen tugas dan diagram keterdahuluan; kemudian Hitung $E_b = \sum t_i / (n \cdot c)$.</li><li>Titik kendali utama: target industri umumnya di atas $80\text{–}85\%$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi keseimbangan lini ($E_b$) dihitung dari rasio total waktu elemen kerja dibagi perkalian jumlah stasiun dengan waktu siklus terlama; target industri umumnya di atas $80\text{–}85\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah pekerjaan rakitan menjadi elemen tugas dan diagram keterdahuluan; 2. Kelompokkan elemen ke stasiun tanpa melampaui waktu takt; 3. Hitung $E_b = \sum t_i / (n \cdot c)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Total waktu kerja $\sum t_i = 195\text{ s}$ dibagi pada $n = 4$ stasiun dengan waktu siklus bottleneck $c = 60\text{ s}$. Hitung efisiensi keseimbangan lini dan persen idle. <em>Kunci singkat:</em> $E_b = 195 / (4 \times 60) = 81{,}25\%$; idle $= 18{,}75\%$. <em>Latihan:</em> Berapa efisiensi jika $c$ turun menjadi $52\text{ s}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas teknik line balancing dasar tanpa menguraikan pemrograman integer mixed-model.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengukuran waktu siklus stasiun dan identifikasi bottleneck</em> dengan penerapan di <em>Penerapan SMED untuk memangkas waktu ganti die/fixture</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan elemen kerja yang saling bergantung secara terbalik sehingga melanggar urutan perakitan fisik.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan SMED untuk memangkas waktu ganti die/fixture</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengubah aktivitas setelan internal saat mesin berhenti menjadi eksternal saat mesin jalan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah aktivitas setelan internal saat mesin berhenti menjadi eksternal saat mesin jalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penerapan SMED untuk memangkas waktu ganti die/fixture.</li><li>Alur verifikasi teknis: Rekam dan daftar seluruh langkah pergantian cetakan saat ini; kemudian Siapkan klem cepat, pin panduan standar, dan kereta die di luar sebelum mesin berhenti.</li><li>Titik kendali utama: SMED memangkas waktu mati hingga separuh atau lebih agar lot kecil menjadi ekonomis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu ganti cetakan (changeover) yang panjang memaksa pabrik memproduksi batch besar dan menumpuk stok; SMED memangkas waktu mati hingga separuh atau lebih agar lot kecil menjadi ekonomis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam dan daftar seluruh langkah pergantian cetakan saat ini; 2. Pisahkan langkah internal dan eksternal; 3. Siapkan klem cepat, pin panduan standar, dan kereta die di luar sebelum mesin berhenti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu ganti die $60\text{ menit}$ berhasil dipangkas menjadi $15\text{ menit}$, dilakukan $3$ kali per shift. Berapa tambahan waktu produksi per shift? <em>Kunci singkat:</em> $3 \times (60 - 15) = 135\text{ menit/shift}$ ($2{,}25\text{ jam}$). <em>Latihan:</em> Jika $1$ menit menghasilkan $10$ panel, berapa tambahan panel per shift?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penerapan metode SMED di lini press tanpa membahas rekayasa hidrolik klem otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Penyeimbangan lini (line balancing) dan efisiensi lintasan</em> agar siap dipakai pada analisis <em>Perhitungan Overall Equipment Effectiveness (OEE)</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mulai mencari kunci pas dan baut klem baru setelah mesin press dihentikan untuk pergantian.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan Overall Equipment Effectiveness (OEE)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur efektivitas aktual peralatan melalui perkalian availability, performance, dan quality.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur efektivitas aktual peralatan melalui perkalian availability, performance, dan quality.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perhitungan Overall Equipment Effectiveness (OEE).</li><li>Alur verifikasi teknis: Hitung $A = \text{Waktu Jalan} / \text{Waktu Rencana}$; kemudian Hitung $Q = \text{Unit Baik} / \text{Total Output}$ lalu kalikan ketiganya.</li><li>Langkah penentuan akhir: Hitung $Q = \text{Unit Baik} / \text{Total Output}$ lalu kalikan ketiganya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$OEE = A \times P \times Q$, memisahkan kerugian berhenti mendadak/ganti alat ($A$), kecepatan turun/berhenti singkat ($P$), dan cacat/rework ($Q$) sehingga perbaikan tepat sasaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $A = \text{Waktu Jalan} / \text{Waktu Rencana}$; 2. Hitung $P = (\text{Output} \times \text{CT Ideal}) / \text{Waktu Jalan}$; 3. Hitung $Q = \text{Unit Baik} / \text{Total Output}$ lalu kalikan ketiganya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu rencana $420\text{ menit}$, waktu jalan aktual $378\text{ menit}$, output total $340$ unit (CT ideal $1{,}0\text{ menit}$), unit baik $323$. Hitung $OEE$. <em>Kunci singkat:</em> $A = 0{,}90$; $P = 340/378 \approx 0{,}899$; $Q = 323/340 = 0{,}95$; $OEE = 0{,}90 \times 0{,}899 \times 0{,}95 \approx 76{,}9\%$. <em>Latihan:</em> Berapa $OEE$ jika mutu ditingkatkan menjadi $99\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perhitungan OEE mesin tunggal tanpa membahas desain dasbor IoT real-time.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Penerapan SMED untuk memangkas waktu ganti die/fixture</em> utuh, parameter di sini diteruskan ke <em>Penanganan sel las titik (spot welding) dan sinkronisasi dengan pengecatan</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan waktu ganti cetakan dari pembagi waktu rencana sehingga angka availability tampak tinggi palsu.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan sel las titik (spot welding) dan sinkronisasi dengan pengecatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengkoordinasikan batch sub-rakitan las dengan kapasitas bak/oven jalur pengecatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkoordinasikan batch sub-rakitan las dengan kapasitas bak/oven jalur pengecatan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penanganan sel las titik (spot welding) dan sinkronisasi dengan pengecatan.</li><li>Alur verifikasi teknis: Bandingkan laju output sel las (pcs/jam) dengan laju gantungan cat; kemudian Lindungi permukaan baja polos dari karat selama masa tunggu sebelum cat.</li><li>Titik kendali utama: sehingga penyangga terencana kecil sebelum cat menjaga gantungan conveyor tetap penuh tanpa menghentikan las.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur pengecatan (e-coat/powder coat) umumnya bekerja kontinu dengan waktu ganti warna panjang; sehingga penyangga terencana kecil sebelum cat menjaga gantungan conveyor tetap penuh tanpa menghentikan las.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan laju output sel las (pcs/jam) dengan laju gantungan cat; 2. Tentukan ukuran lot per warna cat; 3. Lindungi permukaan baja polos dari karat selama masa tunggu sebelum cat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konveyor cat berjalan dengan kecepatan $120\text{ gantungan/jam}$ dan terisi $90\%$. Jika $1$ rakitan memakai $1$ gantungan, berapa output aktual per jam? <em>Kunci singkat:</em> $120 \times 0{,}90 = 108\text{ unit/jam}$. <em>Latihan:</em> Berapa gantungan terbuang dalam $1$ shift efektif $7\text{ jam}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada sinkronisasi aliran antar-stasiun tanpa membahas metalurgi pengelasan titik.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perhitungan Overall Equipment Effectiveness (OEE)</em> dan mendasari keputusan pada <em>Penyusunan Jadwal Induk Produksi (MPS) dari ramalan dan pesanan</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan rakitan baja tanpa pelapis minyak tipis menumpuk berhari-hari di area lembap sebelum masuk cat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perencanaan Produksi, MRP, dan Penjadwalan Lantai Pabrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Perencanaan Produksi, MRP, dan Penjadwalan Lantai Pabrik melalui rangkaian materi: Penyusunan Jadwal Induk Produksi (MPS) dari ramalan dan pesanan, Perhitungan Material Requirements Planning (MRP) berjenjang, Aturan penjadwalan prioritas (FIFO, SPT, EDD) di mesin bersama, Perbandingan sistem Push (MRP) versus Pull (Kanban/CONWIP), Manajemen keterlambatan dan penjadwalan ulang dinamis.</p>

  <details>
  <summary><h3>A. Penyusunan Jadwal Induk Produksi (MPS) dari ramalan dan pesanan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerjemahkan permintaan pelanggan mingguan menjadi rencana produksi konkret per model.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan permintaan pelanggan mingguan menjadi rencana produksi konkret per model.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyusunan Jadwal Induk Produksi (MPS) dari ramalan dan pesanan.</li><li>Alur verifikasi teknis: Catat stok awal barang jadi dan permintaan tiap minggu; kemudian Hitung proyeksi stok akhir mingguan agar tidak pernah negatif.</li><li>Langkah penentuan akhir: Hitung proyeksi stok akhir mingguan agar tidak pernah negatif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MPS menyeimbangkan stok awal, pesanan pasti (firm orders), ramalan penjualan, serta batas kapasitas pabrik sehingga tidak menjanjikan tanggal kirim yang mustahil dipenuhi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat stok awal barang jadi dan permintaan tiap minggu; 2. Tetapkan ukuran lot produksi standar; 3. Hitung proyeksi stok akhir mingguan agar tidak pernah negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stok awal $100$ unit, permintaan minggu 1 sebesar $240$ unit, dan pabrik hanya boleh memproduksi kelipatan lot $200$ unit. Berapa unit diproduksi dan stok akhir? <em>Kunci singkat:</em> Produksi $200$ unit; stok akhir $= 100 + 200 - 240 = 60$ unit. <em>Latihan:</em> Jika permintaan minggu 2 sebesar $280$ unit, berapa lot harus diproduksi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas logika MPS dasar tanpa membahas optimasi peramalan deret waktu statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penanganan sel las titik (spot welding) dan sinkronisasi dengan pengecatan</em>, uraian ini membuka jalan menuju <em>Perhitungan Material Requirements Planning (MRP) berjenjang</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka permintaan optimistis jauh melebihi kapasitas mesin ke dalam MPS sehingga jadwal terus meleset.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan Material Requirements Planning (MRP) berjenjang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kebutuhan kotor, kebutuhan bersih, dan tanggal rilis pesanan komponen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan kotor, kebutuhan bersih, dan tanggal rilis pesanan komponen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perhitungan Material Requirements Planning (MRP) berjenjang.</li><li>Alur verifikasi teknis: Hitung kebutuhan kotor dari MPS induk; kemudian Geser mundur jadwal rilis sebesar lead time.</li><li>Langkah penentuan akhir: Geser mundur jadwal rilis sebesar lead time.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MRP membongkar MPS melalui BOM untuk menghitung kapan coil, braket, dan baut harus dipesan atau diproduksi dengan memundurkan tanggal sebesar lead time masing-masing item.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kebutuhan kotor dari MPS induk; 2. Kurangi dengan stok di tangan dan pesanan yang sedang datang untuk memperoleh kebutuhan bersih; 3. Geser mundur jadwal rilis sebesar lead time.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dibutuhkan $400$ unit sub-rakitan di minggu 5 dengan stok tersedia $120$ unit dan lead time produksi $2$ minggu. Berapa kebutuhan bersih dan kapan perintah kerja dirilis? <em>Kunci singkat:</em> Bersih $= 280$ unit; rilis perintah kerja di minggu $5 - 2 = 3$. <em>Latihan:</em> Jika tiap unit butuh $4$ baut, berapa baut yang diperlukan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas logika kalkulasi netting MRP tanpa membahas konfigurasi modul perangkat lunak ERP.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Penyusunan Jadwal Induk Produksi (MPS) dari ramalan dan pesanan</em> dengan penerapan di <em>Aturan penjadwalan prioritas (FIFO, SPT, EDD) di mesin bersama</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pesanan terbuka (scheduled receipts) sehingga terjadi pemesanan ganda bahan baku.</p>

  </details>

  <details>
  <summary><h3>C. Aturan penjadwalan prioritas (FIFO, SPT, EDD) di mesin bersama</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih urutan eksekusi pekerjaan untuk meminimalkan keterlambatan pengiriman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan eksekusi pekerjaan untuk meminimalkan keterlambatan pengiriman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Aturan penjadwalan prioritas (FIFO, SPT, EDD) di mesin bersama.</li><li>Alur verifikasi teknis: Daftar seluruh pekerjaan antre lengkap dengan durasi proses dan tenggat kirim; kemudian Hitung waktu selesai, rata-rata waktu alir, dan keterlambatan.</li><li>Langkah penentuan akhir: Hitung waktu selesai, rata-rata waktu alir, dan keterlambatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika beberapa pesanan antre di satu mesin press, aturan SPT (Shortest Processing Time) meminimalkan waktu alir rata-rata, sedangkan EDD (Earliest Due Date) menekan keterlambatan maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh pekerjaan antre lengkap dengan durasi proses dan tenggat kirim; 2. Urutkan sesuai aturan prioritas yang dipilih; 3. Hitung waktu selesai, rata-rata waktu alir, dan keterlambatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pesanan masuk bersamaan: Job A ($4\text{ jam}$, tenggat $5\text{ jam}$) dan Job B ($2\text{ jam}$, tenggat $7\text{ jam}$). Bandingkan keterlambatan total antara SPT (B lalu A) dan EDD (A lalu B). <em>Kunci singkat:</em> SPT: B selesai jam 2 (telat 0), A selesai jam 6 (telat 1); EDD: A selesai jam 4 (telat 0), B selesai jam 6 (telat 0). <em>Latihan:</em> Mana aturan terbaik bila tujuannya nol keterlambatan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguji aturan dispatching dasar pada satu mesin tanpa membahas job-shop scheduling metaheuristik.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Perhitungan Material Requirements Planning (MRP) berjenjang</em> agar siap dipakai pada analisis <em>Perbandingan sistem Push (MRP) versus Pull (Kanban/CONWIP)</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih urutan kerja semata berdasarkan kemudahan teknisi sehingga pesanan mendesak pelanggan terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan sistem Push (MRP) versus Pull (Kanban/CONWIP)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai mekanisme pengendalian persediaan lantai pabrik yang paling stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai mekanisme pengendalian persediaan lantai pabrik yang paling stabil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbandingan sistem Push (MRP) versus Pull (Kanban/CONWIP).</li><li>Alur verifikasi teknis: Identifikasi titik mana yang paling cocok dikendalikan sinyal tarik (pull); kemudian Jaga konsistensi kepatuhan tidak memproduksi tanpa kartu.</li><li>Titik kendali utama: sistem pull hanya memicu produksi saat ada sinyal konsumsi aktual sehingga WIP selalu dibatasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem push merilis pekerjaan berdasarkan jadwal prediksi yang rentan menumpuk WIP saat mesin macet; sistem pull hanya memicu produksi saat ada sinyal konsumsi aktual sehingga WIP selalu dibatasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi titik mana yang paling cocok dikendalikan sinyal tarik (pull); 2. Hitung batas kartu kanban atau batas WIP maksimum; 3. Jaga konsistensi kepatuhan tidak memproduksi tanpa kartu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah loop kanban memakai permintaan $d = 40\text{ pcs/jam}$, waktu putar total $L = 2\text{ jam}$, faktor aman $s = 0{,}15$, dan ukuran wadah $C = 20\text{ pcs}$. Hitung jumlah kartu kanban ($N = dL(1+s)/C$). <em>Kunci singkat:</em> $N = 40 \times 2 \times 1{,}15 / 20 = 4{,}6 \rightarrow 5\text{ kartu}$. <em>Latihan:</em> Hitung jumlah kartu jika waktu putar turun ke $1\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan konsep push-pull di lantai pabrik tanpa membahas integrasi blockchain rantai pasok.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Aturan penjadwalan prioritas (FIFO, SPT, EDD) di mesin bersama</em> utuh, parameter di sini diteruskan ke <em>Manajemen keterlambatan dan penjadwalan ulang dinamis</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah kartu kanban setiap kali terjadi gangguan mesin tanpa memperbaiki akar penyebab downtime.</p>

  </details>

  <details>
  <summary><h3>E. Manajemen keterlambatan dan penjadwalan ulang dinamis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merespons gangguan mesin atau absensi dengan penyesuaian kapasitas cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merespons gangguan mesin atau absensi dengan penyesuaian kapasitas cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Manajemen keterlambatan dan penjadwalan ulang dinamis.</li><li>Alur verifikasi teknis: Evaluasi berapa jam produksi hilang dan pesanan mana yang terdampak; kemudian Komunikasikan pembaruan ETA secara proaktif sebelum tenggat lewat.</li><li>Langkah penentuan akhir: Komunikasikan pembaruan ETA secara proaktif sebelum tenggat lewat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat terjadi kerusakan mesin bottleneck, pabrik memiliki pilihan terbatas: lembur terarah, pengalihan ke mesin cadangan, pemecahan batch (lot splitting), atau negosiasi ulang jadwal kirim dengan pelanggan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi berapa jam produksi hilang dan pesanan mana yang terdampak; 2. Hitung opsi pemulihan tercepat dengan biaya paling wajar; 3. Komunikasikan pembaruan ETA secara proaktif sebelum tenggat lewat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin bottleneck ($50\text{ pcs/jam}$) mati mendadak selama $3\text{ jam}$. Jika lembur pasca-shift berbiaya tambahan Rp 500.000/jam, berapa jam dan biaya lembur untuk menutup kekurangan output? <em>Kunci singkat:</em> Defisit $150$ pcs; butuh $3\text{ jam}$ lembur dengan biaya Rp 1,5 juta. <em>Latihan:</em> Berapa penghematan jika $1\text{ jam}$ dialihkan ke mesin cadangan berkecepatan $50\text{ pcs/jam}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas respon operasional jangka pendek tanpa membahas klausa hukum penalti kontrak.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbandingan sistem Push (MRP) versus Pull (Kanban/CONWIP)</em> dan mendasari keputusan pada <em>Penerapan Hukum Little ($WIP = TH \times CT$) di lantai produksi</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan keterlambatan internal sampai truk pelanggan tiba di dermaga muat kosong.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Hukum Little, Variabilitas, dan Analisis Antrean Pabrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Hukum Little, Variabilitas, dan Analisis Antrean Pabrik melalui rangkaian materi: Penerapan Hukum Little ($WIP = TH \times CT$) di lantai produksi, Pengaruh variabilitas waktu proses dan kedatangan (persamaan Kingman), Pengukuran waktu efektif mesin akibat breakdown dan perbaikan, Hukum Batching: dampak ukuran lot terhadap waktu alir, Pemisahan pemulihan antara buffer waktu, buffer kapasitas, dan buffer stok.</p>

  <details>
  <summary><h3>A. Penerapan Hukum Little ($WIP = TH \times CT$) di lantai produksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan persediaan dalam proses, laju keluaran, dan waktu alir total.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan persediaan dalam proses, laju keluaran, dan waktu alir total.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penerapan Hukum Little ($WIP = TH \times CT$) di lantai produksi.</li><li>Alur verifikasi teknis: Ukur rata-rata jumlah unit WIP di dalam batas sistem; kemudian Hitung waktu alir rata-rata $CT = WIP / TH$.</li><li>Titik kendali utama: memangkas WIP tanpa menurunkan throughput otomatis mempercepat pengiriman.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Little menyatakan bahwa pada kondisi tunak, rata-rata WIP selalu sama dengan throughput ($TH$) dikalikan cycle time ($CT$); memangkas WIP tanpa menurunkan throughput otomatis mempercepat pengiriman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur rata-rata jumlah unit WIP di dalam batas sistem; 2. Ukur rata-rata throughput unit selesai per hari/jam; 3. Hitung waktu alir rata-rata $CT = WIP / TH$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini pabrik menyimpan rata-rata $WIP = 600\text{ unit}$ dengan throughput stabil $TH = 150\text{ unit/hari}$. Berapa waktu alir rata-rata ($CT$)? <em>Kunci singkat:</em> $CT = 600 / 150 = 4{,}0\text{ hari}$. <em>Latihan:</em> Jika $WIP$ dipangkas menjadi $300\text{ unit}$ pada $TH$ tetap, berapa $CT$ barunya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menerapkan hukum Little dasar pada rata-rata jangka panjang tanpa membahas pembuktian proses stokastik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Manajemen keterlambatan dan penjadwalan ulang dinamis</em>, uraian ini membuka jalan menuju <em>Pengaruh variabilitas waktu proses dan kedatangan (persamaan Kingman)</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa menaikkan target throughput dengan menambah pelepasan bahan baru saat stasiun bottleneck sudah penuh.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh variabilitas waktu proses dan kedatangan (persamaan Kingman)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa waktu tunggu melonjak eksponensial saat utilisasi mendekati $100\%$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa waktu tunggu melonjak eksponensial saat utilisasi mendekati $100\%$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh variabilitas waktu proses dan kedatangan (persamaan Kingman).</li><li>Alur verifikasi teknis: Hitung koefisien variasi waktu proses $c_s = \sigma_s / t_e$; kemudian Bandingkan lonjakan antrean bila $u$ naik dari $80\%$ ke $95\%$.</li><li>Titik kendali utama: memaksa mesin bekerja di atas utilisasi $90\%$ memicu antrean tak terkendali.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi Kingman menunjukkan bahwa waktu antre ($CT_q$) sebanding dengan faktor utilisasi $u/(1-u)$ dan variabilitas ($c_a^2 + c_s^2$); memaksa mesin bekerja di atas utilisasi $90\%$ memicu antrean tak terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung koefisien variasi waktu proses $c_s = \sigma_s / t_e$; 2. Evaluasi tingkat utilisasi stasiun kerja $u$; 3. Bandingkan lonjakan antrean bila $u$ naik dari $80\%$ ke $95\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan faktor utilisasi $u/(1-u)$ pada $u = 0{,}80$ dengan $u = 0{,}95$ untuk variabilitas sama. <em>Kunci singkat:</em> Pada $u = 0{,}80$, faktornya $0{,}80/0{,}20 = 4$; pada $u = 0{,}95$, faktornya $0{,}95/0{,}05 = 19$ ($4{,}75$ kali lebih lama mengantre). <em>Latihan:</em> Hitung faktor tersebut untuk $u = 0{,}90$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada intuisi hukum antrean Kingman tanpa menurunkan proses Markov.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Penerapan Hukum Little ($WIP = TH \times CT$) di lantai produksi</em> dengan penerapan di <em>Pengukuran waktu efektif mesin akibat breakdown dan perbaikan</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menargetkan utilisasi $100\%$ di setiap mesin bervariabilitas tinggi sehingga waktu tunggu meledak.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran waktu efektif mesin akibat breakdown dan perbaikan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memasukkan ketersediaan aktual mesin ($A$) ke dalam perhitungan waktu proses rata-rata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan ketersediaan aktual mesin ($A$) ke dalam perhitungan waktu proses rata-rata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran waktu efektif mesin akibat breakdown dan perbaikan.</li><li>Alur verifikasi teknis: Catat rata-rata waktu antar-kerusakan ($MTTF$) dan rata-rata waktu perbaikan ($MTTR$); kemudian Hitung waktu siklus efektif $t_e$ untuk perencanaan kapasitas.</li><li>Titik kendali utama: lebih buruk lagi, kerusakan panjang sangat meningkatkan variabilitas sistem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerusakan acak memperpanjang waktu proses efektif menjadi $t_e = t_0 / A$, di mana $A = MTTF / (MTTF + MTTR)$; lebih buruk lagi, kerusakan panjang sangat meningkatkan variabilitas sistem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat rata-rata waktu antar-kerusakan ($MTTF$) dan rata-rata waktu perbaikan ($MTTR$); 2. Hitung ketersediaan $A$; 3. Hitung waktu siklus efektif $t_e$ untuk perencanaan kapasitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin stamping memiliki $MTTF = 18\text{ jam}$, $MTTR = 2\text{ jam}$, dan waktu proses nominal $t_0 = 60\text{ s/unit}$. Hitung $A$ dan waktu proses efektif $t_e$. <em>Kunci singkat:</em> $A = 18/20 = 0{,}90$; $t_e = 60 / 0{,}90 \approx 66{,}7\text{ s/unit}$. <em>Latihan:</em> Berapa $t_e$ jika $MTTR$ dipangkas menjadi $1\text{ jam}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dampak downtime ke kapasitas alir tanpa membahas diagram Weibull keandalan.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengaruh variabilitas waktu proses dan kedatangan (persamaan Kingman)</em> agar siap dipakai pada analisis <em>Hukum Batching: dampak ukuran lot terhadap waktu alir</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan waktu proses ideal $t_0$ untuk berjanji jadwal kirim tanpa memperhitungkan tingkat kerusakan mesin.</p>

  </details>

  <details>
  <summary><h3>D. Hukum Batching: dampak ukuran lot terhadap waktu alir</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyeimbangkan efisiensi setelan mesin dengan penumpukan tunggu di dalam lot besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan efisiensi setelan mesin dengan penumpukan tunggu di dalam lot besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Hukum Batching: dampak ukuran lot terhadap waktu alir.</li><li>Alur verifikasi teknis: Hitung waktu tunggu di dalam lot proporsional terhadap ukuran batch $Q$; kemudian Pilih ukuran lot optimal.</li><li>Langkah penentuan akhir: Pilih ukuran lot optimal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lot sangat besar memang mengurangi frekuensi ganti alat, namun memaksa setiap komponen menunggu ratusan komponen lain dalam lot yang sama selesai sebelum bergerak ke stasiun berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu tunggu di dalam lot proporsional terhadap ukuran batch $Q$; 2. Evaluasi apakah pengiriman antar-stasiun dapat memakai transfer batch lebih kecil dari process batch; 3. Pilih ukuran lot optimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stasiun memerlukan $2\text{ menit/pcs}$. Jika memakai process batch $Q = 100\text{ pcs}$ tanpa transfer parsial, berapa menit komponen pertama harus menunggu sebelum seluruh lot pindah? <em>Kunci singkat:</em> $(100 - 1) \times 2 = 198\text{ menit}$ ($3{,}3\text{ jam}$). <em>Latihan:</em> Berapa waktu tunggu bila dipindah per $20\text{ pcs}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas interaksi batch terhadap antrean tanpa menurunkan rumus EOQ biaya simpan kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran waktu efektif mesin akibat breakdown dan perbaikan</em> utuh, parameter di sini diteruskan ke <em>Pemisahan pemulihan antara buffer waktu, buffer kapasitas, dan buffer stok</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan ukuran lot raksasa hanya demi mengejar sedikit pengurangan setup tanpa menghitung biaya keterlambatan.</p>

  </details>

  <details>
  <summary><h3>E. Pemisahan pemulihan antara buffer waktu, buffer kapasitas, dan buffer stok</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih jenis penyangga paling murah untuk meredam variabilitas produksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis penyangga paling murah untuk meredam variabilitas produksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemisahan pemulihan antara buffer waktu, buffer kapasitas, dan buffer stok.</li><li>Alur verifikasi teknis: Identifikasi sumber variabilitas terbesar (pasokan, kerusakan mesin, atau fluktuasi order); kemudian Turunkan ukuran buffer seiring turunnya variabilitas.</li><li>Titik kendali utama: pabrik cerdas memilih peredam yang paling ekonomis dan terkendali.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Factory Physics menyatakan variabilitas selalu dibayar dengan kombinasi persediaan (WIP), kapasitas cadangan, atau waktu tunggu; pabrik cerdas memilih peredam yang paling ekonomis dan terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sumber variabilitas terbesar (pasokan, kerusakan mesin, atau fluktuasi order); 2. Pilih jenis buffer utama (stok siap untuk make-to-stock atau kapasitas/waktu untuk make-to-order); 3. Turunkan ukuran buffer seiring turunnya variabilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika waktu tunggu bervariasi $\pm 2\text{ hari}$ dengan permintaan $50\text{ unit/hari}$, berapa stok penyangga yang harus ditahan bila tidak ada kapasitas cadangan? <em>Kunci singkat:</em> Minimal $2 \times 50 = 100\text{ unit}$ tambahan. <em>Latihan:</em> Berapa stok penyangga yang bisa dipangkas jika pemasok menstabilkan deviasi menjadi $\pm 0{,}5\text{ hari}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis konsep penyangga variabilitas tanpa membahas pemodelan finansial rantai pasok global.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Hukum Batching: dampak ukuran lot terhadap waktu alir</em> dan mendasari keputusan pada <em>Menyusun Current-State Value Stream Map dari lantai pabrik</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus seluruh stok dan kapasitas cadangan sekaligus sebelum akar variabilitas proses berhasil dikurangi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Value Stream Mapping (VSM) dan Eliminasi Pemborosan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Value Stream Mapping (VSM) dan Eliminasi Pemborosan melalui rangkaian materi: Menyusun Current-State Value Stream Map dari lantai pabrik, Identifikasi tujuh pemborosan (TIMWOOD) pada studi kasus baja, Perancangan Future-State Map dan identifikasi kaizen burst, Penerapan 5S di area press, las, dan gudang barang jadi, Penilaian dampak finansial proyek lean dan kaizen.</p>

  <details>
  <summary><h3>A. Menyusun Current-State Value Stream Map dari lantai pabrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan aliran material dan aliran informasi secara visual beserta garis waktu nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan aliran material dan aliran informasi secara visual beserta garis waktu nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Menyusun Current-State Value Stream Map dari lantai pabrik.</li><li>Alur verifikasi teknis: Jalan menyusuri proses dari hilir ke hulu (door-to-door); kemudian Jumlahkan total lead time dan bandingkan dengan total waktu nilai tambah.</li><li>Langkah penentuan akhir: Jumlahkan total lead time dan bandingkan dengan total waktu nilai tambah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>VSM menangkap kondisi saat ini mulai pemasok hingga pelanggan, menampilkan waktu nilai tambah (process time) di bawah garis dan waktu tunggu tidak bernilai tambah (lead time) di atas garis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalan menyusuri proses dari hilir ke hulu (door-to-door); 2. Catat data CT, C/O, uptime, dan jumlah WIP fisik tiap stasiun; 3. Jumlahkan total lead time dan bandingkan dengan total waktu nilai tambah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil VSM menunjukkan total waktu proses nilai tambah $18\text{ menit}$ sedangkan total lead time di dalam pabrik $9\text{ hari}$ ($4.320\text{ menit}$ efektif pada $8\text{ jam/hari}$). Hitung efisiensi aliran nilai (PCE). <em>Kunci singkat:</em> $PCE = 18 / 4320 \approx 0{,}42\%$. <em>Latihan:</em> Hitung PCE bila lead time dipangkas menjadi $3\text{ hari}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada penyusunan peta VSM pabrik tunggal tanpa membahas pemetaan logistik eksternal multi-negara.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pemisahan pemulihan antara buffer waktu, buffer kapasitas, dan buffer stok</em>, uraian ini membuka jalan menuju <em>Identifikasi tujuh pemborosan (TIMWOOD) pada studi kasus baja</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar VSM dari ruang rapat berdasarkan perkiraan manajemen tanpa menghitung tumpukan WIP aktual di lantai.</p>

  </details>

  <details>
  <summary><h3>B. Identifikasi tujuh pemborosan (TIMWOOD) pada studi kasus baja</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali bentuk pemborosan konkret di sepanjang alur coil hingga pengiriman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk pemborosan konkret di sepanjang alur coil hingga pengiriman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Identifikasi tujuh pemborosan (TIMWOOD) pada studi kasus baja.</li><li>Alur verifikasi teknis: Amati tiap stasiun selama minimal $15$ siklus kerja; kemudian Beri skor prioritas berdasarkan dampak biaya dan waktu.</li><li>Langkah penentuan akhir: Beri skor prioritas berdasarkan dampak biaya dan waktu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh pemborosan nyata meliputi transportasi coil berjarak jauh, inventori WIP menumpuk, gerakan operator membungkuk, menunggu crane, produksi berlebih batch besar, proses ulang geram, dan cacat penyok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati tiap stasiun selama minimal $15$ siklus kerja; 2. Kelompokkan aktivitas ke nilai tambah, tidak bernilai tambah tetapi wajib, dan murni pemborosan; 3. Beri skor prioritas berdasarkan dampak biaya dan waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua operator menghabiskan $12\text{ menit/jam}$ masing-masing untuk mencari wadah kosong. Berapa persen waktu kerja shift yang terbuang akibat pemborosan tersebut? <em>Kunci singkat:</em> $12 / 60 = 20\%$ (setara $2{,}8\text{ jam-orang/shift}$ untuk $2$ orang pada shift $7\text{ jam}$). <em>Latihan:</em> Hitung jam-orang terbuang dalam $1$ bulan ($50$ shift).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada pengenalan pemborosan operasional tanpa membahas filosofi budaya manajemen Jepang.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Menyusun Current-State Value Stream Map dari lantai pabrik</em> dengan penerapan di <em>Perancangan Future-State Map dan identifikasi kaizen burst</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membeli mesin otomasi mahal untuk mempercepat proses yang sebenarnya penuh pemborosan transportasi.</p>

  </details>

  <details>
  <summary><h3>C. Perancangan Future-State Map dan identifikasi kaizen burst</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun peta masa depan ideal dengan menghubungkan aliran kontinu dan supermarket.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta masa depan ideal dengan menghubungkan aliran kontinu dan supermarket.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perancangan Future-State Map dan identifikasi kaizen burst.</li><li>Alur verifikasi teknis: Tentukan satu stasiun pacemaker sebagai titik penjadwalan utama; kemudian Tandai target pengurangan lead time dan WIP pada tiap kaizen burst.</li><li>Langkah penentuan akhir: Tandai target pengurangan lead time dan WIP pada tiap kaizen burst.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Future-state VSM menggabungkan stasiun yang memungkinkan menjadi sel aliran kontinu, memakai supermarket kanban di titik pemisah (pacemaker), dan menandai proyek perbaikan dengan simbol ledakan kaizen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan satu stasiun pacemaker sebagai titik penjadwalan utama; 2. Ganti penjadwalan push terpisah dengan sinyal pull di hulu pacemaker; 3. Tandai target pengurangan lead time dan WIP pada tiap kaizen burst.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Future-state VSM menargetkan WIP turun dari $1.200$ menjadi $400$ unit pada throughput $200\text{ unit/hari}$. Berapa hari pengurangan lead time yang dicapai? <em>Kunci singkat:</em> Lead time turun dari $6\text{ hari}$ menjadi $2\text{ hari}$ (hemat $4\text{ hari}$). <em>Latihan:</em> Hitung penghematan modal kerja bila biaya per unit Rp 50.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perancangan target aliran makro tanpa menguraikan detail teknis tiap proyek kaizen.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Identifikasi tujuh pemborosan (TIMWOOD) pada studi kasus baja</em> agar siap dipakai pada analisis <em>Penerapan 5S di area press, las, dan gudang barang jadi</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengimplementasikan semua ide perubahan besar sekaligus dalam satu minggu tanpa tahapan terukur.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan 5S di area press, las, dan gudang barang jadi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga kerapian dan visibilitas lantai kerja sebagai fondasi disiplin operasional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga kerapian dan visibilitas lantai kerja sebagai fondasi disiplin operasional.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penerapan 5S di area press, las, dan gudang barang jadi.</li><li>Alur verifikasi teknis: Pisahkan barang yang dipakai dan tidak dipakai (red tag); kemudian Lakukan audit singkat 5S berbasis skor tiap akhir minggu.</li><li>Langkah penentuan akhir: Lakukan audit singkat 5S berbasis skor tiap akhir minggu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkas (Seiri), Rapi (Seiton), Resik (Seiso), Rawat (Seiketsu), dan Rajin (Shitsuke) memangkas waktu pencarian alat, memperjelas kebocoran oli sejak dini, serta mengurangi risiko kecelakaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan barang yang dipakai dan tidak dipakai (red tag); 2. Buat papan bayangan (shadow board) untuk perkakas standar; 3. Lakukan audit singkat 5S berbasis skor tiap akhir minggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu pencarian kunci setel die turun dari $8\text{ menit}$ menjadi $1\text{ menit}$ per pergantian ($4$ pergantian/hari). Berapa jam yang dihemat dalam $250$ hari kerja? <em>Kunci singkat:</em> $4 \times 7 \times 250 = 7.000\text{ menit} \approx 116{,}7\text{ jam/tahun}$. <em>Latihan:</em> Jika nilai waktu mesin Rp 300.000/jam, berapa penghematan tahunannya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengulas aplikasi 5S praktis tanpa membahas program penghargaan SDM tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Perancangan Future-State Map dan identifikasi kaizen burst</em> utuh, parameter di sini diteruskan ke <em>Penilaian dampak finansial proyek lean dan kaizen</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 5S sekadar kegiatan bersih-bersih sekali setahun menjelang kunjungan audit pelanggan.</p>

  </details>

  <details>
  <summary><h3>E. Penilaian dampak finansial proyek lean dan kaizen</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerjemahkan pengurangan jam kerja, ruang, dan stok menjadi angka rupiah yang terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan pengurangan jam kerja, ruang, dan stok menjadi angka rupiah yang terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penilaian dampak finansial proyek lean dan kaizen.</li><li>Alur verifikasi teknis: Hitung penghematan bahan baku/scrap dan energi langsung; kemudian Bandingkan total manfaat tahunan terhadap biaya pelaksanaan proyek.</li><li>Langkah penentuan akhir: Bandingkan total manfaat tahunan terhadap biaya pelaksanaan proyek.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Manajemen menilai proyek perbaikan bukan dari banyaknya rapat kaizen, melainkan dari pelepasan kas (working capital), penghematan lembur, pengurangan scrap, dan tambahan kapasitas siap jual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung penghematan bahan baku/scrap dan energi langsung; 2. Hitung pelepasan modal dari penurunan nilai WIP; 3. Bandingkan total manfaat tahunan terhadap biaya pelaksanaan proyek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek menurunkan scrap $1{,}5\text{ ton/bulan}$ (harga bersih baja Rp 12.000/kg) dengan biaya modifikasi die Rp 72 juta. Berapa bulan payback sederhananya? <em>Kunci singkat:</em> Manfaat $= 1.500 \times 12.000 = \text{Rp } 18\text{ juta/bulan}$; payback $= 72 / 18 = 4\text{ bulan}$. <em>Latihan:</em> Hitung total penghematan bersih pada tahun pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalkulasi kelayakan sederhana tanpa membahas NPV atau penyusutan pajak jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Penerapan 5S di area press, las, dan gudang barang jadi</em> dan mendasari keputusan pada <em>Gerbang mutu (quality gates) dari bahan masuk hingga pengiriman</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim penghematan tenaga kerja atas jam yang belum benar-benar dialihkan ke aktivitas produktif lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pengendalian Mutu Terintegrasi di Sepanjang Alur</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengendalian Mutu Terintegrasi di Sepanjang Alur melalui rangkaian materi: Gerbang mutu (quality gates) dari bahan masuk hingga pengiriman, Poka-yoke (anti-salah) pada jig las dan perakitan, Pengendalian proses statistik (SPC) pada dimensi kritis, Prosedur karantina, penandaan merah (red bin), dan disposisi produk cacat, Keterlacakan (traceability) mundur dari nomor palet kirim ke coil.</p>

  <details>
  <summary><h3>A. Gerbang mutu (quality gates) dari bahan masuk hingga pengiriman</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memasang titik pemeriksaan terstruktur agar cacat tidak pernah lolos ke stasiun hilir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasang titik pemeriksaan terstruktur agar cacat tidak pernah lolos ke stasiun hilir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Gerbang mutu (quality gates) dari bahan masuk hingga pengiriman.</li><li>Alur verifikasi teknis: Tetapkan tiga gerbang utama (masuk, dalam proses, akhir); kemudian Terapkan prinsip hentikan aliran saat cacat berulang muncul.</li><li>Langkah penentuan akhir: Terapkan prinsip hentikan aliran saat cacat berulang muncul.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya perbaikan cacat berlipat ganda setiap kali unit cacat berpindah ke tahap berikutnya: mendeteksi salah tebal pada coil jauh lebih murah dibanding membongkar rakitan tercat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan tiga gerbang utama (masuk, dalam proses, akhir); 2. Pasang instrumen ukur cepat (go/no-go gauge) di setiap gerbang; 3. Terapkan prinsip hentikan aliran saat cacat berulang muncul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan panel retak di stamping merugikan Rp 20.000/unit, sedangkan setelah pengelasan dan pengecatan merugikan Rp 120.000/unit. Jika $50$ cacat tertahan di gerbang awal, berapa biaya yang diselamatkan? <em>Kunci singkat:</em> $50 \times (120.000 - 20.000) = \text{Rp } 5\text{ juta}$. <em>Latihan:</em> Hitung rasio efisiensi biaya pencegahan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan titik kendali mutu aliran pabrik tanpa menguraikan teori Six Sigma DMAIC rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penilaian dampak finansial proyek lean dan kaizen</em>, uraian ini membuka jalan menuju <em>Poka-yoke (anti-salah) pada jig las dan perakitan</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan inspeksi akhir $100\%$ di dermaga kirim untuk menyaring cacat yang muncul sejak pemotongan awal.</p>

  </details>

  <details>
  <summary><h3>B. Poka-yoke (anti-salah) pada jig las dan perakitan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendesain fitur fisik atau sensor yang membuat kesalahan pasang mustahil terjadi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendesain fitur fisik atau sensor yang membuat kesalahan pasang mustahil terjadi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Poka-yoke (anti-salah) pada jig las dan perakitan.</li><li>Alur verifikasi teknis: Identifikasi kesalahan perakitan berulang (terbalik, tertukar, atau terlewat); kemudian Uji fungsi poka-yoke dengan sampel salah di tiap awal shift.</li><li>Langkah penentuan akhir: Uji fungsi poka-yoke dengan sampel salah di tiap awal shift.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pin asimetris pada jig las, sensor warna otomatis, dan pengait satu arah mencegah operator memasang braket terbalik tanpa perlu menambah beban pengawasan manual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kesalahan perakitan berulang (terbalik, tertukar, atau terlewat); 2. Pilih solusi desain mekanis fisik lebih dulu dibanding sensor elektronik mahal; 3. Uji fungsi poka-yoke dengan sampel salah di tiap awal shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum poka-yoke dipasang, terjadi $12$ salah pasang per bulan dengan biaya perbaikan Rp 150.000/kasus. Jika pemasangan pin asimetris berbiaya Rp 900.000, berapa lama balik modalnya? <em>Kunci singkat:</em> Hemat Rp 1,8 juta/bulan; balik modal $= 900.000 / 1.800.000 = 0{,}5\text{ bulan}$ ($2\text{ minggu}$). <em>Latihan:</em> Hitung penghematan bersih tahunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada penerapan alat anti-salah sederhana tanpa membahas sistem penglihatan komputer AI.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Gerbang mutu (quality gates) dari bahan masuk hingga pengiriman</em> dengan penerapan di <em>Pengendalian proses statistik (SPC) pada dimensi kritis</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti pin mekanis sederhana dengan daftar periksa kertas panjang yang tetap bisa terlewat saat terburu-buru.</p>

  </details>

  <details>
  <summary><h3>C. Pengendalian proses statistik (SPC) pada dimensi kritis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memantau pergeseran proses melalui peta kendali sebelum produk keluar dari batas toleransi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau pergeseran proses melalui peta kendali sebelum produk keluar dari batas toleransi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengendalian proses statistik (SPC) pada dimensi kritis.</li><li>Alur verifikasi teknis: Ambil sampel rutin $n = 4\text{ atau }5$ unit pada interval tetap; kemudian Selidiki segera jika ada tren naik terus atau titik di luar batas.</li><li>Langkah penentuan akhir: Selidiki segera jika ada tren naik terus atau titik di luar batas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grafik $\bar{X}-R$ memisahkan variasi acak alami dari variasi akibat penyebab khusus (seperti keausan die atau selip rol) sehingga penyetelan ulang dapat dilakukan tepat waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sampel rutin $n = 4\text{ atau }5$ unit pada interval tetap; 2. Plot rata-rata dan rentang terhadap batas kendali atas/bawah ($UCL/LCL$); 3. Selidiki segera jika ada tren naik terus atau titik di luar batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah dimensi target $50{,}0\text{ mm}$ ($USL = 50{,}5$, $LSL = 49{,}5$) memiliki rata-rata proses $\mu = 50{,}1\text{ mm}$ dan simpangan baku $\sigma = 0{,}10\text{ mm}$. Hitung $C_p$ dan $C_{pk}$. <em>Kunci singkat:</em> $C_p = (50{,}5-49{,}5)/(6 \times 0{,}10) \approx 1{,}67$; $C_{pk} = (50{,}5-50{,}1)/(3 \times 0{,}10) \approx 1{,}33$. <em>Latihan:</em> Berapa $C_{pk}$ bila rata-rata bergeser ke $50{,}25\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pada interpretasi metrik kapabilitas dasar tanpa menurunkan tabel konstanta faktor SPC.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Poka-yoke (anti-salah) pada jig las dan perakitan</em> agar siap dipakai pada analisis <em>Prosedur karantina, penandaan merah (red bin), dan disposisi produk cacat</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau apakah sampel lulus toleransi tanpa pernah memplot tren pergeseran menuju batas atas/bawah.</p>

  </details>

  <details>
  <summary><h3>D. Prosedur karantina, penandaan merah (red bin), dan disposisi produk cacat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah komponen tidak sesuai tercampur kembali ke aliran produksi normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah komponen tidak sesuai tercampur kembali ke aliran produksi normal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Prosedur karantina, penandaan merah (red bin), dan disposisi produk cacat.</li><li>Alur verifikasi teknis: Pindahkan segera unit cacat fisik ke wadah merah tertutup; kemudian Tinjau ulang kotak merah setiap akhir shift dalam rapat singkat.</li><li>Langkah penentuan akhir: Tinjau ulang kotak merah setiap akhir shift dalam rapat singkat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Area tahan (quarantine cage) yang terkunci dan tempat sampah merah berlabel memastikan seluruh unit cacat dicatat, dihitung, dianalisis akar penyebabnya, lalu diputuskan rework, scrap, atau konsesi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindahkan segera unit cacat fisik ke wadah merah tertutup; 2. Tempel label alasan cacat, tanggal, mesin, dan operator; 3. Tinjau ulang kotak merah setiap akhir shift dalam rapat singkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $15$ unit di kotak merah: $6$ dapat diperbaiki (rework) dengan biaya Rp 10.000/unit dan $9$ harus di-scrap (rugi Rp 50.000/unit). Berapa total biaya mutu buruk (COPQ) shift tersebut? <em>Kunci singkat:</em> $(6 \times 10.000) + (9 \times 50.000) = \text{Rp } 510.000$. <em>Latihan:</em> Hitung proyeksi COPQ bulanan untuk $50$ shift.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas alur isolasi produk cacat tanpa menguraikan manajemen klaim garansi purnajual.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengendalian proses statistik (SPC) pada dimensi kritis</em> utuh, parameter di sini diteruskan ke <em>Keterlacakan (traceability) mundur dari nomor palet kirim ke coil</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan unit yang diragukan tergeletak di meja kerja tanpa label hingga akhirnya ikut terkemas kirim.</p>

  </details>

  <details>
  <summary><h3>E. Keterlacakan (traceability) mundur dari nomor palet kirim ke coil</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memungkinkan penarikan terbatas yang akurat jika pelanggan menemukan cacat lot.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memungkinkan penarikan terbatas yang akurat jika pelanggan menemukan cacat lot.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Keterlacakan (traceability) mundur dari nomor palet kirim ke coil.</li><li>Alur verifikasi teknis: Wajibkan pencatatan nomor coil pada tiket kerja stamping; kemudian Lakukan uji simulasi pelacakan (mock recall) berkala.</li><li>Langkah penentuan akhir: Lakukan uji simulasi pelacakan (mock recall) berkala.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencatat tautan antara ID palet kirim, batch las/stamping, dan nomor heat coil MTC memastikan jika suatu lot baja bermasalah, hanya produk terdampak yang ditahan tanpa menyita seluruh stok gudang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Wajibkan pencatatan nomor coil pada tiket kerja stamping; 2. Pindahkan referensi lot ke kartu rak sub-rakitan dan palet akhir; 3. Lakukan uji simulasi pelacakan (mock recall) berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelanggan melaporkan cacat pada palet akhir P-912. Jika $1$ coil menghasilkan $4$ palet kirim dan total gudang memuat $80$ palet, berapa persen stok yang perlu diisolasi bila pelacakan utuh? <em>Kunci singkat:</em> Hanya $4 / 80 = 5\%$ (menghemat biaya sortir atas $95\%$ stok lainnya). <em>Latihan:</em> Berapa lama target pelacakan balik ideal pada audit mutu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas disiplin hubungan ID batch tanpa membahas teknologi database blockchain.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Prosedur karantina, penandaan merah (red bin), dan disposisi produk cacat</em> dan mendasari keputusan pada <em>Tingkat otomasi yang tepat: prinsip USA (Understand, Simplify, Automate)</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur dua coil berbeda ke dalam satu palet blank tanpa mencatat pergantian nomor lot.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Otomasi, Sensor Lantai Pabrik, dan Integrasi MES</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Otomasi, Sensor Lantai Pabrik, dan Integrasi MES melalui rangkaian materi: Tingkat otomasi yang tepat: prinsip USA (Understand, Simplify, Automate), Akuisisi data otomatis: counter stroke, sensor fotoelektrik, dan RFID, Fungsi inti Manufacturing Execution System (MES) di lantai pabrik, Papan Andon dan sistem respon cepat (tier escalation), Keamanan siber dasar dan cadangan operasi manual saat jaringan putus.</p>

  <details>
  <summary><h3>A. Tingkat otomasi yang tepat: prinsip USA (Understand, Simplify, Automate)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghindari otomasi mahal terhadap proses yang masih rumit dan tidak stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari otomasi mahal terhadap proses yang masih rumit dan tidak stabil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Tingkat otomasi yang tepat: prinsip USA (Understand, Simplify, Automate).</li><li>Alur verifikasi teknis: Dokumentasikan alur kerja manual dan akar penyebab cacat saat ini; kemudian Pilih otomasi yang memberi waktu balik modal paling realistis.</li><li>Langkah penentuan akhir: Pilih otomasi yang memberi waktu balik modal paling realistis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sesuai prinsip Groover, pabrik wajib memahami alur (Understand), menyederhanakan operasi dan memangkas pemborosan (Simplify), baru mengotomasi bagian berulang bernilai tambah (Automate).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dokumentasikan alur kerja manual dan akar penyebab cacat saat ini; 2. Hilangkan gerakan tak perlu dan bakukan perkakas; 3. Pilih otomasi yang memberi waktu balik modal paling realistis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Otomasi pengumpan robot berbiaya Rp 600 juta mampu memangkas $1$ operator (biaya Rp 10 juta/bulan) dan menekan cacat Rp 5 juta/bulan. Berapa payback period-nya? <em>Kunci singkat:</em> Penghematan Rp 15 juta/bulan; payback $= 600 / 15 = 40\text{ bulan}$ ($3{,}33\text{ tahun}$). <em>Latihan:</em> Berapa payback bila volume naik sehingga penghematan cacat menjadi Rp 10 juta/bulan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengulas prinsip strategi otomasi tanpa membahas desain kinematika lengan robot.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Keterlacakan (traceability) mundur dari nomor palet kirim ke coil</em>, uraian ini membuka jalan menuju <em>Akuisisi data otomatis: counter stroke, sensor fotoelektrik, dan RFID</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasang robot mahal di stasiun yang tata letaknya masih berantakan sehingga downtime malah naik.</p>

  </details>

  <details>
  <summary><h3>B. Akuisisi data otomatis: counter stroke, sensor fotoelektrik, dan RFID</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengumpulkan data output, status jalan, dan berhenti mesin tanpa pencatatan kertas manual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengumpulkan data output, status jalan, dan berhenti mesin tanpa pencatatan kertas manual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Akuisisi data otomatis: counter stroke, sensor fotoelektrik, dan RFID.</li><li>Alur verifikasi teknis: Pilih sensor tahan oli, debu, dan getaran untuk lingkungan stamping; kemudian Uji kesesuaian jumlah hitungan sensor dengan penghitungan fisik selama satu shift.</li><li>Langkah penentuan akhir: Uji kesesuaian jumlah hitungan sensor dengan penghitungan fisik selama satu shift.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor sederhana pada press atau konveyor menghitung setiap produk lewat secara akurat dan real-time, meminimalkan kesalahan entri manual serta menyediakan data OEE yang dapat dipercaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih sensor tahan oli, debu, dan getaran untuk lingkungan stamping; 2. Hubungkan sinyal digital ke modul PLC/gateway; 3. Uji kesesuaian jumlah hitungan sensor dengan penghitungan fisik selama satu shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik mencatat selisih rata-rata $4\%$ antara hitungan kertas ($1.000$ pcs) dan sensor otomatis ($960$ pcs). Berapa potensi salah rencana pengiriman jika memakai data kertas selama $1$ minggu ($10$ shift)? <em>Kunci singkat:</em> Defisit $10 \times 40 = 400$ unit yang sebenarnya belum ada. <em>Latihan:</em> Mengapa sensor perlu fitur debounce waktu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aplikasi akuisisi sinyal dasar tanpa menguraikan pengkabelan rangkaian PLC rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Tingkat otomasi yang tepat: prinsip USA (Understand, Simplify, Automate)</em> dengan penerapan di <em>Fungsi inti Manufacturing Execution System (MES) di lantai pabrik</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang sensor fotoelektrik polos langsung menghadap kilatan las tanpa pelindung cahaya pengganggu.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi inti Manufacturing Execution System (MES) di lantai pabrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjembatani rencana mingguan ERP dengan eksekusi detik-per-detik di mesin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjembatani rencana mingguan ERP dengan eksekusi detik-per-detik di mesin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Fungsi inti Manufacturing Execution System (MES) di lantai pabrik.</li><li>Alur verifikasi teknis: Integrasikan jadwal rilis ERP ke antrean layar terminal tiap stasiun; kemudian Evaluasi laporan Pareto downtime pada rapat pagi.</li><li>Langkah penentuan akhir: Evaluasi laporan Pareto downtime pada rapat pagi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MES mengelola perintah kerja digital, memantau status mesin (jalan, mati, ganti alat), merekam kode alasan downtime, dan menyediakan layar andon bagi tim pemeliharaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Integrasikan jadwal rilis ERP ke antrean layar terminal tiap stasiun; 2. Wajibkan operator memilih kode alasan downtime saat berhenti $>2\text{ menit}$; 3. Evaluasi laporan Pareto downtime pada rapat pagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam $1$ minggu, MES mencatat $600\text{ menit}$ downtime: $300\text{ menit}$ ganti die, $180\text{ menit}$ tunggu coil, $120\text{ menit}$ kerusakan sensor. Berapa persen pangsa kerugian akibat tunggu coil? <em>Kunci singkat:</em> $180 / 600 = 30\%$. <em>Latihan:</em> Jika tunggu coil dihilangkan seluruhnya, berapa menit kapasitas kembali?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fungsionalitas operasional MES tanpa membahas arsitektur cloud atau protokol OPC-UA.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Akuisisi data otomatis: counter stroke, sensor fotoelektrik, dan RFID</em> agar siap dipakai pada analisis <em>Papan Andon dan sistem respon cepat (tier escalation)</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kode downtime terlalu umum (seperti 'lain-lain') sehingga tidak pernah berguna untuk analisis akar masalah.</p>

  </details>

  <details>
  <summary><h3>D. Papan Andon dan sistem respon cepat (tier escalation)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menampilkan status abnormal secara visual agar tim pendukung bergerak dalam hitungan detik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menampilkan status abnormal secara visual agar tim pendukung bergerak dalam hitungan detik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Papan Andon dan sistem respon cepat (tier escalation).</li><li>Alur verifikasi teknis: Pasang tombol andon mudah dijangkau pada tiap sel; kemudian Rekam frekuensi tarikan andon untuk perbaikan permanen.</li><li>Langkah penentuan akhir: Rekam frekuensi tarikan andon untuk perbaikan permanen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lampu andon hijau (normal), kuning (perlu bantuan/stok habis), dan merah (berhenti darurat) memastikan masalah diselesaikan sebelum menjalar menjadi keterlambatan pengiriman besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang tombol andon mudah dijangkau pada tiap sel; 2. Tetapkan batas waktu respon (misal leader $2\text{ menit}$, maintenance $5\text{ menit}$); 3. Rekam frekuensi tarikan andon untuk perbaikan permanen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata waktu respon perbaikan turun dari $15\text{ menit}$ menjadi $4\text{ menit}$ untuk $5$ kejadian gangguan per hari. Berapa menit waktu produksi diselamatkan per hari? <em>Kunci singkat:</em> $5 \times (15 - 4) = 55\text{ menit/hari}$. <em>Latihan:</em> Berapa jam produksi diselamatkan selama $250$ hari kerja?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas logika eskalasi visual lantai pabrik tanpa membahas instalasi kelistrikan sirine.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Fungsi inti Manufacturing Execution System (MES) di lantai pabrik</em> utuh, parameter di sini diteruskan ke <em>Keamanan siber dasar dan cadangan operasi manual saat jaringan putus</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghukum operator yang menekan tombol kuning sehingga masalah kecil disembunyikan hingga meledak menjadi rusak berat.</p>

  </details>

  <details>
  <summary><h3>E. Keamanan siber dasar dan cadangan operasi manual saat jaringan putus</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga kelangsungan produksi ketika koneksi ERP/MES mengalami gangguan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga kelangsungan produksi ketika koneksi ERP/MES mengalami gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Keamanan siber dasar dan cadangan operasi manual saat jaringan putus.</li><li>Alur verifikasi teknis: Pisahkan jaringan mesin (OT) dari jaringan internet kantor (IT); kemudian Lakukan uji cadangan data secara rutin.</li><li>Langkah penentuan akhir: Lakukan uji cadangan data secara rutin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lini produksi harus memiliki prosedur darurat berbasis tiket kertas standar dan cadangan data lokal (local buffer) sehingga mesin stamping tetap dapat beroperasi aman jika server pabrik sempat mati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan jaringan mesin (OT) dari jaringan internet kantor (IT); 2. Siapkan formulir kertas cadangan untuk pencatatan produksi dan lot saat sistem padam; 3. Lakukan uji cadangan data secara rutin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gangguan jaringan selama $2\text{ jam}$ menghentikan pabrik berkapasitas $100\text{ unit/jam}$ (margin Rp 20.000/unit). Berapa kehilangan margin bila tak ada prosedur manual? <em>Kunci singkat:</em> $2 \times 100 \times 20.000 = \text{Rp } 4\text{ juta}$. <em>Latihan:</em> Berapa kali lebih murah biaya cetak cadangan formulir dibanding risiko tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada ketahanan operasi lantai pabrik tanpa membahas audit penetration testing TI.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Papan Andon dan sistem respon cepat (tier escalation)</em> dan mendasari keputusan pada <em>Pilar Total Productive Maintenance (TPM) di lini manufaktur</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan langsung komputer kendali mesin press ke Wi-Fi publik kantor tanpa firewall pemisah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pemeliharaan Preventif, Prediktif, dan Suku Cadang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemeliharaan Preventif, Prediktif, dan Suku Cadang melalui rangkaian materi: Pilar Total Productive Maintenance (TPM) di lini manufaktur, Jadwal pemeliharaan preventif berbasis waktu vs berbasis pukulan, Pemantauan kondisi dasar (suhu, getaran, dan analisis oli), Klasifikasi suku cadang kritis (ABC-VED) dan batas stok minimum, Analisis akar masalah (5-Why) setelah kerusakan besar.</p>

  <details>
  <summary><h3>A. Pilar Total Productive Maintenance (TPM) di lini manufaktur</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu melibatkan operator dalam perawatan harian ringan untuk mencegah kerusakan dini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melibatkan operator dalam perawatan harian ringan untuk mencegah kerusakan dini.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pilar Total Productive Maintenance (TPM) di lini manufaktur.</li><li>Alur verifikasi teknis: Susun daftar periksa harian 5 menit untuk tiap mesin utama; kemudian Adakan rapat bulanan antara produksi dan maintenance.</li><li>Langkah penentuan akhir: Adakan rapat bulanan antara produksi dan maintenance.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TPM memadukan perawatan otonom oleh operator (pembersihan, pelumasan dasar, inspeksi baut) dengan perawatan terencana oleh teknisi guna mendekati target nol kerusakan dan nol kecelakaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun daftar periksa harian 5 menit untuk tiap mesin utama; 2. Latih operator mengenali suara, bau, dan getaran tidak normal; 3. Adakan rapat bulanan antara produksi dan maintenance.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inspeksi baut kendor selama $5\text{ menit/shift}$ mencegah $1$ kerusakan poros senilai downtime $4\text{ jam}$ per bulan ($50$ shift). Bandingkan waktu inspeksi vs waktu henti yang dicegah jika tiap shift dicek. <em>Kunci singkat:</em> Total inspeksi $= 250\text{ menit}$ ($4{,}17\text{ jam}$) dibanding risiko kerusakan besar dan biaya komponen mahal. <em>Latihan:</em> Kapan inspeksi dilakukan agar tidak memotong jam produksi efektif?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengulas praktik TPM di lini baja tanpa menguraikan teori keandalan komponen mekanik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Keamanan siber dasar dan cadangan operasi manual saat jaringan putus</em>, uraian ini membuka jalan menuju <em>Jadwal pemeliharaan preventif berbasis waktu vs berbasis pukulan</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan seluruh tanggung jawab kebersihan dan pemeriksaan level oli hanya kepada tim teknisi.</p>

  </details>

  <details>
  <summary><h3>B. Jadwal pemeliharaan preventif berbasis waktu vs berbasis pukulan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyelaraskan interval servis die dan press dengan intensitas pemakaian aktual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan interval servis die dan press dengan intensitas pemakaian aktual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Jadwal pemeliharaan preventif berbasis waktu vs berbasis pukulan.</li><li>Alur verifikasi teknis: Catat rata-rata umur komponen aus (pisau, pegas, filter oli); kemudian Lakukan servis saat slot akhir minggu agar tidak memotong shift produksi.</li><li>Langkah penentuan akhir: Lakukan servis saat slot akhir minggu agar tidak memotong shift produksi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peralatan dengan siklus bervariasi lebih tepat dirawat berdasarkan hitungan pukulan (stroke counter) atau jam jalan nyata dibanding jadwal kalender kaku yang dapat terlalu dini atau terlambat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat rata-rata umur komponen aus (pisau, pegas, filter oli); 2. Pasang ambang servis pada $80\text{–}85\%$ dari rata-rata umur gagal; 3. Lakukan servis saat slot akhir minggu agar tidak memotong shift produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pisau blanking bertahan rata-rata $50.000$ pukulan sebelum burrs tinggi. Dengan margin aman $80\%$, pada berapa pukulan penajaman ulang dijadwalkan? <em>Kunci singkat:</em> $0{,}80 \times 50.000 = 40.000$ pukulan. <em>Latihan:</em> Jika mesin berjalan $2.000$ pukulan/hari, setiap berapa hari servis dijadwalkan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penentuan interval servis praktis tanpa membahas pemodelan stokastik renewal.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pilar Total Productive Maintenance (TPM) di lini manufaktur</em> dengan penerapan di <em>Pemantauan kondisi dasar (suhu, getaran, dan analisis oli)</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu hingga pisau patah gompal di tengah produksi massal sebelum mengganti dan mengasah.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan kondisi dasar (suhu, getaran, dan analisis oli)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendeteksi tanda awal keausan bantalan atau kebocoran sebelum terjadi kegagalan total.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi tanda awal keausan bantalan atau kebocoran sebelum terjadi kegagalan total.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemantauan kondisi dasar (suhu, getaran, dan analisis oli).</li><li>Alur verifikasi teknis: Tetapkan titik ukur tetap dan nilai acuan dasar (baseline) saat mesin sehat; kemudian Jadwalkan perbaikan terencana saat pembacaan mulai melewati ambang waspada.</li><li>Langkah penentuan akhir: Jadwalkan perbaikan terencana saat pembacaan mulai melewati ambang waspada.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kamera termografi cepat mendeteksi koneksi panel listrik panas, sensor getaran memantau bantalan motor flywheel, dan cek kejernihan oli hidraulik mendeteksi kontaminasi air atau partikel logam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan titik ukur tetap dan nilai acuan dasar (baseline) saat mesin sehat; 2. Lakukan pemindaian rutin bulanan; 3. Jadwalkan perbaikan terencana saat pembacaan mulai melewati ambang waspada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suhu bantalan motor naik dari baseline $52^\circ\text{C}$ menjadi $78^\circ\text{C}$ (batas waspada $70^\circ\text{C}$). Berapa selisih kenaikan terhadap baseline dan ambang batas? <em>Kunci singkat:</em> Naik $+26^\circ\text{C}$ dari baseline dan $+8^\circ\text{C}$ di atas batas waspada (perlu inspeksi segera). <em>Latihan:</em> Sebutkan $2$ penyebab umum kenaikan suhu bantalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada inspeksi kondisi dasar tanpa membahas analisis spektrum FFT getaran lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Jadwal pemeliharaan preventif berbasis waktu vs berbasis pukulan</em> agar siap dipakai pada analisis <em>Klasifikasi suku cadang kritis (ABC-VED) dan batas stok minimum</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat angka suhu tinggi setiap bulan tanpa menetapkan aturan ambang peringatan yang memicu tindakan.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi suku cadang kritis (ABC-VED) dan batas stok minimum</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga ketersediaan suku cadang vital tanpa menumpuk modal pada baut murah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga ketersediaan suku cadang vital tanpa menumpuk modal pada baut murah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Klasifikasi suku cadang kritis (ABC-VED) dan batas stok minimum.</li><li>Alur verifikasi teknis: Kelompokkan suku cadang berdasarkan dampak penghentian lini (Vital vs Desirable); kemudian Tetapkan stok minimum minimal $1$ set untuk item Vital.</li><li>Langkah penentuan akhir: Tetapkan stok minimum minimal $1$ set untuk item Vital.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks VED (Vital, Essential, Desirable) dikombinasikan dengan nilai biaya ABC memastikan suku cadang vital berlead-time panjang (seperti segel khusus press atau PLC card) selalu tersedia di rak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan suku cadang berdasarkan dampak penghentian lini (Vital vs Desirable); 2. Cek waktu tunggu impor pemasok; 3. Tetapkan stok minimum minimal $1$ set untuk item Vital.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suku cadang vital berharga Rp 5 juta mencegah risiko downtime $5$ hari (rugi Rp 10 juta/hari). Berapa rasio potensi kerugian terhadap biaya simpan satu unit cadangan? <em>Kunci singkat:</em> Risiko Rp 50 juta dibanding modal Rp 5 juta (rasio $10:1$, wajib disimpan). <em>Latihan:</em> Kapan suku cadang Desirable cukup dibeli mendadak?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas klasifikasi persediaan pemeliharaan tanpa membahas model simulasi spare-parts multi-lokasi.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pemantauan kondisi dasar (suhu, getaran, dan analisis oli)</em> utuh, parameter di sini diteruskan ke <em>Analisis akar masalah (5-Why) setelah kerusakan besar</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran gudang spare part untuk menumpuk puluhan komponen murah sambil melupakan satu modul vital.</p>

  </details>

  <details>
  <summary><h3>E. Analisis akar masalah (5-Why) setelah kerusakan besar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah kerusakan serupa terulang kembali melalui perbaikan sistem, bukan tambal sulam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kerusakan serupa terulang kembali melalui perbaikan sistem, bukan tambal sulam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Analisis akar masalah (5-Why) setelah kerusakan besar.</li><li>Alur verifikasi teknis: Deskripsikan gejala kegagalan secara faktual di lokasi kejadian; kemudian Tetapkan penanggung jawab dan tenggat tindakan korektif.</li><li>Langkah penentuan akhir: Tetapkan penanggung jawab dan tenggat tindakan korektif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode 5-Why menggali rangkaian sebab-akibat dari gejala fisik mesin (misal sekring putus) hingga penyebab sistemik (misal jadwal pembersihan filter pendingin terlewat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Deskripsikan gejala kegagalan secara faktual di lokasi kejadian; 2. Tanyakan 'mengapa' secara beruntun berbasis bukti hingga menemukan akar sistem; 3. Tetapkan penanggung jawab dan tenggat tindakan korektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu kerusakan berulang $3$ kali dalam sebulan menghabiskan rata-rata $90\text{ menit}$ per kejadian. Jika tindakan korektif permanen membutuhkan biaya perbaikan $1$ kali sebesar Rp 3 juta dibanding kerugian downtime Rp 2 juta/jam, apakah layak? <em>Kunci singkat:</em> Rugi bulanan $4{,}5 \times 2 = \text{Rp } 9\text{ juta/bulan}$ (sangat layak, payback $<2\text{ minggu}$). <em>Latihan:</em> Mengapa pernyataan 'operator lalai' tidak boleh menjadi jawaban akhir 5-Why?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada analisis 5-Why operasional tanpa menguraikan diagram pohon kesalahan FTA penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Klasifikasi suku cadang kritis (ABC-VED) dan batas stok minimum</em> dan mendasari keputusan pada <em>Prosedur terima dari lini akhir dan pembaruan stok otomatis</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup laporan gangguan begitu mesin kembali jalan tanpa memperbaiki penyebab mendasarnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Gudang Barang Jadi, Pengemasan, dan Kontrol Persediaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gudang Barang Jadi, Pengemasan, dan Kontrol Persediaan melalui rangkaian materi: Prosedur terima dari lini akhir dan pembaruan stok otomatis, Perancangan pengemasan ekspor/lokal, pelindung karat, dan label, Tata letak gudang barang jadi berdasarkan kecepatan putar (ABC), Penghitungan stok berkala (cycle counting) dan akurasi inventori, Penentuan strategi persediaan barang jadi: Make-to-Stock vs Make-to-Order.</p>

  <details>
  <summary><h3>A. Prosedur terima dari lini akhir dan pembaruan stok otomatis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan setiap unit jadi yang lolos inspeksi akhir langsung tercatat di sistem gudang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan setiap unit jadi yang lolos inspeksi akhir langsung tercatat di sistem gudang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Prosedur terima dari lini akhir dan pembaruan stok otomatis.</li><li>Alur verifikasi teknis: Verifikasi kesesuaian jumlah fisik dan label produk sebelum bungkus akhir; kemudian Cetak surat tanda terima internal bagi lini produksi.</li><li>Langkah penentuan akhir: Cetak surat tanda terima internal bagi lini produksi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memindai barcode palet saat keluar dari gerbang mutu akhir memindahkan status material dari WIP menjadi Barang Jadi (FGI) secara instan sehingga tim penjualan mengetahui ketersediaan kirim riil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi kesesuaian jumlah fisik dan label produk sebelum bungkus akhir; 2. Pindai barcode masuk ke lokasi rak spesifik di WMS; 3. Cetak surat tanda terima internal bagi lini produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $4$ palet masing-masing $50$ unit selesai namun $1$ palet lupa dipindai masuk, berapa persen selisih data sistem terhadap fisik? <em>Kunci singkat:</em> Sistem mencatat $150$ padahal fisik $200$ (selisih $25\%$). <em>Latihan:</em> Apa risiko langsung terhadap tim pemenuhan pesanan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas integrasi aliran barang ke gudang tanpa membahas pemrograman antarmuka barcode.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Analisis akar masalah (5-Why) setelah kerusakan besar</em>, uraian ini membuka jalan menuju <em>Perancangan pengemasan ekspor/lokal, pelindung karat, dan label</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk barang jadi di area sementara lorong sebelum dicatat sehingga stok sulit ditemukan saat jadwal muat.</p>

  </details>

  <details>
  <summary><h3>B. Perancangan pengemasan ekspor/lokal, pelindung karat, dan label</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu melindungi panel baja jadi dari korosi, lembap, dan benturan selama pengiriman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melindungi panel baja jadi dari korosi, lembap, dan benturan selama pengiriman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perancangan pengemasan ekspor/lokal, pelindung karat, dan label.</li><li>Alur verifikasi teknis: Hitung beban tumpukan maksimum peti atau rak kayu; kemudian Tempelkan label pengiriman pada minimal dua sisi peti yang mudah terlihat.</li><li>Langkah penentuan akhir: Tempelkan label pengiriman pada minimal dua sisi peti yang mudah terlihat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen baja untuk perjalanan jauh memerlukan pembungkus VCI (vapor corrosion inhibitor), bantalan sudut karton/busa, pengikatan strapping PET kuat, serta label tahan air berisi kode tujuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung beban tumpukan maksimum peti atau rak kayu; 2. Masukkan kantong pengering (desiccant) bila jalur pengiriman lembap atau laut; 3. Tempelkan label pengiriman pada minimal dua sisi peti yang mudah terlihat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap peti memuat $40$ panel seberat $2{,}5\text{ kg}$ ditambah berat peti kayu $20\text{ kg}$. Berapa berat kotor (gross weight) $1$ peti dan $10$ peti? <em>Kunci singkat:</em> $1$ peti $= 100 + 20 = 120\text{ kg}$; $10$ peti $= 1.200\text{ kg}$. <em>Latihan:</em> Berapa total berat bersih (net weight) muatan tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengemasan fungsional manufaktur tanpa membahas regulasi fumigasi kayu internasional ISPM 15.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prosedur terima dari lini akhir dan pembaruan stok otomatis</em> dengan penerapan di <em>Tata letak gudang barang jadi berdasarkan kecepatan putar (ABC)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengemas panel baja lembap langsung ke dalam plastik rapat tanpa pengering sehingga berkarat saat tiba di pelanggan.</p>

  </details>

  <details>
  <summary><h3>C. Tata letak gudang barang jadi berdasarkan kecepatan putar (ABC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menempatkan produk paling sering dikirim sedekat mungkin dengan dermaga muat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan produk paling sering dikirim sedekat mungkin dengan dermaga muat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Tata letak gudang barang jadi berdasarkan kecepatan putar (ABC).</li><li>Alur verifikasi teknis: Urutkan seluruh SKU berdasarkan frekuensi pengiriman bulanan; kemudian Alokasikan rak depan dekat dock untuk kelas A dan rak atas/belakang untuk kelas C.</li><li>Langkah penentuan akhir: Alokasikan rak depan dekat dock untuk kelas A dan rak atas/belakang untuk kelas C.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk kelas A ($70\text{–}80\%$ volume pengiriman) diletakkan di barisan depan dekat pintu keluar guna memangkas jarak dan waktu pemuatan truk dibandingkan produk lambat kelas C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan seluruh SKU berdasarkan frekuensi pengiriman bulanan; 2. Kelompokkan ke kelas A, B, dan C; 3. Alokasikan rak depan dekat dock untuk kelas A dan rak atas/belakang untuk kelas C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemindahan SKU kelas A menghemat jarak tempuh forklift $40\text{ m/trip}$ pada $50\text{ trip/hari}$. Berapa kilometer penghematan jarak per tahun ($250$ hari kerja)? <em>Kunci singkat:</em> $40 \times 50 \times 250 = 500.000\text{ m} = 500\text{ km/tahun}$. <em>Latihan:</em> Hitung penghematan waktu bila kecepatan rata-rata forklift $5\text{ km/jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada zonasi penyimpanan gudang jadi tanpa membahas sistem AS/RS bertingkat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Perancangan pengemasan ekspor/lokal, pelindung karat, dan label</em> agar siap dipakai pada analisis <em>Penghitungan stok berkala (cycle counting) dan akurasi inventori</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh produk cepat laku di sudut paling belakang gudang sehingga waktu muat truk membengkak.</p>

  </details>

  <details>
  <summary><h3>D. Penghitungan stok berkala (cycle counting) dan akurasi inventori</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga ketepatan data stok tanpa menghentikan operasi pabrik untuk stock opname tahunan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga ketepatan data stok tanpa menghentikan operasi pabrik untuk stock opname tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penghitungan stok berkala (cycle counting) dan akurasi inventori.</li><li>Alur verifikasi teknis: Tetapkan jadwal hitung rutin sesuai kelas ABC; kemudian Selidiki dan koreksi penyebab selisih sebelum menyesuaikan saldo.</li><li>Langkah penentuan akhir: Selidiki dan koreksi penyebab selisih sebelum menyesuaikan saldo.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cycle counting menghitung sebagian kecil lokasi secara bergilir tiap minggu: item kelas A dihitung lebih sering (bulanan), kelas B tiap kuartal, dan kelas C tiap semester.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan jadwal hitung rutin sesuai kelas ABC; 2. Lakukan hitung fisik buta (blind count) tanpa menunjukkan angka sistem kepada penghitung; 3. Selidiki dan koreksi penyebab selisih sebelum menyesuaikan saldo.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $200$ lokasi rak yang dihitung dalam sebulan, $194$ lokasi cocok tepat dengan sistem. Berapa persen akurasi lokasi inventori (IRA)? <em>Kunci singkat:</em> $194 / 200 = 97{,}0\%$. <em>Latihan:</em> Berapa lokasi maksimum yang boleh meleset bila target IRA $99\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas disiplin penghitungan gudang tanpa membahas prosedur audit akuntansi eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Tata letak gudang barang jadi berdasarkan kecepatan putar (ABC)</em> utuh, parameter di sini diteruskan ke <em>Penentuan strategi persediaan barang jadi: Make-to-Stock vs Make-to-Order</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengubah angka stok di komputer untuk menutupi selisih tanpa mencari tahu penyebab hilangnya barang.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan strategi persediaan barang jadi: Make-to-Stock vs Make-to-Order</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih titik pemisah (decoupling point) yang paling pas untuk profil permintaan pelanggan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik pemisah (decoupling point) yang paling pas untuk profil permintaan pelanggan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penentuan strategi persediaan barang jadi: Make-to-Stock vs Make-to-Order.</li><li>Alur verifikasi teknis: Bandingkan waktu tunggu yang bersedia diterima pelanggan dengan total lead time produksi pabrik; kemudian Tentukan batas decoupling point yang meminimalkan risiko stok mati.</li><li>Titik kendali utama: sedangkan varian kustom mahal lebih aman memakai Make-to-Order atau Assemble-to-Order.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk standar dengan permintaan stabil cocok memakai Make-to-Stock agar pengiriman cepat; sedangkan varian kustom mahal lebih aman memakai Make-to-Order atau Assemble-to-Order.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan waktu tunggu yang bersedia diterima pelanggan dengan total lead time produksi pabrik; 2. Evaluasi variasi warna/dimensi pesanan; 3. Tentukan batas decoupling point yang meminimalkan risiko stok mati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lead time produksi $7\text{ hari}$, tetapi pelanggan menuntut kirim dalam $2\text{ hari}$. Apakah sistem dapat memakai Make-to-Order murni tanpa stok pengaman? <em>Kunci singkat:</em> Tidak; selisih $5\text{ hari}$ wajib ditutup melalui stok setengah jadi atau barang jadi (MTS/ATO). <em>Latihan:</em> Berapa hari lead time pabrik harus ditekan agar MTO murni menjadi layak?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada strategi posisi stok pabrik tanpa membahas jaringan distribusi multi-gudang.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Penghitungan stok berkala (cycle counting) dan akurasi inventori</em> dan mendasari keputusan pada <em>Perencanaan kapasitas truk (payload berat vs volume kubikasi)</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk persediaan jadi untuk komponen kustom khusus yang berisiko tidak pernah dipesan ulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pemuatan Truk, Pengiriman, dan Ketepatan Waktu (OTD)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemuatan Truk, Pengiriman, dan Ketepatan Waktu (OTD) melalui rangkaian materi: Perencanaan kapasitas truk (payload berat vs volume kubikasi), Pola penyusunan muatan (load plan) dan pengamanan tali (lashing), Urutan muat (picking/staging) dan waktu siklus dermaga kirim, Kelengkapan dokumen pengiriman dan verifikasi serah terima, Pengukuran On-Time In-Full (OTIF) dan umpan balik ke produksi.</p>

  <details>
  <summary><h3>A. Perencanaan kapasitas truk (payload berat vs volume kubikasi)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan muatan baja tidak melampaui batas tonase sumbu maupun kapasitas bak truk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan muatan baja tidak melampaui batas tonase sumbu maupun kapasitas bak truk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perencanaan kapasitas truk (payload berat vs volume kubikasi).</li><li>Alur verifikasi teknis: Hitung total berat kotor dan volume seluruh peti pesanan; kemudian Pilih angka terkecil sebagai batas muat aktual dan susun berat merata di atas sumbu.</li><li>Titik kendali utama: perencanaan muat wajib memeriksa keduanya agar truk tidak kelebihan muatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Muatan komponen baja umumnya cepat mencapai batas berat maksimum (weigh-out) jauh sebelum ruang bak penuh (cube-out); perencanaan muat wajib memeriksa keduanya agar truk tidak kelebihan muatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total berat kotor dan volume seluruh peti pesanan; 2. Bagi dengan batas muatan berat dan volume truk; 3. Pilih angka terkecil sebagai batas muat aktual dan susun berat merata di atas sumbu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Truk tronton memiliki batas berat $15\text{ ton}$ dan volume $45\text{ m}^3$. Jika tiap peti baja beratnya $1{,}2\text{ ton}$ dan volumenya $1{,}5\text{ m}^3$, berapa maksimum peti yang boleh dimuat? <em>Kunci singkat:</em> Batas berat $= 15 / 1{,}2 = 12{,}5 \rightarrow 12$ peti; batas volume $= 45 / 1{,}5 = 30$ peti. Batas aktual $= 12$ peti. <em>Latihan:</em> Berapa persen ruang volume yang terpakai oleh $12$ peti tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalkulasi muat kendaraan tanpa membahas aturan izin jembatan timbang antar-provinsi.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penentuan strategi persediaan barang jadi: Make-to-Stock vs Make-to-Order</em>, uraian ini membuka jalan menuju <em>Pola penyusunan muatan (load plan) dan pengamanan tali (lashing)</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi bak truk sampai penuh berdasarkan volume tanpa menimbang total berat muatan baja.</p>

  </details>

  <details>
  <summary><h3>B. Pola penyusunan muatan (load plan) dan pengamanan tali (lashing)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah pergeseran atau jatuhnya peti baja selama pengereman mendadak di jalan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah pergeseran atau jatuhnya peti baja selama pengereman mendadak di jalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pola penyusunan muatan (load plan) dan pengamanan tali (lashing).</li><li>Alur verifikasi teknis: Susun peti berat di lapisan bawah mendekati pusat gravitasi truk; kemudian Periksa ulang kekencangan ikatan setelah pengemudi jalan beberapa kilometer.</li><li>Langkah penentuan akhir: Periksa ulang kekencangan ikatan setelah pengemudi jalan beberapa kilometer.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban berat diletakkan di bagian bawah dan rapat ke dinding depan (headboard), ruang kosong diisi ganjal (dunnage), dan setiap baris diikat ratchet strap yang kapasitas tarik amannya memadai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun peti berat di lapisan bawah mendekati pusat gravitasi truk; 2. Pasang tali pengikat menyilang dengan pelindung sudut agar tidak terpotong tepi tajam; 3. Periksa ulang kekencangan ikatan setelah pengemudi jalan beberapa kilometer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peti baja seberat $1.200\text{ kg}$ perlu ditahan gaya pengereman ke depan $0{,}8\,g$ ($\approx 9.418\text{ N}$). Bila $1$ strap mampu menahan $5.000\text{ N}$ aman, berapa minimal strap yang dibutuhkan? <em>Kunci singkat:</em> $9.418 / 5.000 = 1{,}88 \rightarrow 2\text{ strap}$ (biasanya ditambah margin menjadi $3$). <em>Latihan:</em> Hitung gaya tahan bila beban menjadi $2.000\text{ kg}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip pengamanan muatan praktis tanpa menguraikan rumus gesekan koefisien EN 12195 lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Perencanaan kapasitas truk (payload berat vs volume kubikasi)</em> dengan penerapan di <em>Urutan muat (picking/staging) dan waktu siklus dermaga kirim</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan peti kayu ringan di bawah peti baja berat sehingga hancur dan miring di perjalanan.</p>

  </details>

  <details>
  <summary><h3>C. Urutan muat (picking/staging) dan waktu siklus dermaga kirim</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyiapkan seluruh dokumen dan muatan di area staging sebelum truk tiba.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan seluruh dokumen dan muatan di area staging sebelum truk tiba.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Urutan muat (picking/staging) dan waktu siklus dermaga kirim.</li><li>Alur verifikasi teknis: Lakukan picking dan verifikasi label pesanan minimal $2\text{ jam}$ sebelum jadwal truk; kemudian Foto kondisi muatan sebelum pintu ditutup dan disegel.</li><li>Langkah penentuan akhir: Foto kondisi muatan sebelum pintu ditutup dan disegel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menaruh pesanan yang telah terverifikasi di lajur staging bertanda nomor pintu memangkas waktu tunggu truk (dock-to-stock dan loading time) serta mencegah salah kirim antar-pelanggan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan picking dan verifikasi label pesanan minimal $2\text{ jam}$ sebelum jadwal truk; 2. Atur urutan muat LIFO bila truk singgah di beberapa pelanggan (kiriman terakhir dimuat pertama); 3. Foto kondisi muatan sebelum pintu ditutup dan disegel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu muat $12$ peti adalah $3\text{ menit/peti}$ ditambah $14\text{ menit}$ verifikasi dokumen dan segel. Berapa total waktu dermaga per truk? <em>Kunci singkat:</em> $12(3) + 14 = 50\text{ menit}$. <em>Latihan:</em> Jika $1$ dermaga buka $7\text{ jam}$ efektif, berapa truk yang dapat dimuat per hari?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efisiensi dermaga kirim internal tanpa membahas pemrograman rute pengantaran VRP.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pola penyusunan muatan (load plan) dan pengamanan tali (lashing)</em> agar siap dipakai pada analisis <em>Kelengkapan dokumen pengiriman dan verifikasi serah terima</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Baru mulai mencari barang di rak gudang setelah sopir truk sudah memarkir kendaraan di depan pintu.</p>

  </details>

  <details>
  <summary><h3>D. Kelengkapan dokumen pengiriman dan verifikasi serah terima</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah penolakan barang di gudang pelanggan akibat kesalahan administratif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah penolakan barang di gudang pelanggan akibat kesalahan administratif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kelengkapan dokumen pengiriman dan verifikasi serah terima.</li><li>Alur verifikasi teknis: Cocokkan jumlah peti, nomor part, dan nomor PO pada surat jalan dengan label fisik; kemudian Minta foto dan tanda tangan penerima untuk penutupan pesanan.</li><li>Langkah penentuan akhir: Minta foto dan tanda tangan penerima untuk penutupan pesanan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Surat jalan, packing list, sertifikat mutu (CoA/MTC jika diminta), faktur, serta bukti terima bertanda tangan wajib cocok seratus persen dengan nomor PO dan jumlah fisik di dalam truk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan jumlah peti, nomor part, dan nomor PO pada surat jalan dengan label fisik; 2. Lampirkan CoA sesuai lot yang dikirim; 3. Minta foto dan tanda tangan penerima untuk penutupan pesanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sebulan dikirim $100$ surat jalan dan $3$ di antaranya bermasalah dokumen sehingga truk tertahan rata-rata $2\text{ jam}$. Berapa persen akurasi pengiriman sempurna (perfect order) dari sisi dokumen? <em>Kunci singkat:</em> $97 / 100 = 97\%$. <em>Latihan:</em> Sebutkan $2$ data kunci yang wajib cocok antara fisik dan surat jalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kelengkapan administratif logistik tanpa membahas aturan kepabeanan ekspor HS code.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Urutan muat (picking/staging) dan waktu siklus dermaga kirim</em> utuh, parameter di sini diteruskan ke <em>Pengukuran On-Time In-Full (OTIF) dan umpan balik ke produksi</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim lot baja baru tanpa melampirkan sertifikat uji mutu yang dipersyaratkan kontrak pelanggan.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran On-Time In-Full (OTIF) dan umpan balik ke produksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur kinerja layanan pengiriman sekaligus menutup siklus perencanaan pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kinerja layanan pengiriman sekaligus menutup siklus perencanaan pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran On-Time In-Full (OTIF) dan umpan balik ke produksi.</li><li>Alur verifikasi teknis: Catat seluruh pesanan yang jatuh tempo dalam periode pelaporan; kemudian Kelompokkan penyebab gagal OTIF (produksi, bahan, atau armada).</li><li>Titik kendali utama: evaluasi akar penyebab keterlambatan menjadi masukan langsung ke perbaikan MPS dan maintenance.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>OTIF menuntut dua syarat sekaligus: tepat waktu (sesuai tanggal janji) dan lengkap (jumlah $100\%$ sesuai PO); evaluasi akar penyebab keterlambatan menjadi masukan langsung ke perbaikan MPS dan maintenance.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat seluruh pesanan yang jatuh tempo dalam periode pelaporan; 2. Tandai pesanan sebagai OTIF hanya jika tepat waktu dan lengkap tanpa cacat; 3. Kelompokkan penyebab gagal OTIF (produksi, bahan, atau armada).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $80$ pesanan bulan ini, $76$ tiba tepat waktu namun $4$ di antaranya kurang jumlah; sementara $4$ pesanan lain terlambat $1$ hari. Berapa nilai OTIF? <em>Kunci singkat:</em> Pesanan sempurna $= 76 - 4 = 72$; $OTIF = 72 / 80 = 90{,}0\%$. <em>Latihan:</em> Hitung berapa pesanan tambahan yang harus sempurna untuk mencapai target $95\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengukuran layanan pengiriman akhir tanpa membahas analisis kepuasan pelanggan jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Kelengkapan dokumen pengiriman dan verifikasi serah terima</em> dan mendasari keputusan pada <em>Komponen biaya satuan: bahan baku, tenaga kerja, dan overhead</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung pengiriman parsial sebagai 'tepat waktu' penuh sehingga menyembunyikan kekurangan pemenuhan pesanan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Analisis Biaya Manufaktur dan Struktur Harga Pokok</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Analisis Biaya Manufaktur dan Struktur Harga Pokok melalui rangkaian materi: Komponen biaya satuan: bahan baku, tenaga kerja, dan overhead, Biaya penyimpanan persediaan (holding cost) dan modal kerja terikat, Analisis titik impas (break-even point) untuk investasi lini baru, Biaya mutu buruk (Cost of Poor Quality / COPQ), Pengaruh pemakaian energi listrik dan efisiensi puncak mesin.</p>

  <details>
  <summary><h3>A. Komponen biaya satuan: bahan baku, tenaga kerja, dan overhead</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguraikan biaya produksi per komponen dari coil hingga siap kirim.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan biaya produksi per komponen dari coil hingga siap kirim.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Komponen biaya satuan: bahan baku, tenaga kerja, dan overhead.</li><li>Alur verifikasi teknis: Hitung biaya bersih baja setelah dikredit nilai jual kembali scrap; kemudian Bebankan porsi biaya overhead pabrik per jam mesin.</li><li>Langkah penentuan akhir: Bebankan porsi biaya overhead pabrik per jam mesin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Harga pokok produksi (COGS) menggabungkan biaya bahan baku langsung (dikurangi nilai jual scrap), upah operator langsung, serta overhead pabrik (listrik, penyusutan mesin, die, dan perawatan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung biaya bersih baja setelah dikredit nilai jual kembali scrap; 2. Tambahkan biaya waktu mesin dan tenaga kerja langsung; 3. Bebankan porsi biaya overhead pabrik per jam mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Blank bruto $3{,}0\text{ kg}$ (Rp 15.000/kg), scrap $0{,}6\text{ kg}$ (dijual Rp 5.000/kg), dan biaya konversi/overhead Rp 12.000/unit. Hitung total biaya per unit. <em>Kunci singkat:</em> Bahan neto $= 45.000 - 3.000 = \text{Rp } 42.000$; total $= 42.000 + 12.000 = \text{Rp } 54.000/\text{unit}$. <em>Latihan:</em> Hitung biaya baru jika scrap turun menjadi $0{,}3\text{ kg}$ (blank bruto $2{,}7\text{ kg}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas struktur biaya manufaktur praktis tanpa membahas standar pelaporan pajak PSAK.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengukuran On-Time In-Full (OTIF) dan umpan balik ke produksi</em>, uraian ini membuka jalan menuju <em>Biaya penyimpanan persediaan (holding cost) dan modal kerja terikat</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kredit nilai scrap atau mengabaikan biaya perawatan cetakan saat menghitung penawaran harga.</p>

  </details>

  <details>
  <summary><h3>B. Biaya penyimpanan persediaan (holding cost) dan modal kerja terikat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung biaya tersembunyi akibat menumpuk coil dan barang jadi berlebih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya tersembunyi akibat menumpuk coil dan barang jadi berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Biaya penyimpanan persediaan (holding cost) dan modal kerja terikat.</li><li>Alur verifikasi teknis: Jumlahkan nilai rata-rata bahan baku, WIP, dan barang jadi di pabrik; kemudian Bandingkan dengan penghematan dari pemotongan ukuran lot.</li><li>Titik kendali utama: umumnya holding cost tahunan berkisar $15\text{–}25\%$ dari nilai inventori.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persediaan yang mengendap di gudang memakan biaya modal bunga, sewa ruang, asuransi, risiko karat, dan kerusakan; umumnya holding cost tahunan berkisar $15\text{–}25\%$ dari nilai inventori.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan nilai rata-rata bahan baku, WIP, dan barang jadi di pabrik; 2. Kalikan dengan tingkat holding cost tahunan; 3. Bandingkan dengan penghematan dari pemotongan ukuran lot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata nilai total inventori pabrik Rp 4 miliar dengan tingkat biaya simpan $20\%/\text{tahun}$. Berapa biaya simpan tahunan? <em>Kunci singkat:</em> $0{,}20 \times 4\text{ miliar} = \text{Rp } 800\text{ juta/tahun}$ ($\approx \text{Rp } 66{,}7\text{ juta/bulan}$). <em>Latihan:</em> Berapa penghematan tahunan jika WIP/stok dipangkas $25\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas biaya modal inventori operasional tanpa menguraikan manajemen arus kas perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Komponen biaya satuan: bahan baku, tenaga kerja, dan overhead</em> dengan penerapan di <em>Analisis titik impas (break-even point) untuk investasi lini baru</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap stok yang sudah lunas dibeli tidak menimbulkan biaya apa pun selama tersimpan di sudut gudang.</p>

  </details>

  <details>
  <summary><h3>C. Analisis titik impas (break-even point) untuk investasi lini baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung volume penjualan minimum agar seluruh biaya tetap dan variabel tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume penjualan minimum agar seluruh biaya tetap dan variabel tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Analisis titik impas (break-even point) untuk investasi lini baru.</li><li>Alur verifikasi teknis: Pisahkan biaya tetap tahunan (sewa, penyusutan, gaji pokok) dan biaya variabel per unit; kemudian Bagi $FC / (P - VC)$.</li><li>Langkah penentuan akhir: Bagi $FC / (P - VC)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik impas membagi total biaya tetap ($FC$) dengan margin kontribusi per unit (harga jual dikurangi biaya variabel per unit) untuk menguji keamanan rencana investasi kapasitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan biaya tetap tahunan (sewa, penyusutan, gaji pokok) dan biaya variabel per unit; 2. Hitung margin kontribusi per unit ($P - VC$); 3. Bagi $FC / (P - VC)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya tetap tahunan Rp 1,2 miliar, harga jual Rp 80.000/unit, biaya variabel Rp 50.000/unit. Hitung titik impas dalam unit dan rupiah. <em>Kunci singkat:</em> Margin $= \text{Rp } 30.000/\text{unit}$; $BEP = 1.200.000.000 / 30.000 = 40.000\text{ unit/tahun}$ (Rp 3,2 miliar). <em>Latihan:</em> Berapa $BEP$ jika biaya variabel turun jadi Rp 45.000/unit?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas break-even satu produk sederhana tanpa membahas model ketidakpastian Monte Carlo.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Biaya penyimpanan persediaan (holding cost) dan modal kerja terikat</em> agar siap dipakai pada analisis <em>Biaya mutu buruk (Cost of Poor Quality / COPQ)</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur biaya penyusutan mesin dengan biaya variabel sehingga analisis margin menjadi bias.</p>

  </details>

  <details>
  <summary><h3>D. Biaya mutu buruk (Cost of Poor Quality / COPQ)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur total kerugian dari cacat internal (scrap/rework) maupun eksternal (retur).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur total kerugian dari cacat internal (scrap/rework) maupun eksternal (retur).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Biaya mutu buruk (Cost of Poor Quality / COPQ).</li><li>Alur verifikasi teknis: Jumlahkan nilai scrap bersih, jam lembur rework, dan biaya inspeksi sortir; kemudian Bandingkan COPQ sebagai persentase dari total penjualan.</li><li>Langkah penentuan akhir: Bandingkan COPQ sebagai persentase dari total penjualan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengkuantifikasi COPQ membuka mata manajemen bahwa proyek pencegahan (poka-yoke, perawatan preventif, dan pelatihan) umumnya jauh lebih menguntungkan dibanding menanggung biaya sortir berulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan nilai scrap bersih, jam lembur rework, dan biaya inspeksi sortir; 2. Tambahkan ongkos retur dan klaim pelanggan; 3. Bandingkan COPQ sebagai persentase dari total penjualan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penjualan tahunan Rp 20 miliar dengan COPQ Rp 800 juta/tahun. Berapa persen COPQ terhadap penjualan, dan berapa rupiah dihemat jika ditekan setengahnya? <em>Kunci singkat:</em> $COPQ = 4{,}0\%$; penghematan $= \text{Rp } 400\text{ juta/tahun}$. <em>Latihan:</em> Berapa tambahan penjualan yang diperlukan untuk menyamai laba Rp 400 juta bila margin bersih $10\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perhitungan biaya kualitas langsung tanpa membahas estimasi kerugian reputasi merek.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Analisis titik impas (break-even point) untuk investasi lini baru</em> utuh, parameter di sini diteruskan ke <em>Pengaruh pemakaian energi listrik dan efisiensi puncak mesin</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung biaya logam yang dibuang tanpa memasukkan waktu mesin dan jam operator saat rework.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh pemakaian energi listrik dan efisiensi puncak mesin</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memantau konsumsi energi spesifik ($\text{kWh/unit}$) pada press, las, dan kompresor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau konsumsi energi spesifik ($\text{kWh/unit}$) pada press, las, dan kompresor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh pemakaian energi listrik dan efisiensi puncak mesin.</li><li>Alur verifikasi teknis: Catat pemakaian kWh per shift dibagi total output unit baik; kemudian Lakukan pemeriksaan kebocoran selang angin bertekanan setiap kuartal.</li><li>Titik kendali utama: mencegah kebocoran udara dan mematikan mesin menganggur memangkas tagihan listrik signifikan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pabrik pembentukan baja, kompresor udara, motor press besar, dan oven pengecatan merupakan beban listrik terbesar; mencegah kebocoran udara dan mematikan mesin menganggur memangkas tagihan listrik signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat pemakaian kWh per shift dibagi total output unit baik; 2. Identifikasi beban dasar saat pabrik berhenti (base load); 3. Lakukan pemeriksaan kebocoran selang angin bertekanan setiap kuartal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik memakai $3.000\text{ kWh/shift}$ untuk $1.500$ unit (tarif Rp 1.500/kWh). Hitung energi dan biaya listrik per unit. <em>Kunci singkat:</em> $2{,}0\text{ kWh/unit}$ atau Rp 3.000/unit. <em>Latihan:</em> Jika perbaikan kebocoran angin memangkas $10\%$ listrik, berapa penghematan per $50$ shift?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemantauan energi pabrik tanpa membahas desain panel kapasitor faktor daya.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Biaya mutu buruk (Cost of Poor Quality / COPQ)</em> dan mendasari keputusan pada <em>Pengelolaan bahaya mekanis, energi koil, dan prosedur LOTO</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kompresor dan pemanas oven menyala penuh selama jam istirahat panjang tanpa mode siaga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Keselamatan Kerja (K3), Lingkungan, dan Kepatuhan Pabrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Keselamatan Kerja (K3), Lingkungan, dan Kepatuhan Pabrik melalui rangkaian materi: Pengelolaan bahaya mekanis, energi koil, dan prosedur LOTO, Pengamanan penanganan beban berat crane dan zona lintas forklift, Alat Pelindung Diri (APD) standar untuk lingkungan baja lembaran, Pengelolaan limbah oli, emulsi, debu las, dan efisiensi sumber daya, Pencatatan near-miss (hampir celaka) dan budaya keselamatan proaktif.</p>

  <details>
  <summary><h3>A. Pengelolaan bahaya mekanis, energi koil, dan prosedur LOTO</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu melindungi teknisi dari pelepasan energi tersimpan saat merawat mesin atau membuka gulungan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melindungi teknisi dari pelepasan energi tersimpan saat merawat mesin atau membuka gulungan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengelolaan bahaya mekanis, energi koil, dan prosedur LOTO.</li><li>Alur verifikasi teknis: Identifikasi seluruh titik isolasi energi tiap mesin; kemudian Uji tombol start (try-out) untuk memastikan nol energi.</li><li>Langkah penentuan akhir: Uji tombol start (try-out) untuk memastikan nol energi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lockout-Tagout (LOTO) mewajibkan isolasi dan penguncian fisik seluruh sumber energi (listrik, hidrolik, pneumatik, gravitasi ram press) sebelum tangan masuk ke zona bahaya mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi seluruh titik isolasi energi tiap mesin; 2. Matikan, kunci dengan gembok pribadi, pasang label identitas, dan buang sisa tekanan; 3. Uji tombol start (try-out) untuk memastikan nol energi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ada $3$ teknisi bekerja bersamaan memperbaiki $1$ press besar, berapa jumlah gembok LOTO pribadi yang harus terpasang pada pengait hasp? <em>Kunci singkat:</em> Tepat $3$ gembok pribadi (satu milik tiap teknisi, tak boleh dititipkan). <em>Latihan:</em> Siapa yang boleh melepas gembok jika seorang teknisi belum selesai?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip LOTO lantai pabrik tanpa membahas audit sertifikasi SMK3 nasional.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengaruh pemakaian energi listrik dan efisiensi puncak mesin</em>, uraian ini membuka jalan menuju <em>Pengamanan penanganan beban berat crane dan zona lintas forklift</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyuruh satu rekan menekan tombol emergency stop saja sebagai pengganti pemasangan gembok LOTO fisik.</p>

  </details>

  <details>
  <summary><h3>B. Pengamanan penanganan beban berat crane dan zona lintas forklift</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah kecelakaan tertimpa coil atau tertabrak kendaraan angkut di lorong.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kecelakaan tertimpa coil atau tertabrak kendaraan angkut di lorong.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengamanan penanganan beban berat crane dan zona lintas forklift.</li><li>Alur verifikasi teknis: Lakukan inspeksi kait, seling, dan rem crane sebelum mengangkat beban pertama; kemudian Terapkan aturan berhenti dan membunyikan klakson di persimpangan.</li><li>Titik kendali utama: sementara titik buta forklift dipasang lampu biru sorot.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur angkat overhead crane wajib bebas orang (dilarang berdiri di bawah beban menggantung), dilengkapi sirene bergerak dan pemeriksaan tali baja/C-hook harian; sementara titik buta forklift dipasang lampu biru sorot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan inspeksi kait, seling, dan rem crane sebelum mengangkat beban pertama; 2. Gunakan tali pemandu (tagline) agar tangan operator jauh dari coil; 3. Terapkan aturan berhenti dan membunyikan klakson di persimpangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Coil bermassa $10\text{ ton}$ diangkat oleh dua kaki seling. Bila batas aman (SWL) tiap seling harus memuat minimal $100\%$ beban vertikal dengan sudut aman, berapa minimum SWL total yang wajib dipakai? <em>Kunci singkat:</em> Minimal $10\text{ ton}$ efektif (biasanya dipilih seling berfaktor keamanan tinggi misal $12\text{–}15\text{ ton}$ untuk mengkompensasi sudut). <em>Latihan:</em> Mengapa sudut seling terlalu melebar berbahaya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada keselamatan operasi angkut pabrik tanpa membahas uji sertifikasi kelaikan derek.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengelolaan bahaya mekanis, energi koil, dan prosedur LOTO</em> dengan penerapan di <em>Alat Pelindung Diri (APD) standar untuk lingkungan baja lembaran</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Berjalan melintas tepat di bawah coil baja yang sedang diayun crane demi memotong jalan.</p>

  </details>

  <details>
  <summary><h3>C. Alat Pelindung Diri (APD) standar untuk lingkungan baja lembaran</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih tingkat perlindungan tangan, mata, telinga, dan kaki yang sesuai risiko.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat perlindungan tangan, mata, telinga, dan kaki yang sesuai risiko.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Alat Pelindung Diri (APD) standar untuk lingkungan baja lembaran.</li><li>Alur verifikasi teknis: Petakan bahaya dominan di tiap zona (teriris, bising, percikan las, beban jatuh); kemudian Ganti segera sarung tangan sobek atau kacamata tergores.</li><li>Titik kendali utama: area press memerlukan penutup telinga.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tepi tajam lembaran baja menuntut sarung tangan anti-potong level tinggi (cut-resistant); area press memerlukan penutup telinga; sepatu baja (safety shoes) melindungi dari jatuhan komponen berat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan bahaya dominan di tiap zona (teriris, bising, percikan las, beban jatuh); 2. Sediakan APD terstandar di pintu masuk zona wajib; 3. Ganti segera sarung tangan sobek atau kacamata tergores.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah insiden jari teriris tanpa sarung tangan cut-resistant mengakibatkan $5$ hari absen kerja dan biaya medis Rp 4 juta. Bandingkan dengan harga sarung tangan Rp 60.000/pasang. <em>Kunci singkat:</em> Biaya satu insiden setara lebih dari $66$ pasang sarung tangan (belum termasuk kehilangan output). <em>Latihan:</em> Mengapa APD adalah lapis pertahanan terakhir dalam hierarki K3?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas seleksi APD lantai baja tanpa membahas prosedur pertolongan pertama medis.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengamanan penanganan beban berat crane dan zona lintas forklift</em> agar siap dipakai pada analisis <em>Pengelolaan limbah oli, emulsi, debu las, dan efisiensi sumber daya</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sarung tangan kain rajut longgar di dekat poros berputar sehingga berisiko tersangkut.</p>

  </details>

  <details>
  <summary><h3>D. Pengelolaan limbah oli, emulsi, debu las, dan efisiensi sumber daya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu meminimalkan dampak lingkungan dari bahan kimia bantu di pabrik stamping dan las.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meminimalkan dampak lingkungan dari bahan kimia bantu di pabrik stamping dan las.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengelolaan limbah oli, emulsi, debu las, dan efisiensi sumber daya.</li><li>Alur verifikasi teknis: Sediakan wadah tertutup dan berlabel jelas di dekat tiap sumber limbah; kemudian Pantau volume limbah bulanan per ton baja yang diproduksi.</li><li>Langkah penentuan akhir: Pantau volume limbah bulanan per ton baja yang diproduksi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cairan pelumas stamping, sisa cat, filter udara las, dan lumpur pembersih ditampung terpisah di bak berpenahan tumpahan (secondary containment), lalu diolah atau diserahkan ke pengolah berizin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sediakan wadah tertutup dan berlabel jelas di dekat tiap sumber limbah; 2. Pasang ekstraksi asap lokal di stasiun las; 3. Pantau volume limbah bulanan per ton baja yang diproduksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik memproduksi $500\text{ ton/bulan}$ baja dan menghasilkan $250\text{ L/bulan}$ oli limbah. Berapa rasio limbah oli per ton baja? <em>Kunci singkat:</em> $250 / 500 = 0{,}50\text{ L/ton}$. <em>Latihan:</em> Jika filtrasi memangkas limbah menjadi $150\text{ L/bulan}$, berapa rasio barunya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengelolaan limbah operasional tanpa menguraikan dokumen AMDAL lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Alat Pelindung Diri (APD) standar untuk lingkungan baja lembaran</em> utuh, parameter di sini diteruskan ke <em>Pencatatan near-miss (hampir celaka) dan budaya keselamatan proaktif</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh drum oli di atas tanah terbuka tanpa bund wall penahan sehingga kebocoran meresap ke saluran air.</p>

  </details>

  <details>
  <summary><h3>E. Pencatatan near-miss (hampir celaka) dan budaya keselamatan proaktif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan laporan kejadian kecil untuk mencegah kecelakaan fatal sebelum terjadi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan laporan kejadian kecil untuk mencegah kecelakaan fatal sebelum terjadi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pencatatan near-miss (hampir celaka) dan budaya keselamatan proaktif.</li><li>Alur verifikasi teknis: Sediakan kotak atau formulir digital pelaporan near-miss singkat; kemudian Bahas satu pelajaran keselamatan singkat di awal setiap rapat shift.</li><li>Titik kendali utama: mendorong laporan near-miss tanpa menyalahkan pelapor memberi kesempatan perbaikan dini.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Piramida keselamatan menunjukkan ratusan kejadian hampir celaka mendahului satu cedera berat; mendorong laporan near-miss tanpa menyalahkan pelapor memberi kesempatan perbaikan dini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sediakan kotak atau formulir digital pelaporan near-miss singkat; 2. Verifikasi dan tindak lanjuti setiap laporan kritis dalam $48\text{ jam}$; 3. Bahas satu pelajaran keselamatan singkat di awal setiap rapat shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika target pelaporan adalah $2$ perbaikan bahaya per departemen per bulan untuk $5$ departemen, berapa potensi bahaya yang disingkirkan dalam satu tahun? <em>Kunci singkat:</em> $2 \times 5 \times 12 = 120$ bahaya/tahun. <em>Latihan:</em> Apa dampak jika manajemen mengabaikan laporan near-miss yang masuk?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas disiplin budaya pelaporan keselamatan tanpa membahas teori psikologi organisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengelolaan limbah oli, emulsi, debu las, dan efisiensi sumber daya</em> dan mendasari keputusan pada <em>Audit alur penerimaan hingga pengiriman menggunakan checklist terpadu</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan K3 hanya dari nol laporan cedera sambil menekan pekerja agar tidak melaporkan kejadian kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Audit Aliran Ujung ke Ujung dan Simulasi Gangguan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Audit Aliran Ujung ke Ujung dan Simulasi Gangguan melalui rangkaian materi: Audit alur penerimaan hingga pengiriman menggunakan checklist terpadu, Simulasi skenario gangguan 1: lonjakan pesanan mendadak $+30\%$, Simulasi skenario gangguan 2: kerusakan press utama selama $1$ shift, Simulasi skenario gangguan 3: keterlambatan truk pemasok coil $2$ hari, Evaluasi keseimbangan trade-off biaya, mutu, dan kecepatan.</p>

  <details>
  <summary><h3>A. Audit alur penerimaan hingga pengiriman menggunakan checklist terpadu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi keselarasan fisik dan data di seluruh mata rantai pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi keselarasan fisik dan data di seluruh mata rantai pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Audit alur penerimaan hingga pengiriman menggunakan checklist terpadu.</li><li>Alur verifikasi teknis: Pilih satu pesanan pelanggan nyata dan telusuri seluruh jejak fisik serta dokumennya; kemudian Susun daftar temuan prioritas.</li><li>Langkah penentuan akhir: Susun daftar temuan prioritas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjalankan audit terpadu dari dermaga coil hingga truk keluar mengungkap ketidaksinkronan antara kondisi aktual lantai pabrik dan angka di dalam sistem ERP/MES.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih satu pesanan pelanggan nyata dan telusuri seluruh jejak fisik serta dokumennya; 2. Periksa kecocokan stok, status kualitas, dan ketepatan jadwal tiap gerbang; 3. Susun daftar temuan prioritas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $20$ item pemeriksaan audit alur, ditemukan $17$ sesuai dan $3$ tidak sesuai (label hilang, penanda lantai pudar, dan kartu lot terlewat). Berapa skor kepatuhan audit? <em>Kunci singkat:</em> $17 / 20 = 85\%$. <em>Latihan:</em> Item mana yang memiliki risiko paling tinggi terhadap pelanggan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada audit operasional internal tanpa membahas audit sertifikasi pihak ketiga ISO 9001.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pencatatan near-miss (hampir celaka) dan budaya keselamatan proaktif</em>, uraian ini membuka jalan menuju <em>Simulasi skenario gangguan 1: lonjakan pesanan mendadak $+30\%$</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan audit hanya di ruang kantor dengan memeriksa dokumen tanpa turun ke lantai pabrik.</p>

  </details>

  <details>
  <summary><h3>B. Simulasi skenario gangguan 1: lonjakan pesanan mendadak $+30\%$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguji ketahanan kapasitas dan pasokan coil ketika permintaan melompat tiba-tiba.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ketahanan kapasitas dan pasokan coil ketika permintaan melompat tiba-tiba.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Simulasi skenario gangguan 1: lonjakan pesanan mendadak $+30\%$.</li><li>Alur verifikasi teknis: Hitung ulang takt time baru dengan kenaikan permintaan $+30\%$; kemudian Rancang rencana darurat penambahan shift atau subkontrak.</li><li>Langkah penentuan akhir: Rancang rencana darurat penambahan shift atau subkontrak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan mendadak sering membuat bottleneck kewalahan, stok coil terkuras lebih cepat dari waktu tunggu pemasok, dan OTD jatuh jika tidak diantisipasi lewat opsi lembur serta pemasok cadangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ulang takt time baru dengan kenaikan permintaan $+30\%$; 2. Bandingkan kebutuhan harian terhadap kapasitas bottleneck dan stok coil; 3. Rancang rencana darurat penambahan shift atau subkontrak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Permintaan naik dari $200$ ke $260\text{ unit/hari}$, sementara kapasitas normal bottleneck $220\text{ unit/hari}$ ($7\text{ jam}$). Berapa jam lembur harian diperlukan? <em>Kunci singkat:</em> Kekurangan $40$ unit; laju $= 220/7 \approx 31{,}4\text{ unit/jam}$; butuh $40 / 31{,}4 \approx 1{,}27\text{ jam/hari}$. <em>Latihan:</em> Kapan lebih baik menambah shift penuh dibanding lembur terus?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguji skenario kapasitas operasional tanpa membahas perancangan pabrik baru.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Audit alur penerimaan hingga pengiriman menggunakan checklist terpadu</em> dengan penerapan di <em>Simulasi skenario gangguan 2: kerusakan press utama selama $1$ shift</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima lonjakan pesanan besar tanpa memverifikasi ketersediaan coil dan kapasitas bottleneck terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>C. Simulasi skenario gangguan 2: kerusakan press utama selama $1$ shift</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi kemampuan buffer WIP dan rencana pemulihan lini saat mesin vital mati.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kemampuan buffer WIP dan rencana pemulihan lini saat mesin vital mati.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Simulasi skenario gangguan 2: kerusakan press utama selama $1$ shift.</li><li>Alur verifikasi teknis: Hitung berapa jam stok supermarket hilir mampu menyangga konsumsi perakitan; kemudian Siapkan rencana pemulihan batch segera setelah mesin hidup.</li><li>Langkah penentuan akhir: Siapkan rencana pemulihan batch segera setelah mesin hidup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan lama kerusakan mesin dengan ketahanan stok supermarket menentukan apakah lini perakitan hilir dan jadwal pengiriman pelanggan akan ikut terhenti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung berapa jam stok supermarket hilir mampu menyangga konsumsi perakitan; 2. Aktifkan tim maintenance dan eskalasi andon; 3. Siapkan rencana pemulihan batch segera setelah mesin hidup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Supermarket stamping berisi $420$ panel sementara lini las menarik $60\text{ panel/jam}$. Berapa jam lini las tetap berjalan aman saat press utama mati? <em>Kunci singkat:</em> $420 / 60 = 7{,}0\text{ jam}$ ($1$ shift efektif penuh). <em>Latihan:</em> Apa risiko jika press baru selesai diperbaiki pada jam ke-$9$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas respon buffering internal tanpa membahas klaim asuransi gangguan bisnis.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Simulasi skenario gangguan 1: lonjakan pesanan mendadak $+30\%$</em> agar siap dipakai pada analisis <em>Simulasi skenario gangguan 3: keterlambatan truk pemasok coil $2$ hari</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus seluruh stok penyangga di depan mesin bottleneck tanpa menyiapkan mesin cadangan.</p>

  </details>

  <details>
  <summary><h3>D. Simulasi skenario gangguan 3: keterlambatan truk pemasok coil $2$ hari</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguji kecukupan stok pengaman dan fleksibilitas pengalihan jadwal MPS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kecukupan stok pengaman dan fleksibilitas pengalihan jadwal MPS.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Simulasi skenario gangguan 3: keterlambatan truk pemasok coil $2$ hari.</li><li>Alur verifikasi teknis: Periksa sisa stok fisik grade terdampak di gudang; kemudian Tukar jadwal press ke SKU lain sambil memantau kedatangan truk pengganti.</li><li>Langkah penentuan akhir: Tukar jadwal press ke SKU lain sambil memantau kedatangan truk pengganti.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika pengiriman coil telat $2$ hari, pabrik harus segera memeriksa cakupan stok pengaman (days of supply), mengurutkan ulang produksi menuju grade lain yang masih tersedia, dan menginformasikan pelanggan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa sisa stok fisik grade terdampak di gudang; 2. Hitung titik kehabisan stok (run-out time); 3. Tukar jadwal press ke SKU lain sambil memantau kedatangan truk pengganti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konsumsi coil grade A $20\text{ ton/hari}$, stok tersisa $32\text{ ton}$, dan truk telat $2$ hari. Berapa ton kekurangan yang harus ditutup sebelum pengiriman tiba? <em>Kunci singkat:</em> Cakupan $= 32 / 20 = 1{,}6\text{ hari}$; kurang $0{,}4\text{ hari} \times 20 = 8\text{ ton}$. <em>Latihan:</em> Bagaimana langkah terbaik untuk menjaga mesin press tidak menganggur selama $0{,}4$ hari tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas taktik rantai pasok jangka pendek tanpa membahas kontrak pemasok ganda jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Simulasi skenario gangguan 2: kerusakan press utama selama $1$ shift</em> utuh, parameter di sini diteruskan ke <em>Evaluasi keseimbangan trade-off biaya, mutu, dan kecepatan</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menjalankan pesanan grade yang hampir habis tanpa menyiapkan bahan cadangan atau menukar urutan jadwal.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi keseimbangan trade-off biaya, mutu, dan kecepatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun rekomendasi perbaikan pabrik berbasis data kuantitatif lintas departemen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rekomendasi perbaikan pabrik berbasis data kuantitatif lintas departemen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Evaluasi keseimbangan trade-off biaya, mutu, dan kecepatan.</li><li>Alur verifikasi teknis: Bandingkan metrik sebelum dan sesudah usulan perbaikan; kemudian Sajikan rekomendasi lengkap dengan target KPI dan jadwal.</li><li>Titik kendali utama: pilihan terbaik selalu menaikkan layanan sekaligus menekan total biaya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap keputusan pabrik (menambah stok, menambah operator, atau mempercepat changeover) menggeser keseimbangan biaya dan kecepatan; pilihan terbaik selalu menaikkan layanan sekaligus menekan total biaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan metrik sebelum dan sesudah usulan perbaikan; 2. Pastikan tidak ada perbaikan di satu departemen yang merusak kinerja departemen lain; 3. Sajikan rekomendasi lengkap dengan target KPI dan jadwal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Opsi A menahan tambahan stok Rp 500 juta (biaya simpan Rp 100 juta/tahun); Opsi B menurunkan waktu ganti die sehingga tak perlu tambahan stok dengan biaya proyek Rp 80 juta sekali bayar. Opsi mana lebih unggul? <em>Kunci singkat:</em> Opsi B menghemat Rp 100 juta/tahun setelah balik modal kurang dari $10\text{ bulan}$. <em>Latihan:</em> Mengapa mengandalkan stok sering hanya menutupi masalah sistemik?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis pilihan manajerial lintas bab tanpa membahas pemodelan finansial korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Simulasi skenario gangguan 3: keterlambatan truk pemasok coil $2$ hari</em> dan mendasari keputusan pada <em>Peta ringkas integrasi fisik dan informasi dari coil ke pelanggan</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih solusi yang menaikkan output lokal namun merusak mutu atau menambah beban gudang secara keseluruhan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Integrasi Studi Kasus dan Daftar Periksa Kesiapan Pabrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Integrasi Studi Kasus dan Daftar Periksa Kesiapan Pabrik melalui rangkaian materi: Peta ringkas integrasi fisik dan informasi dari coil ke pelanggan, Penyusunan dashboard harian rapat tier-1 dan tier-2, Peta jalan implementasi perbaikan $90$ hari pertama, Daftar periksa kesiapan peluncuran lini atau produk baru (ramp-up), Pemeliharaan standar dan pencegahan kemunduran (sustainment), Penutup integrasi pabrik dan transisi menuju teknologi pemesinan.</p>

  <details>
  <summary><h3>A. Peta ringkas integrasi fisik dan informasi dari coil ke pelanggan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyatukan seluruh aliran material, data sistem, dan kendali mutu dalam satu pandangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan seluruh aliran material, data sistem, dan kendali mutu dalam satu pandangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peta ringkas integrasi fisik dan informasi dari coil ke pelanggan.</li><li>Alur verifikasi teknis: Tinjau ulang seluruh titik serah terima antar-departemen; kemudian Pastikan KPI seluruh bagian mengarah pada target OTD dan mutu yang sama.</li><li>Langkah penentuan akhir: Pastikan KPI seluruh bagian mengarah pada target OTD dan mutu yang sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pabrik kelas dunia menyelaraskan aliran fisik (coil ke truk) dengan aliran informasi digital (PO ke MPS, MRP, MES, dan surat jalan) sehingga tidak ada celah komunikasi yang memicu penumpukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau ulang seluruh titik serah terima antar-departemen; 2. Verifikasi ketersediaan satu sumber data kebenaran (single source of truth); 3. Pastikan KPI seluruh bagian mengarah pada target OTD dan mutu yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika waktu alir fisik $5\text{ hari}$ dan waktu proses administrasi pesanan $2\text{ hari}$, berapa total waktu pemenuhan dari PO diterima hingga barang dikirim? <em>Kunci singkat:</em> $5 + 2 = 7\text{ hari}$. <em>Latihan:</em> Bagian mana yang lebih cepat dipangkas dengan digitalisasi formulir?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyatukan benang merah Bab 1 hingga Bab 17 tanpa membahas desain pabrik baru.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Evaluasi keseimbangan trade-off biaya, mutu, dan kecepatan</em>, uraian ini membuka jalan menuju <em>Penyusunan dashboard harian rapat tier-1 dan tier-2</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan tiap departemen mengejar target terpisah yang saling bertentangan (misal produksi mengejar volume, gudang menolak stok).</p>

  </details>

  <details>
  <summary><h3>B. Penyusunan dashboard harian rapat tier-1 dan tier-2</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merancang tinjauan singkat $10\text{ menit}$ di lantai pabrik untuk menggerakkan tindakan cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tinjauan singkat $10\text{ menit}$ di lantai pabrik untuk menggerakkan tindakan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyusunan dashboard harian rapat tier-1 dan tier-2.</li><li>Alur verifikasi teknis: Batasi metrik hanya $5\text{–}6$ angka paling penting per lini; kemudian Catat pemilik dan tenggat waktu untuk setiap titik merah.</li><li>Langkah penentuan akhir: Catat pemilik dan tenggat waktu untuk setiap titik merah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rapat pagi di depan papan visual (SQDCP: Safety, Quality, Delivery, Cost, People) menampilkan metrik hijau/merah hari kemarin dan menentukan satu tindakan korektif prioritas untuk hari ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Batasi metrik hanya $5\text{–}6$ angka paling penting per lini; 2. Tandai hijau jika memenuhi target dan merah jika gagal; 3. Catat pemilik dan tenggat waktu untuk setiap titik merah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam $20$ hari kerja, lini mencatat $18$ hari hijau dan $2$ hari merah pada metrik Delivery. Berapa persen pencapaian harian target pengiriman? <em>Kunci singkat:</em> $18 / 20 = 90\%$. <em>Latihan:</em> Informasi apa yang wajib dibawa supervisor dari tier-1 ke rapat pabrik tier-2?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tata kelola rapat harian operasional tanpa membahas perangkat lunak BI korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta ringkas integrasi fisik dan informasi dari coil ke pelanggan</em> dengan penerapan di <em>Peta jalan implementasi perbaikan $90$ hari pertama</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah rapat singkat lantai pabrik menjadi diskusi panjang satu jam tanpa penanggung jawab yang jelas.</p>

  </details>

  <details>
  <summary><h3>C. Peta jalan implementasi perbaikan $90$ hari pertama</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengurutkan proyek perbaikan dari cepat-berdampak (quick wins) hingga struktural.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan proyek perbaikan dari cepat-berdampak (quick wins) hingga struktural.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peta jalan implementasi perbaikan $90$ hari pertama.</li><li>Alur verifikasi teknis: Pilih $2\text{–}3$ proyek berdampak besar dengan biaya rendah untuk bulan pertama; kemudian Ukur ulang KPI dasar setelah tiap fase berakhir.</li><li>Titik kendali utama: Fase 2 ($31\text{–}60$ hari) fokus SMED dan pengurangan bottleneck.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fase 1 ($0\text{–}30$ hari) fokus stabilisasi dasar 5S, K3, dan akurasi data; Fase 2 ($31\text{–}60$ hari) fokus SMED dan pengurangan bottleneck; Fase 3 ($61\text{–}90$ hari) fokus aliran pull kanban dan pemangkasan lead time.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih $2\text{–}3$ proyek berdampak besar dengan biaya rendah untuk bulan pertama; 2. Bentuk tim lintas fungsi dan jadwal mingguan; 3. Ukur ulang KPI dasar setelah tiap fase berakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika target penurunan lead time $30$ hari adalah $20\%$ per fase dari nilai awal $10\text{ hari}$, berapa hari target akhir setelah $2$ fase berturut-turut? <em>Kunci singkat:</em> Fase 1: $10 \times 0{,}8 = 8{,}0\text{ hari}$; Fase 2: $8{,}0 \times 0{,}8 = 6{,}4\text{ hari}$. <em>Latihan:</em> Mengapa 5S dan akurasi data harus dikerjakan sebelum kanban?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas urutan pelaksanaan perbaikan operasional tanpa membahas manajemen perubahan SDM luas.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Penyusunan dashboard harian rapat tier-1 dan tier-2</em> agar siap dipakai pada analisis <em>Daftar periksa kesiapan peluncuran lini atau produk baru (ramp-up)</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai proyek integrasi perangkat lunak ERP rumit ketika standar fisik dasar dan disiplin data lantai belum rapi.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa kesiapan peluncuran lini atau produk baru (ramp-up)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan tidak ada celah teknis, logistik, maupun K3 sebelum produksi massal dimulai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada celah teknis, logistik, maupun K3 sebelum produksi massal dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Daftar periksa kesiapan peluncuran lini atau produk baru (ramp-up).</li><li>Alur verifikasi teknis: Lakukan uji jalan berkecepatan target (run-at-rate) selama minimal $1$ shift; kemudian Siapkan tim respon cepat selama $2$ minggu awal ramp-up.</li><li>Langkah penentuan akhir: Siapkan tim respon cepat selama $2$ minggu awal ramp-up.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum melepaskan lini ke volume penuh, periksa kesiapan pasokan coil, keandalan cetakan, validasi aliran kanban, kapasitas gudang, kesiapan armada kirim, serta kepatuhan pengaman K3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji jalan berkecepatan target (run-at-rate) selama minimal $1$ shift; 2. Verifikasi seluruh item pada daftar periksa pra-produksi berstatus hijau; 3. Siapkan tim respon cepat selama $2$ minggu awal ramp-up.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji run-at-rate $4\text{ jam}$ untuk target $50\text{ unit/jam}$, lini menghasilkan $190$ unit baik dan $10$ unit cacat. Apakah target output tercapai dan berapa rasio mutunya? <em>Kunci singkat:</em> Target output total $200$ terpenuhi, tetapi unit baik hanya $190$ ($Q = 95\%$, perlu koreksi sebelum penuh). <em>Latihan:</em> Berapa tambahan menit uji agar unit baik mencapai $200$ pada laju sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas gerbang ramp-up operasional lini tanpa membahas prosedur persetujuan PPAP pelanggan rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Peta jalan implementasi perbaikan $90$ hari pertama</em> utuh, parameter di sini diteruskan ke <em>Pemeliharaan standar dan pencegahan kemunduran (sustainment)</em>. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewati uji run-at-rate demi mempercepat tanggal mulai pengiriman perdana.</p>

  </details>

  <details>
  <summary><h3>E. Pemeliharaan standar dan pencegahan kemunduran (sustainment)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga hasil perbaikan tetap hidup melalui audit standar dan pelatihan silang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga hasil perbaikan tetap hidup melalui audit standar dan pelatihan silang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemeliharaan standar dan pencegahan kemunduran (sustainment).</li><li>Alur verifikasi teknis: Perbarui SOP segera setiap kali metode kerja berubah; kemudian Jadwalkan audit singkat berlapis oleh supervisor dan manajer setiap minggu.</li><li>Titik kendali utama: standar kerja visual (SOP), matriks keterampilan operator (cross-training), dan audit berlapis (LPA) mengunci kinerja tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbaikan tanpa audit rutin akan perlahan kembali ke kebiasaan lama; standar kerja visual (SOP), matriks keterampilan operator (cross-training), dan audit berlapis (LPA) mengunci kinerja tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perbarui SOP segera setiap kali metode kerja berubah; 2. Pastikan minimal $2$ operator terlatih untuk tiap stasiun kritis; 3. Jadwalkan audit singkat berlapis oleh supervisor dan manajer setiap minggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini dengan $4$ stasiun kritis memiliki $1$ operator terlatih di masing-masing stasiun ($25\%$ cadangan). Jika ditargetkan minimal $2$ operator per stasiun untuk semua stasiun, berapa pelatihan tambahan yang dibutuhkan? <em>Kunci singkat:</em> $4 \times (2 - 1) = 4$ sesi sertifikasi silang. <em>Latihan:</em> Bagaimana matriks keterampilan membantu saat terjadi absensi mendadak?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas keberlanjutan standar operasional tanpa membahas sistem kompensasi SDM tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Daftar periksa kesiapan peluncuran lini atau produk baru (ramp-up)</em> dan mendasari keputusan pada <em>Penutup integrasi pabrik dan transisi menuju teknologi pemesinan</em>. <em>Sumber:</em> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap proyek selesai segera setelah target KPI tercapai satu minggu tanpa rencana audit berkelanjutan.</p>

  </details>

  <details>
  <summary><h3>F. Penutup integrasi pabrik dan transisi menuju teknologi pemesinan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merangkum pencapaian sistem produksi menyeluruh dan menghubungkannya ke pemrosesan presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum pencapaian sistem produksi menyeluruh dan menghubungkannya ke pemrosesan presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penutup integrasi pabrik dan transisi menuju teknologi pemesinan.</li><li>Alur verifikasi teknis: Tinjau kembali ketercapaian target OEE, Lead Time, WIP, dan OTIF terhadap baseline awal; kemudian Identifikasi stasiun komponen presisi yang membutuhkan kajian pemesinan lanjut.</li><li>Titik kendali utama: selanjutnya disiplin presisi mesin diulas di cabang pemesinan dan CNC (Buku 73).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari bongkar coil baja hingga penutupan pintu truk, keunggulan manufaktur lahir dari aliran cepat, variabilitas rendah, mutu terpasang, dan disiplin K3; selanjutnya disiplin presisi mesin diulas di cabang pemesinan dan CNC (Buku 73).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau kembali ketercapaian target OEE, Lead Time, WIP, dan OTIF terhadap baseline awal; 2. Dokumentasikan seluruh pelajaran penting sebagai standar pabrik; 3. Identifikasi stasiun komponen presisi yang membutuhkan kajian pemesinan lanjut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik berhasil memangkas lead time dari $10\text{ hari}$ ke $5\text{ hari}$ ($TH$ tetap $100\text{ unit/hari}$, harga pokok Rp 100.000/unit). Hitung pengurangan WIP dan pelepasan modal kerja. <em>Kunci singkat:</em> WIP turun dari $1.000$ ke $500$ unit; modal kerja lepas $= 500 \times 100.000 = \text{Rp } 50\text{ juta}$. <em>Latihan:</em> Bagaimana pengurangan lead time ini meningkatkan daya saing terhadap pelanggan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 72 dan menjembatani pembaca menuju cabang Teknologi Pemesinan dan CNC (Buku 73).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Pemeliharaan standar dan pencegahan kemunduran (sustainment)</em> ke tahap perancangan akhir. <em>Sumber:</em> Groover, M. P. (2016). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (4th ed., Global Ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup proyek studi kasus tanpa mendokumentasikan baseline dan hasil akhir sebagai acuan ekspansi lini berikutnya.</p>

  </details>

</details>
