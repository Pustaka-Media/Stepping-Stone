<h1>Metode Rasional hingga HSPW</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Perencanaan drainase (rational formula hingga HSPW hingga modifikasi; aplikasi: saluran hingga gorong-gorong), aplikasi di Indonesia (PUPR). TIDAK membahas drainase umum (dibahas di Buku 16)</p>

<details>
<summary><h2>Bab 1: Peta Konsep dan Batas Keabsahan Metode Rasional hingga HSPW</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan pemilihan metode debit banjir rencana menurut skala DAS, bentuk keluaran, serta asumsi yang membatasi keabsahannya. Kerangka pembahasan menghubungkan Metode Rasional, hidrograf satuan sintetis, dan HSPW dengan acuan SNI 2415:2016 serta ketentuan penyelenggaraan drainase perkotaan oleh PUPR.</p>

<details>
<summary><h3>A. Spektrum skala luas DAS dan pemilihan metode debit rencana</h3></summary>

<p><strong>Brief:</strong> Pemilihan metode debit rencana harus mengikuti luas dan karakter DAS, mutu data, serta jenis keluaran yang diperlukan. Luas DAS bukan satu-satunya penentu: bentuk, kemiringan, tutupan lahan, penyimpanan, dan pola hujan turut mengendalikan respons aliran.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu menyaring metode debit rencana berdasarkan luas DAS, waktu konsentrasi, dan ketersediaan data hujan maupun aliran. Hasil penyaringan dinyatakan sebagai metode terpilih beserta alasan dan batas penerapannya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Metode Rasional lazim dipakai untuk DAS kecil dengan respons cepat, koefisien limpasan yang dapat ditetapkan, dan intensitas hujan yang mewakili durasi waktu konsentrasi.</li>
<li>DAS menengah atau besar memerlukan pemeriksaan tambahan atas variasi ruang-waktu hujan, penyimpanan, percabangan jaringan, dan perambatan aliran; metode hidrograf lebih mampu menyajikan perubahan debit terhadap waktu.</li>
<li>Ambang luas bukan aturan universal: batas dalam pedoman harus dibaca bersama kondisi medan, tingkat urbanisasi, tujuan desain, dan ketersediaan data lokal.</li>
<li>Pemilihan perlu mencatat periode ulang, sumber kurva intensitas-durasi-frekuensi, kondisi tata guna lahan, serta ketidakpastian parameter.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>DAS adalah wilayah yang mengalirkan limpasan menuju satu titik kendali; luasnya dinyatakan dengan A dalam km² atau ha. Debit puncak rencana Q dalam m³/s mewakili nilai maksimum aliran untuk skenario hujan dan kala ulang yang ditetapkan, sedangkan waktu konsentrasi t<sub>c</sub> dalam menit atau jam menggambarkan waktu tempuh aliran dari bagian hidraulis terjauh ke titik kendali.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk satuan A dalam km² dan intensitas i dalam mm/jam, bentuk SI Metode Rasional ialah Q = 0,278 C i A, dengan C tanpa satuan. Tentukan titik kendali dan delineasi DAS, hitung A serta t<sub>c</sub>, ambil i untuk durasi yang sesuai dan kala ulang yang dipilih, lalu uji apakah asumsi metode sesuai; bila respons ruang-waktu tidak seragam, evaluasi hidrograf satuan sintetis atau metode lain yang dibenarkan pedoman.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk A = 0,80 km², C = 0,65, dan i = 75 mm/jam, debit puncak ialah Q = 0,278 × 0,65 × 75 × 0,80 = 10,842 m³/s. Hasil itu merupakan puncak sesaat, bukan hidrograf berdurasi tertentu. Latihan: tentukan Q untuk A = 1,20 km², C = 0,55, dan i = 60 mm/jam, lalu jelaskan dua alasan yang dapat menggugurkan pemakaian Metode Rasional.</p>

<h4>Batas Cakupan</h4>
<p>Rumus tersebut mengandaikan hujan efektif cukup seragam pada DAS dan durasi hujan kritis sebanding dengan t<sub>c</sub>; perubahan penyimpanan dan perambatan tidak disimulasikan secara eksplisit. Subbab ini tidak membahas materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar pemilihan keluaran pada Subbab B dan metode pada Subbab C; Sumber: Triatmodjo, B. (2008), <em>Hidrologi Terapan</em>, ISBN 979-8451-40-7, Bab 6 dan Bab 7.</p>

</details>

<details>
<summary><h3>B. Perbedaan keluaran puncak sesaat versus hidrograf aliran penuh</h3></summary>

<p><strong>Brief:</strong> Angka debit puncak dan kurva debit terhadap waktu menjawab kebutuhan desain yang berbeda. Pembedaan ini mencegah debit puncak diperlakukan sebagai gambaran lengkap mengenai volume, durasi, dan urutan aliran.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu mengidentifikasi jenis keluaran yang dibutuhkan oleh titik kendali dan memilih representasi debit yang sesuai. Mahasiswa juga mampu menghitung volume limpasan dari hidrograf sederhana dengan satuan konsisten.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Debit puncak Q<sub>p</sub> adalah nilai maksimum, sedangkan hidrograf Q(t) menunjukkan debit sebagai fungsi waktu dari awal respons hingga aliran kembali mendekati kondisi dasar.</li>
<li>Volume limpasan diperoleh dari luas di bawah kurva debit-waktu; nilai Q<sub>p</sub> saja tidak menentukan volume tanpa informasi bentuk dan durasi hidrograf.</li>
<li>Desain saluran dapat memerlukan debit puncak, sedangkan tampungan, kolam detensi, dan evaluasi waktu genangan memerlukan hidrograf atau setidaknya volume dan durasi.</li>
<li>Hidrograf di titik hilir dipengaruhi penjumlahan kontribusi anak DAS, jeda waktu, penyimpanan, serta perambatan melalui saluran.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Hidrograf aliran Q(t) menyatakan debit sesaat dalam m³/s pada waktu t, biasanya dalam menit atau jam; Q<sub>p</sub> ialah nilai terbesar dari Q(t). Volume limpasan V dalam m³ merupakan integral debit terhadap waktu, sedangkan bentuk hidrograf mencakup sisi naik, puncak, sisi turun, dan aliran dasar apabila diperhitungkan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk ordinat hidrograf diskret dengan interval waktu seragam Δt dalam detik, pendekatan trapesium memberi V = Σ[(Q<sub>j</sub> + Q<sub>j+1</sub>) ÷ 2] × Δt. Susun ordinat pada interval yang cukup rapat, pisahkan aliran dasar bila diperlukan, hitung volume, dan periksa kesetaraan satuan; jangan mengganti kurva dengan Q<sub>p</sub> ketika analisis membutuhkan waktu atau volume.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hidrograf berupa segitiga dengan dasar 3 jam dan puncak 8 m³/s memiliki volume V = ½ × 8 × (3 × 3.600) = 43.200 m³. Debit puncaknya tetap 8 m³/s, tetapi volume dihitung dari seluruh bentuk hidrograf. Latihan: hitung volume hidrograf segitiga dengan puncak 5 m³/s dan durasi dasar 2 jam, kemudian sebutkan satu kebutuhan desain yang tidak dapat ditentukan dari puncaknya saja.</p>

<h4>Batas Cakupan</h4>
<p>Pendekatan segitiga merupakan penyederhanaan bentuk hidrograf dan tidak menggambarkan variasi debit aktual kecuali ordinatnya dikalibrasi atau dibangun dengan metode yang sesuai. Subbab ini tidak membahas materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Pembedaan keluaran ini menentukan pemilihan metode sintetis pada Subbab C dan masukan rancangan pada Subbab E; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <em>Applied Hydrology</em>, ISBN 0-07-010810-2, Chapter 7 dan Chapter 8.</p>

</details>

<details>
<summary><h3>C. Klasifikasi metode empiris, hidrograf satuan sintetis, dan HSPW</h3></summary>

<p><strong>Brief:</strong> Metode debit rencana berbeda dalam keluaran, kebutuhan data, dan cara merepresentasikan respons DAS. Pengelompokan berikut menempatkan metode empiris, hidrograf satuan sintetis, serta HSPW dalam kerangka pemilihan yang dapat diperiksa.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu membedakan metode yang menghasilkan debit puncak dari metode yang membentuk hidrograf. Mahasiswa dapat mengidentifikasi parameter yang harus diuji sebelum menerapkan hidrograf satuan sintetis atau HSPW pada DAS tanpa rekaman aliran memadai.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Metode empiris menghubungkan debit atau limpasan dengan besaran DAS dan hujan melalui koefisien atau hubungan yang dikembangkan dari wilayah dan kondisi tertentu.</li>
<li>Hidrograf satuan sintetis membangun respons limpasan langsung terhadap satu satuan kedalaman hujan efektif berdurasi tertentu, menggunakan parameter DAS atau hubungan regional.</li>
<li>HSPW (Hidrograf Satuan Pengamatan Wilayah) merupakan hidrograf satuan terukur yang diturunkan dari rekaman pos duga air (AWLR) dan penakar hujan wilayah setempat untuk kalibrasi parameter HSS maupun pemodelan DAS wilayah.</li>
<li>Pemeriksaan mencakup konsistensi luas, panjang alur, kemiringan, waktu puncak, volume satuan, serta kecocokan wilayah pengembangan metode dengan DAS kajian.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Hidrograf satuan adalah hidrograf limpasan langsung yang ditimbulkan oleh satu satuan kedalaman hujan efektif yang tersebar merata pada DAS selama durasi tertentu. Notasi U(t) dapat dinyatakan dalam m³/s per cm atau m³/s per mm hujan efektif, sementara T<sub>p</sub> adalah waktu menuju puncak dalam jam dan Q<sub>p</sub> adalah debit puncak dalam m³/s.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk hidrograf satuan berdurasi Δt, tinggi limpasan efektif h<sub>e</sub> memberi ordinat limpasan langsung Q(t) = h<sub>e</sub> × U(t), apabila satuan kedalaman U dan h<sub>e</sub> sama. Tetapkan hujan efektif, bangun atau pilih hidrograf satuan yang sesuai wilayah, kalikan ordinat dengan kedalaman efektif, lalu jumlahkan hidrograf berurutan dengan memperhitungkan jeda waktu setiap blok hujan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika ordinat puncak hidrograf satuan ialah 12 m³/s per cm dan hujan efektif satu blok 1,5 cm, puncak kontribusi blok itu ialah 1,5 × 12 = 18 m³/s. Jika blok kedua menghasilkan puncak 8 m³/s pada waktu yang sama, penjumlahan ordinat memberi 26 m³/s pada waktu tersebut. Latihan: hitung puncak kontribusi untuk U<sub>p</sub> = 9 m³/s per cm dan h<sub>e</sub> = 0,8 cm.</p>

<h4>Batas Cakupan</h4>
<p>Prinsip superposisi mengandaikan respons DAS cukup linear dan parameter hidrograf tidak berubah terhadap besar kejadian; asumsi ini dapat lemah pada perubahan tata guna lahan atau banjir ekstrem. Penerapan HSPW mensyaratkan rekaman AWLR dan hujan terukur yang sinkron pada periode kejadian banjir yang sama; subbab ini tidak membahas materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Pengelompokan metode ini menjadi landasan pembacaan batas standar pada Subbab D; Sumber: Natakusumah, D. K. dkk. (2011), “Prosedur Umum Perhitungan HSS ITB-1 dan ITB-2”, <em>Jurnal Teknik Sipil ITB</em>, 18(3), bagian prosedur perhitungan.</p>

</details>

<details>
<summary><h3>D. Kerangka regulasi SNI 2415:2016 dan Permen PUPR No. 12/PRT/M/2014</h3></summary>

<p><strong>Brief:</strong> Standar dan peraturan memberi kerangka pemilihan data, metode, serta pemeriksaan dalam perencanaan banjir dan sistem drainase perkotaan. Pengguna tetap harus menelusuri pasal atau lampiran yang berlaku pada jenis pekerjaan, tingkat layanan, dan wilayah kajian.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu mengaitkan kebutuhan debit rencana dengan ruang lingkup SNI 2415:2016 dan Permen PU No. 12/PRT/M/2014. Mahasiswa dapat mencatat rujukan pasal atau lampiran yang mendasari asumsi perhitungan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>SNI 2415:2016 berjudul Tata Cara Perhitungan Debit Banjir Rencana; Pasal 4 sampai Pasal 7 menjadi rujukan untuk lingkup, ketentuan, data, dan tata cara yang perlu diperiksa pada penerapan.</li>
<li>Permen PU No. 12/PRT/M/2014 mengatur penyelenggaraan sistem drainase perkotaan; Lampiran I dan II memuat acuan teknis penyelenggaraan yang perlu dibaca sesuai tahap perencanaan.</li>
<li>Dokumen desain perlu menyatakan sumber hujan, kala ulang, metode, parameter, kondisi DAS, asumsi, dan pemeriksaan hasil agar keputusan dapat diaudit.</li>
<li>Ketentuan teknis tidak menghapus kebutuhan validasi data lokal, koordinasi dengan instansi berwenang, dan pemeriksaan status atau perubahan regulasi yang berlaku.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kala ulang T dalam tahun adalah ukuran peluang kejadian hidrologis tahunan, bukan jadwal pasti kejadian; peluang terlampaui tahunan untuk model stasioner dapat dinyatakan p = 1 ÷ T. Debit banjir rencana Q<sub>T</sub> dalam m³/s ialah debit hasil analisis untuk kala ulang T dengan metode, data, dan batas desain yang dinyatakan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk peluang tahunan p yang konstan dan bebas antar tahun, peluang terlampaui sedikitnya sekali selama n tahun ialah P = 1 − (1 − p)<sup>n</sup>, dengan p = 1 ÷ T. Tentukan kriteria desain dari ketentuan yang relevan, telusuri pasal atau lampiran, dokumentasikan data dan metode, kemudian verifikasi konsistensi kala ulang serta debit yang dipakai pada rancangan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk T = 10 tahun dan umur layanan n = 20 tahun, p = 0,1 dan P = 1 − (0,9)<sup>20</sup> = 0,8784233454, atau sekitar 87,84%. Angka ini menyatakan peluang terlampaui sedikitnya sekali berdasarkan asumsi model, bukan kepastian kapan banjir terjadi. Latihan: hitung P untuk T = 25 tahun dan n = 30 tahun serta tuliskan bagian dokumen yang perlu dirujuk untuk menetapkan kriteria desain.</p>

<h4>Batas Cakupan</h4>
<p>Rumus peluang mengandaikan stasioneritas dan kejadian tahunan yang saling bebas; perubahan iklim, perubahan DAS, atau ketergantungan kejadian memerlukan penilaian tersendiri. Subbab ini tidak menafsirkan seluruh ketentuan hukum untuk tiap daerah dan tidak membahas materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Kerangka regulasi ini mengikat pemilihan metode pada Subbab A dan penerjemahan debit pada Subbab E; Sumber: BSN (2016), <em>SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana</em>, Pasal 4, 5, 6, dan 7; Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014 Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I dan II.</p>

</details>

<details>
<summary><h3>E. Alur transisi dari hidrologi rencana ke dimensi saluran dan gorong-gorong</h3></summary>

<p><strong>Brief:</strong> Debit rencana hidrologis menjadi masukan bagi pemeriksaan kapasitas hidraulis, bukan ukuran dimensi secara langsung. Transisi yang tertib mempertahankan kesesuaian titik kendali, kala ulang, kondisi hilir, dan kriteria layanan.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu menyusun alur dari penetapan debit rencana hingga pemeriksaan awal kapasitas saluran atau gorong-gorong. Mahasiswa dapat menghitung dimensi awal saluran berpenampang persegi dengan persamaan Manning dan menyatakan asumsi desainnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan titik kendali hidrologis, debit rencana, kala ulang, kontribusi DAS, dan hidrograf bila tampungan atau perambatan memengaruhi kapasitas yang diperlukan.</li>
<li>Pilih penampang awal, kemiringan dasar, kekasaran Manning n, serta kondisi aliran; hitung kapasitas dan bandingkan dengan debit rencana.</li>
<li>Periksa tinggi muka air, jagaan, kecepatan, kestabilan, kehilangan energi, kondisi masuk-keluar, serta pengaruh muka air hilir pada gorong-gorong.</li>
<li>Ulangi dimensi atau tata letak jika kapasitas, kecepatan, atau elevasi tidak memenuhi kriteria; dokumentasikan asumsi dan hasil setiap iterasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Persamaan Manning menghubungkan debit Q dalam m³/s dengan luas basah A<sub>f</sub> dalam m², jari-jari hidraulis R dalam m, kemiringan energi S tanpa satuan, dan koefisien kekasaran n. Untuk saluran persegi, b adalah lebar dasar dan y adalah kedalaman aliran, keduanya dalam m; R = A<sub>f</sub> ÷ P<sub>w</sub>, dengan P<sub>w</sub> sebagai keliling basah dalam m.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dalam satuan SI, Q = (1 ÷ n) A<sub>f</sub> R<sup>2/3</sup> S<sup>1/2</sup>; untuk penampang persegi panjang, A<sub>f</sub> = b y dan P<sub>w</sub> = b + 2y. Tentukan dimensi awal, hitung R dan kapasitas, bandingkan dengan Q rencana, lalu evaluasi kecepatan V = Q ÷ A<sub>f</sub> serta jagaan dan kondisi batas; gorong-gorong memerlukan pemeriksaan tambahan atas kontrol masuk atau keluar dan kehilangan energi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saluran persegi dengan b = 2,0 m, y = 1,0 m, n = 0,015, dan S = 0,001 memiliki A<sub>f</sub> = 2,0 m², P<sub>w</sub> = 4,0 m, dan R = 0,50 m. Kapasitas Manning ialah Q = (1 ÷ 0,015) × 2,0 × 0,50<sup>2/3</sup> × 0,001<sup>1/2</sup> = 2,656 m³/s; kecepatannya 1,328 m/s. Latihan: hitung kapasitas untuk b = 1,5 m, y = 0,8 m, n = 0,013, dan S = 0,002, lalu bandingkan dengan debit rencana 2,5 m³/s.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan Manning untuk aliran seragam tidak menggantikan analisis aliran berubah beraturan, tekanan, kontrol masuk-keluar, sedimentasi, atau kondisi hilir yang menenggelamkan gorong-gorong. Subbab ini tidak membahas materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menutup alur dari keluaran hidrologis pada Subbab B hingga pemeriksaan kapasitas; Sumber: Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, ISBN 979-731-137-6, Bab 7 dan Bab 8.</p>

</details>
</details>

<details>
<summary><h2>Bab 2: Analisis Hujan Rencana dan Kurva IDF untuk Perencanaan Drainase</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengolahan hujan pengamatan menjadi hujan rencana, kurva intensitas–durasi–frekuensi (IDF), dan distribusi hujan jam-jaman sebagai masukan perhitungan debit dengan Metode Rasional hingga Hidrograf Satuan Sintetik (HSS) dan Hidrograf Satuan Pengamatan Wilayah (HSPW). Penerapannya perlu diselaraskan dengan data setempat serta ketentuan teknis PUPR dan SNI yang berlaku.</p>

<details>
<summary><h3>A. Hujan rata-rata DAS dengan metode Poligon Thiessen dan Isohyet</h3></summary>

<p><strong>Brief:</strong> Subbab ini menguraikan cara menghitung hujan rata-rata daerah tangkapan dari data beberapa penakar hujan, dengan pembobotan luas yang diwakili tiap penakar atau tiap pita isohyet.</p>

<h4>Tujuan</h4>
<p>Menghitung kedalaman hujan rata-rata DAS dalam satu kejadian atau satu periode analisis berdasarkan sebaran spasial penakar. Hasilnya digunakan sebagai hujan wilayah sebelum analisis frekuensi dan penyusunan hujan rencana.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Penentuan batas DAS, lokasi penakar, luas total, dan luas pengaruh setiap penakar.</li>
<li>Pembobotan Thiessen menggunakan rasio luas poligon terhadap luas DAS.</li>
<li>Interpolasi isohyet dan pembobotan hujan menurut luas pita di antara garis kontur hujan.</li>
<li>Pemeriksaan konsistensi satuan, cakupan data, serta pengaruh penakar di luar batas DAS.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Hujan rata-rata DAS, P̄, adalah kedalaman hujan wilayah dalam milimeter (mm) yang mewakili luas tangkapan selama periode pengamatan. Untuk Thiessen, Pᵢ adalah hujan di penakar ke-i dalam mm, Aᵢ adalah luas poligon pengaruh dalam kilometer persegi (km²), dan A adalah luas DAS dalam km²; bobot wᵢ = Aᵢ ÷ A tidak berdimensi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Metode Thiessen dihitung dengan P̄ = Σ(Aᵢ × Pᵢ) ÷ A. Metode isohyet dihitung dengan P̄ = Σ(Aⱼ × Pⱼ) ÷ A, dengan Aⱼ luas pita ke-j dan Pⱼ hujan rata-rata pita, lazimnya rerata dua nilai isohyet pembatas; gambar batas DAS dan isohyet, ukur luas tiap bagian, lalu jumlahkan hasil kali luas dan hujannya.</p>

<h4>Contoh &amp; latihan</h4>
<p>DAS seluas 10 km² memiliki tiga poligon Thiessen: A₁ = 2 km² dengan P₁ = 80 mm, A₂ = 5 km² dengan P₂ = 100 mm, dan A₃ = 3 km² dengan P₃ = 120 mm. Maka P̄ = [(2 × 80) + (5 × 100) + (3 × 120)] ÷ 10 = 1.020 ÷ 10 = 102 mm. Dengan isohyet, tiga pita seluas 2, 5, dan 3 km² memiliki hujan rata-rata masing-masing 70, 90, dan 110 mm; P̄ = [(2 × 70) + (5 × 90) + (3 × 110)] ÷ 10 = 920 ÷ 10 = 92 mm. Latihan: hitung P̄ Thiessen untuk luas 4, 3, dan 3 km² serta hujan 75, 95, dan 105 mm.</p>

<h4>Batas Cakupan</h4>
<p>Thiessen menganggap hujan seragam di dalam tiap poligon, sedangkan ketelitian isohyet bergantung pada kerapatan penakar dan mutu interpolasi. Subbab ini tidak membahas materi Buku 16 tentang drainase umum maupun Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Hujan rata-rata menjadi masukan analisis frekuensi pada Subbab B; Sumber: Triatmodjo, B. (2008), <em>Hidrologi Terapan</em>, ISBN 979-8451-40-7, Bab 2 dan Bab 4.</p>

</details>

<details>
<summary><h3>B. Analisis frekuensi hujan rencana Gumbel dan Log-Pearson Tipe III</h3></summary>

<p><strong>Brief:</strong> Analisis frekuensi menghubungkan seri maksimum hujan dengan peluang terlampaui dan kala ulang. Gumbel diterapkan pada variat hujan, sedangkan Log-Pearson Tipe III menggunakan logaritma data dan faktor frekuensi yang dipengaruhi kemencengan.</p>

<h4>Tujuan</h4>
<p>Menaksir kedalaman hujan rencana untuk kala ulang yang ditetapkan dari seri maksimum tahunan yang layak. Perhitungan harus mencatat panjang data, parameter sampel, bentuk distribusi, dan satuan hasil.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pembentukan seri maksimum tahunan dengan durasi tetap dan tanpa pencampuran periode pencatatan.</li>
<li>Perhitungan rerata, simpangan baku, serta faktor frekuensi Gumbel.</li>
<li>Transformasi logaritmik dan estimasi koefisien kemencengan untuk Log-Pearson Tipe III.</li>
<li>Penetapan peluang tahunan p = 1 ÷ T dan pemeriksaan kewajaran ekstrapolasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kala ulang T dinyatakan dalam tahun dan peluang terlampaui tahunan p = 1 ÷ T. H adalah hujan rencana dalam mm, H̄ rerata sampel dalam mm, s simpangan baku sampel dalam mm, sedangkan log H adalah logaritma basis 10 dari hujan; koefisien kemencengan Cₛ tidak berdimensi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk Gumbel, Hₜ = H̄ + Kₜs, dengan Kₜ = (yₜ − yₙ) ÷ Sₙ dan yₜ = −ln[−ln(1 − 1 ÷ T)]; yₙ dan Sₙ ditentukan menurut ukuran sampel. Untuk Log-Pearson Tipe III, log Hₜ = log H̄ + Kₜslog, dengan Kₜ dipilih dari tabel atau perhitungan distribusi berdasarkan T dan Cₛ; transformasikan kembali Hₜ = 10^(log Hₜ), lalu uji kesesuaiannya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk contoh Gumbel, anggap H̄ = 100 mm, s = 20 mm, T = 10 tahun, yₙ = 0,577, dan Sₙ = 1,282. Diperoleh yₜ = −ln[−ln(0,9)] = 2,250, Kₜ = (2,250 − 0,577) ÷ 1,282 = 1,305, sehingga H₁₀ = 100 + (1,305 × 20) = 126,1 mm. Untuk Log-Pearson, misalkan rerata log H = 2,000, slog = 0,100, dan faktor tabel K₁₀ = 1,25 untuk Cₛ sampel; log H₁₀ = 2,000 + (1,25 × 0,100) = 2,125, sehingga H₁₀ = 10^2,125 = 133,35 mm. Latihan: hitung hujan Gumbel T = 25 tahun untuk H̄ = 110 mm, s = 18 mm, yₙ = 0,540, Sₙ = 1,150, dan y₂₅ = 3,199.</p>

<h4>Batas Cakupan</h4>
<p>Estimasi kala ulang yang jauh melampaui panjang seri memiliki ketidakpastian besar; faktor Gumbel sampel terbatas harus mengikuti jumlah data, sedangkan faktor Log-Pearson harus sesuai konvensi log dan tabel yang digunakan. Subbab ini tidak membahas materi Buku 16 tentang drainase umum maupun Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Hujan rencana terpilih menjadi dasar pengujian distribusi pada Subbab C dan pembentukan IDF pada Subbab D; Sumber: Soemarto, C. D. (1995), <em>Hidrologi Teknik</em> (Ed. 2), ISBN 32-00-219-8, Bab 5 dan Bab 7.</p>

</details>

<details>
<summary><h3>C. Uji kesesuaian distribusi Chi-Kuadrat dan Smirnov-Kolmogorov</h3></summary>

<p><strong>Brief:</strong> Uji kesesuaian membandingkan distribusi peluang teoritis dengan data hujan teramati. Chi-Kuadrat mengevaluasi frekuensi pada kelas, sedangkan Smirnov-Kolmogorov mengevaluasi selisih maksimum fungsi distribusi kumulatif.</p>

<h4>Tujuan</h4>
<p>Menilai apakah distribusi terpilih cukup sesuai untuk digunakan dalam penaksiran hujan rencana pada tingkat signifikansi yang dinyatakan. Keputusan uji harus menyebut statistik, derajat kebebasan atau nilai kritis, dan kriteria penerimaan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Penyusunan kelas data dan frekuensi harapan untuk uji Chi-Kuadrat.</li>
<li>Pengurangan derajat kebebasan karena parameter distribusi ditaksir dari data.</li>
<li>Pengurutan data dan perhitungan selisih kumulatif empiris-teoritis pada uji Smirnov-Kolmogorov.</li>
<li>Penentuan nilai kritis menurut taraf nyata dan ukuran sampel, bukan hanya perbandingan visual.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Oᵢ adalah frekuensi teramati kelas ke-i dan Eᵢ frekuensi harapannya; k menyatakan jumlah kelas, m jumlah parameter yang ditaksir, dan ν = k − m − 1 adalah derajat kebebasan Chi-Kuadrat. Dmaks adalah selisih absolut maksimum antara peluang kumulatif empiris dan teoritis, sedangkan n adalah jumlah data.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Statistik Chi-Kuadrat ialah χ²hitung = Σ[(Oᵢ − Eᵢ)² ÷ Eᵢ], dengan syarat frekuensi harapan memadai untuk pendekatan yang digunakan. Untuk Smirnov-Kolmogorov, hitung Dmaks = maksimum |F₀(xᵢ) − Fₙ(xᵢ)|; distribusi tidak ditolak apabila χ²hitung &le; χ²kritis atau Dmaks &le; Dkritis pada taraf nyata yang ditetapkan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam uji Chi-Kuadrat dengan empat kelas, frekuensi teramati adalah 8, 12, 11, dan 9, sedangkan frekuensi harapan tiap kelas 10; χ²hitung = [(8 − 10)² + (12 − 10)² + (11 − 10)² + (9 − 10)²] ÷ 10 = 10 ÷ 10 = 1,00. Jika m = 2, ν = 4 − 2 − 1 = 1; pada α = 0,05, χ²kritis = 3,841, sehingga distribusi tidak ditolak. Untuk uji Smirnov-Kolmogorov, misalkan n = 25 menghasilkan Dmaks = 0,080; pendekatan Dkritis = 1,36 ÷ √25 = 0,272, sehingga Dmaks &lt; Dkritis dan distribusi tidak ditolak. Latihan: bandingkan χ²hitung = 4,2 dengan nilai kritis 5,99 dan nyatakan keputusan.</p>

