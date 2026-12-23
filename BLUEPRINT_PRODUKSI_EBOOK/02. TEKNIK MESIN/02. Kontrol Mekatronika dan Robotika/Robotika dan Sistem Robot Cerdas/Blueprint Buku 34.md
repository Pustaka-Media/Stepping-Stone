<h1>Robot dan Manusia Berdampingan: Cobot, ISO 10218, dan ISO/TS 15066</h1>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas robot kolaboratif (cobot) sebagai bagian dari aplikasi kolaboratif industri: anatomi dan karakteristik desain, klasifikasi robot Class I dan Class II beserta keamanan siber keselamatan menurut ISO 10218-1:2025, fungsi keselamatan PL/SIL dan tiga mode kemampuan kolaboratif (HGC, SSM, dan PFL) menurut ISO 10218-2:2025 yang telah menyerap materi teknis ISO/TS 15066:2016 (Annex M dan Annex N), penilaian risiko ISO 12100:2010, biomekanika kontak kuasi-statik dan transien, pengujian PFMD, desain EOAT aman, perangkat pengaman sel (safety laser scanner, tirai cahaya, pagar interlock, E-stop), tata letak sel anti-jepit, integrasi lini produksi, studi kasus terpadu payload 6 kg, serta komisioning dan transisi regulasi global. Buku ini <strong>tidak</strong> membahas penilaian risiko K3 umum dan ergonomi industri (milik rumpun K3 dan Ergonomi Industri di Rekayasa Terapan dan Keandalan), <strong>tidak</strong> membahas keselamatan mesin umum dan perancangan safety controller secara mendalam (milik Buku 22), serta <strong>tidak</strong> membahas prosedur sertifikasi produk robot pihak ketiga.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>ISO 10218-1:2025.</strong> <em>Robotics — Safety requirements — Part 1: Industrial robots</em> (Edisi ke-3, terbit 5 Februari 2025, 95 halaman). Geneva: International Organization for Standardization. (Rujukan utama persyaratan desain robot, klasifikasi Class I dan Class II, uji gaya 50 N, dan keamanan siber keselamatan.)</li>
  <li><strong>ISO 10218-2:2025.</strong> <em>Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells</em> (Edisi ke-2, terbit 5 Februari 2025, 223 halaman). Geneva: International Organization for Standardization. (Rujukan utama integrasi sel robot, Annex C fungsi keselamatan PL/SIL, aplikasi kolaboratif HGC/SSM/PFL, Annex M batas biomekanik, dan Annex N metode ukur.)</li>
  <li><strong>ISO/TS 15066:2016.</strong> <em>Robots and robotic devices — Collaborative robots</em> (Edisi ke-1, terbit 4 Februari 2016, 33 halaman; status aktif 90.92 untuk revisi ISO/AWI 15066-1). Geneva: International Organization for Standardization. (Rujukan historis dan pembanding tabel A.2 batas gaya serta tekanan 12 wilayah/29 area tubuh.)</li>
  <li><strong>ISO 12100:2010.</strong> <em>Safety of machinery — General principles for design — Risk assessment and risk reduction.</em> Geneva: International Organization for Standardization. (Rujukan metodologi identifikasi bahaya, estimasi risiko, dan hierarki pengurangan risiko tiga langkah.)</li>
  <li><strong>ISO 13849-1:2023.</strong> <em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design.</em> Geneva: International Organization for Standardization. (Rujukan tingkat kinerja PL a–e dan arsitektur kategori B–4.)</li>
  <li><strong>ISO 13855:2010.</strong> <em>Safety of machinery — Positioning of safeguards with respect to the approach speeds of parts of the human body.</em> Geneva: International Organization for Standardization. (Rujukan perhitungan jarak pemasangan perangkat pengaman dan resolusi deteksi.)</li>
  <li><strong>Regulation (EU) 2023/1230 &amp; Decision (EU) 2026/2015.</strong> <em>Machinery Regulation</em> (berlaku 20 Januari 2027) dan harmonisasi EN ISO 10218-1:2025; ISO 10218-2:2025 di Uni Eropa. Brussels: Official Journal of the European Union.</li>
  <li><strong>ANSI/A3 R15.06-2025.</strong> <em>American National Standard for Industrial Robots and Robot Systems — Safety Requirements</em> (Parts 1, 2, dan Part 3 untuk pengguna). Ann Arbor: Association for Advancing Automation (A3).</li>
</ul>



