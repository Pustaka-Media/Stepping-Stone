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
  <h4>Contoh &amp; latihan</h4><p>Menurunkan jeda alarm-ke-WO dari 14 hari ke 2 hari menyelamatkan banyak aset sebelum macet. Latihan: penyebab utama PdM tanpa ROI (kunci: loop tidak ditutup menjadi aksi WO).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Sinyal suhu bantalan 90 C di SCADA memberi peringatan proses, lalu CBM menerbitkan WO terencana di CMMS. Latihan: rumpun pembahas alarm management kontrol (kunci: PLC, SCADA, dan Otomasi Pabrik).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Dari 100 pompa, 20 pompa bottleneck dipantau getaran bulanan sementara 80 lainnya cukup inspeksi visual. Latihan: porsi aset kritis tipikal (kunci: ~15-25%).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Penandaan titik tetap meningkatkan pengulangan data dan mempercepat rute harian hingga 35%. Latihan: manfaat utama titik ukur bertanda permanen (kunci: konsistensi lokasi dan kecepatan ukur).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Satu tabel kesehatan 50 aset jauh lebih mudah dibaca daripada 4 PDF terpisah masing-masing 30 halaman. Latihan: arti kode lampu kuning (kunci: peringatan dini perlu perhatian/rencana).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Tag aset yang konsisten menghasilkan 18 dari 20 laporan vendor (90%) langsung terhubung ke ID CMMS dalam &lt; 5 menit; 2 laporan gagal karena kode pompa ditulis berbeda sehingga memakan 40 menit pencarian manual (total 80 menit/bulan). Latihan: jika 15 dari 60 aset memiliki kesalahan penamaan tag, berapa persen akurasi pemetaan aset di database pusat? (kunci: 45/60 x 100% = 75%).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Mewajibkan tenggat waktu (mis. 'perbaiki dalam 30 hari') langsung membantu planner memilih jadwal W+1 vs W+3. Latihan: 3 elemen wajib halaman pertama laporan vendor (kunci: keparahan, rekomendasi aksi, tenggat).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Angka suhu 250 C sesaat pada termografi ternyata hanya pantulan cahaya matahari pada permukaan baja mengilap. Latihan: langkah pertama saat muncul 1 lonjakan ekstrem (kunci: validasi kondisi ukur/ambil ulang).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Laporan darurat dalam < 24 jam memberi cukup waktu memesan bantalan sebelum jadwal akhir pekan. Latihan: SLA ideal laporan kondisi kritis Merah (kunci: <= 24 jam/segera).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Alarm suhu oli kuning memicu cek pendingin dalam 14 hari; alarm merah memicu periksa segera hari itu juga. Latihan: risiko alarm tanpa daftar aksi tertulis (kunci: diabaikan atau reaksi panik).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Setelah bantalan diganti, getaran turun dari 6,2 ke 1,1 mm/s; nilai 1,1 mm/s menjadi baseline baru. Latihan: waktu terbaik ambil baseline pasca perbaikan (kunci: dalam 1-7 hari beban stabil).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Verifikasi manual singkat mencegah 3 alert getaran berurutan menerbitkan 3 WO perbaikan bantalan identik. Latihan: kode sumber wajib pada WO hasil temuan (kunci: CBM/PdM).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Deskripsi 'motor P-102 bantalan DE terindikasi spalling awal, ganti dalam 30 hari' membuat planner langsung memesan bantalan tepat. Latihan: 3 informasi wajib di WO CBM (kunci: lokasi tepat, dugaan komponen, tenggat).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Uji getaran pasca ganti bantalan menemukan nilai masih tinggi (5,5 mm/s) akibat salah alignment yang langsung diperbaiki saat itu juga. Latihan: risiko menutup WO CBM tanpa ukur verifikasi (kunci: gagal dini akibat salah pasang/masalah tersisa).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Riwayat lengkap membantu tim mengenali pola P-F aktual pabrik sendiri. Latihan: syarat terakhir sebelum menutup WO CBM (kunci: hasil verifikasi kembali normal).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Satu missed failure pada pompa Tier 1 mengungkap interval pantau terlalu jarang (3 bulan) sehingga diperketat menjadi 1 bulan. Latihan: arti missed failure (kunci: rusak mendadak lolos dari pantauan CBM).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Mengganti filter debu murah tiap 3 bulan jauh lebih ekonomis daripada memasang sensor tekanan diferensial mahal. Latihan: contoh komponen ideal scheduled discard (kunci: filter murah/selang berumur pasti).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Motor konveyor dengan nilai penggantian Rp 1,5 jt dan risiko henti minimal (redundant 100%) membutuhkan biaya rute CBM Rp 2,4 jt/tahun (bila dipantau bulanan). Mengalihkan motor ke RTF/PM ringan menghemat Rp 2,4 jt/th tanpa menambah downtime produksi. Latihan: bila 15 motor kecil non-kritis dikeluarkan dari rute bulanan yang biayanya Rp 150 rb/titik/bulan, hitung penghematan biaya tahunan (kunci: 15 x Rp 150 rb x 12 = Rp 27 jt/tahun).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Menguji start otomatis pompa cadangan sebulan sekali memastikan unit siap saat pompa utama gagal. Latihan: jenis tugas untuk mendeteksi hidden failure (kunci: failure-finding / uji fungsi).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Kerusakan selesai tanpa lembur darurat dan hemat Rp 45 jt downtime. Latihan: bukti koroborasi lintas teknologi pada kasus ini (kunci: Fe dan Cr naik di uji oli).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Intervensi Rp 2 jt mencegah potensi kebakaran panel ratusan juta. Latihan: cek penting sebelum menyimpulkan panas akibat sambungan longgar (kunci: pastikan arus antar fasa seimbang).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Setelah loop CMMS ditutup, jumlah henti tak terencana turun 60% dalam 6 bulan tanpa ganti vendor. Latihan: akar masalah kegagalan kasus tersebut (kunci: tak ada integrasi ke WO/tindak lanjut).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Rute portabel melayani 60 pompa dengan biaya jauh lebih rendah dari sensor permanen. Latihan: syarat P-F agar rute bulanan aman (kunci: P-F minimal >= 2 bulan).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Motor di atas menara tinggi 20 m sangat tepat memakai sensor nirkabel kontinu demi keselamatan kru. Latihan: 2 alasan utama memilih sensor online (kunci: P-F sangat pendek/akses bahaya K3).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Pendekatan hibrida menghemat biaya modal hingga 60% dibanding memasang online di seluruh pabrik. Latihan: aset yang masuk prioritas online (kunci: bottleneck kritis tanpa cadangan).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Satu ringkasan exception tiap pagi cukup 5 menit dibaca ketimbang membuka 200 grafik hijau. Latihan: arti exception reporting (kunci: hanya menampilkan aset menyimpang/bermasalah).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Pompa air bersih lantai dasar ber-P-F 4 bulan cukup dipantau rute portabel bulanan. Latihan: sebutkan 2 faktor pembenaran biaya sensor online (kunci: downtime tinggi dan akses bahaya).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Jika dari 15 alarm Merah yang terbit selama satu kuartal, 12 WO ditutup tepat waktu sebelum gagal fungsional dan 3 WO melewati P-F, maka kepatuhan penutupan loop = 12/15 x 100% = 80% (masih di bawah target 95%). Latihan: bila dalam 1 semester terbit 40 alarm Kuning/Merah dan 38 ditutup tepat waktu, hitung persentase kepatuhan (kunci: 38/40 x 100% = 95%).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Menunda bantalan Alert selama 2 bulan berakhir dengan macet tengah malam di akhir pekan. Latihan: keuntungan utama bertindak di tahap Alert (kunci: cukup waktu memesan part dan merencanakan jadwal tenang).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Jika batas alarm Kuning disetel terlalu ketat (2,0 mm/s untuk pompa dengan baseline 1,8 mm/s), muncul 24 alarm dalam sebulan namun 18 di antaranya adalah alarm palsu (tingkat false alarm 75%), membuang 36 jam inspeksi sia-sia (2 jam/alarm palsu). Latihan: jika total alarm 20 dan alarm palsu 4, hitung tingkat false alarm dan apakah lolos target &lt; 15%? (kunci: 20%, belum lolos).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Deteksi dini 30 hari sebelumnya memangkas ongkos kirim udara bantalan besar sebesar Rp 12 jt. Latihan: bagaimana CBM menekan ongkos kirim (kunci: memberi waktu cukup untuk kirim reguler).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Bila P-F awal 12 minggu menyusut 30% menjadi 8,4 minggu saat beban puncak, batas interval pantau baru <= 0,5 x 8,4 = 4,2 minggu (jadwalkan tiap 2-3 minggu). Latihan: dampak beban berlebih pada interval P-F (kunci: memperpendek P-F).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Pemantauan rapat pasca-overhaul menangkap kendor baut pondasi di minggu pertama. Latihan: alasan memantau rapat 30 hari pertama (kunci: menangkap cacat pasang dini).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Rotasi pompa bulanan memastikan tidak ada bantalan macet saat pompa utama gagal. Latihan: kerusakan khas bantalan diam bergetar (kunci: false brinelling).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Rute yang bersih menghemat 1-2 jam per minggu bagi teknisi pengukur. Latihan: manfaat menghapus aset pensiun dari rute (kunci: hemat jam kerja & akurasi KPI).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Fleksibilitas terukur menjaga CBM tetap relevan dan hemat biaya sepanjang tahun. Latihan: seberapa sering rute sebaiknya ditinjau terhadap perubahan pabrik (kunci: tiap triwulan/ada modifikasi).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Klausal kepemilikan data memastikan riwayat tren tidak hilang saat pabrik mengganti vendor. Latihan: siapa pemilik sah data mentah pengukuran (kunci: pemilik pabrik/klien).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Diskusi 15 menit bersama vendor sebelum pulang mempercepat penerbitan WO Merah di hari sama. Latihan: waktu terbaik membahas temuan darurat vendor (kunci: sebelum vendor meninggalkan lokasi).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Vendor sedikit lebih mahal namun berakurasi 92% jauh lebih hemat daripada vendor murah berakurasi 55%. Latihan: 2 metrik mutu terpenting vendor PdM (kunci: akurasi diagnosis dan ketepatan SLA).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Transfer pengetahuan membuat tim internal makin tajam membaca laporan dan mengambil keputusan cepat. Latihan: durasi praktis bedah kasus triwulanan (kunci: ~30 menit).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Satu lembar memudahkan manajer memfokuskan perhatian dalam 2 menit pertama rapat. Latihan: urutan tampilan terbaik (kunci: aset Merah paling atas).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Checklist validasi 10 poin pada lembar lapangan membutuhkan waktu 2 menit; jika mengisi checklist menurunkan kesalahan pengukuran beban/RPM dari 6 kasus per 40 titik (15%) menjadi 1 kasus per 40 titik (2,5%), akurasi data naik 12,5 poin persen. Latihan: dari 80 pembacaan rutin, berapa jumlah titik yang harus valid agar tingkat kelengkapan checklist mencapai &gt;= 95%? (kunci: &gt;= 76 titik).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Template one-pager alarm yang membatasi isi pada 5 blok informasi kunci memangkas waktu baca supervisor dari 12 menit menjadi 2 menit per laporan; untuk 25 alarm/bulan, ini menghemat 250 menit (4,17 jam kerja supervisor/bulan). Latihan: jika 18 laporan alarm dikirim per bulan dan template menghemat 8 menit per laporan, berapa jam kerja yang dihemat dalam 1 tahun? (kunci: 18 x 8 x 12 / 60 = 28,8 jam/tahun).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Menambahkan 2 teknologi baru hanya layak bila meningkatkan cakupan mode gagal kritis minimal 15%: dari 60% menjadi 78% (+18 poin persen) pada biaya tambahan Rp 45 jt/th. Latihan: jika teknologi baru hanya menambah cakupan 4 mode dari 50 mode gagal kritis (8%), apakah layak bila ambang ekspansi &gt;= 15%? (kunci: tidak layak, cukup optimalkan teknologi eksisting).</p>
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
  <h4>Contoh &amp; latihan</h4><p>Saat serah terima dari Buku 27 ke pemantauan getaran mendalam (Buku 32-34), jika 12 aset menunjukkan gejala harmonik kompleks dari 80 aset yang dipantau (15%), analis fokus mengirim 12 aset tersebut ke studi spektrum lanjutan. Latihan: bila 6 dari 40 pompa mengalami kenaikan getaran namun hanya 2 yang lolos ambang Merah dengan pola spektrum tidak jelas, berapa persen kasus yang perlu eskalasi spesialis? (kunci: 2/40 = 5%).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Integrasi satu rumpun. Sumber: Palmer (2019), Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Kaitan ke Buku 32-41 (Teknologi PdM Rinci)</h3></summary>
  <p><strong>Catatan:</strong> Peta jalan memperdalam fisika getaran, oli, termografi, dan ultrasonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui ke mana belajar teknis alat ukur lebih dalam.</p>
  <h4>Poin bahasan</h4><p>Buku 27 mengatur arsitektur keputusan; Buku 32-41 mengupas spektrum dan metode ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kedua kelompok sesuai peran kerja di pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kuasai dulu alur penutupan loop. (2) Lanjutkan ke Buku 32-41 sesuai alat pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran efektivitas CMMS sebelum dan sesudah integrasi CBM: waktu terbit WO dari alarm turun dari 120 jam menjadi 24 jam (-80%), sementara rasio backlog siap eksekusi naik dari 45% menjadi 85%. Latihan: jika sebelumnya pembuatan WO dari laporan PDF butuh 96 jam dan setelah otomasi hanya 16 jam, hitung persentase penghematan waktu respons (kunci: (96-16)/96 x 100% = 83,3%).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Transisi belajar lintas rumpun. Sumber: ISO 17359:2018, Klausul 4-8.</p>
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
  <h4>Contoh &amp; latihan</h4><p>Kesiapan pabrik sebelum TA memerlukan 100% aset Merah memiliki paket kerja dan suku cadang siap; bila 18 dari 20 aset Merah siap pada H-30, tingkat kesiapan TA baru 90% dengan 2 paket darurat masih harus dikejar. Latihan: jika ada 15 temuan CBM besar menjelang TA dan 12 sudah memiliki material di gudang, berapa persen kesiapan material saat ini? (kunci: 12/15 x 100% = 80%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 27 secara tuntas.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Buku 27. Sumber: ISO 17359:2018; Gulati (2020).</p>
  </details>
</details>


<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>International Organization for Standardization. (2018).</strong> <em>ISO 17359:2018: Condition monitoring and diagnostics of machines - General guidelines</em>. Geneva: ISO. <a href="https://cdn.standards.iteh.ai/samples/71194/c551f4c170654bb19be2ee017d144969/ISO-17359-2018.pdf">https://cdn.standards.iteh.ai/samples/71194/c551f4c170654bb19be2ee017d144969/ISO-17359-2018.pdf</a></li>
  <li><strong>Gulati, R. (2020).</strong> <em>Maintenance and Reliability Best Practices</em> (3rd ed.). South Norwalk, CT: Industrial Press. ISBN <code>978-0-8311-3647-5</code>. <a href="https://books.google.com/books/about/Maintenance_and_Reliability_Best_Practic.html?id=Uqw0yAEACAAJ">https://books.google.com/books/about/Maintenance_and_Reliability_Best_Practic.html?id=Uqw0yAEACAAJ</a></li>
  <li><strong>Palmer, R. D. (Doc). (2019).</strong> <em>Maintenance Planning and Scheduling Handbook</em> (4th ed.). New York, NY: McGraw-Hill Education. ISBN <code>978-1-260-13528-2</code>. <a href="https://www.mheducation.com/highered/mhp/product/maintenance-planning-scheduling-handbook-4th-edition.html">https://www.mheducation.com/highered/mhp/product/maintenance-planning-scheduling-handbook-4th-edition.html</a></li>
</ol>
