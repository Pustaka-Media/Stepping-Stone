<h1>Lima Sumbu dan Turn-Mill: Pemesinan Lanjutan</h1>

<h2>Daftar Bab Buku 80</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas pemesinan multi-sumbu: kinematika 5-sumbu (trunnion, swivel-head, campuran), 3+2 posisional vs 5-sumbu simultan, RTCP/TCPM, turn-mill center, toolpath impeller/turbin, fixturing, pahat/holder khusus, post-processor dan digital twin, kalibrasi kinematika, justifikasi bisnis, serta aplikasi industri di Indonesia. G-code manual dibahas pada Buku 78 dan CAD/CAM dasar pada Buku 79.</p>

<details>
<summary><h2>Bab 1: Dasar Pemesinan Multi-Sumbu dan Kapan Diperlukan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas alasan teknis dan ekonomis pemilihan pemesinan multi-sumbu serta batas penerapannya tanpa mengajarkan pemrograman mesin atau strategi CAD/CAM secara terperinci.</p>
  <details>
  <summary><h3>A. Evolusi dari 3-sumbu menuju 4-sumbu, 3+2, dan 5-sumbu simultan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan gerak sumbu dan cara orientasi pahat atau benda kerja berubah di antara konfigurasi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan tiga operasi contoh sebagai 4-sumbu, 3+2, atau 5-sumbu simultan berdasarkan sumbu yang bergerak saat pemotongan.</p>
  <h4>Poin bahasan</h4><p>Pada pemesinan 3-sumbu, pahat bergerak pada X, Y, dan Z, sedangkan sumbu rotari pada konfigurasi 4-sumbu dapat memutar benda kerja untuk mengakses sisi lain. Pada 3+2, orientasi dua sumbu rotari ditetapkan sebelum pemotongan 3-sumbu; pada 5-sumbu simultan, gerak linear dan rotari dikoordinasikan selama pemotongan. (Smid, 2007, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>X, Y, Z adalah sumbu linear dalam mm; A, B, C adalah sumbu rotasi dalam derajat yang masing-masing berputar terhadap X, Y, Z; 3+2 berarti tiga sumbu linear memotong setelah dua sumbu rotari diposisikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pembagian sudut indeks: Δθ = 360°/n. Langkah 1: tentukan jumlah posisi n; langkah 2: bagi 360° dengan n untuk memperoleh jarak sudut ant posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Benda kerja perlu diindeks ke 4 posisi sama jarak: Δθ = 360°/4 = 90°. Jawaban: posisi berikutnya berjarak 90° dari posisi awal; latihan: tentukan jarak sudut untuk 6 posisi. (Jawaban: 60°)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan klasifikasi kinematika, bukan sintaks atau penyusunan program G-code manual yang menjadi cakupan Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar untuk membandingkan manfaat pencekaman pada Subbab B dan pilihan proses ekonomis pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 3+2 sebagai 5-sumbu simultan dapat menyebabkan pembaca salah menilai apakah orientasi pahat berubah selama pemotongan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan keuntungan satu kali pencekaman (single setup)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaruh jumlah pencekaman terhadap waktu, datum, dan risiko kesalahan posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung selisih waktu proses antara beberapa pencekaman dan satu pencekaman dari data waktu yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pengurangan pencekaman dapat mengurangi waktu bongkar-pasang dan akumulasi kesalahan penentuan datum antoperasi. Namun, satu pencekaman hanya menguntungkan jika waktu pemotongan tambahan, jangkauan pahat, dan kekakuan sistem tetap dapat diterima. (Groover, 2020, Ch. 23)</p>
  <h4>Definisi &amp; notasi</h4><p>T_s adalah waktu pencekaman dalam menit, T_m adalah waktu pemotongan dalam menit, dan T_total = T_s + T_m adalah waktu total proses dalam menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_total = nT_s + T_m untuk n pencekaman dengan satu waktu pemotongan gabungan. Langkah 1: hitung waktu pencekaman total; langkah 2: tambahkan waktu pemotongan dan bandingkan kedua rute.</p>
  <h4>Contoh &amp; latihan</h4><p>Rute tiga pencekaman memakai 15 menit tiap pencekaman dan 42 menit pemotongan: T_total = 3(15) + 42 = 87 menit. Rute satu pencekaman memakai 15 menit dan 55 menit pemotongan: T_total = 70 menit, lebih cepat 17 menit; latihan: bila rute satu pencekaman memerlukan 74 menit, berapa penghematannya? (Jawaban: 13 menit)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada perbandingan waktu dan datum, bukan perancangan fixture terperinci atau pemrograman lintasan CAD/CAM 2,5D/3D dalam Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan klasifikasi konfigurasi dari Subbab A dan menyiapkan dasar perbandingan biaya pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya waktu pemotongan tanpa memasukkan waktu pencekaman dapat membalik kesimpulan tentang rute yang lebih produktif.</p>
  </details>
  <details>
  <summary><h3>C. Kapan mesin 3-sumbu masih lebih ekonomis daripada 5-sumbu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan biaya per pekerjaan dengan memperhitungkan tarif mesin, waktu siklus, dan biaya persiapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih alternatif berbiaya lebih rendah dari data tarif, waktu, dan biaya persiapan untuk satu pekerjaan.</p>
  <h4>Poin bahasan</h4><p>Mesin 3-sumbu dapat lebih ekonomis untuk geometri yang mudah dijangkau dari arah tegak lurus dan memiliki jumlah pencekaman terbatas. Mesin 5-sumbu berpotensi mengurangi pencekaman, tetapi tarif, kebutuhan operator, dan waktu persiapannya harus dihitung dalam biaya total pekerjaan. (Groover, 2020, Ch. 23)</p>
  <h4>Definisi &amp; notasi</h4><p>C adalah biaya pekerjaan dalam rupiah, r adalah tarif mesin dalam rupiah per jam, t adalah waktu mesin dalam jam, dan C_p adalah biaya persiapan dalam rupiah.</p>
  <h4>Rumus &amp; prosedur</h4><p>C = rt + C_p. Langkah 1: ubah waktu proses ke jam dan kalikan dengan tarif mesin; langkah 2: tambahkan biaya persiapan untuk setiap alternatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Alternatif 3-sumbu: r = Rp600.000/jam, t = 1,2 jam, C_p = Rp100.000, sehingga C = Rp820.000. Alternatif 5-sumbu: r = Rp1.200.000/jam, t = 0,8 jam, C_p = Rp0, sehingga C = Rp960.000; 3-sumbu lebih murah Rp140.000; latihan: berapa biaya 5-sumbu jika waktu naik menjadi 1 jam dengan data lain tetap? (Jawaban: Rp1.200.000)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan biaya mesin untuk satu pekerjaan, bukan pemilihan mesin secara investasi jangka panjang atau pembuatan lintasan CAD/CAM 2,5D/3D yang dibahas di Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan dampak pencekaman pada Subbab B dan mengantar pemilihan mesin untuk geometri pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan mesin 5-sumbu selalu lebih ekonomis hanya dari pengurangan jumlah pencekaman, tanpa membandingkan tarif dan waktu siklus.</p>
  </details>
  <details>
  <summary><h3>D. Geometri khas yang menuntut multi-sumbu: impeller dan undercut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada akses pahat terhadap permukaan melengkung, saluran antardaun impeller, dan fitur undercut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi fitur yang membatasi akses pahat 3-sumbu dan menghitung pendekatan sederhana tinggi scallop.</p>
  <h4>Poin bahasan</h4><p>Saluran impeller yang sempit dan melengkung dapat memerlukan perubahan orientasi pahat agar pahat mencapai permukaan tanpa bertabrakan dengan daun atau hub. Undercut adalah fitur yang tidak dapat dijangkau pahat dari arah pendekatan biasa, sehingga kebutuhan orientasi dan panjang pahat perlu diperiksa terhadap geometri benda kerja. (Kalpakjian &amp; Schmid, 2023, Ch. 23)</p>
  <h4>Definisi &amp; notasi</h4><p>h adalah tinggi scallop dalam mm, f adalah jarak lintasan pahat dalam mm, dan R adalah radius kelengkungan lokal dalam mm; pendekatan h ≈ f²/(8R) berlaku untuk geometri lokal dengan f jauh lebih kecil daripada R.</p>
  <h4>Rumus &amp; prosedur</h4><p>h ≈ f²/(8R). Langkah 1: kuadratkan f; langkah 2: bagi hasilnya dengan 8R untuk memperoleh perkiraan tinggi scallop.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f = 2 mm dan R = 20 mm, h ≈ 2²/(8 × 20) = 4/160 = 0,025 mm. Jawaban: perkiraan tinggi scallop adalah 0,025 mm; latihan: hitung h untuk f = 1 mm dan R = 10 mm. (Jawaban: 0,0125 mm)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kebutuhan akses dan geometri, bukan strategi pembuatan lintasan CAD/CAM 2,5D/3D yang menjadi cakupan Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab D menerapkan kriteria biaya dari Subbab C pada geometri nyata dan menyiapkan konteks aplikasi pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memilih pahat hanya berdasarkan panjang jangkauan tanpa memeriksa tabrakan terhadap daun impeller dapat merusak benda kerja atau pahat.</p>
  </details>
  <details>
  <summary><h3>E. Peluang aplikasi di industri Indonesia: cetakan, dirgantara, medis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kecocokan proses multi-sumbu dengan fitur benda kerja pada tiga kelompok aplikasi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengaitkan contoh fitur pada cetakan, komponen dirgantara, dan komponen medis dengan kebutuhan akses multi-sumbu.</p>
  <h4>Poin bahasan</h4><p>Pada cetakan, permukaan kontur dan rongga miring dapat memerlukan orientasi pahat yang berbeda, sedangkan komponen dirgantara dapat memiliki permukaan melengkung dan fitur berdinding tipis yang perlu dijangkau dari berbagai arah. Pada komponen medis, geometri kecil atau melengkung dapat menuntut kendali akses pahat dan pemeriksaan ketelitian sesuai gambar teknik serta persyaratan mutu yang berlaku. (Kalpakjian &amp; Schmid, 2023, Ch. 23)</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah benda, Δt adalah penghematan waktu per benda dalam menit, dan T_simpan = NΔt/60 adalah waktu tersimpan dalam jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_simpan = NΔt/60. Langkah 1: kalikan jumlah benda dengan penghematan menit per benda; langkah 2: bagi hasilnya dengan 60 untuk mengubah menit menjadi jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 120 komponen dengan penghematan 6 menit per komponen, T_simpan = 120 × 6/60 = 12 jam. Jawaban: waktu mesin yang tersimpan adalah 12 jam; latihan: hitung waktu tersimpan untuk 80 komponen dengan penghematan 9 menit per komponen. (Jawaban: 12 jam)</p>
  <h4>Batas Cakupan</h4><p>Contoh aplikasi hanya mengidentifikasi kebutuhan proses, bukan menetapkan standar sertifikasi atau prosedur kendali mutu khusus setiap industri.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan geometri pada Subbab D dan menghubungkan pembahasan teknis dengan batas cakupan seri pada Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua komponen dari suatu industri memerlukan 5-sumbu tanpa menilai geometri, volume produksi, dan alternatif pencekaman.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 80 terhadap Buku 78 dan Buku 79</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas materi agar pembaca dapat membedakan pembahasan pemilihan proses dari pemrograman dan CAD/CAM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan sedikitnya tiga jenis pertanyaan teknis ke buku yang sesuai berdasarkan cakupan yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Buku 80 membahas prinsip pemilihan pemesinan multi-sumbu dan turn-mill, alasan proses dipilih, serta batas penerapannya. Buku 78 menjadi rujukan untuk pemrograman G-code manual, sedangkan Buku 79 menangani CAD/CAM 2,5D/3D; keduanya bukan pengganti pembahasan pemilihan proses dalam buku ini. (Smid, 2007, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 78 adalah rujukan G-code manual; Buku 79 adalah rujukan CAD/CAM 2,5D/3D; Buku 80 adalah buku pemesinan lanjutan lima sumbu dan turn-mill; 2,5D berarti pemesinan bertingkat dengan kedalaman Z terpisah dari kontur bidang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi cakupan: Q = 78 jika pertanyaan tentang sintaks G-code manual; Q = 79 jika tentang pemodelan atau lintasan CAD/CAM 2,5D/3D; Q = 80 jika tentang pemilihan dan prinsip proses multi-sumbu atau turn-mill. Langkah 1: kenali objek pertanyaan; langkah 2: cocokkan dengan kategori Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Klasifikasikan tiga pertanyaan: kode gerak pahat manual, lintasan kontur 3D CAM, dan alasan memakai 5-sumbu untuk impeller. Jawaban: masing-masing Buku 78, Buku 79, dan Buku 80; latihan: pertanyaan tentang pemilihan jumlah sumbu untuk undercut masuk buku mana? (Jawaban: Buku 80)</p>
  <h4>Batas Cakupan</h4><p>Buku 80 tidak mengulang manual G-code Buku 78 atau tutorial CAD/CAM 2,5D/3D Buku 79, kecuali sebatas konteks yang diperlukan untuk menjelaskan pilihan proses.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum batas yang berlaku bagi Subbab A sampai E dan mengarahkan pembaca ke rujukan sesuai jenis pertanyaannya.</p>
  <h4>Kesalahan umum</h4><p>Mencampur pembahasan pemilihan proses dengan instruksi sintaks G-code dapat membuat batas materi Buku 80 tidak jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kinematika Mesin 5-Sumbu dan Konfigurasi Sumbu Putar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan konfigurasi sumbu putar, batas gerak, dan letak pivot dengan orientasi pahat serta ruang kerja mesin 5-sumbu, tanpa membahas pemrograman lintasan secara rinci.</p>
  <details>
  <summary><h3>A. Konfigurasi trunnion (table-table: A/C atau B/C)</h3></summary>
  <p><strong>Catatan:</strong> Uraikan meja trunnion yang memutar benda kerja melalui sumbu kemiringan A atau B dan sumbu putar C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan tinggi titik benda kerja akibat kemiringan meja untuk sudut dan jarak yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada trunnion A/C, sumbu A memiringkan meja dan sumbu C memutarnya; pada B/C, fungsi kemiringan dijalankan sumbu B. Untuk titik berjarak r dari sumbu kemiringan, perubahan tinggi idealnya adalah r sin θ, dengan asumsi geometri tanpa offset tambahan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>A dan B adalah sudut kemiringan meja, C adalah sudut putar meja, semuanya dalam derajat atau radian; r adalah jarak titik dari sumbu kemiringan dalam milimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δz = r sin θ. Langkah 1: ubah sudut ke radian bila kalkulator memakai radian. Langkah 2: kalikan r dengan sin θ untuk memperoleh perubahan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik berjarak 100 mm dari sumbu A saat meja dimiringkan 30° mengalami Δz = 100 sin 30° = 50 mm. Latihan: hitung Δz untuk r = 80 mm dan θ = 45° (Jawaban: 56,6 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada geometri meja dan orientasi benda kerja, bukan sintaks gerak sumbu pada Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi Subbab B tentang swivel-head dan menggunakan konsep pusat putar yang dirinci pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap sumbu C sebagai sumbu kemiringan, padahal C berputar pada sumbu tegak meja.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi swivel-head (head-head) untuk benda kerja besar</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan konfigurasi ketika dua gerak rotasi berada pada kepala pahat sehingga benda kerja besar dapat tetap diam di meja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perpindahan ujung pahat akibat kemiringan kepala dari panjang offset yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Pada konfigurasi head-head, sumbu putar berada di kepala sehingga benda kerja besar atau berat tidak perlu dimiringkan. Panjang offset dari pivot kepala ke ujung pahat menyebabkan perpindahan ujung pahat ketika kepala berubah orientasi (Smid, 2007, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Pivot kepala adalah titik acuan rotasi kepala; L adalah jarak pivot ke ujung pahat dalam milimeter; θ adalah perubahan sudut kepala dalam derajat atau radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>d = 2L sin(θ/2). Langkah 1: tentukan L dan perubahan sudut θ antara dua orientasi. Langkah 2: hitung d untuk memperoleh besar perpindahan ujung pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kepala dengan L = 300 mm berubah orientasi 20°, sehingga d = 2(300) sin 10° = 104,2 mm. Latihan: hitung d untuk L = 250 mm dan θ = 12° (Jawaban: 52,3 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup pemilihan strategi lintasan CAM untuk benda kerja besar, yang termasuk ruang lingkup Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membandingkan trunnion pada Subbab A dan mengantar pembahasan konfigurasi gabungan pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengabaikan offset pivot-ke-pahat sehingga ruang bebas kepala terhadap benda kerja diperkirakan terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi campuran (head-table) untuk keseimbangan kaku</h3></summary>
  <p><strong>Catatan:</strong> Bahas pembagian gerak rotasi antara kepala dan meja untuk menyeimbangkan jangkauan pahat, kekakuan, serta massa yang bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan koordinat titik benda kerja setelah rotasi meja dan memeriksa pengaruh urutan transformasi.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi head-table membagi gerak rotasi antara kepala pahat dan meja benda kerja, sehingga karakter kekakuan dan massa bergerak bergantung pada desain mesin. Perhitungan posisi harus menerapkan transformasi tiap sumbu pada kerangka koordinatnya, bukan menjumlahkan sudut secara langsung (Groover, 2020, Ch. 24).</p>
  <h4>Definisi &amp; notasi</h4><p>Rz(γ) adalah matriks rotasi meja terhadap sumbu Z sebesar γ; Rx(α) adalah matriks rotasi terhadap sumbu X sebesar α; koordinat titik dinyatakan dalam milimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rz(γ) = [[cos γ, -sin γ, 0], [sin γ, cos γ, 0], [0, 0, 1]]; p&#x27; = Rz(γ)p. Langkah 1: nyatakan titik p pada kerangka meja. Langkah 2: kalikan matriks rotasi dalam urutan sumbu mesin untuk memperoleh p&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja berputar C = 90° dan titik awal p = (100, 0, 0) mm menghasilkan p&#x27; = Rz(90°)p = (0, 100, 0) mm. Latihan: hitung hasil untuk p = (50, 0, 0) mm dan C = 180° (Jawaban: (-50, 0, 0) mm).</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada transformasi posisi geometris ideal dan tidak menghitung defleksi struktur atau kompensasi lintasan pada Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggabungkan prinsip Subbab A dan B, lalu menjadi landasan untuk batas gerak pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menukar urutan rotasi tanpa mengubah kerangka koordinat, sehingga koordinat hasil tidak sesuai dengan konfigurasi mesin.</p>
  </details>
  <details>
  <summary><h3>D. Batas sudut kemiringan sumbu A/B dan rotasi kontinu C</h3></summary>
  <p><strong>Catatan:</strong> Terangkan batas mekanis dan batas pemrograman kemiringan A/B serta perbedaan gerak tersebut dari putaran kontinu sumbu C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kecepatan tangensial akibat putaran C dan membedakannya dari batas sudut kemiringan A/B.</p>
  <h4>Poin bahasan</h4><p>Batas sudut A/B ditentukan oleh konstruksi mesin, risiko tabrakan, dan batas kabel atau sambungan, sedangkan C dapat dirancang untuk berputar berulang secara kontinu. Kecepatan tangensial pada radius tertentu meningkat sebanding dengan kecepatan putar C dan radius lintasan (Kalpakjian &amp; Schmid, 2023, Ch. 37).</p>
  <h4>Definisi &amp; notasi</h4><p>A dan B adalah sudut kemiringan dalam derajat; C adalah sudut putar; n adalah kecepatan putar dalam putaran per menit; r adalah radius dalam meter; v adalah kecepatan tangensial dalam meter per detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>v = 2πrn/60. Langkah 1: ubah radius ke meter dan masukkan n dalam putaran per menit. Langkah 2: hitung v, lalu bandingkan sudut A/B dengan batas gerak mesin yang ditetapkan pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r = 0,20 m dan n = 10 putaran per menit, v = 2π(0,20)(10)/60 = 0,209 m/s. Latihan: hitung v untuk r = 0,15 m dan n = 20 putaran per menit (Jawaban: 0,314 m/s).</p>
  <h4>Batas Cakupan</h4><p>Nilai batas A/B harus diambil dari spesifikasi mesin terkait; subbab ini tidak menetapkan rentang sudut universal atau menguraikan kode gerak pada Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan geometri konfigurasi pada Subbab A sampai C dan mengantar pengaruh pivot terhadap ruang kerja pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap rotasi C kontinu berarti sumbu A/B juga dapat berputar tanpa batas sudut.</p>
  </details>
  <details>
  <summary><h3>E. Pusat putar mesin (pivot point) dan efeknya pada ruang kerja</h3></summary>
  <p><strong>Catatan:</strong> Uraikan hubungan lokasi pivot, offset pahat, perpindahan titik kerja, dan ruang bebas yang tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perpindahan geometris ujung pahat dari offset pivot dan perubahan sudut kepala.</p>
  <h4>Poin bahasan</h4><p>Pusat putar atau pivot point menjadi acuan transformasi rotasi kepala atau meja, dan lokasinya menentukan hubungan antara gerak sudut dengan posisi ujung pahat. Offset yang besar dari pivot memperbesar perpindahan ujung pahat untuk perubahan sudut yang sama, sehingga memengaruhi jangkauan dan ruang bebas (Smid, 2007, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah pusat putar; L adalah jarak pivot ke titik yang diamati dalam milimeter; θ adalah perubahan orientasi dalam derajat atau radian; d adalah perpindahan titik dalam milimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>d = 2L sin(θ/2). Langkah 1: ukur offset L dari pivot ke titik kerja. Langkah 2: masukkan perubahan orientasi θ untuk menghitung perpindahan d dan periksa ruang bebas yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan L = 250 mm dan perubahan orientasi θ = 10°, perpindahan d = 2(250) sin 5° = 43,6 mm. Latihan: hitung d untuk L = 200 mm dan θ = 8° (Jawaban: 27,9 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada perpindahan geometris ideal akibat pivot dan tidak mencakup perhitungan tabrakan otomatis dalam perangkat lunak Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 2 dengan menerapkan konfigurasi pada Subbab A sampai D untuk menilai dampaknya terhadap ruang kerja.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai jarak pivot ke permukaan benda kerja sebagai L padahal rumus memerlukan jarak pivot ke titik yang sedang ditransformasikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pemesinan Posisional 3+2 (Indexed 5-Axis)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemesinan 3+2 dengan dua sumbu putar yang diposisikan lalu dikunci selama pemotongan tiga sumbu, tanpa mengulas pemotongan simultan lima sumbu.</p>
  <details>
  <summary><h3>A. Prinsip mengunci dua sumbu putar sebelum potong 3-sumbu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada urutan memosisikan, mengunci, memverifikasi, lalu memotong dengan interpolasi tiga sumbu linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa orientasi sumbu putar dan menyatakan kondisi mesin yang harus terpenuhi sebelum siklus potong dimulai.</p>
  <h4>Poin bahasan</h4><p>Pada pemesinan 3+2, sumbu putar mencapai sudut indeks yang ditentukan lalu ditahan tetap, sedangkan gerak potong berlangsung melalui sumbu linear. Transformasi koordinat harus memperhitungkan rotasi benda kerja atau bidang kerja serta titik pivot mesin yang berlaku (Smid, 2007, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>A dan B adalah sudut sumbu putar dalam derajat (°); X, Y, Z adalah koordinat linear dalam milimeter (mm); R adalah matriks rotasi tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>p_m = R(A,B)p_b + t; langkah 1: tetapkan A dan B lalu hitung R; langkah 2: verifikasi posisi, penguncian, dan koordinat hasil transformasi sebelum memulai lintasan potong.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rotasi A = 30° terhadap sumbu X, titik benda kerja p_b = (0, 10, 0) mm menjadi p_m = (0, 8,66, 5,00) mm. Latihan: hitung koordinat titik (0, 20, 0) mm pada A = 30°; Jawaban: (0, 17,32, 10,00) mm.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pengindeksan dan penahanan sumbu, bukan penyetelan parameter servo atau pemrograman pascaprosesor dalam Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi landasan bagi subbab 3.B tentang kekakuan pahat dan subbab 3.C tentang bidang kerja miring.</p>
  <h4>Kesalahan umum</h4><p>Memulai pemotongan sebelum posisi sudut tercapai dan sumbu putar terkunci dapat menggeser orientasi benda kerja dari koordinat yang diprogram.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan pahat lebih pendek dan kaku pada 3+2</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemanfaatan orientasi benda kerja untuk mengurangi panjang julur pahat saat menjangkau permukaan miring atau sisi blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan perkiraan defleksi dua panjang julur pahat dengan diameter dan gaya potong yang sama.</p>
  <h4>Poin bahasan</h4><p>Untuk pendekatan balok kantilever, defleksi ujung pahat berbanding lurus dengan pangkat tiga panjang julur dan berbanding terbalik dengan kekakuan lentur. Pengindeksan benda kerja dapat membuka akses pemotongan dengan pahat lebih pendek, tetapi pemilihan panjang tetap harus mempertimbangkan jangkauan dan tabrakan (Kalpakjian &amp; Schmid, 2023, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>δ adalah defleksi ujung pahat dalam milimeter (mm); F adalah gaya dalam newton (N); L adalah panjang julur dalam milimeter (mm); E adalah modulus elastisitas dalam pascal (Pa); I adalah momen inersia luas dalam milimeter pangkat empat (mm⁴).</p>
  <h4>Rumus &amp; prosedur</h4><p>δ = FL³/(3EI); langkah 1: ukur atau tetapkan L untuk kedua konfigurasi; langkah 2: bandingkan δ dengan F, E, dan I tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika julur dipangkas dari 120 mm menjadi 80 mm, rasio defleksi idealnya (80/120)³ = 0,296, sehingga defleksi baru sekitar 29,6% dari semula. Latihan: berapa rasio jika julur berubah dari 100 mm menjadi 50 mm; Jawaban: 0,125 atau 12,5%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memakai model balok kantilever sebagai pendekatan dan tidak mencakup prediksi getaran, gaya potong terperinci, atau simulasi pahat dalam Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan penguncian orientasi dari subbab 3.A dan mendukung pemilihan bidang pada subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap defleksi turun secara linear terhadap panjang julur mengabaikan ketergantungan pangkat tiga pada model kantilever.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan bidang miring (tilted working plane: G68.2/PLANE SPATIAL)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penetapan orientasi bidang kerja dan transformasi koordinat yang sesuai dengan kontrol mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan koordinat titik pada rotasi bidang sederhana dan mengidentifikasi perlunya validasi sintaks kontrol.</p>
  <h4>Poin bahasan</h4><p>G68.2 dan PLANE SPATIAL merupakan fungsi bidang kerja miring yang sintaks serta konvensi sudutnya bergantung pada kontrol dan konfigurasi mesin. Program harus menyelaraskan transformasi bidang, titik nol, dan kompensasi panjang pahat dengan dokumentasi kontrol yang digunakan (Smid, 2007, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>G68.2 adalah kode fungsi bidang kerja miring pada kontrol tertentu; PLANE SPATIAL adalah fungsi orientasi bidang pada kontrol Heidenhain; θ adalah sudut dalam derajat (°); p adalah vektor koordinat dalam milimeter (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>p&#x27; = R_x(θ)p; langkah 1: pilih urutan dan sumbu rotasi sesuai kontrol; langkah 2: hitung koordinat baru lalu verifikasi dengan simulasi atau gerak udara aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Rotasi 30° terhadap X pada titik p = (0, 10, 0) mm menghasilkan p&#x27; = (0, 8,66, 5,00) mm. Latihan: hitung koordinat titik (0, 10, 0) mm untuk rotasi 90° terhadap X; Jawaban: (0, 0, 10) mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan prinsip transformasi dan verifikasi, bukan sintaks lengkap tiap merek kontrol; untuk format program khusus, rujuk Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan prinsip koordinat dari subbab 3.A dan menjadi masukan orientasi untuk strategi pengurangan setup di subbab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai urutan rotasi atau tanda sudut dari kontrol lain tanpa pemeriksaan dapat menghasilkan bidang kerja dengan orientasi yang berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Mengurangi waktu setup ganda dari 5 sisi pada blok kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengindeksan beberapa sisi blok dalam satu penjepitan untuk mengurangi pelepasan dan pemasangan ulang benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung penghematan waktu dari perbandingan waktu setup multi-fixture dan satu penjepitan dengan pengindeksan.</p>
  <h4>Poin bahasan</h4><p>Pengindeksan dapat memberi akses ke beberapa sisi benda kerja tanpa melepas benda dari penjepit, selama jangkauan, ruang bebas, dan akses pahat telah diperiksa. Manfaat waktu berasal dari berkurangnya aktivitas setup, tetapi tidak menghapus kebutuhan verifikasi datum dan risiko tabrakan pada setiap orientasi (Groover, 2020, Ch. 24).</p>
  <h4>Definisi &amp; notasi</h4><p>T_s adalah waktu satu setup dalam menit (min); n adalah jumlah setup; T_i adalah waktu pengindeksan total dalam menit (min); ΔT adalah waktu yang dihemat dalam menit (min).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT = nT_s − T_i; langkah 1: catat waktu seluruh setup manual; langkah 2: kurangi waktu pengindeksan dari total waktu setup manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima setup manual masing-masing 18 min memerlukan 90 min; satu penjepitan dengan pengindeksan 22 min menghemat 90 − 22 = 68 min. Latihan: jika setup manual berjumlah 4 × 15 min dan indeksasi 18 min, hitung penghematan; Jawaban: 42 min.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan hanya mencakup waktu setup, bukan waktu pemotongan, inspeksi, atau optimasi urutan operasi dalam Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai bidang miring dari subbab 3.C dan perbandingan akurasinya dibahas pada subbab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua lima sisi dapat dikerjakan dalam satu penjepitan tanpa memeriksa jangkauan spindel dan ruang bebas dapat menyebabkan tabrakan.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan akurasi posisi 3+2 dibanding multi-fixture manual</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sumber variasi posisi akibat indeksasi mesin dan pemasangan ulang benda kerja pada fixture manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ketidakpastian gabungan sederhana dan membedakan pengulangan indeksasi dari kesalahan datum pemasangan ulang.</p>
  <h4>Poin bahasan</h4><p>Pada 3+2, kesalahan posisi dapat berasal dari pengulangan sumbu putar, geometri mesin, penjepitan, dan transformasi koordinat. Multi-fixture manual menambahkan variasi pelepasan, pemasangan ulang, serta penentuan datum sehingga perbandingan harus menggunakan prosedur ukur dan kondisi benda kerja yang sebanding (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>e_i adalah komponen kesalahan posisi dalam milimeter (mm); e_rss adalah gabungan akar jumlah kuadrat dalam milimeter (mm); RSS adalah metode penggabungan komponen yang diasumsikan independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>e_rss = √(Σe_i²); langkah 1: ukur atau tetapkan tiap komponen kesalahan; langkah 2: kuadratkan, jumlahkan, lalu ambil akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika komponen kesalahan indeksasi 0,020 mm, penjepitan 0,030 mm, dan datum 0,040 mm, e_rss = √(0,020² + 0,030² + 0,040²) = 0,0539 mm. Latihan: hitung RSS untuk 0,020 mm dan 0,040 mm; Jawaban: 0,0447 mm.</p>
  <h4>Batas Cakupan</h4><p>Model RSS hanya berlaku sebagai estimasi untuk komponen independen dan tidak menggantikan verifikasi ukur; prosedur kode terkait mengacu pada Buku 78 G-code manual bila diperlukan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian setelah pengurangan setup pada subbab 3.D dan mengacu pada penguncian posisi di subbab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kesalahan bertanda tanpa mempertimbangkan arah dan ketergantungannya dapat memberi estimasi akurasi yang keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pemesinan 5-Sumbu Simultan (Simultaneous 5-Axis)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perencanaan lintasan dan orientasi pahat simultan lima sumbu untuk pemotongan permukaan kompleks, tanpa membahas penyetelan mesin, pascaproses, atau pemrograman kontroler secara rinci.</p>
  <details>
  <summary><h3>A. Gerakan Bersamaan X, Y, Z dan Dua Sumbu Putar Sepanjang Lintasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada interpolasi terkoordinasi tiga sumbu linear dan dua sumbu putar agar posisi titik pahat serta orientasi pahat mengikuti lintasan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang perpindahan linear dan laju translasi untuk satu segmen lintasan simultan berdasarkan koordinat ujung segmen dan waktu tempuh.</p>
  <h4>Poin bahasan</h4><p>Interpolator membagi lintasan menjadi perintah posisi serempak untuk X, Y, Z dan dua sumbu putar, dengan batas kecepatan serta percepatan tiap sumbu tetap harus dipatuhi. Untuk perpindahan linear, panjang segmen dihitung dari koordinat translasi, sedangkan perubahan sudut putar diperiksa terpisah sebagai bagian dari sinkronisasi gerak (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>X, Y, Z adalah koordinat translasi dalam mm; A dan C adalah sudut putar dalam derajat; F adalah laju translasi dalam mm/menit; t adalah waktu dalam menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>L = √[(ΔX)² + (ΔY)² + (ΔZ)²]; F = L/t. Langkah 1: hitung ΔX, ΔY, dan ΔZ dari titik awal ke titik akhir. Langkah 2: hitung L, lalu bagi dengan waktu tempuh dalam menit untuk memperoleh F.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: lintasan berpindah dari (0, 0, 0) mm ke (30, 40, 0) mm dalam 10 s, sementara A berubah 20° dan C berubah 45°. L = √(30² + 40²) = 50 mm dan t = 10/60 menit, sehingga F = 300 mm/menit; perubahan A dan C tetap harus disinkronkan, tetapi tidak ditambahkan langsung ke panjang linear. Latihan: berapa F untuk perpindahan linear 60 mm dalam 12 s? (Jawaban: 300 mm/menit.)</p>
  <h4>Batas Cakupan</h4><p>Batas subbab ini adalah geometri dan sinkronisasi lintasan, bukan sintaks blok, kode interpolasi, atau pemetaan alamat sumbu pada Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 4.2 tentang vektor sumbu pahat dan diteruskan oleh 4.2.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah memasukkan perubahan sudut A dan C sebagai panjang linear tanpa model kinematika mesin.</p>
  </details>
  <details>
  <summary><h3>B. Kontrol Vektor Sumbu Pahat: Lead Angle, Tilt Angle, dan Smoothing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaturan orientasi sumbu pahat terhadap arah lintasan serta penghalusan perubahan orientasi agar gerak tidak tersentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan sudut antara dua vektor sumbu pahat satuan dan menentukan apakah perubahan tersebut melampaui ambang yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Vektor sumbu pahat satuan n = (nx, ny, nz) menyatakan arah pahat, sedangkan lead dan tilt menyatakan orientasinya relatif terhadap arah lintasan dan permukaan. Smoothing membatasi perubahan orientasi antartitik agar gerak sumbu putar lebih halus, tetapi toleransi penghalusan harus tetap sesuai toleransi geometri benda kerja (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah vektor satuan tanpa satuan; lead angle dan tilt angle adalah sudut dalam derajat; Δθ adalah perubahan orientasi dalam derajat; ε adalah toleransi sudut dalam derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δθ = arccos(n1 · n2). Langkah 1: normalkan kedua vektor dan hitung hasil kali titiknya. Langkah 2: hitung Δθ dan bandingkan dengan ambang smoothing ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: n1 = (0, 0, 1) dan n2 = (0, sin 10°, cos 10°), sehingga n1 · n2 = cos 10° dan Δθ = 10°. Jika ε = 3°, perubahan tersebut melampaui ambang sebesar 7° dan lintasan perlu dihaluskan atau ditinjau ulang. Latihan: berapa Δθ bila vektor berubah dari arah vertikal menjadi miring 6°? (Jawaban: 6°.)</p>
  <h4>Batas Cakupan</h4><p>Batas subbab ini adalah definisi orientasi, evaluasi perubahan sudut, dan prinsip smoothing, bukan pengaturan parameter khusus pada perangkat lunak CAD/CAM 2,5D/3D Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 4.1 dan menyiapkan pemilihan strategi pemotongan pada 4.3.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah menghaluskan orientasi secara berlebihan hingga lead atau tilt keluar dari batas aman terhadap benda kerja.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Swarf Milling (Flank) untuk Dinding Miring Berpuntir</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemotongan sisi pahat yang bersinggungan dengan dinding beraturan atau berpuntir serta pengendalian penyimpangan akibat ketidakcocokan orientasi pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perkiraan penyimpangan lateral pada dinding akibat selisih sudut orientasi pahat yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Pada swarf milling, sisi pahat digunakan untuk menyapu dinding sehingga kontak flank dapat menghasilkan permukaan dalam satu lintasan ketika geometri dinding dan pahat sesuai. Dinding berpuntir menuntut orientasi pahat yang berubah sepanjang lintasan; ketidakcocokan sudut dapat menimbulkan celah atau interferensi yang harus diperiksa pada simulasi lintasan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>e adalah perkiraan penyimpangan lateral dalam mm; L adalah panjang kontak dinding dalam mm; δ adalah selisih sudut orientasi dalam derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>e = L tan(δ). Langkah 1: tentukan panjang kontak L dan selisih sudut δ dalam derajat. Langkah 2: hitung e dan bandingkan dengan toleransi dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: panjang kontak L = 100 mm dan selisih orientasi δ = 0,5°. e = 100 tan(0,5°) = 0,873 mm, sehingga strategi tersebut tidak memenuhi toleransi 0,1 mm tanpa koreksi orientasi atau pembagian lintasan. Latihan: hitung e untuk L = 80 mm dan δ = 0,25°. (Jawaban: sekitar 0,349 mm.)</p>
  <h4>Batas Cakupan</h4><p>Batas subbab ini adalah prinsip flank contact dan pemeriksaan penyimpangan dinding, bukan pembuatan geometri model 2,5D/3D yang menjadi cakupan Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 4.2 dan dilanjutkan dengan strategi lintasan permukaan pada 4.4.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah menganggap sisi pahat tetap bersinggungan penuh dengan dinding berpuntir ketika orientasi pahat tidak mengikuti perubahan puntiran.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Multi-Axis Contour dan Flowline pada Permukaan Lengkung</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan arah lintasan contour atau flowline dan jarak antarlintasan untuk mengendalikan tinggi sisa pada permukaan lengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perkiraan jarak antarlintasan dari radius kelengkungan dan tinggi sisa yang ditargetkan.</p>
  <h4>Poin bahasan</h4><p>Multi-axis contour mengikuti kurva batas atau kontur tertentu, sedangkan flowline mengikuti arah aliran parameter permukaan untuk menjaga kesinambungan lintasan. Pada pendekatan lokal permukaan melengkung, jarak antarlintasan yang lebih kecil menurunkan tinggi sisa, tetapi menambah panjang lintasan dan waktu pemesinan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>s adalah jarak antarlintasan dalam mm; h adalah tinggi sisa dalam mm; R adalah radius kelengkungan lokal dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>h ≈ s²/(8R), sehingga s ≈ √(8Rh). Langkah 1: tentukan R lokal dan tinggi sisa maksimum h. Langkah 2: hitung s, lalu gunakan nilai yang tidak melebihi hasil tersebut sebagai jarak antarlintasan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: R = 20 mm dan tinggi sisa maksimum h = 0,01 mm. s ≈ √(8 × 20 × 0,01) = √1,6 = 1,265 mm, sehingga jarak antarlintasan awal sebaiknya tidak melebihi sekitar 1,27 mm. Latihan: hitung s untuk R = 10 mm dan h = 0,02 mm. (Jawaban: sekitar 1,265 mm.)</p>
  <h4>Batas Cakupan</h4><p>Batas subbab ini adalah strategi arah lintasan dan estimasi jarak antarlintasan, bukan operasi pemodelan permukaan atau penyusunan jalur 2,5D/3D pada Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 4.3 dan menyiapkan pembahasan batas kinematika pada 4.5.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah memakai radius kelengkungan yang terlalu besar sehingga jarak antarlintasan menghasilkan tinggi sisa aktual di atas target.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Singularitas Kutub saat Sudut Mendekati Nol Derajat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kondisi ketika orientasi pahat mendekati sumbu putar mesin sehingga perubahan kecil arah pahat dapat menuntut gerak sudut yang sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor penguatan kinematik sederhana pada sudut kecil dan mengidentifikasi kapan orientasi perlu dijauhkan dari kondisi singular.</p>
  <h4>Poin bahasan</h4><p>Singularitas kutub dapat muncul ketika orientasi pahat sejajar atau hampir sejajar dengan sumbu putar tertentu, sehingga solusi sudut mesin menjadi tidak stabil atau berubah tajam. Menetapkan sudut tilt minimum yang aman, memilih orientasi alternatif, dan memeriksa kontinuitas gerak sumbu putar merupakan langkah pencegahan yang perlu dievaluasi dalam kinematika mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>β adalah sudut antara sumbu pahat dan sumbu putar dalam derajat; K = 1/sin(β) adalah faktor penguatan kinematik sederhana tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>K = 1/sin(β). Langkah 1: hitung K untuk sudut orientasi β yang direncanakan. Langkah 2: jika K terlalu besar menurut batas mesin atau proses, pilih orientasi dengan β lebih besar dan periksa ulang lintasannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: untuk β = 2°, K = 1/sin(2°) ≈ 28,65; untuk β = 10°, K = 1/sin(10°) ≈ 5,76. Nilai pada 2° menunjukkan sensitivitas lebih tinggi, sehingga orientasi 10° lebih jauh dari kondisi singular menurut model sederhana ini. Latihan: hitung K untuk β = 5°. (Jawaban: sekitar 11,47.)</p>
  <h4>Batas Cakupan</h4><p>Batas subbab ini adalah pengenalan singularitas dan mitigasi orientasi, bukan konfigurasi kode atau parameter kontroler yang dibahas dalam Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 4.4 dan menutup rangkaian topik Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah menganggap sudut mendekati 0° aman hanya karena lintasan geometris tampak mulus, tanpa memeriksa perubahan sudut sumbu putar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Fungsi RTCP/TCPM (Rotation Tool Center Point)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip, perintah pengendali, komputasi vektor, kalibrasi, dan keluaran program RTCP/TCPM tanpa membahas prosedur lengkap pemrograman lintasan CAM.</p>
  <details>
  <summary><h3>A. Mengapa tanpa RTCP titik ujung pahat meleset saat meja berputar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan posisi ujung pahat akibat rotasi meja atau kepala mesin terhadap pusat putar ketika sumbu linear tidak mengimbanginya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung besar perpindahan geometris ujung pahat untuk satu rotasi sederhana.</p>
  <h4>Poin bahasan</h4><p>Rotasi meja mengubah koordinat benda kerja terhadap pahat, sehingga posisi ujung pahat relatif terhadap benda berubah jika sumbu linear tidak bergerak untuk mengimbangi perubahan itu. Untuk lengan efektif sepanjang L yang berputar sebesar sudut θ terhadap pusat putar, besar perpindahan ujungnya adalah 2L sin(θ/2). (Smid, 2007, Ch. 20)</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah jarak efektif ujung pahat dari pusat putar dalam meter (m); θ adalah sudut rotasi dalam radian (rad); d adalah besar perpindahan ujung pahat dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>d = 2L sin(θ/2). Langkah 1: tetapkan L dan ubah sudut rotasi menjadi radian bila diperlukan. Langkah 2: hitung d menggunakan persamaan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: L = 0,120 m dan meja berputar 60°. d = 2(0,120) sin 30° = 0,120 m. Jawaban: ujung pahat berpindah 120 mm jika tidak ada gerak kompensasi. Latihan: berapa perpindahan untuk L = 0,080 m dan rotasi 90°? (Jawaban: 0,1131 m atau 113,1 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada geometri perpindahan dan tidak merinci pemrograman sumbu rotari yang dibahas dalam Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar Subbab B yang menjelaskan perintah pengendali untuk mengimbangi perpindahan tersebut.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik ujung pahat tetap berada di koordinat yang sama setelah meja berputar tanpa memeriksa gerak sumbu linear atau kompensasi RTCP.</p>
  </details>
  <details>
  <summary><h3>B. Cara kerja G43.4 (Fanuc) / M128 (Heidenhain) / TRAORI (Siemens)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fungsi ketiga perintah sebagai pengaktif transformasi kinematika untuk mempertahankan lintasan titik pusat pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi fungsi umum tiap perintah dan menyebutkan bahwa sintaks serta prasyaratnya bergantung pada pengendali dan konfigurasi mesin.</p>
  <h4>Poin bahasan</h4><p>G43.4 pada Fanuc, M128 pada Heidenhain, dan TRAORI pada Siemens mengaktifkan fungsi kompensasi atau transformasi lima sumbu sesuai implementasi pengendali dan mesin, bukan satu sintaks universal yang dapat dipertukarkan. Sebelum mengaktifkannya, program harus memenuhi ketentuan pengendali mengenai pemanggilan panjang pahat, titik pivot, serta mode koordinat; rujuk manual mesin dan pengendali untuk format tepatnya. (Smid, 2007, Ch. 20)</p>
  <h4>Definisi &amp; notasi</h4><p>RTCP adalah kompensasi titik pusat pahat secara waktu nyata; TCPM adalah manajemen titik pusat pahat; G43.4, M128, dan TRAORI adalah perintah pengendali yang bergantung pada merek, opsi, serta konfigurasi mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara umum, p_tip = p_ref + R(q)l, dengan p_tip posisi titik ujung pahat, p_ref posisi acuan, R(q) matriks rotasi, dan l vektor panjang pahat. Langkah 1: aktifkan mode sesuai manual mesin dan pastikan offset pahat serta pusat putar benar. Langkah 2: perintahkan posisi titik pusat pahat dan verifikasi gerak sumbu dalam simulasi atau gerak uji aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: titik referensi p_ref = (100, 0, 250) mm dengan vektor pahat l = (0, 0, -150) mm berputar θ = 30° terhadap sumbu Y; komponen perpindahan ujung pahat adalah Δx = -150 × sin(30°) = -75,0 mm dan Δz = -150 × cos(30°) = -129,9 mm sehingga p_tip = (25,0; 0; 120,1) mm. Latihan: hitung p_tip bila l = (0, 0, -100) mm pada sudut 30° yang sama (Jawaban: x = 50,0 mm, z = 163,4 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan fungsi umum perintah dan merujuk Buku 78 G-code manual untuk sintaks khusus pengendali, tanpa menggantikan manual resmi mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan masalah geometris pada Subbab A dan mengantar perhitungan vektor pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap M128, G43.4, dan TRAORI memiliki sintaks, kondisi pembatalan, serta perilaku identik pada semua mesin.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan kompensasi vektor panjang pahat secara waktu nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada transformasi vektor panjang pahat oleh orientasi sumbu rotari dan perubahan kompensasi yang diperlukan untuk mempertahankan titik pusat pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan komponen vektor ujung pahat untuk satu rotasi terhadap sumbu Y.</p>
  <h4>Poin bahasan</h4><p>Pengendali menghitung orientasi pahat dari posisi sumbu rotari, lalu mentransformasikan vektor panjang pahat ke sistem koordinat mesin untuk memperoleh posisi ujung pahat. Untuk rotasi terhadap Y, perubahan komponen vektor bergantung pada konvensi tanda dan urutan rotasi yang ditetapkan pengendali, sehingga verifikasi orientasi sumbu wajib dilakukan. (Groover, 2020, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>l adalah vektor panjang pahat dalam meter (m); B adalah sudut rotasi sumbu Y dalam radian (rad); R_y(B) adalah matriks rotasi terhadap Y; Δl adalah perubahan vektor dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk l = (0; 0; L), R_y(B)l = (L sin B; 0; L cos B), sehingga Δl = R_y(B)l - l. Langkah 1: hitung komponen vektor setelah rotasi. Langkah 2: kurangi vektor awal untuk memperoleh perubahan kompensasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: L = 0,200 m dan B = 30°. R_y(B)l = (0,100; 0; 0,173205) m, sehingga Δl = (0,100; 0; -0,026795) m. Jawaban: perubahan kompensasi vektornya adalah +100,0 mm pada X dan -26,8 mm pada Z. Latihan: untuk L = 0,100 m dan B = 90°, berapa komponen X vektor hasil rotasi? (Jawaban: 0,100 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan model rotasi ideal satu sumbu dan tidak membahas penyusunan lintasan multi-sumbu dari CAM yang menjadi ruang lingkup Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengembangkan fungsi pengendali pada Subbab B dan menyiapkan pembahasan ketelitian kalibrasi pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur urutan rotasi atau konvensi tanda sumbu sehingga komponen hasil transformasi memiliki arah yang keliru.</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan akurasi RTCP pada kalibrasi kinematika mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaruh kesalahan pusat putar dan parameter kinematika terhadap deviasi posisi ujung pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan galat ujung pahat akibat kesalahan sudut kecil pada parameter orientasi.</p>
  <h4>Poin bahasan</h4><p>RTCP hanya seakurat parameter kinematika yang digunakan pengendali, termasuk lokasi pusat putar, panjang pahat, orientasi sumbu, dan hubungan antar-sumbu. Untuk kesalahan sudut kecil δθ dalam radian pada lengan efektif L, galat tangensial pendekatan adalah e ≈ Lδθ. (Kalpakjian &amp; Schmid, 2023, Ch. 38)</p>
  <h4>Definisi &amp; notasi</h4><p>e adalah galat posisi dalam meter (m); L adalah lengan efektif dalam meter (m); δθ adalah kesalahan sudut dalam radian (rad); kalibrasi kinematika adalah penentuan parameter geometris mesin untuk transformasi koordinat.</p>
  <h4>Rumus &amp; prosedur</h4><p>e ≈ Lδθ untuk δθ kecil. Langkah 1: ubah kesalahan sudut dari derajat ke radian dengan δθ(rad) = δθ(°)π/180. Langkah 2: kalikan nilai radian itu dengan L.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: L = 0,250 m dan kesalahan sudut kalibrasi 0,10°. δθ = 0,10π/180 = 0,001745 rad; e ≈ 0,250 × 0,001745 = 0,000436 m. Jawaban: galat pendekatan sekitar 0,436 mm. Latihan: berapa galat untuk L = 0,150 m dan δθ = 0,20°? (Jawaban: sekitar 0,524 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pengaruh galat parameter secara geometris dan tidak menetapkan prosedur pengukuran atau toleransi penerimaan yang harus mengikuti spesifikasi pabrikan mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan transformasi vektor pada Subbab C dan menjadi dasar evaluasi perbedaan keluaran program pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengaktifan RTCP otomatis mengoreksi kesalahan kalibrasi pusat putar atau panjang pahat.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan output program dengan RTCP aktif vs non-aktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan cara program menyatakan lintasan titik pusat pahat dan posisi sumbu mesin dalam mode RTCP aktif atau nonaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan koordinat lintasan TCP dari koordinat sumbu mesin dan menjelaskan kebutuhan pascaproses yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Dengan RTCP aktif, program umumnya memerintahkan lintasan titik pusat pahat, sementara pengendali menghitung gerak sumbu mesin berdasarkan orientasi dan parameter kinematika. Tanpa RTCP, keluaran program harus menyediakan koordinat sumbu atau kompensasi yang sesuai dengan kinematika mesin; membandingkan kedua berkas hanya dari angka koordinat tanpa memeriksa mode dan postproses dapat menimbulkan salah tafsir. (Smid, 2007, Ch. 20)</p>
  <h4>Definisi &amp; notasi</h4><p>TCP adalah titik pusat pahat; koordinat TCP adalah posisi lintasan titik tersebut dalam meter (m); koordinat sumbu adalah posisi linear dalam meter (m) dan posisi rotari dalam radian (rad) atau derajat (°) sesuai format pengendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model satu sumbu, z_TCP = z_pivot + L cos B. Langkah 1: pada mode RTCP, tetapkan z_TCP dan B sebagai target lintasan. Langkah 2: tanpa RTCP, hitung posisi sumbu linear yang diperlukan, z_pivot = z_TCP - L cos B.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: z_TCP = 0,300 m, L = 0,120 m, dan B = 60°. Posisi pivot yang diperlukan adalah z_pivot = 0,300 - 0,120 cos 60° = 0,240 m. Jawaban: RTCP dapat menerima target TCP 0,300 m dengan orientasi 60°, sedangkan program non-RTCP pada model ini perlu mengatur sumbu pivot ke 0,240 m. Latihan: jika z_TCP = 0,250 m, L = 0,100 m, dan B = 0°, berapa z_pivot? (Jawaban: 0,150 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perbandingan pada prinsip koordinat dan menggunakan Buku 78 G-code manual serta Buku 79 CAD/CAM 2,5D/3D sebagai rujukan terpisah untuk format keluaran khusus.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum dampak kalibrasi pada Subbab D dan menutup rangkaian pembahasan RTCP dalam Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan koordinat TCP dari program ber-RTCP sebagai koordinat sumbu mesin ketika fungsi RTCP tidak aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pusat Pemesinan Turn-Mill (Mill-Turn Center)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konfigurasi, alur proses, dan koordinasi pusat turn-mill untuk menghasilkan komponen bubut dan frais dalam satu rangkaian pemesinan, tanpa menguraikan pemrograman CNC lengkap atau validasi klinis implan.</p>
  <details>
  <summary><h3>A. Integrasi bubut multi-sumbu dengan spindel milling (sumbu B/Y)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fungsi spindel milling bersumbu B dan gerak linear Y saat membentuk fitur menyudut atau eksentrik pada benda kerja yang tetap terdaftar terhadap sumbu spindel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung putaran spindel milling dari kecepatan potong dan diameter pahat serta menjelaskan peran gerak B dan Y pada satu operasi frais.</p>
  <h4>Poin bahasan</h4><p>Sumbu B memiringkan orientasi spindel milling, sedangkan sumbu Y menggeser pahat melintang terhadap garis pusat spindel utama. Untuk operasi frais, putaran dihitung dari diameter pahat dan kecepatan potong, lalu diverifikasi terhadap batas putaran mesin dan pahat (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>B adalah sudut orientasi spindel milling dalam derajat (°); Y adalah posisi linear dalam milimeter (mm); Vc adalah kecepatan potong dalam meter per menit (m/min); D adalah diameter pahat dalam milimeter (mm); n adalah putaran dalam putaran per menit (r/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>n = 1000Vc/(πD). Langkah 1: masukkan Vc dan D dalam satuan yang ditetapkan. Langkah 2: hitung n dan bandingkan hasilnya dengan batas putaran mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat D = 10 mm bekerja pada Vc = 120 m/min; n = 1000 × 120/(π × 10) = 3819,7 r/min, sehingga setelan hitungnya sekitar 3820 r/min jika kapasitas mesin mengizinkan. Latihan: hitung n untuk D = 8 mm dan Vc = 100 m/min (Jawaban: 3979 r/min).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup orientasi B, posisi Y, dan putaran frais, sedangkan sintaks serta pemanggilan sumbu mesin dirujuk ke Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka urutan Bab 6 dan menjadi dasar orientasi pahat sebelum pembahasan serah terima benda kerja pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menganggap sudut B sebagai pengganti kompensasi posisi Y sehingga titik potong bergeser dari lokasi fitur yang direncanakan.</p>
  </details>
  <details>
  <summary><h3>B. Peran main spindle, sub-spindle, dan serah terima part otomatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembagian fungsi spindel utama dan sub-spindle serta urutan perpindahan benda kerja yang menjaga pegangan dan datum selama proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu teoritis gerak makan saat serah terima dan menyebutkan urutan pengamanan benda kerja sebelum spindel utama melepasnya.</p>
  <h4>Poin bahasan</h4><p>Spindel utama biasanya memegang bahan atau benda kerja untuk operasi awal, sedangkan sub-spindle mengambil benda kerja agar sisi belakang dapat dikerjakan tanpa pelepasan manual. Serah terima harus mengoordinasikan posisi, kecepatan, dan kondisi cekam sesuai prosedur mesin agar benda kerja tidak terlepas atau terjepit (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Main spindle adalah spindel utama; sub-spindle adalah spindel penerima; f adalah gerak makan per putaran dalam milimeter per putaran (mm/rev); n adalah putaran spindel dalam r/min; L adalah panjang lintasan dalam milimeter (mm); t adalah waktu dalam menit (min).</p>
  <h4>Rumus &amp; prosedur</h4><p>t = L/(fn). Langkah 1: hitung laju gerak makan sebagai fn dalam mm/min. Langkah 2: bagi L dengan laju tersebut dan ubah satuan waktu bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Lintasan serah terima pendek L = 24 mm dengan f = 0,20 mm/rev dan n = 1200 r/min menghasilkan t = 24/(0,20 × 1200) = 0,10 min = 6 s. Latihan: hitung waktu untuk L = 30 mm, f = 0,15 mm/rev, dan n = 1000 r/min (Jawaban: 0,20 min atau 12 s).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan fungsi dan urutan proses secara konseptual; urutan perintah serah terima yang khusus untuk kontrol mesin dirujuk ke Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab B mengikuti pembahasan orientasi sumbu pada subbab A dan menyiapkan alur benda kerja untuk pemesinan done-in-one pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang berisiko menjatuhkan benda kerja adalah membuka cekam spindel utama sebelum sub-spindle mengonfirmasi penjepitan sesuai prosedur mesin.</p>
  </details>
  <details>
  <summary><h3>C. Pemesinan done-in-one dari batang bahan baku hingga part jadi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggabungan operasi pemotongan, pengeboran, dan frais dalam satu pengaturan benda kerja untuk mengurangi perpindahan antar-mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio pemanfaatan volume bahan pada contoh benda silindris dan mengidentifikasi sumber sisa material dalam proses terpadu.</p>
  <h4>Poin bahasan</h4><p>Pemesinan done-in-one menggabungkan beberapa operasi pada satu mesin dan satu rangkaian penjepitan sehingga perpindahan benda kerja antarstasiun dapat dikurangi. Perencanaan harus mencakup urutan operasi, akses pahat, pemotongan sisi belakang, dan kebutuhan pemisahan part dari batang (Groover, 2020, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>D0 adalah diameter bahan awal dalam milimeter (mm); L0 adalah panjang segmen bahan awal dalam milimeter (mm); D1 dan L1 masing-masing adalah diameter dan panjang silinder jadi dalam milimeter (mm); η adalah rasio pemanfaatan volume tanpa satuan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>η = (D1²L1)/(D0²L0) × 100%. Langkah 1: hitung perbandingan volume silinder jadi terhadap segmen bahan awal, dengan faktor π/4 yang saling meniadakan. Langkah 2: kalikan hasil rasio dengan 100% dan hitung sisa sebagai 100% − η.</p>
  <h4>Contoh &amp; latihan</h4><p>Bahan awal D0 = 30 mm dan L0 = 80 mm menghasilkan silinder jadi D1 = 28 mm dan L1 = 75 mm; η = (28² × 75)/(30² × 80) × 100% = 81,67%, sehingga sisa volume teoritis 18,33%. Latihan: untuk D0 = 25 mm, L0 = 60 mm, D1 = 24 mm, dan L1 = 55 mm, hitung η (Jawaban: 84,48%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas alur dan pemanfaatan bahan, sedangkan pembuatan lintasan pahat serta strategi CAM dua setengah dimensi dan tiga dimensi dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab C menerapkan serah terima dari subbab B pada alur produksi terpadu dan menjadi konteks koordinasi turret yang dibahas pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan perencanaan yang umum adalah menghitung rasio bahan tanpa memasukkan panjang pemotongan dan bagian batang yang harus tersisa untuk pemegangan.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi turret ganda dan pencegahan tabrakan sinkronisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penjadwalan lintasan dua turret dan pemeriksaan jarak bebas pahat, pemegang, serta benda kerja selama operasi bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak antara dua pusat pahat pada satu keadaan sinkronisasi dan menentukan apakah jarak tersebut melampaui margin bebas yang ditetapkan dalam contoh.</p>
  <h4>Poin bahasan</h4><p>Operasi serentak dua turret dapat mengurangi waktu siklus, tetapi lintasan keduanya harus diperiksa terhadap selubung pahat, pemegang, cekam, dan benda kerja. Pemeriksaan berbasis simulasi perlu mencakup gerak pendekatan dan penarikan, bukan hanya titik potong nominal (Smid, 2007, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>x, y, dan z adalah koordinat pusat pahat dalam milimeter (mm); d adalah jarak antarpusat dalam milimeter (mm); c adalah margin jarak minimum yang ditetapkan dalam milimeter (mm); selubung alat adalah ruang yang ditempati pahat dan pemegang selama gerak.</p>
  <h4>Rumus &amp; prosedur</h4><p>d = √[(x2 − x1)² + (y2 − y1)² + (z2 − z1)²]. Langkah 1: hitung jarak antarpusat pada keadaan sinkronisasi yang diperiksa. Langkah 2: bandingkan d dengan c dan validasi kembali menggunakan selubung alat dalam simulasi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pusat pahat berada pada (50, 20, 10) mm dan (80, 20, 10) mm, sehingga d = √[(80 − 50)²] = 30 mm; dengan margin c = 5 mm, jarak antarpusat melampaui margin sebesar 25 mm, tetapi pemeriksaan selubung tetap wajib. Latihan: jika selisih koordinatnya (12, 5, 0) mm, hitung d (Jawaban: 13 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip pemeriksaan dan sinkronisasi, sedangkan format kode gerak turret yang spesifik kontrol dirujuk ke Buku 78 G-code manual dan verifikasi lintasan ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab D mengikuti perencanaan proses terpadu pada subbab C dan menyediakan dasar pengendalian proses untuk contoh aplikasi pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menyatakan lintasan aman hanya karena jarak antarpusat pahat mencukupi tanpa memperhitungkan panjang pemegang dan orientasi turret.</p>
  </details>
  <details>
  <summary><h3>E. Contoh aplikasi: poros katup, fitting hidrolik, implan medis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan operasi turn-mill untuk fitur silindris, lubang menyilang, bidang, dan geometri kompleks pada komponen yang memerlukan kontrol dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kekasaran teoritis pembubutan dari gerak makan dan radius ujung pahat serta menghubungkan hasil hitung dengan kebutuhan pemeriksaan proses.</p>
  <h4>Poin bahasan</h4><p>Poros katup dan fitting hidrolik dapat memerlukan kombinasi pembubutan, pengeboran, frais bidang, atau lubang menyilang dalam satu pengaturan. Komponen implan medis memerlukan kendali material, kebersihan, toleransi, dan validasi sesuai standar serta persyaratan produk, sehingga contoh pemesinan tidak menggantikan verifikasi regulasi (Kalpakjian &amp; Schmid, 2023, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>Ra adalah kekasaran rata-rata aritmetis teoritis dalam milimeter (mm); f adalah gerak makan dalam milimeter per putaran (mm/rev); rε adalah radius ujung pahat dalam milimeter (mm); poros katup, fitting hidrolik, dan implan adalah contoh kategori komponen, bukan spesifikasi desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ra ≈ f²/(32rε). Langkah 1: samakan satuan f dan rε, lalu hitung kuadrat f. Langkah 2: bagi f² dengan 32rε dan konversikan hasil ke mikrometer bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pembubutan permukaan silindris dengan f = 0,08 mm/rev dan rε = 0,4 mm, Ra ≈ 0,08²/(32 × 0,4) = 0,0005 mm = 0,5 µm. Latihan: hitung Ra untuk f = 0,10 mm/rev dan rε = 0,5 mm (Jawaban: 0,000625 mm atau 0,625 µm).</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada prinsip pemesinan dan estimasi kekasaran, tidak menetapkan bahan, toleransi, atau kelayakan klinis; strategi lintasan kompleks dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab E menutup Bab 6 dengan menerapkan konfigurasi, serah terima, proses terpadu, dan koordinasi turret yang dijelaskan pada subbab A sampai D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menganggap nilai Ra teoritis sebagai hasil inspeksi aktual tanpa memperhitungkan keausan pahat, getaran, material, dan kondisi pemotongan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Strategi Toolpath Khusus Impeller, Blisk, dan Turbin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan geometri pahat, strategi lintasan, kendali fillet, dan kestabilan pemotongan untuk impeller, blisk, serta turbin, tanpa menguraikan pemrograman mesin spesifik merek.</p>
  <details>
  <summary><h3>A. Geometri kompleks sudu utama, splitter blade, dan hub</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan jumlah sudu, posisi sudu utama dan splitter, serta jari-jari hub terhadap ruang lintasan pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pitch keliling pada jari-jari tertentu dan mengidentifikasi ruang antarbilah minimum dari data geometri yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pitch keliling antarbilah pada jari-jari r dapat diperkirakan dari jumlah bilah penuh yang tersusun merata, sedangkan splitter harus dimodelkan sebagai fitur terpisah jika panjang atau posisinya berbeda. Pemeriksaan geometri perlu mencakup perpotongan bilah-hub dan ruang bebas pahat sebelum lintasan dibuat (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>r = jari-jari evaluasi (mm); N = jumlah bilah penuh (tanpa menghitung splitter sebagai bilah penuh); p = pitch keliling (mm); hub = bagian pusat impeller tempat bilah bertemu.</p>
  <h4>Rumus &amp; prosedur</h4><p>p = 2πr/N. Langkah 1: tentukan r dan N dari model. Langkah 2: hitung p lalu bandingkan dengan lebar bilah dan diameter pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 50 mm dan N = 10, p = 2π(50)/10 = 31,42 mm. Jawaban: pitch keliling nominal 31,42 mm. Latihan: hitung p untuk r = 40 mm dan N = 8. Jawaban: 31,42 mm.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada interpretasi geometri dan ruang lintasan; konversi model menjadi operasi 2,5D/3D dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar geometri untuk roughing antarbilah pada Subbab B dan kontrol fillet pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung splitter sebagai bilah penuh yang berjarak seragam dapat menghasilkan pitch lokal keliru dan lintasan yang tidak memiliki ruang bebas.</p>
  </details>
  <details>
  <summary><h3>B. Roughing antar bilah dengan end mill tirus kaku</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan diameter efektif end mill tirus sepanjang sumbu pahat dan pengaruhnya terhadap ruang bebas antarbilah saat roughing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung diameter pahat pada kedalaman tertentu dan memeriksa apakah nilai tersebut lebih kecil daripada lebar celah yang tersedia.</p>
  <h4>Poin bahasan</h4><p>End mill tirus menyediakan pelepasan geometri yang berbeda sepanjang sumbu, sehingga diameter pada kedalaman pemotongan harus diperiksa terhadap celah antarbilah. Roughing sebaiknya menyisakan allowance yang konsisten agar finishing tidak menerima beban potong berlebih (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>D₀ = diameter pahat pada bidang acuan (mm); z = jarak aksial dari bidang acuan (mm); α = setengah sudut tirus terhadap sumbu (derajat); D(z) = diameter pahat pada posisi z (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>D(z) = D₀ + 2z tan α. Langkah 1: ukur D₀, z, dan α sesuai orientasi pahat. Langkah 2: hitung D(z) dan bandingkan dengan lebar celah setelah memasukkan ruang bebas yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat memiliki D₀ = 10 mm pada bidang acuan, z = 20 mm, dan α = 3°. D(z) = 10 + 2(20)tan 3° = 12,10 mm. Jawaban: diameter pada posisi itu sekitar 12,10 mm. Latihan: hitung D(z) untuk z = 15 mm dengan data pahat sama. Jawaban: 11,57 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas geometri pahat dan pemeriksaan celah, bukan sintaks lintasan atau parameter khusus kontrol mesin; pemetaan operasi CAM dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan geometri dari Subbab A dan menyiapkan permukaan untuk finishing pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai diameter nominal pahat pada seluruh panjang tirus dapat menyebabkan tabrakan pada celah yang hanya aman di dekat ujung pahat.</p>
  </details>
  <details>
  <summary><h3>C. Finishing bilah menggunakan strategi point milling ball nose</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan titik kontak, diameter efektif pemotongan, dan jarak lintasan untuk finishing permukaan bilah melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung diameter efektif bola pada tinggi cusp tertentu dan menentukan putaran spindle dari kecepatan potong yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Pada ball nose, diameter efektif di dekat ujung bola lebih kecil daripada diameter nominal, sehingga putaran harus dihitung berdasarkan zona kontak aktual. Tinggi cusp dan stepover perlu dipilih bersama untuk memenuhi mutu permukaan tanpa melampaui batas beban pahat (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>R = radius bola pahat (mm); h = tinggi cusp (mm); Dₑ = diameter efektif pada zona kontak (mm); Vc = kecepatan potong (m/min); n = putaran spindle (r/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dₑ = 2√(2Rh − h²); n = 1000Vc/(πDₑ). Langkah 1: hitung Dₑ dari R dan h. Langkah 2: masukkan Dₑ dan Vc untuk memperoleh n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 6 mm, h = 0,2 mm, dan Vc = 120 m/min, Dₑ = 2√(2·6·0,2 − 0,2²) = 3,07 mm; n = 120000/(π·3,07) ≈ 12.450 r/min. Jawaban: diameter efektif sekitar 3,07 mm dan putaran sekitar 12.450 r/min. Latihan: bila Vc = 100 m/min dengan Dₑ sama, tentukan n. Jawaban: sekitar 10.380 r/min.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada geometri kontak ball nose dan estimasi putaran, bukan pemrograman lintasan multi-sumbu; definisi lintasan CAM dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerima hasil roughing dari Subbab B dan menyediakan permukaan bilah sebelum kendali fillet pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung putaran memakai diameter nominal ball nose saat kontak berada dekat ujung bola dapat menghasilkan kecepatan potong aktual jauh di bawah target.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol radius fillet pangkal sudu tanpa bekas pahat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan stepover finishing di daerah fillet pangkal sudu untuk membatasi tinggi cusp dan menghindari garis transisi yang tampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung stepover pendekatan dari radius bola dan tinggi cusp yang diizinkan untuk pemeriksaan awal lintasan fillet.</p>
  <h4>Poin bahasan</h4><p>Fillet pangkal sudu memerlukan transisi lintasan yang tidak meninggalkan cusp berlebihan atau garis berhenti pada perubahan kelengkungan. Pendekatan geometri cusp membantu menetapkan stepover awal, yang tetap perlu diverifikasi terhadap orientasi pahat dan kelengkungan lokal (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>R = radius bola pahat (mm); h = tinggi cusp yang diizinkan (mm); s = stepover antar lintasan (mm); fillet = pembulatan transisi antara bilah dan hub.</p>
  <h4>Rumus &amp; prosedur</h4><p>s ≈ √(8Rh), untuk h jauh lebih kecil daripada R. Langkah 1: tetapkan R dan batas h dari persyaratan permukaan. Langkah 2: hitung s, lalu verifikasi pola kontak pada geometri fillet aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 4 mm dan h = 0,01 mm, s ≈ √(8·4·0,01) = √0,32 = 0,566 mm. Jawaban: stepover awal sekitar 0,57 mm. Latihan: hitung stepover untuk R = 3 mm dan h = 0,01 mm. Jawaban: sekitar 0,49 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas estimasi cusp pada fillet, bukan penghapusan bekas melalui pemolesan atau penetapan toleransi inspeksi; struktur lintasan CAM dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti finishing bilah pada Subbab C dan mendahului pembahasan kestabilan dinding tipis pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan stepover hasil rumus tanpa memeriksa perubahan kelengkungan fillet dapat menyisakan cusp lebih tinggi daripada nilai pendekatan.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen getaran pada dinding sudu tipis fleksibel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaruh panjang bebas dan ketebalan dinding sudu terhadap frekuensi alami pendekatan, serta implikasinya bagi kestabilan pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan frekuensi alami dasar dinding sudu model kantilever dan menggunakan hasilnya sebagai pemeriksaan awal risiko resonansi.</p>
  <h4>Poin bahasan</h4><p>Dinding sudu yang tipis dan menonjol memiliki kekakuan rendah, sehingga gaya potong dapat memicu defleksi dan getaran yang merusak mutu permukaan. Pemendekan panjang bebas melalui strategi penyanggaan atau urutan pemotongan dapat meningkatkan kekakuan struktur yang sedang dikerjakan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>f₁ = frekuensi alami dasar pendekatan (Hz); L = panjang bebas dinding (m); t = tebal dinding (m); E = modulus elastisitas (Pa); ρ = massa jenis (kg/m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>f₁ ≈ (1,875²/(2πL²))(t/√12)√(E/ρ), untuk pendekatan balok kantilever persegi panjang tipis. Langkah 1: masukkan L, t, E, dan ρ dalam satuan SI. Langkah 2: hitung f₁ dan bandingkan secara kualitatif dengan rentang eksitasi proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aluminium dengan E = 69×10⁹ Pa, ρ = 2700 kg/m³, L = 0,080 m, dan t = 0,002 m, f₁ ≈ 255 Hz. Jawaban: frekuensi alami pendekatan sekitar 255 Hz. Latihan: jika L diturunkan menjadi 0,060 m dengan nilai lain tetap, tentukan f₁. Jawaban: sekitar 453 Hz.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini hanya model balok kantilever ideal dan tidak menggantikan analisis modal komponen, pengukuran getaran, atau penentuan parameter potong; kode mesin dibahas terpisah dalam Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup urutan setelah kontrol fillet pada Subbab D dengan mengevaluasi kestabilan pemotongan dinding sudu.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengaruh panjang bebas karena tebal dinding tampak memadai dapat membuat frekuensi alami terestimasi terlalu tinggi dan risiko getaran tidak terantisipasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Fixturing dan Pencekaman untuk Pemesinan 5-Sumbu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan dan verifikasi pencekaman benda kerja untuk menjaga akses pahat, ketepatan posisi, serta kekakuan selama pemesinan 5-sumbu tanpa membahas pemrograman lintasan pahat secara terperinci.</p>
  <details>
  <summary><h3>A. Ragum 5-sumbu berprofil rendah (self-centering vise) untuk akses penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah geometri rahang rendah dan pemusatan benda kerja agar pahat dapat menjangkau sisi benda kerja tanpa terhalang ragum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perkiraan gaya jepit dari torsi pengencangan dan mengidentifikasi kebutuhan pemeriksaan akses pahat pada sedikitnya dua sisi benda kerja.</p>
  <h4>Poin bahasan</h4><p>Ragum self-centering menggerakkan kedua rahang menuju pusat secara bersamaan, sedangkan profil rendah mengurangi tinggi penghalang di sekitar benda kerja. Periksa jangkauan pahat dan holder terhadap rahang pada setiap orientasi pemesinan sebelum memulai pemotongan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah torsi pengencangan dalam N·m, K adalah faktor nut, d adalah diameter nominal sekrup dalam m, dan F adalah perkiraan gaya aksial sekrup dalam N; nilai K harus ditetapkan dari spesifikasi atau kondisi pelumasan sambungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = T/(K·d). Langkah 1: tentukan T, K, dan d dari data pengencangan. Langkah 2: hitung F dan bandingkan dengan batas ragum serta kebutuhan gaya jepit proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Sekrup berdiameter 0,012 m dikencangkan pada 20 N·m dengan K = 0,20, sehingga F = 20/(0,20·0,012) = 8.333 N. Jawaban: perkiraan gaya aksial sekrup 8,33 kN; latihan: hitung F untuk T = 24 N·m dengan K dan d yang sama (Jawaban: 10.000 N).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada pemilihan ragum, akses fisik, dan perkiraan gaya jepit; simulasi lintasan 2,5D/3D dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pemilihan perangkat sebelum subbab B membahas pergantian palet dengan sistem zero-point clamping.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua rahang selalu menjamin pemusatan presisi tanpa memeriksa serpihan, keausan rahang, dan kebersihan bidang kontak.</p>
  </details>
  <details>
  <summary><h3>B. Sistem zero-point clamping untuk pergantian palet di bawah 2 menit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun urutan pelepasan, pembersihan, pemasangan, dan verifikasi palet agar waktu pergantian terukur di bawah 120 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung total waktu pergantian dari durasi tiap langkah dan menentukan apakah hasilnya memenuhi batas 120 detik.</p>
  <h4>Poin bahasan</h4><p>Sistem zero-point menggunakan datum dan elemen pengunci berulang untuk memasang palet pada posisi yang telah ditentukan, tetapi kebersihan bidang duduk tetap menentukan pengulangan posisi. Waktu pergantian harus dihitung dari seluruh langkah operator dan mesin, termasuk pemeriksaan penguncian sebelum siklus dimulai (Groover, 2020, Ch. 26).</p>
  <h4>Definisi &amp; notasi</h4><p>t_g adalah waktu pergantian total dalam s, t_i adalah durasi langkah ke-i dalam s, dan batas target pergantian adalah 120 s; pengulangan posisi dinyatakan sebagai deviasi posisi dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_g = Σt_i. Langkah 1: catat durasi tiap langkah pergantian dalam s. Langkah 2: jumlahkan durasi dan bandingkan t_g dengan 120 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelepasan palet 18 s, pembersihan 24 s, pemasangan 32 s, dan verifikasi penguncian 20 s menghasilkan t_g = 18 + 24 + 32 + 20 = 94 s. Jawaban: target tercapai dengan sisa 26 s; latihan: jika pembersihan bertambah menjadi 50 s, hitung waktu total (Jawaban: 120 s, tepat pada batas).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas urutan kerja dan pengukuran waktu pergantian, bukan pemrograman otomatis PLC atau kode M yang dirujuk ke Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A tentang ragum dan mendahului subbab C tentang pencekaman dovetail pada benda kerja.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pencatatan waktu saat palet terpasang tanpa memasukkan waktu pembersihan dan verifikasi penguncian.</p>
  </details>
  <details>
  <summary><h3>C. Dovetail clamping dengan material cekam minimal di dasar benda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan sisa ketebalan material di bawah alur dovetail agar bidang cekam kecil tetap dapat menahan benda kerja dengan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ketebalan material tersisa dari tinggi benda kerja dan kedalaman alur serta membandingkannya dengan batas minimum proses yang telah divalidasi.</p>
  <h4>Poin bahasan</h4><p>Pencekaman dovetail memanfaatkan bidang miring untuk mengunci benda kerja dengan bidang cekam yang kecil, sehingga dimensi alur dan sisa material dasar harus dikendalikan. Nilai ketebalan minimum tidak boleh ditetapkan hanya dari geometri, melainkan perlu diperiksa terhadap material, gaya potong, dan spesifikasi pencekam (Kalpakjian &amp; Schmid, 2023, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>H adalah tinggi benda kerja sebelum pembuatan alur dalam mm, d adalah kedalaman alur dovetail dalam mm, dan t_r adalah ketebalan material tersisa di dasar dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_r = H - d. Langkah 1: ukur H dan tetapkan d berdasarkan geometri pencekam. Langkah 2: hitung t_r dan pastikan nilainya tidak kurang dari batas minimum yang disetujui untuk material serta beban proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Benda kerja memiliki H = 32 mm dan alur direncanakan sedalam d = 27 mm, sehingga t_r = 32 - 27 = 5 mm. Jawaban: tersisa 5 mm di dasar dan kelayakannya tetap harus diverifikasi terhadap batas pencekam serta gaya proses; latihan: hitung sisa untuk H = 30 mm dan d = 24 mm (Jawaban: 6 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas geometri pencekaman dan sisa material dasar, sedangkan strategi pembuatan alur dalam model serta lintasan pahat dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab B dan mendahului subbab D tentang pemeriksaan jarak bebas pada orientasi meja putar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sisa dasar 5 mm aman untuk semua material tanpa memeriksa batas pencekam, gaya potong, dan risiko deformasi.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan jarak bebas antara holder dan meja putar pada sudut ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung jarak bebas minimum antara selubung holder dan komponen meja putar pada orientasi 5-sumbu yang paling berisiko tabrakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak antarpusat dari koordinat dan mengurangi jumlah jari-jari selubung untuk memperoleh jarak bebas bertanda dalam mm.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan tabrakan perlu menggunakan selubung geometri holder dan komponen meja putar pada orientasi mesin yang benar, bukan hanya panjang pahat nominal. Jarak bebas negatif menunjukkan tumpang tindih geometri dan mengharuskan perubahan orientasi, holder, atau perlengkapan sebelum pemesinan (Smid, 2007, Ch. 12).</p>
  <h4>Definisi &amp; notasi</h4><p>x dan y adalah selisih koordinat antarpusat dalam mm, D adalah jarak antarpusat dalam mm, R_h adalah jari-jari selubung holder dalam mm, R_m adalah jari-jari selubung komponen meja putar dalam mm, dan c adalah jarak bebas dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>D = √(x² + y²); c = D - (R_h + R_m). Langkah 1: tentukan koordinat relatif dan jari-jari selubung pada orientasi ekstrem. Langkah 2: hitung c dan perlakukan c ≤ 0 sebagai indikasi tumpang tindih yang harus ditangani.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu orientasi, x = 92 mm dan y = 69 mm, sehingga D = √(92² + 69²) = 115 mm. Dengan R_h = 22 mm dan R_m = 80 mm, c = 115 - (22 + 80) = 13 mm; Jawaban: jarak bebas geometris 13 mm; latihan: jika R_m bertambah menjadi 90 mm, hitung c (Jawaban: 3 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perhitungan pada selubung geometri statis dan tidak menggantikan simulasi kinematika mesin pada Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab C dan mendahului subbab E tentang gaya potong, kekakuan, dan getaran.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari benda saja tanpa memasukkan jari-jari maksimum holder atau tonjolan meja putar pada orientasi yang diperiksa.</p>
  </details>
  <details>
  <summary><h3>E. Analisis gaya potong dan kekakuan penjepitan terhadap getaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkirakan defleksi akibat gaya potong melalui kekakuan sistem penjepitan dan menilai risikonya terhadap kestabilan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung defleksi statis dari gaya potong dan kekakuan penjepitan serta membandingkannya dengan batas defleksi yang ditetapkan proses.</p>
  <h4>Poin bahasan</h4><p>Defleksi meningkat ketika gaya potong bertambah atau kekakuan benda kerja, ragum, dan sambungan berkurang, sehingga pemeriksaan harus mencakup seluruh jalur beban. Model defleksi statis membantu penyaringan awal, tetapi gejala getaran juga dipengaruhi dinamika mesin, pahat, dan kondisi pemotongan (Kalpakjian &amp; Schmid, 2023, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>F_c adalah gaya potong dalam N, k adalah kekakuan efektif penjepitan dalam N/µm, dan δ adalah defleksi statis dalam µm; batas δ_max harus ditentukan dari toleransi serta kebutuhan proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ = F_c/k. Langkah 1: peroleh F_c dan k dari data proses atau pengukuran sistem terpasang. Langkah 2: hitung δ lalu bandingkan dengan δ_max yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika F_c = 1.200 N dan k = 60 N/µm, maka δ = 1.200/60 = 20 µm. Jawaban: defleksi statis diperkirakan 20 µm dan memenuhi batas contoh δ_max = 25 µm; latihan: hitung δ untuk F_c = 1.500 N dengan k yang sama (Jawaban: 25 µm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan model defleksi statis untuk penilaian awal dan tidak membahas optimasi parameter potong atau pemodelan dinamis yang dirujuk ke Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian setelah subbab D dengan menghubungkan gaya potong pada benda kerja terhadap kekakuan pencekam.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan defleksi hasil hitung dengan toleransi tanpa memasukkan kelenturan rahang, sambungan, dan kontak benda kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pahat dan Holder Khusus Multi-Sumbu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan geometri pahat dan holder multi-sumbu, pengaruh orientasi serta kecepatan potong, dan pemeriksaan tabrakan berbasis model 3D tanpa membahas pemrograman lintasan secara rinci.</p>
  <details>
  <summary><h3>A. Keunggulan shrink-fit dan hydraulic chuck ramping untuk jangkauan dalam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan bentuk holder ramping dan cara penjepitannya saat mencapai fitur dalam dengan ruang bebas terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio L/D dari panjang overhang dan diameter pahat untuk mengevaluasi dua konfigurasi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Holder shrink-fit menjepit shank melalui interferensi termal, sedangkan hydraulic chuck memakai tekanan fluida untuk menjepit shank dan dapat menyediakan hidung holder yang ramping. Keduanya harus dipilih berdasarkan batas diameter hidung, runout, panjang overhang, dan rekomendasi pabrikan, bukan asumsi bahwa salah satunya selalu lebih kaku (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah panjang overhang bebas dari muka holder ke ujung pahat, dalam mm; D adalah diameter shank atau pahat yang dipakai sebagai acuan, dalam mm; rasio L/D tidak berdimensi; runout radial dinyatakan dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio kelangsingan: λ = L/D. Langkah 1: ukur L dari muka holder ke ujung pahat dan tetapkan D yang menjadi acuan. Langkah 2: bagi L dengan D dan bandingkan hasilnya dengan batas pabrikan pahat serta holder.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat berdiameter 12 mm dengan overhang 60 mm memiliki λ = 60/12 = 5. Holder lain memungkinkan overhang 48 mm dengan pahat sama, sehingga λ = 48/12 = 4. Jawaban: konfigurasi kedua memiliki rasio L/D lebih rendah. Latihan: hitung λ untuk L = 72 mm dan D = 12 mm (Jawaban: 6).</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada pemilihan dan pengukuran konfigurasi penjepitan; parameter penjepitan dan batas putaran tetap mengikuti data pabrikan, bukan Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pemilihan holder sebelum geometri pahat khusus pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengukur overhang dari ujung holder, bukan dari muka holder, menghasilkan rasio L/D yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan pahat tapered ball nose dan lollipop/circle-segment</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kecocokan geometri pahat terhadap dinding miring, undercut, dan permukaan bentuk bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung lebar geometri segmen lingkaran dari jari-jari dan tinggi segmen untuk memeriksa kecocokan pahat pada fitur yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Pahat tapered ball nose menggabungkan ujung bola dan badan tirus untuk memberi ruang bebas lebih besar pada fitur dalam, sedangkan pahat lollipop memiliki kepala bulat yang dapat menjangkau undercut. Pahat circle-segment memakai profil lengkung dengan radius efektif besar untuk mengurangi tinggi cusp pada kondisi lintasan tertentu, tetapi batas orientasi dan geometri harus diperiksa dari model serta data pabrikan (Smid, 2007, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jari-jari segmen lingkaran, h adalah tinggi segmen dari tali busur ke puncak, dan w adalah lebar tali busur, semuanya dalam mm; undercut adalah fitur yang tidak dapat dijangkau dari arah tegak lurus permukaan terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lebar tali busur: w = 2√(2Rh − h²). Langkah 1: tentukan R dan h dari profil yang akan diperiksa. Langkah 2: substitusikan nilainya untuk memperoleh w dan bandingkan dengan lebar fitur yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk profil segmen dengan R = 10 mm dan h = 1 mm, w = 2√(2 × 10 × 1 − 1²) = 2√19 = 8,72 mm. Jawaban: lebar tali busurnya sekitar 8,72 mm. Latihan: hitung w untuk R = 8 mm dan h = 1 mm (Jawaban: 7,75 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas geometri dan pemilihan pahat, bukan strategi pembangkitan lintasan kompleks dalam perangkat lunak CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pemilihan holder pada Subbab A dan menyediakan geometri pahat untuk pembahasan orientasi pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memilih lollipop hanya berdasarkan diameter kepala tanpa memeriksa diameter leher dapat menyebabkan leher pahat tidak muat pada bukaan fitur.</p>
  </details>
  <details>
  <summary><h3>C. Pengurangan rasio L/D (overhang) berkat kemiringan sumbu pahat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggunaan kemiringan sumbu untuk memperoleh ruang bebas dan memungkinkan pengaturan overhang yang lebih pendek pada titik kontak yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan rasio L/D dari dua konfigurasi kemiringan dan overhang yang ditetapkan pada kasus permesinan.</p>
  <h4>Poin bahasan</h4><p>Kemiringan sumbu pahat dapat memberi ruang bebas terhadap dinding sehingga holder dapat didekatkan ke benda kerja dan overhang dapat dikurangi jika geometri setelan memungkinkan. Kemiringan sendiri tidak mengubah diameter pahat atau menjamin kekakuan lebih tinggi; hasilnya harus dinilai dari panjang overhang aktual, arah gaya potong, serta risiko kontak holder dengan benda kerja (Kalpakjian &amp; Schmid, 2023, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>θ adalah sudut sumbu pahat terhadap arah acuan yang dinyatakan dalam derajat; L adalah overhang aktual dalam mm; D adalah diameter acuan dalam mm; λ = L/D adalah rasio kelangsingan tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>λ = L/D. Langkah 1: ukur L aktual setelah menetapkan sudut θ dan memastikan ruang bebas. Langkah 2: hitung λ dan bandingkan dengan konfigurasi awal; jangan menganggap proyeksi panjang sebagai overhang aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat D = 10 mm pada konfigurasi awal memiliki L = 80 mm, sehingga λ = 8. Setelah sumbu dimiringkan dan holder dapat didekatkan, overhang terukur menjadi 65 mm, sehingga λ = 65/10 = 6,5. Jawaban: rasio turun 1,5 atau 18,75% terhadap nilai awal. Latihan: untuk D = 12 mm dan L = 72 mm, hitung λ (Jawaban: 6).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dibatasi pada geometri overhang dan rasio L/D; penentuan sudut serta gerak sumbu mesin berada di luar cakupan Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai konsep holder Subbab A dan menjadi masukan bagi penentuan kondisi potong pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kemiringan sumbu otomatis memperpendek overhang tanpa mengukur ulang jarak dari muka holder ke ujung pahat adalah kesalahan evaluasi geometri.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kecepatan potong efektif pada titik kontak bola (effective D)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada diameter efektif di titik kontak pahat bola dan akibatnya terhadap kecepatan potong lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung diameter efektif dan kecepatan potong pada sudut kontak serta putaran spindle yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada pahat bola, diameter efektif di titik kontak bergantung pada sudut kontak, sehingga kecepatan potong lokal dapat jauh lebih rendah daripada nilai yang dihitung memakai diameter nominal. Dengan sudut α diukur dari sumbu pahat, diameter efektif adalah D_eff = D sin α dan kecepatan potong lokal dihitung dari diameter tersebut (Groover, 2020, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah diameter nominal pahat bola dalam mm; α adalah sudut kontak dari sumbu pahat dalam derajat; D_eff adalah diameter efektif pada titik kontak dalam mm; n adalah putaran spindle dalam putaran per menit; V_c adalah kecepatan potong dalam m/min.</p>
  <h4>Rumus &amp; prosedur</h4><p>D_eff = D sin α; V_c = πD_eff n/1000. Langkah 1: hitung D_eff menggunakan sudut kontak. Langkah 2: masukkan D_eff dan n ke persamaan kecepatan potong dengan faktor konversi 1000 mm per m.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat bola D = 10 mm bekerja pada α = 30° dan n = 6000 putaran/menit. D_eff = 10 sin 30° = 5 mm; V_c = π × 5 × 6000/1000 = 94,25 m/min. Jawaban: diameter efektif 5 mm dan kecepatan potong lokal sekitar 94,25 m/min. Latihan: untuk D = 12 mm dan α = 30°, tentukan D_eff (Jawaban: 6 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mengasumsikan kontak geometris ideal pada pahat bola dan tidak menggantikan rekomendasi putaran, umpan, atau batas mesin dari pabrikan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti penetapan orientasi pada Subbab C dan memakai geometri pahat yang diperkenalkan pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memakai diameter nominal penuh saat titik kontak berada dekat ujung bola akan melebihkan perkiraan kecepatan potong lokal.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan tabrakan shank dan holder dengan pemodelan 3D akurat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan tabrakan antara benda kerja, shank, dan holder menggunakan model geometri yang mewakili konfigurasi aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan jarak bebas minimum dari model 3D dan membandingkannya dengan margin aman yang ditetapkan pada kasus.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan tabrakan harus mencakup badan pahat, shank, holder, benda kerja, dan orientasi sumbu sepanjang lintasan, bukan hanya ujung pahat. Model harus memakai dimensi aktual termasuk panjang dan diameter holder, stok benda kerja, serta sistem koordinat yang selaras agar hasil simulasi tidak memberi ruang bebas semu (Smid, 2007, Ch. 12).</p>
  <h4>Definisi &amp; notasi</h4><p>c adalah jarak bebas minimum antara geometri holder atau shank dan benda kerja, dalam mm; c_min adalah margin minimum yang disyaratkan, dalam mm; tabrakan terjadi bila c ≤ 0 mm; jarak bebas aman mensyaratkan c di atas c_min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin jarak bebas: m = c − c_min. Langkah 1: ukur c minimum dari simulasi 3D sepanjang lintasan dengan model geometri aktual. Langkah 2: hitung m dan terima konfigurasi hanya bila m di atas 0 serta tidak ada tabrakan pada bagian lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi menunjukkan c = 2,4 mm dan margin desain c_min = 1,0 mm. Maka m = 2,4 − 1,0 = 1,4 mm. Jawaban: konfigurasi memenuhi margin yang ditetapkan sebesar 1,4 mm. Latihan: jika c = 0,8 mm dengan c_min = 1,0 mm, tentukan m (Jawaban: −0,2 mm, konfigurasi tidak memenuhi margin).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan pemeriksaan geometri dan jarak bebas, bukan prosedur pascaproses atau verifikasi kode mesin dalam Buku 78 G-code manual maupun pemodelan lintasan dalam Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 9 dengan memeriksa konfigurasi holder, pahat, orientasi, dan kontak yang dibahas pada Subbab A sampai D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan model holder yang lebih pendek atau lebih kecil daripada komponen aktual dapat membuat simulasi menyatakan aman pada lintasan yang sebenarnya bertabrakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Post-Processor dan Simulasi Mesin Penuh (Digital Twin)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas verifikasi lintasan lima sumbu dan turn-mill berdasarkan gerak mesin serta kode NC hasil post-processor, tanpa menggantikan prosedur keselamatan dan validasi pabrikan.</p>
  <details>
  <summary><h3>A. Mengapa simulasi stock saja (Buku 79) tidak cukup pada 5-sumbu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan antara pemeriksaan bentuk akhir benda kerja dan pemeriksaan gerak seluruh komponen mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyebutkan sedikitnya tiga risiko tabrakan atau pelanggaran gerak yang tidak terdeteksi oleh simulasi stock saja.</p>
  <h4>Poin bahasan</h4><p>Simulasi stock memperkirakan material terpotong, tetapi tidak dengan sendirinya memeriksa tabrakan kepala, meja, pemegang pahat, klem, atau benda kerja. Pada lima sumbu, orientasi pahat dan gerak sumbu rotasi dapat mengubah jarak bebas meskipun bentuk stock tampak benar (Smid, 2007, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Stock ialah material awal atau sisa; clearance ialah jarak bebas minimum dalam mm; tabrakan ialah interferensi geometris antara komponen mesin, alat, benda kerja, atau perlengkapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Clearance minimum: c_min = min(d_i), dengan d_i jarak antara pasangan permukaan yang diperiksa, satuan mm. Langkah 1: tentukan pasangan komponen kritis dan lintasan geraknya. Langkah 2: hitung atau ukur d_i sepanjang lintasan dan tandai c_min yang di bawah batas aman proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu posisi, jarak kepala ke klem 8 mm, pemegang ke benda kerja 3 mm, dan meja ke kepala 12 mm, sehingga c_min = min(8, 3, 12) = 3 mm. Jawaban: pasangan pemegang dan benda kerja memiliki clearance terkecil; latihan: jika jarak baru 8, 5, dan 12 mm, tentukan c_min. Jawaban: 5 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan alasan kebutuhan simulasi mesin penuh dan tidak mengajarkan pembuatan geometri stock atau lintasan CAM 2,5D/3D dari Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka Bab 10 dan dilanjutkan oleh B tentang pemodelan kinematika mesin lengkap.</p>
  <h4>Kesalahan umum</h4><p>Menganggap stock yang tidak bertabrakan berarti pemegang pahat dan klem juga bebas tabrakan.</p>
  </details>
  <details>
  <summary><h3>B. Pemodelan kinematika mesin lengkap: meja, kepala, klem, batas sumbu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada representasi hubungan gerak meja, kepala, perlengkapan, dan batas perjalanan sumbu dalam simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun daftar komponen dan batas sumbu yang diperlukan untuk memeriksa satu konfigurasi mesin lima sumbu.</p>
  <h4>Poin bahasan</h4><p>Model kinematika harus mengikuti susunan sumbu mesin, titik pivot, offset, orientasi meja atau kepala, serta geometri klem dan pemegang. Perubahan urutan rotasi atau titik pivot dapat menghasilkan posisi ujung pahat yang berbeda dari posisi yang diperintahkan (Groover, 2020, Ch. 13).</p>
  <h4>Definisi &amp; notasi</h4><p>T ialah transformasi homogen 4×4; p ialah posisi dalam koordinat mesin, mm; R ialah matriks rotasi; q ialah vektor posisi sumbu linear dalam mm dan sudut dalam derajat; batas sumbu ialah rentang gerak yang ditetapkan pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi berantai: T_tip = T_base T_linear T_rotary T_tool. Langkah 1: masukkan urutan sumbu, pivot, dan offset sesuai konfigurasi mesin. Langkah 2: hitung posisi ujung pahat dan periksa setiap komponen q terhadap rentang sumbu mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sumbu linear X berada pada 120 mm dengan batas 0 sampai 500 mm, dan A berada pada 35° dengan batas -110° sampai 110°, kedua koordinat berada dalam batas karena 0 ≤ 120 ≤ 500 dan -110 ≤ 35 ≤ 110. Jawaban: konfigurasi lolos pemeriksaan rentang tersebut; latihan: apakah A = 115° lolos? Jawaban: tidak, melampaui batas 110° sebesar 5°.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas model dan batas mesin, bukan penyusunan sintaks G-code manual dalam Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A dan menjadi dasar pemeriksaan kode NC aktual pada C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan batas sudut kepala sebagai batas meja pada model sehingga hasil pemeriksaan rentang sumbu keliru.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi kode G aktual hasil post-processor (NC code simulation)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan lintasan yang benar-benar dibentuk oleh kode NC hasil post-processor, bukan hanya lintasan CAM sebelum diposting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa konsistensi satu berkas NC terhadap konfigurasi mesin, post-processor, offset, dan hasil simulasi.</p>
  <h4>Poin bahasan</h4><p>Simulasi kode NC harus memakai konfigurasi mesin dan post-processor yang sesuai karena interpretasi koordinat, kompensasi, dan perintah rotasi bergantung pada kontrol serta kinematika mesin. Bandingkan lintasan, orientasi pahat, dan posisi sumbu hasil simulasi dengan keluaran CAM sebelum berkas dirilis (Smid, 2007, Ch. 16).</p>
  <h4>Definisi &amp; notasi</h4><p>NC ialah berkas kendali numerik; post-processor ialah perangkat yang menerjemahkan lintasan CAM ke kode kontrol tertentu; offset ialah koreksi koordinat atau panjang alat; feed ialah laju pemakanan dalam mm/min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat posisi: e_p = √[(X_NC-X_ref)²+(Y_NC-Y_ref)²+(Z_NC-Z_ref)²], satuan mm. Langkah 1: simulasikan berkas NC dengan model kontrol dan mesin yang tepat. Langkah 2: bandingkan titik pemeriksaan dengan referensi CAM dan investigasi bila e_p melampaui toleransi proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada titik uji, posisi referensi (100, 20, 30) mm dan hasil simulasi NC (100, 20,2, 30) mm, sehingga e_p = √(0²+0,2²+0²) = 0,2 mm. Jawaban: galat 0,2 mm; latihan: hitung galat bila selisih X 0,3 mm dan Y serta Z nol. Jawaban: 0,3 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memverifikasi keluaran post-processor dan tidak mengajarkan pemrograman blok G-code manual yang dicakup Buku 78.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pemodelan mesin pada B dan dilanjutkan oleh D tentang limit rotasi serta rewind.</p>
  <h4>Kesalahan umum</h4><p>Mensimulasikan berkas NC dengan konfigurasi kontrol atau post-processor yang berbeda dari mesin tujuan.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan limit rotasi, rewind sumbu C, dan kecepatan sudut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan cabang sudut yang dapat dicapai dan pengelolaan gerak rotasi kontinu atau rewind sumbu C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kecepatan sudut dari laju putar dan mengenali kapan posisi rotasi melampaui batas sumbu.</p>
  <h4>Poin bahasan</h4><p>Sudut ekuivalen secara geometris belum tentu setara secara kinematik karena limit sumbu, kabel, selang, dan strategi rewind membatasi lintasan yang dapat dijalankan. Kecepatan sudut harus diperiksa terhadap kemampuan sumbu dan kontrol, terutama ketika gerak rotasi berlangsung bersamaan dengan pemakanan (Kalpakjian &amp; Schmid, 2023, Ch. 23).</p>
  <h4>Definisi &amp; notasi</h4><p>C ialah koordinat rotasi sumbu C dalam derajat; n ialah putaran per menit (rpm); ω ialah kecepatan sudut dalam rad/s; rewind ialah gerak pengembalian atau pemilihan ulang posisi rotasi sesuai strategi kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan sudut: ω = 2πn/60. Langkah 1: ubah n ke ω dalam rad/s dan bandingkan dengan batas sumbu yang ditetapkan pabrikan. Langkah 2: telusuri posisi C terhadap limit dan pastikan strategi rewind tidak menyebabkan gerak tak terduga atau hilangnya sinkronisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 120 rpm, ω = 2π(120)/60 = 4π rad/s ≈ 12,57 rad/s. Jika posisi C bergerak dari 350° ke 370° dan batasnya 360°, lintasan langsung melampaui batas; Jawaban: perlu strategi rotasi atau rewind yang disetujui mesin; latihan: hitung ω pada 60 rpm. Jawaban: 2π rad/s ≈ 6,28 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemeriksaan rotasi dan rewind pada simulasi, bukan prosedur penyetelan parameter kontrol khusus merek mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti verifikasi kode NC pada C dan mendahului uji aman di mesin nyata pada E.</p>
  <h4>Kesalahan umum</h4><p>Memerintahkan sumbu C melewati limit karena menganggap sudut 370° otomatis akan dinormalisasi kontrol menjadi 10°.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur uji aman di mesin nyata sebelum produksi perdana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tahapan verifikasi terkendali di mesin setelah simulasi kode NC dinyatakan lolos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan uji perdana yang mencakup pemeriksaan berkas, kesiapan mesin, gerak tanpa potong, dan penghentian bila kondisi menyimpang.</p>
  <h4>Poin bahasan</h4><p>Uji perdana dilakukan setelah pemeriksaan program, pemasangan alat dan benda kerja, serta validasi offset, dengan mode dan laju uji yang mengikuti prosedur pabrikan serta aturan fasilitas. Operator harus siap menghentikan siklus jika posisi aktual, suara, getaran, atau clearance berbeda dari hasil verifikasi (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Dry run ialah menjalankan program tanpa pemotongan sesuai prosedur mesin; single block ialah eksekusi satu blok per langkah; feed override ialah pengaturan persentase laju pemakanan; E-stop ialah penghentian darurat mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persentase selisih posisi: e% = |x_aktual-x_acuan|/|x_acuan| × 100%. Langkah 1: periksa identitas program, alat, benda kerja, offset, klem, dan kondisi keselamatan sebelum siklus. Langkah 2: lakukan uji tanpa potong atau single block sesuai prosedur lokal, amati gerak dan clearance, lalu hentikan bila ada penyimpangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Posisi sumbu yang diharapkan 200 mm dan hasil pemeriksaan 199 mm memberi e% = |199-200|/200 × 100% = 0,5%. Jawaban: selisihnya 0,5%, tetapi penerimaan tetap mengikuti toleransi fasilitas dan mesin; latihan: hitung e% bila aktual 198 mm. Jawaban: 1%.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada verifikasi aman sebelum produksi dan tidak menggantikan pelatihan operator, penilaian risiko, atau instruksi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 10 setelah A sampai D membangun dasar simulasi dan verifikasi digital.</p>
  <h4>Kesalahan umum</h4><p>Memulai pemotongan penuh sebelum memastikan offset, penjepitan, dan lintasan aktual sesuai hasil simulasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kalibrasi Kinematika dan Verifikasi Akurasi 5-Sumbu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran, penentuan, kompensasi, dan verifikasi kesalahan kinematika 5-sumbu tanpa menggantikan prosedur keselamatan mesin atau spesifikasi pabrikan.</p>
  <details>
  <summary><h3>A. Pengujian bola pengukur (ballbar) dan probe R-Test</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemakaian ballbar dan R-Test untuk mengukur deviasi lintasan serta perubahan posisi titik referensi saat sumbu rotasi bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung deviasi radial dari data pengukuran dan memilih instrumen yang sesuai untuk pemeriksaan lintasan atau pusat rotasi.</p>
  <h4>Poin bahasan</h4><p>Ballbar membandingkan perubahan jarak antara dua titik selama lintasan uji, sedangkan R-Test mengukur perpindahan relatif bola ukur terhadap probe pada beberapa orientasi sumbu rotasi. Pasang instrumen sesuai petunjuk pabrikan, gunakan prosedur uji yang terdokumentasi, dan bandingkan hasil hanya dengan batas penerimaan yang berlaku (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>L ialah panjang nominal ballbar dalam mm; Lm ialah panjang terukur dalam mm; ΔL ialah deviasi panjang dalam mm; R-Test ialah pengujian perpindahan relatif dengan bola ukur dan beberapa sensor probe.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔL = Lm − L. Langkah 1: pasang dan nolkan alat sesuai petunjuk pabrikan. Langkah 2: jalankan lintasan uji, catat Lm, lalu hitung ΔL.</p>
  <h4>Contoh &amp; latihan</h4><p>Ballbar bernilai nominal 100,000 mm menunjukkan 100,018 mm, sehingga ΔL = 100,018 − 100,000 = +0,018 mm. Latihan: jika Lm = 99,992 mm, tentukan ΔL (Jawaban: −0,008 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan toleransi penerimaan universal dan tidak membahas pemrograman lintasan rinci dalam Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pengukuran untuk subbab B tentang kesalahan pusat putar dan mendahului subbab C tentang kompensasinya.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemanasan alat ukur dan mesin dapat membuat perubahan termal terbaca sebagai kesalahan kinematika.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran kesalahan pusat putar (pivot offset error)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada selisih antara pusat rotasi efektif mesin dan pusat rotasi yang digunakan dalam model kinematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung komponen kesalahan pusat putar dari koordinat hasil pengukuran dan membedakannya dari deviasi lintasan umum.</p>
  <h4>Poin bahasan</h4><p>Pusat rotasi efektif dapat ditentukan dari pengukuran posisi artefak pada beberapa orientasi sumbu, dengan konfigurasi dan datum yang konsisten. Catat komponen kesalahan beserta orientasi, temperatur, dan kondisi penjepitan agar hasil dapat diulang (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>p ialah vektor pusat rotasi terukur dalam mm; p0 ialah vektor pusat rotasi acuan dalam mm; e ialah vektor kesalahan pusat putar dalam mm; x, y, z ialah koordinat Kartesius mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>e = p − p0; |e| = √(ex² + ey² + ez²). Langkah 1: ukur koordinat pusat efektif p terhadap datum acuan. Langkah 2: kurangi setiap komponennya dengan p0 dan hitung magnitudo |e|.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika p0 = (0,000; 0,000; 0,000) mm dan p = (0,030; −0,040; 0,000) mm, maka e = (0,030; −0,040; 0,000) mm dan |e| = √(0,030² + 0,040²) = 0,050 mm. Latihan: untuk e = (0,060; 0,080; 0,000) mm, hitung |e| (Jawaban: 0,100 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penentuan geometris kesalahan dan tidak menetapkan nilai kompensasi yang aman tanpa konfirmasi dokumentasi kontroler.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A dan menyediakan nilai masukan bagi prosedur kompensasi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur datum benda kerja dengan datum mesin menyebabkan vektor kesalahan pusat putar bergeser dan hasil kompensasi keliru.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur kompensasi otomatis titik pusat rotasi pada kontroler</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan alur validasi dan penerapan nilai pusat rotasi melalui fungsi kalibrasi yang disediakan kontroler mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan pemeriksaan sebelum dan sesudah pembaruan parameter kompensasi tanpa mengubah parameter di luar prosedur resmi.</p>
  <h4>Poin bahasan</h4><p>Simpan cadangan parameter, jalankan siklus pengukuran yang disediakan pabrikan, periksa hasil sebelum diterapkan, lalu verifikasi ulang dengan pengukuran independen. Nama menu, metode pembaruan, dan kebutuhan restart berbeda menurut kontroler, sehingga ikuti manual mesin dan jangan menyalin parameter dari mesin lain (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>pbaru ialah vektor pusat rotasi hasil kalibrasi dalam mm; plama ialah vektor sebelum kalibrasi dalam mm; Δp ialah perubahan parameter dalam mm; kompensasi otomatis ialah pembaruan parameter melalui prosedur kontroler yang terdokumentasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δp = pbaru − plama. Langkah 1: cadangkan parameter dan rekam plama, lalu jalankan siklus kalibrasi resmi. Langkah 2: tinjau pbaru, hitung Δp, terapkan hanya setelah disetujui, kemudian ulangi uji verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika plama = (0,020; −0,010; 0,000) mm dan hasil kalibrasi pbaru = (0,030; −0,006; 0,002) mm, maka Δp = (0,010; 0,004; 0,002) mm. Latihan: hitung Δp untuk plama = (0,010; 0,000; 0,000) mm dan pbaru = (0,012; −0,003; 0,000) mm (Jawaban: (0,002; −0,003; 0,000) mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan urutan tombol atau format parameter khusus kontroler; rujuk manual kontroler, bukan Buku 78 G-code manual sebagai pengganti dokumentasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan hasil subbab B dan mendahului validasi pemotongan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan parameter tanpa mencatat nilai lama dan tanpa uji ulang membuat perubahan kompensasi tidak dapat ditelusuri atau divalidasi.</p>
  </details>
  <details>
  <summary><h3>D. Pemotongan kupon uji standar NAS 979 (cone frustum)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan penggunaan kupon berbentuk kerucut terpancung sebagai pemeriksaan pemotongan simultan 5-sumbu dengan geometri dan kondisi uji terdokumentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sudut sisi kerucut terpancung dari ukuran kupon dan menyusun pemeriksaan hasil ukur terhadap gambar uji yang berlaku.</p>
  <h4>Poin bahasan</h4><p>Kupon uji harus dibuat mengikuti geometri, kondisi pemotongan, dan metode evaluasi yang ditetapkan dokumen atau spesifikasi uji yang digunakan, bukan dimensi yang diasumsikan. Ukur diameter, tinggi, dan penyimpangan bentuk dengan alat ukur terkalibrasi, lalu laporkan kondisi mesin dan strategi pemesinan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>D ialah diameter besar dan d ialah diameter kecil dalam mm; h ialah tinggi aksial dalam mm; α ialah sudut sisi terhadap sumbu dalam derajat; cone frustum ialah kerucut terpancung.</p>
  <h4>Rumus &amp; prosedur</h4><p>tan α = (D − d)/(2h). Langkah 1: ukur D, d, dan h pada kupon. Langkah 2: hitung α = arctan[(D − d)/(2h)] dan bandingkan geometri terukur dengan spesifikasi uji yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 80 mm, d = 40 mm, dan h = 60 mm, tan α = 40/120 = 0,3333, sehingga α ≈ 18,43°. Latihan: hitung α untuk D = 70 mm, d = 50 mm, h = 40 mm (Jawaban: α ≈ 14,04°).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menyatakan dimensi atau toleransi NAS 979 yang tidak dicantumkan dalam spesifikasi uji resmi dan tidak membahas pembuatan geometri melalui Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti prosedur kompensasi pada subbab C dan hasilnya menjadi salah satu pemeriksaan pada jadwal subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu ukuran diameter cukup untuk menilai kupon dapat melewatkan kesalahan sudut, kebulatan, atau keselarasan sumbu.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal pengecekan rutin pasca benturan ringan atau perubahan suhu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan kerangka pemeriksaan bertingkat setelah kejadian yang berpotensi mengubah geometri atau kondisi termal mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun jadwal pemeriksaan berbasis kejadian dan merekam hasil sebelum mesin dilepas kembali untuk produksi.</p>
  <h4>Poin bahasan</h4><p>Setelah benturan ringan atau perubahan suhu signifikan, hentikan produksi bila ada indikasi kerusakan, periksa penjepitan dan kondisi alat, lalu lakukan pengukuran yang sepadan dengan risiko serta rekomendasi pabrikan. Tetapkan frekuensi pemeriksaan rutin berdasarkan stabilitas proses, riwayat hasil, dan persyaratan mutu, serta dokumentasikan nilai sebelum dan sesudah tindakan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>T ialah temperatur mesin atau ruang dalam °C; ΔT ialah perubahan temperatur dalam °C; t ialah waktu dalam jam; pemeriksaan pascakejadian ialah pemeriksaan tambahan setelah benturan atau perubahan kondisi termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT = Takhir − Tawal. Langkah 1: catat kejadian, temperatur, dan pemeriksaan awal sebelum melanjutkan operasi. Langkah 2: lakukan uji geometri yang ditetapkan, bandingkan hasil dengan batas penerimaan terdokumentasi, lalu catat keputusan pelepasan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Temperatur ruang berubah dari 20 °C menjadi 26 °C, sehingga ΔT = 26 − 20 = 6 °C; jadwalkan pemeriksaan sesuai prosedur internal dan batas pabrikan, bukan berdasarkan ambang universal. Latihan: jika suhu berubah dari 22 °C menjadi 19 °C, hitung ΔT (Jawaban: −3 °C).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memberi kerangka penjadwalan dan tidak menetapkan ambang benturan atau perubahan suhu universal; frekuensi dan batas penerimaan harus mengikuti pabrikan serta sistem mutu fasilitas.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup bab dengan menggunakan metode ukur subbab A sampai D sebagai pemeriksaan pascakejadian.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan produksi hanya karena mesin tampak normal setelah benturan dapat melewatkan pergeseran datum atau kerusakan pada sistem ukur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Analisis Ekonomi dan Justifikasi Bisnis 5-Sumbu/Turn-Mill</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi analisis pada biaya, kapasitas, pengembalian investasi, dan risiko sumber daya manusia saat memilih antara mesin 3-sumbu, 5-sumbu, dan turn-mill, tanpa menggantikan penawaran vendor atau studi kelayakan perusahaan.</p>
  <details>
  <summary><h3>A. Perbandingan Investasi CapEx Mesin 3-Sumbu, 5-Sumbu, dan Turn-Mill</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan biaya akuisisi terpasang ketiga kelas mesin dengan memasukkan harga, instalasi, dan perlengkapan awal yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung total CapEx dan selisih investasi antarmesin dalam rupiah dari komponen biaya yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Gunakan biaya terpasang, bukan harga katalog saja, dengan memisahkan harga mesin, instalasi, pelatihan awal, dan perlengkapan khusus. Bandingkan konfigurasi serta lingkup pasokan yang setara sebelum menilai selisih investasi (Groover, 2020, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>CapEx = belanja modal awal (Rp); Cmesin = harga mesin (Rp); Cinstal = biaya instalasi (Rp); Cawal = pelatihan dan perlengkapan awal (Rp); Ctotal = total investasi terpasang (Rp).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ctotal = Cmesin + Cinstal + Cawal; ΔC = Ctotal,pilihan − Ctotal,acuan. Langkah 1: jumlahkan semua biaya awal untuk setiap alternatif. Langkah 2: kurangkan total alternatif acuan dari total pilihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: mesin 3-sumbu berharga Rp1,20 miliar, instalasi Rp120 juta, dan biaya awal Rp30 juta, sehingga totalnya Rp1,35 miliar; mesin 5-sumbu dengan komponen Rp2,40 miliar, Rp200 juta, dan Rp60 juta totalnya Rp2,66 miliar; turn-mill dengan komponen Rp3,60 miliar, Rp300 juta, dan Rp100 juta totalnya Rp4,00 miliar. Selisih 5-sumbu terhadap 3-sumbu adalah Rp1,31 miliar, sedangkan turn-mill terhadap 3-sumbu Rp2,65 miliar. Latihan: jika biaya awal 5-sumbu naik Rp40 juta, berapa total barunya? (Jawaban: Rp2,70 miliar.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menghitung biaya siklus hidup seperti energi, pemeliharaan, dan nilai residu, yang harus dianalisis terpisah.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar biaya tetap untuk subbab D dan berlanjut ke penghematan operasional pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga beli mesin tanpa menyetarakan cakupan instalasi dan perlengkapan dapat membuat selisih CapEx tampak lebih kecil daripada kenyataannya.</p>
  </details>
  <details>
  <summary><h3>B. Penghematan Biaya Tenaga Kerja, Fixture, dan Waktu Antre Antar Mesin</h3></summary>
  <p><strong>Catatan:</strong> Ukur penghematan batch dari pengurangan penanganan operator, jumlah fixture, serta perpindahan dan antrean antaroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung penghematan tenaga kerja dan fixture per batch serta menyatakan asumsi waktu proses secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Penggabungan operasi dapat mengurangi pemindahan benda kerja, pengulangan penjepitan, dan waktu tunggu, tetapi manfaatnya bergantung pada urutan proses serta kapasitas mesin. Hitung jam operator dan biaya fixture secara terpisah agar penghematan waktu antre tidak dihitung ganda sebagai jam kerja langsung (Groover, 2020, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>N = jumlah benda kerja (unit); tlama dan tbaru = jam tenaga kerja langsung per unit (jam/unit); S = jam persiapan per batch (jam); r = tarif tenaga kerja (Rp/jam); F = biaya fixture (Rp/batch); ΔT = waktu tenaga kerja yang dihemat (jam/batch).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT = [N × tlama + Slama] − [N × tbaru + Sbaru]; Hemat biaya = ΔT × r + Flama − Fbaru. Langkah 1: hitung jam kerja langsung dan persiapan untuk kedua alur. Langkah 2: kalikan selisih jam dengan tarif, lalu tambahkan selisih biaya fixture.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus batch 100 unit: alur lama memerlukan 0,18 jam tenaga kerja per unit dan 6 jam persiapan, sedangkan alur gabungan memerlukan 0,22 jam per unit dan 2 jam persiapan. Jam lama = 100 × 0,18 + 6 = 24 jam, jam baru = 100 × 0,22 + 2 = 24 jam, sehingga tidak ada penghematan jam kerja langsung; dengan tarif Rp120.000/jam, penghematan tenaga kerja adalah Rp0. Jika fixture lama berjumlah tiga dengan biaya total Rp54 juta dan fixture baru Rp25 juta, penghematan fixture Rp29 juta per batch. Latihan: bila fixture baru berbiaya Rp30 juta, berapa penghematan fixture? (Jawaban: Rp24 juta.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memodelkan kapasitas antrean dengan simulasi, dan tidak mencakup pemrograman jalur pahat yang dirujuk pada Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti perbandingan CapEx pada subbab A dan menyediakan masukan biaya operasional bagi subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh waktu antre sebagai jam tenaga kerja yang dihemat akan melebihkan manfaat jika operator tidak dibayar berdasarkan waktu tunggu atau dapat mengerjakan tugas lain.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Utilisasi Spindel dan Target Jam Jalan per Tahun</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan target jam spindel produktif tahunan dari kalender kerja, waktu terjadwal, dan asumsi utilisasi yang dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jam terjadwal, jam jalan target, dan persentase utilisasi spindel untuk satu mesin per tahun.</p>
  <h4>Poin bahasan</h4><p>Bedakan jam terjadwal dari jam spindel benar-benar memotong, karena pergantian alat, set-up, gangguan, dan waktu tanpa beban mengurangi jam produktif. Nyatakan definisi utilisasi yang dipakai dan gunakan periode pengukuran yang sama saat membandingkan mesin (Groover, 2020, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>D = hari kerja per tahun (hari/tahun); Q = jumlah shift per hari; H = jam per shift (jam/shift); U = utilisasi spindel (rasio atau persen); Hjadwal = jam terjadwal per tahun; Hjalan = jam spindel produktif per tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hjadwal = D × Q × H; Hjalan = Hjadwal × U. Langkah 1: hitung jam terjadwal dari kalender kerja dan shift. Langkah 2: kalikan dengan utilisasi sasaran untuk memperoleh target jam jalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pabrik beroperasi 250 hari per tahun, dua shift per hari, masing-masing 8 jam, dengan sasaran utilisasi spindel 70%. Hjadwal = 250 × 2 × 8 = 4.000 jam/tahun; Hjalan = 4.000 × 0,70 = 2.800 jam/tahun. Latihan: berapa target jam jalan pada utilisasi 75% dengan kalender yang sama? (Jawaban: 3.000 jam/tahun.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menghitung jam spindel agregat dan tidak meramalkan ketersediaan mesin melalui analisis keandalan atau data sensor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti analisis penghematan pada subbab B dan memberi kapasitas tahunan untuk perhitungan payback pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Membagi jam spindel produktif dengan jam kalender 8.760 jam, bukan jam terjadwal yang telah ditetapkan, menghasilkan persentase utilisasi yang tidak sebanding.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Break-Even Point dan Payback Period Berbasis Batch Part</h3></summary>
  <p><strong>Catatan:</strong> Tentukan jumlah batch atau unit yang diperlukan agar penghematan kumulatif menutup biaya tambahan investasi dan hitung waktu pengembaliannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung volume impas dan payback period dari premi investasi, biaya awal tambahan, serta penghematan yang tervalidasi per unit atau batch.</p>
  <h4>Poin bahasan</h4><p>Break-even terjadi ketika manfaat kumulatif menyamai biaya tambahan yang relevan, sehingga dasar perbandingan harus menggunakan alternatif acuan dan periode yang sama. Payback sederhana mengabaikan nilai waktu uang dan arus kas setelah titik pengembalian, sehingga hasilnya bukan ukuran lengkap kelayakan investasi (Groover, 2020, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>I = investasi tambahan (Rp); Sb = penghematan bersih per batch (Rp/batch); Nimpas = jumlah batch impas (batch); V = produksi tahunan (unit/tahun); s = penghematan bersih per unit (Rp/unit); P = payback period (tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nimpas = I ÷ Sb; P = I ÷ (V × s). Langkah 1: hitung investasi tambahan dan penghematan bersih dengan batas biaya yang konsisten. Langkah 2: bagi investasi tambahan dengan penghematan per batch untuk impas, atau dengan penghematan tahunan untuk payback.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: investasi tambahan turn-mill Rp180 juta, penghematan bersih Rp45.000 per unit, dan volume 5.000 unit per tahun. Titik impas = Rp180.000.000 ÷ Rp45.000 = 4.000 unit; penghematan tahunan = 5.000 × Rp45.000 = Rp225 juta; payback = Rp180 juta ÷ Rp225 juta/tahun = 0,8 tahun. Latihan: jika penghematan hanya Rp30.000 per unit pada volume sama, berapa payback? (Jawaban: 1,2 tahun.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan payback sederhana tanpa diskonto, pajak, pembiayaan, nilai residu, atau perubahan volume produksi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan angka CapEx dari subbab A, penghematan dari subbab B, dan jam kapasitas dari subbab C; subbab E membahas risiko yang dapat mengubah asumsi tersebut.</p>
  <h4>Kesalahan umum</h4><p>Menghitung titik impas dari penghematan kotor tanpa mengurangi biaya operasi tambahan akan membuat volume impas terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>E. Risiko Ketergantungan pada Programmer dan Teknisi Terampil</h3></summary>
  <p><strong>Catatan:</strong> Nilai dampak operasional ketergantungan pada personel kunci dan identifikasi langkah pengurangan risiko melalui pelatihan, dokumentasi, serta redundansi kompetensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung nilai harapan kerugian tahunan sebelum dan sesudah mitigasi serta membandingkannya dengan biaya mitigasi.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan pada satu programmer atau teknisi dapat memperpanjang pemulihan saat personel tidak tersedia, terutama jika program, setelan, dan prosedur belum terdokumentasi. Kuantifikasi risiko sebagai probabilitas kejadian dikalikan dampak finansial tahunan, lalu nilai mitigasi dibandingkan dengan pengurangan kerugian harapan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>p = probabilitas tahunan kejadian (rasio); L = dampak finansial jika terjadi (Rp/kejadian); R = kerugian harapan tahunan (Rp/tahun); Cmit = biaya mitigasi tahunan (Rp/tahun); ΔR = penurunan kerugian harapan (Rp/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>R = p × L; ΔR = Rsebelum − Rsesudah; manfaat bersih mitigasi = ΔR − Cmit. Langkah 1: estimasikan probabilitas dan dampak sebelum serta sesudah mitigasi. Langkah 2: hitung selisih kerugian harapan dan kurangi biaya mitigasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: ketergantungan pada satu programmer memberi probabilitas gangguan 0,30 per tahun dengan dampak Rp240 juta per kejadian, sehingga Rsebelum = Rp72 juta/tahun. Pelatihan silang menurunkan probabilitas menjadi 0,10, sehingga Rsesudah = Rp24 juta/tahun; dengan biaya mitigasi Rp30 juta/tahun, penurunan kerugian harapan Rp48 juta/tahun dan manfaat bersih Rp18 juta/tahun. Latihan: jika probabilitas sesudah pelatihan 0,15, berapa manfaat bersih dengan biaya mitigasi sama? (Jawaban: Rp6 juta/tahun.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas risiko kompetensi dan kesinambungan kerja, bukan validasi keselamatan mesin, pemilihan strategi pahat, atau penulisan kode yang dirujuk pada Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup analisis setelah subbab D dengan menguji sensitivitas hasil investasi terhadap ketersediaan tenaga ahli.</p>
  <h4>Kesalahan umum</h4><p>Menghitung probabilitas gangguan sebagai persentase dampak, bukan rasio kejadian per tahun, menyebabkan nilai risiko tahunan salah satuan dan salah nilai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Industri Nyata di Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerapan lima sumbu dan turn-mill pada komponen industri di Indonesia, dengan batas pada perencanaan proses, pemilihan parameter, pemeriksaan, dan pengembangan kompetensi, bukan validasi desain produk atau instruksi operasi mesin tertentu.</p>
  <details>
  <summary><h3>A. Cetakan Injeksi dan Die Casting Kompleks dengan Rusuk Dalam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi membuat rusuk dalam dan rongga cetakan dengan akses pahat terbatas, termasuk orientasi benda kerja, panjang pahat, dan urutan pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu lintasan pemotongan sederhana dan menyusun urutan operasi yang mengurangi jangkauan pahat pada satu contoh cetakan.</p>
  <h4>Poin bahasan</h4><p>Untuk rusuk dalam, evaluasi rasio kedalaman terhadap lebar serta kekakuan pahat sebelum memilih pahat panjang; penggunaan kepala miring atau orientasi lima sumbu dapat memperbaiki akses tanpa mengabaikan potensi tabrakan. Lakukan roughing dengan sisa material terencana, lalu finishing dinding dan dasar memakai lintasan yang menjaga beban pahat tetap terkendali (Smid, 2007, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah panjang lintasan potong dalam mm; v_f adalah laju pemakanan dalam mm/min; t_c adalah waktu potong dalam min; a_p adalah kedalaman potong aksial dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_c = L/v_f. Langkah 1: tentukan L dan v_f dari lintasan serta strategi pemotongan. Langkah 2: hitung t_c dan tambahkan waktu nonpotong secara terpisah bila menghitung waktu siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: lintasan finishing dinding rusuk sepanjang 180 mm pada v_f 450 mm/min. Jawaban: t_c = 180/450 = 0,40 min atau 24 s, belum termasuk pendekatan dan gerak nonpotong. Latihan: berapa waktu potong untuk lintasan 240 mm pada 600 mm/min? (Jawaban: 0,40 min atau 24 s.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup pemrograman lintasan G-code tingkat lanjut, yang dirujuk ke Buku 78 G-code manual, atau pemodelan lintasan CAD/CAM 2,5D/3D, yang dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar strategi akses pahat sebelum penerapan pada impeller pompa dan badan katup di Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memakai pahat berleher panjang tanpa memeriksa defleksi dan jarak bebas dapat menghasilkan dinding rusuk melenceng atau pahat bertabrakan dengan fitur cetakan.</p>
  </details>
  <details>
  <summary><h3>B. Komponen Energi dan Migas: Impeller Pompa dan Badan Katup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemesinan bilah impeller dan fitur badan katup, dengan perhatian pada akses multi-sumbu, penjepitan, dan ketertelusuran ukuran fitur kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung putaran spindel dari kecepatan potong dan diameter pahat untuk satu operasi pemesinan impeller.</p>
  <h4>Poin bahasan</h4><p>Pada impeller, pemilihan orientasi sumbu dan strategi lintasan harus mempertimbangkan kelengkungan bilah, ketebalan lokal, serta risiko benturan antara pahat, pemegang, dan benda kerja. Pada badan katup, datum dan urutan penjepitan perlu menjaga hubungan posisi antara lubang aliran, permukaan sambungan, dan fitur dudukan (Groover, 2020, Ch. 24).</p>
  <h4>Definisi &amp; notasi</h4><p>V_c adalah kecepatan potong dalam m/min; D adalah diameter pahat dalam mm; n adalah putaran spindel dalam putaran/min; impeller adalah rotor berbilah yang memindahkan energi ke fluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>n = (1000 × V_c)/(π × D). Langkah 1: masukkan V_c dalam m/min dan D dalam mm. Langkah 2: hitung n dalam putaran/min, lalu pastikan nilainya tidak melampaui batas mesin atau pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pahat berdiameter 16 mm digunakan pada V_c 160 m/min untuk finishing fitur impeller. Jawaban: n = (1000 × 160)/(π × 16) = 3183,1 putaran/min, sehingga setelan praktis sekitar 3180 putaran/min jika batas mesin mengizinkan. Latihan: hitung n untuk D 20 mm dan V_c 120 m/min. (Jawaban: sekitar 1910 putaran/min.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada proses manufaktur dan pemeriksaan dimensi, bukan desain hidraulik impeller, perhitungan tekanan migas, atau sertifikasi keselamatan badan katup.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan prinsip akses pahat dari Subbab A dan mengantar pada kebutuhan akurasi pemeriksaan suku cadang di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan putaran hanya dari kecepatan potong tanpa memeriksa diameter aktual pahat dan batas putaran mesin dapat menghasilkan parameter yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Suku Cadang Otomotif Presisi dan Jig Pemeriksaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan datum, toleransi ukuran, dan rancangan jig untuk pemeriksaan suku cadang otomotif yang diproduksi berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan kelonggaran diametral dari ukuran lubang dan pin pada satu contoh jig pemeriksaan.</p>
  <h4>Poin bahasan</h4><p>Tentukan datum pemeriksaan agar posisi fitur pada jig merepresentasikan cara komponen dipasang atau dirakit, lalu pisahkan kesalahan akibat jig dari variasi komponen. Untuk lubang dan pin pemeriksa, gunakan batas ukuran serta kondisi aktual yang tercatat, bukan ukuran nominal saja, saat menilai kelonggaran (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>D_h adalah diameter lubang dalam mm; D_p adalah diameter pin dalam mm; C_d adalah kelonggaran diametral dalam mm; datum adalah acuan teoritis untuk menetapkan ukuran atau posisi fitur.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_d = D_h − D_p. Langkah 1: catat ukuran aktual lubang dan pin pada suhu pemeriksaan yang terkendali. Langkah 2: kurangkan diameter pin dari diameter lubang dan bandingkan hasilnya dengan batas penerimaan jig.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: lubang jig terukur 20,025 mm dan pin pemeriksa terukur 20,000 mm. Jawaban: C_d = 20,025 − 20,000 = 0,025 mm. Latihan: jika lubang 15,018 mm dan pin 15,000 mm, berapa kelonggarannya? (Jawaban: 0,018 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip jig dan pemeriksaan dimensi, sedangkan pemrograman siklus ukur berbasis G-code dirujuk ke Buku 78 G-code manual bila relevan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan kebutuhan akurasi komponen energi dari Subbab B dan menjadi pembanding praktik pengendalian proses sebelum komponen alat kesehatan pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan keausan pin pemeriksa dapat membuat komponen di luar ukuran diterima karena kelonggaran jig meningkat.</p>
  </details>
  <details>
  <summary><h3>D. Komponen Alat Kesehatan dan Implan Ortopedi Berbahan Titanium</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pertimbangan pemesinan titanium untuk komponen alat kesehatan dan implan ortopedi, dengan penekanan pada pengendalian panas, kebersihan proses, dan verifikasi ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung putaran spindel dan laju pemakanan untuk operasi frais titanium berdasarkan parameter pahat yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Titanium memiliki konduktivitas termal rendah, sehingga panas pemotongan terkonsentrasi dekat tepi pahat; pemilihan parameter, kekakuan sistem, dan pengelolaan cairan pemotong perlu mengurangi keausan serta kerusakan permukaan. Proses manufaktur saja tidak membuktikan kelayakan klinis: ketertelusuran material, validasi proses, kebersihan, dan evaluasi sesuai persyaratan regulasi tetap harus ditangani oleh pihak berwenang (Kalpakjian &amp; Schmid, 2023, Ch. 20).</p>
  <h4>Definisi &amp; notasi</h4><p>V_c adalah kecepatan potong dalam m/min; D adalah diameter pahat dalam mm; n adalah putaran spindel dalam putaran/min; f_z adalah pemakanan per gigi dalam mm/gigi; z adalah jumlah gigi pahat; v_f adalah laju pemakanan dalam mm/min.</p>
  <h4>Rumus &amp; prosedur</h4><p>n = (1000 × V_c)/(π × D); v_f = f_z × z × n. Langkah 1: hitung n dari V_c dan D. Langkah 2: masukkan n, f_z, dan z untuk memperoleh v_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: frais titanium dengan V_c 60 m/min, D 10 mm, f_z 0,04 mm/gigi, dan z = 4. Jawaban: n = 1909,9 putaran/min dan v_f = 0,04 × 4 × 1909,9 = 305,6 mm/min; gunakan setelan mesin yang sesuai batas pahat dan proses tervalidasi. Latihan: untuk n 1500 putaran/min, f_z 0,03 mm/gigi, dan z = 3, hitung v_f. (Jawaban: 135 mm/min.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan rancangan klinis, biokompatibilitas, sterilisasi, atau persetujuan implan; pembahasan CAD/CAM geometri komponen dibatasi pada alur manufaktur dan dapat dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai prinsip pemeriksaan dari Subbab C dan mengantar pada kebutuhan pelatihan operator untuk menjaga proses berulang di Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan parameter untuk baja pada titanium tanpa evaluasi ulang dapat mempercepat keausan pahat dan merusak permukaan komponen.</p>
  </details>
  <details>
  <summary><h3>E. Pengembangan SDM Lokal dari Operator 3-Sumbu ke 5-Sumbu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jalur kompetensi bertahap bagi operator lokal, dari penguasaan datum dan operasi 3-sumbu menuju persiapan, simulasi, dan pemeriksaan kerja 5-sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung persentase kompetensi yang telah tercapai dari daftar keterampilan terverifikasi dalam satu contoh program pelatihan.</p>
  <h4>Poin bahasan</h4><p>Kemajuan ke 5-sumbu sebaiknya didasarkan pada demonstrasi kompetensi: penetapan titik nol, pemahaman kinematika mesin, penjepitan, simulasi tabrakan, pengukuran hasil, dan prosedur penghentian aman. Catatan pelatihan perlu mengaitkan keterampilan dengan bukti praktik dan evaluasi berkala, bukan hanya jumlah jam mengikuti kelas (Groover, 2020, Ch. 38).</p>
  <h4>Definisi &amp; notasi</h4><p>N_lulus adalah jumlah keterampilan yang dinyatakan lulus; N_total adalah jumlah keterampilan dalam matriks kompetensi; P adalah persentase keterampilan lulus dalam persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = (N_lulus/N_total) × 100%. Langkah 1: hitung keterampilan yang lulus berdasarkan bukti asesmen praktik. Langkah 2: bagi dengan jumlah keterampilan yang dinilai dan kalikan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: operator dinilai pada 12 keterampilan dan lulus 9 di antaranya. Jawaban: P = (9/12) × 100% = 75%. Latihan: berapa persentase kelulusan jika 14 dari 16 keterampilan lulus? (Jawaban: 87,5%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kerangka kompetensi dan asesmen, bukan sertifikasi resmi operator atau instruksi pengoperasian mesin; rincian pemrograman G-code dan simulasi CAD/CAM tetap dirujuk ke Buku 78 G-code manual dan Buku 79 CAD/CAM 2,5D/3D bila relevan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum tuntutan keterampilan dari Subbab A sampai D menjadi jalur peningkatan kompetensi operator lokal.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan operator siap menjalankan 5-sumbu hanya berdasarkan lama bekerja tanpa uji kompetensi terkait datum, simulasi, dan pemeriksaan hasil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 1: Pemesinan Impeller Aluminium 5-Sumbu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perencanaan, pemesinan, dan evaluasi satu impeller aluminium pada mesin lima sumbu, tanpa mencakup pemrograman pascaproses untuk model mesin lain.</p>
  <details>
  <summary><h3>A. Menentukan ukuran bahan baku silinder dan metode cekam zero-point</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penentuan diameter dan panjang blank silinder berdasarkan amplop komponen serta allowance pemesinan, lalu penetapan datum melalui cekam zero-point.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ukuran blank minimum dan menetapkan titik nol benda kerja yang dapat diukur ulang dalam satuan milimeter.</p>
  <h4>Poin bahasan</h4><p>Untuk amplop komponen berukuran X = 120 mm dan Y = 80 mm, diameter blank minimum dengan allowance radial a = 3 mm adalah √(X² + Y²) + 2a = 150,2 mm, sehingga ukuran stok standar 160 mm memberi margin yang cukup. Pasang blank pada palet zero-point yang kompatibel, bersihkan bidang kontak, dan ukur ulang datum X, Y, Z setelah pencekaman; (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>X dan Y adalah dimensi amplop komponen pada bidang XY (mm), a adalah allowance radial (mm), D adalah diameter blank (mm), dan datum zero-point adalah titik acuan koordinat benda kerja yang diulang melalui antarmuka pencekam.</p>
  <h4>Rumus &amp; prosedur</h4><p>D_min = √(X² + Y²) + 2a. Langkah 1: hitung diagonal amplop komponen. Langkah 2: tambahkan dua kali allowance radial lalu pilih diameter stok standar berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: X = 120 mm, Y = 80 mm, a = 3 mm; D_min = √(120² + 80²) + 6 = 150,22 mm, maka pilih stok Ø160 mm. Latihan: jika X = 100 mm, Y = 60 mm, dan a = 2 mm, tentukan D_min. (Jawaban: 120,62 mm, sehingga pilih stok standar Ø125 mm atau Ø130 mm.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pemilihan stok dan penetapan datum, bukan siklus pencekaman rinci pada Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar untuk subbab B karena ukuran blank dan datum menentukan ruang roughing rongga.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter sama dengan sisi terpanjang amplop tanpa memperhitungkan diagonal dapat menyebabkan blank tidak mencakup sudut profil impeller.</p>
  </details>
  <details>
  <summary><h3>B. Urutan roughing rongga, finishing hub, lalu finishing bilah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada urutan operasi yang mempertahankan kekakuan bilah selama penghilangan material dan menyediakan allowance untuk finishing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun tiga tahap operasi tersebut beserta allowance yang ditetapkan untuk hub dan bilah.</p>
  <h4>Poin bahasan</h4><p>Roughing rongga dilakukan terlebih dahulu dengan menyisakan allowance finishing, misalnya 0,5 mm pada hub dan bilah, agar material tersisa menopang struktur selama pengasaran. Finishing hub dikerjakan sebelum finishing bilah, kemudian bilah diselesaikan dengan lintasan yang konsisten untuk mengurangi variasi beban dan bekas sambungan lintasan; (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Roughing adalah pemotongan awal untuk membuang sebagian besar material; finishing adalah pemotongan akhir menuju ukuran dan mutu permukaan; allowance adalah material tersisa sebelum finishing (mm); hub adalah bagian pusat impeller.</p>
  <h4>Rumus &amp; prosedur</h4><p>s = m_akhir - m_target, dengan s sebagai allowance radial (mm), m_akhir sebagai ukuran setelah roughing (mm), dan m_target sebagai ukuran nominal (mm). Langkah 1: tetapkan target nominal dari gambar. Langkah 2: sisakan allowance s pada roughing, lalu hapus s pada finishing.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: jari-jari hub nominal 30,0 mm dan allowance radial 0,5 mm; setelah roughing, jari-jari hub dibuat 30,5 mm, lalu finishing menghapus 0,5 mm. Latihan: jika tebal bilah target 4,0 mm dengan allowance 0,4 mm pada tiap sisi, berapa tebal setelah roughing? (Jawaban: 4,8 mm.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi urutan dan allowance operasi, sedangkan pembuatan lintasan permukaan kompleks dengan CAM berada di luar cakupan Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti penetapan blank pada subbab A dan mendahului pengaturan tilt pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan bilah sebelum roughing rongga dapat mengurangi kekakuan bilah dan meningkatkan risiko deformasi akibat gaya potong.</p>
  </details>
  <details>
  <summary><h3>C. Pengaturan sudut tilt untuk mencegah kontak ujung tengah bola</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemiringan pahat ball-nose agar pemotongan berlangsung menjauhi pusat ujung pahat yang memiliki kecepatan potong efektif rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung diameter potong efektif pada sudut tilt tertentu dan memperkirakan putaran spindle dari kecepatan potong yang dipilih.</p>
  <h4>Poin bahasan</h4><p>Untuk pahat ball-nose berdiameter D, diameter potong efektif pada sudut kontak θ dari sumbu pahat dapat diperkirakan sebagai D_eff = D sin θ, sehingga tilt yang menjauhkan kontak dari pusat meningkatkan diameter efektif. Pemeriksaan tetap harus memastikan leher pahat dan badan pahat bebas dari tabrakan pada seluruh lintasan, bukan hanya pada titik kontak; (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah diameter pahat (mm), θ adalah sudut kontak atau tilt terhadap sumbu pahat (derajat), D_eff adalah diameter potong efektif (mm), V_c adalah kecepatan potong (m/min), dan n adalah putaran spindle (r/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>D_eff = D sin θ dan n = 1000 V_c/(π D_eff). Langkah 1: hitung D_eff dari D dan θ. Langkah 2: substitusikan D_eff dan V_c untuk memperoleh n.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: D = 10 mm, θ = 15°, dan V_c = 120 m/min; D_eff = 10 sin 15° = 2,588 mm dan n = 1000 × 120/(π × 2,588) = 14.759 r/min, dibulatkan menjadi 14.760 r/min. Latihan: untuk D = 12 mm dan θ = 30°, hitung D_eff. (Jawaban: 6,0 mm.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mengestimasi geometri kontak dan putaran, bukan pemilihan strategi lintasan 3D terperinci pada Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan urutan operasi subbab B dan menjadi masukan bagi verifikasi gerak mesin pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh diameter bola sebagai diameter potong saat kontak dekat pusat menghasilkan estimasi kecepatan potong yang terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi simulasi mesin penuh terhadap batas sumbu A/C</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan lintasan terhadap konfigurasi mesin, batas gerak rotari, dan kemungkinan tabrakan sebelum program dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa setiap posisi A/C terhadap batas mesin dan menandai lintasan yang melampaui batas atau memerlukan pembalikan orientasi.</p>
  <h4>Poin bahasan</h4><p>Simulasi harus menggunakan model kinematika dan konfigurasi pencekaman yang sama dengan mesin aktual, lalu memeriksa batas sudut A dan C serta jarak bebas terhadap benda kerja, pahat, dan fixture. Posisi yang berada di luar batas sumbu atau menghasilkan tabrakan harus diperbaiki melalui orientasi ulang atau perubahan lintasan sebelum uji potong; (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>A dan C adalah sudut sumbu rotari mesin (derajat), A_min dan A_max serta C_min dan C_max adalah batas geraknya (derajat), dan clearance adalah jarak bebas minimum antara komponen mesin atau fixture (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>A_min ≤ A ≤ A_max dan C_min ≤ C ≤ C_max. Langkah 1: bandingkan setiap posisi A/C pada lintasan dengan batas sumbu mesin. Langkah 2: simulasi ulang setelah koreksi dan pastikan tidak ada tabrakan serta clearance positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: batas A adalah −110° sampai 110° dan batas C adalah −360° sampai 360°; posisi A = 105°, C = 250° lolos pemeriksaan batas, sedangkan A = 115° gagal karena melampaui batas A sebesar 5°. Latihan: apakah A = −115° berada dalam batas tersebut? (Jawaban: tidak, posisi itu melampaui batas bawah sebesar 5°.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup verifikasi simulasi dan batas sumbu, bukan penulisan blok gerak G-code rinci pada Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan tilt dari subbab C dan menyediakan data keselamatan untuk evaluasi waktu pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memvalidasi sudut A/C tanpa model fixture aktual dapat melewatkan tabrakan antara pahat, palet, dan rahang pencekam.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi pengurangan waktu total dibanding metode 3-sumbu + manual</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan waktu total produksi, termasuk pemesinan, penyiapan ulang, dan pekerjaan manual untuk kedua metode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung penghematan waktu dan persentase pengurangan dengan dasar waktu yang mencakup seluruh tahapan produksi yang dibandingkan.</p>
  <h4>Poin bahasan</h4><p>Bandingkan waktu total dengan memasukkan pemesinan, perubahan setup, pemeriksaan, dan pengerjaan manual pada kedua metode agar hasil tidak hanya mencerminkan waktu potong. Pengurangan waktu dihitung relatif terhadap metode pembanding 3-sumbu plus manual, dengan definisi batas proses yang sama untuk kedua angka; (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>T_3 adalah waktu total metode 3-sumbu plus manual (jam), T_5 adalah waktu total metode lima sumbu (jam), ΔT adalah waktu yang dihemat (jam), dan R adalah pengurangan waktu relatif (persen).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT = T_3 − T_5 dan R = (ΔT/T_3) × 100%. Langkah 1: jumlahkan seluruh komponen waktu untuk masing-masing metode. Langkah 2: hitung selisih dan bagi selisih dengan T_3 untuk memperoleh R.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: T_3 = 8,5 jam dan T_5 = 5,2 jam; ΔT = 8,5 − 5,2 = 3,3 jam dan R = (3,3/8,5) × 100% = 38,82%. Latihan: jika T_3 = 10 jam dan T_5 = 7,5 jam, hitung R. (Jawaban: 25%.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi evaluasi pada waktu produksi, bukan analisis biaya investasi atau penyusunan lintasan CAM 3D pada Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup studi kasus dengan memakai hasil verifikasi subbab D sebagai syarat sebelum waktu produksi dibandingkan.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan waktu potong lima sumbu dengan waktu total 3-sumbu yang mencakup pekerjaan manual menghasilkan persentase penghematan yang tidak sebanding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 2: Poros Valve Stainless di Turn-Mill</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perencanaan, pemesinan, pemeriksaan, dan estimasi biaya poros valve stainless pada mesin turn-mill dalam satu alur produksi, tanpa menguraikan desain valve atau prosedur keselamatan mesin secara menyeluruh.</p>
  <details>
  <summary><h3>A. Pemrograman bubut profil luar dan ulir pada main spindle</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada urutan pembubutan diameter, bahu, dan ulir luar dengan gerak makan tersinkron terhadap putaran spindel utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung putaran spindel dan gerak makan ulir untuk diameter serta pitch yang ditentukan, lalu menyusun urutan lintasan bubut.</p>
  <h4>Poin bahasan</h4><p>Pilih kecepatan potong berdasarkan material benda kerja, pahat, dan rekomendasi pabrikan, lalu hitung putaran dari diameter pemotongan. Untuk ulir satu alur, gerak makan per putaran sama dengan pitch dan harus tersinkron dengan putaran spindel (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Vc = kecepatan potong (m/min); D = diameter pemotongan (mm); n = putaran spindel (r/min); p = pitch ulir (mm); vf = laju gerak aksial (mm/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>n = 1000Vc/(πD); vf = pn. Langkah 1: hitung n dari Vc dan D. Langkah 2: kalikan n dengan p untuk memperoleh vf ulir.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Vc = 100 m/min, D = 40 mm, dan p = 2 mm. n = 1000(100)/(π × 40) = 795,8 r/min dan vf = 2 × 795,8 = 1.591,6 mm/min; jawaban: gunakan sekitar 796 r/min dan pitch terprogram 2 mm per putaran. Latihan: hitung n untuk D = 32 mm pada Vc yang sama (Jawaban: 994,7 r/min).</p>
  <h4>Batas Cakupan</h4><p>Batas subbab ini ialah pemrograman lintasan bubut dan sinkronisasi ulir, bukan daftar lengkap kode mesin; sintaks spesifik kontrol dirujuk ke Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka rangkaian operasi; subbab sesudahnya, 15.B, membahas slot kunci dan lubang miring dengan sumbu B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memasukkan pitch sebagai gerak makan per menit tanpa sinkronisasi spindel, sehingga pitch ulir yang dihasilkan tidak sesuai.</p>
  </details>
  <details>
  <summary><h3>B. Operasi milling slot kunci dan lubang miring dengan sumbu B</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada orientasi pahat melalui sumbu B untuk membuat slot kunci dan lubang miring pada benda kerja yang tetap tercekam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah kedalaman aksial lubang menjadi koordinat X dan Z untuk sudut B tertentu serta menentukan urutan pemesinan slot dan lubang.</p>
  <h4>Poin bahasan</h4><p>Tetapkan titik nol benda kerja dan arah positif sumbu sebelum memiringkan kepala atau pahat dengan sumbu B. Untuk rotasi pada bidang X-Z, koordinat kedalaman sepanjang sumbu pahat dihitung dari komponen sinus dan kosinus sudut B (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>B = sudut orientasi sumbu pahat (°); L = kedalaman sepanjang sumbu pahat (mm); X dan Z = komponen perpindahan (mm); w = lebar slot kunci (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>X = L sin B; Z = L cos B. Langkah 1: tentukan B dan L dari gambar kerja. Langkah 2: hitung X dan Z, lalu verifikasi arah tanda koordinat terhadap titik nol mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: lubang miring memiliki L = 20 mm dan B = 30°. X = 20 sin 30° = 10,00 mm dan Z = 20 cos 30° = 17,32 mm; jawaban: perpindahan komponen adalah 10,00 mm pada X dan 17,32 mm pada Z sesuai konvensi arah yang ditetapkan. Latihan: tentukan X dan Z untuk L = 16 mm, B = 45° (Jawaban: X = 11,31 mm dan Z = 11,31 mm).</p>
  <h4>Batas Cakupan</h4><p>Batas subbab ini ialah geometri koordinat dan urutan operasi 2,5D/3D, sedangkan pembuatan lintasan dan verifikasi simulasi rinci dirujuk ke Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 15.A dan dilanjutkan oleh 15.C tentang hand-off otomatis ke sub-spindle.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang sering terjadi ialah menukar sinus dan kosinus sehingga koordinat kedalaman lubang miring menyimpang dari orientasi sumbu B.</p>
  </details>
  <details>
  <summary><h3>C. Hand-off otomatis ke sub-spindle untuk menghadapi sisi belakang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyerahan benda kerja tersinkron dari main spindle ke sub-spindle sebelum pemotongan lepas dan pemesinan sisi belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan panjang cekam dan tumpang tindih penyerahan yang direncanakan dari kebutuhan pemotongan lepas dan panjang pegangan minimum.</p>
  <h4>Poin bahasan</h4><p>Sebelum penyerahan, samakan kondisi putaran dan koordinasikan posisi kedua spindel sesuai urutan yang ditetapkan pada kontrol mesin. Sub-spindle harus menjepit bagian yang cukup sebelum pahat memotong lepas benda kerja dari main spindle (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Lg = panjang pegangan sub-spindle (mm); a = panjang tumpang tindih atau allowance penyerahan (mm); Lr = panjang minimum daerah yang harus dijangkau sub-spindle (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lr = Lg + a. Langkah 1: tentukan Lg dari panjang cekam efektif yang disyaratkan. Langkah 2: tambahkan a sebagai allowance penyerahan dan pastikan daerah tersebut tersedia pada benda kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: panjang pegangan minimum Lg = 15 mm dan allowance penyerahan a = 1,5 mm. Lr = 15 + 1,5 = 16,5 mm; jawaban: sediakan daerah penyerahan sekurang-kurangnya 16,5 mm sebelum pemotongan lepas. Latihan: jika Lg = 18 mm dan a = 2 mm, tentukan Lr (Jawaban: 20 mm).</p>
  <h4>Batas Cakupan</h4><p>Batas subbab ini ialah prinsip urutan penyerahan dan perencanaan daerah cekam; pengaturan kode sinkronisasi khusus kontrol mesin dirujuk ke Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 15.B dan dilanjutkan oleh 15.D tentang pengendalian ketegaklurusan dan konsentrisitas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berisiko ialah memotong lepas sebelum sub-spindle mencapai jepitan efektif, sehingga benda kerja dapat bergeser atau kehilangan dukungan.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian ketegaklurusan dan konsentrisitas dalam satu setup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada cara menilai penyimpangan muka terhadap sumbu dan kesesumbuan fitur hasil bubut serta milling tanpa melepas benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pendekatan sudut ketegaklurusan dari beda pembacaan indikator dan menentukan eksentrisitas radial dari TIR.</p>
  <h4>Poin bahasan</h4><p>Gunakan datum sumbu hasil bubut sebagai acuan pemeriksaan fitur yang dibuat pada setup yang sama. Beda pembacaan indikator sepanjang jarak ukur dapat dipakai untuk memperkirakan sudut penyimpangan, sedangkan TIR radial menunjukkan variasi total pembacaan selama satu putaran (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Δ = beda pembacaan indikator (mm); L = jarak ukur (mm); α = sudut penyimpangan (rad atau °); TIR = total variasi pembacaan indikator (mm); e = eksentrisitas radial pendekatan (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>α ≈ arctan(Δ/L); e ≈ TIR/2. Langkah 1: ukur Δ sepanjang L pada muka atau fitur acuan. Langkah 2: ukur TIR radial dan hitung α serta e untuk dibandingkan dengan toleransi gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Δ = 0,012 mm sepanjang L = 60 mm dan TIR radial = 0,018 mm. α ≈ arctan(0,012/60) = 0,0002 rad = 0,0115°; e ≈ 0,018/2 = 0,009 mm; jawaban: sudut pendekatan 0,0115° dan eksentrisitas pendekatan 0,009 mm. Latihan: hitung e untuk TIR = 0,024 mm (Jawaban: 0,012 mm).</p>
  <h4>Batas Cakupan</h4><p>Batas subbab ini ialah pemeriksaan geometrik dan interpretasi pembacaan indikator; metode pengukuran toleransi khusus tetap mengikuti definisi datum dan toleransi pada gambar kerja.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 15.C dan dilanjutkan oleh 15.E tentang perbandingan biaya per unit.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah menafsirkan TIR sebagai nilai eksentrisitas langsung, padahal pendekatan eksentrisitas radial untuk putaran ideal adalah setengah TIR.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan biaya per unit terhadap dua mesin terpisah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan biaya pemesinan turn-mill dengan proses bubut dan milling yang dilakukan pada dua mesin terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung biaya per unit dari waktu siklus, tarif mesin, bahan habis pakai, dan alokasi biaya setup untuk memilih skenario yang lebih ekonomis.</p>
  <h4>Poin bahasan</h4><p>Masukkan seluruh waktu siklus dan biaya setup yang relevan pada kedua skenario dengan satuan dan jumlah produksi yang sama. Keunggulan pengurangan perpindahan proses pada turn-mill perlu dibandingkan dengan tarif mesin, waktu siklus, serta biaya perkakas aktual (Groover, 2020, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Cunit = biaya per unit (Rp/unit); R = tarif mesin (Rp/jam); t = waktu mesin (jam/unit); H = biaya bahan habis pakai (Rp/unit); S = biaya setup (Rp); N = jumlah unit produksi (unit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cunit = Σ(Rt) + H + S/N. Langkah 1: hitung biaya waktu mesin tiap operasi dan jumlahkan dengan H. Langkah 2: tambahkan S/N untuk memperoleh biaya per unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: turn-mill bertarif Rp450.000/jam, waktu 0,12 jam/unit, bahan habis pakai Rp12.000/unit, setup Rp300.000 untuk 100 unit; Cunit = 450.000(0,12) + 12.000 + 300.000/100 = Rp69.000/unit. Dua mesin terpisah: bubut Rp250.000/jam selama 0,07 jam, milling Rp220.000/jam selama 0,08 jam, bahan habis pakai Rp8.000/unit, setup gabungan Rp500.000 untuk 100 unit; Cunit = 250.000(0,07) + 220.000(0,08) + 8.000 + 500.000/100 = Rp48.100/unit, sehingga skenario dua mesin lebih murah Rp20.900/unit pada asumsi ini. Latihan: hitung biaya turn-mill bila setup Rp600.000 untuk 200 unit dengan komponen lain tetap (Jawaban: Rp70.500/unit).</p>
  <h4>Batas Cakupan</h4><p>Batas subbab ini ialah perbandingan biaya langsung berdasarkan asumsi yang dinyatakan; biaya kualitas, depresiasi, dan kapasitas produksi hanya dimasukkan bila tersedia data yang dapat dibandingkan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 15 setelah 15.D; tidak ada subbab sesudahnya dalam bab ini.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan perhitungan yang umum ialah membagi biaya setup dengan jumlah produksi yang berbeda pada dua skenario, sehingga perbandingan biaya per unit tidak setara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Troubleshooting dan Risiko Khas Pemesinan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada diagnosis dan pencegahan lima risiko pemesinan lanjutan dengan verifikasi simulasi, parameter, dan prosedur khusus mesin sebelum gerak dijalankan.</p>
  <details>
  <summary><h3>A. Mengatasi gouging akibat salah arah vektor normal permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada deteksi pembalikan normal permukaan yang membuat kompensasi radius pahat bergerak ke sisi material yang salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa tanda normal pada sedikitnya tiga titik lintasan dan menentukan arah offset yang menjauhi benda kerja.</p>
  <h4>Poin bahasan</h4><p>Untuk pahat berjari-jari efektif R, lintasan pusat pahat dihitung sebagai p_t = p_s + Rn, dengan n berupa vektor normal satuan yang arahnya menjauhi material. Periksa konsistensi tanda n terhadap orientasi permukaan dan simulasi lintasan ber-offset sebelum pemotongan, sebab normal terbalik dapat mendorong pahat menembus material (Smid, 2007, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>p_s adalah titik pada permukaan nominal (mm), p_t titik pusat pahat (mm), R radius efektif pahat (mm), dan n vektor normal tanpa satuan dengan panjang 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>p_t = p_s + Rn. Langkah 1: hitung atau ekspor normal pada titik lintasan dan pastikan arahnya menjauhi material. Langkah 2: buat lintasan offset sebesar R, lalu periksa simulasi dan jarak bebas sebelum pemotongan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: p_s = (20, 10, 5) mm, R = 4 mm, dan normal yang benar n = (0, 0, 1); maka p_t = (20, 10, 9) mm. Jika normal terbalik, hasilnya (20, 10, 1) mm, sehingga lintasan bergeser ke sisi berlawanan. Latihan: hitung p_t untuk p_s = (0, 0, 0) mm, R = 3 mm, dan n = (1, 0, 0). (Jawaban: (3, 0, 0) mm.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritme rekonstruksi permukaan CAD; untuk alur geometri dan strategi CAM, rujuk Buku 79 CAD/CAM 2,5D/3D.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka Bab 16 dan menjadi dasar pemeriksaan lintasan sebelum Subbab B tentang pembalikan sumbu putar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah memakai normal hasil impor tanpa memeriksa orientasinya, lalu menerapkan offset radius pahat dengan tanda yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Mencegah bekas langkah tajam saat sumbu putar berbalik arah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan arah gerak sumbu putar yang menimbulkan jeda atau perubahan laju relatif pahat terhadap permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan posisi sudut dan mengenali lokasi pembalikan yang memerlukan peninjauan lintasan serta parameter gerak.</p>
  <h4>Poin bahasan</h4><p>Saat sumbu putar berbalik, jeda atau perubahan percepatan dapat mengubah laju pemakanan efektif dan meninggalkan bekas pada permukaan. Tinjau kontinuitas lintasan, batas percepatan mesin, dan strategi pemulusan yang diizinkan kontrol sebelum pemotongan, tanpa menghapus batas keselamatan mesin (Smid, 2007, Ch. 12).</p>
  <h4>Definisi &amp; notasi</h4><p>θ adalah posisi sudut sumbu putar (derajat), Δθ perubahan posisi sudut (derajat), t waktu (menit), dan ω laju sudut (derajat per menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = Δθ/Δt. Langkah 1: tandai titik perubahan tanda ω pada lintasan dan hitung perubahan posisi sudut di sekitarnya. Langkah 2: verifikasi simulasi serta batas percepatan dan pemulusan yang ditetapkan produsen mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: sumbu bergerak dari 30° ke 42° dalam 0,2 menit, lalu berbalik dari 42° ke 38° dalam 0,1 menit; laju rata-rata berturut-turut 60°/menit dan −40°/menit. Perubahan tanda menandai lokasi yang perlu diperiksa terhadap bekas langkah. Latihan: berapa laju rata-rata untuk perubahan −6° selama 0,2 menit? (Jawaban: −30°/menit.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan nilai percepatan atau parameter pemulusan yang berlaku universal; verifikasi nilai pada manual kontrol dan mesin, serta rujuk Buku 78 G-code manual untuk perilaku kode gerak yang relevan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab A dan mendahului Subbab C tentang kesalahan sudut akibat setting panjang pahat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap perubahan arah sumbu putar tidak mengubah respons gerak, lalu mengabaikan bekas yang muncul di titik pembalikan.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis kesalahan sudut miring akibat setting tool length meleset</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara selisih panjang pahat, jarak terhadap titik acuan, dan kesalahan sudut yang teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan kesalahan sudut dari selisih panjang pahat dan lengan ukur, lalu membandingkannya dengan hasil ukur aktual.</p>
  <h4>Poin bahasan</h4><p>Kesalahan panjang pahat menggeser titik kontak dan dapat menghasilkan kesalahan sudut pada orientasi miring, bergantung pada geometri serta titik acuan mesin. Bandingkan panjang pahat terukur dengan nilai offset aktif dan konfirmasi orientasi menggunakan pengukuran atau simulasi yang sesuai (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔL adalah selisih panjang pahat (mm), r adalah jarak tegak lurus dari sumbu referensi ke titik ukur (mm), dan α adalah perkiraan kesalahan sudut (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>α = arctan(ΔL/r). Langkah 1: ukur ΔL dan r pada konfigurasi yang sama dengan pemeriksaan. Langkah 2: hitung α dan bandingkan dengan toleransi gambar atau batas proses sebelum mengoreksi offset.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: ΔL = 0,30 mm dan r = 100 mm, sehingga α = arctan(0,003) ≈ 0,172°. Nilai ini merupakan perkiraan geometris, bukan pengganti pengukuran sudut mesin. Latihan: hitung α untuk ΔL = 0,20 mm dan r = 80 mm. (Jawaban: sekitar 0,143°.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi probe atau prosedur khusus merek kontrol; gunakan prosedur ukur produsen dan rujuk Buku 78 G-code manual bila offset panjang terkait pemanggilan kode kompensasi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab B dan mendahului Subbab D tentang alarm batas kecepatan motor sumbu putar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah mengoreksi sudut berdasarkan ΔL saja tanpa memperhitungkan jarak lengan ukur r dan orientasi sumbu.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan alarm batas kecepatan motor sumbu putar (feed limit)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan hubungan antara laju translasi, radius lintasan, dan batas kecepatan sudut yang diizinkan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi laju translasi menjadi laju sudut dalam satuan SI dan mengidentifikasi apakah nilai yang diminta melampaui batas motor.</p>
  <h4>Poin bahasan</h4><p>Pada gerak melingkar, laju tangensial dan laju sudut terkait melalui v = rω, sehingga radius kecil dapat memerlukan laju sudut tinggi untuk laju translasi yang sama. Saat alarm muncul, periksa satuan, radius efektif, feed program, dan batas motor pada manual mesin sebelum mengubah parameter (Groover, 2020, Ch. 19).</p>
  <h4>Definisi &amp; notasi</h4><p>v adalah laju tangensial (m/s), r radius efektif (m), dan ω laju sudut (rad/s); 1 rpm = 2π/60 rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = v/r. Langkah 1: ubah feed ke m/s dan masukkan radius efektif dalam meter. Langkah 2: bandingkan ω hasil hitung dengan batas sudut motor dalam rad/s setelah memastikan satuan kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: v = 0,12 m/s dan r = 0,04 m, maka ω = 3 rad/s, setara sekitar 28,6 rpm. Jika batas mesin 25 rpm, permintaan tersebut melampaui batas dan feed harus ditinjau sesuai manual mesin. Latihan: berapa ω untuk v = 0,10 m/s dan r = 0,05 m? (Jawaban: 2 rad/s, sekitar 19,1 rpm.)</p>
  <h4>Batas Cakupan</h4><p>Tidak memberi instruksi untuk menonaktifkan atau menaikkan batas motor; untuk interpretasi kode feed dan mode satuan, rujuk Buku 78 G-code manual serta manual produsen mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab C dan mendahului Subbab E tentang risiko tabrakan saat rewind kabel sumbu C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah membandingkan nilai feed linear langsung dengan batas rpm motor tanpa konversi melalui radius efektif.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan tabrakan saat operasi rewind kabel sumbu C</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada risiko gerak sumbu C, kabel, dan benda kerja ketika pengembalian atau pelepasan puntiran dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun pemeriksaan sebelum rewind yang mencakup batas kabel, ruang bebas, posisi sumbu, dan urutan gerak aman sesuai manual mesin.</p>
  <h4>Poin bahasan</h4><p>Batas putaran sumbu C dan pengelolaan kabel bergantung pada rancangan mesin, sehingga rewind harus mengikuti prosedur produsen dan tidak diasumsikan aman pada semua posisi. Sebelum gerak, verifikasi ruang bebas terhadap pahat, benda kerja, fixture, dan kabel melalui prosedur mesin serta simulasi yang tersedia (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>θ_C adalah posisi sumbu C (derajat), N adalah jumlah putaran ekuivalen (putaran), dan batas kabel adalah rentang posisi atau puntiran yang ditentukan produsen mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>N = Δθ_C/360°. Langkah 1: hitung perubahan sudut kumulatif dari posisi acuan dan bandingkan dengan batas kabel yang dinyatakan produsen. Langkah 2: lakukan rewind hanya melalui urutan prosedural mesin setelah memastikan ruang gerak bebas dan kondisi mesin sesuai manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: perubahan kumulatif sumbu C sebesar 1.080° setara N = 1.080°/360° = 3 putaran ekuivalen; angka ini belum menyatakan aman tanpa batas kabel dari produsen. Latihan: berapa putaran ekuivalen untuk 540°? (Jawaban: 1,5 putaran.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan urutan tombol, nilai batas kabel, atau metode rewind universal; gunakan manual mesin dan rujuk Buku 78 G-code manual hanya untuk perilaku kode yang dinyatakan oleh kontrol terkait.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 16 dan menggabungkan pemeriksaan batas gerak dengan diagnosis risiko pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menjalankan rewind berdasarkan jumlah putaran perkiraan tanpa memeriksa batas kabel dan ruang bebas aktual mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Kinematika, Strategi, dan Daftar Periksa</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pemilihan konfigurasi pemesinan, perhitungan dasar, pemeriksaan keselamatan, istilah kontrol, dan batas penerapan strategi multi-sumbu serta turn-mill tanpa menggantikan manual mesin atau prosedur tervalidasi pabrik.</p>
  <details>
  <summary><h3>A. Matriks pemilihan cepat: 3-sumbu vs 3+2 vs 5-sumbu simultan vs turn-mill</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan empat konfigurasi berdasarkan geometri benda kerja, akses pahat, kebutuhan orientasi, dan operasi bubut-frais.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih satu konfigurasi yang sesuai untuk sedikitnya empat skenario benda kerja dengan menyebutkan alasan akses, waktu setel, dan kebutuhan gerak simultan.</p>
  <h4>Poin bahasan</h4><p>Pemesinan 3-sumbu cocok untuk permukaan yang dapat dijangkau dengan sumbu pahat tetap, sedangkan 3+2 memiringkan dan mengunci sumbu rotasi selama pemotongan. Lima sumbu simultan mengubah orientasi pahat saat pemotongan, sedangkan turn-mill menggabungkan gerak putar benda kerja dan operasi frais dalam satu sistem mesin; pemilihannya harus mengikuti kemampuan mesin dan proses yang tervalidasi (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>3-sumbu: X, Y, Z; 3+2: tiga sumbu linear ditambah dua sumbu rotasi yang diposisikan lalu dikunci; 5-sumbu simultan: lima sumbu bergerak terkoordinasi saat pemotongan; turn-mill: mesin yang menggabungkan operasi bubut dan frais; sudut dinyatakan dalam derajat (°), panjang dalam milimeter (mm), dan waktu dalam menit (min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu siklus total: T_total = T_potong + T_setel + T_penanganan. Langkah 1: catat waktu untuk tiap kegiatan; Langkah 2: jumlahkan waktu dan bandingkan alternatif pada volume produksi yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: komponen berfitur miring memerlukan T_potong 24 min, T_setel 18 min, dan T_penanganan 6 min pada 3-sumbu, sehingga T_total = 48 min; alternatif 3+2 memerlukan 27 min, 8 min, dan 5 min, sehingga T_total = 40 min dan lebih cepat 8 min per komponen. Latihan: jika turn-mill memerlukan 31 min pemotongan, 4 min setel, dan 5 min penanganan, hitung T_total (Jawaban: 40 min).</p>
  <h4>Batas Cakupan</h4><p>Matriks ini hanya untuk penyaringan awal dan tidak menggantikan verifikasi kapasitas sumbu, interferensi, kekakuan, atau studi waktu berbasis data produksi; rincian pemrograman G-code dibatasi pada Buku 78 G-code manual.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pemilihan proses sebelum Subbab B menghitung diameter efektif ball nose dan payback investasi.</p>
  <h4>Kesalahan umum</h4><p>Memilih 5-sumbu simultan hanya karena geometri kompleks tanpa memeriksa apakah orientasi pahat yang berubah menimbulkan interferensi atau menurunkan kekakuan.</p>
  </details>
  <details>
  <summary><h3>B. Kumpulan rumus diameter efektif ball nose dan payback CapEx</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan hubungan diameter efektif ball nose dengan sudut kontak serta metode sederhana untuk memperkirakan waktu pengembalian modal investasi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung diameter efektif pada sudut kontak yang diberikan dan menghitung payback sederhana dari biaya investasi serta penghematan tahunan.</p>
  <h4>Poin bahasan</h4><p>Untuk ball nose berjari-jari R, diameter efektif pada sudut kontak θ terhadap sumbu pahat adalah D_eff = 2R sin θ; saat θ mendekati nol, kecepatan potong di pusat pahat juga mendekati nol. Payback sederhana membandingkan investasi awal dengan penghematan kas bersih tahunan dan tidak dengan sendirinya membuktikan kelayakan finansial menyeluruh (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>R: radius ball nose (mm); D_eff: diameter efektif (mm); θ: sudut kontak terhadap sumbu pahat (°); n: putaran spindel (rev/min); V_c: kecepatan potong (m/min); I: investasi awal (rupiah); S: penghematan bersih tahunan (rupiah/tahun); P: payback (tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>D_eff = 2R sin θ; V_c = πD_eff n/1000; P = I/S. Langkah 1: hitung D_eff lalu gunakan dalam perhitungan V_c bila diperlukan; Langkah 2: bagi investasi awal dengan penghematan bersih tahunan untuk memperoleh payback.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: ball nose R = 8 mm (D = 16 mm) dimiringkan θ = 20° pada n = 8.000 rpm menghasilkan diameter efektif D_eff = 2 × 8 × sin(20°) = 5,47 mm dan V_c = π × 5,47 × 8.000 / 1.000 = 137,5 m/min. Latihan: hitung D_eff bila sudut miring dinaikkan ke θ = 30° pada R = 8 mm (Jawaban: 8,00 mm).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan diameter efektif mengasumsikan geometri bola ideal dan sudut kontak terdefinisi terhadap sumbu pahat, sedangkan payback mengabaikan nilai waktu uang, pajak, dan risiko kecuali dihitung terpisah.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti matriks pemilihan pada Subbab A dan mendukung pemeriksaan pra-eksekusi pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter nominal ball nose untuk menghitung kecepatan potong pada sudut kontak kecil sehingga nilai kecepatan potong aktual terestimasi terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa pra-eksekusi 12 poin khusus mesin 5-sumbu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah pemeriksaan keselamatan dan kesiapan proses lima sumbu menjadi daftar periksa sebelum program dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa dan mencatat status 12 butir sebelum menjalankan program, termasuk datum, kinematika, batas sumbu, dan simulasi gerak.</p>
  <h4>Poin bahasan</h4><p>Sebelum pemotongan, operator perlu memastikan datum benda kerja, panjang dan radius pahat, orientasi sumbu, batas gerak, penjepitan, serta kesiapan sistem kompensasi sesuai konfigurasi mesin. Simulasi, peninjauan lintasan, dan uji jalan aman harus mengikuti prosedur fasilitas serta manual kontrol dan mesin yang bersangkutan (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Butir pemeriksaan: 1) identitas program dan revisi; 2) datum kerja; 3) orientasi benda kerja; 4) penjepitan; 5) identitas pahat; 6) panjang pahat; 7) radius pahat; 8) titik pivot/kinematika; 9) batas sumbu; 10) status RTCP/TCP; 11) simulasi dan pemeriksaan tabrakan; 12) uji jalan aman serta kesiapan operator; satuan panjang mm, sudut °, dan putaran rev/min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpangan datum Δ = x_ukur − x_program; selisih panjang pahat δL = L_ukur − L_data. Langkah 1: ukur dan catat nilai aktual pada satuan yang sama dengan program; Langkah 2: selesaikan setiap penyimpangan melalui prosedur koreksi yang disetujui sebelum siklus otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: panjang pahat terukur 152,08 mm dan data pahat 152,00 mm, maka δL = +0,08 mm; operator mencocokkan arah dan nilai koreksi dengan prosedur mesin sebelum menjalankan program. Latihan: datum Z terukur −0,03 mm dari nilai program, tentukan Δ (Jawaban: −0,03 mm).</p>
  <h4>Batas Cakupan</h4><p>Daftar ini merupakan pemeriksaan minimum dan tidak menggantikan interlock, penilaian risiko, validasi penjepitan, ataupun langkah keselamatan spesifik mesin dan lokasi kerja.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan pemilihan proses Subbab A dan perhitungan Subbab B sebelum perbandingan perintah kontrol pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan kompensasi titik pusat pahat tanpa memastikan data pivot dan konfigurasi kinematika sesuai mesin yang sedang digunakan.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan perintah RTCP lintas kontroler (Fanuc, Siemens, Heidenhain)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan istilah dan contoh fungsi kompensasi titik pusat pahat pada tiga keluarga kontroler tanpa menganggap sintaksnya saling dapat dipertukarkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali nama fungsi yang lazim pada Fanuc, Siemens, dan Heidenhain serta menyatakan satu pemeriksaan wajib sebelum menggunakannya.</p>
  <h4>Poin bahasan</h4><p>Pada banyak konfigurasi, fungsi kompensasi titik pusat pahat dikenal sebagai G43.4 pada Fanuc, TRAORI pada Siemens, dan TCPM atau M128 pada Heidenhain, tetapi ketersediaan serta sintaks bergantung pada model, opsi, dan konfigurasi mesin. Program harus diverifikasi terhadap manual OEM dan kontroler karena pemilihan mode, bidang kerja, serta transformasi aktif dapat berbeda antarimplementasi (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>RTCP: kompensasi titik pusat pahat secara real time; TCP: tool centre point; G43.4: fungsi yang lazim pada konfigurasi Fanuc tertentu; TRAORI: fungsi transformasi orientasi pada Siemens; TCPM/M128: fungsi yang lazim pada konfigurasi Heidenhain tertentu; koordinat dalam mm dan sudut dalam °.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koordinat ujung pahat secara konseptual: p_tip = p_ref + R(α, β)l, dengan p_tip dan p_ref berupa vektor posisi (mm), R matriks rotasi, α dan β sudut sumbu rotasi (°), serta l vektor panjang pahat (mm). Langkah 1: identifikasi mode dan transformasi yang didukung kontroler mesin; Langkah 2: verifikasi lintasan dan posisi ujung pahat melalui simulasi serta prosedur uji aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: program berorientasi TCP hendak dipindahkan antara mesin Fanuc dan Siemens; nama fungsi yang lazim masing-masing G43.4 dan TRAORI, tetapi tidak boleh diganti secara mekanis tanpa memeriksa manual dan konfigurasi. Latihan: sebutkan fungsi yang lazim pada Heidenhain (Jawaban: TCPM atau M128, bergantung konfigurasi).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini hanya memperkenalkan nama fungsi dan prinsip transformasi, bukan daftar sintaks lengkap atau pengganti manual resmi kontroler dan mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan daftar kesiapan Subbab C dan menyediakan istilah yang dirangkum dalam Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap G43.4, TRAORI, TCPM, dan M128 memiliki sintaks, perilaku modal, serta kebutuhan aktivasi yang identik pada semua mesin.</p>
  </details>
  <details>
  <summary><h3>E. Glosarium istilah penting multi-sumbu dan turn-mill</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan istilah kinematika, strategi pemotongan, kompensasi, dan operasi turn-mill yang digunakan dalam bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan dengan tepat sedikitnya delapan istilah glosarium dan membedakan gerak posisi 3+2 dari gerak simultan lima sumbu.</p>
  <h4>Poin bahasan</h4><p>Istilah multi-sumbu perlu dibedakan berdasarkan jumlah sumbu yang bergerak dan apakah sumbu rotasi bergerak selama pemotongan, bukan hanya jumlah sumbu yang tersedia pada mesin. Istilah turn-mill mengacu pada penggabungan operasi bubut dan frais, sedangkan RTCP/TCP menjelaskan kompensasi posisi ujung pahat sesuai transformasi mesin (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Kinematika: hubungan gerak sumbu dan posisi pahat; sumbu linear: gerak translasi X, Y, Z (mm); sumbu rotasi: gerak putar A, B, C (°); 3+2: orientasi dua sumbu rotasi diposisikan lalu tetap saat pemotongan; simultan: beberapa sumbu terkoordinasi saat pemotongan; pivot: titik acuan rotasi; RTCP/TCP: kompensasi titik pusat pahat; ball nose: pahat ujung bola; turn-mill: gabungan operasi bubut dan frais; CapEx: belanja modal (rupiah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan sudut orientasi: Δθ = θ_akhir − θ_awal (°); kecepatan putar dari frekuensi: n = 60f, dengan n dalam rev/min dan f dalam rev/s. Langkah 1: tentukan istilah atau besaran yang hendak dibandingkan; Langkah 2: gunakan definisi dan satuan tersebut secara konsisten ketika membaca program atau spesifikasi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: sumbu B berubah dari 0° menjadi 35° untuk memosisikan pahat lalu tetap selama pemotongan, maka Δθ = 35° dan strategi tersebut merupakan 3+2, bukan lima sumbu simultan. Latihan: sumbu A bergerak dari −10° ke 25°, hitung Δθ (Jawaban: 35°).</p>
  <h4>Batas Cakupan</h4><p>Glosarium ini menetapkan makna istilah untuk bab ini dan tidak mencakup seluruh variasi nomenklatur antarprodusen, definisi siklus kontrol, atau istilah pemrograman CAD/CAM yang terperinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum istilah dari Subbab A sampai D dan menjadi penutup bab.</p>
  <h4>Kesalahan umum</h4><p>Menyebut strategi sebagai lima sumbu simultan hanya karena mesin memiliki lima sumbu, padahal sumbu rotasi diposisikan dan tidak bergerak selama pemotongan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penutup Seri Teknologi Pemesinan dan CNC (Buku 78-80)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum penerapan terpadu materi Buku 78 sampai 80, jalur kompetensi profesional, mutu pengukuran, perkembangan teknologi, dan evaluasi penguasaan tanpa mengajarkan ulang prosedur pemesinan tiap bab.</p>
  <details>
  <summary><h3>A. Integrasi utuh G-code manual (78), CAD/CAM (79), dan 5-sumbu (80)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alur verifikasi dari lintasan hasil CAM hingga program CNC 5-sumbu yang dapat ditelusuri ke model dan datum benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa konsistensi nol benda kerja, satuan, dan jumlah gerak program pada satu kasus simulasi sebelum program disiapkan untuk mesin.</p>
  <h4>Poin bahasan</h4><p>Model CAD menetapkan geometri nominal, sedangkan CAM menghasilkan lintasan yang perlu diperiksa terhadap datum dan batas gerak mesin. G-code manual digunakan untuk menelaah blok program dan memastikan simulasi tidak menunjukkan tabrakan atau gerak tak terduga (Smid, 2007, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>G-code adalah perintah gerak atau fungsi mesin; CAD adalah perancangan berbantuan komputer; CAM adalah manufaktur berbantuan komputer; sumbu linear dinyatakan dalam mm dan sumbu putar dalam derajat (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat koordinat, e = |x_program − x_nominal|. Langkah 1: samakan satuan dan datum kedua koordinat. Langkah 2: hitung selisih mutlak dan bandingkan dengan toleransi gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika x_nominal = 25,00 mm dan x_program = 24,96 mm, maka e = |24,96 − 25,00| = 0,04 mm; program memenuhi toleransi ±0,05 mm. Latihan: hitung e untuk 39,92 mm terhadap 40,00 mm dengan toleransi ±0,05 mm (Jawaban: 0,08 mm, tidak memenuhi toleransi).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan G-code manual mengacu pada Buku 78 untuk pembacaan blok, sedangkan pembuatan lintasan CAD/CAM 2,5D/3D mengacu pada Buku 79 dan tidak menguraikan ulang siklus pemesinan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka Bab 18 dan menjadi dasar bagi peta kompetensi profesional pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang harus dihindari ialah menganggap lintasan CAM aman hanya karena simulasi memakai model, padahal offset pahat atau datum kerja belum diverifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Peta karier menuju Manufacturing Engineer dan Spesialis CAM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemetaan kompetensi teknis, dokumentasi, dan bukti kerja untuk dua jalur karier manufaktur yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks kompetensi pribadi dengan sedikitnya tiga kompetensi terukur untuk jalur yang dipilih.</p>
  <h4>Poin bahasan</h4><p>Manufacturing Engineer menghubungkan proses, kapasitas, mutu, dan keselamatan produksi, sedangkan Spesialis CAM menitikberatkan strategi lintasan, simulasi, dan keluaran program yang tervalidasi. Portofolio yang baik menunjukkan gambar, rencana proses, hasil simulasi, dan bukti inspeksi yang dapat ditelusuri (Groover, 2020, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kompetensi adalah pemetaan kemampuan terhadap tingkat penguasaan; tingkat dapat dinilai 0 sampai 4, tanpa satuan, dengan 0 berarti belum terbukti dan 4 berarti mampu membimbing orang lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor kecocokan, S = Σ(wᵢrᵢ)/Σwᵢ. Langkah 1: beri bobot wᵢ dan nilai kemampuan rᵢ untuk tiap kompetensi. Langkah 2: jumlahkan hasil kali bobot dan nilai, lalu bagi jumlah bobot.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tiga kompetensi berbobot sama dengan nilai 3, 2, dan 4, S = (3 + 2 + 4)/3 = 3,0 dari 4. Latihan: hitung skor untuk nilai 2, 3, dan 3 dengan bobot sama (Jawaban: 2,67 dari 4).</p>
  <h4>Batas Cakupan</h4><p>Pemetaan karier membahas kompetensi dan bukti kerja, bukan sertifikasi resmi atau kurikulum rinci G-code manual Buku 78 dan CAD/CAM 2,5D/3D Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti integrasi pada Subbab A dan mengantar kebutuhan metrologi pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis dalam penyusunan portofolio ialah mencantumkan waktu siklus tanpa menyebut kondisi mesin, pahat, material, dan dasar pengukurannya.</p>
  </details>
  <details>
  <summary><h3>C. Keterkaitan pemesinan presisi dengan metrologi dan kendali mutu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan toleransi gambar, ketidakpastian pengukuran, dan keputusan penerimaan komponen hasil pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio ketidakpastian terhadap toleransi dan menilai apakah hasil ukur cukup kuat untuk keputusan inspeksi.</p>
  <h4>Poin bahasan</h4><p>Hasil pengukuran harus ditafsirkan bersama toleransi, metode ukur, dan ketidakpastian, bukan hanya dibandingkan dengan nilai nominal. Kendali mutu menggunakan data inspeksi untuk membedakan variasi proses dari kesalahan pengukuran (Kalpakjian &amp; Schmid, 2023, Ch. 40).</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah lebar toleransi dalam mm, U adalah ketidakpastian diperluas dalam mm, dan rasio kecukupan pengukuran q = U/T tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>q = U/T. Langkah 1: hitung T = batas atas − batas bawah. Langkah 2: bagi U dengan T dan bandingkan q dengan kriteria rencana inspeksi yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ukuran 20,00 ± 0,10 mm, T = 0,20 mm; jika U = 0,02 mm, q = 0,02/0,20 = 0,10 atau 10%. Latihan: untuk T = 0,50 mm dan U = 0,025 mm, hitung q (Jawaban: 0,05 atau 5%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas keputusan metrologi dan kendali mutu, bukan pemrograman G-code manual Buku 78 atau strategi lintasan CAD/CAM 2,5D/3D Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti peta kompetensi pada Subbab B dan menyediakan landasan evaluasi teknologi pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan nyata ialah menerima komponen hanya karena nilai terbaca berada dalam toleransi tanpa menilai ketidakpastian alat dan aturan keputusan inspeksi.</p>
  </details>
  <details>
  <summary><h3>D. Arah masa depan: pemesinan hibrida aditif-subtraktif dan AI</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konsep alur hibrida dan penggunaan AI sebagai alat bantu yang tetap memerlukan validasi proses dan pengawasan manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan waktu bersih dua rute proses hipotetis dan mengidentifikasi satu risiko validasi untuk setiap rute.</p>
  <h4>Poin bahasan</h4><p>Proses hibrida menggabungkan penambahan material dan pemotongan untuk membentuk geometri serta menyelesaikan permukaan atau fitur tertentu. AI dapat membantu analisis data proses, tetapi keluaran prediksi perlu divalidasi terhadap pengukuran, batas mesin, dan keselamatan (Groover, 2020, Ch. 18).</p>
  <h4>Definisi &amp; notasi</h4><p>t_a adalah waktu proses aditif, t_s waktu subtraktif, dan t_h waktu penanganan; semuanya dinyatakan dalam menit (min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu total rute hibrida, t_total = t_a + t_s + t_h. Langkah 1: catat durasi tiap tahap untuk rute yang sama. Langkah 2: jumlahkan durasi dan bandingkan dengan rute acuan pada kondisi setara.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika t_a = 42 min, t_s = 18 min, dan t_h = 10 min, maka t_total = 70 min. Latihan: hitung waktu total untuk 35 min, 25 min, dan 8 min (Jawaban: 68 min).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ini bersifat pengantar pemilihan dan validasi konsep, bukan panduan rinci proses aditif atau pengembangan model AI; keterampilan dasar CAD/CAM 2,5D/3D tetap merujuk Buku 79.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti landasan mutu pada Subbab C dan mengantar evaluasi penguasaan pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah menggunakan prediksi AI sebagai bukti kelayakan komponen tanpa verifikasi dimensi dan pengujian terhadap kondisi proses yang relevan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 80</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada evaluasi terpadu pemahaman, perencanaan, simulasi, dan pemeriksaan hasil yang dibahas dalam 18 bab Buku 80.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai berbobot dari empat komponen evaluasi dan menentukan apakah hasilnya mencapai ambang kelulusan 75 dari 100.</p>
  <h4>Poin bahasan</h4><p>Evaluasi akhir mengukur kemampuan menghubungkan pemilihan proses, orientasi sumbu, strategi CAM, dan pemeriksaan hasil pada satu kasus terpadu. Rubrik berbobot membantu membedakan penguasaan konsep dari kualitas bukti kerja yang ditunjukkan peserta (Oberg et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah nilai akhir dalam skala 0 sampai 100, vᵢ adalah nilai komponen, dan wᵢ adalah bobot dalam persen dengan jumlah bobot 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>N = Σ(wᵢvᵢ)/100. Langkah 1: kalikan nilai tiap komponen dengan bobot persennya. Langkah 2: jumlahkan hasil kali dan bandingkan N dengan ambang 75.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai konsep 80 berbobot 30%, rencana proses 70 berbobot 25%, simulasi 90 berbobot 25%, dan inspeksi 80 berbobot 20% menghasilkan N = 24 + 17,5 + 22,5 + 16 = 80; hasil memenuhi ambang. Latihan: hitung N untuk nilai 70, 80, 80, dan 90 dengan bobot yang sama (Jawaban: 79).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi mencakup penguasaan 18 bab Buku 80 dan hanya memakai materi Buku 78 serta Buku 79 sebagai prasyarat integrasi, bukan sebagai pengganti evaluasi masing-masing buku.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 18 setelah arah masa depan pada Subbab D dan merangkum capaian seluruh bab Buku 80.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan penilaian ialah menjumlahkan nilai mentah tanpa menerapkan bobot, sehingga skor akhir tidak mewakili rubrik yang ditetapkan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Smid, P. (2007). CNC Programming Handbook (3rd ed.). Industrial Press. ISBN 978-0-8311-3347-4.</li>
<li>Groover, M. P. (2020). Fundamentals of Modern Manufacturing: Materials, Processes, and Systems (7th ed.). John Wiley &amp; Sons. ISBN 978-1-119-72201-4.</li>
<li>Kalpakjian, S., &amp; Schmid, S. R. (2023). Manufacturing Engineering and Technology (8th ed., SI Units). Pearson. ISBN 978-1-292-42224-4.</li>
<li>Oberg, E., Jones, F. D., Horton, H. L., Ryffel, H. H., &amp; McCauley, C. J. (2020). Machinery&#x27;s Handbook (31st ed.). Industrial Press. ISBN 978-0-8311-3931-5.</li>
</ul>