<details>
<summary><h2>Bab 1: Kedudukan Robot Kolaboratif dalam Keselamatan Robot Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan perubahan konsep robot kolaboratif, hubungan standar keselamatan robot industri edisi 2025 dengan edisi sebelumnya, serta standar pendukung yang relevan. Pembahasan dibatasi pada keselamatan robot dan aplikasi kolaboratif; penerapan di tempat kerja tetap memerlukan penilaian risiko khusus.</p>
  <details>
  <summary><h3>A. Pergeseran paradigma dari cobot menuju aplikasi kolaboratif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan robot yang disebut kolaboratif dari aplikasi yang benar-benar dirancang dan dinilai untuk kolaborasi aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa istilah cobot tidak dengan sendirinya membuktikan keselamatan interaksi manusia dan robot. Keselamatan bergantung pada keseluruhan aplikasi, termasuk robot, perkakas, benda kerja, tata letak, kendali, tugas, dan perilaku operator.</p>
  <h4>Poin bahasan</h4><p>Uraikan pergeseran dari klasifikasi berdasarkan jenis robot menuju penilaian aplikasi kolaboratif. Bahas pemilihan strategi keselamatan, perubahan kondisi operasi, akses manusia, kemungkinan kontak, serta kebutuhan mengendalikan risiko selama integrasi dan penggunaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Robot industri adalah mesin terkendali otomatis yang dapat diprogram untuk aplikasi industri. Aplikasi kolaboratif merujuk pada sistem kerja yang memungkinkan manusia dan robot berbagi ruang atau tugas dengan langkah pengurangan risiko yang sesuai. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menetapkan batas mesin dan tugas, mengidentifikasi bahaya, memperkirakan risiko, lalu memilih pengurangan risiko. Verifikasi setiap fungsi keselamatan pada kondisi penggunaan yang dapat diperkirakan, termasuk pergantian alat dan perubahan kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada stasiun pemasangan, lengan robot berkecepatan rendah tetap dapat membahayakan pekerja jika gripper tajam menjepit jari. Latihan: identifikasi tiga bahaya pada aplikasi robot yang mengambil komponen dari meja bersama operator.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip penalaran keselamatan, bukan spesifikasi rancangan robot, validasi perangkat tertentu, atau jaminan bahwa suatu produk aman. Keputusan akhir harus mengacu pada standar berlaku dan kondisi nyata aplikasi.</p>
  <h4>Keterkaitan</h4><p>Kerangka penilaian risiko ISO 12100:2010 mendukung penetapan bahaya dan pengurangan risiko. ISO 10218-1:2025 membahas robot industri, sedangkan ISO 10218-2:2025 berfokus pada aplikasi robot industri dan sel robot.</p>
  <h4>Kesalahan umum</h4><p>Menganggap robot dengan sensor gaya atau label cobot otomatis aman merupakan kekeliruan. Risiko juga dipengaruhi perkakas, benda yang dibawa, titik jepit, lintasan, konfigurasi kendali, dan akses manusia selama produksi maupun pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan ISO 10218-1 dan ISO 10218-2 edisi 2025 vs 2011</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menempatkan edisi 2025 dalam konteks perubahan edisi 2011 tanpa menyamakan ruang lingkup kedua bagian standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan fungsi ISO 10218-1 untuk robot industri dari ISO 10218-2 untuk aplikasi dan sel robot. Pembaca juga mengenali bahwa edisi 2025 menggantikan edisi 2011 pada masing-masing bagian.</p>
  <h4>Poin bahasan</h4><p>ISO 10218-1:2025 adalah edisi ketiga dan terbit 5 Februari 2025. ISO 10218-2:2025 adalah edisi kedua, terbit pada tanggal yang sama. Bandingkan cakupan, pembaruan persyaratan, dan konsekuensi bagi integrator.</p>
  <h4>Definisi &amp; notasi</h4><p>Part 1 menetapkan persyaratan keselamatan robot industri; Part 2 menetapkan persyaratan aplikasi robot industri dan sel robot. Edisi 2011 adalah edisi terdahulu, bukan rujukan yang boleh diasumsikan identik dengan edisi 2025. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri kebutuhan pada bagian standar yang sesuai dengan objek: robot sebagai produk atau aplikasi terintegrasi. Periksa edisi yang berlaku, dokumentasikan penyimpangan, lalu validasi fungsi keselamatan dalam konfigurasi aktual sebelum penggunaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot lengan yang dibeli sebagai unit dinilai terhadap ruang lingkup Part 1, sementara sel yang menggabungkan robot, pagar, sensor, dan stasiun kerja juga memerlukan Part 2. Latihan: petakan tiga komponen sel ke bagian standar yang relevan.</p>
  <h4>Batas Cakupan</h4><p>ISO 10218-1:2025 mencakup Class I dan Class II, uji gaya 50 N, serta keamanan siber terkait keselamatan. Rincian persyaratan dan penerapannya harus diperiksa dalam teks standar resmi, bukan disimpulkan dari ringkasan.</p>
  <h4>Keterkaitan</h4><p>Perubahan Part 2:2025 mencakup integrasi materi kolaboratif dari ISO/TS 15066:2016. Annex C membahas PL/SIL, Annex M memuat tabel biomekanik, dan Annex N menyajikan metode pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengutip edisi 2011 ketika menilai rancangan baru tanpa memeriksa penggantinya. Kesalahan lain ialah menganggap Part 1 cukup untuk membuktikan keselamatan seluruh sel robot terintegrasi.</p>
  </details>
  <details>
  <summary><h3>C. Penyerapan ISO/TS 15066:2016 ke dalam ISO 10218-2:2025</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan perpindahan materi teknis kolaboratif ke standar aplikasi robot edisi 2025 serta batas penggunaan angka biomekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami status ISO/TS 15066:2016 dan hubungannya dengan ISO 10218-2:2025. Materi biomekanik digunakan sebagai masukan penilaian, bukan izin universal untuk menghasilkan kontak manusia-robot.</p>
  <h4>Poin bahasan</h4><p>ISO/TS 15066:2016 terbit 4 Februari 2016 dengan judul Robots and robotic devices — Collaborative robots. Materi kolaboratifnya diserap ke ISO 10218-2:2025, termasuk Annex C, Annex M, dan Annex N.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kuasi-statik mengacu pada kontak berkelanjutan atau terjepit, sedangkan batas transien berkaitan dengan kontak sesaat. Tabel A.2 ISO/TS 15066:2016 mencantumkan 12 wilayah tubuh dan 29 area pengukuran. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi wilayah tubuh yang mungkin menerima kontak, tentukan jenis kontak, lalu ukur gaya dan tekanan dengan metode yang sesuai. Gunakan Annex N ISO 10218-2:2025 sebagai rujukan metode ukur dan dokumentasikan kondisi uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dahi, nilai yang dicantumkan ialah 130 N dan 130 N/cm²; untuk perut, 110 N dan 140 N/cm². Latihan: tentukan nilai gaya dan tekanan yang perlu diperiksa untuk kontak pada bahu.</p>
  <h4>Batas Cakupan</h4><p>Nilai contoh bukan sasaran gaya yang harus dicapai, dan tidak menggantikan analisis aplikasi. Pengali transien 2× hanya berlaku untuk wilayah di luar kepala, wajah, dan leher depan.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 memiliki status 90.92 untuk revisi masa depan ISO/AWI 15066-1. Dalam ISO 10218-2:2025, Annex M menyediakan tabel biomekanik dan Annex C membahas PL/SIL.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum meliputi memakai angka suatu wilayah tubuh untuk wilayah lain, mengabaikan perbedaan kuasi-statik dan transien, atau menerapkan pengali 2× pada kepala, wajah, maupun leher depan.</p>
  </details>
  <details>
  <summary><h3>D. Peta standar pendukung: ISO 12100, ISO 13849-1, dan ISO 13855</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan kontribusi tiga standar pendukung terhadap penilaian risiko, kendali keselamatan, dan penempatan pengaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan peran umum ISO 12100, ISO 13849-1, dan ISO 13855 dalam proyek robot. Ketiganya mendukung pekerjaan keselamatan, tetapi tidak menggantikan persyaratan khusus robot industri.</p>
  <h4>Poin bahasan</h4><p>ISO 12100:2010 memberikan prinsip umum desain, penilaian risiko, dan pengurangan risiko. ISO 13849-1:2023 membahas bagian sistem kendali terkait keselamatan. ISO 13855:2010 membahas posisi pengaman terhadap kecepatan pendekatan bagian tubuh manusia.</p>
  <h4>Definisi &amp; notasi</h4><p>PL adalah tingkat kinerja keselamatan, dengan rentang PL a sampai PL e. Kategori struktur sistem kendali terkait keselamatan mencakup Cat B sampai Cat 4. Pemilihan PL dan kategori memerlukan dasar desain. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dengan penilaian risiko ISO 12100. Tentukan fungsi keselamatan dan tingkat kinerja yang diperlukan, lalu rancang serta validasi sistem kendali menurut ISO 13849-1. Atur posisi pengaman dengan mempertimbangkan pendekatan menurut ISO 13855.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel robot memakai pemindai keselamatan untuk menghentikan gerak saat operator mendekat. Perancang mengidentifikasi bahaya, menetapkan fungsi deteksi dan henti, lalu menilai jarak pengaman terhadap waktu respons. Latihan: susun urutan penerapan ketiga standar untuk sel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Standar pendukung ini tidak memberikan satu nilai universal untuk seluruh robot atau tata letak. Nilai PL yang diperlukan, rancangan rangkaian, dan jarak pengaman harus ditentukan dari risiko serta data sistem aktual.</p>
  <h4>Keterkaitan</h4><p>ISO 13849-1:2023 menetapkan prinsip desain umum untuk bagian sistem kendali terkait keselamatan. ISO 10218-2:2025 juga mencantumkan pembahasan PL/SIL dalam Annex C, sehingga pemetaan dokumen perlu konsisten.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menetapkan PL tanpa analisis risiko, menghitung jarak pengaman tanpa waktu henti terukur, atau menganggap penggunaan satu standar saja sudah mencakup seluruh risiko mekanis dan kendali.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan buku terhadap Buku 22 dan rumpun K3</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas editorial antara keselamatan robot industri dalam buku ini, pembahasan pada Buku 22, dan bidang keselamatan dan kesehatan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui bahwa buku ini berfokus pada robot industri, aplikasi kolaboratif, dan standar keselamatan mesin yang disebutkan. Topik keselamatan kerja yang lebih luas memerlukan rujukan dan keahlian tersendiri.</p>
  <h4>Poin bahasan</h4><p>Batasi pembahasan pada desain dan penilaian keselamatan robot serta sel robot. Tempatkan peraturan, standar nasional, ergonomi, organisasi kerja, pelatihan, dan pengelolaan bahaya umum sebagai konteks yang perlu ditelaah terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumpun K3 mencakup pengelolaan keselamatan dan kesehatan kerja yang melampaui keselamatan mesin. Buku 22 menjadi rujukan terkait dalam seri ini; perbedaan ruang lingkup perlu dijelaskan tanpa menganggap isinya tercakup di sini. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap proyek, pisahkan kajian keselamatan mesin dari kajian K3 organisasi, kemudian hubungkan temuan yang saling memengaruhi. Periksa persyaratan hukum pada yurisdiksi, jenis industri, dan tanggal penerapan yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot perakitan dapat memenuhi rancangan pengaman sel, tetapi paparan kebisingan dan pengaturan giliran kerja tetap memerlukan kajian K3. Latihan: kelompokkan lima bahaya stasiun robot menjadi bahaya mesin atau isu K3 yang lebih luas.</p>
  <h4>Batas Cakupan</h4><p>Regulation (EU) 2023/1230 berlaku mulai 20 Januari 2027. ANSI/A3 R15.06-2025 merupakan adopsi nasional Amerika Serikat; Part 3 untuk pengguna terbit Januari 2026. Penerapan hukum bergantung pada yurisdiksi.</p>
  <h4>Keterkaitan</h4><p>Buku ini memakai ISO 10218-1:2025 dan ISO 10218-2:2025 sebagai rujukan keselamatan robot industri. Pembaca perlu menghubungkan keduanya dengan kewajiban hukum setempat serta materi K3 dan Buku 22 yang relevan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan kepatuhan pada standar keselamatan robot dengan pemenuhan seluruh kewajiban K3. Kesalahan lainnya adalah menerapkan tanggal berlaku peraturan Eropa sebagai tanggal berlaku otomatis di negara lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Anatomi dan Karakteristik Desain Robot Kolaboratif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas unsur mekanik, sensor, antarmuka, dan arsitektur cobot yang berpengaruh terhadap interaksi fisik manusia dan robot. Pembahasan berfokus pada prinsip desain serta hubungan dengan penilaian risiko; bab ini bukan pengganti manual pabrikan, validasi aplikasi, atau persyaratan lengkap standar keselamatan.</p>
  <details>
  <summary><h3>A. Sensor torsi sendi langsung versus estimasi arus motor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan dua pendekatan untuk memperoleh informasi beban sendi dan menjelaskan batas penggunaannya dalam fungsi keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan pengukuran torsi langsung dari estimasi berbasis arus, mengenali sumber galat masing-masing, dan memahami bahwa kemampuan deteksi kontak harus dinilai pada sistem lengkap, bukan hanya dari keberadaan sensor.</p>
  <h4>Poin bahasan</h4><p>Sensor torsi dapat ditempatkan pada jalur mekanik sendi, sedangkan estimasi arus memakai model motor dan transmisi. Gesekan, suhu, percepatan, kelonggaran transmisi, kabel, dan gravitasi dapat memengaruhi hasil; sensor langsung pun memerlukan kalibrasi dan diagnostik.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_m adalah torsi motor, i arus motor, K_t konstanta torsi, τ_s torsi yang diukur sensor sendi, dan τ_ext estimasi torsi eksternal setelah pengaruh inersia, gravitasi, serta gesekan dikompensasi. Besaran tersebut tidak otomatis setara dengan gaya kontak pada manusia. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi ideal motor mengikuti τ_m = K_t i; torsi keluaran perlu memperhitungkan rasio transmisi dan efisiensi. Catat data tanpa kontak, lakukan pemeriksaan pada rentang gerak dan beban yang ditetapkan pabrikan, lalu validasi respons fungsi keselamatan sesuai penilaian risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika K_t = 0,08 N·m/A dan arus bertambah 2 A, perubahan torsi motor ideal adalah 0,16 N·m sebelum rasio transmisi dan rugi-rugi diperhitungkan. Latihan: identifikasi tiga faktor yang harus diuji sebelum ambang arus dipakai untuk mendeteksi kontak pada satu sendi.</p>
  <h4>Batas Cakupan</h4><p>Persamaan arus sederhana bukan metode pembuktian gaya kontak maupun validasi fungsi keselamatan. Pemilihan ambang, waktu respons, diagnosis kegagalan, dan pengujian harus mengikuti dokumentasi pabrikan, analisis risiko ISO 12100:2010, serta standar yang berlaku bagi aplikasi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 membahas persyaratan keselamatan robot industri, termasuk pembedaan Class I dan Class II, uji gaya 50 N, serta keamanan siber yang berkaitan dengan keselamatan. Desain sensor tetap harus dinilai dalam integrasi sel menurut ISO 10218-2:2025.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembacaan arus sebagai pengukuran gaya langsung mengabaikan transmisi dan dinamika robot. Kesalahan lain ialah menyamakan sensor torsi dengan fungsi keselamatan tersertifikasi tanpa memeriksa arsitektur, diagnostik, respons kegagalan, dan bukti validasi sistem.</p>
  </details>
  <details>
  <summary><h3>B. Geometri lengan bulat, tepi halus, dan pencegahan titik jepit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengulas bagaimana bentuk permukaan dan celah pada lengan robot memengaruhi bahaya kontak, benturan, dan terjepit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai geometri lengan sebagai bagian dari pengurangan risiko, menemukan tepi atau celah yang berpotensi melukai, dan membedakan desain permukaan yang lebih ramah kontak dari pembuktian keselamatan aplikasi.</p>
  <h4>Poin bahasan</h4><p>Permukaan membulat dan tepi halus dapat mengurangi konsentrasi tekanan, tetapi tidak menghilangkan risiko. Perhatikan sambungan, penutup, baut, celah terhadap rangka, lintasan dekat benda kerja, serta ruang yang dapat menjebak jari atau tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik jepit adalah ruang yang dapat menekan atau menahan bagian tubuh saat gerak relatif berlangsung. Jarak celah, radius tepi, arah gerak, luas kontak, dan bagian tubuh yang mungkin terpapar merupakan parameter pemeriksaan, bukan jaminan keselamatan tersendiri. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan lintasan dan celah melalui seluruh gerak yang diizinkan, termasuk perubahan posisi alat. Terapkan urutan ISO 12100:2010: identifikasi bahaya, estimasi dan evaluasi risiko, lalu pilih pengurangan risiko melalui desain, pengamanan, dan informasi penggunaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel yang memiliki celah 18 mm antara lengan dan rangka, uji apakah gerak penutupan dapat menjepit jari memakai metode penilaian yang sesuai dan dokumentasikan kondisi terburuk. Latihan: buat daftar lima lokasi yang perlu diperiksa pada lintasan satu sendi.</p>
  <h4>Batas Cakupan</h4><p>Radius tepi atau ukuran celah tertentu tidak dapat dinyatakan aman tanpa konteks bagian tubuh, gaya, kecepatan, dan konfigurasi. Hindari menyimpulkan kepatuhan hanya dari tampilan lengan; penilaian mencakup alat, benda kerja, ruang kerja, dan perilaku sistem.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 memuat data biomekanik pada tabel A.2 untuk 12 wilayah tubuh dan 29 area, termasuk batas kuasi-statik dan transien. ISO 10218-2:2025 menyerap isi kolaboratif tersebut dan menyediakan Annex M serta Annex N terkait biomekanik dan metode ukur.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lengan bulat otomatis aman mengabaikan gaya, energi, serta kemungkinan terjepit. Kekeliruan lain ialah memakai batas biomekanik sebagai target operasi tanpa memperhitungkan lokasi kontak, ketidakpastian ukur, konfigurasi alat, dan pengendalian risiko lainnya.</p>
  </details>
  <details>
  <summary><h3>C. Massa ringan, inersia efektif, dan kekakuan struktur lengan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan massa, inersia, dan kekakuan dengan respons lengan saat bergerak atau mengalami kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa massa robot saja tidak cukup untuk menilai risiko benturan, serta menghubungkan konfigurasi lengan, inersia efektif, kekakuan struktur, dan energi gerak dengan kebutuhan pengujian.</p>
  <h4>Poin bahasan</h4><p>Massa total mencakup lengan, alat akhir, dan benda yang dibawa. Inersia efektif berubah menurut konfigurasi dan arah gerak, sedangkan kekakuan memengaruhi deformasi serta respons kontak; komponen ringan tetap dapat menghasilkan energi berarti pada kecepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>m_R menyatakan massa robot, m_payload+EOAT massa muatan beserta alat akhir, v kecepatan relatif, dan k kekakuan efektif. Inersia efektif menggambarkan hambatan perubahan gerak yang tampak pada arah kontak tertentu, bukan sekadar massa lengan. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi translasi sederhana dapat diperkirakan dengan E = 1/2 m v², tetapi model ini tidak mewakili seluruh dinamika kontak. Catat konfigurasi, massa alat, kecepatan, arah kontak, dan kondisi pemasangan; ukur gaya serta tekanan dengan metode yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk massa efektif 6 kg pada 0,5 m/s, energi translasi sederhana adalah 0,75 J. Angka ini bukan batas aman karena deformasi, geometri kontak, dan dinamika sistem berpengaruh. Latihan: hitung energi pada massa efektif sama ketika kecepatan menjadi 1,0 m/s.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan energi sederhana tidak menetapkan batas gaya atau tekanan yang dapat diterima. Nilai massa dan kekakuan harus berasal dari konfigurasi nyata; verifikasi kontak memerlukan prosedur ukur dan evaluasi risiko, bukan ekstrapolasi dari spesifikasi katalog.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 Annex M menyediakan tabel biomekanik, sedangkan Annex N membahas metode pengukuran. ISO/TS 15066:2016 tabel A.2 mencatat batas wilayah tubuh; penerapannya harus memperhatikan kondisi kuasi-statik atau transien dan lokasi kontak.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa robot lebih ringan selalu lebih aman mengabaikan kecepatan, muatan, inersia efektif, dan kekakuan. Kesalahan lain ialah membandingkan energi hasil model sederhana langsung dengan nilai biomekanik tanpa mempertimbangkan metode ukur dan skenario kontak.</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka teach pendant, tombol free-drive, dan indikator status</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas antarmuka operator sebagai bagian dari pengendalian risiko, bukan sekadar perangkat untuk memprogram gerak robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai keterbacaan informasi, kendali gerak manual, dan kejelasan status robot, serta mengenali perlunya mencegah salah operasi ketika operator mengajar, mengatur, atau memulihkan sistem.</p>
  <h4>Poin bahasan</h4><p>Teach pendant menyampaikan perintah dan informasi; tombol free-drive memungkinkan pemanduan manual pada robot yang mendukungnya. Indikator perlu membedakan mode, status gerak, gangguan, dan kondisi aman secara jelas, konsisten, serta mudah dikenali pengguna.</p>
  <h4>Definisi &amp; notasi</h4><p>Free-drive adalah keadaan yang memungkinkan operator menggerakkan lengan secara manual sesuai fitur dan batas yang ditentukan pabrikan. Teach pendant merupakan perangkat antarmuka kendali; fungsi tombol, indikator, dan mode harus ditafsirkan menurut manual sistem terkait. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum mengajar, periksa mode operasi, batas kecepatan, penghentian, serta respons tombol. Uji indikator dengan skenario normal dan gangguan yang ditentukan pabrikan, lalu dokumentasikan siapa yang berwenang mengubah konfigurasi dan bagaimana pemulihan dilakukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pendant yang menampilkan status siap berwarna hijau dan gangguan berwarna merah, verifikasi bahwa setiap status juga memiliki label atau pola yang dapat dibedakan tanpa mengandalkan warna. Latihan: susun urutan pemeriksaan lima langkah sebelum memakai free-drive untuk mengajar titik pendekatan.</p>
  <h4>Batas Cakupan</h4><p>Warna, tata letak, dan nama fungsi tidak seragam pada semua produk. Jangan menetapkan prosedur dari contoh ini sebagai instruksi universal; ikuti manual pabrikan, aturan tempat kerja, dan validasi risiko untuk konfigurasi sel yang digunakan.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 mencakup aspek keselamatan robot dan keamanan siber terkait keselamatan. ISO 10218-2:2025 mengatur aplikasi serta sel robot industri; perubahan perangkat lunak atau akses jarak jauh perlu dikendalikan agar tidak merusak fungsi keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap indikator status sebagai pengaman fisik dapat membuat operator salah memahami kondisi nyata. Kesalahan lain ialah mengaktifkan free-drive tanpa memastikan mode, area gerak, komunikasi dengan rekan kerja, dan prosedur penghentian yang tersedia.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan arsitektur mekanik cobot dan robot industri konvensional</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan kecenderungan arsitektur mekanik, dengan menegaskan bahwa istilah cobot tidak dengan sendirinya menjamin suatu aplikasi aman untuk kolaborasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan rancangan yang umum dijumpai pada cobot dan robot industri konvensional, serta memahami bahwa kolaborasi ditentukan oleh aplikasi, fungsi keselamatan, penilaian risiko, dan integrasi sel, bukan label produk.</p>
  <h4>Poin bahasan</h4><p>Cobot sering dirancang dengan pengindraan gaya atau torsi, permukaan yang lebih ramah kontak, dan antarmuka pemanduan. Robot konvensional sering memiliki struktur kaku dan kapasitas kerja tinggi; keduanya dapat memerlukan pengamanan sesuai risiko dan cara penggunaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Robot kolaboratif adalah robot industri yang dirancang untuk digunakan dalam aplikasi kolaboratif sesuai persyaratan yang berlaku. Aplikasi kolaboratif mencakup interaksi manusia dan robot dalam ruang kerja; keberadaan fitur kolaboratif tidak menghapus kebutuhan evaluasi bahaya sel. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan struktur, jangkauan, muatan, sensor, batas kecepatan, mode operasi, dan kemampuan keselamatan berdasarkan dokumentasi. Setelah itu, lakukan penilaian risiko ISO 12100:2010, tentukan langkah pengurangan risiko, dan validasi fungsi keselamatan pada konfigurasi akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah cobot bermuatan 5 kg tetap dapat menimbulkan bahaya ketika membawa alat tajam ke dekat operator; kebutuhan pengamanan ditentukan oleh tugas dan risiko, bukan nama kelas robot. Latihan: bandingkan dua konfigurasi robot berdasarkan empat parameter mekanik dan dua kebutuhan pengamanan.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini menjelaskan kecenderungan desain, bukan klasifikasi wajib atau rekomendasi pemilihan produk. Persyaratan rinci harus diperiksa pada edisi standar yang berlaku, dokumentasi pabrikan, yurisdiksi, dan kondisi pemasangan serta penggunaan sebenarnya.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 edisi ketiga dan ISO 10218-2:2025 edisi kedua terbit 5 Februari 2025; Bagian 2 menyerap isi kolaboratif ISO/TS 15066:2016. Annex C membahas PL/SIL, Annex M tabel biomekanik, dan Annex N metode ukur.</p>
  <h4>Kesalahan umum</h4><p>Menganggap cobot selalu aman tanpa pagar mengabaikan risiko alat, benda kerja, dan tugas. Menganggap robot konvensional tidak dapat dipakai dalam aplikasi kolaboratif juga terlalu menyederhanakan; keputusan memerlukan integrasi dan validasi sesuai standar serta penilaian risiko.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Klasifikasi Robot Class I dan Class II (ISO 10218-1:2025)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembedaan Class I dan Class II berdasarkan kemampuan fisik robot serta implikasinya bagi penilaian risiko dan keselamatan. Bab ini bukan pengganti naskah standar, instruksi pabrikan, atau evaluasi keselamatan aplikasi robot secara keseluruhan.</p>
  <details>
  <summary><h3>A. Kriteria fisik robot Class I: massa, kecepatan, dan gaya maksimum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kriteria intrinsik robot Class I dan membedakannya dari pembatasan yang hanya bergantung pada pengaturan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa Class I ditentukan oleh kemampuan fisik robot yang melekat pada desainnya, bukan semata-mata oleh mode operasi atau parameter yang dapat diubah. Klasifikasi perlu dibaca bersama definisi dan persyaratan dalam ISO 10218-1:2025.</p>
  <h4>Poin bahasan</h4><p>Massa dan kecepatan memengaruhi energi serta konsekuensi kontak, tetapi jangan dianggap memiliki ambang kelas universal yang tidak dinyatakan dalam standar. Kriteria gaya maksimum 50 N berlaku per manipulator Class I dan perlu dibuktikan melalui pengujian yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Class I merujuk pada robot dengan kemampuan fisik yang secara intrinsik dibatasi sesuai kriteria standar. Catat massa robot m_R, massa payload dan EOAT, kecepatan v, serta gaya kontak terukur F dalam satuan SI. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 1/2 m v² sebagai indikator energi kinetik translasi, bukan sebagai pengganti kriteria klasifikasi. Periksa dokumentasi desain, konfigurasi beban yang diizinkan, karakteristik kecepatan, dan hasil pengujian gaya menurut metode yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot dengan m_R 12 kg dan kecepatan 0,5 m/s memiliki energi translasi 1,5 J sebelum memperhitungkan payload dan dinamika sendi. Latihan: jelaskan data tambahan yang diperlukan untuk menilai klaim Class I robot tersebut.</p>
  <h4>Batas Cakupan</h4><p>Contoh energi tidak menetapkan kelulusan Class I dan tidak menggantikan pengukuran gaya. Ambang massa atau kecepatan yang tidak tercantum dalam sumber resmi tidak boleh ditambahkan sebagai syarat klasifikasi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 menetapkan persyaratan untuk robot industri; ISO 10218-2:2025 mengatur aplikasi dan sel robot. Penilaian risiko mesin tetap mengikuti prinsip ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Menganggap robot menjadi Class I hanya karena perangkat lunak membatasi kecepatannya adalah kekeliruan. Kekeliruan lain ialah menyimpulkan kelas dari massa robot saja tanpa menelaah kriteria fisik dan bukti pabrikan.</p>
  </details>
  <details>
  <summary><h3>B. Metode pengujian gaya maksimum 50 N per manipulator Class I</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada pembuktian batas gaya 50 N untuk setiap manipulator Class I melalui pengujian terdokumentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pemahaman tentang tujuan pengukuran gaya maksimum dan perlunya kondisi uji yang dapat diulang. Nilai 50 N merupakan batas per manipulator Class I, bukan batas universal untuk setiap kontak dalam semua aplikasi robot.</p>
  <h4>Poin bahasan</h4><p>Identifikasi manipulator, konfigurasi, beban, kondisi gerak, titik kontak, instrumen, dan ketidakpastian ukur. Metode serta kriteria penerimaan harus mengikuti ISO 10218-1:2025 dan dokumentasi teknis yang relevan, bukan prosedur buatan tanpa dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>F_max adalah gaya maksimum yang tercatat pada kondisi pengujian yang ditetapkan. N menyatakan newton. Per manipulator berarti hasil harus dapat ditelusuri untuk setiap manipulator yang termasuk dalam deklarasi kelas robot. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan alat ukur gaya terkalibrasi, rekam identitas dan kondisi uji, lalu jalankan metode standar pada setiap manipulator. Bandingkan hasil dengan 50 N sambil mencatat ketidakpastian; jangan merekayasa geometri atau laju uji yang tidak ditetapkan sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada robot dua manipulator, hasil 47 N dan 52 N tidak membuktikan bahwa keduanya memenuhi batas 50 N; manipulator kedua memerlukan investigasi. Latihan: buat daftar lima informasi uji yang harus disimpan bersama kedua hasil tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pengujian ini menilai kriteria gaya Class I, bukan keselamatan seluruh sel robot atau batas nyeri biomekanik. Kontak aplikasi tetap memerlukan penilaian risiko dan pertimbangan kondisi penggunaan yang dapat diperkirakan.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 mencakup aplikasi robot dan sel robot serta memuat metode pengukuran dalam Annex N. ISO 12100:2010 mendasari identifikasi bahaya dan pengurangan risiko pada mesin.</p>
  <h4>Kesalahan umum</h4><p>Menguji satu manipulator lalu menganggap hasilnya berlaku bagi semua manipulator tidak memadai. Mengabaikan kalibrasi, ketidakpastian, atau konfigurasi aktual juga dapat membuat kesimpulan uji tidak dapat dipertanggungjawabkan.</p>
  </details>
  <details>
  <summary><h3>C. Definisi dan cakupan robot Class II pada aplikasi industri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas Class II sebagai kategori robot industri yang tidak memenuhi kriteria Class I, tanpa menyamakannya dengan klasifikasi kolaboratif aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa penetapan Class II tidak dengan sendirinya menyatakan robot tidak aman atau melarang operasi kolaboratif. Kelayakan ditentukan juga oleh aplikasi, integrasi, langkah perlindungan, dan penilaian risiko.</p>
  <h4>Poin bahasan</h4><p>Class II mencakup robot industri yang tidak memenuhi kriteria Class I. Evaluasi harus mempertimbangkan robot beserta beban, EOAT, ruang kerja, mode operasi, akses manusia, dan bahaya yang timbul dari integrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan istilah Class II sesuai ISO 10218-1:2025, bukan sebagai sinonim robot tanpa batas atau robot nonkolaboratif. Aplikasi robot berarti penggunaan yang dirancang dan diintegrasikan dalam lingkungan produksi tertentu. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan tugas, bahaya, orang yang terpapar, dan kondisi operasi; kemudian pilih pengurangan risiko mengikuti ISO 12100:2010. Verifikasi persyaratan aplikasi melalui ISO 10218-2:2025 sebelum menetapkan cara operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot Class II dengan pagar tetap dan akses terkendali dapat beroperasi pada sel produksi yang dirancang sesuai penilaian risiko. Latihan: identifikasi tiga bahaya yang harus dinilai ketika operator memuat benda melalui pintu akses sel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Label Class II tidak menetapkan jarak aman, tingkat kinerja fungsi keselamatan, atau batas kontak tubuh. Nilai tersebut bergantung pada desain aplikasi, analisis risiko, dan persyaratan standar yang relevan.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 menyerap isi kolaboratif ISO/TS 15066:2016. Annex C membahas PL dan SIL, Annex M memuat tabel biomekanik, sedangkan Annex N mencakup metode pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua robot Class II harus dipisahkan dengan cara yang sama mengabaikan variasi bahaya aplikasi. Sebaliknya, menyebut robot aman hanya karena beroperasi lambat juga tidak cukup sebagai bukti.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip kemampuan fisik desain versus pembatasan perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan batas yang melekat pada kemampuan fisik desain dari batas operasi yang bergantung pada kontrol dan perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendorong pembaca menilai apakah pembatasan benar-benar melekat pada desain atau hanya berlaku ketika perangkat lunak, sensor, dan konfigurasi tertentu berfungsi. Pembedaan ini penting untuk menilai klaim Class I.</p>
  <h4>Poin bahasan</h4><p>Batas perangkat lunak dapat membatasi kecepatan atau gaya pada mode tertentu, tetapi dapat berubah akibat konfigurasi atau kegagalan. Kemampuan fisik desain harus dibuktikan dengan bukti teknis dan pengujian sesuai standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemampuan intrinsik adalah karakteristik fisik yang melekat pada desain robot. Pembatasan perangkat lunak adalah kendali operasi yang diterapkan oleh sistem kontrol. Catat mode, parameter, hak akses, serta respons terhadap gangguan. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kemampuan maksimum desain dengan batas yang diterapkan perangkat lunak, lalu analisis perubahan konfigurasi dan kegagalan yang dapat menghapus pembatasan. Verifikasi langkah keselamatan melalui spesifikasi, uji, dan penilaian risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot yang mampu bergerak 2,0 m/s tetapi dibatasi perangkat lunak menjadi 0,25 m/s tidak otomatis memenuhi Class I. Latihan: tuliskan dua bukti yang diperlukan untuk membedakan batas desain fisik dari batas parameter tersebut.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini tidak menentukan arsitektur kontrol atau tingkat integritas yang harus dipilih untuk setiap fungsi. Penetapan kebutuhan keselamatan harus berangkat dari analisis risiko mesin dan standar terkait.</p>
  <h4>Keterkaitan</h4><p>ISO 13849-1:2023 memberi kerangka perancangan bagian sistem kontrol terkait keselamatan dengan PL a sampai e dan kategori B sampai 4. ISO 10218-1:2025 juga mencakup keamanan siber keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan fitur pembatas kecepatan yang dapat dinonaktifkan dengan kemampuan fisik intrinsik merupakan kesalahan. Mengabaikan perubahan parameter oleh pengguna atau dampak gangguan siber juga melemahkan argumen keselamatan.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh kelas robot terhadap persyaratan keselamatan fungsional</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan hubungan kelas robot dengan pemilihan dan validasi fungsi keselamatan tanpa menyatakan bahwa kelas saja menentukan tingkat kinerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa kelas robot merupakan masukan bagi keputusan desain, bukan pengganti penilaian risiko. Fungsi keselamatan yang diperlukan ditentukan oleh bahaya dan kondisi penggunaan aplikasi yang dinilai secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Nilai kebutuhan penghentian, pembatasan gerak, pemantauan, dan perlindungan akses berdasarkan risiko. ISO 13849-1:2023 menjelaskan PL a sampai e dan kategori B sampai 4 untuk bagian sistem kontrol terkait keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>PL adalah tingkat kinerja keselamatan yang ditetapkan melalui proses perancangan dan validasi. SIL merupakan tingkat integritas keselamatan dalam kerangka yang relevan. Keduanya bukan sifat otomatis yang melekat pada label kelas robot. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi bahaya menurut ISO 12100:2010, tentukan pengurangan risiko yang diperlukan, lalu rancang dan validasi fungsi keselamatan sesuai standar yang berlaku. Periksa pula posisi perlindungan menurut ISO 13855:2010 bila relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel Class II dengan pintu akses, fungsi pemantauan pintu dapat diperlukan untuk mencegah gerak berbahaya saat akses terbuka. Latihan: uraikan langkah analisis risiko sebelum memilih PL untuk fungsi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan PL atau SIL tertentu untuk semua Class I maupun Class II. Annex C ISO 10218-2:2025 perlu dirujuk bersama penilaian risiko aplikasi dan persyaratan fungsi yang ditentukan.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 membahas penempatan perlindungan dengan memperhatikan kecepatan pendekatan bagian tubuh. ISO 10218-2:2025 menghubungkan persyaratan robot dengan desain aplikasi dan sel robot.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Class I selalu menghapus kebutuhan fungsi keselamatan atau Class II selalu menuntut satu PL tertentu tidak tepat. Kebutuhan diturunkan dari risiko, bukan dari kelas secara terpisah.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi deklarasi kelas pabrikan dalam berkas penilaian risiko</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan kerangka pemeriksaan bukti deklarasi kelas pabrikan dan pencatatannya dalam berkas penilaian risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu integrator dan pengguna memastikan bahwa deklarasi Class I atau Class II dapat ditelusuri ke identitas produk, spesifikasi teknis, kondisi penggunaan, serta bukti pengujian yang memadai.</p>
  <h4>Poin bahasan</h4><p>Periksa model, nomor seri, versi perangkat lunak, konfigurasi manipulator, payload, EOAT, batas operasi, laporan pengujian, dan ketidakpastian ukur. Catat setiap asumsi dan perubahan yang berpengaruh pada klaim kelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Berkas penilaian risiko menghimpun bahaya, keputusan pengurangan risiko, dan bukti verifikasi aplikasi. Deklarasi pabrikan adalah klaim yang harus dicocokkan dengan dokumen teknis, bukan bukti mandiri tanpa dukungan. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri klaim ke persyaratan ISO 10218-1:2025, cocokkan hasil uji gaya tiap manipulator dengan batas 50 N bila Class I dinyatakan, lalu dokumentasikan selisih, ketidakpastian, dan tindak lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika laporan robot dua manipulator mencatat 46 N dan 49 N, simpan identitas konfigurasi serta kondisi uji untuk masing-masing hasil sebelum menyimpulkan pemenuhan batas. Latihan: susun enam kolom indeks bukti untuk berkas verifikasi.</p>
  <h4>Batas Cakupan</h4><p>Daftar pemeriksaan ini tidak menggantikan audit kesesuaian, instruksi pabrikan, atau kewajiban hukum yang berlaku. Regulasi Uni Eropa 2023/1230 berlaku mulai 20 Januari 2027; periksa penerapan yurisdiksi dan tanggalnya.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 terbit 4 Februari 2016 dan berstatus 90.92 untuk revisi masa depan ISO/AWI 15066-1. ANSI/A3 R15.06-2025 merupakan adopsi nasional AS; Part 3 untuk pengguna terbit Januari 2026.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan laporan untuk model berbeda, mengabaikan perubahan EOAT, atau menyalin angka tanpa kondisi uji membuat bukti sulit ditelusuri. Jangan memperlakukan tabel ISO/TS 15066:2016 sebagai deklarasi kelas robot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Persyaratan Fungsi Keselamatan dan Tingkat Kinerja PL/SIL</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membaca fungsi keselamatan dan persyaratan PL/SIL dalam Annex C ISO 10218-2:2025 serta menerapkannya pada rancangan aplikasi robot. Pembahasan berfokus pada pemilihan, justifikasi, dan verifikasi fungsi; penetapan akhir tetap memerlukan penilaian risiko serta pemeriksaan teks standar yang berlaku.</p>
  <details>
  <summary><h3>A. Struktur tabel fungsi keselamatan pada Annex C ISO 10218-2:2025</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengenalkan cara menafsirkan tabel Annex C tanpa menggantikan pemeriksaan terhadap dokumen standar resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah membantu pembaca menelusuri hubungan antara fungsi keselamatan, kondisi penerapan, dan tingkat kinerja yang ditentukan. Tabel Annex C dipakai sebagai rujukan teknis, bukan sebagai pengganti penilaian risiko untuk aplikasi robot tertentu.</p>
  <h4>Poin bahasan</h4><p>ISO 10218-2:2025, edisi kedua terbit 5 Februari 2025, mencakup aplikasi robot industri dan sel robot. Annex C menyajikan persyaratan fungsi keselamatan terkait PL/SIL; baca judul kolom, keterangan, dan kondisi penerapannya secara bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>PL berarti Performance Level dalam ISO 13849-1:2023, yang mengelompokkan tingkat keandalan fungsi keselamatan dari PL a sampai PL e. SIL berarti Safety Integrity Level; gunakan notasi dan hubungan PL/SIL sesuai standar yang dirujuk. (Rujukan: ISO 10218-2:2025 Annex C; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan dimulai dengan mengidentifikasi fungsi, menentukan apakah kondisi pemicunya berlaku, lalu mencatat PL atau SIL yang disyaratkan. Setelah itu, cocokkan rancangan dan bukti verifikasi terhadap standar yang relevan, bukan hanya nama fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel robot yang memiliki akses operator, tim menelusuri fungsi penghentian pelindung, mencatat kondisi akses yang relevan, lalu memeriksa tingkat PL/SIL pada entri Annex C. Latihan: buat daftar kolom yang perlu diperiksa sebelum menetapkan persyaratan fungsi penghentian untuk sel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mereproduksi tabel Annex C atau menetapkan persyaratan untuk setiap konfigurasi. Keputusan kepatuhan memerlukan salinan standar resmi, pemetaan bahaya aplikasi, serta pemeriksaan seluruh ketentuan dan pengecualian yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Penafsiran tabel terkait dengan ISO 12100:2010 untuk penilaian dan pengurangan risiko, ISO 13849-1:2023 untuk PL, serta bagian lain ISO 10218-2:2025 mengenai integrasi aplikasi dan sel robot.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah membaca angka PL/SIL tanpa memeriksa kondisi penerapan, menganggap seluruh fungsi selalu wajib, atau menyamakan tingkat kinerja yang disyaratkan dengan bukti bahwa sistem rancangan telah mencapainya.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi fungsi wajib, kondisional, dan opsional</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan fungsi yang berlaku umum dari fungsi yang bergantung pada kondisi dan fungsi tambahan berbasis risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah membangun matriks penerapan yang dapat diaudit, sehingga tim tidak menghilangkan fungsi yang diwajibkan atau memasang fungsi tambahan tanpa memahami pemicunya. Klasifikasi harus didukung teks standar dan penilaian risiko terdokumentasi.</p>
  <h4>Poin bahasan</h4><p>Fungsi wajib diterapkan ketika ketentuan standar menetapkannya untuk ruang lingkup terkait. Fungsi kondisional berlaku jika keadaan pemicu hadir; fungsi opsional dapat dipilih sebagai tindakan pengurangan risiko, tetapi pilihan itu tetap harus divalidasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat setiap fungsi dengan status penerapan, pemicu, PL/SIL yang dipersyaratkan, sumber persyaratan, dan bukti verifikasi. Istilah opsional tidak berarti boleh mengabaikan fungsi yang diwajibkan oleh analisis risiko atau ketentuan lain. (Rujukan: ISO 10218-2:2025 Annex C; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat matriks dengan satu baris per fungsi. Tandai kondisi pemicu sebagai hadir atau tidak hadir, beri rujukan sumber, lalu dokumentasikan alasan keputusan dan langkah verifikasi; tinjau ulang matriks apabila tata letak atau penggunaan berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sel dengan akses operator saat penyetelan, tim mencatat fungsi terkait akses sebagai kondisional, memeriksa pemicu pada konfigurasi nyata, dan menelusuri persyaratan Annex C. Latihan: klasifikasikan fungsi yang perlu dikaji untuk sel tanpa akses operator selama produksi otomatis.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi ini merupakan metode kerja, bukan kutipan kategori normatif yang menggantikan redaksi Annex C. Jangan menyimpulkan status wajib atau opsional hanya dari praktik industri, label produk, atau keberadaan fitur pada pengendali.</p>
  <h4>Keterkaitan</h4><p>Keputusan penerapan bermula dari ISO 12100:2010 dan diterjemahkan ke rancangan kontrol melalui ISO 13849-1:2023 atau standar relevan lainnya. ISO 10218-2:2025 memberi konteks khusus aplikasi dan sel robot.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyebut fungsi kondisional sebagai opsional tanpa menguji pemicunya, menganggap fitur bawaan robot otomatis memenuhi kebutuhan sel, serta tidak memperbarui matriks setelah perubahan proses atau akses.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Emergency Stop pada tingkat PL c atau SIL 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas tujuan dan verifikasi fungsi Emergency Stop serta tingkat kinerja yang dinyatakan dalam ruang lingkup bab ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah memastikan Emergency Stop tersedia untuk menghentikan kondisi berbahaya melalui tindakan manusia yang disengaja, serta dipahami sebagai tindakan protektif tambahan. Fungsi ini tidak menggantikan pelindung atau tindakan keselamatan otomatis.</p>
  <h4>Poin bahasan</h4><p>ISO 10218-2:2025 mencantumkan persyaratan fungsi keselamatan dalam Annex C. Untuk fungsi Emergency Stop yang dibahas di sini, acuan tingkat kinerjanya adalah PL c atau SIL 1; konfirmasi penerapan harus merujuk tabel resmi.</p>
  <h4>Definisi &amp; notasi</h4><p>Emergency Stop adalah fungsi penghentian darurat yang dimulai oleh tindakan manusia. PL c menyatakan tingkat Performance Level menurut ISO 13849-1:2023; SIL 1 menyatakan tingkat integritas keselamatan menurut standar keselamatan fungsional yang berlaku. (Rujukan: ISO 10218-2:2025 Annex C; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi mencakup lokasi dan aksesibilitas aktuator, respons penghentian, penguncian dan reset yang sesuai rancangan, serta pengujian jalur keselamatan. Catat hasil setiap uji dan pastikan reset tidak memulai ulang gerak tanpa perintah terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel latihan, operator menekan tombol Emergency Stop ketika robot bergerak tanpa beban; teknisi memeriksa respons, memastikan gerak berhenti, lalu menguji reset terpisah sebelum perintah mulai baru. Latihan: susun urutan uji penerimaan untuk tombol tersebut.</p>
  <h4>Batas Cakupan</h4><p>Nilai PL c atau SIL 1 bukan bukti otomatis bahwa seluruh rangkaian memenuhi persyaratan. Penilaian harus mencakup perangkat, logika, keluaran, pemasangan, validasi, dan kondisi aplikasi menurut standar yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Emergency Stop berhubungan dengan penilaian risiko ISO 12100:2010 dan desain bagian kontrol terkait keselamatan menurut ISO 13849-1:2023. Penempatan pelindung dan waktu akses juga dapat melibatkan ISO 13855:2010.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap Emergency Stop sebagai satu-satunya perlindungan, menggunakan reset untuk memulai gerak, atau menguji tombol tanpa memeriksa keseluruhan jalur fungsi keselamatan dan kondisi penghentian yang dihasilkan.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Protective Stop dan Enabling Device pada PL d atau SIL 2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan peran Protective Stop dan Enabling Device serta kebutuhan verifikasi pada tingkat PL d atau SIL 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah membedakan penghentian pelindung dari penghentian darurat dan menjelaskan penggunaan Enabling Device ketika tindakan operator diperlukan untuk mengizinkan gerak. Keduanya harus ditentukan berdasarkan kondisi kerja dan risiko yang dinilai.</p>
  <h4>Poin bahasan</h4><p>Dalam ruang lingkup bab ini, Protective Stop dan Enabling Device dibahas dengan acuan PL d atau SIL 2. Annex C ISO 10218-2:2025 harus diperiksa untuk memastikan kondisi penerapan dan persyaratan tepat bagi konfigurasi terkait.</p>
  <h4>Definisi &amp; notasi</h4><p>Protective Stop menghentikan gerak sebagai respons terhadap kondisi keselamatan. Enabling Device merupakan perangkat yang harus diaktifkan dengan cara yang ditentukan agar gerak tertentu diizinkan; pelepasan atau perubahan aktuasinya memicu respons keselamatan yang dirancang. (Rujukan: ISO 10218-2:2025 Annex C; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi pemicu penghentian, jenis gerak yang diizinkan, respons terhadap pelepasan perangkat, dan kondisi restart. Verifikasi fungsi pada setiap mode relevan, lalu dokumentasikan PL/SIL, rangkaian, hasil uji, serta batas penggunaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam penyetelan robot, teknisi mengaktifkan Enabling Device sambil memberi perintah gerak terbatas; saat perangkat dilepas, gerak berhenti sesuai rancangan. Latihan: tentukan tiga kondisi yang perlu diuji sebelum mode penyetelan disetujui.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan kecepatan, jenis penghentian, atau mode yang berlaku untuk semua robot. Rincian tersebut harus dicocokkan dengan standar resmi, dokumentasi produsen, penilaian risiko, serta persyaratan integrasi aplikasi.</p>
  <h4>Keterkaitan</h4><p>Rancangan fungsi bergantung pada ISO 13849-1:2023 untuk kategori dan PL, serta ISO 12100:2010 untuk pengurangan risiko. Pengaturan akses dan posisi pengaman dapat memerlukan analisis ISO 13855:2010.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan Protective Stop dengan Emergency Stop, membiarkan gerak berlanjut setelah Enabling Device dilepas, atau hanya menguji perangkat tanpa memvalidasi logika, keluaran, dan mode operasi yang terkait.</p>
  </details>
  <details>
  <summary><h3>E. Mode kecepatan tereduksi maksimum 250 mm/s dan justifikasi deviasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas batas 250 mm/s dalam konteks mode kecepatan tereduksi dan cara mendokumentasikan deviasi berdasarkan persyaratan serta risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah membantu tim menetapkan dan memverifikasi batas kecepatan pada mode tereduksi, terutama ketika personel dapat berada dekat robot. Batas angka tidak boleh diperlakukan sebagai bukti keselamatan tanpa pengendalian risiko lain.</p>
  <h4>Poin bahasan</h4><p>Mode kecepatan tereduksi maksimum 250 mm/s perlu dipahami sesuai ketentuan dan konteks standar yang berlaku. Jika konfigurasi atau persyaratan memungkinkan nilai berbeda, setiap deviasi memerlukan dasar teknis, pengendalian risiko, dan validasi terdokumentasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan tereduksi adalah batas gerak yang ditetapkan untuk mode operasi tertentu. mm/s menyatakan milimeter per sekon; deviasi berarti penyimpangan dari nilai acuan yang harus dibenarkan terhadap teks standar dan kondisi aplikasi. (Rujukan: ISO 10218-2:2025 Annex C; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kecepatan aktual dengan metode yang sesuai, bandingkan dengan batas yang berlaku, dan uji respons saat batas terlampaui. Untuk deviasi, dokumentasikan dasar standar, bahaya, asumsi, pengendalian tambahan, hasil uji, dan persetujuan teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran mode tereduksi pada sel penyetelan menunjukkan 240 mm/s, sehingga nilai itu berada 10 mm/s di bawah batas 250 mm/s. Latihan: tentukan tindakan verifikasi jika pengukuran berikutnya menunjukkan 255 mm/s.</p>
  <h4>Batas Cakupan</h4><p>Angka 250 mm/s tidak menggantikan batas yang mungkin ditentukan oleh mode, jenis robot, atau ketentuan lain. Jangan menyimpulkan bahwa nilai lebih rendah selalu aman atau bahwa deviasi dapat disetujui tanpa pemeriksaan standar.</p>
  <h4>Keterkaitan</h4><p>Kecepatan memengaruhi jarak dan waktu paparan, sehingga penilaian terkait ISO 12100:2010 dan penempatan pengaman menurut ISO 13855:2010 dapat relevan. ISO 10218-2:2025 memberi konteks integrasi aplikasi robot.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengandalkan setelan pada layar tanpa pengukuran, mengabaikan toleransi dan mode aktif, atau membenarkan deviasi hanya dengan pernyataan bahwa operator sudah berpengalaman tanpa analisis dan bukti objektif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Tiga Mode Kemampuan Aplikasi Kolaboratif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan Hand-Guided Control, Speed and Separation Monitoring, dan Power and Force Limiting sebagai kemampuan aplikasi kolaboratif serta menjelaskan perubahan terminologi pada ISO 10218 edisi 2025. Uraian ini membantu penyaringan awal, bukan pengganti penilaian risiko, validasi fungsi keselamatan, atau persyaratan hukum yang berlaku.</p>
  <details>
  <summary><h3>A. Penghapusan istilah Safety-Rated Monitored Stop berdiri sendiri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan fungsi berhenti terpantau dari tiga kemampuan aplikasi kolaboratif yang menjadi fokus bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Jelaskan mengapa Safety-Rated Monitored Stop tidak lagi diperlakukan sebagai mode aplikasi kolaboratif mandiri dalam kerangka ISO 10218 edisi 2025. Pembaca perlu memahami bahwa kondisi berhenti terpantau tetap dapat menjadi bagian dari strategi keselamatan aplikasi.</p>
  <h4>Poin bahasan</h4><p>ISO 10218-2:2025 menyerap materi kolaboratif ISO/TS 15066:2016 dan menguraikan aplikasi kolaboratif melalui kemampuan seperti HGC, SSM, serta PFL. Berhenti terpantau merupakan fungsi atau kondisi keselamatan, bukan kategori kolaborasi keempat yang setara.</p>
  <h4>Definisi &amp; notasi</h4><p>Safety-Rated Monitored Stop berarti keadaan ketika gerak robot berhenti dan penghentian dipantau oleh fungsi keselamatan yang sesuai. HGC adalah kendali terpandu tangan, SSM adalah pemantauan kecepatan dan jarak pisah, sedangkan PFL membatasi daya dan gaya kontak. (Rujukan: ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus pemilihan mode yang menggantikan penilaian risiko. Identifikasi tugas, bahaya, akses manusia, dan kondisi berhenti; tentukan fungsi keselamatan yang diperlukan; lalu verifikasi tingkat kinerja atau SIL yang berlaku serta validasi sistem terintegrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada stasiun pemuatan, operator membuka pintu, robot berhenti, dan sensor memantau keadaan berhenti sebelum akses diizinkan. Keadaan tersebut mendukung keselamatan akses, tetapi tidak dengan sendirinya menjadikan tugas sebagai aplikasi kolaboratif HGC, SSM, atau PFL. Latihan: klasifikasikan fungsi berhenti pada stasiun ini dan sebutkan dua informasi yang harus diperiksa sebelum operator masuk.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menyatakan bahwa fungsi berhenti terpantau dihapus dari sistem robot atau tidak lagi diperlukan. Persyaratan implementasi bergantung pada desain, penilaian risiko, edisi standar yang diadopsi, dan aturan yurisdiksi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 menetapkan persyaratan keselamatan untuk robot industri, sedangkan ISO 10218-2:2025 mencakup aplikasi dan sel robot. ISO 12100:2010 menjadi dasar umum penilaian risiko dan pengurangan risiko pada mesin.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyimpulkan bahwa setiap robot yang berhenti aman otomatis memenuhi kolaborasi. Kesalahan lain ialah mengabaikan validasi rangkaian keselamatan, kondisi akses, atau interaksi antara robot, perkakas, benda kerja, dan manusia.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik aplikasi Hand-Guided Control (HGC)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kendali gerak robot secara langsung oleh operator melalui perangkat pemandu yang dirancang untuk tugas tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Uraikan ciri HGC, kondisi penggunaannya, dan kebutuhan pengendalian yang tetap berlaku ketika operator memandu robot. Pembaca dapat membedakan gerak yang sengaja diarahkan operator dari gerak otomatis yang berlangsung tanpa kendali langsung tersebut.</p>
  <h4>Poin bahasan</h4><p>HGC sesuai untuk tugas seperti mengajari lintasan atau memandu benda kerja dengan tangan melalui perangkat kendali yang disediakan. Evaluasi mencakup ergonomi, kendali kecepatan, fungsi berhenti, akses area, massa yang digerakkan, serta risiko jepit dan benturan.</p>
  <h4>Definisi &amp; notasi</h4><p>HGC adalah kemampuan aplikasi ketika operator mengendalikan gerak robot secara langsung melalui perangkat pemandu yang sesuai. v_g menyatakan kecepatan pemanduan, sedangkan m_R dan m_payload+EOAT masing-masing menyatakan massa robot dan massa payload beserta end effector. (Rujukan: ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada satu batas kecepatan universal yang dapat menggantikan penilaian risiko. Tetapkan batas v_g berdasarkan tugas dan paparan; uji perangkat pemandu, penghentian, dan pemulihan; lalu validasi respons sistem pada lintasan serta konfigurasi perkakas yang digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator memandu robot untuk menyelaraskan panel 4 kg ke jig, menggunakan perangkat pemandu dan batas kecepatan 100 mm/s yang telah ditetapkan melalui penilaian risiko. Sebelum produksi, tim menguji berhenti saat kendali dilepas dan memastikan panel tidak menjepit tangan pada jig. Latihan: buat daftar tiga titik lintasan yang perlu diuji untuk tugas pemasangan panel tersebut.</p>
  <h4>Batas Cakupan</h4><p>HGC tidak berarti operator boleh menyentuh sembarang bagian robot atau benda kerja pada semua kondisi. Kelayakan bergantung pada desain perangkat kendali, risiko kontak, respons keselamatan, lingkungan, dan validasi aplikasi lengkap.</p>
  <h4>Keterkaitan</h4><p>Gunakan prinsip ISO 12100:2010 untuk mengidentifikasi bahaya tugas dan menerapkan pengurangan risiko. ISO 10218-2:2025 memberi kerangka bagi integrasi aplikasi robot, sementara ISO 13849-1:2023 membantu merancang bagian sistem kendali terkait keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tombol pemandu sebagai satu-satunya perlindungan, menetapkan kecepatan tanpa menilai paparan, atau mengabaikan benda kerja merupakan kekeliruan. Massa dan bentuk perkakas dapat mengubah konsekuensi kontak meskipun robot bergerak lambat.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik aplikasi Speed and Separation Monitoring (SSM)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemantauan jarak manusia dan robot, termasuk respons keselamatan saat pemisahan berkurang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terangkan prinsip SSM: sistem memantau pemisahan manusia dan robot, lalu mengendalikan gerak agar jarak aman dipertahankan. Pembaca juga mengenali pengaruh kecepatan pendekatan, waktu respons, jarak henti, dan ketidakpastian pengukuran.</p>
  <h4>Poin bahasan</h4><p>Rancangan SSM mempertimbangkan kecepatan manusia dan robot, keterlambatan sensor serta kendali, jarak pengereman, resolusi alat deteksi, dan geometri sel. ISO 13855:2010 memberi prinsip penempatan pengaman terkait kecepatan pendekatan bagian tubuh manusia.</p>
  <h4>Definisi &amp; notasi</h4><p>S_p adalah jarak pisah perlindungan, v_h kecepatan pendekatan manusia, T_r waktu tanggap sistem, T_s waktu henti robot, dan C tambahan untuk faktor seperti jangkauan atau ketidakpastian. Nilai harus ditentukan sesuai konfigurasi dan metode validasi. (Rujukan: ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bentuk konseptual S_p = S_h + S_r + C, dengan S_h sebagai perpindahan manusia selama respons dan S_r sebagai perpindahan robot hingga berhenti. Ukur waktu aktual, periksa skenario pendekatan, lalu validasi cakupan deteksi dan respons penghentian.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam rancangan studi kasus, v_h = 1,6 m/s, T_r = 0,08 s, T_s = 0,22 s, dan margin C = 850 mm untuk resolusi scanner standar. Jarak dan respons akhir harus divalidasi pada instalasi; angka ini bukan jaminan universal. Latihan: jelaskan mengapa pengurangan T_r saja belum membuktikan bahwa SSM aman.</p>
  <h4>Batas Cakupan</h4><p>Contoh angka tidak menetapkan jarak minimum untuk semua sel. Kecepatan robot, profil perlambatan, lokasi scanner, kemungkinan manusia menjangkau area, serta kondisi permukaan dan beban dapat mengubah hasil analisis.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 berkaitan dengan posisi pengaman terhadap kecepatan pendekatan tubuh manusia. ISO 10218-2:2025 mencakup aplikasi robot dan sel, sedangkan ISO 12100:2010 mengarahkan proses penilaian serta pengurangan risiko keseluruhan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai jarak nominal scanner tanpa memperhitungkan waktu henti terukur, atau menganggap batas medan deteksi selalu sama dengan jarak perlindungan. Validasi perlu mencakup gerak manusia dan robot yang relevan.</p>
  </details>
  <details>
  <summary><h3>D. Karakteristik aplikasi Power and Force Limiting (PFL)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengulas pembatasan daya dan gaya serta pentingnya mengendalikan konsekuensi kontak manusia dengan robot atau benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Jelaskan cara PFL mengurangi risiko kontak dengan membatasi parameter gerak dan gaya sesuai penilaian risiko. Pembaca memahami bahwa batas biomekanik merupakan acuan evaluasi, bukan izin untuk mengabaikan bahaya jepit atau geometri perkakas.</p>
  <h4>Poin bahasan</h4><p>Evaluasi PFL mencakup kontak kuasi-statik dan transien, lokasi tubuh, bentuk permukaan, energi gerak, massa efektif, serta kemungkinan terjepit. ISO 10218-2:2025 memuat Annex M tentang tabel biomekanik dan Annex N tentang metode pengukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah gaya kontak, A luas kontak, dan p = F/A tekanan. Annex M mencantumkan wajah atau rahang 65 N dan 110 N/cm², dahi 130 N dan 130 N/cm², serta perut 110 N dan 140 N/cm². (Rujukan: ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan gaya dan tekanan terukur dengan nilai wilayah tubuh yang relevan, untuk kondisi kuasi-statik maupun transien. Pengali transien 2× hanya berlaku pada wilayah di luar kepala, wajah, dan leher depan; gunakan metode ukur yang sesuai dan validasi konfigurasi aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bantalan jari telunjuk, acuan yang dicantumkan ialah 140 N dan 300 N/cm². Bila gaya uji 120 N tersebar pada 0,5 cm², tekanannya 240 N/cm², sehingga kedua angka berada di bawah acuan tersebut, tanpa meniadakan penilaian risiko lain. Latihan: hitung tekanan bila gaya 100 N bekerja pada luas 0,4 cm² dan bandingkan dengan acuan tekanan bantalan jari.</p>
  <h4>Batas Cakupan</h4><p>Nilai biomekanik tidak menjamin bebas cedera dan tidak menggantikan evaluasi seluruh bahaya. Gaya, tekanan, bentuk kontak, bagian tubuh, serta kondisi kontak harus dinilai; kontak dengan tepi tajam atau titik jepit memerlukan perhatian khusus.</p>
  <h4>Keterkaitan</h4><p>Annex M ISO 10218-2:2025 memuat acuan biomekanik, sedangkan Annex N membahas metode ukur. ISO/TS 15066:2016 menjadi sumber terdahulu untuk batas kontak, dan ISO 12100:2010 tetap mendasari penilaian risiko.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerapkan pengali transien 2× pada kepala, wajah, atau leher depan. Jangan pula membandingkan gaya saja sambil mengabaikan tekanan, lokasi kontak, benda kerja, atau hasil pengukuran pada konfigurasi robot yang sebenarnya.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan mode kolaborasi berdasarkan profil tugas pabrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan cara membandingkan HGC, SSM, dan PFL menurut karakter tugas tanpa menganggap satu mode selalu paling aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bantu tim memilih kemampuan aplikasi yang sesuai dengan cara kerja, paparan manusia, frekuensi interaksi, dan karakter kontak. Matriks berfungsi sebagai penyaringan awal; keputusan akhir harus didukung penilaian risiko dan validasi sistem.</p>
  <h4>Poin bahasan</h4><p>HGC cocok untuk gerak yang dipandu langsung, SSM untuk tugas dengan pemisahan yang dipantau, dan PFL ketika kontak berpotensi terjadi tetapi perlu dibatasi. Tugas campuran dapat memerlukan beberapa kemampuan dan fungsi keselamatan pada tahap berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil tugas mencatat siapa yang hadir, kapan manusia mendekat, gerak yang dilakukan, benda yang dibawa, dan kemungkinan kontak. Matriks mencocokkan profil itu dengan HGC, SSM, atau PFL, bukan memberi sertifikasi keselamatan secara otomatis. (Rujukan: ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat bahaya dan tahapan kerja; nilai paparan serta konsekuensi; saring kemampuan yang sesuai; tentukan fungsi keselamatan dan tingkat kinerja atau SIL yang diperlukan; kemudian uji dan validasi. Annex C ISO 10218-2:2025 membahas PL dan SIL.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini perakitan, teknisi mengajari lintasan dengan HGC, kemudian produksi berlangsung dengan SSM karena operator sesekali mendekati sel. Pengambilan komponen yang memungkinkan kontak dapat memerlukan evaluasi PFL. Latihan: pilih kemampuan awal untuk inspeksi yang mengharuskan operator mendekati robot berulang kali dan sebutkan dua data yang perlu diukur.</p>
  <h4>Batas Cakupan</h4><p>Matriks tidak menggantikan desain pelindung, analisis seluruh sel, pemeriksaan perangkat lunak, atau validasi. Beban, perkakas, perubahan produk, dan tata letak dapat mengubah risiko, sehingga pemilihan harus ditinjau kembali setelah perubahan.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 mencakup robot industri dan ISO 10218-2:2025 mencakup aplikasi serta sel robot. ISO 13849-1:2023 menetapkan prinsip desain bagian kendali terkait keselamatan, termasuk PL a–e dan kategori B–4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan label cobot sebagai bukti bahwa seluruh aplikasi aman merupakan kekeliruan. Pemilihan mode juga tidak boleh hanya berdasarkan kecepatan atau harga sensor tanpa menilai bahaya, validasi, dan kondisi produksi yang sebenarnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penilaian Risiko Aplikasi Robot Kolaboratif (ISO 12100)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan penilaian risiko aplikasi robot kolaboratif berdasarkan prinsip ISO 12100:2010, dari penetapan batas mesin hingga evaluasi risiko sisa. Pembahasan memberi konteks standar robot dan keselamatan terkait, tetapi bukan pengganti standar lengkap, validasi teknis, atau penilaian oleh personel kompeten.</p>
  <details>
  <summary><h3>A. Penetapan batas ruang, waktu siklus, dan tugas manusia-robot</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mendefinisikan penggunaan yang dimaksudkan, batas fisik, serta pola interaksi manusia dan robot sebelum bahaya dinilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tetapkan batas aplikasi secara terdokumentasi agar semua bahaya dinilai terhadap penggunaan yang dimaksudkan dan penyalahgunaan yang dapat diperkirakan. Catat siapa yang bekerja, tugas setiap pihak, kondisi operasi, lingkungan, masa pakai, serta kegiatan pembersihan, penyetelan, dan perawatan.</p>
  <h4>Poin bahasan</h4><p>Petakan jangkauan robot, ruang kerja operator, zona transfer benda, akses perawatan, dan batas sel. Uraikan urutan siklus, waktu tunggu, mode otomatis atau manual, frekuensi interaksi, serta kondisi seperti pergantian sif, gangguan proses, dan pemulihan setelah berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas aplikasi mencakup ruang, waktu, penggunaan, dan lingkungan. Catat waktu siklus t_c dalam sekon, jangkauan dalam milimeter, serta tugas operator dan robot sebagai urutan tindakan. Nyatakan antarmuka, sumber energi, batas beban, dan asumsi operasi secara jelas. (Rujukan: ISO 12100:2010; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat sketsa berskala, daftar mode operasi, lalu cocokkan setiap tugas dengan pelaku dan lokasi. Untuk siklus berulang, hitung t_c = jumlah durasi tahap; dokumentasikan pula waktu paparan aktual, jeda, dan variasi terburuk yang masih dapat diperkirakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel pemuatan memiliki siklus 18 s: robot mengambil benda selama 7 s, operator memasang komponen selama 6 s, dan pemeriksaan bersama berlangsung 5 s. Catat batas akses dan mode yang berlaku. Latihan: petakan tugas operator dan robot pada siklus 24 s dengan pergantian benda setiap 20 siklus.</p>
  <h4>Batas Cakupan</h4><p>Penetapan batas bukan bukti bahwa aplikasi aman dan tidak menetapkan jarak pengaman secara otomatis. Hasilnya bergantung pada konfigurasi aktual, prosedur kerja, variasi benda, kemampuan operator, serta kondisi abnormal yang dapat diperkirakan secara wajar.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 menyediakan kerangka batas mesin, identifikasi bahaya, estimasi risiko, dan pengurangan risiko. ISO 10218-2:2025 membahas aplikasi serta sel robot industri; persyaratan yang relevan harus diperiksa pada naskah resmi sesuai konfigurasi dan yurisdiksi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah hanya menggambar jangkauan lengan, mengabaikan EOAT, benda yang dibawa, dan ruang perawatan. Batas yang hanya mewakili operasi normal juga melewatkan akses saat pengisian ulang, pembersihan, pengajaran, atau pemulihan gangguan.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi bahaya terpadu: lengan robot, EOAT, dan benda kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menemukan bahaya dari seluruh rantai mekanis dan proses, bukan hanya dari lengan robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Susun inventaris bahaya untuk setiap mode dan tahap tugas dengan memperhatikan robot, alat ujung lengan atau EOAT, benda kerja, perlengkapan, dan antarmuka. Identifikasi sumber bahaya serta situasi yang memungkinkan seseorang terpapar sebelum menentukan pengendalian.</p>
  <h4>Poin bahasan</h4><p>Periksa benturan, terjepit, tertusuk, terpotong, tertarik, benda jatuh, tepi tajam, permukaan panas, listrik, kebisingan, dan gerak tak terduga. Tinjau juga kehilangan cengkeraman, kegagalan sensor, perubahan tekanan pneumatik, serta bentuk benda yang berubah selama proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Bahaya adalah sumber potensi cedera atau gangguan kesehatan; situasi berbahaya terjadi ketika seseorang terpapar bahaya. Catat bahaya, tugas, lokasi, mode operasi, mekanisme pemicu, orang yang terpapar, dan akibat yang mungkin dalam satu register terlacak. (Rujukan: ISO 12100:2010; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri setiap tahap kerja menggunakan daftar periksa mekanis, elektris, termal, dan ergonomis. Untuk tiap bahaya, tulis rangkaian sumber, kejadian pemicu, paparan, dan akibat; verifikasi melalui inspeksi, data komponen, pengujian, serta konsultasi pekerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Gripper dua jari membawa pelat baja 1,8 kg dengan tepi bersudut; bahaya mencakup jepitan pada rahang, luka pada tepi, dan pelat jatuh saat tekanan hilang. Latihan: buat tiga rangkaian bahaya untuk gripper vakum yang memindahkan botol kaca.</p>
  <h4>Batas Cakupan</h4><p>Identifikasi tidak membuktikan bahwa gaya kontak berada di bawah batas biomekanik, dan daftar bahaya umum tidak menggantikan pemeriksaan aplikasi. Evaluasi perlu mencakup akses manusia, bentuk kontak yang mungkin, parameter robot, serta kondisi kegagalan yang relevan.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 menetapkan persyaratan keselamatan untuk robot industri, sedangkan ISO 10218-2:2025 mencakup aplikasi dan sel robot. ISO/TS 15066:2016 memberi konteks robot kolaboratif; edisi 2025 Part 2 menyerap isi kolaboratif tersebut.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menilai gaya lengan tanpa mempertimbangkan massa, kekakuan, bentuk, dan titik kontak EOAT atau benda. Bahaya yang tidak tampak saat robot diam, seperti pelepasan benda atau gerak setelah kehilangan cengkeraman, juga kerap terlewat.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi tingkat keparahan, frekuensi paparan, dan peluang hindar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkirakan risiko secara konsisten dengan mempertimbangkan akibat, paparan, dan kemungkinan menghindari bahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Perkirakan risiko setiap situasi berbahaya sebelum dan sesudah pengendalian, menggunakan bukti serta asumsi yang tertulis. Nilai tingkat keparahan cedera, frekuensi dan durasi paparan, kemungkinan kejadian berbahaya, serta peluang orang menghindar atau membatasi akibatnya.</p>
  <h4>Poin bahasan</h4><p>Keparahan dipengaruhi bagian tubuh, energi, geometri, dan jenis kontak; paparan dipengaruhi frekuensi serta durasi akses. Pertimbangkan visibilitas, kecepatan gerak, ruang menghindar, reaksi operator, dan apakah tugas membuat orang terhalang atau tidak dapat menjauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan S untuk keparahan, F untuk frekuensi atau durasi paparan, P untuk peluang kejadian berbahaya, dan A untuk peluang menghindar. Notasi tersebut membantu menyusun penilaian kualitatif; nilainya bukan satuan universal dan tidak boleh dianggap probabilitas terukur tanpa dasar. (Rujukan: ISO 12100:2010; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks atau metode terdokumentasi yang sesuai, bukan hasil perkalian angka ordinal seolah-olah kuantitatif. Nilai tiap faktor dengan alasan, bukti, dan skenario terburuk yang masuk akal; lakukan peninjauan lintas fungsi dan catat ketidakpastian yang memengaruhi keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator mengambil benda tiap 12 s di dekat titik jepit yang tidak terlihat dari posisi kerja; cedera tangan dapat berat dan kesempatan menghindar terbatas. Latihan: nilai ulang situasi itu bila pemuatan diubah menjadi satu kali setiap 90 s dan titik kontak terlihat.</p>
  <h4>Batas Cakupan</h4><p>Estimasi risiko bukan pengukuran gaya kontak dan tidak menetapkan batas aman universal. Kategori matriks bergantung pada metode yang dipilih; bila hasil berdekatan dengan ambang keputusan, ketidakpastian, variasi pekerja, dan bukti pengujian perlu ditelaah.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 menjadi dasar penilaian risiko mesin. ISO 13849-1:2023 membantu merancang bagian sistem kontrol terkait keselamatan dengan tingkat kinerja PL a sampai e dan kategori B sampai 4, bila fungsi kontrol keselamatan diperlukan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap kolaborasi atau kecepatan rendah otomatis berarti risiko rendah. Penilai juga kerap memberi angka tanpa alasan, mengabaikan paparan saat mengatasi gangguan, atau menyamakan tingkat kinerja kontrol dengan keseluruhan risiko aplikasi.</p>
  </details>
  <details>
  <summary><h3>D. Hierarki pengurangan risiko tiga langkah: desain, pengaman, informasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan urutan pengurangan risiko ISO 12100 secara berjenjang, bukan mengandalkan prosedur sebagai pengganti desain aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kurangi risiko dengan urutan prioritas yang menempatkan desain aman secara inheren terlebih dahulu, diikuti pengaman dan tindakan perlindungan, lalu informasi penggunaan. Dokumentasikan alasan pemilihan tiap langkah dan risiko yang masih tersisa setelah penerapan.</p>
  <h4>Poin bahasan</h4><p>Langkah desain dapat mengurangi gaya, energi, tepi tajam, atau kebutuhan akses. Pengaman dapat berupa pelindung, perangkat pelindung, atau fungsi keselamatan tervalidasi. Informasi mencakup prosedur, pelatihan, peringatan, dan batas penggunaan yang dipahami pengguna.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan risiko tiga langkah berarti desain aman, pengamanan beserta tindakan perlindungan tambahan, kemudian informasi penggunaan. PL adalah tingkat kinerja fungsi keselamatan menurut ISO 13849-1:2023; pemilihannya mengikuti penilaian dan desain fungsi, bukan label umum untuk seluruh robot. (Rujukan: ISO 12100:2010; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan langkah desain dan periksa risiko yang tersisa; tambahkan pengaman bila perlu, lalu nilai ulang. Tentukan PLr untuk fungsi kontrol terkait keselamatan melalui metode yang berlaku, rancang dan validasi fungsi, kemudian lengkapi informasi penggunaan tanpa mengurangi prioritas desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pemasangan konektor, teknisi mengganti ujung logam tajam dengan ujung membulat, memasang pemantau kecepatan dan pemisahan yang tervalidasi, lalu menetapkan prosedur akses. Latihan: urutkan tiga tindakan pengurangan risiko untuk titik jepit pada alat penjepit pneumatik.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan teknologi pengaman, jarak, dan tingkat kinerja membutuhkan data serta validasi untuk aplikasi tertentu. Informasi dan pelatihan tidak dapat mengimbangi risiko yang seharusnya dikurangi melalui desain atau pengamanan yang layak.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 membahas penempatan pengaman terkait kecepatan pendekatan bagian tubuh. ISO 10218-2:2025 mencakup aplikasi robot; Annex C membahas PL dan SIL. Terapkan persyaratan sesuai fungsi, edisi standar, dan yurisdiksi yang berlaku.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memulai dari tanda peringatan, memilih scanner tanpa menilai akses, atau menyebut robot kolaboratif sebagai pengaman. Komponen bersertifikat juga tidak otomatis menjadikan fungsi keselamatan aplikasi tervalidasi atau memadai.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi risiko sisa dan kriteria keberterimaan keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memverifikasi risiko setelah pengendalian dan memastikan dasar keberterimaan dinyatakan secara transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pastikan pengendalian yang dipilih menurunkan risiko tanpa menimbulkan bahaya baru, serta tentukan apakah risiko sisa dapat diterima menurut kriteria yang telah ditetapkan. Catat bukti pengujian, batas penggunaan, asumsi, dan keputusan yang disetujui pihak bertanggung jawab.</p>
  <h4>Poin bahasan</h4><p>Periksa fungsi keselamatan, waktu henti, gaya atau tekanan kontak bila relevan, akses tersisa, dan perilaku setelah kegagalan. Untuk kontak kolaboratif, perhatikan lokasi tubuh dan jenis kontak; jangan memindahkan nilai biomekanik antarbagiannya tanpa dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Risiko sisa ialah risiko yang masih ada setelah tindakan pengurangan diterapkan. Keberterimaan ditetapkan berdasarkan persyaratan hukum, standar yang berlaku, kriteria organisasi, serta bukti bahwa pengendalian telah efektif dan risiko tidak dapat dikurangi lebih lanjut secara layak. (Rujukan: ISO 12100:2010; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ulangi estimasi untuk setiap bahaya, verifikasi pengendalian dalam kondisi terburuk yang relevan, dan bandingkan hasil dengan kriteria terdokumentasi. Catat metode, instrumen, konfigurasi, hasil, ketidakpastian, serta keputusan; perbaiki rancangan bila bukti menunjukkan risiko belum memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kontak pada dahi, Annex M ISO 10218-2:2025 mencantumkan 130 N dan 130 N/cm²; hasil ukur aplikasi harus dibandingkan dengan metode serta kondisi kontak yang sesuai. Latihan: tentukan data yang perlu direkam untuk menilai kontak pada lengan atas.</p>
  <h4>Batas Cakupan</h4><p>Nilai biomekanik bukan sasaran desain yang membenarkan kontak pada setiap keadaan, dan tidak menggantikan penilaian risiko. Pengukuran harus menggunakan metode, kondisi kontak, instrumen, dan interpretasi yang sesuai dengan sumber standar resmi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 memuat Annex M untuk tabel biomekanik dan Annex N untuk metode pengukuran. ISO/TS 15066:2016 diterbitkan 4 Februari 2016; status 90.92 menunjukkan revisi masa depan ISO/AWI 15066-1 dalam pengembangan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyatakan risiko dapat diterima hanya karena satu angka gaya berada di bawah suatu nilai. Nilai puncak, distribusi tekanan, lokasi kontak, kondisi kuasi-statik atau transien, serta ketidakpastian pengukuran turut menentukan interpretasi.</p>
  </details>
  <details>
  <summary><h3>F. Kewajiban re-asesmen saat penggantian gripper, benda kerja, atau rute</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjaga validitas penilaian ketika perubahan konfigurasi mengubah bahaya, paparan, atau kinerja pengendalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pastikan perubahan komponen atau lintasan memicu peninjauan yang proporsional terhadap dampaknya. Re-asesmen menentukan apakah batas aplikasi, identifikasi bahaya, estimasi risiko, fungsi keselamatan, pengukuran, dan instruksi perlu diperbarui sebelum sistem digunakan kembali.</p>
  <h4>Poin bahasan</h4><p>Perubahan gripper dapat mengubah massa, kekakuan, tepi, dan titik kontak; perubahan benda kerja dapat mengubah bentuk, pusat massa, atau cengkeraman. Perubahan rute memengaruhi jarak dari manusia, titik jepit, waktu siklus, dan cakupan sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Re-asesmen ialah penilaian ulang yang dipicu perubahan atau bukti baru. Catat konfigurasi lama dan baru, versi program, massa payload, parameter gerak, perangkat pengaman, hasil validasi, serta persetujuan pihak berwenang agar perubahan dapat ditelusuri. (Rujukan: ISO 12100:2010; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengendalian perubahan: deskripsikan perubahan, identifikasi bahaya terdampak, perbarui estimasi risiko, verifikasi fungsi keselamatan, dan uji kondisi relevan. Batasi operasi sampai tinjauan dan validasi yang diperlukan selesai, lalu revisi dokumen serta pelatihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Gripper baru menambah panjang 35 mm dan massa 0,7 kg; rute yang sama kini melewati 60 mm lebih dekat ke meja operator. Latihan: susun pemeriksaan sebelum penggunaan ulang setelah benda kerja diganti dari balok plastik menjadi komponen baja bertepi tajam.</p>
  <h4>Batas Cakupan</h4><p>Besarnya re-asesmen mengikuti dampak perubahan dan aturan yang berlaku; penggantian yang tampak setara belum tentu identik secara keselamatan. Penilaian perlu mencakup perangkat keras, perangkat lunak, parameter, proses, serta interaksi dengan manusia.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 terbit 5 Februari 2025 dan mencakup robot industri, termasuk Class I dan Class II, uji gaya 50 N, serta keamanan siber keselamatan. Perubahan terkait fungsi kontrol atau konfigurasi menuntut tinjauan sesuai standar relevan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap penggantian gripper setara tidak memerlukan pemeriksaan atau hanya memperbarui daftar suku cadang. Perubahan rute juga dapat membatalkan asumsi pemisahan, cakupan pemindai, waktu henti, dan validasi sebelumnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Dasar Biomekanika Kontak Manusia dan Robot</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan konsep biomekanika yang membantu memahami gaya dan tekanan saat manusia bersentuhan dengan robot, baik dalam kontak kuasi-statik maupun tumbukan. Pembahasan memperkenalkan prinsip dan nilai rujukan standar, bukan pengganti penilaian risiko, pengujian aplikasi, atau verifikasi keselamatan oleh pihak kompeten.</p>
  <details>
  <summary><h3>A. Perbedaan fisika kontak kuasi-statik (jepit) dan transien (tumbukan)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan kontak yang berlangsung dengan penekanan berkelanjutan dari kontak singkat akibat tumbukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat membedakan jepitan kuasi-statik dari tumbukan transien berdasarkan durasi, deformasi, gaya, dan kemungkinan pelepasan tubuh. Pembedaan ini diperlukan untuk memilih skenario evaluasi kontak yang relevan dalam penilaian risiko aplikasi robot.</p>
  <h4>Poin bahasan</h4><p>Jepitan dapat mempertahankan gaya ketika anggota tubuh terhimpit antara robot dan struktur. Tumbukan berlangsung singkat, dengan perubahan momentum dan puncak gaya yang dapat terjadi sebelum sistem sempat berhenti atau menarik diri.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontak kuasi-statik adalah penekanan yang dipertahankan, sedangkan kontak transien adalah tumbukan singkat. F adalah gaya kontak dalam newton, Δt durasi kontak dalam sekon, dan J impuls dalam N·s; klasifikasi harus mengikuti kondisi aplikasi dan metode ukur. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Impuls dapat dihitung dengan J = ∫F(t)dt, atau diperkirakan sebagai F rata-rata × Δt. Identifikasi titik jepit, arah gerak, kemungkinan pelepasan, serta kurva gaya-waktu; jangan menyimpulkan risiko hanya dari satu nilai gaya puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gaya rata-rata 80 N berlangsung 0,20 s, impulsnya 16 N·s; robot yang menahan tangan pada 80 N selama beberapa detik merupakan skenario berbeda karena tekanan berlanjut. Latihan: klasifikasikan kontak saat lengan robot menekan telapak selama 1,5 s tanpa pelepasan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan batas aman universal atau menggantikan pengukuran sesuai prosedur standar. Variasi lokasi tubuh, geometri, kekakuan, postur, dan kondisi kontak membuat hasil satu skenario tidak otomatis berlaku pada skenario lainnya.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 memuat batas biomekanik kuasi-statik dan transien pada tabel A.2 untuk 12 wilayah tubuh dan 29 area. ISO 10218-2:2025 menyerap materi kolaboratif tersebut dalam Annex M dan menyediakan metode ukur pada Annex N.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap tumbukan selalu lebih berbahaya atau jepitan selalu lebih ringan. Durasi, energi, lokasi anatomi, luas kontak, dan kemampuan tubuh terlepas berinteraksi; evaluasi harus mempertimbangkan seluruh kondisi yang dapat diperkirakan.</p>
  </details>
  <details>
  <summary><h3>B. Konsep massa efektif sistem dan energi kinetik pada momen tumbukan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan hubungan gerak robot, massa efektif, dan energi kinetik saat terjadi tumbukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami mengapa massa robot pada titik kontak tidak selalu sama dengan massa totalnya. Tujuannya ialah menafsirkan perkiraan energi gerak secara benar, tanpa menjadikan perhitungan sederhana sebagai bukti tunggal bahwa tumbukan aman.</p>
  <h4>Poin bahasan</h4><p>Massa efektif bergantung pada konfigurasi mekanisme, arah gerak, titik kontak, dan dinamika pengendali. Payload serta perkakas ujung dapat memengaruhi gerak, tetapi pengaruhnya harus dimodelkan sesuai sistem, bukan ditambahkan secara sembarang ke setiap arah.</p>
  <h4>Definisi &amp; notasi</h4><p>m_eff adalah massa efektif yang tampak pada arah kontak, v_rel kecepatan relatif sebelum kontak, dan E_k energi kinetik translasi pendekatan. Untuk dua benda bergerak bebas pada satu sumbu, massa reduksi m_R = m₁m₂/(m₁ + m₂). (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan energi translasi ialah E_k = 1/2 m_eff v_rel². Tentukan arah kontak dan konfigurasi, peroleh massa efektif dari model atau pengukuran yang tervalidasi, lalu hitung energi; energi rotasi, kontrol, dan deformasi memerlukan pertimbangan tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m_eff = 4 kg dan v_rel = 0,5 m/s, energi translasi pendekatan adalah 0,5 J. Nilai itu bukan batas cedera karena pembagian energi, luas kontak, dan waktu henti belum diperhitungkan. Latihan: hitung energi untuk m_eff 6 kg pada 0,4 m/s.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini merupakan model sederhana, bukan metode sertifikasi atau penilaian jaringan biologis. Robot berartikulasi dapat memiliki massa efektif yang berbeda menurut arah dan pose; nilai perlu ditetapkan untuk titik serta kondisi yang diuji.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 Annex N membahas metode pengukuran, sedangkan Annex M memuat rujukan biomekanik. Penilaian risiko mengikuti ISO 12100:2010; pengendalian fungsi keselamatan juga memerlukan rancangan dan validasi sistem kontrol yang sesuai.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan massa efektif dengan massa nominal robot atau menganggap energi kinetik menentukan gaya puncak secara langsung. Respons kontak juga bergantung pada kekakuan, redaman, geometri, kendali, dan kondisi tubuh yang terkena.</p>
  </details>
  <details>
  <summary><h3>C. Ambang awal nyeri (onset of pain) versus batas cedera jaringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan persepsi nyeri dari kemungkinan cedera dan menjelaskan cara membaca nilai biomekanik sebagai rujukan terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan bahwa rasa nyeri dan cedera jaringan merupakan hasil biologis yang berbeda. Nilai ambang tidak menjamin setiap individu bebas dari rasa sakit atau cedera pada kondisi kontak tertentu.</p>
  <h4>Poin bahasan</h4><p>Respons manusia bervariasi menurut individu, lokasi anatomi, kesehatan, postur, dan karakter kontak. Tabel biomekanik memberi nilai rujukan untuk evaluasi, bukan jaminan keselamatan untuk setiap orang, durasi, atau konfigurasi robot.</p>
  <h4>Definisi &amp; notasi</h4><p>Onset of pain berarti awal persepsi nyeri dalam kondisi pengujian tertentu; batas cedera merujuk pada kriteria risiko kerusakan jaringan yang digunakan sumber rujukan. F menyatakan gaya, sedangkan tekanan dinyatakan sebagai gaya per luas kontak. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pengukuran gaya dan tekanan dengan nilai untuk wilayah tubuh serta jenis kontak yang sesuai. Catat metode, lokasi, geometri, dan ketidakpastian; gunakan hasil sebagai bagian penilaian risiko, bukan sebagai izin untuk menargetkan ambang nyeri.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk wajah atau rahang, nilai rujukan Annex M yang disebutkan ialah 65 N dan 110 N/cm²; angka itu tidak boleh dipindahkan ke dahi atau digunakan sebagai jaminan bebas cedera. Latihan: jelaskan mengapa gaya terukur saja belum cukup untuk menilai kontak rahang.</p>
  <h4>Batas Cakupan</h4><p>Nilai tabel tidak menggambarkan seluruh populasi ataupun semua bentuk paparan. Penjelasan ini tidak mendiagnosis cedera, menetapkan batas klinis, atau menggantikan penilaian profesional terhadap kondisi individu dan bahaya spesifik di tempat kerja.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 tabel A.2 menyajikan batas kuasi-statik dan transien; ISO 10218-2:2025 Annex M memuat tabel biomekanik. Penggunaannya perlu dipadukan dengan penilaian risiko ISO 12100:2010 dan langkah pengurangan risiko yang sesuai.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut nilai gaya sebagai ambang nyeri universal atau menyamakan nyeri dengan cedera. Pengali transien 2× hanya berlaku untuk wilayah di luar kepala, wajah, dan leher depan, bukan untuk semua bagian tubuh.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh luas permukaan kontak terhadap konsentrasi tekanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana luas dan bentuk bidang kontak memengaruhi tekanan lokal pada tubuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan rata-rata secara sederhana dan memahami keterbatasannya. Pemahaman ini membantu membandingkan kontak dengan luas berbeda tanpa mengabaikan distribusi tekanan lokal dan anatomi.</p>
  <h4>Poin bahasan</h4><p>Untuk gaya yang sama, luas kontak lebih kecil umumnya menghasilkan tekanan rata-rata lebih besar. Namun, tepi, kelengkungan, ketidakseragaman beban, dan deformasi dapat menciptakan konsentrasi tekanan yang tidak tercermin dalam rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>p adalah tekanan rata-rata, F gaya normal, dan A luas kontak efektif. Hubungan p = F/A berlaku untuk pendekatan pembebanan merata; 1 N/cm² setara dengan 10 kPa, sedangkan tekanan lokal dapat berbeda dari rata-rata. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur gaya normal dan luas kontak efektif dengan metode yang sesuai, lalu hitung p = F/A. Pastikan satuan konsisten dan dokumentasikan bentuk permukaan serta lokasi tubuh; jangan memakai luas nominal perkakas bila luas kontak aktual berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya 60 N pada bidang 3 cm² menghasilkan tekanan rata-rata 20 N/cm²; pada 1 cm², nilainya 60 N/cm². Latihan: hitung tekanan rata-rata gaya 45 N pada pad kontak seluas 1,5 cm² dan bandingkan dengan nilai pada 3 cm².</p>
  <h4>Batas Cakupan</h4><p>Perhitungan rata-rata tidak menunjukkan tekanan puncak atau respons jaringan secara lengkap. Nilai Annex M untuk tekanan dan gaya merupakan rujukan biomekanik, bukan hasil yang boleh dipertukarkan atau dipilih terpisah dari kondisi uji.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 Annex M mencantumkan nilai biomekanik menurut wilayah tubuh, sedangkan Annex N membahas metode ukur. ISO/TS 15066:2016 tabel A.2 juga membedakan rujukan kuasi-statik dan transien untuk area tubuh.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap menggandakan luas kontak selalu mengurangi seluruh risiko menjadi separuh. Beban dapat terkonsentrasi pada tonjolan atau tepi, dan bentuk sensor, posisi tubuh, serta cara pengukuran memengaruhi nilai yang diperoleh.</p>
  </details>
  <details>
  <summary><h3>E. Peran kekakuan struktur penahan dan geometri tepi benda keras</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bagaimana kekakuan lingkungan dan bentuk tepi memengaruhi konsekuensi kontak robot-manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa dinding, meja, jig, dan komponen robot dapat membatasi gerak tubuh serta meningkatkan konsekuensi jepitan. Geometri tepi juga memengaruhi konsentrasi beban pada area kontak.</p>
  <h4>Poin bahasan</h4><p>Struktur penahan yang kaku cenderung membatasi deformasi dan ruang pelepasan. Tepi tajam atau berjari-jari kecil dapat memusatkan gaya; tepi membulat dapat mengubah distribusi beban, tetapi tidak dengan sendirinya menjamin keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>k adalah kekakuan efektif dalam N/mm, δ deformasi dalam mm, dan r jari-jari tepi. Model linear sederhana F = kδ hanya berlaku pada rentang pendekatan tertentu; struktur nyata dapat memiliki sambungan, redaman, dan respons nonlinier. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model linear, hitung F = kδ dan periksa apakah asumsi elastis berlaku. Petakan struktur penahan, tepi, celah, dan jalur pelepasan; verifikasi kondisi kontak dengan pengukuran yang sesuai, bukan hanya inspeksi visual.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pendekatan linear, struktur dengan k = 20 N/mm yang terdeformasi 2 mm menghasilkan perkiraan gaya 40 N. Nilai ini tidak menggambarkan tekanan tepi secara lengkap. Latihan: hitung perkiraan gaya pada k = 35 N/mm dan δ = 1,2 mm.</p>
  <h4>Batas Cakupan</h4><p>Model pegas tidak memprediksi cedera, tekanan lokal, atau seluruh dinamika tumbukan. Kekakuan efektif harus mewakili kombinasi robot, benda kerja, penahan, dan kontak pada arah yang dinilai; hasil laboratorium tidak otomatis berlaku di lapangan.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 menyediakan prinsip penilaian dan pengurangan risiko. ISO 13855:2010 membahas penempatan pengaman terhadap kecepatan pendekatan bagian tubuh; pemilihan pengaman tetap harus mempertimbangkan tata letak dan risiko aplikasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap robot berdaya rendah tidak dapat menyebabkan cedera bila ada struktur penahan, atau menganggap pelapisan lunak menghilangkan bahaya. Jepitan, tepi keras, dan ruang gerak terbatas tetap memerlukan evaluasi.</p>
  </details>
<p><strong>Rujukan lintas bab:</strong> ISO 10218-1:2025, edisi ke-3, terbit 5 Februari 2025, membahas persyaratan keselamatan robot industri, termasuk Class I dan Class II, uji gaya 50 N, serta keamanan siber keselamatan. ISO 10218-2:2025, edisi ke-2, terbit pada tanggal yang sama, membahas aplikasi dan sel robot industri; isinya menyerap materi kolaboratif ISO/TS 15066:2016, termasuk Annex C tentang PL/SIL, Annex M tentang tabel biomekanik, dan Annex N tentang metode ukur. ISO/TS 15066:2016 terbit 4 Februari 2016 dan berstatus 90.92 untuk revisi masa depan ISO/AWI 15066-1. ISO 13849-1:2023 menetapkan prinsip bagi bagian sistem kontrol terkait keselamatan, termasuk PL a–e dan kategori B–4. Regulation (EU) 2023/1230 berlaku mulai 20 Januari 2027. ANSI/A3 R15.06-2025 merupakan adopsi nasional Amerika Serikat; Part 3 untuk pengguna terbit Januari 2026.</p>
</details>

<details>
<summary><h2>Bab 8: Tabel Batas Gaya dan Tekanan Biomekanik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membaca dan menerapkan batas gaya serta tekanan biomekanik untuk menilai kontak robot dengan manusia. Nilai yang dicantumkan merupakan acuan penilaian risiko, bukan jaminan keselamatan atau pengganti validasi aplikasi dan pengukuran sesuai standar.</p>
  <details>
  <summary><h3>A. Struktur 12 wilayah tubuh dan 29 area pada Annex M ISO 10218-2:2025</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan struktur wilayah dan area tubuh yang digunakan untuk memilih batas biomekanik yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa Annex M ISO 10218-2:2025 menyajikan batas biomekanik berdasarkan 12 wilayah tubuh dan 29 area, sehingga lokasi kontak dapat dipetakan secara konsisten sebelum risiko benturan robot dianalisis.</p>
  <h4>Poin bahasan</h4><p>Struktur tersebut meneruskan pendekatan tabel A.2 ISO/TS 15066:2016 untuk kontak kuasi-statik dan transien. Setiap area memiliki acuan gaya dan tekanan yang tidak boleh dipertukarkan begitu saja dengan area lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Wilayah tubuh adalah kelompok anatomi, sedangkan area merupakan lokasi lebih spesifik untuk pemilihan batas. F maks menyatakan gaya puncak yang dinilai, dan p maks menyatakan tekanan kontak pada permukaan tubuh. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi lokasi kontak, tentukan apakah benturan kuasi-statik atau transien, lalu cocokkan dengan area dan jenis batas yang sesuai. Hitung tekanan sebagai p = F/A hanya bila luas kontak efektif A terukur atau dapat dipertanggungjawabkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontak pada bantalan jari telunjuk menggunakan acuan 140 N dan 300 N/cm², bukan nilai untuk punggung tangan. Latihan: petakan kontak robot pada bahu kanan ke wilayah anatomi dan tentukan dua besaran batas yang perlu diperiksa.</p>
  <h4>Batas Cakupan</h4><p>Jumlah wilayah dan area tidak menggambarkan seluruh variasi anatomi, kondisi kesehatan, usia, atau postur seseorang. Tabel merupakan masukan penilaian, bukan izin otomatis untuk mengoperasikan robot dengan gaya sebesar nilai batas.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 menyerap materi kolaboratif ISO/TS 15066:2016 dan menyediakan Annex M untuk tabel biomekanik serta Annex N untuk metode ukur. Penilaian risiko keseluruhan tetap mengikuti prinsip ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah memilih batas berdasarkan nama anggota tubuh secara kasar, mengabaikan lokasi persis kontak, atau menganggap nilai gaya dan tekanan sebagai besaran yang saling menggantikan tanpa menghitung luas kontak.</p>
  </details>
  <details>
  <summary><h3>B. Batas kritis kepala, dahi, wajah, dan leher tanpa pengali transien 2×</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan batas kepala, wajah, dan leher depan yang tidak dinaikkan dengan pengali transien 2×.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kekeliruan penerapan pengali transien pada bagian tubuh yang sangat rentan. Batas wajah dan dahi digunakan sebagaimana tercantum, tanpa penggandaan gaya ketika kontak diklasifikasikan sebagai transien.</p>
  <h4>Poin bahasan</h4><p>Acuan yang digunakan ialah wajah atau rahang 65 N dan 110 N/cm², serta dahi 130 N dan 130 N/cm². Kepala, wajah, dan leher depan memerlukan perhatian khusus dalam perancangan lintasan serta mitigasi benturan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontak transien berlangsung singkat, sedangkan kontak kuasi-statik dapat menjepit bagian tubuh. Pengali transien 2× tidak berlaku untuk kepala, wajah, dan leher depan; nilai F dan tekanan tetap perlu dinilai terpisah. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan kontak ke area wajah atau dahi, pilih batas gaya dan tekanan masing-masing, lalu evaluasi kondisi terburuk yang masuk akal. Jangan mengalikan batas tersebut dengan dua meskipun benturannya singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ujung alat menyentuh dahi, acuan gaya tetap 130 N dan tekanan 130 N/cm²; transien tidak menjadikan acuan gaya 260 N. Latihan: tentukan batas yang dipakai untuk benturan transien pada rahang dan jelaskan alasan tidak menggandakannya.</p>
  <h4>Batas Cakupan</h4><p>Angka ini tidak menentukan risiko cedera untuk setiap individu atau setiap geometri alat. Risiko harus dinilai bersama kecepatan, massa efektif, kekakuan, bentuk permukaan, kemungkinan terperangkap, dan mutu sistem pengukuran.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 Annex M meneruskan tabel biomekanik dari ISO/TS 15066:2016. Pengurangan risiko mengikuti ISO 12100:2010, sementara pemilihan fungsi keselamatan dan kinerjanya memerlukan analisis sistem kontrol yang sesuai.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berbahaya ialah menggandakan batas wajah atau dahi karena menganggap semua wilayah memperoleh kelonggaran transien. Kekeliruan lain ialah memeriksa gaya saja dan mengabaikan tekanan pada kontak kecil.</p>
  </details>
  <details>
  <summary><h3>C. Batas gaya dan tekanan pada torso: dada dan otot perut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan acuan biomekanik dada dan perut serta penerapan pengali transien secara terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan batas torso secara tepat saat menilai kontak robot pada dada atau otot perut, dengan membedakan batas gaya dari rentang tekanan dada dan memeriksa apakah kondisi transien memenuhi syarat penerapan pengali.</p>
  <h4>Poin bahasan</h4><p>Acuan otot perut ialah 110 N dan 140 N/cm². Untuk dada, acuan gaya ialah 140 N dan tekanan berada pada rentang 120–170 N/cm²; gunakan nilai yang sesuai dengan prosedur dan kondisi kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Torso mencakup area badan seperti dada dan perut, tetapi tiap lokasi mempunyai nilai berbeda. F adalah gaya kontak, A luas kontak efektif, dan p adalah tekanan rata-rata yang dihitung dari gaya dibagi luas. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur gaya dan luas kontak sesuai metode yang berlaku, lalu periksa F dan p terhadap acuan area. Pengali transien 2× hanya dipertimbangkan untuk wilayah di luar kepala, wajah, dan leher depan serta sesuai klasifikasi kontak.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya 100 N yang tersebar pada 1 cm² menghasilkan tekanan rata-rata 100 N/cm²; nilainya berada di bawah acuan perut 140 N/cm², tetapi gaya dan keadaan kontak tetap harus dinilai. Latihan: hitung tekanan dada untuk 120 N pada luas 1,2 cm².</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tekanan rata-rata tidak menangkap seluruh distribusi lokal atau efek tepi alat. Nilai tabel tidak boleh diperlakukan sebagai target operasi, dan kontak yang dapat menjepit memerlukan penilaian khusus.</p>
  <h4>Keterkaitan</h4><p>Annex M ISO 10218-2:2025 memberi acuan biomekanik, sedangkan Annex N membahas metode ukur. ISO 12100:2010 membantu menyusun urutan identifikasi bahaya, estimasi risiko, dan pengurangan risiko.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum mencakup memakai nilai perut untuk dada, mengabaikan rentang tekanan dada, atau menyimpulkan aman hanya karena gaya di bawah batas tanpa memeriksa tekanan dan potensi terjepit.</p>
  </details>
  <details>
  <summary><h3>D. Batas kontak lengan atas, bahu, dan punggung atas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan nilai acuan untuk lengan atas dan bahu serta mengarahkan verifikasi area punggung atas pada tabel resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan batas antarlokasi tubuh bagian atas agar penilaian kontak robot tidak menggunakan satu angka umum untuk lengan, bahu, dan punggung atas yang memiliki karakteristik anatomi berbeda.</p>
  <h4>Poin bahasan</h4><p>Acuan lengan atas ialah 150 N dan 190–220 N/cm², sedangkan bahu ialah 210 N dan 160 N/cm². Untuk punggung atas, pastikan area dan nilai tepatnya diperiksa pada Annex M, bukan disamakan dengan bahu.</p>
  <h4>Definisi &amp; notasi</h4><p>Lengan atas berarti segmen antara bahu dan siku; bahu dan punggung atas merupakan lokasi terpisah. F menyatakan gaya, p tekanan, dan klasifikasi kontak menentukan cara membandingkan hasil ukur terhadap acuan. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai lokasi sentuh pada peta tubuh, tentukan luas efektif serta sifat kontak, kemudian ukur gaya dan tekanan. Untuk punggung atas, ambil nilai dari area yang cocok pada Annex M sebelum menarik kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontak pada bahu dengan gaya 180 N berada di bawah acuan gaya 210 N, tetapi tekanan tetap harus dibandingkan dengan 160 N/cm². Latihan: susun pemeriksaan untuk kontak 145 N pada lengan atas dengan luas kontak 0,7 cm².</p>
  <h4>Batas Cakupan</h4><p>Contoh perbandingan tidak membuktikan bahwa kontak aman, karena postur, arah gaya, durasi, bentuk permukaan, dan risiko terjepit turut berpengaruh. Nilai punggung atas tidak ditetapkan di sini tanpa verifikasi area resmi.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 menyediakan dasar tabel biomekanik yang diintegrasikan dalam Annex M ISO 10218-2:2025. Pengukuran perlu mengikuti metode relevan pada Annex N dan memperhitungkan ketidakpastian alat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyamakan lengan atas dengan bahu, menganggap angka gaya cukup untuk menyatakan aman, atau mengisi nilai punggung atas berdasarkan perkiraan dari area tubuh lain.</p>
  </details>
  <details>
  <summary><h3>E. Batas kontak punggung tangan, telapak, dan bantalan jari</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas batas tangan dan pentingnya mengenali area kontak kecil yang dapat menghasilkan tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi acuan biomekanik tangan berdasarkan lokasi kontak, terutama untuk membedakan punggung tangan, telapak, dan bantalan jari yang memiliki luas serta respons kontak berbeda.</p>
  <h4>Poin bahasan</h4><p>Punggung tangan memiliki acuan 140 N dan 190 N/cm². Bantalan jari telunjuk memiliki acuan 140 N dan 300 N/cm². Untuk telapak, gunakan nilai area yang cocok dalam Annex M dan jangan menyalin nilai punggung tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bantalan jari adalah bagian lunak di ujung jari, sedangkan punggung tangan dan telapak merupakan area berbeda. A menyatakan luas kontak efektif; tekanan rata-rata meningkat ketika gaya yang sama bekerja pada area lebih kecil. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfirmasi bagian tangan yang tersentuh, ukur gaya dan luas kontak, lalu hitung p = F/A. Bandingkan hasil dengan batas area yang benar dan periksa pula gaya puncak, kemungkinan terjepit, serta jenis kontak.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya 90 N pada bantalan jari dengan luas 0,3 cm² menghasilkan 300 N/cm², tepat pada acuan tekanan 300 N/cm². Latihan: hitung tekanan punggung tangan ketika gaya 112 N tersebar pada 0,8 cm².</p>
  <h4>Batas Cakupan</h4><p>Tekanan rata-rata dalam contoh tidak mewakili tekanan puncak di seluruh permukaan. Nilai acuan tidak menggantikan pengujian sistem, dan nilai telapak harus diverifikasi langsung pada tabel area resmi.</p>
  <h4>Keterkaitan</h4><p>Annex M ISO 10218-2:2025 memuat acuan biomekanik, sementara Annex N menjelaskan metode pengukuran. Prosedur pengujian harus mempertimbangkan bentuk sensor, kalibrasi, pengulangan, dan ketidakpastian.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah memakai batas punggung tangan untuk telapak atau jari, mengabaikan luas kontak kecil, dan membandingkan tekanan hitung dengan nilai tabel tanpa memastikan satuan serta metode ukurnya sepadan.</p>
  </details>
  <details>
  <summary><h3>F. Pemetaan area tubuh kritis terhadap ketinggian meja kerja operator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan pemetaan antropometrik dan zona kontak untuk menilai risiko pada meja kerja kolaboratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ketinggian meja, postur operator, dan lintasan robot dengan area tubuh yang mungkin terkena kontak, sehingga batas biomekanik yang dipilih sesuai lokasi dan konfigurasi kerja nyata.</p>
  <h4>Poin bahasan</h4><p>Nilai ketinggian meja saja tidak menentukan area tubuh yang terpapar. Jangkauan operator, tinggi siku, posisi duduk atau berdiri, benda kerja, dan lintasan robot perlu dipetakan untuk mengenali risiko kepala, torso, lengan, bahu, dan tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona paparan adalah ruang yang dapat ditempati tubuh atau dilalui bagian robot selama tugas. Ketinggian meja diukur dari lantai, sedangkan titik kontak potensial dicatat terhadap postur kerja yang representatif. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat tinggi meja dan postur operator, petakan lintasan serta titik jepit, lalu identifikasi area tubuh yang dapat terjangkau. Pilih batas Annex M berdasarkan lokasi kontak; atur pelindung sesuai analisis risiko dan pendekatan ISO 13855:2010.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja setinggi 900 mm dengan operator berdiri, lengan bawah berada dekat permukaan kerja dan tangan dapat masuk lintasan alat; evaluasi punggung tangan atau jari sesuai titik sentuh. Latihan: buat peta risiko untuk meja setinggi 750 mm dan operator duduk.</p>
  <h4>Batas Cakupan</h4><p>Contoh ketinggian tidak menetapkan zona aman universal karena proporsi tubuh, alas kaki, kursi, dan tugas berbeda. Penilaian harus menggunakan konfigurasi aktual serta mencakup gerak robot dan kemungkinan perubahan postur operator.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 mengaitkan penempatan pelindung dengan kecepatan pendekatan bagian tubuh. ISO 13849-1:2023 membahas kinerja bagian sistem kontrol terkait keselamatan; pemilihan PL memerlukan penilaian risiko, bukan tabel biomekanik semata.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menetapkan satu tinggi meja sebagai batas aman, hanya memetakan postur berdiri, atau lupa bahwa tangan dan kepala dapat memasuki zona robot ketika operator mengambil benda kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perhitungan Kecepatan Aman dan Energi Kinetik pada PFL</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan model massa efektif, transfer energi, dan estimasi batas kecepatan relatif untuk kontak transien pada pembatasan daya dan gaya (PFL). Perhitungan merupakan penyaringan rekayasa awal, bukan pengganti penilaian risiko, pengujian sistem aktual, atau verifikasi terhadap edisi standar dan persyaratan hukum yang berlaku.</p>
  <details>
  <summary><h3>A. Penentuan massa tereduksi robot (m_R) dan massa efektif tubuh (m_H)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa massa kontak bergantung pada arah gerak, konfigurasi robot, dan bagian tubuh yang mungkin terkena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan massa efektif robot dan manusia yang relevan pada titik serta arah kontak yang dikaji. Nilai ini menjadi masukan model energi, bukan massa total robot yang dapat dipakai tanpa mempertimbangkan pose dan lintasan.</p>
  <h4>Poin bahasan</h4><p>Massa efektif robot ditentukan dari dinamika lengan dan arah kontak; massa efektif tubuh dipilih menurut lokasi, dukungan tubuh, serta kondisi tumbukan. Keduanya perlu dijustifikasi untuk konfigurasi terburuk yang masih mungkin terjadi.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan m_R untuk massa efektif robot pada arah kontak dan m_H untuk massa efektif tubuh manusia pada arah yang sama. Massa tereduksi μ menggabungkan keduanya; satuannya kilogram dan nilainya tidak melebihi massa yang lebih kecil. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua massa yang bergerak sepanjang satu arah, hitung μ = (m_R × m_H)/(m_R + m_H). Tentukan m_R dari model dinamis atau pengukuran tervalidasi, lalu dokumentasikan asumsi m_H, lokasi kontak, pose, serta arah pendekatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika m_R = 8 kg dan m_H = 5 kg, μ = 40/13 = 3,08 kg. Hasil ini hanya berlaku untuk asumsi satu dimensi tersebut. Latihan: hitung μ jika lengan pada pose lain memiliki m_R = 6 kg dan m_H tetap 5 kg.</p>
  <h4>Batas Cakupan</h4><p>Model dua massa mengabaikan rotasi lokal, kelenturan struktur, gesekan, bentuk ujung kontak, serta respons refleks manusia. Nilai massa efektif tidak boleh dianggap konstan sepanjang lintasan robot atau untuk seluruh arah tumbukan.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 memberi kerangka penilaian risiko dan pengurangan risiko. ISO 10218-2:2025 mencakup aplikasi robot industri, termasuk materi kolaboratif yang menyerap ISO/TS 15066:2016; pemilihan massa tetap harus mengikuti analisis aplikasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memakai massa nominal robot sebagai m_R, mengabaikan konfigurasi sendi, atau memilih m_H tanpa dasar. Kesalahan lain adalah mencampur massa efektif dengan massa total EOAT dan payload tanpa memperhitungkan arah gerak.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan transfer energi kinetik dan konstanta pegas jaringan (k)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan energi gerak relatif dengan deformasi jaringan melalui model pegas sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan estimasi energi kontak dan gaya puncak dengan model elastis sederhana. Model membantu menyaring skenario PFL, tetapi hasilnya sensitif terhadap kekakuan jaringan, geometri kontak, serta asumsi tidak adanya kehilangan energi.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik relatif berubah menjadi deformasi pada kontak; konstanta k menyatakan kekakuan ekuivalen. Konsistensi satuan penting: bila k dinyatakan dalam N/mm, deformasi harus dikonversi ke milimeter atau k diubah menjadi N/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan μ untuk massa tereduksi, v_rel untuk kecepatan relatif sebelum kontak, E_k untuk energi kinetik, k untuk konstanta pegas ekuivalen, dan F_p untuk gaya puncak model. Energi dinyatakan dalam joule, gaya dalam newton. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_k = 1/2 μv_rel². Untuk pegas linear tanpa redaman, E_k = 1/2 kx² dan F_p = kx, sehingga F_p = √(2kE_k). Model ini mengasumsikan seluruh energi relatif tersimpan sebagai energi elastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan k = 75 N/mm = 75.000 N/m dan E_k = 0,13 J, model menghasilkan F_p = √(2 × 75.000 × 0,13) = 139,6 N. Latihan: hitung gaya puncak jika energi kontak 0,08 J dan k tetap 75 N/mm.</p>
  <h4>Batas Cakupan</h4><p>Nilai k tidak universal dan dapat berubah menurut lokasi tubuh, luas kontak, bentuk alat, serta kondisi pengukuran. Pegas linear tidak menggambarkan semua jaringan biologis; hasil hitung tidak membuktikan bahwa paparan nyata berada di bawah batas yang berlaku.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 memuat tabel biomekanik untuk 12 wilayah dan 29 area, termasuk batas gaya dan tekanan. ISO 10218-2:2025 memuat Annex M tentang data biomekanik dan Annex N tentang metode pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan k dalam N/mm ke persamaan yang memakai meter tanpa konversi. Jangan menyamakan gaya puncak pegas dengan gaya terukur tanpa memeriksa sensor, bentuk kontak, redaman, durasi tumbukan, dan prosedur pengukuran yang digunakan.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan batas kecepatan relatif aman pada kontak transien</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan kecepatan relatif dari batas energi atau gaya yang dipilih untuk skenario kontak transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi prosedur untuk memperkirakan kecepatan relatif yang konsisten dengan batas gaya atau energi yang ditetapkan dalam penilaian. Batas hasil hitung harus dikonfirmasi melalui pengukuran pada aplikasi dan kondisi kontak yang relevan.</p>
  <h4>Poin bahasan</h4><p>Kecepatan dibatasi oleh massa tereduksi, kekakuan ekuivalen, dan nilai gaya yang digunakan. Kontak transien berbeda dari kontak kuasi-statik; pemilihan kategori dan lokasi tubuh harus mengikuti sumber persyaratan yang berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan F_lim sebagai batas gaya yang dipilih, k sebagai kekakuan ekuivalen, μ sebagai massa tereduksi, dan v_rel,max sebagai batas kecepatan relatif hasil model. Pastikan seluruh besaran memakai satuan SI sebelum substitusi. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari F_p = √(2kE_k) dan E_k = 1/2 μv_rel², diperoleh v_rel,max = F_lim/√(kμ). Alternatifnya, gunakan v_rel,max = √(2E_lim/μ), dengan E_lim = F_lim²/(2k) pada model pegas linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk F_lim = 140 N, k = 75.000 N/m, dan μ = 3,08 kg, v_rel,max = 140/√(231.000) = 0,291 m/s. Latihan: hitung batas kecepatan bila μ menjadi 2,5 kg dengan F_lim dan k yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini hanya untuk kontak transien ideal satu dimensi dengan energi pegas tanpa redaman. Batas gaya bukan izin untuk menjalankan robot pada kecepatan tersebut sebelum pengujian, penilaian risiko, dan verifikasi fungsi keselamatan selesai.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 mencantumkan nilai batas kuasi-statik dan transien; pengali transien 2 kali hanya berlaku untuk wilayah di luar kepala, wajah, dan leher depan. ISO 10218-2:2025 menjadi rujukan aplikasi robot industri edisi 2025.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai batas transien dua kali untuk kepala, wajah, atau leher depan. Jangan menganggap kecepatan robot sama dengan v_rel bila manusia juga bergerak, atau mengabaikan kontribusi arah dan kecepatan gerak operator.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi gaya puncak akibat massa EOAT dan benda kerja yang digenggam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan pengaruh massa alat akhir lengan dan benda kerja terhadap dinamika kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan perhitungan kontak memasukkan EOAT dan benda kerja yang digenggam, bukan hanya massa lengan tanpa muatan. Perubahan massa dan distribusi massa dapat menaikkan energi serta gaya puncak pada kecepatan yang sama.</p>
  <h4>Poin bahasan</h4><p>Massa tambahan perlu dimasukkan dalam model dinamis, dengan perhatian pada posisi pusat massa dan momen inersia. Dampak aktual bergantung pada pose, arah kontak, kecepatan, dan kemampuan sistem menghentikan atau membatasi gerakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan m_EOAT untuk massa alat dan m_W untuk massa benda kerja. Massa total muatan adalah m_L = m_EOAT + m_W. Nilai ini bukan otomatis massa efektif robot pada arah kontak. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui parameter model robot dengan m_L dan distribusi massanya, lalu tentukan ulang m_R dan μ. Bila massa efektif benar-benar bertambah pada arah kontak, gunakan E_k = 1/2 μv_rel² dan hitung kembali F_p = √(2kE_k).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada v_rel = 0,291 m/s dan m_H = 5 kg, kenaikan m_R dari 8 kg menjadi 11 kg menaikkan μ dari 3,08 kg menjadi 3,44 kg; energi relatif naik sekitar 11,7 persen. Latihan: hitung μ untuk m_R = 10 kg dan m_H = 4 kg setelah benda kerja ditambahkan.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan massa saja tidak menangkap perubahan momen inersia atau pusat massa yang dapat mengubah massa efektif. Data muatan harus sesuai konfigurasi aktual, termasuk alat yang dapat dipertukarkan, benda kerja, kabel, dan aksesori terpasang.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 menetapkan persyaratan keselamatan robot industri; ISO 10218-2:2025 mencakup aplikasi dan sel robot. Penilaian risiko menurut ISO 12100:2010 harus mempertimbangkan tugas, muatan, bahaya kontak, dan tindakan pengurangan risiko.</p>
  <h4>Kesalahan umum</h4><p>Jangan menambahkan payload dua kali bila parameter pengendali sudah memasukkannya. Kesalahan lain ialah memakai massa total alat sebagai m_R tanpa model arah, atau hanya menguji kondisi tanpa muatan padahal produksi memakai benda kerja.</p>
  </details>
  <details>
  <summary><h3>E. Contoh terhitung kecepatan maksimum aman untuk lengan 5 kg dan payload 3 kg</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan contoh numerik dengan asumsi yang dinyatakan agar langkah perhitungan dapat diperiksa dan diadaptasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan model massa tereduksi dan pegas untuk memperoleh batas kecepatan relatif ilustratif pada lengan bermassa 5 kg dengan payload 3 kg. Angka hasil bukan nilai sertifikasi atau setelan operasi yang berlaku universal.</p>
  <h4>Poin bahasan</h4><p>Contoh menganggap massa lengan dan payload bergerak bersama sepanjang arah kontak, sehingga massa efektif robot disederhanakan menjadi 8 kg. Massa efektif tubuh ditetapkan 5 kg, kekakuan ekuivalen 75 N/mm, dan batas gaya contoh 140 N.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam contoh ini, m_R = 5 + 3 = 8 kg, m_H = 5 kg, μ = massa tereduksi, k = 75.000 N/m, dan F_lim = 140 N. Kecepatan yang dicari adalah v_rel,max. (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung μ = (8 × 5)/(8 + 5) = 3,0769 kg. Lalu v_rel,max = F_lim/√(kμ) = 140/√(75.000 × 3,0769) = 0,291 m/s, atau sekitar 291 mm/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Energi batasnya E_lim = 140²/(2 × 75.000) = 0,1307 J; substitusi ke √(2E_lim/μ) kembali memberi sekitar 0,291 m/s. Latihan: ulangi perhitungan bila F_lim yang dipilih 110 N, dengan μ dan k tetap.</p>
  <h4>Batas Cakupan</h4><p>Angka 140 N adalah asumsi contoh, bukan batas universal untuk semua bagian tubuh atau jenis kontak. Untuk keputusan nyata, pilih nilai biomekanik yang sesuai lokasi dan kategori kontak, ukur respons, serta evaluasi ketidakpastian dan kondisi terburuk.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 mencantumkan wajah atau rahang 65 N dan 110 N/cm², dahi 130 N dan 130 N/cm², serta perut 110 N dan 140 N/cm². ISO 10218-2:2025 memuat Annex C tentang PL/SIL, Annex M biomekanik, dan Annex N metode ukur.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut 0,291 m/s sebagai kecepatan aman tersertifikasi: nilai itu hanya keluaran model dengan asumsi tertentu. Jangan mengabaikan luas kontak, tekanan, redaman, arah gerak manusia, batas pengendali, atau verifikasi gaya pada kondisi produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengujian dan Validasi Gaya-Tekanan dengan PFMD</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip, pelaksanaan, dan penafsiran pengujian kontak robot menggunakan PFMD untuk mendukung validasi aplikasi kolaboratif berbasis risiko. Uraian ini bukan pengganti naskah standar resmi, penilaian risiko menyeluruh, atau persetujuan keselamatan oleh pihak yang kompeten.</p>
  <details>
  <summary><h3>A. Prinsip kerja Biofidelic Pressure and Force Measuring Device</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan fungsi PFMD dalam merekam respons gaya dan tekanan pada simulasi kontak manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana Biofidelic Pressure and Force Measuring Device (PFMD) mengukur respons kontak robot dengan meniru karakteristik mekanis jaringan tubuh secara terkendali. Hasilnya membantu membandingkan paparan kontak dengan batas biomekanik yang relevan, bukan menetapkan keselamatan sistem secara mandiri.</p>
  <h4>Poin bahasan</h4><p>PFMD menggabungkan elemen mekanis yang mewakili kekakuan lokal tubuh, permukaan kontak, dan sensor gaya atau tekanan. ISO 10218-2:2025 menempatkan metode pengukuran pada Annex N, sedangkan tabel biomekanik berada pada Annex M.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya F dinyatakan dalam newton (N), luas kontak A dalam cm², dan tekanan p dalam N/cm². Kekakuan ekuivalen k dinyatakan dalam N/mm; perpindahan sensor x dinyatakan dalam mm. (Rujukan: ISO 10218-2:2025 Annex N; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model pegas linear, estimasi gaya adalah F = kx, sedangkan tekanan rata-rata adalah p = F/A. Gunakan perangkat terkalibrasi, konfigurasi kontak yang sesuai, dan prosedur Annex N pada salinan resmi standar sebelum menafsirkan hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan k = 75 N/mm dan perpindahan 0,8 mm, gaya model pegas adalah 60 N; pada luas 2 cm², tekanan rata-ratanya 30 N/cm². Latihan: hitung tekanan rata-rata jika gaya 45 N tersebar pada area 1,5 cm².</p>
  <h4>Batas Cakupan</h4><p>Model pegas dan tekanan rata-rata tidak menggambarkan seluruh distribusi tegangan, respons biologis, variasi individu, atau ketidakpastian pengukuran. PFMD juga tidak menggantikan pemeriksaan fungsi keselamatan, validasi perangkat lunak, dan analisis bahaya kontak.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 menyerap materi kolaboratif ISO/TS 15066:2016 dan menyediakan Annex N untuk metode ukur. Prinsip penilaian risiko mengikuti ISO 12100:2010; rancangan fungsi kontrol keselamatan terkait dengan ISO 13849-1:2023.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum mencakup memakai sensor tanpa verifikasi kalibrasi, menyamakan tekanan rata-rata dengan tekanan puncak lokal, atau menganggap satu hasil uji membuktikan keselamatan semua kondisi. Catat konfigurasi, ketidakpastian, dan kondisi kontak yang diuji.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur pengukuran standar mengacu pada Annex N ISO 10218-2:2025</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun alur pengujian yang tertelusur terhadap Annex N tanpa menggantikan instruksi standar resminya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan urutan kerja yang konsisten untuk menguji gaya dan tekanan kontak pada aplikasi robot industri. Pengujian harus merepresentasikan kondisi terburuk yang masuk akal, menggunakan instrumen sesuai metode Annex N ISO 10218-2:2025.</p>
  <h4>Poin bahasan</h4><p>ISO 10218-2:2025, edisi kedua yang terbit 5 Februari 2025, membahas aplikasi dan sel robot industri. Annex N memuat metode pengukuran, Annex M tabel biomekanik, dan Annex C kaitan kinerja PL serta SIL.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji transien merekam kejadian benturan singkat, sedangkan uji kuasi-statik menilai gaya berkelanjutan akibat terjepit atau tertahan. Catat F_peak, gaya puncak, F_s, gaya kuasi-statik, p, tekanan, serta kondisi lintasan dan konfigurasi. (Rujukan: ISO 10218-2:2025 Annex N; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi bahaya dan wilayah tubuh, pilih konfigurasi PFMD yang relevan, verifikasi kalibrasi, lalu jalankan lintasan pada kondisi operasi yang ditetapkan. Rekam kurva waktu-gaya dan tekanan, ulangi pengujian, lalu bandingkan hasil dengan Annex M serta ketidakpastian ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi kontak dada, PFMD mencatat F_peak 120 N dan F_s 95 N; nilai tersebut perlu dibandingkan dengan batas wilayah yang tepat dan kondisi uji Annex N. Latihan: susun daftar lima informasi konfigurasi yang wajib dicatat untuk uji lengan atas.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan ini tidak menetapkan dimensi alat, laju akuisisi, batas toleransi, atau urutan rinci yang tidak dinyatakan di sini. Laboratorium harus mengikuti teks Annex N resmi, dokumentasi perangkat, dan prosedur mutu yang berlaku.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 terbit 4 Februari 2016 dan menjadi sumber historis materi kolaboratif yang diserap ISO 10218-2:2025. Status 90.92 menunjukkan revisi masa depan ISO/AWI 15066-1, bukan pengganti otomatis edisi 2025.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur prosedur dari edisi berbeda tanpa mencatat dasar penerapannya. Mengukur pada kecepatan nominal saja, mengabaikan perubahan alat kerja, atau membandingkan hasil dengan wilayah tubuh yang salah dapat menghasilkan kesimpulan tidak sahih.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan pegas kompresi dan pelapis elastomer sesuai area tubuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemilihan karakter mekanis PFMD agar mewakili area kontak yang sedang dinilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi pegas kompresi dan pelapis elastomer yang sesuai dengan lokasi kontak, luas kontak, serta sifat mekanis yang ditentukan metode pengukuran. Kesetaraan tersebut penting karena konfigurasi alat memengaruhi gaya, tekanan, dan bentuk kurva.</p>
  <h4>Poin bahasan</h4><p>Pertimbangkan kekakuan efektif, rentang perpindahan, geometri permukaan, ketebalan dan kondisi elastomer, serta kestabilan pemasangan. Hindari memilih pegas hanya berdasarkan batas gaya; respons alat harus sesuai persyaratan Annex N dan wilayah tubuh yang diuji.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta pegas k menyatakan perubahan gaya terhadap perpindahan pada rentang linear, dalam N/mm. Kekakuan efektif juga dipengaruhi pelapis dan dudukan. Area kontak A menentukan tekanan terhitung, tetapi tidak selalu sama dengan luas geometris awal. (Rujukan: ISO 10218-2:2025 Annex N; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Karakterisasi hubungan F terhadap x pada rentang kerja, periksa pengembalian pegas dan konsistensi pelapis, lalu dokumentasikan kode komponen serta orientasi. Gunakan F = kx hanya jika linearitas telah dibuktikan pada konfigurasi dan rentang yang diuji.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk uji tangan dengan k = 50 N/mm, perpindahan 1,2 mm menghasilkan estimasi 60 N dalam model linear. Angka itu bukan nilai batas keselamatan. Latihan: tentukan perpindahan yang diperkirakan pada k = 40 N/mm ketika gaya model mencapai 80 N.</p>
  <h4>Batas Cakupan</h4><p>Nilai k dari katalog tidak membuktikan kekakuan efektif susunan PFMD, sebab elastomer, dudukan, suhu, dan riwayat pemakaian dapat mengubah respons. Jangan menetapkan bahan atau konstanta tertentu sebagai wajib tanpa merujuk metode dan spesifikasi alat resmi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 Annex N menjadi acuan pengukuran, sedangkan Annex M menyediakan batas biomekanik yang dipakai dalam penilaian. Analisis risiko ISO 12100:2010 menentukan relevansi area tubuh dan skenario kontak untuk pemilihan konfigurasi.</p>
  <h4>Kesalahan umum</h4><p>Memakai elastomer aus, mengubah susunan pegas tanpa verifikasi, atau menyamakan luas pelapis dengan area kontak aktual merusak keterbandingan hasil. Periksa identitas komponen dan lakukan verifikasi ulang setelah perawatan atau penggantian.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan titik lintasan terburuk dan protokol pengulangan uji</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan lokasi serta kondisi lintasan yang berpotensi menghasilkan paparan kontak tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan titik uji yang mewakili skenario kontak paling merugikan secara masuk akal, kemudian memastikan hasilnya dapat diulang. Pemilihan harus mempertimbangkan gerak robot, alat kerja, benda kerja, postur operator, serta kemungkinan terjepit.</p>
  <h4>Poin bahasan</h4><p>Peta lintasan berisiko mencakup titik perubahan arah, pendekatan ke struktur tetap, zona sempit, dan area dengan peluang kontak tinggi. Uji terpisah diperlukan bila orientasi, kecepatan, payload, atau geometri kontak berubah secara material.</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan terburuk adalah kondisi uji yang dipilih melalui analisis risiko untuk memaksimalkan konsekuensi kontak yang relevan, bukan tebakan satu titik geometris. Ulangan adalah pengukuran terpisah pada konfigurasi dan kondisi yang terdokumentasi. (Rujukan: ISO 10218-2:2025 Annex N; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ISO 12100:2010 untuk identifikasi bahaya dan estimasi risiko, pilih titik berdasarkan skenario kontak, lalu tetapkan kecepatan, payload, alat, posisi PFMD, dan kondisi awal. Lakukan pengulangan dengan metode konsisten dan laporkan sebaran serta nilai tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel dengan lintasan berbentuk U, dua titik dekat pagar dan satu titik perubahan arah dipilih untuk skrining; uji pada ketiganya menemukan puncak 132 N di dekat pagar. Latihan: pilih dua kondisi yang perlu diuji ulang setelah EOAT diganti dengan model lebih lebar.</p>
  <h4>Batas Cakupan</h4><p>Jumlah ulangan dan kriteria penerimaan tidak dapat ditetapkan universal tanpa metode, ketidakpastian, serta rencana validasi yang berlaku. Hasil sampel terbatas tidak membuktikan semua lintasan, operator, atau variasi produksi aman.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 membahas penempatan pengaman dengan memperhatikan kecepatan pendekatan bagian tubuh, relevan untuk rancangan pelindung. Pengukuran PFMD melengkapi, bukan menggantikan, pemisahan ruang atau fungsi pemantauan jarak dan kecepatan.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya lintasan yang mudah dijangkau, mengabaikan benda kerja yang mengubah geometri jepit, atau menghapus hasil tinggi sebagai pencilan tanpa alasan teknis adalah kekeliruan. Simpan data mentah dan jelaskan setiap pengecualian.</p>
  </details>
  <details>
  <summary><h3>E. Pembacaan kurva gaya puncak transien, gaya kuasi-statik, dan kertas peka tekan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memandu pembacaan sinyal gaya dan bukti distribusi tekanan untuk membedakan jenis paparan kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kurva gaya terhadap waktu secara benar, membedakan puncak benturan dari gaya yang bertahan, dan menggunakan kertas peka tekan sebagai bukti tambahan. Interpretasi harus mempertimbangkan lokasi tubuh, ketidakpastian, dan kondisi pengujian.</p>
  <h4>Poin bahasan</h4><p>Kurva transien menunjukkan perubahan gaya cepat dan nilai puncaknya; kurva kuasi-statik memperlihatkan gaya selama kontak berkelanjutan. Kertas peka tekan membantu mengamati pola kontak, tetapi tidak menggantikan sensor terkalibrasi untuk pengukuran gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>F_peak adalah nilai gaya tertinggi yang terekam pada kejadian transien, sedangkan F_s adalah gaya kontak kuasi-statik yang dinilai menurut metode terkait. Tekanan p = F/A bergantung pada area dan tidak merangkum distribusi lokal. (Rujukan: ISO 10218-2:2025 Annex N; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa garis waktu, satuan, rentang sensor, dan integritas sinyal sebelum mengambil F_peak atau F_s. Bandingkan dengan batas wilayah Annex M dan metode Annex N; evaluasi pola kertas secara kualitatif kecuali sistemnya memiliki kalibrasi kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dahi, nilai biomekanik yang dicantumkan ialah 130 N dan 130 N/cm²; pengali transien 2× tidak berlaku pada kepala. Latihan: jelaskan mengapa kurva dengan puncak 125 N dan plateau 90 N harus diperiksa terhadap jenis kontak dan area tubuh sebelum dinilai.</p>
  <h4>Batas Cakupan</h4><p>Nilai Annex M berikut merupakan contoh batas: wajah atau rahang 65 N dan 110 N/cm²; perut 110 N dan 140 N/cm²; dada 140 N dan 120–170 N/cm². Penerapan tepat harus mengikuti tabel resmi dan wilayah yang sesuai.</p>
  <h4>Keterkaitan</h4><p>Nilai lainnya mencakup lengan atas 150 N dan 190–220 N/cm², bahu 210 N dan 160 N/cm², punggung tangan 140 N dan 190 N/cm², serta bantalan jari telunjuk 140 N dan 300 N/cm². Pengali transien 2× hanya untuk wilayah di luar kepala, wajah, dan leher depan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap semua batas tekanan memiliki nilai tunggal bila tabel menyajikan rentang, atau menerapkan pengali transien pada kepala, wajah, dan leher depan. Kertas peka tekan juga tidak menunjukkan gaya puncak atau durasi kontak secara mandiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pemantauan Kecepatan dan Jarak Pisah (SSM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip pemantauan kecepatan dan jarak pisah (SSM), perhitungan jarak protektif, serta contoh penerapannya pada sel robot industri. Rumus dan contoh merupakan dasar rekayasa yang harus divalidasi melalui penilaian risiko, pengukuran, dan verifikasi sistem keselamatan sesuai standar serta kondisi instalasi nyata.</p>
  <details>
  <summary><h3>A. Arsitektur multi-zona: zona bebas, zona perlambatan, dan zona henti</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pembagian zona deteksi dan respons keselamatan bertingkat pada aplikasi SSM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah menjelaskan bagaimana sensor keselamatan dan pengendali membentuk zona deteksi yang memicu respons bertingkat. Pembagian yang tepat membantu mempertahankan produksi saat ruang kerja cukup aman sekaligus mengurangi risiko ketika manusia mendekati robot.</p>
  <h4>Poin bahasan</h4><p>Arsitektur contoh terdiri atas zona bebas, zona perlambatan, dan zona henti. Zona bebas mengizinkan operasi pada kecepatan tervalidasi; zona perlambatan memerintahkan kecepatan lebih rendah; zona henti memicu penghentian protektif sebelum jarak pisah minimum terlampaui.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona bebas adalah wilayah di luar batas pemicu, zona perlambatan adalah wilayah antara batas perlambatan dan batas henti, sedangkan zona henti adalah wilayah pemicu penghentian. SSM memantau kecepatan robot dan jarak relatif terhadap manusia secara berkelanjutan. (Rujukan: ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan batas zona berdasarkan jarak pisah hasil analisis, geometri sensor, arah pendekatan, dan respons terburuk yang terukur. Konfigurasikan perlambatan lebih dahulu, lalu pastikan batas henti mencakup gerak selama reaksi dan pengereman; validasi setiap zona dengan uji fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel dengan kecepatan maksimum 0,6 m/s, zona perlambatan dapat dikonfigurasi mulai 1.800 mm dan zona henti 1.500 mm, apabila perhitungan serta pengujian membuktikan jarak itu memadai. Latihan: tentukan urutan respons untuk operator yang bergerak dari 2.000 mm menuju 1.400 mm.</p>
  <h4>Batas Cakupan</h4><p>Angka zona contoh bukan nilai baku dan tidak dapat dipindahkan langsung ke sel lain. Cakupan ini tidak menggantikan pemilihan sensor, penilaian titik buta, validasi fungsi keselamatan, maupun kajian akses dari arah yang tidak terpantau.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 menyediakan kerangka penilaian dan pengurangan risiko. ISO 10218-2:2025 membahas aplikasi serta sel robot industri dan menyerap materi kolaboratif ISO/TS 15066:2016; rancangan zona tetap memerlukan validasi pada instalasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut zona perlambatan sebagai zona aman tanpa syarat, mengabaikan waktu pengereman pada kecepatan aktual, atau menganggap pemindaian satu bidang mencakup seluruh akses. Sensor dan logika harus diuji untuk kondisi operasi relevan.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan jarak pisah minimum S_p(t_0) dan variabel penyusunnya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan komponen jarak pisah minimum dan makna waktu acuan perhitungannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah menyusun komponen jarak yang harus dipertahankan agar manusia tidak mencapai bahaya sebelum robot berhenti atau mencapai keadaan aman. Persamaan membantu memeriksa asumsi waktu, gerak, sensor, dan ketidakpastian secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Jarak pisah minimum dipengaruhi gerak manusia, gerak robot selama respons, jarak henti robot, serta margin sensor dan ketidakpastian. Penghitungan harus konsisten dalam satuan, arah gerak, titik acuan, dan kondisi kecepatan yang paling tidak menguntungkan.</p>
  <h4>Definisi &amp; notasi</h4><p>S_p(t_0) menyatakan jarak pisah minimum pada waktu acuan t_0; S_h ialah jarak gerak manusia, S_r gerak robot selama waktu tanggap, dan S_s jarak pengereman. C adalah margin intrusi, sedangkan Z_d dan Z_r mewakili ketidakpastian deteksi dan posisi robot. (Rujukan: ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan S_p(t_0) = S_h + S_r + S_s + C + Z_d + Z_r sebagai bentuk perhitungan konservatif. Tentukan tiap suku dari data terukur atau asumsi tervalidasi, samakan satuan, lalu evaluasi kembali untuk kombinasi kecepatan dan arah terburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan S_h = 480 mm, S_r = 24 mm, S_s = 33 mm, C = 850 mm, Z_d = 100 mm, dan Z_r = 50 mm, diperoleh S_p(t_0) = 1.537 mm. Latihan: hitung ulang jarak minimum jika C berubah menjadi 700 mm.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini merupakan model penjumlahan jarak untuk analisis, bukan jaminan keselamatan dengan sendirinya. Geometri lintasan, pendekatan dari beberapa arah, bentuk alat, keterlambatan komunikasi, serta perilaku sensor dapat memerlukan model dan validasi tambahan.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 membahas penempatan pengaman dengan mempertimbangkan kecepatan pendekatan bagian tubuh. Terapkan prinsipnya bersama penilaian risiko ISO 12100:2010 dan persyaratan aplikasi robot yang berlaku, tanpa menganggap rumus ringkas ini sebagai kutipan pasal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menjumlahkan nilai dalam satuan berbeda, menghitung S_r dua kali, atau menghilangkan waktu henti dari gerak manusia. Kesalahan lain ialah memakai jarak sensor ke robot sebagai jarak pisah tanpa mengukur titik bahaya dan arah pendekatan.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan jarak reaksi manusia (S_h) dan waktu tanggap sistem (S_r)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan perpindahan manusia dari perpindahan robot selama respons sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah menghitung seberapa jauh manusia dan robot bergerak sebelum pengereman robot dimulai. Pemisahan kedua besaran mencegah waktu tanggap sistem terabaikan dalam evaluasi jarak pisah dan konfigurasi sensor.</p>
  <h4>Poin bahasan</h4><p>Jarak manusia bergantung pada kecepatan pendekatan manusia dan lamanya sampai bahaya dihentikan. Jarak robot selama tanggap bergantung pada kecepatan robot, waktu deteksi, pemrosesan, komunikasi, dan perintah pengereman sebelum perlambatan efektif terjadi.</p>
  <h4>Definisi &amp; notasi</h4><p>v_h adalah kecepatan pendekatan manusia, T_r waktu tanggap sistem sampai pengereman dimulai, dan T_s waktu pengereman. Untuk kecepatan konstan, S_h = v_h(T_r + T_s); S_r = v_R T_r, dengan v_R sebagai kecepatan robot sebelum pengereman. (Rujukan: ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur waktu dari deteksi sampai respons pengereman dan dari awal pengereman sampai berhenti. Hitung S_h menggunakan durasi total paparan, lalu hitung S_r hanya untuk gerak robot sebelum pengereman; gunakan kecepatan pendekatan manusia yang diwajibkan analisis risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika v_h = 1,6 m/s, T_r = 0,08 s, dan T_s = 0,22 s, maka S_h = 1,6 × 0,30 = 0,48 m. Pada v_R = 0,3 m/s, S_r = 0,3 × 0,08 = 0,024 m. Latihan: hitung S_h bila T_s menjadi 0,30 s.</p>
  <h4>Batas Cakupan</h4><p>Kecepatan manusia konstan merupakan penyederhanaan; percepatan, langkah, arah, dan kemungkinan akses lain perlu dipertimbangkan. Waktu harus berasal dari pengukuran sistem terpasang, termasuk variasi beban, konfigurasi, kondisi pengereman, dan respons sensor.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 relevan untuk pendekatan manusia terhadap pengaman, sedangkan ISO 10218-2:2025 mencakup aplikasi dan sel robot industri. Nilai rancangan perlu konsisten dengan penilaian risiko ISO 12100:2010 dan data verifikasi sistem.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memasukkan T_s ke S_r sekaligus S_h, mencampur milidetik dengan detik, atau menganggap waktu katalog sama dengan waktu respons aktual. Pastikan definisi awal dan akhir setiap interval tercatat jelas dalam pengujian.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan jarak henti pengereman robot (S_s) sebagai fungsi kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengukuran dan pemodelan jarak pengereman robot pada kecepatan serta kondisi beban yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah memperkirakan jarak yang ditempuh robot sejak pengereman efektif dimulai sampai berhenti. Data jarak henti mendukung penentuan batas zona dan memastikan rancangan tidak bergantung pada nilai nominal yang belum diuji.</p>
  <h4>Poin bahasan</h4><p>Jarak henti dipengaruhi kecepatan awal, massa dan konfigurasi muatan, orientasi sumbu, kondisi mekanis, serta strategi pengereman. Hubungan sederhana dengan kuadrat kecepatan hanya berlaku sebagai pendekatan saat perlambatan efektif dianggap konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>S_s adalah jarak tempuh robot selama pengereman, v_0 kecepatan awal pengereman, dan a nilai positif perlambatan efektif. Model ideal memberi S_s = v_0²/(2a); pengukuran aktual mencakup respons sistem hanya bila batas intervalnya memang memasukkan respons tersebut. (Rujukan: ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur jarak henti pada kombinasi kecepatan, muatan, pose, dan konfigurasi yang relevan. Jika tersedia kurva terukur, gunakan batas atas tervalidasi; bila memakai model perlambatan, periksa asumsi dan tambahkan margin yang dibenarkan untuk variasi kondisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk v_0 = 0,3 m/s dan perlambatan efektif a = 1,36 m/s², model ideal menghasilkan S_s = 0,09/2,72 = 0,033 m, atau sekitar 33 mm. Latihan: hitung S_s pada 0,4 m/s dengan perlambatan sama.</p>
  <h4>Batas Cakupan</h4><p>Model ideal tidak menggantikan pengujian robot karena pengereman sumbu dapat berbeda dan perlambatan belum tentu konstan. Jangan mengekstrapolasi hasil ke muatan, orientasi, suhu, atau kecepatan yang tidak tercakup dalam validasi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 menetapkan persyaratan keselamatan untuk robot industri, sedangkan ISO 10218-2:2025 membahas aplikasi dan sel. Pengukuran pengereman harus menjadi bagian verifikasi rancangan dan penilaian risiko pada aplikasi terintegrasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai jarak henti tanpa menyatakan titik mulai pengukuran, memakai perlambatan rata-rata yang tidak mewakili kondisi terburuk, atau mengabaikan efek muatan. Pisahkan perpindahan saat respons dari perpindahan selama pengereman.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan margin deteksi sensor (C), ketidakpastian (Z_d), dan robot (Z_r)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan margin tambahan yang memperhitungkan intrusi, kemampuan deteksi, dan ketidakpastian posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah memasukkan keterbatasan deteksi dan variasi posisi ke dalam jarak pisah secara transparan. Margin yang dapat ditelusuri membantu menghindari asumsi bahwa sensor dan robot mengetahui posisi manusia secara sempurna.</p>
  <h4>Poin bahasan</h4><p>C mewakili tambahan jarak yang diperlukan untuk memperhitungkan intrusi atau karakteristik deteksi. Z_d mencakup ketidakpastian pengukuran sensor, sedangkan Z_r mencakup ketidakpastian posisi atau gerak robot; nilai ditetapkan berdasarkan perangkat dan instalasi.</p>
  <h4>Definisi &amp; notasi</h4><p>C, Z_d, dan Z_r dinyatakan sebagai panjang dalam satuan konsisten dengan komponen jarak lain. Resolusi pemindaian, pemasangan, kalibrasi, refleksi, occlusion, toleransi kontrol, serta akurasi posisi dapat berkontribusi sesuai bukti teknis. (Rujukan: ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan sumber tiap margin dan gabungkan sebagai S_p = S_h + S_r + S_s + C + Z_d + Z_r bila pendekatan penjumlahan konservatif digunakan. Verifikasi pemetaan sensor, resolusi, bidang pandang, toleransi pemasangan, dan estimasi posisi robot.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konfigurasi contoh, C = 850 mm, Z_d = 100 mm, dan Z_r = 50 mm. Jumlah margin tersebut adalah 1.000 mm; nilai itu harus didukung konfigurasi deteksi dan toleransi terukur. Latihan: hitung jumlah margin jika Z_d naik menjadi 130 mm.</p>
  <h4>Batas Cakupan</h4><p>Nilai 850 mm bukan ketentuan universal dan tidak berlaku otomatis bagi setiap pemindai. Pengurangan margin hanya dapat dipertimbangkan jika kemampuan deteksi penuh serta ketidakpastian telah dibuktikan untuk geometri, resolusi, dan kondisi aktual.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 mengaitkan penempatan pengaman dengan kecepatan pendekatan tubuh. ISO 13849-1:2023 membahas bagian sistem kontrol terkait keselamatan, termasuk tingkat kinerja PL a–e dan kategori B–4; pemilihan tingkat memerlukan penilaian risiko.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan resolusi sensor dengan ketidakpastian total, menghilangkan toleransi pemasangan, atau menetapkan margin berdasarkan kebiasaan tanpa bukti. Hindari penghitungan ganda bila faktor yang sama sudah tercakup dalam pengukuran jarak henti atau geometri deteksi.</p>
  </details>
  <details>
  <summary><h3>F. Contoh terhitung zona deteksi SSM dan pemulihan otomatis saat zona kosong</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan contoh numerik SSM dan syarat keselamatan sebelum zona kembali kosong memicu pemulihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah menggabungkan komponen jarak menjadi batas deteksi yang dapat diperiksa dan menjelaskan pemulihan operasi setelah area kosong. Pemulihan otomatis tidak boleh menghapus kebutuhan interlock, pemeriksaan keadaan aman, dan pengendalian mulai ulang.</p>
  <h4>Poin bahasan</h4><p>Contoh memakai kecepatan manusia 1,6 m/s, waktu tanggap 0,08 s, waktu henti robot 0,22 s, dan margin C sebesar 850 mm. Ketidakpastian deteksi 100 mm serta robot 50 mm menghasilkan jarak pisah yang dihitung berikut.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan S_h = v_h(T_r + T_s), S_r = v_R T_r, dan S_s sebagai jarak pengereman terukur. Untuk contoh, v_R = 0,3 m/s; C = 850 mm, Z_d = 100 mm, dan Z_r = 50 mm. (Rujukan: ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan memberi S_h = 480 mm, S_r = 24 mm, dan S_s = 33 mm, sehingga S_p = 480 + 24 + 33 + 850 + 100 + 50 = 1.537 mm. Tetapkan pemicu henti tidak lebih dekat dari batas tervalidasi tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika zona henti dipantau pada 1.550 mm dan sensor menyatakan area kosong, pengendali hanya boleh memulihkan kecepatan terbatas setelah pemeriksaan kondisi aman serta logika mulai ulang tervalidasi. Latihan: hitung S_p jika S_s terukur menjadi 45 mm.</p>
  <h4>Batas Cakupan</h4><p>Contoh mengasumsikan lintasan pendekatan dan kecepatan robot tertentu; hasil bukan konfigurasi siap pakai. Pengosongan zona tidak membuktikan semua bahaya telah hilang, dan pemulihan tidak boleh menyebabkan gerak tak terduga atau mengalahkan fungsi keselamatan.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025, edisi ketiga terbit 5 Februari 2025, mencakup Class I dan Class II, uji gaya 50 N, serta keamanan siber keselamatan. ISO 10218-2:2025, edisi kedua pada tanggal yang sama, mencakup aplikasi dan sel robot.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memulai ulang hanya karena scanner kosong tanpa memeriksa status keselamatan, atau memakai angka contoh tanpa pengukuran. ISO/TS 15066:2016 terbit 4 Februari 2016 dan berstatus 90.92 untuk revisi masa depan ISO/AWI 15066-1; gunakan edisi serta sumber yang berlaku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kendali Pandu Tangan (Hand-Guided Control / HGC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kendali pandu tangan sebagai fungsi operasi kolaboratif, termasuk pengawasan operator, pembatasan gerak, dan transisi mode. Penerapan nyata harus mengikuti penilaian risiko, konfigurasi robot, petunjuk produsen, serta edisi standar dan peraturan yang berlaku di lokasi penggunaan.</p>
  <details>
  <summary><h3>A. Perbedaan free-drive mode teach manual dan HGC pada mode otomatis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan tujuan, kondisi operasi, dan pengawasan keselamatan pada gerak bebas saat pemrograman manual dan HGC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Jelaskan bahwa free-drive pada pengajaran manual membantu operator memindahkan robot untuk mengajar titik, sedangkan HGC memungkinkan operator memandu gerak dalam fungsi kolaboratif yang dirancang dan dinilai risikonya.</p>
  <h4>Poin bahasan</h4><p>Bandingkan mode aktif, sumber perintah gerak, kondisi kecepatan, perangkat kendali, dan akses manusia ke ruang kerja. Nama mode pada antarmuka bukan bukti bahwa fungsi keselamatannya setara atau memenuhi standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Free-drive berarti robot dapat digerakkan secara manual dalam mode pengajaran sesuai rancangan produsen. HGC berarti gerak robot dipandu operator melalui perangkat kendali, dengan fungsi keselamatan dan batas operasi yang ditentukan aplikasi. (Rujukan: ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap mode, identifikasi pemilih mode, sumber perintah, batas kecepatan, pemantauan keselamatan, dan tindakan berhenti. Verifikasi perilaku aktual melalui uji penerimaan; jangan menyimpulkan fungsi HGC hanya dari adanya pegangan sensitif gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel perakitan, teknisi mengajar titik lintasan dengan free-drive saat siklus otomatis dinonaktifkan; operator kemudian memakai HGC yang tervalidasi untuk memandu robot pada tugas kolaboratif. Latihan: catat tiga perbedaan keselamatan antara kedua mode pada sel kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan kecepatan universal atau menyatakan bahwa setiap free-drive merupakan HGC. Nilai batas, rancangan fungsi keselamatan, dan kriteria penerimaan harus ditentukan bagi robot, perkakas, tugas, serta lingkungan tertentu.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 membahas persyaratan keselamatan robot industri, sedangkan ISO 10218-2:2025 membahas aplikasi dan sel robot. ISO/TS 15066:2016 tetap relevan sebagai konteks teknis kolaborasi, dengan status revisi masa depan ISO/AWI 15066-1.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap gerak bebas saat pengajaran otomatis aman untuk kolaborasi atau mengaktifkan HGC tanpa penilaian risiko. Keduanya mengabaikan perbedaan tujuan operasi, pengawasan, dan konfigurasi keselamatan yang diperlukan.</p>
  </details>
  <details>
  <summary><h3>B. Persyaratan perangkat enabling tiga posisi dan tombol hold-to-run</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan fungsi kendali operator dan prinsip verifikasi perangkat enabling serta tombol hold-to-run.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Uraikan bagaimana perangkat enabling tiga posisi dan tombol hold-to-run dapat mengaitkan perintah gerak dengan tindakan operator. Pemilihan perangkat dan logika harus sesuai standar yang berlaku, penilaian risiko, dan instruksi produsen.</p>
  <h4>Poin bahasan</h4><p>Periksa posisi netral, posisi aktif, respons saat dilepas, respons saat ditekan penuh, serta kondisi gangguan. Pastikan tombol hold-to-run hanya mengizinkan gerak selama ditekan dan pelepasannya memicu respons berhenti yang dirancang.</p>
  <h4>Definisi &amp; notasi</h4><p>Perangkat enabling tiga posisi memiliki keadaan dilepas, ditekan pada posisi kerja, dan ditekan penuh. Hold-to-run adalah kendali yang memerlukan tindakan terus-menerus untuk mempertahankan perintah, bukan izin permanen setelah satu tekanan. (Rujukan: ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji setiap keadaan perangkat saat robot dalam kondisi uji aman: gerak hanya mungkin pada keadaan yang diizinkan, dan pelepasan atau tekanan penuh menghasilkan respons yang ditetapkan. Catat waktu respons, indikasi status, serta hasil uji kesalahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam uji meja, pelepasan perangkat menghentikan perintah pandu, tekanan kerja mengizinkan gerak terbatas, dan tekanan penuh membatalkan izin. Latihan: susun tabel uji berisi tiga keadaan perangkat, perintah yang diharapkan, dan hasil berhenti.</p>
  <h4>Batas Cakupan</h4><p>Deskripsi ini bukan spesifikasi rangkaian atau klaim tingkat kinerja. Arsitektur, kategori, tingkat kinerja, dan validasi ditetapkan dari penilaian risiko serta persyaratan standar untuk fungsi keselamatan terkait.</p>
  <h4>Keterkaitan</h4><p>ISO 13849-1:2023 menyediakan prinsip desain bagian sistem kendali terkait keselamatan, termasuk PL a sampai e dan kategori B sampai 4. ISO 10218-1:2025 menjadi rujukan persyaratan keselamatan robot industri yang relevan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap tombol hold-to-run biasa otomatis menjadi perangkat keselamatan, atau menganggap semua perangkat tiga posisi memiliki logika identik. Pengkabelan, diagnostik, antarmuka, dan respons berhenti perlu divalidasi pada sistem terpasang.</p>
  </details>
  <details>
  <summary><h3>C. Pembatasan kecepatan pandu dan pemantauan torsi gaya operator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan penetapan kecepatan dan gaya pandu melalui analisis bahaya serta pengujian pada aplikasi sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terangkan hubungan antara kecepatan pandu, gaya operator, respons kendali, dan risiko kontak. Batas harus ditetapkan serta diverifikasi untuk konfigurasi lengkap, bukan dipilih dari satu angka umum tanpa konteks.</p>
  <h4>Poin bahasan</h4><p>Tinjau massa robot dan perkakas, arah gerak, kemampuan pengereman, permukaan kontak, respons sensor, serta kemungkinan gerak tak terduga. Pantau torsi atau gaya operator hanya melalui fungsi yang sesuai tujuan keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan pandu adalah laju gerak robot saat diarahkan operator, dinyatakan dalam mm/s atau m/s. Torsi merupakan momen gaya, sedangkan gaya operator adalah masukan interaksi; keduanya bukan besaran yang dapat dipertukarkan. (Rujukan: ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kecepatan aktual pada titik paling cepat dan uji penghentian pada kondisi beban terburuk yang ditetapkan. Tetapkan ambang gaya atau torsi dari analisis risiko, lalu validasi sensor, toleransi, waktu respons, dan perilaku saat gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika robot bergerak 120 mm dalam 2 s pada uji pandu, kecepatan rata-ratanya 60 mm/s; nilai puncak tetap perlu diukur terpisah. Latihan: rancang pencatatan uji untuk membandingkan kecepatan rata-rata dan puncak pada tiga lintasan.</p>
  <h4>Batas Cakupan</h4><p>Contoh pengukuran tidak menetapkan batas kecepatan yang aman bagi semua robot. Nilai yang diterima bergantung pada geometri, massa, tugas, kontak yang mungkin terjadi, sistem pengereman, dan hasil penilaian risiko.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 mencakup aplikasi dan sel robot serta menyerap isi kolaboratif ISO/TS 15066:2016. Annex M membahas tabel biomekanik dan Annex N metode pengukuran; gunakan angka sesuai wilayah tubuh dan jenis kontak.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai kecepatan rata-rata sebagai batas puncak, mengabaikan massa perkakas, atau menyamakan ambang sensor dengan batas cedera. Pengukuran harus mencerminkan kondisi terburuk yang masuk akal pada aplikasi.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen zona batas ruang kerja dan pencegahan titik singularitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembatasan ruang gerak dan pengendalian perubahan kinematika yang dapat mengejutkan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ajarkan penetapan batas ruang kerja HGC agar lintasan tidak memasuki area berbahaya, menabrak perlengkapan, atau menghasilkan gerak tak terkendali saat konfigurasi lengan mendekati singularitas.</p>
  <h4>Poin bahasan</h4><p>Petakan batas mekanis dan batas keselamatan, zona operator, benda kerja, perkakas, serta area terlarang. Evaluasi orientasi, konfigurasi sendi, kecepatan sudut, dan perubahan kecil masukan dekat singularitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik singularitas adalah konfigurasi kinematika ketika kemampuan gerak tertentu kehilangan rank atau menjadi buruk kondisinya. Zona batas ruang kerja ialah wilayah yang geraknya dibatasi melalui rancangan dan fungsi keselamatan tervalidasi. (Rujukan: ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun model zona dari geometri robot, perkakas, benda kerja, dan jangkauan manusia; verifikasi batas dengan pengukuran. Gunakan perencanaan lintasan yang menghindari singularitas, serta uji respons saat robot mendekati batas dan kondisi berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot enam sumbu memandu komponen di dekat pagar; pemetaan menunjukkan area 150 mm di balik pagar sebagai zona terlarang, lalu lintasan diuji agar tidak memasukinya. Latihan: gambar zona kerja satu sel dan tandai tiga bahaya gerak.</p>
  <h4>Batas Cakupan</h4><p>Jarak contoh bukan ukuran perlindungan universal. Penentuan posisi pengaman terhadap pendekatan manusia memerlukan analisis aplikasi; jangan mengganti validasi batas keselamatan dengan tampilan zona pada antarmuka pemrograman.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 memberikan prinsip penilaian dan pengurangan risiko. ISO 13855:2010 membahas penempatan pengaman terhadap kecepatan pendekatan bagian tubuh manusia; penerapannya bergantung pada jenis pengaman dan konfigurasi sel.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah hanya membatasi posisi TCP tanpa memeriksa volume perkakas dan lengan, atau memperlakukan singularitas sebagai sekadar peringatan perangkat lunak. Validasi seluruh lintasan dan respons sistem diperlukan.</p>
  </details>
  <details>
  <summary><h3>E. Urutan transisi aman antara mode HGC dan operasi otomatis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun prinsip transisi mode agar perubahan kewenangan gerak tidak menimbulkan gerakan tak terduga atau paparan manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Jelaskan bahwa pergantian dari HGC ke otomatis, atau sebaliknya, harus disengaja, terindikasi, dan disertai pemeriksaan kondisi keselamatan sebelum gerak berikutnya diizinkan.</p>
  <h4>Poin bahasan</h4><p>Periksa keadaan robot, posisi operator, perangkat enabling, pemilih mode, pelindung, zona, program, dan status fungsi keselamatan. Pastikan penghentian atau pelepasan kendali terjadi sebelum izin mode baru diberikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi mode adalah perubahan terkendali antara HGC dan operasi otomatis. Interlock mencegah keadaan atau perintah yang tidak kompatibel, sedangkan indikasi mode memberi informasi yang jelas kepada operator. (Rujukan: ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan gerak, lepaskan kendali pandu, pilih mode baru melalui mekanisme yang ditetapkan, verifikasi indikator dan zona aman, lalu aktifkan kembali sesuai prosedur. Uji bahwa perintah lama tidak tertahan setelah pergantian.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator memandu robot ke posisi inspeksi, menghentikan gerak, melepas perangkat enabling, memeriksa area, lalu memilih otomatis dan memulai siklus melalui prosedur sel. Latihan: tulis urutan transisi balik dari otomatis ke HGC beserta pemeriksaan tiap langkah.</p>
  <h4>Batas Cakupan</h4><p>Urutan tersebut merupakan kerangka operasional, bukan urutan wajib universal atau pengganti petunjuk produsen. Validasi antarmuka, akses kendali, interlock, dan respons keselamatan untuk konfigurasi sel yang sebenarnya.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 dan ISO 10218-2:2025 terbit 5 Februari 2025; Part 2 mencakup Annex C PL/SIL, Annex M biomekanik, dan Annex N metode ukur. Perhatikan pula keamanan siber keselamatan dalam desain sistem.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap pemilihan mode saja menjamin keadaan aman, memulai otomatis saat operator masih dalam zona, atau membiarkan perintah HGC tetap aktif. Periksa pula kepatuhan pasar: Regulation (EU) 2023/1230 berlaku 20 Januari 2027, dan ANSI/A3 R15.06-2025 mengadopsi standar nasional AS; Part 3 untuk pengguna terbit Januari 2026.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Desain End-of-Arm Tooling (EOAT) dan Benda Kerja Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengurangan bahaya kontak yang berasal dari EOAT dan benda kerja melalui desain, pemilihan material, serta pengendalian energi mekanik dan termal. Pembahasan merupakan dasar desain dan penilaian risiko, bukan pengganti validasi aplikasi, pengukuran, atau kepatuhan terhadap standar yang berlaku.</p>
  <details>
  <summary><h3>A. Eliminasi sudut tajam, penerapan radius tepi, dan profil tumpul</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengurangi potensi luka dan tekanan kontak dengan menghilangkan ujung tajam serta mengendalikan geometri tepi EOAT dan benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Rancang permukaan kontak yang tidak memiliki gerigi, burr, atau sudut tajam yang tidak diperlukan. Radius tepi dan profil tumpul mengurangi konsentrasi tekanan, tetapi tidak dengan sendirinya membuktikan bahwa kontak dengan manusia aman.</p>
  <h4>Poin bahasan</h4><p>Periksa tepi hasil pemotongan, lubang, rahang gripper, baut, dan sambungan. Tetapkan radius minimum berdasarkan material, proses manufaktur, gaya kontak, aksesibilitas, serta hasil penilaian risiko; verifikasi ulang setelah keausan atau perubahan alat.</p>
  <h4>Definisi &amp; notasi</h4><p>Radius tepi r adalah jari-jari lengkung pada peralihan dua permukaan. Burr ialah tonjolan sisa proses pemesinan. Luas kontak A dan gaya normal F memengaruhi tekanan nominal p, tetapi tekanan lokal dapat lebih tinggi akibat bentuk aktual. (Rujukan: ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan p = F/A sebagai penyaringan awal, bukan bukti keselamatan. Petakan tepi yang dapat dijangkau, hilangkan burr, ukur radius dengan alat sesuai toleransi, lalu evaluasi kondisi kontak representatif dan validasi melalui penilaian risiko ISO 12100:2010.</p>
  <h4>Contoh &amp; latihan</h4><p>Rahang baja dengan tepi berjari-jari 0,5 mm masih dapat melukai saat gaya kontak terpusat; perancang mengubah profil menjadi lengkung 3 mm dan memeriksa kekuatan cengkeram. Latihan: tentukan tiga tepi pada gripper penjepit pelat yang perlu diperiksa sebelum uji kontak.</p>
  <h4>Batas Cakupan</h4><p>Radius yang lebih besar tidak menjamin hilangnya bahaya apabila gaya, kecepatan, massa, atau kekakuan tetap tinggi. Nilai radius contoh bukan persyaratan universal, dan standar yang dirujuk tidak boleh ditafsirkan sebagai satu angka radius aman untuk semua aplikasi.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 mendukung identifikasi bahaya dan pengurangan risiko melalui desain. ISO 10218-2:2025 mencakup persyaratan aplikasi robot industri, sedangkan Annex M dan Annex N berkaitan dengan batas biomekanik serta metode pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tepi yang tampak tumpul pasti aman, mengukur radius pada satu lokasi saja, atau mengabaikan burr setelah perawatan merupakan kekeliruan. Pemeriksaan harus mencakup seluruh permukaan yang mungkin bersentuhan selama operasi dan gangguan.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan selubung elastomer, busa penyerap, dan elemen compliant</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah penggunaan lapisan dan elemen lentur untuk mengurangi kekakuan kontak tanpa mengabaikan cengkeraman, ketahanan, dan perilaku saat material menua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pilih selubung elastomer, busa penyerap, atau elemen compliant yang menurunkan puncak gaya kontak dan mengakomodasi variasi posisi benda kerja. Pastikan material tidak menimbulkan bahaya baru, seperti robek, terlepas, terkontaminasi, atau mengurangi kestabilan pegangan.</p>
  <h4>Poin bahasan</h4><p>Bandingkan kekerasan, ketebalan, pemulihan bentuk, ketahanan kimia, suhu kerja, kebersihan, dan perubahan sifat akibat siklus. Periksa lapisan pada kondisi baru, aus, tertekan, dan terpapar cairan proses sebelum menetapkan interval inspeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen compliant ialah komponen yang mengalami deformasi terkendali saat menerima beban. Kekakuan efektif k menyatakan perubahan gaya terhadap perpindahan. Energi yang diserap bergantung pada kurva gaya-deformasi, bukan hanya nama atau jenis busa. (Rujukan: ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan linear, gunakan F = kx dan energi tersimpan E = 1/2 kx². Uji pada rentang kompresi yang relevan, ukur gaya dan perpindahan, lalu verifikasi bahwa deformasi tidak menyebabkan benda kerja terlepas atau terjepit.</p>
  <h4>Contoh &amp; latihan</h4><p>Lapisan elastomer setebal 4 mm dengan kekakuan terukur 20 N/mm menghasilkan gaya 40 N pada kompresi 2 mm dalam pendekatan linear. Latihan: susun prosedur uji untuk membandingkan lapisan elastomer dan busa pada rahang gripper yang sama.</p>
  <h4>Batas Cakupan</h4><p>Model linear hanya pendekatan awal; busa dapat menunjukkan histeresis, pengerasan, dan deformasi permanen. Pengurangan puncak gaya tidak boleh diasumsikan tanpa pengukuran pada geometri, suhu, laju pembebanan, dan kondisi penggunaan yang mewakili aplikasi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 menyerap isi kolaboratif ISO/TS 15066:2016. Annex N menyediakan konteks metode ukur, sedangkan Annex M memuat tabel biomekanik; hasil aplikasi tetap perlu dievaluasi sesuai risiko dan kondisi kontak.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lapisan lunak selalu mengurangi risiko, memilih busa tanpa mempertimbangkan sobekan, atau tidak menguji pegangan pada kondisi basah dapat menimbulkan bahaya. Evaluasi juga perlu memastikan lapisan tidak menutupi sensor atau mengganggu fungsi pengaman.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian bahaya termal, penjepitan mekanik, dan pemotongan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengenali serta mengurangi bahaya panas, titik jepit, dan sisi pemotong pada EOAT dan benda kerja selama operasi normal maupun kondisi gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Integrasikan pengendalian bahaya termal dan mekanik ke dalam desain sel, urutan kerja, serta prosedur pemeliharaan. Pertimbangkan kontak langsung, paparan tidak sengaja, pelepasan benda kerja, dan akses tangan ketika sistem berhenti atau sedang disetel.</p>
  <h4>Poin bahasan</h4><p>Identifikasi permukaan panas, sumber panas proses, gerakan rahang, celah konvergen, pisau, dan tepi benda kerja. Pertimbangkan pelindung, isolasi, pembatasan akses, pengurangan gaya, interlock, serta prosedur isolasi energi sesuai hasil penilaian risiko.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik jepit ialah lokasi yang dapat menekan atau menjebak bagian tubuh di antara dua permukaan. Bahaya termal bergantung pada suhu, durasi, bahan, dan luas kontak; bahaya pemotongan dipengaruhi ketajaman serta gaya relatif. (Rujukan: ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan sumber bahaya menurut ISO 12100:2010, nilai paparan dan kemungkinan akses, lalu terapkan pengurangan risiko berurutan. Uji suhu permukaan pada siklus terburuk dan verifikasi fungsi pelindung serta interlock saat gangguan yang dapat diperkirakan.</p>
  <h4>Contoh &amp; latihan</h4><p>EOAT yang memindahkan komponen bersuhu 80 °C diberi pelindung berinsulasi dan zona larangan akses; suhu permukaan pegangan diukur setelah 20 menit operasi. Latihan: identifikasi dua titik jepit dan satu sumber panas pada sel pengambilan komponen hasil pemesinan.</p>
  <h4>Batas Cakupan</h4><p>Contoh suhu bukan ambang aman universal. Penilaian harus mempertimbangkan bahan, waktu kontak, lingkungan, kelompok pengguna, serta aturan produk dan yurisdiksi. Bab ini tidak menetapkan nilai suhu, jarak pelindung, atau gaya penjepitan yang berlaku untuk semua mesin.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 memberikan prinsip penilaian dan pengurangan risiko. ISO 13855:2010 membahas penempatan perangkat pelindung berdasarkan kecepatan pendekatan bagian tubuh, dan penerapannya memerlukan data serta konfigurasi sistem yang sesuai.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan tanda peringatan sebagai satu-satunya pengendalian, mengabaikan panas sisa setelah protective stop, atau menilai titik jepit hanya saat robot bergerak merupakan kesalahan. Pertimbangkan juga pembersihan, pelepasan benda macet, dan pergantian alat.</p>
  </details>
  <details>
  <summary><h3>D. Desain gripper fail-safe penahan beban saat terjadi protective stop</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mencegah benda kerja jatuh atau terlepas ketika protective stop terjadi, termasuk saat energi penggerak atau utilitas terganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Rancang gripper agar keadaan berhenti tidak langsung menghilangkan gaya penahan beban. Pilih prinsip penahanan yang sesuai dengan massa, orientasi, permukaan, risiko benturan, dan konsekuensi jatuhnya benda kerja terhadap manusia maupun peralatan.</p>
  <h4>Poin bahasan</h4><p>Evaluasi kehilangan listrik, tekanan pneumatik, vakum, komunikasi, dan kegagalan komponen. Pertimbangkan rem mekanis, pegas penjepit, katup penahan, reservoir, sensor status, serta cara pelepasan aman; setiap solusi harus diuji dalam kondisi gangguan yang relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Fail-safe berarti rancangan mengarah pada keadaan risiko yang dapat diterima saat kegagalan tertentu terjadi, bukan jaminan bebas risiko. G ialah beban gravitasi, m massa benda, g percepatan gravitasi, dan S faktor desain yang ditetapkan melalui analisis. (Rujukan: ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung G = mg, lalu tentukan kapasitas penahan dengan margin yang dibenarkan untuk orientasi, percepatan, gesekan, dan ketidakpastian. Simulasikan protective stop serta hilangnya utilitas, kemudian ukur perpindahan dan pastikan benda tetap tertahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Benda 3 kg menghasilkan beban statis sekitar 29,4 N pada g = 9,8 m/s²; gripper tidak boleh dinilai hanya dari angka ini jika robot berakselerasi. Latihan: rancang urutan uji kehilangan tekanan untuk gripper pneumatik yang membawa komponen di atas meja.</p>
  <h4>Batas Cakupan</h4><p>Nilai kapasitas dan faktor desain harus ditetapkan untuk aplikasi, bukan disalin dari contoh. Protective stop tidak selalu memutus semua energi, sehingga analisis perlu mengidentifikasi jenis penghentian, sumber daya tersisa, serta respons kontrol yang tervalidasi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 menetapkan persyaratan keselamatan robot industri; ISO 10218-2:2025 membahas aplikasi dan sel robot. Fungsi kontrol terkait keselamatan perlu dirancang dan divalidasi menurut ISO 13849-1:2023 atau pendekatan SIL yang berlaku.</p>
  <h4>Kesalahan umum</h4><p>Menganggap protective stop selalu mempertahankan tekanan, memakai vakum tanpa memeriksa kebocoran, atau menguji hanya dengan benda ringan dapat menyembunyikan kegagalan. Jangan mengandalkan sinyal berhenti sebagai satu-satunya cara mencegah benda jatuh.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh geometri benda kerja logam terhadap batas tekanan PFL</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menjelaskan bagaimana bentuk benda kerja logam memengaruhi luas kontak, tekanan lokal, dan penilaian daya serta gaya terbatas (PFL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan geometri aktual untuk menilai risiko kontak PFL, bukan hanya massa atau material benda kerja. Tepi, tonjolan, kelengkungan, dan permukaan sempit dapat meningkatkan tekanan lokal meskipun gaya total tampak rendah.</p>
  <h4>Poin bahasan</h4><p>Petakan wilayah kontak yang mungkin, arah gerak relatif, luas kontak efektif, dan bagian tubuh yang dapat terkena. Bedakan benturan transien dari kontak kuasi-statik dan pertimbangkan apakah benda kerja menahan atau menjebak tubuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan nominal p adalah gaya normal F dibagi luas kontak A. Kontak aktual dapat berubah karena deformasi dan geometri. ISO/TS 15066:2016 mencantumkan 12 wilayah tubuh dan 29 area pada tabel A.2. (Rujukan: ISO 10218-2:2025; ISO/TS 15066:2016.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan p = F/A sebagai perkiraan awal, lalu ukur gaya dan tekanan dengan metode yang sesuai. Annex M ISO 10218-2:2025 memuat tabel biomekanik dan Annex N membahas metode ukur; verifikasi kondisi kontak yang mewakili aplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya 65 N pada bidang kontak 1 cm² menghasilkan tekanan nominal 65 N/cm², sedangkan bidang 0,25 cm² menghasilkan 260 N/cm². Latihan: bandingkan risiko kontak pada pelat datar dan tepi pelat dengan gaya normal sama.</p>
  <h4>Batas Cakupan</h4><p>Nilai tabel biomekanik bukan izin desain tanpa evaluasi sistem. Contoh perhitungan mengasumsikan tekanan merata, yang jarang tepat pada tepi logam; nilai aktual bergantung pada sensor, geometri, orientasi, dan kondisi uji.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 terbit 4 Februari 2016 dan berstatus 90.92 untuk revisi masa depan ISO/AWI 15066-1. ISO 10218-2:2025 menyerap isi kolaboratifnya; untuk pasar, perhatikan Regulation (EU) 2023/1230 yang berlaku 20 Januari 2027 dan ANSI/A3 R15.06-2025.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas gaya tanpa memeriksa tekanan, menganggap bidang datar mewakili kontak tepi, atau menerapkan pengali transien 2 kali pada kepala, wajah, dan leher depan adalah kesalahan. Pengali tersebut hanya berlaku untuk wilayah di luar area itu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perangkat Pengaman Sel Robot Kolaboratif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, penempatan, dan integrasi perangkat pengaman pada sel robot kolaboratif berdasarkan penilaian risiko dan standar yang relevan. Pembahasan tidak menggantikan validasi desain, pengukuran waktu henti, pemeriksaan kepatuhan, atau petunjuk produsen perangkat.</p>
  <details>
  <summary><h3>A. Pemindai laser keselamatan (safety laser scanner) untuk proteksi lantai</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan pemindai keselamatan untuk mendeteksi orang yang mendekati atau memasuki zona lantai sel robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan fungsi zona peringatan dan zona proteksi, lalu memeriksa apakah pemindai menghentikan gerak berbahaya sebelum seseorang mencapai area yang berisiko.</p>
  <h4>Poin bahasan</h4><p>Bahas bidang deteksi, konfigurasi zona, pantulan dan penghalang, permukaan lantai, ketinggian pemasangan, waktu respons, keluaran keselamatan, serta verifikasi zona dari seluruh arah akses yang mungkin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemindai laser keselamatan mendeteksi objek pada bidang yang dikonfigurasi dan mengirimkan keluaran keselamatan. S_p adalah jarak pemisahan, T_r waktu respons sistem, T_s waktu henti mesin, dan C tambahan untuk jangkauan atau intrusi. (Rujukan: ISO 13855:2010; ISO 13849-1:2023; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan yang sesuai, gunakan hubungan dasar S_p = K × T + C dari ISO 13855:2010; tentukan K dan C sesuai arah pendekatan serta geometri, ukur waktu respons total, lalu validasi zona secara fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika K = 1.600 mm/s, T = 0,30 s, dan C = 850 mm, jarak dasar S_p = 1.330 mm. Latihan: hitung S_p untuk T = 0,25 s dengan K dan C yang sama.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dasar bukan bukti keselamatan lengkap; pemilihan nilai bergantung pada konfigurasi, pendekatan, dan standar yang berlaku. Jangan menganggap pemindai mendeteksi bagian tubuh yang berada di luar bidang pemindaian.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 membahas posisi pengaman terhadap kecepatan pendekatan bagian tubuh. ISO 12100:2010 menjadi dasar penilaian risiko, sedangkan ISO 13849-1:2023 mendukung perancangan bagian sistem kendali terkait keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengabaikan waktu henti terukur, membuat zona dengan celah tak terpantau, atau menganggap zona peringatan sebagai fungsi keselamatan. Uji kembali seluruh konfigurasi setelah perubahan tata letak.</p>
  </details>
  <details>
  <summary><h3>B. Tirai cahaya optoelektronik (AOPD) dan matras peka tekanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan tirai cahaya dan matras peka tekanan sebagai sarana deteksi akses atau keberadaan orang di sekitar sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencocokkan karakteristik AOPD atau matras dengan bentuk akses, perilaku operator, serta kebutuhan penghentian dan pengamanan gerak robot.</p>
  <h4>Poin bahasan</h4><p>Bahas resolusi deteksi, jarak pemasangan, blanking dan muting bila diizinkan, zona matras, tepi yang tidak aktif, kondisi permukaan, kabel, keluaran keselamatan, serta pengujian rutin.</p>
  <h4>Definisi &amp; notasi</h4><p>AOPD adalah perangkat pelindung optoelektronik aktif yang mendeteksi interupsi berkas. Matras peka tekanan mendeteksi beban pada permukaan. Resolusi d adalah ukuran objek uji terkecil yang dirancang dapat terdeteksi. (Rujukan: ISO 13855:2010; ISO 13849-1:2023; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jarak pengaman menurut ISO 13855:2010 dengan parameter yang cocok untuk jenis pengaman, resolusi, arah pendekatan, serta waktu henti. Uji AOPD memakai batang uji yang ditentukan produsen dan matras pada seluruh area aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>AOPD dengan resolusi 14 mm dipasang pada akses depan; batang uji 14 mm harus memicu fungsi pengaman di seluruh tinggi terlindungi. Latihan: susun tiga titik uji untuk memeriksa tepi matras di jalur operator.</p>
  <h4>Batas Cakupan</h4><p>Perangkat ini tidak otomatis mencegah orang terperangkap di dalam sel atau menjamin perlindungan terhadap jangkauan di atas, bawah, maupun sekeliling bidang deteksi. Evaluasi akses dan skenario penyelamatan secara terpisah.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 membantu menentukan posisi pengaman, sementara ISO 13849-1:2023 membantu menetapkan rancangan bagian kendali keselamatan sesuai tingkat kinerja yang ditentukan dari penilaian risiko.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan waktu henti ketika menentukan jarak, menutup sebagian matras dengan benda tetap, atau menggunakan muting tanpa validasi. Perubahan resolusi atau tata letak mengharuskan evaluasi ulang.</p>
  </details>
  <details>
  <summary><h3>C. Pagar pembatas fisik dan sakelar interlock berkode magnetik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pagar dan interlock pintu sebagai pengendali akses fisik ke bahaya yang tidak dapat dikendalikan hanya dengan deteksi kehadiran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan bagaimana pagar, pintu akses, dan sakelar interlock bekerja bersama untuk mencegah atau menghentikan gerak berbahaya saat akses terbuka.</p>
  <h4>Poin bahasan</h4><p>Bahas kekuatan dan tinggi pagar, celah akses, titik panjat, penguncian pintu bila diperlukan, kode aktuator, pemasangan, pemantauan status, serta cara mencegah manipulasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock adalah perangkat yang mengaitkan posisi pengaman dengan fungsi kendali. Sakelar berkode magnetik mengenali aktuator tertentu, tetapi tingkat perlindungan terhadap manipulasi bergantung pada desain dan spesifikasi produsen. (Rujukan: ISO 13855:2010; ISO 13849-1:2023; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan akses dan bahaya melalui penilaian risiko ISO 12100:2010, tentukan kebutuhan interlock dan penguncian, lalu verifikasi penghentian sebelum akses ke bahaya dimungkinkan. Uji setiap pintu dan kondisi kegagalan yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu servis di sisi robot memakai sakelar berkode dan penguncian sampai gerak berhenti; pembukaan pintu memicu penghentian yang telah ditentukan. Latihan: identifikasi dua cara seseorang mungkin mengakses bahaya tanpa membuka pintu tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pagar bukan pengganti penilaian risiko dan interlock tidak dengan sendirinya menentukan tingkat kinerja keselamatan. Jarak, struktur, penguncian, dan waktu pelepasan akses perlu dinilai untuk instalasi aktual.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 membahas persyaratan keselamatan aplikasi robot industri dan sel robot. ISO 13849-1:2023 menyediakan kerangka kategori B–4 dan tingkat kinerja PL a–e untuk bagian kendali keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum mencakup mengandalkan kode magnetik saja untuk mencegah manipulasi, membiarkan celah pagar mudah dijangkau, serta membuka kunci sebelum gerak berbahaya berhenti. Validasi mencakup fungsi pintu dan penguncian.</p>
  </details>
  <details>
  <summary><h3>D. Penempatan tombol Emergency Stop, reset manual, dan indikator visual</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan penempatan sarana penghentian darurat, reset, dan indikasi status agar mudah dikenali tanpa menimbulkan asumsi keselamatan yang keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merencanakan lokasi tombol dan indikator berdasarkan akses operator, keadaan darurat yang diperkirakan, serta kebutuhan pemulihan yang terkendali.</p>
  <h4>Poin bahasan</h4><p>Bahas jangkauan tombol, visibilitas, akses dari stasiun kerja dan pintu, pembedaan reset dari mulai ulang, indikasi mode, status pengaman, dan prosedur pemeriksaan sebelum pemulihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Emergency Stop adalah fungsi pelengkap untuk menghentikan bahaya dalam keadaan darurat, bukan pengganti pengaman. Reset manual mengakui pemulihan kondisi, sedangkan indikator visual menyampaikan status yang ditetapkan sistem. (Rujukan: ISO 13855:2010; ISO 13849-1:2023; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan posisi operator dan akses, tempatkan tombol agar mudah dijangkau tanpa memasuki bahaya, lalu verifikasi penghentian dan reset. Reset tidak boleh langsung memulai gerak; mulai ulang memerlukan tindakan terpisah dan disengaja.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel dengan pintu depan dan stasiun ajar memiliki tombol Emergency Stop di kedua lokasi, reset di luar zona berbahaya, serta lampu status yang terlihat dari pintu. Latihan: rancang urutan pemulihan setelah pintu dibuka.</p>
  <h4>Batas Cakupan</h4><p>Warna lampu atau keberadaan tombol tidak membuktikan pencapaian tingkat kinerja tertentu. Rancangan fungsi, perangkat, lokasi, dan pengujian harus mengikuti standar yang berlaku serta penilaian risiko aplikasi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 menetapkan kerangka keselamatan aplikasi dan sel robot; ISO 13849-1:2023 mendukung rancangan fungsi kendali terkait keselamatan. ISO 12100:2010 membantu menentukan kebutuhan berdasarkan bahaya dan penggunaan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menempatkan reset di dalam area yang tidak terlihat, menyamakan reset dengan start, atau memakai indikator yang tidak menjelaskan statusnya. Pastikan operator dapat memastikan zona aman sebelum melakukan reset.</p>
  </details>
  <details>
  <summary><h3>E. Aturan jarak pemasangan dan resolusi deteksi berdasarkan ISO 13855</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan penggunaan prinsip jarak pengaman dan resolusi deteksi dengan mempertimbangkan pendekatan manusia serta waktu respons sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak awal pengaman, mengenali variabel yang memengaruhinya, dan menjelaskan mengapa hasil perhitungan perlu divalidasi pada mesin terpasang.</p>
  <h4>Poin bahasan</h4><p>Bahas kecepatan pendekatan, waktu respons perangkat dan kendali, waktu henti, jangkauan melewati pengaman, resolusi, arah pendekatan, serta pengukuran dalam kondisi operasi yang representatif.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 13855:2010 membahas posisi pengaman terhadap kecepatan pendekatan bagian tubuh. S adalah jarak pengaman, K kecepatan pendekatan yang berlaku, T waktu keseluruhan, dan C tambahan sesuai pengaman serta geometri. (Rujukan: ISO 13855:2010; ISO 13849-1:2023; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bentuk dasar S = K × T + C hanya setelah memilih ketentuan yang sesuai dengan pengaman dan pendekatan. T mencakup waktu respons relevan sampai bahaya berhenti; ukur waktu henti dan hitung ulang bila kondisi berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan K = 1.600 mm/s, T = 0,20 s, dan C = 120 mm, hasil dasar S = 440 mm. Latihan: hitung jarak untuk nilai K dan C tersebut jika T terukur menjadi 0,28 s.</p>
  <h4>Batas Cakupan</h4><p>Nilai contoh tidak berlaku universal dan bukan kutipan angka wajib untuk semua jenis perangkat. Gunakan aturan lengkap ISO 13855:2010 dan instruksi produsen; perhitungkan kemungkinan menjangkau melewati atau mengitari pengaman.</p>
  <h4>Keterkaitan</h4><p>ISO 13855:2010 berhubungan langsung dengan AOPD, pemindai, dan pengaman lain yang memerlukan posisi tertentu. Penilaian risiko ISO 12100:2010 serta rancangan kendali menurut ISO 13849-1:2023 melengkapi analisis.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai waktu respons katalog tanpa waktu kendali dan berhenti, memilih resolusi tanpa menilai jangkauan, atau membulatkan jarak ke bawah. Catat asumsi, hasil ukur, dan konfigurasi saat validasi.</p>
  </details>
  <details>
  <summary><h3>F. Integrasi kanal ganda safety I/O antara perangkat luar dan kontroler robot</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas integrasi sinyal keselamatan dari perangkat lapangan ke kontroler robot, termasuk pengujian jalur dan respons terhadap gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merancang dan memeriksa alur kanal ganda dari perangkat pengaman menuju fungsi keselamatan robot tanpa menganggap jumlah kanal saja membuktikan integritas sistem.</p>
  <h4>Poin bahasan</h4><p>Bahas pemetaan terminal, kanal independen, deteksi ketidakselarasan, diagnostik, reset, penghentian yang ditetapkan, sambungan pelindung, konfigurasi kontroler, dan validasi dengan dokumentasi perangkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Safety I/O adalah masukan dan keluaran yang dirancang untuk fungsi keselamatan. Kanal ganda menyediakan jalur sinyal redundan; PLr adalah tingkat kinerja yang diperlukan, ditentukan melalui penilaian risiko aplikasi. (Rujukan: ISO 13855:2010; ISO 13849-1:2023; ISO 10218-2:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan PLr, arsitektur, dan diagnostik yang diperlukan menggunakan ISO 13849-1:2023; cocokkan spesifikasi perangkat dan kontroler. Uji kedua kanal, deteksi gangguan, waktu respons, reset, dan penghentian dalam semua mode yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua keluaran keselamatan AOPD dihubungkan ke masukan kanal ganda kontroler; pemutusan satu konduktor harus menghasilkan respons aman yang ditentukan. Latihan: buat tabel uji untuk kanal A, kanal B, dan reset setelah gangguan.</p>
  <h4>Batas Cakupan</h4><p>Contoh tersebut tidak menentukan skema terminal atau PL tertentu. Ikuti diagram produsen, aturan instalasi, dan validasi sistem lengkap; jangan mengubah rangkaian keselamatan tanpa analisis dampak dan pengujian ulang.</p>
  <h4>Keterkaitan</h4><p>ISO 13849-1:2023 mencakup prinsip desain bagian sistem kendali terkait keselamatan, termasuk PL a–e dan kategori B–4. ISO 10218-2:2025 memiliki Annex C tentang PL/SIL dalam konteks keselamatan aplikasi robot.</p>
  <h4>Kesalahan umum</h4><p>Jangan menjumper kanal, mengabaikan ketidakselarasan, atau menganggap masukan biasa setara dengan masukan keselamatan. Dokumentasikan konfigurasi, bukti pengujian, dan perubahan perangkat lunak sebagai bagian validasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Keamanan Siber Keselamatan Robot (ISO 10218-1:2025)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana ancaman siber dapat merusak atau mengubah fungsi keselamatan robot, serta langkah pengendalian teknis dan operasional yang relevan. Pembahasan berfokus pada prinsip dan praktik rekayasa, bukan pengganti penilaian risiko, petunjuk produsen, atau pemeriksaan kepatuhan terhadap standar lengkap.</p>
  <details>
  <summary><h3>A. Keterkaitan ancaman siber dengan keutuhan fungsi keselamatan fisik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan gangguan siber dengan kemampuan sistem mempertahankan keadaan aman secara fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa keamanan siber menjadi bagian dari perlindungan keselamatan ketika serangan atau perubahan tidak sah dapat mengganggu penghentian aman, pembatasan gerak, atau fungsi pelindung pada robot industri.</p>
  <h4>Poin bahasan</h4><p>ISO 10218-1:2025, edisi ketiga yang terbit 5 Februari 2025, mencakup keamanan siber terkait keselamatan robot. Analisis perlu menelusuri hubungan antara aset, ancaman, perubahan kendali, dan kemungkinan cedera.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi keselamatan ialah fungsi kendali yang mengurangi risiko dengan membawa atau mempertahankan mesin pada keadaan aman. Keutuhan berarti fungsi tersebut tetap benar, tersedia, dan terlindung dari perubahan tidak berwenang. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan urutan: identifikasi fungsi keselamatan, tentukan aset dan jalur komunikasi, catat ancaman, telusuri dampak terhadap gerak, lalu verifikasi pengendalian risiko. ISO 12100:2010 memberi kerangka umum penilaian dan pengurangan risiko mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika perubahan jaringan menghapus batas gerak terkonfigurasi, robot dapat memasuki area operator; isolasi sumber perubahan, hentikan operasi, dan verifikasi konfigurasi serta fungsi pelindung sebelum mulai kembali. Latihan: petakan tiga ancaman siber yang dapat memengaruhi penghentian aman pada satu sel robot.</p>
  <h4>Batas Cakupan</h4><p>Analisis ancaman siber tidak dengan sendirinya membuktikan tingkat kinerja keselamatan atau ketahanan terhadap semua serangan. Keputusan penerimaan harus mempertimbangkan dokumentasi produsen, arsitektur sistem, penggunaan yang dimaksud, dan hasil verifikasi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 membahas aplikasi robot dan sel robot, termasuk aspek kolaboratif yang sebelumnya tercakup dalam ISO/TS 15066:2016. ISO 13849-1:2023 mengatur prinsip perancangan bagian sistem kendali yang terkait keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap firewall atau antivirus sebagai bukti bahwa fungsi keselamatan tetap utuh. Pengendalian siber perlu dilengkapi pemeriksaan perilaku fisik, pengujian fungsi, dan tata kelola perubahan konfigurasi.</p>
  </details>
  <details>
  <summary><h3>B. Penilaian risiko siber terhadap parameter kecepatan, torsi, dan batas ruang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun cara menilai dampak perubahan parameter gerak terhadap risiko fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu pembaca menilai apakah akses atau perubahan siber terhadap kecepatan, torsi, dan batas ruang dapat memperbesar paparan bahaya, mengurangi jarak aman, atau melemahkan strategi perlindungan yang telah ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Catat nilai yang disetujui, batas yang dikonfigurasi, hak pihak yang dapat mengubahnya, dan cara mendeteksi perubahan. Kaitkan setiap parameter dengan skenario gerak, keberadaan manusia, serta respons keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan translasi dinyatakan dalam mm/s, torsi dalam N·m, dan batas ruang dalam koordinat atau zona yang terdokumentasi. Nilai rujukan adalah konfigurasi yang disahkan untuk tugas dan sel tertentu. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan perubahan Δp = p_aktual − p_rujukan untuk setiap parameter, lalu telusuri dampaknya pada skenario bahaya. Jangan menganggap selisih kecil aman tanpa membandingkannya dengan batas tervalidasi dan hasil penilaian risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Konfigurasi kecepatan 250 mm/s berubah menjadi 400 mm/s setelah akun pemeliharaan disalahgunakan; selisihnya 150 mm/s. Tahan produksi dan lakukan pemeriksaan ulang. Latihan: susun daftar bukti untuk menilai perubahan batas ruang zona kerja 1,2 m menjadi 1,5 m.</p>
  <h4>Batas Cakupan</h4><p>Contoh perbandingan parameter bukan batas aman universal. Nilai yang dapat diterima bergantung pada robot, perkakas, benda kerja, tata letak, metode operasi, dan hasil penilaian risiko pada aplikasi aktual.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 membantu menilai bahaya dan memilih pengurangan risiko. ISO 13855:2010 membahas penempatan pelindung dengan mempertimbangkan kecepatan pendekatan bagian tubuh, bukan pengesahan otomatis atas perubahan parameter robot.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memeriksa setelan kecepatan saja, tetapi mengabaikan torsi, zona, mode operasi, dan perubahan perkakas. Pemeriksaan harus mencakup konfigurasi yang saling terkait serta dampaknya pada fungsi keselamatan.</p>
  </details>
  <details>
  <summary><h3>C. Penguatan jaringan: penonaktifan port TCP/UDP dan layanan tak terpakai</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengurangan permukaan serangan tanpa memutus komunikasi yang diperlukan untuk keselamatan dan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi layanan jaringan yang tidak diperlukan pada pengendali robot dan perangkat sel, sambil mempertahankan komunikasi yang telah dinilai perlu, didokumentasikan, dan diuji untuk operasi maupun fungsi keselamatan.</p>
  <h4>Poin bahasan</h4><p>Inventarisasi port TCP/UDP dan layanan aktif, pemilik layanan, arah koneksi, perangkat asal, serta tujuan. Nonaktifkan hanya layanan yang tidak diperlukan setelah tinjauan produsen dan pengujian dampaknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Port TCP/UDP adalah titik komunikasi logis bagi layanan jaringan. Permukaan serangan ialah jalur yang dapat dimanfaatkan untuk mengakses atau memengaruhi sistem; daftar port saja tidak menggambarkan seluruh risiko. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kondisi awal, petakan aliran komunikasi yang diizinkan, nonaktifkan satu layanan yang disetujui, lalu uji fungsi robot dan keselamatan. Simpan hasil, pemilik perubahan, waktu, serta prosedur pemulihan konfigurasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit menemukan layanan akses jarak jauh vendor aktif pada pengendali yang tidak memerlukan pemeliharaan jarak jauh. Setelah persetujuan produsen, nonaktifkan layanan dan verifikasi komunikasi pengendali serta penghentian aman. Latihan: buat matriks port, tujuan, pemilik, dan keputusan untuk tiga perangkat di sel.</p>
  <h4>Batas Cakupan</h4><p>Menonaktifkan semua port bukan pendekatan yang tepat, karena komunikasi yang dibutuhkan dapat mendukung operasi atau fungsi keselamatan. Jangan mengubah aturan jaringan tanpa memahami arsitektur, persyaratan produsen, dan dampak kegagalannya.</p>
  <h4>Keterkaitan</h4><p>Penguatan jaringan melengkapi segmentasi OT/IT dan kontrol akses. ISO 10218-1:2025 menempatkan keamanan siber dalam konteks keselamatan robot, tetapi konfigurasi jaringan konkret tetap harus mengikuti dokumentasi perangkat dan analisis aplikasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memblokir layanan berdasarkan daftar umum tanpa menguji sistem, atau membiarkan layanan aktif karena tidak diketahui pemiliknya. Inventarisasi, persetujuan perubahan, uji regresi, dan pemulihan harus menjadi satu proses.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol akses pengguna, otentikasi berlapis, dan integritas pembaruan firmware</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kontrol identitas dan pembaruan untuk mencegah perubahan sistem tanpa otorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan praktik untuk membatasi hak pengguna, menguatkan otentikasi, serta memastikan firmware berasal dari sumber yang sah dan tidak berubah tanpa izin sebelum dipasang pada pengendali robot.</p>
  <h4>Poin bahasan</h4><p>Gunakan akun individual, hak minimum sesuai tugas, pencabutan akses saat peran berakhir, serta pencatatan aktivitas. Untuk pembaruan, verifikasi sumber, versi, integritas paket, kompatibilitas, dan prosedur pemulihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Otentikasi berlapis menggunakan lebih dari satu bukti identitas, misalnya kata sandi dan faktor perangkat. Integritas firmware berarti paket yang dipasang dapat diperiksa terhadap sumber tepercaya dan tidak berubah selama distribusi. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum pembaruan, catat versi dan konfigurasi, pastikan persetujuan serta keaslian paket melalui mekanisme produsen, lalu pasang sesuai petunjuk. Setelah itu, verifikasi versi, fungsi keselamatan, dan catatan hasil uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi menerima firmware versi 4.2 dari portal produsen; catatan penerbitan mencantumkan checksum SHA-256 yang cocok dengan berkas unduhan. Pembaruan dilakukan saat sel terkunci dan diuji sebelum produksi. Latihan: rancang daftar verifikasi pembaruan untuk pengendali yang memakai akun pemeliharaan bersama.</p>
  <h4>Batas Cakupan</h4><p>Checksum hanya membandingkan berkas dengan nilai rujukan dan tidak membuktikan sendiri bahwa sumbernya tepercaya. Ikuti mekanisme autentikasi produsen, kebijakan organisasi, kompatibilitas perangkat, dan persyaratan validasi keselamatan.</p>
  <h4>Keterkaitan</h4><p>ISO 13849-1:2023 memberikan prinsip perancangan bagian sistem kendali terkait keselamatan dan membahas PL a sampai e serta kategori B sampai 4. Kontrol akses dan pembaruan melindungi konfigurasi, tetapi tidak menetapkan PL secara otomatis.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah berbagi akun administrator, menunda pencabutan kredensial, atau memasang firmware hanya karena berkas berhasil diunduh. Perubahan perlu disetujui, ditelusuri, diverifikasi, dan diikuti pemeriksaan fungsi yang relevan.</p>
  </details>
  <details>
  <summary><h3>E. Segmentasi jaringan OT/IT dan prosedur pencadangan konfigurasi safety</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan pemisahan jaringan dan pemulihan konfigurasi keselamatan yang terdokumentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi jalur akses langsung antara teknologi operasional dan teknologi informasi, serta memastikan konfigurasi keselamatan dapat dipulihkan secara terkendali setelah gangguan, kerusakan perangkat, atau perubahan yang tidak sah.</p>
  <h4>Poin bahasan</h4><p>Pisahkan zona OT dan IT berdasarkan kebutuhan komunikasi, batasi aliran melalui titik yang dikelola, dan catat pengecualian. Cadangan perlu mencakup identitas mesin, versi, parameter safety, waktu, serta persetujuan.</p>
  <h4>Definisi &amp; notasi</h4><p>OT adalah teknologi yang memantau atau mengendalikan proses fisik; IT mendukung pengolahan informasi organisasi. Cadangan konfigurasi safety ialah salinan teridentifikasi yang disimpan terkendali dan dapat diuji pemulihannya. (Rujukan: ISO 10218-1:2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspor konfigurasi menggunakan prosedur produsen, catat versi serta checksum, simpan salinan terlindung, dan batasi akses. Uji pemulihan pada kondisi terkendali, lalu verifikasi parameter dan fungsi keselamatan sebelum operasi kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel robot memiliki pengendali pada zona OT dan server perencanaan pada IT; hanya aliran yang disetujui melewati firewall. Cadangan bertanggal disimpan terenkripsi dan diuji pemulihannya. Latihan: gambarkan zona, aliran yang diperlukan, dan urutan pemulihan saat pengendali diganti.</p>
  <h4>Batas Cakupan</h4><p>Segmentasi tidak menjamin keamanan apabila aturan salah, kredensial bocor, atau jalur pemeliharaan tidak terkendali. Cadangan juga bukan pengganti validasi; pemulihan dapat memerlukan pemeriksaan ulang sesuai prosedur produsen.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 mencakup aplikasi robot dan sel robot serta menyerap isi kolaboratif ISO/TS 15066:2016. Untuk pasar Uni Eropa, Regulation (EU) 2023/1230 berlaku mulai 20 Januari 2027.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpan cadangan tanpa versi, checksum, atau uji pemulihan, serta menghubungkan OT dan IT tanpa pembatasan aliran. Catat perubahan dan validasi hasil pemulihan sebelum mengembalikan robot ke produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Tata Letak Sel, Ergonomi Ruang, dan Akses Pemeliharaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tata letak sel robot, faktor ergonomi, penandaan area, dan akses pemeliharaan sebagai bagian dari pengurangan risiko sepanjang siklus hidup. Contoh dan rumus merupakan alat perencanaan awal, bukan pengganti penilaian risiko, validasi sistem keselamatan, atau pemeriksaan persyaratan hukum yang berlaku.</p>
  <details>
  <summary><h3>A. Perhitungan celah bebas anti-jepit terhadap pilar, meja, dan dinding kaku</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas identifikasi dan pengendalian celah yang dapat menjebak tubuh di antara robot, benda kerja, dan struktur tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah menemukan kemungkinan titik jepit pada seluruh jangkauan gerak robot dan menentukan pengendalian yang sesuai. Jarak kosong bukan otomatis aman; bentuk tubuh, arah gerak, kecepatan, gaya, serta kemungkinan akses manusia perlu dinilai.</p>
  <h4>Poin bahasan</h4><p>Periksa ruang antara lengan atau benda kerja dengan pilar, meja, pagar, dinding, dan peralatan tetap. Pertimbangkan gerak terprogram maupun gerak yang dapat terjadi akibat gangguan, serta akses operator saat memuat, mengajar, membersihkan, dan memperbaiki sel.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan g_min untuk celah minimum terukur, u_g untuk ketidakpastian pengukuran, dan E untuk selubung gerak robot beserta alat ujungnya. Titik jepit adalah lokasi ketika bagian tubuh dapat terperangkap atau tertekan di antara dua permukaan. (Rujukan: ISO 10218-2:2025; ISO 12100:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan E dari data gerak yang tervalidasi, lalu ukur jarak tegak lurus ke setiap struktur tetap dalam konfigurasi relevan. Catat g_min dan u_g; nilai celah tidak boleh dinyatakan aman hanya berdasarkan satu angka tanpa evaluasi risiko ISO 12100:2010.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jarak terukur lengan ke pilar 95 mm dan ketidakpastian 3 mm, celah konservatif menjadi 92 mm. Angka itu menandai lokasi untuk evaluasi lebih lanjut, bukan bukti kepatuhan. Latihan: petakan tiga titik terdekat robot terhadap meja dan hitung celah konservatifnya.</p>
  <h4>Batas Cakupan</h4><p>ISO 10218-2:2025 menetapkan kerangka keselamatan aplikasi dan sel robot, tetapi subbab ini tidak menetapkan satu nilai universal celah anti-jepit. Dimensi tubuh dan kondisi kontak harus ditentukan berdasarkan risiko, konfigurasi, serta persyaratan yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Hubungkan hasil pemetaan dengan ISO 12100:2010 untuk penilaian risiko, ISO 10218-2:2025 untuk integrasi aplikasi, dan ISO 13849-1:2023 bila pengurangan risiko bergantung pada fungsi keselamatan sistem kendali.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengukur hanya pada posisi awal, mengabaikan alat dan benda kerja, atau menganggap celah tertentu selalu mencegah jepitan. Periksa seluruh konfigurasi yang dapat dicapai dan dokumentasikan dasar keputusan.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan alur pemasokan material dan posisi kerja ergonomis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan perancangan aliran material agar pekerjaan operator efisien tanpa menambah paparan terhadap gerak robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah mengurangi jangkauan berulang, postur canggung, pengangkatan yang tidak perlu, dan kebutuhan memasuki ruang gerak robot. Tata letak perlu mendukung urutan kerja yang jelas sekaligus mempertahankan perlindungan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Rencanakan lokasi bahan masuk, produk keluar, alat bantu, dan wadah berdasarkan urutan proses. Tinjau tinggi permukaan kerja, jarak jangkau, ruang kaki, arah pandang, frekuensi pengambilan, serta apakah pengisian material dapat dilakukan dari luar area berbahaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan f untuk frekuensi pengambilan per jam, m_b untuk massa beban, dan R untuk jarak jangkau horizontal. Zona kerja utama adalah area yang dapat dicapai tanpa membungkuk atau memutar badan secara berlebihan. (Rujukan: ISO 10218-2:2025; ISO 12100:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat urutan tugas, f, m_b, R, dan tinggi pengambilan untuk setiap operasi. Bandingkan alternatif tata letak melalui pengamatan kerja dan penilaian ergonomi yang sesuai; verifikasi bahwa pengisian atau pengambilan tidak menuntut pekerja melewati pengamanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan wadah komponen dari jarak 700 mm ke 350 mm memangkas jangkauan horizontal 350 mm, tetapi tetap perlu diuji terhadap ruang bebas dan postur operator. Latihan: susun ulang tiga lokasi pasokan untuk mengurangi jangkauan tanpa memasuki sel robot.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan batas universal tinggi meja, massa angkat, atau frekuensi kerja. Nilai ergonomi bergantung pada pekerja, tugas, durasi, lingkungan, dan ketentuan lokal; lakukan penilaian ergonomi khusus sebelum perubahan diterapkan.</p>
  <h4>Keterkaitan</h4><p>Tata letak ergonomis perlu ditinjau bersama penilaian risiko ISO 12100:2010 dan desain aplikasi menurut ISO 10218-2:2025. Perubahan jalur pasokan dapat mengubah akses manusia, sehingga pemetaan bahaya dan validasi pengamanan harus diperbarui.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengoptimalkan waktu siklus dengan menempatkan bahan terlalu dekat pada ruang gerak robot. Hindari juga menilai ergonomi hanya dari tinggi meja, tanpa mengamati frekuensi, postur, beban, serta cara pekerja mengakses bahan.</p>
  </details>
  <details>
  <summary><h3>C. Ketinggian aman lintasan lengan untuk menghindari kontak kepala dan wajah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengaturan lintasan agar mengurangi peluang lengan atau alat robot mengenai kepala dan wajah pekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah menghindari lintasan yang melewati ruang kepala operator atau mendekati wajah ketika pekerja berada pada posisi kerja yang dapat diperkirakan. Ketinggian lintasan harus ditentukan dari geometri sel dan penilaian risiko, bukan asumsi tunggal.</p>
  <h4>Poin bahasan</h4><p>Petakan tinggi kepala dan wajah pada postur berdiri, duduk, membungkuk, serta saat mengambil benda. Tinjau seluruh lengan, alat ujung, benda yang dibawa, gerak berhenti, dan kemungkinan perubahan lintasan akibat pemulihan atau gangguan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan z_l untuk tinggi lintasan terendah terhadap lantai dan z_k untuk batas atas ruang kepala yang dipetakan bagi pekerja pada tugas terkait. Selisih geometris tidak menggantikan pengendalian gaya atau penilaian risiko kontak. (Rujukan: ISO 10218-2:2025; ISO 12100:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur z_l dan z_k pada sistem koordinat sel yang sama, lalu dokumentasikan selubung gerak dan postur yang diperhitungkan. Jika lintasan berpotensi kontak, terapkan desain ulang, pemisahan, atau fungsi keselamatan yang tervalidasi sesuai penilaian risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Lintasan alat pada tinggi 1,65 m berpotensi beririsan dengan ruang kepala pekerja yang membungkuk untuk mengambil komponen; menaikkan lintasan tanpa kajian juga dapat menciptakan bahaya lain. Latihan: gambar tampak samping lintasan dan tandai tiga postur operator.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu ketinggian aman universal yang berlaku untuk semua sel, pekerja, dan alat. Nilai biomekanik untuk wajah atau kepala tidak boleh dipakai sebagai izin merancang kontak; hindari paparan dan tinjau persyaratan aplikasi yang relevan.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 mencakup persyaratan aplikasi robot industri dan menyerap materi kolaboratif ISO/TS 15066:2016. Annex M memuat tabel biomekanik dan Annex N metode pengukuran; penerapannya memerlukan konteks penilaian serta validasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berbahaya ialah menganggap kepala aman karena kecepatan robot rendah, atau menerapkan pengali transien 2 kali pada kepala, wajah, dan leher depan. Pengali tersebut hanya berlaku bagi wilayah di luar kepala, wajah, dan leher depan.</p>
  </details>
  <details>
  <summary><h3>D. Marka batas zona lantai, rambu peringatan, dan pencahayaan sel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan marka, rambu, dan pencahayaan sebagai pendukung pengenalan bahaya dan orientasi kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah membantu pekerja mengenali batas area, jalur masuk, lokasi bahaya, dan kondisi kerja yang memerlukan perhatian. Marka dan rambu melengkapi pengamanan rekayasa; keduanya tidak menggantikan pagar, interlock, atau fungsi keselamatan.</p>
  <h4>Poin bahasan</h4><p>Tentukan arti setiap warna dan marka secara konsisten, jaga agar tetap terlihat, dan tempatkan rambu pada titik keputusan masuk. Periksa bayangan, silau, kontras, kebersihan permukaan, serta keterbacaan dari arah pendekatan operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_b adalah zona yang ditandai di lantai, sedangkan E merupakan selubung gerak robot. Rambu menyampaikan informasi bahaya atau tindakan; batas visual Z_b tidak dengan sendirinya menjadi batas pengamanan fisik atau zona keselamatan. (Rujukan: ISO 10218-2:2025; ISO 12100:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan posisi marka dengan gambar tata letak dan batas akses yang ditetapkan melalui penilaian risiko. Audit rambu dari jalur masuk dan posisi kerja; ukur pencahayaan sesuai metode dan ketentuan proyek, lalu catat hasil serta kondisi pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika marka lantai memudar pada pintu masuk, pekerja dapat keliru membaca batas sel walaupun pagar tetap ada. Rencanakan penggantian dan rambu yang terlihat sebelum masuk. Latihan: buat sketsa zona, jalur masuk, dua rambu, dan lokasi yang mungkin tertutup bayangan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan warna marka, ukuran rambu, atau tingkat iluminansi universal. Gunakan ketentuan fasilitas dan yurisdiksi yang berlaku, serta verifikasi rancangan dengan pengguna dan penanggung jawab keselamatan.</p>
  <h4>Keterkaitan</h4><p>Marka dan rambu mendukung tata letak aplikasi menurut ISO 10218-2:2025 serta pengurangan risiko menurut ISO 12100:2010. Penempatan perangkat pengaman yang merespons pendekatan manusia perlu ditinjau terhadap ISO 13855:2010.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap garis cat sebagai penghalang akses atau mengandalkan rambu untuk mencegah jangkauan ke robot. Kesalahan lain ialah memasang rambu di balik pintu terbuka atau membiarkan pencahayaan menimbulkan silau dan bayangan.</p>
  </details>
  <details>
  <summary><h3>E. Akses servis berkala dan penerapan prosedur isolasi energi LOTO</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas akses pemeliharaan yang terkendali dan isolasi energi sebelum pekerjaan servis dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah memungkinkan pemeriksaan dan perbaikan berkala tanpa paparan tak terkendali terhadap gerak robot atau pelepasan energi tersimpan. Rancangan akses harus mendukung isolasi, penguncian, verifikasi kondisi aman, dan pemulihan sistem yang tertib.</p>
  <h4>Poin bahasan</h4><p>Petakan pintu servis, titik isolasi, ruang untuk alat, akses ke komponen, serta kemungkinan jatuh atau bergeraknya beban. Identifikasi energi listrik, pneumatik, hidraulik, gravitasi, dan energi tersimpan lain sesuai konfigurasi mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO berarti penguncian dan pelabelan titik isolasi energi untuk mencegah pengaktifan atau pelepasan energi yang tidak diinginkan. Isolasi bukan sekadar menekan tombol berhenti; verifikasi harus memastikan kondisi yang diperlukan untuk pekerjaan. (Rujukan: ISO 10218-2:2025; ISO 12100:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun prosedur khusus mesin: beri tahu pihak terdampak, hentikan proses, isolasi semua sumber energi, pasang kunci dan label, lepaskan atau tahan energi tersimpan, lalu verifikasi keadaan aman sebelum servis. Ikuti aturan perusahaan dan yurisdiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel dengan robot listrik dan penjepit pneumatik, teknisi mengisolasi suplai listrik serta udara, membuang tekanan sesuai prosedur, dan memverifikasi kondisi sebelum melepas alat. Latihan: susun urutan isolasi untuk servis sensor pada pintu sel.</p>
  <h4>Batas Cakupan</h4><p>Bab ini bukan prosedur LOTO siap pakai dan tidak menentukan semua sumber energi atau metode verifikasi. Pelaksanaan wajib mengikuti dokumentasi mesin, kompetensi personel, peraturan setempat, serta prosedur keselamatan organisasi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 membahas keselamatan aplikasi dan sel robot, sedangkan ISO 12100:2010 mendukung penilaian risiko. ISO 13849-1:2023 memberi prinsip desain bagian sistem kendali terkait keselamatan, tetapi tidak menggantikan isolasi energi fisik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap mode manual, tombol berhenti, atau interlock pintu sebagai pengganti isolasi energi. Jangan mengabaikan tekanan tersisa, beban yang dapat turun, atau kebutuhan menguji bahwa isolasi benar-benar efektif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Integrasi Lini Produksi dan Komunikasi Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas integrasi cobot, operator, konveyor, PLC, dan sistem inspeksi dengan perhatian pada keselamatan serta kinerja lini. Pembahasan berfokus pada prinsip desain dan evaluasi; penetapan parameter akhir tetap memerlukan penilaian risiko dan validasi pada mesin sebenarnya.</p>
  <details>
  <summary><h3>A. Arsitektur sel hibrida: cobot, operator manusia, dan konveyor sinkron</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan susunan komponen sel hibrida dan aliran kerja yang terkoordinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara merancang sel produksi yang mengoordinasikan cobot, operator, konveyor, sensor, dan pengendali lini. Fokusnya adalah aliran material dan batas fungsi tiap subsistem, bukan penetapan tata letak universal atau pengganti penilaian risiko mesin.</p>
  <h4>Poin bahasan</h4><p>Rancang aliran benda kerja satu arah, titik serah terima yang terlihat, akses operator untuk pemulihan, serta pemisahan fungsi kontrol proses dan fungsi keselamatan. Sinkronisasi konveyor harus mempertimbangkan posisi benda kerja, kapasitas penyangga, variasi waktu kerja, dan kondisi berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Sel hibrida adalah area kerja tempat manusia dan sistem robot menjalankan tugas yang saling terkait. t_c menyatakan waktu siklus konveyor, t_r waktu siklus robot, dan b jumlah benda kerja yang dapat ditampung penyangga sebelum aliran berikutnya tertahan. (Rujukan: ISO 10218-2:2025; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk aliran serial sederhana, kapasitas teoritis ditentukan oleh stasiun pembatas: Q = 3600/t_b unit per jam, dengan t_b dalam detik. Petakan urutan proses, waktu tiap stasiun, perpindahan benda, zona akses, lalu validasi kondisi normal dan gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor mengindeks benda kerja setiap 6 s, sedangkan robot memerlukan 5 s untuk mengambil dan meletakkan satu benda. Tanpa penyangga, laju maksimum dibatasi menjadi 600 unit per jam oleh interval konveyor. Latihan: tentukan kapasitas teoritis bila waktu siklus robot berubah menjadi 7,5 s.</p>
  <h4>Batas Cakupan</h4><p>Contoh kapasitas tidak mencakup waktu pergantian produk, macet, pengisian bahan, penolakan inspeksi, atau berhenti keselamatan. Tata letak dan jarak pengamanan harus ditentukan melalui penilaian risiko serta validasi terhadap mesin, benda kerja, alat ujung, dan cara operator bekerja.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 memberi kerangka penilaian risiko dan pengurangan risiko mesin. ISO 10218-2:2025 membahas aplikasi robot industri dan sel robot, termasuk integrasi kolaboratif yang sebelumnya diuraikan dalam ISO/TS 15066:2016.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menganggap kecepatan rendah otomatis menjamin keselamatan, menempatkan tombol pemulihan di luar jangkauan, serta mengabaikan benda yang tersangkut. Perubahan alat ujung, produk, atau posisi konveyor dapat mengubah risiko dan harus ditinjau ulang.</p>
  </details>
  <details>
  <summary><h3>B. Protokol handshaking aman antara PLC lini dan pengendali robot</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pertukaran status proses dari fungsi komunikasi keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pola pertukaran sinyal yang membuat PLC lini dan pengendali robot bekerja berurutan, mendeteksi kondisi tidak sah, dan pulih secara terkendali. Handshake proses tidak boleh dianggap sebagai pengganti rangkaian atau komunikasi keselamatan yang sesuai hasil penilaian risiko.</p>
  <h4>Poin bahasan</h4><p>Gunakan sinyal permintaan siklus, kesiapan robot, penerimaan permintaan, siklus selesai, gangguan, dan konfirmasi reset dengan definisi keadaan yang terdokumentasi. Tetapkan batas waktu, perilaku saat sinyal hilang, pencegahan perintah ganda, serta pemulihan setelah kehilangan komunikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>REQ adalah permintaan siklus dari PLC, READY menyatakan robot siap menerima pekerjaan, ACK mengonfirmasi penerimaan, DONE menandai penyelesaian proses, dan FAULT menunjukkan gangguan. Sinyal keselamatan, seperti penghentian pelindung, harus dipisahkan dari bit status proses biasa. (Rujukan: ISO 10218-2:2025; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan dasar: periksa READY, aktifkan REQ, tunggu ACK, jalankan siklus, tunggu DONE, lalu lepaskan REQ. Terapkan batas waktu t_max dan transisi ke keadaan gangguan bila respons terlambat; hanya prosedur reset yang telah dinilai aman boleh mengizinkan siklus baru.</p>
  <h4>Contoh &amp; latihan</h4><p>PLC mengirim REQ selama 0,2 s; pengendali robot memberi ACK setelah 0,05 s dan DONE setelah 4,8 s. PLC menunggu DONE paling lama 6 s, lalu menandai gangguan tanpa mengulang perintah otomatis. Latihan: susun respons PLC bila ACK tidak diterima dalam 0,5 s.</p>
  <h4>Batas Cakupan</h4><p>Handshake ini adalah contoh logika urutan produksi, bukan rancangan fungsi keselamatan bersertifikasi. Pemilihan bus, perangkat, diagnostik, tingkat kinerja, dan arsitektur keselamatan harus mengikuti spesifikasi produsen, analisis bahaya, serta verifikasi dan validasi sistem.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 mencakup persyaratan keselamatan robot industri, termasuk keamanan siber keselamatan. ISO 10218-2:2025 memuat persyaratan aplikasi dan sel robot; Annex C membahas PL dan SIL untuk fungsi keselamatan terkait.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan ACK dengan izin aman untuk masuk ke zona robot, atau mengandalkan pesan jaringan biasa sebagai satu-satunya penghentian keselamatan. Jangan menghapus gangguan dengan reset otomatis tanpa memastikan penyebabnya hilang dan kondisi mulai ulang aman.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi waktu siklus terhadap frekuensi perlambatan dan protective stop</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengukuran waktu produksi tanpa mengorbankan fungsi keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajarkan cara menilai dampak perlambatan dan protective stop terhadap keluaran aktual, kemudian mencari perbaikan proses yang tidak menonaktifkan atau melemahkan fungsi keselamatan. Sasaran optimasi adalah kestabilan dan kelancaran kerja dalam batas parameter yang tervalidasi.</p>
  <h4>Poin bahasan</h4><p>Catat waktu siklus, lama perlambatan, jumlah protective stop, penyebab, waktu pemulihan, dan produk yang ditolak. Pisahkan penghentian keselamatan yang benar dari gangguan proses, lalu periksa apakah pemicunya terkait tata letak, variasi benda kerja, akses operator, atau urutan kendali.</p>
  <h4>Definisi &amp; notasi</h4><p>t_c adalah waktu siklus terukur, n_p jumlah protective stop dalam interval pengamatan, dan t_d total waktu produksi terhenti. Availability sederhana A = (T − t_d)/T, dengan T sebagai waktu pengamatan; nilainya tidak menggambarkan mutu atau laju produksi sendiri. (Rujukan: ISO 10218-2:2025; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung A dari waktu pengamatan yang sama, lalu bandingkan keluaran baik per jam dan frekuensi stop per 100 siklus. Kelompokkan penyebab, ubah satu faktor proses pada satu waktu, kemudian uji ulang fungsi keselamatan serta kondisi produksi representatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 60 menit, sel berhenti 6 menit akibat pemulihan setelah 12 protective stop. Availability sederhana adalah 54/60 = 0,90 atau 90 persen. Latihan: hitung availability bila waktu henti turun menjadi 3 menit dalam pengamatan 45 menit.</p>
  <h4>Batas Cakupan</h4><p>Availability bukan bukti kepatuhan keselamatan dan tidak boleh dipakai untuk membenarkan perubahan ambang deteksi. Pengukuran harus mencatat konteks kejadian, termasuk produk, alat, mode operasi, dan interaksi manusia, agar perbandingan tidak menyesatkan.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 menetapkan kerangka persyaratan aplikasi robot dan sel, termasuk lampiran mengenai metode pengukuran serta biomekanik. ISO 13855:2010 membantu penempatan sarana pengaman berdasarkan kecepatan pendekatan bagian tubuh manusia.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengurangi protective stop dengan menaikkan kecepatan atau memperluas zona tanpa analisis, serta menyimpulkan satu shift mewakili operasi jangka panjang. Bandingkan data pada kondisi sepadan dan dokumentasikan semua perubahan serta hasil validasinya.</p>
  </details>
  <details>
  <summary><h3>D. Pola aplikasi umum: perakitan ringan, pengemasan, dan inspeksi visual</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pola tugas umum dan titik keselamatan yang perlu diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kebutuhan integrasi yang berbeda pada perakitan ringan, pengemasan, dan inspeksi visual. Pembaca diarahkan memilih urutan kerja, sensor, dan strategi serah terima berdasarkan variasi produk serta risiko nyata, bukan sekadar meniru konfigurasi aplikasi lain.</p>
  <h4>Poin bahasan</h4><p>Perakitan memerlukan pengendalian posisi dan gaya serta konfirmasi komponen; pengemasan memerlukan orientasi, hitung produk, dan kendali akses; inspeksi visual memerlukan pencahayaan, kalibrasi kamera, dan penanganan hasil gagal. Ketiganya memerlukan prosedur untuk benda jatuh dan intervensi operator.</p>
  <h4>Definisi &amp; notasi</h4><p>EOAT adalah alat ujung robot, misalnya gripper atau alat inspeksi. P_ok adalah proporsi produk yang lolos pemeriksaan pertama, sedangkan t_i adalah waktu inspeksi per benda. Nilai tersebut merupakan ukuran proses, bukan ukuran tingkat keselamatan. (Rujukan: ISO 10218-2:2025; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk inspeksi berurutan, waktu kerja teoritis per benda ialah t_total = t_ambil + t_inspeksi + t_lepas. Susun uji penerimaan dengan sampel cacat dan baik yang diketahui, tetapkan respons hasil tidak pasti, lalu periksa pengaruh pencahayaan dan posisi benda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada inspeksi visual, robot mengambil benda selama 1,2 s, kamera memeriksa selama 0,8 s, dan robot meletakkannya selama 1,0 s; waktu teoritis total 3,0 s per benda. Latihan: hitung laju teoritis per jam jika waktu inspeksi naik menjadi 1,3 s.</p>
  <h4>Batas Cakupan</h4><p>Contoh tidak menetapkan akurasi kamera, gaya kontak, mutu sambungan, atau kelayakan alat tertentu. Nilai tersebut harus diuji pada produk, pencahayaan, permukaan, dan toleransi produksi aktual, disertai penilaian risiko untuk semua mode operasi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 berlaku untuk integrasi aplikasi robot dan sel robot, sedangkan ISO 12100:2010 menyediakan prinsip penilaian risiko mesin. ISO/TS 15066:2016 memuat panduan robot kolaboratif dan tabel biomekanik yang kini diserap dalam ISO 10218-2:2025.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap kamera inspeksi sebagai perangkat keselamatan tanpa fungsi dan validasi yang sesuai. Kesalahan lain ialah memakai gripper yang sama untuk semua produk, mengabaikan perubahan pusat massa, atau membiarkan benda gagal kembali ke aliran produksi tanpa penandaan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kinerja produksi aktual setelah validasi parameter keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memandu evaluasi produksi setelah konfigurasi keselamatan diuji dan disahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan cara membandingkan kinerja produksi aktual dengan sasaran setelah parameter keselamatan divalidasi. Evaluasi menggabungkan keluaran, mutu, waktu henti, dan catatan keselamatan, serta menjaga agar perubahan proses tidak membatalkan kondisi yang sebelumnya telah diuji.</p>
  <h4>Poin bahasan</h4><p>Gunakan periode pengamatan yang mewakili variasi shift, produk, dan operator. Rekam unit baik, unit ditolak, waktu berjalan, stop keselamatan, gangguan proses, waktu pemulihan, serta versi program dan konfigurasi keselamatan yang berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Q baik adalah jumlah unit yang memenuhi kriteria mutu, T_obs lama pengamatan, dan R baik = Q baik/T_obs laju keluaran baik. Catatan versi mengidentifikasi konfigurasi perangkat keras, perangkat lunak, alat ujung, produk, dan parameter keselamatan yang tervalidasi. (Rujukan: ISO 10218-2:2025; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur R baik pada kondisi yang terdokumentasi, bandingkan dengan sasaran dan periode dasar yang setara, lalu telusuri penyebab selisih. Tinjau risiko bila perubahan memengaruhi gerak, alat, akses, atau waktu henti; validasi ulang sebelum operasi dengan konfigurasi baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel menghasilkan 1.080 unit baik selama 3 jam produksi terukur, sehingga R baik = 360 unit per jam. Catatan juga menunjukkan 18 unit ditolak. Latihan: hitung R baik bila pada periode setara 2,5 jam dihasilkan 825 unit baik.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan keluaran tidak menggantikan pemeriksaan fungsi keselamatan, penilaian risiko, atau verifikasi mutu. Penerimaan hasil produksi harus mengacu pada spesifikasi organisasi dan kewajiban hukum di lokasi pemasangan, termasuk persyaratan dokumentasi serta kompetensi personel.</p>
  <h4>Keterkaitan</h4><p>ISO 13849-1:2023 menetapkan prinsip desain bagian sistem kendali terkait keselamatan, termasuk tingkat kinerja PL a sampai e dan kategori B sampai 4. ISO 10218-2:2025 mencakup aplikasi dan sel; Annex M memuat tabel biomekanik dan Annex N metode pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan laju produksi dari durasi atau bauran produk yang berbeda tanpa penjelasan. Jangan mengubah parameter keselamatan untuk mengejar target keluaran. Catatan tanpa identitas konfigurasi, penyebab stop, dan hasil validasi membuat evaluasi sulit diaudit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Sel Perakitan Kolaboratif Payload 6 kg</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun contoh rekayasa sel perakitan kolaboratif dengan payload gabungan gripper dan komponen sebesar 6 kg, dari spesifikasi hingga persetujuan pengujian. Angka perhitungan bersifat ilustratif dan tidak menggantikan penilaian risiko, validasi fungsi keselamatan, atau pengukuran pada instalasi nyata.</p>
  <details>
  <summary><h3>A. Spesifikasi teknis sel perakitan dan penetapan kelas robot Class II</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas sistem dan menjelaskan pemilihan Class II berdasarkan karakteristik aplikasi, bukan hanya label robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tentukan konfigurasi sel, tugas perakitan, batas ruang kerja, dan dasar pemilihan Class II untuk aplikasi kolaboratif. Catat asumsi desain agar spesifikasi dapat ditinjau terhadap risiko, performa robot, dan kondisi operasi yang sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Sel mencakup robot industri, pengendali, gripper pneumatik, benda kerja baja, meja, pemindai laser keselamatan, dan operator. ISO 10218-1:2025 membedakan Class I dan Class II; klasifikasi harus mengikuti persyaratan edisi tersebut dan karakteristik robot yang dinilai.</p>
  <h4>Definisi &amp; notasi</h4><p>m_R adalah massa efektif robot yang digunakan dalam contoh, 12 kg; m_payload+EOAT adalah massa gabungan muatan dan perkakas akhir, 6 kg. Class II merujuk kelas robot dalam ISO 10218-1:2025, bukan kategori risiko atau tingkat PL. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan tugas, massa, jangkauan, pemasangan, mode operasi, titik jepit, dan akses operator; cocokkan spesifikasi dengan dokumentasi produsen serta kriteria Class II standar. ISO 10218-1:2025 terbit 5 Februari 2025 dan mencakup uji gaya 50 N serta keamanan siber terkait keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot bermassa 12 kg membawa gripper dan komponen baja total 6 kg, sehingga massa yang ditangani pada pergelangan tercatat 6 kg; tetapkan batas sel sebagai seluruh area jangkauan dan akses pemuatan. Latihan: susun daftar lima parameter teknis yang harus dikonfirmasi kepada produsen sebelum pemilihan robot.</p>
  <h4>Batas Cakupan</h4><p>Payload 6 kg tidak membuktikan bahwa gerak aman untuk kolaborasi; gaya kontak, geometri, kecepatan, dan kondisi kegagalan tetap perlu dievaluasi. Jangan menyimpulkan kesesuaian Class II tanpa memeriksa kriteria standar lengkap dan deklarasi produsen.</p>
  <h4>Keterkaitan</h4><p>Spesifikasi menjadi masukan penilaian risiko ISO 12100:2010, pemilihan strategi kolaborasi ISO 10218-2:2025, serta perhitungan PFL dan SSM pada subbab berikutnya. Perubahan gripper, produk, atau tata letak memerlukan peninjauan ulang.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan payload dengan massa seluruh robot, menganggap Class II otomatis aman untuk kontak, atau mengabaikan benda tajam dan tepi baja. Catat pula tekanan pneumatik, sumber energi, serta kondisi kehilangan cengkeraman.</p>
  </details>
  <details>
  <summary><h3>B. Penilaian risiko terpadu lengan 6 kg, gripper pneumatik, dan komponen baja</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan alur penilaian risiko pada bahaya gabungan robot, gripper, komponen, dan interaksi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Identifikasi bahaya sepanjang siklus kerja dan tetapkan tindakan pengurangan risiko yang dapat diverifikasi. Penilaian mencakup operasi normal, pengajaran, pemuatan, pemulihan gangguan, pembersihan, serta kegagalan yang dapat memunculkan gerak atau pelepasan benda.</p>
  <h4>Poin bahasan</h4><p>Bahaya utama meliputi benturan lengan, jepitan antara gripper dan meja, tepi komponen baja, pelepasan benda, gerak tak terduga, serta udara bertekanan. Nilai pula akses operator, kemungkinan menghindar, frekuensi paparan, dan konsekuensi cedera.</p>
  <h4>Definisi &amp; notasi</h4><p>Penilaian risiko mengikuti prinsip ISO 12100:2010: batas mesin, identifikasi bahaya, estimasi risiko, evaluasi, lalu pengurangan risiko. PFL berarti pembatasan daya dan gaya; SSM berarti pemantauan kecepatan dan pemisahan, dengan perlindungan sesuai jarak. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap tugas, catat bahaya, orang terpapar, skenario, tingkat risiko, tindakan, dan bukti verifikasi. Terapkan desain inheren aman terlebih dahulu, lalu pengamanan, kemudian informasi penggunaan; tinjau risiko sisa setelah pengujian dan perubahan proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja bermassa 6 kg dapat mencederai operator bila terlepas; gunakan gripper dengan pemantauan cengkeraman, penahanan saat kehilangan tekanan, dan zona penerimaan yang mencegah benda jatuh ke area operator. Latihan: nilai skenario jepitan jari di antara gripper dan meja serta usulkan dua pengurangan risiko.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak menetapkan tingkat risiko numerik tanpa data paparan, kemungkinan kejadian, dan tingkat keparahan lokasi kerja. Penilaian harus melibatkan personel kompeten dan mempertimbangkan variasi benda kerja serta kemampuan operator.</p>
  <h4>Keterkaitan</h4><p>Hasil penilaian menentukan batas gaya dan kecepatan PFL, kebutuhan jarak pemisahan SSM, serta fungsi keselamatan yang harus dicapai. ISO 10218-2:2025 mengintegrasikan materi kolaboratif ISO/TS 15066:2016 dalam persyaratan aplikasi dan sel robot.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menilai robot saja tanpa gripper dan benda kerja, mengabaikan sisi tajam, atau menganggap sensor cengkeraman menghilangkan risiko. Jangan menutup tindakan hanya berdasarkan keberadaan perangkat; periksa responsnya pada kondisi gagal.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan batas kecepatan aman PFL kuasi-statik dan transien</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan batas kecepatan tumbukan transien berdasarkan model dua benda ISO/TS 15066 (Annex M ISO 10218-2:2025) menggunakan massa efektif robot dan tubuh manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan relatif aman maksimum pada kontak transien untuk tangan dan dada menggunakan massa tereduksi μ serta konstanta pegas jaringan k.</p>
  <h4>Poin bahasan</h4><p>Dengan massa lengan bergerak efektif M/2 = 6 kg dan muatan plus EOAT m_L = 6 kg diperoleh m_R = 12 kg; tangan (m_H = 0,6 kg, k = 75 N/mm, F_trans = 280 N) dan dada (m_H = 40 kg, k = 25 N/mm, F_trans = 280 N); pada kontak kuasi-statik batas gaya kembali ke 140 N tanpa pengali 2×.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa tereduksi sistem dua benda dihitung sebagai μ = (1/m_R + 1/m_H)⁻¹; kecepatan relatif maksimum transien ialah v_rel,maks = F_maks ÷ √(μ × k). (Rujukan: ISO/TS 15066:2016; ISO 10218-2:2025 Annex M.)</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung m_R = M/2 + m_L = 12 kg. (2) Untuk tangan: μ = (1/12 + 1/0,6)⁻¹ = 0,571 kg, v_rel,maks = 280 ÷ √(0,571 × 75.000) = 1,353 m/s. (3) Untuk dada: μ = (1/12 + 1/40)⁻¹ = 9,231 kg, v_rel,maks = 280 ÷ √(9,231 × 25.000) = 0,583 m/s. (4) Pilih kecepatan terendah yang masih mungkin mengenai area kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena lintasan lengan berada pada ketinggian dada operator berdiri, kecepatan awal aman dibatasi pada 0,50 m/s (di bawah 0,583 m/s untuk dada) sebelum uji validasi PFMD, dan diturunkan lagi di zona potensi jepit kuasi-statik. Latihan: hitung ulang v_rel,maks untuk kontak dada bila massa muatan m_L bertambah menjadi 8 kg sehingga m_R = 14 kg.</p>
  <h4>Batas Cakupan</h4><p>Nilai kecepatan ini merupakan batas awal perhitungan teoretis dan wajib diverifikasi ulang dengan uji PFMD Annex N beserta pemeriksaan batas tekanan N/cm².</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 9.A–D dan tabel batas gaya Bab 8.C/E sebelum integrasi validasi pada Bab 18.F.</p>
  <h4>Kesalahan umum</h4><p>Menghitung massa tereduksi μ menggunakan massa benda kerja sebagai pengganti massa tubuh manusia m_H sehingga batas kecepatan menjadi keliru dan terlalu kecil atau terlalu besar.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan jarak pisah minimum SSM dengan safety laser scanner</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung jarak pisah minimum SSM secara lengkap dengan seluruh suku reaksi manusia, waktu tanggap, jarak henti robot, margin intrusi, dan ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan radius zona henti safety laser scanner berdasarkan parameter kecepatan pendekatan manusia v_h, kecepatan robot v_r, waktu tanggap T_r, dan waktu henti robot T_s.</p>
  <h4>Poin bahasan</h4><p>Parameter kasus: v_h = 1,6 m/s, v_r = 1,0 m/s, T_r = 0,08 s, T_s = 0,22 s, ketidakpastian scanner Z_d = 100 mm, dan ketidakpastian posisi robot Z_r = 50 mm; bandingkan konfigurasi standar (C = 850 mm) dengan pemantauan penuh lantai (C = 0 mm).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pisah minimum SSM memenuhi S_p = S_h + S_r + S_s + C + Z_d + Z_r, dengan S_h = v_h(T_r + T_s), S_r = v_r T_r, dan S_s = v_r T_s (pendekatan konservatif). (Rujukan: ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) S_h = 1,6 × (0,08 + 0,22) × 1.000 = 480 mm. (2) S_r = 1,0 × 0,08 × 1.000 = 80 mm. (3) S_s konservatif = 1,0 × 0,22 × 1.000 = 220 mm. (4) Jumlahkan bersama C, Z_d, dan Z_r untuk memperoleh S_p minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk scanner standar (C = 850 mm), diperoleh S_p = 480 + 80 + 220 + 850 + 100 + 50 = 1.780 mm; untuk pemantauan penuh lantai (C = 0 mm), diperoleh S_p = 480 + 80 + 220 + 0 + 100 + 50 = 930 mm. Latihan: hitung ulang S_p untuk konfigurasi lantai penuh jika kecepatan robot dinaikkan dari 1,0 m/s menjadi 1,5 m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalibrasi optik internal pabrikan pemindai laser maupun pengujian gangguan pantulan cahaya lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan persamaan Bab 11.B–E dan menjadi dasar tata letak scanner pada Bab 14.A dan Bab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku ketidakpastian Z_d dan Z_r atau mengabaikan jarak henti robot S_s sehingga zona henti terpasang lebih sempit dari jarak aman aktual.</p>
  </details>
  <details>
  <summary><h3>E. Matriks fungsi keselamatan PL/SIL dan daftar kontrol keamanan siber</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan fungsi keselamatan dengan sasaran PL atau SIL yang ditentukan melalui penilaian risiko dan menambahkan kontrol keamanan siber terkait keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Susun matriks fungsi keselamatan yang dapat ditelusuri dari bahaya ke sensor, logika, elemen keluaran, dan pengujian. Tetapkan sasaran integritas berdasarkan analisis; jangan menetapkan PL atau SIL hanya dari contoh atau jenis robot.</p>
  <h4>Poin bahasan</h4><p>Fungsi yang ditinjau mencakup pemantauan kecepatan dan jarak, penghentian protektif, penghentian darurat, pembatasan gerak, serta pemantauan gripper bila relevan. ISO 10218-2:2025 Annex C membahas PL/SIL; ISO 13849-1:2023 mencakup PL a–e dan Cat B–4.</p>
  <h4>Definisi &amp; notasi</h4><p>PL adalah Performance Level dan SIL adalah Safety Integrity Level. Matriks mencatat fungsi, pemicu, keadaan aman, sasaran, arsitektur, diagnostik, bukti validasi, serta pemilik tindakan; kesetaraan atau pemilihan PL dan SIL harus mengikuti standar yang berlaku. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan sasaran dari penilaian risiko, rancang subsistem, verifikasi arsitektur dan data komponen, lalu validasi respons terhadap gangguan. Kontrol siber mencakup autentikasi, pembatasan akses, pengelolaan perubahan, pencatatan, segmentasi jaringan, dan pemulihan konfigurasi yang tervalidasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh matriks: pemicu scanner memasuki zona protektif; keadaan aman ialah penghentian terpantau; rantai fungsi mencatat scanner, pengendali keselamatan, keluaran penghenti, dan bukti uji. Sasaran PLr ditentukan dari risiko sel, bukan diasumsikan. Latihan: buat satu baris matriks untuk kehilangan tekanan gripper dan tentukan bukti uji yang diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Daftar kontrol siber ini bukan sertifikasi keamanan atau rancangan jaringan lengkap. Pemilihan PLr, SIL, kategori, dan parameter harus didukung data komponen, evaluasi arsitektur, serta dokumentasi validasi oleh pihak kompeten.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 mencakup keamanan siber yang berkaitan dengan keselamatan; ISO 13849-1:2023 menyediakan prinsip desain bagian sistem kendali terkait keselamatan. Matriks ini menjadi masukan rencana uji dan persetujuan pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mencantumkan PL tanpa PLr, menyamakan fungsi biasa dengan fungsi keselamatan, atau mengabaikan akses jarak jauh dan perubahan perangkat lunak. Setiap jalur komunikasi yang memengaruhi keselamatan perlu dinilai dan dikendalikan.</p>
  </details>
  <details>
  <summary><h3>F. Rencana pengujian PFMD Annex N dan lembar persetujuan sign-off</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum pengujian gaya dan tekanan, verifikasi fungsi keselamatan, serta bukti persetujuan sebelum sel dioperasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Rencanakan pengujian penerimaan yang membuktikan risiko telah dikurangi dan fungsi keselamatan bekerja sesuai spesifikasi. Catat kondisi uji, alat ukur, hasil, penyimpangan, tindakan koreksi, serta pihak yang menyetujui sebelum pelepasan operasi.</p>
  <h4>Poin bahasan</h4><p>Rencana mencakup pengukuran gaya dan tekanan kontak, pengujian waktu henti, pemindaian area, penghentian protektif, kehilangan tekanan gripper, dan respons terhadap gangguan. ISO 10218-2:2025 Annex N menjelaskan metode ukur; dokumentasikan konfigurasi dan kalibrasi alat.</p>
  <h4>Definisi &amp; notasi</h4><p>PFMD adalah perangkat pengukuran gaya dan tekanan yang digunakan untuk menilai kontak. Annex N merujuk metode pengukuran pada ISO 10218-2:2025; hasil harus dikaitkan dengan lokasi tubuh, kondisi kontak, alat ukur, dan batas yang berlaku. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; ISO 13855:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Bekukan konfigurasi, lakukan inspeksi, verifikasi kalibrasi, jalankan skenario terburuk, ukur respons, bandingkan hasil dengan kriteria terdokumentasi, lalu catat kelulusan atau tindakan korektif. Ulangi pengujian yang terdampak setelah perubahan perangkat keras atau perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh lembar persetujuan memuat identitas sel, versi program, hasil ukur, status fungsi, temuan terbuka, nama penguji, penanggung jawab keselamatan, dan tanggal keputusan. Jangan tandatangani kelulusan bila batas gaya atau jarak belum diverifikasi. Latihan: susun urutan tiga pengujian untuk memastikan scanner menghentikan robot sebelum operator mencapai zona bahaya.</p>
  <h4>Batas Cakupan</h4><p>Rencana ini bukan prosedur laboratorium lengkap atau bukti sertifikasi. Pilih titik ukur, instrumen, dan kriteria penerimaan berdasarkan standar, produsen, penilaian risiko, serta metode Annex N yang sesuai dengan geometri kontak.</p>
  <h4>Keterkaitan</h4><p>Catatan hasil menghubungkan perhitungan PFL dan SSM dengan matriks PL/SIL serta keputusan sign-off. ISO/TS 15066:2016 berstatus 90.92 untuk revisi masa depan ISO/AWI 15066-1; rujuk edisi dan persyaratan yang berlaku pada tanggal proyek.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menguji hanya satu arah gerak, memakai alat tanpa kalibrasi, atau menandatangani sebelum temuan ditutup. Catat juga konteks pasar: Regulation (EU) 2023/1230 berlaku 20 Januari 2027; ANSI/A3 R15.06-2025 mengadopsi standar nasional AS, dengan Part 3 untuk pengguna terbit Januari 2026.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Komisioning, Validasi, Pelatihan Operator, dan Pengoperasian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas urutan komisioning, validasi fungsi keselamatan, kompetensi operator, respons insiden, serta pemeliharaan integritas sistem robot kolaboratif. Materi ini mendukung penilaian risiko dan dokumentasi, tetapi tidak menggantikan standar lengkap, instruksi pabrikan, atau validasi oleh personel kompeten.</p>
  <details>
  <summary><h3>A. Daftar periksa pra-komisioning mekanik, elektrik, dan parameter safety</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pemeriksaan terstruktur sebelum sel robot diizinkan beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pemasangan mekanik, sambungan elektrik, perangkat pelindung, dan konfigurasi keselamatan sesuai desain tervalidasi sebelum energi gerak diberikan. Setiap pemeriksaan harus memiliki kriteria penerimaan, bukti pencatatan, penanggung jawab, serta tindak lanjut untuk ketidaksesuaian.</p>
  <h4>Poin bahasan</h4><p>Periksa fondasi, baut, pelindung, kabel, pembumian, konektor, penghenti darurat, pemindai, interlock, dan perangkat pembatas gerak. Cocokkan payload, perkakas, zona, kecepatan, mode operasi, serta parameter safety dengan berkas desain dan instruksi pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pra-komisioning adalah verifikasi sebelum uji operasi terencana. PL berarti Performance Level, sedangkan SIL berarti Safety Integrity Level. ISO 13849-1:2023 membahas PL a sampai e dan kategori B sampai 4; pemilihan tingkat yang diperlukan berasal dari penilaian risiko. (Rujukan: ISO 10218-2:2025; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ISO 12100:2010 untuk penilaian risiko dan pengurangan risiko; verifikasi fungsi keselamatan terhadap spesifikasi yang ditetapkan. Catat identitas perangkat, versi perangkat lunak, nilai parameter, hasil pemeriksaan, dan checksum; hentikan komisioning bila ada penyimpangan kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel dengan robot 12 kg dan payload beserta EOAT 6 kg, cocokkan konfigurasi payload 6 kg dengan data pabrikan sebelum uji gerak. Latihan: susun daftar periksa untuk memverifikasi interlock pintu, pembumian, payload, serta zona pemindai sel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa tidak menetapkan nilai aman universal untuk jarak, kecepatan, atau gaya. Nilai penerimaan harus diturunkan dari penilaian risiko, konfigurasi aktual, dokumentasi pabrikan, kondisi tempat kerja, dan ketentuan hukum yang berlaku.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 menetapkan persyaratan keselamatan untuk robot industri, sedangkan ISO 10218-2:2025 mencakup aplikasi dan sel robot industri. ISO 13855:2010 membantu menentukan posisi pelindung berdasarkan kecepatan pendekatan bagian tubuh manusia.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi meliputi menganggap indikator panel sebagai bukti semua fungsi aman, memakai payload lama, mengabaikan perubahan perkakas, dan tidak menyimpan nilai awal. Penggantian sensor atau pembaruan perangkat lunak juga dapat memerlukan validasi ulang.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian fungsi keselamatan, fault injection, dan simulasi kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pengujian terkendali untuk membuktikan respons fungsi keselamatan terhadap kondisi normal dan kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa fungsi keselamatan mencapai keadaan yang ditentukan ketika dipicu dan bahwa gangguan yang relevan terdeteksi. Pengujian harus direncanakan, dilakukan oleh personel kompeten, direkam, serta dihentikan jika kondisi uji menimbulkan risiko tak terkendali.</p>
  <h4>Poin bahasan</h4><p>Uji penghenti darurat, interlock, pemantauan kecepatan dan jarak, pembatasan gerak, serta pemulihan setelah gangguan. Fault injection hanya dilakukan dengan metode yang disetujui, dalam lingkungan terkendali, dan tanpa menonaktifkan perlindungan saat orang berada dalam zona bahaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Fault injection adalah pemberian gangguan terkendali untuk menguji deteksi dan respons sistem. Waktu henti adalah selang sejak perintah berhenti sampai gerak berbahaya berakhir; ukur dengan alat dan kondisi yang mewakili konfigurasi produksi. (Rujukan: ISO 10218-2:2025; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan skenario, kondisi awal, metode pemicu, respons yang diharapkan, batas penghentian uji, dan bukti hasil. Bandingkan hasil dengan spesifikasi keselamatan; jangan menyimpulkan PL atau SIL hanya dari satu pengujian fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengujian interlock, pembukaan pintu pelindung harus memicu respons berhenti yang ditentukan sebelum akses ke bahaya memungkinkan. Latihan: buat skenario uji untuk kehilangan sinyal pemindai, termasuk kondisi awal, respons yang diharapkan, dan bukti yang dicatat.</p>
  <h4>Batas Cakupan</h4><p>Simulasi tidak menggantikan pengujian fisik yang diperlukan dan tidak membuktikan semua mode kegagalan. Hindari memasukkan gangguan pada instalasi produksi tanpa izin, analisis risiko, pengamanan area, serta rencana pemulihan yang disetujui.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 mencakup persyaratan aplikasi dan sel robot, dengan Annex C mengenai PL/SIL. Keamanan siber keselamatan dalam ISO 10218-1:2025 juga relevan untuk memastikan perubahan atau akses tidak merusak fungsi keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menguji hanya penghenti darurat, tidak menguji respons terhadap gangguan sensor, dan menganggap keluaran berhenti sebagai bukti robot sudah tidak bergerak. Catatan yang tidak menyebut konfigurasi, alat ukur, dan kondisi uji sulit diaudit.</p>
  </details>
  <details>
  <summary><h3>C. Kurikulum pelatihan operator dan larangan praktik bypass perangkat aman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan isi pelatihan dan perilaku kerja yang menjaga fungsi keselamatan tetap aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempersiapkan operator mengenali batas tugas, bahaya, mode operasi, dan respons terhadap kondisi abnormal. Kompetensi harus diperiksa melalui demonstrasi, bukan hanya kehadiran; otorisasi kerja diberikan sesuai tugas dan prosedur setempat.</p>
  <h4>Poin bahasan</h4><p>Materi mencakup pemeriksaan sebelum mulai, penggunaan penghenti darurat, interaksi aman, penanganan alarm, komunikasi, pelaporan kerusakan, serta prosedur isolasi energi. Tegaskan bahwa sensor, interlock, pembatas kecepatan, dan perangkat pelindung tidak boleh dijumper atau dinonaktifkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bypass adalah tindakan menghindari atau menonaktifkan fungsi perlindungan, termasuk dengan jumper, perubahan parameter, atau manipulasi sensor. Operator terlatih adalah personel yang kompetensinya untuk tugas tertentu telah dinilai dan dicatat oleh organisasi. (Rujukan: ISO 10218-2:2025; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun pelatihan berdasarkan tugas dan hasil penilaian risiko: penjelasan, demonstrasi, praktik diawasi, evaluasi, lalu otorisasi. Catat peserta, materi, hasil uji kompetensi, instruktur, dan kebutuhan pelatihan ulang setelah perubahan proses atau insiden.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator yang menemukan interlock pintu tidak merespons harus menghentikan pekerjaan, menjaga akses tetap terkendali, dan melapor kepada petugas berwenang; ia tidak boleh memasang jumper. Latihan: peragakan respons tersebut memakai skenario pintu sel yang gagal mengunci.</p>
  <h4>Batas Cakupan</h4><p>Pelatihan umum tidak memberi wewenang untuk mengubah konfigurasi keselamatan, memperbaiki sirkuit, atau memasuki zona bahaya. Tugas pemeliharaan dan pemulihan memerlukan prosedur, otorisasi, serta kompetensi khusus sesuai peraturan dan kebijakan organisasi.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-2:2025 membahas keselamatan aplikasi dan sel, sedangkan ISO 10218-1:2025 mencakup keselamatan robot industri dan keamanan siber keselamatan. Perubahan konfigurasi oleh pihak tak berwenang dapat memengaruhi validitas fungsi yang telah diuji.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum mencakup menganggap pengalaman kerja sebagai bukti kompetensi, mengizinkan operator mengubah parameter, dan menjadikan bypass sementara sebagai kebiasaan. Setiap penyimpangan harus dilaporkan, bukan diselesaikan dengan mengurangi perlindungan.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur penanganan benturan, evakuasi jepit, dan reset terkendali</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan prioritas keselamatan manusia dan pengendalian sebelum sistem dipulihkan setelah insiden.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi cedera lanjutan setelah benturan atau terjepit melalui penghentian aman, pemanggilan bantuan, pelepasan korban yang terkendali, dan pemeriksaan sebelum reset. Penyelamatan manusia didahulukan daripada pemulihan produksi.</p>
  <h4>Poin bahasan</h4><p>Ajarkan pengenalan benturan, penggunaan penghenti yang tersedia, komunikasi darurat, isolasi energi bila diperlukan, akses petugas terlatih, dan pelaporan insiden. Jangan menarik korban secara paksa atau memerintahkan reset sebelum bahaya dan kondisi korban dinilai.</p>
  <h4>Definisi &amp; notasi</h4><p>Benturan adalah kontak yang tidak direncanakan antara robot, perkakas, benda kerja, atau manusia. Reset terkendali adalah pengembalian sistem ke keadaan siap hanya setelah penyebab diketahui, zona diperiksa, dan personel diberi tahu. (Rujukan: ISO 10218-2:2025; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan gerak, panggil bantuan, amankan area, dan ikuti prosedur evakuasi yang ditetapkan; gunakan isolasi energi sesuai kebutuhan penyelamatan. Setelah korban ditangani, investigasi pemicu, periksa robot dan pelindung, lakukan validasi terkait, lalu reset oleh personel berwenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam latihan, benda kerja menjepit tangan di antara perkakas dan jig; operator mengaktifkan penghenti darurat, memanggil petugas, dan tidak menggerakkan robot tanpa arahan prosedur penyelamatan. Latihan: susun urutan komunikasi dan pengamanan area untuk skenario tersebut.</p>
  <h4>Batas Cakupan</h4><p>Bab ini bukan panduan medis atau instruksi teknis untuk menggerakkan sumbu robot secara manual. Metode pelepasan harus berasal dari rencana tanggap darurat setempat, petunjuk pabrikan, dan penilaian personel penyelamat yang kompeten.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016 memuat data biomekanik untuk aplikasi kolaboratif; ISO 10218-2:2025 menyerap isi kolaboratif tersebut dan mencakup Annex M serta metode ukur di Annex N. Data batas tidak menggantikan respons darurat dan penilaian risiko.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mereset robot sebelum memeriksa korban, menganggap benturan ringan pasti tidak menimbulkan cedera, dan membiarkan produksi dimulai sebelum penyebab ditelusuri. Rekam urutan kejadian dan pertahankan bukti yang diperlukan untuk investigasi.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal inspeksi berkala dan audit integritas checksum parameter safety</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan inspeksi berkala, pengendalian perubahan, dan verifikasi integritas parameter keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga fungsi keselamatan tetap sesuai konfigurasi tervalidasi sepanjang umur operasi. Jadwal inspeksi harus mempertimbangkan tingkat risiko, intensitas pemakaian, lingkungan, rekomendasi pabrikan, riwayat gangguan, serta perubahan perangkat keras atau perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>Periksa kondisi mekanik, kabel, sensor, interlock, penghenti, pemindai, zona, label, dan catatan gangguan. Audit checksum parameter keselamatan dengan membandingkan hasil baca konfigurasi terhadap nilai dasar terkendali dan menyelidiki setiap ketidakcocokan.</p>
  <h4>Definisi &amp; notasi</h4><p>Checksum adalah nilai ringkas untuk membantu mendeteksi perubahan pada data; ia bukan bukti tunggal bahwa konfigurasi aman. Nilai dasar adalah salinan konfigurasi tervalidasi yang dikendalikan, diberi identitas, dan akses perubahannya dibatasi. (Rujukan: ISO 10218-2:2025; ISO 13849-1:2023.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan frekuensi inspeksi melalui penilaian risiko dan petunjuk pabrikan, lalu catat tanggal, pemeriksa, hasil, dan tindakan korektif. Setelah perubahan resmi, lakukan tinjauan dampak, validasi fungsi terkait, dan tetapkan checksum baru dengan persetujuan berwenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika checksum hasil pembacaan berbeda dari nilai dasar, hentikan penggunaan konfigurasi terkait, lindungi area, dan bandingkan perubahan melalui prosedur pengendalian konfigurasi. Latihan: buat formulir audit yang mencatat checksum, identitas pengendali, tanggal, versi, dan keputusan tindak lanjut.</p>
  <h4>Batas Cakupan</h4><p>Checksum tidak mendeteksi semua kesalahan proses dan tidak menggantikan pemeriksaan fungsi, validasi, atau pengamanan akses. Frekuensi inspeksi tidak dapat ditentukan seragam untuk semua sel; tetapkan berdasarkan risiko, kondisi operasi, dan persyaratan berlaku.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 membahas keamanan siber keselamatan; kontrol akses dan pengelolaan perubahan membantu melindungi parameter. Regulation (EU) 2023/1230 berlaku mulai 20 Januari 2027; ANSI/A3 R15.06-2025 mengadopsi standar untuk AS, dengan Part 3 bagi pengguna terbit Januari 2026.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpan checksum tanpa konfigurasi acuannya, tidak mencatat siapa yang mengubah parameter, dan menerima perbedaan sebagai gangguan administratif. Perubahan yang tidak dapat dijelaskan harus ditangani sebagai persoalan keselamatan sampai ditinjau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Dokumentasi Wajib, Salah Tafsir Lazim, dan Transisi Regulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dokumentasi keselamatan sel robot kolaboratif, kekeliruan penerapan, dan perubahan kerangka regulasi yang relevan. Uraian bersifat panduan teknis, bukan pengganti penilaian risiko spesifik, teks standar resmi, atau nasihat kepatuhan hukum di yurisdiksi tertentu.</p>
  <details>
  <summary><h3>A. Isi berkas teknis wajib sel kolaboratif dan laporan penilaian risiko</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum bukti teknis yang perlu disusun agar bahaya, tindakan pengurangan risiko, dan validasi sel dapat ditelusuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuan subbab ini ialah membantu tim menyusun berkas teknis sel kolaboratif yang konsisten dengan penilaian risiko dan bukti verifikasi. Berkas harus memungkinkan perancang, integrator, pengguna, dan pemeriksa memahami konfigurasi yang dinilai serta batas penggunaan aman.</p>
  <h4>Poin bahasan</h4><p>Catat identitas robot, EOAT, benda kerja, perangkat pelindung, mode operasi, tata letak, batas kecepatan, dan parameter keselamatan. Sertakan diagram rangkaian, logika kontrol keselamatan, instruksi, hasil uji, serta perubahan konfigurasi; jangan menganggap satu daftar dokumen universal menggantikan kewajiban hukum setempat.</p>
  <h4>Definisi &amp; notasi</h4><p>Berkas teknis ialah kumpulan informasi yang membuktikan desain dan pengendalian risiko, sedangkan laporan penilaian risiko merekam bahaya, situasi berbahaya, estimasi risiko, dan keputusan pengurangan risiko. PL berarti Performance Level; SIL berarti Safety Integrity Level; keduanya tidak boleh dipertukarkan tanpa dasar. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; Regulation (EU) 2023/1230; ANSI/A3 R15.06-2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ISO 12100:2010 untuk proses identifikasi bahaya, estimasi dan evaluasi risiko, lalu pengurangan risiko. Tetapkan fungsi keselamatan, tingkat kinerja yang diperlukan, dan validasinya berdasarkan desain aktual; ISO 13849-1:2023 menjelaskan PL a–e serta kategori B–4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sel perakitan dengan robot 12 kg, gripper, pemindai keselamatan, dan meja kerja, berkas mencatat zona pemindaian, skenario berhenti, hasil uji berhenti, serta versi program yang diuji. Latihan: susun daftar bukti untuk memvalidasi fungsi berhenti pelindung pada sel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Daftar dalam subbab ini merupakan kerangka kerja praktis, bukan kutipan daftar wajib bernomor dari standar. Kelengkapan dokumen dan kewajiban penyimpanan bergantung pada peraturan yang berlaku, peran pelaku ekonomi, jenis mesin, dan konfigurasi akhir sel.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 membahas persyaratan keselamatan robot industri, sementara ISO 10218-2:2025 membahas aplikasi dan sel robot industri. Bagian kedua mencakup materi kolaboratif dari ISO/TS 15066:2016 serta Annex C tentang PL/SIL, Annex M tentang biomekanik, dan Annex N tentang metode ukur.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyimpan penilaian risiko tanpa menghubungkannya dengan fungsi keselamatan, hasil pengujian, atau konfigurasi perangkat lunak. Dokumen lama juga dapat menyesatkan bila perubahan EOAT, tata letak, kecepatan, maupun benda kerja tidak ditinjau ulang.</p>
  </details>
  <details>
  <summary><h3>B. Meluruskan mitos cobot otomatis aman dan kekeliruan batas perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa label cobot dan pengaturan perangkat lunak tidak otomatis membuktikan risiko telah terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah membedakan kemampuan kolaboratif dari keselamatan nyata pada seluruh aplikasi. Penilaian harus mempertimbangkan robot, alat, benda kerja, kecepatan, gaya, lintasan, pekerja, serta keadaan yang dapat berubah selama operasi.</p>
  <h4>Poin bahasan</h4><p>ISO 10218-1:2025, edisi ketiga terbit 5 Februari 2025, mencakup Class I dan Class II, uji gaya 50 N, serta keamanan siber keselamatan. Fitur pembatasan kecepatan atau gaya tetap memerlukan integrasi, penilaian risiko, dan verifikasi pada aplikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolaborasi berarti manusia dan robot dapat berbagi ruang kerja dalam kondisi yang ditentukan, bukan bahwa kontak selalu aman. SSM adalah pemantauan kecepatan dan pemisahan; PFL adalah pembatasan daya dan gaya; kedua pendekatan memerlukan batas dan kondisi operasi yang tervalidasi. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; Regulation (EU) 2023/1230; ANSI/A3 R15.06-2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kontak, ukur atau evaluasi gaya dan tekanan sesuai metode yang berlaku serta konfigurasi aktual. Annex M ISO 10218-2:2025 memuat tabel biomekanik, sedangkan Annex N membahas metode ukur; jangan menyamakan nilai batas tabel dengan jaminan aman untuk setiap bentuk kontak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pendekatan PFL, nilai untuk wajah atau rahang ialah 65 N dan 110 N/cm²; pengali transien 2 kali tidak berlaku untuk kepala, wajah, atau leher depan. Latihan: jelaskan mengapa setelan gaya rendah saja belum membuktikan gripper aman menyentuh wajah.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan nilai parameter untuk robot atau aplikasi tertentu. Penentuan batas memerlukan data yang sesuai, metode pengukuran yang relevan, pertimbangan bentuk dan lokasi kontak, serta evaluasi bahaya tambahan seperti tersangkut atau terjepit.</p>
  <h4>Keterkaitan</h4><p>ISO/TS 15066:2016, terbit 4 Februari 2016, berjudul Robots and robotic devices — Collaborative robots. Status revisi masa depannya tercatat 90.92 untuk ISO/AWI 15066-1; tabel A.2 mencakup batas kuasi-statik dan transien bagi 12 wilayah tubuh dan 29 area.</p>
  <h4>Kesalahan umum</h4><p>Mitos yang perlu diluruskan ialah bahwa robot berlabel cobot selalu aman tanpa pagar, atau bahwa pengaturan perangkat lunak menghilangkan bahaya mekanis. Batas dalam program bukan bukti tunggal keselamatan apabila alat tajam, benda kerja, atau zona jepit tidak dinilai.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan umum penempatan scanner, pagar, dan penggunaan gripper tajam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyoroti kesalahan integrasi fisik yang dapat membuat tindakan perlindungan gagal pada kondisi kerja sesungguhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuan subbab ini ialah membiasakan pembaca memeriksa interaksi antara pemindai keselamatan, pagar, akses operator, dan alat robot. Perlindungan harus mencakup lintasan masuk yang masuk akal dan bahaya yang muncul pada setiap mode operasi.</p>
  <h4>Poin bahasan</h4><p>Tempatkan scanner agar zona deteksi tidak terhalang palet, kaki meja, atau benda kerja, dan pastikan jarak mempertimbangkan waktu berhenti. Pagar perlu mencegah akses ke bahaya terkait, sementara gripper tajam menuntut penilaian bahaya tusuk, potong, dan kontak saat berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pemisahan ialah jarak yang memberi waktu bagi sistem untuk mendeteksi pendekatan dan menghentikan gerak berbahaya. ISO 13855:2010 membahas penempatan pelindung dengan memperhatikan kecepatan pendekatan bagian tubuh manusia; konfigurasi dan asumsi pengukuran harus dicatat. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; Regulation (EU) 2023/1230; ANSI/A3 R15.06-2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur waktu respons total sistem, termasuk deteksi dan penghentian, lalu terapkan metode jarak yang sesuai dengan jenis pelindung serta kecepatan pendekatan. Verifikasi jarak berhenti terburuk, bidang pemindaian, titik buta, dan kemungkinan akses menjangkau melewati atau mengitari pagar.</p>
  <h4>Contoh &amp; latihan</h4><p>Scanner yang dipasang di belakang palet setinggi 0,6 m dapat kehilangan deteksi kaki operator yang mendekat dari sisi lain; ubah tata letak dan uji bidang deteksi pada kondisi produksi. Latihan: gambar lintasan akses dan tandai titik buta pada sel yang memakai palet bergerak.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak memberikan jarak pemasangan numerik karena hasilnya bergantung pada data penghentian, jenis perangkat, resolusi, pemasangan, dan pendekatan yang diperkirakan. Gunakan petunjuk produsen dan metode standar yang relevan, kemudian validasi sistem terpasang.</p>
  <h4>Keterkaitan</h4><p>ISO 12100:2010 memberi kerangka umum penilaian dan pengurangan risiko, sedangkan ISO 13855:2010 membantu menentukan posisi pelindung berdasarkan kecepatan pendekatan. ISO 10218-2:2025 mendukung penilaian aplikasi dan sel, termasuk skenario kolaboratif yang telah diintegrasikan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim meliputi mengarahkan scanner ke zona yang terhalang, menganggap pagar cukup hanya karena mengelilingi robot, dan mengabaikan sisi tajam gripper. Menguji satu posisi operator saja tidak membuktikan semua jalur masuk atau kondisi produksi terlindungi.</p>
  </details>
  <details>
  <summary><h3>D. Transisi global: Regulation (EU) 2023/1230 dan ANSI/A3 R15.06-2025</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan arah transisi regulasi Eropa dan standar nasional Amerika Serikat tanpa menyamakan kedudukan hukumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuannya ialah membantu organisasi menyiapkan pemantauan kepatuhan lintas pasar secara tertib. Perubahan standar teknis tidak dengan sendirinya menggantikan kewajiban hukum, dan penerapan harus dikonfirmasi terhadap yurisdiksi, tanggal, serta peran organisasi.</p>
  <h4>Poin bahasan</h4><p>Regulation (EU) 2023/1230 berlaku mulai 20 Januari 2027. ANSI/A3 R15.06-2025 merupakan adopsi nasional Amerika Serikat; Part 3 untuk pengguna terbit Januari 2026. Catat tanggal edisi dan status dokumen sebelum menetapkan rencana transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Regulasi Uni Eropa merupakan instrumen hukum yang berlaku sesuai ketentuan dan tanggal penerapannya. ANSI/A3 R15.06-2025 adalah standar nasional Amerika Serikat, bukan regulasi Uni Eropa; kesesuaian terhadap satu kerangka tidak otomatis membuktikan kesesuaian terhadap kerangka lain. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; Regulation (EU) 2023/1230; ANSI/A3 R15.06-2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat matriks perubahan yang mencatat pasar, produk, pihak bertanggung jawab, edisi acuan, tanggal penerapan, dokumen terdampak, dan tindakan verifikasi. Minta peninjauan regulasi oleh personel kompeten, lalu perbarui penilaian risiko dan berkas teknis sesuai perubahan yang benar-benar berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Produsen yang merencanakan penjualan sel robot di Eropa setelah 20 Januari 2027 dan di Amerika Serikat pada 2026 perlu membuat dua baris pemantauan, bukan satu klaim kesesuaian global. Latihan: susun kolom matriks transisi untuk kedua pasar tersebut.</p>
  <h4>Batas Cakupan</h4><p>Uraian ini tidak menafsirkan pasal tertentu, menetapkan tenggat selain tanggal yang disebut, atau menyimpulkan kewajiban sertifikasi. Periksa teks resmi terbaru dan ketentuan nasional terkait sebelum membuat keputusan hukum atau menyatakan produk memenuhi persyaratan.</p>
  <h4>Keterkaitan</h4><p>ISO 10218-1:2025 dan ISO 10218-2:2025 terbit pada 5 Februari 2025. Edisi baru ini penting dalam pembaruan acuan teknis robot dan sel, tetapi hubungan formalnya dengan hukum atau standar nasional harus dinilai dalam konteks pasar masing-masing.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap tanggal terbit standar sama dengan tanggal berlaku regulasi, atau menganggap adopsi nasional setara dengan peraturan pemerintah. Kesalahan lain ialah memperbarui dokumen tanpa memeriksa apakah perubahan memengaruhi desain, instruksi, pengujian, atau tanggung jawab pelaku.</p>
  </details>
  <details>
  <summary><h3>E. Peta lanjutan ke Buku 35 dan pendalaman rumpun Robotika Cerdas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan pembaca dari kepatuhan keselamatan sel menuju kajian lanjutan integrasi, kendali, dan kecerdasan robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tujuan subbab ini ialah menempatkan dokumentasi keselamatan sebagai bagian dari siklus rekayasa, bukan pekerjaan administratif terpisah. Pembaca diarahkan memperdalam integrasi robot, kendali mekatronika, pengujian, dan pengelolaan perubahan melalui materi lanjutan.</p>
  <h4>Poin bahasan</h4><p>Peta belajar dapat bergerak dari penilaian risiko dan validasi fungsi keselamatan menuju integrasi sensor, perencanaan gerak, interaksi manusia-robot, dan pengelolaan data. Setiap kemampuan cerdas harus dinilai terhadap pengaruhnya pada fungsi keselamatan dan kondisi operasi yang tervalidasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Robotika cerdas menggabungkan persepsi, perencanaan, kendali, dan interaksi untuk menghasilkan perilaku adaptif. Adaptasi bukan sinonim keselamatan; keputusan berbasis sensor atau model harus memiliki batas, respons gagal, dan keterlacakan yang sesuai dengan analisis risiko. (Rujukan: ISO 10218-1:2025; ISO 10218-2:2025; Regulation (EU) 2023/1230; ANSI/A3 R15.06-2025.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap fitur baru, tetapkan fungsi, masukan, keluaran, kondisi gagal, batas operasi, dan bukti pengujian. Tinjau ulang risiko bila perubahan model persepsi, lintasan, kecepatan, atau alat dapat mengubah paparan manusia terhadap bahaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kamera menambah kemampuan mengenali baki, tim tetap menguji apakah baki yang salah dikenali dapat mengubah lintasan robot ke zona operator. Latihan: tulis tiga skenario kegagalan persepsi dan satu tindakan verifikasi untuk masing-masing skenario pada sel perakitan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memberi arah belajar, bukan uraian implementasi kecerdasan buatan atau metode sertifikasi. Rujukan ke Buku 35 berfungsi sebagai peta lanjutan dalam rangkaian bahan belajar; cakupan dan isi teknisnya perlu dibaca pada buku tersebut.</p>
  <h4>Keterkaitan</h4><p>Pendalaman rumpun Robotika Cerdas melengkapi kajian Robotika dan Sistem Robot Cerdas serta Kontrol Mekatronika dan Robotika. Dasar keselamatan tetap bertumpu pada penilaian risiko ISO 12100:2010 dan persyaratan sistem kontrol terkait ISO 13849-1:2023.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menambahkan fungsi cerdas tanpa menilai dampaknya pada batas keselamatan, atau menganggap data uji simulasi cukup untuk mewakili kondisi nyata. Perubahan perangkat lunak perlu ditelusuri, diuji, dan ditinjau ulang terhadap risiko aplikasi.</p>
  </details>
</details>
