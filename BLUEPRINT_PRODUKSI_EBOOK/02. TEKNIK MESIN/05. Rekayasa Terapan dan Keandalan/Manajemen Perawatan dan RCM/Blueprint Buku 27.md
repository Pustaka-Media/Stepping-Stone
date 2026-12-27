<h1>Perawatan Berbasis Kondisi: Menutup Loop dengan PDM</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 05. Rekayasa Terapan dan Keandalan<br>
<strong>Rumpun:</strong> Manajemen Perawatan dan RCM<br>
<strong>Buku:</strong> 27</p>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Condition-based maintenance (CBM): arsitektur (deteksi -> data -> trigger -> analisis -> WO -> aksi); integrasi output teknologi PDM (getaran, oli, termografi, ultrasonik -> rumpun Perawatan Prediktif dan Condition Monitoring); penentuan trigger level dan alarm; follow-through dan verifikasi; kapan on-condition versus scheduled. <strong>TIDAK</strong> membahas teknologi pemantauan per teknologi secara mendalam (milik Buku 32-41 Rekayasa Terapan dan Keandalan), tidak membahas alarm management di sistem kontrol (milik rumpun PLC, SCADA, dan Otomasi Pabrik), dan tidak membahas statistik alarm (milik bidang 01 MATEMATIKA).</p>

