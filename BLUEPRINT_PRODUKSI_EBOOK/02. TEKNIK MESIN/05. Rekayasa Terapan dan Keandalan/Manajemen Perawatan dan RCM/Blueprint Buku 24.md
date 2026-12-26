<h1>Blueprint Buku 24 — CMMS/EAM: Data Induk, Work Order, dan Alur Kerja</h1>

<p><strong>Bidang:</strong> 02 — Teknik Mesin<br>
<strong>Cabang:</strong> Rekayasa Terapan dan Keandalan<br>
<strong>Rumpun:</strong> Manajemen Perawatan dan RCM<br>
<strong>Nomor / Berkas:</strong> Buku 24 — <code>Blueprint Buku 24.md</code><br>
<strong>Judul:</strong> CMMS/EAM: Data Induk, Work Order, dan Alur Kerja<br>
<strong>Target Pembaca:</strong> Admin CMMS/EAM, <em>data steward</em>, perencana perawatan, supervisor bengkel, manajer pemeliharaan, dan tim transformasi digital pabrik.<br>
<strong>Prasyarat:</strong> Pemahaman dasar tugas perawatan preventif/korektif dan klasifikasi peralatan mekanik pabrik.</p>

<p><strong>Tujuan Buku:</strong> Menyediakan panduan praktis merancang, memilih, membangun data induk, memigrasikan, mengoperasikan, dan mengaudit sistem <em>Computerized Maintenance Management System</em> (CMMS) / <em>Enterprise Asset Management</em> (EAM)—mulai dari hierarki aset berbasis ISO 14224, standar penamaan dan eBOM, siklus hidup <em>work order</em>, integrasi <em>purchasing</em> dan <em>storeroom</em>, implementasi <em>mobile CMMS</em>, pelaporan operasional, hingga tata kelola data jangka panjang.</p>

<p><strong>Batas Cakupan:</strong> Computerized maintenance management system / enterprise asset management: pemilihan sistem (fitur versus kebutuhan); hierarchy aset dan BOM; equipment master data; siklus work order (permintaan → perencanaan → pelaksanaan → verifikasi); integrasi dengan purchasing dan storeroom; mobile CMMS; laporan dan dashboard. TIDAK membahas analisis data kondisi dan PDM (milik rumpun Perawatan Prediktif dan Condition Monitoring di cabang ini), tidak membahas KPI dan metrik perawatan (milik Buku 25 (Rekayasa Terapan dan Keandalan)), dan tidak membahas cybersecurity sistem industri (di luar cakupan seri ini).</p>

<h2>Daftar Bab Buku 24</h2>
<ol>
<li>Bab 1: Peran Strategis CMMS dan EAM dalam Organisasi Perawatan</li>
<li>Bab 2: Seleksi Sistem CMMS/EAM: Fitur versus Kebutuhan Nyata</li>
<li>Bab 3: Prinsip Hierarki Aset Berbasis Standar ISO 14224</li>
<li>Bab 4: Standar Penamaan, Tagging, dan Pengkodean Peralatan</li>
<li>Bab 5: Equipment Master Data dan Bill of Materials (BOM)</li>
<li>Bab 6: Pembersihan, Rekonsiliasi, dan Migrasi Data Awal</li>
<li>Bab 7: Alur Kerja Work Request dan Penyaringan Awal (Gatekeeping)</li>
<li>Bab 8: Siklus Hidup Work Order: Perencanaan hingga Penutupan</li>
<li>Bab 9: Pemodelan Job Plan dan Standard Task List di CMMS</li>
<li>Bab 10: Pengelolaan Jadwal PM dan Meter di Dalam CMMS</li>
<li>Bab 11: Manajemen Kalender, Shift, dan Kapasitas Sumber Daya</li>
<li>Bab 12: Integrasi CMMS/EAM dengan Purchasing dan Storeroom</li>
<li>Bab 13: Integrasi CMMS dengan Otomasi, IoT, dan Data Meter</li>
<li>Bab 14: Mobile CMMS dan Adopsi Teknisi Lapangan</li>
<li>Bab 15: Laporan Operasional dan Dashboard CMMS/EAM</li>
<li>Bab 16: Tata Kelola Data (Data Governance) dan Hak Akses</li>
<li>Bab 17: Peta Jalan Implementasi dan Peluncuran CMMS/EAM</li>
<li>Bab 18: Pemecahan Masalah Umum dan Peningkatan Kematangan</li>
<li>Bab 19: Studi Kasus Terapan dan Peta Integrasi Rumpun</li>
</ol>

