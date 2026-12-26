<h1>Blueprint Buku 17: Biaya Kegagalan: Menghitung Kerugian dan Prioritas</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas ekonomi kegagalan mesin untuk membantu tim pemeliharaan dan rekayasa menetapkan prioritas perbaikan berbasis data: biaya langsung kegagalan (suku cadang, jasa perbaikan, lembur, pengiriman darurat) dan biaya tidak langsung (downtime produksi, cacat kualitas/scrap, penalti keterlambatan, risiko K3/reputasi); criticality ranking (peluang × konsekuensi) dan matriks prioritas risiko; prioritas tindakan berbasis biaya-manfaat (ROI, payback period, rasio B/C); dasar keputusan praktis antara perbaiki (repair) dan ganti (replace); serta pengantar risk-based prioritization menuju rumpun Manajemen Aset dan Rekayasa Pabrik. Buku ini TIDAK membahas akuntansi biaya penuh dan ERP (di luar cakupan seri ini), TIDAK membahas Life Cycle Cost (LCC) pembelian aset baru (milik Buku 43), dan TIDAK membahas analisis keandalan statistik lanjutan (milik rumpun Teknik Keandalan).</p>

<h2>Daftar Rujukan Utama</h2>
<ol>
  <li>Moubray, J. (1997). <em>Reliability-centered Maintenance</em> (ed. ke-2). New York, NY: Industrial Press. ISBN 978-0-8311-3146-3.</li>
  <li>Gulati, R. (2013). <em>Maintenance and Reliability Best Practices</em> (ed. ke-2). New York, NY: Industrial Press. ISBN 978-1-62198-553-2.</li>
  <li>Carlson, C. S. (2012). <em>Effective FMEAs: Achieving Safe, Reliable, and Economical Products and Processes using Failure Mode and Effects Analysis</em>. Hoboken, NJ: John Wiley & Sons. ISBN 978-1-118-00743-3.</li>
  <li>AIAG & VDA. (2019). <em>AIAG & VDA FMEA Handbook</em>. Southfield, MI: Automotive Industry Action Group. ISBN 978-1-60534-367-9.</li>
  <li>ISO. (2017). <em>ISO 15243:2017 - Rolling bearings - Damage and failures - Terms, characteristics and causes</em>. Geneva: International Organization for Standardization.</li>
</ol>

<h2>Daftar Bab Buku 17</h2>

