<h1>Dari Rusak ke Andal: Evolusi Strategi Perawatan</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Identitas:</strong> Bidang 02. TEKNIK MESIN — Cabang 05. Rekayasa Terapan dan Keandalan — Rumpun Manajemen Perawatan dan RCM — Blueprint Buku 21 (19 Bab, 98 Subbab).</p>

<p><strong>Batas Cakupan:</strong> Strategi perawatan: breakdown/fail-to-operate, preventive, predictive, proactive; run-to-failure yang sah; maintenance policy matrix; comparison tabel; studi kasus singkat transisi breakdown → proactive; kaitan dengan OEE (detail milik Buku 25 (Rekayasa Terapan dan Keandalan)). TIDAK membahas RCM secara mendalam (milik Buku 22 (Rekayasa Terapan dan Keandalan)), tidak membahas operasi CMMS (milik Buku 24 (Rekayasa Terapan dan Keandalan)), dan tidak membahas analisis getaran teknis (milik rumpun Perawatan Prediktif dan Condition Monitoring di cabang ini).</p>

<details>
<summary><h2>Bab 1: Landasan dan Terminologi Strategi Perawatan (EN 13306)</h2></summary>
<p><strong>Catatan:</strong> Menyamakan kosakata teknis perawatan menurut EN 13306:2017 [S1] agar pemilihan kebijakan aset terbebas dari kerancuan istilah.</p>


  <details>
  <summary><h3>A. Peran strategis perawatan bagi keandalan pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran fungsi perawatan dari pusat biaya pasif menjadi penopang kapasitas produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kontribusi perawatan terhadap keselamatan, mutu produk, dan kapasitas tersedia pabrik [S1][S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aset terawat mempertahankan output nominal tanpa lonjakan cacat.</li>
    <li>Biaya kegagalan melampaui ongkos perbaikan langsung saat lini berhenti.</li>
    <li>Keterlibatan manajemen senior menentukan keberhasilan transisi strategi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi aset = unjuk kerja minimal yang wajib dipenuhi mesin dalam konteks operasinya; keandalan = peluang aset bekerja tanpa gagal selama periode tertentu [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Petakan lima kerugian terbesar akibat mesin tidak andal di satu lini.</li>
    <li>Kelompokkan dampak ke kategori keselamatan, lingkungan, produksi, dan biaya langsung.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 120 perintah kerja bulanan di lini pengemasan, 72 bersifat preventif, 30 korektif tertunda, dan 18 korektif segera (<code>18 / 120 &times; 100% = 15,0%</code> reaktif mendesak).</li>
    <li>Latihan: klasifikasikan 40 pekerjaan bulan lalu (26 terjadwal, 8 perbaikan tunggu shutdown, 6 darurat) ke proporsi persen EN 13306. (Jawaban: 65,0% preventif; 20,0% korektif tertunda; 15,0% korektif segera).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan peran manajerial perawatan; detail struktur organisasi pabrik besar tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi definisi baku EN 13306:2017 pada subbab B–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keberhasilan tim perawatan hanya dari rendahnya tagihan suku cadang bulanan [S4].</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi EN 13306:2017: korektif versus preventif</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan tindakan setelah gangguan terjadi dari tindakan sebelum gangguan muncul [S1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan setiap perintah kerja bengkel ke dalam kategori korektif atau preventif secara konsisten [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Korektif dilakukan sesudah fault terdeteksi untuk memulihkan fungsi.</li>
    <li>Preventif dilakukan sebelum gagal guna memperlambat degradasi.</li>
    <li>Satu unit mesin dapat menerima kedua jenis tindakan untuk mode berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CM (Corrective Maintenance) = perbaikan pasca-fault; PM (Preventive Maintenance) = intervensi pra-kegagalan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tanya apakah kerusakan sudah terjadi saat pekerjaan diminta.</li>
    <li>Jika sudah, beri kode CM; jika belum, beri kode PM lalu tentukan jenis pemicunya.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: lini dengan 80% jam teknisi habis untuk perbaikan darurat (320 dari 400 jam/bulan) menyisakan hanya 80 jam untuk inspeksi terencana.</li>
    <li>Latihan: hitung sisa jam preventif bila total kapasitas 5 teknisi adalah 800 jam/bulan dan 55% terserap gangguan mendadak. (Jawaban: <code>800 &times; (1 - 0,55) = 360 jam/bulan</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Mengikuti definisi EN 13306:2017; bukan panduan kodefikasi database CMMS (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pemilahan sub-kategori pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat penggantian sabuk putus sebagai PM hanya karena dikerjakan tim PM [S1].</p>
  </details>
  <details>
  <summary><h3>C. Korektif segera versus korektif tertunda</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perbaikan darurat yang tidak bisa ditunggu dari kerusakan minor yang aman dijadwalkan [S1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan apakah suatu fault memerlukan penghentian seketika atau cukup masuk antrean backlog [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Immediate CM: kerusakan mengancam K3, lingkungan, atau menghentikan lini utama.</li>
    <li>Deferred CM: cacat non-kritis yang bisa menunggu jendela henti terencana.</li>
    <li>Menunda perbaikan terencana memangkas biaya lembur dan pengiriman kilat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ICM = korektif segera tanpa penundaan; DCM = korektif tertunda sesuai aturan prioritas [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa dampak keselamatan dan risiko kerusakan merambat dalam 48 jam.</li>
    <li>Bila aman dan terukur, masukkan ke rencana kerja pekan berikutnya.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: tim yang mengalihkan 4 aset kritis dari overhaul 6-bulanan (4 &times; 8 jam = 32 jam) ke inspeksi berbasis kondisi (4 &times; 1,5 jam = 6 jam) menghemat 26 jam henti terjadwal per siklus.</li>
    <li>Latihan: hitung penghematan jam tahunan jika 6 kipas exhaust berpindah dari bongkar tahunan 5 jam menjadi inspeksi getaran 0,5 jam dua kali setahun. (Jawaban: <code>6 &times; (5 - 1) = 24 jam/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci matriks SLA prioritas work order dalam perangkat lunak (ranah Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemahaman biaya breakdown pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menangani seluruh kebocoran kecil secara darurat hingga jam kerja tim terkuras habis [S4].</p>
  </details>
  <details>
  <summary><h3>D. Predetermined, condition-based, dan predictive</h3></summary>
  <p><strong>Catatan:</strong> Mengunci batas pembeda ketiga cabang preventif EN 13306:2017 [S1][S6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pemicu kalender/jam, ambang batas kondisi, dan peramalan tren kegagalan [S1][S6].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Predetermined berjalan pada interval waktu atau pemakaian tetap.</li>
    <li>Condition-based bertindak saat hasil ukur melampaui batas izin.</li>
    <li>Predictive menambahkan kurva tren untuk menaksir tanggal intervensi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TBM/UBM = predetermined; CBM = evaluasi kondisi saat ini; PdM = CBM dengan proyeksi tren masa depan [S1][S6].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji apakah tugas dikerjakan tanpa melihat kondisi fisik aset.</li>
    <li>Jika memakai pembacaan alat ukur, periksa apakah ada proyeksi tanggal gagal.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada kompresor udara 37 kW, penggantian oli tiap 2.000 jam adalah <em>predetermined</em> (TBM), ganti filter saat &Delta;P &gt; 1,2 bar adalah CBM, penjadwalan ganti bearing berbasis tren getaran mingguan adalah PdM, dan ganti sabuk saat putus (bila aman) adalah korektif (CM).</li>
    <li>Latihan: klasifikasikan 4 tugas kompresor berikut: (a) ganti elemen oli tiap 4.000 jam, (b) bersihkan radiator saat suhu naik &gt; 85 &deg;C, (c) ganti katup sebelum aus berdasarkan analisis laju penurunan tekanan, (d) perbaiki bocor selang mendadak. (Jawaban: <code>(a) TBM, (b) CBM, (c) PdM, (d) CM</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Hanya menetapkan definisi strategis; analisis spektrum sinyal dibahas di rumpun Condition Monitoring.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi Bab 5, Bab 6, dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut penggantian oli berbasis jam meter sebagai perawatan berbasis kondisi [S1].</p>
  </details>
  <details>
  <summary><h3>E. Lintasan evolusi perawatan generasi satu sampai empat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perubahan cara industri memelihara mesin dari 1950-an hingga era data [S2][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memposisikan kematangan pabriknya pada tahapan evolusi perawatan industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evolusi strategi tidak menuntut setiap pabrik melompat langsung ke PdM digital.</li>
    <li>Tahap dasar dimulai dari pemilahan aset kritis dan pencatatan riwayat kerusakan yang rapi.</li>
    <li>Pembahasan lengkap jebakan membeli teknologi sebelum strategi tersedia dikunci pada <strong>Bab 12D</strong> dan kesiapan kompetensi pada <strong>Bab 9D</strong> [S5].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spektrum evolusi: Reaktif → Preventif Terjadwal → Berbasis Kondisi/Prediktif → Proaktif [S5].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan praktik harian pabrik terhadap empat ciri utama tiap generasi.</li>
    <li>Tandai lompatan realistis berikutnya tanpa melompati disiplin dasar.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pabrik berumur 15 tahun dengan 30 pompa mulai dari fase 1 (pengumpulan data 6 bulan, biaya Rp0 alat baru) sebelum mempertimbangkan pembelian sensor di fase 2.</li>
    <li>Latihan: urutkan 3 langkah pertama untuk pabrik berisi 50 mesin yang belum memiliki daftar aset: (a) beli sensor getaran, (b) sensus &amp; pelabelan aset, (c) catat 5 mesin paling sering macet. (Jawaban: <code>(b) &rarr; (c) &rarr; (a)</code>; sensus dan data prioritas harus selesai sebelum beli sensor).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Ulasan ringkas kontekstual; sejarah aviasi RCM lengkap berada di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari peta jalan transformasi 12–36 bulan di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan teknologi prediktif canggih di pabrik yang pencatatan kerusakannya belum rapi [S4].</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Anatomi Kegagalan dan Enam Pola Nowlan & Heap</h2></summary>
<p><strong>Catatan:</strong> Menelaah enam pola probabilitas kegagalan kondisional dari studi Nowlan & Heap (1978) [S2][S5] yang melandasi pemilihan strategi modern.</p>


  <details>
  <summary><h3>A. Fungsi, kegagalan fungsional, dan mode kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Memecah definisi kerusakan ke tiga tingkat analisis yang tajam [S2][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis pernyataan mode kegagalan yang jelas untuk membedakan sebab fisik dari akibat operasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan parsial terjadi saat kinerja turun di bawah ambang proses.</li>
    <li>Mode kegagalan menjelaskan mekanisme fisik seperti aus, retak, atau tersumbat.</li>
    <li>Satu fungsi tunggal dapat memiliki banyak mode kegagalan berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FF = hilangnya kemampuan memenuhi fungsi terukur; FM = peristiwa pemicu FF [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tulis standar kinerja yang diharapkan lengkap dengan angkanya.</li>
    <li>Daftarkan seluruh cara fisik mesin dapat gagal memenuhi angka tersebut.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada 100 komponen mekanik sampel, merujuk temuan Nowlan &amp; Heap (~11% pola terkait usia A–C), hanya sekitar 11 mode kegagalan yang idealnya memakai jadwal ganti berdasarkan umur, sedangkan ~89% (pola D–F) memerlukan strategi berbasis kondisi atau desain ulang.</li>
    <li>Latihan: dari 60 mode kegagalan pompa industri, perkirakan jumlah mode yang tidak memiliki zona keausan dominan menurut distribusi Nowlan &amp; Heap. (Jawaban: sekitar <code>89% &times; 60 &approx; 53 mode</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan dasar; analisis FMEA dan RCM penuh milik Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat membaca kurva pola kegagalan pada subbab B–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'mesin rusak' sebagai mode kegagalan sehingga strategi pencegahannya kabur.</p>
  </details>
  <details>
  <summary><h3>B. Pola berbasis usia: kurva A, B, dan C</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji kelompok kecil komponen yang risikonya memang meningkat seiring umur [S2][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ciri komponen dengan zona keausan nyata agar interval penggantian tepat sasaran [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola A (bak mandi, sekitar 4%): gagal awal, datar, lalu naik tajam di akhir.</li>
    <li>Pola B (keausan, sekitar 2%): datar lalu naik tajam di zona aus.</li>
    <li>Pola C (naik bertahap, sekitar 5%): risiko merangkak naik tanpa lutut tajam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola A + B + C ≈ 11% item studi aviasi Nowlan & Heap [S2][S5].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek data umur pakai historis untuk memastikan adanya pengelompokan kerusakan di usia tertentu.</li>
    <li>Terapkan batas umur keras hanya bila kurva menunjukkan kenaikan risiko tegas.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: komponen ban berjalan berpola B (keausan) yang mengalami 8 dari 10 kegagalan di rentang 4.800–5.200 jam layak dijadwalkan ganti pada 4.500 jam (margin aman 300 jam sebelum zona lonjakan).</li>
    <li>Latihan: bila rata-rata umur komponen pola B adalah 6.000 jam dengan lonjakan tajam mulai 5.400 jam, tentukan interval ganti aman dengan margin 10%. (Jawaban: <code>5.400 &times; 0,90 = 4.860 jam</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Proporsi angka merujuk studi klasik aviasi 1978; wajib diverifikasi terhadap data pabrik masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan pembahasan pola acak pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh komponen mesin pabrik mengikuti pola bak mandi A [S5].</p>
  </details>
  <details>
  <summary><h3>C. Pola tanpa zona keausan: kurva D, E, dan F</h3></summary>
  <p><strong>Catatan:</strong> Membahas dominasi kegagalan acak dan kegagalan usia dini pada peralatan kompleks [S2][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa mayoritas aset industri tidak memiliki usia keausan yang bisa dijadwalkan [S2][S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola D (7%): risiko awal rendah, naik cepat, lalu mendatar sepanjang sisa umur.</li>
    <li>Pola E (14%): peluang gagal tetap konstan pada setiap usia (acak murni).</li>
    <li>Pola F (68%): risiko tinggi di awal kehidupan, lalu turun rendah dan datar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola D + E + F ≈ 89% item studi Nowlan & Heap [S2][S5].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah kerusakan terjadi merata di segala umur atau menumpuk pasca-servis.</li>
    <li>Arahkan strategi pada pemantauan kondisi dan kualitas pemasangan, bukan ganti terjadwal.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 50 pompa kimia berpola acak E, 10 pompa tetap rusak dalam 6 bulan pertama baik sebelum maupun sesudah overhaul tahunan (laju tetap 20%/6 bulan).</li>
    <li>Latihan: hitung perkiraan jumlah gangguan per tahun pada populasi 40 katup berpola E dengan laju gagal konstan 15%/tahun. (Jawaban: <code>40 &times; 0,15 = 6 gangguan/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus distribusi Weibull penuh untuk estimasi parameter statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti empiris utama penolak jadwal overhaul berlebih di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus memperpendek jadwal penggantian komponen elektronik ketika terjadi kegagalan acak.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme infant mortality akibat overhaul tak perlu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana membongkar mesin sehat justru menaikkan peluang kerusakan [S2][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sumber cacat buatan manusia yang masuk saat pembongkaran berkala [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel kotoran mudah masuk ke bantalan dan jalur oli saat mesin dibuka.</li>
    <li>Kesalahan torsi baut atau penyelarasan poros memicu kegagalan dini pasca-servis.</li>
    <li>Pekerjaan non-intrusif melindungi kestabilan mesin yang sudah mapan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Risiko tambahan pasca-intervensi = peluang rusak awal pola F akibat gangguan perakitan [S5].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tanya apakah manfaat pembongkaran lebih besar daripada risiko salah pasang.</li>
    <li>Wajibkan daftar periksa kebersihan dan uji pasca-perawatan sebelum start ulang.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: audit 25 pekerjaan bongkar pasang motor menunjukkan 7 gangguan baru terjadi dalam 48 jam pertama pasca-start (<em>infant mortality</em> sebesar <code>7 / 25 &times; 100% = 28,0%</code>).</li>
    <li>Latihan: jika 30 kali overhaul preventif justru memicu 6 kegagalan dini dalam minggu pertama, berapa persen tingkat <em>infant mortality</em>-nya? (Jawaban: <code>6 / 30 &times; 100% = 20,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik metrologi permukaan atau prosedur bongkar-pasang detail per merek.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan beralih dari TBM agresif menuju CBM di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan mutu suku cadang baru tanpa memeriksa kebersihan saat perakitan.</p>
  </details>
  <details>
  <summary><h3>E. Memadankan pola kegagalan ke strategi perawatan</h3></summary>
  <p><strong>Catatan:</strong> Membangun jembatan praktis antara kurva A–F dan opsi kebijakan perawatan [S2][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring strategi yang sah dan mencoret strategi keliru untuk tiap pola kegagalan [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola A/B cocok dengan TBM/penggantian terjadwal bila konsekuensi tinggi.</li>
    <li>Pola D/E/F lebih cocok dengan pemantauan kondisi atau RTF bila konsekuensi rendah.</li>
    <li>Perawatan proaktif memotong akar pola F lewat kualitas instalasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks cocok: Usia tegas → TBM/UBM; Acak bergejala → CBM/PdM; Murah & aman → RTF [S2][S5].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan pola dominan setiap komponen kritis berdasarkan bukti riwayat.</li>
    <li>Tolak usulan ganti berbasis kalender bila tidak ada bukti zona keausan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pengelompokan 40 mode kegagalan lini ekstrusi menghasilkan 5 mode terkait usia (12,5% — pola A–C) dan 35 mode tanpa zona keausan (87,5% — pola D–F).</li>
    <li>Latihan: bila terdapat 24 mode kegagalan dengan 3 mode berpola A–C, berapa persen yang tidak cocok memakai overhaul terjadwal? (Jawaban: <code>21 / 24 &times; 100% = 87,5%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan tugas rinci berdasar diagram keputusan RCM tetap berada di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan penyusunan maintenance policy matrix di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu kebijakan jadwal seragam untuk komponen mekanik aus dan kartu elektronik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Metrik Dasar Kinerja Perawatan dan Ketersediaan Aset</h2></summary>
<p><strong>Catatan:</strong> Menyusun indikator kuantitatif keandalan, keterrawatan, dan biaya agar evaluasi perpindahan strategi terukur jelas.</p>


  <details>
  <summary><h3>A. MTBF, MTTR, dan ketersediaan inheren</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dua metrik waktu inti serta gabungannya dalam persentase ketersediaan mesin [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MTBF, MTTR, dan Availability serta membandingkan pengaruh keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MTBF memotret jarak rata-rata antar-kegagalan pada aset terbaiki.</li>
    <li>MTTR memotret kecepatan pemulihan fungsi sejak gagal terdeteksi.</li>
    <li>Menaikkan MTBF atau memangkas MTTR sama-sama menaikkan ketersediaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MTBF = jam jalan / jumlah gagal; MTTR = jam henti perbaikan / jumlah gagal; A_i = MTBF / (MTBF + MTTR). Syarat domain: berlaku untuk aset yang memiliki <code>jumlah gagal &ge; 1</code> dalam periode evaluasi (jika belum pernah gagal, MTBF tidak dapat dihitung dengan pembagian langsung) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung total jam operasi bersih dan pisahkan dari jam libur terencana.</li>
    <li>Hitung A_i sebelum dan sesudah penerapan strategi baru pada aset yang sama.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: transisi strategi menaikkan MTBF dari 240 ke 600 jam dan menurunkan MTTR dari 6 ke 4 jam sehingga A_i melonjak dari 97,56% menjadi 99,34% [S4].</li>
    <li>Latihan: hitung A_i bila MTBF = 300 jam dan MTTR = 10 jam. (Jawaban: <code>300 / (300 + 10) &times; 100% = 96,77%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan ketersediaan inheren; waktu tunda logistik suku cadang penuh dibahas pada indikator MDT.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai untuk mengukur hasil studi kasus Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur jam istirahat akhir pekan ke dalam perhitungan waktu operasi MTBF.</p>
  </details>
  <details>
  <summary><h3>B. Rasio jam kerja reaktif terhadap terencana</h3></summary>
  <p><strong>Catatan:</strong> Memantau perubahan porsi pekerjaan darurat sebagai penanda kesehatan tata kelola pabrik [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase kerja terencana untuk melacak progres meninggalkan mode firefighting [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Organisasi reaktif kerap mencatat >60% jam kerja bersifat mendadak.</li>
    <li>Pekerjaan terencana umumnya berbiaya per jam jauh lebih rendah dan lebih aman.</li>
    <li>Target transisi bertahap jauh lebih realistis daripada lonjakan instan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>%Planned = jam kerja terjadwal / total jam kerja perawatan × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rekap tiket kerja bulanan berdasarkan status direncanakan vs darurat.</li>
    <li>Plot tren bulanan untuk melihat pergeseran dari korektif ke preventif/prediktif.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 1.000 jam teknisi bulan ini, 720 jam adalah perbaikan darurat sehingga %Planned baru 28,0%.</li>
    <li>Latihan: dari total kapasitas 1.000 jam teknisi/bulan, hitung jam kerja darurat maksimum agar pabrik mencapai %Planned &ge; 70%. (Jawaban: maksimum <code>1.000 &times; (1 - 0,70) = 300 jam/bulan</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengukur porsi waktu kerja; tidak menggantikan indikator kualitas eksekusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kompas utama pada studi kasus Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat pekerjaan darurat yang baru diberitahukan pagi hari sebagai pekerjaan terencana.</p>
  </details>
  <details>
  <summary><h3>C. Kepatuhan jadwal PM dan bahaya angka semu</h3></summary>
  <p><strong>Catatan:</strong> Menilai disiplin eksekusi jadwal tanpa tertipu oleh tugas PM yang tidak berguna [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca PM compliance berdampingan dengan tingkat kerusakan aktual [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PM compliance tinggi hanya membuktikan jadwal dikerjakan tepat waktu.</li>
    <li>Jika kerusakan tetap sering muncul, isi tugas PM kemungkinan salah sasaran.</li>
    <li>Kepatuhan harus disandingkan dengan tren kegagalan berulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PM Compliance = jumlah PM selesai tepat jendela / jumlah PM jatuh tempo × 100% [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung kepatuhan tiap kelompok aset setiap akhir bulan.</li>
    <li>Bandingkan tren PM compliance terhadap jumlah breakdown pada aset yang sama.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: 48 dari 50 jadwal PM bulan ini selesai tepat waktu sehingga <code>PM Compliance = 48 / 50 &times; 100% = 96,0%</code>; namun bila 12 gangguan darurat berulang tetap terjadi, skor 96% bersifat semu karena tugas PM tidak menyasar mode kegagalan dominan.</li>
    <li>Latihan: sebutkan 2 metrik pendamping untuk menguji keaslian skor <code>PM Compliance 95%</code> (misal dari 60 jadwal, 57 selesai tepat waktu) dan hitung jumlah tugas PM yang meleset. (Jawaban: <code>3 tugas meleset</code>; metrik pendamping: rasio temuan kerusakan per inspeksi PM dan tren jumlah <em>breakdown</em> berulang).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pelacakan kepatuhan otomatis dalam aplikasi berada di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan risiko over-maintenance pada Bab 5 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Merayakan PM compliance 100% dengan mencentang 'OK' tanpa memeriksa mutu pengerjaan [S4].</p>
  </details>
  <details>
  <summary><h3>D. Indikator biaya perawatan relatif</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi efisiensi anggaran perawatan secara adil lintas skala produksi [S3][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya perawatan per unit produksi dan terhadap nilai penggantian aset (RAV) [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memangkas anggaran perawatan tanpa menaikkan keandalan memicu biaya downtime berlipat.</li>
    <li>Biaya per ton atau per jam jalan memudahkan perbandingan antar-periode.</li>
    <li>Pisahkan biaya tenaga kerja internal, kontraktor, dan suku cadang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya Spesifik = total biaya perawatan / total output; %RAV = biaya tahunan / nilai aset baru × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kumpulkan total biaya perbaikan dan PM selama 12 bulan berjalan.</li>
    <li>Normalisasi terhadap perubahan volume produksi atau inflasi harga part.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: biaya perawatan naik 8% (Rp100 juta ke Rp108 juta) namun downtime turun hingga output melonjak 20% (1.000 ke 1.200 ton), sehingga biaya per ton turun dari Rp100 ribu/ton menjadi Rp90 ribu/ton (-10,0%).</li>
    <li>Latihan: jika anggaran pelumasan dipangkas Rp5 juta/bulan tetapi memicu henti tambahan senilai Rp25 juta/bulan pada lini berproduksi 500 ton, berapa perubahan biaya total per bulan dan per ton? (Jawaban: biaya total naik <code>Rp20 juta/bulan</code> atau <code>+Rp40 ribu/ton</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan akuntansi biaya manufaktur atau depresiasi fiskal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kasus bisnis transisi strategi pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka rupiah mentah tahun ini dan tahun lalu tanpa menormalisasi output produksi.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan strategi perawatan dengan OEE</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan perbaikan keandalan mesin terhadap komponen ketersediaan, kinerja, dan mutu lini [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan jalur pengaruh perubahan strategi perawatan terhadap nilai OEE secara ringkas [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Breakdown langsung memotong Availability lini produksi.</li>
    <li>Mesin aus memperlambat kecepatan (Performance) dan memicu produk cacat (Quality).</li>
    <li>Detail perhitungan Six Big Losses dikupas tuntas pada Buku 25.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OEE = Availability × Performance × Quality (persen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur porsi jam henti kerusakan terhadap waktu operasi terjadwal.</li>
    <li>Pantau perbaikan kecepatan siklus dan cacat setelah mesin terbebas dari getaran berlebih.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: lini ber-Availability 85%, Performance 90%, dan Quality 96% memperoleh OEE <code>0,85 &times; 0,90 &times; 0,96 = 73,44%</code>; menaikkan Availability ke 92% mengangkat OEE ke <code>79,49%</code>.</li>
    <li>Latihan: hitung OEE lini dengan Availability 90%, Performance 88%, dan Quality 95%, lalu jelaskan dampaknya bila dicapai lewat lembur Rp18 juta/bulan. (Jawaban: OEE <code>0,90 &times; 0,88 &times; 0,95 = 75,24%</code>; kenaikan OEE harus dibandingkan margin bersih produksi tambahan terhadap Rp18 juta lembur).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Rujukan ringkas saja; implementasi penuh OEE dimiliki Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan dampak lintas fungsi ke manajemen produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan tim perawatan atas penurunan OEE yang sebenarnya disebabkan kehabisan bahan baku.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Breakdown / Fail-to-Operate dan Run-to-Failure yang Sah</h2></summary>
<p><strong>Catatan:</strong> Membedakan mode reaktif tak terkendali dari keputusan run-to-failure (RTF) yang sah, aman, dan terdokumentasi sesuai EN 13306:2017 [S1].</p>


  <details>
  <summary><h3>A. Anatomi biaya breakdown tak terencana</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi selisih beban finansial antara perbaikan mendadak dan perbaikan terencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun taksiran konservatif total biaya satu kejadian kerusakan mendadak [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya langsung meliputi lembur, ekspedisi darurat, dan upah kontraktor tambahan.</li>
    <li>Biaya tersembunyi meliputi kehilangan produksi, bahan buangan, dan restart lini.</li>
    <li>Rasio biaya darurat kerap 3–5 kali lipat pekerjaan terencana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_bd = C_labor_darurat + C_ekspres + (t_henti × nilai_produksi_per_jam) + C_scrap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil sampel tiga kejadian kerusakan terbesar dalam 6 bulan terakhir.</li>
    <li>Jumlahkan seluruh komponen biaya terukur lalu bandingkan dengan skenario perbaikan terencana.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: henti darurat 4,5 jam pada lini bernilai Rp12 juta/jam ditambah lembur dan part Rp8 juta menghabiskan <code>(4,5 &times; 12) + 8 = Rp62 juta</code>, berbanding Rp15 juta bila dikerjakan saat jendela henti (rasio 4,13&times;).</li>
    <li>Latihan: hitung total <code>C_bd</code> dan rasio biaya terhadap pekerjaan terencana Rp1,5 juta untuk mesin bantu berbiaya henti Rp500 ribu/jam yang macet 4 jam dengan biaya part/lembur Rp1 juta. (Jawaban: <code>C_bd = (4 &times; 0,5) + 1 = Rp3,0 juta</code>; rasio <code>3,0 / 1,5 = 2,00&times;</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Angka kerugian bersifat ilustratif; gunakan data akuntansi biaya internal pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan urgensi memutus siklus reaktif pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat harga suku cadang dalam laporan kerusakan sambil melupakan nilai output yang hilang.</p>
  </details>
  <details>
  <summary><h3>B. Jebakan lingkaran setan pemadam kebakaran</h3></summary>
  <p><strong>Catatan:</strong> Mengurai pola organisasi yang terus terjebak dalam perbaikan darurat berulang [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi gejala budaya firefighting dan memutusnya lewat triase aset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja darurat memakan jam teknisi sehingga PM terpaksa dibatalkan.</li>
    <li>Pembatalan PM memicu gelombang kerusakan baru pekan berikutnya.</li>
    <li>Budaya apresiasi terhadap 'pahlawan perbaikan cepat' memperburuk masalah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio darurat tinggi (>50% jam kerja) → backlog membengkak → kegagalan berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bekukan sementara tugas PM tidak penting agar waktu tercurah ke tiga aset paling bermasalah.</li>
    <li>Lindungi sebagian jam teknisi khusus untuk pekerjaan pencegahan setiap minggu.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: konveyor pengepakan yang mengalami 1 kali putus sabuk saat lonjakan pesanan menimbulkan lembur 6 jam (Rp4,5 juta) plus denda keterlambatan pengiriman Rp10 juta (total <code>Rp14,5 juta</code>).</li>
    <li>Latihan: hitung kerugian tidak langsung akibat 1 gangguan mesin pengisi berdurasi 3 jam bila denda kontrak Rp2 juta/jam dan biaya lembur pemulihan 4 operator Rp75 ribu/jam. (Jawaban: <code>(3 &times; 2 juta) + (3 &times; 4 &times; 75 ribu) = Rp6,9 juta</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori psikologi organisasi secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latar belakang studi kasus stabilisasi pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah jumlah teknisi baru tanpa memperbaiki jadwal dan prioritas kerja [S4].</p>
  </details>
  <details>
  <summary><h3>C. Kriteria run-to-failure (RTF) yang sah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat objektif kapan membiarkan aset berjalan hingga rusak merupakan keputusan terbaik [S1][S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji suatu komponen terhadap syarat keselamatan, lingkungan, deteksi, dan ekonomi RTF [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan harus tampak jelas oleh operator (bukan fungsi tersembunyi).</li>
    <li>Tidak boleh menimbulkan cedera, pencemaran, atau kerusakan merambat mahal.</li>
    <li>Total biaya perbaikan pasca-rusak lebih murah dari biaya pencegahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RTF Sah = Aman(K3=0) ∧ Ramah(Lingkungan=0) ∧ Terlihat ∧ C_fix < C_prevent [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lalui empat gerbang pertanyaan satu per satu untuk setiap kandidat komponen.</li>
    <li>Jika satu saja syarat gagal (terutama K3), gugurkan opsi RTF seketika.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: lampu indikator panel bernilai <code>C_fix = Rp250 ribu</code> per ganti pasca-mati, sedangkan inspeksi pencegahan rutin 4 kali/tahun memakan <code>C_prevent = Rp1,2 juta/tahun</code> (rasio <code>0,21&times;</code>; layak RTF bila syarat K3 dan lingkungan aman). Sebaliknya, katup pengaman boiler tetap dilarang RTF karena melanggar syarat K3.</li>
    <li>Latihan: uji kelayakan ekonomi untuk motor exhaust kecil non-kritis dengan <code>C_fix = Rp900 ribu</code> (rata-rata 1 kali gagal/tahun) dibanding biaya PM tahunan <code>C_prevent = Rp1,5 juta/tahun</code>. (Jawaban: <code>C_fix &lt; C_prevent</code>, hemat <code>Rp600 ribu/tahun</code>, sehingga memenuhi syarat ekonomi RTF selama K3 dan stok cadangan aman).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Persetujuan akhir tetap mengikuti regulasi keselamatan setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pengisian kolom RTF pada maintenance policy matrix di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan RTF pada alarm darurat atau komponen yang kerusakannya tidak disadari operator [S5].</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi RTF terencana versus kelalaian</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keputusan sadar tertulis dari sikap acuh tak acuh terhadap mesin [S1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat catatan keputusan RTF yang dapat dipertanggungjawabkan saat audit pabrik [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RTF resmi mencantumkan ID aset, alasan teknis, tanggal evaluasi, dan tanda tangan persetujuan.</li>
    <li>Penandaan tertulis mencegah kebingungan saat terjadi pergantian manajer.</li>
    <li>Setiap perubahan beban produksi memicu tinjauan ulang label RTF.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dokumen RTF memuat: Aset, Mode Gagal, Bukti Aman, Rencana Suku Cadang, Pengesah [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cantumkan alasan singkat mengapa pencegahan tidak bernilai tambah.</li>
    <li>Tinjau ulang daftar aset RTF setahun sekali bersama perwakilan produksi dan K3.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pabrik memiliki 18 aset yang gagal tanpa jadwal; 14 aset tercantum pada formulir RTF sah (bertanda tangan K3 dan produksi, dengan <code>C_fix = Rp400 ribu &lt; C_prevent = Rp1,2 juta/tahun</code>), sedangkan 4 aset sisanya tanpa dokumen tergolong kelalaian perawatan (kepatuhan dokumentasi <code>14 / 18 &times; 100% = 77,8%</code>).</li>
    <li>Latihan: bila dari 20 aset berstatus <em>run-to-failure</em> di lini utilitas, 5 unit belum memiliki persetujuan tertulis pemilik proses dan analisis biaya, berapa persen yang benar-benar sah sebagai RTF terencana? (Jawaban: <code>15 / 20 &times; 100% = 75,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Format formulir dapat disesuaikan standar mutu internal.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke audit kepatuhan kebijakan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim strategi RTF secara lisan baru setelah mesin telanjur rusak tanpa analisis awal.</p>
  </details>
  <details>
  <summary><h3>E. Kesiapan suku cadang bagi aset RTF</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kegagalan komponen RTF dapat dipulihkan cepat tanpa memicu henti lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah stok minimum dan penempatan lokal komponen RTF [S6].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aset RTF mengandalkan kecepatan ganti, bukan kecepatan cegah.</li>
    <li>Ketersediaan barang habis pakai dan alat bantu langsung di dekat mesin memangkas MTTR.</li>
    <li>Komponen ber-lead-time panjang tetap berisiko tinggi bila stok nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu pemulihan RTF = waktu deteksi + waktu ambil part + waktu tukar + waktu uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cocokkan lead time pemasok terhadap toleransi waktu tunggu proses.</li>
    <li>Simpan minimal satu set cadangan bagi unit murah yang paling sering putus.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk pompa transfer kecil 3 kW, skenario tanpa stok lokal menghasilkan waktu pemulihan <code>5 + 2.800 + 30 + 15 = 2.850 menit</code> (&asymp; 47,5 jam, didominasi tunggu pengiriman 2 hari). Skenario stok lokal siap pasang memangkasnya menjadi <code>5 + 5 + 25 + 10 = 45 menit</code> (hemat 2.805 menit atau 98,4%).</li>
    <li>Latihan: hitung selisih waktu pemulihan motor fan 1,5 kW jika waktu deteksi 10 menit, ambil suku cadang lokal 5 menit (vs pesan luar kota 1.440 menit), tukar 20 menit, dan uji 10 menit. (Jawaban: 45 menit vs 1.480 menit; selisih 1.435 menit atau 23,9 jam).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Optimasi stok EOQ gudang lengkap berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menurunkan MTTR pada aset RTF sebagaimana dibahas di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutuskan RTF tanpa memeriksa apakah suku cadang pengganti membutuhkan waktu impor 8 minggu.</p>
  </details>
  <details>
  <summary><h3>F. Contoh nyata peralatan yang ideal untuk RTF</h3></summary>
  <p><strong>Catatan:</strong> Memberikan ilustrasi konkret penerapan RTF sehat di berbagai industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meniru logika pemilihan RTF untuk menyeimbangkan alokasi anggaran pabrik [S1][S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peralatan berlebih/redundan penuh dengan dampak kecil saat satu unit mati.</li>
    <li>Barang murah sekali pakai yang mudah diganti dalam hitungan menit.</li>
    <li>Suku cadang yang kegagalannya mustahil diprediksi dan tidak mengancam K3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kandidat RTF klasik: murah, modular, non-kritis, mudah terlihat saat gagal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Saring seluruh daftar aset kelas C dari analisis kekritisan Bab 10.</li>
    <li>Pilih RTF sebagai strategi bawaan selama seluruh gerbang aman terpenuhi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 15 aset kelas C di area bengkel bantu, 12 unit (lampu penerangan, kipas meja, indikator panel non-kritis) memenuhi syarat RTF sah (<code>12 / 15 &times; 100% = 80,0%</code>), sedangkan 3 unit sisanya (terkait keselamatan) wajib tetap masuk inspeksi terjadwal.</li>
    <li>Latihan: hitung persentase aset kelas C yang layak RTF jika 18 dari 24 unit lulus syarat K3, lingkungan, stok lokal, dan rasio <code>C_fix &lt; C_prevent</code>. (Jawaban: <code>18 / 24 &times; 100% = 75,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tetap wajib dievaluasi ulang bila fungsi alat dinaikkan menjadi jalur kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding ekonomi bagi TBM di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan puluhan jam inspeksi mingguan pada aset murahan berisiko nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Perawatan Preventif Berbasis Waktu dan Penggunaan</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mekanisme predetermined maintenance (TBM/UBM) menurut EN 13306:2017 [S1] beserta batas keefektifannya.</p>


  <details>
  <summary><h3>A. Pemicu kalender versus jam operasi atau siklus</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan cara kerja jadwal tetap tanpa melihat kondisi aktual aset [S1][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pemicu terbaik antara waktu kalender, jam jalan, atau jumlah siklus kerja [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalender cocok untuk penuaan bahan akibat cuaca atau regulasi uji tahunan.</li>
    <li>Jam operasi/siklus lebih akurat bagi keausan gesek yang mengikuti beban.</li>
    <li>Keduanya tetap tergolong predetermined maintenance [S1].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval tetap T_fixed (hari/bulan) atau U_fixed (jam jalan/siklus produksi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah degradasi terus berjalan saat mesin mati (pilih kalender) atau hanya saat berputar (pilih jam).</li>
    <li>Pastikan pencatat jam atau siklus bekerja andal sebelum menggunakannya sebagai pemicu.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: program PM penggantian filter udara setiap 30 hari pada 12 kompresor membutuhkan <code>12 &times; 12 &times; 0,5 = 72 jam teknisi/tahun</code>.</li>
    <li>Latihan: hitung beban jam tahunan jika 8 unit pompa menjalani pemeriksaan mingguan berdurasi 15 menit (0,25 jam) selama 52 minggu. (Jawaban: <code>8 &times; 52 &times; 0,25 = 104 jam/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan otomatis counter di sistem TI masuk Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman batas TBM terhadap CBM di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap membaca hour-meter mesin otomatis menjadikan jadwal tersebut CBM [S1].</p>
  </details>
  <details>
  <summary><h3>B. Ragam tugas PM rutin yang bernilai tambah</h3></summary>
  <p><strong>Catatan:</strong> Memilah aktivitas preventif yang benar-benar memperlambat laju kerusakan [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci deskripsi tugas PM yang terukur dan dapat diperiksa hasilnya [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari kalimat kabur seperti 'periksa mesin'; tulis tindakan spesifik terukur.</li>
    <li>Tugas inti mencakup pembersihan, pelumasan tepat takaran, pengencangan, dan penggantian aus.</li>
    <li>Setiap tugas wajib menyatakan metode, alat ukur, dan kriteria terima.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format tugas baku: Kata kerja + Objek + Parameter/Alat + Kriteria Lulus [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ubah seluruh kata 'cek' menjadi instruksi pengukuran atau pemeriksaan fisik jelas.</li>
    <li>Tautkan setiap item checksheet ke mode kegagalan tertentu.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: jika 30 menit pekerjaan inspeksi rutin tertunda lebih dari 10% dari interval 30 hari (batas toleransi &plusmn;3 hari), tugas dianggap tidak patuh jadwal.</li>
    <li>Latihan: tentukan rentang hari pelaksanaan yang sah untuk jadwal PM 90 hari dengan toleransi &plusmn;10%. (Jawaban: hari ke-<code>81</code> hingga hari ke-<code>99</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun buku manual perawatan khusus satu merek mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kualitas pencatatan data di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat lembar periksa PM terlalu panjang berisi hal tak penting sehingga teknisi jenuh dan asal centang [S4].</p>
  </details>
  <details>
  <summary><h3>C. Penentuan interval PM berbasis riwayat keausan</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan jarak antar-jadwal agar ekonomis dan tetap mencegah kerusakan [S2][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah interval PM saat ini terlalu rapat atau terlalu longgar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interval terlalu rapat membuang jam kerja dan suku cadang yang masih layak.</li>
    <li>Interval terlalu longgar membiarkan kerusakan muncul sebelum jadwal tiba.</li>
    <li>Data riwayat beberapa kali servis jauh lebih tajam dari sekadar menebak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio temuan = jumlah PM yang menemukan keausan nyata / total PM dilaksanakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat kondisi komponen yang dilepas (masih tebal, mulai aus, atau hampir patah).</li>
    <li>Bila selalu seperti baru, perpanjang interval bertahap sebesar 15%–25% sambil diawasi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sebuah motor pengaduk berjalan 16 jam/hari selama 25 hari/bulan (<code>400 jam/bulan</code>). Batas pelumasan 2.000 jam tercapai setiap <code>2.000 / 400 = 5 bulan</code>, bukan selalu 6 bulan kalender.</li>
    <li>Latihan: hitung interval kalender efektif penggantian filter oli pada mesin berbatas 1.500 jam bila mesin beroperasi 10 jam/hari, 25 hari/bulan. (Jawaban: <code>1.500 / 250 = 6 bulan</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Optimasi statistik Weibull tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemangkasan jadwal PM optimization di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci interval kalender pabrikan seumur hidup meski kondisi beban pabrik jauh lebih ringan [S4].</p>
  </details>
  <details>
  <summary><h3>D. Integrasi jadwal PM ke jendela henti produksi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rencana tim perawatan dengan target keluaran lantai pabrik [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan jadwal penghentian terencana dengan pergantian produk atau akhir pekan [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aset dikendalikan produksi sehingga jadwal sepihak pasti sering gagal.</li>
    <li>Pengelompokan tugas pada satu jendela henti memangkas waktu start-stop.</li>
    <li>Kesepakatan jadwal dikunci minimal satu minggu sebelumnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PM Window = slot waktu bebas produksi yang disetujui bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kumpulkan kalender pergantian produk dan libur dari bagian PPIC.</li>
    <li>Susun paket tugas per lini untuk dikerjakan serentak saat mesin berhenti.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: tugas pelumasan 20 titik yang dipersingkat menjadi 15 menit dari standar 45 menit menunjukkan potensi pelewatannya 66,7% prosedur kerja.</li>
    <li>Latihan: dari 60 perintah PM bulan ini, 48 diselesaikan sesuai prosedur lengkap dan 12 ditutup tanpa catatan pengukuran. Hitung rasio kualitas penutupan PM. (Jawaban: <code>48 / 60 &times; 100% = 80,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Manajemen kapasitas tenaga kerja harian CMMS dibahas pada Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci sukses menurunkan tingkat backlog pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerbitkan jadwal PM besar pada hari puncak pengiriman tanpa berdiskusi dengan produksi [S4].</p>
  </details>
  <details>
  <summary><h3>E. Gejala over-maintenance dan batas TBM</h3></summary>
  <p><strong>Catatan:</strong> Mengenali saat jadwal tetap berhenti memberi nilai tambah [S2][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji empat pertanyaan untuk memutus apakah tugas TBM layak dipertahankan atau dihapus [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Overhaul yang dilakukan terlalu sering meningkatkan biaya part dan risiko gangguan dini pasca-bongkar (mekanisme <em>infant mortality</em> pola F dirujuk ke <strong>Bab 2D</strong> [S2]).</li>
    <li>Jadwal TBM hanya dipertahankan bila mode kegagalan benar-benar menunjukkan pola keausan berbasis usia [S2].</li>
    <li>Pengambilan keputusan hapus/ubah tugas mengikuti protokol tunggal pada <strong>Bab 18C</strong> [S6].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria hapus/alih: tak ada zona aus ∧ tidak pernah mendeteksi masalah → alihkan ke CBM/RTF [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung ulang beban jam PM tahunan dibandingkan tingkat kegagalan aktual setelah pemangkasan.</li>
    <li>Rujuk protokol <strong>uji empat pertanyaan</strong> yang dikunci pada <strong>Bab 18C</strong> sebelum menghapus atau memperpanjang interval tugas TBM tanpa mengulang daftar pertanyaannya di sini [S1][S6].</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memangkas 4 tugas bongkar motor berlebih (masing-masing 6 jam, 2 kali/tahun) membebaskan <code>4 &times; 6 &times; 2 = 48 jam kerja/tahun</code> untuk inspeksi berbasis kondisi.</li>
    <li>Latihan: hitung jam kerja yang dibebaskan bila 10 inspeksi visual duplikat (0,5 jam/minggu) dihapus selama 50 minggu kerja. (Jawaban: <code>10 &times; 0,5 &times; 50 = 250 jam/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Keputusan akhir penghapusan wajib melibatkan persetujuan keselamatan dan rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi konsep berbasis kondisi di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah jadwal PM baru tiap kali ada masalah tanpa pernah mengevaluasi dan menghapus PM lama [S4].</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Perawatan Berbasis Kondisi (CBM) dan Ambang Batas</h2></summary>
<p><strong>Catatan:</strong> Mengulas perawatan preventif yang dipicu pembacaan kondisi fisik aktual sesuai EN 13306:2017 [S1] dan ISO 17359:2018 [S3].</p>


  <details>
  <summary><h3>A. Prinsip pemicu kondisi saat ini tanpa peramalan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan CBM dari peramalan tren prediktif [S1][S6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja tindakan berbasis ambang batas terukur pada peralatan pabrik [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tindakan perbaikan hanya dilakukan saat indikator fisik menunjukkan gejala penurunan.</li>
    <li>Tidak mewajibkan sensor otomatis; inspeksi berkala dengan alat genggam pun termasuk CBM.</li>
    <li>Menghindari pembongkaran mesin sehat sekaligus mencegah gagal mendadak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemicu CBM: nilai ukur X(t) melampaui ambang batas X_limit → buat perintah kerja [S1][S6].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih parameter fisik paling peka terhadap mode kegagalan utama.</li>
    <li>Bandingkan pembacaan aktual terhadap batas alarm pabrikan atau standar.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: filter hidrolik memiliki batas selisih tekanan <code>X_limit = 1,5 bar</code>. Saat pembacaan <code>X(t) = 1,8 bar</code> (<code>1,8 &gt; 1,5 bar</code>), CBM langsung memicu <em>work order</em> penggantian filter tanpa memproyeksikan tren ke minggu depan.</li>
    <li>Latihan: jika batas kebisingan bantalan adalah 78 dB dan hasil ukur saat ini 81 dB, apakah perintah kerja CBM terpicu dan berapa selisih kelebihannya? (Jawaban: ya, terpicu karena <code>81 &gt; 78 dB</code> dengan kelebihan <code>+3 dB</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Definisi strategis tingkat atas; perancangan sirkuit instrumentasi tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembedaan terhadap tren PdM di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap CBM pasti berarti memasang sistem sensor IoT mahal di semua mesin [S3].</p>
  </details>
  <details>
  <summary><h3>B. Konsep interval P-F sebagai dasar frekuensi inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jarak waktu sejak kerusakan mulai terdeteksi hingga gagal fungsional [S2][S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi inspeksi aman berdasarkan perkiraan interval P-F [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik P adalah momen pertama gejala fisik dapat dideteksi.</li>
    <li>Titik F adalah momen aset tidak lagi sanggup memenuhi fungsi minimal.</li>
    <li>Jarak inspeksi lazimnya ditetapkan maksimal setengah dari interval P-F.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval inspeksi aman Δt_insp ≤ 0,5 × (T_F − T_P) = 0,5 × PF_interval.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Taksir berapa lama biasanya gejala awal bertahan sebelum mesin benar-benar berhenti.</li>
    <li>Tetapkan jadwal patroli CBM minimal dua kali di dalam jendela waktu tersebut.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bantalan memiliki interval P-F 6 minggu; agar minimal ada dua kesempatan deteksi sebelum gagal fungsional, interval inspeksi CBM ditetapkan maksimum <code>6 / 2 = 3 minggu</code> (aturan umum P-F/2 atau P-F/3 &rarr; 2 minggu).</li>
    <li>Latihan: hitung interval inspeksi CBM maksimum berdasarkan aturan P-F/2 dan P-F/3 untuk mode kegagalan dengan P-F 30 hari. (Jawaban: P-F/2 = <code>15 hari</code>; P-F/3 = <code>10 hari</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Nilai P-F sangat bergantung jenis mesin dan metode deteksi yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan teknologi deteksi di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan jadwal inspeksi kuartalan untuk kerusakan yang berkembang habis dalam 3 hari.</p>
  </details>
  <details>
  <summary><h3>C. Penetapan ambang peringatan dan ambang bahaya</h3></summary>
  <p><strong>Catatan:</strong> Merancang tangga respons berjenjang agar teknisi punya waktu menyiapkan suku cadang [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas hijau, kuning (warning), dan merah (alarm) lengkap dengan tindakan masing-masing [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona hijau berarti operasi normal tanpa tindakan khusus.</li>
    <li>Zona kuning memicu investigasi, penambahan frekuensi pantau, dan pesan part.</li>
    <li>Zona merah memicu penghentian terencana secepat mungkin demi keamanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bertingkat: Normal < Warning (tindak lanjut) < Alarm (tindakan cepat) < Trip (aman).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil batas acuan awal dari buku manual mesin atau standar industri terkait.</li>
    <li>Kalibrasi ulang ambang seiring terkumpulnya riwayat operasi aktual.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: ambang getaran normal ditetapkan &le; 2,8 mm/s RMS, peringatan 2,8–4,5 mm/s RMS, dan bahaya &gt; 4,5 mm/s RMS. Bila suhu normal bantalan 55 &deg;C dan batas bahaya 85 &deg;C, ambang peringatan pada 70% kenaikan adalah <code>55 + 0,70 &times; (85 - 55) = 76 &deg;C</code>.</li>
    <li>Latihan: hitung ambang peringatan tekanan oli jika kondisi normal 4,0 bar, batas bahaya bawah 2,0 bar, dan ambang peringatan ditetapkan pada 60% penurunan menuju batas bahaya. (Jawaban: <code>4,0 - 0,60 &times; (4,0 - 2,0) = 2,8 bar</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan manual pengaturan nilai trip relay proteksi listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keputusan penghentian terkendali di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang alarm tanpa menuliskan tindakan jelas yang wajib dilakukan operator saat alarm menyala.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi operator dan perawatan otonom dasar</h3></summary>
  <p><strong>Catatan:</strong> Melibatkan pengamatan harian operator sebagai penyaring gejala awal termurah [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang daftar cek pancaindra ringkas yang mudah dikerjakan saat awal shift [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator paling akrab dengan bunyi, getaran, suhu, dan bau normal mesinnya.</li>
    <li>Fokus pada tanda kasat mata: bocor, baut kendor, jarum meter merah, debu tebal.</li>
    <li>Temuan operator harus cepat direspons agar semangat pelaporan tidak padam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CIL (Clean, Inspect, Lubricate) dasar oleh operator terlatih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Batasi lembar cek operator menjadi 5–8 butir visual yang tuntas di bawah 5 menit.</li>
    <li>Sediakan jalur pelaporan sederhana bila ditemukan kondisi tidak normal.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: operator yang memeriksa kebocoran oli, baut kendor, dan suara abnormal dalam 10 menit per shift (2 shift/hari) menghasilkan 14 deteksi awal per minggu tanpa perlu teknisi spesialis.</li>
    <li>Latihan: jika 10 operator melakukan inspeksi dasar 5 menit/hari selama 25 hari kerja, berapa total jam inspeksi dini yang tercipta per bulan? (Jawaban: <code>10 &times; (5/60) &times; 25 = 20,8 jam/bulan</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan penuh pilar Autonomous Maintenance TPM.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya umpan deteksi dini bagi tim CBM dan PdM.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh pemeriksaan mesin semata-mata tugas teknisi pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>E. Prasyarat pencatatan angka untuk disiplin CBM</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pentingnya menyimpan nilai ukur nyata, bukan sekadar tanda centang lulus [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah formulir pemeriksaan biner (OK/Tidak) menjadi log data kuantitatif siap analisis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda centang 'OK' menyembunyikan perubahan perlahan dari 45 °C menjadi 74 °C.</li>
    <li>Catat angka di samping mesin, bukan diingat-ingat saat kembali ke kantor.</li>
    <li>Data angka berkelanjutan menjadi modal awal transisi ke perawatan prediktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data deret waktu {(t_1, x_1), (t_2, x_2), ..., (t_n, x_n)} per titik ukur aset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rancang kolom <em>logbook</em> deret waktu memuat tanggal, kode aset, parameter terukur, satuan SI, batas peringatan/bahaya, serta ID alat ukur.</li>
    <li>Gunakan struktur numerik agar tren degradasi terbaca langsung; metode audit validitas data (salin-tempel dan kalibrasi) dibahas terpisah pada <strong>Bab 18D</strong> [S3][S4].</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pencatatan suhu motor deret waktu (62, 65, 69, 74 &deg;C dalam 4 minggu) memperlihatkan kenaikan rata-rata <code>(74 - 62) / 3 = +4,0 &deg;C/minggu</code>, jauh lebih informatif daripada empat tanda centang &ldquo;OK&rdquo;.</li>
    <li>Latihan: dari pembacaan arus motor 18,0 A; 19,2 A; dan 21,0 A selama 3 bulan berurutan, hitung rata-rata laju kenaikan arus per bulan. (Jawaban: <code>(21,0 - 18,0) / 2 = +1,5 A/bulan</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan basis data time-series industri bukan fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari CBM menuju PdM di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat angka pembacaan tanpa satuan SI atau mencampur data kondisi mesin saat berhenti (<em>idle</em>) dengan kondisi beban penuh dalam satu kolom grafik tren [S3].</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Perawatan Prediktif (PdM) dan Peramalan Sisa Umur</h2></summary>
<p><strong>Catatan:</strong> Menguraikan peran analisis tren dan estimasi sisa umur pakai (RUL) menurut EN 13306:2017 [S1] dan ISO 17359:2018 [S3].</p>


  <details>
  <summary><h3>A. Garis pembeda CBM dan PdM menurut EN 13306</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan nilai tambah peramalan tanggal kegagalan dibanding sekadar peringatan ambang [S1][S6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keluaran CBM (status kondisi) dari keluaran PdM (estimasi waktu aksi) [S1][S6].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PdM adalah cabang CBM yang memanfaatkan tren berulang untuk meramal kegagalan.</li>
    <li>Tujuan utamanya memberi kepastian waktu bagi produksi dan pengadaan part.</li>
    <li>Membutuhkan minimal tiga atau lebih titik ukur yang konsisten pada beban setara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PdM = CBM + Proyeksi tren menuju batas gagal → estimasi RUL (Remaining Useful Life) [S1][S6].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan apakah hasil analisis hanya berbunyi 'suhu tinggi' atau sudah berbunyi 'diperkirakan batas tercapai 3 minggu lagi'.</li>
    <li>Pastikan kondisi beban dan kecepatan saat pengukuran relatif seragam agar tren valid.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: CBM memicu kerja saat nilai getaran melewati 4,5 mm/s (reaktif terhadap ambang), sedangkan PdM memperkirakan titik 7,0 mm/s tercapai dalam 4 minggu ke depan dari tren saat ini 5,0 mm/s (<code>+0,5 mm/s/minggu</code>).</li>
    <li>Latihan: hitung sisa waktu ke batas 100 &deg;C bila suhu saat ini 82 &deg;C dan laju kenaikan tren 3 &deg;C/minggu. (Jawaban: <code>(100 - 82) / 3 = 6 minggu</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma machine learning deret waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan fondasi pencatatan angka dari Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap inspeksi ber-alat ukur sebagai perawatan prediktif tanpa adanya analisis tren [S1].</p>
  </details>
  <details>
  <summary><h3>B. Peta teknologi deteksi prediktif tingkat strategi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan peran masing-masing metode pemantauan kondisi tanpa masuk fisika sinyal [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi teknologi pemantauan yang sesuai untuk aset mekanik, listrik, dan fluida.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Getaran cocok untuk ketidakseimbangan, misalignment, dan kerusakan bantalan mesin berputar.</li>
    <li>Termografi peka pada sambungan listrik panas, isolasi aus, dan gesekan berlebih.</li>
    <li>Analisis oli melacak keausan logam, kontaminasi air, dan penurunan viskositas.</li>
    <li>Ultrasonik membantu mendeteksi kebocoran udara tekan serta pelumasan bantalan kering.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan teknologi = f(mode kegagalan dominan, akses fisik, tingkat kekritisan aset) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pasangkan daftar mode kegagalan kritis pabrik dengan teknologi paling peka.</li>
    <li>Gunakan lebih dari satu metode untuk aset sangat vital guna memperkecil salah diagnosa.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: peringatan dini yang memberi lead time 21 hari memungkinkan pengadaan suku cadang Rp4 juta tanpa biaya pengiriman kilat Rp1,5 juta (hemat 27,3% biaya part).</li>
    <li>Latihan: jika lead time pengadaan normal adalah 14 hari, berapa hari minimal sebelumnya prediksi PdM harus muncul agar pengadaan tidak kena denda ekspres? (Jawaban: minimal <code>14 hari + margin kerja</code>, misal 18–21 hari).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Analisis spektrum FFT, envelope, dan standar ISO getaran teknis berada di rumpun Condition Monitoring.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar seleksi biaya-manfaat program PdM pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli alat getaran canggih untuk mendeteksi masalah panel listrik yang seharusnya memakai termografi.</p>
  </details>
  <details>
  <summary><h3>C. Audit aset dan kelayakan biaya PdM (ISO 17359)</h3></summary>
  <p><strong>Catatan:</strong> Menyaring mesin mana yang layak masuk program pemantauan prediktif agar investasi tepat guna [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan skrining biaya-manfaat sebelum menerapkan PdM di seluruh pabrik [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO 17359:2018 menekankan audit aset dan analisis biaya-manfaat di awal program [S3].</li>
    <li>Aset murah ber-backup ganda jarang layak dipantau sensor kontinu mahal.</li>
    <li>Utamakan pemantauan rutin portabel sebelum berinvestasi pada sistem daring tetap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelayakan PdM = (pengurangan risiko henti + hemat part) > biaya alat + biaya analisis tahunan [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Urutkan aset dari kelas kekritisan tertinggi (Tier A).</li>
    <li>Pilih metode paling murah yang tetap mampu menangkap gejala sebelum titik F.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: 18 peringatan PdM benar (true positive) dari total 20 alarm menghasilkan presisi deteksi <code>18 / 20 &times; 100% = 90,0%</code> (2 alarm palsu atau 10,0%).</li>
    <li>Latihan: hitung presisi sistem alarm bila dalam setahun terdapat 15 alarm benar dan 5 alarm palsu. (Jawaban: <code>15 / 20 &times; 100% = 75,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Detail penganggaran perangkat keras TI tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan analisis kekritisan aset pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor mahal merata ke seluruh pabrik tanpa membedakan mesin kritis dan mesin bantu [S3].</p>
  </details>
  <details>
  <summary><h3>D. Logika ekstrapolasi tren dan sisa umur pakai (RUL)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara kerja perkiraan waktu intervensi dari laju degradasi terukur [S3][S6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan ketidakpastian estimasi RUL dalam perencanaan kerja nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju degradasi sering melambat di awal lalu melaju cepat mendekati gagal.</li>
    <li>RUL bukan tanggal pasti tunggal, melainkan jendela perkiraan yang terus diperbarui.</li>
    <li>Semakin dekat ke batas bahaya, interval pengukuran perlu dirapatkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RUL &approx; (X_limit &minus; X_now) / (dX/dt) untuk pendekatan laju linear konservatif. Syarat domain: hanya valid bila laju degradasi <code>dX/dt &gt; 0</code> dan posisi saat ini <code>X_now &lt; X_limit</code> (untuk parameter yang meningkat menuju batas atas) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung laju kenaikan rata-rata antar-pengukuran terbaru pada kondisi operasi serupa.</li>
    <li>Gunakan faktor aman konservatif agar perbaikan dijadwalkan sebelum batas benar-benar tercapai.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: jika nilai keausan meningkat stabil 0,4 unit/minggu dari posisi 6,0 menuju batas 10,0, sisa umur linear <code>RUL = (10,0 - 6,0) / 0,4 = 10 minggu</code>; jadwalkan tindakan di minggu ke-6 hingga ke-8.</li>
    <li>Latihan: hitung RUL bila getaran RMS saat ini 5,2 mm/s, batas bahaya 7,0 mm/s, dan laju kenaikan 0,3 mm/s per minggu. (Jawaban: <code>(7,0 - 5,2) / 0,3 = 6 minggu</code>; laju bantalan jarang linear karena percepatan kelelahan di akhir fase P-F).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan intuitif rekayasa; tidak membahas pemodelan prognostik jaringan saraf.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada studi kasus Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda perbaikan tepat hingga hari terakhir proyeksi RUL padahal ada ketidakpastian laju aus.</p>
  </details>
  <details>
  <summary><h3>E. Menghubungkan laporan PdM ke perintah kerja nyata</h3></summary>
  <p><strong>Catatan:</strong> Memastikan temuan prediktif tidak berhenti sebagai file presentasi tanpa eksekusi [S4][S6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun alur singkat dari peringatan tren menuju kesiapan part dan jadwal shutdown [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Program PdM gagal bila tim perencanaan lambat menindaklanjuti laporan.</li>
    <li>Setiap temuan kuning/merah wajib diubah menjadi perintah kerja resmi dengan target tanggal.</li>
    <li>Umpan balik pasca-perbaikan (kondisi aktual part bekas) menyempurnakan akurasi diagnosa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur tertutup: Ukur → Analisa tren → Rekomendasi → Work Order → Validasi pasca-ganti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan pertemuan singkat tinjauan temuan prediktif bersama planner setiap dua minggu.</li>
    <li>Periksa ulang hasil ukur pasca-perbaikan untuk memastikan masalah benar-benar hilang.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pemasangan sensor nirkabel pada 5 motor Tier A seharga Rp30 juta berhasil mencegah 1 kali henti tak terencana Rp45 juta dalam 10 bulan pertama (rasio manfaat-biaya 1,50&times;).</li>
    <li>Latihan: hitung rasio manfaat-biaya tahun pertama bila investasi sensor Rp50 juta menghasilkan pencegahan gangguan Rp75 juta. (Jawaban: <code>75 / 50 = 1,50&times;</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Integrasi otomatis ke modul work order CMMS berada di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan keberhasilan ekonomi program pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus membayar kontrak jasa prediktif namun tidak pernah menyediakan jendela henti untuk menindaklanjuti temuannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Perawatan Proaktif dan Eliminasi Akar Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Menggeser tujuan perawatan dari sekadar menangkap kerusakan lebih awal menjadi menghapus kondisi pemicunya [S2][S5].</p>


  <details>
  <summary><h3>A. Tujuan proaktif: mencegah lahirnya gejala kerusakan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan posisi perawatan proaktif terhadap prediktif [S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tindakan mendeteksi titik P dari tindakan menghilangkan penyebab munculnya P [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PdM tetap menerima bahwa mesin sedang rusak namun memperingatkan lebih awal.</li>
    <li>Proaktif menargetkan akar pemicu seperti kontaminasi, ketidakseimbangan, dan salah operasi.</li>
    <li>Memperpanjang umur aset berkali-kali lipat dibanding sekadar ganti part tepat waktu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PdM mengelola fase P→F; Proaktif menunda atau menghilangkan munculnya titik P.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih mode kerusakan yang terus berulang meskipun sudah ditangani PdM.</li>
    <li>Cari variabel lingkungan atau praktik kerja yang menyebabkan kerusakan itu terus lahir.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: motor pompa mengalami 4 kali gagal bantalan dalam 12 bulan akibat salah-sejajar (misalignment); menghilangkan akar masalahnya menurunkan frekuensi menjadi 0 kali/tahun (hemat 4 &times; 5 jam = 20 jam henti/tahun).</li>
    <li>Latihan: bila biaya perbaikan satu gangguan berulang Rp3,5 juta dan terjadi 3 kali/tahun, berapa batas maksimum biaya modifikasi proaktif satu kali agar balik modal dalam 1 tahun? (Jawaban: <code>3 &times; Rp3,5 juta = Rp10,5 juta</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep strategi; metode statistik eksperimen lanjutan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak spektrum strategi pada Bab 9 dan studi kasus Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Puas hanya karena tim PdM jago menebak kerusakan tiap 6 bulan tanpa pernah memperbaiki penyebabnya.</p>
  </details>
  <details>
  <summary><h3>B. Pengendalian kontaminasi dan presisi perakitan</h3></summary>
  <p><strong>Catatan:</strong> Menekan kegagalan usia dini pola F melalui disiplin kebersihan dan penyetelan [S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan standar kerja presisi sederhana guna menghapus cacat lahir mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partikel kotoran mikro dan kelembapan memicu keausan cepat pada bantalan serta hidrolik.</li>
    <li>Penyelarasan poros, penyeimbangan rotor, dan pengencangan torsi memangkas beban kejut.</li>
    <li>Penggunaan filter pernapasan berkualitas menjaga oli tetap bersih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pilar presisi: Bersih (bebas partikel), Lurus (aligned), dan Seimbang (balanced).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Terapkan penyimpanan pelumas tertutup dan alat transfer oli yang berlabel jelas.</li>
    <li>Wajibkan verifikasi keselarasan dan torsi baut sebelum mesin diserahkan kembali ke produksi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: penggantian seal biasa Rp450 ribu yang bocor 4 kali/tahun (total Rp1,8 juta + 8 jam henti) diganti seal tahan kimia Rp1,2 juta yang bertahan 24 bulan, memangkas biaya part menjadi Rp600 ribu/tahun (hemat Rp1,2 juta/tahun atau 66,7%).</li>
    <li>Latihan: hitung penghematan tahunan bila bearing Rp300 ribu diganti 3 kali/tahun karena salah pemasangan, lalu dieliminasi lewat pemanas induksi sehingga bertahan 3 tahun. (Jawaban: <code>Rp900 ribu - Rp100 ribu = Rp800 ribu/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Standar ISO kebersihan oli rinci dan laser alignment mekanis bukan fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung mengurangi pola kegagalan F dari Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap standar kebersihan bengkel sebagai hal remeh yang memperlambat kerja [S5].</p>
  </details>
  <details>
  <summary><h3>C. Pengenalan analisis akar masalah (RCA) terarah</h3></summary>
  <p><strong>Catatan:</strong> Mengubah gangguan berulang menjadi proyek perbaikan permanen [S4][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan pendekatan sederhana 5-Why untuk menelusuri penyebab fisik hingga sistemik [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangan berhenti pada penyebab permukaan seperti 'operator salah pencet'.</li>
    <li>Telusuri mengapa prosedur atau desain memungkinkan kesalahan itu terjadi.</li>
    <li>Batasi investigasi mendalam hanya untuk kerusakan berdampak besar atau berulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemicu RCA: kerusakan biaya tinggi, mengancam K3, atau berulang ≥ 3 kali setahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kumpulkan bukti fisik komponen rusak dan keterangan operator sesegera mungkin.</li>
    <li>Tanyakan 'mengapa' berulang kali hingga menemukan tindakan korektif yang dapat dikendalikan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: uji ulang getaran pasca-penyeimbangan ulang rotor pada 3 kipas menurunkan tingkat getaran rata-rata dari 6,2 mm/s ke 1,4 mm/s (turun 77,4%).</li>
    <li>Latihan: hitung penurunan getaran dalam persen jika hasil penyeimbangan menurunkan amplitudo dari 5,0 mm/s ke 1,5 mm/s. (Jawaban: <code>(5,0 - 1,5) / 5,0 &times; 100% = 70,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan penuh metodologi investigasi kecelakaan kerja forensik.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang tahap kematangan keempat peta jalan di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup laporan RCA dengan kesimpulan 'kesalahan manusia' tanpa memperbaiki prosedur atau alat.</p>
  </details>
  <details>
  <summary><h3>D. Umpan balik keandalan ke tahap pengadaan mesin baru</h3></summary>
  <p><strong>Catatan:</strong> Menghindari terulangnya cacat desain lama saat pabrik membeli aset pengganti [S3][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum daftar kebutuhan keterrawatan ke dalam spesifikasi pembelian mesin baru [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya tersembunyi perawatan sering terkunci sejak mesin masih di meja perancang.</li>
    <li>Pastikan akses inspeksi mudah, titik pelumasan terjangkau, dan suku cadang standar tersedia.</li>
    <li>Libatkan tim perawatan saat pengujian penerimaan (FAT/SAT).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Desain untuk keandalan: mudah dipantau, mudah dirawat, dan bebas titik lemah historis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun daftar 5 kelemahan paling menyakitkan pada mesin lama.</li>
    <li>Masukkan syarat pencegah kelemahan tersebut ke dalam dokumen tender pembelian berikutnya.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: mengganti spesifikasi baut baja karbon kelas 4.6 (Rp5 ribu/unit) menjadi kelas 8.8 (Rp9 ribu/unit) pada 10 titik pengikat (+Rp40 ribu) menghilangkan 2 kejadian patah baut senilai Rp2 juta/tahun.</li>
    <li>Latihan: hitung rasio manfaat terhadap tambahan biaya tahunan bila modifikasi material Rp200 ribu mencegah kerugian Rp1,6 juta/tahun. (Jawaban: <code>1,6 juta / 200 ribu = 8,0&times;</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Negosiasi harga kontrak pembelian bukan bagian dari buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah munculnya risiko infant mortality pada fase awal umur aset.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli mesin termurah tanpa memperhitungkan ketersediaan suku cadang dan kemudahan bongkar-pasang.</p>
  </details>
  <details>
  <summary><h3>E. Budaya disiplin operasi lintas departemen</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan cara operator menjalankan mesin dengan batas desain keandalan [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kebiasaan produksi yang diam-diam mempercepat kerusakan peralatan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengoperasian di luar batas tekanan, suhu, atau kecepatan memicu kelelahan komponen.</li>
    <li>Start-stop kasar yang berlebihan menguras umur motor dan kopling.</li>
    <li>Tim pemeliharaan dan produksi harus berbagi target ketersediaan aset bersama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinergi Operasi–Perawatan = menjalankan mesin di rentang aman dan melaporkan gejala dini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan batas aman pengoperasian yang terpampang jelas di panel kontrol.</li>
    <li>Adakan tinjauan bersama tiap bulan atas kasus kerusakan akibat beban lebih.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: standarisasi torsi baut dengan kunci momen pada 12 pompa memangkas gangguan kebocoran seal akibat pemasangan terlalu kencang dari 6 ke 1 kejadian/tahun (turun 83,3%).</li>
    <li>Latihan: berapa persen penurunan kejadian jika daftar periksa pemasangan memangkas gangguan dari 8 menjadi 2 kali/tahun? (Jawaban: <code>(8 - 2) / 8 &times; 100% = 75,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pelatihan teknis operator per mesin mengikuti SOP lini masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan semua pendekatan menuju perbandingan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan perawatan sebagai pihak tunggal yang disalahkan saat mesin gagal akibat beban berlebih terus-menerus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Perbandingan Komprehensif Strategi Perawatan</h2></summary>
<p><strong>Catatan:</strong> Menyandingkan kelima pendekatan strategi dari breakdown hingga proaktif dalam kerangka evaluasi biaya, risiko, dan kesiapan [S1][S6].</p>


  <details>
  <summary><h3>A. Matriks perbandingan pemicu, biaya, dan risiko</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan seluruh opsi strategi dalam satu tabel pembanding jernih [S1][S6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kelebihan serta kekurangan RTF, TBM, CBM, PdM, dan proaktif secara adil [S1][S6].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemicu kerja berbeda dari pasca-rusak hingga analisis akar masalah.</li>
    <li>Biaya investasi awal naik seiring kebutuhan alat ukur dan kompetensi analisis.</li>
    <li>Biaya risiko kegagalan turun drastis saat mendekati pendekatan proaktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima opsi utama: RTF/Breakdown, TBM/UBM, CBM, PdM, Proaktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tinjau tiap strategi pada kolom pemicu, efek K3, biaya awal, dan kebutuhan data.</li>
    <li>Pilih opsi paling ramping yang masih mampu menjaga risiko pada tingkat dapat diterima.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan biaya tahunan RTF (Rp90 juta henti + Rp10 juta part = Rp100 juta) terhadap PM terjadwal (Rp20 juta henti + Rp35 juta perawatan = Rp55 juta) menunjukkan penghematan Rp45 juta/tahun (45,0%).</li>
    <li>Latihan: hitung selisih biaya tahunan jika opsi PdM menghabiskan Rp40 juta/tahun dibanding PM Rp55 juta/tahun. (Jawaban: hemat <code>Rp15 juta/tahun</code> atau <code>27,3%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tabel bersifat kualitatif-strategis; nilai rupiah presisi ditentukan pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Acuan pemilihan kebijakan per aset di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim PdM selalu paling unggul untuk seluruh peralatan pabrik tanpa memandang biaya [S3].</p>
  </details>
  <details>
  <summary><h3>B. Kurva biaya total perawatan dan titik optimum</h3></summary>
  <p><strong>Catatan:</strong> Memahami keseimbangan antara ongkos pencegahan dan kerugian akibat kegagalan [S3][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa terlalu sedikit maupun terlalu banyak perawatan sama-sama mahal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya perbaikan darurat turun saat aktivitas pencegahan ditambah.</li>
    <li>Biaya tenaga dan suku cadang pencegahan terus naik jika jadwal berlebihan.</li>
    <li>Titik optimum terletak pada total penjumlahan kedua kurva yang paling rendah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_total = C_pencegahan + C_risiko_kegagalan; minimum saat laju kenaikan keduanya seimbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan biaya tambahan satu inspeksi atau servis terhadap penurunan risiko downtime.</li>
    <li>Hentikan penambahan tugas ketika biaya pencegahan melampaui penghematan risiko.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: aset berbiaya henti Rp500 ribu/jam dengan downtime rata-rata 2 jam (Rp1 juta) lebih rasional memakai RTF dibanding memasang paket PdM Rp24 juta/tahun.</li>
    <li>Latihan: berapa kali gangguan/tahun yang harus terjadi agar paket PdM Rp24 juta/tahun impas terhadap biaya satu gangguan Rp3 juta? (Jawaban: <code>24 / 3 = 8 gangguan/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Model konseptual ekonomi keputusan tanpa penurunan kalkulus diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemikiran kelayakan transisi di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semakin banyak jadwal PM selalu membuat total biaya pabrik semakin rendah [S4].</p>
  </details>
  <details>
  <summary><h3>C. Kecocokan strategi terhadap pola kegagalan dan kekritisan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan temuan Bab 2 dan kriteria risiko untuk menghindari salah obat [S2][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa satu strategi tunggal gagal melayani seluruh aset pabrik [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aset kritis berpola aus kuat cocok dengan TBM terukur.</li>
    <li>Aset kritis berpola acak bergejala wajib diarahkan ke CBM/PdM.</li>
    <li>Aset non-kritis berpola apa pun umumnya paling tepat RTF bila aman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan = fungsi(Kekritisan, Pola A–F, Keterdeteksian gejala) [S2][S5].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa kekritisan aset terlebih dahulu sebelum menentukan teknologi inspeksi.</li>
    <li>Cocokkan ketersediaan gejala peringatan untuk memisahkan TBM dari CBM.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: portofolio campuran 100 aset (15 PdM, 25 CBM, 40 PM, 20 RTF) menurunkan jam henti total 38% dibanding skema seragam 100% PM.</li>
    <li>Latihan: jika 20 aset dari total 80 aset berbiaya henti rendah dipindah ke RTF sah, berapa persen populasi yang membebaskan jam teknisi? (Jawaban: <code>20 / 80 &times; 100% = 25,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Diagram logika penuh tujuh pertanyaan RCM dipelajari di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam konstruksi matriks di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin mentah kebijakan perawatan pabrik lain tanpa menyesuaikan tingkat kekritisan.</p>
  </details>
  <details>
  <summary><h3>D. Kesiapan kompetensi, alat, dan budaya data</h3></summary>
  <p><strong>Catatan:</strong> Menilai prasyarat internal sebelum mengadopsi strategi tingkat lebih tinggi [S3][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kesiapan organisasi dalam mengoperasikan TBM, CBM, atau PdM secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PdM menuntut disiplin pembacaan berkala dan keterampilan tafsir tren.</li>
    <li>Bila disiplin pencatatan dasar belum berjalan, adopsi PdM cenderung mubazir.</li>
    <li>Manfaatkan jasa kontraktor ahli sementara kompetensi internal dibangun bertahap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga syarat kesiapan: Kompetensi personel, Instrumen terkalibrasi, Disiplin tindak lanjut data [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Evaluasi apakah tim sudah rutin menuntaskan jadwal dasar dengan rapi.</li>
    <li>Putuskan mana teknologi yang dikelola sendiri dan mana yang dikontrakkan dulu.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: investasi alat ukur Rp60 juta membutuhkan anggaran pelatihan minimal 15–20% (Rp9–12 juta) agar teknisi mampu menafsirkan tren secara akurat.</li>
    <li>Latihan: hitung anggaran pelatihan 20% untuk paket instrumen monitoring senilai Rp45 juta. (Jawaban: <code>0,20 &times; Rp45 juta = Rp9 juta</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi profesi personel per lembaga.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta jalan implementasi bertahap Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Berinvestasi perangkat keras canggih namun mengabaikan anggaran pelatihan teknisi.</p>
  </details>
  <details>
  <summary><h3>E. Strategi hibrida pada satu mesin kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana beberapa strategi hidup berdampingan dalam satu aset [S1][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah satu mesin besar ke beberapa mode kegagalan dengan kebijakan masing-masing [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesin kompleks tidak harus dikunci pada satu label strategi tunggal.</li>
    <li>Komponen aus diperlakukan TBM, bantalan utama dipantau PdM, dan aksesoris murah dibiarkan RTF.</li>
    <li>Kombinasi ini memaksimalkan keandalan sekaligus menjaga efisiensi biaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebijakan aset = gabungan {Strategi_i} untuk setiap mode kegagalan utama i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Daftarkan 4–5 komponen utama di dalam satu unit pompa atau kompresor.</li>
    <li>Tetapkan strategi paling pas untuk tiap komponen tanpa memaksakan keseragaman.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: skor kematangan naik dari Level 1 (reaktif 65% darurat) menjadi Level 3 (terencana 75% preventif/prediktif) menurunkan rasio jam lembur dari 28% menjadi 8%.</li>
    <li>Latihan: hitung penurunan persentase jam lembur dalam poin persen dari 28% ke 8%. (Jawaban: turun <code>20 poin persen</code> atau <code>71,4%</code> secara relatif).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tetap pada tingkat perancangan kebijakan; bukan instruksi bongkar mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh praktis sebelum merinci penilaian kekritisan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa seluruh bagian di dalam satu mesin besar mengikuti satu strategi kaku.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Penilaian Kekritisan Aset (Asset Criticality Analysis)</h2></summary>
<p><strong>Catatan:</strong> Membangun metode pemeringkatan aset objektif sebagai landasan alokasi anggaran dan matriks kebijakan [S3][S4].</p>


  <details>
  <summary><h3>A. Hierarki pohon aset dari pabrik ke komponen</h3></summary>
  <p><strong>Catatan:</strong> Menata struktur pengelompokan peralatan agar tidak tumpang tindih saat dinilai [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun minimal 4 tingkat hierarki aset untuk satu lini produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat umum: Pabrik → Area/Lini → Sistem → Unit Mesin → Komponen Kritis.</li>
    <li>Penilaian kekritisan lazimnya dilakukan pada tingkat unit mesin atau sistem.</li>
    <li>Penomoran rapi memudahkan integrasi ke kebijakan perawatan nanti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parent–Child Asset Hierarchy sebagai kerangka induk inventaris [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kelompokkan aset menurut alur fungsi proses, bukan sekadar merek atau lokasi gedung.</li>
    <li>Pastikan tidak ada unit utama yang terlewat atau tercatat ganda.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sistem udara tekan dipetakan menjadi 4 tingkat: Tingkat 1 Pabrik A &rarr; Tingkat 2 Utilitas Udara Tekan &rarr; Tingkat 3 Kompresor Sekrup #02 &rarr; Tingkat 4 Elemen Separator / Katup Masuk.</li>
    <li>Latihan: susun hierarki 4 tingkat untuk pompa umpan boiler dan hitung total item bila 1 sistem memiliki 2 pompa dan masing-masing punya 3 komponen utama. (Jawaban: Pabrik &rarr; Sistem Boiler &rarr; Pompa Umpan #1/#2 &rarr; Impeler/Seal/Bantalan; total <code>2 &times; 3 = 6 komponen</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Penomoran teknis basis data CMMS dikupas lebih dalam di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah pertama sebelum memberi skor konsekuensi di subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai satu lini penuh sekaligus sebagai satu skor tunggal tanpa memisahkan unit bottleneck.</p>
  </details>
  <details>
  <summary><h3>B. Dimensi konsekuensi: K3, lingkungan, produksi, mutu, biaya</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kriteria dampak yang relevan bagi risiko operasi pabrik [S3][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan skala nilai 1–5 untuk lima dimensi dampak kegagalan [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keselamatan dan lingkungan wajib mendapat bobot paling tegas.</li>
    <li>Dampak produksi mengukur seberapa parah penghentian lini terjadi.</li>
    <li>Mutu dan biaya perbaikan melengkapi gambaran risiko menyeluruh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor Konsekuensi = maksimum atau jumlah berbobot dari K3, Lingkungan, Operasi, Mutu, dan Biaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sepakati definisi konkret setiap angka skala (misalnya skor 5 = henti pabrik > 24 jam).</li>
    <li>Gunakan batasan angka objektif agar penilaian antar-departemen adil.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sebuah boiler bahan bakar diberi skor dimensi <code>K3 = 5</code>, <code>Lingkungan = 2</code>, <code>Operasi = 3</code>, <code>Mutu = 2</code>, dan <code>Biaya = 3</code>. Dengan metode maksimum, skor konsekuensi adalah <code>max(5, 2, 3, 2, 3) = 5</code> (kritis). Dengan bobot <code>(K3 35%, Lingkungan 25%, Operasi 20%, Mutu 10%, Biaya 10%)</code>, skor berbobotnya <code>(0,35 &times; 5) + (0,25 &times; 2) + (0,20 &times; 3) + (0,10 &times; 2) + (0,10 &times; 3) = 1,75 + 0,50 + 0,60 + 0,20 + 0,30 = 3,35</code>.</li>
    <li>Latihan: hitung skor maksimum dan berbobot untuk pompa umpan dengan nilai <code>K3 = 2</code>, <code>Lingkungan = 1</code>, <code>Operasi = 4</code>, <code>Mutu = 3</code>, <code>Biaya = 3</code>. (Jawaban: maksimum 4; berbobot <code>0,70 + 0,25 + 0,80 + 0,30 + 0,30 = 2,35</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Manajemen risiko korporat menyeluruh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi separuh komponen perhitungan indeks kekritisan pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memakai biaya perbaikan sebagai ukuran kekritisan sambil melupakan risiko K3.</p>
  </details>
  <details>
  <summary><h3>C. Skala probabilitas dan perhitungan skor kekritisan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan frekuensi kerusakan dengan tingkat keparahan dampak [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung indeks kekritisan sederhana untuk mengurutkan seluruh aset pabrik [S6].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi dinilai dari riwayat aktual setahun terakhir atau taksiran teknis.</li>
    <li>Perkalian atau penjumlahan terbobot menghindari distorsi satu faktor ekstrem.</li>
    <li>Aset berdampak K3 fatal tetap wajib masuk prioritas atas meski jarang terjadi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CI (Criticality Index) = Skor Konsekuensi × Skor Frekuensi (dengan aturan override K3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Masukkan nilai konsekuensi dan frekuensi setiap unit pada tabel kerja.</li>
    <li>Urutkan seluruh aset dari skor tertinggi menuju terendah.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pompa ber-konsekuensi 4 dan frekuensi 3 memperoleh <code>CI = 4 &times; 3 = 12</code>; kipas bantu ber-konsekuensi 1 dan frekuensi 2 memperoleh <code>CI = 1 &times; 2 = 2</code>.</li>
    <li>Latihan: bandingkan CI mesin berdampak fatal (5) berfrekuensi langka (1) dengan kipas bantu ber-konsekuensi 1 berfrekuensi 5. (Jawaban: keduanya memiliki <code>CI = 5</code>, namun mesin K3=5 wajib diprioritaskan melalui aturan <em>override</em> keselamatan, bukan disamakan dengan kipas bantu).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan model probabilistik QRA industri kimia berisiko tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar pengelompokan Tier A, B, dan C pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus perkalian polos yang membuat risiko K3 fatal kalah skor dari kerusakan ringan berfrekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Pengelompokan kelas aset: Tier A, B, dan C</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas potongan skor untuk memfokuskan sumber daya secara tajam [S3][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi populasi aset ke dalam tiga kelas prioritas dengan perlakuan berbeda [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tier A (Kritis, lazim 10%–20% populasi): kandidat utama CBM/PdM dan proaktif.</li>
    <li>Tier B (Penting, sekitar 30%): paduan TBM terukur dan inspeksi dasar.</li>
    <li>Tier C (Umum, sekitar 50%+): dominan RTF sah atau perawatan minimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi ideal: Tier A fokus keandalan maksimum; Tier C fokus efisiensi biaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan garis ambang skor yang memisahkan sekitar 15% aset teratas sebagai Tier A.</li>
    <li>Pastikan seluruh tim memahami arti praktis tiap tier bagi jadwal harian.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 100 aset pabrik, bila distribusi ideal menetapkan 15 Tier A, 35 Tier B, dan 50 Tier C, maka 70% anggaran inspeksi terfokus pada 15 aset Tier A dan sebagian Tier B.</li>
    <li>Latihan: jika manajemen melabeli 80 dari 100 aset sebagai Tier A dan total kapasitas inspeksi hanya 400 jam/bulan, berapa rata-rata jam inspeksi per aset Tier A dibanding jika Tier A dijaga hanya 16 aset? (Jawaban: <code>400 / 80 = 5,0 jam/aset</code> vs <code>400 / 16 = 25,0 jam/aset</code> — terlalu tipis saat 80% dilabeli kritis).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Proporsi dapat bergeser sesuai sifat industri (misal pembangkit atau rumah sakit).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pengisian kolom kebijakan di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melabeli hampir semua mesin sebagai 'sangat kritis' hingga anggaran terpecah tipis.</p>
  </details>
  <details>
  <summary><h3>E. Dampak redundansi terhadap skor kekritisan</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan peringkat aset ketika tersedia mesin cadangan siap operasi [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah keberadaan unit standby benar-benar menurunkan risiko lini [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Redundansi aktif/siap jalan menurunkan dampak produksi kegagalan satu unit.</li>
    <li>Periksa bahwa unit cadangan benar-benar rutin diuji agar tidak macet saat dibutuhkan.</li>
    <li>Bila unit cadangan juga rusak atau tak teruji, skor kekritisan tidak boleh diturunkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan skor dampak operasi hanya sah bila ketersediaan unit cadangan ≥ terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek berapa lama waktu pengalihan beban dari unit utama ke unit cadangan.</li>
    <li>Pastikan uji pindah beban rutin masuk ke jadwal perawatan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 100 aset, 12 unit berada di Tier A (12%), 38 unit di Tier B (38%), dan 50 unit di Tier C (50%), sehingga 70% sumber daya inspeksi dialokasikan ke Tier A–B.</li>
    <li>Latihan: jika pabrik memiliki 60 aset dengan komposisi Tier A 15%, Tier B 35%, dan Tier C 50%, hitung jumlah aset masing-masing tier. (Jawaban: <code>9 Tier A, 21 Tier B, 30 Tier C</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan keandalan paralel kompleks (fault tree) berada di buku keandalan sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketajaman daftar Tier A agar fokus pada bottleneck sejati.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan skor mesin kritis karena memiliki unit cadangan yang ternyata berkarat dan belum pernah dinyalakan.</p>
  </details>
  <details>
  <summary><h3>F. Penyelarasan skor dalam lokakarya lintas fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari bias satu departemen saat menentukan mesin mana yang paling penting [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfasilitasi penyelarasan skor kekritisan singkat bersama produksi, K3, dan pemeliharaan [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tim produksi paham dampak keterlambatan kirim; tim K3 paham bahaya tersembunyi.</li>
    <li>Tim perawatan paham riwayat kesulitan perbaikan dan waktu tunggu part.</li>
    <li>Konsensus bersama meningkatkan dukungan saat kebijakan RTF atau jadwal PM diterapkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi lintas fungsi = persetujuan minimal perwakilan Operasi, Perawatan, dan K3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Siapkan daftar aset dan draf data kerusakan sebelum pertemuan 90 menit.</li>
    <li>Diskusikan hanya aset yang skornya menjadi perdebatan antar-departemen.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: lokakarya penilaian kekritisan 15 aset kritis diselesaikan oleh 4 perwakilan lintas fungsi (Produksi, Perawatan, K3, Teknik) dalam 1 sesi 3 jam (<code>12 orang-jam</code>) tanpa menebak sepihak.</li>
    <li>Latihan: hitung total orang-jam bila tinjauan ulang tahunan melibatkan 3 departemen (masing-masing 1 orang) selama 2 jam untuk 20 aset. (Jawaban: <code>3 &times; 2 = 6 orang-jam</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teknik fasilitasi rapat umum secara luas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap persiapan sebelum membangun matriks kebijakan pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun skor kekritisan sendirian di ruang perawatan tanpa meminta masukan bagian produksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Merancang Maintenance Policy Matrix Pabrik</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan hasil kekritisan dan pola kegagalan ke dalam matriks kebijakan perawatan resmi pabrik [S1][S2][S5].</p>


  <details>
  <summary><h3>A. Struktur kolom baku maintenance policy matrix</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan atribut minimal agar matriks kebijakan jelas, ringkas, dan dapat diaudit [S1][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang templat kolom matriks yang langsung terhubung ke rencana kerja mingguan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom utama memuat ID aset, Tier kekritisan, mode kegagalan dominan, strategi, dan pemicu.</li>
    <li>Kolom penanggung jawab dan alasan pemilihan mencegah kebingungan saat pergantian personel.</li>
    <li>Tandai secara visual seluruh baris berstatus RTF agar mudah dipantau.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MPM = tabel keputusan resmi yang memetakan setiap aset ke strategi sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan satu baris untuk satu kombinasi aset dan mode kegagalan utama.</li>
    <li>Pastikan setiap sel strategi hanya memakai istilah baku EN 13306:2017 [S1].</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 50 aset pabrik yang dikelompokkan dalam matriks kebijakan, misal 10 aset Tier A (20%) memakai CBM/PdM, 25 aset Tier B (50%) memakai PM selektif, dan 15 aset Tier C (30%) diizinkan RTF sah.</li>
    <li>Latihan: susun pembagian kuota strategi untuk 40 aset bila 15% Tier A, 55% Tier B, dan 30% Tier C. (Jawaban: 6 CBM/PdM, 22 PM selektif, 12 RTF sah).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan tabel konfigurasi database perangkat lunak CMMS (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan skor kekritisan dari Bab 10 menjadi aturan operasional nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis strategi secara umum di tingkat pabrik tanpa menjabarkannya per unit aset.</p>
  </details>
  <details>
  <summary><h3>B. Aturan pemetaan kuadran kekritisan dan keterdeteksian</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pilihan strategi objektif dari dua sumbu utama [S2][S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kuadran risiko dan gejala degradasi menjadi kebijakan RTF, TBM, CBM, atau PdM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko tinggi dengan gejala lambat terdeteksi diarahkan ke CBM/PdM.</li>
    <li>Risiko tinggi berpola aus tegas diarahkan ke penggantian terjadwal TBM.</li>
    <li>Risiko rendah dengan biaya perbaikan murah diarahkan ke RTF sah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan keputusan: Kritis + bergejala → CBM/PdM; Kritis + aus → TBM; Non-kritis + aman → RTF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji lebih dulu apakah kegagalan memberi tanda peringatan P-F yang cukup panjang.</li>
    <li>Jika tidak ada tanda peringatan dan dampak K3 tinggi, evaluasi redesain proaktif.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pompa transfer Tier A dengan konsekuensi K3 = 5 dan pola kegagalan acak E dipetakan ke kuadran CBM/PdM atau uji fungsi berkala (<em>failure-finding</em>), bukan RTF (<code>0%</code> toleransi RTF pada K3 = 5).</li>
    <li>Latihan: tentukan strategi tepat untuk katup pengaman tersembunyi (<em>hidden failure</em>) pada tangki tekan dengan konsekuensi tinggi. (Jawaban: <em>failure-finding task</em> / uji fungsi terjadwal atau desain ulang proaktif; tidak boleh RTF).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Diagram logika penuh tujuh pertanyaan RCM dipelajari pada Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2, Bab 9, dan Bab 10 dalam satu aturan ringkas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa seluruh aset bergejala tetap memakai penggantian kalender mahal [S5].</p>
  </details>
  <details>
  <summary><h3>C. Persetujuan manajemen dan pengendalian revisi</h3></summary>
  <p><strong>Catatan:</strong> Memberi legitimasi organisasi pada seluruh kebijakan perawatan terutama daftar RTF [S1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan berkas pengesahan matriks kebijakan yang aman saat audit mutu maupun K3 [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan membiarkan mesin rusak hingga berhenti wajib ditandatangani manajer pabrik.</li>
    <li>Simpan nomor versi dan tanggal berlaku matriks secara rapi.</li>
    <li>Setiap perubahan signifikan pada laju produksi harus dicatat sebagai revisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontrol dokumen: Versi, Tanggal Berlaku, Pengusul, Pemeriksa K3, Pengesah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sajikan ringkasan jumlah aset per strategi kepada pimpinan sebelum tanda tangan.</li>
    <li>Arsipkan salinan yang disahkan di lokasi mudah diakses tim perawatan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 120 aset aktif, 40 pompa serupa dapat memakai 1 templat matriks standar sehingga jumlah dokumen kebijakan yang harus dipelihara turun dari 120 menjadi 81 templat (hemat 32,5%).</li>
    <li>Latihan: hitung efisiensi dokumen jika 18 motor identik memakai 1 templat bersama dalam populasi 90 aset. (Jawaban: 73 templat; hemat <code>17 / 90 &times; 100% = 18,9%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Prosedur tata kelola ISO korporat menyeluruh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pemeriksaan kepatuhan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah strategi mesin kritis secara diam-diam di lantai pabrik tanpa memperbarui dokumen resmi.</p>
  </details>
  <details>
  <summary><h3>D. Rasionalisasi jadwal lama (PM optimization)</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan jadwal perawatan usang yang menumpuk selama bertahun-tahun [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pemangkasan tugas PM tak bernilai tambah dengan tetap menjaga keamanan [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hapus tugas yang tujuannya sudah tidak relevan atau mesinnya telah berubah.</li>
    <li>Gabungkan inspeksi sejenis yang dilakukan pada lokasi dan waktu berdekatan.</li>
    <li>Ganti tugas bongkar kalender yang tak perlu menjadi pemantauan kondisi non-intrusif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga aksi PMO: Hapus, Gabung, atau Alihkan (TBM → CBM/RTF).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kelompokkan tugas PM lama per kelas aset dan tandai tugas yang bersifat duplikat, berbasis kebiasaan, atau melanggar pola kegagalan Nowlan &amp; Heap [S2].</li>
    <li>Gunakan prosedur baku <strong>uji empat pertanyaan pada Bab 18C</strong> sebagai gerbang tunggal penentuan hapus/ubah/pertahankan tugas dalam rasionalisasi matriks [S6].</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rasionalisasi 60 jadwal PM lama mengeliminasi 6 tugas duplikat berdurasi 2 jam/bulan, membebaskan <code>6 &times; 2 &times; 12 = 144 jam/tahun</code> untuk inspeksi berbasis kondisi aset Tier A.</li>
    <li>Latihan: hitung penghematan jam tahunan bila 10 tugas bongkar rutin (1,5 jam/bulan) digabung menjadi inspeksi visual triwulanan (0,5 jam/kuartal). (Jawaban: lama <code>10 &times; 1,5 &times; 12 = 180 jam/tahun</code>; baru <code>10 &times; 0,5 &times; 4 = 20 jam/tahun</code>; hemat <code>160 jam/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Keputusan penghapusan tugas wajib terkait keselamatan tidak boleh diambil sepihak.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu mengurangi beban backlog pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya rajin menambah jadwal PM baru setiap kali terjadi kerusakan tanpa pernah memangkas tugas lama [S4].</p>
  </details>
  <details>
  <summary><h3>E. Pemicu peninjauan ulang matriks kebijakan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar matriks tetap hidup mengikuti realitas pabrik [S3][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan daftar pemicu yang mengharuskan revisi kebijakan perawatan sebelum siklus tahunan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Modifikasi mesin, kenaikan jam shift, atau perubahan bahan baku dapat mengubah laju aus.</li>
    <li>Kerusakan tak terduga berulang pada aset Tier A menandakan strategi lama gagal.</li>
    <li>Peninjauan rutin tahunan memastikan tidak ada aset baru yang terlewat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemicu revisi = jadwal tahunan ∨ perubahan proses ∨ kegagalan besar berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat setiap aset yang mengalami breakdown lebih dari dua kali dalam satu kuartal.</li>
    <li>Jadwalkan evaluasi singkat 30 menit untuk memperbarui baris matriks yang terdampak.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: lini produksi yang naik dari 1 shift (<code>2.000 jam/tahun</code>) menjadi 3 shift (<code>6.000 jam/tahun</code>) mengalami kenaikan jam operasi <code>+200,0%</code>, sehingga matriks kebijakan wajib ditinjau ulang dalam 30 hari.</li>
    <li>Latihan: hitung persentase kenaikan jam operasi bila mesin berpindah dari 2.500 jam/tahun ke 4.000 jam/tahun dan cek apakah melewati ambang tinjau ulang &gt; 20%. (Jawaban: <code>(4.000 - 2.500) / 2.500 &times; 100% = +60,0%</code>; ya, wajib tinjau ulang).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci manajemen perubahan teknik (MOC) industri kimia penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perancangan MPM sebelum memperjelas batas buku pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan matriks kebijakan membeku selama lima tahun meski mesin pabrik sudah banyak berubah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Batas Antarmuka dengan RCM, CMMS, dan Condition Monitoring</h2></summary>
<p><strong>Catatan:</strong> Menegaskan batas cakupan Buku 21 terhadap buku pendamping dalam rumpun Manajemen Perawatan dan RCM.</p>


  <details>
  <summary><h3>A. Posisi strategi tingkat atas terhadap RCM mendalam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan matriks kebijakan cukup dan kapan pabrik memerlukan studi RCM penuh [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cakupan Buku 21 dari analisis 7 pertanyaan RCM milik Buku 22 [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 21 membantu memilih kebijakan secara cepat di seluruh populasi aset.</li>
    <li>RCM penuh (Buku 22) dipakai selektif pada aset sangat kritis atau berisiko K3 tinggi.</li>
    <li>Menjalankan RCM mendalam di semua mesin murah justru tidak ekonomis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur eskalasi: MPM (seluruh aset) → RCM penuh (hanya aset Tier A tersulit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tandai aset yang konsekuensinya fatal atau gagal berulang meski sudah diberi MPM.</li>
    <li>Jadwalkan studi RCM terfokus menggunakan panduan Buku 22.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 158 mesin di pabrik menengah, hanya 8 mesin Tier A paling berisiko (<code>8 / 158 &times; 100% = 5,1%</code>) yang diteruskan ke studi RCM penuh (Buku 22), sementara sisanya cukup memakai matriks kebijakan dasar.</li>
    <li>Latihan: jika pabrik memiliki 200 aset dan menargetkan maksimal 10% untuk analisis RCM mendalam, berapa jumlah maksimum aset yang masuk gelombang pertama? (Jawaban: <code>10% &times; 200 = 20 aset</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan langkah pelaksanaan FMEA dan diagram keputusan RCM (milik Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah duplikasi materi antar-buku dalam satu rumpun.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan studi RCM mahal berbulan-bulan pada fasilitas yang bahkan belum memiliki daftar aset lengkap.</p>
  </details>
  <details>
  <summary><h3>B. Matriks kebijakan sebagai bahan baku CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ketergantungan perangkat lunak perawatan terhadap kualitas strategi manusia [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan data induk aset dan rencana tugas agar siap diunggah ke CMMS (Buku 24).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CMMS hanya mengotomatiskan proses yang sudah dirancang dengan benar.</li>
    <li>Memasukkan jadwal PM berlebih ke CMMS hanya mempercepat penumpukan backlog digital.</li>
    <li>Kolom MPM selaras langsung dengan struktur job plan di CMMS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Input siap CMMS: Kode Aset + Tier + Tugas Terukur + Interval/Ambang + Part.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rapikan dan setujui matriks kebijakan di spreadsheet sebelum mulai konfigurasi aplikasi.</li>
    <li>Lakukan pembersihan tugas PM tak perlu terlebih dahulu agar data awal bersih.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: merapikan 200 jadwal PM di kertas sebelum migrasi ke CMMS (Buku 24) memangkas 30% tugas duplikat (<code>60 tugas</code>), sehingga hanya 140 jadwal bersih yang diimpor.</li>
    <li>Latihan: hitung jumlah tugas bersih yang siap masuk CMMS bila dari 150 jadwal lama, 24% dihapus karena tidak relevan atau duplikat. (Jawaban: <code>150 &times; (1 - 0,24) = 114 jadwal</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Operasi modul work order, penjadwalan, dan pelaporan CMMS dibahas tuntas di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin transisi mulus ke buku otomasi perawatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli lisensi CMMS sebagai solusi ajaib untuk mengatasi ketiadaan disiplin perawatan [S4].</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka manajemen dengan analisis sinyal teknis</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan peran pengambil kebijakan dari peran spesialis diagnostik vibrasi dan oli [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami kapan harus merujuk ke rumpun Perawatan Prediktif dan Condition Monitoring [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Manajer perlu memahami interval P-F, nilai ekonomis, dan tindak lanjut rekomendasi.</li>
    <li>Spesialis teknis mendalami spektrum FFT, envelope, dan standar keparahan sinyal.</li>
    <li>Keduanya berkomunikasi lewat laporan ambang kondisi dan estimasi RUL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas buku: Strategi & Keputusan (Buku 21) vs Fisika Diagnostik Sinyal (Rumpun PdM/CBM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan sasaran ketersediaan dan anggaran di tingkat manajemen.</li>
    <li>Serahkan pemilihan sensor dan tafsir spektrum teknis kepada analis bersertifikat.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada 40 motor pabrik, hanya 6 motor Tier A (<code>15,0%</code>) yang dilengkapi rute pengumpulan getaran spektral rutin (rumpun <em>Condition Monitoring</em>), sedangkan 34 motor lain memakai cek arus/suhu sederhana.</li>
    <li>Latihan: bila anggaran sensor terbatas untuk 12 titik dari total 80 mesin, berapa persen populasi yang langsung terpantau sensor canggih? (Jawaban: <code>12 / 80 &times; 100% = 15,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas rumus transformasi Fourier atau frekuensi bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga fokus Buku 21 tetap tajam pada evolusi strategi perawatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengajari teori getaran detail kepada semua pihak padahal keputusan jadwal dasarnya belum beres.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari jebakan teknologi sebelum strategi</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan bahaya berinvestasi sensor dan perangkat lunak tanpa kesiapan proses kerja [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kesiapan proses sebelum menyetujui pembelian alat diagnostik atau sistem TI [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknologi memperkuat proses yang sehat, tetapi mempercepat kekacauan proses yang rusak.</li>
    <li>Tiga fondasi wajib: daftar aset rapi, skor kekritisan, dan disiplin perintah kerja.</li>
    <li>Uji coba skala kecil (pilot) meminimalkan risiko pemborosan modal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan benar: Proses & Strategi → Data & Kebijakan → Alat & Otomasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cek apakah temuan inspeksi manual sederhana saat ini sudah selalu ditindaklanjuti.</li>
    <li>Jika backlog masih menumpuk parah, tunda investasi sensor mahal sampai stabil.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membeli perangkat lunak PdM Rp120 juta tanpa merapikan daftar aset dan kode kegagalan menyebabkan 40% tiket (48 dari 120 tiket/bulan) gagal ditindaklanjuti tepat waktu.</li>
    <li>Latihan: hitung rasio tiket PdM yang berhasil ditutup tepat waktu bila hanya 72 dari 120 peringatan diproses sesuai SLA. (Jawaban: <code>72 / 120 &times; 100% = 60,0%</code>; strategi dan proses dasar harus diperbaiki sebelum tambah sensor).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai prinsip pengambilan keputusan manajerial.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung seleksi proyek pada Bab 13 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Terpikat presentasi pemasok teknologi dan melompati pembangunan fondasi perawatan dasar.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalur baca lanjutan dalam rumpun</h3></summary>
  <p><strong>Catatan:</strong> Memandu pembaca memilih urutan buku berikutnya sesuai kebutuhan pabriknya [S1][S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan buku pendamping paling relevan pasca-menuntaskan Buku 21 [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih Buku 22 bila pabrik membutuhkan studi keandalan RCM mendalam.</li>
    <li>Pilih Buku 24 bila fondasi strategi sudah matang dan siap masuk CMMS.</li>
    <li>Pilih Buku 25 bila ingin memperdalam kalkulasi OEE dan kerugian lini.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur lanjutan: Buku 21 → (Buku 22 RCM | Buku 24 CMMS | Buku 25 OEE).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Evaluasi kendala terbesar fasilitas Anda hari ini: strategi, digitalisasi, atau metrik lini.</li>
    <li>Ambil satu topik pendalaman dalam satu waktu agar tim tidak kewalahan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memetakan 10 kebutuhan utama pabrik menghasilkan 3 dokumen terpisah: matriks strategi (Buku 21), studi kegagalan mendalam 2 unit kritis (Buku 22), dan alur <em>work order</em> digital (Buku 24) — menghindari tumpang tindih 100%.</li>
    <li>Latihan: tentukan buku rujukan tepat untuk 3 pertanyaan: (a) cara menyetel sensor akselerometer, (b) rumus OEE terperinci, (c) cara menutup WO di aplikasi. (Jawaban: <code>(a) rumpun Condition Monitoring, (b) Buku 25, (c) Buku 24</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Sekadar peta navigasi lintas buku; tidak merangkum isi buku lain.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas arsitektur cabang Rekayasa Terapan dan Keandalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menjalankan proyek RCM, CMMS, dan OEE secara serentak dengan tim yang terbatas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Analisis Ekonomi dan Kelayakan Transisi Strategi</h2></summary>
<p><strong>Catatan:</strong> Menyusun kasus bisnis realistis untuk membiayai perpindahan dari mode reaktif menuju preventif, prediktif, dan proaktif [S3].</p>


  <details>
  <summary><h3>A. Komponen biaya transformasi strategi perawatan</h3></summary>
  <p><strong>Catatan:</strong> Mencatat seluruh pengeluaran awal dan rutin agar anggaran tidak meleset [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan biaya modal alat, pelatihan, jasa ahli, dan penyesuaian SOP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya awal meliputi instrumen ukur portabel, perangkat lunak dasar, dan pelatihan tim.</li>
    <li>Biaya rutin mencakup kalibrasi alat, jasa analisis kontrak, serta waktu rapat perencanaan.</li>
    <li>Sisihkan dana untuk perbaikan backlog kecil saat transisi awal dimulai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_transisi = CAPEX_alat + C_pelatihan + C_jasa_awal + C_perubahan_proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun daftar belanja bertahap sesuai fase 1–3 peta jalan Bab 16.</li>
    <li>Pisahkan biaya sekali keluar (CAPEX) dari biaya operasional tahunan (OPEX).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: paket awal monitoring getaran pada 10 pompa kritis membutuhkan <code>CAPEX_alat Rp50 juta + C_pelatihan Rp15 juta + C_jasa_awal Rp12 juta + C_perubahan_proses Rp8 juta = Rp85 juta</code>. Jika satu kali henti tak terencana senilai Rp30 juta berhasil dicegah, pemulihan biaya sudah mencapai 35,3% sejak kejadian pertama.</li>
    <li>Latihan: hitung <code>C_transisi</code> bila CAPEX sensor Rp32 juta, pelatihan Rp9 juta, jasa instalasi awal Rp14 juta, dan perubahan prosedur kerja Rp5 juta. (Jawaban: <code>Rp32 + Rp9 + Rp14 + Rp5 = Rp60 juta</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Estimasi rupiah hanya ilustratif; gunakan penawaran pemasok lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perhitungan payback pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memasukkan harga beli alat ukur tanpa menghitung biaya pelatihan dan kalibrasi tahunan [S3].</p>
  </details>
  <details>
  <summary><h3>B. Menghitung manfaat pengurangan downtime dan lembur</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penghematan riil secara konservatif dari riwayat gangguan pabrik [S3][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai penghematan tahunan dari penurunan kejadian darurat dan konsumsi suku cadang [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung nilai jam henti yang berhasil dihindari menggunakan margin kontribusi realistis.</li>
    <li>Tambahkan penghematan upah lembur darurat dan ongkos kirim kilat suku cadang.</li>
    <li>Jangan menghitung manfaat ganda antara penghematan produksi dan perbaikan mutu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S_tahun = (ΔN_bd × C_bd_avg) + ΔC_lembur + ΔC_part_ekspres.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil rata-rata kejadian kerusakan besar selama 12 bulan terakhir sebagai baseline.</li>
    <li>Gunakan asumsi penurunan konservatif (misalnya 30%–40% pada tahun pertama).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pencegahan 2 kali henti darurat per tahun senilai Rp40 juta/kejadian ditambah penghematan lembur Rp15 juta menghasilkan <code>S_tahun = Rp95 juta/tahun</code>.</li>
    <li>Latihan: hitung <code>S_tahun</code> bila jumlah henti darurat turun dari 6 ke 2 kali/tahun dengan biaya Rp18 juta/kejadian. (Jawaban: <code>(6 - 2) &times; Rp18 juta = Rp72 juta/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan audit akuntansi keuangan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan skenario pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membesar-besarkan nilai rupiah jam henti agar proposal proyek tampak cepat balik modal.</p>
  </details>
  <details>
  <summary><h3>C. Titik impas dan waktu balik modal sederhana</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya status quo terhadap skenario target untuk keputusan manajemen [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung simple payback period (SPP) untuk tiap gelombang peningkatan strategi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus pada proyek bernilai tambah cepat guna membangun kepercayaan pimpinan.</li>
    <li>Proyek transisi awal sering balik modal dalam 6–18 bulan jika fokus ke aset Tier A.</li>
    <li>Tampilkan arus kas tahunan secara sederhana tanpa jargon rumit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SPP = C_transisi / (S_tahun &minus; OPEX_tambahan). Syarat domain: mensyaratkan penghematan bersih tahunan positif (<code>S_tahun &gt; OPEX_tambahan</code>) agar periode balik modal bernilai hingga dan positif [S5].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Masukkan angka biaya awal konservatif dan penghematan bersih tahunan setelah dikurangi OPEX.</li>
    <li>Bandingkan hasil SPP terhadap batas kebijakan investasi internal perusahaan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: investasi awal Rp85 juta dengan penghematan bersih Rp120 juta/tahun menghasilkan <code>SPP = 85 / 120 = 0,71 tahun</code> (sekitar 8,5 bulan).</li>
    <li>Latihan: hitung ulang SPP jika penghematan bersih tahunan hanya tercapai Rp60 juta/tahun. (Jawaban: <code>85 / 60 = 1,42 tahun</code> atau sekitar 17,0 bulan).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi NPV/IRR multi-tahun dapat ditambahkan bila proyek melewati 3 tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang urutan prioritas horizon 6–24 bulan pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung payback tanpa mengurangi tambahan biaya kalibrasi atau jasa analisis tahunan.</p>
  </details>
  <details>
  <summary><h3>D. Prioritasi gelombang cepat 6–24 bulan</h3></summary>
  <p><strong>Catatan:</strong> Memilih investasi awal berdampak terbesar agar program mampu membiayai fase berikutnya [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan pendanaan proyek transisi perawatan dari risiko terendah ke tertinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang pertama fokus pada pembersihan backlog, disiplin pelumasan, dan aset Tier A paling sering macet.</li>
    <li>Penghematan dari gelombang pertama menjadi bukti nyata guna meminta anggaran tahap lanjut.</li>
    <li>Hindari membagi anggaran tipis ke seluruh lantai pabrik secara merata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio prioritas = Nilai penghematan tahunan / Biaya implementasi awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih maksimal 3–5 aset penyumbang downtime terbesar untuk proyek percontohan.</li>
    <li>Catat hasil nyata sebelum dan sesudah 6 bulan sebagai bahan laporan direksi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 100 aset, memilih 10 aset Tier A menyedot 25% anggaran awal namun menangkap 70% nilai risiko downtime pabrik (efek Pareto).</li>
    <li>Latihan: bila total risiko downtime Rp400 juta/tahun dan 8 aset kritis mewakili 65% risiko, berapa rupiah risiko yang ditangani fase pertama? (Jawaban: <code>0,65 &times; Rp400 juta = Rp260 juta/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Strategi alokasi umum; bukan template rencana anggaran korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan peta jalan transformasi pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu anggaran sempurna seluruh pabrik baru mau memulai perbaikan kecil [S4].</p>
  </details>
  <details>
  <summary><h3>E. Uji sensitivitas skenario pesimis dan optimis</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketangguhan proposal bisnis saat hasil lapangan berada di bawah ekspektasi [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan rentang payback dalam tiga skenario pencapaian penghematan [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji bila penurunan kerusakan hanya mencapai 50% dari angka target.</li>
    <li>Uji pula bila biaya jasa atau alat meleset 20% lebih mahal.</li>
    <li>Proposal yang tetap layak pada skenario pesimis jauh lebih mudah disetujui.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel sensitivitas 3 skenario: Pesimis (50% target), Dasar (75%), Optimis (100%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung ulang SPP untuk ketiga tingkat pencapaian manfaat tersebut.</li>
    <li>Siapkan langkah mitigasi sederhana jika hasil kuartal pertama masih di zona pesimis.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: proyek dengan <code>C_transisi = Rp85 juta</code> dan SPP dasar 8,5 bulan (hemat Rp120 juta/tahun) tetap balik modal dalam 17,0 bulan pada skenario pesimis (hemat turun 50% menjadi Rp60 juta/tahun).</li>
    <li>Latihan: untuk pembelian kamera termal Rp40 juta dengan proyeksi hemat dasar Rp80 juta/tahun, hitung SPP pada skenario pesimis (-30%), dasar (0%), dan optimis (+25%). (Jawaban: pesimis Rp56 juta/thn &rarr; <code>0,71 tahun</code> / 8,6 bulan; dasar <code>0,50 tahun</code> / 6,0 bulan; optimis Rp100 juta/thn &rarr; <code>0,40 tahun</code> / 4,8 bulan).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan analisis skenario deterministik dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis kelayakan sebelum masuk studi kasus nyata di Bab 14–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyampaikan satu angka tunggal optimis tanpa menyiapkan ruang ketidakpastian lapangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus: Transisi Breakdown ke Preventif Terkendali</h2></summary>
<p><strong>Catatan:</strong> Mengilustrasikan langkah nyata sebuah fasilitas menengah memutus lingkaran setan perbaikan darurat dalam 6 bulan [S1][S4].</p>


  <details>
  <summary><h3>A. Profil awal: kerja darurat 75% dan gangguan berulang</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kondisi awal pabrik sebelum intervensi dimulai [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosa gejala awal pabrik reaktif melalui angka kerja darurat dan MTBF rendah [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pabrik contoh mengoperasikan satu lini pengemasan dengan 75% jam kerja bersifat mendadak.</li>
    <li>Tiga mesin penggerak menyumbang lebih dari separuh total jam henti bulanan.</li>
    <li>Tidak ada jadwal penghentian terencana yang dihormati bersama produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline awal: %Planned = 25%, MTBF lini = 65 jam, lembur teknisi sangat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kumpulkan catatan henti selama 90 hari terakhir untuk mengurutkan penyebab teratas.</li>
    <li>Identifikasi pola kerusakan berulang akibat kurangnya pelumasan dan pengencangan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sebelum program PM, 22 gangguan/bulan pada lini pengemasan menelan 66 jam henti (rata-rata 3,0 jam/gangguan).</li>
    <li>Latihan: hitung total jam henti per tahun jika laju bulanan tersebut berulang selama 12 bulan. (Jawaban: <code>66 &times; 12 = 792 jam/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus ilustratif berbasis pola umum industri menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik berangkat langkah stabilisasi pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti seluruh supervisor tanpa lebih dulu memetakan data penyebab henti.</p>
  </details>
  <details>
  <summary><h3>B. Langkah stabilisasi 90 hari pertama</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan kerusakan paling parah dengan tindakan cepat berbiaya rendah [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rencana darurat 90 hari guna merebut kembali waktu kerja teknisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lakukan pembersihan menyeluruh, pengencangan baut, dan perbaikan bocor pada tiga aset terburuk.</li>
    <li>Lindungi waktu 25% tim khusus untuk menyelesaikan backlog pencegahan setiap pekan.</li>
    <li>Hentikan pengerjaan permintaan estetika non-kritis sementara waktu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fokus 90 hari: Triase Tier A + Lindungi jam PM + Disiplin lapor temuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan target mingguan penyelesaian backlog yang langsung memotong gangguan.</li>
    <li>Pantau turunnya panggilan darurat setiap rapat singkat Senin pagi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: setelah 12 pompa teratas diberi jadwal PM dasar 2 jam/bulan (24 jam total), gangguan turun dari 15 ke 6 kejadian/bulan (turun 60,0%).</li>
    <li>Latihan: hitung rasio pengurangan gangguan bila kejadian turun dari 20 menjadi 5 kali/bulan. (Jawaban: <code>(20 - 5) / 20 &times; 100% = 75,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbaikan besar struktural mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ruang bagi jadwal PM ramping pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatalkan jam kerja pencegahan setiap kali ada satu kerusakan kecil di lini lain [S5].</p>
  </details>
  <details>
  <summary><h3>C. Jadwal PM ramping dan pengesahan RTF awal</h3></summary>
  <p><strong>Catatan:</strong> Menata ulang tugas kerja agar teknisi tidak tenggelam oleh pekerjaan tak penting [S1][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan aset yang butuh jadwal preventif dari aset yang layak dibiarkan RTF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susun checksheet PM pendek berbasis angka untuk 10 mesin terpenting.</li>
    <li>Tetapkan secara resmi 25 alat kecil non-kritis sebagai RTF ber-stok cadangan.</li>
    <li>Kunci satu slot henti terencana berdurasi 3 jam tiap Sabtu sore.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola kerja baru: Henti terencana tetap + PM ringkas + RTF terdokumentasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan jam kerja yang dihemat dari penghentian pengecekan aset tak kritis.</li>
    <li>Arahkan seluruh jam bebas tersebut untuk memperketat mutu perawatan aset utama.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: biaya program PM baru Rp18 juta/bulan menghasilkan penurunan kerugian downtime dari Rp75 juta ke Rp30 juta/bulan (neto hemat <code>Rp45 - Rp18 = Rp27 juta/bulan</code>).</li>
    <li>Latihan: hitung penghematan bersih tahunan dari nilai bulanan tersebut. (Jawaban: <code>Rp27 juta &times; 12 = Rp324 juta/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan spreadsheet dasar tanpa wajib menunggu perangkat lunak CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan matriks kebijakan Bab 11 pada skala kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis instruksi PM sepanjang lima halaman untuk tiap mesin hingga tak pernah selesai dikerjakan [S5].</p>
  </details>
  <details>
  <summary><h3>D. Perubahan metrik pasca enam bulan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak nyata stabilisasi terhadap ketersediaan dan beban lembur [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil sebelum dan sesudah transisi secara objektif dan transparan [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio kerja terencana meningkat bertahap dari 25% menuju 58%.</li>
    <li>MTBF lini membaik dari 65 jam menjadi 145 jam berkat turunnya gangguan konyol.</li>
    <li>Jam lembur akhir pekan darurat menurun tajam karena kerja sudah dijadwalkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi 6 bulan: Δ%Planned = +33 poin, MTBF naik lebih dari dua kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sajikan grafik tren bulanan berdampingan antara jam darurat dan jam terencana.</li>
    <li>Validasi bahwa penurunan henti tidak dicapai dengan menunda perbaikan berbahaya.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: peningkatan %Planned dari 30% ke 72% memangkas rasio biaya lembur bulanan dari Rp24 juta menjadi Rp9 juta (hemat Rp15 juta/bulan atau 62,5%).</li>
    <li>Latihan: hitung selisih persentase %Planned dalam poin persen dari 30% ke 72%. (Jawaban: naik <code>42 poin persen</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Angka studi kasus bersifat contoh ilustratif untuk latihan analisis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan melompat ke tahap prediktif pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyatakan proyek tuntas di bulan keenam lalu menghentikan rapat koordinasi rutin.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa replikasi ke lini berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan pelajaran sukses dari lini percontohan untuk diperluas bertahap [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyalin pendekatan stabilisasi tanpa mengulang kesalahan fase pertama [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat hambatan paling sering muncul saat meminta slot henti dari tim produksi.</li>
    <li>Libatkan teknisi senior dari lini pertama sebagai mentor bagi lini kedua.</li>
    <li>Perluas ke satu atau dua lini tambahan saja setiap kuartal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola replikasi: Percontohan sukses → Standarkan SOP → Latih mentor → Perluas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Dokumentasikan checksheet terbaik yang benar-benar terbukti menangkap kerusakan.</li>
    <li>Tinjau ketersediaan suku cadang sebelum menambah lini baru ke jadwal tetap.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: transisi fase 1 memakan waktu 6 bulan untuk menstabilkan 15 aset kritis sebelum replikasi ke 45 aset sekunder di bulan ke-7 hingga ke-12.</li>
    <li>Latihan: berapa rata-rata aset yang dimigrasi per bulan pada tahap replikasi 6 bulan tersebut? (Jawaban: <code>45 / 6 = 7,5 aset/bulan</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manajemen multi-pabrik korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 14 dengan tahap kematangan lanjutan di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan perubahan serentak di sepuluh lini saat jumlah planner masih terbatas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Studi Kasus: Transisi Preventif ke Prediktif dan Proaktif</h2></summary>
<p><strong>Catatan:</strong> Melanjutkan studi kasus pada peralatan berputar kritis untuk memotong kegagalan acak yang lolos dari jadwal TBM [S3][S5].</p>


  <details>
  <summary><h3>A. Diagnosa keterbatasan PM kalender pada mesin kritis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kerusakan tetap terjadi di sela jadwal overhaul tahunan [S2][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala dominasi pola acak D/E/F pada armada pompa dan blower utama [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Walaupun kepatuhan PM sudah tinggi (>90%), dua bantalan besar masih gagal mendadak.</li>
    <li>Pembongkaran tahunan yang dipaksakan justru memicu bocor baru di bulan pertama.</li>
    <li>Tanda kuat bahwa aset membutuhkan pemantauan kondisi, bukan jadwal ganti kalender.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal gagal TBM: PM compliance tinggi + kerusakan acak berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Plot umur komponen saat rusak untuk melihat ketiadaan pola keausan seragam.</li>
    <li>Identifikasi metode deteksi dini yang paling peka terhadap gejala bantalan dan seal.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: 6 unit gearbox yang sebelumnya di-overhaul tiap 12 bulan (total 96 jam henti terjadwal/tahun) dialihkan ke analisis oli dan getaran tiap 3 bulan.</li>
    <li>Latihan: jika inspeksi kondisi hanya memakan 1 jam per gearbox per kuartal, berapa jam kerja tahunan yang terpakai? (Jawaban: <code>6 &times; 4 &times; 1 = 24 jam/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi strategi; tidak membedah cacat metalurgi bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pelajaran Nowlan & Heap Bab 2 ke kondisi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menanggapi kegagalan pasca-servis dengan memperpendek lagi interval overhaul dari setahun menjadi enam bulan.</p>
  </details>
  <details>
  <summary><h3>B. Penerapan pemantauan kondisi terjadwal pada aset Tier A</h3></summary>
  <p><strong>Catatan:</strong> Membangun rutinitas inspeksi non-intrusif berbasis pedoman ISO 17359:2018 [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalihkan sumber daya overhaul menjadi patroli ukur getaran dan suhu teratur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dengan 12 unit mesin berputar paling kritis milik pabrik.</li>
    <li>Ambil pembacaan berkala di titik tetap yang ditandai cat agar data konsisten.</li>
    <li>Catat seluruh nilai ukur ke grafik tren sederhana setiap kali patroli selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran kerja: Bongkar tahunan (intrusif) → Ukur bulanan (non-intrusif) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tandai posisi ukur dengan jelas pada rumah bantalan setiap mesin.</li>
    <li>Jadwalkan pengukuran saat mesin berada pada beban operasi normal yang sebanding.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: 2 dari 6 gearbox menunjukkan kenaikan partikel besi 3&times; lipat pada bulan ke-9, sehingga hanya 2 unit yang dibuka (menghemat 64 jam henti pada 4 unit sehat).</li>
    <li>Latihan: berapa persen jam henti terjadwal yang dihemat bila hanya 2 dari 6 unit (96 jam total) yang perlu dibuka (32 jam)? (Jawaban: <code>(96 - 32) / 96 &times; 100% = 66,7%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Standar ambang getaran teknis dibahas pada rumpun Condition Monitoring.</p>
  <h4>Keterkaitan</h4>
  <p>Menjalankan prosedur praktis dari Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan lokasi titik ukur sembarangan tiap bulan sehingga kurva tren naik-turun palsu.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi tren dini dan perbaikan terencana</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh nilai tambah peramalan tren dibanding perbaikan darurat [S1][S6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengilustrasikan alur konversi peringatan tren menjadi jadwal henti berisiko rendah [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran bulanan menangkap kenaikan getaran bertahap jauh sebelum bunyi terdengar.</li>
    <li>Tim segera memesan bantalan pengganti tanpa biaya ekspedisi darurat.</li>
    <li>Penggantian dikerjakan mulus pada akhir pekan yang sudah disepakati produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola PdM berhasil: Peringatan dini → Pesan part normal → Ganti terencana → Nol henti produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Verifikasi laju kenaikan tren pada pengukuran ulang dua minggu berikutnya.</li>
    <li>Siapkan instruksi kerja presisi dan suku cadang jauh sebelum hari henti tiba.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: eliminasi akar masalah salah-sejajar (misalignment) pada 3 pompa menurunkan getaran dari 5,8 mm/s ke 1,6 mm/s (turun 72,4%).</li>
    <li>Latihan: hitung persentase penurunan getaran bila amplitudo turun dari 6,0 mm/s ke 2,4 mm/s. (Jawaban: <code>(6,0 - 2,4) / 6,0 &times; 100% = 60,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik analisis sinyal spektral lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan kelayakan ekonomi program Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan peringatan tren kuning mengendap dua bulan hingga akhirnya mesin macet mendadak.</p>
  </details>
  <details>
  <summary><h3>D. Intervensi proaktif menghapus pemicu kerusakan</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri siklus ganti bantalan berulang dengan membereskan akar fisiknya [S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan lompatan dari PdM menuju proaktif pada aset yang sama [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan part bekas menunjukkan pencemaran air dan ketidaksejajaran poros.</li>
    <li>Tim memasang pelindung percikan air dan menerapkan penyelarasan laser wajib.</li>
    <li>Periode antara kerusakan melonjak drastis karena akar masalah telah hilang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksi proaktif = kontrol kontaminasi + presisi penyetelan + perbaikan desain minor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selalu inspeksi kondisi fisik komponen yang diganti saat perbaikan terencana.</li>
    <li>Tutup setiap temuan berulang dengan satu perubahan fisik atau SOP permanen.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: biaya analisis oli eksternal Rp12 juta/tahun mencegah 1 kegagalan gearbox Rp110 juta (penghematan bersih <code>Rp98 juta/tahun</code>).</li>
    <li>Latihan: hitung pengembalian biaya (ROI sederhana) dari investasi Rp12 juta tersebut. (Jawaban: <code>98 / 12 &times; 100% = 816,7%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pekerjaan mekanik detail merujuk pada standar bengkel mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan puncak spektrum perawatan pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya terus mengganti bantalan yang rusak tepat waktu tanpa pernah menyelidiki penyebab air masuk.</p>
  </details>
  <details>
  <summary><h3>E. Rekap perbandingan hasil lintas empat tahap</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan gambaran utuh manfaat evolusi dari mode reaktif hingga proaktif [S3][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum perubahan indikator kunci sepanjang empat tahap transformasi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan mencakup rasio kerja terencana, MTBF, biaya darurat, dan ketenangan operasi.</li>
    <li>Tahap reaktif mahal dan penuh stres; tahap preventif stabil; tahap PdM-proaktif efisien dan andal.</li>
    <li>Tidak ada jalan pintas; setiap tahap membangun disiplin bagi tahap berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan kematangan: Breakdown → Preventif → Prediktif → Proaktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Sandingkan metrik rata-rata sebelum intervensi, bulan ke-6, bulan ke-18, dan bulan ke-30.</li>
    <li>Gunakan ringkasan ini sebagai bukti komunikasi nilai perawatan kepada direksi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rasio aset yang lulus tanpa temuan besar naik dari 60% ke 90% setelah dua siklus pelaporan PdM terintegrasi.</li>
    <li>Latihan: jika ada 30 aset terpantau dan 90% sehat tanpa temuan besar, berapa aset yang memerlukan tindakan perbaikan terencana? (Jawaban: <code>30 &times; (1 - 0,90) = 3 aset</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Angka merupakan ilustrasi edukatif evolusi kinerja industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan penyusunan peta jalan umum pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan hasil MTBF tahap proaktif sementara disiplin pencatatan masih di level reaktif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Peta Jalan Transformasi 12–36 Bulan</h2></summary>
<p><strong>Catatan:</strong> Merancang pentahapan perubahan yang masuk akal agar organisasi tidak mengalami kelelahan perubahan [S3][S4].</p>


  <details>
  <summary><h3>A. Fase 1 (Bulan 1–6): stabilisasi dan fondasi data</h3></summary>
  <p><strong>Catatan:</strong> Membangun keteraturan dasar sebelum mengadopsi teknik lanjut [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan sasaran nyata enam bulan pertama dalam peta jalan transformasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inventarisasi fisik, pelabelan nomor tag aset, dan verifikasi data <em>nameplate</em> menjadi langkah bulan pertama.</li>
    <li>Rekap gangguan 6–12 bulan terakhir membentuk <em>baseline</em> untuk prioritas Tier A.</li>
    <li>Aturan disiplin dasar sebelum investasi sensor dibahas terpisah pada <strong>Bab 12D</strong> [S4][S5].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran Fase 1: Register aset, daftar Tier A, dan penurunan gangguan berulang utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan dua atau tiga target sederhana yang bisa diukur tiap bulan.</li>
    <li>Laporkan kemenangan cepat di bulan ketiga untuk menjaga dukungan manajemen.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 240 aset terdaftar di lini produksi, audit baseline menemukan 36 aset belum memiliki nomor tag fisik yang terbaca (kepatuhan registrasi <code>204 / 240 &times; 100% = 85,0%</code>).</li>
    <li>Latihan: hitung persentase kesiapan data aset jika 150 dari 180 unit sudah lengkap spesifikasi nameplate dan riwayat kegagalan. (Jawaban: <code>150 / 180 &times; 100% = 83,3%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Durasi dapat menyesuaikan ukuran dan sumber daya pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar kuat bagi penyusunan MPM di subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk sepuluh inisiatif besar sekaligus pada kuartal pertama.</p>
  </details>
  <details>
  <summary><h3>B. Fase 2 (Bulan 7–12): MPM resmi dan PM ramping</h3></summary>
  <p><strong>Catatan:</strong> Mengesahkan matriks kebijakan serta menyelaraskan jadwal bersama produksi [S1][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan keluaran semester kedua berupa kebijakan resmi dan stabilitas PM [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terbitkan maintenance policy matrix lengkap dengan persetujuan RTF tertulis.</li>
    <li>Terapkan rasionalisasi jadwal PM guna menghapus tugas mubazir.</li>
    <li>Kunci pertemuan mingguan rutin antara planner dan supervisor produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran Fase 2: MPM disahkan, %Planned meningkat stabil, dan slot henti dihormati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur kepatuhan jadwal sekaligus kelengkapan catatan angka di lembar periksa.</li>
    <li>Pantau berkurangnya perselisihan jadwal dengan tim produksi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Fase 2 (bulan 4–9), tim menyelesaikan pengesahan MPM untuk 30 aset Tier A dan daftar RTF sah untuk 25 aset Tier C (<code>55 / 100 = 55,0%</code> populasi pabrik terpetakan).</li>
    <li>Latihan: sebutkan 2 luaran wajib yang harus selesai sebelum menutup Fase 2 dan hitung sisa aset bila total pabrik 120 unit dan 55 unit sudah terpetakan. (Jawaban: MPM bertanda tangan &amp; daftar RTF sah; sisa <code>120 - 55 = 65 unit</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci tata cara unggah data ke CMMS (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11 dengan perluasan PdM di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan matriks kebijakan sekadar file pajangan tanpa dipakai menyusun jadwal mingguan.</p>
  </details>
  <details>
  <summary><h3>C. Fase 3 (Bulan 13–24): perluasan PdM selektif</h3></summary>
  <p><strong>Catatan:</strong> Menambah cakupan pemantauan prediktif berdasar bukti ROI aset Tier A [S3][S6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur ekspansi teknologi deteksi kondisi secara terukur dan bertahap [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai perluas pemantauan ke seluruh aset Tier A dan sebagian Tier B berisiko tinggi.</li>
    <li>Mulai gunakan grafik tren sederhana untuk estimasi jadwal intervensi.</li>
    <li>Bangun keterampilan tim internal secara bertahap lewat pendampingan ahli.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran Fase 3: Cakupan PdM terukur pada aset kritis dan penurunan overhaul buta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Evaluasi pengembalian biaya tiap teknologi baru setelah 6 bulan berjalan.</li>
    <li>Hentikan metode pantau yang terbukti tidak menambah nilai deteksi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: perluasan PdM ke 8 motor Tier A menghabiskan Rp80 juta (Rp10 juta/unit) dan berhasil mencegah 2 kali henti tak terencana senilai Rp60 juta/kejadian (<code>ROI = (120 - 80) / 80 &times; 100% = 50,0%</code> pada tahun pertama).</li>
    <li>Latihan: bila ekspansi sensor ke 5 pompa menghabiskan Rp40 juta dan mencegah 1 henti senilai Rp50 juta, hitung ROI tahun pertamanya dan putuskan apakah layak lanjut. (Jawaban: <code>(50 - 40) / 40 &times; 100% = 25,0%</code>; layak jika melebihi target minimum perusahaan).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan perangkat lunak prognostik industri lanjut di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan hasil kelayakan ekonomi Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pemantauan kontinu mahal pada aset cadangan berisiko rendah.</p>
  </details>
  <details>
  <summary><h3>D. Fase 4 (Bulan 25–36): pelembagaan budaya proaktif</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan perbaikan akar masalah dan standar presisi sebagai kebiasaan normal [S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang mekanisme keberlanjutan di tahun ketiga agar pabrik tidak kembali reaktif [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalankan RCA terfokus secara rutin untuk setiap kegagalan besar.</li>
    <li>Umpankan pelajaran desain kembali ke setiap pengadaan aset baru.</li>
    <li>Integrasikan indikator keandalan ke dalam tinjauan kinerja pimpinan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran Fase 4: Kerusakan berulang turun konsisten dan budaya pencegahan mengakar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tinjau ulang seluruh skor kekritisan dan MPM secara menyeluruh setahun sekali.</li>
    <li>Rayakan penurunan jam lembur dan perbaikan keandalan bersama seluruh shift.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Fase 4 (bulan 19–36), pabrik mengaudit ulang 100% aset Tier A setiap 6 bulan dan menekan jumlah gangguan berulang dari 10 menjadi 3 kejadian/kuartal (turun <code>70,0%</code>).</li>
    <li>Latihan: hitung persentase penurunan gangguan berulang bila dalam 1 tahun turun dari 40 menjadi 10 kejadian. (Jawaban: <code>(40 - 10) / 40 &times; 100% = 75,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan sistem manajemen aset ISO 55001 penuh menjadi langkah lanjut tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi buku menjadi sistem jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tahun ketiga sebagai waktu untuk mengendurkan disiplin inspeksi dan tinjauan data.</p>
  </details>
  <details>
  <summary><h3>E. Mengelola perubahan budaya tim lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menangani resistansi teknisi dan supervisor saat pola kerja lama diubah [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pendekatan komunikasi praktis untuk mendukung transisi tim [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagian teknisi senior terbiasa dipuji saat sigap memperbaiki kerusakan mendadak.</li>
    <li>Pekerjaan pencegahan sering terasa kurang heroik sehingga perlu apresiasi manajemen.</li>
    <li>Libatkan perwakilan teknisi sejak awal saat menyusun lembar cek agar merasa memiliki.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci adopsi: Pemahaman 'mengapa' + Keterlibatan tim + Apresiasi pencegahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan bahasa manfaat praktis: kerja lebih aman, lembur darurat berkurang, stres turun.</li>
    <li>Berikan umpan balik positif langsung ketika tim berhasil menemukan gejala dini.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rapat tinjauan bulanan selama 45 menit melacak 3 indikator utama (<code>%Planned</code>, jumlah temuan Tier A, dan rasio <em>overdue</em> PM) sehingga deviasi &gt; 5% langsung ditangani.</li>
    <li>Latihan: jika dari 40 pekerjaan PM bulan ini terdapat 6 tugas <em>overdue</em>, berapa rasio <em>overdue</em>-nya dan apakah melebihi ambang 10%? (Jawaban: <code>6 / 40 &times; 100% = 15,0%</code>; ya, melebihi ambang 10%).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan kepemimpinan praktis, bukan teori psikologi organisasi mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kelancaran tata kelola pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan perubahan prosedur lewat memo sepihak tanpa dialog bersama tim lapangan.</p>
  </details>
  <details>
  <summary><h3>F. Kriteria lulus gerbang antar-fase</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pabrik melompat terlalu cepat sebelum fondasi fase sebelumnya kokoh [S3][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan syarat minimal stage-gate untuk berpindah dari Fase 1 hingga Fase 4 [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangan masuk ke PdM luas sebelum data aset dan disiplin perintah kerja tercapai.</li>
    <li>Gunakan indikator terukur, bukan sekadar berakhirnya bulan di kalender.</li>
    <li>Bila satu gerbang belum lulus, perbaiki celah tersebut terlebih dahulu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh gerbang: Fase 1→2 (%aset terdata ≥ 90%), Fase 2→3 (%Planned ≥ 60%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tinjau daftar lulus gerbang dalam rapat pimpinan tiap akhir semester.</li>
    <li>Putuskan lanjut, perpanjang persiapan, atau koreksi arah secara jujur.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: gerbang lulus Fase 2 &rarr; Fase 3 mensyaratkan 3 angka objektif: kelengkapan daftar aset &ge; 95%, pengesahan MPM Tier A = 100%, dan <code>%Planned &ge; 60%</code>.</li>
    <li>Latihan: bila saat evaluasi kelengkapan aset 92%, MPM Tier A 100%, dan <code>%Planned = 64%</code>, apakah tim boleh melaju ke Fase 3? (Jawaban: belum boleh; kelengkapan aset 92% masih kurang <code>3 poin persen</code> dari ambang 95%).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Angka gerbang bersifat panduan fleksibel sesuai konteks industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup peta jalan dengan kontrol kualitas yang ketat.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksa pindah fase sesuai tanggal presentasi meski disiplin dasarnya belum jalan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Tata Kelola, Peran Lintas Fungsi, dan Disiplin Eksekusi</h2></summary>
<p><strong>Catatan:</strong> Mengunci kejelasan tanggung jawab antar-departemen agar strategi perawatan tidak kandas di ruang rapat [S4].</p>


  <details>
  <summary><h3>A. Matriks peran RACI untuk kebijakan perawatan</h3></summary>
  <p><strong>Catatan:</strong> Menghapus abu-abu kewenangan dalam menetapkan dan menjalankan strategi [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pembagian RACI ringkas untuk tugas perencanaan, jadwal, eksekusi, dan persetujuan RTF [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Planner fokus menyiapkan kerja dan part; supervisor fokus memimpin eksekusi lapangan.</li>
    <li>Manajer produksi bertanggung jawab melepas mesin tepat waktu sesuai jadwal.</li>
    <li>Pimpinan pabrik dan K3 menyetujui seluruh kebijakan berisiko.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RACI = Responsible, Accountable, Consulted, Informed.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pastikan setiap aktivitas utama hanya memiliki tepat satu pihak Accountable.</li>
    <li>Sosialisasikan matriks peran agar tidak ada lempar tanggung jawab saat terjadi masalah.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk aktivitas &ldquo;pengesahan perubahan strategi RTF&rdquo;, hanya ada tepat 1 peran <em>Accountable</em> (A = Manajer Pabrik/K3), 1 peran <em>Responsible</em> (R = Engineer Perawatan), <em>Consulted</em> (C = Produksi), dan <em>Informed</em> (I = Teknisi).</li>
    <li>Latihan: susun satu baris RACI untuk kegiatan &ldquo;pelaksanaan inspeksi getaran mingguan&rdquo; dan sebutkan siapa pemegang huruf A tunggalnya. (Jawaban: <code>Teknisi PdM = R, Supervisor Perawatan = A, Produksi = C, Manajemen = I</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Menyesuaikan struktur pabrik menengah; organisasi multi-site menyesuaikan hierarkinya.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang kelancaran koordinasi di subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan satu orang merangkap segalanya sebagai planner, eksekutor, sekaligus penanggung jawab darurat.</p>
  </details>
  <details>
  <summary><h3>B. Rapat koordinasi mingguan perawatan dan produksi</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan kesepakatan jadwal yang dihormati bersama [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memimpin rapat penjadwalan mingguan 30 menit yang berujung keputusan konkret [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Agenda sempit: kunci daftar tugas minggu depan, konfirmasi jam henti, dan cek status part.</li>
    <li>Tinjau kepatuhan minggu lalu untuk mengidentifikasi alasan penundaan berulang.</li>
    <li>Hindari rapat berubah menjadi sesi saling menyalahkan atas gangguan masa lalu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Irama mingguan: Bekukan jadwal (schedule freeze) H-3 sebelum pekan kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bawa draf jadwal siap bahas sebelum rapat dimulai.</li>
    <li>Catat kesepakatan slot mesin dan bagikan ke seluruh supervisor shift.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rasio tugas PM selesai tepat waktu terhadap total tugas PM terjadwal pada bulan evaluasi: <code>44 / 50 &times; 100% = 88,0%</code> (di bawah target disiplin 90%).</li>
    <li>Latihan: bila 63 dari 70 perintah inspeksi diselesaikan sesuai jendela toleransi &plusmn;10%, berapa kepatuhan jadwalnya? (Jawaban: <code>63 / 70 &times; 100% = 90,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Manajemen backlog detail dalam aplikasi berada di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung mendongkrak metrik %Planned dari Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengadakan rapat jadwal setiap hari hanya untuk membahas kerusakan yang baru terjadi semalam.</p>
  </details>
  <details>
  <summary><h3>C. Kebijakan suku cadang selaras RTF dan PdM</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan strategi perawatan dengan keputusan stok gudang [S1][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perlakuan pengadaan barang RTF murah dari barang prediktif ber-lead-time lama [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aset RTF mengandalkan ketersediaan part pengganti cepat di gudang.</li>
    <li>Aset PdM memberi waktu jeda untuk memesan barang saat gejala awal muncul.</li>
    <li>Jangan menumpuk barang mahal di gudang jika tidak mendukung risiko Tier A.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selaras stok: RTF → stok siap pakai; PdM → pesan sesuai jendela P-F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cocokkan lead time pemasok dengan panjang interval P-F komponen kritis.</li>
    <li>Tetapkan tanda stok pengaman khusus bagi komponen Tier A ber-lead-time panjang.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pompa PdM memiliki interval P-F 21 hari, sedangkan <em>lead time</em> pemasok bantalan adalah 30 hari. Karena <code>lead time (30 hari) &gt; P-F (21 hari)</code>, gudang wajib menyimpan stok pengaman minimal 1 set lokal.</li>
    <li>Latihan: tentukan apakah stok lokal wajib disimpan untuk komponen dengan P-F 45 hari dan <em>lead time</em> impor 60 hari, serta hitung defisit harinya. (Jawaban: wajib stok lokal; defisit <code>60 - 45 = 15 hari</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan EOQ dan tata letak gudang berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat efektivitas rencana MTTR Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memangkas seluruh stok suku cadang kritis demi mengejar pengurangan modal kerja jangka pendek.</p>
  </details>
  <details>
  <summary><h3>D. Pengembangan kompetensi dasar tim perawatan</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan keterampilan personel agar selaras dengan evolusi strategi [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rencana pelatihan bertahap bagi teknisi, planner, dan insinyur [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknisi lapangan butuh penguatan pelumasan presisi, pembacaan alat ukur, dan pencatatan angka.</li>
    <li>Planner butuh keterampilan estimasi waktu, penyusunan paket kerja, dan manajemen backlog.</li>
    <li>Insinyur butuh dasar analisis pola kegagalan, RCA, dan kelayakan biaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks kompetensi: Keterampilan Saat Ini vs Target Peta Jalan 12–24 Bulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi celah keterampilan paling menghambat fase transformasi aktif.</li>
    <li>Utamakan pelatihan praktis di samping mesin (on-the-job) ketimbang ceramah teori semata.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: program pelatihan dasar pengoperasian kamera termal untuk 4 teknisi senilai Rp8 juta memampukan tim memeriksa 30 panel listrik/bulan tanpa jasa konsultan luar Rp6 juta/kunjungan (balik modal dalam <code>8 / 6 = 1,33 bulan</code>).</li>
    <li>Latihan: hitung waktu balik modal pelatihan Rp12 juta jika menggantikan biaya jasa inspeksi luar Rp3 juta/bulan. (Jawaban: <code>12 / 3 = 4,0 bulan</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci kurikulum sertifikasi profesional tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penggerak sumber daya manusia peta jalan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli peralatan baru tanpa menyediakan waktu belajar bagi pemakainya.</p>
  </details>
  <details>
  <summary><h3>E. Tinjauan manajemen bulanan untuk menjaga momentum</h3></summary>
  <p><strong>Catatan:</strong> Memastikan komitmen pimpinan tetap terjaga sepanjang perjalanan transformasi [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan laporan kinerja bulanan satu halaman yang mendorong keputusan nyata [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tampilkan maksimal 5 indikator inti: %Planned, MTBF, PM compliance, biaya lembur, dan status Tier A.</li>
    <li>Angkat hanya 2–3 hambatan lintas fungsi yang memerlukan keputusan manajemen.</li>
    <li>Catat tindak lanjut dan tinjau kembali statusnya di bulan berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan ringkas eksekutif: Tren Angka + Aset Bermasalah + Keputusan Dibutuhkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan angka bulan ini terhadap baseline awal dan target fase aktif.</li>
    <li>Sertakan satu kisah sukses pencegahan agar dukungan moral tetap kuat.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rapat tinjauan manajemen bulanan berdurasi 45 menit mengevaluasi 4 angka utama: <code>%Planned = 72%</code>, <code>MTBF = 480 jam</code>, <code>PM Compliance = 92%</code>, dan lembur <code>Rp9 juta</code> (di bawah plafon Rp12 juta).</li>
    <li>Latihan: sebutkan 4 metrik inti yang wajib masuk halaman pertama laporan rapat bulanan dan hitung sisa plafon lembur bila realisasi Rp8,5 juta dari anggaran Rp12 juta. (Jawaban: <code>%Planned, MTBF, PM Compliance, biaya lembur</code>; sisa plafon <code>Rp3,5 juta</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Format presentasi menyesuaikan preferensi masing-masing manajemen.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar kontrol kualitas dan audit di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan puluhan halaman tabel data mentah tanpa meminta keputusan konkret.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Audit Efektivitas Strategi dan Pengendalian Risiko</h2></summary>
<p><strong>Catatan:</strong> Memastikan kebijakan perawatan tetap akurat, disiplin, dan bebas kemunduran menuju mode reaktif [S3][S4].</p>


  <details>
  <summary><h3>A. Daftar periksa audit kebijakan perawatan pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menilai kesesuaian antara dokumen strategi di atas kertas dan kenyataan di lantai kerja [S1][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan audit internal ringkas atas implementasi MPM dan daftar RTF [S6].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa apakah 100% aset Tier A memiliki strategi aktif dan terpantau.</li>
    <li>Periksa bahwa seluruh keputusan RTF memiliki catatan persetujuan resmi.</li>
    <li>Cocokkan sampel jadwal kerja aktual terhadap tugas yang tertera di matriks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kepatuhan kebijakan = jumlah sampel sesuai standar / total sampel audit × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil sampel acak minimal 10% aset Tier A dan 10% aset RTF untuk pemeriksaan fisik.</li>
    <li>Wawancarai teknisi pelaksana untuk memastikan mereka memahami tujuan tugasnya.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dalam audit triwulanan atas 20 aset sampel Tier A, 18 aset telah sesuai standar matriks kebijakan dan 2 pompa baru belum masuk matriks. Skor kepatuhan kebijakan adalah <code>18 / 20 &times; 100% = 90,0%</code>.</li>
    <li>Latihan: bila pada audit berikutnya ditemukan 27 aset patuh dari 30 sampel Tier A, berapa persentase kepatuhannya dan berapa aset yang harus ditutup temuan? (Jawaban: <code>27 / 30 &times; 100% = 90,0%</code>; 3 aset perlu tindak lanjut).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Audit internal manajemen perawatan, bukan sertifikasi eksternal resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung mekanisme pengesahan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan sistem sudah berjalan sempurna hanya karena file matriks sudah selesai dibuat.</p>
  </details>
  <details>
  <summary><h3>B. Mendeteksi gejala kemunduran (backsliding) ke mode reaktif</h3></summary>
  <p><strong>Catatan:</strong> Menangkap tanda peringatan dini ketika disiplin pencegahan mulai melemah [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali indikator perubahan perilaku sebelum angka downtime kembali melonjak [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Backlog tugas pencegahan mulai menua tanpa jadwal penyelesaian.</li>
    <li>Jam lembur darurat merangkak naik dua bulan berturut-turut.</li>
    <li>Rapat koordinasi mingguan mulai sering dibatalkan dengan alasan sibuk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda bahaya dini: Penurunan %Planned > 10% atau pembatalan slot PM berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pantau indikator mingguan sederhana alih-alih menunggu laporan tahunan.</li>
    <li>Lakukan koreksi langsung bersama pimpinan produksi saat gejala awal terlihat.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila <code>%Planned</code> turun dari 72% pada kuartal lalu menjadi 60% pada kuartal ini, terjadi penurunan <code>72 - 60 = 12 poin persen</code> (melewati ambang batas 10%), sehingga wajib memicu eskalasi rapat tinjauan manajemen.</li>
    <li>Latihan: cek apakah penurunan <code>%Planned</code> dari 68% menjadi 61% melewati ambang eskalasi &gt; 10 poin persen. (Jawaban: turun <code>7 poin persen</code>; belum melewati ambang eskalasi merah, namun tetap dipantau sebagai peringatan dini).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manajemen krisis fasilitas total.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kestabilan jangka panjang dari Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penundaan satu dua jadwal PM sebagai hal biasa tanpa mencatat risikonya.</p>
  </details>
  <details>
  <summary><h3>C. Tinjauan empat pertanyaan untuk memangkas PM</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jadwal tetap ramping dan tepat sasaran dari waktu ke waktu [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan evaluasi rutin tugas PM berdasarkan empat pertanyaan penyaring [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode kegagalan apa yang dicegah atau dideteksi tugas ini?</li>
    <li>Apakah tugas ini pernah menemukan masalah nyata dalam riwayatnya?</li>
    <li>Apakah kerusakan tetap terjadi di antara dua jadwal pelaksanaan?</li>
    <li>Dapatkah pemantauan kondisi menggantikan penggantian kalender?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat filter evaluasi tugas PM berkala [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji minimal lima tugas PM berbiaya atau berdurasi paling besar tiap kuartal.</li>
    <li>Modifikasi, gabungkan, atau alihkan ke CBM bila jawaban menunjukkan ketidakefektifan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: evaluasi tugas PM &ldquo;bongkar pompa air bersih tiap 6 bulan&rdquo; (4 jam/kali) terhadap 4 pertanyaan: (1) apakah terkait pola keausan? Tidak (pola E); (2) apakah mendeteksi gejala awal? Tidak; (3) apakah lebih murah dari perbaikan? Tidak; (4) apakah ada risiko K3 jika diganti CBM? Tidak. Hasil: <strong>hapus bongkar rutin, ganti inspeksi getaran</strong>.</li>
    <li>Latihan: terapkan 4 pertanyaan untuk tugas &ldquo;ganti lampu indikator panel tiap 3 bulan&rdquo; (Rp250 ribu/setahun, aman K3, tak berdampak produksi). (Jawaban: jawaban keempat pertanyaan mengarah ke pencabutan PM; pindahkan ke <strong>RTF sah</strong>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pengambilan keputusan akhir tetap melibatkan pertimbangan keselamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan disiplin PMO dari Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Takut menghapus tugas PM kuno karena khawatir disalahkan jika suatu hari mesin rusak.</p>
  </details>
  <details>
  <summary><h3>D. Audit kualitas pencatatan data di sisi mesin</h3></summary>
  <p><strong>Catatan:</strong> Memastikan angka yang dipakai menganalisis tren bebas dari data asal-asalan [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola pencatatan palsu dan memperbaikinya lewat supervisi yang mendukung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulir yang diisi di akhir shift dari ingatan rawan memuat angka tebakan.</li>
    <li>Deretan angka identik sempurna berminggu-minggu sering menandakan salin-tempel.</li>
    <li>Data yang buruk menyesatkan perhitungan MTBF maupun proyeksi RUL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat data sah: Dibaca di sisi mesin + Ada satuan + Tercatat stempel waktu [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lakukan uji silang antar-shift untuk mendeteksi angka konstan mencurigakan (indikasi salin-tempel atau entri tanpa pengukuran lapangan).</li>
    <li>Periksa tanggal kalibrasi instrumen ukur dan deviasi pembacaan antar-operator terhadap standar kualitas data ISO 14224 [S4].</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari pembacaan getaran 5 hari berturut-turut pada pompa #03 (<code>2,10; 2,10; 2,10; 2,10; 2,10 mm/s</code>) dengan simpangan baku <code>0,00</code>, terdeteksi anomali data salin-tempel antar-shift yang wajib diverifikasi di lapangan.</li>
    <li>Latihan: periksa deret suhu bantalan 5 shift berikut: <code>62, 64, 63, 62, 62</code> vs <code>65, 65, 65, 65, 65 &deg;C</code>; manakah yang wajib diaudit indikasi salin-tempel dan berapa rentang (<em>range</em>) masing-masing? (Jawaban: deret kedua memiliki rentang <code>0 &deg;C</code> sehingga wajib diaudit; deret pertama wajar dengan rentang <code>2 &deg;C</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit forensik keamanan siber basis data.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin mutu masukan bagi keputusan PdM di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memarahi teknisi saat melaporkan anomali sehingga muncul kebiasaan menutup-nutupi angka buruk.</p>
  </details>
  <details>
  <summary><h3>E. Tindakan korektif atas ketidaksesuaian strategi</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus audit dengan perubahan nyata pada matriks kebijakan [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan langkah perbaikan cepat ketika strategi terbukti tidak cocok di lapangan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika aset RTF ternyata menimbulkan gangguan produksi mahal, naikkan segera ke TBM atau CBM.</li>
    <li>Jika aset TBM gagal secara acak, evaluasi perpindahan menuju pemantauan kondisi.</li>
    <li>Catat tanggal dan alasan setiap perbaikan strategi untuk pelajaran tim.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus perbaikan: Temukan deviasi → Analisis penyebab → Revisi MPM → Verifikasi ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Beri batas waktu dan pemilik jelas bagi setiap temuan audit kebijakan.</li>
    <li>Tinjau ulang efektivitas strategi baru pada periode audit berikutnya.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: tinjauan tahunan mengevaluasi 25 aset Tier A dan menemukan 3 unit berubah fungsi menjadi beban ganda sehingga skor kekritisannya wajib dihitung ulang (tingkat perubahan <code>3 / 25 &times; 100% = 12,0%</code>).</li>
    <li>Latihan: dari 40 unit aset dalam tinjauan tahunan, 6 unit mengalami perubahan jadwal operasi &gt; 20%. Berapa persen populasi yang wajib dinilai ulang? (Jawaban: <code>6 / 40 &times; 100% = 15,0%</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup investigasi hukum klaim asuransi kerusakan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kontrol mutu sebelum sintesis akhir di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil audit di laci arsip tanpa menindaklanjuti satu pun revisi kebijakan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Praktis dan Daftar Periksa Siap Terap</h2></summary>
<p><strong>Catatan:</strong> Merangkum prinsip inti evolusi strategi perawatan beserta alat bantu ringkas untuk mulai diterapkan hari ini [S1][S2][S4].</p>


  <details>
  <summary><h3>A. Tujuh prinsip inti evolusi strategi perawatan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan gagasan utama EN 13306, Nowlan & Heap, dan ISO 17359 dalam tujuh kaidah kerja [S1][S2][S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengingat dan mengomunikasikan fondasi strategi perawatan modern secara padat [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pahami definisi baku agar tim berbicara dalam satu bahasa teknis.</li>
    <li>Ingat mayoritas kegagalan kompleks tidak berpola keausan usia sederhana.</li>
    <li>RTF adalah strategi sah bila aman, terlihat, murah, dan disetujui tertulis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tujuh kaidah: Bahasa baku, Bukti pola A–F, Kekritisan dulu, RTF sah, Disiplin data, Strategi hibrida, Perbaikan berkelanjutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan tujuh kaidah ini sebagai penyaring cepat saat meninjau usulan program perawatan baru.</li>
    <li>Evaluasi bagian mana dari ketujuh kaidah yang paling lemah di fasilitas Anda.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: ringkasan satu halaman (1 tabel 6 kolom) memperlihatkan pemetaan 10 aset utama pabrik: 3 PdM, 3 CBM, 2 PM, dan 2 RTF sah, memangkas waktu sosialisasi ke manajemen menjadi 15 menit.</li>
    <li>Latihan: jika satu lini memiliki 20 aset dengan rasio 20% PdM, 30% CBM, 30% PM, dan 20% RTF, hitung jumlah aset per strategi. (Jawaban: <code>4 PdM, 6 CBM, 6 PM, 4 RTF</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan akhir; detail tiap kaidah merujuk kembali ke Bab 1 hingga Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh rangkaian 19 bab Buku 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar tren istilah populer tanpa memegang prinsip dasar keandalan aset.</p>
  </details>
  <details>
  <summary><h3>B. Panduan templat ringkas maintenance policy matrix</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format siap pakai bagi tim yang ingin menyusun matriks pertamanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi langsung tabel kebijakan perawatan dasar untuk satu lini produksi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dengan 10 kolom ringkas yang mudah diisi menggunakan spreadsheet standar.</li>
    <li>Sertakan kolom pengesahan dan tanggal tinjauan ulang agar tetap terkendali.</li>
    <li>Isi dahulu 20 aset teratas sebelum memperluas ke seluruh pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur minimum: ID Aset, Nama, Tier, Mode Dominan, Pola A–F, Strategi, Trigger, PIC, Pengesah, Tanggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Salin templat ke lembar kerja bersama tim perawatan dan produksi.</li>
    <li>Lengkapi satu unit mesin percontoh hingga seluruh kolom terisi jelas.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada simulasi pengalihan 5 aset kritis, jika rata-rata waktu diagnosa awal turun dari 4,0 jam menjadi 1,5 jam, terdapat penghematan <code>2,5 jam &times; 5 aset = 12,5 jam/kejadian</code>.</li>
    <li>Latihan: hitung penghematan jam tahunan pada 8 aset bila masing-masing mengalami 2 kali gangguan/tahun dan waktu inspeksi turun 0,75 jam per gangguan. (Jawaban: <code>8 &times; 2 &times; 0,75 = 12 jam/tahun</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Format dapat disesuaikan bila kelak diimpor ke CMMS (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menghidupkan konsep Bab 10–11 secara langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat templat terlalu rumit berisi 40 kolom sehingga tak pernah selesai diisi.</p>
  </details>
  <details>
  <summary><h3>C. Sepuluh tanda pabrik terjebak over-maintenance TBM</h3></summary>
  <p><strong>Catatan:</strong> Daftar cek cepat untuk mendeteksi pemborosan jadwal berbasis kalender [S2][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah sumber daya tim sedang terkuras oleh perawatan preventif berlebihan [S6].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembongkaran berkala sering memicu masalah baru di pekan pertama pasca-servis.</li>
    <li>Sebagian besar komponen yang diganti terjadwal tampak masih seperti baru.</li>
    <li>Lembar cek penuh centang 'OK' tanpa pernah menemukan penyimpangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator over-maintenance: Rasio temuan mendekati nol + Risiko infant mortality naik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tandai setiap poin yang terasa relevan dengan kondisi nyata bengkel.</li>
    <li>Bila ≥ 3 poin terpenuhi, jalankan tinjauan empat pertanyaan Bab 18 subbab C.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: penggantian bantalan motor tiap 6 bulan tanpa pernah ditemukan cacat aus selama 6 tahun (<code>12 kali ganti &times; Rp400 ribu = Rp4,8 juta</code> terbuang ditambah 24 jam henti) merupakan bukti nyata <em>over-maintenance</em>.</li>
    <li>Latihan: hitung total biaya part terbuang bila 5 pompa menjalani ganti seal tahunan Rp600 ribu selama 4 tahun padahal 80% seal lama masih layak pakai. (Jawaban: <code>5 &times; 4 &times; Rp600 ribu &times; 0,80 = Rp9,6 juta</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Penilaian awal kualitatif sebelum audit detail.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan pelajaran Bab 2 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh tanda tersebut sebagai bukti tim perawatan sangat rajin.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa pengesahan kebijakan RTF</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada aset berbahaya yang keliru dibiarkan rusak hingga mati [S1][S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi keamanan setiap usulan RTF sebelum ditandatangani pimpinan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji silang dokumen pengesahan terhadap perubahan beban produksi, revisi SOP keselamatan, atau modifikasi jalur proses terbaru.</li>
    <li>Audit langsung kesiapan stok suku cadang fisik di gudang lokal dan ketersediaan alat tukar cepat sebelum tanda tangan akhir diberikan.</li>
    <li>Simulasikan skenario batas (<em>edge case</em>) di mana kegagalan terjadi pada jam malam/libur nasional tanpa teknisi spesialis bertugas [S6].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat wajib lulus: Aman ∧ Terlihat ∧ Murah ∧ Tersedia Part ∧ Disetujui Tertulis [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Verifikasi kasus batas (<em>edge case</em>) di lapangan: aset beroperasi di area bertekanan tinggi, limbah B3, atau memiliki <em>lead time</em> suku cadang impor &gt; 4 minggu.</li>
    <li>Pastikan kelima syarat dasar pengesahan RTF pada <strong>Bab 4C–4D</strong> telah dicentang dan ditandatangani pemilik proses sebelum aset masuk kategori RTF sah [S1][S6].</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: uji kasus batas sebelum tanda tangan RTF pada kipas ventilasi gudang menunjukkan <em>lead time</em> motor pengganti impor 35 hari, sedangkan toleransi henti operasional hanya 3 hari (defisit <code>32 hari</code>), sehingga status RTF ditolak sampai stok lokal tersedia.</li>
    <li>Latihan: tentukan apakah aset boleh ditandatangani sebagai RTF bila toleransi henti 2 hari dan <em>lead time</em> suku cadang lokal 1 hari (aman K3, lingkungan, dan biaya). (Jawaban: boleh disahkan karena <code>lead time (1 hari) &le; toleransi henti (2 hari)</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Persetujuan akhir mengikuti kebijakan keselamatan internal perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci keamanan keputusan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui RTF secara massal tanpa memeriksa kemungkinan kerusakan merambat ke komponen mahal lainnya.</p>
  </details>
  <details>
  <summary><h3>E. Rencana aksi 30 hari pertama pasca-membaca Buku 21</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan langkah konkret sederhana yang langsung dapat dijalankan minggu ini [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar empat langkah mingguan awal untuk memulai evolusi strategi perawatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Minggu 1: kumpulkan daftar aset satu lini dan rekap kerusakan tiga bulan terakhir.</li>
    <li>Minggu 2: hitung rasio kerja terencana dan skor kekritisan 10 aset teratas.</li>
    <li>Minggu 3: tandai kandidat RTF sah serta usulkan satu jendela henti terencana.</li>
    <li>Minggu 4: rapikan satu contoh maintenance policy matrix dan presentasikan ke pimpinan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip mulai cepat: Kecil, terukur, selesai dalam 30 hari di satu area percontohan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pilih satu lini yang paling terasa manfaatnya bila waktu henti berhasil ditekan.</li>
    <li>Catat seluruh hasil awal untuk melangkah mantap ke Buku 22, 24, atau 25.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rencana aksi 30 hari mengalokasikan 40 jam kerja: Minggu 1 sensus &amp; label 10 aset (10 jam), Minggu 2 skor kekritisan (10 jam), Minggu 3 susun draf MPM 1 halaman (12 jam), Minggu 4 tinjauan manajemen &amp; tanda tangan (8 jam).</li>
    <li>Latihan: hitung total jam rencana aksi 4 minggu jika masing-masing minggu dialokasikan 8, 6, 10, dan 4 jam. (Jawaban: <code>8 + 6 + 10 + 4 = 28 jam/bulan</code>).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Panduan praktis penutup; tidak menggantikan pendampingan implementasi khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 21 menuju produksi naskah lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda tindakan awal sambil menunggu kondisi pabrik menjadi sempurna terlebih dahulu [S5].</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Primer</h2></summary>
<ul>
  <li><strong>[S1]</strong> CEN. (2017). <em>EN 13306:2017 — Maintenance — Maintenance terminology</em>. European Committee for Standardization (CEN), Brussels (klasifikasi perawatan korektif segera/tertunda, preventif <em>predetermined</em>, berbasis kondisi, dan prediktif). Ringkasan teknis pendamping: <a href="https://freemaint.com/academy/preventive-maintenance-training/types-of-maintenance">https://freemaint.com/academy/preventive-maintenance-training/types-of-maintenance</a>.</li>
  <li><strong>[S2]</strong> Nowlan, F. S., &amp; Heap, H. F. (1978). <em>Reliability-Centered Maintenance</em> (Laporan US Department of Defense / DTIC No. AD-A066579; Exhibit 2.13: enam pola kegagalan kondisional A–F; ~11% terkait usia vs ~89% tanpa zona keausan). Ringkasan teknis pendamping: <a href="https://reliamag.com/topics/guides/six-failure-patterns-nowlan-heap">https://reliamag.com/topics/guides/six-failure-patterns-nowlan-heap</a>.</li>
  <li><strong>[S3]</strong> ISO. (2018). <em>ISO 17359:2018 — Condition monitoring and diagnostics of machines — General guidelines</em>. International Organization for Standardization (ISO), Jenewa (audit peralatan, analisis biaya-manfaat, prosedur CBM/PdM).</li>
  <li><strong>[S4]</strong> ISO. (2016). <em>ISO 14224:2016 — Collection and exchange of reliability and maintenance data for equipment</em> (edisi ke-3, ISO/TC 67). Informasi resmi komite teknis ISO: <a href="https://committee.iso.org/sites/tc67/home/news/content-left-area/publications/in-person-course-on-iso-14224-7.html">https://committee.iso.org/sites/tc67/home/news/content-left-area/publications/in-person-course-on-iso-14224-7.html</a>.</li>
  <li><strong>[S5]</strong> ISO. (2024). <em>ISO 55000:2024 — Asset management — Vocabulary, overview and principles</em> (ISO/TC 251). Halaman resmi proyek terbitan ISO: <a href="https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html">https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html</a>.</li>
  <li><strong>[S6]</strong> Moubray, J. (1997). <em>Reliability-Centered Maintenance (RCM II)</em> (edisi ke-2). New York: Industrial Press (landasan evaluasi konsekuensi kegagalan, kelayakan teknis tugas preventif, dan tata kelola <em>run-to-failure</em>).</li>
</ul>
</details>