<h4>Batas Cakupan</h4>
<p>Keputusan uji dipengaruhi panjang seri, pembentukan kelas, parameter taksiran, dan taraf nyata; nilai kritis pendekatan Kolmogorov-Smirnov perlu disesuaikan bila parameter distribusi ditaksir dari sampel. Subbab ini tidak membahas materi Buku 16 tentang drainase umum maupun Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Hasil uji menentukan distribusi hujan yang dipakai untuk IDF pada Subbab D; Sumber: Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, ISBN 979-731-137-6, Bab 7 dan Bab 8.</p>

</details>

<details>
<summary><h3>D. Konstruksi kurva IDF dengan persamaan Mononobe, Talbot, dan Sherman</h3></summary>

<p><strong>Brief:</strong> Kurva IDF menyajikan hubungan intensitas hujan, durasi, dan kala ulang untuk analisis kapasitas drainase. Persamaan Mononobe mengubah hujan harian rencana menjadi intensitas berdurasi pendek, sedangkan Talbot dan Sherman merupakan bentuk empiris yang parameternya ditaksir dari data atau kurva acuan.</p>

<h4>Tujuan</h4>
<p>Menyusun intensitas hujan untuk beberapa durasi dan kala ulang yang mencakup waktu konsentrasi daerah tangkapan. Parameter kurva harus diperoleh dari data yang relevan dan diperiksa agar hubungan intensitas-durasi konsisten.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Konversi hujan 24 jam menjadi intensitas untuk durasi pendek dengan pendekatan Mononobe.</li>
<li>Penaksiran konstanta Talbot dan parameter Sherman dari pasangan durasi-intensitas.</li>
<li>Penyusunan kurva terpisah menurut kala ulang serta pemeriksaan tren antar-durasi.</li>
<li>Pemilihan intensitas untuk Metode Rasional berdasarkan durasi yang terkait waktu konsentrasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>i adalah intensitas hujan dalam milimeter per jam (mm/jam), t durasi dalam jam (jam), dan R₂₄ hujan maksimum 24 jam dalam mm untuk kala ulang tertentu. a dan b pada Talbot, serta a dan n pada Sherman, adalah parameter empiris yang satuannya bergantung pada bentuk persamaan dan satuan t.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Mononobe: i = (R₂₄ ÷ 24) × (24 ÷ t)^(2 ÷ 3). Talbot: i = a ÷ (t + b), sedangkan Sherman: i = a ÷ tⁿ; masukkan data durasi dan hujan rencana, hitung intensitas, taksir parameter empiris, lalu bandingkan kurva terhadap pengamatan atau sumber regional dan hindari ekstrapolasi tanpa dukungan data.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk R₂₄ = 120 mm dan t = 2 jam, Mononobe memberi i = (120 ÷ 24) × (24 ÷ 2)^(2 ÷ 3) = 5 × 12^(2 ÷ 3) = 26,21 mm/jam; hujan berdurasi dua jam yang tersirat adalah 52,41 mm. Jika hasil pencocokan data setempat memberi Talbot a = 600 dan b = 10, maka i = 600 ÷ (2 + 10) = 50 mm/jam. Dengan parameter Sherman a = 100 dan n = 0,6, i = 100 ÷ 2^0,6 = 65,98 mm/jam. Kedua contoh empiris hanya berlaku untuk satuan durasi dan rentang pencocokan parameter yang digunakan. Latihan: hitung intensitas Mononobe untuk R₂₄ = 150 mm dan t = 3 jam.</p>

<h4>Batas Cakupan</h4>
<p>Mononobe adalah pendekatan konversi yang mengandaikan bentuk perubahan intensitas terhadap durasi, bukan pengganti kurva lokal hasil pengamatan; Talbot dan Sherman hanya sah pada rentang data kalibrasinya. Subbab ini tidak membahas materi Buku 16 tentang drainase umum maupun Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Kurva IDF menyediakan intensitas untuk debit puncak Metode Rasional dan distribusi hujan Subbab E; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <em>Applied Hydrology</em>, ISBN 0-07-010810-2, Chapter 14 dan Chapter 15.</p>

</details>

<details>
<summary><h3>E. Distribusi hujan jam-jaman dengan Alternating Block Method dan Tanimoto</h3></summary>

<p><strong>Brief:</strong> Hujan rencana berdurasi total perlu diubah menjadi urutan hujan per interval untuk membentuk masukan hidrologi. Alternating Block Method menyusun blok hujan dari kurva kedalaman-durasi, sedangkan pola Tanimoto membagi kedalaman total menurut proporsi waktu yang ditetapkan dari pola rujukan atau data setempat.</p>

<h4>Tujuan</h4>
<p>Menghasilkan deret kedalaman hujan per jam yang jumlahnya sama dengan hujan rencana total dan memiliki posisi puncak yang dinyatakan. Deret tersebut dapat digunakan sebagai masukan perhitungan limpasan berbasis hidrograf.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Konversi kurva IDF menjadi kedalaman kumulatif pada durasi kelipatan interval.</li>
<li>Pengurangan kedalaman kumulatif berurutan untuk memperoleh blok hujan inkremental.</li>
<li>Penempatan blok terbesar di sekitar waktu puncak dengan urutan selang-seling.</li>
<li>Normalisasi proporsi pola Tanimoto dan pemeriksaan jumlah hujan serta resolusi waktu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rₖ adalah kedalaman kumulatif sampai interval ke-k dalam mm, sedangkan ΔRₖ = Rₖ − Rₖ₋₁ adalah kedalaman inkremental dalam mm. Δt adalah panjang interval dalam jam, iₖ = ΔRₖ ÷ Δt intensitas interval dalam mm/jam, dan fₖ adalah fraksi pola distribusi tanpa satuan dengan Σfₖ = 1.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pada Alternating Block Method, hitung Rₖ = iₖ × kΔt, tentukan ΔRₖ dari selisih kedalaman kumulatif, urutkan blok dari terbesar ke terkecil, lalu letakkan blok terbesar pada interval puncak dan blok selanjutnya bergantian di kanan-kiri. Untuk pola Tanimoto, gunakan fₖ yang ditetapkan dari pola rujukan atau pengamatan lokal, kemudian ΔRₖ = fₖ × Rtotal; verifikasi ΣΔRₖ = Rtotal sebelum menghitung intensitas tiap interval.</p>

<h4>Contoh &amp; latihan</h4>
<p>Alternating Block Method menghasilkan empat blok inkremental 12, 8, 6, dan 4 mm untuk hujan total 30 mm. Dengan blok terbesar pada interval kedua dan penempatan selang-seling, urutan empat interval menjadi 6, 12, 8, dan 4 mm; jumlahnya 30 mm dan, untuk Δt = 1 jam, intensitasnya masing-masing 6, 12, 8, dan 4 mm/jam. Pada pola Tanimoto contoh, fraksi empat jam ditetapkan 0,10; 0,30; 0,40; dan 0,20, sehingga untuk Rtotal = 30 mm diperoleh kedalaman 3, 9, 12, dan 6 mm; jumlahnya 30 mm. Latihan: susun empat blok 14, 9, 5, dan 2 mm dengan puncak pada interval ketiga.</p>

<h4>Batas Cakupan</h4>
<p>Hasil Alternating Block bergantung pada kurva kedalaman-durasi dan posisi puncak yang dipilih, sedangkan pola Tanimoto harus merujuk pada definisi atau pola lokal yang digunakan karena proporsinya tidak universal. Subbab ini tidak membahas materi Buku 16 tentang drainase umum maupun Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Distribusi waktu hujan ini menjadi masukan transformasi hujan-limpasan dan pembentukan HSPW pada pembahasan berikutnya; Sumber: Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, ISBN 978-0-07-135471-4, Chapter 5 dan Chapter 6.</p>

</details>
</details>

<details>
<summary><h2>Bab 3: Koefisien Pengaliran (C) dan Kehilangan Hujan pada Lahan Perkotaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemilihan koefisien pengaliran serta pengubahan hujan bruto menjadi hujan efektif untuk analisis debit dengan Metode Rasional dan hidrograf satuan sintetis (HSS). Parameter perlu disesuaikan dengan kondisi DAS, data setempat, dan ketentuan perencanaan drainase PUPR yang berlaku.</p>

<details>
<summary><h3>A. Makna fisik koefisien limpasan C dan pengaruh tata guna lahan</h3></summary>

<p><strong>Brief:</strong> Menguraikan arti C sebagai parameter respons limpasan langsung dan cara mengaitkannya dengan karakter permukaan perkotaan.</p>

<h4>Tujuan</h4>
<p>Setelah mempelajari subbab ini, pembaca dapat menjelaskan arti fisik C dan memilih nilai awal yang konsisten dengan kondisi permukaan DAS. Pembaca juga dapat mengidentifikasi faktor yang membuat nilai C terpilih perlu diuji atau dikalibrasi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>C merangkum proporsi hujan yang menjadi limpasan langsung untuk suatu kejadian dan kondisi DAS tertentu.</li>
<li>Permukaan kedap seperti atap dan perkerasan umumnya memiliki C lebih tinggi daripada tanah terbuka atau ruang hijau yang berinfiltrasi.</li>
<li>Kemiringan medan, pemadatan tanah, konektivitas saluran, kelembapan awal, dan penyimpanan permukaan mengubah respons limpasan.</li>
<li>Nilai C dipilih menurut penggunaan lahan, skala DAS, durasi hujan, dan kala ulang; tabel acuan bukan pengganti pemeriksaan lapangan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Koefisien pengaliran C adalah perbandingan tak berdimensi antara volume limpasan langsung dan volume hujan bruto pada daerah tangkapan serta kejadian yang ditinjau. Dalam Metode Rasional, C digunakan sebagai faktor empiris untuk menghubungkan intensitas hujan dengan debit puncak, bukan sebagai ukuran tetap sifat satu jenis tanah. Luas A dinyatakan dalam hektare atau km², intensitas i dalam mm/jam, dan debit Q dalam m³/detik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan volume sederhana, C = V<sub>limpasan</sub> ÷ V<sub>hujan</sub>; untuk debit puncak Metode Rasional, Q = 0,00278 C i A jika A dalam hektare, atau Q = 0,278 C i A jika A dalam km². Tentukan batas DAS dan tutupan lahannya, pilih C awal dari acuan yang sesuai, lalu periksa kecocokannya dengan kondisi permukaan dan data debit atau genangan yang tersedia.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah DAS seluas 12 ha (120.000 m²) menerima hujan merata 40 mm sehingga volume hujan bruto = 0,040 m × 120.000 m² = 4.800 m³. Jika pengukuran menghasilkan limpasan langsung 1.440 m³, maka koefisien pengaliran terukur C = 1.440 ÷ 4.800 = 0,30. Latihan: hitung C apabila hujan 55 mm pada area 2 ha menghasilkan limpasan langsung 550 m³.</p>

<h4>Batas Cakupan</h4>
<p>Rumus volume tersebut menganggap hujan bruto dan limpasan mewakili batas DAS serta periode kejadian yang sama; penyimpanan dan aliran dasar harus dipisahkan bila berarti. Subbab ini tidak membahas materi Buku 16 tentang drainase umum maupun Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Pemilihan C menjadi masukan untuk pembobotan pada subbab B dan perhitungan debit pada bab Metode Rasional; Sumber: Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, ISBN 979-731-137-6, Bab 7.</p>

</details>

<details>
<summary><h3>B. Perhitungan koefisien pengaliran komposit untuk DAS majemuk</h3></summary>

<p><strong>Brief:</strong> Menetapkan C rata-rata berbobot untuk daerah tangkapan yang tersusun atas beberapa kelas tutupan atau sub-DAS.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung C komposit dari luas dan nilai C tiap bagian DAS, dengan hasil yang dapat ditelusuri. Pembaca dapat memeriksa bahwa seluruh bagian luas telah tercakup dan satuan luas seragam.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pembobotan dilakukan berdasarkan luas setiap kelas lahan, bukan berdasarkan jumlah kelas atau nilai C yang paling dominan.</li>
<li>Batas kelas lahan perlu saling lepas dan bersama-sama mencakup seluruh daerah tangkapan yang dianalisis.</li>
<li>Jika karakteristik limpasan berbeda antarsub-DAS, pembobotan luas tidak menggantikan penelusuran waktu tempuh dan debit masing-masing bagian.</li>
<li>Perubahan tata guna lahan dihitung ulang pada kelas yang berubah, sementara luas dan C bagian lain tetap diperiksa.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>C<sub>komposit</sub> adalah koefisien pengaliran rata-rata berbobot luas bagi DAS majemuk. C<sub>j</sub> adalah koefisien bagian ke-j yang tak berdimensi, A<sub>j</sub> adalah luas bagian ke-j dalam ha atau km², dan A<sub>total</sub> = ΣA<sub>j</sub> adalah luas DAS dalam satuan yang sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung C<sub>komposit</sub> = Σ(C<sub>j</sub>A<sub>j</sub>) ÷ ΣA<sub>j</sub>. Susun tabel kelas tutupan, luas, dan C; hitung setiap hasil kali C<sub>j</sub>A<sub>j</sub>; jumlahkan pembilang serta luas; kemudian verifikasi bahwa C<sub>komposit</sub> berada di antara C terkecil dan terbesar.</p>

<h4>Contoh &amp; latihan</h4>
<p>DAS seluas 20 ha terdiri atas atap dan jalan 5 ha dengan C = 0,90, kawasan terbangun berhalaman 9 ha dengan C = 0,55, serta ruang hijau 6 ha dengan C = 0,20. Maka C<sub>komposit</sub> = [(0,90 × 5) + (0,55 × 9) + (0,20 × 6)] ÷ 20 = (4,50 + 4,95 + 1,20) ÷ 20 = 0,5325. Latihan: hitung C komposit untuk 3 ha permukaan kedap C = 0,85 dan 7 ha lahan terbuka C = 0,25.</p>

<h4>Batas Cakupan</h4>
<p>Pembobotan ini sesuai untuk penggunaan C rata-rata dalam pendekatan yang menganggap kontribusi hujan dan respons DAS cukup sebanding; perbedaan waktu konsentrasi yang besar menuntut analisis sub-DAS lebih lanjut. Subbab ini tidak membahas materi Buku 16 tentang drainase umum maupun Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Nilai komposit mendukung estimasi debit puncak dan harus konsisten dengan pemilihan kala ulang pada subbab C; Sumber: BSN (2016), <em>SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana</em>, Pasal 4 dan 5.</p>

</details>

<details>
<summary><h3>C. Faktor koreksi kala ulang Cf pada hujan ekstrem perkotaan</h3></summary>

<p><strong>Brief:</strong> Menjelaskan penggunaan faktor koreksi C<sub>f</sub> secara terkendali ketika nilai C acuan disesuaikan untuk kala ulang atau tingkat ekstrem tertentu.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan koreksi C dari penentuan hujan rancangan dan dapat menghitung C terkoreksi berdasarkan faktor yang ditetapkan oleh pedoman atau kajian setempat. Pembaca juga dapat mendokumentasikan sumber faktor dan batas penerapannya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>C<sub>f</sub> adalah faktor pengali tanpa satuan, bukan koefisien limpasan baru yang bebas dipilih.</li>
<li>Hujan rancangan untuk kala ulang tertentu ditentukan melalui analisis frekuensi; koreksi C tidak menggantikan langkah tersebut.</li>
<li>Nilai koreksi hanya digunakan jika metode, tabel, atau pedoman proyek secara jelas menetapkannya untuk kondisi yang dianalisis.</li>
<li>Penerapan koreksi harus menghindari penghitungan ganda apabila C acuan atau intensitas hujan telah memuat penyesuaian yang sama.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>C<sub>f</sub> adalah faktor koreksi tak berdimensi yang diterapkan pada C acuan sesuai prosedur yang dinyatakan secara eksplisit. C<sub>acuan</sub> dan C<sub>koreksi</sub> masing-masing merupakan koefisien tanpa satuan, dengan hubungan C<sub>koreksi</sub> = C<sub>acuan</sub>C<sub>f</sub>; T adalah kala ulang dalam tahun. Faktor ini tidak memiliki satu rumus universal yang berlaku untuk semua wilayah dan pedoman.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jika pedoman proyek menetapkan C<sub>f</sub> untuk kala ulang T, gunakan C<sub>koreksi</sub> = C<sub>acuan</sub> × C<sub>f</sub>, dengan pemeriksaan bahwa hasil tidak melampaui batas fisik yang diizinkan oleh metode. Tetapkan T dan sumber faktor terlebih dahulu, cari atau interpolasikan C<sub>f</sub> menurut prosedur sumber, kemudian hitung debit dengan intensitas hujan yang juga sesuai dengan T dan durasi rencana.</p>

<h4>Contoh &amp; latihan</h4>
<p>Misalkan pedoman proyek yang telah disahkan memberikan C<sub>f</sub> = 1,10 untuk T = 25 tahun; angka ini hanya ilustrasi, bukan nilai baku nasional. Untuk C<sub>acuan</sub> = 0,60, diperoleh C<sub>koreksi</sub> = 0,60 × 1,10 = 0,66. Jika i = 110 mm/jam dan A = 8 ha, debit Rasional menjadi Q = 0,00278 × 0,66 × 110 × 8 = 1,615 m³/detik. Latihan: hitung C terkoreksi jika C acuan 0,48 dan faktor dalam pedoman proyek 1,08.</p>

<h4>Batas Cakupan</h4>
<p>Contoh hanya menunjukkan operasi aritmetika setelah faktor ditetapkan; C<sub>f</sub> tidak boleh diadopsi dari ilustrasi tanpa dasar pedoman atau kalibrasi yang dapat dipertanggungjawabkan. Subbab ini tidak membahas materi Buku 16 tentang drainase umum maupun Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Hasil koreksi digunakan bersama intensitas hujan rancangan dan C komposit, sedangkan dasar pemilihan T dirujuk pada SNI; Sumber: BSN (2016), <em>SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana</em>, Pasal 5, 6, dan 7.</p>

</details>

<details>
<summary><h3>D. Pemisahan abstraksi awal dan laju infiltrasi dengan indeks Phi</h3></summary>

<p><strong>Brief:</strong> Memperkenalkan indeks Φ sebagai pendekatan kehilangan hujan konstan setelah abstraksi awal untuk memisahkan hujan bruto dari bagian yang menjadi limpasan efektif.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung kedalaman hujan efektif dari deret hujan per interval setelah mengurangkan abstraksi awal dan kehilangan dengan indeks Φ. Pembaca dapat menjelaskan keterbatasan pendekatan kehilangan konstan pada permukaan perkotaan yang beragam.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Abstraksi awal mencakup pembasahan, tampungan cekungan, dan kehilangan sebelum limpasan terukur terbentuk.</li>
<li>Indeks Φ mewakili laju kehilangan rata-rata selama interval hujan yang menghasilkan limpasan, bukan laju infiltrasi sesaat yang terukur langsung.</li>
<li>Interval tanpa hujan tidak menambah hujan efektif; kehilangan tidak boleh menghasilkan kedalaman efektif negatif.</li>
<li>Penentuan Φ dapat dilakukan dari neraca kejadian jika hujan efektif terukur atau diperkirakan setelah abstraksi awal diketahui.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Ia adalah kedalaman abstraksi awal dalam mm, sedangkan Φ adalah indeks kehilangan konstan dalam mm/jam. P<sub>k</sub> ialah kedalaman hujan bruto pada interval ke-k dalam mm, Δt ialah panjang interval dalam jam, dan P<sub>e,k</sub> ialah hujan efektif interval dalam mm. Φ merupakan parameter ringkas kejadian dan tidak identik dengan kapasitas infiltrasi tanah pada setiap saat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk interval sebelum abstraksi awal terpenuhi, P<sub>e,k</sub> = 0; setelahnya, P<sub>e,k</sub> = maks[0, P<sub>k</sub> − ΦΔt], dengan jumlah hujan bruto kumulatif terlebih dahulu mengurangi Ia. Secara neraca kejadian, Φ = (P<sub>total</sub> − Ia − P<sub>efektif,total</sub>) ÷ t<sub>limpasan</sub> jika kehilangan sisa dianggap konstan; tentukan Ia, identifikasi interval limpasan, lalu hitung ulang setiap interval dan pastikan ΣP<sub>e,k</sub> sesuai neraca.</p>

<h4>Contoh &amp; latihan</h4>
<p>Selama tiga interval masing-masing 0,5 jam, hujan tercatat 8, 12, dan 6 mm; gunakan Ia = 5 mm dan Φ = 4 mm/jam. Interval pertama menghabiskan 5 mm untuk Ia sehingga sisa 3 mm menjadi efektif; interval kedua menghasilkan 12 − (4 × 0,5) = 10 mm; interval ketiga menghasilkan 6 − 2 = 4 mm. Maka hujan efektif total = 3 + 10 + 4 = 17 mm, dengan asumsi Φ belum bekerja pada interval pertama saat Ia dipenuhi, sehingga neraca hujan bruto total 26 mm terdiri atas 5 mm Ia, 4 mm kehilangan Φ pada interval kedua dan ketiga, serta 17 mm efektif. Latihan: hitung hujan efektif untuk interval 4, 9, dan 7 mm, masing-masing 1 jam, dengan Ia = 6 mm dan Φ = 2 mm/jam.</p>

<h4>Batas Cakupan</h4>
<p>Model Φ menganggap kehilangan konstan selama periode yang dianalisis dan hanya layak bila asumsi tersebut memadai untuk tujuan perhitungan; kondisi tanah dan konektivitas permukaan dapat menyebabkan kehilangan berubah terhadap waktu. Subbab ini tidak membahas materi Buku 16 tentang drainase umum maupun Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Indeks Φ menyediakan salah satu cara membentuk hujan efektif untuk prosedur subbab E; Sumber: Chow, V. T., Maidment, D. R., dan Mays, L. W. (1988), <em>Applied Hydrology</em>, ISBN 0-07-010810-2, Bab 4 dan 5.</p>

</details>

<details>
<summary><h3>E. Penentuan hujan efektif (Re) per interval waktu untuk input HSS</h3></summary>

<p><strong>Brief:</strong> Menyusun deret hujan efektif berinterval seragam sebagai masukan HSS, dengan kehilangan hujan dan pemeriksaan neraca yang dinyatakan secara terbuka.</p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengubah hujan bruto menjadi deret R<sub>e</sub> per interval yang satuan dan waktunya sesuai dengan hidrograf satuan. Pembaca dapat menguji konsistensi kedalaman total efektif sebelum melakukan konvolusi HSS.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Hujan bruto per interval harus mengikuti resolusi waktu data dan memiliki zona waktu serta satuan yang konsisten.</li>
<li>Abstraksi awal dikurangkan sekali secara kumulatif, sedangkan kehilangan infiltrasi atau indeks Φ diterapkan pada interval yang relevan.</li>
<li>R<sub>e</sub> tidak boleh negatif; jumlahnya harus sama dengan kedalaman efektif hasil neraca kejadian.</li>
<li>Durasi blok hujan efektif harus sesuai dengan durasi hujan satuan HSS atau diselaraskan melalui prosedur diskretisasi yang dinyatakan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>R<sub>e,k</sub> adalah kedalaman hujan efektif pada interval ke-k dalam mm, dan Δt adalah durasi interval dalam jam. P<sub>k</sub> adalah hujan bruto interval dalam mm; Ia ialah abstraksi awal kumulatif dalam mm; f<sub>k</sub> adalah laju kehilangan yang diterapkan pada interval dalam mm/jam. Deret R<sub>e,k</sub> merepresentasikan masukan hujan langsung ke DAS untuk konvolusi dengan HSS.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan R<sub>e,k</sub> = maks[0, P<sub>k</sub> − L<sub>Ia,k</sub> − f<sub>k</sub>Δt], dengan L<sub>Ia,k</sub> merupakan bagian abstraksi awal yang dialokasikan pada interval k dan ΣL<sub>Ia,k</sub> &le; Ia. Terapkan Ia secara kronologis sampai terpenuhi, hitung kehilangan interval, bentuk R<sub>e,k</sub>, lalu periksa ΣR<sub>e,k</sub> = P<sub>total</sub> − Ia − kehilangan lanjutan untuk interval yang menghasilkan limpasan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hujan bruto tiga interval 30 menit adalah 10, 18, dan 12 mm; tetapkan Ia = 6 mm dan f = 4 mm/jam. Pada interval pertama, 6 mm memenuhi Ia dan sisa hujan efektifnya 10 − 6 − (4 × 0,5) = 2 mm; interval kedua menghasilkan 18 − 2 = 16 mm; interval ketiga menghasilkan 12 − 2 = 10 mm. Jadi deret R<sub>e</sub> = (2, 16, 10) mm dan totalnya 28 mm, sama dengan 40 − 6 − 6 mm kehilangan lanjutan. Latihan: bentuk deret R<sub>e</sub> untuk hujan 7, 15, dan 9 mm tiap 30 menit, dengan Ia = 4 mm dan f = 3 mm/jam.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan interval ini memerlukan aturan alokasi Ia yang konsisten dan tidak boleh mencatat abstraksi yang sama lebih dari sekali; hasilnya bergantung pada resolusi waktu hujan. Subbab ini tidak membahas materi Buku 16 tentang drainase umum maupun Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Deret R<sub>e</sub> menjadi masukan HSS pada bab hidrograf dan perlu diselaraskan dengan durasi hujan satuan; Sumber: Natakusumah, D. K. dkk. (2011), <em>Prosedur Umum Perhitungan HSS ITB-1 dan ITB-2</em>, Jurnal Teknik Sipil ITB, 18(3).</p>

</details>
</details>

<details>
<summary><h2>Bab 4: Waktu Konsentrasi (tc) dan Waktu Kelambatan DAS Perkotaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penaksiran waktu tempuh limpasan dari titik terjauh hingga outlet serta waktu kelambatan yang digunakan dalam analisis hidrologi perkotaan. Nilai tersebut menghubungkan durasi hujan rencana dengan Metode Rasional dan pembentukan hidrograf satuan sintetis (HSS), dengan penerapan yang perlu diselaraskan dengan pedoman PUPR dan SNI.</p>

<details>
<summary><h3>A. Komponen waktu aliran permukaan (to) dan waktu aliran saluran (td)</h3></summary>