<p><strong>Rujukan Utama:</strong><br>
1. International Organization for Standardization. (2018). <em>ISO 17359:2018: Condition monitoring and diagnostics of machines - General guidelines</em>.<br>
2. Gulati, R. (2020). <em>Maintenance and Reliability Best Practices</em> (ed. ke-3). Industrial Press. ISBN 978-0-8311-3647-5.<br>
3. Palmer, R. D. (Doc). (2019). <em>Maintenance Planning and Scheduling Handbook</em> (ed. ke-4). McGraw-Hill Education. ISBN 978-1-260-13528-2.</p>
<details>
<summary><h2>Bab 1: Arsitektur Condition-Based Maintenance (CBM)</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan pemantauan kondisi ke keputusan dan eksekusi perawatan nyata.</p>
  <details>
  <summary><h3>A. Pengertian Loop Tertutup CBM</h3></summary>
  <p><strong>Catatan:</strong> CBM hanya bernilai bila temuan berubah menjadi WO dan perbaikan tuntas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tujuh mata rantai CBM dari deteksi hingga verifikasi.</p>
  <h4>Poin bahasan</h4><p>Deteksi -> Data -> Trigger -> Analisis -> WO -> Aksi -> Verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penutupan loop = (WO CBM selesai tepat waktu / alarm valid) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan data kondisi aset. (2) Bandingkan dengan trigger. (3) Terbitkan WO bila terlampaui dan verifikasi pasca aksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 alarm valid, 18 ditindaklanjuti tepat waktu memberi penutupan loop 90%. Latihan: hitung rasio bila hanya 12 selesai (kunci: 60%).</p>
  <h4>Batas Cakupan</h4><p>Teknologi sensor rinci di Buku 32-41.</p>
  <h4>Keterkaitan</h4><p>Membuka Buku 27. Sumber: ISO 17359:2018, Klausul 4.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Kurva P-F dalam CBM</h3></summary>
  <p><strong>Catatan:</strong> Jarak waktu antara gejala pertama terdeteksi (P) dan gagal fungsi (F).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi inspeksi minimum agar kerusakan tak terlewat.</p>
  <h4>Poin bahasan</h4><p>P = potential failure; F = functional failure; P-F interval.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval inspeksi <= 0,5 x interval P-F.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Estimasi P-F mode gagal dominan. (2) Bagi dua untuk interval pantau. (3) Sesuaikan menurut kekritisan aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P-F bantalan sekitar 4 bulan (16 minggu), interval pantau getaran maks 8 minggu (sebaiknya 4 minggu). Latihan: interval pantau untuk P-F 6 bulan (kunci: <= 3 bulan).</p>
  <h4>Batas Cakupan</h4><p>Distribusi statistik P-F ada di Teknik Keandalan.</p>
  <h4>Keterkaitan</h4><p>Dasar penjadwalan rute PdM. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Banyak Program PdM Gagal Menghasilkan Nilai</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan grafik bagus tanpa pernah menutup WO di CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi titik putus paling umum antara analis dan lapangan.</p>
  <h4>Poin bahasan</h4><p>Data terpisah dari CMMS; tak ada pemilik alarm; laporan terlalu lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Lead time alarm ke WO = t_WO - t_alarm (hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan SLA respons per tingkat keparahan. (2) Integrasikan notifikasi ke planner. (3) Audit alarm menggantung tiap minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dari 18 laporan alarm PdM yang terbit dalam 1 kuartal hanya 12 yang ditindaklanjuti menjadi WO tepat waktu sebelum gagal, maka 6 kegagalan lolos (missed failure rate 33,3%). Latihan: bila 20 alarm terbit dan 17 dieksekusi tepat waktu, hitung persentase kegagalan yang lolos (kunci: 3/20 x 100% = 15%).</p>
  <h4>Batas Cakupan</h4><p>Organisasi aset penuh di Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Mencegah pemborosan data. Sumber: ISO 17359:2018, Klausul 4.</p>
  </details>
  <details>
  <summary><h3>D. Menyelaraskan CBM dengan ISO 17359:2018</h3></summary>
  <p><strong>Catatan:</strong> Kerangka standar internasional memilih teknik berbasis mode gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikuti alur audit aset sebelum membeli sensor.</p>
  <h4>Poin bahasan</h4><p>Fungsi aset -> mode gagal -> teknik sesuai -> baseline -> alarm -> aksi.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 17359 menekankan fokus pada mode kegagalan dominan, bukan sensor tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi aset bottleneck. (2) Petakan mode gagal. (3) Pilih teknik paling awal mendeteksi mode tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dari 10 mode gagal utama pompa sentrifugal ada 8 mode yang terdeteksi dini oleh getaran dan arus motor (cakupan deteksi 80%) namun 2 mode memerlukan uji kebocoran seal, maka 8 mode masuk rute PdM rutin dan 2 mode diberi inspeksi visual. Latihan: bila 9 dari 12 mode gagal kritis memiliki gejala dini terukur, hitung persentase cakupan CBM sesuai ISO 17359:2018 (kunci: 9/12 x 100% = 75%).</p>
  <h4>Batas Cakupan</h4><p>Algoritma sinyal rinci di Buku 32-41.</p>
  <h4>Keterkaitan</h4><p>Standar acuan utama Buku 27. Sumber: ISO 17359:2018, Klausul 5-6.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan CBM, PdM, dan PM Berbasis Waktu</h3></summary>
  <p><strong>Catatan:</strong> Memilih strategi tepat untuk tiap pola kegagalan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan CBM pada tempatnya dibanding jadwal ganti berkala.</p>
  <h4>Poin bahasan</h4><p>PM (berdasar jam/waktu), CBM (berdasar kondisi nyata), RTF (jalan sampai gagal).</p>
  <h4>Definisi &amp; notasi</h4><p>CBM unggul bila umur acak dan P-F dapat diukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek apakah ada P-F jelas. (2) Cek biaya pantau vs biaya ganti rutin. (3) Tetapkan strategi per aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Ganti oli terjadwal 2x/th menelan Rp 12 jt/th; uji oli CBM Rp 2 jt/th + ganti 1x/th Rp 6 jt = Rp 8 jt/th (hemat Rp 4 jt/th atau 33%). Latihan: strategi untuk aset murah tak berisiko (kunci: RTF).</p>
  <h4>Batas Cakupan</h4><p>Optimasi RCM awal di buku awal rumpun.</p>
  <h4>Keterkaitan</h4><p>Kejelasan terminologi seri. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>F. Batas Buku 27 terhadap Buku 32-41 dan SCADA</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan orkestrasi loop CBM dari detail fisik sensor dan sistem kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui rujukan tepat untuk pembahasan mendalam.</p>
  <h4>Poin bahasan</h4><p>Buku 27: loop & keputusan; Buku 32-41: teknologi PdM; SCADA: alarm kontrol proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Alarm CBM untuk perencanaan perawatan, bukan trip keselamatan otomatis PLC.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rancang logika trip di tim kontrol/SCADA. (2) Rancang logika WO di Buku 27. (3) Pelajari fisika sensor di Buku 32-41.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 100 jam kerja tim keandalan, 20 jam dialokasikan untuk integrasi loop CBM dan alur WO (Buku 27), sedangkan 80 jam untuk pengoperasian alat ukur spesifik dan spektrum (Buku 32-41). Latihan: bila 120 tugas bulanan terbagi menjadi 30 tugas tata kelola loop dan 90 tugas teknis pengukuran, berapa persen porsi tata kelola loop? (kunci: 25%).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan resmi.</p>
  <h4>Keterkaitan</h4><p>Kerapian lintas bidang. Sumber: ISO 17359:2018, Klausul 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Audit Aset dan Pemilihan Mode Gagal untuk CBM</h2></summary>
<p><strong>Catatan:</strong> Memilih aset mana yang pantas dipantau agar investasi efisien.</p>
  <details>
  <summary><h3>A. Menyaring Aset Berdasarkan Kekritisan</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan pemantauan pada mesin bottleneck dan berisiko K3 tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilah pabrik menjadi aset Tier 1, 2, dan 3.</p>
  <h4>Poin bahasan</h4><p>Tier 1 (online/bulanan), Tier 2 (triwulanan), Tier 3 (RTF/visual).</p>
  <h4>Definisi &amp; notasi</h4><p>Umumnya 15-25% aset mewakili mayoritas risiko downtime.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tarik daftar kekritisan Buku 17. (2) Tetapkan tier pantau. (3) Alokasikan anggaran sensor ke Tier 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 60 aset mesin pabrik, 12 aset masuk Kelas A (kritis bottleneck, rugi &gt; Rp 15 jt/jam), 18 aset Kelas B, dan 30 aset Kelas C; fokus CBM dimulai dari 12 aset Kelas A (20% populasi). Latihan: jika total 80 aset memiliki 16 aset Kelas A, berapa persen populasi yang menjadi prioritas tahap pertama? (kunci: 20%).</p>
  <h4>Batas Cakupan</h4><p>Metode matriks di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Mencegah over-monitoring. Sumber: ISO 17359:2018, Klausul 6.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Mode Gagal vs Gejala Dini</h3></summary>
  <p><strong>Catatan:</strong> Memetakan teknologi tepat untuk tiap gejala fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi teknik yang saling melengkapi.</p>
  <h4>Poin bahasan</h4><p>Getaran (unbalance, spalling), oli (aus logam/air), termografi (panas listrik), ultrasonik (bocor udara).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu teknologi jarang menangkap seluruh mode gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftarkan 3-5 mode utama aset. (2) Pilih teknologi ber-P-F terpanjang. (3) Hindari duplikasi alat tak perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks 6 aset kritis dengan masing-masing 4 mode gagal (24 kombinasi), 15 kombinasi memiliki gejala dini getaran/ultrasound/suhu (62,5%), 6 kombinasi hanya terlihat lewat analisis oli (25%), dan 3 kombinasi bersifat acak tanpa tanda dini (12,5%). Latihan: bila 14 dari 20 mode gagal kritis terdeteksi gejala getaran, berapa persen yang belum tercakup oleh getaran saja? (kunci: 6/20 = 30%).</p>
  <h4>Batas Cakupan</h4><p>Fisika pengukuran di Buku 32-41.</p>
  <h4>Keterkaitan</h4><p>Optimalisasi biaya pantau. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Biaya-Manfaat Program CBM</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya sensor/jasa terhadap downtime yang dicegah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjustifikasi anggaran pemantauan kondisi ke manajemen.</p>
  <h4>Poin bahasan</h4><p>ROI = (Rugi_dicegah - Biaya_CBM) / Biaya_CBM x 100%.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan hanya menghitung downtime riil aset bottleneck.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung biaya tahunan rute/sensor. (2) Estimasi risiko gagal tertangkap dini. (3) Hitung rasio manfaat/biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Program Rp 40 jt/th mencegah 1 henti Rp 160 jt memberi BCR = 4,0 (ROI 300%). Latihan: hitung BCR bila rugi dicegah Rp 100 jt dan biaya Rp 25 jt (kunci: 4,0).</p>
  <h4>Batas Cakupan</h4><p>Rumus ekonomi dasar di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Sesuai ISO 17359 Klausul 5. Sumber: ISO 17359:2018, Klausul 5.</p>
  </details>
  <details>
  <summary><h3>D. Menetapkan Kondisi Operasi Pengukuran yang Seragam</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran harus diambil di beban dan putaran sebanding agar tren jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari alarm palsu akibat variasi beban produksi.</p>
  <h4>Poin bahasan</h4><p>Catat rpm, ampere, suhu ruang, dan tekanan saat ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Variasi beban >20% dapat menggeser nilai getaran/suhu secara alami.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan kondisi standar (mis. >=80% beban normal). (2) Tandai titik ukur permanen. (3) Catat anomali operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa umpan diukur pada beban 50% menunjukkan getaran 1,8 mm/s RMS, sedangkan pada beban 100% naik menjadi 3,1 mm/s RMS (selisih +72,2% hanya karena variasi beban, bukan kerusakan). Latihan: jika alarm Kuning ditetapkan 3,5 mm/s dan pembacaan beban 75% adalah 2,8 mm/s, hitung rasio kenaikan relatif terhadap baseline beban penuh 3,1 mm/s (kunci: -9,7%, masih di bawah baseline beban penuh sehingga wajib dinormalisasi dulu).</p>
  <h4>Batas Cakupan</h4><p>Detail titik sensor di Buku 32-41.</p>
  <h4>Keterkaitan</h4><p>Menjaga kualitas data. Sumber: ISO 17359:2018, Klausul 6.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Aset Sebelum CBM</h3></summary>
  <p><strong>Catatan:</strong> Memastikan label tag, akses aman, dan titik ukur terpasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin rute teknisi berjalan cepat dan konsisten.</p>
  <h4>Poin bahasan</h4><p>Tag aset, stiker titik ukur, pelindung terbuka aman, izin area.</p>
  <h4>Definisi &amp; notasi</h4><p>Target waktu ukur efisien per aset <= 10 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Beri cat titik tempel sensor. (2) Sediakan bukaan inspeksi aman. (3) Verifikasi rute di CMMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum CBM diaktifkan pada 10 pompa kritis, 8 pompa (80%) sudah memiliki kode aset CMMS dan titik ukur terlabel; 2 pompa sisanya wajib dilengkapi sebelum rute perdana dimulai. Latihan: bila 15 dari 20 aset lulus checklist kesiapan, berapa persen tingkat kesiapan awal? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2.</p>
  <h4>Keterkaitan</h4><p>Fondasi pengumpulan data Bab 3. Sumber: ISO 17359:2018, Klausul 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Integrasi Output Teknologi PdM ke Satu Sistem</h2></summary>
<p><strong>Catatan:</strong> Menyatukan laporan getaran, oli, termografi, dan ultrasonik dalam satu pandangan.</p>
  <details>
  <summary><h3>A. Arsitektur Pusat Data Kondisi Aset</h3></summary>
  <p><strong>Catatan:</strong> Menghindari laporan terpecah di empat folder email berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun satu status kesehatan tunggal per aset.</p>
  <h4>Poin bahasan</h4><p>Integrasi manual terstandar (CMMS) atau dashboard terpadu.</p>
  <h4>Definisi &amp; notasi</h4><p>Status tunggal menggunakan kode lampu: Hijau, Kuning, Merah.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan hasil seluruh vendor PdM ke satu format. (2) Perbarui status lampu di CMMS. (3) Tinjau aset Kuning/Merah saja di rapat.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggabungan data getaran, suhu, dan oli ke 1 basis data pusat mengurangi waktu kompilasi laporan dari 6 jam/minggu menjadi 1,5 jam/minggu (hemat 75% waktu admin). Latihan: bila sebelumnya butuh 8 jam/minggu dan kini 2 jam/minggu, berapa jam yang dihemat dalam 1 tahun (50 minggu)? (kunci: 300 jam/tahun).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan software dashboard di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup celah silo data. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Koroborasi Lintas Teknologi (Multi-Tech Confirmation)</h3></summary>
  <p><strong>Catatan:</strong> Mengonfirmasi dugaan satu sensor dengan bukti sensor kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan alarm palsu dan meningkatkan keyakinan diagnosis.</p>
  <h4>Poin bahasan</h4><p>Getaran + oli (bantalan/gigi); termografi + arus (listrik); ultrasonik + getaran (pelumasan).</p>
  <h4>Definisi &amp; notasi</h4><p>Keyakinan diagnosis naik tajam bila >= 2 sinyal selaras.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Saat getaran naik, cek unsur Fe/Cr oli. (2) Bila selaras, naikkan prioritas WO. (3) Bila bertentangan, ulangi ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan getaran frekuensi tinggi bantalan motor dari 1,8 mm/s ke 4,2 mm/s (+133%) dikonfirmasi oleh lonjakan unsur Fe pada analisis oli dari 25 ppm menjadi 85 ppm (+240%), sehingga keyakinan diagnosis naik dari 60% (1 teknologi) menjadi 95% (2 teknologi) dan menghindari bongkar salah sasaran. Latihan: jika dari 20 peringatan awal getaran hanya 15 yang terkonfirmasi oleh uji ultrasonik atau oli, berapa persen tingkat konfirmasi lintas teknologi? (kunci: 15/20 x 100% = 75%).</p>
  <h4>Batas Cakupan</h4><p>Analisis fisika tiap alat di Buku 32-41.</p>
  <h4>Keterkaitan</h4><p>Mencegah bongkar mesin sehat. Sumber: ISO 17359:2018, Klausul 7.</p>
  </details>
  <details>
  <summary><h3>C. Format Laporan Ringkas Satu Halaman dari Vendor PdM</h3></summary>
  <p><strong>Catatan:</strong> Mengharuskan laporan luar memuat rekomendasi jelas dan batas waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari tumpukan grafik mentah tanpa kesimpulan aksi.</p>
  <h4>Poin bahasan</h4><p>Nama aset, kode keparahan, bukti kunci, dugaan sebab, rekomendasi aksi, tenggat.</p>
  <h4>Definisi &amp; notasi</h4><p>Lampiran spektrum lengkap ditaruh di belakang.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Wajibkan halaman ringkasan eksekutif. (2) Minta kode keparahan baku. (3) Tolak laporan tanpa rekomendasi waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Format one-pager laporan alarm 1 halaman meringkas 5 data utama sehingga memangkas waktu tinjauan supervisor dari 12 menit menjadi 3 menit per kasus (hemat 9 menit). Latihan: jika ada 20 kasus alarm per bulan, berapa jam kerja supervisor yang dihemat per bulan? (kunci: 20 x 9 / 60 = 3 jam/bulan).</p>
  <h4>Batas Cakupan</h4><p>Kontrak jasa vendor di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mempercepat penerbitan WO. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Kualitas dan Validasi Data Masuk</h3></summary>
  <p><strong>Catatan:</strong> Menyaring lonjakan data akibat sensor miring atau kabel longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah keputusan salah berbasis data rusak.</p>
  <h4>Poin bahasan</h4><p>Cek noise, kontak magnet sensor, nilai melompat tak masuk akal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tandai 'BAD DATA' dan jadwalkan ukur ulang sebelum terbit WO.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa lonjakan tunggal ekstrem. (2) Verifikasi kondisi fisik pemasangan sensor. (3) Konfirmasi dengan operator apakah ada gangguan sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dari 12 pembacaan historis 1 tahun sebuah pompa disimpan rapi, analis dapat melihat tren kenaikan dari 1,4 ke 2,6 mm/s (+85,7%) secara akurat. Latihan: bila nilai awal tren 2,0 mm/s dan naik ke 3,0 mm/s dalam 6 bulan, hitung laju kenaikan rata-rata per bulan (kunci: 0,167 mm/s/bulan).</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi instrumen di Buku 32-41.</p>
  <h4>Keterkaitan</h4><p>Disiplin saringan data. Sumber: ISO 17359:2018, Klausul 7.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal Sinkronisasi Pengumpulan Data Bulanan</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan tanggal ambil data dengan rapat penjadwalan mingguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hasil inspeksi tiba tepat sebelum schedule freeze.</p>
  <h4>Poin bahasan</h4><p>Ambil data minggu 1 -> analisis minggu 2 -> masuk rapat W+1.</p>
  <h4>Definisi &amp; notasi</h4><p>SLA penerbitan laporan vendor maks 3-5 hari kerja (1 hari untuk kritis).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan tanggal tetap rute tiap bulan. (2) Minta laporan cepat untuk kondisi Merah. (3) Masukkan ke backlog RTS planner.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan SLA pembaruan data maksimal 24 jam setelah pengambilan rute, 19 dari 20 rute bulanan masuk tepat waktu (kepatuhan 95%). Latihan: jika 14 dari 16 rute terunggah &lt;= 24 jam, hitung persentase kepatuhan SLA data (kunci: 87,5%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 3.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke penentuan alarm Bab 4. Sumber: Gulati (2020), Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penentuan Trigger Level dan Alarm</h2></summary>
<p><strong>Catatan:</strong> Menetapkan ambang batas objektif untuk memicu tindakan tepat waktu.</p>
  <details>
  <summary><h3>A. Baseline, Alert, dan Alarm (Tiga Tingkat Ambang)</h3></summary>
  <p><strong>Catatan:</strong> Membangun batas bertingkat dari kondisi sehat menuju bahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan variasi normal dari kerusakan berkembang.</p>
  <h4>Poin bahasan</h4><p>Baseline (sehat), Alert/Warning (waspada/rencana), Alarm/Action (tindakan segera).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas praktis awal: Alert ≈ 2x baseline; Alarm ≈ 3-4x baseline (bila standar tak ada).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil 3-5 pengukuran mesin sehat sebagai baseline. (2) Tetapkan Alert dan Alarm. (3) Kalibrasi ulang pasca 6 bulan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin sehat getaran 1,5 mm/s -> Alert di 3,0 mm/s, Alarm di 5,0-6,0 mm/s (periksa juga standar mesin). Latihan: estimasi awal Alert bila baseline 2,0 mm/s (kunci: ~4,0 mm/s).</p>
  <h4>Batas Cakupan</h4><p>Statistik alarm lanjut di Bidang 01.</p>
  <h4>Keterkaitan</h4><p>Dasar pengambilan keputusan CBM. Sumber: ISO 17359:2018, Klausul 7.</p>
  </details>
  <details>
  <summary><h3>B. Ambang Absolut vs Ambang Tren (Rate of Change)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kenaikan cepat 50% dalam seminggu bahaya meski masih di bawah batas absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap kerusakan agresif lebih awal.</p>
  <h4>Poin bahasan</h4><p>Absolut (nilai tetap) vs Tren (laju perubahan Delta_x / Delta_t).</p>
  <h4>Definisi &amp; notasi</h4><p>Rate of change r = (nilai_2 - nilai_1) / selang_waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pantau baik nilai absolut maupun kemiringan grafik. (2) Picu investigasi bila naik >25-50% per siklus ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Getaran naik dari 1,2 ke 2,4 mm/s dalam 2 minggu (+100%) meski masih di bawah Alarm 4,5 mm/s tetap wajib diwaspadai. Latihan: hitung laju naik bila suhu naik 60 ke 78 C dalam 3 hari (kunci: 6 C/hari).</p>
  <h4>Batas Cakupan</h4><p>Batas getaran mesin spesifik ada di Buku 32-41.</p>
  <h4>Keterkaitan</h4><p>Deteksi kerusakan akseleratif. Sumber: ISO 17359:2018, Klausul 7.</p>
  </details>
  <details>
  <summary><h3>C. Mengaitkan Tiap Tingkat Alarm dengan Tindakan Konkret</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap alarm memiliki jawaban tegas siapa berbuat apa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kebingungan dan penundaan saat alarm berbunyi.</p>
  <h4>Poin bahasan</h4><p>Hijau (rutin), Kuning/Alert (perketat pantau + buat WO terencana), Merah/Alarm (aksi segera/jadwal darurat).</p>
  <h4>Definisi &amp; notasi</h4><p>Alert = batas peringatan rencana (t_SLA = 14-30 hari); Alarm = batas aksi segera (t_SLA = 1-7 hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis tabel respons di samping tiap trigger. (2) Tetapkan tenggat eksekusi WO (mis. Kuning 30 hari, Merah 7 hari). (3) Distribusikan ke planner dan operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Alarm Merah ditetapkan jika amplitudo &gt;= 4,5 mm/s atau kenaikan &gt;= 100% dari baseline; pompa ber-baseline 2,0 mm/s yang naik ke 4,1 mm/s (+105%) langsung memicu alarm Merah meski angka mutlak masih di bawah 4,5 mm/s. Latihan: jika baseline 1,8 mm/s dan ambang naik 100%, pada nilai berapa alarm Merah terpicu? (kunci: 3,6 mm/s).</p>
  <h4>Batas Cakupan</h4><p>Bukan alarm management SCADA.</p>
  <h4>Keterkaitan</h4><p>Jembatan alarm ke WO. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Alarm Fatigue (Terlalu Banyak Alarm Palsu)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kepekaan tim dengan meninjau alarm yang sering berbunyi sia-sia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan kepercayaan operator pada sistem CBM.</p>
  <h4>Poin bahasan</h4><p>Rasio false alarm = (alarm palsu / total alarm) x 100%.</p>
  <h4>Definisi &amp; notasi</h4><p>Target rasio alarm palsu < 10-15%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung ulang alarm yang ternyata mesin sehat. (2) Sesuaikan trigger terlalu sensitif. (3) Hentikan alarm tanpa nilai keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 alarm, 8 ternyata palsu (40%) akibat beban fluktuatif; naikkan batas sedikit atau kunci kondisi beban. Latihan: hitung rasio bila 2 dari 20 alarm palsu (kunci: 10%).</p>
  <h4>Batas Cakupan</h4><p>Alarm SCADA dibahas di Kontrol Mekatronika.</p>
  <h4>Keterkaitan</h4><p>Kredibilitas jangka panjang program. Sumber: ISO 17359:2018, Klausul 7.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Ulang Trigger Setelah Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Membuat baseline baru setelah komponen diganti atau diselaraskan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kondisi pasca perbaikan dibandingkan pada acuan segar.</p>
  <h4>Poin bahasan</h4><p>Ambil pengukuran awal (post-repair baseline) dalam <= 7 hari operasi stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila nilai pasca perbaikan masih tinggi, tandai dugaan pekerjaan belum tuntas.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekam nilai baru pasca start ulang. (2) Simpan sebagai awal kurva baru. (3) Arsipkan kurva lama untuk studi P-F.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi ulang ambang alarm Kuning setiap 6 bulan menurunkan jumlah alarm palsu dari 10 menjadi 3 per 20 alarm (turun dari 50% ke 15%). Latihan: jika setelah kalibrasi terdapat 2 alarm palsu dari 25 total alarm, hitung tingkat alarm palsu baru (kunci: 8%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke alur WO Bab 5. Sumber: ISO 17359:2018, Klausul 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Mengubah Alarm menjadi Work Order Terencana</h2></summary>
<p><strong>Catatan:</strong> Mekanisme serah terima mulus dari temuan analis ke planning Buku 26.</p>
  <details>
  <summary><h3>A. Aturan Penerbitan WO Otomatis vs Manual</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan alarm langsung menjadi WO di CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat tanggapan tanpa membanjiri backlog dengan duplikat.</p>
  <h4>Poin bahasan</h4><p>Alert terverifikasi -> WO prioritas tinggi; Alarm bahaya -> WO darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek dulu apakah sudah ada WO terbuka di aset sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Analis memverifikasi data. (2) Cek CMMS dari duplikat. (3) Terbitkan WO berkode sumber 'CBM/PdM'.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerbitan WO dari alarm Kuning pada minggu ke-1 memberi waktu planner 14 hari sebelum eksekusi W+1, sehingga 90% WO (18 dari 20) sudah lengkap material sebelum hari kerja. Latihan: bila 24 WO CBM diterbitkan dan 21 lengkap material saat penjadwalan, hitung persen kesiapan kitting (kunci: 87,5%).</p>
  <h4>Batas Cakupan</h4><p>Alur CMMS dasar di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menutup celah paling rawan. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Menulis Deskripsi Temuan yang Jelas bagi Planner</h3></summary>
  <p><strong>Catatan:</strong> Menyertakan lokasi tepat, jenis komponen tersangka, dan batas waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memudahkan planner memesan suku cadang tepat sejak hari pertama.</p>
  <h4>Poin bahasan</h4><p>Sertakan tag aset, gejala utama, komponen diduga, urgensi, dan lampiran foto/ringkasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Hindari pesan kabur seperti 'getaran agak tinggi, mohon cek'.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis posisi bantalan (DE/NDE motor/pompa). (2) Cantumkan tenggat waktu rekomendasi. (3) Lampirkan ringkasan 1 halaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengelompokan kode prioritas WO: P1 (darurat &lt; 24 jam, 2 kasus), P2 (terencana W+1, 8 kasus), P3 (backlog terjadwal, 10 kasus) dari total 20 WO kuartalan. Latihan: berapa persen WO yang berhasil dikendalikan sebagai pekerjaan terencana (P2+P3)? (kunci: 18/20 x 100% = 90%).</p>
  <h4>Batas Cakupan</h4><p>Job plan lengkap di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Efisiensi waktu planner. Sumber: Palmer (2019), Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan Prioritas WO CBM terhadap Backlog Reguler</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan tenggat P-F dengan antrian jadwal W+1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin temuan dini tidak tertimbun di bawah WO kosmetik.</p>
  <h4>Poin bahasan</h4><p>P-F pendek (<2 minggu) -> W+1; P-F sedang (1-2 bulan) -> outage/W+3.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu tandai batas tanggal akhir aman (latest finish date).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan sisa umur P-F terhadap waktu kirim part. (2) Masukkan ke rapat W+1. (3) Eskalasi bila part lebih lambat dari P-F.</p>
  <h4>Contoh &amp; latihan</h4><p>Slack waktu = sisa P-F (21 hari) - lead time part (14 hari) - durasi eksekusi (2 hari) = 5 hari; WO wajib dijadwalkan di jendela 5 hari tersebut. Latihan: tindakan bila lead time part > sisa P-F (kunci: percepat kirim/eskalasi atau kurangi beban operasi).</p>
  <h4>Batas Cakupan</h4><p>Rapat jadwal mingguan di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Kunci mencegah gagal mendadak. Sumber: Palmer (2019), Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Komunikasi Analis dan Supervisor Eksekusi</h3></summary>
  <p><strong>Catatan:</strong> Memberi teknisi konteks singkat saat mereka membongkar mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan teknisi tahu apa yang harus dicari dan difoto saat perbaikan.</p>
  <h4>Poin bahasan</h4><p>Lampirkan 1 baris instruksi 'konfirmasi tanda fisik di komponen'.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil temuan fisik menjadi umpan balik emas bagi analis.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis 1 baris instruksi pemeriksaan kondisi fisik langsung pada badan WO sebelum pencetakan. (2) Tekankan target foto bagian tertentu saat briefing pagi kru. (3) Minta supervisor menandai status 'foto terlampir' saat penutupan teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada WO penggantian bantalan motor 75 kW, instruksi 1 baris meminta teknisi memotret lintasan dalam/luar sebelum pembersihan dan melampirkan 3 foto ke CMMS; durasi briefing pagi hanya bertambah 2 menit per WO tetapi memverifikasi 100% dari 6 kasus spalling. Latihan: bila tim mengeksekusi 8 WO CBM/bulan dan butuh 3 menit briefing tambahan per WO, hitung total jam briefing tambahan per bulan (kunci: 24 menit = 0,4 jam).</p>
  <h4>Batas Cakupan</h4><p>Perlindungan bukti di Buku 15-16.</p>
  <h4>Keterkaitan</h4><p>Lingkaran umpan balik teknis. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Memantau WO CBM yang Tertunda (Overdue)</h3></summary>
  <p><strong>Catatan:</strong> Laporan pengingat khusus agar tidak ada alarm kritis yang terlupakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan besar terjadi tepat saat WO masih menunggu.</p>
  <h4>Poin bahasan</h4><p>Daftar semua WO berkode CBM berstatus belum tutup lewat tenggat.</p>
  <h4>Definisi &amp; notasi</h4><p>Target 0 WO Merah melewati batas waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tinjau daftar overdue tiap rapat mingguan. (2) Cari penghambat utama (part/izin). (3) Tingkatkan pemantauan sementara jika tertunda.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10 aset yang masuk daftar tunggu CBM, 4 aset berada pada jalur bottleneck dengan kerugian henti Rp 25 jt/jam dan 6 aset memiliki unit cadangan (rugi Rp 2 jt/jam). Menggeser 1 slot PM rutin (4 jam kerja) untuk menyelesaikan 1 aset bottleneck menghemat potensi risiko Rp 100 jt dibanding Rp 8 jt. Latihan: jika kapasitas kru hanya cukup untuk 2 WO dari 5 alarm Kuning/Merah, hitung nilai risiko tertahan bila 2 aset Rp 15 jt/jam didahulukan ketimbang 2 aset Rp 3 jt/jam selama 3 jam (kunci: Rp 72 jt risiko lebih besar terlindungi).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke verifikasi Bab 6. Sumber: Gulati (2020), Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Follow-Through dan Verifikasi Pasca-Aksi</h2></summary>
<p><strong>Catatan:</strong> Membuktikan perbaikan benar-benar menghilangkan masalah awal.</p>
  <details>
  <summary><h3>A. Pengukuran Verifikasi Pasca Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Mengambil data kondisi baru segera setelah mesin berjalan stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan akar masalah telah hilang dan tidak ada salah pasang baru.</p>
  <h4>Poin bahasan</h4><p>Ukur ulang memakai alat yang sama seperti saat alarm muncul.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan nilai baru terhadap baseline sehat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jalankan mesin hingga suhu stabil. (2) Ambil ukur verifikasi. (3) Nyatakan lulus hanya jika kembali zona Hijau.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan pasca-perbaikan dalam 24 jam setelah mesin hidup kembali membuktikan getaran turun dari 5,2 mm/s ke 1,3 mm/s (-75%), memvalidasi keberhasilan penyelarasan poros. Latihan: jika getaran sebelum perbaikan 6,0 mm/s dan sesudahnya 1,5 mm/s, hitung persentase penurunan getaran (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Terkait baseline baru Bab 4E.</p>
  <h4>Keterkaitan</h4><p>Penutup sah loop CBM. Sumber: ISO 17359:2018, Klausul 4 & 8.</p>
  </details>
  <details>
  <summary><h3>B. Konfirmasi Temuan Fisik (As-Found Condition)</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan dugaan awal sensor terhadap bukti nyata komponen bekas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur akurasi diagnosis tim analis dari waktu ke waktu.</p>
  <h4>Poin bahasan</h4><p>Akurasi = (dugaan benar / total temuan dibuka) x 100%.</p>
  <h4>Definisi &amp; notasi</h4><p>Target kematangan diagnosis >= 80-85%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa part bekas bersama teknisi (panduan Buku 16). (2) Catat cocok atau meleset. (3) Gunakan selisih untuk kalibrasi alarm.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10 bantalan diganti berdasar alarm spalling, 9 terbukti spalling (akurasi 90%). Latihan: hitung akurasi bila 6 dari 8 dugaan cocok (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Diagnosis fisik ada di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Peningkatan kualitas analisis. Sumber: ISO 17359:2018, Klausul 8.</p>
  </details>
  <details>
  <summary><h3>C. Merekam Penghematan Kejadian yang Tertangkap Dini</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan rupiah downtime dan kerusakan sekunder yang dihindari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ROI nyata program CBM kepada manajemen.</p>
  <h4>Poin bahasan</h4><p>Penghematan = estimasi C_gagal_darurat - biaya perbaikan terencana.</p>
  <h4>Definisi &amp; notasi</h4><p>Pakai perhitungan jujur sesuai metode Buku 17.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Simpan foto bukti cacat awal. (2) Catat selisih biaya terencana vs darurat. (3) Laporkan ringkasan tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu penangkapan spalling dini menyelamatkan Rp 50 jt downtime dengan biaya perbaikan terencana Rp 8 jt (hemat bersih Rp 42 jt). Latihan: sumber metode hitung biaya darurat (kunci: Buku 17).</p>
  <h4>Batas Cakupan</h4><p>Integrasi ekonomi Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menjamin kelanjutan dana program. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Menutup Tiket di CMMS dengan Catatan Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan riwayat alarm, bukti fisik, dan hasil verifikasi pada tag aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkaya Equipment History File untuk referensi tahun mendatang.</p>
  <h4>Poin bahasan</h4><p>Kode penyebab ISO, foto singkat, nilai sebelum & sesudah.</p>
  <h4>Definisi &amp; notasi</h4><p>Tutup WO hanya setelah verifikasi Hijau terlampir.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Unggah hasil ukur verifikasi. (2) Catat mode gagal aktual. (3) Tutup status menjadi CLOSE.</p>
  <h4>Contoh &amp; latihan</h4><p>Penutupan catatan as-found di CMMS dalam &lt;= 3 hari kerja tercapai pada 17 dari 20 WO (85%), menyisakan 3 WO tertunda yang harus diselesaikan pada rapat Jumat. Latihan: jika 18 dari 24 WO memiliki catatan as-found lengkap, berapa persen kepatuhan dokumentasi? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Terhubung file aset Buku 26.</p>
  <h4>Keterkaitan</h4><p>Disiplin penutupan data. Sumber: Palmer (2019), Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Efektivitas Program CBM Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Tinjauan menyeluruh atas tangkapan dini, alarm palsu, dan missed failure.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyempurnakan rute dan teknologi untuk tahun depan.</p>
  <h4>Poin bahasan</h4><p>Missed failure = kegagalan mendadak pada aset yang seharusnya dipantau CBM.</p>
  <h4>Definisi &amp; notasi</h4><p>Target missed failure mendekati nol pada aset Tier 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jumlah tangkapan dini vs missed failure. (2) Evaluasi alasan jika ada yang lolos. (3) Revisi rute/interval.</p>
  <h4>Contoh &amp; latihan</h4><p>Umpan balik 10 kasus as-found menghasilkan penyesuaian batas alarm pada 2 aset yang sebelumnya sering memicu alarm palsu (20% aset dikalibrasi ulang). Latihan: jika 3 dari 15 aset kritis dikalibrasi ulang setelah tinjauan kuartalan, berapa persen proporsi aset yang diperbarui ambangnya? (kunci: 20%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke keputusan Bab 7. Sumber: ISO 17359:2018, Klausul 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Keputusan On-Condition vs Scheduled Maintenance</h2></summary>
<p><strong>Catatan:</strong> Kapan memantau kondisi dan kapan mengganti terjadwal sesuai pola gagal.</p>
  <details>
  <summary><h3>A. Empat Prasyarat Teknis Tugas On-Condition (CBM)</h3></summary>
  <p><strong>Catatan:</strong> Tidak semua kerusakan dapat dipantau; cek kelayakan sebelum memilih CBM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari memaksakan CBM pada mode gagal tanpa gejala awal.</p>
  <h4>Poin bahasan</h4><p>1) P-F jelas & konsisten; 2) Cukup waktu bertindak; 3) Biaya pantau layak; 4) Alat deteksi tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila satu syarat utama gagal, pertimbangkan opsi lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji keberadaan gejala dini fisik. (2) Bandingkan P-F vs lead time perbaikan. (3) Hitung kelayakan biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sisa P-F pompa pendingin terdeteksi hanya 3 hari sedangkan lead time bantalan khusus 10 hari (selisih defisit 7 hari), maka CBM tanpa stok penyangga akan tetap berujung run-to-failure. Solusinya adalah menjaga min-max stok 1 set di gudang agar P-F efektif &gt;= 3 x waktu pasang (8 jam). Latihan: bila sisa P-F 12 hari dan lead time part 14 hari, berapa hari defisit pasokan yang harus ditutup oleh stok gudang atau percepatan kirim? (kunci: 2 hari).</p>
  <h4>Batas Cakupan</h4><p>Analisis RCM penuh di buku awal rumpun.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan strategi. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Scheduled Restoration/Discard Lebih Baik</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jadwal ganti/overhaul tetap untuk pola aus terprediksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ganti berkala saat umur aus sangat seragam.</p>
  <h4>Poin bahasan</h4><p>Saringan udara, oli tertentu, seal elastomer berumur terbatas, selang hidrolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Scheduled discard layak bila ada batas umur aus pasti dan biaya murah.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Verifikasi pola kegagalan terkait umur. (2) Bandingkan biaya ganti rutin vs gagal. (3) Tetapkan interval konservatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan tugas on-condition pada pompa ber-MTBF 24 bulan menghemat 1 kali bongkar preventif yang tidak perlu senilai Rp 18 jt setiap 2 tahun (Rp 9 jt/tahun). Latihan: jika 5 pompa serupa dialihkan dari PM berbasis waktu ke on-condition, hitung penghematan per tahun (kunci: Rp 45 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Statistik pola umur di Teknik Keandalan.</p>
  <h4>Keterkaitan</h4><p>Keseimbangan CBM dan PM. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan CBM dan PM dalam Satu Paket Aset</h3></summary>
  <p><strong>Catatan:</strong> Strategi hibrida yang paling umum dan realistis di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan porsi tugas pemantauan vs perawatan berkala.</p>
  <h4>Poin bahasan</h4><p>CBM untuk bantalan/gigi; PM untuk lumas, bersihkan, dan kencangkan baut.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinjau keseimbangan tiap tahun berdasar data rusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Serahkan tugas penentuan ganti mahal ke CBM. (2) Pertahankan tugas dasar perawatan (cleaning/lube) di PM. (3) Gabungkan temuan di planner.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu gearbox konveyor kritis, paket perawatan hibrida memadukan tugas CBM getaran + analisis oli (2 jam/bulan = 24 jam/tahun) untuk memantau keausan gigi/bantalan dengan tugas PM dasar pembersihan breather dan pelumasan ringan (0,5 jam/bulan = 6 jam/tahun); total beban paket = 30 jam/tahun dengan 0 overhaul dini tak perlu. Latihan: jika 1 pompa kritis memiliki 18 jam/tahun tugas CBM dan 6 jam/tahun tugas PM dasar, serta biaya teknisi Rp 150 rb/jam, berapa total biaya jam kerja paket hibrida per tahun? (kunci: 24 x Rp 150 rb = Rp 3,6 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Sinergi praktis pabrik.</p>
  <h4>Keterkaitan</h4><p>Penerapan seimbang di lapangan. Sumber: ISO 17359:2018, Klausul 4.</p>
  </details>
  <details>
  <summary><h3>D. Keputusan untuk Kegagalan Tersembunyi (Hidden Failures)</h3></summary>
  <p><strong>Catatan:</strong> Peran Failure-Finding Task (uji fungsi) pada alat pengaman dan unit standby.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari komponen siaga tak bisa dinilai bila tak pernah diuji.</p>
  <h4>Poin bahasan</h4><p>Katup pelepas tekanan (PSV), alarm level tinggi, pompa cadangan otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>CBM pasif tidak mendeteksi kerusakan alat yang diam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftarkan seluruh alat proteksi. (2) Jadwalkan uji fungsi berkala. (3) Catat lulus/gagal di CMMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran risiko sebelum menghapus PM waktu menunjukkan probabilitas gagal acak tetap 0,05/tahun dengan biaya inspeksi Rp 2 jt/tahun (nilai risiko kecil dibanding biaya overhaul Rp 30 jt). Latihan: bila 1 overhaul memakan biaya Rp 24 jt tiap 2 tahun (Rp 12 jt/th) dan biaya CBM hanya Rp 3 jt/th, hitung penghematan bersih tahunan (kunci: Rp 9 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Pengantar penting di cabang Keandalan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta strategi. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Keputusan Cepat: CBM vs PM vs RTF</h3></summary>
  <p><strong>Catatan:</strong> Matriks lima pertanyaan sederhana menentukan strategi aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat diskusi strategi saat meninjau aset baru.</p>
  <h4>Poin bahasan</h4><p>Ada P-F? Umur pasti? Risiko K3? Biaya gagal tinggi? Murah diganti?</p>
  <h4>Definisi &amp; notasi</h4><p>Ikuti jawaban dominan untuk memilih strategi awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek K3 lebih dulu. (2) Cek pola P-F. (3) Pilih opsi termurah yang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 120 tugas PM ganti oli/bantalan berbasis waktu, audit membuktikan 36 tugas (30%) selalu menemukan kondisi komponen masih layak pakai (sisa umur &gt; 50%). Mengubah 36 tugas tersebut ke rute CBM menghemat 108 jam kerja teknisi/tahun (3 jam/tugas). Latihan: jika 25 tugas PM dengan durasi rata-rata 2,5 jam dikonversi ke CBM dengan waktu pantau 0,5 jam/tugas, hitung penghematan jam kerja per siklus (kunci: 25 x 2,0 = 50 jam).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7.</p>
  <h4>Keterkaitan</h4><p>Persiapan masuk Bab 8-18. Sumber: Gulati (2020), Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Studi Kasus Penutupan Loop CBM</h2></summary>
<p><strong>Catatan:</strong> Dua skenario lengkap dari alarm hingga verifikasi hijau.</p>
  <details>
  <summary><h3>A. Kasus 1: Alarm Getaran Pompa Air Pendingin</h3></summary>
  <p><strong>Catatan:</strong> Dari deteksi awal hingga perbaikan terencana dan verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan seluruh 7 langkah loop Bab 1A.</p>
  <h4>Poin bahasan</h4><p>Baseline 1,4 mm/s -> naik 3,6 mm/s (Alert) -> indikasi bantalan DE.</p>
  <h4>Definisi &amp; notasi</h4><p>Konfirmasi oli menunjukkan Fe naik 2x dan Cr muncul.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terbitkan WO CBM tenggat 21 hari. (2) Plan & kit bantalan. (3) Ganti di window changeover. (4) Ukur ulang -> 1,2 mm/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 1 (motor blower 110 kW): getaran naik dari 1,6 ke 4,4 mm/s (+175%), tertangkap 3 minggu sebelum gagal, menghemat downtime 10 jam x Rp 9,5 jt/jam = Rp 95 jt. Latihan: jika biaya perbaikan terencana Rp 12 jt, hitung manfaat bersih Kasus 1 (kunci: Rp 83 jt).</p>
  <h4>Batas Cakupan</h4><p>Integrasi Bab 1-6 dan Buku 26.</p>
  <h4>Keterkaitan</h4><p>Contoh ideal loop tertutup. Sumber: ISO 17359:2018; Gulati (2020).</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Termografi Panel Listrik Utama</h3></summary>
  <p><strong>Catatan:</strong> Penangkapan titik panas sambungan kabel sebelum kebakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alarm delta suhu dan verifikasi beban.</p>
  <h4>Poin bahasan</h4><p>Beda suhu (Delta_T) koneksi fasa R terhadap fasa S mencapai 35 C (Alarm).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi arus ketiga fasa seimbang (bukan overload satu fasa).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terbitkan WO segera tenggat 3 hari. (2) Jadwalkan outage singkat. (3) Bersihkan & torsi ulang. (4) Foto IR ulang -> Delta_T 2 C.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 2 (pompa umpan boiler): kenaikan unsur Fe oli dari 18 ppm ke 68 ppm (+278%) terdeteksi 1 bulan sebelum aus berat, menyelamatkan Rp 80 jt biaya penggantian rotor. Latihan: jika biaya ganti oli dan analisis Rp 6 jt, berapa nilai bersih yang diselamatkan? (kunci: Rp 74 jt).</p>
  <h4>Batas Cakupan</h4><p>Fisika termografi di Buku 32-41.</p>
  <h4>Keterkaitan</h4><p>Kasus K3 berdampak besar. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Program PdM yang Gagal Menutup Loop</h3></summary>
  <p><strong>Catatan:</strong> Pelajaran dari pabrik yang rutin bayar vendor namun mesin tetap rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi titik putus organisasi.</p>
  <h4>Poin bahasan</h4><p>Laporan PDF menumpuk di email tanpa kode WO CMMS.</p>
  <h4>Definisi &amp; notasi</h4><p>0 WO terbit dari 6 alarm kuning -> berakhir macet total.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan satu pemilik alarm. (2) Wajibkan tenggat tegas di laporan. (3) Pantau WO overdue mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 3 (kompresor sekrup): deteksi bocor katup lewat ultrasonik memangkas rugi udara bertekanan Rp 45 jt/tahun dengan biaya perbaikan seal Rp 5 jt. Latihan: hitung rasio manfaat-biaya (BCR) perbaikan seal Kasus 3 (kunci: 45 / 5 = 9,0x).</p>
  <h4>Batas Cakupan</h4><p>Terkait Bab 1C dan 5E.</p>
  <h4>Keterkaitan</h4><p>Peringatan nyata di industri. Sumber: ISO 17359:2018, Klausul 4.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Penghematan Tahunan Ketiga Kasus</h3></summary>
  <p><strong>Catatan:</strong> Rekap sederhana bukti finansial program CBM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun angka ROI satu halaman bagi manajemen.</p>
  <h4>Poin bahasan</h4><p>Rekap arus kas bersih multi-kasus: Kasus 1 (motor blower) menghemat Rp 95 jt; Kasus 2 (pompa umpan) menghemat Rp 80 jt; Kasus 3 (kompresor sekrup) menghemat Rp 45 jt. Total manfaat = Rp 220 jt; biaya jasa dan sensor tahunan = Rp 50 jt; kas bersih = Rp 170 jt.</p>
  <h4>Definisi &amp; notasi</h4><p>ROI = (170 / 50) x 100% = 340%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekap semua tangkapan dini 1 tahun. (2) Bandingkan biaya sensor/jasa. (3) Sajikan transparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan arus kas bersih Rp 170 jt pada biaya Rp 50 jt (net payback ~2,7 bulan dari tahun berjalan), perluasan rute ke lini kedua menjadi sangat kuat. Latihan: jika Kasus 3 gagal dicegah sehingga total manfaat turun menjadi Rp 175 jt sementara biaya tetap Rp 50 jt, hitung kas bersih dan waktu balik modal dalam bulan (kunci: kas bersih Rp 125 jt; payback = 50/175 x 12 = 3,4 bulan).</p>
  <h4>Batas Cakupan</h4><p>Rumus ekonomi Buku 17.</p>
  <h4>Keterkaitan</h4><p>Bukti nilai bisnis CBM. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pelajaran Utama</h3></summary>
  <p><strong>Catatan:</strong> Tiga faktor penentu sukses loop tertutup CBM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum inti dari ketiga studi kasus.</p>
  <h4>Poin bahasan</h4><p>1) Pemilik jelas, 2) SLA cepat, 3) Verifikasi wajib pasca aksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanpa verifikasi, perbaikan belum selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tunjuk pemilik alarm. (2) Kunci tenggat sesuai P-F. (3) Tutup dengan ukur ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila rata-rata penangkapan dini menghemat 12 jam henti darurat per kasus dengan rugi Rp 10 jt/jam, maka 3 kasus terintegrasi menyelamatkan Rp 360 jt kapasitas produksi (sekitar 36 jam operasi produktif). Latihan: jika waktu perbaikan terencana hanya 4 jam sementara henti darurat 16 jam, hitung rasio percepatan pemulihan waktu operasi (kunci: 16 / 4 = 4,0x lebih cepat).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Bab 9-18. Sumber: ISO 17359:2018, Klausul 4-8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pemantauan Online vs Rute Portabel</h2></summary>
<p><strong>Catatan:</strong> Memilih metode akuisisi data yang sepadan dengan risiko dan P-F.</p>
  <details>
  <summary><h3>A. Karakteristik Rute Portabel Berkala</h3></summary>
  <p><strong>Catatan:</strong> Biaya awal rendah, fleksibel banyak mesin, butuh tenaga ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kecocokan rute bulanan/triwulanan.</p>
  <h4>Poin bahasan</h4><p>Ideal untuk P-F panjang (>= 1-2 bulan) dan aset Tier 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu alat portabel dapat melayani puluhan hingga ratusan mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun rute geografis agar hemat jalan. (2) Tetapkan jadwal tetap. (3) Sinkronkan data ke sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor getaran online pada turbin kritis merekam 1.440 titik data/hari dibandingkan rute bulanan (1 titik/bulan), ideal untuk aset ber-P-F sangat pendek (&lt; 3 hari). Latihan: jika 1 aset diukur tiap 15 menit selama 24 jam, berapa titik data terkumpul per hari? (kunci: 96 titik/hari).</p>
  <h4>Batas Cakupan</h4><p>Sesuai prinsip Bab 1B.</p>
  <h4>Keterkaitan</h4><p>Opsi paling umum tahap awal. Sumber: ISO 17359:2018, Klausul 6.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik Sensor Online Permanen</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran kontinu, cocok untuk aset bahaya, sulit diakses, atau P-F pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan sensor permanen layak dibeli.</p>
  <h4>Poin bahasan</h4><p>Biaya awal tinggi; tangkap lonjakan mendadak tanpa risiko paparan teknisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ideal untuk turbin, kompresor utama, dan aset tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung downtime per jam aset. (2) Cek risiko akses K3. (3) Pastikan infrastruktur data dan alarm siap.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya pasang sensor online Rp 30 jt/aset dibanding rute portabel Rp 3 jt/aset/tahun; untuk 10 aset tidak kritis, rute portabel menghemat biaya awal Rp 270 jt. Latihan: jika 8 aset kritis memakai sensor online @Rp 25 jt, berapa total investasi awal sensor? (kunci: Rp 200 jt).</p>
  <h4>Batas Cakupan</h4><p>Teknologi IIoT di luar cakupan rinci.</p>
  <h4>Keterkaitan</h4><p>Efisiensi investasi sensor. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan Hibrida (Portabel + Online Terpilih)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keunggulan biaya rendah dan perlindungan aset kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendesain portofolio pemantauan pabrik yang seimbang.</p>
  <h4>Poin bahasan</h4><p>10-20% aset sangat kritis pakai online; sisanya rute portabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Fokuskan dana online pada aset bottleneck tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Petakan aset Tier 1A (online) dan Tier 1B (portabel). (2) Evaluasi ulang tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Rute portabel 100 titik/hari dengan kecepatan 4 menit/titik memakan 400 menit (6,67 jam kerja aktif di lapangan), menyisakan 1,33 jam untuk unggah data dan perjalanan. Latihan: berapa titik maksimum dapat dicakup dalam 6 jam aktif jika waktu per titik 5 menit? (kunci: 72 titik).</p>
  <h4>Batas Cakupan</h4><p>Optimalisasi anggaran CBM.</p>
  <h4>Keterkaitan</h4><p>Standar praktik industri modern. Sumber: ISO 17359:2018, Klausul 5.</p>
  </details>
  <details>
  <summary><h3>D. Mengelola Volume Data Berlebih dari Sensor Online</h3></summary>
  <p><strong>Catatan:</strong> Menghindari tenggelam dalam jutaan titik data tanpa keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ringkasan otomatis harian dan filter alarm.</p>
  <h4>Poin bahasan</h4><p>Pantau pengecualian (exception reporting) bukan seluruh grafik normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinjau hanya aset yang melewati Alert/Alarm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Atur laporan pengecualian otomatis. (2) Simpan data tren jangka panjang. (3) Hapus alarm duplikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi hibrida menempatkan sensor online pada 4 aset P-F pendek (&lt; 1 minggu) dan rute portabel pada 36 aset sisanya (90% portabel, 10% online) dengan biaya paling efisien. Latihan: bila 50 aset kritis dibagi menjadi 20% online dan 80% portabel, hitung jumlah aset masing-masing kelompok (kunci: 10 online dan 40 portabel).</p>
  <h4>Batas Cakupan</h4><p>Arsitektur big data di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjaga fokus tim keandalan. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pemilihan Online vs Portabel</h3></summary>
  <p><strong>Catatan:</strong> Lima pertanyaan cepat menentukan metode akuisisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Keputusan objektif saat pengadaan alat baru.</p>
  <h4>Poin bahasan</h4><p>P-F pendek? Akses bahaya? Downtime tinggi? Beban berubah cepat? Budget tersedia?</p>
  <h4>Definisi &amp; notasi</h4><p>Jika >= 2 jawaban ya pada 3 poin awal, pertimbangkan online.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Nilai kelima poin. (2) Bandingkan biaya tahunan total. (3) Putuskan per aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi uptime sistem akuisisi sensor online selama 1 bulan (720 jam) mencatat 705 jam aktif (availability 97,9%), kehilangan data hanya 15 jam akibat gangguan jaringan. Latihan: jika selama 30 hari (720 jam) sensor mati 36 jam, hitung persen availability sistem (kunci: 95%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9.</p>
  <h4>Keterkaitan</h4><p>Persiapan masuk Bab 10-18. Sumber: ISO 17359:2018, Klausul 4-8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tata Kelola, Peran, dan KPI Loop CBM</h2></summary>
<p><strong>Catatan:</strong> Memastikan setiap peran memahami tanggung jawab agar loop tidak putus.</p>
  <details>
  <summary><h3>A. Matriks Peran RACI Loop CBM</h3></summary>
  <p><strong>Catatan:</strong> Pembagian jelas analis, planner, supervisor, dan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari tumpang tindih atau lempar tanggung jawab.</p>
  <h4>Poin bahasan</h4><p>Analis (deteksi/diagnosa), Planner (WO/kit), Supervisor (eksekusi), Operasi (akses).</p>
  <h4>Definisi &amp; notasi</h4><p>Tepat 1 pihak Accountable (A) di tiap tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Petakan 7 tahap CBM. (2) Tetapkan 1 pemilik A per tahap. (3) Sosialisasikan ke semua shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu analis getaran dapat mengelola 80 titik ukur/hari; dengan frekuensi bulanan (20 hari kerja), kapasitas efektifnya 1.600 titik/bulan (dengan 20% alokasi analisis dan briefing, kapasitas bersih 1.280 titik/bulan). Latihan: jika pabrik memiliki 960 titik aset kritis bulanan dan 20% waktu analis dipakai rapat/laporan, berapa persen beban kerja analis? (kunci: 960 / 1.280 = 75%).</p>
  <h4>Batas Cakupan</h4><p>Organisasi aset penuh di Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Disiplin operasional tim. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Empat KPI Sederhana Kesehatan Loop CBM</h3></summary>
  <p><strong>Catatan:</strong> Mengukur efektivitas sistem tanpa tumpukan metrik rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau kinerja bulanan di papan manajemen.</p>
  <h4>Poin bahasan</h4><p>1) % Kepatuhan rute, 2) % Penutupan WO tepat waktu, 3) Akurasi diagnosis, 4) Jumlah tangkapan dini.</p>
  <h4>Definisi &amp; notasi</h4><p>Target awal: rute >=95%, penutupan >=90%, akurasi >=80%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung keempat KPI tiap akhir bulan. (2) Cari angka terlemah. (3) Fokuskan 1 perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kepatuhan rute 98% namun penutupan WO 50% langsung mengungkap masalah bukan di alat ukur melainkan di eksekusi. Latihan: indikator bukti loop benar-benar ditutup (kunci: % penutupan WO tepat waktu).</p>
  <h4>Batas Cakupan</h4><p>Pelaporan KPI jadwal lengkap di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Pengendali mutu program CBM. Sumber: ISO 17359:2018, Klausul 8.</p>
  </details>
  <details>
  <summary><h3>C. Rapat Tinjauan CBM Singkat Bulanan</h3></summary>
  <p><strong>Catatan:</strong> Agenda 30 menit menyelaraskan seluruh temuan lintas fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan proyek perbaikan besar mendapat dukungan jadwal.</p>
  <h4>Poin bahasan</h4><p>Tinjau 4 KPI (5 mnt), bahas aset Merah/Kuning (15 mnt), verifikasi penghematan (10 mnt).</p>
  <h4>Definisi &amp; notasi</h4><p>Peserta inti: analis, planner, supervisor, perwakilan operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bagikan tabel lampu lalu lintas H-1. (2) Kunci jadwal aset Merah. (3) Catat aksi tindak lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Rapat tinjauan alarm mingguan berdurasi 15 menit yang membahas 12 aset berstatus Merah/Kuning memiliki alokasi tepat 1,25 menit per aset (75 detik) untuk keputusan penjadwalan WO, sehingga aset Hijau tidak boleh dibahas. Latihan: jika pada minggu sibuk muncul 20 aset Merah/Kuning dan rapat tetap dibatasi 25 menit, berapa menit rata-rata per aset? (kunci: 25 / 20 = 1,25 menit/aset).</p>
  <h4>Batas Cakupan</h4><p>Koordinasi mingguan di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Tata kelola ramping efektif. Sumber: Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Pelatihan Dasar untuk Operator dan Teknisi</h3></summary>
  <p><strong>Catatan:</strong> Melibatkan mata dan telinga lini depan sebagai sensor paling awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas jangkauan deteksi di luar jadwal rute analis.</p>
  <h4>Poin bahasan</h4><p>Operator mengenali bunyi aneh, bau hangus, rembesan oli, dan panas tak wajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan operator masuk jalur Gatekeeper (Buku 26).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ajari 4 tanda bahaya indera. (2) Sediakan cara lapor cepat. (3) Apresiasi laporan tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 24 temuan dini di lini produksi selama 1 kuartal, 9 temuan (37,5%) berasal dari laporan inspeksi indera operator (bunyi gesekan, bau hangus, rembesan oli, panas berlebih) sebelum jadwal rute bulanan analis tiba, sehingga memangkas waktu respons rata-rata dari 14 hari menjadi 2 hari. Latihan: jika dalam 1 bulan tercatat 16 anomali awal dan 6 dilaporkan langsung oleh operator terlatih, berapa persen kontribusi deteksi operator? (kunci: 6/16 x 100% = 37,5%).</p>
  <h4>Batas Cakupan</h4><p>Program TPM penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat jaring pengaman pabrik. Sumber: ISO 17359:2018 Klausul 8.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Tahunan Program CBM</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah program makin matang atau stagnan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Evaluasi jujur terhadap manfaat nyata dan disiplin.</p>
  <h4>Poin bahasan</h4><p>Cek akurasi daftar aset, kalibrasi alat, SLA alarm, tingkat missed failure, dan ROI.</p>
  <h4>Definisi &amp; notasi</h4><p>Targetkan peningkatan nyata tiap tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Audit sendiri atau rekan lintas pabrik. (2) Identifikasi 2 celah terbesar. (3) Masukkan ke rencana tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit kematangan CBM memakai 20 item cek: jika 17 item terpenuhi penuh dan 3 item belum lengkap, skor kepatuhan = 17/20 x 100% = 85%. Latihan: jika sebuah unit hanya memenuhi 11 dari 20 item audit dan target minimal fase stabil adalah 80%, berapa item tambahan yang wajib ditutup? (kunci: 16 - 11 = 5 item).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Bab 11-18. Sumber: ISO 17359:2018, Klausul 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum dalam Eksekusi CBM</h2></summary>
