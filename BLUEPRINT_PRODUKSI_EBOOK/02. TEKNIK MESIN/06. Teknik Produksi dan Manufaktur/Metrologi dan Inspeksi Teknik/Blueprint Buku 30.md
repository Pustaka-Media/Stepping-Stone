<h1>Blueprint Buku 30: Studi Kasus Inspeksi: Dari Bengkel ke Laboratorium</h1>

<p><strong>Identitas Buku</strong></p>
<ul>
<li><strong>Kode &amp; Nama Bidang:</strong> 02. Teknik Mesin</li>
<li><strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur</li>
<li><strong>Rumpun:</strong> Metrologi dan Inspeksi Teknik</li>
<li><strong>Nomor / Berkas:</strong> Blueprint Buku 30.md</li>
<li><strong>Judul Kerja:</strong> Studi Kasus Inspeksi: Dari Bengkel ke Laboratorium</li>
<li><strong>Pembaca Sasaran:</strong> Teknisi inspeksi, insinyur kualitas manufaktur, penyelia laboratorium kalibrasi internal, dan mahasiswa teknik mesin tingkat lanjut.</li>
<li><strong>Tingkat Kedalaman:</strong> Terapan-analitis berbasis standar internasional terkini dan skenario kasus nyata lintas skala operasi.</li>
<li><strong>Cakupan Utama:</strong> Arsitektur alur inspeksi bengkel hingga laboratorium metrologi berstandar ISO/IEC 17025:2017, rencana sampling penerimaan ISO 2859-1:2026 (termasuk skema skip-lot opsional), integrasi hasil MSA AIAG edisi ke-4, anggaran ketidakpastian GUM JCGM 100:2008, penanganan produk tak sesuai, serta studi kasus menyeluruh pada komponen pemesinan, pengecoran, pengelasan, rakitan otomotif, dan alat medis.</li>
<li><strong>Batas Cakupan Lintas Buku:</strong> Tidak mengulang derivasi teori dasar CMM dan pemrograman probe (dibahas di Buku 28) maupun teori lengkap ANOVA Gage R&amp;R dan studi EMP Wheeler (dibahas di Buku 29). Buku 30 berfokus pada penerapan terpadu, tata kelola keputusan inspeksi, dan studi kasus operasional ujung ke ujung.</li>
</ul>

<p><strong>Peta Sumber Kunci</strong></p>
<ul>
<li><strong>[S1]</strong> ISO/IEC (2017). <em>ISO/IEC 17025:2017 — General requirements for the competence of testing and calibration laboratories</em> (ed. ke-3, dikonfirmasi ulang 2023, status berlaku). Jenewa: International Organization for Standardization.</li>
<li><strong>[S2]</strong> ISO (2026). <em>ISO 2859-1:2026 — Sampling procedures for inspection by attributes — Part 1: Sampling plans indexed by acceptance quality limit (AQL) for lot-by-lot inspection</em> (ed. ke-3, terbit Januari 2026, menggantikan edisi 1999 dengan tambahan skip-lot opsional). Jenewa: ISO.</li>
<li><strong>[S3]</strong> AIAG (2010). <em>Measurement Systems Analysis (MSA) Reference Manual</em> (ed. ke-4). Southfield, MI: Automotive Industry Action Group. ISBN 978-1-60-534211-5.</li>
<li><strong>[S4]</strong> JCGM (2008). <em>JCGM 100:2008 — Evaluation of Measurement Data — Guide to the Expression of Uncertainty in Measurement (GUM)</em>. BIPM. DOI: 10.59161/JCGM100-2008E.</li>
</ul>

<p><strong>Catatan Keamanan &amp; Kepatuhan Bidang Teknik Mesin:</strong> Seluruh studi kasus mematuhi pemisahan zona bengkel dan ruang kendali lingkungan, prosedur keselamatan penanganan benda kerja berat/panas dan bahan kimia pembersih (IPA/pelarut uji tak merusak), verifikasi ketertelusuran standar kerja ke SI, serta batas kewenangan rilis produk di bawah pengawasan penanggung jawab mutu.</p>

<h2>Daftar Bab Buku 30</h2>