<p><strong>Brief:</strong> Memecah waktu konsentrasi menjadi waktu tempuh pada permukaan lahan dan waktu tempuh di jaringan saluran.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung tc dari lintasan hidrologis terjauh dengan menjumlahkan komponen waktu aliran yang relevan. Hasilnya dinyatakan dalam menit atau jam dan digunakan konsisten pada analisis debit rencana.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Waktu aliran permukaan to mencakup limpasan lembaran dan aliran dangkal terkonsentrasi sebelum mencapai saluran.</li>
<li>Waktu aliran saluran td dihitung per ruas berdasarkan panjang lintasan dan kecepatan aliran representatif.</li>
<li>Lintasan pengendali dipilih dari titik tangkapan terjauh secara hidrologis, bukan semata-mata titik terjauh secara geometris.</li>
<li>Perubahan kekasaran, kemiringan, penutup lahan, dan geometri saluran menuntut pembagian lintasan menjadi beberapa ruas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Waktu konsentrasi tc ialah waktu yang diperlukan limpasan dari titik hidrologis terjauh untuk mencapai outlet; untuk lintasan berurutan, tc = Σti = to + td. Notasi to dan td menyatakan waktu aliran permukaan dan saluran, masing-masing dalam detik (s) atau menit (menit), sedangkan panjang L dalam meter (m) dan kecepatan v dalam meter per detik (m/s).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk ruas saluran dengan kecepatan yang dianggap tetap, td = L ÷ v; apabila kecepatan berubah, td = Σ(Li ÷ vi), lalu tc = to + td. Petakan lintasan, tentukan batas tiap jenis aliran, hitung waktu pada setiap ruas, samakan satuan, dan jumlahkan hanya ruas yang berada pada lintasan pengendali.</p>

<h4>Contoh &amp; latihan</h4>
<p>Lintasan memiliki to = 12 menit, lalu dua ruas saluran: L1 = 180 m dengan v1 = 0,60 m/s dan L2 = 240 m dengan v2 = 0,80 m/s; td = 180 ÷ 0,60 + 240 ÷ 0,80 = 300 + 300 = 600 s = 10 menit, sehingga tc = 12 + 10 = 22 menit. Latihan: hitung tc jika to = 9 menit dan satu ruas saluran sepanjang 360 m dialiri dengan v = 0,75 m/s.</p>

<h4>Batas Cakupan</h4>
<p>Penjumlahan ini mengasumsikan lintasan dapat direpresentasikan oleh ruas berurutan dan kecepatan tiap ruas cukup terwakili oleh nilai yang dipilih. Uraian dibatasi pada waktu tempuh, bukan materi Buku 16 tentang drainase umum atau Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Komponen lintasan ini menjadi dasar penggunaan rumus empiris pada Subbab B dan D; Sumber: Triatmodjo, B. (2008), <em>Hidrologi Terapan</em>, ISBN 979-8451-40-7, Bab 4 dan Bab 7.</p>

</details>

<details>
<summary><h3>B. Rumus Kirpich dan Kerby-Hathaway untuk limpasan permukaan</h3></summary>

<p><strong>Brief:</strong> Membandingkan rumus empiris untuk menaksir waktu tempuh pada lintasan permukaan, dengan perhatian pada satuan dan ranah penerapan.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung waktu tempuh menggunakan Kirpich atau Kerby-Hathaway dan mencatat asumsi pemilihan rumus. Hasil perhitungan tidak boleh dipindahkan ke sistem satuan lain tanpa konversi koefisien.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kirpich mengaitkan waktu tempuh dengan panjang lintasan dan kemiringan, serta lazim diterapkan pada DAS kecil dengan alur yang jelas.</li>
<li>Kerby-Hathaway memasukkan koefisien kekasaran permukaan n untuk menggambarkan hambatan limpasan lembaran.</li>
<li>Kemiringan S merupakan beda tinggi dibagi panjang lintasan dan tidak boleh dimasukkan sebagai persen jika rumus mensyaratkan m/m.</li>
<li>Nilai empiris perlu diperiksa terhadap kondisi penutup lahan, skala DAS, dan pedoman teknis yang berlaku.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dalam bentuk metrik yang lazim, persamaan Kirpich ialah tc = 0,0195 L⁰·⁷⁷ S⁻⁰·³⁸⁵ menit, dengan L dalam meter dan S dalam m/m. Bentuk Kerby yang dipakai di sini ialah to = 1,44 (L n ÷ √S)⁰·⁴⁶⁷ menit, dengan L dalam meter, n sebagai koefisien retardansi tak berdimensi, dan S dalam m/m; gunakan bentuk satuan dan koefisien yang sama seperti rujukan perancangan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk Kirpich, ukur panjang lintasan dan beda tinggi, hitung S = ΔH ÷ L, lalu substitusikan L dalam meter ke persamaan metrik. Untuk Kerby-Hathaway, identifikasi ruas limpasan lembaran, pilih n sesuai kondisi permukaan, gunakan L dalam meter pada bentuk persamaan di atas, dan konversikan hasil menit sebelum menjumlahkannya dengan waktu saluran.</p>

<h4>Contoh &amp; latihan</h4>
<p>Lintasan Kirpich memiliki L = 600 m dan ΔH = 12 m, sehingga S = 12 ÷ 600 = 0,020; tc = 0,0195 × 600⁰·⁷⁷ × 0,020⁻⁰·³⁸⁵ = 12,11 menit. Latihan: hitung waktu Kirpich untuk L = 450 m dan ΔH = 9 m, lalu bandingkan hasilnya dengan nilai 12,11 menit.</p>

<h4>Batas Cakupan</h4>
<p>Kirpich bukan pengganti analisis ruas saluran dan dapat memberi hasil yang tidak representatif pada permukaan perkotaan datar atau lintasan dengan banyak perubahan kekasaran. Kerby-Hathaway hanya digunakan dengan koefisien, definisi panjang, dan satuan yang cocok dengan sumber rumus; bab ini tidak membahas Buku 16 drainase umum ataupun Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Perkiraan limpasan permukaan dapat digabung dengan waktu saluran pada Subbab A; Sumber: Subramanya, K. (2013), <em>Engineering Hydrology</em>, edisi ke-4, ISBN 978-1-259-02997-4, Bab 3 dan Bab 6.</p>

</details>

<details>
<summary><h3>C. Metode SCS Lag dan pendekatan kecepatan aliran (velocity method)</h3></summary>

<p><strong>Brief:</strong> Menjelaskan waktu kelambatan SCS dan cara menaksir waktu tempuh melalui kecepatan aliran pada lintasan DAS.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat membedakan waktu kelambatan dari waktu konsentrasi dan menerapkan hubungan empiris SCS dengan satuan yang benar. Mahasiswa juga dapat menghitung waktu tempuh ruas menggunakan kecepatan terukur atau terhitung.</p>

<h4>Poin bahasan</h4>
<ul>
<li>SCS lag menghubungkan panjang hidrologis, bilangan kurva limpasan CN, dan kemiringan rata-rata DAS.</li>
<li>Bentuk SCS yang digunakan dalam contoh memakai panjang dalam kaki, kemiringan dalam persen, dan waktu dalam jam.</li>
<li>Velocity method menghitung waktu tiap ruas sebagai panjang dibagi kecepatan, kemudian menjumlahkan semua ruas lintasan.</li>
<li>Dalam konvensi SCS, hubungan pendekatan tc ≈ tlag ÷ 0,6 harus disebutkan sebagai asumsi, bukan identitas universal.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Waktu kelambatan tlag ialah selang antara pusat massa hujan efektif dan puncak hidrograf dalam konvensi metode SCS; besarnya tidak identik dengan tc. Persamaan SCS yang ditampilkan ialah tlag = L⁰·⁸ (1000 ÷ CN − 9)⁰·⁷ ÷ (1900 √Y) jam, dengan L dalam kaki, CN tak berdimensi, dan Y kemiringan rata-rata dalam persen.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur panjang alur utama hingga outlet, tentukan CN sesuai penggunaan lahan dan kondisi hidrologis, lalu hitung Y = 100 ΔH ÷ L sebagai persen jika ΔH dan L memakai satuan panjang yang sama. Substitusikan data ke rumus SCS; untuk pendekatan kecepatan, hitung t = Σ(Li ÷ vi) dan ubah detik menjadi jam, kemudian gunakan tc ≈ tlag ÷ 0,6 hanya bila konvensi tersebut sesuai kebutuhan analisis.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil L = 3.000 kaki, CN = 75, dan Y = 2%; tlag = 3000⁰·⁸ × (1000 ÷ 75 − 9)⁰·⁷ ÷ (1900 √2) = 0,628 jam = 37,7 menit, sehingga pendekatan tc ≈ 37,7 ÷ 0,6 = 62,8 menit. Latihan: hitung tlag untuk L = 2.500 kaki, CN = 80, dan Y = 1,5%, lalu nyatakan hasil dalam menit.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan SCS bersifat empiris dan memerlukan CN serta kemiringan yang mewakili DAS, sedangkan konversi tlag ke tc bergantung pada definisi hidrograf dan asumsi metode. Pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Perbedaan lag dan waktu konsentrasi membantu memilih parameter hidrograf pada bab HSS; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <em>Applied Hydrology</em>, ISBN 0-07-010810-2, Bab 7 dan Bab 8.</p>

</details>

<details>
<summary><h3>D. Rumus Bransby-Williams dan penentuan waktu tempuh saluran terbuka</h3></summary>

<p><strong>Brief:</strong> Menguraikan estimasi empiris waktu konsentrasi DAS dan perhitungan waktu tempuh aliran pada saluran terbuka.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung taksiran tc dengan Bransby-Williams serta memeriksa waktu tempuh saluran melalui geometri dan kecepatan aliran. Perbandingan kedua pendekatan digunakan untuk menguji kewajaran nilai, bukan untuk mencampur satuan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bentuk Bransby-Williams yang disajikan memakai panjang alur dalam kilometer, luas DAS dalam kilometer persegi, dan kemiringan dalam m/km.</li>
<li>Kecepatan saluran dapat diperoleh dari pengukuran lapangan atau persamaan hidraulika yang sesuai dengan kondisi aliran.</li>
<li>Ruas dengan perubahan penampang, kemiringan, atau kekasaran perlu dihitung terpisah sebelum waktu tempuh dijumlahkan.</li>
<li>Kondisi aliran tak seragam dan pengaruh bangunan harus dipertimbangkan saat memilih kecepatan representatif.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Persamaan Bransby-Williams yang digunakan ialah tc = 0,975 L ÷ (A⁰·¹ S⁰·²) jam, dengan L panjang alur utama dalam kilometer, A luas DAS dalam kilometer persegi, dan S kemiringan alur dalam m/km. Pada saluran terbuka, waktu tempuh ruas td = L ÷ v, dengan L dalam meter dan v dalam m/s; kecepatan rata-rata tidak sama dengan kecepatan maksimum di permukaan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan panjang alur, luas DAS, dan beda tinggi untuk memperoleh S = ΔH ÷ L dalam m/km, lalu masukkan nilai ke persamaan Bransby-Williams dengan unit yang dinyatakan. Untuk saluran, hitung v berdasarkan kondisi aliran dan geometri ruas, tentukan td = Σ(Li ÷ vi), kemudian bandingkan dengan taksiran empiris setelah semua hasil dinyatakan dalam jam atau menit yang sama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan L = 2,0 km, A = 1,5 km², dan S = 10 m/km, tc = 0,975 × 2,0 ÷ (1,5⁰·¹ × 10⁰·²) = 1,181 jam = 70,9 menit. Latihan: hitung waktu tempuh ruas saluran sepanjang 420 m dengan kecepatan rata-rata 0,70 m/s dan bandingkan dengan tc empiris tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Bransby-Williams merupakan rumus empiris DAS dan tidak menggambarkan perubahan hidraulika setiap ruas saluran; penerapannya harus mengikuti definisi satuan dan kriteria sumber yang dipakai. Pembahasan tidak meliputi Buku 16 drainase umum maupun Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Kecepatan ruas saluran melengkapi komponen td pada Subbab A; Sumber: Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, ISBN 978-0-07-135471-4, Bab 4 dan Bab 5.</p>

</details>

<details>
<summary><h3>E. Sensitivitas tc terhadap intensitas hujan rencana I dan debit puncak Qp</h3></summary>

<p><strong>Brief:</strong> Menilai hubungan pemilihan tc dengan intensitas hujan durasi pendek dan estimasi debit puncak Metode Rasional.</p>

<h4>Tujuan</h4>
<p>Mahasiswa dapat menjelaskan pengaruh perubahan tc terhadap intensitas hujan rencana dan menghitung perubahan Qp secara konsisten. Analisis mempertahankan kala ulang, luas DAS, serta koefisien limpasan agar pengaruh tc dapat diisolasi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Dalam Metode Rasional, durasi hujan kritis lazim disetarakan dengan tc untuk memperoleh intensitas yang relevan terhadap respons DAS.</li>
<li>Kurva IDF umumnya menunjukkan intensitas menurun ketika durasi bertambah pada kala ulang yang sama.</li>
<li>Persamaan Qp = 0,00278 C I A menghasilkan debit dalam m³/s untuk I dalam mm/jam dan A dalam hektare.</li>
<li>Perubahan tc dapat mengubah Qp melalui pemilihan I; perubahan C atau A harus dianalisis terpisah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Intensitas hujan rencana I ialah intensitas dari kurva atau persamaan IDF pada kala ulang dan durasi yang ditetapkan, sedangkan Qp ialah debit puncak hasil metode yang digunakan. Dalam persamaan Rasional, C tak berdimensi, I bersatuan mm/jam, A bersatuan hektare, dan faktor 0,00278 mengubah satuan menjadi m³/s.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Qp = 0,00278 C I(tc) A; tentukan tc terlebih dahulu, ambil I dari IDF pada durasi tc dan kala ulang terpilih, lalu hitung Qp. Ulangi untuk tc alternatif dengan C dan A tetap, serta laporkan ΔQp dan perubahan relatif 100 × (Qp₂ − Qp₁) ÷ Qp₁ persen.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk C = 0,70, A = 20 ha, dan tc = 20 menit dengan I = 90 mm/jam, Qp = 0,00278 × 0,70 × 90 × 20 = 3,5028 m³/s; jika tc menjadi 30 menit dan I IDF turun menjadi 70 mm/jam, Qp = 2,7244 m³/s, turun 0,7784 m³/s atau 22,22%. Latihan: hitung Qp untuk C = 0,65, A = 12 ha, dan intensitas IDF 110 mm/jam pada durasi tc hasil perhitungan Anda.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ini berlaku selama asumsi Metode Rasional, termasuk keseragaman hujan efektif dan luas tangkapan yang sesuai, dapat diterima; kurva IDF harus berasal dari analisis data hujan yang sah. Bab ini tidak membahas Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Analisis sensitivitas menghubungkan estimasi tc dengan debit rencana menurut standar nasional; Sumber: BSN (2016), <em>SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana</em>, Pasal 5, 6, dan 7.</p>

</details>
</details>

<details>
<summary><h2>Bab 5: Metode Rasional Klasik untuk Saluran dan Jaringan Drainase Mikro</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan Metode Rasional untuk memperkirakan debit puncak, menelusuri kontribusi daerah tangkapan pada jaringan saluran mikro, dan memeriksa kapasitas hidrauliknya. Penerapannya perlu mengikuti data setempat serta ketentuan teknis PUPR dan SNI yang berlaku; hasilnya dapat menjadi masukan untuk metode hidrologi lanjutan, termasuk HSPW.</p>

<details>
<summary><h3>A. Asumsi dasar dan derivasi rumus Q = 0,278 × C × I × A serta versi hektar</h3></summary>

<p><strong>Brief:</strong> Bagian ini menurunkan persamaan debit puncak dari keseimbangan volume aliran dan menjelaskan asal koefisien konversi satuan. Ketepatan hasil bergantung pada kesesuaian durasi hujan rencana dengan waktu konsentrasi dan pemilihan koefisien limpasan.</p>

<h4>Tujuan</h4>
<p>Menurunkan persamaan debit Rasional dalam satuan m³/s, mm/jam, dan km² maupun hektare. Pembaca dapat memeriksa satuan dan menghitung debit puncak untuk DAS kecil dengan parameter yang dinyatakan jelas.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Hujan dianggap seragam pada seluruh DAS selama durasi yang relevan, sekurang-kurangnya sama dengan waktu konsentrasi.</li>
<li>Koefisien limpasan C mewakili bagian intensitas hujan yang menjadi limpasan puncak, bukan fraksi volume yang tetap untuk semua kejadian.</li>
<li>Debit puncak dihitung dengan asumsi respons DAS cukup seragam dan kehilangan hujan terwakili oleh C.</li>
<li>Koefisien 0,278 dan 0,00278 berasal dari konversi mm/jam dan luas km² atau hektare menjadi m³/s.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Q adalah debit puncak dalam m³/s, C adalah koefisien limpasan tanpa satuan, I adalah intensitas hujan dalam mm/jam, dan A adalah luas DAS dalam km² atau hektare. Persamaan ini menggunakan intensitas hujan untuk durasi yang terkait dengan waktu konsentrasi tc, bukan curah hujan harian yang langsung dibagi 24 jam.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk A dalam km², konversinya adalah Q = C × (I ÷ 1000) × (A × 1.000.000) ÷ 3600 = 0,278 × C × I × A; untuk A dalam hektare, Q = 0,00278 × C × I × A. Tentukan tc, ambil intensitas hujan rencana dengan durasi tersebut, pilih C sesuai tutupan lahan, lalu hitung Q dan periksa konsistensi satuannya.</p>

<h4>Contoh &amp; latihan</h4>
<p>DAS perkotaan seluas 45 ha (0,45 km²) memiliki C = 0,55 dan I = 85 mm/jam, sehingga Q = 0,00278 × 0,55 × 85 × 45 = 5,848 m³/s (setara 0,278 × 0,55 × 85 × 0,45 = 5,848 m³/s). Latihan: hitung Q untuk A = 35 ha, C = 0,50, dan I = 90 mm/jam.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan mengandaikan intensitas hujan seragam dan tidak menggambarkan perubahan debit terhadap waktu; ketidakcocokan tc, pola hujan, atau sifat DAS dapat menyebabkan bias. Bagian ini terbatas pada dasar Metode Rasional, bukan materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Persamaan ini menjadi dasar pemilihan intensitas pada subbab B dan perhitungan debit jaringan pada subbab D; Sumber: Triatmodjo, B. (2008), <em>Hidrologi Terapan</em>, ISBN 979-8451-40-7, Bab 6.</p>

</details>

<details>
<summary><h3>B. Batas luas DAS efektif dan kriteria penerapan di Indonesia</h3></summary>

<p><strong>Brief:</strong> Bagian ini menempatkan Metode Rasional pada skala DAS yang respons hidrologinya dapat disederhanakan. Luas saja tidak cukup untuk menetapkan kelayakan; bentuk DAS, waktu tempuh, pola hujan, dan ketentuan perencanaan setempat juga harus diperiksa.</p>

<h4>Tujuan</h4>
<p>Menilai kelayakan awal Metode Rasional untuk DAS perkotaan yang memasok saluran mikro. Hasil penilaian memuat alasan menerima, membatasi, atau mengganti metode, bukan sekadar angka batas luas.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan batas luas yang ditetapkan pedoman proyek atau instansi, dan jangan menganggap satu ambang berlaku untuk seluruh Indonesia.</li>
<li>Metode ini paling sesuai untuk DAS kecil dengan waktu respons relatif singkat dan penggunaan lahan yang dapat dipetakan.</li>
<li>Periksa apakah intensitas hujan durasi tc tersedia dari kurva IDF atau analisis hujan setempat yang dapat dipertanggungjawabkan.</li>
<li>Pertimbangkan metode hidrograf bila penyimpanan, genangan, perambatan aliran, atau variasi hujan ruang-waktu berpengaruh nyata.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>DAS efektif adalah luas yang secara hidrologis mengalir menuju titik tinjau, setelah batas sub-DAS dan arah aliran ditetapkan, dinyatakan dalam hektare atau km². Kelayakan penerapan ditentukan bersama-sama oleh ukuran DAS, tc, keseragaman hujan, tata guna lahan, dan karakter jaringan, bukan oleh angka luas tunggal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Q = 0,00278 × C × I × A untuk A dalam hektare, setelah memastikan I mewakili durasi tc dan kala ulang yang dipersyaratkan. Petakan sub-DAS, hitung luas efektif, evaluasi kondisi asumsi, lalu dokumentasikan dasar pemilihan metode dan batas ketidakpastiannya; bila DAS terlalu kompleks, beralihlah ke analisis hidrograf sesuai standar proyek.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah kawasan 42 ha mempunyai tc = 18 menit, C = 0,70, dan intensitas hujan untuk durasi serta kala ulang rencana sebesar 110 mm/jam; debit awalnya Q = 0,00278 × 0,70 × 110 × 42 = 8,99052 m³/s. Jika pedoman proyek membatasi pemakaian Rasional pada DAS tidak lebih dari 50 ha, luas tersebut memenuhi batas luas, tetapi keseragaman hujan dan pengaruh tampungan tetap harus diperiksa; latihan: uraikan pemeriksaan kelayakan untuk DAS 65 ha dengan tc 35 menit.</p>

<h4>Batas Cakupan</h4>
<p>Ambang luas penerapan harus mengacu pada standar, pedoman, dan ruang lingkup pekerjaan yang berlaku; tidak ada alasan teknis untuk menerapkan angka batas tanpa menyebut sumbernya. Pembahasan ini tidak menguraikan materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Penetapan luas efektif dan kelayakan metode mendahului akumulasi tc pada subbab C; Sumber: BSN (2016), <em>SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana</em>, Pasal 4, 5, 6, dan 7.</p>

</details>

<details>
<summary><h3>C. Prosedur akumulasi waktu konsentrasi antar-ruas jaringan saluran</h3></summary>

<p><strong>Brief:</strong> Waktu konsentrasi pada sistem bercabang ditentukan dari lintasan hidraulis yang menghubungkan titik hulu terjauh dengan titik tinjau. Waktu pada ruas berurutan dijumlahkan, sedangkan waktu dari cabang yang berbeda dibandingkan untuk menemukan lintasan pengendali.</p>

<h4>Tujuan</h4>
<p>Menghitung tc di setiap simpul dan ruas saluran dengan menjumlahkan waktu tempuh yang benar-benar berada pada lintasan aliran. Prosedur ini menghasilkan durasi hujan yang konsisten untuk penentuan intensitas pada tiap titik tinjau.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pisahkan waktu perjalanan permukaan pada sub-DAS dari waktu perjalanan dalam saluran.</li>
<li>Hitung waktu ruas dengan panjang aliran dibagi kecepatan representatif ruas, menggunakan satuan yang konsisten.</li>
<li>Jumlahkan waktu sepanjang tiap lintasan dari batas hulu sampai simpul tinjau; pilih nilai lintasan terbesar sebagai tc simpul.</li>
<li>Perbarui waktu tempuh bila dimensi, kemiringan, kekasaran, atau debit berubah setelah rancangan saluran ditetapkan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>tc adalah waktu perjalanan total dari titik hidraulis terjauh dalam sub-DAS ke titik tinjau, dinyatakan dalam menit atau jam. L adalah panjang lintasan dalam meter dan V adalah kecepatan aliran dalam m/s; waktu ruas t = L ÷ V harus dikonversi ke menit bila tc dicatat dalam menit.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk lintasan k, tc,k = tpermukaan + Σ(Lj ÷ Vj), dengan hasil dalam detik sebelum dikonversi menjadi menit; tc di simpul = nilai terbesar tc,k dari seluruh lintasan yang masuk. Susun tabel ruas dan simpul, hitung waktu tiap ruas, akumulasikan hanya ruas pada lintasan terkait, lalu gunakan tc hasil pemeriksaan tersebut untuk memperoleh I dari kurva IDF.</p>

<h4>Contoh &amp; latihan</h4>
<p>Lintasan A mempunyai waktu permukaan 6 menit, ruas saluran 180 m pada 0,60 m/s, dan ruas berikutnya 240 m pada 0,80 m/s; tc,A = 6 + 180 ÷ 0,60 ÷ 60 + 240 ÷ 0,80 ÷ 60 = 16,0 menit. Lintasan B ke simpul yang sama memiliki waktu total 18,5 menit, sehingga tc simpul = 18,5 menit; latihan: hitung tc untuk waktu permukaan 7 menit dan ruas 150 m serta 210 m dengan kecepatan masing-masing 0,50 dan 0,70 m/s.</p>

<h4>Batas Cakupan</h4>
<p>Penjumlahan waktu tempuh menganggap lintasan dan kecepatan yang digunakan mewakili kondisi rencana; perubahan muka air balik atau aliran bertekanan memerlukan evaluasi lain. Subbab ini tidak mencakup materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Nilai tc menentukan intensitas untuk debit tiap cabang pada subbab D; Sumber: Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, ISBN 979-731-137-6, Bab 7.</p>

</details>

<details>
<summary><h3>D. Perhitungan debit ruas hulu-hilir pada jaringan saluran bercabang</h3></summary>

<p><strong>Brief:</strong> Debit rencana pada jaringan bercabang dihitung dengan menambahkan kontribusi sub-DAS yang mengalir ke ruas hilir. Intensitas dan koefisien limpasan ditetapkan untuk daerah yang berkontribusi pada titik tinjau, dengan perhatian khusus pada perbedaan waktu konsentrasi cabang.</p>

<h4>Tujuan</h4>
<p>Menyusun debit rencana yang konsisten dari ruas hulu hingga ruas hilir dan menghindari penghitungan ganda luas daerah tangkapan. Pembaca dapat menghitung debit kumulatif serta mengenali kapan pendekatan satu debit puncak perlu dibatasi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Berikan identitas unik pada setiap sub-DAS dan catat simpul keluaran agar luasnya hanya dihitung sekali.</li>
<li>Di setiap ruas, gabungkan sub-DAS lokal dengan seluruh luas yang telah mengalir dari ruas hulu.</li>
<li>Gunakan C komposit berbobot luas, yaitu Σ(Ci × Ai) ÷ ΣAi, bila satu nilai C diperlukan untuk daerah gabungan.</li>
<li>Periksa tc dan intensitas pada titik tinjau; debit cabang tidak selalu dapat dijumlahkan sebagai puncak serentak bila waktu puncaknya berbeda.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Ai adalah luas sub-DAS ke-i dalam hektare, Ci koefisien limpasan sub-DAS tersebut, dan AΣ jumlah luas yang berkontribusi pada titik tinjau. C komposit mempertahankan pembobotan limpasan menurut luas, sedangkan I ditetapkan dari durasi tc yang relevan pada titik tersebut.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk ruas tinjau, Q = 0,00278 × I × Σ(Ci × Ai), dengan I dalam mm/jam dan luas dalam hektare; bentuk setara adalah Q = 0,00278 × Ckomposit × I × AΣ. Hitung dari hulu ke hilir, tambahkan hanya luas lokal yang belum tercakup, tentukan tc lintasan pengendali, lalu evaluasi apakah asumsi puncak serentak layak atau diperlukan penelusuran hidrograf.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dua sub-DAS hulu masing-masing 12 ha pada C = 0,60 dan 8 ha pada C = 0,80 bergabung dengan sub-DAS lokal hilir 10 ha pada C = 0,50; untuk I = 90 mm/jam, Σ(Ci × Ai) = 7,2 + 6,4 + 5,0 = 18,6 ha dan Q = 0,00278 × 90 × 18,6 = 4,65372 m³/s. Luas total 30 ha dan Ckomposit = 18,6 ÷ 30 = 0,62; latihan: hitung debit bila I = 105 mm/jam untuk data luas dan C yang sama.</p>

<h4>Batas Cakupan</h4>
<p>Penggabungan debit puncak dengan satu intensitas merupakan pendekatan Rasional dan tidak merutekan bentuk gelombang aliran antarruas. Bagian ini tidak membahas materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Penghitungan debit kumulatif menyediakan masukan untuk dimensi dan tinggi jagaan pada subbab E; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014 Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I dan II.</p>

</details>

<details>
<summary><h3>E. Penampang saluran ekonomis berbasis debit Rasional dan tinggi jagaan</h3></summary>

<p><strong>Brief:</strong> Debit Rasional menjadi masukan untuk memilih luas basah dan dimensi penampang, sedangkan kapasitas saluran diperiksa dengan persamaan aliran seragam. Penampang paling ekonomis secara geometris tetap harus memenuhi batas kecepatan, kondisi konstruksi, dan tinggi jagaan yang ditentukan.</p>

