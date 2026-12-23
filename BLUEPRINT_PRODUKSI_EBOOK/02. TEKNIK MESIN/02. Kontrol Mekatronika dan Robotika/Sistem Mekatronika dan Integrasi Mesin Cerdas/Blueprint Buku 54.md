<h1>Layar di Depan Operator: HMI Mesin, Panel, dan Human–Machine Interaction</h1>

<h2>Daftar Bab Buku 54</h2>

<p><strong>Batas Cakupan:</strong> HMI mesin di luar SCADA level pabrik mencakup panel operator fisik, tombol tekan–pilot lamp–selector switch, stacklight, layar HMI mini (5–10 inci), keterbacaan dan kontras warna (ANSI/ISA-101.01-2015), ergonomi panel dan ergonomi kognitif pengantar, manajemen serta visualisasi alarm mesin (ANSI/ISA-18.2-2016), keselamatan operasi dasar (E-stop, deadman, mode selection sesuai IEC 60204-1:2016), serta koneksi dasar HMI–PLC lokal. Tidak membahas ergonomi industri menyeluruh (rumpun K3 dan Ergonomi Industri), tidak membahas desain HMI SCADA pabrik (milik Buku 21 di rumpun PLC, SCADA, dan Otomasi Pabrik), dan tidak membahas psikologi kognitif penuh.</p>

