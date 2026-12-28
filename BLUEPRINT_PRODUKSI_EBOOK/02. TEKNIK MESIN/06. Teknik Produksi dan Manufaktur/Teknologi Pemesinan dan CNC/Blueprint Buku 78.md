<h1>CNC dari Nol: Sumbu, G-Code, dan M-Code</h1>

<h2>Daftar Bab Buku 78</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas arsitektur mesin CNC, sistem koordinat dan sumbu X/Y/Z, pemrograman manual G-code dan M-code, work offset G54-G59, tool offset, parameter potong, canned cycle, dasar CNC turning, DNC, simulasi kering, K3, serta contoh program utuh. Pemrograman berbasis CAD/CAM dibahas pada Buku 79 dan pemesinan 5-sumbu/turn-mill pada Buku 80.</p>

<details>
<summary><h2>Bab 1: Arsitektur dan Sistem Koordinat Mesin CNC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja, komponen, koordinat, dan batas cakupan yang diperlukan untuk memahami posisi serta gerak dasar mesin CNC, tanpa mengajarkan perancangan CAD/CAM atau pemrograman simultan 5-sumbu.</p>
  <details>
  <summary><h3>A. Perbedaan mesin CNC dengan mesin perkakas konvensional</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan cara perintah gerak, pengendalian sumbu, dan pengulangan proses antara CNC dan mesin yang dioperasikan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan CNC dan mesin konvensional berdasarkan tiga aspek: sumber perintah, kendali gerak, dan konsistensi pengulangan.</p>
  <h4>Poin bahasan</h4><p>Pada mesin konvensional, operator mengatur gerak pahat atau benda kerja melalui kendali manual, sedangkan CNC menjalankan gerak berdasarkan instruksi program dan sistem kendali numerik. CNC dapat mengulang lintasan terprogram, tetapi ketepatan hasil tetap dipengaruhi oleh kondisi mesin, pahat, penjepitan, dan penyetelan benda kerja. (Groover, 2020, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>CNC (computer numerical control) adalah pengendalian gerak mesin dengan instruksi numerik; sumbu linear dinyatakan dalam milimeter (mm) dan sumbu putar dalam derajat (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat posisi e = x_aktual − x_perintah. Langkah kerja: 1) catat x_perintah dan x_aktual dalam mm; 2) kurangkan nilai perintah dari nilai aktual untuk memperoleh galat bertanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Perintah posisi adalah 50,00 mm dan hasil ukur 49,92 mm, sehingga e = 49,92 − 50,00 = −0,08 mm. Latihan: perintah 30,00 mm dan hasil ukur 30,03 mm; Jawaban: e = +0,03 mm.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada prinsip operasi dan perbandingan mesin, bukan pemilihan strategi pemesinan atau pembuatan geometri CAD/CAM yang dibahas di Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar Subbab B tentang komponen yang menghasilkan dan menopang gerak mesin.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengulangan program menjamin ukuran identik tanpa memeriksa keausan pahat, kelonggaran mekanis, dan kondisi penjepitan.</p>
  </details>
  <details>
  <summary><h3>B. Komponen utama: bed, spindle, ball screw, linear guide</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fungsi struktural bed, pembangkit putaran spindle, pengubah gerak ball screw, dan pemandu linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasangkan keempat komponen dengan fungsi utamanya dan menjelaskan hubungan ball screw dengan gerak linear sumbu.</p>
  <h4>Poin bahasan</h4><p>Bed menopang komponen mesin dan membantu mempertahankan kekakuan serta keselarasan; spindle memutar pahat atau benda kerja sesuai rancangan mesin. Ball screw mengubah putaran menjadi perpindahan linear melalui mur bola, sedangkan linear guide menuntun gerak relatif agar tetap pada lintasan yang ditentukan. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Bed adalah rangka dasar mesin; spindle adalah poros pemutar; ball screw adalah ulir bola penggerak; linear guide adalah pemandu linear. Langkah screw dinyatakan dalam mm/putaran dan kecepatan putar dalam putaran per menit (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perpindahan ideal ball screw: x = nL, dengan x dalam mm, n dalam putaran, dan L sebagai langkah screw dalam mm/putaran. Langkah kerja: 1) tentukan L dan jumlah putaran n; 2) kalikan n dengan L untuk memperoleh x.</p>
  <h4>Contoh &amp; latihan</h4><p>Ball screw berlangkah 5 mm/putaran berputar 3,2 putaran, sehingga x = 3,2 × 5 = 16 mm. Latihan: langkah 4 mm/putaran dan putaran 2,5; Jawaban: x = 10 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mengenalkan komponen dan fungsi mekanisnya, bukan pemilihan konstruksi rinci atau desain jalur pahat CAD/CAM dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan perbandingan operasi dari Subbab A dan menyiapkan pemahaman sumbu pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai perpindahan ball screw selalu sama dengan nL tanpa memperhitungkan rasio transmisi, kompensasi kendali, atau kesalahan mekanis.</p>
  </details>
  <details>
  <summary><h3>C. Aturan tangan kanan untuk sumbu X, Y, Z, dan rotary A/B/C</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada orientasi sumbu linear dan penamaan sumbu putar terhadap sumbu linear yang bersesuaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi arah positif X, Y, dan Z serta menghubungkan A, B, dan C dengan rotasi terhadap X, Y, dan Z.</p>
  <h4>Poin bahasan</h4><p>Dalam sistem koordinat tangan kanan, sumbu X, Y, dan Z saling tegak lurus dengan arah positif yang ditentukan oleh konvensi mesin dan konfigurasi sumbu. Sumbu putar A, B, dan C masing-masing menyatakan rotasi terhadap sumbu X, Y, dan Z; arah positif rotasi ditentukan dengan kaidah tangan kanan. (Smid, 2007, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>X, Y, Z adalah koordinat linear dalam mm; A, B, C adalah koordinat sudut dalam derajat (°) atau radian (rad), masing-masing berotasi terhadap X, Y, dan Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi sudut: θ_rad = θ_deg × π/180. Langkah kerja: 1) catat sudut dalam derajat; 2) kalikan dengan π/180 untuk memperoleh radian.</p>
  <h4>Contoh &amp; latihan</h4><p>Rotasi 90° setara dengan 90 × π/180 = π/2 rad, sekitar 1,571 rad. Latihan: konversikan 180° ke radian; Jawaban: π rad, sekitar 3,142 rad.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penamaan dan arah sumbu dasar, bukan transformasi kinematika atau interpolasi simultan 5-sumbu yang menjadi cakupan Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pengenalan komponen pada Subbab B dan mendukung penetapan titik acuan pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan arah positif sumbu hanya dari posisi fisik operator tanpa memeriksa konfigurasi sumbu dan konvensi pengendali mesin.</p>
  </details>
  <details>
  <summary><h3>D. Titik nol mesin (Machine Zero) vs titik nol benda kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan titik referensi tetap mesin dan titik referensi program yang ditetapkan pada benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan kedua titik nol dan menghitung posisi mesin dari koordinat benda kerja menggunakan offset yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Machine Zero merupakan referensi koordinat mesin yang ditetapkan melalui sistem referensi mesin, sedangkan titik nol benda kerja menjadi asal koordinat program untuk benda kerja tertentu. Offset kerja menghubungkan kedua referensi itu, sehingga nilai koordinat yang sama pada sistem benda kerja dan sistem mesin dapat berbeda. (Smid, 2007, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Machine Zero adalah titik asal koordinat mesin; titik nol benda kerja adalah titik asal koordinat kerja; offset adalah perpindahan terarah di antara kedua asal tersebut, biasanya dalam mm untuk sumbu linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan konvensi x_mesin = x_benda kerja + offset, posisi mesin dihitung dari koordinat kerja dan offset bertanda. Langkah kerja: 1) tulis koordinat kerja serta offset pada sumbu yang sama; 2) jumlahkan keduanya dengan tanda masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika koordinat benda kerja X = 25 mm dan offset X = 300 mm, maka X_mesin = 25 + 300 = 325 mm. Latihan: X kerja = −10 mm dan offset = 250 mm; Jawaban: X_mesin = 240 mm.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada hubungan referensi koordinat untuk pemesinan, bukan penentuan datum geometris atau strategi setup model yang dibahas di Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan kerangka sumbu dari Subbab C dan menjadi dasar pembacaan G90 serta G91 pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan koordinat titik nol benda kerja seolah-olah merupakan koordinat Machine Zero tanpa menerapkan offset yang aktif.</p>
  </details>
  <details>
  <summary><h3>E. Mode koordinat absolut (G90) vs inkremental (G91)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan acuan posisi akhir saat kendali membaca koordinat absolut dan perubahan posisi inkremental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung posisi akhir dari dua perintah koordinat berurutan pada mode G90 dan G91.</p>
  <h4>Poin bahasan</h4><p>G90 memerintahkan posisi berdasarkan asal koordinat aktif, sedangkan G91 memerintahkan perubahan posisi dari lokasi saat ini. Makna koordinat tetap bergantung pada bidang, sistem koordinat, dan keadaan modal pengendali yang sedang aktif. (Smid, 2007, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>G90 adalah mode pemrograman absolut; G91 adalah mode pemrograman inkremental; koordinat linear dinyatakan dalam mm dan koordinat putar umumnya dalam derajat (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk G90, x_akhir = x_perintah; untuk G91, x_akhir = x_awal + Δx. Langkah kerja: 1) identifikasi mode dan posisi awal; 2) gunakan koordinat perintah sebagai posisi akhir pada G90 atau tambahkan perubahan pada G91.</p>
  <h4>Contoh &amp; latihan</h4><p>Posisi awal X = 20 mm. Perintah X = 50 mm menghasilkan X akhir 50 mm dalam G90; perintah X = 50 mm menghasilkan X akhir 70 mm dalam G91. Latihan: dari X = 12 mm, berikan ΔX = −5 mm pada G91; Jawaban: X akhir = 7 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan acuan koordinat gerak dasar, bukan seluruh siklus pemesinan atau pemrograman strategi CAM yang dibahas di Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan titik acuan dari Subbab D dan mengantar pembaca ke batas cakupan antarbuku pada Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengira G91 menetapkan posisi akhir langsung, padahal nilainya menyatakan perubahan relatif terhadap posisi saat itu.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 78 terhadap Buku 79 dan Buku 80</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas materi agar pengenalan CNC, CAD/CAM, dan pemesinan 5-sumbu tidak tercampur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan topik pengenalan mesin dan koordinat, alur CAD/CAM, serta konfigurasi 5-sumbu ke buku yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Buku 78 membangun dasar pengenalan CNC, komponen, sistem koordinat, serta konsep awal G-code dan M-code; Buku 79 CAD/CAM berfokus pada hubungan desain, pembuatan jalur pahat, dan persiapan manufaktur berbantuan komputer. Buku 80 5-Sumbu membahas orientasi dan gerak multi-sumbu yang melampaui pemahaman sumbu dasar, sehingga topik tersebut memerlukan pembahasan tersendiri. (Groover, 2020, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 78 adalah pengantar CNC; CAD/CAM adalah desain dan manufaktur berbantuan komputer; pemesinan 5-sumbu melibatkan kombinasi sumbu linear dan rotary yang dikendalikan sesuai konfigurasi mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagian cakupan: T_78 = dasar CNC; T_79 = CAD/CAM; T_80 = 5-sumbu. Langkah kerja: 1) tentukan apakah topik membahas dasar mesin, alur CAD/CAM, atau gerak 5-sumbu; 2) tempatkan topik pada kategori yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengenalan arti G90 termasuk T_78, pembuatan jalur pahat dari model termasuk T_79, dan orientasi simultan pahat pada mesin 5-sumbu termasuk T_80. Latihan: klasifikasikan perancangan model komponen; Jawaban: Buku 79 CAD/CAM.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan batas editorial antara Buku 78, Buku 79 CAD/CAM, dan Buku 80 5-Sumbu, bukan mengajarkan isi teknis rinci kedua buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 1 dengan merangkum hubungan topik A sampai E dan mengarahkan pembaca ke pembahasan berikutnya dalam Buku 78.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan prosedur lengkap pemrograman 5-sumbu ke pengantar koordinat dasar sehingga pembaca belum menguasai referensi sumbu yang diperlukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Struktur Program NC dan Aturan Penulisan Blok</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas susunan dan aturan penulisan program NC dasar, tanpa membahas strategi pemotongan, kompensasi pahat, atau pemrograman multi-sumbu.</p>
  <details>
  <summary><h3>A. Anatomi blok NC: N, G, X/Y/Z, F, S, T, M</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fungsi alamat dalam satu blok dan urutan pembacaan kata program oleh kontrol CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi fungsi N, G, X/Y/Z, F, S, T, dan M pada sedikitnya tiga blok contoh.</p>
  <h4>Poin bahasan</h4><p>Alamat N menandai nomor blok, sedangkan G memilih fungsi persiapan dan X, Y, Z menyatakan koordinat sumbu. F menyatakan laju pemakanan, S kecepatan spindel, T nomor pahat, dan M fungsi tambahan, dengan arti sejumlah kode bergantung pada kontrol mesin (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Blok NC adalah satu baris perintah; N = nomor blok, G = fungsi persiapan, X/Y/Z = koordinat dalam mm atau inci, F = laju pemakanan dalam mm/menit atau inci/menit, S = kecepatan spindel dalam putaran/menit, T = pemilih pahat, dan M = fungsi tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koordinat tujuan: (X,Y,Z) = (x,y,z). Langkah 1: baca alamat dan nilainya pada blok; Langkah 2: cocokkan tiap alamat dengan fungsi dan satuan yang aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Blok N20 G01 X25.0 Y10.0 Z-2.0 F120 S1500 T03 M08 memerintahkan interpolasi lurus ke koordinat (25, 10, -2) mm dengan F120 mm/menit dan S1500 putaran/menit, memilih T03, serta meminta M08; pastikan arti M08 sesuai kontrol. Latihan: pada N30 G00 Z5.0, identifikasi alamat gerak dan koordinatnya (Jawaban: G00, Z = 5,0 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mengenali alamat blok, bukan pemilihan geometri CAD atau transformasi sumbu pada Buku 79 CAD/CAM dan Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang susunan program dan didahului oleh pengantar Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai F selalu bermakna mm/menit tanpa memeriksa mode pemakanan dan satuan yang aktif dapat menghasilkan laju yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Format kepala program, isi operasi, dan penutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembagian program menjadi bagian persiapan, urutan operasi, dan akhir program.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun kerangka program tiga bagian dengan urutan blok yang dapat diperiksa sebelum simulasi.</p>
  <h4>Poin bahasan</h4><p>Kepala program lazimnya memuat identitas program dan keadaan awal yang diperlukan, seperti satuan, bidang kerja, dan pembatalan mode tertentu. Isi operasi memuat gerak serta fungsi proses, sedangkan penutup mengakhiri program dengan kode akhir yang sesuai kontrol (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Kepala program adalah blok persiapan; isi operasi adalah blok perintah proses; penutup adalah blok penghentian atau akhir program; G21 memilih satuan metrik, G17 memilih bidang XY, dan G90 memilih pemrograman absolut pada kontrol yang mendukungnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerangka = kepala + isi operasi + penutup. Langkah 1: tetapkan keadaan awal dan verifikasi satuannya; Langkah 2: letakkan operasi berurutan lalu tambahkan blok akhir yang cocok dengan kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Kerangka: O0100; G21 G17 G90; G00 X0 Y0; G01 X20.0 F100; M30. Ada 5 blok setelah nomor program jika setiap baris dihitung sebagai satu blok; latihan: berapa blok perintah setelah O0100 pada kerangka ini (Jawaban: 5).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan kerangka program saja dan tidak menentukan urutan pemesinan berdasarkan model CAD/CAM dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab B mengikuti A dan menyiapkan pembahasan status perintah pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyalin M30 sebagai penutup tanpa memastikan konvensi kontrol dapat menyebabkan program tidak berakhir sebagaimana diharapkan.</p>
  </details>
  <details>
  <summary><h3>C. Modal vs non-modal G-code dan satu kelompok perintah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada lamanya pengaruh suatu G-code dan aturan pemilihan perintah dalam kelompok modal yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menandai status modal atau non-modal serta mendeteksi dua kode satu kelompok yang bertentangan dalam satu blok.</p>
  <h4>Poin bahasan</h4><p>Kode modal tetap berlaku pada blok berikutnya sampai diganti atau dibatalkan, sedangkan kode non-modal hanya berlaku pada blok terkait. Dalam satu kelompok modal, umumnya hanya satu pilihan aktif pada satu waktu, sehingga dua pilihan yang saling eksklusif tidak boleh diasumsikan berlaku bersamaan (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Modal berarti status perintah bertahan; non-modal berarti perintah berlaku sesaat; kelompok modal adalah kelompok kode yang memilih satu keadaan, misalnya G00 dan G01 sebagai pilihan gerak yang saling eksklusif pada banyak kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Status setelah blok k: M(k) = M(k-1) bila tidak ada penggantian dalam kelompok itu, selain kode non-modal. Langkah 1: catat kode aktif tiap kelompok; Langkah 2: perbarui status saat kode pengganti muncul dan periksa konflik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada G01 X10 F100 lalu X20, G01 tetap aktif pada blok kedua sehingga gerak ke X20 tetap interpolasi lurus; jarak dari X10 ke X20 adalah 10 mm. Latihan: bila blok berikutnya berisi G00 X30, mode gerak aktif apa (Jawaban: G00).</p>
  <h4>Batas Cakupan</h4><p>Contoh membatasi diri pada perilaku dasar modal dan tidak membahas siklus tetap atau transformasi koordinat Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab C mengikuti B dan menjadi dasar untuk pemeriksaan satuan serta bidang pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira G01 hanya berlaku pada baris yang memuatnya dapat membuat operator salah membaca blok gerak berikutnya.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan satuan metrik (G21) vs inci (G20) dan bidang (G17)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penetapan satuan koordinat dan pemilihan bidang kerja XY sebelum gerak diprogram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi koordinat antara mm dan inci serta mengenali fungsi G17 dalam program dasar.</p>
  <h4>Poin bahasan</h4><p>G21 memilih pemrograman metrik dan G20 memilih pemrograman inci pada kontrol yang menerapkan konvensi umum tersebut; satuan harus dipastikan sebelum menafsirkan nilai koordinat dan pemakanan. G17 memilih bidang XY untuk operasi yang bergantung pada bidang, tetapi tidak mengubah satuan atau posisi sumbu (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>G21 = mode metrik, G20 = mode inci, G17 = bidang XY; 1 inci = 25,4 mm secara eksak.</p>
  <h4>Rumus &amp; prosedur</h4><p>mm = inci × 25,4; inci = mm ÷ 25,4. Langkah 1: tentukan satuan nilai asal; Langkah 2: konversikan dengan faktor 25,4 dan pastikan mode G20 atau G21 sesuai nilai tujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Koordinat 2,0 inci setara dengan 2,0 × 25,4 = 50,8 mm, sehingga dapat ditulis sebagai X50.8 setelah G21 dipilih. Latihan: ubah 76,2 mm menjadi inci (Jawaban: 76,2 ÷ 25,4 = 3,0 inci).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada satuan dan bidang dasar, bukan orientasi bidang miring atau transformasi kerja multi-sumbu Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab D mengikuti C dan menyiapkan pembacaan identitas program serta komentar pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengubah G20 menjadi G21 tanpa mengonversi nilai koordinat membuat ukuran lintasan berubah dengan faktor 25,4.</p>
  </details>
  <details>
  <summary><h3>E. Nomor program (O-number) dan komentar untuk operator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada identifikasi program dan penggunaan komentar yang membantu operator tanpa menggantikan perintah mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memberi nomor program dan menambahkan komentar yang menjelaskan benda kerja serta pemeriksaan penting.</p>
  <h4>Poin bahasan</h4><p>O-number lazim dipakai sebagai identitas program pada sejumlah kontrol, tetapi rentang dan format yang diterima harus diperiksa pada dokumentasi mesin. Komentar dapat menjelaskan nomor benda kerja, revisi, atau instruksi operator, namun tanda pembuka dan penutup komentarnya bergantung pada kontrol (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>O-number adalah alamat identitas program pada kontrol tertentu; komentar adalah teks informatif yang diabaikan sebagai gerak pemesinan jika ditulis dengan sintaks komentar yang diterima kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas program = O + nomor yang diizinkan kontrol. Langkah 1: pilih nomor yang belum dipakai dan sesuai batas kontrol; Langkah 2: tulis komentar dengan sintaks yang diuji pada kontrol atau simulator.</p>
  <h4>Contoh &amp; latihan</h4><p>O0100 (BRACKET REV A) memakai nomor 0100 dan komentar yang mencatat nama komponen serta revisi; komentar tersebut bukan perintah koordinat. Latihan: pada O0235 (PLAT REV B), sebutkan nomor programnya (Jawaban: 0235).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas identifikasi dan komentar, bukan penamaan berkas CAD/CAM atau struktur proyek Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab E menutup rangkaian subbab setelah D dan mengarahkan pembaca ke bab berikutnya tentang penyusunan gerak.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sintaks komentar yang sama berlaku pada semua kontrol dapat menyebabkan alarm atau teks tampil sebagai format yang tidak diharapkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Gerakan Dasar: Rapid (G00) dan Interpolasi Linier (G01)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas gerak cepat dan gerak linier terkontrol pada bidang kerja tiga sumbu, termasuk perhitungan waktu dan pencegahan benturan, tanpa membahas interpolasi melingkar atau pemrograman multi-sumbu.</p>
  <details>
  <summary><h3>A. Penggunaan G00 untuk pemosisian aman di atas benda kerja</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan G00 untuk memindahkan pahat ke posisi awal dengan jarak bebas yang direncanakan di atas benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan pemosisian G00 dengan koordinat Z aman yang ditetapkan berdasarkan tinggi benda kerja dan halangan pada lintasan.</p>
  <h4>Poin bahasan</h4><p>G00 memerintahkan gerak cepat menuju koordinat tujuan, tetapi kecepatan aktual ditentukan oleh kemampuan mesin dan bukan oleh nilai F. Tetapkan posisi Z bebas sebelum bergerak mendekati benda kerja, lalu verifikasi lintasan terhadap ragum, benda kerja, dan offset pahat (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>G00 adalah kode gerak cepat; X, Y, dan Z menyatakan koordinat sumbu dalam milimeter (mm); Z aman adalah koordinat bebas benturan yang ditentukan dari setup mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Z_aman ≥ Z_tertinggi + C; langkah 1: ukur Z tertinggi benda kerja atau penjepit; langkah 2: tambahkan jarak bebas C yang sesuai setup dan periksa ruang gerak mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Benda kerja mencapai Z = 42 mm dan jarak bebas yang dipilih C = 8 mm, maka Z_aman = 42 + 8 = 50 mm; perintahkan gerak ke Z50 sebelum pemosisian XY di atas benda kerja. Latihan: jika Z tertinggi 57 mm dan C 6 mm, tentukan Z aman (Jawaban: 63 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pemosisian tiga sumbu dan tidak mencakup perencanaan lintasan CAD/CAM pada Buku 79 atau gerak 5-sumbu pada Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar untuk subbab 3.2 tentang pemotongan lurus dengan G01.</p>
  <h4>Kesalahan umum</h4><p>Menganggap G00 selalu bergerak lurus pada lintasan aman dapat menyebabkan pahat atau dudukan menabrak penjepit.</p>
  </details>
  <details>
  <summary><h3>B. Pemotongan lurus dengan G01 dan pengaturan feed rate F</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemotongan sepanjang garis lurus menggunakan G01 serta makna nilai F dalam mode pemakanan yang dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menulis blok G01 dengan koordinat akhir dan F dalam mm/menit serta membedakannya dari perintah gerak cepat G00.</p>
  <h4>Poin bahasan</h4><p>G01 menggerakkan sumbu secara terkoordinasi menuju titik akhir dengan laju pemakanan yang diperintahkan. Dalam mode G94, F lazimnya dinyatakan dalam mm/menit, sedangkan nilai aman untuk pemotongan harus mengikuti pahat, material, dan rekomendasi proses (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>G01 adalah interpolasi linier; F adalah laju pemakanan; pada mode G94, satuan F adalah mm/menit; X, Y, dan Z adalah koordinat dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = v_f dalam mm/menit; langkah 1: pastikan mode pemakanan G94 aktif; langkah 2: masukkan F yang sesuai proses pada blok G01 dan periksa koordinat tujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mode G94, blok G01 X40 Y0 F200 memerintahkan gerak linier menuju X40 mm, Y0 mm pada laju pemakanan terprogram 200 mm/menit. Latihan: tuliskan nilai F untuk pemakanan 150 mm/menit (Jawaban: F150, dengan G94 aktif).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi contoh pada pemakanan linier tiga sumbu dan tidak mengulas pemilihan parameter pemotongan mendalam pada Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.1 memperkenalkan pemosisian G00, sedangkan subbab 3.3 menghitung waktu tempuh G01.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan F tanpa memastikan mode G94 atau G95 dapat membuat satuan pemakanan yang ditafsirkan kontroler berbeda dari yang dimaksud.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan waktu potong linier dari panjang jalur dan F</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan perhitungan waktu gerak G01 dari panjang lintasan dan laju pemakanan terprogram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu tempuh linier dalam detik dari koordinat awal, koordinat akhir, dan F dalam mm/menit.</p>
  <h4>Poin bahasan</h4><p>Untuk gerak linier dengan laju pemakanan konstan, waktu ideal diperoleh dengan membagi panjang lintasan dengan laju pemakanan. Hasil tersebut tidak memasukkan waktu akselerasi, perlambatan, pergantian alat, atau jeda mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah panjang lintasan dalam mm; F adalah laju pemakanan dalam mm/menit pada G94; t adalah waktu ideal dalam menit atau detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>L = √((X₂−X₁)²+(Y₂−Y₁)²+(Z₂−Z₁)²), t = 60L/F detik; langkah 1: hitung L dari selisih koordinat; langkah 2: bagi 60L dengan F.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari titik (0, 0, 0) ke (3, 4, 12) mm, L = √(9+16+144) = 13 mm; pada F = 260 mm/menit, t = 60 × 13 / 260 = 3 detik. Latihan: untuk L = 20 mm dan F = 300 mm/menit, hitung waktu ideal (Jawaban: 4 detik).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini hanya untuk gerak linier ideal dengan F konstan dan tidak mencakup simulasi waktu proses CAD/CAM pada Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.2 menjelaskan G01 dan F, sedangkan subbab 3.4 menerapkan perencanaan gerak pada approach dan retract.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang proyeksi satu sumbu sebagai L untuk lintasan diagonal menghasilkan estimasi waktu yang terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Strategi approach dan retract untuk menghindari benturan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas urutan mendekati titik potong dan menjauh setelah pemotongan dengan mempertimbangkan clearance serta geometri setup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan gerak yang memisahkan perpindahan cepat dari gerak pemakanan dekat permukaan benda kerja.</p>
  <h4>Poin bahasan</h4><p>Urutan umum yang lebih terkendali ialah bergerak cepat ke posisi bebas, mendekati area kerja, lalu menggunakan gerak pemakanan untuk masuk ke pemotongan. Setelah pemotongan, tarik pahat menjauh dari permukaan sebelum melakukan perpindahan cepat, dengan tetap memeriksa batas sumbu dan halangan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Approach adalah gerak menuju area potong; retract adalah gerak menjauh dari area potong; clearance adalah jarak bebas dalam mm; G00 berarti gerak cepat dan G01 berarti gerak pemakanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Z_aman ≥ Z_halang + C; langkah 1: tentukan koordinat Z tertinggi dari benda kerja dan penjepit; langkah 2: pilih C, lalu verifikasi urutan approach dan retract pada simulasi atau dry run yang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika penjepit mencapai Z = 35 mm dan C = 10 mm, tetapkan Z_aman ≥ 45 mm; urutan contoh ialah G00 ke Z45, G00 ke posisi XY di atas titik masuk, G01 menuju kedalaman potong, lalu G01 retract ke Z45 sebelum perpindahan cepat. Latihan: penjepit mencapai Z52 mm dengan C8 mm, tentukan clearance minimum (Jawaban: Z60 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas strategi dasar tiga sumbu, bukan perencanaan lintasan CAM pada Buku 79 atau strategi orientasi pahat 5-sumbu pada Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.3 memberi dasar waktu gerak, sedangkan subbab 3.5 membahas risiko khusus perpindahan G00.</p>
  <h4>Kesalahan umum</h4><p>Memerintahkan G00 melintang pada ketinggian yang lebih rendah daripada puncak penjepit dapat menimbulkan benturan.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya dog-leg motion pada G00 saat berpindah sumbu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan risiko lintasan G00 yang dapat berbeda dari garis lurus ketika sumbu bergerak menuju koordinat tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi kondisi dog-leg berisiko dan memilih urutan gerak bertahap yang menjaga pahat tetap di atas halangan.</p>
  <h4>Poin bahasan</h4><p>Pada sebagian kontroler, sumbu G00 dapat bergerak dengan laju cepat masing-masing sehingga lintasan aktual menyerupai dog-leg, bukan garis diagonal lurus yang diasumsikan pemrogram. Perilaku bergantung pada kontroler dan parameter mesin, maka verifikasi manual kontrol serta uji aman wajib dilakukan sebelum menjalankan program pada benda kerja (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Dog-leg motion adalah lintasan gerak cepat bertahap atau tidak diagonal lurus saat beberapa sumbu diperintah bersamaan; G00 adalah gerak cepat; koordinat dinyatakan dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik tujuan (X₂,Y₂,Z₂) tidak menjamin lintasan garis lurus; langkah 1: periksa perilaku G00 pada dokumentasi kontroler dan simulasi; langkah 2: bagi gerak menjadi tahap Z aman, perpindahan XY, lalu pendekatan Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat berada di (X0,Y0,Z20) mm dan tujuan di (X100,Y100,Z5) mm, dengan penjepit setinggi Z30 mm; lintasan langsung berisiko melewati area penjepit, maka naikkan dahulu ke Z40 mm, pindahkan XY, lalu turun ke Z5 mm hanya setelah berada di atas titik kerja. Latihan: tentukan apakah Z25 mm memberi clearance di atas penjepit Z30 mm (Jawaban: tidak, karena berada 5 mm di bawah puncak penjepit).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas risiko perpindahan G00 tiga sumbu dan tidak mengulas transformasi lintasan atau kinematika 5-sumbu pada Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab 3.4 membahas urutan approach dan retract, sedangkan subbab ini menambahkan pemeriksaan khusus terhadap lintasan G00.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gerak serentak X, Y, dan Z pada G00 pasti mengikuti garis diagonal dapat membuat pahat melintasi penjepit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Interpolasi Melingkar: G02 (CW) dan G03 (CCW)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan arah, parameter, dan pemeriksaan interpolasi melingkar pada bidang kerja terpilih tanpa membahas kompensasi pahat atau strategi pemesinan lanjutan.</p>
  <details>
  <summary><h3>A. Penentuan arah searah (G02) dan berlawanan jarum jam (G03)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arah busur menurut pandangan dari sisi positif sumbu yang tegak lurus bidang interpolasi aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat memilih G02 atau G03 dengan benar untuk sedikitnya tiga lintasan busur pada bidang XY.</p>
  <h4>Poin bahasan</h4><p>Pada bidang G17 (XY), arah G02 adalah searah jarum jam dan G03 berlawanan arah jarum jam jika dilihat dari sisi +Z menuju bidang. Bidang G18 (XZ) dan G19 (YZ) mengubah pasangan sumbu yang dipakai, sehingga orientasi harus diperiksa terhadap konvensi kontrol mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>G02 = interpolasi melingkar searah jarum jam; G03 = interpolasi melingkar berlawanan arah jarum jam; G17 = bidang XY; G18 = bidang XZ; G19 = bidang YZ; koordinat dalam mm dan sudut dalam derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sudut berarah Δθ, G02 memakai Δθ di bawah 0 dan G03 memakai Δθ di atas 0, dengan arah ditentukan pada bidang aktif. Langkah 1: tentukan bidang dan pandangan positif sumbu normalnya. Langkah 2: telusuri sudut dari titik awal ke titik akhir untuk memilih G02 atau G03.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bidang XY, lintasan dari (20, 0) ke (0, 20) berpusat di (0, 0) menempuh 90° berlawanan arah jarum jam, sehingga pilih G03. Latihan: dari (20, 0) ke (0, -20) melalui busur 90° terkecil, kode arah apa yang dipilih? (Jawaban: G02.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada penentuan arah busur bidang 2D, bukan transformasi orientasi kepala atau pemrograman 5-sumbu dalam Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengawali Bab 4 dan menjadi dasar pemilihan format parameter pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memilih G02 untuk lintasan dari (20, 0) ke (0, 20) melalui busur 90° terkecil pada bidang XY membalik arah lintasan yang dimaksud.</p>
  </details>
  <details>
  <summary><h3>B. Format parameter radius (R) vs vektor pusat (I, J, K)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada cara menyatakan busur melalui radius atau offset pusat relatif terhadap titik awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat membedakan blok program berparameter R dari blok berparameter I, J, atau K sesuai bidang aktif.</p>
  <h4>Poin bahasan</h4><p>Pada bidang G17, R menyatakan radius busur, sedangkan I dan J menyatakan offset pusat dari titik awal pada sumbu X dan Y; pada bidang lain pasangan offset mengikuti sumbu bidang tersebut. Arti tanda dan mode inkremental atau absolut untuk offset pusat dapat berbeda menurut kontrol, sehingga format harus dicocokkan dengan manual mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>R = radius busur dalam mm; I, J, K = offset pusat dalam mm sejajar sumbu X, Y, Z; titik awal = posisi pahat saat blok dimulai; titik akhir = koordinat tujuan blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada G17 dengan offset inkremental, pusat C = (Xs + I, Ys + J) dan R = √(I² + J²). Langkah 1: hitung offset dari titik awal ke pusat. Langkah 2: masukkan R atau pasangan offset yang sesuai dengan bidang dan aturan kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik awal (10, 0) mm dan pusat (0, 0) mm memberi I = -10 mm, J = 0 mm, serta R = 10 mm. Latihan: jika titik awal (0, 15) mm dan pusat (0, 0) mm, berapa J? (Jawaban: -15 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas parameter busur pada koordinat bidang, bukan pembuatan geometri atau lintasan melalui perangkat CAD/CAM dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A dan menyiapkan penggunaan parameter untuk contoh busur di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengisi I dan J sebagai koordinat pusat absolut saat kontrol mengharapkan offset inkremental menghasilkan pusat busur yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Pembuatan busur 90 derajat, 180 derajat, dan lingkaran penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penentuan titik awal, titik akhir, pusat, serta sudut lintasan untuk busur dasar dan lingkaran penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menghitung pusat atau titik akhir untuk lintasan 90°, 180°, dan 360° pada bidang XY.</p>
  <h4>Poin bahasan</h4><p>Untuk busur seperempat dan setengah lingkaran, titik awal dan titik akhir harus berada pada radius yang sama dari pusat yang diprogram. Lingkaran penuh umumnya memerlukan titik akhir yang sama dengan titik awal dan penentuan pusat melalui I/J/K, tetapi penerimaan format bergantung pada kontrol mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>θ = sudut sapuan busur dalam derajat; r = radius dalam mm; pusat = titik yang berjarak r dari titik awal dan titik akhir; lingkaran penuh = sapuan 360°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panjang busur s = rθπ/180°. Langkah 1: tentukan pusat, radius, dan sudut sapuan. Langkah 2: hitung atau tetapkan titik akhir pada keliling dan programkan arah G02/G03.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan r = 10 mm dan θ = 90°, panjang busur s = 10 × 90 × π/180 = 5π ≈ 15,71 mm; dari pusat (0, 0), titik awal (10, 0) dan titik akhir (0, 10) membentuk busur G03. Latihan: hitung panjang busur 180° untuk r = 10 mm. (Jawaban: 10π ≈ 31,42 mm.)</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada geometri busur planar sederhana dan tidak mencakup penggabungan permukaan atau lintasan kontur dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan parameter dari B dan mendahului pembahasan pemilihan I/J untuk busur besar pada D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik akhir yang sama dengan titik awal selalu cukup untuk lingkaran penuh tanpa memeriksa dukungan format pusat pada kontrol mesin.</p>
  </details>
  <details>
  <summary><h3>D. Kelebihan I/J dibanding R pada busur di atas 180 derajat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ambiguitas pemilihan busur besar ketika hanya radius R yang diberikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menjelaskan dan menunjukkan dengan satu contoh mengapa offset pusat I/J lebih tegas untuk busur lebih dari 180°.</p>
  <h4>Poin bahasan</h4><p>Dua titik ujung dan satu radius dapat membentuk dua busur dengan sapuan berbeda, sehingga format R dapat memiliki ambiguitas untuk memilih busur mayor atau minor. Dengan pusat yang dinyatakan melalui I/J pada G17, pusat busur ditentukan langsung dan lebih mudah diverifikasi untuk sapuan di atas 180° (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Busur mayor = busur dengan sapuan lebih dari 180°; busur minor = busur dengan sapuan kurang dari 180°; I dan J = offset pusat dalam mm pada bidang XY.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk titik awal (Xs, Ys) dan pusat (Xc, Yc), I = Xc - Xs dan J = Yc - Ys. Langkah 1: tentukan pusat yang menghasilkan busur mayor yang dimaksud. Langkah 2: hitung I/J lalu verifikasi arah dan titik akhir terhadap aturan kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari titik awal (10, 0) mm ke titik akhir (0, 10) mm dengan pusat (0, 0), I = -10 mm dan J = 0 mm; G02 memilih sapuan 270° searah jarum jam, sedangkan G03 memilih sapuan 90° berlawanan arah jarum jam. Latihan: untuk memilih busur mayor pada pasangan titik yang sama, arah mana yang dipakai? (Jawaban: G02.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya membandingkan pemilihan busur planar dengan R dan I/J, bukan lintasan ruang atau orientasi sumbu pada Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti contoh busur pada C dan mengantar pemeriksaan titik akhir serta alarm pada E.</p>
  <h4>Kesalahan umum</h4><p>Memakai R positif tanpa memeriksa konvensi kontrol dapat memilih busur minor, bukan busur mayor yang direncanakan.</p>
  </details>
  <details>
  <summary><h3>E. Pengecekan kesalahan titik akhir busur dan alarm radius</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan konsistensi radius awal dan akhir untuk mencegah busur tidak valid atau alarm kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menghitung selisih radius dan mengidentifikasi ketidakcocokan titik akhir sebelum menjalankan program.</p>
  <h4>Poin bahasan</h4><p>Pusat dan titik awal serta titik akhir harus membentuk radius yang sama dalam toleransi yang diterima kontrol mesin. Selisih radius yang melebihi toleransi kontrol dapat memicu alarm, sehingga koordinat, bidang aktif, satuan, dan mode offset pusat perlu diperiksa (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>r_awal dan r_akhir = jarak pusat ke titik awal dan titik akhir dalam mm; ε = |r_awal - r_akhir| dalam mm; toleransi = batas selisih yang ditentukan kontrol mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>r = √((X - Xc)² + (Y - Yc)²) untuk bidang XY dan ε = |r_awal - r_akhir|. Langkah 1: hitung kedua radius dari pusat yang diprogram. Langkah 2: bandingkan ε dengan toleransi kontrol dan koreksi koordinat atau offset bila melampauinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pusat (0, 0) mm, titik awal (10, 0) mm, dan titik akhir (0, 10,2) mm menghasilkan r_awal = 10 mm, r_akhir = 10,2 mm, dan ε = 0,2 mm; jika toleransi kontrol 0,1 mm, busur tidak memenuhi toleransi dan perlu dikoreksi. Latihan: berapa ε jika r_awal = 12 mm dan r_akhir = 12,05 mm? (Jawaban: 0,05 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pemeriksaan pada konsistensi geometri busur dan tidak membahas diagnosis alarm mesin di luar parameter interpolasi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 4 dengan menerapkan pemeriksaan pada format serta busur yang dibahas di A sampai D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan selisih radius 0,2 mm pada contoh ketika toleransi kontrol 0,1 mm dapat menyebabkan alarm radius saat program dijalankan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: M-Code Penting dan Kendali Fungsi Tambahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fungsi M untuk mengendalikan spindle, pendingin, pergantian pahat, jeda program, dan pemanggilan subprogram, dengan penekanan bahwa perilaku kode harus diverifikasi pada manual kontrol dan mesin yang digunakan.</p>
  <details>
  <summary><h3>A. Spindle start CW/CCW dan stop (M03, M04, M05)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arah putaran spindle, perintah kecepatan, dan penghentian spindle secara terkontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih M03, M04, atau M05 dan memeriksa nilai S dalam satu blok program contoh.</p>
  <h4>Poin bahasan</h4><p>M03 memerintahkan putaran searah jarum jam dan M04 berlawanan arah jarum jam menurut orientasi spindle yang ditetapkan pabrikan; S menyatakan kecepatan spindle, umumnya dalam putaran per menit (r/min). M05 menghentikan spindle, tetapi waktu berhenti dan perilaku pengereman mengikuti konfigurasi mesin sehingga operator harus memastikan spindle benar-benar berhenti sebelum langkah berisiko dimulai (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>M03 = perintah spindle CW; M04 = perintah spindle CCW; M05 = perintah berhenti; S = kecepatan spindle dalam r/min; CW dan CCW ditentukan menurut orientasi pandang yang digunakan kontrol mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>n = S, dengan n dalam r/min. Langkah 1: tetapkan S sesuai batas pahat dan mesin. Langkah 2: jalankan M03 atau M04, lalu M05 saat spindle perlu dihentikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: program berisi S1200 M03, sehingga spindle diperintahkan berputar 1200 r/min searah arah CW yang ditetapkan mesin; M05 kemudian meminta spindle berhenti. Latihan: jika S800 M04 diperintahkan, berapa kecepatan dan arah perintahnya? (Jawaban: 800 r/min, arah CCW menurut orientasi mesin.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak menghitung parameter pemotongan atau pemilihan pahat, yang menjadi ruang lingkup Buku 79 CAD/CAM bila membahas proses dan perencanaan manufaktur.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar sebelum subbab B tentang pendingin, karena pendingin lazim diaktifkan bersama atau setelah spindle mulai berputar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang berbahaya adalah menganggap CW selalu searah jarum jam dari sisi operator, padahal orientasi definisinya dapat berbeda menurut mesin.</p>
  </details>
  <details>
  <summary><h3>B. Coolant on/off (M08, M09) dan jenis pendingin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaktifan dan penghentian pendingin serta perbedaan fungsi cairan pemotong dan udara tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan urutan M08 dan M09 serta menghitung volume cairan yang diperlukan dari laju alir dan durasi contoh.</p>
  <h4>Poin bahasan</h4><p>M08 umumnya mengaktifkan suplai coolant dan M09 mematikannya, tetapi keluaran yang dikendalikan dapat berupa pompa, saluran, atau konfigurasi pendingin tertentu pada mesin. Cairan pemotong dapat membantu pendinginan dan pelumasan, sedangkan udara tekan terutama membantu pembuangan geram; jenis dan tekanan suplai wajib mengikuti spesifikasi mesin dan pahat (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>M08 = perintah coolant aktif; M09 = perintah coolant mati; Q = laju alir dalam L/min; t = waktu dalam min; V = volume cairan dalam L; coolant = media pendingin atau pelumas proses sesuai sistem mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>V = Q × t. Langkah 1: samakan satuan Q dalam L/min dan t dalam min. Langkah 2: kalikan Q dengan t untuk memperoleh V dalam L.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pompa mengalirkan 6 L/min selama 2 min setelah M08 aktif, sehingga V = 6 × 2 = 12 L; M09 mematikan suplai yang dikendalikan. Latihan: berapa volume pada 4 L/min selama 3 min? (Jawaban: 12 L.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemilihan kimia fluida, filtrasi, atau sistem daur ulang coolant secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A tentang spindle dan mendahului C tentang pergantian pahat, saat status pendingin perlu diperiksa sebelum pergantian berlangsung.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menjalankan M09 dengan anggapan bahwa setiap saluran pendingin dan udara tekan akan mati, tanpa memeriksa konfigurasi keluaran mesin.</p>
  </details>
  <details>
  <summary><h3>C. Pergantian pahat otomatis (M06) dan verifikasi nomor T</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara pemanggilan nomor pahat T, perintah M06, dan pengecekan pahat aktual pada magasin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencocokkan nomor T yang diperintahkan dengan nomor pahat terpasang pada dua contoh blok program.</p>
  <h4>Poin bahasan</h4><p>Pada banyak kontrol, T memanggil atau memilih pahat dan M06 menjalankan pergantian pahat, tetapi urutan serta format bloknya bergantung pada kontrol dan mesin. Sebelum melanjutkan pemotongan, operator harus memverifikasi bahwa nomor pahat aktual, panjang pahat, dan offset yang aktif sesuai dengan data persiapan kerja (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>T = alamat nomor pahat, tanpa satuan; M06 = perintah pergantian pahat pada kontrol yang mendukung fungsi tersebut; offset panjang pahat dinyatakan dalam mm pada sistem metrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecocokan = (T perintah = T terpasang) dan (offset aktif = offset pahat). Langkah 1: baca nomor T yang dipanggil program. Langkah 2: cocokkan nomor pada magasin dan offset sebelum siklus dilanjutkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: blok T03 M06 meminta pahat nomor 3; bila pahat terpasang adalah T03 dan offset panjang yang dipilih sesuai, pemeriksaan nomor dinyatakan cocok. Latihan: program memanggil T05, tetapi magasin menunjukkan T04; apakah boleh melanjutkan? (Jawaban: tidak, hentikan dan selesaikan ketidakcocokan terlebih dahulu.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menjelaskan desain magasin, kalibrasi probe, atau strategi optimasi lintasan pahat yang dapat dibahas dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti B tentang status coolant dan mendahului D tentang jeda serta akhir program, yang dapat digunakan untuk pemeriksaan operator.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis spesifik adalah memanggil T03 M06 tetapi memakai offset panjang pahat T02, sehingga posisi ujung pahat yang dihitung kontrol dapat keliru.</p>
  </details>
  <details>
  <summary><h3>D. Program stop (M00), optional stop (M01), dan akhir (M30)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan jeda wajib, jeda bersyarat, dan akhir program utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi tindakan kontrol yang diminta oleh M00, M01, dan M30 pada tiga urutan program.</p>
  <h4>Poin bahasan</h4><p>M00 menghentikan program untuk intervensi operator, sedangkan M01 hanya berhenti jika fungsi optional stop diaktifkan pada kontrol. M30 menandai akhir program utama dan pada banyak kontrol mengatur ulang atau mengembalikan status program, sehingga perilaku rinci harus diperiksa pada manual mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>M00 = program stop wajib; M01 = optional stop; M30 = akhir program utama; optional stop = sakelar atau pengaturan kontrol yang menentukan apakah M01 menyebabkan jeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah jeda aktual = N(M00) + N(M01 aktif), dengan N menyatakan jumlah perintah dalam program. Langkah 1: hitung seluruh M00. Langkah 2: tambahkan M01 hanya jika optional stop diaktifkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: program memiliki dua M00 dan tiga M01, sementara optional stop aktif; jumlah jeda yang diminta adalah 2 + 3 = 5. Latihan: dengan satu M00 dan dua M01 saat optional stop mati, berapa jeda yang diminta? (Jawaban: 1.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada penghentian dan akhir program, bukan pemulihan setelah alarm atau prosedur keselamatan mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti C tentang pergantian pahat dan mendahului E tentang pemanggilan subprogram serta pengulangan fitur.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis adalah mengharapkan M01 selalu menghentikan program tanpa memastikan fungsi optional stop diaktifkan.</p>
  </details>
  <details>
  <summary><h3>E. Subprogram call (M98/M99) untuk pengulangan fitur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemanggilan subprogram berulang dengan M98 dan pengembalian kendali melalui M99.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan jumlah eksekusi subprogram dari jumlah pemanggilan dan jumlah pengulangan yang diperintahkan.</p>
  <h4>Poin bahasan</h4><p>Pada kontrol yang mendukung format umum ini, M98 memanggil subprogram dan M99 mengembalikan kendali ke program pemanggil, sedangkan alamat dan format pengulangan dapat berbeda antar kontrol. Nomor subprogram, jumlah pengulangan, dan titik kembali harus diverifikasi pada manual kontrol agar pengulangan fitur tidak berjalan tanpa batas atau menuju blok yang salah (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>M98 = perintah pemanggilan subprogram pada format yang didukung; M99 = kembali dari subprogram atau fungsi kontrol terkait; P = alamat nomor subprogram atau parameter sesuai kontrol; L = jumlah pengulangan jika didukung, tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ntotal = C × L, dengan C jumlah pemanggilan M98 dan L pengulangan per pemanggilan. Langkah 1: tentukan C dan L dari program. Langkah 2: kalikan keduanya untuk memperoleh jumlah eksekusi subprogram.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: satu pemanggilan M98 menjalankan subprogram dengan L4, sehingga Ntotal = 1 × 4 = 4 eksekusi. Latihan: dua pemanggilan masing-masing dengan L3 menghasilkan berapa eksekusi? (Jawaban: 6 eksekusi.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemrograman parametrik atau strategi pemesinan lima sumbu yang menjadi cakupan Buku 80 5-Sumbu bila fitur tersebut digunakan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti D tentang akhir program, karena akhir subprogram dan akhir program utama memiliki fungsi berbeda.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis spesifik adalah menempatkan M99 tanpa kondisi kembali yang benar pada kontrol terkait, sehingga alur program dapat mengulang atau kembali ke blok yang tidak dimaksud.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Work Offset (G54-G59) dan Setting Titik Nol Benda</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penetapan, pemilihan, dan verifikasi offset kerja G54 hingga G59 tanpa membahas pemrograman lintasan pahat atau transformasi sumbu kompleks.</p>
  <details>
  <summary><h3>A. Fungsi register offset kerja G54 hingga G59</h3></summary>
  <p><strong>Catatan:</strong> Uraikan enam register offset kerja sebagai pasangan koordinat yang menghubungkan titik nol benda dengan sistem koordinat mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih register aktif dan menghitung koordinat mesin dari koordinat kerja untuk satu titik yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>G54 hingga G59 memilih register offset kerja, sedangkan nilai tiap sumbu tersimpan terpisah dan pemetaan alamatnya dapat berbeda menurut kontrol CNC. Dengan konvensi koordinat mesin = koordinat kerja + offset kerja, operator harus memastikan register aktif sebelum menjalankan gerak sumbu. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Offset kerja adalah nilai perpindahan titik nol benda terhadap titik nol mesin; X, Y, dan Z dinyatakan dalam milimeter (mm) atau inci sesuai satuan program.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan konvensi yang dinyatakan: M = W + O. Langkah 1: baca koordinat kerja W dan offset O pada register aktif; langkah 2: jumlahkan tiap komponen untuk memperoleh koordinat mesin M.</p>
  <h4>Contoh &amp; latihan</h4><p>Offset G54 pada X adalah 250 mm dan titik kerja memiliki X = 35 mm, sehingga X mesin = 35 + 250 = 285 mm. Jawaban: 285 mm. Latihan: jika offset Y = 120 mm dan Y kerja = 18 mm, berapa Y mesin? (Jawaban: 138 mm)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pemilihan dan pembacaan register offset, bukan pembuatan geometri CAD/CAM yang dibahas dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang pencarian titik nol mekanis dan subbab C tentang probing.</p>
  <h4>Kesalahan umum</h4><p>Menganggap G54 selalu aktif setelah pergantian program dapat menyebabkan pemakaian titik nol dari register lain.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan edge finder mekanis dan elektronik sumbu X/Y</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan cara memperoleh koordinat tepi benda pada X atau Y dengan memperhitungkan radius ujung pencari tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koordinat pusat spindel saat edge finder menyentuh tepi benda dari arah pendekatan yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Edge finder mekanis umumnya menunjukkan posisi tepi saat ujungnya bergeser dari sumbu putar, sedangkan edge finder elektronik memberi sinyal kontak sesuai rancangan alat. Koreksi koordinat harus memperhitungkan radius ujung dan arah pendekatan, lalu hasilnya dicatat pada offset kerja. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah radius ujung edge finder dalam mm; C adalah koordinat pusat spindel saat kontak; E adalah koordinat tepi benda; s bernilai +1 untuk pendekatan dari sisi negatif menuju positif dan -1 untuk arah sebaliknya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan dari sisi negatif: E = C - R. Langkah 1: sentuhkan edge finder dan catat C; langkah 2: kurangi radius R untuk mendapatkan E.</p>
  <h4>Contoh &amp; latihan</h4><p>Edge finder berjari-jari 5 mm menyentuh tepi X saat pusat spindel berada di X = 42 mm setelah pendekatan dari sisi negatif. E = 42 - 5 = 37 mm. Jawaban: tepi berada pada X = 37 mm. Latihan: C = 60 mm dan R = 4 mm dengan arah pendekatan sama, tentukan E. (Jawaban: 56 mm)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas pencarian tepi pada X/Y dengan edge finder, bukan kalibrasi probe atau strategi pemesinan 5-sumbu dalam Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan register offset pada subbab A dan menjadi pembanding bagi probing otomatis pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan posisi pusat spindel sebagai koordinat tepi tanpa mengoreksi radius edge finder menghasilkan kesalahan sebesar radius alat.</p>
  </details>
  <details>
  <summary><h3>C. Probing otomatis untuk mencari tengah lubang dan tepi</h3></summary>
  <p><strong>Catatan:</strong> Bahas pengambilan titik sentuh probe untuk menentukan pusat lubang dan posisi tepi dengan siklus yang didukung kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pusat lubang dari dua koordinat sentuh berlawanan dan membedakan hasil ukur dari nilai offset yang disimpan.</p>
  <h4>Poin bahasan</h4><p>Probe mengukur koordinat sentuh melalui siklus yang sesuai dengan kontrol dan harus dikalibrasi menurut prosedur pabrikan. Pusat lubang pada satu sumbu dapat dihitung dari rata-rata dua sentuhan berlawanan, sedangkan penulisan hasil ke offset perlu dikonfirmasi sebelum siklus dijalankan. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>x1 dan x2 adalah koordinat sentuh berlawanan pada sumbu X dalam mm; xc adalah koordinat pusat hasil ukur; probe adalah sensor sentuh yang mengirim sinyal ke kontrol CNC.</p>
  <h4>Rumus &amp; prosedur</h4><p>xc = (x1 + x2) / 2. Langkah 1: ambil sentuhan pada kedua sisi lubang dan catat x1 serta x2; langkah 2: hitung rata-rata untuk memperoleh xc.</p>
  <h4>Contoh &amp; latihan</h4><p>Probe menyentuh sisi kiri lubang pada X = 20 mm dan sisi kanan pada X = 44 mm. xc = (20 + 44) / 2 = 32 mm. Jawaban: pusat lubang X = 32 mm. Latihan: sentuhan berada pada X = 15 mm dan X = 39 mm, tentukan pusat. (Jawaban: 27 mm)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya mencakup probing dasar untuk tepi dan tengah lubang, bukan pemodelan lintasan CAM pada Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan pengukuran tepi pada subbab B dan menyiapkan pengaturan beberapa benda pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dua titik sentuh pada sisi yang sama sebagai pasangan untuk menghitung pusat lubang membuat hasil rata-rata tidak mewakili pusat.</p>
  </details>
  <details>
  <summary><h3>D. Multiple workpiece setup dengan beberapa ragum</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan pemanfaatan register G54 hingga G59 untuk menetapkan titik nol benda yang berbeda pada beberapa ragum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan tiga benda ke tiga register terpisah dan menentukan register yang harus dipilih untuk setiap benda.</p>
  <h4>Poin bahasan</h4><p>Setiap ragum atau benda dapat diberi register kerja tersendiri agar koordinat program mengacu pada titik nol yang benar. Jarak fisik antar ragum harus diukur atau diprobe, lalu setiap nilai offset diverifikasi terhadap posisi benda dan program yang dijalankan. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Setup multip benda adalah penempatan lebih dari satu benda kerja pada satu mesin; G54 hingga G59 adalah enam pilihan register kerja yang tersedia pada banyak kontrol CNC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tiga titik nol benda berjarak d1 dan d2 pada X: X2 = X1 + d1 dan X3 = X2 + d2. Langkah 1: tentukan titik nol benda pertama; langkah 2: tambahkan jarak antar titik nol untuk menetapkan koordinat benda berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik nol ragum pertama berada pada X = 100 mm, jarak ke ragum kedua 180 mm dan ke ragum ketiga 175 mm. X2 = 100 + 180 = 280 mm; X3 = 280 + 175 = 455 mm. Jawaban: tetapkan nilai X masing-masing 100, 280, dan 455 mm pada register yang berbeda. Latihan: jika jarak ragum keempat dari ketiga adalah 170 mm, tentukan X4. (Jawaban: 625 mm)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada offset kerja beberapa ragum, bukan pengaturan sumbu rotari atau transformasi koordinat Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan register pada subbab A serta hasil ukur dari subbab B dan C; subbab E membahas pemeriksaan sebelum siklus.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai X dari satu ragum ke register lain tanpa memeriksa jarak antartitik nol dapat menggeser pemesinan ke benda yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi ulang offset sebelum menekan Cycle Start</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan pemeriksaan akhir pada register aktif, nilai offset, satuan, dan kecocokan titik nol sebelum mesin menjalankan program.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyelesaikan daftar pemeriksaan offset sebelum siklus dengan mencocokkan register, koordinat, dan posisi benda.</p>
  <h4>Poin bahasan</h4><p>Sebelum Cycle Start, cocokkan pemilihan G54 hingga G59 dengan benda yang terpasang dan periksa nilai offset X, Y, serta Z pada tampilan kontrol. Verifikasi gerak awal dengan mode dan prosedur aman yang ditetapkan pabrikan, termasuk memastikan satuan dan jarak aman dari benda kerja. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Cycle Start adalah perintah untuk memulai atau melanjutkan eksekusi program; verifikasi offset adalah pemeriksaan register aktif, nilai sumbu, satuan, dan kesesuaian fisik titik nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih pemeriksaan: Δ = O_baca - O_acuan. Langkah 1: bandingkan nilai offset yang tampil dengan nilai acuan; langkah 2: bila Δ tidak nol di luar toleransi yang ditetapkan, jangan jalankan siklus dan telusuri penyebabnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai offset acuan X = 250,00 mm dan nilai terbaca X = 249,80 mm, sehingga Δ = 249,80 - 250,00 = -0,20 mm. Jawaban: selisihnya -0,20 mm dan siklus ditahan sampai nilai serta penyebab selisih diperiksa. Latihan: nilai acuan Y = 80,00 mm dan terbaca 80,00 mm, hitung Δ. (Jawaban: 0,00 mm)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi verifikasi pada offset kerja sebelum siklus, bukan prosedur keselamatan mesin lengkap atau validasi program CAM Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup urutan setelah penetapan multi ragum pada subbab D dan menerapkan hasil pengukuran subbab B serta C.</p>
  <h4>Kesalahan umum</h4><p>Menekan Cycle Start dengan register yang benar tetapi satuan program berbeda dapat menghasilkan perpindahan yang tidak sesuai skala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tool Offset: Kompensasi Panjang dan Radius Pahat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penetapan dan penerapan kompensasi panjang serta radius pahat pada mesin frais CNC, termasuk pemeriksaan keselamatan, tanpa menguraikan penyusunan program kontur lengkap.</p>
  <details>
  <summary><h3>A. Kompensasi panjang pahat (G43/G44/G49) dan tabel H</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaruh H terhadap posisi ujung pahat pada sumbu Z dan pembatalan kompensasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih perintah kompensasi yang sesuai dengan kontrol mesin dan memeriksa nilai H sebelum menjalankan lintasan.</p>
  <h4>Poin bahasan</h4><p>G43 mengaktifkan kompensasi panjang positif dan G44 kompensasi negatif pada kontrol yang mendukungnya, sedangkan G49 membatalkan kompensasi panjang. Arti tanda, pemanggilan H, dan perilaku sumbu Z harus diperiksa pada manual kontrol mesin yang digunakan (Smid, 2007, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>H adalah nomor atau nilai offset panjang pahat pada tabel kontrol, umumnya dinyatakan dalam milimeter; G43 berarti kompensasi panjang positif, G44 negatif, dan G49 pembatalan kompensasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>H_koreksi = L_pahat − L_referensi. Langkah 1: ukur panjang pahat dari datum ukur mesin; Langkah 2: masukkan nilai H sesuai konvensi kontrol lalu verifikasi gerak Z di atas benda kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Panjang pahat terukur 152,34 mm dan panjang referensi 150,00 mm, sehingga H_koreksi = 2,34 mm; masukkan nilai sesuai konvensi kontrol dan verifikasi tanpa pemotongan. Latihan: jika panjang pahat 148,60 mm dan referensi 150,00 mm, berapa H_koreksi? (Jawaban: −1,40 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup penentuan panjang pahat berbasis model CAD/CAM yang menjadi lingkup Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pengukuran pada Subbab B dan dipakai bersama kompensasi radius pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan G43 dengan nomor H yang salah dapat menggeser ujung pahat pada Z secara tidak aman.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran tinggi pahat dengan tool setter dan kertas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penentuan panjang pahat dengan tool setter atau metode sentuh kertas serta pencatatan hasil ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh dan mencatat nilai panjang pahat dalam milimeter dengan metode ukur yang dipilih.</p>
  <h4>Poin bahasan</h4><p>Tool setter mengukur posisi ujung pahat terhadap datum mesin, sedangkan metode kertas mengidentifikasi sentuhan melalui perubahan hambatan gerak kertas dan memiliki ketelitian lebih rendah. Nilai ukur harus dicatat dengan datum, satuan, dan nomor pahat yang konsisten sebelum dimasukkan ke tabel H (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Tool setter adalah perangkat ukur posisi pahat; tinggi pahat atau panjang ukur L dinyatakan dalam milimeter dari datum yang ditetapkan; ketebalan kertas t juga dinyatakan dalam milimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_pahat = Z_datum − Z_ujung, dengan tanda mengikuti arah sumbu mesin. Langkah 1: tetapkan datum dan nol ukur; Langkah 2: sentuhkan pahat dengan tool setter atau kertas, lalu catat hasil dan ketidakpastian ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Tool setter menunjukkan panjang 128,42 mm; bila datum ukur bergeser +0,03 mm dan koreksi diterapkan sebagai pengurangan, panjang terkoreksi = 128,42 − 0,03 = 128,39 mm. Latihan: hasil ukur 96,75 mm dengan koreksi pengurangan 0,02 mm, berapa nilai terkoreksi? (Jawaban: 96,73 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pengukuran pada tool setter dan kertas, bukan kalibrasi probe otomatis atau pengukuran geometri benda kerja berbasis CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyediakan data untuk tabel H pada Subbab A dan mendukung pengecekan offset D pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur datum tool setter dengan datum metode kertas menghasilkan selisih panjang yang langsung memengaruhi posisi ujung pahat.</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi radius pahat kiri/kanan (G41/G42/G40) dan tabel D</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pergeseran lintasan pusat pahat terhadap kontur nominal menggunakan kompensasi radius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih sisi kompensasi berdasarkan arah gerak dan memasukkan nilai radius pada tabel D sesuai konfigurasi kontrol.</p>
  <h4>Poin bahasan</h4><p>G41 menempatkan pusat pahat di kiri arah gerak terprogram dan G42 di kanan, sedangkan G40 membatalkan kompensasi radius. Tabel D dapat menggunakan radius atau nilai lain sesuai kontrol, sehingga satuan serta konfigurasinya wajib dipastikan sebelum pemotongan (Smid, 2007, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah nomor atau nilai kompensasi radius pahat dalam milimeter; r adalah radius aktual pahat; G41 berarti kompensasi kiri, G42 kanan, dan G40 pembatalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pusat lintasan = kontur nominal + s·r·n, dengan n vektor normal satuan ke sisi kompensasi dan s = +1 atau −1 sesuai arah offset. Langkah 1: tentukan arah gerak dan sisi material; Langkah 2: pilih G41 atau G42 dan verifikasi nilai D serta lintasan simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat berdiameter 10,00 mm memiliki r = 5,00 mm; untuk lintasan yang memerlukan offset 5,00 mm ke kiri arah gerak, gunakan G41 dengan nilai D yang sesuai kontrol. Latihan: berapa radius pahat berdiameter 8,00 mm? (Jawaban: 4,00 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kompensasi radius dua dimensi dan tidak membahas koreksi orientasi pahat pada pemesinan 5-sumbu dalam Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan data ukur dari Subbab B dan menyiapkan pemeriksaan masuk-keluar kompensasi pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap G41 selalu berarti sisi kiri benda kerja, tanpa memperhitungkan arah gerak pahat, dapat menggeser lintasan ke sisi yang salah.</p>
  </details>
  <details>
  <summary><h3>D. Lead-in dan lead-out aman agar G41/G42 tidak merusak kontur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada lintasan masuk dan keluar yang memberi ruang bagi kontrol untuk mengaktifkan serta membatalkan kompensasi radius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merancang lintasan masuk dan keluar yang cukup panjang serta memeriksa lintasan kompensasi sebelum pemotongan.</p>
  <h4>Poin bahasan</h4><p>Lead-in dan lead-out harus memberi ruang bagi pergeseran pusat pahat saat G41 atau G42 aktif dan saat G40 membatalkan kompensasi. Panjang serta bentuk gerak yang dapat diterima bergantung pada kontrol, geometri kontur, radius pahat, dan jarak bebas benda kerja (Smid, 2007, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Lead-in adalah lintasan pendek menuju kontur sebelum pemotongan nominal; lead-out adalah lintasan keluar setelah kontur; panjang lintasan dan radius pahat dinyatakan dalam milimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_lead ≥ r sebagai pemeriksaan awal konservatif, bukan pengganti verifikasi manual kontrol dan simulasi. Langkah 1: sediakan lintasan masuk-keluar pada area bebas; Langkah 2: simulasi lintasan terkompensasi dan pastikan tidak terjadi tabrakan atau gouging.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk radius pahat 6,00 mm, pemeriksaan awal memberi L_lead ≥ 6,00 mm; rancangan lead-in 8,00 mm memenuhi batas awal tersebut, tetapi tetap harus disimulasikan. Latihan: untuk pahat radius 4,00 mm, apakah lead-in 5,00 mm memenuhi pemeriksaan awal? (Jawaban: ya, karena 5,00 mm ≥ 4,00 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi rancangan pada lintasan masuk-keluar 2D dan tidak membahas strategi lintasan bebas tabrakan untuk 5-sumbu pada Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan G41/G42 dari Subbab C dan menjadi dasar koreksi produksi pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan G41 atau G42 langsung pada segmen kontur tanpa lintasan masuk yang memadai dapat menimbulkan pergeseran mendadak dan merusak benda kerja.</p>
  </details>
  <details>
  <summary><h3>E. Koreksi aus pahat mikro (wear offset) selama produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada koreksi kecil akibat perubahan dimensi hasil potong dengan menjaga pemisahan nilai geometri dan nilai aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koreksi aus dari hasil ukur dan menerapkannya secara bertahap pada offset yang benar.</p>
  <h4>Poin bahasan</h4><p>Wear offset digunakan untuk koreksi kecil selama produksi, sementara nilai geometri dasar pahat sebaiknya dipertahankan agar riwayat ukur tetap dapat ditelusuri. Arah dan pengaruh koreksi terhadap ukuran benda kerja harus diuji pada kontrol dan jenis fitur yang digunakan sebelum nilai diterapkan ke produksi (Groover, 2020, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Wear offset adalah koreksi kecil terhadap offset geometri; e adalah selisih ukuran terukur terhadap target dalam milimeter; k adalah sensitivitas ukuran terhadap koreksi radial yang ditentukan dari jenis fitur dan orientasi kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δr = −e/k, dengan k = Δukuran/Δr hasil uji terkontrol. Langkah 1: ukur fitur dan hitung e = ukuran terukur − target; Langkah 2: hitung Δr, masukkan koreksi pada wear offset, lalu ukur kembali satu benda uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji terkontrol menunjukkan k = 2,0 dan ukuran lubang terukur 20,04 mm dengan target 20,00 mm, sehingga e = 0,04 mm dan Δr = −0,04/2,0 = −0,02 mm; masukkan koreksi bertanda sesuai konvensi kontrol lalu ukur ulang. Latihan: jika e = −0,02 mm dan k = 2,0, berapa Δr? (Jawaban: +0,01 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas koreksi aus kecil berdasarkan hasil ukur produksi dan tidak mencakup optimasi proses atau pemodelan kompensasi dalam CAD/CAM Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai tabel D pada Subbab C dan hasil pemeriksaan lintasan pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengubah offset geometri dasar alih-alih wear offset dapat menghilangkan acuan ukur awal dan menyulitkan pelacakan koreksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Parameter Pemotongan: Putaran Spindel dan Feed Rate</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan putaran spindel, laju pemakanan, kedalaman potong, pembuangan material, dan pemilihan parameter awal menurut bahan serta batas mesin.</p>
  <details>
  <summary><h3>A. Rumus kecepatan potong Vc (m/min) ke RPM (S)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada konversi kecepatan keliling alat potong menjadi putaran spindel dengan diameter alat sebagai masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung RPM untuk alat berdiameter tertentu dan membulatkannya sesuai rentang putaran mesin.</p>
  <h4>Poin bahasan</h4><p>Kecepatan potong Vc menyatakan kecepatan keliling tepi alat, sedangkan S menyatakan putaran spindel dalam putaran per menit. Diameter yang lebih besar memerlukan RPM lebih rendah untuk mempertahankan Vc yang sama (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Vc = kecepatan potong dalam m/min; S = putaran spindel dalam rpm; D = diameter alat dalam mm; π ≈ 3,1416.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = (1000 × Vc)/(π × D). Langkah 1: masukkan Vc dalam m/min dan D dalam mm. Langkah 2: hitung S, lalu pilih setelan mesin terdekat yang tidak melampaui batas putaran alat atau mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Alat berdiameter 10 mm dengan Vc 120 m/min memerlukan S = (1000 × 120)/(3,1416 × 10) = 3819,7 rpm, sehingga setelan awal sekitar 3820 rpm jika mesin mendukungnya. Latihan: hitung RPM untuk D = 8 mm dan Vc = 80 m/min (Jawaban: sekitar 3183 rpm).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini tidak menentukan geometri alat atau lintasan CAM, yang dibahas lebih lanjut dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar subbab 8.B karena nilai S digunakan untuk menghitung feed rate milling.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah memasukkan D dalam meter tanpa menyesuaikan faktor 1000, sehingga hasil RPM meleset tiga orde besaran.</p>
  </details>
  <details>
  <summary><h3>B. Rumus feed rate milling (F = S × z × fz)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan perhitungan laju pemakanan milling dari putaran spindel, jumlah gigi aktif pada alat, dan pemakanan per gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung F dalam mm/min dari nilai S, z, dan fz yang dinyatakan secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Pemakanan per gigi fz menentukan jarak maju benda kerja untuk setiap gigi yang melewati benda kerja, sehingga feed rate bertambah sebanding dengan jumlah gigi z dan putaran S. Nilai fz harus sesuai dengan bahan, alat, dan kondisi pemotongan, bukan dipilih hanya dari angka RPM (Smid, 2007, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>F = feed rate dalam mm/min; S = putaran spindel dalam rpm; z = jumlah gigi alat, tanpa satuan; fz = pemakanan per gigi dalam mm/gigi.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = S × z × fz. Langkah 1: tetapkan S, z, dan fz dengan satuan yang sesuai. Langkah 2: kalikan ketiganya untuk memperoleh F dalam mm/min.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan S = 4000 rpm, z = 3 gigi, dan fz = 0,04 mm/gigi, F = 4000 × 3 × 0,04 = 480 mm/min. Latihan: hitung F jika S = 3000 rpm, z = 4, dan fz = 0,03 mm/gigi (Jawaban: 360 mm/min).</p>
  <h4>Batas Cakupan</h4><p>Rumus ini menghitung feed nominal dan tidak membahas koreksi lintasan sudut atau strategi penghalusan yang menjadi ranah Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai S dari subbab 8.A dan menyiapkan laju pemakanan yang dipakai dalam perhitungan subbab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah mengalikan fz dengan jumlah mata pisau yang tidak benar, sehingga F terlalu tinggi atau terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>C. Depth of cut aksial (ap) dan radial (ae) dasar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan kedalaman potong sepanjang sumbu alat dari lebar keterlibatan alat pada arah radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi ap dan ae pada operasi milling serta mencatat keduanya dalam mm pada rencana pemotongan.</p>
  <h4>Poin bahasan</h4><p>ap adalah kedalaman potong aksial sepanjang sumbu alat, sedangkan ae adalah lebar keterlibatan radial tegak lurus sumbu tersebut. Nilai keduanya memengaruhi beban pemotongan dan harus berada dalam batas alat, benda kerja, serta kekakuan penjepitan (Kalpakjian &amp; Schmid, 2023, Ch. 20).</p>
  <h4>Definisi &amp; notasi</h4><p>ap = kedalaman potong aksial dalam mm; ae = lebar potong radial dalam mm; D = diameter alat dalam mm; keterlibatan radial dapat dinyatakan sebagai ae/D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio keterlibatan radial = ae/D. Langkah 1: ukur atau tetapkan ap sepanjang sumbu alat dan ae melintang arah pemakanan. Langkah 2: hitung ae/D untuk menyatakan keterlibatan radial sebagai rasio atau persentase.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk alat D = 10 mm dengan ae = 3 mm dan ap = 2 mm, rasio radial = 3/10 = 0,30 atau 30%; kedalaman aksial tetap 2 mm. Latihan: tentukan rasio radial untuk D = 8 mm dan ae = 2 mm (Jawaban: 0,25 atau 25%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan arti dan ukuran dasar ap serta ae, bukan strategi orientasi alat multi-sumbu dalam Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 8.B dan menyediakan ukuran potong untuk menghitung MRR pada subbab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menukar ap dengan ae, padahal keduanya berada pada arah yang berbeda dan berdampak berbeda pada keterlibatan alat.</p>
  </details>
  <details>
  <summary><h3>D. Laju pembuangan material (MRR) dan daya spindel kasar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan volume material yang dibuang per menit dengan perkiraan daya potong berdasarkan gaya spesifik pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung MRR dan estimasi daya potong, lalu membandingkannya dengan daya spindel yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Untuk pendekatan milling dasar, MRR = ap × ae × F menghasilkan volume material terbuang per menit dalam mm³/min. Dengan gaya spesifik pemotongan kc dalam N/mm², perkiraan daya potong Pc dalam kW adalah MRR × kc dibagi 60.000.000, dan kebutuhan daya spindel dapat lebih besar karena rugi-rugi (Groover, 2020, Ch. 24).</p>
  <h4>Definisi &amp; notasi</h4><p>MRR = laju pembuangan material dalam mm³/min; ap dan ae = kedalaman aksial dan lebar radial dalam mm; F = feed rate dalam mm/min; kc = gaya spesifik pemotongan dalam N/mm²; Pc = daya potong dalam kW.</p>
  <h4>Rumus &amp; prosedur</h4><p>MRR = ap × ae × F; Pc ≈ (MRR × kc)/60.000.000. Langkah 1: hitung MRR dari ap, ae, dan F. Langkah 2: kalikan MRR dengan kc dan bagi 60.000.000 untuk memperoleh estimasi kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ap = 2 mm, ae = 3 mm, F = 480 mm/min, dan kc = 1800 N/mm², maka MRR = 2880 mm³/min dan Pc ≈ (2880 × 1800)/60.000.000 = 0,0864 kW. Latihan: hitung MRR untuk ap = 1,5 mm, ae = 4 mm, dan F = 500 mm/min (Jawaban: 3000 mm³/min).</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini tidak menggantikan data daya, efisiensi, dan batas beban puncak dari produsen mesin maupun alat potong.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan ap dan ae dari subbab 8.C serta menjadi dasar pertimbangan parameter bahan pada subbab 8.E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai daya motor nominal sebagai daya potong yang sepenuhnya tersedia tanpa memperhitungkan rugi-rugi transmisi.</p>
  </details>
  <details>
  <summary><h3>E. Menyesuaikan parameter untuk baja lunak vs aluminium</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pertimbangan awal pemilihan kecepatan dan pemakanan untuk baja lunak dan aluminium tanpa menganggap satu angka berlaku untuk semua kondisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun parameter awal yang berbeda untuk kedua bahan dan menyebutkan alasan teknis penyesuaiannya.</p>
  <h4>Poin bahasan</h4><p>Aluminium umumnya memungkinkan Vc lebih tinggi daripada baja lunak, tetapi kecenderungan pembentukan geram melekat menuntut pembuangan geram dan pelumasan yang memadai. Baja lunak umumnya memerlukan Vc lebih rendah, sementara fz, ap, dan ae tetap harus disesuaikan dengan material alat, kekakuan sistem, serta rekomendasi produsen (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Vc = kecepatan potong dalam m/min; fz = pemakanan per gigi dalam mm/gigi; ap = kedalaman aksial dalam mm; ae = lebar radial dalam mm; parameter awal = nilai awal yang perlu divalidasi melalui pemotongan aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap bahan, hitung S = (1000 × Vc)/(π × D), lalu F = S × z × fz. Langkah 1: pilih Vc dan fz awal dari data alat untuk bahan yang dikerjakan. Langkah 2: hitung S dan F, kemudian periksa ap, ae, daya, penjepitan, serta batas mesin sebelum pemotongan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 10 mm dan z = 3, gunakan nilai ilustratif Vc = 150 m/min serta fz = 0,05 mm/gigi untuk aluminium: S ≈ 4775 rpm dan F ≈ 716 mm/min; untuk baja lunak, Vc = 80 m/min serta fz = 0,03 mm/gigi memberi S ≈ 2546 rpm dan F ≈ 229 mm/min. Latihan: hitung S untuk D = 8 mm dan Vc = 100 m/min (Jawaban: sekitar 3979 rpm).</p>
  <h4>Batas Cakupan</h4><p>Angka contoh hanya ilustrasi awal, bukan tabel rekomendasi universal, dan subbab ini tidak membahas perubahan orientasi atau konfigurasi sumbu pada Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum penerapan perhitungan 8.A sampai 8.D pada pemilihan parameter menurut bahan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menaikkan Vc untuk aluminium tanpa memeriksa batas RPM alat dan kemampuan pembuangan geram.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Siklus Kaleng (Canned Cycles) Pengeboran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, parameter, bidang kembali, dan pembatalan siklus pengeboran pada kontrol CNC bergaya Fanuc, bukan siklus pemesinan lain atau detail khusus merek yang tidak dinyatakan.</p>
  <details>
  <summary><h3>A. Siklus bor standar (G81) dan dwell (G82)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada gerak pemakanan G81 dan penahanan di dasar lubang dengan G82, termasuk satuan parameter dwell yang bergantung pada kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan urutan gerak G81 dan G82 serta menghitung waktu dwell sesuai satuan kontrol yang digunakan.</p>
  <h4>Poin bahasan</h4><p>Pada kontrol bergaya Fanuc, G81 memosisikan pahat ke kedalaman Z dengan laju F, lalu menariknya ke bidang kembali yang dipilih; G82 menambahkan penahanan di dasar lubang sebelum penarikan. Satuan P untuk dwell harus diperiksa pada manual kontrol, karena dapat berupa milidetik atau detik. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>G81 = siklus bor tanpa dwell; G82 = siklus bor dengan dwell; Z = kedalaman akhir (mm); R = bidang kembali (mm); F = laju pemakanan (mm/menit); P = waktu dwell dengan satuan sesuai manual kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu dwell t = P/1000 s bila P dinyatakan dalam milidetik; t = P s bila P dinyatakan dalam detik. Langkah 1: periksa satuan P pada manual kontrol. Langkah 2: masukkan nilai P yang menghasilkan waktu tahan yang dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kontrol yang menyatakan P dalam milidetik, P = 1500 menghasilkan t = 1500/1000 = 1,5 s; latihan: berapa lama dwell untuk P = 800 ms? (Jawaban: 0,8 s).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pengeboran vertikal sederhana; pemodelan geometri dan lintasan CAD/CAM berada di Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Sebelum: pengaturan koordinat kerja pada bab sebelumnya; sesudah: Subbab 9.B tentang G83 untuk lubang dalam.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai P selalu bersatuan detik dapat membuat waktu tahan jauh lebih lama daripada yang dimaksud pada kontrol yang memakai milidetik.</p>
  </details>
  <details>
  <summary><h3>B. Siklus peck drilling (G83) untuk lubang dalam buang tatal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemakanan bertahap G83 dan penarikan pahat untuk membantu memutus serta mengeluarkan tatal dari lubang dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan jumlah langkah pemakanan dari kedalaman total dan kedalaman tiap peck, lalu membedakan parameter Q inkremental dari kedalaman akhir Z.</p>
  <h4>Poin bahasan</h4><p>Pada implementasi umum, G83 membagi pengeboran menjadi langkah peck dengan besar Q dan menarik pahat untuk membantu evakuasi tatal; rincian penarikan penuh atau parsial bergantung pada kontrol. Kedalaman total dan nilai Q harus ditetapkan menurut pahat, material, pendingin, serta petunjuk pabrikan. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>G83 = siklus peck drilling; Z = kedalaman akhir (mm); R = bidang kembali (mm); Q = kedalaman tiap peck (mm, umumnya inkremental); F = laju pemakanan (mm/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah peck n = ceil(|Z-R|/Q), dengan Q di atas 0. Langkah 1: hitung kedalaman pengeboran |Z-R|. Langkah 2: bagi kedalaman itu dengan Q dan bulatkan ke atas untuk memperoleh jumlah peck.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari R = 2 mm ke Z = -28 mm dengan Q = 6 mm, kedalaman total = 30 mm dan n = ceil(30/6) = 5 peck; latihan: hitung peck untuk kedalaman total 25 mm dan Q = 6 mm. (Jawaban: 5 peck).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup prinsip G83 dan estimasi jumlah peck, bukan optimasi parameter pemotongan atau lintasan multiaxis dalam Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Sebelum: Subbab 9.A tentang G81 dan G82; sesudah: Subbab 9.C tentang tapping kaku G84.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan Q sebagai kedalaman akhir absolut padahal kontrol mengartikannya sebagai jarak inkremental dapat mengubah jumlah dan kedalaman peck.</p>
  </details>
  <details>
  <summary><h3>C. Siklus tapping kaku (G84) dengan sinkronisasi S dan F</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan putaran spindle S, pitch ulir, dan laju pemakanan F selama tapping kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung F dari S dan pitch ulir metrik serta memeriksa konsistensi satuan sebelum menjalankan siklus.</p>
  <h4>Poin bahasan</h4><p>Dalam tapping kaku, gerak sumbu Z disinkronkan dengan putaran spindle agar pahat mengikuti pitch ulir selama masuk dan keluar. Untuk ulir metrik, laju pemakanan aksial yang cocok secara nominal adalah F = S × pitch, tetapi mode serta format siklus harus sesuai manual kontrol. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>G84 = siklus tapping; S = putaran spindle (putaran/menit); F = laju pemakanan aksial (mm/menit); pitch p = jarak antarulir (mm/putaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>F = S × p. Langkah 1: nyatakan pitch ulir dalam mm/putaran dan S dalam putaran/menit. Langkah 2: kalikan keduanya untuk memperoleh F dalam mm/menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pitch p = 1,5 mm dan S = 600 putaran/menit, F = 600 × 1,5 = 900 mm/menit; latihan: hitung F untuk p = 1,25 mm dan S = 400 putaran/menit. (Jawaban: 500 mm/menit).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada hubungan sinkronisasi tapping metrik; pemrograman jalur pahat multi-sumbu dibahas dalam Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Sebelum: Subbab 9.B tentang G83; sesudah: Subbab 9.D tentang G98 dan G99.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan F yang tidak sesuai dengan S × pitch pada tapping kaku dapat merusak ulir atau membebani tap dan spindle.</p>
  </details>
  <details>
  <summary><h3>D. Bidang kembali R-plane (G98 vs G99) menghindari klem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ketinggian penarikan akhir siklus dan pemilihan G98 atau G99 untuk menghindari penghalang di antara lubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan mode kembali yang sesuai dari posisi awal, bidang R, dan tinggi klem sebelum memilih urutan pengeboran.</p>
  <h4>Poin bahasan</h4><p>Pada kontrol yang mengikuti konvensi umum, G98 menarik pahat ke bidang awal sebelum siklus, sedangkan G99 menariknya ke bidang R setelah tiap lubang. Bidang R dan bidang awal harus berada di atas benda kerja atau penghalang yang dilintasi sesuai lintasan aktual dan konfigurasi kontrol. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>G98 = kembali ke bidang awal; G99 = kembali ke bidang R; Zawal = koordinat bidang awal (mm); R = koordinat bidang kembali (mm); Zklem = tinggi puncak klem (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak bebas vertikal c = Zkembali - Zklem untuk koordinat Z positif ke atas; c harus lebih besar dari nol dengan margin aman yang ditetapkan proses. Langkah 1: tentukan Zklem tertinggi pada lintasan. Langkah 2: pilih Zkembali yang memberi jarak bebas memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Zklem = 18 mm, Zawal = 35 mm, dan R = 5 mm, G98 memberi c = 35 - 18 = 17 mm, sedangkan G99 memberi c = 5 - 18 = -13 mm sehingga tidak aman melintasi klem pada ketinggian R; latihan: berapa c G98 bila Zklem = 20 mm? (Jawaban: 15 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya membandingkan bidang kembali pada siklus bor; penghindaran tabrakan dalam lintasan multi-sumbu berada di Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Sebelum: Subbab 9.C tentang G84; sesudah: Subbab 9.E tentang pembatalan dengan G80.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan G99 dengan bidang R di bawah puncak klem dapat membuat pahat melintasi klem pada ketinggian yang tidak cukup.</p>
  </details>
  <details>
  <summary><h3>E. Pembatalan siklus kaleng wajib dengan G80</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penghentian mode siklus aktif sebelum gerak berikutnya yang tidak dimaksudkan sebagai posisi lubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi lokasi G80 yang tepat dan memeriksa bahwa blok sesudahnya tidak lagi diproses sebagai bagian dari siklus pengeboran.</p>
  <h4>Poin bahasan</h4><p>G80 membatalkan siklus kaleng aktif pada kontrol yang menggunakan konvensi umum, sehingga gerak berikutnya tidak ditafsirkan sebagai pengulangan siklus. Setelah pembatalan, periksa modal lain seperti bidang kerja, kompensasi, dan mode absolut atau inkremental secara terpisah. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>G80 = pembatalan siklus kaleng; siklus aktif = mode pengeboran yang masih berlaku setelah blok pemanggil; blok = satu baris program NC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aman: blok siklus aktif → posisi lubang yang diperlukan → G80 → gerak non-siklus berikutnya. Langkah 1: tempatkan G80 setelah lubang terakhir dalam kelompok siklus. Langkah 2: verifikasi bahwa blok sesudah G80 tidak memuat gerak yang seharusnya menjadi lubang siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Program memiliki 4 posisi lubang dalam siklus aktif; letakkan G80 sesudah posisi lubang ke-4 dan sebelum gerak pindah aman, sehingga jumlah posisi yang diproses tetap 4; latihan: setelah posisi lubang ke-6, kode apa yang membatalkan siklus? (Jawaban: G80).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pembatalan siklus pengeboran, bukan prosedur keselamatan mesin atau verifikasi seluruh program pada simulator.</p>
  <h4>Keterkaitan</h4><p>Sebelum: Subbab 9.D tentang G98 dan G99; sesudah: bab berikutnya mengenai operasi pemesinan lain.</p>
  <h4>Kesalahan umum</h4><p>Lupa menulis G80 setelah rangkaian lubang dapat menyebabkan blok posisi berikutnya menjalankan siklus lagi pada koordinat yang tidak dimaksud.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Dasar Pemrograman CNC Turning (Bubut)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dasar pemrograman mesin bubut CNC dua sumbu (X diameter dan Z memanjang), kendali kecepatan potong konstan (G96/G50), siklus G70/G71/G76, serta kompensasi radius nose pahat, tanpa membahas pemesinan turn-mill multi-sumbu (Buku 80).</p>
  <details>
  <summary><h3>A. Sumbu X (diameter) dan Z (memanjang) pada mesin bubut CNC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembacaan koordinat X sebagai diameter dan Z sebagai posisi sepanjang sumbu spindel pada bubut CNC yang memakai pemrograman diameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah koordinat radius menjadi koordinat X berdiameter dan menentukan arah gerak Z dari titik nol benda kerja.</p>
  <h4>Poin bahasan</h4><p>Pada pemrograman diameter, perpindahan radial 1 mm setara dengan perubahan koordinat X sebesar 2 mm, sedangkan Z menyatakan posisi aksial dalam mm. Tanda positif atau negatif Z bergantung pada lokasi titik nol dan konfigurasi mesin, sehingga arah gerak harus dipastikan dari sistem koordinat kerja (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>X = koordinat diameter dalam mm; r = radius dalam mm; Z = koordinat aksial dalam mm; titik nol benda kerja = acuan koordinat program.</p>
  <h4>Rumus &amp; prosedur</h4><p>X = 2r. Langkah 1: tentukan radius atau diameter target dari gambar. Langkah 2: jika ukuran yang diberikan berupa radius, kalikan dua untuk memperoleh nilai X pada mode diameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: radius target 12 mm menghasilkan X = 2 × 12 = 24 mm. Jawaban: programkan X24. Latihan: berapa nilai X untuk radius 8,5 mm? (Jawaban: X17 mm.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada koordinat bubut dua sumbu dan tidak mencakup pemodelan geometri CAD/CAM yang dibahas dalam Buku 79 atau pemrograman 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar koordinat bagi subbab B tentang pengaturan kecepatan spindel dan subbab C tentang siklus pemotongan.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan radius 12 mm sebagai X12 pada mesin yang mengharapkan pemrograman diameter membuat diameter sasaran menjadi setengah dari yang dimaksud.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan potong konstan (G96) dan batas RPM (G50)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan diameter benda kerja, kecepatan potong konstan G96, dan pembatas putaran maksimum G50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung RPM teoritis untuk diameter tertentu dan memeriksa apakah nilai tersebut melewati batas RPM yang diprogram.</p>
  <h4>Poin bahasan</h4><p>Dalam satuan metrik, G96 menetapkan kecepatan potong konstan dalam m/min sehingga RPM meningkat saat diameter pemotongan mengecil. G50 dapat digunakan untuk membatasi RPM maksimum pada banyak kontrol bubut, tetapi format dan perilaku kodenya harus diverifikasi pada manual mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Vc = kecepatan potong dalam m/min; D = diameter pemotongan dalam mm; n = putaran spindel dalam rev/min atau RPM; G96 = mode kecepatan potong konstan; G50 = pembatas RPM pada kontrol yang mendukungnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>n = (1000 × Vc)/(π × D), lalu RPM aktual dibatasi menjadi nilai yang tidak melebihi n maksimum. Langkah 1: hitung n teoritis dari Vc dan D. Langkah 2: bandingkan hasil dengan batas G50 dan gunakan nilai yang lebih rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Vc = 180 m/min, D = 40 mm, dan batas G50 = 1800 RPM. n teoritis = 1000 × 180/(π × 40) = 1432 RPM, sehingga RPM aktual sekitar 1432 RPM. Latihan: pada D = 20 mm dengan data dan batas yang sama, berapa RPM aktual? (Jawaban: teoritis 2865 RPM, dibatasi menjadi 1800 RPM.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pengaturan kecepatan spindel bubut, bukan penentuan parameter pemotongan otomatis melalui CAD/CAM dalam Buku 79 atau lintasan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti koordinat X-Z pada subbab A dan mendukung pemilihan kondisi pemotongan untuk siklus G71 dan G70 pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan G96 tanpa pembatas RPM yang sesuai dapat memerintahkan putaran yang melampaui batas aman spindel saat diameter pemotongan mengecil.</p>
  </details>
  <details>
  <summary><h3>C. Siklus pengasaran memanjang (G71) dan finishing (G70)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fungsi siklus G71 untuk pengasaran kontur memanjang dan G70 untuk menyelesaikan kontur yang telah didefinisikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi urutan blok profil P-Q dan menjelaskan perbedaan fungsi G71 dengan G70 pada contoh program bubut.</p>
  <h4>Poin bahasan</h4><p>Pada format kontrol yang umum, G71 mengulang pemotongan pengasaran berdasarkan kontur yang dibatasi nomor blok P dan Q, dengan parameter kedalaman potong dan allowance yang bergantung pada format kontrol. G70 memanggil kontur P-Q yang sama untuk lintasan finishing, tetapi sintaks, arah pemotongan, dan dukungan siklus harus diperiksa pada manual mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>G71 = siklus pengasaran memanjang; G70 = siklus finishing; P dan Q = nomor blok awal dan akhir kontur; allowance = sisa material untuk finishing, biasanya dinyatakan dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Allowance akhir radial a = (D_kasar − D_selesai)/2 untuk diameter luar yang konsentris. Langkah 1: tentukan kontur akhir serta allowance yang diperlukan. Langkah 2: panggil G71 untuk mengasari kontur P-Q, lalu G70 untuk finishing kontur tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: diameter hasil pengasaran 42 mm dan diameter akhir 40 mm. Allowance radial = (42 − 40)/2 = 1 mm. Jawaban: tersisa 1 mm secara radial untuk finishing, sebelum mempertimbangkan toleransi dan strategi pahat. Latihan: bila diameter kasar 36 mm dan diameter akhir 34 mm, berapa allowance radial? (Jawaban: 1 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada siklus bubut dua sumbu dan tidak mengulas pembuatan lintasan CAD/CAM dalam Buku 79 atau pemesinan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan koordinat dari subbab A dan kondisi spindel dari subbab B, lalu menjadi prasyarat untuk pengaturan ulir pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan allowance diameter 2 mm sebagai allowance radial 2 mm akan menyisakan material dua kali lebih banyak daripada yang dimaksud.</p>
  </details>
  <details>
  <summary><h3>D. Pembuatan ulir dengan siklus G76 dan pitch presisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan pitch, jumlah awal ulir, dan parameter siklus G76 untuk menghasilkan ulir dengan jarak puncak yang sesuai spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pitch per putaran untuk ulir satu awal dan menentukan panjang gerak untuk sejumlah putaran ulir.</p>
  <h4>Poin bahasan</h4><p>Untuk ulir satu awal, pitch sama dengan lead, yaitu jarak aksial yang ditempuh dalam satu putaran; ulir multi-awal memiliki lead sebesar pitch dikalikan jumlah awal. G76 adalah siklus ulir yang sintaks dan definisi parameternya berbeda antar-kontrol, sehingga pitch, diameter, arah, dan batas RPM harus dicocokkan dengan spesifikasi serta manual mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>P = pitch dalam mm; L = lead dalam mm/rev; k = jumlah awal ulir; N = jumlah putaran; G76 = siklus pemotongan ulir pada kontrol yang mendukungnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>L = kP dan panjang gerak aksial untuk N putaran adalah s = NL. Langkah 1: tentukan pitch dan jumlah awal ulir dari gambar atau standar. Langkah 2: hitung lead serta panjang gerak, lalu masukkan pitch dan parameter yang sesuai dengan format G76 kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: ulir satu awal dengan pitch 2,5 mm dan panjang 20 mm. L = 1 × 2,5 = 2,5 mm/rev dan N = 20/2,5 = 8 putaran. Jawaban: pitch yang diprogram untuk ulir ini adalah 2,5 mm dan panjang 20 mm setara 8 putaran. Latihan: berapa lead ulir dua awal dengan pitch 1,5 mm? (Jawaban: 3 mm/rev.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup perhitungan pitch dan konsep siklus ulir bubut, bukan pemodelan ulir CAD/CAM dalam Buku 79 atau strategi pemotongan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan pemahaman koordinat dan siklus dari subbab A sampai C, kemudian dilanjutkan dengan kompensasi radius ujung pahat pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan lead sebagai pitch pada ulir multi-awal menyebabkan jarak antarpuncak ulir tidak sesuai spesifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan radius nose pahat R pada kompensasi G41/G42</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fungsi radius ujung pahat dalam kompensasi lintasan G41/G42 serta pengaruh orientasi pahat dan arah gerak terhadap lintasan aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan nilai radius nose dari arah kompensasi dan memeriksa apakah nilai geometri pahat sesuai dengan data pahat yang dipasang.</p>
  <h4>Poin bahasan</h4><p>Radius nose R adalah radius pembulatan ujung insert yang dinyatakan dalam mm, sedangkan G41 dan G42 memilih sisi kompensasi relatif terhadap arah gerak yang diprogram pada kontrol terkait. Kompensasi yang benar juga memerlukan data orientasi ujung pahat dan nilai radius yang sesuai; arti kiri atau kanan tidak boleh ditentukan tanpa memperhatikan arah lintasan dan konvensi kontrol (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>R = radius nose pahat dalam mm; G41 = kompensasi sisi kiri menurut arah gerak pada kontrol yang mendukungnya; G42 = kompensasi sisi kanan; orientasi pahat = kode atau data posisi ujung pahat yang dipakai kontrol untuk menghitung lintasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk lintasan lurus, besar offset normal akibat radius adalah R; koordinat offset harus ditentukan dari arah lintasan dan sisi kompensasi. Langkah 1: masukkan radius dan orientasi pahat yang terukur ke tabel geometri kontrol. Langkah 2: pilih G41 atau G42 berdasarkan sisi lintasan yang diperlukan dan verifikasi dengan simulasi atau gerak uji aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: insert memiliki radius terukur 0,8 mm dan lintasan lurus sejajar sumbu Z. Besar offset normal yang relevan adalah 0,8 mm, sedangkan tanda dan arah X-nya bergantung pada arah gerak serta orientasi pahat. Jawaban: gunakan R0,8 pada data pahat dan tentukan G41/G42 dari konvensi kontrol serta lintasan. Latihan: berapa besar offset normal untuk radius 0,4 mm? (Jawaban: 0,4 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas kompensasi nose pahat pada bubut CNC dan tidak mencakup desain geometri CAD/CAM dalam Buku 79 atau kompensasi lintasan 5-sumbu dalam Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 10 dengan menerapkan lintasan dan geometri pahat pada operasi pengasaran, finishing, dan ulir dari subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap G41 selalu berarti kompensasi menuju diameter lebih besar tanpa memeriksa arah gerak dan orientasi pahat dapat menghasilkan lintasan salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Transfer Program, DNC, dan Manajemen File NC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemindahan, pengendalian versi, dan otorisasi program NC sebelum dijalankan, tanpa membahas pembuatan lintasan pahat atau konfigurasi parameter mesin secara mendalam.</p>
  <details>
  <summary><h3>A. Pemindahan file melalui USB, Ethernet, RS-232, dan jaringan pabrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan alur transfer program dari media lepas-pasang, koneksi serial, dan jaringan pabrik hingga verifikasi file di kontrol CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan waktu transfer dan menyebutkan dua pemeriksaan integritas sebelum program dipilih pada kontrol.</p>
  <h4>Poin bahasan</h4><p>USB dan Ethernet lazim dipakai untuk memindahkan file, sedangkan RS-232 memerlukan kecocokan laju baud, bit data, paritas, dan bit henti pada kedua ujung koneksi. Setelah transfer, cocokkan ukuran file dan checksum atau tanda tangan digital dengan sumber yang disetujui sebelum pemuatan. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>USB adalah antarmuka bus serial universal; Ethernet adalah teknologi jaringan lokal; RS-232 adalah antarmuka komunikasi serial; baud menyatakan simbol per detik; B adalah ukuran file dalam byte, R adalah laju transfer efektif dalam bit per detik, dan t adalah waktu dalam sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>t = 8B/R. Langkah 1: samakan satuan ukuran file ke byte dan laju ke bit per sekon. Langkah 2: hitung t, lalu bandingkan ukuran file atau checksum hasil transfer dengan catatan sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>File 2.000.000 byte ditransfer pada laju efektif 500.000 bit/s; t = 8 × 2.000.000 / 500.000 = 32 s. Jawaban: perkiraan waktu transfer 32 sekon, belum termasuk jeda komunikasi. Latihan: berapa waktu untuk 1.000.000 byte pada 400.000 bit/s? (Jawaban: 20 s.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pengiriman dan verifikasi file NC, bukan pembuatan geometri atau lintasan CAM yang menjadi cakupan Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.1 menjadi dasar transfer pada subbab 11.2 dan dilanjutkan dengan pengendalian identitas file pada subbab 11.3.</p>
  <h4>Kesalahan umum</h4><p>Mengatur laju baud berbeda pada pengirim dan kontrol CNC dapat menghasilkan transfer gagal atau isi file rusak meskipun nama file tampak benar.</p>
  </details>
  <details>
  <summary><h3>B. Mode Direct Numerical Control (DNC) untuk program besar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pengiriman program secara berkelanjutan dari komputer atau server ke kontrol CNC ketika kapasitas memori lokal terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lama aliran program berdasarkan jumlah blok, panjang blok, dan laju transmisi, serta mengidentifikasi kebutuhan uji komunikasi sebelum produksi.</p>
  <h4>Poin bahasan</h4><p>DNC mengalirkan blok program ke kontrol selama pemesinan sehingga seluruh program besar tidak harus disimpan sekaligus di memori kontrol. Laju pengiriman harus mencukupi konsumsi blok oleh kontrol dan koneksi perlu diuji untuk jeda, kehilangan data, serta pemulihan komunikasi. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>DNC adalah pengiriman program NC secara langsung atau berkelanjutan dari komputer ke kontrol; N adalah jumlah blok, L adalah panjang rata-rata blok dalam bit, R adalah laju efektif dalam bit per sekon, dan t adalah waktu alir dalam sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>t = NL/R. Langkah 1: hitung total data sebagai jumlah blok dikalikan panjang rata-rata tiap blok. Langkah 2: bagi total data dengan laju efektif dan pastikan laju penerimaan kontrol memadai untuk pemotongan.</p>
  <h4>Contoh &amp; latihan</h4><p>Program berisi 12.000 blok dengan panjang rata-rata 800 bit per blok dan laju efektif 240.000 bit/s; t = 12.000 × 800 / 240.000 = 40 s. Jawaban: seluruh data memerlukan sekitar 40 sekon untuk dialirkan. Latihan: berapa waktunya untuk 6.000 blok, masing-masing 1.000 bit, pada 300.000 bit/s? (Jawaban: 20 s.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas aliran dan keandalan komunikasi DNC, bukan pemrograman multi-sumbu atau strategi lintasan yang dibahas dalam Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.2 menggunakan koneksi yang diperkenalkan pada 11.1 dan meneruskan perhatian ke identifikasi versi pada 11.3.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan DNC tanpa memastikan laju pengiriman mencukupi dapat membuat kontrol menunggu blok berikutnya dan mengganggu kesinambungan pemesinan.</p>
  </details>
  <details>
  <summary><h3>C. Penamaan file, kontrol revisi, dan pencadangan parameter</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara membedakan file program dan parameter berdasarkan identitas, revisi, status persetujuan, serta lokasi cadangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun nama file yang mencakup nomor komponen, operasi, revisi, dan status, lalu mencatat lokasi serta tanggal pencadangan parameter.</p>
  <h4>Poin bahasan</h4><p>Nama file harus konsisten dengan nomor komponen, operasi, revisi, dan status persetujuan agar operator dapat membedakan berkas yang sah dari berkas lama. Simpan salinan parameter mesin secara terkendali, catat tanggal dan sumbernya, serta batasi perubahan pada personel berwenang. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Revisi adalah penanda perubahan terkendali pada program; checksum adalah nilai ringkas untuk mendeteksi perubahan data; t adalah waktu sejak pencadangan dalam hari, dan I adalah interval pencadangan dalam hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>n = ⌈t/I⌉. Langkah 1: tentukan jumlah hari sejak pencadangan terakhir dan interval pencadangan yang ditetapkan. Langkah 2: bulatkan hasil pembagian ke atas untuk memperoleh jumlah interval yang telah terlewati dan lakukan pencadangan bila tenggat tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pencadangan dilakukan setiap 7 hari dan salinan terakhir berusia 16 hari; n = ⌈16/7⌉ = 3 interval. Jawaban: pencadangan telah melewati tenggat dan salinan baru perlu dibuat sebelum perubahan parameter atau produksi berikutnya. Latihan: jika usia salinan 10 hari dan interval 5 hari, berapa interval berlalu? (Jawaban: 2 interval.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya penamaan, revisi, dan perlindungan salinan file NC serta parameter, bukan desain model CAD atau pengaturan strategi CAM dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.3 mengendalikan file hasil transfer dari 11.1 atau DNC dari 11.2 dan menjadi dasar pemeriksaan salah muat pada 11.4.</p>
  <h4>Kesalahan umum</h4><p>Menimpa file revisi yang disetujui tanpa menaikkan penanda revisi menghilangkan jejak perubahan dan dapat membuat program berbeda tampak identik.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan salah muat program lama di mesin produksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pemeriksaan berlapis untuk memastikan program yang dipilih di kontrol cocok dengan komponen, operasi, revisi, dan status produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan daftar verifikasi sebelum siklus dengan memeriksa identitas program, revisi, tanggal persetujuan, dan kecocokan nomor komponen.</p>
  <h4>Poin bahasan</h4><p>Pisahkan berkas produksi yang disetujui dari arsip lama dan gunakan identitas program yang terlihat pada layar kontrol untuk mencocokkan nomor komponen serta revisi pada lembar kerja. Sebelum siklus dimulai, verifikasi program aktif dan jalankan pemeriksaan aman sesuai prosedur mesin, termasuk simulasi atau gerak kering bila diwajibkan. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Program aktif adalah program yang dipilih atau dimuat pada kontrol; revisi adalah tingkat perubahan yang disetujui; k adalah jumlah butir pemeriksaan yang lulus dan K adalah jumlah seluruh butir pemeriksaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = 100k/K%. Langkah 1: hitung butir pemeriksaan yang lulus dan jumlah butir yang diwajibkan. Langkah 2: hitung persentase kelulusan, tetapi izinkan eksekusi hanya jika seluruh butir wajib lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar memuat 8 pemeriksaan wajib dan 7 lulus; P = 100 × 7/8 = 87,5%. Jawaban: program belum boleh dijalankan karena satu pemeriksaan wajib gagal. Latihan: jika 10 dari 10 butir lulus, berapa nilai P? (Jawaban: 100%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada identitas dan validasi pemilihan program sebelum eksekusi, bukan penyusunan lintasan kompleks pada Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.4 memakai kontrol revisi dari 11.3 dan menjadi prasyarat otorisasi operator pada 11.5.</p>
  <h4>Kesalahan umum</h4><p>Memilih berkas hanya berdasarkan nama komponen tanpa mencocokkan revisi dan status persetujuan dapat mengaktifkan program lama.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur tanda tangan operator sebelum eksekusi batch</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan pencatatan persetujuan operator dan pemeriksaan pra-produksi yang dapat ditelusuri sebelum satu batch dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi catatan pelepasan batch dengan identitas program, revisi, nomor mesin, pemeriksaan wajib, waktu, dan tanda tangan operator.</p>
  <h4>Poin bahasan</h4><p>Operator mencatat nomor komponen, nomor program, revisi, identitas mesin, dan hasil pemeriksaan sebelum menandatangani pelepasan batch. Tanda tangan membuktikan bahwa pemeriksaan prosedural telah dilakukan, tetapi tidak menggantikan verifikasi teknis, pengamanan mesin, atau persetujuan mutu yang diwajibkan. (Oberg et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Batch adalah kelompok benda kerja yang diproses dalam satu lot; t adalah waktu mulai dalam format tanggal dan jam lokal; ID adalah pengenal operator; dan status adalah hasil pemeriksaan, misalnya lulus atau tahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_lepas = N_total − N_tahan. Langkah 1: catat jumlah benda kerja total dan jumlah yang ditahan sebelum pelepasan. Langkah 2: hitung jumlah yang boleh diproses dan jangan mulai bila identitas program atau tanda tangan wajib belum lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Batch berisi 120 benda kerja dan 5 ditahan karena pemeriksaan awal; N_lepas = 120 − 5 = 115. Jawaban: paling banyak 115 benda kerja dapat dilepas ke proses, setelah seluruh otorisasi wajib lengkap. Latihan: dari 80 benda kerja, 3 ditahan; berapa jumlah yang dilepas? (Jawaban: 77.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini berfokus pada otorisasi dan keterlacakan sebelum batch, bukan pengaturan teknis sumbu atau pemrograman lima sumbu pada Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab 11.5 menutup rangkaian dengan memakai pemeriksaan program aktif pada 11.4 sebagai dasar pelepasan produksi.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani lembar pelepasan sebelum memastikan nomor revisi pada kontrol sama dengan revisi yang disetujui membuat catatan operator tidak membuktikan program yang benar telah dipilih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Simulasi Kering (Dry Run) dan Verifikasi Program</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada verifikasi program CNC sebelum pemotongan produksi, bukan penyusunan strategi pemesinan atau pengoperasian mesin tanpa prosedur keselamatan pabrikan.</p>
  <details>
  <summary><h3>A. Tiga lapis verifikasi: backplot, graphics layar, dan dry run</h3></summary>
  <p><strong>Catatan:</strong> Backplot memeriksa lintasan dari data program, graphics layar menampilkan simulasi pada kontrol, dan dry run menguji gerak mesin dengan kondisi pembuktian yang ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan tiga lapis verifikasi dan mencatat sekurangnya satu jenis kesalahan yang dapat ditemukan oleh masing-masing lapis.</p>
  <h4>Poin bahasan</h4><p>Backplot dapat mengungkap urutan lintasan atau koordinat yang keliru tanpa menggerakkan mesin, sedangkan graphics layar memeriksa tampilan simulasi pada sistem kontrol yang digunakan. Dry run menguji gerak aktual mesin dalam kondisi aman yang ditetapkan prosedur fasilitas, sehingga bukan pengganti pemeriksaan program dan setelan kerja; (Smid, 2007, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Backplot adalah rekonstruksi lintasan dari data program; graphics layar adalah simulasi pada kontrol; dry run adalah uji gerak mesin tanpa pemotongan; lintasan dinyatakan dalam mm dan sudut dalam derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat posisi simulasi: e = √[(x_s−x_p)²+(y_s−y_p)²+(z_s−z_p)²] mm. Langkah 1: catat posisi simulasi (x_s,y_s,z_s) dan posisi rencana (x_p,y_p,z_p). Langkah 2: hitung e dan telusuri penyebab bila e melebihi toleransi verifikasi yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Posisi rencana (20, 10, 5) mm dan simulasi (20, 10, 4) mm memberi e = 1 mm. Jawaban: ada selisih 1 mm pada sumbu Z yang perlu ditelusuri sebelum dry run. Latihan: jika selisih koordinat hanya pada X sebesar 0,4 mm, berapa e? (Jawaban: 0,4 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup verifikasi lintasan, bukan pembuatan geometri atau strategi CAM yang termasuk Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka rangkaian verifikasi Bab 12 dan menjadi dasar bagi Subbab 12.2 tentang Single Block serta Feed Rate Override.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lintasan backplot yang tampak benar sebagai bukti bahwa offset benda kerja dan offset panjang pahat pada mesin juga benar.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan mode Single Block dan Feed Rate Override 10%</h3></summary>
  <p><strong>Catatan:</strong> Single Block menjalankan satu blok program per konfirmasi operator, sedangkan Feed Rate Override 10% menurunkan laju pemakanan yang diperintah menjadi sepersepuluhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju pemakanan aktual pada override 10% dan menjelaskan fungsi jeda pemeriksaan antarblok.</p>
  <h4>Poin bahasan</h4><p>Pada mode Single Block, operator memeriksa gerak setelah setiap blok dijalankan dan hanya melanjutkan setelah memastikan posisi serta fungsi gerak sesuai rencana. Jika kontrol menerapkan override terhadap laju pemakanan terprogram, setelan 10% menghasilkan laju sebesar 0,10 kali nilai perintah, tetapi tidak otomatis mengurangi semua gerak cepat atau menggantikan pembatasan lain pada kontrol; (Smid, 2007, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Single Block adalah mode eksekusi satu blok per siklus konfirmasi; Feed Rate Override (FRO) adalah persentase pengali laju pemakanan; F dalam mm/menit dan FRO dalam persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_aktual = F_program × FRO/100. Langkah 1: baca F_program pada blok yang diuji. Langkah 2: kalikan dengan 0,10 saat FRO disetel 10%, lalu pastikan jenis gerak tersebut memang terkena override pada kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika F_program = 600 mm/menit dan FRO = 10%, maka F_aktual = 600 × 0,10 = 60 mm/menit. Jawaban: laju pemakanan menjadi 60 mm/menit untuk gerak yang tunduk pada FRO. Latihan: hitung laju untuk F_program 240 mm/menit. (Jawaban: 24 mm/menit).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan verifikasi laju dan eksekusi blok, bukan pemilihan parameter potong untuk material tertentu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 12.1 dan mendahului 12.3 tentang jarak bebas pahat saat pendekatan pertama.</p>
  <h4>Kesalahan umum</h4><p>Menganggap FRO 10% memperlambat rapid traverse pada semua kontrol tanpa memeriksa perilaku kontrol dan prosedur mesin yang digunakan.</p>
  </details>
  <details>
  <summary><h3>C. Jarak bebas (clearance) pahat saat pertama mendekati benda</h3></summary>
  <p><strong>Catatan:</strong> Jarak bebas pendekatan pertama adalah ruang terencana antara pahat dan benda sebelum gerak menuju titik awal pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak pendekatan dari koordinat pahat dan permukaan benda serta menyebutkan sumber verifikasi dimensinya.</p>
  <h4>Poin bahasan</h4><p>Titik pendekatan harus berada di luar benda kerja dan perlengkapan penjepit dengan jarak yang mempertimbangkan pahat, runout, orientasi, serta ketidakpastian setelan. Nilai clearance tidak universal; operator harus membandingkan koordinat pendekatan dengan permukaan aktual dan memastikan gerak awal tidak melintasi ragum atau penjepit; (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Clearance c adalah jarak tegak lurus antara titik pahat yang ditetapkan untuk pendekatan dan permukaan benda, dinyatakan dalam mm; Z_s adalah koordinat permukaan dan Z_a koordinat pendekatan pada sistem koordinat yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sumbu Z positif menjauhi benda: c = Z_a − Z_s. Langkah 1: ukur atau tetapkan Z_s dan koordinat pendekatan Z_a dengan datum yang sama. Langkah 2: hitung c dan bandingkan dengan clearance minimum yang disetujui untuk setup tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Permukaan benda berada pada Z_s = 0 mm dan titik pendekatan pada Z_a = 8 mm, sehingga c = 8 − 0 = 8 mm. Jawaban: clearance nominal 8 mm, yang tetap harus diperiksa terhadap penjepit dan panjang pahat. Latihan: jika Z_s = 2 mm dan Z_a = 11 mm, berapa c? (Jawaban: 9 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas clearance pendekatan awal dalam setup yang telah ditetapkan, bukan perancangan lintasan multi-sumbu yang menjadi cakupan Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 12.2 dan mendahului 12.4 tentang pemeriksaan jarak tempuh terhadap soft limit sumbu.</p>
  <h4>Kesalahan umum</h4><p>Mengukur clearance dari ujung pahat ke permukaan benda tetapi mengabaikan penjepit yang lebih tinggi pada jalur pendekatan.</p>
  </details>
  <details>
  <summary><h3>D. Pengecekan jarak tempuh terhadap batas soft limit sumbu</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan soft limit membandingkan koordinat gerak terencana dengan rentang perjalanan sumbu yang diizinkan oleh konfigurasi kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sisa margin terhadap batas sumbu dan menandai lintasan yang melampaui rentang yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap sumbu, koordinat minimum dan maksimum program harus berada di dalam batas lunak yang dikonfigurasi pada kontrol, dengan memperhitungkan offset dan sistem koordinat aktif. Margin terhadap batas bukan bukti bebas tabrakan karena batas lunak tidak mendeteksi seluruh benda, pahat, atau perlengkapan yang berada di jalur; (Smid, 2007, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>L_min dan L_max adalah batas lunak sumbu dalam mm; P_min dan P_max adalah koordinat ekstrem lintasan dalam sistem koordinat yang sesuai; margin m adalah jarak koordinat lintasan ke batas terdekat.</p>
  <h4>Rumus &amp; prosedur</h4><p>m = min(P_min−L_min, L_max−P_max); lintasan berada di dalam batas bila m ≥ 0 mm. Langkah 1: tentukan ekstrem lintasan dan batas lunak untuk tiap sumbu dalam acuan koordinat yang sama. Langkah 2: hitung m; bila negatif, hentikan verifikasi dan perbaiki lintasan atau setup melalui prosedur yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Batas sumbu X adalah −500 sampai 500 mm dan lintasan berada dari −480 sampai 470 mm. m = min[−480−(−500), 500−470] = min(20, 30) = 20 mm. Jawaban: lintasan memiliki margin minimum 20 mm. Latihan: bila P_max = 505 mm dan L_max = 500 mm, berapa m pada sisi maksimum? (Jawaban: −5 mm, melampaui batas).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas batas lunak sumbu dan koordinat lintasan, bukan pembuktian volume kerja mesin lima sumbu dalam Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 12.3 dan mendahului 12.5 tentang daftar periksa sebelum mode prove-out dilepas.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan koordinat program dengan batas mesin tanpa memastikan offset kerja dan sistem koordinat aktif telah diperhitungkan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa sebelum melepas mode pembuktian (prove-out)</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa prove-out memastikan bukti verifikasi, kondisi setup, dan respons mesin telah ditinjau sebelum pembatasan pembuktian dilepas sesuai prosedur fasilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai kesiapan program dengan daftar periksa yang mencakup lintasan, offset, pahat, clearance, batas sumbu, dan fungsi keselamatan.</p>
  <h4>Poin bahasan</h4><p>Sebelum melepas mode pembuktian, pastikan versi program yang disetujui telah diperiksa, offset dan pahat cocok dengan setup, lintasan telah ditinjau, serta alarm dan perilaku gerak telah ditangani. Pelepasan pembatasan hanya dilakukan oleh personel berwenang sesuai prosedur mesin dan fasilitas, setelah semua item yang diwajibkan dinyatakan lulus; (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Prove-out adalah proses pembuktian program dan setup sebelum penggunaan rutin; status lulus/gagal adalah hasil pemeriksaan tiap item; offset dinyatakan dalam mm dan identitas program berupa nomor atau revisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persentase item lulus = 100 × N_lulus/N_total. Langkah 1: hitung item wajib dan tandai setiap item lulus atau gagal berdasarkan bukti pemeriksaan. Langkah 2: hitung persentasenya, tetapi jangan melepas pembatasan bila ada item wajib yang gagal atau belum diperiksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 12 item, 11 lulus dan satu item wajib belum diperiksa: persentase lulus = 100 × 11/12 = 91,7%. Jawaban: prove-out belum boleh dinyatakan selesai karena masih ada item wajib yang belum diverifikasi. Latihan: dari 10 item, 10 lulus, berapa persentasenya? (Jawaban: 100%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan kriteria verifikasi dan eskalasi, bukan memberi kewenangan untuk mengubah interlock atau melewati prosedur keselamatan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian Bab 12 setelah 12.4 dan menjadi gerbang verifikasi sebelum prosedur operasi berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Melepas pembatasan prove-out hanya karena simulasi layar selesai tanpa mencatat hasil pemeriksaan offset dan gerak aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Keselamatan Kerja (K3) Saat Mengoperasikan CNC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengenalan bahaya dan tindakan pencegahan dasar saat mengoperasikan CNC, tanpa menggantikan pelatihan, prosedur kerja, atau petunjuk pabrikan mesin.</p>
  <details>
  <summary><h3>A. Risiko tabrakan kecepatan tinggi (crash) dan serpihan mental</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada bahaya gerak sumbu atau spindel yang bertabrakan dengan benda kerja, perkakas, ragum, atau bagian mesin serta serpihan yang terlontar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Operator dapat menyebutkan sedikitnya tiga sumber crash dan tiga langkah pencegahan sebelum siklus pemesinan dimulai.</p>
  <h4>Poin bahasan</h4><p>Crash dapat merusak perkakas, benda kerja, dan mesin, serta melontarkan serpihan tajam; jangan berada pada lintasan lontaran yang mungkin terjadi. Sebelum menjalankan program, periksa penjepitan, jalur gerak, offset, dan kondisi pintu pelindung sesuai prosedur mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Crash adalah tabrakan tak disengaja antara komponen mesin, perkakas, atau benda kerja; serpihan mental adalah fragmen material yang terlepas saat pemesinan; energi kinetik dinyatakan dalam joule (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi kinetik: E = 1/2 mv². Langkah 1: ubah massa m ke kilogram dan kecepatan v ke meter per sekon. Langkah 2: hitung E dalam joule dan jangan gunakan hasilnya sebagai pengganti penilaian risiko mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagian bergerak bermassa 2 kg melaju 1,5 m/s memiliki E = 1/2 × 2 × 1,5² = 2,25 J. Latihan: hitung energi untuk 1 kg pada 2 m/s. (Jawaban: 2 J.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pencegahan dan pengenalan bahaya crash, bukan pemrograman lintasan rinci yang termasuk Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.A mengenali bahaya yang mendasari tindakan henti pada 13.B dan pemeriksaan penjepitan pada 13.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simulasi grafis yang tampak bebas tabrakan menjamin mesin fisik bebas crash tanpa memeriksa offset dan pemasangan benda kerja.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi tombol Emergency Stop dan interlock pintu mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peran Emergency Stop untuk menghentikan kondisi darurat dan interlock untuk mencegah operasi berbahaya saat pintu pelindung terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Operator dapat menjelaskan perbedaan fungsi Emergency Stop dan interlock serta menunjukkan letak keduanya pada mesin yang digunakan.</p>
  <h4>Poin bahasan</h4><p>Emergency Stop digunakan saat muncul keadaan darurat dan bukan pengganti prosedur penghentian normal; responsnya bergantung pada rancangan mesin. Interlock pintu dirancang untuk mencegah atau menghentikan gerak berbahaya ketika pelindung dibuka, sehingga tidak boleh dijembatani atau dinonaktifkan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Emergency Stop adalah kendali penghentian darurat; interlock adalah perangkat pengaman yang menghubungkan kondisi pelindung dengan izin operasi; waktu dinyatakan dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak henti ideal pada perlambatan tetap: d = vt + v²/(2a). Langkah 1: gunakan kecepatan v dalam m/s, waktu respons t dalam s, dan perlambatan a dalam m/s². Langkah 2: hitung d dalam meter sebagai ilustrasi fisika, bukan jarak henti tersertifikasi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan v = 0,5 m/s, t = 0,2 s, dan a = 1 m/s², d = 0,5 × 0,2 + 0,5²/(2 × 1) = 0,225 m. Latihan: hitung d untuk v = 0,4 m/s, t = 0,1 s, a = 0,8 m/s². (Jawaban: 0,14 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas fungsi pengaman mesin, bukan rangkaian atau modifikasi interlock yang harus ditangani teknisi berwenang.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.B menindaklanjuti pengenalan crash pada 13.A dan mendahului pengamanan benda kerja pada 13.C.</p>
  <h4>Kesalahan umum</h4><p>Menekan Emergency Stop untuk penghentian rutin lalu menganggapnya setara dengan prosedur berhenti normal yang ditentukan pabrikan.</p>
  </details>
  <details>
  <summary><h3>C. Pengamanan penjepitan benda kerja (ragum/chuck) yang kuat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan benda kerja, ragum atau chuck, dan penjepitan sebelum spindel dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Operator dapat menyelesaikan daftar periksa penjepitan yang mencakup kontak, kekencangan sesuai petunjuk, dan pelepasan kunci chuck sebelum operasi.</p>
  <h4>Poin bahasan</h4><p>Benda kerja yang tidak duduk rata atau terjepit tidak memadai dapat bergeser atau terlempar saat pemotongan. Gunakan ragum atau chuck sesuai kapasitas dan petunjuk pabrikan, pastikan benda kerja tertopang, dan keluarkan kunci chuck sebelum mesin dijalankan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Ragum adalah alat penjepit benda kerja; chuck adalah cekam pemutar; gaya jepit dinyatakan dalam newton (N) dan jumlah titik jepit dihitung dalam satuan buah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya total ideal: F_total = nF. Langkah 1: tentukan jumlah titik jepit n dan gaya tiap titik F dari spesifikasi alat. Langkah 2: kalikan untuk memperoleh total ideal, tanpa menganggapnya sebagai validasi kecukupan penjepitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua titik jepit masing-masing memiliki gaya spesifikasi 1.000 N, sehingga F_total ideal = 2 × 1.000 = 2.000 N. Latihan: tiga titik masing-masing 800 N. (Jawaban: 2.400 N ideal.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mencakup pemeriksaan penjepitan dasar, bukan perhitungan rekayasa gaya potong atau desain fixture khusus yang terkait Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.C menerapkan pencegahan crash pada 13.A dan menjadi dasar pengurangan risiko serpihan pada 13.D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kunci chuck tetap terpasang karena mengira putaran awal akan melepaskannya dengan aman.</p>
  </details>
  <details>
  <summary><h3>D. APD wajib operator dan bahaya pakaian longgar di dekat spindel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alat pelindung diri yang ditetapkan untuk pekerjaan CNC dan pencegahan tersangkut pada bagian berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Operator dapat memilih APD sesuai penilaian risiko tempat kerja dan mengidentifikasi sedikitnya tiga jenis pakaian atau aksesori yang harus dijauhkan dari spindel.</p>
  <h4>Poin bahasan</h4><p>Kenakan kacamata keselamatan dan APD lain yang diwajibkan penilaian risiko serta aturan lokasi kerja; pelindung wajah dapat diperlukan sebagai pelengkap, bukan pengganti kacamata keselamatan. Ikat rambut panjang dan singkirkan pakaian longgar, perhiasan, serta sarung tangan dari bagian berputar karena dapat tersangkut (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>APD adalah alat pelindung diri; spindel adalah poros pemutar perkakas atau benda kerja; putaran dinyatakan dalam putaran per menit (r/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi putar: f = N/60. Langkah 1: masukkan putaran N dalam r/min. Langkah 2: bagi dengan 60 untuk memperoleh frekuensi f dalam Hz; nilai ini tidak mengukur risiko tersangkut secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Spindel pada 1.200 r/min memiliki f = 1.200/60 = 20 Hz. Latihan: hitung frekuensi pada 900 r/min. (Jawaban: 15 Hz.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas APD dan pakaian operator, bukan pemilihan kecepatan atau strategi pemesinan untuk mesin 5-sumbu dalam Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.D mengikuti pemeriksaan penjepitan pada 13.C dan mendahului pengendalian coolant serta lantai pada 13.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai sarung tangan saat mendekati spindel yang masih dapat berputar karena mengira sarung tangan selalu menambah perlindungan.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan kabut coolant dan kebersihan lantai berminyak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengurangan paparan kabut coolant dan pencegahan terpeleset akibat tumpahan di lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Operator dapat menunjukkan cara melaporkan kabut atau tumpahan, menjaga pelindung mesin tetap berfungsi, dan memastikan area berjalan bebas minyak sebelum bekerja.</p>
  <h4>Poin bahasan</h4><p>Kabut coolant dapat terhirup atau mengenai kulit, sehingga gunakan pelindung mesin dan sistem ventilasi sesuai rancangan serta ikuti prosedur keselamatan bahan yang berlaku. Tangani tumpahan menurut prosedur lokasi kerja, beri tanda atau batasi area bila diperlukan, dan bersihkan lantai sebelum lalu lintas kerja dilanjutkan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Coolant adalah fluida pemotongan atau pendingin; konsentrasi dinyatakan sebagai fraksi atau persen (%); luas tumpahan dinyatakan dalam meter persegi (m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konsentrasi persen: C = (V_konsentrat/V_total) × 100%. Langkah 1: samakan satuan volume, misalnya mililiter (mL). Langkah 2: hitung persen dan bandingkan hanya dengan rentang yang ditetapkan pabrikan coolant.</p>
  <h4>Contoh &amp; latihan</h4><p>Campuran berisi 50 mL konsentrat dalam volume akhir 1.000 mL memiliki C = (50/1.000) × 100% = 5%. Latihan: 30 mL dalam volume akhir 600 mL. (Jawaban: 5%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mencakup kebersihan dan paparan dasar, bukan pemilihan formulasi coolant atau rancangan sistem filtrasi mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 13.E melengkapi perlindungan operator pada 13.D dan menutup rangkaian bahaya fisik yang diperkenalkan pada 13.A.</p>
  <h4>Kesalahan umum</h4><p>Menyeka tumpahan tanpa mengendalikan area sehingga pekerja lain tetap melintasi lantai yang licin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Contoh Program Utuh 1: Kontur Luar dan Lubang Milling</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan gambar, urutan operasi, penulisan program, pemeriksaan lintasan, dan estimasi waktu untuk satu contoh pelat milling dengan asumsi geometri dan kondisi pemesinan yang dinyatakan secara eksplisit.</p>
  <details>
  <summary><h3>A. Membaca gambar kerja pelat 100 × 80 × 15 mm dengan 4 lubang</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan datum dan koordinat dari gambar contoh: pelat 100 × 80 × 15 mm, sudut luar R10 mm, serta empat lubang Ø8 mm pada X = ±30 mm dan Y = ±20 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun daftar ukuran utama dan koordinat pusat keempat lubang relatif terhadap datum tengah pelat tanpa mencampur ukuran nominal dengan toleransi.</p>
  <h4>Poin bahasan</h4><p>Dengan titik nol XY di pusat muka atas, batas pelat berada pada X = ±50 mm dan Y = ±40 mm, sedangkan Z0 berada pada muka atas sebelum facing. Koordinat lubang contoh adalah (−30,−20), (30,−20), (30,20), dan (−30,20) mm; ukuran contoh ini bukan pengganti gambar kerja bertoleransi (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Datum adalah acuan pengukuran; X dan Y menyatakan posisi bidang dalam mm, Z menyatakan posisi tegak lurus bidang dalam mm, Ø adalah diameter, dan R adalah jari-jari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas persegi panjang: Xmaks = L/2 = 100/2 = 50 mm dan Ymaks = W/2 = 80/2 = 40 mm. Langkah 1: tetapkan titik nol pada pusat pelat; langkah 2: hitung koordinat fitur dari jarak pusat yang tercantum pada gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pusat lubang kanan atas berjarak 30 mm ke kanan dan 20 mm ke atas dari datum tengah. Jawaban: X = 30 mm, Y = 20 mm; latihan: tentukan koordinat lubang kiri bawah. (Jawaban: X = −30 mm, Y = −20 mm)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menetapkan geometri contoh 2D dan datum, bukan pemodelan parametrik atau strategi CAM yang dibahas dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi masukan bagi urutan operasi pada 14.B dan memakai asumsi geometri yang diperiksa lintasannya pada 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koordinat lubang diukur dari sudut pelat padahal datum contoh berada di pusat muka atas menghasilkan posisi lubang bergeser.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan urutan operasi: facing, kontur luar, center, drill</h3></summary>
  <p><strong>Catatan:</strong> Susun urutan kerja contoh sebagai facing, pemotongan kontur luar, pembuatan titik pusat lubang, lalu pengeboran empat lubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan alasan urutan operasi dan mengidentifikasi operasi yang menetapkan muka acuan serta operasi yang menghasilkan lubang akhir.</p>
  <h4>Poin bahasan</h4><p>Facing lebih dahulu menghasilkan muka Z acuan, lalu kontur luar dipotong dengan benda kerja tetap terjepit agar kestabilan penjepitan terjaga. Center drill membuat titik awal bor pada tiap koordinat lubang, kemudian drill Ø8 mm menghasilkan lubang sesuai ukuran contoh; pemilihan pahat dan parameter tetap harus disesuaikan dengan bahan serta mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Facing adalah pemesinan muka; kontur luar adalah lintasan keliling profil; center drill membuat titik awal bor; drill adalah pahat bor; urutan operasi berarti susunan proses pemesinan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah lubang N = 4; jumlah titik center = N dan jumlah titik bor = N. Langkah 1: kerjakan permukaan dan profil saat penjepitan masih kaku; langkah 2: gunakan koordinat yang sama untuk center drill dan drill.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pelat memiliki empat lubang pada koordinat yang telah ditetapkan. Jawaban: setelah facing dan kontur, lakukan empat titik center lalu empat pengeboran; latihan: berapa titik center diperlukan untuk enam lubang? (Jawaban: 6 titik)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas urutan operasi milling dasar saja, bukan pemrograman lintasan multiasumbu pada Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti penetapan geometri pada 14.A dan menyediakan susunan operasi untuk header serta pergantian pahat pada 14.C.</p>
  <h4>Kesalahan umum</h4><p>Mengebor sebelum memastikan datum Z setelah facing dapat membuat kedalaman lubang tidak sesuai muka akhir.</p>
  </details>
  <details>
  <summary><h3>C. Penulisan header aman dan pergantian pahat T01-T03</h3></summary>
  <p><strong>Catatan:</strong> Tulis kerangka program dengan satuan dan bidang kerja yang dinyatakan, kondisi gerak awal yang aman, serta pergantian pahat untuk tiga operasi pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali fungsi kode keselamatan dasar dan menyusun pemetaan T01 untuk facing, T02 untuk kontur, serta T03 untuk center drill dan drill hanya jika konfigurasi mesin mendukungnya.</p>
  <h4>Poin bahasan</h4><p>Header contoh dapat memuat G21 untuk satuan mm, G17 untuk bidang XY, G90 untuk pemrograman absolut, dan G54 untuk sistem koordinat kerja yang telah disetel. T01-T03 adalah nomor pahat yang pemanggilan dan kompensasinya bergantung pada kontrol, sehingga urutan aman, pemeriksaan offset, dan prosedur pergantian pahat harus mengikuti manual mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>G21 menyatakan satuan metrik, G17 bidang XY, G90 pemrograman absolut, G54 sistem koordinat kerja, T adalah nomor pahat, H adalah offset panjang pahat, dan M-code menjalankan fungsi mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan contoh: T01 = facing, T02 = kontur, T03 = center drill atau drill dengan perubahan pahat sesuai prosedur. Langkah 1: verifikasi offset panjang dan radius tiap pahat; langkah 2: lakukan pergantian pahat pada posisi aman sesuai manual kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: tiga pahat dipetakan berurutan T01, T02, T03. Jawaban: panggil T01 untuk facing, T02 untuk kontur, dan T03 untuk operasi lubang setelah memastikan offset; latihan: pahat kontur memakai nomor berapa? (Jawaban: T02)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memberi kerangka keselamatan dan pemanggilan pahat, bukan program siap jalan untuk kontrol tertentu atau prosedur keselamatan lengkap mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan urutan 14.B dan menyiapkan kode gerak yang diperiksa secara geometris pada 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemanggilan T otomatis mengaktifkan offset panjang pada semua kontrol dapat menyebabkan posisi Z salah.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi koordinat G01/G02/G03 terhadap radius sudut</h3></summary>
  <p><strong>Catatan:</strong> Periksa lintasan kontur beradius 10 mm pada pelat contoh dengan membedakan gerak lurus G01 dan gerak busur G02 atau G03.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung titik singgung kontur dan memeriksa bahwa pusat busur serta arah gerak konsisten dengan radius sudut yang diminta.</p>
  <h4>Poin bahasan</h4><p>Untuk sudut luar R10 mm pada batas X = ±50 mm dan Y = ±40 mm, titik singgung berada 10 mm dari pertemuan garis tepi, misalnya sudut kanan atas memiliki titik singgung (40,40) dan (50,30) mm. G01 memerintahkan interpolasi lurus, sedangkan G02 dan G03 memerintahkan busur searah dan berlawanan arah jarum jam pada bidang terpilih; makna arah perlu dibaca dari orientasi bidang dan kontrol (Smid, 2007, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>G01 adalah interpolasi linear; G02 adalah interpolasi busur searah jarum jam; G03 adalah interpolasi busur berlawanan arah jarum jam; I dan J menyatakan komponen pusat busur dari titik awal pada bidang XY, dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Radius busur: R = √[(Xakhir − Xpusat)² + (Yakhir − Ypusat)²]. Langkah 1: hitung pusat dan titik awal/akhir busur dari geometri; langkah 2: pastikan jarak dari pusat ke kedua titik sama dengan 10 mm dan pilih G02/G03 sesuai arah lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus sudut kanan atas memakai pusat busur (40,30), titik awal (40,40), dan titik akhir (50,30) mm. Jawaban: kedua jarak ke pusat adalah 10 mm; busur dari titik awal ke titik akhir bergerak searah jarum jam, sehingga G02 sesuai pada pandangan +Z; latihan: berapa radius bila selisih koordinat ke pusat adalah 6 dan 8 mm? (Jawaban: 10 mm)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memeriksa geometri kontur 2D dan tidak mencakup kompensasi dinamis atau lintasan simultan Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan koordinat dari 14.A dan kode dasar dari 14.C, lalu hasil verifikasinya menjadi masukan estimasi pada 14.E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik akhir busur yang tidak berjarak sama dari pusat awal dapat memicu alarm radius atau menghasilkan lintasan yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi waktu siklus total per benda kerja</h3></summary>
  <p><strong>Catatan:</strong> Hitung perkiraan waktu siklus dengan menjumlahkan waktu pemotongan, gerak pendekatan, pergantian pahat, dan waktu tetap lain yang dinyatakan dalam asumsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi awal dalam menit per benda kerja dan membedakan waktu lintasan potong dari waktu tambahan proses.</p>
  <h4>Poin bahasan</h4><p>Untuk gerak pemotongan dengan panjang lintasan L dalam mm dan laju pemakanan F dalam mm/menit, waktu ideal adalah L/F menit. Estimasi siklus harus menambahkan gerak nonpotong, pergantian pahat, dan waktu tetap; angka estimasi bukan jaminan waktu produksi aktual (Groover, 2020, Ch. 21).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah panjang lintasan dalam mm, F adalah laju pemakanan dalam mm/menit, t adalah waktu dalam menit, dan waktu siklus adalah waktu total satu benda kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>tpotong = L/F dan tsiklus = Σtpotong + tnonpotong + tpenggantian + ttetap. Langkah 1: jumlahkan panjang lintasan tiap operasi dan bagi dengan laju pemakanan masing-masing; langkah 2: tambahkan waktu nonpotong, pergantian pahat, dan waktu tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus estimasi: facing 600 mm pada 600 mm/menit, kontur 300 mm pada 300 mm/menit, center 40 mm pada 100 mm/menit, dan drill total 60 mm pada 120 mm/menit; waktu tambahan 1,5 menit. Jawaban: 1 + 1 + 0,4 + 0,5 + 1,5 = 4,4 menit per benda kerja; latihan: jika waktu tambahan naik 0,2 menit, berapa totalnya? (Jawaban: 4,6 menit)</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini memakai panjang lintasan dan laju pemakanan ideal, bukan simulasi CAM atau optimasi proses dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian dengan memakai operasi 14.B, pemanggilan pahat 14.C, dan lintasan terverifikasi 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung waktu hanya dari panjang pemotongan tanpa memasukkan pergantian pahat dan gerak pendekatan akan merendahkan estimasi siklus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Contoh Program Utuh 2: Poros Bertingkat Bubut CNC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan gambar, pemrograman, jarak aman, dan pemeriksaan poros bertingkat pada mesin bubut CNC dengan asumsi kendali dan konfigurasi pahat dinyatakan sebelum program dijalankan.</p>
  <details>
  <summary><h3>A. Membaca gambar poros diameter 40 mm dengan 2 tingkat</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan bentuk acuan berupa bahan awal Ø40 mm dengan dua tingkat jadi, Ø30 mm sepanjang 30 mm dan Ø24 mm sepanjang 20 mm, serta chamfer 1 mm × 45° pada tepi ujung kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah ukuran pada gambar acuan menjadi daftar koordinat X dalam diameter dan Z dalam milimeter untuk setiap bahu dan ujung poros.</p>
  <h4>Poin bahasan</h4><p>Pada pemrograman bubut dengan mode diameter, nilai X menyatakan diameter, sedangkan Z menyatakan posisi sepanjang sumbu spindel. Panjang tingkat harus dibaca dari datum yang sama dan chamfer perlu dicatat sebagai geometri tersendiri sebelum koordinat profil dibuat (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Ø = diameter, satuan mm; Z = koordinat aksial, satuan mm; bahu = perubahan diameter bertingkat; chamfer = pemotongan tepi miring, dinyatakan dengan ukuran dan sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koordinat ujung tingkat: Z_ujung = Z_awal - L. Langkah 1: catat diameter dan panjang tiap tingkat dari gambar. Langkah 2: susun titik profil berurutan dalam pasangan (X,Z), dengan X berupa diameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: ujung depan tingkat Ø30 ditetapkan Z0 dan panjangnya 30 mm; tingkat berikutnya Ø24 sepanjang 20 mm. Jawaban: bahu pertama (X30,Z-30), ujung poros (X24,Z-50). Latihan: berapa Z ujung jika panjang total menjadi 55 mm? (Jawaban: Z-55 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan geometri gambar dan tidak membahas pemodelan parametrik, yang menjadi cakupan Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar penetapan datum pada subbab B dan koordinat lintasan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencatat X sebagai jari-jari pada kendali yang memakai mode diameter menghasilkan ukuran poros dua kali lebih kecil dari yang dimaksud.</p>
  </details>
  <details>
  <summary><h3>B. Penetapan titik nol Z0 di muka depan benda kerja</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan Z0 pada muka depan bahan kerja setelah facing, dengan arah Z negatif menuju cekam, dan gunakan datum itu secara konsisten untuk seluruh koordinat profil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan koordinat Z untuk bahu dan ujung poros dari datum muka depan tanpa mencampur datum benda kerja dengan datum mesin.</p>
  <h4>Poin bahasan</h4><p>Sebelum memanggil program, operator perlu menyetel offset kerja sesuai prosedur kendali mesin dan memastikan pahat yang dipakai memiliki offset geometri serta keausan yang benar. Facing membentuk muka acuan, tetapi penyentuhan pahat dan penetapan offset tetap harus mengikuti prosedur khusus mesin dan kendali (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Z0 = koordinat nol benda kerja pada muka depan, satuan mm; offset kerja = pergeseran datum program terhadap datum mesin, satuan mm; muka depan = permukaan ujung benda kerja yang menghadap pahat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Z_titik = -L dari muka depan untuk arah Z negatif. Langkah 1: lakukan facing dan tetapkan muka tersebut sebagai Z0. Langkah 2: ukur jarak aksial tiap fitur dari muka dan masukkan nilainya sebagai koordinat Z negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: bahu pertama berjarak 30 mm dari muka dan ujung tingkat kedua berjarak total 50 mm. Jawaban: koordinatnya Z-30 mm dan Z-50 mm. Latihan: fitur berjarak 42 mm dari muka memiliki koordinat berapa? (Jawaban: Z-42 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas datum benda kerja untuk bubut dua sumbu dan tidak mencakup penentuan transformasi koordinat mesin lima sumbu pada Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab B menggunakan ukuran pada subbab A dan menyediakan datum untuk urutan program pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Z0 berada di bahu, padahal offset ditetapkan pada muka depan, menggeser semua koordinat aksial sebesar panjang tingkat.</p>
  </details>
  <details>
  <summary><h3>C. Urutan facing, roughing G71, finishing G70, dan chamfer</h3></summary>
  <p><strong>Catatan:</strong> Susun urutan operasi menjadi facing, pembubutan kasar G71, finishing G70, lalu pembentukan chamfer, dengan kontur dan sintaks disesuaikan dengan kendali mesin yang digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan blok program yang menempatkan facing sebelum pemotongan profil kasar dan finishing serta memeriksa titik kontur sebelum simulasi.</p>
  <h4>Poin bahasan</h4><p>G71 lazim digunakan untuk siklus pembubutan kasar dan G70 untuk siklus finishing pada kendali yang mendukung siklus tersebut, tetapi format blok dan arti alamat dapat berbeda antarprodusen. Kontur yang dipanggil harus tersusun sesuai aturan kendali, dan chamfer perlu dimasukkan sebagai lintasan eksplisit atau fungsi yang memang didukung (Smid, 2007, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>G71 = siklus pembubutan kasar pada kendali yang mendukungnya; G70 = siklus finishing; chamfer 1 × 45° = sisi miring 1 mm pada sudut 45°; N = nomor blok program.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk chamfer 45° dengan ukuran aksial a, perubahan radialnya juga a dan perubahan diameter adalah 2a. Langkah 1: tulis blok facing dan kontur profil sesuai sintaks kendali. Langkah 2: simulasikan G71, G70, dan gerak chamfer sebelum menjalankan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: chamfer 1 mm × 45° pada ujung Ø24. Jawaban: perubahan radial 1 mm, perubahan diameter 2 mm, sehingga titik peralihan pada mode diameter adalah Ø26 dan Z bergeser 1 mm dari ujung sesuai arah kontur. Latihan: untuk chamfer 0,5 mm × 45°, berapa perubahan diameter? (Jawaban: 1 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi contoh pada siklus bubut dua sumbu dan tidak membahas strategi lintasan pemesinan umum dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab C memakai koordinat dari subbab A dan datum subbab B, lalu menyediakan lintasan yang harus diamankan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyalin format G71 dari kendali lain tanpa memeriksa jumlah blok P dan Q atau format alamat dapat membuat siklus membaca kontur yang keliru.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan jarak aman saat retract ganti pahat</h3></summary>
  <p><strong>Catatan:</strong> Tentukan posisi retract dan posisi aman untuk pergantian pahat dengan memperhitungkan diameter maksimum, arah gerak, panjang pahat, dan ruang bebas terhadap cekam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak radial dan aksial dari benda kerja ke titik aman yang dipilih serta memeriksa potensi tabrakan sebelum pergantian pahat.</p>
  <h4>Poin bahasan</h4><p>Jarak aman bukan satu nilai universal karena bergantung pada bentuk benda, rahang cekam, panjang pahat, dan konfigurasi mesin. Lintasan retract harus menjauh dari benda dan area cekam, lalu diverifikasi melalui simulasi serta pemeriksaan kondisi aktual mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>X_clear = koordinat diameter pada posisi aman, mm; Z_clear = koordinat aksial aman, mm; c_r = ruang bebas radial, mm; c_z = ruang bebas aksial, mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mode diameter, c_r = (X_clear - D_maks)/2 dan c_z = Z_clear - Z_muka untuk posisi di depan muka. Langkah 1: pilih ruang bebas radial dan aksial berdasarkan inspeksi setup. Langkah 2: hitung X_clear dan Z_clear, lalu verifikasi lintasan retract tidak memotong benda atau cekam.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: diameter maksimum 40 mm, muka berada di Z0, dan titik aman dipilih dengan ruang bebas radial 2 mm serta aksial 5 mm di depan muka. Jawaban: X_clear = 40 + 2(2) = 44 mm dan Z_clear = +5 mm. Latihan: jika ruang radial 3 mm, berapa X_clear? (Jawaban: 46 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menghitung ruang bebas geometris untuk setup bubut yang diperiksa operator dan tidak menggantikan prosedur keselamatan mesin atau simulasi kendali.</p>
  <h4>Keterkaitan</h4><p>Subbab D mengamankan lintasan dari subbab C dan menyiapkan benda untuk pemeriksaan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan 2 mm langsung ke nilai X pada mode diameter hanya memberi ruang radial 1 mm, bukan 2 mm.</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi dimensi diameter akhir dan kekasaran permukaan</h3></summary>
  <p><strong>Catatan:</strong> Periksa diameter tiap tingkat, panjang aksial, chamfer, dan kekasaran permukaan terhadap ukuran nominal serta toleransi yang tercantum pada gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan hasil ukur dengan toleransi gambar dan menyatakan lulus atau tidak lulus untuk setiap fitur yang diperiksa.</p>
  <h4>Poin bahasan</h4><p>Diameter poros diperiksa dengan mikrometer luar yang sesuai rentang ukur, sedangkan panjang aksial dapat diperiksa dengan alat ukur yang sesuai ketelitian gambar. Kekasaran permukaan dinyatakan sebagai parameter seperti Ra dalam mikrometer dan harus dibandingkan dengan persyaratan gambar menggunakan metode ukur yang sesuai (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>D_m = diameter terukur, mm; D_n = diameter nominal, mm; e = galat ukuran, mm; Ra = kekasaran rata-rata aritmetis, µm; toleransi = batas penyimpangan ukuran yang diizinkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>e = D_m - D_n; syarat ukuran lulus ialah batas bawah ≤ D_m ≤ batas atas. Langkah 1: ukur diameter, panjang, dan chamfer pada lokasi yang ditentukan. Langkah 2: bandingkan setiap hasil dengan toleransi dan batas Ra pada gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: diameter nominal Ø30 dengan toleransi ±0,05 mm, hasil ukur 30,03 mm, dan persyaratan Ra maksimum 3,2 µm dengan hasil ukur 2,8 µm. Jawaban: rentang diameter 29,95 sampai 30,05 mm, galat +0,03 mm, sehingga diameter dan Ra lulus. Latihan: apakah Ø30,06 mm lulus toleransi tersebut? (Jawaban: tidak, karena melebihi batas atas 30,05 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemeriksaan hasil poros dan tidak mencakup metrologi bentuk bebas atau inspeksi model multi-sumbu pada Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab E memverifikasi hasil lintasan pada subbab C setelah jarak aman dan pergantian pahat diperiksa pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan benda lulus hanya dari diameter tanpa memeriksa toleransi panjang, chamfer, dan kekasaran yang diminta gambar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Troubleshooting Alarm dan Kesalahan Umum CNC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas diagnosis alarm dan kesalahan pemrograman CNC yang umum, dengan penekanan pada verifikasi kondisi mesin dan pemulihan sesuai prosedur pabrikan, bukan penggantian komponen atau perubahan parameter keselamatan.</p>
  <details>
  <summary><h3>A. Alarm over-travel sumbu dan prosedur pengembalian aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada identifikasi batas sumbu yang terlampaui dan pemindahan sumbu menjauhi batas setelah alarm dipastikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung arah dan jarak perpindahan menuju posisi aman dari koordinat mesin yang ditampilkan.</p>
  <h4>Poin bahasan</h4><p>Alarm over-travel terjadi ketika posisi sumbu melewati batas perjalanan yang diizinkan, dan arah pemulihan harus menjauhi batas tersebut sesuai manual kontrol. Sebelum gerak jog, pastikan mode, sumbu, arah, dan jarak perpindahan serta jangan menonaktifkan interlock tanpa instruksi pabrikan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>X_m ialah posisi mesin sumbu X dalam mm; X_aman ialah posisi di dalam batas perjalanan dalam mm; ΔX ialah perpindahan bertanda dalam mm; tanda positif atau negatif mengikuti arah sumbu mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔX = X_aman − X_m. Langkah 1: baca X_m dan pilih X_aman yang berada di dalam batas dengan margin aman. Langkah 2: hitung ΔX, lalu lakukan jog menjauhi batas sesuai manual mesin dan verifikasi posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Posisi mesin X_m = 502 mm dan batas positif = 500 mm; pilih X_aman = 495 mm, sehingga ΔX = 495 − 502 = −7 mm, artinya jog 7 mm ke arah negatif setelah prosedur kontrol mengizinkan pemulihan. Latihan: jika X_m = 301 mm, batas positif = 300 mm, dan X_aman = 294 mm, hitung ΔX (Jawaban: −7 mm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada pemulihan alarm sumbu mesin tiga sumbu, bukan penyetelan batas lunak atau konfigurasi kinematika Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka Bab 16 setelah pembahasan operasi dasar pada Bab 15 dan mendahului pemeriksaan kesalahan pemanggilan kompensasi pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menekan reset lalu menjalankan program kembali tanpa lebih dahulu memastikan posisi sumbu sudah menjauhi batas dapat memicu alarm berulang atau gerak yang tidak diinginkan.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan lupa memanggil G43 H01 atau lupa G80</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan pemanggilan kompensasi panjang pahat dan pembatalan siklus tetap sebelum gerak berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi blok program yang perlu diperiksa untuk mengaktifkan kompensasi panjang pahat atau membatalkan siklus tetap.</p>
  <h4>Poin bahasan</h4><p>G43 mengaktifkan kompensasi panjang pahat positif dengan nomor offset yang dipilih melalui alamat H, sehingga H01 hanya benar bila offset pahat yang sesuai memang tersimpan pada tabel. G80 membatalkan siklus tetap yang sedang aktif; verifikasi posisi Z aman dan mode kontrol sebelum melanjutkan program (Smid, 2007, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>G43 ialah perintah kompensasi panjang pahat positif; H01 memilih register offset nomor 1; G80 membatalkan siklus tetap; Z ialah koordinat sumbu vertikal dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Z_perintah = Z_program + L_H, dengan L_H panjang offset terpilih dalam mm menurut konvensi kontrol. Langkah 1: cocokkan nomor H dengan tabel offset dan pastikan G43 aktif sebelum pemakanan. Langkah 2: setelah siklus tetap selesai, keluarkan G80 dan verifikasi gerak Z berikutnya tidak meneruskan siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Z_program = −20,00 mm dan offset H01 = 120,00 mm, maka Z_perintah = −20,00 + 120,00 = 100,00 mm pada konvensi penjumlahan ini; tanpa G43, kompensasi panjang tidak diterapkan oleh blok tersebut. Latihan: untuk Z_program = −10,00 mm dan L_H = 100,00 mm, hitung Z_perintah (Jawaban: 90,00 mm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada pemanggilan offset dan pembatalan siklus dalam program 3-sumbu, bukan pembuatan jalur CAD/CAM yang dibahas dalam Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pemeriksaan alarm sumbu pada subbab A dan mendahului diagnosis arah kompensasi radius pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap H01 selalu cocok untuk pahat aktif dapat menerapkan panjang offset pahat lain dan menyebabkan posisi ujung pahat keliru.</p>
  </details>
  <details>
  <summary><h3>C. Dampak salah arah kompensasi G41 vs G42 pada ukuran luar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan arah gerak kontur, sisi kompensasi radius, dan perubahan ukuran kontur luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan apakah G41 atau G42 menambah atau mengurangi diameter kontur luar pada gerak melingkar berlawanan arah jarum jam.</p>
  <h4>Poin bahasan</h4><p>G41 menempatkan pusat pahat di kiri arah gerak terprogram, sedangkan G42 menempatkannya di kanan; dampaknya bergantung pada arah lintasan dan geometri. Pada kontur luar berbentuk lingkaran yang diprogram berlawanan arah jarum jam, G41 menggeser pusat pahat ke sisi dalam dan G42 ke sisi luar (Smid, 2007, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>G41 ialah kompensasi radius kiri; G42 ialah kompensasi radius kanan; D ialah diameter lintasan terprogram dalam mm; r ialah radius pahat dalam mm; D_hasil ialah diameter hasil pemesinan dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk lingkaran luar berlawanan arah jarum jam: D_hasil = D − 2r dengan G41, dan D_hasil = D + 2r dengan G42. Langkah 1: tentukan arah lintasan dan sisi kontur yang harus dipotong. Langkah 2: pilih kompensasi sesuai sisi material dan ukur diameter hasil sebelum koreksi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 50,00 mm dan r = 3,00 mm, G41 menghasilkan diameter teoritis 50,00 − 6,00 = 44,00 mm, sedangkan G42 menghasilkan 50,00 + 6,00 = 56,00 mm. Latihan: untuk D = 40,00 mm dan r = 2,00 mm, hitung diameter dengan G42 (Jawaban: 44,00 mm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada kontur lingkaran luar 2D dengan kompensasi radius, bukan strategi lintasan multi-sumbu Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti kesalahan pemanggilan offset pada subbab B dan mendahului diagnosis siklus pengeboran G83 pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memilih G41 atau G42 hanya berdasarkan arah putaran spindle, bukan arah gerak lintasan, dapat menggeser pahat ke sisi yang salah.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan patah pahat akibat pecking tidak cukup di G83</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kecukupan kedalaman peck dan evakuasi geram dalam siklus pengeboran G83.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah peck dan mengenali perlunya uji pemotongan serta penyesuaian siklus berdasarkan material dan pahat.</p>
  <h4>Poin bahasan</h4><p>G83 melakukan pengeboran bertahap dengan penarikan untuk membantu memutus dan mengeluarkan geram, tetapi rincian gerak bergantung pada kontrol dan format siklusnya. Peck yang terlalu dalam atau penarikan yang tidak memadai dapat menumpuk geram, menaikkan beban, dan meningkatkan risiko patah pahat (Groover, 2020, Ch. 24).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_d ialah kedalaman akhir dalam mm; Q ialah kedalaman peck dalam mm per langkah; N ialah jumlah langkah peck; R ialah bidang awal siklus dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>N = ceil(|Z_d − R| / Q). Langkah 1: tentukan kedalaman, material, pahat, dan rekomendasi pemotongan yang sesuai. Langkah 2: hitung N, lalu uji siklus secara aman dan amati evakuasi geram serta beban sebelum produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 2 mm, Z_d = −22 mm, dan Q = 4 mm, kedalaman total 24 mm sehingga N = ceil(24/4) = 6 peck. Latihan: untuk kedalaman total 21 mm dan Q = 5 mm, hitung jumlah peck (Jawaban: 5 peck).</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada prinsip G83 untuk pengeboran 3-sumbu, bukan pemilihan strategi pengeboran dalam sistem CAD/CAM Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti kompensasi radius pada subbab C dan mendahului diagnosis ketidakbulatan lubang pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai Q besar tanpa memeriksa batas pahat dan kemampuan pembuangan geram dapat membuat geram macet dan membebani pahat berlebihan.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis ketidakbulatan lubang akibat backlash atau aus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemisahan indikasi backlash sumbu dari keausan pahat atau runout saat lubang tidak bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengukur perpindahan balik sumbu dan membandingkannya dengan toleransi proses sebelum menetapkan penyebab ketidakbulatan.</p>
  <h4>Poin bahasan</h4><p>Backlash dapat menimbulkan jeda gerak saat arah sumbu berbalik, sedangkan keausan atau runout pahat dapat memperbesar atau mengubah bentuk lubang tanpa jeda posisi yang sama. Ukur perpindahan balik dengan indikator dan periksa kondisi pahat serta penjepitan sebelum menyimpulkan sumber kesalahan (Kalpakjian &amp; Schmid, 2023, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>b ialah perpindahan balik terukur dalam mm; δ ialah perpindahan indikator saat arah gerak dibalik dalam mm; e ialah selisih pengukuran pada perubahan arah dalam mm; runout ialah penyimpangan putaran pahat dari sumbu dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>b = |δ| dan e = D_maks − D_min, dengan D dalam mm. Langkah 1: pasang indikator pada sumbu, gerakkan sedikit ke satu arah lalu balik arah dan catat gerak sebelum indikator merespons. Langkah 2: ukur diameter lubang pada beberapa arah dan bandingkan b, e, toleransi, runout, serta kondisi pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Indikator menunjukkan perpindahan balik δ = 0,04 mm, sehingga b = 0,04 mm; dua pengukuran diameter 10,06 mm dan 10,00 mm memberi e = 0,06 mm. Latihan: jika δ = 0,02 mm, tentukan b (Jawaban: 0,02 mm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada diagnosis pengukuran lubang dan backlash mesin 3-sumbu, bukan kalibrasi kinematika mesin Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 16 setelah pencegahan patah pahat pada subbab D dan menjadi dasar pemeriksaan sebelum kembali ke praktik pemesinan berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan backlash sebagai satu-satunya penyebab dari ketidakbulatan tanpa memeriksa runout, keausan pahat, dan cara pengukuran dapat menghasilkan koreksi yang keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Kode G, Kode M, dan Rumus Cepat CNC</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kode, rumus, dan langkah pemeriksaan untuk referensi operator, bukan menggantikan manual mesin, tabel perkakas, atau prosedur keselamatan pabrikan.</p>
  <details>
  <summary><h3>A. Tabel referensi cepat G-code modal dan non-modal utama</h3></summary>
  <p><strong>Catatan:</strong> Tabel membedakan kode yang tetap aktif sampai dibatalkan dari kode yang hanya berlaku pada blok pemrograman saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan sedikitnya delapan kode umum sebagai modal atau non-modal dan mengenali kelompok fungsinya.</p>
  <h4>Poin bahasan</h4><p>G00, G01, G02, G03, G17, G21, G40, G49, G54, G90, dan G94 umumnya modal pada kontrol Fanuc, tetapi ketersediaan serta perilakunya harus diverifikasi di manual mesin. G04, G28, G53, dan G92 lazim diperlakukan sebagai non-modal atau berkaitan dengan satu blok, dengan rincian yang bergantung pada kontrol dan format program (Smid, 2007, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Modal berarti status perintah berlanjut ke blok berikutnya sampai diganti atau dibatalkan; non-modal berarti perintah tidak menetapkan status gerak berlanjut. G adalah alamat preparatory function; satuan panjang lazimnya mm dan koordinat dinyatakan dalam sistem kerja yang aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus numerik; format blok umum: N... G... X... Y... Z... F... . Langkah 1: identifikasi kelompok fungsi dan status modal setiap G-code. Langkah 2: periksa kode pembatal, bidang kerja, satuan, serta sistem koordinat pada manual kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada urutan G21 G90 G00 X20. Y10. lalu G01 Z-2. F100, G21 menetapkan satuan metrik dan G90 koordinat absolut, sedangkan G00 serta G01 masing-masing menetapkan gerak cepat dan gerak pemakanan; F100 berarti 100 mm/menit bila mode pemakanan per menit aktif. Latihan: pada G17 G91 G01 X5. F60, apa arti G91 dan berapa perpindahan X? (Jawaban: inkremental; +5 mm.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup kode dasar untuk referensi milling dan turning, bukan pemrograman lintasan kompleks CAD/CAM yang menjadi cakupan Buku 79 CAD/CAM.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka rangkaian; subbab berikutnya adalah B tentang M-code.</p>
  <h4>Kesalahan umum</h4><p>Menganggap G90 atau G91 selalu berlaku tanpa memeriksa mode yang tersisa dari blok sebelumnya dapat mengubah posisi tujuan secara tak terduga.</p>
  </details>
  <details>
  <summary><h3>B. Tabel M-code standar Fanuc/ISO untuk milling dan turning</h3></summary>
  <p><strong>Catatan:</strong> Tabel merangkum fungsi M-code yang sering dijumpai sekaligus menandai bahwa penetapan kode tambahan dapat berbeda ant mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencocokkan M00, M01, M03, M04, M05, M06, M08, M09, dan M30 dengan fungsi umumnya serta menyebutkan perlunya verifikasi manual.</p>
  <h4>Poin bahasan</h4><p>M00 menghentikan program, M01 menghentikan program bila opsi stop opsional aktif, M03 dan M04 memutar spindel searah dan berlawanan arah jarum jam, sedangkan M05 menghentikannya. M06 lazim digunakan untuk pergantian alat pada milling, M08 dan M09 untuk coolant hidup dan mati, serta M30 untuk akhir program dan reset; fungsi spesifik tetap mengikuti implementasi pabrikan (Smid, 2007, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah alamat miscellaneous function; M-code memicu fungsi mesin, bukan besaran fisik bersatuan SI. CW berarti searah jarum jam dan CCW berarti berlawanan arah jarum jam, dilihat menurut konvensi orientasi mesin dan spindle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus numerik; pasangan kendali umum ialah M03/M04 untuk arah spindle, M05 untuk berhenti, dan M08/M09 untuk coolant. Langkah 1: cocokkan kode dengan fungsi yang tertera pada manual mesin. Langkah 2: uji urutan di mode aman sesuai prosedur mesin dan pastikan interlock serta opsi aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada blok M03 S1200, perintah meminta spindle berputar CW pada 1200 r/min jika rentang dan pengaturan mesin mengizinkan; M05 kemudian meminta spindle berhenti. Latihan: apa yang diminta oleh M08 lalu M09? (Jawaban: coolant hidup lalu mati.)</p>
  <h4>Batas Cakupan</h4><p>Tabel memuat fungsi umum saja dan tidak menetapkan M-code khusus pabrikan untuk chuck, tailstock, pintu, atau sumbu tambahan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A dan mendahului C tentang rumus proses.</p>
  <h4>Kesalahan umum</h4><p>Menganggap M06 selalu mengganti alat secara otomatis dapat menyebabkan urutan salah pada mesin yang mensyaratkan posisi pergantian atau prosedur khusus.</p>
  </details>
  <details>
  <summary><h3>C. Kumpulan rumus S, F, MRR, dan waktu siklus siap pakai</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini menghubungkan kecepatan potong, putaran spindle, pemakanan, laju pembuangan material, dan estimasi waktu pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung n, laju pemakanan, MRR, dan waktu lintasan dari data proses dalam satuan konsisten.</p>
  <h4>Poin bahasan</h4><p>Untuk milling dengan diameter D dalam mm dan kecepatan potong Vc dalam m/min, putaran n = 1000Vc/(πD) dalam r/min, sedangkan laju pemakanan F = fz z n dalam mm/min. MRR pendekatan pemotongan lurus ialah ap ae F dalam mm³/min dan waktu lintasan ialah L/F dalam menit, dengan ap, ae, serta L dalam mm (Groover, 2020, Ch. 24).</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah perintah putaran spindle, n ialah putaran aktual atau target dalam r/min, Vc ialah kecepatan potong dalam m/min, fz ialah pemakanan per gigi dalam mm/gigi, z ialah jumlah gigi, F ialah laju pemakanan dalam mm/min, ap ialah kedalaman potong aksial dalam mm, ae ialah lebar potong radial dalam mm, dan L ialah panjang lintasan dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>n = 1000Vc/(πD); F = fz z n; MRR ≈ ap ae F; tc = L/F. Langkah 1: hitung n lalu F dari parameter alat dan bahan. Langkah 2: hitung MRR dan tc dengan dimensi pemotongan serta lintasan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D=10 mm, Vc=100 m/min, fz=0,05 mm/gigi, z=4, ap=2 mm, ae=5 mm, dan L=100 mm: n=3183 r/min, F=637 mm/min, MRR≈6370 mm³/min, dan tc≈0,157 min atau 9,42 s. Latihan: dengan L=200 mm dan F tetap, berapa tc? (Jawaban: 0,314 min atau sekitar 18,85 s.)</p>
  <h4>Batas Cakupan</h4><p>Rumus MRR dan waktu adalah pendekatan lintasan pemotongan sederhana, bukan analisis beban dinamis, kompensasi lintasan, atau pemesinan lima sumbu yang dibahas dalam Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti B dan mendahului D tentang alur setup dan prove-out.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan D dalam meter ke rumus n yang mengharuskan D dalam mm menghasilkan putaran yang meleset seribu kali.</p>
  </details>
  <details>
  <summary><h3>D. Kartu saku alur setup dan prove-out 10 langkah</h3></summary>
  <p><strong>Catatan:</strong> Kartu menyusun pemeriksaan sebelum menjalankan program dari gambar kerja hingga inspeksi hasil awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjalankan dan mencatat sepuluh pemeriksaan berurutan sebelum melepas komponen hasil prove-out.</p>
  <h4>Poin bahasan</h4><p>Urutannya: tinjau gambar dan revisi; cocokkan bahan serta penjepitan; verifikasi alat dan offset; tetapkan datum serta work offset; periksa satuan dan mode; tinjau program dan batas gerak; simulasi; jalankan single block dengan rapid override rendah sesuai prosedur; ukur komponen pertama; dokumentasikan koreksi dan persetujuan. Prove-out harus mengikuti manual mesin dan aturan keselamatan fasilitas, serta tidak menggantikan pemeriksaan interlock atau pengamanan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Setup adalah persiapan mesin, benda kerja, alat, dan offset sebelum produksi; prove-out adalah verifikasi program secara terkendali; datum adalah titik acuan; work offset adalah transformasi koordinat kerja; rapid override ialah pengatur persentase kecepatan gerak cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada persamaan proses; urutan kartu: 1 gambar, 2 bahan/penjepitan, 3 alat/offset, 4 datum/work offset, 5 satuan/mode, 6 tinjau program, 7 simulasi, 8 single block terkendali, 9 ukur, 10 catat dan setujui. Langkah 1: centang tiap tahap sebelum berpindah. Langkah 2: hentikan proses dan eskalasi bila ada ketidaksesuaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada benda kerja yang datum Z0 berada di permukaan atas, pemeriksaan langkah 4 memastikan work offset Z sesuai datum tersebut sebelum gerak menuju Z-2 mm; bila offset meleset 1 mm, posisi aktual dapat berbeda 1 mm dari maksud program. Latihan: berapa langkah kartu yang harus selesai sebelum komponen pertama diukur? (Jawaban: delapan.)</p>
  <h4>Batas Cakupan</h4><p>Kartu ini berfokus pada setup dan prove-out CNC umum, bukan strategi penjepitan khusus atau alur CAM yang menjadi cakupan Buku 79 CAD/CAM dan Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti C dan mendahului E tentang perbedaan sintaks kontrol.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan program tanpa memeriksa work offset Z dapat menimbulkan pemotongan terlalu dalam atau tabrakan.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan kecil sintaks Fanuc, Haas, dan Siemens</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini membandingkan kebiasaan penulisan yang berpotensi mengubah interpretasi program saat berpindah kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi sedikitnya tiga perbedaan sintaks atau format yang perlu diverifikasi sebelum konversi program.</p>
  <h4>Poin bahasan</h4><p>Kontrol Fanuc dan Haas umumnya memakai gaya alamat G-code yang serupa, tetapi siklus, opsi, dan M-code tertentu tidak selalu identik; Siemens menyediakan dialek ISO serta siklus dan bentuk pemrograman Siemens yang dapat berbeda. Periksa format pemanggilan alat, satuan, pemakanan, siklus tetap, pemanggilan subprogram, dan fungsi M pada manual kontrol sasaran sebelum mengonversi program (Smid, 2007, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Dialek kontrol ialah aturan sintaks dan semantik program yang diterapkan suatu kontrol; siklus tetap ialah perintah terparameter untuk operasi berulang; sintaks ISO merujuk pada gaya alamat program CNC yang umum, bukan jaminan kompatibilitas penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus numerik; aturan konversi: jangan menganggap kesamaan alamat berarti kesamaan perilaku. Langkah 1: bandingkan manual untuk setiap kode, parameter, dan siklus yang dipakai. Langkah 2: simulasikan serta prove-out program hasil konversi pada kontrol sasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Program yang memakai G21 G90 G01 X25. F200 menyatakan satuan metrik, koordinat absolut, gerak linear ke X25 mm, dan pemakanan 200 mm/min bila mode per menit aktif; kesamaan baris ini tidak membuktikan bahwa siklus tetap atau M-code pada program yang sama kompatibel. Latihan: apa pemeriksaan pertama sebelum memindahkan siklus tetap ke kontrol lain? (Jawaban: bandingkan sintaks dan parameter siklus pada manual kontrol sasaran.)</p>
  <h4>Batas Cakupan</h4><p>Uraian ini hanya membahas kewaspadaan sintaks dasar dan tidak mengajarkan konversi postprocessor atau pemrograman lintasan lima sumbu yang menjadi cakupan Buku 79 CAD/CAM dan Buku 80 5-Sumbu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti D dan menutup Bab 17; bab berikutnya mengikuti urutan buku.</p>
  <h4>Kesalahan umum</h4><p>Menyalin siklus tetap antar kontrol tanpa memeriksa urutan bidang dan parameter dapat menghasilkan gerak yang berbeda meskipun nomor G-code tampak sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju CAD/CAM (Buku 79) dan 5-Sumbu (Buku 80)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pemilihan antara pemrograman manual dan CAM, pembacaan keluaran post-processor, pengenalan sumbu putar, serta evaluasi kesiapan belajar lanjutan tanpa mengajarkan operasi CAD/CAM atau pemesinan 5-sumbu secara lengkap.</p>
  <details>
  <summary><h3>A. Kapan pemrograman manual cukup vs saat perlu CAM (Buku 79)</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan pemrograman manual dan CAM berdasarkan kerumitan geometri, jumlah lintasan, waktu persiapan, serta kebutuhan verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode pemrograman untuk dua kasus berdasarkan kerumitan fitur dan perkiraan waktu persiapan.</p>
  <h4>Poin bahasan</h4><p>Pemrograman manual umumnya sesuai untuk fitur sederhana dengan lintasan sedikit, seperti pengeboran berpola atau kontur 2D sederhana. CAM lebih tepat dipertimbangkan ketika geometri kompleks, lintasan banyak, atau perubahan desain membuat penghitungan dan penyuntingan manual rawan kesalahan (Smid, 2007, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>CAM (computer-aided manufacturing) adalah pembuatan lintasan alat berbantuan komputer; lintasan alat adalah jalur gerak titik kendali alat potong, biasanya dinyatakan dalam mm dan menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio beban manual = jumlah blok lintasan manual / jumlah blok lintasan CAM. Langkah 1: hitung atau perkirakan jumlah blok untuk kedua metode pada pekerjaan yang sama. Langkah 2: bagi jumlah blok manual dengan jumlah blok CAM dan gunakan hasilnya sebagai salah satu indikator beban, bukan satu-satunya dasar pemilihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kontur sederhana memerlukan 24 blok secara manual dan perkiraan 20 blok melalui CAM, sehingga rasionya 24/20 = 1,2; untuk komponen berlekuk dengan 180 blok manual dan 45 blok CAM, rasionya 4,0 sehingga CAM layak dievaluasi. Latihan: jika sebuah pola memerlukan 60 blok manual dan 30 blok CAM, hitung rasionya (Jawaban: 2,0).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menetapkan kriteria pemilihan metode dan tidak mengajarkan pembuatan geometri atau lintasan CAM, yang menjadi cakupan Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pemilihan metode sebelum subbab B membahas cara membaca G-code hasil post-processor.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memilih pemrograman manual hanya karena jumlah fitur sedikit, padahal bentuk kontur dan kebutuhan kompensasi alat membuat lintasannya rumit.</p>
  </details>
  <details>
  <summary><h3>B. Peran pemahaman G-code untuk membaca output post-processor</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan bahwa pengetahuan G-code membantu pemeriksaan keluaran post-processor terhadap sistem koordinat, gerak, kompensasi, dan kondisi keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menandai tiga hal yang harus diverifikasi pada potongan program hasil post-processor sebelum simulasi.</p>
  <h4>Poin bahasan</h4><p>Post-processor menerjemahkan lintasan CAM menjadi kode yang disesuaikan dengan kontrol dan konfigurasi mesin tertentu. Pemahaman G-code membantu programmer memeriksa satuan, bidang kerja, sistem koordinat, perintah gerak, serta perubahan alat sebelum program diuji (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Post-processor adalah perangkat penerjemah lintasan CAM menjadi program CNC untuk kontrol tertentu; G-code adalah kelompok perintah preparatori, sedangkan M-code umumnya mengendalikan fungsi mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor pemeriksaan = jumlah butir yang sesuai / jumlah butir yang diperiksa × 100%. Langkah 1: periksa butir yang ditetapkan, misalnya satuan, titik nol, gerak, dan pergantian alat. Langkah 2: bagi butir sesuai dengan seluruh butir lalu kalikan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemeriksaan 8 butir program, 7 butir sesuai sehingga skornya 7/8 × 100% = 87,5%. Latihan: jika 9 dari 10 butir sesuai, hitung skornya (Jawaban: 90%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pembacaan dan pemeriksaan kode, bukan konfigurasi post-processor atau pembuatan strategi pemesinan yang dibahas di Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab B menerapkan pertimbangan pemilihan metode dari subbab A dan menyiapkan pembaca untuk mengenali sumbu putar pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap keluaran post-processor pasti aman tanpa memeriksa satuan dan titik nol kerja pada kontrol sasaran.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar awal sumbu putar menuju Buku 80</h3></summary>
  <p><strong>Catatan:</strong> Kenalkan sumbu putar sebagai gerak sudut yang dinamai menurut sumbu linear acuannya, tanpa membahas strategi pemesinan 5-sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tiga sumbu putar A, B, dan C berdasarkan sumbu linear yang menjadi acuannya.</p>
  <h4>Poin bahasan</h4><p>Sumbu A berputar mengitari sumbu X, sumbu B mengitari Y, dan sumbu C mengitari Z menurut konvensi penamaan mesin CNC. Perintah sudut harus dibaca bersama konfigurasi mesin, arah positif, titik pusat putar, dan mode satuan sudut yang berlaku (Smid, 2007, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu putar adalah koordinat gerak sudut; A, B, dan C menyatakan putaran terhadap X, Y, dan Z, dengan sudut lazimnya dinyatakan dalam derajat (°) atau radian (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δx = L × sin(θ) dan N = 360° / Δθ. Langkah 1: tentukan panjang lengan/pahat efektif L (mm) dan sudut kemiringan θ (°), atau besar langkah indeksasi Δθ (°). Langkah 2: hitung pergeseran ujung pahat Δx akibat rotasi sumbu dan jumlah posisi indeksasi keliling penuh N.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: pahat dengan panjang efektif L = 100 mm dimiringkan θ = 30° sehingga ujung pahat bergeser Δx = 100 × sin(30°) = 50,0 mm; untuk indeksasi Δθ = 45° diperoleh N = 360° / 45° = 8 posisi. Latihan: hitung Δx bila L = 120 mm dan θ = 30°, serta N untuk Δθ = 30° (Jawaban: Δx = 60,0 mm; N = 12 posisi).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya mengenalkan nama dan satuan sumbu putar; kinematika, pemilihan konfigurasi, serta pemrograman 5-sumbu menjadi cakupan Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab C mengembangkan pemeriksaan kode pada subbab B dan mendahului peta kompetensi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan huruf A, B, atau C dengan arah gerak universal tanpa memeriksa orientasi dan konfigurasi mesin.</p>
  </details>
  <details>
  <summary><h3>D. Peta kompetensi operator ke programmer CNC mandiri</h3></summary>
  <p><strong>Catatan:</strong> Susun tahapan kompetensi dari operasi dasar dan pembacaan gambar menuju penyusunan, pemeriksaan, serta dokumentasi program CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kesiapan pada lima kompetensi dan menentukan tahap yang perlu diperkuat sebelum menyusun program secara mandiri.</p>
  <h4>Poin bahasan</h4><p>Kompetensi programmer mandiri mencakup pemahaman gambar dan datum, pemilihan alat serta kondisi potong, penyusunan program, pemeriksaan simulasi, dan verifikasi aman di mesin. Tanggung jawab pemrograman tetap mencakup peninjauan kode serta prosedur keselamatan, bukan sekadar menghasilkan lintasan (Groover, 2020, Ch. 26).</p>
  <h4>Definisi &amp; notasi</h4><p>Datum adalah acuan ukuran atau koordinat; kompetensi mandiri adalah kemampuan menyelesaikan tugas yang ditetapkan dengan pemeriksaan dan persetujuan sesuai prosedur bengkel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persentase kompetensi tercapai = jumlah kompetensi lulus / jumlah kompetensi yang dinilai × 100%. Langkah 1: nilai tiap kompetensi lulus atau belum lulus dengan kriteria yang ditetapkan. Langkah 2: hitung persentase dan catat kompetensi yang belum lulus sebagai prioritas latihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari lima kompetensi, seorang operator memenuhi empat, sehingga capaian 4/5 × 100% = 80%; kompetensi pemeriksaan simulasi masih perlu dilatih. Latihan: jika tiga dari lima kompetensi lulus, hitung capaiannya (Jawaban: 60%).</p>
  <h4>Batas Cakupan</h4><p>Peta ini menilai kesiapan belajar pemrograman dan tidak memberikan kewenangan untuk melewati prosedur validasi, supervisi, atau keselamatan bengkel.</p>
  <h4>Keterkaitan</h4><p>Subbab D memakai pengenalan sumbu putar pada subbab C sebagai kompetensi lanjutan dan menyiapkan evaluasi akhir pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyatakan operator siap memprogram mandiri hanya dari kelancaran menjalankan mesin tanpa bukti kemampuan memeriksa datum dan lintasan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 78</h3></summary>
  <p><strong>Catatan:</strong> Rangkum evaluasi pengetahuan dari 18 bab Buku 78 melalui soal teori, pembacaan kode, dan kasus penerapan yang sesuai tingkat pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai evaluasi berbobot dan menentukan bagian yang harus dipelajari ulang berdasarkan hasil tiap kelompok soal.</p>
  <h4>Poin bahasan</h4><p>Evaluasi perlu mengukur pemahaman istilah dan alamat sumbu, pembacaan blok G-code dan M-code, serta penerapan pada kasus pemrograman dasar. Hasil evaluasi berfungsi sebagai peta belajar untuk transisi ke CAD/CAM atau materi sumbu putar, bukan sebagai pengganti verifikasi kompetensi praktik (Groover, 2020, Ch. 26).</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi penguasaan adalah penilaian hasil belajar melalui kriteria yang diumumkan; nilai dinyatakan dalam persen (%), sedangkan jumlah bab yang ditinjau adalah 18 bab.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai berbobot = 0,30T + 0,40K + 0,30P, dengan T, K, dan P dalam persen untuk teori, pembacaan kode, dan penerapan. Langkah 1: kalikan setiap nilai kelompok dengan bobotnya. Langkah 2: jumlahkan hasil perkalian untuk memperoleh nilai akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T = 80%, K = 70%, dan P = 90%, nilai berbobot = 0,30(80) + 0,40(70) + 0,30(90) = 24 + 28 + 27 = 79%. Latihan: hitung nilai untuk T = 60%, K = 80%, dan P = 70% (Jawaban: 71%).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini meninjau materi 18 bab Buku 78 dan tidak menguji kemampuan mengoperasikan CAM Buku 79 atau membuat program 5-sumbu Buku 80.</p>
  <h4>Keterkaitan</h4><p>Subbab E menutup peta kompetensi pada subbab D dan mengarahkan pembaca ke Buku 79 atau Buku 80 sesuai kebutuhan belajar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah merata-ratakan nilai kelompok tanpa bobot yang ditetapkan, sehingga hasil evaluasi tidak mengikuti rumus penilaian.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Smid, P. (2007). CNC Programming Handbook (3rd ed.). Industrial Press. ISBN 978-0-8311-3347-4.</li>
<li>Groover, M. P. (2020). Fundamentals of Modern Manufacturing: Materials, Processes, and Systems (7th ed.). John Wiley &amp; Sons. ISBN 978-1-119-72201-4.</li>
<li>Kalpakjian, S., &amp; Schmid, S. R. (2023). Manufacturing Engineering and Technology (8th ed., SI Units). Pearson. ISBN 978-1-292-42224-4.</li>
<li>Oberg, E., Jones, F. D., Horton, H. L., Ryffel, H. H., &amp; McCauley, C. J. (2020). Machinery&#x27;s Handbook (31st ed.). Industrial Press. ISBN 978-0-8311-3931-5.</li>
</ul>