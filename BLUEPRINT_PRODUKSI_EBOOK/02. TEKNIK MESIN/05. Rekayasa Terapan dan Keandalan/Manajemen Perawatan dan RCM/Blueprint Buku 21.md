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
  <p>Pembaca mampu membedakan kontribusi perawatan terhadap keselamatan, mutu produk, dan kapasitas tersedia pabrik [S1][S4].</p>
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
    <li>Contoh: ganti oli tiap 4.000 jam tetaplah predetermined (bukan CBM); ganti filter saat beda tekanan tinggi adalah CBM; ganti bantalan pada pekan ke-32 berdasar tren getaran adalah PdM [S1].</li>
    <li>Latihan: beri label yang tepat untuk empat tugas kompresor udara.</li>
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
    <li>Generasi awal hanya memperbaiki aset saat benar-benar patah.</li>
    <li>Era preventif memperkenalkan overhaul berkala berdasar jam kerja.</li>
    <li>Era modern memadukan pemantauan kondisi, keandalan, dan eliminasi akar masalah.</li>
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
    <li>Contoh: pabrik yang masih memiliki 70% kerja darurat perlu stabilisasi preventif sebelum membeli sensor daring mahal.</li>
    <li>Latihan: petakan posisi tiga bengkel berbeda pada spektrum evolusi.</li>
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
    <li>Contoh: seal mekanik fluida abrasif atau sabuk penggerak di beban stabil sering menunjukkan pola B [S5].</li>
    <li>Latihan: jelaskan kapan overhaul terjadwal layak dipertimbangkan pada pola A dan B.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Proporsi angka merujuk studi klasik aviasi 1978; wajib diverifikasi terhadap data pabrik masing-masing [S2].</p>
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
    <li>Contoh: modul elektronik kendali motor kerap menampilkan pola F, sehingga menggantinya tiap dua tahun tidak mengurangi risiko rusak [S2].</li>
    <li>Latihan: pilih dua aset di tempat kerja yang paling dekat dengan pola E.</li>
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
    <li>Contoh: pompa yang dibongkar rutin tiap tahun justru bocor di pekan kedua akibat goresan halus pada permukaan seal baru.</li>
    <li>Latihan: sebutkan tiga cara menekan cacat saat perawatan bantalan besar.</li>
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
    <li>Contoh: saringan udara dipantau beda tekannya (CBM), bukan diganti buta saat baru setengah kotor.</li>
    <li>Latihan: jodohkan enam kasus kerusakan berbeda dengan strategi paling masuk akal.</li>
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
  <p>MTBF = jam jalan / jumlah gagal; MTTR = jam henti perbaikan / jumlah gagal; A_i = MTBF / (MTBF + MTTR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung total jam operasi bersih dan pisahkan dari jam libur terencana.</li>
    <li>Hitung A_i sebelum dan sesudah penerapan strategi baru pada aset yang sama.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: transisi strategi menaikkan MTBF dari 240 ke 600 jam dan menurunkan MTTR dari 6 ke 4 jam sehingga A_i melonjak dari 97,56% menjadi 99,34% [S4].</li>
    <li>Latihan: hitung A_i bila MTBF = 300 jam dan MTTR = 10 jam.</li>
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
  <p>Pembaca mampu menghitung persentase kerja terencana untuk melacak progres meninggalkan mode firefighting.</p>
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
    <li>Contoh: dari 1.000 jam teknisi bulan ini, 720 jam adalah perbaikan darurat sehingga %Planned baru 28%.</li>
    <li>Latihan: hitung jam kerja darurat maksimum agar pabrik mencapai %Planned ≥ 70%.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengukur porsi waktu kerja; tidak menggantikan indikator kualitas eksekusi [S4].</p>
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
    <li>Contoh: PM compliance mencapai 96% tetapi motor pompa tetap sering macet; hal ini menandakan metode inspeksi perlu diperbaiki [S4].</li>
    <li>Latihan: ajukan dua metrik pendamping agar PM compliance tidak memicu kerja formalitas.</li>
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
  <p>Pembaca mampu menghitung biaya perawatan per unit produksi dan terhadap nilai penggantian aset (RAV).</p>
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
    <li>Contoh: biaya perawatan naik 8% namun downtime turun drastis hingga output melonjak 20%, maka biaya per ton justru turun 10%.</li>
    <li>Latihan: hitung apakah pemotongan anggaran pelumasan benar-benar menghemat total biaya pabrik.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan akuntansi biaya manufaktur atau depresiasi fiskal [S4].</p>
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
  <p>Pembaca mampu menunjukkan jalur pengaruh perubahan strategi perawatan terhadap nilai OEE secara ringkas.</p>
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
    <li>Contoh: lini ber-Availability 85%, Performance 90%, dan Quality 96% memperoleh OEE 73,44%; menaikkan Availability ke 92% mengangkat OEE ke 79,49%.</li>
    <li>Latihan: jelaskan mengapa OEE tinggi tetap harus diperiksa bersama biaya lembur perawatan.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Rujukan ringkas saja; implementasi penuh OEE dimiliki Buku 25 [S4].</p>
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
  <p>Pembaca mampu menyusun taksiran konservatif total biaya satu kejadian kerusakan mendadak.</p>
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
    <li>Contoh: henti darurat 4,5 jam pada lini bernilai Rp12 juta/jam ditambah lembur dan part Rp8 juta menghabiskan Rp62 juta, berbanding Rp15 juta bila dikerjakan saat jendela henti.</li>
    <li>Latihan: hitung rasio biaya pada mesin bantu berbiaya henti Rp500 ribu/jam.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Angka kerugian bersifat ilustratif; gunakan data akuntansi biaya internal pabrik [S1].</p>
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
    <li>Contoh: tim beranggotakan 8 orang membagi 2 teknisi khusus untuk fokus inspeksi pencegahan sambil 6 lainnya menangani gangguan.</li>
    <li>Latihan: identifikasi dua kebiasaan rapat pagi yang justru melanggengkan mode reaktif.</li>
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
    <li>Contoh: lampu indikator panel yang putus mudah terlihat, aman, dan murah diganti sehingga sangat layak RTF [S1].</li>
    <li>Latihan: uji kelayakan RTF untuk katup pengaman boiler dan lampu lorong gudang cadangan.</li>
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
    <li>Contoh: catatan resmi 'Pompa transfer non-kritis B-04 diizinkan RTF karena unit ganda B-05 otomatis siaga' [S1].</li>
    <li>Latihan: buat satu paragraf justifikasi RTF untuk kipas ventilasi toilet pabrik.</li>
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
  <p>Pembaca mampu menentukan jumlah stok minimum dan penempatan lokal komponen RTF.</p>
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
  <p>Optimasi stok EOQ gudang lengkap berada di luar lingkup buku ini [S1].</p>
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
    <li>Contoh: bola lampu non-produksi, saringan debu kasar dengan dua unit paralel, dan pompa penguras air hujan musiman.</li>
    <li>Latihan: pilih lima item di area kerja Anda yang layak RTF agar teknisi fokus ke mesin utama.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tetap wajib dievaluasi ulang bila fungsi alat dinaikkan menjadi jalur kritis [S1].</p>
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
    <li>Contoh: pelumasan bantalan jalan kontinu mengikuti jam jalan, sedangkan pengecatan ulang anti-karat rangka luar mengikuti kalender.</li>
    <li>Latihan: tentukan pemicu paling adil bagi mesin cetak yang kadang libur dua minggu.</li>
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
    <li>Contoh: ubah 'cek filter udara' menjadi 'ukur beda tekanan masuk-keluar filter udara dengan manometer; batas < 1,5 kPa' [S4].</li>
    <li>Latihan: tulis ulang tiga instruksi PM samar menjadi instruksi presisi.</li>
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
  <p>Pembaca mampu menyelaraskan jadwal penghentian terencana dengan pergantian produk atau akhir pekan [S4].</p>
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
    <li>Contoh: menyatukan pembersihan nozel, ganti oli gearbox, dan cek sabuk dalam satu henti 3 jam tiap pergantian shift Sabtu [S4].</li>
    <li>Latihan: rancang agenda koordinasi singkat 20 menit antara planner dan supervisor lini.</li>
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
    <li>Mayoritas mode kegagalan kompleks bersifat acak dan tidak merespons jadwal tetap [S2].</li>
    <li>Overhaul terlalu sering memicu cacat pemasangan ulang (infant mortality).</li>
    <li>Tugas tanpa hasil temuan selama bertahun-tahun adalah kandidat kuat pemangkasan.</li>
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
    <li>Contoh: membongkar gearbox besar tiap tahun padahal hasil oli selalu bersih justru berisiko memasukkan kotoran [S5].</li>
    <li>Latihan: identifikasi satu tugas PM rutin di pabrik Anda yang layak dievaluasi ulang.</li>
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
    <li>Contoh: mengganti cartridge filter udara hanya saat indikator beda tekanan menyentuh 2,0 kPa, bukan berdasar kalender [S1].</li>
    <li>Latihan: sebutkan dua contoh CBM sederhana yang tidak memerlukan sensor daring.</li>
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
  <p>Pembaca mampu menghitung frekuensi inspeksi aman berdasarkan perkiraan interval P-F.</p>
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
    <li>Contoh: bila suara kasar bantalan biasanya berubah menjadi macet dalam 4 pekan, inspeksi tiap 2 pekan memberi minimal satu peluang deteksi aman.</li>
    <li>Latihan: jelaskan risiko bila interval inspeksi lebih panjang dari interval P-F.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Nilai P-F sangat bergantung jenis mesin dan metode deteksi yang dipakai [S1][S3].</p>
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
  <p>Pembaca mampu menyusun batas hijau, kuning (warning), dan merah (alarm) lengkap dengan tindakan masing-masing.</p>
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
    <li>Contoh: suhu bantalan motor < 65 °C normal, 65–75 °C jadwalkan cek pelumas, dan > 80 °C siapkan penghentian aman.</li>
    <li>Latihan: rancang tiga zona ambang beserta responsnya untuk tekanan oli hidrolik.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan manual pengaturan nilai trip relay proteksi listrik [S1][S3].</p>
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
  <p>Pembaca mampu merancang daftar cek pancaindra ringkas yang mudah dikerjakan saat awal shift [S4].</p>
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
    <li>Contoh: operator mendeteksi rembesan oli baru pada kaca pengintai pompa sehingga perbaikan dilakukan sebelum bantalan kering.</li>
    <li>Latihan: susun 5 butir cek visual harian untuk ruang kompresor pabrik.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan penuh pilar Autonomous Maintenance TPM [S1][S3].</p>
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
    <li>Contoh: catatan tekanan filter yang naik bertahap 0,6 → 0,9 → 1,3 kPa langsung memicu rencana beli filter sebelum tersumbat [S4].</li>
    <li>Latihan: ubah tiga item cek bertanda OK/NOK menjadi item bernilai angka.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan basis data time-series industri bukan fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari CBM menuju PdM di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat angka seragam tiap pekan tanpa benar-benar membaca alat ukur [S4].</p>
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
    <li>Contoh: kenaikan nilai vibrasi yang diproyeksikan menembus ambang bahaya pada pekan ke-32 memungkinkan penggantian bantalan tepat di jadwal henti pekan ke-30 [S1].</li>
    <li>Latihan: jelaskan mengapa satu kali pemeriksaan termografi tahunan belum dapat disebut PdM penuh.</li>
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
    <li>Contoh: gearbox kritis dipantau menggunakan gabungan analisis oli tahunan dan pengukuran getaran bulanan.</li>
    <li>Latihan: pilih satu teknologi paling relevan untuk panel distribusi utama dan pompa air pendingin.</li>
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
    <li>Contoh: motor chiller utama 250 kW layak dipantau berkala tiap bulan, sedangkan kipas toilet kecil cukup masuk daftar RTF.</li>
    <li>Latihan: susun alasan mengapa tidak semua mesin perlu sensor getaran daring permanen.</li>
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
  <p>RUL ≈ (X_limit − X_now) / (dX/dt) untuk pendekatan laju linear konservatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung laju kenaikan rata-rata antar-pengukuran terbaru pada kondisi operasi serupa.</li>
    <li>Gunakan faktor aman konservatif agar perbaikan dijadwalkan sebelum batas benar-benar tercapai.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: jika nilai keausan meningkat stabil 0,4 unit/minggu dari posisi 6,0 menuju batas 10,0, sisa umur linear sekitar 10 minggu; rencanakan tindakan di minggu ke-6 hingga ke-8.</li>
    <li>Latihan: jelaskan mengapa laju kerusakan bantalan jarang selalu lurus sempurna.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan intuitif rekayasa; tidak membahas pemodelan prognostik jaringan saraf [S1][S3].</p>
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
  <p>Pembaca mampu membangun alur singkat dari peringatan tren menuju kesiapan part dan jadwal shutdown.</p>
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
    <li>Contoh: peringatan ketidaksejajaran poros dari tim getaran langsung diterjemahkan menjadi jadwal penyelarasan saat libur akhir pekan.</li>
    <li>Latihan: tulis tiga akibat jika laporan PdM bulanan hanya diarsipkan di surel.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Integrasi otomatis ke modul work order CMMS berada di Buku 24 [S1][S3].</p>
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
  <p>Pembaca mampu membedakan tindakan mendeteksi titik P dari tindakan menghilangkan penyebab munculnya P.</p>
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
    <li>Contoh: alih-alih terus memprediksi kapan bantalan akan rusak akibat air masuk, pasang segel penahan air dan pelindung percikan permanen.</li>
    <li>Latihan: bedakan satu contoh tindakan PdM versus proaktif pada kompresor.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep strategi; metode statistik eksperimen lanjutan di luar cakupan buku [S2][S5].</p>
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
  <p>Pembaca mampu menggunakan pendekatan sederhana 5-Why untuk menelusuri penyebab fisik hingga sistemik.</p>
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
    <li>Contoh: pompa bocor berulang → seal retak → poros bergetar → dudukan retak → tidak ada protokol cek torsi pondasi.</li>
    <li>Latihan: lakukan analisis 5-Why ringkas untuk lampu kerja yang sering mati.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan penuh metodologi investigasi kecelakaan kerja forensik [S2][S5].</p>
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
  <p>Pembaca mampu merangkum daftar kebutuhan keterrawatan ke dalam spesifikasi pembelian mesin baru.</p>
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
    <li>Contoh: mewajibkan kaca pengintai oli dan keran sampel terpasang standar pada seluruh gearbox baru di atas 15 kW.</li>
    <li>Latihan: sebutkan tiga masalah desain yang paling sering menyulitkan pekerjaan inspeksi harian.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Negosiasi harga kontrak pembelian bukan bagian dari buku ini [S2][S5].</p>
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
  <p>Pembaca mampu mengenali kebiasaan produksi yang diam-diam mempercepat kerusakan peralatan.</p>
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
    <li>Contoh: kesepakatan membatasi laju konveyor pada kapasitas nominal memangkas patah rantai bulanan secara drastis.</li>
    <li>Latihan: identifikasi satu kebiasaan kerja cepat yang justru memicu gangguan berulang.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pelatihan teknis operator per mesin mengikuti SOP lini masing-masing [S2][S5].</p>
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
    <li>Contoh: untuk aset non-kritis murah, RTF memiliki nilai ekonomi tertinggi; untuk turbin utama, kombinasi PdM dan proaktif wajib diterapkan.</li>
    <li>Latihan: buat tabel perbandingan 5×4 untuk menjelaskan pilihan strategi kepada manajer pabrik.</li>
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
    <li>Contoh: menambah patroli harian bernilai Rp50 juta/tahun pada mesin yang risiko hentinya hanya Rp10 juta/tahun menggeser pabrik melewati titik optimum.</li>
    <li>Latihan: gambarkan secara verbal letak pabrik breakdown versus pabrik over-maintenance pada kurva.</li>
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
    <li>Contoh: dua bantalan motor sama ukurannya dapat mendapat strategi berbeda bila satu berada di jalur produksi tunggal dan satu lagi di pompa cadangan.</li>
    <li>Latihan: jelaskan mengapa kekritisan sama pentingnya dengan pola kegagalan.</li>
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
    <li>Contoh: pabrik menengah sering memulai dengan menyewa konsultan getaran bulanan sebelum membeli alat analisis sendiri.</li>
    <li>Latihan: daftar dua risiko jika membeli alat analisis mahal tanpa melatih penerjemahnya.</li>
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
    <li>Contoh: pada pompa utama 110 kW, oli diganti berdasar analisis (CBM), bantalan dipantau getaran (PdM), kopling diselaraskan presisi (proaktif), dan lampu panel dibiarkan RTF.</li>
    <li>Latihan: susun strategi hibrida 4 komponen untuk satu unit mesin CNC atau konveyor besar.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tetap pada tingkat perancangan kebijakan; bukan instruksi bongkar mekanis [S1][S6].</p>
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
    <li>Contoh: Lini Pengemasan → Sistem Pengisian → Pompa Dosing P-101 → Seal Mekanik.</li>
    <li>Latihan: buat bagan hierarki 4 tingkat untuk utilitas udara tekan atau pendingin.</li>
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
  <p>Pembaca mampu menetapkan skala nilai 1–5 untuk lima dimensi dampak kegagalan.</p>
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
  <p>Manajemen risiko korporat menyeluruh berada di luar lingkup buku ini [S3][S4].</p>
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
  <p>Pembaca mampu menghitung indeks kekritisan sederhana untuk mengurutkan seluruh aset pabrik.</p>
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
    <li>Contoh: pompa ber-konsekuensi 4 dan frekuensi 3 memperoleh CI = 12; kipas bantu ber-konsekuensi 1 dan frekuensi 2 memperoleh CI = 2.</li>
    <li>Latihan: hitung apakah mesin berdampak fatal (5) berfrekuensi langka (1) boleh diperlakukan seperti mesin biasa.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan model probabilistik QRA industri kimia berisiko tinggi [S3][S4].</p>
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
  <p>Pembaca mampu membagi populasi aset ke dalam tiga kelas prioritas dengan perlakuan berbeda.</p>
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
    <li>Contoh: dari 120 mesin pabrik, 18 mesin Tier A menyerap 60% jam perhatian inspeksi prediktif tim.</li>
    <li>Latihan: evaluasi risiko jika 80% aset pabrik diberi label Tier A.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Proporsi dapat bergeser sesuai sifat industri (misal pembangkit atau rumah sakit) [S3][S4].</p>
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
  <p>Pembaca mampu menilai apakah keberadaan unit standby benar-benar menurunkan risiko lini.</p>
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
    <li>Contoh: dua pompa paralel berkapasitas 100% masing-masing dapat menurunkan risiko henti lini dari skor 5 ke skor 2.</li>
    <li>Latihan: sebutkan syarat agar pompa cadangan di gudang dianggap redundansi nyata.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan keandalan paralel kompleks (fault tree) berada di buku keandalan sistem [S3][S4].</p>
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
  <p>Pembaca mampu memfasilitasi penyelarasan skor kekritisan singkat bersama produksi, K3, dan pemeliharaan.</p>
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
    <li>Contoh: sebuah kompresor kecil ternyata dinilai kritis oleh produksi karena menyuplai satu alat uji mutu yang menghentikan pengiriman.</li>
    <li>Latihan: sebutkan tiga departemen minimal yang wajib hadir dalam tinjauan kekritisan.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teknik fasilitasi rapat umum secara luas [S3][S4].</p>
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
    <li>Contoh: katup pengaman bertekanan tidak memiliki gejala visual halus, sehingga wajib uji fungsi berkala (failure-finding).</li>
    <li>Latihan: tentukan strategi terbaik untuk aset Tier A berpola acak tanpa gejala peringatan.</li>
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
    <li>Contoh: menggabungkan empat lembar cek bulanan satu area menjadi satu rute inspeksi hemat 12 jam teknisi per bulan [S4].</li>
    <li>Latihan: pilih satu tugas PM yang layak digabung atau diubah di lini Anda.</li>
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
  <p>Pembaca mampu menetapkan daftar pemicu yang mengharuskan revisi kebijakan perawatan sebelum siklus tahunan.</p>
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
    <li>Contoh: saat lini dinaikkan dari 1 shift menjadi 3 shift kontinu, beberapa aset Tier B naik kelas menjadi Tier A.</li>
    <li>Latihan: daftar tiga kejadian lapangan yang harus segera memicu revisi MPM.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci manajemen perubahan teknik (MOC) industri kimia penuh [S1][S4].</p>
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
  <p>Pembaca mampu membedakan cakupan Buku 21 dari analisis 7 pertanyaan RCM milik Buku 22.</p>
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
    <li>Contoh: pabrik memilih 8 mesin tersibuk untuk studi RCM mendalam, sedangkan 150 mesin lainnya cukup memakai matriks Buku 21.</li>
    <li>Latihan: jelaskan mengapa mempelajari tujuh pertanyaan RCM tidak wajib sebelum membersihkan mode reaktif dasar.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan langkah pelaksanaan FMEA dan diagram keputusan RCM (milik Buku 22) [S2][S4].</p>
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
    <li>Contoh: memangkas 30% jadwal PM redundan sebelum migrasi membuat dashboard CMMS langsung realistis sejak hari pertama.</li>
    <li>Latihan: identifikasi tiga hal yang tetap gagal meski pabrik membeli perangkat lunak CMMS mahal.</li>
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
  <p>Pembaca mampu memahami kapan harus merujuk ke rumpun Perawatan Prediktif dan Condition Monitoring.</p>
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
    <li>Contoh: laporan analis menyatakan 'indikasi cacat outer race bantalan, rencanakan ganti dalam 4 pekan' tanpa membanjiri manajer dengan ratusan grafik FFT.</li>
    <li>Latihan: sebutkan dua pertanyaan kunci yang harus diajukan manajer saat menerima laporan kondisi mesin.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas rumus transformasi Fourier atau frekuensi bantalan [S2][S4].</p>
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
  <p>Pembaca mampu menguji kesiapan proses sebelum menyetujui pembelian alat diagnostik atau sistem TI.</p>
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
    <li>Contoh: sebuah pabrik menunda pembelian 50 sensor nirkabel sampai timnya mampu mengeksekusi minimal 80% perintah kerja terjadwal tepat waktu.</li>
    <li>Latihan: susun dua alasan mengapa proyek sensor daring sering mangkrak setelah setahun.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai prinsip pengambilan keputusan manajerial [S2][S4].</p>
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
  <p>Pembaca mampu menentukan buku pendamping paling relevan pasca-menuntaskan Buku 21.</p>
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
    <li>Contoh: fasilitas yang sudah punya MPM rapi tetapi masih mencatat tiket di kertas sebaiknya langsung melangkah ke Buku 24.</li>
    <li>Latihan: pilih satu buku lanjutan paling mendesak bagi bengkel Anda beserta alasannya.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Sekadar peta navigasi lintas buku; tidak merangkum isi buku lain [S2][S4].</p>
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
  <p>Pembaca mampu menghitung nilai penghematan tahunan dari penurunan kejadian darurat dan konsumsi suku cadang.</p>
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
    <li>Contoh: menurunkan 6 kejadian henti besar per tahun yang masing-masing menelan Rp25 juta langsung membebaskan Rp150 juta/tahun.</li>
    <li>Latihan: hitung apakah klaim pengurangan downtime 90% di tahun pertama cukup realistis.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan audit akuntansi keuangan penuh [S3].</p>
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
  <p>SPP = C_transisi / (S_tahun − OPEX_tambahan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Masukkan angka biaya awal konservatif dan penghematan bersih tahunan setelah dikurangi OPEX.</li>
    <li>Bandingkan hasil SPP terhadap batas kebijakan investasi internal perusahaan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: investasi awal Rp85 juta dengan penghematan bersih Rp120 juta/tahun menghasilkan SPP = 0,71 tahun (sekitar 8,5 bulan).</li>
    <li>Latihan: hitung ulang SPP jika penghematan tahunan hanya tercapai Rp60 juta.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi NPV/IRR multi-tahun dapat ditambahkan bila proyek melewati 3 tahun [S3].</p>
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
    <li>Contoh: memfokuskan perbaikan pada dua pompa utama lini pengisian memangkas 45% jam henti seluruh pabrik hanya dengan 20% anggaran.</li>
    <li>Latihan: susun alasan menolak permintaan perbaikan estetika panel saat aset Tier A masih sering trip.</li>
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
  <p>Pembaca mampu menyajikan rentang payback dalam tiga skenario pencapaian penghematan.</p>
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
    <li>Contoh: proyek dengan SPP dasar 8,5 bulan masih balik modal dalam 17 bulan pada skenario pesimis sehingga risikonya tergolong rendah.</li>
    <li>Latihan: buat tabel sensitivitas sederhana untuk usulan pembelian alat inspeksi suhu.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan analisis skenario deterministik dasar [S3].</p>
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
  <p>Pembaca mampu mendiagnosa gejala awal pabrik reaktif melalui angka kerja darurat dan MTBF rendah.</p>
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
    <li>Contoh: konveyor utama berhenti enam kali dalam sebulan hanya karena sabuk aus dan baut dudukan longgar yang tak pernah dijadwalkan cek.</li>
    <li>Latihan: identifikasi tiga angka baseline wajib sebelum memulai proyek perbaikan di tempat kerja Anda.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus ilustratif berbasis pola umum industri menengah [S1][S4].</p>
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
    <li>Contoh: membersihkan debu tebal pada pendingin motor dan menertibkan jadwal gemuk memangkas henti termal hingga separuh dalam dua bulan.</li>
    <li>Latihan: susun dua langkah stabilisasi cepat yang tidak memerlukan anggaran modal besar.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbaikan besar struktural mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ruang bagi jadwal PM ramping pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatalkan jam kerja pencegahan setiap kali ada satu kerusakan kecil di lini lain [S4].</p>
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
    <li>Contoh: penghentian inspeksi mingguan pada 15 kipas ventilasi non-kritis membebaskan 6 jam kerja per minggu bagi lini utama.</li>
    <li>Latihan: rancang satu jendela henti mingguan realistis bagi tim Anda.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan spreadsheet dasar tanpa wajib menunggu perangkat lunak CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan matriks kebijakan Bab 11 pada skala kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis instruksi PM sepanjang lima halaman untuk tiap mesin hingga tak pernah selesai dikerjakan [S4].</p>
  </details>
  <details>
  <summary><h3>D. Perubahan metrik pasca enam bulan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak nyata stabilisasi terhadap ketersediaan dan beban lembur [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil sebelum dan sesudah transisi secara objektif dan transparan.</p>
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
    <li>Contoh: biaya lembur darurat turun 40% sehingga mengembalikan rasa percaya diri tim lapangan dan pimpinan pabrik.</li>
    <li>Latihan: jelaskan dua indikator peringatan bahwa pabrik mulai meluncur kembali ke mode lama.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Angka studi kasus bersifat contoh ilustratif untuk latihan analisis [S1][S4].</p>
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
  <p>Pembaca mampu menyalin pendekatan stabilisasi tanpa mengulang kesalahan fase pertama.</p>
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
    <li>Contoh: pengalaman sukses lini A memudahkan tim meyakinkan supervisor lini B menyediakan jendela henti serupa.</li>
    <li>Latihan: buat tiga pertanyaan evaluasi sebelum mereplikasi jadwal ke area pabrik lain.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manajemen multi-pabrik korporat [S1][S4].</p>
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
    <li>Contoh: dari 8 kerusakan pompa dalam dua tahun, empat terjadi kurang dari 3 bulan pasca-overhaul rutin (pola F) [S5].</li>
    <li>Latihan: sebutkan alasan berhenti melakukan overhaul tahunan membabi buta pada aset tersebut.</li>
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
    <li>Contoh: patroli bulanan 12 pompa menggunakan alat portabel hanya memakan setengah hari kerja dan menggantikan berminggu-minggu pembongkaran sehat.</li>
    <li>Latihan: jelaskan mengapa beban mesin wajib dicatat bersamaan dengan angka suhu atau getaran.</li>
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
  <p>Pembaca mampu mengilustrasikan alur konversi peringatan tren menjadi jadwal henti berisiko rendah.</p>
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
    <li>Contoh: kenaikan tren terpantau sejak pekan ke-18 dan berhasil diperbaiki rapi pada henti pekan ke-23, mencegah henti darurat 16 jam.</li>
    <li>Latihan: hitung selisih ketenangan operasi antara ganti terencana versus bongkar mendadak pukul 02.00 dini hari.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik analisis sinyal spektral lanjutan [S3][S5].</p>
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
  <p>Pembaca mampu menunjukkan lompatan dari PdM menuju proaktif pada aset yang sama.</p>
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
    <li>Contoh: pemasangan deflektor air sederhana di dekat seal pompa menghentikan masuknya cipratan sehingga umur bantalan berlipat tiga kali.</li>
    <li>Latihan: sebutkan satu perubahan fisik kecil yang mampu menghilangkan kerusakan rutin di pabrik Anda.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pekerjaan mekanik detail merujuk pada standar bengkel mesin [S3][S5].</p>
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
  <p>Pembaca mampu merangkum perubahan indikator kunci sepanjang empat tahap transformasi.</p>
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
    <li>Contoh: MTBF naik dari 65 jam (reaktif) menjadi 145 jam (PM), 320 jam (PdM), dan di atas 600 jam (proaktif).</li>
    <li>Latihan: identifikasi tahap mana yang paling realistis dicapai pabrik Anda 12 bulan ke depan.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Angka merupakan ilustrasi edukatif evolusi kinerja industri [S3][S5].</p>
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
    <li>Prioritas utama: inventaris aset, skor kekritisan awal, dan penertiban tiga aset terburuk.</li>
    <li>Lindungi waktu khusus mingguan untuk pembersihan backlog berulang.</li>
    <li>Tunda pembelian sistem canggih sampai dasar data rapi.</li>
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
  <p>Durasi dapat menyesuaikan ukuran dan sumber daya pabrik [S3][S4].</p>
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
  <p>Pembaca mampu merencanakan keluaran semester kedua berupa kebijakan resmi dan stabilitas PM.</p>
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
    <li>Contoh: seluruh 30 aset RTF telah ditandatangani manajer pabrik dan jadwal PM mingguan stabil di atas 80% [S1].</li>
    <li>Latihan: tentukan dokumen utama yang wajib tuntas sebelum melangkah ke Fase 3.</li>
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
  <p>Pembaca mampu mengatur ekspansi teknologi deteksi kondisi secara terukur dan bertahap.</p>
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
    <li>Contoh: mengganti jadwal bongkar dua blower utama menjadi pantau getaran dan oli rutin memangkas biaya suku cadang tahunan.</li>
    <li>Latihan: pilih dua aset tambahan yang layak naik kelas ke PdM di tahun kedua.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan perangkat lunak prognostik industri lanjut di luar cakupan buku [S3][S4].</p>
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
  <p>Pembaca mampu merancang mekanisme keberlanjutan di tahun ketiga agar pabrik tidak kembali reaktif.</p>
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
    <li>Contoh: standar baru mewajibkan uji penyelarasan laser dan catatan torsi sebelum mesin baru apa pun diizinkan berproduksi penuh.</li>
    <li>Latihan: sebutkan dua tanda bahwa budaya proaktif benar-benar sudah hidup di pabrik.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan sistem manajemen aset ISO 55001 penuh menjadi langkah lanjut tersendiri [S3][S4].</p>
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
  <p>Pembaca mampu merancang pendekatan komunikasi praktis untuk mendukung transisi tim.</p>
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
    <li>Contoh: mengakui teknisi yang mencegah pompa macet saat patroli rutin sama tingginya dengan teknisi yang memperbaiki mesin berhenti.</li>
    <li>Latihan: identifikasi satu kekhawatiran umum teknisi saat diperkenalkan jadwal baru.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan kepemimpinan praktis, bukan teori psikologi organisasi mendalam [S3][S4].</p>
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
  <p>Pembaca mampu menetapkan syarat minimal stage-gate untuk berpindah dari Fase 1 hingga Fase 4.</p>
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
    <li>Contoh: pabrik menunda pembelian alat prediktif selama 2 bulan karena rasio kerja terencana masih tertahan di 42%.</li>
    <li>Latihan: buat tiga syarat sederhana untuk mengizinkan transisi dari Fase 2 ke Fase 3.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Angka gerbang bersifat panduan fleksibel sesuai konteks industri [S3][S4].</p>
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
  <p>Pembaca mampu menyusun pembagian RACI ringkas untuk tugas perencanaan, jadwal, eksekusi, dan persetujuan RTF.</p>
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
    <li>Contoh: pada tugas penjadwalan PM mingguan, Planner (R), Manajer Perawatan (A), Produksi (C), dan Operator (I).</li>
    <li>Latihan: lengkapi baris RACI untuk keputusan pengesahan aset RTF.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Menyesuaikan struktur pabrik menengah; organisasi multi-site menyesuaikan hierarkinya [S4].</p>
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
  <p>Pembaca mampu memimpin rapat penjadwalan mingguan 30 menit yang berujung keputusan konkret.</p>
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
  <p>Manajemen backlog detail dalam aplikasi berada di Buku 24 [S4].</p>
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
  <p>Pembaca mampu membedakan perlakuan pengadaan barang RTF murah dari barang prediktif ber-lead-time lama.</p>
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
    <li>Contoh: bantalan impor dengan waktu kirim 8 minggu untuk mesin ber-interval P-F 4 minggu wajib memiliki stok pengaman minimal satu set.</li>
    <li>Latihan: tentukan risiko bila suku cadang aset RTF berharga murah dibiarkan kosong.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan EOQ dan tata letak gudang berada di luar lingkup buku ini [S4].</p>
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
  <p>Pembaca mampu menyusun rencana pelatihan bertahap bagi teknisi, planner, dan insinyur.</p>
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
    <li>Contoh: pelatihan setengah hari cara membaca manometer dan mencatat suhu benar meningkatkan mutu data inspeksi seluruh shift.</li>
    <li>Latihan: susun satu target pelatihan paling mendesak bagi peran teknisi dan planner.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci kurikulum sertifikasi profesional tertentu [S4].</p>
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
  <p>Pembaca mampu menyajikan laporan kinerja bulanan satu halaman yang mendorong keputusan nyata.</p>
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
    <li>Contoh: berkat tinjauan bulanan rutin, hambatan waktu pengiriman part kritis berhasil diselesaikan manajemen dalam dua pekan.</li>
    <li>Latihan: pilih empat metrik paling penting untuk ditampilkan di layar rapat bulanan pimpinan.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Format presentasi menyesuaikan preferensi masing-masing manajemen [S4].</p>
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
  <p>Pembaca mampu melaksanakan audit internal ringkas atas implementasi MPM dan daftar RTF.</p>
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
  <p>Audit internal manajemen perawatan, bukan sertifikasi eksternal resmi [S3][S4].</p>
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
  <p>Pembaca mampu mengenali indikator perubahan perilaku sebelum angka downtime kembali melonjak.</p>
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
    <li>Contoh: ketika produksi mulai membatalkan slot henti Sabtu tiga kali beruntun, tim segera mengeskalasi sebelum gelombang breakdown muncul.</li>
    <li>Latihan: sebutkan dua alasan mengapa kemunduran paling sering terjadi pasca-pergantian manajer.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manajemen krisis fasilitas total [S3][S4].</p>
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
    <li>Contoh: penggantian oli tiap bulan pada pompa beban ringan diubah menjadi cek kondisi visual dan uji sampel tiap 6 bulan [S4].</li>
    <li>Latihan: terapkan empat pertanyaan tersebut pada satu jadwal rutin di tempat kerja Anda.</li>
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
    <li>Contoh: catatan suhu bantalan 52,0 °C persis selama 12 hari berturut-turut memicu kalibrasi ulang dan pendampingan teknis [S4].</li>
    <li>Latihan: jelaskan mengapa lembar cek centang 'OK' tidak membantu peramalan kerusakan.</li>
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
  <p>Pembaca mampu menetapkan langkah perbaikan cepat ketika strategi terbukti tidak cocok di lapangan.</p>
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
    <li>Contoh: pompa drainase yang semula RTF dinaikkan statusnya menjadi CBM mingguan setelah hujan ekstrem memicu banjir area gudang.</li>
    <li>Latihan: rancang satu alur persetujuan cepat untuk mengubah status aset pasca-kejadian besar.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup investigasi hukum klaim asuransi kerusakan [S3][S4].</p>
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
  <p>Pembaca mampu mengingat dan mengomunikasikan fondasi strategi perawatan modern secara padat.</p>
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
    <li>Contoh: rapat tinjauan tahunan dimulai dengan menguji seluruh rencana belanja terhadap ketujuh prinsip ini.</li>
    <li>Latihan: pilih dua prinsip yang paling berdampak langsung jika segera diperbaiki di tim Anda.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan akhir; detail tiap kaidah merujuk kembali ke Bab 1 hingga Bab 18 [S1][S2].</p>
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
  <p>Pembaca mampu mengisi langsung tabel kebijakan perawatan dasar untuk satu lini produksi.</p>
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
  <p>Format dapat disesuaikan bila kelak diimpor ke CMMS (Buku 24) [S1][S2].</p>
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
  <p>Pembaca mampu menilai apakah sumber daya tim sedang terkuras oleh perawatan preventif berlebihan.</p>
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
    <li>Contoh: mengganti bantalan pompa yang selalu mulus tiap 6 bulan meski tanpa gejala panas atau getaran adalah sinyal kuat over-maintenance [S5].</li>
    <li>Latihan: identifikasi satu tanda over-maintenance yang paling mahal di fasilitas Anda.</li>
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
    <li>Pastikan tidak ada dampak K3 atau pencemaran lingkungan saat kegagalan terjadi.</li>
    <li>Pastikan kegagalan terlihat jelas oleh operator tanpa alat khusus.</li>
    <li>Pastikan stok part pengganti memadai dan biaya perbaikan lebih rendah dari pencegahan.</li>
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
    <li>Contoh: usulan RTF untuk lampu ruang istirahat lolos lima syarat; usulan RTF untuk rem derek pabrik langsung gugur di syarat pertama.</li>
    <li>Latihan: uji satu usulan RTF di area Anda memakai kelima syarat tersebut.</li>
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
    <li>Contoh: menyelesaikan 4 langkah tersebut dalam sebulan memberi bukti awal kuat tanpa mengganggu anggaran tahun berjalan.</li>
    <li>Latihan: tetapkan tanggal mulai dan penanggung jawab untuk Minggu 1 hari ini.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Panduan praktis penutup; tidak menggantikan pendampingan implementasi khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 21 menuju produksi naskah lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda tindakan awal sambil menunggu kondisi pabrik menjadi sempurna terlebih dahulu [S4].</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Primer</h2></summary>
<ul>
  <li><strong>[S1]</strong> EN 13306:2017 — <em>Maintenance — Maintenance terminology</em> (klasifikasi perawatan korektif segera/tertunda, preventif <em>predetermined</em>, berbasis kondisi, dan prediktif). Ringkasan teknis acuan: <a href="https://freemaint.com/academy/preventive-maintenance-training/types-of-maintenance">https://freemaint.com/academy/preventive-maintenance-training/types-of-maintenance</a>.</li>
  <li><strong>[S2]</strong> Nowlan, F. S., &amp; Heap, H. F. (1978). <em>Reliability-Centered Maintenance</em> (Exhibit 2.13: enam pola kegagalan kondisional A–F; ~11% terkait usia vs ~89% tanpa zona keausan). Ringkasan teknis acuan: <a href="https://reliamag.com/topics/guides/six-failure-patterns-nowlan-heap">https://reliamag.com/topics/guides/six-failure-patterns-nowlan-heap</a>.</li>
  <li><strong>[S3]</strong> ISO. (2018). <em>ISO 17359:2018 — Condition monitoring and diagnostics of machines — General guidelines</em>. International Organization for Standardization (ISO), Jenewa (audit peralatan, analisis biaya-manfaat, prosedur CBM/PdM).</li>
  <li><strong>[S4]</strong> ISO. (2016). <em>ISO 14224:2016 — Collection and exchange of reliability and maintenance data for equipment</em> (edisi ke-3, ISO/TC 67). Informasi resmi komite teknis ISO: <a href="https://committee.iso.org/sites/tc67/home/news/content-left-area/publications/in-person-course-on-iso-14224-7.html">https://committee.iso.org/sites/tc67/home/news/content-left-area/publications/in-person-course-on-iso-14224-7.html</a>.</li>
  <li><strong>[S5]</strong> ISO. (2024). <em>ISO 55000:2024 — Asset management — Vocabulary, overview and principles</em> (ISO/TC 251). Halaman resmi proyek terbitan ISO: <a href="https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html">https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html</a>.</li>
  <li><strong>[S6]</strong> Moubray, J. (1997). <em>Reliability-Centered Maintenance (RCM II)</em> (edisi ke-2). New York: Industrial Press (landasan evaluasi konsekuensi kegagalan, kelayakan teknis tugas preventif, dan tata kelola <em>run-to-failure</em>).</li>
</ul>
</details>