<details>
<summary><h2>Bab 1: Peran Strategis CMMS dan EAM dalam Organisasi Perawatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan sistem informasi perawatan (CMMS/EAM) sebagai tulang punggung pencatatan data, alur kerja, dan pengendalian biaya aset.</p>
  <details>
  <summary><h3>A. Membedakan CMMS dan EAM Berdasarkan Skala Kebutuhan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ruang lingkup fungsional antara CMMS operasional dan platform EAM lintas perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan pabrik tunggal versus multi-lokasi ke kategori perangkat lunak yang tepat.</p>
  <h4>Poin bahasan</h4><p>CMMS fokus pada work order, PM, suku cadang lokal, dan riwayat aset; EAM memperluas cakupan ke manajemen siklus hidup finansial, pengadaan terpusat, multi-site, kepatuhan regulasi, dan integrasi ERP.</p>
  <h4>Definisi &amp; notasi</h4><p><em>CMMS</em> (<em>Computerized Maintenance Management System</em>): perangkat lunak operasional pengelolaan WO, PM, dan stok MRO lokal; <em>EAM</em> (<em>Enterprise Asset Management</em>): platform lintas lokasi untuk siklus hidup aset dan integrasi keuangan ERP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan ruang lingkup: `CMMS` (eksekusi pemeliharaan & gudang MRO lokal) vs `EAM` (portofolio aset end-to-end dari kapitalisasi, depresiasi, pemeliharaan, hingga pelepasan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik manufaktur satu lokasi dengan 40 teknisi cukup memakai CMMS modular, sedangkan jaringan pembangkit dengan 8 unit butuh EAM terintegrasi ERP. Latihan: klasifikasikan 6 kebutuhan fitur perusahaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur cybersecurity industri maupun ERP akuntansi umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seleksi sistem pada Bab 2 dan tata kelola data Bab 3. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Membeli suite EAM mahal untuk pabrik kecil sehingga 70% fiturnya tidak pernah terpakai.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa Data Induk Menentukan Keberhasilan Implementasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kualitas perangkat lunak tidak dapat menutup kekurangan struktur data aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan empat pilar data induk CMMS (where, what, work, parts) beserta konsekuensi data buruk.</p>
  <h4>Poin bahasan</h4><p>Functional location (di mana aset berada); asset record (unit apa yang terpasang); PM task list (pekerjaan apa yang dijadwalkan); BOM suku cadang (komponen apa yang dipakai); kode kegagalan/penyebab standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat pilar data induk: <em>Functional Location</em> (posisi), <em>Asset Record</em> (unit fisik), <em>Task List</em> (prosedur kerja), dan <em>BOM</em> (daftar suku cadang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan data: `Work Order` menarik konteks lokasi dari `Functional Location`, sejarah dari `Asset`, langkah dari `Job Plan`, dan suku cadang dari `BOM`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua pompa identik di tag ganda menyebabkan separuh histori perbaikan masuk ke record A dan separuhnya ke record B sehingga analisis Weibull keliru. Latihan: petakan 4 pilar data untuk 1 mesin kompresor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemodelan keandalan Weibull (Buku 23 dan rumpun Teknik Keandalan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 4 mengenai hierarki aset dan Bab 5 mengenai master data. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Melakukan migrasi spreadsheet kotor secara langsung ke sistem baru dengan harapan 'nanti dirapikan di jalan'.</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan Kesiapan Proses Sebelum Otomasi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah otomatisasi kekacauan proses kerja yang belum disepakati tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kematangan alur kerja perawatan sebelum mengonfigurasi modul CMMS/EAM.</p>
  <h4>Poin bahasan</h4><p>Prinsip proses-dahulu-baru-perangkat-lunak; kesiapan disiplin permintaan kerja, peran planner, tata tertib gudang, dan standar penutupan tiket; kesenjangan antara kondisi saat ini dan target.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Process readiness</em>: tingkat kematangan alur permintaan, peran planner, tata tertib gudang, dan standar tutup tiket sebelum otomasi perangkat lunak dimulai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa kesiapan (Skor 1–5): (1) daftar aset diverifikasi fisik; (2) peran planner/supervisor jelas; (3) kode prioritas disepakati; (4) alur pengeluaran suku cadang tercatat; (5) dukungan pimpinan aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik yang belum punya peran planner tidak akan otomatis teratur hanya karena membeli CMMS berbasis cloud. Latihan: beri skor kesiapan 5 area untuk bengkel simulasi dan tentukan 2 perbaikan awal.</p>
  <h4>Batas Cakupan</h4><p>Metodologi manajemen perubahan korporat dibahas secara terpisah di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menentukan urutan fase implementasi pada Bab 17–18. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan seluruh modul sekaligus (mobile, analitik, pengadaan otomatis) pada tim yang baru beralih dari kertas.</p>
  </details>

  <details>
  <summary><h3>D. Batas Antara CMMS, SCADA, ERP, dan Sistem PDM</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kejelasan sumber kebenaran tunggal (*single source of truth*) lintas sistem pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan sistem mana yang memegang data utama untuk aset, jam operasi, pembelian, dan sinyal getaran.</p>
  <h4>Poin bahasan</h4><p>Pembagian peran: SCADA/DCS (telemetri & alarm waktu nyata), CMMS/EAM (hierarki aset, WO, histori perbaikan), ERP (buku besar biaya, PO, faktur), PDM (spektrum getaran & tren oli).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Single source of truth</em>: prinsip bahwa setiap objek data (aset, meter aktual, transaksi PO, sinyal spektrum) hanya memiliki satu sistem pemilik resmi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip kepemilikan data: `Asset Master & WO` di CMMS; `Keuangan & Pembayaran` di ERP; `Hour Meter Aktual` dari SCADA ke CMMS; `Diagnosis Spektrum` di PDM (hanya tiket tindak lanjut ke CMMS).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal vibrasi mentah tetap tersimpan di perangkat lunak getaran, sedangkan CMMS hanya menerima work request terprioritas saat batas peringatan terlewati. Latihan: petakan 8 objek data ke sistem pemilik tunggal.</p>
  <h4>Batas Cakupan</h4><p>Analisis sinyal PDM dibahas di rumpun Perawatan Prediktif; keamanan jaringan OT di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan arsitektur integrasi pada Bab 12 dan Bab 13. Sumber: [S1] Pardus Consulting; [S3] Spartakus Technologies.</p>
  <h4>Kesalahan umum</h4><p>Menyalin seluruh data mentah sensor per detik ke database CMMS sehingga kinerja sistem melambat drastis.</p>
  </details>

  <details>
  <summary><h3>E. Indikator Keberhasilan Sistem CMMS/EAM</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tolok ukur adopsi sistem tanpa mengulang pembahasan KPI perawatan Buku 25.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memantau tingkat adopsi data dan kualitas transaksi CMMS pasca-peluncuran.</p>
  <h4>Poin bahasan</h4><p>Persentase aset berdata lengkap; rasio WO yang memiliki kode kegagalan/penyebab terisi; ketepatan waktu input jam kerja; rasio work request disaring sesuai SLA; penurunan duplikasi master.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik kesehatan CMMS: persentase kelengkapan atribut aset, rasio WO ber-kode PCR, ketepatan waktu pencatatan jam, dan tingkat duplikasi data induk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokus metrik Buku 24 adalah *kesehatan data dan kepatuhan alur kerja sistem*, bukan KPI keandalan mesin (MTBF/MTTR/OEE merupakan cakupan Buku 25).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 94% tiket korektif tertutup kini memuat kode *problem–cause–remedy* dan referensi tag aset spesifik (naik dari 35% saat go-live). Latihan: rancang 5 indikator audit kualitas data CMMS bulanan.</p>
  <h4>Batas Cakupan</h4><p>Rumus dan tolok ukur MTBF, MTTR, wrench time, OEE, dan TEEP dibahas lengkap di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan pemantauan tata kelola pada Bab 16 dan evaluasi pasca-implementasi Bab 18. Sumber: [S2] Sharecat; [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mengukur sukses CMMS hanya dari jumlah tiket yang dibuat tanpa memeriksa kelengkapan isi penutupannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Seleksi Sistem CMMS/EAM: Fitur versus Kebutuhan Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu evaluasi vendor secara objektif agar pilihan perangkat lunak selaras dengan skala operasi, anggaran, dan kesiapan IT.</p>
  <details>
  <summary><h3>A. Menyusun Daftar Kebutuhan Fungsional Berdasarkan Alur Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan masalah harian perawatan menjadi spesifikasi evaluasi vendor yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan kebutuhan wajib (*must-have*), penting (*should-have*), dan tambahan (*nice-to-have*).</p>
  <h4>Poin bahasan</h4><p>Kebutuhan inti: struktur hierarki bertingkat, alur WO berstatus, penjadwalan PM berbasis waktu/meter, BOM & reservasi gudang, aplikasi mobile offline, ekspor laporan terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori kebutuhan fungsional: <em>must-have</em> (syarat lulus gugur), <em>should-have</em> (bobot tinggi), dan <em>nice-to-have</em> (opsional tambahan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pembobotan kebutuhan: `Must-Have` (syarat lulus gugur), `Should-Have` (bobot 3), `Nice-to-Have` (bobot 1). Hindari daftar ratusan fitur generik dari brosur vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi fasilitas area tambang terpencil tanpa sinyal stabil, mode *offline mobile sync* masuk kategori wajib (*must-have*). Latihan: susun 10 kebutuhan terprioritas untuk pabrik pilihan Anda.</p>
  <h4>Batas Cakupan</h4><p>Aspek negosiasi hukum kontrak perangkat lunak korporat berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penyusunan skrip demo vendor pada Bab 2C. Sumber: [S2] Sharecat; [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Memilih perangkat lunak karena tampilan dashboard memukau padahal tidak mendukung pencatatan hierarki *functional location*.</p>
  </details>

  <details>
  <summary><h3>B. Evaluasi Model Deployment: Cloud SaaS vs On-Premise</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan implikasi operasional, biaya, dan aksesibilitas kedua arsitektur hosting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang biaya kepemilikan total (TCO) 3–5 tahun antara langganan cloud dan instalasi server lokal.</p>
  <h4>Poin bahasan</h4><p>Cloud SaaS (biaya berlangganan OPEX, pembaruan otomatis, akses lintas lokasi mudah); On-premise (CAPEX server, kontrol penuh lokal, beban tim IT internal); aspek ketersediaan jaringan dan pencadangan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{TCO}_{\text{SaaS}}$ dan $\text{TCO}_{\text{OnPrem}}$: biaya kepemilikan total 3–5 tahun mencakup lisensi/langganan, server, implementasi, integrasi, dan operasional TI.</p>
  <h4>Rumus &amp; prosedur</h4><p>TCO 5 tahun: $\text{TCO}_{\text{SaaS}} = \text{Implementasi} + 5\times(\text{Lisensi}+\text{Integrasi})$; $\text{TCO}_{\text{OnPrem}} = \text{Lisensi}+\text{Server}+\text{Implementasi}+5\times(\text{Maintenance}+\text{Operasi IT})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perusahaan dengan tim IT kecil umumnya memperoleh TCO lebih rendah dan peluncuran lebih cepat di model Cloud SaaS dibanding merawat server sendiri. Latihan: bandingkan komponen biaya 5 tahun kedua model.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi enkripsi, firewall, atau standar cybersecurity industri (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4><p>Mendukung pengambilan keputusan akhir Bab 2D. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan harga lisensi tahun pertama sambil melupakan biaya server, backup, dan staf IT pendukung.</p>
  </details>

  <details>
  <summary><h3>C. Merancang Skrip Demo Terstandar (Scripted Vendor Demo)</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan sesi presentasi vendor agar menampilkan alur kerja nyata pabrik, bukan skenario pemasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun skenario uji langsung mulai dari permintaan kerusakan, reservasi part, eksekusi mobile, hingga penutupan tiket.</p>
  <h4>Poin bahasan</h4><p>Kewajiban setiap vendor mendemonstrasikan dataset contoh yang sama (misal 1 pompa, 1 BOM, 1 jadwal PM, 1 kerusakan mendadak); penilaian kecepatan klik dan kemudahan adopsi teknisi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Scripted vendor demo</em>: pengujian langsung skenario kerja identik antar-vendor menggunakan data uji nyata pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor demo 1–5 per langkah skenario: (1) cari tag aset dari hierarki; (2) buat work request; (3) ubah jadi WO dan cek stok part; (4) selesaikan di layar HP; (5) tarik riwayat biaya aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim meminta vendor melakukan perbaikan kesalahan input meter secara langsung di layar; dua vendor gagal memberi jejak audit yang jelas. Latihan: buat 6 langkah skrip demo wajib.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyebut merek komersial sebagai rekomendasi tunggal.</p>
  <h4>Keterkaitan</h4><p>Menurunkan risiko kejutan fungsional setelah kontrak ditandatangani. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan vendor menampilkan presentasi slide generik berjam-jam tanpa menguji transaksi nyata.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Kemampuan Migrasi Data dan Antarmuka Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Memastikan data perusahaan mudah diimpor saat mulai dan tidak terkunci di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dukungan template unggah massal (*load sheets*), validasi kesalahan, dan ekspor terbuka (CSV/API).</p>
  <h4>Poin bahasan</h4><p>Dukungan format muat massal (`CSV`/`Excel`); validasi otomatis sebelum masuk produksi; hak akses API untuk integrasi masa depan; jaminan kepemilikan dan ekspor data penuh saat kontrak berakhir.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Load sheet</em>: template impor massal tervalidasi (`CSV`/`Excel`); interoperabilitas API: kemampuan pertukaran dan ekspor penuh data milik perusahaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertanyaan wajib: 'Berapa lama dan bagaimana cara mengekspor seluruh histori WO, lampiran foto, dan BOM jika kami berpindah sistem 5 tahun lagi?'</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: platform menyediakan *sandbox staging* sehingga skrip uji unggah dapat mendeteksi tag duplikat dan record yatim (*orphan*) sebelum *go-live*. Latihan: susun daftar periksa 5 syarat interoperabilitas.</p>
  <h4>Batas Cakupan</h4><p>Implementasi kode integrasi API mendalam tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengait ke proses migrasi data induk Bab 6. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Melupakan klausul ekspor data sehingga seluruh riwayat perawatan tertahan di sistem lama saat ingin migrasi.</p>
  </details>

  <details>
  <summary><h3>E. Matriks Keputusan Seleksi dan Penilaian Risiko Vendor</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hasil evaluasi fungsional, biaya, dukungan lokal, dan migrasi menjadi rekomendasi transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel skoring terbobot untuk mempresentasikan rekomendasi akhir kepada manajemen.</p>
  <h4>Poin bahasan</h4><p>Kriteria bobot tipikal: kesesuaian fungsional (35%), kemudahan pakai teknisi (20%), TCO 5 tahun (20%), dukungan lokal & pelatihan (15%), integrasi/migrasi (10%).</p>
  <h4>Definisi &amp; notasi</h4><p>$S_v = \sum w_j s_{vj}$: skor total terbobot vendor $v$, dengan bobot kriteria $w_j$ ($\sum w_j = 1$) dan nilai evaluasi $s_{vj}$ (skala 1–5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor total terbobot: $S_v = \sum w_j s_{vj}$, dengan $\sum w_j = 1$. Tambahkan uji sensitivitas bobot untuk memastikan peringkat teratas tidak rapuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vendor B unggul tipis dari Vendor A karena waktu respons dukungan teknis lokal dalam Bahasa Indonesia dan alur mobile lebih ringkas. Latihan: hitung skor terbobot 3 kandidat vendor dari tabel simulasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum tender pengadaan publik.</p>
  <h4>Keterkaitan</h4><p>Menutup fase seleksi Bab 2 dan membuka perancangan struktur data Bab 3–4. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Memilih opsi termurah tanpa menghitung potensi kegagalan adopsi akibat antarmuka rumit dan dukungan teknis lemah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Prinsip Hierarki Aset Berbasis Standar ISO 14224</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membangun pohon struktur lokasi dan peralatan yang seragam agar biaya serta kegagalan dapat diagregasi secara tepat.</p>
  <details>
  <summary><h3>A. Sembilan Tingkat Taksonomi ISO 14224</h3></summary>
  <p><strong>Catatan:</strong> Memahami struktur standar internasional untuk mengelompokkan fasilitas hingga suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan fasilitas industri ke dalam sembilan tingkat taksonomi ISO 14224 secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Tingkat 1–5 (konteks lokasi/proses: *industry, business category, installation, plant/unit, section/system*); Tingkat 6–9 (rincian peralatan: *equipment unit, subunit, maintainable item, part*).</p>
  <h4>Definisi &amp; notasi</h4><p>Taksonomi ISO 14224: sembilan tingkat hierarki dari industri/instalasi (Tingkat 1–5) hingga unit peralatan, subunit, <em>maintainable item</em>, dan suku cadang (Tingkat 6–9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip pelaporan: kegagalan dicatat pada *equipment unit* (Level 6) dengan identifikasi *subunit* (Level 7) dan *maintainable item* (Level 8) yang mengalami kerusakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh fasilitas gas: Site (Onshore Gas Plant) → System (Gas Compression) → Train (HP Compression) → Equipment Unit (Compressor `K-1001A`) → Maintainable Item (Mechanical Seal). Latihan: petakan 1 unit pompa pendingin ke 6 tingkat bawah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas seluruh tabel kode kelas peralatan lampiran ISO 14224 secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Fondasi struktural bagi pembedaan functional location vs asset di Bab 4. Sumber: [S1] Pardus Consulting; [S2] Sharecat; [S3] Spartakus Technologies.</p>
  <h4>Kesalahan umum</h4><p>Membuat seluruh suku cadang kecil (baut, ring, O-ring) sebagai node hierarki aset mandiri sehingga basis data membengkak tak terkendali.</p>
  </details>

  <details>
  <summary><h3>B. Membedakan Functional Location dan Physical Asset</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan konsep 'posisi kerja di pabrik' dari 'mesin fisik yang terpasang'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan memisahkan *functional location* (FLOC) dan *equipment/asset record* saat terjadi pertukaran unit (*rotables*).</p>
  <h4>Poin bahasan</h4><p>FLOC menjawab **di mana** posisi layanan dan menyimpan biaya/downtime proses; Asset record menjawab **apa** unit fisik bernomor seri yang sedang terpasang dan membawa riwayat perbaikannya saat dipindah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Functional Location</em> (FLOC): node posisi layanan tetap di pabrik; <em>Physical Asset</em> (<em>rotable</em>): peralatan fisik bernomor seri yang dapat dipindah dan membawa riwayat perbaikannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pertukaran: saat motor `MTR-042` dilepas dari lokasi `FL-PMP-101` untuk perbaikan bengkel dan diganti `MTR-088`, histori produksi tetap di lokasi sedangkan histori bantalan mengikuti masing-masing motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor cadangan yang berputar di 3 pompa berbeda tetap menyimpan riwayat perbaikan lilitan lengkap di satu catatan aset fisiknya. Latihan: gambarkan skema perpindahan 1 unit gearbox cadangan.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan pencatatan depresiasi akuntansi atas aset tetap mengikuti kebijakan ERP.</p>
  <h4>Keterkaitan</h4><p>Mencegah hilangnya data keandalan saat komponen besar dirotasi. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan lokasi dan nomor seri menjadi satu teks sehingga saat mesin diganti seluruh riwayat lama tercampur.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan Batas Akhir Kedalaman Hierarki (Stop Level)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan di tingkat mana struktur aset harus berhenti dan beralih ke Bill of Materials.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan batas kedalaman agar hierarki mudah dinavigasi sekaligus cukup rinci untuk analisis keandalan.</p>
  <h4>Poin bahasan</h4><p>Register aset berhenti di tingkat *maintainable item* (titik perencanaan kerja, pencatatan gagal, dan pergantian suku cadang); suku cadang konsumsi ditempatkan di BOM (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Stop level</em>: batas akhir kedalaman pohon aset (<em>maintainable item</em>), di mana rincian suku cadang selanjutnya disimpan di BOM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga uji *maintainable item*: (1) apakah sering mendapat WO terpisah; (2) apakah perlu dilacak sejarah kegagalannya; (3) apakah dapat diperbaiki/diganti sebagai modul. Jika tidak, cukup masuk BOM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan dan seal masuk BOM unit pompa, sementara motor penggerak dan gearbox masing-masing menjadi catatan aset tersendiri di bawah sistem pompa. Latihan: tentukan status (Node vs BOM) untuk 8 komponen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas taksonomi manajemen aset finansial tingkat portofolio korporat (Buku 42).</p>
  <h4>Keterkaitan</h4><p>Menjaga keseimbangan keterincian antara hierarki Bab 4 dan BOM Bab 5. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Membuat struktur 10 tingkat terlalu dalam sehingga teknisi kesulitan menemukan lokasi yang tepat saat membuat laporan kerusakan.</p>
  </details>

  <details>
  <summary><h3>D. Menetapkan Batas Peralatan (Equipment Boundary) yang Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perbedaan penempatan komponen bantu antar-area pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan aturan batas peralatan (*boundary diagram*) untuk kelas aset umum seperti pompa, kompresor, dan motor.</p>
  <h4>Poin bahasan</h4><p>Apakah kopling, panel lokal, atau katup isolasi ikut unit penggerak atau unit digerakkan; dokumentasi aturan *in-boundary* dan *out-of-boundary* per kelas mesin.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Equipment boundary diagram</em>: aturan batas resmi komponen mana yang termasuk dalam (<em>in-boundary</em>) atau di luar (<em>out-of-boundary</em>) suatu unit peralatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan konsisten: terapkan definisi batas yang sama pada seluruh aset dalam satu kelas agar metrik perbandingan keandalan antar-unit tetap adil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kopling fleksibel disepakati selalu berada dalam batas `Equipment Unit` pompa (bukan motor) dan diterapkan seragam di seluruh 120 pompa pabrik. Latihan: tetapkan batas untuk satu paket *blower–belt–motor*.</p>
  <h4>Batas Cakupan</h4><p>Detail kode batas spesifik per industri minyak-gas merujuk standar ISO 14224 asli.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsistensi hierarki dengan akurasi analisis kegagalan Bab 15. Sumber: [S1] Pardus Consulting; [S3] Spartakus Technologies.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gearbox sebagai node terpisah di Lini 1 namun menempelkannya sebagai sub-komponen di Lini 2.</p>
  </details>

  <details>
  <summary><h3>E. Tata Kelola Perubahan Hierarki Saat Modifikasi Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keutuhan pohon aset seiring pemasangan mesin baru, relokasi, atau pemensiunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun alur *change control* resmi untuk menambah, memindahkan, atau menonaktifkan record aset.</p>
  <h4>Poin bahasan</h4><p>Prosedur commissioning (pendaftaran tag baru dari P&ID resmi); relokasi unit; status `DECOMMISSIONED` (jangan pernah menghapus permanen aset yang sudah punya histori WO dan biaya).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Asset status</em>: kode siklus hidup record (`ACTIVE`, `IDLE`, `RETIRED`/`DECOMMISSIONED`); larangan penghapusan permanen record berriwayat WO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur perubahan: permintaan *asset change* → verifikasi P&ID/gambar lapangan → pengecekan tidak ada tag duplikat → persetujuan *CMMS owner* → pembaruan status dan nonaktifkan PM terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa `P-204B` yang dibongkar permanen diberi status `RETIRED`, jadwal PM-nya ditutup, tetapi riwayat 5 tahunnya tetap utuh untuk audit. Latihan: rancang checklist *asset retirement* 5 langkah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen perubahan teknik (MOC) keselamatan proses penuh.</p>
  <h4>Keterkaitan</h4><p>Menjamin kebersihan data berkelanjutan yang diaudit pada Bab 16. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris aset lama sehingga seluruh work order dan laporan biaya historis menjadi tautan rusak (*orphaned*).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Standar Penamaan, Tagging, dan Pengkodean Peralatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan konvensi penulisan nama, kode tag, dan klasifikasi agar pencarian aset cepat dan bebas duplikasi.</p>
  <details>
  <summary><h3>A. Konvensi Tag Number yang Unik dan Bermakna</h3></summary>
  <p><strong>Catatan:</strong> Merancang sistem pengkodean unik satu-ke-satu antara label fisik lapangan dan record sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi atau merancang aturan penamaan tag peralatan dari gambar P&ID dan daftar peralatan listrik.</p>
  <h4>Poin bahasan</h4><p>Perbedaan *smart tag* (menyimpan info area/jenis, misal `P-101A`) vs *non-intelligent ID*; keunikan mutlak tanpa spasi/simbol aneh; konsistensi label fisik di mesin dengan teks di CMMS.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tag number</em>: pengenal alfanumerik unik satu-ke-satu antara label fisik mesin dan catatan di CMMS (pola `[AREA]-[JENIS]-[NO][SUFFIX]`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola penamaan contoh: `[AREA]-[KODE_JENIS]-[NO_URUT][SUFFIX]`, misal `UTL-PMP-0101A` (pompa A area utilitas). Terapkan huruf kapital semua tanpa variasi ejaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ejaan berbeda seperti `PMP-101`, `P 101`, dan `Pump-101` membuat pencarian gagal dan memicu pembuatan tiket ganda. Latihan: seragamkan 8 nama peralatan acak ke satu pola baku.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penomoran gambar P&ID atau standar kelistrikan IEC terperinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembuatan indeks pabrik (*plant index*) pada Bab 6. Sumber: [S2] Sharecat; [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kode posisi yang panjang dan rapuh sehingga setiap kali mesin dipindah lintas area tag harus diganti total.</p>
  </details>

  <details>
  <summary><h3>B. Standar Deskripsi Aset (Noun–Modifier Format)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh deskripsi tertulis seragam sehingga pengelompokan dan filter laporan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pola `KATA BENDA, PENGUBAH, LOKASI/KAPASITAS` pada setiap record aset baru.</p>
  <h4>Poin bahasan</h4><p>Larangan awalan tak seragam ('Pompa air...', 'Air pompa...', 'Water pump...'); penggunaan kamus kata benda tunggal baku (misal `POMPA, SENTRIFUGAL, AIR PENDINGIN`).</p>
  <h4>Definisi &amp; notasi</h4><p>Format <em>Noun–Modifier</em>: konvensi penulisan deskripsi terstruktur (`KATA BENDA, PENGUBAH, SPESIFIKASI`) untuk memudahkan pencarian dan filter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format deskripsi: `<NOUN>, <MODIFIER>, <FUNGSIONAL/SPEC>` maksimal 40–60 karakter agar muat rapi di layar ponsel teknisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `MOTOR, INDUKSI, 3-FASA, 75KW, POMPA FEED` jauh lebih mudah difilter dibanding 'Motor penggerak pompa feed besar'. Latihan: ubah 6 deskripsi bebas ke format *noun-modifier*.</p>
  <h4>Batas Cakupan</h4><p>Standardisasi deskripsi suku cadang MRO dibahas khusus pada Bab 5C.</p>
  <h4>Keterkaitan</h4><p>Mempercepat navigasi teknisi di aplikasi mobile Bab 14. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan setiap departemen menulis nama mesin dalam bahasa campuran Indonesia–Inggris sesuka hati.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi Equipment Class dan Parent–Child Rules</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan aset berdasarkan jenis teknis untuk mempermudah analisis perbandingan kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan `Equipment Class` standar agar laporan kerusakan dan templat PM dapat ditarik per kategori mesin.</p>
  <h4>Poin bahasan</h4><p>Hubungan induk–anak (*parent–child*) yang sah; contoh kelas `PUMP-CENT`, `MTR-ELEC`, `GEARBOX`, `VLV-CTRL`; larangan melompati level wajib atau memutar hubungan melingkar (*circular reference*).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Equipment class</em>: pengelompokan jenis teknis terkunci (misal `PUMP-CENT`, `MTR-ELEC`) yang menjadi induk aturan <em>parent–child</em> dan templat kode PCR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan validasi: setiap `Equipment Unit` wajib memiliki tepat satu `Parent FLOC` dan tepat satu `Equipment Class` dari daftar terkunci (*drop-down*, bukan teks bebas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh 45 pompa sentrifugal diberi kelas `PUMP-CENT` sehingga manajer dapat membandingkan rata-rata biaya perawatan per kelas lintas pabrik. Latihan: petakan 6 aset ke kelas standar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas taksonomi finansial neraca perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hierarki Bab 3 dengan templat PM generik Buku 23. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kolom teks bebas untuk kelas peralatan sehingga muncul 'Pump', 'Pompa', 'Pumps', dan 'Pmpa'.</p>
  </details>

  <details>
  <summary><h3>D. Aturan Kode Tugas, Disiplin (Trade), dan Prioritas</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan bahasa pengkodean di seluruh tiket permintaan dan work order.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan daftar kode pendek yang saling terpisah untuk jenis pekerjaan, keahlian, dan tingkat prioritas.</p>
  <h4>Poin bahasan</h4><p>Kode jenis WO: `PM` (terjadwal preventif), `CM` (korektif terencana), `EM` (darurat), `PDM` (berbasis kondisi), `CAL` (kalibrasi), `MOD` (modifikasi); kode disiplin: `MEC`, `ELE`, `INS`, `CIV`; prioritas `P1`–`P4` berdasar waktu respons.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode WO (`PM`, `CM`, `EM`, `PDM`, `CAL`, `MOD`), disiplin (`MEC`, `ELE`, `INS`, `CIV`), dan prioritas `P1`–`P4` berbasis waktu respons SLA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisi SLA prioritas berbasis risiko: `P1` darurat K3/henti lini utama (respons segera); `P2` mendesak berisiko tinggi (<24 jam); `P3` terjadwal normal (1–2 minggu); `P4` minor/estetika (sesuai kapasitas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memisahkan `CM` dan `EM` membuat laporan mampu mengukur rasio kerja terencana vs darurat secara bersih. Latihan: tetapkan kode jenis, disiplin, dan prioritas untuk 6 skenario laporan kerusakan.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan indikator kerja reaktif dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan validasi wajib pada formulir tiket Bab 7–8. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan setiap pelapor memilih prioritas `P1/Darurat` untuk semua kerusakan ringan agar cepat ditangani.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Kode Kegagalan (Problem–Cause–Remedy / PCR)</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan struktur pengkodean tutup tiket yang mudah diisi teknisi tetapi kaya nilai analisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel kode kegagalan singkat 3-kolom yang terhubung dengan `Equipment Class`.</p>
  <h4>Poin bahasan</h4><p>Tiga lapisan kode: `Problem` (gejala/mode kegagalan teramati), `Cause` (penyebab akar teridentifikasi), `Remedy` (tindakan perbaikan yang dilakukan); pembatasan 8–15 opsi relevan per kelas aset.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode PCR (<em>Problem–Cause–Remedy</em>): tiga lapis klasifikasi tutup tiket terfilter per kelas aset untuk menangkap gejala, akar penyebab, dan tindakan perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format kode tutup: `PRB` (misal bocor, vibrasi tinggi, macet) → `CAU` (aus normal, kurang pelumas, salah pasang) → `REM` (ganti seal, isi pelumas, alignment ulang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pilihan *drop-down* yang difilter per kelas aset mencegah teknisi melihat ratusan kode tidak relevan (seperti 'bocor oli' saat menutup tiket panel listrik). Latihan: buat tabel PCR ringkas untuk kelas pompa sentrifugal.</p>
  <h4>Batas Cakupan</h4><p>Investigasi RCA mendalam di luar tiket rutin dibahas di rumpun FMEA.</p>
  <h4>Keterkaitan</h4><p>Pemasok data bersih bagi analisis keandalan Bab 15 dan optimasi Buku 23. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menyediakan daftar 200 kode kegagalan tanpa filter kelas sehingga teknisi selalu memilih opsi paling atas ('Lain-lain').</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Equipment Master Data dan Bill of Materials (BOM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan atribut wajib setiap kartu aset serta penyusunan daftar suku cadang (BOM) yang akurat untuk perencanaan kerja.</p>
  <details>
  <summary><h3>A. Atribut Wajib Equipment Master Data (Nameplate & Teknis)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan informasi teknis minimum yang benar-benar diperlukan pada setiap kartu mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar isian wajib (*mandatory fields*) per kelas peralatan tanpa membebani tim input.</p>
  <h4>Poin bahasan</h4><p>Data identitas (tag, deskripsi, kelas, lokasi, status, kritikalitas A/B/C); data teknis (pabrikan, model, nomor seri, tahun pasang, kapasitas/daya/tegangan); data garansi dan pemasok; tautan dokumen gambar/manual.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Mandatory fields</em>: kumpulan atribut wajib kartu aset meliputi identitas, data <em>nameplate</em> teknis, kelas kritikalitas, dan informasi garansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip atribut minimum yang berguna: hanya wajibkan kolom yang benar-benar dipakai untuk perencanaan suku cadang, keselamatan, atau analisis biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kartu motor listrik wajib mencatat kW, RPM, frame size, tegangan, dan kode bantalan depan–belakang agar planner tidak perlu turun lapangan setiap kali memesan bearing. Latihan: rancang spesifikasi field wajib untuk 1 kelas kompresor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur tabel relasional SQL internal aplikasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hierarki Bab 3–4 menjadi paket data siap migrasi Bab 6. Sumber: [S2] Sharecat; [S3] Spartakus Technologies.</p>
  <h4>Kesalahan umum</h4><p>Mewajibkan 50 kolom teknis opsional pada semua jenis aset sehingga banyak data diisi tanda strip '-' demi lolos validasi.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun Equipment Bill of Materials (eBOM) yang Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan setiap unit aset ke daftar suku cadang spesifik yang mungkin diganti atau dipesan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun eBOM terstruktur yang bebas duplikasi antara beberapa mesin serupa.</p>
  <h4>Poin bahasan</h4><p>Konsep *where-used* (satu kode part dapat dipakai di banyak mesin); perbedaan BOM peralatan (*equipment BOM*) vs kit list tugas PM; pemetaan kuantitas terpasang per unit.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Equipment BOM</em> (eBOM): daftar terstruktur suku cadang terpasang pada aset; relasi <em>where-used</em>: indeks balik mesin mana saja yang memakai suatu kode part.</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur baris BOM: `Asset Tag / Class | Item Part No. | Deskripsi Baku | Qty Terpasang | Kategori (Kritis/Pakai/Standar)`. Hindari menulis daftar suku cadang di kolom catatan bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 10 pompa seri identik menautkan ke satu template BOM bersama sehingga saat kode pabrikan bantalan berubah, pembaruan cukup dilakukan satu kali. Latihan: petakan 5 suku cadang umum pompa ke struktur *where-used*.</p>
  <h4>Batas Cakupan</h4><p>Pengendalian tata letak rak dan persediaan gudang penuh di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Mempercepat perencanaan suku cadang pada siklus WO Bab 8 dan integrasi storeroom Bab 12. Sumber: [S3] Spartakus Technologies; [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membuat satu kode part berbeda di gudang untuk komponen bantalan yang sama hanya karena dibeli dari dua pabrikan mesin berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Pembersihan dan Normalisasi Deskripsi Suku Cadang (Part Scrubbing)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan duplikasi katalog suku cadang akibat penulisan tidak konsisten dari berbagai manual OEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi dan menggabungkan kode part duplikat menggunakan pola deskripsi terstruktur.</p>
  <h4>Poin bahasan</h4><p>Pola *Noun–Modifier–Attribute* untuk part (`BEARING, BALL, 6205-2RS, SKF`); identifikasi nomor pabrikan (*OEM part number*) vs nomor manufaktur asli (*manufacturer part number*); penandaan part duplikat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Part scrubbing</em>: proses normalisasi deskripsi suku cadang (`NOUN, MODIFIER, ATTRIBUTE`) dan penggabungan kode duplikat lintas pabrikan OEM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur deduplikasi: tarik katalog → urutkan berdasar spesifikasi inti/dimensi → gabungkan item identik ke satu `Master Item ID` → simpan nomor referensi lama sebagai *alias* untuk pencarian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Bantalan 6205', 'Bearing SKF 6205-2RS', dan 'Ball Brg 6205ZZ' diperiksa fisiknya; item bersegel karet sama digabung jadi satu kode aktif sehingga stok semu hilang. Latihan: bersihkan daftar 8 baris katalog acak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen kategori pengadaan korporat atau akuntansi penilaian stok.</p>
  <h4>Keterkaitan</h4><p>Menjaga keakuratan ketersediaan stok saat integrasi purchasing Bab 12. Sumber: [S3] Spartakus Technologies.</p>
  <h4>Kesalahan umum</h4><p>Menghapus duplikat katalog tanpa memindahkan tautan BOM dan saldo stok aktif terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Menautkan Dokumen Teknik, Sertifikat, dan Manual OEM</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan kartu aset sebagai pintu masuk tercepat bagi teknisi untuk mengakses gambar dan prosedur resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menata struktur tautan dokumen (P&ID, manual OEM, lembar keselamatan, sertifikat uji statutori) langsung pada record aset.</p>
  <h4>Poin bahasan</h4><p>Keunggulan tautan repositori terkendali (*document link*) dibanding mengunggah salinan PDF usang ke setiap WO; pengendalian versi tunggal agar teknisi tidak membaca manual lama.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Controlled document link</em>: tautan tunggal ke repositori dokumen versi terbaru (P&ID, manual OEM, sertifikat uji, LOTO) pada kartu aset.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist lampiran per aset kelas A: (1) manual operasi & perawatan; (2) gambar potongan/exploded view; (3) P&ID terkait; (4) sertifikat inspeksi aktif; (5) tautan prosedur LOTO lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi di lapangan memindai kode QR pada bodi pompa langsung membuka gambar potongan dan daftar torsi baut terbaru tanpa kembali ke kantor. Latihan: susun standar penamaan berkas dokumen aset.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangunan sistem Document Management System (EDMS) skala penuh.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan efisiensi kerja mobile CMMS Bab 14 dan kepatuhan keselamatan. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan file PDF berukuran besar yang berbeda versi di tiap komputer lokal planner.</p>
  </details>

  <details>
  <summary><h3>E. Validasi Lapangan (*Physical Verification / Walkdown*)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan data di layar CMMS sesuai dengan kondisi fisik yang benar-benar terpasang di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan dan mengeksekusi survei lapangan sistematis untuk memverifikasi tag, nameplate, dan kelengkapan hierarki.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara data gambar lama (*as-designed*) dan kondisi aktual pabrik (*as-built*); temuan umum (mesin tambahan tak terdaftar, unit sudah dibongkar, label nameplate hilang).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Physical walkdown</em>: survei verifikasi lapangan untuk mencocokkan kondisi terpasang (<em>as-built</em>) terhadap gambar teknik lama (<em>as-designed</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur walkdown: bawa daftar cetak/tablet per area → verifikasi tag fisik dan foto nameplate → catat selisih *missing/orphan/wrong spec* → pasang label tahan air permanen bila belum ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama walkdown area boiler ditemukan 7 pompa kecil modifikasi yang belum pernah masuk daftar aset serta 3 mesin lama yang sudah dibongkar. Latihan: buat lembar kerja verifikasi walkdown 8 kolom.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup inspeksi ketebalan NDT atau audit keselamatan mekanis mesin.</p>
  <h4>Keterkaitan</h4><p>Langkah terakhir sebelum pemuatan massal data Bab 6. Sumber: [S2] Sharecat; [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai spreadsheet inventaris dari proyek lama tahun 2010 tanpa pernah berjalan melihat mesin fisiknya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pembersihan, Rekonsiliasi, dan Migrasi Data Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu proses teknis memindahkan data terstruktur ke sistem CMMS/EAM baru tanpa membawa masalah lama.</p>
  <details>
  <summary><h3>A. Membangun Indeks Pabrik dan Ekstraksi dari Sumber Otoritatif</h3></summary>
  <p><strong>Catatan:</strong> Menarik daftar aset lengkap dari dokumen terkendali sebagai satu sumber awal yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun *master tag register* gabungan dari P&ID, daftar peralatan listrik/instrumen, dan CMMS lama.</p>
  <h4>Poin bahasan</h4><p>Prioritas sumber: P&ID terbaru dan daftar peralatan berlabel (*instrument/electrical list*) untuk eksistensi unit; CMMS lama untuk riwayat dan catatan lapangan; manual OEM untuk parameter teknis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Master tag register</em>: indeks gabungan seluruh aset bertag dari P&ID, daftar listrik/instrumen, dan CMMS lama yang siap diverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekstraksi: tarik semua sumber ke satu lembar *staging* → seragamkan format tag → tandai sumber asal tiap baris → rekonsiliasi selisih antara gambar dan daftar lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 17.500 item pabrik diekstrak dari 10 area proses dengan melampirkan kolom asal dokumen agar setiap perbedaan mudah ditelusuri balik. Latihan: rekonsiliasi dua tabel kecil (P&ID vs daftar bengkel lama).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan revisi gambar teknik CAD berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip klasifikasi Bab 3 dan konvensi Bab 4. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Mengambil daftar aset hanya dari laporan buku besar keuangan yang tidak mencantumkan tag teknis atau sub-unit.</p>
  </details>

  <details>
  <summary><h3>B. Mendeteksi Duplikat, Record Yatim, dan Atribut Hilang</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pemeriksaan kualitas otomatis sebelum data dimuat ke lingkungan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun aturan pengecekan integritas data untuk menangkap empat kelas kesalahan utama migrasi.</p>
  <h4>Poin bahasan</h4><p>Empat kesalahan klasik: (1) *duplicates* (aset fisik sama tercatat dua kali); (2) *orphans* (aset tanpa *parent FLOC* sah); (3) *invalid tags* (format kode salah); (4) *missing mandatory* (kelas atau status kosong).</p>
  <h4>Definisi &amp; notasi</h4><p>Empat cacat integritas data: <em>duplicate</em> (tag ganda), <em>orphan</em> (tanpa induk sah), <em>invalid tag</em> (melanggar pola), dan <em>missing mandatory</em> (atribut kosong).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporan validasi wajib sebelum unggah: hitung jumlah temuan tiap kategori, tetapkan pemilik penyelesaian (*data steward*), dan wajibkan nol *duplicate/orphan* saat *go-live*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: skrip pengecekan menangkap 23 record motor tanpa *parent FLOC* dan 14 tag ganda akibat perbedaan tanda hubung sebelum pemuatan produksi dilakukan. Latihan: temukan 4 cacat integritas pada tabel 10 baris.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode ETL tingkat lanjut untuk gudang data besar.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan laporan analitik Bab 15. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Melakukan migrasi cepat dengan mengabaikan *warning* data yatim sehingga laporan biaya area kehilangan sebagian pengeluaran.</p>
  </details>

  <details>
  <summary><h3>C. Penyusunan Load Sheets dan Uji Muat (*Test Load*) di Sandbox</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kegagalan migrasi di hari peluncuran melalui simulasi bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan pemuatan data sesuai ketergantungan relasi tabel dan memverifikasinya di lingkungan uji.</p>
  <h4>Poin bahasan</h4><p>Urutan unggah wajib: (1) kode referensi (kelas, disiplin, PCR, prioritas) → (2) *Functional Locations* → (3) *Assets* → (4) katalog *Parts/BOM* → (5) *PM Task Lists* & jadwal → (6) *Open Work Orders*.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Test load</em>: uji coba unggah 5–10% data di lingkungan <em>sandbox</em> sesuai urutan ketergantungan relasi tabel sebelum masuk produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sampel: muat 5–10% data representatif (1 area penuh) ke sandbox → periksa apakah semua relasi induk–anak, BOM, dan kalender PM tampil benar → koreksi *template* → baru jalankan muatan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji muat mengungkap kesalahan satuan frekuensi PM ('hari' terbaca sebagai 'minggu') pada 120 tugas sehingga langsung diperbaiki sebelum masuk produksi. Latihan: urutkan 6 file unggah sesuai dependensi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi database atau backup server produksi.</p>
  <h4>Keterkaitan</h4><p>Mengamankan peluncuran sistem pada Bab 17. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Langsung memuat ribuan baris data ke server produksi tanpa melakukan satu kali pun *test load* di sandbox.</p>
  </details>

  <details>
  <summary><h3>D. Keputusan Strategis Riwayat Lama (*Historical Data Cutover*)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa banyak riwayat work order lama yang layak dipindahkan vs diarsipkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi migrasi histori yang hemat biaya dan tetap menjaga keterlacakan audit.</p>
  <h4>Poin bahasan</h4><p>Tiga opsi umum: (1) *fresh start* (hanya WO terbuka + aset/PM, histori lama disimpan sebagai arsip baca-saja); (2) *summary load* (ringkasan total biaya/gagal per aset); (3) *full migration* (1–3 tahun WO tertutup).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Historical data cutover</em>: strategi pemindahan riwayat kerja lama (<em>fresh start</em>, <em>summary load</em>, atau migrasi parsial 1–3 tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: bila kode aset dan struktur lama sangat berantakan, pilih *open WO + arsip baca-saja* agar tidak mencemari analitik sistem baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perusahaan memindahkan seluruh WO yang masih terbuka dan mengarsipkan 5 tahun histori PDF/CSV lama pada folder terindeks berdasarkan tag baru. Latihan: evaluasi opsi migrasi untuk 2 skenario kualitas data.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persyaratan retensi pajak atau hukum dokumen perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup fase persiapan data menuju operasional harian Bab 7. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memindahkan 10 tahun histori teks bebas kotor yang memakan 4 bulan kerja dan tetap tak bisa dianalisis.</p>
  </details>

  <details>
  <summary><h3>E. Rekonsiliasi Pasca-Migrasi dan Persetujuan Go-Live</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jumlah dan nilai data di sistem baru tepat sama dengan berkas sumber final.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun berita acara verifikasi migrasi (*sign-off*) yang memeriksa hitungan jumlah record dan total nilai.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan tiga angka: total jumlah FLOC/aset aktif, total jadwal PM aktif (termasuk tanggal jatuh tempo berikutnya), dan total nilai saldo stok suku cadang bila ikut bermigrasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Migration sign-off</em>: berita acara rekonsiliasi jumlah record aset, jadwal PM aktif, dan saldo stok sebelum sistem lama dimatikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat *sign-off*: selisih jumlah record harus nol (atau terdokumentasi alasannya) dan 20 sampel acak aset diperiksa langsung di layar oleh perwakilan planner dan supervisor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berita acara memastikan 1.240 aset, 386 jadwal PM aktif, dan 41 WO terbuka tampil identik di layar produksi sebelum akses kertas lama dihentikan. Latihan: buat checklist *go-live readiness* 6 butir.</p>
  <h4>Batas Cakupan</h4><p>Rencana pelatihan pengguna dan dukungan pasca-peluncuran dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang resmi sebelum alur kerja work order harian Bab 7 dijalankan. Sumber: [S2] Sharecat; [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membuka penggunaan sistem produksi secara paralel tanpa menetapkan tanggal batas penghentian pencatatan ganda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Alur Kerja Work Request dan Penyaringan Awal (Gatekeeping)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pintu masuk tunggal seluruh laporan kerusakan agar duplikasi tiket dan prioritas berlebihan dapat ditekan sebelum menjadi work order.</p>
  <details>
  <summary><h3>A. Saluran Tunggal Work Request untuk Semua Pelapor</h3></summary>
  <p><strong>Catatan:</strong> Memusatkan seluruh permintaan perbaikan dari operator dan inspeksi ke satu antrean resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan kebijakan tanpa-tiket-tanpa-kerja (*no WO, no work*) kecuali kondisi darurat K3.</p>
  <h4>Poin bahasan</h4><p>Informasi minimum pelapor (tag aset atau lokasi, gejala singkat, dampak operasi, foto opsional, nama pelapor); manfaat memisahkan *work request* dari *work order* aktif.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Work request</em> (WR): laporan gejala awal dari operator/inspeksi sebelum disaring dan disetujui menjadi <em>work order</em> (WO) resmi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan antrean: operator tidak memilih suku cadang atau teknisi; cukup melapor gejala yang jelas dan urgensi yang jujur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator memindai QR pada pompa bocor dan melampirkan 1 foto dalam 30 detik melalui aplikasi permintaan sederhana. Latihan: rancang formulir *work request* maksimal 6 kolom wajib.</p>
  <h4>Batas Cakupan</h4><p>Penanganan izin kerja keselamatan darurat dibahas pada Buku 70.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang masuk ke penyaringan planner pada Bab 7B. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan permintaan kerja datang lewat WhatsApp, telepon, dan lisan sehingga separuh kerusakan tidak pernah tercatat.</p>
  </details>

  <details>
  <summary><h3>B. Penyaringan dan Pencegahan Duplikasi Tiket</h3></summary>
  <p><strong>Catatan:</strong> Menjaga antrean kerja tetap bersih dari laporan ganda untuk gejala yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur pemeriksaan harian (*triage*) untuk menolak, menggabung, atau menyetujui permintaan baru.</p>
  <h4>Poin bahasan</h4><p>Pengecekan WO terbuka pada tag aset yang sama; penggabungan gejala serupa (*merge duplicate*); pengembalian tiket dengan lokasi kabur ke pelapor untuk dilengkapi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Triage</em>: penyaringan harian permintaan baru oleh planner (`APPROVE`, `MERGE`, `REJECT`, atau `CLARIFY`) untuk mencegah duplikasi tiket.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keputusan harian (maksimal 24 jam): `APPROVE` (ubah jadi WO), `MERGE` (tautkan ke WO terbuka), `REJECT` (bukan lingkup perawatan/duplikat), atau `CLARIFY` (butuh informasi tambahan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3 shift operator melaporkan bunyi bising pada kompresor yang sama; planner menggabung ketiganya menjadi 1 WO aktif agar hanya satu tim yang ditugaskan. Latihan: saring 6 tiket masuk fiktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma *text-matching* otomatis AI.</p>
  <h4>Keterkaitan</h4><p>Mencegah pembengkakan palsu pada backlog perawatan (Buku 26). Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui semua permintaan tanpa melihat apakah sudah ada WO terbuka pada mesin yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Validasi Tingkat Prioritas Secara Objektif</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan inflasi prioritas 'darurat' dengan aturan risiko yang disepakati lintas departemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kode prioritas menggunakan matriks dampak operasional dan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Uji dua sumbu: konsekuensi (K3/lingkungan/henti lini/kualitas/minor) × urgensi (segera/24 jam/mingguan/terjadwal); wewenang perubahan prioritas oleh koordinator perawatan & operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks prioritas risiko: evaluasi silang konsekuensi (K3/lingkungan/produksi) dan tingkat urgensi guna mencegah inflasi tiket darurat `P1`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika pelapor menandai `P1` untuk kebocoran kecil tanpa risiko K3 atau kehilangan output, planner berhak menurunkan ke `P3` disertai catatan alasan yang terlihat oleh pelapor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu koridor gudang mati yang sempat ditandai darurat diturunkan ke `P4` dan digabung ke jadwal rutin listrik bulanan. Latihan: evaluasi 5 tiket dan tentukan prioritas sahnya.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran rasio kerja darurat dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menentukan urutan eksekusi menuju tahap perencanaan Bab 8. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan setiap departemen bebas memaksa tiket ringan naik ke prioritas tertinggi.</p>
  </details>

  <details>
  <summary><h3>D. Konversi Work Request Menjadi Work Order Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap tiket yang disetujui memperoleh klasifikasi kerja dan penanggung jawab yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan jenis WO, pusat biaya (*cost center*), status awal, dan disiplin utama saat mengonversi tiket.</p>
  <h4>Poin bahasan</h4><p>Pengisian otomatis dari *asset master* (`FLOC`, `cost center`, kritikalitas); pemisahan tegas antara `CM` (korektif terencana) dan `EM` (darurat) agar tidak merusak pelaporan.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi status awal: pemindahan `WR-NEW` ke `WR-APPROVED`, lalu `WO-WAITING_PLAN` atau `WO-EMERGENCY` dengan pengisian otomatis <em>cost center</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Status transisi standar: `WR-NEW` → `WR-APPROVED` → `WO-WAITING_PLAN` (siap direncanakan) atau `WO-EMERGENCY` (langsung eksekusi bila P1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat *work request* kebocoran pipa pendingin disetujui, sistem otomatis mengisi `cost center` area utilitas dan menugaskannya ke antrean planner mekanik. Latihan: lengkapi metadata konversi untuk 3 tiket.</p>
  <h4>Batas Cakupan</h4><p>Alur akuntansi pusat biaya ERP berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk langsung menuju siklus perencanaan Bab 8. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mencatat semua perbaikan kerusakan dadakan sebagai jenis `CM` biasa sehingga porsi kerja darurat tampak nol di laporan.</p>
  </details>

  <details>
  <summary><h3>E. Transparansi Umpan Balik Status kepada Pelapor</h3></summary>
  <p><strong>Catatan:</strong> Membangun kepercayaan operator agar mau terus melaporkan gejala awal kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang notifikasi status ringkas pada momen kunci (diterima, dijadwalkan, selesai, atau ditolak beserta alasan).</p>
  <h4>Poin bahasan</h4><p>Komunikasi tertutup (*closed-loop feedback*): operator mengetahui kapan perbaikannya direncanakan dan mengapa suatu tiket ditunda atau digabung.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Closed-loop feedback</em>: notifikasi otomatis status tiket kepada pelapor pada titik penerimaan, penjadwalan, dan penutupan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemicu notifikasi minimum: (1) tiket disetujui beserta nomor WO; (2) tanggal rencana pelaksanaan ditetapkan; (3) pekerjaan selesai atau ditutup beserta catatan singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator menerima pemberitahuan bahwa laporan getaran ringan pompa sudah masuk jadwal minggu depan sehingga tidak perlu melapor ulang setiap hari. Latihan: tulis template pesan status 2 kalimat untuk 4 status.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi teknis gateway SMS/email server.</p>
  <h4>Keterkaitan</h4><p>Menjaga kualitas masukan data sejak hulu alur kerja CMMS. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menutup atau menolak laporan operator tanpa pemberitahuan sehingga pelapor berhenti melapor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Siklus Hidup Work Order: Perencanaan hingga Penutupan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan status standar work order dalam CMMS/EAM agar setiap pekerjaan dapat dilacak dari persiapan hingga arsip histori.</p>
  <details>
  <summary><h3>A. Diagram Status Standar Work Order (State Machine)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan daftar status yang ramping namun cukup menggambarkan hambatan pekerjaan secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang transisi status WO yang konsisten tanpa terlalu banyak status membingungkan.</p>
  <h4>Poin bahasan</h4><p>Urutan inti: `PLANNING` → `WAITING_PARTS` / `WAITING_PERMIT` / `READY` → `SCHEDULED` → `IN_PROGRESS` → `WORK_COMPLETE` → `CLOSED`. Larangan lompat status yang menghilangkan jejak audit.</p>
  <h4>Definisi &amp; notasi</h4><p><em>State machine</em> WO: rangkaian 7–10 status standar berurutan (`PLANNING` hingga `CLOSED`) dengan pemilik tanggung jawab jelas pada setiap tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas jumlah status: pertahankan 7–10 status aktif yang jelas pemiliknya sehingga setiap tiket yang tertahan langsung terlihat siapa penanggung jawab berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiket yang terhenti karena menunggu kedatangan bantalan impor wajib berstatus `WAITING_PARTS` (bukan dibiarkan di `SCHEDULED`). Latihan: gambarkan panah transisi sah antar-8 status.</p>
  <h4>Batas Cakupan</h4><p>Prinsip manajemen backlog siap-kerja (*ready backlog*) dibahas mendalam pada Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung modul kerja CMMS pada Bab 9–14. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membuat 25 status detail seperti 'Tunggu Kopi/Tunggu Tanda Tangan 2' sehingga teknisi tidak pernah memperbarui status tiket.</p>
  </details>

  <details>
  <summary><h3>B. Tahap Perencanaan: Job Plan, Estimasi, dan Material</h3></summary>
  <p><strong>Catatan:</strong> Mengisi seluruh informasi teknis yang diperlukan teknisi sebelum pekerjaan masuk ke jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melengkapi *work order plan* dengan langkah kerja, durasi, jumlah kru, reservasi part, dan persyaratan izin kerja.</p>
  <h4>Poin bahasan</h4><p>Komponen rencana kerja: ruang lingkup jelas, tautan *job plan/SOP*, estimasi jam per disiplin, reservasi suku cadang dari eBOM, daftar alat khusus, dan syarat LOTO/PTW.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Work order plan</em>: paket kerja lengkap mencakup langkah kerja, estimasi jam, reservasi material, perkakas khusus, dan syarat izin kerja sebelum status `READY`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Status hanya boleh berpindah ke `READY` apabila seluruh langkah, suku cadang, dan kebutuhan khusus telah terkonfirmasi siap (tidak boleh mengandalkan janji lisan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiket penggantian seal pompa berpindah ke `READY` setelah stok seal mekanis direservasi di gudang dan estimasi 4 jam × 2 mekanik dimasukkan. Latihan: audit kelengkapan 1 WO sebelum dinaikkan ke `READY`.</p>
  <h4>Batas Cakupan</h4><p>Estimasi jam rinci untuk PM dibahas pada Buku 23 Bab 14A.</p>
  <h4>Keterkaitan</h4><p>Mencegah pengiriman teknisi ke lapangan dengan persiapan setengah matang. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan tiket ke status `SCHEDULED` padahal suku cadangnya masih berstatus `ON_ORDER`.</p>
  </details>

  <details>
  <summary><h3>C. Tahap Penjadwalan dan Penugasan Kru</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan WO berstatus siap dengan jendela waktu, tanggal eksekusi, dan nama teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelola status `SCHEDULED` dan penugasan sumber daya di layar kalender CMMS tanpa konflik kapasitas.</p>
  <h4>Poin bahasan</h4><p>Pemetaan tanggal target, shift, regu/teknisi utama, dan kesepakatan pelepasan mesin bersama operasi; pencatatan alasan bila tiket terjadwal batal dieksekusi (*missed schedule reason*).</p>
  <h4>Definisi &amp; notasi</h4><p>Status `SCHEDULED`: penempatan WO siap-kerja ke tanggal, shift, dan nama kru dengan kesepakatan akses bersama operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penjadwalan: hanya tarik WO dari kolam `READY`; catat kode alasan setiap kali tiket `SCHEDULED` digeser kembali ke antrean.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: supervisor menugaskan 2 mekanik untuk WO `READY` pompa feed pada Rabu shift 1 setelah mendapat konfirmasi penghentian dari operator. Latihan: susun daftar periksa harian pelepasan WO.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan indikator *schedule compliance* diuraikan pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perencanaan CMMS dengan eksekusi mobile Bab 14. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menugaskan satu teknisi pada lima pekerjaan berdurasi penuh di hari yang sama tanpa memeriksa beban jam.</p>
  </details>

  <details>
  <summary><h3>D. Tahap Pelaksanaan dan Pencatatan Jam/Material Aktual</h3></summary>
  <p><strong>Catatan:</strong> Menangkap realitas pekerjaan di lapangan secara jujur selama WO berstatus `IN_PROGRESS`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan teknisi mencatat jam kerja aktual, penggunaan suku cadang nyata, dan catatan temuan penting.</p>
  <h4>Poin bahasan</h4><p>Waktu mulai–selesai kerja (*actual labor hours*); konfirmasi barang keluar gudang; pencatatan temuan tambahan dan lampiran foto kondisi awal–akhir; penandaan selesai teknis (`WORK_COMPLETE`).</p>
  <h4>Definisi &amp; notasi</h4><p>Status `IN_PROGRESS`: fase eksekusi lapangan yang mencatat jam kerja aktual terpisah dari jam tunggu serta bukti material terpakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan jam kerja aktual dari jam tunggu: jika teknisi berhenti 2 jam menunggu izin operasi, catat sebagai hambatan tunggu agar estimasi durasi kerja tetap akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: WO estimasi 3 jam memakan 3,5 jam aktual dan memakai 1 gasket tambahan; keduanya dicatat di layar sebelum status diubah ke `WORK_COMPLETE`. Latihan: koreksi 4 contoh entri jam kerja yang rancu.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran *wrench time* lapangan dibahas terpisah pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjamin keakuratan histori biaya dan keandalan Bab 15. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menyalin bulat-bulat angka jam estimasi ke kolom jam aktual tanpa mencatat waktu nyata yang habis.</p>
  </details>

  <details>
  <summary><h3>E. Tahap Verifikasi Teknis dan Penutupan Akhir (Close-Out)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penyelesaian lapangan dari validasi mutu data dan rekonsiliasi biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur penutupan dua tahap (`WORK_COMPLETE` → `CLOSED`) untuk mencegah histori kosong.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan supervisor/planner: kode PCR terisi sesuai kelas aset, nilai ukur/foto terlampir, sisa material sudah dikembalikan ke gudang, tidak ada *follow-up* tertinggal, dan biaya sudah terposting.</p>
  <h4>Definisi &amp; notasi</h4><p>Penutupan dua tahap: `WORK_COMPLETE` (selesai fisik teknisi) menuju `CLOSED` (verifikasi kode PCR, catatan, dan biaya oleh supervisor/planner).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist tutup wajib: (1) PCR lengkap; (2) catatan *what was found & done* bermakna; (3) status *rework* ditandai bila pengulangan; (4) aset kembali status beroperasi normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiket penggantian kopling ditolak sementara oleh supervisor sebelum `CLOSED` karena kolom penyebab kegagalan masih kosong. Latihan: susun daftar periksa validasi penutupan WO 6 butir.</p>
  <h4>Batas Cakupan</h4><p>Penutupan akuntansi aset kapital di ERP di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemasok utama data keandalan bersih bagi Buku 23 dan analisis Bab 15. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menutup tiket otomatis menjadi `CLOSED` tanpa verifikasi sehingga kode kegagalan dan catatan biaya tidak lengkap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Pemodelan Job Plan dan Standard Task List di CMMS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menyimpan instruksi kerja standar yang dapat dipakai ulang agar perencanaan menjadi cepat dan seragam.</p>
  <details>
  <summary><h3>A. Arsitektur Job Plan yang Dapat Digunakan Ulang</h3></summary>
  <p><strong>Catatan:</strong> Membangun pustaka prosedur kerja standar yang bisa dipanggil otomatis ke berbagai WO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan antara langkah kerja *header* dan *detail operasi* pada satu master job plan.</p>
  <h4>Poin bahasan</h4><p>Identitas job plan (kode, revisi, deskripsi, durasi total, disiplin); rincian operasi berurutan; kebutuhan material standar; daftar alat khusus; tautan dokumen K3.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Master job plan</em>: templat prosedur kerja baku yang memuat header revisi, langkah operasi, estimasi jam, dan daftar material untuk dipakai ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keuntungan *master template*: perbaikan satu langkah torsi di *master job plan* langsung terdistribusi ke seluruh WO baru berikutnya yang memanggil template tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu job plan `JP-SEAL-PMP100` dapat dipasang pada 12 pompa sentrifugal seri identik tanpa mengetik ulang langkah bongkar-pasang. Latihan: susun kerangka 1 master job plan 5 bagian.</p>
  <h4>Batas Cakupan</h4><p>Penyusunan isi teknis tugas dan interval PM dibahas pada Buku 23 Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mempercepat tahap perencanaan Bab 8B. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menulis instruksi kerja langsung di kolom komentar tiap WO sehingga setiap perencanaan mulai dari lembar kosong.</p>
  </details>

  <details>
  <summary><h3>B. Menautkan Safety Plan dan Dokumen LOTO ke Job Plan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan instruksi keselamatan selalu muncul bersamaan dengan tugas di layar teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan referensi isolasi energi dan APD wajib langsung ke header operasi di CMMS.</p>
  <h4>Poin bahasan</h4><p>Pengaitan *hazard–control* per job plan; tautan lembar titik isolasi LOTO spesifik aset; penandaan otomatis apakah tugas memerlukan izin kerja khusus (PTW).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Safety plan link</em>: pengaitan daftar bahaya, titik isolasi LOTO, dan penandaan wajib izin kerja khusus (PTW) langsung di header job plan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan antarmuka: tampilkan peringatan bahaya dan kebutuhan PTW di urutan paling atas job plan sebelum langkah pembongkaran pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: job plan pembongkaran tangki mencantumkan penanda `PTW: CONFINED SPACE + LOTO` sehingga sistem menahan pencetakan WO siap-kerja sebelum izin terverifikasi. Latihan: petakan penanda keselamatan pada 4 job plan.</p>
  <h4>Batas Cakupan</h4><p>Rincian prosedur PTW panas, ruang terbatas, dan ketinggian ada di Buku 70.</p>
  <h4>Keterkaitan</h4><p>Memperkuat disiplin keselamatan pada eksekusi mobile Bab 14. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan dokumen K3 di folder terpisah yang jarang dibuka saat teknisi mengambil tiket harian.</p>
  </details>

  <details>
  <summary><h3>C. Mengelola Revisi dan Feedback Lapangan pada Job Plan</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan setiap tiket yang selesai sebagai sumber penyempurnaan instruksi kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang mekanisme umpan balik cepat agar koreksi durasi, perkakas, atau langkah kerja dari teknisi segera diolah planner.</p>
  <h4>Poin bahasan</h4><p>Kolom/flag `Needs Plan Update` saat penutupan WO; tinjauan mingguan oleh planner; kontrol nomor revisi (*Rev 01, Rev 02*) agar WO lama tetap menyimpan versi historis saat dikerjakan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Needs plan update</em>: tanda umpan balik teknisi saat penutupan tiket yang memicu revisi terkendali (`Rev 01` → `Rev 02`) oleh planner.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pembaruan: bila waktu aktual meleset $>25\%$ pada dua kali pelaksanaan beruntun atau teknisi melaporkan salah kode part, planner wajib merevisi job plan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi memberi tanda `Update Plan` karena ukuran kunci flensa di instruksi tertulis 24 mm padahal aktual 27 mm; planner langsung menerbitkan Rev 02. Latihan: buat alur revisi 4 langkah.</p>
  <h4>Batas Cakupan</h4><p>Sama prinsip kontrol dokumen dengan Buku 23 Bab 2E namun pada implementasi sistem.</p>
  <h4>Keterkaitan</h4><p>Menjaga keakuratan estimasi jam kerja dan BOM untuk seluruh perencanaan berikutnya. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan catatan perbaikan teknisi sehingga kesalahan alat yang sama terulang di setiap siklus.</p>
  </details>

  <details>
  <summary><h3>D. Mengelola Nested Job Plan dan Paket Multi-Disiplin</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan langkah mekanik, listrik, dan instrumen dalam satu struktur tiket yang rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara *parent–child work order* atau *multi-task single WO* untuk pekerjaan lintas disiplin.</p>
  <h4>Poin bahasan</h4><p>Penggunaan *multi-task* bila seluruh disiplin berada pada satu mesin dan satu jendela pendek; penggunaan *parent–child WO* bila tiap disiplin butuh penjadwalan, pelaporan biaya, dan penutupan terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur <em>parent–child WO</em>: pengelompokan satu tiket induk outage dengan sub-tiket per disiplin (`MEC`, `ELE`, `INS`) untuk pelacakan terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: gunakan satu WO induk per paket outage kecil, dengan *child WO* per disiplin (`MEC`, `ELE`, `INS`) sehingga kepatuhan jadwal per regu tetap dapat diukur bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: overhaul motor–pompa memiliki 1 `Parent WO` dan 2 `Child WO` (lepas-pasang mekanik & uji isolasi listrik) yang terikat pada satu titik isolasi bersama. Latihan: tentukan struktur tiket untuk 3 skenario pekerjaan.</p>
  <h4>Batas Cakupan</h4><p>Strategi konsolidasi teknis jendela outage dibahas di Buku 23 Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memudahkan penugasan regu dan pelaporan biaya per disiplin Bab 15. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk tiga disiplin berbeda di satu kolom teknisi sehingga sulit melacak siapa yang sudah selesai.</p>
  </details>

  <details>
  <summary><h3>E. Library Checklists dan Data Pembacaan Terukur (Inspection Points)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah isian teks bebas menjadi kolom ukur numerik yang dapat dianalisis trennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan library checklists dan data pembacaan terukur (inspection points) untuk mendukung akurasi data induk dan kelancaran alur kerja CMMS/EAM.</p>
  <h4>Poin bahasan</h4><p>Pembaca mampu merancang baris inspeksi terstruktur dengan tipe isian angka, batas atas–bawah, atau daftar pilihan lulus/gagal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Inspection point</em>: baris daftar periksa terstruktur bertipe `Numeric` (dengan satuan dan batas alarm), `Pass/Fail`, `Picklist`, atau lampiran foto.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tipe field checklist: `Numeric` (dengan satuan & ambang alarm), `Pass/Fail`, `Picklist`, `Photo/Notes`; pemicu otomatis pembuatan tiket lanjutan bila nilai melewati batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baris 'Tekanan diferensial filter' menggunakan tipe `Numeric` (`bar`) dengan batas peringatan `1,5 bar` dan bahaya `2,0 bar`; pengisian `1,8 bar` otomatis menyorot peringatan kuning. Latihan: ubah 5 butir checklist teks bebas menjadi field terstruktur.</p>
  <h4>Batas Cakupan</h4><p>Analisis getaran dan tren prediktif mendalam berada di rumpun PDM (Buku 27).</p>
  <h4>Keterkaitan</h4><p>Menyediakan data numerik bersih untuk laporan kondisi Bab 15. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kolom catatan teks bebas untuk angka tekanan/suhu sehingga tidak pernah bisa dibuat grafik tren.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pengelolaan Jadwal PM dan Meter di Dalam CMMS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menerjemahkan aturan interval PM (Buku 23) menjadi konfigurasi parameter jadwal otomatis di dalam sistem.</p>
  <details>
  <summary><h3>A. Konfigurasi Parameter Pemicu Waktu, Meter, dan Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Mengatur mekanisme pembangkitan WO otomatis secara akurat agar tidak meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pengaturan *fixed vs floating*, *lead time generation*, dan *meter reset* pada modul PM CMMS.</p>
  <h4>Poin bahasan</h4><p>Pengaturan *frequency unit* (hari, minggu, bulan, jam jalan, siklus); *call horizon / lead time* (kapan WO otomatis dibuat sebelum jatuh tempo, misal H-14); aturan `Fixed` untuk statutori dan `Floating` untuk servis biasa.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Call horizon / lead time</em>: jumlah hari sebelum jatuh tempo ketika sistem otomatis membangkitkan WO PM untuk memberi waktu kitting.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua satuan frekuensi seragam dan tidak tertukar antara `hari` dan `minggu` (uji di sandbox sebelum diaktifkan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PM bulanan memakai `Call Horizon = 14 hari` agar planner punya dua minggu untuk kitting suku cadang dan memasukkan ke jadwal mingguan. Latihan: isi tabel parameter konfigurasi untuk 4 jadwal PM.</p>
  <h4>Batas Cakupan</h4><p>Metode ilmiah penentuan angka interval dan optimasi Weibull ada di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data meter Bab 10B dengan penjadwalan rutin. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan `Call Horizon = 0 hari` sehingga WO baru muncul tepat di pagi hari jatuh tempo tanpa waktu persiapan.</p>
  </details>

  <details>
  <summary><h3>B. Konfigurasi Hierarki Meter dan Aturan Rollover/Reset</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kesinambungan pencatatan jam operasi maupun siklus meski alat ukur diganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan jenis meter (kumulatif vs delta), batas wajar lonjakan, dan prosedur pencatatan penggantian meter.</p>
  <h4>Poin bahasan</h4><p>Meter kumulatif (odometer/hour meter) vs pembacaan periodik; penanganan *rollover* (angka kembali nol di batas maksimum); penandaan `Meter Replaced` dengan mencatat angka akhir alat lama dan angka awal alat baru.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Meter rollover / replacement</em>: pencatatan nilai akhir alat ukur lama dan nilai awal alat baru agar selisih jam jalan tetap kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan integritas: aktifkan validasi sistem yang menolak pembacaan baru lebih kecil dari pembacaan sebelumnya kecuali ditandai secara resmi sebagai `Reset/Replacement`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hour meter kompresor rusak pada angka 14.220 jam dan diganti unit baru mulai 0; sistem tetap menghitung selisih kumulatif kontinu sehingga jadwal 16.000 jam tetap terpicu tepat waktu. Latihan: hitung total jam setelah 1 kali ganti meter.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan manual vs otomatis terintegrasi SCADA dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghindari gagal pemicu PM berbasis jam jalan. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menimpa angka meter lama secara langsung ke angka 0 sehingga sistem mengira mesin tidak pernah beroperasi.</p>
  </details>

  <details>
  <summary><h3>C. Mengaktifkan Suppress/Hierarchy PM untuk Mencegah Duplikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengatur agar jadwal periode panjang otomatis menekan timbulnya tiket periode pendek pada tanggal yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi aturan *PM suppression / nesting* untuk paket bulanan, kuartalan, dan tahunan.</p>
  <h4>Poin bahasan</h4><p>Pengaitan paket B (3 bulanan) yang mencakup A (bulanan), dan paket C (tahunan) yang mencakup A dan B; verifikasi simulasi kalender 12 bulan ke depan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>PM suppression</em>: logika penekanan otomatis agar jadwal periode panjang (misal kuartalan) meniadakan tiket periode pendek (bulanan) pada tanggal bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib: jalankan pratinjau pembangkitan jadwal (*forecast*) selama 52 minggu untuk memastikan pada minggu ke-12 hanya satu tiket kuartalan yang muncul, bukan dua tiket tumpang tindih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paket servis 12.000 jam diatur menekan (*suppress*) paket 4.000 jam ketika keduanya jatuh bersamaan pada bulan yang sama. Latihan: buat matriks penekanan untuk paket 1M–3M–6M–12M.</p>
  <h4>Batas Cakupan</h4><p>Dasar penyelarasan interval harmonik dibahas pada Buku 23 Bab 10B.</p>
  <h4>Keterkaitan</h4><p>Mencegah banjir work order ganda yang menurunkan kepatuhan semu di laporan. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membuat empat jadwal PM terpisah pada aset yang sama tanpa fitur *suppression* sehingga teknisi mendapat pekerjaan dobel.</p>
  </details>

  <details>
  <summary><h3>D. Simulasi Proyeksi Beban PM (Forecasting) di CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menarik laporan perkiraan jam orang PM 12 minggu hingga 52 minggu ke depan untuk perataan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan fitur *PM forecast* untuk mengidentifikasi lonjakan jadwal sebelum WO benar-benar terbit.</p>
  <h4>Poin bahasan</h4><p>Laporan proyeksi beban mingguan per disiplin (`MEC/ELE/INS`); deteksi minggu merah (>85% kapasitas); pergeseran *next due date* terkendali sesuai kebijakan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>PM forecast</em>: simulasi proyeksi beban jam orang 12–52 minggu ke depan per disiplin untuk mendeteksi minggu puncak (>85% kapasitas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rutinitas bulanan: tarik proyeksi 12 minggu bergulir setiap akhir bulan; sesuaikan tanggal mulai tugas fleksibel jauh sebelum tiket dicetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyeksi menunjukkan minggu ke-26 akan menerima 210 jam PM akibat tumpukan tugas tahunan; planner menggeser sebagian tugas fleksibel ke minggu 24 dan 25. Latihan: identifikasi 2 minggu puncak pada tabel proyeksi fiktif.</p>
  <h4>Batas Cakupan</h4><p>Teknik perataan beban (*leveling*) konseptual dibahas di Buku 23 Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjaga stabilitas beban kerja tim di layar kalender mingguan. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat daftar PM minggu ini tanpa pernah membuka proyeksi 3 bulan ke depan.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan Nonaktif Sementara Aset (Seasonal / Idle Mode)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jadwal PM tetap akurat saat mesin disimpan lama atau berhenti musiman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memindahkan status aset dan jadwal PM ke mode `IDLE/LAYUP` serta mengaktifkannya kembali tanpa merusak kalender.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tugas yang berhenti saat mesin diam (berbasis jam jalan) vs tugas pengawetan saat diam (rotasi poros berkala, pemanas anti-embun); prosedur *re-activation*.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode `IDLE/LAYUP`: status penonaktifan sementara jadwal berbasis jam operasi saat mesin berhenti musiman beserta tugas pengawetannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan reaktivasi: sebelum mesin kembali beroperasi dari masa simpan panjang, jalankan paket inspeksi *return-to-service* dan reset tanggal jatuh tempo PM rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: boiler cadangan dimatikan 4 bulan; PM jam operasi ditangguhkan dan diganti jadwal pengawetan kering bulanan hingga kembali aktif. Latihan: buat checklist perubahan status ke mode `IDLE`.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur kimia pengawetan logam jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menjaga angka kepatuhan PM tidak jatuh semu oleh aset yang sedang tidak dipakai. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menghapus jadwal PM saat mesin dimatikan sementara lalu lupa membuatnya kembali saat mesin beroperasi lagi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Manajemen Kalender, Shift, dan Kapasitas Sumber Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pengaturan data pekerja, regu, jam kerja, dan kontraktor di CMMS agar alokasi penjadwalan realistis.</p>
  <details>
  <summary><h3>A. Master Data Pekerja, Regu (Crew), dan Kualifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mencatat profil tenaga kerja secara ringkas dan terhubung ke tarif biaya standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyiapkan data *labor master* berisi disiplin utama, tingkat keahlian, sertifikasi aktif, dan tarif biaya per jam.</p>
  <h4>Poin bahasan</h4><p>Atribut pekerja: ID, nama, regu, disiplin (`MEC/ELE/INS`), level keterampilan, masa berlaku sertifikasi K3, serta *blended labor rate* untuk estimasi biaya WO (bukan data gaji pribadi sensitif).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Labor master</em>: data pekerja ringkas berisi disiplin, level keahlian, sertifikasi K3, dan <em>blended labor rate</em> standar (bukan gaji pribadi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tarif rata-rata per disiplin (*standard rate*) untuk keperluan pelaporan biaya perawatan sehingga privasi penggajian individu tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tarif standar mekanik ditetapkan seragam untuk kalkulasi biaya WO di CMMS sementara penggajian aktual tetap dikelola penuh di sistem HR/ERP. Latihan: susun skema kolom *labor master* aman privasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen HR atau penggajian karyawan.</p>
  <h4>Keterkaitan</h4><p>Mendukung penugasan akurat pada Bab 8C dan kalkulasi biaya Bab 15. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka gaji rahasia individu ke dalam tabel CMMS yang dapat dibaca semua supervisor.</p>
  </details>

  <details>
  <summary><h3>B. Konfigurasi Kalender Kerja, Shift, dan Hari Libur</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan kalender sistem dengan waktu operasional pabrik sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi jam kerja standar per shift, jadwal libur nasional, dan jendela pemeliharaan tetap.</p>
  <h4>Poin bahasan</h4><p>Pengaturan hari kerja aktif (5 hari vs 24/7); pencatatan cuti terencana dan jadwal pelatihan ke kalender ketersediaan kru (*availability matrix*).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Availability matrix</em>: kalender ketersediaan kru bersih yang sudah dikurangi hari libur, shift, cuti, rapat, dan pelatihan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kapasitas bersih: kurangkan jam non-WO (briefing, istirahat, rapat, cuti) langsung pada kalender ketersediaan agar layar penjadwalan menampilkan kapasitas realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada minggu dengan 1 hari libur nasional, kapasitas regu otomatis turun 20% sehingga penjadwal tidak memuat pekerjaan melebihi waktu nyata. Latihan: hitung ketersediaan 1 regu pada minggu berlibur.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kapasitas teoritis tahunan dibahas pada Buku 23 Bab 11C.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan realisme jadwal mingguan di CMMS. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kalender baku 24 jam default aplikasi tanpa memasukkan jam shift dan hari libur lokal.</p>
  </details>

  <details>
  <summary><h3>C. Mengelola Penugasan Kontraktor dan Layanan Pihak Ketiga</h3></summary>
  <p><strong>Catatan:</strong> Menjaga transparansi biaya dan riwayat pekerjaan meski dieksekusi oleh vendor luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencatat tiket pekerjaan kontraktor sebagai *service work order* yang tetap tertaut ke aset induk.</p>
  <h4>Poin bahasan</h4><p>Tipe penugasan vendor; pencatatan nomor PO jasa dan nilai biaya; kewajiban melampirkan berita acara hasil ukur sebelum WO ditutup.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Service work order</em>: tiket pekerjaan kontraktor pihak ketiga yang terhubung ke aset induk dan nomor PO jasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pelacakan: setiap kegiatan vendor di area pabrik wajib memiliki nomor WO CMMS agar riwayat perawatan aset tidak bolong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: servis kalibrasi timbangan tahunan oleh vendor dicatat di bawah WO `CAL` dengan tautan nomor PO dan file sertifikat kalibrasi terbaru. Latihan: rancang alur 4 langkah pencatatan kerja kontraktor.</p>
  <h4>Batas Cakupan</h4><p>Aspek negosiasi kontrak dan hukum pengadaan jasa berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 dengan integrasi pembelian Bab 12. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membayar faktur servis vendor tanpa pernah membuat WO sehingga histori kerusakan aset tampak kosong.</p>
  </details>

  <details>
  <summary><h3>D. Melacak Waktu Lembur dan Beban Kerja Tidak Merata</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan data pencatatan jam kerja di CMMS untuk mendeteksi ketidakseimbangan beban antar-regu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan kode jam kerja (*regular, overtime, call-out*) pada entri *labor actuals*.</p>
  <h4>Poin bahasan</h4><p>Pemisahan jam reguler vs lembur; perbandingan beban kerja terencana antar-shift; deteksi dini kelelahan (*burnout*) pada disiplin tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode jam kerja: `REG` (jam reguler), `OT` (lembur), dan `EM-CALL` (panggilan darurat) untuk memantau keseimbangan beban antar-disiplin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kategori jam sederhana (`REG`, `OT`, `EM-CALL`) sehingga laporan akhir bulan langsung menyoroti disiplin mana yang terus-menerus kekurangan kapasitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan 3 bulan mengungkap disiplin instrumentasi mencatat lembur 22% (jauh di atas target), memicu evaluasi penyeimbangan tugas lintas disiplin. Latihan: tafsirkan distribusi jam 3 regu simulasi.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan strategi shift dan hubungan industrial berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung perencanaan anggaran tenaga kerja dan laporan Bab 15. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mencatat seluruh jam lembur akhir pekan sebagai jam reguler sehingga kebutuhan tambahan personel tidak terlihat.</p>
  </details>

  <details>
  <summary><h3>E. Validasi Entri Jam Kerja Teknisi (Time Tracking Discipline)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan antara akurasi data jam kerja dan kemudahan pengisian lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan pencatatan jam harian yang ringan agar tidak dianggap birokrasi berlebih.</p>
  <h4>Poin bahasan</h4><p>Pendekatan *actual-time capture* lewat tombol mulai/jeda di ponsel vs rekap akhir shift; target pencatatan minimal 85–95% dari jam tersedia ke tiket WO atau kode *overhead* standar (rapat/pelatihan).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Overhead code</em>: kode pencatatan jam non-WO (`OVH-MTG`, `OVH-TRN`, `OVH-5S`) agar total jam tercatat mendekati kapasitas shift.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri kode singkat `OVH-MTG` (rapat), `OVH-TRN` (pelatihan), dan `OVH-5S` (kebersihan) agar waktu non-WO tercatat rapi tanpa membebani tiket mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi menutup hari dengan memeriksa total jam tercatat mendekati 7,5–8 jam per shift menggunakan maksimal 3–4 ketukan layar. Latihan: susun panduan pengisian jam 1 lembar untuk teknisi.</p>
  <h4>Batas Cakupan</h4><p>Teknik *work sampling* untuk menghitung wrench time dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kualitas data biaya tenaga kerja per aset pada Bab 15. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan teknisi mengisi jam kerja sepekan sekali dari ingatan di hari Jumat sore.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Integrasi CMMS/EAM dengan Purchasing dan Storeroom</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas alur transaksi material antara tiket kerja perawatan, gudang suku cadang, dan bagian pengadaan tanpa membahas ERP penuh.</p>
  <details>
  <summary><h3>A. Reservasi Material dari Work Order ke Storeroom</h3></summary>
  <p><strong>Catatan:</strong> Menjamin suku cadang yang direncanakan tidak habis terpakai oleh pekerjaan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan proses reservasi otomatis saat WO berpindah dari `PLANNING` ke `READY`.</p>
  <h4>Poin bahasan</h4><p>Perbedaan *soft reservation* (rencana awal) vs *hard allocation* (stok dikunci untuk WO terjadwal); notifikasi kekurangan stok ke gudang; penandaan `WAITING_PARTS`.</p>
  <h4>Definisi &amp; notasi</h4><p>Stok tersedia bersih: `On-Hand − Reserved`; perbedaan <em>soft reservation</em> (perencanaan) dan <em>hard allocation</em> (terjadwal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan stok: kuantitas tersedia bersih = `On-Hand − Reserved`. Jangan pernah menjadwalkan WO berdasarkan angka `On-Hand` saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gudang memiliki 2 seal pompa fisik, tetapi 1 sudah direservasi untuk PM Jumat; sistem hanya menampilkan 1 unit bebas bagi tiket korektif baru. Latihan: hitung stok bebas dari 4 transaksi simulasi.</p>
  <h4>Batas Cakupan</h4><p>Pengendalian persediaan strategis, EOQ, dan logistik multi-gudang penuh di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung kitting suku cadang PM pada Buku 23 Bab 13. Sumber: [S1] Pardus Consulting; [S3] Spartakus Technologies.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan stok gudang tanpa mengaitkannya ke nomor WO sehingga biaya perawatan per mesin tidak bisa dilacak.</p>
  </details>

  <details>
  <summary><h3>B. Alur Permintaan Pembelian (Purchase Requisition) dari WO</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pengadaan suku cadang non-stok dan jasa kontraktor langsung dari kebutuhan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan alur integrasi `WO → PR → PO → Goods Receipt → Back to WO` secara end-to-end.</p>
  <h4>Poin bahasan</h4><p>Penerbitan *purchase requisition* (PR) otomatis membawa kode aset, spesifikasi part, dan tanggal butuh; persetujuan berjenjang; visibilitas nomor PO dan perkiraan tiba di layar planner.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur pengadaan terintegrasi: `WO → PR → PO → Goods Receipt → Back to WO` agar status tunggu barang selalu terlihat planner.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi minimum yang diwajibkan: status PO dari sistem pembelian harus terlihat di CMMS agar planner tahu kapan tiket `WAITING_PARTS` dapat dipindahkan ke `READY`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat *non-stock bearing* dipesan lewat PR terikat WO #4502, begitu gudang mencatat penerimaan barang (*goods receipt*), sistem otomatis memberi tahu planner. Latihan: petakan 5 titik serah terima data WO–Purchasing.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata cara tender pengadaan atau negosiasi harga pemasok.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan komunikasi email bolak-balik antara planner dan tim pembeli. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membuat permintaan pembelian tanpa mencantumkan nomor WO sehingga saat barang datang tidak ada yang tahu untuk mesin mana.</p>
  </details>

  <details>
  <summary><h3>C. Pencatatan Pengeluaran (Issue) dan Pengembalian (Return) Material</h3></summary>
  <p><strong>Catatan:</strong> Menjaga akurasi saldo stok fisik dan ketepatan pembebanan biaya ke masing-masing aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan alur cepat pengeluaran dan pengembalian suku cadang berlabel WO.</p>
  <h4>Poin bahasan</h4><p>Transaksi `Issue to WO` (mengurangi stok, membebankan biaya ke aset) dan `Return to Stock` (mengembalikan sisa tersegel, mengkredit biaya aset); penggunaan pemindai barcode/QR.</p>
  <h4>Definisi &amp; notasi</h4><p>Transaksi material: `Issue to WO` (pembebanan biaya ke aset) dan `Return to Stock` (pengembalian sisa tersegel ke gudang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rekonsiliasi: jangan biarkan transaksi `Issue` dilakukan ke akun 'biaya umum bengkel' (*general shop*) untuk barang senilai di atas batas minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 4 gasket yang dikeluarkan untuk WO overhaul, hanya 2 dipakai dan 2 kembali utuh melalui transaksi `Return` sehingga laporan biaya mesin akurat. Latihan: hitung biaya bersih material dari contoh transaksi.</p>
  <h4>Batas Cakupan</h4><p>Penilaian akuntansi persediaan (FIFO/WAC) mengikuti kebijakan ERP keuangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan integrasi gudang dengan pelaporan biaya Bab 15. Sumber: [S3] Spartakus Technologies.</p>
  <h4>Kesalahan umum</h4><p>Membebankan seluruh suku cadang bulanan ke satu nomor tiket 'Rutin Bengkel' demi menghemat waktu pencatatan.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari Pembelian Ganda Melalui Cross-Reference dan Where-Used</h3></summary>
  <p><strong>Catatan:</strong> Menghemat modal kerja dengan memaksimalkan pemeriksaan stok setara sebelum membuka PR baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan atribut *alternate part* dan *where-used* saat terjadi kebutuhan mendadak.</p>
  <h4>Poin bahasan</h4><p>Pemetaan nomor part OEM vs pabrikan asli komponen; pencarian cepat apakah unit identik ada di katalog aktif dengan nama lain; pencegahan *maverick buying* kartu kredit.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Alternate part / cross-reference</em>: pemetaan nomor pabrikan OEM terhadap nomor pabrikan asli komponen untuk mencegah pembelian ganda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan sebelum PR non-stok: (1) cari spesifikasi inti di katalog; (2) cek nomor part pabrikan asli; (3) periksa kesetaraan dengan part cadangan aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan katalog mesin merek A ternyata sama persis dengan kode standar 6308-2RS yang sudah tersedia 6 buah di rak gudang. Latihan: temukan potensi penghematan dari daftar 4 permintaan beli darurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengelolaan vendor consignment penuh.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan hasil normalisasi katalog Bab 5C. Sumber: [S3] Spartakus Technologies.</p>
  <h4>Kesalahan umum</h4><p>Membeli langsung lewat pemasok darurat berharga mahal karena gagal menemukan stok yang sama dengan kode berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Rekonsiliasi Selisih Data CMMS vs ERP Keuangan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keselarasan angka biaya bulanan antara laporan teknis perawatan dan buku besar perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan rekonsiliasi bulanan sederhana untuk menelusuri selisih nilai PO, penerimaan barang, dan transaksi material.</p>
  <h4>Poin bahasan</h4><p>Sumber selisih umum (perbedaan tanggal potong buku, faktur jasa belum diterima, *unit of measure* tidak cocok seperti 'box' vs 'pcs'); peran bersama *maintenance admin* dan akuntansi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>UoM mismatch</em>: perbedaan satuan ukur (misal 'drum' vs 'liter') yang sering memicu selisih rekonsiliasi antara CMMS dan ERP keuangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist rekonsiliasi akhir bulan: cocokkan (1) total pengeluaran material ke WO; (2) total nilai jasa kontraktor; (3) status WO berbiaya besar yang masih terbuka (*open commitment*).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih sebesar Rp18 juta ditemukan berasal dari satu pembelian pelumas tercatat 1 drum di ERP tetapi 200 liter di CMMS dengan faktor konversi terbalik. Latihan: telusuri 3 contoh selisih satuan ukur.</p>
  <h4>Batas Cakupan</h4><p>Audit keuangan eksternal perusahaan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup integrasi transaksi material sebelum masuk integrasi teknis Bab 13. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan angka satuan (*UoM mismatch*) hingga akhir tahun saat stock opname menemukan selisih besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Integrasi CMMS dengan Otomasi, IoT, dan Data Meter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengalirkan data jam operasi, siklus, dan alarm peralatan ke CMMS secara terkendali tanpa membebani basis data.</p>
  <details>
  <summary><h3>A. Integrasi Pembacaan Hour Meter dari SCADA/PLC ke CMMS</h3></summary>
  <p><strong>Catatan:</strong> Mengotomatiskan pembacaan jam jalan harian untuk memicu jadwal PM berbasis meter secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembacaan otomatis mengurangi kesalahan ketik manual; jadwal sinkronisasi harian atau mingguan (bukan aliran per detik); pemetaan `PLC Tag` ke `CMMS Meter ID`.</p>
  <h4>Poin bahasan</h4><p>Meter ID mapping table; sinkronisasi batch sekali sehari pukul 00.05; penanganan nilai gagal baca (*null/stale*) tanpa menimpa angka kumulatif terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Meter mapping table</em>: daftar pemetaan satu-ke-satu antara alamat tag PLC/SCADA dan ID meter kumulatif di CMMS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi antarmuka: tolak pembaruan jika nilai negatif atau melompat $>24$ jam per hari kalender; kirim peringatan ke admin CMMS bila data tak berubah 7 hari berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 24 motor pompa besar mengirim akumulasi jam jalan harian dari historian SCADA ke CMMS pada pukul 01.00 setiap malam untuk memperbarui proyeksi PM. Latihan: rancang tabel pemetaan 5 tag PLC ke meter CMMS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur protokol Modbus/OPC-UA atau keamanan jaringan OT.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan pemicu meter Buku 23 Bab 4B dengan konfigurasi CMMS Bab 10B. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data pembacaan meter tiap detik ke CMMS sehingga ukuran database meledak tanpa manfaat operasional.</p>
  </details>

  <details>
  <summary><h3>B. Aturan Pembangkitan Tiket Otomatis dari Alarm Kondisi</h3></summary>
  <p><strong>Catatan:</strong> Menyaring alarm operasional agar CMMS tidak kebanjiran tiket palsu (*ticket storm*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hanya alarm tervalidasi dan berulang (*debounced*) yang layak melahirkan *work request*; penentuan aturan penekanan duplikat bila sudah ada WO terbuka pada tag yang sama.</p>
  <h4>Poin bahasan</h4><p>Ambang peringatan (*warning*) vs batas bahaya (*trip*); logika `debounce` (bertahan $>15$ menit atau 3 kejadian dalam 24 jam); pemetaan otomatis ke antrean triage planner.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Alarm debounce</em>: aturan penyaringan waktu/frekuensi (misal bertahan $>15$ menit) sebelum sinyal alarm otomatis melahirkan <em>work request</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan antispam: `IF (WO terbuka untuk tag X & mode Y) THEN lampirkan catatan alarm, DO NOT create new WO`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor suhu bantalan yang sempat berkedip 1 detik melewati ambang tidak memicu WO baru; alarm hanya membuka *work request* jika suhu bertahan di atas $85^\circ\text{C}$ selama 15 menit. Latihan: tulis aturan filter untuk 3 jenis alarm.</p>
  <h4>Batas Cakupan</h4><p>Diagnosis sinyal vibrasi dan spektrum lanjutan tetap berada di rumpun PDM (Buku 27).</p>
  <h4>Keterkaitan</h4><p>Menjaga kebersihan antrean *work request* Bab 7. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan seluruh alarm PLC langsung ke penerbitan WO darurat sehingga planner menerima ratusan tiket palsu setiap minggu.</p>
  </details>

  <details>
  <summary><h3>C. Pemindaian Barcode, QR Code, dan RFID di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat identifikasi aset dan suku cadang menggunakan label fisik yang terhubung langsung ke CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kelebihan QR tahan air (murah, dibaca kamera ponsel) dibanding RFID (jarak baca cepat untuk area tertutup); pemetaan 1 kode unik ke 1 *Asset Tag* atau *Part ID*.</p>
  <h4>Poin bahasan</h4><p>Format tautan internal (membuka kartu aset, dokumen OEM, atau formulir lapor kerusakan dalam 1 pindaian); standar ketahanan label (suhu, minyak, UV).</p>
  <h4>Definisi &amp; notasi</h4><p>Label aset QR/RFID: pengenal fisik tahan lingkungan industri yang menautkan pindaian kamera langsung ke kartu aset atau formulir WR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji lapangan: pasang sampel label di zona panas/berminyak selama 30 hari sebelum pencetakan massal seluruh pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator memindai stiker QR tahan oli pada pompa `UTL-PMP-0101A` untuk langsung membuka formulir *work request* dengan tag otomatis terisi. Latihan: susun spesifikasi penempatan label untuk 5 jenis mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar keamanan akses nirkabel pabrik.</p>
  <h4>Keterkaitan</h4><p>Menunjang kemudahan adopsi mobile CMMS Bab 14. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Mencetak label kertas laminasi biasa yang langsung luntur dan lepas dalam dua minggu di dekat pompa air panas.</p>
  </details>

  <details>
  <summary><h3>D. Pertukaran Data API/Webhook Antarsistem</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pola dasar integrasi ringan tanpa ketergantungan skrip rapuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Penggunaan antarmuka standar (REST API/JSON atau batch CSV terjadwal) untuk menyambungkan CMMS dengan ERP atau sistem analitik.</p>
  <h4>Poin bahasan</h4><p>Pola *push vs pull*, *idempotency key* (mencegah pengiriman ganda saat koneksi putus), *error log & retry queue*, serta penanggung jawab pemantauan integrasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Idempotency key</em>: penanda unik transaksi integrasi API agar pengiriman ulang saat jaringan putus tidak menggandakan record.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih integrasi *batch CSV* terjadwal bila frekuensi cukup harian (lebih mudah dirawat); pilih API hanya untuk transaksi yang memang butuh sinkronisasi segera.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaruan master suku cadang dikirim harian lewat berkas CSV tervalidasi, sedangkan status penerimaan barang mendesak dikirim melalui API. Latihan: pilih pola integrasi tepat untuk 4 aliran data.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pemrograman API maupun pengujian penetrasi keamanan jaringan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan integrasi ERP Bab 12 dengan otomasi data Bab 13. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membangun sambungan titik-ke-titik tanpa log error sehingga kegagalan transfer data baru ketahuan tiga minggu kemudian.</p>
  </details>

  <details>
  <summary><h3>E. Menjaga Kualitas Data Otomatis dan Pemantauan Kegagalan Feed</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kepercayaan buta pada angka meter atau tiket otomatis yang macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pemeriksaan harian singkat atas keberhasilan sinkronisasi (*heartbeat check*), selisih angka ekstrem, dan daftar antrean transaksi gagal (*dead-letter queue*).</p>
  <h4>Poin bahasan</h4><p>Indikator: waktu sinkronisasi sukses terakhir, jumlah baris ditolak hari ini, dan daftar sensor dengan angka beku (*flatline*).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Heartbeat check / dead-letter queue</em>: pemantauan otomatis untuk mendeteksi sinkronisasi yang gagal atau angka sensor beku (<em>flatline</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan satu pemilik teknis (*CMMS admin*) yang menerima ringkasan email otomatis hanya saat terjadi kegagalan sinkronisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa tercatat 0 jam tambahan selama 14 hari berturut-turut padahal produksi berjalan normal; peringatan *flatline* langsung mendeteksi kabel sinyal SCADA terputus. Latihan: rancang 4 aturan alarm kesehatan integrasi.</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan perangkat keras server bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjaga keakuratan pelaporan Bab 15 dan audit data Bab 16. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan data otomatis selalu benar 100% tanpa pernah melakukan pemeriksaan kewajaran berkala.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Mobile CMMS dan Adopsi Teknisi Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perancangan pengalaman kerja teknisi di perangkat seluler agar pencatatan waktu nyata berjalan mulus di lantai pabrik.</p>
  <details>
  <summary><h3>A. Merancang Tampilan Kerja Mobile yang Ringkas (Thumb-Friendly)</h3></summary>
  <p><strong>Catatan:</strong> Menghapus kolom tidak perlu pada layar ponsel agar teknisi mau mengisinya di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Prioritas tampilan: nama aset, bahaya/LOTO, langkah kerja utama, daftar part, tombol mulai/jeda, kolom hasil ukur numerik, dan kamera foto.</p>
  <h4>Poin bahasan</h4><p>Target desain: aksi harian paling sering (buka tugas, catat ukur, unggah foto, tandai selesai) maksimal 3–4 ketukan layar tanpa memperbesar teks.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Thumb-friendly UX</em>: rancangan layar mobile teknisi berisi maksimal 6 kolom wajib yang dapat diselesaikan dalam 3–4 ketukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip UX lapangan: sembunyikan kolom akuntansi/cost center pada tampilan mobile teknisi; tampilkan daftar pilihan (*picklist*) pendek dibandingkan mengetik teks panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: layar mobile teknisi hanya menampilkan 6 kolom wajib saat penutupan tiket, memangkas waktu pengisian dari 8 menit di PC menjadi 90 detik di HP. Latihan: sederhanakan 12 field desktop menjadi tampilan mobile 6 field.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengembangan aplikasi Android/iOS native.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan struktur data kode PCR Bab 4E dan job plan Bab 9. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menyalin bulat-bulat formulir desktop penuh berisi 30 kolom ke layar ponsel kecil sehingga teknisi kembali menulis di kertas.</p>
  </details>

  <details>
  <summary><h3>B. Operasi Offline dan Penanganan Konflik Sinkronisasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan aplikasi tetap andal di ruang pompa bawah tanah, bunker, atau area pabrik tanpa sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pengunduhan paket WO harian saat masih ada Wi-Fi (*morning sync*), penyimpanan lokal aman, pengunggahan otomatis saat sinyal kembali (*background sync*).</p>
  <h4>Poin bahasan</h4><p>Penanganan *sync conflict* (bila supervisor mengubah jadwal di kantor sementara teknisi sudah menandai mulai di lapangan); penanda visual jelas `BELUM TERSINKRON`.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Offline sync</em>: kemampuan menyimpan pembaruan lokal saat tanpa sinyal lalu mengunggah otomatis dengan penanganan konflik status.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas: utamakan catatan teknis dan foto dari lapangan bila terjadi bentrok status, lalu beri tahu planner untuk tinjauan cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi menyelesaikan 4 inspeksi di ruang boiler bawah tanah tanpa sinyal; seluruh angka dan foto terunggah otomatis begitu ia keluar ke area bengkel. Latihan: susun daftar uji skenario *offline sync* 5 langkah.</p>
  <h4>Batas Cakupan</h4><p>Detail arsitektur basis data lokal perangkat berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung keberhasilan implementasi di fasilitas berjaringan terbatas (Bab 2A). Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Meluncurkan mobile CMMS tanpa menguji sinyal di area terpencil pabrik sehingga pekerjaan lapangan hilang saat aplikasi tertutup.</p>
  </details>

  <details>
  <summary><h3>C. Pemanfaatan Foto, Video Singkat, dan Dictation di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Memperkaya catatan teknis dengan bukti visual yang jauh lebih cepat dan akurat dibanding mengetik panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Standar foto *before–after* (bukan foto gelap/blur), penandaan batas ukuran foto agar menghemat kuota penyimpanan, penggunaan fitur suara-ke-teks (*voice-to-text*) untuk catatan temuan.</p>
  <h4>Poin bahasan</h4><p>Aturan penamaan/konteks: setiap foto wajib tertaut ke nomor WO dan tag aset; hindari memotret wajah pekerja atau dokumen rahasia tanpa kebutuhan teknis.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar bukti visual: pasangan foto konteks lokasi dan jarak dekat bagian rusak yang tertaut langsung ke nomor WO terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan 2 foto minimum untuk kerusakan besar: (1) foto konteks lokasi/aset; (2) foto jarak dekat bagian yang rusak dan nomor seri/nameplate bila diganti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi melampirkan foto kondisi gigi gearbox yang aus langsung dari HP sehingga planner bisa memverifikasi tingkat keparahan tanpa berjalan ke lokasi. Latihan: tulis panduan foto lapangan 1 paragraf.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analitik pengenalan citra AI otomatis.</p>
  <h4>Keterkaitan</h4><p>Memperkuat bukti penutupan WO Bab 8E. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mengunggah foto beresolusi mentah tak terkendali tanpa keterangan sehingga ruang penyimpanan cloud cepat penuh.</p>
  </details>

  <details>
  <summary><h3>D. Peran Supervisor dan Champion Lapangan Saat Transisi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi penolakan budaya dari pencatatan kertas menuju aplikasi mobile.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pemilihan 1–2 *super user / champion* dari kalangan teknisi senior per shift untuk mendampingi rekan sejawat; pendekatan pembinaan (*coaching*), bukan pengawasan ketat di awal.</p>
  <h4>Poin bahasan</h4><p>Jadwal dukungan langsung (*floor walking*) selama 2 minggu pertama *go-live*; perbaikan cepat atas hambatan kecil antarmuka yang dikeluhkan pengguna.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Super user / champion</em>: teknisi senior terpilih per shift yang mendampingi rekan kerja secara langsung pada masa transisi mobile.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ritual harian 10 menit: supervisor mengecek tiket mobile masuk pada akhir shift dan memberi umpan balik positif pada catatan lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu teknisi senior yang awalnya ragu dilibatkan dalam pengujian tablet selama pilot sehingga berbalik menjadi mentor paling aktif di regunya. Latihan: susun rencana pendampingan pilot 2 minggu.</p>
  <h4>Batas Cakupan</h4><p>Teori psikologi organisasi perubahan dibahas terpisah di Bidang 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci keberhasilan tahap peluncuran Bab 17. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Membagikan tablet ke seluruh teknisi pada Senin pagi dengan buku manual PDF 80 halaman tanpa pendampingan langsung.</p>
  </details>

  <details>
  <summary><h3>E. Kebijakan Perangkat, Pengisian Daya, dan Keselamatan Area Berbahaya</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keandalan fisik perangkat keras di lingkungan industri berdebu, basah, atau berisiko percikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pemilihan casing pelindung industri (IP65/IP67), stasiun pengisian daya bersama di bengkel, dan aturan ketat perangkat non-ledak (*intrinsically safe*) di zona berbahaya bila berlaku.</p>
  <h4>Poin bahasan</h4><p>Larangan membawa ponsel non-sertifikasi ke zona mudah terbakar; aturan pengamanan layar (*PIN/lock*) untuk menjaga keutuhan transaksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Perlindungan perangkat industri: selubung IP65/IP67 dan kepatuhan larangan perangkat non-sertifikasi di zona berisiko percikan/ledakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa fisik: sediakan dok pengisian berlabel nomor perangkat di ruang istirahat teknisi dan protokol pembersihan rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tablet dibekali sarung anti-bentur dan tali bahu agar kedua tangan teknisi bebas saat menaiki tangga akses. Latihan: tentukan spesifikasi perangkat dasar untuk 2 zona pabrik berbeda.</p>
  <h4>Batas Cakupan</h4><p>Rincian klasifikasi zona gas dan peralatan *explosion proof* di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Menjamin keselamatan penggunaan mobile CMMS di lapangan. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membeli tablet kantor tipis tanpa pelindung sehingga separuh layar retak dalam bulan pertama pemakaian bengkel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Laporan Operasional dan Dashboard CMMS/EAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan laporan praktis untuk kebutuhan operasional harian, mingguan, dan kualitas data sistem—bukan teori KPI MTBF/MTTR/OEE Buku 25.</p>
  <details>
  <summary><h3>A. Memisahkan Laporan Operasional Harian dari Dashboard Eksekutif</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tampilan tepat guna sesuai kebutuhan peran (teknisi, planner, supervisor, manajer).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Layar planner berfokus pada antrean `WAITING_PLAN`, `WAITING_PARTS`, dan `READY`; layar supervisor berfokus pada tiket hari ini dan *overdue*; layar manajer berfokus pada tren biaya & ringkasan bulanan.</p>
  <h4>Poin bahasan</h4><p>Prinsip *exception-based reporting*: soroti hanya item bermasalah (tiket tertahan $>14$ hari, WO tanpa kode gagal, biaya ekstrem) agar tindakan cepat dapat diambil.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Exception-based reporting</em>: dashboard operasional ringkas (5–7 kartu) yang menyorot anomali seperti tiket tertahan $>14$ hari atau biaya ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi setiap dashboard operasional maksimal 5–7 kartu visual yang muat dalam satu layar tanpa menggulir panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: layar pagi planner langsung menampilkan '12 WR baru perlu triage, 5 WO siap masuk jadwal, 3 WO tertahan part >14 hari'. Latihan: rancang tata letak 1 halaman dashboard planner.</p>
  <h4>Batas Cakupan</h4><p>Definisi formula KPI keandalan (MTBF/MTTR/OEE/TEEP) dan benchmark eksekutif dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan struktur status Bab 8A secara langsung. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu layar raksasa berisi 30 grafik warna-warni yang membingungkan dan tak pernah dipakai mengambil keputusan.</p>
  </details>

  <details>
  <summary><h3>B. Laporan Kualitas Data dan Kepatuhan Penutupan Tiket</h3></summary>
  <p><strong>Catatan:</strong> Memantau kesehatan database secara berkala agar laporan teknis tidak menyesatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Metrik kebersihan sistem: % WO tertutup tanpa kode PCR, % WO tanpa jam aktual, % aset tanpa atribut kritis, dan daftar tag duplikat baru.</p>
  <h4>Poin bahasan</h4><p>Target bertahap kebersihan data: bulan 1–3 ($\ge 75\%$), bulan 4–6 ($\ge 85\%$), kondisi stabil ($\ge 95\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator kualitas data CMMS: persentase kelengkapan kode PCR, jam aktual, dan atribut kritis dengan target bertahap $\ge 75\% \to 85\% \to 95\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan laporan kualitas data otomatis setiap Senin pagi untuk dibahas singkat selama 10 menit pada rapat koordinasi perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan mengungkap 28% tiket mekanik minggu lalu ditutup tanpa kode `Cause`; supervisor langsung membina dua regu terkait. Latihan: buat tabel audit kualitas data 5 indikator.</p>
  <h4>Batas Cakupan</h4><p>Audit substansi kualitas pengerjaan fisik PM dibahas di Buku 23 Bab 16A.</p>
  <h4>Keterkaitan</h4><p>Mengawal tata kelola data jangka panjang Bab 16. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Menghasilkan laporan analisis biaya dan keandalan bulanan di atas data yang separuh kolomnya masih kosong.</p>
  </details>

  <details>
  <summary><h3>C. Analisis Pareto Aset Bermasalah (*Bad Actors*) dari CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan histori WO terstruktur untuk mengidentifikasi mesin penyedot biaya dan jam kerja terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pengelompokan total biaya material+tenaga kerja dan frekuensi WO `EM/CM` berdasarkan tag aset dan kelas peralatan selama 12 bulan.</p>
  <h4>Poin bahasan</h4><p>Prinsip 80/20: urutkan aset dari biaya atau frekuensi gagal tertinggi; pilih 5–10 unit teratas untuk diteruskan ke tim keandalan/FMEA.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis Pareto <em>bad actor</em>: pemeringkatan 5–10 aset dengan biaya dan frekuensi tiket `EM/CM` tertinggi (mengecualikan proyek `MOD`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan laporan mengecualikan tiket `MOD/PROJECT` agar biaya modifikasi satu kali tidak menyamarkan kerusakan berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 180 mesin pabrik, 9 unit teratas (5%) menyerap 47% seluruh pengeluaran perbaikan korektif darurat tahun ini. Latihan: urutkan tabel 6 aset berdasarkan total biaya dan tandai 2 *bad actor*.</p>
  <h4>Batas Cakupan</h4><p>Investigasi teknis akar masalah mesin berada di rumpun Analisis Kegagalan dan FMEA.</p>
  <h4>Keterkaitan</h4><p>Menjadi keluaran bernilai tinggi dari disiplin pengkodean Bab 4 dan penutupan Bab 8E. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan *bad actor* hanya berdasarkan jumlah tiket tanpa memperhitungkan biaya maupun dampak downtime.</p>
  </details>

  <details>
  <summary><h3>D. Pelacakan Biaya Perawatan per Area, Kelas Aset, dan Jenis Kerja</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan integrasi jam kerja dan transaksi material untuk visibilitas anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pemisahan porsi biaya `PM` vs `CM/EM` vs `CAL` per pusat biaya (*cost center*); perbandingan realisasi terhadap anggaran bulanan.</p>
  <h4>Poin bahasan</h4><p>Gunakan agregasi dari *Functional Location* (Bab 3B) agar biaya tetap melekat di lini proses meski mesin fisik sempat dirotasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Total Biaya WO} = \text{Biaya Labor Standar} + \text{Biaya Material Bersih} + \text{Biaya Jasa Kontraktor}$, diagregasi per *FLOC*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Formula cek kewajaran: $\text{Total Biaya WO} = \text{Biaya Labor Standar} + \text{Biaya Material Bersih} + \text{Biaya Jasa Kontraktor}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: biaya area utilitas melonjak 30% di bulan ke-5 akibat satu jasa overhaul kompresor besar; pemisahan jenis kerja langsung menjelaskan penyebabnya. Latihan: susun tabel ringkasan biaya 3 jenis kerja untuk 2 area.</p>
  <h4>Batas Cakupan</h4><p>Laporan akuntansi aset korporat dan kalkulasi MC/RAV eksekutif dibahas di ERP/Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menyajikan hasil nyata integrasi material Bab 12. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mencampur biaya perbaikan rutin dengan biaya proyek instalasi mesin baru dalam satu grafik anggaran.</p>
  </details>

  <details>
  <summary><h3>E. Standardisasi Definisi Laporan dan Ekspor Terjadwal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah munculnya dua angka berbeda dari dua laporan dengan nama yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kamus laporan resmi (*report catalog*): nama laporan, filter status default, sumber kolom, pemilik definisi, dan jadwal distribusi PDF/tautan.</p>
  <h4>Poin bahasan</h4><p>Aturan satu definisi: jika ada dua manajer mengunduh 'Laporan WO Terlambat', keduanya wajib mendapat hasil identik karena filter tanggal/status terkunci di template bersama.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Report catalog</em>: daftar laporan resmi terstandar dengan filter tanggal/status terkunci agar tidak terjadi perbedaan angka antar-rapat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan laporan teruji dalam folder bersama (*shared library*) dan batasi hak ubah rumusnya hanya untuk admin CMMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan bulanan 'Overdue PM' kini mengunci pengecualian aset berstatus `IDLE/RETIRED` sehingga angkanya konsisten antar-rapat. Latihan: lengkapi spesifikasi 1 kartu katalog laporan.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi tool BI eksternal seperti Power BI di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup modul pelaporan menuju tata kelola Bab 16. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan setiap staf mengunduh data mentah lalu menghitung ulang dengan filter Excel pribadi yang berbeda-beda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Tata Kelola Data (Data Governance) dan Hak Akses</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan struktur data CMMS tetap bersih, aman dari perubahan liar, dan memiliki penanggung jawab jelas selama bertahun-tahun.</p>
  <details>
  <summary><h3>A. Matriks Peran dan Hak Akses (*Role-Based Access Control*)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan antara kemudahan akses lapangan dan perlindungan data induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembagian peran baku: `Requester/Operator` (buat WR, lihat status), `Technician` (isi WO/ukur/foto), `Planner/Scheduler` (atur job plan, jadwal, reservasi), `Supervisor` (tutup teknis), `CMMS Admin/Data Steward` (ubah master/hierarki).</p>
  <h4>Poin bahasan</h4><p>Prinsip *least privilege*: hanya berikan izin hapus/ubah master aset kepada peran *Data Steward* agar struktur hierarki tidak berubah secara tak sengaja.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Role-Based Access Control</em> (RBAC): matriks izin akses berprinsip <em>least privilege</em> untuk 5 peran utama (Operator, Teknisi, Planner, Supervisor, Admin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: tidak ada pengguna umum yang diizinkan menghapus record histori WO (`DELETE` dimatikan; gunakan status `CANCELLED` beserta alasan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator dapat melihat riwayat perbaikan dan mengirim *work request*, tetapi tidak bisa mengubah tanggal jatuh tempo PM. Latihan: petakan hak baca/tulis/ubah/hapus untuk 5 peran pada 4 objek data.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar manajemen keamanan informasi ISO 27001 perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keutuhan seluruh kerja pembersihan data Bab 3–6. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Memberikan akses administrator penuh kepada semua supervisor dan planner karena dianggap lebih praktis.</p>
  </details>

  <details>
  <summary><h3>B. Peran Data Steward dan Standar Pemeliharaan Master Data</h3></summary>
  <p><strong>Catatan:</strong> Menunjuk pemilik resmi yang bertanggung jawab menjaga disiplin penamaan dan kode referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tanggung jawab *Data Steward*: menyetujui tag aset baru, memantau duplikasi katalog suku cadang, meninjau daftar kode PCR setiap tahun, serta melatih pengguna baru.</p>
  <h4>Poin bahasan</h4><p>Alokasi waktu realistis: pada pabrik menengah, peran ini bisa dijalankan paruh waktu oleh *reliability engineer* atau *senior planner* dengan SLA persetujuan tag baru maksimal 2 hari kerja.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Data Steward</em>: penanggung jawab resmi yang memvalidasi tag aset baru, mencegah duplikasi part, dan mengawasi kebersihan kode referensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan formulir ringkas penambahan aset/suku cadang sehingga teknisi tidak membuat kode sementara sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap mesin baru hasil proyek modifikasi wajib didaftarkan oleh *Data Steward* sebelum tim operasi mengizinkan serah terima produksi. Latihan: tulis deskripsi peran 5 poin untuk *CMMS Data Steward*.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur organisasi IT korporat penuh.</p>
  <h4>Keterkaitan</h4><p>Menopang perubahan hierarki terkendali Bab 3E. Sumber: [S2] Sharecat; [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tanggung jawab kualitas data mengambang 'milik semua orang' sehingga akhirnya tidak ada yang mengawasinya.</p>
  </details>

  <details>
  <summary><h3>C. Jejak Audit (*Audit Trail*) dan Pengendalian Perubahan Kritis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap perubahan penting pada jadwal statutori atau biaya terekam otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Informasi minimum jejak audit: siapa yang mengubah, kapan, nilai lama, nilai baru, dan alasan perubahan; prioritas pada jadwal PM regulasi, status WO tertutup, dan penyesuaian stok.</p>
  <h4>Poin bahasan</h4><p>Kewajiban mengisi alasan perubahan (*reason code*) saat memundurkan tanggal jatuh tempo PM atau membatalkan WO aktif.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Audit trail</em>: catatan otomatis siapa, kapan, nilai lama, nilai baru, dan alasan pada setiap perubahan jadwal statutori atau status WO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan peninjauan acak *audit log* setiap kuartal oleh manajer perawatan untuk mencegah manipulasi angka kepatuhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem merekam siapa yang memindahkan tanggal jatuh tempo uji katup pengaman dari Maret ke April beserta alasan tertulisnya. Latihan: identifikasi 5 aksi kritis yang wajib berjejak audit.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan audit keamanan siber TI berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung integritas laporan kepatuhan Buku 23 Bab 16. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan pengeditan tanggal jatuh tempo PM statutori secara diam-diam tanpa menyimpan nilai sebelumnya.</p>
  </details>

  <details>
  <summary><h3>D. Kebijakan Retensi, Arsip Data, dan Pencadangan (Backup)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kelangsungan operasional dan akses riwayat jangka panjang jika terjadi gangguan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kebijakan retensi minimum WO dan sertifikat inspeksi sesuai kebutuhan internal/regulasi; uji pemulihan cadangan (*backup restore test*) minimal setahun sekali; prosedur darurat formulir kertas sementara saat sistem turun.</p>
  <h4>Poin bahasan</h4><p>Siapkan bundel formulir kertas `WO-DOWNTIME` di bengkel agar operasional tetap tercatat selama pemeliharaan server lalu diinput ulang segera setelah pulih.</p>
  <h4>Definisi &amp; notasi</h4><p><em>RTO</em> (<em>Recovery Time Objective</em>) dan bundel `WO-DOWNTIME`: target waktu pemulihan server serta prosedur kertas darurat sementara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist kelangsungan: konfirmasi lokasi penyimpanan cadangan terpisah dan dokumentasikan waktu maksimum pemulihan (*RTO*) bersama tim IT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pembaruan server cloud selama 2 jam, teknisi menggunakan formulir cetak ringkas dan admin memasukkannya ke CMMS pada sore hari. Latihan: susun prosedur singkat 4 langkah *system downtime contingency*.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur *disaster recovery* pusat data.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keandalan operasional CMMS harian. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menyadari file cadangan rusak baru pada hari ketika sistem utama benar-benar mengalami kegagalan.</p>
  </details>

  <details>
  <summary><h3>E. Audit Kesehatan Master Data Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga database tetap ramping dan mencerminkan kondisi pabrik terbaru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Agenda tahunan: identifikasi aset tanpa transaksi selama 3 tahun (verifikasi masih ada atau sudah dibongkar), bersih-bersih kode PCR tak terpakai, tinjau daftar hak akses karyawan yang sudah pindah/keluar.</p>
  <h4>Poin bahasan</h4><p>Indikator penutupan audit: (1) nol akun aktif milik mantan karyawan; (2) 100% aset pensiun berstatus `RETIRED`; (3) daftar perubahan kode terdokumentasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit kesehatan tahunan: pemeriksaan aset tanpa transaksi 3 tahun, pembersihan kode PCR usang, dan pencabutan akun mantan karyawan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit bersama 1 perwakilan operasi dan 1 perwakilan gudang dalam satu sesi setengah hari setiap akhir tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit menemukan 19 akun pengguna nonaktif masih memegang lisensi berbayar sehingga perusahaan menghemat biaya langganan tahun berikutnya. Latihan: buat checklist audit tahunan 6 butir.</p>
  <h4>Batas Cakupan</h4><p>Audit keuangan persediaan tahunan mengikuti aturan ERP.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran tata kelola data sebelum peta jalan implementasi Bab 17–19. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Terus membayar lisensi penuh untuk akun staf yang sudah resign sejak tahun lalu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Peta Jalan Implementasi dan Peluncuran CMMS/EAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum urutan implementasi bertahap yang realistis agar risiko kegagalan proyek perangkat lunak dapat ditekan.</p>
  <details>
  <summary><h3>A. Pembentukan Tim Proyek dan Sponsor Eksekutif</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dukungan pimpinan dan perwakilan lintas fungsi sejak hari pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peran wajib tim inti: Sponsor (Manajer Pabrik/Perawatan), Project Manager, CMMS Admin/*Data Steward*, Lead Planner, Perwakilan Gudang, Perwakilan Operasi, dan Champion Teknisi.</p>
  <h4>Poin bahasan</h4><p>Aturan alokasi waktu: anggota inti wajib diberi waktu terdedikasi (tidak hanya 'dikerjakan di sela kesibukan rutin') selama masa persiapan dan migrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Komposisi tim inti: Sponsor, Project Manager, <em>Data Steward</em>, Lead Planner, perwakilan Gudang, perwakilan Operasi, dan Champion Teknisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapat mingguan 45 menit memantau kemajuan data, risiko jadwal, dan hambatan keputusan tanpa membahas detail teknis berkepanjangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keterlibatan supervisor operasi sejak awal membuat formulir *work request* mudah diterima operator saat peluncuran. Latihan: petakan daftar nama/peran tim implementasi 7 posisi.</p>
  <h4>Batas Cakupan</h4><p>Metodologi manajemen proyek korporat PMBOK di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan eksekusi fase data Bab 17B–C. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan seluruh proyek CMMS kepada departemen IT tanpa keterlibatan aktif planner dan supervisor perawatan.</p>
  </details>

  <details>
  <summary><h3>B. Tahap Pilot pada Satu Area Kritis (Minimum Viable Go-Live)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keandalan proses, data, dan layar mobile pada lingkup kecil sebelum ekspansi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kriteria area pilot: 10–15% aset pabrik, cakupan masalah beragam, dipimpin supervisor suportif, dan berdurasi uji coba 4–6 minggu.</p>
  <h4>Poin bahasan</h4><p>Tujuan pilot bukan mencari kesempurnaan fitur, melainkan menguji: kejelasan hierarki, kecepatan alur WR→WO, reservasi gudang, pengisian mobile, dan kualitas laporan tutup.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pilot area</em>: lingkungan uji coba terbatas (10–15% aset pabrik selama 4–6 minggu) sebelum perluasan ke seluruh fasilitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gerbang lanjut (*rollout gate*): perbaiki 100% cacat alur kritis yang muncul di pilot sebelum membuka akses ke seluruh pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama pilot di lini pengemasan ditemukan bahwa kode `Cause` terlalu rumit sehingga disederhanakan menjadi 10 opsi per kelas sebelum diterapkan ke lini lain. Latihan: susun 5 kriteria sukses area pilot.</p>
  <h4>Batas Cakupan</h4><p>Rencana pelatihan skala luas dibahas pada Bab 17D.</p>
  <h4>Keterkaitan</h4><p>Menurunkan risiko kekacauan seluruh pabrik pada hari pertama *go-live*. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Melakukan *big-bang launch* ke 500 teknisi dan 10 area sekaligus tanpa pernah menguji proses pada satu lini kecil.</p>
  </details>

  <details>
  <summary><h3>C. Strategi Ekspansi Bertahap dan Penghentian Pencatatan Ganda</h3></summary>
  <p><strong>Catatan:</strong> Memastikan transisi menyeluruh selesai tepat waktu tanpa membiarkan dua sistem hidup bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pola ekspansi area demi area tiap 2–4 minggu; tanggal batas resmi (*hard cutover*) penghentian spreadsheet/kertas lama; pengarsipan berkas lama menjadi mode baca-saja.</p>
  <h4>Poin bahasan</h4><p>Bahaya sistem ganda: jika teknisi tetap boleh melapor lewat kertas dan CMMS sekaligus, data akan selalu pincang dan beban kerja berlipat dua.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Hard cutover</em>: tanggal batas resmi penghentian pencatatan kertas/spreadsheet lama dan penguncian arsip menjadi baca-saja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur transisi bersih: pada hari `cutover`, kumpulkan formulir lama, kunci folder spreadsheet bersama menjadi *read-only*, dan arahkan semua permintaan ke antrean CMMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh area utilitas pindah penuh dalam gelombang 1, diikuti lini produksi utama di gelombang 2 satu bulan kemudian. Latihan: rancang linimasa ekspansi 12 minggu untuk 3 area pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum penghentian lisensi perangkat lunak lama.</p>
  <h4>Keterkaitan</h4><p>Mengikat hasil migrasi data Bab 6. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pencatatan kertas dan CMMS berjalan paralel selama setahun tanpa tanggal penghentian tegas.</p>
  </details>

  <details>
  <summary><h3>D. Kurikulum Pelatihan Berbasis Peran (Role-Based Training)</h3></summary>
  <p><strong>Catatan:</strong> Melatih setiap kelompok pengguna hanya pada layar dan transaksi yang benar-benar mereka pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Durasi ringkas praktis: Operator (30 menit: buat WR & cek status), Teknisi (90 menit: mobile WO, ukur, foto, tutup), Planner/Supervisor (3 jam: triage, job plan, jadwal, reservasi, laporan), Admin (1 hari).</p>
  <h4>Poin bahasan</h4><p>Format *hands-on*: gunakan data aset nyata dari pabrik sendiri (bukan contoh mesin asing) dan berikan kartu saku panduan 1 lembar (*cheat sheet*).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Role-based training</em>: pelatihan praktik langsung berdurasi ringkas (30 menit–1 hari) memakai data aset nyata sesuai layar tiap peran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kompetensi sederhana: setiap peserta wajib menyelesaikan 1 skenario transaksi nyata dari awal hingga akhir sebelum keluar kelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kelas teknisi selesai dengan setiap orang langsung memindai QR pompa latihan, mencatat satu nilai suhu, dan melampirkan satu foto uji. Latihan: susun agenda latihan 90 menit untuk teknisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas LMS HRD perusahaan penuh.</p>
  <h4>Keterkaitan</h4><p>Menopang adopsi mobile Bab 14D. Sumber: [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan semua peran (operator, teknisi, manajer) dalam satu sesi ceramah 4 jam berisi seluruh menu aplikasi.</p>
  </details>

  <details>
  <summary><h3>E. Dukungan Intensif Pasca-Go-Live (*Hypercare* 30–90 Hari)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga momentum adopsi pada masa paling rawan setelah sistem resmi beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Periode *hypercare*: posko pertanyaan cepat minggu 1–2; tinjauan kualitas data mingguan minggu 3–8; survei kepuasan dan penyederhanaan hambatan pada Hari 90.</p>
  <h4>Poin bahasan</h4><p>Tangani setiap keluhan bug/bingung dalam 24 jam agar pengguna merasa didukung dan tidak kembali ke kebiasaan lama.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Hypercare</em>: masa dukungan intensif 30–90 hari pasca-peluncuran untuk menyelesaikan kendala pengguna dalam 24 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapat penutupan *hypercare* Hari 90: bandingkan target kualitas data dengan kondisi aktual dan serahkan pengelolaan rutin ke *Data Steward*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama dua minggu pertama *hypercare*, planner berkeliling bengkel pukul 15.00 setiap hari membantu teknisi menutup tiket mobile dalam 2 menit. Latihan: buat jadwal aktivitas dukungan 4 minggu pertama.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kematangan jangka panjang dilanjutkan pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup fase proyek implementasi menuju operasi stabil. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membubarkan tim proyek segera pada hari *go-live* tanpa menyiapkan masa pendampingan intensif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Pemecahan Masalah Umum dan Peningkatan Kematangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas diagnosis dan pemulihan ketika sistem CMMS/EAM sudah berjalan namun gagal memberi manfaat optimal (*shelfware*).</p>
  <details>
  <summary><h3>A. Mendiagnosis Gejala Sistem 'Shelfware' atau Sekadar Arsip Digital</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tanda-tanda bahwa CMMS hanya dipakai sebagai formalitas administrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gejala utama: tiket baru diinput seminggu setelah pekerjaan selesai, deskripsi penuh kata 'OK/Selesai', tidak ada tautan part gudang, dan laporan tidak pernah dibuka saat rapat.</p>
  <h4>Poin bahasan</h4><p>Uji akar masalah: apakah masalah ada di *perangkat lunak* (lambat/rumit), *data* (tag tak ditemukan), atau *proses/kepemimpinan* (tutup tiket tak diperiksa)?</p>
  <h4>Definisi &amp; notasi</h4><p><em>Shelfware</em>: kondisi ketika sistem CMMS tetap dibayar namun hanya menjadi arsip formalitas yang tidak dipakai mengambil keputusan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan perbaikan: bersihkan dulu alur kerja & peran manusia → rapikan aset kritis kelas A → sederhanakan layar → baru evaluasi ulang perlu tidaknya ganti aplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik mengeluhkan CMMS buruk, padahal audit mengungkap 40% aset belum terdaftar dan tak ada satu pun peran planner yang meninjau antrean. Latihan: diagnosis 3 gejala sistem tidak efektif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses pengadaan ulang vendor (Bab 2).</p>
  <h4>Keterkaitan</h4><p>Membantu penyelamatan investasi sistem yang sudah terlanjur berjalan. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli perangkat lunak CMMS merek baru padahal akar masalahnya adalah disiplin proses dan data.</p>
  </details>

  <details>
  <summary><h3>B. Memulihkan Master Data yang Terlanjur Berantakan (*Data Remediation*)</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan database aktif secara bertahap tanpa menghentikan operasi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Strategi berbasis risiko: mulai dari 20% aset kelas A penyumbang 80% kerusakan; bekukan pembuatan tag bebas; jalankan pembersihan paralel di akhir minggu lalu terapkan perubahan terkendali.</p>
  <h4>Poin bahasan</h4><p>Jangan mencoba memperbaiki 10.000 baris data sekaligus; targetkan 1 area proses selesai bersih setiap bulan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Data remediation</em>: pembersihan bertahap database aktif dimulai dari 20% aset kelas A penyumbang 80% gangguan tanpa menghentikan operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah praktis: kunci daftar dropdown kelas/PCR → gabungkan tag ganda secara bertahap → lengkapi eBOM hanya untuk aset kelas A terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 90 hari, tim berhasil membersihkan seluruh 85 aset kritis lini 1 sehingga laporan biaya dan kerusakan mulai dipercaya manajemen. Latihan: susun rencana remediasi bertahap 3 bulan.</p>
  <h4>Batas Cakupan</h4><p>Teknis ekstraksi awal tetap merujuk pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Memulihkan kepercayaan pengguna terhadap akurasi laporan Bab 15. Sumber: [S1] Pardus Consulting; [S3] Spartakus Technologies.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pencatatan harian seluruh pabrik selama sebulan hanya demi membersihkan data historis lama.</p>
  </details>

  <details>
  <summary><h3>C. Mengatasi Kebocoran Data (*Pencil-Whipping* dan Kode 'Lain-lain')</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan kualitas catatan penutupan tiket dari formalitas menuju data bernilai rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pengurangan opsi *catch-all* ('Lain-lain/Other'); mewajibkan catatan singkat bila 'Lain-lain' dipilih; menampilkan contoh manfaat nyata catatan teknisi (misal perbaikan berulang akhirnya terpecahkan).</p>
  <h4>Poin bahasan</h4><p>Tinjau tren 3 bulan: jika satu kode mencakup $>40\%$ semua penutupan tiket, berarti daftar pilihan kode belum relevan dengan kerusakan nyata di mesin.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Catch-all code</em>: kode umum seperti `LAIN-LAIN` yang melampaui ambang 40% penutupan tiket dan menandakan daftar kode tidak relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan apresiasi publik pada teknisi yang menulis temuan diagnostik paling jelas di rapat pagi bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika kode 'Lain-lain' turun dari 58% ke 12% setelah daftar kode disesuaikan per kelas aset, tim langsung menemukan pola kegagalan utama segel pompa. Latihan: perbaiki 5 opsi kode yang terlalu umum.</p>
  <h4>Batas Cakupan</h4><p>Audit mutu fisik lapangan dibahas pada Buku 23 Bab 16A.</p>
  <h4>Keterkaitan</h4><p>Mengangkat kualitas input bagi analisis *bad actor* Bab 15C. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan opsi `LAIN-LAIN` menjadi pilihan default paling atas di menu *drop-down* layar ponsel.</p>
  </details>

  <details>
  <summary><h3>D. Tingkatan Kematangan Pemanfaatan CMMS/EAM (Level 1–4)</h3></summary>
  <p><strong>Catatan:</strong> Menilai posisi perkembangan sistem saat ini dan menentukan langkah peningkatan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Level 1 (*Kertas/Spreadsheet*): reaktif dan terpisah; Level 2 (*CMMS Dasar*): aset & WO tercatat terpusat; Level 3 (*Disiplin Terpadu*): PM/meter, reservasi gudang, dan mobile berjalan rutin; Level 4 (*Optimalisasi*): analitik keandalan, integrasi SCADA/ERP, dan tata kelola data matang.</p>
  <h4>Poin bahasan</h4><p>Target realistis tahun pertama implementasi adalah naik kokoh ke Level 2–3 sebelum mengejar otomasi lanjutan Level 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kematangan Level 1–4: skala perkembangan dari kertas/spreadsheet (L1) hingga integrasi SCADA/ERP dan analitik matang (L4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi skor mandiri tiap 6 bulan pada 4 pilar: Master Data, Alur WO, Integrasi Material, dan Laporan/Tata Kelola.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fasilitas yang sudah stabil di Level 3 mulai memprioritaskan integrasi pembacaan meter SCADA untuk menghemat waktu pencatatan manual. Latihan: tentukan level saat ini dan 2 target prioritas 6 bulan.</p>
  <h4>Batas Cakupan</h4><p>Kematangan manajemen aset korporat ISO 55001 penuh dibahas di Buku 42.</p>
  <h4>Keterkaitan</h4><p>Memberikan peta perkembangan jangka panjang dari Bab 17. Sumber: [S2] Sharecat; [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mengejar fitur analitik prediktif Level 4 saat pencatatan WO dan kode gagal Level 2 belum konsisten.</p>
  </details>

  <details>
  <summary><h3>E. Optimasi Berkelanjutan dan Penyederhanaan Alur Kerja</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sistem tetap ringan seiring pertumbuhan fitur dan perubahan struktur organisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ritual tinjauan tahunan alur kerja: hapus field wajib yang tidak pernah dipakai laporan; pangkas persetujuan berjenjang yang memperlambat tiket kecil; perbarui job plan & kode referensi sejalan teknologi baru.</p>
  <h4>Poin bahasan</h4><p>Prinsip pengurangan friksi: setiap penambahan 1 field wajib baru di layar harus diimbangi penghapusan 1 field yang tak terpakai atau bukti manfaat analisis yang jelas.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Friction reduction</em>: prinsip keseimbangan bahwa setiap penambahan satu kolom wajib baru harus disertai evaluasi penghapusan kolom tak terpakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan 5 keluhan pengguna teratas setiap semester dan selesaikan minimal 3 sebagai bukti sistem mendengarkan tim lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghapus 4 kolom redundan pada layar konversi WR memangkas waktu admin planner hingga 3 jam setiap minggu. Latihan: evaluasi 1 layar kerja untuk menemukan 3 field yang dapat disederhanakan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembaruan perangkat keras server vendor.</p>
  <h4>Keterkaitan</h4><p>Menjaga kelincahan operasi CMMS jangka panjang. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Menambah terus field wajib baru setiap ada satu insiden hingga formulir menjadi beban birokrasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terapan dan Peta Integrasi Rumpun</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyajikan contoh nyata implementasi data induk dan alur kerja serta memetakan keterkaitan CMMS/EAM dengan buku-buku terkait.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Penyusunan Register 17.500 Aset ISO 14224</h3></summary>
  <p><strong>Catatan:</strong> Meninjau praktik terbaik pembangunan data induk berskala besar dari dokumen teknik otoritatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Referensi kasus Pardus Consulting: 17.500 item pabrik di 10 area proses dibangun dari P&ID, daftar peralatan, dan register lama; penerapan 9 tingkat ISO 14224; berhenti di *maintainable item* sementara suku cadang di BOM.</p>
  <h4>Poin bahasan</h4><p>Pelajaran kunci: menetapkan standar penamaan, batas peralatan, dan format unggah di awal mencegah ribuan koreksi manual setelah *go-live*.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur replikasi register skala besar: <em>Standards → Extract → Classify/Reconcile → Test Load</em> untuk mencegah koreksi manual pasca-*go-live*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur replikasi skala menengah: terapkan 4 langkah yang sama (*Standards → Extract → Classify/Reconcile → Test Load*) untuk skala 500–2.000 aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh dampak: skrip validasi menangkap duplikat dan record yatim sebelum pemuatan ke lingkungan produksi sehingga hari peluncuran bebas kekacauan. Latihan: sesuaikan 4 tahap kasus ini untuk pabrik 300 aset.</p>
  <h4>Batas Cakupan</h4><p>Bukan klaim angka universal untuk semua industri.</p>
  <h4>Keterkaitan</h4><p>Merangkum penerapan langsung Bab 3, Bab 4, Bab 5, dan Bab 6. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke unggah massal tanpa langkah *Standards* dan *Test Load*.</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Pembersihan Katalog Part Multi-OEM</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penghematan nyata dari normalisasi deskripsi suku cadang dan tautan *where-used*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan studi kasus 2: pembersihan katalog part multi-oem untuk mendukung akurasi data induk dan kelancaran alur kerja CMMS/EAM.</p>
  <h4>Poin bahasan</h4><p>Situasi awal: 3 lini mesin dari pabrikan berbeda menyimpan bantalan dan seal yang sama di bawah 3 kode gudang terpisah sehingga terjadi stok berlebih sekaligus *stockout* semu.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi multi-OEM: penggabungan kode suku cadang kembar lintas pabrikan mesin melalui verifikasi dimensi dan nomor manufaktur asli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan: terapkan format *Noun–Modifier–Attribute*, cek silang nomor manufaktur asli, gabungkan kode identik ke satu *Master ID*, dan perbarui eBOM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: penurunan duplikasi katalog mengurangi pembelian mendadak yang tidak perlu dan memperjelas perhitungan ketersediaan bersih saat reservasi WO. Latihan: susun daftar 4 langkah audit katalog sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan penghematan modal kerja korporat secara akuntansi.</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan Bab 5C dan Bab 12D. Sumber: [S3] Spartakus Technologies.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kode part hanya dari kemiripan nama tanpa memeriksa ukuran dimensi dan kelas segel fisiknya.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Transformasi Alur Kerja Kertas ke Mobile Offline</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dampak perbaikan disiplin perencanaan dan pencatatan waktu nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan studi kasus 3: transformasi alur kerja kertas ke mobile offline untuk mendukung akurasi data induk dan kelancaran alur kerja CMMS/EAM.</p>
  <h4>Poin bahasan</h4><p>Situasi awal: teknisi membawa lembar cetak pagi, mencatat tangan di area lembap, lalu admin mengetik ulang setiap Jumat sore (keterlambatan data 5 hari).</p>
  <h4>Definisi &amp; notasi</h4><p>Penundaan entri data (<em>data lag</em>): selang hari antara penyelesaian pekerjaan di lapangan dan tersedianya informasi tersebut di sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah transformasi: rancang tampilan mobile 6 kolom wajib, aktifkan mode *offline sync*, cetak stiker QR tahan air, dan tugaskan champion di setiap shift selama *hypercare*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: keterlambatan pembaruan data turun dari 5 hari menjadi harian/real-time dan lampiran foto membantu planner mengambil keputusan lebih cepat. Latihan: petakan 3 risiko utama transisi dan mitigasinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya langganan spesifik merek aplikasi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 7, Bab 8, Bab 13C, dan Bab 14. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan formulir kertas yang buruk mentah-mentah ke aplikasi mobile tanpa memangkas isian tak relevan.</p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus 4: Menyelaraskan CMMS dengan Jadwal PM dan Kitting</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana konfigurasi *suppression* dan reservasi material meningkatkan efisiensi mingguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan studi kasus 4: menyelaraskan cmms dengan jadwal pm dan kitting untuk mendukung akurasi data induk dan kelancaran alur kerja CMMS/EAM.</p>
  <h4>Poin bahasan</h4><p>Situasi awal: tiket PM 1M dan 3M terbit ganda tiap kuartal dan teknisi sering menunggu suku cadang saat WO sudah dicetak di hari pelaksanaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinkronisasi PM–CMMS: kombinasi <em>suppression hierarchy</em>, <em>call horizon</em> H-14, dan reservasi gudang H-3 untuk menghilangkan tiket ganda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konfigurasi: aktifkan *PM suppression hierarchy*, setel *call horizon* H-14, dan kaitkan kit list PM ke reservasi gudang H-3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: banjir tiket ganda hilang dan kepastian ketersediaan part sebelum *schedule freeze* meningkat pesat. Latihan: periksa apakah 4 pengaturan kunci ini aktif di sistem simulasi.</p>
  <h4>Batas Cakupan</h4><p>Optimasi interval matematis Weibull tetap merujuk Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung Buku 23 dengan konfigurasi CMMS Bab 10 dan Bab 12. Sumber: [S1] Pardus Consulting.</p>
  <h4>Kesalahan umum</h4><p>Mengubah interval di kalender tanpa memeriksa efeknya pada reservasi dan *lead time* suku cadang.</p>
  </details>

  <details>
  <summary><h3>E. Peta Keterkaitan CMMS/EAM dengan Buku Terkait dalam Seri</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan transisi jelas agar pembaca melanjutkan pendalaman ke buku pasangan yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan peta keterkaitan cmms/eam dengan buku terkait dalam seri untuk mendukung akurasi data induk dan kelancaran alur kerja CMMS/EAM.</p>
  <h4>Poin bahasan</h4><p>Pemetaan batas: strategi tugas berbasis risiko → Buku 22; tugas & interval PM → Buku 23; data induk, WO, & alur kerja CMMS → Buku 24 (buku ini); metrik MTBF/MTTR/OEE → Buku 25; perencanaan-penjadwalan operasional & backlog → Buku 26; analisis data kondisi & PDM → rumpun Perawatan Prediktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta integrasi rumpun: pemisahan cakupan Buku 22 (RCM), Buku 23 (PM), Buku 24 (CMMS), Buku 25 (KPI), Buku 26 (backlog), dan Buku 27 (PdM).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pembacaan lintas buku: perbaiki dulu kejelasan data dan alur kerja di Buku 24 agar angka KPI di Buku 25 benar-benar mencerminkan kenyataan lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila angka *schedule compliance* di Buku 25 tidak akurat karena status `WAITING_PARTS` tidak dipakai secara konsisten, solusi utamanya berada di disiplin alur kerja Buku 24 Bab 8A. Latihan: petakan 4 masalah perawatan ke buku rujukan paling sesuai.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas isi teknis mendalam buku tetangga maupun *cybersecurity* industri.</p>
  <h4>Keterkaitan</h4><p>Menutup peta besar integrasi rumpun Manajemen Perawatan dan RCM. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan dashboard KPI di Buku 25 dapat berjalan akurat padahal data induk dan disiplin tutup WO di CMMS belum tertib.</p>
  </details>

  <details>
  <summary><h3>F. Daftar Periksa Kesiapan Akhir Implementasi (Master Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh syarat kritis dari Bab 1 hingga Bab 18 ke dalam satu lembar verifikasi siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan daftar periksa kesiapan akhir implementasi (master checklist) untuk mendukung akurasi data induk dan kelancaran alur kerja CMMS/EAM.</p>
  <h4>Poin bahasan</h4><p>Enam gerbang verifikasi: (1) hierarki ISO 14224 & batas peralatan konsisten; (2) tag unik & deskripsi *noun-modifier* bersih; (3) eBOM bebas duplikat; (4) alur status WO & kode PCR terkunci; (5) reservasi material terhubung ke gudang; (6) *Data Steward*, hak akses, dan jadwal *hypercare* aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Enam gerbang kesiapan *cutover*: hierarki ISO 14224, tag bersih, eBOM bebas duplikat, alur WO terkunci, integrasi gudang, dan tata kelola aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kelulusan: seluruh 6 gerbang wajib berstatus `SIAP` (atau memiliki rencana mitigasi bertenggat) sebelum menghentikan pencatatan lama secara permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggunaan checklist enam gerbang ini sebelum *cutover* area produksi utama berhasil mencegah hilangnya 14 jadwal PM penting yang belum teruji satuan waktunya. Latihan: evaluasi kesiapan proyek simulasi menggunakan skor 0/1 pada tiap gerbang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit sertifikasi eksternal ISO 55001 (Buku 42).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 24. Sumber: [S1] Pardus Consulting; [S2] Sharecat.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan gerbang *test load* dan *cutover* hanya demi mengejar tanggal presentasi peluncuran manajemen.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>[S1]</strong> Pardus Consulting — <em>Asset Register, ISO 14224 Hierarchy and CMMS Master Data</em> (<a href="https://pardusconsulting.com/cmms-master-data">https://pardusconsulting.com/cmms-master-data</a>).</li>
<li><strong>[S2]</strong> Sharecat — <em>What Is an Asset Hierarchy? Levels, ISO 14224 &amp; Examples</em> (<a href="https://sharecat-saas.com/glossary/asset-hierarchy">https://sharecat-saas.com/glossary/asset-hierarchy</a>).</li>
<li><strong>[S3]</strong> Spartakus Technologies — <em>Master Data Management: Standardize Equipment Hierarchy, Parts and Bill of Materials (ISO 14224)</em> (<a href="https://spartakustech.com/reliability-services/asset-master-data/">https://spartakustech.com/reliability-services/asset-master-data/</a>).</li>
</ol>