<p><strong>Catatan:</strong> Tujuh jebakan umum yang sering memadamkan program pemantauan kondisi.</p>
  <details>
  <summary><h3>A. Membeli Sensor Mahal Tanpa Menentukan Mode Gagal</h3></summary>
  <p><strong>Catatan:</strong> Teknologi tidak menjawab penyebab kerusakan nyata di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pemborosan belanja modal alat.</p>
  <h4>Poin bahasan</h4><p>Sensor canggih hanya berguna bila selaras dengan mode gagal dominan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu mulai dari audit aset ISO 17359.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Petakan mode gagal. (2) Pilih teknik sesuai. (3) Uji coba kecil sebelum beli massal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik membeli kamera termografi inframerah seharga Rp 80 jt untuk memantau bantalan motor tertutup, tetapi menangkap 0 kasus spalling awal selama 12 bulan karena gejala mekanis bantalan baru memicu panas tinggi saat kerusakan sudah tahap lanjut (sisa P-F &lt; 1 hari). Latihan: jika biaya pelatihan dan kalibrasi tambah Rp 20 jt/th sementara potensi kerugian 1 gagal motor Rp 45 jt tidak tertangkap, berapa biaya sia-sia total tahun pertama? (kunci: Rp 100 jt investasi dan operasional).</p>
  <h4>Batas Cakupan</h4><p>Koreksi Bab 1D dan 2B.</p>
  <h4>Keterkaitan</h4><p>Disiplin investasi alat. Sumber: ISO 17359:2018, Klausul 6.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan Alarm Kuning hingga Menjadi Merah</h3></summary>
  <p><strong>Catatan:</strong> Menunda perbaikan dini sampai tidak ada waktu memesan part.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan penuh nilai waktu P-F.</p>
  <h4>Poin bahasan</h4><p>Tindakan pada Alert jauh lebih murah dan tenang dibanding darurat Merah.</p>
  <h4>Definisi &amp; notasi</h4><p>Tenggat Alert wajib masuk rapat W+1/W+2.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Perlakukan Alert sebagai peluang rencana hemat. (2) Pesan suku cadang segera. (3) Jadwalkan aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Membuat alarm Kuning tanpa menetapkan pemilik tindak lanjut menyebabkan 5 dari 8 WO (62,5%) mengendap lebih dari 30 hari tanpa eksekusi. Latihan: jika 12 WO tertahan dan 9 di antaranya tidak memiliki nama penanggung jawab di CMMS, berapa persen keterlambatan akibat ketiadaan pemilik? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Koreksi Bab 4C.</p>
  <h4>Keterkaitan</h4><p>Menjaga nilai waktu P-F. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Tidak Pernah Mengukur Ulang Pasca Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menganggap mesin otomatis sehat begitu baut selesai dipasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mewajibkan verifikasi penutupan loop.</p>
  <h4>Poin bahasan</h4><p>Kesalahan perakitan baru sering lolos tanpa ukur ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Lampirkan nilai verifikasi sebelum status CLOSE.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur ulang begitu stabil. (2) Bandingkan baseline. (3) Koreksi bila belum hijau.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa baru selesai overhaul langsung beroperasi pada getaran 4,8 mm/s RMS dibanding baseline sehat 1,2 mm/s RMS (+300% lebih tinggi akibat misalignmen 0,4 mm); jika tidak dicek ulang pasca-pasang, bantalan rusak kembali dalam 3 minggu. Latihan: jika ambang toleransi serah terima adalah &lt;= 1,8 mm/s RMS, berapa persen kelebihan getaran pada hasil pasang 4,5 mm/s terhadap batas serah terima? (kunci: (4,5 - 1,8)/1,8 x 100% = 150%).</p>
  <h4>Batas Cakupan</h4><p>Koreksi Bab 6A.</p>
  <h4>Keterkaitan</h4><p>Mencegah gagal ulang dini. Sumber: ISO 17359:2018, Klausul 8.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan Pengukuran pada Beban Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menarik kesimpulan tren dari data pompa kosong vs penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga konsistensi kondisi operasi pengukuran.</p>
  <h4>Poin bahasan</h4><p>Catat rpm dan beban di tiap pengambilan data.</p>
  <h4>Definisi &amp; notasi</h4><p>Saring data anomali beban sebelum analisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan beban standar. (2) Tandai kondisi tidak normal. (3) Ambil ulang bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran getaran blower pada beban 55% menunjukkan 2,1 mm/s RMS, sedangkan saat beban naik ke 100% terbaca 3,4 mm/s RMS (+61,9% semata karena perubahan beban operasi). Tanpa pencatatan beban/rpm, analis keliru menaikkan status menjadi alarm Kuning padahal mesin sehat. Latihan: jika baseline sehat pada beban 100% adalah 3,5 mm/s RMS dan terbaca 2,8 mm/s pada beban 70%, apakah selisihnya terhadap baseline beban penuh positif atau negatif dan berapa persen? (kunci: -20,0%, wajib dinormalisasi terhadap kurva beban yang sama).</p>
  <h4>Batas Cakupan</h4><p>Koreksi Bab 2D.</p>
  <h4>Keterkaitan</h4><p>Keandalan tren data. Sumber: ISO 17359:2018, Klausul 6.</p>
  </details>
  <details>
  <summary><h3>E. Laporan Vendor Berhenti di Kotak Masuk Email</h3></summary>
  <p><strong>Catatan:</strong> Tak ada jembatan resmi ke planner dan CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan semua temuan masuk satu antrian kerja.</p>
  <h4>Poin bahasan</h4><p>Terbitkan kode WO CBM untuk setiap alarm valid.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinjau daftar WO CBM tiap rapat mingguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Arahkan seluruh laporan ke satu pintu. (2) Input WO segera. (3) Lacak sampai tutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Menunggu rapat akhir bulan saat sisa P-F tinggal 5 hari menambah jeda keputusan 18 hari (defisit 13 hari sebelum rapat), memicu henti darurat senilai Rp 120 jt dibandingkan perbaikan terencana Rp 25 jt (rugi bersih Rp 95 jt akibat birokrasi). Latihan: jika rugi henti darurat Rp 15 jt/jam selama 10 jam dan perbaikan terencana hanya butuh Rp 30 jt biaya lembur, berapa penghematan yang hilang bila alarm terlambat dieksekusi? (kunci: Rp 150 jt - Rp 30 jt = Rp 120 jt).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11.</p>
  <h4>Keterkaitan</h4><p>Koreksi Bab 1C dan 5A. Sumber: Gulati (2020), Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Kasus Hitungan Terintegrasi Multi-Variabel</h2></summary>
