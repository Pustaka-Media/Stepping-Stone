<h1>FRACAS: Menutup Loop dari Kegagalan ke Tindakan</h1>

<p><strong>Identitas Blueprint:</strong> Bidang 02. TEKNIK MESIN — Cabang 05. Rekayasa Terapan dan Keandalan — Rumpun Teknik Keandalan — Blueprint Buku 09.</p>
<p><strong>Tujuan Buku:</strong> Membekali insinyur keandalan, penyelia mutu, dan manajer rekayasa dengan panduan operasional membangun serta menjalankan sistem FRACAS loop tertutup (<em>Failure Reporting, Analysis, and Corrective Action System</em>): pendeteksian dan pelaporan cepat, karantina barang rusak, pengumpulan data lapangan IEC 60300-3-2, triase analisis, dewan tinjauan gagal (FRB), pengendalian perubahan ECO, kerja sama pemasok (SCAR), gerbang verifikasi (PDR/CDR/FAT/SAT), metrik kesehatan sistem, dan kesiapan audit pelanggan.</p>
<p><strong>Pembaca Sasaran &amp; Prasyarat:</strong> Insinyur keandalan, tim kualitas, pengelola perawatan/servis lapangan, dan manajer proyek pengembangan produk. Tidak mensyaratkan matematika tingkat lanjut.</p>
<p><strong>Batas Cakupan Seri:</strong> Buku 09 berfokus pada tata kelola sistem pelaporan dan verifikasi tindakan tertutup FRACAS. Pemodelan pertumbuhan keandalan berada pada Buku 08, metode RCA per kasus (5-Why dan Ishikawa) berada pada Buku 12, basis pengetahuan taksonomi mode gagal berada pada Buku 18, dan integrasi penuh RCM/CMMS berada pada Buku 20. Tidak membahas sistem manajemen mutu penuh ISO 9001.</p>
<p><strong>Struktur:</strong> 18 bab, 91 subbab (5 subbab pada Bab 1–17; 6 subbab pada Bab 18), masing-masing dilengkapi Brief 7 label wajib dan 1 label opsional <em>Kesalahan umum</em>.</p>

<h2>Daftar Bab Buku 09</h2>