<details>
<summary><h2>Bab 1: Arsitektur Alur Inspeksi: Dari Lantai Bengkel ke Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Memetakan perbedaan lingkungan, kewenangan, ketidakpastian target, dan titik serah terima antara inspeksi proses di bengkel dan verifikasi rujukan di laboratorium metrologi.</p>
  <details>
  <summary><h3>A. Hierarki Titik Inspeksi dalam Sistem Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada hierarki titik inspeksi dalam sistem manufaktur untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi inspeksi barang masuk, inspeksi proses pertama (first-article), inspeksi patroli lantai bengkel, dan inspeksi akhir laboratorium [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti hierarki titik inspeksi dalam sistem manufaktur meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 1 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik kendali mutu (CTQ), first-article inspection (FAI), inspeksi patroli, gatekeeper pelepasan lot, ketertelusuran lot [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan aliran fisik dan informasi dari material masuk hingga rilis akhir dalam empat lapis verifikasi beserta batas waktu tanggap (response time) setiap lapis [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pemetaan poros transmisi baja 4140: inspeksi bahan masuk (sertifikat uji tarik + diameter batang), FAI 3 unit di CMM, patroli tiap 20 unit dengan mikrometer bengkel, dan uji kekerasan akhir di lab. Latihan: rancang peta 4 titik inspeksi untuk housing pompa cor aluminium.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain perlengkapan jepit (fixture) atau pemrograman mesin CNC.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka payung untuk pemilihan metode sampling di Bab 3 dan studi kasus sektoral Bab 12–18.</p>
  </details>
  <details>
  <summary><h3>B. Kesenjangan Kondisi Lingkungan Bengkel dan Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada kesenjangan kondisi lingkungan bengkel dan laboratorium untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur dampak fluktuasi suhu, getaran lantai, kelembapan, dan kontaminasi oli terhadap hasil inspeksi dimensi dan permukaan [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti kesenjangan kondisi lingkungan bengkel dan laboratorium meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 1 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu rujukan standar 20 °C, koefisien ekspansi termal α (m/m·°C), gradien suhu ΔT, simpangan pemuaian ΔL = L·α·ΔT [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung koreksi pemuaian termal dan evaluasi apakah perubahan suhu bengkel mengonsumsi lebih dari 10% lebar toleransi benda kerja sebelum memutuskan pemindahan ke laboratorium [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Blok baja L = 250 mm (α = 11,5 × 10^-6 /°C) diukur pada 26 °C (ΔT = 6 °C) memuai ΔL = 250 × 11,5 × 10^-6 × 6 = 0,01725 mm. Bila toleransi ±0,050 mm, pemuaian memakan 17,25% rentang toleransi total. Latihan: hitung ΔL untuk blok aluminium L = 400 mm (α = 23 × 10^-6 /°C) pada ΔT = 4 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain HVAC atau sistem isolasi lantai pegas laboratorium.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan anggaran ketidakpastian Bab 5 dan tata ruang laboratorium Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Eskalasi Pengukuran ke Laboratorium Metrologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada kriteria eskalasi pengukuran ke laboratorium metrologi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan keputusan objektif kapan benda kerja cukup diukur di bengkel dan kapan wajib dieskalasi ke laboratorium [S1][S3][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti kriteria eskalasi pengukuran ke laboratorium metrologi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 1 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ketidakpastian terhadap toleransi, zona abu-abu (guard band), eskalasi sengketa vendor, kondisi di luar batas kendali [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai ukur terhadap batas spesifikasi terkurangi guard band; jika berada di zona abu-abu atau menyangkut klaim pelanggan, terbitkan tiket eskalasi laboratorium lengkap dengan nomor seri benda [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Toleransi lubang 50,000 +0,025/-0,000 mm; mikrometer bengkel memiliki U_95 = 0,006 mm. Zona abu-abu adalah [50,000; 50,006] dan [50,019; 50,025]. Hasil 50,021 mm wajib dieskalasi ke lab CMM. Latihan: tentukan zona abu-abu untuk poros 25,000 ±0,020 mm dengan U_95 = 0,005 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan wewenang disposisi produk cacat (MRB) di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan keputusan Bab 5 dengan alur eskalasi sengketa pemasok Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Ketertelusuran Dokumen dan Identitas Benda Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada ketertelusuran dokumen dan identitas benda kerja untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin setiap hasil pengukuran tertaut ke benda kerja, alat ukur, operator, kondisi lingkungan, dan sertifikat kalibrasi aktif [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti ketertelusuran dokumen dan identitas benda kerja meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 1 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman teknis ISO/IEC 17025 klausul 7.5, ID unik alat, tanggal jatuh tempo kalibrasi, stempel waktu (timestamp), rantai lacak lot [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan skema penomoran lot-benda-alat pada formulir digital atau traveler sheet sehingga audit mundur dapat selesai dalam waktu kurang dari 15 menit [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lot L26-1208 menghasilkan poros #014 yang diukur dengan mikrometer MIC-07 (kalibrasi berlaku hingga 2027-06-30) pada 20,8 °C oleh teknisi ID-03. Latihan: rancang lima kolom wajib pada traveler sheet inspeksi roda gigi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur basis data ERP atau implementasi blockchain.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar integritas data audit internal di Bab 19 dan kepatuhan ISO/IEC 17025 Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Peran Teknisi Bengkel, Inspektur, dan Manajer Mutu</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada pemisahan peran teknisi bengkel, inspektur, dan manajer mutu untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah konflik kepentingan dan memastikan ketidakberpihakan sesuai klausul 4.1 ISO/IEC 17025:2017 [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pemisahan peran teknisi bengkel, inspektur, dan manajer mutu meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 1 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakberpihakan (impartiality), matriks RACI mutu, otoritas penahan lot (hold authority), independensi evaluasi laboratorium [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks pemisahan tugas yang memastikan operator produksi tidak menyetujui hasil FAI buatannya sendiri dan laboratorium tidak diberi target volume rilis [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini bubut CNC, operator boleh memeriksa dimensi rutin untuk penyesuaian offset alat, tetapi pelepasan lot pertama wajib ditandatangani inspektur independen. Latihan: identifikasi dua potensi konflik kepentingan pada bengkel kecil 10 orang dan solusi mitigasinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur penggajian, KPI bonus produksi, atau regulasi ketenagakerjaan.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan kompetensi personel Bab 7 dan audit sistem mutu Bab 19.</p>
  </details>
  <details>
  <summary><h3>F. Indikator Kinerja Utama (KPI) Inspeksi Lintas Bengkel–Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab F pada indikator kinerja utama (KPI) inspeksi lintas bengkel–laboratorium untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun seperangkat indikator kinerja utama (KPI) yang terukur untuk mengevaluasi efektivitas alur inspeksi terpadu antara lantai bengkel dan laboratorium pengujian [S1].</p>
  <h4>Poin bahasan</h4><p>Pemilihan metrik waktu tunggu sampel (turnaround time/TAT), rasio penolakan palsu (false reject rate) dan lolos cacat (escape rate), utilisasi CMM/alat lab, kepatuhan jadwal kalibrasi, serta biaya mutu buruk (COPQ) yang terkait kegagalan inspeksi [S1][S3]. Pembahasan juga menekankan pemisahan KPI kecepatan bengkel dari KPI ketidakpastian dan keandalan hasil di laboratorium [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>TAT = waktu selesai laporan dikurangi waktu penerimaan sampel (jam); FRR = jumlah unit baik yang ditolak dibagi total unit inspeksi (%): ESC = jumlah unit cacat yang lolos ke pelanggan dibagi total pengiriman (PPM); OTD kalibrasi = persentase alat terkalibrasi tepat waktu (%) [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio kapasitas laboratorium R_lab = (beban jam inspeksi mingguan) / (jam tersedia CMM dan teknisi efektif); targetkan R_lab ≤ 0,80 agar tersedia cadangan untuk sampel darurat/MRB [S1]. Tetapkan alur pengumpulan data harian dari MES/CMMS dan tinjauan bulanan bersama manajer mutu: (1) rekap TAT per prioritas sampel, (2) bandingkan hasil ulang lab terhadap keputusan bengkel untuk mengestimasi FRR, (3) evaluasi tren escape rate PPM terhadap target kontrak [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik menerima 40 sampel CMM per minggu dengan rata-rata waktu inspeksi 0,75 jam/sampel (beban 30 jam) dan kapasitas efektif 40 jam/minggu; maka R_lab = 30 / 40 = 0,75 (masih aman di bawah ambang 0,80). Jika dari 2.000 unit lolos inspeksi bengkel ditemukan 14 unit baik yang tertahan di lab, maka estimasi FRR = 14 / 2.000 = 0,70%. Latihan: hitung ulang R_lab apabila terjadi lonjakan permintaan FAI sebesar 10 sampel/minggu dengan durasi 0,6 jam/sampel dan usulkan mitigasi antrean.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan dasbor BI tingkat korporat, integrasi ERP penuh, atau sistem bonus keuangan operator.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan evaluasi kinerja operasional bagi studi kasus eskalasi penyimpangan pada Bab 5, pengelolaan MRB pada Bab 19, dan audit kesiapan laboratorium pada Bab 20.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persiapan Benda Kerja, Alat Ukur, dan Keselamatan Inspeksi</h2></summary>
<p><strong>Catatan:</strong> Prosedur teknis pembersihan, pengkondisian termal, verifikasi pra-pakai alat, serta perlindungan keselamatan kerja sebelum pengambilan data.</p>
  <details>
  <summary><h3>A. Pembersihan Permukaan dan Eliminasi Burr Tanpa Merusak Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada pembersihan permukaan dan eliminasi burr tanpa merusak dimensi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik pembersihan dan deburring yang tidak mengubah kekasaran permukaan maupun dimensi kritis [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pembersihan permukaan dan eliminasi burr tanpa merusak dimensi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 2 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kontaminan film oli, serpihan geram, burr mikro, pelarut isopropil alkohol (IPA), residu kering [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kain bebas serat dengan pelarut ringan yang kompatibel dengan material; larang pengamplasan manual pada permukaan terkalibrasi ataudatum primer [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bushing perunggu berlapis oli pemotong dibersihkan dengan IPA 99% lalu dikeringkan dengan udara bersih bertekanan ≤ 0,2 MPa agar tidak meninggalkan bercak korosi. Latihan: sebutkan risiko penggunaan sikat kawat pada permukaan segel baja tahan karat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses degreasing skala industri atau pengolahan limbah B3 pabrik.</p>
  <h4>Keterkaitan</h4><p>Menentukan validitas data pra-ukur untuk kasus pemesinan Bab 12 dan kekasaran permukaan Bab 13.</p>
  </details>
  <details>
  <summary><h3>B. Waktu Stabilisasi Termal (Thermal Soaking) di Ruang Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada waktu stabilisasi termal (thermal soaking) di ruang inspeksi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lama penyesuaian suhu benda kerja dari lantai bengkel ke suhu rujukan laboratorium 20 °C [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti waktu stabilisasi termal (thermal soaking) di ruang inspeksi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 2 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu termal τ, massa benda m, panas jenis c, luas permukaan A, koefisien perpindahan kalor h [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi waktu stabilisasi praktis memakai τ = m·c / (h·A); tunggu sekurang-kurangnya 3τ hingga selisih suhu permukaan terhadap ruang ≤ 0,5 °C sebelum memulai pengukuran presisi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Blok pengukur baja 2 kg (c = 460 J/kg·°C) dengan luas 0,04 m² dan konveksi alami h = 10 W/m²·°C memiliki τ ≈ 2.300 s (38 menit), sehingga perlu diamkan sekitar 2 jam di ruang 20 °C. Latihan: bandingkan waktu stabilisasi benda tipis aluminium 0,5 kg.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan simulasi CFD konduksi termal tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Mengurangi komponen ketidakpastian suhu pada anggaran GUM Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Nol, Kebersihan Anvil, dan Pemeriksaan Visual Alat Ukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada verifikasi nol, kebersihan anvil, dan pemeriksaan visual alat ukur untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan inspeksi cepat pra-pakai pada mikrometer, kaliper, dial indicator, dan blok ukur sebelum menyentuh produk [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti verifikasi nol, kebersihan anvil, dan pemeriksaan visual alat ukur meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 2 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Zero check, kehausan anvil, hysteresis jarum dial, status stiker kalibrasi, ratchet stop [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa 4 langkah: periksa segel/tanggal kalibrasi, bersihkan muka ukur dengan kertas bebas serat, uji nol pada blok standar acuan, catat penyimpangan awal di log harian [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Mikrometer luar 0–25 mm diuji pada blok ukur 10,000 mm menghasilkan 10,002 mm (+0,002 mm); nilai dicatat sebagai cek antara tanpa penyetelan kasar paksa. Latihan: buat daftar periksa pra-pakai untuk bore gauge tiga titik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur kalibrasi berkala laboratorium eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan data dasar sebelum masuk ke rencana sampling Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan Penanganan Benda Berat, Tepi Tajam, dan Bahan Kimia</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada keselamatan penanganan benda berat, tepi tajam, dan bahan kimia untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kontrol keselamatan kerja mekanis dan kimia selama aktivitas inspeksi bengkel dan laboratorium [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti keselamatan penanganan benda berat, tepi tajam, dan bahan kimia meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 2 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Alat bantu angkat (hoist/sling), sarung tangan nitril tahan pelarut, batas angkat manual ergonomis, lembar data keselamatan (SDS) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penilaian bahaya singkat sebelum inspeksi komponen di atas 20 kg atau benda panas pasca-las; sediakan alas pelindung meja granit dan ventilasi saat memakai pelarut mudah terbakar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan casing turbin cor 65 kg wajib memakai crane jembatan dan sling berlabel kapasitas aktif, sedangkan pembersihan permukaan dengan IPA dilakukan di area berventilasi tanpa sumber percikan listrik. Latihan: identifikasi tiga bahaya utama pada inspeksi las tangki bertekanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur keselamatan kerja ruang terbatas (confined space) atau pengelasan aktif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan fasilitas dan kondisi lingkungan ISO/IEC 17025 pada Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Datum Primer, Sekunder, dan Penandaan Area Ukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada dokumentasi datum primer, sekunder, dan penandaan area ukur untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan keselarasan antara titik kontak fisik alat ukur dan referensi datum pada gambar teknik (GD&amp;T) [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti dokumentasi datum primer, sekunder, dan penandaan area ukur meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 2 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Datum A-B-C, target datum, bidang acuan meja granit, V-block, penandaan cat tak permanen [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai orientasi datum benda kerja pada lembar kerja inspeksi dan gunakan jig/V-block identik untuk setiap pengulangan agar hasil bengkel dan laboratorium dapat dibandingkan secara adil [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Poros bertingkat ditumpu pada dua V-block di permukaan jurnal A dan B saat mengukur runout total di bahu tengah; memindahkan tumpuan ke ujung berulir akan memicu bias runout palsu. Latihan: jelaskan efek kesalahan pemilihan datum saat mengukur ketegaklurusan flensa.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang sintaksis simbol GD&amp;T ISO 1101 atau ASME Y14.5 secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak keterbandingan data lintas alat di Bab 12 dan Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sampling Penerimaan dan ISO 2859-1:2026</h2></summary>
<p><strong>Catatan:</strong> Merancang, menjalankan, dan mengevaluasi rencana sampling atribut lot-demi-lot menggunakan edisi terbaru ISO 2859-1:2026 termasuk skema skip-lot opsional.</p>
  <details>
  <summary><h3>A. Struktur ISO 2859-1:2026 dan Perubahan dari Edisi 1999</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada struktur iso 2859-1:2026 dan perubahan dari edisi 1999 untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pembaruan utama edisi ke-3 ISO 2859-1:2026, terutama penambahan opsi prosedur skip-lot dan penyelarasan istilah AQL [S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti struktur iso 2859-1:2026 dan perubahan dari edisi 1999 meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 3 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Acceptance Quality Limit (AQL), lot-by-lot inspection, skip-lot opsional, edisi ke-3 (Januari 2026), tingkat inspeksi umum I/II/III [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi versi standar dalam kontrak pelanggan sebelum memakai tabel; tandai apakah klausul skip-lot opsional disepakati sebagai bagian dari pengendalian lot stabil [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasok mur baja M10 dengan riwayat 15 lot berturut-turut tanpa penolakan dapat dievaluasi transisi ke skema skip-lot sesuai ketentuan edisi 2026 setelah disetujui pelanggan. Latihan: bandingkan dua risiko jika beralih terlalu dini ke inspeksi skip-lot.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tabel lengkap sampling variabel ISO 3951-1.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan strategi inspeksi barang masuk Bab 11 dan kebijakan rilis Bab 10.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Ukuran Lot, Kode Huruf Sampel, dan AQL</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada menentukan ukuran lot, kode huruf sampel, dan aql untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kode huruf ukuran sampel dan pasangan angka penerimaan/penolakan (Ac/Re) sesuai tingkat kekritisan cacat [S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti menentukan ukuran lot, kode huruf sampel, dan aql meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 3 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran lot N, kode huruf ukuran sampel (A–R), cacat kritis/mayor/minor, ukuran sampel n, batas Ac dan Re [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan karakteristik ke kategori kritis (AQL 0 atau sangat ketat), mayor (mis. 0,65–1,5), dan minor (mis. 2,5–4,0), lalu baca pasangan n, Ac, dan Re pada inspeksi normal [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Lot N = 1.200 baut pada Tingkat Inspeksi Umum II memakai kode huruf J (n = 80). Untuk AQL 1,5 (normal), diperoleh Ac = 3 dan Re = 4: lot diterima jika ditemukan ≤ 3 unit cacat. Latihan: tentukan keputusan bila ditemukan 4 unit cacat dari 80 sampel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penetapan batas ekonomis biaya cacat internal.</p>
  <h4>Keterkaitan</h4><p>Digunakan secara operasional pada inspeksi batch komponen cor Bab 14 dan rakitan otomotif Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Perpindahan: Normal, Tightened, dan Reduced</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada aturan perpindahan: normal, tightened, dan reduced untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan mekanisme switching rules ISO 2859-1:2026 untuk merespons perubahan mutu historis pemasok atau lini produksi [S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti aturan perpindahan: normal, tightened, dan reduced meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 3 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Inspeksi normal, inspeksi diperketat (tightened), inspeksi longgar (reduced), syarat 2 dari 5 lot ditolak, 5 lot beruntun diterima [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat riwayat 5–10 lot terakhir secara berurutan pada kartu mutu; pindah ke tightened bila 2 dari 5 lot berturut-turut ditolak, dan kembali ke normal setelah 5 lot berturut-turut diterima [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lot ke-2 dan ke-4 dari seri 5 lot ditolak, lot ke-5 wajib langsung masuk inspeksi diperketat (Ac/Re lebih ketat). Mengabaikan switching rule membuat perlindungan konsumen turun drastis. Latihan: susun diagram alur perpindahan dari normal ke reduced.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur penghentian pasokan hukum atau penalti kontrak.</p>
  <h4>Keterkaitan</h4><p>Menjaga keseimbangan risiko produsen dan konsumen sebelum evaluasi skip-lot pada subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>D. Skema Skip-Lot Opsional untuk Pemasok Berkinerja Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada skema skip-lot opsional untuk pemasok berkinerja tinggi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan inspeksi berkala (lompat lot) secara terkendali sesuai opsi baru ISO 2859-1:2026 tanpa kehilangan visibilitas mutu [S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti skema skip-lot opsional untuk pemasok berkinerja tinggi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 3 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sampling lot (mis. 1 dari 2 atau 1 dari 4 lot), syarat kualifikasi kestabilan, pemicu kembali ke lot-by-lot [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan pemasok berdasarkan kestabilan SPC, sertifikat sistem mutu, dan riwayat nol cacat kritis; hentikan skip-lot seketika bila satu lot ditolak [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pasokan ring penyegel stabil selama 12 bulan, inspeksi penerima dapat diperiksa 1 lot dari setiap 4 lot terkirim selama tidak ada perubahan proses atau keluhan lapangan. Latihan: sebutkan tiga kondisi perubahan pemasok yang membatalkan status skip-lot.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit berkala fasilitas pemasok.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan strategi kemitraan pemasok Bab 11 dan optimasi biaya inspeksi Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Kurva Operating Characteristic (OC) dan Risiko α/β</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada membaca kurva operating characteristic (oc) dan risiko α/β untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai probabilitas penerimaan lot pada berbagai tingkat proporsi cacat aktual menggunakan kurva OC [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti membaca kurva operating characteristic (oc) dan risiko α/β meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 3 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Risiko produsen α, risiko konsumen β, Limiting Quality (LQ), Average Outgoing Quality (AOQ), AOQL [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot atau estimasi peluang terima Pa(p) untuk p = AQL dan p = 3×AQL agar manajemen memahami bahwa AQL bukan jaminan nol cacat pada setiap lot yang lulus [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Rencana n = 80, Ac = 3 memiliki risiko nyata menerima lot dengan proporsi cacat 2%–3% pada peluang cukup besar, sehingga inspeksi sampel tidak cocok sebagai satu-satunya benteng cacat keselamatan. Latihan: jelaskan mengapa c = 0 tidak berarti risiko cacat nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derivasi fungsi distribusi hipergeometrik eksak secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan statistik ke sampling penerimaan variabel dan inspeksi 100% di Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Strategi Inspeksi 100%, Sampling Variabel, dan Verifikasi Otomatis</h2></summary>
<p><strong>Catatan:</strong> Membandingkan kapan harus beralih dari sampling atribut ke sampling variabel, inspeksi 100%, atau sensor inline beserta analisis efektivitas deteksinya.</p>
  <details>
  <summary><h3>A. Pemilihan antara Inspeksi Atribut dan Pengukuran Variabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada pemilihan antara inspeksi atribut dan pengukuran variabel untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah karakteristik produk sebaiknya dicatat sebagai lolos/gagal (go/no-go) atau angka kontinu [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pemilihan antara inspeksi atribut dan pengukuran variabel meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 4 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Data atribut, data variabel, efisiensi ukuran sampel, kandungan informasi tren proses [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan data variabel untuk karakteristik kritis yang mendekati batas toleransi atau membutuhkan pemantauan pergeseran rata-rata, dan gunakan atribut untuk cacat visual atau fitur bervolume besar [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Diameter dudukan bantalan (toleransi 0,020 mm) diukur dengan bore gauge digital untuk memantau keausan pahat; goresan kosmetik luar cukup dinilai dengan kartu batas visual. Latihan: pilih jenis data yang tepat untuk tiga fitur blok silinder.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode Gage R&amp;R atribut Kappa (telah dibahas di Buku 29).</p>
  <h4>Keterkaitan</h4><p>Melengkapi rencana sampling atribut Bab 3 dengan pilihan instrumen lebih informatif.</p>
  </details>
  <details>
  <summary><h3>B. Keterbatasan Inspeksi 100% Manual akibat Kelelahan Operator</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada keterbatasan inspeksi 100% manual akibat kelelahan operator untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena miss rate dan false alarm pada penyortiran 100% manual serta mitigasinya [S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti keterbatasan inspeksi 100% manual akibat kelelahan operator meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 4 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Efektivitas deteksi (E), tingkat lolos cacat (miss rate), penolakan palsu (false alarm), rotasi tugas inspeksi [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi efektivitas penyortiran manual memakai set sampel uji tersembunyi (seeded samples) secara acak setiap pergantian shift; batasi durasi fokus inspeksi visual terus-menerus [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Penyortiran visual manual 2.000 pegas per shift pada tingkat kelelahan tinggi dapat membiarkan 5%–15% cacat lolos meskipun label menyatakan inspeksi 100%. Latihan: hitung perkiraan unit cacat lolos bila 100 unit cacat masuk dan efektivitas deteksi hanya 88%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas psikologi kognitif industri atau ergonomi pencahayaan secara rinci.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan transisi ke poka-yoke dan sensor inline pada studi kasus Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Sistem Vision dan Sensor Inline di Lantai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada validasi sistem vision dan sensor inline di lantai produksi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kamera industri, sensor laser, atau air gage otomatis memberikan keputusan konsisten dengan alat rujukan lab [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti validasi sistem vision dan sensor inline di lantai produksi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 4 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Confusion matrix, sensitivitas, spesifisitas, golden sample (master reject), uji tantangan (challenge test) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan tantangan harian memakai minimal 3 master lulus dan 3 master batas cacat sebelum lini beroperasi; kunci ambang batas perangkat lunak dari pengubahan tanpa otorisasi [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem kamera pendeteksi retak ulir diuji setiap awal shift memakai 5 baut retak diketahui dan 5 baut baik; kegagalan menolak 1 baut retak wajib menghentikan konveyor otomatis. Latihan: buat protokol re-validasi pasca pembersihan lensa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemrosesan citra atau jaringan saraf dalam.</p>
  <h4>Keterkaitan</h4><p>Menyediakan dasar bukti sebelum mengandalkan sensor inline pada studi kasus otomotif Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Korelasi Data Cepat Bengkel terhadap Data Presisi Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada korelasi data cepat bengkel terhadap data presisi laboratorium untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun studi korelasi linear sederhana untuk memverifikasi kesesuaian alat cepat bengkel dengan mesin rujukan laboratorium [S3][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti korelasi data cepat bengkel terhadap data presisi laboratorium meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 4 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Bias relatif Δ = x_bengkel − x_lab, regresi y = a + b·x, koefisien determinasi R², batas selisih maksimum [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur 15–30 benda uji mencakup seluruh rentang toleransi pada kedua alat, hitung selisih berpasangan, dan verifikasi apakah rata-rata selisih dekat nol serta bebas tren kemiringan [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran kekasaran portable stylus dibandingkan dengan profilometer laboratorium pada 20 sampel baja bubut menghasilkan bias rata-rata +0,04 µm Ra (dapat diterima untuk toleransi ≤ 1,6 µm Ra). Latihan: interpretasikan bila kemiringan regresi b = 1,18.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi langsung alat terhadap standar primer bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan anggaran ketidakpastian Bab 5 dan validasi metode lab Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Biaya Total Inspeksi vs Risiko Lolos Cacat</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada matriks biaya total inspeksi vs risiko lolos cacat untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perbandingan ekonomi sederhana antara biaya inspeksi, biaya scrap internal, dan risiko klaim pelanggan [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti matriks biaya total inspeksi vs risiko lolos cacat meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 4 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya pencegahan, biaya penilaian (appraisal cost), biaya kegagalan eksternal, titik impas inspeksi [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya per unit pemeriksaan tambahan terhadap nilai harapan kerugian dari probabilitas cacat lolos dikalikan biaya garansi atau penarikan produk [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika inspeksi inline berbiaya Rp800/unit mampu memangkas klaim garansi senilai Rp1.500/unit dalam ekspektasi risiko, investasi sensor otomatis layak secara rekayasa ekonomi. Latihan: bandingkan opsi sampling vs 100% untuk komponen Rp50.000 dengan biaya klaim Rp2.000.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup laporan keuangan perusahaan atau analisis pajak penyusutan mesin.</p>
  <h4>Keterkaitan</h4><p>Mendukung rekomendasi bisnis pada studi kasus terpadu Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Anggaran Ketidakpastian (GUM) dan Aturan Keputusan</h2></summary>
<p><strong>Catatan:</strong> Menyusun anggaran ketidakpastian pengukuran terstruktur sesuai JCGM 100:2008 (GUM) dan menerapkannya pada aturan keputusan lolos/gagal.</p>
  <details>
  <summary><h3>A. Identifikasi Sumber Ketidakpastian Tipe A dan Tipe B</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada identifikasi sumber ketidakpastian tipe a dan tipe b untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan sumber galat acak dan sistematik menjadi komponen evaluasi Tipe A (statistik) dan Tipe B (non-statistik) [S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti identifikasi sumber ketidakpastian tipe a dan tipe b meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 5 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian baku u(x_i), Tipe A (simpangan baku rata-rata s/√n), Tipe B (distribusi persegi panjang a/√3 atau normal U/k) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh faktor yang memengaruhi model ukur (pengulangan, resolusi, sertifikat kalibrasi, suhu, koefisien ekspansi), lalu hitung nilai u(x_i) masing-masing dalam satuan sama [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Resolusi digital d = 0,001 mm memberi komponen Tipe B u_res = 0,0005 / √3 ≈ 0,000289 mm; simpangan baku 5 pengulangan s = 0,002 mm memberi Tipe A u_rep = 0,002 / √5 ≈ 0,000894 mm. Latihan: hitung u_kal jika sertifikat menyatakan U_95 = 0,004 mm (k = 2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode propagasi Monte Carlo JCGM 101 untuk model sangat tak linear.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti teknis eskalasi sengketa pengukuran di Bab 11 dan pelaporan sertifikat di Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Kombinasi Ketidakpastian Baku dan Faktor Cakupan k</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada kombinasi ketidakpastian baku dan faktor cakupan k untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketidakpastian gabungan u_c dan ketidakpastian diperluas U pada tingkat kepercayaan sekitar 95% [S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti kombinasi ketidakpastian baku dan faktor cakupan k meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 5 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>u_c = √(Σ(c_i·u_i)²), koefisien sensitivitas c_i = ∂f/∂x_i, derajat kebebasan efektif ν_eff (Welch-Satterthwaite), U = k·u_c [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan variansi berbobot koefisien sensitivitas setiap komponen independen, tentukan faktor cakupan k (umumnya k = 2 bila ν_eff besar), lalu nyatakan U bersama satuan dan tingkat kepercayaan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen u_rep = 0,0009 mm, u_res = 0,0003 mm, u_kal = 0,0020 mm, dan u_temp = 0,0012 mm menghasilkan u_c ≈ 0,0025 mm; dengan k = 2 diperoleh U_95 = 0,0050 mm. Latihan: hitung U_95 bila u_temp meningkat menjadi 0,0030 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang derivasi matematis penuh persamaan Welch-Satterthwaite.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penetapan lebar guard band pada subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Tabel Anggaran Ketidakpastian Praktis untuk Laporan Lab</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada tabel anggaran ketidakpastian praktis untuk laporan lab untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan seluruh asumsi, distribusi, koefisien sensitivitas, dan persentase kontribusi variansi dalam format auditabel [S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti tabel anggaran ketidakpastian praktis untuk laporan lab meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 5 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks kontribusi variansi (c_i·u_i)² / u_c², ketidakpastian dominan, pembulatan konservatif dua angka penting [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 6 kolom (sumber, nilai batas, distribusi, pembagi, u_i, persentase kontribusi) agar langkah perbaikan mudah difokuskan pada dua kontributor terbesar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran poros 50 mm di bengkel, kontribusi suhu mencapai 62% dari total u_c² sehingga investasi ruang terkendali suhu jauh lebih efektif daripada mengganti mikrometer mahal. Latihan: identifikasi dua sumber dominan dari tabel anggaran uji kekerasan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi otomatis ke perangkat lunak LIMS komersial.</p>
  <h4>Keterkaitan</h4><p>Memenuhi persyaratan pelaporan ketidakpastian ISO/IEC 17025 klausul 7.6 dan 7.8 pada Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Keputusan: Simple Acceptance vs Guard Banding</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada aturan keputusan: simple acceptance vs guard banding untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan mendokumentasikan aturan keputusan lolos/gagal berdasarkan toleransi dan ketidakpastian diperluas U [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti aturan keputusan: simple acceptance vs guard banding meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 5 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Simple acceptance (shared risk), binary guard band w = U atau w = r·U, batas penerimaan AL = TL − w, false accept/false reject [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kontrak pelanggan; jika tidak mensyaratkan risiko false accept sangat kecil, dokumentasikan kesepakatan shared risk. Untuk komponen kritis, kurangi batas toleransi sebesar guard band w = U [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Spesifikasi poros 20,000 ±0,020 mm dengan U_95 = 0,004 mm memakai guard band w = U menghasilkan rentang lolos 19,984 mm hingga 20,016 mm. Hasil 20,018 mm berada di zona ragu dan tidak otomatis lolos. Latihan: hitung rentang lolos dengan w = 0,5·U.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis risiko Bayesian multi-dimensi penuh.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada penetapan pernyataan kesesuaian di Bab 8 dan sengketa pelanggan Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Pembulatan Angka Penting dan Konsistensi Satuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada pembulatan angka penting dan konsistensi satuan untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan pembulatan konservatif pada pelaporan hasil ukur dan ketidakpastian sesuai JCGM 100:2008 [S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pembulatan angka penting dan konsistensi satuan meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 5 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pembulatan ke atas untuk ketidakpastian, kesesuaian jumlah desimal nilai ukur dengan U, notasi SI baku [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bulatkan nilai U menjadi paling banyak dua angka penting (umumnya ke atas agar tidak meremehkan ketidakpastian), lalu samakan tempat desimal nilai rata-rata hasil ukur dengan tempat desimal terakhir U [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil hitung x = 12,3456 mm dengan U = 0,00423 mm dilaporkan sebagai (12,346 ± 0,005) mm atau (12,3456 ± 0,0043) mm pada tingkat kepercayaan sekitar 95% (k = 2). Latihan: perbaiki pelaporan 50,1 ± 0,0045 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format tampilan antarmuka perangkat lunak HMI.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian laporan akhir laboratorium pada Bab 8 dan audit eksternal Bab 19.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tata Kelola Laboratorium ISO/IEC 17025:2017</h2></summary>
<p><strong>Catatan:</strong> Menerapkan persyaratan inti ISO/IEC 17025:2017 untuk laboratorium metrologi internal pabrik maupun laboratorium kalibrasi independen.</p>
  <details>
  <summary><h3>A. Ruang Lingkup Akreditasi dan Klausul Kritis ISO/IEC 17025:2017</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada ruang lingkup akreditasi dan klausul kritis iso/iec 17025:2017 untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan perbedaan antara laboratorium internal tersertifikasi ISO 9001 dan laboratorium terakreditasi ISO/IEC 17025:2017 [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti ruang lingkup akreditasi dan klausul kritis iso/iec 17025:2017 meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 6 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Calibration and Measurement Capability (CMC), ruang lingkup fleksibel vs tetap, klausul sumber daya (6) dan proses (7) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan secara tertulis besaran apa saja, rentang ukur, dan CMC terkecil yang dapat dijamin laboratorium sebelum mengajukan asesmen badan akreditasi nasional [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Laboratorium internal pabrik mencantumkan ruang lingkup pengukuran panjang 0–300 mm dengan CMC 0,003 mm pada 20 ± 1 °C; klaim di luar rentang ini tidak memakai logo akreditasi. Latihan: bedakan fungsi klaim ISO 9001 dan ISO/IEC 17025 pada sertifikat kalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur administratif pendaftaran akreditasi negara tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan tata kelola dokumentasi Bab 8 dan audit eksternal Bab 19.</p>
  </details>
  <details>
  <summary><h3>B. Pengendalian Fasilitas, Suhu, Kelembapan, dan Getaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada pengendalian fasilitas, suhu, kelembapan, dan getaran untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pemantauan kondisi lingkungan laboratorium dan kriteria penghentian pengujian saat batas terlampaui [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pengendalian fasilitas, suhu, kelembapan, dan getaran meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 6 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Log data thermohygrometer terkalibrasi, batas 20 ± 1 °C (lab presisi) atau 20 ± 2 °C (lab umum), kelembapan relatif 45%–60% RH [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang sensor pencatat otomatis di dekat meja granit/CMM (bukan dekat saluran AC) dan tetapkan prosedur stop-work otomatis jika suhu keluar dari batas selama lebih dari 30 menit [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika listrik padam dan suhu lab naik ke 24 °C, seluruh pengujian presisi mikrometer ditangguhkan hingga suhu kembali ke 20 ± 1 °C dan benda kerja mengalami stabilisasi ulang. Latihan: tentukan posisi terbaik untuk dua sensor suhu di ruang 6 × 8 meter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi konstruksi dinding akustik atau desain ruang bersih ISO 14644.</p>
  <h4>Keterkaitan</h4><p>Menjamin validitas asumsi lingkungan pada anggaran ketidakpastian Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Program Kalibrasi, Cek Antara, dan Ketertelusuran Metrologis</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada program kalibrasi, cek antara, dan ketertelusuran metrologis untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal kalibrasi berbasis risiko dan prosedur pengecekan antara (intermediate check) untuk alat rujukan [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti program kalibrasi, cek antara, dan ketertelusuran metrologis meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 6 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Interval kalibrasi berbasis stabilitas, pengecekan antara, label status alat (aktif/terbatas/rusak), ketertelusuran SI [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks interval kalibrasi mempertimbangkan frekuensi pakai, tingkat kekritisan toleransi, dan riwayat drift; lakukan cek antara bulanan memakai check standard stabil [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Blok ukur keramik kelas 0 yang hanya dipakai di ruang bersih dikalibrasi 24 bulan sekali dengan cek antara visual tahunan, sedangkan kaliper bengkel aktif dikalibrasi 6 bulan sekali. Latihan: buat aturan tindakan saat cek antara gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori penentuan interval kalibrasi optimal berbasis Markov.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keandalan hasil uji pada studi kasus Bab 13 dan Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Validasi dan Verifikasi Metode Pengujian di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada validasi dan verifikasi metode pengujian di laboratorium untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan verifikasi metode standar (mis. ASTM/ISO) dan validasi metode internal baru sebelum dipakai pada sampel pelanggan [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti validasi dan verifikasi metode pengujian di laboratorium meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 6 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Klausul 7.2 ISO/IEC 17025, verifikasi kinerja metode, studi perbandingan antar-alat, dokumentasi batasan metode [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum merilis metode baru, jalankan uji bias, keterulangan, dan ketidakpastian pada minimal dua tingkat rentang kerja menggunakan material acuan bersertifikat (CRM) bila tersedia [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan pemindai optik 3D untuk menggantikan profilometer pada inspeksi sudut chamfer memerlukan verifikasi perbandingan pada 15 sampel standar terhadap metode rujukan terdahulu. Latihan: sebutkan tiga bukti wajib dalam berkas verifikasi metode standar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup validasi metode kimia kromatografi atau mikrobiologi.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan klaim kesetaraan metode dalam kasus audit pelanggan Bab 19.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Ketidaksesuaian Pekerjaan dan Tindakan Korektif</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada pengendalian ketidaksesuaian pekerjaan dan tindakan korektif untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan prosedur penahanan laporan dan evaluasi dampak mundur bila alat rujukan ditemukan di luar toleransi saat kalibrasi [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pengendalian ketidaksesuaian pekerjaan dan tindakan korektif meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 6 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Out-of-tolerance (OOT), analisis dampak mundur (impact analysis), penarikan sertifikat/laporan, tindakan korektif (CAPA) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri seluruh lot atau sertifikat yang pernah memakai alat OOT sejak tanggal cek antara terakhir yang lulus; beri tahu pelanggan terkait bila pernyataan kesesuaian berpotensi berubah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pin gage induk ditemukan aus 0,006 mm pada kalibrasi tahunan, tim mutu mengaudit seluruh 18 lot yang diperiksa dalam 6 bulan terakhir dan menguji ulang sampel arsip lot kritis. Latihan: susun urutan empat langkah pertama saat menemukan alat induk OOT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klaim ganti rugi hukum atau asuransi tanggung jawab produk.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan alur penanganan produk tak sesuai Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kompetensi Personel, Pelatihan, dan Ketidakberpihakan</h2></summary>
<p><strong>Catatan:</strong> Mengelola kualifikasi teknis, uji keterampilan praktik, pengawasan personel baru, dan penguatan etika pelaporan hasil inspeksi.</p>
  <details>
  <summary><h3>A. Matriks Kompetensi Teknisi Inspeksi Bengkel dan Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada matriks kompetensi teknisi inspeksi bengkel dan laboratorium untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan tingkat keahlian berdasarkan kompleksitas instrumen, risiko produk, dan kebutuhan otorisasi tanda tangan [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti matriks kompetensi teknisi inspeksi bengkel dan laboratorium meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 7 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat kompetensi (trainee, mandiri, supervisor, otorisasi rilis), catatan kualifikasi klausul 6.2 ISO/IEC 17025 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tautkan setiap jenis alat ukur dan metode uji ke persyaratan pelatihan formal, jam praktik terbimbing, serta uji lulus sebelum memberikan hak akses pelaporan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi baru boleh mengoperasikan kaliper dan mikrometer secara mandiri setelah lulus uji praktik 10 benda kerja, tetapi otorisasi rilis CMM dan penandatanganan sertifikat memerlukan minimal 6 bulan supervisi. Latihan: buat matriks 3 level untuk lab uji kekerasan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur rekrutmen SDM atau kontrak kerja.</p>
  <h4>Keterkaitan</h4><p>Menunjang kepatuhan pemisahan peran pada Bab 1 dan kesiapan audit Bab 19.</p>
  </details>
  <details>
  <summary><h3>B. Uji Praktik Keterampilan dan Uji Banding Antar-Operator</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada uji praktik keterampilan dan uji banding antar-operator untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi konsistensi pembacaan dan teknik penanganan alat antar-teknisi menggunakan sampel uji terselubung (blind test) [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti uji praktik keterampilan dan uji banding antar-operator meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 7 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Blind sample, selisih antar-operator (reproducibility), rubrik keterampilan teknik pegang, re-sertifikasi tahunan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan 5 benda uji tak berlabel kepada seluruh teknisi inspeksi setiap tahun; bandingkan hasil terhadap nilai rujukan lab dan jadwalkan pelatihan ulang bila selisih melampaui batas [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga teknisi mengukur lubang bushing dengan bore gauge dial; satu teknisi konsisten membaca 0,008 mm lebih besar akibat sudut goyangan batang ukur saat mencari titik balik. Latihan: rancang sesi pelatihan korektif 30 menit untuk kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang perhitungan lengkap ANOVA Gage R&amp;R (tersedia di Buku 29).</p>
  <h4>Keterkaitan</h4><p>Melengkapi program jaminan keabsahan hasil klausul 7.7 di Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Etika dan Pencegahan Manipulasi Data Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada manajemen etika dan pencegahan manipulasi data inspeksi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun budaya pelaporan jujur dan perlindungan terhadap teknisi dari tekanan jadwal produksi [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti manajemen etika dan pencegahan manipulasi data inspeksi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 7 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Integritas data, prinsip ALCOA+, pelaporan angka mentah, larangan penghapusan data pencilan tanpa bukti teknis [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajibkan pencatatan digital otomatis langsung dari alat (bila tersedia), simpan seluruh rekam jejak perubahan (audit trail), dan terapkan saluran pelaporan rahasia bila ada tekanan percepatan rilis [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus 1 pembacaan keluar toleransi dan mengulang pengukuran hingga diperoleh angka lulus tanpa menyelidiki penyebab fisik adalah pelanggaran integritas data berat yang membatalkan keabsahan laporan. Latihan: identifikasi dua cara teknis meminimalkan kesalahan ketik manual.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sanksi pidana hukum ketenagakerjaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi benteng utama kepercayaan pelanggan pada studi kasus sengketa Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Serah Terima Shift dan Komunikasi Status Lot Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada serah terima shift dan komunikasi status lot kritis untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin kesinambungan informasi produk yang sedang ditahan, diukur ulang, atau menunggu keputusan MRB antar-shift [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti serah terima shift dan komunikasi status lot kritis meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 7 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Log serah terima shift, status HOLD/QUARANTINE, prioritas eskalasi, penanggung jawab tindak lanjut [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pengarahan singkat 5 menit di area inspeksi saat pergantian shift dengan meninjau daftar lot tertahan fisik, kendala alat, dan suhu ruangan terkini [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lot poros #212 tertahan karena dua sampel berada di zona abu-abu harus tertulis jelas pada papan status dan dikunci di rak merah agar tidak ikut terkirim oleh shift malam. Latihan: buat templat catatan serah terima shift 6 baris.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perangkat lunak manajemen proyek perusahaan.</p>
  <h4>Keterkaitan</h4><p>Mencegah pengiriman produk tak sesuai akibat putus komunikasi di Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Berkelanjutan dan Penyegaran Kompetensi Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada evaluasi berkelanjutan dan penyegaran kompetensi tahunan untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pemeliharaan keahlian teknisi saat terjadi pembaruan standar (mis. ISO 2859-1:2026) atau pengadaan alat baru [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti evaluasi berkelanjutan dan penyegaran kompetensi tahunan meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 7 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rencana pelatihan tahunan, catatan efektivitas pelatihan, pembaruan instruksi kerja (IK) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap perubahan edisi standar, instruksi kerja, atau perangkat lunak metrologi wajib diikuti sesi sosialisasi singkat dan tanda tangan pemahaman sebelum diterapkan secara efektif [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Terbitnya ISO 2859-1:2026 mendorong pembaruan pelatihan 2 jam tentang kriteria kualifikasi skip-lot opsional bagi seluruh inspektur barang masuk. Latihan: sebutkan dua indikator keberhasilan pelatihan metrologi setelah 3 bulan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi profesi internasional komersial secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjaga keberlanjutan kepatuhan mutu pada siklus audit internal Bab 19.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pelaporan Teknis, Sertifikat Kalibrasi, dan Pernyataan Kesesuaian</h2></summary>
<p><strong>Catatan:</strong> Menyusun laporan inspeksi dan sertifikat kalibrasi yang akurat, lengkap, bebas salah tafsir, serta memenuhi klausul 7.8 ISO/IEC 17025:2017.</p>
  <details>
  <summary><h3>A. Elemen Wajib Laporan Hasil Inspeksi dan Sertifikat Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada elemen wajib laporan hasil inspeksi dan sertifikat kalibrasi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh informasi administratif dan teknis wajib tercantum dalam laporan akhir laboratorium [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti elemen wajib laporan hasil inspeksi dan sertifikat kalibrasi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 8 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas lab, nomor laporan unik, ID sampel, metode/standar, kondisi lingkungan, hasil + ketidakpastian U, otorisasi tanda tangan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa verifikasi 10 poin sebelum menandatangani dan menerbitkan PDF laporan akhir; nyatakan halaman X dari Y untuk mencegah manipulasi sisipan halaman [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan uji kekerasan Rockwell wajib memuat skala uji (mis. HRC), jenis indentor, kondisi permukaan, nilai individual dan rata-rata, suhu ruang, serta nomor seri blok uji acuan. Latihan: temukan tiga kekurangan umum pada templat laporan bengkel sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain grafis merek atau tata letak brosur perusahaan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keabsahan dokumen saat sengketa pemasok Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Pernyataan Kesesuaian (Statement of Conformity) yang Tepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada pernyataan kesesuaian (statement of conformity) yang tepat untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis status LOLOS/GAGAL yang konsisten dengan aturan keputusan yang telah disepakati bersama pelanggan [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pernyataan kesesuaian (statement of conformity) yang tepat meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 8 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keputusan biner vs non-biner, pernyataan kesesuaian, rujukan spesifikasi, batas toleransi pelanggan [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebutkan secara eksplisit spesifikasi mana yang dievaluasi, hasil mana yang memenuhi atau tidak memenuhi, serta aturan keputusan (mis. guard band w = U atau shared risk) yang digunakan [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila digunakan simple acceptance, tulis catatan jelas bahwa risiko penerimaan palsu dapat mencapai hingga 50% pada nilai ukur tepat di batas spesifikasi. Latihan: tuliskan kalimat pernyataan kesesuaian yang benar untuk lubang 40,000 +0,030/-0,000 mm dengan hasil 40,028 ± 0,004 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan opini rekayasa desain tentang fungsi komponen.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan keputusan Bab 5 ke format dokumen resmi.</p>
  </details>
  <details>
  <summary><h3>C. Pelaporan Data Mentah vs Ringkasan Statistik</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada pelaporan data mentah vs ringkasan statistik untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan lampiran data mentah per spesimen wajib disertakan bersama ringkasan rata-rata dan simpangan baku [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pelaporan data mentah vs ringkasan statistik meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 8 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata, simpangan baku s, rentang R, nilai min/maks, deteksi pencilan dengan justifikasi teknis [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan nilai individual bila ukuran sampel kecil (mis. n ≤ 10) atau bila terdapat distribusi menceng/bimodal yang disembunyikan oleh angka rata-rata tunggal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lima titik kebulatan poros memiliki rata-rata 0,008 mm, tetapi satu titik lokal mencapai 0,021 mm akibat bekas penjepitan; hanya melaporkan rata-rata akan menyesatkan keputusan rilis. Latihan: jelaskan kapan histogram perlu dilampirkan pada laporan lot besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik visualisasi dasbor interaktif.</p>
  <h4>Keterkaitan</h4><p>Mendukung investigasi akar masalah pada studi kasus Bab 12 hingga Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Amandemen, Revisi, dan Penarikan Laporan yang Salah</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada amandemen, revisi, dan penarikan laporan yang salah untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan perubahan pada laporan yang telah diterbitkan tanpa menghapus rekam jejak versi sebelumnya [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti amandemen, revisi, dan penarikan laporan yang salah meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 8 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Nomor revisi laporan, penandaan alasan perubahan, penarikan laporan lama, notifikasi penerima [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah menimpa berkas laporan lama dengan nomor sama; terbitkan dokumen baru berlabel Revisi/Amandemen yang merujuk jelas pada nomor laporan yang digantikan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan penulisan nomor lot pada sertifikat inspeksi diperbaiki melalui terbitan 'Amandemen 1 atas Laporan LAB-2026-0412' yang menyatakan penggantian data dan mencantumkan tanda tangan ulang manajer teknis. Latihan: buat aturan pemberian nama berkas arsip revisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan tanda tangan elektronik bersertifikat hukum.</p>
  <h4>Keterkaitan</h4><p>Menjaga keutuhan jejak audit pada sistem manajemen mutu Bab 19.</p>
  </details>
  <details>
  <summary><h3>E. Bahasa Teknis yang Jelas dan Bebas Klaim Berlebihan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada bahasa teknis yang jelas dan bebas klaim berlebihan untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis kesimpulan laporan secara objektif, netral, dan tepat sasaran tanpa melampaui ruang lingkup pengujian [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti bahasa teknis yang jelas dan bebas klaim berlebihan meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 8 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ruang lingkup hasil ('hanya berlaku pada sampel yang diuji'), penghindaran kata mutlak tak berbukti, konsistensi istilah [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari frasa seperti 'dijamin bebas cacat seumur hidup'; ganti dengan pernyataan berbasis bukti ukur, metode, dan kondisi pengujian yang tercatat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan menyatakan: 'Berdasarkan metode uji ISO 2859-1:2026 (n = 80, AQL 1,5), lot dinyatakan DITERIMA dengan 1 temuan cacat minor pada dimensi chamfer.' Latihan: perbaiki kalimat laporan 'Komponen 100% sempurna untuk semua kondisi kerja'.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata bahasa penulisan artikel jurnal ilmiah.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan profesionalitas komunikasi hasil inspeksi kepada manajemen dan pelanggan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Jaminan Keabsahan Hasil dan Uji Profisiensi</h2></summary>
<p><strong>Catatan:</strong> Memantau kinerja jangka panjang laboratorium menggunakan check standard, peta kendali, uji banding antar-laboratorium, dan skor z/En.</p>
  <details>
  <summary><h3>A. Penggunaan Check Standard dan Peta Kendali Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada penggunaan check standard dan peta kendali laboratorium untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi pergeseran kecil (drift) pada alat rujukan atau perubahan kondisi lingkungan sebelum memengaruhi hasil uji pelanggan [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti penggunaan check standard dan peta kendali laboratorium meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 9 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Check standard, artefak stabil, batas kendali atas/bawah (UCL/LCL), tanda peringatan pergeseran (run rules) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur check standard yang sama secara rutin (harian/mingguan), plot pada peta kendali Xbar-R atau I-MR, dan investigasi segera jika muncul titik di luar batas atau tren 7 titik berurutan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Artefak cincin standar 50,000 mm diukur setiap Senin pagi di CMM; bila rata-rata bergeser dari 50,0002 mm menjadi 50,0031 mm dalam 3 minggu, jadwalkan kalibrasi probe dan cek suhu ruangan. Latihan: sebutkan syarat material check standard yang baik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori pembuatan peta kendali multivariat proses manufaktur.</p>
  <h4>Keterkaitan</h4><p>Melengkapi jadwal cek antara Bab 6 dengan pemantauan visual tren.</p>
  </details>
  <details>
  <summary><h3>B. Uji Banding Antar-Laboratorium (ILC) dan Uji Profisiensi (PT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada uji banding antar-laboratorium (ilc) dan uji profisiensi (pt) untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai akurasi laboratorium secara eksternal dibandingkan laboratorium sejawat atau penyedia uji profisiensi [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti uji banding antar-laboratorium (ilc) dan uji profisiensi (pt) meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 9 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Interlaboratory Comparison (ILC), Proficiency Testing (PT), nilai rujukan yang ditetapkan (assigned value), simpangan baku profisiensi [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti program PT sesuai frekuensi rencana penjaminan mutu untuk setiap kelompok besaran utama dalam ruang lingkup; pastikan sampel diuji dengan prosedur rutin, bukan perlakuan istimewa [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga laboratorium pabrik dalam satu grup industri memutar 1 poros bertingkat kalibrasi tiap semester untuk membandingkan hasil pengukuran diameter luar, kebulatan, dan konsentrisitas. Latihan: sebutkan dua penyebab perbedaan hasil meski ketiga lab memakai alat sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata cara akreditasi penyelenggara PT ISO/IEC 17043.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti kompetensi eksternal saat asesmen ISO/IEC 17025 Bab 19.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Skor z dan Skor En untuk Evaluasi Kinerja Lab</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada perhitungan skor z dan skor en untuk evaluasi kinerja lab untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hasil perbandingan antar-laboratorium secara kuantitatif dengan dan tanpa memperhitungkan ketidakpastian [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti perhitungan skor z dan skor en untuk evaluasi kinerja lab meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 9 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Skor z = (x_lab − x_ref) / σ_pt; skor En = (x_lab − x_ref) / √(U_lab² + U_ref²) [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung skor En untuk kalibrasi metrologi: |En| ≤ 1,0 menunjukkan hasil memuaskan/konsisten dengan klaim ketidakpastian; |En| lebih dari 1,0 wajib diinvestigasi akar masalahnya [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran blok 100 mm: x_lab = 100,004 mm (U_lab = 0,003 mm), x_ref = 100,001 mm (U_ref = 0,001 mm). Maka En = 0,003 / √(0,003² + 0,001²) = 0,003 / 0,00316 ≈ 0,95 (memuaskan). Latihan: hitung En bila U_lab = 0,0015 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skor z' alternatif ketika nilai rujukan memiliki ketidakpastian besar.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan validitas klaim CMC laboratorium pada Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Investigasi Akar Masalah Ketika Uji Profisiensi Tidak Memuaskan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada investigasi akar masalah ketika uji profisiensi tidak memuaskan untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan analisis terstruktur untuk menemukan penyebab kegagalan PT/ILC tanpa menyalahkan personel secara terburu-buru [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti investigasi akar masalah ketika uji profisiensi tidak memuaskan meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 9 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis 5-Why, diagram Ishikawa (alat, metode, lingkungan, personel, material, pengukuran), rencana tindakan korektif [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa secara berurutan: kesalahan hitung/satuan laporan, kondisi fisik sampel rusak saat kirim, status kalibrasi alat, suhu saat pengujian, dan teknik penjepitan operator [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Skor En = 1,45 pada uji kebulatan ditemukan bukan karena CMM rusak, melainkan akibat deformasi elastis tipis akibat tekanan rahang cekam yang terlalu tinggi pada dinding pipa 1,5 mm. Latihan: sebutkan tindakan pencegahan agar kasus tidak terulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur banding resmi kepada penyelenggara PT.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kegagalan eksternal dengan siklus CAPA Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Sampel Duplikat dan Uji Ulang Terjadwal</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada penggunaan sampel duplikat dan uji ulang terjadwal untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur konsistensi internal harian pada sampel pelanggan melalui replikasi terselubung [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti penggunaan sampel duplikat dan uji ulang terjadwal meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 9 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih duplikat relatif, batas peringatan ulangan, evaluasi keterulangan kondisi operasi nyata [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil 1 sampel dari setiap 20 sampel rutin untuk diuji ulang pada hari atau teknisi berbeda secara acak; catat selisihnya sebagai bukti kestabilan metode di bawah variasi operasi nyata [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji ulang kekasaran pada 2 sampel acak per minggu menjaga kewaspadaan teknisi terhadap keausan ujung stylus berlian yang terjadi bertahap. Latihan: tentukan batas selisih maksimum untuk dua kali pembacaan diameter toleransi 0,040 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan studi Gage R&amp;R penuh pada kualifikasi awal alat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengendalian mutu internal bersama check standard pada awal bab ini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penanganan Produk Tak Sesuai dan Disposisi MRB</h2></summary>
<p><strong>Catatan:</strong> Mengelola alur fisik dan keputusan teknis terhadap komponen yang gagal inspeksi agar tidak tercampur, terkirim, atau salah diperbaiki.</p>
  <details>
  <summary><h3>A. Karantina Fisik, Pelabelan Merah, dan Isolasi Lot</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada karantina fisik, pelabelan merah, dan isolasi lot untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pengiriman atau perakitan tak sengaja terhadap komponen yang gagal inspeksi melalui pemisahan fisik tegas [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti karantina fisik, pelabelan merah, dan isolasi lot meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 10 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Area karantina terkunci, tag merah (NCR tag), status HOLD/REJECT, pengendalian akses fisik [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Segera pisahkan benda gagal atau lot ditolak ke wadah berlabel merah terkunci dengan nomor laporan ketidaksesuaian (NCR) tertulis dan tandatangan penahan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lima poros dengan diameter luar di bawah toleransi dipisahkan ke lemari karantina merah berlabel NCR-26-089 hingga rapat MRB memutuskan scrap atau pelapisan ulang. Latihan: sebutkan risiko meletakkan benda gagal di meja inspeksi yang sama dengan benda lulus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak gudang logistik keseluruhan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keamanan lini setelah penolakan lot dari sampling Bab 3 atau eskalasi Bab 1.</p>
  </details>
  <details>
  <summary><h3>B. Pembentukan Laporan Ketidaksesuaian (NCR) yang Informatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada pembentukan laporan ketidaksesuaian (ncr) yang informatif untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti deskriptif dan kuantitatif agar tim rekayasa dapat mengambil keputusan disposisi secara tepat [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pembentukan laporan ketidaksesuaian (ncr) yang informatif meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 10 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Non-Conformance Report (NCR), deviasi kuantitatif, foto bukti berpenanda skala, riwayat lot terkait [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat dimensi spesifikasi vs hasil aktual, alat ukur yang dipakai beserta status kalibrasinya, jumlah terdampak, tahap proses saat ditemukan, serta foto dekat dengan penggaris acuan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>NCR mencatat: 'Lubang bushing #3: spesifikasi 20,000 +0,020/-0,000 mm; aktual 20,034 mm (kelebihan 0,014 mm), terukur CMM-01, ditemukan pada FAI lot L26-1208.' Latihan: perbaiki deskripsi NCR yang kabur 'lubang terlalu longgar'.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi formulir NCR di perangkat lunak MES tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama rapat Material Review Board (MRB) pada subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Opsi Disposisi MRB: Rework, Repair, Use-As-Is, dan Scrap</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada opsi disposisi mrb: rework, repair, use-as-is, dan scrap untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan rekayasa, dampak keandalan, dan persyaratan persetujuan pelanggan untuk tiap keputusan MRB [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti opsi disposisi mrb: rework, repair, use-as-is, dan scrap meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 10 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Material Review Board (MRB), rework (kembali ke spesifikasi), repair (fungsional tetapi beda spesifikasi), konsesi/use-as-is, scrap [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ajukan konsesi atau repair wajib dengan persetujuan tertulis pemilik desain/pelanggan; rework wajib diikuti inspeksi ulang penuh pada seluruh karakteristik yang mungkin terpengaruh [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Poros berdiameter berlebih +0,03 mm dapat di-rework dengan gerinda ulang lalu diinspeksi ulang, sedangkan lubang terlalu besar −0,03 mm pada komponen keselamatan umumnya wajib scrap. Latihan: bedakan konsekuensi hukum antara rework dan repair tanpa izin pelanggan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup klaim asuransi produk cacat.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan tata kelola sengketa pelanggan di Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi Ulang Pasca-Rework dan Pembuktian Integritas</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada inspeksi ulang pasca-rework dan pembuktian integritas untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa proses perbaikan tidak merusak sifat material, tegangan sisa, atau dimensi referensi lain [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti inspeksi ulang pasca-rework dan pembuktian integritas meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 10 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Re-inspeksi 100%, verifikasi fitur berdekatan, tanda identifikasi benda rework [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dimensi yang diperbaiki sekaligus minimal dua karakteristik tetangga (mis. kekasaran permukaan, ketegaklurusan, kekerasan) setelah pengerjaan ulang selesai [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pengelasan ulang poros retak mikro untuk memperbaiki dimensi wajib diikuti uji penetrant dan pemeriksaan kelurusan karena panas las berisiko menimbulkan distorsi serta perubahan kekerasan. Latihan: tentukan tiga pemeriksaan wajib pasca pelapisan ulang krom pada poros.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci prosedur metalurgi pengelasan perbaikan spesifik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus pengelasan dan NDT pada Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Pembatasan Kontaminasi (Containment) dan Evaluasi Lot Terdekat</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada pembatasan kontaminasi (containment) dan evaluasi lot terdekat untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak jangkauan waktu/unit sejak inspeksi terakhir yang lulus untuk mengisolasi seluruh produk berisiko [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pembatasan kontaminasi (containment) dan evaluasi lot terdekat meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 10 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Clean point, bracketing lot, penyortiran mundur (containment sort), bukti pelepasan lot aman [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik mundur dan periksa seluruh stok yang diproduksi antara catatan lulus terakhir dan penemuan cacat pertama; dokumentasikan titik aman (clean point) setelah perbaikan diterapkan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pemeriksaan patroli pukul 14.00 mendeteksi ulir cacat, seluruh hasil produksi sejak pemeriksaan lulus pukul 12.00 (160 unit) ditahan untuk inspeksi 100%. Latihan: tentukan batas clean point bila diketahui pahat diganti pukul 13.15.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penarikan produk konsumen skala nasional (product recall).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup siklus penahanan sebelum masuk ke investigasi pemasok Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Inspeksi Barang Masuk dan Resolusi Sengketa Pemasok</h2></summary>
<p><strong>Catatan:</strong> Menerapkan alur verifikasi pemasok, peninjauan sertifikat material, serta penyelesaian ilmiah atas perbedaan hasil ukur antara pabrik dan vendor.</p>
  <details>
  <summary><h3>A. Verifikasi Sertifikat Uji Material (MTC/CoA) Terhadap Produk Fisik</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada verifikasi sertifikat uji material (mtc/coa) terhadap produk fisik untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan klaim komposisi kimia dan sifat mekanik pada dokumen pemasok dengan kode panas (heat number) fisik [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti verifikasi sertifikat uji material (mtc/coa) terhadap produk fisik meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 11 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Mill Test Certificate (MTC), Certificate of Analysis (CoA), EN 10204 tipe 3.1, heat number, verifikasi uji acak (over-check) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek nomor panas pada barang fisik terhadap MTC, verifikasi nilai mekanik (tensile, yield, kekerasan) terhadap standar desain, dan lakukan uji lab acak berkala untuk pemasok baru [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Batang baja tahan karat 316L wajib disertai MTC EN 10204 3.1 yang mencantumkan kadar Cr, Ni, dan Mo sesuai spesifikasi; pengecekan XRF portabel berkala mencegah tertukarnya baja 304 dan 316L. Latihan: sebutkan dua tanda pemalsuan sederhana pada PDF sertifikat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek kepabeanan atau dokumen impor.</p>
  <h4>Keterkaitan</h4><p>Menjamin validitas bahan baku sebelum masuk ke proses cor/mesin Bab 12–14.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Pertukaran Sampel Saat Terjadi Sengketa Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada protokol pertukaran sampel saat terjadi sengketa dimensi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perbedaan hasil ukur antara laboratorium pembeli dan pemasok secara objektif berbasis metrologi [S1][S3][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti protokol pertukaran sampel saat terjadi sengketa dimensi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 11 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih lintas-pabrik, golden part bersama, uji banding terarah, protokol pengukuran seragam (datum, suhu, gaya ukur) [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan perdebatan angka tanpa prosedur; tukar 3 benda uji yang dipersoalkan, sepakati suhu 20 °C, datum identik, dan titik kontak sama, lalu bandingkan kedua hasil beserta U_95-nya [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasok menyatakan diameter lubang 30,018 mm (lulus), pembeli menyatakan 30,024 mm (gagal). Evaluasi mengungkap pemasok mengukur tanpa kompensasi suhu pada ruang 28 °C dan memakai kaliper berujung aus. Latihan: susun agenda 4 poin rapat teknis penyelesaian sengketa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arbitrase kontrak komersial atau litigasi pengadilan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan skor En Bab 9 dan koreksi suhu Bab 1 dalam kasus nyata.</p>
  </details>
  <details>
  <summary><h3>C. Penyusunan Laporan Tindakan Korektif Pemasok (SCAR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada penyusunan laporan tindakan korektif pemasok (scar) untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan bukti kegagalan inspeksi dengan permintaan analisis akar masalah dan perbaikan permanen kepada pemasok [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti penyusunan laporan tindakan korektif pemasok (scar) meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 11 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Supplier Corrective Action Request (SCAR), tenggat waktu 8D/containment, verifikasi bukti efektifitas, penutupan SCAR [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lampirkan data inspeksi, foto bukti, dan hasil ukur lab terkalibrasi pada SCAR; jangan tutup SCAR sebelum pemasok menunjukkan bukti implementasi perubahan proses dan 3 lot beruntun lulus [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>SCAR untuk cacat poros bengkok mencakup tanggapan awal penahanan 24 jam, perbaikan penyangga pengemasan ekspor, dan verifikasi uji datang tanpa cacat pada tiga pengiriman berikutnya. Latihan: sebutkan dua kelemahan umum balasan akar masalah 'operator kurang teliti'.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi potongan harga atau penalti keterlambatan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan aturan perpindahan ISO 2859-1:2026 Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Berkala Kinerja Pemasok Berbasis Data Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada evaluasi berkala kinerja pemasok berbasis data inspeksi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah data penerimaan lot menjadi indeks mutu yang menentukan frekuensi inspeksi dan status skip-lot [S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti evaluasi berkala kinerja pemasok berbasis data inspeksi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 11 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Lot Acceptance Rate (LAR), PPM cacat masuk, tren stabilitas, kelayakan transisi inspeksi [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekap jumlah lot diterima vs ditolak tiap kuartal beserta jumlah SCAR terbuka; gunakan tren stabilitas minimal 12 bulan sebagai dasar keputusan memperketat atau melonggarkan inspeksi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasok A mempertahankan LAR 99,2% selama 4 kuartal tanpa cacat kritis sehingga memenuhi syarat evaluasi skip-lot opsional ISO 2859-1:2026, sedangkan Pemasok B (LAR 88%) diturunkan ke inspeksi diperketat. Latihan: hitung PPM jika 6 cacat ditemukan dari 15.000 unit masuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup skor kinerja pengiriman tepat waktu (OTD) atau harga.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus kendali barang masuk dan memberi makan perencanaan inspeksi Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan Sampel Retensi dan Saksi di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada pengelolaan sampel retensi dan saksi di laboratorium untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan benda uji acuan atau sampel arsip lot kritis untuk keperluan investigasi klaim di masa mendatang [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pengelolaan sampel retensi dan saksi di laboratorium meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 11 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sampel retensi (retained sample), perlindungan anti-korosi, umur simpan arsip, label lot tersegel [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Olesi permukaan logam sensitif dengan oli pelindung ringan, simpan di wadah tertutup kering dengan label nomor lot/tanggal, dan tentukan masa simpan sesuai umur garansi produk [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari tiap lot poros pompa industri, 2 sampel arsip disimpan selama 24 bulan di rak berkelembapan terkendali agar siap diukur ulang bila terjadi kegagalan lapangan. Latihan: tentukan tiga kriteria pemilihan karakteristik yang wajib disimpan sampel retensinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyimpanan jangka panjang sampel biologis atau bahan berbahaya.</p>
  <h4>Keterkaitan</h4><p>Mendukung ketertelusuran forensik pada kasus alat medis Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Kasus 1: Komponen Pemesinan Presisi (Poros &amp; Rumah Bantalan)</h2></summary>
<p><strong>Catatan:</strong> Kasus lengkap inspeksi komponen bubut dan frais CNC dari verifikasi pertama di bengkel hingga validasi kebulatan dan konsentrisitas di laboratorium.</p>
  <details>
  <summary><h3>A. Profil Komponen, Gambar Teknik, dan Peta CTQ</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada profil komponen, gambar teknik, dan peta ctq untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan karakteristik kritis fungsi (fit bantalan, runout, ulir) dan merancang rencana inspeksi berjenjang [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti profil komponen, gambar teknik, dan peta ctq meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 12 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tolerance class IT6/IT7, suaian sesak/transisi, total runout, ulir metrik ISO, Critical to Quality (CTQ) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi fitur yang memengaruhi umur bantalan dan kebisingan putaran, lalu alokasikan metode ukur bengkel (mikrometer/bore gauge) vs laboratorium (CMM/roundness tester) sesuai rasio ketidakpastian [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja 4140 dengan dudukan bantalan Ø40 k5 (+0,013/+0,002 mm) menuntut alat lab atau air gage berketidakpastian ≤ 0,002 mm karena toleransi total hanya 0,011 mm. Latihan: jelaskan mengapa kaliper digital 0,01 mm gagal memenuhi syarat fitur tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori perhitungan suaian poros-lubang.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pengukuran kasus lanjutan pada subbab 12/B sampai 12/E.</p>
  </details>
  <details>
  <summary><h3>B. Inspeksi Pertama (FAI) dan Verifikasi Setup Awal Mesin CNC</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada inspeksi pertama (fai) dan verifikasi setup awal mesin cnc untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeksekusi pengujian menyeluruh 3–5 unit awal pasca penggantian program atau pahat untuk mencegah produksi massal cacat [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti inspeksi pertama (fai) dan verifikasi setup awal mesin cnc meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 12 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>First-Article Inspection (FAI), laporan dimensi 100% ballooned drawing, offset pahat, verifikasi urutan datum [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri nomor balon pada setiap dimensi gambar teknik, ukur seluruh fitur 3 unit awal di ruang terkendali, catat koreksi offset bila mendekati batas, dan kunci izin jalan produksi setelah seluruh CTQ lulus [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat FAI poros menunjukkan bahu pemosisian miring 0,018 mm (batas 0,010 mm), pemeriksaan cepat mengungkap adanya serpihan gram kecil di bawah rahang lunak pencekam CNC. Latihan: sebutkan dua langkah pencegahan saat pembersihan cekam sebelum FAI.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman G-code atau pemilihan insert karbida.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan pemisahan peran Bab 1 dan pelaporan data mentah Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Ovalitas, Ketirusan, dan Kelurusan di Bengkel vs Lab</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada evaluasi ovalitas, ketirusan, dan kelurusan di bengkel vs lab untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kesalahan diameter dua titik yang terlewat oleh mikrometer dari kesalahan bentuk tiga lobus (lobing) [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti evaluasi ovalitas, ketirusan, dan kelurusan di bengkel vs lab meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 12 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ovalitas (2-point), lobing (3-point/triangular), ketirusan (taper), prinsip pemindaian sirkular penuh [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur minimal 3 bidang aksial dan 2 orientasi sudut untuk mendeteksi ketirusan/ovalitas di bengkel; bila mencurigai getaran pahat/lobing, pindahkan benda ke roundness tester atau pemindaian CMM laboratorium [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran dua titik mikrometer selalu membaca Ø39,998 mm (terlihat sempurna), namun pemindaian lingkaran penuh di lab mengungkap cacat 3-lobus sebesar 0,016 mm yang membuat bantalan tersangkut saat dipasang. Latihan: jelaskan keterbatasan mikrometer pada fitur berlubang centerless grinding.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang prosedur kalibrasi probe CMM (dibahas di Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai tambah eskalasi dari bengkel ke lab sebagaimana diatur di Bab 1.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi Ulir Luar dan Dalam: Ring/Pin Gage vs Proyektor Profil</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada inspeksi ulir luar dan dalam: ring/pin gage vs proyektor profil untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kesesuaian fungsional ulir dan memisahkan pemeriksaan batas maksimum dari analisis profil geometri [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti inspeksi ulir luar dan dalam: ring/pin gage vs proyektor profil meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 12 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ulir GO/NO-GO, diameter efektif (pitch diameter), sudut ulir, metode tiga kawat (three-wire method) [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan GO/NO-GO gage untuk penerimaan cepat di bengkel (GO masuk penuh tanpa paksa, NO-GO berhenti ≤ 2–3 putaran); jika terjadi kemacetan perakitan, analisis pitch dan sudut ulir di laboratorium memakai proyektor profil atau tiga kawat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Baut M12×1,75 lolos ring gage baru tetapi macet di mur produksi; uji proyektor profil menemukan galat kisar (lead error) lokal akibat pahat tap yang sudah aus. Latihan: jelaskan perbedaan antara functional size dan pitch diameter.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan kekuatan geser ulir akibat beban tarik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus pemesinan presisi sebelum masuk ke studi kasus kekasaran Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Keputusan Rilis Lot dan Ringkasan Anggaran Ketidakpastian Kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada keputusan rilis lot dan ringkasan anggaran ketidakpastian kasus untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan hasil inspeksi bengkel, data CMM lab, dan anggaran ketidakpastian U_95 untuk mengeluarkan pernyataan rilis lot [S1][S2][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti keputusan rilis lot dan ringkasan anggaran ketidakpastian kasus meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 12 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Guard band kasus nyata, ringkasan 100 unit pertama, persetujuan akhir kualitas [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik seluruh data FAI, patroli, dan laboratorium ke satu lembar penutupan lot; pastikan tidak ada dimensi di zona abu-abu yang dirilis tanpa disposisi tertulis [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Lot 250 poros dilepaskan setelah FAI 100% lulus, patroli 25 sampel berada di tengah rentang, dan uji lab mengonfirmasi kebulatan ≤ 0,004 mm (U_95 = 0,001 mm). Latihan: buat draf singkat 3 kalimat pernyataan rilis lot tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dokumen pengiriman logistik atau faktur penjualan.</p>
  <h4>Keterkaitan</h4><p>Menjadi model templat pelaporan untuk studi kasus Bab 14 hingga Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus 2: Kekasaran Permukaan dan Tribologi Ringan</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan pengukuran profil permukaan di bengkel dan laboratorium dengan performa gesekan, penyegelan, dan umur lelah komponen.</p>
  <details>
  <summary><h3>A. Pemilihan Parameter Ra, Rz, Rq, dan Rmr Sesuai Fungsi Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada pemilihan parameter ra, rz, rq, dan rmr sesuai fungsi permukaan untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter kekasaran yang relevan secara fungsional alih-alih selalu mengandalkan Ra tunggal [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pemilihan parameter ra, rz, rq, dan rmr sesuai fungsi permukaan meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 13 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ra (rata-rata aritmetika), Rz (tinggi puncak-lembah rata-rata), Rq (RMS), Rmr (rasio panjang tumpu Abbott-Firestone) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Ra untuk kendali kestabilan proses bubut umum, tambahkan Rz untuk permukaan sensitif kelelahan/retak, dan gunakan Rmr untuk bidang segel atau bantalan luncur yang menahan film pelumas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua silinder hidrolik memiliki Ra = 0,4 µm yang sama, tetapi permukaan hasil honing plateau memiliki lembah penahan oli jauh lebih baik (Rmr lebih tinggi) dibanding permukaan berujung puncak tajam. Latihan: pilih parameter terbaik untuk dudukan seal karet statis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar analisis tekstur 3D areal ISO 25178 secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan studi kasus komponen pemesinan presisi dari Bab 12.</p>
  </details>
  <details>
  <summary><h3>B. Pengaturan Cut-off (λc), Panjang Evaluasi, dan Filter Gauss</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada pengaturan cut-off (λc), panjang evaluasi, dan filter gauss untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan besar pembacaan kekasaran akibat salah memilih panjang cut-off atau orientasi arah jejak pahat [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pengaturan cut-off (λc), panjang evaluasi, dan filter gauss meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 13 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang sampling cut-off λc (0,25; 0,8; 2,5 mm), panjang evaluasi ln = 5·λc, filter profil Gaussian [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih λc berdasarkan rentang kekasaran yang diperkirakan (mis. λc = 0,8 mm untuk Ra 0,1–2,0 µm) dan selalu geser stylus tegak lurus terhadap arah garis pemesinan dominan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur permukaan gerinda sejajar arah goresan menghasilkan pembacaan Ra semu 50% lebih rendah dari nilai sebenarnya, sehingga komponen tampak halus padahal dapat merusak seal. Latihan: sebutkan dampak memakai λc = 0,25 mm pada permukaan bubut kasar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan algoritma filter perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menjamin kesesuaian parameter pengujian saat membandingkan alat portabel vs lab.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Profilometer Portabel Bengkel vs Meja Lab</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada perbandingan profilometer portabel bengkel vs meja lab untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sumber penyimpangan antara alat stylus portabel bertumpu skid dan sistem skidless di laboratorium [S1][S3][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti perbandingan profilometer portabel bengkel vs meja lab meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 13 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem berskid (skidded) vs tanpa skid (skidless), radius ujung stylus (2 µm / 5 µm), pengaruh getaran lantai [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi kedua alat memakai blok acuan kekasaran standar (glass/metallic roughness specimen) sebelum uji banding; gunakan sistem skidless lab saat mengukur permukaan sangat halus atau bergelombang (waviness) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji banding pada blok acuan Ra 0,80 µm menunjukkan alat portabel membaca 0,83 µm sedangkan alat lab membaca 0,79 µm (selisih dalam batas toleransi alat ±10%). Latihan: jelaskan kapan skid dapat mengaburkan puncak cacat permukaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mikroskop gaya atom (AFM) skala nanometer.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan metode korelasi alat dari Bab 4 dan anggaran ketidakpastian Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan Cacat Lokal, Goresan, dan Kerusakan Ujung Stylus</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada penanganan cacat lokal, goresan, dan kerusakan ujung stylus untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan pengukuran kekasaran tekstur umum dari inspeksi cacat permukaan terisolasi (goresan/lubang) [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti penanganan cacat lokal, goresan, dan kerusakan ujung stylus meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 13 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Goresan acak, keausan ujung intan stylus, pemeriksaan visual mikroskop stereo sebelum pemindaian [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengamatan visual di bawah pencahayaan miring untuk menandai lokasi cacat lokal; hindari menyeret stylus melintasi tepi tajam atau lubang bor yang dapat mematahkan ujung berlian [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Ujung stylus yang sudah tumpul akibat jatuh memperhalus bacaan lembah mikro sehingga hasil Ra turun drastis meskipun kualitas pemesinan tidak berubah; verifikasi harian pada blok standar segera menangkap keausan ini. Latihan: sebutkan dua tanda fisik keausan stylus.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik reparasi pemolesan ulang permukaan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan hasil sebelum evaluasi tribun permukaan pada kasus otomotif Bab 16.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Kebocoran Seal Poros Akibat Kesalahan Kekasaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada studi kasus kebocoran seal poros akibat kesalahan kekasaran untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis kegagalan lapangan melalui rekonstruksi profil permukaan poros di laboratorium metrologi [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti studi kasus kebocoran seal poros akibat kesalahan kekasaran meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 13 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Lead twist (ulir mikro akibat feeding bubut), kebocoran dinamis, koreksi arah pemesinan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kekasaran di beberapa garis keliling poros dan periksa adanya pola periodik miring (twist) yang memompa pelumas keluar melalui bibir seal saat poros berputar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Investigasi lab atas kebocoran pompa minyak menemukan Ra = 0,35 µm (lulus gambar), namun pemindaian profil mengungkap sudut twist mikro akibat pahat bubut tunggal; peralihan ke plunge grinding menyelesaikan kebocoran. Latihan: sebutkan alasan spesifikasi gambar perlu menambah batas parameter twist.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia elastomer bahan karet seal.</p>
  <h4>Keterkaitan</h4><p>Membuktikan perlunya integrasi metrologi laboratorium dalam penyelesaian masalah lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 3: Komponen Pengecoran dan Tempa</h2></summary>
<p><strong>Catatan:</strong> Mengelola tantangan inspeksi benda cetak dan tempa dengan permukaan kasar, geometri bebas, porositas internal, serta toleransi lebih longgar.</p>
  <details>
  <summary><h3>A. Tantangan Datum dan Stabilitas Penumpuan Benda Cor Kasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada tantangan datum dan stabilitas penumpuan benda cor kasar untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan referensi pengukuran yang berulang pada permukaan cor mentah sebelum proses pemesinan pertama [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti tantangan datum dan stabilitas penumpuan benda cor kasar meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 14 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Target datum 3-2-1, garis pisah cetakan (parting line), kemiringan tarik (draft angle), kelebihan bahan mesin (machining allowance) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari meletakkan titik datum tepat di atas parting line atau bekas riser; gunakan titik tumpu pin melengkung di tiga lokasi stabil agar benda tidak bergoyang saat pemindaian awal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Casting rumah gearbox bergetar di meja CMM karena satu kaki tumpu mengenai tonjolan flash cetak; penggerindaan flash lokal sesuai gambar memulihkan keterulangan koordinat datum hingga 0,05 mm. Latihan: identifikasi tiga fitur cor yang dilarang menjadi datum utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pola pasir atau simulasi pembekuan logam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip datum Bab 2 ke komponen non-prismatik.</p>
  </details>
  <details>
  <summary><h3>B. Pemeriksaan Dimensi Bebas: Kaliper, Height Gage, dan Pemindai 3D</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada pemeriksaan dimensi bebas: kaliper, height gage, dan pemindai 3d untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih instrumen paling sesuai untuk memeriksa ketebalan dinding, sudut draft, dan distorsi bentuk global casting [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pemeriksaan dimensi bebas: kaliper, height gage, dan pemindai 3d meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 14 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peta warna deviasi (color map), best-fit alignment, datum alignment, pemindaian laser/structured light [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan alignment berbasis datum (bukan best-fit bebas) saat menilai kecukupan stock pemesinan, agar tidak menyembunyikan kekurangan bahan lokal pada area lubang baut [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pemindaian 3D blok silinder cor memakai alignment datum A-B-C menemukan dinding sisi kiri kekurangan ketebalan 1,8 mm sehingga dipastikan tidak bersih saat dibubut (non-clean-up). Latihan: bandingkan keunggulan peta warna deviasi terhadap kaliper pada permukaan lengkung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi optik kamera pemindai 3D komersial.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi verifikasi otomatis Bab 4 pada benda berukuran sedang/besar.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi Cacat Permukaan dan Uji Partikel Magnetik / Penetran</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada inspeksi cacat permukaan dan uji partikel magnetik / penetran untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi retak halus, penyusutan permukaan, dan lipatan tempa (forging lap) dengan metode uji tak merusak dasar [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti inspeksi cacat permukaan dan uji partikel magnetik / penetran meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 14 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Dye Penetrant Testing (PT), Magnetic Particle Testing (MT), waktu penetrasi (dwell time), intensitas cahaya UV [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pembersihan menyeluruh pra-uji, kendalikan waktu tunggu penetrasi sesuai suhu benda, dan verifikasi sensitivitas cairan memakai blok uji standar sebelum mengevaluasi komponen tempa kritis [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan kemudi tempa diuji MT basah fluoresens di bawah lampu UV untuk menemukan retak rambut tak kasatmata di radius leher akibat lipatan aliran logam saat penempaan panas. Latihan: sebutkan syarat material agar dapat diuji dengan metode MT.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi personel NDT Level II/III resmi.</p>
  <h4>Keterkaitan</h4><p>Menjaga keamanan komponen beban dinamis sebelum pengujian mekanik internal.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Porositas Internal dengan Radiografi atau Ultrasonik</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada deteksi porositas internal dengan radiografi atau ultrasonik untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan cacat bawah permukaan pada casting kritis tanpa memotong benda kerja [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti deteksi porositas internal dengan radiografi atau ultrasonik meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 14 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Porositas gas/penyusutan, Ultrasonic Testing (UT), radiografi sinar-X (RT), batas penerimaan kelas porositas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemotongan sampel destruktif (sectioning) hanya saat kualifikasi awal cetakan atau investigasi mendalam; gunakan RT/UT terkalibrasi untuk inspeksi penerimaan lot berkala [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Velg aluminium cor lolos uji dimensi luar namun ditemukan rongga penyusutan internal sebesar 4 mm pada area jari-jari melalui radiografi digital, memicu perbaikan sistem riser cetakan. Latihan: sebutkan dua keuntungan UT dibanding RT dari sisi keselamatan kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proteksi radiasi tingkat rekayasa nuklir/rumah sakit.</p>
  <h4>Keterkaitan</h4><p>Mendukung investigasi akar masalah pada studi kasus cacat internal Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Sampling Lot Cor dan Koordinasi dengan Proses Pemesinan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada rencana sampling lot cor dan koordinasi dengan proses pemesinan untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan hasil inspeksi foundry dan syarat stok machining menjadi satu rencana penerimaan lot terpadu [S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti rencana sampling lot cor dan koordinasi dengan proses pemesinan meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 14 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sampling ISO 2859-1:2026 untuk cacat visual vs dimensi kritis, penandaan batch leburan (melt batch) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan AQL ketat untuk cacat retak/porositas area tekan dan AQL moderat untuk cacat kosmetik permukaan luar; catat korelasi antara nomor batch tuang dan tingkat scrap di lini bubut [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Batch cor #C-402 menunjukkan lonjakan scrap 6% akibat pasir jatuh di lubang air; pelacakan nomor batch memungkinkan penahanan cepat seluruh 40 unit sisa batch sebelum dibubut. Latihan: susun prioritas tiga cacat casting dari kritis hingga minor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen tungku peleburan atau analisis biaya energi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data pemasok cor ke evaluasi kinerja vendor Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 4: Pengelasan, Struktur, dan Bejana Tekan</h2></summary>
<p><strong>Catatan:</strong> Prosedur inspeksi sambungan las dari persiapan kampuh, pemantauan selama pengelasan, uji visual dan NDT, hingga uji tekan hidrostatis.</p>
  <details>
  <summary><h3>A. Inspeksi Pra-Las: Geometri Kampuh, Keselarasan, dan Kesiapan Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada inspeksi pra-las: geometri kampuh, keselarasan, dan kesiapan material untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kesesuaian celah akar (root gap), sudut bevel, kebersihan permukaan, dan kondisi elektroda sebelum nyala busur [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti inspeksi pra-las: geometri kampuh, keselarasan, dan kesiapan material meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 15 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Weld gauge, misalignment (hi-lo), kelembapan kawat las, kesesuaian WPS (Welding Procedure Specification) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sertifikat material, kelembapan fluks/oven pengering, serta keselarasan sambungan menggunakan pengukur celah akar; tahan pengelasan jika deviasi celah melebihi rentang WPS [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja karbon tebal 12 mm memerlukan root gap 2–3 mm; penyimpangan hi-lo 3,5 mm akibat pemotongan tidak tegak lurus wajib diperbaiki sebelum pengelasan agar tidak memicu kurang penetrasi. Latihan: sebutkan dua cacat las akibat permukaan berminyak saat pengelasan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan desain tegangan struktural sambungan las.</p>
  <h4>Keterkaitan</h4><p>Mengikuti prinsip pencegahan awal serupa Bab 2 pada operasi penyambungan.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Visual Sambungan Las (VT) dan Pengukur Profil</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada pengukuran visual sambungan las (vt) dan pengukur profil untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi lebar mahkota, tinggi reinforcement, undercut, overlap, dan panjang kaki las fillet menggunakan alat khusus [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pengukuran visual sambungan las (vt) dan pengukur profil meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 15 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Fillet weld gauge, Hi-Lo gauge, tinggi leg/throat, undercut, porosity terbuka [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur setiap segmen las di lokasi awal, tengah, dan akhir (stop-start) dengan pencahayaan memadai; tandai lokasi undercut melebihi batas kode desain dengan spidol logam tahan panas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sambungan T-joint dengan syarat kaki las 8 mm menunjukkan pembacaan 6,2 mm di area tikungan sulit dijangkau, sehingga wajib dilakukan pengelasan ulang sesuai prosedur perbaikan tervalidasi. Latihan: jelaskan perbedaan antara ukuran leg dan effective throat las fillet.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pelatihan sertifikasi inspektur las resmi.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat lulus wajib sebelum berlanjut ke uji NDT bawah permukaan.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Uji Tak Merusak: Radiografi vs Ultrasonik untuk Las</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada pemilihan uji tak merusak: radiografi vs ultrasonik untuk las untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan metode deteksi cacat internal sambungan las berdasarkan ketebalan material, akses sisi, dan jenis cacat dominan [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pemilihan uji tak merusak: radiografi vs ultrasonik untuk las meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 15 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Lack of fusion, slag inclusion, retak akar, RT (sensitif rongga volumetrik) vs UT (sensitif cacat planar/retak) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Padukan RT untuk pipa tipis atau bila diperlukan rekaman citra arsip permanen, dan gunakan UT untuk pelat tebal atau sambungan T yang sulit ditembus sinar radiasi secara geometri [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pengelasan bejana tekan pelat tebal 28 mm diuji dengan UT sudut 45° dan 60° untuk menangkap indikasi kurang fusi pada dinding kampuh yang sering kali terlewat oleh RT satu arah. Latihan: sebutkan satu keunggulan dan satu kekurangan utama RT dibanding UT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis phased-array UT tingkat spesialis.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pengendalian ketidaksesuaian Bab 10 bila ditemukan indikasi melebihi batas.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian Ketidakpastian pada Uji Tekan Hidrostatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada pengendalian ketidakpastian pada uji tekan hidrostatis untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin keandalan pengukuran tekanan dan deteksi kebocoran pada verifikasi integritas bejana atau sistem perpipaan [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pengendalian ketidakpastian pada uji tekan hidrostatis meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 15 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Manometer terkalibrasi (resolusi sesuai rentang), waktu tahan (holding time), kompensasi suhu fluida uji, zona aman uji tekan [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dua pengukur tekanan terkalibrasi di titik teratas/terbawah, keluarkan seluruh udara terjebak sebelum menaikkan tekanan, dan catat tekanan awal-akhir bersama suhu air agar penurunan akibat pendinginan tidak disalahartikan sebagai bocor [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji hidrostatis tangki 2,0 MPa selama 60 menit menunjukkan penurunan 0,03 MPa akibat air hangat yang mendingin 5 °C; pencatatan suhu kontinu membuktikan integritas tangki tetap kedap tanpa kebocoran fisik. Latihan: sebutkan satu bahaya keselamatan jika udara terkompresi masih tersisa saat uji hidrostatis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan katup pengaman atau kode penuh ASME BPVC.</p>
  <h4>Keterkaitan</h4><p>Menekankan peran faktor suhu dan keselamatan serupa Bab 2 dan Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Rekam Jejak Peta Las (Weld Map) dan Kepatuhan Sertifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada rekam jejak peta las (weld map) dan kepatuhan sertifikasi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan identitas tukang las, nomor WPS, tanggal, dan hasil NDT setiap nomor sambungan ke satu peta terintegrasi [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti rekam jejak peta las (weld map) dan kepatuhan sertifikasi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 15 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Weld map, ID welder, nomor lot kawat las, indeks penelusuran laporan NDT [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri nomor unik pada setiap sambungan di gambar fabrikasi; tautkan langsung ke nomor laporan VT/RT/UT dan pastikan tidak ada sambungan yang terlewat sebelum pelepasan akhir [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Peta las rangka jembatan baja memuat 48 sambungan bernomor W-01 hingga W-48; audit cepat memastikan 100% telah terverifikasi VT dan 20% sampel acak lolos UT sesuai spesifikasi kontrak. Latihan: rancang lima kolom wajib dalam tabel register las.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengarsipan pajak proyek konstruksi.</p>
  <h4>Keterkaitan</h4><p>Memenuhi ketertelusuran teknis ISO/IEC 17025 pada Bab 1 dan Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 5: Perakitan Otomotif dan Inspeksi Inline</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan inspeksi komponen pemasok, pengukuran torsi pengencangan, uji kebocoran otomatis, dan sensor inline berkecepatan tinggi.</p>
  <details>
  <summary><h3>A. Verifikasi Perakitan Baut: Torsi, Sudut Putar, dan Gaya Jepit</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada verifikasi perakitan baut: torsi, sudut putar, dan gaya jepit untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai mengapa pengukuran torsi statis saja kadang tidak cukup untuk menjamin gaya jepit (clamp load) sambungan kritis [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti verifikasi perakitan baut: torsi, sudut putar, dan gaya jepit meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 16 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi dinamis vs torsi residual (breakaway), sudut putar (torque-to-yield), gesekan ulir, nutrunner terkendali [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengendali torsi-dan-sudut otomatis untuk sambungan keselamatan (rem/suspensi); lakukan audit torsi residual terkalibrasi secara berkala untuk memantau drift alat perakitan [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Baut kaliper rem mencapai torsi target 95 N·m tetapi gagal mengunci karena ulir tercemar serpihan cat; pemantauan jendela sudut putar langsung menghentikan stasiun perakitan sebelum cacat lolos. Latihan: sebutkan dua penyebab torsi tercapai namun gaya jepit rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derivasi rumus koefisien gesekan ulir secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan validasi sistem otomatis Bab 4 pada lingkungan produksi massal.</p>
  </details>
  <details>
  <summary><h3>B. Poka-Yoke Sensor dan Uji Tantangan Harian (Red Rabbit Test)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada poka-yoke sensor dan uji tantangan harian (red rabbit test) untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sensor kehadiran, orientasi, dan warna komponen bekerja konsisten setiap pergantian shift [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti poka-yoke sensor dan uji tantangan harian (red rabbit test) meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 16 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Poka-yoke (mistake-proofing), master defect (red rabbit), uji tantangan awal shift, lockout konveyor [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan minimal satu siklus red rabbit di setiap sensor deteksi sebelum lot pertama diproduksi; jika sensor gagal mendeteksi satu kali saja, tahan jalur dan periksa keselarasan optik atau kabel sensor [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun pemasangan O-ring memakai kamera vision yang diuji tiap pagi dengan komponen tanpa O-ring dan komponen O-ring terjepit; log kelulusan otomatis tercatat pada sistem pengawas lini. Latihan: jelaskan risiko menonaktifkan alarm sensor sementara demi mengejar target produksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman PLC atau antarmuka SCADA.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan protokol validasi kamera Bab 4 ke praktik pabrik harian.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kebocoran Otomatis: Pressure Decay vs Helium Mass Spec</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada uji kebocoran otomatis: pressure decay vs helium mass spec untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknologi uji kebocoran berdasarkan sensitivitas laju bocor yang disyaratkan dan waktu siklus lini [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti uji kebocoran otomatis: pressure decay vs helium mass spec meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 16 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju bocor (Pa·m³/s atau sccm), metode penurunan tekanan (pressure decay), uji gelembung, uji helium [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi laju bocor latar belakang memakai artefak kebocoran kalibrasi (calibrated leak standard) pada awal shift; stabilkan suhu benda sebelum memulai siklus uji penurunan tekanan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Radiator pendingin diuji pressure decay cepat (siklus 12 detik) di lini perakitan, sedangkan akumulator AC bertekanan tinggi memakai uji helium vakum untuk menangkap kebocoran mikro jauh lebih kecil. Latihan: jelaskan efek panas sisa pencucian terhadap uji pressure decay.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konstruksi pompa vakum tinggi laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjaga stabilitas deteksi cacat otomatis pada jalur produksi cepat.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan Akhir Lini (End-of-Line Test) dan Penanganan Rework</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada pemantauan akhir lini (end-of-line test) dan penanganan rework untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani unit gagal uji EOL tanpa mengacaukan urutan nomor seri (VIN/serial) maupun ketertelusuran perakitan [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pemantauan akhir lini (end-of-line test) dan penanganan rework meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 16 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>End-of-Line (EOL), status NOK, stasiun perbaikan offline, uji ulang penuh pasca perbaikan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan setiap unit NOK ke jalur samping terpisah, lakukan perbaikan di area terkendali, lalu masukkan kembali unit melewati siklus uji EOL penuh dari awal sebelum diberi status OK [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Rakitan pompa kemudi yang gagal uji kebisingan diarahkan ke sel perbaikan, diganti bantalannya, lalu wajib mengulang seluruh urutan uji EOL (torsi, kebocoran, kebisingan) hingga lulus semua tahap. Latihan: sebutkan mengapa melompati uji ulang sebagian berbahaya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas logistik distribusi kendaraan jadi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip inspeksi ulang Bab 10 dalam lini berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Audit Lapis Berjenjang (Layered Process Audit) Area Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada audit lapis berjenjang (layered process audit) area inspeksi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kedisiplinan pelaksanaan standar kerja inspeksi oleh operator, penyelia, dan manajer pabrik [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti audit lapis berjenjang (layered process audit) area inspeksi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 16 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Layered Process Audit (LPA), verifikasi acak cepat, umpan balik langsung, penutupan temuan di tempat [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun daftar periksa pendek 5–8 pertanyaan berbasis bukti fisik (mis. status kalibrasi alat, keberadaan red rabbit, pemisahan rak merah) yang diaudit harian oleh penyelia dan mingguan oleh manajer [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>LPA mingguan mengungkap bahwa kartu batas cacat visual di stasiun pengecatan sudah pudar warnanya karena paparan sinar; penggantian segera menjaga konsistensi penilaian operator antar-shift. Latihan: buat tiga pertanyaan LPA spesifik untuk stasiun pengencangan baut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit internal sistem mutu penuh tahunan di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjembatani standar laboratorium dengan disiplin lantai produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 6: Komponen Presisi Tinggi dan Alat Medis</h2></summary>
<p><strong>Catatan:</strong> Menyesuaikan rigor inspeksi, ketertelusuran dokumen, kebersihan partikel, dan analisis risiko kegagalan untuk komponen berkonsekuensi keselamatan tinggi.</p>
  <details>
  <summary><h3>A. Persyaratan Ketertelusuran Penuh dan Catatan Batch (DHR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada persyaratan ketertelusuran penuh dan catatan batch (dhr) untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pencatatan riwayat produksi dan inspeksi unit-demi-unit untuk memenuhi regulasi keselamatan produk [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti persyaratan ketertelusuran penuh dan catatan batch (dhr) meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 17 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Device History Record (DHR), Unique Device Identification (UDI), zero-defect tolerance pada fitur keselamatan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tautkan nomor lot material mentah, parameter mesin, operator, nomor sertifikat kalibrasi alat ukur, dan seluruh hasil inspeksi dimensi ke setiap batch produk tanpa celah kosong [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Implan pelat tulang titanium wajib memiliki riwayat terhubung hingga nomor panas batang titanium, hasil inspeksi CMM penuh, dan sertifikat uji pasivasi permukaan. Latihan: sebutkan satu dampak besar bila satu lembar log kalibrasi hilang saat audit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengajuan izin edar hukum badan regulasi medis.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketatnya standar dokumentasi Bab 1 dan Bab 8 ke level tertinggi.</p>
  </details>
  <details>
  <summary><h3>B. Kebersihan Permukaan, Residu Partikel, dan Inspeksi Mikroskop</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada kebersihan permukaan, residu partikel, dan inspeksi mikroskop untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bebas serpihan mikro, residu pelumas, dan cacat tepi pada komponen implan atau katup presisi [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti kebersihan permukaan, residu partikel, dan inspeksi mikroskop meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 17 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kebersihan partikel, mikroskop optik terkalibrasi, penghitungan ukuran partikel (µm), zona bebas minyak [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi mikroskop pada ruang terkendali kebersihan dengan pencahayaan terstandar; catat ukuran maksimum partikel yang ditemukan dan bandingkan terhadap batas kebersihan spesifikasi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen katup instrumen bedah diinspeksi di bawah pembesaran 40× untuk memastikan tidak ada serpihan burr sekecil 50 µm yang berpotensi lepas ke dalam jaringan pasien. Latihan: sebutkan dua sumber kontaminasi partikel pasca pencucian ultrasonik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji sterilisasi mikrobiologi atau biokompatibilitas ISO 10993.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik pembersihan Bab 2 pada skala presisi mikro.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Geometri Kecil dengan CMM Optik dan Profilometer Non-Kontak</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada verifikasi geometri kecil dengan cmm optik dan profilometer non-kontak untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur fitur mini yang rentan berubah bentuk bila disentuh ujung probe mekanis [S1][S3][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti verifikasi geometri kecil dengan cmm optik dan profilometer non-kontak meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 17 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Non-contact optical CMM, fokus koheren/interferometri, kedalaman fokus, kalibrasi piksel optik [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan kalibrasi magnifikasi dan distorsi lensa memakai pelat kisi kaca tersertifikasi sebelum pengukuran; perhatikan efek pantulan cahaya permukaan mengilap [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pin konektor mikro berdiameter 0,25 mm melentur bila disentuh probe mekanis; pemindahan ke CMM optik non-kontak menghilangkan bias defleksi dan meningkatkan keterulangan hasil secara drastis. Latihan: sebutkan satu kendala pengukuran optik pada lubang dalam yang gelap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori optika gelombang atau holografi digital.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan pemilihan teknologi sensor sesuai karakteristik benda kerja.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Risiko Kegagalan Inspeksi (PFMEA) untuk Fitur Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada analisis risiko kegagalan inspeksi (pfmea) untuk fitur kritis untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprioritaskan peningkatan kendali pengukuran pada langkah inspeksi yang berisiko paling tinggi meloloskan cacat [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti analisis risiko kegagalan inspeksi (pfmea) untuk fitur kritis meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 17 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Process FMEA (PFMEA), Severity (S), Occurrence (O), Detection (D), prioritas tindakan (AP) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau setiap kegagalan deteksi (mis. salah baca skala, alat tak terkalibrasi, lupa uji), beri skor S/O/D berbasis bukti historis, dan terapkan tindakan mitigasi otomatis pada item berisiko tinggi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kegagalan deteksi retak mikro pada komponen penyangga beban (Severity = 9), mengandalkan pengamatan mata telanjang memberi skor deteksi buruk sehingga wajib ditingkatkan ke uji NDT tervalidasi. Latihan: jelaskan mengapa peningkatan deteksi saja tidak menurunkan nilai Severity.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas FMEA desain produk secara keseluruhan.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung penentuan titik pemeriksaan utama pada Bab 1.</p>
  </details>
  <details>
  <summary><h3>E. Protokol Pengemasan Akhir dan Verifikasi Sebelum Pengiriman</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada protokol pengemasan akhir dan verifikasi sebelum pengiriman untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan dimensi, goresan, dan kontaminasi selama penyimpanan serta pengiriman produk presisi [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti protokol pengemasan akhir dan verifikasi sebelum pengiriman meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 17 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Inspeksi akhir pra-kemas (OBA), perlindungan anti-korosi/VCI, verifikasi label nomor seri, segel kemasan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kelengkapan dokumen sertifikat, kecocokan jumlah fisik terhadap daftar kemas, dan keutuhan kemasan pelindung benturan sebelum melepaskan kiriman ke area logistik [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Katup presisi baja tahan karat dibungkus plastik tertutup bebas kelembapan dengan pelindung tutup ulir setelah lulus OBA agar tidak terbentur selama pengiriman udara. Latihan: sebutkan tiga hal wajib yang diperiksa saat audit kemasan akhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi pengangkutan kargo internasional.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian studi kasus sektoral Bab 12 hingga Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Transformasi Inspeksi Pabrik Kecil ke Menengah</h2></summary>
<p><strong>Catatan:</strong> Merancang peta jalan realistis selama 6 bulan untuk meningkatkan sistem inspeksi bengkel tradisional menuju praktik terkendali dan siap audit.</p>
  <details>
  <summary><h3>A. Audit Awal (Gap Assessment) dan Pemetaan Titik Buta Mutu</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada audit awal (gap assessment) dan pemetaan titik buta mutu untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kesiapan kondisi saat ini pada aspek alat ukur, lingkungan, kompetensi, dokumentasi, dan pengambilan keputusan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti audit awal (gap assessment) dan pemetaan titik buta mutu meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 18 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Gap assessment, skor kematangan mutu, pemetaan titik buta (blind spots), prioritas cepat (quick wins) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kondisi aktual pabrik terhadap persyaratan dasar ISO/IEC 17025 dan ISO 2859-1:2026 pada lima kategori, lalu beri skor merah-kuning-hijau untuk memandu alokasi anggaran terbatas [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil audit awal bengkel 25 pekerja mengungkap tiga celah kritis: tidak ada daftar alat terkalibrasi, tiada pemisahan rak produk gagal, dan keputusan lolos/gagal hanya memakai kaliper tunggal. Latihan: urutkan tiga celah tersebut berdasarkan biaya terendah dan dampak terbesar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup restrukturisasi kepemilikan bisnis atau pinjaman modal.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh pelajaran dari Bab 1 hingga Bab 17 ke dalam satu kasus bisnis.</p>
  </details>
  <details>
  <summary><h3>B. Fase 1 (Bulan 1–2): Stabilisasi Alat, Karantina, dan Daftar Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada fase 1 (bulan 1–2): stabilisasi alat, karantina, dan daftar kalibrasi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun fondasi paling dasar agar data pengukuran di lantai bengkel mulai dapat dipercaya dan terkendali [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti fase 1 (bulan 1–2): stabilisasi alat, karantina, dan daftar kalibrasi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 18 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Inventaris alat unik, area karantina merah, instruksi kerja pra-pakai sederhana, jadwal kalibrasi bertahap [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan nomor ID permanen pada seluruh alat aktif, pisahkan alat rusak ke lemari terkunci, kirim alat rujukan utama ke laboratorium terakreditasi, dan terapkan aturan wajib tag merah untuk komponen gagal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 6 minggu pertama, pemisahan rak merah dan penghentian pemakaian kaliper aus mampu menurunkan keluhan salah kirim barang hingga separuh sebelum ada investasi mesin baru. Latihan: susun daftar 4 hasil wajib akhir Fase 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengadaan CMM bernilai miliaran rupiah di tahap awal.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan prinsip dasar Bab 2, Bab 6, dan Bab 10 secara bertahap.</p>
  </details>
  <details>
  <summary><h3>C. Fase 2 (Bulan 3–4): Ruang Kendali Suhu Sederhana dan Sampling ISO</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada fase 2 (bulan 3–4): ruang kendali suhu sederhana dan sampling iso untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk area metrologi tertutup sederhana dan menerapkan tabel sampling terdokumentasi untuk barang masuk [S1][S2][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti fase 2 (bulan 3–4): ruang kendali suhu sederhana dan sampling iso meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 18 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang metrologi mini, pemantauan suhu otomatis, tabel sampling ISO 2859-1:2026, matriks ketidakpastian awal [S1][S2][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sekat sudut bengkel yang minim getaran untuk meja granit dan alat presisi, kendalikan suhu di sekitar 20 ± 2 °C, serta latih inspektur memakai lembar kerja sampling AQL resmi [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Penyekatan ruang 3 × 4 meter dengan pendingin udara stabil dan datalogger sederhana memangkas simpangan pemuaian termal poros panjang hingga di bawah 10% toleransi. Latihan: sebutkan dua kesalahan penempatan ruang inspeksi di dekat pintu bongkar muat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembangunan gedung laboratorium baru dari nol.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 1, Bab 3, dan Bab 5 sesuai skala anggaran menengah.</p>
  </details>
  <details>
  <summary><h3>D. Fase 3 (Bulan 5–6): Studi Kasus Uji Coba, Audit Internal, dan Tinjauan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada fase 3 (bulan 5–6): studi kasus uji coba, audit internal, dan tinjauan untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pilot pada satu lini produk utama dan mengevaluasi efektivitas perubahan melalui audit internal [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti fase 3 (bulan 5–6): studi kasus uji coba, audit internal, dan tinjauan meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 18 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Proyek percontohan (pilot line), audit internal perdana, penutupan temuan, tinjauan manajemen [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu keluarga produk dengan tingkat scrap tertinggi, terapkan alur inspeksi lengkap dari barang masuk hingga rilis akhir, lalu lakukan simulasi audit mundur atas 5 lot secara acak [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi audit berhasil melacak seluruh riwayat poros #021 dalam 8 menit (sebelumnya tidak terlacak sama sekali), serta mencatat penurunan biaya scrap sebesar 30% pada lini percontohan. Latihan: buat dua indikator keberhasilan jangka panjang pasca bulan ke-6.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persiapan promosi pemasaran sertifikasi ISO ke luar negeri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh transformasi ke siklus peningkatan berkelanjutan Bab 19.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Pengembalian Investasi (ROI) Transformasi Metrologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada evaluasi pengembalian investasi (roi) transformasi metrologi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan dampak finansial terukur dari penurunan scrap, penghematan waktu eskalasi, dan retensi pelanggan [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti evaluasi pengembalian investasi (roi) transformasi metrologi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 18 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan scrap/rework, biaya kalibrasi tahunan, waktu balik modal (payback period), manfaat tak berwujud [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan total belanja perbaikan (alat, ruang mini, kalibrasi, pelatihan) terhadap penurunan kerugian bulanan dari produk cacat dan klaim pelanggan untuk menyajikan proyeksi ROI konservatif [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Total investasi Rp180 juta dalam 6 bulan menurunkan kerugian scrap dan klaim dari Rp35 juta menjadi Rp12 juta per bulan, memberikan payback period sekitar 8 bulan secara operasional. Latihan: sebutkan dua manfaat strategis selain penghematan langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan akuntansi pajak korporasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan biaya inspeksi yang diperkenalkan di Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Audit Internal, Asesmen Eksternal, dan Kesiapan Sertifikasi</h2></summary>
<p><strong>Catatan:</strong> Mempersiapkan dan menjalankan audit internal berbasis bukti untuk memastikan kepatuhan berkelanjutan terhadap ISO/IEC 17025:2017 dan ISO 2859-1:2026.</p>
  <details>
  <summary><h3>A. Perencanaan Program Audit Internal Berbasis Risiko</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada perencanaan program audit internal berbasis risiko untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan cakupan, jadwal, dan auditor independen untuk mengevaluasi proses bengkel maupun laboratorium [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti perencanaan program audit internal berbasis risiko meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 19 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jadwal audit tahunan, independensi auditor, audit vertikal (telusur sampel) vs horizontal (per klausul) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan proses yang memiliki perubahan alat baru, tingkat NCR tinggi, atau riwayat skor En kurang baik; pastikan auditor tidak mengaudit pekerjaannya sendiri [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Laboratorium menjadwalkan audit internal dua kali setahun dengan fokus lebih intens pada klausul ketidakpastian (7.6) dan laporan kesesuaian (7.8) karena keduanya paling sering memicu temuan eksternal. Latihan: susun jadwal ringkas audit setengah hari untuk 3 klausul.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit keuangan atau pajak perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pengendalian ketidakberpihakan dari Bab 1 dan Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Audit Vertikal (Witness Audit) dari Sampel ke Sertifikat</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada teknik audit vertikal (witness audit) dari sampel ke sertifikat untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak satu benda kerja nyata secara menyeluruh untuk memverifikasi konsistensi prosedur di lapangan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti teknik audit vertikal (witness audit) dari sampel ke sertifikat meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 19 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Witness audit, penelusuran bukti objektif (objective evidence), wawancara teknisi, cek silang catatan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil satu laporan akhir secara acak, lalu periksa ke belakang: kartu lot, kondisi suhu hari itu, status kalibrasi alat saat dipakai, catatan kompetensi teknisi, dan aturan keputusan yang diterapkan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Audit vertikal pada laporan poros menemukan nomor seri mikrometer di lembar kerja tidak cocok dengan daftar kalibrasi aktif — temuan penting yang tidak akan tampak jika hanya membaca prosedur tertulis. Latihan: sebutkan tiga bukti objektif yang wajib diminta saat witness audit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik investigasi kriminal atau forensik hukum.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan ketertelusuran dokumen Bab 1 dan Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Temuan Audit: Mayor, Minor, dan Observasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada klasifikasi temuan audit: mayor, minor, dan observasi untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tingkat keparahan penyimpangan secara proporsional agar fokus perbaikan tetap tepat sasaran [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti klasifikasi temuan audit: mayor, minor, dan observasi meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 19 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidaksesuaian mayor (dampak sistemik/keabsahan hasil), minor (terisolasi), observasi/peluang perbaikan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasikan penyimpangan yang langsung merusak validitas hasil uji (mis. memakai alat kedaluwarsa untuk rilis) sebagai mayor, sedangkan kesalahan administrasi tunggal yang tidak mengubah angka sebagai minor [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan diterbitkan tanpa pernyataan ketidakpastian pada klaim kesesuaian kritis digolongkan temuan mayor, sedangkan salah ketik tanggal tinjauan dokumen tanpa dampak operasional digolongkan minor. Latihan: tentukan kategori untuk ruang lab yang lupa mencatat RH selama 1 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses sengketa formal dengan lembaga akreditasi.</p>
  <h4>Keterkaitan</h4><p>Menyediakan dasar prioritas tindakan korektif (CAPA) pada subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>D. Penutupan Temuan Audit dan Verifikasi Efektivitas CAPA</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada penutupan temuan audit dan verifikasi efektivitas capa untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap temuan diselesaikan sampai ke akar masalah dan tidak kambuh pada siklus berikutnya [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti penutupan temuan audit dan verifikasi efektivitas capa meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 19 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi (perbaikan instan) vs tindakan korektif (pencegahan kambuh), bukti penutupan objektif, tenggat waktu [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menutup temuan hanya dengan janji tertulis; wajibkan bukti implementasi nyata (foto, revisi instruksi kerja, log 30 hari berjalan) serta tanda tangan verifikasi auditor [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Temuan minor tentang kabel sensor suhu terjepit ditutup dengan perbaikan pemasangan, penggantian klip permanen, serta rekam log 2 minggu berturut-turut tanpa putus data. Latihan: bedakan koreksi dan tindakan korektif pada kasus lupa cek nol mikrometer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas denda komersial akibat gagal audit pelanggan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat siklus perbaikan yang telah dimulai di Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Tinjauan Manajemen (Management Review) Berbasis Data Mutu</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada tinjauan manajemen (management review) berbasis data mutu untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan ringkasan kinerja metrologi kepada pimpinan agar keputusan sumber daya didukung bukti nyata [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti tinjauan manajemen (management review) berbasis data mutu meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 19 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Input klausul 8.9 ISO/IEC 17025, tren NCR, hasil PT/ILC, kebutuhan investasi alat, rencana peningkatan tahun depan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkum dalam satu halaman dasbor: jumlah uji, rasio tepat waktu, status kalibrasi, hasil skor En, status temuan audit, dan usulan anggaran alat baru beserta risiko jika ditunda [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tinjauan manajemen tahunan menyetujui penambahan meja granit kedua dan pelatihan ISO 2859-1:2026 berdasarkan bukti meningkatnya antrean eskalasi lab sebesar 40% dalam setahun. Latihan: susun tiga agenda wajib tinjauan manajemen laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rapat dewan direksi keuangan perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus tata kelola sistem mutu dari atas ke bawah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Digitalisasi Metrologi, Otomasi Data, dan Peta Jalan Praktik</h2></summary>
<p><strong>Catatan:</strong> Mengarahkan pembaca pada langkah modernisasi pengumpulan data inspeksi yang praktis, aman, dan berkelanjutan untuk ekosistem manufaktur masa depan.</p>
  <details>
  <summary><h3>A. Akuisisi Data Digital Langsung dari Alat Ukur (Zero Paper)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab A pada akuisisi data digital langsung dari alat ukur (zero paper) untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghapus kesalahan salin manual dengan menghubungkan mikrometer, kaliper, dan indikator langsung ke lembar kerja digital [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti akuisisi data digital langsung dari alat ukur (zero paper) meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 20 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka nirkabel/USB HID, integritas pencatatan waktu nyata, pemetaan kolom otomatis, verifikasi kunci batas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji koneksi transmisi 20 pembacaan berurutan terhadap angka layar alat fisik sebelum memakai sistem digital di jalur produksi; sediakan prosedur cadangan kertas bila jaringan terputus [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan transmisi nirkabel dari 4 mikrometer lantai bengkel ke formulir digital memangkas waktu rekam hingga 60% dan meniadakan salah ketik desimal pada pencatatan diameter poros. Latihan: sebutkan satu risiko bila dua alat mengirim data ke sel spreadsheet yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengembangan driver perangkat keras tingkat rendah.</p>
  <h4>Keterkaitan</h4><p>Mengatasi risiko salah ketik manual yang diidentifikasi di Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Dasbor Kinerja Inspeksi Real-Time dan Peringatan Dini</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab B pada dasbor kinerja inspeksi real-time dan peringatan dini untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah arsip hasil inspeksi menjadi peringatan tren dini sebelum proses benar-benar keluar batas toleransi [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti dasbor kinerja inspeksi real-time dan peringatan dini meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 20 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Dasbor tren SPC ringan, peringatan batas peringatan (warning limit), visualisasi status lot, pemantauan kapasitas eskalasi [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan maksimal lima metrik yang langsung memicu tindakan (tren mendekati batas, lot tertahan, alat mendekati jadwal kalibrasi, antrean lab, dan status SCAR) agar dasbor tetap mudah dibaca [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Peringatan otomatis saat 4 pembacaan beruntun naik mendekati batas atas toleransi memungkinkan operator mengoreksi kompensasi keausan pahat sebelum menghasilkan satu pun unit gagal. Latihan: pilih tiga metrik paling penting untuk layar pengawas shift pagi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan arsitektur gudang data cloud skala besar.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan prinsip pemantauan tren Bab 9 ke lantai bengkel.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Keamanan, Cadangan, dan Integritas Arsip Digital</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab C pada manajemen keamanan, cadangan, dan integritas arsip digital untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi rekaman inspeksi dan sertifikat kalibrasi elektronik dari kehilangan, korupsi, atau perubahan tanpa izin [S1].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti manajemen keamanan, cadangan, dan integritas arsip digital meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 20 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kontrol akses berbasis peran (RBAC), backup 3-2-1, arsip PDF/A baca-saja, log jejak audit (audit trail) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hak akses terpisah (teknisi hanya menambah/membaca, supervisor menyetujui, admin mengelola sistem), lakukan pencadangan otomatis harian ke lokasi terpisah, dan uji pemulihan berkas setiap semester [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Insiden serangan ransomware pada server bengkel tidak melumpuhkan bukti mutu karena seluruh sertifikat kalibrasi dan laporan lot dicadangkan terenkripsi di penyimpanan terpisah yang diuji pulih rutin. Latihan: jelaskan makna praktis aturan backup 3-2-1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji penetrasi keamanan siber tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Memenuhi persyaratan pengendalian rekaman elektronik ISO/IEC 17025 Bab 6 dan Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Pemanfaatan Kecerdasan Buatan Terkendali untuk Analisis Cacat</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab D pada pemanfaatan kecerdasan buatan terkendali untuk analisis cacat untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai peluang dan batas aman penggunaan model visual AI untuk membantu penyortiran cacat permukaan di lini inspeksi [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti pemanfaatan kecerdasan buatan terkendali untuk analisis cacat meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 20 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Model klasifikasi citra, dataset berlabel emas, pemantauan drift model, keputusan akhir manusia (human-in-the-loop) [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perlakukan model AI sebagai instrumen inspeksi yang wajib divalidasi dengan golden sample dan challenge test rutin persis seperti kamera konvensional; wajibkan eskalasi ke manusia untuk prediksi berkeyakinan rendah [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Model pendeteksi goresan logam bekerja akurat pada baja cerah tetapi mengalami peningkatan false alarm saat pemasok mengganti oli pelindung yang lebih mengilap; pemantauan confusion matrix harian segera menangkap perubahan tersebut. Latihan: sebutkan dua alasan mengapa AI tidak boleh dirilis tanpa pengujian ulang pasca pembaruan perangkat lunak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelatihan jaringan saraf dalam atau arsitektur GPU.</p>
  <h4>Keterkaitan</h4><p>Memperluas prinsip validasi sistem otomatis Bab 4 dan Bab 16.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Pembelajaran Lanjutan dan Checklist Kesiapan Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab E pada peta jalan pembelajaran lanjutan dan checklist kesiapan mandiri untuk menjembatani keputusan bengkel dan verifikasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan panduan penutup praktis bagi pembaca untuk menerapkan ilmu dari buku ke bengkel atau laboratorium masing-masing [S1][S2][S3][S4].</p>
  <h4>Poin bahasan</h4><p>Cakupan inti peta jalan pembelajaran lanjutan dan checklist kesiapan mandiri meliputi prinsip penerapan, parameter pengendalian teknis, kriteria penerimaan berbasis standar, dan verifikasi bukti lapangan pada Bab 20 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa 10 poin kesiapan, urutan pengembangan kompetensi lanjutan, sintesis standar rujukan aktif [S1][S2][S3][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan checklist 10 poin mulai dari inventaris alat, kendali lingkungan, sampling ISO 2859-1:2026, anggaran GUM, hingga audit internal sebagai tolok ukur kuartalan perbaikan mutu organisasi [S1][S2][S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Tim mutu menggunakan halaman akhir sebagai kartu evaluasi kuartalan untuk merencanakan peningkatan dari inspeksi reaktif menuju metrologi pencegahan berbasis bukti terkalibrasi. Latihan: tentukan tiga tindakan konkret pertama yang akan diterapkan di tempat kerja minggu depan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang uraian teori terperinci dari buku sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan perjalanan buku 30 sekaligus mengarahkan pembaca kembali ke fondasi Buku 28 dan Buku 29 bila diperlukan.</p>
  </details>
</details>
