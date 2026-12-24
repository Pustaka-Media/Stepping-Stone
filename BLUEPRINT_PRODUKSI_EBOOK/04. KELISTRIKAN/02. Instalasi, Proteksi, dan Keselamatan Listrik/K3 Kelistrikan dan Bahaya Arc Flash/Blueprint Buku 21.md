<h1>Investigasi Kecelakaan Listrik: Root Cause Analysis</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Metode 5-Why dan diagram fishbone (Ishikawa 6M); analisis penghalang (barrier analysis) dan analisis perubahan (change analysis); kondisi tidak aman (unsafe condition); faktor manusia (human factor), Model Swiss Cheese, dan kerangka HFACS; bias kognitif investigator; pelaporan hampir celaka (near-miss reporting) dan piramida keselamatan; indikator kinerja keselamatan listrik (TRIR, DART, LTIR, LTIFR, Severity Rate); standar ILO dan OSHA; integrasi ISO 45001:2018 Klausul 10.2; serta penyusunan laporan investigasi dan tindakan korektif (CAPA). TIDAK membahas regulasi K3 Indonesia (dibahas di Bidang 02 TEKNIK MESIN, rumpun K3 dan Ergonomi Industri). Tidak mengulang patofisiologi sengatan listrik dan luka bakar (Buku 16), perhitungan energi insiden arc flash NFPA 70E/IEEE 1584 (Buku 17), spesifikasi APD listrik (Buku 18), prosedur 7 langkah LOTO (Buku 19), maupun izin kerja bertegangan/hot work permit (Buku 20).</p>