<h4>Tujuan</h4>
<p>Menentukan dimensi awal saluran terbuka yang mampu mengalirkan debit rencana tanpa melampaui tinggi air desain. Perhitungan menghasilkan lebar dasar, kedalaman aliran, dan tinggi jagaan yang dapat diperiksa pada gambar rencana.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Untuk penampang persegi panjang dengan luas basah tetap, penampang paling ekonomis mempunyai lebar dasar b = 2y, dengan y kedalaman aliran.</li>
<li>Kapasitas diperiksa menggunakan persamaan Manning dengan kemiringan energi, kekasaran, dan jari-jari hidraulis yang sesuai.</li>
<li>Tinggi jagaan ditambahkan di atas muka air rencana dan tidak dihitung sebagai kedalaman aliran efektif.</li>
<li>Dimensi akhir harus dibulatkan ke ukuran konstruksi yang dapat dilaksanakan, kemudian kapasitas dan kecepatan dihitung ulang.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Q adalah debit desain dalam m³/s, A luas basah dalam m², P keliling basah dalam m, dan Rh = A ÷ P jari-jari hidraulis dalam m. n adalah koefisien Manning, S kemiringan energi tanpa satuan, y kedalaman air, b lebar dasar, dan f tinggi jagaan; kedalaman total d = y + f.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kapasitas Manning adalah Q = (1 ÷ n) × A × Rh²ᐟ³ × √S; untuk saluran persegi panjang, A = b × y dan P = b + 2y, sedangkan penampang ekonomis memenuhi b = 2y. Tentukan debit dari subbab D, pilih n dan S, cari dimensi yang memenuhi kapasitas sekurang-kurangnya Q, tambahkan f sesuai kriteria desain, lalu verifikasi kecepatan dan batas elevasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk Q = 1,00 m³/s, n = 0,015, S = 0,001, dan b = 2y, diperoleh A = 2y², Rh = 2y² ÷ 4y = 0,5y, sehingga Q = (1 ÷ 0,015) × 2y² × (0,5y)²ᐟ³ × √0,001; penyelesaian memberi y ≈ 0,69 m, b ≈ 1,39 m, dan kapasitas sekitar 1,00 m³/s. Dengan tinggi jagaan f = 0,30 m, kedalaman total d ≈ 0,99 m; latihan: tentukan dimensi awal untuk Q = 0,60 m³/s dengan n = 0,015 dan S = 0,001.</p>

<h4>Batas Cakupan</h4>
<p>Hubungan b = 2y hanya berlaku untuk penampang persegi panjang paling ekonomis pada luas basah tertentu dan bukan ketentuan yang menggantikan pertimbangan lahan atau konstruksi. Pembahasan tidak mencakup materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Dimensi hasil perhitungan perlu diperiksa terhadap kecepatan izin pada subbab F; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <em>Applied Hydrology</em>, ISBN 0-07-010810-2, Chapter 14.</p>

</details>

<details>
<summary><h3>F. Pemeriksaan kecepatan izin minimum dan maksimum pada saluran mikro</h3></summary>

<p><strong>Brief:</strong> Kecepatan aliran pada kondisi debit rencana diperiksa terhadap batas yang sesuai dengan material dasar, perlindungan tebing, dan fungsi saluran. Pemeriksaan ini melengkapi kapasitas penampang karena saluran yang mampu mengalirkan debit masih dapat mengalami pengendapan atau erosi.</p>

<h4>Tujuan</h4>
<p>Menghitung kecepatan rata-rata pada penampang rencana dan membandingkannya dengan kecepatan minimum serta maksimum yang ditetapkan untuk material dan kondisi saluran. Hasilnya menentukan kebutuhan perubahan kemiringan, dimensi, pelapis, atau perlindungan setempat.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kecepatan rata-rata diperoleh dari debit dibagi luas basah pada kondisi aliran yang diperiksa.</li>
<li>Batas minimum dikaitkan dengan risiko pengendapan dan kemampuan mengangkut sedimen; batas maksimum dikaitkan dengan ketahanan dasar dan tebing terhadap erosi.</li>
<li>Nilai izin dipilih dari standar atau pedoman proyek berdasarkan material, kondisi sambungan, dan perlindungan saluran, bukan dari satu angka universal.</li>
<li>Periksa kondisi debit rendah dan debit rencana bila perubahan luas basah dapat mengubah risiko pengendapan atau kerusakan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>V adalah kecepatan rata-rata penampang dalam m/s, Q debit dalam m³/s, dan A luas basah dalam m², sehingga V = Q ÷ A. Vmin dan Vmaks adalah batas kecepatan izin minimum dan maksimum untuk kondisi material serta fungsi saluran yang ditetapkan dalam dokumen desain.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung V = Q ÷ A, kemudian periksa Vmin &le; V &le; Vmaks; bila salah satu batas tidak terpenuhi, ubah rancangan atau perlindungan dan ulangi pemeriksaan kapasitas. Catat sumber nilai batas, kondisi debit yang digunakan, jenis material, dan alasan teknis bagi setiap perubahan geometri.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saluran berlapis beton membawa Q = 1,20 m³/s dengan luas basah A = 1,50 m², sehingga V = 1,20 ÷ 1,50 = 0,80 m/s; jika dokumen proyek menetapkan Vmin = 0,60 m/s dan Vmaks = 3,00 m/s untuk kondisi tersebut, maka 0,60 &le; 0,80 &le; 3,00 m/s dan pemeriksaan terpenuhi. Latihan: tentukan apakah saluran dengan Q = 0,45 m³/s dan A = 0,90 m² memenuhi batas proyek Vmin = 0,50 m/s dan Vmaks = 2,50 m/s.</p>

<h4>Batas Cakupan</h4>
<p>Batas kecepatan bergantung pada material dan kondisi lapangan; nilai contoh hanya sah untuk rentang yang ditetapkan sebagai asumsi proyek dan harus diganti bila pedoman setempat menetapkan nilai berbeda. Subbab ini tidak mencakup materi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan kecepatan menutup rangkaian dari debit Rasional hingga rancangan penampang pada subbab A–E; Sumber: Soemarto, C. D. (1995), <em>Hidrologi Teknik</em>, edisi 2, ISBN 32-00-219-8, Bab 8.</p>

</details>
</details>

<details>
<summary><h2>Bab 6: Metode Rasional Modifikasi untuk Tampungan Sementara dan DAS Menengah</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas Metode Rasional klasik menjadi hidrograf sederhana untuk memperkirakan kebutuhan tampungan sementara dan respons beberapa sub-DAS. Prosedurnya mendukung analisis awal drainase perkotaan yang mengacu pada tata cara perencanaan PUPR, tetapi tidak menggantikan analisis hidrologi terperinci sesuai kondisi lokasi.</p>

<details>
<summary><h3>A. Keterbatasan Metode Rasional klasik saat durasi hujan melebihi tc</h3></summary>

<p><strong>Brief:</strong> Subbab ini menjelaskan mengapa debit puncak saja tidak cukup ketika hujan berlangsung lebih lama daripada waktu konsentrasi dan diperlukan taksiran volume limpasan.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu mengidentifikasi asumsi Metode Rasional klasik yang tidak menghasilkan informasi bentuk hidrograf dan volume tampungan. Mahasiswa juga mampu menentukan parameter tambahan yang diperlukan untuk analisis hujan berdurasi lebih panjang daripada tc.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Persamaan klasik Qp = 0,00278 C i A untuk luas A dalam hektare dan intensitas i dalam milimeter per jam.</li>
<li>Intensitas rancangan biasanya dipilih untuk durasi yang terkait dengan tc, sedangkan durasi aktual dapat lebih panjang.</li>
<li>Debit puncak tunggal tidak menentukan waktu naik, lama aliran puncak, waktu surut, maupun volume limpasan.</li>
<li>Asumsi C tetap dan intensitas merata dapat menyimpang pada DAS heterogen, hujan berpindah, atau perubahan tata guna lahan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Qp adalah debit puncak dalam meter kubik per detik, C adalah koefisien limpasan tanpa satuan, i adalah intensitas hujan dalam milimeter per jam, dan A adalah luas tangkapan dalam hektare. tc menyatakan waktu konsentrasi dalam menit atau jam, yakni perkiraan waktu perjalanan dari titik hidraulik terjauh menuju titik tinjau.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk satuan tersebut, Qp = 0,00278 C i A; persamaan ini memberikan debit puncak, bukan kurva debit terhadap waktu. Jika durasi hujan D &gt; tc, tetapkan D dan tc secara terpisah, hitung debit dengan intensitas untuk D yang sesuai, lalu bentuk hidrograf dengan aturan yang dinyatakan secara eksplisit sebelum menghitung volume.</p>

<h4>Contoh &amp; latihan</h4>
<p>Diketahui A = 20 ha, C = 0,60, tc = 30 menit, dan i = 60 mm/jam untuk hujan berdurasi 60 menit; Qp = 0,00278 × 0,60 × 60 × 20 = 2,0016 m³/detik. Angka tersebut tidak menunjukkan berapa lama debit mendekati 2,0016 m³/detik, sehingga volume tampungan belum dapat ditetapkan tanpa hidrograf; latihan: hitung Qp untuk A = 12 ha, C = 0,55, dan i = 75 mm/jam.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan rasional layak sebagai perkiraan pada DAS kecil dengan hujan rancangan dan koefisien limpasan yang mewakili, bukan sebagai pembuktian kapasitas tampungan. Pembahasan dibatasi pada hidrologi limpasan; subbab ini tidak membahas materi Buku 16 tentang drainase umum atau Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Asumsi pada subbab ini menjadi alasan penyusunan hidrograf pada Subbab B; Sumber: Triatmodjo, B. (2008), Hidrologi Terapan, ISBN 979-8451-40-7, Bab 7.</p>

</details>

<details>
<summary><h3>B. Konstruksi hidrograf trapesium pada Metode Rasional Modifikasi</h3></summary>

<p><strong>Brief:</strong> Hidrograf trapesium mengubah debit puncak rasional menjadi bentuk aliran terhadap waktu yang dapat diintegrasikan. Konstruksi berikut memakai hujan efektif berbentuk persegi dan respons DAS yang disederhanakan.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu menyusun ordinat hidrograf trapesium dari tc, durasi hujan D, dan debit puncak Qp. Mahasiswa mampu menghitung volume limpasan dari luas di bawah kurva tersebut dengan satuan yang konsisten.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Cabang naik berlangsung selama tc, dari debit nol menuju Qp.</li>
<li>Untuk D &ge; tc, segmen puncak mendatar berlangsung selama D − tc.</li>
<li>Cabang turun disederhanakan berlangsung selama tc, sehingga waktu dasar menjadi D + tc.</li>
<li>Volume hidrograf dihitung sebagai jumlah luas segitiga naik, persegi panjang puncak, dan segitiga turun.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>D adalah durasi hujan efektif dalam detik atau jam, tc adalah waktu konsentrasi dalam satuan waktu yang sama, dan Qp adalah debit puncak dalam meter kubik per detik. Hidrograf ideal ini mengasumsikan kenaikan dan penurunan linear serta tidak menyatakan proses penyimpanan aktual dalam saluran.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk D &ge; tc, volume V = Qp × (D − tc + tc) = QpD jika semua waktu dalam detik; bentuk trapesiumnya memiliki luas total berupa persegi panjang berdurasi D dan dua segitiga yang jumlah durasinya tc. Susun ordinat (0, 0), (tc, Qp), (D, Qp), dan (D + tc, 0), lalu integrasikan segmen linear dengan luas trapesium.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambil Qp = 2 m³/detik, tc = 30 menit, dan D = 60 menit; waktu dasar = 90 menit, sedangkan volume = 2 × 3.600 = 7.200 m³. Pemeriksaan luas memberi segitiga naik 1.800 m³, segmen puncak 3.600 m³, dan segitiga turun 1.800 m³; latihan: tentukan volume bila Qp = 1,5 m³/detik, tc = 20 menit, dan D = 50 menit.</p>

<h4>Batas Cakupan</h4>
<p>Hasil berlaku untuk hidrograf ideal dengan debit puncak tetap selama segmen datar dan cabang linear; bentuk respons nyata dapat berbeda akibat pola hujan, penyimpanan, serta jaringan aliran. Subbab ini tidak membahas materi Buku 16 tentang drainase umum atau Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Hidrograf trapesium menjadi masukan untuk pencarian durasi kritis pada Subbab C; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), Applied Hydrology, ISBN 0-07-010810-2, Chapter 4.</p>

</details>

<details>
<summary><h3>C. Penentuan durasi hujan kritis untuk kapasitas tampungan maksimum</h3></summary>

<p><strong>Brief:</strong> Durasi kritis bergantung pada hubungan antara hidrograf masuk dan kapasitas pelepasan, bukan semata-mata pada durasi yang menghasilkan debit puncak terbesar. Pengujian beberapa durasi rancangan membantu menemukan kebutuhan tampungan maksimum dalam kerangka asumsi yang dipilih.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu membandingkan kebutuhan tampungan untuk beberapa durasi hujan dengan pola hidrograf yang konsisten. Mahasiswa mampu melaporkan durasi yang menghasilkan defisit kumulatif terbesar pada kapasitas pelepasan tertentu.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Intensitas hujan rancangan berubah terhadap durasi; gunakan kurva intensitas-durasi-frekuensi yang berlaku di lokasi.</li>
<li>Untuk setiap durasi, hitung Qp dan bentuk hidrograf masuk dengan tc yang tetap bila asumsi DAS mengizinkan.</li>
<li>Tampungan maksimum ditentukan dari selisih kumulatif antara inflow dan outflow, dengan tampungan awal yang dinyatakan.</li>
<li>Uji rentang durasi yang mencakup durasi lebih pendek dan lebih panjang daripada tc, kemudian perhalus interval di sekitar maksimum.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Durasi kritis Dk adalah durasi hujan yang menghasilkan nilai maksimum tampungan sementara untuk fungsi pelepasan dan kondisi awal yang ditetapkan. I(t) adalah debit masuk, O(t) debit keluar, dan S(t) tampungan dalam meter kubik; debit dinyatakan dalam meter kubik per detik dan waktu dalam detik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Persamaan neraca adalah dS/dt = I(t) − O(t), dengan S(t) &ge; 0 dan O(t) dibatasi kapasitas outlet serta aturan operasi. Untuk tiap D, hitung kurva kumulatif S(t) dari waktu ke waktu, catat Smax(D), lalu pilih Dk = arg maksimum Smax(D); iterasi ini bukan pengganti evaluasi hujan rancangan resmi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan outlet konstan 1 m³/detik, suatu uji berdurasi 30 menit memiliki inflow rata-rata 1,5 m³/detik selama 1.800 detik, sehingga defisitnya 0,5 × 1.800 = 900 m³; uji 60 menit dengan inflow rata-rata 1,2 m³/detik menghasilkan 0,2 × 3.600 = 720 m³. Dari dua uji itu, durasi 30 menit memberi kebutuhan lebih besar, tetapi durasi lain tetap perlu diuji; latihan: bandingkan defisit untuk inflow rata-rata 1,4 m³/detik selama 2.400 detik dengan outlet 1 m³/detik.</p>

<h4>Batas Cakupan</h4>
<p>Pencarian hanya sah jika kurva intensitas hujan, koefisien limpasan, pola temporal, dan aturan outlet diterapkan konsisten pada setiap durasi. Pembahasan tidak mencakup materi Buku 16 tentang drainase umum atau Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Durasi terpilih menyediakan skenario untuk perhitungan kolam pada Subbab D; Sumber: BSN (2016), SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana, Pasal 4, 5, dan 6.</p>

</details>

<details>
<summary><h3>D. Perhitungan volume kolam detensi mikro dari selisih inflow dan outflow</h3></summary>

<p><strong>Brief:</strong> Kolam detensi mikro menahan kelebihan debit sementara dan melepasnya melalui outlet dengan kapasitas terbatas. Volume rencana awal diperoleh melalui neraca aliran masuk dan keluar, kemudian perlu disesuaikan dengan geometri serta elevasi operasi.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung tampungan maksimum dari ordinat inflow dan outflow dalam langkah waktu tertentu. Mahasiswa mampu memeriksa volume hasil integrasi serta menyebutkan data geometrik yang belum tercakup dalam hitungan hidrologi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Definisikan kondisi awal, misalnya kolam kosong, dan nyatakan debit outlet sebagai fungsi elevasi atau batas konstan.</li>
<li>Hitung perubahan tampungan tiap interval dari selisih debit rata-rata kali panjang interval.</li>
<li>Jumlahkan perubahan secara berurutan dan tetapkan kebutuhan sebagai tampungan maksimum positif.</li>
<li>Tambahkan pemeriksaan ruang bebas, elevasi limpasan darurat, sedimentasi, dan akses pemeliharaan pada tahap desain.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>I dan O menyatakan debit masuk dan keluar dalam meter kubik per detik; Δt adalah interval waktu dalam detik, sedangkan ΔS adalah perubahan tampungan dalam meter kubik. S awal adalah tampungan pada awal simulasi sederhana, dan Smax adalah nilai tampungan terbesar selama kejadian.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dengan pendekatan debit rata-rata interval, ΔS = [(I1 + I2) ÷ 2 − (O1 + O2) ÷ 2] × Δt; pada setiap langkah, S berikut = S sebelumnya + ΔS. Susun tabel waktu, I, O, ΔS, dan S, lalu ambil nilai S tertinggi dengan menerapkan batas fisik S &ge; 0 serta aturan outlet yang tersedia.</p>

<h4>Contoh &amp; latihan</h4>
<p>Selama dua interval masing-masing 600 detik, debit masuk rata-rata berturut-turut 1,2 dan 0,8 m³/detik, sedangkan outlet tetap 0,5 m³/detik; kenaikan tampungan adalah (1,2 − 0,5) × 600 = 420 m³ dan (0,8 − 0,5) × 600 = 180 m³, sehingga Smax = 600 m³ dari kondisi awal kosong. Latihan: hitung Smax untuk satu interval 900 detik dengan inflow rata-rata 1,1 m³/detik dan outlet 0,6 m³/detik.</p>

<h4>Batas Cakupan</h4>
<p>Rumus interval merupakan neraca massa diskret dan ketelitiannya bergantung pada panjang langkah waktu serta representasi debit outlet; volume geometrik perlu dikaitkan dengan kurva elevasi-luas-tampungan. Subbab ini tidak membahas materi Buku 16 tentang drainase umum atau Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Metode tabel neraca ini menerapkan durasi kritis yang disaring pada Subbab C; Sumber: Mays, L. W. (Ed.) (2001), Stormwater Collection Systems Design Handbook, ISBN 978-0-07-135471-4, Chapter 6.</p>

</details>

<details>
<summary><h3>E. Penerapan Metode Rasional Modifikasi pada sistem saluran sub-DAS majemuk</h3></summary>

<p><strong>Brief:</strong> Sistem sub-DAS majemuk menggabungkan limpasan dari beberapa bidang tangkapan yang dapat memiliki luas, koefisien limpasan, dan waktu perjalanan berbeda. Penggabungan hidrograf lebih tepat daripada menjumlahkan debit puncak yang belum tentu terjadi serempak.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu membentuk hidrograf tiap sub-DAS dan menjumlahkan debit pada titik tinjau dengan memperhitungkan waktu rambat. Mahasiswa mampu membedakan debit puncak gabungan dari jumlah aritmetika seluruh puncak lokal.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bagi wilayah berdasarkan batas tangkapan dan arah aliran menuju simpul atau saluran penerima.</li>
<li>Tentukan A, C, tc, dan hubungan intensitas-durasi untuk tiap sub-DAS dari data yang dapat dipertanggungjawabkan.</li>
<li>Geser hidrograf sesuai waktu perjalanan menuju titik tinjau sebelum menjumlahkan ordinat pada waktu yang sama.</li>
<li>Periksa kapasitas ruas saluran, kondisi pertemuan aliran, dan kemungkinan tampungan sepanjang jaringan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Sub-DAS ke-j memiliki luas Aj dalam hektare, koefisien limpasan Cj, dan hidrograf Qj(t) dalam meter kubik per detik. Debit gabungan pada titik tinjau adalah jumlah ordinat yang telah digeser waktunya, Qgab(t) = ΣQj(t − τj), dengan τj sebagai waktu rambat dalam detik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk tiap unit, hitung Qpj = 0,00278 Cj ij Aj dengan ij dalam milimeter per jam, lalu bentuk hidrograf trapesium dan geser sebesar τj. Samakan interval waktu, jumlahkan debit pada setiap ordinat, identifikasi puncak gabungan, kemudian gunakan kurva gabungan sebagai inflow untuk neraca tampungan atau pemeriksaan saluran.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sub-DAS 1 memiliki A1 = 10 ha, C1 = 0,60, dan i1 = 50 mm/jam, sehingga Qp1 = 0,834 m³/detik; sub-DAS 2 memiliki A2 = 8 ha, C2 = 0,50, dan i2 = 50 mm/jam, sehingga Qp2 = 0,556 m³/detik. Jika puncak pertama terjadi pada menit ke-30 dan puncak kedua pada menit ke-40 setelah pergeseran rambat, debit gabungan pada menit ke-30 tidak otomatis 1,390 m³/detik; latihan: hitung kedua debit puncak untuk i = 60 mm/jam dengan parameter area dan koefisien yang sama.</p>

<h4>Batas Cakupan</h4>
<p>Penjumlahan ordinat mengandaikan hidrograf tiap sub-DAS dan waktu rambat telah ditentukan serta tidak terjadi interaksi hidraulik kompleks yang mengubah respons aliran. Subbab ini tidak membahas materi Buku 16 tentang drainase umum atau Buku 18 tentang pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Penggabungan hidrograf memperluas penerapan tampungan dari satu daerah tangkapan ke jaringan pada Bab 7; Sumber: Suripin (2004), Sistem Drainase Perkotaan yang Berkelanjutan, ISBN 979-731-137-6, Bab 8.</p>

</details>
</details>

<details>
<summary><h2>Bab 7: Metode Empiris Indonesia: Haspers, Melchior, dan Der Weduwen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan metode empiris sebagai pilihan terbatas untuk DAS tak terukur, sebelum pemilihan metode hidrograf satuan dan HSPW. Penggunaannya perlu mengikuti SNI 2415:2016 serta mempertimbangkan perubahan limpasan perkotaan.</p>

<details>
<summary><h3>A. Kedudukan metode empiris pada DAS tak terukur dalam SNI 2415:2016</h3></summary>
<p><strong>Brief:</strong> Metode empiris memberi taksiran debit ketika data aliran terbatas, tetapi kesesuaiannya harus diuji terhadap kondisi DAS.</p>
<h4>Tujuan</h4>
<p>Menentukan posisi metode empiris dan menyaring penerapannya pada DAS tanpa pengukuran debit yang memadai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan metode menurut luas dan karakteristik DAS</li>
<li>Keterbatasan data hujan dan aliran</li>
<li>Pemeriksaan konsistensi hasil terhadap metode pembanding</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>DAS tak terukur ialah DAS tanpa seri debit teramati yang memadai untuk analisis frekuensi; luas A dinyatakan dalam km² dan debit Q dalam m³/s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>SNI 2415:2016 mengarahkan pemilihan metode berdasarkan ketersediaan data dan karakter DAS, bukan satu rumus universal untuk seluruh DAS tak terukur. Tetapkan kala ulang, uji kesesuaian metode, lalu dokumentasikan data, asumsi, dan pembandingnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>DAS 12 km² (1.200 ha) melampaui batas praktis Metode Rasional 0,80 km² sebesar 1.200 ÷ 80 = 15 kali, sehingga disaring memakai metode empiris atau HSS/HSPW; jika Haspers memberi 90,8 m³/s dan Der Weduwen 104,4 m³/s, selisih relatifnya (104,4 − 90,8) ÷ 90,8 = 15,0%. Latihan: hitung rasio luas DAS 6 km² terhadap batas 80 ha dan selisih relatif dua debit taksiran 42,0 m³/s serta 48,3 m³/s.</p>
<h4>Batas Cakupan</h4>
<p>Pemilihan metode tidak menggantikan pemeriksaan hidrologi dan hidraulika; bagian ini tidak membahas Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menjadi dasar pemilihan metode pada B–D dan merujuk BSN (2016), SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana, Pasal 4–7.</p>
</details>

<details>
<summary><h3>B. Formulasi Metode Haspers: koefisien aliran alfa dan reduksi beta</h3></summary>
<p><strong>Brief:</strong> Haspers mengaitkan hujan rancangan, luas DAS, koefisien aliran α, serta faktor reduksi β.</p>
<h4>Tujuan</h4>
<p>Menghitung debit puncak Haspers dengan menyatakan setiap faktor dan satuannya secara terbuka.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koefisien α mewakili bagian hujan menjadi limpasan</li>
<li>Faktor β mereduksi hujan areal menurut durasi</li>
<li>Intensitas hujan harus konsisten dengan waktu konsentrasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Haspers merumuskan Q = α × β × q × A, dengan Q dalam m³/s, q modul banjir maksimum dalam m³/s/km², A dalam km², koefisien aliran α dan koefisien reduksi β tanpa satuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung tc = 0,1 L⁰·⁸ i⁻⁰·³ (jam), α = (1 + 0,012 A⁰·⁷) ÷ (1 + 0,075 A⁰·⁷), dan 1/β = 1 + [(tc + 3,7 × 10⁻⁰·⁴ᵗᶜ) ÷ (tc² + 15)] × (A⁰·⁷⁵ ÷ 12); untuk tc &lt; 2 jam, Rt = tc R₂₄ ÷ [tc + 1 − 0,0008(260 − R₂₄)(2 − tc)²] dan q = Rt ÷ (3,6 tc).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk A = 10 km², L = 6 km, i = 0,01, dan R₂₄ = 120 mm, diperoleh tc = 1,669 jam, α = 0,7705, β = 0,9390, Rt = 75,39 mm, dan q = 12,545 m³/s/km², sehingga Q = 0,7705 × 0,9390 × 12,545 × 10 = 90,77 m³/s. Latihan: hitung ulang α Haspers jika A = 25 km².</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai α dan β yang diberikan, bukan hasil kurva universal; validitas bergantung pada rumus versi rujukan dan tidak membahas Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Periksa faktor reduksi sebelum membandingkan hasil pada E; rujukan: Triatmodjo (2008), Hidrologi Terapan, ISBN 979-8451-40-7, Bab 7.</p>
</details>

<details>
<summary><h3>C. Formulasi Metode Melchior untuk DAS menengah hingga besar</h3></summary>
<p><strong>Brief:</strong> Metode Melchior digunakan sebagai pendekatan empiris untuk DAS lebih luas dengan perhatian pada reduksi hujan areal.</p>
<h4>Tujuan</h4>
<p>Menguraikan alur hitung Melchior dan memeriksa keterkaitan luas, hujan, serta debit puncaknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penetapan hujan rancangan dan durasi kritis</li>
<li>Reduksi hujan terhadap luas DAS</li>
<li>Pemeriksaan satuan debit hasil perhitungan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Melchior merumuskan Q = α × β × q × F × (R ÷ 200), dengan Q dalam m³/s, F luas DAS elips dalam km², q hujan maksimum acuan 200 mm dalam m³/s/km², R hujan harian rencana (mm), α koefisien pengaliran (anjuran 0,52), dan β koefisien reduksi areal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan F dan R rencana, taksir awal Q untuk menghitung kecepatan v = 1,31 (Q i²)⁰·² m/s dan waktu konsentrasi tc = 0,186 L Q⁻⁰·² i⁻⁰·⁴ jam secara iteratif, ambil β dan q dari grafik/tabel hubungan F–tc Melchior, lalu kalikan seluruh suku hingga konvergen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk F = 80 km², α = 0,52, β = 0,72, q = 3,20 m³/s/km² (acuan 200 mm), dan R = 150 mm, diperoleh Q = 0,52 × 0,72 × 3,20 × 80 × (150 ÷ 200) = 71,88 m³/s. Latihan: hitung ulang Q Melchior bila R = 180 mm dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Nilai faktor contoh bersifat ilustratif dan tidak menetapkan batas luas universal; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Bandingkan hasil dengan Haspers dan Der Weduwen pada E; rujukan: Soemarto (1995), Hidrologi Teknik, ISBN 32-00-219-8, Bab 7–8.</p>
</details>