<details>
<summary><h2>Bab 1: Fondasi Reliability Assurance dan Sistem FRACAS</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan peran FRACAS sebagai sistem pelaporan dan verifikasi tindakan korektif tertutup untuk mencegah kegagalan berulang.</p>
  <details>
  <summary><h3>A. Pengertian FRACAS dan prinsip loop tertutup (closed-loop system)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pencatatan kerusakan pasif dari siklus tertutup yang terverifikasi tuntas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan elemen wajib sistem FRACAS sesuai MIL-HDBK-2155 (1995, §3.3).</p>
  <h4>Poin bahasan</h4><p>Banyak pabrik rajin mencatat kerusakan di buku shift tetapi tidak pernah menindaklanjuti; FRACAS memastikan setiap kegagalan dilaporkan, dianalisis akar masalahnya, diberi tindakan korektif permanen, dan diverifikasi ulang sebelum ditutup.</p>
  <h4>Definisi &amp; notasi</h4><p>FRACAS (<em>Failure Reporting, Analysis, and Corrective Action System</em>); <em>closed-loop</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tangkap setiap kegagalan dalam satu tiket bernomor unik. 2. Lakukan analisis teknis untuk menemukan penyebab. 3. Terapkan tindakan korektif dan verifikasi hasilnya melalui uji ulang sebelum menutup tiket.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 50 laporan pompa bocor, hanya tiket yang menyertakan foto seal rusak, akar masalah suhu lebih, revisi spesifikasi FKM, dan bukti uji 200 jam bebas bocor yang boleh berstatus <em>Closed</em>. Latihan: Mengapa buku log kerusakan tanpa tahap verifikasi belum disebut FRACAS?</p>
  <h4>Batas Cakupan</h4><p>Metode RCA langkah demi langkah (5-Why dan Ishikawa) dibahas pada Blueprint Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan seluruh arsitektur alur kerja Bab 2 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menutup laporan kegagalan hanya karena suku cadang baru telah dipasang.</p>
  </details>
  <details>
  <summary><h3>B. Ruang lingkup FRACAS: perangkat keras, perangkat lunak, dan antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak ada kelas kegagalan yang jatuh di celah antar-departemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas aset, subsistem, dan fase operasi yang wajib masuk pelaporan (MIL-HDBK-2155, 1995, §5.1).</p>
  <h4>Poin bahasan</h4><p>FRACAS modern wajib mencakup kegagalan mekanis, listrik, elektronik, bug perangkat lunak tertanam, serta kegagalan antarmuka manusia–mesin sepanjang uji pabrik hingga layanan lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan item; <em>hardware/software fault</em>; fase uji vs lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar seluruh subsistem yang wajib dilacak pada dokumen rencana FRACAS. 2. Tentukan apakah uji perakitan, uji penerimaan (FAT), dan operasi lapangan memakai kode yang sama. 3. Pastikan cacat software dicatat berdampingan dengan hardware.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin pengemas otomatis, 12 bug firmware sensor dihitung dalam satu antrean FRACAS yang sama bersama 8 kerusakan mekanis sehingga prioritas perbaikan tidak terpecah. Latihan: Sebutkan 2 risiko jika laporan software disimpan di sistem terpisah tanpa diketahui tim mekanik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan sistem manajemen mutu menyeluruh ISO 9001.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbedaan laporan cacat vs kegagalan pada subbab 1C.</p>
  <h4>Kesalahan umum</h4><p>Membatasi FRACAS hanya pada kerusakan mekanis besar sambil mengabaikan error sensor berulang.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan kejadian, gangguan (fault), dan kegagalan fungsional (failure)</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan ambang pelaporan agar data lapangan tidak bising atau kurang catat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan definisi baku kegagalan dan gangguan dari IEC 60300-3-2 (2004, §3) dan MIL-HDBK-2155 (1995, §3.6).</p>
  <h4>Poin bahasan</h4><p><em>Fault</em> adalah ketidakmampuan sementara atau lokal yang belum tentu melumpuhkan fungsi sistem; <em>failure</em> adalah hilangnya kemampuan memenuhi spesifikasi wajib; mencatat keduanya dengan label jelas menjaga ketajaman analisis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Event</em>; <em>fault</em>; <em>failure</em>; tingkat keparahan (kritis/mayor/minor).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan ambang jelas untuk setiap status kejadian. 2. Pisahkan perawatan terjadwal rutin dari kejadian gagal tak terencana. 3. Wajibkan penandaan tingkat keparahan sejak laporan pertama dibuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Alarm tegangan turun sesaat yang pulih otomatis masuk kategori <em>fault</em>, sedangkan motor berhenti total akibat lilitan terbakar masuk kategori <em>failure</em> kritis. Latihan: Kategorikan penurunan debit pompa sebesar 25% di bawah batas minimum spesifikasi.</p>
  <h4>Batas Cakupan</h4><p>Taksonomi mode kegagalan terperinci dirujuk ke Blueprint Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menjamin mutu data awal sebelum masuk ke siklus pelaporan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampur jadwal penggantian oli rutin ke dalam tabel hitungan kegagalan.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan FRACAS dengan standar keandalan (MIL-STD-785B & MIL-HDBK-2155)</h3></summary>
  <p><strong>Catatan:</strong> Memahami posisi historis dan persyaratan kontrak formal FRACAS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tugas FRACAS sebagai bagian inti program keandalan menyeluruh (MIL-STD-785B, 1980, Task 104).</p>
  <h4>Poin bahasan</h4><p>MIL-STD-785B mewajibkan sistem pelaporan loop tertutup selama pengembangan dan produksi; MIL-HDBK-2155 memberi rincian operasional bagaimana form, analisis, FRB, dan penutupan dijalankan.</p>
  <h4>Definisi &amp; notasi</h4><p>MIL-STD-785B; MIL-HDBK-2155 (Notice 2, 2019); penyesuaian kontrak (<em>tailoring</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa klausul kontrak pelanggan untuk melihat standar FRACAS mana yang diwajibkan. 2. Sesuaikan (<em>tailor</em>) kedalaman formulir agar proporsional dengan kompleksitas produk. 3. Simpan bukti audit bahwa tiap syarat standar terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek peralatan tambang kecil tidak perlu formulir militer 40 kolom, tetapi cukup menyesuaikan 12 kolom inti MIL-HDBK-2155 yang tetap menjaga loop tertutup. Latihan: Mengapa konsep <em>tailoring</em> penting bagi perusahaan skala menengah?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas klausul kontrak pertahanan negara tertentu.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kesiapan audit pelanggan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyalin seluruh templat standar militer secara mentah sehingga teknisi menolak mengisinya.</p>
  </details>
  <details>
  <summary><h3>E. Manfaat finansial dan operasional penerapan FRACAS disiplin</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan nilai investasi waktu pencatatan dan tinjauan rutin kepada manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengurangan waktu pemulihan dan penurunan tiket kegagalan berulang (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Poin bahasan</h4><p>Tanpa FRACAS, perusahaan membayar berkali-kali untuk memperbaiki gejala yang sama; dengan FRACAS, laju kegagalan berulang turun tajam dan kepercayaan pelanggan terhadap waktu kirim meningkat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Repeat failure rate</em>; biaya gagal berulang; <em>backlog</em> tiket.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung total biaya 5 jenis kerusakan yang paling sering kambuh tahun lalu. 2. Bandingkan dengan jam kerja yang dibutuhkan untuk mengelola rapat FRB mingguan. 3. Pantau penurunan persentase tiket berulang setiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghabiskan 3 jam/minggu untuk rapat FRB memangkas 18 kasus kerusakan berulang per kuartal senilai USD 27.000 menjadi 3 kasus senilai USD 4.500 (hemat 83%). Latihan: Sebutkan 2 manfaat non-finansial FRACAS bagi tim teknisi lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan laporan laba rugi tahunan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar arsitektur proses deteksi–tindakan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pencatatan FRACAS hanya beban administrasi kertas tanpa nilai ekonomi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tahap 1 — Pendeteksian dan Pelaporan Kegagalan (Failure Reporting)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara merancang formulir laporan yang ringkas namun cukup lengkap untuk keperluan analisis teknik.</p>
  <details>
  <summary><h3>A. Merancang formulir laporan kegagalan (FR) yang cepat dan akurat</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan waktu pengisian di lapangan tanpa kehilangan fakta kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kolom wajib minimum sesuai MIL-HDBK-2155 (1995, §5.1).</p>
  <h4>Poin bahasan</h4><p>Formulir terlalu panjang membuat teknisi malas melapor; kolom wajib inti meliputi nomor tiket, tanggal/jam, ID aset, jam operasi meter, gejala teramati, kondisi lingkungan/beban, dan nama pelapor.</p>
  <h4>Definisi &amp; notasi</h4><p>FR (<em>Failure Report</em>); ID unik; <em>hour meter</em>; gejala objektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan menu pilihan turun (<em>dropdown</em>) untuk ID mesin, lokasi, dan jenis gejala agar bebas salah ketik. 2. Wajibkan lampiran minimal satu foto kondisi rusak sebelum dibongkar. 3. Batasi waktu pengisian maksimal 3–5 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan fitur unggah foto ponsel dan 8 kolom wajib terstruktur memangkas waktu lapor dari 18 menit menjadi 3 menit sekaligus menaikkan kelengkapan data dari 55% ke 96%. Latihan: Sebutkan 4 kolom paling fatal bila hilang dari sebuah laporan kegagalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain antarmuka pemrograman web basis data.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan utama pengumpulan data lapangan IEC 60300-3-2 (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kolom 'Penyebab' wajib diisi oleh operator sebelum tim ahli sempat memeriksa unit.</p>
  </details>
  <details>
  <summary><h3>B. Aturan pelaporan tepat waktu dan pencegahan under-reporting</h3></summary>
  <p><strong>Catatan:</strong> Memastikan insiden kecil maupun besar dilaporkan selagi bukti masih segar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas waktu (SLA) pelaporan 24 jam serta menghapus hukuman bagi pelapor.</p>
  <h4>Poin bahasan</h4><p>Bila laporan baru ditulis akhir bulan berdasarkan ingatan, detail suhu, suara awal, dan urutan alarm sudah hilang; pelaporan cepat menaikkan akurasi diagnosis secara drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>SLA pelaporan (≤ 24 jam); <em>under-reporting</em>; insiden nyaris gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajibkan tiket awal dibuka dalam 1 shift atau maksimal 24 jam sejak kejadian. 2. Pisahkan pelapor masalah dari penilaian kesalahan pribadi. 3. Lakukan pengecekan silang bulanan antara tiket gudang suku cadang dan jumlah tiket FR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksaan silang mengungkap gudang mengeluarkan 14 buah bantalan baru dalam sebulan padahal hanya 5 tiket FR yang masuk — 9 kerusakan tak dilaporkan langsung terungkap. Latihan: Mengapa rekonsiliasi data gudang sangat ampuh mendeteksi <em>under-reporting</em>?</p>
  <h4>Batas Cakupan</h4><p>Aspek psikologis budaya adil dibahas lebih dalam pada Blueprint Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjamin kelengkapan dataset analisis tren Bab 4 (MIL-HDBK-2155, 1995, §5.1).</p>
  <h4>Kesalahan umum</h4><p>Menunggu akhir kuartal untuk mengumpulkan seluruh catatan perbaikan dalam satu tumpukan.</p>
  </details>
  <details>
  <summary><h3>C. Kontrol fisik barang rusak (failed item impound & tagging)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga komponen rusak agar tidak hilang, dibuang, atau tertukar sebelum dianalisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur karantina label merah dan rantai pengawasan bukti (MIL-HDBK-2155, 1995, §5.6).</p>
  <h4>Poin bahasan</h4><p>Analisis laboratorium tidak dapat berjalan bila teknisi langsung melempar bantalan macet ke tong besi tua; area karantina khusus menyimpan barang bertanda nomor tiket FR hingga FRB memberi izin buang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Failed item tag</em>; rak karantina; <em>chain of custody</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang label fisik bertuliskan nomor FR, tanggal, dan nomor seri unit pada setiap komponen rusak. 2. Masukkan barang ke rak/kotak karantina terkunci sementara. 3. Jangan membersihkan residu oli atau permukaan patah sebelum diperiksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyimpan 100% komponen rusak berlabel nomor FR selama 30 hari memungkinkan tim lab menguji ulang poros patah saat klaim garansi pemasok muncul dua minggu kemudian. Latihan: Informasi apa saja yang wajib tertulis pada label barang rusak?</p>
  <h4>Batas Cakupan</h4><p>Teknik pengujian destruktif metalurgi dirujuk ke Blueprint Buku 11.</p>
  <h4>Keterkaitan</h4><p>Mendukung tahap verifikasi kegagalan pada subbab 2D.</p>
  <h4>Kesalahan umum</h4><p>Mencuci bersih komponen rusak menggunakan sikat kawat sebelum disimpan ke kotak karantina.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi kegagalan dan penanganan kasus No-Fault-Found (NFF)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kegagalan benar-benar terkonfirmasi sebelum menghabiskan biaya revisi desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan langkah reproduksi atau pemeriksaan bukti fisik sesuai MIL-HDBK-2155 (1995, §5.3).</p>
  <h4>Poin bahasan</h4><p>Unit yang dikembalikan sering lolos uji ulang di ruang suhu normal sehingga dicap NFF; menginvestigasi kondisi lingkungan pemicu (panas/getaran/konektor kendor) mencegah masalah kembali ke pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Failure verification</em>; NFF (<em>No-Fault-Found</em>); uji reproduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji kembali unit pada kondisi beban dan suhu mendekati laporan lapangan. 2. Bila tetap lulus, periksa riwayat konektor, log software, dan pola pemakaian operator. 3. Tetap simpan tiket NFF terpisah dan pantau bila rasio NFF &gt; 15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah modul kontroler sempat dicap NFF 3 kali berturut-turut pada uji suhu ruang 25 °C, hingga uji guncangan ringan pada suhu 60 °C langsung mengungkap retak solder halus. Latihan: Mengapa membuang tiket NFF dari daftar FRACAS sangat berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur uji lingkungan HALT penuh (milik Blueprint Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menyaring data bersih sebelum tahap analisis (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengembalikan unit NFF ke gudang siap pakai tanpa memeriksa riwayat tiket sebelumnya.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan otomatis dari SCADA/PLC dan sensor IoT industri</h3></summary>
  <p><strong>Catatan:</strong> Memangkas salah ketik manual dengan menarik data kondisi operasi langsung saat trip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan kode alarm mesin, stempel waktu, dan parameter sensor ke dalam tiket FR awal.</p>
  <h4>Poin bahasan</h4><p>Data otomatis seperti lonjakan arus, suhu puncak, dan tekanan sesaat sebelum mesin berhenti jauh lebih objektif daripada perkiraan lisan shift malam.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Auto-logging</em>; <em>snapshot</em> pra-trip; sinkronisasi waktu NTP.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Atur sistem SCADA menyimpan cuplikan 5 menit data sensor sebelum dan sesudah tiap trip kritis. 2. Sinkronkan jam seluruh panel PLC memakai server waktu tunggal. 3. Tautkan kode alarm otomatis ke draf tiket FR agar operator tinggal melengkapi foto dan catatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cuplikan otomatis SCADA membuktikan suhu oli melonjak dari 62 °C ke 94 °C tepat 7 menit sebelum motor trip, menghapus spekulasi gangguan tegangan listrik. Latihan: Mengapa sinkronisasi jam antar-mesin wajib dicek rutin?</p>
  <h4>Batas Cakupan</h4><p>Integrasi penuh perangkat lunak CMMS dibahas pada Blueprint Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap pengumpulan bukti awal sebelum analisis dan klasifikasi Bab 3 (MIL-HDBK-2155, 1995, §5.1).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan ratusan alarm peringatan tak penting yang menenggelamkan kode trip kritis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pengumpulan Data Keandalan Lapangan (IEC 60300-3-2)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aturan standar internasional dalam menangkap data keandalan, jam pakai, dan lingkungan dari armada beroperasi.</p>
  <details>
  <summary><h3>A. Merancang kamus data keandalan lapangan yang seragam</h3></summary>
  <p><strong>Catatan:</strong> Menjamin laporan dari kota, pabrik, atau teknisi berbeda dapat dijumlahkan tanpa bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan struktur bidang data item, penggunaan, lingkungan, dan kejadian (IEC 60300-3-2, 2004, §5).</p>
  <h4>Poin bahasan</h4><p>Tanpa kamus data baku, teknisi A mencatat 'bocor ringan' sementara teknisi B mencatat 'merembes' — membuat analisis komputer gagal mengelompokkan mode gagal yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kamus data; kode terstandar; interoperabilitas data.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan secara tegas daftar kode mode gagal, kode bagian, dan kode lingkungan. 2. Sediakan contoh singkat pada tiap kode agar mudah dipilih di lapangan. 3. Hindari perubahan makna kode di tengah jalan tanpa versi baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menetapkan daftar 18 kode mode gagal terstandar untuk pompa membuat 1.200 tiket dari 4 pabrik langsung bisa dihitung menjadi grafik Pareto akurat dalam 10 detik. Latihan: Mengapa kode 'rusak umum' harus dihapus dari kamus data?</p>
  <h4>Batas Cakupan</h4><p>Standar rinci taksonomi peralatan minyak &amp; gas ISO 14224 dirujuk ke Blueprint Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menunjang ketepatan analisis data interval pada Buku 08 dan FRACAS Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kolom mode gagal berupa teks bebas tanpa aturan penamaan.</p>
  </details>
  <details>
  <summary><h3>B. Menangkap data penggunaan (exposure/usage) secara akurat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penyebut MTBF (jam, siklus, atau kilometer) benar-benar nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat waktu operasi, jumlah start-stop, dan kondisi beban aktif (IEC 60300-3-2, 2004, §6).</p>
  <h4>Poin bahasan</h4><p>Mengetahui ada 12 kerusakan tidak ada artinya tanpa mengetahui apakah armada beroperasi 2.000 jam atau 200.000 jam; kegagalan mengumpulkan data penyebut adalah cacat data lapangan paling umum.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Exposure data</em>; jam operasi aktif; jumlah siklus aktuasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat pembacaan <em>hour meter</em> setiap kali melakukan servis maupun penggantian suku cadang. 2. Untuk mesin intermiten, catat pula jumlah siklus start-stop. 3. Pisahkan unit cadangan siaga (<em>standby</em>) dari unit berjalan aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua lokasi sama-sama melaporkan 6 kerusakan pompa dalam setahun, namun lokasi A beroperasi 8.000 jam/unit sementara lokasi B hanya 2.000 jam/unit — laju gagal lokasi B ternyata 4× lebih buruk! Latihan: Mengapa unit <em>standby</em> tidak boleh digabung langsung dengan jam unit aktif?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perhitungan pemodelan Markov siaga dingin (milik Blueprint Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat utama perhitungan laju gagal lapangan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung laju gagal armada dengan mengasumsikan seluruh mesin berjalan 24 jam sehari tanpa bukti meter.</p>
  </details>
  <details>
  <summary><h3>C. Mencatat faktor lingkungan dan profil pemakaian aktual pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tingkat kegagalan bisa melompat tinggi di lokasi tertentu saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan stres lingkungan (suhu, kelembapan, debu, korosif) dengan angka kegagalan (IEC 60300-3-2, 2004, §3.1).</p>
  <h4>Poin bahasan</h4><p>Alat yang sangat awet di gudang ber-AC sering rusak cepat di lokasi pantai berklorida tinggi atau ruang boiler berdebu; data lingkungan membantu memisahkan salah aplikasi dari cacat produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil lingkungan; <em>duty cycle</em> aktual; stres luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambahkan tanda lokasi lingkungan pada tiap tiket (Indoor Kering, Outdoor Pantai, Berdebu Berat, Panas &gt;40 °C). 2. Bandingkan laju gagal antar-zona lingkungan. 3. Sesuaikan spesifikasi material atau interval perawatan bagi zona berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengelompokan data mengungkap 75% kegagalan panel listrik terjadi di zona 'Pantai/Kelembapan Tinggi' sementara zona 'Indoor' hanya 5% — memicu pemakaian lapisan konformal pelindung papan sirkuit. Latihan: Sebutkan 3 faktor lingkungan yang wajib dicatat untuk mesin tambang terbuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan metode pengujian percepatan ALT (milik Blueprint Buku 06).</p>
  <h4>Keterkaitan</h4><p>Mendukung penyesuaian rasio lab-ke-lapangan pada Blueprint Buku 08 Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata laju gagal nasional sehingga masalah parah di satu wilayah pantai tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Menjamin privasi, kontrak berbagi data, dan kerja sama pengguna</h3></summary>
  <p><strong>Catatan:</strong> Membangun kesepakatan agar pelanggan bersedia membagikan data operasi dan rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan kerahasiaan, anonimisasi, dan manfaat timbal balik (IEC 60300-3-2, 2004, §4).</p>
  <h4>Poin bahasan</h4><p>Banyak data lapangan berharga hilang karena pelanggan takut data produksi internalnya bocor ke pesaing; klausul berbagi data yang adil dan anonim membuka kerja sama jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Perjanjian berbagi data; anonimisasi; umpan balik perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan identitas pelanggan disamarkan dalam laporan agregat eksternal. 2. Jelaskan manfaat balik bagi pelanggan (misalnya peringatan dini perawatan dan pembaruan suku cadang gratis). 3. Tetapkan jelas siapa pemilik hak akses data mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan mengembalikan laporan tren kesehatan armada gratis setiap kuartal kepada pelanggan, rasio kelengkapan pengembalian data lapangan meningkat dari 35% menjadi 88%. Latihan: Apa kekhawatiran terbesar pelanggan saat diminta memasang pencatat jam operasi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi hukum perlindungan data pribadi umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola kerja sama pemasok Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menuntut data rinci dari pelanggan tanpa menjelaskan bagaimana data tersebut akan melindungi kepentingan mereka.</p>
  </details>
  <details>
  <summary><h3>E. Audit kualitas data lapangan sebelum dipakai untuk keputusan desain</h3></summary>
  <p><strong>Catatan:</strong> Menyaring anomali input seperti jam meter mundur atau tanggal terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pemeriksaan logika dasar (kelengkapan, konsistensi, keabsahan rentang) per kuartal.</p>
  <h4>Poin bahasan</h4><p>Satu tiket dengan salah ketik '100.000 jam' alih-alih '10.000 jam' mampu merusak total perhitungan MTBF rata-rata armada.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit integritas data; <em>outlier check</em>; tingkat kelengkapan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa tiket yang memiliki jam meter lebih kecil dari servis sebelumnya. 2. Cari nilai kosong pada bidang wajib utama. 3. Lakukan rekonsiliasi tahunan bersama tim servis lapangan untuk memperbaiki kebiasaan input.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skrip cek sederhana menemukan 3 tiket salah ketik tanggal tahun sehingga durasi perbaikan tampak negatif (−365 hari) dan langsung dikoreksi sebelum rapat manajemen. Latihan: Sebutkan 3 aturan validasi otomatis yang mudah dipasang pada formulir digital.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur data warehouse skala besar.</p>
  <h4>Keterkaitan</h4><p>Menutup pengumpulan data sebelum memasuki tahap analisis dan FRB (Bab 4–5) (IEC 60300-3-2, 2004, §5–§6).</p>
  <h4>Kesalahan umum</h4><p>Memakai langsung data lapangan mentah berbulan-bulan tanpa pengecekan salah ketik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Tahap 2 — Analisis Kegagalan dan Klasifikasi Teknis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas alur triase cepat, pembedaan tingkat analisis, serta cara mendokumentasikan penyebab tanpa menggandakan materi metode RCA.</p>
  <details>
  <summary><h3>A. Triase awal dan penentuan kedalaman analisis berdasarkan risiko</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan tenaga ahli laboratorium hanya pada kasus paling kritis dan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan tiket FR ke Level 1 (cepat), Level 2 (rekayasa), dan Level 3 (laboratorium penuh).</p>
  <h4>Poin bahasan</h4><p>Tidak semua kerusakan butuh uji mikroskop elektron; mengalokasikan kedalaman analisis secara proporsional mencegah penumpukan tiket (<em>backlog</em>) yang melumpuhkan FRACAS.</p>
  <h4>Definisi &amp; notasi</h4><p>Triase FR; matriks risiko; <em>backlog</em> analisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri skor keparahan dan frekuensi berulang pada tiap tiket baru. 2. Selesaikan Level 1 (minor sekali jadi) lewat pemeriksaan visual dan catatan singkat. 3. Kirim Level 3 (keselamatan, biaya besar, atau kambuh) untuk analisis akar mendalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 80 tiket bulanan, 60 tiket ringan cukup ditangani Level 1 dalam 2 hari, 15 tiket masuk Level 2 (rekayasa), dan 5 tiket paling kritis masuk Level 3 dengan analisis lab penuh. Latihan: Mengapa mengirim seluruh 80 tiket ke lab akan merusak kecepatan FRACAS?</p>
  <h4>Batas Cakupan</h4><p>Teknik detail analisis lab metalurgi berada pada Blueprint Buku 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tahap penahanan barang rusak Bab 2C (MIL-HDBK-2155, 1995, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan semua kegagalan seberat atau seringan apa pun dengan birokrasi formulir sama panjang.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun laporan analisis penyebab yang ringkas dan dapat diverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan dengan tegas fakta pengamatan, hasil uji, dan kesimpulan penyebab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis ringkasan penyebab berlandaskan bukti objektif sesuai MIL-HDBK-2155 (1995, §5.2).</p>
  <h4>Poin bahasan</h4><p>Laporan analisis yang baik memungkinkan insinyur lain yang tidak hadir di lokasi tetap memahami mengapa penyebab X dipilih dan mengapa alternatif Y ditolak.</p>
  <h4>Definisi &amp; notasi</h4><p>Fakta vs kesimpulan; kode penyebab; bukti lampiran.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat ringkasan hasil pemeriksaan fisik dan data sensor pendukung. 2. Nyatakan penyebab langsung serta akar masalah sistemik secara spesifik. 3. Lampirkan minimal satu rujukan bukti (foto skala, hasil uji, atau grafik log).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Alih-alih menulis 'seal rusak', tulis 'kebocoran seal akibat celah alur terlalu sempit 0,4 mm sehingga O-ring terjepit saat tekanan 12 bar; dibuktikan pengukuran mikrometer &amp; foto ekstrusi #FR-104'. Latihan: Ubah pernyataan kabur 'motor lemah karena panas' menjadi kalimat analisis berbasis bukti.</p>
  <h4>Batas Cakupan</h4><p>Panduan fasilitasi 5-Why dan diagram tulang ikan dibahas tuntas pada Blueprint Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan utama pengambilan keputusan rapat FRB Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan penyebab hanya dengan kalimat spekulatif seperti 'kemungkinan faktor umur'.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola tiket 'Unconfirmed' dan 'Cannot Duplicate' secara disiplin</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penumpukan kasus gantung yang tidak pernah jelas statusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan pantau khusus dan batas ulang kejadian untuk tiket yang belum terpecahkan.</p>
  <h4>Poin bahasan</h4><p>Bila suatu gejala langka gagal direproduksi setelah usaha wajar, jangan dihapus; beri label jelas, simpan parameter konteksnya, dan aktifkan pemicu eskalasi otomatis begitu kejadian serupa muncul kedua kali.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cannot Duplicate</em> (CND); pemicu eskalasi berulang; pemantauan pasif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dokumentasikan seluruh pengujian reproduksi yang telah dicoba. 2. Tetapkan batas waktu tunggu (misalnya 30 hari) sebelum diklasifikasikan sementara sebagai CND. 3. Jika mode serupa muncul kembali, otomatis naikkan prioritasnya ke Level 2/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiket CND reset layar kontrol yang awalnya berdiri sendiri langsung naik ke prioritas tinggi saat kejadian serupa kedua muncul dari pabrik berbeda dalam selang 18 hari. Latihan: Apa perbedaan antara NFF (Bab 2D) dan CND?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teknik debugging perangkat lunak tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian antrean analisis pada subbab 4D (MIL-HDBK-2155, 1995, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tiket tanpa kepastian menggantung terbuka selama satu tahun penuh.</p>
  </details>
  <details>
  <summary><h3>D. Mengendalikan umur tiket terbuka (aging backlog) analisis</h3></summary>
  <p><strong>Catatan:</strong> Mencegah informasi lapangan basi sebelum penyebab ditemukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau usia rata-rata tiket terbuka per tahap (<em>New, Analyzing, Fixing, Verifying</em>).</p>
  <h4>Poin bahasan</h4><p>Penumpukan 50 tiket belum dianalisis membuat tim melupakan insiden awal dan menunda tindakan pencegahan di saat unit produksi lain terus mengalami rusak yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ticket aging</em>; batas WIP; SLA analisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang target SLA per tingkat keparahan (Kritis ≤ 5 hari kerja analisis, Mayor ≤ 15 hari, Minor ≤ 30 hari). 2. Kelompokkan usia tiket pada papan rapat FRB (0–7, 8–30, &gt;30 hari). 3. Eskalasi otomatis setiap tiket merah yang melewati batas SLA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menetapkan batas maksimal 5 tiket kritis aktif sekaligus (<em>WIP limit</em>) menurunkan usia rata-rata penyelesaian analisis dari 44 hari menjadi 11 hari. Latihan: Mengapa usia tiket yang terlalu tua menurunkan kualitas bukti fisik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek perangkat lunak Jira/Kanban mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metrik kesehatan proses FRACAS Bab 11 (MIL-HDBK-2155, 1995, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Mengukur kinerja tim hanya dari jumlah tiket baru masuk tanpa melihat usia tiket terbengkalai.</p>
  </details>
  <details>
  <summary><h3>E. Menghubungkan hasil analisis FRACAS ke pembaruan taksonomi & FMEA</h3></summary>
  <p><strong>Catatan:</strong> Memastikan temuan baru memperkaya pustaka risiko perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan kode penyebab FRACAS dengan struktur baris DFMEA/PFMEA dan pustaka kegagalan.</p>
  <h4>Poin bahasan</h4><p>Saat FRACAS menemukan mode gagal yang belum pernah ada di FMEA, penambahan satu baris baru melindungi seluruh generasi mesin berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik FMEA; taksonomi kegagalan; pembaruan skor O aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Setiap akhir kuartal, cocokkan 10 mode gagal teratas FRACAS terhadap DFMEA produk. 2. Perbarui nilai <em>Occurrence</em> aktual berdasarkan laju gagal lapangan nyata. 3. Daftarkan mode gagal baru ke basis pengetahuan kegagalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lima tiket kebocoran akibat getaran pipa di luar perkiraan memicu penambahan baris baru di DFMEA sekaligus revisi standar jarak klem penahan. Latihan: Mengapa sinkronisasi FRACAS–FMEA lebih efektif dilakukan berkala tiap kuartal dibanding sekali seumur hidup?</p>
  <h4>Batas Cakupan</h4><p>Struktur lengkap basis pengetahuan kegagalan berada pada Blueprint Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap analisis menuju tata kelola FRB (Bab 5) (MIL-HDBK-2155, 1995, §5.2).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tim FRACAS dan tim FMEA memakai kode penamaan kegagalan yang sama sekali berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Failure Review Board (FRB) — Mesin Pengambil Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menyelenggarakan dewan tinjauan kegagalan yang cepat, objektif, dan berwenang mengesahkan perubahan.</p>
  <details>
  <summary><h3>A. Komposisi anggota, wewenang, dan piagam kerja (charter) FRB</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keputusan perbaikan langsung dapat dieksekusi tanpa menunggu birokrasi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan struktur FRB inti sesuai MIL-HDBK-2155 (1995, §4.3).</p>
  <h4>Poin bahasan</h4><p>FRB harus diisi perwakilan lintas fungsi yang memiliki wewenang menyetujui klasifikasi gagal, memerintahkan uji lab, dan mengalokasikan sumber daya perbaikan desain.</p>
  <h4>Definisi &amp; notasi</h4><p>FRB Charter; wewenang eskalasi; kuorum rapat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan ketua netral (lazimnya Reliability Manager atau Quality Lead). 2. Sertakan wakil Desain, Manufaktur, Pengujian, Servis Lapangan, dan Pengadaan. 3. Tulis jelas batas biaya perubahan yang boleh disetujui langsung di meja FRB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memberi wewenang FRB menyetujui revisi komponen hingga USD 5.000 tanpa naik ke direksi memangkas waktu tunggu eksekusi dari 3 minggu menjadi 2 hari. Latihan: Mengapa wakil tim Servis Lapangan penting hadir pada FRB produk produksi?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan struktur komite eksekutif korporat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil analisis Bab 4 ke penetapan aksi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan FRB sekadar forum diskusi tanpa satu pun anggota yang berwenang memutuskan anggaran.</p>
  </details>
  <details>
  <summary><h3>B. Menjalankan agenda rapat FRB 45–60 menit yang fokus dan tajam</h3></summary>
  <p><strong>Catatan:</strong> Mencegah rapat mingguan FRB berubah menjadi sesi keluhan panjang tanpa keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi rapat pada 4 fokus: tiket kritis baru, tiket melewati SLA, pengesahan penutupan, dan eskalasi.</p>
  <h4>Poin bahasan</h4><p>Dengan mengirimkan daftar bacaan 24 jam sebelumnya, rapat cukup dipakai untuk mengambil keputusan atas item sengketa dan memberi tenggat baru — bukan membacakan ulang seluruh teks tiket.</p>
  <h4>Definisi &amp; notasi</h4><p>Agenda 4 blok; <em>pre-read</em> 24 jam; notulen keputusan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Menit 0–10: tinjau metrik aging &amp; tiket keselamatan/kritis baru. 2. Menit 10–30: bahas hasil analisis siap disahkan &amp; tentukan PIC perbaikan. 3. Menit 30–45: periksa bukti verifikasi tiket siap ditutup. 4. Menit 45–60: eskalasi hambatan anggaran/vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aturan <em>pre-read</em> membuat rapat FRB mingguan sanggup mengambil keputusan sah atas 14 tiket dalam 50 menit tepat waktu. Latihan: Apa dampak jika rapat FRB dihabiskan untuk membaca kronologi tiket satu per satu di layar?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik fasilitasi brainstorming 5-Why (milik Blueprint Buku 12).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke aturan pemungutan suara dan penolakan penutupan (5C) (MIL-HDBK-2155, 1995, §4.3).</p>
  <h4>Kesalahan umum</h4><p>Mengadakan rapat FRB hanya ketika sudah terjadi krisis besar pelanggan.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria objektif penolakan penutupan tiket oleh FRB</h3></summary>
  <p><strong>Catatan:</strong> Menjaga standar kualitas penutupan agar loop benar-benar tertutup rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan 5 syarat lulus sebelum sebuah tiket FR boleh berubah status menjadi <em>Closed</em>.</p>
  <h4>Poin bahasan</h4><p>Ketua FRB wajib menolak penutupan tiket yang hanya berisi jawaban 'sudah diganti', 'sudah di-briefing', atau belum memiliki bukti uji verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Penolakan tutup tiket; bukti verifikasi; standar lulus FRB.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan akar masalah terbukti secara teknis. 2. Pastikan tindakan korektif sudah terpasang (bukan masih rencana). 3. Pastikan bukti verifikasi efektif tersedia. 4. Pastikan dokumen (gambar/SOP/FMEA) diperbarui. 5. Pastikan stok suku cadang terdampak telah ditangani.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FRB menolak menutup tiket retak pipa karena laporan hanya melampirkan foto pengelasan ulang tanpa analisis getaran maupun penambahan klem penahan. Latihan: Sebutkan 2 alasan paling umum penutupan tiket wajib ditolak FRB.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit eksternal sertifikasi industri.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang resmi menuju Tahap 4 Verifikasi (Bab 7) (MIL-HDBK-2155, 1995, §4.3).</p>
  <h4>Kesalahan umum</h4><p>Menutup tiket secara otomatis setelah 30 hari hanya agar grafik backlog terlihat turun.</p>
  </details>
  <details>
  <summary><h3>D. Mengelola sengketa relevansi kegagalan secara profesional</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perbedaan pendapat antara pemilik desain, lab, dan pemasok tanpa emosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan panduan bukti objektif dan opsi eskalasi tingkat dua bila kebuntuan terjadi.</p>
  <h4>Poin bahasan</h4><p>Pemilik desain sering ingin melabeli kegagalan sebagai 'salah pakai' sementara tim servis menganggapnya cacat desain; panduan kriteria tertulis memotong subjektivitas tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria relevansi; bukti batas operasi; eskalasi manajemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek apakah kegagalan terjadi di dalam batas spesifikasi operasi tertulis. 2. Jika di dalam batas, default status adalah <em>Relevan</em>. 3. Jika bukti masih abu-abu, catat sebagai <em>Under Review</em> dan tugaskan satu uji pembeda sebelum suara diambil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat tim desain mengklaim operator memompa fluida terlalu panas, log SCADA membuktikan suhu hanya 68 °C (batas katalog 80 °C) sehingga tiket resmi ditetapkan <em>Relevan</em>. Latihan: Apa yang harus dilakukan bila dua anggota kunci FRB tetap berbeda pendapat tajam?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian sengketa hukum komersial.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola klasifikasi MIL-HDBK-189C (Blueprint Buku 08) (MIL-HDBK-2155, 1995, §4.3).</p>
  <h4>Kesalahan umum</h4><p>Memenangkan argumen di rapat FRB berdasarkan jabatan tertinggi bukan bukti terukur.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan metrik kinerja FRB sendiri (kesehatan loop tertutup)</h3></summary>
  <p><strong>Catatan:</strong> Memantau apakah dewan FRB berfungsi cepat atau justru menjadi penghambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur 3 indikator sederhana: tingkat kehadiran kuorum, rasio penutupan tepat waktu, dan usia rata-rata tiket.</p>
  <h4>Poin bahasan</h4><p>Bila kuorum FRB sering kosong, keputusan akan tertahan berminggu-minggu dan para teknisi mulai kehilangan kepercayaan terhadap sistem FRACAS.</p>
  <h4>Definisi &amp; notasi</h4><p>Kehadiran kuorum; <em>closure velocity</em>; <em>re-open rate</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat persentase rapat dengan kuorum lengkap setiap bulan. 2. Hitung rasio tiket masuk vs tiket terverifikasi tutup per kuartal. 3. Pantau <em>re-open rate</em> (target &lt; 5%) untuk mengukur mutu keputusan FRB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila <em>re-open rate</em> mencapai 18% (banyak tiket kambuh kembali), itu menjadi alarm nyata bahwa standar verifikasi FRB terlalu longgar. Latihan: Apa artinya bila tiket masuk 30/bulan sementara yang tutup hanya 12/bulan selama tiga bulan beruntun?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit kinerja manajemen puncak.</p>
  <h4>Keterkaitan</h4><p>Menutup tata kelola FRB sebelum masuk Tahap 3 Tindakan Korektif (Bab 6) (MIL-HDBK-2155, 1995, §4.3).</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah mengevaluasi efektivitas keputusan rapat FRB selama setahun penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tahap 3 — Perancangan, Pengendalian Perubahan, dan Penerapan Tindakan Korektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani keputusan FRB ke pelaksanaan nyata di gambar teknik, lini produksi, dan armada lapangan.</p>
  <details>
  <summary><h3>A. Memisahkan penahanan sementara (containment) dari tindakan permanen</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan kerugian seketika hari ini sambil menyiapkan solusi jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tenggat berbeda: penahanan ≤ 24–48 jam, tindakan permanen terverifikasi sesuai prioritas (MIL-HDBK-2155, 1995, §5.4).</p>
  <h4>Poin bahasan</h4><p>Penahanan cepat seperti sortir gudang atau pembatasan sementara beban kerja melindungi pelanggan hari ini, tetapi tiket FR tidak boleh ditutup hingga perbaikan permanen terpasang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Containment</em>; tindakan korektif permanen; <em>effectivity date</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Aktifkan langkah penahanan cepat begitu mode gagal kritis terkonfirmasi. 2. Rancang perubahan permanen berbasis akar masalah yang disahkan FRB. 3. Lepas penahanan hanya setelah efektivitas tindakan permanen terbukti di lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat baut flens teridentifikasi kurang kuat, <em>containment</em> menurunkan tekanan operasi 15% selama 10 hari sambil menunggu baut kelas 8.8 baru dipasang di seluruh unit. Latihan: Mengapa melepas penahanan sebelum revisi baru masuk sangat berisiko?</p>
  <h4>Batas Cakupan</h4><p>Hierarki efektivitas teknis solusi dibahas lebih rinci di Blueprint Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti keputusan rapat FRB Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghapus penanda peringatan sementara begitu surat perintah perubahan baru saja ditulis.</p>
  </details>
  <details>
  <summary><h3>B. Menghubungkan FRACAS ke Engineering Change Order (ECO)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin perubahan desain resmi terdokumentasi di gambar, BOM, dan panduan servis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikat setiap nomor tiket FR kritis dengan nomor revisi ECO formal (<em>traceability</em>).</p>
  <h4>Poin bahasan</h4><p>Perbaikan lapangan tanpa nomor ECO menyebabkan pabrik tetap memproduksi unit dengan desain lama cacat sehingga masalah yang sudah 'selesai' terus lahir kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>ECO (<em>Engineering Change Order</em>); <em>bill of materials</em> (BOM); nomor seri efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan nomor FR pemicu di bagian latar belakang dokumen ECO. 2. Perbarui gambar teknik, spesifikasi pemasok, dan kode BOM. 3. Catat nomor seri unit pertama yang mulai memakai desain baru (<em>cut-in serial number</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghubungkan #FR-218 ke #ECO-044 memungkinkan tim servis melacak secara presisi unit bernomor seri ≤ 1045 masih memakai desain lama sedangkan ≥ 1046 sudah aman. Latihan: Mengapa catatan <em>cut-in serial number</em> wajib bagi tim garansi?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan administrasi sistem PLM perangkat lunak tertentu.</p>
  <h4>Keterkaitan</h4><p>Mendukung keterlacakan audit pelanggan pada Bab 16 (MIL-HDBK-2155, 1995, §5.4).</p>
  <h4>Kesalahan umum</h4><p>Memasang komponen modifikasi di bengkel tanpa pernah memperbarui gambar teknik induk.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola stok lama dan program retrofit armada yang sudah terjual</h3></summary>
  <p><strong>Catatan:</strong> Mencegah suku cadang lama cacat terpasang kembali dari rak gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan disposition: gunakan, perbaiki ulang, atau musnahkan (<em>scrap</em>) stok lama.</p>
  <h4>Poin bahasan</h4><p>Ketika desain baru resmi rilis, keputusan paling penting adalah nasib ribuan unit yang sudah di tangan pelanggan dan ratusan suku cadang lama yang masih di gudang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Stock disposition</em>; <em>field retrofit</em>; <em>purge old stock</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah stok komponen lama di gudang utama, cabang, dan pemasok. 2. Karantina dan ganti atau rework stok lama sesuai tingkat keparahan keselamatan. 3. Terbitkan buletin teknis retrofit bagi armada kritis yang sudah beroperasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada revisi keselamatan katup pengaman, 100% stok lama di gudang dibuang (<em>scrap</em>) dan 120 unit di lapangan dijadwalkan penggantian dalam 30 hari. Latihan: Kapan stok lama masih boleh dihabiskan (<em>use-as-is</em>) tanpa membahayakan pelanggan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur hukum penarikan produk konsumen.</p>
  <h4>Keterkaitan</h4><p>Menjamin efektivitas eksekusi tindakan korektif menyeluruh (MIL-HDBK-2155, 1995, §5.4).</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki desain di jalur produksi tetapi membiarkan gudang terus mengirim suku cadang lama.</p>
  </details>
  <details>
  <summary><h3>D. Menetapkan penanggung jawab tunggal dan melacak status implementasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada satu pun aksi hasil rapat FRB yang menggantung tanpa pemilik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mewajibkan 1 nama PIC, tenggat realistis, dan tanda bukti progres pada tiap aksi.</p>
  <h4>Poin bahasan</h4><p>Aksi yang ditulis 'Tim Rekayasa' pada kenyataannya tidak dimiliki siapa pun; menetapkan satu nama individu menumbuhkan kejelasan akuntabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>PIC tunggal; target tanggal selesai; <em>status milestone</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan satu orang bertanggung jawab per tindakan korektif. 2. Pecah aksi besar (&gt; 30 hari) menjadi tonggak mingguan (desain, pesan bahan, pasang, uji). 3. Perbarui progres sebelum tiap rapat FRB dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memecah proyek revisi rumah bantalan 45 hari menjadi 4 tonggak 10–12 hari membantu FRB langsung mendeteksi keterlambatan pemasok coran di minggu ke-2. Latihan: Mengapa status '% selesai' subjektif lebih lemah daripada tonggak terverifikasi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak manajemen proyek Gantt penuh.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke tahap verifikasi efektivitas Bab 7 (MIL-HDBK-2155, 1995, §5.4).</p>
  <h4>Kesalahan umum</h4><p>Menunggu tanggal jatuh tempo terlewati baru menanyakan apakah barang sudah dipesan.</p>
  </details>
  <details>
  <summary><h3>E. Menyinkronkan tindakan korektif lintas produk serupa (read-across)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah cacat yang ditemukan di satu lini produk ikut meledak di lini produk lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah komponen atau pemasok bermasalah juga dipakai oleh model mesin lain.</p>
  <h4>Poin bahasan</h4><p>Pendekatan <em>read-across</em> (atau <em>yokoten</em>) melipatgandakan nilai setiap investasi analisis FRACAS dengan mencegah kerusakan di produk kembar sebelum kejadian terjadi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Read-across</em>; daftar komponen bersama (<em>where-used</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan pencarian 'where-used' di daftar BOM untuk kode komponen yang gagal. 2. Evaluasi apakah kondisi beban pada model produk lain memicu risiko serupa. 3. Terapkan ECO pencegahan secara selektif pada model berisiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pencarian <em>where-used</em> mengungkap satu tipe konektor yang gagal pada generator 100 kVA juga terpasang pada 3 model kompresor pabrik — revisi serentak mencegah 15 klaim baru. Latihan: Mengapa pencarian <em>where-used</em> menghemat biaya pengujian ulang?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan strategi platform modular desain produk.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap eksekusi tindakan korektif sebelum masuk verifikasi (Bab 7) (MIL-HDBK-2155, 1995, §5.4).</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki satu model produk secara terisolasi tanpa memeriksa keluarga produk sejenis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tahap 4 — Verifikasi Tindakan dan Penutupan Tiket FR</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara membuktikan perbaikan benar-benar bekerja sebelum status laporan boleh diubah menjadi Closed.</p>
  <details>
  <summary><h3>A. Empat tingkat bukti verifikasi efektivitas tindakan korektif</h3></summary>
  <p><strong>Catatan:</strong> Memilih bukti uji yang sebanding dengan tingkat keparahan kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan bukti dari cek dokumen, inspeksi visual, uji bangku terarah, hingga pantau armada lapangan (MIL-HDBK-2155, 1995, §5.5).</p>
  <h4>Poin bahasan</h4><p>Tiket minor cukup diverifikasi lewat foto perbaikan dan cek fungsi singkat; tiket keselamatan atau biaya tinggi wajib diverifikasi lewat pengujian siklus ulang atau pantau jam operasi lapangan tanpa kambuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti verifikasi; <em>verification by test</em>; standar keparahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan metode verifikasi sejak tindakan korektif disetujui FRB. 2. Lakukan uji pada kondisi beban yang sama dengan saat kegagalan terjadi. 3. Lampirkan laporan angka dan foto bertanggal ke dalam tiket FR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tiket patah baut penggerak, bukti foto baut baru saja tidak cukup — verifikasi sah memerlukan uji torsi pengencangan plus 300 jam operasi beban penuh tanpa kelonggaran. Latihan: Mengapa bukti verifikasi 'sudah dibahas di rapat' wajib ditolak?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian sertifikasi regulasi eksternal penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kriteria penutupan FRB pada Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan tiket 'terverifikasi' padahal komponen revisi baru terpasang di satu unit mati.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur uji ulang pasca-revisi untuk membuktikan gejala hilang</h3></summary>
  <p><strong>Catatan:</strong> Menguji secara langsung bahwa mekanisme kegagalan lama telah terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skenario uji konfirmasi berparameter tegas (Lulus / Gagal).</p>
  <h4>Poin bahasan</h4><p>Jika kebocoran dulu terjadi pada tekanan 10 bar dan suhu 70 °C, uji verifikasi harus mengulang minimal 10 bar dan 70 °C (bukan suhu ruang tanpa beban).</p>
  <h4>Definisi &amp; notasi</h4><p>Skenario uji konfirmasi; margin beban; durasi uji ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Salin kondisi lingkungan dan beban dari tiket FR asli. 2. Jalankan unit revisi hingga melewati minimal 2× waktu gagal sebelumnya atau ambang jam aman. 3. Catat hasil pembacaan sensor selama pengujian sebagai bukti arsip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kegagalan awal terjadi di jam ke-180 pada suhu 75 °C; unit revisi diuji 400 jam pada 75 °C dengan suhu bantalan stabil 58 °C — verifikasi dinyatakan lulus. Latihan: Apa risikonya jika uji ulang dilakukan hanya 10% dari waktu gagal awal?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan uji statistik tanpa gagal binomial dirujuk ke Blueprint Buku 08 Bab 8C.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemantauan pasca-rilis di subbab 7C (MIL-HDBK-2155, 1995, §5.5).</p>
  <h4>Kesalahan umum</h4><p>Melonggarkan parameter beban uji agar unit revisi cepat dinyatakan lulus.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan efektivitas pasca-tutup (post-closure monitoring) 90 hari</h3></summary>
  <p><strong>Catatan:</strong> Memastikan masalah benar-benar mati di kondisi produksi dan pemakaian nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak kemunculan ulang kode mode gagal yang sama selama 3 bulan setelah tiket ditutup.</p>
  <h4>Poin bahasan</h4><p>Kadang perbaikan berhasil di lab namun gagal mengatasi variasi perakitan massal; pemantauan otomatis 90 hari menangkap kekambuhan dini sebelum membesar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Post-closure check</em>; <em>re-open trigger</em>; jendela 90 hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai kode mode gagal tiket yang baru ditutup pada daftar pantau. 2. Cek setiap akhir bulan apakah muncul tiket baru dengan kode serupa pada unit bernomor seri pasca-ECO. 3. Jika kambuh ≥ 1 kali, segera buka ulang tiket (<em>Re-Open</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Munculnya 1 tiket kebocoran baru di unit pasca-ECO pada hari ke-52 langsung memicu pembukaan ulang #FR-118 sehingga celah toleransi bengkel langsung tertangkap. Latihan: Mengapa pemeriksaan hanya unit bernomor seri pasca-ECO sangat penting?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit efektivitas sistem mutu tahunan.</p>
  <h4>Keterkaitan</h4><p>Menjaga angka <em>re-open rate</em> FRB (Bab 5E) tetap akurat (MIL-HDBK-2155, 1995, §5.5).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tiket baru dari masalah lama hanya karena tiket lamanya sudah berstatus Closed.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun paket bukti penutupan (closure package) yang siap diaudit</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keterlacakan lengkap agar auditor pelanggan bisa menelusuri tiket dalam 2 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan 6 elemen wajib dalam satu berkas penutupan sesuai MIL-HDBK-2155 (1995, §5.5).</p>
  <h4>Poin bahasan</h4><p>Paket penutupan rapi mempercepat audit eksternal sekaligus mencegah hilangnya alasan teknis ketika anggota tim berganti di tahun berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Closure package</em>; jejak audit; tanda tangan pengesahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gabungkan: FR awal + foto, hasil analisis penyebab, notulen keputusan FRB, nomor ECO terkait, laporan uji verifikasi, dan tanggal pembaruan FMEA/SOP. 2. Kunci berkas dalam status <em>read-only</em> setelah disetujui FRB. 3. Simpan kode pengarsipan permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika auditor pelanggan menanyakan tindak lanjut insiden pompa tahun lalu, tim cukup membuka satu berkas PDF bernomor #FR-089 berisi seluruh 6 bukti berurutan dalam satu menit. Latihan: Elemen mana dari keenam item wajib yang paling sering tertinggal saat tim terburu-buru?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas retensi dokumen hukum korporat multi-dekade.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahan utama audit pelanggan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan foto bukti di ponsel pribadi teknisi sehingga hilang saat ponsel diganti.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa pembersihan akhir tiket dan pembaruan status massal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kebersihan basis data FRACAS agar tidak dibanjiri tiket yatim piatu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan tinjauan penutupan bersih bulanan khusus tiket minor yang sudah selesai.</p>
  <h4>Poin bahasan</h4><p>Bila puluhan tiket minor selesai namun lupa diubah statusnya di sistem, grafik <em>backlog</em> kehilangan makna dan manajemen sulit membedakan masalah nyata dari masalah administrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebersihan data; tinjauan bulanan; penutupan kolektif terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tarik daftar tiket berstatus 'Verifying' yang sudah lebih dari 14 hari tanpa aktivitas. 2. Cek satu per satu apakah bukti verifikasi sudah lengkap. 3. Tutup hanya yang memenuhi kriteria; eskalasi sisanya ke rapat FRB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit kebersihan akhir bulan membersihkan 19 tiket minor yang sebenarnya sudah lulus uji sebulan lalu, sehingga fokus rapat FRB kembali tertuju pada 4 tiket kritis nyata. Latihan: Mengapa penutupan kolektif tidak boleh menghapus pemeriksaan bukti tiap tiket?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan manajemen lisensi perangkat lunak tiket.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus penuh 4 tahap FRACAS sebelum masuk kerja sama pemasok Bab 8 (MIL-HDBK-2155, 1995, §5.5).</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol 'Close All' agar papan statistik tampak hijau sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kerja Sama Pemasok dalam Sistem FRACAS (Supplier FRACAS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menuntut, menerima, dan memvalidasi laporan kegagalan serta tindakan korektif dari pemasok komponen luar.</p>
  <details>
  <summary><h3>A. Mewajibkan loop tertutup FRACAS dalam kontrak pengadaan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan masalah suku cadang vendor ditangani setegas masalah desain internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyertakan persyaratan pelaporan, SLA analisis, dan hak verifikasi di dokumen perjanjian mutu pemasok.</p>
  <h4>Poin bahasan</h4><p>Banyak kerusakan mesin terjadi pada modul beli-jadi; tanpa klausul jelas, pemasok hanya mengirim barang pengganti baru tanpa pernah memperbaiki cacat akar di pabriknya.</p>
  <h4>Definisi &amp; notasi</h4><p>SCAR (<em>Supplier Corrective Action Request</em>); SLA vendor; perjanjian mutu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan tenggat tanggapan awal (48 jam), penahanan stok (3 hari), dan laporan akar masalah (15 hari). 2. Wajibkan bukti verifikasi sebelum SCAR boleh ditutup. 3. Hubungkan kinerja penutupan SCAR dengan evaluasi tahunan vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kontrak pembelian motor listrik menetapkan bahwa setiap 2 kegagalan bantalan identik dalam 6 bulan otomatis memicu penerbitan SCAR wajib dengan audit proses pabrik pemasok. Latihan: Mengapa 'ganti barang gratis' saja tidak cukup menghentikan masalah pemasok?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan aspek hukum klaim denda komersial vendor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola pertumbuhan pemasok di Blueprint Buku 08 Bab 17 (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menerima pengiriman suku cadang pengganti diam-diam tanpa mencatatnya sebagai kegagalan vendor.</p>
  </details>
  <details>
  <summary><h3>B. Menilai mutu laporan 8D / SCAR kiriman pemasok secara kritis</h3></summary>
  <p><strong>Catatan:</strong> Menolak jawaban dangkal seperti 'operator pemasok lupa mengecek'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan bukti akar masalah, tanggal batas stok bersih (<em>clean point</em>), dan verifikasi.</p>
  <h4>Poin bahasan</h4><p>Beberapa vendor mencoba menutup SCAR dengan cepat memakai alasan umum tanpa menyentuh penyebab proses produksi mereka yang sebenarnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan 8D/SCAR; <em>clean point</em>; penolakan laporan lemah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan laporan menyebut nomor lot terdampak dan titik nomor lot pertama yang sudah aman. 2. Tolak solusi yang hanya berupa 'pengumuman ulang pekerja'. 3. Minta lampiran hasil uji, foto perbaikan alat, atau pembaruan Control Plan pabrik vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tim menolak SCAR vendor seal yang hanya menulis 'pekerja kurang teliti' hingga vendor mengirim foto pemasangan mal pengukur baru dan hasil uji 100% bebas cacat pada 2 lot berikutnya. Latihan: Informasi apa yang wajib diminta agar stok lama di gudang kita aman?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelaksanaan audit fisik penuh VDA 6.3 di lokasi pemasok.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penilaian pada subbab 8C (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Langsung menyetujui laporan SCAR hanya karena dikirim tepat waktu tanpa membaca isinya.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola tiket kegagalan antarmuka bersama pemasok (joint investigation)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus rumit ketika kerusakan bisa dipicu desain kita atau mutu vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi data sensor dan menjalankan pengujian bersama tanpa saling menyalahkan.</p>
  <h4>Poin bahasan</h4><p>Bila modul inverter pemasok sering rusak akibat lonjakan tegangan dari sistem kita, saling menolak klaim tidak menyelesaikan masalah; investigasi bersama menyelesaikannya cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Investigasi bersama; pembagian data mentah; <em>joint action plan</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kirim cuplikan log SCADA, foto kondisi terpasang, dan unit rusak utuh ke vendor. 2. Lakukan uji ulang bersama sesuai profil beban aktual. 3. Kunci perbaikan kedua belah pihak dalam satu tiket FRACAS bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji bersama mengungkap pompa pemasok macet karena suhu fluida kita sesekali naik ke 95 °C (spesifikasi kontrak 80 °C) sekaligus toleransi poros vendor agak sesak — kedua pihak memperbaiki sisi masing-masing. Latihan: Apa dampak bila unit rusak dikirim ke vendor tanpa log operasi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses arbitrase sengketa klaim asuransi.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi keputusan FRB Bab 5D (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menahan informasi kondisi operasi ekstrem dari vendor demi menghindari kehilangan hak garansi.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga komunikasi lintas bahasa, waktu, dan keamanan dokumen</h3></summary>
  <p><strong>Catatan:</strong> Memperlancar koordinasi dengan pemasok luar negeri agar siklus perbaikan tak tertahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai templat dwibahasa singkat, foto beranotasi angka, dan kanal berbagi aman.</p>
  <h4>Poin bahasan</h4><p>Satu foto retak berpanah merah dengan ukuran milimeter lebih jelas daripada tiga paragraf terjemahan email panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Komunikasi visual; <em>annotated photo</em>; portal vendor aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan kode nomor FR seragam pada judul setiap surel dan berkas lampiran. 2. Kirim foto berlabel skala metrik dan grafik bertuliskan angka jelas. 3. Jadwalkan panggilan tinjauan singkat 30 menit tiap minggu bila kasus kritis belum tuntas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengirim satu lembar PDF 3 foto beranotasi dan grafik suhu memangkas bolak-balik email dengan pemasok luar negeri dari 14 hari menjadi 2 hari. Latihan: Mengapa nomor tiket FR wajib selalu dicantumkan di subjek komunikasi?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas aturan ekspor-impor pengembalian barang rusak lintas negara.</p>
  <h4>Keterkaitan</h4><p>Mendukung kecepatan penutupan tiket Bab 6D (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pesan obrolan pribadi tanpa arsip resmi ke sistem FRACAS.</p>
  </details>
  <details>
  <summary><h3>E. Kartu skor keandalan pemasok berbasis data FRACAS</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan kinerja mutu nyata sebagai pertimbangan pembelian generasi berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung 3 metrik vendor: PPM/laju gagal lapangan, SLA respons SCAR, dan % revisi efektif.</p>
  <h4>Poin bahasan</h4><p>Data FRACAS memberi tim pengadaan senjata objektif saat memilih antara pemasok murah yang sering rusak dan pemasok tepercaya yang bebas masalah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Supplier scorecard</em>; laju gagal per 1.000 unit; waktu tutup SCAR.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan tiket FR per nama pemasok setiap kuartal. 2. Bandingkan laju gagal dan rata-rata hari penutupan SCAR antar-pemasok sejenis. 3. Bagikan kartu skor secara transparan pada rapat tinjauan bisnis triwulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kartu skor mengungkap pemasok B yang harganya 8% lebih murah ternyata memicu 4× lebih banyak klaim garansi sehingga total biaya kepemilikannya jauh lebih mahal dari pemasok A. Latihan: Mengapa kecepatan menutup SCAR ikut dinilai selain jumlah kerusakan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan rantai pasok strategis penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup keterlibatan pemasok sebelum membahas gerbang verifikasi desain Bab 9 (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memilih pemenang tender hanya berdasarkan harga unit terendah tanpa mengecek riwayat FRACAS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Reliability Requirements dan Gerbang Verifikasi (Design Review & FAT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menerjemahkan harapan keandalan menjadi persyaratan terukur dan memeriksanya pada gerbang formal.</p>
  <details>
  <summary><h3>A. Merumuskan persyaratan keandalan yang dapat diverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengganti kalimat kabur dengan target angka, batas lingkungan, dan cara uji tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pernyataan persyaratan lengkap: metrik, nilai target, keyakinan, profil beban, dan durasi (MIL-STD-785B, 1980, Task 202).</p>
  <h4>Poin bahasan</h4><p>Target 'mesin harus tahan lama' mustahil diuji saat serah terima; target 'MTBF ≥ 1.200 jam pada beban 80% suhu 40 °C, diverifikasi pada uji penerimaan 500 jam' langsung jelas bagi semua pihak.</p>
  <h4>Definisi &amp; notasi</h4><p>Persyaratan terukur; metrik MTBF/B₁₀; kondisi referensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih metrik sesuai sifat produk (MTBF untuk mesin terperbaiki, B₁₀ atau R untuk komponen). 2. Tetapkan kondisi suhu, beban, dan jam kerja referensi. 3. Tulis metode verifikasi resmi (analisis, inspeksi, atau uji).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Kipas pendingin harus mencapai L₁₀ ≥ 25.000 jam pada suhu ambien 45 °C dan operasi kontinu, diverifikasi lewat data uji pabrikan bantalan plus uji panas 500 jam.' Latihan: Perbaiki persyaratan kabur 'pompa tidak boleh sering bocor'.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan dokumen tender hukum penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar acuan untuk gerbang tinjauan desain (9B–9C).</p>
  <h4>Kesalahan umum</h4><p>Menulis target keandalan tanpa menyatakan kondisi suhu dan beban operasinya.</p>
  </details>
  <details>
  <summary><h3>B. Gerbang Tinjauan Desain (PDR dan CDR) berbasis bukti keandalan</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kelemahan desain sebelum logam pertama dipotong atau dicetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa keandalan wajib di gerbang <em>Preliminary</em> dan <em>Critical Design Review</em>.</p>
  <h4>Poin bahasan</h4><p>PDR meninjau arsitektur dan alokasi target; CDR meninjau gambar akhir, hasil perhitungan tegangan/termal, DFMEA, dan kesiapan rencana pengujian RGT/FRACAS.</p>
  <h4>Definisi &amp; notasi</h4><p>PDR (<em>Preliminary Design Review</em>); CDR (<em>Critical Design Review</em>); daftar temuan aksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajibkan ringkasan DFMEA berstatus 'semua AP=High teratasi/berencana jelas' sebelum CDR lulus. 2. Tinjau kesesuaian komponen vendor kritis terhadap profil beban. 3. Kunci daftar tindakan terbuka dengan tenggat jelas sebelum rilis gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rapat CDR, tinjauan keandalan mengungkap braket pengikat motor belum punya perhitungan fatik dan langsung menahan pelepasan gambar hingga revisi selesai 4 hari kemudian. Latihan: Mengapa lebih murah menemukan cacat di CDR daripada saat uji FAT?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tata kelola proyek perangkat lunak sistem.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke gerbang uji penerimaan pabrik (9C) (MIL-STD-785B, 1980, Task 103).</p>
  <h4>Kesalahan umum</h4><p>Meloloskan CDR meski daftar temuan kritis keandalan belum memiliki jadwal penyelesaian.</p>
  </details>
  <details>
  <summary><h3>C. Uji Penerimaan Pabrik (FAT) dan Uji Penerimaan Lokasi (SAT)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan unit selesai dirakit bebas cacat sebelum dan sesudah tiba di lokasi pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan verifikasi fungsi, kebocoran, getaran, dan integrasi alarm FRACAS ke skenario FAT/SAT.</p>
  <h4>Poin bahasan</h4><p>FAT memeriksa mutu produksi di fasilitas pembuat; SAT memastikan tidak ada kerusakan akibat transportasi dan pemasangan di lokasi kerja nyata pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>FAT (<em>Factory Acceptance Test</em>); SAT (<em>Site Acceptance Test</em>); daftar <em>punch list</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun protokol uji langkah demi langkah dengan angka lulus/gagal jelas. 2. Catat seluruh penyimpangan kecil maupun besar ke dalam <em>punch list</em> yang terhubung ke nomor FR. 3. Jangan menandatangani serah terima sebelum seluruh item kritis tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada FAT pompa, getaran awal 6,2 mm/s terdeteksi melebihi batas kontrak 4,5 mm/s sehingga segera diperbaiki lewat penyelarasan poros sebelum unit dikirim ke lokasi pelanggan. Latihan: Apa perbedaan tujuan FAT dan SAT?</p>
  <h4>Batas Cakupan</h4><p>Pengujian pertumbuhan prototipe RGT berada pada Blueprint Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menutup keterlacakan persyaratan hingga serah terima operasional (MIL-STD-785B, 1980, Task 301/302).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan item <em>punch list</em> kecil saat serah terima karena dianggap akan beres sendiri nanti.</p>
  </details>
  <details>
  <summary><h3>D. Matriks keterlacakan persyaratan (Requirements Traceability Matrix)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada satu pun syarat pelanggan yang luput dari pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tiap ID persyaratan ke metode verifikasi, nomor laporan uji, dan status lulus.</p>
  <h4>Poin bahasan</h4><p>Matriks satu tabel mencegah kejutan pahit pada hari audit pelanggan ketika baru sadar ada satu syarat lingkungan yang belum pernah diuji.</p>
  <h4>Definisi &amp; notasi</h4><p>RTM (<em>Requirements Traceability Matrix</em>); status verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri nomor unik setiap persyaratan keandalan di dokumen spesifikasi. 2. Cantumkan di sampingnya nomor laporan analisis/FAT/RGT yang membuktikannya. 3. Tandai merah setiap baris yang belum memiliki bukti uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 24 persyaratan keandalan kontrak, RTM langsung menyoroti 2 syarat suhu dingin −10 °C belum memiliki laporan bukti sehingga jadwal uji dingin segera diatur sebelum pengiriman. Latihan: Mengapa RTM berguna saat terjadi perubahan desain di tengah proyek?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak manajemen persyaratan DOORS penuh.</p>
  <h4>Keterkaitan</h4><p>Mendukung kesiapan audit pelanggan pada Bab 16 (MIL-STD-785B, 1980, Task 202).</p>
  <h4>Kesalahan umum</h4><p>Membuat daftar persyaratan panjang namun terpisah sama sekali dari daftar laporan pengujian.</p>
  </details>
  <details>
  <summary><h3>E. Aturan eskalasi bila suatu gerbang verifikasi gagal dilewati</h3></summary>
  <p><strong>Catatan:</strong> Memberi jalur keputusan resmi yang aman tanpa tekanan tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur tiga status gerbang: Lulus (Go), Lulus Bersyarat (Conditional Go), dan Tahan (No-Go).</p>
  <h4>Poin bahasan</h4><p>Keputusan <em>Conditional Go</em> membolehkan langkah selanjutnya berjalan hanya untuk pekerjaan tak berisiko sambil menahan pengiriman hingga bukti korektif masuk.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Go / Conditional Go / No-Go</em>; <em>waiver</em> tertulis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan kriteria objektif pemisah ketiga status gerbang sebelum rapat dimulai. 2. Wajibkan tanda tangan manajemen teknis tinggi bila ada permintaan dispensasi (<em>waiver</em>). 3. Pasang tenggat ketat penutupan syarat pada setiap <em>Conditional Go</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gerbang CDR memberi status <em>Conditional Go</em> — tim boleh memesan bahan baja rangka tetapi belum boleh mencetak rumah sensor hingga revisi segel tahan air terverifikasi. Latihan: Risiko apa yang muncul jika seluruh kegagalan selalu diberi status <em>Conditional Go</em> tanpa tenggat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen krisis komersial.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan gerbang verifikasi sebelum beralih ke peran organisasi Bab 10 (MIL-STD-785B, 1980, Task 103).</p>
  <h4>Kesalahan umum</h4><p>Meluluskan gerbang secara lisan tanpa catatan tertulis risiko sisa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Peran Reliability Engineer dan Tata Kelola Organisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana memosisikan fungsi keandalan agar independen, dihormati, dan benar-benar memengaruhi desain.</p>
  <details>
  <summary><h3>A. Kompetensi inti dan tanggung jawab harian seorang Reliability Engineer</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran insinyur keandalan dari peran teknisi perbaikan harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tugas inti: perencanaan program, DFMEA/RAM, pemodelan data, manajemen FRACAS/FRB, dan tinjauan desain.</p>
  <h4>Poin bahasan</h4><p>Teknisi perawatan berfokus menghidupkan kembali mesin hari ini; insinyur keandalan berfokus menganalisis tren sistemik dan mengubah desain agar mesin tidak mati lagi bulan depan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Reliability Engineer</em>; pencegahan sistemik; kepemilikan proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Alokasikan minimal 70% waktu insinyur keandalan untuk analisis pencegahan dan perbaikan desain (bukan tugas darurat harian). 2. Jadikan mereka penasihat wajib pada tinjauan desain produk baru. 3. Dukung akses penuh ke seluruh data uji dan servis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memindahkan 1 insinyur keandalan dari tugas tambal sulam harian ke pengelolaan FRACAS &amp; DFMEA langsung menurunkan tiket kerusakan kritis 45% dalam dua kuartal. Latihan: Mengapa insinyur keandalan butuh kemampuan komunikasi lintas tim selain hitungan statistik?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan jenjang karier atau gaji profesi teknik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola FRB Bab 5A (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Membebani insinyur keandalan dengan tugas administrasi umum sehingga analisis teknis terhenti.</p>
  </details>
  <details>
  <summary><h3>B. Menempatkan fungsi keandalan secara independen di struktur organisasi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari konflik kepentingan antara target jadwal rilis dan kejujuran data gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan model melapor ke Direktur Mutu/Rekayasa vs di bawah Manajer Proyek tunggal.</p>
  <h4>Poin bahasan</h4><p>Bila insinyur keandalan hanya melapor kepada manajer proyek yang dikejar bonus ketepatan tanggal rilis, tekanan untuk menyetujui produk belum matang menjadi sangat tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Independensi pelaporan; eskalasi langsung; <em>checks and balances</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Berikan garis pelaporan fungsional (<em>dotted line</em>) ke kepala mutu atau kepala rekayasa teknis. 2. Berikan hak resmi menahan gerbang (<em>stop-gate authority</em>) untuk isu keselamatan kritis. 3. Evaluasi KPI mereka dari kinerja keandalan lapangan, bukan sekadar tanggal kirim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berkat garis pelaporan independen ke VP Engineering, temuan risiko kebakaran panel listrik berhasil menunda pengiriman 2 minggu hingga revisi selesai tanpa tekanan pribadi. Latihan: Mengapa struktur KPI yang salah dapat merusak integritas laporan FRACAS?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori struktur organisasi korporat umum.</p>
  <h4>Keterkaitan</h4><p>Menjamin objektivitas gerbang verifikasi Bab 9 (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menilai kinerja insinyur keandalan hanya dari seberapa sedikit jumlah tiket FR yang mereka buka.</p>
  </details>
  <details>
  <summary><h3>C. Membangun kerja sama erat antara tim Desain, Lab Uji, dan Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Menghapus sekat silo antar-departemen agar informasi gagal mengalir cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk ritme sinkronisasi singkat (FRB mingguan, tinjauan tren bulanan, berbagi <em>Lesson Learned</em>).</p>
  <h4>Poin bahasan</h4><p>Tim perawatan memegang data kerusakan nyata; lab uji memegang peralatan pembuktian; tim desain memegang kendali gambar — FRACAS menyatukan ketiganya dalam satu bahasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolaborasi lintas fungsi; penghapusan silo; bahasa data bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan satu basis data tiket bersama yang bisa dibaca ketiga tim. 2. Lakukan kunjungan singkat bersama ke lapangan saat insiden besar terjadi. 3. Bagikan cerita sukses perbaikan desain agar seluruh tim merasakan dampak kolaborasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sesi jalan bersama 30 menit ke lantai pabrik membuat insinyur desain langsung melihat mengapa posisi baut bawah pompa sulit dijangkau kunci torsi sehingga diperbaiki di generasi berikutnya. Latihan: Sebutkan 2 hambatan klasik komunikasi antara tim desain dan tim perawatan.</p>
  <h4>Batas Cakupan</h4><p>Integrasi penuh CMMS dan RCM dibahas pada Blueprint Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menunjang kelancaran siklus FRACAS Bab 1–7 (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tim desain hanya membaca laporan bulanan tanpa pernah menyentuh mesin nyata.</p>
  </details>
  <details>
  <summary><h3>D. Strategi pengembangan kompetensi dan pelatihan bertahap tim</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan kemampuan staf dari pemula hingga mampu memimpin investigasi kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jenjang pelatihan 3 tingkat: Operator (lapor akurat), Teknisi/Staf (triase &amp; bukti), Insinyur (FRB &amp; statistik).</p>
  <h4>Poin bahasan</h4><p>Tidak semua orang perlu menguasai rumus statistik rumit; melatih operator cara menulis gejala netral dan mengambil foto jelas saja sudah menaikkan mutu data FRACAS dua kali lipat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jenjang kompetensi; pelatihan berbasis peran; <em>coaching</em> kasus nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Latih operator dalam 30 menit cara mengisi FR dan menempel label barang rusak. 2. Latih teknisi teknik mengambil foto skala dan membaca log sederhana. 3. Latih insinyur memimpin rapat FRB, menyusun ECO, dan menganalisis tren.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelatihan singkat 30 menit bertema 'Cara Foto Bukti Rusak' bagi 25 operator menaikkan rasio foto layak analisis dari 40% menjadi 92% dalam satu bulan. Latihan: Keterampilan paling penting apa yang harus diajarkan kepada pelapor shift baru?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan silabus sertifikasi eksternal ASQ CRE/CMRP.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan adopsi sistem pelaporan di Bab 11–14 (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengirim seluruh staf lapangan ke kursus teori statistik 5 hari yang tidak relevan dengan tugas harian.</p>
  </details>
  <details>
  <summary><h3>E. Mengukur nilai tambah tim keandalan bagi kepemimpinan perusahaan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan anggaran program keandalan tetap terlindungi saat efisiensi biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan dampak kerja tim dalam 3 angka bisnis: jam henti dicegah, klaim garansi turun, dan revisi tervalidasi.</p>
  <h4>Poin bahasan</h4><p>Direksi lebih mudah mendukung program FRACAS bila laporannya menunjukkan 'hemat USD 140.000 klaim tahun ini' dibanding sekadar 'menyelenggarakan 48 rapat FRB'.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai bisnis keandalan; metrik direksi; laporan triwulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terjemahkan penurunan laju gagal lapangan ke nilai penghematan biaya suku cadang dan servis. 2. Sertakan 1–2 studi kasus sebelum–sesudah dengan foto nyata. 3. Laporkan kebutuhan sumber daya kecil yang sanggup mencegah kerugian besar di kuartal depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan triwulan satu halaman menunjukkan 4 perbaikan utama hasil FRACAS menekan biaya garansi sebesar USD 92.000 — langsung mengamankan anggaran alat uji getaran baru tahun berikutnya. Latihan: Bagaimana cara menaksir nilai uang dari 10 jam henti pabrik yang berhasil dicegah?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teknik penganggaran keuangan perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan organisasi sebelum masuk analitik dan metrik FRACAS Bab 11 (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan laporan bulanan penuh istilah statistik tanpa menerjemahkannya ke dampak pelanggan dan biaya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Metrik, Dasbor, dan Analitik Data FRACAS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara mengubah tumpukan tiket tertutup dan terbuka menjadi informasi visual yang memicu tindakan tepat waktu.</p>
  <details>
  <summary><h3>A. Lima KPI kesehatan proses FRACAS yang wajib dipantau tiap bulan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sistem FRACAS bekerja cepat, disiplin, dan benar-benar menutup loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung SLA pelaporan, aging backlog, rasio penutupan tepat waktu, % verifikasi uji, dan re-open rate.</p>
  <h4>Poin bahasan</h4><p>Memantau jumlah tiket masuk saja tidak cukup; kelima metrik ini mengukur kecepatan sekaligus mutu sistem loop tertutup Anda.</p>
  <h4>Definisi &amp; notasi</h4><p>SLA lapor; <em>on-time closure</em>; <em>re-open rate</em>; <em>backlog ratio</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan ambang hijau/kuning/merah untuk tiap KPI. 2. Perbarui grafik tren 6 bulan terakhir di papan kontrol FRB. 3. Fokuskan diskusi pada satu KPI merah per bulan sampai kembali hijau.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dasbor menampilkan <em>on-time closure</em> 84% (target ≥ 85%), <em>re-open rate</em> 3% (target &lt; 5%), dan rata-rata aging kritis 6 hari (target ≤ 5 hari) — tim langsung tahu harus mempercepat tiket kritis. Latihan: Apa bahaya jika hanya memantau KPI 'kecepatan tutup' tanpa memantau 're-open rate'?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur BI perangkat lunak perusahaan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metrik keandalan aset MTBF/MTTR (Blueprint Buku 07) (IEC 60300-3-2, 2004, §6).</p>
  <h4>Kesalahan umum</h4><p>Mengubah dasbor bulanan menjadi 25 grafik rumit sehingga tidak satu pun manajer membacanya.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung MTBF dan laju gagal armada langsung dari data FRACAS bersih</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan angka kinerja produk yang dapat dipercaya dari jam pakai nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan data tiket relevan (Bab 2–3) dan penyebut jam operasi armada (IEC 60300-3-2, 2004, §6).</p>
  <h4>Poin bahasan</h4><p>Hitung MTBF hanya memakai jam operasi aktif dan kegagalan fungsional relevan agar tidak terjadi distorsi oleh unit siaga maupun tiket perawatan rutin.</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF = Σ Jam Aktif / n_relevan; λ = n_relevan / Σ Jam Aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tarik seluruh tiket <em>Relevan</em> pada periode evaluasi. 2. Jumlahkan total jam aktif seluruh unit beroperasi dalam periode sama. 3. Tampilkan tren bergulir 3 bulan (<em>rolling 3-month</em>) agar fluktuasi kecil lebih halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Armada 25 mesin masing-masing bekerja 160 jam/bulan (total 4.000 jam/bulan) mencatat 5 kegagalan relevan → λ = 1,25 per 1.000 jam dan MTBF = 800 jam. Latihan: Mengapa rata-rata bergulir 3 bulan lebih baik daripada grafik bulanan mentah untuk armada kecil?</p>
  <h4>Batas Cakupan</h4><p>Pemodelan pertumbuhan NHPP Crow-AMSAA dirujuk ke Blueprint Buku 08 Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menguatkan laporan eksekutif bulanan pada subbab 11D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tiket NFF yang belum terkonfirmasi ke dalam jumlah penyebut atau mencoret tiket berat.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan grafik Pareto dan tren mode gagal untuk alokasi sumber daya</h3></summary>
  <p><strong>Catatan:</strong> Memilih 2–3 mode gagal teratas yang memberi penghematan terbesar jika dituntaskan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ranking Pareto berdasarkan frekuensi kejadian, jam henti, dan total biaya klaim.</p>
  <h4>Poin bahasan</h4><p>Bila tim keandalan hanya sanggup mengerjakan 3 investigasi besar per bulan, Pareto berbasis dampak biaya/keselamatan menjamin tiga kursi tersebut terisi masalah paling berharga.</p>
  <h4>Definisi &amp; notasi</h4><p>Pareto biaya; Pareto frekuensi; <em>top-3 bad actors</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat grafik Pareto 6 bulan terakhir khusus tiket <em>Relevan</em>. 2. Tandai 3 penyumbang biaya atau keselamatan terbesar (<em>top-3 bad actors</em>). 3. Pastikan ketiganya masuk prioritas analisis Level 3 di rapat FRB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 14 mode gagal pompa, 2 mode teratas (<em>mechanical seal</em> bocor &amp; poros patah) menyumbang 74% total biaya perbaikan tahunan sehingga menyerap 80% perhatian tim rekayasa. Latihan: Kapan mode gagal yang baru terjadi 1 kali tetap mengalahkan ranking #1 Pareto?</p>
  <h4>Batas Cakupan</h4><p>Panduan teknis menyusun grafik Pareto dijelaskan pada Blueprint Buku 12 Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menunjang efisiensi rapat FRB Bab 5B (IEC 60300-3-2, 2004, §6).</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan masalah yang paling mudah dibahas sambil membiarkan <em>bad actor</em> terbesar terus memakan biaya.</p>
  </details>
  <details>
  <summary><h3>D. Merancang dasbor satu halaman untuk manajemen puncak</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kesehatan keandalan seluruh lini produk dalam sekali lihat 60 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan 4 elemen visual: tren MTBF vs target, <em>top-3 bad actors</em>, status tiket kritis, dan penghematan.</p>
  <h4>Poin bahasan</h4><p>Pemimpin puncak tidak butuh nomor seri 200 baut rusak; mereka butuh kepastian apakah target kualitas tercapai, di mana risiko terbesar berada, dan keputusan apa yang butuh dukungan anggaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Dasbor 1 halaman; lampu lalu lintas status; eskalasi keputusan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Letakkan angka MTBF dan status klaim di kuadran kiri atas. 2. Letakkan tabel ringkas 3 risiko kritis terbuka beserta butuh keputusannya di kanan. 3. Hapus seluruh grafik hiasan yang tidak membantu mengambil keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dasbor satu halaman yang langsung menampilkan '1 tiket kritis tertahan anggaran USD 4.000 di Vendor X — mohon persetujuan' langsung mendapat keputusan persetujuan dalam 3 menit rapat. Latihan: Informasi apa yang sebaiknya dipindahkan ke lampiran saja?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan desain UI perangkat lunak tertentu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data internal ke tinjauan audit pelanggan Bab 16 (IEC 60300-3-2, 2004, §6).</p>
  <h4>Kesalahan umum</h4><p>Membagikan ekspor Excel 500 baris kepada direksi tanpa ringkasan tren maupun prioritas.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga kewaspadaan terhadap Goodhart's Law pada metrik FRACAS</h3></summary>
  <p><strong>Catatan:</strong> Mencegah tim memanipulasi angka KPI demi terlihat bagus di laporan bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasangkan setiap metrik kecepatan dengan metrik mutu penyeimbang.</p>
  <h4>Poin bahasan</h4><p>Jika staf diberi bonus semata dari 'jumlah tiket ditutup', mereka akan menutup tiket secepat mungkin tanpa bukti kuat; pasangkan dengan <em>re-open rate</em> dan audit sampel acak.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Goodhart's Law</em>; metrik penyeimbang; audit sampel acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasangkan KPI 'waktu tutup cepat' dengan KPI '<em>re-open rate</em> rendah'. 2. Pasangkan KPI 'jumlah laporan sedikit' dengan audit rekonsiliasi stok gudang. 3. Lakukan tinjauan acak 5 tiket tertutup tiap kuartal oleh penilai independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat sebuah tim mengejar rekor '0 tiket terlambat' dengan menutup tiket tanpa bukti uji, audit acak 5 tiket langsung menangkap pola tersebut sehingga standar diperketat kembali. Latihan: Sebutkan metrik penyeimbang untuk KPI 'rata-rata usia analisis ≤ 7 hari'.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem kompensasi SDM perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan analitik sebelum masuk perancangan sistem &amp; alat Bab 12 (IEC 60300-3-2, 2004, §6).</p>
  <h4>Kesalahan umum</h4><p>Menghukum tim ketika jumlah laporan FR meningkat padahal itu tanda kejujuran pelaporan membaik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Memilih Alat & Infrastruktur FRACAS (Spreadsheet hingga Software)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu tim memilih teknologi pencatatan paling sederhana namun cukup kokoh sesuai skala organisasi.</p>
  <details>
  <summary><h3>A. Tahap pemula: membangun FRACAS sederhana memakai spreadsheet & folder</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penundaan proyek hanya karena belum memiliki anggaran perangkat lunak mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang satu buku kerja terstruktur dengan validasi dropdown dan tautan ke folder foto/bukti.</p>
  <h4>Poin bahasan</h4><p>Untuk armada kecil (&lt; 200 unit atau &lt; 30 tiket/bulan), spreadsheet rapi + penyimpanan awan teratur sanggup menjalankan seluruh prinsip loop tertutup secara efektif.</p>
  <h4>Definisi &amp; notasi</h4><p>FRACAS ringan; validasi data sel; konvensi penamaan berkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kunci header kolom dan gunakan <em>dropdown</em> untuk status serta kode mode gagal. 2. Simpan seluruh foto dan PDF bukti di subfolder bernomor persis ID tiket (contoh `FR-001/`). 3. Batasi izin edit status <em>Closed</em> hanya bagi ketua FRB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tim perawatan pabrik menengah sukses menurunkan kerusakan berulang 50% selama 12 bulan pertama cukup memakai satu spreadsheet bersama berdisiplin tinggi sebelum beralih ke aplikasi khusus. Latihan: Apa batas tanda bahwa spreadsheet mulai kewalahan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mempromosikan merek perangkat lunak komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Membuka perbandingan ke platform perangkat lunak pada subbab 12B (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan banyak salinan berkas Excel berbeda di komputer tiap teknisi.</p>
  </details>
  <details>
  <summary><h3>B. Kapan saatnya beralih ke perangkat lunak FRACAS/CMMS khusus</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sinyal operasional bahwa alat sederhana mulai menghambat produktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi volume tiket (&gt;50/bulan), jumlah lokasi cabang, dan kebutuhan audit ketat.</p>
  <h4>Poin bahasan</h4><p>Saat banyak tim di beberapa kota mengakses data bersamaan, kontrol versi, jejak audit otomatis (<em>audit trail</em>), dan pengingat SLA lewat surel menjadi sangat berharga.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Audit trail</em>; kontrol akses peran (RBAC); otomatisasi SLA.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah tim menghabiskan &gt; 5 jam/minggu hanya untuk menyalin data antar-file. 2. Evaluasi apakah pelanggan mewajibkan <em>electronic signature</em> dan jejak audit terkunci. 3. Pastikan perangkat lunak baru mendukung ekspor CSV terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perusahaan dengan 4 cabang servis dan 120 tiket/bulan memangkas waktu pelaporan manajemen dari 8 jam/minggu menjadi 15 menit setelah berpindah ke aplikasi FRACAS berbasis web. Latihan: Mengapa syarat 'ekspor data terbuka' wajib ada sebelum memilih vendor software?</p>
  <h4>Batas Cakupan</h4><p>Integrasi rinci RCM dan CMMS berada pada Blueprint Buku 20.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan keamanan dan privasi data (12C) (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Membeli aplikasi mahal sebelum kebiasaan dasar pencatatan dan rapat FRB terbentuk.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur izin akses, jejak audit, dan pencadangan data FRACAS</h3></summary>
  <p><strong>Catatan:</strong> Melindungi keutuhan bukti historis dari penghapusan tidak sengaja atau perubahan ilegal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemisahan hak peran: Pelapor, Analis, Pemilik Aksi, dan Penyetuju (FRB Chair).</p>
  <h4>Poin bahasan</h4><p>Jejak audit otomatis merekam siapa mengubah apa dan kapan — fitur wajib untuk menghadapi sengketa garansi maupun audit sertifikasi mutu pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>RBAC (<em>Role-Based Access Control</em>); <em>backup</em> berkala; log perubahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Berikan izin pelapor hanya untuk membuat tiket baru dan menambah lampiran. 2. Batasi perubahan status menjadi <em>Closed</em> hanya untuk akun ketua FRB. 3. Lakukan pencadangan otomatis harian ke lokasi terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Log perubahan berhasil mengungkap siapa yang mengubah status tiket #FR-142 dari <em>Open</em> ke <em>Closed</em> secara keliru sehingga tiket langsung dipulihkan kembali. Latihan: Mengapa hak menghapus tiket secara permanen sebaiknya dinonaktifkan bagi semua staf harian?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan standar keamanan siber ISO 27001 menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menunjang kepatuhan audit eksternal pada Bab 16 (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu akun login bersama untuk seluruh staf sehingga jejak tanggung jawab hilang.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari jebakan kustomisasi berlebih saat meluncurkan alat baru</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat adopsi pengguna dengan memulai dari alur kerja sederhana yang paling sering dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip <em>Minimum Viable FRACAS</em> terlebih dahulu sebelum menambah kolom tambahan.</p>
  <h4>Poin bahasan</h4><p>Menambahkan 50 kolom wajib dari hari pertama membuat teknisi menghabiskan lebih banyak waktu di depan layar daripada memperbaiki mesin di lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Minimum Viable FRACAS</em>; adopsi pengguna; iterasi triwulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai hanya dengan 10–12 kolom inti wajib untuk 90 hari pertama. 2. Kumpulkan masukan langsung dari operator dan teknisi tentang bagian yang membingungkan. 3. Tambahkan fitur lanjutan hanya jika ada kebutuhan analisis nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengurangi kolom wajib layar awal dari 32 menjadi 11 kolom langsung menaikkan kepuasan pengguna lapangan dan memangkas tiket terlambat lapor lebih dari separuhnya. Latihan: Kapan sebuah kolom tambahan layak masuk formulir utama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek implementasi ERP skala besar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju strategi peluncuran percontohan Bab 13 (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Meniru seluruh kolom formulir perusahaan raksasa tanpa menyesuaikan ukuran tim sendiri.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa seleksi vendor atau desain formulir FRACAS internal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan alat yang dipilih mendukung penuh 4 tahap loop tertutup tanpa hambatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai 7 fitur inti: input mobile, unggah foto, alur FRB, tautan ECO, SLA pengingat, audit trail, dan ekspor data.</p>
  <h4>Poin bahasan</h4><p>Menggunakan daftar periksa objektif mencegah tim terpikat tampilan grafik mewah yang ternyata lemah pada manajemen bukti dan verifikasi penutupan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria seleksi alat; uji coba demo (<em>sandbox</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Minta demonstrasi langsung alur satu tiket lengkap dari dibuat hingga ditutup. 2. Uji apakah teknisi sanggup mengisi satu laporan uji dari ponsel dalam 3 menit. 3. Pastikan laporan PDF siap audit dapat dicetak sekali klik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji coba langsung menyingkirkan satu kandidat software yang tampak modern namun ternyata tidak mendukung lampiran foto lebih dari 1 berkas per tiket. Latihan: Fitur mana yang paling penting bagi tim servis lapangan Anda?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan perbandingan harga lisensi merek tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan infrastruktur sebelum masuk tahap studi kasus dan audit (Bab 13–18) (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memutuskan pembelian software hanya dari brosur penjualan tanpa dicoba langsung oleh teknisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus 1 — Peluncuran FRACAS dari Nol pada Pabrik Pompa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan perjalanan 90 hari membangun sistem FRACAS tertutup di pabrik manufaktur skala menengah.</p>
  <details>
  <summary><h3>A. Kondisi awal: catatan kertas terpisah dan 32% tiket kambuh</h3></summary>
  <p><strong>Catatan:</strong> Mengukur garis dasar sebelum perubahan sistem pelaporan dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya kerusakan berulang dan jumlah tiket yang tidak pernah terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Sebelum FRACAS, tim servis menyimpan laporan di 4 buku shift berbeda; 32% dari 60 kerusakan triwulan merupakan masalah lama yang terus muncul kembali karena perbaikan hanya mengganti suku cadang.</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline <em>repeat failure rate</em> (32%); 4 sumber terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Satukan seluruh laporan 90 hari terakhir ke satu tabel. 2. Identifikasi berapa tiket yang terjadi berulang pada aset dan mode gagal sama. 3. Hitung estimasi waktu henti yang sebenarnya dapat dihindari.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 60 kerusakan triwulan (total 95 jam henti), 19 kejadian berulang menyumbang 42 jam henti senilai USD 21.000 yang langsung menjadi target utama proyek 90 hari. Latihan: Mengapa langkah menyatukan 4 buku lama penting sebelum meluncurkan alat baru?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit akuntansi produksi penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 1E dan Bab 12A (MIL-HDBK-2155, 1995, §4–§5).</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli perangkat lunak tiket mahal tanpa menghitung garis dasar masalah.</p>
  </details>
  <details>
  <summary><h3>B. Bulan ke-1: merancang formulir 11 kolom dan melatih 20 pelapor</h3></summary>
  <p><strong>Catatan:</strong> Mengutamakan kecepatan pengisian agar teknisi lapangan mendukung sistem baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip <em>Minimum Viable FRACAS</em> (Bab 12D) plus pelatihan foto bukti 30 menit.</p>
  <h4>Poin bahasan</h4><p>Sebelas kolom inti mencakup tanggal, ID aset, jam meter, gejala, kondisi operasi, foto, pelapor, tingkat keparahan, status, kode penyebab, dan tautan bukti.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Minimum Viable FRACAS</em>; kelengkapan data awal (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Luncurkan satu spreadsheet terkontrol dengan dropdown standar 18 mode gagal. 2. Latih seluruh 20 teknisi/operator cara mengambil foto beranotasi. 3. Lakukan cek mingguan kelengkapan kolom wajib.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 4 minggu pertama, rata-rata waktu lapor stabil di 3,5 menit per tiket dengan tingkat kelengkapan foto dan jam meter melonjak dari 38% menjadi 94%. Latihan: Apa tanda bahwa jumlah kolom wajib awal terlalu banyak?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman aplikasi mobile kustom.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2A dan Bab 10D (MIL-HDBK-2155, 1995, §4–§5).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan 30 kolom teori di minggu pertama hingga pelaporan mandek.</p>
  </details>
  <details>
  <summary><h3>C. Bulan ke-2: mengadakan rapat FRB mingguan perdana dan menutup 3 bad actor</h3></summary>
  <p><strong>Catatan:</strong> Menghidupkan disiplin keputusan lintas fungsi dan menolak penutupan tanpa bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan agenda 4 blok FRB (Bab 5B) dengan kuorum 5 peran inti.</p>
  <h4>Poin bahasan</h4><p>Rapat FRB pertama langsung memisahkan 3 masalah teratas penyumbang 68% jam henti, memerintahkan 1 uji reproduksi, dan menerbitkan 2 nomor ECO resmi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuorum 5 peran; <em>top-3 bad actors</em>; nomor ECO.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kirim ringkasan 10 tiket terpenting setiap hari Selasa pagi. 2. Rapat FRB 50 menit setiap Rabu menetapkan PIC tunggal dan tenggat. 3. Tolak penutupan tiket yang belum melampirkan bukti verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada minggu ke-6, FRB menolak menutup tiket #FR-027 karena hanya berisi 'baut dikencangkan ulang', hingga teknisi menambah pengunci ulir dan menguji ulang 150 jam. Latihan: Mengapa penolakan sopan pertama oleh FRB penting bagi budaya tim?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode statistik Weibull lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5A–5C dan Bab 6B (MIL-HDBK-2155, 1995, §4–§5).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan keputusan rapat FRB tanpa satu nama PIC yang jelas.</p>
  </details>
  <details>
  <summary><h3>D. Bulan ke-3: memverifikasi hasil dan mengunci pembaruan SOP serta stok</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan penurunan kerusakan berulang dengan angka perbandingan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pemeriksaan pasca-tutup dan menyinkronkan katalog gudang suku cadang.</p>
  <h4>Poin bahasan</h4><p>Pada akhir hari ke-90, rasio tiket berulang turun dari 32% menjadi 9%, usia rata-rata tiket kritis turun ke 4,5 hari, dan 100% perubahan telah masuk SOP.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan 32% → 9%; <em>aging</em> 4,5 hari; sinkronisasi gudang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan metrik hari ke-90 terhadap garis dasar hari ke-1. 2. Periksa silang stok gudang lama agar komponen cacat tidak terpasang kembali. 3. Laporkan penghematan biaya pada lembar dasbor 1 halaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghapus kode komponen lama dari katalog gudang mencegah 2 cabang membeli ulang suku cadang lemah yang sama pada kuartal berikutnya. Latihan: Berapa persen penurunan tiket berulang pada studi kasus ini?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit sertifikasi pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6C, Bab 7C, dan Bab 11D (MIL-HDBK-2155, 1995, §4–§5).</p>
  <h4>Kesalahan umum</h4><p>Menghentikan rapat FRB begitu proyek perintis 90 hari selesai dirayakan.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran utama yang dapat langsung ditiru pabrik lain</h3></summary>
  <p><strong>Catatan:</strong> Merangkum 4 faktor penentu keberhasilan peluncuran FRACAS perdana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan panduan praktis: sederhana di awal, tegas pada bukti, kuorum hadir, dan umpan balik cepat.</p>
  <h4>Poin bahasan</h4><p>Kecepatan respons rapat FRB membuat operator merasa laporan mereka benar-benar didengar — kunci utama keberlanjutan pelaporan jujur.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor sukses peluncuran; keberlanjutan budaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dari satu lini atau keluarga mesin kritis terlebih dahulu. 2. Tutup minimal 2 masalah nyata yang menyulitkan operator dalam 30 hari pertama. 3. Perluas bertahap ke departemen lain setelah proses stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika operator melihat 2 tuas macet yang sering mereka keluhkan langsung diperbaiki berkat tiket FR, jumlah laporan akurat naik 2× lipat secara sukarela. Latihan: Faktor mana yang paling rawan melemah setelah bulan ke-6?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan strategi manajemen perubahan korporat luas.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus 1 sebelum masuk kasus multi-cabang dan audit Bab 14 (MIL-HDBK-2155, 1995, §4–§5).</p>
  <h4>Kesalahan umum</h4><p>Meluncurkan sistem baru serentak di 10 pabrik sebelum diuji pada 1 pabrik perintis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 2 — FRACAS Armada Terdistribusi & Pemasok Luar Negeri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tantangan nyata mengelola tiket lintas 4 kota, perbedaan lingkungan, dan perbaikan modul impor.</p>
  <details>
  <summary><h3>A. Menyeragamkan kode tiket dan kamus data di 4 lokasi servis</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kebingungan bahasa laporan antar-cabang yang berbeda kebiasaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan standar pengkodean IEC 60300-3-2 (2004, §5) dan formulir berbasis web.</p>
  <h4>Poin bahasan</h4><p>Empat cabang servis menggunakan istilah berbeda untuk mode gagal serupa; satu kamus kode 20 item langsung menyatukan seluruh statistik kegagalan nasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar kode lintas cabang; sentralisasi tiket; <em>exposure</em> per lokasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bekukan satu daftar kode mode gagal resmi untuk semua cabang. 2. Wajibkan pencatatan zona lingkungan (Pantai / Pegunungan / Indoor) dan jam meter pada tiap tiket. 3. Audit kepatuhan pengkodean tiap akhir bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah kode seragam aktif, 11 tiket dari Surabaya dan 9 tiket dari Makassar langsung terdeteksi sebagai satu masalah korosi konektor yang sama (20 kasus nasional). Latihan: Mengapa tanpa kode seragam, pola nasional tersebut tak akan terlihat?</p>
  <h4>Batas Cakupan</h4><p>Detail instalasi server aplikasi berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3A–3C dan Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tiap cabang menciptakan singkatan mode gagal pribadinya sendiri.</p>
  </details>
  <details>
  <summary><h3>B. Menangkap tren lonjakan kegagalan pada satu lot pemasok</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan data nomor seri untuk menemukan batch komponen bermasalah lebih cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan stratifikasi batch produksi terhadap jumlah klaim per 100 unit.</p>
  <h4>Poin bahasan</h4><p>Pemecahan data berdasarkan nomor lot langsung mengungkap bahwa hanya batch produksi bulan Mei–Juni yang mengalami kegagalan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis lot/batch; rasio klaim (%); <em>clean point</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajibkan pencatatan nomor seri/lot modul pemasok di tiket FR. 2. Hitung rasio gagal per lot produksi setiap bulan. 3. Bekukan stok lot bermasalah di seluruh 4 gudang cabang segera setelah anomali terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lot 2026-05 menunjukkan laju gagal 8,4% dibanding lot normal 0,6% (14× lebih tinggi!) — karantina cepat menahan 85 unit tersisa sebelum terpasang di pelanggan. Latihan: Mengapa nomor seri modul lebih tajam daripada sekadar tanggal laporan rusak?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan metode uji penerimaan sampling ISO 2859-1.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3E dan Bab 8A (IEC 60300-3-2, 2004, §5–§6).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan seluruh pemasok buruk padahal masalah terbatas pada satu lot pengiriman.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola SCAR lintas zona waktu hingga verifikasi pabrik pemasok</h3></summary>
  <p><strong>Catatan:</strong> Menjaga disiplin tenggat respons pemasok luar negeri tanpa kehilangan kejelasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai paket PDF berfoto skala + log suhu dan panggilan mingguan 30 menit.</p>
  <h4>Poin bahasan</h4><p>Tiga bukti kunci yang dikirim sekaligus memotong waktu debat dan memaksa vendor memperbaiki cetakan di pabriknya sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>SCAR lintas negara; paket bukti PDF; verifikasi lot baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terbitkan SCAR formal bernomor tautan tiket FR induk beserta foto skala. 2. Minta batas <em>clean point</em> nomor seri yang sudah aman. 3. Uji sampel lot baru pertama sebelum membuka blokir pengiriman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah pabrik vendor memperbaiki suhu pendinginan cetakan dan mengirim 20 unit uji verifikasi yang lulus 100%, blokir pembelian dibuka kembali. Latihan: Mengapa lot baru pertama wajib diuji ekstra ketat setelah SCAR ditutup?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur kepabeanan pengiriman sampel rusak.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8B–8D (IEC 60300-3-2, 2004, §5).</p>
  <h4>Kesalahan umum</h4><p>Menutup SCAR vendor hanya dengan janji email 'kami akan meningkatkan pengawasan mutu'.</p>
  </details>
  <details>
  <summary><h3>D. Menjalankan program retrofit terarah tanpa membongkar seluruh armada</h3></summary>
  <p><strong>Catatan:</strong> Menghemat biaya servis lapangan hingga jutaan rupiah melalui pelacakan presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan daftar nomor seri terdampak untuk menjadwalkan penggantian hanya pada unit berisiko.</p>
  <h4>Poin bahasan</h4><p>Mengetahui tepat unit mana yang memakai lot 2026-05 dan berada di zona pantai berkorosi tinggi memangkas lingkup retrofit dari 1.200 unit menjadi 140 unit kritis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Targeted retrofit</em>; prioritas risiko lokasi; pelacakan penyelesaian (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gabungkan daftar nomor seri lot bermasalah dengan peta zona lingkungan berat. 2. Kirim kit pengganti dan panduan 1 halaman kepada teknisi cabang terkait. 3. Pantau % unit selesai retrofit setiap minggu hingga 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Retrofit terarah pada 140 unit berisiko tinggi selesai dalam 3 minggu dengan biaya USD 14.000, menghemat lebih dari USD 106.000 dibanding mengganti seluruh 1.200 unit armada. Latihan: Mengapa data lingkungan dari Bab 3C berperan besar di sini?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komunikasi PR pelanggan massal.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6C secara nyata (MIL-HDBK-2155, 1995, §5.4).</p>
  <h4>Kesalahan umum</h4><p>Menunda retrofit selama berbulan-bulan karena mencoba mengganti 100% armada sekaligus.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung pengembalian bisnis penuh dan memperbarui kartu skor vendor</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan nilai strategis FRACAS terdistribusi kepada manajemen dan tim pengadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan total penghematan retrofit terarah + klaim dicegah terhadap biaya pengelolaan sistem.</p>
  <h4>Poin bahasan</h4><p>Pencatatan kartu skor objektif membuat tim pengadaan memiliki bukti kuat pada negosiasi kontrak tahun berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan biaya; kartu skor kuartalan; pembaruan kontrak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan klaim garansi yang berhasil dicegah berkat karantina lot cepat. 2. Masukkan metrik respons SCAR vendor ke kartu skor kuartalan. 3. Presentasikan ringkasan 1 halaman pada rapat tinjauan bisnis manajemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Waktu henti pelanggan di 4 cabang turun 61% pada kuartal berikutnya dan vendor diwajibkan menandatangani perjanjian mutu FRACAS yang lebih ketat untuk kontrak baru. Latihan: Data apa yang paling meyakinkan saat menegosiasikan klaim pengembalian biaya ke pemasok?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit keuangan internal.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8E dan Bab 11D (IEC 60300-3-2, 2004, §5).</p>
  <h4>Kesalahan umum</h4><p>Melupakan evaluasi vendor begitu kasus krisis satu lot telah mereda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Integrasi FRACAS dengan Keandalan Sistem, RCM, dan CMMS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjaga batas bersih antara FRACAS (pelaporan & penutupan) dengan buku-buku tetangga dalam cabang Rekayasa Terapan.</p>
  <details>
  <summary><h3>A. Pembagian peran FRACAS vs CMMS perawatan harian</h3></summary>
  <p><strong>Catatan:</strong> Menghindari input ganda yang membuat teknisi mengisi dua aplikasi untuk satu kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan perintah kerja perbaikan (WO CMMS) ke tiket analisis (FR FRACAS) lewat satu pemicu otomatis.</p>
  <h4>Poin bahasan</h4><p>CMMS mengelola jadwal servis, jam teknisi, dan stok suku cadang; FRACAS mengambil alih hanya kerusakan berisiko, berulang, atau kegagalan desain agar loop perbaikan tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Work Order</em> (WO); pemicu eskalasi otomatis; <em>single entry</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan kriteria pemicu di CMMS (misalnya waktu henti &gt; 2 jam, isu K3, atau rusak sama ≥ 2×). 2. Otomatiskan pembuatan draf tiket FR dari WO yang memenuhi kriteria. 3. Kembalikan pembaruan interval PM dari FRACAS ke CMMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 300 perintah kerja perawatan bulanan di CMMS, hanya 18 yang memenuhi kriteria kritis/berulang sehingga otomatis membentuk tiket FRACAS tanpa input ulang manual. Latihan: Mengapa memaksa seluruh 300 WO masuk rapat FRB akan menghancurkan fokus tim?</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi lengkap RCM dan CMMS berada pada Blueprint Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan yang tertulis di awal Blueprint Buku 09 (IEC 60300-3-2, 2004, §6).</p>
  <h4>Kesalahan umum</h4><p>Meminta teknisi mengetik kronologi kerusakan yang sama persis di dua aplikasi terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Menyambungkan temuan FRACAS ke basis pengetahuan mode gagal (Buku 18)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tiket lapangan harian menjadi taksonomi kegagalan jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetor kode mode gagal, penyebab fisik, dan foto rujukan terbaik ke pustaka keandalan.</p>
  <h4>Poin bahasan</h4><p>Katalog kegagalan yang terus diperbarui dari pengalaman nyata lapangan membantu insinyur baru mendiagnosis kerusakan dalam setengah waktu biasanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis pengetahuan kegagalan; kurasi triwulan; rujukan foto.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Setiap akhir kuartal, pilih 5–10 tiket FR paling informatif dari FRB. 2. Bersihkan data sensitif pelanggan lalu masukkan ke katalog kegagalan internal. 3. Tautkan kode mode gagal katalog langsung ke menu dropdown formulir FR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambah 6 contoh foto korosi celah nyata dari arsip FRACAS ke panduan lapangan mengurangi kesalahan diagnosis salah kode oleh teknisi baru hingga 40%. Latihan: Siapa yang tepat menjadi kurator pembaruan basis pengetahuan tersebut?</p>
  <h4>Batas Cakupan</h4><p>Rincian struktur basis pengetahuan kegagalan berada pada Blueprint Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi ekosistem seri Rekayasa Terapan dan Keandalan (IEC 60300-3-2, 2004, §6).</p>
  <h4>Kesalahan umum</h4><p>Menimbun ribuan tiket tertutup tanpa pernah merangkum pola utamanya menjadi pengetahuan.</p>
  </details>
  <details>
  <summary><h3>C. Mengalirkan bukti lapangan FRACAS ke pembaruan strategi RCM</h3></summary>
  <p><strong>Catatan:</strong> Memastikan interval perawatan pencegahan mengikuti kenyataan lapangan bukan tebakan katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengirimkan bukti mode gagal baru dan laju gagal aktual untuk meninjau ulang tugas PM/PdM.</p>
  <h4>Poin bahasan</h4><p>Bila FRACAS membuktikan suatu bantalan sering gagal karena debu sebelum umur katalognya, strategi pemeliharaan wajib diubah dari 'ganti tiap 2 tahun' menjadi pemantauan getaran dan seal lebih rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>Umpan balik RCM; penyesuaian tugas PM/PdM; optimasi interval.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tinjau ulang aset dengan tiket FR terbanyak dalam rapat RCM tahunan. 2. Bandingkan apakah tugas perawatan yang ada berhasil mencegah atau mendeteksi mode gagal tersebut. 3. Perbarui daftar cek CMMS sesuai keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga tiket kebocoran pompa berulang mendorong tim RCM menambahkan cek termografi dan inspeksi pembilas seal tiap 2 minggu yang memangkas kegagalan total hingga nol. Latihan: Kapan data FRACAS mengharuskan pengurangan interval PM yang berlebihan?</p>
  <h4>Batas Cakupan</h4><p>Metodologi lengkap RCM dibahas pada Blueprint Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem loop tertutup ke optimasi aset pabrik (IEC 60300-3-2, 2004, §6).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan jadwal perawatan statis selama 10 tahun meski data FRACAS terus menunjukkan pola berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan data jam gagal FRACAS ke model RAM dan pertumbuhan</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kualitas input bagi perhitungan availability (Buku 07) dan Crow-AMSAA (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan ekspor data bersih berisi ID unit, jam aktif kumulatif, waktu perbaikan, dan kode relevan.</p>
  <h4>Poin bahasan</h4><p>Model RAM dan kurva pertumbuhan keandalan hanya seakurat data FRACAS yang menyuplai angkanya; sampah masuk menghasilkan prediksi sampah keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspor data bersih; MTBF/MTTR lapangan; sinkronisasi model.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sediakan satu tampilan ekspor standar bulanan berisi kolom wajib RAM &amp; pertumbuhan. 2. Tandai jelas pemisahan waktu aktif vs waktu tunggu suku cadang. 3. Gunakan hasil pembaruan untuk mengevaluasi target kontrak tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data bersih FRACAS menunjukkan waktu tunggu suku cadang menyumbang 65% dari total downtime (bukan waktu perbaikan mekanik), sehingga fokus optimasi langsung digeser ke stok gudang. Latihan: Kolom apa yang wajib ada agar data FRACAS siap diolah di Crow-AMSAA?</p>
  <h4>Batas Cakupan</h4><p>Pemodelan RBD/Markov berada pada Buku 07; Crow-AMSAA berada pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran sentral Buku 09 di tengah rumpun Teknik Keandalan (IEC 60300-3-2, 2004, §6).</p>
  <h4>Kesalahan umum</h4><p>Memakai waktu perbaikan mentah termasuk hari libur akhir pekan untuk menghitung MTTR teknis.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan arsitektur integrasi data keandalan end-to-end</h3></summary>
  <p><strong>Catatan:</strong> Memetakan alur informasi utuh dari sensor mesin hingga keputusan desain baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar aliran: Sensor/Operator → CMMS/WO → FRACAS/FRB → RCA/Lab → ECO/DFMEA → RCM/RAM.</p>
  <h4>Poin bahasan</h4><p>Arsitektur sederhana ini memastikan setiap kejadian di lapangan meninggalkan pelajaran yang menguatkan desain dan jadwal perawatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran informasi tunggal; <em>single source of truth</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi di mana terjadi input ganda atau putus tautan antar-aplikasi tim Anda. 2. Pasang penanda ID tiket induk yang menyambung dari laporan awal hingga ECO. 3. Tinjau kesehatan aliran data sekali setahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyatukan nomor referensi #FR-302 sebagai pengikat dari WO CMMS, laporan lab, hingga ECO gambar membuat penelusuran menyeluruh hanya memakan waktu 30 detik. Latihan: Di sambungan mana informasi paling sering terputus di organisasi Anda?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan integrasi API pemrograman antar-aplikasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kesiapan dokumentasi audit pelanggan pada Bab 16 (IEC 60300-3-2, 2004, §6).</p>
  <h4>Kesalahan umum</h4><p>Membangun lima basis data terpisah yang tidak saling mengenal nomor referensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Dokumentasi dan Kesiapan Audit Pelanggan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntun cara menjaga catatan FRACAS agar selalu siap diperiksa oleh auditor eksternal maupun pelanggan utama tanpa kepanikan.</p>
  <details>
  <summary><h3>A. Hal pertama yang diperiksa auditor dalam sistem FRACAS</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan bukti paling dicari auditor pelanggan dalam 5 menit pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami fokus audit: prosedur tertulis, jejak tiket lengkap, ketepatan waktu, bukti verifikasi, dan konsistensi ECO.</p>
  <h4>Poin bahasan</h4><p>Auditor jarang mencari kesempurnaan tanpa pernah ada masalah; mereka justru memeriksa apakah ketika masalah terjadi, sistem Anda benar-benar menangkap, menganalisis, memperbaiki, dan memverifikasinya secara disiplin.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan audit; <em>sampling</em> tiket acak; keterlacakan menyeluruh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan dokumen Prosedur FRACAS &amp; Piagam FRB versi terbaru mudah diakses. 2. Ambil 5 tiket tertutup secara acak dan periksa apakah seluruh 6 bukti penutupan (Bab 7D) lengkap. 3. Pastikan semua tiket kritis terbuka punya rencana aksi bertenggat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Auditor pelanggan mengambil sampel acak #FR-112 dan puas melihat alur lengkap dari foto lapangan, keputusan FRB bertanggal, nomor ECO, hingga laporan uji 200 jam bebas gagal. Latihan: Temuan apa yang paling sering memicu ketidaksesuaian besar saat audit FRACAS?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit menyeluruh ISO 9001 klausul non-keandalan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil paket penutupan Bab 7D (MIL-HDBK-2155, 1995, §4.4 &amp; §5.5).</p>
  <h4>Kesalahan umum</h4><p>Baru sibuk merapikan tanda tangan dan mencari foto bukti dua hari sebelum jadwal audit tiba.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Prosedur Operasi Standar (SOP) FRACAS yang ringkas dan hidup</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan aturan main agar konsisten dijalankan siapa pun petugasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memuat 7 bagian inti: Tujuan, Ruang Lingkup, Definisi Gagal, Alur 4 Tahap, Peran FRB, SLA, dan Formulir.</p>
  <h4>Poin bahasan</h4><p>SOP 4–6 halaman berdiagram alur jelas jauh lebih sering dipatuhi daripada buku tebal 80 halaman yang hanya tersimpan di lemari.</p>
  <h4>Definisi &amp; notasi</h4><p>SOP FRACAS; diagram alur; tabel SLA.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar satu diagram alur 1 halaman yang memperlihatkan status tiket dari <em>Open</em> hingga <em>Closed</em>. 2. Lampirkan tabel definisi keparahan dan SLA tiap tingkat. 3. Perbarui dokumen minimal setahun sekali sesuai pelajaran lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengubah SOP tekstual 25 halaman menjadi 5 halaman berdiagram alur berwarna meningkatkan kepatuhan prosedur teknisi baru dari 60% menjadi 95%. Latihan: Bagian mana dari SOP FRACAS yang paling sering perlu dikoreksi setelah 6 bulan berjalan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan standar penulisan pengendalian dokumen korporat.</p>
  <h4>Keterkaitan</h4><p>Menyediakan acuan baku bagi audit internal Bab 16C (MIL-HDBK-2155, 1995, §4.4 &amp; §5.5).</p>
  <h4>Kesalahan umum</h4><p>Menulis SOP ideal yang sama sekali tidak sesuai dengan cara kerja nyata di lantai produksi.</p>
  </details>
  <details>
  <summary><h3>C. Melaksanakan audit internal mandiri setiap semester</h3></summary>
  <p><strong>Catatan:</strong> Menemukan celah dokumentasi lebih dulu sebelum ditemukan auditor pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan metode telusur balik (<em>forward &amp; backward trace</em>) pada 10 tiket sampel.</p>
  <h4>Poin bahasan</h4><p>Telusur maju: dari satu tiket gagal di gudang menuju ECO dan bukti verifikasi. Telusur mundur: dari satu revisi ECO kembali ke nomor FR pemicu dan notulen FRB.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit internal; <em>forward/backward trace</em>; temuan perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih 5 tiket tertutup acak dan 5 tiket terbuka tertua setiap 6 bulan. 2. Cek kelengkapan bukti, persetujuan FRB, dan kecocokan tanggal kronologi. 3. Perbaiki segera celah prosedur dan catat tren skor kelengkapan antar-semester.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit internal menemukan 2 dari 10 tiket lupa mencantumkan nomor seri efektif ECO — langsung diperbaiki dengan menambahkan kolom wajib sebelum audit pelanggan tiba. Latihan: Apa perbedaan <em>forward trace</em> dan <em>backward trace</em> dalam audit FRACAS?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit eksternal lembaga sertifikasi resmi.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan bukti audit di subbab 16D (MIL-HDBK-2155, 1995, §4.4 &amp; §5.5).</p>
  <h4>Kesalahan umum</h4><p>Menunjuk pemilik tiket untuk mengaudit kelengkapan berkasnya sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga integritas bukti saat menghadapi klaim atau pertanyaan pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan transparansi profesional tanpa membuka data rahasia pelanggan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan ringkasan kasus eksternal yang jelas, akurat, dan terbebas dari data pihak ketiga.</p>
  <h4>Poin bahasan</h4><p>Saat pelanggan menanyakan keamanan produknya karena insiden di tempat lain, menyajikan ringkasan teknis jujur beserta bukti ECO memperkuat kepercayaan jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlacakan eksternal; redaksi kerahasiaan; keakuratan fakta.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saring hanya data produk dan komponen yang relevan dengan pelanggan penanya. 2. Pastikan seluruh tanggal, angka uji, dan nomor ECO cocok 100% dengan arsip asli. 3. Jangan pernah mengubah atau mengedit riwayat tiket setelah disahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat pelanggan mempertanyakan ketahanan pompa batch baru, tim mengirimkan ringkasan 1 halaman berisi hasil verifikasi pasca-ECO tanpa membocorkan nama pelanggan lain. Latihan: Mengapa transparansi atas kegagalan yang sudah diperbaiki justru meningkatkan kredibilitas perusahaan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup nasihat hukum kontrak atau litigasi produk.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan kerahasiaan IEC 60300-3-2 (Bab 3D) (MIL-HDBK-2155, 1995, §4.4 &amp; §5.5).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan versi 'palsu rapi' laporan eksternal yang berbeda isinya dari log internal.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa kesiapan audit pelanggan (10 poin)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat verifikasi terakhir H−7 sebelum kedatangan auditor eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan dokumen, kuorum, tren KPI, SCAR vendor, dan integritas arsip.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa H−7 mengubah suasana audit dari menegangkan menjadi kesempatan membuktikan keunggulan disiplin rekayasa tim Anda.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist H−7; kesiapan arsip; pembaruan KPI.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan SOP FRACAS, Piagam FRB, dan notulen 3 bulan terakhir tersedia rapi. 2. Verifikasi 100% tiket keselamatan memiliki bukti penutupan penuh atau mitigasi aktif. 3. Pastikan grafik tren KPI dan status SCAR pemasok mutakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menjalankan checklist 10 poin pada H−7 memastikan 1 bukti verifikasi yang sempat terselip di folder teknisi segera diarsipkan sebelum auditor tiba. Latihan: Poin mana yang paling membutuhkan waktu bila baru dicek pada H−1?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan etika penerimaan tamu audit korporat.</p>
  <h4>Keterkaitan</h4><p>Menutup blok audit sebelum kajian jebakan umum Bab 17 (MIL-HDBK-2155, 1995, §4.4 &amp; §5.5).</p>
  <h4>Kesalahan umum</h4><p>Membuka folder arsip baru tepat ketika auditor duduk di ruang rapat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Jebakan Umum, Kematangan, dan Keberlanjutan FRACAS</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kegagalan paling sering yang mematikan sistem FRACAS setelah euforia peluncuran awal mereda.</p>
  <details>
  <summary><h3>A. Lima penyebab utama FRACAS mati suri di tahun kedua</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sinyal bahaya sebelum partisipasi tim turun ke nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lima jebakan: formulir rumit, FRB mandek, tidak ada umpan balik, fokus menyalahkan, dan backlog tak terkendali.</p>
  <h4>Poin bahasan</h4><p>Sistem FRACAS tidak pernah mati karena kurang canggihnya perangkat lunak; ia mati saat pelapor lapangan merasa tiket mereka hanya masuk ke 'lubang hitam' tanpa perbaikan nyata.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Black-hole reporting</em>; kelelahan FRB; tanda penurunan adopsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pantau jumlah tiket masuk tiap bulan; penurunan drastis mendadak bisa berarti staf berhenti melapor bukan mesin membaik. 2. Tutup minimal 1 masalah nyata yang terlihat tiap bulan. 3. Jaga konsistensi jadwal rapat FRB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika partisipasi pelapor turun 60% di bulan ke-8, tinjauan menemukan tidak ada satu pun balasan status dikirim ke operator selama 3 bulan; mengaktifkan ringkasan papan 'Sudah Diperbaiki' langsung menghidupkan kembali laporan. Latihan: Sinyal apa yang membedakan mesin membaik dari staf berhenti melapor?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori perubahan organisasi umum.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke rencana mitigasi kematangan di subbab 17B (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan jumlah tiket masuk secara otomatis sebagai prestasi besar keandalan.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari penumpukan backlog kronis dengan aturan triase tegas</h3></summary>
  <p><strong>Catatan:</strong> Memastikan jumlah tiket aktif selalu berada dalam kapasitas tim rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan batas WIP dan pengelompokan prioritas bulanan saat backlog membengkak.</p>
  <h4>Poin bahasan</h4><p>Backlog 200 tiket terbuka melumpuhkan semangat seluruh anggota FRB; memilah ulang secara jujur ke 'Kritis aktif', 'Pantau minor', dan 'Ditutup tanpa revisi beralasan' memulihkan kendali.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Backlog bankruptcy</em>; prioritas risiko; kapasitas tim.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bekukan pembuatan laporan duplikat untuk mode gagal yang sudah terbuka di tiket induk. 2. Tentukan maksimal 5–8 investigasi mendalam serentak. 3. Beri keterangan jujur 'risiko diterima/tidak diperbaiki' bagi item minor berbiaya tak sebanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan menggabungkan 45 tiket berulang ke 3 tiket induk dan menutup jujur 30 item kosmetik minor, backlog aktif langsung turun dari 110 menjadi 14 tiket fokus. Latihan: Mengapa menggabungkan tiket gejala sama ke satu tiket induk membantu analisis?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teori antrean matematis kompleks.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin aging tiket Bab 4D (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menimbun seluruh masalah kecil dan besar dalam satu antrean datar tanpa prioritas.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali perbedaan penutupan administratif vs penutupan teknis sejati</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar statistik penutupan tidak menipu pengambilan keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiket yang ditutup dengan bukti fisik terhadap yang ditutup karena kehabisan waktu.</p>
  <h4>Poin bahasan</h4><p>Penutupan administratif tanpa perubahan fisik hanya menggeser angka di layar; keandalan produk di tangan pelanggan tidak berubah sedikit pun.</p>
  <h4>Definisi &amp; notasi</h4><p>Penutupan semu; verifikasi sejati; audit kualitas penutupan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa acak 5 tiket berstatus <em>Closed</em> setiap bulan. 2. Hitung persentase tiket yang benar-benar mengubah desain/proses/alat (bukan sekadar penggantian sama). 3. Kembalikan tiket penutupan semu ke status <em>Open</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat audit acak menemukan 40% penutupan hanya menulis 'suku cadang diganti baru', FRB segera menetapkan aturan wajib menyebut 'nomor ECO atau alasan tidak ada revisi'. Latihan: Contoh kata kunci apa dalam kolom solusi yang menandakan penutupan administratif?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit keuangan internal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengawasan Goodhart's Law Bab 11E (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Merayakan tingkat penutupan 100% tanpa memeriksa mutu perbaikan di dalamnya.</p>
  </details>
  <details>
  <summary><h3>D. Menilai tingkat kematangan FRACAS organisasi (Level 1–4)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan target peningkatan paling masuk akal untuk 12 bulan ke depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai rubrik 4 tahap: Ad-hoc (log kertas), Terstruktur (form+FRB), Tertutup (verifikasi+ECO), dan Prediktif (terhubung FMEA/RAM).</p>
  <h4>Poin bahasan</h4><p>Setiap naik satu tingkat membawa peningkatan nyata pada kecepatan penutupan, keterlacakan audit, dan kepuasan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rubrik kematangan; peta jalan tahunan; target realistis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi praktik saat ini pada 4 aspek: pelaporan, FRB, verifikasi, dan integrasi desain. 2. Pilih 1 celah terlemah untuk diperbaiki dalam 90 hari mendatang. 3. Ulangi penilaian setiap akhir tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Organisasi yang berhasil naik dari Level 2 ke Level 3 (menambah verifikasi uji dan tautan ECO) umumnya memangkas tingkat kerusakan berulang di bawah 10%. Latihan: Di level berapa proses pelaporan kegagalan di tempat kerja Anda sekarang?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar kematangan CMMI penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi menuju sintesis akhir Bab 18 (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mencoba melompat langsung dari Level 1 ke otomasi IoT penuh Level 4 dalam satu bulan.</p>
  </details>
  <details>
  <summary><h3>E. Mempertahankan dukungan pimpinan lewat laporan dampak berulang</h3></summary>
  <p><strong>Catatan:</strong> Menjamin alokasi waktu teknisi untuk rapat FRB tidak dipotong saat jadwal sibuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan langsung kegiatan FRACAS dengan target waktu henti, biaya garansi, dan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Pemimpin selalu melindungi aktivitas yang terbukti memangkas biaya besar dan melindungi reputasi pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sponsor manajemen; komunikasi nilai; ritme tinjauan kuartalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kirim ringkasan setengah halaman berisi 3 kemenangan biaya/keamanan terbesar setiap kuartal. 2. Ajak sponsor manajemen menghadiri 15 menit rapat FRB setahun dua kali untuk melihat disiplin tim. 3. Tandai risiko besar yang butuh dukungan anggaran secara jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat rotasi manajer pabrik baru dan beban produksi puncak, laporan tren tahunan yang menunjukkan 18 jam henti tak terencana berhasil dicegah langsung mempertahankan alokasi wajib 1 jam/minggu untuk rapat FRB. Latihan: Sebutkan 1 kesalahan komunikasi yang membuat manajemen menganggap FRB membuang waktu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan strategi lobi organisasi.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan keberlanjutan sebelum bab sintesis akhir (Bab 18) (O'Connor &amp; Kleyner, 2012, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menghentikan laporan pencapaian ke manajemen begitu sistem dianggap 'sudah berjalan otomatis'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Aksi, dan Pustaka Otoritatif FRACAS</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh tahapan FRACAS menjadi satu ringkasan kerja sekaligus merujuk standar primer resmi.</p>
  <details>
  <summary><h3>A. Peta lengkap satu halaman alur FRACAS tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh Bab 1–17 dalam satu urutan operasional mudah diingat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan: Deteksi/Lapor → Triase/Karantina → Analisis → FRB → Tindakan/ECO → Verifikasi → Pantau 90 Hari.</p>
  <h4>Poin bahasan</h4><p>Peta tunggal ini bisa ditempel di ruang rapat atau panduan saku teknisi untuk menjaga seluruh departemen bergerak dengan irama yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop tertutup 7 langkah; penanggung jawab; bukti keluar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan peta ini untuk memetakan status setiap tiket aktif di papan FRB. 2. Pastikan tidak ada tiket yang melompati gerbang FRB maupun gerbang verifikasi. 3. Tautkan setiap langkah ke standar SLA internal Anda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaruh label warna 7 tahap di papan digital memungkinkan siapa pun mengetahui dalam 3 detik di mana sebuah tiket kritis sedang tertahan. Latihan: Tahap mana pada peta tersebut yang paling menentukan apakah masalah akan kambuh atau tidak?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang detail prosedur teknis tiap bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menyintesis keseluruhan Blueprint Buku 09 (MIL-HDBK-2155, 1995; IEC 60300-3-2, 2004).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penutupan tiket terjadi di tahap 'Tindakan Terpasang' tanpa melewati tahap 'Verifikasi'.</p>
  </details>
  <details>
  <summary><h3>B. Rencana aksi 30 hari pertama menerapkan FRACAS di tim Anda</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan jadwal praktis bagi tim kecil yang ingin langsung memulai minggu ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi target menjadi Minggu 1 (kamus &amp; form), Minggu 2 (karantina &amp; latihan), Minggu 3 (FRB perdana), Minggu 4 (metrik &amp; evaluasi).</p>
  <h4>Poin bahasan</h4><p>Langkah kecil yang disiplin menghasilkan hasil terukur jauh lebih cepat daripada menunggu proyek transformasi digital satu tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Rencana 30 hari; eksekusi bertahap; proyek perintis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Minggu 1: tetapkan 11 kolom wajib dan daftar 15 mode gagal awal. 2. Minggu 2: sediakan rak karantina label merah dan latih operator foto bukti. 3. Minggu 3: adakan rapat FRB 45 menit pertama memilih 3 masalah teratas. 4. Minggu 4: terbitkan dasbor perdana dan pantau usia tiket.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah 30 hari, tim sudah memiliki satu basis data tiket bersih, rak karantina rapi, dan minimal 2 tindakan korektif nyata yang sedang diverifikasi. Latihan: Tentukan tanggal rapat FRB perdana 45 menit Anda minggu depan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan jadwal migrasi ERP skala perusahaan.</p>
  <h4>Keterkaitan</h4><p>Memudahkan adopsi praktis langsung dari buku (MIL-HDBK-2155, 1995; IEC 60300-3-2, 2004).</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan seluruh 30 hari pertama hanya untuk merancang warna formulir tanpa mencatat satu pun tiket nyata.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan batas cakupan dan hubungan dengan buku tetangga</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas posisi Buku 09 di dalam seri Rekayasa Terapan dan Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan perbedaan fokus antara Buku 08 (Pertumbuhan), Buku 09 (FRACAS), Buku 12 (RCA), Buku 18 (Taksonomi), dan Buku 20 (RCM/CMMS).</p>
  <h4>Poin bahasan</h4><p>Pembaca yang paham batas tiap buku dapat segera membuka rujukan yang tepat tanpa mengulang pencarian atau membingungkan tim.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta seri; batas disiplin; sinergi dokumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buka Buku 08 untuk menghitung kurva Duane dan Crow-AMSAA. 2. Buka Buku 09 untuk tata kelola tiket, FRB, ECO, dan audit FRACAS. 3. Buka Buku 12 untuk metode fasilitasi 5-Why/Ishikawa. 4. Buka Buku 18 untuk taksonomi kegagalan dan Buku 20 untuk RCM/CMMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika seorang teknisi menemukan kegagalan berulang di CMMS (Buku 20), ia melaporkannya ke FRACAS (Buku 09), membedahnya dengan 5-Why (Buku 12), lalu memantau penurunan laju gagal di Crow-AMSAA (Buku 08). Latihan: Buku mana yang Anda buka bila ingin menyiapkan piagam kerja FRB?</p>
  <h4>Batas Cakupan</h4><p>Isi rinci buku tetangga berada di berkas blueprint masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan yang konsisten sejak awal berkas (MIL-HDBK-2155, 1995; IEC 60300-3-2, 2004).</p>
  <h4>Kesalahan umum</h4><p>Mencampur seluruh fungsi statistik, RCA, dan jadwal perawatan harian dalam satu dokumen raksasa.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa etika dan integritas pelaporan keandalan</h3></summary>
  <p><strong>Catatan:</strong> Meneguhkan komitmen kejujuran data sebagai fondasi utama keselamatan dan mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan 4 prinsip: laporkan semua fakta, pisahkan opini, lindungi pelapor, dan tolak penutupan palsu.</p>
  <h4>Poin bahasan</h4><p>FRACAS yang sehat bergantung penuh pada kepercayaan: manajemen percaya angka yang dilaporkan jujur, dan operator percaya laporan mereka membawa perbaikan aman bukan sanksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Integritas data; perlindungan pelapor; keselamatan utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lindungi identitas pelapor dalam diskusi sensitif bila diperlukan. 2. Dokumentasikan seluruh kegagalan abu-abu dengan bukti objektif. 3. Eskalasi langsung setiap temuan berpotensi bahaya nyawa tanpa menunggu jadwal rapat mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aturan 'isu keselamatan langsung eskalasi dalam 2 jam' mencegah penundaan 6 hari menunggu rapat FRB rutin mingguan. Latihan: Apa konsekuensi jangka panjang bila manajemen menuntut grafik 'nol masalah' secara tidak realistis?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan peraturan hukum ketenagakerjaan umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola FRB Bab 5 dan kesiapan audit Bab 16 (MIL-HDBK-2155, 1995; IEC 60300-3-2, 2004).</p>
  <h4>Kesalahan umum</h4><p>Mengubah angka kegagalan historis agar sesuai dengan target bonus tahunan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar istilah kunci (glosarium ringkas) untuk tim lintas fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan bahasa antara operator lapangan, teknisi, perancang, dan pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan definisi operasional singkat istilah utama FRACAS.</p>
  <h4>Poin bahasan</h4><p>Glosarium ringkas menghindari salah pengertian saat rapat gabungan FRB atau saat membaca laporan pemasok internasional.</p>
  <h4>Definisi &amp; notasi</h4><p>FR, FRB, ECO, SCAR, NFF, CND, Containment, SLA, Read-across, WIP, RTM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan istilah standar yang sama di formulir, SOP, dan notulen rapat. 2. Jelaskan singkatan asing pada pelatihan pertama operator baru. 3. Simpan glosarium satu halaman di halaman pembuka panduan internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyamakan arti 'NFF' (diuji ulang normal tanpa ditemukan cacat fisik) vs 'CND' (gejala langka tak berhasil direproduksi) menghapus kebingungan statistik pada rapat kuartalan. Latihan: Jelaskan perbedaan singkat antara <em>Containment</em> dan <em>Corrective Action</em>.</p>
  <h4>Batas Cakupan</h4><p>Definisi lengkap istilah keandalan internasional dirujuk ke IEC 60050-191.</p>
  <h4>Keterkaitan</h4><p>Menyediakan acuan cepat bagi pembaca pemula maupun praktisi (MIL-HDBK-2155, 1995; IEC 60300-3-2, 2004).</p>
  <h4>Kesalahan umum</h4><p>Memakai singkatan berbeda untuk konsep sama di tiap departemen.</p>
  </details>
  <details>
  <summary><h3>F. Pustaka rujukan otoritatif untuk pendalaman sistem FRACAS</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh praktik buku ke standar internasional dan buku ajar tepercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum peran masing-masing referensi utama di Daftar Pustaka Utama.</p>
  <h4>Poin bahasan</h4><p>Gunakan <strong>MIL-HDBK-2155 (1995, Notice 2 2019)</strong> sebagai acuan inti alur loop tertutup FRACAS, FRB, karantina, dan penutupan; <strong>IEC 60300-3-2 (2004)</strong> untuk pengumpulan data keandalan lapangan; <strong>MIL-STD-785B (1980)</strong> untuk integrasi program keandalan; dan <strong>O'Connor &amp; Kleyner (2012)</strong> untuk konteks rekayasa keandalan praktis.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar primer; keterlacakan sumber; pemutakhiran berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rujuk versi standar terbaru saat menyusun klausul kontrak dengan pelanggan global. 2. Sesuaikan (<em>tailor</em>) kedalaman formulir agar tetap lincah dipakai tim lapangan. 3. Perbarui panduan internal sejalan dengan perkembangan sistem informasi perusahaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengacu langsung ke MIL-HDBK-2155 memastikan prosedur karantina barang rusak dan persetujuan FRB Anda langsung dikenali auditor internasional. Latihan: Standar mana yang paling tepat dirujuk saat merancang kamus pengumpulan data jam operasi dari pelanggan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan daftar jurnal akademik berbayar.</p>
  <h4>Keterkaitan</h4><p>Menutup Blueprint Buku 09 dan mengantar ke Daftar Pustaka Utama.</p>
  <h4>Kesalahan umum</h4><p>Menyusun prosedur FRACAS hanya dari ingatan tanpa memeriksa panduan baku MIL-HDBK-2155 atau IEC 60300-3-2.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>U.S. Department of Defense. (1995).</strong> <em>MIL-HDBK-2155: Failure Reporting, Analysis and Corrective Action System</em> (Notice 2 Validation, 2019). <a href="https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=207200">https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=207200</a></li>
  <li><strong>IEC. (2004).</strong> <em>IEC 60300-3-2:2004 — Dependability management — Part 3-2: Application guide — Collection of dependability data from the field</em>. Geneva: International Electrotechnical Commission. <a href="https://webstore.iec.ch/en/publication/1301">https://webstore.iec.ch/en/publication/1301</a></li>
  <li><strong>U.S. Department of Defense. (1980).</strong> <em>MIL-STD-785B: Reliability Program for Systems and Equipment Development and Production</em>. <a href="https://www.dsiintl.com/wp-content/uploads/2017/04/MIL-STD-785B-15-Sept-1980.pdf">https://www.dsiintl.com/wp-content/uploads/2017/04/MIL-STD-785B-15-Sept-1980.pdf</a></li>
  <li><strong>O'Connor, P. D. T., &amp; Kleyner, A. V. (2012).</strong> <em>Practical Reliability Engineering</em> (5th ed.). Chichester: John Wiley &amp; Sons. ISBN <code>978-1-119-96409-4</code>. <a href="https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/practical-reliability-engineering-5th-edition-p-9781119964094">https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/practical-reliability-engineering-5th-edition-p-9781119964094</a></li>
</ol>
