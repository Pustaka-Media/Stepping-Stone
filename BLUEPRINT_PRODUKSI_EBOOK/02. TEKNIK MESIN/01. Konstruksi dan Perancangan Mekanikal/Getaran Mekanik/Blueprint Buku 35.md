<h1>Diagnosis Getaran: Unbalance hingga Kelonggaran</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> Studi kasus diagnosis getaran: ketidakseimbangan massa (komponen 1x RPM), misalignment (komponen 2x RPM, terutama aksial), mechanical loosening (harmonik banyak dan noise floor naik), kerusakan bantalan gelinding (BPFO, BPFI, BSF, FTF tingkat pengantar), dan gear mesh fault; membaca pola spektrum dan tren; mekanisme eksitasi unbalance dan kurva resonansi dibahas di Buku 27 (Konstruksi dan Perancangan Mekanikal), di sini polanya dibaca untuk diagnosis; batasan diagnosis getaran di lapangan. TIDAK membahas penyusunan program predictive maintenance (milik rumpun Perawatan Prediktif dan Condition Monitoring), analisis kegagalan dan FMEA (milik rumpun Analisis Kegagalan Mesin dan FMEA), serta desain ulang komponen.</p>

<details>
<summary><h2>Bab 1: Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembacaan komponen satu kali putaran per menit (1× RPM) sebagai petunjuk ketidakseimbangan massa, bukan sebagai bukti tunggal penyebab kerusakan. Diagnosis menggabungkan spektrum, fase, kondisi operasi, dan pemeriksaan mesin; mekanisme eksitasi serta kurva resonansi dirujuk ke Buku 27, bukan dibahas ulang di sini.</p>
<details>
<summary><h3>A. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali tanda spektral yang konsisten dengan ketidakseimbangan dan membedakannya dari kesimpulan prematur tentang kerusakan komponen.</p>
<h4>Poin bahasan</h4><ul><li>Puncak radial pada 1× RPM sering dominan ketika massa rotor tidak seimbang.</li><li>Amplitudo dan fase dapat berubah menurut arah ukur, putaran, beban, serta kondisi tumpuan.</li><li>Puncak 1× saja tidak membuktikan unbalance; kelonggaran, kelengkungan poros, atau respons resonan dapat memberi pola serupa.</li><li>Bandingkan spektrum horizontal, vertikal, dan aksial, lalu periksa kestabilan tren.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketidakseimbangan massa ialah distribusi massa rotor yang menghasilkan resultan gaya sentrifugal saat berputar. Dalam diagnosis, pola yang dicari adalah respons sinkron terhadap putaran, lazimnya puncak 1× yang menonjol pada arah radial.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi putaran f_r = N/60; komponen sinkron pertama berada di f_1× = f_r. Gaya eksitasi ideal F = m e (2πf_r)², tetapi amplitudo getaran terukur juga dipengaruhi respons struktur.</p>
<h4>Contoh &amp; latihan</h4><p>Rotor 1.800 RPM memiliki f_r = 1.800/60 = 30 Hz; puncak radial 30 Hz yang konsisten dengan takometer mendukung dugaan unbalance, bukan memastikan penyebabnya. Latihan: berapa 1× pada 1.200 RPM? (kunci: 20 Hz).</p>
<h4>Batas Cakupan</h4><p>Jangan menetapkan bobot koreksi hanya dari tinggi puncak. Evaluasi fase, pengulangan pengukuran, pemasangan sensor, serta kondisi kecepatan dan beban.</p>
<h4>Keterkaitan</h4><p>Pola ini menjadi landasan pembacaan bab; pembandingan dengan harmonik misalignment, kelonggaran, bantalan, dan gear mesh dibahas dalam cakupan buku pada bab terkait.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015 untuk interpretasi diagnostik; ISO 20816-3:2022 untuk evaluasi getaran mesin dalam cakupan standar; Mobius Institute, materi analisis spektrum.</p>
</details>
<details>
<summary><h3>B. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan informasi katalog untuk memastikan konfigurasi pengukuran dan kondisi mesin yang diperlukan sebelum menafsirkan puncak 1×.</p>
<h4>Poin bahasan</h4><ul><li>Catat rentang putaran, jenis bantalan, arah poros, serta titik ukur yang ditentukan pabrikan mesin.</li><li>Bedakan data batas getaran produk dari kriteria diagnosis sumber getaran.</li><li>Pastikan konfigurasi sensor dan rentang frekuensi alat mencakup frekuensi putar serta harmonik yang hendak diperiksa.</li><li>Gunakan katalog bantalan untuk identifikasi geometri, bukan untuk menyimpulkan unbalance.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan komponen dari katalog pada konteks diagnosis berarti mencocokkan identitas dan spesifikasi komponen terpasang dengan data pabrikan agar frekuensi karakteristik dan kondisi pengukuran ditafsirkan benar.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi katalog yang kerap diperlukan: f_r = N/60. Jika katalog menyatakan frekuensi dalam orde, f = O f_r, dengan O sebagai orde terhadap putaran.</p>
<h4>Contoh &amp; latihan</h4><p>Mesin berputar 1.500 RPM menghasilkan f_r = 25 Hz; kanal dengan rentang analisis sampai 500 Hz mencakup 1× 25 Hz dan komponen lebih tinggi, tetapi resolusi harus tetap memadai. Latihan: berapa frekuensi 2×? (kunci: 50 Hz).</p>
<h4>Batas Cakupan</h4><p>Katalog tidak menggantikan pengukuran lapangan. Jangan menerapkan batas produk atau angka keseimbangan rotor sebagai ambang universal getaran mesin terpasang.</p>
<h4>Keterkaitan</h4><p>Data nameplate dan katalog membantu menentukan kondisi rujukan bagi evaluasi spektrum pada Subbab A; pemilihan bantalan juga berguna saat menilai frekuensi BPFO, BPFI, BSF, dan FTF di bab bantalan.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; katalog teknis pabrikan mesin, sensor, dan bantalan yang sesuai dengan unit terpasang.</p>
</details>
<details>
<summary><h3>C. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi posisi puncak spektrum dengan hitungan sederhana sebelum mengaitkannya dengan kecepatan poros.</p>
<h4>Poin bahasan</h4><ul><li>Hitung frekuensi putaran dari RPM aktual, bukan hanya nilai nominal nameplate.</li><li>Bandingkan letak puncak dengan frekuensi sinkron dan toleransi perubahan kecepatan selama akuisisi.</li><li>Periksa satuan sumbu frekuensi dan konfigurasi spektrum agar Hz tidak tertukar dengan CPM.</li><li>Gunakan kalkulasi sebagai pemeriksaan kewajaran, bukan pengganti pemeriksaan fase atau kondisi mekanis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang ialah pembandingan frekuensi yang ditaksir dari putaran mesin dengan lokasi puncak hasil pengukuran. Keselarasan mendukung identifikasi orde, sedangkan ketidakselarasan menuntut pemeriksaan tachometer dan pengaturan instrumen.</p>
<h4>Rumus &amp; prosedur</h4><p>f_1× = N/60 Hz; dalam CPM, nilai 1× sama dengan N. Untuk puncak f_p, orde O = f_p/f_r.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 1.800 RPM, f_r = 1.800/60 = 30 Hz. Puncak 60 Hz memiliki orde 60/30 = 2×, bukan 1×; bila puncak yang diamati 29,8 Hz, selisih terhadap putaran nominal perlu diperiksa terhadap RPM aktual. Latihan: orde puncak 90 Hz pada 1.800 RPM? (kunci: 3×).</p>
<h4>Batas Cakupan</h4><p>Nilai puncak dapat melebar atau bergeser akibat perubahan kecepatan, resolusi FFT, kebocoran spektral, dan ketidakstabilan operasi. Jangan membulatkan hasil sebelum memeriksa mutu akuisisi.</p>
<h4>Keterkaitan</h4><p>Hitungan ini memperkuat penetapan frekuensi sinkron pada Subbab A dan mencegah salah klasifikasi puncak yang dapat mengacaukan penilaian komponen lain.</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations; ISO 13373-3:2015, panduan pengukuran dan analisis getaran.</p>
</details>
<details>
<summary><h3>D. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi salah diagnosis yang timbul ketika pengukuran 1× dilakukan tanpa kendali kondisi dan prosedur yang memadai.</p>
<h4>Poin bahasan</h4><ul><li>Mengukur pada lokasi berbeda setiap kali membuat tren amplitudo tidak sebanding.</li><li>Menganggap setiap puncak terbesar sebagai unbalance mengabaikan sumber sinkron lain.</li><li>Sensor longgar, kabel bergerak, atau magnet pada permukaan tidak rata dapat mencemari data.</li><li>RPM yang berubah ketika rekaman berlangsung mengaburkan posisi puncak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah praktik pengukuran atau interpretasi yang menghasilkan kesimpulan tidak didukung data. Pada diagnosis 1×, masalah paling umum ialah menyamakan frekuensi putar dengan penyebab tunggal tanpa pemeriksaan silang.</p>
<h4>Rumus &amp; prosedur</h4><p>Kesalahan persentase terhadap putaran rujukan dapat dihitung sebagai ε = |N_ukur − N_rujukan|/N_rujukan × 100%. Nilai ini hanya menunjukkan perbedaan kecepatan, bukan tingkat kerusakan.</p>
<h4>Contoh &amp; latihan</h4><p>Putaran rujukan 1.800 RPM dan takometer menunjukkan 1.770 RPM: ε = |1.770−1.800|/1.800 × 100% = 1,67%. Puncak sinkron sebaiknya dibandingkan dengan 29,5 Hz, bukan otomatis 30 Hz. Latihan: berapa frekuensi 1× pada 1.770 RPM? (kunci: 29,5 Hz).</p>
<h4>Batas Cakupan</h4><p>Angka selisih RPM tidak menentukan kelayakan mesin. Penilaian wajib mempertimbangkan instrumen, kondisi operasi, lokasi ukur, dan kriteria yang relevan.</p>
<h4>Keterkaitan</h4><p>Praktik yang konsisten menjaga keterbandingan data tren pada diagnosis; pembahasan ini tidak menyusun program predictive maintenance.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook, untuk perhatian pada praktik pengukuran mesin berputar.</p>
</details>
<details>
<summary><h3>E. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan keputusan diagnostik yang dapat dipertanggungjawabkan tanpa melampaui batas menuju desain ulang atau tindakan koreksi yang belum terverifikasi.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan dugaan unbalance sebagai tingkat keyakinan, bukan kepastian berdasarkan satu puncak.</li><li>Syaratkan pengulangan pengukuran pada kondisi operasi yang setara.</li><li>Periksa fase dan perbedaan arah radial sebelum merekomendasikan pemeriksaan keseimbangan rotor.</li><li>Pisahkan temuan, interpretasi, dan tindakan lanjutan dalam catatan teknis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan akhir pada subbab ini adalah keputusan diagnosis: apakah pola 1× cukup kuat untuk memprioritaskan pemeriksaan keseimbangan. Istilah tersebut tidak berarti keputusan desain komponen atau penentuan bobot koreksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio dominansi 1× dapat dipakai sebagai deskriptor lokal: D = A_1×/A_total, dengan kedua amplitudo harus memakai basis dan rentang analisis yang sama. Rasio bukan ambang universal kerusakan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika A_1× = 4,0 mm/s RMS dan A_total = 5,0 mm/s RMS pada rentang yang sama, D = 4,0/5,0 = 0,80. Dominansi ini mendukung fokus pemeriksaan pada respons sinkron, bukan bukti sebab tunggal. Latihan: jika nilainya 3/6 mm/s, berapa D? (kunci: 0,50).</p>
<h4>Batas Cakupan</h4><p>Jangan mengubah rasio deskriptif menjadi kriteria penerimaan. Keputusan koreksi memerlukan prosedur khusus, otorisasi, dan verifikasi yang tidak dicakup di sini.</p>
<h4>Keterkaitan</h4><p>Hasil diagnosis dapat menjadi masukan bagi pemeriksaan teknis berikutnya; desain ulang komponen dan program pemeliharaan berada di luar cakupan bab ini.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>F. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi agar pembacaan spektrum, perhitungan frekuensi, dan laporan teknis tidak menimbulkan salah tafsir.</p>
<h4>Poin bahasan</h4><ul><li>RPM atau r/min menyatakan laju putar; Hz menyatakan siklus per detik.</li><li>Orde 1× adalah frekuensi sama dengan putaran poros dalam Hz.</li><li>Amplitudo getaran harus menyebut besaran dan jenisnya, misalnya kecepatan RMS dalam mm/s.</li><li>Simbol massa dan eksentrisitas dalam persamaan gaya harus dibedakan dari amplitudo sensor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi diagnostik mengaitkan besaran fisik dengan simbol dan satuan SI atau satuan pelaporan yang dinyatakan jelas. Konsistensi ini diperlukan karena spektrum dapat menampilkan perpindahan, kecepatan, atau percepatan.</p>
<h4>Rumus &amp; prosedur</h4><p>N: putaran (RPM); f_r: frekuensi putar (Hz); m: massa (kg); e: eksentrisitas (m); ω = 2πf_r (rad/s); A_v: kecepatan getaran (mm/s RMS).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 1.800 RPM, f_r = 30 Hz dan ω = 2π(30) = 188,5 rad/s. Nilai 4 mm/s RMS adalah kecepatan getaran, bukan eksentrisitas rotor. Latihan: ubah 900 RPM menjadi Hz. (kunci: 15 Hz).</p>
<h4>Batas Cakupan</h4><p>Jangan membandingkan amplitudo puncak dengan RMS seolah-olah setara; untuk sinyal sinus murni, puncak = √2 × RMS, tetapi hubungan itu tidak berlaku umum bagi sinyal kompleks.</p>
<h4>Keterkaitan</h4><p>Definisi besaran ini digunakan dalam rumus gaya pada Subbab A serta pemeriksaan frekuensi pada Subbab C; pelaporan harus mencantumkan satuan dan jenis amplitudo.</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations; ISO 13373-3:2015; ISO 20816-3:2022.</p>
</details>
<details>
<summary><h3>G. Pola Spektrum Ketidakseimbangan Massa pada Komponen Satu Kali RPM: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerangkan penggunaan persamaan dasar untuk menaksir gaya sentrifugal terkait unbalance serta batas interpretasi getaran terukur.</p>
<h4>Poin bahasan</h4><ul><li>Persamaan gaya menghubungkan massa tak seimbang, radius, dan kuadrat kecepatan sudut.</li><li>Kenaikan RPM dapat memperbesar gaya secara kuadrat jika massa dan eksentrisitas tetap.</li><li>Amplitudo pada rumah bantalan bukan gaya rotor secara langsung.</li><li>Respons dinamis mesin memisahkan hubungan sederhana antara eksitasi dan hasil ukur.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Unbalance statis ideal dimodelkan sebagai produk massa efektif dan eksentrisitas dari sumbu putar. Model ini menaksir gaya sinkron, bukan amplitudo getaran yang akan terbaca pada sensor.</p>
<h4>Rumus &amp; prosedur</h4><p>U = m e (kg·m); F_u = Uω² = m e (2πN/60)² (N), dengan N dalam RPM. Persamaan mengasumsikan rotasi tetap dan parameter unbalance tidak berubah.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk m = 0,020 kg, e = 0,001 m, dan N = 1.800 RPM, U = 0,000020 kg·m; ω ≈ 188,5 rad/s; F_u ≈ 0,000020 × 188,5² = 0,71 N. Latihan: jika RPM turun separuh, berapa gaya relatifnya? (kunci: seperempat).</p>
<h4>Batas Cakupan</h4><p>Model mengabaikan kekakuan, redaman, resonansi, kopling, dan kondisi dudukan. Karena itu gaya hasil hitung tidak boleh dikonversi langsung menjadi mm/s tanpa model respons tervalidasi.</p>
<h4>Keterkaitan</h4><p>Persamaan ini memberi konteks fisik bagi puncak 1× yang diamati, sementara kurva resonansi dan mekanisme eksitasi dirujuk ke Buku 27.</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations; ISO 13373-3:2015; ISO 13373-3:2015 untuk pendekatan pemantauan getaran mesin.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan fasa dan arah ukur radial sebagai bukti tambahan untuk menilai dugaan ketidakseimbangan, bukan sebagai penentu tunggal jenis kerusakan. Pembacaan dibatasi pada kondisi pengukuran, konsistensi acuan, serta pola respons mesin yang dapat diperiksa di lapangan.</p>
<details>
<summary><h3>A. Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan pengukuran yang dapat membuat fasa tampak mendukung dugaan ketidakseimbangan, padahal datanya tidak sebanding atau kondisi mesinnya berubah.</p>
<h4>Poin bahasan</h4><ul><li>Membandingkan sudut hanya jika takometer dan penanda sudut memakai acuan yang sama.</li><li>Memasang sensor pada lokasi dan orientasi radial yang konsisten.</li><li>Memeriksa kestabilan putaran serta mutu sinyal sebelum menafsirkan hasil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fasa 1x adalah posisi sudut komponen getaran pada frekuensi satu kali putaran terhadap penanda referensi poros. Nilainya bergantung pada arah putaran, posisi penanda, polaritas sensor, dan konvensi sudut alat.</p>
<h4>Rumus &amp; prosedur</h4><p>Selisih fasa terlipat: Δφ = ((φ₂ − φ₁ + 180°) mod 360°) − 180°. Hasil berada dalam rentang −180° hingga +180°.</p>
<h4>Contoh &amp; latihan</h4><p>Dua bantalan menghasilkan fasa 1x sebesar 38° dan 126° dengan referensi sama. Δφ = 126° − 38° = 88°. Ini menunjukkan respons tidak sefasa, tetapi belum membuktikan penyebabnya. Latihan: jika bacaan kedua 218°, berapa selisih terlipat? (kunci: −180°).</p>
<h4>Batas Cakupan</h4><p>Kesalahan menempelkan reflektor takometer, perubahan titik sensor, atau kabel yang mengubah polaritas dapat menggeser bacaan. Sudut mendekati 180° juga perlu ditafsirkan bersama geometri dan bentuk spektrum.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil ini untuk memperkuat atau melemahkan dugaan dari puncak 1x dan tren, bukan menggantikan pemeriksaan misalignment, kelonggaran, maupun kondisi bantalan.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015 untuk pengukuran dan evaluasi getaran; Mobius Institute, materi pengukuran fasa.</p>
</details>
<details>
<summary><h3>B. Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan rancangan pengambilan data radial yang praktis dan dapat diulang untuk membandingkan respons 1x pada mesin berputar.</p>
<h4>Poin bahasan</h4><ul><li>Pilih dua titik ukur yang mewakili bantalan atau sisi mesin yang hendak dibandingkan.</li><li>Tentukan arah horizontal dan vertikal berdasarkan posisi fisik mesin, bukan label yang diasumsikan.</li><li>Dokumentasikan orientasi sensor, penanda poros, dan arah putaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Arah radial ialah arah tegak lurus terhadap sumbu poros; horizontal dan vertikal merupakan orientasi setempat yang ditetapkan terhadap mesin. Fasa relatif hanya bermakna jika kedua kanal menggunakan acuan waktu bersama.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi putaran ke frekuensi: fᵣ = N/60. Pada N = 1.800 rpm, fᵣ = 30 Hz, sehingga komponen 1x berada pada 30 Hz.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pompa 1.800 rpm, titik A di bantalan dekat kopling diukur horizontal, titik B di bantalan luar juga horizontal. Komponen 1x masing-masing 3,2 mm/s dan 2,4 mm/s; frekuensinya 1.800/60 = 30 Hz. Kesamaan arah membuat perbandingan fasa lebih bermakna. Latihan: berapa frekuensi 1x pada 1.500 rpm? (kunci: 25 Hz).</p>
<h4>Batas Cakupan</h4><p>Arah ukur yang dipilih tidak menjamin identifikasi sumber. Kekakuan fondasi, dudukan sensor, beban, dan perubahan suhu dapat memengaruhi amplitudo maupun sudut terukur.</p>
<h4>Keterkaitan</h4><p>Rancangan ini melengkapi pembacaan spektrum dan tren; kurva resonansi serta mekanisme eksitasi dibahas dalam Buku 27, bukan diulang di sini.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 20816-3:2022 untuk pengukuran getaran mesin industri.</p>
</details>
<details>
<summary><h3>C. Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyamakan notasi agar catatan lapangan, grafik polar, dan perbandingan kanal tidak menimbulkan tafsir sudut atau satuan yang berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Tuliskan acuan sudut dan arah putaran bersama setiap hasil fasa.</li><li>Bedakan frekuensi putar dari frekuensi dalam hertz.</li><li>Sertakan jenis besaran getaran, misalnya kecepatan RMS atau perpindahan puncak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>φ menyatakan sudut fasa dalam derajat atau radian; N adalah kecepatan putar dalam rpm; fᵣ ialah frekuensi putar dalam hertz. A₁x dapat menyatakan amplitudo komponen satu kali putaran, dengan satuan mengikuti besaran yang diukur.</p>
<h4>Rumus &amp; prosedur</h4><p>fᵣ = N/60; ωᵣ = 2πfᵣ. Untuk N = 1.200 rpm, fᵣ = 20 Hz dan ωᵣ ≈ 125,7 rad/s.</p>
<h4>Contoh &amp; latihan</h4><p>Pada motor 1.200 rpm, catatan menyebut A₁x = 2,8 mm/s RMS dan φ = 42° terhadap penanda reflektif, dilihat searah ujung poros. Frekuensi putarnya 1.200/60 = 20 Hz. Latihan: ubah 90° menjadi radian. (kunci: π/2 rad).</p>
<h4>Batas Cakupan</h4><p>Sudut tanpa penjelasan acuan tidak dapat dibandingkan secara andal. Jangan menyamakan mm/s RMS dengan perpindahan dalam µm puncak; besaran dan cara pemrosesannya berbeda.</p>
<h4>Keterkaitan</h4><p>Notasi yang tertib membantu menghubungkan fasa radial dengan puncak 1x serta catatan tren, tanpa mengubahnya menjadi ukuran langsung besar ketidakseimbangan.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Rao, Mechanical Vibrations, untuk hubungan frekuensi dan kecepatan sudut.</p>
</details>
<details>
<summary><h3>D. Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan perhitungan selisih sudut dan hubungan representasi fasor yang berguna saat memeriksa konsistensi respons radial 1x.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan kanal pembanding dan acuan sudut terlebih dahulu.</li><li>Gunakan sudut terlipat agar beda fase melewati batas 0°/360° terbaca ringkas.</li><li>Pastikan amplitudo dan fasa diekstrak pada frekuensi 1x yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fasor adalah representasi kompleks suatu komponen sinusoidal melalui amplitudo dan sudut. Perbandingan fasor 1x dapat menunjukkan keserupaan atau perbedaan respons di dua lokasi, bukan identitas penyebab getaran.</p>
<h4>Rumus &amp; prosedur</h4><p>X = A∠φ = A(cos φ + j sin φ). Untuk dua kanal, Δφ dihitung dari arg(X₂X₁*) dengan X₁* sebagai konjugat kompleks; hasil sudut dinyatakan dalam derajat atau radian.</p>
<h4>Contoh &amp; latihan</h4><p>Kanal pertama memiliki X₁ = 2,0∠20° mm/s, kanal kedua X₂ = 1,5∠110° mm/s. Perkalian X₂X₁* memberi sudut 110° − 20° = 90°. Latihan: jika X₂ bersudut 5° dan X₁ 350°, berapa selisih terlipat? (kunci: 15°).</p>
<h4>Batas Cakupan</h4><p>Persamaan mengandaikan sinyal periodik cukup stabil dan kanal tersinkron. Campuran harmonik, modulasi, putaran berubah, atau sinyal bising dapat membuat estimasi fasa 1x tidak stabil.</p>
<h4>Keterkaitan</h4><p>Interpretasi tetap perlu dicocokkan dengan spektrum, tren, serta kondisi pemasangan; harmonik banyak atau noise floor tinggi dapat menunjuk masalah lain seperti kelonggaran.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF, Vibration Diagnostic Guide; Wowk, Machinery Vibration.</p>
</details>
<details>
<summary><h3>E. Fasa dan Arah Ukur Radial untuk Menguatkan Dugaan Ketidakseimbangan: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberi urutan kerja yang dapat diulang untuk memperoleh perbandingan fasa radial dan menilai apakah temuannya mendukung dugaan ketidakseimbangan.</p>
<h4>Poin bahasan</h4><ul><li>Catat identitas mesin, putaran, titik ukur, orientasi, dan penanda referensi.</li><li>Ambil data dua kanal pada kondisi operasi yang relatif tetap.</li><li>Hitung selisih sudut, lalu periksa kesesuaiannya dengan spektrum dan tren.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembandingan fasa ialah evaluasi beda sudut komponen pada frekuensi yang sama, diukur menggunakan referensi putaran yang konsisten. Hasilnya menjadi bukti diagnostik pendamping, bukan keputusan koreksi massa.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung: fᵣ = N/60; Δφ = φ₂ − φ₁; lipat Δφ ke rentang −180° sampai +180°. Catat pula amplitudo masing-masing kanal dan satuannya.</p>
<h4>Contoh &amp; latihan</h4><p>Kipas berputar 1.500 rpm, sehingga fᵣ = 1.500/60 = 25 Hz. Fasa horizontal pada bantalan kiri 34° dan kanan 61°; Δφ = 27°. Jika puncak 25 Hz dominan dan pembacaan berulang stabil, data konsisten dengan dugaan unbalance, belum memastikan diagnosis. Latihan: fasa 12° dan 172° menghasilkan Δφ berapa? (kunci: 160°).</p>
<h4>Batas Cakupan</h4><p>Hentikan perbandingan jika putaran berfluktuasi, sinyal takometer terputus, atau posisi sensor berubah. Jangan menarik kesimpulan dari satu pengambilan data yang tidak dapat diulang.</p>
<h4>Keterkaitan</h4><p>Bandingkan hasil dengan tren sebelumnya dan inspeksi kondisi dudukan. Bila muncul 2x dominan, harmonik berderet, atau noise meningkat, kaji alternatif misalignment dan mechanical loosening.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 20816-3:2022; Piotrowski, Shaft Alignment Handbook.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan komponen 2× putaran dan dominasi respons aksial sebagai petunjuk diagnosis ketidaksejajaran, bukan sebagai bukti tunggal penyebab getaran. Pengukuran, kondisi operasi, dan kemungkinan sumber lain perlu diperiksa sebelum menyimpulkan kondisi mesin.</p>
<details>
<summary><h3>A. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan besaran frekuensi dan amplitudo yang dipakai untuk menguji dugaan ketidaksejajaran pada mesin berputar.</p>
<h4>Poin bahasan</h4><ul><li>Frekuensi putaran poros dihitung dari kecepatan dalam rpm; komponen orde kedua berada pada dua kali frekuensi tersebut.</li><li>Respons aksial 2× sering terlihat pada kopling yang mengalami ketidaksejajaran, tetapi pola ini tidak unik untuk kondisi itu.</li><li>Perbandingan spektrum perlu memakai titik ukur, arah sensor, dan keadaan operasi yang konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketidaksejajaran ialah ketidakcocokan posisi atau sudut garis sumbu poros yang terhubung. Dalam diagnosis getaran, ciri 2× RPM aksial merupakan indikasi, bukan ukuran langsung besar offset atau sudut.</p>
<h4>Rumus &amp; prosedur</h4><p>f₁ = n/60; f₂ = 2n/60. Untuk simpangan sinusoidal x puncak, v RMS = 2πf x puncak/√2. Persamaan konversi terakhir berlaku bila komponen dominan sinusoidal dan frekuensi diketahui.</p>
<h4>Contoh &amp; latihan</h4><p>Pada motor 1.500 rpm, f₁ = 1.500/60 = 25 Hz dan f₂ = 50 Hz. Jika simpangan aksial puncak pada 50 Hz sebesar 10 µm, kecepatan RMS = 2π × 50 × 0,000010/√2 = 0,00222 m/s atau 2,22 mm/s. Latihan: berapa f₂ pada 1.800 rpm? (kunci: 60 Hz).</p>
<h4>Batas Cakupan</h4><p>Jangan menafsirkan amplitudo 2× sebagai besaran misalignment geometris. Kekakuan penyangga, resonansi lokal, beban, dan sumber gaya lain dapat mengubah respons terukur.</p>
<h4>Keterkaitan</h4><p>Untuk pembacaan lapangan, sandingkan orde 2× aksial dengan komponen radial, fase, kondisi kopling, serta riwayat sebelum dan sesudah perubahan operasi.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Mobius Institute, materi analisis getaran; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>B. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan pemeriksaan spektrum agar komponen dua kali putaran tidak salah dikenali sebagai frekuensi tetap atau harmonik lain.</p>
<h4>Poin bahasan</h4><ul><li>Catat rpm aktual, beban, temperatur, konfigurasi sensor, dan lokasi pengukuran.</li><li>Hitung frekuensi putaran sebagai acuan sebelum menetapkan orde puncak spektrum.</li><li>Bandingkan kanal aksial pada kedua sisi kopling dengan arah dan skala yang seragam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Orde adalah rasio frekuensi puncak terhadap frekuensi poros. Nilai yang mendekati 2,00 menunjukkan kedekatan terhadap harmonik kedua, dengan toleransi ditentukan oleh resolusi spektrum dan kestabilan kecepatan.</p>
<h4>Rumus &amp; prosedur</h4><p>O = f_peak/f₁; Δf = f_peak − 2f₁. Untuk spektrum beresolusi Δf_bin, puncak hanya dapat dipisahkan secara bermakna bila jaraknya cukup terhadap lebar bin dan pelebaran akibat perubahan kecepatan.</p>
<h4>Contoh &amp; latihan</h4><p>Mesin berputar 1.800 rpm memiliki f₁ = 30 Hz. Puncak aksial tercatat 59,8 Hz, sehingga orde = 59,8/30 = 1,993 dan selisih dari 2f₁ adalah −0,2 Hz. Hasil itu konsisten dengan orde kedua, tetapi belum membuktikan misalignment. Latihan: jika puncak 90 Hz, berapa ordonya? (kunci: 3,00).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini mengandaikan tachometer mewakili putaran poros yang dianalisis. Pada penggerak berkecepatan berubah, gunakan referensi putaran yang tersinkron dan hindari membandingkan rekaman dengan kondisi berbeda.</p>
<h4>Keterkaitan</h4><p>Sesudah identifikasi orde, periksa tren amplitudo, fase, serta spektrum radial. Puncak yang mengikuti rpm berbeda dari frekuensi listrik atau frekuensi elemen mesin yang relatif tetap.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>C. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan tabel dan grafik sebagai alat pembanding pola, sembari membedakan interpretasi spektrum dari penilaian tingkat keparahan mesin.</p>
<h4>Poin bahasan</h4><ul><li>Grafik spektrum memperlihatkan posisi serta amplitudo puncak, sedangkan grafik tren menunjukkan perubahan terhadap waktu.</li><li>Tabel referensi pola membantu menyusun hipotesis, bukan menetapkan penyebab secara otomatis.</li><li>Nilai batas getaran umum tidak menggantikan evaluasi ciri 2× pada arah aksial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Spektrum adalah representasi amplitudo getaran terhadap frekuensi. Tren ialah rangkaian nilai terukur yang dikumpulkan pada titik dan kondisi operasi yang cukup sebanding untuk menilai perubahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika amplitudo 2× pada dua waktu adalah A₂,awal dan A₂,kini, perubahan relatif (%) = 100(A₂,kini − A₂,awal)/A₂,awal. Rumus ini tidak bermakna bila pengaturan ukur atau keadaan operasi tidak sebanding.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pompa 1.500 rpm, tabel puncak mencatat aksial 2× sebesar 1,2 mm/s RMS pada awal bulan dan 1,8 mm/s RMS kemudian. Perubahan relatif = 100(1,8 − 1,2)/1,2 = 50%. Latihan: jika nilainya turun dari 2,0 menjadi 1,5 mm/s, berapa perubahan relatif? (kunci: −25%).</p>
<h4>Batas Cakupan</h4><p>Skala logaritmik, satuan puncak versus RMS, rentang frekuensi, serta filter dapat mengubah tampilan. Pastikan keterangan sumbu dan parameter ukur terbaca sebelum membandingkan gambar standar.</p>
<h4>Keterkaitan</h4><p>ISO 20816-3 menyediakan kerangka evaluasi getaran mesin tertentu berdasarkan kelas dan kondisi pemasangan; standar itu bukan tabel diagnosis khusus untuk misalignment.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; SKF Vibration Handbook.</p>
</details>
<details>
<summary><h3>D. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pemisahan antara batas getaran mesin, batas komponen, dan keputusan operasional saat pola aksial 2× ditemukan.</p>
<h4>Poin bahasan</h4><ul><li>Tidak ada satu amplitudo 2× yang berlaku sebagai ambang aman bagi semua mesin.</li><li>Kategori ISO ditentukan oleh jenis mesin, daya, fondasi, serta lokasi dan cara pengukuran yang relevan.</li><li>Kenaikan cepat atau perubahan kondisi dapat memerlukan respons lebih dini daripada evaluasi satu angka.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas aman adalah kriteria penerimaan yang ditetapkan untuk aplikasi tertentu dari standar, spesifikasi pabrikan, dan konteks risiko operasi; angka tersebut tidak sama dengan ambang diagnosis penyebab.</p>
<h4>Rumus &amp; prosedur</h4><p>Margin terhadap batas = L − V, dengan L nilai batas yang berlaku dan V hasil ukur dalam satuan serta basis amplitudo yang sama. Faktor pembanding S = L/V hanya sah bila V positif dan L memang sesuai kelas mesin.</p>
<h4>Contoh &amp; latihan</h4><p>Jika batas alarm proyek yang telah divalidasi ialah 4,5 mm/s RMS dan hasil aksial terukur 3,0 mm/s RMS, margin = 1,5 mm/s dan S = 1,50. Latihan: untuk V = 4,0 mm/s dengan L tetap, berapa margin? (kunci: 0,5 mm/s).</p>
<h4>Batas Cakupan</h4><p>Contoh angka tersebut bukan ambang universal ISO. Jangan menyatakan mesin aman hanya karena berada di bawah suatu batas; periksa batas kopling, bantalan, tren, temperatur, dan konsekuensi gangguan.</p>
<h4>Keterkaitan</h4><p>Gunakan penilaian tingkat getaran sesuai ruang lingkup ISO 20816-3 dan rekomendasi pabrikan. Keputusan penghentian, alarm, atau inspeksi mengikuti prosedur lokasi yang berwenang.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; dokumentasi operasi dan batas penerimaan pabrikan mesin.</p>
</details>
<details>
<summary><h3>E. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan petunjuk getaran dengan konsekuensi mekanis yang mungkin timbul tanpa menganggap spektrum sebagai analisis kegagalan lengkap.</p>
<h4>Poin bahasan</h4><ul><li>Gaya reaksi pada poros yang tidak segaris dapat meningkatkan beban pada bantalan dan kopling.</li><li>Pola 2× yang meningkat dapat menyertai kontak, kelonggaran, atau perubahan kekakuan; pemeriksaan fisik tetap diperlukan.</li><li>Tindakan pencegahan diarahkan pada verifikasi kondisi dan batas komponen, bukan sekadar menurunkan angka spektrum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah bentuk hilangnya fungsi komponen. Pada sambungan poros, misalignment yang tidak terkoreksi dapat berkontribusi pada keausan kopling, beban bantalan berlebih, pemanasan, atau kerusakan seal.</p>
<h4>Rumus &amp; prosedur</h4><p>Daya disipasi sederhana pada elemen dengan torsi T dan kecepatan sudut relatif ω_rel dapat ditulis P = Tω_rel. Rumus ini menunjukkan hubungan umum energi dan gerak relatif, bukan prediksi umur kopling akibat misalignment.</p>
<h4>Contoh &amp; latihan</h4><p>Poros berputar 1.800 rpm memiliki f₂ = 60 Hz. Puncak aksial pada 60 Hz disertai kenaikan temperatur rumah bantalan dari 58 °C menjadi 67 °C. Kombinasi tersebut membenarkan pemeriksaan segera, tetapi tidak menentukan komponen penyebab tanpa inspeksi. Latihan: berapa perubahan temperatur? (kunci: 9 °C).</p>
<h4>Batas Cakupan</h4><p>Diagnosis getaran tidak mengukur langsung tegangan poros, keausan internal, atau sisa umur. Kebocoran, pelumasan, beban proses, dan kondisi fondasi dapat menghasilkan gejala yang bertumpang tindih.</p>
<h4>Keterkaitan</h4><p>Catat temuan inspeksi dan ukur keselarasan dengan metode yang sesuai. Analisis akar penyebab, FMEA, serta rekayasa ulang berada di luar cakupan bab ini.</p>
<p><strong>Sumber:</strong> Piotrowski, Shaft Alignment Handbook; SKF Handbook; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>F. Pola Ketidaksejajaran (Misalignment) pada Komponen Dua Kali RPM Aksial: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai data katalog untuk memeriksa kesesuaian kopling pengganti terhadap kondisi operasi dan toleransi gerak yang dinyatakan pabrikan.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan torsi nominal dan puncak, rpm maksimum, diameter poros, serta lingkungan kerja.</li><li>Periksa kapasitas misalignment sudut, paralel, dan aksial menurut definisi katalog.</li><li>Pastikan faktor layanan berasal dari aplikasi yang dinilai, bukan dipilih untuk menutupi ketidakpastian diagnosis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas misalignment katalog adalah batas gerak relatif yang diizinkan untuk tipe dan ukuran kopling tertentu, biasanya bergantung pada kecepatan, torsi, serta kombinasi arah pergeseran.</p>
<h4>Rumus &amp; prosedur</h4><p>T = 9550P/n, dengan T dalam N·m, P dalam kW, dan n dalam rpm. Nilai ini menghitung torsi dari daya dan kecepatan; pemilihan akhir juga harus mengikuti faktor layanan dan batas pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>Motor 7,5 kW pada 1.500 rpm menghasilkan T = 9550 × 7,5/1.500 = 47,75 N·m. Jika katalog mensyaratkan faktor layanan 1,5 untuk aplikasi tersebut, torsi pemilihan menjadi 71,63 N·m. Latihan: berapa torsi untuk 5,5 kW pada 1.800 rpm? (kunci: 29,18 N·m).</p>
<h4>Batas Cakupan</h4><p>Data katalog tidak membuktikan bahwa kopling lama adalah sumber getaran. Jangan menjumlahkan kapasitas tiap arah tanpa izin pabrikan; kombinasi gerak dapat menurunkan kemampuan yang diizinkan.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil pengukuran keselarasan aktual, dimensi poros, dan kondisi operasi saat membandingkan alternatif. Perubahan konfigurasi harus ditinjau pihak berwenang dan tidak menggantikan diagnosis lapangan.</p>
<p><strong>Sumber:</strong> Katalog teknis pabrikan kopling; ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menafsirkan kelonggaran mekanis melalui harmonik, kenaikan derau spektrum, dan perubahan tren, bukan melalui satu angka yang berlaku bagi semua mesin. Angka getaran harus dibaca bersama jenis mesin, kondisi operasi, lokasi ukur, serta batas diagnosis lapangan.</p>
<details>
<summary><h3>A. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara menilai indikasi kelonggaran tanpa mengubah ambang getaran menjadi batas desain universal.</p>
<h4>Poin bahasan</h4><ul><li>Kelonggaran dapat menghasilkan harmonik putaran, subharmonik, dan derau lebar akibat kontak atau gerak relatif.</li><li>Bandingkan nilai dan pola pada titik ukur yang sama, dengan kondisi beban serta kecepatan sebanding.</li><li>Gunakan kriteria evaluasi mesin yang sesuai; ISO 20816-3:2022 memberi panduan evaluasi getaran mesin tertentu, bukan ambang khusus untuk mendiagnosis kelonggaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kelonggaran mekanis adalah gerak relatif yang tidak semestinya pada sambungan, dudukan, atau bagian mesin; indikasi getarannya merupakan petunjuk, bukan bukti tunggal lokasi kerusakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Harmonik putaran: f_n = n f_r, dengan n bilangan bulat dan f_r = RPM/60. Faktor keamanan struktural bukan faktor pengali baku untuk batas diagnosis getaran.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 1.500 RPM, f_r = 1.500/60 = 25 Hz; puncak 25, 50, dan 75 Hz sesuai urutan 1x, 2x, dan 3x. Kenaikan tren dari 2,0 menjadi 3,0 mm/s RMS perlu ditinjau terhadap kelas mesin dan kondisi ukur, bukan langsung dinyatakan melewati batas aman. Latihan: berapa frekuensi 4x? (kunci: 100 Hz).</p>
<h4>Batas Cakupan</h4><p>Jangan menetapkan batas lulus/gagal dari jumlah harmonik saja; perubahan dudukan, beban, dan sensor dapat mengubah hasil.</p>
<h4>Keterkaitan</h4><p>Gunakan spektrum dan tren sebagai penyaring diagnosis sebelum pemeriksaan fisik terarah.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Mobius Institute, materi analisis getaran.</p>
</details>
<details>
<summary><h3>B. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali akibat operasional yang dapat menyertai sambungan atau tumpuan longgar.</p>
<h4>Poin bahasan</h4><ul><li>Kontak berulang dapat mengikis permukaan dudukan dan memperbesar celah.</li><li>Gerak relatif berpotensi melonggarkan pengikat lain atau merusak keselarasan poros.</li><li>Pola getaran yang memburuk memerlukan pemeriksaan kondisi mesin; spektrum tidak menetapkan akar penyebab secara tunggal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah bentuk kehilangan fungsi yang teramati, misalnya pergeseran rumah bantalan, keausan bidang kontak, atau perubahan posisi komponen terpasang.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi harmonik ke-n: f_n = nN/60, dengan N dalam RPM. Rumus ini memetakan kelipatan kecepatan putar, bukan laju kerusakan material.</p>
<h4>Contoh &amp; latihan</h4><p>Motor 1.470 RPM memiliki f_r = 24,5 Hz. Puncak pada 24,5; 49,0; dan 98,0 Hz masing-masing setara 1x, 2x, dan 4x. Bila muncul pula derau lantai spektrum yang meningkat, catat sebagai kombinasi petunjuk, lalu periksa pengikat dan tapak saat mesin dihentikan aman. Latihan: berapa 3x pada putaran tersebut? (kunci: 73,5 Hz).</p>
<h4>Batas Cakupan</h4><p>Jangan menyimpulkan baut tertentu gagal hanya dari puncak 1x atau harmonik; unbalance dan gangguan lain dapat memberi komponen serupa.</p>
<h4>Keterkaitan</h4><p>Pencatatan mode yang mungkin terjadi membantu menentukan titik pemeriksaan, bukan menyusun FMEA atau analisis kegagalan.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>C. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai informasi katalog untuk memeriksa kecocokan identifikasi komponen dalam diagnosis lapangan.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan nomor komponen, ukuran, tipe, dan batas operasi dengan pelat nama atau dokumen mesin.</li><li>Periksa apakah katalog menyebut toleransi pemasangan, pelumasan, atau kondisi penopang yang relevan.</li><li>Katalog membantu verifikasi komponen, tetapi tidak menggantikan pengukuran getaran atau pemeriksaan fisik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan komponen dari katalog dalam konteks bab ini berarti mengidentifikasi komponen terpasang dan menilai kesesuaian data rujukannya, bukan merancang ulang rakitan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kecepatan putar dalam hertz: f_r = N/60. Kelipatan harmonik n berada pada f_n = n f_r.</p>
<h4>Contoh &amp; latihan</h4><p>Kipas berpelat 1.800 RPM memiliki f_r = 30 Hz. Jika katalog motor mengonfirmasi kecepatan nominal itu, puncak 60 Hz berada pada 2x putaran; hal tersebut belum membuktikan kelonggaran. Latihan: tentukan 5x untuk motor yang sama. (kunci: 150 Hz). Catat pula nomor rumah bantalan dan konfigurasi dudukan sebelum membandingkan data inspeksi.</p>
<h4>Batas Cakupan</h4><p>Jangan menebak kelas bantalan atau kelonggaran pasang dari tampilan luar; katalog yang versinya berbeda dapat memuat spesifikasi berlainan.</p>
<h4>Keterkaitan</h4><p>Identitas katalog memberi konteks untuk membaca tren antarinspeksi dan menghindari salah tafsir perbedaan konfigurasi.</p>
<p><strong>Sumber:</strong> Dokumentasi katalog pabrikan mesin dan bantalan; SKF Handbook; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>D. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvalidasi penandaan puncak harmonik dengan hitungan sederhana sebelum menarik kesimpulan.</p>
<h4>Poin bahasan</h4><ul><li>Ubah RPM menjadi frekuensi putar terlebih dahulu.</li><li>Hitung kelipatan bilangan bulat dan cocokkan dengan resolusi spektrum.</li><li>Periksa apakah puncak bergeser mengikuti perubahan kecepatan; puncak tetap dapat berasal dari sumber lain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah penghitungan independen untuk menguji apakah frekuensi terukur konsisten dengan kecepatan mesin.</p>
<h4>Rumus &amp; prosedur</h4><p>f_r = N/60; f_n = n f_r. Selisih relatif terhadap prediksi dapat ditulis δ = |f_ukur − f_n|/f_n × 100%.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 2.940 RPM, f_r = 49 Hz. Puncak terukur 147,5 Hz dibanding prediksi 3x = 147 Hz memberi δ = 0,5/147 × 100% ≈ 0,34%. Selisih kecil ini konsisten dengan 3x, dengan mempertimbangkan ketelitian tachometer dan resolusi analisis. Latihan: prediksi 2x pada 2.940 RPM. (kunci: 98 Hz).</p>
<h4>Batas Cakupan</h4><p>Kecocokan frekuensi tidak membuktikan sumber kelonggaran; modulasi, frekuensi listrik, atau sumber berdekatan perlu dipertimbangkan.</p>
<h4>Keterkaitan</h4><p>Bandingkan hasil hitung dengan spektrum, arah ukur, dan tren kecepatan aktual.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Rao, Mechanical Vibrations.</p>
</details>
<details>
<summary><h3>E. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kekeliruan pengukuran dan penafsiran saat pemeriksaan rutin di lapangan.</p>
<h4>Poin bahasan</h4><ul><li>Mengukur pada lokasi atau arah berbeda lalu membandingkan angka seolah kondisinya sama.</li><li>Menganggap setiap harmonik tinggi sebagai bukti pasti sambungan longgar.</li><li>Mengabaikan perubahan beban, RPM, pemasangan sensor, atau kondisi permukaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah tindakan ukur atau interpretasi yang membuat data tidak mewakili keadaan mesin yang hendak dibandingkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kecepatan efektif RMS untuk sinyal sinus: v_RMS = v_puncak/√2. Relasi ini tidak boleh diterapkan langsung pada sinyal impuls kompleks tanpa mempertimbangkan bentuk gelombangnya.</p>
<h4>Contoh &amp; latihan</h4><p>Jika sinyal sinus memiliki kecepatan puncak 2,8 mm/s, nilai RMS-nya 2,8/√2 ≈ 1,98 mm/s. Jangan membandingkan angka puncak ini dengan batas yang dinyatakan RMS. Latihan: berapa nilai RMS untuk puncak 1,4 mm/s? (kunci: sekitar 0,99 mm/s). Tandai satuan, arah, titik, dan keadaan operasi pada setiap rekaman.</p>
<h4>Batas Cakupan</h4><p>Nilai agregat tidak menunjukkan sumber frekuensi; inspeksi visual saat mesin berputar tidak boleh dilakukan dengan cara yang membahayakan personel.</p>
<h4>Keterkaitan</h4><p>Prosedur pencatatan konsisten meningkatkan mutu diagnosis, tetapi tidak menggantikan program pemeliharaan prediktif.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Wowk, Machinery Vibration.</p>
</details>
<details>
<summary><h3>F. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan keputusan diagnostik yang dapat dipertanggungjawabkan tanpa mengarahkan perubahan desain komponen.</p>
<h4>Poin bahasan</h4><ul><li>Pisahkan hasil pengukuran, interpretasi pola, dan tindakan pemeriksaan dalam catatan.</li><li>Tentukan apakah bukti cukup untuk inspeksi saat berhenti terencana atau perlu eskalasi segera menurut prosedur lokasi.</li><li>Nyatakan ketidakpastian serta kemungkinan penyebab alternatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan akhir pada bab ini adalah keputusan diagnosis dan tindak lanjut pemeriksaan, bukan persetujuan desain ulang atau penetapan akar kegagalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan relatif tren: Δx% = (x_akhir − x_awal)/x_awal × 100%, hanya bermakna bila metode dan keadaan ukur sebanding.</p>
<h4>Contoh &amp; latihan</h4><p>Tren pada titik yang sama naik dari 1,6 menjadi 2,0 mm/s RMS: Δx = (2,0 − 1,6)/1,6 × 100% = 25%. Jika harmonik bertambah dan derau melebar, keputusan yang wajar ialah memverifikasi pengikat serta dudukan ketika mesin aman dihentikan, bukan langsung mengubah komponen. Latihan: berapa kenaikan dari 2,0 ke 2,5 mm/s? (kunci: 25%).</p>
<h4>Batas Cakupan</h4><p>Persentase tren bukan kriteria penerimaan universal dan sensitif terhadap perubahan kondisi operasi maupun instrumen.</p>
<h4>Keterkaitan</h4><p>Rangkuman ini menghubungkan pola spektrum dengan pemeriksaan konfirmasi di bengkel.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 20816-3:2022; Mobius Institute.</p>
</details>
<details>
<summary><h3>G. Kelonggaran Mekanis (Mechanical Loosening) dan Harmonik Majemuknya: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan penulisan parameter agar hasil analisis dapat ditafsirkan oleh teknisi lain.</p>
<h4>Poin bahasan</h4><ul><li>Tuliskan RPM sebagai putaran per menit dan Hz sebagai siklus per detik.</li><li>Bedakan amplitudo RMS, puncak, dan puncak-ke-puncak secara eksplisit.</li><li>Cantumkan arah radial atau aksial serta lokasi sensor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi adalah lambang beserta satuan yang dipakai untuk menyatakan kecepatan putar, frekuensi, orde, dan amplitudo getaran.</p>
<h4>Rumus &amp; prosedur</h4><p>N: kecepatan putar (RPM); f_r = N/60: frekuensi putar (Hz); n: orde tanpa satuan; f_n = n f_r (Hz); v: kecepatan getaran (mm/s).</p>
<h4>Contoh &amp; latihan</h4><p>Pada N = 1.200 RPM, f_r = 1.200/60 = 20 Hz. Orde n = 6 menghasilkan f_6 = 6 × 20 = 120 Hz. Pelaporan “120 Hz, 0,8 mm/s RMS, radial horizontal” lebih jelas daripada menulis amplitudo tanpa jenis dan arah. Latihan: berapa orde untuk 80 Hz pada putaran itu? (kunci: 4x).</p>
<h4>Batas Cakupan</h4><p>Satuan amplitudo dan jenis deteksi harus dipastikan sebelum membandingkan hasil dari perangkat berbeda.</p>
<h4>Keterkaitan</h4><p>Notasi yang konsisten mendukung pembacaan tren dan pembandingan spektrum antarwaktu.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 20816-3:2022; Rao, Mechanical Vibrations.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan frekuensi karakteristik bantalan gelinding sebagai petunjuk diagnosis, bukan bukti tunggal kerusakan. Nilai hitung perlu dibandingkan dengan kondisi operasi, spektrum, tren, dan pemeriksaan lapangan.</p>
<details>
<summary><h3>A. Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kewajaran frekuensi karakteristik hasil perangkat lunak dengan hitungan mandiri dan data putaran.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan kecepatan poros dinyatakan dalam Hz sebelum memasukkan nilai ke persamaan.</li><li>Bandingkan hasil kalkulasi dengan faktor frekuensi katalog; selisih kecil dapat berasal dari pembulatan.</li><li>Periksa puncak, harmonik, dan pita samping tanpa menganggap satu puncak sebagai konfirmasi kerusakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang ialah penghitungan ulang frekuensi lintasan elemen gelinding berdasarkan geometri bantalan dan putaran poros, lalu membandingkannya dengan nilai referensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk jumlah elemen gelinding n, diameter elemen d, diameter pitch D, sudut kontak θ, dan frekuensi putar poros fr: BPFO = (n/2)fr[1−(d/D)cosθ]; BPFI = (n/2)fr[1+(d/D)cosθ]; BSF = (D/2d)fr[1−(d/D cosθ)^2]; FTF = (fr/2)[1−(d/D)cosθ].</p>
<h4>Contoh &amp; latihan</h4><p>Pada SKF 6205, 1800 RPM = 30 Hz. Faktor katalog yang diberikan menghasilkan BPFO 107,2 Hz, BPFI 162,8 Hz, BSF 69,7 Hz, dan FTF 11,9 Hz. Contoh pemeriksaan BPFO: 107,2/30 = 3,573 kali putaran. Latihan: berapa rasio BPFI terhadap putaran? (kunci: 162,8/30 = 5,427).</p>
<h4>Batas Cakupan</h4><p>Nilai ini bergantung pada geometri internal, sudut kontak, beban, dan kemungkinan selip; angka katalog bukan pengganti data bantalan aktual.</p>
<h4>Keterkaitan</h4><p>Setelah kecocokan hitungan diperiksa, gunakan pola spektrum dan tren untuk menilai konsistensi indikasi, bukan untuk menetapkan mekanisme kerusakan secara tunggal.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Rolling Bearings Catalogue; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>B. Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan pengukuran dan interpretasi yang dapat menghasilkan diagnosis bantalan yang menyesatkan.</p>
<h4>Poin bahasan</h4><ul><li>RPM yang keliru langsung menggeser perkiraan frekuensi karakteristik.</li><li>Resolusi spektrum tidak memadai dapat mencampur puncak berdekatan atau menyamarkan modulasi.</li><li>Posisi sensor, arah ukur, dan pemilihan rentang frekuensi memengaruhi keterlihatan sinyal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan ialah penyimpangan prosedur pengukuran atau penafsiran yang membuat komponen spektrum dikaitkan dengan sumber yang belum terverifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi putaran: fr = RPM/60. Selisih relatif frekuensi: δ = |fukur−fhitung|/fhitung × 100%. Nilai δ hanya pemeriksaan kecocokan, bukan ambang universal untuk menyatakan kerusakan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada SKF 6312 dan 1800 RPM, masukan 30 Hz memberi BPFO katalog 91,9 Hz. Jika operator keliru memasukkan 1800 sebagai Hz, hasil proporsionalnya menjadi 5514 Hz, jelas tidak sebanding. Latihan: sensor menunjukkan 92,5 Hz; berapa selisih relatif terhadap 91,9 Hz? (kunci: sekitar 0,65%).</p>
<h4>Batas Cakupan</h4><p>Kecocokan frekuensi dapat terjadi secara kebetulan, dan harmonik dari sumber lain dapat berimpit. Kebisingan, beban berubah, serta pemasangan sensor yang longgar juga mengubah tampilan spektrum.</p>
<h4>Keterkaitan</h4><p>Sebelum menyimpulkan, ulangi pengukuran pada titik dan arah yang terdokumentasi, pastikan putaran aktual, lalu tinjau spektrum beresolusi memadai dan riwayat tren.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Mobius Institute, materi pelatihan analisis getaran.</p>
</details>
<details>
<summary><h3>C. Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pilihan penyajian diagnosis tingkat pengantar yang tetap berguna tanpa melampaui batas bukti pengukuran.</p>
<h4>Poin bahasan</h4><ul><li>Pisahkan frekuensi teoritis, pengamatan spektrum, dan keputusan teknis dalam catatan diagnosis.</li><li>Gunakan empat frekuensi karakteristik sebagai petunjuk pencarian, bukan label otomatis untuk komponen rusak.</li><li>Sertakan kondisi operasi saat pengukuran agar pembandingan antarwaktu bermakna.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir dalam bab ini adalah pilihan metode penyampaian diagnosis: menampilkan rumus geometri, contoh katalog, serta keterbatasan interpretasi secara berdampingan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kecepatan sudut poros tidak diperlukan untuk membaca spektrum dalam Hz, tetapi konversinya ialah ω = 2πfr rad/s. Harmonik ke-k suatu frekuensi f memiliki posisi fk = kf, dengan k bilangan bulat positif.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk SKF 6205 pada 30 Hz, nilai BPFI 162,8 Hz memiliki harmonik kedua 325,6 Hz secara aritmetika. Kemunculan puncak pada kedua posisi memperkuat kecocokan pola, tetapi belum membuktikan kerusakan lintasan dalam. Latihan: berapa harmonik ketiga BPFO 107,2 Hz? (kunci: 321,6 Hz).</p>
<h4>Batas Cakupan</h4><p>Bab tidak menetapkan ambang penerimaan universal, umur sisa, tindakan penggantian, ataupun diagnosis berbasis satu spektrum. Penilaian memerlukan kompetensi, konteks mesin, dan pemeriksaan pendukung.</p>
<h4>Keterkaitan</h4><p>Pendekatan ini mempertahankan fokus buku pada pembacaan pola getaran; penyusunan program pemeliharaan, FMEA, dan desain ulang berada di luar cakupan.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Rao, Mechanical Vibrations.</p>
</details>
<details>
<summary><h3>D. Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan penulisan lambang dan satuan agar hasil hitung maupun laporan spektrum mudah ditafsirkan.</p>
<h4>Poin bahasan</h4><ul><li>Tuliskan frekuensi dalam Hz dan putaran dalam RPM atau putaran per detik secara eksplisit.</li><li>Bedakan diameter elemen gelinding dari diameter pitch; keduanya bukan ukuran yang dapat dipertukarkan.</li><li>Cantumkan sudut kontak serta jumlah elemen bila geometri bantalan diketahui.</li></ul>
<h4>Definisi &amp; notasi</h4><p>BPFO adalah frekuensi lintasan elemen gelinding melewati lintasan luar; BPFI merujuk lintasan dalam; BSF berkaitan dengan putaran elemen gelinding; FTF menunjukkan frekuensi kereta atau sangkar.</p>
<h4>Rumus &amp; prosedur</h4><p>Notasi: n = jumlah elemen gelinding, d = diameter elemen, D = diameter pitch, θ = sudut kontak, fr = frekuensi putar poros. Satuan d dan D harus sama, θ dimasukkan dalam satuan yang sesuai fungsi kosinus, sedangkan keluaran frekuensi mengikuti satuan fr.</p>
<h4>Contoh &amp; latihan</h4><p>SKF 6312 pada 1800 RPM memiliki fr = 1800/60 = 30 Hz. Nilai referensi yang diberikan ialah BPFO 91,9 Hz, BPFI 148,1 Hz, BSF 60,6 Hz, dan FTF 11,5 Hz. Latihan: ubah FTF 11,5 Hz menjadi siklus per menit. (kunci: 690 siklus/menit).</p>
<h4>Batas Cakupan</h4><p>Sebutan frekuensi karakteristik merujuk nilai kinematik perkiraan; geometri internal tiap seri atau varian dapat berbeda. Jangan menganggap nomor tipe saja selalu cukup untuk memastikan parameter geometri.</p>
<h4>Keterkaitan</h4><p>Gunakan notasi konsisten pada label sumbu, tabel hasil, serta catatan kecepatan agar perbandingan dengan nilai katalog tidak rancu.</p>
<p><strong>Sumber:</strong> SKF Rolling Bearings Catalogue; ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>E. Kerusakan Bantalan Gelinding: Frekuensi BPFO, BPFI, BSF, dan FTF Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan persamaan yang dipakai untuk memperkirakan frekuensi bantalan serta syarat interpretasi praktisnya.</p>
<h4>Poin bahasan</h4><ul><li>Mulai dari putaran poros terukur, bukan semata-mata kecepatan nominal pada pelat nama motor.</li><li>Masukkan geometri dan sudut kontak sesuai data bantalan, jika tersedia.</li><li>Perlakukan prediksi sebagai lokasi pencarian puncak yang dapat bergeser akibat kondisi operasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah model kinematik ideal untuk memperkirakan frekuensi lintasan dan putaran elemen bantalan dari gerak relatif komponennya.</p>
<h4>Rumus &amp; prosedur</h4><p>BPFO = (n/2)fr(1−(d/D)cosθ); BPFI = (n/2)fr(1+(d/D)cosθ); BSF = (D/2d)fr[1−(d/D cosθ)^2]; FTF = (fr/2)(1−(d/D)cosθ). Semua keluaran berupa Hz bila fr dinyatakan dalam Hz.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk SKF 6205 pada 30 Hz, acuan yang diberikan menempatkan FTF pada 11,9 Hz dan BSF pada 69,7 Hz. Rasio BSF/FTF = 69,7/11,9 ≈ 5,86. Latihan: berapa selisih kedua frekuensi tersebut? (kunci: 57,8 Hz).</p>
<h4>Batas Cakupan</h4><p>Model mengandaikan geometri tetap dan gerak ideal; selip, variasi beban, perubahan kecepatan, serta ketidakpastian dimensi dapat menggeser puncak. Rumus tidak memprediksi tingkat keparahan cacat.</p>
<h4>Keterkaitan</h4><p>Cocokkan rentang perkiraan dengan spektrum dan tren, kemudian nilai pengulangan serta kondisi ukur sebelum menghubungkan pola dengan bantalan.</p>
<p><strong>Sumber:</strong> SKF Rolling Bearings Catalogue; Rao, Mechanical Vibrations; ISO 13373-3:2015.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan frekuensi jalinan roda gigi dan pita samping sebagai petunjuk diagnosis, bukan sebagai pengganti pemeriksaan mekanis. Nilai spektrum harus ditafsirkan bersama putaran, konfigurasi transmisi, tren, dan batas ukur yang berlaku pada mesin terkait.</p>
<details>
<summary><h3>A. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali besaran yang diperlukan untuk menamai posisi puncak jalinan dan modulasi pada spektrum getaran.</p>
<h4>Poin bahasan</h4><ul><li>f_r menyatakan frekuensi putar poros dalam Hz; n adalah putaran dalam rpm.</li><li>z menyatakan jumlah gigi, sedangkan f_gm menandai frekuensi jalinan gigi.</li><li>Pita samping berada di sekitar f_gm atau kelipatannya, dengan jarak yang dapat berkaitan dengan putaran poros.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gear mesh frequency (GMF) ialah laju pasangan gigi melewati titik kontak, dinyatakan dalam siklus per detik. Amplitudo spektrum dapat dilaporkan sebagai percepatan, kecepatan, atau perpindahan; satuannya masing-masing m/s², mm/s, atau µm, sehingga tidak boleh dibandingkan tanpa memperhatikan besaran dan rentang frekuensi ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>f_r = n/60; f_gm = z f_r. Untuk dua roda gigi yang saling berkait, z₁f₁ = z₂f₂ = f_gm. Pita samping orde pertama dapat ditulis f_gm ± f_m, dengan f_m frekuensi modulasi yang harus diidentifikasi dari konfigurasi mesin.</p>
<h4>Contoh &amp; latihan</h4><p>Roda bergigi 24 gigi pada poros 1.800 rpm memiliki f_r = 1.800/60 = 30 Hz dan f_gm = 24 × 30 = 720 Hz. Jika puncak samping berjarak 30 Hz, jarak itu konsisten dengan modulasi pada putaran poros tersebut, tetapi bukan bukti tunggal kerusakan. Latihan: berapa GMF roda 36 gigi pada 1.500 rpm? (kunci: 900 Hz).</p>
<h4>Batas Cakupan</h4><p>Resolusi, kebocoran spektral, variasi putaran, dan pemilihan satuan amplitudo dapat mengaburkan atau mengubah tampilan puncak.</p>
<h4>Keterkaitan</h4><p>Notasi ini melengkapi pembacaan komponen 1× dan harmoniknya tanpa membahas mekanisme eksitasi atau rancangan roda gigi.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Mobius Institute, materi analisis spektrum.</p>
</details>
<details>
<summary><h3>B. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan hubungan kinematik untuk memeriksa apakah puncak spektrum sesuai dengan pasangan roda gigi yang diperiksa.</p>
<h4>Poin bahasan</h4><ul><li>GMF dihitung dari jumlah gigi dan laju putar roda terkait.</li><li>Pita samping menunjukkan modulasi amplitudo atau frekuensi, bukan identitas cacat yang pasti.</li><li>Kecepatan poros penggerak dan poros tergerak harus sesuai dengan rasio gigi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulasi adalah perubahan berulang pada amplitudo atau fase sinyal, yang dapat menghasilkan komponen di kedua sisi frekuensi pembawa. Pada transmisi roda gigi, jarak pita samping sering mengikuti frekuensi putar poros, tetapi sumbernya dapat berupa eksentrisitas, variasi beban, kelonggaran, atau gangguan lain.</p>
<h4>Rumus &amp; prosedur</h4><p>f_gm = z₁n₁/60 = z₂n₂/60. Jika modulasi terjadi pada f_m, komponen ideal muncul di f_gm ± kf_m, dengan k bilangan bulat positif. Hubungan tersebut mengasumsikan putaran relatif stabil dan frekuensi modulasi cukup terpisah untuk diuraikan oleh resolusi analisis.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan 24/48 gigi berputar dengan poros kecil pada 1.800 rpm. GMF = 24 × 1.800/60 = 720 Hz; poros besar berputar 900 rpm, sehingga pemeriksaan silang memberi 48 × 900/60 = 720 Hz. Pita samping berjarak 30 Hz dapat mengikuti poros kecil. Latihan: berapa jarak pita jika modulasi mengikuti poros besar? (kunci: 15 Hz).</p>
<h4>Batas Cakupan</h4><p>Persamaan tidak menentukan tingkat keparahan, lokasi cacat, atau umur sisa. Slip, perubahan beban, serta kecepatan yang berubah-ubah dapat menyebarkan energi dan menggeser puncak.</p>
<h4>Keterkaitan</h4><p>Perhitungan ini menjadi pemeriksaan awal sebelum menafsirkan bentuk spektrum atau membandingkan tren.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; SKF Handbook, bagian pemantauan kondisi.</p>
</details>
<details>
<summary><h3>C. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun pemeriksaan angka yang dapat diulang dari data nameplate, putaran aktual, dan spektrum terukur.</p>
<h4>Poin bahasan</h4><ul><li>Catat jumlah gigi dan kecepatan aktual pada setiap poros.</li><li>Hitung GMF dari kedua sisi pasangan untuk mengecek konsistensi rasio.</li><li>Ukur jarak pita samping terhadap puncak pembawa dan cocokkan dengan frekuensi poros.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah cara verifikasi kinematik, bukan algoritme otomatis untuk menetapkan jenis kerusakan. Data putaran aktual lebih berguna daripada nilai nominal ketika motor memakai pengendali kecepatan atau beban berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: ubah rpm menjadi Hz dengan n/60; kalikan frekuensi putar dengan jumlah gigi; hitung selisih |f_pita − f_gm|; bandingkan selisih itu dengan f_r tiap poros atau kelipatannya. Toleransi perbandingan mengikuti resolusi spektrum dan ketidakpastian takometer.</p>
<h4>Contoh &amp; latihan</h4><p>Pada roda 32 gigi yang berputar 1.500 rpm, f_r = 25 Hz dan GMF = 32 × 25 = 800 Hz. Puncak samping terukur pada 775 dan 825 Hz memberi jarak 25 Hz dari pembawa, sesuai satu kali putaran poros tersebut. Latihan: untuk roda 20 gigi pada 1.200 rpm, tentukan GMF. (kunci: 400 Hz).</p>
<h4>Batas Cakupan</h4><p>Jangan menganggap pasangan puncak simetris sebagai kepastian cacat gigi; frekuensi listrik, poros lain, atau resonansi dapat berimpit. Catat lokasi sensor dan kondisi beban agar pengukuran berulang sebanding.</p>
<h4>Keterkaitan</h4><p>Hasil hitung menyediakan label frekuensi bagi tahap pembacaan pola dan tren pada bagian berikutnya.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Scheffer & Girdhar, Practical Machinery Vibration Analysis and Predictive Maintenance.</p>
</details>
<details>
<summary><h3>D. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca tampilan spektrum dan tabel frekuensi secara kritis tanpa menganggap grafik contoh sebagai batas universal.</p>
<h4>Poin bahasan</h4><ul><li>Pada spektrum, tandai GMF, harmoniknya, serta jarak pita samping.</li><li>Pada grafik tren, bandingkan nilai dengan riwayat mesin pada kondisi operasi sepadan.</li><li>Gunakan tabel frekuensi sebagai daftar hipotesis yang perlu diverifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Spektrum memperlihatkan amplitudo terhadap frekuensi, sedangkan grafik tren memperlihatkan perubahan besaran terpilih terhadap waktu. Tabel frekuensi cacat membantu menghubungkan puncak terukur dengan putaran dan geometri yang diketahui; tabel tersebut tidak menetapkan diagnosis tanpa konteks pengukuran.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sumbu frekuensi dalam Hz, hitung GMF = z n/60. Jarak pita dapat dibaca sebagai Δf = |f_s − f_gm|, lalu dibandingkan dengan frekuensi putar poros. Pada grafik tren, gunakan besaran dan satuan yang sama pada setiap titik.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel mesin mencatat roda 40 gigi pada 900 rpm: f_r = 15 Hz dan GMF = 600 Hz. Spektrum yang menunjukkan puncak sekitar 600 Hz dengan pasangan pada 585 dan 615 Hz memiliki jarak 15 Hz. Tren amplitudo yang meningkat patut diperiksa, tetapi angka tersebut sendiri tidak menyatakan ambang gagal. Latihan: berapa GMF roda 30 gigi pada 1.200 rpm? (kunci: 600 Hz).</p>
<h4>Batas Cakupan</h4><p>ISO 20816-3:2022 memberikan panduan evaluasi getaran mesin tertentu, bukan ambang universal khusus GMF. Grafik contoh dari pabrikan juga dapat memakai sensor, pita frekuensi, dan skala berbeda.</p>
<h4>Keterkaitan</h4><p>Pembacaan visual ini mengarahkan pemeriksaan lanjutan, bukan penentuan batas aman secara terpisah.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>E. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara menilai indikasi GMF secara konservatif serta mengenali batas penafsiran ambang getaran.</p>
<h4>Poin bahasan</h4><ul><li>Tidak ada satu nilai amplitudo GMF yang aman untuk semua jenis transmisi.</li><li>Utamakan tren mesin sendiri, batas pabrikan, dan kondisi operasi yang sebanding.</li><li>Pertimbangkan ketidakpastian sensor, pemasangan, dan perubahan beban sebelum menyatakan kenaikan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas aman di sini berarti kriteria pemeriksaan yang disetujui untuk mesin tertentu, bukan angka umum yang dapat dipindahkan antarperalatan. Faktor keamanan dalam diagnosis ialah margin kehati-hatian terhadap ketidakpastian data dan risiko salah tafsir, bukan faktor desain kekuatan gigi.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika batas alarm lokal A_lim telah ditetapkan oleh pihak berwenang, margin relatif dapat dinyatakan M = A_lim/A_meas, untuk A_meas > 0. Nilai M tidak menggantikan aturan pabrikan atau standar; penilaian tren juga memerlukan pembandingan A_meas pada kondisi ukur serupa.</p>
<h4>Contoh &amp; latihan</h4><p>Pada gearbox dengan batas internal tervalidasi 4,0 mm/s untuk titik dan rentang ukur tertentu, pembacaan 2,8 mm/s menghasilkan M = 4,0/2,8 = 1,43. Ini hanya margin terhadap batas internal tersebut, bukan bukti bahwa GMF aman. Latihan: jika pembacaan 3,2 mm/s, berapa M? (kunci: 1,25).</p>
<h4>Batas Cakupan</h4><p>ISO 20816-3:2022 tidak menetapkan ambang universal pita samping roda gigi. Jika batas lokal belum tervalidasi, eskalasi untuk evaluasi teknis lebih tepat daripada membuat ambang sendiri.</p>
<h4>Keterkaitan</h4><p>Kriteria ini membantu memisahkan indikasi spektrum dari keputusan operasional dan tindakan perawatan.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; pedoman pabrikan mesin terkait.</p>
</details>
<details>
<summary><h3>F. Cacat Jalinan Roda Gigi (Gear Mesh Fault) dan Pita Sampingnya: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan pola jalinan dengan mode kerusakan yang perlu diperiksa, tanpa mengklaim diagnosis hanya dari getaran.</p>
<h4>Poin bahasan</h4><ul><li>Puncak GMF yang menguat dapat menyertai gangguan kontak gigi atau perubahan beban transmisi.</li><li>Pita samping rapat di sekitar GMF dapat menandakan modulasi berulang yang sumbernya perlu dilokalisasi.</li><li>Harmonik dan pelebaran spektrum dapat menyertai benturan atau kelonggaran, tetapi tidak bersifat spesifik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal dalam konteks bab ini adalah bentuk gangguan fungsi roda gigi atau transmisi yang dapat menghasilkan pola getaran tertentu. Getaran memberi petunjuk kondisi dinamis; verifikasi fisik memerlukan pemeriksaan yang sesuai, misalnya inspeksi pelumasan, pola kontak, dan kondisi gigi oleh personel kompeten.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi kontak dasar tetap dihitung sebagai f_gm = z n/60. Komponen di sekitar kf_gm dapat diperiksa bersama pita samping f_gm ± f_m; kecocokan frekuensi membantu menyusun hipotesis, tetapi tidak membuktikan retak, aus, atau pitting secara tunggal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada roda 25 gigi dengan kecepatan 1.440 rpm, GMF = 25 × 24 = 600 Hz. Pita samping berjarak 24 Hz konsisten dengan laju poros itu; pemeriksaan lanjutan dapat menilai pelumasan dan pola kontak sebelum menyimpulkan mode gagal. Latihan: berapa GMF roda 40 gigi pada 750 rpm? (kunci: 500 Hz).</p>
<h4>Batas Cakupan</h4><p>Diagnosis getaran lapangan dibatasi akses sensor, perubahan beban, resonansi struktur, dan kemungkinan beberapa sumber pada frekuensi berdekatan. Bab ini tidak mencakup FMEA, analisis kegagalan terperinci, atau desain ulang komponen.</p>
<h4>Keterkaitan</h4><p>Pola ini melengkapi diagnosis unbalance, misalignment, kelonggaran, dan bantalan gelinding dalam lingkup buku.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas resonansi sebagai faktor yang dapat memperbesar komponen getaran mesin, bukan sebagai panduan merancang ulang struktur. Pembaca menggunakan tabel, grafik, pemeriksaan lapangan, dan hitungan sederhana untuk menilai bukti serta batas kesimpulan diagnosis.</p>
<details>
<summary><h3>A. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca indikasi penguatan resonansi pada spektrum dan grafik respons tanpa menyamakan amplitudo tinggi dengan satu jenis kerusakan tertentu.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan frekuensi dominan dalam hertz dan cocokkan dengan putaran poros; komponen 1× RPM pada 1.800 RPM berada di 30 Hz.</li><li>Bandingkan amplitudo pada beberapa titik ukur dan arah radial maupun aksial; puncak lokal yang besar dapat menandakan respons struktur setempat.</li><li>Periksa tren amplitudo serta perubahan fase atau respons saat kondisi operasi berubah, jika data tersebut tersedia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Resonansi struktur terjadi ketika frekuensi eksitasi berada dekat frekuensi alami sehingga respons getaran dapat meningkat. Dalam diagnosis, istilah ini menyatakan dugaan penguatan, bukan bukti tunggal penyebab eksitasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio frekuensi r = f/f_n, dengan f sebagai frekuensi eksitasi dan f_n sebagai frekuensi alami. Kedekatan r terhadap 1 merupakan petunjuk, bukan kriteria aman universal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 1.800 RPM, f = 1.800/60 = 30 Hz. Spektrum menunjukkan 30 Hz sebesar 7,2 mm/s pada rumah bantalan dan 2,4 mm/s pada dudukan mesin. Perbedaan itu mengarahkan pemeriksaan ke respons struktur setempat, tetapi belum membuktikan resonansi. Latihan: berapa frekuensi 1× pada 1.500 RPM? (kunci: 25 Hz).</p>
<h4>Batas Cakupan</h4><p>Grafik amplitudo saja tidak menetapkan frekuensi alami atau membedakan resonansi dari perubahan gaya eksitasi. Nilai keparahan getaran harus dinilai sesuai kelas mesin dan kondisi pengukuran.</p>
<h4>Keterkaitan</h4><p>Gunakan pembacaan ini bersama pola unbalance, misalignment, kelonggaran, bantalan, atau gear mesh yang dibahas dalam bab lain; mekanisme eksitasi dan kurva resonansi mendalam berada di Buku 27.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022 untuk evaluasi getaran mesin; ISO 13373-3:2015 untuk interpretasi dan diagnosis; Rao, Mechanical Vibrations.</p>
</details>
<details>
<summary><h3>B. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan batas evaluasi getaran operasi dari batas desain struktur, serta menyatakan ketidakpastian sebelum menarik kesimpulan keselamatan.</p>
<h4>Poin bahasan</h4><ul><li>Pilih kriteria evaluasi yang sesuai dengan jenis, daya, pemasangan, dan kondisi operasi mesin; jangan menerapkan satu ambang universal.</li><li>Catat titik ukur, arah, besaran yang dilaporkan, rentang frekuensi, serta keadaan beban dan putaran.</li><li>Perlakukan ketidakpastian sensor, variasi beban, dan perubahan temperatur sebagai faktor yang dapat menggeser hasil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas evaluasi adalah nilai acuan untuk menilai kondisi getaran dalam ruang lingkup standar yang dipilih. Faktor keamanan desain membandingkan kapasitas terhadap tuntutan, tetapi tidak dapat disimpulkan hanya dari pembacaan mm/s.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk evaluasi kapasitas struktural secara umum, faktor keamanan n = kapasitas/tuntutan. Rumus ini tidak menetapkan batas getaran; batas harus berasal dari dasar desain atau standar yang relevan.</p>
<h4>Contoh &amp; latihan</h4><p>Mesin beroperasi pada 1.800 RPM dengan getaran keseluruhan 4,5 mm/s RMS. Angka tersebut tidak cukup untuk menyebut struktur aman tanpa mengetahui klasifikasi mesin, lokasi ukur, dan ketentuan evaluasi yang berlaku. Latihan: jika kapasitas 12 kN dan tuntutan 4 kN, berapa n? (kunci: 3).</p>
<h4>Batas Cakupan</h4><p>ISO 20816-3:2022 menyediakan pedoman evaluasi untuk kelompok mesin dalam cakupannya, bukan faktor keamanan struktur universal atau izin operasi otomatis. Keputusan keselamatan memerlukan penilaian rekayasa yang sesuai.</p>
<h4>Keterkaitan</h4><p>Subbab ini membatasi penggunaan ambang saat membaca tren pada subbab A; ia tidak menggantikan analisis desain, penilaian kekuatan, ataupun prosedur keselamatan fasilitas.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Rao, Mechanical Vibrations.</p>
</details>
<details>
<summary><h3>C. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali konsekuensi operasional yang mungkin berkaitan dengan respons getaran besar dan menghindari klaim sebab-akibat tanpa pemeriksaan pendukung.</p>
<h4>Poin bahasan</h4><ul><li>Amplitudo berulang dapat berkaitan dengan longgarnya sambungan, retak lelah, atau kerusakan dudukan, tetapi masing-masing memerlukan bukti tersendiri.</li><li>Periksa apakah puncak dominan bertepatan dengan 1×, 2×, frekuensi bantalan, atau frekuensi mesh sebelum mengaitkan respons dengan sumber eksitasi.</li><li>Cari perubahan kondisi fisik seperti baut bergerak, bekas gesekan, atau retak yang tampak; ikuti aturan isolasi energi saat inspeksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal ialah bentuk kerusakan atau hilangnya fungsi yang dapat terjadi pada komponen. Getaran merupakan gejala kondisi dinamis, bukan identifikasi otomatis atas mode gagal tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi putaran f_r = N/60, dengan N dalam RPM. Untuk N = 1.200 RPM, f_r = 20 Hz; harmonik kedua berada pada 2f_r = 40 Hz.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dudukan pompa, puncak 40 Hz terukur saat poros berputar 1.200 RPM. Karena 40/20 = 2, komponen itu adalah 2× putaran; hasil tersebut sendiri belum memastikan misalignment maupun retak. Latihan: sebutkan harmonik ketiga pada 1.200 RPM. (kunci: 60 Hz).</p>
<h4>Batas Cakupan</h4><p>Jangan menyimpulkan umur sisa atau tingkat keretakan dari amplitudo spektrum saja. Penilaian kerusakan struktural perlu metode inspeksi yang sesuai dan personel berwenang.</p>
<h4>Keterkaitan</h4><p>Pola harmonik banyak dan kenaikan noise floor dapat mengarahkan pemeriksaan ke kelonggaran, sedangkan komponen bantalan atau mesh memerlukan pencocokan frekuensi tersendiri.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015 untuk diagnosis getaran; ISO 13373-3:2015 untuk pemantauan kondisi mesin; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>D. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data katalog sebagai konteks pemeriksaan, bukan menganggap komponen katalog sebagai solusi otomatis bagi gejala resonansi.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan nomor komponen, konfigurasi, rentang putaran, jenis pemasangan, dan kondisi layanan sesuai dengan mesin yang diperiksa.</li><li>Bedakan data rating operasi dari kurva respons dinamis; katalog umum sering tidak menyediakan frekuensi alami rakitan terpasang.</li><li>Catat batas penggunaan pabrikan dan rujuk dokumentasi mesin sebelum mengganti komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data katalog adalah spesifikasi yang diterbitkan pabrikan untuk komponen pada konfigurasi dan kondisi yang dinyatakan. Nilainya tidak selalu mewakili respons rakitan setelah dipasang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk frekuensi karakteristik bantalan yang tersedia, bandingkan rasio q = f_puncak/f_teoretis. Kecocokan frekuensi mendukung dugaan, tetapi tidak membuktikan kerusakan tanpa harmonik, modulasi, atau tren yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>SKF 6205 pada 1.800 RPM (30 Hz): BPFO 107,2 Hz, BPFI 162,8 Hz, BSF 69,7 Hz, dan FTF 11,9 Hz. Puncak dekat 107,2 Hz dapat menjadi petunjuk BPFO, bukan konfirmasi tunggal. Latihan: frekuensi mana yang terkait lintasan luar? (kunci: BPFO, 107,2 Hz).</p>
<h4>Batas Cakupan</h4><p>Angka frekuensi karakteristik bergantung pada geometri, kondisi kinematik, dan asumsi data. Verifikasi tipe bantalan dan konfigurasi aktual; jangan mengubah rancangan atau memilih pengganti hanya dari spektrum.</p>
<h4>Keterkaitan</h4><p>Pencocokan katalog melengkapi pemeriksaan spektrum, sedangkan diagnosis resonansi tetap memerlukan data kondisi mesin dan pengukuran yang dapat dibandingkan.</p>
<p><strong>Sumber:</strong> Dokumentasi katalog SKF dan SKF Handbook; ISO 13373-3:2015; Mobius Institute, materi analisis getaran.</p>
</details>
<details>
<summary><h3>E. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kewajaran frekuensi komponen dan indikasi penguatan dengan perhitungan sederhana sebelum menggunakan perangkat lunak analisis.</p>
<h4>Poin bahasan</h4><ul><li>Ubah RPM menjadi hertz melalui pembagian 60; hitung harmonik sebagai kelipatan bilangan bulat frekuensi putaran.</li><li>Bandingkan perkiraan manual terhadap puncak spektrum dengan memperhatikan resolusi FFT dan variasi putaran.</li><li>Tulis asumsi hitungan agar selisih dari data lapangan dapat ditelusuri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi independen atas hasil ukur atau keluaran perangkat lunak menggunakan hubungan frekuensi dan satuan yang dapat dihitung langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>f_r = N/60; untuk harmonik ke-k, f_k = kf_r. Selisih relatif terhadap frekuensi acuan dapat ditulis e = |f_ukur − f_hitung|/f_hitung × 100%.</p>
<h4>Contoh &amp; latihan</h4><p>Pada poros 1.500 RPM, f_r = 25 Hz dan harmonik keempat diperkirakan 100 Hz. Jika puncak terukur 101 Hz, selisih relatifnya 1/100 × 100% = 1%. Latihan: hitung 2× pada 900 RPM. (kunci: 30 Hz).</p>
<h4>Batas Cakupan</h4><p>Selisih kecil tidak membuktikan resonansi; puncak dapat bergeser karena perubahan putaran, resolusi spektrum, atau sumber lain. Gunakan takometer dan pengaturan akuisisi yang layak.</p>
<h4>Keterkaitan</h4><p>Hitungan ini memvalidasi penandaan puncak sebelum menerapkan kriteria evaluasi pada subbab B atau mencocokkan frekuensi dengan katalog.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Rao, Mechanical Vibrations; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>F. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi salah tafsir yang timbul dari pengukuran tidak konsisten, pencatatan minim, atau pelabelan frekuensi yang tergesa-gesa.</p>
<h4>Poin bahasan</h4><ul><li>Jangan membandingkan RMS dan puncak tanpa menandai jenis amplitudo serta rentang frekuensinya.</li><li>Jangan menganggap komponen 1× RPM yang besar sebagai unbalance sebelum memeriksa dudukan, kopling, dan variasi kondisi operasi.</li><li>Ulangi pengukuran pada titik dan arah sama; dokumentasikan putaran, beban, lokasi sensor, dan waktu pengambilan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan prosedur atau penalaran yang membuat hasil tidak representatif atau kesimpulan diagnosis melampaui bukti yang tersedia.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi kecepatan sudut: ω = 2πf. Pada f = 30 Hz, ω = 2π × 30 ≈ 188,5 rad/s; jangan mencampur satuan Hz dengan rad/s.</p>
<h4>Contoh &amp; latihan</h4><p>Teknisi mencatat 6 mm/s tanpa menyebut RMS atau puncak, lalu membandingkannya dengan tren lama yang memakai RMS. Perbandingan itu tidak sah sebelum format amplitudo dipastikan. Latihan: berapa ω untuk 10 Hz? (kunci: sekitar 62,8 rad/s).</p>
<h4>Batas Cakupan</h4><p>Panduan ini tidak menggantikan instruksi keselamatan, kalibrasi alat, atau prosedur pengukuran pabrikan. Hindari inspeksi dekat bagian berputar tanpa pengamanan yang disetujui.</p>
<h4>Keterkaitan</h4><p>Pencatatan yang konsisten menjaga mutu tren dan mendukung batas diagnosis lapangan yang diuraikan pada bab ini, tanpa menyusun program pemeliharaan prediktif.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Mobius Institute, materi pengukuran dan analisis getaran.</p>
</details>
<details>
<summary><h3>G. Resonansi Struktur yang Memperbesar Satu Komponen Frekuensi Mesin: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan keputusan diagnosis yang proporsional terhadap bukti, sambil memisahkan rekomendasi pemeriksaan dari perubahan desain komponen.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan komponen frekuensi, lokasi ukur, arah, kondisi operasi, serta perubahan terhadap data pembanding.</li><li>Pisahkan fakta pengukuran, dugaan sumber eksitasi, dan hal yang belum terverifikasi.</li><li>Tentukan apakah bukti memadai untuk pemantauan, pemeriksaan lanjutan, atau eskalasi kepada penanggung jawab teknis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan diagnosis akhir adalah simpulan kerja berbasis bukti terukur, dengan tingkat keyakinan dan batas penerapan yang dinyatakan secara jelas.</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan amplitudo relatif: ΔA% = (A_akhir − A_awal)/A_awal × 100%. Gunakan hanya jika titik ukur, satuan, besaran amplitudo, dan kondisi operasi sebanding.</p>
<h4>Contoh &amp; latihan</h4><p>Pada titik yang sama, amplitudo 1× meningkat dari 2,0 menjadi 2,8 mm/s RMS; ΔA% = (0,8/2,0) × 100% = 40%. Kenaikan ini membenarkan pemeriksaan kondisi operasi dan struktur, bukan keputusan desain otomatis. Latihan: jika nilai turun dari 5 menjadi 4 mm/s, berapa ΔA%? (kunci: −20%).</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan perubahan geometri, pemilihan ulang struktur, atau izin operasi. Keputusan teknis berisiko harus mengikuti otoritas rekayasa, standar relevan, dan prosedur keselamatan fasilitas.</p>
<h4>Keterkaitan</h4><p>Gunakan simpulan ini untuk menutup diagnosis getaran secara transparan; desain ulang komponen, analisis kegagalan, FMEA, dan program pemeliharaan berada di luar cakupan buku.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; ISO 13373-3:2015; SKF Handbook.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan pola fasa aksial sebagai petunjuk awal untuk membedakan poros bengkok dari kopling yang mengalami kendala, tanpa menjadikannya pengganti pemeriksaan mekanis. Informasi katalog dan hitungan sederhana dipakai sebagai pembanding diagnostik, bukan sebagai dasar perancangan ulang.</p>
<details>
<summary><h3>A. Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan data katalog komponen berputar sebagai acuan identifikasi saat pola getaran mengarah pada masalah poros atau kopling.</p>
<h4>Poin bahasan</h4><ul><li>Catat tipe bantalan, jumlah elemen gelinding, serta rasio roda gigi dari dokumen pabrikan jika tersedia.</li><li>Pada poros dengan putaran 1.800 RPM, frekuensi putaran adalah 1.800/60 = 30 Hz; puncak 1x dapat menyertai poros bengkok, tetapi tidak membuktikannya.</li><li>Bandingkan arah dan fasa pengukuran aksial di kedua sisi kopling; perubahan pola perlu ditafsirkan bersama kondisi pemasangan dan tren.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Katalog pabrikan ialah rujukan karakteristik komponen, bukan alat diagnosis langsung. Katalog kopling dapat memberi batas misalignment yang diizinkan; nilai itu tidak sama dengan ambang getaran lapangan.</p>
<h4>Rumus &amp; prosedur</h4><p>f_r = n/60. Untuk bantalan, frekuensi karakteristik BPFO, BPFI, BSF, dan FTF bergantung pada geometri bantalan serta kecepatan poros.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 1.800 RPM, f_r = 30 Hz. Jika katalog SKF 6205 cocok dengan unit terpasang, frekuensi acuannya BPFO 107,2 Hz, BPFI 162,8 Hz, BSF 69,7 Hz, dan FTF 11,9 Hz. Latihan: berapa f_r pada 1.500 RPM? (kunci: 25 Hz).</p>
<h4>Batas Cakupan</h4><p>Kode katalog yang keliru, bantalan pengganti, atau perubahan kecepatan dapat membuat pencocokan frekuensi menyesatkan. Pola aksial saja tidak memastikan poros bengkok maupun kopling terkunci.</p>
<h4>Keterkaitan</h4><p>Gunakan acuan katalog untuk memeriksa apakah puncak spektrum masuk akal, lalu cocokkan dengan tren, pengukuran radial, dan inspeksi aman oleh personel berwenang.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; SKF Rolling Bearings Catalogue; Mobius Institute, materi analisis getaran.</p>
</details>
<details>
<summary><h3>B. Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji kewajaran interpretasi fasa dengan hitungan frekuensi dan perbandingan titik ukur, bukan mengandalkan satu puncak spektrum.</p>
<h4>Poin bahasan</h4><ul><li>Pola aksial 1x yang menonjol dapat konsisten dengan poros bengkok, sedangkan komponen 2x aksial dapat mengiringi misalignment; keduanya bukan ciri eksklusif.</li><li>Periksa koherensi fasa pada putaran yang sama dan pastikan takometer atau referensi putaran stabil.</li><li>Bandingkan amplitudo serta fase sebelum dan sesudah kopling, kemudian tinjau perubahan terhadap kondisi operasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi hasil pembacaan instrumen melalui hubungan numerik sederhana dan konsistensi antarposisi sensor.</p>
<h4>Rumus &amp; prosedur</h4><p>f_{1x}=n/60 dan f_{2x}=2n/60. Beda fasa dihitung sebagai Δφ = φ₂ − φ₁, dengan satuan derajat atau radian.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 1.800 RPM, 1x = 30 Hz dan 2x = 60 Hz. Jika puncak aksial terukur 59,8 Hz, selisih terhadap hitungan 2x ialah 0,2 Hz; periksa toleransi resolusi FFT dan kestabilan putaran sebelum mengaitkannya dengan misalignment. Latihan: hitung 2x pada 1.200 RPM (kunci: 40 Hz).</p>
<h4>Batas Cakupan</h4><p>Nilai fasa dapat berubah akibat posisi sensor, arah polaritas, struktur penyangga, serta kondisi beban. Selisih numerik kecil bukan bukti sebab kerusakan.</p>
<h4>Keterkaitan</h4><p>Hitungan ini menyaring salah baca spektrum. Penetapan diagnosis tetap memerlukan pemeriksaan silang terhadap riwayat tren dan kondisi mesin.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Rao, Mechanical Vibrations; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>C. Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali praktik pengukuran dan penafsiran yang membuat petunjuk fasa aksial tidak dapat dipercaya.</p>
<h4>Poin bahasan</h4><ul><li>Membandingkan fasa tanpa menyamakan titik referensi putaran dapat menghasilkan kesimpulan palsu.</li><li>Memasang sensor pada permukaan lentur, bercat tebal, atau tidak kokoh mengubah respons terukur.</li><li>Menganggap setiap puncak 2x sebagai bukti kopling bermasalah mengabaikan harmonik, resonansi lokal, serta perubahan beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan ialah penyimpangan prosedur ukur atau penafsiran yang menurunkan keterulangan data dan mutu diagnosis.</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi frekuensi FFT secara sederhana adalah Δf = f_s/N, dengan f_s frekuensi sampling dan N jumlah sampel. Resolusi terbatas dapat mengaburkan puncak berdekatan.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan f_s = 2.560 Hz dan N = 2.048, Δf = 1,25 Hz. Puncak 60 Hz dapat tampak kurang tepat bila pengaturan akuisisi tidak memadai. Latihan: jika N dinaikkan menjadi 4.096 pada f_s tetap, berapa Δf? (kunci: 0,625 Hz).</p>
<h4>Batas Cakupan</h4><p>Penambahan resolusi tidak memperbaiki sensor longgar, referensi takometer buruk, atau variasi kecepatan. Jangan menyentuh bagian bergerak saat mengambil data.</p>
<h4>Keterkaitan</h4><p>Catat lokasi, arah sensor, kecepatan, beban, dan pengaturan instrumen agar pengukuran berikutnya dapat dibandingkan secara sahih.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>D. Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun keputusan tindak lanjut berbasis bukti getaran, sambil membedakan keputusan diagnosis dari keputusan desain mesin.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan gabungan spektrum, fasa, tren, dan keadaan operasi untuk menentukan apakah pemeriksaan mekanis lanjutan diperlukan.</li><li>Puncak 1x dominan tanpa bukti lain belum cukup untuk menyatakan poros bengkok.</li><li>Komponen 2x aksial yang konsisten dapat menjadi alasan memeriksa kondisi kopling dan keselarasan, bukan langsung mengganti komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan teknis pada bab ini berarti memilih langkah verifikasi diagnosis, bukan menetapkan perubahan geometri atau rancangan komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio perubahan amplitudo, R = A₂/A₁, dapat membantu membandingkan dua kondisi ukur jika lokasi, arah, satuan, dan keadaan operasi setara.</p>
<h4>Contoh &amp; latihan</h4><p>Jika amplitudo aksial pada titik yang sama naik dari 1,2 menjadi 2,4 mm/s RMS, R = 2,4/1,2 = 2,0. Kenaikan dua kali layak ditinjau terhadap tren dan keadaan proses, tetapi tidak menunjuk penyebab tunggal. Latihan: A₁ = 0,8 dan A₂ = 1,6 mm/s, berapa R? (kunci: 2,0).</p>
<h4>Batas Cakupan</h4><p>Nilai getaran tidak boleh ditafsirkan terpisah dari jenis mesin, lokasi ukur, dan kriteria evaluasi yang berlaku. Bab ini tidak menetapkan batas penerimaan universal.</p>
<h4>Keterkaitan</h4><p>ISO 20816-3:2022 memberi kerangka evaluasi getaran mesin tertentu, tetapi klasifikasi dan kondisi penerapannya harus diperiksa sebelum dipakai.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Mobius Institute, materi diagnosis getaran.</p>
</details>
<details>
<summary><h3>E. Poros Bengkok dan Kopling Terkunci Sekilas dari Pola Fasa Aksial: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan lambang serta satuan yang dipakai ketika mencatat kecepatan, amplitudo, frekuensi, dan fasa.</p>
<h4>Poin bahasan</h4><ul><li>RPM menyatakan putaran per menit; Hz menyatakan siklus per detik.</li><li>Amplitudo kecepatan getaran lazim dilaporkan dalam mm/s RMS, tetapi puncak dan RMS tidak boleh dipertukarkan tanpa konversi yang sesuai.</li><li>Fasa dinyatakan dalam derajat atau radian dan hanya bermakna bila acuan pengukuran dijelaskan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi adalah sistem lambang yang menghubungkan besaran ukur dengan satuan dan cara pelaporannya.</p>
<h4>Rumus &amp; prosedur</h4><p>ω = 2πf, dengan ω dalam rad/s dan f dalam Hz. Untuk gerak sinusoidal, v_RMS = 2πf x_RMS, jika x adalah simpangan RMS pada frekuensi tunggal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada f = 30 Hz dan x_RMS = 10 µm = 0,010 mm, v_RMS = 2π × 30 × 0,010 = 1,885 mm/s. Latihan: pada 50 Hz dan x_RMS = 0,005 mm, hitung v_RMS (kunci: sekitar 1,57 mm/s).</p>
<h4>Batas Cakupan</h4><p>Hubungan sinusoidal tersebut tidak langsung mewakili sinyal broadband atau gelombang dengan banyak harmonik. Cantumkan jenis detektor, rentang frekuensi, dan besaran RMS atau puncak.</p>
<h4>Keterkaitan</h4><p>Notasi konsisten memungkinkan pembandingan tren dan menghindari salah tafsir antara simpangan, kecepatan, serta percepatan.</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations; ISO 13373-3:2015; ISO 20816-3:2022.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perubahan spektrum berkala dengan membandingkan pengukuran terhadap baseline mesin yang sama, bukan dengan menganggap satu nilai universal berlaku untuk semua mesin. Keputusan diagnosis mempertimbangkan konsistensi titik ukur, kondisi operasi, ketidakpastian pengukuran, serta batas penerapan standar dan data pabrikan.</p>
<details>
<summary><h3>A. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan rancangan evaluasi tren yang memisahkan perubahan kondisi mesin dari variasi pengukuran.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan baseline yang direkam pada titik, arah, rentang frekuensi, resolusi, dan kondisi operasi yang terdokumentasi.</li><li>Bandingkan amplitudo komponen 1x, 2x, harmonik, frekuensi bantalan, gear mesh, serta tingkat lantai derau secara terpisah.</li><li>Tunda keputusan diagnosis jika perubahan kecepatan, beban, pemasangan sensor, atau konfigurasi mesin membuat perbandingan tidak setara.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Baseline ialah rekaman rujukan mesin yang sama ketika kondisi operasi dan mutu pengukuran diketahui; baseline bukan batas aman universal.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio perubahan amplitudo: R = A_t/A_0. Perubahan relatif: ΔA% = 100(A_t − A_0)/A_0, dengan A_0 sebagai amplitudo rujukan dan A_t sebagai hasil terbaru.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pompa 1.480 RPM, amplitudo 1x meningkat dari 1,2 menjadi 1,8 mm/s RMS. R = 1,8/1,2 = 1,50 dan ΔA = 50%. Latihan: jika komponen 2x tetap 0,4 mm/s, berapa kenaikan 1x? (kunci: 0,6 mm/s).</p>
<h4>Batas Cakupan</h4><p>Kenaikan rasio tidak membuktikan unbalance. Verifikasi perubahan fase, beban, kekencangan sensor, dan pembacaan pada arah radial maupun aksial sebelum menetapkan sumber.</p>
<h4>Keterkaitan</h4><p>Pemilihan indikator mengikuti prinsip evaluasi getaran dan diagnosis spektrum dalam ISO 13373-3:2015 serta ISO 13373-3:2015; mekanisme eksitasi dibahas di Buku 27.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Mobius Institute, materi analisis getaran.</p>
</details>
<details>
<summary><h3>B. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyamakan notasi agar perbandingan tren tidak mencampur besaran, satuan, atau jenis amplitudo.</p>
<h4>Poin bahasan</h4><ul><li>Catat kecepatan putar n dalam RPM dan frekuensi putar f_r dalam Hz; f_r = n/60.</li><li>Tandai puncak spektrum sebagai kelipatan orde, misalnya 1x = f_r dan 2x = 2f_r.</li><li>Nyatakan apakah amplitudo berupa RMS, puncak, atau puncak-ke-puncak; jangan membandingkan jenis amplitudo yang berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Orde adalah frekuensi komponen dibagi frekuensi putar. A_0 menandai amplitudo baseline, A_t amplitudo pengukuran terbaru, dan Δt selang waktu antarrekaman.</p>
<h4>Rumus &amp; prosedur</h4><p>f_r = n/60; O = f/f_r. Untuk sinyal sinusoidal, A_puncak = √2 A_RMS dan A_puncak-ke-puncak = 2A_puncak.</p>
<h4>Contoh &amp; latihan</h4><p>Motor 1.800 RPM memiliki f_r = 1.800/60 = 30 Hz. Puncak 60 Hz berada pada orde O = 60/30 = 2x. Latihan: puncak 90 Hz pada kecepatan itu setara orde berapa? (kunci: 3x).</p>
<h4>Batas Cakupan</h4><p>Hubungan konversi RMS dan puncak berlaku untuk sinus murni; untuk gelombang kompleks, konversi tersebut tidak menggambarkan amplitudo total secara umum. Tuliskan satuan dan detektor yang dipakai.</p>
<h4>Keterkaitan</h4><p>Notasi ini mendukung pembacaan spektrum dan tren; ISO 20816-3:2022 memakai besaran getaran tertentu dalam cakupan mesin yang ditetapkan, bukan sebagai pengganti analisis komponen frekuensi.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Rao, Mechanical Vibrations.</p>
</details>
<details>
<summary><h3>C. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan ringkas untuk menilai arah perubahan tanpa mengklaim ketepatan yang tidak didukung data.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan rasio terhadap baseline ketika besaran awal bukan nol dan pengukuran memakai metode sebanding.</li><li>Hitung laju perubahan hanya jika waktu antarrekaman diketahui serta kondisi operasi cukup konsisten.</li><li>Nilai lantai derau dan puncak diskret terpisah agar kenaikan broadband tidak tersamarkan oleh satu komponen dominan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju tren adalah perubahan amplitudo per satuan waktu di antara dua pengukuran; nilainya merupakan ringkasan interval, bukan ramalan otomatis.</p>
<h4>Rumus &amp; prosedur</h4><p>r = (A_t − A_0)/Δt. Untuk komponen positif, laju logaritmik dapat ditulis g = ln(A_t/A_0)/Δt. Gunakan unit amplitudo per waktu untuk r dan waktu⁻¹ untuk g.</p>
<h4>Contoh &amp; latihan</h4><p>Pada gearbox, puncak gear mesh naik dari 0,50 menjadi 0,65 mm/s dalam 14 hari. r = 0,15/14 = 0,0107 mm/s per hari. Latihan: jika kenaikannya 0,08 mm/s selama 8 hari, berapa r? (kunci: 0,010 mm/s per hari).</p>
<h4>Batas Cakupan</h4><p>Persamaan mengasumsikan titik ukur, sensor, pemrosesan, dan kondisi operasi sebanding. Dua titik tidak membuktikan tren linear; data anomali atau nol memerlukan penanganan tersendiri.</p>
<h4>Keterkaitan</h4><p>Analisis statistik sederhana melengkapi diagnosis, tetapi keputusan kondisi tetap memerlukan konteks spektrum, tren, inspeksi, serta kriteria mesin yang berlaku.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis; Wowk, Machinery Vibration.</p>
</details>
<details>
<summary><h3>D. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan alur hitung yang dapat diulang untuk menilai perubahan spektrum pompa sentrifugal.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan nomor mesin, titik ukur, arah sensor, kecepatan, beban, dan satuan cocok dengan rekaman rujukan.</li><li>Identifikasi puncak berdasarkan frekuensi atau orde, kemudian catat amplitudo dengan tipe detektor yang sama.</li><li>Hitung perubahan relatif, periksa puncak berdekatan dan harmonik, lalu tandai hasil yang perlu pengukuran ulang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perbandingan sah ialah evaluasi dua rekaman yang mewakili konfigurasi ukur dan keadaan operasi cukup serupa untuk ditafsirkan bersama.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔA = A_t − A_0; ΔA% = 100ΔA/A_0. Untuk konversi frekuensi ke orde, O = f/(n/60).</p>
<h4>Contoh &amp; latihan</h4><p>Pompa berputar 1.500 RPM memiliki f_r = 25 Hz. Puncak 25 Hz bertambah dari 0,9 menjadi 1,35 mm/s RMS; ΔA = 0,45 mm/s dan ΔA% = 50%. Latihan: berapa orde puncak pada 75 Hz? (kunci: 3x).</p>
<h4>Batas Cakupan</h4><p>Jangan menyamakan puncak spektrum dengan nilai overall jika rentang integrasi dan pemrosesan berlainan. Ketika kecepatan berubah, gunakan orde atau analisis yang sesuai, bukan label frekuensi tetap.</p>
<h4>Keterkaitan</h4><p>Pola 1x dapat mendukung dugaan unbalance, sedangkan 2x aksial dapat mendukung dugaan misalignment; keduanya bukan bukti tunggal dan harus diuji terhadap pola lain.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Handbook; Mobius Institute, panduan analisis spektrum.</p>
</details>
<details>
<summary><h3>E. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca penyajian tren dan tabel frekuensi karakteristik tanpa mencampur indikator yang berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Pada grafik amplitudo-waktu, cari perubahan bertahap, lonjakan tunggal, serta perbedaan antara overall dan komponen terpilih.</li><li>Pada spektrum, periksa apakah puncak mengikuti orde putaran atau berada di sekitar frekuensi karakteristik bantalan.</li><li>Tafsirkan tabel frekuensi bantalan sebagai nilai acuan teoritis yang dapat bergeser karena geometri dan kondisi operasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Grafik tren menyajikan perubahan indikator dari waktu ke waktu, sementara spektrum menunjukkan distribusi amplitudo menurut frekuensi pada satu rekaman.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk SKF 6205 pada 1.800 RPM, f_r = 30 Hz; acuan yang diberikan: BPFO 107,2 Hz, BPFI 162,8 Hz, BSF 69,7 Hz, FTF 11,9 Hz.</p>
<h4>Contoh &amp; latihan</h4><p>Puncak terukur 108 Hz pada motor 1.800 RPM berada dekat BPFO 107,2 Hz, dengan selisih 0,8 Hz. Latihan: berapa persentase selisih terhadap BPFO? (kunci: sekitar 0,75%).</p>
<h4>Batas Cakupan</h4><p>Kedekatan frekuensi saja tidak memastikan kerusakan bantalan. Periksa harmonik, sideband, modulasi, envelope bila tersedia, serta pengaruh slip dan resolusi spektrum.</p>
<h4>Keterkaitan</h4><p>Gear mesh lazim terkait frekuensi jumlah gigi dikalikan frekuensi putar; perubahan komponen dan sideband dibaca bersama tren, bukan dari tabel saja.</p>
<p><strong>Sumber:</strong> SKF Handbook; ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>F. Membaca Tren Spektrum Berkala terhadap Baseline Mesin yang Sama: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan batas evaluasi standar, batas alarm setempat, dan bukti diagnosis pada keputusan lapangan.</p>
<h4>Poin bahasan</h4><ul><li>Periksa apakah kelas mesin, fondasi, lokasi ukur, besaran, dan rentang operasi tercakup oleh standar yang dirujuk.</li><li>Gunakan batas pabrikan atau aturan fasilitas hanya setelah sumber, satuan, serta kondisi penerapannya dipastikan.</li><li>Masukkan ketidakpastian alat dan keterulangan pengukuran sebelum menyatakan perubahan melampaui ambang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas aman bukan satu nilai universal; kriteria penerimaan bergantung pada jenis mesin, lokasi pengukuran, kondisi operasi, serta tujuan evaluasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika ambang tindakan lokal A_lim telah disahkan, margin ternormalisasi M = A_lim/A_t. M > 1 berarti hasil berada di bawah ambang tersebut, bukan jaminan bebas kerusakan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kipas, ambang internal yang telah divalidasi 4,5 mm/s RMS dan hasil terukur 3,6 mm/s RMS memberi M = 4,5/3,6 = 1,25. Latihan: jika hasil 5,0 mm/s, berapa M? (kunci: 0,90).</p>
<h4>Batas Cakupan</h4><p>ISO 20816-3:2022 tidak boleh dipakai di luar cakupan mesinnya atau ditafsirkan sebagai batas diagnosis semua komponen. Faktor pengali tanpa dasar validasi bukan faktor keamanan yang sah.</p>
<h4>Keterkaitan</h4><p>Nilai di bawah ambang masih dapat menyertai cacat lokal, sementara tren memburuk dapat menuntut pemeriksaan sebelum ambang tercapai. Konfirmasi lapangan tetap diperlukan.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Wowk, Machinery Vibration.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi kesimpulan yang dapat ditarik dari pengukuran getaran ketika data fasa dan riwayat mesin tidak tersedia. Fokusnya ialah menilai kekuatan bukti, memeriksa angka secara silang, serta menghindari keputusan lapangan yang melampaui kemampuan data.</p>
<details>
<summary><h3>A. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun alur pemeriksaan yang memisahkan hasil pengukuran, petunjuk spektral, dan dugaan penyebab tanpa menyatakan diagnosis pasti dari satu spektrum.</p>
<h4>Poin bahasan</h4><ul><li>Catat putaran aktual, lokasi, arah sensor, satuan, rentang frekuensi, resolusi, serta kondisi beban saat pengukuran.</li><li>Tandai frekuensi putaran 1× dan harmoniknya; bandingkan puncak spektrum dengan frekuensi terkait bantalan atau roda gigi bila datanya tersedia.</li><li>Periksa pengulangan pengukuran dan kesesuaian antartitik sebelum mengurutkan hipotesis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tanpa data fasa, hubungan sudut getaran terhadap putaran poros tidak diketahui; tanpa riwayat, perubahan kondisi mesin dari waktu ke waktu tidak dapat dipastikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi putaran, f_r = N/60. Orde spektral, O = f/f_r. Untuk N = 1.470 r/min, f_r = 24,5 Hz; puncak 49 Hz setara sekitar 2,00×.</p>
<h4>Contoh &amp; latihan</h4><p>Pompa menunjukkan puncak radial 24,6 Hz pada putaran 1.470 r/min. Selisih kecil dari 1× mendukung dugaan komponen sinkron, tetapi tidak membuktikan unbalance; runout, kelonggaran, atau respons struktur tetap mungkin. Latihan: berapa orde puncak 73,5 Hz? (kunci: 3,00×).</p>
<h4>Batas Cakupan</h4><p>Resolusi, aliasing, pemasangan sensor, dan variasi putaran dapat menggeser atau menyamarkan puncak. Jangan menetapkan tindakan korektif hanya dari kecocokan frekuensi.</p>
<h4>Keterkaitan</h4><p>Gunakan alur ini sebagai penyaring awal sebelum pembacaan pola pada Subbab B; mekanisme eksitasi dan kurva resonansi bukan cakupan bab ini.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015 dan ISO 13373-3:2015 memberi kerangka pengukuran serta interpretasi, bukan pengganti verifikasi kondisi mesin.</p>
</details>
<details>
<summary><h3>B. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca rujukan frekuensi dan tingkat getaran secara kritis, dengan membedakan nilai hitungan, pola indikatif, dan batas penerimaan yang berlaku bagi mesin tertentu.</p>
<h4>Poin bahasan</h4><ul><li>Tabel frekuensi cacat bantalan bergantung pada geometri serta konfigurasi bantalan; utamakan data pabrikan yang cocok dengan nomor komponen.</li><li>Pola 1× dapat muncul pada unbalance, sedangkan 2× aksial dapat mendukung dugaan misalignment; banyak harmonik dan lantai derau meningkat dapat mengarah ke kelonggaran.</li><li>Puncak gear mesh biasanya berkaitan dengan jumlah gigi dikalikan frekuensi poros, disertai kemungkinan sideband.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Grafik standar adalah rujukan yang syarat pengukurannya dan kategori mesinnya harus cocok sebelum hasil dipakai untuk penilaian.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bantalan, frekuensi karakteristik diperkirakan dari geometri dan putaran; rasio spektrum O = f/f_r membantu membandingkan puncak lintas kecepatan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada SKF 6205 di 1.800 r/min (30 Hz), nilai acuan yang diberikan ialah BPFO 107,2 Hz, BPFI 162,8 Hz, BSF 69,7 Hz, dan FTF 11,9 Hz. Puncak 107 Hz dekat BPFO, tetapi belum membuktikan cacat cincin luar tanpa konfirmasi pola dan kondisi ukur. Latihan: puncak 162,8 Hz paling dekat dengan frekuensi apa? (kunci: BPFI).</p>
<h4>Batas Cakupan</h4><p>Nilai frekuensi berubah akibat slip, beban, dan toleransi geometri. Jangan menafsirkan grafik umum sebagai ambang universal atau sebagai bukti tunggal kerusakan.</p>
<h4>Keterkaitan</h4><p>Pola-pola tersebut melengkapi prosedur hitung Subbab A; trennya memerlukan pengukuran berulang dengan titik dan kondisi yang sebanding.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015, ISO 13373-3:2015, SKF Handbook, dan panduan diagnosis Mobius Institute.</p>
</details>
<details>
<summary><h3>C. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara menggunakan batas getaran secara hati-hati tanpa mengubah nilai pedoman menjadi jaminan bahwa mesin aman.</p>
<h4>Poin bahasan</h4><ul><li>Pilih kategori mesin, jenis penyangga, titik ukur, besaran, dan rentang operasi yang sesuai dengan standar atau spesifikasi pabrikan.</li><li>Nilai keparahan getaran keseluruhan tidak mengidentifikasi penyebab; spektrum dan pemeriksaan kondisi tetap diperlukan.</li><li>Pertimbangkan ketidakpastian alat, variasi beban, temperatur, serta keterulangan sebelum menyimpulkan bahwa perubahan melampaui ambang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas aman adalah kriteria operasi yang ditetapkan untuk konteks mesin tertentu, bukan angka tunggal yang berlaku bagi semua mesin berputar.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktor keamanan terhadap batas atas dapat dinyatakan S = L/V, dengan L batas yang dipilih dan V hasil ukur dalam besaran serta kondisi yang sama. Nilai S di bawah 1 menunjukkan batas terlampaui, bukan diagnosis penyebab.</p>
<h4>Contoh &amp; latihan</h4><p>Jika batas spesifikasi mesin 4,5 mm/s RMS dan hasil stabil 3,0 mm/s RMS, S = 4,5/3,0 = 1,50. Margin numerik ini tidak meniadakan gejala lokal bantalan atau perubahan tren. Latihan: untuk V = 5,0 mm/s dan L = 4,0 mm/s, berapa S? (kunci: 0,80; batas terlampaui).</p>
<h4>Batas Cakupan</h4><p>ISO 20816-3:2022 memiliki cakupan dan kategori tertentu; pastikan kesesuaian sebelum menerapkan zona. Jangan membuat-buat batas untuk mesin di luar cakupan standar.</p>
<h4>Keterkaitan</h4><p>Gunakan pembacaan tabel Subbab B bersama batas yang sah; tindakan penghentian atau operasi harus mengikuti prosedur keselamatan dan otoritas tempat kerja.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022 serta spesifikasi penerimaan dan alarm dari pabrikan mesin.</p>
</details>
<details>
<summary><h3>D. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kegagalan penalaran yang dapat menghasilkan diagnosis berlebihan, penggantian komponen yang tidak perlu, atau pengabaian risiko operasi.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyamakan satu puncak 1× dengan unbalance; cek arah ukur, kondisi fondasi, kekencangan, dan kemungkinan sumber sinkron lain.</li><li>Jangan memastikan misalignment hanya dari 2× aksial tanpa menilai kopling, struktur, dan pola pada titik terkait.</li><li>Hindari menyatakan kerusakan bantalan dari puncak frekuensi tunggal tanpa sideband, harmonik, atau bukti pendukung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal diagnosis ialah kekeliruan prosedur atau interpretasi yang membuat kesimpulan tidak sebanding dengan mutu bukti yang tersedia.</p>
<h4>Rumus &amp; prosedur</h4><p>Ketidakpastian relatif pengukuran dapat dinyatakan U_r = U/V × 100%, dengan U sebagai ketidakpastian absolut dan V sebagai nilai ukur; gunakan untuk menilai apakah selisih kecil bermakna.</p>
<h4>Contoh &amp; latihan</h4><p>Alat membaca 2,8 mm/s dengan ketidakpastian ±0,2 mm/s. Rentang indikatifnya 2,6 sampai 3,0 mm/s; bila batas pembanding 2,9 mm/s, hasil belum tegas berada di satu sisi ambang. Latihan: hitung U_r untuk U = 0,1 mm/s dan V = 2,0 mm/s. (kunci: 5%).</p>
<h4>Batas Cakupan</h4><p>Perhitungan ketidakpastian sederhana ini tidak menggantikan kalibrasi atau analisis statistik. Kondisi berbahaya yang teramati harus ditangani melalui prosedur keselamatan, bukan ditunda demi diagnosis spektral.</p>
<h4>Keterkaitan</h4><p>Daftar ini menerapkan kehati-hatian batas pada Subbab C dan mempersiapkan verifikasi identitas komponen pada Subbab E.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015 dan prinsip ketertelusuran pengukuran; rujukan diagnosis Piotrowski dan Wowk.</p>
</details>
<details>
<summary><h3>E. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai katalog untuk mengonfirmasi identitas serta data komponen yang memengaruhi interpretasi spektrum, bukan untuk merancang ulang mesin atau memilih pengganti secara serampangan.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan kode lengkap bantalan, akhiran, kelonggaran internal, tipe sangkar, dan konfigurasi seal; nomor dasar saja bisa tidak memadai.</li><li>Catat jumlah gigi, rasio transmisi, serta kecepatan poros dari dokumen yang dapat dipercaya sebelum menaksir frekuensi gear mesh.</li><li>Gunakan lembar data untuk memastikan geometri dan batas operasi, lalu tandai bagian yang belum terverifikasi di lapangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan katalog dalam konteks diagnosis berarti identifikasi komponen terpasang dan pencarian parameter rujukan, bukan penetapan pengganti tanpa kajian teknis.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi mesh roda gigi, f_m = Z × f_r, dengan Z jumlah gigi dan f_r frekuensi putaran poros tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Roda gigi berjumlah 40 gigi pada poros 25 Hz menghasilkan f_m = 40 × 25 = 1.000 Hz. Puncak sekitar nilai itu layak diperiksa bersama sideband dan kondisi pemasangan, bukan langsung dianggap kerusakan gigi. Latihan: berapa f_m untuk 36 gigi pada 30 Hz? (kunci: 1.080 Hz).</p>
<h4>Batas Cakupan</h4><p>Katalog tidak membuktikan komponen yang terpasang identik dengan catatan. Penggantian memerlukan kecocokan dimensi, beban, pelumasan, dan persetujuan teknis yang berada di luar diagnosis spektrum.</p>
<h4>Keterkaitan</h4><p>Identitas komponen memperkuat pencocokan frekuensi Subbab B, sedangkan hitungan independennya diperiksa pada Subbab F.</p>
<p><strong>Sumber:</strong> Katalog resmi pabrikan bantalan atau transmisi, SKF Handbook, dan dokumentasi mesin yang tervalidasi.</p>
</details>
<details>
<summary><h3>F. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi kesalahan satuan, putaran, atau identifikasi puncak melalui hitungan sederhana yang dapat diulang oleh teknisi lain.</p>
<h4>Poin bahasan</h4><ul><li>Ubah r/min menjadi Hz sebelum membandingkan nilai spektrum; pastikan frekuensi berasal dari poros yang benar.</li><li>Hitung ulang orde dan frekuensi mesh secara terpisah dari perangkat lunak, lalu bandingkan angka dengan toleransi resolusi alat.</li><li>Periksa apakah puncak yang dilaporkan berada di bawah frekuensi Nyquist dan tidak merupakan artefak akuisisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang hitungan tangan adalah verifikasi aritmetika independen atas parameter dasar, bukan validasi menyeluruh terhadap sensor atau diagnosis.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk 1.800 r/min, f_r = 1.800/60 = 30 Hz. Orde puncak 148,1 Hz ialah 148,1/30 = 4,94×; perbedaan dari orde bulat tidak otomatis meniadakan frekuensi cacat bantalan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada SKF 6312 di 1.800 r/min, acuan yang diberikan: BPFO 91,9 Hz, BPFI 148,1 Hz, BSF 60,6 Hz, dan FTF 11,5 Hz. Membagi BPFI dengan 30 Hz menghasilkan 4,94×, sesuai nilai frekuensi yang bukan bilangan bulat tepat. Latihan: orde BPFO berapa? (kunci: 91,9/30 ≈ 3,06×).</p>
<h4>Batas Cakupan</h4><p>Hitungan manual tidak menemukan kesalahan pemasangan sensor, saturasi, atau kontaminasi sinyal. Verifikasi instrumen dan rekaman mentah tetap diperlukan bila hasil meragukan.</p>
<h4>Keterkaitan</h4><p>Parameter katalog Subbab E memberi masukan perhitungan; kesalahan umum penerapan angka dibahas pada Subbab G.</p>
<p><strong>Sumber:</strong> SKF Handbook, ISO 13373-3:2015, serta aritmetika frekuensi dasar dalam Rao, Mechanical Vibrations.</p>
</details>
<details>
<summary><h3>G. Batasan Diagnosis Getaran Lapangan tanpa Data Fasa dan Riwayat Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kekeliruan praktis saat pengambilan dan pelaporan data, khususnya ketika alat ukur portabel digunakan pada mesin dengan kondisi operasi berubah.</p>
<h4>Poin bahasan</h4><ul><li>Jangan membandingkan nilai RMS kecepatan dengan puncak percepatan atau nilai displacement tanpa konversi dan rentang frekuensi yang sesuai.</li><li>Hindari mengukur pada permukaan cat, penutup tipis, atau lokasi yang berubah-ubah; posisi sensor memengaruhi respons yang tercatat.</li><li>Jangan membandingkan dua tren bila putaran, beban, arah sensor, atau metode pemasangan berbeda tanpa memberi catatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan bengkel adalah penyimpangan prosedur ukur atau pencatatan yang membuat data tampak berubah meski kondisi sumber getaran belum tentu berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sinyal sinusoidal, v_puncak = 2πf x_puncak. Jika f = 30 Hz dan x_puncak = 10 μm, v_puncak ≈ 1,885 mm/s; nilai RMS sinusoidalnya sekitar 1,33 mm/s.</p>
<h4>Contoh &amp; latihan</h4><p>Perhitungan tersebut menunjukkan bahwa 10 μm pada 30 Hz setara sekitar 1,33 mm/s RMS untuk sinus murni. Jangan gunakan konversi ini pada sinyal impulsif atau spektrum kompleks sebagai nilai total. Latihan: bila amplitudo perpindahan puncak menjadi 5 μm pada frekuensi sama, berapa kecepatan RMS? (kunci: sekitar 0,67 mm/s).</p>
<h4>Batas Cakupan</h4><p>Angka lapangan tanpa metadata tidak layak dipakai untuk menyatakan tren atau membandingkan ambang. Catat konfigurasi alat dan kondisi mesin bersama setiap pembacaan.</p>
<h4>Keterkaitan</h4><p>Praktik pencatatan ini menjaga hasil prosedur Subbab A dan pemeriksaan Subbab F agar dapat ditinjau ulang tanpa mengklaim riwayat yang tidak tersedia.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015, ISO 20816-3:2022, dan panduan pengukuran kondisi mesin Mobius Institute.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas risiko ketika pola getaran akibat kelonggaran mekanis dibaca sebagai ketidakseimbangan massa, lalu ditindaklanjuti tanpa pemeriksaan pembeda. Fokusnya ialah mutu diagnosis dan keputusan teknis; pembahasan tidak mencakup perancangan ulang maupun program pemeliharaan prediktif.</p>
<details>
<summary><h3>A. Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bagaimana diagnosis keliru dapat memicu tindakan korektif yang tidak menyentuh sumber getaran dan memperburuk kondisi mesin.</p>
<h4>Poin bahasan</h4><ul><li>Ketidakseimbangan sering menonjol pada 1× RPM, sedangkan kelonggaran dapat menghasilkan harmonik berulang, subharmonik, dan kenaikan lantai derau.</li><li>Pola tersebut merupakan petunjuk, bukan bukti tunggal; lokasi sensor, arah ukur, beban, serta kondisi operasi memengaruhi hasil.</li><li>Penambahan bobot koreksi tanpa pemeriksaan mekanis berisiko menaikkan gaya dinamis pada penyangga yang sudah longgar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal diagnosis ialah rangkaian salah tafsir gejala yang berujung pada tindakan koreksi tidak sesuai mekanisme sumber getaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi putaran: f₁ = RPM/60. Pada 1.800 RPM, f₁ = 30 Hz; harmonik ke-n berada pada n × f₁, sehingga 2× dan 3× masing-masing 60 Hz dan 90 Hz.</p>
<h4>Contoh &amp; latihan</h4><p>Motor pompa 30 Hz menunjukkan 1× sebesar 4,0 mm/s dan puncak 2× serta 3×, sementara derau lebar meningkat. Pola ini belum membuktikan unbalance; periksa kekencangan baut dan kondisi kaki sebelum koreksi massa. Latihan: berapa frekuensi 3× pada 1.500 RPM? (kunci: 75 Hz).</p>
<h4>Batas Cakupan</h4><p>Spektrum tidak selalu memisahkan kelonggaran dan unbalance secara tegas. Penilaian perlu dikaitkan dengan inspeksi, pengukuran berulang, dan keadaan operasi yang sama.</p>
<h4>Keterkaitan</h4><p>Bagian ini menetapkan konsekuensi salah diagnosis; bagian berikutnya menilai penggunaan data katalog sebagai pembanding frekuensi.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Mobius Institute, materi analisis getaran.</p>
</details>
<details>
<summary><h3>B. Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data katalog komponen berputar secara tepat tanpa menganggap frekuensi karakteristik sebagai bukti tunggal kerusakan atau kelonggaran.</p>
<h4>Poin bahasan</h4><ul><li>Frekuensi cacat bantalan bergantung pada geometri bantalan dan kecepatan poros; nilai katalog atau kalkulator pabrikan perlu dicocokkan dengan nomor komponen.</li><li>Puncak dekat frekuensi putaran dapat berasal dari respons struktur, kelonggaran, atau sumber lain, bukan otomatis ketidakseimbangan.</li><li>Pilih sensor dan rentang frekuensi yang memadai untuk tujuan ukur, serta catat posisi dan arah pemasangannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Frekuensi karakteristik bantalan adalah frekuensi teoritis terkait lintasan elemen gelinding atau sangkar pada geometri dan kecepatan tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio frekuensi ternormalisasi: r = f_c/f_r, dengan f_c frekuensi karakteristik dan f_r frekuensi putar. Rasio memudahkan perbandingan ketika kecepatan berubah.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk SKF 6205 pada 1.800 RPM atau 30 Hz, data acuan yang diberikan adalah BPFO 107,2 Hz, BPFI 162,8 Hz, BSF 69,7 Hz, dan FTF 11,9 Hz. Puncak 107,2 Hz saja belum cukup untuk menyatakan kerusakan; periksa harmonik dan pengulangan pada tren. Latihan: hitung r BPFO. (kunci: 107,2/30 ≈ 3,57).</p>
<h4>Batas Cakupan</h4><p>Nilai aktual dapat bergeser akibat variasi geometri, beban, slip, dan ketelitian pengukuran. Jangan menyimpulkan diagnosis hanya dari kecocokan satu garis spektrum dengan angka katalog.</p>
<h4>Keterkaitan</h4><p>Data pabrikan menyediakan rujukan frekuensi; bagian C membandingkan pembacaan tersebut dengan hitungan tangan yang independen.</p>
<p><strong>Sumber:</strong> SKF, katalog dan panduan bantalan gelinding; ISO 13373-3:2015; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>C. Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji kewajaran pembacaan analyzer memakai aritmetika dasar, sehingga salah skala frekuensi atau salah tafsir harmonik dapat ditemukan.</p>
<h4>Poin bahasan</h4><ul><li>Hitung frekuensi putar dari tachometer, lalu tandai kelipatan bulatnya pada spektrum.</li><li>Pastikan sumbu spektrum memakai Hz atau CPM; kekeliruan satuan dapat menghasilkan interpretasi yang meleset jauh.</li><li>Bandingkan komponen radial dan aksial serta catat apakah harmonik muncul konsisten pada beberapa titik ukur.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang ialah verifikasi hasil instrumen melalui perhitungan independen dan kecocokan terhadap kondisi mesin yang tercatat.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi satuan: CPM = 60f, sedangkan f = RPM/60. Untuk harmonik, f_n = n f₁; rumus ini memeriksa posisi puncak, bukan besar getarannya.</p>
<h4>Contoh &amp; latihan</h4><p>Kipas berputar 1.475 RPM memiliki f₁ = 1.475/60 = 24,58 Hz. Puncak kelonggaran yang mungkin pada 4× berada sekitar 98,33 Hz; bila analyzer menampilkan sumbu CPM, nilai ekuivalennya sekitar 5.900 CPM. Latihan: berapa 2× dalam Hz? (kunci: 49,17 Hz).</p>
<h4>Batas Cakupan</h4><p>Hitungan tangan memvalidasi frekuensi dan satuan, bukan mekanisme penyebab. Puncak tidak tepat pada kelipatan bisa dipengaruhi fluktuasi kecepatan, resolusi FFT, atau modulasi.</p>
<h4>Keterkaitan</h4><p>Verifikasi angka mengurangi kekeliruan pembacaan; bagian D beralih pada kebiasaan bengkel yang dapat merusak kualitas pengukuran.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Rao, Mechanical Vibrations; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>D. Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kesalahan prosedural saat mengukur mesin dan menilai apakah sinyal 1× benar-benar cukup untuk mendukung dugaan unbalance.</p>
<h4>Poin bahasan</h4><ul><li>Mengukur hanya satu titik atau satu arah dapat menyembunyikan harmonik yang lebih jelas pada lokasi lain.</li><li>Mengubah kecepatan, beban, atau kondisi dudukan di antara pengukuran melemahkan perbandingan tren.</li><li>Memasang sensor pada pelindung tipis atau permukaan kotor dapat menghasilkan data yang tidak mewakili rumah bantalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan prosedur ukur atau interpretasi yang membuat data tidak sebanding atau tidak mewakili kondisi mesin.</p>
<h4>Rumus &amp; prosedur</h4><p>Nilai perubahan relatif: ΔV% = [(V₂ − V₁)/V₁] × 100%. Gunakan hanya jika besaran, titik ukur, arah, dan kondisi operasi sebanding.</p>
<h4>Contoh &amp; latihan</h4><p>Pada motor 1.200 RPM, pembacaan radial berubah dari 2,0 menjadi 2,8 mm/s. ΔV% = [(2,8 − 2,0)/2,0] × 100% = 40%. Kenaikan itu menuntut pemeriksaan, tetapi tidak mengidentifikasi unbalance; inspeksi sambungan dan pengukuran ulang tetap diperlukan. Latihan: jika nilai turun dari 2,0 menjadi 1,6 mm/s, berapa ΔV%? (kunci: −20%).</p>
<h4>Batas Cakupan</h4><p>Persentase perubahan tidak menggantikan evaluasi batas penerimaan mesin. Kelas mesin dan kondisi pemasangan harus dipilih sesuai ruang lingkup standar yang berlaku.</p>
<h4>Keterkaitan</h4><p>Prosedur ukur yang konsisten menjadi masukan keputusan akhir pada bagian E, bukan pengganti pemeriksaan fisik.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>E. Kesalahan Menukar Gejala Kelonggaran dengan Ketidakseimbangan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan keputusan diagnosis yang proporsional terhadap bukti, dengan membedakan kebutuhan inspeksi mekanis dari tindakan koreksi massa.</p>
<h4>Poin bahasan</h4><ul><li>Koreksi unbalance layak dipertimbangkan setelah kondisi dudukan, pengikat, dan komponen terkait dinilai memadai.</li><li>Harmonik banyak, lantai derau meningkat, atau respons yang berubah antarukur memperkuat alasan untuk memeriksa kelonggaran.</li><li>Catat dasar keputusan, ketidakpastian, dan pemeriksaan lanjutan agar kesimpulan dapat ditinjau ulang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan teknis akhir adalah penetapan tindakan diagnosis berdasarkan gabungan pola spektrum, tren, keadaan operasi, dan pemeriksaan lapangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kecepatan getaran RMS total tidak dapat dijumlahkan secara aritmetis dari amplitudo puncak spektrum; untuk komponen sinusoidal tak berkorelasi, V_RMS,total = √(ΣV_RMS,i²).</p>
<h4>Contoh &amp; latihan</h4><p>Dua komponen RMS terpisah, 1× sebesar 2,4 mm/s dan 3× sebesar 1,8 mm/s, memberi gabungan √(2,4² + 1,8²) = 3,0 mm/s bila keduanya tak berkorelasi. Nilai gabungan tidak menentukan penyebab; periksa sambungan sebelum menyeimbangkan. Latihan: berapa gabungan komponen 3 dan 4 mm/s? (kunci: 5 mm/s).</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan bobot koreksi, toleransi desain, atau ambang universal. Kriteria penerimaan harus sesuai mesin, pemasangan, dan ketentuan yang berlaku.</p>
<h4>Keterkaitan</h4><p>Keputusan akhir merangkum pembacaan pola dan pemeriksaan silang tanpa memasuki analisis kegagalan atau desain ulang komponen.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; SKF Handbook; Rao, Mechanical Vibrations.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan mekanisme eksitasi yang dibahas dalam Buku 27 dengan cara membaca bukti getaran untuk diagnosis. Fokusnya ialah pemilihan interpretasi yang dapat dipertanggungjawabkan, bukan perancangan ulang mesin atau penyusunan program pemeliharaan.</p>
<details>
<summary><h3>A. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah pembaca mengubah hubungan mekanis yang mungkin terjadi menjadi diagnosis pasti hanya dari satu puncak spektrum.</p>
<h4>Poin bahasan</h4><ul><li>Puncak pada 1× RPM dapat konsisten dengan unbalance, tetapi juga dipengaruhi kelonggaran, misalignment, respons struktur, atau sumber lain yang berputar.</li><li>Komponen 2× RPM, termasuk arah aksial, mendukung pemeriksaan misalignment; amplitudo dan arah saja belum membuktikannya.</li><li>Harmonik berulang serta kenaikan noise floor mengarahkan pemeriksaan ke mechanical loosening, namun harus dikonfirmasi melalui inspeksi dan pengukuran ulang.</li><li>Bandingkan titik, arah, putaran, beban, dan riwayat tren sebelum menetapkan dugaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pola getaran ialah susunan frekuensi, amplitudo, arah, dan perubahan waktunya yang dipakai sebagai petunjuk, bukan identitas kerusakan yang berdiri sendiri.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi putar f_r = RPM/60. Orde ke-n berada pada f_n = n f_r; relasi ini hanya memetakan lokasi frekuensi, bukan membuktikan penyebabnya.</p>
<h4>Contoh &amp; latihan</h4><p>Poros 1.500 RPM memiliki f_r = 1.500/60 = 25 Hz; puncak 50 Hz adalah 2× dan layak memicu pemeriksaan misalignment, bukan vonis otomatis. Latihan: puncak 75 Hz berada pada orde berapa? (kunci: 3×).</p>
<h4>Batas Cakupan</h4><p>Kecepatan berubah, sensor longgar, pantulan struktur, dan resolusi FFT rendah dapat mengaburkan pola. Ambang penerimaan tidak boleh ditetapkan dari contoh ini.</p>
<h4>Keterkaitan</h4><p>Bagian ini menerjemahkan konsep eksitasi Buku 27 menjadi pemeriksaan silang lapangan, selaras dengan pendekatan pengukuran ISO 13373-3:2015.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 20816-3:2022; Steinberg, Vibration Analysis for Electronic Equipment.</p>
</details>
<details>
<summary><h3>B. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan keputusan praktis tentang kapan pola spektrum cukup kuat untuk mengarahkan pemeriksaan, tanpa melangkah ke desain ulang komponen.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan kecocokan beberapa petunjuk: frekuensi karakteristik, arah respons, kondisi operasi, dan konsistensi antarpengukuran.</li><li>Untuk bantalan gelinding, puncak dekat BPFO, BPFI, BSF, atau FTF merupakan petunjuk awal; sideband dan harmonik dapat memperkuat dugaan.</li><li>Gear mesh fault ditelaah melalui frekuensi mesh dan sideband terkait putaran poros, dengan perhatian pada perubahan tren.</li><li>Keputusan lapangan yang aman ialah mencatat dugaan dan meminta verifikasi yang sesuai, bukan menyatakan komponen pasti gagal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan diagnosis awal adalah pemeringkatan hipotesis berdasarkan bukti terukur yang tersedia, dengan ketidakpastian dicatat secara eksplisit.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi mesh f_m = z f_r, dengan z jumlah gigi dan f_r frekuensi putar poros terkait. Rumus menentukan lokasi nominal, bukan tingkat kerusakan.</p>
<h4>Contoh &amp; latihan</h4><p>Gearbox dengan pinion z = 28 gigi berputar pada 1.500 RPM (f_r = 25,0 Hz) menghasilkan frekuensi jalinan gigi f_m = z × f_r = 28 × 25,0 = 700 Hz. Jika pita samping muncul di 675 Hz dan 725 Hz (jarak 1× f_r), indikasi mengarah pada eksentrisitas pinion. Latihan: hitung f_m untuk roda gigi z = 36 gigi pada 1.200 RPM (kunci: f_r = 20,0 Hz; f_m = 720 Hz).</p>
<h4>Batas Cakupan</h4><p>Keputusan desain akhir berada di luar cakupan bab dan memerlukan data beban, geometri, material, serta analisis rekayasa yang tidak disediakan spektrum saja.</p>
<h4>Keterkaitan</h4><p>Rao membahas respons sistem terhadap eksitasi; bab ini memakai hubungan tersebut untuk menilai petunjuk diagnostik tanpa menghitung ulang desain mesin.</p>
<p><strong>Sumber:</strong> Rao, Mechanical Vibrations; ISO 13373-3:2015; Mobius Institute, materi analisis getaran.</p>
</details>
<details>
<summary><h3>C. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi agar pembaca dapat membandingkan hasil ukur, menghitung frekuensi karakteristik, dan menghindari salah tafsir satuan.</p>
<h4>Poin bahasan</h4><ul><li>f menyatakan frekuensi dalam hertz (Hz), sedangkan RPM menyatakan putaran per menit.</li><li>Akselerasi lazim dinyatakan dalam m/s² atau g; kecepatan getaran dapat ditulis mm/s RMS; perpindahan dapat berupa µm puncak-ke-puncak.</li><li>RMS, puncak, dan puncak-ke-puncak bukan besaran yang dapat dipertukarkan tanpa asumsi bentuk gelombang.</li><li>BPFO, BPFI, BSF, dan FTF masing-masing menandai frekuensi lintasan elemen gelinding luar, lintasan dalam, putaran elemen gelinding, dan sangkar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Orde adalah rasio frekuensi komponen terhadap frekuensi putar acuan; 1× berarti satu siklus komponen per satu putaran acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sinyal sinusoidal, A_RMS = A_puncak/√2 dan A_puncak-ke-puncak = 2A_puncak. Relasi tersebut tidak otomatis berlaku pada sinyal impulsif atau gabungan.</p>
<h4>Contoh &amp; latihan</h4><p>Sinyal sinus dengan kecepatan puncak 2,0 mm/s memiliki nilai RMS 2,0/√2 = 1,41 mm/s. Latihan: berapa puncak-ke-puncak jika amplitudo puncaknya 0,8 mm/s? (kunci: 1,6 mm/s).</p>
<h4>Batas Cakupan</h4><p>Pastikan satuan, jenis detektor, rentang frekuensi, dan orientasi sensor sama sebelum membandingkan tren; angka tanpa metadata dapat menyesatkan.</p>
<h4>Keterkaitan</h4><p>Notasi ini menghubungkan besaran eksitasi Buku 27 dengan format pengukuran yang digunakan dalam evaluasi getaran mesin.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>D. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan persamaan ringkas yang membantu menghubungkan kecepatan poros dengan frekuensi kerusakan bantalan, sekaligus menyatakan prasyarat penggunaannya.</p>
<h4>Poin bahasan</h4><ul><li>Persamaan frekuensi bantalan memakai jumlah elemen gelinding, diameter elemen, diameter pitch, sudut kontak, dan kecepatan poros.</li><li>Nilai katalog merupakan pendekatan; variasi geometri, slip, beban, dan kondisi pemasangan dapat menggeser puncak terukur.</li><li>Gunakan rentang pencarian di sekitar frekuensi hitung, lalu cari harmonik atau modulasi yang mendukung interpretasi.</li><li>Satu puncak yang berdekatan dengan frekuensi teoritis belum cukup untuk memastikan kerusakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Frekuensi karakteristik bantalan adalah laju teoritis kejadian kontak berulang pada geometri bantalan dan kecepatan tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan n elemen, diameter bola d, diameter pitch D, sudut kontak θ, dan f_r poros: BPFO = (n/2)f_r[1−(d/D)cosθ]; BPFI = (n/2)f_r[1+(d/D)cosθ]; BSF = (D/2d)f_r[1−((d/D)cosθ)²]; FTF = (1/2)f_r[1−(d/D)cosθ].</p>
<h4>Contoh &amp; latihan</h4><p>Pada SKF 6205 dan 1.800 RPM, f_r = 30 Hz; nilai acuan yang diberikan ialah BPFO 107,2 Hz, BPFI 162,8 Hz, BSF 69,7 Hz, dan FTF 11,9 Hz. Latihan: berapa FTF acuan tersebut? (kunci: 11,9 Hz).</p>
<h4>Batas Cakupan</h4><p>Perhitungan mengasumsikan geometri diketahui dan putaran stabil; tanpa data internal bantalan, gunakan angka pabrikan atau katalog tepercaya.</p>
<h4>Keterkaitan</h4><p>Persamaan ini mengubah mekanisme kontak dalam Buku 27 menjadi lokasi frekuensi untuk pemeriksaan spektrum, bukan model umur bantalan.</p>
<p><strong>Sumber:</strong> SKF, Rolling Bearings Catalogue/Handbook; ISO 13373-3:2015; Mobius Institute, materi bearing vibration.</p>
</details>
<details>
<summary><h3>E. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberi urutan hitung yang dapat diulang untuk menempatkan komponen spektrum relatif terhadap putaran mesin dan frekuensi bantalan.</p>
<h4>Poin bahasan</h4><ul><li>Catat RPM aktual saat pengukuran, bukan hanya kecepatan nominal pada pelat nama.</li><li>Konversi putaran menjadi Hz, kemudian tentukan orde spektrum dengan membagi frekuensi terukur oleh f_r.</li><li>Untuk bantalan, masukkan parameter geometri serta sudut kontak ke persamaan atau cocokkan katalog bantalan.</li><li>Bandingkan hasil hitung dengan spektrum dan tren pada kondisi operasi yang sebanding.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Orde terukur adalah frekuensi puncak yang diamati dibagi frekuensi putar aktual; hasilnya tidak berdimensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung: f_r = RPM/60; O = f_p/f_r; selisih relatif = |f_p−f_c|/f_c × 100%, dengan f_p puncak terukur dan f_c frekuensi karakteristik hitung.</p>
<h4>Contoh &amp; latihan</h4><p>SKF 6312 pada 1.800 RPM memiliki f_r = 30 Hz; acuan BPFO 91,9 Hz memberi orde 91,9/30 = 3,06×. Latihan: hitung orde BPFI 148,1 Hz pada putaran sama. (kunci: 4,94×, dibulatkan).</p>
<h4>Batas Cakupan</h4><p>Selisih relatif bukan kriteria universal lulus-gagal. Resolusi spektrum, variasi putaran, slip, dan ketidakpastian sensor wajib dipertimbangkan.</p>
<h4>Keterkaitan</h4><p>Urutan ini menerapkan mekanisme eksitasi pada pembacaan praktis, tanpa mengulang pembahasan kurva resonansi yang ditempatkan di Buku 27.</p>
<p><strong>Sumber:</strong> SKF Handbook; ISO 13373-3:2015; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>F. Hubungan Mekanisme Eksitasi Buku 27 dengan Pola Baca Diagnosis Buku Ini: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membantu pembaca memakai tabel karakteristik dan grafik tren secara kritis, khususnya ketika data lapangan tidak tepat sama dengan nilai rujukan.</p>
<h4>Poin bahasan</h4><ul><li>Tabel bantalan memberi frekuensi nominal menurut tipe dan kecepatan; periksa nomor bantalan serta basis RPM sebelum membandingkan.</li><li>Grafik tren menunjukkan perubahan amplitudo terhadap waktu, tetapi lonjakan dapat berasal dari perubahan beban, sensor, atau prosedur ukur.</li><li>Spektrum memperlihatkan sebaran amplitudo terhadap frekuensi; perhatikan skala linear atau logaritmik dan satuan sumbu.</li><li>Standar evaluasi getaran memiliki ruang lingkup dan kategori mesin tertentu; pilih bagian yang cocok dengan mesin dan kondisi pengukuran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Grafik tren adalah deret nilai ukur berurutan pada titik dan kondisi yang sebanding, digunakan untuk mengamati perubahan, bukan menetapkan sebab tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Kemiringan tren sederhana m = (A₂−A₁)/(t₂−t₁), dengan amplitudo A dan selang waktu t. Satuan m mengikuti satuan amplitudo per satuan waktu.</p>
<h4>Contoh &amp; latihan</h4><p>Data tren pompa mencatat kenaikan kecepatan getaran dari A₁ = 1,4 mm/s RMS menjadi A₂ = 2,6 mm/s RMS dalam Δt = 30 hari, sehingga kemiringan tren m = (2,6 - 1,4) / 30 = 0,04 mm/s per hari. Bila laju bertahan, ambang Zona C (4,5 mm/s) tercapai sekitar 47,5 hari lagi. Latihan: hitung m jika A naik dari 2,0 mm/s ke 3,5 mm/s dalam 25 hari (kunci: 0,06 mm/s per hari).</p>
<h4>Batas Cakupan</h4><p>Jangan menyamakan batas zona standar dengan diagnosis kerusakan; pemasangan, fondasi, lokasi sensor, dan ketentuan edisi standar memengaruhi interpretasi.</p>
<h4>Keterkaitan</h4><p>Pembacaan rujukan melengkapi pengenalan pola dari Buku 27 dengan disiplin membandingkan data, tetapi tidak menggantikan inspeksi lapangan.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; SKF Handbook; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan pembacaan spektrum, perbandingan tren, dan keputusan tindak lanjut melalui tiga kasus mesin yang berbeda. Angka contoh bersifat diagnostik; keputusan lapangan tetap memerlukan pemeriksaan kondisi operasi, mutu pengukuran, serta batas yang berlaku bagi mesin terkait.</p>
<details>
<summary><h3>A. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan kerangka hitung ringkas untuk membandingkan pola getaran pada tiga mesin tanpa menganggap satu puncak sebagai bukti tunggal kerusakan.</p>
<h4>Poin bahasan</h4><ul><li>Kasus pertama ialah pompa 1.480 RPM dengan komponen radial dominan 1× putaran, konsisten dengan dugaan unbalance.</li><li>Kasus kedua ialah motor 1.800 RPM dengan kenaikan 2× dan getaran aksial, yang mengarahkan pemeriksaan pada misalignment.</li><li>Kasus ketiga ialah kipas 1.200 RPM dengan harmonik berderet dan noise floor meningkat; kelonggaran mekanis menjadi hipotesis, bukan kepastian.</li><li>Bandingkan titik ukur, arah, kondisi beban, dan riwayat tren sebelum memilih tindakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Frekuensi orde ke-n adalah kelipatan frekuensi putar poros; fₙ = n × RPM/60. Orde mengacu pada putaran aktual, bukan frekuensi listrik.</p>
<h4>Rumus &amp; prosedur</h4><p>f₁ = N/60; f₂ = 2N/60. Rasio puncak R₂₁ = A₂/A₁ hanya bermakna bila amplitudo diambil dengan satuan, rentang, dan kondisi pengukuran yang sebanding.</p>
<h4>Contoh &amp; latihan</h4><p>Pompa 1.480 RPM memiliki f₁ = 1.480/60 = 24,67 Hz; puncak 1× sebesar 3,2 mm/s RMS dan 2× sebesar 0,8 mm/s RMS memberi R₂₁ = 0,25. Latihan: berapa f₂ pada 1.480 RPM? (kunci: 49,33 Hz).</p>
<h4>Batas Cakupan</h4><p>Asumsi putaran relatif stabil dan sensor terpasang baik. Nilai amplitudo sendiri tidak menetapkan penyebab maupun tingkat bahaya; kategori ISO 20816-3:2022 bergantung pada kelas mesin, daya, fondasi, dan lokasi ukur.</p>
<h4>Keterkaitan</h4><p>Gunakan kerangka ini sebagai penyaring diagnosis sebelum pemeriksaan terarah, bukan sebagai pengganti evaluasi mekanis atau pembahasan mekanisme eksitasi dan resonansi.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Mobius Institute, materi analisis getaran.</p>
</details>
<details>
<summary><h3>B. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menuntun pembaca dari data mentah ke hipotesis kerja secara tertib, termasuk perhitungan frekuensi bantalan dan pemeriksaan konsistensinya.</p>
<h4>Poin bahasan</h4><ul><li>Catat RPM, beban, titik sensor, arah ukur, satuan, dan jenis deteksi sebelum membandingkan spektrum.</li><li>Hitung frekuensi putar, lalu tandai orde 1×, 2×, serta harmonik yang tampak.</li><li>Untuk bantalan, cocokkan puncak dan sideband dengan frekuensi karakteristik berdasarkan geometri bantalan; variasi slip dapat menggeser puncak.</li><li>Nilai tren dan sinyal waktu sebelum mengusulkan inspeksi atau penghentian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Frekuensi karakteristik bantalan adalah frekuensi kinematik perkiraan cacat elemen atau lintasan, bukan frekuensi yang wajib muncul tepat tanpa variasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk SKF 6205 pada 1.800 RPM: fᵣ = 30 Hz; BPFO = 107,2 Hz, BPFI = 162,8 Hz, BSF = 69,7 Hz, FTF = 11,9 Hz. Untuk SKF 6312 pada putaran sama: 91,9; 148,1; 60,6; 11,5 Hz, masing-masing.</p>
<h4>Contoh &amp; latihan</h4><p>Bantalan SKF 6308 (N = 8, B_d = 15,081 mm, P_d = 65,0 mm, β = 0°) berputar pada 1.480 RPM (f_r = 24,67 Hz) menghasilkan BPFO = (8/2)×24,67×(1 - 15,081/65,0) = 75,8 Hz dan BPFI = 121,6 Hz. Spektrum dengan puncak kuat di 75,8 Hz dan harmoniknya (151,6 Hz) mengonfirmasi cacat lintasan luar. Latihan: hitung BPFO + BPFI untuk SKF 6308 pada 1.480 RPM (kunci: 8 × 24,67 = 197,4 Hz).</p>
<h4>Batas Cakupan</h4><p>Nilai katalog frekuensi dapat berbeda akibat toleransi geometri, beban, slip, dan akuisisi. Analisis envelope memerlukan konfigurasi sensor serta filter yang sesuai; hindari menyamakan hasilnya dengan spektrum kecepatan biasa.</p>
<h4>Keterkaitan</h4><p>Setelah hitungan, konfirmasikan pada tren, bunyi, temperatur, pelumasan, dan pemeriksaan fisik. Prioritasnya ialah menguji dugaan, bukan menetapkan komponen pengganti secara otomatis.</p>
<p><strong>Sumber:</strong> SKF, rolling bearings frequency data dan handbook; ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>C. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih interpretasi tampilan spektrum dan tren dengan membedakan petunjuk frekuensi, amplitudo, serta perubahan terhadap waktu.</p>
<h4>Poin bahasan</h4><ul><li>Pada kompresor 1.500 RPM, puncak sempit di 25 Hz dan kelipatannya dibaca sebagai pola orde, bukan langsung sebagai nama kerusakan.</li><li>Pada motor 1.800 RPM, komponen 60 Hz dan sideband perlu ditafsirkan bersama kecepatan poros; frekuensi listrik tidak otomatis merupakan cacat mekanis.</li><li>Grafik tren yang meningkat pada titik dan kondisi sama lebih kuat sebagai tanda perubahan daripada satu pembacaan terisolasi.</li><li>Label sumbu, resolusi FFT, averaging, dan skala vertikal menentukan apa yang dapat dibandingkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Spektrum menampilkan amplitudo terhadap frekuensi, sementara tren memetakan ukuran getaran terhadap waktu atau kondisi operasi. Keduanya menjawab pertanyaan berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Resolusi frekuensi FFT, Δf = fₛ/Nₛ, dengan fₛ sebagai laju sampling dan Nₛ jumlah sampel. Jumlah garis spektrum pada rentang F ialah sekitar F/Δf.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan fₛ = 2.560 Hz dan Nₛ = 4.096 sampel, Δf = 2.560/4.096 = 0,625 Hz. Rentang 0-200 Hz memuat sekitar 320 interval. Latihan: pada rentang yang sama, berapa interval jika Δf = 1 Hz? (kunci: 200).</p>
<h4>Batas Cakupan</h4><p>Resolusi rapat tidak menjamin diagnosis tepat jika ada kebocoran spektral, aliasing, perubahan RPM, atau pemasangan sensor yang tidak konsisten. Grafik standar bukan batas universal untuk seluruh mesin.</p>
<h4>Keterkaitan</h4><p>ISO 13373-3 memberi panduan pemrosesan dan interpretasi data getaran. Kaitkan pola dengan kondisi operasi serta kriteria mesin yang sesuai sebelum mengubah status operasional.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 20816-3:2022; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>D. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan hasil pengukuran dalam konteks batas evaluasi dan ketidakpastian, tanpa mengubah angka ambang menjadi jaminan keselamatan.</p>
<h4>Poin bahasan</h4><ul><li>Pada pompa 2.900 RPM, evaluasi kecepatan getaran RMS memerlukan kelompok mesin dan jenis fondasi yang benar.</li><li>Pisahkan alarm berbasis kondisi dari batas penerimaan standar; keduanya tidak selalu identik.</li><li>Sediakan margin keputusan untuk ketidakpastian alat, variasi beban, dan perubahan pengukuran.</li><li>Jika tren melonjak atau muncul gejala proses berbahaya, ikuti prosedur keselamatan fasilitas meskipun angka belum melampaui ambang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan ialah rasio kapasitas terhadap tuntutan dalam konteks desain; untuk diagnosis getaran lapangan, istilah yang lebih tepat sering berupa margin terhadap batas evaluasi dan ketidakpastian ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>Margin relatif M = (L − V)/L × 100%, dengan L batas pembanding dan V hasil ukur, hanya bila keduanya memakai besaran serta kondisi yang sepadan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika batas evaluasi yang relevan 4,5 mm/s RMS dan hasil pompa 3,6 mm/s RMS, M = (4,5 − 3,6)/4,5 × 100% = 20%. Latihan: berapa marginnya saat V = 4,05 mm/s? (kunci: 10%).</p>
<h4>Batas Cakupan</h4><p>Angka 4,5 mm/s di atas hanya ilustrasi hitung, bukan ambang universal. ISO 20816-3:2022 membedakan kategori mesin dan kondisi pemasangan; batas standar tidak menggantikan kebijakan risiko atau petunjuk pabrikan.</p>
<h4>Keterkaitan</h4><p>Dokumentasikan kelas mesin, posisi ukur, parameter, beban, dan metode pengambilan agar penilaian dapat diaudit. Faktor koreksi tanpa dasar tertulis justru mengaburkan keputusan.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; panduan pengukuran getaran pabrikan mesin.</p>
</details>
<details>
<summary><h3>E. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan pola spektrum dengan konsekuensi operasional yang mungkin terjadi serta tindakan verifikasi yang proporsional.</p>
<h4>Poin bahasan</h4><ul><li>Kipas 1.200 RPM dengan harmonik banyak dapat menunjukkan kelonggaran; inspeksi kekencangan, dudukan, dan sambungan menjadi langkah konfirmasi.</li><li>Motor dengan 2× dominan dan respons aksial mengarahkan pemeriksaan alignment, tetapi distorsi poros atau gaya pipa dapat memberi pola serupa.</li><li>Puncak bantalan yang tumbuh bersama impuls dan noise dapat mendahului kerusakan lanjut; periksa pelumasan dan kondisi operasi.</li><li>Gear mesh dengan sideband atau harmonik berubah menuntut pemeriksaan beban, gigi, dan pemasangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal yang dicegah di sini berarti perkembangan kerusakan atau gangguan fungsi yang dapat dikurangi melalui deteksi dan pemeriksaan dini; spektrum tidak menetapkan akar penyebab secara tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi mesh gigi fₘ = Z × fᵣ, dengan Z jumlah gigi yang berpasangan dan fᵣ kecepatan rotasi roda gigi dalam putaran per detik.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan roda dengan Z = 24 pada poros 1.500 RPM memiliki fᵣ = 25 Hz dan fₘ = 24 × 25 = 600 Hz. Sideband berjarak 25 Hz dapat mengindikasikan modulasi terkait poros. Latihan: berapa fₘ untuk Z = 30 pada 25 Hz? (kunci: 750 Hz).</p>
<h4>Batas Cakupan</h4><p>Satu spektrum tidak membuktikan retak gigi, kerusakan bantalan, atau kelonggaran. Pemeriksaan langsung dan data proses diperlukan; hentikan mesin hanya menurut prosedur keselamatan dan penilaian personel berwenang.</p>
<h4>Keterkaitan</h4><p>Arahkan keputusan pada inspeksi terfokus, koreksi kondisi terkonfirmasi, lalu pengukuran ulang. Bab ini tidak menyusun program pemeliharaan atau analisis FMEA.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Handbook; Rao, Mechanical Vibrations; Mobius Institute, materi diagnosis mesin.</p>
</details>
<details>
<summary><h3>F. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan cara menggunakan katalog sebagai sumber verifikasi identitas dan data komponen saat temuan getaran memerlukan pemeriksaan lanjutan.</p>
<h4>Poin bahasan</h4><ul><li>Pada motor dengan dugaan kerusakan bantalan, pastikan kode lengkap, varian clearance, seal, dan dimensi sebelum membandingkan frekuensi katalog.</li><li>Cocokkan katalog roda gigi dengan jumlah gigi, rasio, kecepatan, dan konfigurasi pasangan yang benar.</li><li>Untuk elemen dudukan atau kopling, gunakan daftar komponen mesin dan revisi katalog yang sesuai nomor seri.</li><li>Frekuensi karakteristik yang cocok membantu penyaringan, tetapi bukan bukti tunggal untuk membeli komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Katalog pabrikan adalah dokumen teknis berisi identitas, dimensi, kapasitas, dan data aplikasi produk; pemilihannya untuk diagnosis berarti memeriksa kecocokan data, bukan merancang ulang mesin.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bantalan, skala frekuensi karakteristik berubah sebanding dengan frekuensi putar: f_c,baru ≈ f_c,ref × (N_baru/N_ref), selama geometri dan model kinematik tetap sama.</p>
<h4>Contoh &amp; latihan</h4><p>SKF 6205 pada 1.800 RPM memiliki FTF 11,9 Hz. Pada 900 RPM, estimasi proporsionalnya 11,9 × 900/1.800 = 5,95 Hz. Latihan: berapa perkiraan BPFO jika nilai acuan 107,2 Hz pada 900 RPM? (kunci: 53,6 Hz).</p>
<h4>Batas Cakupan</h4><p>Jangan menerapkan angka SKF 6205 pada bantalan lain hanya karena dimensinya tampak serupa. Variasi internal, pemasangan, slip, dan sumber katalog memengaruhi hasil; konfirmasikan kode aktual pada komponen.</p>
<h4>Keterkaitan</h4><p>Catat nomor katalog serta revisi dokumen dalam laporan pemeriksaan agar pembandingan dapat diulang. Pengadaan dan keputusan penggantian mengikuti otorisasi fasilitas, bukan pembacaan spektrum semata.</p>
<p><strong>Sumber:</strong> SKF rolling bearings catalogue dan handbook; ISO 13373-3:2015; dokumentasi pabrikan mesin terkait.</p>
</details>
<details>
<summary><h3>G. Studi Penutup: Tiga Mesin, Tiga Pola Spektrum, Tiga Keputusan Perbaikan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan keputusan diagnosis tidak bergantung pada satu perhitungan atau satu keluaran perangkat lunak.</p>
<h4>Poin bahasan</h4><ul><li>Hitung ulang orde dari RPM yang tercatat, lalu cocokkan posisi puncak dengan garis spektrum dan kursor perangkat lunak.</li><li>Bandingkan pengukuran horizontal, vertikal, dan aksial pada titik yang sama untuk mencari konsistensi pola.</li><li>Uji hipotesis alternatif, seperti sumber listrik, resonansi struktur, perubahan beban, atau kesalahan pemasangan sensor.</li><li>Periksa tren sebelumnya dan ulangi pengukuran setelah kondisi operasi stabil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah validasi hasil dengan metode independen, misalnya hitungan manual, data spektrum, kanal arah lain, dan pengukuran berulang.</p>
<h4>Rumus &amp; prosedur</h4><p>Galat relatif e = |f_ukur − f_hitung|/f_hitung × 100%. Gunakan toleransi yang ditetapkan metode dan kondisi alat; rumus ini bukan batas diagnosis kerusakan.</p>
<h4>Contoh &amp; latihan</h4><p>Poros pada 1.500 RPM memberi f₁ hitung = 25 Hz. Jika puncak terbaca 25,4 Hz, e = |25,4 − 25|/25 × 100% = 1,6%. Latihan: hitung galat untuk puncak 24,5 Hz terhadap 25 Hz. (kunci: 2%).</p>
<h4>Batas Cakupan</h4><p>Selisih kecil tidak membuktikan unbalance, dan selisih besar dapat berasal dari RPM yang berubah atau resolusi terbatas. Pastikan unit, sensor, sampling, dan kondisi beban sebelum menyimpulkan.</p>
<h4>Keterkaitan</h4><p>Dokumentasikan data yang mendukung maupun yang bertentangan dengan dugaan. Jika bukti belum cukup, nyatakan diagnosis sebagai sementara dan tentukan pemeriksaan berikutnya bersama personel kompeten.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Rao, Mechanical Vibrations; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca menghitung frekuensi karakteristik bantalan dari geometri dan putaran, lalu menilai kecocokan hasil dengan data getaran. Nilai frekuensi membantu membentuk hipotesis diagnosis, tetapi tidak dengan sendirinya membuktikan kerusakan atau menetapkan batas keselamatan mesin.</p>
<details>
<summary><h3>A. Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas penggunaan hasil hitung sebagai acuan pencarian puncak spektrum, bukan sebagai ambang aman operasi.</p>
<h4>Poin bahasan</h4><ul><li>Frekuensi cacat merupakan perkiraan kinematik berdasarkan geometri bantalan dan kecepatan poros.</li><li>Perubahan beban, slip, toleransi dimensi, dan resolusi FFT dapat menggeser puncak terukur.</li><li>Tidak ada faktor keamanan universal yang mengubah frekuensi hitung menjadi batas aman getaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan dalam latihan ini adalah margin evaluasi terhadap ketidakpastian pengukuran dan variasi operasi, bukan faktor desain kekuatan komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk cincin luar, BPFO = (Z/2) fr [1 − (d/D) cos α]. Bandingkan frekuensi terukur fm dengan nilai hitung fc menggunakan δ = |fm − fc|/fc × 100%.</p>
<h4>Contoh &amp; latihan</h4><p>SKF 6205 pada 1.800 RPM memiliki fr = 30 Hz dan BPFO acuan 107,2 Hz. Bila puncak muncul pada 109,0 Hz, selisih relatifnya 1,68%; nilai ini layak ditinjau bersama resolusi spektrum dan kondisi operasi, bukan dinyatakan aman otomatis. Latihan: berapa BPFO untuk acuan yang sama jika putaran turun ke 1.500 RPM? (kunci: 89,3 Hz, dengan asumsi geometri dan rasio tetap).</p>
<h4>Batas Cakupan</h4><p>Toleransi pencocokan harus ditentukan menurut mutu data, perubahan putaran, dan metode pengukuran; jangan memakai δ sebagai kriteria penerimaan mesin.</p>
<h4>Keterkaitan</h4><p>Gunakan nilai ini untuk menandai kandidat frekuensi pada spektrum, kemudian periksa harmonik, pita sisi, tren, serta kondisi operasi.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; SKF Bearing Maintenance Handbook.</p>
</details>
<details>
<summary><h3>B. Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan frekuensi karakteristik dengan lokasi cacat yang mungkin, tanpa menyamakan puncak tunggal dengan vonis kerusakan.</p>
<h4>Poin bahasan</h4><ul><li>BPFO berkaitan dengan lintasan elemen gelinding pada cincin luar; BPFI terkait cincin dalam.</li><li>BSF menunjukkan laju putar elemen gelinding, sedangkan FTF berhubungan dengan sangkar.</li><li>Modulasi beban dapat menghasilkan harmonik dan pita sisi di sekitar frekuensi utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal bantalan adalah kerusakan lokal atau menyebar pada lintasan, elemen gelinding, atau sangkar yang dapat menimbulkan respons periodik.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan fr sebagai frekuensi poros, rasio geometri q = d/D dan sudut kontak α, frekuensi cincin dalam dihitung BPFI = (Z/2) fr (1 + q cos α).</p>
<h4>Contoh &amp; latihan</h4><p>Pada SKF 6312 yang berputar 1.800 RPM, acuan BPFI ialah 148,1 Hz. Puncak dekat nilai tersebut beserta pita sisi berjarak 30 Hz dapat mendukung dugaan cacat cincin dalam, terutama bila konsisten pada pengukuran berulang. Latihan: komponen apa yang diindikasikan oleh FTF 11,5 Hz pada bantalan ini? (kunci: sangkar).</p>
<h4>Batas Cakupan</h4><p>Frekuensi karakteristik tidak menentukan tingkat keparahan secara langsung. Resonansi struktur, pelumasan, beban, dan jalur transmisi dapat mengubah amplitudo yang terukur.</p>
<h4>Keterkaitan</h4><p>Pisahkan dugaan lokasi cacat dari penilaian kondisi; konfirmasi melalui tren, pengukuran yang dapat diulang, dan inspeksi yang sesuai prosedur kerja.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Rolling Bearings Catalogue; Mobius Institute, materi analisis bantalan.</p>
</details>
<details>
<summary><h3>C. Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pengambilan parameter bantalan dari katalog sebelum menghitung frekuensi karakteristik untuk pembandingan spektrum.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan kode lengkap dan varian bantalan cocok; akhiran produk dapat menandai perubahan konstruksi.</li><li>Ambil jumlah elemen gelinding, diameter elemen, diameter pitch, serta sudut kontak bila tersedia.</li><li>Gunakan data pabrikan yang sesuai dengan seri, bukan dimensi perkiraan dari pengukuran luar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data katalog adalah parameter nominal yang diterbitkan produsen untuk identifikasi dan pemilihan bantalan; nilai kinematik dapat berbeda antarvarian.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk lintasan cincin luar, rasio c = (d/D) cos α memberi BPFO = (Z fr/2)(1 − c). Masukkan fr dalam Hz agar hasil juga berupa Hz.</p>
<h4>Contoh &amp; latihan</h4><p>Katalog SKF mencantumkan nilai acuan SKF 6205 pada 1.800 RPM sebesar BPFO 107,2 Hz, BPFI 162,8 Hz, BSF 69,7 Hz, dan FTF 11,9 Hz. Pakailah angka khusus model tersebut saat tersedia, alih-alih mengasumsikan geometri generik. Latihan: frekuensi mana yang dipakai untuk menelusuri lintasan cincin luar? (kunci: BPFO 107,2 Hz).</p>
<h4>Batas Cakupan</h4><p>Jangan memindahkan tabel frekuensi dari merek atau tipe bantalan lain hanya karena ukuran porosnya sama. Kode tidak lengkap membatasi kepastian identifikasi.</p>
<h4>Keterkaitan</h4><p>Setelah varian terverifikasi, catat putaran aktual saat pengukuran agar perbandingan tidak mengandalkan kecepatan nominal semata.</p>
<p><strong>Sumber:</strong> SKF Rolling Bearings Catalogue; SKF Bearing Maintenance Handbook; ISO 13373-3:2015.</p>
</details>
<details>
<summary><h3>D. Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan hasil perhitungan independen dengan data referensi agar salah satuan atau salah masukan cepat ditemukan.</p>
<h4>Poin bahasan</h4><ul><li>Konversi RPM menjadi putaran per detik sebelum menerapkan relasi frekuensi.</li><li>Periksa bahwa frekuensi cacat berubah sebanding dengan perubahan kecepatan poros.</li><li>Bandingkan beberapa komponen sekaligus, bukan hanya satu hasil yang kebetulan cocok.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi hasil melalui jalur kedua, misalnya hitungan geometri manual dibanding nilai tabel produsen atau perangkat analisis.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk elemen gelinding, tulis r = d/D; BSF = (D/2d) fr [1 − r² cos² α]. Pastikan sudut dinyatakan dalam satuan yang dikenali kalkulator.</p>
<h4>Contoh &amp; latihan</h4><p>SKF 6205 pada 30 Hz memiliki BSF acuan 69,7 Hz. Bila putaran aktual naik 10% menjadi 1.980 RPM, perkiraan proporsionalnya 69,7 × 1,10 = 76,67 Hz; perbedaan lebih besar menuntut pemeriksaan ulang masukan atau identitas bantalan. Latihan: berapa FTF hasil skala yang sama dari 11,9 Hz? (kunci: 13,09 Hz).</p>
<h4>Batas Cakupan</h4><p>Penskalaan linear mengandaikan geometri tetap dan perbandingan pada kondisi kinematik sebanding; slip serta variasi beban dapat menghasilkan penyimpangan.</p>
<h4>Keterkaitan</h4><p>Simpan parameter, satuan, kecepatan, dan sumber angka bersama hasil supaya peninjau lain dapat mereproduksi hitungan.</p>
<p><strong>Sumber:</strong> SKF Rolling Bearings Catalogue; ISO 13373-3:2015; Rao, Mechanical Vibrations.</p>
</details>
<details>
<summary><h3>E. Latihan Menghitung Frekuensi Cacat Bantalan dari Data Geometri dan Putaran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah salah tafsir akibat pencatatan putaran, identifikasi bantalan, dan pembacaan puncak yang tidak konsisten.</p>
<h4>Poin bahasan</h4><ul><li>RPM yang tertukar dengan Hz menghasilkan kesalahan skala besar pada seluruh hasil.</li><li>Salah mengidentifikasi diameter pitch atau jumlah elemen menggeser frekuensi prediksi.</li><li>Puncak listrik, resonansi, atau sumber mesin lain dapat menyerupai komponen bantalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan ialah kekeliruan pada data masukan, satuan, metode ukur, atau interpretasi yang membuat pencocokan spektrum tidak dapat dipercaya.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi dasar putaran ialah fr = N/60; untuk FTF, gunakan FTF = (fr/2)[1 − (d/D) cos α]. Pastikan seluruh dimensi memakai satuan seragam sebelum membentuk rasio.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk SKF 6312 pada 1.800 RPM, FTF acuan adalah 11,5 Hz. Jika operator memasukkan 1.800 sebagai Hz, hasil akan meleset dengan faktor 60; koreksinya memakai 30 Hz sebagai fr. Latihan: berapa putaran per detik pada 1.200 RPM? (kunci: 20 Hz).</p>
<h4>Batas Cakupan</h4><p>Puncak yang berimpit dengan frekuensi hitung belum cukup untuk menyatakan bantalan rusak. Periksa kualitas sensor, pemasangan, spektrum, tren, dan keadaan mesin.</p>
<h4>Keterkaitan</h4><p>Catat titik ukur, arah sensor, beban, serta putaran aktual; batas diagnosis lapangan tetap memerlukan bukti yang konsisten dan kompetensi teknisi.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Piotrowski, Shaft Alignment Handbook.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengenali indikasi getaran yang berkaitan dengan gaya elektromagnetik motor dan membandingkannya secara awal dengan pola mekanis. Pembacaan spektrum perlu dikonfirmasi melalui pemeriksaan operasi dan pengukuran silang; satu puncak saja tidak menetapkan penyebab.</p>
<details>
<summary><h3>A. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji apakah puncak spektrum motor lebih konsisten dengan frekuensi listrik atau dengan kelipatan putaran poros.</p>
<h4>Poin bahasan</h4><ul><li>Catat frekuensi suplai dan putaran aktual sebelum menafsirkan spektrum.</li><li>Pada suplai 50 Hz, gaya elektromagnetik dapat menghasilkan komponen dua kali frekuensi suplai, yaitu 100 Hz; kemunculannya tidak otomatis membuktikan kerusakan listrik.</li><li>Bandingkan puncak tersebut dengan 1× dan 2× RPM serta arah pengukuran radial dan aksial.</li><li>Gunakan perubahan beban atau pemeriksaan arus sebagai bukti silang, bukan sebagai pengganti inspeksi mekanis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Getaran elektrikal di sini berarti respons mekanis yang terkait eksitasi elektromagnetik motor, bukan ukuran langsung kondisi arus atau isolasi.</p>
<h4>Rumus &amp; prosedur</h4><p>f_rot = RPM/60; f_2L = 2f_line. Selisih relatif = |f_puncak − f_teori|/f_teori × 100%.</p>
<h4>Contoh &amp; latihan</h4><p>Motor 1.480 RPM memiliki f_rot = 1.480/60 = 24,67 Hz dan 2×RPM = 49,33 Hz. Suplai 50 Hz memberi f_2L = 100 Hz. Puncak terukur 99,6 Hz berjarak 0,4% dari f_2L, sehingga layak diperiksa sebagai indikasi elektrikal, tetapi belum konklusif. Latihan: berapa 1×RPM motor 1.500 RPM? (kunci: 25 Hz).</p>
<h4>Batas Cakupan</h4><p>Kedekatan frekuensi tidak menyingkirkan resonansi, kesalahan sensor, atau sumber mekanis lain. Frekuensi suplai dan putaran harus diukur pada kondisi yang sama.</p>
<h4>Keterkaitan</h4><p>Pembacaan ini melengkapi diagnosis unbalance, misalignment, kelonggaran, bantalan, dan roda gigi; mekanisme eksitasi serta resonansi bukan pokok bab ini.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015 untuk interpretasi data getaran; ISO 20816-3:2022 untuk evaluasi getaran mesin dalam ruang lingkupnya; Mobius Institute, materi analisis spektrum.</p>
</details>
<details>
<summary><h3>B. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi salah diagnosis saat teknisi menemukan puncak yang berdekatan dengan frekuensi listrik atau putaran.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyebut setiap puncak 100 Hz pada sistem 50 Hz sebagai kerusakan elektromagnetik.</li><li>Hindari membandingkan data sebelum dan sesudah perbaikan jika titik, arah, pemasangan sensor, atau beban berbeda.</li><li>Periksa kekencangan dudukan sensor dan kondisi fondasi; distorsi pemasangan dapat mengubah spektrum.</li><li>Bedakan frekuensi tetap terhadap suplai dari komponen yang mengikuti RPM saat kecepatan berubah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan ialah kesimpulan sebab-akibat yang dibuat tanpa mencocokkan kondisi operasi, frekuensi acuan, dan bukti pemeriksaan silang.</p>
<h4>Rumus &amp; prosedur</h4><p>f_1× = n/60; f_2× = 2n/60. Perbandingan praktis: r = f_puncak/f_acuan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada motor 2.940 RPM, 1×RPM = 49 Hz dan 2×RPM = 98 Hz. Puncak 98 Hz dapat berimpit dengan komponen mekanis 2×RPM, sedangkan suplai 50 Hz memiliki 2f_line = 100 Hz. Selisih terhadap 98 Hz sekitar 2,0%, sehingga resolusi spektrum dan kestabilan kecepatan menentukan apakah keduanya dapat dibedakan. Latihan: berapa 2×RPM pada 1.470 RPM? (kunci: 49 Hz).</p>
<h4>Batas Cakupan</h4><p>Perubahan amplitudo setelah motor dimatikan dapat membantu, tetapi penghentian tidak terkendali mengubah RPM dan kondisi beban. Jangan mengandalkan satu uji lapangan sebagai bukti tunggal.</p>
<h4>Keterkaitan</h4><p>Kehati-hatian ini menjaga agar indikasi elektrikal tidak tertukar dengan misalignment atau kelonggaran yang juga dapat menghasilkan harmonik.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015, panduan pengukuran dan interpretasi; Piotrowski, Vibration Analysis untuk aplikasi pemantauan mesin.</p>
</details>
<details>
<summary><h3>C. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan keputusan diagnosis awal yang proporsional dengan kekuatan bukti, tanpa melompat ke perubahan desain komponen.</p>
<h4>Poin bahasan</h4><ul><li>Klasifikasikan temuan sebagai indikasi elektrikal, mekanis, campuran, atau belum terbedakan.</li><li>Utamakan pengukuran ulang pada beban dan titik yang terdokumentasi sebelum menetapkan tindakan.</li><li>Jika komponen mengikuti frekuensi suplai saat RPM berubah, prioritaskan pemeriksaan sisi elektrikal bersama personel berwenang.</li><li>Jika puncak mengikuti putaran, periksa kemungkinan sumber mekanis dan kondisi kopling atau dudukan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan diagnosis awal adalah pemilihan jalur verifikasi berikutnya, bukan penetapan akar penyebab atau persetujuan desain ulang.</p>
<h4>Rumus &amp; prosedur</h4><p>Indeks perubahan amplitudo: ΔA% = (A_2 − A_1)/A_1 × 100%, dengan titik ukur dan konfigurasi sensor tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Puncak 100 Hz turun dari 3,0 menjadi 1,8 mm/s setelah kondisi beban berubah. ΔA = (1,8 − 3,0)/3,0 × 100% = −40%. Penurunan ini mendukung sensitivitas terhadap kondisi operasi, tetapi tidak membuktikan penyebab elektromagnetik karena beban juga dapat mengubah respons mekanis. Latihan: jika amplitudo naik dari 2,0 menjadi 2,5 mm/s, berapa ΔA? (kunci: 25%).</p>
<h4>Batas Cakupan</h4><p>Nilai amplitudo tidak mengidentifikasi komponen rusak secara mandiri. Penerimaan getaran mengikuti konteks mesin dan standar yang berlaku, bukan ambang umum yang diterapkan ke semua motor.</p>
<h4>Keterkaitan</h4><p>Keputusan tetap berada dalam diagnosis kondisi; program predictive maintenance, FMEA, dan rancangan ulang berada di luar cakupan buku ini.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022 untuk evaluasi getaran mesin tertentu; ISO 13373-3:2015 untuk diagnosis getaran mesin.</p>
</details>
<details>
<summary><h3>D. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyamakan penulisan besaran agar pembaca dapat membandingkan hasil hitung, spektrum, dan catatan lapangan.</p>
<h4>Poin bahasan</h4><ul><li>n menyatakan kecepatan poros dalam RPM; f_rot menyatakan frekuensi putaran dalam Hz.</li><li>f_line adalah frekuensi suplai, sedangkan f_2L adalah dua kali frekuensi suplai.</li><li>A dapat berarti amplitudo getaran; laporan harus menyebut apakah nilainya RMS, puncak, atau puncak-ke-puncak.</li><li>Arah radial horizontal, radial vertikal, dan aksial perlu ditandai terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hz berarti siklus per detik. mm/s lazim dipakai untuk kecepatan getaran, sedangkan m/s² menyatakan percepatan; besaran-besaran tersebut tidak dapat dipertukarkan tanpa konversi berbasis frekuensi.</p>
<h4>Rumus &amp; prosedur</h4><p>f_rot = n/60; ω = 2πf_rot, dengan ω dalam rad/s.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk poros 1.200 RPM, f_rot = 1.200/60 = 20 Hz dan ω = 2π × 20 = 125,66 rad/s. Menulis hanya “2,4” tanpa satuan atau jenis amplitudo tidak cukup untuk membandingkan hasil ukur. Latihan: ubah 900 RPM menjadi Hz putaran. (kunci: 15 Hz).</p>
<h4>Batas Cakupan</h4><p>Satuan yang sama belum menjamin data sebanding apabila pita frekuensi, detektor, perataan, atau posisi sensor berbeda.</p>
<h4>Keterkaitan</h4><p>Notasi frekuensi membantu membedakan komponen terkait putaran dari komponen yang terkait suplai serta mencatat pola spektrum secara konsisten.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015 untuk praktik pengukuran dan interpretasi; Rao, Mechanical Vibrations, untuk hubungan frekuensi dan kecepatan sudut.</p>
</details>
<details>
<summary><h3>E. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai hubungan sederhana untuk memeriksa kecocokan frekuensi, sambil menyatakan kondisi yang membuat hasilnya terbatas.</p>
<h4>Poin bahasan</h4><ul><li>Hitung 1×RPM dari kecepatan terukur, bukan dari kecepatan nominal pelat nama bila motor mengalami slip.</li><li>Hitung kelipatan suplai dari frekuensi jaringan aktual atau keluaran penggerak yang digunakan.</li><li>Bandingkan hasil teori dengan bin spektrum berdasarkan resolusi analisis.</li><li>Anggap rumus sebagai alat penyaring, bukan model lengkap respons elektromagnetik motor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja ialah hubungan kinematik atau frekuensi acuan yang dipakai untuk membandingkan letak puncak, bukan persamaan prediksi amplitudo.</p>
<h4>Rumus &amp; prosedur</h4><p>f_2L = 2f_line; f_rot = n/60; Δf = |f_ukur − f_acuan|.</p>
<h4>Contoh &amp; latihan</h4><p>Pada suplai 60 Hz, f_2L = 2 × 60 = 120 Hz. Jika puncak terukur 119 Hz, Δf = 1 Hz. Dengan lebar bin 2 Hz, perbedaan itu mungkin tidak dapat dipisahkan secara andal. Latihan: hitung f_2L untuk suplai 50 Hz. (kunci: 100 Hz).</p>
<h4>Batas Cakupan</h4><p>Penggerak frekuensi variabel, modulasi, slip, perubahan beban, dan resolusi FFT dapat menggeser atau melebarkan puncak. Rumus tidak mencakup seluruh harmonik maupun efek struktur.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini memberi acuan frekuensi sebelum pola mekanis seperti 1×RPM, 2×RPM, harmonik banyak, atau frekuensi karakteristik bantalan dinilai.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis, untuk praktik analisis getaran.</p>
</details>
<details>
<summary><h3>F. Getaran Elektrikal Motor dan Cara Membedakannya dengan Getaran Mekanis Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan urutan ringkas untuk menyaring puncak spektrum motor dan menentukan pemeriksaan lanjutan yang aman.</p>
<h4>Poin bahasan</h4><ul><li>Rekam RPM, frekuensi suplai, beban, titik sensor, arah, dan satuan amplitudo.</li><li>Hitung frekuensi putaran serta dua kali frekuensi suplai.</li><li>Baca puncak dominan dan cocokkan dengan kedua acuan, termasuk resolusi spektrum.</li><li>Ulangi pengukuran dalam kondisi terkendali; dokumentasikan perbedaan sebelum menyimpulkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah urutan pemeriksaan numerik yang membantu memilah kandidat frekuensi, bukan prosedur pembongkaran atau pengujian keselamatan listrik.</p>
<h4>Rumus &amp; prosedur</h4><p>f_rot = RPM/60; f_2L = 2f_line; e% = |f_puncak − f_acuan|/f_acuan × 100%.</p>
<h4>Contoh &amp; latihan</h4><p>Motor berjalan 1.800 RPM pada suplai 50 Hz. Langkah 1: f_rot = 1.800/60 = 30 Hz. Langkah 2: f_2L = 100 Hz. Langkah 3: puncak 99 Hz memiliki e = |99 − 100|/100 × 100% = 1%. Langkah 4: catat sebagai kandidat elektrikal, lalu periksa apakah amplitudo dan pola berubah konsisten pada pengukuran ulang. Latihan: puncak 30 Hz cocok dengan acuan apa? (kunci: 1×RPM).</p>
<h4>Batas Cakupan</h4><p>Pekerjaan pada rangkaian listrik hanya dilakukan personel kompeten dengan prosedur keselamatan setempat. Hasil hitung tidak menggantikan pemeriksaan kondisi mekanis maupun elektrikal.</p>
<h4>Keterkaitan</h4><p>Urutan ini menutup alur bab dengan pemisahan kandidat frekuensi sebelum diagnosis getaran mekanis lain diperdalam.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015 dan ISO 13373-3:2015 untuk diagnosis berbasis pengukuran; SKF Handbook sebagai rujukan umum kondisi mesin.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan cara mengubah hasil pengukuran getaran menjadi laporan yang dapat ditelusuri, dengan pemisahan tegas antara temuan, tingkat keyakinan, dan pemeriksaan lanjutan. Pola spektrum mendukung diagnosis, tetapi tidak menggantikan verifikasi kondisi mesin di lapangan.</p>
<details>
<summary><h3>A. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi laporan agar angka pengukuran, dugaan sumber getaran, dan tingkat keyakinannya tidak tertukar.</p>
<h4>Poin bahasan</h4><ul><li>Catat titik ukur, arah radial atau aksial, kondisi operasi, kecepatan putar, serta tanggal pengambilan data.</li><li>Gunakan simbol f untuk frekuensi dalam Hz, n untuk putaran dalam RPM, dan orde untuk perbandingan frekuensi terhadap putaran poros.</li><li>Nyatakan besaran getaran beserta satuan, jenis detektor, serta pita frekuensi pengukuran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Temuan adalah hasil yang dapat diamati, seperti puncak spektrum 1× RPM; diagnosis merupakan interpretasi temuan, bukan pengukuran langsung atas kerusakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi putar poros: f_r = n/60. Orde suatu puncak: O = f_p/f_r. Kecepatan getaran lazim dinyatakan dalam mm/s RMS; percepatan dalam m/s² atau g.</p>
<h4>Contoh &amp; latihan</h4><p>Pada poros 1.800 RPM, f_r = 1.800/60 = 30 Hz. Puncak 60 Hz berarti orde 2,0. Tulis pula arah ukur, misalnya aksial, dan nilai 2,8 mm/s RMS. Latihan: puncak 90 Hz pada poros 30 Hz berorde berapa? (kunci: 3,0).</p>
<h4>Batas Cakupan</h4><p>Jangan menyamakan amplitudo RMS, puncak, dan puncak-ke-puncak. Nilainya berbeda dan tidak dapat dibandingkan tanpa konversi serta asumsi bentuk gelombang yang sesuai.</p>
<h4>Keterkaitan</h4><p>Notasi konsisten membantu pembaca menghubungkan spektrum, tren, keyakinan diagnosis, dan permintaan pemeriksaan tanpa menganggap satu puncak sebagai bukti tunggal.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; ISO 20816-3:2022.</p>
</details>
<details>
<summary><h3>B. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan ringkas untuk menafsirkan frekuensi dan perubahan tren dengan menyebutkan asumsi yang membatasi hasilnya.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan frekuensi terukur dengan frekuensi putar atau frekuensi karakteristik bantalan yang sesuai konfigurasi.</li><li>Gunakan rasio perubahan untuk menggambarkan tren hanya jika titik ukur dan kondisi operasi sebanding.</li><li>Pisahkan kesesuaian pola frekuensi dari kepastian tentang lokasi dan tingkat kerusakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keyakinan diagnosis adalah penilaian kualitatif atas konsistensi beberapa bukti, seperti frekuensi, arah, harmonik, tren, dan pemeriksaan fisik.</p>
<h4>Rumus &amp; prosedur</h4><p>Persentase perubahan amplitudo: ΔA% = 100(A₂ − A₁)/A₁. Frekuensi putar f_r = n/60. Persamaan frekuensi cacat bantalan bergantung pada geometri bantalan dan kecepatan relatif cincin.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk SKF 6205 pada 1.800 RPM, nilai acuan yang diberikan adalah BPFO 107,2 Hz, BPFI 162,8 Hz, BSF 69,7 Hz, dan FTF 11,9 Hz. Jika amplitudo 1× naik dari 1,2 menjadi 1,5 mm/s, ΔA = 100(0,3/1,2) = 25%. Latihan: berapa ΔA dari 2,0 menjadi 2,4 mm/s? (kunci: 20%).</p>
<h4>Batas Cakupan</h4><p>Frekuensi bantalan merupakan perkiraan yang dipengaruhi toleransi geometri, slip, beban, dan kecepatan. Selisih kecil dari nilai hitung tidak otomatis meniadakan kerusakan.</p>
<h4>Keterkaitan</h4><p>Persamaan membantu menyatakan pola dan perubahan secara transparan; keputusan pemeriksaan tetap mempertimbangkan spektrum, tren, serta keadaan operasi.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Handbook; Mobius Institute, materi analisis getaran.</p>
</details>
<details>
<summary><h3>C. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan urutan hitung yang dapat diulang saat menilai puncak spektrum mesin berputar.</p>
<h4>Poin bahasan</h4><ul><li>Validasi kecepatan aktual, satuan, arah sensor, rentang frekuensi, dan kondisi beban sebelum menghitung orde.</li><li>Tandai puncak dominan beserta harmoniknya; periksa apakah energi tersebar atau terkonsentrasi pada satu komponen.</li><li>Susun kesimpulan dengan bukti pendukung dan pemeriksaan pembeda, bukan label kerusakan tanpa kualifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Harmonik adalah komponen pada kelipatan bilangan bulat suatu frekuensi dasar; deret harmonik dan kenaikan noise floor dapat mendukung dugaan kelonggaran mekanis.</p>
<h4>Rumus &amp; prosedur</h4><p>O = f_p/(n/60). Selisih frekuensi relatif terhadap acuan: δ% = 100|f_m − f_a|/f_a.</p>
<h4>Contoh &amp; latihan</h4><p>Mesin berputar 1.500 RPM memiliki f_r = 25 Hz. Puncak 50 Hz memberi O = 50/25 = 2, sedangkan puncak 75 Hz memberi O = 3. Jika teramati banyak harmonik dan noise floor meningkat, catat dugaan kelonggaran sebagai hipotesis, lalu periksa kekencangan fondasi dan sambungan. Latihan: puncak 100 Hz pada 25 Hz berorde berapa? (kunci: 4).</p>
<h4>Batas Cakupan</h4><p>Resolusi spektrum, kebocoran spektral, perubahan RPM, dan kesalahan pemasangan sensor dapat menggeser atau menyamarkan puncak. Jangan menghitung orde dari kecepatan nominal bila putaran aktual tersedia.</p>
<h4>Keterkaitan</h4><p>Urutan ini menjadikan dasar numerik laporan dapat diaudit dan memandu pemeriksaan lanjutan yang membedakan kemungkinan penyebab.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
<details>
<summary><h3>D. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca grafik dan tabel acuan secara kontekstual, tanpa mengubah nilai pembanding menjadi diagnosis otomatis.</p>
<h4>Poin bahasan</h4><ul><li>Pada spektrum, cocokkan sumbu frekuensi, skala amplitudo, resolusi, dan penanda putaran poros.</li><li>Pada grafik tren, amati arah perubahan serta kejadian operasi yang bertepatan dengan perubahan tersebut.</li><li>Gunakan tabel frekuensi bantalan sebagai pencarian kandidat, lalu validasi nomor bantalan dan data putarannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Puncak spektrum menunjukkan energi getaran pada rentang frekuensi tertentu; grafik tren menampilkan perubahan besaran terpilih terhadap waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi ternormalisasi dalam orde: O = f/f_r. Untuk persentase kenaikan terhadap nilai awal A₀, K = 100(A_t − A₀)/A₀.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk SKF 6312 pada 1.800 RPM, acuan yang diberikan ialah BPFO 91,9 Hz, BPFI 148,1 Hz, BSF 60,6 Hz, dan FTF 11,5 Hz. Puncak terukur 92 Hz dekat dengan BPFO; kecocokan ini menjadi petunjuk, bukan konfirmasi tunggal. Latihan: berapa selisih 92 Hz dari acuan BPFO? (kunci: 0,1 Hz).</p>
<h4>Batas Cakupan</h4><p>Grafik kecepatan getaran keseluruhan menurut ISO 20816-3 tidak menetapkan batas universal bagi setiap bantalan atau setiap puncak spektrum. Kelas mesin dan kondisi pemasangan berpengaruh.</p>
<h4>Keterkaitan</h4><p>Pembacaan grafik yang benar mencegah rekomendasi berlebihan akibat skala terpotong, pembanding yang tidak setara, atau kesalahan identifikasi komponen.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; SKF Handbook.</p>
</details>
<details>
<summary><h3>E. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyampaikan batas interpretasi serta prioritas tindakan tanpa menyatakan kondisi aman hanya dari satu angka getaran.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan batas evaluasi standar, alarm internal fasilitas, dan ambang diagnosis yang dikembangkan untuk mesin tertentu.</li><li>Catat kelas mesin, dukungan, lokasi sensor, rentang putaran, serta kondisi operasi yang mendasari pembandingan.</li><li>Tingkatkan urgensi pemeriksaan bila tren memburuk cepat, gejala fisik muncul, atau batas yang berlaku terlampaui.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan dalam konteks laporan adalah margin konservatif terhadap ambang keputusan yang dipilih; bukan faktor universal untuk semua diagnosis getaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Margin ternormalisasi terhadap ambang A_lim: M = (A_lim − A)/A_lim. Nilai M positif menunjukkan A di bawah ambang yang dipakai, bukan bukti bebas kerusakan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika batas tindakan lokal yang tervalidasi adalah 4,5 mm/s RMS dan hasil 3,6 mm/s, M = (4,5 − 3,6)/4,5 = 0,20 atau 20%. Latihan: bila hasil 4,0 mm/s dengan ambang sama, berapa marginnya? (kunci: 11,1%).</p>
<h4>Batas Cakupan</h4><p>Jangan menyebut mesin aman hanya karena angka keseluruhan berada di bawah batas. Getaran lokal, impuls bantalan, resonansi, atau perubahan cepat dapat luput dari indikator tersebut.</p>
<h4>Keterkaitan</h4><p>Laporan sebaiknya menyatakan ambang yang dipakai, sumbernya, konsekuensi ketidakpastian, dan alasan rekomendasi pemeriksaan segera atau terjadwal.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Wowk, Machinery Vibration.</p>
</details>
<details>
<summary><h3>F. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kesalahan pelaporan yang mengubah indikasi getaran menjadi klaim sebab atau kondisi komponen yang tidak terbukti.</p>
<h4>Poin bahasan</h4><ul><li>Hindari menyebut ketidakseimbangan sebagai kepastian hanya karena komponen 1× RPM dominan.</li><li>Jangan menyamakan harmonik banyak dengan kelonggaran sebelum memeriksa sambungan, fondasi, dan pengaruh operasi.</li><li>Waspadai salah identifikasi frekuensi bantalan akibat nomor komponen, kecepatan, atau konfigurasi sensor yang keliru.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal pelaporan adalah kekeliruan pencatatan atau interpretasi yang menyebabkan penerima laporan memilih tindakan yang tidak sesuai bukti.</p>
<h4>Rumus &amp; prosedur</h4><p>Galat relatif amplitudo: e% = 100|A_lapor − A_rujukan|/A_rujukan. Rumus ini mengukur perbedaan angka, bukan tingkat keparahan mesin.</p>
<h4>Contoh &amp; latihan</h4><p>Nilai acuan 2,0 mm/s dibandingkan dengan angka laporan 2,3 mm/s menghasilkan e = 100(0,3/2,0) = 15%. Selisih tersebut dapat berasal dari titik ukur atau pengaturan instrumen yang berbeda. Latihan: jika laporan 1,8 mm/s terhadap acuan 2,0 mm/s, berapa galat relatif? (kunci: 10%).</p>
<h4>Batas Cakupan</h4><p>Galat angka kecil tidak menjamin interpretasi benar; identitas sensor, kalibrasi, satuan RMS atau puncak, dan kondisi beban tetap perlu diperiksa.</p>
<h4>Keterkaitan</h4><p>Nyatakan temuan terukur, interpretasi, keyakinan, dan tindakan dalam bagian terpisah agar pembaca dapat menilai risiko salah simpul.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Rao, Mechanical Vibrations.</p>
</details>
<details>
<summary><h3>G. Pelaporan Diagnosis: Temuan, Keyakinan, dan Rekomendasi Pemeriksaan Lanjutan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan katalog pabrikan untuk memvalidasi identitas komponen dan menyusun pemeriksaan lanjutan yang dapat dilaksanakan.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan kode bantalan atau roda gigi yang tercatat dengan pelat nama, daftar suku cadang, dan konfigurasi terpasang.</li><li>Ambil data geometri serta frekuensi karakteristik dari sumber yang sesuai dengan kode komponen, bukan dari kemiripan ukuran semata.</li><li>Tuliskan data katalog yang diperlukan teknisi untuk mengonfirmasi dugaan saat inspeksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan komponen dari katalog pada bab ini berarti identifikasi dan pencocokan komponen untuk diagnosis, bukan perancangan ulang atau penetapan suku cadang pengganti.</p>
<h4>Rumus &amp; prosedur</h4><p>Selisih relatif antara frekuensi terukur dan katalog: δ% = 100(f_m − f_k)/f_k; tanda menunjukkan frekuensi terukur lebih tinggi atau lebih rendah.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk SKF 6205 pada 1.800 RPM, BPFO acuan 107,2 Hz. Bila puncak terukur 108 Hz, δ = 100(108 − 107,2)/107,2 ≈ 0,75%. Latihan: apakah puncak 106 Hz lebih tinggi atau lebih rendah dari acuan? (kunci: lebih rendah).</p>
<h4>Batas Cakupan</h4><p>Frekuensi katalog dapat berubah akibat geometri aktual, slip, beban, dan kondisi putar. Kecocokan frekuensi saja tidak memastikan lokasi cacat atau kelayakan komponen.</p>
<h4>Keterkaitan</h4><p>Rekomendasi laporan dapat meminta verifikasi kode bantalan, pelumasan, kondisi dudukan, atau pemeriksaan roda gigi, sesuai pola yang ditemukan.</p>
<p><strong>Sumber:</strong> SKF Handbook; ISO 13373-3:2015; Wowk, Machinery Vibration: Measurement and Analysis.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun alur pemeriksaan getaran dari validasi sensor hingga keputusan inspeksi internal, dengan penekanan pada pembacaan bukti dan pencatatan ketidakpastian. Keputusan bongkar tidak ditetapkan oleh satu puncak spektrum, melainkan oleh gabungan tren, kondisi operasi, batas mesin, dan pemeriksaan silang.</p>
<details>
<summary><h3>A. Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca data pengukuran secara berurutan agar dugaan kerusakan tidak muncul sebelum mutu sinyal dan konteks operasi diperiksa.</p>
<h4>Poin bahasan</h4><ul><li>Mulai dari identitas titik, arah sensor, jenis transduser, rentang frekuensi, satuan, serta keadaan beban dan putaran saat akuisisi.</li><li>Periksa bentuk gelombang, nilai RMS, spektrum, dan tren; cocokkan puncak terhadap 1x, 2x, frekuensi karakteristik bantalan, serta frekuensi mesh.</li><li>Gunakan fase atau pengukuran aksial-radial sebagai bukti tambahan, bukan pengganti inspeksi pemasangan sensor.</li><li>Bandingkan dengan data dasar mesin yang sama dan catat perubahan konfigurasi maupun kondisi proses.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembacaan standar ialah penafsiran terstruktur atas tabel dan grafik ukur dengan satuan, kondisi operasi, serta lokasi sensor yang diketahui.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi putar: f_r = RPM/60. Order puncak: O = f_p/f_r; untuk 1.800 RPM, f_r = 30 Hz.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pompa 1.800 RPM, puncak 30 Hz adalah order 1; puncak 60 Hz adalah order 2. Jika amplitudo radial 1x naik dari 2,1 menjadi 3,0 mm/s, catat kenaikan 0,9 mm/s dan periksa konsistensi antar titik sebelum menyimpulkan unbalance. Latihan: puncak 90 Hz pada 1.800 RPM memiliki order berapa? (kunci: 3).</p>
<h4>Batas Cakupan</h4><p>ISO 13373-3 memberi panduan interpretasi, tetapi grafik spektrum tunggal tidak mengidentifikasi sebab secara unik; resolusi, kebocoran spektral, dan perubahan beban dapat mengubah tampilan.</p>
<h4>Keterkaitan</h4><p>Hasil tahap ini menentukan apakah data layak dipakai untuk penilaian batas, diagnosis pola, atau pengukuran ulang.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Mobius Institute, materi analisis getaran.</p>
</details>
<details>
<summary><h3>B. Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara membandingkan hasil ukur dengan batas yang sesuai tanpa menganggap satu angka berlaku bagi semua mesin.</p>
<h4>Poin bahasan</h4><ul><li>Pilih kelas mesin, jenis pemasangan, titik ukur, besaran getaran, dan kondisi operasi yang sepadan dengan pedoman yang digunakan.</li><li>Pisahkan nilai alarm operasional dari batas trip yang ditetapkan pemilik atau pabrikan; dokumentasikan sumber dan konsekuensi tiap ambang.</li><li>Terapkan margin untuk ketidakpastian sensor, variasi beban, dan perubahan tren; jangan menyebut margin tersebut sebagai faktor desain komponen.</li><li>Pertimbangkan inspeksi terencana bila nilai mendekati batas disertai kenaikan konsisten atau bukti diagnostik lain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan dalam keputusan kondisi adalah margin konservatif antara hasil terukur dan ambang tindakan, dengan memperhitungkan ketidakpastian serta dampak salah keputusan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio terhadap batas: R = V_ukur/V_batas. Margin relatif: M = (V_batas − V_ukur)/V_batas.</p>
<h4>Contoh &amp; latihan</h4><p>Jika nilai RMS terukur 4,2 mm/s dan ambang tindakan internal 6,0 mm/s, R = 0,70 dan M = 0,30 atau 30%. Angka ambang itu hanya berlaku jika telah disahkan untuk mesin dan kondisi terkait; ISO 20816-3 tidak boleh dipakai sebagai angka universal tanpa klasifikasi. Latihan: untuk 5,4 mm/s terhadap batas 6,0 mm/s, berapa R? (kunci: 0,90).</p>
<h4>Batas Cakupan</h4><p>Klasifikasi ISO 20816-3:2022 bergantung pada kelompok mesin dan pemasangannya; penerimaan getaran tidak otomatis menjamin bantalan, kopling, atau fondasi bebas kerusakan.</p>
<h4>Keterkaitan</h4><p>Setelah ambang dan margin ditetapkan, keputusan bergerak ke pemeriksaan kemungkinan mode gagal dan konsekuensi operasi.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; SKF, Rolling Bearings Catalogue.</p>
</details>
<details>
<summary><h3>C. Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari keputusan bongkar yang dipicu oleh salah ukur, salah tafsir spektrum, atau pengabaian gejala yang berkembang.</p>
<h4>Poin bahasan</h4><ul><li>Cegah salah diagnosis akibat sensor longgar, kabel rusak, magnet dudukan tidak rata, atau orientasi titik yang berubah antar pengukuran.</li><li>Jangan menyamakan harmonik banyak dan noise floor meningkat dengan satu penyebab pasti; kelonggaran mekanis, gesekan, dan gangguan proses dapat memberi pola bertumpang tindih.</li><li>Untuk bantalan, cek frekuensi BPFO, BPFI, BSF, dan FTF beserta harmonik atau sideband, sambil memastikan kecepatan aktual dan geometri bantalan.</li><li>Sebelum membuka mesin, konfirmasi melalui pengukuran ulang, pemeriksaan temperatur atau pelumasan yang relevan, dan bukti lapangan yang tersedia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal dalam alur diagnosis ialah cara proses pemeriksaan menghasilkan keputusan keliru atau membiarkan kerusakan berkembang tanpa tindak lanjut tepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Galat relatif frekuensi: e_f = |f_ukur − f_hitung|/f_hitung × 100%. Perbedaan besar menuntut pemeriksaan RPM dan parameter bantalan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk SKF 6205 pada 1.800 RPM, nilai acuan pengantar BPFO 107,2 Hz dan BPFI 162,8 Hz. Puncak 106 Hz berbeda 1,12% dari BPFO, tetapi kecocokan itu belum membuktikan cacat cincin luar. Latihan: hitung selisih relatif untuk 106 Hz terhadap 107,2 Hz. (kunci: sekitar 1,12%).</p>
<h4>Batas Cakupan</h4><p>Nilai frekuensi karakteristik bergantung pada geometri aktual, slip, beban, dan ketepatan putaran; pedoman ini bukan analisis kegagalan atau FMEA.</p>
<h4>Keterkaitan</h4><p>Pencegahan salah simpul menyediakan dasar yang lebih andal untuk memutuskan apakah inspeksi internal layak dilakukan.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Handbook; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>D. Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai data katalog untuk memverifikasi identitas komponen yang terpasang dan parameter diagnosis, bukan untuk merancang ulang mesin.</p>
<h4>Poin bahasan</h4><ul><li>Catat kode lengkap, sufiks, tipe bantalan atau roda gigi, konfigurasi pelumasan, serta revisi katalog; kemiripan nama seri tidak menjamin geometri sama.</li><li>Cocokkan frekuensi karakteristik bantalan terhadap model dan kecepatan aktual, lalu gunakan toleransi wajar untuk slip dan variasi manufaktur.</li><li>Untuk gear mesh, hitung frekuensi jala dari jumlah gigi dan kecepatan poros; periksa sideband terkait modulasi tanpa menyimpulkan kerusakan dari satu garis.</li><li>Jika data katalog tidak mencukupi, minta verifikasi pabrikan atau identifikasi komponen saat inspeksi, bukan membuat-buat parameter.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan dari katalog pada bab ini berarti penelusuran data komponen terpasang untuk menguji interpretasi spektrum dan tren.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi gear mesh: f_GM = Z × f_r, dengan Z jumlah gigi dan f_r frekuensi putar poros bergigi.</p>
<h4>Contoh &amp; latihan</h4><p>Roda gigi 40 gigi pada poros 1.500 RPM berputar pada 25 Hz; f_GM = 40 × 25 = 1.000 Hz. Puncak dekat nilai itu perlu dibandingkan dengan harmonik dan sideband, bukan langsung disebut cacat gigi. Latihan: untuk 32 gigi pada 25 Hz, berapa f_GM? (kunci: 800 Hz).</p>
<h4>Batas Cakupan</h4><p>Katalog mungkin mencantumkan data nominal, sedangkan komponen aktual dapat berbeda akibat sufiks, pemasok, atau penggantian sebelumnya; pembandingan tidak menetapkan ukuran pengganti.</p>
<h4>Keterkaitan</h4><p>Parameter terverifikasi dari katalog dapat mengurangi salah hitung sebelum pemeriksaan silang manual dan keputusan pembongkaran.</p>
<p><strong>Sumber:</strong> SKF Rolling Bearings Catalogue; ISO 13373-3:2015; Mobius Institute, materi spektrum gearbox.</p>
</details>
<details>
<summary><h3>E. Urutan Pemeriksaan dari Sensor sampai Keputusan Bongkar Mesin: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan hubungan antara putaran, order, frekuensi bantalan, dan frekuensi mesh konsisten dengan catatan pengukuran.</p>
<h4>Poin bahasan</h4><ul><li>Hitung putaran dari takometer atau sensor fase dan ubah RPM menjadi hertz sebelum menafsirkan posisi puncak.</li><li>Periksa ulang operasi aritmetika, satuan, jumlah gigi, identitas bantalan, serta kemungkinan salah memasukkan kecepatan poros.</li><li>Bandingkan hasil hitung dengan sumbu frekuensi spektrum; selisih dapat berasal dari resolusi FFT, slip, atau pencatatan kondisi yang tidak serempak.</li><li>Minta pemeriksa kedua menelusuri data mentah dan langkah hitung sebelum rekomendasi bongkar diterbitkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang hitungan tangan ialah verifikasi independen atas nilai turunan sederhana yang digunakan untuk menandai pola frekuensi.</p>
<h4>Rumus &amp; prosedur</h4><p>f_r = RPM/60; untuk bantalan, frekuensi karakteristik dihitung dari geometri dan rasio putaran, lalu dibandingkan dengan puncak terukur.</p>
<h4>Contoh &amp; latihan</h4><p>SKF 6312 pada 1.800 RPM memiliki acuan pengantar BPFO 91,9 Hz, BPFI 148,1 Hz, BSF 60,6 Hz, dan FTF 11,5 Hz. Rasio BPFO terhadap putaran 30 Hz ialah 91,9/30 = 3,06 order. Latihan: berapa order FTF? (kunci: sekitar 0,38).</p>
<h4>Batas Cakupan</h4><p>Hitungan manual tidak menggantikan perangkat lunak pemrosesan sinyal atau pemeriksaan fisik; ketelitian dibatasi parameter katalog dan akurasi RPM.</p>
<h4>Keterkaitan</h4><p>Kesepakatan antara hitungan, grafik, tren, dan kondisi mesin memperkuat dasar keputusan inspeksi internal, tetapi otorisasi tetap mengikuti prosedur lokasi.</p>
<p><strong>Sumber:</strong> SKF Handbook; ISO 13373-3:2015; Rao, Mechanical Vibrations.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan keputusan menghentikan mesin sebagai tanggung jawab teknis yang harus didukung bukti, konteks operasi, dan komunikasi risiko. Angka getaran membantu menilai kondisi, tetapi tidak menggantikan inspeksi, batas keselamatan fasilitas, atau kewenangan personel operasi.</p>
<details>
<summary><h3>A. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara memakai katalog pabrikan untuk memeriksa identitas komponen saat temuan getaran mengarah pada bantalan atau roda gigi, tanpa mengubah diagnosis menjadi kegiatan desain ulang.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan kode komponen, dimensi, jenis seal, celah internal, dan konfigurasi pemasangan dengan pelat nama serta catatan unit.</li><li>Pastikan frekuensi karakteristik dihitung memakai geometri bantalan yang benar; kode yang mirip belum tentu memiliki geometri sama.</li><li>Jika katalog atau identitas komponen tidak tersedia, nyatakan ketidakpastian dan jangan membuat-buat nilai frekuensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan komponen dari katalog dalam konteks ini ialah verifikasi identitas dan data pabrikan untuk memperkuat interpretasi sinyal, bukan penetapan komponen pengganti.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bantalan, BPFO = (n/2) fr [1 − (d/D) cos θ], dengan n jumlah elemen gelinding, fr frekuensi putar, d diameter elemen, D diameter pitch, dan θ sudut kontak.</p>
<h4>Contoh &amp; latihan</h4><p>Pada SKF 6205, 1.800 RPM berarti fr = 1.800/60 = 30 Hz. Nilai rujukan BPFO 107,2 Hz setara 3,57× fr. Latihan: berapa frekuensi putarnya? (kunci: 30 Hz).</p>
<h4>Batas Cakupan</h4><p>Nilai katalog dapat berbeda dari puncak terukur akibat slip, beban, geometri aktual, atau resolusi FFT. Keputusan berhenti mengikuti prosedur keselamatan dan kondisi mesin, bukan satu puncak saja.</p>
<h4>Keterkaitan</h4><p>Identitas yang terverifikasi menjadi masukan bagi pemeriksaan silang pada Subbab B dan pembacaan pola kerusakan bantalan.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; SKF Rolling Bearings Catalogue dan SKF Bearing Maintenance Handbook; Mobius Institute, materi analisis getaran.</p>
</details>
<details>
<summary><h3>B. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membiasakan pemeriksa menguji hasil perangkat lunak dengan hitungan sederhana sebelum menyampaikan kesimpulan yang berpotensi memicu penghentian mesin.</p>
<h4>Poin bahasan</h4><ul><li>Konversikan RPM ke hertz secara mandiri, lalu bandingkan puncak spektrum dengan kelipatan putaran.</li><li>Periksa satuan, rentang frekuensi, resolusi, dan kondisi beban ketika data diambil.</li><li>Cari bukti pendamping pada arah radial dan aksial serta tren historis, bukan hanya kecocokan numerik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang ialah pengujian kewajaran hasil analisis melalui perhitungan independen dan pembandingan terhadap keadaan operasi yang tercatat.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi putar fr = N/60; orde = f/fr, dengan N dalam RPM dan f dalam Hz. Untuk harmonik ke-k, f_k = k fr.</p>
<h4>Contoh &amp; latihan</h4><p>Mesin 1.800 RPM memiliki fr = 30 Hz; puncak 60,4 Hz memberi orde 60,4/30 = 2,01, konsisten dengan komponen sekitar 2× putaran, tetapi belum membuktikan misalignment. Latihan: orde puncak 90 Hz? (kunci: 3×).</p>
<h4>Batas Cakupan</h4><p>Kedekatan frekuensi terhadap orde tidak cukup untuk menetapkan penyebab. Periksa kemungkinan sumber lain, perubahan kecepatan, aliasing, dan kualitas pemasangan sensor.</p>
<h4>Keterkaitan</h4><p>Hitungan tangan menguji interpretasi awal sebelum klasifikasi kondisi dipakai untuk memilih pemantauan atau eskalasi.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 13373-3:2015; Rao, Mechanical Vibrations; Mobius Institute, materi analisis spektrum.</p>
</details>
<details>
<summary><h3>C. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kesimpulan berlebihan yang muncul ketika pola spektrum diterapkan tanpa mempertimbangkan lokasi ukur, keadaan operasi, dan keterbatasan instrumen.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyebut unbalance hanya karena puncak 1× RPM; periksa konsistensi fase, arah, dan kondisi pemasangan.</li><li>Harmonik banyak serta kenaikan noise floor dapat mengarah pada kelonggaran, tetapi kelonggaran bukan satu-satunya kemungkinan.</li><li>Puncak frekuensi gear mesh perlu dinilai bersama sideband, kecepatan, dan kondisi beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan ialah penggunaan pola diagnostik sebagai bukti tunggal, tanpa konfirmasi konteks atau mutu pengukuran.</p>
<h4>Rumus &amp; prosedur</h4><p>Frekuensi gear mesh nominal f_gm = Z fr, dengan Z jumlah gigi dan fr kecepatan putar poros dalam putaran per detik.</p>
<h4>Contoh &amp; latihan</h4><p>Roda gigi 40 gigi pada poros 30 Hz memiliki f_gm = 40 × 30 = 1.200 Hz. Puncak sekitar nilai itu perlu diperiksa bersama sideband, bukan langsung disebut kerusakan gigi. Latihan: berapa f_gm untuk 25 gigi pada 30 Hz? (kunci: 750 Hz).</p>
<h4>Batas Cakupan</h4><p>Jangan membandingkan amplitudo dari titik, arah, sensor, atau kondisi beban berbeda seolah-olah datanya setara. Data yang meragukan harus diulang dengan prosedur aman.</p>
<h4>Keterkaitan</h4><p>Mengenali jebakan bengkel menyiapkan dasar keputusan yang dapat diaudit pada Subbab D.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; Wowk, Machinery Vibration Measurement and Analysis; Piotrowski, Shaft Alignment Handbook.</p>
</details>
<details>
<summary><h3>D. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas peran diagnostik: menyampaikan rekomendasi operasional yang beralasan tanpa mengambil alih kewenangan keselamatan atau mengusulkan desain ulang.</p>
<h4>Poin bahasan</h4><ul><li>Sarankan penghentian segera bila ada tanda bahaya nyata, seperti gesekan berat, suhu meningkat cepat, suara benturan, atau getaran melonjak disertai risiko keselamatan.</li><li>Pemantauan dapat dipilih bila kondisi stabil, batas penerimaan fasilitas belum terlampaui, dan pengukuran berulang mendukung kecenderungan yang terkendali.</li><li>Catat temuan, ketidakpastian, pihak yang diberi tahu, serta dasar eskalasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan teknis akhir ialah rekomendasi berbasis bukti kepada pihak berwenang; keputusan operasi tetap mengikuti prosedur keselamatan dan tanggung jawab fasilitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Laju perubahan amplitudo dapat dinyatakan sebagai ΔV/Δt = (V₂ − V₁)/(t₂ − t₁), dengan titik ukur dan keadaan mesin yang sebanding.</p>
<h4>Contoh &amp; latihan</h4><p>Nilai radial naik dari 2,8 menjadi 3,4 mm/s selama 7 hari: laju rata-rata = 0,6/7 = 0,086 mm/s per hari. Kecenderungan ini menuntut penilaian risiko, bukan ambang universal. Latihan: kenaikan 0,5 mm/s dalam 5 hari memberi laju berapa? (kunci: 0,10 mm/s per hari).</p>
<h4>Batas Cakupan</h4><p>ISO 20816-3:2022 memberi panduan evaluasi getaran mesin tertentu, bukan izin mengabaikan gejala berbahaya atau pengganti batas alarm spesifik fasilitas.</p>
<h4>Keterkaitan</h4><p>Rekomendasi yang transparan menggunakan notasi dan satuan konsisten sebagaimana dijelaskan pada Subbab E.</p>
<p><strong>Sumber:</strong> ISO 20816-3:2022; ISO 13373-3:2015; prosedur keselamatan operasi fasilitas terkait.</p>
</details>
<details>
<summary><h3>E. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan pencatatan agar laporan diagnosis tidak menimbulkan salah tafsir antara frekuensi putar, amplitudo, dan ukuran tren.</p>
<h4>Poin bahasan</h4><ul><li>Tulis RPM untuk kecepatan poros dan Hz untuk frekuensi; nyatakan apakah amplitudo berupa RMS, puncak, atau puncak-ke-puncak.</li><li>Sebutkan arah radial horizontal, radial vertikal, atau aksial serta posisi sensor.</li><li>Gunakan titik ukur tetap dan cantumkan beban, suhu, serta waktu pengambilan data.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi diagnostik ialah simbol dan satuan yang mengikat suatu angka pada besaran fisik, arah ukur, dan kondisi akuisisinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi kecepatan getaran sinusoidal: v_rms = 2πf x_rms; berlaku untuk amplitudo perpindahan RMS x_rms dalam meter dan kecepatan RMS dalam meter per detik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 30 Hz dengan perpindahan 10 μm RMS, v_rms = 2π × 30 × 10 × 10⁻⁶ = 0,001885 m/s, atau 1,885 mm/s. Latihan: untuk 20 Hz dan 10 μm RMS, berapa kecepatannya? (kunci: 1,257 mm/s).</p>
<h4>Batas Cakupan</h4><p>Konversi tersebut mengandaikan gerak sinusoidal pada frekuensi tunggal. Untuk sinyal kompleks, gunakan instrumen dan metode analisis yang sesuai; jangan menyamakan nilai RMS dengan puncak.</p>
<h4>Keterkaitan</h4><p>Notasi yang eksplisit membuat persamaan kerja pada Subbab F dapat diperiksa dan direproduksi.</p>
<p><strong>Sumber:</strong> ISO 13373-3:2015; ISO 20816-3:2022; Rao, Mechanical Vibrations.</p>
</details>
<details>
<summary><h3>F. Etika Diagnosis: Kapan Harus Menghentikan Mesin dan Kapan Cukup Memantau: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan hubungan hitung ringkas untuk membaca frekuensi kerusakan bantalan, sambil menegaskan asumsi dan alasan hasil tidak selalu tepat sama dengan spektrum.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan frekuensi putar aktual saat pengukuran, bukan angka nominal apabila kecepatan berubah.</li><li>Tafsirkan BPFO, BPFI, BSF, dan FTF sebagai lokasi frekuensi karakteristik, kemudian cari harmonik atau modulasi yang masuk akal.</li><li>Periksa hasil terhadap identitas bantalan dan spektrum sebelum melaporkan dugaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Frekuensi karakteristik bantalan ialah frekuensi teoritis terkait lintasan luar, lintasan dalam, elemen gelinding, atau sangkar.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bantalan dengan n elemen, fr putaran poros, diameter elemen d, diameter pitch D, dan sudut kontak θ: BPFO = (n fr/2)[1 − (d/D)cosθ]; BPFI memakai tanda tambah; BSF = (D fr/2d)[1 − ((d/D)cosθ)²]; FTF = (fr/2)[1 − (d/D)cosθ].</p>
<h4>Contoh &amp; latihan</h4><p>SKF 6312 pada 1.800 RPM memiliki fr = 30 Hz; nilai rujukan BPFO 91,9 Hz atau 3,06× fr. Latihan: nilai rujukan BPFI-nya berapa? (kunci: 148,1 Hz).</p>
<h4>Batas Cakupan</h4><p>Rumus mengidealkan geometri dan kinematika; slip, beban, sudut kontak, serta resolusi pengukuran menggeser puncak. Data katalog model tertentu lebih tepat daripada asumsi geometri umum.</p>
<h4>Keterkaitan</h4><p>Persamaan ini melengkapi identifikasi katalog dan pemeriksaan silang, bukan menetapkan sendiri keputusan menghentikan mesin.</p>
<p><strong>Sumber:</strong> SKF Bearing Maintenance Handbook; ISO 13373-3:2015; ISO 13373-3:2015.</p>
</details>
</details>