<details>
<summary><h3>D. Formulasi Metode Der Weduwen untuk luas DAS hingga 100 km²</h3></summary>
<p><strong>Brief:</strong> Der Weduwen lazim dipertimbangkan untuk DAS kecil hingga menengah, dengan batas luas yang harus dicocokkan terhadap acuan.</p>
<h4>Tujuan</h4>
<p>Menjelaskan perhitungan debit Der Weduwen pada DAS yang memenuhi batas luas pendekatan yang digunakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Verifikasi luas DAS tidak melebihi 100 km²</li>
<li>Penggunaan hujan dan durasi rancangan yang serasi</li>
<li>Penelusuran faktor empiris dari acuan terpilih</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Der Weduwen merumuskan Q = α × β × qₙ × A untuk A &le; 100 km², dengan Q dalam m³/s, A dalam km², qₙ curah hujan rencana dalam m³/s/km², serta α dan β koefisien pengaliran dan reduksi tanpa satuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Taksir t (jam), hitung β = [120 + ((t + 1) ÷ (t + 9)) × A] ÷ (120 + A), qₙ = (Rₙ ÷ 240) × [67,65 ÷ (t + 1,45)], dan α = 1 − 4,1 ÷ (β × qₙ + 7); hitung Q lalu periksa ulang t = 0,25 L Q⁻⁰·¹²⁵ i⁻⁰·²⁵ secara iteratif hingga selisih t kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk A = 50 km², t = 3,0 jam, dan Rₙ = 160 mm, diperoleh β = [120 + (4 ÷ 12) × 50] ÷ 170 = 0,8039, qₙ = (160 ÷ 240) × (67,65 ÷ 4,45) = 10,135 m³/s/km², α = 1 − 4,1 ÷ (0,8039 × 10,135 + 7) = 0,7293, sehingga Q = 0,7293 × 0,8039 × 10,135 × 50 = 297,11 m³/s. Latihan: hitung β Der Weduwen untuk A = 40 km² dan t = 2,0 jam.</p>
<h4>Batas Cakupan</h4>
<p>Batas 100 km² berlaku hanya bila sesuai acuan yang dipakai, sedangkan contoh faktor bersifat ilustratif; bagian ini tidak membahas Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan faktor perlu disandingkan dengan validasi perkotaan pada E; rujukan: Suripin (2004), Sistem Drainase Perkotaan yang Berkelanjutan, ISBN 979-731-137-6, Bab 7–9.</p>
</details>

<details>
<summary><h3>E. Perbandingan keabsahan Haspers, Melchior, dan Der Weduwen di perkotaan</h3></summary>
<p><strong>Brief:</strong> Perubahan tutupan lahan dan jaringan drainase dapat membatasi pemindahan langsung rumus empiris ke DAS perkotaan.</p>
<h4>Tujuan</h4>
<p>Menilai kecocokan relatif ketiga metode melalui data, skala DAS, dan kondisi limpasan perkotaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa perubahan kedap permukaan dan waktu konsentrasi</li>
<li>Bandingkan debit dengan metode berbasis data lokal</li>
<li>Nyatakan ketidakpastian faktor empiris dan hujan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keabsahan di sini berarti kesesuaian hasil terhadap data dan kondisi DAS, bukan jaminan ketepatan; ΔQ menyatakan selisih debit metode terhadap nilai pembanding dalam m³/s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ΔQ = Qmetode − Qpembanding dan galat relatif = |ΔQ| ÷ Qpembanding × 100%. Bandingkan metode pada kala ulang dan data hujan yang sama, lalu laporkan sumber pembandingnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika Haspers menghasilkan 53,33 m³/s dan pembanding lokal 50 m³/s, ΔQ = 3,33 m³/s serta galat relatif = 6,66%; latihan: hitung galat bila hasil Melchior 47 m³/s.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan tidak menggantikan kalibrasi terhadap pengamatan dan tidak membahas Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Evaluasi perkotaan melengkapi pemilihan metode pada A–D; rujukan: Kementerian PUPR (2014), Permen PU No. 12/PRT/M/2014, Lampiran I–II.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Teori Hidrograf Satuan dan Prinsip Superposisi Linear</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pembentukan hidrograf limpasan langsung dari hujan efektif dan pengolahan hidrograf terukur. Konsepnya melengkapi Metode Rasional dan mendukung analisis hidrologi drainase perkotaan yang mengacu pada pedoman PUPR.</p>

<details>
<summary><h3>A. Definisi hidrograf satuan untuk 1 mm hujan efektif berdurasi Tr</h3></summary>

<p><strong>Brief:</strong> Hidrograf satuan menghubungkan hujan efektif berdurasi tertentu dengan respons limpasan langsung suatu daerah tangkapan.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu mendefinisikan hidrograf satuan (HS) dan mengidentifikasi satuan ordinat serta durasi hujan efektifnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Hujan efektif seragam selama durasi Tr</li>
<li>Ordinat HS dinyatakan dalam m³/s per mm</li>
<li>Luas hidrograf konsisten dengan volume limpasan</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>HS berdurasi Tr ialah hidrograf limpasan langsung akibat 1 mm hujan efektif yang merata di seluruh daerah tangkapan selama Tr. Tr bersatuan jam atau detik, sedangkan ordinat q bersatuan m³/s per mm.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Volume limpasan satuan V = 0,001 × A, dengan A dalam m² dan V dalam m³; verifikasi dilakukan dengan mengintegralkan q terhadap waktu. Tetapkan daerah tangkapan, durasi Tr, dan satuan kedalaman sebelum menyusun ordinat HS.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk A = 2,4 km², hujan efektif 1 mm menghasilkan V = 0,001 × 2.400.000 = 2.400 m³; jika Tr = 2 jam, HS mewakili respons terhadap kedalaman dan durasi tersebut. Latihan: hitung volume limpasan satuan untuk A = 5 km².</p>

<h4>Batas Cakupan</h4>
<p>Definisi ini mengandaikan hujan efektif merata dan tidak membahas variasi ruang hujan; materi Buku 16 drainase umum dan Buku 18 pemodelan dinamis SWMM/ICM tidak dicakup.</p>

<h4>Keterkaitan</h4>
<p>Definisi ini menjadi dasar konvolusi pada Subbab C; Sumber: Triatmodjo, B. (2008), Hidrologi Terapan, ISBN 979-8451-40-7, Bab 7.</p>

</details>

<details>
<summary><h3>B. Tiga asumsi dasar Sherman: waktu dasar tetap, proporsionalitas, superposisi</h3></summary>

<p><strong>Brief:</strong> Asumsi Sherman memungkinkan satu HS digunakan untuk menghitung limpasan dari hujan efektif yang berubah terhadap waktu.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu menyebutkan tiga asumsi Sherman dan menguji hasil penskalaan serta penjumlahan ordinat.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Waktu dasar tetap untuk durasi HS tertentu</li>
<li>Respons limpasan sebanding dengan kedalaman efektif</li>
<li>Hidrograf komponen dijumlahkan pada waktu bersesuaian</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Waktu dasar tetap menyatakan bentuk dan lama respons tidak berubah untuk hujan berdurasi sama. Proporsionalitas menyatakan pengalian kedalaman efektif mengalikan ordinat dengan faktor sama, sedangkan superposisi menjumlahkan respons tiap pulsa.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk kedalaman P, ordinat limpasan ialah Q(t) = P × q(t); untuk beberapa pulsa, Q(t) = Σ Pᵢ × q(t − tᵢ). Samakan durasi pulsa dengan durasi HS, geser respons menurut waktu kejadian, lalu jumlahkan ordinat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika q = [2, 5, 3] m³/s/mm dan P = 2 mm, responsnya [4, 10, 6] m³/s dengan waktu dasar tetap. Latihan: tentukan ordinat respons untuk P = 0,5 mm jika q = [4, 8, 2] m³/s/mm.</p>

<h4>Batas Cakupan</h4>
<p>Asumsi berlaku sebagai pendekatan untuk sistem linear dan karakteristik tangkapan yang relatif tetap; Buku 16 drainase umum serta Buku 18 pemodelan dinamis SWMM/ICM berada di luar cakupan.</p>

<h4>Keterkaitan</h4>
<p>Asumsi ini mendasari metode Kurva-S pada Subbab D; Sumber: Soemarto, C. D. (1995), Hidrologi Teknik, ISBN 32-00-219-8, Bab 8.</p>

</details>

<details>
<summary><h3>C. Konvolusi hujan efektif jam-jaman menjadi hidrograf limpasan langsung</h3></summary>

<p><strong>Brief:</strong> Konvolusi menggabungkan pulsa hujan efektif jam-jaman dengan ordinat HS yang sesuai untuk memperoleh hidrograf limpasan langsung.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung ordinat limpasan langsung dari deret hujan efektif dan HS berdurasi satu jam.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Hujan efektif dipecah menjadi pulsa per jam</li>
<li>Setiap pulsa mengalikan ordinat HS</li>
<li>Kontribusi pulsa dijumlahkan pada waktu bersesuaian</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pᵢ ialah kedalaman hujan efektif pada jam ke-i dalam mm, sedangkan qⱼ ialah ordinat HS dalam m³/s/mm. Qₙ adalah debit limpasan langsung pada langkah waktu ke-n dalam m³/s.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Konvolusi diskret dinyatakan Qₙ = Σ Pᵢ × qₙ₋ᵢ₊₁, dengan indeks ordinat di luar rentang HS bernilai nol. Kalikan deret P dengan HS melalui pergeseran satu langkah waktu, kemudian jumlahkan kontribusi tiap pulsa.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk P = [2, 1] mm dan q = [2, 5, 3] m³/s/mm, hasil konvolusi lengkap ialah Q = [4, 12, 11, 3] m³/s. Latihan: hitung Q untuk P = [1, 2] mm dan q = [3, 4, 1] m³/s/mm.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan ini menganggap hubungan linear, durasi pulsa seragam, dan hujan efektif telah diketahui; Buku 16 drainase umum dan Buku 18 pemodelan dinamis SWMM/ICM tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Konvolusi menerapkan superposisi pada data hujan yang telah dipisahkan; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), Applied Hydrology, ISBN 0-07-010810-2, Ch. 7.</p>

</details>

<details>
<summary><h3>D. Metode Kurva-S (S-Curve) untuk konversi durasi satuan Tr1 ke Tr2</h3></summary>

<p><strong>Brief:</strong> Kurva-S mengubah HS berdurasi Tr1 menjadi HS berdurasi Tr2 melalui selisih dua kurva kumulatif yang bergeser.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu membentuk HS berdurasi baru dan menghitung ordinatnya dengan faktor koreksi durasi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kurva-S dibentuk dari penjumlahan HS berulang</li>
<li>Selisih kurva dihitung setelah pergeseran Tr2</li>
<li>Faktor koreksi ialah Tr1 dibagi Tr2</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kurva-S S(t) ialah jumlah respons dari hujan efektif berulang dengan interval Tr1. Tr1 dan Tr2 dinyatakan dalam satuan waktu yang sama, sedangkan ordinat kurva berdimensi debit.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ordinat HS baru ialah q₂(t) = (Tr1 ÷ Tr2) × [S(t) − S(t − Tr2)]. Susun S(t), geser sebesar Tr2, kurangkan ordinat sepadan, lalu kalikan hasilnya dengan Tr1 ÷ Tr2.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan Tr1 = 2 jam, Tr2 = 1 jam, S(t) = [0, 1, 4, 6, 6] dan S(t − 1) = [0, 0, 1, 4, 6] m³/s, q₂ = 2 × [0, 1, 3, 2, 0] = [0, 2, 6, 4, 0] m³/s. Latihan: tentukan faktor koreksi jika Tr1 = 3 jam dan Tr2 = 2 jam.</p>

<h4>Batas Cakupan</h4>
<p>Interpolasi kurva-S diperlukan bila Tr2 tidak sebanding dengan interval data; Buku 16 drainase umum dan Buku 18 pemodelan dinamis SWMM/ICM tidak termasuk pembahasan.</p>

<h4>Keterkaitan</h4>
<p>Konversi ini memperluas penggunaan HS dalam analisis Subbab C; Sumber: Subramanya, K. (2013), Engineering Hydrology, ISBN 978-1-259-02997-4, Ch. 7.</p>

</details>

<details>
<summary><h3>E. Pemisahan aliran dasar (baseflow separation) pada hidrograf terukur</h3></summary>

<p><strong>Brief:</strong> Pemisahan aliran dasar memisahkan debit aliran dasar dari debit terukur agar komponen limpasan langsung dapat dianalisis.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu menentukan ordinat limpasan langsung dan volumenya dari hidrograf terukur serta taksiran aliran dasar.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Debit terukur mencakup limpasan dan aliran dasar</li>
<li>Garis pemisah dipilih berdasarkan bentuk kejadian</li>
<li>Volume limpasan dihitung dari ordinat hasil pemisahan</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Qₒ ialah debit terukur dan Qb ialah debit aliran dasar, keduanya dalam m³/s. Limpasan langsung Qd diperoleh dari selisih Qₒ dan Qb pada waktu yang sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Qd(t) = Qₒ(t) − Qb(t), dengan Qd bernilai nol bila Qₒ lebih kecil daripada Qb. Tetapkan garis dasar sebelum dan sesudah puncak, kurangkan ordinatnya, lalu integralkan Qd terhadap waktu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada tiga interval satu jam, Qₒ = [12, 30, 18] m³/s dan Qb = [10, 10, 10] m³/s menghasilkan Qd = [2, 20, 8] m³/s serta volume blok 108.000 m³. Latihan: hitung Qd untuk Qₒ = [15, 24] dan Qb = [9, 11] m³/s.</p>

<h4>Batas Cakupan</h4>
<p>Volume contoh memakai pendekatan debit konstan per interval dan hasil pemisahan bergantung pada pemilihan garis dasar; Buku 16 drainase umum dan Buku 18 pemodelan dinamis SWMM/ICM tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Pemisahan ini menyiapkan data limpasan langsung untuk pembentukan HS; Sumber: Suripin (2004), Sistem Drainase Perkotaan yang Berkelanjutan, ISBN 979-731-137-6, Bab 8.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Hidrograf Satuan Sintetik (HSS) Snyder dan Modifikasi Alexeyev</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan pembentukan hidrograf satuan Snyder dan penyesuaian bentuk Alexeyev sebagai metode transformasi hujan efektif menjadi limpasan langsung. Penerapannya melengkapi Metode Rasional hingga HSPW dalam analisis drainase dan banjir rencana sesuai konteks Indonesia serta pedoman PUPR.</p>

<details>
<summary><h3>A. Parameter morfometri DAS pada HSS Snyder (L, Lc, Ct, Cp)</h3></summary>

<p><strong>Brief:</strong> Menetapkan parameter fisik dan koefisien empiris yang mengendalikan waktu respons serta puncak hidrograf Snyder.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu mengukur L dan Lc pada peta DAS serta memilih Ct dan Cp yang konsisten dengan satuan dan karakteristik daerah.</p>

<h4>Poin bahasan</h4>
<ul>
<li>L: panjang alur utama dari outlet hingga titik terjauh.</li>
<li>Lc: jarak outlet ke proyeksi titik tengah DAS.</li>
<li>Ct dan Cp: koefisien kelambatan dan puncak empiris.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>L dan Lc dinyatakan dalam kilometer; Ct bergantung sistem satuan dan kondisi DAS, sedangkan Cp tak berdimensi serta mencerminkan efisiensi limpasan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ukur L sepanjang alur utama dan Lc sepanjang alur dari outlet menuju proyeksi pusat DAS; tetapkan Ct dan Cp melalui kalibrasi lokal atau rujukan yang sepadan satuannya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada peta rupabumi skala 1:25.000, panjang alur utama terukur 48 cm dan jarak outlet ke proyeksi titik berat DAS 28 cm, sehingga L = 48 × 25.000 cm = 12 km dan Lc = 28 × 25.000 cm = 7 km (dengan nilai kalibrasi ilustrasi Ct = 0,75 jam/km⁰·⁶ dan Cp = 0,60). Latihan: hitung L dan Lc jika panjang pada peta 1:50.000 adalah 18 cm dan 11 cm.</p>

<h4>Batas Cakupan</h4>
<p>Koefisien empiris tidak boleh dipindahkan antardaerah tanpa pemeriksaan satuan dan kalibrasi; subbab ini tidak membahas drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Parameter ini menjadi masukan Subbab B; Sumber: Triatmodjo (2008), Hidrologi Terapan, ISBN 979-8451-40-7, Bab 8.</p>

</details>

<details>
<summary><h3>B. Perhitungan waktu kelambatan tp, durasi standar tr, dan debit puncak Qp</h3></summary>

<p><strong>Brief:</strong> Menghitung karakteristik waktu dan puncak hidrograf satuan dari parameter morfometri serta koefisien Snyder.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung tp, tr, dan Qp untuk hujan efektif satuan dengan satuan yang konsisten.</p>

<h4>Poin bahasan</h4>
<ul>
<li>tp = Ct × (L × Lc)⁰·³, dengan koefisien metrik.</li>
<li>Durasi standar hujan efektif: tr = tp ÷ 5,5.</li>
<li>Qp per satuan hujan: 2,78 × Cp × A ÷ tp.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>tp dan tr dinyatakan dalam jam, A dalam km², dan Qp dalam m³/s untuk hujan efektif 1 cm; Ct harus berdimensi sesuai bentuk persamaan metrik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan tp = Ct × (L × Lc)⁰·³, tr = tp ÷ 5,5, dan Qp = 2,78 × Cp × A ÷ tp; masukkan panjang dalam kilometer serta luas dalam kilometer persegi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk L = 12 km, Lc = 7 km, Ct = 0,75 jam/km⁰·⁶, Cp = 0,60, dan A = 25 km², tp = 2,83 jam, tr = 0,515 jam, serta Qp = 14,73 m³/s per cm. Latihan: hitung ulang Qp bila Cp menjadi 0,52.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan merupakan pendekatan empiris untuk hidrograf satuan dan mengasumsikan hujan efektif seragam; tidak membahas materi drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Hasilnya menjadi dasar koreksi durasi pada Subbab C; Sumber: Subramanya (2013), Engineering Hydrology, ISBN 978-1-259-02997-4, Bab 6.</p>

</details>

<details>
<summary><h3>C. Koreksi waktu puncak tpR untuk durasi hujan tak standar</h3></summary>

<p><strong>Brief:</strong> Menyesuaikan waktu puncak ketika durasi hujan rancangan berbeda dari durasi standar Snyder.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu mengoreksi waktu puncak untuk durasi hujan efektif aktual dan menghitung kembali debit puncak hidrograf.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Durasi aktual tR dibandingkan dengan durasi standar tr.</li>
<li>Koreksi waktu puncak memakai seperempat selisih durasi.</li>
<li>Puncak berkurang saat durasi hujan efektif bertambah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>tR adalah durasi hujan efektif aktual dalam jam; tpR merupakan waktu puncak terkoreksi dalam jam, sedangkan QpR menyatakan debit puncak untuk kedalaman hujan satuan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung tpR = tp + (tR − tr) ÷ 4, lalu gunakan QpR = 2,78 × Cp × A ÷ tpR; pastikan tR dan tr memakai satuan jam.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan tp = 2,83 jam, tr = 0,515 jam, tR = 2 jam, Cp = 0,60, dan A = 25 km², tpR = 3,201 jam dan QpR = 13,03 m³/s per cm. Latihan: tentukan tpR jika tR = 1,5 jam.</p>

<h4>Batas Cakupan</h4>
<p>Koreksi ini mengandaikan respons linear dan hujan efektif berdurasi tunggal; tidak membahas drainase umum Buku 16 maupun pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Koreksi ini mendahului estimasi lebar hidrograf pada Subbab D; Sumber: Chow, Maidment, dan Mays (1988), Applied Hydrology, ISBN 0-07-010810-2, Bab 7.</p>

</details>

<details>
<summary><h3>D. Penentuan lebar hidrograf W50, W75, dan modifikasi bentuk Alexeyev</h3></summary>

<p><strong>Brief:</strong> Memperkirakan lebar hidrograf pada ordinat tertentu dan membentuk kurva tak berdimensi Alexeyev.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung W50 dan W75 serta menerapkan kurva Alexeyev sebagai pendekatan bentuk hidrograf.</p>

<h4>Poin bahasan</h4>
<ul>
<li>q = Qp ÷ A adalah debit puncak spesifik.</li>
<li>W50 dan W75 menyatakan lebar pada 50% dan 75% puncak.</li>
<li>Alexeyev memakai ordinat dan waktu tak berdimensi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>q dinyatakan dalam m³/s/km² dan lebar W dalam jam; x = t ÷ T serta y = Q ÷ Qp adalah waktu dan debit tak berdimensi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan W50 = 2,14 ÷ q¹·⁰⁸ dan W75 = 1,22 ÷ q¹·⁰⁸; bentuk Alexeyev dapat ditulis y = 10^[−a(1 − x)² ÷ x], dengan a ditetapkan melalui parameter bentuk dan pemeriksaan volume.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk Qp = 14,73 m³/s dan A = 25 km², q = 0,589 m³/s/km², sehingga W50 = 3,79 jam dan W75 = 2,16 jam; bila a = 1, x = 0,5 menghasilkan y = 0,316. Latihan: hitung W50 dan W75 untuk q = 0,80 m³/s/km².</p>

<h4>Batas Cakupan</h4>
<p>Rumus lebar dan kurva Alexeyev adalah pendekatan empiris yang perlu diuji terhadap bentuk DAS dan volume; tidak membahas Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Lebar dan bentuk kurva membantu penyusunan hidrograf pada Subbab E; Sumber: Sri Harto (1993), Analisis Hidrologi, ISBN 979-511-764-5, Bab 6.</p>

</details>

<details>
<summary><h3>E. Penerapan HSS Snyder-Alexeyev pada DAS perkotaan dan peri-urban Indonesia</h3></summary>

<p><strong>Brief:</strong> Mengintegrasikan parameter Snyder dan bentuk Alexeyev untuk analisis hidrograf banjir pada DAS yang mengalami perubahan tata guna lahan.</p>

<h4>Tujuan</h4>
<p>Mahasiswa mampu menyusun hidrograf satuan sintetik dan menilai kesesuaiannya untuk DAS perkotaan atau peri-urban Indonesia.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan alur, batas DAS, dan perubahan tutupan lahan.</li>
<li>Kalibrasi Ct serta Cp memakai data hujan dan debit.</li>
<li>Pemeriksaan volume, waktu puncak, dan bentuk hidrograf.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>HSS adalah respons limpasan langsung terhadap hujan efektif satuan; hidrograf rancangan diperoleh melalui konvolusi hujan efektif dengan hidrograf satuan berdurasi sepadan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun HSS Snyder terkoreksi, bentuk ordinat Alexeyev, lalu konvolusikan dengan hujan efektif bertahap; periksa kesetaraan volume dan kewajaran debit puncak terhadap kondisi DAS.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk hujan efektif 2 cm yang terpusat dalam satu interval, ordinat hasil skala HSS dengan QpR = 13,03 m³/s per cm menjadi puncak 26,06 m³/s, sebelum penyesuaian bentuk dan waktu interval. Latihan: jelaskan data lapangan minimum untuk mengalibrasi Ct dan Cp di DAS peri-urban.</p>

<h4>Batas Cakupan</h4>
<p>Keandalan menurun pada DAS sangat kecil, bercabang kompleks, atau mengalami perubahan cepat tanpa kalibrasi; subbab ini tidak membahas drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Penerapan mengikuti pemeriksaan banjir rencana menurut SNI; Sumber: BSN (2016), SNI 2415:2016, Pasal 5 dan 6.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Hidrograf Satuan Sintetik (HSS) SCS/NRCS dan Metode Curve Number</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas estimasi hujan efektif dengan metode Curve Number serta pembentukan HSS SCS/NRCS untuk analisis banjir rencana. Metode ini melengkapi pendekatan Metode Rasional hingga HSPW dalam perencanaan drainase perkotaan di Indonesia.</p>

<details>
<summary><h3>A. Kelompok Tanah Hidrologi (HSG A-D) dan penentuan Curve Number (CN)</h3></summary>
<p><strong>Brief:</strong> Klasifikasi tanah dan penggunaan lahan menjadi dasar pemilihan CN.</p>
<h4>Tujuan</h4>
<p>Menetapkan kelompok tanah hidrologi dan CN yang mewakili kondisi lahan daerah tangkapan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>HSG A: infiltrasi tinggi, limpasan rendah.</li>
<li>HSG B, C, D: infiltrasi menurun bertahap.</li>
<li>CN ditentukan dari HSG, tutupan, dan kondisi lahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>HSG mengelompokkan tanah menurut potensi limpasan; A–D menunjukkan infiltrasi dari tinggi ke rendah. CN adalah indeks tanpa satuan bernilai 0–100, sedangkan luas subdaerah dinyatakan dalam km².</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beberapa tutupan, CN komposit = Σ(Aᵢ × CNᵢ) ÷ ΣAᵢ. Petakan tanah dan tutupan, pilih CN dari tabel acuan, lalu hitung rata-rata berbobot luas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Lahan 60% dengan CN 70 dan 40% dengan CN 85 menghasilkan CN komposit = 0,60 × 70 + 0,40 × 85 = 76; latihan: hitung CN komposit untuk proporsi 30% CN 65 dan 70% CN 80.</p>
<h4>Batas Cakupan</h4>
<p>Nilai tabel mengandaikan kondisi tutupan dan pengelolaan yang teridentifikasi, bukan pengukuran infiltrasi langsung; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>CN komposit menjadi masukan Subbab B dan C; Sumber: Chow, Maidment, &amp; Mays (1988), Applied Hydrology, ISBN 0-07-010810-2, Bab 5.</p>
</details>

<details>
<summary><h3>B. Penyesuaian CN terhadap kondisi kelembaban pendahulu (AMC I, II, III)</h3></summary>
<p><strong>Brief:</strong> Kondisi kelembaban awal mengubah CN acuan sebelum hujan rencana dihitung.</p>
<h4>Tujuan</h4>
<p>Menyesuaikan CN kondisi rata-rata menjadi CN untuk tanah kering atau basah berdasarkan kondisi kelembaban pendahulu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>AMC I menunjukkan kondisi kering.</li>
<li>AMC II menjadi kondisi rata-rata acuan.</li>
<li>AMC III menunjukkan kondisi basah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>AMC adalah kelas kelembaban tanah sebelum kejadian hujan; CNII merupakan CN acuan kondisi rata-rata. CNᵢ dan CNᵢᵢᵢ masing-masing menyatakan CN untuk AMC I dan AMC III.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan CNᵢ = CNII ÷ (2,281 − 0,01281 × CNII) dan CNᵢᵢᵢ = CNII ÷ (0,427 + 0,00573 × CNII). Tentukan AMC dari hujan pendahulu dan periode acuan yang sesuai, lalu pilih CN hasil konversi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk CNII = 75, CNᵢ = 75 ÷ 1,32025 = 56,81 dan CNᵢᵢᵢ = 75 ÷ 0,85675 = 87,54; latihan: konversikan CNII = 80 ke AMC I dan III.</p>
<h4>Batas Cakupan</h4>
<p>Konversi ini merupakan pendekatan empiris dan bergantung pada kriteria hujan pendahulu yang dipakai; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>CN hasil penyesuaian digunakan untuk menghitung retensi pada Subbab C; Sumber: Subramanya (2013), Engineering Hydrology, ISBN 978-1-259-02997-4, Bab 7.</p>
</details>