<details>
<summary><h2>Bab 1: Fondasi dan Ruang Lingkup Investigasi Kecelakaan Listrik</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memetakan tujuan preventif investigasi insiden listrik, membedakan gejala dari akar penyebab, serta mengunci batas cakupan buku terhadap topik tetangga dan regulasi nasional.</p>

  <details>
  <summary><h3>A. Tujuan Preventif Investigasi: Pencarian Fakta bukan Pencarian Kesalahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan prinsip bahwa investigasi insiden listrik bertujuan mencegah pengulangan kegagalan sistem, bukan menjatuhkan sanksi disiplin kepada teknisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pendekatan fact-finding terhadap fault-finding dalam laporan teknik</li>
    <li>Hubungan kepercayaan pelapor terhadap kelengkapan data kronologi di lapangan</li>
    <li>Dampak budaya menghukum terhadap penyembunyian kerusakan peralatan listrik</li>
    <li>Empat keluaran wajib investigasi: kronologi, faktor kausal, akar penyebab, tindakan korektif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencarian fakta (fact-finding) adalah pengumpulan bukti objektif untuk menguji hipotesis kegagalan sistemik; pencarian kesalahan (fault-finding) adalah atribusi niat atau kelalaian pribadi yang menghentikan analisis sebelum faktor organisasi terungkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penetapan mandat tim: (1) terbitkan surat tugas yang menegaskan kekebalan pelaporan faktual awal, (2) pisahkan tim investigasi teknis dari komite disiplin HR, (3) ukur kelengkapan bukti melalui rasio pernyataan terverifikasi terhadap bukti fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dari 12 catatan wawancara teknisi hanya 3 yang didukung log SCADA atau foto panel, indeks verifikasi = 3/12 = 25 persen; tim wajib menunda kesimpulan akar penyebab sampai bukti fisik dan saksi tambahan dikumpulkan hingga minimal 75 persen terverifikasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sanksi hukum ketenagakerjaan maupun regulasi K3 Indonesia yang berada di Bidang 02 Teknik Mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi etis dan metodologis bagi wawancara saksi (Bab 5) serta budaya pelaporan near-miss (Bab 14). Sumber: OSHA Incident Investigations: A Guide for Employers (2015), Step 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kesimpulan 'operator lalai' dengan akar penyebab sehingga modifikasi teknis pada panel tidak pernah dilakukan.</p>

  </details>

  <details>
  <summary><h3>B. Klasifikasi Insiden Listrik: Fatalitas, Cedera, Kerusakan Aset, dan Hampir Celaka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan peristiwa kelistrikan menurut tingkat keparahan aktual dan potensi keparahan agar alokasi sumber daya investigasi proporsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi cedera berat, perawatan medis di luar P3K, dan hari kerja hilang</li>
    <li>Pembedaan kerusakan properti (arcing pada switchgear tanpa korban) dari insiden cedera</li>
    <li>Konsep potensi cedera fatal (Serious Injury and Fatality / SIF potential)</li>
    <li>Ambang pemicu investigasi penuh lintas departemen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi keparahan membedakan konsekuensi aktual (A) dari konsekuensi potensial (P); insiden listrik berpotensi SIF adalah kejadian yang jika parameter jarak atau waktu bergeser sedikit saja berpeluang menyebabkan kematian atau cacat permanen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks penentuan tingkat tim: (1) fatalitas atau rawat inap -&gt; tim penuh lintas disiplin dalam 24 jam, (2) kerusakan aset &gt;= USD 10.000 atau SIF potensial -&gt; investigasi RCA formal, (3) cedera P3K non-SIF -&gt; investigasi ringkas 5-Why oleh penyelia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terjadi loncatan busur di kubikel 20 kV saat pintu tertutup sehingga tidak ada korban luka (A = nol), tetapi energi pelepasan merusak pintu panel; karena P = fatalitas bila pintu terbuka, kasus diklasifikasikan SIF potensial dan wajib diaudit penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan patofisiologi luka bakar listrik atau aritmia jantung yang dibahas di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan pemicu pelaporan eksternal ke otoritas ILO (Bab 16) dan OSHA (Bab 17). Sumber: ILO Code of Practice Recording and Notification of Occupational Accidents and Diseases (1996), Klausul 1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan prioritas investigasi kerusakan trafo atau panel hanya karena tidak ada pekerja yang terluka saat kejadian.</p>

  </details>

  <details>
  <summary><h3>C. Batas Cakupan Terhadap Buku Tetangga pada Rumpun K3 Kelistrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga fokus naskah pada metodologi investigasi dan RCA agar tidak mengulang perhitungan desain, energi busur, atau SOP isolasi yang sudah dibahas buku lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan jelas dari Buku 16 (efek fisiologis sengatan dan luka bakar)</li>
    <li>Pemisahan jelas dari Buku 17 (perhitungan energi insiden NFPA 70E dan IEEE 1584)</li>
    <li>Pemisahan jelas dari Buku 18, 19, dan 20 (APD, prosedur 7 langkah LOTO, hot work permit)</li>
    <li>Rujukan silang ringkas ke Bidang 02 untuk regulasi K3 nasional Indonesia</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan adalah garis potong tematik yang menentukan besaran mana yang dihitung di buku ini (metrik investigasi, rantai kausal, rasio pelaporan) dan besaran mana yang cukup dirujuk sebagai masukan dari buku lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan audit cakupan sebelum menulis bab: (1) identifikasi apakah istilah merujuk pada proses investigasi atau desain proteksi, (2) jika berasal dari Buku 16-20 gunakan sebagai data masukan kronologi tanpa mengulang penurunan rumusnya, (3) catat rujukan silang eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam studi kasus tersengat 380 V, buku ini mencatat fakta 'LOTO langkah 4 tidak terlaksana' sebagai kegagalan penghalang administratif, tanpa mengulang daftar lengkap 7 langkah pemasangan gembok LOTO dari Buku 19.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memuat daftar kelas sarung tangan karet ASTM D120 maupun rumus boundary NFPA 70E.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh struktur Bab 2 hingga Bab 20 agar tetap fokus pada RCA kelistrikan. Sumber: Peta Rumpun K3 Kelistrikan dan Bahaya Arc Flash, Bidang 04.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan ulang tabel rating APD arc-rated 4 sampai 40 cal/cm2 dari Buku 18 sehingga menimbulkan tumpang tindih isi.</p>

  </details>

  <details>
  <summary><h3>D. Komposisi dan Kompetensi Tim Investigasi Kecelakaan Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang struktur tim investigasi yang memadukan keahlian kelistrikan, K3, operasi lapangan, serta metodologi RCA yang independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran ketua tim (fasilitator RCA independen dari lini operasi)</li>
    <li>Peran insinyur listrik ahli (interpretasi SLD, relay setting, koordinasi proteksi)</li>
    <li>Peran perwakilan pekerja dan operator lapangan sesuai rekomendasi ILO</li>
    <li>Aturan pencegahan konflik kepentingan bagi pemilik proses</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Independensi tim diukur dari ketiadaan wewenang komando langsung antara ketua tim dan unit tempat kecelakaan terjadi; keterlibatan perwakilan pekerja menjamin fakta operasional nyata tersampaikan tanpa tekanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap pembentukan tim (SLA maksimal 12 jam): (1) tetapkan 1 fasilitator RCA, 1 spesialis listrik, 1 praktisi K3, 1 perwakilan pekerja; (2) verifikasi tidak ada anggota yang menjadi pelaku langsung; (3) dokumentasikan jadwal pembebasan tugas rutin selama investigasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik memiliki 180 pekerja shift; pasca trip hubung singkat panel MDP 400 V yang melukai teknisi, manajemen menunjuk kepala pemeliharaan panel sebagai ketua tim. Hal ini melanggar independensi karena ia menyetujui SOP kerja tersebut; ketua wajib diganti manajer mutu atau K3 korporat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi kompetensi tenaga teknik nasional yang berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan tim untuk mengamankan TKP (Bab 3) dan mewawancarai saksi (Bab 5). Sumber: ILO Code of Practice (1996), Klausul 1.1 &amp; hak partisipasi perwakilan pekerja.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan seluruh investigasi kepada satu teknisi tanpa perspektif manajemen maupun perwakilan pekerja.</p>

  </details>

  <details>
  <summary><h3>E. Siklus Hidup Investigasi Empat Tahap Standar OSHA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan kerangka kerja operasional empat tahap investigasi agar alur kerja tim terukur dari menit pertama hingga penutupan tindakan korektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: Pengamanan dan pendokumentasian tempat kejadian perkara</li>
    <li>Tahap 2: Pengumpulan informasi melalui wawancara dan tinjauan dokumen</li>
    <li>Tahap 3: Penentuan penyebab langsung, faktor kontributor, dan akar penyebab</li>
    <li>Tahap 4: Penetapan, pelaksanaan, dan verifikasi tindakan korektif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerangka empat tahap OSHA (2015) adalah siklus sekuensial berumpan balik di mana temuan baru pada Tahap 3 dapat memicu kembalinya tim ke Tahap 2 untuk verifikasi fakta tambahan sebelum Tahap 4 ditutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasi waktu target untuk insiden kelistrikan sedang: (1) Tahap 1 dalam 0 sampai 4 jam pertama, (2) Tahap 2 pada hari 1 hingga hari 3, (3) Tahap 3 pada hari 4 hingga hari 7, (4) draf laporan dan rencana CAPA Tahap 4 paling lambat hari 14.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus kegagalan isolasi kabel feeder 6,6 kV, tim selesai mendokumentasikan foto dalam 2 jam (Tahap 1), menyelesaikan 6 wawancara dan unduh log relay dalam 48 jam (Tahap 2), lalu saat 5-Why (Tahap 3) muncul keraguan soal kalibrasi relay sehingga tim kembali meminta sertifikat kalibrasi ke vendor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketentuan denda administratif OSHA yang diulas terpisah pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung urutan Bab 3 sampai Bab 19 di seluruh buku ini. Sumber: OSHA Incident Investigations: A Guide for Employers (2015), Langkah 1-4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke penulisan tindakan korektif pada hari pertama sebelum bukti fisik dan wawancara saksi dianalisis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Prinsip Dasar Root Cause Analysis (RCA) dalam Sistem Kelistrikan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas gejala, penyebab langsung, faktor kontributor, dan akar penyebab sistemik pada kegagalan instalasi listrik.</p>

  <details>
  <summary><h3>A. Hierarki Penyebab: Gejala, Penyebab Langsung, Faktor Kontributor, dan Akar Penyebab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun taksonomi kausal empat lapis agar tim tidak berhenti di permukaan ketika mengurai kecelakaan listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala sebagai manifestasi akhir (trip MCCB, percikan busur, terbakar)</li>
    <li>Penyebab langsung: pelepasan energi listrik atau kontak langsung</li>
    <li>Faktor kontributor: kondisi lingkungan, beban puncak, kelelahan teknisi</li>
    <li>Akar penyebab: cacat proses manajemen, desain, pemeliharaan, atau pelatihan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar penyebab (root cause) adalah kegagalan sistemik paling mendasar yang apabila dihilangkan melalui perbaikan terkelola akan mencegah terulangnya kejadian serupa secara permanen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tiga syarat akar penyebab: (1) berada di dalam kendali organisasi, (2) dapat dirumuskan menjadi tindakan korektif spesifik dan terukur, (3) jika kondisi itu tidak ada, rantai kecelakaan pasti terputus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada terbakarnya terminasi busbar: gejala = asap dari panel MDP; penyebab langsung = resistansi kontak tinggi akibat baut kendur; faktor kontributor = getaran genset dan absennya inspeksi termografi; akar penyebab = tidak adanya prosedur pengencangan ulang torsi dan jadwal PM termografi dalam CMMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci metode diagram 5-Why atau Ishikawa yang dibahas penuh di Bab 7 dan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kriteria validasi hasil semua alat analisis kausal dari Bab 6 sampai Bab 12. Sumber: ISO 45001:2018 Klausul 10.2 &amp; OSHA Incident Investigations Guide (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut 'hubungan arus pendek' sebagai akar penyebab akhir tanpa menyelidiki mengapa isolasi rusak atau proteksi gagal.</p>

  </details>

  <details>
  <summary><h3>B. Konsep Multi-Kausalitas: Mengapa Kecelakaan Listrik Jarang Memiliki Satu Penyebab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan teori bahwa kecelakaan berat timbul dari pertemuan simultan beberapa kegagalan kecil, bukan satu titik kesalahan tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan majemuk peralatan dan manusia pada kecelakaan berenergi tinggi</li>
    <li>Representasi rantai AND (semua harus terjadi) versus OR (salah satu cukup)</li>
    <li>Mengapa solusi tunggal yang hanya menyasar satu faktor sering gagal</li>
    <li>Pemetaan semua jalur kausal paralel sebelum memilih prioritas CAPA</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip multi-kausalitas menyatakan peluang kejadian puncak P(T) pada dua penghalang independen dengan peluang gagal p1 dan p2 adalah P(T) = p1 * p2; kegagalan sistem organisasi menaikkan kedua nilai p secara bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan: (1) tulis kejadian puncak di sisi kanan, (2) daftar semua kondisi yang hadir secara simultan, (3) pisahkan mana yang mutlak diperlukan (gerbang AND) dan mana yang memperparah keparahan, (4) hitung penurunan risiko jika satu penghalang diperkuat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peluang prosedur LOTO tidak dijalankan p1 = 0,05 dan peluang detektor tegangan rusak p2 = 0,02, maka peluang kontak bertegangan P = 0,05 * 0,02 = 0,001 (1 dari 1000 pekerjaan). Mengganti detektor dengan tipe auto-test (p2 turun ke 0,001) memangkas risiko 20 kali lipat menjadi 0,00005.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan aljabar Boolean mendalam untuk Fault Tree Analysis pembangkit nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani logika gerbang kausal menuju diagram ECFC (Bab 6) dan Model Swiss Cheese (Bab 12). Sumber: James Reason, Managing the Risks of Organizational Accidents (1997).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa hasil investigasi menjadi satu kalimat akar penyebab tunggal dan mengabaikan kegagalan proteksi cadangan.</p>

  </details>

  <details>
  <summary><h3>C. Uji Keberadaan dan Uji Kecukupan dalam Logika Kausal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan dua pengujian logis formal pada setiap hubungan sebab-akibat agar kesimpulan RCA tahan uji audit teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji keberadaan (necessary condition): bila X dihapus apakah Y tetap terjadi</li>
    <li>Uji kecukupan (sufficient condition): apakah X saja cukup menimbulkan Y</li>
    <li>Mengeliminasi lompatan logika berbasis asumsi atau intuisi semata</li>
    <li>Pendokumentasian bukti pendukung pada setiap tautan kausal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kausalitas teruji apabila hipotesis memenuhi uji keberadaan ('tanpa A, tidak ada B') dan kombinasi seluruh cabang pada satu tingkat memenuhi uji kecukupan ('jika A1 dan A2 ada, B pasti terjadi').</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format verifikasi per tautan: (1) tulis klaim 'A menyebabkan B', (2) tanyakan 'seandainya A tidak terjadi, apakah B tetap muncul?', (3) catat bukti fisik atau rekaman yang memvalidasi jawaban, (4) jika tidak ada bukti, tandai sebagai hipotesis terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaim 'hujan deras menyebabkan panel indoor trip' gagal uji kecukupan karena panel indoor terlindung atap; uji lanjutan menemukan atap bocor tepat di atas tray kabel dan sealing gland IP54 rusak sehingga air menetes ke terminal kontrol.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji statistik hipotesis ganda (p-value) untuk penelitian epidemiologi.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk memeriksa ketajaman tiap anak panah pada 5-Why (Bab 7) dan ECFC (Bab 6). Sumber: OSHA Incident Investigations Guide (2015), Step 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima korelasi waktu sederhana ('terjadi tepat setelah hujan') sebagai bukti sebab-akibat tanpa uji fisik jalur kegagalan.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan Metode RCA Berdasarkan Kompleksitas Insiden Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan panduan praktis kapan cukup memakai 5-Why, kapan butuh Fishbone 6M, dan kapan wajib menerapkan Barrier Analysis atau HFACS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria kompleksitas berdasarkan jumlah energi, peralatan, dan faktor manusia</li>
    <li>Matriks kesesuaian: 5-Why untuk kasus linier sederhana</li>
    <li>Fishbone 6M untuk pemetaan penyebab majemuk lintas departemen</li>
    <li>Kombinasi ECFC + Barrier Analysis + HFACS untuk kecelakaan fatal atau SIF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan alat RCA ditentukan oleh derajat percabangan kausal (N) dan potensi keparahan (S); penggunaan metode terlalu sederhana pada insiden kompleks menghasilkan titik buta sistemik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan seleksi alat: (1) N &lt;= 2 jalur dan non-SIF -&gt; 5-Why tunggal, (2) N = 3 sampai 6 faktor lintas fungsi -&gt; Fishbone 6M + 5-Why, (3) fatalitas, arc flash berat, atau multi-kegagalan proteksi -&gt; ECFC + Barrier Analysis + HFACS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kejadian trip MCCB pompa air karena terminal berdebu dapat diselesaikan dengan 5-Why dalam 1 jam; sebaliknya, tersengatnya kontraktor saat pemeliharaan switchgear 20 kV lintas shift melibatkan 4 faktor (desain interlock, izin kerja, supervisi, dan kelelahan) sehingga wajib memakai ECFC dan HFACS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menjelaskan langkah detail masing-masing metode karena diuraikan khusus di Bab 7, 8, 9, dan 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan pembaca dalam menavigasi seluruh alat investigasi pada buku ini. Sumber: Rework / PQM RCA Framework Guide (2025/2026) &amp; ISO 45001:2018.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai 5-Why linier tunggal untuk kecelakaan fatal listrik sehingga dimensi organisasi dan pengawasan terlewat seluruhnya.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria Berhenti (Stopping Rule) dalam Penelusuran Akar Penyebab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas berhenti yang objektif agar analisis tidak berhenti terlalu dangkal maupun melenceng terlalu jauh ke luar kendali organisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya berhenti di tingkat gejala atau kesalahan operator tingkat 1</li>
    <li>Bahaya over-escalation menuju faktor ekonomi makro di luar kendali</li>
    <li>Pengujian titik berhenti menggunakan kendali anggaran dan wewenang perusahaan</li>
    <li>Keseimbangan kedalaman 3 sampai 5 tingkat untuk kebanyakan kasus teknis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik berhenti optimal dicapai pada simpul penyebab paling dalam yang masih memenuhi tiga syarat: berada dalam wewenang manajemen situs, memiliki bukti terverifikasi, dan dapat ditutup dengan kontrol permanen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist stopping rule: (1) apakah masalahnya bisa diperbaiki tanpa mengubah undang-undang nasional?, (2) apakah ada pemilik tindakan jelas di perusahaan?, (3) apakah perbaikan memutus terulangnya kelas kegagalan serupa di panel lain?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kegagalan relai diferensial trafo akibat setting keliru, berhenti di 'engineer salah ketik angka' terlalu dangkal, sedangkan terus bertanya hingga 'kurikulum universitas kurang' sudah di luar kendali situs; titik berhenti optimal adalah 'ketiadaan prosedur double-check peer review dan simulasi injeksi sekunder sebelum energisasi'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan publik atau legislasi energi nasional.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah perdebatan tak berujung saat lokakarya 5-Why (Bab 7) dan penetapan CAPA (Bab 19). Sumber: OSHA Incident Investigations Guide (2015), Step 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan analisis begitu muncul nama departemen lain atau vendor eksternal tanpa menelusuri celah kontrol penerimaan internal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Tanggapan Darurat, Pengamanan TKP, dan Pelestarian Bukti Fisik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengatur tindakan menit-menit pertama sesudah kecelakaan listrik: memastikan area aman dari energi tersisa, memasang barikade TKP, dan menjaga rantai bukti fisik.</p>

  <details>
  <summary><h3>A. Prioritas Keselamatan Penyelamat dan Verifikasi Energi Nol Sebelum Masuk TKP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin tidak ada korban susulan di kalangan tim penyelamat maupun investigator akibat kebocoran tegangan atau energi tersimpan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghentian darurat dan isolasi sumber utama dari lokasi aman</li>
    <li>Bahaya energi tersimpan pada bank kapasitor, UPS, dan induktansi kabel panjang</li>
    <li>Koordinasi dengan petugas medis sebelum memindahkan posisi peralatan non-vital</li>
    <li>Penetapan status TKP aman (site release) secara tertulis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelepasan TKP (site release) adalah otorisasi tertulis dari pengawas area atau penanggung jawab listrik yang menyatakan sumber primer, cadangan, dan energi tersimpan telah diamankan sehingga tim investigasi boleh masuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur masuk TKP: (1) pastikan korban sudah ditangani dan dievakuasi ke zona aman, (2) konfirmasi isolasi sumber utama dan UPS/genset dari titik aman di luar zona bahaya, (3) verifikasi nihil tegangan dengan alat ukur yang diuji sebelum dan sesudah pakai, (4) baru izinkan akses dokumentasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gardu dengan bank kapasitor 400 V sebesar 100 kvar, tegangan sisa dapat bertahan beberapa menit bila resistor pengosongan (bleeder resistor) putus; investigator wajib menunggu waktu pengosongan minimal 5 menit serta menguji tegangan DC/AC sebelum membuka sekat untuk memotret jejak arcing.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang SOP rinci 7 langkah LOTO atau tipe APD arc-rated (lihat Buku 18 dan Buku 19).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat mutlak sebelum pengumpulan bukti teknis di Bab 4. Sumber: ISO 45001:2018 Klausul 10.2 &amp; OSHA Incident Investigations Guide (2015), Step 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasuki ruang panel yang masih berasap atau berbau ozon tanpa verifikasi tidak adanya sumber umpan balik dari genset atau PV.</p>

  </details>

  <details>
  <summary><h3>B. Isolasi Fisik TKP: Barikade, Pembekuan Pengaturan, dan Pencegahan Pembersihan Dini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah perubahan, pembuangan komponen hangus, atau reset sakelar secara tidak sengaja sebelum tim investigasi mendokumentasikan kondisi asli.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan pita pembatas dan penempatan penjaga akses TKP</li>
    <li>Larangan membersihkan jelaga, pecahan plastik, atau menyapu serpihan tembaga</li>
    <li>Pembekuan posisi tuas breaker, selektor mode Auto/Manual, dan indikator trip</li>
    <li>Pencatatan siapa saja yang sempat menyentuh sakelar saat evakuasi korban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembekuan TKP (scene preservation) adalah pemeliharaan kondisi fisik persis sesaat setelah insiden termasuk posisi tuas, tombol, perkakas yang tergeletak, dan serpihan material sampai seluruh dokumentasi visual rampung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembekuan: (1) tarik barikade radius aman minimal mencakup ruang panel dan akses pintu, (2) pasang label 'JANGAN DIOPERASIKAN - AREA INVESTIGASI', (3) catat setiap intervensi darurat (siapa mematikan breaker apa dan pukul berapa), (4) simpan kunci akses pada satu penanggung jawab.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang supervisor bermaksud membantu dengan membuang sarung tangan berlubang dan mereset relai proteksi yang trip; akibatnya kode jenis gangguan (phase fault vs earth fault) dan jejak masuknya arus hilang. Prosedur pembekuan mewajibkan perekaman foto layar relai terlebih dahulu sebelum tombol reset disentuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata cara penyitaan kepolisian pada kasus kriminal.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi keutuhan data fisik yang akan direkonstruksi pada kronologi Bab 6. Sumber: OSHA Incident Investigations Guide (2015), Step 1 &amp; Appendix B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan tim pembersihan merapikan ruang panel segera setelah korban dibawa ke rumah sakit demi mengejar waktu produksi.</p>

  </details>

  <details>
  <summary><h3>C. Teknik Fotografi dan Perekaman Video Forensik Panel Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun standar pengambilan foto berjenjang dari sudut lebar hingga makro agar setiap kerusakan termal dan jejak busur dapat dianalisis ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan tiga lapis foto: sudut lebar (konteks), menengah (panel), makro (titik gagal)</li>
    <li>Penggunaan penggaris skala dan label kode foto pada objek kerusakan</li>
    <li>Perekaman nomor seri, pelat nama, serta posisi dial setting MCCB/relay</li>
    <li>Pencadangan metadata waktu dan penyusunan log indeks foto</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi visual berjenjang menempatkan setiap foto makro pada posisi relatifnya terhadap orientasi panel secara keseluruhan sehingga pembaca laporan tidak kehilangan konteks spasial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemotretan: (1) mulai dengan foto pintu masuk dan pencahayaan ruang (360 derajat), (2) potret tampak depan panel terbuka penuh dengan garis skala vertikal-horizontal, (3) ambil foto makro tegak lurus pada titik hangus, baut kendur, atau ujung kabel putus, (4) rekam video pelan dari kiri ke kanan tanpa narasi spekulatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk panel SDP 380 V dengan 12 feeder, minimal ambil 4 foto konteks ruang, 2 foto keseluruhan interior panel, 12 foto close-up posisi tuas MCCB (ON/OFF/TRIP), dan 6 foto makro bertanda skala pada busbar L2 yang meleleh agar dimensi kawah pelelehan dapat diukur kembali di meja rapat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis metalurgi mikroskop elektron (SEM) atas kawah lelehan tembaga.</p>

  <h4>Keterkaitan</h4>
  <p>Memasok bukti visual akurat untuk analisis kondisi tidak aman (Bab 10) dan laporan akhir (Bab 19). Sumber: OSHA Incident Investigations Guide (2015), Appendix C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil foto makro busbar terbakar tanpa skala ukuran dan tanpa foto panel utuh sehingga fasa L1, L2, atau L3 tidak dapat diidentifikasi.</p>

  </details>

  <details>
  <summary><h3>D. Sketsa TKP Berskala dan Pemetaan Posisi Korban serta Perkakas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat denah spasial sederhana dengan pengukuran pita meter untuk mencatat posisi relatif korban, panel, pintu keluar, dan perkakas kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen wajib sketsa: judul, tanggal/jam, arah orientasi, legenda, dan skala</li>
    <li>Pengukuran koordinat dua titik referensi tetap (triangulasi dinding/tiang)</li>
    <li>Pemetaan lokasi perkakas tangan, tangga, multimeter, dan APD yang ditemukan</li>
    <li>Penandaan jalur evakuasi dan hambatan lantai di sekitar panel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Triangulasi adalah penentuan posisi suatu objek pada denah dengan mengukur jarak lurusnya terhadap dua titik referensi bangunan permanen (misalnya sudut dinding atau kolom baja).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sketsa: (1) gambar garis luar ruang panel dan arah bukaan pintu, (2) beri nomor tiap objek bukti (P1 = panel, T1 = obeng, M1 = multimeter), (3) ukur jarak tegak lurus tiap objek ke dua dinding tetap dalam satuan sentimeter, (4) tulis nama penggambar dan jam pengukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Obeng tak berisolasi (T1) ditemukan berjarak 120 cm dari dinding utara dan 85 cm dari dinding timur, tepat 40 cm di depan kompartemen feeder 3; dari denah ini terlihat bahwa panjang ganggang obeng melampaui jarak bebas bukaan pintu panel 75 cm saat teknisi berlutut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemindaian 3D LiDAR atau fotogrametri berbiaya tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung rekonstruksi sudut pandang dan jangkauan tubuh pada faktor manusia (Bab 11). Sumber: OSHA Incident Investigations Guide (2015), Appendix D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar sketsa bebas tanpa satuan jarak atau tanpa menandai arah bukaan pintu panel sehingga estimasi jarak kerja meleset.</p>

  </details>

  <details>
  <summary><h3>E. Rantai Pengamanan Barang Bukti (Chain of Custody) Komponen Rusak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pencatatan serah terima yang tak terputus untuk setiap komponen listrik yang diambil dari TKP guna pengujian laboratorium atau inspeksi vendor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulir log bukti: nomor tag, deskripsi, foto kondisi awal, pengambil, waktu</li>
    <li>Pengemasan anti-kontaminasi dan penyimpanan bersegel dengan tanda tangan</li>
    <li>Aturan pengujian destruktif: wajib izin tertulis dan dokumentasi sebelum uji</li>
    <li>Pelestarian keabsahan bukti bila berlanjut ke klaim asuransi atau audit eksternal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai pengamanan (chain of custody) adalah jejak tulis kronologis yang mencatat identitas setiap orang yang memegang, memindahkan, menyimpan, atau menguji suatu barang bukti fisik dari TKP hingga selesai dianalisis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemindahan: (1) beri label tahan air bertanda kode unik pada objek (misal BKT-21-01), (2) masukkan multimeter atau fuse putus ke kantong tersegel bernomor, (3) catat nama penyerah, penerima, tanggal, jam, dan tujuan setiap serah terima, (4) simpan di lemari terkunci.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah MCCB 250 A yang gagal memutus saat hubung singkat dikirim ke laboratorium pabrikan untuk dibongkar. Tanpa log serah terima dan foto segel pabrik yang masih utuh sebelum dibuka, hasil temuan vendor rawan disengketakan oleh pihak asuransi atau manajemen aset.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan ketentuan hukum acara pembuktian pidana di pengadilan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga integritas bukti fisik hingga penyusunan berkas laporan investigasi (Bab 19). Sumber: OSHA Incident Investigations Guide (2015), Step 1 &amp; ASTM E860 (prinsip pelestarian bukti teknis).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim komponen rusak ke vendor melalui kurir biasa tanpa foto kondisi awal dan tanpa formulir serah terima tertanda tangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pengumpulan Bukti Teknis, Log Sistem, dan Data Elektrikal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara mengekstrak bukti digital dan rekaman pemeliharaan yang bersifat objektif guna melengkapi observasi fisik TKP.</p>

  <details>
  <summary><h3>A. Pengunduhan Rekaman SCADA, Relai Proteksi, dan Disturbance Recorder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan data urutan kejadian (Sequence of Events / SOE) dan gelombang arus-tegangan dari perangkat cerdas sebelum memori tertimpa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi perangkat penyimpan log: DFR, IED relai, power meter, UPS log</li>
    <li>Prioritas penyelamatan memori FIFO (First-In First-Out) agar tidak tertimpa</li>
    <li>Ekspor format terbuka (COMTRADE, CSV) beserta catatan zona waktu perangkat</li>
    <li>Pengecekan selisih jam (clock drift) antar-perangkat pemantauan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan jam (clock drift) adalah selisih waktu antara jam internal dua IED atau SCADA terhadap waktu referensi (NTP/GPS); selisih beberapa detik saja dapat membalik urutan sebab dan akibat pada rekaman SOE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan akuisisi data: (1) catat jam lokal perangkat dan bandingkan dengan jam standar saat itu juga untuk menghitung offset, (2) unduh file SOE dan oscillography sebelum dilakukan reset atau uji coba ulang, (3) buat salinan read-only ber-hash SHA-256, (4) normalisasi seluruh timestamp ke satu garis waktu acuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Relai feeder mencatat 'Overcurrent Trip' pukul 14:02:18,450 sementara SCADA mencatat 'Breaker Open' pukul 14:02:12,100. Pemeriksaan offset menunjukkan jam SCADA tertinggal 6,5 detik terhadap NTP, sehingga setelah dikoreksi urutan benar adalah trip relai pukul 14:02:18,450 lalu breaker membuka 0,15 detik kemudian (14:02:18,600).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi pemrograman protokol IEC 61850 atau Modbus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan baku utama rekonstruksi garis waktu presisi milidetik di Bab 6. Sumber: IEEE C37.111 (format COMTRADE) &amp; OSHA Incident Investigations Guide (2015), Step 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan timestamp mentah dari beberapa panel tanpa memeriksa sinkronisasi jam sehingga kesimpulan urutan trip terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi Diagram Satu Garis (SLD) As-Built versus Kondisi Lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah gambar teknik terakhir mencerminkan sambungan aktual di panel, modifikasi sementara, atau jumper darurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan langsung nomor feeder, rating breaker, dan label kabel pada SLD</li>
    <li>Deteksi sumber tegangan balik (backfeed) dari genset, UPS, atau solar PV</li>
    <li>Pengecekan modifikasi tanpa prosedur Management of Change (MOC)</li>
    <li>Pemetaan label panel yang pudar, tertukar, atau tidak terbaca</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi as-built adalah keadaan kabel, proteksi, dan jumper yang terpasang nyata di lapangan pada saat kejadian, yang sering menyimpang dari gambar as-designed atau gambar tender lama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit cepat SLD: (1) bawa salinan gambar revisi terbaru ke panel dengan penanda warna merah, (2) telusuri sumber pasokan masuk hingga beban secara visual, (3) lingkari setiap perbedaan rating, label, atau bypass, (4) dokumentasikan temuan penyimpangan sebagai faktor desain atau MOC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi memutus MCCB 'Panel Penerangan Lantai 2' sesuai SLD tahun 2018, namun tetap tersengat. Verifikasi lapangan membuktikan pada renovasi 2023 dua sirkuit stop kontak dihubungkan ke feeder Lantai 3 tanpa memperbarui SLD maupun memberi label baru di pintu panel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar penggambaran simbol IEC 60617 dari nol.</p>

  <h4>Keterkaitan</h4>
  <p>Mengungkap bahaya laten desain dan modifikasi tak terdokumentasi untuk Bab 10. Sumber: OSHA Incident Investigations Guide (2015), Step 2 &amp; ISO 45001:2018 Klausul 8.1.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gambar teknik lama yang tergantung di ruang kontrol selalu akurat tanpa verifikasi visual langsung.</p>

  </details>

  <details>
  <summary><h3>C. Audit Catatan Pemeliharaan, Termografi, dan Hasil Pengujian Sebelumnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri riwayat perawatan preventif untuk mengetahui apakah gejala penurunan kondisi peralatan sudah terdeteksi namun tidak ditindaklanjuti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Riwayat work order CMMS, backlog perawatan tertunda, dan penggantian suku cadang</li>
    <li>Laporan inspeksi termografi inframerah dan tren kenaikan suhu sambungan</li>
    <li>Catatan uji tahanan isolasi (IR), tahanan kontak, dan kalibrasi relai</li>
    <li>Identifikasi temuan audit lama yang statusnya masih terbuka saat kecelakaan terjadi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Backlog perawatan adalah akumulasi perintah kerja pemeliharaan preventif atau korektif yang melewati tenggat waktu penyelesaian; rasio backlog tinggi berkorelasi dengan meningkatnya kegagalan peralatan listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tinjauan riwayat: (1) tarik log pemeliharaan 24 bulan terakhir untuk aset terdampak, (2) kelompokkan pekerjaan berdasarkan status selesai tepat waktu, terlambat, atau dibatalkan, (3) cocokkan nilai anomali termografi atau IR terakhir dengan lokasi kerusakan aktual, (4) catat tanggal penundaan beserta alasannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga bulan sebelum busbar terbakar, laporan termografi mencatat beda suhu Delta-T sebesar 38 C pada sambungan fasa T (kategori kritis). Namun perintah kerja pengencangan ulang ditunda dua kali karena jadwal produksi padat, menunjukkan akar penyebab sistemik pada prioritas manajemen pemeliharaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail teknik pemakaian kamera termografi maupun nilai minimum IR per tegangan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung identifikasi faktor laten organisasi pada kerangka HFACS (Bab 12). Sumber: OSHA Incident Investigations Guide (2015), Step 2 (maintenance logs &amp; audits).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa dokumen izin kerja hari kejadian tanpa membuka riwayat kerusakan aset 1 hingga 2 tahun sebelumnya.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan Catatan Pelatihan, Otorisasi, dan Jadwal Kerja Kru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kompetensi teknis pekerja dengan risiko tugas serta mendeteksi pola kelelahan akibat jam kerja berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks otorisasi kerja listrik, tanggal pelatihan terakhir, dan uji praktik</li>
    <li>Log jam kerja 14 hari terakhir termasuk lembur dan pergantian shift malam</li>
    <li>Ketersediaan instruksi kerja (SOP/JSA) di lokasi pada saat tugas berlangsung</li>
    <li>Rekam jejak supervisi langsung bagi teknisi baru atau kontraktor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio jam lembur 14 hari dihitung dari total jam kerja aktual dikurangi jam reguler dibagi jam reguler dikali 100 persen; akumulasi kelelahan shift malam menurunkan kewaspadaan saat memverifikasi isolasi listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi dokumen kru: (1) cocokkan nama pekerja pada izin kerja dengan daftar personel berwenang, (2) hitung total jam kerja dalam 7 hari dan 14 hari sebelum kejadian, (3) periksa apakah teknisi menjalani dua shift berturut-turut, (4) bandingkan tugas nyata dengan cakupan kompetensi sertifikat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi yang salah mengoperasikan sakelar tercatat bekerja 68 jam dalam 7 hari sebelum kecelakaan (jam reguler 40 jam, rasio lembur = (68-40)/40 = 70 persen) dan baru masuk shift malam pertama sesudah jeda 8 jam. Data ini menjadi bukti objektif faktor kondisi prasyarat kelelahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peraturan pembatasan lembur nasional di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti pendukung utama analisis human factor (Bab 11) dan HFACS tingkat 2 (Bab 12). Sumber: OSHA Incident Investigations Guide (2015), Step 2 &amp; Appendix E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat 'kurang pelatihan' hanya karena terjadi kecelakaan tanpa memeriksa apakah materi pelatihan benar-benar mencakup skenario terkait.</p>

  </details>

  <details>
  <summary><h3>E. Rekonsiliasi Lingkungan Fisik: Suhu, Kelembapan, Pencahayaan, dan Kontaminan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat parameter lingkungan eksternal yang dapat menurunkan kekuatan isolasi, mengganggu pembacaan alat ukur, atau memicu kesalahan operasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data suhu ruang panel, kelembapan relatif, dan potensi kondensasi titik embun</li>
    <li>Pengukuran tingkat pencahayaan (lux) di muka panel tempat label dibaca</li>
    <li>Keberadaan debu konduktif, kabut uap korosif, atau rembesan air hujan</li>
    <li>Tingkat kebisingan sekitar yang menghambat komunikasi radio atau instruksi lisan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontaminasi dan kelembapan menurunkan resistansi permukaan isolator (creepage tracking), sementara pencahayaan rendah meningkatkan risiko teknisi salah membaca label feeder yang mirip.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa lingkungan TKP: (1) ukur suhu dan RH ruang panel menggunakan thermohygrometer terkalibrasi, (2) hitung perkiraan titik embun untuk memeriksa risiko kondensasi, (3) ukur iluminasi vertikal di muka label breaker pada kondisi lampu kerja saat kejadian, (4) foto bukti debu logam, air, atau sarang hama di dalam panel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruang pompa bawah tanah dengan suhu 29 C dan RH 88 persen, titik embun mendekati 26,8 C; ketika panel dimatikan pada malam hari dan suhu dinding logam turun di bawah 26,8 C, embun terbentuk di busbar dan memicu loncatan permukaan saat energisasi pagi hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan tabel lengkap jarak rambat per tingkat polusi (lihat Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bukti faktor lingkungan fisik untuk analisis kondisi tidak aman (Bab 10). Sumber: OSHA Incident Investigations Guide (2015), Appendix E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pengukuran pencahayaan atau kelembapan dengan alasan kejadian berlangsung di dalam gedung ber-AC.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik Wawancara Saksi dan Korban Berbasis Pencarian Fakta</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu cara mewawancarai korban, rekan kerja, dan pengawas secara empatik dan terstruktur agar keterangan yang diperoleh akurat dan bebas tekanan.</p>

  <details>
  <summary><h3>A. Persiapan Wawancara, Waktu Optimal, dan Privasi Saksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur logistik wawancara agar saksi merasa aman, ingatan belum memudar, dan bebas dari saling memengaruhi antar-rekan kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelaksanaan wawancara sedini mungkin sesudah kondisi medis dan emosi stabil</li>
    <li>Pemisahan lokasi wawancara agar saksi tidak menyamakan cerita</li>
    <li>Hak pendamping perwakilan pekerja sesuai pedoman OSHA dan ILO</li>
    <li>Pernyataan pembuka mengenai tujuan pencarian fakta dan kerahasiaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wawancara individual terpisah adalah sesi tanya jawab satu lawan satu (atau didampingi perwakilan pekerja) di ruang tenang untuk mencegah konformitas ingatan (memory conformity) antar-saksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan persiapan: (1) susun prioritas saksi dimulai dari saksi mata langsung lalu pengawas dan pendukung, (2) siapkan daftar poin terbuka dan salinan SLD sebagai alat bantu visual, (3) jelaskan secara eksplisit bahwa sesi bertujuan mencegah pengulangan kecelakaan, (4) minta izin tertulis sebelum merekam audio.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam insiden arc flash dengan 3 teknisi di satu ruang, tim menunda wawancara 5 hari hingga ketiga teknisi sempat berdiskusi di grup pesan. Akibatnya seluruh keterangan menjadi seragam dan detail perbedaan kecil (siapa membuka baut pengunci pertama) hilang; wawancara terpisah pada hari ke-1 mencegah pencemaran ingatan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik interogasi hukum pidana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keaslian informasi manusia sebelum dimasukkan ke diagram kronologi (Bab 6). Sumber: OSHA Incident Investigations Guide (2015), Step 2 (interviews).</p>

  <h4>Kesalahan umum</h4>
  <p>Mewawancarai tiga saksi secara bersamaan di satu meja rapat sehingga bawahan enggan mengungkapkan tekanan target dari atasannya.</p>

  </details>

  <details>
  <summary><h3>B. Struktur Pertanyaan Terbuka versus Pertanyaan Mengarahkan (Leading Questions)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pewawancara menggunakan pertanyaan terbuka agar saksi menceritakan pengalaman aslinya tanpa diarahkan ke hipotesis tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pertanyaan terbuka (apa, bagaimana, ceritakan) vs tertutup (ya/tidak)</li>
    <li>Bahaya leading questions yang menanamkan asumsi salah pada ingatan saksi</li>
    <li>Teknik mendengarkan aktif tanpa memotong narasi awal saksi</li>
    <li>Pertanyaan klarifikasi berfokus pada urutan indrawi (dilihat, didengar, tercium)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan mengarahkan (leading question) adalah pertanyaan yang menyisipkan dugaan jawaban di dalam kalimatnya, misalnya 'Anda tidak memeriksa tegangan dulu karena terburu-buru, kan?', sehingga mendorong saksi menjawab defensif atau mengiyakan dugaan yang keliru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola 4 fase wawancara: (1) biarkan saksi bercerita bebas tanpa jeda interupsi dari 30 menit sebelum kejadian hingga sesaat sesudah insiden, (2) tanyakan pertanyaan klarifikasi netral berbasis waktu ('apa yang terjadi tepat setelah pintu terbuka?'), (3) minta saksi menunjuk posisi di sketsa/SLD, (4) rangkum ulang dan konfirmasi ketepatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ubah pertanyaan buruk 'Mengapa Anda mengabaikan prosedur pengujian?' menjadi pertanyaan netral 'Bisa ceritakan langkah-langkah apa saja yang dilakukan sejak panel dimatikan sampai penutup mulai dibuka?' Hasilnya saksi akan mengungkap secara jujur bahwa tester tegangan sedang dipinjam tim lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis bahasa tubuh untuk mendeteksi kebohongan.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah bias konfirmasi pewawancara yang dibahas lebih dalam di Bab 13. Sumber: OSHA Incident Investigations Guide (2015), Step 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai wawancara dengan menanyakan 'Mengapa kamu salah?' yang seketika memicu sikap defensif dan menutup informasi sistemik.</p>

  </details>

  <details>
  <summary><h3>C. Menggali Fakta Indrawi Khas Kecelakaan Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan klarifikasi pada petunjuk sensorik spesifik kelistrikan seperti bunyi dengung, kilatan warna, bau isolasi, dan waktu reaksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Petunjuk suara: bunyi dengung trafo, desis korona, atau letupan pendek</li>
    <li>Petunjuk visual: warna asap, kilatan cahaya, kedipan lampu penerangan ruang</li>
    <li>Petunjuk penciuman dan panas: bau ozon, bakelite hangus, suhu pintu panel</li>
    <li>Kondisi layar indikator, alarm buzzer, dan lampu pilot sebelum trip</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Petunjuk indrawi awal adalah informasi kualitatif yang diamati pekerja sebelum kejadian puncak dan berguna untuk menajamkan jendela waktu pemeriksaan log digital.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek pertanyaan sensorik: (1) apakah lampu ruangan berkedip sebelum ledakan terjadi?, (2) apakah terdengar suara desis atau dengung berbeda dari hari biasanya?, (3) warna apa asap pertama yang keluar dan dari sisi mana?, (4) apakah ada sensasi getar atau sengatan ringan sebelumnya?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saksi menyebutkan lampu ruang kontrol meredup sekitar 1 detik lalu terdengar bunyi 'krek-krek' disusul asap putih pekat berbau asam dari bagian atas kubikel; petunjuk ini memandu tim langsung memeriksa isolasi terminasi kabel fasa R di bagian atas sebelum memeriksa bagian bawah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan keterangan indrawi sebagai bukti tunggal tanpa dukungan bukti fisik atau log digital.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keterangan manusia dengan verifikasi log relay dan SCADA (Bab 4). Sumber: OSHA Incident Investigations Guide (2015), Step 2 &amp; Appendix E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keluhan 'bau aneh beberapa hari lalu' karena dianggap tidak relevan dengan hari kecelakaan.</p>

  </details>

  <details>
  <summary><h3>D. Menangani Ketidakkonsistenan Antar-Saksi secara Objektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola perbedaan kesaksian tanpa menuduh saksi berbohong, melalui cross-check silang dengan bukti fisik dan log waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab wajar perbedaan ingatan: sudut pandang, stres akut, efek lorong fokus</li>
    <li>Penggunaan matriks perbandingan kesaksian per penanda waktu</li>
    <li>Triangulasi: setiap klaim krusial dicocokkan terhadap bukti fisik dan SCADA</li>
    <li>Wawancara tindak lanjut (re-interview) bila muncul data baru yang kontradiktif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek penyempitan fokus (tunnel vision) adalah fenomena stres tinggi saat darurat ketika otak saksi mengingat detail utama dengan tajam tetapi kehilangan persepsi suara, waktu, atau objek di tepi pandang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur rekonsiliasi: (1) petakan pernyataan tiap saksi ke dalam tabel baris-waktu yang sama, (2) tandai sel yang cocok penuh, berbeda minor, atau bertolak belakang, (3) uji bagian bertolak belakang terhadap bukti fisik (foto/log relay), (4) lakukan wawancara ulang sopan untuk mengklarifikasi posisi berdiri saksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saksi A menyatakan jeda antara bunyi trip dan asap adalah 2 menit, sedangkan saksi B menyebut 10 detik. Pengecekan log SCADA membuktikan jeda sebenarnya 14 detik; perbedaan persepsi waktu Saksi A terjadi akibat distorsi waktu psikologis saat panik mengevakuasi rekan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evaluasi psikiatrik trauma pascakejadian (PTSD).</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi data sebelum menyusun ECFC (Bab 6). Sumber: OSHA Incident Investigations Guide (2015), Step 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih pernyataan saksi yang jabatannya paling tinggi saat terjadi perbedaan cerita tanpa mencocokkan dengan log SCADA.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi Catatan Wawancara dan Persetujuan Keakuratan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan faktual hasil wawancara yang membedakan dengan tegas antara fakta teramati, opini, dan dugaan saksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan kolom 'Fakta Teramati' versus 'Pendapat/Tebakan Saksi'</li>
    <li>Pembacaan ulang (read-back) dan koreksi langsung bersama saksi</li>
    <li>Pengarsipan rahasia catatan mentah untuk menjaga kepercayaan pekerja</li>
    <li>Pengodean anonim (Saksi-1, Saksi-2) pada laporan yang disebarkan luas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan wawancara terverifikasi adalah ringkasan tertulis yang sudah dibaca ulang dan disetujui saksi sebagai representasi akurat keterangannya, tanpa mencantumkan spekulasi pewawancara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format ringkas catatan: (1) kode saksi, peran, tanggal, dan jam sesi, (2) poin kronologis bernomor menggunakan kata kerja faktual, (3) daftar pertanyaan terbuka yang masih harus diverifikasi dengan bukti lain, (4) tanda tangan atau konfirmasi persetujuan saksi atas ketepatan isi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kalimat buram 'Teknisi tampak ceroboh karena tidak sabar' harus ditulis ulang sebagai fakta netral 'Saksi-2 mengamati Teknisi membuka baut penutup bawah pada pukul 10:14 tanpa terlihat memasang gembok pribadi pada handle pemutus di panel sebelah.'</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyebaran dokumen ke media massa.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi lampiran terkendali bagi laporan investigasi akhir (Bab 19). Sumber: OSHA Incident Investigations Guide (2015), Step 2 &amp; ILO Code of Practice (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan kesimpulan pribadi pewawancara ke dalam kutipan pernyataan saksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Rekonstruksi Kronologi dan Diagram Peristiwa serta Faktor Kausal (ECFC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan pembangunan garis waktu terintegrasi dan diagram Events and Causal Factors Chart (ECFC) untuk melihat alur insiden listrik secara utuh.</p>

  <details>
  <summary><h3>A. Pembangunan Garis Waktu Induk (Master Timeline) Terintegrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh bukti timestamp dari SCADA, relai, CCTV, wawancara, dan log perawatan ke dalam satu urutan waktu tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi seluruh sumber waktu ke satu referensi (misal WIB/UTC+7)</li>
    <li>Pemisahan fase pra-kejadian, kejadian aktif, dan respons pasca-kejadian</li>
    <li>Pencantuman tingkat keyakinan waktu (pasti milidetik, menit, atau perkiraan)</li>
    <li>Identifikasi celah waktu kosong (time gap) yang membutuhkan penyelidikan tambahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis waktu induk adalah tabel kronologis berurutan yang memasangkan setiap peristiwa dengan stempel waktu terkoreksi, aktor/peralatan, deskripsi faktual singkat, serta kode sumber buktinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: (1) tentukan T0 sebagai momen kontak listrik atau timbulnya gangguan busur pertama, (2) urutkan seluruh kejadian sebelum T0 (negatif) dan sesudah T0 (positif), (3) cantumkan sumber bukti tiap baris (misal SOE-1, Saksi-2), (4) tandai setiap celah &gt; 1 menit pada fase aktif sebagai titik investigasi terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika CCTV koridor mencatat pekerja masuk pukul 09:42:00 dan SCADA mencatat trip busbar pukul 09:58:12, terdapat jendela 16 menit 12 detik yang wajib diisi melalui wawancara dan log kartu akses agar jelas kapan isolasi dilakukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan kurva arus-waktu koordinasi proteksi (dibahas di rumpun proteksi).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan dasar penyusunan blok peristiwa ECFC pada subbab berikutnya. Sumber: OSHA Incident Investigations Guide (2015), Step 2-3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun kronologi hanya dalam paragraf naratif panjang sehingga celah waktu dan kontradiksi urutan tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi Simbol dan Aturan Penulisan Diagram ECFC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan standar visual baku untuk membedakan peristiwa utama, kondisi kausal, dan hipotesis belum terverifikasi pada diagram ECFC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persegi panjang garis utuh untuk peristiwa terverifikasi</li>
    <li>Oval garis utuh untuk kondisi penyerta (kausal) terverifikasi</li>
    <li>Garis putus-putus untuk peristiwa atau kondisi yang masih bersifat asumsi</li>
    <li>Aturan tata bahasa: satu kotak memuat satu aksi konkret dengan pelaku jelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Events and Causal Factors Chart (ECFC) adalah peta visual kronologis horizontal yang merangkai peristiwa berurutan dari kiri ke kanan serta menempatkan kondisi penyerta secara vertikal di atas atau bawah peristiwa yang dipengaruhinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penulisan kotak ECFC: (1) setiap peristiwa ditulis dalam kalimat aktif pendek (Subjek + Predikat + Objek + Waktu), (2) tidak menggabungkan dua kejadian berbeda dalam satu kotak, (3) setiap panah harus lulus uji 'menyebabkan atau memungkinkan', (4) ubah garis putus-putus menjadi utuh hanya setelah bukti ditemukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hindari kotak kabur 'Pekerja gagal dan panel meledak'; pecah menjadi tiga kotak berurutan: 'Teknisi menyisipkan probe ke terminal L1 (09:58:10)' -&gt; 'Busur fase-ke-fase terjadi di kompartemen masuk (09:58:11)' -&gt; 'ACB 1600 A memutus gangguan setelah 85 ms (09:58:11,085)'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi perangkat lunak grafis khusus berbayar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data kronologi (Bab 4-5) ke pemilihan titik masuk 5-Why (Bab 7) dan Barrier Analysis (Bab 9). Sumber: DOE Workbook for Conducting Incident Investigations (prinsip ECFC) &amp; OSHA Guide (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi diagram dengan opini atau label abstrak seperti 'komunikasi buruk' tanpa menguraikan fakta konkret apa yang terjadi.</p>

  </details>

  <details>
  <summary><h3>C. Mengidentifikasi Peristiwa Kritis (Causal Factor) pada Diagram ECFC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan simpul-simpul peristiwa penting yang apabila dicegah atau diputus akan menghentikan kecelakaan atau secara drastis mengurangi keparahannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan peristiwa latar belakang dari faktor kausal krusial</li>
    <li>Pengujian kontrafaktual: jika peristiwa X dicegah apakah insiden berhenti</li>
    <li>Penandaan simbol khusus (segitiga/highlight) pada titik kausal utama</li>
    <li>Pemilihan titik awal yang tepat untuk analisis lanjutan 5-Why</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor kausal krusial adalah peristiwa atau kondisi di dalam ECFC yang apabila dihilangkan dari rantai kejadian akan mencegah terjadinya cedera/kerusakan atau menurunkan keparahannya ke tingkat yang dapat diterima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi: (1) baca diagram ECFC dari kanan (kerugian) mundur ke kiri, (2) uji tiap kotak dengan pertanyaan 'bila kotak ini dihilangkan, apakah kerugian tetap terjadi?', (3) lingkari semua kotak yang menjawab 'tidak' sebagai Causal Factor, (4) jalankan 5-Why pada setiap Causal Factor tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus arc flash dengan 18 kotak peristiwa di ECFC, uji kontrafaktual menandai 3 titik krusial: (1) teknisi bekerja tanpa uji tegangan bebas, (2) pintu panel dapat dibuka saat bertegangan tanpa interlock, (3) relai proteksi lambat memutus karena setting instantaneous dinonaktifkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis akar penyebab organisasi (dilakukan di Bab 7 dan Bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan fokus penggalian akar penyebab agar sumber daya tim efisien. Sumber: OSHA Incident Investigations Guide (2015), Step 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menandai 1 faktor kausal paling akhir (tindakan pekerja) dan mengabaikan 2 faktor kegagalan desain dan proteksi sebelumnya.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Celah Bukti dengan Validasi Mundur dari Akibat ke Awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan audit ketertelusuran diagram ECFC dengan menelusuri apakah setiap kerusakan fisik yang diamati di TKP sudah dijelaskan oleh kronologi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cocok- Silang jejak arcing, titik leleh, dan status breaker ke diagram ECFC</li>
    <li>Mendeteksi anomali yang belum dijelaskan oleh narasi awal</li>
    <li>Menambahkan cabang pengujian baru untuk fakta yang masih menggantung</li>
    <li>Penghentian iterasi ketika 100 persen bukti fisik selaras dengan diagram</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi mundur adalah pemeriksaan konsistensi dua arah untuk menjamin tidak ada bukti fisik dari Bab 3 dan log Bab 4 yang bertentangan atau tertinggal tanpa penjelasan di dalam diagram ECFC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist rekonsiliasi bukti: (1) buat daftar semua temuan fisik dan kode alarm, (2) tandai di kotak ECFC mana temuan tersebut muncul, (3) investigasi ulang setiap temuan yang belum memiliki kotak penyebab, (4) revisi timeline hingga semua kontradiksi selesai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika foto makro menunjukkan bekas jelaga di bagian belakang kompartemen busbar padahal narasi awal hanya menyebut kesalahan pengukuran di terminal depan, terdapat kontradiksi fisik; tim wajib memeriksa ulang kemungkinan adanya dua gangguan berurutan (fault initiation di belakang diikuti flashover ke depan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekonstruksi simulasi dinamika fluida komputasi (CFD) arc blast.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kesenjangan antara bukti TKP (Bab 3) dan analisis 5-Why (Bab 7). Sumber: OSHA Incident Investigations Guide (2015), Step 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus atau mengabaikan bukti fisik yang 'tidak cocok' dengan teori awal ketua tim.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Pembangunan ECFC Mini untuk Insiden Tersengat pada Panel Sub-Distribusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperagakan penyusunan garis waktu dan rangkaian kausal lengkap pada studi kasus insiden panel sub-distribusi gedung perkantoran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario singkat: penggantian MCB rusak pada SDP 380 V lantai 4</li>
    <li>Pemetaan 6 peristiwa berurutan beserta stempel waktu</li>
    <li>Penempatan 4 kondisi kausal penyerta di sisi vertikal</li>
    <li>Penentuan 2 Causal Factor utama sebagai pintu masuk ke 5-Why</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus ECFC mini menunjukkan transformasi daftar fakta mentah menjadi peta kausal terstruktur dalam satu lembar kerja yang siap dipresentasikan dalam rapat tinjauan teknis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahapan kerja: (1) urutkan peristiwa E1 hingga E6 secara linier, (2) hubungkan kondisi C1 hingga C4 tepat pada peristiwa yang dipengaruhinya, (3) verifikasi kelengkapan sumber bukti di tiap kotak, (4) tandai CF1 dan CF2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rangkaian kasus: E1 (perintah ganti MCB 08:30) -&gt; E2 (mematikan MCCB salah 08:40; dipicu C1 label panel pudar) -&gt; E3 (langsung menyentuh busbar tanpa uji tegangan 08:42; dipicu C2 tester baterai habis) -&gt; E4 (kontak tangan dengan fasa L1 08:43) -&gt; E5 (RCCB 30 mA tidak ada pada jalur utama; C3 desain lama) -&gt; E6 (korban terjatuh dan dirawat medis). Di sini E2 dan E3 ditandai sebagai Causal Factor utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang diagnosis medis akibat sengatan listrik (lihat Buku 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input kasus rujukan yang diteruskan ke latihan 5-Why (Bab 7) dan Barrier Analysis (Bab 9). Sumber: ISO 45001:2018 Klausul 10.2 &amp; OSHA Guide (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun kasus fiktif tanpa mencantumkan sumber bukti hipotetis yang biasa diverifikasi dalam investigasi nyata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Metode 5-Why dalam Penelusuran Rantai Kausal Insiden Listrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penerapan metode 5-Why secara disiplin untuk menggali rantai sebab-akibat dari peristiwa kritis ECFC hingga akar kegagalan sistem manajemen.</p>

  <details>
  <summary><h3>A. Mekanisme Kerja dan Aturan Penulisan Rantai 5-Why yang Sahih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pertanyaan 'mengapa' berulang kali secara berbasis bukti agar setiap lapisan bergerak satu tingkat lebih dalam menuju faktor sistemik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah iterasi fleksibel (tidak selalu kaku 5 kali; bisa 4 hingga 7 lapis)</li>
    <li>Setiap jawaban 'karena' harus dapat dibuktikan dengan fakta atau dokumen</li>
    <li>Penggunaan uji baca balik ('karena..., maka...') untuk menguji logika rantai</li>
    <li>Menghindari pergeseran topik atau melompati langkah mekanisme fisik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji baca balik (therefore test) adalah pembacaan rantai 5-Why dari lapisan terbawah naik ke lapisan puncak dengan menyisipkan kata 'oleh karena itu' untuk memastikan hubungan logisnya rapat tanpa celah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penulisan: (1) mulai dari satu Causal Factor spesifik, (2) ajukan 'Mengapa hal ini terjadi?', (3) tulis jawaban berbasis bukti bukan tebakan, (4) ulangi hingga mencapai celah proses/sistem dalam kendali organisasi, (5) baca mundur dengan 'oleh karena itu' untuk validasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rantai valid: Masalah = Busbar fasa R overheating. W1: baut sambungan kendur (bukti foto &amp; torsi 12 Nm vs spek 35 Nm). W2: tidak dikencangkan ulang setelah 1 tahun operasi. W3: jadwal PM tidak memuat pemeriksaan torsi panel MDP. W4: standar pemeliharaan disalin dari gedung kecil tanpa beban kontinu tinggi. Baca balik lulus: karena standar tidak tepat -&gt; PM tanpa cek torsi -&gt; baut kendur -&gt; overheating.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemakaian 5-Why tunggal untuk insiden fatal bercabang banyak tanpa didahului ECFC.</p>

  <h4>Keterkaitan</h4>
  <p>Mengolah langsung Causal Factor yang dihasilkan oleh diagram ECFC (Bab 6). Sumber: PQM 8 Tools RCA (2025) &amp; Rework Fishbone/5-Why Guide (2026).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada jawaban ke-2 ('karena teknisi lupa') atau memaksakan tepat 5 pertanyaan padahal akar masalah sudah tercapai di tingkat ke-4.</p>

  </details>

  <details>
  <summary><h3>B. Menghindari Jawaban Buntu dan Kalimat 'Human Error' dalam 5-Why</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah kebiasaan menyalahkan individu menjadi pertanyaan sistemik yang mengungkap kondisi mengapa kesalahan manusia bisa terjadi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa 'operator lalai' adalah kalimat buntu yang tidak menghasilkan kontrol</li>
    <li>Teknik membingkai ulang pertanyaan menuju konteks tugas, alat, dan prosedur</li>
    <li>Pembedaan antara kesalahan tak sengaja (slip/lapse) dan pelanggaran sistemik</li>
    <li>Contoh konversi 5-Why berorientasi menyalahkan menjadi berorientasi sistem</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban buntu (dead-end answer) adalah pernyataan yang menutup jalur perbaikan teknis karena hanya menuntut pekerja 'lebih berhati-hati' tanpa mengubah alat, lingkungan, atau prosedur kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji perbaikan: (1) jika jawaban Why menghasilkan rekomendasi 'teguran' atau 'imbauan hati-hati', tolak jawaban itu, (2) tanyakan kembali 'apa yang membuat langkah yang benar sulit dilakukan saat itu?', (3) lanjutkan hingga muncul celah alat, jadwal, desain, atau pelatihan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jawaban buntu: 'Mengapa salah mematikan MCB? Karena teknisi kurang teliti.' Versi sistemik: 'Mengapa salah mematikan MCB? Karena ia membaca label yang salah -&gt; Mengapa label salah dibaca? Karena font pudar dan tata letak nomor tidak sesuai urutan fisik -&gt; Mengapa belum diperbarui? Karena tidak ada audit penandaan pasca modifikasi panel 2024.'</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model psikologi kesalahan manusia secara mendalam (diulas di Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat prinsip fact-finding (Bab 1) dan mengurangi bias menyalahkan (Bab 13). Sumber: OSHA Incident Investigations Guide (2015), Step 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan kata 'human error' atau 'kurang fokus' di baris terakhir 5-Why dan menjadikannya kesimpulan akhir.</p>

  </details>

  <details>
  <summary><h3>C. 5-Why Bercabang (Multiple-Branch 5-Why) untuk Kegagalan Ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengembangkan struktur percabangan ketika satu kejadian listrik terbukti dipicu oleh lebih dari satu faktor sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan satu pertanyaan Why memiliki dua jawaban paralel (A dan B)</li>
    <li>Pemisahan cabang teknis (kegagalan alat) dan cabang manajerial (gagalnya kontrol)</li>
    <li>Penomoran cabang sistematis (W1.1, W1.2, W2.1) agar mudah dilacak di tabel</li>
    <li>Sintesis beberapa akar penyebab ke satu rencana tindakan korektif terintegrasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>5-Why bercabang adalah pengembangan linier 5-Why menjadi pohon sederhana ketika satu gejala listrik hanya mungkin terjadi akibat pertemuan simultan penyebab teknis dan penyebab prosedural.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur percabangan: (1) tulis dua atau lebih jawaban yang sama-sama didukung bukti di tingkat yang sama, (2) beri kode unik cabang (misal Cabang A = jalur kontak, Cabang B = jalur gagal proteksi), (3) gali tiap cabang secara mandiri sampai berhenti di akar sistemik, (4) rancang CAPA untuk menutup setiap cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Insiden tersengat 220 V saat mengganti kontaktor: Cabang A (mengapa kontak terjadi?) -&gt; tidak menguji tegangan -&gt; tester rusak tidak diganti -&gt; tidak ada inspeksi alat harian. Cabang B (mengapa cedera tidak terhenti?) -&gt; RCCB 30 mA gagal trip -&gt; mekanisme macet karena tidak pernah ditekan tombol test bulanan -&gt; tidak ada checklist uji bulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan Fault Tree Analysis kuantitatif untuk menghitung laju kegagalan probabilistik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ketajaman metode Fishbone 6M pada Bab 8. Sumber: PQM 8 Tools RCA (2025) &amp; ISO 45001:2018 Klausul 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih hanya satu cabang yang paling mudah diperbaiki dan menutup cabang lain tanpa penjelasan bukti.</p>

  </details>

  <details>
  <summary><h3>D. Validasi Bukti pada Setiap Lapisan 5-Why</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan disiplin verifikasi berbasis dokumen dan pengukuran fisik pada tiap baris 5-Why untuk mencegah spekulasi ruang rapat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyertaan kolom 'Bukti Verifikasi' tepat di samping kolom 'Jawaban Why'</li>
    <li>Kode status bukti: Terverifikasi (V), Perlu Cek Lapangan (P), Ditolak (X)</li>
    <li>Cara menguji asumsi yang belum memiliki bukti kuat sebelum rapat ditutup</li>
    <li>Pemangkasan cabang analisis yang terbukti gugur oleh data pengukuran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks 5-Why terverifikasi adalah tabel kerja yang memaksa tim menuliskan referensi fisik (nomor foto, kode log, nama SOP, hasil ukur) pada setiap klaim kausal sebelum dapat diterima sebagai fakta laporan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit matriks: (1) tambahkan kolom Bukti dan kolom Status di sisi kanan tiap baris Why, (2) tandai baris tanpa bukti sebagai P (Pending) dan tugaskan pengumpulan data, (3) jangan menyusun CAPA final dari baris berstatus P, (4) arsipkan baris yang ditolak beserta alasannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika W2 berbunyi 'kontaktor sering macet karena tegangan jatuh', statusnya P sampai tim menampilkan rekaman power quality logger yang membuktikan tegangan turun di bawah 85 persen tegangan nominal selama lebih dari 200 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar kalibrasi instrumentasi pengujian laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keakuratan ilmiah laporan akhir pada Bab 19. Sumber: OSHA Incident Investigations Guide (2015), Step 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui seluruh tabel 5-Why hasil curah pendapat tanpa satu pun nomor dokumen, foto, atau log terlampir.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Terapan: Membandingkan 5-Why Dangkal versus 5-Why Sistemik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kemampuan tim membedakan analisis 5-Why yang berhenti di gejala teknis dari analisis yang menembus perbaikan manajemen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus uji: kegagalan isolasi kabel feeder ruang genset akibat tikus</li>
    <li>Analisis dangkal yang menghasilkan solusi sementara (racun tikus)</li>
    <li>Analisis sistemik yang menemukan celah gland IP rating dan jadwal inspeksi</li>
    <li>Evaluasi dampak penurunan risiko antara dua versi rekomendasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman 5-Why tecermin langsung pada hirarki pengendalian risiko CAPA: analisis dangkal cenderung berhenti di tindakan reaktif jangka pendek, sedangkan analisis sistemik mendorong perbaikan desain rekayasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) baca dua versi 5-Why untuk kasus yang sama, (2) petakan tiap rekomendasi ke hirarki pengendalian (eliminasi, substitusi, rekayasa, administrasi, APD), (3) nilai apakah rekomendasi mencegah kejadian serupa di seluruh fasilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus tikus menggigit kabel: versi dangkal berhenti di 'pasang perangkap tikus' (administrasi/sementara); versi sistemik menggali hingga W4 'penutup lubang jalur kabel tidak dipasang setelah penarikan kabel baru' dan W5 'tidak ada checklist inspeksi penutupan lubang firestop/IP pada prosedur serah terima proyek', sehingga CAPA menutup semua jalur masuk kabel secara permanen.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode pengendalian hama gedung secara umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani hasil analisis menuju Hirarki Pengendalian di Bab 19. Sumber: ISO 45001:2018 Klausul 8.1.2 &amp; 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi cepat jangka pendek (memasang perangkap atau memasang peringatan tempel) sudah menyelesaikan akar masalah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Diagram Fishbone (Ishikawa 6M) untuk Pemetaan Penyebab Majemuk</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penerapan diagram Ishikawa 6M untuk memperluas cara pandang tim saat menyelidiki penyebab kecelakaan listrik lintas departemen.</p>

  <details>
  <summary><h3>A. Arsitektur 6M dalam Konteks Investigasi Kecelakaan Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengadaptasi enam kategori klasik Ishikawa agar relevan dengan lingkungan panel, gardu, pemeliharaan, dan operasi kelistrikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Man (kompetensi, kelelahan, komunikasi antar-shift)</li>
    <li>Machine (panel, MCCB, relai, busbar, alat uji tegangan)</li>
    <li>Method (SOP, JSA, izin kerja, urutan switching, jadwal PM)</li>
    <li>Material (kualitas kabel, isolator, sepatu kabel, grease kontak)</li>
    <li>Measurement (kalibrasi multimeter, akurasi relai, log SCADA, termografi)</li>
    <li>Mother Nature / Environment (kelembapan, debu logam, panas ruang, pencahayaan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Fishbone (Ishikawa) 6M adalah peta tulang ikan visual yang menempatkan pernyataan masalah spesifik di sisi kanan (kepala) dan mengelompokkan seluruh hipotesis penyebab ke dalam enam cabang utama di sisi kiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembangunan: (1) tulis pernyataan efek spesifik di kepala ikan (misal 'trip berulang dan flashover pada SDP Lantai 3'), (2) gambar enam cabang diagonal 6M, (3) pastikan setiap cabang diisi secara seimbang tanpa ada yang dikosongkan dini, (4) pecah tiap item menjadi sub-cabang penyebab tingkat 2 dan 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus terbakarnya lug kabel 120 mm2, cabang Material mencatat 'sepatu kabel bimetallic tidak sesuai konduktor Al', cabang Method mencatat 'tidak ada uji torsi sesudah crimping', cabang Machine mencatat 'getaran kompresor tinggi', dan cabang Measurement mencatat 'tidak ada jadwal inspeksi termografi tahunan'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan diagram Fishbone untuk memprioritaskan anggaran perbaikan secara langsung (gunakan Pareto atau matriks risiko).</p>

  <h4>Keterkaitan</h4>
  <p>Bekerja sebagai fase pelebaran ide sebelum diperdalam memakai 5-Why (Bab 7). Sumber: Rework Fishbone Diagram 6M Guide (2026) &amp; PQM (2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan ulang gejala di dalam tulang (misalnya menulis 'sering terbakar' sebagai penyebab dari 'panel terbakar').</p>

  </details>

  <details>
  <summary><h3>B. Membedakan Gejala, Penyebab, dan Solusi di Dalam Tulang Ikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga kebersihan logika Fishbone agar sesi curah pendapat tidak bercampur dengan daftar keinginan solusi atau pernyataan masalah berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan frasa: setiap item tulang adalah penyebab potensial bukan tindakan</li>
    <li>Menghindari penulisan solusi prematur seperti 'harus beli alat baru'</li>
    <li>Memecah label besar ('SOP buruk') menjadi item spesifik yang dapat diuji</li>
    <li>Validasi visual dengan membaca setiap tulang menggunakan kata 'disebabkan oleh'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontaminasi solusi dalam Fishbone terjadi ketika peserta melompat menuliskan tindakan korektif (misal 'tambah pelatihan') di cabang Man sebelum membuktikan apakah kekurangan pelatihan benar-benar ada dan berkontribusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyaringan: (1) uji setiap tempelan sticky note dengan pertanyaan 'apakah ini fakta penyebab atau usulan solusi?', (2) konversi usulan solusi menjadi celah yang melatarbelakanginya (misal 'tambah pelatihan' -&gt; 'modul switching 20 kV belum mencakup skenario tie-breaker'), (3) pindahkan daftar solusi ke papan parkir CAPA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada cabang Method, tulis 'prosedur verifikasi nol tegangan tidak mencantumkan pengujian ulang tester sesudah pakai (live-dead-live)' alih-alih menulis 'perbaiki SOP isolasi'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penetapan jadwal proyek tindakan korektif (dibahas di Bab 19).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin analisis sebelum menyaring faktor terpenting pada subbab C. Sumber: Rework Fishbone Diagram 6M Guide (2026).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan peserta mengisi diagram dengan kalimat panjang berupa saran perbaikan sehingga analisis akar masalah terskip.</p>

  </details>

  <details>
  <summary><h3>C. Mengombinasikan Fishbone 6M dengan 5-Why dan Analisis Pareto</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkai urutan kerja tiga alat agar tim mendapatkan keluasan eksplorasi, kedalaman kausal, sekaligus ketajaman prioritas sumber daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan baku: Fishbone (eksplorasi lebar) -&gt; verifikasi bukti -&gt; 5-Why (penggalian dalam)</li>
    <li>Pemanfaatan diagram Pareto untuk kejadian berulang seperti near-miss atau gangguan minor</li>
    <li>Aturan 80/20 untuk memfokuskan sumber daya rekayasa pada kelas penyebab dominan</li>
    <li>Penanganan risiko jarang tetapi berdampak fatal (SIF) agar tidak terabaikan Pareto</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi tiga alat menyeimbangkan dua ekstrem: Fishbone mencegah bias terowongan, 5-Why membedah sistem di balik tiap kandidat, dan Pareto mengurutkan frekuensi data historis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah integrasi: (1) petakan semua kemungkinan di Fishbone 6M, (2) saring hanya penyebab yang memiliki bukti pendukung, (3) jalankan 5-Why pada 3 hingga 5 kandidat utama, (4) pada data 1 tahun near-miss, hitung frekuensi per kategori untuk grafik Pareto sambil tetap menandai kejadian SIF secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 50 laporan gangguan panel ringan dalam setahun, Pareto menunjukkan 24 kasus (48 persen) akibat terminasi baut kendur dan 16 kasus (32 persen) akibat debu konduktif; keduanya mencakup 80 persen total kejadian. Namun 1 kasus near-miss arc flash (2 persen frekuensi) tetap diinvestigasi penuh karena berpotensi fatal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi multivariat untuk ratusan variabel pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 (5-Why), Bab 8 (Fishbone), dan pelaporan tren near-miss (Bab 14). Sumber: Rework Fishbone Diagram Guide (2026) &amp; LeanSuite Safety Pyramid (2026).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan near-miss berpotensi fatal semata-mata karena berada di ujung kanan (frekuensi 1) grafik Pareto.</p>

  </details>

  <details>
  <summary><h3>D. Memfasilitasi Lokakarya Fishbone Lintas Fungsi Tanpa Dominasi Senioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur dinamika diskusi tim agar teknisi lapangan berani menyampaikan celah sistemik di hadapan manajer senior.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik penulisan hening (silent brainstorming) di kartu terpisah sebelum ditempel</li>
    <li>Urutan penyampaian pendapat dimulai dari personel operasional paling muda</li>
    <li>Peran fasilitator menjaga netralitas dan mencegah interupsi defensif</li>
    <li>Pencatatan isu parkir untuk topik di luar lingkup investigasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bias hierarki dalam lokakarya terjadi ketika pendapat pertama dari manajer paling senior mengunci arah pemikiran seluruh tim (anchoring), sehingga temuan penting dari teknisi lapangan tidak pernah muncul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format sesi 90 menit: (1) 10 menit tinjauan fakta timeline ECFC, (2) 15 menit silent brainstorming tiap peserta menulis minimal 1 kartu per kategori 6M, (3) 30 menit pengelompokan dan klarifikasi kartu di papan, (4) 20 menit pemungutan suara berbasis bukti (bukan opini), (5) 15 menit penugasan verifikasi bukti lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam lokakarya investigasi 6 orang, setiap peserta menulis kartu selama 15 menit secara diam-diam. Hasilnya 2 teknisi lapangan sama-sama menulis 'kunci panel sering macet sehingga pintu dibiarkan setengah terbuka', fakta krusial yang tidak pernah diketahui manajer fasilitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik mediasi konflik ketenagakerjaan formal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung budaya keterbukaan informasi pada Bab 5 dan eliminasi bias kognitif di Bab 13. Sumber: OSHA Incident Investigations Guide (2015), Step 2-3.</p>

  <h4>Kesalahan umum</h4>
  <p>Meminta manajer membuka diskusi dengan mengemukakan dugaan penyebab utamanya sehingga seluruh sesi hanya membenarkan dugaan awal tersebut.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Studi Kasus Fishbone 6M pada Kegagalan Kapasitor Bank Gedung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperagakan pengisian diagram 6M lengkap pada insiden pecah dan terbakarnya unit kapasitor bank di ruang panel listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan kepala ikan: 'unit kapasitor 30 kvar pecah dan memicu asap pada MDP'</li>
    <li>Isi terverifikasi untuk keenam tulang 6M</li>
    <li>Pemisahan item terbukti vs item yang digugurkan oleh pengukuran</li>
    <li>Penentuan tiga tulang terkuat untuk dilanjutkan ke analisis 5-Why</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh terisi lengkap membantu pembaca melihat perbedaan antara daftar kata kunci generik dengan pernyataan teknis spesifik yang dapat diuji lewat alat ukur atau dokumen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca studi kasus: (1) verifikasi tiap item di 6M terhubung dengan data nyata (nilai THD, suhu ruang, log switch), (2) coret item yang terbantahkan oleh bukti, (3) tarik 3 item berstatus terbukti menuju lembar 5-Why.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Temuan 6M kasus kapasitor bank: Machine (detuned reactor tidak terpasang), Material (kapasitor melewati umur 8 tahun), Measurement (THD-V terukur 9,2 persen melampaui batas wajar tanpa alarm), Method (PM tidak menyertakan ukur arus tiap langkah kapasitor), Environment (kipas exhaust ruang panel mati sehingga suhu mencapai 47 C), Man (operator tidak mengenali bunyi dengung resonansi). Dari uji bukti, tiga prioritas 5-Why adalah ketiadaan reactor pada desain, matinya exhaust tanpa alarm, dan absennya inspeksi arus berkala.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan ukuran reaktor detuning 7 persen atau 14 persen secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan transisi nyata dari Fishbone ke Barrier Analysis (Bab 9) dan CAPA (Bab 19). Sumber: Rework Fishbone Guide (2026) &amp; IEEE 519 (konteks harmonisa beban).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi semua cabang 6M dengan istilah kabur tanpa menyertakan angka ukur seperti suhu 47 C atau THD-V 9,2 persen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Analisis Penghalang (Barrier Analysis) dan Analisis Perubahan (Change Analysis)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan dua alat investigasi klasik untuk melihat mengapa penghalang energi listrik gagal menahan bahaya serta apa yang berubah tepat sebelum kecelakaan terjadi.</p>

  <details>
  <summary><h3>A. Prinsip Analisis Penghalang Energi pada Instalasi Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi setiap penghalang fisik maupun administratif yang seharusnya memisahkan pekerja atau aset dari bahaya energi listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model energi-penghalang-target (hazard - barrier - target)</li>
    <li>Klasifikasi penghalang: fisik/rekayasa, administratif, prosedural, dan APD</li>
    <li>Evaluasi status penghalang: ada &amp; efektif, ada &amp; gagal, tidak ada sama sekali</li>
    <li>Keunggulan penghalang fisik dibanding penghalang perilaku manusia</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis penghalang (barrier analysis) adalah metode terstruktur yang memetakan seluruh lapisan pelindung antara sumber energi listrik berbahaya dan target (manusia/aset), lalu mengevaluasi bagaimana masing-masing lapisan itu gagal atau tidak tersedia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tabel barrier analysis: (1) tulis sumber energi (misal tegangan 20 kV atau arus hubung singkat 25 kA), (2) tulis target terdampak, (3) daftar semua penghalang yang seharusnya berada di antara keduanya, (4) nilai performa tiap penghalang dan tulis penyebab kegagalannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kompartemen busbar 20 kV, terdapat 4 penghalang: penutup interlock mekanis (fisik - gagal karena dibypass baut), verifikasi nol tegangan (prosedural - tidak dilakukan), izin kerja (administratif - terbit tanpa pemeriksaan lokasi), dan APD arc-rated (pelindung diri - hanya melindungi sebagian). Kegagalan paling kritis berada pada penghalang fisik interlock.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus rating energi insiden maupun spesifikasi kelas sarung tangan (Buku 17-18).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan konsep lubang pada Model Swiss Cheese Reason (Bab 12). Sumber: DOE Incident Investigation Workbook (Barrier Analysis) &amp; ISO 45001:2018 Klausul 8.1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat kegagalan APD di kolom penghalang dan mengabaikan tidak adanya penghalang rekayasa seperti interlock atau shutter otomatis.</p>

  </details>

  <details>
  <summary><h3>B. Matriks Evaluasi Keefektifan Penghalang Berbasis Bukti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan skoring status penghalang secara seragam agar laporan investigasi jelas membedakan antara kegagalan desain dan kegagalan kepatuhan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Status 1: Tidak tersedia sejak desain (design gap)</li>
    <li>Status 2: Ada tetapi rusak atau mengalami degradasi fisik</li>
    <li>Status 3: Ada dan baik tetapi sengaja dilewati (bypass/override)</li>
    <li>Status 4: Ada dan baik tetapi tidak sesuai konteks gangguan aktual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembedaan empat status kegagalan penghalang menentukan arah solusi: design gap menuntut modifikasi rekayasa, degradasi menuntut perawatan preventif, dan bypass menuntut investigasi alasan operasional mengapa pekerja merasa perlu melewatinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengisian matriks: (1) cantumkan satu baris untuk setiap penghalang, (2) pilih satu dari empat status di atas berdasarkan bukti TKP, (3) tulis bukti pendukung untuk pilihan status, (4) teruskan penyebab status tersebut ke 5-Why.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika interlock pintu panel berstatus 'dilewati dengan kunci darurat' (Status 3), tim tidak boleh berhenti pada teguran; wawancara lebih lanjut harus menggali mengapa teknisi sering memakai kunci override (misalnya karena prosedur inspeksi termografi belum memakai jendela IR).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi Safety Integrity Level (SIL) sistem otomasi proses IEC 61508.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan klasifikasi masalah yang tepat untuk perbaikan kondisi tidak aman (Bab 10) dan CAPA (Bab 19). Sumber: DOE Barrier Analysis Method &amp; OSHA Guide (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut seluruh kegagalan penghalang sebagai 'kurang disiplin pekerja' tanpa mengecek apakah penghalang tersebut memang rusak atau absen sejak awal.</p>

  </details>

  <details>
  <summary><h3>C. Konsep Analisis Perubahan (Change Analysis) untuk Insiden Tak Terduga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kondisi pada hari kecelakaan terhadap kondisi normal sebelumnya untuk menangkap perubahan kecil yang memicu gangguan listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip dasar: setiap kecelakaan didahului oleh perubahan dari kondisi normal yang sukses</li>
    <li>Enam dimensi perbandingan: apa, di mana, kapan, siapa, bagaimana, dan lingkungan</li>
    <li>Perubahan terencana (proyek/renovasi) versus perubahan tidak terencana (penundaan/cuaca)</li>
    <li>Efek kumulatif dari beberapa perubahan kecil yang tampak sepele</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis perubahan (change analysis) adalah perbandingan berdampingan antara kondisi operasi saat kecelakaan (aktual) dan kondisi referensi yang sebelumnya selalu aman (normal) untuk mengisolasi perbedaan yang berpotensi kausal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur enam langkah: (1) definisikan kondisi saat insiden secara rinci, (2) definisikan situasi referensi paling mirip yang bebas kecelakaan, (3) bandingkan tiap elemen satu per satu dalam tabel, (4) sorot semua perbedaan, (5) uji perbedaan mana yang secara fisik dapat menyebabkan kecelakaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selama 3 tahun penggantian beban motor berjalan aman. Pada hari insiden muncul 3 perubahan kecil: (1) kontraktor baru yang belum mengenal lokasi panel, (2) beban jalur tie-breaker sedang dialihkan karena perawatan trafo A, (3) pencahayaan darurat sedang direnovasi. Kombinasi ketiganya membuat kontraktor mengira feeder sudah mati padahal menerima umpan dari tie-breaker.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis desain formal Management of Change (MOC) sebelum proyek dimulai.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat efektif ketika digabung dengan verifikasi dokumen as-built (Bab 4) dan kronologi ECFC (Bab 6). Sumber: DOE Change Analysis Method &amp; ISO 45001:2018 Klausul 8.1.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencari perubahan besar seperti penggantian trafo dan mengabaikan perubahan kecil seperti teknisi pengganti shift atau kondisi cuaca.</p>

  </details>

  <details>
  <summary><h3>D. Mengidentifikasi Perubahan Tersembunyi pada Kontraktor dan Transisi Shift</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas lensa analisis perubahan ke area transisi kerja di mana kecelakaan listrik paling sering terjadi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan tim kerja: pekerja baru, rotasi sementara, atau subkontraktor lapis dua</li>
    <li>Transisi shift (handover): isolasi sebagian yang belum tercatat lengkap di buku serah terima</li>
    <li>Perubahan jadwal operasi: percepatan deadline produksi atau pemadaman darurat</li>
    <li>Perubahan alat bantu: penggantian multimeter atau kabel uji dengan tipe berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik transisi (handover) adalah fase perpindahan kendali kerja antara dua pihak berbeda di mana kehilangan informasi kecil mengenai status energisasi sangat mungkin terjadi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertanyaan audit transisi: (1) apakah isolasi dipasang oleh shift berbeda dari shift yang membukanya?, (2) apakah ada instruksi lisan yang tidak tertulis pada dokumen izin kerja?, (3) apakah alat ukur yang digunakan sama spesifikasi kategori CAT-nya dengan yang biasa dipakai?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Shift pagi mengisolasi feeder utama dan menyerahkan informasi secara lisan kepada shift siang tanpa mencatat bahwa beban kapasitor masih terhubung dari panel paralel; akibat perubahan pelaksana tanpa handover tertulis, shift siang langsung bekerja pada terminal bertegangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar hukum kontrak outsourcing.</p>

  <h4>Keterkaitan</h4>
  <p>Mengungkap akar kausal organisasi pada pengawasan (Bab 12). Sumber: ISO 45001:2018 Klausul 8.1.4 &amp; OSHA Incident Investigations Guide (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap komunikasi lisan di lorong sudah memadai sebagai bukti serah terima isolasi energi listrik.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi Barrier Analysis dan Change Analysis dalam Satu Studi Kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperagakan penggunaan gabungan kedua alat untuk membedah insiden kegagalan peralatan sesudah pekerjaan pemeliharaan tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario: flashover pada panel distribusi 380 V 15 menit pasca penormalan</li>
    <li>Daftar perubahan utama pasca pemeliharaan (change table)</li>
    <li>Evaluasi penghalang yang gagal menahan atau mendeteksi bahaya (barrier table)</li>
    <li>Penarikan benang merah menuju tindakan korektif terarah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan kedua alat menjawab dua pertanyaan saling melengkapi: Change Analysis menjelaskan 'apa yang berbeda kali ini', sedangkan Barrier Analysis menjelaskan 'mengapa perbedaan itu sampai berujung pada cedera atau kerusakan'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah eksekusi terpadu: (1) jalankan Change Analysis terlebih dulu untuk menemukan perubahan kunci (misal baut penutup terlepas / serpihan kawat tertinggal), (2) masukkan perubahan itu ke analisis penghalang untuk menilai mengapa pengujian pra-energisasi tidak menangkapnya, (3) susun CAPA untuk perbaikan inspeksi akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus ini, Change Analysis menemukan perubahan 'pemakaian kain lap kering diganti majun berdebu dan pengecekan torsi tidak dicentang'; Barrier Analysis menemukan penghalang inspeksi visual sebelum energisasi gagal karena tidak ada checklist penutupan kompartemen (cleanliness check) dan uji tahanan isolasi (megger) dilewati demi mengejar jam mulai produksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian nilai minimum pengujian megger per tegangan kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan data kuat untuk studi kondisi tidak aman di Bab 10 dan kasus terpadu di Bab 20. Sumber: DOE Incident Investigation Workbook &amp; ISO 45001:2018.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan Change Analysis tanpa memeriksa mengapa lapisan penghalang keselamatan tidak mampu menyerap perubahan tersebut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kondisi Tidak Aman (Unsafe Condition) pada Peralatan dan Lingkungan Listrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara mengenali, mengklasifikasikan, dan melacak akar manajemen di balik kondisi fisik berbahaya pada instalasi dan lingkungan listrik.</p>

  <details>
  <summary><h3>A. Taksonomi Kondisi Tidak Aman Khusus Instalasi Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan cacat fisik kelistrikan secara sistematis agar data laporan investigasi dan near-miss mudah dianalisis secara statistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerusakan isolasi: kabel terkelupas, retak termal, penuaan dielektrik, gigitan hama</li>
    <li>Integritas selungkup: pintu panel tak terkunci, engsel patah, rating IP turun</li>
    <li>Kualitas sambungan: baut kendur, korosi galvanik Cu-Al, perubahan warna panas</li>
    <li>Ketidaksesuaian proteksi: rating breaker terlalu besar, tidak ada RCCB, label salah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi tidak aman (unsafe condition) adalah keadaan fisik peralatan, material, atau lingkungan kerja yang menyimpang dari standar keselamatan dan menyimpan potensi pelepasan energi berbahaya meskipun pekerja berperilaku normal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencatatan cacat fisik: (1) potret bukti dengan skala ukuran, (2) tetapkan kategori taksonomi (isolasi, selungkup, sambungan, proteksi, penandaan), (3) ukur parameter deviasi jika memungkinkan (torsi, suhu, celah IP), (4) catat sejak kapan kondisi itu diperkirakan ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga contoh terklasifikasi: penutup lubang gland yang lepas sehingga celah terbuka 25 mm (selungkup/IP drop), label feeder buram hingga tak terbaca dari jarak 1 m (penandaan), serta sekring 250 A yang diganti kawat tembaga jumper (bypass proteksi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan rinci ukuran busbar atau IP/IK desain baru (lihat Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kategori standar pelaporan near-miss pada Bab 14. Sumber: OSHA Incident Investigations Guide (2015), Appendix E &amp; PUIL/IEC prinsip umum keselamatan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menandai kerusakan besar yang terbakar dan mengabaikan cacat kecil seperti label lepas atau pintu panel yang tidak bisa dikunci.</p>

  </details>

  <details>
  <summary><h3>B. Pembedaan Kondisi Tidak Aman Bawaan Desain vs Degradasi Operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri apakah bahaya fisik sudah ada sejak panel dipasang pertama kali atau timbul akibat pemakaian, cuaca, dan kurangnya perawatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cacat bawaan desain: ruang kerja sempit, tidak ada interlock, jalur kabel tajam</li>
    <li>Cacat akibat instalasi buruk: radius tekuk kabel terlalu kecil, torsi awal salah</li>
    <li>Degradasi operasi normal: oksidasi kontak, getaran mekanik, debu konduktif</li>
    <li>Modifikasi darurat tak permanen (temporary fix yang berubah permanen)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembedaan asal cacat menentukan unit penanggung jawab perbaikan: cacat desain mengarah ke audit engineering/pengadaan, sedangkan degradasi mengarah ke efektivitas jadwal pemeliharaan preventif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penelusuran usia cacat: (1) cek dokumen komisioning awal apakah kondisi serupa pernah tercatat, (2) periksa pola keausan/karat pada logam untuk membedakan kerusakan lama dan baru, (3) cari dokumen MOC terkait modifikasi lapangan, (4) tetapkan titik kegagalan proses manajemennya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ditemukan kabel control terjepit tepi pelat baja tajam hingga terkelupas dan memicu hubung singkat. Karena tidak ada pelindung tepi (grommet) sejak panel tiba dari pabrik dan bekas goresan telah teroksidasi gelap, cacat diklasifikasikan sebagai bawaan desain/instalasi manufaktur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian pabrik (routine verification) IEC 61439.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu penetapan pemilik tindakan korektif (CAPA) pada Bab 19. Sumber: ISO 45001:2018 Klausul 6.1 &amp; 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan tim pemeliharaan lapangan atas cacat desain ruang kerja sempit yang sudah ada sejak serah terima gedung.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali 'Temporary Fix' yang Menjadi Bahaya Permanen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi praktik tambal sulam darurat pada panel listrik yang dibiarkan tanpa jadwal normalisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh umum: pintu panel diganjal kardus, relay di-bypass kawat, pintu terbuka agar tidak panas</li>
    <li>Alasan psikologis mengapa solusi sementara bertahan berbulan-bulan</li>
    <li>Bahaya tersembunyi hilangnya proteksi cadangan akibat bypass permanen</li>
    <li>Kontrol wajib: batas waktu tertulis dan pelacakan harian di papan shift</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Normalisasi penyimpangan (normalization of deviance) terjadi ketika perbaikan darurat atau pelanggaran standar yang awalnya dianggap luar biasa perlahan diterima sebagai kondisi kerja normal karena belum sempat menimbulkan kecelakaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit temuan temporary fix: (1) foto setiap modifikasi non-standar (kabel gantung, kipas rumah tangga di depan panel, stiker tulisan tangan), (2) tanyakan sudah berapa lama dipasang dan siapa yang menyetujui, (3) hitung risiko bila dibiarkan saat gangguan puncak, (4) wajibkan rencana penormalan berbatas waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah panel MDP mengalami overheating sehingga tim membuka pintu panel setiap siang dan meletakkan kipas lantai biasa di depannya selama 8 bulan; ketika pekerja kebersihan menyenggol kabel kipas di area busbar terbuka, risiko kontak langsung dan arc flash meningkat drastis dibanding kondisi tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi teknis sistem pendingin aktif panel IP (lihat Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kondisi fisik berbahaya dengan budaya pengawasan di Bab 12 dan Bab 13. Sumber: OSHA Incident Investigations Guide (2015) &amp; teori normalization of deviance.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pintu panel yang dibuka pakai kipas lantai sebagai 'inisiatif kreatif operator' alih-alih kondisi tidak aman kritis.</p>

  </details>

  <details>
  <summary><h3>D. Peran Pencahayaan, Akses Ruang Kerja, dan Ergonomi Panel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi bagaimana lingkungan fisik di depan panel listrik memengaruhi ketepatan tangan, jarak pandang, dan kecepatan menghindar saat darurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketersediaan ruang kerja bebas di muka panel untuk menarik keluar breaker</li>
    <li>Jalur keluar darurat (egress) bebas tumpukan barang atau kotak karton</li>
    <li>Kualitas pencahayaan tanpa bayangan tubuh saat membaca label terminal</li>
    <li>Posisi ketinggian pemasangan alat ukur atau tuas yang menyulitkan jangkauan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lingkungan kerja yang terhalang atau redup memperbesar peluang kesalahan teknis sekaligus mengurangi peluang pekerja menjauh dari zona bahaya pada detik pertama gangguan busur terjadi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek lingkungan ruang panel: (1) pastikan tidak ada barang logistik disimpan di ruang listrik, (2) ukur jarak bebas di depan pintu panel terbuka penuh, (3) cek apakah pintu ruang panel membuka ke arah keluar untuk evakuasi cepat, (4) evaluasi penerangan darurat saat pasokan listrik utama padam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruang trafo juga dimanfaatkan sebagai gudang arsip kardus hingga menyisakan celah jalan hanya 60 cm di depan pintu panel MDP. Kondisi tidak aman ini menghambat evakuasi saat timbul percikan api serta menambah beban bahan mudah terbakar di dalam ruangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel jarak ruang bebas spesifik sesuai NEC 110.26 (dibahas di rumpun kode dan standar instalasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi faktor konteks lingkungan pada analisis human factor (Bab 11) dan Fishbone cabang Mother Nature (Bab 8). Sumber: OSHA Incident Investigations Guide (2015), Appendix E.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan ruangan panel digunakan sebagai gudang sementara selama proyek renovasi dengan alasan 'hanya satu minggu'.</p>

  </details>

  <details>
  <summary><h3>E. Mengubah Temuan Kondisi Tidak Aman menjadi Perbaikan Sistemik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin tim tidak sekadar memperbaiki satu titik rusak yang ditemukan saat investigasi, melainkan memeriksa aset sejenis di seluruh fasilitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep extent-of-condition check (pemeriksaan meluas ke aset kembar)</li>
    <li>Pembuatan katalog fotografi kondisi aman versus kondisi tidak aman</li>
    <li>Integrasi temuan kondisi tidak aman ke dalam inspeksi harian operator</li>
    <li>Umpan balik ke standar pembelian/pengadaan agar cacat sama tidak terulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan perluasan kondisi (extent of condition) adalah audit cepat terhadap seluruh panel, gedung, atau instalasi sejenis setelah satu cacat ditemukan, guna mencegah kecelakaan serupa di lokasi lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap tindak lanjut: (1) perbaiki titik gagal awal secara permanen, (2) definisikan kriteria kerusakan spesifik untuk dicari (misal 'lug Cu-Al tanpa pasta anti-oksidan'), (3) jadwalkan inspeksi menyapu seluruh panel kembar dalam 14 hingga 30 hari, (4) perbarui spesifikasi pengadaan untuk mencegah pengulangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah ditemukan satu panel SDP Lantai 2 tidak memiliki gasket pintu dan penuh debu semen, audit extent-of-condition di 14 panel lantai lain menemukan 6 panel serupa mengalami kerusakan gasket; seluruh 6 panel langsung diperbaiki sebelum memicu flashover berikutnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian jadwal penganggaran belanja modal tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Memenuhi tuntutan ISO 45001:2018 Klausul 10.2 (menentukan apakah ketidaksesuaian serupa ada atau berpotensi terjadi di tempat lain). Sumber: ISO 45001:2018 Klausul 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup laporan segera setelah satu komponen rusak diganti tanpa mengecek 10 panel sejenis buatan kontraktor yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Faktor Manusia (Human Factor) dan Jenis Kesalahan Teknis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah psikologi kinerja manusia di sekitar peralatan listrik, membedakan kekhilafan tidak sengaja dari pelanggaran prosedural, serta merancang sistem yang tahan kesalahan.</p>

  <details>
  <summary><h3>A. Klasifikasi Kesalahan Aktif: Slip, Lapse, Mistake, dan Violation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan taksonomi kesalahan James Reason untuk membedakan mekanisme gagalnya tindakan pekerja listrik secara presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Slip (kekeliruan eksekusi): niat benar tetapi tangan/gerak meleset</li>
    <li>Lapse (kelupaan): niat benar tetapi ada langkah terlewat akibat gangguan fokus</li>
    <li>Mistake (kesalahan keputusan): niat salah karena model mental atau informasi keliru</li>
    <li>Violation (pelanggaran): penyimpangan sengaja dari SOP (rutin, situasional, luar biasa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan aktif (active failure) adalah tindakan tidak aman yang langsung mendahului insiden listrik; efektivitas perbaikan sangat ditentukan oleh apakah tindakan itu berupa slip/lapse, mistake, atau violation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur klasifikasi cepat: (1) apakah pekerja tahu aturan yang benar? Jika tidak -&gt; knowledge-based mistake, (2) jika tahu tetapi salah memilih langkah -&gt; rule-based mistake, (3) jika rencananya benar tetapi terganggu di tengah jalan -&gt; lapse, (4) jika sadar menyimpang karena alasan praktis/tekanan -&gt; violation.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyisipkan probe multimeter pada terminal yang bersebelahan karena pencahayaan redup adalah slip; lupa mengembalikan baut pengaman sesudah ditelepon mandor adalah lapse; mengira feeder sudah mati padahal tersambung tie-breaker karena SLD usang adalah mistake; melepas interlock pintu secara sengaja agar mudah mengukur adalah violation.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjatuhan sanksi disiplin ketenagakerjaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi tingkat 'Unsafe Acts' pada kerangka HFACS (Bab 12). Sumber: James Reason, Human Error (1990) &amp; HFACS Framework (Shappell &amp; Wiegmann).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan semua kesalahan manusia di bawah satu label 'ceroboh' padahal obat untuk lapse (checklist) berbeda jauh dari obat untuk mistake (pelatihan &amp; SLD akurat).</p>

  </details>

  <details>
  <summary><h3>B. Faktor Pendorong Kesalahan: Kelelahan, Gangguan Fokus, dan Tekanan Waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi kerja harian yang secara nyata meningkatkan probabilitas terjadinya kekeliruan saat mengoperasikan instalasi listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelelahan fisik akibat lembur berkepanjangan dan gangguan ritme sirkadian</li>
    <li>Interupsi radio, telepon, atau percakapan di tengah langkah isolasi kritis</li>
    <li>Tekanan waktu untuk segera memulihkan listrik produksi (production pressure)</li>
    <li>Kompleksitas tugas tinggi yang jarang dikerjakan (low-frequency high-risk)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Error-forcing context adalah kombinasi lingkungan kerja dan tekanan operasional yang membuat pekerja terlatih sekalipun sangat rentan melakukan kesalahan teknis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan pendorong kesalahan: (1) hitung rasio jam kerja 7 hari dan waktu istirahat sebelum shift, (2) tanyakan apakah ada panggilan masuk atau interupsi saat tahap verifikasi energi, (3) catat target jam penyalaan kembali yang dibebankan manajemen, (4) nilai apakah pekerja sudah pernah melakukan tugas itu dalam 6 bulan terakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pemulihan listrik pabrik yang berhenti bernilai kerugian tinggi, teknisi yang baru bekerja 14 jam menerima 3 telepon dari ruang kontrol dalam 5 menit selama proses switching. Interupsi tersebut memutus memori kerja jangka pendek sehingga langkah pemasangan grounding sementara terlewat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagnosis gangguan tidur medis.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung identifikasi kondisi prasyarat (Preconditions) pada HFACS (Bab 12). Sumber: HFACS Framework &amp; OSHA Incident Investigations Guide (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai tekanan waktu sebagai alasan sepele padahal secara kognitif mempersempit perhatian pekerja saat memverifikasi sumber energi.</p>

  </details>

  <details>
  <summary><h3>C. Desain Anti-Salah (Error-Proofing / Poka-Yoke) pada Antarmuka Panel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan perbaikan desain rekayasa agar kesalahan manusia menjadi sulit atau mustahil berujung pada kontak listrik atau salah operasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode warna dan penomoran unik antara tuas breaker, kabel, dan pintu panel</li>
    <li>Kunci interlock mekanis dan key-exchange system (Kirk key) untuk cegah paralel salah</li>
    <li>Penutup sekat transparan (barrier shield) yang melindungi busbar dari sentuhan tidak sengaja</li>
    <li>Tata letak panel simetris yang menghindari kebingungan arah kiri-kanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Error-proofing (poka-yoke) adalah mekanisme fisik atau visual yang mencegah kekeliruan eksekusi manusia berubah menjadi kecelakaan meskipun pekerja sedang lelah atau terburu-buru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi desain panel: (1) identifikasi langkah yang mengandalkan ingatan murni operator, (2) tanyakan apakah kesalahan posisi/urutan mungkin terjadi secara fisik, (3) usulkan kunci mekanis, konektor beda bentuk, atau label kontras tinggi, (4) uji kegunaan rancangan bersama teknisi lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua kompartemen panel 20 kV identik berdampingan hanya dibedakan stiker kecil 'Bay A' dan 'Bay B', potensi salah masuk sangat tinggi. Memasang label besar warna berbeda ditambah sistem kunci interlock mekanis menurunkan risiko salah switching secara drastis dibanding sekadar mengingatkan operator agar teliti.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang tabel standar warna fasa PUIL 2020 (lihat Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan solusi Bab 19 ke tingkat rekayasa (hierarki atas) alih-alih imbauan perilaku. Sumber: ISO 45001:2018 Klausul 8.1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan stiker peringatan kecil 'Hati-hati Bertegangan' sebagai pengganti penutup isolasi fisik pada busbar aktif.</p>

  </details>

  <details>
  <summary><h3>D. Komunikasi Kritis Tiga Arah (Three-Way Communication) dalam Switching Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah kegagalan komunikasi lisan berperan dalam kecelakaan switching dan bagaimana mengaudit protokol komunikasi lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah komunikasi tiga arah: kirim pesan -&gt; ulangi pesan -&gt; konfirmasi benar</li>
    <li>Penggunaan alfabet fonetik dan penyebutan lengkap nama panel serta bay</li>
    <li>Jebakan singkatan lokal yang menimbulkan salah paham antara shift berbeda</li>
    <li>Ketersediaan log perintah switching tertulis sebelum operasi dilakukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komunikasi tiga arah adalah protokol verifikasi lisan di mana penerima mengulangi isi instruksi spesifik (nama panel, nomor bay, status BUKA/TUTUP) dan pengirim mengonfirmasi ketepatan pengulangan sebelum tuas dioperasikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit kegagalan komunikasi: (1) bandingkan rekaman radio/catatan dengan perintah tertulis, (2) identifikasi kata ambigu seperti 'yang sebelah kiri' atau 'matikan itu', (3) cek apakah ada jeda konfirmasi sebelum switching, (4) evaluasi kualitas sinyal radio di dalam gardu berdinding beton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perintah ambigu 'Buka feeder pompa dua' diterima sebagai 'Pompa Dua Gedung A' padahal dimaksudkan 'Pompa Dua Gedung B'. Dengan komunikasi tiga arah terstandar ('Konfirmasi: buka MCCB SDP-B2 Pompa-2?'), ketidaksesuaian tertangkap sebelum kontak diputus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur jaringan radio komunikasi industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah koordinasi manusia pada peristiwa transisi shift (Bab 9). Sumber: HFACS Framework (Crew Resource Management / komunikasi tim).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap anggukan kepala atau jawaban 'oke siap' melalui radio yang berisik sudah cukup memvalidasi target sakelar.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Ergonomi Kognitif pada Daftar Periksa (Checklist) dan SOP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah SOP terlalu panjang, rumit, atau tidak sesuai kondisi nyata lapangan sehingga memicu pelanggaran rutin (workaround).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah 'work-as-imagined' versus 'work-as-done' di lantai kerja</li>
    <li>Batas keterbacaan instruksi langkah kritis (maksimal 1 aksi per baris)</li>
    <li>Penempatan kotak centang verifikasi tepat pada titik tahan (hold point)</li>
    <li>Keterlibatan teknisi pelaksana saat merevisi SOP pasca kecelakaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesenjangan kerja (work-as-imagined vs work-as-done) adalah perbedaan antara prosedur tertulis di meja kantor dan cara kerja nyata teknisi untuk menyelesaikan tugas di bawah kendala waktu dan alat lapangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit SOP pasca insiden: (1) minta teknisi memperagakan langkah sesuai SOP secara langsung di panel mati, (2) tandai langkah yang tidak praktis atau ambigu, (3) ringkas instruksi berbelit menjadi daftar periksa bernomor satu kalimat, (4) uji coba lapangan sebelum diterbitkan ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah SOP isolasi sepanjang 18 halaman teks padat tanpa diagram lokasi breaker membuat teknisi mengandalkan hafalan. Memecahnya menjadi satu lembar kartu kerja visual (1-page hold-point checklist) dengan foto titik penguncian meningkatkan kepatuhan verifikasi lapangan secara nyata.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format manajemen dokumen ISO 9001 secara umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbaikan dokumen operasional sebagai bagian dari CAPA (Bab 19). Sumber: Erik Hollnagel (konsep WAI vs WAD) &amp; ISO 45001:2018 Klausul 7.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghukum pekerja karena melanggar SOP tanpa pernah memeriksa apakah SOP tersebut mustahil diikuti secara praktis di lokasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Model Swiss Cheese (James Reason) dan Kerangka HFACS Empat Tingkat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan kerangka sistemik Model Swiss Cheese dan klasifikasi HFACS empat tingkat untuk menghubungkan kesalahan aktif operator dengan kegagalan laten manajemen.</p>

  <details>
  <summary><h3>A. Anatomi Model Swiss Cheese: Kegagalan Aktif vs Kondisi Laten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana setiap lapisan pertahanan keselamatan memiliki lubang dinamis yang dapat sejajar dan meloloskan bahaya listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat lapis pertahanan organisasi menurut model James Reason</li>
    <li>Kegagalan aktif: kejadian seketika di dekat ujung tajam kecelakaan</li>
    <li>Kondisi laten: kelemahan tersembunyi di desain, pelatihan, atau kebijakan</li>
    <li>Analogi lintasan kecelakaan saat lubang-lubang pada irisan keju sejajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam Model Swiss Cheese (James Reason), kecelakaan listrik terjadi ketika lubang pada lapisan pertahanan berurutan (organisasi, supervisi, prasyarat, tindakan aktif) terbuka sejajar secara bersamaan sehingga bahaya energi menembus langsung ke korban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan visual: (1) gambar empat irisan vertikal berurutan, (2) tulis sumber bahaya energi listrik di sisi kiri dan cedera/kerusakan di sisi kanan, (3) isi lubang pada tiap irisan dengan temuan faktual investigasi, (4) tandai lubang laten yang sudah ada berbulan-bulan sebelum kejadian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lubang aktif: teknisi tidak melakukan uji tegangan. Lubang prasyarat: tester baterai habis dan ruang gelap. Lubang supervisi: pengawas tidak mengecek kesiapan alat sebelum izin kerja ditandatangani. Lubang organisasi: anggaran penggantian alat ukur dipotong 6 bulan lalu. Menutup lubang laten jauh lebih tahan lama dibanding hanya menambal lubang aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan probabilistik Bayesian Network untuk setiap irisan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar konseptual bagi taksonomi HFACS di subbab B sampai D. Sumber: James Reason, Managing the Risks of Organizational Accidents (1997) &amp; HFACS Framework.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar irisan Swiss Cheese hanya dengan satu lubang besar bernama 'kesalahan manusia' sehingga kehilangan makna sistemiknya.</p>

  </details>

  <details>
  <summary><h3>B. HFACS Tingkat 1 dan 2: Unsafe Acts dan Preconditions for Unsafe Acts</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaplikasikan kategori baku HFACS untuk mengodekan kesalahan aktif serta kondisi fisik/psikologis yang menyertainya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat 1 (Unsafe Acts): decision errors, skill-based errors, perceptual errors, violations</li>
    <li>Tingkat 2 (Preconditions): faktor lingkungan fisik dan teknologi</li>
    <li>Kondisi operator: kelelahan mental, stres, keterbatasan fisik atau kognitif</li>
    <li>Faktor personel: koordinasi tim (CRM) dan kesiapan kerja sebelum shift</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HFACS (Human Factors Analysis and Classification System) yang dikembangkan Shappell dan Wiegmann menerjemahkan Model Swiss Cheese menjadi taksonomi kategori kausal yang terukur sehingga laporan antar-kasus dapat dibandingkan secara konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengodean Tingkat 1-2: (1) ambil seluruh faktor kausal perilaku dari ECFC, (2) tetapkan kategori tepat pada Tingkat 1 (misal skill-based error), (3) cari kondisi lingkungan/operator yang menjelaskan terjadinya aksi itu untuk Tingkat 2, (4) verifikasi setiap kode merujuk ke bukti wawancara atau pengukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus salah pembacaan angka meter analog pada ruang gelap: Tingkat 1 = Perceptual Error (salah tafsir skala); Tingkat 2 = Physical Environment (pencahayaan &lt; 100 lux di muka panel) dan Technological Environment (label skala pudar).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan HFACS khusus investigasi kecelakaan penerbangan militer.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan bukti jam kerja/lingkungan dari Bab 4 dan klasifikasi error Bab 11. Sumber: HFACS Framework (hfacs.com) &amp; Shappell &amp; Wiegmann (2000).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengkodekan tindakan yang tidak diketahui konteksnya ke kategori 'violation' tanpa bukti bahwa pekerja sadar melanggar aturan.</p>

  </details>

  <details>
  <summary><h3>C. HFACS Tingkat 3 dan 4: Unsafe Supervision dan Organizational Influences</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menembus lapisan paling kritis tempat keputusan pengawasan, alokasi sumber daya, dan iklim keselamatan perusahaan membentuk risiko lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat 3 (Unsafe Supervision): pengawasan tak memadai, perencanaan operasi keliru</li>
    <li>Kegagalan memperbaiki masalah yang sudah diketahui dan pelanggaran supervisi</li>
    <li>Tingkat 4 (Organizational Influences): manajemen sumber daya (SDM, anggaran, alat)</li>
    <li>Iklim organisasi dan proses operasional (kebijakan, prosedur, KPI produksi vs K3)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi laten di Tingkat 3 dan 4 sering menjadi pengali risiko terbesar karena memengaruhi seluruh teknisi dan semua panel secara serentak, bukan hanya satu individu pada satu waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan tanya Tingkat 3-4: (1) apakah masalah serupa pernah dilaporkan tetapi tidak ditangani supervisi? (Failed to Correct a Known Problem), (2) apakah jadwal memaksa kru bekerja di luar batas aman? (Planned Inappropriate Operations), (3) apakah anggaran suku cadang/alat uji ditunda? (Resource Management), (4) apakah KPI produksi lebih dihargai daripada berhenti saat tidak aman? (Organizational Climate).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika laporan termografi sudah menandai busbar panas 4 bulan sebelumnya namun pengawas membiarkannya tetap beroperasi tanpa jadwal perbaikan karena mengejar kuota produksi triwulanan, maka terdeteksi HFACS Tingkat 3 (Failed to Correct a Known Problem) dan Tingkat 4 (Organizational Climate).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur tata kelola korporat atau audit keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan akar masalah manajemen tingkat tinggi untuk tinjauan pimpinan di Bab 18-19. Sumber: HFACS Framework &amp; Universitas Brawijaya EWDPI HFACS Guide (2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti mengodekan HFACS di Tingkat 1 dan 2 karena segan menulis temuan kelemahan pengawasan atau kebijakan manajemen.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Tren Lintas Kasus Menggunakan Matriks Frekuensi HFACS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan hasil pengodean HFACS dari banyak insiden dan near-miss selama setahun untuk mengungkap pola kelemahan sistemik berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan tabel agregasi jumlah kemunculan per kode HFACS per tahun</li>
    <li>Perbandingan proporsi kesalahan aktif terhadap kondisi laten organisasi</li>
    <li>Identifikasi kategori penyumbang risiko terbesar lintas gedung atau shift</li>
    <li>Prioritasi anggaran pelatihan, peralatan, dan perbaikan pengawasan berbasis data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pengodean laten = (jumlah temuan Tingkat 2+3+4) dibagi (total semua kode HFACS) dikali 100 persen; rasio yang terlalu rendah menandakan tim investigasi belum menggali cukup dalam ke lapisan manajemen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis tren tahunan: (1) himpun seluruh laporan investigasi 12 bulan terakhir, (2) hitung frekuensi tiap subkategori HFACS, (3) visualisasikan dalam grafik batang horizontal dari tertinggi ke terendah, (4) fokuskan program K3 tahun berikutnya pada 3 kategori paling sering muncul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 investigasi kelistrikan setahun dihasilkan 64 kode HFACS: 16 kode di Tingkat 1 (25 persen), 20 kode di Tingkat 2 (31 persen), 18 kode di Tingkat 3 (28 persen), dan 10 kode di Tingkat 4 (16 persen). Rasio faktor laten = (20+18+10)/64 = 75 persen, yang menunjukkan program perbaikan wajib menyentuh pengawasan dan kondisi kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji statistik odds ratio atau interval kepercayaan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analitik data near-miss (Bab 14) dan KPI keselamatan (Bab 15). Sumber: HFACS Framework (Using HFACS to Identify Trends).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengarsipkan kode HFACS per kasus terpisah tanpa pernah menjumlahkannya untuk membaca pola tahunan.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan HFACS dan Cara Memadukannya dengan Bukti Fisik Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengakui bahwa HFACS adalah kerangka retrospektif berorientasi faktor manusia yang tetap harus didampingi data rekayasa peralatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat retrospektif HFACS: menganalisis insiden lampau bukan memprediksi desain baru</li>
    <li>Risiko subjektivitas pengodean antar-investigator jika tanpa kamus definisi jelas</li>
    <li>Kebutuhan mendampingi HFACS dengan analisis kegagalan fisik komponen (relay/isolasi)</li>
    <li>Kalibrasi konsistensi tim melalui uji pengodean ganda pada 1 kasus latihan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reliabilitas antar-penilai (inter-rater reliability) adalah ukuran konsistensi ketika dua investigator berbeda mengodekan fakta yang sama ke kategori HFACS yang sama; perbedaan besar menandakan perlunya penyelarasan definisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kendali mutu HFACS: (1) siapkan satu lembar definisi operasional untuk tiap subkategori, (2) lakukan pengodean independen oleh 2 anggota tim pada kasus besar, (3) diskusikan setiap kode yang berbeda hingga sepakat berbasis bukti, (4) kombinasikan hasil dengan kesimpulan teknis komponen listrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua investigator menilai ulang satu insiden panel; dari 8 kategori yang dikodekan, 7 sama persis (kesepakatan = 7/8 = 87,5 persen) dan 1 kategori didiskusikan ulang hingga selaras. Tingkat kesepakatan di atas 80 persen menjaga keandalan data tren tahunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar statistik kappa Fleiss multiklas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kualitas analisis yang tahan uji audit eksternal pada Bab 18 dan Bab 19. Sumber: EWDPI UB HFACS Guide (2021) &amp; Shappell &amp; Wiegmann.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai HFACS sebagai satu-satunya alat tanpa memverifikasi kegagalan dielektrik atau setting proteksi fisik peralatan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan Praktis HFACS dengan Metode Tripod Beta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kerangka analisis faktor manusia dan penghalang yang paling sesuai antara HFACS dan Tripod Beta untuk kasus kelistrikan kompleks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep tiga serangkai Tripod Beta: Agent (energi), Object (target), Event (kerugian)</li>
    <li>Pemetaan 11 Basic Risk Factors (BRF) pada organisasi</li>
    <li>Keunggulan HFACS pada tren statistik dan keunggulan Tripod Beta pada visualisasi kegagalan penghalang</li>
    <li>Kapan cukup memakai salah satu vs menggabungkan keduanya pada insiden fatal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tripod Beta memodelkan kecelakaan sebagai rangkaian penghalang yang ditembus oleh energi listrik menuju target, lalu melacak prasyarat dan faktor risiko dasar organisasi di balik tiap penghalang gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pemilihan: (1) jika tujuan utama adalah pemetaan tren tahunan dari puluhan kasus -&gt; pilih HFACS, (2) jika tujuan utama adalah membedah satu ledakan switchgear kompleks berbasis interaksi energi-penghalang -&gt; pilih Tripod Beta atau gabungkan ECFC + Barrier Analysis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus hubung singkat busbar 20 kV dengan banyak kegagalan peralatan dan SOP, Tripod Beta memvisualisasikan setiap 'failed barrier' di sepanjang jalur energi, lalu temuan faktor latennya tetap dapat dikodekan ke HFACS Tingkat 3 dan 4 agar masuk ke tren tahunan situs.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan seluruh manual sertifikasi fasilitator Tripod Beta.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kotak perkakas analisis sistemik Bab 9 dan Bab 12. Sumber: HFACS Framework &amp; prinsip Energy-Barrier (Tripod Beta / Energy Institute).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan kedua istilah tanpa definisi jelas sehingga laporan investigasi menjadi rumit dibaca tim lapangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Bias Kognitif Investigator dan Jebakan Penyalahan Individu (Blame Culture)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali investigator dengan kesadaran diri terhadap jebakan berpikir yang dapat mendistorsi kesimpulan akar penyebab kecelakaan listrik.</p>

  <details>
  <summary><h3>A. Bias Hindsight: Mengira Bahaya Selalu Jelas Sebelum Kecelakaan Terjadi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari kecenderungan menilai keputusan teknisi menggunakan informasi hasil akhir yang baru diketahui sesudah insiden.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi hindsight bias ('seharusnya dia tahu dari tadi')</li>
    <li>Perbedaan informasi yang dimiliki pekerja saat bertindak vs tim saat rapat</li>
    <li>Bahaya menghakimi keputusan di bawah ketidakpastian waktu nyata</li>
    <li>Teknik menempatkan diri dalam sudut pandang pekerja (local rationality principle)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bias retrospektif (hindsight bias) adalah distorsi penilaian di mana seseorang merasa suatu kecelakaan sangat mudah ditebak dan dicegah semata-mata karena ia sudah mengetahui hasil akhirnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Latihan koreksi bias: (1) sebelum menilai keputusan pekerja, daftar hanya informasi yang secara fisik terlihat oleh pekerja pada detik itu, (2) sembunyikan informasi dari log SCADA yang baru diunduh belakangan, (3) tanyakan 'mengapa tindakan itu tampak masuk akal bagi seorang teknisi kompeten saat itu?'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sesudah ledakan, tim tahu bahwa kabel paralel menerima tegangan balik dari genset. Saat kejadian, lampu indikator padam karena bohlam putus dan SLD belum diperbarui; dengan menghapus hindsight bias, tim memahami keputusan pekerja bukan akibat 'malas mengecek' tetapi akibat sinyal sistem yang menyesatkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori ekonomi perilaku di luar konteks investigasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga objektivitas analisis wawancara (Bab 5) dan HFACS Tingkat 1 (Bab 12). Sumber: Sidney Dekker, The Field Guide to Understanding Human Error (prinsip local rationality).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kalimat 'seharusnya pekerja sadar bahwa busbar masih bertegangan' di laporan akhir tanpa membuktikan sinyal apa yang seharusnya memberi tahu pekerja.</p>

  </details>

  <details>
  <summary><h3>B. Bias Konfirmasi dan Efek Jangkar (Anchoring) dalam Rapat Investigasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah tim hanya mengumpulkan bukti yang mendukung teori favorit awal dan mengabaikan fakta yang membantahnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi confirmation bias: mencari bukti pembenar dan menyaring bukti penolak</li>
    <li>Definisi anchoring bias: terpaku pada dugaan pertama yang muncul di TKP</li>
    <li>Risiko terburuk: menyusun narasi rapi namun secara teknis keliru</li>
    <li>Penggunaan teknik Devil's Advocate untuk menguji hipotesis utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bias konfirmasi terjadi ketika tim menyusun hipotesis penyebab dalam jam pertama lalu tanpa sadar hanya mewawancarai saksi atau memilih foto yang cocok dengan hipotesis itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penawar bias: (1) wajibkan tim merumuskan minimal 2 hingga 3 hipotesis alternatif berbeda sebelum menyimpulkan, (2) tunjuk satu anggota sebagai pengkritik independen (devil's advocate) yang bertugas mencari bukti bantahan terhadap teori terkuat, (3) tahan pengumuman penyebab awal sampai seluruh bukti uji lab selesai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang supervisor langsung menduga 'pasti kabel murah penyebabnya' sejak jam pertama. Dengan menunjuk pengkritik independen yang memeriksa ulang sampel kabel dan log beban, terungkap bahwa ukuran kabel sudah sesuai standar namun setting thermal trip MCCB diputar ke batas maksimum sehingga tidak memutus beban lebih.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode statistik Bayes penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin verifikasi bukti di ECFC (Bab 6) dan 5-Why (Bab 7). Sumber: OSHA Incident Investigations Guide (2015), Step 2-3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim pesan rangkuman 'penyebab sementara sudah pasti X' kepada direksi di hari pertama sebelum bukti digital diunduh.</p>

  </details>

  <details>
  <summary><h3>C. Fundamental Attribution Error dan Budaya Menyalahkan (Blame Culture)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kecenderungan menyalahkan karakter pribadi pekerja sambil memaklumi tekanan sistem tempat mereka bekerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa manusia cenderung menilai kegagalan orang lain sebagai cacat watak</li>
    <li>Mengkritisi statistik klasik Heinrich (88 persen unsafe act) dalam investigasi modern</li>
    <li>Dampak negatif blame culture: hilangnya laporan near-miss dan informasi dini</li>
    <li>Konsep Just Culture: membedakan kesalahan manusiawi dari kecerobohan disengaja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fundamental attribution error adalah bias sosial yang mengaitkan kesalahan orang lain pada sifat pribadi ('ceroboh, malas, tidak disiplin') sementara mengaitkan kesalahan diri sendiri pada faktor situasi ('jadwal padat, alat kurang').</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji Just Culture 3 langkah: (1) apakah ada niat jahat menyabotase? Jika tidak, lanjutkan, (2) apakah teknisi lain dengan pelatihan serupa berpotensi melakukan kesalahan sama dalam kondisi serupa? (substitution test), (3) bila ya, fokuskan perbaikan pada sistem dan kondisi kerja, bukan hukuman individu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada insiden salah membuka sakelar, uji substitusi bertanya 'bila tiga teknisi lain diminta bekerja dengan pencahayaan redup, label serupa, dan instruksi lisan terburu-buru, apakah mereka bisa keliru juga?' Jika jawabannya ya, akar masalah berada pada sistem label dan lingkungan kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen SDM untuk kasus pidana sabotase sengaja.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat psikologis mutlak bagi berjalannya program near-miss di Bab 14. Sumber: OSHA Safety Triangle Critique / Manuele &amp; konsep Just Culture.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip klaim lama '88 persen kecelakaan adalah kesalahan pekerja' untuk membenarkan penghentian investigasi teknis pada faktor individu.</p>

  </details>

  <details>
  <summary><h3>D. Tekanan Eksternal: Konflik Kepentingan, Asuransi, dan Target Produksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali tekanan halus yang dapat membelokkan objektivitas laporan investigasi saat menyangkut biaya besar atau reputasi unit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko meringankan kata-kata laporan untuk melindungi pimpinan unit</li>
    <li>Tekanan segera menyalakan kembali produksi sebelum TKP tuntas didokumentasikan</li>
    <li>Menjaga independensi saat vendor panel atau kontraktor ikut hadir di lokasi</li>
    <li>Mekanisme tinjauan sejawat (peer review) oleh komite lintas divisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integritas laporan investigasi diuji paling berat ketika akar penyebab yang sesungguhnya mengarah kepada keputusan manajemen, pemangkasan anggaran pemeliharaan, atau keterlambatan proyek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengamanan objektivitas: (1) wajibkan tinjauan draf laporan oleh minimal 1 peninjau independen di luar unit kejadian, (2) simpan arsip foto dan data mentah tidak dapat diubah (read-only), (3) laporkan perbedaan pendapat teknis secara tertulis dalam lampiran apabila ada sengketa dengan vendor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Vendor panel menyatakan kegagalan disebabkan 'salah operasi pengguna' agar tidak masuk garansi. Tim internal wajib menguji klaim itu secara independen dengan membandingkan bukti foto titik panas, torsi baut pabrik, dan log arus terhadap syarat teknis spesifikasi kontrak sebelum menandatangani berita acara.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur hukum arbitrase kontrak komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi kredibilitas dokumen laporan akhir (Bab 19). Sumber: ILO Code of Practice (1996) &amp; ISO 45001:2018 Klausul 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Meminta vendor yang peralatan-nya gagal untuk menulis sendiri kesimpulan akhir laporan investigasi internal perusahaan.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Audit Bias Sebelum Laporan Final Diterbitkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan alat periksa praktis satu halaman bagi ketua tim dan peninjau untuk menyaring kalimat bias dari draf laporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi kata sifat menghakimi ('lalai', 'ceroboh', 'malas', 'kurang ajar')</li>
    <li>Verifikasi keseimbangan jumlah penyebab teknis/sistem vs perilaku manusia</li>
    <li>Pengecekan apakah setiap klaim negatif terhadap pekerja memiliki bukti objektif</li>
    <li>Konfirmasi kesesuaian rekomendasi CAPA dengan akar penyebab terdalam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit bahasa laporan memastikan teks investigasi tetap faktual, bebas stigma pribadi, dan tahan uji apabila dibaca kembali oleh manajemen puncak, auditor eksternal, maupun perwakilan pekerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyuntingan akhir: (1) jalankan pencarian kata (Ctrl+F) untuk istilah menghakimi seperti 'lalai', 'ceroboh', 'seharusnya', 'human error', (2) ganti dengan deskripsi aksi netral dan konteks pendukungnya, (3) pastikan minimal satu tindakan korektif berada di tingkat rekayasa atau sistem manajemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ubah kalimat bias 'Korban lalai tidak memasang penutup pengaman' menjadi kalimat objektif 'Pekerja membuka panel tanpa memasang penutup isolasi tambahan; penutup tersebut disimpan di gudang berjarak 120 m dan tidak tercantum dalam checklist persiapan alat pada izin kerja.'</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata bahasa penerbitan buku populer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang kontrol kualitas terakhir sebelum laporan difinalisasi pada Bab 19. Sumber: OSHA Incident Investigations Guide (2015), Step 2-4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kata 'ceroboh' tersisa dalam ringkasan eksekutif laporan padahal bagian dalam membahas cacat desain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pelaporan Hampir Celaka (Near-Miss Reporting) dan Piramida Keselamatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pemanfaatan sinyal peringatan dini melalui sistem pelaporan near-miss, penafsiran kritis piramida Heinrich dan Bird, serta penanganan kejadian berpotensi fatal (SIF).</p>

  <details>
  <summary><h3>A. Definisi Near-Miss dan Kondisi Berbahaya pada Pekerjaan Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kejadian hampir celaka, kerusakan aset ringan, dan laporan kondisi berbahaya agar pekerja mudah melapor tanpa bingung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Near-miss listrik: kejadian tak terencana tanpa cedera tetapi berpotensi cedera</li>
    <li>Contoh nyata: alat jatuh nyaris mengenai busbar, bunyi dengung/percikan kecil, label salah</li>
    <li>Perbedaan near-miss (sudah terjadi interaksi energi/peristiwa) vs hazard observation</li>
    <li>Prinsip 'mudah melapor, cepat ditanggapi, tanpa hukuman'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hampir celaka (near-miss) adalah peristiwa tidak terencana yang tidak mengakibatkan cedera atau kerusakan besar pada saat itu, tetapi dalam kondisi pergeseran waktu atau jarak yang tipis berpotensi menimbulkan cedera serius.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan triase cepat pelaporan: (1) apakah terjadi pelepasan energi/percikan atau salah langkah pada sirkuit bertegangan tanpa korban? -&gt; Near-Miss, (2) apakah baru berupa temuan kondisi fisik (misal pintu panel tidak terkunci)? -&gt; Hazard Observation, (3) selalu catat lokasi panel, tanggal, dan potensi SIF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat teknisi membuka tutup panel distribusi, sebuah mur logam jatuh 3 cm di samping terminal fasa L1 yang masih aktif lalu memantul keluar tanpa memicu busur. Tidak ada kerusakan maupun cedera, tetapi kejadian ini wajib dicatat sebagai near-miss listrik berpotensi tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas insiden fatal atau cedera berat yang sudah diatur pelaporan resminya di Bab 16-17.</p>

  <h4>Keterkaitan</h4>
  <p>Menangkap sinyal dini sebelum naik menjadi kecelakaan aktual dalam kerangka Bab 1. Sumber: ILO Code of Practice (1996) &amp; OSHA Recommended Practices.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sebuah kejadian bukan masalah hanya karena 'untung tidak ada yang kena' sehingga tidak pernah dicatat atau diinvestigasi.</p>

  </details>

  <details>
  <summary><h3>B. Piramida Keselamatan Heinrich (1931) dan Bird (1969): Rasio dan Batasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan asal-usul rasio klasik kecelakaan serta mengapa piramida tersebut tidak boleh disalahgunakan untuk memprediksi fatalitas secara mekanis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio Heinrich (1931): 1 cedera berat : 29 cedera ringan : 300 kejadian tanpa cedera</li>
    <li>Rasio Bird (1969): 1 cedera serius : 10 cedera ringan : 30 kerusakan properti : 600 near-miss</li>
    <li>Basis data historis: ~75.000 kasus Heinrich vs 1.753.498 laporan pada 297 perusahaan (Bird)</li>
    <li>Kritik modern: rasio bukan hukum alam dan tidak berlaku linear untuk bahaya berenergi tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Piramida keselamatan menggambarkan bahwa di balik sedikit kecelakaan berat terdapat sangat banyak kejadian minor dan near-miss; namun hubungan antara kejadian ringan dan fatalitas tidak bersifat linear karena sumber energinya sering berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemanfaatan yang tepat: (1) gunakan piramida untuk mendorong pelaporan near-miss dan kondisi berbahaya, (2) jangan memakai jumlah kejadian P3K untuk meramal jumlah fatalitas, (3) pisahkan pelacakan near-miss berenergi tinggi (SIF potensial) dari insiden terpeleset biasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah fasilitas mencatat 6 kasus cedera ringan listrik dan 1 kerusakan properti namun hanya 2 laporan near-miss dalam setahun (jauh di bawah proporsi Bird 10:30:600), kesimpulannya bukan pabrik tersebut sangat aman, melainkan terdapat masalah pelaporan rendah (under-reporting) di lantai kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan rasio 1:29:300 atau 1:10:30:600 berlaku universal di semua jenis industri.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari alasan mengapa indikator near-miss perlu dikelola terpisah dari TRIR pada Bab 15. Sumber: Heinrich (1931), Bird (1969), &amp; LeanSuite Safety Pyramid (2026).</p>

  <h4>Kesalahan umum</h4>
  <p>Menargetkan 'penurunan jumlah laporan near-miss' sebagai KPI sukses, yang justru membuat pekerja menyembunyikan masalah.</p>

  </details>

  <details>
  <summary><h3>C. Penyaringan Potensi Fatal (SIF Potential) pada Laporan Near-Miss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan laporan near-miss berisiko tinggi (high-potential / HiPo) agar mendapat investigasi RCA mendalam setara kecelakaan nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga pertanyaan saring SIF: adanya energi tinggi, gagalnya penghalang utama, tidak ada kontrol sisa</li>
    <li>Prioritas investigasi: satu near-miss arc flash lebih penting dari puluhan goresan kecil</li>
    <li>Penandaan bendera khusus (SIF-P flag) di sistem pelaporan internal</li>
    <li>Pembelajaran cepat (Safety Flash) untuk seluruh teknisi dalam 48 jam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kejadian berpotensi cedera fatal (SIF-Potential / HiPo) adalah near-miss di mana energi listrik berbahaya (tegangan &gt;= 50 V AC atau energi busur tinggi) hampir mengenai manusia karena satu atau lebih penghalang kritis sudah gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyaringan mingguan: (1) baca seluruh laporan near-miss satu per satu, (2) tandai laporan yang melibatkan energi tinggi dan penghalang gagal sebagai HiPo/SIF-P, (3) wajibkan investigasi ECFC + 5-Why/HFACS pada setiap HiPo, (4) kelompokkan laporan non-SIF sisanya untuk analisis tren Pareto bulanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 120 laporan near-miss listrik setahun di sebuah kawasan industri, pembacaan satu per satu menemukan 8 kasus HiPo (misal gagal verifikasi tegangan, pintu panel terbuka saat hujan, kunci LOTO tertukar). Kedelapan kasus tersebut mendapat investigasi RCA penuh dan perbaikan rekayasa prioritas utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perhitungan energi insiden arc flash IEEE 1584 (lihat Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Mengoptimalkan alokasi waktu tim investigasi (Bab 1) dan analisis Pareto (Bab 8). Sumber: LeanSuite Safety Pyramid (2026) &amp; OSHA Recommended Practices.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan seluruh anggaran keselamatan untuk memperbaiki kasus terpeleset berfrekuensi tinggi sementara 8 laporan HiPo kelistrikan hanya diberi balasan 'sudah dicatat'.</p>

  </details>

  <details>
  <summary><h3>D. Merancang Sistem Pelaporan Tanpa Hambatan dan Umpan Balik Tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun saluran pelaporan yang cepat diakses pekerja lapangan sekaligus menjamin setiap pelapor melihat tindak lanjut nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran pelaporan ringkas: QR code di pintu panel, aplikasi mobile, atau kartu kertas</li>
    <li>Isian minimum &lt; 2 menit: lokasi, deskripsi singkat, foto, status potensi bahaya</li>
    <li>Opsi pelaporan anonim untuk membangun kepercayaan awal</li>
    <li>Penutupan umpan balik (close-the-loop): pemberitahuan status kepada pelapor dalam 7 hari</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan umpan balik (feedback loop) adalah penyampaian kabar kembali kepada pekerja pelapor mengenai tindakan apa yang telah diambil atas laporannya; ketiadaan umpan balik adalah penyebab utama kematian program near-miss.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator kesehatan sistem pelaporan: (1) hitung rasio laporan near-miss yang mendapat respons awal &lt;= 48 jam, (2) ukur persentase penutupan tindakan perbaikan tepat waktu, (3) publikasikan ringkasan 'Anda Melaporkan, Kami Perbaiki' pada papan pengumuman mingguan ruang panel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dalam satu bulan masuk 25 laporan near-miss dan 20 di antaranya mulai ditindaklanjuti dalam 48 jam, maka tingkat respons 48 jam = (20/25) * 100 persen = 80 persen. Menjaga indikator respons ini di atas 90 persen mendorong pekerja terus aktif melapor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur teknis pengembangan aplikasi perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi indikator terdepan (leading indicator) yang melengkapi KPI historis di Bab 15. Sumber: NXT Consulting KPI Reference &amp; ILO Code of Practice (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat formulir pelaporan near-miss setebal 4 halaman dengan wajib persetujuan atasan sehingga pekerja enggan melapor.</p>

  </details>

  <details>
  <summary><h3>E. Mengatasi Budaya Diam dan Under-Reporting pada Risiko Kelistrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi akar organisasi mengapa insiden kecil atau sengatan ringan (tingle voltage) sering tidak dilaporkan oleh teknisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar diam: takut disalahkan, takut dianggap tidak kompeten, malas birokrasi</li>
    <li>Bahaya mengabaikan keluhan 'sengatan kecil' atau 'breaker sering bunyi tek'</li>
    <li>Peran kepemimpinan: memuji dan mengapresiasi pekerja yang berani menghentikan kerja</li>
    <li>Audit silang antara catatan penggantian suku cadang gudang dan laporan gangguan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit silang stok suku cadang (parts-to-report check) membandingkan lonjakan pemakaian komponen gagal (sekring, MCB, kontaktor gosong) di gudang dengan jumlah laporan gangguan atau near-miss yang masuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah deteksi under-reporting: (1) periksa area kerja dengan jumlah cedera &gt; 0 tetapi laporan near-miss = 0, (2) bandingkan jumlah penggantian sekring/kontaktor darurat per bulan dengan tiket near-miss, (3) lakukan obrolan informal anonim (safety listening session) untuk mengetahui hambatan pelaporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gudang mencatat pengeluaran 14 unit kontaktor dan 22 sekring yang gosong dalam 3 bulan di Gedung C, namun hanya ada 1 laporan gangguan listrik masuk. Kesenjangan ini membuktikan banyak kejadian percikan dan beban lebih diselesaikan diam-diam tanpa dicatat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sanksi disipliner bagi pelapor.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan integritas pelaporan internal dengan tuntutan pencatatan resmi ILO (Bab 16). Sumber: ILO Recording and Notification Report (ILC 90) &amp; LeanSuite (2026).</p>

  <h4>Kesalahan umum</h4>
  <p>Merayakan spanduk 'Nol Kecelakaan' sambil mengabaikan fakta bahwa tidak ada satu pun laporan near-miss masuk selama 6 bulan berturut-turut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Indikator Kinerja Keselamatan Listrik: TRIR, DART, LTIFR, dan Severity Rate</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan perhitungan akurat metrik keselamatan kerja standar OSHA dan internasional beserta keterbatasannya agar statistik tidak disalahartikan.</p>

  <details>
  <summary><h3>A. Rumus dan Contoh Terhitung TRIR Berbasis 200.000 Jam Kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Total Recordable Incident Rate (TRIR) secara benar menggunakan konsistensi populasi pekerja dan jam kerja aktual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kasus recordable menurut OSHA 29 CFR 1904.7 (bukan sekadar P3K)</li>
    <li>Basis standar 200.000 jam (100 pekerja penuh waktu x 40 jam/minggu x 50 minggu)</li>
    <li>Pemakaian jam kerja aktual termasuk lembur, mengecualikan cuti tidak bekerja</li>
    <li>Kesalahan umum: memberi tanda persen pada hasil TRIR</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TRIR = (Jumlah kasus tercatat x 200.000) / Total jam kerja aktual seluruh pekerja pada periode yang sama. Satuan TRIR adalah jumlah kasus per 100 pekerja penuh waktu per tahun (bukan persentase).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung akurat: (1) pastikan lingkup pekerja sama untuk pembilang dan penyebut, (2) masukkan seluruh kasus recordable termasuk fatalitas, hari hilang, dan perawatan medis di luar P3K, (3) untuk TRIR 12 bulan berjalan (rolling), jumlahkan dulu kasus dan jam selama 12 bulan lalu hitung sekali (jangan merata-ratakan 12 nilai TRIR bulanan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kontraktor kelistrikan memiliki 4 kasus recordable dalam setahun dengan total jam kerja aktual 425.030 jam. Maka TRIR = (4 x 200.000) / 425.030 = 800.000 / 425.030 = 1,88 (dilaporkan sebagai 'TRIR 1,88 per 200.000 jam kerja', bukan 1,88 persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penetapan premi asuransi komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi indikator lagging utama yang disandingkan dengan basis 1.000.000 jam di subbab B. Sumber: OSHA 29 CFR 1904.7 &amp; HSECalc / EHS Insight TRIR Guide (2026).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung TRIR bulanan dengan merata-ratakan 12 angka bulanan atau mencampur jumlah kasus situs A dengan total jam kerja kantor pusat.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan DART, LTIR, dan LTIFR (Basis 200.000 vs 1.000.000 Jam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbedaan pengali 200.000 jam (OSHA) dan 1.000.000 jam (internasional/IOGP/GRI) agar perbandingan lintas negara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DART Rate: kasus dengan hari absen, kerja terbatas, atau pindah tugas (basis 200.000)</li>
    <li>LTIR (basis 200.000) versus LTIFR (basis 1.000.000 jam kerja)</li>
    <li>Hubungan konversi eksak: angka per 1.000.000 jam selalu tepat 5 kali angka per 200.000 jam</li>
    <li>Pentingnya selalu menulis basis pengali pada setiap tabel atau grafik laporan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konversi basis laju insiden: LTIFR_1M = (Kasus LTI x 1.000.000) / Jam kerja = 5 x LTIR_200k. Mengabaikan penulisan basis pengali menimbulkan salah tafsir kenaikan 500 persen palsu saat membandingkan laporan antar-cabang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pelaporan lintas standar: (1) identifikasi kriteria kasus (apakah seluruh recordable, DART, atau hanya LTI &gt;= 1 hari kerja hilang), (2) cantumkan eksplisit basis pengali (200.000 atau 1.000.000 jam), (3) konversi terlebih dahulu ke basis yang sama sebelum membandingkan dua organisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu unit mencatat 3 kasus hilang waktu kerja (LTI) dari 250.000 jam kerja aktual. Nilai pada basis OSHA adalah LTIR = (3 x 200.000) / 250.000 = 2,40; sedangkan nilai pada basis internasional adalah LTIFR = (3 x 1.000.000) / 250.000 = 12,00 (tepat 5 x 2,40).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pelaporan keuangan ESG secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pelaporan korporat internasional selaras ILO dan OSHA (Bab 16-17). Sumber: HSECalc TRIR Guide (2026) &amp; EHS Insight (2026).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung TRIR milik perusahaan AS (basis 200.000 jam) dengan LTIFR perusahaan Eropa (basis 1.000.000 jam) tanpa konversi.</p>

  </details>

  <details>
  <summary><h3>C. Tingkat Keparahan (Severity Rate) dan Rata-rata Hari Hilang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur dampak keparahan cedera listrik menggunakan jumlah hari kerja hilang sehingga tidak semua cedera diperlakukan sama bobotnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Severity Rate (SR) = (Total hari kerja hilang x 200.000 atau 1.000.000) / Jam kerja</li>
    <li>Rata-rata hari hilang per kasus LTI untuk membaca keparahan pemulihan</li>
    <li>Alasan mengapa satu cedera luka bakar arc flash berat memiliki dampak jauh di atas kasus ringan</li>
    <li>Pencatatan hari kalender vs hari kerja secara konsisten sesuai aturan pelaporan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Severity Rate mengukur beban keparahan cedera per jam eksposur kerja; dua lokasi dengan nilai LTIFR identik dapat memiliki risiko pemulihan sangat berbeda apabila satu mengalami luka bakar listrik berat berbulan-bulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan hitung: (1) jumlahkan hari absen dari seluruh kasus LTI (mengikuti batas pencatatan 180 hari OSHA bila relevan), (2) terapkan pengali basis jam yang sama dengan LTIFR, (3) hitung rata-rata durasi = total hari hilang / jumlah kasus LTI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dalam 500.000 jam kerja terjadi 2 kasus LTI dengan total 45 hari kerja hilang, maka SR (basis 200.000) = (45 x 200.000) / 500.000 = 18,0 hari hilang per 200.000 jam, dan SR (basis 1.000.000) = 90,0 hari per 1.000.000 jam, dengan rata-rata 22,5 hari hilang per kasus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penetapan santunan cacat permanen.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi metrik frekuensi pada tinjauan manajemen keselamatan (Bab 18). Sumber: ILO Code of Practice (1996) &amp; prinsip statistik OSHA 1904.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kinerja K3 membaik hanya karena jumlah kasus turun dari 3 ke 1 meskipun 1 kasus tersebut berujung rawat inap luka bakar serius.</p>

  </details>

  <details>
  <summary><h3>D. Indikator Lagging versus Leading untuk Pencegahan Kecelakaan Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan pengukuran hasil masa lalu (lagging) dengan indikator pencegahan aktif harian (leading) agar pengelolaan K3 tidak reaktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan indikator lagging: volatil pada jumlah pekerja kecil dan baru naik sesudah celaka</li>
    <li>Contoh leading indicator listrik: % penutupan temuan termografi, % audit LOTO, % respons near-miss</li>
    <li>Contoh leading indicator investigasi: % ketepatan waktu penyelesaian CAPA</li>
    <li>Bahaya menjadikan angka TRIR nol sebagai satu-satunya ukuran keberhasilan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator terdepan (leading indicator) adalah metrik proaktif yang mengukur kualitas pelaksanaan kontrol keselamatan sebelum kecelakaan terjadi; sebaliknya indikator tertinggal (lagging) hanya menghitung kerugian yang sudah telanjur muncul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perancangan dashboard seimbang: (1) pilih maksimal 2-3 indikator lagging (misal TRIR, SIF aktual), (2) pasangkan dengan 4-5 indikator leading berbasis tindakan nyata (rasio respons near-miss &lt;= 48 jam, persentase CAPA selesai tepat waktu, cakupan kalibrasi alat uji), (3) evaluasi keduanya bersama dalam rapat bulanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perusahaan kecil beranggotakan 50 pekerja (100.000 jam/tahun), munculnya 1 kasus saja langsung melompatkan TRIR dari 0,0 menjadi 2,0. Oleh karena itu indikator leading seperti '95 persen temuan termografi kritis selesai diperbaiki dalam 14 hari' jauh lebih bermakna untuk memantau kinerja harian.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain aplikasi dashboard visualisasi data.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem pelaporan near-miss (Bab 14) dengan verifikasi efektivitas CAPA (Bab 19). Sumber: OSHA Interpretation on Small Establishment Rates &amp; NXT KPI Database.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan bonus karyawan semata-mata pada angka TRIR rendah karena berisiko memicu penyembunyian laporan cedera.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Statistik dan Interpretasi Data bagi Manajemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari salah tarik kesimpulan dari fluktuasi angka statistik kecil serta menjaga fokus manajemen pada pengendalian bahaya listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek ukuran sampel kecil pada persentase perubahan tahun ke tahun</li>
    <li>Perbedaan kebetulan statistik vs tren kenaikan risiko sistemik nyata</li>
    <li>Kewajiban menyajikan pembilang (jumlah kasus) dan penyebut (jam kerja) di samping rasio</li>
    <li>Fokus utama tinjauan statistik: mengarahkan tindakan korektif ke area berisiko tertinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Angka rasio keselamatan tanpa konteks jumlah kasus, jam kerja, dan perubahan jumlah pekerja tidak dapat dibandingkan secara adil lintas periode atau antar-unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist penyajian statistik: (1) selalu tampilkan 3 kolom: kasus, jam kerja, dan laju, (2) jelaskan perubahan definisi kasus atau metode catat bila ada, (3) beri narasi singkat mengenai risiko SIF potensial yang mungkin tidak terlihat pada angka TRIR, (4) hindari klaim 'aman total' hanya karena TRIR 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan yang hanya menulis 'TRIR naik 100 persen tahun ini' dapat menyesatkan jika jumlah kasus hanya bergeser dari 1 menjadi 2 pada 200.000 jam kerja; penyajian lengkap harus menuliskan 'TRIR berubah dari 1,0 (1 kasus/200.000 jam) menjadi 2,0 (2 kasus/200.000 jam) dengan rincian dua kasus telah ditutup CAPA'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan regresi Poisson deret waktu lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bagian analisis tren yang jujur dan transparan dalam laporan eksekutif (Bab 19). Sumber: HSECalc TRIR Guide (2026) &amp; OSHA 1904.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan angka aktual jam kerja atau hanya menampilkan grafik batang laju yang skalanya dipotong sehingga menyesatkan pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Standar Pelaporan dan Pencatatan ILO (Code of Practice 1996 dan Konvensi Terkait)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kerangka internasional Organisasi Perburuhan Internasional (ILO) mengenai pencatatan di tingkat perusahaan, notifikasi ke otoritas, dan hak partisipasi pekerja.</p>

  <details>
  <summary><h3>A. Tujuan dan Ruang Lingkup ILO Code of Practice 1996</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kedudukan ILO Code of Practice on Recording and Notification of Occupational Accidents and Diseases (1996) sebagai acuan praktis global.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat dokumen: rekomendasi praktis non-mengikat secara hukum yang melengkapi hukum nasional</li>
    <li>Cakupan luas: semua sektor ekonomi, semua perusahaan, semua status pekerja (termasuk kontrak)</li>
    <li>Prioritas regulasi: aturan nasional yang lebih ketat tetap mengungguli pedoman ILO</li>
    <li>Dua tujuan utama: efektivitas investigasi pencegahan dan keandalan statistik nasional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ILO Code of Practice (1996, ISBN 92-2-109451-0) adalah panduan teknis internasional untuk menyelaraskan pencatatan internal perusahaan dan notifikasi kecelakaan kerja, penyakit akibat kerja, kecelakaan komuter, serta kejadian berbahaya (dangerous occurrences).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip penerapan di organisasi: (1) pastikan sistem pencatatan mencakup pekerja tetap, harian, dan kontraktor, (2) bedakan fungsi 'recording' (pencatatan internal) dari 'notification' (pelaporan ke otoritas berwenang), (3) jadikan data pencatatan sebagai dasar pencegahan bukan sekadar arsip administratif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah proyek pemasangan panel melibatkan 12 teknisi tetap dan 18 kontraktor. Mengikuti cakupan ILO Klausul 1.2.1, insiden percikan listrik yang dialami teknisi kontraktor tetap wajib dicatat dan diinvestigasi setara dengan insiden pekerja tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pasal-pasal undang-undang K3 nasional Indonesia (lihat Bidang 02 Teknik Mesin).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi kerangka internasional yang selaras dengan ketentuan OSHA (Bab 17) dan ISO 45001 (Bab 18). Sumber: ILO Code of Practice (1996), Klausul 1.1-1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecualikan pekerja kontraktor atau tenaga lepas dari daftar pencatatan kecelakaan listrik perusahaan.</p>

  </details>

  <details>
  <summary><h3>B. Pencatatan Internal (Recording) versus Notifikasi Eksternal (Notification)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kejadian yang wajib dilaporkan ke otoritas eksternal dari kejadian yang cukup dicatat dan diinvestigasi secara internal perusahaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan notifikasi ILO: kecelakaan fatal, hilang waktu kerja, dan penyakit dalam daftar nasional</li>
    <li>Cakupan pencatatan internal: seluruh cedera minor, kecelakaan komuter, dan insiden tanpa hilang jam kerja</li>
    <li>Definisi 'dangerous occurrence' (kejadian berbahaya yang mudah dikenali dan berpotensi melukai)</li>
    <li>Penyimpanan arsip catatan perusahaan agar siap diperiksa auditor atau inspektur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Recording adalah proses pendokumentasian internal perusahaan atas setiap insiden dan kejadian berbahaya; Notification adalah penyampaian laporan resmi mengenai peristiwa berat kepada otoritas berwenang sesuai tata cara hukum setempat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks keputusan pelaporan internal/eksternal: (1) cek apakah terjadi fatalitas atau kehilangan waktu kerja -&gt; wajib Notification + Recording, (2) cek apakah terjadi dangerous occurrence listrik (misal ledakan switchgear) -&gt; wajib dicatat dan cek aturan notifikasi setempat, (3) kejadian minor tanpa hilang waktu kerja -&gt; wajib Recording internal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ledakan pendek di kubikel 20 kV tanpa korban jiwa termasuk 'dangerous occurrence' (kejadian berbahaya) menurut definisi ILO Klausul 1.3.1 sehingga wajib dicatat lengkap di tingkat perusahaan dan diselidiki akar penyebabnya meskipun tidak ada hari kerja yang hilang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menetapkan batas denda atau tenggat waktu negara tertentu (lihat contoh OSHA di Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem pelaporan near-miss (Bab 14) ke kewajiban tata kelola dokumen eksternal. Sumber: ILO Code of Practice (1996), Klausul 1.2.3-1.3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat kecelakaan yang membuat pekerja izin tidak masuk lebih dari 3 hari sehingga seluruh tren gangguan minor hilang.</p>

  </details>

  <details>
  <summary><h3>C. Keterkaitan Konvensi ILO No. 155, No. 121, dan No. 160</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami fondasi konvensi internasional yang mendasari kewajiban investigasi, statistik cedera, serta pelaporan kecelakaan kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi ILO No. 155 (1981): kebijakan nasional K3 dan publikasi tahunan data kecelakaan</li>
    <li>Konvensi ILO No. 121 (1964): definisi kecelakaan/penyakit terkait kompensasi dan pencegahan</li>
    <li>Konvensi ILO No. 160 (1985): penyusunan statistik cedera kerja yang dapat dibandingkan</li>
    <li>Hubungan ketiganya dengan penghapusan masalah under-reporting global</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga konvensi utama ILO saling melengkapi: No. 155 mengatur kebijakan dan keselamatan kerja, No. 121 mengatur cakupan pengakuan cedera/penyakit, dan No. 160 mengatur standardisasi pengumpulan statistik tenaga kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penerjemahan ke kebijakan perusahaan: (1) dokumentasikan definisi jelas tiap jenis cedera listrik agar seragam sepanjang tahun, (2) laporkan ringkasan statistik tahunan secara transparan, (3) selaraskan formulir investigasi agar memuat kolom data yang dibutuhkan untuk statistik nasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan memetakan kode penyebab kecelakaan listrik (misal kontak langsung, busur api, sengatan tidak langsung) secara konsisten di formulir internal, laporan tahunan perusahaan langsung memenuhi format kompilasi statistik ILO tanpa perlu entri ulang manual.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses ratifikasi politik perjanjian internasional oleh parlemen.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan konteks sejarah dan standar global bagi sistem laporan akhir (Bab 19). Sumber: ILO ILC 90 Report V(1) — Recording and notification of occupational accidents and diseases.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah-ubah definisi kategori kecelakaan setiap tahun sehingga statistik multi-tahun tidak dapat dibandingkan.</p>

  </details>

  <details>
  <summary><h3>D. Hak Partisipasi Perwakilan Pekerja dalam Investigasi ILO</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rekomendasi ILO mengenai hak, fasilitas, dan alokasi waktu perwakilan pekerja untuk terlibat aktif dalam investigasi kecelakaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hak pekerja berpartisipasi tanpa pemotongan upah selama proses investigasi</li>
    <li>Akses informasi hasil investigasi dan laporan tindakan korektif</li>
    <li>Peran perwakilan pekerja menjaga keseimbangan sudut pandang operasional lapangan</li>
    <li>Perlindungan dari tindakan balasan (non-retaliation) bagi saksi dan pelapor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut prinsip ILO (1996), perwakilan pekerja harus memiliki hak, fasilitas, dan waktu kerja yang diperlukan tanpa kehilangan upah untuk berpartisipasi dalam investigasi kecelakaan di tempat kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah implementasi: (1) undang perwakilan pekerja atau anggota komite K3 sejak tahap inspeksi TKP, (2) berikan akses yang sama terhadap dokumen kronologi dan foto panel, (3) jadwalkan sesi investigasi di dalam jam kerja berbayar, (4) sebarkan ringkasan hasil akhir secara terbuka kepada seluruh kru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jadwal tim investigasi 4 hari pasca insiden panel distribusi, 1 teknisi senior sebagai perwakilan pekerja dibebaskan dari jadwal pemeliharaan rutin dengan gaji penuh agar dapat mendampingi wawancara saksi dan memverifikasi realisme tindakan korektif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perundingan serikat pekerja di luar ranah K3.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat validitas wawancara (Bab 5) dan persyaratan partisipasi pekerja ISO 45001:2018 Klausul 5.4 (Bab 18). Sumber: ILO Code of Practice (1996) &amp; ISO 45001:2018 Klausul 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan investigasi secara tertutup hanya di jajaran manajer sehingga kru listrik mencurigai adanya rekayasa kesimpulan.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Data Minimum pada Formulir Pencatatan Kecelakaan Versi ILO</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan formulir pencatatan insiden listrik perusahaan memuat seluruh elemen data inti yang dianjurkan ILO agar siap diaudit dan dianalisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas lokasi, unit usaha, dan waktu kejadian yang presisi</li>
    <li>Karakteristik pekerja: usia, jenis kelamin, pekerjaan, status kontrak, lama kerja</li>
    <li>Rincian kejadian: jenis kontak energi, bagian tubuh terdampak, peralatan sumber</li>
    <li>Tindakan darurat, durasi hari hilang, serta ringkasan faktor kausal dan CAPA</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Formulir pencatatan terstandar adalah tulang punggung basis data K3 perusahaan yang memungkinkan penyaringan lintas parameter (misal tingkat kejadian berdasarkan usia kerja &lt; 1 tahun vs &gt; 5 tahun).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit formulir: (1) periksa apakah kolom 'status kontrak' dan 'lama bertugas' tersedia, (2) pastikan ada pembedaan jelas antara 'agen penyebab' (misal panel 380 V) dan 'tipe kontak' (misal kontak langsung vs arc flash), (3) sertakan estimasi hari kalender hilang untuk konsistensi statistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analisis 30 catatan kecelakaan listrik berformat ILO menunjukkan bahwa 60 persen kasus (18 dari 30) terjadi pada teknisi dengan masa kerja di situs tersebut kurang dari 12 bulan. Temuan berbasis data ini memicu penguatan program orientasi dan pendampingan teknis tahun pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas formulir spesifik kementerian tenaga kerja Indonesia (Bidang 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan struktur data bagi templat laporan investigasi di Bab 19. Sumber: ILO Code of Practice (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan formulir singkat berisi hanya satu kotak 'Kronologi' tanpa kolom terstruktur untuk analisis statistik tahunan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Standar Investigasi dan Pelaporan OSHA (29 CFR 1904 dan Panduan 2015)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas aturan pelaporan insiden berat OSHA 29 CFR 1904.39, kriteria pencatatan 1904.7, serta pedoman teknis investigasi kecelakaan OSHA tahun 2015.</p>

  <details>
  <summary><h3>A. Aturan Pelaporan Insiden Berat OSHA 29 CFR 1904.39 (8 Jam dan 24 Jam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai tenggat waktu pelaporan wajib kepada OSHA untuk fatalitas, rawat inap, amputasi, dan kehilangan mata akibat insiden kelistrikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fatalitas terkait kerja: wajib dilaporkan dalam 8 jam sejak kematian diketahui (jika terjadi dalam 30 hari)</li>
    <li>Rawat inap (in-patient hospitalization), amputasi, atau kehilangan mata: wajib dilaporkan dalam 24 jam</li>
    <li>Definisi rawat inap: penerimaan resmi untuk perawatan/terapi (observasi atau UGD saja tidak wajib lapor)</li>
    <li>Saluran laporan: kantor area OSHA, hotline 1-800-321-6742, atau formulir daring osha.gov</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peraturan 29 CFR 1904.39 berlaku bagi seluruh pemberi kerja di bawah yurisdiksi OSHA, termasuk perusahaan yang biasanya dikecualikan dari pencatatan rutin tahunan karena ukuran pekerja kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur eskalasi cepat internal: (1) tetapkan penanggung jawab pelaporan beserta cadangan untuk kerja akhir pekan/malam, (2) jalankan penghitung mundur internal yang lebih ketat (misal 4 jam untuk fatalitas, 12 jam untuk rawat inap) sejak pemberitahuan diterima, (3) laporkan fakta yang diketahui tanpa menunggu laporan investigasi akhir selesai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang teknisi tersengat listrik pada tanggal 1 Agustus dan baru meninggal di rumah sakit pada tanggal 20 Agustus (selisih 19 hari, masih di dalam batas 30 hari), perusahaan wajib melapor ke OSHA dalam waktu 8 jam sejak manajemen mengetahui kabar kematian tersebut (kecuali sudah dilaporkan sebelumnya saat rawat inap).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti ketentuan hukum negara di luar Amerika Serikat; digunakan sebagai tolok ukur standar industri global.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan klasifikasi keparahan di Bab 1 dan pelaporan ILO di Bab 16. Sumber: OSHA 29 CFR 1904.39 &amp; osha.gov/report.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda laporan fatalitas hingga hasil investigasi akar penyebab selesai padahal arloji 8 jam sudah mulai berjalan sejak kematian diketahui.</p>

  </details>

  <details>
  <summary><h3>B. Rincian Informasi Wajib Saat Menyampaikan Laporan 1904.39</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan lembar fakta standar agar petugas pelapor dapat memberikan delapan elemen data wajib kepada OSHA secara tepat tanpa kepanikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nama perusahaan/lokasi usaha dan alamat pasti tempat insiden listrik</li>
    <li>Tanggal dan waktu kejadian serta jenis peristiwa (fatalitas/rawat inap/amputasi)</li>
    <li>Jumlah dan nama pekerja terdampak</li>
    <li>Nama serta nomor telepon narahubung dan deskripsi singkat kejadian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Delapan elemen informasi wajib 29 CFR 1904.39(b)(2) memastikan laporan awal langsung dapat diverifikasi dan ditindaklanjuti tanpa memperlambat penentuan apakah diperlukan inspeksi lapangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kesiapan pelaporan: (1) simpan templat satu halaman berisi 8 kolom data tersebut di pos komando K3, (2) lengkapi setiap kolom dengan fakta singkat objektif tanpa spekulasi akar penyebab, (3) catat nomor referensi penerimaan laporan dari OSHA beserta jam penyampaian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus rawat inap akibat luka bakar arc flash pada satu teknisi, deskripsi singkat yang objektif berbunyi: 'Pada pukul 10:15, seorang teknisi mengalami luka bakar saat melakukan pemeriksaan panel distribusi 480 V dan dirujuk untuk rawat inap di RS Umum setempat.'</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata cara pengajuan banding atas surat tilang (citation) OSHA.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dokumen bukti awal yang dilampirkan dalam arsip laporan akhir (Bab 19). Sumber: OSHA 29 CFR 1904.39(b)(2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyampaikan dugaan spekulatif seperti 'karena korban melanggar aturan' dalam laporan awal telepon kepada regulator.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria Pencatatan Kasus OSHA 29 CFR 1904.7 (OSHA 300 Log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan secara tepat kapan suatu cedera listrik harus dicatat pada OSHA 300 Log guna menjaga keakuratan angka TRIR perusahaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam pemicu pencatatan: kematian, hari absen, kerja terbatas/pindah tugas, perawatan medis di luar P3K, hilang kesadaran, diagnosis signifikan dokter</li>
    <li>Perbedaan jelas perawatan pertolongan pertama (first aid) vs perawatan medis lanjutan</li>
    <li>Kewajiban mencatat kejadian hilang kesadaran sejenak akibat sengatan listrik</li>
    <li>Aturan siapa yang mencatat: perusahaan yang mengawasi kerja harian pekerja kontrak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut 29 CFR 1904.7, cedera akibat sengatan listrik yang menyebabkan pekerja pingsan (loss of consciousness) meskipun hanya beberapa detik dan tidak memerlukan rawat inap tetap wajib dicatat sebagai kasus recordable di OSHA 300 Log.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist penentuan recordability: (1) apakah terkait pekerjaan? (2) apakah kasus baru atau perburukan signifikan? (3) apakah memenuhi salah satu dari 6 pemicu 1904.7? (4) bila ya, catat dalam 7 hari kalender sejak informasi diterima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang pekerja terkena sengatan 120 V, terjatuh, tidak sadarkan diri selama 15 detik, lalu pulih tanpa luka luar dan hanya diberi pemeriksaan observasi di klinik. Karena terjadi 'loss of consciousness', kasus ini WAJIB masuk OSHA 300 Log dan ikut dihitung ke dalam angka TRIR.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup seluruh daftar panjang prosedur P3K menurut 1904.7(b)(5)(ii).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penentu pembilang resmi pada rumus TRIR di Bab 15. Sumber: OSHA 29 CFR 1904.7 &amp; EHS Insight TRIR Guide (2026).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencatatan kejadian pingsan singkat karena mengira korban 'hanya kaget dan sudah kembali bekerja siang harinya'.</p>

  </details>

  <details>
  <summary><h3>D. Pendalaman OSHA Incident Investigations Guide (Desember 2015)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan lima lampiran praktis (Appendix A sampai E) dari panduan resmi OSHA 2015 sebagai perangkat kerja lapangan tim investigasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Appendix A: formulir investigasi insiden terpadu untuk semua tahap</li>
    <li>Appendix B: isi tas perlengkapan investigator (Incident Investigator's Kit)</li>
    <li>Appendix C &amp; D: tips foto/video dan teknik sketsa pengukuran TKP</li>
    <li>Appendix E: daftar periksa informasi komprehensif yang perlu dikumpulkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panduan OSHA IncInvGuide4Empl (Desember 2015) adalah rujukan terbuka berformat praktis yang merangkum proses empat tahap investigasi agar dapat diterapkan baik oleh perusahaan kecil maupun fasilitas industri besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tas kit investigasi kelistrikan adaptasi Appendix B: (1) pita barikade non-konduktif dan tag pengunci area, (2) kamera digital berstempel waktu + penggaris skala, (3) senter LED, pita ukur non-logam, papan jalan, formulir wawancara, (4) sarung tangan bersih untuk pengamanan barang bukti dan kantong segel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tim harus berangkat menyelidiki gangguan gardu terpencil dalam 30 menit, memiliki tas kit pra-kemas lengkap berisi penggaris skala, pita ukur fiberglass (bukan baja konduktif!), dan tag bukti mengurangi risiko kegagalan dokumentasi TKP di menit pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan peralatan detektor tegangan dan APD kerja listrik yang diatur di Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pelaksanaan praktis Bab 3 (TKP) dan Bab 5 (wawancara). Sumber: OSHA Incident Investigations: A Guide for Employers (December 2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Membawa pita ukur baja konduktif terbuka saat memetakan jarak di sekitar panel listrik.</p>

  </details>

  <details>
  <summary><h3>E. Pelajaran Umum dari Statistik Risiko OSHA untuk Fokus Pencegahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pemahaman tentang batasan data OSHA agar manajemen tetap memprioritaskan pengendalian bahaya berenergi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catatan OSHA tentang volatilitas angka pada usaha kecil</li>
    <li>Alasan melarang program insentif yang menghambat pelaporan cedera</li>
    <li>Integrasi temuan investigasi OSHA dengan pembaruan program K3 tahunan</li>
    <li>Perbandingan kewajiban pelaporan OSHA terhadap standar internasional ILO</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Salah satu prinsip kunci OSHA adalah angka kecelakaan rendah tidak boleh dicapai dengan cara menekan keberanian pekerja melapor; kualitas tindakan korektif dan kontrol bahaya fisik lebih penting dari angka kosmetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan cepat pelaporan: (1) fatalitas OSHA = 8 jam (kematian &lt;= 30 hari), (2) rawat inap/amputasi/hilang mata OSHA = 24 jam, (3) ILO 1996 menekankan cakupan luas semua pekerja dan dangerous occurrence sesuai ketentuan hukum nasional masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim kontraktor pernah memberi bonus bulanan 'tanpa catatan medis'. Akibatnya pekerja menyembunyikan luka bakar ringan di jari hingga terjadi infeksi berat; praktik tersebut melanggar semangat pelaporan transparan OSHA maupun ILO.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas besarnya tarif denda tahunan OSHA yang dapat berubah melalui penyesuaian inflasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 15 (indikator), Bab 16 (ILO), dan sistem perbaikan berkelanjutan Bab 18. Sumber: OSHA 29 CFR 1904 &amp; OSHA Report a Fatality Guide.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan aturan pelaporan 24 jam OSHA dengan kewajiban hukum nasional Indonesia tanpa memverifikasi regulasi lokal di Bidang 02.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Integrasi Investigasi dengan Sistem Manajemen K3 ISO 45001:2018 Klausul 10.2</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan bagaimana investigasi kecelakaan listrik terhubung langsung dengan siklus perbaikan berkelanjutan pada standar sistem manajemen K3 internasional ISO 45001:2018.</p>

  <details>
  <summary><h3>A. Persyaratan Inti Klausul 10.2: Reaksi Cepat, Investigasi, dan Evaluasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan kewajiban sekuensial organisasi ketika insiden listrik atau ketidaksesuaian (nonconformity) K3 terjadi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi tepat waktu: kendalikan insiden, tangani konsekuensi darurat</li>
    <li>Evaluasi perlunya tindakan korektif untuk menghilangkan akar penyebab</li>
    <li>Keterlibatan aktif pekerja (Klausul 5.4) dan pihak berkepentingan relevan</li>
    <li>Pencarian ketidaksesuaian serupa di tempat lain (potensi pengulangan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klausul 10.2 ISO 45001:2018 memisahkan 'correction' (koreksi cepat untuk mengendalikan kejadian saat itu) dari 'corrective action' (tindakan korektif untuk menyingkirkan akar penyebab agar kejadian tidak terulang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist kepatuhan Klausul 10.2: (1) catat tindakan penanggulangan darurat awal, (2) lakukan investigasi RCA bersama pekerja, (3) dokumentasikan hasil cek apakah ada panel lain berisiko sama, (4) tentukan tindakan korektif yang proporsional terhadap potensi dampak insiden.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Koreksi cepat: mengganti kabel kontrol yang hangus agar mesin bisa menyala kembali. Tindakan korektif sesuai Klausul 10.2: memasang pelindung tepi tajam (grommet) di seluruh jalur panel sejenis dan menambahkan inspeksi tepi tajam pada spesifikasi penerimaan panel baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keseluruhan klausul ISO 45001 (misal konteks organisasi Klausul 4 atau audit eksternal sertifikasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh temuan Bab 6 sampai Bab 12 ke tata kelola resmi manajemen K3. Sumber: ISO 45001:2018 Klausul 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penggantian komponen yang rusak (correction) sudah memenuhi kewajiban tindakan korektif tanpa menyelidiki akar penyebabnya.</p>

  </details>

  <details>
  <summary><h3>B. Peninjauan Ulang Penilaian Risiko (Klausul 6.1) Pasca Insiden</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin setiap kecelakaan atau near-miss listrik memicu pembaruan matriks identifikasi bahaya dan penilaian risiko (HIRADC) yang sudah ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kecelakaan adalah bukti nyata bahwa estimasi risiko lama meleset</li>
    <li>Pembaruan skor peluang dan tingkat keparahan berbasis bukti insiden</li>
    <li>Penilaian risiko baru sebelum tindakan korektif berisiko dijalankan (pre-implementation check)</li>
    <li>Pencatatan perubahan pada dokumen registrasi risiko situs</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peninjauan ulang penilaian risiko memastikan organisasi tidak mempertahankan angka risiko 'rendah' di atas kertas ketika kenyataan lapangan baru saja membuktikan bahaya listrik berpotensi fatal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembaruan HIRADC: (1) tarik dokumen penilaian risiko terkait tugas yang sedang dikerjakan saat insiden, (2) bandingkan bahaya yang tercantum dengan mekanisme insiden aktual, (3) perbarui kontrol yang terbukti gagal serta skor risiko residualnya, (4) verifikasi bahwa modifikasi alat baru tidak melahirkan bahaya baru (misal ruang gerak makin sempit).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum kejadian, pekerjaan inspeksi panel terdaftar 'risiko sedang' dengan asumsi pintu selalu tertutup. Sesudah ditemukan pintu harus dibuka untuk inspeksi termografi, tim memperbarui penilaian risiko menjadi 'tinggi' dan mengkaji pemasangan jendela IR sebagai kontrol rekayasa baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus penentuan skor 5x5 secara umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil investigasi dengan pencegahan proaktif sebelum pekerjaan berikutnya. Sumber: ISO 45001:2018 Klausul 6.1.2 &amp; 10.2(c)(e).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup laporan investigasi tanpa pernah menyentuh atau merevisi tabel penilaian risiko yang sudah berdebu sejak dua tahun lalu.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan Hierarki Pengendalian (Klausul 8.1.2) dan MOC (Klausul 8.1.3)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tindakan korektif mengikuti urutan efektivitas tertinggi serta mengelola risiko perubahan sebelum modifikasi dipasang permanen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima tingkat hierarki: Eliminasi, Substitusi, Rekayasa, Administrasi, APD</li>
    <li>Mengapa pelatihan dan peringatan tempel tidak boleh menjadi solusi tunggal</li>
    <li>Penerapan Management of Change (MOC) saat memodifikasi panel atau skema proteksi</li>
    <li>Pembaruan SLD dan dokumen teknis bersamaan dengan pelaksanaan perubahan fisik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki pengendalian ISO 45001 mewajibkan pemilihan kontrol mulai dari yang paling andal menghilangkan bahaya fisik di sumbernya, bukan langsung turun ke perubahan perilaku pekerja atau APD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji prioritas CAPA: (1) bisakah energi dihilangkan saat kerja (de-energisasi/isolasi)?, (2) bisakah tegangan/energi busur diturunkan (substitusi)?, (3) bisakah dipasang sekat/interlock/jendela IR (rekayasa)?, (4) baru lengkapi dengan SOP, pelatihan, dan APD sebagai lapis cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengatasi risiko kontak tangan pada busbar terbuka di dalam panel: solusi tingkat lemah = memasang stiker 'Awas Listrik'; solusi tingkat kuat = memasang penutup transparan polikarbonat ber-IPXXB (rekayasa) dan mengintegrasikan perubahan itu dalam prosedur MOC agar SLD dan instruksi perawatan ikut diperbarui.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang perhitungan desain busbar atau selektivitas proteksi (lihat Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan bobot kualitas rekomendasi CAPA pada Bab 19. Sumber: ISO 45001:2018 Klausul 8.1.2, 8.1.3, dan 10.2(d).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang modifikasi pengkabelan tambahan pasca kecelakaan tanpa melalui proses MOC sehingga justru memicu insiden baru.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi Efektivitas Tindakan Korektif (Effectiveness Review)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tindakan perbaikan yang telah selesai dilaksanakan benar-benar berhasil menutup akar penyebab di lapangan dalam jangka menengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan 'implementation check' (sudah dipasang) vs 'effectiveness check' (berhasil bekerja)</li>
    <li>Jangka waktu ideal uji efektivitas: 30, 60, atau 90 hari sesudah implementasi</li>
    <li>Metode verifikasi nyata: observasi lapangan, uji fisik, wawancara acak, cek tren near-miss</li>
    <li>Aturan pembukaan kembali (re-open) CAPA jika akar masalah kembali muncul</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan efektivitas adalah verifikasi berbasis bukti setelah masa uji coba bahwa akar penyebab benar-benar hilang dan perilaku/kondisi aman bertahan konsisten tanpa pengawasan terus-menerus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur review 90 hari: (1) jadwalkan tanggal audit efektivitas tepat saat CAPA ditetapkan, (2) pilih metrik lulus yang objektif (misal '100 persen dari 5 inspeksi acak menunjukkan pintu terkunci dan tester diuji'), (3) dokumentasikan bukti foto atau log pengujian, (4) tandai 'Closed - Effective' hanya setelah kriteria lulus terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan mewajibkan pengisian kartu uji live-dead-live sebelum kerja panel. Pada hari ke-1 semua teknisi patuh (implemented). Saat audit efektivitas hari ke-60, ditemukan 2 dari 5 tim melewati uji karena baterai tester habis; CAPA dibuka kembali dan dilengkapi penyediaan stasiun cek baterai di ruang kontrol.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar audit sertifikasi eksternal pihak ketiga.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus penuh Klausul 10.2(f) pada sistem pelacakan CAPA di Bab 19. Sumber: ISO 45001:2018 Klausul 10.2(f).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menutup tiket CAPA selamanya tepat pada hari dokumen SOP baru ditandatangani tanpa memeriksa apakah SOP itu benar-benar dipakai di lapangan.</p>

  </details>

  <details>
  <summary><h3>E. Retensi Informasi Terdokumentasi dan Komunikasi Hasil Pembelajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola pengarsipan bukti investigasi dan penyebarluasan pelajaran keselamatan agar manfaat investigasi menjangkau seluruh unit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua rekaman wajib ISO 45001: sifat insiden &amp; tindakan yang diambil, serta hasil efektivitasnya</li>
    <li>Pengendalian versi, masa simpan arsip, dan perlindungan kerahasiaan medis</li>
    <li>Komunikasi dua arah hasil investigasi kepada pekerja dan perwakilan pekerja</li>
    <li>Penerjemahan laporan panjang menjadi satu halaman Safety Lesson Learned</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Informasi terdokumentasi wajib dipertahankan sebagai bukti bahwa organisasi benar-benar belajar dari kegagalan dan memverifikasi efektivitas perbaikannya, bukan sekadar memenuhi tumpukan kertas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Distribusi pembelajaran: (1) terbitkan ringkasan 1 halaman anonim (Safety Alert) dalam 3 sampai 7 hari untuk ancaman mendesak, (2) bahas dalam pertemuan toolbox meeting lintas shift, (3) simpan berkas lengkap beserta foto mentah dan log SCADA di repositori terkendali dengan akses berbasis peran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik dengan 4 lini produksi menerbitkan satu lembar 'Safety Lesson Learned' bergambar foto baut kendur dan suhu termografi untuk dibahas selama 10 menit pada apel pagi semua shift. Cara ini menyebarkan inti pencegahan jauh lebih efektif daripada menaruh laporan 40 halaman di laci kantor K3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas retensi arsip pajak atau keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup tata kelola dokumen untuk penyusunan laporan investigasi di Bab 19. Sumber: ISO 45001:2018 Klausul 7.5 dan 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil investigasi secara rahasia hanya untuk manajer senior sehingga teknisi di lapangan tidak pernah tahu apa yang diperbaiki.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Penyusunan Laporan Investigasi, Tindakan Korektif (CAPA), dan Verifikasi Efektivitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penulisan laporan investigasi teknis yang ringkas, faktual, dan dapat ditindaklanjuti, lengkap dengan tabel pelacakan tindakan korektif (CAPA) yang terukur.</p>

  <details>
  <summary><h3>A. Anatomi Baku Laporan Investigasi Kecelakaan Listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur laporan yang sistematis agar pembaca eksekutif maupun insinyur teknis langsung menemukan fakta kunci dan rekomendasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan eksekutif 1 halaman: apa yang terjadi, akar penyebab, prioritas CAPA</li>
    <li>Data umum insiden, lokasi, peralatan, kronologi garis waktu, dan diagram ECFC</li>
    <li>Hasil analisis RCA (5-Why / Fishbone / Barrier / HFACS) dan ringkasan bukti fisik</li>
    <li>Lampiran terkendali: indeks foto, log SCADA, sketsa TKP, dan catatan wawancara anonim</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur laporan yang baik menerapkan prinsip piramida terbalik: kesimpulan utama dan rekomendasi tindakan diletakkan di halaman depan (ringkasan eksekutif), sementara seluruh bukti mentah dan penurunan analisis disusun rapi pada bab inti dan lampiran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penulisan teknis: (1) gunakan kalimat aktif, singkat, dan netral tanpa istilah menghakimi, (2) rujuk setiap angka penting ke kode sumber bukti (misal Foto-04, Log-SOE-1), (3) jaga konsistensi istilah dan satuan (V, A, kA, ms, C) dari awal sampai akhir, (4) beri nomor versi dan daftar tanda tangan peninjau.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan 12 halaman inti ditambah lampiran bukti terindeks jauh lebih efektif dibaca manajemen dibanding laporan 60 halaman penuh narasi wawancara mentah tanpa ringkasan eksekutif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan dokumen tuntutan hukum pengadilan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan semua hasil keluaran Bab 3 sampai Bab 18 menjadi satu dokumen resmi. Sumber: OSHA Incident Investigations Guide (2015), Step 4 &amp; ILO Code of Practice (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis laporan yang mencampurkan kronologi, opini pribadi, dan rekomendasi dalam satu blok paragraf panjang tanpa judul pemisah.</p>

  </details>

  <details>
  <summary><h3>B. Merumuskan Tindakan Korektif SMART yang Berorientasi Sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah akar penyebab menjadi tugas perbaikan konkret yang jelas pemiliknya, target hasilnya, dan batas waktu penyelesaiannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria SMART: Spesifik, Terukur (Measurable), Dapat dicapai, Relevan, Berbatas waktu</li>
    <li>Pemetaan langsung 1-ke-1 antara setiap akar penyebab dan minimal satu CAPA</li>
    <li>Satu nama pemilik tunggal per tindakan (hindari pemilik kabur 'tim' atau 'semua')</li>
    <li>Pencantuman bukti penyelesaian wajib yang harus diunggah sebelum ditutup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CAPA yang dapat diaudit tidak pernah memakai kata kerja kabur seperti 'meningkatkan kesadaran' atau 'sosialisasikan lagi', melainkan menyebut perubahan konkret, lokasi pasti, penanggung jawab tunggal, dan bukti verifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format kalimat CAPA SMART: [Kata kerja aksi] + [Objek &amp; lokasi spesifik] + [Target kuantitatif] + [Pemilik tunggal] + [Tenggat tanggal] + [Bukti verifikasi].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan rumusan buruk 'Tingkatkan disiplin inspeksi panel (Tim K3, segera)' dengan rumusan SMART 'Tambahkan pemeriksaan torsi sambungan busbar 35 Nm dan foto termografi ke jadwal PM kuartalan untuk 14 panel MDP/SDP di CMMS; pemilik: Kepala Pemeliharaan; tenggat: 30 hari; bukti: tangkapan layar jadwal CMMS aktif &amp; 14 lembar hasil inspeksi perdana.'</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak manajemen proyek berbayar.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan kualitas luaran dari Bab 7 (5-Why), Bab 10 (unsafe condition), dan Bab 18 (hierarki kontrol). Sumber: ISO 45001:2018 Klausul 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat 10 rekomendasi bernada imbauan 'peringatkan pekerja' dan tidak ada satu pun perbaikan rekayasa fisik atau prosedur.</p>

  </details>

  <details>
  <summary><h3>C. Pelacakan Status CAPA, Pengendalian Tenggat, dan Eskalasi Keterlambatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola papan pelacakan tindakan korektif lintas departemen agar rekomendasi mahal atau kompleks tidak terbengkalai sesudah laporan selesai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat status baku: Terbuka (Open), Berjalan (In Progress), Menunggu Verifikasi, Ditutup Efektif</li>
    <li>Tenggat proporsional: jangka pendek (&lt;= 7 hari), menengah (30 hari), jangka panjang (90 hari)</li>
    <li>Mekanisme eskalasi otomatis bila tindakan melewati tenggat &gt; 7 hari</li>
    <li>Aturan penundaan resmi: wajib persetujuan tertulis dan kontrol kompensasi sementara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat penutupan tepat waktu (On-Time Closure Rate) = (jumlah CAPA selesai &lt;= tenggat / total CAPA jatuh tempo) x 100 persen; angka di bawah 85 persen menandakan risiko pengulangan insiden tetap tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tata kelola bulanan: (1) tinjau seluruh daftar CAPA terbuka pada rapat K3 bulanan, (2) soroti berwarna merah setiap item yang melewati tenggat atau berstatus SIF, (3) minta rencana pemulihan bila ada kendala pengadaan suku cadang, (4) terapkan kontrol sementara selama perbaikan permanen belum terpasang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 tindakan CAPA yang jatuh tempo dalam kuartal ini, 17 selesai tepat waktu dan 3 terlambat karena inden interlock pabrikan. On-Time Closure Rate = (17/20) x 100 persen = 85 persen; untuk 3 panel yang menunggu interlock, dipasang pengunci gembok tambahan sebagai kontrol sementara terdokumentasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alur persetujuan anggaran belanja modal (CAPEX) perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi indikator terdepan (leading indicator) yang dipantau di Bab 15. Sumber: ISO 45001:2018 Klausul 10.2 &amp; NXT KPI Reference.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup tiket CAPA begitu barang dipesan ke bagian pembelian (PO terbit) padahal interlock belum terpasang di panel.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun Ringkasan Pembelajaran (Safety Alert / Flash Report) 24-72 Jam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyebarkan peringatan bahaya teknis cepat ke seluruh pekerja tanpa membocorkan identitas korban atau menyebarkan spekulasi dini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan Safety Flash: mencegah kecelakaan serupa di lokasi lain sambil investigasi penuh berjalan</li>
    <li>Batasan isi: fakta dasar, bahaya teridentifikasi, dan tindakan pencegahan segera</li>
    <li>Prinsip anonimisasi identitas korban dan saksi</li>
    <li>Pembaruan (Final Safety Bulletin) setelah akar penyebab resmi terkonfirmasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Safety Flash adalah buletin satu halaman yang diterbitkan dalam 24 hingga 72 jam pasca insiden listrik serius untuk memperingatkan rekan kerja mengenai bahaya langsung tanpa menunggu laporan akhir selesai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur 4 kotak Safety Flash: (1) Apa yang terjadi (2 kalimat faktual), (2) Mengapa perlu diwaspadai sekarang (bahaya energi/peralatan), (3) Apa yang wajib Anda lakukan hari ini (3 poin tindakan segera), (4) Foto ilustrasi kondisi aman vs bahaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua jam setelah ditemukan sebuah tipe konektor cepat panel yang retak dan memicu busur, pengawas menyebarkan Safety Flash berisi foto retakan dan instruksi inspeksi visual sebelum penormalan ke 5 gedung lain; dalam 1 hari ditemukan 2 konektor retak serupa sebelum sempat memicu insiden kedua.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas siaran pers komunikasi publik eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kecepatan pengendalian dampak sesuai ISO 45001 Klausul 10.2(a). Sumber: ISO 45001:2018 Klausul 10.2 &amp; OSHA Guide (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan nama korban atau kalimat 'diduga karena kelalaian pribadi' di dalam buletin peringatan cepat.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Mutu Akhir Laporan Investigasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan audit independen terakhir terhadap draf laporan sebelum tanda tangan pengesahan pimpinan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan bukti pendukung bagi setiap pernyataan kausal</li>
    <li>Kesesuaian batas cakupan dan konsistensi satuan serta stempel waktu</li>
    <li>Ketiadaan kalimat bias, tudingan pribadi, atau rekomendasi kabur</li>
    <li>Kejelasan tanggal audit efektivitas untuk setiap tindakan CAPA utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa mutu akhir berfungsi sebagai gerbang kendali terakhir agar dokumen laporan yang diterbitkan siap digunakan oleh tim teknik, manajemen puncak, maupun auditor eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Enam pertanyaan lolos uji: (1) apakah kronologi tervalidasi bukti fisik dan log digital?, (2) apakah setiap akar penyebab lulus uji baca balik?, (3) apakah faktor laten organisasi sudah dievaluasi?, (4) apakah ada pemeriksaan aset sejenis (extent of condition)?, (5) apakah semua CAPA memenuhi SMART dan memiliki pemilik tunggal?, (6) apakah bahasa bebas dari blame culture?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila 1 dari 6 pertanyaan masih bernilai 'tidak', laporan berstatus 'Draf - Perlu Revisi' dan dikembalikan ke tim investigasi untuk dilengkapi dalam 48 jam sebelum ditandatangani pimpinan situs.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tanda tangan elektronik tersertifikasi hukum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menerapkan seluruh tahapan pada studi kasus penuh di Bab 20. Sumber: OSHA Incident Investigations Guide (2015) &amp; ISO 45001:2018.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengesahkan laporan terburu-buru demi memenuhi tenggat waktu rapat direksi padahal lampiran log relai belum selesai dievaluasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu Investigasi Kecelakaan Listrik dari TKP hingga Penutupan CAPA</h2></summary>

<p><strong>Catatan:</strong> Bab penutup memadukan seluruh metode dalam buku ini—pengamanan TKP, garis waktu, ECFC, 5-Why, Fishbone 6M, Barrier/Change Analysis, HFACS, pelaporan ILO/OSHA, serta CAPA—pada satu kasus terintegrasi.</p>

  <details>
  <summary><h3>A. Skenario Kasus, Respons Darurat, dan Pengamanan TKP Panel SDP 400 V</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kronologi awal dan tindakan pengamanan TKP pada insiden arc flash dan sengatan ringan saat perawatan panel sub-distribusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latar: gedung produksi 24 jam, panel SDP-3 (400 V AC, feeder 250 A)</li>
    <li>Kejadian: percikan busur saat teknisi kontraktor mengencangkan lug fasa S pada kondisi diduga mati</li>
    <li>Pengamanan area, verifikasi energi nol dari sumber utama dan tie-breaker</li>
    <li>Pembekuan posisi sakelar, foto berjenjang 3 lapis, dan pengamanan alat bukti (kunci pas &amp; SLD)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam studi kasus ini, dua pekerja mengalami cedera (1 luka bakar derajat ringan membutuhkan perawatan medis di luar P3K sehingga recordable, 1 tidak cedera) dan satu panel mengalami kerusakan busbar; karena berpotensi fatal (SIF), investigasi penuh lintas disiplin wajib dijalankan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hari pertama (0-24 jam): (1) pastikan korban mendapat penanganan medis dan area diamankan dari sumber pasokan balik, (2) terapkan barikade serta label 'AREA INVESTIGASI', (3) unduh log SOE SCADA dan foto layar meter/relai sebelum reset, (4) nilai apakah termasuk wajib lapor 24 jam (rawat inap) atau pencatatan internal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena korban menjalani perawatan luka bakar di klinik dan dipulangkan hari yang sama (tanpa rawat inap formal), kasus ini tidak memicu laporan 24 jam OSHA 1904.39, tetapi wajib dicatat dalam OSHA 300 Log (karena medical treatment beyond first aid) dan diselidiki penuh secara internal sebagai insiden SIF potensial.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang diagnosis medis luka bakar atau nilai energi insiden cal/cm2 (lihat Buku 16 dan 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan prosedur Bab 1, Bab 3, Bab 4, dan keputusan pelaporan Bab 16-17. Sumber: OSHA 29 CFR 1904.39 / 1904.7 &amp; OSHA Guide (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Merapikan jelaga panel dan mengizinkan perbaikan langsung malam itu juga sebelum tim mengambil foto makro dan memverifikasi posisi tie-breaker.</p>

  </details>

  <details>
  <summary><h3>B. Rekonstruksi Garis Waktu, ECFC, dan Analisis Perubahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan data SCADA terkoreksi, hasil wawancara terpisah, serta perbandingan kondisi normal vs hari kejadian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koreksi offset jam SCADA (-4 detik) terhadap NTP ruang kontrol</li>
    <li>Pemetaan 7 peristiwa berurutan pada diagram ECFC</li>
    <li>Tabel Change Analysis: kontraktor baru, tie-breaker aktif sementara, label tidak terbaca</li>
    <li>Identifikasi 3 Causal Factor krusial untuk digali lebih dalam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggabungan garis waktu terkoreksi dan Change Analysis memperlihatkan mengapa pekerjaan yang biasanya aman selama 2 tahun berubah menjadi kecelakaan pada hari insiden.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap rekonstruksi: (1) normalisasi waktu log SOE (09:42:10 breaker feeder utama dibuka; 09:51:04 terjadi hubung singkat fasa-ke-tanah; 09:51:04,120 breaker sumber cadangan trip), (2) susun kotak ECFC dari kiri ke kanan, (3) bandingkan 6 dimensi Change Analysis terhadap perawatan rutin bulan lalu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analisis perubahan menyoroti tiga perbedaan nyata pada hari kejadian: (1) pelaksana adalah teknisi kontraktor baru hari ke-3 di situs, (2) jalur tie-breaker dari Panel SDP-4 sedang ditutup untuk menopang beban kompresor lain, (3) prosedur handover lisan antar-shift tidak mencatat status tie-breaker tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi dinamika gangguan busur api komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung keterampilan Bab 4, Bab 5, Bab 6, dan Bab 9. Sumber: OSHA Guide (2015) &amp; DOE Change Analysis Workbook.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keberadaan tie-breaker dari panel tetangga karena tidak tampak pada salinan SLD cetakan 2021.</p>

  </details>

  <details>
  <summary><h3>C. Aplikasi Gabungan Fishbone 6M, 5-Why Bercabang, dan Barrier Analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedah tiga faktor kausal utama hingga menembus akar sistemik teknis dan manajerial berbasis bukti lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta 6M: temuan terverifikasi di Man, Machine, Method, Material, Measurement, Environment</li>
    <li>5-Why Cabang A (mengapa busbar tetap bertegangan?)</li>
    <li>5-Why Cabang B (mengapa teknisi tidak mendeteksi tegangan sebelum menyentuh?)</li>
    <li>Barrier Analysis: evaluasi 4 penghalang (interlock, uji tegangan, izin kerja, SLD)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga akar penyebab sistemik yang tervalidasi adalah: (1) absennya manajemen perubahan gambar (MOC) sehingga SLD tidak mencantumkan tie-breaker baru, (2) tidak adanya checklist serah terima isolasi tertulis antar-shift, dan (3) tester tegangan portabel rusak tidak terdeteksi karena absennya inspeksi alat harian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan 5-Why Cabang A: Busbar SDP-3 bertegangan saat kerja -&gt; pasokan balik dari tie-breaker SDP-4 -&gt; tim mematikan hanya feeder utama sesuai SLD lama -&gt; SLD tidak diperbarui pasca proyek penambahan tie-breaker tahun lalu -&gt; proses serah terima proyek tidak mewajibkan audit as-built &amp; pembaruan label panel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi penghalang pada Barrier Analysis: SLD akurat (tidak ada/usang - Design/Doc Gap), interlock mekanis antar dua sumber masuk (tidak tersedia - Design Gap), uji live-dead-live (gagal - tester tidak berfungsi &amp; tidak diverifikasi), dan prosedur izin kerja (gagal - ditandatangani tanpa verifikasi visual lokasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode setting relai diferensial atau arus gangguan simetris.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh alat analisis dari Bab 7, Bab 8, dan Bab 9 dalam satu benang merah. Sumber: Rework 6M Guide (2026), PQM (2025), &amp; DOE Barrier Analysis.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada kesimpulan tunggal 'kontraktor kurang teliti tidak menguji tegangan' sehingga SLD usang dan absennya interlock dibiarkan.</p>

  </details>

  <details>
  <summary><h3>D. Pengodean HFACS, Dampak pada KPI TRIR/SIF, dan Penyusunan CAPA SMART</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengodekan temuan studi kasus ke dalam empat tingkat HFACS, memperbarui metrik keselamatan, dan merancang perbaikan hierarki atas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan kode HFACS Tingkat 1 hingga Tingkat 4</li>
    <li>Dampak statistik kasus pada TRIR tahunan fasilitas (contoh perhitungan lengkap)</li>
    <li>Paket 5 tindakan CAPA SMART lintas hierarki pengendalian (rekayasa hingga administrasi)</li>
    <li>Pemeriksaan extent-of-condition pada 11 panel SDP lain di fasilitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan dampak statistik pada kasus ini memperlihatkan pentingnya menyajikan pembilang, penyebut, dan basis pengali secara jelas bersama status SIF potensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan KPI kasus (asumsi total jam kerja situs setahun = 400.000 jam, kasus recordable sebelum insiden = 2): (1) TRIR sebelum insiden = (2 x 200.000) / 400.000 = 1,00, (2) TRIR sesudah insiden (total 3 kasus) = (3 x 200.000) / 400.000 = 1,50, (3) karena tidak ada hari kerja hilang, LTIR tetap 0 tetapi bendera SIF-Aktual tetap memicu tinjauan manajemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pengodean HFACS: Tingkat 1 = Decision Error (mengandalkan indikator padam tanpa uji tegangan); Tingkat 2 = Technological Environment (SLD usang &amp; tester rusak); Tingkat 3 = Inadequate Supervision (izin kerja disetujui dari meja tanpa verifikasi lokasi); Tingkat 4 = Organizational Process (tidak ada audit as-built pasca proyek). Lima CAPA mencakup pemasangan interlock mekanis (Rekayasa), audit SLD 12 panel (Administrasi/MOC), stasiun cek tester otomatis (Rekayasa), SOP handover tertulis (Administrasi), dan orientasi kontraktor berbasis uji praktik (Kompetensi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klaim asuransi kerusakan panel secara finansial.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 12 (HFACS), Bab 15 (KPI), Bab 18 (ISO 45001), dan Bab 19 (CAPA). Sumber: HFACS Framework, HSECalc TRIR Guide (2026), &amp; ISO 45001:2018 Klausul 10.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan CAPA hanya berupa 'briefing ulang kontraktor' tanpa memasang interlock fisik atau memperbarui SLD.</p>

  </details>

  <details>
  <summary><h3>E. Komunikasi Pembelajaran, Verifikasi Efektivitas 90 Hari, dan Penutupan Kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup siklus penuh investigasi melalui penerbitan Safety Flash, pembaruan HIRADC, dan audit lapangan pada hari ke-30 hingga ke-90.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerbitan Safety Flash anonim 1 halaman untuk seluruh kru dalam 48 jam</li>
    <li>Pembaruan dokumen penilaian risiko (HIRADC) untuk tugas isolasi dua sumber</li>
    <li>Jadwal verifikasi efektivitas hari ke-30 (fisik &amp; SLD) dan hari ke-90 (audit observasi acak)</li>
    <li>Kriteria resmi penutupan kasus 'Closed - Effective' sesuai ISO 45001 Klausul 10.2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Investigasi kecelakaan listrik baru dianggap selesai bukan saat berkas laporan ditandatangani, melainkan ketika verifikasi lapangan hari ke-90 membuktikan seluruh akar penyebab telah hilang secara permanen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rencana penutupan 90 hari: (1) hari ke-2: Safety Flash terbit dan 11 panel SDP lain selesai diperiksa label/status tie-breaker; (2) hari ke-30: pemasangan interlock dan SLD revisi baru terverifikasi di lokasi; (3) hari ke-90: audit acak 5 pekerjaan perawatan membuktikan 100 persen kepatuhan handover tertulis dan uji tester; (4) simpan arsip bukti lengkap di repositori terkendali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada audit hari ke-90 seluruh 5 sampel observasi lulus (5/5 = 100 persen) dan tidak ada lagi catatan ketidaksesuaian SLD maupun tester rusak pada laporan near-miss, komite K3 menandatangani status 'Closed - Effective' dan membagikan ringkasan sukses pada tinjauan manajemen triwulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit sertifikasi eksternal ISO 45001 pihak ketiga.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh alur pembelajaran dari Bab 1 sampai Bab 20 secara utuh dan siap dipakai di dunia nyata. Sumber: ISO 45001:2018 Klausul 10.2 &amp; OSHA Incident Investigations Guide (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tahap verifikasi hari ke-90 sehingga 6 bulan kemudian panel baru dipasang kembali tanpa prosedur audit as-built.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan Lembar Kerja Investigasi Satu Halaman untuk Lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan struktur lembar kerja ringkas yang siap dicetak dan dibawa tim saat mengamankan TKP dan menyusun draf awal laporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok 1: Identitas kasus, status energi nol, dan status lapor eksternal (ILO/OSHA)</li>
    <li>Blok 2: Garis waktu singkat 5 peristiwa kunci dan bukti foto/log SCADA</li>
    <li>Blok 3: Ringkasan akar penyebab (teknis vs manusia vs sistemik) dan bendera SIF</li>
    <li>Blok 4: Daftar 3-5 CAPA awal lengkap dengan pemilik tunggal dan tenggat audit 90 hari</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lembar kerja satu halaman (one-page field worksheet) memastikan seluruh fakta kritis tertangkap rapi di lapangan sebelum tim kembali ke ruang rapat untuk analisis lengkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penggunaan di lapangan: (1) cetak lembar kerja dan simpan di dalam Incident Investigator's Kit, (2) isi Blok 1 dan 2 pada hari pertama sesudah TKP aman, (3) gunakan sebagai bahan rapat pembuka tim pada hari kedua, (4) arsipkan bersama lampiran laporan final.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan mengisi satu halaman standar pada kasus SDP-3 (400 V), seluruh 4 departemen (K3, Pemeliharaan, Operasi, Kontraktor) langsung memperoleh gambaran seragam mengenai status barikade, 2 temuan kritis (SLD usang &amp; tester rusak), serta batas waktu 48 jam penerbitan Safety Flash.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan laporan investigasi lengkap untuk insiden fatal atau SIF.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup praktis yang merangkum seluruh isi Bab 1 hingga Bab 20. Sumber: OSHA Incident Investigations Guide (2015), Appendix A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan catatan bebas di buku saku pribadi sehingga kolom krusial seperti offset jam SCADA atau nomor tag bukti terlewat.</p>

  </details>

</details>

<h2>Daftar Pustaka dan Standar Acuan Primer</h2>
<ul>
  <li>OSHA. (2015). Incident Investigations: A Guide for Employers (IncInvGuide4Empl, December 2015). U.S. Department of Labor, Occupational Safety and Health Administration. https://www.osha.gov/sites/default/files/IncInvGuide4Empl_Dec2015.pdf</li>
  <li>OSHA. 29 CFR 1904.39 — Reporting fatalities, hospitalizations, amputations, and losses of an eye as a result of work-related incidents to OSHA. https://www.osha.gov/laws-regs/regulations/standardnumber/1904/1904.39</li>
  <li>OSHA. 29 CFR 1904.7 — General recording criteria &amp; Report a Fatality or Severe Injury. https://www.osha.gov/report</li>
  <li>ILO. (1996). Recording and notification of occupational accidents and diseases: An ILO code of practice (ISBN 92-2-109451-0). International Labour Office, Geneva. https://www.ilo.org/media/270756/download</li>
  <li>ILO. Report V(1), International Labour Conference 90th Session: Recording and notification of occupational accidents and diseases (mencakup Konvensi ILO No. 155, No. 121, dan No. 160). https://webapps.ilo.org/public/english/standards/relm/ilc/ilc90/rep-v-1.htm</li>
  <li>ISO. (2018). ISO 45001:2018 — Occupational health and safety management systems, Klausul 5.4, 6.1.2, 7.5, 8.1.2, 8.1.3, 8.1.4, dan 10.2 (Incident, nonconformity and corrective action).</li>
  <li>Shappell, S., &amp; Wiegmann, D. (2000). The Human Factors Analysis and Classification System (HFACS) Framework. https://www.hfacs.com/hfacs-framework.html</li>
  <li>Reason, J. (1990). Human Error. Cambridge University Press; &amp; Reason, J. (1997). Managing the Risks of Organizational Accidents. Ashgate.</li>
  <li>Dekker, S. (2006/2014). The Field Guide to Understanding Human Error. CRC Press.</li>
  <li>Heinrich, H. W. (1931). Industrial Accident Prevention: A Scientific Approach; &amp; Bird, F. E. (1969). Safety Triangle / Pyramid analysis (diulas pada https://www.theleansuite.com/learn/safety-pyramid dan https://www.oshaoutreachcourses.com/blog/safety-triangle-the-safe-pyramid/).</li>
  <li>HSECalc &amp; EHS Insight. (2026). TRIR Calculation: Formula &amp; Worked Example (basis 200.000 vs 1.000.000 jam kerja). https://hsecalc.com/guides/how-to-calculate-trir/ dan https://www.ehsinsight.com/blog/trir-calculation-how-to-calculate-total-recordable-incident-rate</li>
  <li>PQM &amp; Rework. (2025/2026). Panduan 5 Whys dan Fishbone Diagram (Ishikawa 6M). https://pqm.co.id/8-tools-root-cause-analysis-rca/ dan https://resources.rework.com/id/libraries/process-management/fishbone-diagram</li>
  <li>IEEE C37.111 — IEEE Standard for Common Format for Transient Data Exchange (COMTRADE) for Power Systems.</li>
</ul>
