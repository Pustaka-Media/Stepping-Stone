<h1>Investigasi Kecelakaan Listrik: Root Cause Analysis</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Metode 5-Why dan fishbone; human factor; unsafe condition; near-miss reporting; standar ILO dan OSHA; laporan investigasi; serta analisis akar masalah (Swiss Cheese Model, HFACS, Fault Tree, Change Analysis, dan CAPA berbasis Hierarki Pengendalian NIOSH). <strong>TIDAK membahas</strong> regulasi K3 Indonesia (dibahas di bidang 02 TEKNIK MESIN, rumpun K3 dan Ergonomi Industri), fisiologi sengatan listrik dan luka bakar Joule (Buku 16), perhitungan energi insiden dan batas <em>arc flash</em> IEEE 1584 (Buku 17), spesifikasi APD listrik dan pakaian <em>arc-rated</em> (Buku 18), prosedur langkah demi langkah Lockout/Tagout (Buku 19), maupun izin kerja bertegangan (<em>Hot Work Permit</em>, Buku 20).</p>

<details>
<summary><h2>Bab 1: Kerangka Konsep Kecelakaan Listrik dan Kegagalan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menetapkan fondasi filosofi investigasi kecelakaan listrik berbasis sistem, bukan pencarian kambing hitam. Fokus diarahkan pada pembedaan gejala, penyebab langsung, kondisi laten, dan akar masalah yang dapat dikoreksi secara permanen.</p>

  <details>
  <summary><h3>A. Taksonomi Insiden Kelistrikan dan Spektrum Keparahan</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan spektrum kejadian kelistrikan dari kondisi tidak aman hingga fatalitas sebagai dasar prioritas investigasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kategori insiden listrik menurut tingkat kerugian aktual dan potensi keparahannya agar sumber daya investigasi dialokasikan secara proporsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan istilah kecelakaan (accident), insiden (incident), dan kejadian nyaris celaka (near-miss) dalam literatur ILO.</li>
    <li>Kategorisasi dampak: cedera fatal, cedera hilang hari kerja (LTI), perawatan medis, pertolongan pertama, dan kerusakan peralatan.</li>
    <li>Konsep kerugian tak langsung seperti gangguan produksi, kerusakan reputasi, dan biaya investigasi pascakejadian.</li>
    <li>Kriteria eskalasi investigasi berdasarkan kombinasi keparahan aktual dan potensi maksimum yang mungkin terjadi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Insiden didefinisikan ISO 45001 sebagai kejadian yang timbul dari atau dalam perjalanan kerja yang mengakibatkan atau dapat mengakibatkan cedera dan gangguan kesehatan; kecelakaan merupakan subhimpunan insiden yang menghasilkan kerugian nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan kedalaman investigasi menggunakan matriks sederhana: Skor Prioritas = Keparahan Aktual (1–5) × Potensi Maksimum (1–5); nilai ≥ 12 memicu tim investigasi penuh lintas disiplin.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah relai proteksi gagal trip saat uji beban tanpa melukai teknisi (aktual = 1), tetapi memiliki potensi busur listrik energi tinggi (potensi = 5). Hitung skor prioritas: $1 \times 5 = 5$ untuk kerusakan langsung, atau gunakan aturan eskalasi <em>High-Potential</em> bila potensi ≥ 4. Latihan: klasifikasikan 4 kejadian fiktif panel distribusi ke matriks tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas klasifikasi dan taksonomi investigasi insiden; tidak membahas mekanisme fisiologi sengatan listrik atau luka bakar Joule (dibahas pada Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemilihan ambang pelaporan pada Bab 2 dan penentuan tingkat kedalaman analisis RCA pada Bab 15. Sumber: [S1] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan investigasi kejadian minor dengan insiden berpotensi fatal sehingga tim kehabisan waktu untuk isu risiko rendah dan melewatkan ancaman sistemik.</p>
  </details>

  <details>
  <summary><h3>B. Energi Listrik sebagai Sumber Bahaya dalam Rantai Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Memosisikan pelepasan energi listrik tak terkendali sebagai peristiwa puncak (top event) yang harus ditelusuri ke hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan insiden listrik melalui perspektif pelepasan energi dan kegagalan penghalang (energy-barrier model) untuk menata ruang lingkup investigasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep bahaya energi listrik: arus AC/DC, tegangan tinggi, energi tersimpan kapasitor, dan sumber umpan balik (backfeed).</li>
    <li>Pemisahan peristiwa kehilangan kendali energi dari konsekuensi cedera atau kerusakan aset.</li>
    <li>Identifikasi titik pelepasan energi pada sistem distribusi, kontrol, serta panel pencahayaan.</li>
    <li>Peran energi sekunder (mekanik pegas pemutus tenaga, panas, tekanan gas) dalam rangkaian kecelakaan listrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Model energi-penghalang (Haddon) memandang cedera terjadi ketika penghalang gagal menahan transfer energi listrik melebihi ambang ketahanan tubuh atau peralatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan rantai kejadian dengan 4 kolom: (1) Sumber energi teridentifikasi, (2) Penghalang primer/sekunder yang seharusnya menahan, (3) Mekanisme kegagalan penghalang, (4) Energi yang mencapai penerima.</p>
  <h4>Contoh &amp; latihan</h4><p>Kapasitor bank 480 V dengan daya reaktif 50 kvar masih menyimpan energi setelah pemutus utama dibuka karena resistor pengosongan terbuka. Energi tersimpan awal dihitung $E = \frac{1}{2}CV^2$. Untuk $C = 578\,\mu\text{F}$ dan $V = 679\,\text{V}$ puncak, $E \approx 133\,\text{J}$. Latihan: susun tabel energi-penghalang untuk kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus fisika IEEE 1584-2018 energi insiden <em>arc flash</em> (dibahas pada Buku 17) maupun kurva fibrilasi IEC 60479-1 (Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemetaan sumber energi dengan pengamatan bukti fisik pada Bab 6 dan <em>barrier analysis</em> Swiss Cheese pada Bab 13. Sumber: [S1] [S4] [S8].</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke kesimpulan penyebab tanpa memverifikasi seluruh sumber energi aktif maupun tersimpan yang berkontribusi.</p>
  </details>

  <details>
  <summary><h3>C. Kegagalan Aktif vs Kondisi Laten dalam Operasi Kelistrikan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tindakan sesaat di garis depan dengan kelemahan tersembunyi yang sudah lama tertanam di dalam sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pasangan kegagalan aktif dan kondisi laten pada sebuah kasus gangguan listrik industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik kegagalan aktif (active failures): terjadi sesaat sebelum insiden dan berdampak langsung.</li>
    <li>Karakteristik kondisi laten (latent conditions): dorman berminggu-minggu hingga bertahun-tahun dalam desain, pemeliharaan, atau kebijakan.</li>
    <li>Analogi patogen residen yang menunggu pemicu situasional untuk menimbulkan kegagalan sistem.</li>
    <li>Mengapa perbaikan yang hanya menargetkan kegagalan aktif tidak mencegah terulangnya kejadian serupa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Menurut Reason (1990), kegagalan aktif dilakukan oleh operator garis depan (kesalahan atau pelanggaran), sedangkan kondisi laten lahir dari keputusan manajerial, pengadaan, atau desain sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah menemukan tindakan pemicu, ajukan dua pertanyaan wajib: (a) Kondisi lingkungan atau peralatan apa yang mempermudah tindakan itu? (b) Keputusan organisasi terdahulu apa yang membiarkan kondisi itu bertahan?</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang teknisi salah menutup sakelar pemisah feeder yang masih berpemeliharaan (kegagalan aktif). Audit mengungkap label panel buram selama 14 bulan, tidak ada <em>interlock</em> mekanis, dan revisi gambar satu garis tertunda 2 proyek (tiga kondisi laten). Latihan: pisahkan 6 temuan lapangan ke dua kolom tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pengkodean rinci empat lapisan psikologis HFACS dipelajari lebih lanjut pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Berperan langsung dalam penyusunan diagram Swiss Cheese pada Bab 13 dan perancangan tindakan korektif sistemik pada Bab 17. Sumber: [S11] [S12].</p>
  <h4>Kesalahan umum</h4><p>Menganggap kondisi laten yang sudah lama ada sebagai hal wajar (<em>normalization of deviance</em>) sehingga tidak dicatat sebagai temuan investigasi.</p>
  </details>

  <details>
  <summary><h3>D. Pembedaan Gejala, Penyebab Langsung, dan Akar Masalah</h3></summary>
  <p><strong>Catatan:</strong> Memberikan disiplin terminologi agar tim investigasi tidak berhenti pada penyebab permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji suatu pernyataan kausal untuk memastikan apakah sudah mencapai level akar masalah (root cause) atau masih berupa gejala/penyebab langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala (symptom): manifestasi akhir seperti sekering putus, MCB trip, atau asap keluar dari panel.</li>
    <li>Penyebab langsung (direct/immediate cause): kondisi atau tindakan paling dekat dengan pelepasan energi.</li>
    <li>Faktor kontributor (contributing factor): kondisi pendukung yang memperbesar peluang atau dampak insiden.</li>
    <li>Akar masalah (root cause): kelemahan sistem manajemen paling mendasar yang apabila dihilangkan akan mencegah kejadian berulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>OSHA mendefinisikan akar masalah sebagai faktor sistemik yang dapat dikendalikan manajemen dan jika dikoreksi secara efektif mampu mencegah terulangnya insiden serupa di lokasi lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemilahan taksonomi empat lapis secara berurutan: (1) catat <em>Gejala</em> sebagai manifestasi akhir gangguan (misal trip proteksi atau asap), (2) pisahkan <em>Penyebab Langsung</em> berupa kontak atau pelepasan energi, (3) kelompokkan <em>Faktor Kontributor</em> fisik/lingkungan/beban, dan (4) rumuskan hipotesis <em>Akar Masalah</em> pada proses manajemen; uji kelayakan formal (<em>Three-Question Test</em> OSHA) dibahas lengkap di Bab 16.D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pernyataan 'isolasi kabel meleleh' adalah gejala; 'sambungan baut terminal longgar' adalah penyebab langsung; 'tidak ada jadwal pengecekan torsi dan termografi pada prosedur pemeliharaan preventif' adalah akar masalah. Latihan: tingkatkan 3 pernyataan dangkal menjadi akar masalah teruji.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format tabel laporan akhir (dibahas pada Bab 18) atau teknik percabangan 5-Why secara teknis (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi filter logika utama bagi Bab 11 (5-Why), Bab 12 (Fishbone), dan Bab 16 (Pengujian Hipotesis). Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menulis 'kurang hati-hati' atau 'human error' sebagai akar masalah akhir tanpa menelusuri mengapa kesalahan tersebut dimungkinkan oleh sistem.</p>
  </details>

  <details>
  <summary><h3>E. Posisi Investigasi dalam Siklus ISO 45001 Klausul 10.2</h3></summary>
  <p><strong>Catatan:</strong> Menautkan aktivitas investigasi kecelakaan ke dalam kerangka kerja sistem manajemen K3 internasional yang terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan langkah investigasi lapangan terhadap persyaratan dokumentasi, tinjauan risiko, dan tindakan korektif ISO 45001:2018 klausul 10.2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanggung jawab reaksi tepat waktu untuk mengendalikan insiden dan menangani konsekuensi awal.</li>
    <li>Kewajiban melibatkan pekerja dan perwakilan pekerja dalam evaluasi penyebab serta pencegahan.</li>
    <li>Kaitan antara temuan investigasi dengan tinjauan ulang penilaian risiko (klausul 6.1.2) dan <em>management of change</em> (klausul 8.1.3).</li>
    <li>Retensi informasi terdokumentasi sebagai bukti tindakan korektif beserta evaluasi efektivitasnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Klausul 10.2 ISO 45001:2018 mewajibkan organisasi mengevaluasi kebutuhan tindakan untuk menghilangkan akar masalah insiden agar tidak terulang di tempat kejadian maupun di area kerja lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laksanakan 6 tahap berurutan: (1) Respons &amp; pengendalian awal, (2) Investigasi bersama pekerja, (3) Penentuan akar masalah &amp; cek kejadian serupa, (4) Tinjau ulang asesmen risiko, (5) Terapkan tindakan sesuai hierarki kontrol, (6) Verifikasi efektivitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah panel distribusi 20 kV mengalami percikan internal saat penutupan. Mengikuti klausul 10.2, tim memeriksa seluruh 7 panel sejenis di pabrik dalam 48 jam untuk memastikan tidak ada ketidaksesuaian yang sama. Latihan: susun daftar periksa audit singkat kepatuhan klausul 10.2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup regulasi K3 Indonesia maupun kewajiban audit kementerian lokal (dibahas di Bidang 02 Teknik Mesin, rumpun K3 dan Ergonomi Industri).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan CAPA berbasis hierarki kontrol pada Bab 17 dan retensi arsip pada Bab 18. Sumber: [S10].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan aset sejenis (<em>horizontal deployment</em>) sehingga insiden serupa terulang di gedung atau lini produksi lain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Pelaporan, Pencatatan, dan Klasifikasi Awal Insiden</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan pelaporan internal dan eksternal berbasis standar OSHA 29 CFR 1904 serta panduan ILO. Penekanan diletakkan pada akurasi tenggat waktu dan pembedaan kejadian yang wajib dicatat vs wajib dilaporkan segera.</p>

  <details>
  <summary><h3>A. Kriteria Pencatatan Umum OSHA 29 CFR 1904.7</h3></summary>
  <p><strong>Catatan:</strong> Memahami ambang batas kejadian kelistrikan yang wajib masuk ke dalam buku catatan cedera kerja (OSHA 300 Log).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu cedera atau paparan sengatan listrik termasuk <em>recordable case</em> menurut 29 CFR 1904.7.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam kriteria umum pencatatan: kematian, hari tidak bekerja, pembatasan/alih tugas, perawatan medis melampaui P3K, kehilangan kesadaran, dan diagnosis signifikan.</li>
    <li>Perlakuan khusus kehilangan kesadaran akibat sengatan listrik meski hanya berlangsung beberapa detik.</li>
    <li>Batas penghitungan maksimum 180 hari kalender untuk kehilangan hari kerja atau pembatasan tugas.</li>
    <li>Pembedaan tindakan pertolongan pertama (first aid) versus perawatan medis (medical treatment) pada luka bakar listrik ringan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Recordable incident</em> adalah kejadian terkait kerja yang memenuhi salah satu kriteria umum OSHA 29 CFR 1904.7 dan harus dicatat dalam Formulir 300 dalam waktu 7 hari kalender sejak diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga gerbang berurutan: (1) Apakah terkait pekerjaan (<em>work-related</em>)? (2) Apakah merupakan kasus baru? (3) Apakah memenuhi minimal satu dari enam kriteria umum 1904.7? Jika semua 'ya', catat ke Log 300.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi terkena sengatan 230 V, sempat pingsan 15 detik, lalu kembali sadar dan observasi UGD menyatakan EKG normal. Karena ada kehilangan kesadaran akibat kerja, kasus tetap wajib dicatat (<em>recordable</em>). Latihan: uji 5 skenario luka listrik terhadap aturan 1904.7.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada standar pelaporan OSHA internasional sebagai referensi teknis; tidak membahas formulir pelaporan Jamsostek/BPJS atau UU K3 nasional.</p>
  <h4>Keterkaitan</h4><p>Menjadi data input perhitungan metrik TRIR dan DART pada Bab 19. Sumber: [S5].</p>
  <h4>Kesalahan umum</h4><p>Tidak mencatat insiden kehilangan kesadaran sesaat karena pekerja tidak dirawat inap atau kembali bekerja pada shift berikutnya.</p>
  </details>

  <details>
  <summary><h3>B. Tenggat Pelaporan Berat OSHA 29 CFR 1904.39</h3></summary>
  <p><strong>Catatan:</strong> Menguasai batas waktu 8 jam dan 24 jam untuk pelaporan fatalitas dan cedera berat ke otoritas keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dimulainya arloji pelaporan (<em>reporting clock</em>) dan mengidentifikasi informasi wajib saat melapor ke OSHA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban pelaporan fatalitas dalam 8 jam apabila kematian terjadi dalam 30 hari sejak insiden kerja.</li>
    <li>Kewajiban pelaporan dalam 24 jam untuk rawat inap formal (<em>in-patient hospitalization</em>), amputasi, dan kehilangan mata.</li>
    <li>Kapan arloji pelaporan mulai berjalan: saat pemberi kerja atau agennya mengetahui sifat kejadian terkait kerja.</li>
    <li>Delapan elemen informasi wajib laporan (nama fasilitas, lokasi, waktu, jenis kejadian, jumlah dan nama pekerja, kontak, serta ringkasan singkat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Di bawah 29 CFR 1904.39, <em>in-patient hospitalization</em> adalah penerimaan resmi ke unit rawat inap rumah sakit atau klinik untuk perawatan atau pengobatan—bukan kunjungan UGD semata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas waktu pelaporan: $\text{Deadline} = t_{\text{diketahui}} + 8\,\text{jam}$ (fatalitas) atau $t_{\text{diketahui}} + 24\,\text{jam}$ (rawat inap/amputasi/kehilangan mata). Gunakan kanal telepon 1-800-321-OSHA atau portal daring.</p>
  <h4>Contoh &amp; latihan</h4><p>Insiden ledakan panel terjadi Selasa pukul 10.00; pekerja dilarikan ke UGD dan resmi masuk ruang rawat inap luka bakar pukul 14.30; supervisor menerima konfirmasi admisi pukul 15.00. Batas akhir lapor 24 jam adalah Rabu pukul 15.00. Latihan: hitung tenggat untuk 3 skenario penemuan tertunda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbedaan penalti spesifik tiap negara bagian AS di luar aturan federal 1904.39.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan protokol pengamanan TKP segera pada Bab 4 dan pemberitahuan manajemen awal. Sumber: [S6].</p>
  <h4>Kesalahan umum</h4><p>Menunggu hasil investigasi lengkap selesai sebelum melapor sehingga melewati batas 8 atau 24 jam yang ditetapkan.</p>
  </details>

  <details>
  <summary><h3>C. Observasi Diagnostik vs Rawat Inap Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kasus rawat inap untuk observasi jantung pascasengatan dengan perawatan formal yang wajib dilaporkan segera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi status admisi rumah sakit melalui dokumen medis resmi untuk kepatuhan pencatatan dan pelaporan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa evaluasi medis pascasengatan sering memanfaatkan pemantauan EKG di ruang observasi selama 6–24 jam.</li>
    <li>Aturan OSHA 1904.39(b)(10): rawat inap murni untuk observasi atau tes diagnostik tidak memicu pelaporan 24 jam.</li>
    <li>Kondisi saat observasi berubah menjadi rawat inap pengobatan (misalnya pemberian terapi infus atau debridemen luka).</li>
    <li>Perbedaan status pelaporan langsung (1904.39) vs pencatatan Log 300 (1904.7) untuk kasus yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penentuan status rawat inap berada pada otoritas fasilitas kesehatan (catatan admisi resmi), bukan perkiraan subjektif pengawas perusahaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfirmasikan tiga hal ke tim medis/HR: (1) Status pasien <em>observation</em> atau <em>in-patient admission</em>, (2) Jenis tindakan yang diberikan (diagnostik saja atau terapi), (3) Apakah perubahan status terjadi dalam jendela 24 jam pascainsiden.</p>
  <h4>Contoh &amp; latihan</h4><p>Pekerja listrik dirawat 18 jam di unit observasi untuk pemantauan aritmia tanpa obat terapi maupun tindakan bedah, lalu dipulangkan. Kasus tidak wajib lapor 24 jam di bawah 1904.39, tetapi tetap dievaluasi untuk pencatatan Log 300 bila terkait kehilangan kesadaran atau resep medis. Latihan: bedakan 4 skenario UGD/rawat inap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata laksana klinis aritmia atau terapi medis luka bakar listrik.</p>
  <h4>Keterkaitan</h4><p>Mendukung akurasi data insiden sebelum analisis tren tahunan pada Bab 19. Sumber: [S5] [S6].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan secara otomatis bahwa setiap pekerja yang menginap di rumah sakit wajib dilaporkan sebagai rawat inap berat tanpa memeriksa status observasi.</p>
  </details>

  <details>
  <summary><h3>D. Panduan ILO untuk Notifikasi, Pencatatan, dan Klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pendekatan ILO yang bersifat global dengan praktik industri untuk memperluas cakupan pencatatan melampaui cedera pekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kerangka <em>recording, notification,</em> dan <em>investigation</em> ILO guna membangun sistem pelaporan internal yang seragam lintas lokasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga pilar sistem ILO (Code of Practice 1996 / Panduan 2025): pencatatan internal, notifikasi ke otoritas, dan investigasi.</li>
    <li>Cakupan kejadian wajib catat menurut ILO: kecelakaan kerja, penyakit akibat kerja, <em>dangerous occurrences</em>, dan <em>commuting accidents</em>.</li>
    <li>Penggunaan kode klasifikasi standar untuk bagian tubuh, jenis cedera, sumber bahaya listrik, dan jenis kontak.</li>
    <li>Prinsip kerahasiaan data medis dan perlindungan pelapor dalam panduan pemberi kerja ILO.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ILO mendefinisikan <em>dangerous occurrence</em> sebagai kejadian yang mudah dikenali dan memiliki potensi menyebabkan cedera atau penyakit berat meski tidak menimbulkan korban jiwa atau cedera aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Standarisasi formulir laporan awal ILO memuat: identitas lokasi, waktu kejadian, uraian kronologi awal, peralatan terlibat, kategori kejadian (<em>injury/dangerous occurrence/near-miss</em>), dan tindakan darurat pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Terjadi hubung singkat tiga fasa di ruang panel utama saat ruangan kosong, menghancurkan kubikel tetapi tanpa korban. Dalam kerangka ILO, ini dicatat sebagai <em>dangerous occurrence</em> dan memicu notifikasi serta investigasi penuh. Latihan: rancang kode klasifikasi internal untuk 5 jenis kejadian listrik.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada prinsip panduan teknis ILO internasional; implementasi hukum nasional diatur di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep <em>near-miss</em> dan kejadian nyaris fatal pada Bab 3. Sumber: [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kerusakan properti listrik bernilai tinggi dalam laporan keselamatan hanya karena tidak ada korban luka.</p>
  </details>

  <details>
  <summary><h3>E. Skrining Awal Kejadian High-Potential (HiPo)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan filter cepat untuk menaikkan insiden berisiko katastropik agar memperoleh sumber daya investigasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan algoritma penyaringan <em>HiPo</em> dalam 2 jam pertama setelah laporan awal diterima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>High-Potential Incident (HiPo)</em> dan perbedaannya dengan insiden frekuensi tinggi keparahan rendah.</li>
    <li>Indikator listrik pemicu HiPo: energi busur tinggi, kontak tegangan menengah/tinggi, kegagalan isolasi ganda, atau <em>backfeed</em> tak terduga.</li>
    <li>Konsep <em>almost-missed energy</em>: berapa tipis jarak atau waktu yang memisahkan kejadian dari fatalitas.</li>
    <li>Protokol eskalasi pelaporan ke manajemen puncak dan penghentian sementara pekerjaan sejenis (<em>stop-work authority</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Insiden HiPo adalah kejadian aktual atau <em>near-miss</em> yang, apabila terjadi pergeseran kecil pada posisi pekerja atau waktu, secara realistis dapat menyebabkan fatalitas atau cedera permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji saringan cepat 3 pertanyaan: (1) Apakah ada pelepasan energi listrik > 50 V AC atau energi arc signifikan? (2) Apakah minimal satu lapisan proteksi utama gagal? (3) Apakah perubahan posisi 1 m atau waktu 1 detik akan menimbulkan cedera fatal? Bila dua jawaban 'ya', tetapkan status HiPo.</p>
  <h4>Contoh &amp; latihan</h4><p>Kabel pengujian terjatuh di atas busbar 400 V yang ternyata masih bertegangan karena salah isolasi, namun tidak menyentuh fasa karena lapisan sarung plastik utuh. Dua dari tiga pertanyaan bernilai 'ya', maka insiden diklasifikasikan HiPo. Latihan: saring 4 laporan insiden bulanan.</p>
  <h4>Batas Cakupan</h4><p>Penilaian detail potensi SIF pada program <em>near-miss</em> dibahas mendalam pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menentukan komposisi tim investigasi multidisiplin pada Bab 5 dan urgensi preservasi bukti pada Bab 4. Sumber: [S2] [S3] [S12].</p>
  <h4>Kesalahan umum</h4><p>Mengklasifikasikan kejadian berdasarkan 'keberuntungan hasil akhir' alih-alih potensi energi yang nyaris mengenai pekerja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Near-Miss Reporting dan Budaya Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemanfaatan kejadian nyaris celaka (near-miss) sebagai indikator peringatan dini paling kaya data sebelum terjadi kecelakaan fatal. Pembahasan mencakup interpretasi tepat piramida keselamatan dan penerapan Just Culture.</p>

  <details>
  <summary><h3>A. Piramida Keselamatan Heinrich dan Frank Bird</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal-usul empiris rasio segitiga kecelakaan serta cara menggunakannya secara tepat tanpa salah tafsir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan model Heinrich (1931) dan Bird (1969) serta mengidentifikasi anomali pelaporan dari distribusi data perusahaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio H.W. Heinrich (1931): 1 cedera mayor, 29 cedera minor, 300 kejadian tanpa cedera dari berkas klaim asuransi.</li>
    <li>Rasio Frank E. Bird Jr. (1969): 1 cedera serius, 10 cedera minor, 30 kerusakan properti, 600 <em>near-miss</em> dari 1.753.498 laporan di 297 perusahaan.</li>
    <li>Mengapa rasio 1:10:30:600 adalah ilustrasi konseptual dan bukan hukum alam yang seragam di setiap fasilitas listrik.</li>
    <li>Mendeteksi <em>missing base</em>: pabrik dengan cedera tercatat namun minim laporan <em>near-miss</em> mengindikasikan hambatan budaya pelaporan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Piramida keselamatan adalah model statistik preventif yang menunjukkan bahwa peristiwa berat di puncak biasanya didahului oleh volume besar kejadian berkonsekuensi rendah dan <em>near-miss</em> di bagian dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio aktual perusahaan: $R_{\text{nm}} = N_{\text{near-miss}} / N_{\text{recordable}}$. Jika $R_{\text{nm}} < 10$ sementara cedera tercatat terus terjadi, prioritaskan audit hambatan pelaporan alih-alih mengklaim tempat kerja aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Selama 12 bulan, gardu distribusi mencatat 2 cedera serius, 12 cedera ringan, 8 kerusakan properti, dan hanya 18 <em>near-miss</em>. Rasio <em>near-miss</em> terhadap cedera serius adalah $18/2 = 9$ (jauh di bawah ilustrasi Bird 600:1), menandakan <em>under-reporting</em> signifikan. Latihan: evaluasi dataset triwulanan fiktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperkirakan jumlah fatalitas dari jumlah P3K secara deterministik karena mekanisme fatalitas berbeda dari cedera ringan.</p>
  <h4>Keterkaitan</h4><p>Mendasari perancangan <em>leading indicator</em> keselamatan pada Bab 19. Sumber: [S12].</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target KPI untuk <em>menurunkan</em> jumlah laporan <em>near-miss</em>, yang justru mendorong pekerja menyembunyikan peringatan dini.</p>
  </details>

  <details>
  <summary><h3>B. Anatomi Laporan Near-Miss Kelistrikan yang Berkualitas</h3></summary>
  <p><strong>Catatan:</strong> Mengubah laporan singkat tidak informatif menjadi catatan teknis yang dapat dianalisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis laporan <em>near-miss</em> kelistrikan yang spesifik, objektif, dan memuat konteks teknis cukup untuk evaluasi risiko.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen minimum laporan: waktu/lokasi tepat, peralatan &amp; level tegangan, kondisi operasi saat kejadian, dan penghalang yang menyelamatkan.</li>
    <li>Contoh kategori <em>near-miss</em> listrik: indikasi tegangan tak terduga saat verifikasi, label panel tertukar, bau isolasi terbakar sebelum <em>fault</em>.</li>
    <li>Menghindari deskripsi kabur seperti 'panel tampak berbahaya' dan menggantinya dengan ukuran atau observasi terverifikasi.</li>
    <li>Kemudahan akses pelaporan lapangan (formulir ringkas 2 menit, kode QR pada panel, pelaporan lisan terdukung).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Near-miss</em> listrik adalah kejadian tak terencana dalam pekerjaan atau operasi sistem tenaga yang tidak menimbulkan cedera maupun kerusakan signifikan, tetapi memiliki potensi menghasilkan keduanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan struktur 4W+B: <em>When &amp; Where</em> (kapan/di mana), <em>What</em> (anomali listrik yang terjadi), <em>Why suspected</em> (dugaan kondisi awal tanpa menuduh), dan <em>Barrier that held</em> (penghalang apa yang mencegah cedera).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kuat: '14 Okt 09.20, Panel MDP-2 Lantai 3 (400 V): saat uji ketiadaan tegangan sebelum terminasi feeder P-04, multimeter menunjukkan 231 V antar fasa-netral meski pemutus Q4 sudah terkunci. Pengujian menyelamatkan teknisi; ditemukan umpan balik dari sakelar transfer UPS cadangan.' Latihan: perbaiki 3 laporan kabur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknis prosedur pengujian <em>absence of voltage</em> secara mendalam (merujuk pada Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk seleksi <em>SIF potential</em> pada Subbab 3.3 dan pemetaan tren Bab 19. Sumber: [S2] [S3] [S12].</p>
  <h4>Kesalahan umum</h4><p>Merancang formulir pelaporan <em>near-miss</em> sepanjang 5 halaman yang mematahkan niat pekerja untuk melapor.</p>
  </details>

  <details>
  <summary><h3>C. Penandaan Potensi SIF (Serious Injury and Fatality)</h3></summary>
  <p><strong>Catatan:</strong> Menyaring ribuan laporan risiko rendah agar tim investigasi fokus pada <em>near-miss</em> berenergi tinggi yang mematikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kriteria penandaan <em>SIF-Potential</em> pada basis data <em>near-miss</em> dan memisahkan penanganan investigasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paradigma SIF modern: penyebab cedera minor (tersandung, gores) sering berbeda dari penyebab fatalitas listrik.</li>
    <li>Daftar pemicu energi tinggi untuk <em>SIF-Potential</em> kelistrikan (kontak konduktor > 50 V, kegagalan isolasi di atas batas aman, gangguan busur).</li>
    <li>Pemisahan jalur penanganan: investigasi RCA mendalam untuk kasus SIF-Potential vs koreksi massal terkluster untuk kasus non-SIF.</li>
    <li>Penggunaan metrik proporsi <em>SIF-Potential</em> terhadap total laporan sebagai penilai kualitas kewaspadaan tim.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>SIF-Potential (SIF-p)</em> menandai kejadian atau <em>near-miss</em> yang, apabila tidak dikendalikan atau bergeser kondisi sedikit saja, memiliki probabilitas wajar menyebabkan kematian atau kecacatan permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio SIF-p: $\text{SIF-p Rate} = (N_{\text{SIF-p}} / N_{\text{total near-miss}}) \times 100\%$. Seluruh laporan bertanda SIF-p wajib menerima tinjauan RCA setara insiden cedera nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 140 laporan <em>near-miss</em> semester pertama, 9 kejadian melibatkan pekerjaan dekat konduktor bertegangan atau ketidakcocokan diagram isolasi sehingga diberi label SIF-p ($6{,}4\%$). Kesembilan kasus diinvestigasi penuh; sisanya dikelompokkan berdasarkan tren area. Latihan: beri label SIF-p/Non-SIF pada 6 kejadian.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian perhitungan batas energi insiden pada instalasi (dibahas pada Buku 17).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan prioritas alokasi <em>Fault Tree</em> atau <em>5-Why</em> bercabang pada Bab 11 dan 15. Sumber: [S4] [S12].</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan seluruh anggaran keselamatan untuk memperbaiki kejadian tersandung kecil sambil menunda perbaikan proteksi panel SIF-p.</p>
  </details>

  <details>
  <summary><h3>D. Just Culture untuk Menghilangkan Ketakutan Pelaporan</h3></summary>
  <p><strong>Catatan:</strong> Membangun keadilan prosedural agar teknisi berani melaporkan kesalahan sendiri dan <em>near-miss</em> sebelum berujung fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pohon keputusan <em>Just Culture</em> untuk membedakan kesalahan manusiawi, perilaku berisiko, dan pelanggaran ceroboh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kategori perilaku <em>Just Culture</em>: <em>human error</em> (kekeliruan tak disengaja), <em>at-risk behavior</em> (jalan pintas tanpa menyadari risiko), dan <em>reckless behavior</em> (pengabaian sadar terhadap risiko besar).</li>
    <li>Respons organisasi yang tepat: menghibur/memperbaiki sistem untuk <em>human error</em>, pembinaan untuk <em>at-risk</em>, dan sanksi proporsional hanya untuk <em>reckless</em>.</li>
    <li>Peran perlindungan pelapor (<em>non-punitive reporting</em>) dalam menjamin akurasi data kronologi investigasi.</li>
    <li>Bagaimana transparansi umpan balik penutupan laporan meningkatkan kepercayaan pekerja lapangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Just Culture</em> adalah atmosfer kepercayaan tempat pekerja didorong dan dihargai karena memberikan informasi keselamatan penting, sekaligus memahami batas tegas antara perilaku dapat diterima dan tidak dapat diterima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan tiga uji berurutan sebelum tindakan administratif: (1) Apakah tindakan dilakukan dengan maksud jahat? (2) Apakah pekerja secara sadar mengabaikan risiko substansial yang dapat dibenarkan? (3) Apakah rekan dengan kualifikasi serupa dalam kondisi yang sama mungkin melakukan kesalahan yang sama?</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi pemula lupa memverifikasi satu fasa saat kelelahan shift malam dan melaporkannya segera (<em>near-miss</em>). Berdasarkan uji <em>Just Culture</em>, ini masuk <em>human error</em> yang direspons dengan perbaikan prosedur daftar periksa dan evaluasi beban shift—bukan surat peringatan. Latihan: klasifikasikan 4 perilaku lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan proses hukum pidana atau ketenagakerjaan eksternal pada kasus sabotase sengaja.</p>
  <h4>Keterkaitan</h4><p>Sangat memengaruhi keberhasilan wawancara saksi non-intimidatif pada Bab 8. Sumber: [S1] [S10] [S11].</p>
  <h4>Kesalahan umum</h4><p>Menghukum setiap pelapor <em>near-miss</em> atas kesalahan kecil sehingga seluruh potensi bahaya serupa disembunyikan sampai terjadi fatalitas.</p>
  </details>

  <details>
  <summary><h3>E. Umpan Balik, Pelacakan, dan Penutupan Laporan Near-Miss</h3></summary>
  <p><strong>Catatan:</strong> Menjamin siklus pelaporan terus hidup dengan menindaklanjuti setiap temuan dan mengomunikasikan hasilnya kepada pekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang alur tertutup (<em>closed-loop workflow</em>) pelaporan <em>near-miss</em> dari pengajuan hingga verifikasi lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SLA respons awal (misalnya 24 jam untuk <em>near-miss</em> SIF-p dan 5 hari kerja untuk risiko rendah).</li>
    <li>Mekanisme penutupan <em>loop</em>: memberi tahu pelapor tindakan korektif yang telah disetujui atau alasan penolakan teknis.</li>
    <li>Pengelompokan (clustering) laporan berulang untuk mengidentifikasi kegagalan desain peralatan tertentu.</li>
    <li>Visualisasi papan informasi keselamatan (<em>safety board</em>) mingguan tanpa mengungkap identitas sensitif pelapor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Closed-loop reporting</em> adalah mekanisme manajemen yang memastikan setiap laporan risiko diverifikasi, ditindaklanjuti, dan dikembalikan status penyelesaiannya kepada pelapor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kesehatan siklus dengan tingkat penutupan tepat waktu: $\text{On-Time Closure} = (N_{\text{selesai dalam SLA}} / N_{\text{total jatuh tempo}}) \times 100\%$; target operasional lazimnya ≥ 90%.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebanyak 48 laporan <em>near-miss</em> jatuh tempo bulan ini; 42 diselesaikan dalam SLA dan 6 tertunda karena menunggu suku cadang pemutus. Tingkat penutupan tepat waktu = $(42/48)\times 100\% = 87{,}5\%$. Laporan tertunda wajib diberi pengendalian sementara. Latihan: rancang diagram alir SLA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengoperasian perangkat lunak CMMS komersial secara spesifik merek.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke pemantauan CAPA Bab 17 dan tinjauan indikator <em>leading</em> Bab 19. Sumber: [S2] [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menumpuk ratusan laporan <em>near-miss</em> dalam spreadsheet tanpa pernah memberikan umpan balik sehingga partisipasi pekerja merosot drastis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Respons Darurat Awal dan Pengamanan Tempat Kejadian Perkara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menekankan tindakan berurutan pada menit-menit dan jam-jam pertama setelah kecelakaan listrik agar penyelamatan korban tidak merusak bukti penting secara tidak sengaja.</p>

  <details>
  <summary><h3>A. Prioritas Penyelamatan Nyawa sebelum Preservasi Bukti</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan hierarki mutlak antara keselamatan manusia, stabilisasi medis, dan pelestarian lokasi investigasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelola transisi dari tindakan penyelamatan darurat ke pengamanan TKP tanpa menghambat pertolongan korban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan prioritas mutlak: keselamatan penolong, penyelamatan/perawatan korban, penghentian bahaya sekunder, baru preservasi bukti.</li>
    <li>Pencatatan cepat perubahan posisi peralatan yang <em>terpaksa</em> dilakukan saat penyelamatan (misalnya memutus sakelar darurat).</li>
    <li>Komunikasi singkat dengan tim medis/pemadam tentang potensi bahaya listrik tersisa atau bahan kimia (SF6, PCB, baterai).</li>
    <li>Penunjukan <em>initial scene keeper</em> begitu situasi medis telah terkendali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip preservasi sekunder menyatakan bahwa bukti fisik hanya boleh dipindahkan selama fase tanggap darurat jika tindakan tersebut mutlak diperlukan untuk menyelamatkan nyawa atau mencegah eskalasi bahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan langkah transisi 3 menit setelah korban dievakuasi: (1) Catat waktu pemutusan sumber daya darurat, (2) Foto cepat posisi akhir tombol/tuas yang disentuh penolong, (3) Pastikan seluruh personel non-esensial keluar dari area.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membebaskan korban, tim menekan tombol <em>Emergency Power Off (EPO)</em> yang memadamkan seluruh ruang switchgear. Pengawas segera mencatat waktu penekanan EPO (14.12) agar tim investigasi tidak salah menafsirkan status sakelar mati sebagai kondisi awal sebelum kecelakaan. Latihan: buat log perubahan darurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik medis RJP/AED atau tata cara penyelamatan korban tersengat listrik bertegangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat keamanan sebelum tim pengumpul bukti fisik memasuki lokasi pada Bab 6. Sumber: [S1] [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menghalangi tim medis masuk ke ruang panel dengan alasan menunggu fotografer investigasi tiba.</p>
  </details>

  <details>
  <summary><h3>B. Verifikasi Bahaya Sekunder dan Stabilisasi Energi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi risiko bahaya susulan yang dapat melukai investigator setelah kejadian utama berakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa keamanan lokasi sebelum tim investigasi diberi izin masuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya energi sisa: kapasitor bermuatan, UPS/baterai, generator cadangan yang dapat <em>auto-start</em>, dan energi mekanik pegas CB.</li>
    <li>Bahaya non-listrik pascakejadian: asap beracun produk pembakaran isolasi, residu gas SF6 terurai, struktur rangka lemah, serta permukaan panas.</li>
    <li>Koordinasi dengan petugas kompeten untuk mengonfirmasi kondisi kerja aman sebelum pemeriksaan jarak dekat.</li>
    <li>Pemantauan kualitas udara atau ventilasi paksa pada ruang gardu tertutup pascaledakan busur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Bahaya sekunder adalah sumber cedera tambahan yang muncul akibat kerusakan fisik atau respons darurat dari insiden listrik primer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum membuka pintu pembatas TKP, verifikasi empat status: (1) Tidak ada tegangan sisa terukur oleh petugas berwenang, (2) Ventilasi ruang mencukupi, (3) Suhu permukaan tidak menimbulkan luka bakar kontak, (4) Beban struktur atas aman dari keruntuhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah ledakan panel tegangan menengah, gas SO₂ dan HF hasil dekomposisi busur pada komponen isolasi dapat mengiritasi saluran napas. Tim investigasi menunggu ventilasi paksa 30 menit dan pengukuran detektor gas sebelum masuk. Latihan: buat daftar 5 bahaya sekunder pada insiden panel UPS baterai.</p>
  <h4>Batas Cakupan</h4><p>Prosedur langkah demi langkah <em>Lockout/Tagout</em> dan verifikasi nol energi dibahas lengkap pada Buku 19, bukan diulang di sini.</p>
  <h4>Keterkaitan</h4><p>Mendukung keamanan operasi pengumpulan bukti pada Bab 6 dan ekstraksi log relai pada Bab 7. Sumber: [S1] [S7] [S8].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan ruang panel sudah aman sepenuhnya hanya karena lampu ruangan padam.</p>
  </details>

  <details>
  <summary><h3>C. Penentuan Perimeter TKP dan Kontrol Akses</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keutuhan barang bukti fisik dan mencegah kontaminasi area dengan pembatasan akses yang tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan zona perimeter dalam dan luar serta mengelola buku log keluar-masuk TKP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian zona perimeter: zona panas/inti (area bukti langsung) dan zona hangat/pendukung (area briefing &amp; penyimpanan sementara).</li>
    <li>Pemasangan pita pembatas fisik (<em>barricade tape</em>), rambu larangan masuk, dan kunci sementara ruang panel.</li>
    <li>Format buku log akses TKP: nama, jabatan, tujuan masuk, jam masuk, jam keluar, dan catatan benda yang disentuh.</li>
    <li>Pencegahan kebiasaan pembersihan dini (<em>premature cleanup</em>) oleh tim produksi atau staf kebersihan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Perimeter TKP adalah batas fisik terkendali yang ditetapkan di sekitar lokasi kecelakaan untuk melindungi personel dari bahaya tersisa sekaligus mencegah hilangnya atau berubahnya bukti material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan radius awal perimeter minimal mencakup seluruh sebaran serpihan, jelaga, dan alat kerja korban ditambah penyangga 2–3 meter di luar batas terjauh temuan visual.</p>
  <h4>Contoh &amp; latihan</h4><p>Ledakan kubikel melontarkan serpihan penutup terminal hingga jarak 3,5 m di depan panel. Perimeter pita pembatas dipasang pada radius 6 m dari muka kubikel sehingga tidak ada teknisi yang menginjak jelaga atau memungut serpihan sebelum pemetaan. Latihan: gambarkan skema perimeter dan log akses.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas pendekatan <em>shock</em> atau <em>arc flash boundary</em> operasional (dibahas pada Buku 17).</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas bukti yang akan dianalisis secara forensik pada Bab 6. Sumber: [S1] [S3] [S7].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan manajemen puncak, vendor, atau saksi berjalan bebas di dalam TKP sehingga jejak serpihan dan posisi alat kerja berubah.</p>
  </details>

  <details>
  <summary><h3>D. Pengendalian Sementara (Interim Containment) Pasca-Insiden</h3></summary>
  <p><strong>Catatan:</strong> Menutup celah bahaya langsung pada sistem lain yang serupa agar pekerjaan darurat maupun pemulihan dapat berlangsung aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan tindakan penahanan sementara yang terukur tanpa merusak barang bukti investigasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tindakan <em>interim containment</em> (jangka pendek) dengan <em>permanent corrective action</em> (jangka panjang).</li>
    <li>Metode penahanan sementara: penonaktifan sirkuit berisiko, pembatasan akses panel sejenis, dan inspeksi visual cepat.</li>
    <li>Syarat verifikasi ISO 45001 klausul 10.2 agar penahanan sementara tidak menimbulkan bahaya baru (misalnya memadamkan penerangan darurat).</li>
    <li>Penetapan batas waktu kedaluwarsa penahanan sementara agar tidak berubah menjadi kondisi permanen yang terabaikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Interim containment</em> adalah tindakan langsung jangka pendek untuk mengendalikan risiko yang sedang berlangsung atau mencegah pengulangan segera sebelum akar masalah selesai diverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap penahanan sementara harus memuat 4 kolom: (1) Risiko yang ditahan, (2) Kontrol sementara yang diterapkan, (3) Pemilik kontrol, (4) Tanggal tinjau ulang maksimum (misalnya 7 hari kalender).</p>
  <h4>Contoh &amp; latihan</h4><p>Pasca-korsleting pada konektor busbar panel pompa A, panel pompa B dengan tipe konektor sama segera dibatasi bebannya pada 70% dan dilarang dioperasikan manual hingga inspeksi termografi selesai dalam 48 jam. Latihan: susun 3 kontrol sementara tanpa menunda pemulihan fasilitas kritis.</p>
  <h4>Batas Cakupan</h4><p>Perancangan kontrol permanen berbasis hierarki NIOSH dibahas lengkap pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kewajiban respons awal ISO 45001 pada Bab 1 dan mencegah insiden berantai selama investigasi berlangsung. Sumber: [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menganggap penempelan peringatan sementara di pintu panel sudah menyelesaikan masalah sehingga akar penyebab tidak lagi diperbaiki.</p>
  </details>

  <details>
  <summary><h3>E. Serah Terima Resmi Lokasi ke Tim Investigasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan transisi tanggung jawab TKP berlangsung terdokumentasi dan tidak menimbulkan kekosongan pengawasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun berita acara serah terima TKP antara penanggung jawab darurat dan ketua tim investigasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isi dokumen serah terima: waktu insiden, waktu stabilisasi, perubahan yang dilakukan saat penyelamatan, dan daftar bukti awal.</li>
    <li>Kondisi prasyarat serah terima: tidak ada bahaya aktif tak terkendali dan akses keluar-masuk sudah dikunci.</li>
    <li>Penetapan aturan pelepasan TKP kembali ke operasional (<em>scene release</em>) setelah bukti selesai dikumpulkan.</li>
    <li>Koordinasi apabila otoritas pemerintah atau penyidik eksternal meminta pengamanan lokasi lebih lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Serah terima TKP adalah pengalihan formal kendali area dari tim tanggap darurat ke tim investigasi melalui dokumentasi tertulis yang ditandatangani kedua pihak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pelepasan kembali (<em>scene release</em>): (1) Foto lengkap terverifikasi, (2) Bukti fisik utama dikemas &amp; tercatat dalam <em>chain of custody</em>, (3) Log elektronik terunduh &amp; terbackup, (4) Tidak ada permintaan penahanan lanjutan dari regulator/asuransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pukul 16.00, <em>Incident Commander</em> menyerahkan ruang gardu kepada ketua tim investigasi beserta catatan bahwa CB-12 dibuka manual pada 14.12 untuk evakuasi. Tanda tangan dicatat sehingga kronologi sebelum dan sesudah 14.12 jelas terpisah. Latihan: susun template serah terima 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur penyitaan barang bukti kepolisian pidana.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk resmi bagi pekerjaan Bab 5 (tim) dan Bab 6 (forensik fisik). Sumber: [S1] [S3] [S7].</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan kembali ruang panel untuk perbaikan darurat sebelum foto forensik dan unduhan log relai sempat dilakukan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pembentukan Tim Investigasi dan Manajemen Konflik Kepentingan</h2></summary>
<p><strong>Catatan:</strong> Kualitas hasil investigasi sangat ditentukan oleh independensi, keberagaman keahlian, dan kesadaran anggota tim terhadap bias kognitif. Bab ini mengatur tata kelola tim sejak penunjukan hingga penyelesaian tugas.</p>

  <details>
  <summary><h3>A. Komposisi Multidisiplin Tim Investigasi Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan peran spesifik yang dibutuhkan agar investigasi tidak timpang secara teknis maupun manajerial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang struktur tim investigasi yang proporsional untuk insiden ringan, sedang, maupun katastropik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran inti: ketua tim/fasilitator RCA (tidak harus spesialis listrik), ahli teknis kelistrikan, spesialis K3, dan perwakilan pekerja.</li>
    <li>Peran pendukung sesuai kebutuhan: perwakilan pemeliharaan, desainer/konsultan sistem, dan ahli metalurgi/forensik eksternal.</li>
    <li>Ukuran tim ideal (3–6 orang untuk insiden besar) agar diskusi tetap produktif dan tidak terpecah.</li>
    <li>Syarat kompetensi teknis dan kemampuan wawancara yang harus dimiliki minimal satu anggota tim.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tim investigasi multidisiplin adalah kelompok terkoordinasi yang memadukan pengetahuan teknis kelistrikan, metodologi analisis kausal, pengalaman kerja lapangan, dan wawasan sistem manajemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih komposisi tim menggunakan matriks kompleksitas: insiden minor = supervisor terlatih + pekerja; insiden <em>recordable</em>/SIF-p = fasilitator RCA + insinyur listrik + perwakilan K3 + pekerja; insiden fatal/katastropik = tambah penasihat independen eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada insiden percikan switchgear 20 kV tanpa korban jiwa namun menghentikan operasi pabrik, tim beranggotakan 5 orang: Manajer K3 (ketua), Insinyur Proteksi Listrik, Teknisi Senior area berbeda, Perwakilan Serikat Pekerja, dan Perencana Pemeliharaan. Latihan: tentukan komposisi tim untuk 3 kasus berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengatur struktur komando tanggap darurat medis/kebakaran.</p>
  <h4>Keterkaitan</h4><p>Menentukan pembagian tugas pengumpulan bukti fisik (Bab 6), data elektronik (Bab 7), dan wawancara (Bab 8). Sumber: [S1] [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menunjuk hanya satu orang pengawas langsung korban sebagai investigator tunggal sehingga hasil sarat konflik kepentingan dan sempit sudut pandang.</p>
  </details>

  <details>
  <summary><h3>B. Piagam Tugas (Terms of Reference) dan Independensi</h3></summary>
  <p><strong>Catatan:</strong> Melindungi ruang lingkup dan objektivitas tim dari tekanan produksi atau upaya menyempitkan penyebab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun <em>Terms of Reference (ToR)</em> ringkas yang menetapkan mandat, batas waktu, dan kewenangan akses informasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen wajib ToR: tujuan investigasi (<em>fact-finding, not fault-finding</em>), cakupan sistem, batas waktu draf &amp; laporan final.</li>
    <li>Kewenangan akses dokumen (log SCADA, riwayat pelatihan, anggaran pemeliharaan, audit terdahulu).</li>
    <li>Pemisahan tegas antara atasan langsung pihak terdampak dengan ketua tim untuk menjaga independensi.</li>
    <li>Kewajiban pelaporan langsung temuan kritis ke pimpinan puncak tanpa disaring pihak menengah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Terms of Reference (ToR)</em> adalah dokumen mandat resmi yang menegaskan ruang lingkup, kewenangan akses bukti, tanggung jawab anggota, dan jadwal pelaporan sebuah tim investigasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tiga klausul perlindungan independensi ada dalam ToR: (1) Tim berhak mewawancarai staf lintas level, (2) Draf tidak boleh diubah substansi kausalnya oleh pemilik area sebelum disetujui sponsor, (3) Sumber daya pengujian teknis disetujui di awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencegah konflik kepentingan, ketua tim investigasi dipilih dari fasilitas pabrik lain di bawah grup yang sama, sedangkan insinyur pemilik aset bertindak sebagai narasumber teknis—bukan penentu kesimpulan akhir. Latihan: tulis 5 butir ToR untuk insiden gangguan transformator.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrak hukum penunjukan konsultan forensik litigasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan tata kelola ketika terjadi perbedaan pendapat selama pengujian hipotesis pada Bab 16. Sumber: [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Memulai investigasi tanpa mandat waktu dan akses dokumen yang jelas sehingga tim ditolak saat meminta data anggaran pemeliharaan.</p>
  </details>

  <details>
  <summary><h3>C. Partisipasi Pekerja dan Perwakilan dalam Investigasi</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan wawasan praktis lapangan (<em>work-as-done</em>) yang sering berbeda dari prosedur tertulis (<em>work-as-imagined</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang mekanisme keterlibatan aktif pekerja tanpa menciptakan ketakutan atau tekanan psikologis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persyaratan partisipasi pekerja dan perwakilan pekerja dalam ISO 45001 klausul 5.4 dan 10.2.</li>
    <li>Nilai unik pekerja lapangan: mengenali jalan pintas harian, kendala ergonomi panel, dan alat uji yang sering bermasalah.</li>
    <li>Perbedaan kritis antara <em>work-as-imagined</em> (di SOP) dan <em>work-as-done</em> (kenyataan eksekusi di lapangan).</li>
    <li>Cara memastikan perwakilan pekerja memiliki suara setara dalam tinjauan rekomendasi CAPA.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Work-as-done</em> merujuk pada cara nyata suatu tugas kelistrikan dilaksanakan di bawah kendala waktu, alat, dan kondisi fisik lapangan, berbeda dari <em>work-as-imagined</em> pada manual tertulis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selenggarakan sesi pemetaan tugas 30 menit bersama operator/teknisi non-korban untuk membandingkan langkah SOP tertulis dengan praktik lapangan nyata pada 5 langkah sebelum titik kecelakaan.</p>
  <h4>Contoh &amp; latihan</h4><p>SOP mengharuskan dua orang memegang <em>test probe</em> berinsulasi di panel sempit. Teknisi lapangan menjelaskan bahwa lorong panel hanya selebar 65 cm sehingga secara fisik mustahil berdiri berdampingan. Fakta ini hanya muncul berkat partisipasi pekerja. Latihan: bandingkan 3 asumsi SOP vs kenyataan lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proses perundingan serikat pekerja di luar topik keselamatan kerja.</p>
  <h4>Keterkaitan</h4><p>Memperkaya analisis kondisi laten (Bab 13) dan desain ulang kontrol realistis (Bab 17). Sumber: [S1] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menyertakan nama pekerja hanya sebagai formalitas tanda tangan tanpa meminta masukan mereka pada tahap analisis dan solusi.</p>
  </details>

  <details>
  <summary><h3>D. Manajemen Bias Kognitif dalam Tim Investigasi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi dan menetralkan jebakan berpikir manusia yang kerap membelokkan kesimpulan investigasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali minimal empat bias kognitif utama dan menerapkan protokol penangkal di setiap rapat analisis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Hindsight bias</em>: merasa penyebab kejadian sudah sangat jelas setelah mengetahui hasil akhirnya.</li>
    <li><em>Confirmation bias</em>: hanya mencari bukti yang mendukung dugaan awal dan mengabaikan bukti bertentangan.</li>
    <li><em>Fundamental attribution error</em>: menyalahkan sifat pribadi pekerja alih-alih faktor situasional/sistemik.</li>
    <li><em>Groupthink</em> dan efek jangkar (<em>anchoring</em>) ketika pernyataan anggota senior mendominasi ruang rapat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Confirmation bias</em> adalah kecenderungan investigator untuk menafsirkan atau memprioritaskan informasi baru dengan cara yang membenarkan hipotesis awal yang sudah diyakini sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan 'advokat iblis' (<em>red-teaming</em>) di rapat analisis: tunjuk satu anggota untuk mencari bukti terkuat yang <em>membantah</em> hipotesis utama sebelum kelompok menyetujuinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah melihat pekerja terluka saat membuka panel tanpa pelindung wajah, anggota tim langsung berasumsi pekerja malas. Penerapan uji <em>anchoring</em> memaksa tim memeriksa catatan logistik: ditemukan pelindung wajah ukuran standar sedang habis stok selama 3 minggu. Latihan: identifikasi jenis bias pada 4 kutipan rapat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori psikologi kognitif klinis di luar konteks investigasi insiden.</p>
  <h4>Keterkaitan</h4><p>Melindungi objektivitas proses wawancara (Bab 8) dan validasi hipotesis kausal (Bab 16). Sumber: [S7] [S11].</p>
  <h4>Kesalahan umum</h4><p>Menuliskan dugaan penyebab utama di papan tulis pada hari pertama sehingga seluruh pengumpulan bukti berikutnya terfokus membela dugaan itu.</p>
  </details>

  <details>
  <summary><h3>E. Kerahasiaan, Perlindungan Data, dan Komunikasi Awal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga privasi korban dan integritas bukti sambil tetap menjaga arus informasi yang transparan dan faktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan informasi yang boleh dibagikan dalam <em>initial safety alert</em> dengan data sensitif yang harus dibatasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pembatasan akses untuk catatan medis pribadi, foto cedera grafis, dan transkrip wawancara mentah.</li>
    <li>Cara menyusun <em>initial flash alert</em> dalam 24 jam tanpa memuat spekulasi penyebab atau identitas korban.</li>
    <li>Pencegahan rumor internal dan kebocoran foto TKP melalui media sosial pekerja.</li>
    <li>Pemisahan berkas teknis keselamatan dari berkas disipliner HR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Initial flash alert</em> adalah pemberitahuan fakta singkat yang diterbitkan dalam 24 jam pascakejadian untuk meningkatkan kewaspadaan bahaya serupa tanpa menarik kesimpulan kausal prematur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan formula 3 blok untuk <em>flash alert</em>: (1) Fakta waktu/lokasi/jenis energi, (2) Tindakan pengamanan langsung yang harus dicek fasilitas lain, (3) Pengingat tidak berspekulasi selama investigasi berjalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih menulis 'Teknisi Budi lalai saat mengunci panel', <em>flash alert</em> menulis: 'Terjadi insiden kontak tegangan rendah saat pemeliharaan panel distribusi. Seluruh lokasi diminta memverifikasi ulang label isolasi sebelum pekerjaan lanjutan.' Latihan: sunting draf <em>flash alert</em> yang bias.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup nasihat hukum <em>legal privilege</em> yurisdiksi spesifik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tata kelola arsip laporan akhir dan distribusi <em>lessons learned</em> pada Bab 18 dan 19. Sumber: [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menyebarkan foto korban atau rekaman CCTV mentah di grup pesan internal yang merusak privasi dan menghambat kerjasama saksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pengumpulan Bukti Fisik dan Forensik Kelistrikan Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode sistematis dalam mendokumentasikan, mengamankan, dan memeriksa bukti fisik kelistrikan merujuk pada prinsip metode ilmiah NFPA 921:2024 agar bukti tetap sahih untuk analisis teknis.</p>

  <details>
  <summary><h3>A. Protokol Chain of Custody dan Penandaan Bukti Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keterlacakan dan keaslian setiap komponen listrik yang diambil dari lokasi kejadian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberi label, mengemas, dan mencatat riwayat pemindahan bukti fisik tanpa menurunkan nilai pembuktiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <em>chain of custody</em>: pencatatan kronologis tak terputus mulai pengambilan, transportasi, penyimpanan, hingga pengujian laboratorium.</li>
    <li>Label bukti tahan lama: nomor unik, lokasi pengambilan tepat, tanggal/jam, nama pengambil, dan deskripsi singkat tanpa menyimpulkan penyebab.</li>
    <li>Metode pengemasan sesuai jenis komponen (kantung anti-statis untuk PCB/relai, wadah kaku untuk konektor leleh, isolasi kelembapan).</li>
    <li>Tanda tangan serah terima setiap kali bukti berpindah tangan atau dibuka segelnya untuk inspeksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Chain of custody</em> adalah dokumen kronologis tertulis yang melacak pergerakan, penguasaan, dan perubahan kondisi suatu barang bukti fisik dari tempat kejadian hingga pemeriksaan akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri kode unik berpola <code>TKP-[YYYYMMDD]-[ZONA]-[NO]</code> (contoh: <code>TKP-20261014-MDP2-03</code>). Pastikan tidak ada celah waktu tidak tercatat antara penyerahan dari lapangan ke ruang penyimpanan terkunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah baut terminal kuningan yang meleleh diambil dari fasa B panel MDP-2. Sebelum dicabut, difoto di tempat dengan penggaris skala, diberi kode <code>TKP-20261014-MDP2-03</code>, dimasukkan kantung tertutup rapat, lalu dicatat pindah tangan ke laboratorium metalurgi. Latihan: lengkapi formulir <em>chain of custody</em> untuk 4 barang bukti.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur forensik kriminal kepolisian di luar analisis kegagalan teknik listrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi preservasi data digital pada Bab 7 dan mendukung pembuktian hipotesis pada Bab 16. Sumber: [S1] [S7].</p>
  <h4>Kesalahan umum</h4><p>Melepas kabel atau mengencangkan ulang terminal sebelum diambil foto dan tanpa pencatatan segel bukti.</p>
  </details>

  <details>
  <summary><h3>B. Fotografi Forensik Skala dan Sudut Terstruktur</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan dokumentasi visual objektif yang memungkinkan pembaca laporan memahami geometri TKP tanpa hadir di lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode pemotretan tiga tingkat (<em>overall, mid-range, close-up</em>) dengan penanda skala dan pencahayaan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga tingkat pemotretan wajib: foto menyeluruh (<em>overall</em>), jarak menengah (<em>mid-range</em>), dan jarak dekat (<em>close-up</em>).</li>
    <li>Penggunaan penggaris skala forensik (mm/cm) dan kartu warna pada foto komponen rusak.</li>
    <li>Pencegahan pantulan lampu kilat pada permukaan logam mengilap, kaca pintu panel, atau layar relai digital.</li>
    <li>Menjaga keutuhan berkas asli (RAW/JPEG tanpa penyuntingan) serta pembuatan sketsa denah orientasi arah mata angin/lokasi kamera.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fotografi forensik adalah perekaman visual terstruktur kondisi asli tempat kejadian sebelum terjadi perubahan, dengan menjaga konteks jarak dan ukuran nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil minimal 4 foto <em>overall</em> dari empat sudut ruangan, lalu pasangan foto <em>mid-range</em> yang memperlihatkan posisi komponen terhadap kerangka panel, diikuti <em>close-up</em> tegak lurus terhadap sumbu komponen berskala.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mendokumentasikan bekas percikan pada busbar tembaga, kamera ditempatkan tegak lurus 30 cm dari busbar dengan penggaris mm sejajar bidang lelehan, tanpa lampu kilat langsung melainkan penerangan samping agar tekstur <em>pitting</em> terlihat jelas. Latihan: susun daftar <em>shot list</em> untuk insiden panel kontrol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik fotogrametri 3D tingkat lanjut berbasis laser scanner.</p>
  <h4>Keterkaitan</h4><p>Menjadi ilustrasi visual teranotasi pada laporan akhir Bab 18. Sumber: [S3] [S7].</p>
  <h4>Kesalahan umum</h4><p>Hanya memotret <em>close-up</em> bekas hangus tanpa foto <em>mid-range</em> sehingga lokasi fasa dan posisinya dalam panel tidak dapat dikenali.</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan Busur Listrik (Arc Mapping) Dasar</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan jejak pelelehan terlokalisasi untuk membantu menelusuri lokasi awal dan perambatan gangguan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip <em>arc mapping</em> menurut NFPA 921:2024 beserta batas ketidakpastiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tampilan fisik antara pelelehan akibat busur listrik lokal (<em>localized arc bead/notch</em>) versus pelelehan akibat panas lingkungan kebakaran.</li>
    <li>Pemetaan lokasi jejak <em>arcing</em> ke dalam diagram rute kabel dan sirkuit listrik yang terhubung.</li>
    <li>Konsep <em>direction of damage</em> dan pembatasan mengapa <em>arc mapping</em> harus dikombinasikan dengan bukti non-listrik lainnya.</li>
    <li>Pencatatan kondisi isolasi penghantar (lengket, mengeras, rapuh, atau hangus total) di sepanjang jalur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Arc mapping</em> menurut NFPA 921 adalah analisis sistematis lokasi dan pola kerusakan busur listrik pada suatu sirkuit untuk membantu menentukan arah perambatan api atau titik awal gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat pada diagram satu garis setiap titik lelehan teramati dengan kode: <code>AB</code> (<em>arc bead</em> ujung putus), <code>AN</code> (<em>arc notch</em> sisi konduktor), atau <code>TM</code> (<em>thermal melting</em> tumpul memanjang).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur kabel feeder 35 m, ditemukan tiga titik <em>arc notch</em> dekat panel sub-distribusi sementara bagian tengah hanya mengalami <em>thermal melting</em> akibat kebakaran sekitar. Hal ini mendukung pengujian hipotesis gangguan berawal dari panel, bukan kabel tengah. Latihan: identifikasi potensi titik awal dari peta jejak fiktif.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi dasar teknik kelistrikan; tidak menggantikan uji laboratorium metalografi Auger/EDS untuk pembedaan kimiawi.</p>
  <h4>Keterkaitan</h4><p>Diuji silang bersama log waktu trip relai proteksi pada Bab 7 dan eliminasi hipotesis Bab 16. Sumber: [S7].</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap tembaga yang meleleh atau membentuk bulatan otomatis merupakan <em>penyebab</em> kebakaran tanpa mengecek apakah justru merupakan <em>akibat</em> api eksternal.</p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan Sambungan Longgar, Overheating, dan Degradasi Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola kerusakan khas pada komponen penghantar daya dan terminal panel pascakejadian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan indikator kegagalan sambungan resistansi tinggi dengan kerusakan akibat hubung singkat murni.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda <em>high-resistance connection</em>: perubahan warna biru/hitam terpusat di sekitar baut, oksidasi berat, dan pelelehan isolasi dari dalam ke luar.</li>
    <li>Perhitungan disipasi panas abnormal $P = I^2 R_c$ akibat naiknya resistansi kontak ($R_c$) sambungan longgar.</li>
    <li>Indikator degradasi isolasi: <em>tracking</em> karbonisasi di permukaan isolator, <em>chalking</em>, retak getas karena panas berkepanjangan, dan jejak kelembapan.</li>
    <li>Pemeriksaan sisa torsi (<em>witness torque mark</em>) dan kesesuaian ukuran lug/skun kabel terhadap penghantar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>High-resistance connection</em> adalah peningkatan nilai resistansi listrik lokal pada titik sambungan akibat kendor, korosi, atau permukaan kontak tidak rata yang memicu pemanasan berlebih lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya panas lokal pada sambungan: $P = I^2 R_c$. Apabila $I = 250\,\text{A}$ dan resistansi kontak naik dari $20\,\mu\Omega$ (normal) menjadi $2\,\text{m}\Omega$ (longgar), maka $P$ melonjak dari $1{,}25\,\text{W}$ menjadi $125\,\text{W}$ pada satu titik kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Temuan panel menunjukkan hanya fasa S yang isolasinya hangus sepanjang 25 cm keluar dari lug sementara fasa R dan T normal. Perhitungan daya lokal membuktikan panas 125 W cukup memicu degradasi termal PVC dan <em>phase-to-ground tracking</em>. Latihan: hitung perbandingan daya panas pada variasi arus 150 A dan 400 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik desain pemilihan ukuran busbar atau ampacity kabel (dibahas di Buku 11 dan 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk kategorisasi <em>unsafe condition</em> pada Bab 9. Sumber: [S7] [S8].</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan kegagalan produk pabrikan tanpa memeriksa kesesuaian torsi pemasangan dan kompatibilitas logam tembaga-aluminium.</p>
  </details>

  <details>
  <summary><h3>E. Pengujian Nondestruktif Pascainsiden</h3></summary>
  <p><strong>Catatan:</strong> Memperoleh data kondisi kelistrikan aktual komponen tersisa tanpa merusak bukti asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih urutan pengujian nondestruktif yang tepat sebelum dilakukan pembongkaran komponen (<em>destructive teardown</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip menguji dari tegangan terendah/arus terkecil terlebih dahulu agar tidak mengubah jejak karbonisasi atau melelehkan kontak lemah.</li>
    <li>Pengukuran kontinuitas, resistansi kontak mikro-ohm (pada komponen tidak hangus), dan resistansi isolasi (<em>insulation resistance</em> dengan tegangan uji terukur).</li>
    <li>Kapan harus <em>menahan diri</em> dari pengujian <em>megger</em> tegangan tinggi jika berpotensi menembus jalur <em>tracking</em> bukti.</li>
    <li>Dokumentasi foto, suhu lingkungan, kelembapan relatif, dan nomor seri kalibrasi alat uji.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pengujian nondestruktif (NDT) adalah serangkaian evaluasi kondisi listrik dan fisik yang dilakukan tanpa mengubah struktur internal maupun memusnahkan bukti kerusakan komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan urutan wajib: (1) Inspeksi visual tanpa alat, (2) Foto &amp; pemetaan, (3) Pengukuran pasif tegangan rendah (kontinuitas/resistansi DC), (4) Uji tegangan lebih tinggi hanya setelah disetujui seluruh pihak berkepentingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum melakukan uji <em>megger</em> 1000 V pada belitan motor yang dicurigai rusak, investigator mengukur resistansi DC antar-fasa menggunakan ohmmeter tegangan rendah untuk menghindari terjadinya <em>flashover</em> tambahan di dalam slot. Latihan: susun urutan NDT untuk sakelar pemutus yang macet.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian rutin pemeliharaan preventif pada peralatan yang beroperasi normal.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan data objektif untuk mendukung eliminasi hipotesis pada Bab 16. Sumber: [S7] [S8].</p>
  <h4>Kesalahan umum</h4><p>Langsung melakukan penyalaan ulang (<em>re-energization test</em>) pada panel yang baru mengalami gangguan untuk 'melihat di mana asap keluar'.</p>
  </details>

  <details>
  <summary><h3>F. Pengamanan Barang Bukti untuk Uji Laboratorium Independen</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan prosedur pengujian destruktif atau analisis material lanjutan secara transparan bila diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan protokol uji bersama (<em>joint examination protocol</em>) sebelum komponen dibongkar oleh laboratorium independen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan uji laboratorium eksternal diperlukan: indikasi cacat material pabrik, sengketa klaim asuransi, atau insiden fatalitas.</li>
    <li>Pemilihan laboratorium terakreditasi dan penunjukan saksi pengamat dari pihak terkait (pabrikan, asuransi, pemilik).</li>
    <li>Protokol uji tertulis (<em>test protocol</em>): daftar langkah pengujian, instrumen, kriteria keberhasilan, dan larangan langkah tak disetujui.</li>
    <li>Jenis analisis lanjutan yang umum: pemeriksaan stereomikroskop, radiografi sinar-X komponen tertutup (MCB/sekering), dan SEM-EDS permukaan leleh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Joint examination protocol</em> adalah kesepakatan teknis tertulis yang mengatur metode inspeksi laboratorium bersama untuk mencegah tuduhan perusakan atau bias terhadap bukti fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan 5 elemen dalam permintaan uji lab: (1) Nomor kode bukti &amp; status segel, (2) Pertanyaan teknis spesifik yang ingin dijawab, (3) Metode non-destruktif dulu baru destruktif, (4) Perekaman video proses pembongkaran, (5) Pengembalian sisa sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemutus tenaga MCCB gagal trip saat terjadi arus gangguan. Pengujian X-ray dilakukan terlebih dahulu untuk melihat posisi pegas dan kontak internal sebelum selubung <em>molded case</em> dipotong secara mekanis. Latihan: tulis draf surat instruksi uji lab 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tata cara pengoperasian alat SEM-EDS atau prosedur akreditasi ISO/IEC 17025 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Mendukung kekuatan pembuktian laporan investigasi eksternal pada Bab 18. Sumber: [S7].</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan teknisi vendor membawa pulang komponen yang gagal 'untuk dicek di kantor pusat' tanpa segel dan protokol tertulis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pengumpulan Data Elektronik, Log Proteksi, dan Telemetri</h2></summary>
<p><strong>Catatan:</strong> Insiden listrik modern meninggalkan jejak digital beresolusi milidetik di dalam relai proteksi, SCADA, BMS, dan UPS. Bab ini mengajarkan cara mengekstrak, menyinkronkan, dan menganalisis bukti elektronik secara akurat.</p>

  <details>
  <summary><h3>A. Ekstraksi Sequence of Events (SOE) dari Relai Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan catatan waktu terperinci urutan aktivasi proteksi sebelum tertimpa memori baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan ekstraksi <em>SOE log</em> secara aman dan menafsirkan urutan kejadian dalam resolusi milidetik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan kapasitas memori melingkar (<em>circular buffer</em>) pada relai digital sehingga data berisiko tertimpa jika terlalu lama dibiarkan.</li>
    <li>Daftar informasi utama SOE: status perubahan kontak input/output, <em>pickup</em> elemen proteksi, perintah <em>trip</em>, dan sinyal gagal CB.</li>
    <li>Prinsip pengambilan data <em>read-only</em> tanpa mengubah parameter setelan relai asli.</li>
    <li>Verifikasi integritas berkas digital melalui perhitungan nilai <em>hash</em> (SHA-256) segera setelah pengunduhan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Sequence of Events (SOE)</em> adalah daftar kronologis digital yang mencatat setiap perubahan status biner atau ambang alarm sistem kelistrikan beserta penanda waktu (<em>timestamp</em>) beresolusi milidetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Segera lakukan cadangan (<em>backup</em>) ganda dan catat checksum: <code>sha256sum soe_relay01.csv</code>. Gunakan selisih waktu antar-baris $\Delta t = t_n - t_{n-1}$ untuk memeriksa kecepatan operasi pemutus tenaga.</p>
  <h4>Contoh &amp; latihan</h4><p>SOE relai feeder mencatat: <code>14:05:12.110</code> pickup overcurrent (50/51), <code>14:05:12.155</code> perintah trip keluar, <code>14:05:12.230</code> kontak bantu CB terbuka. Waktu buka aktual CB = $230 - 155 = 75\,\text{ms}$ (normal untuk CB vakum 3–5 siklus). Latihan: hitung durasi <em>clearing time</em> dari 5 baris SOE.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman logika setelan kurva proteksi relai (dibahas pada rumpun sistem proteksi).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan penyusunan garis waktu kronologis pada Bab 8. Sumber: [S7] [S8].</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>reset</em> atau <em>restart</em> pada relai digital sebelum data SOE dan rekaman gangguan diunduh.</p>
  </details>

  <details>
  <summary><h3>B. Pembacaan Osilografi Gangguan (COMTRADE) Dasar</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana bentuk gelombang arus dan tegangan membantu mengidentifikasi jenis serta durasi gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca informasi dasar berkas rekaman gangguan (format standar IEEE C37.111 / COMTRADE) untuk mendukung analisis insiden.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur berkas pasangan COMTRADE: berkas konfigurasi (<code>.cfg</code>), data gelombang (<code>.dat</code>), dan informasi tambahan (<code>.hdr</code>).</li>
    <li>Identifikasi visual jenis gangguan dari bentuk gelombang: hubung singkat satu fasa ke tanah, antar-fasa, atau tiga fasa.</li>
    <li>Pembacaan nilai puncak, RMS, dan lamanya arus gangguan (<em>fault duration</em>) dalam siklus atau milidetik.</li>
    <li>Perbandingan arus gangguan terukur terhadap nilai koordinasi kurva proteksi yang dirancang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Osilografi gangguan adalah perekaman bentuk gelombang arus dan tegangan berfrekuensi sampling tinggi sebelum, selama, dan sesudah terjadinya gangguan sistem tenaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan jumlah siklus gangguan ($N_c$) ke detik pada frekuensi $f$: $t_{\text{fault}} = N_c / f$. Contoh pada sistem 50 Hz, gangguan 12 siklus berlangsung $12 / 50 = 0{,}24\,\text{s}$ (240 ms).</p>
  <h4>Contoh &amp; latihan</h4><p>Berkas COMTRADE memperlihatkan arus fasa A melonjak dari 180 A ke 4.200 A RMS selama 6 siklus pada 50 Hz (120 ms), sedangkan fasa B dan C tetap stabil; tegangan fasa A turun 70%. Data ini membuktikan gangguan awal adalah <em>single-line-to-ground fault</em>. Latihan: hitung durasi dan energi $I^2 t$ relatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus perhitungan <em>short-circuit fault</em> IEC 60909 lengkap.</p>
  <h4>Keterkaitan</h4><p>Diuji silang dengan jejak <em>arc mapping</em> pada Bab 6 dan kondisi setelan relai pada Bab 9. Sumber: [S7].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rasio transformator arus (CT ratio) saat membaca berkas sekunder sehingga salah menghitung arus primer sepuluh hingga ratusan kali lipat.</p>
  </details>

  <details>
  <summary><h3>C. Sinkronisasi Waktu (Time-Stamp Drift) Antar Perangkat</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan urutan kronologi akibat jam internal SCADA, CCTV, relai, dan UPS yang tidak selaras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koreksi <em>clock offset</em> untuk menyatukan berbagai log digital ke satu acuan waktu tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa perangkat berdiri sendiri (<em>standalone</em>) sering mengalami pergeseran jam menit hingga jam jika tidak memakai NTP/PTP/GPS.</li>
    <li>Prosedur pengukuran <em>offset</em>: catat waktu tampilan perangkat bersamaan dengan waktu referensi standar (misalnya jam NTP/atom ponsel).</li>
    <li>Pemetaan tabel rekonsiliasi waktu dari minimal 3 sumber (CCTV, log akses pintu, SCADA/BMS).</li>
    <li>Memperhatikan perbedaan zona waktu (UTC vs waktu lokal) dan perubahan <em>daylight saving time</em> bila ada.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Time-stamp drift</em> adalah penyimpangan pembacaan jam internal suatu perangkat elektronik terhadap waktu referensi standar yang dapat membalik urutan sebab-akibat semu antarlog.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu terkoreksi: $t_{\text{benar}} = t_{\text{log}} - (t_{\text{perangkat saat cek}} - t_{\text{referensi saat cek}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pengecekan pada referensi <code>10:00:00</code>, jam CCTV menunjukkan <code>10:02:15</code> ($\text{offset} = +2\text{m}15\text{s}$), sedangkan jam UPS menunjukkan <code>09:58:50</code> ($\text{offset} = -1\text{m}10\text{s}$). Kejadian CCTV <code>08:32:15</code> dikoreksi menjadi <code>08:30:00</code>. Latihan: sinkronkan 4 catatan waktu dari 3 perangkat berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi jaringan NTP/PTP IEEE 1588 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah wajib sebelum membangun bagan garis waktu <em>Events and Causal Factors</em> pada Bab 8. Sumber: [S3] [S7].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan relai terlambat trip hanya karena jam SCADA berselisih 4 menit lebih cepat daripada jam UPS.</p>
  </details>

  <details>
  <summary><h3>D. Audit Log Izin Kerja, CMMS, dan Catatan Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap kondisi laten administratif dan teknis dari rekam jejak digital pemeliharaan sebelum kecelakaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah riwayat pemeliharaan preventif, izin kerja tertunda, dan kalibrasi alat ukur untuk melengkapi konteks sistemik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis histori CMMS (<em>Computerized Maintenance Management System</em>): apakah inspeksi panel ditunda (<em>backlog</em>) atau diulang karena gejala sama?</li>
    <li>Pemeriksaan izin kerja elektronik dan catatan <em>override/bypass</em> alarm atau <em>interlock</em> proteksi.</li>
    <li>Verifikasi tanggal kalibrasi dan sertifikat inspeksi instrumen uji tegangan yang digunakan korban.</li>
    <li>Audit rekam jejak perubahan parameter setelan (<em>firmware/settings audit log</em>) pada relai dan PLC.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Audit rekam jejak digital adalah penelaahan sistematis atas catatan historis operasional, pemeliharaan, dan izin kerja guna mengidentifikasi penyimpangan prosedural atau kegagalan berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tanggal jatuh tempo PM (<em>planned date</em>) terhadap tanggal penyelesaian aktual (<em>actual date</em>) untuk menghitung keterlambatan: $\text{PM Delay} = t_{\text{aktual}} - t_{\text{rencana}}$ pada 12 bulan terakhir sebelum insiden.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit CMMS pada panel MDP-2 mengungkap dua perintah kerja pengencangan torsi ditunda masing-masing 95 dan 140 hari akibat keterbatasan jadwal padam produksi. Temuan ini membuktikan kondisi laten manajerial sebelum kegagalan sambungan. Latihan: evaluasi 5 riwayat perintah kerja fiktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian administrasi kontrak tenaga alih daya di luar rekam jejak keselamatan.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan analisis <em>Unsafe Supervision</em> dan <em>Organizational Influences</em> pada Bab 14. Sumber: [S1] [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa dokumen izin kerja hari kejadian tanpa meninjau tren penundaan pemeliharaan enam hingga dua belas bulan sebelumnya.</p>
  </details>

  <details>
  <summary><h3>E. Integrasi Energi dan Kronologi Gangguan untuk Validasi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan data arus, waktu, dan nilai setelan proteksi untuk memverifikasi konsistensi fisik dengan kerusakan yang diamati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan perhitungan sederhana indeks energi termal ($I^2t$) guna membandingkan keparahan kerusakan fisik dengan rekaman relai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan metrik $I^2t$ (<em>let-through energy</em>) untuk memverifikasi apakah pemutus bekerja sesuai kurva waktu-arus (<em>Time-Current Curve</em>).</li>
    <li>Pemeriksaan ketidaksesuaian: bila kerusakan busur besar terjadi tetapi arus tercatat kecil, curigai kegagalan sensor atau <em>high-impedance fault</em>.</li>
    <li>Menyelaraskan nilai energi terhitung terhadap jejak kerusakan fisik Bab 6.</li>
    <li>Penyusunan lampiran tabel perbandingan data desain vs data aktual insiden.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Energi spesifik <em>let-through</em> ($I^2t$, satuan $\text{A}^2\text{s}$) merepresentasikan beban termal kumulatif yang diterima penghantar dan sambungan selama durasi gangguan berlangsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai pendekatan: $E_s = I_{\text{rms}}^2 \cdot t_{\text{fault}}$. Bandingkan nilai $E_s$ aktual dengan batas ketahanan termal kabel $k^2 S^2$ (konstanta $k$ tergantung material konduktor &amp; isolasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Arus gangguan terukur 3.000 A selama 0,15 s menghasilkan $I^2t = 3000^2 \times 0{,}15 = 1{,}35 \times 10^6\,\text{A}^2\text{s}$. Apabila kabel PVC tembaga 16 mm² memiliki batas sekitar $(115 \times 16)^2 = 3{,}39 \times 10^6\,\text{A}^2\text{s}$, isolasi tidak seharusnya meleleh seluruhnya—mengarahkan investigasi ke pemanasan lokal. Latihan: bandingkan dua skenario <em>clearing time</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan studi koordinasi proteksi penuh menggunakan perangkat lunak analisis sistem tenaga.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kuantitatif antara data elektronik (Bab 7) dan eliminasi hipotesis ilmiah (Bab 16). Sumber: [S7] [S8].</p>
  <h4>Kesalahan umum</h4><p>Memercayai klaim bahwa 'arus gangguan sangat kecil' tanpa memeriksa durasi pembukaan pemutus dan <em>let-through energy</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Wawancara Saksi dan Rekonstruksi Kronologi</h2></summary>
<p><strong>Catatan:</strong> Bukti fisik menjawab 'apa' yang terjadi, tetapi wawancara yang baik membantu menjelaskan 'bagaimana' dan 'mengapa' keputusan diambil pada saat kejadian. Bab ini menyajikan teknik wawancara kognitif non-intimidatif dan penyusunan bagan kronologi ECF.</p>

  <details>
  <summary><h3>A. Teknik Wawancara Kognitif Non-Intimidatif</h3></summary>
  <p><strong>Catatan:</strong> Memperoleh ingatan saksi secara maksimal dalam 24–48 jam pertama tanpa mengarahkan jawaban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun pembukaan wawancara, pertanyaan terbuka, dan penutup yang meminimalkan kecemasan saksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan urgensi jendela 24–48 jam: ingatan manusia cepat memudar dan mudah terpengaruh percakapan rekan (<em>post-event contamination</em>).</li>
    <li>Prinsip wawancara terpisah (satu saksi per sesi) di ruang tenang dan netral di luar TKP.</li>
    <li>Tahapan wawancara kognitif: membangun rapor, narasi bebas tanpa interupsi, pertanyaan klarifikasi terbuka, dan perubahan sudut pandang.</li>
    <li>Larangan pertanyaan menghakimi ('mengapa Anda tidak...'), pertanyaan menggiring (<em>leading</em>), dan penggunaan jargon teknis membingungkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Wawancara kognitif adalah teknik penggalian informasi terstruktur yang membantu saksi memulihkan konteks mental dan fisik kejadian secara akurat tanpa tekanan atau sugesti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan formula pembukaan netral: (1) Jelaskan tujuan mencari akar masalah sistemik (bukan menyalahkan), (2) Tegaskan hak beristirahat atau didampingi perwakilan pekerja, (3) Minta saksi menceritakan dari 30 menit sebelum kejadian dengan kata-katanya sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih bertanya 'Apakah Anda lupa mengecek tegangan?', gunakan 'Ceritakan langkah apa saja yang Anda lakukan tepat setelah membuka pintu panel hingga terdengar bunyi percikan.' Latihan: ubah 5 pertanyaan menggiring menjadi pertanyaan terbuka netral.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur interogasi hukum pidana atau pemeriksaan saksi di bawah sumpah.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterbukaan yang dibangun oleh prinsip <em>Just Culture</em> pada Bab 3. Sumber: [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Mewawancarai tiga saksi secara bersamaan di satu ruangan sehingga pernyataan satu orang memengaruhi ingatan dua saksi lainnya.</p>
  </details>

  <details>
  <summary><h3>B. Pemisahan Fakta Teramati, Asumsi, dan Opini Subjektif</h3></summary>
  <p><strong>Catatan:</strong> Menyaring isi catatan wawancara agar hanya pernyataan berbasis indera dan bukti yang masuk ke dalam kronologi inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberi kode kategorisasi pada setiap pernyataan saksi dalam transkrip wawancara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kategori pernyataan: Fakta indrawi (dilihat, didengar, tercium), Kesimpulan/asumsi ('mungkin CB rusak'), dan Opini/penilaian ('dia biasanya ceroboh').</li>
    <li>Cara menelusuri dasar pernyataan asumsi dengan pertanyaan lanjutan: 'Apa yang Anda lihat sehingga berpikir demikian?'</li>
    <li>Penanganan kontradiksi antar-saksi tanpa menuduh salah satu berbohong (kemungkinan perbedaan sudut pandang atau posisi).</li>
    <li>Tinjauan ulang ringkasan catatan (<em>member check</em>) oleh saksi di akhir sesi untuk mencegah salah kutip.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fakta teramati adalah informasi spesifik yang dialami langsung melalui indera saksi (misalnya cahaya kilatan, bau hangus, bacaan angka alat ukur) dan dapat diuji terhadap bukti lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai catatan wawancara dengan 3 kode warna/huruf: <code>[F]</code> untuk fakta teramati langsung, <code>[A]</code> untuk asumsi/inferensi yang wajib diuji ulang, dan <code>[O]</code> untuk opini yang dikeluarkan dari konstruksi kronologi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kutipan: 'Saya dengar bunyi dengung keras dari kubikel 3 <code>[F]</code>, pasti karena relai salah setel <code>[A]</code>, memang tim proyek sebelumnya kurang rapi <code>[O]</code>.' Hanya pernyataan <code>[F]</code> yang langsung dimasukkan ke garis waktu utama. Latihan: beri label pada paragraf wawancara sepanjang 10 kalimat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis linguistik forensik untuk deteksi kebohongan.</p>
  <h4>Keterkaitan</h4><p>Menjadi filter kualitas data sebelum masuk ke bagan ECF pada Subbab 8.4. Sumber: [S1] [S3] [S7].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gosip atau opini rekan kerja tentang kebiasaan korban sebagai fakta dalam laporan investigasi.</p>
  </details>

  <details>
  <summary><h3>C. Triangulasi Kesaksian dengan Bukti Fisik dan Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan keyakinan kronologi dengan memverifikasi minimal dua sumber informasi independen untuk setiap titik kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun matriks triangulasi guna menandai kesesuaian maupun konflik antarbukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip triangulasi: satu pernyataan saksi saja tidak cukup untuk mengunci peristiwa kritis apabila tersedia bukti fisik/digital.</li>
    <li>Metode menyandingkan keterangan posisi berdiri saksi dengan sudut pandang CCTV dan pola sebaran jelaga.</li>
    <li>Mengidentifikasi alasan teknis saat ingatan waktu manusia meleset (stres memperpanjang persepsi durasi detik).</li>
    <li>Resolusi konflik bukti: prioritas bukti objektif terkalibrasi tanpa mengabaikan konteks wawancara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Triangulasi bukti adalah proses membandingkan informasi dari tiga kategori sumber independen—manusia (saksi), fisik (TKP), dan elektronik (log/CCTV)—untuk memvalidasi konsistensi peristiwa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 4 kolom: <code>Peristiwa Kunci | Keterangan Saksi | Bukti Fisik/Digital | Status (Konsisten/Konflik/Belum Terverifikasi)</code>. Setiap status 'Konflik' wajib diselidiki sebelum kesimpulan ditarik.</p>
  <h4>Contoh &amp; latihan</h4><p>Saksi menyatakan lampu indikator panel 'menyala hijau' selama 2 menit sebelum ledakan, tetapi log SCADA menunjukkan pemutus masuk 0,8 detik sebelum arus gangguan melonjak. Tim menemukan bohlam merah indikator putus—menjelaskan ketidaksesuaian persepsi. Latihan: rekonsiliasi 3 titik konflik bukti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori psikofisika memori darurat secara akademis.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan hasil Bab 6 (fisik) dan Bab 7 (elektronik) ke dalam validasi kronologi terpadu. Sumber: [S3] [S7].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontradiksi kecil antara keterangan saksi dan log digital yang ternyata merupakan petunjuk kerusakan indikator tersembunyi.</p>
  </details>

  <details>
  <summary><h3>D. Penyusunan Bagan Events and Causal Factors (ECF)</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan urutan kejadian dari kiri ke kanan lengkap dengan kondisi pendukung di atas dan di bawah garis waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun bagan <em>ECF Chart</em> sederhana untuk sebuah insiden listrik menggunakan simbol baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen baku ECF: kotak persegi panjang (<em>event</em>/kejadian aktif berisi kata kerja &amp; waktu) dan oval/elips (<em>condition</em>/kondisi pendukung).</li>
    <li>Garis solid untuk urutan fakta terverifikasi dan garis putus-putus untuk hipotesis atau peristiwa yang belum terkonfirmasi.</li>
    <li>Pencakupan rentang waktu yang memadai: mulai dari keputusan desain/pemeliharaan relevan (kondisi awal) hingga akhir tanggap darurat.</li>
    <li>Identifikasi <em>Critical Event</em> atau peristiwa kunci yang langsung memicu kerugian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Bagan <em>Events and Causal Factors (ECF)</em> adalah peta visual kronologis yang menyatukan seluruh urutan kejadian terverifikasi bersama kondisi situasional yang memungkinkan setiap kejadian berlangsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penulisan kotak <em>event</em>: wajib memiliki satu subjek, satu kata kerja aktif, dan cap waktu. Contoh benar: <code>14:04 — Teknisi membuka pintu kompartemen kabel Panel MDP-2</code>. Contoh salah: <code>Kesalahan pembukaan panel</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada insiden <em>backfeed</em> UPS, bagan ECF merentang dari H-14 bulan (perubahan kabel kontrol tanpa pembaruan gambar), H-2 hari (permintaan izin kerja disetujui tanpa verifikasi lapangan), hingga H+0 <code>09:20</code> (uji ketiadaan tegangan menemukan 231 V). Latihan: gambarkan 6 <em>event</em> dan 4 <em>condition</em> untuk satu kasus singkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengharuskan penggunaan perangkat lunak diagram tertentu; sketsa manual atau papan tulis terstruktur sama efektifnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta dasar untuk penempelan <em>5-Why</em> (Bab 11), lubang <em>Swiss Cheese</em> (Bab 13), dan identifikasi titik pengawasan (Bab 14). Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kondisi pasif ke dalam kotak <em>event</em> atau gagal menunjukkan hubungan urutan waktu sebelum hari kejadian.</p>
  </details>

  <details>
  <summary><h3>E. Identifikasi Kesenjangan Informasi (Information Gap)</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bagian mana dari kronologi yang masih kosong atau spekulatif agar tim dapat merencanakan langkah verifikasi lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat daftar <em>information gap</em> terprioritas dan menetapkan tindakan penutupan bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa menandai 'tidak diketahui' secara jujur jauh lebih bernilai daripada mengisi kekosongan dengan dugaan.</li>
    <li>Contoh kesenjangan umum: siapa yang mengubah posisi sakelar terakhir, apakah alat ukur sudah diuji di sumber diketahui, kapan penutup panel dilepas.</li>
    <li>Menilai dampak kesenjangan: apakah kritis terhadap kesimpulan akar masalah atau sekadar detail latar belakang.</li>
    <li>Menutup kesenjangan dengan wawancara susulan terarah, tinjauan CCTV eksternal, atau uji coba simulasi aman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Information gap</em> adalah ketidakpastian atau ketiadaan bukti objektif pada segmen tertentu dari kronologi atau analisis kausal yang berpotensi mengubah kesimpulan investigasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelola kesenjangan menggunakan tabel 4 kolom: <code>ID Gap | Pertanyaan Belum Terjawab | Dampak pada Kesimpulan (Tinggi/Sedang/Rendah) | Tindakan &amp; Target Tanggal</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah ECF pertama tersusun, muncul pertanyaan kritis: 'Apakah sakelar transfer UPS berada pada posisi AUTO atau MANUAL pukul 09.10?' (Dampak Tinggi). Tindakan: unduh log panel kontrol UPS dan konfirmasi ulang operator shift malam sebelum pukul 17.00. Latihan: identifikasi 3 <em>gap</em> dari skenario tak lengkap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur perpanjangan izin investigasi hukum eksternal.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan agenda pengujian hipotesis secara disiplin pada Bab 16. Sumber: [S1] [S7].</p>
  <h4>Kesalahan umum</h4><p>Memaksakan penyelesaian rapat analisis cepat dengan menebak jawaban atas kesenjangan informasi kritis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Analisis Kondisi Tidak Aman (Unsafe Condition)</h2></summary>
<p><strong>Catatan:</strong> Kondisi fisik, lingkungan, dan degradasi peralatan sering menjadi jebakan diam yang menunggu interaksi manusia. Bab ini menyediakan kerangka sistematis untuk mengaudit seluruh kategori kondisi tidak aman pada instalasi listrik.</p>

  <details>
  <summary><h3>A. Klasifikasi Kondisi Fisik Berbahaya pada Instalasi Listrik</h3></summary>
  <p><strong>Catatan:</strong> Mengenali cacat fisik utama peralatan dan ruang listrik yang memicu atau memperparah kecelakaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan audit fisik terstruktur menggunakan taksonomi kondisi tidak aman kelistrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok proteksi &amp; isolasi: pelindung bagian bertegangan hilang (<em>missing guard/dead-front</em>), isolasi retak, dan pembumian peralatan terputus.</li>
    <li>Kelompok konfigurasi ruang: jarak kerja bebas (<em>working clearance</em>) terhalang penyimpanan barang, jalur evakuasi sempit, dan pintu panel macet.</li>
    <li>Kelompok identifikasi &amp; penandaan: label sirkuit hilang/salah, tidak ada rambu bahaya tegangan, serta kode warna kabel tak konsisten.</li>
    <li>Kelompok alat kerja: alat uji tegangan rusak, kabel ekstensi disambung tidak layak, dan perkakas berinsulasi terkelupas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Unsafe condition</em> adalah keadaan fisik, material, atau lingkungan kerja yang memiliki potensi menimbulkan bahaya listrik apabila tidak dikoreksi atau berinteraksi dengan pekerjaan manusia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa 4 kategori (Proteksi/Isolasi, Ruang/Akses, Identifikasi, Perkakas) untuk mengelompokkan seluruh temuan foto TKP dan hasil inspeksi aset sejenis.</p>
  <h4>Contoh &amp; latihan</h4><p>Di belakang ruang gardu ditemukan tumpukan kardus menghalangi akses panel sehingga jarak bebas tersisa hanya 40 cm (jauh di bawah kebutuhan kerja aman), ditambah satu penutup plastik busbar retak. Keduanya dicatat sebagai kondisi tidak aman terpisah. Latihan: kategorikan 8 temuan inspeksi panel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar dimensi jarak bebas spesifik tiap edisi kode instalasi NEC/IEC (dibahas pada Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menjadi data cabang <em>Machine</em> dan <em>Environment</em> pada diagram Fishbone Bab 12. Sumber: [S1] [S8].</p>
  <h4>Kesalahan umum</h4><p>Mencatat kondisi tidak aman hanya sebagai 'kebersihan kurang' tanpa mengaitkannya dengan risiko kontak listrik atau kegagalan evakuasi.</p>
  </details>

  <details>
  <summary><h3>B. Kegagalan Pemeliharaan (Condition of Maintenance)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan edisi terbaru NFPA 70E-2024 yang menegaskan pentingnya kondisi pemeliharaan peralatan terhadap kinerja proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah keterlambatan atau cacat pemeliharaan menurunkan keandalan peralatan pemutus saat insiden.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penekanan NFPA 70E-2024 bahwa program keselamatan listrik wajib mempertimbangkan <em>condition of maintenance</em> peralatan.</li>
    <li>Dampak kelelahan mekanis &amp; gemuk mengering pada pemutus tenaga: waktu trip melambat atau gagal membuka penuh.</li>
    <li>Penumpukan debu konduktif, serangga, dan oksidasi yang memicu <em>flashover</em> antar-fasa.</li>
    <li>Menilai kesesuaian riwayat uji fungsional pemutus terhadap rekomendasi pabrikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Condition of maintenance</em> merujuk pada tingkat kesiapan dan keandalan aktual peralatan listrik serta perangkat proteksi berdasarkan kepatuhan terhadap jadwal inspeksi, pembersihan, dan pengujian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih waktu operasi: $\Delta t_{\text{trip}} = t_{\text{aktual}} - t_{\text{desain}}$. Bila sebuah pemutus butuh waktu 180 ms alih-alih 60 ms akibat mekanisme macet, energi gangguan yang lolos melonjak tiga kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil pemeriksaan menemukan mekanisme pegas MCCB tersendat debu pabrik yang tidak dibersihkan selama 4 tahun sehingga pemutus gagal trip tepat waktu saat korsleting. Temuan dikaitkan langsung ke kewajiban evaluasi pemeliharaan NFPA 70E-2024. Latihan: evaluasi dampak keterlambatan PM terhadap risiko.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur rinci perawatan tahunan tiap jenis relai atau transformator.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke data <em>backlog</em> CMMS yang diekstrak pada Bab 7 dan rekomendasi CAPA Bab 17. Sumber: [S8].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan nilai energi gangguan sesuai desain awal tahun 2010 meski pemutus tenaga tidak pernah diuji ulang selama lebih dari satu dekade.</p>
  </details>

  <details>
  <summary><h3>C. Modifikasi Tidak Terdokumentasi dan Drift As-Built</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bahaya tersembunyi akibat perubahan instalasi di lapangan yang tidak tercermin di gambar teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak kesenjangan antara diagram satu garis resmi dengan pengawatan fisik aktual di panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh modifikasi ilegal/tak tercatat: <em>jumper</em> sementara yang ditinggalkan, penggantian nilai pemutus lebih besar tanpa cek kabel, dan penambahan beban liar.</li>
    <li>Risiko fatal bagi pekerja berikutnya saat mengandalkan gambar <em>as-built</em> usang untuk menentukan sumber isolasi.</li>
    <li>Ketiadaan proses <em>Management of Change (MOC)</em> sebagai pemicu utama terjadinya <em>configuration drift</em>.</li>
    <li>Protokol penelusuran fisik (<em>wire tracing</em>) untuk memastikan kebenaran sumber daya di titik kejadian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Configuration drift</em> adalah perbedaan progresif antara kondisi fisik aktual suatu instalasi listrik dengan dokumentasi gambar teknik, label panel, dan skema proteksi resminya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit konsistensi 3 titik: <code>Gambar Satu Garis <-> Label Fisik Panel <-> Jalur Kabel Aktual</code>. Catat setiap ketidaksesuaian dengan kode <code>DRIFT-[LOKASI]</code> untuk ditindaklanjuti pada seluruh panel terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Insiden <em>backfeed</em> terjadi akibat kabel suplai sementara proyek 2023 yang tetap terhubung ke busbar bawah tanpa dicatat di gambar <em>as-built</em> 2024. Ketidaksesuaian ini langsung menyebabkan kegagalan isolasi pada hari kejadian. Latihan: rancang daftar periksa audit <em>drift</em> panel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata cara pembuatan gambar CAD atau notasi IEC 60617.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan pengendalian perubahan (ISO 45001 klausul 8.1.3) pada Bab 17. Sumber: [S3] [S8] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan teknisi karena tidak mengetahui sumber suplai tersembunyi yang memang tidak tercantum pada gambar resmi fasilitas.</p>
  </details>

  <details>
  <summary><h3>D. Faktor Lingkungan Kerja dalam Degradasi dan Kecelakaan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pengaruh suhu, kelembapan, debu, korosi, dan pencahayaan terhadap kegagalan peralatan maupun kinerja manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan faktor lingkungan sebagai pemicu fisik kerusakan isolator sekaligus faktor pengganggu persepsi pekerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh fisik: kelembapan tinggi dan kondensasi (menurunkan resistansi permukaan), gas korosif (sulfida/klorida), dan suhu ruang berlebih.</li>
    <li>Pengaruh debu konduktif (logam, karbon) yang membentuk jalur penghantar pada permukaan isolator.</li>
    <li>Pengaruh ergonomi dan persepsi pekerja: pencahayaan redup, kebisingan tinggi yang menghalangi komunikasi lisan, dan ruang sempit panas.</li>
    <li>Pengukuran sederhana pascainsiden (lux meter, thermohygrometer, sound level meter) untuk mendokumentasikan kondisi objektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor lingkungan kerja mencakup kondisi fisik sekitar yang dapat mempercepat kerusakan peralatan kelistrikan atau memperbesar kemungkinan terjadinya kekeliruan operasional manusia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kondisi terukur dengan spesifikasi desain ruang listrik (misalnya kelas IP selungkup panel dan rentang suhu kerja 5–40 °C). Selisih positif suhu atau kelembapan konstan diklasifikasikan sebagai kondisi pemicu degradasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Panel inverter diletakkan di dekat saluran uap proses tanpa segel IP54 memadai; kelembapan tercatat 89% RH dengan kondensasi di permukaan PCB. Kondisi ini memicu <em>tracking</em> antar-jalur tegangan tinggi. Latihan: identifikasi 4 interaksi lingkungan-peralatan pada ruang panel terbuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain HVAC ruang listrik atau perhitungan pendinginan busbar.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi langsung dengan analisis <em>Preconditions for Unsafe Acts</em> (lingkungan fisik) pada HFACS Bab 14. Sumber: [S1] [S11].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor pencahayaan redup atau kebisingan tinggi di dekat genset saat menilai mengapa teknisi salah membaca label sirkuit.</p>
  </details>

  <details>
  <summary><h3>E. Matriks Penilaian Paparan dan Prioritas Kondisi Tidak Aman</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan puluhan temuan kondisi fisik agar tim tidak kewalahan memperbaiki hal minor sebelum bahaya utama tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai skor risiko residual tiap kondisi tidak aman guna menetapkan urutan prioritas perbaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter penilaian: kemungkinan interaksi/pemicu (<em>likelihood</em>), keparahan potensi dampak (<em>severity</em>), dan frekuensi paparan pekerja (<em>exposure</em>).</li>
    <li>Pemisahan tindakan segera (<em>immediate fix</em>) untuk bahaya tinggi vs penjadwalan terencana (<em>backlog</em>) untuk risiko rendah.</li>
    <li>Kewajiban memverifikasi apakah kondisi fisik serupa ditemukan di ruangan atau bangunan lain.</li>
    <li>Dokumentasi <em>before-after</em> berfoto untuk membuktikan kondisi tidak aman telah tuntas diperbaiki.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks risiko temuan investigasi adalah alat kuantitatif sederhana untuk mengurutkan koreksi kondisi tidak aman berdasarkan potensi keparahan dan peluang terjadinya paparan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan skor prioritas: $R = S \times L \times E$ (masing-masing skala 1–3; skor maksimum 27). Temuan dengan $R \ge 12$ masuk kategori prioritas tinggi dan harus segera dikendalikan sementara.</p>
  <h4>Contoh &amp; latihan</h4><p>Penutup <em>dead-front</em> hilang pada panel produksi sibuk ($S=3, L=3, E=3 \Rightarrow R=27$) diprioritaskan di atas label pintu luar panel gudang yang sedikit pudar ($S=1, L=2, E=1 \Rightarrow R=2$). Latihan: urutkan 5 temuan kondisi tidak aman dari risiko tertinggi ke terendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian <em>risk assessment</em> kuantitatif penuh sebelum pekerjaan bertegangan (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Menjadi daftar input untuk prioritas CAPA berbasis hierarki kontrol pada Bab 17. Sumber: [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Mengukur keberhasilan tindak lanjut hanya dari jumlah temuan minor yang cepat ditutup sementara temuan skor 27 tertunda pengadaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Analisis Tindakan Tidak Aman (Unsafe Act) dan Batasan Menyalahkan Individu</h2></summary>
<p><strong>Catatan:</strong> Hampir setiap kecelakaan listrik melibatkan tindakan manusia tepat sebelum pelepasan energi. Bab ini mengajarkan cara mengklasifikasikan kekeliruan secara ilmiah tanpa terjebak pada budaya menyalahkan individu.</p>

  <details>
  <summary><h3>A. Pembedaan Error (Kekeliruan Tak Disengaja) vs Violation (Pelanggaran)</h3></summary>
  <p><strong>Catatan:</strong> Meletakkan dasar analisis perilaku yang adil dengan memisahkan kegagalan kognitif tidak sengaja dari penyimpangan prosedur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan <em>error</em> dan <em>violation</em> dari bukti perilaku dan konteks tugas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>error</em>: kegagalan mencapai hasil yang diniatkan meskipun individu berniat bekerja dengan benar.</li>
    <li>Definisi <em>violation</em>: penyimpangan yang disengaja dari prosedur operasi standar, instruksi, atau aturan tertulis.</li>
    <li>Mengapa <em>violation</em> pun tidak otomatis berarti niat jahat (sering kali demi mengejar target waktu atau keterbatasan alat).</li>
    <li>Implikasi pemilihan solusi: pelatihan/alat bantu tidak menyelesaikan masalah <em>violation</em> rutin bila insentif produksi bertentangan dengan keselamatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Menurut taksonomi Reason dan HFACS, <em>unsafe acts</em> terbagi menjadi <em>errors</em> (kegagalan pemrosesan informasi tanpa niat menyimpang) dan <em>violations</em> (penyimpangan sadar dari aturan yang berlaku).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kategori dengan dua pertanyaan: (1) Apakah pekerja menyadari tindakannya berbeda dari prosedur saat melakukannya? Jika 'tidak' → <em>Error</em>. (2) Jika 'ya', apakah maksudnya merusak sistem atau menyelesaikan pekerjaan? Selidiki faktor pendorong sistemik.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi melewatkan satu baris daftar periksa saat terganggu panggilan radio darurat (<em>error</em>). Sebaliknya, teknisi sengaja melepas pengunci pintu panel agar dapat menyetel parameter lebih cepat di tengah tekanan produksi (<em>routine violation</em>). Latihan: kategorikan 5 skenario kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konsekuensi sanksi disiplin ketenagakerjaan secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang utama menuju klasifikasi HFACS Level 1 pada Bab 14. Sumber: [S11] [S12].</p>
  <h4>Kesalahan umum</h4><p>Melabeli semua tindakan tidak aman sebagai 'pelanggaran disiplin' tanpa memeriksa apakah pekerja benar-benar sadar atau terganggu secara kognitif.</p>
  </details>

  <details>
  <summary><h3>B. Skill-Based Error, Rule-Based Mistake, dan Knowledge-Based Mistake</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi mekanisme mental di balik kekeliruan teknisi listrik agar solusi teknis dapat tepat sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan <em>slip, lapse,</em> kesalahan berbasis aturan, dan kesalahan berbasis pengetahuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Skill-based error</em> (<em>slips</em> &amp; <em>lapses</em>): gangguan perhatian atau ingatan pada tugas rutin yang sudah dikuasai (salah menekan tombol, lupa mengencangkan satu baut).</li>
    <li><em>Rule-based mistake</em>: memilih prosedur yang salah akibat salah membaca konteks situasi (menggunakan prosedur panel A untuk panel B).</li>
    <li><em>Knowledge-based mistake</em>: kegagalan pemecahan masalah pada situasi baru/tidak dikenal karena model mental tidak lengkap.</li>
    <li>Kesesuaian perbaikan: <em>interlock</em>/daftar periksa fisik untuk <em>slip/lapse</em>, visual/label jelas untuk <em>rule-based</em>, pelatihan simulasi untuk <em>knowledge-based</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Model <em>SRK (Skill-Rule-Knowledge)</em> Rasmussen yang diadopsi dalam HFACS mengklasifikasikan kekeliruan manusia berdasarkan tingkat pemrosesan kognitif saat tugas berlangsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan kondisi mental tugas: (1) Apakah tugas dilakukan otomatis/rutin? → Cek <em>slip/lapse</em>. (2) Apakah pekerja mengikuti pola prosedur standar yang salah pilih? → <em>Rule-based</em>. (3) Apakah pekerja menghadapi kondisi abnormal baru tanpa panduan? → <em>Knowledge-based</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi ahli salah mengembalikan sakelar pemisah di sebelah kanan padahal ingin mengoperasikan sakelar kiri karena dua tuas identik berdampingan saat kelelahan (<em>skill-based slip</em>). Solusi terbaik adalah pembedaan bentuk fisik/warna dan interlock, bukan sekadar pengarahan ulang. Latihan: petakan 6 contoh kesalahan listrik ke model SRK.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teori neurosains atensi secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Membantu perancangan kontrol rekayasa dan administratif yang efektif pada Bab 17. Sumber: [S11].</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan pelatihan ulang teori dasar bagi teknisi senior yang sebenarnya mengalami <em>skill-based slip</em> akibat desain panel membingungkan.</p>
  </details>

  <details>
  <summary><h3>C. Tipe Pelanggaran: Routine, Situational, dan Exceptional</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana lingkungan kerja dan konflik prioritas mendorong terjadinya jalan pintas secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali tiga pola pelanggaran prosedur beserta akar pendorong organisasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Routine violation</em>: jalan pintas yang sudah menjadi kebiasaan harian kelompok dan dibiarkan pengawas.</li>
    <li><em>Situational violation</em>: penyimpangan karena kondisi fisik, alat, atau jadwal membuat kepatuhan terhadap SOP tidak praktis atau mustahil.</li>
    <li><em>Exceptional violation</em>: penyimpangan terisolasi dan jarang terjadi yang tidak mencerminkan kebiasaan kerja maupun paksaan kondisi.</li>
    <li>Cara membedakan pelanggaran rutin melalui wawancara pekerja lain: 'Bagaimana tim biasanya menyelesaikan tugas ini saat sibuk?'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Routine violation</em> terjadi ketika penyimpangan dari prosedur dilakukan berulang kali dan diterima sebagai norma informal oleh kelompok kerja atau pengawasan yang longgar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sistemik pelanggaran: apabila ≥ 2 teknisi lain mengaku pernah mengambil jalan pintas yang sama pada 6 bulan terakhir, perlakukan temuan sebagai kegagalan sistem/norma (<em>routine/situational</em>), bukan kasus individu.</p>
  <h4>Contoh &amp; latihan</h4><p>Prosedur mengharuskan pengambilan alat uji cadangan dari gudang utama berjarak 400 m; akibat keterbatasan stok, teknisi terbiasa memakai obeng tes tidak terstandar (<em>situational</em> berkembang menjadi <em>routine violation</em>). Latihan: klasifikasikan 4 skenario penyimpangan prosedur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tindakan sabotase kriminal yang disengaja.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan penelusuran ke level <em>Unsafe Supervision</em> dan iklim organisasi pada Bab 14. Sumber: [S11] [S12].</p>
  <h4>Kesalahan umum</h4><p>Memecat pekerja pertama yang ketahuan melakukan <em>routine violation</em> tanpa memperbaiki faktor yang mendorong seluruh tim melakukan hal yang sama.</p>
  </details>

  <details>
  <summary><h3>D. Substitution Test untuk Menilai Konteks Sistemik</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan uji praktis guna mengetahui apakah kekeliruan yang terjadi bersifat personal atau jebakan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan <em>substitution test</em> secara objektif bersama anggota tim investigasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah <em>substitution test</em>: bayangkan pekerja lain dengan pelatihan, pengalaman, dan kelelahan serupa ditempatkan di situasi yang persis sama.</li>
    <li>Interpretasi hasil: jika rekan sejawat berkemungkinan besar mengambil keputusan yang sama, kesalahan tersebut bersifat sistemik.</li>
    <li>Mengukur pengaruh <em>error-forcing conditions</em>: tekanan waktu, instruksi ganda, alat uji buruk, dan pencahayaan minim.</li>
    <li>Penggunaan hasil uji untuk menentukan fokus rekomendasi perbaikan pada sistem, bukan teguran pribadi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Substitution test</em> (Reason) adalah uji pemikiran objektif yang menanyakan apakah dua atau tiga orang berkeahlian serupa akan berperilaku identik apabila menghadapi rangkaian kondisi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan hasil uji secara jujur: 'Dalam kondisi X, Y, dan Z, probabilitas orang lain melakukan langkah serupa adalah [Tinggi/Sedang/Rendah], sehingga fokus utama perbaikan diarahkan ke [Sistem/Pembinaan/Investigasi Lanjutan].'</p>
  <h4>Contoh &amp; latihan</h4><p>Pada insiden salah mematikan feeder, 3 dari 4 teknisi senior saat ditunjukkan foto panel tanpa label jelas juga memilih sakelar yang salah. <em>Substitution test</em> membuktikan sistem penandaan gagal, bukan individu lalai. Latihan: jalankan simulasi uji pada 2 kasus kecelakaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak dimaksudkan sebagai pembelaan hukum untuk membebaskan kewajiban kontraktual pihak tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjaga objektivitas <em>Just Culture</em> (Bab 3) dan mengurangi <em>fundamental attribution error</em> (Bab 5). Sumber: [S11] [S12].</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji secara tidak adil dengan membandingkan tindakan panik korban di ruang gelap terhadap penilaian santai di ruang rapat ber-AC.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa Investigasi Tidak Boleh Berhenti di &#x27;Human Error&#x27;</h3></summary>
  <p><strong>Catatan:</strong> Menutup paruh pertama buku dengan menegaskan bahwa kesalahan manusia adalah titik awal penyelidikan, bukan garis finis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memformulasikan ulang pernyataan 'human error' menjadi minimal tiga pertanyaan penelusuran ke hulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paradigma modern keselamatan (<em>new view</em>): kesalahan manusia merupakan gejala dari ketidaksesuaian sistem kerja.</li>
    <li>Data literatur HFACS (Shappell &amp; Wiegmann): 70–80% insiden berisiko tinggi melibatkan faktor manusia, tetapi hampir selalu didahului kondisi laten.</li>
    <li>Dampak buruk menutup laporan di 'human error': masalah sama terus menanti pekerja berikutnya.</li>
    <li>Jembatan menuju metode RCA terstruktur pada Bagian II (5-Why, Fishbone, Swiss Cheese, HFACS, FTA).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip 'human error is the starting point' menegaskan bahwa identifikasi kekeliruan pekerja harus selalu memicu penyelidikan lanjutan tentang kondisi yang memicu dan memungkinkan kekeliruan itu terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali kalimat 'pekerja salah...' muncul di rapat tim, wajib ajukan lanjutan: (1) Mengapa tindakan itu tampak masuk akal baginya saat itu? (2) Penghalang fisik apa yang gagal menangkap kekeliruannya? (3) Keputusan manajemen mana yang menciptakan kondisi tersebut?</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah laporan lama menulis akar masalah: 'Teknisi lupa mengenakan pelindung saat menguji busbar.' Saat diinvestigasi ulang, ditemukan jadwal perbaikan berulang kali dipercepat tanpa jeda istirahat dan tidak ada penghalang pengaman permanen. Latihan: perbaiki 3 kesimpulan lama yang berhenti di <em>human error</em>.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metodologi investigasi; tidak membahas psikologi motivasi keselamatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke Bab 11 (Metode 5-Why) dan Bab 14 (HFACS). Sumber: [S4] [S11] [S12].</p>
  <h4>Kesalahan umum</h4><p>Menerima rekomendasi tunggal 'peringatkan seluruh pekerja agar lebih berhati-hati' sebagai tindakan korektif sah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Metode 5-Why: Prinsip, Eksekusi, dan Percabangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan teknik 5-Why secara disiplin untuk menelusuri rantai sebab-akibat dari insiden kelistrikan menuju kegagalan sistem manajemen. Termasuk di dalamnya pendekatan bercabang untuk insiden yang memiliki lebih dari satu penyebab.</p>

  <details>
  <summary><h3>A. Filosofi 5-Why dan Batasan Penelusuran Linier</h3></summary>
  <p><strong>Catatan:</strong> Memahami kekuatan kesederhanaan metode 5-Why sekaligus mengenali situasi ketika satu rantai lurus tidak lagi memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan metode 5-Why tepat digunakan dan kapan harus dikombinasikan dengan metode bercabang atau grafik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal-usul 5-Why dalam <em>Toyota Production System</em> dan adopsinya oleh OSHA sebagai alat investigasi cepat.</li>
    <li>Mengapa angka 'lima' adalah pedoman umum, bukan batas kaku (kadang cukup 3 langkah, sering perlu 6–7 langkah).</li>
    <li>Keterbatasan utama: rentan menghasilkan jawaban tunggal subjektif pada sistem listrik yang memiliki kegagalan paralel.</li>
    <li>Kesalahan umum menghentikan penelusuran di gejala fisik atau tindakan individu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Metode <em>5-Why</em> adalah teknik tanya-jawab kausal berulang yang menelusuri sebuah masalah teramati hingga menemukan kegagalan sistem atau proses mendasar yang dapat diperbaiki.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari pernyataan masalah faktual (<code>Problem Statement</code>), lalu ulangi pertanyaan 'Mengapa kondisi tersebut terjadi?' dengan setiap jawaban wajib didukung bukti terverifikasi dari Bab 6–8.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sekering lampu kontrol putus akibat kabel terkelupas gesekan pintu panel, rantai 4-Why lurus sudah cukup memadai. Sebaliknya, pada ledakan switchgear 20 kV yang melibatkan kegagalan relai sekaligus salah isolasi, gunakan <em>5-Why</em> bercabang. Latihan: evaluasi 3 skenario mana yang cocok memakai 5-Why linier.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis kuantitatif keandalan jaringan seperti <em>Fault Tree Analysis</em> pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode inti lanjutan setelah penyaringan awal fakta pada bagan ECF Bab 8. Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menganggap 5-Why selesai hanya karena sudah bertanya tepat lima kali meski jawaban kelima masih berbunyi 'kurang teliti'.</p>
  </details>

  <details>
  <summary><h3>B. Penulisan Pernyataan Masalah Berbasis Fakta Objektif</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kualitas awal penelusuran kausal agar rantai pertanyaan tidak langsung melenceng akibat rumusan masalah bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan <em>problem statement</em> yang spesifik, bebas asumsi penyebab, dan terukur waktu serta lokasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria rumusan masalah baik: menjelaskan <em>apa</em> yang menyimpang, <em>di mana</em>, <em>kapan</em>, dan <em>dampak</em> teramati.</li>
    <li>Larangan menyisipkan dugaan penyebab atau nama tersangka di dalam kalimat pembuka 5-Why.</li>
    <li>Perbandingan rumusan masalah lemah ('Teknisi salah mengoperasikan panel') vs rumusan kuat ('Pemutus Q4 terbuka saat uji beban dan memicu percikan di busbar B').</li>
    <li>Memastikan seluruh anggota tim menyetujui satu pernyataan masalah sebelum pertanyaan pertama diajukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Problem statement</em> dalam RCA adalah deskripsi netral, terverifikasi, dan spesifik mengenai kejadian abnormal yang hendak dicari akar masalahnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan templat: <code>[Komponen/Aktivitas] mengalami [deviasi/pelepasan energi] pada [lokasi &amp; waktu], yang menyebabkan [dampak terukur]</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumusan kuat: 'Terminal fasa S pada Panel MDP-2 mengalami panas berlebih hingga isolasi hangus pada 14 Okt pukul 09.12, memicu trip pemutus utama.' Rumusan ini mengarahkan pertanyaan ke mekanisme fisik terlebih dahulu. Latihan: perbaiki 4 rumusan masalah yang terlalu subjektif.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penulisan ringkasan eksekutif laporan akhir (dibahas pada Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal bersama untuk Fishbone (Bab 12) dan 5-Why bercabang (Subbab 11.3). Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menuliskan solusi yang diinginkan di dalam rumusan masalah sehingga membatasi ruang eksplorasi tim.</p>
  </details>

  <details>
  <summary><h3>C. Teknik 5-Why Bercabang (Branched Multi-Path)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kelemahan linier dengan memungkinkan satu kondisi memiliki dua atau lebih cabang penyebab yang sama-sama wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah rantai 5-Why menjadi dua atau tiga jalur paralel (misalnya cabang teknis dan cabang prosedural).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan membuka cabang baru: ketika dua kondisi berbeda harus hadir bersamaan agar kejadian terjadi (<em>AND logic</em>).</li>
    <li>Pemisahan cabang 'Mengapa kegagalan fisik terjadi?' dan 'Mengapa kegagalan itu tidak terdeteksi/dicegah lebih awal?'.</li>
    <li>Penomoran pohon 5-Why bercabang (<code>W1</code>, <code>W1.1</code>, <code>W2.1</code>) agar mudah dibaca dalam lampiran laporan.</li>
    <li>Integrasi seluruh ujung cabang menjadi daftar kandidat akar masalah untuk diuji di Bab 16.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Branched 5-Why</em> adalah variasi terstruktur dari 5-Why yang memungkinkan percabangan paralel guna menangkap interaksi antara kegagalan peralatan, prosedur, dan pengawasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap langkah, tanyakan: 'Apakah jawaban A <em>satu-satunya</em> penyebab, atau diperlukan kondisi B agar hal ini benar-benar terjadi?' Jika perlu kondisi B, buka cabang kedua secara paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Masalah: percikan terjadi saat teknisi menguji terminal. Cabang 1 (fisik): mengapa terminal bertegangan? → umpan balik UPS → tidak ada label <em>backfeed</em>. Cabang 2 (deteksi): mengapa tidak terhenti sebelum menyentuh? → alat uji baterai habis → tidak ada pemeriksaan pra-pakai wajib. Latihan: kembangkan 2 cabang paralel untuk satu insiden fiktif.</p>
  <h4>Batas Cakupan</h4><p>Untuk pohon kegagalan kompleks dengan lebih dari tiga lapis gerbang logika probabilistik, beralih ke <em>Fault Tree</em> pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman kombinasi kegagalan aktif dan kondisi laten pada Bab 1. Sumber: [S4].</p>
  <h4>Kesalahan umum</h4><p>Memaksa tim memilih hanya satu cabang 'paling besar' dan membuang cabang pendukung lainnya.</p>
  </details>

  <details>
  <summary><h3>D. Uji Logika Terbalik (Therefore Test)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kevalidan rantai sebab-akibat 5-Why dengan membacanya mundur dari bawah ke atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi lompatan logika atau jawaban spekulatif menggunakan uji kalimat 'oleh karena itu'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan membaca mundur: <code>[Jawaban n], oleh karena itu [Jawaban n-1]</code>, diulang hingga mencapai <em>problem statement</em>.</li>
    <li>Mengidentifikasi hubungan sebab yang lemah, kebetulan, atau melompat terlalu jauh tanpa bukti antara.</li>
    <li>Menambahkan pertanyaan jembatan (<em>intermediate Why</em>) bila hubungan terasa melompat.</li>
    <li>Menyematkan rujukan kode bukti (foto, log SOE, transkrip) pada setiap tautan panah 5-Why.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Therefore test</em> adalah pengujian konsistensi logika kausal yang membalik arah rantai 5-Why untuk memastikan bahwa penyebab di tingkat bawah benar-benar cukup dan perlu untuk menimbulkan akibat di atasnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca: <code>Karena [akar masalah], oleh karena itu [penyebab tingkat 3], oleh karena itu [penyebab tingkat 2], oleh karena itu [kejadian puncak]</code>. Jika kalimat terasa tidak logis atau tidak lengkap, sisipkan bukti atau cabang tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji gagal: 'Karena jadwal padat, oleh karena itu baut kendor.' Perbaikan dengan jembatan: 'Karena jadwal padat tanpa standar penjadwalan padam terpisah, PM torsi ditunda 2 kali; oleh karena itu baut tidak diperiksa selama 18 bulan; oleh karena itu resistansi kontak naik.' Latihan: uji mundur 3 contoh rantai 5-Why.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian fisika eksperimental ketika mekanisme kerusakan masih diperdebatkan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat rigor pengujian hipotesis sebelum penetapan akar masalah final pada Bab 16. Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menerima lompatan logika besar semata-mata karena terdengar meyakinkan di ruang rapat.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus 5-Why Lengkap pada Kegagalan Terminasi Panel</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan penerapan menyeluruh dari fakta lapangan hingga rekomendasi sistemik yang terhubung langsung ke setiap ujung cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereplikasi pola penulisan 5-Why berbukti pada investigasi kegagalan sambungan panel distribusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan fakta terverifikasi: foto hangus fasa S, data arus 250 A, catatan CMMS tertunda, ketiadaan termografi.</li>
    <li>Rantai 5-Why lengkap 2 cabang: cabang mekanisme panas lokal dan cabang sistem pemeliharaan preventif.</li>
    <li>Penautan setiap simpul dengan kode bukti (<code>[F-02]</code>, <code>[LOG-04]</code>, <code>[WW-01]</code>).</li>
    <li>Pemetaan akar masalah final menuju draf awal tindakan korektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Studi kasus terpadu 5-Why mendemonstrasikan transisi nyata dari bukti fisik beresolusi rendah hingga kelemahan tata kelola yang dapat diaudit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 4 kolom: <code>Level | Pertanyaan Why | Jawaban Berbasis Bukti | Kode Bukti</code>. Pastikan setiap ujung rantai mengarah ke proses yang dikendalikan manajemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Why 1: isolasi meleleh karena suhu sambungan melampaui 105 °C <code>[F-02]</code>. Why 2: disipasi $P=I^2R_c$ melonjak akibat baut lug longgar <code>[F-03]</code>. Why 3: sambungan tidak pernah dikencangkan ulang sejak 2022 <code>[CMMS-01]</code>. Why 4: PM termografi &amp; torsi ditunda 2 siklus <code>[CMMS-02]</code>. Why 5: KPI pemeliharaan tidak mensyaratkan persetujuan risiko untuk <em>deferral</em> PM kritis. Latihan: tambahkan cabang kedua untuk alasan ketiadaan alarm suhu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik penggunaan kamera termografi inframerah.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh format lampiran analisis pada laporan investigasi Bab 18. Sumber: [S3] [S4] [S8].</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hasil 5-Why tanpa kode rujukan bukti sehingga pembaca laporan tidak dapat memeriksa kebenarannya.</p>
  </details>

  <details>
  <summary><h3>F. Perangkap Umum dalam Penerapan 5-Why di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar cek pencegahan kesalahan praktis agar fasilitator mampu menjaga kualitas diskusi tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterupsi dan mengarahkan ulang diskusi 5-Why saat muncul pola jawaban jebakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perangkap 'melompat ke solusi' (<em>solution-jumping</em>): menjawab pertanyaan dengan saran perbaikan alih-alih penyebab.</li>
    <li>Perangkap jawaban melingkar (<em>circular logic</em>): 'rusak karena memang sudah tidak berfungsi'.</li>
    <li>Perangkap menyalahkan pihak luar/vendor tanpa memeriksa celah pengawasan penerimaan internal.</li>
    <li>Perangkap berhenti terlalu cepat pada kata abstrak seperti 'kurang koordinasi' atau 'kurang komunikasi'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Perangkap 5-Why adalah pola respons kausal dangkal yang menciptakan ilusi selesainya analisis padahal gagal membuka peluang perbaikan sistemik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan intervensi fasilitator 'Spesifikasikan!': bila muncul istilah 'kurang komunikasi', tanyakan 'Informasi spesifik apa yang tidak sampai, dari peran mana ke peran mana, melalui media apa, dan kapan?'</p>
  <h4>Contoh &amp; latihan</h4><p>Jawaban lemah: 'Terjadi kesalahan karena kurang komunikasi antar-shift.' Perbaikan spesifik: 'Formulir serah terima shift tidak memiliki kolom khusus status <em>grounding switch</em> sementara yang terpasang.' Latihan: koreksi 5 jawaban jebakan dalam sesi simulasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen konflik interpersonal berat dalam rapat.</p>
  <h4>Keterkaitan</h4><p>Mendukung efektivitas fasilitasi brainstorming Fishbone pada Bab 12. Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan peserta paling vokal menentukan satu-satunya jawaban pada setiap tingkat 5-Why tanpa memeriksa bukti.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Diagram Fishbone (Ishikawa) untuk Insiden Kelistrikan</h2></summary>
<p><strong>Catatan:</strong> Diagram tulang ikan membantu tim melihat seluruh kategori penyebab potensial secara menyeluruh agar tidak terpaku pada satu dugaan awal. Bab ini mengadaptasi kerangka 6M ke dunia instalasi dan pemeliharaan listrik.</p>

  <details>
  <summary><h3>A. Adaptasi Kategori 6M ke Konteks Kecelakaan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kerangka klasik manufaktur Kaoru Ishikawa menjadi daftar periksa kategoris untuk investigasi kelistrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan potensi penyebab insiden listrik ke dalam enam kategori tulang utama 6M secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Man</em> (Manusia/Kompetensi): kualifikasi, kelelahan, kesadaran situasional, dan beban kerja.</li>
    <li><em>Machine</em> (Peralatan): desain panel, umur komponen, kinerja relai proteksi, dan <em>interlock</em>.</li>
    <li><em>Method</em> (Metode/Prosedur): SOP isolasi, sistem izin kerja, daftar periksa pra-kerja, dan proses MOC.</li>
    <li><em>Material</em>: mutu isolator, kompatibilitas logam skun/busbar, suku cadang pengganti tak setara.</li>
    <li><em>Measurement</em>: akurasi alat uji tegangan, status kalibrasi, keandalan indikator lampu panel.</li>
    <li><em>Mother Nature/Environment</em>: kelembapan, suhu ruang, pencahayaan, debu konduktif, dan kebisingan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Diagram <em>Fishbone (Ishikawa)</em> adalah alat visual pemetaan sebab-akibat yang mengelompokkan seluruh faktor kontributor potensial menuju satu kejadian puncak pada 'kepala ikan'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar satu panah horizontal ke kepala ikan berisi <em>problem statement</em> faktual, lalu tambahkan 6 cabang diagonal utama berlabel 6M sebagai pemandu diskusi terstruktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada insiden percikan terminal trafo, 'skun bimetal tidak sesuai' masuk <em>Material</em>, 'ketiadaan daftar cek torsi' masuk <em>Method</em>, 'torsi kunci tidak terkalibrasi' masuk <em>Measurement</em>, dan 'kelembapan ruang 88%' masuk <em>Environment</em>. Latihan: petakan 12 temuan acak ke 6 kategori tersebut.</p>
  <h4>Batas Cakupan</h4><p>Versi layanan (4S) atau industri proses (8P) dapat dipakai bila lebih cocok, namun 6M menjadi standar utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjamin tidak ada area blind-spot sebelum penelusuran mendalam dengan <em>5-Why</em> (Bab 11). Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua tulang utama terisi kalimat umum tanpa mengaitkannya dengan fakta kejadian listrik tertentu.</p>
  </details>

  <details>
  <summary><h3>B. Fasilitasi Brainstorming Terstruktur Lintas Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan keluaran ide objektif dari seluruh anggota tim tanpa didominasi suara paling senior.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memimpin sesi pembuatan Fishbone berdurasi 60–90 menit yang produktif dan inklusif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap persiapan: menempelkan foto TKP, diagram satu garis, dan bagan ECF di dinding ruang rapat.</li>
    <li>Teknik <em>silent brainwriting</em> (catatan tempel individu 10 menit) sebelum diskusi kelompok terbuka.</li>
    <li>Aturan pengelompokan: tunda penilaian benar/salah selama fase pembangkitan faktor, baru uji bukti di fase berikutnya.</li>
    <li>Pencatatan siapa saja pemilik setiap data yang dibutuhkan untuk memverifikasi cabang yang muncul.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Silent brainwriting</em> adalah metode pengumpulan kontributor secara tertulis dan independen oleh tiap anggota tim untuk mencegah efek <em>anchoring</em> dan dominasi hierarki.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan agenda 75 menit: 10 mnt tinjauan ECF → 10 mnt <em>brainwriting</em> → 25 mnt penempelan ke tulang 6M → 20 mnt penyaringan bukti awal → 10 mnt penugasan verifikasi cabang abu-abu.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi muda biasanya ragu menyanggah manajer saat diskusi lisan. Dengan <em>brainwriting</em>, ia menulis 'label panel P-03 sering lepas saat musim lembap' di catatan tempel anonim yang kemudian terbukti menjadi sub-tulang penting pada <em>Machine</em>. Latihan: rancang agenda fasilitasi untuk tim 6 orang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik moderasi rapat proyek umum di luar investigasi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penangkal bias kognitif <em>groupthink</em> yang dijelaskan pada Bab 5. Sumber: [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengisi seluruh diagram Fishbone sendirian oleh ketua tim sebelum rapat lalu hanya meminta persetujuan pasif peserta.</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan Bukti Fisik dan Wawancara ke Sub-Tulang</h3></summary>
  <p><strong>Catatan:</strong> Membedakan faktor yang masih berupa dugaan (<em>unverified hypothesis</em>) dari faktor yang sudah didukung bukti keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberi penanda status bukti secara visual pada setiap cabang dan sub-tulang diagram Fishbone.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan simbol atau warna: hijau/solid untuk terbukti oleh bukti, kuning/putus-putus untuk perlu dicek, abu-abu/dicoret untuk terbantah.</li>
    <li>Menghubungkan kode bukti (<code>[F-xx]</code>, <code>[SOE-xx]</code>, <code>[WW-xx]</code>) langsung di samping teks sub-tulang.</li>
    <li>Menyusun kedalaman sub-tulang maksimal 3–4 tingkat agar diagram tetap terbaca dalam satu halaman.</li>
    <li>Menghindari pengulangan faktor identik di dua kategori berbeda (pilih kategori yang paling spesifik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penandaan status bukti pada diagram Fishbone mengubah sesi curah pendapat menjadi peta verifikasi berbasis fakta yang dapat diaudit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri akhiran kode di setiap sub-tulang: <code>(T)</code> Terbukti, <code>(P)</code> Perlu Verifikasi, atau <code>(X)</code> Terbantah beserta alasan singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sub-tulang <code>Measurement -> Kunci torsi kedaluwarsa kalibrasi 8 bulan [CAL-02] (T)</code> ditandai solid hijau, sedangkan <code>Material -> Cacat pabrik pada baut lug (X)</code> dicoret setelah uji kekerasan laboratorium menunjukkan nilai sesuai spesifikasi. Latihan: beri status pada 6 sub-tulang contoh.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumentasi lengkap eliminasi hipotesis formal pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan matriks triangulasi wawancara dan log pada Bab 8. Sumber: [S4] [S7].</p>
  <h4>Kesalahan umum</h4><p>Menyertakan diagram Fishbone mentah hasil brainstorming tanpa menandai mana yang terbukti dan mana yang hanya tebakan awal.</p>
  </details>

  <details>
  <summary><h3>D. Prioritas Penyebab Potensial dengan Multi-Voting Berbasis Bukti</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan waktu verifikasi pada cabang paling berpengaruh tanpa mengabaikan faktor laten penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode penyaringan prioritas (<em>multi-voting</em> dan prinsip Pareto) pada cabang Fishbone yang padat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemberian bobot berdasarkan tiga kriteria: kekuatan bukti awal, kedekatan dengan mekanisme kegagalan fisik, dan peluang dikendalikan manajemen.</li>
    <li>Penggunaan <em>dot-voting</em> terbatas (misalnya 3 suara per anggota) setelah seluruh bukti awal dipaparkan.</li>
    <li>Penggabungan temuan dengan data historis frekuensi insiden (<em>Pareto 80/20</em>) bila tersedia.</li>
    <li>Mencatat cabang berperingkat rendah dalam lampiran sebagai pengamatan tambahan (<em>incidental observation</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Evidence-based multi-voting</em> adalah teknik pemeringkatan terstruktur yang menyelaraskan penilaian profesional tim investigasi setelah fakta awal dikumpulkan untuk menentukan urutan penyelidikan mendalam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung skor cepat cabang: $\text{Skor} = B + D + K$ (Bukti awal 1–3, Dampak kausal 1–3, Kendali manajemen 1–3). Tiga hingga lima cabang skor tertinggi diteruskan ke penelusuran <em>5-Why</em> mendalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 14 sub-tulang Fishbone, cabang 'penundaan PM torsi' mendapat skor $3+3+3=9$, 'ketiadaan <em>dead-front</em> pelindung' $3+3+3=9$, sedangkan 'cuaca hujan di luar gedung' hanya $1+1+1=3$. Dua cabang skor 9 diprioritaskan penuh. Latihan: beri skor dan urutkan 5 cabang potensial.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan voting untuk menggantikan uji laboratorium bila mekanisme fisik belum terbukti.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pemilihan cabang masukan bagi metode pengujian hipotesis pada Bab 16. Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Melakukan pemungutan suara sebelum fakta awal dibacakan sehingga hasil voting hanya mencerminkan dugaan populer.</p>
  </details>

  <details>
  <summary><h3>E. Integrasi Fishbone dan 5-Why Menuju Akar Masalah</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keluasan pandangan Fishbone dengan kedalaman vertikal 5-Why untuk analisis kelas profesional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan alur kerja hibrida <em>Fishbone -> Screening -> 5-Why</em> pada satu kasus gangguan kelistrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran komplementer: Fishbone menjawab 'area mana saja yang mungkin gagal?' (<em>breadth</em>), 5-Why menjawab 'mengapa kegagalan itu muncul?' (<em>depth</em>).</li>
    <li>Menjadikan setiap sub-tulang terbukti berstatus <code>(T)</code> sebagai titik mulai rantai 5-Why terpisah.</li>
    <li>Menyatukan akar masalah serupa yang muncul dari beberapa cabang 5-Why berbeda (<em>convergent root causes</em>).</li>
    <li>Menghasilkan ringkasan visual yang mudah dipresentasikan kepada manajemen puncak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Integrasi Fishbone-5-Why adalah praktik terbaik investigasi insiden menengah hingga berat karena memadukan keluasan cakupan kategoris dengan kedalaman penelusuran sistemik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti 4 langkah baku: (1) Bangun Fishbone 6M dari bukti TKP/wawancara, (2) Tandai status <code>(T)/(P)/(X)</code>, (3) Jalankan 5-Why pada seluruh sub-tulang <code>(T)</code> utama, (4) Kelompokkan akar masalah berulang menjadi paket CAPA terpadu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada insiden salah isolasi panel, cabang <em>Method</em> (tidak ada verifikasi ganda) dan cabang <em>Machine</em> (label buram) keduanya dianalisis dengan 5-Why dan bermuara pada satu akar masalah sama: ketiadaan program audit kualitas konfigurasi instalasi tahunan. Latihan: gabungkan 2 rantai dari cabang berbeda.</p>
  <h4>Batas Cakupan</h4><p>Untuk kecelakaan sangat kompleks lintas organisasi, lengkapi dengan Swiss Cheese (Bab 13) dan HFACS (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan metodologis utama bagi studi kasus terpadu Bab 20. Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Berhenti langsung setelah diagram Fishbone selesai tanpa meneruskannya dengan pertanyaan <em>Why</em> hingga tingkat sistem manajemen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Swiss Cheese Model dan Analisis Pertahanan Berlapis</h2></summary>
<p><strong>Catatan:</strong> Kecelakaan listrik serius hampir tidak pernah terjadi karena satu kegagalan tunggal. Bab ini menggunakan Swiss Cheese Model (James Reason) dan <em>Barrier Analysis</em> untuk memetakan bagaimana beberapa lapis pertahanan gagal secara berurutan.</p>

  <details>
  <summary><h3>A. Lapisan Pertahanan dalam Keselamatan Kelistrikan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan arsitektur pertahanan berlapis (<em>defense-in-depth</em>) mulai dari desain rekayasa hingga perlindungan terakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi minimal empat lapisan pertahanan independen pada suatu operasi atau instalasi listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <em>defense-in-depth</em>: mengandalkan satu pengaman tunggal berbahaya karena setiap kontrol memiliki kelemahan (lubang).</li>
    <li>Empat kategori penghalang kelistrikan: rekayasa/desain (<em>enclosure, interlock, relay</em>), administratif (<em>SOP, izin kerja, pelatihan</em>), manusia/pengawasan (<em>verifikasi independen</em>), dan mitigasi akhir (<em>APD, tanggap darurat</em>).</li>
    <li>Pembedaan penghalang preventif (mencegah pelepasan energi) vs penghalang mitigatif (memperkecil cedera bila energi terlepas).</li>
    <li>Mengapa ketergantungan berlebihan pada lapisan terakhir (APD) meningkatkan risiko fatalitas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Menurut <em>Swiss Cheese Model</em> (Reason, 1990), setiap irisan keju mewakili lapisan pertahanan sistemik, dan lubang-lubang pada irisan tersebut merepresentasikan kelemahan dinamis maupun laten yang dapat berubah ukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan penghalang secara berurutan dari sumber energi menuju pekerja: <code>Penghalang 1 (Desain/Isolasi Fisik) -> Penghalang 2 (Proteksi Otomatis) -> Penghalang 3 (Prosedur &amp; Izin) -> Penghalang 4 (Verifikasi Kompeten) -> Penghalang 5 (Mitigasi/APD)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pekerjaan pemeliharaan busbar, penghalang mencakup pemutus utama ber-interlock, relai diferensial, prosedur isolasi dan uji tegangan, pengawasan <em>peer-check</em>, serta pelindung busur. Hilangnya tiga penghalang awal membuat pekerja hanya bergantung pada APD. Latihan: susun 5 lapisan pertahanan untuk uji komisioning transformator.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi teknis pemilihan kelas APD tidak dibahas di sini (lihat Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan posisi penghalang dengan urutan prioritas Hierarki Kontrol NIOSH pada Bab 17. Sumber: [S9] [S12].</p>
  <h4>Kesalahan umum</h4><p>Menganggap APD sebagai penghalang utama sehingga mengabaikan kerusakan pada lapisan desain dan isolasi fisik.</p>
  </details>

  <details>
  <summary><h3>B. Pemetaan Active Failures dan Latent Conditions ke Irisan Keju</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep teoritis Bab 1 langsung ke visualisasi lubang pada setiap irisan pertahanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan temuan bukti TKP, log, dan wawancara ke dalam lapisan irisan Swiss Cheese yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang akibat <em>active failures</em> biasanya muncul pada irisan paling dekat dengan peristiwa (tindakan operator/teknisi).</li>
    <li>Lubang akibat <em>latent conditions</em> berada pada irisan hulu (kebijakan pengadaan, desain panel, pengawasan, jadwal pemeliharaan).</li>
    <li>Membedakan lubang yang permanen/statis (cacat desain sejak pemasangan) vs lubang sementara/dinamis (suku cadang habis, kelelahan shift).</li>
    <li>Menilai apakah suatu lapisan benar-benar <em>independen</em> atau gagal akibat penyebab bersama (<em>common-mode failure</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Common-mode failure</em> terjadi ketika satu penyebab tunggal (misalnya gambar <em>as-built</em> salah) secara serentak melubangi dua atau lebih irisan pertahanan sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap irisan, isi tabel 3 kolom: <code>Lapisan Pertahanan | Kondisi Ideal | Lubang Aktual yang Ditemukan (Aktif/Laten)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Gambar <em>as-built</em> usang melubangi dua irisan sekaligus: perencanaan isolasi (supervisor memilih pemutus salah) dan pelaksanaan lapangan (teknisi mengira sirkuit sudah mati). Keduanya adalah <em>common-mode latent failure</em>. Latihan: petakan 6 temuan insiden ke irisan aktif/laten.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pengkodean rinci 19 sub-kategori HFACS pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Memvisualisasikan hasil <em>5-Why</em> (Bab 11) dan <em>ECF</em> (Bab 8) dalam format yang sangat intuitif bagi manajemen. Sumber: [S11] [S12].</p>
  <h4>Kesalahan umum</h4><p>Menempatkan semua lubang hanya pada irisan 'pekerja' seolah-olah irisan pengawasan dan desain sepenuhnya utuh.</p>
  </details>

  <details>
  <summary><h3>C. Lintasan Alignment of Holes dalam Kecelakaan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara visual bagaimana lintasan energi berbahaya menembus sistem ketika seluruh lubang sejajar sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi <em>trajectory of accident opportunity</em> pada studi kasus gangguan listrik berenergi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pada hari-hari biasa insiden tidak terjadi: lubang pada irisan lain berhasil menahan kesalahan atau anomali.</li>
    <li>Momen kritis ketika seluruh lubang sejajar (<em>aligned</em>) membentuk jalur lurus dari sumber bahaya menuju korban.</li>
    <li>Memahami peran kejadian <em>near-miss</em> sebagai kondisi di mana lintasan energi tertahan oleh <em>satu irisan terakhir</em>.</li>
    <li>Mengevaluasi kekuatan masing-masing lubang untuk menemukan irisan mana yang paling efektif diperbaiki permanen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Trajectory of accident opportunity</em> adalah jalur kausal kontinu ketika kegagalan aktif dan kondisi laten berbaris lurus menembus seluruh lapisan pengaman sehingga menimbulkan kerugian nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik satu garis panah melintasi diagram dari <code>Sumber Energi</code> hingga <code>Kerugian</code>, lalu hitung berapa irisan pertahanan yang <em>tembus</em> vs yang <em>tidak pernah ada</em>. Fokuskan investasi CAPA pada penambahan lapisan yang menutup lubang paling hulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada insiden <em>backfeed</em>, jalur menembus: (1) modifikasi kabel tak tercatat, (2) ketiadaan <em>interlock</em> transfer, (3) verifikasi pra-kerja terburu-buru, (4) label buram—dan akhirnya berhenti di irisan (5) saat alat ukur berhasil mendeteksi 231 V (<em>near-miss</em>). Latihan: gambarkan lintasan pada 1 insiden fatal hipotetis.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung nilai probabilitas numerik tiap lubang (pendekatan kuantitatif ada di FTA Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara tajam nilai strategis pelaporan <em>near-miss</em> pada Bab 3. Sumber: [S12].</p>
  <h4>Kesalahan umum</h4><p>Menganggap kejadian yang berhasil ditahan irisan terakhir sebagai 'aman karena pekerja terampil', tanpa menutup empat lubang hulu yang sudah tembus.</p>
  </details>

  <details>
  <summary><h3>D. Prosedur Barrier Analysis Formal</h3></summary>
  <p><strong>Catatan:</strong> Mengubah visualisasi Swiss Cheese menjadi lembar kerja audit yang ketat dan dapat dipertanggungjawabkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan lembar kerja <em>Barrier Analysis</em> lengkap untuk setiap lapisan penghalang listrik yang relevan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib lembar kerja: target dilindungi, sumber bahaya, nama penghalang, status kinerja (gagal/sebagian/tidak ada/berhasil), dan alasan kegagalan.</li>
    <li>Membedakan penghalang yang 'ada tapi gagal' vs penghalang yang 'seharusnya ada tapi tidak pernah disediakan'.</li>
    <li>Evaluasi keandalan relatif penghalang (fisik otomatis lebih andal daripada aturan tertulis).</li>
    <li>Menautkan setiap baris penghalang gagal ke rekomendasi perbaikan spesifik di Bab 17.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Barrier Analysis</em> adalah metode investigasi terstruktur yang mengidentifikasi semua pengaman fisik dan administratif yang berada di antara bahaya energi dan penerima, lalu menganalisis mengapa pengaman tersebut tidak efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi minimal 5 baris evaluasi untuk setiap insiden listrik signifikan menggunakan klasifikasi status: <code>Gagal Total</code>, <code>Berfungsi Sebagian</code>, <code>Tidak Tersedia</code>, atau <code>Berfungsi Baik (Menahan Dampak)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penghalang 'tutup pelindung busbar' berstatus <code>Tidak Tersedia</code> karena dilepas pada perbaikan sebelumnya dan baut hilang; penghalang 'prosedur <em>peer-check</em>' berstatus <code>Gagal Total</code> karena hanya satu teknisi ditugaskan pada shift malam. Latihan: susun tabel <em>Barrier Analysis</em> 6 baris.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian sertifikasi perangkat pengaman listrik pabrikan.</p>
  <h4>Keterkaitan</h4><p>Memberikan daftar masukan konkret bagi matriks prioritas CAPA Bab 17. Sumber: [S3] [S4] [S12].</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat penghalang yang gagal pada hari kejadian tanpa mendokumentasikan penghalang yang berhasil mengurangi keparahan.</p>
  </details>

  <details>
  <summary><h3>E. Keterkaitan Swiss Cheese dengan Bow-Tie Analysis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan investigasi reaktif (mencari apa yang gagal) dengan manajemen risiko proaktif (mencegah kejadian berulang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan temuan diagram Swiss Cheese ke dalam struktur kiri (preventif) dan kanan (mitigatif) diagram <em>Bow-Tie</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur <em>Bow-Tie</em>: ancaman (<em>threats</em>) di kiri, kejadian puncak (<em>top event</em>) di tengah, konsekuensi di kanan.</li>
    <li>Pemetaan irisan Swiss Cheese sisi kiri sebagai <em>preventive barriers</em> (mencegah lepasnya kendali energi listrik).</li>
    <li>Pemetaan irisan Swiss Cheese sisi kanan sebagai <em>recovery/mitigative barriers</em> (meredam dampak pasca-insiden).</li>
    <li>Identifikasi <em>escalation factors</em> yang melemahkan penghalang di sepanjang kedua sisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Bow-Tie Analysis</em> adalah metode visualisasi risiko yang memadukan prinsip <em>Fault Tree</em> (pencegahan) dan <em>Event Tree</em> (mitigasi) di sekitar satu peristiwa kehilangan kendali utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan <code>Kehilangan Kendali Energi Listrik</code> di simpul tengah; susun semua penghalang yang mencegah terjadinya kontak di sisi kiri, dan semua penghalang pemulihan (trip cepat, pemadam api, RJP/AED, tanggap darurat) di sisi kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil investigasi <em>backfeed</em> ditambahkan ke <em>Bow-Tie</em> fasilitas dengan menaruh <em>interlock</em> mekanis dan label warna tegas di sisi kiri, serta perlindungan pemutus arus bocor sensitif di sisi kanan. Latihan: sketsakan <em>Bow-Tie</em> sederhana untuk bahaya kegagalan isolasi kabel feeder.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak pemodelan <em>Bow-Tie</em> komersial secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil investigasi langsung ke tinjauan ulang asesmen risiko ISO 45001 klausul 6.1.2 (Bab 1). Sumber: [S10] [S12].</p>
  <h4>Kesalahan umum</h4><p>Membangun <em>Bow-Tie</em> hanya untuk memajang poster di ruang K3 tanpa memperbaruinya setiap kali terjadi insiden atau <em>near-miss</em> baru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Human Factors Analysis and Classification System (HFACS)</h2></summary>
<p><strong>Catatan:</strong> HFACS menerjemahkan model Swiss Cheese James Reason menjadi taksonomi pengkodean faktor manusia yang konkret dan dapat diukur trennya lintas tahun. Bab ini mengadaptasi empat tingkat HFACS (Shappell &amp; Wiegmann, 2000) untuk investigasi kecelakaan listrik.</p>

  <details>
  <summary><h3>A. Arsitektur Empat Tingkat HFACS</h3></summary>
  <p><strong>Catatan:</strong> Memahami struktur hierarkis pengkodean HFACS dari garis depan hingga keputusan tingkat eksekutif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan keterkaitan kausal antara empat level kegagalan HFACS dalam satu insiden kelistrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Level 1: <em>Unsafe Acts</em> (tindakan tidak aman operator/teknisi: <em>errors</em> dan <em>violations</em>).</li>
    <li>Level 2: <em>Preconditions for Unsafe Acts</em> (kondisi lingkungan, kondisi pekerja, praktik personel).</li>
    <li>Level 3: <em>Unsafe Supervision</em> (pengawasan tak memadai, perencanaan operasi tak tepat, gagal koreksi masalah, pelanggaran pengawasan).</li>
    <li>Level 4: <em>Organizational Influences</em> (manajemen sumber daya, iklim organisasi, proses organisasi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>HFACS (<em>Human Factors Analysis and Classification System</em>) adalah kerangka klasifikasi faktor manusia berbasis bukti yang dikembangkan Shappell dan Wiegmann (2000) dari model <em>Swiss Cheese</em> Reason.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai pengkodean dari Level 1 (tindakan langsung), lalu bekerja mundur ke atas (Level 2 → Level 3 → Level 4). Pastikan setiap kode didasarkan pada fakta terverifikasi, bukan asumsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Insiden pekerja tidak menggunakan pengunci ganda: Level 1 = <em>Skill-based/Routine Violation</em>; Level 2 = kelelahan &amp; kurang <em>crew coordination</em>; Level 3 = pengawas membiarkan jalan pintas; Level 4 = keterbatasan jumlah kunci dan tekanan jadwal padam. Latihan: susun bagan 4 tingkat HFACS dari satu skenario singkat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada adaptasi industri kelistrikan; versi asli dikembangkan untuk investigasi keselamatan penerbangan (DOT/FAA/AM-00/7).</p>
  <h4>Keterkaitan</h4><p>Memperluas analisis <em>Unsafe Act</em> (Bab 10) dan <em>Swiss Cheese</em> (Bab 13) menjadi sistem klasifikasi terukur. Sumber: [S11].</p>
  <h4>Kesalahan umum</h4><p>Memaksa seluruh empat tingkat terisi kode meskipun tidak ada bukti objektif pada level tertentu.</p>
  </details>

  <details>
  <summary><h3>B. Level 2 HFACS: Preconditions for Unsafe Acts</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pemicu tersembunyi di sekitar pekerja dan kondisi mental/fisik yang menurunkan keandalan kinerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi tiga kelompok utama <em>Preconditions</em>: faktor lingkungan, kondisi operator, dan faktor personel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor lingkungan: fisik (pencahayaan redup, panas, ruang sempit) dan teknologi (tata letak panel membingungkan, label ambigu).</li>
    <li>Kondisi operator: kelelahan akibat lembur, gangguan perhatian, tekanan mental (<em>adverse mental states</em>), dan keterbatasan fisiologis.</li>
    <li>Faktor personel: lemahnya komunikasi tim (<em>Crew Resource Management/CRM</em>), serah terima shift tak jelas, dan kurangnya kesiapan fisik.</li>
    <li>Cara menggali <em>Preconditions</em> saat wawancara tanpa menyinggung privasi pekerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Preconditions for Unsafe Acts</em> adalah kondisi laten di sekitar atau di dalam diri operator yang memperbesar peluang terjadinya kekeliruan maupun penyimpangan prosedur di garis depan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 3 pertanyaan pemindaian: (1) Bagaimana desain panel/lingkungan menyulitkan tugas? (2) Bagaimana tingkat kelelahan, jam kerja 72 jam terakhir, atau gangguan fokus pekerja? (3) Apakah komunikasi antar-anggota tim jelas dan terkonfirmasi?</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi yang bekerja 14 jam berturut-turut saat pemeliharaan akhir pekan mengalami penurunan fokus (<em>adverse mental/physiological state</em>) dan salah membedakan dua sakelar serupa di ruang ber-AC rusak (<em>physical/technological environment</em>). Latihan: kodekan 5 temuan wawancara ke sub-kategori Level 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagnosis medis gangguan tidur atau kelelahan kronis.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi dengan analisis faktor lingkungan kerja pada Bab 9. Sumber: [S11].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pencatatan jam lembur dan jadwal shift selama seminggu sebelum kecelakaan saat menganalisis performa manusia.</p>
  </details>

  <details>
  <summary><h3>C. Level 3 HFACS: Unsafe Supervision</h3></summary>
  <p><strong>Catatan:</strong> Menilai peran pengawas lini depan dalam merencanakan pekerjaan, memantau kepatuhan, dan menindaklanjuti bahaya yang telah diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan empat sub-kategori <em>Unsafe Supervision</em> berdasarkan bukti objektif rapat dan catatan izin kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Inadequate Supervision</em>: gagal memberikan bimbingan, pelatihan tugas spesifik, atau pengawasan pada teknisi baru.</li>
    <li><em>Planned Inappropriate Operations</em>: menugaskan tim terlalu kecil, jadwal terlalu sempit, atau menggabungkan pekerjaan berkonflik.</li>
    <li><em>Failed to Correct Known Problem</em>: mengetahui kerusakan panel/label buram atau jalan pintas berulang tetapi tidak memperbaikinya.</li>
    <li><em>Supervisory Violations</em>: pengawas secara sadar mengizinkan pekerjaan tanpa izin lengkap atau melewati tahap verifikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Unsafe Supervision</em> mencakup tindakan atau kelalaian pengawas lini pertama yang gagal mengelola risiko operasional harian atau gagal menyingkirkan kendala keselamatan yang diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa 3 bukti objektif pengawasan: (1) Kecocokan rasio pengalaman anggota tim di jadwal kerja, (2) Bukti penindaklanjutan atas temuan inspeksi terdahulu, (3) Kehadiran verifikasi langsung pada tugas berisiko tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengawas menyetujui satu teknisi baru tanpa pendamping untuk menyelesaikan modifikasi panel dalam jeda makan siang 45 menit karena produksi mendesak. Ini memuat <em>Planned Inappropriate Operations</em> dan <em>Inadequate Supervision</em>. Latihan: klasifikasikan 4 skenario pengawasan lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gaya kepemimpinan manajerial umum di luar tanggung jawab keselamatan operasional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data keterlambatan CMMS dan <em>bypass</em> izin kerja dari Bab 7. Sumber: [S11].</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan pengawas secara personal tanpa memeriksa apakah pengawas tersebut diberi wewenang menghentikan produksi saat kondisi tidak aman.</p>
  </details>

  <details>
  <summary><h3>D. Level 4 HFACS: Organizational Influences</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri keputusan tingkat puncak terkait anggaran, staf, budaya, dan proses yang membentuk risiko di seluruh fasilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi tiga pilar pengaruh organisasi: manajemen sumber daya, iklim organisasi, dan proses organisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Resource Management</em>: keterbatasan anggaran pemeliharaan preventif, rasio teknisi listrik tidak seimbang, atau pengadaan suku cadang murah berisiko.</li>
    <li><em>Organizational Climate</em>: sinyal tak tertulis bahwa target produksi mengalahkan keselamatan (<em>production pressure</em>) dan norma penghargaan jalan pintas.</li>
    <li><em>Organizational Processes</em>: prosedur operasi usang, ketiadaan sistem MOC, dan indikator kinerja yang buta terhadap risiko SIF.</li>
    <li>Cara merumuskan temuan Level 4 secara diplomatis dan berbasis bukti agar diterima pimpinan puncak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Organizational Influences</em> adalah keputusan strategis, kebijakan alokasi sumber daya, dan norma budaya yang berdampak luas serta sering memicu kegagalan laten di banyak lokasi kerja sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: 'Apakah temuan serupa berpotensi terjadi pada tim atau gedung lain di perusahaan yang sama?' Jika ya, kemungkinan besar akar masalahnya terletak pada Level 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah dua penghematan anggaran berturut-turut, jadwal uji proteksi berkala dihapus dan dua posisi teknisi senior tidak diisi ulang. Beban kerja naik 40%, menciptakan kondisi laten yang berujung pada kegagalan proteksi. Latihan: identifikasi bukti pendukung untuk tiap sub-kategori Level 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas restrukturisasi korporasi atau manajemen keuangan umum.</p>
  <h4>Keterkaitan</h4><p>Mendasari tindakan korektif strategis dan tinjauan program keselamatan tahunan pada Bab 19. Sumber: [S10] [S11].</p>
  <h4>Kesalahan umum</h4><p>Menulis rekomendasi Level 4 yang terlalu kabur seperti 'tingkatkan komitmen manajemen' tanpa ukuran tindakan konkret.</p>
  </details>

  <details>
  <summary><h3>E. Pengkodean Tren HFACS Lintas Insiden</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan basis data pengkodean seragam untuk menemukan pola kegagalan sistemik yang tersembunyi di berbagai insiden berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengagregasi kode HFACS tahunan untuk memprioritaskan program peningkatan keselamatan berbasis data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa membandingkan dua kecelakaan berbeda (sengatan panel vs kegagalan uji trafo) menjadi mungkin dengan kode HFACS seragam.</li>
    <li>Menghitung frekuensi persentase kemunculan tiap kategori Level 1–4 pada populasi 10–50 insiden/near-miss.</li>
    <li>Menemukan 'titik panas' sistemik (misalnya 65% insiden memuat kode <em>Failed to Correct Known Problem</em>).</li>
    <li>Menyajikan grafik batang distribusi HFACS kepada manajemen untuk justifikasi anggaran perbaikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Analisis tren HFACS adalah agregasi statistik kode faktor manusia dari sekumpulan investigasi untuk mengarahkan investasi pencegahan pada akar sistemik yang paling sering berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung persentase kemunculan kategori $k$: $P_k = (N_{\text{insiden dengan kode } k} / N_{\text{total insiden}}) \times 100\%$. Catatan: satu insiden dapat memiliki lebih dari satu kode HFACS.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 insiden dan <em>near-miss</em> SIF-p tahunan: <em>Technological Environment</em> (label/desain panel) muncul 12 kali ($60\%$), <em>Organizational Process</em> (SOP usang/MOC) muncul 10 kali ($50\%$), dan <em>Skill-based Error</em> 9 kali ($45\%$). Prioritas investasi tertinggi diarahkan ke pembaruan label &amp; prosedur MOC. Latihan: interpretasikan tabel frekuensi 15 insiden.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak <em>business intelligence</em> khusus merek.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kualitas pelaporan tren indikator keselamatan pada Bab 19. Sumber: [S11].</p>
  <h4>Kesalahan umum</h4><p>Menganggap data HFACS dapat dianalisis secara andal tanpa pelatihan konsistensi pengkode (<em>inter-rater reliability</em>) antar-investigator.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Teknik Analisis Lanjutan: Fault Tree dan Change Analysis</h2></summary>
<p><strong>Catatan:</strong> Untuk insiden listrik berkonsekuensi katastropik atau kegagalan proteksi ganda yang sulit diurai metode linier, tim membutuhkan alat deduktif dan komparatif tambahan. Bab ini memperkenalkan Fault Tree Analysis (FTA), Change Analysis, dan panduan pemilihan metode.</p>

  <details>
  <summary><h3>A. Pengantar Fault Tree Analysis (FTA) dengan Gerbang AND/OR</h3></summary>
  <p><strong>Catatan:</strong> Membangun diagram pohon kegagalan deduktif dari kejadian puncak menuju kombinasi kejadian dasar (<em>basic events</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun <em>Fault Tree</em> sederhana dengan gerbang logika <code>AND</code> dan <code>OR</code> serta menghitung probabilitas kejadian puncak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol baku FTA: kejadian puncak/antara (persegi panjang), <em>basic event</em> (lingkaran), gerbang <code>OR</code> (cukup satu input gagal), gerbang <code>AND</code> (semua input harus gagal bersamaan).</li>
    <li>Rumus probabilitas dasar independen: $P(A \text{ AND } B) = P(A)\cdot P(B)$; $P(A \text{ OR } B) = P(A) + P(B) - P(A)\cdot P(B)$.</li>
    <li>Penggunaan FTA untuk membuktikan mengapa sistem proteksi ganda gagal bekerja saat terjadi gangguan busur.</li>
    <li>Aturan penyusunan: jangan melompat dari kejadian puncak ke <em>basic event</em> tanpa menuliskan kejadian antara (<em>intermediate event</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Fault Tree Analysis (FTA)</em> adalah metode analisis deduktif <em>top-down</em> yang memodelkan kombinasi logis kegagalan komponen dan manusia yang dapat memicu satu kejadian puncak tak diinginkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari <code>Top Event</code> (contoh: <code>Busur Listrik Tidak Terputus < 200 ms</code>). Pecah menjadi gerbang <code>AND</code>/<code>OR</code> menggunakan kondisi yang bersifat <em>necessary and sufficient</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika probabilitas gagal relai primer $P(A) = 0{,}02$ dan gagal relai cadangan $P(B) = 0{,}05$ (independen), maka kegagalan total gerbang <code>AND</code>: $P(A \text{ AND } B) = 0{,}02 \times 0{,}05 = 0{,}001$ ($0{,}1\%$). Jika dihubungkan gerbang <code>OR</code> untuk pemicu lain $P(C) = 0{,}01$, total menjadi $\approx 0{,}011$. Latihan: gambarkan FTA 2 level untuk kegagalan trip pemutus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kuantifikasi <em>fault tree</em> dinamis atau perangkat lunak keandalan kompleks (RAM).</p>
  <h4>Keterkaitan</h4><p>Memperluas kapasitas investigasi saat <em>5-Why</em> (Bab 11) tidak mampu menangkap kombinasi paralel rumit. Sumber: [S4] [S7].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketergantungan <em>common-mode</em> (misalnya dua relai memakai baterai DC kontrol yang sama) sehingga probabilitas gagal dihitung jauh lebih kecil dari kenyataan.</p>
  </details>

  <details>
  <summary><h3>B. Identifikasi Minimal Cut Sets pada Proteksi Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menemukan kombinasi terkecil kegagalan dasar yang sudah cukup untuk memicu kecelakaan fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan <em>minimal cut sets</em> orde satu dan orde dua dari pohon kegagalan kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian <em>cut set</em>: sekumpulan <em>basic event</em> yang jika seluruhnya terjadi akan menyebabkan <em>top event</em>.</li>
    <li>Pengertian <em>minimal cut set</em>: <em>cut set</em> yang tidak dapat dikurangi lagi tanpa menghilangkan kemampuannya memicu kejadian puncak.</li>
    <li>Bahaya <em>single-point-of-failure</em> (<em>cut set</em> orde 1): satu kegagalan tunggal langsung menimbulkan kecelakaan.</li>
    <li>Prioritas perbaikan: hilangkan seluruh <em>minimal cut set</em> orde 1 terlebih dahulu sebelum menambah kompleksitas orde lebih tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Minimal cut set</em> adalah kombinasi terkecil dari kegagalan dasar yang diperlukan dan memadai untuk menghasilkan kejadian puncak dalam diagram <em>Fault Tree</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan ekspansi Boolean sederhana: nyatakan <code>Top Event</code> dalam bentuk jumlah dari hasil kali (<em>sum of products</em>), lalu buang suku redundan menggunakan hukum penyerapan $X + XY = X$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <code>Top = A + (B · C)</code> di mana <code>A</code> = baterai DC trip tunggal mati, <code>B</code> = kegagalan koil trip primer, <code>C</code> = kegagalan CB hulu. Maka <em>minimal cut sets</em> adalah <code>{A}</code> (orde 1, paling kritis!) dan <code>{B, C}</code> (orde 2). Perbaikan utama wajib menduplikasi atau memantau baterai <code>A</code>. Latihan: temukan <em>minimal cut sets</em> dari ekspresi <code>T = (A + B) · (A + C)</code>.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan aljabar Boolean lanjutan dibatasi pada pohon kegagalan skala kecil investigasi lapangan.</p>
  <h4>Keterkaitan</h4><p>Menentukan rekomendasi rekayasa berprioritas tertinggi pada Bab 17. Sumber: [S4].</p>
  <h4>Kesalahan umum</h4><p>Menambah perangkat pengaman baru di cabang orde 2 sambil membiarkan <em>single point of failure</em> orde 1 tetap terbuka.</p>
  </details>

  <details>
  <summary><h3>C. Change Analysis: Membandingkan Kondisi Normal vs Insiden</h3></summary>
  <p><strong>Catatan:</strong> Menemukan pemicu tersembunyi pada sistem yang selama bertahun-tahun beroperasi aman tanpa kecelakaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi tabel <em>Change Analysis</em> 6 langkah untuk mengungkap perubahan peralatan, prosedur, atau personel tepat sebelum kejadian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Premis utama: apabila sebuah pekerjaan listrik biasanya berjalan aman ratusan kali, sesuatu pasti <em>berubah</em> sebelum kecelakaan terjadi.</li>
    <li>Aspek yang dibandingkan: <em>What</em> (tugas/peralatan), <em>When</em> (shift/jam), <em>Where</em> (lokasi), <em>Who</em> (pengalaman/komposisi), dan <em>How</em> (metode/alat).</li>
    <li>Perubahan terencana (proyek baru, penggantian merek CB) vs perubahan tidak terencana (hujan deras, teknisi sakit, alat uji rusak).</li>
    <li>Menguji apakah perubahan tersebut benar-benar memiliki mekanisme kausal terhadap kecelakaan atau sekadar kebetulan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Change Analysis</em> adalah teknik investigasi komparatif yang menyandingkan kondisi aktual saat insiden terhadap kondisi standar saat tugas serupa berhasil dilaksanakan dengan aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 4 kolom: <code>Faktor | Kondisi Normal/Referensi | Kondisi Saat Insiden | Perbedaan &amp; Potensi Dampak Kausal</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemeliharaan tahunan panel yang biasanya aman selama 5 tahun, perbandingan mengungkap 3 perubahan: (1) pembersihan memakai cairan pelarut merek baru berresidu konduktif, (2) dikerjakan malam hari, (3) teknisi pendamping diganti kontraktor baru. Pengujian residu cairan langsung mengarah ke pemicu <em>tracking</em>. Latihan: isi tabel <em>Change Analysis</em> 5 baris.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian <em>Management of Change</em> formal sebelum modifikasi dilakukan.</p>
  <h4>Keterkaitan</h4><p>Membantu memfokuskan hipotesis awal sebelum diuji di Bab 16. Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan kecil yang terjadi berminggu-minggu sebelumnya (seperti penggantian jenis baut atau vendor suku cadang).</p>
  </details>

  <details>
  <summary><h3>D. Causal Factor Charting pada Insiden Multi-Kontraktor</h3></summary>
  <p><strong>Catatan:</strong> Mengelola kompleksitas garis waktu ketika melibatkan pemilik fasilitas, kontraktor utama, dan subkontraktor secara paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar <em>swimlane</em> lintas organisasi pada bagan ECF untuk memetakan celah koordinasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tantangan umum insiden multi-kontraktor: perbedaan standar izin kerja, istilah komunikasi, dan rantai komando.</li>
    <li>Teknik <em>swimlane</em> horizontal: satu lajur per pihak (Pemilik Aset, Operator, Kontraktor Listrik, Pengawas K3).</li>
    <li>Menandai titik persilangan (<em>handoff interface</em>) sebagai lokasi paling rawan terjadinya kesalahpahaman status isolasi.</li>
    <li>Mengidentifikasi tanggung jawab perbaikan sistem di masing-masing lajur tanpa melempar kesalahan sepihak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Swimlane Causal Factor Chart</em> adalah perluasan bagan ECF yang memisahkan alur tindakan setiap pihak dalam lajur horizontal sejajar guna menyoroti kegagalan serah terima informasi antar-organisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap panah yang melintasi batas antar-lajur dengan nomor <code>[H-1]</code>, <code>[H-2]</code>, lalu verifikasi apakah informasi penting (misalnya status energi tersimpan) terkonfirmasi secara tertulis di kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Insiden terjadi ketika operator pabrik membuka CB-1 (<code>Lajur Pemilik</code>), lalu memberi tahu mandor secara lisan (<code>[H-1]</code>), tetapi mandor menerjemahkannya ke teknisi subkontraktor sebagai CB-2 (<code>[H-2]</code>). Visualisasi <em>swimlane</em> menyoroti absennya formulir verifikasi serah terima tertulis. Latihan: susun 3 <em>swimlane</em> untuk kasus pekerjaan bersama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klausul sengketa ganti rugi kontrak antarperusahaan.</p>
  <h4>Keterkaitan</h4><p>Memperkaya ketajaman bagan ECF dasar dari Bab 8. Sumber: [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan subkontraktor sepenuhnya tanpa memperbaiki celah antarmuka koordinasi yang berada dalam kendali pemilik fasilitas.</p>
  </details>

  <details>
  <summary><h3>E. Memilih Metode RCA yang Proporsional</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan praktis agar tim tidak menghabiskan tenaga berlebih pada insiden kecil atau memakai metode terlalu dangkal pada kasus fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi metode RCA yang tepat berdasarkan tingkat keparahan aktual/potensi dan kompleksitas teknis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat 1 (Insiden minor / <em>near-miss</em> non-SIF): <em>5-Why</em> sederhana atau daftar periksa koreksi cepat (target 1–2 hari).</li>
    <li>Tingkat 2 (<em>Recordable</em> / <em>near-miss</em> SIF-p): <em>ECF + Fishbone 6M + Branched 5-Why</em> (target 7–14 hari).</li>
    <li>Tingkat 3 (Fatalitas / cedera berat / ledakan besar): <em>ECF Swimlane + Forensik NFPA 921 + Swiss Cheese/HFACS + FTA/Change Analysis</em> (target 30 hari).</li>
    <li>Fleksibilitas eskalasi metode bila di tengah investigasi terungkap kompleksitas tersembunyi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan metode proporsional memastikan kedalaman analisis kausal selaras dengan tingkat risiko sistemik dan sumber daya investigasi yang tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks keputusan <code>Kompleksitas Teknis × Potensi Keparahan</code>: bila kedua sumbu rendah gunakan <em>5-Why</em>; bila salah satu sedang-tinggi padukan <em>Fishbone + Barrier Analysis</em>; bila keduanya tinggi terapkan paket penuh + tinjauan sejawat eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kejadian baut panel jatuh tanpa korban di ruang kosong cukup diselesaikan dengan <em>5-Why</em> 1 jam. Sebaliknya, ledakan busbar switchgear 20 kV yang memicu pemadaman satu kawasan wajib menggunakan paket Tingkat 3. Latihan: tentukan paket metode untuk 4 jenis kejadian listrik.</p>
  <h4>Batas Cakupan</h4><p>Target hari kerja bersifat panduan operasional umum, dapat disesuaikan dengan batas regulasi lokal.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian metodologi analisis Bab 11–15 menuju pengujian hipotesis Bab 16. Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Memakai metode <em>5-Why</em> 5 menit untuk menganalisis insiden fatalitas sehingga puluhan akar sistemik tidak pernah tersentuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pengujian Hipotesis dan Penentuan Akar Masalah Terverifikasi</h2></summary>
<p><strong>Catatan:</strong> Tahap ini mengubah daftar kandidat penyebab menjadi kesimpulan ilmiah yang kebal terhadap bantahan. Merujuk metode ilmiah NFPA 921:2024, setiap hipotesis diuji terhadap seluruh bukti positif maupun negatif.</p>

  <details>
  <summary><h3>A. Perumusan Hipotesis Kausal Alternatif</h3></summary>
  <p><strong>Catatan:</strong> Mencegah <em>tunnel vision</em> dengan mewajibkan tim menyusun lebih dari satu penjelasan teknis yang masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis minimal tiga hipotesis kausal alternatif yang dapat diuji secara fisik maupun dokumenter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip metode ilmiah NFPA 921: hipotesis harus dirumuskan secara jelas dan dapat diuji (<em>testable/falsifiable</em>).</li>
    <li>Contoh kelompok hipotesis gangguan listrik: kegagalan isolasi internal, salah operasi manusia/salah isolasi, gangguan beban/eksternal, dan cacat pabrikan.</li>
    <li>Pentingnya memasukkan hipotesis yang tidak nyaman bagi manajemen (misalnya keterbatasan anggaran pemeliharaan).</li>
    <li>Larangan membuang hipotesis awal sebelum diuji terhadap bukti lapangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hipotesis kausal alternatif adalah penjelasan tentatif berbasis prinsip fisika dan fakta awal yang harus bersaing secara adil sampai satu atau lebih teruji tidak terbantahkan oleh bukti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tiap hipotesis dalam bentuk kalimat yang dapat dibuktikan salah: <code>H1: Gangguan dipicu oleh kenaikan resistansi kontak pada baut fasa S akibat tidak dikencangkan ulang sejak 2022.</code></p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kebakaran panel kontrol, susun 3 hipotesis: <code>H1</code> sambungan longgar internal, <code>H2</code> masuknya air hujan dari saluran atap memicu <em>tracking</em>, <code>H3</code> lonjakan tegangan eksternal merusak varistor SPD. Ketiganya diuji setara. Latihan: buat 3 hipotesis alternatif untuk kasus relai gagal trip.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian hipotesis statistik parametrik (uji-t/ANOVA) di luar kebutuhan investigasi insiden.</p>
  <h4>Keterkaitan</h4><p>Menjalankan penangkal <em>confirmation bias</em> yang diperkenalkan pada Bab 5. Sumber: [S7].</p>
  <h4>Kesalahan umum</h4><p>Langsung menyusun laporan hanya dari satu dugaan pertama yang tampak paling mudah dijelaskan.</p>
  </details>

  <details>
  <summary><h3>B. Eliminasi Sistematis dengan Bukti Positif dan Negatif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memakai ketiadaan bukti fisik tertentu (<em>negative evidence</em>) sama kuatnya dengan keberadaan bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun matriks pengujian hipotesis untuk mengeliminasi dugaan yang bertentangan dengan hukum fisika atau kronologi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti positif: tanda <em>arc bead</em>, rekaman arus gangguan COMTRADE, jejak jelaga sesuai arah tekanan.</li>
    <li>Bukti negatif: tidak adanya bekas percikan pada terminal SPD, tidak ada jejak air di jalur atap, suhu normal di fasa R dan T.</li>
    <li>Prinsip falsifikasi: satu bukti objektif kuat yang <em>mustahil</em> terjadi jika hipotesis benar sudah cukup untuk menggugurkan hipotesis tersebut.</li>
    <li>Penanganan status <em>undetermined</em> secara jujur jika seluruh bukti tidak cukup membedakan dua hipotesis tersisa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks pengujian hipotesis adalah tabel silang antara daftar hipotesis alternatif dan seluruh bukti terverifikasi untuk menilai mana yang didukung (<code>+</code>), bertentangan (<code>-</code>), atau netral (<code>0</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan skor kualitatif objektif pada tiap sel; hipotesis dengan satu saja kontradiksi fisik terkonfirmasi (<code>-</code> mutlak) harus dieliminasi atau direvisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Hipotesis <code>H3</code> (lonjakan tegangan merusak SPD) gugur karena pemeriksaan fisik menunjukkan indikator SPD utuh dan tidak ada bekas pecah termal (<code>-</code>), ditambah data log SCADA tidak mencatat <em>surge</em> tegangan (<code>-</code>). Hanya <code>H1</code> konsisten di semua baris bukti. Latihan: isi matriks 3 hipotesis × 5 bukti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian hukum 'di luar keraguan yang masuk akal' pidana.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan bukti fisik (Bab 6), digital (Bab 7), dan wawancara (Bab 8) dalam satu tabel keputusan. Sumber: [S7].</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksakan sebuah hipotesis favorit dengan mengabaikan satu bukti negatif yang bertentangan.</p>
  </details>

  <details>
  <summary><h3>C. Pembedaan Root Cause, Contributing Factor, dan Incidental Observation</h3></summary>
  <p><strong>Catatan:</strong> Menghindari daftar kesimpulan membingungkan yang mencampur penyebab utama dengan temuan sampingan tak relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan seluruh temuan terverifikasi ke dalam tiga tingkat relevansi kausal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Root Cause</em> (Akar Masalah): jika dihilangkan, kejadian puncak secara meyakinkan dapat dicegah berulang.</li>
    <li><em>Contributing Factor</em> (Faktor Kontributor): memperbesar peluang kejadian atau tingkat keparahan, tetapi menghilangkannya saja belum tentu mencegah insiden.</li>
    <li><em>Incidental Observation</em> (Temuan Kebetulan): pelanggaran atau cacat yang ditemukan saat inspeksi TKP namun tidak memiliki kaitan kausal dengan insiden.</li>
    <li>Mengapa <em>incidental observation</em> tetap wajib dicatat dan ditindaklanjuti terpisah agar tidak memicu kecelakaan di masa depan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Incidental observation</em> adalah penyimpangan keselamatan nyata yang terungkap selama proses investigasi tetapi tidak berkontribusi langsung maupun tidak langsung terhadap mekanisme insiden yang sedang dianalisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ajukan uji counterfactual: 'Apabila faktor ini tidak ada saat itu, apakah kejadian tetap terjadi?' Jika tetap terjadi dengan dampak sama → <em>Incidental</em>. Jika dampak mengecil → <em>Contributing</em>. Jika kejadian gagal terjadi → kandidat <em>Root Cause</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menginvestigasi ledakan sambungan terminal MDP, ditemukan poster jalur evakuasi pudar (<em>incidental</em>), tidak ada alarm suhu panel (<em>contributing</em>), dan tiadanya aturan audit pemeliharaan preventif wajib (<em>root cause</em>). Latihan: pilah 6 temuan menjadi tiga kategori tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak meniadakan kewajiban perbaikan atas <em>incidental observation</em> di luar ruang lingkup laporan utama.</p>
  <h4>Keterkaitan</h4><p>Menjaga fokus rekomendasi CAPA berprioritas tinggi pada Bab 17. Sumber: [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh temuan audit kecil ke daftar 'Akar Masalah' sehingga prioritas perbaikan kabur.</p>
  </details>

  <details>
  <summary><h3>D. Uji Kelayakan Akar Masalah OSHA (Three-Question Test)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan filter akhir untuk memastikan setiap kesimpulan akhir benar-benar dapat ditindaklanjuti oleh manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kalimat akar masalah final memakai tiga pertanyaan validasi OSHA sebelum menyetujui rekomendasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan 1: Apakah insiden akan terjadi jika akar masalah ini tidak ada?</li>
    <li>Pertanyaan 2: Apakah masalah ini akan terulang akibat akar masalah yang sama bila tidak dikoreksi?</li>
    <li>Pertanyaan 3: Apakah akar masalah ini berada di dalam kendali manajemen untuk diubah secara praktis?</li>
    <li>Contoh reformulasi akar masalah dari pernyataan pasif ('usia panel tua') menjadi kelemahan tata kelola ('tidak ada program evaluasi siklus hidup aset').</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Three-question root cause test</em> adalah uji kualitas akhir untuk membedakan akar masalah sistemik yang dapat ditindaklanjuti dari gejala teknis atau faktor eksternal di luar kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap pernyataan akar masalah wajib lolos ketiga jawaban: (1) Tidak, (2) Ya, (3) Ya. Bila salah satu gagal, lanjutkan penelusuran <em>Why</em> satu tingkat lebih dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pernyataan 'listrik padam akibat petir' gagal pada Pertanyaan 3 (petir di luar kendali manajemen). Reformulasi yang lulus: 'Tidak adanya evaluasi berkala dan penggantian <em>surge arrester</em> gardu induk sehingga proteksi gagal mengalihkan surja petir.' Latihan: uji dan perbaiki 3 draf akar masalah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis biaya-manfaat finansial untuk keputusan penggantian aset.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang akhir sebelum masuk ke perancangan tindakan korektif Bab 17. Sumber: [S4].</p>
  <h4>Kesalahan umum</h4><p>Menulis 'faktor cuaca' atau 'umur komponen' sebagai kesimpulan final tanpa menanyakan kelemahan program inspeksi atau proteksinya.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi Alasan Penolakan Hipotesis</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan kredibilitas laporan apabila hasil investigasi dipertanyakan ulang oleh manajemen, auditor, atau pihak asuransi di kemudian hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun paragraf pendek transparan yang menjelaskan mengapa hipotesis alternatif dikesampingkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa mencantumkan hipotesis yang ditolak memperlihatkan ketelitian ilmiah tim.</li>
    <li>Format ringkas: nama hipotesis, bukti yang mengujinya, dan alasan fisik/kronologis penolakan.</li>
    <li>Mencegah tuduhan 'menyembunyikan fakta' atau penyelidikan ulang tak perlu oleh pihak ketiga.</li>
    <li>Menjaga nada bahasa netral dan objektif saat menulis penolakan dugaan dari saksi atau vendor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Catatan eliminasi hipotesis adalah ringkasan tertulis yang merujuk bukti spesifik untuk mendokumentasikan dasar penolakan setiap penjelasan alternatif yang sempat dipertimbangkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pola 2 kalimat: <code>Hipotesis [X] dipertimbangkan berdasarkan [dugaan awal]. Hipotesis ini dieliminasi karena [bukti positif/negatif spesifik + kode bukti].</code></p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Hipotesis sabotase/pengoperasian manual di luar jadwal sempat dipertimbangkan. Hipotesis ini dieliminasi karena log akses kartu pintu ruang panel menunjukkan tidak ada masuk-keluar selain tim terdaftar serta CCTV koridor tidak merekam pergerakan (<code>[LOG-07]</code>, <code>[CCTV-03]</code>).' Latihan: tulis catatan eliminasi untuk 2 dugaan gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat tuduhan personal terhadap pihak yang sempat mengusulkan hipotesis tersebut.</p>
  <h4>Keterkaitan</h4><p>Memperkuat lampiran teknis laporan investigasi akhir pada Bab 18. Sumber: [S7].</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh jejak diskusi alternatif sehingga pembaca laporan menduga tim tidak mempertimbangkan kemungkinan lain.</p>
  </details>

  <details>
  <summary><h3>F. Tinjauan Sejawat (Peer Review) Internal Sebelum Finalisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengadakan pengecekan dingin (<em>cold-eyes review</em>) oleh insinyur atau spesialis K3 yang tidak terlibat langsung dalam tim investigasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan daftar periksa <em>peer review</em> 6 butir untuk memastikan kesimpulan kausal kedap cacat logika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan <em>peer review</em>: menangkap bias kelompok, lompatan logika 5-Why, atau rekomendasi lemah sebelum laporan diserahkan ke manajemen puncak.</li>
    <li>Siapa peninjau ideal: spesialis listrik senior atau fasilitator RCA dari area fasilitas lain.</li>
    <li>Enam poin audit cepat: kecukupan bukti, konsistensi kronologi, kelengkapan eliminasi hipotesis, kekuatan uji 3 pertanyaan, kesesuaian hierarki kontrol, dan kejelasan bahasa netral.</li>
    <li>Penjadwalan 1–2 hari kerja khusus untuk umpan balik <em>peer review</em> sebelum tanggal jatuh tempo laporan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Cold-eyes peer review</em> adalah pemeriksaan independen atas draf laporan investigasi oleh profesional kompeten di luar tim untuk menguji kekuatan bukti dan ketajaman logika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertanyaan penilai: 'Jika saya tidak hadir di TKP dan hanya membaca draf ini beserta lampirannya, apakah saya tiba pada kesimpulan akar masalah yang sama?'</p>
  <h4>Contoh &amp; latihan</h4><p>Peninjau menemukan klaim 'relai terlambat 50 ms' tidak menyertakan tangkapan layar setelan <em>time dial</em> relai. Tim segera menambahkan berkas setelan sebagai lampiran sebelum laporan disetujui. Latihan: susun daftar periksa <em>peer review</em> 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit kepatuhan regulasi dari otoritas pemerintah.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang kualitas terakhir sebelum penyusunan CAPA final (Bab 17) dan laporan (Bab 18). Sumber: [S1] [S7].</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>peer review</em> sebagai serangan pribadi sehingga tim mempertahankan draf cacat logika.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Penyusunan Tindakan Korektif dan Preventif (CAPA) Berbasis Hierarki Kontrol</h2></summary>
<p><strong>Catatan:</strong> Investigasi terbaik tidak ada artinya jika tidak menghasilkan perubahan nyata yang mencegah kecelakaan serupa. Bab ini membimbing perancangan paket CAPA yang efektif menggunakan Hierarki Pengendalian NIOSH.</p>

  <details>
  <summary><h3>A. Penerapan Hierarki Pengendalian NIOSH untuk Akar Masalah Listrik</h3></summary>
  <p><strong>Catatan:</strong> Mendorong tim merancang kontrol yang menghilangkan bahaya di sumbernya alih-alih mengandalkan disiplin manusia semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dan mengurutkan minimal tiga opsi kontrol dari tingkat tertinggi hingga terendah pada setiap akar masalah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima tingkat NIOSH: Eliminasi, Substitusi, Rekayasa (<em>Engineering Controls</em>), Administratif, dan APD (<em>PPE</em>).</li>
    <li>Mengapa Eliminasi, Substitusi, dan Rekayasa jauh lebih andal: bekerja tanpa memerlukan kepatuhan atau ingatan konstan pekerja.</li>
    <li>Contoh aplikasi kelistrikan: <em>de-energize</em>/hilangkan tugas bertegangan (Eliminasi), turunkan tegangan kontrol 230 V ke 24 V DC (Substitusi), pasang <em>interlock</em> mekanis dan sensor suhu nirkabel (Rekayasa), perbarui SOP &amp; pelatihan (Administratif).</li>
    <li>Kapan APD dipakai: sebagai perlindungan pelengkap terakhir selama kontrol tingkat tinggi belum sepenuhnya memadai atau sedang dibangun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hierarki Pengendalian NIOSH (CDC) adalah kerangka sistematis untuk menentukan tindakan pengendalian bahaya yang paling efektif secara berurutan dari penghilangan sumber hingga alat pelindung diri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajibkan setiap rekomendasi tingkat Administratif/APD disertai catatan alasan singkat mengapa Eliminasi, Substitusi, atau Rekayasa tidak dapat diterapkan segera.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencegah panas berlebih pada terminal panel MDP: (Rekayasa) pasang sensor termal <em>wireless</em> kontinu dengan alarm otomatis &amp; penutup transparan <em>IR window</em> untuk inspeksi aman; (Administratif) wajibkan jadwal termografi triwulanan. Latihan: susun satu opsi per tingkat NIOSH untuk bahaya <em>backfeed</em> UPS.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang detail rating ATPV/EBT pakaian tahan busur (dibahas pada Buku 18).</p>
  <h4>Keterkaitan</h4><p>Sejalan langsung dengan persyaratan ISO 45001 klausul 8.1.2 yang diulas pada Bab 1. Sumber: [S9] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menulis seluruh paket CAPA hanya berupa 'sosialisasi ulang SOP dan pasang stiker peringatan' yang berada di tingkat bawah hierarki.</p>
  </details>

  <details>
  <summary><h3>B. Tindakan Korektif Sementara vs Permanen (ICA vs PCA)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola kesenjangan waktu antara penutupan bahaya mendesak dengan proyek modifikasi rekayasa yang membutuhkan waktu pengadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang pasangan <em>Interim Corrective Action (ICA)</em> dan <em>Permanent Corrective Action (PCA)</em> dengan kriteria transisi tegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik ICA: cepat diterapkan (jam–hari), menurunkan risiko segera, memiliki masa berlaku terbatas.</li>
    <li>Karakteristik PCA: menyelesaikan akar masalah sistemik secara permanen (minggu–bulan), terverifikasi tahan lama.</li>
    <li>Aturan pencabutan ICA: ICA tidak boleh dihentikan sebelum PCA selesai dipasang, diuji, dan diverifikasi efektif.</li>
    <li>Pelaporan berkala status PCA yang terlambat kepada pimpinan puncak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Permanent Corrective Action (PCA)</em> adalah perubahan desain, proses, atau sistem manajemen yang menghilangkan akar masalah secara berkelanjutan sehingga risiko tidak kembali meningkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan dalam satu baris rencana: <code>Akar Masalah | ICA (berlaku s.d. tanggal X) | PCA | Kriteria Verifikasi PCA sebelum ICA dicabut</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>ICA: inspeksi visual dan pengencangan torsi darurat di 7 panel sejenis dalam 48 jam. PCA: pemasangan jendela inspeksi inframerah permanen dan pembaruan jadwal PM otomatis di CMMS dalam 90 hari. Latihan: buat pasangan ICA-PCA untuk 3 akar masalah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengelolaan pengadaan barang/tender proyek rekayasa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kontrol penahanan sementara segera pasca-insiden pada Bab 4. Sumber: [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda peringatan sementara (<em>ICA</em>) tanpa memeriksa apakah modifikasi panel permanen (<em>PCA</em>) sudah berfungsi.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip SMART dalam Perancangan Rencana Aksi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap rekomendasi investigasi memiliki kejelasan pelaksana, ukuran hasil, dan tenggat yang dapat ditagih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah rekomendasi kabur menjadi pernyataan tugas CAPA berformat <em>SMART</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Specific</em>: tindakan teknis jelas dan menyebut aset/prosedur target.</li>
    <li><em>Measurable</em>: memiliki bukti penyelesaian terukur (foto, sertifikat uji, revisi dokumen).</li>
    <li><em>Achievable</em>: didukung anggaran, kewenangan, dan sumber daya realistis.</li>
    <li><em>Relevant</em>: secara langsung memutus akar masalah terverifikasi di Bab 16.</li>
    <li><em>Time-bound</em>: mencantumkan tanggal jatuh tempo spesifik beserta satu nama penanggung jawab tunggal (<em>single point of accountability</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Format <em>SMART</em> mencegah rekomendasi CAPA menggantung tanpa pemilik atau selesai hanya di atas kertas tanpa perubahan nyata di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari menetapkan dua departemen sekaligus sebagai penanggung jawab (misalnya 'K3 &amp; Maintenance'). Tetapkan satu nama/jabatan spesifik dengan satu tanggal kalender pasti.</p>
  <h4>Contoh &amp; latihan</h4><p>Lemah: 'Perbaiki label panel di seluruh pabrik secepatnya.' SMART: 'Manajer Pemeliharaan Listrik menyelesaikan penggantian label akrilik tahan panas terverifikasi diagram <em>as-built</em> pada 18 panel MDP/SDP Gedung A–C paling lambat 30 November 2026, dibuktikan daftar periksa foto 100%.' Latihan: perbaiki 4 rekomendasi lemah menjadi SMART.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggunaan perangkat lunak manajemen proyek Gantt chart terperinci.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pemantauan tingkat penutupan tepat waktu pada Bab 19. Sumber: [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menetapkan tenggat seragam 30 hari untuk semua rekomendasi tanpa membedakan perbaikan label vs penggantian switchgear tegangan menengah.</p>
  </details>

  <details>
  <summary><h3>D. Pencegahan Bahaya Baru melalui Management of Change (MOC)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah upaya perbaikan keselamatan pascainsiden justru memicu risiko kelistrikan baru yang tidak terduga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kajian risiko prapelaksanaan (<em>pre-change risk assessment</em>) sesuai ISO 45001 klausul 8.1.3 dan 10.2(e).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh efek samping tak diinginkan: menambah <em>interlock</em> yang menghambat evakuasi darurat, mengganti pemutus sehingga merusak koordinasi proteksi, menambah kamera/sensor di dekat busbar bertegangan.</li>
    <li>Pertanyaan wajib MOC: apakah perubahan memengaruhi gambar <em>as-built</em>, studi energi busur, pelatihan operator, atau daftar suku cadang?</li>
    <li>Pembaruan serentak seluruh dokumen terkait setelah perubahan dipasang.</li>
    <li>Pengujian penerimaan lapangan (<em>commissioning check</em>) sebelum sistem diserahkan kembali ke operasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Management of Change (MOC)</em> adalah proses evaluasi terstruktur sebelum suatu modifikasi teknis atau prosedural diterapkan guna memastikan tidak lahirnya bahaya baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menutup setiap CAPA rekayasa, jalankan 3 cek MOC: (1) Apakah ada bahaya baru yang muncul? (2) Apakah koordinasi proteksi dan gambar <em>as-built</em> sudah diperbarui? (3) Apakah seluruh pekerja terdampak sudah diberi penjelasan perubahan?</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencegah kesalahan buka panel, tim memasang kunci permanen tambahan pada pintu panel kontrol. Kajian MOC mengungkap kunci tersebut menghalangi pemutusan cepat saat kebakaran internal—diubah menjadi sakelar pengaman pintu dengan <em>interlock</em> yang dapat dibuka dari luar oleh petugas berwenang. Latihan: evaluasi potensi bahaya baru dari 2 usulan CAPA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen perubahan teknologi informasi (IT change management).</p>
  <h4>Keterkaitan</h4><p>Menutup celah <em>configuration drift</em> yang dibahas pada Bab 9. Sumber: [S10].</p>
  <h4>Kesalahan umum</h4><p>Memasang modifikasi kabel atau relai sebagai tindak lanjut CAPA tanpa memperbarui gambar satu garis fasilitas.</p>
  </details>

  <details>
  <summary><h3>E. Pelacakan Penutupan dan Verifikasi Efektivitas CAPA</h3></summary>
  <p><strong>Catatan:</strong> Membedakan status 'tugas selesai dilaksanakan' (<em>implementation</em>) dengan 'masalah terbukti tidak terulang' (<em>effectiveness</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang mekanisme audit efektivitas 3–6 bulan pasca-implementasi CAPA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 penutupan: verifikasi bukti implementasi fisik/dokumen (<em>close-out verification</em>).</li>
    <li>Tahap 2 penutupan: audit efektivitas tertunda (<em>effectiveness review</em>) 90–180 hari kemudian untuk mengecek keberlanjutan di lapangan.</li>
    <li>Indikator keberhasilan efektivitas: kepatuhan pekerja pada observasi acak, tidak adanya <em>repeat near-miss</em>, dan ketepatan waktu PM di CMMS.</li>
    <li>Tindakan eskalasi apabila audit efektivitas menemukan kebiasaan lama kembali muncul (<em>backsliding</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Effectiveness review</em> (ISO 45001 klausul 10.2) adalah pengujian lapangan berkala setelah suatu CAPA ditutup guna memastikan solusi tersebut benar-benar berfungsi dan tidak menimbulkan regresi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio efektivitas CAPA: $\text{Effectiveness Rate} = (N_{\text{CAPA lolos audit 90 hari}} / N_{\text{CAPA diaudit}}) \times 100\%$. CAPA yang gagal wajib dibuka kembali (<em>re-opened</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Lima bulan setelah revisi prosedur inspeksi torsi diterapkan, audit acak pada 6 panel menemukan seluruh catatan torsi lengkap dan tidak ada titik panas $> 10\,^\circ\text{C}$ pada termografi ulang—CAPA dinyatakan efektif. Latihan: susun kriteria bukti efektivitas untuk 4 jenis tindakan korektif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit sertifikasi ISO 45001 oleh lembaga eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator kualitas utama dalam dasbor keselamatan tahunan Bab 19. Sumber: [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menganggap CAPA tuntas selamanya begitu berkas revisi SOP diunggah ke intranet tanpa pernah memeriksa penerapannya di ruang panel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Penyusunan Laporan Investigasi Kecelakaan Listrik</h2></summary>
<p><strong>Catatan:</strong> Laporan investigasi adalah produk resmi yang menjembatani temuan lapangan dengan keputusan pimpinan dan memori organisasi. Bab ini mengatur struktur, gaya bahasa netral, visualisasi teknis, serta retensi arsipnya.</p>

  <details>
  <summary><h3>A. Struktur Baku Laporan Investigasi Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan seluruh elemen esensial dalam urutan logis agar pembaca eksekutif maupun teknis cepat menemukan informasi yang dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kerangka laporan investigasi lengkap yang memenuhi ekspektasi standar ILO, OSHA, dan ISO 45001.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian pembuka: halaman judul terkendali (kode insiden, klasifikasi kerahasiaan, tanggal, versi) dan ringkasan eksekutif 1 halaman.</li>
    <li>Bagian inti faktual: profil kejadian &amp; lokasi, metodologi &amp; komposisi tim, kronologi terverifikasi (ECF), dan temuan bukti (fisik, digital, wawancara).</li>
    <li>Bagian analitis: ringkasan metode RCA (5-Why/Fishbone/Swiss Cheese/HFACS), pengujian hipotesis, serta daftar akar masalah vs kontributor.</li>
    <li>Bagian tindak lanjut: matriks CAPA (SMART + Hierarki Kontrol), lampiran teknis (foto berskala, log SOE, <em>chain of custody</em>, gambar satu garis).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laporan investigasi kecelakaan listrik adalah dokumen rekaman resmi terstruktur yang mengintegrasikan fakta terverifikasi, penalaran kausal berbasis bukti, dan rencana perbaikan terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi bagian utama naratif untuk insiden berat maksimal 15–25 halaman agar tetap terbaca oleh pimpinan; pindahkan data mentah (COMTRADE, transkrip wawancara, formulir kalibrasi) ke dalam Lampiran.</p>
  <h4>Contoh &amp; latihan</h4><p>Struktur ringkasan eksekutif 1 halaman memuat 4 kotak: <em>Apa yang Terjadi</em>, <em>Dampak &amp; Potensi SIF</em>, <em>Akar Masalah Utama</em>, dan <em>3 Tindakan Korektif Prioritas</em>. Latihan: buat kerangka daftar isi untuk laporan insiden switchgear.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup format laporan hukum spesifik kepolisian atau pengadilan.</p>
  <h4>Keterkaitan</h4><p>Mengumpulkan seluruh keluaran Bab 6–17 ke dalam satu dokumen final terpadu. Sumber: [S1] [S2] [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan kesimpulan akar masalah di halaman 18 sehingga pimpinan tidak langsung memahami risiko utama dan urgensi tindakan.</p>
  </details>

  <details>
  <summary><h3>B. Gaya Bahasa Objektif, Netral, dan Bebas Tuduhan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga profesionalisme dan nilai pembuktian laporan dengan menghilangkan kata sifat emosional atau spekulasi tak berdasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyunting kalimat laporan yang bernada menghakimi menjadi pernyataan faktual yang terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari kata bermuatan emosional: 'ceroboh', 'malas', 'fatal akibat kebodohan', 'seharusnya sudah tahu'.</li>
    <li>Mengutamakan kalimat aktif dengan angka, satuan, dan kode bukti dibanding istilah relatif ('sangat panas', 'cukup lama', 'kencang').</li>
    <li>Membedakan kalimat fakta ('baut tidak berputar pada uji torsi') dari kalimat interpretasi ('menunjukkan kemungkinan...').</li>
    <li>Konsistensi terminologi kelistrikan dan penyebutan jabatan/peran (misalnya 'Teknisi A') alih-alih nama asli pada versi distribusi luas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penulisan investigasi netral adalah penyampaian fakta dan keterkaitan kausal tanpa menyisipkan opini moral, dugaan niat, atau bahasa yang menyudutkan individu tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji sunting: ganti setiap kata sifat subjektif (<code>sangat</code>, <code>buruk</code>, <code>lalai</code>, <code>sering</code>) dengan ukuran nyata (<code>suhu 142 °C</code>, <code>terlambat 95 hari</code>, <code>tidak ditemukan catatan</code>, <code>3 dari 4 kali</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Bias: 'Teknisi A dengan ceroboh mengabaikan peringatan panel.' Netral: 'Teknisi A membuka pintu kompartemen kabel Panel MDP-2 tanpa melakukan verifikasi ketiadaan tegangan; label peringatan pada pintu depan dalam kondisi pudar 70% dan tidak terbaca pada pencahayaan 110 lux (<code>[F-04]</code>).' Latihan: sunting 5 kalimat laporan bias.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata bahasa umum penulisan surat bisnis.</p>
  <h4>Keterkaitan</h4><p>Menjaga prinsip <em>Just Culture</em> (Bab 3) tetap tercermin hingga dokumen akhir. Sumber: [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengutip kalimat spekulasi saksi seolah-olah merupakan kesimpulan resmi tim investigasi.</p>
  </details>

  <details>
  <summary><h3>C. Visualisasi Teknis: Diagram Satu Garis, Garis Waktu, dan Matriks Bukti</h3></summary>
  <p><strong>Catatan:</strong> Membuat temuan teknis rumit dapat dipahami dalam hitungan detik oleh pembaca non-elektro maupun insinyur ahli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tiga visualisasi inti yang meningkatkan keterbacaan laporan investigasi listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram satu garis beranotasi: tandai titik isolasi aktual, sumber energi tersisa/<em>backfeed</em>, dan lokasi tepat busur atau kerusakan.</li>
    <li>Garis waktu (<em>timeline</em>) visual terintegrasi: sejajarkan peristiwa fisik, pembacaan SCADA/SOE terkoreksi, dan tindakan manusia.</li>
    <li>Foto beranotasi bersih: gunakan panah tajam dan teks singkat dengan kotak latar kontras, tanpa menutupi area bukti utama.</li>
    <li>Keterangan gambar (<em>caption</em>) lengkap memuat nomor bukti, lokasi, arah pandang kamera, dan hal penting yang harus diperhatikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Visualisasi teknis investigasi adalah penyajian grafis data kelistrikan dan kronologi yang memungkinkan pembaca memverifikasi klaim kausal secara cepat dan akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap gambar dalam laporan wajib memenuhi 3 syarat: dirujuk di dalam teks naratif, memiliki nomor gambar dan <em>caption</em> faktual, serta mencantumkan orientasi atau skala ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada foto kubikel hangus, sisipkan satu panah merah menuju <code>Arc Notch Fasa S [TKP-03]</code> dan satu panah biru menuju <code>Label Sirkuit Lepas</code>, lalu letakkan versi foto asli tanpa anotasi di Lampiran. Latihan: rancang <em>caption</em> informatif untuk 3 foto bukti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengeditan foto artistik; foto bukti asli dilarang diubah kontras/warnanya tanpa keterangan.</p>
  <h4>Keterkaitan</h4><p>Menampilkan kembali data dari Bab 6 (fotografi), Bab 7 (SOE), dan Bab 8 (ECF) secara efektif. Sumber: [S7].</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 20 foto kecil tanpa keterangan atau panah di halaman akhir sehingga pembaca bingung memahami relevansinya.</p>
  </details>

  <details>
  <summary><h3>D. Pemisahan Versi Laporan Internal, Eksternal, dan Privasi</h3></summary>
  <p><strong>Catatan:</strong> Melindungi data pribadi pekerja dan informasi sensitif perusahaan saat laporan perlu dibagikan kepada pihak luar atau pekerja lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan matriks distribusi akses untuk tiga versi keluaran laporan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Versi lengkap terbatas (<em>Controlled Full Report</em>): hanya untuk pimpinan puncak, komite K3, tim hukum, dan pemilik aset (dilengkapi lampiran penuh).</li>
    <li>Versi ringkasan pembelajaran (<em>Anonymized Learning Brief</em>): tanpa nama pribadi, foto cedera grafis, atau transkrip mentah—aman untuk dibagikan ke seluruh pekerja.</li>
    <li>Versi notifikasi eksternal/asuransi/otoritas: difokuskan pada fakta objektif dan tindakan korektif sesuai kebutuhan permintaan resmi.</li>
    <li>Kontrol distribusi berkas digital (tanda air/watermark, proteksi kata sandi, dan larangan unggah ke layanan publik tanpa izin).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Anonimisasi laporan adalah penghapusan identitas pribadi langsung maupun tidak langsung (nama, nomor induk, wajah, shift unik) agar fokus pembelajaran tertuju pada sistem, bukan individu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel kontrol distribusi 3 kolom: <code>Versi Dokumen | Penerima Diizinkan | Elemen yang Disunting/Dihapus</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Nama 'Budi Santoso, Teknisi Shift B' diganti menjadi 'Teknisi Listrik Berpengalaman' dalam <em>Learning Brief</em> 2 halaman yang ditempel di ruang istirahat agar rekan lintas pabrik dapat belajar tanpa mempermalukan korban. Latihan: tentukan informasi yang harus disensor pada draf laporan 5 halaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian hukum perlindungan data pribadi yurisdiksi spesifik.</p>
  <h4>Keterkaitan</h4><p>Melindungi kerahasiaan data medis dan wawancara yang dimulai pada Bab 5. Sumber: [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Membagikan laporan investigasi penuh lengkap dengan foto luka dan catatan medis pekerja melalui grup obrolan massal.</p>
  </details>

  <details>
  <summary><h3>E. Penyimpanan, Retensi Arsip, dan Keterlacakan Dokumen</h3></summary>
  <p><strong>Catatan:</strong> Menjamin catatan investigasi tetap utuh, mudah dicari untuk audit, dan tersedia sebagai rujukan historis jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun skema penamaan berkas, pencadangan, dan kebijakan masa simpan arsip investigasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persyaratan retensi informasi terdokumentasi menurut ISO 45001 klausul 10.2 serta kewajiban penyimpanan rekam medis/cedera OSHA (minimal 5 tahun untuk Log 300).</li>
    <li>Struktur direktori digital baku: <code>[TAHUN]/[ID-INSIDEN]/01_Foto_Asli</code>, <code>02_Log_Digital</code>, <code>03_Wawancara</code>, <code>04_Analisis</code>, <code>05_Laporan_Final</code>, <code>06_Bukti_CAPA</code>.</li>
    <li>Verifikasi integritas berkas jangka panjang (format PDF/A untuk laporan akhir, penyimpanan <em>backup</em> terpisah/cloud berakses terbatas).</li>
    <li>Pengindeksan kata kunci peralatan (misalnya <code>MDP</code>, <code>20kV</code>, <code>backfeed</code>) agar mudah ditelusuri bila muncul insiden serupa tahun berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Retensi arsip investigasi adalah pengelolaan penyimpanan terindeks seluruh bukti dan hasil investigasi selama periode minimum tertentu guna mendukung audit, tren historis, dan pembelajaran organisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konvensi penamaan berkas seragam: <code>INV-[YYYYMMDD]-[LOKASI]-[KATEGORI]-v[X.Y].pdf</code> dan catat lokasi penyimpanan fisik barang bukti yang masih ditahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga tahun setelah insiden panel A, fasilitas lain mengalami <em>near-miss</em> serupa. Berkat penamaan terindeks dengan kata kunci <code>backfeed-UPS</code>, insinyur dapat menarik laporan lama dalam 2 menit dan mengadopsi solusi <em>interlock</em> yang terbukti efektif. Latihan: rancang struktur folder baku untuk 1 arsip investigasi.</p>
  <h4>Batas Cakupan</h4><p>Durasi retensi minimum wajib disesuaikan jika terdapat ketentuan lokal yang lebih lama dari standar acuan 5 tahun OSHA.</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis tren multi-tahun dan audit efektivitas program pada Bab 19. Sumber: [S1] [S2] [S5] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menyimpan foto dan log penting hanya di laptop pribadi seorang investigator sehingga hilang saat pegawai tersebut berpindah kerja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Metrik Kinerja Keselamatan, Tren Data, dan Pembelajaran Organisasi</h2></summary>
<p><strong>Catatan:</strong> Tujuan akhir investigasi bukan menumpuk laporan, melainkan menurunkan risiko sistemik dari waktu ke waktu. Bab ini menyajikan perhitungan metrik <em>lagging</em> dan <em>leading</em>, analisis tren, serta cara menyebarkan pelajaran lapangan secara efektif.</p>

  <details>
  <summary><h3>A. Perhitungan Indikator Lagging: TRIR, DART, LTIR, dan Severity Rate</h3></summary>
  <p><strong>Catatan:</strong> Menguasai rumus standar internasional untuk mengukur dan membandingkan kinerja historis cedera kerja secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung empat indikator <em>lagging</em> utama dari data jam kerja dan catatan kasus Log 300.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis konstanta 200.000 jam kerja OSHA (setara 100 pekerja penuh waktu selama 1 tahun × 40 jam × 50 minggu).</li>
    <li>TRIR (<em>Total Recordable Incident Rate</em>): $(\text{Total Kasus Recordable} \times 200.000) / \text{Total Jam Kerja}$.</li>
    <li>DART (<em>Days Away, Restricted, or Transfer</em>): $(\text{Kasus DART} \times 200.000) / \text{Total Jam Kerja}$.</li>
    <li>LTIR (<em>Lost Time Injury Rate</em>) dan <em>Severity Rate</em> (rata-rata hari hilang per kasus atau per 200.000 jam kerja).</li>
    <li>Keterbatasan <em>lagging indicator</em>: bersifat reaktif, mudah berfluktuasi secara statistik pada organisasi kecil, dan tidak menangkap potensi SIF.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Indikator <em>lagging</em> adalah metrik hasil yang mengukur kegagalan keselamatan yang telah terjadi di masa lalu berdasarkan jumlah cedera tercatat atau hari kerja yang hilang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pembilang dan penyebut konsisten untuk cakupan periode dan populasi pekerja yang sama (termasuk kontraktor bila diawasi langsung).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah divisi pemeliharaan listrik membukukan 450.000 jam kerja setahun dengan 3 kasus <em>recordable</em> (2 di antaranya DART dan 1 LTI dengan 15 hari hilang). Maka: $\text{TRIR} = (3 \times 200.000)/450.000 = 1{,}33$; $\text{DART} = (2 \times 200.000)/450.000 = 0{,}89$; $\text{LTIR} = (1 \times 200.000)/450.000 = 0{,}44$. Latihan: hitung ulang bila jam kerja naik menjadi 600.000.</p>
  <h4>Batas Cakupan</h4><p>Indikator berbasis 1.000.000 jam kerja (ILO/LTIFR) memakai konstanta berbeda namun konsep identik.</p>
  <h4>Keterkaitan</h4><p>Mengolah data catatan OSHA 300 Log yang diperkenalkan pada Bab 2. Sumber: [S2] [S5].</p>
  <h4>Kesalahan umum</h4><p>Menjadikan nilai TRIR = 0 sebagai bukti pasti bahwa risiko ledakan busur listrik sudah tidak ada di fasilitas.</p>
  </details>

  <details>
  <summary><h3>B. Perancangan Indikator Leading Berbasis Investigasi dan CAPA</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan pandangan ke belakang (<em>lagging</em>) dengan pemantauan proaktif kekuatan penghalang keselamatan (<em>leading</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan minimal empat <em>leading indicator</em> yang terukur, bermakna, dan mendorong perilaku pencegahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat penutupan CAPA tepat waktu (<em>on-time CAPA closure rate</em>, terutama prioritas tinggi/SIF-p).</li>
    <li>Rasio pelaporan <em>near-miss</em> per 100 pekerja per tahun dan persentase <em>near-miss</em> yang diberi penandaan SIF-p.</li>
    <li>Tingkat penyelesaian audit kualitas investigasi (<em>peer review pass rate</em>).</li>
    <li>Persentase kepatuhan jadwal pemeliharaan preventif peralatan listrik kritis (<em>critical electrical PM compliance</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Indikator <em>leading</em> adalah metrik prediktif proaktif yang memantau aktivitas pencegahan, kualitas penghalang, dan kecepatan koreksi kelemahan sistem sebelum terjadi kecelakaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan formula proporsi jelas dengan target minimum, misalnya: $\text{PM Kritis Tepat Waktu} = (N_{\text{PM selesai} \le \text{due date}} / N_{\text{PM jatuh tempo}}) \times 100\%$ (target $\ge 95\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kuartal II, dari 120 tugas PM panel kritis, 114 selesai tepat waktu ($95\%$); 18 dari 20 CAPA prioritas tinggi ditutup dalam SLA ($90\%$). Dua metrik ini segera memberi sinyal sehatnya pertahanan preventif meski tidak ada cedera tercatat. Latihan: susun 1 kartu skor 4 metrik <em>leading</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema bonus finansial eksekutif terkait metrik K3.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan pelaporan <em>near-miss</em> Bab 3 dan audit efektivitas CAPA Bab 17. Sumber: [S2] [S3] [S10].</p>
  <h4>Kesalahan umum</h4><p>Membuat <em>leading indicator</em> semu berupa 'jumlah jam kelas keselamatan' tanpa mengukur perubahan kualitas di lapangan.</p>
  </details>

  <details>
  <summary><h3>C. Analisis Tren Musiman, Area, dan Jenis Peralatan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola pengulangan halus lintas bulan dan lintas gedung yang tidak terlihat bila setiap insiden dibaca terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengolah data tahunan insiden listrik menjadi visualisasi tren berdasarkan waktu, kategori aset, dan jenis tugas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola musiman: peningkatan insiden saat musim hujan (kelembapan/<em>tracking</em>) atau saat jadwal <em>shutdown</em> tahunan (tekanan waktu, kontraktor padat).</li>
    <li>Pemetaan <em>heatmap</em> area/gedung dan kelompok peralatan (panel MDP, kabel feeder, inverter, UPS/baterai).</li>
    <li>Identifikasi tugas paling rawan (<em>troubleshooting</em>, pengujian komisioning, pembersihan panel, pengoperasian manual).</li>
    <li>Penggunaan diagram Pareto untuk menunjukkan 20% jenis masalah yang menyumbang 80% kejadian SIF-p.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Analisis tren insiden adalah pemeriksaan pola distribusi historis kecelakaan dan <em>near-miss</em> untuk mendeteksi kluster risiko berulang berdasarkan dimensi waktu, ruang, peralatan, atau aktivitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan data minimal 12–24 bulan; hitung pangsa tiap kategori lalu urutkan dari tertinggi ke terendah untuk membangun kurva Pareto kumulatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 30 insiden &amp; <em>near-miss</em> listrik 2 tahun terakhir: 14 kejadian ($46{,}7\%$) terjadi saat pekerjaan <em>troubleshooting</em> malam hari, dan 9 kejadian ($30\%$) terjadi selama periode <em>annual shutdown</em>. Fokus program peningkatan langsung diprioritaskan pada dua kondisi ini. Latihan: analisis tabel distribusi 24 kejadian fiktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan <em>machine learning</em> prediktif skala besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi agregasi kode HFACS pada Bab 14. Sumber: [S2] [S11].</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan tren statistik tajam dari hanya 2 atau 3 kejadian dalam satu bulan.</p>
  </details>

  <details>
  <summary><h3>D. Distribusi Safety Alert dan Lessons Learned ke Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyulap laporan investigasi tebal menjadi komunikasi 5 menit yang diingat teknisi tepat saat membuka pintu panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang <em>One-Point Lesson (OPL)</em> atau <em>Safety Alert</em> satu halaman yang relevan dan aplikatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format 1 halaman visual: <em>Apa yang terjadi</em> (ilustrasi/diagram), <em>Apa yang menyelamatkan/membahayakan</em>, dan <em>Apa 3 cek wajib sebelum kerja</em>.</li>
    <li>Penggunaan <em>safety moment</em> atau <em>toolbox talk</em> interaktif: ajak teknisi mendiskusikan 'Apakah kondisi serupa ada di panel kita?'.</li>
    <li>Distribusi multi-kanal: papan panel ruang gardu, rapat shift, dan pustaka digital mudah dicari.</li>
    <li>Menghindari kejenuhan peringatan (<em>alert fatigue</em>) dengan menjaga pesan ringkas, spesifik, dan bebas kalimat menyalahkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Lessons learned</em> lapangan adalah penyulingan temuan investigasi menjadi pesan visual singkat dan pertanyaan diskusi praktis agar perubahan perilaku serta pemeriksaan fisik benar-benar terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan formula 3 pertanyaan <em>toolbox talk</em>: (1) Di mana aset serupa berada di area kita? (2) Apakah penghalang yang sama bisa gagal di sini? (3) Apa yang harus kita periksa hari ini?</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah insiden <em>backfeed</em> UPS, diterbitkan <em>Safety Alert</em> 1 halaman dengan gambar dua jalur suplai berwarna kontras. Saat <em>toolbox talk</em> di Gedung C, seorang teknisi mengenali sakelar transfer tanpa label yang sama dan segera melaporkannya sebelum terjadi insiden. Latihan: susun satu <em>Safety Alert</em> 1 halaman dari kasus Bab 11.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas produksi video animasi pelatihan.</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan versi ringkasan pembelajaran teranonimisasi dari Bab 18. Sumber: [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Hanya mengirim PDF laporan 25 halaman lewat email ke ratusan teknisi tanpa pernah dibahas dalam rapat tatap muka shift.</p>
  </details>

  <details>
  <summary><h3>E. Audit Efektivitas Program Keselamatan Listrik Tahunan (NFPA 70E-2024)</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh pembelajaran investigasi ke dalam siklus tinjauan tahunan program keselamatan listrik organisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan temuan investigasi sepanjang tahun sebagai masukan audit program keselamatan listrik NFPA 70E-2024.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persyaratan audit program keselamatan listrik dalam NFPA 70E-2024 (prinsip, prosedur, dan <em>field work</em> audit).</li>
    <li>Bagaimana pola akar masalah berulang mengindikasikan kebutuhan pembaruan standar internal, bukan sekadar perbaikan lokal.</li>
    <li>Menilai kesiapan tim investigasi: kecukupan pelatihan, ketersediaan alat forensik dasar (kamera, <em>offset clock</em>, tag bukti), dan rasio ketepatan waktu.</li>
    <li>Penyusunan sasaran peningkatan program keselamatan listrik tahun berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Audit program keselamatan listrik adalah evaluasi berkala komprehensif atas kesesuaian, kelayakan, dan efektivitas pelaksanaan kebijakan, prosedur, serta pemeliharaan keselamatan listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkum 4 masukan wajib dari tim investigasi ke tinjauan manajemen tahunan: (1) Statistik &amp; tren SIF-p/HFACS, (2) Daftar <em>backlog</em> CAPA kritis, (3) Hasil uji efektivitas 90 hari, (4) Rekomendasi anggaran desain ulang/pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit tahunan menemukan 3 dari 4 insiden besar berkaitan dengan <em>condition of maintenance</em> yang lemah. Manajemen menyetujui anggaran khusus uji fungsional pemutus tenaga 5 tahunan di seluruh gardu untuk tahun berikutnya. Latihan: susun agenda tinjauan manajemen 60 menit berbasis data investigasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detail sertifikasi auditor pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh buku kembali ke siklus perbaikan berkelanjutan ISO 45001 klausul 10.2 (Bab 1). Sumber: [S8] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menjalankan audit tahunan hanya sebagai pemeriksaan kelengkapan tanda tangan berkas tanpa menguji apakah insiden serupa masih terulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu dan Pengelolaan Program Investigasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menguji penguasaan seluruh metode buku melalui tiga studi kasus listrik terpadu serta memberikan peta jalan pengelolaan dan peningkatan kapasitas program investigasi jangka panjang.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Kegagalan Isolasi Switchgear Saat Komisioning</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kombinasi <em>ECF Chart</em>, <em>5-Why Bercabang</em>, dan <em>HFACS</em> pada insiden tegangan menengah tanpa korban namun berdampak pemadaman besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis kasus komisioning 20 kV secara utuh mulai dari bukti awal hingga paket CAPA prioritas tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Latar kasus: percikan busur internal pada kubikel CB baru saat uji <em>energization</em> perdana; log COMTRADE merekam arus 11 kA selama 140 ms.</li>
    <li>Bukti fisik &amp; digital: sisa kain lap lembap/kawat uji tertinggal di belakang isolator busbar, tidak ada daftar periksa <em>foreign material exclusion (FME)</em>.</li>
    <li>Aplikasi <em>5-Why</em> bercabang: cabang benda asing tertinggal + cabang jadwal komisioning dipercepat tanpa <em>peer review</em> pra-energize.</li>
    <li>Pengkodean HFACS Level 1–4 dan perancangan CAPA hierarki kontrol (pengukuran <em>megger</em> &amp; foto kompartemen wajib sebelum penutupan pintu).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Studi kasus komisioning menegaskan bagaimana kegagalan kecil dalam manajemen kebersihan internal dan tekanan jadwal melahirkan insiden berenergi sangat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau 5 elemen berurutan: (1) Fakta &amp; SOE, (2) ECF, (3) 5-Why 2 cabang, (4) Kode HFACS dominan, (5) Paket 3 CAPA SMART + kriteria MOC.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji tahan isolasi <em>megger</em> dilakukan sebelum tim menutup pintu belakang tetapi tidak diulang setelah pemasangan baut pengaman akhir; kawat uji tertinggal memicu <em>flashover</em>. Perbaikan utama mewajibkan foto bukti kompartemen bersih sebelum segel energi dipasang. Latihan: tambahkan <em>Fault Tree</em> mini untuk menjelaskan kegagalan dua lapis inspeksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung energi insiden <em>arc flash</em> kubikel tersebut (dibahas di Buku 17).</p>
  <h4>Keterkaitan</h4><p>Mensintesis Bab 6, 7, 8, 11, 14, dan 17 dalam satu narasi praktis. Sumber: [S7] [S8] [S11].</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan teknisi pemasang kawat uji saja tanpa menambahkan pemeriksaan FME sistemik sebelum <em>energization</em>.</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Salah Urutan Isolasi pada Panel Distribusi Komersial</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kombinasi <em>Fishbone 6M</em>, <em>Swiss Cheese</em>, dan <em>Change Analysis</em> pada insiden kesalahan operasi akibat perubahan kondisi kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan bagaimana beberapa perubahan kecil sejajar menembus pertahanan saat pemeliharaan gedung komersial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Latar kasus: teknisi membuka penutup panel hidup di lantai 4 karena salah mengira pemutus utama Q1 di ruang utilitas telah memutus seluruh fasa.</li>
    <li>Temuan <em>Change Analysis</em>: pergantian teknisi pendamping, label Q1–Q2 terbalik setelah renovasi penyewa 6 bulan lalu, penerangan ruang 80 lux.</li>
    <li>Pemetaan <em>Fishbone 6M</em> &amp; irisan <em>Swiss Cheese</em>: melacak 4 lubang aktif dan laten yang berbaris sejajar.</li>
    <li>Rekomendasi permanen: verifikasi <em>as-built</em> pascarenovasi wajib, kode warna fisik &amp; <em>interlock</em> mekanis, lampu kerja darurat minimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Studi kasus panel komersial menyoroti bahwa insiden akibat 'salah buka panel' hampir selalu berakar pada <em>configuration drift</em> dan lemahnya pengendalian perubahan renovasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan perbandingan berdampingan tabel <em>Change Analysis</em> terhadap <em>Barrier Analysis</em> untuk memastikan tidak ada lubang irisan yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Renovasi penyewa memindahkan kabel jalur pencahayaan tanpa memperbarui label pintu panel. Perubahan ini tersembunyi selama 6 bulan hingga memicu kesalahan isolasi. CAPA menambahkan audit konsistensi gambar wajib sebagai syarat serah terima proyek renovasi. Latihan: rancang <em>Bow-Tie</em> satu halaman dari kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi bangunan gedung atau tata cara desain ulang panel (Buku 14 &amp; 22).</p>
  <h4>Keterkaitan</h4><p>Mensintesis Bab 9, 10, 12, 13, 15, dan 17 dalam skenario gedung komersial. Sumber: [S3] [S10] [S12].</p>
  <h4>Kesalahan umum</h4><p>Menutup kasus hanya dengan memasang ulang satu label yang terbalik tanpa mengaudit panel lain yang ikut terdampak proyek renovasi.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Near-Miss Berpotensi Fatal Akibat Kegagalan Interlock Grounding Switch Kubikel 20 kV</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan nilai luar biasa dari pelaporan <em>near-miss</em> dan penandaan SIF-p ketika penghalang indikator tegangan kapasitif berhasil mencegah penutupan <em>grounding switch</em> pada busbar bertegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan investigasi <em>near-miss</em> SIF-p penuh pada kegagalan interlock kubikel tegangan menengah tanpa menunggu terjadinya korban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Latar kasus: saat persiapan pemeliharaan trafo di gardu distribusi, teknisi akan menutup <em>earthing/grounding switch</em> pada sel kubikel 20 kV yang dikira sudah bebas tegangan.</li>
    <li>Penghalang yang berhasil: lampu <em>Voltage Detecting System</em> (VDS) kapasitif tetap menyala dan pengecekan ulang pada bus coupler menemukan pin <em>interlock</em> mekanis aus sehingga tuas dapat diputar sebagian meski sakelar utama belum penuh di posisi <em>racked-out</em>.</li>
    <li>Evaluasi <em>Just Culture</em>: mengapresiasi penghentian kerja (<em>Stop Work</em>) cepat teknisi serta pelaporan segera kepada pengawas gardu.</li>
    <li>Dampak pembelajaran: audit horizontal (<em>extent of condition</em>) terhadap 8 sel kubikel kembar menemukan 2 pin <em>interlock</em> lain mulai macet dan segera diperbaiki.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Studi kasus <em>near-miss</em> SIF-p membuktikan bahwa menyelidiki mengapa pekerja selamat melalui <em>barrier</em> yang bekerja sama pentingnya dengan menyelidiki kecelakaan aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan kotak khusus <code>Barrier That Held</code> dalam laporan untuk mencatat bahwa VDS kapasitif dan kepatuhan <em>Stop Work</em> berhasil memutus rantai menuju hubung singkat tiga fasa berenergi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal VDS aktif menghentikan penutupan <em>grounding switch</em> tepat 2 detik sebelum kontak, memicu inspeksi 8 kubikel sejenis di gardu induk; 2 pin aus ditemukan dan diganti dalam 48 jam. Latihan pembaca: susun satu baris <em>Barrier Analysis</em> untuk pin <em>interlock</em> mekanis yang aus dan satu rekomendasi rekayasa agar tidak bergantung pada kewaspadaan visual semata.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur rinci pengujian tegangan menengah atau spesifikasi isolasi sel kubikel pada buku instalasi dan LOTO (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Mensintesis Bab 3, 8, 9, 16, dan 19 dalam contoh baru pencegahan proaktif yang berbeda dari studi kasus panel tegangan rendah sebelumnya. Sumber: [S2] [S3] [S12].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kejadian ini karena tidak timbul percikan maupun cedera sehingga pin <em>interlock</em> yang aus dibiarkan menunggu insiden hubung singkat nyata.</p>
  </details>

  <details>
  <summary><h3>D. Audit Kualitas dan Kematangan Program Investigasi Internal</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah sistem investigasi perusahaan sudah benar-benar berbasis sistem atau masih sekadar formalitas dokumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit kematangan 5 dimensi terhadap sampel 5–10 laporan investigasi tahun terakhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi 1 (Tepat waktu &amp; Preservasi): seberapa cepat TKP diamankan dan log digital diunduh sebelum hilang.</li>
    <li>Dimensi 2 (Kedalaman Kausal): persentase laporan yang melampaui 'human error' hingga Level 3–4 sistem manajemen.</li>
    <li>Dimensi 3 (Kualitas Bukti): kecukupan rujukan kode foto, data SOE, wawancara terpisah, dan catatan eliminasi hipotesis.</li>
    <li>Dimensi 4 (Kekuatan CAPA): proporsi rekomendasi di tingkat Eliminasi/Substitusi/Rekayasa dibanding sekadar sosialisasi SOP.</li>
    <li>Dimensi 5 (Penutupan &amp; Pembelajaran): tingkat penyelesaian tepat waktu dan keberadaan audit efektivitas 90 hari.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Audit kualitas investigasi adalah penilaian berkala atas mutu proses, kedalaman analisis, dan kekuatan tindakan perbaikan dari sampel laporan selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai setiap dimensi skala 1 (Reaktif/Formalitas) hingga 4 (Sistemik/Kelas Dunia); rata-rata $< 2{,}5$ menandakan perlunya pelatihan ulang fasilitator dan penajaman standar <em>peer review</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari audit 10 laporan lama: 7 dari 10 hanya berhenti pada 'pekerja kurang hati-hati' (Dimensi 2 = 1,5/4) dan 80% rekomendasi berupa 'training ulang' (Dimensi 4 = 1,6/4). Program perbaikan langsung diarahkan pada wajibnya <em>peer review</em> dan pelatihan <em>5-Why/Swiss Cheese</em>. Latihan: lakukan <em>scoring</em> mandiri pada 1 laporan fiktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi sistem manajemen mutu eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat kontrol mutu berkelanjutan atas seluruh isi Bab 1–19. Sumber: [S1] [S4] [S10].</p>
  <h4>Kesalahan umum</h4><p>Mengukur keberhasilan tim investigasi hanya dari kecepatan menyerahkan berkas tanpa menilai apakah akar masalahnya benar-benar terpecahkan.</p>
  </details>

  <details>
  <summary><h3>E. Peta Jalan Peningkatan Kapasitas Investigator Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rencana praktis 12 bulan untuk membangun ekosistem investigasi yang mandiri, terlatih, dan bebas rasa takut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang peta jalan pengembangan kompetensi, perangkat bantu (<em>go-bag</em>), dan latihan simulasi meja (<em>tabletop exercise</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isi tas siap pakai investigator listrik (<em>investigation go-bag</em>): pita perimeter, penggaris skala, kartu label <em>chain of custody</em>, senter, formulir wawancara &amp; log offset jam.</li>
    <li>Program pelatihan berjenjang: kesadaran pelaporan <em>near-miss</em> untuk seluruh pekerja, fasilitator RCA/5-Why untuk supervisor, dan forensik dasar/HFACS/FTA untuk tim inti.</li>
    <li>Latihan simulasi meja (<em>tabletop drill</em>) 2 kali setahun menggunakan skenario <em>near-miss</em> atau insiden industri global.</li>
    <li>Evaluasi tahunan kesiapan sistem, pembaruan templat laporan, dan penanaman budaya belajar dari kesalahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta jalan kapasitas investigasi adalah rencana terstruktur pengembangan sumber daya manusia, peralatan dokumentasi, dan rutinitas latihan guna menjamin respons profesional saat insiden benar-benar terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagilah peta jalan 12 bulan menjadi 4 kuartal: Q1 (Standarisasi formulir, <em>go-bag</em>, kebijakan <em>Just Culture</em>), Q2 (Pelatihan tim inti &amp; <em>peer review</em>), Q3 (Simulasi meja &amp; audit tengah tahun), Q4 (Analisis tren HFACS &amp; tinjauan manajemen).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menyiapkan 2 <em>investigation go-bag</em> di ruang gardu utama dan melaksanakan 2 simulasi meja setahun, waktu pengamanan TKP dan unduh log SOE dapat dipangkas dari 24 jam menjadi di bawah 2 jam. Latihan: susun daftar isi <em>go-bag</em> dan jadwal pelatihan 12 bulan untuk fasilitas Anda.</p>
  <h4>Batas Cakupan</h4><p>Penutup peta jalan teknis buku; implementasi regulasi K3 spesifik negara dibahas pada rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri rangkaian pembelajaran 20 bab dari teori sistem menuju kesiapan organisasi nyata. Sumber: [S1] [S3] [S8] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menunggu sampai terjadi kecelakaan fatal baru mulai membeli kamera skala, menyusun formulir serah terima, dan menunjuk tim investigasi.</p>
  </details>

</details>

<h2>Daftar Pustaka &amp; Sumber Primer</h2>
<ul>
  <li><strong>[S1]</strong> International Labour Organization (ILO), Investigation of Occupational Accidents and Diseases: A Practical Guide for Labour Inspectors, Geneva: ILO, 2015, ISBN 978-92-2-129419-1 (print) / 978-92-2-129420-7 (web PDF), https://www.ilo.org/publications/investigation-occupational-accidents-and-diseases</li>
  <li><strong>[S2]</strong> International Labour Organization (ILO), Reporting, Recording, and Notification of Occupational Accidents and Diseases: A Brief Guide for Employers and Managers, Geneva: ILO, September 2025 (merujuk ILO Code of Practice 1996), https://www.ilo.org/sites/default/files/2025-09/EN_Employers_Guide_web_0.pdf</li>
  <li><strong>[S3]</strong> Occupational Safety and Health Administration (OSHA), Incident Investigations: A Guide for Employers, U.S. Department of Labor, December 2015, https://www.osha.gov/sites/default/files/IncInvGuide4Empl_Dec2015.pdf</li>
  <li><strong>[S4]</strong> OSHA &amp; EPA, FactSheet: The Importance of Root Cause Analysis During Incident Investigation, OSHA 3895, https://www.osha.gov/sites/default/files/publications/OSHA3895.pdf</li>
  <li><strong>[S5]</strong> OSHA, 29 CFR 1904.7 — General Recording Criteria (OSHA 300 Log), U.S. Department of Labor, https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904.7</li>
  <li><strong>[S6]</strong> OSHA, 29 CFR 1904.39 — Reporting Fatalities, Hospitalizations, Amputations, and Losses of an Eye, U.S. Department of Labor, https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904.39</li>
  <li><strong>[S7]</strong> National Fire Protection Association (NFPA), NFPA 921: Guide for Fire and Explosion Investigations, 2024 Edition (termasuk TIA 24-1/2/3), Quincy, MA: NFPA, https://www.nfpa.org/codes-and-standards/nfpa-921-standard-development/921</li>
  <li><strong>[S8]</strong> National Fire Protection Association (NFPA), NFPA 70E: Standard for Electrical Safety in the Workplace, 2024 Edition, Quincy, MA: NFPA, efektif 13 Mei 2023, https://www.nfpa.org/</li>
  <li><strong>[S9]</strong> CDC / National Institute for Occupational Safety and Health (NIOSH), Hierarchy of Controls (publikasi awal 2015/2016, DHHS Pub. No. 2017-112; pembaruan halaman resmi 28 Oktober 2026), https://www.cdc.gov/niosh/hierarchy-of-controls/about/index.html</li>
  <li><strong>[S10]</strong> ISO 45001:2018 — Occupational Health and Safety Management Systems: Clause 10.2 (Incident, Nonconformity and Corrective Action), Clause 8.1.2 (Hierarchy of Controls), Clause 8.1.3 (Management of Change), https://www.iso.org/standard/63787.html</li>
  <li><strong>[S11]</strong> Shappell, S. A., &amp; Wiegmann, D. A. (2000), The Human Factors Analysis and Classification System—HFACS, DOT/FAA/AM-00/7, Federal Aviation Administration, Civil Aeromedical Institute, https://commons.erau.edu/publication/737/</li>
  <li><strong>[S12]</strong> Bird, F. E. (1969) &amp; Heinrich, H. W. (1931), Accident Ratio Triangle / Safety Pyramid (1:10:30:600 dan 1:29:300), serta James Reason (1990), Swiss Cheese Model of Accident Causation — dirangkum melalui HFACS Framework (https://www.hfacs.com/hfacs-framework.html) dan LeanSuite Safety Pyramid Guide (https://www.theleansuite.com/learn/safety-pyramid)</li>
</ul>