<details>
<summary><h3>C. Perhitungan retensi potensial maksimum S dan hujan efektif kumulatif Pe</h3></summary>
<p><strong>Brief:</strong> Hubungan CN, retensi, dan hujan menghasilkan kedalaman limpasan langsung.</p>
<h4>Tujuan</h4>
<p>Menghitung retensi potensial maksimum dan hujan efektif kumulatif untuk suatu kedalaman hujan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>CN menentukan kapasitas retensi potensial S.</li>
<li>Abstraksi awal Ia lazim diasumsikan 0,2S.</li>
<li>Hujan efektif kumulatif bernilai nol sebelum ambang Ia.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>S adalah retensi potensial maksimum dalam mm, P adalah hujan kumulatif dalam mm, dan Pe adalah limpasan langsung kumulatif dalam mm. Ia menyatakan abstraksi awal, mencakup intersepsi, tampungan, dan infiltrasi awal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung S = 25400 ÷ CN − 254 dan Pe = (P − Ia)² ÷ (P − Ia + S) untuk P &gt; Ia; jika P &le; Ia, Pe = 0. Tetapkan CN, hitung S dan Ia, kemudian evaluasi persamaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk CN = 75 dan P = 60 mm, S = 84,67 mm, Ia = 16,93 mm, sehingga Pe = 43,07² ÷ 127,74 = 14,52 mm; latihan: hitung Pe untuk CN = 80 dan P = 50 mm.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan mengasumsikan rasio Ia/S tetap dan hujan areal seragam, sehingga perlu verifikasi lokal; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Pe menjadi kedalaman hujan masukan HSS pada Subbab D dan E; Sumber: Triatmodjo (2008), Hidrologi Terapan, ISBN 979-8451-40-7, Bab 6.</p>
</details>

<details>
<summary><h3>D. Hidrograf satuan tak berdimensi NRCS dan faktor puncak PRF (0,208 SI)</h3></summary>
<p><strong>Brief:</strong> Hidrograf tak berdimensi mengubah hujan efektif menjadi debit terhadap waktu.</p>
<h4>Tujuan</h4>
<p>Membangun hidrograf limpasan langsung dari hujan efektif dan waktu menuju puncak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ordinat tak berdimensi berupa q/Qp terhadap t/Tp.</li>
<li>PRF menentukan bentuk dan besar puncak hidrograf.</li>
<li>Faktor 0,208 berlaku pada satuan SI yang ditetapkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Qp adalah debit puncak dalam m³/s, A luas daerah tangkapan dalam km², Pe kedalaman hujan efektif dalam mm, dan Tp waktu menuju puncak dalam jam. PRF adalah faktor puncak yang mengatur bentuk hidrograf satuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk PRF standar, Qp = 0,208 × A × Pe ÷ Tp. Tentukan Tp, hitung Qp, lalu kalikan ordinat tak berdimensi q/Qp pada t/Tp dengan Qp dan Tp.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika A = 2 km², Pe = 20 mm, dan Tp = 3 jam, Qp = 0,208 × 2 × 20 ÷ 3 = 2,773 m³/s; latihan: hitung Qp untuk A = 5 km², Pe = 15 mm, Tp = 4 jam.</p>
<h4>Batas Cakupan</h4>
<p>Faktor 0,208 mengandaikan hidrograf NRCS standar dan satuan SI tersebut, bukan bentuk hidrograf terkalibrasi lokal; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Hidrograf tak berdimensi dapat dibandingkan dengan pendekatan segitiga Subbab E; Sumber: Mays (Ed.) (2001), Stormwater Collection Systems Design Handbook, ISBN 978-0-07-135471-4, Bab 5.</p>
</details>

<details>
<summary><h3>E. Hidrograf segitiga SCS dan sensitivitas CN akibat perubahan tutupan lahan</h3></summary>
<p><strong>Brief:</strong> Bentuk segitiga memberi pendekatan ringkas untuk volume dan debit puncak limpasan.</p>
<h4>Tujuan</h4>
<p>Menghitung hidrograf segitiga dan menilai perubahan debit akibat perubahan CN tutupan lahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Waktu dasar segitiga diturunkan dari waktu menuju puncak.</li>
<li>Luas hidrograf harus setara volume limpasan langsung.</li>
<li>CN lebih tinggi umumnya meningkatkan Pe dan debit puncak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>tb adalah waktu dasar hidrograf dalam jam, Tp waktu menuju puncak dalam jam, dan Qp debit puncak dalam m³/s. Untuk segitiga, volume limpasan sama dengan ½ × Qp × tb setelah satuan waktu dikonversi ke detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan tb ≈ 2,67 × Tp dan Qp = 2 × V ÷ (tb × 3600), dengan V = Pe × A × 1000 m³. Hitung Pe untuk tiap skenario CN, kemudian bandingkan Qp dengan luas dan waktu yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk A = 1 km², Pe = 20 mm, dan Tp = 2 jam, V = 20 000 m³, tb = 5,34 jam, serta Qp = 2 × 20 000 ÷ (5,34 × 3600) = 2,081 m³/s; latihan: hitung Qp bila Pe naik menjadi 25 mm dengan Tp tetap.</p>
<h4>Batas Cakupan</h4>
<p>Segitiga menyederhanakan bentuk hidrograf dan tidak merepresentasikan seluruh variasi waktu aliran; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Perubahan CN diturunkan dari tutupan dan HSG pada Subbab A; Sumber: Suripin (2004), Sistem Drainase Perkotaan yang Berkelanjutan, ISBN 979-731-137-6, Bab 7.</p>
</details>

</details>

<details>
<summary><h2>Bab 11: Hidrograf Satuan Sintetik (HSS) Nakayasu untuk DAS di Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan pembentukan HSS Nakayasu, pemeriksaan volume hujan efektif 1 mm, dan penggunaan hidrograf untuk memperkirakan debit banjir saluran primer. HSS melengkapi metode Rasional pada DAS yang memerlukan bentuk hidrograf, dengan parameter yang perlu disesuaikan terhadap kondisi setempat dan pedoman PUPR.</p>

<details>
<summary><h3>A. Parameter waktu kelambatan tg, waktu puncak Tp, dan durasi hujan satuan Tr</h3></summary>

<p><strong>Brief:</strong> Menetapkan skala waktu HSS dari panjang sungai utama dan durasi hujan efektif.</p>

<h4>Tujuan</h4>
<p>Menghitung tg, Tp, dan Tr dalam jam sebagai dasar penentuan waktu ordinat HSS.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Panjang sungai utama L dalam kilometer.</li>
<li>Persamaan tg dibedakan menurut ambang L 15 km.</li>
<li>Tr dipilih konsisten dengan resolusi data hujan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>tg ialah waktu kelambatan DAS, Tp ialah waktu menuju debit puncak, dan Tr ialah durasi hujan efektif satuan, semuanya dalam jam.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk L &gt; 15 km, tg = 0,4 + 0,058L; untuk L &le; 15 km, tg = 0,21L⁰·⁷, sedangkan Tp = tg + 0,8Tr. Tetapkan Tr dari durasi hujan rancangan; bila data terbatas, asumsi awal yang lazim ialah Tr = 0,5tg.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk L = 30 km, tg = 2,14 jam; dengan Tr = 1,07 jam, Tp = 3,00 jam setelah pembulatan. Latihan: hitung tg untuk L = 12 km dan Tp jika Tr = 0,8 jam.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan tg merupakan pendekatan empiris dan bukan pengganti pengukuran waktu tempuh; bagian ini tidak membahas drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Nilai waktu ini menjadi masukan subbab B dan C; Sumber: Triatmodjo, B. (2008), Hidrologi Terapan, ISBN 979-8451-40-7, Bab 6.</p>

</details>

<details>
<summary><h3>B. Penentuan koefisien karakteristik DAS alfa (α) dan waktu resesi T0,3</h3></summary>

<p><strong>Brief:</strong> Memilih parameter resesi berdasarkan karakter DAS, kemudian mengujinya terhadap data pengamatan.</p>

<h4>Tujuan</h4>
<p>Menentukan T0,3 dan α secara terdokumentasi agar bentuk surut hidrograf sesuai respons DAS.</p>

<h4>Poin bahasan</h4>
<ul>
<li>T0,3 adalah waktu surut hingga 30% debit puncak.</li>
<li>α mengendalikan panjang ekor hidrograf Nakayasu.</li>
<li>Klasifikasi medan hanya menjadi nilai awal kalibrasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>T0,3 dinyatakan dalam jam, sedangkan α adalah koefisien tanpa satuan dalam hubungan T0,3 = αtg. Nilai awal α kerap dipilih sekitar 2 untuk medan relatif curam, 1,5 untuk sedang, atau 1 untuk landai.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung T0,3 = αtg, lalu bandingkan waktu resesi hasil model dengan hidrograf terukur. Pilih α melalui uji beberapa nilai yang mempertimbangkan kecocokan bentuk, waktu surut, dan keseimbangan volume.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika tg = 2,14 jam dan α = 1,5, maka T0,3 = 3,21 jam. Latihan: tentukan T0,3 untuk tg = 1,8 jam dan α = 2.</p>

<h4>Batas Cakupan</h4>
<p>Rentang α tersebut hanya nilai awal empiris dan harus diuji dengan data DAS; bagian ini tidak membahas drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Parameter resesi ini membentuk segmen turun pada subbab D; Sumber: Sri Harto, B. (1993), Analisis Hidrologi, ISBN 979-511-764-5, Bab 6.</p>

</details>

<details>
<summary><h3>C. Persamaan debit puncak Qp dan kurva lengkung naik HSS Nakayasu</h3></summary>

<p><strong>Brief:</strong> Mengubah hujan efektif satuan menjadi debit puncak dan ordinat sisi naik hidrograf.</p>

<h4>Tujuan</h4>
<p>Menghitung debit puncak dalam m³/s dan ordinat naik pada waktu t yang ditetapkan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Luas DAS A dinyatakan dalam km².</li>
<li>Hujan efektif satuan R0 bernilai 1 mm.</li>
<li>Kurva naik menggunakan pangkat waktu 2,4.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Qp ialah debit puncak HSS dalam m³/s, A ialah luas DAS dalam km², dan R0 ialah kedalaman hujan efektif dalam mm. t adalah waktu sejak awal hidrograf dalam jam.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Qp = A × R0 ÷ [3,6 × (0,3Tp + T0,3)] dan Q(t) = Qp × (t ÷ Tp)²·⁴ untuk 0 &le; t &le; Tp. Hitung Tp serta T0,3 terlebih dahulu, lalu evaluasi ordinat pada interval waktu seragam.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk A = 50 km², R0 = 1 mm, Tp = 3 jam, dan T0,3 = 3,21 jam, Qp = 50 ÷ [3,6 × 4,11] = 3,38 m³/s; pada t = 1,5 jam, Q = 0,64 m³/s. Latihan: hitung Qp untuk A = 24 km², Tp = 2 jam, dan T0,3 = 2,5 jam.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan mengasumsikan hujan efektif merata dan HSS linear; bagian ini tidak membahas drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Ordinat puncak dan naik diteruskan ke pemeriksaan resesi subbab D; Sumber: Soemarto, C. D. (1995), Hidrologi Teknik, ISBN 32-00-219-8, Bab 8.</p>

</details>

<details>
<summary><h3>D. Tiga segmen lengkung turun (resesi) dan syarat kontinuitas volume 1 mm</h3></summary>

<p><strong>Brief:</strong> Menyusun tiga persamaan surut dan memeriksa apakah luas hidrograf setara hujan efektif 1 mm.</p>

<h4>Tujuan</h4>
<p>Menghitung ordinat resesi berurutan dan mengoreksi HSS agar volume limpasan tepat 1 mm.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Segmen pertama berakhir pada Tp + T0,3.</li>
<li>Segmen kedua berakhir pada Tp + 2,5T0,3.</li>
<li>Integrasi numerik menguji kontinuitas volume HSS.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Q ialah debit pada waktu t, sedangkan Qp, Tp, dan T0,3 mengikuti definisi subbab sebelumnya. Volume sasaran 1 mm pada A km² setara dengan 1.000A m³.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk x = t − Tp, gunakan Q = Qp × 0,3^(x ÷ T0,3) pada 0 &lt; x &le; T0,3; Q = Qp × 0,3^((x + 0,5T0,3) ÷ (1,5T0,3)) hingga x = 2,5T0,3; setelahnya Q = Qp × 0,3^((x + 1,5T0,3) ÷ (2T0,3)). Integrasikan semua ordinat dengan aturan trapesium dan skalakan terhadap rasio 1.000A ÷ volume terhitung.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan Qp = 3,38 m³/s dan T0,3 = 3,21 jam, pada x = 3,21 jam segmen pertama memberi Q = 1,014 m³/s; volume sasaran untuk A = 50 km² ialah 50.000 m³. Latihan: hitung debit segmen kedua saat x = 1,5T0,3.</p>

<h4>Batas Cakupan</h4>
<p>Kontinuitas volume bergantung pada rentang integrasi dan langkah waktu yang memadai; bagian ini tidak membahas drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan volume menjadi dasar pemakaian HSS dalam perhitungan banjir subbab E; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), Applied Hydrology, ISBN 0-07-010810-2, Ch. 7.</p>

</details>

<details>
<summary><h3>E. Kalibrasi parameter α serta contoh perhitungan hidrograf banjir saluran primer</h3></summary>

<p><strong>Brief:</strong> Mengalibrasi α terhadap kejadian terukur dan menerapkan HSS untuk memperoleh debit masuk saluran primer.</p>

<h4>Tujuan</h4>
<p>Menghasilkan hidrograf banjir rancangan yang teruji volume dan menyatakan debit puncak sebagai masukan evaluasi saluran.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kalibrasi membandingkan waktu puncak dan ekor terukur.</li>
<li>Hujan efektif dihitung setelah kehilangan hujan.</li>
<li>Ordinat HSS dikalikan kedalaman hujan efektif.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>α kalibrasi ialah nilai yang meminimalkan selisih hidrograf model dan pengamatan, sedangkan Pe ialah hujan efektif dalam mm. Untuk hujan efektif bertahap, tiap blok menghasilkan HSS yang digeser waktunya dan dijumlahkan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji α pada rentang beralasan, hitung tiap hidrograf satuan, lalu pilih nilai dengan kecocokan debit, waktu puncak, dan volume terbaik. Untuk satu blok hujan, debit banjir langsung adalah Qbanjir(t) = Pe × QHSS(t), dengan Pe dalam mm.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk A = 50 km², tg = 2,14 jam, Tr = 1,07 jam, α = 1,5, dan Pe = 20 mm, diperoleh Tp = 3,00 jam, T0,3 = 3,21 jam, serta Qp banjir = 20 × 3,38 = 67,6 m³/s; angka ini menjadi debit masuk saluran primer sebelum penelusuran. Latihan: jika pengamatan menunjukkan resesi lebih panjang, jelaskan arah perubahan α.</p>

<h4>Batas Cakupan</h4>
<p>Contoh mengabaikan penelusuran saluran, tampungan, dan perubahan tata guna lahan; bagian ini tidak membahas drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Hasil debit dapat dibandingkan dengan kriteria perencanaan dan data banjir setempat; Sumber: BSN (2016), SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana, Pasal 5–7.</p>

</details>
</details>

<details>
<summary><h2>Bab 12: Hidrograf Satuan Sintetik (HSS) Gama I (Sri Harto) dan HSS ITB</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pembentukan hidrograf satuan dari karakteristik DAS dan konservasi volume limpasan. Metode Gama I dan ITB melengkapi pendekatan Metode Rasional serta menjadi pilihan dalam analisis debit banjir rencana sesuai konteks SNI 2415:2016.</p>

<details>
<summary><h3>A. Parameter morfometri HSS Gama I: SF, SN, WF, RUA, SIM, JN, dan D</h3></summary>
<p><strong>Brief:</strong> Parameter morfometri menghubungkan bentuk jaringan sungai dan DAS dengan respons hidrologis.</p>
<h4>Tujuan</h4>
<p>Menghitung tujuh parameter morfometri secara konsisten dari batas DAS dan jaringan sungai terpetakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>SF: rasio frekuensi sungai tingkat satu terhadap seluruh tingkat.</li>
<li>SN: rasio jumlah segmen tingkat satu terhadap total segmen.</li>
<li>WF, RUA, SIM, JN, D: bentuk, luas hulu, indeks simetri, pertemuan, kerapatan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>WF ialah lebar DAS pada 0,75L dibagi lebar pada 0,25L, RUA ialah luas hulu titik 0,9L dibagi luas DAS, dan SIM ialah rasio luas relatif hulu terhadap hilir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung SF=N₁/NΣ, SN=n₁/nΣ, JN jumlah pertemuan sungai, dan D=LΣ/A; ukur panjang dalam km dan luas dalam km² dari peta atau DEM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika N₁=12, NΣ=20, n₁=30, nΣ=50, LΣ=84 km, dan A=28 km², maka SF=0,60, SN=0,60, dan D=3,00 km/km²; latihan: hitung D untuk LΣ=96 km dan A=32 km².</p>
<h4>Batas Cakupan</h4>
<p>Hasil bergantung pada skala peta, ambang ekstraksi alur, dan definisi pembagian tingkat sungai; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Parameter ini menjadi masukan subbab B; Sumber: Sri Harto (1993), Analisis Hidrologi, ISBN 979-511-764-5, Bab 5–7.</p>
</details>

<details>
<summary><h3>B. Persamaan empiris TR, Qp, TB, K, Qb, dan kurva resesi HSS Gama I</h3></summary>
<p><strong>Brief:</strong> Persamaan empiris Gama I membentuk karakteristik waktu, debit puncak, aliran dasar, dan resesi.</p>
<h4>Tujuan</h4>
<p>Menentukan parameter hidrograf Gama I dari morfometri DAS dan memeriksa konsistensi satuan serta volume.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TR dipengaruhi panjang sungai, SF, dan SIM.</li>
<li>Qp, TB, K, dan Qb dihitung memakai persamaan empiris.</li>
<li>Kurva resesi menggambarkan penurunan debit setelah puncak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>TR dan TB dinyatakan jam, Qp dan Qb m³/s, K jam, A km², L km, serta S kemiringan sungai tanpa satuan; koefisien mengikuti sistem satuan asli Gama I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan TR=0,43(L/(100SF))³+1,0665SIM+1,2775 dan Qp=0,1836A⁰·⁵⁸⁸⁶TR⁻⁰·⁴⁰⁰⁸JN⁰·²³⁸¹; hitung TB=27,4132TR⁰·¹⁴⁵⁷S⁻⁰·⁰⁹⁸⁶SN⁰·⁷³⁴⁴RUA⁰·²⁵⁷⁴, K=0,5617A⁰·¹⁷⁹⁸S⁻⁰·¹⁴⁴⁶SF⁻¹·⁰⁸⁹⁷D⁰·⁰⁴⁵², dan Qb=0,4751A⁰·⁶⁴⁴⁴D⁰·⁹⁴³⁰.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk A=25, TR=3 jam, JN=4, persamaan memberi Qp=0,1836×25⁰·⁵⁸⁸⁶×3⁻⁰·⁴⁰⁰⁸×4⁰·²³⁸¹=1,093 m³/s; latihan: hitung Qp jika A=36, TR=4 jam, JN=5.</p>
<h4>Batas Cakupan</h4>
<p>Koefisien empiris hanya layak diterapkan dalam domain kalibrasi dan definisi morfometri sumber; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Hasilnya dibandingkan dengan ITB pada subbab E; Sumber: Sri Harto (1993), Analisis Hidrologi, ISBN 979-511-764-5, Bab 6–7.</p>
</details>

<details>
<summary><h3>C. Konsep konservasi massa pada HSS ITB-1 (persamaan tunggal) dan ITB-2</h3></summary>
<p><strong>Brief:</strong> HSS ITB menurunkan ordinat aliran dari bentuk hidrograf dengan menjaga kesetaraan volume limpasan.</p>
<h4>Tujuan</h4>
<p>Menjelaskan normalisasi volume pada ITB-1 dan pengembangan ordinat hidrograf pada ITB-2.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Volume hidrograf satuan sama dengan hujan efektif satuan kali luas DAS.</li>
<li>ITB-1 memakai satu persamaan untuk ordinat tak berdimensi.</li>
<li>ITB-2 membentuk ordinat melalui parameter bentuk hidrograf.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Q(t) ialah debit m³/s, A luas DAS m², R hujan efektif m, dan t waktu s; integral Q(t) terhadap waktu harus sama dengan AR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konservasi massa ditulis ∫Q(t)dt=AR; bentuk tunggal ITB-1 dan ordinat ITB-2 dinormalisasi terhadap waktu puncak serta debit puncak sebelum diskretisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk A=2×10⁶ m² dan R=0,01 m, volume limpasan ialah 2×10⁶×0,01=20.000 m³; latihan: tentukan volumenya jika R=0,015 m.</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan volume mensyaratkan hujan efektif seragam dan tidak membahas transformasi spasial; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Normalisasi ini mendasari hitungan subbab D; Sumber: Natakusumah, D. K. dkk. (2011), Prosedur Umum Perhitungan HSS ITB-1 dan ITB-2, Jurnal Teknik Sipil ITB, 18(3).</p>
</details>

<details>
<summary><h3>D. Perhitungan faktor puncak Cp, luas tak berdimensi AHSS, dan ordinat HSS ITB</h3></summary>
<p><strong>Brief:</strong> Faktor puncak dan luas kurva mengubah hidrograf tak berdimensi menjadi ordinat berdimensi.</p>
<h4>Tujuan</h4>
<p>Menghitung faktor puncak, luas kurva, dan ordinat debit yang memenuhi volume satuan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cp menghubungkan debit puncak, luas DAS, hujan, dan waktu puncak.</li>
<li>AHSS ialah integral ordinat tak berdimensi terhadap waktu tak berdimensi.</li>
<li>Ordinat dimensional diperoleh melalui skala debit dan waktu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>AHSS=∫q* dτ, dengan q* ordinat debit tak berdimensi dan τ=t/Tp; Cp=QpTp/(AR) tak berdimensi apabila satuan konsisten.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kurva ternormalisasi, AHSS=1/Cp; hitung luas dengan Σ[(q*i+q*i+1)/2]Δτ, lalu gunakan Q(t)=q*(τ)AR/Tp dan periksa integral debitnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika A=1 km², R=10 mm, Tp=2 jam, dan Qp=1,389 m³/s, maka Cp=1,389×7200/(1.000.000×0,01)=1,000 dan AHSS=1; latihan: hitung Cp untuk Qp=1,0 m³/s dengan data lainnya sama.</p>
<h4>Batas Cakupan</h4>
<p>Integrasi numerik bergantung pada interval waktu dan ketelitian ordinat; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Normalisasi ordinat mendukung evaluasi metode pada subbab E; Sumber: Natakusumah, D. K. dkk. (2011), Prosedur Umum Perhitungan HSS ITB-1 dan ITB-2, Jurnal Teknik Sipil ITB, 18(3).</p>
</details>

<details>
<summary><h3>E. Perbandingan hasil Nakayasu, Gama I, dan ITB dalam kerangka SNI 2415:2016</h3></summary>
<p><strong>Brief:</strong> Perbandingan metode perlu memakai masukan, hujan efektif, dan langkah pemeriksaan yang setara.</p>
<h4>Tujuan</h4>
<p>Membandingkan debit puncak, waktu puncak, durasi, dan volume dari tiga HSS untuk pemilihan debit rencana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nakayasu memakai parameter panjang sungai dan waktu konsentrasi empiris.</li>
<li>Gama I memanfaatkan morfometri jaringan sungai DAS.</li>
<li>ITB menekankan bentuk hidrograf dan konservasi volume.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Qp ialah debit puncak m³/s, Tp waktu puncak jam, dan V volume m³; SNI 2415:2016 mensyaratkan pemilihan metode sesuai data dan kondisi DAS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan hujan efektif serta interval waktu sama, hitung Qp, Tp, dan V masing-masing, kemudian uji V=AR dan bandingkan kelayakan parameter terhadap karakteristik DAS.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk DAS 10 km² dan hujan efektif 20 mm, ketiga metode wajib menghasilkan V=10.000.000×0,02=200.000 m³; latihan: bandingkan tiga Qp bila hasil simulasi masing-masing 18, 21, dan 19 m³/s.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan tidak menetapkan satu metode terbaik tanpa data kalibrasi dan pemeriksaan hidrologis; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Kerangka pemilihan merujuk SNI; Sumber: BSN (2016), SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana, Pasal 4–7.</p>
</details>

<details>
<summary><h3>F. Kriteria pemilihan metode HSS berdasarkan data peta rupabumi dan DEM</h3></summary>
<p><strong>Brief:</strong> Ketersediaan dan mutu data menentukan metode HSS yang dapat diterapkan serta tingkat ketidakpastiannya.</p>
<h4>Tujuan</h4>
<p>Menetapkan kriteria pemilihan HSS berdasarkan resolusi, kelengkapan, dan konsistensi data topografi serta sungai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peta rupabumi menyediakan kontur, alur, dan batas DAS terverifikasi.</li>
<li>DEM mendukung delineasi otomatis dan perhitungan morfometri.</li>
<li>Pilih metode sesuai kalibrasi regional dan mutu data hujan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>DEM ialah model elevasi digital dengan resolusi sel tertentu, sedangkan peta rupabumi memuat informasi planimetris dan elevasi; keduanya harus memakai datum dan proyeksi yang konsisten.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan batas DAS, panjang alur, luas, dan kerapatan sungai dari sumber berbeda; gunakan Gama I bila morfometri lengkap, ITB bila bentuk hidrograf dapat dibangun, dan Nakayasu sebagai pembanding empiris.</p>
<h4>Contoh &amp; latihan</h4>
<p>DEM sel 30 m menghasilkan A=12,4 km², sedangkan peta rupabumi menghasilkan 12,1 km², sehingga selisih relatifnya 100×0,3/12,1=2,48%; latihan: hitung selisih relatif bila luas DEM 15,6 km² dan peta 15,0 km².</p>
<h4>Batas Cakupan</h4>
<p>Resolusi DEM, vegetasi, bangunan, dan koreksi alur dapat mengubah delineasi serta parameter; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Kriteria ini melengkapi evaluasi SNI pada subbab E; Sumber: Kementerian PUPR (2014), Permen PU No. 12/PRT/M/2014 Penyelenggaraan Sistem Drainase Perkotaan, Lampiran I–II.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Hidrograf Satuan Pengamatan Wilayah (HSPW) dan Regionalisasi DAS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan hidrograf satuan dari data hujan dan debit terukur serta penggunaannya untuk DAS tanpa data memadai. HSPW melengkapi metode rasional dalam analisis banjir rencana dan penyusunan dokumen teknis PUPR.</p>

<details>
<summary><h3>A. Konsep HSPW dari rekaman pos duga air (AWLR) dan penakar hujan wilayah</h3></summary>
<p><strong>Brief:</strong> Penurunan respons aliran langsung DAS dari data hujan dan muka air terukur.</p>
<h4>Tujuan</h4>
<p>Menghasilkan hidrograf satuan terukur dengan memisahkan aliran langsung dan menetapkan hujan efektif wilayah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan waktu dan kelengkapan rekaman AWLR.</li>
<li>Kalibrasi lengkung debit dan pemisahan aliran dasar.</li>
<li>Interpolasi hujan wilayah serta pemeriksaan konsistensi satuan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>HSPW ialah respons aliran langsung terhadap satu satuan kedalaman hujan efektif berdurasi tertentu di DAS pengamatan. Q menyatakan debit dalam m³/s, Pₑ kedalaman hujan efektif dalam mm, dan A luas DAS dalam km².</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hujan wilayah metode poligon Thiessen ialah P̄ = Σ(AᵢPᵢ) ÷ ΣAᵢ; volume limpasan langsung V = Σ[(Qⱼ + Qⱼ₊₁) ÷ 2]Δt. Sinkronkan data, pisahkan aliran dasar, lalu bagi debit langsung dengan Pₑ.</p>
<h4>Contoh &amp; latihan</h4>
<p>DAS 50 km² menghasilkan V = 150.000 m³, sehingga Pₑ = V ÷ (A × 1.000) = 3 mm; debit terukur 12 m³/s menjadi ordinat HSPW 4 m³/s/mm. Latihan: hitung Pₑ untuk V = 90.000 m³ dan A = 30 km².</p>
<h4>Batas Cakupan</h4>
<p>Hasil berlaku jika pencatatan hujan dan debit tersinkron serta hubungan muka air–debit stabil; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Menjadi masukan Subbab B; Sumber: Sri Harto (1993), Analisis Hidrologi, ISBN 979-511-764-5, Bab 5–7.</p>
</details>

