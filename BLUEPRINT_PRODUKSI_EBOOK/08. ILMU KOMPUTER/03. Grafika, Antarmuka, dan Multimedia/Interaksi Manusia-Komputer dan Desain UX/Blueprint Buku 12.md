<h1>Desain UX: User Research dan Persona</h1>

<p><strong>Identitas Buku:</strong> Bidang 08 (Ilmu Komputer) — Cabang Grafika, Antarmuka, dan Multimedia — Kelompok Interaksi Manusia-Komputer dan Desain UX — <em>Blueprint Buku 12</em>.</p>

<p><strong>Batas Cakupan:</strong> Riset pengalaman pengguna (wawancara mendalam, observasi lapangan, survei kuantitatif, card sorting, tree testing, dan diary study), sintesis dan pemodelan pengguna (analisis tematik, persona berbasis data, empathy map, value proposition canvas, customer journey map, service blueprint, jobs-to-be-done, user story, dan job story), arsitektur informasi awal, wireframing fidelitas rendah–menengah, prototyping interaktif, evaluasi usabilitas, operasionalisasi ResearchOps, serta studi kasus terapan e-commerce dan fintech di Indonesia. <strong>TIDAK</strong> membahas desain visual antarmuka (warna merek, tipografi artistik, ilustrasi, dan sistem desain visual akhir dibahas pada Buku 13).</p>

<p><strong>Peta Konvensi &amp; Prasyarat:</strong> Pembaca diasumsikan familiar dengan penggunaan aplikasi web dan mobile dasar. Seluruh notasi statistik dan rumus usabilitas ditulis eksplisit beserta satuan dan syarat berlakunya, memakai koma desimal Bahasa Indonesia (dengan titik koma <code>;</code> untuk memisahkan komponen pasangan/tupel berdesimal). Contoh studi kasus dan kepatuhan privasi data diselaraskan dengan konteks pengguna Indonesia serta UU PDP (2022).</p>

<h2>Daftar Bab Buku 12</h2>