<details>
<summary><h2>Bab 1: Peran HMI Mesin dan Batasannya terhadap SCADA Pabrik</h2></summary>
<p><strong>Catatan:</strong> Membedakan antarmuka operator lokal di sisi mesin (tombol fisik, stacklight, HMI 5–10 inci) dari SCADA level pabrik.</p>

  <details>
  <summary><h3>A. Hierarki antarmuka lokal: dari pushbutton hingga panel sentuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1A menguraikan spektrum antarmuka lokal meliputi tombol fisik, lampu indikator, selektor, stacklight, dan HMI mini (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memetakan komponen antarmuka di sisi mesin berdasarkan fungsi dan kecepatan aksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Spektrum antarmuka lokal meliputi tombol fisik, lampu indikator, selektor, stacklight, dan hmi mini</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menempatkan seluruh tombol operasi utama dan darurat hanya di menu layar sentuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hmi mesin (5–10 inci), pushbutton mekanis, pilot lamp, dan selector switch.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inventarisasi seluruh perintah operator harian di mesin. 2. Tetapkan fungsi keselamatan/darurat ke perangkat keras fisik. 3. Tempatkan pengaturan resep, tren singkat, dan diagnostik di layar HMI mini. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengemas memakai tombol E-stop jamur fisik, 2 tombol Start/Stop bercahaya, 1 stacklight 3 warna, dan layar sentuh 7 inci untuk resep. Latihan: mengapa tombol E-stop tidak boleh hanya berupa ikon di layar sentuh? Jawab: karena layar dapat hang atau lambat dijangkau saat darurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 1A terbatas pada antarmuka lokal sisi mesin tanpa desain SCADA multi-lini (Buku 21)..</p>
  <h4>Keterkaitan</h4>
  <p>Berangkat dari buku 53 (can, lin, dan bus internal) menuju 1b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 1A adalah menempatkan seluruh tombol operasi utama dan darurat hanya di menu layar sentuh.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan ruang lingkup HMI mesin versus SCADA level pabrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1B menguraikan perbandingan rentang kendali (span of control), kedalaman histori, dan frekuensi interaksi (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 1B: memisahkan keputusan tampilan operator satu mesin dari pemantauan terpusat pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan rentang kendali (span of control), kedalaman histori, dan frekuensi interaksi</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: memadatkan peta seluruh pabrik ke layar HMI mini berukuran 7 inci</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Span of control (1 mesin vs seluruh pabrik), layar level 1–4, dan siklus pandang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fokuskan HMI mesin pada kontrol langsung, setup lokal, dan pemulihan gangguan cepat. 2. Serahkan laporan produksi lintas-shift ke MES/SCADA (Buku 21 & 55). 3. Hindari menyalin layar kompleks pabrik ke layar 7 inci. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Layar HMI 7 inci menampilkan kecepatan dan status 1 mesin potong secara besar dan jelas; SCADA ruang kendali merangkum 12 lini sekaligus. Latihan: di mana tempat terbaik menyimpan histori tren 1 tahun? Jawab: di historian/SCADA pabrik, bukan memori HMI lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 1B berhenti pada pemisahan tanggung jawab HMI mesin dan SCADA pabrik..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1a ke 1c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 1B: memadatkan peta seluruh pabrik ke layar HMI mini berukuran 7 inci.</p>
  </details>
  <details>
  <summary><h3>C. Tiga tujuan utama desain antarmuka berdasarkan IEC 60204-1</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1C menguraikan kepatuhan prinsip dasar antarmuka perangkat listrik mesin sesuai IEC 60204-1:2016 (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1C, pembaca dapat menghubungkan keselamatan personel, konsistensi respons kontrol, dan kemudahan perawatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepatuhan prinsip dasar antarmuka perangkat listrik mesin sesuai iec 60204-1:2016</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: memprioritaskan estetika tampilan glossy mengorbankan keterbacaan dan keselamatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tujuan keselamatan, keandalan respons kontrol, dan kemudahan servis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi bahaya sentuh listrik dan salah pencet pada panel. 2. Pastikan tindakan operator selalu menghasilkan respons mesin yang dapat diprediksi. 3. Rancang label perangkat agar memudahkan teknisi pemeliharaan. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Posisi tombol Start diberi pelindung bibir (shrouded) agar tidak tertekan tidak sengaja oleh siku operator. Latihan: sebutkan salah satu dari tiga tujuan utama IEC 60204-1 bagi peralatan mesin! Jawab: keselamatan manusia/properti, konsistensi respons kontrol, atau kemudahan operasi/perawatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 1C khusus membedah prinsip umum antarmuka sesuai IEC 60204-1:2016..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 1b ke 1d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 1C berupa memprioritaskan estetika tampilan glossy mengorbankan keterbacaan dan keselamatan.</p>
  </details>
  <details>
  <summary><h3>D. Filosofi HMI dan panduan gaya (style guide) ringkas untuk satu mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1D menguraikan aturan warna, huruf, simbol, dan navigasi yang seragam di seluruh halaman HMI (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 1D adalah menyusun dokumen filosofi 2 halaman agar semua layar konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan warna, huruf, simbol, dan navigasi yang seragam di seluruh halaman hmi</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menggambar tiap halaman layar secara bebas tanpa panduan warna dan tata letak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hmi philosophy, style guide, dan pustaka objek (faceplate) standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan latar netral abu-abu redup agar alarm berwarna langsung menonjol. 2. Kunci jenis huruf sans-serif dan ukuran minimum tiap level teks. 3. Gunakan objek pompa/katup/motor standar berulang di seluruh halaman. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latar abu-abu terang (#D9D9D9) membuat status normal tidak mencolok sementara alarm merah atau kuning langsung menarik perhatian mata operator. Latihan: mengapa warna merah dicadangkan khusus untuk alarm kritis/stop? Jawab: agar mata operator langsung mengenal kondisi abnormal tanpa tertukar dengan status normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 1D: penyusunan aturan gaya HMI lokal tanpa kerangka manajemen perubahan korporat..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1c ke 1e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 1D yaitu menggambar tiap halaman layar secara bebas tanpa panduan warna dan tata letak.</p>
  </details>
  <details>
  <summary><h3>E. Alur tugas operator harian sebagai dasar perancangan layar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1E menguraikan desain berpusat pada tugas nyata operator (task-centered design) (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 1E: memetakan urutan kerja startup, operasi normal, pergantian resep, dan pemulihan fault.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Desain berpusat pada tugas nyata operator (task-centered design)</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: merancang tata letak layar murni mengikuti urutan alamat register PLC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skenario operasi: startup, steady-state, changeover, troubleshooting, shutdown.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Wawancarai operator dan amati siklus kerja satu shift. 2. Hitung informasi wajib pada setiap fase operasi. 3. Tempatkan indikator paling sering dilihat di area pandang utama tanpa perlu berpindah menu. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pergantian resep botol, operator cukup membuka 1 halaman Setup yang merangkum suhu seal, panjang tarik, dan target kecepatan secara berdampingan. Latihan: langkah pertama sebelum menggambar tombol di HMI? Jawab: memetakan tugas dan informasi penting yang dibutuhkan operator.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 1E tidak melampaui analisis kebutuhan tugas operator tingkat mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1d ke 1f.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 1E berupa merancang tata letak layar murni mengikuti urutan alamat register PLC.</p>
  </details>
  <details>
  <summary><h3>F. Glosarium istilah inti HMI mesin dan panel operator</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1F menguraikan kesepahaman terminologi antara insinyur kontrol, mekanik, dan operator lantai produksi (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menyeragamkan istilah faceplate, interlock, alarm banner, acknowledgment, dan deadman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesepahaman terminologi antara insinyur kontrol, mekanik, dan operator lantai produksi</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: mencampur istilah Inggris dan Indonesia yang bermakna ganda pada satu tombol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faceplate, alarm banner, acknowledge (ack), shelving, dan stacklight.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cantumkan istilah baku di lembar awal manual operasi mesin. 2. Beri definisi singkat satu kalimat untuk setiap label layar. 3. Pastikan teks tombol konsisten antara panel fisik dan halaman HMI. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan label 'ACK' secara seragam pada panel dan layar menghindari kebingungan antara 'Acknowledge Alarm' dan 'Reset Fault'. Latihan: apa fungsi faceplate pada layar HMI? Jawab: jendela ringkas satu perangkat yang memuat status, mode, setpoint, dan kontrolnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 1F terbatas pada penyeragaman istilah pengantar Bab 1..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 1 menuju bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 1F adalah mencampur istilah Inggris dan Indonesia yang bermakna ganda pada satu tombol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Perangkat Keras Panel Operator: Tombol, Pilot Lamp, dan Selektor</h2></summary>
<p><strong>Catatan:</strong> Membahas pemilihan, warna baku, tata letak, dan pengamanan mekanis komponen kontrol fisik sesuai IEC 60204-1:2016.</p>

  <details>
  <summary><h3>A. Kode warna baku tombol tekan (pushbutton) sesuai IEC 60204-1</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2A menguraikan makna fungsional warna hijau, putih, merah, hitam, kuning, dan biru (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menentukan warna tombol Start, Stop, Reset, dan fungsi khusus secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna fungsional warna hijau, putih, merah, hitam, kuning, dan biru</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: memakai tombol warna hijau untuk perintah Stop atau Reset bahaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hijau/putih (start/on), merah (stop/off/e-stop), biru (reset/wajib), hitam/abu (umum).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan fungsi kontrol dengan tabel warna standar IEC 60204-1. 2. Gunakan merah khusus untuk penghentian atau kondisi darurat. 3. Tambahkan label teks permanen agar tetap aman bagi pengguna buta warna. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol Reset alarm memakai warna biru atau putih dengan teks 'RESET', sedangkan tombol E-stop memakai jamur merah di atas latar kuning cerah. Latihan: mengapa teks atau simbol tetap wajib di sebelah warna tombol? Jawab: membantu operator membedakan fungsi dalam cahaya redup atau kondisi buta warna.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 2A terbatas pada pengkodean warna komponen panel lokal..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 1 menuju 2b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 2A adalah memakai tombol warna hijau untuk perintah Stop atau Reset bahaya.</p>
  </details>
  <details>
  <summary><h3>B. Pilot lamp indikator status dan pembedaan pola kedip</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2B menguraikan konvensi warna merah (bahaya/stop), kuning (peringatan), hijau (siap/jalan), biru (instruksi), putih (daya) (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 2B: memilih lampu indikator LED yang terbaca jelas dan tidak menyilaukan operator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi warna merah (bahaya/stop), kuning (peringatan), hijau (siap/jalan), biru (instruksi), putih (daya)</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: membuat semua lampu panel berkedip konstan sehingga mengganggu konsentrasi operator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontak lampu uji (lamp test), laju kedip alarm, dan sudut pandang led.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih tegangan kerja standar panel (umumnya 24 VDC). 2. Sediakan tombol uji lampu (lamp test) untuk memastikan tidak ada LED mati. 3. Gunakan kedip sedang hanya untuk kondisi butuh perhatian segera. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lampu kuning berkedip menandakan bahan baku hampir habis (perlu aksi operator dalam beberapa menit), sedangkan kuning menyala stabil menandakan peringatan aktif. Latihan: apa tujuan tombol Lamp Test pada panel mesin? Jawab: memverifikasi seluruh indikator fisik masih berfungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 2B berhenti pada standar visual indikator lampu panel tunggal..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2a ke 2c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 2B: membuat semua lampu panel berkedip konstan sehingga mengganggu konsentrasi operator.</p>
  </details>
  <details>
  <summary><h3>C. Selector switch untuk pemilihan mode operasi mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2C menguraikan penggunaan sakelar terkunci kunci (key selector) untuk mode terbatas (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2C, pembaca dapat memisahkan mode Auto, Manual/Jog, dan Setup secara jelas dengan sakelar mekanis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan sakelar terkunci kunci (key selector) untuk mode terbatas</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: mengizinkan perubahan mode dari Manual ke Auto langsung menyalakan konveyor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi 2-arah/3-arah, maintained vs spring-return, dan key-operated switch.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan posisi tengah (0) sebagai Netral/Off bila memakai sakelar 3 posisi. 2. Gunakan sakelar berkunci untuk mode pemeliharaan atau bypass sensor. 3. Pastikan pemindahan mode tidak memicu gerak mesin mendadak. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mode Setup/Teach hanya dapat dipilih oleh teknisi yang memegang kunci khusus, sementara operator harian hanya bekerja di mode Auto dan Manual terbatas. Latihan: jenis sakelar apa yang cocok untuk tombol Jog yang hanya aktif saat ditekan? Jawab: spring-return (momentary).</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 2C khusus membedah pemilihan sakelar mekanis mode operasi..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 2b ke 2d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 2C berupa mengizinkan perubahan mode dari Manual ke Auto langsung menyalakan konveyor.</p>
  </details>
  <details>
  <summary><h3>D. Pengelompokan fungsional dan jarak antar-tombol pada panel</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2D menguraikan pemisahan zona darurat, zona operasi rutin, dan zona penyetelan (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 2D adalah menyusun jarak pusat-ke-pusat tombol agar mudah ditekan meski memakai sarung tangan kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan zona darurat, zona operasi rutin, dan zona penyetelan</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menyusun deretan tombol identik rapat tanpa jarak atau pembatas fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pitch tombol (≥40–50 mm untuk bersarung tangan), bezel pelindung, dan orientasi baca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan tombol sejenis (mis. Start/Stop satu motor) secara berdekatan. 2. Beri jarak lega dan pelindung tepi di sekitar tombol berisiko tinggi. 3. Tempatkan E-stop di tepi yang paling mudah dijangkau tanpa halangan. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jarak 50 mm antar pusat tombol 22 mm memungkinkan operator pabrik makanan yang memakai sarung tangan tebal menekan Start tanpa menyenggol Stop di sebelahnya. Latihan: mengapa tombol Start sering diberi pelindung bibir menonjol? Jawab: mencegah aktivasi tidak sengaja akibat benturan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 2D: tata letak mekanis perangkat kontrol pada pintu panel..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2c ke 2e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 2D yaitu menyusun deretan tombol identik rapat tanpa jarak atau pembatas fungsi.</p>
  </details>
  <details>
  <summary><h3>E. Penandaan label permanen dan ketahanan lingkungan panel</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2E menguraikan indeks proteksi permukaan panel (IP65) dan kejelasan ukiran teks (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 2E: memilih bahan label tahan minyak, gesekan, dan pembersihan rutin pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks proteksi permukaan panel (ip65) dan kejelasan ukiran teks</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: mengandalkan spidol permanen untuk menamai tombol di lantai produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Label grafoply/lamicoid, kelas proteksi ip65, dan kontras teks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan pelat label terukir/bersekrup alih-alih stiker kertas biasa. 2. Pastikan gasket pintu panel memenuhi rating debu/air lingkungan kerja (minimal IP54/IP65). 3. Seragamkan bahasa label dengan teks di layar HMI. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di area cuci mesin minuman, stiker vinil biasa mengelupas dalam 2 bulan, sedangkan pelat terukir laser tetap terbaca bertahun-tahun. Latihan: rating proteksi minimal untuk panel yang sering terkena semprotan air pembersih? Jawab: IP65.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 2E tidak melampaui ketahanan fisik panel operator lokal..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 2 menuju bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 2E berupa mengandalkan spidol permanen untuk menamai tombol di lantai produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Stacklight (Menara Lampu) dan Isyarat Visual Jarak Jauh</h2></summary>
<p><strong>Catatan:</strong> Membahas pemilihan tingkat warna, pola suara buzzer, dan penempatan menara lampu agar status mesin terlihat dari lorong produksi.</p>

  <details>
  <summary><h3>A. Konfigurasi tingkat warna stacklight standar industri</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3A menguraikan pemetaan status mesin secara cepat tanpa harus mendekati layar HMI (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menetapkan urutan warna dari atas ke bawah (Merah, Kuning, Hijau, Biru/Putih).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan status mesin secara cepat tanpa harus mendekati layar hmi</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: mengacak urutan warna merah di bawah hijau di setiap mesin dalam satu ruangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tower light 3–5 tingkat, lampu led melingkar 360°, dan visibilitas jarak jauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan Merah di tingkat paling atas (bahaya/stop darurat/fault). 2. Letakkan Kuning di tengah (peringatan/tunggu bahan). 3. Letakkan Hijau di bawahnya (berjalan normal/otomatis). (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari jarak 25 meter di lorong pabrik, kepala shift langsung mengenali mesin 4 mengalami fault (merah menyala) dan mesin 7 menunggu bahan baku (kuning). Latihan: warna tingkat paling atas pada stacklight standar? Jawab: merah.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 3A terbatas pada konvensi warna dasar menara lampu mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 2 menuju 3b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 3A adalah mengacak urutan warna merah di bawah hijau di setiap mesin dalam satu ruangan.</p>
  </details>
  <details>
  <summary><h3>B. Pola nyala stabil versus berkedip untuk membedakan urgensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3B menguraikan pembedaan kondisi belum diakui (berkedip) dan sudah diakui/stabil (menyala terus) (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 3B: mengurangi kelelahan visual dengan membatasi pola kedip khusus kondisi abnormal baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan kondisi belum diakui (berkedip) dan sudah diakui/stabil (menyala terus)</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: menggunakan kedip cepat untuk status normal sehingga tidak terlihat bedanya saat darurat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Steady on, slow flash (1 hz), fast flash (2–4 hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pakai nyala stabil hijau untuk operasi normal. 2. Pakai kedip sedang kuning untuk peringatan pra-alarm. 3. Pakai kedip cepat merah untuk alarm kritis baru yang belum diakui operator. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Begitu operator menekan ACK pada layar HMI, lampu merah berubah dari berkedip cepat menjadi menyala stabil sampai masalah mekanis benar-benar diatasi. Latihan: apa makna lampu kuning menyala stabil dibanding berkedip cepat merah? Jawab: kuning stabil berarti peringatan aktif berprioritas lebih rendah daripada kondisi kritis merah berkedip.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 3B berhenti pada konvensi pola visual stacklight terintegrasi manajemen alarm..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3a ke 3c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 3B: menggunakan kedip cepat untuk status normal sehingga tidak terlihat bedanya saat darurat.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi buzzer/klakson suara pada menara lampu</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3C menguraikan keseimbangan antara daya tembus suara di ruang bising dan pencegahan kelelahan pendengaran (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3C, pembaca dapat menentukan kapan sinyal audio dibutuhkan dan bagaimana menghentikan bunyi tanpa menghapus alarm.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan antara daya tembus suara di ruang bising dan pencegahan kelelahan pendengaran</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: menautkan penghapusan status alarm langsung ke tombol pembungkam suara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat tekanan suara db(a) pada 1 m, tombol silence/mute audio.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur tingkat kebisingan latar area mesin (mis. 78 dB(A)). 2. Atur nada alarm sekitar +10 hingga +15 dB(A) di atas latar. 3. Sediakan tombol Mute agar operator dapat membungkam suara saat sedang memperbaiki mesin. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mesin trip, buzzer berbunyi 90 dB(A) sampai operator datang dan menekan tombol Mute; lampu merah tetap aktif sampai gangguan hilang. Latihan: berapa tambahan level dB(A) yang lazim agar alarm suara terdengar di area bising? Jawab: sekitar +10 sampai +15 dB(A) di atas kebisingan latar.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 3C khusus membedah penggunaan isyarat audio terpadu stacklight tingkat mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 3b ke 3d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 3C berupa menautkan penghapusan status alarm langsung ke tombol pembungkam suara.</p>
  </details>
  <details>
  <summary><h3>D. Penempatan tinggi pemasangan dan garis pandang bebas halangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3D menguraikan pemeriksaan garis pandang 360° dari koridor operator dan meja pengawas (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 3D adalah menentukan ketinggian pemasangan menara lampu di atas bodi mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan garis pandang 360° dari koridor operator dan meja pengawas</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: memasang stacklight tersembunyi di belakang penutup pintu pengumpan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi pasang h (~2,0–2,5 m dari lantai), sudut bebas pandang, dan getaran tiang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Berdiri di jalur lintasan utama operator sekitar mesin. 2. Pastikan stacklight tidak tertutup pipa, rak, atau kerangka konveyor. 3. Gunakan dudukan kaku berperedam getar agar modul LED tidak mudah retak. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan menara lampu di tinggi 2,2 m tepat di sisi terluar kabinet memudahkan visibilitas dari tiga arah lorong produksi. Latihan: mengapa tiang terlalu tinggi di dekat derek gantung berbahaya? Jawab: berisiko tertabrak muatan yang melintas.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 3D: ergonomi penempatan visual menara lampu..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3c ke 3e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 3D yaitu memasang stacklight tersembunyi di belakang penutup pintu pengumpan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan tabel status mesin terhadap keluaran stacklight</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3E menguraikan konsistensi respon lintas mesin agar operator tidak perlu menghafal aturan berbeda (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 3E: mendokumentasikan peta tunggal kombinasi warna dan suara ke status operasi mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi respon lintas mesin agar operator tidak perlu menghafal aturan berbeda</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: mengubah arti warna kuning dan biru secara berbeda di tiap lini</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks status (normal, standby, warning, fault, e-stop).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan tepat 5–6 status utama mesin. 2. Petakan tiap status ke warna lampu, pola kedip, dan status buzzer. 3. Tempelkan legenda ringkas tersebut di dekat panel atau di halaman Bantuan HMI. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Status Standby menampilkan hijau berkedip lambat (tanpa buzzer); Fault menampilkan merah berkedip cepat (+buzzer); E-stop menampilkan merah stabil keras (+buzzer berbeda nada). Latihan: mengapa satu tabel standar wajib untuk seluruh mesin di satu lantai? Jawab: mencegah salah tafsir operator saat berpindah mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 3E tidak melampaui dokumentasi perilaku stacklight standar..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 3 menuju bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 3E berupa mengubah arti warna kuning dan biru secara berbeda di tiap lini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Layar HMI Mini (5–10 Inci): Arsitektur Layar dan Navigasi</h2></summary>
<p><strong>Catatan:</strong> Merancang struktur halaman berjenjang yang ringkas, jelas, dan cepat dinavigasi pada layar sentuh berukuran terbatas.</p>

  <details>
  <summary><h3>A. Hierarki layar 4 tingkat disederhanakan untuk HMI mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4A menguraikan penggabungan Level 1 (Ikhtisar) dan Level 2 (Unit) agar navigasi tidak terlalu dalam (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu mengadaptasi hierarki tampilan ISA-101 ke layar tunggal 5–10 inci.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan level 1 (ikhtisar) dan level 2 (unit) agar navigasi tidak terlalu dalam</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menyembunyikan status motor penting di dalam 5 lapisan submenu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Level 1 ikhtisar, level 2 kontrol sub-unit, level 3 faceplate/setup, level 4 diagnostik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat 1 layar Beranda (Overview) yang memuat status keseluruhan dan angka kunci. 2. Sediakan tab langsung ke halaman Kontrol, Alarm, Resep, dan Diagnostik I/O. 3. Batasi kedalaman navigasi maksimum 2–3 sentuhan dari Beranda. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari layar Beranda mesin 7 inci, operator dapat memeriksa kecepatan, output, dan status 4 zona pemanas sekaligus tanpa pindah halaman. Latihan: berapa jumlah sentuhan maksimal yang disarankan dari Beranda menuju halaman pemulihan alarm? Jawab: 1 hingga 2 sentuhan.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 4A terbatas pada struktur navigasi hierarkis layar HMI mini..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 3 menuju 4b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 4A adalah menyembunyikan status motor penting di dalam 5 lapisan submenu.</p>
  </details>
  <details>
  <summary><h3>B. Area tetap: header status, alarm banner, dan bilah navigasi bawah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4B menguraikan pembagian layar menjadi 3 zona: atas (status/alarm), tengah (konten), bawah (menu) (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 4B: menetapkan kerangka layar (template layout) tetap agar informasi kritis selalu tampak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian layar menjadi 3 zona: atas (status/alarm), tengah (konten), bawah (menu)</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menempatkan tombol navigasi di lokasi berbeda pada tiap halaman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Header bar (~12% tinggi), work area (~76%), navigation bar (~12%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kunci header atas untuk menampilkan nama mesin, mode (Auto/Manual), jam, dan banner alarm terbaru. 2. Sisakan area tengah luas untuk grafik dan kontrol utama. 3. Pasang 4–6 tombol menu utama lebar di bagian bawah. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Banner alarm merah di bagian atas layar tetap terlihat meskipun operator sedang membuka halaman Resep atau Pengaturan. Latihan: apa kerugian menyembunyikan tombol menu di ikon hamburger kecil pada layar 7 inci? Jawab: sulit disentuh saat terburu-buru atau memakai sarung tangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 4B berhenti pada tata letak bingkai tetap HMI lokal..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4a ke 4c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 4B: menempatkan tombol navigasi di lokasi berbeda pada tiap halaman.</p>
  </details>
  <details>
  <summary><h3>C. Desain tombol sentuh ramah jari dan pencegahan salah tekan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4C menguraikan jarak aman (dead zone) antar tombol dan konfirmasi untuk perintah destruktif (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4C, pembaca dapat menghitung dimensi minimum tombol layar sentuh berdasarkan ukuran ujung jari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak aman (dead zone) antar tombol dan konfirmasi untuk perintah destruktif</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menyalin tata letak ikon kecil aplikasi desktop ke layar sentuh industri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran target sentuh minimum (≥12–15 mm fisik), padding ≥4 mm, dan dialog konfirmasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang tombol utama dengan lebar dan tinggi fisik minimal 12–15 mm (sekitar 48–60 px pada layar 7 inci). 2. Beri jarak kosong minimal 4 mm antar tombol. 3. Tambahkan dialog konfirmasi 'Ya/Batal' untuk aksi Reset Counter atau Kosongkan Hopper. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua tombol kecil 'Hapus Resep' dan 'Muat Resep' yang berdampingan 1 mm sering memicu kehilangan data; memberi jarak dan dialog konfirmasi mengeliminasi galat ini. Latihan: aksi apa yang wajib memakai dialog konfirmasi sebelum dieksekusi? Jawab: aksi berisiko tinggi atau sulit dibatalkan seperti hapus resep atau reset total.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 4C khusus membedah parameter dimensi ergonomi antarmuka sentuh..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 4b ke 4d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 4C berupa menyalin tata letak ikon kecil aplikasi desktop ke layar sentuh industri.</p>
  </details>
  <details>
  <summary><h3>D. Faceplate pop-up untuk kontrol perangkat tunggal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4D menguraikan penampilan konsisten status, mode (Auto/Man), setpoint, nilai aktual (PV), dan interlock (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 4D adalah merancang jendela pop-up kompak untuk memantau dan mengontrol motor, katup, atau pemanas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penampilan konsisten status, mode (auto/man), setpoint, nilai aktual (pv), dan interlock</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: membuat pop-up menutupi seluruh banner alarm sehingga kondisi darurat tidak terlihat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pv (process value), sp (setpoint), mv/output, dan indikator interlock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat 1 templat faceplate baku per jenis perangkat (motor, heater, katup). 2. Saat ikon disentuh di layar, buka pop-up di sisi yang tidak menutupi indikator utama. 3. Tampilkan alasan eksplisit bila tombol Start terkunci oleh interlock. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Faceplate pemanas menampilkan PV 178 °C, SP 180 °C, output SSR 42%, serta tanda hijau 'Siap' tanpa memaksa operator membuka halaman terpisah. Latihan: apa yang sebaiknya ditampilkan faceplate bila tombol jalankan dinonaktifkan oleh interlock? Jawab: keterangan jelas syarat interlock mana yang belum terpenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 4D: konsep faceplate standar pada HMI mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4c ke 4e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 4D yaitu membuat pop-up menutupi seluruh banner alarm sehingga kondisi darurat tidak terlihat.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen halaman resep, pengguna, dan log pemeliharaan ringkas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4E menguraikan perlindungan parameter kritis dari perubahan tidak sengaja saat produksi berlangsung (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 4E: memisahkan hak akses berdasarkan peran (Operator, Teknisi, Supervisor).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perlindungan parameter kritis dari perubahan tidak sengaja saat produksi berlangsung</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: membuka seluruh parameter tuning PID dan kalibrasi untuk akun Operator tanpa login</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Level akses rbac dasar (operator, maintenance, admin) dan auto-logout.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Izinkan Operator hanya melihat status, mengganti resep disetujui, dan ACK alarm. 2. Kunci kalibrasi sensor serta PID tuning untuk level Teknisi/Admin. 3. Aktifkan auto-logout (mis. 5–10 menit) kembali ke level Operator. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Operator tidak dapat mengubah batas suhu maksimum 210 °C secara tidak sengaja karena layar parameter tersebut terkunci PIN Teknisi. Latihan: mengapa auto-logout penting setelah teknisi selesai memperbaiki parameter? Jawab: mencegah parameter kritis terbuka bagi pengguna berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 4E tidak melampaui pengaturan hak akses lokal dasar HMI..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 4 menuju bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 4E berupa membuka seluruh parameter tuning PID dan kalibrasi untuk akun Operator tanpa login.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Keterbacaan, Kontras, Tipografi, dan Pencahayaan Layar</h2></summary>
<p><strong>Catatan:</strong> Membahas pemilihan palet warna redup (high-performance HMI), ukuran font, kontras pencahayaan ruangan, dan pencegahan silau.</p>

  <details>
  <summary><h3>A. Prinsip kontras dan palet warna High-Performance HMI</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5A menguraikan alasan mengapa tampilan 3D berkilau dan pipa hijau terang menurunkan kecepatan deteksi masalah (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menerapkan palet latar abu-abu lembut dengan warna cerah khusus untuk kondisi abnormal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan mengapa tampilan 3d berkilau dan pipa hijau terang menurunkan kecepatan deteksi masalah</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: mewarnai latar belakang layar dengan hitam pekat biru neon sehingga teks sulit dibaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latar netral (abu-abu), garis proses gelap, dan warna sorot alarm (merah/kuning).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan latar abu-abu muda/sedang dengan saturasi rendah. 2. Gambar kondisi normal dengan warna netral (putih/abu tua). 3. Cadangkan warna jenuh cerah hanya untuk alarm, peringatan, dan status abnormal. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat 11 motor berjalan normal berwarna abu-abu tenang, 1 motor yang tersendat (kuning/merah) langsung tertangkap mata dalam kurang dari 1 detik. Latihan: mengapa pipa animasi bergerak penuh warna tidak disarankan di ISA-101? Jawab: menciptakan kebisingan visual yang menyembunyikan alarm penting.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 5A terbatas pada aturan warna dan kontras ISA-101 pada layar mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 4 menuju 5b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 5A adalah mewarnai latar belakang layar dengan hitam pekat biru neon sehingga teks sulit dibaca.</p>
  </details>
  <details>
  <summary><h3>B. Skala tipografi dan ukuran huruf terhadap jarak baca operator</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5B menguraikan pemilihan huruf sans-serif tegas dengan angka rata lebar (tabular numerals) (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 5B: menghitung tinggi huruf minimum agar angka proses terbaca nyaman pada jarak 0,6–1,5 meter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan huruf sans-serif tegas dengan angka rata lebar (tabular numerals)</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: memakai huruf dekoratif tipis berukuran kecil di atas gambar latar mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi karakter minimum (≈ 1/200 jarak baca), sans-serif, dan satuan jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur jarak pandang tipikal operator ke layar HMI. 2. Tetapkan ukuran teks angka utama jauh lebih besar dari label bantu. 3. Selalu sandingkan satuan SI (rpm, °C, bar) tepat di sebelah angka. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak baca 1 meter, tinggi karakter minimum sekitar 5 mm agar angka tekanan tidak salah dibaca antara 6 dan 8. Latihan: mengapa angka tabular (lebar tetap) penting untuk pembacaan berubah cepat? Jawab: agar posisi desimal tidak bergeser ke kiri-kanan saat nilainya berubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 5B berhenti pada standar keterbacaan tipografi HMI..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 5a ke 5c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 5B: memakai huruf dekoratif tipis berukuran kecil di atas gambar latar mesin.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan grafik batang analog dan indikator batas aman</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5C menguraikan kemudahan mengenali posisi nilai aktual terhadap batas alarm tinggi dan rendah (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5C, pembaca dapat menggantikan angka mentah saja dengan visualisasi rentang normal (bar/sparkline).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemudahan mengenali posisi nilai aktual terhadap batas alarm tinggi dan rendah</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menampilkan angka suhu 175 °C tanpa memberi petunjuk apakah batas amannya 150 °C atau 200 °C</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Moving analog indicator, rentang normal (pita biru/abu), dan penanda hi/lo.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan nilai aktual bersama penanda setpoint (segitiga). 2. Gambar pita batas aman normal sehingga operator tak perlu menghafal angka. 3. Tandai perubahan warna otomatis ketika penanda keluar pita aman. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Indikator level tangki berupa batang vertikal dengan pita normal 30–80% langsung memperlihatkan kecenderungan hampir kosong sebelum angka sempat dibaca. Latihan: apa keunggulan indikator analog bergerak dibanding angka digital murni? Jawab: menunjukkan konteks posisi nilai terhadap batas aman dalam sekejap.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 5C khusus membedah visualisasi konteks data proses di HMI mini..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 5b ke 5d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 5C berupa menampilkan angka suhu 175 °C tanpa memberi petunjuk apakah batas amannya 150 °C atau 200 °C.</p>
  </details>
  <details>
  <summary><h3>D. Adaptasi kecerahan layar terhadap pencahayaan lantai pabrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5D menguraikan pengaturan kecerahan (cd/m²), sudut kemiringan layar, dan lapisan anti-glare (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 5D adalah mengatasi pantulan lampu gantung pabrik (glare) dan perbedaan terang shift siang-malam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan kecerahan (cd/m²), sudut kemiringan layar, dan lapisan anti-glare</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menghilangkan opsi pengaturan kecerahan pada panel ruang gelap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luminans layar (nits), lapisan matte anti-glare, dan tudung pelindung cahaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa arah lampu langit-langit atau jendela terhadap permukaan layar. 2. Miringkan panel atau pasang anti-glare film bila tampak pantulan tajam. 3. Sediakan tombol pengatur kecerahan cepat untuk kondisi malam/redup. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Layar standar 250 nits di dekat pintu bongkar muat menjadi tidak terbaca saat siang; menaikkan kecerahan atau menambah pelindung samping mengembalikan kontras. Latihan: apa masalah utama layar kaca glossy di bawah lampu pabrik? Jawab: pantulan cahaya (glare) menutupi informasi proses.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 5D: penyesuaian pencahayaan fisik layar HMI..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 5c ke 5e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 5D yaitu menghilangkan opsi pengaturan kecerahan pada panel ruang gelap.</p>
  </details>
  <details>
  <summary><h3>E. Aksesibilitas warna ganda (double coding) untuk pencegahan salah tafsir</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5E menguraikan menggabungkan perbedaan warna dengan bentuk ikon, posisi, dan teks eksplisit (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 5E: menjamin informasi alarm tetap terbaca oleh operator dengan gangguan penglihatan warna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggabungkan perbedaan warna dengan bentuk ikon, posisi, dan teks eksplisit</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: membedakan status 'Mati' dan 'Jalan' semata-mata dari warna hijau dan merah yang sama bentuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Double coding (warna + bentuk + teks), simbol segitiga/persegi/lingkaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan prioritas alarm tidak hanya lewat warna, tetapi juga bentuk (segitiga merah kritis, persegi kuning sedang). 2. Tambahkan teks singkat seperti 'HI', 'LO', 'TRIP'. 3. Uji tampilan dalam mode grayscale untuk mengecek kejelasan. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat tangkapan layar diubah ke hitam-putih, alarm kritis tetap langsung dikenali karena berbentuk segitiga penuh bertanda '!' sementara status normal berupa teks polos. Latihan: cara cepat menguji apakah desain HMI sudah aman bagi pengguna buta warna? Jawab: tinjau layar dalam mode grayscale (hitam-putih).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 5E tidak melampaui prinsip keterbacaan inklusif di layar HMI..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 5 menuju bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 5E berupa membedakan status 'Mati' dan 'Jalan' semata-mata dari warna hijau dan merah yang sama bentuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ergonomi Panel dan Ergonomi Kognitif Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Membahas tinggi pasang panel, jangkauan lengan, beban memori kerja operator, serta prinsip pencegahan human error tanpa masuk ke ergonomi industri menyeluruh.</p>

  <details>
  <summary><h3>A. Ketinggian pasang panel dan sudut pandang nyaman operator berdiri</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6A menguraikan zona pandang nyaman di bawah garis mata agar leher tidak cepat lelah (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menentukan tinggi pusat layar HMI dan deretan tombol bagi operator berdiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona pandang nyaman di bawah garis mata agar leher tidak cepat lelah</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: memasang layar HMI setinggi 2 meter sehingga operator selalu mendongak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi layar (~1,3–1,6 m), tinggi tombol (~0,9–1,3 m), sudut pandang −15°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan layar utama sedikit di bawah garis mata rata-rata operator berdiri. 2. Letakkan tombol sering ditekan di kisaran tinggi siku hingga dada. 3. Hindari pemasangan di bawah lutut atau di atas kepala. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Panel mesin kemasan yang awalnya dipasang setinggi 0,6 m membuat operator membungkuk puluhan kali per jam; dinaikkan ke 1,2 m mengurangi keluhan punggung secara nyata. Latihan: berapa kisaran tinggi ideal pemasangan tombol operasi berdiri? Jawab: sekitar 0,9 hingga 1,3 meter dari lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 6A terbatas pada ergonomi fisik dasar pemasangan panel tunggal (bukan studi K3 menyeluruh)..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 5 menuju 6b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 6A adalah memasang layar HMI setinggi 2 meter sehingga operator selalu mendongak.</p>
  </details>
  <details>
  <summary><h3>B. Ruang gerak kaki, lengan, dan jarak aman dari komponen bergerak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6B menguraikan penempatan panel di area pandang langsung terhadap titik kerja mesin (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 6B: memastikan posisi berdiri operator bebas dari bahaya jepit dan hambatan pintu kabinet.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan panel di area pandang langsung terhadap titik kerja mesin</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menempatkan panel kontrol menghadap dinding jauh dari pandangan titik kerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis pandang ke titik bahaya, radius ayun pintu panel, dan jarak jangkau lengan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan operator dapat melihat area kerja mesin sambil menekan tombol kontrol. 2. Sisakan ruang bebas di depan panel agar pintu kabinet tidak menabrak mesin lain. 3. Jauhkan kabel gantung dari jalur kaki. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang lengan ayun (swing arm) memungkinkan operator mendekatkan layar saat setup sambil tetap melihat mata pisau di posisi aman. Latihan: mengapa panel tidak boleh membelakangi area kerja mesin saat mode manual/jog? Jawab: operator harus memantau pergerakan mekanis langsung saat menekan tombol.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 6B berhenti pada penempatan ergonomis relatif terhadap area bahaya mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 6a ke 6c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 6B: menempatkan panel kontrol menghadap dinding jauh dari pandangan titik kerja.</p>
  </details>
  <details>
  <summary><h3>C. Beban kognitif: batas informasi per layar dan prinsip chunking</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6C menguraikan pengaturan kepadatan visual supaya fokus tetap terjaga di kondisi tertekan (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6C, pembaca dapat mengelompokkan informasi terkait agar operator tidak kewalahan memproses angka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan kepadatan visual supaya fokus tetap terjaga di kondisi tertekan</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menampilkan seluruh sensor diagnostik mentah di halaman operasi utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Chunking informasi, kepadatan layar (≤5–7 kelompok data), dan whitespace.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan data per subsistem fisik (mis. Pengumpan, Pemanas, Pemotong). 2. Sisakan ruang kosong antar kelompok sebagai pemisah alami. 3. Pindahkan parameter jarang dipakai ke layar sekunder. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Halaman yang merangkum 40 angka dalam satu tabel rapat dipecah menjadi 4 blok kartu ringkas berisi 3 angka utama tiap blok sehingga mudah dipindai. Latihan: apa tujuan memberi ruang kosong (whitespace) di layar HMI? Jawab: membantu mata memisahkan kelompok data secara cepat dan mengurangi beban kognitif.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 6C khusus membedah prinsip ergonomi kognitif terapan tanpa psikologi kognitif penuh..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 6b ke 6d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 6C berupa menampilkan seluruh sensor diagnostik mentah di halaman operasi utama.</p>
  </details>
  <details>
  <summary><h3>D. Kesadaran situasional (Situational Awareness) dalam deteksi dini</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6D menguraikan tiga tingkat kesadaran situasional: persepsi, pemahaman, dan proyeksi masa depan (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 6D adalah merancang indikator tren mini agar operator melihat perubahan sebelum trip terjadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga tingkat kesadaran situasional: persepsi, pemahaman, dan proyeksi masa depan</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: membuat operator baru mengetahui masalah tepat ketika mesin sudah berhenti total</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tren singkat (sparkline), panah arah laju (naik/turun), dan estimasi waktu penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan tren 15–30 menit terakhir di samping angka tekanan/suhu penting. 2. Beri indikator arah laju perubahan (↑ atau ↓). 3. Beri waktu reaksi cukup bagi operator sebelum nilai menyentuh batas trip. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan sparkline suhu motor 20 menit terakhir yang merangkak naik, operator dapat membersihkan saringan kipas sebelum motor sempat trip kepanasan. Latihan: apa manfaat utama tren mini dibanding angka sesaat? Jawab: membantu operator memproyeksikan bahaya sebelum batas alarm tercapai.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 6D: konsep situasional HMI tingkat pengantar..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 6c ke 6e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 6D yaitu membuat operator baru mengetahui masalah tepat ketika mesin sudah berhenti total.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan kekeliruan manusia: konsistensi model mental dan umpan balik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6E menguraikan keselarasan antara tata letak fisik mesin (kiri-ke-kanan) dengan posisi di layar (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 6E: memberikan umpan balik visual/audio langsung setiap kali tombol ditekan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keselarasan antara tata letak fisik mesin (kiri-ke-kanan) dengan posisi di layar</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menggambar skema mesin terbalik arah dari posisi nyata operator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Umpan balik seketika (<200 ms), pemetaan spasial kiri-ke-kanan, dan undo/cancel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun gambar alur proses di layar searah dengan aliran bahan fisik mesin. 2. Tampilkan perubahan warna/animasi singkat saat perintah diterima PLC. 3. Sediakan pesan status jelas saat aksi menunggu syarat. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika bahan baku di lantai bergerak dari kiri ke kanan, grafik di layar wajib mengikuti kiri ke kanan agar operator tidak salah mematikan konveyor kiri saat maksudnya kanan. Latihan: apa risiko jika layar HMI tidak memberi umpan balik saat tombol ditekan? Jawab: operator mengira tombol macet lalu menekan berulang kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 6E tidak melampaui pengurangan human error di sisi panel operator..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 6 menuju bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 6E berupa menggambar skema mesin terbalik arah dari posisi nyata operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Dasar Manajemen Alarm Mesin Mengacu ANSI/ISA-18.2-2016</h2></summary>
<p><strong>Catatan:</strong> Menerapkan prinsip inti ANSI/ISA-18.2-2016 untuk merancang alarm yang benar-benar memerlukan aksi operator dan bebas banjir alarm.</p>

  <details>
  <summary><h3>A. Definisi resmi alarm versus status dan notifikasi informasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7A menguraikan kriteria ISA-18.2: jika tidak ada respon operator yang diharapkan, jangan jadikan alarm (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu membedakan alarm sejati yang menuntut tindakan operator dari pesan status biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria isa-18.2: jika tidak ada respon operator yang diharapkan, jangan jadikan alarm</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: menjadikan semua log status normal sebagai alarm merah berbunyi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alarm (butuh aksi + ada konsekuensi), peringatan/advisory, dan event log.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau setiap pesan mesin: tanyakan 'Apa yang harus dilakukan operator?'. 2. Bila tidak ada aksi nyata, pindahkan pesan ke Event Log atau status biasa. 3. Hindari bunyi buzzer untuk pemberitahuan siklus rutin selesai. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesan 'Pintu Penutup Terbuka saat Auto' adalah alarm karena butuh aksi tutup pintu; pesan 'Motor Pemanas Mencapai Setpoint' cukup status informasi biasa. Latihan: apa syarat utama sebuah kondisi layak disebut alarm menurut ISA-18.2? Jawab: memerlukan tindakan operator tepat waktu untuk mencegah konsekuensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 7A terbatas pada penerapan prinsip dasar alarm ANSI/ISA-18.2-2016 pada satu mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 6 menuju 7b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 7A adalah menjadikan semua log status normal sebagai alarm merah berbunyi.</p>
  </details>
  <details>
  <summary><h3>B. Penetapan prioritas alarm (Kritis, Tinggi, Sedang, Rendah)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7B menguraikan distribusi sehat agar mayoritas alarm tidak semuanya dicap Kritis (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 7B: memprioritaskan alarm berdasarkan tingkat keparahan dampak dan waktu respons tersedia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi sehat agar mayoritas alarm tidak semuanya dicap kritis</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: menetapkan prioritas alarm menurut selera pemrogram tanpa kriteria risiko</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Critical/high/medium/low, matriks konsekuensi × waktu tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi konsekuensi (keselamatan, produk cacat, kerusakan mesin) dan waktu respons. 2. Batasi alarm prioritas tertinggi hanya untuk kondisi bahaya segera. 3. Pastikan warna dan bunyi berbeda untuk tiap tingkat prioritas. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Beban berlebih motor utama (bisa merusak dalam detik) diberi prioritas Tinggi/Kritis, sedangkan bahan baku tinggal 20% (waktu 15 menit) diberi prioritas Rendah. Latihan: mengapa berbahaya jika 80% alarm diberi label Kritis? Jawab: operator tidak lagi dapat membedakan mana kondisi darurat sebenarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 7B berhenti pada prioritisasi alarm sederhana tingkat mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7a ke 7c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 7B: menetapkan prioritas alarm menurut selera pemrogram tanpa kriteria risiko.</p>
  </details>
  <details>
  <summary><h3>C. Rasionalisasi alarm: setpoint, deadband, dan time delay</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7C menguraikan penyetelan selisih mati (hysteresis) dan jeda tunda sebelum alarm muncul (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7C, pembaca dapat mengurangi alarm berkedip berulang (chattering) memakai deadband dan filter waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyetelan selisih mati (hysteresis) dan jeda tunda sebelum alarm muncul</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: menonaktifkan sensor alarm selamanya demi mengatasi bunyi chattering</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deadband (hysteresis), on-delay timer t_d, dan chattering alarm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika nilai sensor berfluktuasi di sekitar batas, tambahkan deadband (mis. 2–5%). 2. Tambahkan on-delay (mis. 1–3 detik) untuk gangguan transien singkat yang wajar. 3. Dokumentasikan alasan setiap angka deadband/delay. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor tekanan udara di batas 5,0 bar yang bergetar 4,9–5,1 bar memicu 20 alarm/menit; memberi deadband 0,3 bar dan delay 2 detik menghilangkannya total. Latihan: apa akibat langsung jika alarm tidak memakai deadband pada sinyal berisik? Jawab: terjadi chattering (alarm hidup-mati beruntun).</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 7C khusus membedah penyetelan dasar mencegah alarm palsu berulang..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 7b ke 7d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 7C berupa menonaktifkan sensor alarm selamanya demi mengatasi bunyi chattering.</p>
  </details>
  <details>
  <summary><h3>D. Menulis teks pesan alarm yang jelas dan langsung mengarah ke aksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7D menguraikan mengganti kode angka kriptik dengan kalimat ringkas berbahasa Indonesia jelas (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 7D adalah menyusun format pesan alarm berisi lokasi, kondisi, dan tindakan korektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti kode angka kriptik dengan kalimat ringkas berbahasa indonesia jelas</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: hanya menampilkan nomor error integer seperti 'Fault 37' tanpa penjelasan teks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur teks: [kode] [unit/tag] – [kondisi] – [aksi operator].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sebutkan nama bagian mesin yang dikenali operator secara fisik. 2. Jelaskan kondisi abnormalnya secara spesifik. 3. Beri petunjuk singkat tindakan awal yang aman. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesan 'E104 ERR' diganti menjadi 'Pemanas Seal 2 Suhu Tinggi (>205°C) — Cek SSR & pendingin'. Latihan: komponen apa yang wajib ada dalam pesan alarm agar operator langsung bertindak cepat? Jawab: lokasi/unit, kondisi gangguan, dan saran tindakan singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 7D: standar penulisan teks alarm di HMI mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7c ke 7e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 7D yaitu hanya menampilkan nomor error integer seperti 'Fault 37' tanpa penjelasan teks.</p>
  </details>
  <details>
  <summary><h3>E. Target kinerja alarm sederhana dan pencegahan alarm flood</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7E menguraikan penggunaan log alarm sederhana untuk mengidentifikasi 5 alarm paling sering muncul (bad actors) (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 7E: memantau jumlah alarm per jam serta mengenali gejala banjir alarm (alarm flood).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan log alarm sederhana untuk mengidentifikasi 5 alarm paling sering muncul (bad actors)</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: membiarkan ratusan alarm lama berbunyi sepanjang shift sebagai 'hal biasa'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bad actor alarms, laju alarm per 10 menit, dan kondisi flood.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah alarm yang terjadi selama satu shift normal. 2. Urutkan 5 alarm paling sering muncul (bad actors). 3. Perbaiki akar mekanis, deadband, atau supresi keadaan mesin mati agar laju alarm tetap rendah. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu sensor pintu longgar menyumbang 60% dari seluruh alarm satu minggu; memperbaikinya langsung mengembalikan kepercayaan operator terhadap sistem alarm. Latihan: apa yang dimaksud kondisi alarm flood? Jawab: terlalu banyak alarm muncul berbarengan dalam waktu singkat sehingga melampaui kemampuan operator merespons.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 7E tidak melampaui metrik kinerja alarm dasar tingkat mesin mengacu ANSI/ISA-18.2-2016..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 7 menuju bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 7E berupa membiarkan ratusan alarm lama berbunyi sepanjang shift sebagai 'hal biasa'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Visualisasi dan Aksi Operator untuk Alarm di Layar HMI</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan aturan manajemen alarm ANSI/ISA-18.2 ke tampilan layar, banner, daftar aktif, dan histori sesuai ANSI/ISA-101.</p>

  <details>
  <summary><h3>A. Banner alarm tetap dan indikator jumlah alarm aktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8A menguraikan penampilan 1–2 alarm paling kritis atau terbaru beserta hitungan total aktif (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu merancang area banner di puncak layar agar alarm tertinggi selalu terlihat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penampilan 1–2 alarm paling kritis atau terbaru beserta hitungan total aktif</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menggunakan pop-up layar penuh berulang kali untuk setiap peringatan ringan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alarm banner, badge jumlah aktif, dan tombol pintas menuju daftar alarm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sisakan baris atas tetap untuk banner alarm di semua halaman. 2. Urutkan tampilan berdasarkan prioritas tertinggi lalu waktu terbaru. 3. Sentuh banner untuk langsung melompat ke halaman Daftar Alarm lengkap. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat operator sedang mengatur kecepatan di halaman Setup, alarm 'Tekanan Udara Rendah' langsung muncul di baris atas tanpa menutup bidang angka yang sedang disunting. Latihan: urutan apa yang ideal pada banner alarm terbatas? Jawab: prioritas tertinggi terlebih dahulu, lalu waktu terbaru.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 8A terbatas pada komponen visual banner alarm pada layar HMI mini..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 7 menuju 8b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 8A adalah menggunakan pop-up layar penuh berulang kali untuk setiap peringatan ringan.</p>
  </details>
  <details>
  <summary><h3>B. Siklus status alarm: Active, Unacknowledged, Acknowledged, Cleared</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8B menguraikan kejelasan kapan gangguan sudah ditangani secara fisik dibanding hanya ditekan tombol ACK (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 8B: membedakan empat kondisi status alarm melalui kombinasi warna, teks, dan kedip.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kejelasan kapan gangguan sudah ditangani secara fisik dibanding hanya ditekan tombol ack</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: menghapus baris alarm dari layar begitu operator menekan tombol ACK</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Active unack (berkedip), active ack (stabil), returned/cleared (normal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan alarm baru belum diakui dengan berkedip dan suara. 2. Setelah ACK ditekan, hentikan kedip dan suara namun tetap tampilkan di daftar selama masih aktif. 3. Hapus dari daftar aktif hanya bila kondisi fisik sudah kembali normal dan sudah di-ACK. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alarm panas berlebih tetap muncul sebagai baris stabil merah di layar meski suara sudah dimatikan lewat ACK, sampai suhu benar-benar turun di bawah batas aman. Latihan: apakah menekan ACK berarti memperbaiki gangguan fisik mesin? Jawab: tidak, hanya menandakan operator telah mengetahui adanya alarm.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 8B berhenti pada visualisasi state machine alarm dasar..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 8a ke 8c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 8B: menghapus baris alarm dari layar begitu operator menekan tombol ACK.</p>
  </details>
  <details>
  <summary><h3>C. Halaman Daftar Alarm Aktif dan Histori Alarm singkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8C menguraikan pencatatan timestamp kemunculan, waktu ACK, dan waktu pulih untuk analisis shift (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8C, pembaca dapat memisahkan tampilan gangguan yang sedang terjadi dari arsip gangguan sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan timestamp kemunculan, waktu ack, dan waktu pulih untuk analisis shift</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: menggabungkan ratusan alarm lama bersama alarm aktif dalam satu daftar acak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Active alarm list, alarm history buffer, dan timestamp hh:mm:ss.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sediakan tab 'Aktif' untuk fokus penanganan saat ini. 2. Sediakan tab 'Histori' (mis. 500–1.000 kejadian terakhir) untuk penyelidikan teknis. 3. Sertakan stempel waktu, kode, prioritas, dan durasi tiap kejadian. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi shift pagi mengecek Histori Alarm dan menemukan 12 kejadian lonjakan arus singkat pada motor 2 sepanjang malam lalu segera memeriksa bantalan. Latihan: informasi waktu apa yang wajib tercatat di setiap baris histori alarm? Jawab: waktu aktif, waktu ACK, dan waktu kembali normal (cleared).</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 8C khusus membedah manajemen daftar dan histori alarm lokal di memori HMI..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 8b ke 8d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 8C berupa menggabungkan ratusan alarm lama bersama alarm aktif dalam satu daftar acak.</p>
  </details>
  <details>
  <summary><h3>D. Penyaringan (shelving) dan supresi alarm saat mesin berhenti</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8D menguraikan supresi otomatis berbasis mode operasi agar panel tidak ramai saat startup (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 8D adalah mencegah alarm tidak relevan muncul ketika mesin memang sengaja dalam mode Stop/Maintenance.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Supresi otomatis berbasis mode operasi agar panel tidak ramai saat startup</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: mematikan alarm tekanan secara permanen hanya supaya layar bersih saat idle</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alarm suppression by state (stop/idle/setup) dan shelving sementara berbatas waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai alarm proses yang hanya bermakna saat mesin berjalan Auto. 2. Nonaktifkan alarm tersebut otomatis ketika mode berubah ke Stop/Cleaning. 3. Jika menyediakan shelving manual, wajib berikan batas waktu kedaluwarsa dan log. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pembersihan mesin tanpa bahan baku, alarm 'Sensor Produk Kosong' disupresi otomatis sehingga tidak mengganggu teknisi. Latihan: mengapa shelving manual harus memiliki batas waktu otomatis? Jawab: agar alarm penting tidak lupa diaktifkan kembali saat produksi berlanjut.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 8D: konsep supresi alarm kontekstual mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 8c ke 8e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 8D yaitu mematikan alarm tekanan secara permanen hanya supaya layar bersih saat idle.</p>
  </details>
  <details>
  <summary><h3>E. Halaman panduan bantuan cepat (troubleshooting card) pada alarm</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8E menguraikan memangkas waktu downtime dengan menyajikan 3 langkah pemeriksaan aman tepat di depan operator (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 8E: menautkan baris alarm langsung ke daftar periksa pemulihan ringkas di layar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memangkas waktu downtime dengan menyajikan 3 langkah pemeriksaan aman tepat di depan operator</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menulis paragraf teori panjang di layar alarm sehingga tidak dibaca saat darurat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Help pop-up, ceklist pemeriksaan 3 langkah, dan kode komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih 10 alarm paling sering terjadi di mesin. 2. Tulis maksimal 3–4 langkah pemeriksaan fisik singkat (termasuk peringatan keamanan). 3. Tautkan tombol '?' di sisi baris alarm ke halaman panduan tersebut. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat alarm 'Sel Fotolistrik Kotor' muncul, menekan '?' menampilkan foto posisi sensor S14 dan instruksi mengelap dengan kain lembut kering. Latihan: manfaat langsung kartu bantuan di layar HMI bagi operator baru? Jawab: mempercepat pemulihan aman tanpa menunggu manual cetak dicari.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 8E tidak melampaui dukungan panduan aksi kontekstual di HMI mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 8 menuju bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 8E berupa menulis paragraf teori panjang di layar alarm sehingga tidak dibaca saat darurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Keselamatan Operasi: Emergency Stop, Deadman, dan Pemilihan Mode</h2></summary>
<p><strong>Catatan:</strong> Membahas antarmuka keselamatan mesin yang bersifat fisik-kritis: E-stop, enabling switch (deadman), two-hand control, dan pemilihan mode aman.</p>

  <details>
  <summary><h3>A. Persyaratan fisik tombol Emergency Stop (E-stop)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9A menguraikan warna jamur merah, latar kuning, penguncian mekanis, dan reset manual terpisah (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memastikan tombol E-stop selalu tersedia, berkontak mekanis pengunci, dan langsung menghentikan bahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Warna jamur merah, latar kuning, penguncian mekanis, dan reset manual terpisah</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: mengabelkan tombol E-stop hanya ke input biasa PLC tanpa sirkuit keselamatan independen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E-stop latching, latar kuning, direct opening action (nc), dan stop category 0/1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang tombol E-stop jamur merah berlatar kuning di titik operasi utama. 2. Gunakan kontak NC yang membuka paksa langsung ke sirkuit keselamatan (bukan lewat HMI). 3. Pastikan pelepasan kunci E-stop tidak langsung menghidupkan ulang mesin. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika operator menekan E-stop, relai keselamatan memutus daya motor (Category 0 atau pengereman terkendali Category 1); HMI hanya membaca statusnya untuk menampilkan pesan. Latihan: apa yang tidak boleh terjadi setelah tombol E-stop diputar kembali ke posisi semula? Jawab: mesin tidak boleh langsung menyala otomatis tanpa tombol Start terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 9A terbatas pada antarmuka keselamatan E-stop sesuai IEC 60204-1:2016 tanpa desain PLC safety rinci..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 8 menuju 9b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 9A adalah mengabelkan tombol E-stop hanya ke input biasa PLC tanpa sirkuit keselamatan independen.</p>
  </details>
  <details>
  <summary><h3>B. Enabling switch (deadman/3-position) untuk mode pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9B menguraikan posisi lepas (stop), posisi tengah (izin jalan), dan posisi tekan penuh akibat panik (stop) (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 9B: memahami cara kerja sakelar tiga posisi saat teknisi berada dekat zona gerak mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi lepas (stop), posisi tengah (izin jalan), dan posisi tekan penuh akibat panik (stop)</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: mengikat sakelar deadman dengan lakban atau karet agar mesin terus menyala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>3-position enabling device (off–on–off) dan mode gerak lambat (low speed).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan enabling switch khusus ketika pintu pengaman dibuka dalam mode Setup/Teach. 2. Izinkan gerak hanya saat ditekan stabil di posisi tengah. 3. Pastikan pelepasan atau remasan panik penuh langsung memutus gerak. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika teknisi terkejut lalu meremas gagang enabling switch sekuat tenaga ke posisi 3, motor langsung berhenti demi mencegah cedera jepit. Latihan: pada posisi mana dari 3 posisi deadman switch mesin diizinkan bergerak? Jawab: hanya pada posisi tengah (posisi 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 9B berhenti pada prinsip perangkat enabling 3-posisi pada panel gerak lokal..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 9a ke 9c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 9B: mengikat sakelar deadman dengan lakban atau karet agar mesin terus menyala.</p>
  </details>
  <details>
  <summary><h3>C. Two-hand control untuk mencegah tangan masuk zona pres</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9C menguraikan syarat penekanan serentak kedua tombol (window ≤0,5 s) dan pencegahan pengikatan satu tombol (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9C, pembaca dapat memastikan kedua tangan operator berada aman di luar zona bahaya saat mesin bekerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat penekanan serentak kedua tombol (window ≤0,5 s) dan pencegahan pengikatan satu tombol</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: mengganti dua tombol fisik dengan satu tombol besar tanpa pelindung bahaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Synchronism window (≤0,5 detik), pelindung antar tombol, dan pelepasan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan dua tombol berjarak sehingga mustahil ditekan satu tangan atau siku. 2. Wajibkan kedua tombol ditekan hampir serentak (umumnya selisih ≤0,5 s). 3. Lepas kedua tombol sebelum siklus berikutnya boleh dimulai. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin pres pemotong karton, jika satu tombol ditekan terus dengan beban berat, siklus berikutnya tidak dapat dimulai karena syarat sinkronisasi meleset. Latihan: mengapa jendela waktu sinkronisasi ≤0,5 detik diterapkan? Jawab: mencegah operator memanipulasi salah satu tombol agar tetap tertekan.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 9C khusus membedah pengantar antarmuka kontrol dua tangan pada mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 9b ke 9d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 9C berupa mengganti dua tombol fisik dengan satu tombol besar tanpa pelindung bahaya.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan mode aman (Auto, Manual, Setup) dengan sakelar kunci</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9D menguraikan interlock agar mode berbeda tidak pernah aktif bersamaan (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 9D adalah merancang mekanisme pemilihan mode yang membatasi kecepatan dan fungsi berbahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interlock agar mode berbeda tidak pernah aktif bersamaan</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: membiarkan kunci mode Setup selalu tertancap di pintu panel setiap hari</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Key selector switch, safe limited speed, dan perpindahan mode non-start.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan hanya satu mode yang sah aktif dalam satu waktu. 2. Batasi akses mode Setup/Maintenance memakai kunci fisik atau otorisasi ketat. 3. Pastikan memindahkan sakelar mode selalu menghentikan siklus aktif terlebih dahulu. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat kunci dipindah dari Auto ke Manual, seluruh keluaran penggerak berhenti dan operator harus menekan tombol Jog terpisah sambil menahan pelindung aman. Latihan: siapa yang berhak memegang kunci mode Maintenance/Setup? Jawab: personel terlatih yang berwenang sesuai prosedur keselamatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 9D: keamanan operasional pemilihan mode pada panel mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 9c ke 9e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 9D yaitu membiarkan kunci mode Setup selalu tertancap di pintu panel setiap hari.</p>
  </details>
  <details>
  <summary><h3>E. Status interlock dan tampilan alasan kunci di layar HMI</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9E menguraikan pengurangan godaan bypass sensor karena operator langsung tahu titik penyebab interlock (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 9E: menampilkan dengan transparan pintu atau sensor mana yang sedang mencegah mesin jalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan godaan bypass sensor karena operator langsung tahu titik penyebab interlock</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menampilkan pesan 'Interlock Aktif' polos tanpa menyebutkan pintu atau sensor mana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interlock summary screen, status pintu/tirai cahaya, dan reset syarat aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat 1 halaman 'Status Keselamatan' yang mencantumkan seluruh pintu, E-stop, dan tirai cahaya. 2. Sorot jelas komponen mana yang terbuka/terhalang. 3. Bedakan perintah 'Reset Safety' (fisik) dari 'Start Cycle'. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Operator segera melihat ikon 'Pintu Pengaman Belakang #2 Terbuka' pada layar sehingga tidak perlu memanggil teknisi hanya untuk mencari penyebab mesin menolak Start. Latihan: mengapa transparansi status interlock di HMI turut mendukung keselamatan? Jawab: mempercepat penanganan benar sehingga mengurangi dorongan operator mem-bypass sensor.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 9E tidak melampaui visualisasi keselamatan di layar HMI tanpa mengubah fungsi perangkat keselamatan fisik..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 9 menuju bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 9E berupa menampilkan pesan 'Interlock Aktif' polos tanpa menyebutkan pintu atau sensor mana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Koneksi HMI Mesin ke Sistem Kontrol Atas (PLC Lokal)</h2></summary>
<p><strong>Catatan:</strong> Membahas arsitektur pertukaran tag dasar antara HMI mini dan PLC lokal, penanganan putus komunikasi, dan pembaruan layar tanpa membahas konfigurasi SCADA pabrik.</p>

  <details>
  <summary><h3>A. Pemetaan tag terstruktur antara memori PLC dan objek HMI</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10A menguraikan pemisahan blok memori baca-saja (status/PV), baca-tulis (SP/resep), dan alarm (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menyusun penamaan tag konsisten agar mudah dipelihara dan diintegrasikan ke sistem atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan blok memori baca-saja (status/pv), baca-tulis (sp/resep), dan alarm</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menyebar puluhan tag HMI secara acak di alamat register tanpa penamaan jelas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi nama tag [unit]_[sinyal]_[tipe], alamat register, dan satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan seluruh tag HMI ke dalam satu struktur memori terdedikasi di PLC. 2. Pisahkan tag perintah dari tag status balik. 3. Dokumentasikan rentang min/max dan satuan pada lembar daftar tag. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tag `Heater1_PV_C`, `Heater1_SP_C`, dan `Heater1_Alm_Hi` langsung dapat dibaca oleh insinyur baru tanpa harus membuka diagram ladder terlebih dahulu. Latihan: mengapa tag HMI sebaiknya dikelompokkan dalam satu blok memori khusus? Jawab: mempercepat polling komunikasi dan memudahkan dokumentasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 10A terbatas pada penataan tag di batas HMI–PLC lokal tanpa membahas protokol pabrik (Buku 20/21)..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 9 menuju 10b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 10A adalah menyebar puluhan tag HMI secara acak di alamat register tanpa penamaan jelas.</p>
  </details>
  <details>
  <summary><h3>B. Laju pembaruan layar (scan/polling rate) dan optimasi beban PLC</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10B menguraikan membedakan tag cepat (100–250 ms) dari angka lambat (1–2 s) agar CPU tidak jenuh (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 10B: menentukan periode polling proporsional terhadap kecepatan perubahan informasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan tag cepat (100–250 ms) dari angka lambat (1–2 s) agar cpu tidak jenuh</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menyetel seluruh ratusan tag layar pada laju tercepat 50 ms secara bersamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polling interval, update on change, dan beban komunikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Atur laju cepat (100–250 ms) hanya untuk tombol sesaat dan status motor utama. 2. Atur suhu, penghitung shift, dan diagnostik di laju 500–2.000 ms. 3. Pastikan HMI hanya melakukan polling tag yang sedang tampil di layar aktif (kecuali alarm). (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan polling 40 tag suhu dari 50 ms menjadi 1.000 ms menghemat beban komunikasi PLC drastis tanpa terasa lambat oleh mata operator. Latihan: tag mana yang tetap wajib di-polling meski halamannya sedang tidak dibuka? Jawab: tag alarm dan status keselamatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 10B berhenti pada optimasi laju pembaruan tag HMI lokal..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10a ke 10c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 10B: menyetel seluruh ratusan tag layar pada laju tercepat 50 ms secara bersamaan.</p>
  </details>
  <details>
  <summary><h3>C. Indikator kesehatan komunikasi dan perilaku aman saat putus tautan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10C menguraikan pencegahan layar membeku menampilkan angka palsu seolah mesin masih aman berjalan (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10C, pembaca dapat mendeteksi putusnya kabel HMI–PLC memakai heartbeat dan menampilkan peringatan jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan layar membeku menampilkan angka palsu seolah mesin masih aman berjalan</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: membiarkan nilai terakhir beku tanpa indikator peringatan ketika koneksi terputus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Heartbeat bit, communication timeout, dan tanda kualitas data (#### / stale).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sediakan satu bit detak (heartbeat) yang di-toggle periodik antara PLC dan HMI. 2. Bila detak beku >2 detik, tampilkan spanduk 'KOMUNIKASI TERPUTUS'. 3. Ganti angka proses lama dengan tanda '---' agar tidak menyesatkan operator. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat kabel patch HMI kendor, layar segera meredupkan kontrol sentuh dan memunculkan indikator putus koneksi alih-alih tetap menampilkan suhu normal palsu 180 °C. Latihan: mengapa angka lama tidak boleh tetap tampil seperti biasa saat komunikasi putus? Jawab: operator dapat mengira mesin masih dalam kondisi stabil.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 10C khusus membedah pengawasan tautan lokal HMI–PLC..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 10b ke 10d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 10C berupa membiarkan nilai terakhir beku tanpa indikator peringatan ketika koneksi terputus.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi nilai setpoint dan pencegahan lonjakan nilai</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10D menguraikan pembatasan input numerik (min/max clamp) langsung di antarmuka maupun di PLC (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 10D adalah memastikan HMI membaca kembali nilai aktual setpoint dari PLC sesudah ditulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan input numerik (min/max clamp) langsung di antarmuka maupun di plc</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: hanya memvalidasi batas angka di HMI tanpa pengecekan ulang di program PLC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Range validation, confirmation read-back, dan satuan konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan batas nilai minimum dan maksimum pada kolom input numerik HMI. 2. Duplikasi pemeriksaan batas tersebut di dalam logika PLC sebagai pengaman akhir. 3. Tampilkan nilai yang berhasil disimpan dari PLC, bukan sekadar teks input sementara. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila operator salah mengetik suhu 1800 °C alih-alih 180 °C, batas aman maksimum 220 °C di HMI dan PLC langsung menolak input tersebut sebelum merusak pemanas. Latihan: mengapa validasi batas input wajib ada di sisi PLC selain di layar HMI? Jawab: mencegah nilai tak aman masuk jika ada perubahan lewat sumber komunikasi lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 10D: validasi dasar data masukan dari antarmuka ke PLC..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10c ke 10e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 10D yaitu hanya memvalidasi batas angka di HMI tanpa pengecekan ulang di program PLC.</p>
  </details>
  <details>
  <summary><h3>E. Penghubung ringkas dari HMI mesin menuju sistem atas (MES/SCADA)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10E menguraikan isolasi jaringan dan penyerahan desain SCADA/OEE ke Buku 21 dan Buku 55 (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 10E: mengidentifikasi ringkasan data mesin yang layak diekspos ke tingkat pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi jaringan dan penyerahan desain scada/oee ke buku 21 dan buku 55</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: mengizinkan server laporan pabrik menulis langsung ke keluaran katup mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tag ringkasan (status, count, alarm aktif), read-only export.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan paket data minimum untuk sistem atas (Running/Idle/Fault, jumlah produk, kode alarm). 2. Ekspos dalam mode baca-saja dari PLC/gateway agar tidak mengganggu kontrol lokal. 3. Rujuk arsitektur MES/OEE lengkap ke Buku 55. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>PLC mesin menyediakan 10 tag ringkasan (tanpa kontrol motor langsung) untuk dibaca dashboard lini pada Buku 55. Latihan: buku mana yang membahas integrasi mesin ke MES, OEE, dan monitoring energi? Jawab: Buku 55.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 10E tidak melampaui batas integrasi data ke tingkat atas tanpa membahas arsitektur SCADA pabrik..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 10 menuju bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 10E berupa mengizinkan server laporan pabrik menulis langsung ke keluaran katup mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Lokalisasi Bahasa, Simbol Universal, dan Panduan Visual</h2></summary>
<p><strong>Catatan:</strong> Menyusun teks ringkas yang bebas ambiguitas dan memanfaatkan ikon internasional agar panel mudah digunakan berbagai operator.</p>

  <details>
  <summary><h3>A. Penggunaan simbol grafis internasional untuk fungsi standar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11A menguraikan kombinasi ikon universal dengan teks singkat untuk perintah utama (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memilih ikon ISO/IEC baku agar fungsi inti langsung dipahami lintas bahasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi ikon universal dengan teks singkat untuk perintah utama</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menggunakan ikon abstrak dekoratif tanpa keterangan teks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ikon start, stop, pause, reset, warning (segitiga), dan lamp test.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan simbol sederhana bersudut tegas yang umum dikenal di industri. 2. Hindari metafora abstrak yang hanya dipahami pembuat layar. 3. Uji pemahaman simbol pada 2–3 operator tanpa penjelasan terlebih dahulu. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan ikon segitiga tanda seru untuk peringatan dan ikon panah melingkar untuk reset mempercepat pemindaian layar dibanding membaca kalimat panjang. Latihan: mengapa ikon baru yang tidak lazim sebaiknya tetap disertai teks singkat? Jawab: mengurangi risiko salah tafsir pada operator baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 11A terbatas pada penggunaan simbol pada layar HMI mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 10 menuju 11b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 11A adalah menggunakan ikon abstrak dekoratif tanpa keterangan teks.</p>
  </details>
  <details>
  <summary><h3>B. Kaidah penulisan label tombol ringkas dan berorientasi aksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11B menguraikan konsistensi istilah dan penghindaran singkatan membingungkan (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 11B: menulis label kata kerja yang langsung menjelaskan akibat penekanan tombol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi istilah dan penghindaran singkatan membingungkan</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: memberi nama tombol berupa alamat memori seperti 'M10.2'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola kata kerja: 'mulai siklus', 'hentikan', 'reset alarm', 'muat resep'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan 1–3 kata kerja aktif untuk tombol perintah. 2. Hindari singkatan internal tak baku (mis. 'RST_P_1'). 3. Samakan penamaan istilah antara label pintu panel dan halaman HMI. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol bertuliskan 'Tutup Katup' jauh lebih jelas daripada tombol bertanda 'KTV-01 OFF' bagi operator harian. Latihan: apa kelemahan memakai singkatan kriptik pemrogram di layar operator? Jawab: memperlambat pengambilan keputusan terutama saat situasi darurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 11B berhenti pada standar bahasa label antarmuka mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 11a ke 11c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 11B: memberi nama tombol berupa alamat memori seperti 'M10.2'.</p>
  </details>
  <details>
  <summary><h3>C. Dukungan multi-bahasa pada layar HMI mesin ekspor</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11C menguraikan pengelolaan tabel string terpisah agar penerjemahan tidak merusak tata letak tombol (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11C, pembaca dapat merencanakan ruang teks ekstra (25–30%) saat menyediakan pilihan bahasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelolaan tabel string terpisah agar penerjemahan tidak merusak tata letak tombol</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menulis teks permanen langsung ke dalam gambar bitmap tombol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Text table, margin panjang kata (+30%), dan tombol ganti bahasa cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan seluruh teks layar dalam satu tabel teks terindeks. 2. Sediakan ruang lebar tombol minimal 30% lebih longgar untuk bahasa yang kata-katanya lebih panjang. 3. Uji seluruh halaman pada masing-masing bahasa sebelum kirim. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kata 'Start' (5 huruf) menjadi 'Mulai' (5 huruf) atau 'Démarrer' (8 huruf); ruang longgar mencegah teks terpotong titik-titik. Latihan: mengapa semua teks antarmuka sebaiknya dipisah ke tabel string? Jawab: memudahkan terjemahan dan revisi istilah tanpa menggambar ulang halaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 11C khusus membedah desain dukungan bahasa pada HMI lokal..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 11b ke 11d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 11C berupa menulis teks permanen langsung ke dalam gambar bitmap tombol.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari ambiguitas status tombol toggle dua fungsi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11D menguraikan kejelasan apakah teks pada tombol menunjukkan 'status saat ini' atau 'aksi jika ditekan' (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 11D adalah memisahkan tampilan status aktual dari tombol perintah bila rawan membingungkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kejelasan apakah teks pada tombol menunjukkan 'status saat ini' atau 'aksi jika ditekan'</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: memakai tombol berwarna hijau bertuliskan 'OFF' untuk mematikan perangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dual-state button, label perintah eksplisit, dan indikator lampu terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hindari satu tombol berubah teks antara 'Hidup' dan 'Mati' tanpa indikator terpisah. 2. Gunakan dua tombol jelas ('NYALAKAN' dan 'MATIKAN') untuk aksi penting. 3. Tampilkan indikator status aktual jelas di sampingnya. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Operator sering ragu apakah tombol bertuliskan 'POMPA MATI' berarti 'pompa sedang mati' atau 'tekan untuk mematikan pompa'. Latihan: solusi desain paling jelas untuk mengganti tombol toggle ambigu? Jawab: pisahkan indikator status aktual dari tombol perintah.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 11D: pencegahan ambiguitas label kontrol layar..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 11c ke 11e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 11D yaitu memakai tombol berwarna hijau bertuliskan 'OFF' untuk mematikan perangkat.</p>
  </details>
  <details>
  <summary><h3>E. Panduan perawatan harian singkat berbasis gambar di layar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11E menguraikan checklist digital ringan bagi operator di akhir shift (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 11E: menyajikan diagram sederhana titik pelumasan atau pembersihan berkala di halaman Bantuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist digital ringan bagi operator di akhir shift</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: memuat file PDF ratusan halaman ke layar 7 inci yang lambat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Halaman bantuan visual, foto resolusi ringan, dan checklist harian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi 3–5 tugas perawatan operator (bersih sensor, cek tekanan, isi pelumas). 2. Sertakan skema sederhana lokasi titik tersebut di halaman Bantuan HMI. 3. Pastikan ukuran gambar ringan agar halaman tetap terbuka instan. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambar skema 2D kecil menunjukkan posisi filter udara F1 dan pengurasan kondensat harian membantu operator menjaga keandalan mesin. Latihan: mengapa gambar bantuan pada HMI mini harus dikompres ringan? Jawab: keterbatasan memori dan kecepatan prosesor panel lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 11E tidak melampaui fitur panduan visual lokal di layar HMI..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 11 menuju bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 11E berupa memuat file PDF ratusan halaman ke layar 7 inci yang lambat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tren Mini, Indikator Kinerja Sederhana, dan Feedback Produksi</h2></summary>
<p><strong>Catatan:</strong> Menampilkan informasi laju produksi, target shift, dan grafik tren singkat yang langsung membantu operator menjaga kestabilan mesin.</p>

  <details>
  <summary><h3>A. Pemilihan 3–5 metrik kunci di halaman utama operator</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12A menguraikan fokus pada variabel yang benar-benar bisa dikendalikan atau ditindaklanjuti operator (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu membatasi tampilan angka utama agar mudah dipantau dari jarak pandang kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus pada variabel yang benar-benar bisa dikendalikan atau ditindaklanjuti operator</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menampilkan angka keuangan pabrik yang tidak dapat dipengaruhi operator mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan aktual vs target, jumlah hasil baik, sisa waktu batch, status suhu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih maksimal 5 indikator utama untuk Beranda. 2. Pastikan tiap angka langsung relevan dengan tindakan operator. 3. Pindahkan statistik jangka panjang ke laporan MES/OEE (Buku 55). (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Beranda mesin pengisi, operator melihat: Kecepatan 82/90 btl/mnt, Hasil Bagus 4.120, Ditolak 18, Suhu Seal 180 °C, dan Status: JALAN. Latihan: mengapa menampilkan 25 angka di Beranda HMI mini kurang efektif? Jawab: menurunkan kecepatan pemindaian visual operator.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 12A terbatas pada pemilihan metrik lokal tingkat operator (bukan dashboard manajer shift Buku 55)..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 11 menuju 12b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 12A adalah menampilkan angka keuangan pabrik yang tidak dapat dipengaruhi operator mesin.</p>
  </details>
  <details>
  <summary><h3>B. Grafik tren mini (sparkline) durasi 15–60 menit</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12B menguraikan penempatan garis target/batas agar penyimpangan langsung terlihat secara visual (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 12B: menggunakan grafik garis sederhana untuk memperlihatkan kestabilan atau drift proses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan garis target/batas agar penyimpangan langsung terlihat secara visual</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menumpuk 8 kurva berbeda warna dalam satu grafik kecil layar 5 inci</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sparkline, jendela waktu 30 menit, garis sp dan garis batas alarm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih maksimal 1–2 variabel analog paling kritis (mis. suhu, tekanan, torsi). 2. Gambar garis target horizontal tipis sebagai acuan. 3. Gunakan skala sumbu Y tetap agar perubahan kecil maupun besar tidak membingungkan. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tren torsi poros yang perlahan merangkak naik dalam 45 menit memperingatkan adanya penumpukan kotoran sebelum motor sempat overload. Latihan: mengapa skala sumbu Y tetap lebih baik daripada auto-scale pada tren alarm? Jawab: auto-scale bisa membuat fluktuasi normal sangat kecil tampak seperti lonjakan ekstrem.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 12B berhenti pada tren jangka pendek pada memori lokal HMI..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12a ke 12c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 12B: menumpuk 8 kurva berbeda warna dalam satu grafik kecil layar 5 inci.</p>
  </details>
  <details>
  <summary><h3>C. Indikator pencapaian target produksi dan pacing shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12C menguraikan penggunaan progress bar sederhana untuk memotivasi kestabilan ritme kerja (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12C, pembaca dapat menampilkan perbandingan hasil aktual terhadap target jam/shift secara visual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan progress bar sederhana untuk memotivasi kestabilan ritme kerja</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: hanya menampilkan hitungan total produk tanpa memisahkan jumlah reject</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target count, actual count, scrap count, dan progress bar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung target proporsional terhadap waktu berjalan shift. 2. Tampilkan progress bar hasil aktual dan angka produk ditolak (reject) secara terpisah. 3. Hindari menampilkan pesan menyalahkan yang membuat stres berlebih. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Batang kemajuan menunjukkan 'Batch: 72% (3.600 / 5.000 unit)' sehingga operator tahu kapan gulungan kemasan baru harus disiapkan. Latihan: apa manfaat menampilkan angka produk reject bersebelahan dengan laju kecepatan? Jawab: menjaga operator tidak memacu kecepatan berlebih yang justru menaikkan cacat.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 12C khusus membedah umpan balik produksi dasar pada layar mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 12b ke 12d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 12C berupa hanya menampilkan hitungan total produk tanpa memisahkan jumlah reject.</p>
  </details>
  <details>
  <summary><h3>D. Menampilkan tren waktu henti singkat (micro-stop) terakhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12D menguraikan membantu operator dan mekanik langsung menemukan hambatan berulang (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 12D adalah mencatat 5 pemberhentian terakhir beserta penyebab utamanya untuk diskusi cepat shift.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membantu operator dan mekanik langsung menemukan hambatan berulang</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: memaksa operator mengetik esai panjang setiap kali mesin berhenti 1 menit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Durasi stop terakhir, alasan henti, dan hitungan kejadian/shift.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat waktu mulai dan selesai setiap mesin berhenti tidak terencana. 2. Minta operator memilih alasan singkat (1 sentuhan tombol kategori) bila berhenti >2 menit. 3. Tampilkan ringkasan 5 kejadian terakhir di tab Ringkasan. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga henti singkat berturut-turut dengan alasan 'Botol Macet di Infeed' langsung mengarahkan teknisi memeriksa pemandu rel. Latihan: mengapa kategori alasan henti di HMI harus sedikit dan jelas? Jawab: agar operator bersedia memilihnya cepat tanpa menunda restart mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 12D: umpan balik waktu henti lokal tingkat pengantar..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12c ke 12e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 12D yaitu memaksa operator mengetik esai panjang setiap kali mesin berhenti 1 menit.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas pencatatan lokal dan serah terima data ke Buku 55</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12E menguraikan menghindari penulisan memori flash berlebihan pada layar panel lokal (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 12E: menentukan berapa lama buffer histori lokal disimpan di HMI sebelum dikirim ke atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari penulisan memori flash berlebihan pada layar panel lokal</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menjadikan kartu SD HMI sebagai basis data produksi permanen satu-satunya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buffer fifo lokal, siklus simpan, dan ekspor data ke mes/historian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan data tren cepat di RAM atau buffer terbatas agar tidak merusak flash HMI. 2. Batasi ekspor permanen harian ke sistem historian atau server MES (Buku 55). 3. Beri notifikasi jika kapasitas log USB/SD lokal hampir penuh. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan buffer FIFO 7 hari, HMI tetap ringan namun aman menyimpan data sementara apabila jaringan pabrik terputus sesaat. Latihan: risiko teknis bila menulis tag cepat setiap 100 ms langsung ke kartu SD/flash HMI? Jawab: memperpendek umur pakai sel memori flash.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 12E tidak melampaui manajemen data lokal HMI menuju sistem pabrik..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 12 menuju bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 12E berupa menjadikan kartu SD HMI sebagai basis data produksi permanen satu-satunya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengujian Kegunaan (Usability Testing) dan Evaluasi Desain</h2></summary>
<p><strong>Catatan:</strong> Menyusun metode pengujian sederhana sebelum mesin dikirim agar tata letak, teks, dan alarm benar-benar bekerja baik bagi operator nyata.</p>

  <details>
  <summary><h3>A. Pengujian awal memakai prototipe layar (wireframe/simulasi)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13A menguraikan tinjauan cepat sketsa layar bersama 2–3 operator berpengalaman (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menemukan kelemahan navigasi dan label sebelum seluruh program PLC selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan cepat sketsa layar bersama 2–3 operator berpengalaman</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: baru menunjukkan layar HMI ke operator tepat pada hari serah terima mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wireframe, skenario tugas uji, dan daftar koreksi sebelum pengkodean.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat sketsa layar Beranda, Kontrol, Alarm, dan Resep. 2. Minta operator menunjuk di mana mereka akan mencari informasi dan tombol untuk 5 skenario. 3. Catat setiap keraguan atau salah sentuh lalu revisi segera. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji sketsa mengungkap bahwa operator lebih mudah memahami tombol 'Kembali ke Beranda' di kiri bawah dibanding kanan atas. Latihan: kapan waktu paling murah untuk memperbaiki struktur menu HMI? Jawab: pada tahap sketsa/wireframe sebelum pengkodean penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 13A terbatas pada evaluasi kegunaan dini tanpa riset laboratorium HCI formal..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 12 menuju 13b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 13A adalah baru menunjukkan layar HMI ke operator tepat pada hari serah terima mesin.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun skenario uji tugas kritis dan waktu respons</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13B menguraikan uji skenario realistis: henti darurat, baca alarm, ubah resep, dan temukan sensor fault (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 13B: mengukur berapa detik dan berapa sentuhan yang dibutuhkan operator saat situasi darurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji skenario realistis: henti darurat, baca alarm, ubah resep, dan temukan sensor fault</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menguji layar hanya oleh insinyur pembuat program itu sendiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu penyelesaian tugas (detik), jumlah sentuhan, dan tingkat keberhasilan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis 5–8 tugas nyata dari operasi harian hingga pemulihan alarm. 2. Amati operator menyelesaikan tugas tanpa bantuan pemrogram. 3. Perbaiki alur jika tugas kritis butuh >3 sentuhan atau membingungkan. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat simulasi alarm motor macet, 3 dari 3 operator menemukan penyebab dalam <5 detik melalui banner atas; namun 2 operator kebingungan mencari halaman kalibrasi sehingga labelnya diperjelas. Latihan: mengapa pemrogram sebaiknya diam saat mengamati operator menguji layar? Jawab: agar terlihat kebingungan nyata yang terjadi di lapangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 13B berhenti pada protokol uji skenario sederhana tingkat bengkel..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 13a ke 13c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 13B: menguji layar hanya oleh insinyur pembuat program itu sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Uji kondisi nyata: sarung tangan, cahaya pabrik, dan kebisingan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13C menguraikan pengujian memakai perlengkapan pelindung diri (APD) yang wajib dipakai operator (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13C, pembaca dapat memvalidasi keterbacaan fisik dan kepekaan sentuh di lingkungan kerja sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian memakai perlengkapan pelindung diri (apd) yang wajib dipakai operator</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menguji panel hanya di ruang kantor ber-AC dengan jari telanjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sarung tangan kerja, pantulan lampu ruangan, dan uji dengar buzzer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Minta operator menekan seluruh tombol fisik dan sentuh sambil memakai sarung tangan kerja. 2. Periksa silau layar dari beberapa sudut berdiri saat seluruh lampu ruangan menyala. 3. Pastikan buzzer alarm terdengar jelas dari jarak kerja terjauh. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Layar kapasitif gagal mendeteksi sentuhan sarung tangan karet tebal; temuan ini memicu penggantian ke layar resistif atau sarung tangan khusus. Latihan: mengapa uji tombol fisik wajib memakai APD kerja nyata? Jawab: jarak dan kepekaan tekan sangat berbeda dibanding jari telanjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 13C khusus membedah pengujian fisik lingkungan kerja saat FAT/SAT..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 13b ke 13d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 13C berupa menguji panel hanya di ruang kantor ber-AC dengan jari telanjang.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa inspeksi visual dan kesesuaian standar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13D menguraikan checklist objektif agar tidak ada halaman yang tertinggal memakai gaya lama (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 13D adalah memeriksa konsistensi warna, ukuran huruf, alarm, dan label sebelum persetujuan akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist objektif agar tidak ada halaman yang tertinggal memakai gaya lama</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menyetujui tampilan HMI secara subjektif dengan alasan 'sudah terlihat rapi'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit konsistensi: warna, font, ukuran tombol, satuan, dan status alarm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa setiap halaman menggunakan daftar periksa warna ISA-101 dan warna tombol IEC 60204-1. 2. Pastikan seluruh angka memiliki satuan SI dan batas input. 3. Pastikan tidak ada pesan error tanpa penjelasan. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daftar periksa menemukan 2 indikator status motor di halaman Setup masih memakai hijau terang sementara halaman lain memakai abu-abu netral. Latihan: manfaat utama checklist inspeksi sebelum FAT? Jawab: memastikan konsistensi di seluruh halaman secara terukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 13D: daftar periksa audit kualitas internal HMI..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 13c ke 13e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 13D yaitu menyetujui tampilan HMI secara subjektif dengan alasan 'sudah terlihat rapi'.</p>
  </details>
  <details>
  <summary><h3>E. Pengumpulan umpan balik pasca-komisioning 30 hari pertama</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13E menguraikan menangkap alarm palsu (bad actors) dan saran perbaikan teks dari pemakaian rutin (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 13E: melakukan satu putaran penyempurnaan kecil setelah mesin bekerja pada shift nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menangkap alarm palsu (bad actors) dan saran perbaikan teks dari pemakaian rutin</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: mengabaikan feedback operator setelah proyek dinyatakan selesai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinjauan 30 hari, log alarm aktif, dan revisi minor terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik data 5 alarm paling sering muncul setelah 30 hari produksi. 2. Kumpulkan catatan keluhan ringan dari operator tiap shift. 3. Terapkan revisi terukur pada teks, deadband, atau navigasi lalu arsipkan versinya. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi 30 hari mengungkapkan peringatan 'Sensor Tutup' sering berkedip saat pintu bergetar; penambahan delay 1 detik langsung meniadakan gangguan tersebut. Latihan: data objektif apa yang paling berguna pada tinjauan 30 hari HMI? Jawab: histori daftar alarm paling sering muncul (bad actors).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 13E tidak melampaui siklus perbaikan berkelanjutan sederhana pasca-serah terima..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 13 menuju bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 13E berupa mengabaikan feedback operator setelah proyek dinyatakan selesai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Dokumentasi, Backup, dan Pemeliharaan Panel HMI</h2></summary>
<p><strong>Catatan:</strong> Menjaga keberlangsungan operasi jangka panjang melalui panduan operator ringkas, arsip proyek HMI, dan perawatan perangkat fisik.</p>

  <details>
  <summary><h3>A. Arsip proyek sumber HMI, versi firmware, dan peta tag</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14A menguraikan kontrol versi agar penggantian unit layar rusak berlangsung cepat (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memastikan seluruh file proyek, font, dan konfigurasi komunikasi tersimpan aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontrol versi agar penggantian unit layar rusak berlangsung cepat</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: membiarkan satu-satunya salinan proyek HMI tersimpan di laptop teknisi lama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>File proyek sumber, backup runtime, versi firmware, dan daftar tag.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan salinan file sumber yang dapat disunting (bukan hanya file terkompilasi) di repositori terpusat. 2. Catat nomor seri, alamat IP/Node-ID, dan versi firmware layar. 3. Perbarui arsip setiap kali ada perubahan minor. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat layar 7 inci retak akibat benturan, teknisi dapat memuat ulang file backup ke unit baru dalam 15 menit tanpa membangun ulang halaman dari nol. Latihan: perbedaan file sumber proyek dan file runtime? Jawab: file sumber dapat diedit ulang untuk revisi, sedangkan runtime hanya untuk dijalankan layar.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 14A terbatas pada praktik pencadangan dan arsip perangkat HMI..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 13 menuju 14b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 14A adalah membiarkan satu-satunya salinan proyek HMI tersimpan di laptop teknisi lama.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun lembar panduan cepat 1 halaman (One-Point Lesson)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14B menguraikan panduan visual step-by-step yang langsung bisa dibaca saat operator baru bertugas (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 14B: membuat kartu laminasi ringkas di sisi panel untuk prosedur start, stop, dan pemulihan alarm.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panduan visual step-by-step yang langsung bisa dibaca saat operator baru bertugas</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menggantung manual teknis ratusan halaman yang jarang disentuh di ruang arsip</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>One-point lesson (opl), tangkapan layar utama, dan langkah pemulihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ringkas prosedur operasi dasar ke dalam 1 lembar bergambar. 2. Cantumkan arti warna stacklight dan cara reset alarm aman. 3. Laminasi dan pasang di dekat panel mesin. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Operator pengganti dapat menjalankan prosedur startup dengan benar tanpa menebak-nebak urutan tombol berkat panduan 1 halaman di samping panel. Latihan: informasi paling penting di lembar panduan cepat samping panel? Jawab: urutan startup/shutdown aman dan arti lampu stacklight.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 14B berhenti pada dokumentasi operasional tingkat operator lapangan..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 14a ke 14c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 14B: menggantung manual teknis ratusan halaman yang jarang disentuh di ruang arsip.</p>
  </details>
  <details>
  <summary><h3>C. Pemeliharaan fisik layar sentuh, gasket, dan pembersihan aman</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14C menguraikan pencegahan goresan, buram akibat pelarut kimia, serta kebocoran debu/uap (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14C, pembaca dapat memilih cairan pembersih yang tidak merusak permukaan layar atau gasket karet.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan goresan, buram akibat pelarut kimia, serta kebocoran debu/uap</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menekan layar sentuh menggunakan obeng atau benda tajam untuk menghemat tenaga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kain mikrofiber, pembersih netral non-aseton, dan inspeksi seal bezel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bersihkan layar memakai kain lembut lembap dan sabun netral ringan. 2. Hindari pelarut keras (aseton/thinner) atau semprotan air bertekanan langsung ke bezel. 3. Periksa kekencangan klem dan kondisi gasket panel secara berkala. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan pembersih berbahan pelarut kuat membuat lapisan pelindung layar sentuh buram permanen dalam beberapa minggu. Latihan: mengapa semprotan air bertekanan tinggi tidak boleh diarahkan langsung ke tepi layar HMI? Jawab: berisiko menembus gasket dan merusak elektronik dalam.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 14C khusus membedah perawatan preventif fisik panel HMI lokal..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 14b ke 14d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 14C berupa menekan layar sentuh menggunakan obeng atau benda tajam untuk menghemat tenaga.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur penggantian unit rusak dan verifikasi ulang keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14D menguraikan cek polaritas kabel, respons seluruh tombol, alarm, dan integritas E-stop (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 14D adalah memastikan unit layar atau tombol pengganti diuji penuh sebelum produksi dimulai lagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek polaritas kabel, respons seluruh tombol, alarm, dan integritas e-stop</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: langsung menyalakan produksi penuh usai mengganti komponen tanpa uji fungsi E-stop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi daya loto, uji kontinuitas tombol fisik, dan verifikasi alarm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Matikan daya dan terapkan prosedur keselamatan sebelum membuka pintu panel. 2. Ganti komponen rusak sesuai spesifikasi tegangan dan rating IP sama. 3. Uji fungsi tombol fisik, lampu, E-stop, dan komunikasi layar sebelum serah terima. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sesudah mengganti tombol Start yang macet, teknisi menguji respons Start, Stop, dan E-stop serta memastikan tidak ada kabel kendor di blok kontak. Latihan: langkah keselamatan wajib sebelum membongkar perangkat di dalam pintu panel? Jawab: isolasi dan penguncian sumber daya (LOTO).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 14D: prosedur perawatan korektif panel operator..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 14c ke 14e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 14D yaitu langsung menyalakan produksi penuh usai mengganti komponen tanpa uji fungsi E-stop.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa serah terima akhir proyek HMI mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14E menguraikan ketertelusuran penuh antara gambar elektrik, program PLC, proyek HMI, dan manual (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 14E: merangkum dokumen, backup, dan bukti uji sebagai syarat penutup proyek panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketertelusuran penuh antara gambar elektrik, program plc, proyek hmi, dan manual</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: menutup proyek tanpa menyerahkan kata sandi level Admin/Maintenance kepada pemilik mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dossier serah terima, tanda tangan operasi/teknik, dan daftar spare part.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi ketersediaan file backup HMI terbaru di server pabrik. 2. Pastikan daftar komponen penting (tombol, LED, relay, layar) tercantum sebagai spare part. 3. Lakukan briefing singkat 30 menit bersama perwakilan operator dan teknisi. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Serah terima lengkap memastikan seluruh tim dapat mengoperasikan, mendiagnosis, dan memelihara antarmuka mesin secara mandiri. Latihan: mengapa daftar spare part komponen panel perlu disertakan saat serah terima? Jawab: mempercepat pengadaan pengganti bila terjadi kerusakan mendadak.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 14E tidak melampaui kelengkapan serah terima proyek antarmuka mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 14 menuju bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 14E berupa menutup proyek tanpa menyerahkan kata sandi level Admin/Maintenance kepada pemilik mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Terpadu: Mendesain Panel & HMI Mesin Pengemas 7 Inci</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh prinsip Buku 54 ke dalam satu contoh utuh perancangan panel tombol, stacklight, layar HMI 7 inci, dan alarm ANSI/ISA-18.2.</p>

  <details>
  <summary><h3>A. Spesifikasi operasional dan profil pengguna mesin pengemas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15A menguraikan karakteristik pengguna (operator berdiri bersarung tangan, kebisingan 76 dB(A), cahaya terang) (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu merangkum kebutuhan kontrol fisik, layar, dan lingkungan kerja satu mesin pengemas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik pengguna (operator berdiri bersarung tangan, kebisingan 76 db(a), cahaya terang)</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: memulai gambar panel tanpa mengetahui kondisi pencahayaan dan APD operator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panel ip65, layar 7 inci anti-glare, 3 zona pemanas, 1 servo tarik, 1 konveyor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat seluruh input/output interaksi manusia (tombol, lampu, layar, buzzer). 2. Tetapkan kondisi lingkungan (debu tepung ringan, kelembapan sedang, pencahayaan atas). 3. Sepakati 3 level akses (Operator, Teknisi, Admin). (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena area pengemasan memakai sarung tangan tipis dan agak berdebu, panel dipilih bertipe tertutup IP65 dengan layar 7 inci anti-glare dan jarak tombol 50 mm. Latihan: data lingkungan apa yang memengaruhi pemilihan kecerahan layar? Jawab: intensitas dan arah pencahayaan ruangan di sekitar panel.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 15A terbatas pada spesifikasi kebutuhan awal studi kasus mesin pengemas..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 14 menuju 15b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 15A adalah memulai gambar panel tanpa mengetahui kondisi pencahayaan dan APD operator.</p>
  </details>
  <details>
  <summary><h3>B. Tata letak pintu panel fisik dan pemetaan stacklight</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15B menguraikan pemisahan zona layar (atas), zona operasi harian (tengah), dan zona darurat (tepi kanan) (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 15B: menempatkan E-stop, Start/Stop, Reset, selector mode, dan layar 7 inci secara ergonomis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan zona layar (atas), zona operasi harian (tengah), dan zona darurat (tepi kanan)</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menaruh tombol E-stop tersembunyi di sisi dalam pintu kabinet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi layar 1,40 m, tombol 1,10 m, stacklight 2,20 m (merah/kuning/hijau + buzzer).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan layar 7 inci di ketinggian ~1,40 m dengan sudut nyaman. 2. Letakkan Start (hijau berbibir), Stop (merah), Reset (biru), dan Key Selector (Auto/Man) pada baris rapi di bawah layar. 3. Pasang stacklight 3 warna + buzzer 88 dB(A) di tiang atas panel. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penataan ini menjaga alur tangan operator selalu berada di bawah garis pandang layar sehingga tidak menghalangi tampilan angka penting saat menekan tombol. Latihan: di mana warna merah ditempatkan pada stacklight mesin pengemas ini? Jawab: tingkat paling atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 15B berhenti pada rancangan fisik panel operator studi kasus..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 15a ke 15c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 15B: menaruh tombol E-stop tersembunyi di sisi dalam pintu kabinet.</p>
  </details>
  <details>
  <summary><h3>C. Peta halaman dan wireframe layar Beranda 7 inci</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15C menguraikan halaman Beranda, Kontrol Manual, Resep, Alarm (Aktif/Histori), dan Diagnostik I/O (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15C, pembaca dapat merancang 5 halaman terhubung maksimal 2 sentuhan dengan palet ISA-101 abu-abu redup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Halaman beranda, kontrol manual, resep, alarm (aktif/histori), dan diagnostik i/o</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: membuat 15 halaman menu bertumpuk untuk satu mesin pengemas sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Header status/alarm (12%), area proses (76%), bilah menu bawah 5 tombol lebar (12%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan alur mesin kiri-ke-kanan pada Beranda (Infeed → Seal → Cutter → Outfeed). 2. Sertakan indikator analog bergerak untuk suhu 3 zona pemanas dan angka laju/hasil/reject. 3. Kunci banner alarm di posisi atas pada kelima halaman. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Operator langsung melihat seluruh 3 zona pemanas dalam satu pandangan; ketika zona 2 keluar pita normal 175–185 °C, indikator langsung berubah kuning/merah. Latihan: berapa banyak tombol menu utama yang diletakkan di bilah bawah layar 7 inci? Jawab: 5 tombol lebar agar mudah disentuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 15C khusus membedah desain navigasi dan tata letak wireframe studi kasus..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 15b ke 15d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 15C berupa membuat 15 halaman menu bertumpuk untuk satu mesin pengemas sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Tabel rasionalisasi 12 alarm utama mengacu ANSI/ISA-18.2</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15D menguraikan contoh nyata: E-stop, pintu terbuka, pemanas tinggi/rendah, film putus, tekanan udara, motor overload (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 15D adalah merasionalisasi prioritas, deadband, delay, dan panduan aksi untuk 12 alarm inti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh nyata: e-stop, pintu terbuka, pemanas tinggi/rendah, film putus, tekanan udara, motor overload</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: memberikan prioritas Kritis tanpa delay pada semua 12 alarm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tag alarm, prioritas, setpoint, deadband, delay (s), teks aksi operator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Klasifikasikan tiap alarm (Kritis/Tinggi/Sedang/Rendah). 2. Tetapkan deadband dan on-delay agar bebas chattering. 3. Tulis pesan aksi singkat Bahasa Indonesia baku beserta status supresi saat mode Stop. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alarm 'Tekanan Udara Rendah (<5,0 bar)' diberi prioritas Sedang, deadband 0,3 bar, dan delay 2 s; aksi: 'Periksa katup suplai & filter regulator'. Latihan: mengapa alarm 'Film Habis' diberi prioritas lebih rendah dibanding 'Pintu Terbuka saat Auto'? Jawab: pintu terbuka berdampak langsung pada keselamatan jiwa sedangkan film habis hanya menghentikan produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 15D: contoh rasionalisasi alarm kompak studi kasus..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 15c ke 15e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 15D yaitu memberikan prioritas Kritis tanpa delay pada semua 12 alarm.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan uji skenario, kesimpulan, dan transisi ke Buku 55</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15E menguraikan evaluasi akhir 5 skenario operator dan penyerahan tag status/produksi/energi ke Buku 55 (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 15E: menutup studi kasus dengan verifikasi kegunaan dan daftar tag ekspor menuju MES/OEE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi akhir 5 skenario operator dan penyerahan tag status/produksi/energi ke buku 55</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: mencampur perancangan dashboard energi dan MES pabrik ke dalam proyek HMI 7 inci</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji skenario 5 tugas, checklist fat panel, dan tautan ke buku 55.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan 5 skenario uji (Start, Stop, Fault Suhu, Ganti Resep, Reset E-stop) dengan operator menggunakan sarung tangan. 2. Pastikan seluruh koreksi minor telah masuk ke arsip proyek HMI. 3. Siapkan tag ringkasan (status, count, reject, alarm code) untuk dibaca Buku 55. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil uji FAT menunjukkan seluruh operator menyelesaikan pemulihan alarm suhu dan pergantian resep di bawah 20 detik tanpa kesalahan tekan. Latihan: buku mana yang membahas pengolahan tag produksi dari HMI/PLC menjadi laporan OEE dan pemantauan energi? Jawab: Buku 55.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 15E tidak melampaui penutup studi kasus Buku 54 menuju Buku 55..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 15 menuju bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 15E berupa mencampur perancangan dashboard energi dan MES pabrik ke dalam proyek HMI 7 inci.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Desain Layar Diagnostik dan Pemeliharaan Mesin</h2></summary>
<p><strong>Catatan:</strong> Menyediakan antarmuka cepat bagi teknisi untuk memantau status sensor, I/O, dan jaringan internal tanpa harus membawa laptop.</p>

  <details>
  <summary><h3>A. Halaman status I/O digital dan analog terkelompok</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16A menguraikan indikator hidup/mati disertai label fungsi mekanis dan nomor terminal kabel (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menyajikan kondisi input/output PLC dalam kelompok modul fisik agar mudah ditelusuri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikator hidup/mati disertai label fungsi mekanis dan nomor terminal kabel</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: hanya menampilkan nomor alamat register mentah seperti `%I0.5` tanpa nama fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Status di/do, nilai analog mentah & skala teknik, serta alamat terminal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan tag sesuai slot modul fisik di dalam kabinet. 2. Tampilkan nomor terminal (mis. X0.4 / S12) sejajar dengan deskripsi bahasa manusia. 3. Pisahkan tampilan ini di balik tab Diagnostik agar tidak memenuhi Beranda. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mesin berhenti menunggu sensor, teknisi membuka tab Diagnostik dan langsung melihat 'DI05 — Sensor Tutup S12: OFF' sehingga pemeriksaan fisik langsung tepat sasaran. Latihan: mengapa nomor label sensor/terminal kabel penting ditampilkan di layar diagnostik? Jawab: menghubungkan pembacaan layar langsung ke titik ukur fisik di kabinet.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 16A terbatas pada desain tampilan diagnostik I/O lokal..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 15 menuju 16b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 16A adalah hanya menampilkan nomor alamat register mentah seperti `%I0.5` tanpa nama fungsi.</p>
  </details>
  <details>
  <summary><h3>B. Pemantauan kesehatan bus internal (status CAN/LIN) dari Buku 53</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16B menguraikan indikator hijau (OK), kuning (Warning), merah (Offline/Bus-Off) untuk tiap perangkat (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 16B: menampilkan ringkasan status konektivitas simpul bus internal secara visual sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikator hijau (ok), kuning (warning), merah (offline/bus-off) untuk tiap perangkat</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: membanjiri layar diagnostik dengan baris heksadesimal mentah yang sulit dipahami</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Node-id status, error counter ringkas, dan waktu hilang kontak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca bit status NMT/Heartbeat dan TEC/REC dari PLC (hasil integrasi Buku 53). 2. Gambar kotak simpul sederhana berlabel nama unit (Servo 1, Pemanas 2, Gateway LIN). 3. Sorot simpul yang terputus agar perbaikan cepat dilakukan. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat drive servo 2 mengalami kabel kendor, kotak 'Drive 2 (ID:2)' di halaman Diagnostik langsung berwarna merah bertanda 'OFFLINE'. Latihan: apakah rincian paket frame heksadesimal perlu ditampilkan di layar operator? Jawab: tidak, cukup ringkasan status sehat/warning/offline per modul.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 16B berhenti pada visualisasi kesehatan jaringan lokal pada HMI mini..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 16a ke 16c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 16B: membanjiri layar diagnostik dengan baris heksadesimal mentah yang sulit dipahami.</p>
  </details>
  <details>
  <summary><h3>C. Halaman informasi urutan langkah (Step Sequence) mesin otomatis</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16C menguraikan daftar langkah berurutan disertai syarat transisi aktif berikutnya (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16C, pembaca dapat membantu teknisi mengetahui tepat di langkah mana siklus otomatis sedang menunggu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar langkah berurutan disertai syarat transisi aktif berikutnya</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: membiarkan teknisi selalu menghubungkan laptop hanya untuk membaca langkah state machine</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Step number, deskripsi aksi, dan syarat transisi tunggu (waiting condition).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah siklus utama menjadi 6–10 langkah bernomor jelas. 2. Sorot langkah yang sedang aktif. 3. Tampilkan teks eksplisit syarat apa yang belum terpenuhi agar bisa melanjut ke langkah berikutnya. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesan 'Step 4: Segel Turun — Menunggu: Silinder Bawah (S08)' langsung menghentikan tebakan saat mesin terasa macet tanpa alarm. Latihan: mengapa halaman Step Sequence sangat membantu troubleshooting 'macet tanpa alarm'? Jawab: langsung menunjuk sensor syarat transisi yang belum aktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 16C khusus membedah diagnostik alur logika siklus pada layar HMI..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 16b ke 16d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 16C berupa membiarkan teknisi selalu menghubungkan laptop hanya untuk membaca langkah state machine.</p>
  </details>
  <details>
  <summary><h3>D. Indikator keausan komponen dan pengingat servis berkala</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16D menguraikan penampilan sisa jam menuju pelumasan atau penggantian pisau tanpa membuat alarm keras (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 16D adalah menghitung jumlah siklus atau jam kerja untuk mengingatkan jadwal perawatan preventif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penampilan sisa jam menuju pelumasan atau penggantian pisau tanpa membuat alarm keras</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: mengizinkan tombol Reset PM ditekan oleh Operator sehingga jadwal servis hilang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hour meter, cycle counter, interval servis, dan tombol konfirmasi reset pm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat jam operasi motor atau jumlah potongan pisau. 2. Tampilkan peringatan informasi (biru/kuning lembut) ketika sisa waktu mendekati 50 jam. 3. Sediakan tombol Reset PM khusus level Maintenance untuk memulai ulang hitungan. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penghitung potongan menunjukkan 'Pisau Potong: 48.200 / 50.000 siklus — Siapkan penggantian'; tim pemeliharaan dapat menyiapkan suku cadang saat pergantian shift. Latihan: apakah pengingat jadwal ganti oli sebaiknya menjadi alarm Kritis ber-buzzer? Jawab: tidak, cukup notifikasi peringatan perawatan terencana.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 16D: dukungan visual pemeliharaan preventif dasar di HMI lokal..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 16c ke 16e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 16D yaitu mengizinkan tombol Reset PM ditekan oleh Operator sehingga jadwal servis hilang.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan versi perangkat lunak dan kode kontak layanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16E menguraikan mempercepat dukungan teknis jarak jauh ketika pengguna melapor masalah (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 16E: menampilkan informasi versi PLC/HMI serta nomor seri mesin di halaman Tentang/Info.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mempercepat dukungan teknis jarak jauh ketika pengguna melapor masalah</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: lupa menaikkan angka versi saat mengunggah perbaikan logika baru ke mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Versi program plc, versi proyek hmi, nomor seri mesin, dan tanggal komisioning.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat halaman Info sederhana berisi versi perangkat lunak dan nomor seri mesin. 2. Cantumkan ID kontak dukungan teknis internal pabrik atau pembuat mesin. 3. Pastikan informasi diperbarui setiap ada pembaruan firmware. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat menelepon tim pemeliharaan, operator membacakan 'HMI v1.4 / PLC v2.1 / Seri PM-042' sehingga teknisi langsung membuka file proyek yang tepat. Latihan: manfaat mencantumkan versi firmware di layar Info HMI? Jawab: memastikan dukungan teknis merujuk versi logika yang benar-benar terpasang.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 16E tidak melampaui informasi identitas sistem pada antarmuka mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 16 menuju bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 16E berupa lupa menaikkan angka versi saat mengunggah perbaikan logika baru ke mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Antarmuka Audio, Haptik, dan Integrasi Umpan Balik Multi-Indra</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan kombinasi sinyal visual, suara, dan sensasi tekan tombol fisik secara seimbang di lingkungan lantai produksi.</p>

  <details>
  <summary><h3>A. Karakteristik suara alarm: frekuensi, pola jeda, dan daya tembus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17A menguraikan penggunaan pola bunyi terputus-putus (pulsa) yang tidak memicu kepanikan berlebih (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu membedakan nada peringatan lembut dari nada darurat kritis agar cepat dikenali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan pola bunyi terputus-putus (pulsa) yang tidak memicu kepanikan berlebih</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: menyetel volume alarm ke level maksimum menyakitkan telinga di ruang sunyi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi nada (500–2.500 hz), duty cycle pulsa, dan level db(a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan pola nada lambat untuk peringatan bahan habis. 2. Gunakan pola nada cepat dan tegas untuk bahaya/fault mesin. 3. Hindari sirene kontinu melengking yang membuat operator buru-buru mematikan suara tanpa membaca layar. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buzzer peringatan berbunyi 'bip-jeda-bip' pelan tiap 5 detik, sementara alarm fault berbunyi 'bip-bip-bip' cepat hingga di-ACK. Latihan: mengapa dua nada yang berbeda jauh lebih baik daripada satu bunyi sama untuk semua alarm? Jawab: membantu operator langsung menakar urgensi bahkan sebelum melihat layar.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 17A terbatas pada perancangan isyarat suara tingkat mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 16 menuju 17b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 17A adalah menyetel volume alarm ke level maksimum menyakitkan telinga di ruang sunyi.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari tabrakan suara di ruangan dengan banyak mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17B menguraikan penggunaan suara terarah lembut dipadukan dengan lampu kedip tinggi (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 17B: mengatur arah pandang lampu bersama suara lokal agar operator tahu mesin mana yang memanggil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan suara terarah lembut dipadukan dengan lampu kedip tinggi</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: memakai klakson berdaya sangat tinggi untuk peringatan ringan yang terdengar ke seluruh gedung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi audio-visual, peredaman kebisingan latar, dan identifikasi sumber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Padukan selalu setiap bunyi peringatan dengan lampu stacklight berkedip. 2. Atur kekuatan suara cukup untuk radius tanggung jawab operator mesin tersebut. 3. Sediakan penjadwalan volume lebih rendah untuk shift malam bila lingkungan lebih sepi. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat 3 mesin berdiri sejajar, bunyi peringatan lembut + lampu merah berkedip di mesin 2 mencegah operator berjalan keliru ke mesin 1 atau 3. Latihan: mengapa sinyal audio tidak boleh dipakai sendirian tanpa lampu visual? Jawab: operator sulit memastikan sumber bunyi di ruangan bergema atau bising.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 17B berhenti pada koordinasi audio-visual dalam klaster mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 17a ke 17c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 17B: memakai klakson berdaya sangat tinggi untuk peringatan ringan yang terdengar ke seluruh gedung.</p>
  </details>
  <details>
  <summary><h3>C. Umpan balik taktil/haptik pada tombol mekanis versus layar sentuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17C menguraikan penambahan bunyi klik lembut (beep) pada layar sentuh agar yakin input diterima (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17C, pembaca dapat memahami pentingnya sensasi 'klik' fisik saat operator tidak dapat melihat tombol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan bunyi klik lembut (beep) pada layar sentuh agar yakin input diterima</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menunda perubahan visual tombol sentuh lebih dari 500 ms setelah ditekan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Actuation force tombol, travel distance, dan bunyi klik layar opsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan tombol mekanis berpegas tegas untuk kontrol sering dan tanpa melihat (blind operation). 2. Tambahkan umpan balik perubahan warna instan + bunyi bip singkat pada layar sentuh. 3. Matikan bip layar yang terlalu keras bila mengganggu. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Operator dapat menekan tombol Stop fisik dengan yakin sambil tetap menatap mata pisau karena merasakan klik mekanis jelas. Latihan: cara menggantikan ketiadaan rasa klik mekanis pada layar sentuh HMI? Jawab: perubahan warna tombol instan disertai nada bip singkat lembut.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 17C khusus membedah umpan balik multi-indra pada antarmuka operator..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 17b ke 17d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 17C berupa menunda perubahan visual tombol sentuh lebih dari 500 ms setelah ditekan.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas tombol Mute/Silence terhadap penghentian bahaya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17D menguraikan pengaktifan ulang suara otomatis bila muncul alarm kritis baru (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 17D adalah memastikan fitur pembungkam suara tidak pernah menyembunyikan lampu bahaya atau alarm.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaktifan ulang suara otomatis bila muncul alarm kritis baru</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: membuat tombol Mute mematikan seluruh alarm baru selama sisa shift</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Re-trigger audio on new alarm, status lamp persistence.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan fungsi Silence Audio dari fungsi ACK/Reset Alarm. 2. Pastikan munculnya alarm baru berprioritas lebih tinggi otomatis membunyikan kembali buzzer. 3. Catat berapa lama buzzer berada dalam kondisi dibungkam. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Operator membungkam bunyi peringatan bahan baku sambil mengambil gulungan baru; saat tiba-tiba motor pemanas trip, buzzer kembali berbunyi seketika. Latihan: apa yang harus terjadi ketika alarm kritis baru muncul saat alarm lama sedang di-mute? Jawab: buzzer wajib kembali berbunyi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 17D: perilaku aman manajemen pembungkaman audio..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 17c ke 17e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 17D yaitu membuat tombol Mute mematikan seluruh alarm baru selama sisa shift.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kenyamanan akustik dan visual di lokasi pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17E menguraikan penyesuaian kecil frekuensi dan durasi nada berdasarkan kondisi pantulan suara ruang (rujukan ANSI/ISA-18.2-2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 17E: melakukan uji dengar langsung di lantai produksi bersama operator sebelum mengunci setelan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyesuaian kecil frekuensi dan durasi nada berdasarkan kondisi pantulan suara ruang</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-18.2-2016</li>
    <li>Pencegahan kesalahan lapangan: menyetel volume alarm final saat seluruh lantai pabrik sedang hening total</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji lapangan, level db(a) latar, dan catatan kenyamanan operator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur kebisingan latar saat seluruh mesin tetangga menyala penuh. 2. Uji bunyi buzzer dari posisi terjauh area kerja operator. 3. Turunkan volume bila terlalu keras atau ubah nada agar tidak tenggelam oleh suara motor. (ANSI/ISA-18.2-2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penyesuaian ringan durasi bip membuat alarm tetap jelas terdengar di tengah dengungan kompresor 78 dB(A) tanpa mengejutkan operator. Latihan: kapan pengujian volume buzzer yang paling akurat dilakukan? Jawab: saat mesin dan lingkungan produksi sekitar sedang beroperasi normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 17E tidak melampaui verifikasi akhir isyarat audio-visual di lokasi kerja..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 17 menuju bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 17E berupa menyetel volume alarm final saat seluruh lantai pabrik sedang hening total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Audit Kepatuhan, Keamanan Lokal, dan Sintesis Penutup Buku 54</h2></summary>
<p><strong>Catatan:</strong> Menutup Buku 54 dengan pemeriksaan akhir kepatuhan standar, pengamanan port lokal HMI, dan peta peralihan menuju Buku 55.</p>

  <details>
  <summary><h3>A. Pengamanan fisik dan port USB/Ethernet lokal pada panel HMI</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18A menguraikan penguncian pintu kabinet, penonaktifan port tak terpakai, dan kebijakan USB resmi (rujukan IEC 60204-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu mencegah akses tidak sah atau infeksi malware melalui port USB/Ethernet yang terbuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguncian pintu kabinet, penonaktifan port tak terpakai, dan kebijakan usb resmi</li>
    <li>Langkah penerapan praktis mengacu IEC 60204-1:2016</li>
    <li>Pencegahan kesalahan lapangan: memasang port USB terbuka di luar panel tanpa pengamanan kata sandi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci kabinet, usb port lockout, vlan mesin terisolasi, dan audit log login.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nonaktifkan atau kunci fisik port USB depan bila tidak diperlukan operator harian. 2. Jangan izinkan pengisian daya ponsel operator dari port USB HMI. 3. Catat pergantian akun Maintenance di log kejadian lokal. (IEC 60204-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menutup port USB terbuka di depan panel mencegah terhubungnya flashdisk pribadi yang berisiko mengganggu sistem operasi panel HMI. Latihan: mengapa mengisi daya ponsel di port USB HMI tidak diperbolehkan? Jawab: berisiko menimbulkan lonjakan arus, koneksi data tak dikenal, atau malware.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 18A terbatas pada keamanan fisik dan akses lokal HMI mesin (bukan keamanan siber jaringan IT/OT penuh)..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 17 menuju 18b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 18A adalah memasang port USB terbuka di luar panel tanpa pengamanan kata sandi.</p>
  </details>
  <details>
  <summary><h3>B. Checklist kepatuhan ringkas IEC 60204-1, ISA-101, dan ISA-18.2</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18B menguraikan pemeriksaan silang tombol fisik, tata letak layar, palet warna, dan rasionalisasi alarm (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 18B: memverifikasi pemenuhan poin utama ketiga standar acuan pada satu panel mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang tombol fisik, tata letak layar, palet warna, dan rasionalisasi alarm</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: mengklaim kepatuhan standar penuh tanpa bukti pemeriksaan tiap butir utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks kepatuhan ringkas (standar → persyaratan → bukti verifikasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek warna tombol, E-stop, dan IP panel sesuai IEC 60204-1:2016. 2. Cek palet warna, hierarki layar, dan tipografi sesuai ANSI/ISA-101.01-2015. 3. Cek prioritas, deadband, dan teks aksi alarm sesuai ANSI/ISA-18.2-2016. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu tabel kepatuhan 15 baris memudahkan pengawas teknik menandatangani kesiapan operasi panel tanpa ada persyaratan utama yang terlewat. Latihan: standar mana yang menjadi acuan utama struktur tampilan warna dan layar HMI? Jawab: ANSI/ISA-101.01-2015.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 18B berhenti pada verifikasi kepatuhan ringkas tingkat desain buku (bukan sertifikasi resmi pihak ketiga)..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 18a ke 18c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 18B: mengklaim kepatuhan standar penuh tanpa bukti pemeriksaan tiap butir utama.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali batas HMI lokal saat skala pabrik membesar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18C menguraikan tanda-tanda perlu migrasi ke integrasi MES/SCADA (multi-mesin, OEE, energi terpusat) (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18C, pembaca dapat mengetahui kapan kebutuhan monitoring sudah melampaui kapasitas layar 5–10 inci.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda-tanda perlu migrasi ke integrasi mes/scada (multi-mesin, oee, energi terpusat)</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: memaksakan seluruh pelaporan shift lintas pabrik dijalankan dari satu layar HMI mini</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator batas: >1 mesin, histori >1 minggu, laporan shift otomatis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah manajer membutuhkan data gabungan lintas-lini dalam satu layar. 2. Cek apakah perhitungan OEE otomatis dan konsumsi energi per unit mulai diperlukan. 3. Bila ya, teruskan ke tahap integrasi sistem atas di Buku 55. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika pabrik mengoperasikan 8 mesin serupa, membaca layar satu per satu di lantai memakan waktu; integrasi data ke level pabrik menjadi langkah logis berikutnya. Latihan: apa tanda paling jelas bahwa sebuah proyek sudah melampaui cakupan HMI mesin tunggal? Jawab: kebutuhan menggabungkan laporan OEE dan energi dari banyak mesin sekaligus.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 18C khusus membedah batasan arsitektur antarmuka lokal mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 18b ke 18d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 18C berupa memaksakan seluruh pelaporan shift lintas pabrik dijalankan dari satu layar HMI mini.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan desain HMI paling sering yang harus dihindari</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18D menguraikan anti-pola: layar penuh warna mencolok, alarm tanpa aksi, navigasi dalam, tanpa status interlock, tanpa backup (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 18D adalah merangkum 5 anti-pola utama agar menjadi panduan cepat peninjauan desain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Anti-pola: layar penuh warna mencolok, alarm tanpa aksi, navigasi dalam, tanpa status interlock, tanpa backup</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: mengulangi gaya desain lama semata karena kebiasaan proyek sebelumnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima anti-pola desain hmi dan koreksi praktisnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau ulang desain terhadap 5 anti-pola utama sebelum rilis akhir. 2. Ganti setiap anti-pola dengan praktik teruji yang dibahas di bab-bab sebelumnya. 3. Jadikan daftar ini bagian dari template review tim rekayasa. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah halaman merah-hijau terang penuh animasi menjadi latar abu-abu tenang dengan alarm tajam langsung menurunkan kesalahan baca operator. Latihan: sebutkan dua anti-pola alarm yang paling sering ditemui! Jawab: alarm tanpa aksi jelas dan banjir alarm tanpa deadband/delay.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 18D: ringkasan pembelajaran kritis desain antarmuka mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 18c ke 18e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 18D yaitu mengulangi gaya desain lama semata karena kebiasaan proyek sebelumnya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan penutup Buku 54 dan transisi ke Buku 55 (Integrasi Mesin–MES & OEE)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18E menguraikan penyerahan paket tag bersih (status, produksi, reject, downtime, alarm) menuju Buku 55 (rujukan ANSI/ISA-101.01-2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 18E: merangkum pencapaian panel operator dan menjembatani data siap pakai ke sistem manajemen pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyerahan paket tag bersih (status, produksi, reject, downtime, alarm) menuju buku 55</li>
    <li>Langkah penerapan praktis mengacu ANSI/ISA-101.01-2015</li>
    <li>Pencegahan kesalahan lapangan: mengabaikan konsistensi definisi status mesin antara HMI lokal dan laporan OEE di atasnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Paket data siap mes, oee dasar, dan monitoring energi (buku 55).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan seluruh panel fisik, stacklight, layar HMI, dan alarm telah lulus uji FAT. 2. Pastikan daftar tag ringkasan (status mesin, jumlah baik/cacat, kode alarm) terdokumentasi rapi. 3. Gunakan paket data tersebut sebagai bahan masukan langsung pada Buku 55. (ANSI/ISA-101.01-2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Layar HMI mesin yang rapi di Buku 54 menjadi sumber data akurat pertama bagi perhitungan Availability, Performance, dan Quality (OEE) di Buku 55. Latihan: apa tiga komponen utama OEE yang datanya berawal dari status mesin di Buku 55? Jawab: Availability, Performance, dan Quality.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 18E tidak melampaui penutup sintesis Buku 54 dan pengantar menuju Buku 55..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh buku 54.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 18E berupa mengabaikan konsistensi definisi status mesin antara HMI lokal dan laporan OEE di atasnya.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>International Society of Automation (ISA). (2016). <em>ANSI/ISA-18.2-2016 — Management of Alarm Systems for the Process Industries</em>. ISA. <a href="https://processcontrolguide.com/isa-18-2-alarm-management/">https://processcontrolguide.com/isa-18-2-alarm-management/</a></li>
  <li>International Society of Automation (ISA). (2015). <em>ANSI/ISA-101.01-2015 — Human Machine Interfaces for Process Automation Systems</em>. ISA. <a href="https://www.techincresearch.com/post/isa-101-hmi-design-explained">https://www.techincresearch.com/post/isa-101-hmi-design-explained</a></li>
  <li>IEC. (2016). <em>IEC 60204-1:2016 — Safety of machinery: Electrical equipment of machines — Part 1: General requirements</em> (serta AMD1:2021). International Electrotechnical Commission. <a href="https://www.idec.com/en-eu/solutions/safety/law/iso-iec/iec60204">https://www.idec.com/en-eu/solutions/safety/law/iso-iec/iec60204</a></li>
</ul>