<details>
<summary><h3>B. Ekstraksi hidrograf satuan dari hujan tunggal dan dekonvolusi matriks hujan majemuk</h3></summary>
<p><strong>Brief:</strong> Pemulihan respons satuan dari kejadian hujan tunggal atau deret hujan efektif.</p>
<h4>Tujuan</h4>
<p>Menghitung ordinat HSPW melalui normalisasi limpasan tunggal atau penyelesaian persamaan konvolusi hujan majemuk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penetapan interval waktu dan hujan efektif.</li>
<li>Normalisasi debit langsung terhadap kedalaman hujan.</li>
<li>Penyelesaian matriks konvolusi dengan pemeriksaan residu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uⱼ ialah ordinat hidrograf satuan pada waktu j dalam m³/s/mm, sedangkan Pₑ,ᵢ ialah hujan efektif interval i dalam mm. Qₖ adalah debit langsung pada waktu k dalam m³/s, dengan konvensi indeks berbasis nol (k, i, j = 0, 1, 2, ...).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konvolusi diskret dinyatakan Qₖ = ΣPₑ,ᵢUₖ₋ᵢ; susun sistem linear berurutan, selesaikan U, lalu periksa volume dan residu. Untuk hujan tunggal, bagi tiap ordinat debit langsung dengan kedalaman hujan efektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Pₑ = [1, 2] mm dan U = [2, 1] m³/s/mm, konvolusi menghasilkan Q = [2, 5, 2] m³/s; dekonvolusi berurutan mengembalikan U = [2, 1]. Latihan: tentukan U jika Pₑ = [1, 1] mm dan Q = [3, 5] m³/s.</p>
<h4>Batas Cakupan</h4>
<p>Solusi peka terhadap derau dan matriks hampir singular; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan pengolahan data Subbab A; Sumber: Chow, Maidment, dan Mays (1988), Applied Hydrology, ISBN 0-07-010810-2, Ch. 7–8.</p>
</details>

<details>
<summary><h3>C. Penyusunan HSPW rata-rata regional untuk DAS sejenis dalam Wilayah Sungai</h3></summary>
<p><strong>Brief:</strong> Penggabungan HSPW terukur dari DAS yang memiliki karakteristik hidrologis sebanding.</p>
<h4>Tujuan</h4>
<p>Menyusun kurva HSPW regional berdimensi seragam dan menetapkan batas penerapannya pada DAS tanpa pengamatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengelompokan DAS menurut luas, relief, tanah, dan tutupan lahan.</li>
<li>Penyamaan durasi hujan satuan dan interval waktu.</li>
<li>Perataan ordinat serta evaluasi sebaran antardAS.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>HSPW regional ialah kurva representatif dari DAS sejenis dalam satu Wilayah Sungai setelah penyamaan skala waktu dan hujan satuan. Ūⱼ adalah ordinat rata-rata dalam m³/s/mm, dan n menyatakan jumlah DAS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rata-rata ordinat ialah Ūⱼ = ΣUᵢⱼ ÷ n; hitung simpangan baku sⱼ = √[Σ(Uᵢⱼ − Ūⱼ)² ÷ (n − 1)]. Seleksi DAS sejenis, samakan durasi, lalu laporkan Ūⱼ beserta rentang sebarannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk tiga DAS dengan puncak 12, 18, dan 15 m³/s/mm, rata-rata puncak = 45 ÷ 3 = 15 m³/s/mm; s = √9 = 3 m³/s/mm. Latihan: hitung rata-rata puncak untuk 10, 14, dan 16 m³/s/mm.</p>
<h4>Batas Cakupan</h4>
<p>Regionalisasi tidak sah jika respons DAS berbeda nyata atau data tidak seragam; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan HSPW Subbab B; Sumber: Subramanya (2013), Engineering Hydrology, ISBN 978-1-259-02997-4, Ch. 7–8.</p>
</details>

<details>
<summary><h3>D. Kalibrasi parameter HSS Nakayasu, Snyder, dan ITB terhadap HSPW terukur</h3></summary>
<p><strong>Brief:</strong> Penyesuaian parameter hidrograf satuan sintetis agar sesuai dengan bentuk HSPW hasil pengamatan.</p>
<h4>Tujuan</h4>
<p>Mengoptimalkan parameter model dan menilai kecocokan puncak, waktu puncak, volume, serta bentuk resesi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penetapan fungsi objektif berdasarkan ordinat terukur.</li>
<li>Kalibrasi parameter waktu dan debit puncak.</li>
<li>Validasi pada kejadian hujan terpisah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>HSS adalah hidrograf satuan sintetis, sedangkan HSPW menjadi kurva acuan pengamatan. Qₘ dan Qₒ masing-masing menyatakan debit model dan observasi dalam m³/s; RMSE menyatakan galat kuadrat rata-rata dalam m³/s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>RMSE = √[Σ(Qₘ − Qₒ)² ÷ n]; pilih parameter Nakayasu, Snyder, atau ITB yang meminimalkan galat dengan kendala volume dan waktu puncak. Kalibrasikan satu kejadian, kemudian uji parameter pada kejadian lain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk galat ordinat 2, −1, dan 1 m³/s, RMSE = √[(4 + 1 + 1) ÷ 3] = √2 = 1,414 m³/s. Latihan: hitung RMSE untuk galat 1, 2, dan 2 m³/s.</p>
<h4>Batas Cakupan</h4>
<p>Kalibrasi bersifat spesifik DAS dan rentang kejadian yang diuji; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan hasil Subbab C; Sumber: Natakusumah dkk. (2011), Prosedur Umum Perhitungan HSS ITB-1 dan ITB-2, Jurnal Teknik Sipil ITB, 18(3).</p>
</details>

<details>
<summary><h3>E. Penerapan HSPW dalam dokumen teknis BWS/BBWS Kementerian PUPR</h3></summary>
<p><strong>Brief:</strong> Penerjemahan HSPW menjadi dasar debit rencana yang terdokumentasi dan dapat ditelusuri.</p>
<h4>Tujuan</h4>
<p>Menyajikan metode, data, asumsi, dan hasil penerapan HSPW secara konsisten dalam dokumen teknis BWS/BBWS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dokumentasi sumber data, pemeriksaan mutu, dan periode rekaman.</li>
<li>Penyajian hujan efektif, HSPW, serta hidrograf rancangan.</li>
<li>Pemeriksaan konsistensi terhadap kriteria dan standar berlaku.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dokumen teknis memuat jejak perhitungan dari data dasar hingga debit rencana dan rekomendasi desain. Qᵣ adalah debit rencana dalam m³/s, sedangkan Pₑ adalah hujan efektif dalam mm.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk hujan efektif seragam berdurasi sesuai HSPW, Qᵣ,ₖ = PₑUₖ; untuk beberapa interval gunakan Qₖ = ΣPₑ,ᵢUₖ₋ᵢ. Cantumkan data, satuan, periode ulang, parameter, pemeriksaan, dan dasar pemilihan metode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika Pₑ = 4 mm dan puncak HSPW = 3 m³/s/mm, debit puncak limpasan langsung = 4 × 3 = 12 m³/s. Latihan: hitung debit puncak untuk Pₑ = 2,5 mm dengan ordinat puncak 4 m³/s/mm.</p>
<h4>Batas Cakupan</h4>
<p>Penerapan mengikuti mutu data dan kriteria proyek yang berlaku; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan hasil Subbab A–D; Sumber: BSN (2016), SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana, Pasal 4–7.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Penelusuran Banjir (Flood Routing) pada Saluran dan Kolam Tampungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perubahan debit dan tampungan saat banjir merambat melalui saluran atau kolam. Penelusuran menghubungkan hidrograf rencana dari Metode Rasional hingga HSPW dengan evaluasi prasarana drainase perkotaan sesuai konteks perencanaan PUPR.</p>

<details>
<summary><h3>A. Persamaan Kontinuitas Penelusuran Hidrologis I − O = dS/dt</h3></summary>

<p><strong>Brief:</strong> Neraca aliran untuk menghitung perubahan tampungan.</p>

<h4>Tujuan</h4>
<p>Menghitung perubahan tampungan dari selisih debit masuk dan keluar pada setiap interval waktu.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Neraca massa untuk volume kendali.</li>
<li>Konvensi tanda debit masuk dan keluar.</li>
<li>Diskretisasi waktu dan pemeriksaan satuan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>I ialah debit masuk dan O debit keluar, keduanya dalam m³/s; S ialah tampungan dalam m³ dan t waktu dalam sekon.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kontinuitasnya I − O = dS/dt, atau ΔS ≈ (Ī − Ō)Δt; tetapkan interval, tentukan debit rata-rata, lalu akumulasikan ΔS.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika Ī = 8 m³/s, Ō = 5 m³/s, dan Δt = 600 s, maka ΔS = (8 − 5) × 600 = 1.800 m³; latihan: hitung ΔS saat Ī = 6, Ō = 4 m³/s dan Δt = 900 s.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan mengasumsikan volume kendali terdefinisi dan mengabaikan kehilangan air bila tidak dimasukkan; cakupan tidak meliputi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Neraca ini menjadi dasar metode B dan C; Sumber: Chow, Maidment, &amp; Mays (1988), Applied Hydrology, ISBN 0-07-010810-2, Ch. Routing dan reservoir.</p>

</details>

<details>
<summary><h3>B. Metode Muskingum untuk Penelusuran Aliran Saluran dan Penentuan K serta x</h3></summary>

<p><strong>Brief:</strong> Pendekatan tampungan aliran untuk merambatkan hidrograf dalam saluran.</p>

<h4>Tujuan</h4>
<p>Menelusuri hidrograf saluran dengan parameter K dan x serta koefisien yang memenuhi neraca debit.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Hubungan tampungan S = K[xI + (1 − x)O].</li>
<li>K merepresentasikan waktu rambat aliran.</li>
<li>x mengatur bobot debit masuk dan keluar.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>K berdimensi waktu, x tidak berdimensi dan umumnya 0–0,5; I, O dalam m³/s, S dalam m³, dan Δt dalam sekon.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan O₂ = C₀I₂ + C₁I₁ + C₂O₁, dengan C₀ = (Δt/2 − Kx)/D, C₁ = (Δt/2 + Kx)/D, C₂ = [K(1 − x) − Δt/2]/D, dan D = K(1 − x) + Δt/2; taksir K serta x dari data hidrograf terukur, lalu hitung berurutan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk K = 7.200 s, x = 0,2, Δt = 3.600 s, I₁ = 10, I₂ = 20, dan O₁ = 8 m³/s, koefisiennya 1/21, 9/21, 11/21 sehingga O₂ = 198/21 = 9,4286 m³/s; latihan: hitung O₂ jika I₂ menjadi 24 m³/s.</p>

<h4>Batas Cakupan</h4>
<p>Metode berlaku untuk aliran satu dimensi dengan parameter tetap pada ruas yang ditelaah; cakupan tidak meliputi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Hasil penelusuran saluran dapat menjadi inflow bagi kolam pada subbab C; Sumber: Subramanya (2013), Engineering Hydrology, ISBN 978-1-259-02997-4, Ch. 8.</p>

</details>

<details>
<summary><h3>C. Metode Level Pool Routing (Modified Puls) pada Kolam Retensi Drainase</h3></summary>

<p><strong>Brief:</strong> Penelusuran tampungan kolam dengan muka air dianggap seragam.</p>

<h4>Tujuan</h4>
<p>Menentukan debit keluar dan tampungan kolam pada tiap interval berdasarkan hidrograf masuk serta kurva tampungan-keluaran.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Muka air kolam dianggap horizontal.</li>
<li>Debit keluar ditentukan oleh elevasi muka air.</li>
<li>Perhitungan memakai persamaan Modified Puls.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>S ialah tampungan kolam (m³), I dan O ialah debit masuk dan keluar (m³/s), sedangkan Δt dinyatakan dalam sekon.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Persamaan diskret ialah S₂/Δt + O₂/2 = S₁/Δt − O₁/2 + (I₁ + I₂)/2; bentuk ulang menjadi S₂/Δt + O₂/2, lalu cari pasangan S₂ dan O₂ pada kurva kolam.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk Δt = 3.600 s, S₁ = 10.000 m³, O₁ = 1, I₁ = 2, I₂ = 4 m³/s dan hubungan S = 6.400 + 3.600O, diperoleh S₂/3.600 + O₂/2 = 5,2778, sehingga O₂ = 2,3333 m³/s dan S₂ = 14.800 m³; latihan: ulangi jika I₂ = 5 m³/s.</p>

<h4>Batas Cakupan</h4>
<p>Asumsi kolam berpermukaan seragam tidak mewakili gelombang muka air kompleks; cakupan tidak meliputi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Metode ini memakai kurva pada subbab D untuk menguji reduksi puncak di subbab E; Sumber: Triatmodjo (2008), Hidrologi Terapan, ISBN 979-8451-40-7, Bab 9.</p>

</details>

<details>
<summary><h3>D. Kurva Hubungan Elevasi-Tampungan-Keluaran (Storage-Indication Curve)</h3></summary>

<p><strong>Brief:</strong> Penyusunan kurva yang menghubungkan muka air, volume kolam, dan debit pelimpah.</p>

<h4>Tujuan</h4>
<p>Menyusun kurva indikasi tampungan untuk interpolasi debit keluar selama penelusuran kolam.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Elevasi muka air terhadap tampungan kumulatif.</li>
<li>Elevasi terhadap debit struktur keluaran.</li>
<li>Interpolasi nilai indikasi pada interval waktu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Elevasi z dinyatakan dalam m, S dalam m³, O dalam m³/s; kurva indikasi Modified Puls memetakan S/Δt + O/2 terhadap elevasi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung S(z) dari geometri kolam dan O(z) dari karakteristik keluaran, lalu bentuk J(z) = S(z)/Δt + O(z)/2; gunakan tabel elevasi dan interpolasi linear untuk memperoleh pasangan S–O.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk Δt = 600 s, tabel S = 0, 1.000, 2.000 m³ dan O = 0, 1, 2 m³/s menghasilkan J = 0; 2,167; 4,333 m³/s; latihan: hitung J saat S = 1.500 m³ dan O = 1,5 m³/s.</p>

<h4>Batas Cakupan</h4>
<p>Interpolasi linear hanya layak pada rentang data kurva dan geometri yang konsisten; cakupan tidak meliputi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Kurva ini menyediakan hubungan operasi untuk subbab C; Sumber: Soemarto (1995), Hidrologi Teknik (Ed. 2), ISBN 32-00-219-8, Bab 8.</p>

</details>

<details>
<summary><h3>E. Evaluasi Reduksi Puncak Banjir antara Debit Inflow dan Outflow Kolam</h3></summary>

<p><strong>Brief:</strong> Perbandingan puncak hidrograf masuk dan keluar untuk menilai kinerja tampungan.</p>

<h4>Tujuan</h4>
<p>Mengukur penurunan debit puncak dan perubahan waktu puncak akibat penelusuran kolam.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Debit puncak inflow dan outflow.</li>
<li>Persentase reduksi puncak debit.</li>
<li>Pergeseran waktu puncak hidrograf.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Qp,I dan Qp,O ialah debit puncak masuk dan keluar dalam m³/s; ΔQp ialah selisih puncak dan tr ialah waktu relatif puncak dalam sekon.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Reduksi relatif R = [(Qp,I − Qp,O)/Qp,I] × 100%; tentukan kedua puncak dari hidrograf pada interval waktu yang sama, lalu laporkan R dan selisih waktu puncaknya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika Qp,I = 12 m³/s pada jam ke-4 dan Qp,O = 7 m³/s pada jam ke-6, maka ΔQp = 5 m³/s, R = 41,6667%, dan keterlambatan puncak 2 jam; latihan: hitung R untuk puncak 15 dan 9 m³/s.</p>

<h4>Batas Cakupan</h4>
<p>Persentase reduksi tidak menggantikan pemeriksaan volume, elevasi, dan kapasitas struktur; cakupan tidak meliputi Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>

<h4>Keterkaitan</h4>
<p>Evaluasi ini menilai keluaran penelusuran kolam pada subbab C dan D; Sumber: Suripin (2004), Sistem Drainase Perkotaan yang Berkelanjutan, ISBN 979-731-137-6, Bab 9.</p>

</details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Perencanaan Saluran Terbuka dari Debit Rasional hingga HSS/HSPW</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan debit Rasional, HSS, dan HSPW untuk merancang serta memeriksa saluran terbuka. Pemilihan kala ulang dan kriteria desain harus diselaraskan dengan ketentuan PUPR, kondisi setempat, dan standar yang berlaku.</p>

<details>
<summary><h3>A. Penetapan kala ulang rencana saluran tersier, sekunder, dan primer PUPR</h3></summary>
<p><strong>Brief:</strong> Menetapkan kala ulang berdasarkan tingkat layanan, risiko, dan ketentuan setempat.</p>
<h4>Tujuan</h4>
<p>Menentukan kala ulang desain untuk saluran tersier, sekunder, dan primer dengan mempertimbangkan klasifikasi jaringan serta konsekuensi genangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Klasifikasi saluran dan luas daerah layanan.</li>
<li>Risiko genangan dan tingkat kerugian.</li>
<li>Verifikasi kriteria pada dokumen PUPR berlaku.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kala ulang T adalah rata-rata interval tahunan kejadian debit yang menyamai atau melampaui nilai tertentu, dalam tahun; peluang tahunan P = 1 ÷ T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk asumsi peluang tahunan stasioner, P = 1 ÷ T; tetapkan T menurut pedoman, klasifikasi saluran, kajian risiko, dan persetujuan penyelenggara, bukan melalui satu angka universal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kajian menetapkan T = 5 tahun, P = 1 ÷ 5 = 0,20 atau 20% per tahun; latihan: hitung P untuk T = 10 tahun.</p>
<h4>Batas Cakupan</h4>
<p>Nilai T tidak menggantikan pemeriksaan ketentuan daerah dan perubahan iklim; subbab ini tidak membahas drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Hasilnya menjadi masukan debit pada Subbab B; Sumber: Kementerian PUPR (2014), Permen PU No. 12/PRT/M/2014, Lampiran I dan II, tanpa ISBN.</p>
</details>

<details>
<summary><h3>B. Konversi debit rencana Rasional/HSS menjadi dimensi saluran Manning</h3></summary>
<p><strong>Brief:</strong> Mengubah debit puncak terpilih menjadi geometri saluran yang memenuhi kapasitas hidraulik.</p>
<h4>Tujuan</h4>
<p>Menghitung dimensi awal saluran dari debit rencana, kemiringan energi, kekasaran, dan geometri penampang yang ditetapkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Debit Rasional atau puncak hidrograf HSS.</li>
<li>Luas basah, jari-jari hidraulik, dan kemiringan.</li>
<li>Pemeriksaan kecepatan serta kapasitas penampang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Q adalah debit dalam m³/s, A luas basah dalam m², R jari-jari hidraulik dalam m, S kemiringan energi, dan n koefisien Manning.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Q = (1 ÷ n) × A × R<sup>2/3</sup> × S<sup>1/2</sup>; pilih bentuk penampang, hitung A dan R, lalu iterasikan dimensinya hingga kapasitas sekurang-kurangnya Q rencana.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saluran persegi panjang b = 1,0 m, y = 0,8 m, n = 0,015, S = 0,001 memberi A = 0,80 m², R = 0,308 m, dan Q ≈ 0,769 m³/s; latihan: hitung Q jika y = 0,9 m.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan Manning mengasumsikan aliran seragam dan kondisi kekasaran terwakili; pembahasan dibatasi pada desain saluran, bukan drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Dimensi hasil menjadi dasar pemeriksaan muka air pada Subbab C; Sumber: Chow, Maidment, dan Mays (1988), Applied Hydrology, ISBN 0-07-010810-2, Bab 14.</p>
</details>

<details>
<summary><h3>C. Penentuan tinggi jagaan (freeboard) dan profil muka air pertemuan saluran</h3></summary>
<p><strong>Brief:</strong> Memeriksa jarak aman puncak air terhadap tepi saluran serta kecocokan muka air pada simpang.</p>
<h4>Tujuan</h4>
<p>Menentukan tinggi jagaan dari muka air rencana dan mengevaluasi muka air pada pertemuan saluran untuk mencegah limpasan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Elevasi dasar, muka air, dan puncak saluran.</li>
<li>Rugi energi pada simpang dan perubahan penampang.</li>
<li>Pengaruh debit serentak dari saluran cabang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tinggi jagaan f adalah selisih elevasi puncak saluran dan muka air rencana, dalam m; H adalah tinggi energi, z elevasi dasar, dan V kecepatan, masing-masing dalam m atau m/s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung f = elevasi puncak − elevasi muka air; bandingkan energi E = z + y + αV² ÷ (2g) di kedua sisi simpang dengan memasukkan rugi energi lokal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Elevasi puncak 12,00 m dan muka air 11,55 m menghasilkan f = 0,45 m; latihan: tentukan f jika muka air naik 0,12 m.</p>
<h4>Batas Cakupan</h4>
<p>Nilai jagaan wajib mengikuti standar dan kondisi lapangan, sedangkan perhitungan energi sederhana tidak mewakili aliran tak tunak; materi tidak mencakup Buku 16 atau SWMM/ICM Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan ini memakai geometri Subbab B dan mendukung evaluasi simpang; Sumber: Suripin (2004), Sistem Drainase Perkotaan yang Berkelanjutan, ISBN 979-731-137-6, Bab 8.</p>
</details>

<details>
<summary><h3>D. Integrasi pelimpah samping (side weir) dan kolam tampungan pada saluran</h3></summary>
<p><strong>Brief:</strong> Menilai pelepasan debit melalui pelimpah samping dan penahanan limpasan dalam kolam tampungan.</p>
<h4>Tujuan</h4>
<p>Mengestimasi debit limpasan pelimpah dan perubahan tampungan kolam untuk mengurangi debit yang diteruskan ke saluran hilir.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Panjang mercu dan tinggi limpasan di atas mercu.</li>
<li>Kurva tampungan dan hubungan debit keluar.</li>
<li>Penelusuran debit masuk dan keluar per selang waktu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Qw adalah debit pelimpah dalam m³/s, L panjang mercu dalam m, h tinggi energi di atas mercu dalam m, dan S tampungan kolam dalam m³.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk estimasi mercu, gunakan Qw = C × L × h<sup>3/2</sup>; telusuri kolam dengan ΔS ÷ Δt = (I₁ + I₂) ÷ 2 − (O₁ + O₂) ÷ 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan C = 1,7, L = 2 m, dan h = 0,30 m, Qw = 1,7 × 2 × 0,30<sup>3/2</sup> ≈ 0,559 m³/s; latihan: hitung Qw untuk h = 0,25 m.</p>
<h4>Batas Cakupan</h4>
<p>Koefisien pelimpah harus dikalibrasi terhadap bentuk dan kondisi aliran, sementara penelusuran memerlukan kurva tampungan; tidak mencakup Buku 16 atau pemodelan SWMM/ICM Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Debit tereduksi diteruskan ke pemeriksaan Subbab E; Sumber: Mays (Ed.) (2001), Stormwater Collection Systems Design Handbook, ISBN 978-0-07-135471-4, Bab 6.</p>
</details>

<details>
<summary><h3>E. Verifikasi kapasitas saluran eksisting terhadap hidrograf banjir rencana</h3></summary>
<p><strong>Brief:</strong> Membandingkan aliran hidrograf rencana dengan kapasitas dan kondisi hidraulik saluran yang tersedia.</p>
<h4>Tujuan</h4>
<p>Menilai apakah saluran eksisting mampu melewatkan hidrograf rencana tanpa melampaui batas muka air atau menimbulkan limpasan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Survei dimensi, kemiringan, dan kekasaran aktual.</li>
<li>Perbandingan kapasitas dengan debit puncak hidrograf.</li>
<li>Identifikasi titik kontrol dan potensi limpasan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Qp adalah debit puncak hidrograf dalam m³/s, Qk kapasitas saluran dalam m³/s, dan rasio pemanfaatan r = Qp ÷ Qk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Qk dengan Manning pada geometri terukur, lalu bandingkan terhadap hidrograf per waktu; r ≤ 1 menunjukkan kapasitas nominal memadai, tetapi muka air tetap harus diperiksa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika Qp = 1,20 m³/s dan Qk = 1,50 m³/s, r = 0,80 sehingga kapasitas nominal mencukupi; latihan: tentukan r untuk Qp = 1,65 m³/s.</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan bergantung pada survei, sedimentasi, hambatan, dan kondisi hilir; evaluasi ini tidak membahas drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Verifikasi menggunakan debit hasil Bab sebelumnya dan prinsip hidrograf; Sumber: BSN (2016), SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana, Pasal 4–7.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Perencanaan Gorong-Gorong (Culvert) dengan Debit Rasional dan HSS</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan debit rencana Metode Rasional atau hidrograf satuan sintetis (HSS) dengan pemeriksaan kapasitas dan muka air gorong-gorong. Penerapan harus mengikuti kriteria desain serta ketentuan teknis PUPR dan Bina Marga yang berlaku pada lokasi pekerjaan.</p>

<details>
<summary><h3>A. Klasifikasi hidraulika gorong-gorong kotak (box) dan pipa di bawah jalan</h3></summary>

<p><strong>Brief:</strong> Klasifikasi aliran menjadi dasar pemilihan pemeriksaan kapasitas dan kondisi pengendali.</p>

<h4>Tujuan</h4>
<p>Mengidentifikasi tipe penampang dan kondisi aliran untuk menetapkan metode pemeriksaan kapasitas gorong-gorong.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Penampang kotak, pipa, tunggal, atau jamak.</li>
<li>Aliran penuh, sebagian penuh, atau bertekanan.</li>
<li>Kontrol inlet atau outlet ditentukan terpisah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Gorong-gorong ialah saluran tertutup yang meneruskan aliran melintasi timbunan jalan; D adalah diameter pipa (m), B dan H adalah lebar dan tinggi kotak (m).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Luas kotak penuh A = B × H, sedangkan luas pipa penuh A = πD² ÷ 4; tentukan geometri, kemiringan, panjang, lalu uji kontrol inlet dan outlet.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kotak 1,20 m × 0,90 m memiliki A = 1,08 m²; pipa D = 0,90 m memiliki A = π × 0,90² ÷ 4 = 0,636 m². Latihan: hitung luas kotak 1,50 m × 1,00 m.</p>

<h4>Batas Cakupan</h4>
<p>Rumus luas menganggap dimensi bersih seragam dan tidak menghitung kehilangan lokal; cakupan tidak meliputi drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Geometri ini menjadi masukan Subbab B dan C; Sumber: Suripin (2004), <strong>Sistem Drainase Perkotaan yang Berkelanjutan</strong>, ISBN 979-731-137-6, Bab 8.</p>

</details>

<details>
<summary><h3>B. Mekanisme inlet control pada aliran tak tenggelam dan tenggelam</h3></summary>

<p><strong>Brief:</strong> Kontrol inlet terjadi ketika kapasitas masuk, bukan kapasitas badan gorong-gorong, membatasi debit.</p>