<details>
<summary><h2>Bab 1: Peta Jalan Ekonomi Kegagalan dan Prioritas Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Bab 1 mencakup 6 subbab (A s.d. F) dengan fokus pada Peta Jalan Ekonomi Kegagalan dan Prioritas Perbaikan: Membedakan biaya perbaikan yang terlihat di faktur dari kerugian produksi tersembunyi yang jauh lebih besar hingga Menyediakan navigasi cepat seluruh materi dari komponen biaya hingga keputusan <em>repair vs replace</em>.</p>
<details>
<summary><h3>A. Mengapa Tagihan Bengkel Hanyalah Puncak Gunung Es</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.A: Membedakan biaya perbaikan yang terlihat di faktur dari kerugian produksi tersembunyi yang jauh lebih besar. Batas: Tidak membahas pembukuan jurnal akuntansi atau sistem <code>ERP</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan biaya perbaikan yang terlihat di faktur dari kerugian produksi tersembunyi yang jauh lebih besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya suku cadang dan upah mekanik mudah dihitung karena tercatat langsung.</li>
    <li>Kerugian <em>downtime</em>, <em>scrap</em> bahan baku, dan penalti pengiriman sering bernilai <code>5-10×</code> lebih besar.</li>
    <li>Manajemen menyetujui anggaran keandalan jauh lebih cepat bila melihat <strong>total kerugian kegagalan</strong>.</li>
    <li>Buku 17 menjembatani bahasa teknis kegagalan (Buku 15-16) ke bahasa bisnis pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya kegagalan: $C_{\text{tot}} = C_{\text{langsung}} + C_{\text{tidak langsung}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kejadian kritis wajib dicatat kedua komponen biayanya: kumpulkan faktur perbaikan lalu tambahkan jam henti × nilai produksi hilang per jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah motor <em>conveyor</em> gagal <code>4 jam</code>. Harga bantalan baru dan lembur hanya <code>Rp4 juta</code> (biaya langsung), tetapi produksi terhenti merugikan <code>Rp25 juta/jam</code> (<code>Rp100 juta</code>). Total kerugian adalah <code>Rp104 juta</code> (biaya tersembunyi <code>25×</code> biaya bengkel). Latihan: Berapa persen porsi biaya tidak langsung pada kejadian tersebut? Jawaban: <code>100 / 104 × 100% ≈ 96,2%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembukuan jurnal akuntansi atau sistem <code>ERP</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari peta cakupan pada awal buku dan menjadi landasan menuju Subbab 1.B. Merujuk Gulati (2013) Bab 1 & Bab 6 serta Moubray (1997) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kecil sebuah masalah hanya karena harga suku cadangnya murah.</p>
</details>
<details>
<summary><h3>B. Menghubungkan Buku 17 dengan Buku 15, Buku 16, dan FMEA</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.B: Memposisikan perhitungan biaya kegagalan sebagai penentu prioritas sesudah bukti fisik dan mode kerusakan teridentifikasi. Batas: Perhitungan statistik distribusi umur Weibull berada di rumpun Teknik Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memposisikan perhitungan biaya kegagalan sebagai penentu prioritas sesudah bukti fisik dan mode kerusakan teridentifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 15 mengamankan bukti fisik patahan.</li>
    <li>Buku 16 mendiagnosis mode kerusakan roda gigi dan bantalan.</li>
    <li>Buku 17 menghitung dampak finansialnya agar anggaran terbatas jatuh ke masalah paling mahal.</li>
    <li>Hasil peringkat risiko memperbarui prioritas tindakan pada dokumen <code>FMEA</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja terpadu: <code>Bukti (Buku 15)</code> $\rightarrow$ <code>Diagnosis (Buku 16)</code> $\rightarrow$ <code>Biaya &amp; Prioritas (Buku 17)</code> $\rightarrow$ <code>Tindakan Pencegahan (FMEA/PM)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hasil peringkat biaya tahunan untuk memilih <code>3-5</code> proyek perbaikan utama dari puluhan keluhan pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ada <code>12</code> temuan kegagalan dari Buku 16 namun anggaran perbaikan kuartal ini hanya cukup untuk <code>3</code> proyek, metode Buku 17 mengurutkannya berdasarkan risiko rupiah tahunan terbesar. Latihan: Jika <code>3</code> proyek teratas mewakili <code>75%</code> total kerugian, berapa persen kerugian yang masih tersisa di <code>9</code> proyek lain? Jawaban: <code>25%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan statistik distribusi umur Weibull berada di rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.A dan menjadi landasan menuju Subbab 1.C. Merujuk Carlson (2012) Bab 1 dan AIAG & VDA (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan proyek perbaikan berdasarkan keluhan yang paling keras suaranya bukan yang paling mahal biayanya.</p>
</details>
<details>
<summary><h3>C. Konsep Biaya Kegagalan Tahunan (Annualized Failure Cost)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.C: Mengubah satu kejadian perbaikan menjadi angka kerugian per tahun agar mudah dibandingkan antar mesin. Batas: Tidak menghitung nilai waktu uang (<em>NPV/IRR</em>) penuh yang dibahas pada analisis <code>LCC</code> Buku 43.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah satu kejadian perbaikan menjadi angka kerugian per tahun agar mudah dibandingkan antar mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan kecil yang terjadi <code>20×/tahun</code> bisa jauh lebih mahal daripada kegagalan besar <code>1×/5 tahun</code>.</li>
    <li>Rumus dasar mengalikan biaya per kejadian dengan frekuensi kejadian per tahun.</li>
    <li>Angka tahunan memudahkan perbandingan langsung dengan biaya proyek perbaikan atau <em>upgrade</em>.</li>
    <li>Selalu cantumkan asumsi frekuensi (berbasis data historis <code>12-24 bulan</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya kegagalan tahunan: $C_{\text{thn}} = f \times C_{\text{kejadian}}$, dengan $f$ frekuensi rata-rata kejadian per tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil riwayat kejadian dari log <em>CMMS</em> <code>12</code> bulan terakhir; bila datanya terlalu pendek, gunakan taksiran konservatif <code>24</code> bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Masalah <code>A</code> merugikan <code>Rp8 juta</code> tetapi terjadi <code>15×/tahun</code> (<code>Rp120 juta/tahun</code>). Masalah <code>B</code> merugikan <code>Rp90 juta</code> tetapi hanya <code>1×/tahun</code> (<code>Rp90 juta/tahun</code>). Masalah <code>A</code> lebih mahal <code>Rp30 juta/tahun</code>. Latihan: Hitung <code>C_thn</code> untuk kebocoran <em>seal</em> bernilai <code>Rp3,5 juta</code> yang terjadi <code>12×/tahun</code>! Jawaban: <code>Rp42 juta/tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung nilai waktu uang (<em>NPV/IRR</em>) penuh yang dibahas pada analisis <code>LCC</code> Buku 43.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.B dan menjadi landasan menuju Subbab 1.D. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan biaya <em>per satu kejadian</em> tanpa mengalikan dengan seberapa sering masalah itu berulang.</p>
</details>
<details>
<summary><h3>D. Enam Kategori Konsekuensi Kegagalan Menurut Pendekatan RCM</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.D: Memastikan perhitungan kerugian tidak hanya melihat uang tunai, melainkan juga risiko K3 dan lingkungan. Batas: Penerapan penuh <em>RCM</em> untuk seluruh pabrik dirujuk ke rumpun Teknik Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan perhitungan kerugian tidak hanya melihat uang tunai, melainkan juga risiko K3 dan lingkungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Keselamatan jiwa dan cedera personel (prioritas tertinggi).</li>
    <li>2. Dampak lingkungan (tumpahan oli/kimia, emisi, denda regulasi).</li>
    <li>3. Kehilangan produksi (<em>operational downtime</em>).</li>
    <li>4. Penurunan mutu produk (<em>scrap/rework</em>).</li>
    <li>5. Kerusakan sekunder pada peralatan lain.</li>
    <li>6. Biaya langsung perbaikan (<em>maintenance cost</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki konsekuensi <code>RCM</code> (<code>Moubray, 1997</code>) meletakkan risiko K3 dan lingkungan <strong>di atas</strong> sekadar perhitungan efisiensi biaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saring dulu apakah suatu kegagalan memiliki konsekuensi K3/lingkungan berat; jika ya, wajib ditangani tanpa menunggu <em>payback</em> finansial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Katup pengaman bertekanan (<em>relief valve</em>) hampir tidak pernah rusak, tetapi jika gagal dapat menimbulkan cedera berat. Ia tetap mendapat prioritas tertinggi meski biaya perbaikan fisiknya kecil. Latihan: Mengapa kegagalan <em>tersembunyi</em> (<em>hidden failure</em>) pada alat pengaman sangat berbahaya? Jawaban: Karena tidak langsung terasa sampai keadaan darurat benar-benar terjadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan penuh <em>RCM</em> untuk seluruh pabrik dirujuk ke rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.C dan menjadi landasan menuju Subbab 1.E. Merujuk Moubray (1997) Bab 5 tentang konsekuensi kegagalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbaikan alat keselamatan murah karena dianggap tidak langsung menghasilkan pendapatan.</p>
</details>
<details>
<summary><h3>E. Memisahkan Estimasi Kasar (Order of Magnitude) dari Data Presisi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.E: Menjelaskan kapan estimasi cepat cukup untuk mengambil keputusan tanpa menunggu laporan keuangan sempurna. Batas: Audit keuangan penuh berada di ranah akuntansi perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan estimasi cepat cukup untuk mengambil keputusan tanpa menunggu laporan keuangan sempurna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan prioritas bengkel sering cukup dengan akurasi <code>±20-30%</code>.</li>
    <li>Jangan menunda tindakan pencegahan penting hanya demi berdebat selisih angka <code>1-2%</code>.</li>
    <li>Gunakan data aktual untuk dua komponen terbesar: jam <em>downtime</em> dan harga suku cadang utama.</li>
    <li>Catat sumber asumsi secara transparan agar mudah diaudit manajemen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip <em>decision-grade accuracy</em>: presisi estimasi cukup tajam selama mampu membedakan mana proyek layak dan tidak layak secara tegas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan label sumber angka di setiap hitungan: <code>[Aktual Faktur]</code>, <code>[Rata-rata CMMS]</code>, atau <code>[Estimasi Operasi]</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rasio manfaat-biaya proyek adalah <code>B/C = 8,0</code>, selisih taksiran biaya <code>±20%</code> masih menempatkan proyek di kisaran <code>6,4 - 9,6</code> (tetap jelas sangat layak). Latihan: Kapan ketelitian tinggi mutlak diperlukan? Jawaban: Saat rasio <code>B/C</code> proyek sangat tipis di dekat batas <code>1,0 - 1,2</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit keuangan penuh berada di ranah akuntansi perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.D dan menjadi landasan menuju Subbab 1.F. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti mengambil keputusan berbulan-bulan akibat <em>analysis paralysis</em> mengejar desimal tak berarti.</p>
</details>
<details>
<summary><h3>F. Peta Jalur Belajar Buku 17 (Bab 2 hingga Bab 20)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.F: Menyediakan navigasi cepat seluruh materi dari komponen biaya hingga keputusan <em>repair vs replace</em>. Batas: Panduan navigasi internal Buku 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan navigasi cepat seluruh materi dari komponen biaya hingga keputusan <em>repair vs replace</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bab 2-5: biaya langsung, biaya tidak langsung, <em>criticality ranking</em>, dan rasio kelayakan (<code>B/C</code>, <code>ROI</code>, <code>Payback</code>).</li>
    <li>Bab 6-9: <em>repair vs replace</em>, Pareto & <em>RBP</em>, latihan hitung terpadu, dan studi kasus.</li>
    <li>Bab 10-14: templat laporan, risiko K3/lingkungan, stok kritis, <em>MTTR</em>, dan pengumpulan data <em>CMMS</em>.</li>
    <li>Bab 15-20: skenario lintas industri, komunikasi & audit cepat, biaya tenaga kerja, studi kasus komparatif lintas aset, dan glosarium.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur buku terbagi dalam empat blok: Komponen Biaya (<code>Bab 2-3</code>), Peringkat & Kelayakan (<code>Bab 4-5</code>), Keputusan Aset, Pareto & Latihan (<code>Bab 6-9</code>), dan Tata Kelola, Risiko, Pendukung & Sintesis (<code>Bab 10-20</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembaca yang baru menyusun proposal anggaran perbaikan dapat langsung menuju Bab 5 dan memakai templat Bab 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengikuti urutan Bab 2-10 menghasilkan angka kerugian dan peringkat prioritas yang siap dipresentasikan dalam rapat manajemen dalam <code>&lt; 1 hari kerja</code>. Latihan: Bab mana yang memuat panduan <em>repair vs replace</em>? Jawaban: Bab 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan navigasi internal Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.E dan menjadi landasan menuju Subbab 2.A. Merujuk Gulati (2013) dan Moubray (1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengusulkan ganti mesin baru tanpa menghitung biaya langsung dan <em>downtime</em> terlebih dahulu.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Biaya Langsung Kegagalan (Direct Failure Costs)</h2></summary>
<p><strong>Catatan:</strong> Bab 2 mencakup 5 subbab (A s.d. E) dengan fokus pada Biaya Langsung Kegagalan (Direct Failure Costs): Menghitung pengeluaran tunai material saat terjadi kerusakan tak terencana hingga Menyatukan keempat komponen biaya langsung ke dalam satu format pelaporan ringkas.</p>
<details>
<summary><h3>A. Biaya Suku Cadang, Konsumabel, dan Pengiriman Darurat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.A: Menghitung pengeluaran tunai material saat terjadi kerusakan tak terencana. Batas: Tidak membahas akuntansi depresiasi stok gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pengeluaran tunai material saat terjadi kerusakan tak terencana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga beli bantalan, poros, roda gigi, <em>seal</em>, dan komponen pendukung lain.</li>
    <li>Bahan habis pakai: oli baru, gemuk, <em>cleaner</em>, lap, kawat las, <em>shim</em>.</li>
    <li>Biaya kirim kilat (<em>expedite freight</em>) yang sering <code>2-5×</code> lebih mahal dari pengiriman normal.</li>
    <li>Potongan diskon atau biaya <em>handling</em> gudang bila ada.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya material insiden: $C_{\text{mat}} = \sum (q_i \times p_i) + C_{\text{kons}} + C_{\text{kirim}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil nilai pengeluaran aktual dari dokumen <em>Work Order</em> atau <em>Purchase Order</em> darurat terkait kejadian tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Harga <code>1</code> bantalan khusus <code>Rp6 juta</code>, oli + <em>seal</em> <code>Rp2 juta</code>, dan biaya kirim udara kilat dari kota lain <code>Rp4 juta</code> sehingga $C_{\text{mat}} = 6 + 2 + 4 = \text{Rp}12\text{ juta}$. Latihan: Berapa persen porsi biaya kirim kilat dari total biaya material tersebut? Jawaban: <code>4 / 12 × 100% ≈ 33,3%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akuntansi depresiasi stok gudang.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.F dan menjadi landasan menuju Subbab 2.B. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan biaya oli baru dan ongkos kirim kilat dalam hitungan suku cadang.</p>
</details>
<details>
<summary><h3>B. Biaya Tenaga Kerja Internal dan Lembur (Overtime)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.B: Menghitung biaya jam kerja teknisi pemeliharaan yang terserap untuk perbaikan darurat. Batas: Perhitungan lembur mengikuti ketentuan ketenagakerjaan masing-masing pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung biaya jam kerja teknisi pemeliharaan yang terserap untuk perbaikan darurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan tarif jam kerja <em>fully loaded</em> (gaji pokok + tunjangan), bukan hanya gaji bersih.</li>
    <li>Pisahkan jam kerja reguler dan jam lembur (<code>1,5×</code> atau <code>2×</code> tarif normal).</li>
    <li>Sertakan waktu tunggu, persiapan <em>LOTO</em>, uji coba, dan pembersihan area kerja.</li>
    <li>Tambahkan biaya koordinasi supervisor bila memakan waktu signifikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya tenaga kerja: $C_{\text{tk}} = \big[(h_{\text{reg}} \times r_{\text{reg}}) + (h_{\text{ot}} \times r_{\text{ot}})\big] \times n_{\text{orang}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan jumlah orang × durasi perbaikan (termasuk persiapan dan uji coba) × tarif per jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><code>3</code> teknisi bekerja lembur <code>4 jam</code> masing-masing dengan tarif lembur <code>Rp150.000/jam</code>: $C_{\text{tk}} = 3 \times 4 \times 150.000 = \text{Rp}1.800.000$. Latihan: Jika ada tambahan <code>2 jam</code> reguler (<code>Rp90.000/jam</code>) untuk <code>2</code> teknisi keesokan pagi saat uji beban, berapa total biaya tenaga kerjanya? Jawaban: <code>1.800.000 + (2 × 2 × 90.000) = Rp2.160.000</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan lembur mengikuti ketentuan ketenagakerjaan masing-masing pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 2.A dan menjadi landasan menuju Subbab 2.C. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jam kerja teknisi internal 'gratis' karena gaji tetap dibayar bulanan.</p>
</details>
<details>
<summary><h3>C. Biaya Kontraktor Eksternal, Sewa Alat, dan Uji Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.C: Mencatat seluruh pengeluaran jasa luar yang diperlukan untuk menyelesaikan kegagalan. Batas: Tidak membahas negosiasi kontrak payung tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencatat seluruh pengeluaran jasa luar yang diperlukan untuk menyelesaikan kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jasa spesialis luar (<em>laser alignment</em>, bubut ulang <em>housing</em>, pengelasan khusus).</li>
    <li>Sewa <em>crane</em>, <em>forklift</em>, atau alat <em>induction heater</em> darurat.</li>
    <li>Biaya uji laboratorium kegagalan (<strong>Buku 15/52</strong>) atau kalibrasi ulang.</li>
    <li>Biaya panggilan darurat akhir pekan (<em>emergency call-out fee</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total jasa luar: $C_{\text{jasa}} = C_{\text{kontraktor}} + C_{\text{sewa}} + C_{\text{lab}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan seluruh faktur vendor luar yang terbit khusus untuk menangani kejadian tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>gearbox</em> besar, sewa <em>crane</em> <code>Rp7 juta</code>, jasa bubut <em>housing</em> <code>Rp5 juta</code>, dan jasa <em>laser alignment</em> <code>Rp3 juta</code> menghasilkan $C_{\text{jasa}} = \text{Rp}15\text{ juta}$. Latihan: Berapa persentase kenaikan biaya jasa bila akhir pekan dikenai biaya tambahan darurat <code>30%</code> pada jasa bubut? Jawaban: Tambahan <code>0,30 × 5 = Rp1,5 juta</code> (total <code>Rp16,5 juta</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi kontrak payung tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 2.B dan menjadi landasan menuju Subbab 2.D. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya sewa <em>crane</em> atau alat berat saat menghitung total biaya perbaikan.</p>
</details>
<details>
<summary><h3>D. Biaya Pengelolaan Limbah dan Pembersihan Tumpahan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.D: Memasukkan biaya lingkungan langsung yang muncul saat oli, gemuk, atau sisa rusak harus dibuang. Batas: Regulasi hukum limbah B3 mengacu pada aturan lingkungan nasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasukkan biaya lingkungan langsung yang muncul saat oli, gemuk, atau sisa rusak harus dibuang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tumpahan oli <em>gearbox</em> memerlukan <em>absorbent pad</em> dan tenaga pembersih.</li>
    <li>Oli bekas dan filter terkontaminasi tergolong limbah B3 yang berbayar saat dikelola pihak ketiga.</li>
    <li>Limbah <em>scrap</em> logam berat kadang memiliki nilai jual kembali (<em>salvage value</em>) yang mengurangi sedikit biaya bersih.</li>
    <li>Catat biaya bersih: biaya buang dikurangi nilai jual <em>scrap</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya bersih limbah: $C_{\text{limbah}} = C_{\text{pembersihan}} + C_{\text{buang}} - V_{\text{scrap}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tarif pengelolaan limbah B3 per liter/kg dari departemen lingkungan pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembersihan tumpahan oli <code>150 L</code> memakan biaya bahan & disposal <code>Rp3 juta</code>, sementara penjualan besi tua poros bekas menghasilkan <code>Rp0,5 juta</code>; biaya bersihnya <code>Rp2,5 juta</code>. Latihan: Mengapa nilai jual besi tua jarang menutupi biaya perbaikan? Jawaban: Karena nilai material mentah sangat kecil dibanding nilai rekayasa dan jam produksi yang hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Regulasi hukum limbah B3 mengacu pada aturan lingkungan nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 2.C dan menjadi landasan menuju Subbab 2.E. Merujuk Moubray (1997) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang oli bekas bercampur serpih logam tanpa memperhitungkan biaya pengelolaan resminya.</p>
</details>
<details>
<summary><h3>E. Menyusun Rekap Biaya Langsung per Work Order</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.E: Menyatukan keempat komponen biaya langsung ke dalam satu format pelaporan ringkas. Batas: Tidak menggantikan pembukuan buku besar keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan keempat komponen biaya langsung ke dalam satu format pelaporan ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlahkan: Material + Tenaga Kerja + Jasa Luar + Limbah Bersih.</li>
    <li>Kaitkan seluruh biaya ke nomor aset (<em>Asset Tag</em>) dan kode mode kegagalan.</li>
    <li>Bandingkan total biaya langsung terhadap rata-rata perbaikan normal aset tersebut.</li>
    <li>Simpan di sistem <em>CMMS</em> atau tabel spreadsheet tahunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus rekap: $C_{\text{langsung}} = C_{\text{mat}} + C_{\text{tk}} + C_{\text{jasa}} + C_{\text{limbah}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap <em>Work Order</em> kerusakan kritis tidak ditutup sebelum keempat angka biaya langsung terisi lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggabungkan contoh sebelumnya: <code>Rp12 juta</code> (material) + <code>Rp2,16 juta</code> (tenaga kerja) + <code>Rp15 juta</code> (jasa) + <code>Rp2,5 juta</code> (limbah bersih) = <code>Rp31,66 juta</code>. Latihan: Komponen mana yang menyumbang porsi terbesar pada rekap tersebut? Jawaban: Jasa luar (<code>15 / 31,66 ≈ 47,4%</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembukuan buku besar keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 2.D dan menjadi landasan menuju Subbab 3.A. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup <em>Work Order</em> dengan kolom biaya kosong sehingga riwayat tahunan pabrik selalu timpang.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Biaya Tidak Langsung: Downtime, Kualitas, dan Reputasi</h2></summary>
<p><strong>Catatan:</strong> Bab 3 mencakup 5 subbab (A s.d. E) dengan fokus pada Biaya Tidak Langsung: Downtime, Kualitas, dan Reputasi: Menetapkan metode jujur menghitung kerugian produksi terhenti agar tidak menggelembungkan atau mengecilkan angka hingga Menggunakan rasio sederhana untuk melihat apakah suatu kegagalan bersifat 'mahal di bengkel' atau 'mahal di produksi'.</p>
<details>
<summary><h3>A. Menghitung Biaya Downtime Produksi per Jam</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.A: Menetapkan metode jujur menghitung kerugian produksi terhenti agar tidak menggelembungkan atau mengecilkan angka. Batas: Perhitungan akuntansi biaya penuh perusahaan di luar cakupan buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan metode jujur menghitung kerugian produksi terhenti agar tidak menggelembungkan atau mengecilkan angka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan nilai <em>lost margin</em> (keuntungan kotor hilang per jam), bukan semata harga jual total, bila ada bahan baku tak terpakai.</li>
    <li>Bila kapasitas pabrik penuh (<em>sold-out</em>), kehilangan jam produksi tidak bisa dikejar kembali.</li>
    <li>Bila ada stok penyangga (<em>buffer</em>) atau jam cadangan, kerugian bisa lebih rendah dari tarif puncak.</li>
    <li>Sepakati angka standar <code>Rp/jam downtime</code> bersama tim keuangan dan produksi sekali setahun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya <em>downtime</em> murni: $C_{\text{dt}} = t_{\text{henti}} \times r_{\text{dt}}$, dengan $t_{\text{henti}}$ durasi kehilangan produksi (jam) dan $r_{\text{dt}}$ tarif kerugian produksi (<code>Rp/jam</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konfirmasi selalu apakah mesin berada di <em>bottleneck</em> (langsung menghentikan lini) atau memiliki unit cadangan (<em>redundant</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika lini <em>bottleneck</em> menghasilkan <code>200 unit/jam</code> dengan margin kontribusi <code>Rp80.000/unit</code>, maka $r_{\text{dt}} = 200 \times 80.000 = \text{Rp}16\text{ juta/jam}$. Henti selama <code>5 jam</code> merugikan <code>Rp80 juta</code>. Latihan: Berapa kerugian jika durasi henti berhasil dipangkas menjadi <code>3,5 jam</code>? Jawaban: <code>3,5 × 16 = Rp56 juta</code> (hemat <code>Rp24 juta</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan akuntansi biaya penuh perusahaan di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 2.E dan menjadi landasan menuju Subbab 3.B. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tarif <code>Rp/jam</code> yang sama untuk mesin <em>bottleneck</em> dan mesin cadangan yang punya waktu menganggur.</p>
</details>
<details>
<summary><h3>B. Biaya Kehilangan Energi dan Start-Up Ulang Lini</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.B: Memasukkan pemborosan listrik, uap, atau gas saat mesin kembali dipanaskan atau dijalankan ulang. Batas: Manajemen energi pabrik lengkap berada pada rumpun Manajemen Energi dan Utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasukkan pemborosan listrik, uap, atau gas saat mesin kembali dipanaskan atau dijalankan ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak pabrik proses (oven, <em>extruder</em>, <em>kiln</em>, <em>boiler</em>) butuh berjam-jam pemanasan ulang setelah berhenti.</li>
    <li>Selama <em>ramp-up</em>, energi terus terpakai sementara output belum layak jual.</li>
    <li>Tarif listrik beban puncak (<em>peak demand penalty</em>) juga bisa naik saat semua mesin menyala serentak.</li>
    <li>Gabungkan jam <em>ramp-up</em> ke dalam hitungan kerugian tidak langsung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu terdampak efektif: $t_{\text{ef}} = t_{\text{perbaikan}} + t_{\text{ramp-up}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selisih waktu sejak tombol <em>start</em> ditekan hingga produk pertama kembali lolos mutu spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>extruder</em> selesai diperbaiki dalam <code>2 jam</code>, namun butuh <code>1 jam</code> tambahan untuk memanaskan barel hingga stabil. Total waktu hilang adalah <code>3 jam</code> (50% lebih lama dari catatan jam kerja mekanik!). Latihan: Jika tarif energi pemanasan ulang <code>Rp2 juta/jam</code>, berapa biaya energi ekstra selama <code>1 jam</code> tersebut? Jawaban: <code>Rp2 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen energi pabrik lengkap berada pada rumpun Manajemen Energi dan Utilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 3.A dan menjadi landasan menuju Subbab 3.C. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung <em>downtime</em> hanya dari waktu tangan mekanik bekerja tanpa memasukkan waktu stabilisasi proses.</p>
</details>
<details>
<summary><h3>C. Biaya Cacat Kualitas, Scrap, dan Rework Akibat Kegagalan Mesin</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.C: Menghitung nilai produk setengah jadi yang rusak ketika mesin melambat, bergetar, atau berhenti mendadak. Batas: Metodologi <em>Cost of Poor Quality (COPQ)</em> penuh berada di disiplin Teknik Industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai produk setengah jadi yang rusak ketika mesin melambat, bergetar, atau berhenti mendadak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat mesin rusak mendadak, bahan yang sedang berada di dalam mesin sering menjadi <em>scrap</em>.</li>
    <li>Mesin yang sudah aus (misal bantalan longgar) memproduksi dimensi keluar toleransi sebelum benar-benar mati.</li>
    <li>Sertakan biaya bahan baku rusak, jam kerja ulang (<em>rework</em>), dan biaya pemilahan inspeksi.</li>
    <li>Ini sering menjadi komponen biaya tidak langsung terbesar kedua setelah <em>downtime</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya mutu kegagalan: $C_{\text{mutu}} = (q_{\text{scrap}} \times c_{\text{unit}}) + (q_{\text{rework}} \times c_{\text{rework}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Minta jumlah <em>reject/scrap</em> khusus pada jam terjadinya gangguan mesin dari laporan tim produksi/QC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gangguan tekanan pompa menyebabkan <code>150</code> produk rusak (<code>Rp120.000/unit</code>) dan <code>50</code> produk perlu <em>rework</em> (<code>Rp30.000/unit</code>). Total $C_{\text{mutu}} = (150 \times 120.000) + (50 \times 30.000) = \text{Rp}19{,}5\text{ juta}$. Latihan: Berapa persen kenaikan jumlah biaya mutu jika <em>scrap</em> naik menjadi <code>200</code> unit? Jawaban: Kenaikan <code>6 / 19,5 × 100% ≈ 30,8%</code> (tambahan <code>50 × 120.000 = Rp6 juta</code>, total <code>Rp25,5 juta</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Metodologi <em>Cost of Poor Quality (COPQ)</em> penuh berada di disiplin Teknik Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 3.B dan menjadi landasan menuju Subbab 3.D. Merujuk Carlson (2012) dan AIAG & VDA (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan laporan <em>scrap</em> produksi dari laporan kerusakan mesin penyebabnya.</p>
</details>
<details>
<summary><h3>D. Biaya Penalti Keterlambatan, Lembur Produksi, dan Reputasi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.D: Mengenali dampak komersial lanjutan bila <em>downtime</em> membuat jadwal pengiriman pelanggan meleset. Batas: Tidak membahas perhitungan pemasaran/valuasi merek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali dampak komersial lanjutan bila <em>downtime</em> membuat jadwal pengiriman pelanggan meleset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Denda keterlambatan kontrak (<em>liquidated damages</em>) sesuai perjanjian pelanggan.</li>
    <li>Biaya kirim udara darurat untuk mengejar tenggat pengiriman produk jadi.</li>
    <li>Lembur lini produksi di akhir pekan untuk mengejar kekurangan volume.</li>
    <li>Risiko kehilangan pesanan ulang (<em>churn</em>) yang sulit dikuantifikasi namun sangat nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya komersial: $C_{\text{kom}} = C_{\text{denda}} + C_{\text{kirim jadi}} + C_{\text{lembur prod}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai kontrak nyata untuk denda/kirim cepat; untuk risiko reputasi, beri skor kualitatif tinggi pada peringkat kritisitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Demi mengejar keterlambatan pengiriman <code>1 hari</code> akibat <em>gearbox</em> macet, perusahaan membayar kirim kilat produk jadi sebesar <code>Rp18 juta</code> plus lembur produksi <code>Rp6 juta</code> (<code>Rp24 juta</code> tambahan). Latihan: Mengapa risiko kehilangan pelanggan sering lebih baik dimasukkan ke skor <strong>Severity</strong> kualitatif daripada menebak angka rupiah fiktif? Jawaban: Karena nilai kehilangan pelanggan jangka panjang sulit dihitung pasti namun dampaknya sangat besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan pemasaran/valuasi merek.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 3.C dan menjadi landasan menuju Subbab 3.E. Merujuk Moubray (1997) Bab 5 dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh kerugian berhenti begitu tombol hijau mesin kembali menyala.</p>
</details>
<details>
<summary><h3>E. Membandingkan Rasio Biaya Tidak Langsung terhadap Biaya Langsung</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.E: Menggunakan rasio sederhana untuk melihat apakah suatu kegagalan bersifat 'mahal di bengkel' atau 'mahal di produksi'. Batas: Ringkasan operasional Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan rasio sederhana untuk melihat apakah suatu kegagalan bersifat 'mahal di bengkel' atau 'mahal di produksi'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio pengali <em>multiplier</em>: $M = C_{\text{tidak langsung}} / C_{\text{langsung}}$.</li>
    <li>Nilai $M$ pada mesin <em>bottleneck</em> industri manufaktur sering berada di kisaran <code>3×</code> hingga <code>15×</code>.</li>
    <li>Rasio tinggi membuktikan pentingnya fokus pada percepatan diagnosis (<em>MTTR</em>) dan pencegahan dini.</li>
    <li>Rasio rendah (<code>&lt; 1</code>) menandakan komponen mahal namun produksi mudah dialihkan ke mesin lain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengali dampak kegagalan: $M = C_{\text{tidak langsung}} / C_{\text{langsung}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $M$ untuk <code>5</code> kegagalan terbesar tahunan pabrik guna membuktikan nilai bisnis departemen keandalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya langsung perbaikan <code>Rp20 juta</code> dan biaya tidak langsung <code>Rp140 juta</code>, maka $M = 140/20 = 7{,}0$. Artinya setiap Rp1 perbaikan darurat membawa Rp7 kerugian produksi tersembunyi. Latihan: Jika $M = 0{,}5$ (<code>C_tl = Rp10 juta</code>, <code>C_l = Rp20 juta</code>), apa arti praktisnya? Jawaban: Perbaikan fisik lebih mahal daripada dampak <em>downtime</em> (biasanya pada aset non-kritis atau punya cadangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 3.D dan menjadi landasan menuju Subbab 4.A. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>multiplier</em> tetap tunggal (<code>misal 5×</code>) secara buta untuk semua aset pabrik tanpa menghitung data nyata.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Criticality Ranking: Peluang × Konsekuensi</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mencakup 5 subbab (A s.d. E) dengan fokus pada Criticality Ranking: Peluang × Konsekuensi: Menjelaskan cara merangking ratusan mesin atau mode kegagalan agar sumber daya fokus ke titik paling berisiko hingga Menunjukkan cara menguji apakah peringkat matriks <code>5×5</code> selaras dengan angka uang nyata.</p>
<details>
<summary><h3>A. Prinsip Dasar Skor Kritisitas (Risk = Likelihood × Consequence)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.A: Menjelaskan cara merangking ratusan mesin atau mode kegagalan agar sumber daya fokus ke titik paling berisiko. Batas: Metodologi lengkap <em>RPN/Action Priority</em> <code>AIAG &amp; VDA FMEA</code> dibahas pada buku FMEA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara merangking ratusan mesin atau mode kegagalan agar sumber daya fokus ke titik paling berisiko.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kritisitas menggabungkan seberapa <strong>sering</strong> gagal (<em>Likelihood/Probability</em>) dan seberapa <strong>parah</strong> dampaknya (<em>Consequence</em>).</li>
    <li>Aset yang jarang gagal namun berdampak katastropik tetap masuk peringkat tinggi.</li>
    <li>Aset yang sering gagal namun berdampak kecil juga dapat naik karena akumulasi kerugian.</li>
    <li>Peringkat ini menjadi dasar jadwal <em>PM</em>, stok suku cadang, dan prioritas proyek perbaikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kritisitas dasar: $R = L \times C$, dengan skala simetris (misal <code>1-5</code>, sehingga $R$ berkisar <code>1</code> hingga <code>25</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan definisi tertulis untuk tiap angka <code>1</code> s.d. <code>5</code> agar penilaian antar departemen tetap konsisten dan objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin <code>X</code> memiliki peluang <code>4</code> dan konsekuensi <code>4</code> ($R = 16$). Mesin <code>Y</code> memiliki peluang <code>2</code> dan konsekuensi <code>5</code> ($R = 10$). Mesin <code>X</code> diprioritaskan lebih dulu kecuali konsekuensi <code>5</code> pada <code>Y</code> menyangkut nyawa manusia. Latihan: Berapa skor maksimum pada matriks <code>5 × 5</code>? Jawaban: $5 \times 5 = 25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Metodologi lengkap <em>RPN/Action Priority</em> <code>AIAG &amp; VDA FMEA</code> dibahas pada buku FMEA.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 3.E dan menjadi landasan menuju Subbab 4.B. Merujuk Carlson (2012) Bab 3 dan Moubray (1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan skala <code>1-5</code> tanpa definisi angka rupiah atau jam <em>downtime</em> sehingga tiap orang menilai semaunya.</p>
</details>
<details>
<summary><h3>B. Menyusun Skala Objektif Peluang (1–5) Berbasis Frekuensi Aktual</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.B: Menerjemahkan rentang frekuensi kegagalan tahunan menjadi skor peluang <code>1-5</code> yang konsisten. Batas: Skala dapat disesuaikan bila pabrik memiliki ribuan aset atau siklus musiman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan rentang frekuensi kegagalan tahunan menjadi skor peluang <code>1-5</code> yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skor <code>1</code> (<em>Sangat Jarang</em>): <code>&lt; 1</code> kejadian per <code>5 tahun</code> (<code>&lt; 0,2/thn</code>).</li>
    <li>Skor <code>2</code> (<em>Jarang</em>): <code>1</code> kejadian per <code>2-5 tahun</code> (<code>0,2-0,5/thn</code>).</li>
    <li>Skor <code>3</code> (<em>Sedang</em>): <code>1</code> kejadian per <code>1-2 tahun</code> (<code>0,5-1/thn</code>).</li>
    <li>Skor <code>4</code> (<em>Sering</em>): <code>2-4</code> kejadian per tahun.</li>
    <li>Skor <code>5</code> (<em>Sangat Sering</em>): <code>&gt; 4</code> kejadian per tahun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalibrasi skala frekuensi menggunakan data aktual <em>CMMS</em> <code>12-24</code> bulan terakhir agar skor tidak bersifat tebakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan tabel acuan skor frekuensi ini sebagai standar baku di semua rapat evaluasi keandalan pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pompa yang gagal <code>3</code> kali dalam <code>12</code> bulan terakhir langsung mendapat skor peluang <code>4 (Sering)</code>. Latihan: Berapa skor peluang untuk <em>gearbox</em> yang tercatat gagal <code>1</code> kali selama <code>4</code> tahun operasi? Jawaban: Skor <code>2 (Jarang)</code>, yakni <code>0,25</code> kejadian/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Skala dapat disesuaikan bila pabrik memiliki ribuan aset atau siklus musiman.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 4.A dan menjadi landasan menuju Subbab 4.C. Merujuk Gulati (2013) dan AIAG & VDA (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi skor peluang <code>5</code> karena ada satu kejadian buruk minggu lalu yang masih membekas di ingatan (<em>recency bias</em>).</p>
</details>
<details>
<summary><h3>C. Menyusun Skala Objektif Konsekuensi (1–5) Berbasis Rupiah & K3</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.C: Mengikat skor dampak <code>1-5</code> pada rentang kerugian rupiah nyata serta kriteria keselamatan kerja. Batas: Ambang nominal rupiah harus disetujui manajemen pabrik masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengikat skor dampak <code>1-5</code> pada rentang kerugian rupiah nyata serta kriteria keselamatan kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skor <code>1</code> (<em>Ringan</em>): <code>&lt; Rp5 juta</code>, nol cedera, nol henti lini.</li>
    <li>Skor <code>2</code> (<em>Kecil</em>): <code>Rp5-25 juta</code>, henti <code>&lt; 2 jam</code>, tanpa dampak K3.</li>
    <li>Skor <code>3</code> (<em>Sedang</em>): <code>Rp25-100 juta</code>, henti <code>2-8 jam</code>, cedera P3K ringan.</li>
    <li>Skor <code>4</code> (<em>Berat</em>): <code>Rp100-500 juta</code>, henti <code>8-24 jam</code>, cedera medis.</li>
    <li>Skor <code>5</code> (<em>Kritis/Katastropik</em>): <code>&gt; Rp500 juta</code>, henti <code>&gt; 24 jam</code>, atau risiko cedera berat/lingkungan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan konsekuensi <strong>tertinggi</strong> di antara dimensi K3, lingkungan, <em>downtime</em>, dan biaya perbaikan (aturan <em>worst-case domain</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan ambang rupiah sesuai skala bisnis pabrik (angka di atas adalah contoh pabrik menengah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kebocoran uap kecil hanya menelan biaya perbaikan <code>Rp3 juta</code> (skor biaya <code>1</code>), namun berpotensi menyebabkan luka bakar serius (skor K3 <code>4</code>), maka skor konsekuensi yang wajib dipakai adalah <strong><code>4</code></strong>. Latihan: Dimensi mana yang menang bila biaya <code>Rp15 juta</code> (skor <code>2</code>) dan henti produksi <code>10 jam</code> (skor <code>4</code>)? Jawaban: Skor <code>4</code> (dimensi terparah).</p>
  <h4>Batas Cakupan</h4>
  <p>Ambang nominal rupiah harus disetujui manajemen pabrik masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 4.B dan menjadi landasan menuju Subbab 4.D. Merujuk Moubray (1997) Bab 5 dan Carlson (2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan skor K3 tinggi dengan skor biaya rendah sehingga risiko keselamatan terlihat kecil.</p>
</details>
<details>
<summary><h3>D. Membaca Matriks Risiko 5×5 dan Zona Warna Tindakan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.D: Membagi skor hasil perkalian menjadi tiga zona prioritas jelas untuk mempercepat keputusan. Batas: Tidak membahas <em>FMEA Action Priority (AP)</em> tabel 3-dimensi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membagi skor hasil perkalian menjadi tiga zona prioritas jelas untuk mempercepat keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>Merah / Kritis (15-25)</code> atau konsekuensi <code>5</code>: wajib tindakan segera dan pantauan manajemen.</li>
    <li><code>Kuning / Sedang (6-12)</code>: jadwalkan perbaikan terencana dan pemantauan rutin.</li>
    <li><code>Hijau / Rendah (1-5)</code>: kelola dengan perawatan dasar (<em>run-to-failure</em> bila non-K3).</li>
    <li>Aturan khusus: konsekuensi K3/lingkungan <code>4-5</code> selalu diperlakukan sebagai prioritas tinggi walau peluang rendah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks <code>5 × 5</code> mengubah angka menjadi peta visual langsung yang mudah dipahami lintas jabatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot seluruh <code>20</code> kegagalan teratas ke dalam matriks sebelum menyusun daftar anggaran tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mode kegagalan dengan peluang <code>1</code> dan konsekuensi <code>5</code> menghasilkan skor <code>5</code>, tetapi karena menyangkut K3 berat tetap dipindahkan ke zona merah tindakan wajib. Latihan: Masuk zona warna mana kombinasi peluang <code>3</code> dan konsekuensi <code>4</code>? Jawaban: $3 \times 4 = 12$ (<code>Kuning / Sedang</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>FMEA Action Priority (AP)</em> tabel 3-dimensi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 4.C dan menjadi landasan menuju Subbab 4.E. Merujuk AIAG & VDA (2019) dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira skor <code>12</code> hasil <code>3×4</code> sama persis risikonya dengan <code>12</code> hasil <code>4×3</code> padahal penanganannya berbeda (kontrol dampak vs frekuensi).</p>
</details>
<details>
<summary><h3>E. Membandingkan Skor Kritisitas Kualitatif vs Kerugian Rupiah Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.E: Menunjukkan cara menguji apakah peringkat matriks <code>5×5</code> selaras dengan angka uang nyata. Batas: Pendekatan ini menyiapkan landasan langsung menuju analisis biaya-manfaat Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara menguji apakah peringkat matriks <code>5×5</code> selaras dengan angka uang nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peringkat <code>5×5</code> cepat dipakai untuk menyaring ratusan item awal.</li>
    <li>Untuk <code>5-10</code> item teratas di zona merah/kuning, lanjutkan dengan perhitungan <strong>kerugian rupiah tahunan</strong>.</li>
    <li>Uji ini mencegah salah urutan akibat batas kelas skala yang lebar.</li>
    <li>Gabungan keduanya menghasilkan keputusan anggaran paling kokoh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur dua lapis: <code>Penyaringan Cepat (Matriks 5×5)</code> $\rightarrow$ <code>Validasi Finansial (Rupiah/tahun)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan ulang <code>10</code> item teratas menggunakan nilai <em>expected annual loss</em> ($C_{\text{thn}}$) saat memperebutkan anggaran terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua mesin sama-sama mendapat skor <code>16</code> (<code>4×4</code>), namun mesin <code>A</code> kehilangan <code>Rp480 juta/tahun</code> sedangkan mesin <code>B</code> hanya <code>Rp160 juta/tahun</code>. Perhitungan rupiah langsung menempatkan mesin <code>A</code> (<code>3×</code> lebih mahal) di urutan pertama. Latihan: Berapa rasio kerugian mesin <code>A</code> terhadap mesin <code>B</code>? Jawaban: <code>480 / 160 = 3×</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini menyiapkan landasan langsung menuju analisis biaya-manfaat Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 4.D dan menjadi landasan menuju Subbab 5.A. Merujuk Gulati (2013) Bab 6 dan Carlson (2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung meminta anggaran ratusan juta hanya berdasarkan angka skor matriks tanpa nilai rupiah pendukung.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Prioritas Tindakan Berbasis Biaya-Manfaat (ROI, B/C, Payback)</h2></summary>
<p><strong>Catatan:</strong> Bab 5 mencakup 5 subbab (A s.d. E) dengan fokus pada Prioritas Tindakan Berbasis Biaya-Manfaat (ROI, B/C, Payback): Menentukan berapa besar penurunan kerugian tahunan yang realistis setelah proyek perbaikan dijalankan hingga Menyusun kombinasi proyek terbaik ketika total usulan melampaui dana yang tersedia.</p>
<details>
<summary><h3>A. Menghitung Penghematan Tahunan Bersih dari Tindakan Pencegahan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.A: Menentukan berapa besar penurunan kerugian tahunan yang realistis setelah proyek perbaikan dijalankan. Batas: Pengaruh pajak dan inflasi berada pada ranah analisis keuangan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan berapa besar penurunan kerugian tahunan yang realistis setelah proyek perbaikan dijalankan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak semua proyek menghilangkan kegagalan <code>100%</code>; gunakan estimasi penurunan realistis (misal <code>60-80%</code>).</li>
    <li>Kurangkan biaya pemeliharaan rutin baru (<em>ongoing cost</em>) bila ada.</li>
    <li>Bandingkan kondisi <em>sebelum</em> vs <em>sesudah</em> proyek dalam rentang 12 bulan.</li>
    <li>Hindari mengklaim penghematan fiktif dari aset yang jarang gagal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan tahunan bersih: $S_{\text{thn}} = (C_{\text{thn, sebelum}} - C_{\text{thn, sesudah}}) - C_{\text{ops baru}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persentase efektivitas konservatif saat mengajukan proposal agar hasil aktual melampaui janji di depan manajemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kegagalan awal <code>Rp150 juta/tahun</code>. Setelah proyek <em>grounding ring</em> & <em>laser alignment</em>, kerugian diperkirakan turun <code>80%</code> menjadi <code>Rp30 juta/tahun</code>, dengan biaya inspeksi rutin baru <code>Rp10 juta/tahun</code>. Penghematan bersih $S_{\text{thn}} = (150 - 30) - 10 = \text{Rp}110\text{ juta/tahun}$. Latihan: Berapa penghematan bersih bila efektivitasnya hanya <code>60%</code>? Jawaban: <code>(150 × 0,60) - 10 = Rp80 juta/tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaruh pajak dan inflasi berada pada ranah analisis keuangan lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 4.E dan menjadi landasan menuju Subbab 5.B. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap proyek perbaikan pasti menghapus <code>100%</code> kerugian tanpa menyisakan biaya perawatan rutin.</p>
</details>
<details>
<summary><h3>B. Menghitung Rasio Biaya-Manfaat (Benefit-to-Cost Ratio / B/C)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.B: Menilai apakah penghematan proyek sebanding dengan investasi awal yang dikeluarkan. Batas: Tidak menggantikan analisis <code>NPV</code> berdiskonto untuk investasi multi-tahun besar (lihat Buku 43).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah penghematan proyek sebanding dengan investasi awal yang dikeluarkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>B/C &gt; 1,0</code>: manfaat melebihi biaya (layak secara ekonomi).</li>
    <li><code>B/C &gt;= 2,0 - 3,0</code>: proyek kuat yang mudah disetujui di rapat anggaran.</li>
    <li><code>B/C &lt; 1,0</code>: tidak layak secara finansial murni (kecuali wajib demi K3/lingkungan).</li>
    <li>Gunakan rasio <code>B/C</code> untuk membandingkan proyek kecil vs besar secara adil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio manfaat-biaya sederhana (horizon 1 tahun atau $n$ tahun): $B/C = (S_{\text{thn}} \times n) / I_0$, dengan $I_0$ investasi awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Standarkan horizon evaluasi (misal <code>1 tahun</code> untuk proyek cepat atau <code>3 tahun</code> untuk modifikasi peralatan) agar perbandingan antar proposal adil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek dengan investasi <code>I_0 = Rp40 juta</code> yang menghemat <code>S_thn = Rp100 juta/tahun</code> memiliki <code>B/C (1 tahun) = 100/40 = 2,5</code> dan <code>B/C (3 tahun) = 300/40 = 7,5</code>. Latihan: Proyek mana yang lebih efisien secara modal: <code>X</code> (<code>B/C = 3,0</code>) atau <code>Y</code> (<code>B/C = 1,4</code>)? Jawaban: Proyek <code>X</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis <code>NPV</code> berdiskonto untuk investasi multi-tahun besar (lihat Buku 43).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 5.A dan menjadi landasan menuju Subbab 5.C. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan proyek <code>B/C 3 tahun</code> melawan proyek <code>B/C 1 tahun</code> tanpa menyamakan horizon waktunya.</p>
</details>
<details>
<summary><h3>C. Menghitung Waktu Balik Modal (Simple Payback Period)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.C: Memberikan metrik bisnis paling mudah dipahami manajemen pabrik untuk menilai seberapa cepat dana investasi kembali. Batas: Tidak memasukkan faktor diskonto bunga modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan metrik bisnis paling mudah dipahami manajemen pabrik untuk menilai seberapa cepat dana investasi kembali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semakin pendek <em>payback period</em>, semakin rendah risiko proyek.</li>
    <li>Proyek keandalan praktis di industri sering ditargetkan memiliki <em>payback</em> <code>&lt; 12 bulan</code>.</li>
    <li>Gunakan satuan bulan agar mudah dibandingkan antar usulan cepat.</li>
    <li>Kombinasikan <em>payback</em> dengan <code>ROI</code> agar umur manfaat proyek ikut terbaca.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus balik modal sederhana: $\text{Payback (bulan)} = (I_0 / S_{\text{thn}}) \times 12$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan angka <em>payback</em> tepat di baris kesimpulan utama proposal perbaikan Anda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Investasi <code>I_0 = Rp30 juta</code> dengan penghematan bersih <code>S_thn = Rp120 juta/tahun</code> memberikan $\text{Payback} = (30/120) \times 12 = 3\text{ bulan}$. Latihan: Berapa bulan waktu balik modal bila <code>I_0 = Rp75 juta</code> dan <code>S_thn = Rp150 juta/tahun</code>? Jawaban: <code>6 bulan</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan faktor diskonto bunga modal.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 5.B dan menjadi landasan menuju Subbab 5.D. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung <em>payback</em> menggunakan angka <em>penghematan kotor</em> tanpa mengurangkan biaya perawatan rutin baru.</p>
</details>
<details>
<summary><h3>D. Menghitung Return on Investment (ROI) Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.D: Mengukur persentase imbal hasil bersih tahun pertama terhadap biaya investasi perbaikan. Batas: Untuk horizon banyak tahun, <code>NPV/IRR</code> dihitung pada studi kelayakan proyek Buku 43.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur persentase imbal hasil bersih tahun pertama terhadap biaya investasi perbaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>ROI</code> menunjukkan berapa persen 'bunga keuntungan' yang dihasilkan proyek keandalan.</li>
    <li>Proyek pencegahan dini sering menghasilkan <code>ROI</code> di atas <code>100-300%</code>.</li>
    <li>Membantu membandingkan proyek keandalan terhadap proyek ekspansi kapasitas produksi.</li>
    <li>Selalu cantumkan horizon perhitungan (<code>ROI 1 tahun</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus <code>ROI</code> sederhana (1 tahun): $\text{ROI} = ((S_{\text{thn}} - I_0) / I_0) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan proyek bernilai K3 setara berdasarkan <code>ROI</code> tertinggi bila dana investasi kuartalan terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Investasi <code>Rp40 juta</code> yang menghasilkan penghematan bersih <code>Rp100 juta</code> di tahun pertama memberi $\text{ROI} = ((100-40)/40) \times 100\% = 150\%$. Latihan: Berapa <code>ROI</code> jika <code>S_thn = Rp60 juta</code> dan <code>I_0 = Rp60 juta</code>? Jawaban: <code>0%</code> (impas tepat di akhir tahun pertama).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk horizon banyak tahun, <code>NPV/IRR</code> dihitung pada studi kelayakan proyek Buku 43.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 5.C dan menjadi landasan menuju Subbab 5.E. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan <code>S_thn / I_0</code> (<code>250%</code>) sebagai <code>ROI</code> padahal <code>ROI</code> bersih harus dikurangi biaya investasi awal dulu (<code>150%</code>).</p>
</details>
<details>
<summary><h3>E. Memilih Portofolio Proyek di Bawah Batas Anggaran (Budget Cap)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.E: Menyusun kombinasi proyek terbaik ketika total usulan melampaui dana yang tersedia. Batas: Optimasi pemrograman linier portofolio aset berada di rumpun Manajemen Aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kombinasi proyek terbaik ketika total usulan melampaui dana yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: kunci seluruh proyek wajib K3/lingkungan terlebih dahulu.</li>
    <li>Langkah 2: urutkan proyek tersisa dari rasio <code>B/C</code> atau <code>ROI</code> tertinggi ke terendah.</li>
    <li>Langkah 3: pilih proyek satu per satu hingga sisa anggaran habis.</li>
    <li>Tunda proyek ber-<code>B/C</code> rendah ke kuartal berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Optimasi portofolio sederhana memaksimalkan total penghematan $\sum S_i$ dengan kendala $\sum I_i \le B_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan dua kolom kepada pimpinan: <code>Proyek Terpilih (dalam pagu)</code> dan <code>Proyek Cadangan (tunda)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan pagu <code>Rp100 juta</code>, memilih <code>3</code> proyek kecil (<code>Rp30M, Rp35M, Rp30M</code> total <code>Rp95M</code>) yang menghemat <code>Rp320M/tahun</code> jauh lebih menguntungkan daripada <code>1</code> proyek besar (<code>Rp100M</code>) yang hanya menghemat <code>Rp130M/tahun</code>. Latihan: Berapa selisih penghematan tahunan kedua pilihan tersebut? Jawaban: <code>320 - 130 = Rp190 juta/tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi pemrograman linier portofolio aset berada di rumpun Manajemen Aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 5.D dan menjadi landasan menuju Subbab 6.A. Merujuk Gulati (2013) dan Carlson (2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan seluruh anggaran tahunan pada satu proyek besar ber-<code>ROI</code> rendah.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Keputusan Praktis: Perbaiki (Repair) vs Ganti Baru (Replace)</h2></summary>
<p><strong>Catatan:</strong> Bab 6 mencakup 5 subbab (A s.d. E) dengan fokus pada Keputusan Praktis: Perbaiki (Repair) vs Ganti Baru (Replace): Menggunakan ambang persentase sederhana sebagai saringan awal keputusan perbaikan versus penggantian hingga Merangkum 4 kriteria praktis agar keputusan perbaikan atau penggantian terdokumentasi objektif.</p>
<details>
<summary><h3>A. Aturan Praktis Rasio Biaya Perbaikan terhadap Harga Baru</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.A: Menggunakan ambang persentase sederhana sebagai saringan awal keputusan perbaikan versus penggantian. Batas: Evaluasi penuh <code>LCC</code> multi-dekade pembelian aset baru dibahas di <strong>Buku 43</strong>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan ambang persentase sederhana sebagai saringan awal keputusan perbaikan versus penggantian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak industri memakai aturan praktis <code>50-65%</code> dari harga unit baru (<em>Replacement Asset Value</em> / <code>RAV</code>).</li>
    <li>Jika biaya perbaikan melebihi <code>60-65%</code> harga baru, opsi ganti baru mulai lebih ekonomis.</li>
    <li>Namun selalu sertakan faktor <em>downtime</em> tunggu pengiriman unit baru (<em>lead time</em>).</li>
    <li>Aturan ini adalah penyaring awal sebelum mengecek sisa umur pakai dan efisiensi energi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio perbaikan: $r_{\text{rep}} = C_{\text{repair}} / C_{\text{baru}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya perbaikan aktual (termasuk jasa dan <em>downtime</em> bongkar) terhadap harga unit baru <em>plus</em> biaya kirim dan pasang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Motor listrik lama rusak dengan biaya gulung ulang <code>Rp18 juta</code>, sedangkan harga motor baru berefisiensi tinggi <code>Rp28 juta</code> ($r_{\text{rep}} = 18/28 \times 100\% \approx 64{,}3\%$). Ditambah jaminan garansi baru, opsi <strong>ganti baru</strong> lebih kuat. Latihan: Berapa nilai $r_{\text{rep}}$ jika perbaikan <code>Rp9 juta</code> dan harga baru <code>Rp30 juta</code>? Jawaban: <code>30%</code> (jelas condong <strong>perbaiki</strong>).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi penuh <code>LCC</code> multi-dekade pembelian aset baru dibahas di <strong>Buku 43</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 5.E dan menjadi landasan menuju Subbab 6.B. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan <em>lead time</em> 12 minggu unit baru saat mesin <em>bottleneck</em> sedang berhenti.</p>
</details>
<details>
<summary><h3>B. Memasukkan Risiko Kegagalan Ulang Setelah Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.B: Menghitung penyesuaian biaya nyata karena mesin tua yang diperbaiki sering kembali rusak lebih cepat. Batas: Tidak membahas kurva laju kegagalan statistik <em>bathtub</em> secara matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penyesuaian biaya nyata karena mesin tua yang diperbaiki sering kembali rusak lebih cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbaikan parsial pada komponen tua tidak selalu mengembalikan keandalan <code>100%</code> seperti baru.</li>
    <li>Tambahkan perkiraan biaya risiko kegagalan ulang dalam <code>12 bulan</code> berikutnya.</li>
    <li>Bila suku cadang sulit dicari (<em>obsolete</em>), risiko <em>downtime</em> panjang ikut melonjak.</li>
    <li>Keandalan rendah sering membalikkan keputusan dari <em>repair</em> menjadi <em>replace</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya efektif perbaikan 1 tahun: $C_{\text{rep,ef}} = C_{\text{repair}} + (p_{\text{ulang}} \times C_{\text{gagal}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan data sejarah <em>bad actor</em> mesin tersebut selama <code>12</code> bulan terakhir untuk menaksir peluang rusak ulang ($p_{\text{ulang}}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perbaikan pompa tua berbiaya <code>Rp10 juta</code>, tetapi peluang rusak ulang dalam setahun <code>50%</code> dengan kerugian <code>Rp40 juta</code>. Biaya efektifnya <code>10 + (0,5 × 40) = Rp30 juta</code>, melampaui harga pompa baru <code>Rp26 juta</code>. Latihan: Apa dampak bila <code>p_ulang = 0</code> (perbaikan sangat andal)? Jawaban: Biaya efektif tetap <code>Rp10 juta</code> sehingga perbaikan jauh lebih murah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva laju kegagalan statistik <em>bathtub</em> secara matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 6.A dan menjadi landasan menuju Subbab 6.C. Merujuk Moubray (1997) dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan biaya perbaikan murah terhadap harga baru tanpa memperhitungkan bahwa mesin tua gagal <code>3×</code> lebih sering.</p>
</details>
<details>
<summary><h3>C. Dampak Lead Time Pengiriman dan Risiko Kehilangan Produksi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.C: Menjelaskan kapan perbaikan cepat yang sedikit lebih mahal tetap menang daripada menunggu unit baru berbulan-bulan. Batas: Tidak mencakup manajemen rantai pasok impor penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan perbaikan cepat yang sedikit lebih mahal tetap menang daripada menunggu unit baru berbulan-bulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit baru kadang butuh <em>indent</em> <code>8-16 minggu</code> dari luar negeri.</li>
    <li>Bila mesin berhenti total selama masa tunggu, kerugian produksi jauh melampaui selisih harga.</li>
    <li>Solusi sementara: perbaikan darurat agar jalan sambil memesan unit baru untuk jadwal henti berikutnya.</li>
    <li>Catat juga opsi sewa unit sementara bila tersedia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya opsi ganti: $C_{\text{tot,ganti}} = C_{\text{baru}} + (t_{\text{tunggu}} \times r_{\text{dt}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kerugian <em>downtime</em> selama <em>lead time</em> bila tidak ada mesin cadangan (<em>standby</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Gearbox</em> khusus butuh <em>indent</em> <code>10 minggu</code> jika beli baru, sehingga perbaikan darurat dalam <code>3 hari</code> meski berbiaya <code>70%</code> harga baru jauh lebih menguntungkan daripada mematikan pabrik <code>10 minggu</code>. Latihan: Langkah strategis apa sesudah perbaikan darurat berhasil? Jawaban: Segera rencanakan pemesanan unit cadangan/baru dengan <em>lead time</em> terkelola agar tidak terjebak darurat lagi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manajemen rantai pasok impor penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 6.B dan menjadi landasan menuju Subbab 6.D. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memutuskan ganti baru tanpa mengecek apakah barang tersedia di gudang pemasok.</p>
</details>
<details>
<summary><h3>D. Keuntungan Penghematan Energi pada Opsi Ganti Baru</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.D: Memasukkan penghematan listrik bulanan saat membandingkan gulung ulang motor tua vs beli motor efisiensi tinggi. Batas: Analisis efisiensi termodinamika motor listrik dibahas pada disiplin Energi & Kelistrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasukkan penghematan listrik bulanan saat membandingkan gulung ulang motor tua vs beli motor efisiensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Motor atau pompa lama umumnya berefisiensi lebih rendah dibanding generasi modern (<code>IE3/IE4</code>).</li>
    <li>Setiap kali motor digulung ulang, rugi inti besi dapat sedikit meningkat.</li>
    <li>Penghematan listrik kontinu sering menutup selisih harga dalam <code>&lt; 1-2 tahun</code>.</li>
    <li>Perhitungan sederhana sudah cukup untuk mendukung keputusan <em>upgrade</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan energi tahunan: $S_E = P_{\text{out}} \times (1/\eta_1 - 1/\eta_2) \times h_{\text{thn}} \times t_{\text{Rp/kWh}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan jam operasi aktual per tahun (<code>h_thn</code>) dan tarif listrik industri terkini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Motor <code>37 kW</code> beroperasi <code>6.000 jam/tahun</code> (<code>Rp1.500/kWh</code>). Naik efisiensi dari <code>88%</code> ke <code>93%</code> menghemat daya $(1/0{,}88 - 1/0{,}93) \times 37 \approx 2{,}26\text{ kW}$. Penghematan tahunan $= 2{,}26 \times 6.000 \times 1.500 \approx \text{Rp}20{,}3\text{ juta/tahun}$. Latihan: Jika selisih harga beli baru dibanding gulung ulang <code>Rp15 juta</code>, berapa bulan <em>payback</em> selisih tersebut? Jawaban: <code>(15/20,3) × 12 ≈ 8,9 bulan</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis efisiensi termodinamika motor listrik dibahas pada disiplin Energi & Kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 6.C dan menjadi landasan menuju Subbab 6.E. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan harga beli awal motor baru tanpa menghitung konsumsi listrik selama pemakaian.</p>
</details>
<details>
<summary><h3>E. Matriks Keputusan Akhir Repair vs Replace</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.E: Merangkum 4 kriteria praktis agar keputusan perbaikan atau penggantian terdokumentasi objektif. Batas: Pengantar; evaluasi aset jangka panjang penuh ada di <strong>Buku 43</strong>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum 4 kriteria praktis agar keputusan perbaikan atau penggantian terdokumentasi objektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Rasio biaya perbaikan (<code>&lt; 50%</code> condong <em>repair</em>; <code>&gt; 65%</code> condong <em>replace</em>).</li>
    <li>2. Risiko K3 dan <em>repeat failure</em> (<code>tinggi</code> condong <em>replace/upgrade</em>).</li>
    <li>3. <em>Lead time</em> unit baru (<code>lama tanpa cadangan</code> condong <em>repair</em> sementara + pesan baru).</li>
    <li>4. Ketersediaan suku cadang & penghematan energi (<code>obsolete/boros</code> condong <em>replace</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan matriks pembobotan sederhana untuk mendokumentasikan alasan keputusan pada formulir <em>CAPEX/OPEX</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan hasil evaluasi 1 halaman berdampingan (<code>Opsi A: Repair</code> vs <code>Opsi B: Replace</code>) agar manajemen mudah menyetujui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <code>1</code> pompa boros energi yang sudah <em>obsolete</em>, <code>3</code> dari <code>4</code> kriteria langsung mengarah ke <strong>replace</strong>. Latihan: Kriteria mana yang membuat <em>repair</em> sementara tetap wajib dipilih meski biaya mencapai <code>70%</code>? Jawaban: <em>Lead time</em> unit baru yang sangat lama tanpa adanya mesin cadangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar; evaluasi aset jangka panjang penuh ada di <strong>Buku 43</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 6.D dan menjadi landasan menuju Subbab 7.A. Merujuk Gulati (2013) dan Moubray (1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda keputusan ganti aset <em>bad actor</em> selama bertahun-tahun dengan alasan anggaran <em>OPEX</em> lebih mudah cair dari <em>CAPEX</em>.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Pengantar Risk-Based Prioritization dan Analisis Pareto</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mencakup 5 subbab (A s.d. E) dengan fokus pada Pengantar Risk-Based Prioritization dan Analisis Pareto: Mengurutkan daftar kerusakan agar <code>20%</code> masalah yang memicu <code>80%</code> kerugian langsung terlihat jelas hingga Menjelaskan batas akhir Buku 17 dan bagaimana temuan prioritas diteruskan ke perencanaan anggaran jangka panjang.</p>
<details>
<summary><h3>A. Membangun Diagram Pareto (80/20) dari Data Kegagalan Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.A: Mengurutkan daftar kerusakan agar <code>20%</code> masalah yang memicu <code>80%</code> kerugian langsung terlihat jelas. Batas: Tidak membahas <em>machine learning</em> pengelompokan otomatis <em>CMMS</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan daftar kerusakan agar <code>20%</code> masalah yang memicu <code>80%</code> kerugian langsung terlihat jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompokkan semua <em>Work Order</em> setahun terakhir berdasarkan <em>Asset Tag</em> atau <em>Mode Kegagalan</em>.</li>
    <li>Jumlahkan total biaya atau jam <em>downtime</em> per kelompok.</li>
    <li>Urutkan dari terbesar ke terkecil dan hitung persentase kumulatif.</li>
    <li>Fokuskan tim keandalan pada <code>Vital Few</code> (<code>3-5</code> teratas) bukan <code>Trivial Many</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persentase kumulatif baris ke-$k$: $\%\text{Kum}_k = (\sum_{i=1}^k C_i / \sum_{i=1}^N C_i) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat dua grafik Pareto terpisah: satu berdasarkan <strong>frekuensi</strong> (masalah berulang) dan satu berdasarkan <strong>total rupiah</strong> (masalah termahal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>50</code> mode kerusakan dengan total kerugian <code>Rp1 Miliar</code>, <code>4</code> mode teratas menyumbang <code>Rp760 juta</code> (<code>76%</code>). Mengatasi <code>4</code> mode ini jauh lebih berdampak daripada sibuk membenahi <code>46</code> mode kecil lainnya. Latihan: Berapa persen kerugian yang disumbang <code>46</code> mode sisanya? Jawaban: <code>24%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>machine learning</em> pengelompokan otomatis <em>CMMS</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 6.E dan menjadi landasan menuju Subbab 7.B. Merujuk Gulati (2013) Bab 6 dan Carlson (2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat diagram Pareto hanya berdasarkan <em>jumlah kejadian</em> tanpa melihat <em>biaya rupiah</em> per kejadian.</p>
</details>
<details>
<summary><h3>B. Menemukan Aset 'Bad Actor' yang Menguras Anggaran</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.B: Mengidentifikasi daftar <code>5-10</code> mesin paling sering berhenti atau paling mahal biaya perawatannya di pabrik. Batas: Program manajemen aset lengkap berada pada rumpun Manajemen Aset dan Rekayasa Pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi daftar <code>5-10</code> mesin paling sering berhenti atau paling mahal biaya perawatannya di pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Bad actor</em> adalah aset yang terus muncul di daftar Pareto bulan demi bulan.</li>
    <li>Sering menyerap lebih dari separuh jam lembur tim mekanik.</li>
    <li>Wajib dijadikan kandidat prioritas investigasi penuh (<strong>Buku 15 & 16</strong>) dan pembaruan <code>FMEA</code>.</li>
    <li>Catat progres bulan ke bulan hingga aset keluar dari daftar merah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria umum <em>bad actor</em>: termasuk <code>Top 5</code> biaya atau <code>downtime</code>, atau mengalami <code>&gt;= 3</code> kegagalan berulang dalam <code>12</code> bulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau daftar <code>Top 5 Bad Actors</code> setiap rapat bulanan bersama tim operasi dan pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik menemukan bahwa hanya <code>3</code> pompa slurry dari <code>80</code> pompa di area tersebut menyerap <code>42%</code> seluruh anggaran perbaikan pompa. Latihan: Berapa persen jumlah unit yang menjadi <em>bad actor</em> tersebut? Jawaban: <code>3 / 80 × 100% = 3,75%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Program manajemen aset lengkap berada pada rumpun Manajemen Aset dan Rekayasa Pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 7.A dan menjadi landasan menuju Subbab 7.C. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perbaikan rutin pada aset <em>bad actor</em> sebagai hal wajar 'memang sifat mesinnya begitu'.</p>
</details>
<details>
<summary><h3>C. Prinsip Risk-Based Prioritization (RBP) dalam Perencanaan Kerja</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.C: Mengatur antrean pekerjaan harian berdasarkan risiko aktual, bukan sekadar urutan siapa yang melapor lebih dulu. Batas: Sistem <em>CMMS scheduling</em> penuh dibahas pada rumpun Manajemen Aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur antrean pekerjaan harian berdasarkan risiko aktual, bukan sekadar urutan siapa yang melapor lebih dulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan <em>First-In First-Out</em> (<code>FIFO</code>) tidak aman dan mahal di pabrik industri.</li>
    <li><code>RBP</code> mendahulukan pekerjaan berisiko K3, lingkungan, dan <em>bottleneck</em> produksi.</li>
    <li>Membantu mengurangi <em>backlog</em> darurat dan menaikkan rasio pekerjaan terencana.</li>
    <li>Setiap tiket <em>Work Order</em> diberi label prioritas (<code>P1 Darurat</code>, <code>P2 Tinggi</code>, <code>P3 Sedang</code>, <code>P4 Rendah</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas eksekusi: <code>P1 (K3/Henti Bottleneck)</code> &gt; <code>P2 (Risiko Tinggi/Bad Actor)</code> &gt; <code>P3 (Terencana Normal)</code> &gt; <code>P4 (Kosmetik/Tunda)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan rapat penyaringan prioritas harian <code>10 menit</code> untuk menggeser tiket berisiko rendah bila muncul risiko tinggi baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiket pengecatan pagar (risiko <code>1×1=1</code>) tidak boleh memotong jadwal <em>laser alignment</em> kompresor utama (risiko <code>4×4=16</code>). Latihan: Berapa skor pengali risiko kompresor dibanding pagar pada contoh tersebut? Jawaban: <code>16×</code> lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem <em>CMMS scheduling</em> penuh dibahas pada rumpun Manajemen Aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 7.B dan menjadi landasan menuju Subbab 7.D. Merujuk Moubray (1997) dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan semua tiket <em>Work Order</em> diberi label <code>URGENT/P1</code> sehingga tidak ada lagi prioritas nyata.</p>
</details>
<details>
<summary><h3>D. Menghubungkan Biaya Risiko ke Strategi Pemeliharaan (RTF, PM, PdM)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.D: Memilih strategi perawatan paling ekonomis berdasarkan besar biaya kegagalan aset. Batas: Detail <em>PM optimization</em> dan <code>RCM</code> dibahas di rumpun Teknik Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih strategi perawatan paling ekonomis berdasarkan besar biaya kegagalan aset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Run-to-Failure</em> (<code>RTF</code>): layak untuk aset murah non-K3 yang mudah diganti (misal lampu ruang kantor).</li>
    <li><em>Preventive Maintenance</em> (<code>PM</code>): layak untuk komponen yang punya pola aus berwaktu tetap.</li>
    <li><em>Predictive Maintenance</em> (<code>PdM</code>): layak untuk aset mahal/kritis yang gagal acak dengan tanda dini (<em>P-F interval</em>).</li>
    <li><em>Redesign/Upgrade</em>: layak bila biaya kegagalan berulang terlalu mahal bahkan untuk <code>PdM</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keselarasan biaya: biaya strategi pencegahan harus selalu <strong>lebih kecil</strong> dari kerugian kegagalan yang dicegah (kecuali K3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tiap aset <code>Top 20</code>: apakah kita terlalu boros (<code>PM</code> berlebihan pada aset murah) atau kurang waspada (<code>RTF</code> pada aset <em>bottleneck</em>)?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang sensor getaran <em>online</em> Rp50 juta pada kipas toilet Rp2 juta tidak ekonomis (<code>RTF</code> lebih murah). Sebaliknya, membiarkan <em>gearbox</em> utama Rp500 juta secara <code>RTF</code> sangat merugikan (<code>PdM</code> sangat layak). Latihan: Strategi apa paling cocok untuk <em>lampu indikator panel</em> non-kritis? Jawaban: <em>Run-to-Failure</em> (<code>RTF</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail <em>PM optimization</em> dan <code>RCM</code> dibahas di rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 7.C dan menjadi landasan menuju Subbab 7.E. Merujuk Moubray (1997) Bab 6 dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan inspeksi harian mahal secara seragam pada seluruh aset pabrik tanpa melihat kritisitas.</p>
</details>
<details>
<summary><h3>E. Ringkasan Jembatan ke Manajemen Aset dan Buku 43</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.E: Menjelaskan batas akhir Buku 17 dan bagaimana temuan prioritas diteruskan ke perencanaan anggaran jangka panjang. Batas: Navigasi internal cabang Rekayasa Terapan dan Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan batas akhir Buku 17 dan bagaimana temuan prioritas diteruskan ke perencanaan anggaran jangka panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 17 fokus pada biaya kegagalan operasional dan prioritas perbaikan cepat (<code>1-3 tahun</code>).</li>
    <li>Saat keputusan mengarah pada pembelian aset baru bernilai besar (<code>5-20 tahun</code>), lanjutkan ke <strong>Buku 43 (<code>LCC</code>)</strong>.</li>
    <li>Integrasi keduanya membuat keputusan perawatan dan investasi selaras satu bahasa finansial.</li>
    <li>Dokumentasikan data biaya kegagalan bersih agar siap dipakai sebagai input <code>LCC</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang waktu keputusan: <code>Buku 17</code> (<code>operasional &amp; prioritas tahunan</code>) $\rightarrow$ <code>Buku 43</code> (<code>investasi siklus hidup aset</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Serahkan ringkasan <code>Top 5 Bad Actors</code> beserta data biaya tahunan ke tim perencanaan modal (<em>CAPEX</em>) tiap akhir tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data biaya perawatan dan <em>downtime</em> akurat dari Buku 17 menjadi bukti terkuat saat mengajukan penggantian lini produksi tua melalui analisis <code>LCC</code> di Buku 43. Latihan: Dokumen apa yang dibahas di <strong>Buku 43</strong> dan sengaja tidak diulas penuh di Buku 17? Jawaban: <em>Life Cycle Cost</em> (<code>LCC</code>) pembelian aset baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Navigasi internal cabang Rekayasa Terapan dan Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 7.D dan menjadi landasan menuju Subbab 8.A. Merujuk Gulati (2013) dan Moubray (1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan perhitungan <em>payback</em> sederhana 1 tahun untuk menilai proyek gedung pabrik berumur 25 tahun.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Latihan Perhitungan Terpadu Biaya Kegagalan dan Prioritas</h2></summary>
<p><strong>Catatan:</strong> Bab 8 mencakup 5 subbab (A s.d. E) dengan fokus pada Latihan Perhitungan Terpadu Biaya Kegagalan dan Prioritas: Melatih penjumlahan lengkap seluruh komponen biaya pada satu kejadian henti <em>gearbox</em> hingga Memaksimalkan total penghematan tahunan dari beberapa usulan proyek ketika anggaran dibatasi.</p>
<details>
<summary><h3>A. Latihan 1: Menghitung Total Biaya Langsung dan Tidak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.A: Melatih penjumlahan lengkap seluruh komponen biaya pada satu kejadian henti <em>gearbox</em>. Batas: Tidak mencakup depresiasi aset tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih penjumlahan lengkap seluruh komponen biaya pada satu kejadian henti <em>gearbox</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung biaya material, tenaga kerja, jasa luar, dan limbah bersih (<code>langsung</code>).</li>
    <li>Hitung biaya <em>downtime</em> (termasuk <em>ramp-up</em>), <em>scrap</em>, dan kirim cepat (<code>tidak langsung</code>).</li>
    <li>Hitung rasio pengali $M = C_{\text{tl}} / C_{\text{l}}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus: $C_{\text{tot}} = C_{\text{l}} + C_{\text{tl}}$ dan $M = C_{\text{tl}} / C_{\text{l}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah prosedur: (1) kelompokkan pos pengeluaran faktur ke $C_{\text{l}}$, (2) jumlahkan kerugian produksi/mutu/komersial ke $C_{\text{tl}}$, (3) total kedua kelompok, dan (4) bagi $C_{\text{tl}}/C_{\text{l}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung: Satu insiden <em>gearbox</em> menghabiskan suku cadang <code>Rp14 juta</code>, lembur <code>Rp3 juta</code>, sewa alat <code>Rp5 juta</code> ($C_{\text{l}}$). Produksi berhenti <code>4 jam</code> + <code>1 jam ramp-up</code> (<code>Rp15 juta/jam</code>), ditambah <em>scrap</em> <code>Rp13 juta</code>. Hitung $C_{\text{l}}$, $C_{\text{tl}}$, $C_{\text{tot}}$, dan rasio $M$! <strong>Jawaban:</strong> $C_{\text{l}} = 14 + 3 + 5 = \text{Rp}22\text{ juta}$; $C_{\text{tl}} = (5 \times 15) + 13 = \text{Rp}88\text{ juta}$; $C_{\text{tot}} = \text{Rp}110\text{ juta}$; $M = 88/22 = 4{,}0\times$. Latihan mandiri: Berapa persen porsi $C_{\text{tl}}$ dari total biaya? Jawaban: <code>88/110 × 100% = 80%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup depresiasi aset tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 7.E dan menjadi landasan menuju Subbab 8.B. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jam <em>ramp-up</em> saat menghitung <em>downtime</em>.</p>
</details>
<details>
<summary><h3>B. Latihan 2: Menyusun Peringkat Prioritas Berdasarkan Biaya Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.B: Membandingkan tiga masalah berbeda frekuensi dan biaya untuk memilih urutan kerja terbaik. Batas: Asumsi tidak ada masalah yang melanggar batas K3 wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan tiga masalah berbeda frekuensi dan biaya untuk memilih urutan kerja terbaik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $C_{\text{thn}} = f \times C_{\text{kejadian}}$ untuk setiap masalah.</li>
    <li>Urutkan dari terbesar ke terkecil (periksa apakah ada risiko K3 berat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus: $C_{\text{thn}} = f \times C_{\text{kejadian}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah prosedur: (1) kalikan frekuensi per tahun dengan total biaya per kejadian masing-masing item, (2) urutkan hasil rupiah tahunan, dan (3) tandai kontribusi persen tiap item.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung: Masalah <code>A</code> (<code>Rp6 juta</code>, <code>20×/thn</code>), Masalah <code>B</code> (<code>Rp85 juta</code>, <code>1×/thn</code>), Masalah <code>C</code> (<code>Rp15 juta</code>, <code>6×/thn</code>). Urutkan prioritas biaya tahunannya! <strong>Jawaban:</strong> <code>A = Rp120 juta/thn</code>, <code>C = Rp90 juta/thn</code>, <code>B = Rp85 juta/thn</code>. Urutan prioritas: <strong>1. A</strong>, <strong>2. C</strong>, <strong>3. B</strong> (total <code>Rp295 juta/thn</code>). Latihan mandiri: Berapa persen porsi Masalah <code>A</code> dari total ketiga masalah? Jawaban: <code>120/295 × 100% ≈ 40,7%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada masalah yang melanggar batas K3 wajib.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 8.A dan menjadi landasan menuju Subbab 8.C. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan prioritas hanya dari biaya per kejadian (<code>B</code> dulu) dan melewatkan kerugian tahunan <code>A</code>.</p>
</details>
<details>
<summary><h3>C. Latihan 3: Evaluasi ROI, B/C, dan Payback Proyek Pencegahan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.C: Menilai kelayakan finansial satu usulan proyek <em>upgrade</em> komponen. Batas: Perhitungan nilai waktu uang jangka panjang dirujuk ke Buku 43.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kelayakan finansial satu usulan proyek <em>upgrade</em> komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung penghematan tahunan bersih $S_{\text{thn}}$.</li>
    <li>Hitung <code>B/C (1 thn)</code>, <code>ROI (1 thn)</code>, dan <code>Payback (bulan)</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus: $B/C = S_{\text{thn}}/I_0$; $\text{ROI} = ((S_{\text{thn}}-I_0)/I_0)\times 100\%$; $\text{Payback} = (I_0/S_{\text{thn}})\times 12$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah prosedur: (1) hitung selisih kerugian sebelum-sesudah dikurangi biaya ops baru, (2) hitung <code>B/C</code> dan <code>ROI</code>, dan (3) hitung waktu balik modal dalam bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung: Kerugian awal <code>Rp180 juta/thn</code>. Proyek <em>laser alignment + desiccant breather</em> menelan biaya <code>I_0 = Rp45 juta</code>, menurunkan kerugian menjadi <code>Rp30 juta/thn</code>, dengan biaya perawatan baru <code>Rp15 juta/thn</code>. Hitung $S_{\text{thn}}$, <code>B/C (1 thn)</code>, <code>ROI (1 thn)</code>, dan <code>Payback</code>! <strong>Jawaban:</strong> $S_{\text{thn}} = (180-30) - 15 = \text{Rp}135\text{ juta/thn}$; $B/C = 135/45 = 3{,}0$; $\text{ROI} = ((135-45)/45) \times 100\% = 200\%$; $\text{Payback} = (45/135) \times 12 = 4\text{ bulan}$. Latihan mandiri: Jika <code>I_0</code> naik menjadi <code>Rp67,5 juta</code>, berapa bulan <em>payback</em>-nya? Jawaban: <code>6 bulan</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan nilai waktu uang jangka panjang dirujuk ke Buku 43.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 8.B dan menjadi landasan menuju Subbab 8.D. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan biaya perawatan rutin baru dari penghematan tahunan.</p>
</details>
<details>
<summary><h3>D. Latihan 4: Keputusan Repair vs Replace dengan Risiko Ulang</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.D: Membandingkan opsi perbaikan murah berisiko gagal ulang melawan pembelian unit baru. Batas: Evaluasi multi-tahun lengkap dirujuk ke <strong>Buku 43</strong>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan opsi perbaikan murah berisiko gagal ulang melawan pembelian unit baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung biaya efektif perbaikan termasuk risiko rusak ulang setahun ke depan.</li>
    <li>Bandingkan dengan harga beli + pasang unit baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus: $C_{\text{rep,ef}} = C_{\text{repair}} + (p_{\text{ulang}} \times C_{\text{gagal}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah prosedur: (1) catat biaya perbaikan langsung, (2) kalikan peluang gagal ulang 1 tahun dengan biaya kerugian per gagal, (3) jumlahkan untuk mendapat biaya efektif, dan (4) bandingkan dengan harga unit baru terpasang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung: Biaya <em>repair</em> pompa tua <code>Rp12 juta</code> dengan peluang rusak ulang <code>40%</code> (<code>C_gagal = Rp50 juta</code>). Harga pompa baru terpasang <code>Rp30 juta</code> (dianggap bebas gagal tahun pertama). Pilihan mana lebih ekonomis? <strong>Jawaban:</strong> $C_{\text{rep,ef}} = 12 + (0{,}40 \times 50) = \text{Rp}32\text{ juta}$ &gt; <code>Rp30 juta</code>. Pilihan <strong>ganti baru</strong> lebih ekonomis sebesar <code>Rp2 juta</code> (dan lebih andal). Latihan mandiri: Pada peluang gagal ulang berapa persen kedua opsi tepat impas (<code>Rp30 juta</code>)? Jawaban: $(30-12)/50 = 36\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi multi-tahun lengkap dirujuk ke <strong>Buku 43</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 8.C dan menjadi landasan menuju Subbab 8.E. Merujuk Gulati (2013) dan Moubray (1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan <code>Rp12 juta</code> vs <code>Rp30 juta</code> tanpa menghitung risiko gagal ulang.</p>
</details>
<details>
<summary><h3>E. Latihan 5: Memilih Portofolio Terbaik dalam Pagu Anggaran Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.E: Memaksimalkan total penghematan tahunan dari beberapa usulan proyek ketika anggaran dibatasi. Batas: Tidak mencakup dependensi teknis antar proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memaksimalkan total penghematan tahunan dari beberapa usulan proyek ketika anggaran dibatasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung rasio <code>B/C</code> tiap usulan proyek.</li>
    <li>Urutkan dari <code>B/C</code> tertinggi dan masukkan ke anggaran hingga pagu penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip alokasi: dahulukan proyek wajib K3, lalu maksimalkan $\sum S_i$ selama $\sum I_i \le B_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah prosedur: (1) hitung <code>B/C</code> setiap proyek, (2) urutkan menurun, (3) pilih secara bertahap sampai dana habis, dan (4) bandingkan total penghematannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung: Pagu anggaran <code>Rp120 juta</code>. Tersedia: <code>Q1</code> (<code>I=60M, S=180M/thn, B/C=3,0</code>), <code>Q2</code> (<code>I=35M, S=140M/thn, B/C=4,0</code>), <code>Q3</code> (<code>I=25M, S=65M/thn, B/C=2,6</code>), <code>Q4</code> (<code>I=95M, S=190M/thn, B/C=2,0</code>). Pilih portofolio optimal! <strong>Jawaban:</strong> Urut <code>B/C</code>: <code>Q2 (4,0)</code> + <code>Q1 (3,0)</code> + <code>Q3 (2,6)</code> -> total investasi <code>35+60+25 = Rp120 juta</code>, total penghematan <code>140+180+65 = Rp385 juta/tahun</code> (mengalahkan <code>Q4+Q3</code> yang hanya <code>Rp255 juta/tahun</code>). Latihan mandiri: Berapa tambahan penghematan tahunan dibanding memilih <code>Q4 + Q3</code>? Jawaban: <code>385 - 255 = Rp130 juta/tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup dependensi teknis antar proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 8.D dan menjadi landasan menuju Subbab 9.A. Merujuk Carlson (2012) dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutamakan proyek berinvestasi paling besar tanpa membandingkan rasio <code>B/C</code>-nya.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Studi Kasus Terapan Biaya Kegagalan dan Prioritas</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mencakup 5 subbab (A s.d. E) dengan fokus pada Studi Kasus Terapan Biaya Kegagalan dan Prioritas: Menunjukkan bagaimana perhitungan <em>downtime</em> membuka anggaran pencegahan yang semula ditolak hingga Menekankan bahwa kegagalan alat proteksi tidak dinilai dari <em>payback</em>, melainkan dari konsekuensi K3/lingkungan.</p>
<details>
<summary><h3>A. Kasus 1: Konveyor Utama yang 'Murah di Bengkel, Mahal di Produksi'</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.A: Menunjukkan bagaimana perhitungan <em>downtime</em> membuka anggaran pencegahan yang semula ditolak. Batas: Data kerugian produksi dikonfirmasi bersama manajer operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana perhitungan <em>downtime</em> membuka anggaran pencegahan yang semula ditolak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah: rantai konveyor kecil putus <code>6×/tahun</code>; biaya sambung hanya <code>Rp2 juta/kali</code>.</li>
    <li>Manajemen awalnya menolak <em>upgrade</em> seharga <code>Rp30 juta</code> karena mengira biaya setahun cuma <code>Rp12 juta</code>.</li>
    <li>Analisis Buku 17 memasukkan <code>2 jam downtime</code> (<code>Rp12 juta/jam</code> = <code>Rp24 juta/kali</code>). Total nyata: <code>6 × (2+24) = Rp156 juta/tahun</code>!</li>
    <li>Hasil: proyek <code>Rp30 juta</code> langsung disetujui dengan <em>payback</em> <code>&lt; 3 bulan</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu kali memasukkan biaya <em>downtime</em> yang jujur langsung membalikkan keputusan bisnis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu ajukan proposal keandalan menggunakan total biaya (<code>langsung + tidak langsung</code>), bukan hanya biaya bengkel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perbedaan sudut pandang <code>Rp12 juta/thn</code> (tampak rugi bila <em>upgrade</em>) vs <code>Rp156 juta/thn</code> (jelas untung besar!) adalah kekuatan utama Buku 17. Latihan: Berapa rasio <code>B/C (1 thn)</code> proyek <code>Rp30 juta</code> jika menurunkan kegagalan <code>100%</code>? Jawaban: <code>156 / 30 = 5,2</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Data kerugian produksi dikonfirmasi bersama manajer operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 8.E dan menjadi landasan menuju Subbab 9.B. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan proposal pengadaan ke pimpinan hanya mencantumkan harga suku cadang yang dihemat.</p>
</details>
<details>
<summary><h3>B. Kasus 2: Memutuskan Nasib Pompa Bad Actor dengan Repair vs Replace</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.B: Menerapkan evaluasi risiko gagal ulang dan penghematan energi pada pompa proses tua. Batas: Analisis <code>LCC</code> 15 tahun dilakukan pada <strong>Buku 43</strong>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan evaluasi risiko gagal ulang dan penghematan energi pada pompa proses tua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah: pompa <code>22 kW</code> gagal <code>3×</code> dalam setahun terakhir.</li>
    <li>Biaya <em>repair</em> baru <code>Rp14 juta</code>, tetapi risiko gagal ulang tinggi dan efisiensi turun.</li>
    <li>Harga pompa baru berefisiensi tinggi <code>Rp42 juta</code> (<code>payback</code> gabungan risiko + listrik <code>&lt; 11 bulan</code>).</li>
    <li>Keputusan: ganti baru (<em>replace</em>) dan hentikan siklus <em>repair</em> darurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi <code>hindari repair ulang + penghematan listrik</code> membuat <em>replace</em> jauh lebih sehat secara finansial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan hitungan penghematan daya motor bila mengganti pompa/blower berjam operasi tinggi (<code>&gt;5.000 jam/thn</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik menghemat biaya lembur mekanik sekaligus menekan tagihan listrik bulanan pada satu keputusan terpadu. Latihan: Kapan <em>repair</em> darurat sementara tetap diperlukan pada kasus ini? Jawaban: Bila unit baru butuh <em>indent</em> <code>6 minggu</code> sementara tidak ada pompa cadangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis <code>LCC</code> 15 tahun dilakukan pada <strong>Buku 43</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 9.A dan menjadi landasan menuju Subbab 9.C. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Terus melakukan <em>repair</em> kecil berulang-ulang hingga total biayanya diam-diam melampaui harga mesin baru.</p>
</details>
<details>
<summary><h3>C. Kasus 3: Menyusun Prioritas Ulang 15 Tiket Backlog Saat Anggaran Ketat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.C: Menunjukkan dampak nyata pemakaian matriks <code>5×5</code> dan rasio <code>B/C</code> saat dana pemeliharaan dipangkas <code>40%</code>. Batas: Tidak membahas <em>capital budgeting</em> tingkat korporasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan dampak nyata pemakaian matriks <code>5×5</code> dan rasio <code>B/C</code> saat dana pemeliharaan dipangkas <code>40%</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tantangan: <code>15</code> usulan proyek perbaikan total <code>Rp250 juta</code>, tetapi dana tersedia hanya <code>Rp150 juta</code>.</li>
    <li>Tindakan: pisahkan <code>2</code> proyek K3 wajib (<code>Rp35 juta</code>), lalu urutkan <code>13</code> proyek tersisa berdasar <code>B/C</code>.</li>
    <li>Hasil: <code>Rp115 juta</code> tersisa mendanai <code>5</code> proyek teratas yang menutup <code>82%</code> kerugian produksi.</li>
    <li>Sisa <code>8</code> proyek ber-<code>B/C</code> rendah dijadwalkan ulang ke tahun anggaran berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemangkasan anggaran secara cerdas (<em>risk-based</em>) mempertahankan hampir seluruh nilai keandalan pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar <code>Prioritas Wajib + Prioritas B/C</code> daripada memangkas dana semua departemen secara rata (<code>across-the-board cut</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemangkasan rata <code>40%</code> di semua proyek akan memotong dana proyek K3 dan <em>bottleneck</em>, sedangkan seleksi berbasis risiko menyelamatkan <code>82%</code> manfaat finansial. Latihan: Berapa persen total dana awal yang terkunci untuk <code>2</code> proyek K3? Jawaban: <code>35 / 250 × 100% = 14%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>capital budgeting</em> tingkat korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 9.B dan menjadi landasan menuju Subbab 9.D. Merujuk Carlson (2012) dan Moubray (1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui pemotongan anggaran merata ke semua lini tanpa menyaring ulang risiko.</p>
</details>
<details>
<summary><h3>D. Kasus 4: Mengungkap Kerugian Kualitas Tersembunyi pada Mesin Cetak</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.D: Menganalisis kasus <em>scrap</em> tinggi yang semula tidak disadari berasal dari keausan bantalan mesin. Batas: Hubungan langsung ke <em>OEE Quality Rate</em> dibahas di rumpun Manajemen Aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kasus <em>scrap</em> tinggi yang semula tidak disadari berasal dari keausan bantalan mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah: mesin cetak masih berjalan normal tanpa berhenti (<em>zero downtime</em>), tetapi <em>reject</em> naik dari <code>1%</code> ke <code>5%</code>.</li>
    <li>Temuan: keausan bantalan rol memicu getaran kecil yang menggeser presisi cetakan.</li>
    <li>Biaya <em>scrap</em> tambahan mencapai <code>Rp40 juta/bulan</code> (<code>Rp480 juta/tahun</code>) dibanding harga ganti bantalan <code>Rp12 juta</code>.</li>
    <li>Pelajaran: mesin yang 'masih jalan' bisa jauh lebih mahal daripada mesin berhenti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerugian kegagalan fungsional parsial (<em>degraded performance</em>) termasuk dalam cakupan <code>Buku 17</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan laporan <em>reject QC</em> bulanan dengan catatan kondisi mesin agar keausan halus cepat tertangkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hanya dengan mengganti bantalan <code>Rp12 juta</code>, pabrik menyelamatkan <code>Rp40 juta/bulan</code> dari <em>scrap</em> yang sebelumnya tak terlihat. Latihan: Berapa hari <em>payback</em> penggantian bantalan tersebut? Jawaban: <code>(12 / 40) × 30 hari = 9 hari</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan langsung ke <em>OEE Quality Rate</em> dibahas di rumpun Manajemen Aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 9.C dan menjadi landasan menuju Subbab 9.E. Merujuk Moubray (1997) Bab 4 dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu mesin benar-benar berhenti berputar baru menganggap bantalan mengalami kegagalan.</p>
</details>
<details>
<summary><h3>E. Kasus 5: Menutup Masalah Hidden Failure pada Katup Pengaman</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.E: Menekankan bahwa kegagalan alat proteksi tidak dinilai dari <em>payback</em>, melainkan dari konsekuensi K3/lingkungan. Batas: Standar <em>SIS/SIL</em> industri proses berada di disiplin Teknik K3/Proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menekankan bahwa kegagalan alat proteksi tidak dinilai dari <em>payback</em>, melainkan dari konsekuensi K3/lingkungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah: pengujian <em>relief valve</em> tahunan terlewat <code>2 tahun</code> untuk menghemat biaya jasa <code>Rp4 juta</code>.</li>
    <li>Evaluasi risiko: bila katup macet saat tekanan melonjak, potensi ledakan dan cedera sangat berat (konsekuensi <code>5</code>).</li>
    <li>Tindakan: kembalikan jadwal uji tahunan wajib tanpa syarat <em>B/C</em> finansial.</li>
    <li>Pelajaran: keselamatan selalu berada di puncak hierarki keputusan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan emas: kegagalan fungsi proteksi ber-konsekuensi K3 <code>4-5</code> <strong>dibebaskan</strong> dari syarat <code>payback</code> finansial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai seluruh <em>safety-critical devices</em> di dalam <em>CMMS</em> agar jadwal pengujiannya tidak boleh ditunda karena anggaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghemat <code>Rp4 juta/tahun</code> dengan melewati uji katup pengaman mempertaruhkan kerugian ratusan juta hingga nyawa pekerja. Latihan: Apa nama kategori kegagalan yang tidak terlihat saat operasi normal ini dalam istilah <code>RCM</code>? Jawaban: <em>Hidden failure</em> (kegagalan tersembunyi).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar <em>SIS/SIL</em> industri proses berada di disiplin Teknik K3/Proses.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 9.D dan menjadi landasan menuju Subbab 10.A. Merujuk Moubray (1997) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur kelayakan semua peralatan keselamatan hanya dengan rumus <code>ROI</code> tahunan.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Templat Lembar Prioritas dan Tata Kelola Rapat Anggaran</h2></summary>
<p><strong>Catatan:</strong> Bab 10 mencakup 5 subbab (A s.d. E) dengan fokus pada Templat Lembar Prioritas dan Tata Kelola Rapat Anggaran: Menyediakan format standar pengumpulan data biaya langsung dan tidak langsung per insiden hingga Membangun kesepakatan bersama definisi <code>Rp/jam downtime</code> dan ambang prioritas matriks di seluruh pabrik.</p>
<details>
<summary><h3>A. Templat Kartu Biaya Kegagalan 1 Halaman</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.A: Menyediakan format standar pengumpulan data biaya langsung dan tidak langsung per insiden. Batas: Dapat diterapkan dalam spreadsheet sederhana maupun modul <em>CMMS</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan format standar pengumpulan data biaya langsung dan tidak langsung per insiden.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok 1: Identitas aset, tanggal, mode kegagalan (<code>Buku 15/16</code>).</li>
    <li>Blok 2: Biaya langsung (material, tenaga kerja/lembur, jasa luar, limbah).</li>
    <li>Blok 3: Biaya tidak langsung (<em>downtime</em>, energi <em>ramp-up</em>, <em>scrap</em>, penalti).</li>
    <li>Blok 4: Total biaya, rasio $M$, dan catatan risiko K3/lingkungan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format seragam menjamin angka antar-kejadian dapat dibandingkan secara adil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kartu 1 halaman ini untuk setiap <em>Work Order</em> kritis yang berbiaya atau berdampak tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah <code>20</code> kartu terkumpul dalam <code>6</code> bulan, tim langsung memiliki data sahih untuk menyusun Pareto dan proposal anggaran tahunan. Latihan: Jika ada <code>4</code> blok wajib, blok mana yang wajib ditinjau bersama tim produksi/QC? Jawaban: Blok 3 (biaya tidak langsung: <em>downtime</em> dan <em>scrap</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Dapat diterapkan dalam spreadsheet sederhana maupun modul <em>CMMS</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 9.E dan menjadi landasan menuju Subbab 10.B. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat format laporan berbeda tiap teknisi sehingga sulit dijumlahkan akhir tahun.</p>
</details>
<details>
<summary><h3>B. Menyajikan Proposal Perbaikan yang Meyakinkan Manajemen</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.B: Mengubah temuan teknis menjadi proposal bisnis singkat 3 bagian yang mudah disetujui. Batas: Tidak menggantikan format <em>CAPEX</em> korporat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah temuan teknis menjadi proposal bisnis singkat 3 bagian yang mudah disetujui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1 (<em>Masalah & Kerugian</em>): tampilkan total kerugian tahunan dan <code>1</code> foto bukti terbaik.</li>
    <li>Bagian 2 (<em>Solusi & Biaya</em>): jelaskan solusi praktis beserta total investasi <code>I_0</code>.</li>
    <li>Bagian 3 (<em>Hasil Keuangan</em>): cantumkan <code>S_thn</code>, <code>B/C</code>, <code>ROI</code>, dan <code>Payback (bulan)</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proposal berorientasi keputusan menempatkan angka ringkasan bisnis di paragraf paling atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi presentasi utama <code>1-2</code> slide atau <code>1</code> halaman ringkas; simpan rincian teknis rumus di lampiran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Manajer pabrik lebih cepat menandatangani usulan <em>'Investasi Rp30M menghemat Rp156M/thn, balik modal 2,3 bulan'</em> daripada membaca 10 halaman uraian getaran. Latihan: Urutan informasi mana paling efektif di halaman pertama: riwayat suku cadang atau angka <code>Payback</code> & <code>Kerugian/tahun</code>? Jawaban: Angka kerugian tahunan, solusi, dan <code>Payback</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan format <em>CAPEX</em> korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 10.A dan menjadi landasan menuju Subbab 10.C. Merujuk Gulati (2013) Bab 1 & Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memenuhi slide proposal dengan istilah teknis rumit tanpa menuliskan angka penghematan rupiahnya.</p>
</details>
<details>
<summary><h3>C. Mengukur Keberhasilan Proyek Setelah Dijalankan (Post-Audit)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.C: Memverifikasi apakah penghematan nyata yang terjadi sesuai dengan janji proposal awal. Batas: Audit keuangan formal dikerjakan departemen akuntansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi apakah penghematan nyata yang terjadi sesuai dengan janji proposal awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan frekuensi kegagalan dan total biaya <code>6-12 bulan</code> sesudah proyek terhadap periode sebelumnya.</li>
    <li>Catat bila penghematan aktual melampaui atau meleset dari target.</li>
    <li>Koreksi faktor asumsi estimasi untuk meningkatkan akurasi proposal berikutnya.</li>
    <li>Laporkan keberhasilan nyata guna membangun kepercayaan manajemen pada tim keandalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akurasi estimasi: $\%\text{Realisasi} = (S_{\text{aktual}} / S_{\text{rencana}}) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwalkan pengingat <code>6 bulan</code> dan <code>12 bulan</code> pasca-proyek untuk meninjau ulang data <em>CMMS</em> aset tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek yang menjanjikan penghematan <code>Rp100 juta/thn</code> terbukti menghemat <code>Rp115 juta/thn</code> (<code>115%</code> realisasi) berkat penurunan <em>scrap</em> tambahan. Latihan: Mengapa <em>post-audit</em> penting meski proyek terlihat berhasil? Jawaban: Membuktikan nilai nyata tim keandalan kepada pimpinan sehingga anggaran tahun berikutnya lebih mudah disetujui.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit keuangan formal dikerjakan departemen akuntansi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 10.B dan menjadi landasan menuju Subbab 10.D. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak pernah memeriksa kembali hasil nyata setelah dana proyek selesai dibelanjakan.</p>
</details>
<details>
<summary><h3>D. Menghindari Lima Jebakan Umum Perhitungan Biaya Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.D: Merangkum kesalahan kalkulasi yang paling sering merusak kredibilitas proposal pemeliharaan. Batas: Ringkasan pengendalian mutu analisis Buku 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum kesalahan kalkulasi yang paling sering merusak kredibilitas proposal pemeliharaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Menghitung <em>downtime</em> memakai harga jual kotor tanpa mengecek margin/kapasitas.</li>
    <li>2. Menggelembungkan frekuensi kejadian dari satu tahun terburuk yang tidak normal.</li>
    <li>3. Lupa mengurangkan biaya perawatan rutin baru dari penghematan tahunan.</li>
    <li>4. Memasukkan biaya <em>scrap</em> dua kali (sudah dihitung di <em>lost production</em>, dihitung lagi terpisah).</li>
    <li>5. Mengabaikan <em>hidden failure</em> keselamatan hanya karena belum pernah menimbulkan kerugian uang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kredibilitas angka yang jujur dan konservatif lebih kuat daripada angka besar namun mudah dipatahkan tim keuangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji silang bersama satu rekan dari tim produksi/keuangan sebelum proposal resmi diajukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memangkas taksiran penghematan dari klaim berlebihan <code>Rp500M</code> ke angka konservatif terverifikasi <code>Rp320M</code> justru mempercepat persetujuan anggaran karena tidak dibantah. Latihan: Apa istilah untuk kesalahan menghitung <em>lost unit</em> sekaligus <em>downtime</em> untuk jam yang sama? Jawaban: Perhitungan ganda (<em>double counting</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan pengendalian mutu analisis Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 10.C dan menjadi landasan menuju Subbab 10.E. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka terburuk tanpa memberi catatan asumsi transparan.</p>
</details>
<details>
<summary><h3>E. Menyelaraskan Bahasa Teknik, Produksi, dan Keuangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.E: Membangun kesepakatan bersama definisi <code>Rp/jam downtime</code> dan ambang prioritas matriks di seluruh pabrik. Batas: Tata kelola organisasi pemeliharaan dibahas lebih luas pada rumpun Manajemen Aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun kesepakatan bersama definisi <code>Rp/jam downtime</code> dan ambang prioritas matriks di seluruh pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Libatkan perwakilan Teknik, Produksi, K3, dan Keuangan saat menyusun skala matriks <code>5×5</code>.</li>
    <li>Perbarui nilai <code>Rp/jam downtime</code> setahun sekali mengikuti harga pasar dan margin baru.</li>
    <li>Gunakan satu sumber data tunggal (<em>CMMS</em>) agar tidak ada dua versi angka berbeda di rapat.</li>
    <li>Komunikasi selaras mempercepat eksekusi perbaikan nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsensus tarif standar tahunan mencegah perdebatan berulang setiap kali terjadi insiden.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Adakan lokakarya singkat <code>1</code> jam tiap awal tahun untuk mengesahkan tabel skor konsekuensi dan tarif <em>downtime</em> bersama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat semua departemen sudah menyepakati nilai <code>Rp16 juta/jam</code> sejak Januari, rapat insiden bulan Juli langsung fokus mencari solusi bukan berdebat soal angka kerugian. Latihan: Kapan tarif <em>downtime</em> standar perlu direvisi di tengah tahun? Jawaban: Saat terjadi perubahan besar pada harga jual, biaya bahan baku, atau jam operasi penuh pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola organisasi pemeliharaan dibahas lebih luas pada rumpun Manajemen Aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 10.D dan menjadi landasan menuju Subbab 11.A. Merujuk Moubray (1997) dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tarif kerugian produksi sepihak tanpa konfirmasi dari bagian keuangan.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Menghitung Biaya Risiko Keselamatan, Lingkungan, dan Regulasi</h2></summary>
<p><strong>Catatan:</strong> Bab 11 mencakup 5 subbab (A s.d. E) dengan fokus pada Menghitung Biaya Risiko Keselamatan, Lingkungan, dan Regulasi: Memahami pos biaya nyata yang muncul saat kegagalan mesin memicu insiden keselamatan hingga Menyediakan tiga pertanyaan cepat sebelum memasukkan usulan ke pemeringkatan rupiah murni.</p>
<details>
<summary><h3>A. Biaya Langsung Insiden K3 dan Penghentian Operasi Wajib</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.A: Memahami pos biaya nyata yang muncul saat kegagalan mesin memicu insiden keselamatan. Batas: Standar hukum K3 nasional dibahas pada rumpun K3 Industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami pos biaya nyata yang muncul saat kegagalan mesin memicu insiden keselamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya pengobatan, evakuasi, dan santunan tenaga kerja.</li>
    <li>Biaya investigasi resmi dan penghentian lini wajib oleh inspektur K3.</li>
    <li>Waktu perbaikan tambahan untuk pemasangan pengaman ulang.</li>
    <li>Seluruh risiko K3 berat tidak boleh ditunda demi mengejar penghematan kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya insiden K3 jauh melampaui nilai tagihan medis karena mencakup henti operasi wajib.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selalu potensi bahaya K3 sebagai prioritas paling atas sebelum masuk ke tabel <code>B/C</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>guard</em> pengaman sabuk seharga <code>Rp1,5 juta</code> yang tidak dipasang ulang dapat berujung insiden cedera dan henti produksi <code>3 hari</code> (<code>Rp200 juta+</code>). Latihan: Mengapa proyek K3 diberi status <em>mandatory</em> tanpa syarat <code>Payback</code>? Jawaban: Karena keselamatan jiwa dan kepatuhan hukum tidak dapat dikompromikan oleh imbal hasil finansial.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar hukum K3 nasional dibahas pada rumpun K3 Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 10.E dan menjadi landasan menuju Subbab 11.B. Merujuk Moubray (1997) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda perbaikan pelindung mesin berputar karena alasan biaya suku cadang belum dianggarkan.</p>
</details>
<details>
<summary><h3>B. Biaya Denda Lingkungan dan Remediasi Tumpahan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.B: Menghitung konsekuensi finansial kebocoran oli, bahan kimia, atau emisi akibat kegagalan mesin. Batas: Pengelolaan limbah industri lengkap dibahas di bidang Ilmu Lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konsekuensi finansial kebocoran oli, bahan kimia, atau emisi akibat kegagalan mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya pembersihan tanah/saluran air terkontaminasi (<em>remediation</em>).</li>
    <li>Denda pelanggaran baku mutu limbah atau emisi dari regulator.</li>
    <li>Biaya penghentian sementara fasilitas sampai kebocoran tuntas.</li>
    <li>Pencegahan (<em>bund wall</em>, <em>seal</em> ganda, sensor bocor) jauh lebih murah daripada remediasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya lingkungan = <code>pembersihan darurat + denda + henti produksi + kerusakan reputasi</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai seluruh tangki oli besar, pompa kimia, dan pipa limbah sebagai aset berkonsekuensi lingkungan tinggi pada matriks <code>5×5</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tumpahan <code>500 L</code> oli ke saluran pembuangan pabrik bisa menelan biaya remediasi <code>Rp80 juta</code>, jauh di atas harga penggantian <em>seal</em> pencegahan <code>Rp2 juta</code>. Latihan: Berapa kali lipat biaya remediasi dibanding pencegahan pada contoh tersebut? Jawaban: <code>80 / 2 = 40×</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan limbah industri lengkap dibahas di bidang Ilmu Lingkungan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 11.A dan menjadi landasan menuju Subbab 11.C. Merujuk Moubray (1997) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung biaya oli baru yang hilang tanpa memasukkan biaya pembersihan tumpahan.</p>
</details>
<details>
<summary><h3>C. Mengukur Dampak Risiko Hukum dan Garansi Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.C: Menjelaskan biaya tidak terduga bila kegagalan mesin menghasilkan produk cacat yang lolos ke pasar. Batas: Tidak membahas klausul hukum perjanjian garansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan biaya tidak terduga bila kegagalan mesin menghasilkan produk cacat yang lolos ke pasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya penarikan produk (<em>product recall</em>) dan penggantian klaim garansi.</li>
    <li>Biaya inspeksi ulang <code>100%</code> di gudang maupun lokasi pelanggan.</li>
    <li>Risiko kehilangan kontrak pasokan jangka panjang.</li>
    <li>Menekankan pentingnya integrasi pemeriksaan mutu (<code>Control Plan</code>) dengan kondisi mesin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya kegagalan eksternal (<code>External Failure Cost</code>) umumnya <code>5-10×</code> lebih mahal daripada menahan produk di dalam pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan potensi lolosnya produk cacat ke konsumen saat menetapkan skor <strong>Severity</strong> di lembar <code>FMEA</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu batch komponen cacat akibat keausan <em>die</em> mesin yang menelan biaya <code>Rp5 juta</code> di lini produksi bisa berubah menjadi <code>Rp60 juta</code> bila sudah terkirim ke pelanggan. Latihan: Mengapa pencegahan di dalam mesin lebih ekonomis daripada penyortiran akhir? Jawaban: Mencegah cacat sebelum dibuat menghemat bahan baku sekaligus waktu inspeksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klausul hukum perjanjian garansi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 11.B dan menjadi landasan menuju Subbab 11.D. Merujuk Carlson (2012) Bab 3 dan AIAG & VDA (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>cost of quality</em> hanya berlaku untuk produk jadi yang ditolak sebelum keluar gerbang.</p>
</details>
<details>
<summary><h3>D. Menetapkan Ambang Batas Nol Toleransi untuk Aset Kritis K3</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.D: Menentukan aturan penguncian jadwal uji dan penghentian aman bagi alat pengaman pabrik. Batas: Standar teknis perangkat pengaman mengikuti kode <code>NFPA/ISO</code> terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan aturan penguncian jadwal uji dan penghentian aman bagi alat pengaman pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alat pengaman: katup pelepas tekanan, tombol <em>E-stop</em>, <em>interlock</em> pintu, detektor gas.</li>
    <li>Jika alat pengaman rusak, mesin <strong>tidak boleh</strong> dipaksa tetap jalan.</li>
    <li>Jadwal pengujian wajib dicatat di <em>CMMS</em> dengan tingkat prioritas <code>P1</code>.</li>
    <li>Kepatuhan diaudit tiap kuartal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan fungsi proteksi meniadakan lapisan pertahanan terakhir pabrik terhadap insiden katastropik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci seluruh <em>safety-critical assets</em> dalam daftar terpisah agar tidak pernah tergeser oleh tiket perbaikan kosmetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan tungku tanpa sensor <em>high-limit</em> berfungsi dapat menghancurkan seluruh beban dan memicu kebakaran; biaya perbaikan sensor hanya <code>Rp1 juta</code>. Latihan: Apa keputusan operasional benar saat tombol <em>E-stop</em> lini utama rusak? Jawaban: Hentikan mesin sementara hingga <em>E-stop</em> diperbaiki atau kontrol pengaman setara disahkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar teknis perangkat pengaman mengikuti kode <code>NFPA/ISO</code> terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 11.C dan menjadi landasan menuju Subbab 11.E. Merujuk Moubray (1997) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikat atau mem-<em>bypass</em> sakelar pengaman pintu demi mengejar target output shift.</p>
</details>
<details>
<summary><h3>E. Ringkasan Skor K3-Lingkungan pada Formulir Prioritas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.E: Menyediakan tiga pertanyaan cepat sebelum memasukkan usulan ke pemeringkatan rupiah murni. Batas: Ringkasan operasional Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan tiga pertanyaan cepat sebelum memasukkan usulan ke pemeringkatan rupiah murni.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Apakah kegagalan dapat mencederai personel?</li>
    <li>2. Apakah kegagalan dapat memicu pencemaran atau pelanggaran izin lingkungan?</li>
    <li>3. Apakah kegagalan melumpuhkan alat pengaman (<em>hidden failure</em>)?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika salah satu jawaban adalah <code>Ya</code>, usulan langsung berstatus <strong>Prioritas Wajib</strong>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan ketiga pertanyaan penyaring di bagian atas setiap formulir pengajuan perbaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penyaring 30 detik ini menjaga agar rapat anggaran tetap adil secara etika maupun bisnis. Latihan: Bila ketiga pertanyaan dijawab <code>Tidak</code>, metode apa yang dipakai berikutnya untuk mengurutkan proyek? Jawaban: Peringkat risiko <code>5×5</code> dan rasio biaya-manfaat (<code>B/C</code>, <code>ROI</code>, <code>Payback</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 11.D dan menjadi landasan menuju Subbab 12.A. Merujuk Moubray (1997) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan perbaikan pengaman mesin berhadapan langsung dengan proyek penghematan listrik.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Mengukur Biaya Suku Cadang Kritis dan Risiko Stok Kosong</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mencakup 5 subbab (A s.d. E) dengan fokus pada Mengukur Biaya Suku Cadang Kritis dan Risiko Stok Kosong: Menyeimbangkan modal tertahan di gudang terhadap kerugian <em>downtime</em> menunggu barang <em>indent</em> hingga Menyusun daftar periksa singkat 4 poin untuk menyelaraskan stok gudang dengan data kegagalan terbaru.</p>
<details>
<summary><h3>A. Biaya Menyimpan Stok (Holding Cost) vs Biaya Kehabisan Stok (Stockout)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.A: Menyeimbangkan modal tertahan di gudang terhadap kerugian <em>downtime</em> menunggu barang <em>indent</em>. Batas: Model stok lanjutan <em>EOQ/Poisson</em> berada di rumpun Manajemen Aset/Logistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyeimbangkan modal tertahan di gudang terhadap kerugian <em>downtime</em> menunggu barang <em>indent</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyimpan terlalu banyak suku cadang mengikat modal kerja dan memakan ruang/asuransi gudang.</li>
    <li>Kekurangan satu bantalan kritis saat mesin mati bisa memicu kerugian <em>downtime</em> berhari-hari.</li>
    <li>Target stok optimal (<em>min-max</em>) disusun berdasarkan kritisitas mesin dan <em>lead time</em> pemasok.</li>
    <li>Aset non-kritis ber-<em>lead time</em> pendek cukup dibeli saat perlu (<em>just-in-time</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan gudang: <code>biaya simpan tahunan (holding cost)</code> vs <code>biaya risiko stockout (peluang gagal × downtime × lead time)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hanya simpan <em>insurance spare</em> (stok asuransi) bagi suku cadang yang <em>lead time</em>-nya panjang dan menghentikan produksi utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu set roda gigi khusus seharga <code>Rp40 juta</code> dengan <em>lead time</em> <code>12 minggu</code> memiliki biaya simpan tahunan sekitar <code>20%</code> (<code>Rp8 juta/tahun</code>), jauh lebih murah dibanding risiko <em>downtime</em> <code>1</code> minggu saja (<code>Rp200 juta+</code>). Latihan: Berapa biaya simpan tahunan jika harga stok <code>Rp50 juta</code> dan tarif <em>holding</em> <code>20%</code>? Jawaban: <code>Rp10 juta/tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Model stok lanjutan <em>EOQ/Poisson</em> berada di rumpun Manajemen Aset/Logistik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 11.E dan menjadi landasan menuju Subbab 12.B. Merujuk Gulati (2013) Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memangkas seluruh stok suku cadang kritis demi mempercantik laporan modal kerja jangka pendek.</p>
</details>
<details>
<summary><h3>B. Menentukan Stock Kritis dari Lead Time dan Downtime</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.B: Menyediakan aturan praktis memilah suku cadang ke dalam tiga kelas persediaan. Batas: Pengelolaan pergudangan lengkap dibahas pada rumpun Manajemen Aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan aturan praktis memilah suku cadang ke dalam tiga kelas persediaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelas <code>A</code> (Kritis - <em>must stock</em>): <em>bottleneck</em>, <em>lead time</em> <code>&gt; 2 minggu</code>, tanpa cadangan.</li>
    <li>Kelas <code>B</code> (Penting - <em>controlled min-max</em>): pemakaian rutin, <em>lead time</em> sedang.</li>
    <li>Kelas <code>C</code> (Standar - <em>buy on demand</em>): mur/baut umum tersedia di toko terdekat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi <code>VED</code> (<em>Vital, Essential, Desirable</em>) memprioritaskan ketersediaan barang bukan hanya berdasarkan harga belinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan tanda <code>VITAL</code> pada kode barang suku cadang kritis di gudang agar tidak pernah habis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>seal</em> khusus seharga <code>Rp250.000</code> yang hanya bisa dipesan <em>indent</em> <code>4 minggu</code> tetap masuk kelas <code>Vital</code> bila menghentikan lini utama. Latihan: Mengapa baut standar <code>M10</code> murah tidak perlu disimpan dalam jumlah raksasa jika toko lokal selalu siap sedia? Jawaban: Karena <em>lead time</em>-nya hampir nol sehingga biaya simpan tidak sebanding dengan risikonya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan pergudangan lengkap dibahas pada rumpun Manajemen Aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 12.A dan menjadi landasan menuju Subbab 12.C. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklasifikasikan suku cadang hanya dari harga beli (<em>ABC</em> murni) tanpa melihat dampak <em>downtime</em>.</p>
</details>
<details>
<summary><h3>C. Menghitung Biaya Kirim Darurat (Expedite Cost) Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.C: Mencatat pengeluaran tambahan akibat sering memesan suku cadang secara mendadak. Batas: Tidak membahas manajemen negosiasi vendor penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencatat pengeluaran tambahan akibat sering memesan suku cadang secara mendadak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kirim udara kilat dan lembur pemasok sering melonjakkan harga <code>2-4×</code> lipat.</li>
    <li>Pengeluaran ini adalah sinyal jelas bahwa titik pemesanan ulang (<em>reorder point</em>) gudang terlalu rendah.</li>
    <li>Menyimpan 1 unit ekstra dengan pengiriman laut/darat normal sering langsung menghemat puluhan juta.</li>
    <li>Rekap seluruh ongkos <em>expedite</em> dalam satu baris anggaran khusus agar terlihat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Premi darurat: $C_{\text{exp}} = C_{\text{kirim kilat}} - C_{\text{kirim normal}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila <code>C_exp</code> setahun melampaui biaya simpan <code>1</code> unit stok ekstra, segera naikkan batas stok minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam setahun, pabrik membayar ongkos kirim kilat <code>Rp28 juta</code> akibat <code>4</code> kali kehabisan <em>seal</em> khusus. Menambah <code>2</code> set stok pengaman seharga <code>Rp6 juta</code> (biaya simpan <code>Rp1,2 juta/thn</code>) langsung menghemat hampir <code>Rp27 juta/thn</code>. Latihan: Berapa rata-rata premi darurat per kejadian pada contoh itu? Jawaban: <code>28 / 4 = Rp7 juta/kejadian</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen negosiasi vendor penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 12.B dan menjadi landasan menuju Subbab 12.D. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan biaya kirim udara darurat ke dalam akun biaya umum kantor.</p>
</details>
<details>
<summary><h3>D. Mencegah Biaya Kerusakan Stok Akibat Penyimpanan Buruk</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.D: Menghindari pemborosan akibat suku cadang baru justru rusak di rak sebelum sempat dipakai. Batas: Detail penyimpanan bantalan dirujuk ke Buku 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari pemborosan akibat suku cadang baru justru rusak di rak sebelum sempat dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bantalan baru berkarat atau mengalami <em>false brinelling</em> akibat rak lembap/bergetar (<strong>Buku 16</strong>).</li>
    <li><em>Oil seal</em> dan <em>O-ring</em> karet mengeras/retak jika disimpan di dekat cahaya matahari atau panas.</li>
    <li>Terapkan sistem <em>FIFO</em> (masuk pertama, keluar pertama) dan beri rak kering tertutup.</li>
    <li>Lakukan audit kondisi fisik suku cadang kritis setiap <code>6 bulan</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Umur simpan (<em>shelf life</em>) produk elastomer (<code>O-ring/seal/belt</code>) umumnya terbatas sekitar <code>3-7 tahun</code> tergantung suhu dan kemasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tanggal kedaluwarsa komponen karet dan kondisi kemasan bantalan secara berkala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu kali kegagalan dini akibat memasang <em>seal</em> getas dari gudang panas menghapus seluruh penghematan pembelian grosir. Latihan: Mengapa memutar poros motor cadangan di gudang penting? Jawaban: Mencegah <em>false brinelling</em> pada bantalan selama penyimpanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail penyimpanan bantalan dirujuk ke Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 12.C dan menjadi landasan menuju Subbab 12.E. Merujuk ISO 15243 (2017) dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk suku cadang presisi di lantai gudang terbuka tanpa label tanggal masuk.</p>
</details>
<details>
<summary><h3>E. Ringkasan Tinjauan Stok Kritis Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.E: Menyusun daftar periksa singkat 4 poin untuk menyelaraskan stok gudang dengan data kegagalan terbaru. Batas: Ringkasan operasional Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa singkat 4 poin untuk menyelaraskan stok gudang dengan data kegagalan terbaru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Perbarui daftar <code>Vital</code> dari perubahan <em>Top 10 Bad Actors</em> tahunan.</li>
    <li>2. Periksa kembali <em>lead time</em> aktual pemasok tahun ini.</li>
    <li>3. Evaluasi total biaya <em>expedite</em> yang masih terjadi.</li>
    <li>4. Hapus atau jual kembali suku cadang mesin yang sudah pensiun (<em>obsolete</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peninjauan tahunan menjaga modal gudang tetap sehat sekaligus melindungi pabrik dari <em>downtime</em> panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwalkan tinjauan bersama antara tim Keandalan, Gudang, dan Pembelian tiap kuartal ke-4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membersihkan stok <em>obsolete</em> senilai <code>Rp40 juta</code> membebaskan modal yang dapat dipakai membeli <code>2</code> bantalan kritis baru. Latihan: Siapa tiga pihak yang wajib hadir dalam tinjauan stok kritis tahunan? Jawaban: Tim Keandalan/Pemeliharaan, Gudang (<em>Inventory</em>), dan Pembelian (<em>Procurement</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 12.D dan menjadi landasan menuju Subbab 13.A. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan suku cadang untuk mesin yang sudah dibuang <code>5</code> tahun lalu.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Biaya Waktu Pemulihan (MTTR) dan Efisiensi Perbaikan Darurat</h2></summary>
<p><strong>Catatan:</strong> Bab 13 mencakup 5 subbab (A s.d. E) dengan fokus pada Biaya Waktu Pemulihan (MTTR) dan Efisiensi Perbaikan Darurat: Menghitung nilai finansial mempercepat perbaikan ketika kegagalan tidak terhindarkan hingga Menetapkan tiga angka sederhana yang dipantau bulanan untuk mengukur kecepatan pemulihan.</p>
<details>
<summary><h3>A. Mengapa Setiap Menit Pemangkasan MTTR Bernilai Uang Besar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.A: Menghitung nilai finansial mempercepat perbaikan ketika kegagalan tidak terhindarkan. Batas: Statistik keandalan <code>MTBF/MTTR</code> lanjutan dibahas pada rumpun Teknik Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai finansial mempercepat perbaikan ketika kegagalan tidak terhindarkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Mean Time To Repair</em> (<code>MTTR</code>) mencakup waktu deteksi, tunggu alat/suku cadang, perbaikan, dan uji coba.</li>
    <li>Pada lini <em>bottleneck</em>, memangkas <code>1 jam</code> waktu tunggu alat langsung menghemat jutaan rupiah.</li>
    <li>Pembenahan paling murah biasanya berada di sisi persiapan (<em>kitting</em>, label jelas, alat siap pakai).</li>
    <li>Targetkan penurunan waktu non-teknis (<em>wrench time</em> meningkat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai penghematan MTTR tahunan: $S_{\text{MTTR}} = f \times \Delta t_{\text{MTTR}} \times r_{\text{dt}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah durasi setiap <em>downtime</em> panjang menjadi: <code>tunggu diagnosis</code>, <code>tunggu spare/alat</code>, <code>kerja mekanik aktual</code>, dan <code>uji coba</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kegagalan terjadi <code>8×/tahun</code> pada mesin bernilai <code>Rp15 juta/jam</code> dan pembenahan <em>kitting</em> memangkas rata-rata waktu tunggu <code>0,5 jam/kejadian</code>, penghematannya adalah <code>8 × 0,5 × 15 = Rp60 juta/tahun</code>. Latihan: Berapa penghematan bila yang dipangkas <code>1,0 jam/kejadian</code>? Jawaban: <code>Rp120 juta/tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Statistik keandalan <code>MTBF/MTTR</code> lanjutan dibahas pada rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 12.E dan menjadi landasan menuju Subbab 13.B. Merujuk Gulati (2013) Bab 4 & Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Berfokus hanya menyuruh mekanik bekerja lebih cepat sambil membiarkan mereka <code>45 menit</code> mencari kunci dan izin kerja.</p>
</details>
<details>
<summary><h3>B. Menghitung Kerugian Waktu Tunggu Suku Cadang dan Alat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.B: Mengidentifikasi sumber keterlambatan tersembunyi di luar jam kerja mekanik murni. Batas: Teknik studi gerak/waktu rinci berada di disiplin Teknik Industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi sumber keterlambatan tersembunyi di luar jam kerja mekanik murni.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanik berjalan bolak-balik ke gudang karena daftar alat/baut tidak lengkap.</li>
    <li>Menunggu <em>forklift</em>, <em>crane</em>, atau <em>permit</em> kerja panas terlalu lama.</li>
    <li>Solusi: siapkan <em>staging kit</em> pra-perbaikan untuk pekerjaan berulang.</li>
    <li>Simpan kunci khusus dan <em>manual book</em> di dekat area kerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio waktu kerja produktif (<em>wrench time</em>) banyak bengkel reaktif hanya <code>25-35%</code> dari total jam shift.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur satu kali perbaikan darurat untuk melihat berapa menit terbuang di luar pekerjaan membuka-memasang komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada perbaikan <code>4 jam</code> di mana <code>1,5 jam</code> habis mencari alat dan menunggu gudang, waktu terbuang mencapai <code>37,5%</code> dari total <em>downtime</em>. Latihan: Jika tarif <em>downtime</em> <code>Rp10 juta/jam</code>, berapa nilai uang dari <code>1,5 jam</code> waktu tunggu tersebut? Jawaban: <code>Rp15 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik studi gerak/waktu rinci berada di disiplin Teknik Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 13.A dan menjadi landasan menuju Subbab 13.C. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>MTTR</em> panjang semata-mata karena mekanik bekerja lambat.</p>
</details>
<details>
<summary><h3>C. Menggunakan Prosedur Standar (SOP) untuk Mempercepat Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.C: Menunjukkan bagaimana lembar kerja visual dan <em>checklist</em> menekan salah pasang ulang (<em>rework</em>). Batas: Standar manajemen mutu <code>ISO 9001</code> tidak dibahas penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana lembar kerja visual dan <em>checklist</em> menekan salah pasang ulang (<em>rework</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa SOP, setiap teknisi memiliki cara berbeda sehingga waktu bervariasi jauh.</li>
    <li>Kesalahan kecil seperti lupa memasang <em>shim</em> atau <em>seal</em> terbalik menggandakan <em>downtime</em>.</li>
    <li>SOP ringkas <code>1-2</code> halaman bergambar jauh lebih sering dipakai di bengkel dibanding buku tebal.</li>
    <li>Perbarui SOP setiap kali menemukan trik perbaikan baru yang lebih aman dan cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi durasi perbaikan menurunkan variasi biaya dan risiko <em>infant mortality</em> pasca-perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat SOP bergambar khusus untuk <code>5</code> pekerjaan darurat paling sering di pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu kali lupa memasang <em>spacer</em> memaksa bongkar ulang <em>gearbox</em> selama <code>3 jam</code> tambahan (<code>Rp45 juta</code>). SOP ber-checklist <code>1</code> halaman menghapus kesalahan tersebut. Latihan: Berapa menit tambahan yang dibutuhkan untuk membaca <em>checklist</em> <code>1</code> halaman sebelum merakit? Jawaban: Sekitar <code>2-3 menit</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar manajemen mutu <code>ISO 9001</code> tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 13.B dan menjadi landasan menuju Subbab 13.D. Merujuk Gulati (2013) dan Carlson (2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan SOP hanya di lemari terkunci ruang kantor tanpa salinan di bengkel.</p>
</details>
<details>
<summary><h3>D. Menimbang Biaya Modifikasi untuk Kemudahan Perawatan (Maintainability)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.D: Menjelaskan nilai investasi kecil seperti penutup baut cepat atau port boroskop agar perbaikan masa depan jauh lebih singkat. Batas: Desain <em>DFM/DFA</em> lengkap berada di rumpun Perancangan Mekanikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan nilai investasi kecil seperti penutup baut cepat atau port boroskop agar perbaikan masa depan jauh lebih singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahan lubang inspeksi, <em>quick-disconnect fitting</em>, dan titik angkat (<em>lifting lug</em>) memangkas jam bongkar.</li>
    <li>Menyediakan akses <em>laser alignment</em> bebas hambatan mempercepat <em>overhaul</em>.</li>
    <li>Investasi kecil saat modifikasi terbayar balik berkali-kali sepanjang umur mesin.</li>
    <li>Catat masukan teknisi mengenai kesulitan akses selama rapat evaluasi pasca-gagal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Maintainability</em> adalah kemudahan dan kecepatan sebuah aset untuk dipulihkan ke kondisi kerja normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan satu pertanyaan pasca-perbaikan besar: <em>'Bagian mana yang paling lama dibongkar dan bisa disederhanakan?'</em></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membuat tutup pelindung <em>coupling</em> berengsel (<code>Rp2 juta</code>) memangkas waktu inspeksi bulanan dari <code>45 menit</code> menjadi <code>5 menit</code>, menghemat <code>8 jam/tahun</code> untuk <code>1</code> unit saja. Latihan: Jika ada <code>10</code> mesin serupa, berapa jam kerja/tahun yang dihemat? Jawaban: <code>80 jam/tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain <em>DFM/DFA</em> lengkap berada di rumpun Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 13.C dan menjadi landasan menuju Subbab 13.E. Merujuk Gulati (2013) dan Moubray (1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang tutup pelindung mesin berat yang memerlukan <code>24</code> baut untuk membuka inspeksi rutin.</p>
</details>
<details>
<summary><h3>E. Ringkasan KPI Pemulihan untuk Pemantauan Bulanan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.E: Menetapkan tiga angka sederhana yang dipantau bulanan untuk mengukur kecepatan pemulihan. Batas: Dashboard <em>KPI</em> pemeliharaan penuh dibahas di rumpun Manajemen Aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan tiga angka sederhana yang dipantau bulanan untuk mengukur kecepatan pemulihan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. <code>MTTR</code> rata-rata aset kritis (jam/kejadian).</li>
    <li>2. Jumlah <em>repeat failure</em> dalam <code>30 hari</code> pasca-perbaikan (target <code>0</code>).</li>
    <li>3. Rasio biaya darurat terhadap total biaya pemeliharaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi <code>MTTR</code> turun + <code>repeat failure</code> nol = perbaikan makin cepat dan makin tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan tren ketiga angka ini di papan informasi bengkel agar seluruh tim melihat dampak nyatanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan <em>MTTR</em> dari <code>6 jam</code> menjadi <code>4 jam</code> (<code>-33,3%</code>) pada aset kritis langsung menambah kapasitas produksi tersedia tanpa membeli mesin baru. Latihan: Mengapa angka <code>repeat failure 30 hari</code> penting dipantau bersamaan dengan <code>MTTR</code>? Jawaban: Agar kecepatan perbaikan tidak dikejar dengan mengorbankan kualitas perakitan.</p>
  <h4>Batas Cakupan</h4>
  <p>Dashboard <em>KPI</em> pemeliharaan penuh dibahas di rumpun Manajemen Aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 13.D dan menjadi landasan menuju Subbab 14.A. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau berapa cepat mesin jalan kembali tanpa memantau apakah mesin cepat rusak lagi.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Mengumpulkan Data Biaya dari Sistem CMMS dan Catatan Manual</h2></summary>
<p><strong>Catatan:</strong> Bab 14 mencakup 5 subbab (A s.d. E) dengan fokus pada Mengumpulkan Data Biaya dari Sistem CMMS dan Catatan Manual: Menentukan kolom wajib di <em>Work Order</em> agar perhitungan Buku 17 dapat diandalkan hingga Merangkum rutinitas akhir bulan agar data Buku 17 terus hidup dan menggerakkan tindakan.</p>
<details>
<summary><h3>A. Kualitas Data Minimum yang Dibutuhkan di Setiap Work Order</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.A: Menentukan kolom wajib di <em>Work Order</em> agar perhitungan Buku 17 dapat diandalkan. Batas: Implementasi perangkat lunak <em>CMMS</em> dibahas pada rumpun Manajemen Aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kolom wajib di <em>Work Order</em> agar perhitungan Buku 17 dapat diandalkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>Asset Tag</code>, tanggal/jam mulai henti, tanggal/jam selesai operasi kembali.</li>
    <li>Kode mode kegagalan (<code>ISO/FMEA</code>) dan deskripsi penyebab singkat.</li>
    <li>Daftar suku cadang terpakai dan jam kerja teknisi.</li>
    <li>Apakah kejadian menghentikan produksi (<em>downtime impact</em>: Ya/Tidak).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip <em>garbage in, garbage out</em>: data <code>CMMS</code> yang rapi adalah bahan baku utama analisis prioritas yang akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi jumlah kode pilihan menjadi daftar ringkas yang mudah dipilih teknisi agar kolom tidak dibiarkan kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika hanya <code>40%</code> <em>Work Order</em> yang mencantumkan jam <em>downtime</em>, estimasi kerugian tahunan pabrik bisa meleset lebih dari separuhnya. Latihan: Berapa target kelengkapan data minimal untuk <em>Work Order</em> aset kritis? Jawaban: <code>100%</code> (wajib terisi sebelum tiket boleh ditutup).</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi perangkat lunak <em>CMMS</em> dibahas pada rumpun Manajemen Aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 13.E dan menjadi landasan menuju Subbab 14.B. Merujuk Gulati (2013) Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat formulir digital terlalu panjang (<code>50</code> kolom wajib) sehingga teknisi mengisi asal.</p>
</details>
<details>
<summary><h3>B. Menangani Kondisi Pabrik Kecil yang Belum Memiliki CMMS</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.B: Menyediakan format spreadsheet sederhana 1 lembar untuk tetap dapat menjalankan metode Buku 17. Batas: Bukan pengganti sistem <em>ERP</em> perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan format spreadsheet sederhana 1 lembar untuk tetap dapat menjalankan metode Buku 17.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cukup 1 tabel Excel/Sheets dengan 10 kolom inti.</li>
    <li>Catat langsung dari <em>logbook</em> kertas setiap akhir minggu.</li>
    <li>Gunakan fitur <em>Pivot Table</em> sederhana untuk menghasilkan diagram Pareto bulanan.</li>
    <li>Mulai dari <code>10-20</code> mesin paling penting terlebih dahulu (<em>pilot</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin pencatatan jauh lebih menentukan daripada mahalnya perangkat lunak yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan satu tab untuk <em>Log Kejadian</em> dan satu tab otomatis untuk <em>Pareto & Top 5 Bad Actors</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bengkel menengah tanpa <em>CMMS</em> mahal tetap berhasil memangkas <em>downtime</em> <code>30%</code> hanya dari disiplin mencatat <code>15</code> mesin utama di satu file spreadsheet. Latihan: Berapa kolom minimal yang sudah cukup untuk mulai menghitung <code>C_tot</code> dan <code>Pareto</code>? Jawaban: Sekitar <code>8-10</code> kolom inti.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti sistem <em>ERP</em> perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 14.A dan menjadi landasan menuju Subbab 14.C. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda pencatatan biaya kegagalan sampai perusahaan membeli <em>software CMMS</em> mahal.</p>
</details>
<details>
<summary><h3>C. Mengatasi Data Hilang atau Estimasi Subjektif</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.C: Menjelaskan cara memberi batas ketidakpastian jujur saat catatan sejarah masa lalu tidak lengkap. Batas: Analisis simulasi Monte Carlo tidak dibahas dalam buku pengantar ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara memberi batas ketidakpastian jujur saat catatan sejarah masa lalu tidak lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila jam <em>downtime</em> tidak tercatat pasti, gunakan rentang konservatif (<code>misal 2-4 jam</code>, pakai batas bawah <code>2 jam</code>).</li>
    <li>Pisahkan baris data aktual dari baris estimasi pada laporan.</li>
    <li>Perbaiki pencatatan mulai hari ini agar <code>6</code> bulan ke depan datanya penuh aktual.</li>
    <li>Lakukan uji sensitivitas sederhana (<code>bagaimana jika angkanya ±30%?</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji sensitivitas menguji apakah keputusan tetap sama bila asumsi utama berubah turun <code>30%</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nilai <code>min - tengah - maks</code> untuk asumsi yang paling tidak pasti dalam proposal penting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah usulan perbaikan tetap memberi <code>Payback &lt; 6 bulan</code> bahkan ketika perkiraan <em>downtime</em> dipotong <code>40%</code> - ini membuat keputusan sangat aman disetujui. Latihan: Mengapa memakai angka batas bawah saat data kurang lengkap menguntungkan kredibilitas? Jawaban: Menghindari tuduhan melebih-lebihkan masalah demi mengejar anggaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis simulasi Monte Carlo tidak dibahas dalam buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 14.B dan menjadi landasan menuju Subbab 14.D. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan fakta bahwa sebagian angka biaya hanya perkiraan kasar.</p>
</details>
<details>
<summary><h3>D. Menyatukan Catatan Operasi, Produksi, dan Pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.D: Menghindari perbedaan data jam henti antara laporan operator produksi dan laporan teknisi mekanik. Batas: Integrasi otomatis <em>SCADA-CMMS</em> dibahas pada rumpun Industri 4.0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari perbedaan data jam henti antara laporan operator produksi dan laporan teknisi mekanik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Produksi biasanya mencatat sejak lini berhenti sampai produk pertama keluar baik (<em>operational downtime</em>).</li>
    <li>Mekanik sering hanya mencatat sejak menerima panggilan sampai baut selesai dikencangkan (<em>wrench downtime</em>).</li>
    <li>Selisih di antara keduanya (tunggu laporan + <em>ramp-up</em>) adalah kerugian nyata yang wajib dicatat.</li>
    <li>Rekonsiliasi data singkat mingguan menyamakan satu versi kebenaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih waktu: $t_{\text{operasional}} = t_{\text{respon}} + t_{\text{mekanik}} + t_{\text{ramp-up}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>operational downtime</em> dari sisi produksi untuk menghitung kerugian rupiah nyata, dan gunakan <em>wrench downtime</em> untuk evaluasi internal bengkel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila produksi mencatat <code>5 jam</code> henti tetapi mekanik mencatat <code>2,5 jam</code> kerja, ada <code>2,5 jam</code> waktu respon dan <em>ramp-up</em> yang bernilai uang nyata. Latihan: Jika tarif <em>downtime</em> <code>Rp10 juta/jam</code>, berapa nilai uang yang 'hilang dari catatan' jika hanya memakai laporan mekanik? Jawaban: <code>2,5 × 10 = Rp25 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi otomatis <em>SCADA-CMMS</em> dibahas pada rumpun Industri 4.0.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 14.C dan menjadi landasan menuju Subbab 14.E. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan laporan bengkel vs laporan produksi tanpa memahami perbedaan titik mulai dan akhir pencatatan.</p>
</details>
<details>
<summary><h3>E. Ringkasan Siklus Pelaporan Biaya Bulanan 1 Jam</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.E: Merangkum rutinitas akhir bulan agar data Buku 17 terus hidup dan menggerakkan tindakan. Batas: Ringkasan operasional Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum rutinitas akhir bulan agar data Buku 17 terus hidup dan menggerakkan tindakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tutup seluruh tiket kritis bulan tersebut dan lengkapi kolom biaya.</li>
    <li>Perbarui grafik Pareto <code>Top 5 Bad Actors</code> dan tren total biaya kegagalan.</li>
    <li>Pilih <code>1-2</code> prioritas utama untuk diinvestigasi lebih dalam (<strong>Buku 15/16</strong>).</li>
    <li>Sajikan ringkasan 1 halaman dalam rapat bulanan manajemen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ritme bulanan menjaga perhatian organisasi tetap terarah pada pengurangan kerugian nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan tanggal tetap (misal hari kerja ke-3 tiap bulan) untuk merampungkan tinjauan <code>1 jam</code> ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rutin bulanan singkat <code>1 jam</code> jauh lebih efektif daripada audit besar setahun sekali saat kerugian sudah menumpuk tinggi. Latihan: Apa manfaat menyajikan tren total biaya kegagalan dalam grafik bulanan? Jawaban: Terlihat jelas apakah program pencegahan benar-benar menurunkan rupiah kerugian.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 14.D dan menjadi landasan menuju Subbab 15.A. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengumpulkan data tanpa pernah meninjau dan memakainya untuk mengambil keputusan.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Contoh Evaluasi Berbagai Skenario Industri</h2></summary>
<p><strong>Catatan:</strong> Bab 15 mencakup 5 subbab (A s.d. E) dengan fokus pada Contoh Evaluasi Berbagai Skenario Industri: Menghitung akumulasi kerugian besar dari gangguan mikro (<em>micro-stop</em>) yang sering diabaikan hingga Merangkum pola umum yang konsisten muncul di semua industri manufaktur dan proses.</p>
<details>
<summary><h3>A. Skenario Pabrik Makanan: Mesin Pengemas Berhenti Sesaat Berulang</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.A: Menghitung akumulasi kerugian besar dari gangguan mikro (<em>micro-stop</em>) yang sering diabaikan. Batas: Integrasi penuh <em>OEE Availability</em> berada di rumpun Manajemen Aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung akumulasi kerugian besar dari gangguan mikro (<em>micro-stop</em>) yang sering diabaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah: <em>micro-stop</em> <code>5 menit</code> terjadi <code>12×/shift</code> (<code>2 shift/hari</code>, <code>300 hari/thn</code>).</li>
    <li>Total jam hilang: <code>5/60 × 12 × 2 × 300 = 600 jam/tahun</code>!</li>
    <li>Sering dianggap 'tidak ada biaya bengkel' karena operator mereset sendiri.</li>
    <li>Pemasangan sensor/perbaikan pegas seharga <code>Rp15 juta</code> langsung menghemat ratusan jam produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerugian tahunan mikro-stop: $C_{\text{micro}} = (t_{\text{menit}}/60) \times f_{\text{shift}} \times n_{\text{shift}} \times n_{\text{hari}} \times r_{\text{dt}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat <em>micro-stop</em> selama satu minggu sampling untuk mengetahui frekuensi aslinya sebelum menilai enteng.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tarif <code>Rp2 juta/jam</code> produksi terlewat, <code>600 jam/thn</code> akibat <em>micro-stop</em> menelan <code>Rp1,2 Miliar/tahun</code>! Latihan: Hitung total jam hilang per tahun untuk <em>micro-stop</em> <code>3 menit</code> yang terjadi <code>10×/hari</code> selama <code>250 hari/tahun</code>! Jawaban: <code>(3/60) × 10 × 250 = 125 jam/tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi penuh <em>OEE Availability</em> berada di rumpun Manajemen Aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 14.E dan menjadi landasan menuju Subbab 15.B. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung kerusakan yang memanggil mekanik dan melewatkan ratusan gangguan kecil yang di-reset operator.</p>
</details>
<details>
<summary><h3>B. Skenario Tambang: Kegagalan Gearbox Conveyor di Area Terpencil</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.B: Menghitung lonjakan biaya logistik, alat berat, dan <em>downtime</em> jarak jauh. Batas: Tidak membahas manajemen logistik pertambangan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung lonjakan biaya logistik, alat berat, dan <em>downtime</em> jarak jauh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya pengiriman helikopter/truk khusus dan mobilisasi mekanik jauh melampaui harga suku cadang.</li>
    <li>Waktu tunggu alat angkat besar menambah <code>downtime</code> berhari-hari.</li>
    <li>Stok asuransi (<em>insurance spare</em>) dan pemantauan kondisi jarak jauh menjadi sangat bernilai.</li>
    <li>Menekankan bobot tinggi pada faktor <em>lead time</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lokasi terpencil, porsi biaya logistik dan <em>downtime</em> dapat menembus <code>80-95%</code> dari total biaya kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan selalu <em>waktu mobilisasi</em> dalam hitungan <em>MTTR</em> untuk lokasi di luar area bengkel utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika <code>1</code> hari <em>conveyor</em> tambang berhenti merugikan <code>Rp300 juta</code>, waktu tunggu mobilisasi truk derek <code>1,5 hari</code> saja sudah menghabiskan <code>Rp450 juta</code>. Latihan: Mengapa <em>condition monitoring</em> dini lebih penting di lokasi terpencil dibanding pabrik kota? Jawaban: Karena pengiriman suku cadang dan tim perbaikan terencana jauh lebih murah daripada mobilisasi darurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen logistik pertambangan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 15.A dan menjadi landasan menuju Subbab 15.C. Merujuk Moubray (1997) dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan estimasi <em>MTTR</em> lokasi terpencil dengan bengkel utama di dalam kota.</p>
</details>
<details>
<summary><h3>C. Skenario Pembangkit Listrik: Evaluasi Redundansi Pompa Cadangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.C: Menunjukkan bagaimana keberadaan pompa cadangan menurunkan biaya risiko <em>downtime</em> secara drastis. Batas: Pemodelan diagram blok keandalan (<code>RBD</code>) berada di rumpun Teknik Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana keberadaan pompa cadangan menurunkan biaya risiko <em>downtime</em> secara drastis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat ada pompa cadangan (<code>1 duty + 1 standby</code>), kegagalan 1 pompa mungkin menghasilkan <em>downtime</em> nol.</li>
    <li>Namun risiko tetap naik tajam selama pompa utama diperbaiki (tidak ada cadangan lagi!).</li>
    <li>Pastikan pompa <em>standby</em> rutin dicek agar tidak mengalami <em>hidden failure</em> atau <em>false brinelling</em>.</li>
    <li>Kecepatan perbaikan pompa rusak tetap penting untuk memulihkan perlindungan redundansi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem paralel <code>1+1</code> menurunkan peluang henti produksi total, selama kedua unit tidak gagal bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan skor konsekuensi lebih rendah untuk kegagalan satu unit paralel bila unit cadangan terbukti siap pakai, namun jaga prioritas perbaikan tetap tinggi sampai redundansi pulih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pompa <em>duty</em> gagal namun pompa <em>standby</em> langsung mengambil alih (<code>0 jam</code> henti), biaya kerugian hanya sebesar perbaikan langsung (<code>Rp15 juta</code>). Bila pompa <em>standby</em> ternyata macet (<em>false brinelling</em>), kerugian melonjak ke <code>Rp200 juta+</code>. Latihan: Apa istilah risiko saat kedua pompa sama-sama rusak? Jawaban: <em>Common-cause failure</em> atau kehilangan redundansi total.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan diagram blok keandalan (<code>RBD</code>) berada di rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 15.B dan menjadi landasan menuju Subbab 15.D. Merujuk Moubray (1997) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pompa rusak tergeletak berbulan-bulan karena merasa masih ada pompa cadangan.</p>
</details>
<details>
<summary><h3>D. Skenario Bengkel Mesin: Menilai Upgrade Pahatan vs Peningkatan Mutu</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.D: Membandingkan penghematan <em>tool life</em> kecil terhadap pencegahan kerusakan <em>spindle</em> utama. Batas: Tidak membahas proses pemesinan CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan penghematan <em>tool life</em> kecil terhadap pencegahan kerusakan <em>spindle</em> utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peningkatan getaran dari pahat murah tumpul bisa merusak bantalan <em>spindle</em> mesin CNC.</li>
    <li>Biaya ganti bantalan <em>spindle</em> (<code>Rp80 juta</code>) jauh melampaui penghematan beli pahat murah (<code>Rp10 juta/thn</code>).</li>
    <li>Pendekatan Buku 17 melihat <strong>total dampak sistem</strong>, bukan hanya harga komponen termurah.</li>
    <li>Penghematan palsu (<em>false economy</em>) sering menghasilkan kerugian jauh lebih besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan palsu (<em>false economy</em>) terjadi saat memangkas biaya di satu pos kecil justru memicu kerugian besar di pos aset utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi selalu dampak samping (<em>secondary damage</em>) sebelum menyetujui penggantian suku cadang ke kualitas lebih murah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghemat <code>Rp10 juta/thn</code> dengan membeli pahat kualitas rendah yang akhirnya memicu kerusakan <em>spindle</em> <code>Rp80 juta</code> menciptakan rugi bersih <code>Rp70 juta</code>. Latihan: Sebutkan contoh lain <em>false economy</em> pada <em>gearbox</em>! Jawaban: Membeli oli hidrolik murah menggantikan oli gigi <code>EP</code> hingga gigi mengalami <em>scuffing</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses pemesinan CNC.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 15.C dan menjadi landasan menuju Subbab 15.E. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi kinerja bagian pembelian semata dari diskon harga beli awal tanpa menghitung biaya kerusakan mesin.</p>
</details>
<details>
<summary><h3>E. Ringkasan Pelajaran Lintas Sektor Industri</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.E: Merangkum pola umum yang konsisten muncul di semua industri manufaktur dan proses. Batas: Ringkasan operasional Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum pola umum yang konsisten muncul di semua industri manufaktur dan proses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Gangguan kecil berulang (<em>micro-stop</em>) sering menyembunyikan kerugian tahunan terbesar.</li>
    <li>2. Lokasi terpencil dan mesin <em>bottleneck</em> menuntut fokus pada pencegahan dini dan stok kritis.</li>
    <li>3. Redundansi hanya melindungi bila unit cadangan terawat baik.</li>
    <li>4. Hindari <em>false economy</em> yang memicu kerusakan sekunder mahal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip ekonomi kegagalan berlaku universal lintas industri dengan menyesuaikan parameter lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan keempat pelajaran ini sebagai bahan pembanding saat meninjau daftar risiko tahunan pabrik Anda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keempat pola tersebut membantu tim menemukan 'kebocoran uang tersembunyi' bahkan sebelum terjadi kerusakan besar. Latihan: Pelajaran mana yang paling relevan bila pabrik Anda penuh mesin cadangan paralel? Jawaban: Menjaga unit cadangan agar bebas <em>hidden failure</em> dan segera memulihkan unit rusak.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 15.D dan menjadi landasan menuju Subbab 16.A. Merujuk Gulati (2013) dan Moubray (1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap metode biaya kegagalan hanya cocok untuk pabrik otomotif raksasa.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Komunikasi Efektif dan Menjaga Komitmen Tim Terhadap Biaya</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mencakup 5 subbab (A s.d. E) dengan fokus pada Komunikasi Efektif dan Menjaga Komitmen Tim Terhadap Biaya: Menyederhanakan tabel teknis agar pimpinan dapat memutuskan dalam waktu singkat hingga Merangkum 5 pengecekan akhir sebelum usulan perbaikan diajukan ke rapat manajemen.</p>
<details>
<summary><h3>A. Mengubah Laporan Teknis Menjadi Bahasa Keputusan Eksekutif</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.A: Menyederhanakan tabel teknis agar pimpinan dapat memutuskan dalam waktu singkat. Batas: Tidak membahas teknik presentasi korporat umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan tabel teknis agar pimpinan dapat memutuskan dalam waktu singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pimpinan membutuhkan <code>4</code> informasi utama: <em>berapa kerugiannya, apa solusinya, berapa biayanya, kapan balik modal</em>.</li>
    <li>Gunakan grafik batang sederhana (Pareto atau sebelum-sesudah) dibanding paragraf panjang.</li>
    <li>Hindari terlalu banyak jargon metalurgi tanpa penjelasan dampak bisnisnya.</li>
    <li>Sertakan opsi alternatif (<code>Opsi A: status quo</code>, <code>Opsi B: perbaikan penuh</code>, <code>Opsi C: bertahap</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur presentasi 3 langkah: <code>Kondisi &amp; Risiko</code> $\rightarrow$ <code>Opsi &amp; Biaya</code> $\rightarrow$ <code>Rekomendasi Terpilih</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji baca proposal Anda: jika pesan inti tidak tertangkap dalam <code>30 detik</code> pertama, ringkas kembali halaman depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyajikan <code>3</code> opsi jelas beserta risiko <em>status quo</em> membantu pimpinan mengambil keputusan tepat tanpa menunda-nunda. Latihan: Apa dampak menyajikan hanya <code>1</code> opsi tanpa perbandingan <em>status quo</em>? Jawaban: Pimpinan sulit melihat seberapa besar kerugian jika proyek tidak dikerjakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik presentasi korporat umum.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 15.E dan menjadi landasan menuju Subbab 16.B. Merujuk Gulati (2013) Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk 25 halaman data mentah pada presentasi 10 menit kepada direksi.</p>
</details>
<details>
<summary><h3>B. Melibatkan Operator dan Teknisi dalam Pencatatan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.B: Membangun kesadaran tim lapangan mengapa pengisian <em>Work Order</em> yang jujur membantu pekerjaan mereka sendiri. Batas: Topik kepemimpinan SDM dibahas pada rumpun Manajemen Pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun kesadaran tim lapangan mengapa pengisian <em>Work Order</em> yang jujur membantu pekerjaan mereka sendiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jelaskan bahwa data biaya yang akurat membantu manajemen menyetujui pembelian alat dan suku cadang baru.</li>
    <li>Hindari menjadikan angka biaya sebagai alat menyalahkan shift tertentu.</li>
    <li>Berikan umpan balik positif saat laporan mereka memicu perbaikan alat kerja yang memudahkan.</li>
    <li>Keterlibatan lapangan meningkatkan kualitas data hingga berkali-kali lipat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Budaya pelaporan sehat (<em>just culture</em>) mendorong transparansi masalah dini dibanding menyembunyikannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagikan contoh nyata keberhasilan <em>'usulan teknisi disetujui berkat data Work Order rapi'</em> dalam rapat pagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika teknisi melihat data mereka benar-benar dipakai membeli <em>induction heater</em> dan <em>laser alignment</em>, kepatuhan pengisian <em>Work Order</em> langsung meningkat tajam. Latihan: Mengapa memakai data <em>downtime</em> untuk menghukum operator merusak kualitas data? Jawaban: Operator akan cenderung menyembunyikan atau mengecilkan catatan henti kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Topik kepemimpinan SDM dibahas pada rumpun Manajemen Pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 16.A dan menjadi landasan menuju Subbab 16.C. Merujuk Moubray (1997) dan Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mewajibkan teknisi mengisi data tanpa pernah memberi tahu bagaimana data tersebut digunakan.</p>
</details>
<details>
<summary><h3>C. Mengukur Perubahan Budaya Melalui Rasio Perawatan Terencana</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.C: Menghubungkan perbaikan prioritas Buku 17 dengan kenaikan porsi pekerjaan terencana (<em>planned work</em>). Batas: Metrik <em>KPI</em> pemeliharaan menyeluruh dirujuk ke rumpun Manajemen Aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan perbaikan prioritas Buku 17 dengan kenaikan porsi pekerjaan terencana (<em>planned work</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pabrik reaktif menghabiskan mayoritas jam kerja pada perbaikan darurat yang mahal.</li>
    <li>Fokus pada <em>Top 5 Bad Actors</em> secara bertahap membebaskan jam kerja mekanik.</li>
    <li>Target ideal industri: rasio <em>planned maintenance</em> <code>&gt;= 75-80%</code>.</li>
    <li>Semakin tinggi rasio terencana, semakin rendah biaya lembur dan <em>downtime</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio terencana: $\%\text{Planned} = (\text{Jam Kerja Terencana} / \text{Total Jam Kerja}) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak angka ini tiap kuartal bersamaan dengan tren total biaya kegagalan tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bengkel yang berhasil menggeser pekerjaan terencana dari <code>40%</code> ke <code>75%</code> memangkas biaya lembur darurat hingga lebih dari separuhnya. Latihan: Jika total jam kerja tim <code>1.000 jam/bulan</code> dan <code>720 jam</code> merupakan pekerjaan terjadwal, berapa persen rasio terencananya? Jawaban: <code>72%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Metrik <em>KPI</em> pemeliharaan menyeluruh dirujuk ke rumpun Manajemen Aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 16.B dan menjadi landasan menuju Subbab 16.D. Merujuk Gulati (2013) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar rasio <em>planned</em> tinggi dengan menunda perbaikan darurat penting hingga minggu depan.</p>
</details>
<details>
<summary><h3>D. Menutup Lingkaran Evaluasi Tahunan dan Roadmap Tahun Depan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.D: Menyusun rencana perbaikan keandalan tahunan berbasis hasil evaluasi biaya dan risiko sepanjang tahun berjalan. Batas: Navigasi menuju manajemen aset strategis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rencana perbaikan keandalan tahunan berbasis hasil evaluasi biaya dan risiko sepanjang tahun berjalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkum seluruh penghematan terverifikasi (<em>post-audit</em>) tahun ini.</li>
    <li>Perbarui daftar <code>Top 10</code> risiko baru yang muncul.</li>
    <li>Ajukan rencana anggaran <code>OPEX/CAPEX</code> tahun depan dengan dukungan angka <code>B/C</code>.</li>
    <li>Tandai proyek besar multi-tahun yang perlu diteruskan ke studi <code>LCC</code> (<strong>Buku 43</strong>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus peningkatan berkelanjutan tahunan (<code>Plan-Do-Check-Act</code>): mengubah data kegagalan hari ini menjadi anggaran pencegahan tahun depan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwalkan sesi tinjauan tahunan <code>2</code> jam di kuartal ke-4 sebagai persiapan rapat anggaran pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan catatan rapi, tim pemeliharaan tidak lagi dipandang sebagai <em>pusat biaya (cost center)</em> semata, melainkan <em>penyelamat keuntungan (value generator)</em>. Latihan: Sebutkan 3 angka utama yang wajib ada di ringkasan tahunan ke pimpinan! Jawaban: Total kerugian tahunan, penghematan terverifikasi dari proyek selesai, dan proyeksi <code>ROI/B/C</code> usulan tahun depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Navigasi menuju manajemen aset strategis.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 16.C dan menjadi landasan menuju Subbab 16.E. Merujuk Gulati (2013) dan Carlson (2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan anggaran tahun depan dengan sekadar menambah <code>5-10%</code> dari tahun lalu tanpa dasar daftar proyek.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Kesiapan Proposal Prioritas Biaya Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.E: Merangkum 5 pengecekan akhir sebelum usulan perbaikan diajukan ke rapat manajemen. Batas: Ringkasan operasional Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum 5 pengecekan akhir sebelum usulan perbaikan diajukan ke rapat manajemen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Biaya langsung dan tidak langsung terhitung lengkap tanpa <em>double counting</em>.</li>
    <li>2. Sumber data diberi label jelas (faktur, <em>CMMS</em>, atau estimasi konservatif).</li>
    <li>3. Risiko K3 dan lingkungan telah disaring sebagai prioritas wajib.</li>
    <li>4. Metrik <code>S_thn</code>, <code>B/C</code>, <code>ROI</code>, dan <code>Payback (bulan)</code> telah dihitung ulang.</li>
    <li>5. Jadwal <em>post-audit</em> <code>6-12 bulan</code> sudah dicantumkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima cek ini memastikan proposal kuat, jujur, dan siap disetujui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar ini bersama rekan lintas fungsi sebelum presentasi resmi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proposal yang melewati kelima cek hampir tidak pernah ditolak karena alasan kekurangan data. Latihan: Mengapa pemeriksaan <em>double counting</em> wajib sebelum mengajukan angka? Jawaban: Satu kesalahan hitung ganda langsung meruntuhkan kepercayaan tim keuangan terhadap seluruh proposal.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 16.D dan menjadi landasan menuju Subbab 17.A. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan proposal tanpa perhitungan <em>payback</em> maupun verifikasi bersama tim operasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Daftar Periksa Cepat Audit Ekonomi Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Bab 17 mencakup 5 subbab (A s.d. E) dengan fokus pada Daftar Periksa Cepat Audit Ekonomi Kegagalan: Memastikan fondasi angka rupiah yang dipakai seluruh tim masih relevan dengan kondisi pasar terkini hingga Menyatukan keempat audit cepat ke dalam satu rutinitas pemantauan kuartalan.</p>
<details>
<summary><h3>A. Audit Cepat 1: Validasi Tarif Downtime dan Asumsi Dasar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.A: Memastikan fondasi angka rupiah yang dipakai seluruh tim masih relevan dengan kondisi pasar terkini. Batas: Audit tahunan internal pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan fondasi angka rupiah yang dipakai seluruh tim masih relevan dengan kondisi pasar terkini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfirmasi margin kontribusi per jam mesin <em>bottleneck</em> ke tim keuangan.</li>
    <li>Pastikan jam kerja tahunan sesuai jadwal shift aktual.</li>
    <li>Pisahkan tarif untuk mesin tunggal <em>bottleneck</em> vs mesin paralel bercadangan.</li>
    <li>Catat tanggal pembaruan asumsi terakhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fondasi asumsi yang sahih melindungi seluruh peringkat prioritas dari bias hitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tinjauan singkat sekali setiap awal semester atau tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika harga jual produk naik <code>20%</code>, tarif kerugian <em>downtime</em> ikut bergeser naik dan membuat proyek pencegahan tertentu makin mendesak. Latihan: Siapa partner terbaik untuk memvalidasi angka <code>Rp/jam</code> produksi? Jawaban: Bagian Keuangan dan Manajer Produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit tahunan internal pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 16.E dan menjadi landasan menuju Subbab 17.B. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai angka tarif <em>downtime</em> dari <code>5</code> tahun lalu tanpa penyesuaian.</p>
</details>
<details>
<summary><h3>B. Audit Cepat 2: Kelengkapan Pencatatan Biaya Tidak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.B: Mengecek apakah kerugian <em>scrap</em>, energi <em>ramp-up</em>, dan kirim kilat masih sering tertinggal dari catatan. Batas: Bagian dari kontrol mutu data <em>CMMS</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengecek apakah kerugian <em>scrap</em>, energi <em>ramp-up</em>, dan kirim kilat masih sering tertinggal dari catatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil sampel acak <code>5</code> kejadian henti besar kuartal terakhir.</li>
    <li>Periksa apakah jam <em>ramp-up</em> dan <em>scrap</em> QC ikut tercatat.</li>
    <li>Periksa apakah faktur kirim cepat terhubung ke <em>Work Order</em> yang benar.</li>
    <li>Latih kembali tim jika ditemukan celah berulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit sampel cepat menjaga konsistensi pencatatan sepanjang tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung persentase kelengkapan pengisian dari 5 sampel tersebut (target <code>&gt;= 90%</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila <code>4</code> dari <code>5</code> sampel sudah lengkap mencatat biaya langsung namun hanya <code>1</code> yang mencatat <em>scrap</em>, tim langsung tahu di mana titik perbaikannya. Latihan: Berapa persen kelengkapan <em>scrap</em> pada contoh tersebut? Jawaban: <code>20%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Bagian dari kontrol mutu data <em>CMMS</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 17.A dan menjadi landasan menuju Subbab 17.C. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh biaya kegagalan sudah tercatat rapi hanya karena faktur bengkel sudah masuk.</p>
</details>
<details>
<summary><h3>C. Audit Cepat 3: Kesesuaian Tindakan dengan Skor Risiko 5×5</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.C: Memastikan seluruh item di zona merah benar-benar memiliki penanggung jawab dan tenggat waktu aktif. Batas: Integrasi dengan tinjauan berkala <code>FMEA</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh item di zona merah benar-benar memiliki penanggung jawab dan tenggat waktu aktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saring seluruh risiko berkode merah (<code>15-25</code> atau K3 <code>4-5</code>).</li>
    <li>Periksa apakah masing-masing punya rencana aksi, <code>PIC</code>, dan tanggal target.</li>
    <li>Pastikan tidak ada risiko K3 yang ditunda tanpa pengaman sementara.</li>
    <li>Tinjau ulang skor setelah tindakan perbaikan selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit penutupan risiko memastikan tidak ada temuan kritis yang hanya hidup di atas kertas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tinjauan <code>15 menit</code> setiap akhir bulan bersama supervisor area.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan <code>2</code> item zona merah yang sudah lewat tenggat <code>30 hari</code> memungkinkan eskalasi cepat sebelum berubah menjadi insiden nyata. Latihan: Apa yang harus dilakukan jika risiko tinggi belum bisa diselesaikan bulan ini? Jawaban: Pasang tindakan penahanan sementara dan laporkan secara terbuka ke pimpinan.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi dengan tinjauan berkala <code>FMEA</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 17.B dan menjadi landasan menuju Subbab 17.D. Merujuk Carlson (2012) dan AIAG & VDA (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan matriks risiko <code>5×5</code> tidak pernah disentuh lagi sesudah sesi lokakarya selesai.</p>
</details>
<details>
<summary><h3>D. Audit Cepat 4: Realisasi Penghematan Proyek Sebelumnya</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.D: Memeriksa apakah proyek yang sudah dibayar tahun lalu benar-benar menurunkan biaya kegagalan aktual. Batas: Bukan audit pajak atau laporan keuangan eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah proyek yang sudah dibayar tahun lalu benar-benar menurunkan biaya kegagalan aktual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih proyek besar yang selesai <code>6-12 bulan</code> lalu.</li>
    <li>Bandingkan biaya kegagalan aktual pasca-proyek vs proyeksi proposal.</li>
    <li>Catat faktor penyebab bila realisasi di bawah target.</li>
    <li>Bagikan kisah sukses terverifikasi dalam laporan tahunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi pasca-proyek menutup siklus akuntabilitas investasi keandalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan perbandingan sederhana <code>Rencana vs Aktual</code> pada satu slide laporan triwulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>4</code> proyek bernilai <code>Rp150 juta</code>, realisasi penghematan terbukti mencapai <code>Rp420 juta/tahun</code> (<code>280%</code> dari investasi). Latihan: Berapa waktu <em>payback</em> rata-rata keempat proyek tersebut? Jawaban: <code>(150/420) × 12 ≈ 4,3 bulan</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan audit pajak atau laporan keuangan eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 17.C dan menjadi landasan menuju Subbab 17.E. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau apakah proyek selesai dipasang tanpa pernah mengecek apakah kegagalannya benar berhenti.</p>
</details>
<details>
<summary><h3>E. Ringkasan Akhir Kesiapan Audit Ekonomi Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.E: Menyatukan keempat audit cepat ke dalam satu rutinitas pemantauan kuartalan. Batas: Ringkasan operasional Bab 17 sebelum pembahasan biaya tenaga kerja dan studi kasus komparatif (Bab 18-19).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan keempat audit cepat ke dalam satu rutinitas pemantauan kuartalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi asumsi tarif (<code>Audit 1</code>) + kelengkapan data (<code>Audit 2</code>).</li>
    <li>Pastikan risiko merah tertangani (<code>Audit 3</code>) + ukur hasil nyata (<code>Audit 4</code>).</li>
    <li>Gunakan hasil audit untuk menyempurnakan siklus penganggaran tahun berikutnya.</li>
    <li>Menjaga disiplin data tanpa menambah beban administrasi berlebih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit ringan berkesinambungan membangun reputasi keandalan pabrik yang tangguh secara teknis dan finansial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwalkan keempat audit singkat ini dalam <code>1</code> rapat evaluasi kuartalan berdurasi <code>1 jam</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Disiplin kuartalan menjaga metode Buku 17 tetap relevan menghadapi perubahan harga, beban produksi, dan umur mesin. Latihan: Berapa total jumlah titik audit cepat yang dirangkum dalam bab ini? Jawaban: <code>4</code> titik audit utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional Bab 17 sebelum pembahasan biaya tenaga kerja dan studi kasus komparatif (Bab 18-19).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 17.D dan menjadi landasan menuju Subbab 18.A. Merujuk Gulati (2013), Moubray (1997), dan Carlson (2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perhitungan biaya kegagalan sebagai tugas satu kali selesai.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Menghitung Biaya Tenaga Kerja & Strategi Kontrak Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mencakup 5 subbab (A s.d. E) dengan fokus pada Menghitung Biaya Tenaga Kerja & Strategi Kontrak Perbaikan: Menentukan kapan perbaikan lebih ekonomis dikerjakan sendiri dibanding memanggil vendor luar hingga Merangkum 3 langkah praktis agar biaya tenaga kerja pemeliharaan terkendali dan produktif.</p>
<details>
<summary><h3>A. Membandingkan Biaya Tim Internal vs Kontraktor Spesialis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.A: Menentukan kapan perbaikan lebih ekonomis dikerjakan sendiri dibanding memanggil vendor luar. Batas: Tidak membahas manajemen tender pengadaan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan perbaikan lebih ekonomis dikerjakan sendiri dibanding memanggil vendor luar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tim internal unggul untuk kecepatan respon dan tugas rutin berulang.</li>
    <li>Kontraktor spesialis unggul untuk tugas jarang yang butuh alat mahal (misal <em>dynamic balancing</em> atau bubut <em>in-situ</em>).</li>
    <li>Hitung total biaya termasuk risiko <em>rework</em> jika dikerjakan tanpa keahlian memadai.</li>
    <li>Selaraskan dengan beban jam kerja tim internal yang tersedia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan adil mencakup <code>upah + sewa alat + risiko rework + waktu tunggu mobilisasi</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar tugas inti yang wajib dikuasai internal dan daftar tugas khusus untuk kontrak vendor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membeli alat <em>dynamic balancing</em> seharga <code>Rp150 juta</code> untuk kebutuhan hanya <code>2×/tahun</code> (biaya vendor <code>Rp8 juta/kali</code> = <code>Rp16 juta/thn</code>) memberi <em>payback</em> <code>&gt; 9 tahun</code> sehingga memanggil kontraktor jauh lebih tepat. Latihan: Berapa tahun <em>payback</em> jika alat tersebut dipakai <code>20×/tahun</code>? Jawaban: <code>150 / (20 × 8) ≈ 0,94 tahun</code> (<code>~11 bulan</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen tender pengadaan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 17.E dan menjadi landasan menuju Subbab 18.B. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan tarif per jam vendor saja melawan gaji pokok mekanik tanpa menghitung sewa alat dan <em>rework</em>.</p>
</details>
<details>
<summary><h3>B. Dampak Lembur Berlebih terhadap Produktivitas dan Kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.B: Menjelaskan biaya tersembunyi akibat kelelahan teknisi saat perbaikan darurat berkepanjangan. Batas: Aturan ketenagakerjaan mengikuti regulasi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan biaya tersembunyi akibat kelelahan teknisi saat perbaikan darurat berkepanjangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja lembur beruntun menurunkan ketelitian dan meningkatkan risiko salah pasang serta cedera K3.</li>
    <li>Tarif upah lembur meningkat tajam (<code>1,5× - 2×</code>) sementara produktivitas per jam menurun.</li>
    <li>Penggantian shift segar sering lebih cepat menyelesaikan perbaikan panjang.</li>
    <li>Catat jam lembur berlebih sebagai salah satu bukti kuat untuk anggaran pencegahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya efektif per unit kerja lembur = <code>tarif lembur / efisiensi kelelahan</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan batas jam kerja aman dan rotasi kru untuk perbaikan darurat yang melewati <code>12 jam</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika jam lembur bulanan tim mekanik mencapai <code>Rp45 juta</code>, dana sebesar <code>Rp540 juta/tahun</code> tersebut jauh lebih bijak dialihkan sebagian untuk proyek keandalan. Latihan: Jika efisiensi kelelahan turun ke <code>75%</code> pada tarif lembur <code>Rp150.000/jam</code>, berapa biaya efektif per jam kerja penuhnya? Jawaban: <code>150.000 / 0,75 = Rp200.000/jam</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan ketenagakerjaan mengikuti regulasi lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 18.A dan menjadi landasan menuju Subbab 18.C. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa satu tim mekanik bekerja 20 jam tanpa istirahat demi menghemat biaya memanggil shift pengganti.</p>
</details>
<details>
<summary><h3>C. Menyusun Kontrak Servis Preventif vs Panggilan Darurat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.C: Membandingkan kepastian biaya kontrak tahunan melawan mahalnya panggilan <em>emergency call-out</em>. Batas: Penyusunan dokumen hukum kontrak berada di luar lingkup buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kepastian biaya kontrak tahunan melawan mahalnya panggilan <em>emergency call-out</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panggilan darurat akhir pekan sering dikenai tarif premium dan <em>lead time</em> tidak pasti.</li>
    <li>Kontrak servis terencana memberi prioritas respon, diskon suku cadang, dan anggaran terprediksi.</li>
    <li>Evaluasi kontrak tahunan berdasarkan frekuensi kebutuhan nyata <code>2</code> tahun terakhir.</li>
    <li>Cantumkan target waktu respon (<em>SLA</em>) yang jelas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih biaya kontrak: $\Delta C = C_{\text{emergency/thn}} - C_{\text{kontrak/thn}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan total tagihan darurat setahun terakhir terhadap penawaran kontrak servis preventif pemasok utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tahun lalu pabrik membayar <code>4</code> panggilan darurat <em>chiller</em> sebesar <code>Rp60 juta</code> sementara kontrak preventif tahunan bernilai <code>Rp38 juta</code>, pabrik menghemat <code>Rp22 juta/tahun</code> plus menurunkan risiko henti. Latihan: Berapa persen penghematannya? Jawaban: <code>22 / 60 × 100% ≈ 36,7%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan dokumen hukum kontrak berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 18.B dan menjadi landasan menuju Subbab 18.D. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tidak memperpanjang kontrak servis hanya demi menghemat anggaran tetap di awal tahun.</p>
</details>
<details>
<summary><h3>D. Menghitung Nilai Investasi Alat Uji & Perkakas Presisi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.D: Menyusun kelayakan ekonomi pembelian <em>laser alignment</em>, <em>induction heater</em>, atau termometer IR. Batas: Tidak membandingkan merek dagang alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kelayakan ekonomi pembelian <em>laser alignment</em>, <em>induction heater</em>, atau termometer IR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alat presisi tidak hanya menghemat waktu perbaikan, tetapi mencegah kegagalan dini berulang.</li>
    <li>Hitung penghematan dari dua sumber: pengurangan <em>MTTR</em> dan penurunan <em>repeat failure</em>.</li>
    <li>Alat portabel dasar hampir selalu balik modal dalam <code>&lt; 12 bulan</code> di pabrik menengah.</li>
    <li>Sertakan biaya pelatihan operator dan kalibrasi tahunan dalam hitungan investasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total investasi alat: $I_0 = C_{\text{beli alat}} + C_{\text{training}} + C_{\text{kalibrasi awal}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus <code>Payback</code> Bab 5 untuk mengajukan alat presisi bersama bukti jumlah kegagalan tahun lalu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alat <em>laser alignment</em> seharga <code>Rp65 juta</code> (+ pelatihan <code>Rp5 juta</code> = <code>Rp70 juta</code>) yang mencegah <code>3</code> kegagalan bantalan/coupling per tahun (<code>Rp35 juta/kejadian</code> = <code>Rp105 juta/thn</code>) balik modal dalam <code>(70/105) × 12 = 8 bulan</code>. Latihan: Berapa <code>ROI</code> tahun pertamanya? Jawaban: <code>(105-70)/70 × 100% = 50%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan merek dagang alat.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 18.C dan menjadi landasan menuju Subbab 18.E. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli alat presisi mahal tanpa menganggarkan biaya pelatihan teknisi penggunanya.</p>
</details>
<details>
<summary><h3>E. Ringkasan Pengendalian Biaya Tenaga Kerja dan Alat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.E: Merangkum 3 langkah praktis agar biaya tenaga kerja pemeliharaan terkendali dan produktif. Batas: Ringkasan operasional Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum 3 langkah praktis agar biaya tenaga kerja pemeliharaan terkendali dan produktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Petakan tugas inti (internal) vs spesialis (kontraktor).</li>
    <li>2. Pantau jam lembur darurat sebagai indikator kesehatan keandalan pabrik.</li>
    <li>3. Alokasikan penghematan lembur untuk investasi alat presisi dan kontrak terencana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi biaya: menggeser rupiah dari <em>lembur & darurat</em> ke <em>peralatan & pencegahan</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau ulang pembagian biaya internal/kontraktor tiap semester.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memindahkan bahkan <code>20%</code> pengeluaran darurat ke pencegahan terencana langsung memperbaiki keseimbangan anggaran dan keselamatan tim. Latihan: Mengapa jam lembur darurat tinggi merupakan tanda bahaya sistemik? Jawaban: Menandakan pabrik masih terjebak dalam mode reaktif (<em>firefighting</em>) yang menggerus keandalan dan keselamatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 18.D dan menjadi landasan menuju Subbab 19.A. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi kinerja tim mekanik hanya dari rendahnya biaya alat tanpa melihat tingginya jam lembur.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Ringkasan Studi Kasus Komparatif Lintas Aset</h2></summary>
<p><strong>Catatan:</strong> Bab 19 mencakup 5 subbab (A s.d. E) dengan fokus pada Ringkasan Studi Kasus Komparatif Lintas Aset: Melatih simulasi pemilihan objektif antara usulan dari lini pengemasan, utilitas, dan pengolahan air hingga Menyediakan langkah konkret mulai hari pertama agar pembaca langsung mempraktikkan isi buku.</p>
<details>
<summary><h3>A. Membandingkan Tiga Usulan Proyek dari Departemen Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 19.A: Melatih simulasi pemilihan objektif antara usulan dari lini pengemasan, utilitas, dan pengolahan air. Batas: Contoh simulasi rapat anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih simulasi pemilihan objektif antara usulan dari lini pengemasan, utilitas, dan pengolahan air.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyek Utilitas (pompa boiler): <code>K3/Bottleneck</code>, <code>I_0 = 50M</code>, <code>S_thn = 150M</code>.</li>
    <li>Proyek Kemas (konveyor): <code>Non-K3</code>, <code>I_0 = 25M</code>, <code>S_thn = 100M</code> (<code>B/C = 4,0</code>).</li>
    <li>Proyek Gudang (cat lantai): <code>Kosmetik</code>, <code>I_0 = 20M</code>, <code>S_thn = 5M</code> (<code>B/C = 0,25</code>).</li>
    <li>Seluruh departemen dinilai memakai satu rumus transparan yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penilaian lintas departemen menghilangkan keputusan subjektif berbasis kedekatan atau suara paling keras.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan seluruh usulan pabrik dalam satu tabel induk dengan kolom <code>K3</code>, <code>I_0</code>, <code>S_thn</code>, <code>B/C</code>, dan <code>Payback</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan pagu <code>Rp80 juta</code>, proyek Utilitas (<code>50M</code>) dan Kemas (<code>25M</code>) langsung disetujui (<code>total 75M</code>, hemat <code>250M/thn</code>), sementara cat lantai ditunda. Latihan: Berapa sisa anggaran dari pagu <code>Rp80 juta</code>? Jawaban: <code>Rp5 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh simulasi rapat anggaran.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 18.E dan menjadi landasan menuju Subbab 19.B. Merujuk Gulati (2013) dan Carlson (2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi anggaran sama rata ke tiap departemen meski rasio <code>B/C</code> antar proyek sangat timpang.</p>
</details>
<details>
<summary><h3>B. Menghitung Dampak Penundaan Proyek Sebesar 6 Bulan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 19.B: Menunjukkan kepada pimpinan berapa rupiah yang terus terbakar bila keputusan proyek ber-<code>ROI</code> tinggi ditunda. Batas: Tidak membahas biaya peluang investasi lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kepada pimpinan berapa rupiah yang terus terbakar bila keputusan proyek ber-<code>ROI</code> tinggi ditunda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap bulan penundaan sama dengan kehilangan seperduabelas penghematan tahunan (<em>cost of delay</em>).</li>
    <li>Sering kali biaya menunda lebih besar daripada bunga pinjaman modal.</li>
    <li>Membantu mempercepat persetujuan proyek darurat di luar siklus anggaran tahunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya penundaan: $C_{\text{tunda}} = (S_{\text{thn}} / 12) \times n_{\text{bulan tunda}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan satu baris kecil <code>Kerugian per bulan jika ditunda</code> di bawah angka <em>payback</em> proposal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menunda selama <code>6 bulan</code> sebuah proyek yang menghemat <code>Rp120 juta/tahun</code> berarti membiarkan <code>Rp60 juta</code> kerugian terus terjadi. Latihan: Berapa kerugian bila proyek <code>Rp180 juta/tahun</code> ditunda <code>4 bulan</code>? Jawaban: <code>(180/12) × 4 = Rp60 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya peluang investasi lain.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 19.A dan menjadi landasan menuju Subbab 19.C. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda proyek ber-<em>payback</em> <code>3 bulan</code> sampai rapat anggaran tahun depan.</p>
</details>
<details>
<summary><h3>C. Menggunakan Grafik Sebelum-Sesudah untuk Pelaporan Triwulan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 19.C: Menyusun visualisasi ringkas dampak nyata perbaikan agar dukungan manajemen berlanjut. Batas: Dapat dibuat memakai spreadsheet standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun visualisasi ringkas dampak nyata perbaikan agar dukungan manajemen berlanjut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan rata-rata <code>downtime</code> dan biaya perbaikan 6 bulan sebelum vs 6 bulan sesudah.</li>
    <li>Tampilkan pula rasio <em>payback</em> aktual yang berhasil dicapai.</li>
    <li>Beri apresiasi singkat kepada tim operator dan teknisi pelaksana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti visual tren turun membangun kepercayaan institusional jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan arsip grafik sebelum-sesudah untuk seluruh proyek yang selesai sebagai portofolio nilai tim keandalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Grafik batang biaya yang turun dari <code>Rp45 juta/bulan</code> ke <code>Rp8 juta/bulan</code> setelah perbaikan <em>shaft grounding ring</em> dan <em>alignment</em> berbicara lebih kuat daripada 20 halaman teks. Latihan: Berapa persen penurunan biaya bulanan pada contoh tersebut? Jawaban: <code>(45-8)/45 × 100% ≈ 82,2%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Dapat dibuat memakai spreadsheet standar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 19.B dan menjadi landasan menuju Subbab 19.D. Merujuk Gulati (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pelaporan hasil sukses setelah proyek selesai dipasang.</p>
</details>
<details>
<summary><h3>D. Integrasi Hasil Buku 17 ke dalam Lembar FMEA Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 19.D: Menunjukkan bagaimana angka biaya aktual dipakai memperbarui skor <strong>Severity</strong> dan prioritas aksi <code>FMEA</code>. Batas: Metodologi penuh <code>AIAG &amp; VDA FMEA</code> dibahas pada buku khusus FMEA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana angka biaya aktual dipakai memperbarui skor <strong>Severity</strong> dan prioritas aksi <code>FMEA</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan perkiraan <strong>Severity</strong> di <em>FMEA</em> lama dengan kerugian aktual yang tercatat di Buku 17.</li>
    <li>Bila kerugian aktual melampaui batas kelas lama, naikkan skor <strong>Severity</strong>.</li>
    <li>Fokuskan pembaruan kontrol pencegahan pada baris berisiko dan berbiaya tertinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data biaya aktual mengubah <em>FMEA</em> dari dokumen statis di laci menjadi alat keputusan hidup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lampirkan ringkasan Pareto tahunan pada rapat tinjauan <em>FMEA</em> tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mode kegagalan yang dulu diberi <em>Severity</em> <code>5</code> (estimasi <code>&lt; Rp25 juta</code>) ternyata memakan <code>Rp140 juta</code> aktual sehingga wajib dinaikkan ke <em>Severity</em> <code>8</code> agar prioritas pencegahannya meningkat. Latihan: Mengapa <em>Severity</em> tidak turun hanya karena mesin diberi alat deteksi baru? Jawaban: Alat deteksi menurunkan risiko terlewat (<em>Detection</em>), bukan parahnya dampak bila kegagalan tetap terjadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Metodologi penuh <code>AIAG &amp; VDA FMEA</code> dibahas pada buku khusus FMEA.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 19.C dan menjadi landasan menuju Subbab 19.E. Merujuk AIAG & VDA (2019) dan Carlson (2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak pernah menyelaraskan ulang skor <em>FMEA</em> dengan realitas biaya kegagalan di lantai pabrik.</p>
</details>
<details>
<summary><h3>E. Rencana Aksi 30 Hari Pertama Menerapkan Metode Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 19.E: Menyediakan langkah konkret mulai hari pertama agar pembaca langsung mempraktikkan isi buku. Batas: Panduan implementasi praktis sebelum bab Glosarium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan langkah konkret mulai hari pertama agar pembaca langsung mempraktikkan isi buku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Minggu 1: sepakati tarif <code>Rp/jam downtime</code> dan skala matriks <code>5×5</code> lintas tim.</li>
    <li>Minggu 2: aktifkan Kartu Biaya 1 Halaman untuk seluruh kerusakan aset kritis.</li>
    <li>Minggu 3: tarik data <code>6-12 bulan</code> terakhir dan susun Pareto <code>Top 5 Bad Actors</code>.</li>
    <li>Minggu 4: hitung <code>B/C</code>, <code>ROI</code>, dan <code>Payback</code> untuk <code>2</code> proyek perbaikan teratas lalu presentasikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana 30 hari menghasilkan hasil bisnis nyata pertama tanpa menunggu sistem perangkat lunak baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih 1 area lini produksi sebagai <em>pilot project</em> terlebih dahulu sebelum diperluas ke seluruh pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam <code>4</code> minggu kerja, tim sudah memiliki <code>1</code> diagram Pareto akurat dan <code>2</code> proposal perbaikan berdata lengkap siap dieksekusi. Latihan: Siapa dua pihak penting yang perlu dilibatkan sejak Minggu 1? Jawaban: Tim Produksi dan Tim Keuangan (untuk menyepakati definisi dan tarif <em>downtime</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan implementasi praktis sebelum bab Glosarium.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 19.D dan menjadi landasan menuju Subbab 20.A. Merujuk Gulati (2013) dan Moubray (1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merombak pencatatan ratusan mesin seluruh pabrik sekaligus di minggu pertama.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Glosarium, Panduan Cepat, dan Sintesis Seri</h2></summary>
<p><strong>Catatan:</strong> Bab 20 mencakup 5 subbab (A s.d. E) dengan fokus pada Glosarium, Panduan Cepat, dan Sintesis Seri: Merangkum definisi singkat istilah finansial dan keandalan utama dalam Buku 17 hingga Menutup buku dengan menekankan pentingnya bahasa finansial yang jujur untuk meningkatkan keandalan pabrik.</p>
<details>
<summary><h3>A. Glosarium Istilah Inti Biaya Kegagalan (A-L)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 20.A: Merangkum definisi singkat istilah finansial dan keandalan utama dalam Buku 17. Batas: Istilah akuntansi biaya penuh berada di luar lingkup buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum definisi singkat istilah finansial dan keandalan utama dalam Buku 17.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>Annualized Failure Cost</code>: perkiraan total kerugian kegagalan selama 12 bulan.</li>
    <li><code>B/C Ratio</code>: perbandingan total manfaat penghematan terhadap biaya investasi awal.</li>
    <li><code>Bad Actor</code>: aset yang terus menyumbang kerugian atau kegagalan berulang terbesar.</li>
    <li><code>Direct Cost</code>: biaya tunai perbaikan langsung (material, tenaga kerja, jasa, limbah).</li>
    <li><code>Hidden Failure</code>: kegagalan alat proteksi yang tidak terlihat saat operasi normal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh istilah disesuaikan untuk komunikasi praktis rekayasa dan manajemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan definisi konsisten ini di dalam kartu biaya dan presentasi rapat anggaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membedakan <code>direct cost</code> dan <code>indirect cost</code> menghindari kesan bahwa biaya perbaikan hanya seharga suku cadangnya. Latihan: Apa yang disebut <em>hidden failure</em>? Jawaban: Kegagalan fungsi alat pengaman yang tidak terasa sampai kondisi darurat terjadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Istilah akuntansi biaya penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 19.E dan menjadi landasan menuju Subbab 20.B. Merujuk Gulati (2013) dan Moubray (1997).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan istilah <code>LCC</code> (pembelian jangka panjang) dengan biaya kegagalan operasional tahunan.</p>
</details>
<details>
<summary><h3>B. Glosarium Istilah Inti Biaya Kegagalan (M-Z)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 20.B: Melengkapi definisi istilah inti bagian kedua Buku 17. Batas: Istilah statistik keandalan lanjut berada di rumpun Teknik Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melengkapi definisi istilah inti bagian kedua Buku 17.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>Multiplier (M)</code>: rasio biaya tidak langsung terhadap biaya langsung.</li>
    <li><code>Payback Period</code>: lama waktu (bulan) hingga penghematan bersih menutup investasi awal.</li>
    <li><code>Pareto (80/20)</code>: teknik mengurutkan masalah terbesar agar fokus pada <em>vital few</em>.</li>
    <li><code>RBP</code>: <em>Risk-Based Prioritization</em>, pengaturan urutan kerja berdasarkan skor risiko.</li>
    <li><code>ROI</code>: persentase imbal hasil bersih tahunan terhadap biaya investasi awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus inti selalu menyertakan horizon waktu (lazimnya <code>1 tahun</code>) agar perbandingan tidak ambigu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk kembali definisi ini bila ada perbedaan tafsir istilah di dalam rapat lintas departemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengetahui bahwa <code>Payback</code> diukur dalam bulan membantu pimpinan membandingkan kecepatan balik modal antar usulan proyek. Latihan: Apa kepanjangan <code>RBP</code>? Jawaban: <em>Risk-Based Prioritization</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Istilah statistik keandalan lanjut berada di rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 20.A dan menjadi landasan menuju Subbab 20.C. Merujuk Gulati (2013) dan Carlson (2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka <code>ROI</code> tanpa menyebutkan periode waktu hitungannya.</p>
</details>
<details>
<summary><h3>C. Tabel Rumus Cepat Satu Halaman Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 20.C: Menyediakan lembar contekan seluruh persamaan inti untuk evaluasi harian. Batas: Untuk proyek <code>&gt; 3 tahun</code> bernilai besar, lengkapi dengan metode <code>NPV/LCC</code> (<strong>Buku 43</strong>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan lembar contekan seluruh persamaan inti untuk evaluasi harian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>Total</code>: $C_{\text{tot}} = C_{\text{l}} + C_{\text{tl}}$ | <code>Tahunan</code>: $C_{\text{thn}} = f \times C_{\text{tot}}$.</li>
    <li><code>Pengali</code>: $M = C_{\text{tl}} / C_{\text{l}}$ | <code>Risiko</code>: $R = L \times C$.</li>
    <li><code>Penghematan Bersih</code>: $S_{\text{thn}} = (C_{\text{awal}} - C_{\text{akhir}}) - C_{\text{ops baru}}$.</li>
    <li><code>Kelayakan</code>: $B/C = S_{\text{thn}}/I_0$; $\text{ROI} = ((S_{\text{thn}}-I_0)/I_0)\times 100\%$; $\text{Payback} = (I_0/S_{\text{thn}})\times 12$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh persamaan bersifat aljabar sederhana dan langsung dapat dimasukkan ke spreadsheet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cetak atau salin rumus-rumus ini sebagai templat kalkulator evaluasi proposal cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim pemeliharaan dapat menghitung lengkap <code>B/C</code>, <code>ROI</code>, dan <code>Payback</code> satu usulan proyek dalam <code>&lt; 5 menit</code>. Latihan: Jika $S_{\text{thn}} = 100$ dan $I_0 = 50$, berapa <code>B/C</code> (1 thn), <code>ROI</code> (1 thn), dan <code>Payback</code>? Jawaban: <code>B/C = 2,0</code>, <code>ROI = 100%</code>, <code>Payback = 6 bulan</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk proyek <code>&gt; 3 tahun</code> bernilai besar, lengkapi dengan metode <code>NPV/LCC</code> (<strong>Buku 43</strong>).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 20.B dan menjadi landasan menuju Subbab 20.D. Merujuk Gulati (2013) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyamakan satuan waktu (misal biaya bulanan dibagi investasi tahunan).</p>
</details>
<details>
<summary><h3>D. Peta Integrasi Trilogi Buku 15, 16, dan 17</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 20.D: Merangkum bagaimana ketiga buku ini saling menyambung menjadi satu sistem analisis kegagalan utuh. Batas: Navigasi internal seri Teknik Mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum bagaimana ketiga buku ini saling menyambung menjadi satu sistem analisis kegagalan utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Buku 15</strong> (<em>Fractography Pengantar</em>): menjaga bukti fisik patahan dan eskalasi akurat ke <strong>Buku 52</strong>.</li>
    <li><strong>Buku 16</strong> (<em>Roda Gigi & Bantalan</em>): mendiagnosis mode kerusakan mekanis sesuai <code>ISO 10825-1</code> & <code>ISO 15243</code>.</li>
    <li><strong>Buku 17</strong> (<em>Biaya Kegagalan</em>): menerjemahkan temuan teknis menjadi kerugian rupiah, peringkat risiko, dan prioritas anggaran.</li>
    <li>Langkah lanjutan: <strong>Buku 43</strong> (<em>LCC</em> aset baru) dan buku-buku <strong>FMEA</strong> serta <strong>Teknik Keandalan</strong>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur lengkap nilai tambah: <code>Bukti Utuh (15)</code> $\rightarrow$ <code>Diagnosis Tepat (16)</code> $\rightarrow$ <code>Prioritas Bisnis (17)</code> $\rightarrow$ <code>Aksi Permanen (FMEA/PM)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ketiga buku ini sebagai paket panduan standar bagi setiap insinyur keandalan pemula maupun supervisor pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu siklus lengkap dari potongan patah di lantai hingga persetujuan anggaran perbaikan dapat dijalankan rapi dan berbasis data nyata. Latihan: Buku mana yang menjadi rujukan utama <em>Life Cycle Cost</em> pembelian aset baru? Jawaban: <strong>Buku 43</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Navigasi internal seri Teknik Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 20.C dan menjadi landasan menuju Subbab 20.E. Merujuk Moubray (1997), Gulati (2013), Carlson (2012), dan AIAG & VDA (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari ketiga buku secara terpisah tanpa menghubungkan bukti fisik dengan keputusan anggaran.</p>
</details>
<details>
<summary><h3>E. Sintesis Akhir Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 20.E: Menutup buku dengan menekankan pentingnya bahasa finansial yang jujur untuk meningkatkan keandalan pabrik. Batas: Penutup Buku 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup buku dengan menekankan pentingnya bahasa finansial yang jujur untuk meningkatkan keandalan pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya kegagalan sejati jauh melampaui tagihan suku cadang bengkel karena didominasi <em>downtime</em> dan <em>scrap</em>.</li>
    <li>Peringkat risiko (<code>L × C</code>) dan diagram Pareto memusatkan energi terbatas pada <code>Vital Few</code>.</li>
    <li>Angka <code>B/C</code>, <code>ROI</code>, dan <code>Payback</code> yang konservatif dan transparan mempercepat persetujuan proyek perbaikan.</li>
    <li>Keselamatan jiwa dan lingkungan selalu berdiri di atas kalkulasi biaya murni.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip emas penutup: <code>Ukur Jujur</code> $\rightarrow$ <code>Prioritaskan Risiko</code> $\rightarrow$ <code>Buktikan Manfaat</code> $\rightarrow$ <code>Verifikasi Hasil</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai terapkan Kartu Biaya 1 Halaman pada <code>3</code> kegagalan terbesar pabrik Anda bulan ini dan evaluasi hasilnya di rapat triwulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah budaya bengkel dari <em>reaktif memadamkan api</em> menjadi <em>proaktif berbasis risiko dan biaya</em> adalah dampak terbesar yang dapat dibawa dari Buku 17. Latihan: Dua prinsip apa yang tidak boleh dikorbankan demi mengejar <em>payback</em> cepat? Jawaban: Keselamatan kerja (K3) dan perlindungan lingkungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 20.D dan menjadi landasan menuju penerapan di buku lanjutan seri ini. Merujuk Moubray (1997), Gulati (2013), Carlson (2012), dan AIAG & VDA (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti mencatat biaya kegagalan begitu proyek pertama selesai disetujui.</p>
</details>
</details>