<details>
<summary><h2>Bab 1: Fondasi Riset UX dan Peran Penelitian dalam Desain Produk</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan kedudukan riset pengalaman pengguna (UX research) dalam siklus pengembangan produk digital, membedakan metode generatif dan evaluatif, serta mengunci prinsip etika pengumpulan data pengguna di Indonesia.</p>

  <details>
  <summary><h3>A. Model Double Diamond dan Siklus Riset Produk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan aktivitas riset UX ke empat fase Double Diamond dan menentukan titik keputusan produk pada setiap peralihan fase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase Discover (eksplorasi ruang masalah) dan Define (sintesis definisi masalah)</li>
    <li>Fase Develop (eksplorasi solusi) dan Deliver (pengujian serta peluncuran)</li>
    <li>Pemisahan riset divergen dan konvergen dalam sprint dua mingguan</li>
    <li>Pengaitan temuan riset dengan metrik produk seperti aktivasi dan retensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Double Diamond</em> membagi proses desain menjadi dua siklus divergen-konvergen: ruang masalah (<em>Discover</em>–<em>Define</em>) dan ruang solusi (<em>Develop</em>–<em>Deliver</em>). Notasi gerbang keputusan: <code>G1</code> (validasi masalah) dan <code>G2</code> (validasi solusi sebelum rekayasa penuh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan setiap pertanyaan bisnis ke fase yang sesuai: (1) identifikasi apakah masalah sudah terbukti atau masih asumsi; (2) pilih metode divergen jika masih abu-abu, atau metode konvergen jika butuh penyaringan; (3) dokumentasikan keluaran fase berupa <em>problem statement</em> di <code>G1</code> sebelum menulis spesifikasi fitur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim startup aplikasi logistik ingin menurunkan pembatalan kurir sebesar 15%: pada <em>Discover</em> mereka mewawancarai 12 kurir, di <em>Define</em> menemukan 7 dari 12 salah membaca alamat gang, di <em>Develop</em> membuat 3 variasi kartu alamat, dan di <em>Deliver</em> menguji prototipe. Latihan: klasifikasikan 4 aktivitas riset produk fintech ke fase Double Diamond yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan komponen visual UI, tipografi, atau sistem warna (Buku 13).</p>

  <h4>Keterkaitan</h4>
  <p>Kerangka awal bagi perencanaan riset di Bab 2; merujuk prinsip desain berpusat pada manusia dalam Norman (2013) dan kerangka praktik industri Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung meloncat ke fase <em>Develop</em> dan membuat wireframe sebelum memvalidasi apakah masalah yang dipecahkan benar-benar dialami pengguna.</p>

  </details>

  <details>
  <summary><h3>B. Riset Generatif vs Evaluatif sepanjang Siklus Hidup Produk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tujuan, waktu pelaksanaan, dan keluaran riset generatif dibanding riset evaluatif pada proyek perangkat lunak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Riset generatif (eksplorasi kebutuhan laten dan konteks awal)</li>
    <li>Riset evaluatif (penilaian usabilitas dan performa solusi eksisting)</li>
    <li>Kriteria pemilihan metode pada tahap ideasi, MVP, dan optimasi</li>
    <li>Kombinasi berulang pada pengembangan produk Agile (dual-track)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Riset generatif menjawab pertanyaan <em>apa yang seharusnya kita bangun</em>, sedangkan riset evaluatif menjawab <em>apakah yang kita bangun sudah bekerja dengan baik</em>. Indeks prioritas riset ditulis <code>P = Dampak × Ketidakpastian</code> dengan skala masing-masing 1–5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemilihan: (1) nilai skor ketidakpastian kebutuhan (1–5); (2) bila sudah ada prototipe atau fitur produksi dengan metrik turun, jalankan riset evaluatif; (3) bila produk baru memasuki pasar atau segmen baru, jalankan riset generatif terlebih dahulu sebelum membuat komitmen kode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fitur transfer terjadwal e-wallet belum memiliki desain dan tingkat ketidakpastiannya 5 dengan dampak retensi 4 (<code>P = 20</code>), sehingga wajib memakai riset generatif (wawancara dan observasi). Latihan: hitung skor <code>P</code> untuk tiga inisiatif fitur produk e-commerce dan tentukan jenis risetnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian teknik wawancara mendalam dibahas di Bab 3; rincian pengujian usabilitas dibahas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi model siklus Bab 1.A dan memandu perumusan pertanyaan penelitian di Bab 2.B; mengacu pada Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji usabilitas evaluatif untuk menjawab pertanyaan strategis pasar baru, atau menjalankan wawancara generatif berlarut-larut saat bug antarmuka sudah jelas terlihat di analitik.</p>

  </details>

  <details>
  <summary><h3>C. Dimensi Sikap (Attitudinal) vs Perilaku (Behavioral)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan metode UX pada sumbu sikap–perilaku dan kualitatif–kuantitatif untuk mencegah bias laporan diri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara apa yang dikatakan pengguna dan apa yang dilakukan</li>
    <li>Pengelompokan metode: survei, wawancara, uji usabilitas, dan analitik</li>
    <li>Fenomena <em>social desirability bias</em> pada riset berhadapan langsung</li>
    <li>Strategi memasangkan metode sikap dan perilaku secara komplementer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data <em>attitudinal</em> merekam persepsi, opini, atau niat yang dilaporkan pengguna; data <em>behavioral</em> merekam tindakan aktual pengguna dalam kondisi tugas nyata. Sumbu metode dituliskan sebagai pasangan kuadran <code>(Q1: Kualitatif-Perilaku; Q2: Kualitatif-Sikap; Q3: Kuantitatif-Sikap; Q4: Kuantitatif-Perilaku)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap pertanyaan riset, pasangkan minimal satu metode sikap dan satu metode perilaku: (1) identifikasi klaim pengguna lewat wawancara atau survei; (2) amati perilaku nyata melalui observasi tugas atau log event; (3) hitung selisih antara niat yang dinyatakan dan tingkat penyelesaian aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam survei fitur berlangganan Rp29.000/bulan, 68% dari 200 responden menyatakan berminat (sikap), tetapi uji <em>fake door</em> pada 1.000 pengunjung hanya menghasilkan 4,2% klik nyata (perilaku) — selisih 63,8 poin persentase. Latihan: susun pasangan metode sikap–perilaku untuk menguji fitur ulasan video di marketplace.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kuesioner Likert secara teknis (Bab 5) maupun analitik produk berbasis SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar triangulasi pada Bab 7.D; berpijak pada klasifikasi metode penelitian Goodman et al. (2012) dan Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai jawaban hipotetis seperti <em>'Saya pasti mau membayar fitur itu'</em> sebagai bukti permintaan pasar tanpa menguji perilaku nyata.</p>

  </details>

  <details>
  <summary><h3>D. Bias Kognitif dalam Riset Pengguna dan Cara Mitigasinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali sedikitnya lima bias kognitif utama dalam proses riset UX serta menerapkan protokol mitigasi sebelum sesi dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Confirmation bias</em> peneliti saat merumuskan hipotesis</li>
    <li><em>Leading question</em> dan efek pembingkaian (<em>framing effect</em>)</li>
    <li><em>Hawthorne effect</em> saat partisipan sadar sedang diamati</li>
    <li><em>Recency bias</em> dan <em>survivorship bias</em> saat menyimpulkan temuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bias penelitian adalah penyimpangan sistematis dari kebenaran empiris akibat cara bertanya, merekrut, atau menafsirkan data. Daftar periksa pra-sesi memakai kode <code>B1–B5</code> untuk lima jenis bias utama dengan skor risiko biner (0 = terkendali, 1 = berisiko).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit panduan riset dengan empat langkah: (1) tinjau ulang setiap pertanyaan untuk menghapus asumsi tersembunyi atau kata sifat sugestif; (2) pastikan sampel mencakup pengguna yang gagal atau berhenti (<em>churn</em>), bukan hanya pengguna aktif; (3) gunakan pencatat terpisah dari moderator; (4) tulis interpretasi awal secara independen sebelum diskusi tim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pertanyaan <em>'Apakah Anda setuju alur checkout ini sudah cepat?'</em> memicu <em>leading bias</em>; ubah menjadi <em>'Bagaimana pengalaman Anda saat menyelesaikan pembayaran tadi?'</em>. Dari 10 pertanyaan draf tim, ditemukan 3 pertanyaan sugestif sehingga skor risiko turun dari 3/10 (30%) menjadi 0/10 setelah revisi. Latihan: revisi 4 pertanyaan survei yang mengandung bias konfirmasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik moderasi wawancara lanjutan dibahas mendalam pada Bab 3.D.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat validitas instrumen survei di Bab 5.A dan analisis kualitatif di Bab 7.C; mengacu pada Patton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya merekrut penggemar produk (<em>power users</em>) untuk validasi fitur baru sehingga kegagalan pengguna pemula tidak pernah terdeteksi.</p>

  </details>

  <details>
  <summary><h3>E. Etika Riset, Informed Consent, dan Kepatuhan UU PDP di Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun formulir persetujuan sadar (<em>informed consent</em>) dan prosedur anonimisasi data yang patuh terhadap UU No. 27 Tahun 2022.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip dasar etika riset: kerahasiaan, sukarela, dan hak mundur</li>
    <li>Kewajiban <em>informed consent</em> sebelum perekaman layar atau suara</li>
    <li>Klasifikasi data pribadi spesifik dalam konteks riset fintech</li>
    <li>Prosedur anonimisasi kode partisipan dan jadwal retensi data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Informed consent</em> adalah persetujuan eksplisit tertulis atau terekam dari subjek data setelah memahami tujuan, risiko, dan lama penyimpanan data. Kode anonimisasi ditulis <code>P01, P02, ...</code> menggantikan nama lengkap, NIK, atau nomor telepon. Rujukan hukum nasional adalah UU PDP (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun protokol etika dalam 5 tahap: (1) pisahkan identitas asli dalam berkas terenkripsi terpisah dari transkrip; (2) cantumkan masa retensi spesifik (misalnya 12 bulan pasca-studi); (3) berikan hak menarik data kapan saja tanpa kehilangan insentif; (4) sembunyikan saldo atau nomor rekening saat merekam layar aplikasi keuangan; (5) hapus rekaman mentah sesuai jadwal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk studi 15 nasabah fintech di Surabaya, tim menetapkan retensi rekaman layar 90 hari, menutupi 12 digit tengah nomor kartu, dan menyimpan daftar kontak terpisah dengan kata sandi. Jika 1 partisipan meminta penghapusan pada hari ke-10, 100% berkas terkait <code>P07</code> dihapus dari penyimpanan awan dalam 3×24 jam. Latihan: rancang klausul persetujuan perekaman suara untuk wawancara ibu rumah tangga.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit keamanan infrastruktur server atau opini hukum formal di luar kebutuhan operasional riset UX.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat wajib sebelum menjalankan rekrutmen (Bab 2.E), wawancara (Bab 3), dan tata kelola panel (Bab 18.B); merujuk UU PDP (2022) dan Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebarkan tangkapan layar aplikasi mobile banking yang masih memperlihatkan nama, saldo, atau kode OTP partisipan di slide presentasi internal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Perencanaan Riset dan Perumusan Pertanyaan Penelitian</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah keluhan bisnis yang kabur menjadi dokumen rencana riset (<em>research plan</em>) yang terukur, menentukan strategi sampling, menghitung kecukupan partisipan, serta mengelola logistik rekrutmen lokal.</p>

  <details>
  <summary><h3>A. Menyusun Research Brief dan Penyelarasan Pemangku Kepentingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis <em>research brief</em> satu halaman yang menyatukan tujuan bisnis, pertanyaan riset, metode, linimasa, dan kriteria keberhasilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen wajib research brief: latar belakang, tujuan, ruang lingkup</li>
    <li>Membedakan pertanyaan bisnis, pertanyaan riset, dan pertanyaan wawancara</li>
    <li>Lokakarya kick-off bersama PM, engineer, dan tim operasional</li>
    <li>Penetapan tenggat keputusan produk yang akan memakai hasil riset</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Research brief</em> adalah kontrak kerja singkat antara peneliti dan pemangku kepentingan. Notasi struktur hierarki pertanyaan: <code>QB</code> (pertanyaan bisnis) menurunkan <code>QR</code> (pertanyaan riset), yang kemudian dipecah menjadi <code>QW</code> (pertanyaan wawancara/skenario tugas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti alur 4 langkah: (1) dokumentasikan keputusan apa yang akan diambil dari riset (jika tidak ada keputusan yang berubah, tunda studi); (2) rumuskan 3–5 <code>QR</code> spesifik yang bisa dijawab dalam durasi studi; (3) petakan metode, target partisipan, dan estimasi hari kerja; (4) minta persetujuan tertulis dari PM dan lead engineer sebelum rekrutmen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>QB</code> <em>'Mengapa konversi checkout QRIS turun dari 62% menjadi 51%?'</em>, diturunkan <code>QR1</code> <em>'Di langkah mana pengguna paling sering ragu atau membatalkan pembayaran QRIS?'</em> dan <code>QR2</code> <em>'Faktor eksternal apa yang mengganggu pemindaian?'</em>. Latihan: turunkan 1 <code>QB</code> aplikasi pendidikan menjadi 3 <code>QR</code> terukur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan panduan pertanyaan wawancara terperinci (Bab 3.A).</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan pemetaan fase dari Bab 1.B ke eksekusi proyek nyata; selaras dengan Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis daftar 20 pertanyaan wawancara tanpa terlebih dahulu menyepakati keputusan bisnis apa yang ingin dijawab.</p>

  </details>

  <details>
  <summary><h3>B. Merumuskan Hipotesis dan Matriks Asumsi Berisiko</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan asumsi tim produk ke matriks risiko dan memprioritaskan mana yang wajib diuji melalui riset primer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anatomi hipotesis UX yang dapat diuji (<em>falsifiable</em>)</li>
    <li>Matriks 2×2: dampak jika salah vs tingkat ketidakpastian bukti</li>
    <li>Skoring prioritas riset berbasis risiko produk</li>
    <li>Mengubah asumsi menjadi kriteria lulus atau gagal pengujian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi berisiko adalah keyakinan tim yang belum memiliki bukti empiris tetapi akan merugikan bisnis bila ternyata salah. Skor risiko asumsi dihitung <code>R = D × K</code> dengan <code>D</code> (dampak kegagalan, 1–5) dan <code>K</code> (ketidakpastian bukti, 1–5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemetaan dalam 4 tahap: (1) kumpulkan seluruh asumsi desain dari diskusi tim; (2) tempatkan tiap asumsi pada kuadran <code>R</code>; (3) pilih maksimal 3 asumsi dengan skor <code>R ≥ 16</code> untuk diuji pada siklus ini; (4) tuliskan ambang bukti yang membatalkan hipotesis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Asumsi <em>'Pedagang pasar tradisional mau memfoto stok tiap pagi'</em> memiliki <code>D = 5</code> dan <code>K = 4</code> (<code>R = 20</code>, prioritas utama), sedangkan <em>'Ikon keranjang lebih baik di kanan atas'</em> memiliki <code>D = 2, K = 2</code> (<code>R = 4</code>). Latihan: petakan 5 asumsi peluncuran aplikasi pesan antar makanan ke matriks risiko.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksperimen A/B statistik skala produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Memandu seleksi hipotesis yang akan diuji lewat prototipe pada Bab 15.B; mengacu pada Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran riset untuk menguji asumsi berdampak rendah (<code>R ≤ 6</code>) sementara asumsi inti model bisnis dibiarkan tanpa validasi.</p>

  </details>

  <details>
  <summary><h3>C. Strategi Sampling: Purposif, Kuota, dan Probabilistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih teknik penarikan sampel yang tepat sesuai tujuan riset kualitatif maupun kuantitatif beserta kriteria skriningnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Purposive sampling</em> dan <em>maximum variation sampling</em> pada kualitatif</li>
    <li><em>Quota sampling</em> untuk keseimbangan demografis dan perilaku</li>
    <li><em>Random</em> dan <em>stratified sampling</em> untuk survei representatif</li>
    <li>Perancangan <em>screener survey</em> untuk menyaring partisipan yang tepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Screener</em> adalah kuesioner penyaring singkat sebelum rekrutmen untuk memastikan partisipan memenuhi kriteria perilaku aktual, bukan sekadar klaim minat. Rasio kelulusan skrining ditulis <code>r = N_lolos / N_daftar</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun <em>screener</em> dengan urutan: (1) mulai dari pertanyaan perilaku 30 hari terakhir (hindari pertanyaan ya/tidak yang mudah ditebak); (2) gunakan opsi jebakan untuk menyaring responden profesional; (3) tentukan kuota minimum per segmen (misalnya 50% Jabodetabek, 50% luar Jawa); (4) hitung total kandidat yang perlu dihubungi sebagai <code>N_target / (r × tingkat_hadir)</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk merekrut 12 partisipan dengan rasio kelulusan <code>r = 0,25</code> dan tingkat kehadiran <code>0,80</code>, tim harus menjangkau <code>12 / (0,25 × 0,80) = 60</code> pendaftar awal. Latihan: hitung jumlah pendaftar yang dibutuhkan jika kuota 16 partisipan, <code>r = 0,40</code>, dan tingkat hadir <code>0,75</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ukuran sampel survei inferensial dibahas khusus pada Bab 5.C.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai gerbang kualitas peserta untuk wawancara (Bab 3) dan survei (Bab 5); mengacu pada Patton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengajukan pertanyaan skrining tertutup seperti <em>'Apakah Anda sering belanja online?'</em> sehingga partisipan berbohong demi mendapatkan insentif.</p>

  </details>

  <details>
  <summary><h3>D. Ukuran Sampel Kualitatif dan Konsep Saturasi Data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan jumlah partisipan wawancara dan observasi berdasarkan homogenitas populasi serta memantau titik saturasi tematik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep saturasi tematik menurut studi empiris Guest et al. (2006)</li>
    <li>Perbedaan ukuran sampel untuk satu segmen homogen vs multi-segmen</li>
    <li>Perbandingan aturan 5 pengguna Nielsen (2000) pada uji usabilitas</li>
    <li>Tabel pelacakan kode baru per sesi untuk mendeteksi saturasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saturasi data adalah titik ketika wawancara tambahan tidak lagi menghasilkan kode atau tema baru yang berarti. Dalam populasi homogen, penelitian Guest et al. (2006) mencatat sekitar <code>73%</code> dari total tema muncul pada 6 wawancara pertama dan <code>92%</code> pada 12 wawancara pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan ukuran sampel awal: (1) mulai dengan 6–8 partisipan untuk 1 segmen homogen (atau 5 per segmen untuk uji usabilitas iteratif); (2) setelah tiap sesi, catat jumlah tema baru yang muncul; (3) bila 2 sesi berturut-turut menghasilkan 0–1 tema baru minor, hentikan rekrutmen dan lanjut ke sintesis; (4) tambah 3–4 sesi bila variasi antar-partisipan masih tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada riset 12 pengemudi ojek daring di Bandung, sesi 1–6 menghasilkan 22 kode baru, sesi 7–10 menghasilkan 5 kode baru, dan sesi 11–12 hanya 1 kode baru (total 28 kode; 78,6% sudah muncul di 6 sesi awal). Latihan: tentukan apakah tim perlu menambah sesi jika sesi 5 dan 6 masih memunculkan 6 kode baru besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji signifikansi statistik atau interval kepercayaan survei (Bab 5.C).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 3 (wawancara) dan dibandingkan dengan rumus penemuan masalah di Bab 16.D; merujuk Guest et al. (2006) dan Nielsen (2000).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan 5 wawancara untuk 3 segmen pengguna yang sama sekali berbeda, lalu mengklaim temuan sudah mewakili seluruh populasi.</p>

  </details>

  <details>
  <summary><h3>E. Jadwal, Anggaran, dan Logistik Rekrutmen di Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal proyek riset 2–4 minggu serta menghitung anggaran rekrutmen, insentif, dan cadangan ketidakhadiran (<em>no-show</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi lini masa: persiapan, rekrutmen, pelaksanaan, sintesis, readout</li>
    <li>Struktur insentif etis sesuai profil partisipan dan durasi sesi</li>
    <li>Pertimbangan geografis: waktu tempuh, zona waktu WIB/WITA/WIT</li>
    <li>Manajemen cadangan (<em>backup participant</em>) untuk risiko pembatalan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran langsung riset dirumuskan sebagai <code>C_total = (N_inti × I) + C_platform + C_cadangan</code>, di mana <code>I</code> adalah insentif per sesi dan <code>C_cadangan</code> umumnya <code>15%–25%</code> dari biaya insentif untuk kompensasi jadwal ulang atau peserta cadangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rencana operasional: (1) kunci slot rekrutmen minimal 5 hari kerja sebelum sesi pertama; (2) alokasikan jeda 15–30 menit antar-sesi wawancara untuk pencatatan cepat; (3) kirim pengingat H-1 dan H-2 jam via WhatsApp resmi dengan tautan dan estimasi durasi; (4) siapkan 2 peserta cadangan untuk setiap 8–10 sesi inti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 10 wawancara daring 60 menit dengan insentif Rp150.000/orang, biaya lisensi transkripsi Rp300.000, dan cadangan 2 peserta (Rp300.000), maka <code>C_total = Rp1.500.000 + Rp300.000 + Rp300.000 = Rp2.100.000</code> (atau Rp210.000 per sesi inti). Latihan: hitung total anggaran untuk 16 sesi luring dengan biaya sewa ruang Rp800.000 dan insentif Rp200.000/orang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata kelola panel perusahaan jangka panjang (Bab 18.B).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup tahap perencanaan sebelum masuk eksekusi wawancara (Bab 3) dan observasi (Bab 4); selaras dengan Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan 6 wawancara berturut-turut tanpa jeda sehingga moderator kelelahan dan kualitas penggalian data turun drastis pada sesi sore.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Wawancara Pengguna Mendalam (In-Depth Interview)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teknik merancang panduan diskusi semi-terstruktur, mengajukan pertanyaan terbuka bebas bias, menjalankan wawancara kontekstual, membangun rapport lintas budaya, dan mendokumentasikan temuan secara objektif.</p>

  <details>
  <summary><h3>A. Menyusun Panduan Diskusi Semi-Terstruktur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang <em>discussion guide</em> 45–60 menit yang seimbang antara pemanasan, eksplorasi inti, dan penutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur 5 bagian: pembukaan, pemanasan, inti cerita, refleksi, penutup</li>
    <li>Alokasi waktu realistis per blok pertanyaan</li>
    <li>Perbedaan pertanyaan pengalaman masa lalu vs skenario hipotetis</li>
    <li>Uji coba panduan (<em>pilot interview</em>) bersama rekan sebelum sesi nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Discussion guide</em> adalah peta percakapan fleksibel berisi topik dan pertanyaan pemantik, bukan naskah kaku yang dibaca kata per kata. Anggaran waktu baku: pembukaan 5 menit, pemanasan 5–8 menit, eksplorasi inti 30–35 menit, refleksi 5–7 menit, penutup 3–5 menit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang panduan dalam 4 langkah: (1) kelompokkan topik sesuai urutan kronologis pengalaman pengguna; (2) tulis 1–2 pertanyaan terbuka utama per blok beserta 2–3 pertanyaan lanjutan (<em>probe</em>); (3) tandai pertanyaan prioritas jika waktu mepet; (4) jalankan 1 sesi <em>pilot</em> untuk memotong pertanyaan yang bertele-tele atau membingungkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sesi 60 menit dengan 14 pertanyaan utama hanya menyisakan rata-rata 3,2 menit per pertanyaan setelah dikurangi pembukaan dan penutup 15 menit — terlalu padat. Pangkas menjadi 8 pertanyaan inti agar tersedia 5,6 menit per topik beserta pendalaman cerita. Latihan: susun pembagian waktu 45 menit untuk topik pengajuan pinjaman mikro.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penulisan skenario tugas uji usabilitas (Bab 16.A).</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan <code>QR</code> dari Bab 2.A menjadi percakapan nyata; merujuk Hall (2019) dan Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk 25 pertanyaan tertutup sehingga sesi berubah menjadi interogasi cepat tanpa cerita mendalam.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan Non-Leading dan Teknik Pendalaman 5 Whys</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah pertanyaan sugestif menjadi pertanyaan netral berbasis cerita masa lalu serta menggali akar masalah dengan teknik <em>probing</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri pertanyaan terbuka netral (<em>'Ceritakan terakhir kali...'</em>)</li>
    <li>Menghindari pertanyaan biner ya/tidak dan asumsi emosi</li>
    <li>Teknik <em>5 Whys</em> dan <em>mirroring</em> untuk menggali motivasi nyata</li>
    <li>Penggunaan jeda hening (<em>pregnant pause</em>) 3–5 detik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Probing</em> adalah pertanyaan lanjutan singkat untuk memperjelas alasan, konteks, atau contoh konkret setelah jawaban awal. Rasio pertanyaan terbuka terhadap total pertanyaan seharusnya <code>≥ 0,80</code> (minimal 80%) dalam wawancara eksploratif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat partisipan menjawab terlalu singkat: (1) ulangi 2–3 kata kunci terakhir partisipan dengan nada ingin tahu (<em>mirroring</em>); (2) beri jeda hening 3 detik sebelum menyela; (3) minta contoh nyata terakhir (<em>'Kapan terakhir kali hal itu terjadi?'</em>); (4) tanya <em>'Mengapa bagian itu terasa penting bagi Anda?'</em> maksimal 2–3 kali agar tidak terasa menghakimi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari jawaban <em>'Saya tidak suka pakai aplikasi bank A'</em>, moderator menggali: (1) <em>'Kapan terakhir kali Anda membukanya?'</em> → transfer gaji; (2) <em>'Apa yang membuat prosesnya tidak nyaman?'</em> → gagal verifikasi wajah 3 kali; (3) <em>'Apa yang Anda lakukan setelah itu?'</em> → pindah ke minimarket. Latihan: ubah 3 pertanyaan ya/tidak menjadi pertanyaan terbuka berbasis kejadian nyata.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan pertanyaan kuesioner tertutup (Bab 5.A).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari bias kognitif dari Bab 1.D dalam pelaksanaan wawancara; selaras dengan Patton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menanyakan <em>'Kenapa Anda tidak suka warna tombol ini?'</em> yang memaksa partisipan merasionalisasi hal yang sebenarnya tidak mereka pikirkan.</p>

  </details>

  <details>
  <summary><h3>C. Wawancara Kontekstual (Contextual Inquiry)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan model wawancara sambil mengamati aktivitas nyata pengguna di lingkungan kerja atau rumah mereka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip <em>master–apprentice</em> dalam wawancara kontekstual</li>
    <li>Mengamati <em>workaround</em>, catatan tempel, dan gangguan lingkungan</li>
    <li>Kapan melakukan <em>contextual inquiry</em> luring vs daring (<em>screen share</em>)</li>
    <li>Dokumentasi foto ruang kerja (dengan izin) dan alur artefak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Contextual inquiry</em> memadukan observasi langsung dan wawancara singkat di lokasi tempat tugas benar-benar berlangsung. Fokus pengamatan meliputi <code>4</code> unsur: <em>artifact</em> (alat/kertas), <em>sequence</em> (urutan langkah), <em>cultural influence</em> (norma sekitar), dan <em>physical environment</em> (pencahayaan, kebisingan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan sesi 60–90 menit: (1) sepakati aturan main bahwa peneliti berperan sebagai murid yang ingin belajar; (2) minta partisipan bekerja seperti biasa sambil menjelaskan tindakannya; (3) hentikan sejenak hanya saat terjadi langkah tak terduga atau jalan pintas; (4) tutup dengan ringkasan 5 menit untuk mengonfirmasi pemahaman peneliti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di sebuah toko kelontong di Yogyakarta, pengamatan kontekstual mengungkap kasir menulis utang pelanggan di buku tulis meski aplikasi POS sudah memiliki fitur <em>kasbon</em> karena input di layar membutuhkan 6 ketukan dibanding 1 baris tulisan tangan. Latihan: identifikasi 4 artefak fisik yang mungkin muncul saat mengamati admin toko online.</p>

  <h4>Batas Cakupan</h4>
  <p>Observasi murni tanpa interupsi pertanyaan dibahas di Bab 4.A.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya data wawancara verbal (Bab 3.A) dengan konteks perilaku nyata; merujuk Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menanyakan bagaimana pengguna bekerja di ruang rapat tertutup yang steril, jauh dari alat dan gangguan nyata mereka.</p>

  </details>

  <details>
  <summary><h3>D. Moderasi dan Membangun Rapport Lintas Budaya di Indonesia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan gaya komunikasi, kesopanan bahasa, dan strategi pencairan suasana untuk berbagai segmen pengguna di Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengatasi kecenderungan sungkan (<em>politeness bias</em>) saat memberi kritik</li>
    <li>Menyelaraskan register bahasa formal vs santai (Anda/Bapak/Ibu/Kak)</li>
    <li>Teknik manajemen partisipan pendiam atau terlalu dominan</li>
    <li>Etika mewawancarai responden di daerah dengan norma lokal khusus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Politeness bias</em> adalah kecenderungan partisipan memuji produk atau menahan kritik demi menjaga kesopanan terhadap pewawancara. Mitigasi utama adalah <em>disassociation</em>: menegaskan di awal bahwa pewawancara tidak merancang produk tersebut dan kritik jujur justru sangat membantu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun rapport dalam 3 menit pertama: (1) gunakan sapaan yang sesuai usia dan latar partisipan; (2) mulai dari kalimat pembuka yang menormalisasi kesalahan (<em>'Kalau ada bagian yang membingungkan, itu berarti desainnya yang perlu diperbaiki, bukan salah Bapak/Ibu'</em>); (3) perhatikan isyarat keraguan seperti senyum canggung atau jeda panjang; (4) rangkum dengan bahasa netral tanpa memvalidasi opini tertentu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam uji aplikasi koperasi di Jawa Tengah, setelah moderator menghapus frasa <em>'Aplikasi buatan tim kami'</em> dan menambahkan kalimat pembebas tanggung jawab, jumlah kritik konstruktif yang muncul meningkat dari rata-rata 1,2 menjadi 4,5 catatan per sesi. Latihan: tulis naskah pembukaan 60 detik untuk mewawancarai pemilik warung makan berusia 50 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup panduan penerjemahan multibahasa atau riset lintas negara.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kualitas data kualitatif sebelum sintesis di Bab 7; selaras dengan Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memuji jawaban tertentu (<em>'Wah, ide bagus sekali!'</em>) yang mengarahkan partisipan mengulang pola jawaban serupa.</p>

  </details>

  <details>
  <summary><h3>E. Pencatatan, Transkripsi, dan Reduksi Bias Pewawancara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengorganisasi catatan langsung, menandai kutipan verbatim, dan memisahkan fakta teramati dari interpretasi pribadi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian peran moderator dan pencatat (<em>notetaker</em>)</li>
    <li>Format matriks catatan waktu–fakta–kutipan–tafsiran</li>
    <li>Debriefing cepat 15 menit segera setelah sesi berakhir</li>
    <li>Pemanfaatan transkripsi otomatis dengan verifikasi manual istilah lokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kutipan <em>verbatim</em> adalah kalimat asli partisipan tanpa diparafrasakan, ditandai tanda kutip dan cap waktu (misalnya <code>[18:42]</code>). Memisahkan kolom <code>Fakta/Kutipan</code> dari <code>Interpretasi</code> menjaga jejak audit bukti riset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelola catatan dalam 4 langkah: (1) gunakan templat tabel berkolom <code>Topik | Cap Waktu | Fakta/Verbatim | Observasi Non-verbal | Interpretasi</code>; (2) selama sesi, catat fakta terlebih dulu daripada kesimpulan; (3) lakukan <em>debrief</em> 15 menit bersama pencatat sebelum melupakan konteks; (4) koreksi istilah lokal/slang pada hasil transkripsi otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan <em>'Pengguna bingung saat bayar'</em> adalah interpretasi; versi faktualnya adalah <code>[22:15]</code> <em>'Klik tombol Lanjut 2 kali, diam 8 detik, lalu berkata: Ini kok belum masuk kode bayarnya?'</em>. Latihan: ubah 4 catatan subjektif menjadi catatan fakta beserta cap waktunya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengkodean tematik dan klasterisasi afinitas dibahas terperinci di Bab 7.A–B.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan bahan mentah bersih untuk pengkodean kualitatif di Bab 7; mengacu pada Braun &amp; Clarke (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda pembuatan ringkasan hingga seminggu setelah semua sesi selesai sehingga ingatan moderator bercampur dan terdistorsi <em>recency bias</em>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Observasi Lapangan dan Studi Etnografi Ringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu peneliti mengamati perilaku pengguna dalam lingkungan alami tanpa memaksa mereka mengartikulasikan kebiasaan tak sadar, menggunakan kerangka terstruktur seperti AEIOU.</p>

  <details>
  <summary><h3>A. Observasi Pasif vs Partisipan dalam Konteks UX</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat keterlibatan peneliti selama observasi serta mengantisipasi dampak keberadaan pengamat terhadap perilaku subjek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spektrum peran: <em>fly-on-the-wall</em> hingga observasi partisipan aktif</li>
    <li>Kapan observasi murni lebih unggul daripada wawancara</li>
    <li>Mengenali kesenjangan antara aturan tertulis dan praktik nyata</li>
    <li>Protokol izin pengamatan di ruang publik maupun ruang kerja tertutup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Observasi pasif meminimalkan interupsi sehingga perilaku alami tetap utuh, sedangkan observasi partisipan melibatkan peneliti dalam aktivitas guna memahami hambatan fisik dan emosional dari dalam. Rasio gangguan pengamat harus dijaga serendah mungkin melalui fase adaptasi 10–15 menit pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan sesi observasi: (1) tentukan lokasi, jam sibuk, dan jam sepi; (2) pilih peran pasif atau partisipan sesuai sensitivitas tugas; (3) tiba lebih awal untuk menyusun posisi duduk di luar garis pandang langsung layar atau antrean; (4) catat perilaku berulang dan anomali tanpa mengoreksi kesalahan subjek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengamati transaksi QRIS di kedai kopi jam 12.00–13.30 selama 90 menit (45 transaksi): ditemukan 9 transaksi (20%) gagal di percobaan pertama karena cahaya matahari menyilaukan layar EDC. Latihan: tentukan mode observasi yang cocok untuk memahami alur check-in pasien puskesmas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas studi etnografi antropologi jangka panjang berbulan-bulan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi data verbal Bab 3 dan memasok bukti perilaku ke Journey Map (Bab 10); merujuk Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Membantu pengguna yang kebingungan di tengah observasi pasif sehingga peneliti kehilangan bukti letak hambatan sebenarnya.</p>

  </details>

  <details>
  <summary><h3>B. Shadowing dan Fly-on-the-Wall untuk Alur Kerja Kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi teknik <em>shadowing</em> terarah untuk memetakan perpindahan antar-aplikasi, jeda tunggu, dan gangguan operasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persiapan jadwal <em>shadowing</em> bersama staf operasional atau kurir</li>
    <li>Mencatat <em>context switching</em> antar-aplikasi (misalnya WhatsApp ke Excel)</li>
    <li>Pengukuran waktu siklus tugas secara pasif</li>
    <li>Penanganan situasi darurat atau beban kerja puncak saat mengikuti subjek</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Shadowing</em> adalah teknik mengikuti satu individu sepanjang blok kerja tertentu sambil mencatat setiap aksi, alat yang disentuh, dan gangguan eksternal. Metrik ringkas yang dicatat: <code>f_switch</code> (jumlah perpindahan aplikasi per jam) dan <code>t_wait</code> (durasi menunggu sistem).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laksanakan <em>shadowing</em> 2–4 jam: (1) pastikan atasan dan subjek menyetujui tanpa evaluasi kinerja; (2) ikuti dari jarak wajar tanpa menghalangi pergerakan fisik; (3) gunakan penanda cepat per menit untuk mencatat pergantian aplikasi; (4) lakukan tanya jawab klarifikasi selama 15 menit hanya di akhir blok kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selama 2 jam <em>shadowing</em> seorang admin CS e-commerce, tercatat <code>38</code> perpindahan antara dashboard pesanan, WhatsApp Web, dan spreadsheet stok (<code>f_switch = 19/jam</code>) serta <code>t_wait</code> rata-rata <code>14 detik</code> saat memuat riwayat resi. Latihan: rancang lembar pencatatan <em>shadowing</em> untuk petugas gudang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup studi gerak waktu ergonomi industri formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk Service Blueprint backstage di Bab 10.C; mengacu pada Kalbach (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan <em>shadowing</em> hanya pada jam sepi sehingga titik kemacetan antarmuka saat beban puncak tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>C. Pengumpulan Artefak dan Jejak Perilaku Harian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi serta menganalisis artefak fisik dan digital yang dibuat pengguna sebagai penambal kekurangan produk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi artefak: buku catatan, grup WhatsApp pribadi, tangkapan layar</li>
    <li>Indikasi <em>workaround</em> sebagai sinyal peluang fitur baru</li>
    <li>Inventarisasi artefak dengan izin privasi</li>
    <li>Mengubah temuan artefak menjadi kebutuhan fungsional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Workaround</em> adalah cara alternatif buatan pengguna untuk menyelesaikan tugas karena sistem utama gagal, terlalu lambat, atau tidak tersedia. Setiap artefak diberi kode <code>ART-xx</code> dengan catatan <code>Pemicu | Alat | Frekuensi</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan artefak dengan 4 langkah: (1) minta izin untuk memotret atau menyalin contoh tanpa data sensitif; (2) tanyakan apa yang membuat pengguna mulai membuat artefak tersebut; (3) hitung seberapa sering artefak itu diperbarui setiap hari/minggu; (4) petakan fitur sistem mana yang seharusnya menggantikan beban manual itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga dari 5 admin reseller menyimpan tangkapan layar bukti transfer dalam album foto ponsel bernama <em>'Belum Cek'</em> karena aplikasi tidak memiliki filter status verifikasi manual. Latihan: sebutkan 3 artefak <em>workaround</em> yang umum ditemukan pada mahasiswa pengelola keuangan harian.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis log database server skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan identifikasi <em>pains</em> pada Value Proposition Canvas (Bab 9.C); merujuk Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan catatan kertas di meja pengguna karena menganggap hanya interaksi di dalam aplikasi digital yang relevan.</p>

  </details>

  <details>
  <summary><h3>D. Kerangka Observasi AEIOU untuk Analisis Terstruktur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan pengamatan lapangan ke dalam lima kategori AEIOU agar laporan tidak sekadar berupa cerita bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima unsur: Activities, Environments, Interactions, Objects, Users</li>
    <li>Contoh kode cepat di lapangan menggunakan lima kolom AEIOU</li>
    <li>Menemukan hubungan sebab-akibat antar-unsur</li>
    <li>Menyintesis hasil AEIOU menjadi peluang desain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AEIOU membagi konteks pengamatan menjadi 5 dimensi baku: <code>A</code> (aktivitas berorientasi tujuan), <code>E</code> (lingkungan fisik/sosial), <code>I</code> (interaksi antarmanusia atau dengan sistem), <code>O</code> (objek/perangkat), dan <code>U</code> (peran serta perilaku pengguna).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan AEIOU secara sistematis: (1) siapkan lembar 5 kolom; (2) saat mengamati satu adegan (misalnya antre loket), isi minimal 2 poin konkret per kolom; (3) beri tanda bintang pada gesekan antar-kolom (misalnya <code>O</code> tidak cocok dengan <code>E</code>); (4) susun rekomendasi singkat dari gesekan utama tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada stasiun KRL jam pulang: <code>A</code> = tap kartu cepat; <code>E</code> = cahaya sore silau dan antrean rapat; <code>I</code> = petugas berteriak mengarahkan jalur; <code>O</code> = layar gerbang kecil dengan teks hijau tipis; <code>U</code> = pekerja menggenggam ponsel sekaligus tas. Gesekan <code>E–O</code> memicu salah baca saldo. Latihan: lengkapi tabel AEIOU untuk penggunaan aplikasi peta oleh pengendara motor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram ekosistem bisnis makro (Buku manajemen produk).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi pengamatan terstruktur sebelum dipetakan ke Empathy Map di Bab 9.A; mengacu pada Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kolom <code>Users</code> dengan label demografis dangkal tanpa mencatat tujuan, kondisi fisik, atau keterbatasan situasional.</p>

  </details>

  <details>
  <summary><h3>E. Catatan Lapangan Terstruktur dan Proteksi Privasi Lokasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis catatan lapangan padat bukti dengan pemisahan waktu, lokasi, dan pengaburan data pribadi di foto observasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar penulisan <em>field notes</em> dalam waktu 24 jam pasca-kunjungan</li>
    <li>Pengaburan wajah, pelat nomor, dan informasi pribadi pada dokumentasi visual</li>
    <li>Pemberian label indeks berkas berdasarkan lokasi dan sesi</li>
    <li>Verifikasi kepatuhan izin pemilik tempat usaha atau fasilitas umum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Field notes</em> adalah arsip tertulis hasil observasi yang memuat deskripsi lingkungan, urutan waktu, kejadian menonjol, serta refleksi singkat peneliti. Format nama berkas baku: <code>YYYYMMDD_LOKASI_SESI_INISIAL.md</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan lapangan dengan prosedur: (1) tulis draf kasar segera di lokasi dengan kata kunci; (2) rapikan menjadi catatan lengkap maksimal 24 jam kemudian; (3) sensor wajah dan data identitas pribadi pada semua foto sebelum masuk repositori; (4) pisahkan refleksi subjektif peneliti dalam tanda kurung siku <code>[Refleksi: ...]</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kunjungan 2 jam ke pasar tradisional menghasilkan 12 foto dokumentasi; setelah pemeriksaan privasi, 4 foto memuat wajah pembeli secara jelas sehingga wajib diburamkan atau diganti dengan sketsa alur. Latihan: terapkan konvensi penamaan berkas untuk 3 sesi observasi kafe di Bandung.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi hak cipta fotografi komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan kepatuhan etika UU PDP (2022) dari Bab 1.E dan kerapian repositori di Bab 18.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan foto lapangan berisi wajah orang tanpa izin di folder bersama tim yang dapat diakses publik atau vendor eksternal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Survei Kuantitatif dan Kuesioner UX</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perancangan survei digital yang valid secara psikometrik, penentuan ukuran sampel dengan margin of error terkendali, penerapan kuesioner standar industri (SUS, PSSUQ, UMUX-Lite), serta analisis deskriptif dasar.</p>

  <details>
  <summary><h3>A. Merancang Pertanyaan Survei Bebas Bias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun butir pertanyaan survei yang bebas dari kesalahan <em>double-barreled</em>, <em>leading</em>, dan pilihan jawaban tidak lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari pertanyaan ganda (<em>double-barreled</em>)</li>
    <li>Menghindari asumsi paksa dan opsi tumpang tindih (<em>mutually exclusive</em>)</li>
    <li>Cakupan lengkap (<em>collectively exhaustive</em>) dengan opsi netral/tidak tahu</li>
    <li>Urutan pertanyaan dari umum ke spesifik untuk mencegah efek priming</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan <em>double-barreled</em> menggabungkan dua isu berbeda dalam satu butir sehingga responden tidak bisa menjawab keduanya secara akurat. Rentang numerik harus saling lepas (misalnya <code>1–2</code>, <code>3–4</code>, bukan <code>1–3</code> dan <code>3–5</code>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit draf kuesioner dalam 4 langkah: (1) pecah setiap kalimat yang mengandung kata <em>dan/atau</em> penggabung dua konsep; (2) periksa semua rentang angka agar tidak tumpang tindih dan tanpa celah; (3) tambahkan opsi <em>'Tidak relevan / Belum pernah mencoba'</em> bila perlu; (4) uji coba ke 5 orang untuk mengecek kesamaan tafsir dan waktu isi total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Butir <em>'Seberapa cepat dan mudah aplikasi ini digunakan?'</em> adalah <em>double-barreled</em>; pecah menjadi dua butir terpisah: satu untuk <em>kecepatan</em> dan satu untuk <em>kemudahan</em>. Opsi umur <code>18–25, 25–35</code> tumpang tindih di angka 25; perbaiki menjadi <code>18–24, 25–34</code>. Latihan: perbaiki 4 butir survei bermasalah pada draf kuesioner aplikasi belajar daring.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan eksperimen psikologi laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip anti-bias Bab 1.D ke instrumen kuantitatif; merujuk Hall (2019) dan Sauro &amp; Lewis (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menanyakan 10 halaman pertanyaan demografis di awal survei sehingga tingkat pengisian tuntas (<em>completion rate</em>) anjlok sebelum responden mencapai pertanyaan inti.</p>

  </details>

  <details>
  <summary><h3>B. Skala Likert, Semantic Differential, dan Urutan Opsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih skala pengukuran yang tepat (5-poin vs 7-poin, bipolar vs unipolar) serta mengantisipasi bias pemilihan ujung skala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan skala Likert 5-poin dan 7-poin pada riset UX</li>
    <li>Penggunaan <em>semantic differential</em> untuk mengukur persepsi sifat produk</li>
    <li>Opsi titik tengah (ganjil) vs skala paksa (genap)</li>
    <li>Pengacakan urutan opsi jawaban untuk menekan <em>order effect</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala Likert mengukur tingkat persetujuan pada pernyataan tunggal (misalnya <code>1 = Sangat Tidak Setuju</code> hingga <code>5 = Sangat Setuju</code>). <em>Semantic differential</em> menempatkan dua kata sifat berlawanan di kedua kutub (misalnya <code>Rumit 1–7 Sederhana</code>). Rata-rata skor ditulis <code>x̄</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih skala sesuai tujuan: (1) pakai 5-poin untuk survei mobile singkat agar layar ponsel tidak penuh sesak; (2) pakai 7-poin untuk sensitivitas analisis lebih tinggi pada studi desktop/evaluasi skala baku; (3) jaga arah kutub tetap konsisten (kiri = negatif, kanan = positif) kecuali sengaja memakai <em>reverse-coded items</em>; (4) laporkan distribusi frekuensi tiap poin, bukan hanya rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua fitur sama-sama memiliki rata-rata <code>x̄ = 3,6</code> pada skala 5-poin (<code>N=100</code>), tetapi Fitur A memiliki 80 orang memilih skor 3–4 (stabil), sedangkan Fitur B terbelah (40 orang skor 1, 50 orang skor 5 — polarisasi). Latihan: rancang 3 butir <em>semantic differential</em> untuk mengevaluasi proses verifikasi KTP.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas validitas faktor konfirmatori (CFA) atau pemodelan IRT tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pemahaman skala untuk kuesioner standar di Subbab 5.E; mengacu pada Sauro &amp; Lewis (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan nilai rata-rata tanpa melihat sebaran sehingga polarisasi ekstrem pengguna tertutup oleh angka tengah.</p>

  </details>

  <details>
  <summary><h3>C. Ukuran Sampel Survei dan Perhitungan Margin of Error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran sampel minimum survei UX untuk tingkat kepercayaan dan <em>margin of error</em> tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ukuran sampel populasi besar (<code>z, p, e</code>)</li>
    <li>Koreksi populasi terbatas (<em>finite population correction</em>)</li>
    <li>Dampak memperkecil <em>margin of error</em> terhadap biaya riset</li>
    <li>Perbedaan sampel statistik survei vs sampel uji usabilitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk proporsi populasi besar pada tingkat kepercayaan 95% (<code>z = 1,96</code>), ukuran sampel minimum adalah <code>n = (z² × p × (1 − p)) / e²</code> dengan <code>p = 0,5</code> sebagai estimasi konservatif dan <code>e</code> sebagai <em>margin of error</em> (dalam desimal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) tentukan tingkat kepercayaan (biasanya 95%, <code>z = 1,96</code>) dan <code>e</code> yang bisa diterima (5%–10%); (2) hitung <code>n</code> konservatif dengan <code>p = 0,5</code>; (3) bila ukuran populasi <code>N</code> diketahui dan kecil, terapkan koreksi <code>n_adj = n / (1 + (n − 1)/N)</code>; (4) bagi dengan estimasi tingkat respons (<em>response rate</em>) untuk menentukan jumlah undangan terkirim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan <code>z = 1,96, p = 0,5, e = 0,05</code>: <code>n = (3,8416 × 0,25) / 0,0025 = 384,16 ≈ 385</code> responden. Bila populasi karyawan internal hanya <code>N = 500</code>, maka <code>n_adj = 385 / (1 + 384/500) = 385 / 1,768 ≈ 218</code> responden. Jika tingkat respons 20%, kirim undangan ke <code>218 / 0,20 = 1.090</code> orang. Latihan: hitung <code>n</code> untuk <code>e = 0,08</code> dan <code>z = 1,96</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kekuatan statistik (<em>power analysis</em>) untuk eksperimen multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap kuantitatif bagi saturasi kualitatif Bab 2.D; mengacu pada Sauro &amp; Lewis (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan populasi jutaan pengguna dari survei 30 orang dengan mengabaikan <em>margin of error</em> yang mencapai sekitar ±18%.</p>

  </details>

  <details>
  <summary><h3>D. Distribusi Survei dan Pencegahan Response Bias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih saluran distribusi survei yang tepat dan meminimalkan bias ketidakresponan serta jawaban asal-asalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran distribusi: in-app intercept, email, panel daring, komunitas</li>
    <li>Mengenali <em>non-response bias</em> dan <em>speeders</em></li>
    <li>Penggunaan pertanyaan pengecek perhatian (<em>attention check</em>)</li>
    <li>Pembersihan data mentah sebelum tabulasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Speeders</em> adalah responden yang mengisi survei jauh lebih cepat daripada waktu baca wajar (umumnya di bawah <code>1/3</code> median durasi). <em>Straight-lining</em> terjadi ketika responden memilih kolom yang persis sama pada seluruh butir matriks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan data dalam 4 langkah: (1) hitung median durasi pengisian <code>T_med</code>; (2) tandai respons dengan waktu <code>T &lt; T_med / 3</code> sebagai kandidat buang; (3) periksa konsistensi pada <em>attention check</em>; (4) laporkan jumlah respons awal, jumlah yang dibuang, dan alasan pembuangannya secara transparan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 420 respons masuk dengan median durasi <code>T_med = 180 detik</code>, terdapat 18 respons selesai di bawah 60 detik (<em>speeders</em>) dan 7 respons gagal <em>attention check</em>. Setelah dibersihkan, tersisa <code>395</code> respons valid (94,0% tingkat kualitas). Latihan: rancang 1 butir <em>attention check</em> yang sopan dan tidak membingungkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma deteksi bot tingkat jaringan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga integritas data sebelum dianalisis pada Subbab 5.F; merujuk Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengumumkan insentif undian besar di media sosial publik tanpa <em>screener</em> sehingga survei dibanjiri pemburu hadiah yang tidak memakai produk.</p>

  </details>

  <details>
  <summary><h3>E. Kuesioner UX Standar: SUS, UMUX-Lite, dan PSSUQ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih, menghitung skor, dan menafsirkan tiga kuesioner usabilitas terstandar secara benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>System Usability Scale</em> (SUS): 10 butir, konversi skor 0–100</li>
    <li><em>UMUX-Lite</em>: 2 butir ringkas untuk survei dalam aplikasi</li>
    <li><em>PSSUQ</em>: 16 butir dengan 3 subskala (SysUse, InfoQual, InterQual)</li>
    <li>Tolok ukur interpretasi skor terhadap standar industri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <strong>SUS</strong> (skala 1–5 per butir): butir ganjil (1, 3, 5, 7, 9) berkontribusi <code>(skor − 1)</code>; butir genap (2, 4, 6, 8, 10) berkontribusi <code>(5 − skor)</code>; total dikalikan <code>2,5</code> sehingga rentang skor <code>0–100</code>. Rata-rata industri umumnya sekitar <code>68</code> (Brooke, 1996; Sauro &amp; Lewis, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur skoring SUS: (1) pastikan semua 10 butir terisi; (2) hitung jumlah poin butir ganjil <code>S_ganjil = Σ(x_i − 1)</code>; (3) hitung jumlah poin butir genap <code>S_genap = Σ(5 − x_j)</code>; (4) kalikan <code>SUS = 2,5 × (S_ganjil + S_genap)</code>; (5) bandingkan rata-rata seluruh responden terhadap ambang <code>68</code> dan hitung interval kepercayaan 95%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang responden menjawab butir ganjil = <code>[4, 5, 4, 4, 3]</code> (<code>S_ganjil = 3+4+3+3+2 = 15</code>) dan butir genap = <code>[2, 2, 1, 2, 3]</code> (<code>S_genap = 3+3+4+3+2 = 15</code>). Skor SUS = <code>2,5 × (15 + 15) = 75,0</code> (di atas rata-rata 68). Untuk <strong>PSSUQ</strong> (skala 1–7, skor lebih kecil berarti lebih baik; Lewis, 2002), rata-rata 2,4 menunjukkan kepuasan baik. Latihan: hitung skor SUS bila seluruh 10 butir dijawab netral (3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan instrumen psikometrik baru dari nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan survei dengan evaluasi pasca-tugas pada uji usabilitas (Bab 16.C); merujuk Brooke (1996), Lewis (2002), dan Sauro &amp; Lewis (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca skor SUS 68 sebagai 68% nilai rapor atau menukar arah skor PSSUQ (mengira 7 adalah nilai terbaik padahal 1 yang terbaik).</p>

  </details>

  <details>
  <summary><h3>F. Analisis Deskriptif, Tabulasi Silang, dan Pelaporan Temuan Survei</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meringkas data survei kuantitatif dengan ukuran pemusatan, penyebaran, dan tabulasi silang antar-segmen pengguna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Statistik deskriptif: rata-rata, median, modus, dan persentase <em>Top-2-Box</em></li>
    <li>Membandingkan segmen pengguna lewat <em>cross-tabulation</em></li>
    <li>Visualisasi hasil survei yang jelas dan tidak menyesatkan sumbu</li>
    <li>Melaporkan keterbatasan sampel bersama angka temuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Top-2-Box</em> adalah persentase responden yang memilih dua skor tertinggi (misalnya skor <code>4</code> dan <code>5</code> pada skala Likert 5-poin). Interval kepercayaan proporsi sederhana dihitung <code>p̂ ± 1,96 × √(p̂(1−p̂)/n)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun analisis dalam 4 langkah: (1) tampilkan ukuran sampel valid <code>n</code> di setiap grafik; (2) sajikan persentase <em>Top-2-Box</em> beserta median untuk data ordinal; (3) buat tabulasi silang minimal 1 dimensi perilaku (misalnya pengguna baru vs lama); (4) tulis kesimpulan yang menyebutkan margin kesalahan dan tidak melebih-lebihkan selisih kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>n = 200</code> responden, 130 orang (<code>65%</code>) memilih skor 4 atau 5 untuk kemudahan pelacakan paket. Margin kesalahan 95% adalah <code>1,96 × √(0,65×0,35/200) ≈ ±6,6%</code>, sehingga rentang sebenarnya diperkirakan <code>58,4%–71,6%</code>. Tabulasi silang mengungkap pengguna lama memberi 74% <em>Top-2-Box</em> vs pengguna baru 52%. Latihan: hitung rentang 95% untuk proporsi 40% dari <code>n = 100</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi logistik atau pemodelan ekonometrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input triangulasi kuantitatif bagi sintesis Bab 7.D; mengacu pada Sauro &amp; Lewis (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong sumbu Y grafik batang mulai dari 50% untuk membuat selisih 3% tampak seperti kenaikan dua kali lipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Metode Pendukung: Card Sorting, Tree Testing, dan Diary Study</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode riset spesialis untuk merancang arsitektur informasi (<em>card sorting</em> dan <em>tree testing</em>) serta menangkap perilaku longitudinal pengguna sepanjang hari melalui <em>diary study</em>.</p>

  <details>
  <summary><h3>A. Open, Closed, dan Hybrid Card Sorting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis <em>card sorting</em> yang tepat untuk menemukan model mental pengelompokan menu dan fitur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan <em>open</em>, <em>closed</em>, dan <em>hybrid card sorting</em></li>
    <li>Jumlah kartu ideal (30–60 kartu) dan penulisan label bebas petunjuk kata berulang</li>
    <li>Jumlah partisipan optimal (15–20 orang per studi daring)</li>
    <li>Interpretasi matriks pengelompokan pengguna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Open card sorting</em> meminta partisipan mengelompokkan kartu sekaligus menamai kategorinya sendiri (eksploratif); <em>closed</em> menggunakan kategori yang sudah dikunci (evaluatif); <em>hybrid</em> menyediakan kategori awal tetapi mengizinkan kategori baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan studi dalam 4 langkah: (1) kumpulkan 30–50 item konten atau fitur dalam bahasa sederhana tanpa mengulang kata benda identik yang mudah dicocokkan; (2) pilih jenis sort sesuai kematangan struktur; (3) rekrut minimal 15 partisipan target; (4) periksa kartu yang paling sering berpindah-pindah kategori sebagai tanda ambiguitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk situs e-commerce peralatan rumah tangga dengan 40 subkategori produk, <em>open card sorting</em> pada 20 pengguna menunjukkan 16 dari 20 (80%) menempatkan <em>'Stopkontak pintar'</em> di bawah <em>'Elektronik &amp; Otomasi'</em>, bukan <em>'Perkakas'</em>. Latihan: pilih jenis card sorting untuk merestrukturisasi menu aplikasi banking yang sudah memiliki 6 tab utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan tampilan visual mega-menu (Buku 13).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan bahan mentah untuk pengujian struktur pohon di Subbab 6.C dan arsitektur informasi Bab 13.C; merujuk Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis label kartu seperti <em>'Promo Flash'</em>, <em>'Promo Ongkir'</em>, <em>'Promo Member'</em> sehingga partisipan mengelompokkan berdasar kata yang sama, bukan makna fungsional.</p>

  </details>

  <details>
  <summary><h3>B. Membaca Matriks Kesamaan dan Pengelompokan Dendrogram Dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan <em>similarity matrix</em> dan <em>dendrogram</em> sederhana dari hasil <em>card sorting</em> untuk menetapkan kategori menu final.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara membaca persentase pasangan kartu pada matriks kesamaan</li>
    <li>Mengidentifikasi klaster kuat (≥ 70%) vs item yatim (&lt; 40%)</li>
    <li>Pola penamaan kategori yang konsisten dengan kosakata pengguna</li>
    <li>Menangani item lintas-kategori (<em>polyhierarchy</em>) secara bijak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai matriks kesamaan <code>s(i, j)</code> menyatakan persentase partisipan yang menaruh kartu <code>i</code> dan kartu <code>j</code> di dalam kelompok yang sama. Dendrogram memvisualisasikan kedekatan penggabungan klaster dari tingkat persetujuan tinggi ke rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis dalam 4 langkah: (1) tandai semua pasangan kartu dengan <code>s ≥ 70%</code> sebagai kandidat inti satu kategori; (2) tinjau kartu dengan semua nilai <code>s &lt; 40%</code> untuk penulisan ulang label; (3) ambil label kategori paling deskriptif dari partisipan; (4) uji kandidat struktur tersebut di <em>tree testing</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi 20 partisipan, pasangan kartu (<em>'Cek Tagihan'</em>, <em>'Bayar Listrik'</em>) memiliki <code>s = 18/20 = 90%</code>, sementara kartu <em>'Poin Loyalitas'</em> hanya memiliki kesamaan tertinggi <code>35%</code> dengan kelompok lain — indikasi perlu label lebih jelas atau penempatan di profil akun. Latihan: tafsirkan 3 pasangan matriks kesamaan untuk kategori menu aplikasi transportasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma <em>hierarchical clustering</em> matematis tingkat ilmu data.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data mentah Subbab 6.A menjadi draf hierarki bagi Bab 6.C; mengacu pada Sauro &amp; Lewis (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan persetujuan 45% pada dendrogram sebagai keputusan final tanpa memvalidasinya lewat tugas pencarian nyata.</p>

  </details>

  <details>
  <summary><h3>C. Tree Testing: Menguji Keterlacakan Navigasi Tanpa Visual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tugas <em>tree testing</em> dan mengevaluasi skor keberhasilan (<em>success rate</em>), keterusterangan (<em>directness</em>), dan waktu tempuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur hierarki teks murni (<em>reverse card sorting</em>)</li>
    <li>Menulis 8–10 skenario tugas pencarian informasi tanpa menyebut label menu</li>
    <li>Menghitung <em>success rate</em> dan <em>directness rate</em></li>
    <li>Menemukan titik klik salah pertama (<em>first-click analysis</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Tree testing</em> menguji kemudahan menemukan informasi hanya lewat struktur teks tanpa pengaruh warna, ikon, atau gambar. Dua metrik utama: <code>Success Rate = N_benar / N_total</code> dan <code>Directness = N_tanpa_mundur / N_total</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Eksekusi uji pohon: (1) unggah struktur menu 2–4 level; (2) susun tugas dengan kalimat tujuan pengguna tanpa menyalin kata dari menu; (3) rekrut 30–50 partisipan; (4) audit tugas dengan <em>success rate</em> &lt; 70% dan lihat jalur mana yang paling banyak mengecoh di klik pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 40 partisipan yang mencari fitur <em>'Ubah PIN kartu'</em>, 30 berhasil (<code>Success = 75%</code>), tetapi hanya 18 yang langsung menuju jalur benar tanpa mundur (<code>Directness = 45%</code>). Peta jalur menunjukkan 16 orang pertama-tama mengklik <em>'Bantuan'</em> alih-alih <em>'Keamanan Akun'</em>. Latihan: hitung skor dan diagnosis untuk tugas dengan 22 sukses dari 50 peserta.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguji hierarki visual tombol atau tata letak halaman (Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hasil card sorting (Bab 6.B) sebelum membuat User Flow di Bab 13.C; merujuk Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan tugas yang menyebutkan kata persis seperti di label menu sehingga tes hanya mengukur pencocokan kata, bukan kemudahan navigasi.</p>

  </details>

  <details>
  <summary><h3>D. Perancangan Longitudinal Diary Study (7–14 Hari)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang studi buku harian terstruktur untuk menangkap konteks penggunaan produk yang terjadi berulang kali di luar laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan memilih <em>diary study</em> dibanding wawancara satu kali</li>
    <li>Format pelaporan harian: pesan singkat, foto, video pendek, formulir</li>
    <li>Struktur jadwal pengingat (<em>in-situ</em> vs <em>snippet</em> harian)</li>
    <li>Pencegahan kelelahan partisipan (<em>participant drop-off</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Diary study</em> mengumpulkan catatan pengalaman pengguna secara berkala dalam jangka waktu beberapa hari hingga minggu di lingkungan asli mereka. Tingkat penyelesaian didefinisikan <code>CR = N_entri_terkirim / (N_partisipan × N_hari × f_harian)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun studi 4 tahap: (1) lakukan <em>briefing</em> 15 menit di Hari 0; (2) batasi beban pengisian ≤ 3 menit per entri; (3) jadwalkan insentif bertahap (misalnya bonus jika <code>CR ≥ 80%</code>); (4) tutup dengan wawancara singkat 30 menit di hari terakhir untuk menggali pola penting dari catatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Studi kebiasaan belanja bahan makanan diikuti 10 partisipan selama 7 hari dengan target 1 entri/hari (70 entri diharapkan). Di akhir minggu masuk 59 entri valid (<code>CR = 59/70 = 84,3%</code>), memunculkan 3 waktu puncak belanja yang tidak terungkap dalam wawancara awal. Latihan: rancang templat 4 pertanyaan harian untuk aplikasi pengingat minum obat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas studi panel longitudinal tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya observasi lapangan (Bab 4) dengan dimensi waktu; selaras dengan Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Meminta partisipan menulis esai panjang tiap malam selama 3 minggu sehingga lebih dari separuh peserta berhenti di hari ke-5.</p>

  </details>

  <details>
  <summary><h3>E. Analisis Log Harian dan Triangulasi Perilaku Longitudinal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan entri harian menurut waktu, pemicu emosi, dan hambatan berulang serta menggabungkannya dengan wawancara penutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembersihan dan pelabelan kronologis entri harian</li>
    <li>Memetakan kurva perubahan emosi dari hari pertama hingga hari terakhir</li>
    <li>Menemukan pemicu putus pakai (<em>churn trigger</em>)</li>
    <li>Menghubungkan pola harian ke Customer Journey Map</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis waktu pengalaman longitudinal disusun per partisipan sebagai urutan tuple <code>(Hari, Pemicu, Aksi, Emosi [−2..+2], Hambatan)</code> untuk memudahkan perbandingan lintas peserta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sintesis data diary: (1) susun matriks kronologis per partisipan; (2) hitung rata-rata skor emosi per hari atau per tahap penggunaan; (3) tandai titik penurunan tajam ≥ 1,5 poin sebagai fokus wawancara penutup; (4) ekstrak kutipan bukti untuk dimasukkan ke Journey Map.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 10 pengguna baru aplikasi pencatat keuangan, skor emosi rata-rata Hari 1 adalah <code>+1,4</code>, lalu turun tajam ke <code>−0,6</code> di Hari 4 karena kelelahan menginput transaksi tunai manual. Wawancara penutup mengonfirmasi fitur foto struk otomatis menjadi kebutuhan prioritas. Latihan: petakan 5 entri harian contoh ke kurva emosi sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peramalan <em>churn</em> berbasis machine learning.</p>

  <h4>Keterkaitan</h4>
  <p>Memasok data nyata bagi pemetaan perjalanan di Bab 10.A dan sintesis tematik di Bab 7.A; merujuk Kalbach (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membaca ringkasan hari pertama dan terakhir sehingga dinamika penurunan motivasi di pertengahan minggu terlewatkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sintesis Data Kualitatif dan Pemodelan Temuan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu proses mengubah ratusan catatan mentah, transkrip, dan observasi menjadi pola tematik yang kuat, terverifikasi melalui triangulasi, serta dirumuskan sebagai <em>insight statement</em> yang siap dieksekusi tim produk.</p>

  <details>
  <summary><h3>A. Pengkodean Terbuka dan Aksial (Thematic Analysis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan tahapan analisis tematik Braun &amp; Clarke dari pembacaan ulang data mentah hingga pengelompokan tema utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam fase analisis tematik: familiarisasi hingga pelaporan</li>
    <li><em>Open coding</em> (label faktual dekat data) vs <em>axial coding</em> (relasi tema)</li>
    <li>Pembuatan buku kode (<em>codebook</em>) konsisten untuk kerja tim</li>
    <li>Uji kesepakatan antar-pengkode (<em>inter-coder check</em>) sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Kode</em> adalah label ringkas yang menandai satu unit makna dalam data kualitatif; <em>tema</em> adalah pola lebih luas yang mengikat beberapa kode terkait. Kesepakatan antar-pengkode sederhana dihitung <code>PA = N_sepakat / N_total_kutipan</code> (target praktis ≥ 80%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan pengkodean dalam 4 langkah: (1) baca penuh 2 transkrip pertama untuk menangkap konteks; (2) beri label ringkas pada setiap pernyataan relevan; (3) uji coba <em>codebook</em> bersama 1 rekan pada 20 kutipan acak dan diskusikan ketidaksepakatan hingga <code>PA ≥ 0,80</code>; (4) terapkan ke seluruh data dan kelompokkan kode menjadi 4–6 tema.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua peneliti mengkodekan 25 kutipan wawancara fintech dan sepakat pada 21 kutipan (<code>PA = 21/25 = 84%</code>). Empat perbedaan muncul antara kode <em>'biaya tersembunyi'</em> dan <em>'kurang transparan'</em>, sehingga keduanya didefinisikan ulang secara tegas di buku kode. Latihan: beri kode terbuka untuk 4 kutipan pengguna aplikasi pesan makanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak statistik analisis teks otomatis (NLP).</p>

  <h4>Keterkaitan</h4>
  <p>Mengolah bahan mentah dari Bab 3.E dan Bab 4.E menjadi fondasi pemodelan Persona di Bab 8; merujuk Braun &amp; Clarke (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis kesimpulan dari 1–2 kutipan paling dramatis tanpa membaca dan mengkode seluruh kumpulan catatan.</p>

  </details>

  <details>
  <summary><h3>B. Diagram Afinitas (Affinity Mapping) Kolaboratif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memfasilitasi sesi <em>affinity mapping</em> lintas fungsi untuk mengelompokkan observasi menjadi tema terstruktur tanpa dominasi opini senior.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis 1 observasi faktual per catatan (<em>atomic note</em>) lengkap dengan kode partisipan</li>
    <li>Pengelompokan tanpa bicara (<em>silent clustering</em>) untuk menekan bias otoritas</li>
    <li>Memberi judul kelompok berupa pernyataan bermakna (bukan kata benda tunggal)</li>
    <li>Menentukan prioritas kelompok temuan melalui <em>dot voting</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Atomic note</em> memuat satu fakta spesifik disertai kode asal, misalnya <code>[P04] Menutup pop-up promo 3× sebelum berhasil mencari menu transfer</code>. Judul klaster yang baik berupa kalimat lengkap sudut pandang pengguna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fasilitasi lokakarya 90 menit: (1) siapkan 100–200 catatan bertanda kode partisipan; (2) lakukan 20 menit pengelompokan diam agar semua anggota setara; (3) beri nama klaster dalam bentuk pernyataan temuan (contoh: <em>'Saya tidak yakin apakah pembayaran saya sudah berhasil'</em>); (4) petakan keterkaitan antar-klaster dan pilih 3 tema prioritas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 140 catatan 10 wawancara e-commerce, terbentuk 14 klaster tingkat pertama yang dirangkum menjadi 4 tema makro. Tema <em>'Ketidakpastian estimasi ongkir memicu batal beli'</em> didukung oleh 8 dari 10 partisipan (<code>80%</code>). Latihan: ubah 3 label klaster abstrak seperti <em>'Keamanan'</em> menjadi judul pernyataan berbasis pengguna.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik brainstorming ideasi solusi UI.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan hasil pengkodean Bab 7.A ke perancangan Empathy Map (Bab 9) dan Journey Map (Bab 10); mengacu pada Kalbach (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat klaster bertajuk kata umum seperti <em>'Masalah Pembayaran'</em> yang terlalu kabur sehingga tim tidak tahu apa tindakan desainnya.</p>

  </details>

  <details>
  <summary><h3>C. Membedakan Pola Kuat dari Anekdot Tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi bobot bukti kualitatif menggunakan frekuensi kemunculan, kedalaman dampak, dan keragaman segmen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria kekuatan pola: frekuensi partisipan unik (<code>n_unik</code>)</li>
    <li>Menghitung bobot dampak terhadap penyelesaian tugas inti</li>
    <li>Kapan anekdot tunggal tetap penting (kasus risiko keamanan atau regulasi)</li>
    <li>Membuat tabel ringkas bukti per tema</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi dihitung berdasarkan jumlah <em>partisipan unik</em> yang mengalami isu tersebut, bukan jumlah kali satu orang mengulanginya. Proporsi dukungan tema ditulis <code>f_tema = n_unik / N_total</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai setiap tema dengan 3 cek: (1) hitung <code>n_unik</code> (jangan gandakan dari 1 peserta vokal); (2) periksa apakah isu muncul di lebih dari satu sub-segmen; (3) beri skor dampak 1–3 (1 = gangguan minor, 3 = gagal total/berisiko hukum); (4) laporkan tema minor secara jujur dengan label <em>'temuan awal / perlu validasi'</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peserta <code>P02</code> mengeluhkan font terlalu kecil sebanyak 7 kali, tetapi 9 peserta lain tidak menyebutkannya (<code>f_tema = 1/10 = 10%</code>). Sebaliknya, 6 peserta berbeda masing-masing sekali kesulitan menemukan tombol batalkan pesanan (<code>f_tema = 6/10 = 60%</code>), sehingga wajib menjadi prioritas lebih tinggi. Latihan: urutkan prioritas 4 tema berdasarkan <code>f_tema</code> dan skor dampak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji hipotesis non-parametrik.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah over-generalisasi temuan sebelum dibentuk menjadi Persona di Bab 8.B; merujuk Patton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun ulang seluruh alur produk hanya karena satu suara vokal yang kebetulan paling emosional saat wawancara.</p>

  </details>

  <details>
  <summary><h3>D. Triangulasi Data Kualitatif dan Kuantitatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan temuan wawancara/observasi dengan data survei atau analitik produk untuk meningkatkan keyakinan keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat bentuk triangulasi (data, peneliti, metode, teori)</li>
    <li>Menghubungkan <em>'apa/berapa banyak'</em> (kuantitatif) dengan <em>'mengapa'</em> (kualitatif)</li>
    <li>Menangani temuan yang saling bertentangan antar-sumber</li>
    <li>Menyusun tabel bukti gabungan (<em>evidence matrix</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Triangulasi adalah verifikasi silang satu klaim riset menggunakan minimal dua jenis sumber data independen. Tingkat konvergensi ditandai: <code>Selaras</code> (saling menguatkan), <code>Melengkapi</code> (menambah konteks), atau <code>Bertentangan</code> (butuh investigasi lanjutan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laksanakan triangulasi: (1) tulis satu klaim utama produk; (2) isi kolom bukti kuantitatif (analitik/survei) dan kualitatif (kutipan/observasi); (3) tandai status keselarasan; (4) bila bertentangan, periksa perbedaan definisi metrik, periode pengambilan data, atau bias sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analitik menunjukkan 38% drop-off di halaman unggah KTP (<em>apa</em>), survei pasca-gagal mencatat 54% memilih <em>'foto ditolak'</em> (<em>berapa banyak</em>), dan observasi 8 pengguna memperlihatkan pantulan cahaya lampu membuat sistem OCR gagal membaca NIK (<em>mengapa</em>). Latihan: buat matriks triangulasi untuk kasus penurunan retensi hari ke-7 aplikasi kebugaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi gudang data SQL atau dashboard BI (Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil Bab 3–6 menjadi keputusan produk yang kokoh; mengacu pada Sauro &amp; Lewis (2016) dan Patton (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan data analitik yang berlawanan dengan hasil wawancara hanya karena ingin mempertahankan narasi presentasi yang rapi.</p>

  </details>

  <details>
  <summary><h3>E. Menulis Insight Statement yang Dapat Ditindaklanjuti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pernyataan wawasan (<em>insight statement</em>) terstruktur yang memicu desain solusi tanpa langsung mendikte fitur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anatomi insight: konteks + kebutuhan/hambatan + alasan + dampak</li>
    <li>Perbedaan antara fakta mentah, opini, dan insight yang tajam</li>
    <li>Mengubah insight menjadi pertanyaan <em>How Might We</em> (HMW)</li>
    <li>Menautkan setiap insight dengan bukti sumber dan tingkat keyakinan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Insight statement</em> bukan sekadar rangkuman fakta, melainkan penjelasan berbasis bukti mengenai <em>mengapa</em> pengguna berperilaku demikian dan apa implikasinya bagi desain. Format baku: <code>[Pengguna/Konteks] membutuhkan/kesulitan [X] karena [akar masalah Y], yang berdampak pada [konsekuensi Z]</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumuskan insight dalam 4 langkah: (1) mulai dari tema terverifikasi hasil Bab 7.C–D; (2) hilangkan solusi spesifik (seperti <em>'butuh tombol merah'</em>); (3) sertakan bukti kuantitatif atau kode kutipan di akhir; (4) turunkan menjadi 1–2 pertanyaan HMW untuk sesi ideasi tim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fakta: <em>'6 dari 10 pengguna keluar di halaman biaya'</em>. Insight: <em>'Pembeli pemula menunda checkout karena biaya admin baru muncul di langkah terakhir sehingga memicu rasa tertipu dan batal beli (6/10 sesi wawancara; 34% drop-off analitik).'</em> HMW: <em>'Bagaimana kita menampilkan estimasi total biaya sejak awal tanpa memperumit tampilan?'</em> Latihan: ubah 3 fakta observasi menjadi <em>insight statement</em> + HMW.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan dokumen PRD teknis engineering.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab sintesis dan menjadi bahan bakar utama Persona (Bab 8) serta User Story (Bab 12); merujuk Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamaratakan fakta deskriptif biasa sebagai insight sehingga tim desain tidak mendapat pemahaman mendalam tentang motivasi pengguna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Penyusunan Persona Berbasis Data</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan persona berbasis riset dari karikatur fiktif, mengajarkan teknik pemetaan variabel perilaku, segmentasi klaster persona, validasi keakuratan, serta pencegahan stereotip.</p>

  <details>
  <summary><h3>A. Proto-Persona vs Persona Berbasis Riset Empiris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kapan menggunakan proto-persona sementara dan bagaimana meningkatkannya menjadi persona berbasis data riset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>proto-persona</em> sebagai hipotesis awal tim</li>
    <li>Perbedaan kunci dengan persona berbasis riset (Cooper et al., 2014)</li>
    <li>Rencana transisi dari asumsi menuju validasi lapangan</li>
    <li>Risiko bisnis bila memperlakukan proto-persona sebagai fakta permanen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Proto-persona</em> disusun cepat melalui lokakarya asumsi internal (belum divalidasi data lapangan), sedangkan <em>research-based persona</em> dibentuk dari pola perilaku nyata hasil wawancara, observasi, dan survei. Status artefak wajib ditandai <code>[ASUMSI]</code> atau <code>[TERVALIDASI n=..]</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah peningkatan persona: (1) bangun 2–3 proto-persona di awal proyek hanya untuk menyelaraskan bahasa tim; (2) tandai bagian yang paling spekulatif sebagai hipotesis; (3) uji melalui wawancara dan survei (Bab 3 &amp; 5); (4) perbarui atau buang segmen yang tidak didukung bukti empiris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim edukasi mengasumsikan semua pembeli kursus adalah mahasiswa usia 19–22 tahun (proto-persona). Setelah 14 wawancara dan survei <code>n = 250</code>, ternyata 62% adalah karyawan usia 26–34 tahun yang belajar sepulang kerja di ponsel. Latihan: beri label status bukti pada 4 pernyataan profil pengguna yang Anda buat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persona pemasaran demografis untuk kampanye iklan media sosial.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah hasil sintesis Bab 7 menjadi model pengguna konkret; merujuk Cooper et al. (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Memajang poster proto-persona di dinding kantor selama dua tahun tanpa pernah memverifikasinya dengan satu pun pengguna nyata.</p>

  </details>

  <details>
  <summary><h3>B. Variabel Perilaku dan Pemetaan Spektrum Pengguna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan variabel perilaku pembeda dan memetakan partisipan riset pada garis spektrum untuk menemukan klaster alami.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih variabel perilaku (frekuensi, tujuan, toleransi risiko, literasi digital)</li>
    <li>Menghindari variabel demografis murni yang tidak memengaruhi interaksi</li>
    <li>Teknik plotting partisipan pada garis spektrum 5–8 sumbu</li>
    <li>Mendeteksi pengelompokan partisipan yang konsisten</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut metode <em>Goal-Directed Design</em> (Cooper et al., 2014), pengelompokan persona wajib didasarkan pada tujuan dan perilaku, bukan usia atau profesi semata. Setiap variabel digambarkan sebagai rentang dua kutub <code>[Kutub A ————— Kutub B]</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemetaan: (1) tulis 6–8 variabel perilaku relevan dengan produk; (2) tempatkan setiap kode partisipan (<code>P01–P12</code>) di sepanjang garis spektrum; (3) cari kelompok partisipan yang cenderung menempati posisi berdekatan pada mayoritas sumbu; (4) pisahkan satu klaster bila tujuan utamanya bertolak belakang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi investasi ritel, variabel <em>Frekuensi Cek Portofolio</em> (jarang vs harian) dan <em>Toleransi Risiko</em> (konservatif vs agresif) mengelompokkan <code>P01, P04, P07, P09</code> di kutub jarang-konservatif, sedangkan <code>P02, P05, P11</code> di kutub harian-agresif — meski usia mereka tersebar dari 24 hingga 48 tahun. Latihan: susun 5 variabel perilaku untuk aplikasi booking tiket kereta api.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasterisasi k-means menggunakan Python.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan metode Cooper et al. (2014) langsung dari catatan terkode Bab 7.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat dua persona berbeda semata karena satu tinggal di Jakarta dan satu di Medan padahal cara mereka memakai aplikasi identik.</p>

  </details>

  <details>
  <summary><h3>C. Segmentasi Klaster: Persona Primer, Sekunder, dan Anti-Persona</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan hierarki fokus desain dengan membedakan persona primer, sekunder, tambahan, dan anti-persona.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik <em>primary persona</em> (fokus utama arsitektur antarmuka)</li>
    <li>Peran <em>secondary persona</em> (kebutuhan tambahan tanpa merusak primer)</li>
    <li>Menetapkan <em>anti-persona</em> (bukan target produk)</li>
    <li>Batas jumlah ideal persona per produk (3–4 persona aktif)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Primary persona</em> adalah satu model pengguna yang kebutuhannya tidak dapat dipenuhi jika desain dioptimalkan untuk persona lain. <em>Anti-persona</em> secara eksplisit mendokumentasikan kelompok yang tidak dilayani agar tim tidak terdistraksi <em>feature creep</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan prioritas: (1) pilih 1 persona primer per antarmuka utama yang paling selaras dengan tujuan bisnis dan cakupan fitur; (2) evaluasi apakah kebutuhan persona sekunder dapat diakomodasi tanpa memperrumit alur primer; (3) dokumentasikan minimal 1 anti-persona beserta alasan bisnisnya; (4) tinjau ulang hierarki tiap kali produk masuk segmen baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aplikasi kasir UMKM, <em>primary persona</em> adalah pemilik warung tunggal tanpa staf akuntansi (butuh input ≤ 3 ketukan); <em>secondary</em> adalah pemilik 3 cabang (butuh ekspor CSV mingguan di menu pengaturan); <em>anti-persona</em> adalah jaringan supermarket besar dengan ERP khusus. Latihan: klasifikasikan 3 segmen pengguna untuk aplikasi catatan belajar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas segmentasi harga paket SaaS B2B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga fokus saat menulis User Story di Bab 12 dan User Flow di Bab 13; mengacu pada Cooper et al. (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat 10 persona sekaligus dan menganggap semuanya sama-sama primer sehingga antarmuka penuh kompromi dan membingungkan.</p>

  </details>

  <details>
  <summary><h3>D. Struktur Dokumen Persona yang Ringkas dan Dapat Divalidasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun halaman persona satu layar yang padat bukti, menautkan kutipan asli, serta menyertakan tujuan, hambatan, dan konteks perangkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen wajib: nama peran, tujuan inti, perilaku kunci, hambatan, konteks</li>
    <li>Mencantumkan ukuran basis bukti (<code>n</code> wawancara / survei) dan tanggal</li>
    <li>Menyertakan contoh perangkat dan kondisi jaringan (relevan di Indonesia)</li>
    <li>Format kartu mudah dibaca oleh developer dan PM saat sprint</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kartu persona yang sehat terdiri atas maksimal 1 halaman (sekitar 250–350 kata) dengan blok wajib: <code>Tujuan</code>, <code>Pola Perilaku</code>, <code>Pain Points</code>, <code>Konteks Teknologi</code>, <code>Kutipan Bukti</code>, dan <code>Metadataset (n, tanggal)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persona dengan urutan: (1) beri label peran deskriptif (contoh: <em>'Pembeli Hemat Terencana'</em>); (2) isi 3 tujuan akhir pengguna (bukan daftar fitur yang diminta); (3) tambahkan kutipan asli dari partisipan klaster tersebut; (4) cantumkan metadata sumber data dan jadwalkan peninjauan tiap 6–12 bulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Persona <em>'Pemilik Toko Berbasis Chat'</em> mencantumkan metadata <code>Basis: 9 wawancara + n=180 survei (Okt 2026)</code>, perangkat Android RAM 4 GB di jaringan 4G tidak stabil, tujuan <em>'menjawab pembeli secepat mungkin tanpa salah hitung ongkir'</em>, serta 2 kutipan verbatim. Latihan: pangkas narasi hobi fiktif 3 paragraf menjadi 4 poin perilaku relevan produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain grafis poster atau ilustrasi karakter (Buku 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi Empathy Map (Bab 9) dan Journey Map (Bab 10); merujuk Hall (2019) dan Cooper et al. (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi kartu persona dengan detail kosmetik tak relevan seperti <em>'suka minum latte dan menonton film Korea'</em> sambil melupakan tujuan penggunaan aplikasi.</p>

  </details>

  <details>
  <summary><h3>E. Menghindari Stereotip, Bias Demografis, dan Pengusangan Persona</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit dokumen persona terhadap bias gender, usia, sosial-ekonomi, serta merencanakan pemeliharaan berkala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendeteksi asumsi stereotip berdasarkan nama, foto, atau lokasi</li>
    <li>Penggunaan ilustrasi netral dibanding foto stok yang bias</li>
    <li>Mekanisme pembaruan data seiring evolusi perilaku pasar</li>
    <li>Tanda-tanda persona sudah usang (<em>stale persona</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persona yang bias muncul ketika atribut demografis sempit dikaitkan secara kaku dengan kemampuan teknis (misalnya mengasumsikan semua lansia tidak bisa memakai dompet digital). Daftar periksa audit: <code>0</code> klaim tanpa bukti, <code>0</code> stereotip tersembunyi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit berkala tiap semester: (1) hapus penyebutan gender/usia jika tidak memengaruhi pola perilaku produk; (2) periksa apakah data basis berusia &gt; 18 bulan; (3) bandingkan ciri persona terhadap demografi pengguna aktif terbaru di analitik; (4) tandai bagian yang perlu riset pembaruan cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit terhadap persona <em>'Ibu Rumah Tangga Gaptek'</em> menunjukkan label tersebut bias dan bertentangan dengan data survei internal di mana 71% ibu rumah tangga pengguna aktif menyelesaikan transaksi QRIS mandiri tanpa bantuan. Label diganti menjadi <em>'Pengelola Anggaran Harian Berhati-hati'</em>. Latihan: evaluasi 2 deskripsi persona dari potensi bias stereotip.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan keberagaman dan inklusi SDM perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin integritas etis dari Bab 1.E dan menjaga relevansi repositori riset di Bab 18.A; merujuk Cooper et al. (2014) dan UU PDP (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan persona tahun 2020 terus dipakai untuk merancang produk tahun 2026 meski kebiasaan pembayaran digital telah berubah drastis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Empathy Map dan Value Proposition Canvas</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi persona dengan dua alat visualisasi pemahaman pengguna: Empathy Map untuk menyarikan perspektif harian dan Value Proposition Canvas (VPC) untuk memastikan kesesuaian produk dengan kebutuhan nyata.</p>

  <details>
  <summary><h3>A. Anatomi Empat Kuadran Empathy Map</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan data riset ke empat kuadran <em>Says, Thinks, Does, Feels</em> serta dua bagian bawah (<em>Pains</em> dan <em>Gains</em>) tanpa merekayasa isi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan bukti langsung (<em>Says, Does</em>) vs inferensi hati-hati (<em>Thinks, Feels</em>)</li>
    <li>Mengisi setiap kuadran hanya dari kode partisipan nyata</li>
    <li>Menemukan kontradiksi bermakna (misalnya <em>Says</em> ≠ <em>Does</em>)</li>
    <li>Skala peta: per satu wawancara vs agregat satu persona</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Empathy Map</em> menyusun perspektif pengguna di sekitar 4 kuadran utama: <code>Says</code> (kutipan verbatim), <code>Thinks</code> (keyakinan atau kekhawatiran yang terungkap), <code>Does</code> (aksi fisik/digital teramati), dan <code>Feels</code> (kondisi emosional). Tanda sumber wajib dicantumkan, misalnya <code>(P03, P08)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengisian: (1) tempatkan satu persona spesifik di tengah peta; (2) isi <code>Says</code> dan <code>Does</code> lebih dulu dari transkrip dan catatan observasi; (3) turunkan <code>Thinks</code> dan <code>Feels</code> hanya bila ada bukti verbal/ekspresi pendukung; (4) soroti kontradiksi antara ucapan dan tindakan sebagai bahan <em>insight</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kontradiksi pada studi keamanan sandi: di kuadran <code>Says</code> tertulis <em>'Keamanan itu nomor satu'</em> <code>(P02, P06)</code>, tetapi di kuadran <code>Does</code> tercatat menggunakan tanggal lahir sebagai PIN di 3 aplikasi berbeda. Ini mengungkap kebutuhan kemudahan autentikasi biometrik. Latihan: isi 4 kuadran untuk pengguna yang sering menunda pengisian form KYC.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan tampilan kuesioner psikologi afektif.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam persona (Bab 8) dan menyuplai bahan ke Value Proposition Canvas (Subbab 9.C); mengacu pada Kalbach (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi kuadran <code>Thinks</code> dan <code>Feels</code> dengan tebakan bebas tanpa satu pun kutipan atau observasi pendukung.</p>

  </details>

  <details>
  <summary><h3>B. Memetakan Pains dan Gains Berdasarkan Bukti Empiris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan hambatan nyata (<em>pains</em>) dari keinginan generik serta menilai tingkat kepentingan setiap <em>gain</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kategori pains: hambatan fungsional, risiko, dan emosi negatif</li>
    <li>Kategori gains: wajib ada (<em>required</em>), diharapkan, hingga kejutan</li>
    <li>Memberi peringkat prioritas berdasarkan keparahan dan frekuensi</li>
    <li>Menghindari daftar panjang tanpa pengurutan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Pains</em> adalah segala biaya, hambatan, atau risiko yang mengganggu pengguna sebelum, saat, dan sesudah menjalankan tugas. <em>Gains</em> adalah hasil dan manfaat yang diinginkan. Prioritas ditulis dengan pasangan <code>(Tingkat Keparahan 1–5; Frekuensi 1–5)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar terurut: (1) salin semua hambatan dari Empathy Map; (2) kelompokkan berdasarkan kategori; (3) beri skor keparahan dan frekuensi bersama tim produk; (4) simpan 3–5 <em>pains</em> dan <em>gains</em> teratas untuk dicocokkan ke Value Map.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada layanan pengiriman barang: <em>pain</em> <em>'Status resi berhenti 2 hari tanpa penjelasan'</em> mendapat skor <code>(5; 4)</code> (produk perkalian 20), sedangkan <em>'Stiker paket kurang menarik'</em> mendapat <code>(1; 2)</code> (skor 2). Latihan: klasifikasikan 4 pernyataan pengguna aplikasi belajar bahasa menjadi <em>pain</em> atau <em>gain</em> beserta peringkatnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan <em>customer lifetime value</em> finansial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi sisi kanan Value Proposition Canvas di Subbab 9.C; merujuk Osterwalder et al. (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan setiap keluhan kecil dengan hambatan kritis sehingga sumber daya desain terpecah.</p>

  </details>

  <details>
  <summary><h3>C. Value Proposition Canvas: Customer Profile vs Value Map</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun dua sisi <em>Value Proposition Canvas</em> (Profil Pelanggan dan Peta Nilai) serta menjaga pemetaan satu-ke-satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi kanan: <em>Customer Jobs, Pains, Gains</em></li>
    <li>Sisi kiri: <em>Products &amp; Services, Pain Relievers, Gain Creators</em></li>
    <li>Membedakan fitur produk dari manfaat nyata bagi pengguna</li>
    <li>Verifikasi kecocokan bahasa antara kedua sisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Value Proposition Canvas</em> (Osterwalder et al., 2014) memetakan kecocokan antara <code>Customer Profile</code> (kebutuhan berbasis riset) dan <code>Value Map</code> (tawaran solusi tim). Kecocokan struktural (<em>Problem–Solution Fit</em>) tercapai bila setiap <em>pain/gain</em> prioritas teratas memiliki pasangan solusi eksplisit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lengkapi kedua sisi: (1) mulai selalu dari sisi kanan menggunakan hasil riset Bab 7–9.B; (2) urutkan dari paling penting ke paling kurang penting; (3) bangun sisi kiri secara ringkas — hanya masukkan pereda <em>pain</em> yang benar-benar mengurangi hambatan utama; (4) hubungkan pasangan yang cocok dengan garis atau kode <code>PR1 → P1</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <code>P1</code> <em>'Takut salah transfer karena nama rekening disingkat'</em>, <code>PR1</code> adalah <em>'Tampilkan nama lengkap terverifikasi dan riwayat foto toko sebelum tombol Konfirmasi'</em>. Jika 1 dari 3 <em>pain</em> teratas belum punya pasangan <code>PR</code>, tandai sebagai celah nilai (<em>value gap</em>). Latihan: susun 3 pasangan <code>P–PR</code> dan <code>G–GC</code> untuk aplikasi dompet digital mahasiswa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Business Model Canvas 9 blok secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pemahaman pengguna (Bab 8–9.B) dengan perumusan Jobs-to-be-Done di Bab 11; mengacu pada Osterwalder et al. (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi sisi kiri (daftar fitur yang ingin dibuat engineer) terlebih dahulu lalu memaksa sisi kanan agar sesuai dengan fitur tersebut.</p>

  </details>

  <details>
  <summary><h3>D. Menguji Fit Produk–Kebutuhan Melalui Bukti Eksperimen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel pengujian untuk memvalidasi apakah pasangan <em>Pain Reliever</em> dan <em>Gain Creator</em> benar-benar dihargai pengguna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah klaim VPC menjadi kartu pengujian (<em>test card</em>)</li>
    <li>Memilih tingkat bukti: wawancara konsep, landing page, hingga prototipe</li>
    <li>Menetapkan ambang kuantitatif lulus/gagal eksperimen</li>
    <li>Mengukur skor <em>fit</em> berdasarkan persentase item tervalidasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kecocokan tervalidasi dihitung sederhana sebagai <code>Fit = N_pasangan_terbukti / N_pasangan_prioritas × 100%</code>. Bukti dianggap valid hanya jika melewati ambang batas yang dikunci <em>sebelum</em> eksperimen dimulai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi dalam 4 langkah: (1) pilih 3 pasangan <code>PR/GC</code> paling kritis; (2) tulis hipotesis <em>'Kami yakin [pengguna] akan [aksi terukur] jika diberikan [solusi]'</em>; (3) jalankan uji murah (misalnya prototipe atau <em>concept test</em>); (4) perbarui status VPC menjadi <code>Terbukti</code>, <code>Ditolak</code>, atau <code>Revisi</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 4 pasangan prioritas aplikasi manajemen kasir kecil, uji prototipe dan survei menunjukkan 3 pasangan terbukti (misalnya notifikasi jatuh tempo otomatis dipakai 85% responden), sedangkan 1 pasangan (laporan pajak otomatis) hanya diminati 15%. Skor <code>Fit = 3/4 = 75%</code>; fitur laporan pajak ditunda. Latihan: rancang 1 <em>test card</em> dengan ambang lulus terukur untuk fitur pengingat belanja.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji <em>product-market fit</em> skala pertumbuhan pasca-peluncuran.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penentuan fitur MVP sebelum menyusun User Story Mapping di Bab 12.C; merujuk Osterwalder et al. (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sebuah fitur sudah <em>fit</em> hanya karena pengguna berkata <em>'keren'</em> tanpa ada perilaku atau komitmen penggunaan.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi Empathy Map dan VPC ke Paket Artefak Riset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan Persona, Empathy Map, dan VPC dalam satu paket referensi ringkas yang mudah dirujuk saat desain sprint.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjaga konsistensi kode ID antar-dokumen (<code>P01</code>, <code>INS-02</code>, <code>PR-01</code>)</li>
    <li>Format penyimpanan ringkas di Figma/Miro/Notion</li>
    <li>Pencegahan duplikasi informasi antara persona dan empathy map</li>
    <li>Ritual pembaruan singkat di akhir setiap siklus riset</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Traceability chain</em> (rantai keterlacakan) menghubungkan data mentah hingga spesifikasi produk melalui penanda unik: <code>[Bukti: P04] → [Insight: INS-02] → [Pain: PN-01] → [Solusi: PR-01]</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasikan artefak dalam 3 langkah: (1) letakkan ringkasan Persona sebagai kepala dokumen; (2) lampirkan Empathy Map untuk konteks harian dan VPC untuk fokus solusi; (3) cantumkan tautan balik ke folder transkrip dan tanggal pembaruan terakhir di sudut dokumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika seorang PM mempertanyakan mengapa fitur konfirmasi ganda wajib ada di layar transfer, peneliti dapat menelusuri rantai <code>PR-03 ← PN-02 ← INS-04 ← [P02, P05, P09, P11]</code> dalam waktu kurang dari 30 detik. Latihan: tuliskan 1 rantai keterlacakan lengkap dari satu kutipan wawancara hingga kandidat fitur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas administrasi akses pengguna perangkat lunak manajemen proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8–9 menuju pemetaan perjalanan pengguna lintas waktu di Bab 10; selaras dengan Kalbach (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat 5 kanvas terpisah dengan versi data berbeda-beda sehingga tim desain dan PM bekerja memakai asumsi yang saling bertentangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Customer Journey Map dan Service Blueprint</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pemetaan pengalaman pengguna lintas waktu dan saluran melalui Customer Journey Map serta mengungkap proses belakang layar organisasi melalui Service Blueprint.</p>

  <details>
  <summary><h3>A. Elemen Inti Customer Journey Map</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kerangka <em>Customer Journey Map</em> lengkap mulai dari tahap perjalanan, titik sentuh, aksi, kurva emosi, hingga peluang perbaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu horizontal (tahap pra-pakai, saat pakai, pasca-pakai)</li>
    <li>Lapisan vertikal: aksi, <em>touchpoint</em>, pemikiran, emosi, pain point, peluang</li>
    <li>Skala kurva emosi <code>−2</code> (sangat frustrasi) hingga <code>+2</code> (sangat puas)</li>
    <li>Penetapan pemilik tindak lanjut untuk setiap peluang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Customer Journey Map</em> (CJM) memvisualisasikan urutan pengalaman satu persona dalam mencapai satu tujuan tertentu lintas saluran. Titik sentuh (<em>touchpoint</em>) adalah setiap titik interaksi antara pengguna dan layanan (aplikasi, CS WhatsApp, kurir, email).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun CJM dalam 4 langkah: (1) kunci satu persona dan satu skenario tujuan spesifik; (2) bagi perjalanan menjadi 5–7 tahap berurutan; (3) isi aksi, titik sentuh, dan kutipan bukti per tahap; (4) gambar kurva emosi dan tandai lembah terendah sebagai prioritas perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada skenario pengajuan klaim asuransi kesehatan: tahap 1 (Cari info, emosi <code>0</code>), tahap 2 (Unggah dokumen, <code>−1</code>), tahap 3 (Tunggu verifikasi 5 hari tanpa kabar, <code>−2</code>), tahap 4 (Pencairan dana, <code>+1</code>). Lembah utama berada di tahap 3 sehingga prioritasnya adalah pelacakan status transparan. Latihan: susun 5 tahap perjalanan pengguna memesan tiket kereta mudik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan visual infografis akhir (Buku 13).</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan bukti kronologis dari Diary Study (Bab 6.E) dan persona (Bab 8); merujuk Kalbach (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar CJM terlalu luas mencakup seluruh umur pelanggan sehingga rincian hambatan spesifik di tiap layar menjadi hilang.</p>

  </details>

  <details>
  <summary><h3>B. Current-State vs Future-State Journey Map</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peta kondisi saat ini (berbasis bukti riset) dari peta visi masa depan (berbasis konsep desain).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan <em>current-state map</em> untuk menyamakan diagnosa masalah</li>
    <li>Pemanfaatan <em>future-state map</em> untuk merancang pengalaman ideal</li>
    <li>Menghitung selisih waktu dan langkah antara kondisi kini dan target</li>
    <li>Menjaga label jelas agar tim tidak mengira peta masa depan adalah fakta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Current-state</em> wajib berbasis data observasi/wawancara nyata (diberi label <code>[AKTUAL]</code>), sedangkan <em>future-state</em> adalah hipotesis desain yang ditargetkan (<code>[RANCANGAN]</code>). Efisiensi perjalanan diukur dari rasio pengurangan langkah <code>ΔL = (L_lama − L_baru) / L_lama × 100%</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun transisi: (1) dokumentasikan CJM <em>current-state</em> beserta jumlah langkah, waktu tunggu, dan skor emosi; (2) soroti 2–3 tahap terburuk; (3) rancang <em>future-state</em> dengan memangkas langkah tak perlu atau menambahkan kepastian status; (4) konversikan perubahan utama menjadi <em>user story</em> di Bab 12.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proses pengembalian barang e-commerce saat ini memerlukan <code>9</code> langkah manual dan <code>4 hari</code> tunggu verifikasi. Peta <em>future-state</em> mengusulkan pemindaian barcode di gerai terdekat sehingga menjadi <code>4</code> langkah (<code>ΔL = (9−4)/9 = 55,6%</code> lebih ringkas) dan <code>1 hari</code> verifikasi. Latihan: buat perbandingan <em>current</em> vs <em>future</em> untuk registrasi rekening baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen perubahan organisasi skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan diagnosa masalah Bab 7 dengan target desain prototipe di Bab 15; mengacu pada Kalbach (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membuat <em>future-state map</em> yang penuh fantasi teknologi tanpa memahami kendala nyata pada <em>current-state</em>.</p>

  </details>

  <details>
  <summary><h3>C. Service Blueprint: Frontstage, Backstage, dan Line of Visibility</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan keterhubungan antara pengalaman pelanggan di depan layar dan proses internal tim di belakang layar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima lapisan baku: bukti fisik, aksi pelanggan, <em>frontstage</em>, <em>backstage</em>, proses pendukung</li>
    <li>Fungsi garis interaksi dan <em>line of visibility</em></li>
    <li>Mendeteksi titik kegagalan sistem internal yang memicu emosi negatif pengguna</li>
    <li>Kolaborasi bersama tim CS, operasional, dan legal saat menyusun blueprint</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Service Blueprint</em> memperluas CJM ke bawah dengan memisahkan apa yang terlihat pengguna (<em>frontstage</em>) dari apa yang tersembunyi (<em>backstage</em>) lewat <code>Line of Visibility</code>. Garis <code>Line of Internal Interaction</code> memisahkan staf garis depan dari sistem pendukung seperti server atau bank mitra.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun blueprint: (1) salin baris tahap dan aksi pelanggan dari CJM; (2) tulis interaksi visible staf/antarmuka di <em>frontstage</em>; (3) dokumentasikan pekerjaan internal tersembunyi di <em>backstage</em>; (4) tandai bottleneck dengan ikon <code>F</code> (titik gagal) dan waktu tunggu <code>T_wait</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika pelanggan melihat pesan <em>'Pesanan sedang diproses'</em> selama 48 jam di <em>frontstage</em>, Service Blueprint mengungkap penyebab di <em>backstage</em>: tim gudang hanya mengimpor berkas CSV pesanan sekali sehari pukul 17.00. Mengubah proses menjadi sinkronisasi API memangkas waktu tunggu rata-rata dari <code>24 jam</code> menjadi <code>5 menit</code>. Latihan: gambar 4 lapisan blueprint untuk kasus gagal tarik tunai tanpa kartu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram arsitektur microservice teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Mengekstrak temuan operasional dari <em>shadowing</em> (Bab 4.B) ke peta sistem utuh; merujuk Kalbach (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan antarmuka UI semata atas pengalaman buruk yang sebenarnya berasal dari keterlambatan proses manual di belakang layar.</p>

  </details>

  <details>
  <summary><h3>D. Kalkulasi Skor Dampak Pain Point untuk Prioritas Perbaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeringkat hambatan pada CJM dan Service Blueprint menggunakan metrik gabungan keparahan, frekuensi, dan biaya bisnis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala keparahan (1–5), frekuensi kemunculan (1–5), dan dampak bisnis (1–5)</li>
    <li>Menghitung indeks prioritas perbaikan <code>IPP</code></li>
    <li>Membedakan perbaikan cepat (<em>quick wins</em>) vs investasi struktural</li>
    <li>Menampilkan hasil prioritas pada matriks dampak vs usaha</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks prioritas pain point dihitung sebagai <code>IPP = Keparahan × Frekuensi × Dampak_Bisnis</code> (rentang <code>1–125</code>). Skor rasio efisiensi usaha ditulis <code>ROI_ux = IPP / Estimasi_Usaha</code> dengan usaha berskala 1 (sangat ringan) sampai 5 (sangat berat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laksanakan pemeringkatan: (1) daftarkan semua pain point dari CJM/blueprint; (2) beri skor keparahan dan frekuensi dari data riset, serta dampak bisnis dari PM; (3) hitung <code>IPP</code> dan <code>ROI_ux</code>; (4) pilih 2 perbaikan <em>quick win</em> dan 1 proyek strategis untuk kuartal berjalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pain point <em>'Gagal verifikasi OTP SMS saat sinyal lemah'</em> memiliki <code>K=5, F=4, D=5</code> (<code>IPP = 100</code>) dengan usaha 2 (opsi OTP WhatsApp), menghasilkan <code>ROI_ux = 50</code>. Bandingkan dengan <em>'Ganti animasi logo loading'</em> (<code>K=1, F=2, D=1</code>, <code>IPP=2</code>). Latihan: hitung <code>IPP</code> dan <code>ROI_ux</code> untuk 3 masalah aplikasi transportasi daring.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan finansial NPV atau proyeksi pendapatan tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan urutan prioritas perbaikan dengan penyusunan backlog Agile di Bab 12.E; selaras dengan Kalbach (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih perbaikan berdasarkan selera visual atau kemudahan teknis semata tanpa mempertimbangkan seberapa parah dan sering pengguna terdampak.</p>

  </details>

  <details>
  <summary><h3>E. Lokakarya Penyelarasan Lintas Fungsi dengan Peta Pengalaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memfasilitasi sesi penyelarasan 2 jam bersama PM, engineer, CS, dan bisnis menggunakan CJM atau Service Blueprint.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyiapkan papan kerja ringkas agar peserta tidak kewalahan</li>
    <li>Agenda waktu 120 menit: konteks bukti, telusur peta, prioritas, komitmen</li>
    <li>Mengatasi perbedaan sudut pandang antar-divisi dengan bukti kutipan</li>
    <li>Mendokumentasikan pemilik aksi dan tenggat tindak lanjut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil akhir lokakarya penyelarasan bukan papan penuh catatan tempel, melainkan tabel komitmen <code>Peluang | Divisi Pemilik | Langkah Berikutnya | Tenggat</code> yang disepakati bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan fasilitasi: (1) bagikan ringkasan peta H-1 agar peserta siap; (2) buka dengan 2 kutipan/klip singkat suara pengguna; (3) minta tiap divisi menambahkan fakta operasional yang terlewat; (4) kunci 3 fokus perbaikan teratas dan tetapkan nama pemilik sebelum menutup sesi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam lokakarya layanan logistik, staf CS mengoreksi asumsi tim produk tentang keluhan utama: ternyata 60% tiket telepon berkaitan dengan salah titik pin alamat, bukan keterlambatan kurir. Tiga pemilik aksi disepakati untuk dikerjakan pada sprint berikutnya. Latihan: susun agenda menit-demi-menit untuk lokakarya 90 menit tinjauan Journey Map.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik negosiasi anggaran tingkat eksekutif.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus pemodelan pengalaman sebelum masuk ke Jobs-to-be-Done (Bab 11) dan User Story (Bab 12); merujuk Kalbach (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengundang hanya sesama desainer ke lokakarya sehingga kendala teknis engineering dan aturan operasional lapangan tidak terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Jobs-to-be-Done dan Pemodelan Tugas Pengguna</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi persona dengan perspektif motivasi kausal Jobs-to-be-Done: merumuskan <em>job statement</em>, menganalisis gaya dorong-tarik perpindahan produk, menghitung <em>Opportunity Score</em> Ulwick, dan menjalankan wawancara <em>switch</em>.</p>

  <details>
  <summary><h3>A. Struktur Job Statement yang Bebas Solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis <em>job statement</em> tajam yang menangkap konteks situasional, tindakan utama, dan hasil kemajuan yang diinginkan pengguna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan fitur produk vs <em>job</em> mendasar pengguna</li>
    <li>Struktur baku: <em>Ketika [situasi], saya ingin [motivasi/tindakan], agar [hasil]</em></li>
    <li>Menentukan <em>job executor</em> dan lingkup <em>core functional job</em></li>
    <li>Memecah <em>job</em> besar menjadi peta langkah (<em>Job Map</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Jobs-to-be-Done</em> menyatakan bahwa pengguna tidak sekadar membeli produk, melainkan 'mempekerjakan' produk untuk mencapai kemajuan tertentu dalam situasi spesifik (Ulwick, 2016). Satu pernyataan wajib bebas dari nama teknologi atau UI tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumuskan job statement: (1) mulai dari situasi pemicu yang bisa diamati; (2) tuliskan kata kerja progres yang ingin diselesaikan pengguna; (3) akhiri dengan hasil terukur atau perasaan tenang yang dituju; (4) uji apakah pernyataan itu masih masuk akal meski teknologi saat ini diganti cara manual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rumusan buruk: <em>'Saya ingin memakai kalkulator cicilan'</em> (mengandung solusi). Rumusan baik: <em>'Ketika merencanakan pembelian motor bekas, saya ingin mengetahui apakah cicilan bulanan aman bagi kas keluarga, agar tidak gagal bayar di tengah jalan.'</em> Latihan: ubah 3 permintaan fitur aplikasi edukasi menjadi <em>job statement</em> bebas solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan spesifikasi teknis API fitur.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Persona (Bab 8) dan mempersiapkan format Job Story (Bab 12.B); mengacu pada Ulwick (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelipkan kata <em>'notifikasi push'</em> atau <em>'tombol filter'</em> ke dalam job statement sehingga membatasi eksplorasi solusi.</p>

  </details>

  <details>
  <summary><h3>B. Dimensi Fungsional, Emosional, dan Sosial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan satu pekerjaan pengguna ke dalam dimensi fungsional, emosional, dan sosial agar pesan dan desain produk menyentuh seluruh pendorong perilaku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Functional job</em>: tugas praktis yang harus tuntas</li>
    <li><em>Emotional job</em>: perasaan yang dicari atau dihindari</li>
    <li><em>Social job</em>: cara pengguna ingin dipandang oleh orang lain</li>
    <li>Mengaitkan ketiga dimensi pada produk fintech dan e-commerce Indonesia</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah keputusan penggunaan biasanya memiliki struktur <code>J = (F, E, S)</code> di mana <code>F</code> adalah sasaran teknis/operasional, <code>E</code> adalah keadaan batin yang ditargetkan, dan <code>S</code> adalah citra sosial di mata keluarga, rekan kerja, atau komunitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lengkapi pemetaan: (1) tulis tugas fungsional inti terlebih dulu; (2) tanyakan <em>'Bagaimana ia ingin merasa saat tugas itu selesai?'</em> untuk mengisi <code>E</code>; (3) tanyakan <em>'Apa yang ingin ditunjukkan kepada orang sekitarnya?'</em> untuk mengisi <code>S</code>; (4) jadikan ketiga dimensi sebagai kriteria evaluasi alur interaksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengirim uang ke orang tua di kampung halaman: <code>F</code> = uang sampai tepat waktu tanpa biaya mahal; <code>E</code> = merasa tenang dan berbakti; <code>S</code> = dipandang sebagai anak yang bertanggung jawab dan dapat diandalkan. Latihan: uraikan dimensi <code>F, E, S</code> untuk seseorang yang memilih aplikasi kebugaran berbayar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis psikologi konsumen makro.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya pemahaman motivasi dari Empathy Map (Bab 9.A); merujuk Ulwick (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang produk keuangan hanya berfokus pada kecepatan teknis (<code>F</code>) sambil mengabaikan rasa takut salah transfer (<code>E</code>).</p>

  </details>

  <details>
  <summary><h3>C. Diagram Empat Gaya Perpindahan (Push, Pull, Anxiety, Habit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis alasan pengguna beralih atau gagal beralih ke produk baru menggunakan empat gaya Jobs-to-be-Done.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Push of the situation</em> (frustrasi terhadap cara lama)</li>
    <li><em>Pull of the new solution</em> (daya tarik produk baru)</li>
    <li><em>Anxiety of the new</em> (keraguan/takut mencoba)</li>
    <li><em>Habit of the present</em> (kenyamanan kebiasaan lama)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan berpindah terjadi bila gaya pendorong perubahan melampaui hambatan mempertahankan status quo: <code>(Push + Pull) &gt; (Anxiety + Habit)</code>. Bila tidak terpenuhi, pengguna akan tetap bertahan pada solusi lama meski tidak ideal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis perpindahan: (1) wawancara pengguna yang baru saja beralih atau membatalkan pendaftaran; (2) petakan kutipan spesifik ke keempat gaya; (3) identifikasi apakah hambatan terbesar berasal dari <em>anxiety</em> (butuh bukti kepercayaan) atau <em>habit</em> (butuh kemudahan migrasi data); (4) rancang intervensi UX tepat sasaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk merchant UMKM yang ragu pindah dari buku catatan ke aplikasi POS: <code>Push</code> = sering salah hitung stok akhir bulan; <code>Pull</code> = laporan laba otomatis harian; <code>Anxiety</code> = takut data hilang dan bingung pajak; <code>Habit</code> = terbiasa menulis cepat di kasir. Desain harus menekan <em>anxiety</em> lewat uji coba tanpa biaya dan backup transparan. Latihan: petakan 4 gaya untuk pengguna yang beralih dari kartu kredit fisik ke paylater.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi penetapan harga promo akuisisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan penyebab <em>drop-off</em> pada funnel adopsi produk; selaras dengan konsep riset perilaku Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah fitur baru terus-menerus untuk memperbesar <em>Pull</em> sambil mengabaikan <em>Anxiety</em> keamanan yang justru menahan pengguna.</p>

  </details>

  <details>
  <summary><h3>D. Opportunity Scoring (Algoritma Peluang Ulwick)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur dan memeringkat kebutuhan yang belum terlayani menggunakan rumus <em>Opportunity Score</em> dari survei kuantitatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun pasangan pertanyaan <em>Importance</em> (1–5) dan <em>Satisfaction</em> (1–5)</li>
    <li>Menghitung <code>OS = I + max(I − S, 0)</code> pada skala 0–20 (bila dinormalisasi 0–10)</li>
    <li>Interpretasi ambang peluang: underserved (&gt; 10), appropriately served, overserved</li>
    <li>Memetakan kebutuhan pada <em>Opportunity Landscape</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam metodologi <em>Outcome-Driven Innovation</em> (Ulwick, 2016), skor peluang (skala 0–20) dihitung memakai persentase <em>Top-2-Box</em>: <code>OS = I + max(I − S, 0)</code>, dengan <code>I</code> = skor kepentingan (0–10) dan <code>S</code> = skor kepuasan saat ini (0–10). Nilai <code>OS &gt; 12</code> menandakan peluang sangat tinggi (<em>underserved</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan perhitungan: (1) rumuskan 10–15 <em>desired outcome statements</em>; (2) survei minimal 100 pengguna mengenai tingkat kepentingan dan kepuasan tiap hasil; (3) konversi persentase <em>Top-2-Box</em> ke skala 0–10 (misalnya 80% → 8,0); (4) hitung <code>OS</code> dan urutkan dari terbesar ke terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil survei <code>n=150</code> untuk fitur pencarian rute transportasi: <em>'Mengetahui estimasi waktu tiba saat hujan deras'</em> mendapat <code>I = 9,0</code> (90% memilih 4–5) dan <code>S = 3,0</code> (30% puas), sehingga <code>OS = 9,0 + (9,0 − 3,0) = 15,0</code> (sangat <em>underserved</em>). Bandingkan dengan <em>'Mengganti warna ikon bus'</em> (<code>I=2,0, S=7,0 → OS=2,0</code>). Latihan: hitung <code>OS</code> bila <code>I = 8,2</code> dan <code>S = 5,5</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas survei harga Van Westendorp atau conjoint analysis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan survei kuantitatif Bab 5.F dengan prioritas fitur MVP di Bab 12.C; merujuk Ulwick (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan rata-rata mentah secara langsung tanpa menjaga batas <code>max(I − S, 0)</code> sehingga hasil yang sudah terlalu puas (<em>overserved</em>) menghasilkan nilai negatif menyesatkan.</p>

  </details>

  <details>
  <summary><h3>E. Wawancara Switch (Timeline Keputusan Beralih Produk)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memandu wawancara retrospektif untuk merekonstruksi lini masa peristiwa nyata sejak muncul pikiran pertama hingga pembelian aktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima titik kronologis: <em>first thought, passive looking, active looking, decision, consumption</em></li>
    <li>Teknik menggali detail lingkungan, hari, dan pemicu emosional</li>
    <li>Memilih partisipan yang baru beralih ≤ 90 hari terakhir agar ingatan segar</li>
    <li>Menyusun rangkuman pola pemicu umum lintas responden</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Switch interview</em> adalah wawancara mendalam berbasis kronologi yang membedah <em>apa yang sebenarnya memicu</em> seseorang meninggalkan solusi lama. Jendela waktu rekrutmen ideal adalah <code>≤ 90 hari</code> setelah keputusan beralih terjadi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan alur 45 menit: (1) mulai dari hari pembelian/registrasi dan minta cerita situasinya secara rinci; (2) telusuri mundur ke saat pencarian aktif dan pasif; (3) temukan kejadian spesifik <em>first thought</em>; (4) lanjutkan ke pengalaman pemakaian awal untuk mengecek apakah ekspektasi terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 8 wawancara <em>switch</em> pelanggan aplikasi akuntansi UMKM, 6 orang menyebut <em>first thought</em> muncul bukan saat iklan media sosial tampil, melainkan tepat setelah mereka gagal merekonsiliasi laporan pajak bulanan dan ditegur akuntan. Latihan: susun 4 pertanyaan pemantik untuk menggali fase <em>active looking</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas wawancara eksplorasi generatif produk belum rilis (Bab 3.A).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi gaya dorong-tarik di Subbab 11.C; mengacu pada Hall (2019) dan Ulwick (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Bertanya <em>'Mengapa Anda suka aplikasi kami?'</em> yang hanya memicu jawaban promosi generik dibanding menelusuri kejadian pemicu nyata.</p>

  </details>

  <details>
  <summary><h3>F. Menyatukan Jobs-to-be-Done dengan Persona dalam Satu Alur Kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan kekuatan Persona (<em>siapa &amp; konteks</em>) dan Jobs-to-be-Done (<em>kemajuan yang dicari</em>) tanpa tumpang tindih atau kebingungan tim.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan Persona unggul dibanding Jobs-to-be-Done dan sebaliknya</li>
    <li>Memetakan satu persona dengan beberapa <em>job</em> situasional</li>
    <li>Memetakan satu <em>job</em> yang dialami lintas beberapa persona</li>
    <li>Struktur dokumen gabungan untuk presentasi ke tim produk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persona menjawab <em>siapa yang kita layani dan bagaimana karakteristik perilakunya</em>; Jobs-to-be-Done menjawab <em>tujuan kemajuan apa yang ingin ia capai pada saat tertentu</em>. Hubungan keduanya bersifat banyak-ke-banyak (<em>many-to-many</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan keduanya dengan 3 langkah: (1) gunakan Persona untuk menetapkan batasan bahasa, literasi digital, dan perangkat sasaran; (2) tambahkan 2–3 <em>core job statement</em> utama yang paling sering dijalankan persona tersebut; (3) pakai <code>OS</code> atau empat gaya untuk memprioritaskan <em>job</em> yang dipecahkan pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu persona <em>'Karyawan Komuter'</em> memiliki dua <em>job</em> berbeda: (1) saat berangkat pagi, ia ingin memesan tiket tercepat dalam 15 detik; (2) di akhir bulan, ia ingin mengunduh rekap kuitansi transportasi untuk klaim kantor. Latihan: pasangkan 1 persona aplikasi belanja daring dengan 3 <em>job</em> situasional berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerangka strategi perusahaan tingkat korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup sebelum beralih ke spesifikasi produk Agile di Bab 12; merujuk Cooper et al. (2014) dan Ulwick (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa tim memilih salah satu ideologi secara kaku dan membuang manfaat pelengkap dari pendekatan satunya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: User Story, Job Story, dan Kriteria Penerimaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan hasil riset, persona, dan Jobs-to-be-Done menjadi satuan kerja rekayasa perangkat lunak yang jelas melalui User Story, Job Story, Story Mapping, dan kriteria penerimaan terukur.</p>

  <details>
  <summary><h3>A. Menulis User Story yang Memenuhi Prinsip INVEST</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun <em>user story</em> ringkas yang berfokus pada nilai pengguna serta memenuhi enam syarat kualitas INVEST.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format baku: <em>Sebagai [peran/persona], saya ingin [tindakan], agar [manfaat]</em></li>
    <li>Enam kriteria INVEST: <em>Independent, Negotiable, Valuable, Estimable, Small, Testable</em></li>
    <li>Memecah <em>epic</em> besar menjadi cerita yang tuntas dalam 1 sprint</li>
    <li>Menautkan kembali setiap story ke bukti riset</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>User Story</em> adalah pengingat percakapan kolaboratif antara UX, PM, dan developer mengenai sepotong kecil nilai pengguna (Patton, 2014). Penanda ukuran estimasi tim biasanya menggunakan poin relatif Fibonacci (<code>1, 2, 3, 5, 8</code>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dan audit: (1) ganti kata generik <em>'pengguna'</em> dengan label persona spesifik; (2) pastikan klausa <em>'agar...'</em> menyatakan manfaat bisnis/pengguna nyata; (3) periksa 6 butir INVEST; (4) jika terlalu besar (≥ 8 poin), pecah berdasarkan alur utama vs kasus tepi (<em>edge case</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Story buruk: <em>'Sebagai user, saya ingin fitur filter baru.'</em> Story baik: <em>'Sebagai Pembeli Hemat Terencana, saya ingin menyaring produk berdasarkan estimasi total biaya termasuk ongkir, agar tidak terkejut saat checkout (Bukti: INS-04).'</em> Latihan: pecah epic <em>'Pengelolaan Pengembalian Barang'</em> menjadi 4 user story kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi teknis Jira atau administrasi Agile Scrum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyalurkan hasil Persona (Bab 8) dan Insight (Bab 7.E) ke alur kerja rekayasa; merujuk Patton (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis tugas teknis backend seperti <em>'Buat tabel SQL promo'</em> dengan berpura-pura memakai format <em>'Sebagai sistem...'</em>.</p>

  </details>

  <details>
  <summary><h3>B. Job Story untuk Skenario Kontekstual yang Kuat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan memakai format <em>Job Story</em> dibanding <em>User Story</em> untuk menekankan pemicu situasi dibanding peran demografis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format baku: <em>Ketika [situasi], saya ingin [motivasi], agar [hasil diharapkan]</em></li>
    <li>Keunggulan Job Story pada produk serbaguna lintas profil</li>
    <li>Menghindari kalimat terlalu panjang atau penuh asumsi antarmuka</li>
    <li>Konversi dua arah antara Job Story dan kriteria desain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Job Story</em> mengganti penanda peran statis dengan pemicu situasional nyata sehingga tim tetap fokus pada konteks masalah saat merancang interaksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Job Story dalam 3 langkah: (1) identifikasi kapan sebuah fitur benar-benar dibutuhkan (lokasi, emosi, gangguan); (2) tuliskan motivasi aksi tanpa menyebut widget UI; (3) kunci hasil akhir yang bisa diverifikasi lewat pengujian usabilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi navigasi kendaraan: <em>'Ketika saya sedang berkendara malam di jalan yang minim lampu dan hujan, saya ingin menerima instruksi belokan suara lebih awal dengan volume adaptif, agar tidak melewatkan tikungan atau melihat layar terus-menerus.'</em> Latihan: ubah 2 user story standar menjadi job story yang menekankan konteks.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan <em>voice user interface</em> lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Jobs-to-be-Done (Bab 11.A) langsung ke artefak sprint; mengacu pada Ulwick (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis bagian <em>'Ketika...'</em> dengan kalimat abstrak seperti <em>'Ketika saya membuka aplikasi'</em> yang tidak memberikan informasi konteks apa pun.</p>

  </details>

  <details>
  <summary><h3>C. User Story Mapping: Backbone dan Release Slicing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun <em>User Story Map</em> dua dimensi untuk melihat gambaran menyeluruh perjalanan pengguna dan memotong rilis MVP secara realistis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu horizontal: urutan aktivitas pengguna (<em>backbone</em>)</li>
    <li>Sumbu vertikal: prioritas rincian tugas (atas = wajib, bawah = tambahan)</li>
    <li>Menarik garis rilis <em>MVP / Release 1</em> dan <em>Release 2</em></li>
    <li>Memastikan setiap irisan rilis membentuk alur utuh ujung-ke-ujung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut Patton (2014), <em>User Story Mapping</em> mencegah pengembangan fitur terpotong-potong. Sebuah rilis MVP yang sehat mencakup minimal satu irisan tipis yang memungkinkan pengguna menyelesaikan tujuan utamanya dari awal hingga akhir (<em>walking skeleton</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun peta bersama tim: (1) urutkan 5–7 aktivitas besar dari kiri ke kanan (selaras dengan tahap CJM); (2) pecah tiap aktivitas menjadi langkah kecil; (3) urutkan kartu tugas dari paling penting di atas ke pelengkap di bawah; (4) gambar garis horizontal pemisah rilis MVP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada alur pemesanan makanan MVP: aktivitas mencakup <em>Pilih Toko → Pilih Menu → Bayar → Lacak → Terima</em>. Pembayaran tunai/QRIS masuk irisan Rilis 1, sedangkan pembayaran <em>split bill</em> dan jadwal pemesanan ulang turun ke Rilis 2. Latihan: susun backbone 5 aktivitas dan 1 irisan MVP untuk aplikasi sewa lapangan futsal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan peta jalan produk multi-tahun (roadmap eksekutif).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Journey Map (Bab 10.A) dengan lingkup wireframe (Bab 14); merujuk Patton (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat daftar backlog datar 100 baris tanpa struktur alur sehingga tim merilis fitur canggih sebelum pengguna bahkan bisa menyelesaikan checkout dasar.</p>

  </details>

  <details>
  <summary><h3>D. Kriteria Penerimaan (Given–When–Then / Gherkin)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis kriteria penerimaan objektif untuk perilaku sukses, validasi input, dan skenario gagal menggunakan format <em>Given–When–Then</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur <code>Given</code> (keadaan awal), <code>When</code> (aksi pengguna), <code>Then</code> (hasil terukur)</li>
    <li>Mencakup alur normal (<em>happy path</em>) dan kondisi tepi (<em>error/empty state</em>)</li>
    <li>Menghilangkan kata subjektif seperti <em>'cepat', 'mudah', 'rapi'</em></li>
    <li>Penyesuaian kriteria dengan kebutuhan pengujian QA</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria penerimaan (<em>acceptance criteria</em>) adalah batas kontrak lulus/gagal sebuah story. Format <code>Given–When–Then</code> (Gherkin) memisahkan prasyarat, pemicu aksi, dan keluaran sistem yang dapat diverifikasi secara biner (lulus/gagal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kriteria: (1) mulai dari 1 skenario jalur utama; (2) tambahkan minimal 2 skenario gagal/kosong dari hasil riset edge case; (3) ganti kata sifat samar dengan angka atau pesan spesifik; (4) tinjau bersama QA dan engineer sebelum sprint dimulai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><code>Given</code> pengguna berada di halaman checkout dengan saldo dompet Rp40.000 dan total belanja Rp65.000; <code>When</code> pengguna menekan tombol <em>Bayar Sekarang</em>; <code>Then</code> sistem menahan transaksi, menampilkan pesan kekurangan Rp25.000, dan menyediakan pintasan <em>Isi Saldo</em>. Latihan: tulis 3 skenario Given–When–Then untuk form ubah kata sandi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan kode otomatisasi uji Cypress atau Selenium.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan hasil riset tidak meleset saat diterjemahkan ke spesifikasi QA; selaras dengan Patton (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kriteria kabur seperti <em>'Halaman harus tampil responsif dan mudah dipahami pengguna'</em> yang tidak bisa diuji secara objektif.</p>

  </details>

  <details>
  <summary><h3>E. Kolaborasi UX, Product Manager, dan Engineer dalam Sprint Agile</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan ritme <em>dual-track Agile</em> agar kegiatan riset dan validasi prototipe selalu berada 1–2 sprint di depan pengembangan kode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <em>discovery track</em> paralel dengan <em>delivery track</em></li>
    <li>Keterlibatan engineer sejak awal sesi <em>readout</em> riset (<em>design critique</em>)</li>
    <li>Daftar periksa kesiapan desain (<em>Definition of Ready</em>)</li>
    <li>Menangani perubahan mendadak berdasarkan umpan balik sprint review</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Dual-track Agile</em> menjalankan dua jalur berkelanjutan: jalur penemuan (riset, wireframe, uji usabilitas) untuk menghasilkan story siap bangun, dan jalur pengiriman (pengodean, QA, rilis). Jeda penyangga ideal adalah <code>1–2 sprint</code> (2–4 minggu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelola ritme mingguan: (1) undang minimal 1 wakil engineer saat menonton rekaman uji usabilitas; (2) selesaikan uji prototipe minimal 3 hari sebelum rapat <em>backlog refinement</em>; (3) tautkan tautan prototipe dan catatan edge case di dalam kartu story; (4) kumpulkan data pasca-rilis untuk siklus penemuan berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam tim berirama sprint 2 minggu, tim UX menyelesaikan validasi prototipe fitur transfer terjadwal di Sprint 4 agar story yang sudah teruji siap dikodekan engineer pada Sprint 5 — memangkas revisi ulang di akhir pengembangan dari rata-rata 35% menjadi di bawah 10%. Latihan: rancang daftar 5 poin <em>Definition of Ready</em> bagi sebuah story UX.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerangka Agile skala perusahaan seperti SAFe.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan artefak Bab 12 ke pelaksanaan alur informasi (Bab 13) dan pengujian prototipe (Bab 16); mengacu pada Patton (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan hasil riset dan wireframe hanya pada hari terakhir sprint tanpa dialog teknis sehingga banyak alur gagal dibangun sesuai jadwal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Arsitektur Informasi Awal dan Alur Pengguna (User Flow)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah user story menjadi jalur navigasi logis: membedakan task flow, user flow, dan wireflow, menangani edge case, menghitung beban keputusan navigasi, dan mengaudit drop-off funnel.</p>

  <details>
  <summary><h3>A. Task Flow, User Flow, dan Wireflow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis diagram alur yang tepat sesuai kebutuhan diskusi tim (linier sederhana, bercabang, atau terintegrasi sketsa layar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Task flow</em>: jalur tunggal tanpa cabang untuk alur inti</li>
    <li><em>User flow</em>: mencakup titik keputusan, peran, dan cabang alternatif</li>
    <li><em>Wireflow</em>: menggabungkan panah alur dengan kotak wireframe ringkas</li>
    <li>Konvensi simbol baku (oval mulai/selesai, persegi langkah, belah ketupat keputusan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi diagram alur standar: <code>[Oval]</code> = titik masuk/keluar; <code>[Persegi]</code> = halaman atau aksi; <code>[Belah Ketupat]</code> = kondisi keputusan biner/jamak; panah berlabel <code>Ya/Tidak</code> menyatakan arah perpindahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih diagram sesuai masalah: (1) pakai <em>task flow</em> saat memaparkan tujuan tunggal kepada pemangku kepentingan non-teknis; (2) pakai <em>user flow</em> saat merancang logika cabang dan skenario gagal bersama engineer; (3) pakai <em>wireflow</em> saat menunjukkan perubahan tampilan antar-layar di aplikasi mobile.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proses lupa kata sandi memiliki 1 jalur sukses (<code>Task flow</code> = 4 langkah), tetapi sebagai <code>User flow</code> bercabang menjadi 3 kondisi tambahan: email tidak terdaftar, tautan kedaluwarsa, dan kata sandi baru tidak memenuhi syarat 8 karakter. Latihan: gambar simbol alur untuk login biometrik dengan fallback PIN.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram urutan UML sistem backend.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari Story Map (Bab 12.C) ke sketsa wireframe (Bab 14); merujuk Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar panah dua arah tak berlabel di semua halaman sehingga pembaca diagram tidak mengerti kondisi pemicu perpindahan layar.</p>

  </details>

  <details>
  <summary><h3>B. Percabangan Keputusan dan Penanganan Edge Case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menginventarisasi dan merancang empat keadaan antarmuka esensial: <em>loading, empty, error,</em> dan <em>success/offline</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi <em>empty state</em> (pengguna baru tanpa data) dan <em>call-to-action</em></li>
    <li>Pesan <em>error state</em> yang jelas, manusiawi, dan menawarkan solusi</li>
    <li><em>Loading/skeleton state</em> untuk jaringan lambat</li>
    <li>Skenario jaringan putus atau sesi kedaluwarsa (<em>timeout</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap layar berbasis data memiliki minimal <code>4</code> status wajib (<code>Ideal, Loading, Empty, Error</code>) agar alur tidak buntu saat pengguna mengalami situasi nyata di luar kondisi laboratorium.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit tiap simpul layar di user flow: (1) tanyakan <em>'Bagaimana jika daftar ini kosong?'</em>; (2) tanyakan <em>'Bagaimana jika API lambat &gt; 3 detik atau gagal?'</em>; (3) tulis pesan kesalahan yang menyebut penyebab + cara memperbaiki; (4) pastikan ada tombol kembali atau coba lagi tanpa menghapus data yang sudah diketik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika riwayat transaksi masih kosong (pengguna hari ke-1), jangan tampilkan layar putih — tampilkan ilustrasi ringkas, penjelasan satu kalimat, dan tombol <em>'Mulai Transaksi Pertama'</em>. Jika koneksi terputus saat mengisi formulir 5 kolom, simpan draf otomatis di memori lokal. Latihan: tulis 4 status untuk halaman daftar alamat pengiriman.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penanganan HTTP status code di sisi server.</p>

  <h4>Keterkaitan</h4>
  <p>Menghilangkan titik buntu sebelum prototipe diuji pada Bab 16; mengacu pada Norman (2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya merancang alur ideal (<em>happy path</em>) sehingga engineer terpaksa menebak sendiri tampilan saat terjadi error atau data kosong.</p>

  </details>

  <details>
  <summary><h3>C. Navigasi, Kedalaman Hierarki, dan Hukum Hick–Hyman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan lebar (<em>breadth</em>) dan kedalaman (<em>depth</em>) menu menggunakan prinsip Hukum Hick–Hyman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus waktu keputusan <code>RT = a + b × log₂(n + 1)</code> (Hick, 1952)</li>
    <li>Trade-off menu dangkal-lebar vs sempit-dalam di layar ponsel</li>
    <li>Pola navigasi utama: bottom navigation (3–5 item), tab, drawer</li>
    <li>Pengelompokan visual (<em>chunking</em>) untuk menurunkan beban kognitif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Hick–Hyman menyatakan waktu pengambilan keputusan meningkat secara logaritmik terhadap jumlah pilihan <code>n</code>: <code>RT = a + b × log₂(n + 1)</code> (Hick, 1952), dengan konstanta empiris <code>a</code> (waktu persiapan dasar) dan <code>b</code> (waktu proses per bit informasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi menu navigasi: (1) gunakan hasil <em>card sorting</em> (Bab 6.A–B) untuk mengelompokkan item; (2) batasi navigasi bawah mobile di rentang <code>3–5</code> tab utama; (3) ukur selisih beban keputusan antara daftar datar dan daftar berkelompok; (4) utamakan pengelompokan yang mudah dikenali daripada memaksa batas kaku jumlah klik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai ilustrasi teoretis dengan <code>a = 200 ms</code> dan <code>b = 150 ms/bit</code>: daftar datar <code>n = 15</code> menu menghasilkan <code>RT = 200 + 150 × log₂(16) = 200 + 600 = 800 ms</code>. Bila dikelompokkan menjadi 3 kategori berisi 5 item (2 tahap), tiap tahap membutuhkan <code>log₂(4)=2</code> dan <code>log₂(6)≈2,58</code> bit — total beban kognitif lebih terstruktur bila label kategori sangat jelas. Latihan: hitung nilai <code>log₂(n+1)</code> untuk <code>n = 3, 7, 31</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas animasi transisi navigasi (Buku 13).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat struktur hasil card sorting/tree testing (Bab 6) saat masuk perancangan wireframe (Bab 14); merujuk Hick (1952) dan Norman (2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh 18 ikon layanan setara di satu halaman beranda tanpa pengelompokan prioritas sehingga pengguna baru mengalami kebingungan pilihan.</p>

  </details>

  <details>
  <summary><h3>D. Pelabelan, Signifier, dan Keselarasan Mental Model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih label menu, tombol, dan judul halaman yang memakai kosakata pengguna alih-alih jargon internal perusahaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali kesenjangan <em>conceptual model</em> vs <em>mental model</em> (Norman, 2013)</li>
    <li>Daftar hitam jargon teknis internal (misalnya 'Sinkronisasi Ledger')</li>
    <li>Kata kerja aksi jelas pada tombol utama (<em>'Simpan Alamat'</em> vs <em>'OK'</em>)</li>
    <li>Uji pemahaman label singkat (<em>5-second label check</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut Norman (2013), <em>mental model</em> adalah pemahaman internal pengguna tentang cara kerja sistem. Gesekan terjadi bila label sistem menggunakan jargon backend yang asing bagi pengguna sehari-hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa label dalam 3 langkah: (1) kumpulkan kata yang dipakai pengguna sendiri dalam transkrip wawancara (Bab 3); (2) ganti istilah teknis atau singkatan internal dengan kata kerja/benda umum; (3) uji 5 label tombol kunci secara cepat ke 5 orang untuk memastikan mereka menebak aksi yang benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi investasi, label menu <em>'Disbursement'</em> hanya dimengerti 1 dari 5 responden pemula; ketika diubah menjadi <em>'Tarik Dana ke Rekening'</em>, 5 dari 5 langsung memahaminya. Latihan: terjemahkan 4 jargon teknis fintech menjadi label antarmuka bahasa Indonesia yang natural.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas panduan gaya <em>UX writing</em> penuh atau strategi nada suara merek.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai syarat kejernihan label sebelum diuji pada Tree Testing (Bab 6.C) dan prototipe (Bab 15); merujuk Norman (2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tombol konfirmasi generik berlabel <em>'Ya / Tidak'</em> pada dialog penghapusan permanen yang memicu salah ketuk.</p>

  </details>

  <details>
  <summary><h3>E. Audit Alur Eksisting dan Analisis Drop-Off Funnel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio konversi tiap langkah pada alur eksisting serta menargetkan bagian mana yang harus didesain ulang lebih dulu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung <em>step-to-step conversion</em> dan <em>cumulative drop-off</em></li>
    <li>Membedakan kebocoran akibat bug teknis vs kebingungan UX</li>
    <li>Menggabungkan data funnel dengan rekaman sesi atau wawancara</li>
    <li>Menentukan target peningkatan terukur sebelum merancang ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada funnel berlangkah <code>1..k</code>, konversi langkah <code>i</code> adalah <code>c_i = N_i / N_{i−1}</code> dan tingkat keluar (<em>drop-off</em>) adalah <code>d_i = 1 − c_i</code>. Konversi total ujung-ke-ujung sama dengan hasil kali seluruh <code>c_i</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit: (1) tarik jumlah pengguna unik di setiap layar funnel selama 30 hari terakhir; (2) hitung <code>c_i</code> dan <code>d_i</code> per langkah; (3) soroti 1–2 langkah dengan kehilangan absolut pengguna terbesar; (4) lakukan investigasi kualitatif sebelum menggambar wireframe perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data 1.000 pengguna checkout: Mulai (<code>1.000</code>) → Isi Alamat (<code>800</code>, <code>d=20%</code>) → Pilih Kurir (<code>720</code>, <code>d=10%</code>) → Unggah Bukti/Bayar (<code>360</code>, <code>d=50%</code>) → Sukses (<code>324</code>, <code>d=10%</code>). Konversi total <code>32,4%</code>. Titik kebocoran terbesar ada di langkah Bayar (kehilangan 360 orang absolut). Latihan: hitung dampak terhadap konversi total bila <em>drop-off</em> langkah Bayar turun dari 50% menjadi 25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi SDK pelacakan event analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data kuantitatif ke prioritas redesign User Flow dan Wireframe di Bab 14; mengacu pada Sauro &amp; Lewis (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung merombak layar halaman pertama padahal data menunjukkan 80% pengguna lolos layar pertama dan justru gugur di langkah pembayaran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Wireframing Fidelitas Rendah hingga Menengah</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pembuatan sketsa kertas dan wireframe digital (low-fi hingga mid-fi) untuk memvalidasi tata letak, hierarki informasi, dan interaksi inti tanpa terjebak urusan warna atau estetika visual.</p>

  <details>
  <summary><h3>A. Sketsa Kertas dan Teknik Divergensi Crazy 8s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan beragam alternatif tata letak secara cepat menggunakan sketsa kertas bebas biaya sebelum membuka alat digital.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan sketsa kertas: eksplorasi banyak ide dalam waktu singkat</li>
    <li>Aturan main sesi <em>Crazy 8s</em> (8 kotak, 8 menit, 1 menit/sketsa)</li>
    <li>Menjelaskan alur antar-kotak dengan panah sederhana</li>
    <li>Memilih 1–2 arah terkuat melalui pemungutan suara berbasis kriteria</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Low-fidelity sketch</em> adalah gambar garis tangan kasar yang berfokus pada struktur blok dan alur utama. Prinsip kuncinya adalah kecepatan dan kesediaan membuang ide yang tidak bekerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan sesi Crazy 8s: (1) lipat kertas A4 menjadi 8 bagian; (2) kunci 1 masalah spesifik (dari pertanyaan HMW Bab 7.E); (3) set timer 8 menit dan gambar 1 variasi solusi berbeda tiap menit; (4) presentasikan tiap ide 1 menit lalu pilih elemen terbaik untuk digabungkan ke wireframe.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 20 menit, tim berisi 4 orang (desainer, PM, engineer, CS) menghasilkan <code>32</code> sketsa variasi kartu pemilihan jadwal kurir, lalu menemukan ide gabungan tombol <em>'Paling Cepat'</em> vs <em>'Paling Hemat'</em> yang belum terpikirkan sebelumnya. Latihan: gambar 4 alternatif tampilan ringkasan keranjang belanja di kertas dalam 4 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik menggambar ilustrasi artistik atau sketsa perspektif produk fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah ide alur Bab 13 menjadi bentuk visual awal; merujuk Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan 3 jam merapikan ukuran piksel di Figma saat ide dasarnya bahkan belum disepakati tim.</p>

  </details>

  <details>
  <summary><h3>B. Wireframe Blok (Lo-Fi) dan Tata Letak Konten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun wireframe blok skala abu-abu dengan hierarki area yang jelas untuk diskusi cepat bersama pemangku kepentingan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip hitam-putih/abu-abu tanpa warna merek dan foto akhir</li>
    <li>Menggunakan teks nyata atau mendekati nyata (menghindari teks dummy latin)</li>
    <li>Pemetaan zona utama: header, konten primer, navigasi, aksi utama (CTA)</li>
    <li>Membedakan satu aksi primer dari aksi sekunder</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Wireframe fidelitas rendah</em> menyederhanakan antarmuka menjadi kotak, garis, dan label teks struktural. Tujuannya menguji urutan informasi dan kelengkapan fungsi, bukan memamerkan estetika grafis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun wireframe lo-fi: (1) gunakan kanvas ukuran perangkat nyata (misalnya <code>360×800 px</code> untuk Android entry-level Indonesia); (2) letakkan aksi terpenting di zona jangkauan ibu jari (bagian bawah layar); (3) tulis label teks sesuai bahasa asli yang akan dibaca pengguna; (4) kumpulkan umpan balik fokus pada kelengkapan alur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti teks contoh generik dengan nama produk asli bahasa Indonesia yang panjang (contoh: <em>'Minyak Goreng Kemasan Refill 2 Liter'</em>) langsung mengungkap bahwa judul kartu 1 baris terpotong dan butuh ruang 2 baris. Latihan: susun blok tata letak 3 zona untuk halaman pelacakan status pengiriman.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas palet warna, bayangan, sudut lengkung, atau tipografi merek (Buku 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan User Flow Bab 13.A ke layar kerangka; selaras dengan batas cakupan buku terhadap Buku 13 dan panduan Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai teks pendek satu kata saat membuat wireframe sehingga tata letak rusak begitu diisi teks terjemahan bahasa Indonesia sebenarnya.</p>

  </details>

  <details>
  <summary><h3>C. Wireframe Digital (Mid-Fi) dan Hierarki Informasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meningkatkan sketsa menjadi wireframe digital berpresisi cukup untuk menguji kepadatan konten dan urutan pemindaian mata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi jarak/grid dasar (sistem kelipatan 4 atau 8 px)</li>
    <li>Penerapan ukuran teks relatif untuk membedakan judul, isi, dan metadata</li>
    <li>Menempatkan komponen standar (input, dropdown, modal, snackbar)</li>
    <li>Uji kelayakan keterbacaan pada layar kecil tanpa zoom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Wireframe mid-fi</em> menggunakan komponen abu-abu rapi, proporsi nyata, dan teks lengkap untuk simulasi alur interaktif yang realistis namun tetap bebas dari gaya visual akhir (warna aksen, ilustrasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rapikan wireframe: (1) terapkan grid 4 kolom (mobile) atau 12 kolom (desktop) dengan kelipatan spasi 8 px; (2) batasi variasi skala teks menjadi 3 tingkat (judul, subjudul/isi, catatan kecil); (3) cek tinggi layar pertama (<em>above the fold</em>) agar pengguna paham fungsi halaman tanpa harus menggulir dulu; (4) tautkan layar ke prototipe.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kanvas mobile <code>360×800 px</code> dengan margin kiri-kanan 16 px dan <em>gutter</em> 12 px, lebar area konten tersedia adalah <code>360 − 32 = 328 px</code>; untuk 2 kolom kartu produk, lebar masing-masing kartu adalah <code>(328 − 12) / 2 = 158 px</code>. Latihan: hitung lebar kolom untuk 3 kartu sejajar pada kanvas 390 px dengan margin 16 px dan gutter 10 px.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan design system berwarna, token tema gelap, atau micro-animation (Buku 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan utama yang akan dirangkai menjadi prototipe klik di Bab 15; mengacu pada Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk 6 jenis font dan 4 warna cerah di dalam wireframe sehingga saat sesi pengujian pengguna malah mengomentari warna, bukan alur.</p>

  </details>

  <details>
  <summary><h3>D. Anotasi Interaksi dan Spesifikasi Perilaku Layar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan anotasi ringkas pada wireframe untuk menjelaskan aturan validasi, batasan karakter, perilaku gulir, dan transisi antar-state.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format anotasi bernomor (<code>[A1]</code>, <code>[A2]</code>) di samping layar</li>
    <li>Mendokumentasikan aturan aktif/non-aktif tombol (<em>enabled/disabled</em>)</li>
    <li>Menulis perilaku input khusus (papan ketik angka untuk OTP/telepon)</li>
    <li>Menyertakan referensi ke kriteria Given–When–Then terkait</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anotasi adalah catatan teknis terstruktur yang menjelaskan apa yang tidak terlihat dari gambar statis. Satu anotasi mencakup: <code>Kode | Pemicu | Aturan/Validasi | Hasil</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan anotasi: (1) beri nomor lingkaran pada elemen interaktif yang tidak jelas perilakunya; (2) jelaskan syarat validasi (min/maks karakter, format); (3) tulis perilaku saat terjadi error atau klik berulang (misalnya <em>disable button</em> 2 detik untuk cegah pembayaran ganda); (4) tautkan ke ID story terkait.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><code>[A3] Tombol Kirim OTP:</code> non-aktif jika input nomor &lt; 10 digit atau belum diawali <code>08</code>/<code>+62</code>. Saat diklik, aktifkan hitung mundur <code>60 detik</code> sebelum tombol kirim ulang dapat ditekan kembali. Latihan: tulis 3 anotasi interaksi untuk kolom pencarian alamat otomatis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dokumentasi CSS atau komponen kode React/Flutter.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani rancangan wireframe dengan spesifikasi Bab 12.D agar developer tidak salah tafsir; mengacu pada Patton (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan layar wireframe kosong tanpa catatan sehingga tombol kirim bisa ditekan berkali-kali dan memicu transaksi ganda.</p>

  </details>

  <details>
  <summary><h3>E. Transisi Rapi dari Wireframe ke Tahap Desain Visual (Batas ke Buku 13)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan serah terima (<em>handoff</em>) struktur wireframe yang sudah tervalidasi ke desainer UI visual tanpa kehilangan alasan riset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa validasi sebelum masuk tahap visual design</li>
    <li>Menyertakan catatan prioritas konten yang tidak boleh disembunyikan</li>
    <li>Menjelaskan batasan perangkat dan aksesibilitas dasar (kontras &amp; ukuran sentuh)</li>
    <li>Menghindari duplikasi pekerjaan saat tim UI mulai mewarnai komponen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan buku ini berakhir pada wireframe dan prototipe struktural yang tervalidasi riset. Penerapan warna, tipografi merek, ikonografi halus, serta desain antarmuka akhir dibahas penuh pada <strong>Buku 13</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laksanakan serah terima: (1) pastikan alur utama dan edge case sudah lolos minimal 1 putaran uji usabilitas (Bab 16); (2) tandai elemen mana yang bersifat wajib secara hierarki (misalnya total biaya harus tetap terlihat jelas); (3) sertakan ukuran minimum target sentuh (<code>≥ 48×48 dp</code> di Android); (4) gelar tinjauan 30 menit bersama desainer UI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam serah terima halaman detail pinjaman fintech, peneliti menandai catatan riset bahwa <em>'rincian bunga dan total pengembalian wajib sejajar di atas lipatan layar'</em> agar tim visual di Buku 13 tidak mengecilkannya demi tampilan minimalis. Latihan: susun daftar periksa serah terima 6 poin dari UX researcher ke UI designer.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan komponen visual berwarna, grid estetis editorial, atau ilustrasi merek (Buku 13).</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci konsistensi batas cakupan buku sejak halaman pertama hingga serah terima ke Buku 13; merujuk Norman (2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai desain visual berwarna yang mahal sebelum struktur wireframe selesai diuji sehingga perubahan kecil di alur merusak seluruh sistem desain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Prototyping Interaktif untuk Pengujian</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pemilihan tingkat fidelitas prototipe sesuai hipotesis yang diuji, pembangunan simulasi alur interaktif yang cukup meyakinkan, dan iterasi cepat berbasis bukti pengguna.</p>

  <details>
  <summary><h3>A. Taksonomi Prototipe: Kertas, Clickable, Wizard of Oz, dan HTML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis prototipe termurah dan tercepat yang mampu menjawab pertanyaan pengujian secara akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Paper prototype</em> untuk validasi konsep super awal</li>
    <li><em>Clickable wireframe</em> (Figma/alat serupa) untuk uji alur navigasi</li>
    <li><em>Wizard of Oz</em> (simulasi manusia di belakang layar) untuk uji fitur cerdas/AI</li>
    <li><em>HTML/code prototype</em> untuk interaksi dinamis kompleks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fidelitas prototipe harus proporsional terhadap tingkat ketidakpastian hipotesis. Prinsip efisiensi: <code>Rasio Uji = Nilai Pembelajaran / Biaya Pembuatan</code> — maksimalkan pembelajaran dengan waktu produksi minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih jenis prototipe: (1) jika masih menguji apakah ide masuk akal → kertas; (2) jika menguji keterlacakan alur multi-layar → clickable wireframe; (3) jika menguji fitur rekomendasi/chatbot tanpa melatih model AI dulu → Wizard of Oz; (4) jika butuh input teks nyata, animasi fisika, atau kalkulator dinamis → prototipe HTML.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum tim ML membangun model klasifikasi foto struk selama 6 minggu, peneliti menguji konsep dengan <em>Wizard of Oz</em>: pengguna mengunggah foto, sementara operator manusia mengetikkan hasil bacaan di balik layar dalam 5 detik. Hasilnya langsung membuktikan apakah pengguna percaya pada fitur tersebut. Latihan: pilih jenis prototipe terbaik untuk 3 ide fitur e-commerce.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman front-end produksi (React/Vue).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan artefak uji untuk protokol evaluasi Bab 16; mengacu pada Goodman et al. (2012) dan Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun prototipe berkode penuh berbulan-bulan hanya untuk menguji apakah tombol pindah ke halaman lain masuk akal.</p>

  </details>

  <details>
  <summary><h3>B. Menyesuaikan Fidelitas dengan Risiko dan Tujuan Hipotesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tiga dimensi fidelitas (visual, interaktif, konten) secara terpisah untuk menghindari jebakan prototipe terlalu rapi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga dimensi: fidelitas visual, fidelitas interaktif, dan fidelitas konten</li>
    <li>Kapan konten asli lebih penting daripada tampilan warna</li>
    <li>Menghindari efek <em>halo</em> akibat prototipe terlalu cantik</li>
    <li>Rencana waktu pembuatan proporsional (1 jam hingga 3 hari)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah prototipe tidak harus berfidelitas tinggi di semua dimensi. Misalnya, uji alur pengisian formulir membutuhkan <code>Konten: Tinggi</code>, <code>Interaksi: Menengah</code>, dan <code>Visual: Rendah</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur tuas fidelitas: (1) tentukan 1–2 pertanyaan terbesar yang ingin dijawab uji; (2) naikkan fidelitas hanya pada dimensi yang memengaruhi pertanyaan itu; (3) jaga dimensi lain tetap sederhana agar umpan balik pengguna tidak melenceng ke warna atau gambar dekoratif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji perbandingan dua paket asuransi kesehatan, gunakan konten teks manfaat dan premi nyata (fidelitas konten tinggi), tetapi cukup gunakan tabel abu-abu sederhana (fidelitas visual rendah) agar partisipan fokus menilai kejelasan syarat polis. Latihan: tentukan profil fidelitas 3 dimensi untuk uji fitur pengingat minum air.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan motion design pameran produk.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keputusan fidelitas dari Bab 14.B–C sebelum sesi pengujian Bab 16; merujuk Norman (2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai foto stok mewah dan warna mengilap sehingga partisipan sungkan mengkritik alur yang sebenarnya membingungkan.</p>

  </details>

  <details>
  <summary><h3>C. Menghubungkan Layar, Transisi, dan Logika Kondisi Dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai jalur klik utama, tombol kembali, dan beberapa variasi status (error/kosong) di prototipe interaktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tautan maju-mundur agar pengguna tidak terjebak jalan buntu</li>
    <li>Penggunaan variabel sederhana untuk mensimulasikan pilihan (mis. keranjang terisi/kosong)</li>
    <li>Pengaturan <em>hotspot</em> yang tidak terlalu sempit pada layar sentuh</li>
    <li>Menghindari terlalu banyak jalur samping yang mengacaukan skenario uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prototipe interaktif untuk riset minimal mendukung seluruh langkah skenario utama ditambah 1–2 cabang kesalahan umum yang mungkin ditempuh pengguna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai prototipe: (1) beri nama frame yang jelas sesuai urutan alur (<code>01_Beranda</code>, <code>02_PilihMetode</code>); (2) hubungkan tombol primer, tombol kembali, dan tombol tutup modal; (3) pastikan tidak ada layar buntu (<em>dead end</em>); (4) jalankan mode pratinjau di perangkat fisik (ponsel nyata) bila menguji aplikasi mobile.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 4 skenario uji checkout, tim membuat 12 layar terhubung termasuk 1 kondisi saldo tidak cukup dan 1 kondisi voucher kedaluwarsa. Tombol kembali selalu berfungsi untuk memulihkan pengguna jika salah ketuk. Latihan: petakan daftar frame dan koneksi tombol minimal untuk alur registrasi + OTP.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur lanjutan komponen kode bersarang di aplikasi produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan kelancaran teknis saat dipakai dalam sesi <em>moderated testing</em> di Bab 16.B; merujuk Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengguna mengeklik layar mati di tengah tugas sehingga moderator terus berkata <em>'Maaf, bagian itu belum bisa diklik'</em> dan memecah konsentrasi.</p>

  </details>

  <details>
  <summary><h3>D. Uji Kewajaran (Dry Run) Prototipe Sebelum Sesi Pengguna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan protokol <em>dry run</em> bersama rekan untuk menemukan tautan putus, teks salah ketik, dan ketidaksesuaian skenario.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa <em>dry run</em>: tautan, perangkat, kecepatan internet, ukuran layar</li>
    <li>Menguji dari perspektif orang yang tidak pernah melihat prototipe</li>
    <li>Memastikan tugas dapat selesai dalam waktu alokasi</li>
    <li>Menyiapkan tautan cadangan atau mode offline</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Dry run</em> adalah simulasi penuh 15–30 menit menggunakan perangkat dan tautan persis seperti yang akan diberikan kepada partisipan. Target cacat teknis sebelum sesi pertama adalah <code>0</code> tautan buntu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laksanakan dry run H-1: (1) minta 1 rekan yang belum terlibat desain menjalankan semua tugas; (2) perhatikan di mana ia ragu karena keterbatasan prototipe (bukan kelemahan desain); (3) uji di resolusi layar target (mis. Android 360 px); (4) perbaiki semua typo, angka tidak konsisten, dan tautan mati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat <em>dry run</em>, ditemukan harga barang di layar keranjang tertulis Rp125.000 tetapi di layar bayar berubah menjadi Rp150.000 karena kesalahan salin teks — inkonsistensi ini langsung diperbaiki sebelum membingungkan 6 partisipan asli. Latihan: susun daftar 5 item pengecekan teknis pra-uji.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian performa beban server.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi kegagalan teknis sebelum menjalankan protokol Bab 16; selaras dengan Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung masuk ke sesi partisipan pertama tanpa menguji apakah tautan prototipe dapat dibuka di peramban ponsel partisipan.</p>

  </details>

  <details>
  <summary><h3>E. Iterasi Cepat Prototipe Berdasarkan Temuan Uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola siklus perbaikan cepat (<em>build–test–learn</em>) di antara kelompok pengujian tanpa menghilangkan riwayat perubahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan memperbaiki prototipe di tengah studi vs menunggu satu gelombang selesai</li>
    <li>Penomoran versi artefak (<code>v1.0</code>, <code>v1.1</code>, <code>v2.0</code>)</li>
    <li>Mencatat setiap perubahan beserta alasan bukti risetnya</li>
    <li>Menyimpan tangkapan sebelum–sesudah untuk laporan readout</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Log perubahan prototipe menggunakan format ringkas: <code>Versi | Layar | Masalah yang Ditemukan | Perubahan Desain | Dampak Uji Berikutnya</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan iterasi terkendali: (1) selesaikan 1 gelombang 5 pengguna pada <code>v1</code> untuk melihat pola stabil; (2) perbaiki hanya 2–3 masalah paling parah menjadi <code>v2</code> (jangan ubah semuanya sekaligus); (3) uji ulang <code>v2</code> pada 5 pengguna baru; (4) bandingkan metrik keberhasilan <code>v1</code> vs <code>v2</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <code>v1</code>, 4 dari 5 peserta gagal menemukan tombol ubah metode pembayaran (<code>tingkat sukses 20%</code>). Setelah memindahkan tombol sejajar dengan nama metode pada <code>v2</code>, 5 dari 5 peserta berhasil menyelesaikan tugas (<code>tingkat sukses 100%</code>). Latihan: buat log iterasi untuk 2 perubahan berturut-turut pada halaman ringkasan pesanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen rilis perangkat lunak Git produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 15 dengan evaluasi berulang Bab 16.F dan dokumentasi di Bab 18.A; selaras dengan Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menimpa langsung berkas prototipe <code>v1</code> tanpa duplikasi sehingga tim kehilangan perbandingan sebelum–sesudah saat presentasi ke manajemen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Usability Testing dan Evaluasi Prototipe</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas inti validasi UX: menyusun skenario tugas realistis, memandu sesi <em>moderated</em> dan <em>unmoderated</em>, mengukur metrik kinerja, menghitung probabilitas penemuan masalah Nielsen, dan memberi skor keparahan.</p>

  <details>
  <summary><h3>A. Menulis Skenario Tugas Realistis vs Instruksi Langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis 4–6 skenario tugas yang memicu perilaku alami tanpa memberi petunjuk kata menu atau urutan langkah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri skenario baik: singkat, memiliki konteks &amp; tujuan, bebas kata petunjuk</li>
    <li>Mengurutkan tugas dari pemanasan mudah hingga inti kompleks</li>
    <li>Menetapkan kriteria lulus biner untuk setiap tugas</li>
    <li>Menghindari tugas yang bertumpuk terlalu banyak tujuan sekaligus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Skenario tugas</em> memberi tahu partisipan <em>apa</em> yang ingin dicapai, bukan <em>bagaimana</em> cara mengkliknya. Kriteria lulus dikunci sebelum sesi (contoh: <em>'Berhasil sampai layar konfirmasi pembayaran menggunakan metode QRIS'</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis skenario dalam 3 langkah: (1) masukkan konteks realistis 1–2 kalimat; (2) hapus semua kata yang persis sama dengan label tombol di layar; (3) cantumkan kriteria selesai agar pengamat punya penilaian konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Instruksi buruk: <em>'Klik menu Akun, pilih Keamanan, lalu ganti PIN Anda.'</em> Skenario baik: <em>'Anda merasa seseorang mungkin melihat PIN Anda tadi pagi. Coba amankan kembali akun Anda lewat aplikasi ini.'</em> Latihan: ubah 3 instruksi langsung menjadi skenario tugas bebas petunjuk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan tes otomatis unit/integrasi kode.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi instrumen utama yang dijalankan terhadap prototipe Bab 15; merujuk Nielsen (1994) dan Goodman et al. (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelipkan kata persis dari navigasi sehingga partisipan sekadar bermain tebak kata alih-alih menunjukkan apakah menu intuitif.</p>

  </details>

  <details>
  <summary><h3>B. Protokol Moderated Think-Aloud dan Unmoderated Testing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih serta menjalankan sesi pengujian terpandu (<em>moderated</em>) maupun mandiri (<em>unmoderated</em>) secara objektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik <em>concurrent think-aloud</em> (berpikir sambil bekerja)</li>
    <li>Protokol moderator netral saat partisipan diam atau meminta bantuan</li>
    <li>Kapan memilih <em>unmoderated testing</em> (skala lebih besar, tugas singkat)</li>
    <li>Daftar periksa perekaman layar, audio, dan izin persetujuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Concurrent think-aloud</em> meminta partisipan menyuarakan apa yang mereka lihat, pikirkan, dan harapkan selama mengerjakan tugas. Pengingat netral baku moderator: <em>'Apa yang Anda pikirkan sekarang?'</em> (tanpa mengarahkan tindakan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan sesi 45 menit: (1) beri tahu tugas tidak menguji kepintaran partisipan; (2) demokan contoh <em>think-aloud</em> 30 detik; (3) beri satu tugas per waktu dan diamlah selama ia mencoba; (4) jika buntu &gt; 2 menit dan tampak frustrasi, catat sebagai gagal dan lanjut ke tugas berikutnya; (5) tutup dengan pertanyaan refleksi singkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat partisipan berhenti 12 detik di halaman verifikasi wajah dan bertanya <em>'Apakah saya harus tekan tombol ini?'</em>, moderator tidak menjawab ya/tidak, melainkan membalikkan pertanyaan: <em>'Menurut Anda, apa yang akan terjadi jika tombol itu ditekan?'</em> Latihan: pilih mode <em>moderated</em> atau <em>unmoderated</em> untuk 3 kasus riset berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian mata (<em>eye-tracking</em>) laboratorium khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip moderasi netral Bab 3.D ke evaluasi tugas; merujuk Nielsen (1994) dan Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Segera membenarkan langkah pengguna ketika mereka hampir salah klik sehingga kegagalan fatal antarmuka gagal terekam.</p>

  </details>

  <details>
  <summary><h3>C. Metrik Kinerja: Task Success, Time on Task, Error Rate, dan SEQ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekam dan merangkum empat metrik kuantitatif usabilitas utama beserta interpretasi rentangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Task Completion Rate</em> (TCR): sukses penuh, sukses dengan bantuan, gagal</li>
    <li><em>Time on Task</em> (ToT): menggunakan median atau rata-rata geometrik</li>
    <li><em>Error Rate</em>: jumlah klik salah atau penyimpangan jalur per tugas</li>
    <li><em>Single Ease Question</em> (SEQ): 1 pertanyaan skala 1–7 pasca-tugas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus utama: <code>TCR = N_sukses / N_total × 100%</code>. <strong>SEQ</strong> menanyakan <em>'Secara keseluruhan, seberapa mudah atau sulit tugas tadi?'</em> (1 = sangat sulit, 7 = sangat mudah). Rata-rata tolok ukur industri SEQ umumnya sekitar <code>5,5</code> (Sauro &amp; Lewis, 2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat dan hitung: (1) beri skor biner atau 3-tingkat pada tiap tugas; (2) hitung waktu dari layar pertama hingga kriteria lulus tercapai (gunakan median agar tidak terdistorsi 1 peserta sangat lambat); (3) hitung rata-rata SEQ per tugas untuk menemukan tugas paling menyulitkan; (4) sajikan tabel perbandingan antar-tugas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tugas <em>'Klaim Voucher Gratis Ongkir'</em> pada 8 partisipan: 5 sukses penuh, 1 sukses dengan petunjuk, 2 gagal (<code>TCR = 5/8 = 62,5%</code>), median waktu <code>42 detik</code>, dan rata-rata <code>SEQ = 4,1</code> (di bawah tolok ukur 5,5 — indikasi kuat perlu perbaikan). Latihan: hitung <code>TCR</code>, median <code>ToT</code>, dan rata-rata <code>SEQ</code> dari data 6 peserta contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan regresi lintas tugas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kuesioner akhir sesi SUS/PSSUQ di Bab 5.E; mengacu pada Sauro &amp; Lewis (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata aritmetik waktu tugas saat ada 1 peserta yang terputus internet 4 menit sehingga angka waktu rata-rata menjadi menyesatkan.</p>

  </details>

  <details>
  <summary><h3>D. Hukum Probabilitas Penemuan Masalah Nielsen (5 Pengguna)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase masalah usabilitas yang diperkirakan terungkap berdasarkan jumlah partisipan <code>n</code> dan memahami batas asumsi rumusnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus klasik <code>P(n) = 1 − (1 − p)^n</code> (Nielsen, 2000)</li>
    <li>Perhitungan untuk <code>p = 0,31</code> dan nilai <code>p</code> lebih kecil (masalah jarang)</li>
    <li>Mengapa 3 putaran × 5 pengguna lebih baik daripada 1 putaran × 15 pengguna</li>
    <li>Keterbatasan rumus bila populasi heterogen lintas segmen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus penemuan masalah usabilitas (Nielsen, 2000) menyatakan peluang menemukan masalah dengan visibilitas <code>p</code> oleh <code>n</code> penguji independen adalah <code>P(n) = 1 − (1 − p)^n</code>. Pada rata-rata empiris <code>p = 0,31</code>, <code>5</code> pengguna mengungkap sekitar <code>84%</code> masalah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan rumus secara tepat: (1) periksa apakah semua partisipan berasal dari satu segmen perilaku homogen; (2) hitung <code>P(n)</code> untuk <code>n = 3, 5, 8, 15</code>; (3) bila produk melayani 2 segmen sangat berbeda (mis. pembeli dan penjual), alokasikan 5 pengguna <em>per segmen</em>; (4) bagi anggaran 15 pengguna menjadi 3 siklus iterasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan <code>p = 0,31</code>: <code>n=1 → 31,0%</code>; <code>n=3 → 1 − 0,69³ = 67,1%</code>; <code>n=5 → 1 − 0,69⁵ = 84,4%</code>; <code>n=15 → 99,6%</code>. Untuk masalah langka (<code>p = 0,10</code>), 5 pengguna hanya menemukan <code>1 − 0,9⁵ = 41,0%</code>, sehingga masalah kritis jarang tetap butuh uji lebih luas atau evaluasi analitik. Latihan: hitung <code>P(6)</code> untuk <code>p = 0,25</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan ukuran sampel survei inferensial (Bab 5.C).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan ukuran sampel kualitatif Bab 2.D dengan strategi iterasi prototipe Bab 15.E; merujuk Nielsen (2000).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim cukup 5 pengguna untuk menemukan 100% semua bug dan isu aksesibilitas pada aplikasi lintas tiga peran pengguna berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Penilaian Keparahan Masalah (Nielsen Severity Rating 0–4)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi peringkat keparahan setiap masalah usabilitas berdasarkan tiga faktor (frekuensi, dampak, kegigihan) untuk menyusun prioritas perbaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi lima tingkat keparahan: <code>0</code> (bukan masalah) hingga <code>4</code> (bencana usabilitas)</li>
    <li>Tiga faktor penentu: frekuensi, dampak pada pengguna, dan keberulangan</li>
    <li>Pemisahan perbaikan mendesak sebelum rilis dari perbaikan kosmetik</li>
    <li>Menghindari inflasi semua temuan menjadi level 4</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala keparahan Nielsen (1994): <code>0</code> = tidak sepakat sebagai masalah; <code>1</code> = kosmetik (perbaiki jika waktu sisa); <code>2</code> = minor (prioritas rendah); <code>3</code> = mayor (prioritas tinggi wajib diperbaiki); <code>4</code> = bencana usabilitas (wajib diperbaiki sebelum produk dirilis).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai secara objektif: (1) catat masalah secara faktual dan jumlah partisipan terdampak; (2) tanyakan apakah pengguna bisa pulih sendiri atau berhenti total; (3) tetapkan angka <code>0–4</code> secara independen oleh 2 penilai lalu diskusikan selisihnya; (4) urutkan daftar temuan dari <code>4</code> turun ke <code>1</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tombol <em>'Bayar'</em> tertutup keyboard ponsel dan tidak bisa digulir ke bawah sehingga 4 dari 5 peserta gagal menyelesaikan pembelian diberi rating <code>4</code> (bencana). Sementara jarak ikon profil sedikit miring 2 px diberi rating <code>1</code> (kosmetik). Latihan: beri skor <code>0–4</code> untuk 4 temuan pengujian aplikasi tiket bioskop.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi bug keamanan perangkat lunak (CVSS).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan laporan temuan ke penjadwalan perbaikan sprint (Bab 12.E); merujuk Nielsen (1994).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan hampir semua isu menjadi rating <code>4</code> karena emosi sesaat sehingga tim engineering kehilangan panduan mana yang benar-benar mendesak.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis Pelaporan Temuan Usabilitas ke Backlog Produk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan evaluasi ringkas berbasis tabel temuan, bukti video pendek, rekomendasi praktis, dan status tindak lanjut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan satu halaman: ringkasan eksekutif, metrik, top 5 temuan</li>
    <li>Format kartu temuan: lokasi layar, dampak, bukti, rekomendasi, severity</li>
    <li>Klip video pendek 15–30 detik sebagai bukti paling persuasif</li>
    <li>Pelacakan perbaikan (<em>resolved / accepted risk / deferred</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu baris tabel temuan wajib memuat: <code>ID | Layar/Alur | Masalah | Bukti (n/N + klip) | Severity (0–4) | Rekomendasi | Pemilik</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup siklus evaluasi: (1) mulai presentasi dengan metrik ringkas (<code>TCR, SEQ, SUS</code>) dibanding target atau versi lalu; (2) bahas maksimal 5 temuan rating 3–4 secara mendalam dengan cuplikan video; (3) sepakati solusi bersama PM dan engineer di tempat; (4) masukkan tiket ke backlog sprint.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan uji <code>v2</code> menampilkan tabel perbandingan: tugas Checkout meningkat dari <code>TCR 60% → 100%</code> dan <code>SEQ 3,8 → 6,1</code>, sementara 1 temuan tersisa (rating 3 pada teks biaya admin) langsung dibuatkan tiket perbaikan sprint berikutnya. Latihan: susun 2 baris kartu temuan lengkap berdasarkan satu skenario uji gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan slide presentasi korporat panjang (Buku komunikasi bisnis).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi prototipe dan menyiapkan bahan arsip repositori di Bab 18.A; merujuk Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirimkan berkas PDF 40 halaman penuh tangkapan layar tanpa ringkasan prioritas sehingga tidak pernah dibaca oleh PM maupun engineer.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terapan di Indonesia: E-Commerce dan Fintech</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan seluruh metode riset UX dan pemodelan persona pada konteks nyata pasar Indonesia: dinamika e-commerce, layanan fintech dan QRIS, keterbatasan perangkat, keragaman literasi digital, serta kepatuhan regulasi.</p>

  <details>
  <summary><h3>A. Riset Pengguna E-Commerce: Keranjang, COD, dan Kepercayaan Ulasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang rencana riset end-to-end untuk mengungkap pendorong konversi dan pembatalan pada ekosistem e-commerce Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor unik belanja daring lokal: COD, gratis ongkir, promo voucher, ulasan foto</li>
    <li>Merancang wawancara untuk perilaku penundaan checkout (<em>cart abandonment</em>)</li>
    <li>Segmentasi persona pembeli kota besar vs kota tingkat 2–3</li>
    <li>Menguji kejelasan rincian biaya layanan dan estimasi tiba</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pengabaian keranjang dihitung <code>CAR = (1 − N_checkout_sukses / N_tambah_keranjang) × 100%</code>. Penelitian lokal wajib memisahkan hambatan harga (ongkir/biaya) dari hambatan kepercayaan (ulasan/COD).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang studi: (1) tarik data drop-off per metode bayar (VA, e-wallet, COD); (2) rekrut 6 pengguna kota besar dan 6 luar Jawa untuk wawancara berbasis transaksi terakhir; (3) amati bagaimana mereka membandingkan ulasan pembeli dan syarat voucher; (4) rumuskan perbaikan alur keranjang dan uji prototipe.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 12 wawancara pembeli di Makassar dan Surabaya, terungkap 7 pembeli memilih metode COD bukan karena tidak punya rekening bank, melainkan karena takut barang tidak sesuai foto dan ingin memastikan paket benar-benar tiba. Latihan: rancang 3 pertanyaan wawancara netral mengenai kebiasaan memakai voucher gratis ongkir.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi logistik rantai pasok atau penetapan komisi penjual.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan metode Bab 3, Bab 5, dan Bab 8 pada kasus riil Indonesia; merujuk Goodman et al. (2012) dan Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamaratakan perilaku pengguna luar Jawa dengan sampel responden hanya dari Jakarta Selatan.</p>

  </details>

  <details>
  <summary><h3>B. Riset Pengguna Fintech dan Dompet Digital: KYC, QRIS, dan Transparansi Biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi hambatan kepercayaan, keamanan, dan keberhasilan tugas pada layanan keuangan digital di Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gesekan verifikasi e-KYC (foto e-KTP dan liveness detection)</li>
    <li>Riset kontekstual pembayaran QRIS di kasir ramai</li>
    <li>Menguji pemahaman pengguna terhadap biaya admin, bunga, dan tenor</li>
    <li>Menangani keraguan privasi saat wawancara layanan finansial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik kritis e-KYC meliputi <code>First-Pass Approval Rate</code> (lolos sekali coba) dan waktu rata-rata unggah hingga terverifikasi. Setiap layar biaya wajib diuji pemahamannya melalui pertanyaan parafrasa (<em>teach-back</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan evaluasi fintech: (1) lakukan observasi penggunaan QRIS langsung di kondisi cahaya luar ruangan dan jaringan seluler biasa; (2) pakai metode <em>teach-back</em> (<em>'Dengan kalimat sendiri, berapa total yang harus dibayar bulan depan?'</em>) pada layar ringkasan pinjaman; (3) terapkan anonimisasi saldo/NIK ketat (UU PDP, 2022).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam uji pemahaman layar ringkasan cicilan, 5 dari 8 partisipan keliru mengira angka cicilan pokok adalah total tagihan bulanan karena biaya layanan diletakkan dalam catatan kaki abu-abu kecil. Setelah dirangkum dalam satu kotak total tebal, 8 dari 8 menjawab benar. Latihan: rancang skenario uji e-KYC dengan simulasi kondisi cahaya redup.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup nasihat keuangan pribadi maupun audit keamanan kriptografi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan etika UU PDP (2022) di Bab 1.E dengan uji pemahaman Bab 16; selaras dengan Sauro &amp; Lewis (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji pemindaian QRIS hanya di ruang kantor ber-Wi-Fi kencang dan pencahayaan sempurna sehingga gagal mendeteksi masalah di pasar nyata.</p>

  </details>

  <details>
  <summary><h3>C. Adaptasi Perangkat Entry-Level dan Jaringan Tidak Stabil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol riset yang realistis bagi mayoritas pengguna ponsel Android kelas menengah-bawah dan koneksi seluler fluktuatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian di ponsel nyata layar kecil (360 dp) dan RAM terbatas (3–4 GB)</li>
    <li>Simulasi jaringan 3G/4G lambat dan kondisi terputus sesaat</li>
    <li>Menilai ukuran berkas gambar, beban gulir, dan konsumsi kuota</li>
    <li>Dampak latensi tinggi terhadap persepsi kepercayaan saat pembayaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kinerja persepsi interaksi menuntut umpan balik sistem yang cepat (Norman, 2013). Ketika respons jaringan melebihi <code>3 detik</code> pada tombol bayar, pengguna cenderung mengetuk ulang karena mengira aplikasi macet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketahanan perangkat: (1) sediakan minimal 1 ponsel uji kelas entry-level saat sesi evaluasi; (2) aktifkan pembatasan kecepatan jaringan (<em>network throttling</em>) untuk mensimulasikan daerah sinyal lemah; (3) periksa apakah tombol aksi tetap terkunci aman (<em>loading indicator</em>) selama permintaan tertunda; (4) catat dampak kelelahan ruang penyimpanan ponsel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat diuji pada jaringan lambat 1 Mbps, layar beranda dengan banner beresolusi besar memuat selama <code>6,4 detik</code>, membuat 4 dari 6 peserta menekan tombol keluar sebelum konten muncul. Mengganti dengan tampilan <em>skeleton</em> ringan menurunkan persepsi waktu tunggu dan mencegah keluar dini. Latihan: buat daftar 4 parameter lingkungan uji perangkat untuk aplikasi pertanian daerah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi kode kompilasi Android/iOS.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan penanganan <em>loading/offline state</em> (Bab 13.B) dengan kenyataan pengguna Indonesia.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji prototipe di laptop layar lebar atau ponsel flagship terbaru dengan Wi-Fi fiber 100 Mbps.</p>

  </details>

  <details>
  <summary><h3>D. Keragaman Bahasa Lokal dan Tingkat Literasi Digital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang instrumen riset dan label antarmuka yang inklusif bagi pengguna lintas tingkat pendidikan dan kebiasaan bahasa daerah/sehari-hari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji istilah serapan Inggris vs padanan Indonesia (contoh: <em>Checkout, Voucher, Cashback</em>)</li>
    <li>Menghindari kalimat panjang dan instruksi bertingkat di layar ponsel</li>
    <li>Pemanfaatan ikon disertai label teks (tidak pernah ikon telanjang tanpa teks)</li>
    <li>Adaptasi wawancara ketika partisipan lebih nyaman berbahasa campuran lokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterbacaan mikro-teks diukur secara praktis melalui tes pemahaman kata dan kesesuaian panjang kalimat (target ideal ≤ 12–15 kata per pesan peringatan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laksanakan uji bahasa: (1) pilih 5–8 istilah kunci yang berpotensi asing; (2) jalankan uji arti cepat (<em>'Menurut Anda, tombol ini fungsinya apa?'</em>) pada pengguna non-tech; (3) pertahankan istilah Inggris hanya bila terbukti lebih dikenal pasar (mis. <em>transfer, QRIS, login</em>); (4) pasangkan selalu ikon penting dengan label teks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi 10 pengguna di luar kota besar, kata <em>'Setel Ulang'</em> dipahami 9/10 orang, sementara <em>'Reset'</em> dipahami 6/10, dan <em>'Re-authenticate'</em> hanya 1/10. Penggunaan ikon keranjang tanpa teks juga membingungkan 3 pengguna pemula dibanding ikon bertulisan <em>'Keranjang'</em>. Latihan: evaluasi 5 istilah antarmuka aplikasi kesehatan untuk audiens usia 50+.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lokalisasi teknis i18n/l10n multibahasa perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat prinsip keselarasan mental model (Bab 13.D) dalam konteks sosiokultural Indonesia; mengacu pada Norman (2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan istilah teknologi bahasa Inggris mutakhir di setiap tombol hanya agar terdengar modern bagi kalangan internal startup.</p>

  </details>

  <details>
  <summary><h3>E. Kepatuhan Privasi Data dan Aksesibilitas Dasar dalam Riset Lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan persyaratan perlindungan data pribadi dan aksesibilitas dasar (kontras, ukuran teks, target sentuh) sejak tahap riset dan wireframe.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transparansi pengumpulan data di alur persetujuan aplikasi (UU PDP, 2022)</li>
    <li>Menilai ukuran target sentuh minimum (<code>48×48 dp</code>) bagi pengguna jari besar/beraktivitas</li>
    <li>Memastikan kontras teks minimum saat berada di luar ruangan</li>
    <li>Menyertakan partisipan dengan keterbatasan penglihatan ringan atau lansia</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar praktis keterbacaan dasar mensyaratkan target sentuh minimal <code>48×48 dp</code> (Android) dan <code>44×44 pt</code> (iOS), serta rasio kontras teks normal minimal <code>4,5:1</code> terhadap latar belakang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan audit inklusi: (1) tinjau teks izin kamera/lokasi/kontak agar menjelaskan alasan jelas dan opsional bila tidak wajib; (2) sertakan minimal 1–2 partisipan berusia &gt; 50 tahun atau berkacamata minus pada studi produk massa; (3) uji keterbacaan kontras teks abu-abu muda di bawah cahaya luar ruangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teks syarat dan ketentuan berwarna abu-abu terang (<code>rasio kontras 2,1:1</code>) gagal terbaca oleh seluruh 3 peserta lansia di bawah lampu terang. Menaikkan gelap teks hingga rasio <code>5,2:1</code> menuntaskan hambatan baca tanpa mengubah tata letak. Latihan: tinjau 1 layar izin akses lokasi aplikasi pesan antar terhadap kejelasan dan kepatuhan UU PDP (2022).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit sertifikasi WCAG AAA penuh atau opini hukum regulator.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali kewajiban etika Bab 1.E dan menyempurnakan daftar periksa serah terima Bab 14.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap aksesibilitas sebagai fitur tambahan belakangan yang hanya relevan untuk sedikit pengguna, padahal juga menyelamatkan pengguna di bawah terik matahari.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Operasionalisasi Riset UX dan Repositori Pengetahuan (ResearchOps)</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini membahas cara membangun sistem kerja riset berkelanjutan (<em>ResearchOps</em>): merawat repositori pengetahuan terindeks, mengelola panel partisipan etis, menyosialisasikan insight, mengukur dampak bisnis, serta merangkai proyek portofolio akhir.</p>

  <details>
  <summary><h3>A. Membangun Repositori Riset Terindeks dan Terlacak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang struktur repositori riset UX dengan taksonomi tag konsisten agar temuan lama mudah dicari ulang dan tidak hilang saat peneliti berganti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur folder berdasarkan produk/domain, metode, dan kuartal</li>
    <li>Skema tag standar: Persona, Tahap Journey, Tema Masalah, Tingkat Keyakinan</li>
    <li>Pemisahan data mentah sensitif dari ringkasan insight lintas tim</li>
    <li>Aturan masa berlaku (<em>freshness date</em>) agar tim tahu kapan temuan perlu diuji ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Atomic Research Repository</em> memecah laporan besar menjadi unit kecil saling tertaut: <code>Eksperimen → Fakta (bukti) → Insight → Rekomendasi/Keputusan</code>, masing-masing diberi ID unik seperti <code>RES-2026-014</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun repositori dalam 4 langkah: (1) pilih satu alat tunggal yang dapat dicari (misalnya Notion/Confluence/Dovetail); (2) definisikan maksimal 4 sumbu tag agar disiplin pengisian terjaga; (3) batasi akses folder rekaman mentah hanya untuk tim riset inti; (4) jadwalkan pembersihan arsip usang (&gt; 18 bulan) tiap semester.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat tim baru ingin merombak fitur pengembalian dana, pencarian tag <code>#refund #pain-point</code> di repositori menemukan 3 studi lama yang langsung menghemat waktu rekrutmen sekitar 2 minggu kerja. Latihan: rancang templat metadata 6 kolom untuk indeks laporan riset perusahaan startup.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi database enterprise skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghimpun seluruh artefak dari Bab 1–17 ke dalam satu sistem pengetahuan hidup; merujuk Kalbach (2020) dan Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan puluhan file PDF bernama <em>'Final_Report_v2_Fix.pdf'</em> di folder Google Drive pribadi sehingga tidak ada yang bisa menemukannya 3 bulan kemudian.</p>

  </details>

  <details>
  <summary><h3>B. Tata Kelola Panel Partisipan dan Insentif Etis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola basis data kandidat partisipan yang sehat, mencegah kejenuhan peserta (<em>research fatigue</em>), dan menjaga kepatuhan privasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan jeda istirahat partisipan (<em>cooldown period</em> minimal 60–90 hari)</li>
    <li>Transparansi pencatatan riwayat partisipasi dan insentif</li>
    <li>Prosedur penghapusan mandiri (<em>opt-out</em>) sesuai UU PDP (2022)</li>
    <li>Mencegah masuknya <em>professional respondents</em> yang mengulang opini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Cooldown period</em> adalah batas waktu minimum sebelum partisipan yang sama boleh diundang kembali ke studi sejenis (umumnya <code>60–90 hari</code>) guna menghindari bias keakraban dan kejenuhan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelola panel: (1) rekam hanya atribut penyaringan relevan beserta tanggal persetujuan sadar; (2) simpan kontak dalam tabel terenkripsi terpisah dari hasil wawancara; (3) tandai tanggal sesi terakhir untuk penegakan <em>cooldown</em> otomatis; (4) sediakan tautan berhenti berlangganan satu klik pada setiap email/pesan undangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari panel 400 kandidat, pemeriksaan otomatis menyaring keluar 65 orang yang pernah diwawancarai dalam 60 hari terakhir dan 12 orang yang memilih <em>opt-out</em>, menyisakan 323 kandidat segar yang siap diseleksi <em>screener</em>. Latihan: tulis kebijakan singkat 5 poin pengelolaan panel partisipan untuk tim produk fintech.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jasa rekrutmen agensi komersial eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan tata kelola logistik Bab 2.E dan kewajiban hukum UU PDP (2022) di Bab 1.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengundang 5 orang pelanggan yang sama berulang kali setiap bulan sehingga mereka mulai berpikir seperti desainer internal, bukan pengguna nyata.</p>

  </details>

  <details>
  <summary><h3>C. Sosialisasi Insight: UX Readout, Video Highlight, dan Poster Ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengemas temuan riset sesuai audiensnya (eksekutif, PM, engineer) agar insight benar-benar memengaruhi keputusan, bukan hanya disimpan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format penyajian berjenjang: 1 kalimat keputusan, 3 poin utama, lampiran detail</li>
    <li>Merangkai <em>highlight reel</em> video 2–3 menit dari suara asli pengguna</li>
    <li>Menyelenggarakan sesi tanya-jawab interaktif (<em>UX Watch Party</em>)</li>
    <li>Menghindari presentasi metodologi terlalu teknis bagi pimpinan bisnis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip komunikasi riset efektif: <code>Keputusan dulu → Dampak bisnis → Bukti pengguna → Rincian metode (di lampiran)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan readout 20 menit: (1) buka dengan 1 pertanyaan bisnis yang terjawab dan dampaknya; (2) putar 1 klip video pendek (60–90 detik) yang merangkum hambatan terbesar; (3) sajikan maksimal 3 rekomendasi terurut berdasarkan <em>severity</em>; (4) habiskan separuh waktu untuk diskusi keputusan bersama tim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika laporan 25 slide tentang gagalnya alur unggah KTP diganti dengan 1 tabel ringkas + klip video 90 detik yang memperlihatkan pengguna 3 kali gagal memotret e-KTP akibat pantulan lampu, pimpinan produk langsung menyetujui alokasi 1 sprint perbaikan keesokan harinya. Latihan: ubah pembukaan laporan akademik panjang menjadi ringkasan eksekutif 3 kalimat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain slide pemasaran penjualan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyebarluaskan temuan Bab 7 dan Bab 16 ke seluruh pemangku kepentingan; merujuk Hall (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan 15 menit pertama sesi <em>readout</em> untuk menjelaskan definisi analisis tematik sehingga eksekutif kehilangan perhatian sebelum melihat satu pun temuan.</p>

  </details>

  <details>
  <summary><h3>D. Mengukur Dampak Bisnis Riset UX</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan perubahan desain berbasis riset terhadap indikator bisnis nyata (konversi, retensi, penurunan tiket CS, penghematan waktu rekayasa).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan metrik aktivitas riset (jumlah wawancara) dari metrik dampak (kenaikan konversi)</li>
    <li>Pelacakan sebelum–sesudah pasca-rilis (30 hari sebelum vs 30 hari sesudah)</li>
    <li>Menghitung penghematan biaya dari pencegahan pengerjaan ulang (<em>rework</em>)</li>
    <li>Menuliskan studi dampak secara jujur dengan mencatat faktor pengganggu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dampak biaya tiket dukungan sederhana dapat diperkirakan sebagai <code>Penghematan = ΔTiket_bulanan × Biaya_per_tiket</code>. Jangan mengklaim 100% kenaikan pendapatan hanya dari riset bila ada kampanye promo bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur dampak dalam 4 langkah: (1) kunci metrik dasar (<em>baseline</em>) 30 hari sebelum perubahan dirilis; (2) catat perubahan yang langsung diturunkan dari temuan riset; (3) pantau ulang metrik yang sama 30 hari setelah rilis penuh; (4) dokumentasikan hasilnya di repositori bersama catatan konteks (misalnya promo/libur nasional).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbaikan kejelasan biaya ongkir hasil temuan <code>INS-04</code> diikuti penurunan tiket keluhan CS terkait <em>'salah paham harga'</em> dari <code>1.200</code> menjadi <code>750 tiket/bulan</code> (turun <code>450 tiket</code>). Bila biaya penanganan Rp8.000/tiket, potensi penghematan operasional mencapai <code>Rp3.600.000/bulan</code>. Latihan: hitung dampak terhadap jumlah pesanan sukses per 10.000 kunjungan jika konversi naik dari 3,2% menjadi 4,1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas atribusi ekonometrik multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus pengukuran nilai riset dari Bab 1.A dan Bab 13.E; merujuk Sauro &amp; Lewis (2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Membanggakan jumlah jam wawancara yang telah dilakukan tanpa pernah melacak apakah satu pun rekomendasi benar-benar meningkatkan pengalaman pengguna.</p>

  </details>

  <details>
  <summary><h3>E. Proyek Portofolio Akhir: Studi Kasus Riset UX Ujung-ke-Ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai satu studi kasus portofolio riset UX lengkap yang menampilkan alur berpikir kritis, bukti nyata, iterasi, serta refleksi pembelajaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur studi kasus 6 bagian: konteks, metode, sintesis, artefak, uji, dampak</li>
    <li>Menampilkan bukti proses nyata (foto sketsa, potongan catatan, tabel metrik)</li>
    <li>Menyertakan bagian <em>'apa yang saya ubah jika diulang'</em> (refleksi jujur)</li>
    <li>Anonimisasi data perusahaan/klien agar aman dipublikasikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Portofolio riset yang kuat dinilai dari kualitas keterlacakan keputusan: <code>Masalah → Bukti → Insight → Perubahan Desain → Hasil Uji</code>, bukan hanya kerapian mockup visual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun portofolio akhir: (1) pilih 1 masalah nyata di lingkungan sekitar (mis. aplikasi layanan publik, warung lokal, atau e-commerce); (2) jalankan minimal 6 wawancara/observasi, 1 persona berbasis data, 1 journey map, wireframe mid-fi, dan 1 putaran uji usabilitas 5 pengguna; (3) rangkum dalam halaman 800–1.200 kata lengkap dengan tabel metrik; (4) hapus seluruh data sensitif sebelum dipublikasikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu studi kasus lengkap menunjukkan masalah awal (<em>TCR 40%</em> pada alur cari jadwal puskesmas), proses sintesis 8 wawancara, 2 perubahan wireframe kunci, hasil uji ulang (<em>TCR 100%, SEQ 6,2</em>), serta catatan keterbatasan sampel kecil. Latihan: buat kerangka 6 judul bagian untuk studi kasus portofolio akhir Anda sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persiapan teknis wawancara kerja atau negosiasi gaji.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh rangkaian kompetensi Bab 1–18 menjadi satu karya nyata siap pakai; merujuk Hall (2019) dan Cooper et al. (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan hanya hasil akhir layar indah tanpa satu pun bukti masalah awal, kutipan riset, atau catatan mengapa solusi tertentu dipilih.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>

<p>Seluruh rujukan berikut dikutip secara konsisten pada label <em>Keterkaitan</em> di dalam bab-bab buku ini dan digunakan untuk memverifikasi definisi, rumus, serta batas keabsahan metode riset UX.</p>

  <ul>
    <li><strong>Cooper et al., 2014:</strong> Cooper, A., Reimann, R., Cronin, D., &amp; Noessel, C. (2014). <em>About Face: The Essentials of Interaction Design</em> (4th ed.). Indianapolis: John Wiley &amp; Sons.</li>
    <li><strong>Goodman et al., 2012:</strong> Goodman, E., Kuniavsky, M., &amp; Moed, A. (2012). <em>Observing the User Experience: A Practitioner's Guide to User Research</em> (2nd ed.). Waltham: Morgan Kaufmann / Elsevier.</li>
    <li><strong>Hall, 2019:</strong> Hall, E. (2019). <em>Just Enough Research</em> (2nd ed.). New York: A Book Apart.</li>
    <li><strong>Kalbach, 2020:</strong> Kalbach, J. (2020). <em>Mapping Experiences: A Complete Guide to Customer Alignment Through Journeys, Blueprints, and Diagrams</em> (2nd ed.). Sebastopol: O'Reilly Media.</li>
    <li><strong>Norman, 2013:</strong> Norman, D. (2013). <em>The Design of Everyday Things</em> (Revised &amp; Expanded Edition). New York: Basic Books.</li>
    <li><strong>Nielsen, 1994:</strong> Nielsen, J. (1994). <em>Usability Engineering</em>. San Francisco: Morgan Kaufmann.</li>
    <li><strong>Nielsen, 2000:</strong> Nielsen, J. (2000). Why You Only Need to Test with 5 Users. <em>Nielsen Norman Group</em>. Tersedia di nngroup.com.</li>
    <li><strong>Sauro &amp; Lewis, 2016:</strong> Sauro, J., &amp; Lewis, J. R. (2016). <em>Quantifying the User Experience: Practical Statistics for User Research</em> (2nd ed.). Cambridge: Morgan Kaufmann.</li>
    <li><strong>Guest et al., 2006:</strong> Guest, G., Bunce, A., &amp; Johnson, L. (2006). How Many Interviews Are Enough? An Experiment with Data Saturation and Variability. <em>Field Methods</em>, 18(1), 59–82.</li>
    <li><strong>Patton, 2015:</strong> Patton, M. Q. (2015). <em>Qualitative Research &amp; Evaluation Methods</em> (4th ed.). Thousand Oaks: SAGE Publications.</li>
    <li><strong>Braun &amp; Clarke, 2006:</strong> Braun, V., &amp; Clarke, V. (2006). Using Thematic Analysis in Psychology. <em>Qualitative Research in Psychology</em>, 3(2), 77–101.</li>
    <li><strong>Brooke, 1996:</strong> Brooke, J. (1996). SUS: A 'Quick and Dirty' Usability Scale. Dalam Jordan, P. W., et al. (Eds.), <em>Usability Evaluation in Industry</em> (hlm. 189–194). London: Taylor &amp; Francis.</li>
    <li><strong>Lewis, 2002:</strong> Lewis, J. R. (2002). Psychometric Evaluation of the PSSUQ Using Data from Five Years of Usability Studies. <em>International Journal of Human-Computer Interaction</em>, 14(3–4), 463–488.</li>
    <li><strong>Osterwalder et al., 2014:</strong> Osterwalder, A., Pigneur, Y., Bernarda, G., &amp; Smith, A. (2014). <em>Value Proposition Design</em>. Hoboken: John Wiley &amp; Sons.</li>
    <li><strong>Ulwick, 2016:</strong> Ulwick, A. W. (2016). <em>Jobs to be Done: Theory to Practice</em>. Idea Bite Press.</li>
    <li><strong>Patton, 2014:</strong> Patton, J. (2014). <em>User Story Mapping: Discover the Whole Story, Build the Right Product</em>. Sebastopol: O'Reilly Media.</li>
    <li><strong>Hick, 1952:</strong> Hick, W. E. (1952). On the Rate of Gain of Information. <em>Quarterly Journal of Experimental Psychology</em>, 4(1), 11–26.</li>
    <li><strong>UU PDP, 2022:</strong> Republik Indonesia. (2022). <em>Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP)</em>. Lembaran Negara Republik Indonesia Tahun 2022 Nomor 196.</li>
  </ul>

</details>