<h4>Tujuan</h4>
<p>Menentukan hubungan debit dan tinggi muka air hulu ketika inlet mengendalikan aliran.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Inlet tak tenggelam dapat berperilaku seperti ambang.</li>
<li>Inlet tenggelam dapat berperilaku seperti lubang.</li>
<li>Koefisien bergantung bentuk, tepi, dan pendekatan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>H adalah tinggi energi di atas ambang inlet (m), A adalah luas bukaan (m²), g = 9,81 m/s², sedangkan Cw dan Cd ialah koefisien empiris tanpa satuan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan ambang, Q = Cw × B × H<sup>1,5</sup>; untuk bukaan tenggelam, Q = Cd × A × √(2gΔh), dengan Δh beda tinggi energi kedua sisi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan Cw = 1,70, B = 1,20 m, dan H = 0,50 m, Q = 1,70 × 1,20 × 0,50<sup>1,5</sup> = 0,721 m³/s. Latihan: hitung Q bila H naik menjadi 0,60 m.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan pendekatan memerlukan koefisien sesuai geometri dan kondisi aliran; cakupan tidak meliputi drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Hasil kontrol inlet dibandingkan dengan kontrol outlet pada Subbab C; Sumber: Mays, L. W. (Ed.) (2001), <strong>Stormwater Collection Systems Design Handbook</strong>, ISBN 978-0-07-135471-4, Bab 6.</p>

</details>

<details>
<summary><h3>C. Mekanisme outlet control: kehilangan masuk, gesekan Manning, dan keluar</h3></summary>

<p><strong>Brief:</strong> Kontrol outlet memperhitungkan kebutuhan energi dari hulu hingga hilir, termasuk rugi-rugi sepanjang gorong-gorong.</p>

<h4>Tujuan</h4>
<p>Menghitung kebutuhan tinggi energi hulu akibat kehilangan masuk, gesekan, dan kehilangan keluar.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kehilangan masuk bergantung bentuk dan penyempitan.</li>
<li>Gesekan dihitung dengan persamaan Manning.</li>
<li>Kehilangan keluar dipengaruhi perubahan kecepatan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>n adalah koefisien Manning, L panjang gorong-gorong (m), R jari-jari hidraulik (m), V kecepatan (m/s), dan K koefisien kehilangan lokal tanpa satuan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>V = (1 ÷ n) × R<sup>2/3</sup> × S<sup>1/2</sup> dan kehilangan energi total hL = (Ke + Kx) × V² ÷ (2g) + Sf × L; jumlahkan hL dengan energi hilir.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk V = 2,00 m/s, Ke = 0,50, Kx = 1,00, Sf = 0,002, dan L = 20 m, hL = 1,50 × 4 ÷ 19,62 + 0,002 × 20 = 0,346 m. Latihan: hitung hL bila L = 30 m.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan menganggap aliran tunak seragam pada badan saluran dan koefisien terpilih mewakili struktur; cakupan tidak meliputi drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Kebutuhan energi outlet menentukan HW pada Subbab D; Sumber: Chow, V. T., Maidment, D. R., dan Mays, L. W. (1988), <strong>Applied Hydrology</strong>, ISBN 0-07-010810-2, Bab 14.</p>

</details>

<details>
<summary><h3>D. Perhitungan tinggi muka air hulu (HW) dan rasio HW/D izin Bina Marga</h3></summary>

<p><strong>Brief:</strong> Tinggi muka air hulu diperiksa terhadap elevasi jalan, muka air rencana, serta kriteria proyek untuk rasio HW/D.</p>

<h4>Tujuan</h4>
<p>Menghitung HW pada debit rencana dan memeriksa rasio HW/D terhadap batas yang disetujui.</p>

<h4>Poin bahasan</h4>
<ul>
<li>HW diukur dari invert inlet atau datum desain.</li>
<li>Rasio HW/D berlaku untuk pipa berdiameter D.</li>
<li>Batas izin harus dirujuk pada dokumen proyek.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>HW adalah tinggi muka air hulu di atas invert inlet (m), D diameter pipa (m), dan HW/D rasio tanpa satuan; kotak memerlukan rasio terhadap tinggi H atau kriteria elevasi tersendiri.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk kontrol outlet, HW diperoleh dari elevasi energi hilir, kehilangan energi, dan suku kecepatan; hitung HW/D, lalu bandingkan dengan batas desain Bina Marga yang ditetapkan untuk proyek.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika HW = 1,20 m dan D = 1,00 m, HW/D = 1,20; bila batas dokumen proyek 1,50, hasil memenuhi dengan selisih 0,30. Latihan: tentukan rasio untuk HW = 1,35 m dan D = 0,90 m.</p>

<h4>Batas Cakupan</h4>
<p>Tidak ada satu nilai HW/D yang berlaku universal tanpa klasifikasi jalan dan ketentuan proyek; cakupan tidak meliputi drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>HW yang memenuhi tetap perlu diuji terhadap TW pada Subbab E; Sumber: Departemen Pekerjaan Umum / Ditjen Bina Marga (2006), <strong>Pedoman Perencanaan Sistem Drainase Jalan (Pd T-02-2006-B)</strong>, serta Kementerian PUPR (2014), <strong>Permen PU No. 12/PRT/M/2014</strong>, Lampiran I dan II.</p>

</details>

<details>
<summary><h3>E. Pengaruh muka air hilir (TW) dan efek genangan hulu akibat hidrograf HSS</h3></summary>

<p><strong>Brief:</strong> Muka air hilir dapat menenggelamkan outlet, sedangkan variasi debit HSS menghasilkan perubahan genangan hulu terhadap waktu.</p>

<h4>Tujuan</h4>
<p>Menilai pengaruh TW terhadap kapasitas dan memperkirakan perubahan tampungan hulu selama hidrograf banjir.</p>

<h4>Poin bahasan</h4>
<ul>
<li>TW tinggi mengurangi beda energi efektif.</li>
<li>HSS memasok debit berubah terhadap waktu.</li>
<li>Routing tampungan menghasilkan kurva elevasi-genangan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>TW ialah tinggi muka air hilir (m), Q(t) debit sesaat (m³/s), S tampungan hulu (m³), dan A<sub>s</sub> luas genangan efektif (m²).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kontinuitas ΔS = (I − O) × Δt dan pendekatan Δh = ΔS ÷ A<sub>s</sub>; uji kapasitas untuk setiap ordinat HSS dengan kondisi TW yang bersesuaian.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika inflow 1,20 m³/s, outflow 0,80 m³/s selama 600 s, dan A<sub>s</sub> = 2.000 m², Δh = (0,40 × 600) ÷ 2.000 = 0,12 m. Latihan: hitung Δh bila outflow 0,90 m³/s.</p>

<h4>Batas Cakupan</h4>
<p>Pendekatan luas genangan konstan mengabaikan perubahan bentuk tampungan dan dinamika aliran kompleks; cakupan tidak meliputi drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Ordinat debit HSS berasal dari analisis hidrologi Bab 8–13 (khususnya Bab 12 untuk HSS ITB); Sumber: Natakusumah, D. K. dkk. (2011), <strong>Prosedur Umum Perhitungan HSS ITB-1 dan ITB-2</strong>, Jurnal Teknik Sipil ITB, 18(3).</p>

</details>

<details>
<summary><h3>F. Pemeriksaan kecepatan keluar dan proteksi gerusan hilir (apron dan rip-rap)</h3></summary>

<p><strong>Brief:</strong> Pemeriksaan outlet memastikan kecepatan aliran tidak memicu gerusan yang membahayakan dasar dan tebing hilir.</p>

<h4>Tujuan</h4>
<p>Menghitung kecepatan keluar dan menetapkan kebutuhan perlindungan berdasarkan kondisi material serta geometri hilir.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Kecepatan keluar dihitung dari debit dan luas basah.</li>
<li>Apron mengurangi energi pada zona transisi outlet.</li>
<li>Rip-rap harus stabil terhadap tegangan aliran.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>V<sub>o</sub> adalah kecepatan keluar (m/s), Q debit (m³/s), A<sub>o</sub> luas aliran keluar (m²), dan τ<sub>o</sub> tegangan geser dasar (Pa).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung V<sub>o</sub> = Q ÷ A<sub>o</sub> dan perkiraan τ<sub>o</sub> = ρ × g × R × S; bandingkan dengan ketahanan material, lalu rancang apron atau rip-rap beserta filter dan panjang perlindungannya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk Q = 1,50 m³/s dan A<sub>o</sub> = 0,75 m², V<sub>o</sub> = 2,00 m/s; bila τ<sub>o</sub> = 35 Pa dan ketahanan dasar 20 Pa, perlindungan diperlukan. Latihan: hitung V<sub>o</sub> untuk Q = 1,80 m³/s dengan luas sama.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan tegangan rata-rata tidak menggantikan desain ukuran batu dan pemeriksaan stabilitas lokal; cakupan tidak meliputi drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Kecepatan dan rugi energi melengkapi pemeriksaan outlet Subbab C; Sumber: Butler, D., Digman, C. J., Makropoulos, C., dan Davies, J. W. (2018), <strong>Urban Drainage</strong>, ISBN 978-1-4987-5058-5, Bab 7.</p>

</details>
</details>

<details>
<summary><h2>Bab 17: Kalibrasi, Uji Sensitivitas, dan Pengendalian Kesalahan Perhitungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pemeriksaan parameter, volume, satuan, dan konsistensi asumsi dalam metode Rasional hingga hidrograf satuan. Prosedur audit mengacu pada SNI 2415:2016 dan mendukung penyusunan analisis hidrologi drainase di Indonesia.</p>

<details>
<summary><h3>A. Uji Kepekaan Parameter C, tc, CN, alfa Nakayasu, serta Ct/Cp Snyder</h3></summary>
<p><strong>Brief:</strong> Subbab ini mengkuantifikasi perubahan debit puncak akibat variasi parameter hidrologi kunci untuk menetapkan prioritas kalibrasi.</p>
<h4>Tujuan</h4>
<p>Mengukur perubahan debit puncak akibat variasi parameter dan mengenali parameter dominan sebelum hasil dipakai dalam desain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ubah satu parameter setiap pengujian.</li>
<li>Bandingkan debit puncak dan waktu puncak.</li>
<li>Catat rentang serta sumber parameter.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>C ialah koefisien limpasan tanpa satuan; tc ialah waktu konsentrasi dalam jam; CN ialah bilangan kurva tanpa satuan; α ialah parameter bentuk Nakayasu; Ct dan Cp ialah koefisien Snyder.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sensitivitas relatif Sx = (ΔQ/Q) ÷ (Δx/x); pada metode Rasional Q = 0,278 C i A untuk i dalam mm/jam dan A dalam km². Variasikan C, tc, CN, α, Ct, atau Cp dalam rentang terjustifikasi, lalu hitung ulang keluaran dengan parameter lain tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk i = 40 mm/jam, A = 1 km², dan C = 0,50, Q = 5,56 m³/detik; kenaikan C menjadi 0,55 memberi Q = 6,116 m³/detik atau naik 10%. Latihan: hitung perubahan Q jika tc naik 15% dan intensitas rancangan turun 8%.</p>
<h4>Batas Cakupan</h4>
<p>Uji ini berlaku pada rentang parameter yang masuk akal dan tidak menggantikan kalibrasi terhadap data observasi; bahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Hasilnya menjadi dasar pemilihan parameter pada Bab hidrograf satuan; Sumber: Triatmodjo, B. (2008), Hidrologi Terapan, ISBN 979-8451-40-7, Bab 6.</p>
</details>

<details>
<summary><h3>B. Validasi Konservasi Volume Massa Hidrograf Satuan</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa kesetaraan volume integral kurva hidrograf satuan terhadap 1 mm kedalaman hujan efektif pada luas DAS A.</p>
<h4>Tujuan</h4>
<p>Memastikan volume hidrograf satuan sama dengan limpasan efektif 1 mm pada seluruh luas daerah aliran yang dimodelkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integrasikan ordinat dengan aturan trapesium.</li>
<li>Samakan luas hidrograf dengan volume target.</li>
<li>Periksa interval waktu dan satuan ordinat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hidrograf satuan adalah respons debit terhadap hujan efektif 1 mm berdurasi tertentu; A ialah luas daerah aliran dalam m² dan Δt ialah interval waktu dalam detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Volume target V = 0,001A m³; volume ordinat Vh = Σ[(Qj + Qj+1) ÷ 2]Δt. Hitung Vh, bandingkan dengan V, lalu telusuri interval, ordinat, dan pembulatan bila selisih melampaui toleransi proyek.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk A = 2 km², V = 2.000 m³; ordinat 0; 0,138889; 0,277778; 0,138889; 0 m³/detik pada interval 1 jam menghasilkan Vh = 2.000 m³. Latihan: uji volume hidrograf pada A = 1,5 km² dengan Δt = 30 menit.</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan berlaku untuk hujan efektif 1 mm seragam pada daerah aliran dan ordinat lengkap; bahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan ini melengkapi transformasi hujan efektif menjadi limpasan; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), Applied Hydrology, ISBN 0-07-010810-2, Ch. 7.</p>
</details>

<details>
<summary><h3>C. Kesalahan Konversi Satuan</h3></summary>
<p><strong>Brief:</strong> Subbab ini menelusuri kesalahan konversi luas, intensitas, dan waktu yang sering memicu galat orde besar pada debit rencana.</p>
<h4>Tujuan</h4>
<p>Mencegah selisih debit akibat pencampuran satuan luas, intensitas hujan, dan waktu dalam perhitungan hidrologi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konversi 1 ha = 10.000 m².</li>
<li>Konversi 1 km² = 100 ha.</li>
<li>Gunakan satuan konsisten pada setiap rumus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Intensitas i dinyatakan dalam mm/jam, luas A dalam m², dan debit Q dalam m³/detik; satu jam sama dengan 3.600 detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Debit limpasan seragam Q = C(i ÷ 1.000)A ÷ 3.600; bentuk praktisnya Q = 0,00278 C i A untuk A dalam ha. Tuliskan konversi antara sebelum memasukkan angka dan verifikasi dimensi hasil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan C = 0,8, i = 12 mm/jam, dan A = 2 ha, Q = 0,8 × 0,012 × 20.000 ÷ 3.600 = 0,05333 m³/detik. Latihan: hitung Q untuk C = 0,6, i = 25 mm/jam, dan A = 0,5 km².</p>
<h4>Batas Cakupan</h4>
<p>Rumus mengasumsikan intensitas dan koefisien limpasan seragam; faktor konversinya tidak menggantikan pemeriksaan aliran tidak seragam dan tidak membahas Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Konversi yang benar diperlukan dalam metode Rasional dan hidrograf; Sumber: Suripin (2004), Sistem Drainase Perkotaan yang Berkelanjutan, ISBN 979-731-137-6, Bab 7.</p>
</details>

<details>
<summary><h3>D. Ketidakkonsistenan Kala Ulang dan Durasi Hujan Efektif terhadap Durasi Satuan Tr</h3></summary>
<p><strong>Brief:</strong> Subbab ini memastikan keselarasan kala ulang T dan kesamaan durasi blok hujan efektif terhadap durasi satuan Tr hidrograf.</p>
<h4>Tujuan</h4>
<p>Menemukan ketidakcocokan kala ulang, durasi hujan efektif, dan durasi satuan sebelum hidrograf banjir rancangan dihitung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Samakan kala ulang seluruh komponen analisis.</li>
<li>Catat durasi hujan efektif dan Tr.</li>
<li>Jangan mencampur ordinat satuan berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kala ulang T ialah interval probabilistik tahunan dalam tahun; durasi hujan efektif te dan durasi satuan Tr dinyatakan dalam jam atau detik secara konsisten.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Debit rancangan memakai hujan untuk T yang ditetapkan dan hidrograf satuan berdurasi Tr yang sesuai dengan transformasi hujan efektif. Periksa metadata hujan, pembagian blok durasi, satuan ordinat, serta kesesuaian Tr sebelum melakukan konvolusi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hujan efektif 30 mm berdurasi 2 jam dibagi menjadi dua blok 1 jam masing-masing 15 mm untuk T = 25 tahun; dengan ordinat hidrograf satuan Tr = 1 jam sebesar [0; 0,5; 0,25; 0] m³/s/mm, konvolusi menghasilkan debit [0; 7,5; 11,25; 3,75; 0] m³/s dengan puncak 11,25 m³/s. Latihan: identifikasi masalah saat hujan T = 50 tahun dipasangkan dengan hidrograf Tr = 2 jam untuk blok 1 jam.</p>
<h4>Batas Cakupan</h4>
<p>Kesesuaian bergantung pada metode transformasi dan resolusi data hujan; pembahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Audit durasi mendukung penyusunan debit banjir rencana; Sumber: BSN (2016), SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana, Pasal 5 dan 6.</p>
</details>

<details>
<summary><h3>E. Daftar Periksa Audit Perhitungan Hidrologi Drainase sesuai SNI 2415:2016</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum daftar periksa sistematis untuk verifikasi akhir perhitungan debit rencana sesuai SNI 2415:2016.</p>
<h4>Tujuan</h4>
<p>Menyediakan pemeriksaan terdokumentasi atas data, metode, parameter, dan keluaran perhitungan banjir rencana sebelum laporan disahkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Verifikasi data hujan dan kala ulang.</li>
<li>Periksa luas, satuan, serta parameter model.</li>
<li>Dokumentasikan hasil uji volume hidrograf.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit hidrologi ialah penelusuran ulang masukan, asumsi, rumus, satuan, dan keluaran; T dinyatakan dalam tahun, A dalam km² atau ha, dan Q dalam m³/detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa sumber serta kelengkapan data, kesesuaian metode dengan kondisi daerah aliran, konsistensi satuan, dan konservasi volume; cocokkan dokumentasi dengan ketentuan SNI 2415:2016 Pasal 4–7. Catat nilai masukan, rumus, hasil antara, pemeriksa, dan koreksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Audit menemukan A = 250 ha ditulis sebagai 250 km²; koreksi menjadi 2,5 km² sehingga Q = 0,278 × 0,6 × 30 × 2,5 = 12,51 m³/detik. Latihan: susun tiga pemeriksaan untuk hidrograf satuan dengan volume terhitung berbeda dari target.</p>
<h4>Batas Cakupan</h4>
<p>Daftar ini merangkum pemeriksaan hitungan dan ketertelusuran, bukan pengganti seluruh ketentuan standar; bahasan tidak mencakup Buku 16 drainase umum atau Buku 18 pemodelan dinamis SWMM/ICM.</p>
<h4>Keterkaitan</h4>
<p>Daftar periksa menutup rangkaian kendali mutu bab ini; Sumber: BSN (2016), SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana, Pasal 4, 5, 6, dan 7.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu Perencanaan Sistem Saluran hingga Gorong-Gorong di Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan delineasi DAS, Metode Rasional, hidrograf satuan sintetis (HSS) terkalibrasi HSPW, penelusuran detensi, dan desain gorong-gorong. Contoh disusun sebagai kajian teknis yang perlu diverifikasi terhadap standar dan data lokasi yang berlaku.</p>

<details>
<summary><h3>A. Penetapan batas DAS perkotaan dan pembagian sub-DAS hulu-tengah-hilir</h3></summary>

<p><strong>Brief:</strong> Delineasi berbasis medan dan jaringan drainase menentukan luas tangkapan serta keterhubungan aliran menuju saluran utama.</p>

<h4>Tujuan</h4>
<p>Menetapkan batas DAS dan membagi wilayah menjadi sub-DAS hulu, tengah, dan hilir dengan luas terukur serta titik keluaran teridentifikasi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan elevasi, kontur, dan survei saluran.</li>
<li>Telusuri arah aliran hingga titik keluaran.</li>
<li>Catat luas, kemiringan, dan perubahan tata guna.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>DAS ialah wilayah yang mengalirkan limpasan ke satu keluaran, sedangkan luas tangkapan A dinyatakan dalam km² dan panjang aliran L dalam km.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jumlah luas sub-DAS harus memenuhi ΣAᵢ = A<sub>DAS</sub>; batas ditarik mengikuti punggung medan, lalu dikoreksi terhadap saluran buatan dan struktur pengalih aliran.</p>

<h4>Contoh &amp; latihan</h4>
<p>DAS 1,20 km² dibagi menjadi hulu 0,42 km², tengah 0,46 km², dan hilir 0,32 km²; jumlahnya 0,42 + 0,46 + 0,32 = 1,20 km². Latihan: bagi DAS 0,90 km² menjadi tiga sub-DAS dengan proporsi 40%, 35%, dan 25%.</p>

<h4>Batas Cakupan</h4>
<p>Delineasi mengasumsikan data elevasi dan jaringan saluran memadai serta tidak membahas drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Hasil delineasi menjadi masukan Subbab B; Sumber: Triatmodjo, B. (2008), <strong>Hidrologi Terapan</strong>, ISBN 979-8451-40-7, Bab 2.</p>

</details>

<details>
<summary><h3>B. Perhitungan debit rencana sub-DAS mikro dengan Metode Rasional untuk tersier</h3></summary>

<p><strong>Brief:</strong> Metode Rasional digunakan untuk memperkirakan debit puncak limpasan pada daerah tangkapan kecil yang relatif seragam.</p>

<h4>Tujuan</h4>
<p>Menghitung debit puncak sub-DAS tersier berdasarkan luas, koefisien limpasan, dan intensitas hujan berdurasi sesuai waktu konsentrasi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pilih koefisien limpasan menurut tutupan lahan.</li>
<li>Samakan durasi hujan dengan waktu konsentrasi.</li>
<li>Periksa satuan intensitas dan luas tangkapan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Q adalah debit puncak dalam m³/s, C koefisien limpasan tanpa satuan, i intensitas hujan dalam mm/jam, dan A luas dalam ha.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Q = 0,00278 × C × i × A; tentukan waktu konsentrasi, ambil intensitas dari kurva intensitas-durasi-frekuensi setempat, lalu hitung debit rencana.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk C = 0,70, i = 120 mm/jam, dan A = 2,50 ha, Q = 0,00278 × 0,70 × 120 × 2,50 = 0,5838 m³/s. Latihan: hitung Q bila C = 0,55, i = 95 mm/jam, dan A = 1,80 ha.</p>

<h4>Batas Cakupan</h4>
<p>Metode ini menganggap hujan seragam dan menghasilkan debit puncak, bukan hidrograf, serta tidak membahas drainase umum Buku 16 atau SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Debit tersier dapat menjadi masukan jaringan pada Subbab C; Sumber: BSN (2016), <strong>SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana</strong>, Pasal 4–6.</p>

</details>

<details>
<summary><h3>C. Penyusunan hidrograf banjir saluran primer dengan HSS terkalibrasi HSPW</h3></summary>

<p><strong>Brief:</strong> HSS mengubah hujan efektif menjadi hidrograf limpasan untuk menilai bentuk dan waktu puncak banjir pada saluran primer.</p>

<h4>Tujuan</h4>
<p>Menyusun hidrograf banjir primer dengan parameter HSS yang dikalibrasi terhadap data debit terukur atau kejadian banjir terdokumentasi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pisahkan hujan efektif dari kehilangan hujan.</li>
<li>Kalibrasi waktu puncak dan volume hidrograf.</li>
<li>Gabungkan kontribusi sub-DAS menurut waktu rambat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>HSS adalah respons debit terhadap satu satuan hujan efektif, sedangkan Δt ialah interval waktu dalam jam dan Q(t) debit dalam m³/s.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Konvolusi diskret dihitung dengan Q<sub>n</sub> = ΣP<sub>e,j</sub>U<sub>n−j+1</sub>, dengan P<sub>e</sub> hujan efektif dan U ordinat HSS; kalibrasi parameter terhadap hidrograf observasi sebelum penerapan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk volume limpasan 18.000 m³ dan hidrograf segitiga dengan durasi dasar 2 jam, debit puncak = 2 × 18.000 ÷ (2 × 3.600) = 5,00 m³/s. Latihan: hitung debit puncak bila volume 24.000 m³ dan durasi dasar 3 jam.</p>

<h4>Batas Cakupan</h4>
<p>Hasil bergantung pada mutu kalibrasi, hujan efektif, dan interval data; pembahasan tidak mencakup drainase umum Buku 16 atau pemodelan dinamis SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Hidrograf hasilnya menjadi masukan penelusuran Subbab D; Sumber: Natakusumah, D. K. dkk. (2011), <strong>Prosedur Umum Perhitungan HSS ITB-1 dan ITB-2</strong>, Jurnal Teknik Sipil ITB, 18(3).</p>

</details>

<details>
<summary><h3>D. Penelusuran aliran melalui kolam detensi dan perencanaan box culvert arteri</h3></summary>

<p><strong>Brief:</strong> Penelusuran kolam mengevaluasi reduksi puncak, sedangkan box culvert diperiksa terhadap kapasitas hidraulis dan kondisi aliran.</p>

<h4>Tujuan</h4>
<p>Menentukan debit keluar kolam detensi dan ukuran awal box culvert arteri berdasarkan hidrograf masuk serta elevasi muka air rencana.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Susun kurva tampungan dan debit keluar.</li>
<li>Telusuri perubahan tampungan pada interval waktu.</li>
<li>Periksa kontrol masuk, keluar, dan muka air hilir.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>S adalah tampungan dalam m³, I dan O masing-masing debit masuk dan keluar dalam m³/s, sedangkan Q<sub>bc</sub> ialah kapasitas box culvert.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Persamaan kontinuitas berbentuk ΔS = (I<sub>1</sub> + I<sub>2</sub> − O<sub>1</sub> − O<sub>2</sub>) × Δt ÷ 2; telusuri bertahap, lalu verifikasi box culvert dengan kondisi inlet atau outlet yang mengendalikan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk I<sub>1</sub> = 4, I<sub>2</sub> = 6, O<sub>1</sub> = 2, O<sub>2</sub> = 3 m³/s selama 600 s, ΔS = (4 + 6 − 2 − 3) × 600 ÷ 2 = 1.500 m³. Latihan: hitung perubahan tampungan jika debit-debit tersebut berturut-turut 5, 7, 2, dan 4 m³/s selama 300 s.</p>

<h4>Batas Cakupan</h4>
<p>Penelusuran memerlukan hubungan tampungan-debit dan kondisi batas yang sahih, tanpa membahas drainase umum Buku 16 atau SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Debit keluar dan elevasi kendali diteruskan ke verifikasi Subbab E; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <strong>Applied Hydrology</strong>, ISBN 0-07-010810-2, Ch. 14.</p>

</details>

<details>
<summary><h3>E. Rekapitulasi teknis dan verifikasi kepatuhan kriteria desain Kementerian PUPR</h3></summary>

<p><strong>Brief:</strong> Rekapitulasi menyatukan asumsi, debit, dimensi, dan pemeriksaan kepatuhan terhadap ketentuan teknis yang berlaku.</p>

<h4>Tujuan</h4>
<p>Menghasilkan ringkasan parameter desain yang dapat ditelusuri serta daftar pemeriksaan terhadap standar, persetujuan, dan kriteria PUPR terkini.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Rekap luas, kala ulang, dan debit rencana.</li>
<li>Bandingkan kapasitas saluran dengan debit desain.</li>
<li>Catat elevasi, jagaan, dan kondisi hilir.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Q<sub>r</sub> adalah debit rencana dalam m³/s, Q<sub>k</sub> kapasitas komponen dalam m³/s, dan rasio pemanfaatan r = Q<sub>r</sub> ÷ Q<sub>k</sub>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung r = Q<sub>r</sub> ÷ Q<sub>k</sub> dan verifikasi r &le; 1 untuk kapasitas hidraulis; cocokkan kala ulang, jagaan, dan ketentuan teknis dengan dokumen PUPR serta persetujuan instansi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika Q<sub>r</sub> = 4,8 m³/s dan Q<sub>k</sub> = 6,0 m³/s, r = 4,8 ÷ 6,0 = 0,80 sehingga kapasitas hidraulis mencukupi menurut pemeriksaan rasio tersebut. Latihan: evaluasi r untuk Q<sub>r</sub> = 7,2 m³/s dan Q<sub>k</sub> = 6,5 m³/s.</p>

<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini bukan pengganti telaah regulasi, geoteknik, struktur, dan persetujuan setempat, serta tidak mengulas Buku 16 atau SWMM/ICM Buku 18.</p>

<h4>Keterkaitan</h4>
<p>Rekap menutup rangkaian Subbab A–D; Sumber: Suripin (2004), <strong>Sistem Drainase Perkotaan yang Berkelanjutan</strong>, ISBN 979-731-137-6, Bab 9.</p>

</details>
</details>