<p><strong>Catatan:</strong> Lima latihan kuantitatif menguji penguasaan Bab 1-11.</p>
  <details>
  <summary><h3>A. Kasus 1: P-F Beban Puncak, Lead Time, dan Interval Aman</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan penurunan P-F akibat beban pabrik dengan waktu tunggu suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan interval inspeksi aman dan titik pemesanan part saat beban operasi naik 25%.</p>
  <h4>Poin bahasan</h4><p>P-F nominal 12 minggu menyusut menjadi 8 minggu pada beban puncak; lead time bantalan khusus 3 minggu; waktu kerja pasang 1 hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval aman &lt;= 0,5 x P-F_aktual; margin pemesanan (M_pesan) = P-F_aktual - (Lead_time + Waktu_pasang).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung P-F aktual pada beban puncak (8 minggu). (2) Tetapkan interval &lt;= 0,5 x 8 = 4 minggu. (3) Hitung sisa margin pemesanan jika alarm Kuning muncul tepat di awal P-F.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan interval 4 minggu (2 peluang deteksi sebelum gagal), bila alarm muncul di minggu ke-0, pemesanan butuh 3 minggu + 0,14 minggu pasang = 3,14 minggu, menyisakan margin 4,86 minggu sebelum gagal. Latihan: jika P-F menyusut jadi 6 minggu dan lead time 4 minggu, hitung interval maksimum dan sisa waktu eksekusi aman (kunci: interval &lt;= 3 minggu; sisa margin = 6 - 4 = 2 minggu).</p>
  <h4>Batas Cakupan</h4><p>Integrasi Bab 1B, Bab 4A, dan Bab 13A.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan risiko beban puncak ke jadwal pengadaan. Sumber: ISO 17359:2018 Klausul 6; Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Normalisasi Alarm, Jendela W+1, dan Kapasitas Kru</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan rasio getaran beban, penentuan prioritas P2, dan jam kerja tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring alarm palsu akibat perubahan beban sekaligus menjadwalkan WO kritis di jendela W+1.</p>
  <h4>Poin bahasan</h4><p>Baseline pompa beban 100% adalah 3,0 mm/s; terbaca 4,2 mm/s pada beban 100% (Merah &gt;= 4,5, Kuning &gt;= 3,6). Tersedia 16 jam kru mekanik W+1 untuk 3 WO masing-masing 6 jam (18 jam total).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kenaikan = (Nilai - Baseline) / Baseline x 100%; utilisasi kru = Jam_WO / Jam_tersedia x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Validasi alarm: (4,2 - 3,0)/3,0 = +40% (Kuning kuat). (2) Bandingkan jam WO total (18 jam) vs kapasitas (16 jam). (3) Geser 1 WO berstatus non-bottleneck (6 jam) ke W+2 sehingga beban W+1 menjadi 12 jam (75% terpakai).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan cadangan 4 jam (25% buffer) untuk emergensi, pompa bottleneck (P2, sisa P-F 3 minggu) aman dieksekusi di W+1. Latihan: bila muncul 2 WO Merah masing-masing 7 jam dan 1 WO PM rutin 4 jam pada kapasitas 16 jam, mana yang harus ditunda dan berapa utilisasi akhir kru? (kunci: tunda PM rutin 4 jam; utilisasi akhir 14/16 = 87,5%).</p>
  <h4>Batas Cakupan</h4><p>Integrasi Bab 2D, Bab 4C, dan Bab 5E.</p>
  <h4>Keterkaitan</h4><p>Menjembatani analisis getaran ke penjadwalan W+1. Sumber: Palmer (2019), Bab 8; Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Perencanaan Multi-Aset dengan Kendala Material</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tingkat kekritisan aset, ketersediaan suku cadang, dan penalti henti per jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan eksekusi 3 alarm serentak ketika stok gudang dan jam kerja terbatas.</p>
  <h4>Poin bahasan</h4><p>Aset A (bottleneck, rugi Rp 20 jt/jam, sisa P-F 10 hari, stok ada); Aset B (bottleneck, rugi Rp 12 jt/jam, sisa P-F 20 hari, lead time 7 hari); Aset C (redundant, rugi Rp 1 jt/jam, sisa P-F 7 hari, stok ada).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor risiko harian = (Rugi_per_jam x Jam_henti_per_gagal) / Sisa_PF_hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung skor urgensi (asumsi henti 8 jam/gagal): A = 160/10 = 16 jt/hari; B = 96/20 = 4,8 jt/hari; C = 8/7 = 1,14 jt/hari. (2) Eksekusi A di W+1 sambil memesan part B. (3) Eksekusi B setelah part tiba di hari ke-7.</p>
  <h4>Contoh &amp; latihan</h4><p>Prioritas berbasis risiko mencegah potensi rugi harian 3,3x lebih besar pada A dibanding B. Latihan: bila Aset C tidak memiliki unit cadangan sehingga rugi henti naik ke Rp 15 jt/jam (henti 8 jam), hitung skor risiko harian C baru dan urutan prioritas terbaru (kunci: C = 120/7 = 17,1 jt/hari, menjadi prioritas #1 sebelum A dan B).</p>
  <h4>Batas Cakupan</h4><p>Integrasi Bab 2A, Bab 7A, dan Bab 13B.</p>
  <h4>Keterkaitan</h4><p>Menetapkan logika eksekusi ketika material terbatas. Sumber: Palmer (2019), Bab 10; ISO 17359:2018 Klausul 5.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Evaluasi Efektivitas Alarm, Waktu Respons, dan SLA</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tingkat alarm palsu, akurasi diagnosis as-found, dan kepatuhan penutupan loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kesehatan sistem alarm dari sisi teknis dan kepatuhan tim dalam satu matriks.</p>
  <h4>Poin bahasan</h4><p>Satu kuartal menghasilkan 25 alarm: 20 diterbitkan WO, 5 alarm palsu akibat perubahan beban; dari 20 WO yang dibuka, 17 sesuai temuan fisik as-found dan 18 ditutup sebelum P-F berakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>False Alarm Rate = Alarm_palsu / Total_alarm; Akurasi As-Found = Benar / Total_WO; Loop Closure = Tepat_waktu / Total_WO.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) False Alarm = 5/25 = 20% (melebihi target &lt; 15%). (2) Akurasi As-Found = 17/20 = 85% (lulus target). (3) Loop Closure = 18/20 = 90% (perlu dorong ke &gt;= 95%).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika perbaikan prosedur pengukuran beban memangkas alarm palsu dari 5 ke 2 (22 total alarm), False Alarm turun ke 9,1% dan menghemat 6 jam kerja verifikasi sia-sia. Latihan: jika kuartal depan dari 30 WO terdapat 27 akurat as-found dan 24 tepat waktu, hitung kedua KPI dan area mana yang lebih mendesak diperbaiki (kunci: akurasi 90% lulus, Loop Closure 80% paling mendesak).</p>
  <h4>Batas Cakupan</h4><p>Integrasi Bab 6B, Bab 10D, dan Bab 11D.</p>
  <h4>Keterkaitan</h4><p>Mengukur performa loop secara menyeluruh. Sumber: ISO 17359:2018 Klausul 8; Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Analisis Sensitivitas Ekonomi dan Titik Impas (Break-Even)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah tangkapan dini minimum dan toleransi kenaikan biaya agar program tetap menguntungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketahanan finansial program CBM terhadap penurunan jumlah tangkapan dini atau kenaikan tarif vendor.</p>
  <h4>Poin bahasan</h4><p>Biaya program tahunan Rp 60 jt; rata-rata rugi dicegah per tangkapan dini Rp 40 jt; skenario dasar = 4 tangkapan/tahun (manfaat Rp 160 jt).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik Impas (BEP_unit) = Biaya_CBM / Manfaat_per_tangkapan; Margin Keamanan = (Tangkapan_aktual - BEP_unit) / Tangkapan_aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) BEP_unit = Rp 60 jt / Rp 40 jt = 1,5 tangkapan (minimal 2 tangkapan/tahun untuk untung). (2) Bila tarif vendor naik 25% menjadi Rp 75 jt, BEP naik ke 1,875 (tetap 2 tangkapan). (3) Hitung ROI skenario naik biaya: (160 - 75)/75 = 113,3%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 4 tangkapan/tahun dan BEP 1,5, program memiliki margin keamanan 62,5% sebelum merugi. Latihan: jika biaya CBM naik menjadi Rp 90 jt/tahun dan manfaat rata-rata turun menjadi Rp 30 jt/tangkapan, berapa jumlah tangkapan dini minimum per tahun agar mencapai titik impas (BCR = 1,0)? (kunci: 90 / 30 = 3 tangkapan/tahun).</p>
  <h4>Batas Cakupan</h4><p>Melengkapi kelayakan awal Bab 2C dan rekap kas Bab 8D dengan uji sensitivitas.</p>
  <h4>Keterkaitan</h4><p>Menutup blok latihan multi-variabel dengan ketahanan finansial. Sumber: ISO 17359:2018 Klausul 4; Gulati (2020), Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Integrasi CBM dengan Gudang Suku Cadang</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan peringatan dini untuk menghemat modal kerja gudang.</p>
  <details>
  <summary><h3>A. Pengadaan Tepat Waktu (Just-in-Time) Berbasis Alarm</h3></summary>
  <p><strong>Catatan:</strong> Memesan suku cadang langka saat Alert muncul, bukan menimbun bertahun-tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan sisa P-F terhadap lead time pembelian.</p>
  <h4>Poin bahasan</h4><p>Syarat aman: sisa P-F > lead time pembelian + margin pasang.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila sisa P-F 8 minggu dan lead time 3 minggu, stok tak harus selalu menumpuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek status Alert. (2) Terbitkan PR langsung. (3) Verifikasi tiba sebelum jadwal W+1.</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan bola khusus seharga Rp 25 jt dengan biaya simpan gudang (carrying cost) 20%/tahun menelan Rp 5 jt/tahun jika ditimbun. Bila sisa P-F terukur 8 minggu sedangkan lead time pemasok 3 minggu (margin aman 5 minggu), memesan tepat waktu menghemat Rp 5 jt/tahun per unit bantalan. Latihan: untuk 4 set bantalan sejenis senilai total Rp 100 jt dengan carrying cost 18%/th, hitung biaya simpan tahunan yang bisa dihemat jika dipesan berbasis alarm P-F (kunci: Rp 18 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Optimasi stok penuh di Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Manfaat finansial tersembunyi CBM. Sumber: Palmer (2019), Bab 10.</p>
  </details>
  <details>
  <summary><h3>B. Menyesuaikan Prioritas Kitting untuk WO CBM</h3></summary>
  <p><strong>Catatan:</strong> Memberi jalur cepat staging pada suku cadang temuan alarm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan part alarm Merah tak tercampur antrian reguler.</p>
  <h4>Poin bahasan</h4><p>Tandai kotak kit CBM dengan label khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Target kit siap <= 48 jam untuk alarm mendesak.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gudang cek pick-list CBM harian. (2) Prioritaskan penerimaan barang. (3) Beritahu planner segera saat tiba.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengadaan kilat (expediting) untuk 1 unit kopling seharga Rp 12 jt menambah biaya kargo udara Rp 4,5 jt (+37,5% premium biaya) dan risiko keterlambatan 3 hari. Memesan reguler 6 minggu lebih awal saat alarm Kuning muncul menghilangkan premi Rp 4,5 jt tersebut. Latihan: bila dalam setahun terjadi 5 pesanan kilat dengan rata-rata premi Rp 3,8 jt per pesanan, berapa total premi logistik yang dihemat oleh alarm dini? (kunci: Rp 19 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Proses kitting di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Sinergi gudang dan keandalan. Sumber: Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Mengurangi Pembelian Darurat dan Kirim Udara</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kebutuhan ekspres menjadi pembelian normal terjadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih biaya kirim normal vs darurat.</p>
  <h4>Poin bahasan</h4><p>Hemat = ongkos ekspres - ongkos reguler.</p>
  <h4>Definisi &amp; notasi</h4><p>Alert dini memberi waktu negosiasi vendor lebih baik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pantau rasio pembelian darurat bulanan. (2) Hubungkan dengan peringatan CBM. (3) Lacak penghematan.</p>
  <h4>Contoh &amp; latihan</h4><p>Koordinasi gudang dan planner melalui tanda 'Reserved for CBM WO' pada 6 unit bantalan kritis mencegah pengambilan oleh kru lain sehingga 100% WO W+1 terlaksana sesuai jadwal. Latihan: bila dari 10 WO terjadwal terdapat 2 WO gagal jalan karena part terambil tanpa reservasi, hitung tingkat keberhasilan eksekusi akibat reservasi material (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Terkait biaya Buku 17.</p>
  <h4>Keterkaitan</h4><p>Nilai tambah logistik. Sumber: Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpan Part Bekas Kritis untuk Validasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga komponen hasil alarm selama 7 hari untuk diperiksa analis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pembuangan bukti sebelum akurasi diagnosis dinilai.</p>
  <h4>Poin bahasan</h4><p>Tata kelola rak karantina gudang: pelabelan WO, durasi simpan baku 7 hari kerja, batas kapasitas slot, dan prosedur pemusnahan/scrap otomatis setelah validasi selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Ikuti prosedur lindungi permukaan Buku 15-16.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Alokasikan rak karantina berlabel nomor WO, tanggal lepas, dan batas akhir tahan 7 hari kerja. (2) Terapkan buku log keluar-masuk gudang untuk komponen bekas berstatus 'Tunggu Validasi'. (3) Lakukan disposisi scrap terjadwal setiap Jumat bagi item yang sudah ditandatangani analis.</p>
  <h4>Contoh &amp; latihan</h4><p>Rak karantina khusus berkapasitas 12 slot dengan masa simpan standar 7 hari kerja mampu menampung hingga 48 komponen bekas per bulan (4 rotasi x 12 slot) sebelum disposisi scrap. Jika 3 slot tertahan &gt; 30 hari tanpa tinjauan analis, kapasitas aktif turun 25% menjadi hanya 9 slot. Latihan: jika rata-rata 10 komponen bekas masuk tiap minggu dan masa tahan 7 hari, berapa slot rak minimum yang harus disiapkan dengan margin 20%? (kunci: 10 x 1,2 = 12 slot).</p>
  <h4>Batas Cakupan</h4><p>Terkait Buku 15-16.</p>
  <h4>Keterkaitan</h4><p>Menjaga umpan balik teknis. Sumber: ISO 17359:2018, Klausul 8.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Sinergi CBM dan Gudang</h3></summary>
  <p><strong>Catatan:</strong> Empat koordinasi utama agar part selalu tiba tepat waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah celah komunikasi antara analis dan gudang.</p>
  <h4>Poin bahasan</h4><p>Peringatan dini, jalur cepat kit, verifikasi stok kritis, dan tinjau lead time.</p>
  <h4>Definisi &amp; notasi</h4><p>Lakukan cek berkala tiap kuartal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bagikan jadwal rute besar ke gudang. (2) Cocokkan lead time vs P-F. (3) Perbarui batas stok bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 50 SKU suku cadang aset kritis yang dipetakan di CMMS, 40 SKU sudah memiliki stok min-max selaras lead time vs P-F (80%), sedangkan 10 SKU masih memiliki lead time lebih panjang dari P-F tanpa stok penyangga. Latihan: jika 4 dari 10 SKU tersebut dinaikkan ke stok min=1, berapa persen kesiapan pasokan CBM terbaru? (kunci: 44/50 x 100% = 88%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13.</p>
  <h4>Keterkaitan</h4><p>Kesiapan rantai pasok. Sumber: Palmer (2019), Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Mengelola CBM Saat Perubahan Operasi Pabrik</h2></summary>
<p><strong>Catatan:</strong> Menyesuaikan pemantauan ketika beban produksi naik, musiman, atau mesin baru masuk.</p>
  <details>
  <summary><h3>A. Pemantauan Lebih Ketat Saat Beban Puncak</h3></summary>
  <p><strong>Catatan:</strong> Beban lebih tinggi mempercepat laju keausan dan memperpendek P-F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan interval inspeksi saat target produksi naik.</p>
  <h4>Poin bahasan</h4><p>Perpendek interval rute pada aset bottleneck saat musim sibuk.</p>
  <h4>Definisi &amp; notasi</h4><p>P-F dapat menyusut 20-40% saat mesin dipaksa di dekat kapasitas maks.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi aset paling terbebani. (2) Percepat pantau sementara. (3) Kembalikan normal pasca puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat beban produksi naik dari 80% ke 100%, frekuensi rute pompa kritis dipercepat dari 30 hari menjadi 15 hari (2x lipat) untuk mengantisipasi penyusutan P-F. Latihan: jika beban puncak memangkas P-F dari 10 minggu menjadi 6 minggu, berapa interval maksimum aman (aturan 0,5 x P-F)? (kunci: 3 minggu).</p>
  <h4>Batas Cakupan</h4><p>Adaptasi dinamis risiko.</p>
  <h4>Keterkaitan</h4><p>Perlindungan musim sibuk. Sumber: ISO 17359:2018, Klausul 6.</p>
  </details>
  <details>
  <summary><h3>B. Menangani Mesin Baru atau Baru Selesai Overhaul</h3></summary>
  <p><strong>Catatan:</strong> Fase awal operasi (commissioning) rawan cacat pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil baseline baru dan memantau lebih rapat di 30 hari pertama.</p>
  <h4>Poin bahasan</h4><p>Cek di jam ke-2, hari ke-3, minggu ke-2, lalu masuk rute normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi misalignment dan fit sesak lebih cepat sebelum rusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil baseline awal. (2) Periksa tren suhu dan getaran rapat. (3) Kunci masuk rute reguler setelah stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan pompa baru hasil modifikasi memerlukan pengambilan 3 kali baseline awal (minggu 1, 2, dan 4) untuk memverifikasi rata-rata getaran stabil sebelum alarm diaktifkan. Latihan: jika 3 pembacaan awal adalah 1,8; 2,0; dan 1,9 mm/s, hitung nilai baseline rata-rata (kunci: 1,9 mm/s).</p>
  <h4>Batas Cakupan</h4><p>Uji terima di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan bayi. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Mesin Cadangan (Standby)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga unit siaga siap hidup saat darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan uji jalan berkala dengan pengukuran singkat.</p>
  <h4>Poin bahasan</h4><p>Lakukan rotasi uji dan ukur getaran/suhu singkat tiap bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cegah false brinelling (Buku 16) dengan rotasi rutin.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jadwalkan switch-over berkala. (2) Ukur kondisi saat jalan. (3) Catat kesiapan.</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan jenis pelumas dari ISO VG 46 ke ISO VG 68 pada gearbox menaikkan suhu operasi awal sebesar +4 derajat C (dari 62 ke 66 derajat C) tanpa berarti kerusakan, sehingga baseline termografi wajib di-reset. Latihan: jika suhu awal 58 derajat C dan batas alarm lama 68 derajat C, berapa selisih margin alarm tersisa bila suhu operasi normal naik ke 64 derajat C? (kunci: 4 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Kaitan ke Buku 16 Bab 7.</p>
  <h4>Keterkaitan</h4><p>Kesiapan aset standby. Sumber: ISO 17359:2018, Klausul 6.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah Daftar Aset Rute Saat Mesin Dimodifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menambah atau menghapus titik ukur ketika jalur pabrik berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga daftar rute CMMS tetap selaras kondisi nyata.</p>
  <h4>Poin bahasan</h4><p>Tinjau perubahan (MOC) pabrik tiap kuartal.</p>
  <h4>Definisi &amp; notasi</h4><p>Hapus mesin pensiun agar tak membuang jam rute.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terima notifikasi modifikasi. (2) Tambah titik & baseline baru. (3) Arsipkan mesin lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pabrik menjalankan mode turndown (kapasitas 50%) selama 3 bulan, 8 dari 16 pompa paralel dimatikan sementara sehingga jadwal rute portabel otomatis dikurangi 50% (hemat 12 jam/bulan). Latihan: jika rute penuh terdiri dari 40 aset dan 10 aset standby jangka panjang, berapa persen pengurangan beban rute sementara? (kunci: 25%).</p>
  <h4>Batas Cakupan</h4><p>Manajemen perubahan MOC.</p>
  <h4>Keterkaitan</h4><p>Kebersihan data rute. Sumber: ISO 17359:2018, Klausul 6.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Adaptasi Dinamis Program CBM</h3></summary>
  <p><strong>Catatan:</strong> CBM bukan daftar statis, melainkan program hidup mengikuti pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan evaluasi triwulanan sederhana.</p>
  <h4>Poin bahasan</h4><p>Ubah interval, aset, dan batas trigger sesuai risiko terkini.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat seluruh perubahan agar riwayat tren tetap jelas.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tinjau aset musiman. (2) Perbarui baseline pascamodifikasi. (3) Komunikasi ke analis.</p>
  <h4>Contoh &amp; latihan</h4><p>Revisi daftar aset CBM setelah penambahan 1 lini produksi baru menambah 15 aset kritis dari 60 aset lama (+25% cakupan) dan memerlukan tambahan 1 hari kerja teknisi/bulan. Latihan: jika kapasitas analis tersisa 16 jam/bulan dan 1 aset baru butuh 0,5 jam/bulan, berapa aset baru maksimum yang bisa diserap tanpa tambah orang? (kunci: 32 aset).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14.</p>
  <h4>Keterkaitan</h4><p>Persiapan masuk Bab 15-18. Sumber: ISO 17359:2018, Klausul 4-8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Memilih dan Mengelola Vendor Jasa PdM</h2></summary>
<p><strong>Catatan:</strong> Panduan praktis saat sebagian pemantauan dikerjakan pihak ketiga.</p>
  <details>
  <summary><h3>A. Kapan Memakai In-House vs Vendor Luar</h3></summary>
  <p><strong>Catatan:</strong> Menimbang frekuensi kebutuhan, biaya alat, dan keahlian analis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih model sumber daya paling hemat dan handal.</p>
  <h4>Poin bahasan</h4><p>In-house (rutin tiap minggu, aset banyak) vs Vendor (triwulanan/alat mahal seperti DGA/IR).</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan biaya tahunan total kedua opsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftar kebutuhan alat. (2) Hitung biaya tahunan internal vs kontrak. (3) Pertimbangkan model hibrida.</p>
  <h4>Contoh &amp; latihan</h4><p>Alat in-house Rp 90 jt (umur 3 th, biaya Rp 30 jt/th + tenaga Rp 20 jt/th = Rp 50 jt/th) vs vendor Rp 1,5 jt/kunjungan; titik impas = 50 / 1,5 = 33 kunjungan/tahun. Latihan: alasan utama mengontrak uji oli lab (kunci: biaya instrumen dan keahlian analis tinggi).</p>
  <h4>Batas Cakupan</h4><p>Keputusan buat vs beli.</p>
  <h4>Keterkaitan</h4><p>Efisiensi anggaran CBM. Sumber: ISO 17359:2018 Klausul 5.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Ruang Lingkup dan SLA Kontrak PdM</h3></summary>
  <p><strong>Catatan:</strong> Menjamin laporan cepat, akurat, dan terformat rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kontrak yang hanya menjual 'kunjungan' tanpa hasil.</p>
  <h4>Poin bahasan</h4><p>Cakupan aset, frekuensi, format 1 halaman, SLA 3-5 hari (24 jam kritis), kepemilikan data.</p>
  <h4>Definisi &amp; notasi</h4><p>Data mentah pengukuran wajib menjadi milik pemilik pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tuliskan spesifikasi output di kontrak. (2) Kunci SLA kritis. (3) Minta akses data mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>SLA kontrak vendor PdM mewajibkan laporan awal masuk &lt;= 48 jam kerja; pada kuartal berjalan 11 dari 12 laporan tiba tepat waktu (kepatuhan SLA 91,7%). Latihan: jika denda keterlambatan Rp 500 rb/hari dan 1 laporan terlambat 3 hari, hitung potongan biaya jasa (kunci: Rp 1,5 jt).</p>
  <h4>Batas Cakupan</h4><p>Kontrak EPC besar di Buku 46.</p>
  <h4>Keterkaitan</h4><p>Perlindungan jangka panjang. Sumber: ISO 17359:2018 Klausul 7.</p>
  </details>
  <details>
  <summary><h3>C. Mengawasi Kualitas Kunjungan Vendor</h3></summary>
  <p><strong>Catatan:</strong> Memastikan vendor benar-benar mengukur pada kondisi operasi tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah laporan copy-paste atau pengukuran terburu-buru.</p>
  <h4>Poin bahasan</h4><p>Pendamping internal singkat; cek timestamp foto; verifikasi titik ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinjau minimal 1 laporan sampel acak tiap kunjungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Temani vendor di kunjungan awal. (2) Cek konsistensi nomor tag. (3) Bahas temuan langsung sebelum vendor pulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Transfer pengetahuan dari vendor ke teknisi internal (pendampingan 20% rute per bulan) membuat tim internal mampu mengambil alih 60% titik ukur dasar setelah 12 bulan. Latihan: jika biaya vendor Rp 100 jt/tahun dan pengambilalihan internal memangkas 40% lingkup kontrak, berapa penghematan tahunan? (kunci: Rp 40 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Disiplin pengawasan lapangan.</p>
  <h4>Keterkaitan</h4><p>Menjaga mutu layanan luar. Sumber: ISO 17359:2018, Klausul 4-8.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Kinerja Vendor Secara Objektif</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tiga metrik sederhana saat perpanjangan kontrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan vendor bernilai tinggi dari sekadar murah.</p>
  <h4>Poin bahasan</h4><p>1) Ketepatan jadwal & SLA, 2) Akurasi diagnosis (as-found), 3) Jumlah missed failure.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi tahunan berdasar bukti CMMS.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tarik rekap 12 bulan. (2) Nilai ketiga metrik. (3) Bahas perbaikan atau tender ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Klausul kepemilikan data mewajibkan vendor menyerahkan seluruh file mentah (raw spectrum/CSV) setiap bulan; 100% dari 12 bulan harus tersimpan di server pabrik agar tidak bergantung vendor. Latihan: jika baru 9 dari 12 bulan data mentah yang diarsipkan internal, berapa persen kelengkapan kepemilikan data? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Terhubung Bab 6B.</p>
  <h4>Keterkaitan</h4><p>Objektivitas kontrak. Sumber: ISO 17359:2018 Klausul 8.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Pengetahuan ke Tim Internal</h3></summary>
  <p><strong>Catatan:</strong> Mendorong vendor menjelaskan kasus menarik untuk belajar bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan kompetensi tim pabrik secara bertahap.</p>
  <h4>Poin bahasan</h4><p>Sesi bedah kasus 30 menit tiap kuartal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasikan pelajaran di arsip aset.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih 1 kasus unik kuartal ini. (2) Minta vendor menjelaskan mekanismenya. (3) Catat ke panduan internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit kinerja vendor tahunan menilai 4 metrik berbobot: akurasi diagnosis 40%, SLA laporan 25%, kualitas rekomendasi 20%, biaya 15%. Vendor dengan skor 90, 80, 85, 80 meraih total 36 + 20 + 17 + 12 = 85 poin. Latihan: hitung skor total jika akurasi diagnosis turun menjadi 75 sementara metrik lain tetap (kunci: 30 + 20 + 17 + 12 = 79 poin).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15.</p>
  <h4>Keterkaitan</h4><p>Penguatan kompetensi internal. Sumber: ISO 17359:2018 Klausul 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Template Praktis Loop CBM</h2></summary>
<p><strong>Catatan:</strong> Empat lembar kerja ringkas siap digunakan di pabrik.</p>
  <details>
  <summary><h3>A. Template 1: Tabel Kesehatan Aset (Lampu Lalu Lintas)</h3></summary>
  <p><strong>Catatan:</strong> Daftar aset kritis berisi status warna getaran, oli, suhu, dan aksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat kesehatan seluruh pabrik dalam satu layar.</p>
  <h4>Poin bahasan</h4><p>Aset, Tier, Getaran, Oli, IR, Ultrasonik, Status Akhir, No. WO, Tenggat.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutkan baris Merah di paling atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Perbarui tiap laporan masuk. (2) Tampilkan di rapat mingguan. (3) Arsipkan riwayat bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Template Daftar Aset CBM merekam 8 kolom wajib per mesin; pada pabrik 50 aset kritis, kelengkapan 100% (400 sel terisi) tuntas dalam 4 jam kerja tim. Latihan: jika 10 dari 50 aset belum memiliki data nilai criticality dan mode gagal, berapa persen kelengkapan tabel saat ini? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Alat bantu praktis.</p>
  <h4>Keterkaitan</h4><p>Terhubung Bab 3A. Sumber: ISO 17359:2018 Klausul 7.</p>
  </details>
  <details>
  <summary><h3>B. Template 2: Form Notifikasi Alarm ke Planner</h3></summary>
  <p><strong>Catatan:</strong> Jembatan standar dari analis menuju penerbitan WO CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tak ada detail lokasi atau tenggat terlewat.</p>
  <h4>Poin bahasan</h4><p>Tag aset, kode mode diduga, nilai ukur vs alarm, rekomendasi aksi, tenggat P-F.</p>
  <h4>Definisi &amp; notasi</h4><p>Isi ringkas maks setengah halaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Analis isi saat verifikasi valid. (2) Kirim ke planner. (3) Planner balas dengan nomor WO.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan Template Form Notifikasi Alarm yang sudah memuat ID aset, lokasi, tingkat urgensi, rekomendasi part, dan tenggat P-F memangkas waktu klarifikasi planner dari 35 menit menjadi 8 menit per WO (hemat 27 menit/WO) serta menurunkan penolakan WO dari 30% (6 dari 20) menjadi 5% (1 dari 20). Latihan: jika dalam 1 bulan terbit 25 notifikasi alarm dan template menghemat 20 menit klarifikasi per WO, berapa jam kerja planner yang dihemat? (kunci: 25 x 20 / 60 = 8,33 jam/bulan).</p>
  <h4>Batas Cakupan</h4><p>Terhubung Bab 5B.</p>
  <h4>Keterkaitan</h4><p>Penutup celah komunikasi. Sumber: Palmer (2019), Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Template 3: Lembar Verifikasi & As-Found</h3></summary>
  <p><strong>Catatan:</strong> Rekaman gabungan hasil ukur ulang dan kondisi fisik komponen bekas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengumpulkan bukti akurasi diagnosis dan ROI.</p>
  <h4>Poin bahasan</h4><p>No. WO, nilai sebelum, nilai sesudah, kondisi fisik, cocok (Y/T), estimasi hemat.</p>
  <h4>Definisi &amp; notasi</h4><p>Isi dalam 7 hari pasca perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Masukkan data ukur ulang. (2) Centang kecocokan dugaan. (3) Hitung estimasi penghematan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan Template Lembar Verifikasi dan As-Found pasca-perbaikan mencatat 18 dari 20 WO selesai diisi lengkap dalam batas 7 hari kerja (kepatuhan 90%), mengungkap 16 dugaan awal cocok dengan kondisi fisik komponen bekas (akurasi 88,9%) dan nilai penghematan terverifikasi Rp 145 jt. Latihan: bila dari 24 lembar verifikasi yang kembali, 21 menunjukkan kecocokan antara dugaan alarm dan bukti fisik as-found, hitung persentase akurasi diagnosis tim (kunci: 21/24 x 100% = 87,5%).</p>
  <h4>Batas Cakupan</h4><p>Terhubung Bab 6A-C.</p>
  <h4>Keterkaitan</h4><p>Arsip ROI terpercaya. Sumber: ISO 17359:2018, Klausul 8.</p>
  </details>
  <details>
  <summary><h3>D. Template 4: Jadwal Rute dan Matriks SLA</h3></summary>
  <p><strong>Catatan:</strong> Peta kapan tiap aset diukur dan berapa hari laporan harus terbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin konsistensi waktu antar siklus ukur.</p>
  <h4>Poin bahasan</h4><p>Area, jumlah aset, teknik, frekuensi, penanggung jawab, SLA laporan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tempel di papan kerja tim keandalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan minggu ukur tetap. (2) Kunci SLA kritis 24 jam. (3) Tinjau beban tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Matriks eskalasi 3 level menetapkan batas respons: Merah &lt; 24 jam, Kuning &lt;= 72 jam, Hijau &lt;= 30 hari. Jika rata-rata waktu respons aktual untuk 10 alarm Merah tercatat 18 jam dan 2 alarm mencapai 36 jam (total 12 alarm), kepatuhan SLA Merah adalah 10/12 = 83,3%. Latihan: jika dalam kuartal ini muncul 16 alarm Merah dan 15 dijawab &lt; 24 jam, hitung persentase kepatuhan SLA (kunci: 15/16 x 100% = 93,75%).</p>
  <h4>Batas Cakupan</h4><p>Terhubung Bab 3E.</p>
  <h4>Keterkaitan</h4><p>Disiplin waktu rutin. Sumber: Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Panduan Menjaga Template Tetap Ramping</h3></summary>
  <p><strong>Catatan:</strong> Hindari menambah kolom yang tak dipakai mengambil keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kru tetap rajin memperbarui data.</p>
  <h4>Poin bahasan</h4><p>Tinjau tiap 6 bulan; hapus kolom kosong berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Target waktu pembaruan mingguan < 30 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek kolom mana yang memicu aksi. (2) Ringkas selebihnya. (3) Gunakan otomasi sederhana bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Form close-out CBM dengan 4 kolom wajib (as-found, penyebab, foto, saran alarm) mencapai kelengkapan 18 dari 20 WO (90%) dalam 3 hari setelah eksekusi. Latihan: bila 14 dari 20 WO belum melampirkan foto as-found saat ditinjau, berapa persen kelengkapan dokumentasi visual saat ini? (kunci: 6/20 x 100% = 30%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16.</p>
  <h4>Keterkaitan</h4><p>Disiplin kesederhanaan. Sumber: Palmer (2019), Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tahapan Kematangan Program CBM</h2></summary>
<p><strong>Catatan:</strong> Peta jalan bertahap dari nol hingga sistem terintegrasi penuh.</p>
  <details>
  <summary><h3>A. Tahap 1: Pilot Terfokus (Bulan 1-6)</h3></summary>
  <p><strong>Catatan:</strong> Mulai kecil di 15-25 aset paling kritis dengan 1-2 teknik utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meraih keberhasilan awal cepat untuk membangun dukungan.</p>
  <h4>Poin bahasan</h4><p>Audit aset -> pilih getaran/IR -> bentuk loop WO -> catat 3 tangkapan dini.</p>
  <h4>Definisi &amp; notasi</h4><p>Hindari langsung membeli alat untuk seluruh pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih 1 lini bottleneck. (2) Jalankan loop penuh sampai verifikasi. (3) Publikasikan penghematan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pilot 90 hari pada 20 aset kritis dengan biaya pantau Rp 1,5 jt/aset (total Rp 30 jt) berhasil menangkap 3 kerusakan dini yang mencegah henti produksi masing-masing Rp 30 jt (total manfaat Rp 90 jt, BCR pilot = 3,0). Latihan: jika biaya pilot 15 aset Rp 24 jt dan berhasil mencegah 2 downtime masing-masing Rp 28 jt, hitung BCR pilot (kunci: 56 / 24 = 2,33).</p>
  <h4>Batas Cakupan</h4><p>Pola adopsi praktis.</p>
  <h4>Keterkaitan</h4><p>Titik mulai realistis. Sumber: ISO 17359:2018, Klausul 4.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 2: Perluasan & Integrasi CMMS (Bulan 7-18)</h3></summary>
  <p><strong>Catatan:</strong> Menambah analisis oli/ultrasonik dan merapikan KPI bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah proyek pilot menjadi standar operasional pabrik.</p>
  <h4>Poin bahasan</h4><p>Status lampu terpadu, SLA tegas, pelatihan operator, evaluasi vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Target penutupan WO >= 85%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Integrasikan seluruh rute ke jadwal W+1. (2) Mulai rapat tinjauan bulanan. (3) Kalibrasi baseline.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tahap ekspansi lini kedua, penambahan 30 aset kritis baru menaikkan beban rute dari 24 jam menjadi 60 jam/bulan (+150%), tetapi rasio cakupan aset bottleneck naik dari 40% (20/50) menjadi 100% (50/50). Latihan: bila jumlah aset kritis pabrik 80 unit dan baru 32 unit yang masuk program aktif, berapa unit lagi yang harus ditambahkan untuk mencapai 75% cakupan? (kunci: 60 - 32 = 28 unit).</p>
  <h4>Batas Cakupan</h4><p>Pendewasaan organisasi.</p>
  <h4>Keterkaitan</h4><p>Konsolidasi proses. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 3: Optimasi Berbasis Risiko (Tahun 2+)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan interval dinamis, sensor online terpilih, dan studi P-F lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memaksimalkan ROI dengan menekan alarm palsu dan missed failure.</p>
  <h4>Poin bahasan</h4><p>Integrasi penuh ke strategi RCM dan anggaran gudang suku cadang.</p>
  <h4>Definisi &amp; notasi</h4><p>Target penutupan WO >= 95% dan akurasi >= 85%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pakai data historis pabrik memperbarui P-F. (2) Pertimbangkan sensor online pada bottleneck ekstrem. (3) Hubungkan ke LCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat stabilisasi 12 bulan, rasio alarm palsu turun dari 35% (7 dari 20 alarm) pada kuartal 1 menjadi 10% (2 dari 20 alarm) pada kuartal 4, menghemat 10 jam kerja verifikasi per kuartal. Latihan: jika pada kuartal 2 tercatat 3 alarm palsu dari 25 total alarm, hitung tingkat alarm palsu (kunci: 3/25 x 100% = 12%).</p>
  <h4>Batas Cakupan</h4><p>Menuju kelas dunia.</p>
  <h4>Keterkaitan</h4><p>Integrasi jangka panjang. Sumber: ISO 17359:2018, Klausul 8.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Momentum Saat Pergantian Personel</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan prosedur rute, trigger, dan template di satu panduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah program CBM mati saat analis utama pindah.</p>
  <h4>Poin bahasan</h4><p>Standard Operating Procedure (SOP) singkat dan cadangan teknisi terlatih.</p>
  <h4>Definisi &amp; notasi</h4><p>Lakukan rotasi belajar silang antar staf.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Simpan seluruh SOP di folder bersama. (2) Latih minimal 1 orang cadangan. (3) Tinjau saat audit tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit kematangan tahunan memberi bobot 25% pada deteksi, 25% pada kualitas alarm, 30% pada penutupan WO, dan 20% pada feedback as-found. Jika skor masing-masing komponen 80, 90, 70, dan 85, skor tertimbang = 20 + 22,5 + 21 + 17 = 80,5%. Latihan: hitung skor akhir jika komponen penutupan WO naik dari 70 ke 90 (kunci: 80,5 + 6 = 86,5%).</p>
  <h4>Batas Cakupan</h4><p>Ketahanan organisasi.</p>
  <h4>Keterkaitan</h4><p>Keberlanjutan jangka panjang. Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Langkah Awal Minggu Pertama</h3></summary>
  <p><strong>Catatan:</strong> Tiga tindakan konkret membangun pondasi loop CBM segera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendorong aksi nyata selesai membaca Buku 27.</p>
  <h4>Poin bahasan</h4><p>1) Pilih 10 aset kritis; 2) Tulis tabel respons Alert/Alarm; 3) Pastikan kode WO CBM aktif di CMMS.</p>
  <h4>Definisi &amp; notasi</h4><p>Fokus menutup loop lebih dulu dibanding menambah alat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Diskusikan bersama planner dan operasi. (2) Uji pada 1 alarm pertama sampai tuntas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada minggu pertama peluncuran pilot, tim memilih 10 aset paling kritis dari 120 total aset pabrik (8,3% populasi), menyelesaikan tabel respons 3 level dalam 2 hari kerja, dan menerbitkan 1 siklus WO uji coba lengkap pada hari ke-5 untuk menguji alur CMMS. Latihan: jika pabrik memiliki 160 aset aktif dan 12 aset terpilih masuk pilot minggu pertama, berapa persen cakupan populasi pilot tersebut? (kunci: 12/160 x 100% = 7,5%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17.</p>
  <h4>Keterkaitan</h4><p>Persiapan sintesis Bab 18. Sumber: ISO 17359:2018; Gulati (2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis dan Transisi ke Buku 28</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh rangkaian Buku 27 dan menuju turnaround pabrik besar.</p>
  <details>
  <summary><h3>A. Peta Konsep Terpadu Loop CBM</h3></summary>
  <p><strong>Catatan:</strong> Alur lengkap deteksi -> data -> trigger -> analisis -> WO -> aksi -> verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat kesatuan Bab 1 sampai Bab 17 dalam satu gambar besar.</p>
  <h4>Poin bahasan</h4><p>Kunci nilai CBM bukan pada canggihnya grafik melainkan disiplin menutup loop.</p>
  <h4>Definisi &amp; notasi</h4><p>Rute disiplin + trigger jujur + SLA cepat + verifikasi hijau.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Audit aset ISO 17359. (2) Integrasi ke planning Buku 26. (3) Evaluasi ROI berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 5 prinsip penutupan loop CBM, bila sebuah pabrik kuat pada deteksi (skor 90%), sedang pada alarm (70%) dan perencanaan (60%), namun lemah pada penutupan WO (40%) dan feedback (30%), rata-rata skor sistem hanyalah 58% dengan bottleneck terlemah di feedback (30%). Latihan: jika pabrik menaikkan penutupan WO dari 40% menjadi 80% dan feedback dari 30% ke 70%, berapa kenaikan skor rata-rata 5 pilar? (kunci: dari 58% ke 74%, naik 16 poin persen).</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah teori baru.</p>
  <h4>Keterkaitan</h4><p>Sintesis menyeluruh Buku 27. Sumber: ISO 17359:2018; Gulati (2020).</p>
  </details>
  <details>
  <summary><h3>B. Kaitan Balik ke Buku 26 (Planning & Scheduling)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bagaimana WO CBM dieksekusi oleh mesin planning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga konsistensi alur kerja antar buku satu rumpun.</p>
  <h4>Poin bahasan</h4><p>Buku 27 memicu WO berkualitas; Buku 26 menyiapkan kit dan menjadwalkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua buku berjalan berpasangan tanpa saling menggantikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kirim notifikasi lengkap dari CBM. (2) Eksekusi lewat gerbang RTS Buku 26. (3) Kembalikan bukti verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kaitan balik ke Buku 26 (Planning &amp; Scheduling): integrasi notifikasi alarm CBM langsung ke backlog CMMS memangkas waktu tunggu penerbitan WO terencana dari 120 jam menjadi 24 jam (-80%) serta menaikkan rasio backlog siap eksekusi (ready backlog) dari 45% menjadi 85%. Latihan: jika sebelumnya planner butuh 96 jam memindahkan laporan PDF ke CMMS dan setelah integrasi hanya 16 jam, hitung persentase penghematan waktu proses (kunci: (96 - 16)/96 x 100% = 83,3%).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran integrasi jadwal dan backlog CMMS bersama Buku 26. Sumber: Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Kaitan ke Buku 32-41 (Teknologi PdM Rinci)</h3></summary>
  <p><strong>Catatan:</strong> Peta jalan memperdalam fisika getaran, oli, termografi, dan ultrasonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui ke mana belajar teknis alat ukur lebih dalam.</p>
  <h4>Poin bahasan</h4><p>Buku 27 mengatur arsitektur keputusan; Buku 32-41 mengupas spektrum dan metode ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kedua kelompok sesuai peran kerja di pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kuasai dulu alur penutupan loop. (2) Lanjutkan ke Buku 32-41 sesuai alat pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kaitan ke Buku 32-41 (Teknologi PdM Rinci): dari 80 aset yang dipantau dalam loop CBM rutin, sebanyak 12 aset (15%) memperlihatkan pola spektrum harmonik atau kandungan partikel oli kompleks yang melebihi batas analisis tingkat dasar sehingga diekalasikan ke kajian spektrum rinci Buku 32-34 dan analisis tribologi Buku 35-37. Latihan: jika dari 40 pompa berstatus alarm terdapat 6 kasus yang membutuhkan analisis spektrum lanjutan, berapa persen rasio eskalasi ke spesialis? (kunci: 6/40 x 100% = 15%).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan temuan anomali tingkat lanjut ke buku spesialis PdM (Buku 32-41). Sumber: Gulati (2020), Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Buku 28: Shutdown dan Turnaround Plant</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana temuan CBM menjadi masukan lingkup pekerjaan TA besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan data kondisi untuk menyaring lingkup turnaround.</p>
  <h4>Poin bahasan</h4><p>Aset Kuning/Merah berdurasi panjang dimasukkan ke daftar scope TA sebelum freeze.</p>
  <h4>Definisi &amp; notasi</h4><p>Data CBM membantu mencegah membuka mesin yang masih sangat sehat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan temuan CBM 6 bulan sebelum TA. (2) Prioritaskan aset kritis bermasalah. (3) Bekukan lingkup TA tepat waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyaringan daftar kerja turnaround (TA) berbasis data CBM memangkas lingkup overhaul dari 40 mesin menjadi 14 mesin yang benar-benar bermasalah (26 mesin berstatus Hijau ditunda), menghemat 65% jam kerja TA dan biaya sekitar Rp 650 jt (bila Rp 25 jt/mesin). Latihan: jika 30 penukar panas dijadwalkan buka saat TA dengan biaya Rp 18 jt/unit dan inspeksi CBM membuktikan 12 unit masih prima, berapa penghematan biaya TA? (kunci: 12 x Rp 18 jt = Rp 216 jt).</p>
  <h4>Batas Cakupan</h4><p>Kelanjutan langsung satu rumpun.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Putaran 3 (Buku 28). Sumber: Palmer (2019), Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Pembaca Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi akhir penguasaan arsitektur Condition-Based Maintenance.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan siap merancang dan mengelola loop CBM tertutup.</p>
  <h4>Poin bahasan</h4><p>Hitung P-F/interval, atur baseline/alert/alarm, terbitkan WO jelas, verifikasi pasca aksi, lapor KPI & ROI.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci sukses: deteksi cepat, keputusan tegas, tutup loop.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terapkan pada satu lini percontohan. (2) Ukur KPI bulanan. (3) Perluas bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar periksa kesiapan implementasi Buku 27 terdiri dari 15 item lintas 5 pilar (deteksi, alarm, perencanaan WO, eksekusi, dan feedback as-found): unit percontohan lulus 12 dari 15 item (skor 80%, siap go-live), sementara 3 item administrasi rak karantina dijadwalkan selesai dalam 1 minggu. Latihan: jika ambang minimal go-live adalah 80% dari 20 item daftar periksa dan unit baru memenuhi 13 item, berapa item tambahan yang wajib ditutup? (kunci: 16 - 13 = 3 item).</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 27 secara tuntas.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 27 dengan verifikasi kesiapan implementasi lintas 5 pilar CBM. Sumber: ISO 17359:2018 Klausul 8.</p>
  </details>
</details>


<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>International Organization for Standardization. (2018).</strong> <em>ISO 17359:2018: Condition monitoring and diagnostics of machines - General guidelines</em>. Geneva: ISO. <a href="https://cdn.standards.iteh.ai/samples/71194/c551f4c170654bb19be2ee017d144969/ISO-17359-2018.pdf">https://cdn.standards.iteh.ai/samples/71194/c551f4c170654bb19be2ee017d144969/ISO-17359-2018.pdf</a></li>
  <li><strong>Gulati, R. (2020).</strong> <em>Maintenance and Reliability Best Practices</em> (3rd ed.). South Norwalk, CT: Industrial Press. ISBN <code>978-0-8311-3647-5</code>. <a href="https://books.google.com/books/about/Maintenance_and_Reliability_Best_Practic.html?id=Uqw0yAEACAAJ">https://books.google.com/books/about/Maintenance_and_Reliability_Best_Practic.html?id=Uqw0yAEACAAJ</a></li>
  <li><strong>Palmer, R. D. (Doc). (2019).</strong> <em>Maintenance Planning and Scheduling Handbook</em> (4th ed.). New York, NY: McGraw-Hill Education. ISBN <code>978-1-260-13528-2</code>. <a href="https://www.mheducation.com/highered/mhp/product/maintenance-planning-scheduling-handbook-4th-edition.html">https://www.mheducation.com/highered/mhp/product/maintenance-planning-scheduling-handbook-4th-edition.html</a></li>
</ol>
