<h1>Prototyping: Breadboard, Arduino, dan Shield</h1>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> Fisika dan tata letak <em>solderless breadboard</em> (strip terminal 5-lubang, rel daya terbelah, batas arus/tegangan/frekuensi); pengkabelan jumper dan distribusi daya/grounding; perangkat keras Arduino Uno Rev3 (SKU A000066, ATmega328P) dan Arduino Mega 2560 Rev3 (SKU A000067, ATmega2560); antarmuka digital, analog, dan translasi level logika 5 V/3,3 V; ekosistem shield R3, header tumpuk, dan konflik pin; perancangan shield kustom di perfboard/stripboard; anggaran daya dan proteksi; kegagalan umum prototipe; serta transisi skematik ke paket Gerber/drill di KiCad 9 dan integrasi mekanis. <strong>Pengecualian tegas:</strong> Buku ini TIDAK membahas detail pemrograman <em>embedded</em> tingkat register/C++ (dibahas di Bidang 02 TEKNIK MESIN, rumpun Sistem Tertanam dan Mikrokontroler), teknik penyolderan/flux/ESD (Buku 34), teori mendalam komponen pasif (Buku 38), desain regulator linier/switching (Buku 39), maupun desain PCB berkecepatan tinggi/EMI lanjut (Buku 35).</p>


<details>
<summary><h2>Bab 1: Anatomi dan Fisika Kontak Solderless Breadboard</h2></summary>

<p><strong>Catatan:</strong> Membahas struktur mekanis klip pegas fosfor perunggu, tata letak strip terminal dan rel daya, serta batas kelistrikan dasar papan uji tanpa solder.</p>

<details>
<summary><h3>A. Struktur internal strip terminal 5-lubang dan kanal DIP 0,3 inci</h3></summary>
<p><strong>Brief:</strong> Membaca hubungan mekanis dan listrik breadboard solderless, bukan merakit rangkaian lengkap.</p>
<h4>Tujuan</h4><p>Menjelaskan koneksi lima lubang per strip, pemisahan oleh kanal tengah, dan batas sebelum komponen dipasang.</p>
<h4>Poin bahasan</h4><ul>
<li>Lima kontak pegas dalam satu strip terhubung ke simpul yang sama; strip lain tidak tersambung hanya karena berdekatan.</li>
<li>Kanal DIP 0,3 inci = 7,62 mm memisahkan kedua sisi agar kaki DIP tidak bertumpuk; geometri bervariasi antarproduk.</li>
<li>Klip pegas fosfor perunggu menjepit kawat inti tunggal 22–26 AWG. Resistansi kontak praktik sekitar 5–50 mΩ per klip, bukan jaminan.</li>
<li>Kapasitansi parasitik ant strip berorde beberapa pF; frekuensi praktik hingga sekitar 5 MHz bukan jaminan performa.</li>
<li>Sumber: praktik dan spesifikasi umum solderless breadboard; Arduino® UNO R3 Official Datasheet dan Arduino® Mega 2560 Rev3 Official Datasheet untuk konteks papan pengendali; dokumentasi resmi KiCad 9.0 untuk membedakan skema dan susunan fisik.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p><em>Strip terminal</em>: kontak yang tersambung internal. <em>Kanal DIP</em>: celah antara bidang terminal. AWG menyatakan ukuran kawat; R<sub>k</sub> resistansi satu kontak dan C<sub>p</sub> kapasitansi parasitik ant strip.</p>
<h4>Rumus &amp; prosedur</h4><p>Jatuh tegangan satu kontak: V = I × R<sub>k</sub>. Untuk I = 20 mA dan R<sub>k</sub> = 50 mΩ: V = 0,020 × 0,050 = 0,001 V = 1 mV. Lepaskan catu daya, lalu uji kontinuitas tiap pasangan lubang dengan multimeter. Jangan asumsikan rel daya tersambung sepanjang papan.</p>
<h4>Contoh &amp; latihan</h4><p>Pasang DIP sesuai kanal 7,62 mm. Uji kontinuitas lima lubang satu strip, satu lubang strip sebelah, lalu rel daya; catat koneksi dan periksa kemungkinan putus di tengah.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Menyiapkan bahasan rel daya dan keterbatasan kontak pada Bab 1. Dokumentasi Arduino membedakan pin pengendali dari lubang breadboard; skema dan PCB KiCad menunjukkan desain, bukan koneksi internal strip.</p>
<h4>Kesalahan umum</h4><p>Menganggap lima lubang satu strip terpisah, strip seberang kanal tersambung, rel daya sama dengan strip terminal, atau 5 MHz sebagai batas kerja terjamin.</p>
</details>
<details>
<summary><h3>B. Geometri rel daya terbelah dan pemetaan jalur distribusi</h3></summary>
<p><strong>Brief:</strong> Petakan segmen rel dan jeda listrik; rel panjang belum tentu kontinu.</p>
<h4>Tujuan</h4><p>Petakan + dan GND per segmen; tentukan jumper sebelum menghubungkan Arduino atau rangkaian uji.</p>
<h4>Poin bahasan</h4><ul>
<li>Strip konduktor bawah papan menghubungkan lubang rel. Sisi alur tengah terpisah; rel memanjang juga dapat terbagi. Garis merah/biru bukan bukti kontinuitas.</li>
<li>Rel menghubungkan lubang sepanjang papan; kelompok terminal lazimnya menghubungkan lima lubang melintang dan terpisah oleh alur tengah. Uji kontinuitas dengan multimeter sebelum memberi daya.</li>
<li>Beri label node +5 V-A/B dan GND-A/B. Hubungkan segmen terputus dengan jumper; warna berlanjut bukan berarti listrik tersambung.</li>
<li>Sumber: praktik dan spesifikasi umum solderless breadboard; Arduino® UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Segmen rel: konduktor kontinu secara listrik. A/B menandai sisi atau segmen, bukan polaritas; +5 V dan GND menyatakan potensial rencana. Strip terminal ialah kontak simpul, bukan distribusi daya memanjang.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔV = I × R. Untuk R kontak 5–50 mΩ/klip dan I = 20 mA, ΔV satu kontak ≈ 0,1–1 mV; kontak berantai menambah resistansi. Petakan segmen, ukur kontinuitas tanpa daya, tandai jeda, pasang jumper, lalu ukur tegangan di beban. UNO R3 memakai logika 5 V; batas rekomendasi arus per I/O 20 mA, bukan kapasitas rel.</p>
<h4>Contoh &amp; latihan</h4><p>Catu pada +5 V-A/GND-A; untuk berbagi catu, jumper +5 V-A ke +5 V-B dan GND-A ke GND-B. Latihan: gambar empat segmen, tandai titik ukur, tentukan jumper bagi dua kelompok beban.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Melanjutkan anatomi kontak Bab 1A, menyiapkan batas kelistrikan Bab 1C, dan mendasari penempatan catu/GND prototipe Arduino.</p>
<h4>Kesalahan umum</h4><p>Menghubungkan beban pada segmen terpisah tanpa jumper; menyamakan warna dengan kontinuitas; menganggap batas arus I/O Arduino sebagai batas arus aman seluruh rel.</p>
</details>
<details>
<summary><h3>C. Resistansi kontak per klip dan degradasi gaya jepit mekanis</h3></summary>
<p><strong>Brief:</strong> Hubungkan mutu kontak listrik dengan kondisi mekanis klip breadboard melalui estimasi jatuh tegangan, uji sederhana, dan batas inferensi yang jelas.</p>
<h4>Tujuan</h4><p>Estimasi jatuh tegangan kontak, periksa kestabilannya tanpa menyamakan hasil ukur dengan resistansi klip murni, dan kenali klip yang kehilangan daya jepit.</p>
<h4>Poin bahasan</h4><ul><li>Arus mengalir dari kawat ke klip pegas fosfor perunggu; tiap sambungan menambah resistansi. Kisaran praktik 5–50 mΩ per klip bukan spesifikasi universal.</li><li>Kontak longgar, oksidasi, kontaminasi, dan pemasangan berulang dapat membuat kontak tak stabil. Gejala: kawat mudah bergerak, bacaan berubah saat disentuh, atau rangkaian sesekali putus.</li><li>Gunakan kawat inti tunggal 22–26 AWG yang sesuai soket. Jangan paksa kawat terlalu besar atau gunakan kawat serabut tanpa ujung cocok; bandingkan beberapa lubang pada papan yang sama.</li><li>Sumber: praktik dan spesifikasi umum solderless breadboard untuk resistansi kontak, ukuran kawat, kapasitansi parasitik orde beberapa pF, dan frekuensi praktis ≤5 MHz; angka bukan batas universal pabrikan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R<sub>c</sub> ialah resistansi satu kontak klip (Ω), I arus (A), dan V<sub>c</sub> jatuh tegangan kontak. Dua klip: R<sub>total</sub> = R<sub>c1</sub> + R<sub>c2</sub>, di luar kawat dan sambungan lain.</p>
<h4>Rumus &amp; prosedur</h4><p>V<sub>c</sub> = I × R<sub>c</sub>. Pada 20 mA dan 50 mΩ: 0,020 × 0,050 = 0,001 V = 1 mV; dua klip 50 mΩ menghasilkan 2 mV. Alirkan arus uji kecil yang diketahui, ukur tegangan di kedua sisi kontak, lalu hitung R = V/I. Pengukuran dua-kawat mencakup resistansi kabel dan probe; nilai kecil dapat menyesatkan.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua lubang pada 10 mA. Bacaan 0,4 mV memberi estimasi gabungan 0,0004/0,010 = 40 mΩ. Ulangi setelah melepas dan memasang kawat; catat perubahan, bukan anggap satu bacaan nilai pasti klip.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded atau register C++, soldering, flux, ESD, teori komponen pasif, regulator switching atau linier, desain PCB, maupun EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 1B tentang susunan strip dan sebelum Bab 1D tentang batas kelistrikan breadboard. Resistansi kontak bukan satu-satunya batas rangkaian.</p>
<h4>Kesalahan umum</h4><p>Menganggap 5–50 mΩ berlaku untuk semua klip; menghitung satu klip pada lintasan dua klip; mengabaikan resistansi kabel dan probe saat mengukur nilai kecil; atau menyatakan klip rusak dari satu bacaan.</p>
</details>
<details>
<summary><h3>D. Kapasitansi parasitik antar-strip dan implikasinya pada frekuensi sinyal</h3></summary>
<p><strong>Brief:</strong> Hubungkan geometri breadboard dengan kopling kapasitif, estimasi dampak, dan batas penggunaan yang dapat diuji.</p>
<h4>Tujuan</h4><p>Estimasi reaktansi antar-strip pada frekuensi tertentu dan pilih uji pembanding sebelum memakai breadboard untuk sinyal cepat.</p>
<h4>Poin bahasan</h4><ul><li>Strip terminal berdekatan, dipisahkan isolator, membentuk kapasitansi parasitik orde beberapa pF; nilainya bergantung papan dan tata letak kawat.</li><li>Kopling meningkat dengan frekuensi atau laju perubahan tegangan; dapat mengganggu strip tetangga, terutama pada impedansi sumber tinggi.</li><li>Batas praktis breadboard lazim sekitar 5 MHz: panduan, bukan spesifikasi universal.</li><li>Sumber: praktik dan spesifikasi umum solderless breadboard; rumus reaktansi kapasitif untuk estimasi. Datasheet Arduino tidak menetapkan kapasitansi breadboard.</li></ul>
<h4>Definisi &amp; notasi</h4><p>C<sub>p</sub>: kapasitansi parasitik antar-strip (F); f: frekuensi (Hz); X<sub>C</sub>: besar reaktansi kapasitif (Ω). Beberapa pF adalah orde perkiraan, bukan nilai universal.</p>
<h4>Rumus &amp; prosedur</h4><p>X<sub>C</sub> = 1/(2πfC<sub>p</sub>). Untuk C<sub>p</sub> = 5 pF dan f = 5 MHz, X<sub>C</sub> ≈ 6,37 kΩ. Catat frekuensi dan impedansi; bandingkan sinyal pada strip korban dengan/tanpa strip tetangga bertegangan. Jaga panjang kawat dan posisi probe; ukur dapat mencakup kapasitansi probe.</p>
<h4>Contoh &amp; latihan</h4><p>C<sub>p</sub> = 3 pF pada 1 MHz menghasilkan X<sub>C</sub> ≈ 53,1 kΩ. Hitung pada 5 MHz; jelaskan bagaimana reaktansi turun lima kali dan kopling dapat menguat, tanpa menganggap C<sub>p</sub> semua papan sama.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Setelah Bab 1C (struktur kontak), sebelum Bab 1E (batas penggunaan). Kaitkan jarak strip dan tata letak rel daya dengan estimasi kopling, bukan nilai kapasitansi pasti.</p>
<h4>Kesalahan umum</h4><p>Menganggap 5 pF spesifikasi semua breadboard atau 5 MHz cutoff terukur; mengabaikan probe, impedansi sumber, dan perubahan tata letak dalam perbandingan.</p>
</details>
<details>
<summary><h3>E. Kapasitas arus kontinu, batas tegangan, dan risiko pemanasan strip</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai arus, tegangan, rugi daya kontak, dan tanda penghentian pemeriksaan pada breadboard tanpa solder. Batas mengikuti spesifikasi produsen papan dan komponen, bukan bentuk strip.</p>
<h4>Poin bahasan</h4><ul><li>Kontak klip pegas memiliki resistansi praktis 5–50 mΩ per klip; sambungan seri menambah jatuh tegangan.</li><li>Jangan menganggap ada satu rating arus kontinu atau tegangan aman untuk semua papan. Tanpa rating produsen, kapasitas belum terverifikasi; hindari arus besar dan tegangan berbahaya.</li><li>Rating pin bukan rating strip: Arduino UNO R3 merekomendasikan 20 mA per I/O; 40 mA adalah batas absolut per I/O.</li><li>Sumber: datasheet resmi Arduino UNO R3 dan Mega 2560 Rev3; datasheet ATmega328P; spesifikasi umum breadboard untuk kawat inti tunggal 22–26 AWG dan resistansi kontak 5–50 mΩ per klip.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I = arus (A), R = resistansi kontak (Ω), V<sub>drop</sub> = jatuh tegangan, P = daya panas kontak (W). Arus kontinu berlangsung hingga kondisi termal menetap; batas tetap mengikuti spesifikasi papan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan V<sub>drop</sub> = I × R dan P = I² × R per kontak. Pada I = 0,10 A dan R = 5–50 mΩ, V<sub>drop</sub> = 0,5–5 mV dan P = 0,05–0,5 mW per kontak. Dua kontak seri memberi R total dua kali lipat dan rugi 0,1–1 mW. Periksa rating, hitung jalur, lalu uji tanpa beban berlebih. Hentikan bila kontak berubah warna, panas, atau tegangan turun tak wajar.</p>
<h4>Contoh &amp; latihan</h4><p>Jalur 5 V, 100 mA, satu klip 50 mΩ: jatuh tegangan 5 mV, daya 0,5 mW. Latihan: hitung untuk empat klip seri dan 200 mA; hasil hitung tidak membuktikan rating arus kontinu tanpa data termal produsen.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Meneruskan anatomi kontak dan jalur strip Bab 1D, menjadi dasar pemilihan susunan sebelum Bab 2. Penempatan catu dan beban mempertimbangkan jumlah kontak seri serta rating komponen.</p>
<h4>Kesalahan umum</h4><p>Menyamakan rating arus pin Arduino dengan rating strip; mengabaikan resistansi klip seri; menganggap logika 5 V sebagai batas tegangan papan; atau menyimpulkan aman dari daya hitung kecil tanpa spesifikasi produsen dan pemeriksaan kontak.</p>
</details>
</details>


<details>
<summary><h2>Bab 2: Teknik Pengkabelan Jumper, Kerapian Rute, dan Isolasi Node</h2></summary>

<p><strong>Catatan:</strong> Berfokus pada pemilihan jenis kawat jumper, kode warna fungsional, topologi perutean ortogonal, serta mitigasi kesalahan hubung singkat pada breadboard.</p>

<details>
<summary><h3>A. Kawat inti tunggal 22–26 AWG vs jumper serabut Dupont</h3></summary>
<p><strong>Brief:</strong> Pilih penghantar breadboard berdasarkan kecocokan terminal, rute, dan risiko kontak; verifikasi sebelum diberi daya.</p>
<h4>Tujuan</h4><p>Memilih kawat inti tunggal atau jumper Dupont menurut terminal, panjang rute, dan kebutuhan bongkar-pasang; mengenali jalur berisiko hubung singkat.</p>
<h4>Poin bahasan</h4><ul>
<li>Kawat padat dapat dibentuk dan masuk langsung ke klip; jumper Dupont fleksibel, tetapi perlu header sesuai dan belum tentu cocok ke lubang breadboard.</li>
<li>Diameter tembaga nominal: 22 AWG ≈ 0,644 mm; 26 AWG ≈ 0,405 mm. Kecocokan juga bergantung pada diameter isolasi dan kondisi klip.</li>
<li>Kode warna konsisten: merah +5 V, hitam GND, warna lain sinyal. Warna membantu inspeksi, bukan menggantikan uji kontinuitas.</li>
<li>Rutekan mendatar-tegak, beri jarak, dan hindari kawat telanjang melintasi baris yang salah. Saat daya mati, periksa sambungan dan hubungan ant rel.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet dan Mega 2560 Rev3 Official Datasheet (level logika 5 V); praktik breadboard solderless: 22–26 AWG, resistansi kontak 5–50 mΩ/klip, kapasitansi parasitik beberapa pF, frekuensi praktis ≤5 MHz.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kawat inti tunggal memiliki konduktor padat; Dupont memakai serabut dengan terminasi crimp dan rumah konektor. AWG menyatakan ukuran kawat, bukan batas arus breadboard. Diagram membedakan rel daya, baris simpul, dan jalur sinyal.</p>
<h4>Rumus &amp; prosedur</h4><p>Resistansi tembaga: R = ρL/A. Nilai tipikal 22 AWG ≈ 53,5 mΩ/m dan 26 AWG ≈ 134 mΩ/m; untuk 0,10 m, masing-masing ≈ 5,35 mΩ dan 13,4 mΩ, tanpa resistansi kontak. Pilih kawat yang masuk tanpa dipaksa; potong sesuai rute, pasang saat daya terputus, lalu uji kontinuitas dan isolasi antarnode.</p>
<h4>Contoh &amp; latihan</h4><p>Rute 10 cm dari +5 V ke simpul dapat memakai 22–26 AWG yang cocok dengan klip. Untuk 26 AWG: 134 × 0,10 = 13,4 mΩ. Gambar rute daya, GND, dan sinyal dengan belokan ortogonal; tandai dua titik pemeriksaan sambungan tak sengaja.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35). Ukuran kawat saja tidak menentukan arus.</p>
<h4>Keterkaitan</h4><p>Setelah Bab 1 dan sebelum Bab 2B; menjadi dasar kode warna, tata letak ortogonal, dan isolasi node.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua Dupont pas ke breadboard, memilih kawat hanya dari warna, membiarkan kawat menyentuh baris tetangga, atau menyamakan resistansi klip dengan resistansi total jalur. Periksa ukuran, koneksi, dan jarak sebelum menyalakan rangkaian.</p>
</details>
<details>
<summary><h3>B. Konvensi kode warna kabel daya, ground, sinyal digital, dan analog</h3></summary>
<p><strong>Brief:</strong> Legenda warna membantu identifikasi fungsi jumper dan pemeriksaan rute; warna ialah konvensi, bukan penentu tegangan atau pengganti pengukuran.</p>
<h4>Tujuan</h4><p>Tetapkan warna konsisten untuk daya, GND, sinyal digital, dan analog pada Arduino UNO R3 atau Mega 2560 Rev3 agar salah sambung berkurang.</p>
<h4>Poin bahasan</h4><ul>
<li>Merah = rel +5 V; hitam = GND; kuning = +3,3 V bila ada rel kedua. Rel breadboard yang terputus di tengah perlu dijumper; warna tidak memastikan kontinuitas.</li>
<li>Biru = sinyal digital; hijau = sinyal analog, sebagai konvensi proyek. Contoh: D7 biru, A0 hijau. Catat pengecualian, termasuk sinyal analog ke pin digital.</li>
<li>Gunakan kode seragam; labeli kedua ujung kabel bila rute sulit dilacak. UNO R3: 14 pin digital, 6 masukan analog; Mega 2560 Rev3: 54 pin digital, 16 masukan analog. Warna tidak mengubah fungsi pin.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Arduino® Mega 2560 Rev3 Official Datasheet (SKU A000067); praktik dan spesifikasi umum solderless breadboard. Sumber resmi tidak menetapkan kode warna jumper universal.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Rel daya mendistribusikan tegangan; GND ialah acuan rangkaian. Notasi D[nomor] menandai pin digital, A[nomor] masukan analog. Cantumkan tegangan dan pin pada skema/daftar sambungan; jangan simpulkan tegangan dari warna.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus konversi warna-tegangan. Tetapkan legenda, cocokkan asal-tujuan jumper dengan skema, verifikasi polaritas dan pin sebelum memberi daya, lalu telusuri kabel ujung ke ujung. UNO R3 memakai logika 5 V; batas arus rekomendasi per I/O 20 mA, bukan target arus rel daya.</p>
<h4>Contoh &amp; latihan</h4><p>Legenda UNO R3: merah = +5 V, hitam = GND, biru = D7, hijau = A0. Hubungkan 5 V ke rel merah dan GND ke rel hitam. Buat tabel empat sambungan: warna, asal, tujuan, fungsi; pastikan jumper merah tidak berakhir di GND.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++; soldering, flux, ESD (Buku 34); komponen pasif (Buku 38); regulator switching/linier (Buku 39); atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Mengikuti 2A (pemilihan kawat jumper), mendahului 2C (kerapian rute dan isolasi node). Legenda mendukung rute ortogonal dan pemeriksaan potensi hubung singkat.</p>
<h4>Kesalahan umum</h4><p>Jangan anggap warna standar universal, menukar merah-hitam di satu ujung, atau menyatukan rel berbeda tanpa verifikasi. Inspeksi dan ukur sambungan sebelum menyalakan rangkaian.</p>
</details>
<details>
<summary><h3>C. Perutean datar rendah profil untuk mengurangi induktansi loop</h3></summary>
<p><strong>Brief:</strong> Rute jumper rendah dengan jalur pergi-balik berdekatan untuk mengecilkan luas loop dan risiko kabel terangkat menyentuh node lain; bukan menghitung induktansi absolut.</p>
<h4>Tujuan</h4><p>Pilih jumper inti tunggal, rencanakan rute rendah profil, dan periksa jarak sinyal-balik sebelum daya.</p>
<h4>Poin bahasan</h4><ul>
<li>Pakai kawat 22–26 AWG yang masuk klip tanpa dipaksa; potong secukupnya agar rendah, tanpa lengkung tinggi.</li>
<li>Pasangkan sinyal dan balik sejajar, berjarak sekitar 2,54 mm bila memungkinkan. Hindari loop lebar: luas pendekatan = panjang lintasan × jarak pisah.</li>
<li>Gunakan baris berbeda dan belokan 90°; sisakan satu baris kosong antar kelompok beda tegangan. Pastikan ujung kawat tak menjembatani strip berdekatan.</li>
<li>Sumber: Arduino UNO R3 dan Mega 2560 Rev3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation; praktik breadboard tanpa solder: 22–26 AWG, kapasitansi parasitik beberapa pF, frekuensi praktis ≤5 MHz.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Loop ialah lintasan arus pergi dan balik. A = luas loop; pendekatan persegi panjang: A ≈ ℓ × h, dengan ℓ panjang rute dan h jarak jalur pergi-balik. Profil rendah membatasi lengkungan, bukan menjamin induktansi tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Lintasan 50 mm, pisah 10 mm: A ≈ 500 mm². Pada 2,54 mm: A ≈ 127 mm², sekitar 25% nilai awal. Ukur panjang dan pisah, dekatkan jalur balik, buat belokan 90°, lalu inspeksi kawat dari atas dan samping sebelum daya. Luas hanya indikator geometri, bukan hitungan induktansi.</p>
<h4>Contoh &amp; latihan</h4><p>Rute sinyal 40 mm dengan balik berjarak 2,54 mm: A = 40 × 2,54 = 101,6 mm². Gambar dua belokan 90°; tandai persilangan berisiko menyentuh node lain dan ubah rute jika kontak atau kawat terangkat.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35). Rute breadboard bukan pengganti desain frekuensi tinggi.</p>
<h4>Keterkaitan</h4><p>Setelah Bab 2B (pemilihan jumper), sebelum Bab 2D (pemeriksaan isolasi node). Prototipe Arduino tetap mematuhi batas arus pin produsen.</p>
<h4>Kesalahan umum</h4><p>Kabel pendek tak selalu berarti loop kecil: jalur balik jauh memperbesar luas. Jangan menumpuk kawat, menariknya tegang hingga lepas dari klip, atau memakai kode warna sebagai bukti node tak tersambung.</p>
</details>
<details>
<summary><h3>D. Integrasi header male-to-female untuk modul breakout</h3></summary>
<p><strong>Brief:</strong> Petakan pin, rute jumper, dan cegah hubung singkat saat memasang breakout.</p>
<h4>Tujuan</h4><p>Tentukan orientasi header, peta pin-ke-breadboard berlabel, kontinuitas, dan polaritas sebelum daya diberikan.</p>
<h4>Poin bahasan</h4><ul><li>Male memiliki pin menonjol; female memiliki soket. Cocokkan pitch dan jumlah posisi dengan modul—jarak pin tidak selalu sama.</li><li>Petakan label modul ke baris breadboard (mis. GND, VCC, SDA, SCL); verifikasi dokumentasi, bukan urutan fisik saja.</li><li>Gunakan hitam untuk GND, merah untuk catu, warna lain untuk sinyal. Rute jumper pendek dan ortogonal; pisahkan catu dari sinyal bila memungkinkan.</li><li>Tanpa daya, uji kontinuitas tiap jalur dan pastikan VCC tidak tersambung tak sengaja ke GND. UNO R3 memakai logika 5 V; verifikasi kompatibilitas masukan modul.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; breadboard solderless: kawat inti tunggal 22–26 AWG, resistansi kontak sekitar 5–50 mΩ/klip, kapasitansi parasitik antar-strip beberapa pF, frekuensi praktis ≤5 MHz.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Header male-to-female ialah pasangan pin-soket lepas-pasang. “VCC → VCC” berlaku hanya jika tegangan catu cocok; GND adalah referensi bersama, bukan sinyal.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumper sinyal = jumlah pin sinyal terpakai; tambahkan catu dan GND sesuai kebutuhan. Contoh: 2 sinyal + VCC + GND = 4 jalur. Catat sumber, tujuan, warna, dan baris; pasang tanpa memaksa, uji kontinuitas serta polaritas sebelum menyalakan catu.</p>
<h4>Contoh &amp; latihan</h4><p>Petakan breakout I²C: SDA, SCL, VCC, GND menjadi 4 baris. Bedakan warna SDA/SCL, telusuri jalur fisik, tandai risiko VCC bersebelahan dengan GND, lalu tentukan pemeriksaan pra-daya.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Menerapkan jumper, kode warna, rute ortogonal, dan isolasi node dari Bab 2; setelah 2C dan sebelum 2E, mengaitkan perutean dengan pencegahan hubung singkat.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan label dan hanya mengandalkan orientasi; menyamakan VCC modul dengan 5 V; menyamakan warna catu dan sinyal; menguji saat rangkaian masih berdaya.</p>
</details>
<details>
<summary><h3>E. Daftar periksa pra-daya untuk mencegah hubung singkat dan polaritas terbalik</h3></summary>
<p><strong>Brief:</strong> Periksa jalur, polaritas, dan batas arus secara berurutan sebelum menyambungkan catu daya; utamakan verifikasi, bukan teori rangkaian.</p>
<h4>Tujuan</h4><p>Memeriksa breadboard dan Arduino tanpa daya, menemukan hubungan tak sengaja antara positif dan GND, serta menolak polaritas atau tegangan yang keliru.</p>
<h4>Poin bahasan</h4><ul>
<li>Petakan baris terminal dan rel dari penanda serta klip. Rel panjang dapat terputus di tengah; jangan anggap tersambung utuh.</li>
<li>Gunakan merah untuk positif, hitam untuk GND, warna lain untuk sinyal. Kode warna membantu inspeksi, bukan bukti polaritas benar.</li>
<li>Tanpa catu, periksa ujung jumper, komponen berkutub, dan kawat terbuka yang menyentuh node tetangga. Uji kontinuitas positif–GND; bunyi menetap perlu diselidiki sebelum daya dipasang.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; praktik umum breadboard solderless. Batas papan mengikuti sumber, bukan sasaran operasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Node ialah titik-titik yang terhubung listrik. Rel positif dan GND adalah node pasokan berbeda; VCC menandai catu positif. Polaritas menunjukkan arah sambungan sumber. Uji kontinuitas dilakukan tanpa daya.</p>
<h4>Rumus &amp; prosedur</h4><p>Lepas USB dan catu eksternal; cocokkan tegangan serta polaritas sumber dengan titik masuk; telusuri kabel sumber–rel–rangkaian; ukur resistansi positif ke GND. Jika mendekati 0 Ω atau kontinuitas menetap, periksa lagi. UNO R3: VIN rekomendasi 7–12 V, batas 6–20 V. Batas absolut I/O 40 mA bukan arus kerja; rekomendasi datasheet 20 mA per I/O.</p>
<h4>Contoh &amp; latihan</h4><p>UNO R3 memakai USB 5 V; merah ke rel positif, hitam ke GND. Jika meter membaca 0,2 Ω ant rel saat papan dan sumber dilepas, jangan sambungkan USB. Periksa jumper, rel yang menjembatani celah, dan orientasi komponen. Catat hasil sebelum dan sesudah satu jumper dicabut; tentukan apakah hubungan pendek masih ada.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded atau register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Menerapkan kode warna dan perutean Bab 2D sebagai gerbang pra-daya; Bab 3 memakai rangkaian yang lolos pemeriksaan.</p>
<h4>Kesalahan umum</h4><p>Menganggap warna menjamin polaritas atau semua lubang satu rel tersambung; menguji kontinuitas saat rangkaian berdaya; memasang sumber sebelum memastikan tidak ada hubungan rendah-resistansi antara positif dan GND.</p>
</details>
</details>


<details>
<summary><h2>Bab 3: Distribusi Daya, Decoupling, dan Grounding pada Papan Uji</h2></summary>

<p><strong>Catatan:</strong> Menguraikan cara memasok tegangan teregulasi ke breadboard, menempatkan kapasitor decoupling lokal, dan membentuk topologi ground bintang tanpa noise.</p>

<details>
<summary><h3>A. Pemisahan rel logika 5 V/3,3 V dari rel beban aktuator arus tinggi</h3></summary>
<p><strong>Brief:</strong> Pisahkan suplai logika dan aktuator; tentukan titik temu ground dan batas rel breadboard.</p>
<h4>Tujuan</h4><p>Gambar rel logika 5 V/3,3 V terpisah dari suplai aktuator. Satukan ground pada satu titik agar arus beban tidak melewati ground logika.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan keluaran teregulasi sesuai kebutuhan. Rel 5 V dan 3,3 V tidak disatukan. UNO R3: pin 3V3 maksimum 50 mA; arus DC rekomendasi per I/O 20 mA. Jangan menggerakkan motor atau solenoid dari pin I/O.</li><li>Suplai aktuator terpisah harus sesuai tegangan dan arus beban. Hubungkan negatifnya ke ground logika pada satu titik dekat sumber/distribusi; arus aktuator tidak boleh lewat ground logika.</li><li>Pasang kapasitor keramik 100 nF antara suplai dan ground, dekat pin suplai rangkaian logika. Pisahkan dan pendekkan jalur aktuator; breadboard solderless bukan distribusi daya arus tinggi.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet dan AVR042; spesifikasi umum breadboard solderless.</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>VLOG</em>: rel logika 5 V atau 3,3 V; <em>VACT</em>: suplai aktuator; <em>GNDLOG</em>/<em>GNDACT</em>: jalur balik. Titik bintang menghubungkan ground di satu lokasi, bukan rel positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar sumber, rel positif, beban, dan jalur balik. Ukur arus maksimum <em>IACT</em>; pilih suplai bertegangan sesuai aktuator dan kapasitas arus di atas kebutuhan beban. Jatuh tegangan kontak: ΔV = I × R. Pada 0,8 A dan 50 mΩ, ΔV = 0,04 V per kontak; ini tidak membuat klip breadboard layak untuk arus tersebut. Gunakan koneksi/distribusi daya sesuai. Ukur VLOG saat aktuator bekerja; pastikan ground logika bukan jalur arus beban.</p>
<h4>Contoh &amp; latihan</h4><p>UNO R3 mengendalikan modul 12 V, 0,8 A. Gambar rel positif terpisah: suplai logika 5 V dan modul 12 V; satukan GND pada satu titik. Tandai kapasitor 100 nF dekat rangkaian logika dan ukur kestabilan VLOG saat aktuator dinyalakan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, desain regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 2 dan mendahului Bab 3B; menetapkan jalur suplai dan ground sebelum decoupling lanjutan serta topologi ground papan uji.</p>
<h4>Kesalahan umum</h4><p>Menyatukan rel 5 V dan 3,3 V; menarik arus motor dari pin 3V3/I/O; menghubungkan ground hanya lewat jalur breadboard panjang; menganggap kapasitor 100 nF menggantikan suplai aktuator memadai.</p>
</details>
<details>
<summary><h3>B. Penempatan kapasitor decoupling keramik 100 nF dan bulk 10–470 µF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang penempatan kapasitor di breadboard untuk memasok arus transien lokal, bukan menjamin noise hilang.</p>
<h4>Poin bahasan</h4><ul><li>Pasang 100 nF sedekat mungkin ke pin suplai dan ground IC; sediakan satu per pin VCC/AVCC ATmega328P dengan sambungan pendek.</li><li>Pasang bulk 10–470 µF antara rail suplai dan ground, dekat masukan daya atau beban berubah; periksa polaritas dan tegangan kerja.</li><li>Periksa kontinuitas rail breadboard; ukur tegangan saat diam dan beban berubah.</li><li>Sumber: Arduino UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet dan AVR042; praktik breadboard solderless 22–26 AWG.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Decoupling menyediakan muatan lokal untuk perubahan arus. C: kapasitansi (F); I: arus (A); Δt: waktu (s); ΔV: perubahan tegangan. Keramik 100 nF melayani kebutuhan lokal berfrekuensi lebih tinggi; bulk menyimpan muatan lebih besar.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔV ≈ IΔt/C. Beban 20 mA selama 100 µs pada 100 µF memberi ΔV ≈ 0,02 V, dengan asumsi kapasitor ideal; ESR dan impedansi kabel diabaikan. Matikan daya, pasang keramik dekat IC melintang suplai–ground dan bulk dekat masukan daya; nyalakan, ukur rail di kedua lokasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada UNO 5 V, pasang 100 nF dekat IC logika dan 47 µF dekat masukan rail breadboard. Untuk 10 mA selama 50 µs pada 47 µF, ΔV ≈ 0,0106 V. Ukur tegangan saat beban beralih dan bandingkan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded atau register C++; soldering, flux, ESD (Buku 34); teori komponen pasif (Buku 38); regulator switching/linier (Buku 39); desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 3A tentang distribusi tegangan teregulasi dan mendahului Bab 3C tentang topologi ground bintang. Gunakan rail dan titik ground yang ditetapkan sebelumnya.</p>
<h4>Kesalahan umum</h4><p>Menjauhkan 100 nF dari IC, membalik bulk, atau menganggap rail breadboard tersambung sepanjang papan. Bulk besar tidak menggantikan sambungan pendek keramik lokal ataupun menjamin rail bebas gangguan.</p>
</details>
<details>
<summary><h3>C. Pola grounding bintang (star ground) untuk menekan ground bounce</h3></summary>
<p><strong>Brief:</strong> Pisahkan jalur balik agar arus beban tidak menggeser referensi rangkaian sensitif.</p>
<h4>Tujuan</h4><p>Gambar dan rakit ground bintang, perkirakan jatuh tegangan jalur balik, lalu ukur beda potensial ground saat beban berubah.</p>
<h4>Poin bahasan</h4><ul>
<li>Tempatkan satu titik bintang dekat terminal negatif sumber teregulasi; tarik cabang terpisah ke GND Arduino, sensor, dan beban.</li>
<li>Jangan alirkan arus beban melalui strip ground sensor. Resistansi klip breadboard sekitar 5–50 mΩ; 40 mA pada 25 mΩ menimbulkan 1 mV.</li>
<li>Gunakan jalur balik sensor tersendiri dan pendek. Sambungan berantai yang berbagi klip mengubah referensi saat arus beban berubah.</li>
<li>Ukur beda potensial GND Arduino–ground sensor saat beban mati dan aktif; catat kondisi, titik ukur, dan perubahan dalam mV.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet (A000066); Microchip ATmega328P Datasheet dan AVR042; praktik solderless breadboard (resistansi kontak sekitar 5–50 mΩ per klip).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ground bintang menghubungkan cabang balik tiap kelompok pada satu titik, bukan jalur bersama berarus kelompok lain. GND: referensi; R<sub>jalur</sub>: resistansi jalur balik; ΔV: beda potensial dua titik ground.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan resistif: ΔV = I × R<sub>jalur</sub>; 40 mA × 25 mΩ = 1 mV. Matikan daya, pilih titik dekat negatif sumber, lalu hubungkan cabang langsung ke GND Arduino, sensor, dan beban. Hidupkan rangkaian; ukur ΔV saat beban berubah. Model ini menghitung resistansi saja; perubahan arus cepat juga dapat menghasilkan tegangan pada induktansi jalur.</p>
<h4>Contoh &amp; latihan</h4><p>Rakit Arduino UNO 5 V, sensor analog, dan beban 40 mA. Bandingkan ground sensor yang berbagi klip dengan cabang bintang; ukur saat beban mati/aktif. Untuk jalur bersama 25 mΩ dan arus 40 mA, hitung perubahan resistif: 1 mV. Hasil ukur aktual dapat berbeda karena resistansi kontak dan jalur.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif mendalam, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Menerapkan distribusi daya dan decoupling Bab 3B; lanjutkan ke Bab 3D untuk pemeriksaan gangguan rangkaian rakitan.</p>
<h4>Kesalahan umum</h4><p>Jangan anggap seluruh rel breadboard tersambung: sebagian rel terputus di tengah. Periksa kontinuitas tanpa daya. Jangan satukan cabang sensor dan beban jauh dari titik bintang; jalur balik bersama tetap menimbulkan kopling.</p>
</details>
<details>
<summary><h3>D. Pemasangan modul breadboard power supply dan batas disipasi termalnya</h3></summary>
<p><strong>Brief:</strong> Pasang modul catu daya breadboard dengan keluaran 3,3 V atau 5 V, ground terkendali, dan periksa disipasi sebelum memasang beban.</p>
<h4>Tujuan</h4><p>Periksa orientasi modul, ukur tegangan rel, estimasi panas regulator linear, dan tentukan batas arus dari spesifikasi serta kondisi termal yang diketahui.</p>
<h4>Poin bahasan</h4><ul><li>Verifikasi label masukan, jumper 3,3/5 V, dan polaritas sebelum pemasangan. Rel positif dan ground breadboard dapat terputus di tengah; ukur tiap segmen.</li><li>Gunakan sumber sesuai spesifikasi modul. Keluaran 5 V modul tidak otomatis setara dengan pin 5 V Arduino UNO; jangan satukan dua keluaran 5 V tanpa rancangan pembagian arus.</li><li>Regulator linear: P=(Vin−Vout)×I. Pada Vin 9 V, Vout 5 V, I 0,10 A, P=0,40 W; nilai ini bukan jaminan aman tanpa batas termal modul.</li><li>Ukur keluaran tanpa dan dengan beban; catat tegangan, arus, suhu sekitar, dan kenaikan suhu modul. Hentikan uji bila tegangan menyimpang atau suhu terus naik.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; praktik umum solderless breadboard; periksa dokumentasi produsen untuk spesifikasi modul.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vin: tegangan masukan regulator; Vout: tegangan keluaran; I: arus beban; P: disipasi daya. Ground adalah jalur balik arus bersama. Kapasitas arus rel breadboard tidak otomatis diketahui.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P=(Vin−Vout)×I untuk regulator linear dan bandingkan dengan batas modul terdokumentasi. Sebelum menghubungkan Arduino, ukur polaritas dan Vout dengan multimeter. Hubungkan ground pada satu titik distribusi; sambungkan rel daya setelah kontinuitas dan tegangan kedua rel terverifikasi. Pada UNO, pin 3V3 dibatasi 50 mA dan arus DC rekomendasi per I/O 20 mA; keduanya bukan rating keluaran modul breadboard.</p>
<h4>Contoh &amp; latihan</h4><p>Masukan 9 V, keluaran 5 V, beban terukur 60 mA: P=(9−5)×0,06=0,24 W. Catat suhu setelah operasi stabil dan lanjutkan hanya jika batas termal produsen mengizinkan. Latihan: hitung ulang pada 100 mA; jangan naikkan beban jika rating belum diketahui.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded atau register C++, soldering, flux, ESD, teori komponen pasif, regulator switching atau linear secara mendalam, desain PCB, maupun EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 3C dan menyiapkan Bab 3E: setelah rel stabil, penempatan decoupling lokal dan topologi ground dapat ditentukan tanpa mengubah sambungan daya secara coba-coba.</p>
<h4>Kesalahan umum</h4><p>Menggeser jumper saat bertegangan, memasang modul terbalik, menganggap seluruh rel breadboard tersambung, memakai arus maksimum tanpa menghitung disipasi, atau langsung menyatukan keluaran USB dan modul 5 V.</p>
</details>
<details>
<summary><h3>E. Pengukuran penurunan tegangan IR drop sepanjang rel daya beban</h3></summary>
<p><strong>Brief:</strong> Ukur drop tegangan dari sumber ke beban pada rel breadboard, termasuk jalur balik ground.</p>
<h4>Tujuan</h4><p>Ukur tegangan kedua ujung rel saat beban aktif, hitung IR drop dan resistansi ekuivalen, lalu nilai kecukupan tegangan beban.</p>
<h4>Poin bahasan</h4><ul><li>Ukur tegangan titik masuk rel dan titik beban ketika beban aktif.</li><li>Pisahkan drop rel positif dan jalur balik; ukur beban pada terminal positif dan ground lokal beban.</li><li>Hukum Ohm mengaitkan arus, resistansi kontak, dan beda tegangan. Klip breadboard solderless sekitar 5–50 mΩ per klip; klip dan sambungan seri menambah resistansi jalur.</li><li>Bandingkan ground lokal beban dengan ground dekat sumber untuk menilai distribusi daya dan grounding bintang.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet dan AVR042; praktik serta spesifikasi umum solderless breadboard pada sumber primer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>IR drop ialah penurunan tegangan oleh arus pada resistansi: ΔV = I × R. I dalam ampere (A), R ohm (Ω), ΔV volt (V). V<sub>awal</sub> adalah tegangan pangkal rel; V<sub>beban</sub> tegangan di sambungan beban. ΔV/I memberi resistansi ekuivalen jalur terukur, bukan satu klip.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan multimeter mode volt DC, ukur V<sub>awal</sub> dan V<sub>beban</sub> saat beban menyala. Hitung ΔV = V<sub>awal</sub> − V<sub>beban</sub> dan R<sub>jalur</sub> = ΔV/I. Contoh: 5,00 V, 4,82 V, 0,12 A → ΔV = 0,18 V; R<sub>jalur</sub> = 0,18/0,12 = 1,5 Ω. Ukur juga beda potensial ground beban–ground sumber untuk mendeteksi drop jalur balik.</p>
<h4>Contoh &amp; latihan</h4><p>Target minimal 4,75 V; hasil 4,82 V memenuhi target dengan margin 0,07 V pada kondisi ukur. Latihan: V<sub>awal</sub> = 5,00 V, V<sub>beban</sub> = 4,70 V, I = 0,10 A. Hitung ΔV dan R<sub>jalur</sub>; tentukan apakah target 4,75 V tercapai.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching atau linier, desain PCB, maupun EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Lanjutkan Bab 3D tentang distribusi daya, decoupling, dan grounding; pengukuran menguji mutunya sebelum Bab 4.</p>
<h4>Kesalahan umum</h4><p>Mengukur tanpa beban; memakai ground sumber sebagai satu-satunya acuan tegangan beban; membalik polaritas perhitungan; atau menganggap resistansi seluruh jalur sebagai resistansi satu klip.</p>
</details>
</details>


<details>
<summary><h2>Bab 4: Pengenalan Perangkat Keras Arduino Uno R3</h2></summary>

<p><strong>Catatan:</strong> Membedah arsitektur fisik Arduino Uno Rev3 (SKU A000066), fungsi ATmega328P dan koprosesor ATmega16U2, serta peta pin resmi.</p>

<details>
<summary><h3>A. Topologi Uno R3: ATmega328P, ATmega16U2, osilator 16 MHz</h3></summary>
<p><strong>Brief:</strong> Peta komponen, fungsi, dan jalur USB serta pemrosesan Uno R3.</p>
<h4>Tujuan</h4><p>Identifikasi cip, sumber waktu, dan konektor Uno Rev3 SKU A000066; fokus pada topologi, bukan pemrograman.</p>
<h4>Poin bahasan</h4><ul>
<li>Diagram: USB → ATmega16U2 (USB-ke-serial) → serial → ATmega328P (fungsi utama); peran cip berbeda.</li>
<li>Osilator 16 MHz sebagai acuan waktu. Spesifikasi 328P: Flash 32 kB (0,5 kB bootloader), SRAM 2 kB, EEPROM 1 kB, logika 5 V; 14 pin digital, termasuk PWM D3, D5, D6, D9, D10, D11; masukan analog A0–A5.</li>
<li>Ilustrasikan papan 68,6 × 53,4 mm, 25 g; tandai USB, jack DC 2,1 × 5,5 mm, cip, pin daya, dan deret pin. Identifikasi posisi, bukan fungsi seluruh pin.</li>
<li>Suplai: VIN rekomendasi 7–12 V, batas 6–20 V; arus I/O rekomendasi 20 mA, batas absolut 40 mA—bukan sasaran operasi.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>“Uno R3” = papan; “328P” = ATmega328P; “16U2” = ATmega16U2. MHz menyatakan frekuensi, kB kapasitas memori. Panah menandai arah antarmuka, bukan arus atau tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar tampak atas, USB di kiri; labeli cip dan konektor menurut posisi. Contoh pembagi frekuensi: 16.000.000 siklus/detik ÷ 128 = 125.000 Hz = 125 kHz; bukan konfigurasi perangkat lunak.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sketsa, tandai 328P, 16U2, USB, jack DC, A0–A5, dan PWM D3, D5, D6, D9, D10, D11. Jelaskan jalur USB-ke-serial dan bedakan Flash 32 kB dari SRAM 2 kB.</p>
<h4>Batas Cakupan</h4><p>Di luar cakupan: pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), desain PCB/EMI lanjut (Buku 35). Arus sebatas pembacaan spesifikasi.</p>
<h4>Keterkaitan</h4><p>Setelah Bab 3, sebelum Bab 4B; menjadi orientasi peta pin resmi, tanpa mendahului fungsi tiap pin.</p>
<h4>Kesalahan umum</h4><p>Jangan sebut 16U2 cip utama, samakan USB dengan pemrograman langsung inti 328P, atau anggap seluruh Flash 32 kB tersedia bagi sketsa. 40 mA bukan arus kerja anjuran; A0–A5 bukan nomor pin digital.</p>
</details>
<details>
<summary><h3>B. Peta pin header JDIGITAL (D0–D13) dan JANALOG (A0–A5)</h3></summary>
<p><strong>Brief:</strong> Peta fungsi header Arduino Uno Rev3 untuk memilih pin dan memeriksa batas listrik prototipe.</p>
<h4>Tujuan</h4><p>Kenali pin digital/analog, fungsi ganda, dan kecocokan koneksi dengan batas listrik Uno R3.</p>
<h4>Poin bahasan</h4><ul><li>14 pin digital D0–D13; PWM (~): D3, D5, D6, D9, D10, D11. PWM bukan tegangan analog kontinu.</li><li>D0/RX, D1/TX: UART; D10/SS, D11/MOSI, D12/MISO, D13/SCK: SPI. LED bawaan pada D13.</li><li>A0–A5: 6 masukan analog, ADC 10-bit. A4/SDA dan A5/SCL melayani I²C.</li><li>Logika 5 V; rekomendasi maksimum 20 mA per I/O, batas absolut 40 mA per pin—bukan arus kerja.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>D = digital; A = kanal analog. ADC 10-bit menghasilkan 0–1023. Pada referensi nominal 5 V, langkah ideal 5/1024 = 0,00488 V ≈ 4,88 mV. Tanda ~ menandai PWM.</p>
<h4>Rumus &amp; prosedur</h4><p>Kode ADC ≈ tegangan masukan ÷ tegangan referensi × 1024 (rentang 0–1023). Masukan 2,50 V, referensi 5,00 V → sekitar 512. Cocokkan pin dengan periferal; sisakan D0/D1 untuk UART bila diperlukan. Jangan jadikan 40 mA sasaran kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Pasang tombol di D2, LED beresistor di D9, sensor analog di A0, dan perangkat I²C di A4/A5. D9 mendukung PWM; A4/A5 adalah SDA/SCL. Pastikan arus tiap I/O ≤ rekomendasi 20 mA.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Setelah Bab 4A (perangkat keras papan), sebelum Bab 4C (arsitektur); menjadi acuan perakitan breadboard.</p>
<h4>Kesalahan umum</h4><p>Mengira semua pin digital mendukung PWM, menyamakan PWM dengan DAC, atau membatasi A4/A5 pada masukan analog. Beban 40 mA terus-menerus melampaui rekomendasi per I/O.</p>
</details>
<details>
<summary><h3>C. Header ICSP 6-pin untuk pemrograman SPI dan bootloader</h3></summary>
<p><strong>Brief:</strong> Fungsi ICSP Uno R3, sasaran ATmega328P/ATmega16U2, pemrograman SPI, dan pemulihan bootloader.</p>
<h4>Tujuan</h4><p>Mengenali pin ICSP Uno R3 SKU A000066, membedakan header kedua chip, dan memeriksa koneksi sebelum pemrograman.</p>
<h4>Poin bahasan</h4><ul><li>ICSP ATmega328P: 2×3, pin 1 MISO, 2 VCC, 3 SCK, 4 MOSI, 5 RESET, 6 GND; cocokkan orientasi pin 1 dengan penanda papan.</li><li>MOSI, MISO, SCK adalah jalur SPI; RESET aktif-rendah memilih kondisi pemrograman, VCC catu target, GND referensi. ICSP mengakses mikrokontroler langsung, bukan unggah sketsa USB.</li><li>Uno R3 memakai ATmega328P sebagai mikrokontroler utama dan ATmega16U2 sebagai antarmuka USB. Header di tiap chip melayani sasaran berbeda.</li><li>Flash ATmega328P 32 kB mencakup bootloader 0,5 kB; ruang aplikasi tersisa 31,5 kB. ICSP dapat membakar bootloader; unggah USB biasanya memakai bootloader yang tersedia.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet dan AVR042.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ICSP (In-Circuit Serial Programming), juga disebut ISP, ialah pemrograman serial pada rangkaian. Nomor pin merujuk konektor, bukan pin digital Arduino.</p>
<h4>Rumus &amp; prosedur</h4><p>Matikan catu, cocokkan pin 1 dan keenam sinyal, periksa kontinuitas GND, tegangan target 5 V, serta arah kabel sebelum memberi daya. Pilih ATmega328P untuk bootloader Uno. Jangan gabungkan dua sumber VCC kecuali rancangan programmer mengizinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Tandai pin 1–6, kelompokkan MOSI/MISO/SCK, RESET, VCC, GND. Hitung: 32 kB − 0,5 kB = 31,5 kB ruang aplikasi.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 4B tentang komponen papan, mendahului Bab 4D tentang peta pin; peta pin membedakan nama digital dari sinyal ICSP.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua header ICSP terhubung ke ATmega328P, membalik konektor tanpa memeriksa pin 1, atau menyamakan MOSI/MISO dengan nomor pin digital. Akibatnya pemrograman gagal atau kabel menuju chip yang keliru.</p>
</details>
<details>
<summary><h3>D. Rangkaian reset otomatis, jalur RESET-EN, dan tombol reset</h3></summary>
<p><strong>Brief:</strong> Telusuri reset Arduino Uno Rev3 (SKU A000066), dari USB hingga RESET ATmega328P; tanpa pemrograman.</p>
<h4>Tujuan</h4><p>Bedakan reset manual/otomatis, jelaskan kapasitor kopling dan RESET-EN, serta estimasikan konstanta waktu dari nilai komponen.</p>
<h4>Poin bahasan</h4><ul><li>ATmega16U2 menangani USB-serial. Transisi DTR komputer dikopel melalui kapasitor 100 nF ke RESET ATmega328P, memicu pulsa rendah saat unggah atau koneksi serial tertentu.</li><li>RESET aktif-rendah: tombol menghubungkannya ke GND. Pull-up mempertahankan level tinggi saat tombol terbuka; pull-up eksternal 10 kΩ direkomendasikan untuk ATmega328P.</li><li>RESET-EN ialah jumper solder untuk reset otomatis USB. Membukanya menonaktifkan pemicu otomatis, bukan tombol reset.</li><li>Estimasi: 10 kΩ × 100 nF = 1 ms; ini konstanta waktu, bukan durasi pulsa pasti. Bentuk dan durasi aktual bergantung pada rangkaian dan transisi DTR.</li><li>Sumber: Arduino® UNO R3 Official Datasheet dan skema Uno Rev3; Microchip ATmega328P Datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>RESET: masukan aktif-rendah; DTR: sinyal kendali serial antarmuka USB; GND: referensi 0 V. RESET-EN menandai jumper reset otomatis, bukan pin I/O. Kapasitor kopling meneruskan perubahan tegangan sesaat, bukan level DTR tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>Orde waktu: τ = R × C. R = 10.000 Ω, C = 0,0000001 F, maka τ = 0,001 s = 1 ms. Telusuri DTR, kapasitor seri, simpul RESET, pull-up, tombol ke GND, dan jumper RESET-EN; jangan tafsirkan τ sebagai lebar pulsa terukur.</p>
<h4>Contoh &amp; latihan</h4><p>Tombol ditekan: RESET rendah dan ATmega328P di-reset. Tombol dilepas: pull-up mengembalikan RESET tinggi. Tandai jalur DTR-ke-RESET pada skema; prediksi efek RESET-EN terbuka pada unggah otomatis dan bedakan dari reset manual.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded atau register C++; soldering, flux, ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 4C, mendahului Bab 4E. Kaitkan peta RESET dengan ATmega328P, ATmega16U2, dan koneksi USB pada arsitektur fisik Uno R3.</p>
<h4>Kesalahan umum</h4><p>RESET bukan pin digital D0–D13; RESET-EN bukan tombol. Kapasitor 100 nF tidak menetapkan pulsa tepat 1 ms. Membuka RESET-EN menonaktifkan reset otomatis, bukan manual.</p>
</details>
<details>
<summary><h3>E. Dimensi mekanis 68,6 × 53,4 mm, lubang baut, dan kompatibilitas casing</h3></summary>
<p><strong>Brief:</strong> Verifikasi jejak Arduino Uno Rev3 untuk memilih casing atau dudukan; bedakan dimensi papan dari koordinat lubang pemasangan.</p>
<h4>Tujuan</h4><p>Gunakan dimensi nominal untuk menilai ruang casing dan cocokkan geometri lubang dengan gambar mekanis resmi atau papan aktual.</p>
<h4>Poin bahasan</h4><ul><li>SKU A000066 berukuran 68,6 × 53,4 mm; luas persegi panjang pembungkus = 3.663,24 mm². Dimensi ini bukan jarak antarlubang.</li><li>Jangan menebak diameter atau koordinat lubang. Verifikasi gambar mekanis/CAD sesuai revisi papan; periksa kepala baut, spacer, tinggi komponen, konektor, dan orientasi.</li><li>Ruang dalam 75 × 60 mm, papan terpusat: margin tiap sisi panjang (75−68,6)/2 = 3,2 mm; tiap sisi lebar (60−53,4)/2 = 3,3 mm. Konektor mungkin tetap tidak muat.</li><li>Sumber: Arduino® UNO R3 Official Datasheet, SKU A000066 (dimensi); gambar mekanis/CAD resmi Arduino (lubang); pengukuran casing (ruang dalam).</li></ul>
<h4>Definisi &amp; notasi</h4><p>L = 68,6 mm (panjang nominal), W = 53,4 mm (lebar nominal). Ruang dalam ialah bidang bebas casing, bukan ukuran luarnya. Ukur koordinat lubang dari tepi acuan yang sama pada papan dan gambar mekanis.</p>
<h4>Rumus &amp; prosedur</h4><p>Papan terpusat: margin per sisi panjang = (panjang ruang dalam − L)/2; margin per sisi lebar = (lebar ruang dalam − W)/2. Pastikan keduanya positif, lalu verifikasi koordinat dan diameter lubang serta ruang konektor. Perhitungkan toleransi casing dan metode pemasangan; dimensi nominal bukan toleransi produksi.</p>
<h4>Contoh &amp; latihan</h4><p>Ruang 75 × 60 mm menghasilkan margin 3,2 mm dan 3,3 mm. Ukur ruang bebas, bandingkan koordinat lubang dengan gambar resmi, lalu catat selisih serta potensi gangguan port USB dan jack DC.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35). Tidak menetapkan ukuran lubang tanpa verifikasi.</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 4D dan sebelum Bab 4F. Pemeriksaan casing melengkapi pengenalan fisik Uno Rev3; dimensi tidak mengubah fungsi ATmega328P, ATmega16U2, atau peta pin.</p>
<h4>Kesalahan umum</h4><p>Menyamakan dimensi papan dengan jarak antarlubang, mengukur sisi luar casing, mengabaikan tonjolan konektor, atau menyimpulkan lubang cocok hanya dari margin positif.</p>
</details>
<details>
<summary><h3>F. Antarmuka USB-B Arduino Uno Rev3 dan polyfuse 500 mA</h3></summary>
<p><strong>Brief:</strong> Telusuri konektor USB-B, komunikasi USB, dan perlindungan arus lebih Uno Rev3 SKU A000066. Rating polyfuse bukan jatah arus beban eksternal.</p>
<h4>Tujuan</h4><p>Identifikasi peran USB-B dan ATmega16U2; hitung beban dari USB dan nilai risikonya terhadap ambang perlindungan 500 mA.</p>
<h4>Poin bahasan</h4><ul><li>USB-B menghubungkan papan ke host USB; ATmega16U2 menangani komunikasi USB-ke-serial, sedangkan ATmega328P menjalankan fungsi utama papan.</li><li>Polyfuse USB berating 500 mA melindungi dari arus lebih. Setelah gangguan dihilangkan dan komponen mendingin, fuse dapat pulih; rating ini bukan jaminan arus tersedia bagi rangkaian eksternal.</li><li>Jumlahkan arus papan dan seluruh beban USB. Contoh: 420 mA berjarak 80 mA dari rating 500 mA; pertimbangkan toleransi serta arus awal.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066), keterangan ATmega328P, ATmega16U2, antarmuka USB, dan polyfuse USB 500 mA.</li></ul>
<h4>Definisi &amp; notasi</h4><p>USB-B ialah bentuk konektor; host ialah komputer atau sumber USB. Polyfuse adalah sekering polimer yang resistansinya naik saat arus lebih dan dapat pulih setelah gangguan diatasi. Rating 500 mA berlaku untuk perlindungan USB, bukan batas arus tiap pin I/O.</p>
<h4>Rumus &amp; prosedur</h4><p>I<sub>total</sub> = I<sub>papan</sub> + ΣI<sub>beban</sub>. Ambil arus modul dari lembar data, jumlahkan, lalu bandingkan dengan 500 mA. Jika mendekati atau melampaui nilai itu, kurangi beban USB atau gunakan catu eksternal sesuai. Polyfuse bukan pengatur arus.</p>
<h4>Contoh &amp; latihan</h4><p>Beban 60 mA, 90 mA, dan 110 mA berjumlah 260 mA. Tambahkan 120 mA untuk papan dan perangkat lain: total 380 mA, berselisih 120 mA dari 500 mA. Latihan: ganti beban 110 mA dengan 240 mA; hitung total dan tentukan tindakan lebih aman.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded atau register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 4E dan mendahului Bab 5. Kaitkan dengan peta pin Uno dan bedakan jalur USB dari pin catu daya; gunakan datasheet Uno R3 untuk spesifikasi resmi.</p>
<h4>Kesalahan umum</h4><p>Jangan anggap 500 mA pasti tersedia bagi beban, polyfuse sebagai pembatas presisi, atau USB-B sebagai pelaksana program ATmega328P. Bedakan konektor, koprosesor USB-ke-serial, dan perlindungan suplai.</p>
</details>
</details>


<details>
<summary><h2>Bab 5: Pohon Daya dan Batas Arus Pin Arduino Uno R3</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan jalur masuk daya USB, jack DC, dan pin VIN serta batas listrik absolut ATmega328P agar tidak merusak papan.</p>

<details>
<summary><h3>A. Switching otomatis VUSB–SPX1117M3-L-5</h3></summary>
<p><strong>Brief:</strong> Kenali pemilihan sumber 5 V Uno R3; USB dan regulator bukan keluaran yang boleh diparalelkan sembarang.</p>
<h4>Tujuan</h4><p>Bedakan VUSB dari jack DC/VIN, telusuri regulator SPX1117M3-L-5, dan estimasi arus tanpa menyamakan rating konektor dengan batas I/O.</p>
<h4>Poin bahasan</h4><ul><li>USB melewati polyfuse 500 mA; ini rating proteksi, bukan arus terjamin bagi rangkaian eksternal.</li><li>Jack 2,1 × 5,5 mm atau VIN memberi masukan regulator; SPX1117M3-L-5 menghasilkan 5 V. VIN rekomendasi 7–12 V; batas spesifikasi papan 6–20 V.</li><li>Switching memilih jalur daya papan; jangan satukan keluaran USB dan eksternal. Jangan tetapkan ambang atau komponen pemilih tanpa skematik.</li><li>ATmega328P: I/O rekomendasi 20 mA, absolut 40 mA; total absolut VCC/GND 200 mA. Nilai absolut bukan target operasi.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>VUSB: tegangan dari USB; VIN: masukan catu eksternal; jack DC: konektor daya eksternal. 5 V ialah jalur catu papan, bukan jaminan tiap I/O. SPX1117M3-L-5 ialah regulator 5 V Uno R3.</p>
<h4>Rumus &amp; prosedur</h4><p>P<sub>rugi</sub> ≈ (V<sub>in</sub> − 5 V) × I<sub>beban</sub>. Contoh 9 V, 0,10 A: 0,40 W, bukan batas termal. Identifikasi sumber, ukur tegangan, catat arus; bandingkan I/O dengan rekomendasi 20 mA dan total absolut 200 mA. Polyfuse 500 mA bukan kapasitas pin.</p>
<h4>Contoh &amp; latihan</h4><p>Jack 9 V, LED eksternal 12 mA: (9 − 5) × 0,012 = 0,048 W. Arus LED di bawah rekomendasi 20 mA/I/O; belum termasuk konsumsi papan dan beban lain.</p>
<h4>Batas Cakupan</h4><p>Di luar pemrograman/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), teori regulator (Buku 39), serta desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 4, sebelum Bab 5B; alur daya menjadi pijakan untuk pohon daya dan batas arus pin.</p>
<h4>Kesalahan umum</h4><p>Menganggap polyfuse 500 mA sebagai batas tiap pin; menyebut VIN 6–20 V sebagai rekomendasi; menyatukan dua sumber 5 V; atau memakai 40 mA/I/O dan 200 mA total sebagai arus kerja yang disarankan.</p>
</details>
<details>
<summary><h3>B. Rentang VIN rekomendasi 7–12 V dan batas disipasi panas regulator</h3></summary>
<p><strong>Brief:</strong> Pilih VIN sesuai rekomendasi UNO R3; estimasi disipasi untuk menilai panas, bukan menetapkan kapasitas arus.</p>
<h4>Tujuan</h4><p>Bedakan VIN rekomendasi 7–12 V dari batas papan 6–20 V, hitung perkiraan panas regulator, dan evaluasi sumber bertegangan lebih rendah saat regulator panas.</p>
<h4>Poin bahasan</h4><ul><li>7–12 V adalah rekomendasi Arduino UNO R3; 6–20 V adalah batas tercantum, bukan sasaran rutin.</li><li>VIN/jack DC memasok regulator 5 V SPX1117M3-L-5; beban pada jalur 5 V menambah disipasi. Pada arus sama, VIN 12 V lebih panas daripada 7 V.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); datasheet Microchip ATmega328P untuk membedakan batas MCU dan regulator papan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>VIN: masukan eksternal via pin VIN atau jack DC; VOUT: keluaran regulator nominal 5 V; I: arus beban regulator (A); P: perkiraan disipasi panas (W). Batas arus pin MCU bukan batas keluaran regulator.</p>
<h4>Rumus &amp; prosedur</h4><p>P ≈ (VIN − 5 V) × I. Estimasikan arus total dari regulator, hitung P, lalu uji suhu pada kondisi nyata. VIN 9 V, I 0,10 A: P ≈ (9 − 5) × 0,10 = 0,40 W. VIN 12 V, arus sama: P ≈ 0,70 W. Ini estimasi, bukan batas aman; suhu bergantung pada papan, lingkungan, dan pendinginan. Kurangi VIN atau beban bila panas. Jangan simpulkan arus aman dari rumus.</p>
<h4>Contoh &amp; latihan</h4><p>VIN 7 V, beban 150 mA: (7 − 5) × 0,15 = 0,30 W. Pada 12 V dan beban sama: 1,05 W. Jelaskan mengapa angka ini belum membuktikan kondisi aman tanpa pengukuran suhu.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas embedded/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Setelah Bab 5A (jalur masuk daya), sebelum Bab 5C (batas arus pin); kaitkan VIN dengan sumber dan beban prototipe breadboard.</p>
<h4>Kesalahan umum</h4><p>Menganggap 20 V sebagai rekomendasi; mengira regulator menyediakan arus tanpa batas selama VIN 7–12 V; atau menyamakan batas absolut MCU 200 mA dengan kapasitas regulator 5 V.</p>
</details>
<details>
<summary><h3>C. Batas arus per pin I/O (20 mA rekomendasi, 40 mA absolut) dan total die 200 mA</h3></summary>
<p><strong>Brief:</strong> Hitung arus beban Uno R3, cek batas per pin dan total ATmega328P, lalu pilih rancangan aman sebelum merangkai breadboard.</p>
<h4>Tujuan</h4><p>Batasi desain hingga 20 mA per pin; hindari 40 mA absolut dan jaga arus gabungan VCC/GND jauh di bawah 200 mA absolut.</p>
<h4>Poin bahasan</h4><ul><li>Arus pin keluar saat HIGH, masuk saat LOW; 20 mA ialah rekomendasi, bukan target wajib.</li><li>40 mA per pin dan 200 mA total VCC/GND ialah batas absolut, bukan operasi berkelanjutan. Lolos batas total tidak membenarkan pin melebihi 20 mA.</li><li>Untuk LOW, cek batas sink 100 mA per grup pin; batas ini tidak mengganti batas per pin atau total die.</li><li>Hitung semua arus yang ditarik dari/disalurkan ke pin; kapasitas catu 5 V papan berbeda dari batas arus pin.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (A000066); Microchip ATmega328P Datasheet dan AVR042.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I<sub>pin</sub> ialah arus satu pin (mA); I<sub>total</sub> jumlah arus VCC/GND ATmega328P (mA). Batas 200 mA berlaku pada die, bukan per pin atau seluruh konektor Uno.</p>
<h4>Rumus &amp; prosedur</h4><p>LED seri: I = (V<sub>pin</sub> − V<sub>f</sub>)/R. Dengan V<sub>pin</sub> ≈ 5 V, V<sub>f</sub> = 2 V, R = 220 Ω: (5 − 2)/220 = 0,0136 A ≈ 13,6 mA. Jumlahkan arus beban untuk cek awal; desain per pin ≤20 mA, sisakan margin, jangan jadikan 40 mA atau 200 mA sasaran.</p>
<h4>Contoh &amp; latihan</h4><p>Empat LED, masing-masing 13,6 mA, menarik total ≈54,4 mA; tiap pin di bawah 20 mA. Latihan: untuk 5 V, V<sub>f</sub> = 2 V, R = 330 Ω, hitung arus per LED dan total tiga kanal identik; bandingkan per kanal dengan 20 mA.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Setelah Bab 5B (jalur daya), sebelum Bab 5D; kaitkan cek arus pin dengan pemilihan beban breadboard dan batas catu pada subbab sekitar.</p>
<h4>Kesalahan umum</h4><p>Menganggap 40 mA aman normal, 200 mA boleh pada satu pin, atau cukup menjumlahkan LED tanpa cek tiap kanal. Resistor seri membatasi arus; jangan hubungkan LED langsung ke pin.</p>
</details>
<details>
<summary><h3>D. Kapasitas pin 3V3 (50 mA) dan fungsi referensi tegangan IOREF</h3></summary>
<p><strong>Brief:</strong> Nilai anggaran arus pin 3V3 Uno R3 dan bedakan IOREF sebagai acuan logika, bukan catu beban.</p>
<h4>Tujuan</h4><p>Hitung arus total beban 3V3, uji batas 50 mA, dan jelaskan fungsi IOREF.</p>
<h4>Poin bahasan</h4><ul><li>Batas keluaran pin 3V3 Uno R3 ialah 50 mA; itu batas maksimum, bukan jatah wajib.</li><li>Inventarisasi arus maksimum setiap modul, termasuk kondisi puncak, lalu jumlahkan.</li><li>IOREF memberi acuan logika 5 V pada Uno R3 untuk shield yang mengenali tegangan kerja papan; bukan pin catu beban.</li><li>Audit: 12 mA + 18 mA + 8 mA = 38 mA; sisa 12 mA dari batas 50 mA.</li><li>Sumber: Arduino® UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I<sub>3V3</sub> ialah arus total pin 3V3; I<sub>beban</sub> ialah arus satu modul. IOREF ialah acuan tegangan logika papan (Uno R3: 5 V). Batas 50 mA hanya untuk pin 3V3, bukan kapasitas IOREF.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung I<sub>total</sub> = Σ I<sub>beban</sub>; pastikan I<sub>total</sub> ≤ 50 mA dengan arus maksimum modul, bukan hanya nilai tipikal. Jika melebihi batas, jangan pasok semua beban dari 3V3; gunakan catu sesuai dan cocokkan tegangan serta ground. Jangan simpulkan kapasitas arus IOREF dari batas 3V3.</p>
<h4>Contoh &amp; latihan</h4><p>A: 15 mA, B: 22 mA, C: 9 mA; total 46 mA, sisa 4 mA dari 50 mA. Jika D menambah 7 mA, hitung total baru dan tentukan apakah batas terpenuhi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux, ESD, komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 5C tentang jalur daya, mendahului Bab 5E, dan melengkapi pemeriksaan batas arus pin I/O di Bab 5.</p>
<h4>Kesalahan umum</h4><p>Memakai 50 mA sebagai batas per modul, bukan total; menjumlahkan arus tipikal saat nilai maksimum tersedia; memakai IOREF sebagai catu; atau mengira IOREF mengubah logika Uno R3 menjadi 3,3 V.</p>
</details>
<details>
<summary><h3>E. Bahaya back-powering lewat pin I/O atau injeksi langsung ke rel 5V</h3></summary>
<p><strong>Brief:</strong> Kenali arus yang menyalakan sebagian papan saat sumber utama mati; cegah pembebanan tak terkendali pada I/O dan rel 5V.</p>
<h4>Tujuan</h4><p>Bedakan daya USB, jack DC/VIN, dan pin 5V; kenali risiko tegangan pada I/O saat Uno mati; pilih satu sumber untuk pengujian.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan I/O dari perangkat berdaya dapat melewati struktur proteksi pin ke rel catu ATmega328P, menyalakan sebagian mikrokontroler atau papan saat sumber utama dilepas.</li><li>Arus I/O 20 mA adalah rekomendasi per pin; 40 mA batas absolut, bukan target. Batas absolut total VCC/GND ATmega328P 200 mA. Batas ini tidak menjamin keamanan saat papan mati.</li><li>Injeksi ke pin 5V melewati regulator. Tegangan salah, polaritas terbalik, atau sumber bersamaan dapat merusak papan atau memicu arus balik; pin 5V bukan masukan berproteksi regulator.</li><li>Uji dengan satu sumber. Matikan kedua sisi sebelum memasang atau memindah kabel I/O; ukur rel 5V dan pastikan tak ada tegangan sisa dari perangkat eksternal.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>Back-powering</em>: daya tak disengaja ke rel/rangkaian melalui jalur selain masukan yang dirancang. I/O: pin digital atau analog. VCC: rel catu mikrokontroler; rel 5V Uno adalah distribusi daya, bukan masukan yang boleh dipaksa tanpa memeriksa sumber lain.</p>
<h4>Rumus &amp; prosedur</h4><p>Arus resistor seri: I = (V<sub>sumber</sub> − V<sub>pin</sub>)/R. Contoh: 5 V melalui 1 kΩ ke pin yang dianggap 0 V menghasilkan 5 mA. Ini bukan jaminan aman; periksa tegangan pin, jalur arus, keadaan catu, dan batas injeksi pada datasheet. Matikan semua sumber; hubungkan daya papan, hidupkan perangkat eksternal, ukur rel 5V dan arus sebelum menyambungkan sinyal. Hentikan jika I/O menaikkan rel saat papan mati.</p>
<h4>Contoh &amp; latihan</h4><p>Uno tanpa USB/jack terhubung ke keluaran 5 V perangkat lain lewat 1 kΩ. Estimasi 5 mA (pin dianggap 0 V), tetapi arus dapat mengangkat rel. Gambarkan jalur arus dan tentukan urutan sambung-putus agar kedua perangkat mati tidak saling memberi daya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 5D tentang jalur dan batas daya Uno; menyiapkan pemeriksaan sambungan sebelum perakitan rangkaian Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menganggap 40 mA batas kerja; resistor seri selalu mencegah back-powering; pin 5V aman tanpa memeriksa USB; atau papan mati berarti rel bebas tegangan.</p>
</details>
</details>


<details>
<summary><h2>Bab 6: Pengenalan Perangkat Keras Arduino Mega 2560 Rev3</h2></summary>

<p><strong>Catatan:</strong> Mengulas keunggulan perangkat keras Arduino Mega 2560 Rev3 (SKU A000067) untuk prototipe berjumlah I/O besar, multipel UART, dan beban memori tinggi.</p>

<details>
<summary><h3>A. Arsitektur ATmega2560 (256 kB Flash, 8 kB SRAM, 4 kB EEPROM)</h3></summary>
<p><strong>Brief:</strong> Kapasitas ATmega2560 sebagai dasar memilih Mega 2560 Rev3 untuk prototipe ber-I/O, serial, atau memori lebih besar daripada UNO R3.</p>
<h4>Tujuan</h4><p>Bedakan fungsi Flash, SRAM, EEPROM dan kaitkan kapasitasnya dengan batas prototipe. SKU A000067 memakai ATmega2560 sebagai mikrokontroler utama dan ATmega16U2 sebagai antarmuka USB.</p>
<h4>Poin bahasan</h4><ul>
<li>Flash 256 kB menyimpan program; 8 kB untuk bootloader, tersisa 248 kB untuk program.</li>
<li>SRAM 8 kB ialah ruang kerja sementara: 4 kali UNO R3 (2 kB), tetapi tetap perlu dianggarkan.</li>
<li>EEPROM 4 kB menyimpan data persisten setelah daya dilepas: 4 kali UNO R3 (1 kB).</li>
<li>Mega: 16 MHz, 54 digital I/O, 16 input analog, 4 UART; UNO: 14 digital I/O, 6 input analog, 1 UART. Sumber: Arduino® Mega 2560 Rev3 Official Datasheet, SKU A000067; Arduino® UNO R3 Official Datasheet, SKU A000066.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Flash: memori program nonvolatil; SRAM: memori kerja volatil; EEPROM: memori data nonvolatil. kB mengikuti penulisan datasheet. Kapasitas memori bukan jumlah pin atau kecepatan eksekusi.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio Mega/UNO: Flash 256/32 = 8 kali, SRAM 8/2 = 4 kali, EEPROM 4/1 = 4 kali. Flash program perkiraan: 256 − 8 = 248 kB. Angka perbandingan datasheet bukan jaminan kapasitas bebas pada setiap konfigurasi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk prototipe dengan empat perangkat serial dan setelan yang bertahan setelah daya mati, Mega menyediakan 4 UART, SRAM 8 kB untuk data kerja, dan EEPROM 4 kB untuk data persisten. Latihan: selisih SRAM Mega–UNO = 8 − 2 = 6 kB.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++; soldering, flux, ESD (Buku 34); komponen pasif (Buku 38); regulator switching/linier (Buku 39); atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 5, sebelum Bab 6B. Gunakan kapasitas dan jumlah antarmuka untuk memilih Mega pada prototipe ber-I/O besar; ini bukan panduan perakitan.</p>
<h4>Kesalahan umum</h4><p>Jangan hitung seluruh 256 kB sebagai ruang program tanpa mengurangi bootloader 8 kB; SRAM tidak menyimpan data setelah daya mati; empat UART bukan empat port USB.</p>
</details>
<details>
<summary><h3>B. Tata letak 54 pin digital, 15 kanal PWM, dan 16 input analog</h3></summary>
<p><strong>Brief:</strong> Peta I/O Mega 2560 Rev3 untuk merencanakan prototipe; PWM bukan keluaran analog.</p>
<h4>Tujuan</h4><p>Inventarisasi 54 pin digital, 15 pin PWM, dan hingga 16 input analog pada SKU A000067. Peta ini untuk identifikasi dan perencanaan kabel, bukan pengganti datasheet.</p>
<h4>Poin bahasan</h4><ul><li>D0–D53: 54 I/O digital; PWM pada D2–D13 (12) dan D44–D46 (3), total 15 kanal.</li><li>A0–A15: 16 input analog. Sepuluh sensor pada A0–A9 menyisakan A10–A15 (6 input).</li><li>Catat nama pin, fungsi, tujuan kabel, dan konflik. UART: 0/1, 19/18, 17/16, 15/14; sisihkan pin sebelum alokasi I/O umum.</li><li>Sumber: Arduino® Mega 2560 Rev3 Official Datasheet, SKU A000067; spesifikasi umum solderless breadboard.</li></ul>
<h4>Definisi &amp; notasi</h4><p>D0–D53 = nomor pin digital; A0–A15 = kanal analog. PWM memodulasi lebar pulsa pada pin digital bertanda, bukan DAC atau tegangan analog kontinu. SPI: pin 50–53; I2C: 20 (SDA)/21 (SCL). Tandai fungsi bersama pada peta.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan kebutuhan digital, PWM, dan analog; tandai fungsi bersama agar pin tidak dihitung dua kali. Contoh: 8 digital biasa + 4 PWM + 10 analog = 22 penetapan fungsi, tetapi belum tentu 22 pin unik jika bertumpang tindih. Verifikasi dengan pinout resmi. Breadboard: kawat inti tunggal 22–26 AWG, kontak klip sekitar 5–50 mΩ, kapasitansi antar-strip beberapa pF; praktik dibatasi sekitar 5 MHz.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 3 LED PWM, 8 tombol digital, dan 6 sensor analog: pilih 3 pin PWM, 8 pin digital bebas konflik, serta A0–A5. Sisa: 12 kanal PWM dan 10 input analog. Tandai pin yang berbagi UART, SPI, atau I2C.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded atau register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 6A dan menyiapkan Bab 6C; peta pin menjadi dasar pemilihan sambungan prototipe Mega.</p>
<h4>Kesalahan umum</h4><p>D2–D13 berisi 12 pin PWM, bukan 13; D44–D46 menambah 3. PWM bukan keluaran analog, dan A0–A15 adalah 16 input analog, bukan pin PWM.</p>
</details>
<details>
<summary><h3>C. Empat port UART perangkat keras (Serial0–Serial3) dan aplikasi multi-perangkat</h3></summary>
<p><strong>Brief:</strong> Pilih dan hubungkan empat UART Mega 2560 Rev3 untuk perangkat serial; petakan port, pin, baud rate, dan ground bersama.</p>
<h4>Tujuan</h4><p>Kenali TX/RX Serial0–Serial3, bedakan UART dari USB, dan rancang koneksi multi-perangkat.</p>
<h4>Poin bahasan</h4><ul>
<li>Mega 2560 Rev3 (SKU A000067), ATmega2560 16 MHz, memiliki empat UART: Serial0 RX0/TX0 pin 0/1; Serial1 pin 19/18; Serial2 pin 17/16; Serial3 pin 15/14.</li>
<li>UART asinkron memakai TX/RX silang (TX→RX, RX→TX) dan ground bersama. Cocokkan baud rate serta tegangan logika; jangan lampaui batas tegangan papan.</li>
<li>Serial0 terhubung ke USB melalui ATmega16U2; Serial1–Serial3 cocok untuk periferal. Contoh: Serial0 pemantauan USB, Serial1 GPS, Serial2 modem, Serial3 perangkat ketiga. Tetapkan baud rate sesuai spesifikasi perangkat.</li>
<li>Sumber: Arduino® Mega 2560 Rev3 Official Datasheet, SKU A000067; Arduino® UNO R3 Official Datasheet, SKU A000066 (pembanding jumlah UART).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>UART ialah antarmuka serial asinkron TX (kirim)/RX (terima). Nomor pin papan berbeda dari nomor kanal: Serial2 memakai RX2 pin 17 dan TX2 pin 16. Mega memiliki 54 pin digital I/O, bukan 54 UART.</p>
<h4>Rumus &amp; prosedur</h4><p>Format 8N1 memakai 10 bit/byte (bit awal, 8 data, bit henti). Waktu/byte ≈ 10/baud: 9.600 bit/s ≈ 1,04 ms; maksimum teoritis ≈ 960 byte/s. Catat baud tiap perangkat, alokasikan UART, silang TX/RX, satukan ground, lalu verifikasi tegangan logika sebelum daya diberikan.</p>
<h4>Contoh &amp; latihan</h4><p>Petakan GPS 9.600 bit/s ke Serial1, modem 115.200 bit/s ke Serial2, dan alat ukur 9.600 bit/s ke Serial3; tandai Serial0 untuk USB. Waktu transmisi teoritis/byte: 1,04 ms pada 9.600 bit/s dan 86,8 µs pada 115.200 bit/s. Periksa kebutuhan konverter level tegangan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 6B (sumber daya dan pin), sebelum Bab 6D. Kaitkan pemilihan UART dengan inventaris perangkat dan kebutuhan I/O besar Bab 6.</p>
<h4>Kesalahan umum</h4><p>TX ke TX, ground tidak disatukan, Serial0 dipakai tanpa mempertimbangkan USB, atau menganggap empat UART berarti empat port USB. Baud rate berbeda dan tegangan logika tak cocok menggagalkan komunikasi.</p>
</details>
<details>
<summary><h3>D. Relokasi pin SPI (50–53) dan I2C (20–21) dibandingkan Uno R3</h3></summary>
<p><strong>Brief:</strong> Pemetaan ulang SPI dan I2C saat prototipe berpindah dari Uno R3 ke Mega 2560 Rev3.</p>
<h4>Tujuan</h4><p>Identifikasi pin antarpapan, relokasi kabel sesuai fungsi, dan periksa konflik dengan rangkaian lain.</p>
<h4>Poin bahasan</h4><ul><li>SPI Uno: D10 SS, D11 MOSI, D12 MISO, D13 SCK; Mega: D53 SS, D51 MOSI, D50 MISO, D52 SCK.</li><li>I2C Uno: A4 SDA, A5 SCL; Mega: D20 SDA, D21 SCL. Hubungkan SDA ke SDA dan SCL ke SCL.</li><li>Keempat pin SPI dan kedua jalur I2C berubah. D50–D53 serta D20–D21 termasuk kelompok 54 pin digital Mega; periksa pemakaian bersama.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066) dan Arduino® Mega 2560 Rev3 Official Datasheet (SKU A000067), peta pin dan spesifikasi antarmuka.</li></ul>
<h4>Definisi &amp; notasi</h4><p>SPI memakai MOSI (data keluar), MISO (data masuk), SCK (clock), dan SS (select); I2C memakai SDA (data) dan SCL (clock). D menandai pin digital, A masukan analog Uno; SDA/SCL Mega adalah D20/D21.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemetaan: [SS, MOSI, MISO, SCK] Uno [10, 11, 12, 13] → Mega [53, 51, 50, 52]; [SDA, SCL] Uno [A4, A5] → Mega [20, 21]. Cocokkan fungsi di kedua ujung dan hitung enam jalur sebelum daya dinyalakan.</p>
<h4>Contoh &amp; latihan</h4><p>Relokasi modul SPI: D10–D13 Uno menjadi D53, D51, D50, D52 Mega menurut fungsi SS, MOSI, MISO, SCK. Latihan: pindahkan sensor I2C A4/A5 ke D20/D21 dan labeli SDA/SCL di kedua ujung.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded atau register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 6C dan mendahului Bab 6E; pemetaan ini mendukung pemasangan modul SPI/I2C pada prototipe Mega dengan banyak I/O.</p>
<h4>Kesalahan umum</h4><p>Jangan mempertahankan nomor pin Uno, menukar SDA/SCL, atau menganggap D20/D21 bebas saat digunakan untuk I2C. Verifikasi nomor dan fungsi melalui dokumentasi papan.</p>
</details>
<details>
<summary><h3>E. Dimensi 101,52 × 53,3 mm dan kompatibilitas silang dengan shield Uno R3</h3></summary>
<p><strong>Brief:</strong> Bandingkan ukuran, pin, dan kecocokan shield Uno R3 pada Mega 2560 Rev3; kompatibilitas harus diverifikasi, bukan diasumsikan.</p>
<h4>Tujuan</h4><p>Bandingkan dimensi, identifikasi pin bernomor sama dan fungsi berbeda, lalu periksa shield sebelum pemasangan.</p>
<h4>Poin bahasan</h4><ul><li>Mega 2560 Rev3: 101,52 × 53,3 mm; Uno R3: 68,6 × 53,4 mm. Selisih panjang 32,92 mm; lebar Mega 0,1 mm lebih kecil.</li><li>Keduanya menyediakan D0–D13; Mega berlanjut hingga D53. Masukan analog: Mega A0–A15, Uno A0–A5.</li><li>Fungsi bus bergantung pemetaan: SPI Mega pada pin 50–53; I2C pada pin 20 (SDA) dan 21 (SCL). Periksa rancangan shield, header, dan ruang mekanis.</li><li>Sumber: Arduino® Mega 2560 Rev3 Official Datasheet (SKU A000067) dan Arduino® UNO R3 Official Datasheet (SKU A000066), dokumentasi resmi Arduino.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dimensi ditulis panjang × lebar dalam mm. Kompatibilitas silang mencakup kecocokan mekanis dan elektris per shield; bukan jaminan semua shield Uno bekerja pada Mega.</p>
<h4>Rumus &amp; prosedur</h4><p>Selisih panjang = 101,52 − 68,6 = 32,92 mm; selisih lebar = 53,3 − 53,4 = −0,1 mm. Cocokkan pola header, periksa penggunaan A4/A5 Uno untuk I2C, lalu cek benturan komponen dan kabel.</p>
<h4>Contoh &amp; latihan</h4><p>Shield pada D5 dan D10 memakai nomor digital yang sama. Sediakan panjang ruang prototipe minimal 101,52 mm. Latihan: petakan D2, A4, SPI, dan I2C; tandai koneksi yang perlu verifikasi karena pemetaan bus Mega berbeda.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded atau register C++; soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Melanjutkan pengenalan perangkat keras Mega 2560 Rev3 pada Bab 6D; menjadi bekal memilih papan dan shield sebelum Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menganggap lebar yang hampir sama menjamin shield cocok; menyamakan pin I2C/SPI; atau mengabaikan panjang Mega yang melebihi Uno 32,92 mm.</p>
</details>
</details>


<details>
<summary><h2>Bab 7: Kriteria Pemilihan Uno R3, Mega 2560, dan Platform Breadboard-Friendly</h2></summary>

<p><strong>Catatan:</strong> Membantu perancang memilih papan uji yang paling efisien dari sisi jumlah pin, level logika, daya, ukuran fisik, dan kemudahan migrasi ke PCB.</p>

<details>
<summary><h3>A. Matriks kebutuhan pin digital, PWM, interupsi eksternal, dan ADC</h3></summary>
<p><strong>Brief:</strong> Petakan I/O sebelum memilih papan; hitung pin yang dapat dipakai setelah konflik fungsi.</p>
<h4>Tujuan</h4><p>Bandingkan Uno R3, Mega 2560, atau papan breadboard-friendly berdasarkan kapasitas pin, level logika, daya, ukuran, dan migrasi ke PCB.</p>
<h4>Poin bahasan</h4><ul><li>Uno R3: 14 pin digital, 6 PWM (D3, D5, D6, D9, D10, D11), 2 interupsi eksternal (D2, D3), 6 ADC (A0–A5).</li><li>Mega 2560: 54 digital, 15 PWM (D2–D13, D44–D46), 6 interupsi (D2, D3, D18–D21), 16 ADC (A0–A15), 4 UART.</li><li>Konflik: D3 Uno berbagi PWM/interupsi; Mega D18–D21 berbagi UART atau I2C. Cadangkan SPI, I2C, serial, dan shield sebelum menghitung sisa I/O.</li><li>Uno: 68,6 × 53,4 mm, logika 5 V, arus I/O rekomendasi 20 mA; bukan untuk mencatu beban besar. Mega: 101,52 × 53,3 mm.</li><li>Sumber: Arduino® UNO R3 Official Datasheet, SKU A000066, docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf; Arduino® Mega 2560 Rev3 Official Datasheet, SKU A000067, docs.arduino.cc/resources/datasheets/A000067-datasheet.pdf.</li></ul>
<h4>Definisi &amp; notasi</h4><p>PWM ialah keluaran digital bermodulasi lebar pulsa; ADC ialah konversi analog-ke-digital. Kebutuhan ditulis D/PWM/INT/ADC. Uno 8/2/1/3 berarti 8 I/O digital, 2 PWM, 1 interupsi, 3 ADC; pin multifungsi dihitung sekali.</p>
<h4>Rumus &amp; prosedur</h4><p>N<sub>D</sub> = N<sub>digital</sub> + N<sub>PWM khusus</sub> + N<sub>INT khusus</sub> + N<sub>ADC khusus</sub> + N<sub>bus khusus</sub>. Periksa kompatibilitas sebelum mengurangi pin bersama. Uno 8/2/1/3 memerlukan 8 + 2 + 1 + 3 = 14 pin unik bila fungsi terpisah: tanpa cadangan; pilih Mega atau kurangi/berbagi kebutuhan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 12 keluaran digital, 4 PWM, 3 interupsi, dan 8 ADC terpisah, Uno gagal pada ADC dan jumlah pin digital; Mega menyediakan 16 ADC dan 54 digital. Cadangkan bus/shield, petakan, lalu hitung sisa pin.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, atau desain PCB dan EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Setelah Bab 6, sebelum Bab 7B. Matriks menjadi masukan evaluasi daya, ukuran, dan migrasi PCB; dokumentasi KiCad membahas skematik, ERC, tata letak PCB, dan DRC.</p>
<h4>Kesalahan umum</h4><p>Menghitung PWM di luar pin digital; menganggap semua analog bebas fungsi lain; melupakan bus/shield; menyamakan batas arus absolut mikrokontroler dengan arus kerja rekomendasi papan.</p>
</details>
<details>
<summary><h3>B. Evaluasi memori Flash/SRAM/EEPROM untuk prototipe sensor dan tampilan</h3></summary>
<p><strong>Brief:</strong> Bandingkan kapasitas Uno R3 dan Mega 2560 untuk sensor, tampilan, dan migrasi breadboard.</p>
<h4>Tujuan</h4><p>Perkirakan kebutuhan program, data kerja, dan konfigurasi; pilih papan memadai tanpa menjadikan kapasitas satu-satunya kriteria.</p>
<h4>Poin bahasan</h4><ul><li>Uno R3 (ATmega328P): Flash 32 kB (0,5 kB bootloader), SRAM 2 kB, EEPROM 1 kB. Mega 2560 (ATmega2560): Flash 256 kB (8 kB bootloader), SRAM 8 kB, EEPROM 4 kB.</li><li>Flash menyimpan program; SRAM data kerja saat operasi; EEPROM data persisten setelah daya mati. Nilai tiap memori terpisah.</li><li>100 sampel 16-bit = 200 byte, setara 10% SRAM Uno, sebelum variabel pendukung; bukan berarti seluruh SRAM tersedia untuk sampel.</li><li>Periksa sisa Flash setelah kompilasi dan SRAM saat berjalan. Penyangga gambar dan data sensor memakai SRAM; ukuran Flash saja tak menentukan kemampuan tampilan.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Arduino® Mega 2560 Rev3 Official Datasheet (SKU A000067); Microchip ATmega328P Datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Flash menyimpan program; SRAM volatil untuk kerja; EEPROM nonvolatil untuk data persisten. kB mengikuti datasheet; kapasitas nominal bukan ruang bebas aplikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>SRAM sampel = jumlah × byte/sampel; 100 × 2 = 200 byte. Tambahkan variabel, tumpukan, dan penyangga tampilan; bandingkan dengan Uno 2 kB atau Mega 8 kB dan sisakan ruang operasi. Hitung konfigurasi EEPROM; bandingkan dengan 1 kB atau 4 kB. Verifikasi kompilasi dan uji beban pada papan sasaran.</p>
<h4>Contoh &amp; latihan</h4><p>100 sampel 16-bit dan konfigurasi 12 byte memerlukan awalnya SRAM 200 byte dan EEPROM 12 byte. Hitung kebutuhan lain, nilai kapan SRAM Mega 8 kB lebih kuat daripada Uno 2 kB, lalu ulangi dengan penyangga tampilan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (38), regulator (39), atau desain PCB/EMI lanjut (35).</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 7A; Bab 7C mengevaluasi platform breadboard-friendly. Setelah memilih papan, rencanakan ruang komponen dan koneksi untuk migrasi PCB.</p>
<h4>Kesalahan umum</h4><p>Menyamakan Flash, SRAM, EEPROM; menganggap seluruh SRAM bebas; mengabaikan penyangga tampilan; atau memilih Mega tanpa menghitung kebutuhan.</p>
</details>
<details>
<summary><h3>C. Perbandingan board footprint standar shield versus format Nano/Pro Mini</h3></summary>
<p><strong>Brief:</strong> Pilih board berdasarkan ukuran, akses pin, logika, daya, shield, dan migrasi breadboard–PCB.</p>
<h4>Tujuan</h4><p>Menetapkan kriteria pemilihan board Uno ber-footprint shield atau Nano/Pro Mini untuk prototipe dan PCB.</p>
<h4>Poin bahasan</h4><ul><li>Uno R3: 68,6 × 53,4 mm; luas acuan 3.663,24 mm². Header mendukung shield Uno, tetapi periksa konektor dan pin.</li><li>Mega 2560: 101,52 × 53,3 mm ≈ 5.411,02 mm²; hingga 54 pin digital, 16 masukan analog, 4 UART. Verifikasi ruang dan kompatibilitas shield.</li><li>Nano/Pro Mini lebih ringkas; nama format tidak menjamin tegangan, level logika, pinout, konektor, atau catu. Verifikasi varian pada lembar data.</li><li>Breadboard: kawat inti tunggal 22–26 AWG; kontak pegas 5–50 mΩ/klip dan kapasitansi antargalur beberapa pF membatasi uji frekuensi tinggi.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Arduino Mega 2560 Rev3 Official Datasheet, SKU A000067; spesifikasi/praktik breadboard solderless. Nano/Pro Mini: lembar data varian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Footprint shield: pola mekanis dan konektor untuk memasang shield tertentu. A = panjang × lebar, perkiraan luas tapak, bukan ruang bebas. V<sub>LOGIC</sub> = level logika yang harus cocok antara board dan periferal.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung A dalam mm²; bandingkan dimensi maksimum rakitan. Uno: 68,6 × 53,4 = 3.663,24 mm². Daftarkan pin digital/analog, UART, dan tegangan; cocokkan lembar data. Ukur konektor, ruang kabel, akses USB/catu, dan lubang pemasangan. Untuk migrasi, dokumentasikan sinyal per pin, skema, dan footprint PCB; jalankan ERC, DRC, lalu periksa Gerber serta berkas bor di KiCad.</p>
<h4>Contoh &amp; latihan</h4><p>Kebutuhan 12 pin digital dan 4 masukan analog terpenuhi oleh Uno (14 digital, 6 analog). Periksa pin tersisa dan benturan shield. Bandingkan Nano/Pro Mini berdasarkan luas varian, V<sub>LOGIC</sub>, akses pin, dan catu; pilih board breadboard dan PCB dengan alasan terukur.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux, ESD, komponen pasif, regulator switching/linier, atau desain PCB dan EMI tingkat lanjut.</p>
<h4>Keterkaitan</h4><p>Menerapkan kriteria pin, logika, daya, ukuran, dan migrasi PCB dari Bab 7A–7B; keputusan menjadi dasar Bab 7D.</p>
<h4>Kesalahan umum</h4><p>Menganggap pinout/V<sub>LOGIC</sub> Nano/Pro Mini seragam, luas papan sama dengan ruang rakitan, shield Uno pasti cocok pada Mega, atau jumlah pin cukup tanpa memeriksa konektor, arus, dan varian tegangan.</p>
</details>
<details>
<summary><h3>D. Strategi pencampuran ekosistem 5 V AVR dengan modul periferal 3,3 V</h3></summary>
<p><strong>Brief:</strong> Hubungkan AVR 5 V dan modul 3,3 V tanpa melampaui batas pin, arus, atau tegangan.</p>
<h4>Tujuan</h4><p>Petakan arah sinyal, tentukan penerjemah level, dan pilih Uno R3 atau Mega 2560 menurut kebutuhan I/O dan antarmuka.</p>
<h4>Poin bahasan</h4><ul>
<li>Uno R3: 14 I/O digital, 6 PWM, 6 masukan analog; pin 3,3 V berbatas 50 mA. Mega 2560: 54 I/O digital, 15 PWM, 16 masukan analog, 4 UART. Batas papan bukan anggaran otomatis modul.</li>
<li>Kelompokkan jalur: keluaran 5 V ke masukan 3,3 V, keluaran 3,3 V ke masukan AVR, atau dua arah. Periksa tegangan absolut dan ambang logika kedua lembar data; catu sama tidak menjamin kompatibilitas.</li>
<li>Sinyal 5 V searah: gunakan pembagi/penerjemah yang sesuai. Pembagi 10 kΩ/20 kΩ memberi 3,33 V tanpa beban; verifikasi saat terhubung. I²C dua arah perlu penerjemah dua arah dan pull-up 3,3 V.</li>
<li>Anggarkan arus, satukan GND, dan pasang decoupling sesuai datasheet. Breadboard solderless, kawat inti tunggal 22–26 AWG, parasitik beberapa pF: uji sederhana hingga 5 MHz.</li>
<li>Sumber: Arduino UNO R3 dan Mega 2560 Rev3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation; spesifikasi umum breadboard solderless.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>VCC: tegangan catu; GND: referensi bersama; penerjemah level: penyesuai rentang tegangan; I/O: masukan/keluaran; SDA/SCL: data/clock I²C.</p>
<h4>Rumus &amp; prosedur</h4><p>Tanpa beban: Vout = Vin × Rbawah/(Ratas + Rbawah). Vin = 5 V, Ratas = 10 kΩ, Rbawah = 20 kΩ menghasilkan 3,33 V. Catat tegangan, arah, dan jenis bus; periksa rating pin serta arus; pilih antarmuka, hitung, lalu uji dengan catu terbatas dan ukur sinyal. Pin AVR bukan catu modul.</p>
<h4>Contoh &amp; latihan</h4><p>Modul SPI 3,3 V memakai 4 jalur UNO R3: identifikasi arah dan tentukan kebutuhan penerjemah dari spesifikasi modul. Hitung Vout pembagi 4,7 kΩ/10 kΩ dari 5 V; nilai kesesuaiannya dengan batas masukan modul.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Menerapkan kriteria jumlah pin, level logika, daya, dan ukuran Bab 7; lanjut ke Bab 7E. KiCad mendukung skematik/PCB, ERC, DRC, plot Gerber, berkas bor, dan tinjauan 3D.</p>
<h4>Kesalahan umum</h4><p>Jangan hubungkan keluaran 5 V langsung ke masukan 3,3 V tanpa cek rating, menganggap pin 3V3 UNO memasok semua beban, mengabaikan GND bersama, atau memakai pembagi pada bus dua arah. Batas absolut total VCC/GND ATmega328P 200 mA bukan target operasi.</p>
</details>
<details><summary><h3>E. Kapan beralih dari Uno R3 ke Mega 2560 sebelum masuk tahap PCB</h3></summary>
<p><strong>Brief:</strong> Hitung pin, antarmuka, ruang, dan batas listrik sebelum skema PCB dibekukan.</p>
<h4>Tujuan</h4><p>Tentukan terukur kapan Uno R3 tak memadai dan Mega 2560 lebih sesuai sebagai papan uji sebelum PCB.</p>
<h4>Poin bahasan</h4><ul>
<li>Uno: 14 digital I/O (6 PWM), 6 analog; Mega: 54 digital I/O (15 PWM), 16 analog. Hitung pin per fungsi dan sisakan margin.</li>
<li>Mega memiliki 4 UART: 0/1, 19/18, 17/16, 15/14; Uno 1 UART perangkat keras. Catat konflik fungsi: Mega SPI 50–53, I2C 20/21.</li>
<li>Tambahan pin bukan tambahan daya. Uno berlogika 5 V; rekomendasi arus I/O 20 mA, batas absolut 40 mA. Evaluasi catu, beban, dan batas total mikrokontroler.</li>
<li>Dimensi dan massa: Uno 68,6 × 53,4 mm, 25 g; Mega 101,52 × 53,3 mm, 37 g. Periksa ruang prototipe dan konektor PCB.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet; Arduino Mega 2560 Rev3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation; spesifikasi umum solderless breadboard.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Margin pin = pin tersedia − pin dialokasikan. Hitung digital, PWM, analog, UART, SPI, I2C terpisah; pin yang menjalankan fungsi tidak bebas dihitung ulang.</p>
<h4>Rumus &amp; prosedur</h4><p>Tabelkan pin per fungsi, tandai konflik, hitung margin. Pilih Mega bila kebutuhan melampaui Uno atau antarmuka berbenturan. Contoh: 15 analog &gt; 6; Mega 16, sisa 1. Sebelum PCB, verifikasi logika 5 V, catu, dimensi, konektor. Uji breadboard; kontak klip sekitar 5–50 mΩ, kapasitansi antar-strip beberapa pF; bukan pengganti validasi PCB.</p>
<h4>Contoh &amp; latihan</h4><p>Proyek: 12 analog, 18 keluaran digital, 2 PWM. Uno gagal (12 &gt; 6); Mega memenuhi: margin analog 4, digital 36, PWM 13. Latihan: tabelkan pin proyek, hitung margin per kategori, dokumentasikan pilihan sebelum skema.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB atau EMI lanjut. Fokus: keputusan papan, verifikasi, dokumentasi skema dan tata letak.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 7D, menyiapkan Bab 8. KiCad memakai .kicad_sch dan .kicad_pcb; ERC/DRC membantu pemeriksaan. Gerber dan berkas bor dibuat melalui alat keluaran KiCad.</p>
<h4>Kesalahan umum</h4><p>Memilih Mega hanya karena pin lebih banyak; mengabaikan dimensi; menyamakan PWM dengan analog; menghitung pin UART/SPI/I2C sebagai bebas; atau menganggap 40 mA batas kerja Uno, bukan batas absolut dibanding rekomendasi 20 mA.</p>
</details>
</details>


<details>
<summary><h2>Bab 8: Antarmuka Input Digital, Sakelar, dan Debouncing Perangkat Keras</h2></summary>

<p><strong>Catatan:</strong> Membahas cara menghubungkan tombol tekan, sakelar geser, encoder, dan sinyal logika eksternal secara andal ke pin Arduino di breadboard.</p>

<details>
<summary><h3>A. Pull-up eksternal 10 kΩ versus internal 20–50 kΩ</h3></summary>
<p><strong>Brief:</strong> Memilih pull-up tombol breadboard berdasarkan arus, kekuatan bias, dan respons kapasitif.</p>
<h4>Tujuan</h4><p>Merangkai input aktif-rendah Arduino 5 V, menghitung arus pull-up 10 kΩ, dan memilih antara resistor eksternal dan internal ATmega328P.</p>
<h4>Poin bahasan</h4><ul><li>Tombol menghubungkan pin input ke GND saat ditekan; pull-up ke 5 V memberi level tinggi saat terbuka.</li><li>Internal ATmega328P: 20–50 kΩ; arus tekan pada 5 V: 0,10–0,25 mA. Eksternal 10 kΩ: 0,50 mA.</li><li>10 kΩ memberi impedansi lebih rendah, lebih tahan gangguan dan kapasitansi kabel; nilai internal bervariasi.</li><li>Sumber: Arduino UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet, AVR042. Breadboard: kontak klip sekitar 5–50 mΩ; kapasitansi antar-strip beberapa pF.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pull-up: resistor input–VCC; input aktif-rendah menjadi rendah saat sakelar menutup ke GND. R = resistansi, V = tegangan, I = arus, C = kapasitansi, τ = konstanta waktu; VCC = 5 V dan tegangan rendah ≈ 0 V.</p>
<h4>Rumus &amp; prosedur</h4><p>I = V/R: 5/10.000 = 0,50 mA; internal 5/50.000 = 0,10 mA dan 5/20.000 = 0,25 mA. Hubungkan 10 kΩ antara 5 V dan baris pin; tombol antara baris itu dan GND—jangan ke 5 V. Respons RC: τ = RC. Pada C = 100 nF, 10 kΩ memberi τ = 1 ms; 20–50 kΩ memberi 2–5 ms. Ini perkiraan waktu naik, bukan jaminan debouncing.</p>
<h4>Contoh &amp; latihan</h4><p>UNO R3: tombol ke GND, 10 kΩ dari D2 ke 5 V. Terbuka: D2 tinggi; ditekan: arus ≈ 0,50 mA. Latihan: 4,7 kΩ pada 5 V menghasilkan ≈ 1,06 mA. Bandingkan dengan 10 kΩ; pilih untuk kabel panjang dan jelaskan trade-off arus–impedansi.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pemilihan dan sambungan pull-up breadboard; tidak mencakup pemrograman/register C++, solder, flux, ESD, teori pasif, regulator, PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Setelah Bab 7, sebelum Bab 8B; menjadi dasar input tombol, sakelar geser, encoder, dan sinyal logika eksternal. Debouncing perangkat keras mengikuti cakupan Bab 8.</p>
<h4>Kesalahan umum</h4><p>Pin tanpa bias saat tombol terbuka mengambang; resistor pin–GND membentuk pull-down. Nilai internal bukan selalu tepat 20 atau 50 kΩ. τ bukan durasi debouncing tanpa pengukuran.</p>
</details>
<details>
<summary><h3>B. Topologi resistor pull-down dan pencegahan kondisi pin mengambang (floating)</h3></summary>
<p><strong>Brief:</strong> Masukan digital LOW saat sakelar terbuka dan HIGH saat terhubung ke 5 V.</p>
<h4>Tujuan</h4><p>Merakit pull-down di breadboard, menghitung arus cabang, dan memastikan jalur ground agar pin Arduino tidak mengambang.</p>
<h4>Poin bahasan</h4><ul>
<li>Pin input terhubung ke resistor 10 kΩ menuju GND dan sakelar menuju 5 V. Terbuka: LOW; tertutup: HIGH.</li>
<li>Arduino UNO R3, misalnya D2, memakai logika 5 V. Arus tertutup: 5 V ÷ 10 kΩ = 0,5 mA, di bawah rekomendasi 20 mA per I/O; resistor membatasi arus cabang.</li>
<li>Sinyal eksternal memerlukan GND bersama dan keluaran yang mampu menghasilkan HIGH. Open-drain/open-collector memerlukan pull-up.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet; spesifikasi umum breadboard: kawat inti tunggal 22–26 AWG, kapasitansi parasitik antar-strip beberapa pF.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pin floating tak memiliki jalur resistif penentu logika; kebocoran atau gangguan dapat mengubah tegangannya. VCC = rel 5 V; GND = 0 V; R<sub>PD</sub> = resistor pull-down; V<sub>IN</sub> = tegangan pin.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat sakelar tertutup, I = VCC/R<sub>PD</sub>; 5 V/10 kΩ = 0,5 mA. Matikan daya; pasang resistor dari baris pin ke GND dan sakelar dari baris sama ke 5 V. Periksa kontinuitas ground dan pastikan 5 V–GND tidak tersambung langsung. Nyalakan, ukur V<sub>IN</sub>: terbuka ≈ 0 V, tertutup ≈ 5 V. Pastikan rel breadboard tersambung; sebagian terputus di tengah.</p>
<h4>Contoh &amp; latihan</h4><p>Rakit D2, resistor 10 kΩ, tombol, 5 V, dan GND. Saat ditekan, arus = 0,5 mA. Ukur dan catat tegangan D2 saat terbuka/tertutup. Ulangi dengan 4,7 kΩ: arus ≈ 1,06 mA; bandingkan tanpa mengubah ground.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Melanjutkan 8A dan menyiapkan 8C tentang debouncing perangkat keras. Pull-down menetapkan level diam tombol mekanis, tetapi tidak menghilangkan pantulan kontak.</p>
<h4>Kesalahan umum</h4><p>Tanpa resistor, pin mengambang saat tombol terbuka; resistor ke 5 V menjadi pull-up; sakelar langsung antara 5 V dan GND menyebabkan hubung singkat; sumber eksternal tanpa ground bersama membuat level pin tak terdefinisi.</p>
</details>
<details>
<summary><h3>C. Fenomena pantulan mekanis (contact bounce) pada sakelar tekan</h3></summary>
<p><strong>Brief:</strong> Kenali dan ukur transisi ganda tombol, lalu nilai pendekatan perangkat keras sebelum sinyal dibaca Arduino.</p>
<h4>Tujuan</h4><p>Bedakan perubahan logika yang diminta dari pulsa pantulan; ukur pada breadboard dan perkirakan konstanta waktu RC tanpa menganggap satu nilai cocok untuk semua sakelar.</p>
<h4>Poin bahasan</h4><ul><li>Kontak dapat membuka-menutup beberapa kali saat ditekan atau dilepas, sehingga satu tindakan fisik tampak sebagai beberapa transisi logika.</li><li>Uji tombol dengan pull-up/pull-down, ground bersama, serta osiloskop atau penganalisis logika. Amati tegangan pin, catat jumlah transisi dan lama gangguan setiap arah.</li><li>Pull-up internal ATmega328P: 20–50 kΩ. Contoh eksternal: R = 10 kΩ, C = 100 nF, τ = RC = 1 ms; τ bukan durasi debouncing atau ambang logika.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet; Microchip AVR042. Gunakan untuk spesifikasi papan dan rentang pull-up, bukan durasi pantulan.</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>Contact bounce</em> ialah perubahan sesaat berulang pada kontak mekanis saat berpindah keadaan. V<sub>pin</sub> ialah tegangan masukan, R resistansi, C kapasitansi, dan τ konstanta waktu RC (detik). Tingkat stabil rendah/tinggi ditentukan rangkaian pull-up/pull-down; tiap transisi bukan satu penekanan.</p>
<h4>Rumus &amp; prosedur</h4><p>τ = R × C. Hitung: 10.000 Ω × 0,0000001 F = 0,001 s = 1 ms. Rakit tombol dengan pull-up; ukur V<sub>pin</sub> terhadap ground saat tekan dan lepas. Catat selang dari transisi pertama sampai stabil, ulangi beberapa kali, lalu ambil nilai terpanjang. Jika kapasitor dipasang paralel pada masukan, periksa bentuk gelombang dan batas tegangan masukan; RC saja tidak menjamin bebas transisi ganda.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk R = 10 kΩ dan C = 100 nF, τ = 1 ms. Amati 10 siklus tekan-lepas; catat gangguan terpanjang pada tiap arah dan bandingkan dengan τ. Nilai RC dinilai dari hasil pengukuran, bukan asumsi durasi sakelar.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux, ESD, pengulangan teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Mengikuti 8B dan menyiapkan 8D: hubungkan kualitas sinyal tombol breadboard dengan masukan digital Arduino UNO R3 berlogika 5 V. Pengukuran menjadi dasar pemilihan penanganan perangkat keras.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu tekan selalu satu transisi; menyebut 1 ms durasi pantulan universal; membiarkan jalur pull-up/pull-down tidak jelas; atau memasang kapasitor tanpa memeriksa tegangan pin dan respons terukur.</p>
</details>
<details>
<summary><h3>D. Rangkaian debounce RC dan gerbang Schmitt trigger 74HC14</h3></summary>
<p><strong>Brief:</strong> Rancang masukan sakelar tahan pantulan kontak dengan RC dan 74HC14, lalu hubungkan ke Arduino melalui breadboard.</p>
<h4>Tujuan</h4><p>Memilih R dan C, menelusuri level logika 74HC14, serta memeriksa sambungan dan batas listrik sebelum sinyal masuk ke Arduino.</p>
<h4>Poin bahasan</h4><ul><li>Contoh: R 10 kΩ dari +5 V ke simpul, C 1 µF dari simpul ke GND, sakelar dari simpul ke GND. Hubungkan simpul ke masukan 74HC14; keluaran menuju pin digital Arduino.</li><li>RC memperlambat transisi; histeresis Schmitt membentuk keluaran tegas. 74HC14 membalik logika, jadi catat keadaan keluaran untuk tiap posisi sakelar.</li><li>τ = RC = 10 ms. Ini bukan durasi debounce pasti; waktu ambang ditentukan tegangan ambang IC dan arah transisi.</li><li>Periksa catu IC, GND bersama, masukan tak terpakai, dan batas arus I/O Arduino. Ambang berbeda menurut produsen dan tegangan catu.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet; datasheet 74HC14 produsen yang digunakan; praktik breadboard solderless.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R: resistansi (Ω); C: kapasitansi (F); τ: konstanta waktu (s); VCC: tegangan catu; GND: referensi bersama; VIH dan VIL: ambang tinggi dan rendah menurut datasheet IC.</p>
<h4>Rumus &amp; prosedur</h4><p>τ = R × C. Pengisian kapasitor: V<sub>C</sub>(t) = VCC[1 − e<sup>−t/τ</sup>]; waktu mencapai V<sub>th</sub>: t = −τ ln(1 − V<sub>th</sub>/VCC). Ambil V<sub>th</sub> dari datasheet 74HC14. Rakit saat catu mati; periksa polaritas dan GND, lalu amati simpul RC serta keluaran dengan osiloskop atau pencatat logika.</p>
<h4>Contoh &amp; latihan</h4><p>R = 10 kΩ, C = 1 µF memberi τ = 0,010 s. Jika ambang datasheet = 0,5 VCC, waktu pengisian ke ambang = 0,693τ ≈ 6,93 ms. Latihan: hitung τ untuk 47 kΩ dan 100 nF, lalu hitung waktu ambang memakai V<sub>th</sub> datasheet.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori pasif mendalam, regulator switching/linier, atau desain PCB dan EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 8C dan menyiapkan Bab 8E. Sasaran: masukan digital Arduino UNO R3 berlogika 5 V; tegangan sinyal tidak boleh melampaui batas papan.</p>
<h4>Kesalahan umum</h4><p>Lupa GND bersama, mengabaikan inversi logika, membiarkan masukan IC tak terpakai mengambang, atau menganggap debounce tepat 10 ms dari RC saja. Kapasitansi parasitik breadboard beberapa pF bukan pengganti kapasitor rancangan.</p>
</details>
<details>
<summary><h3>E. Perlindungan pin input terhadap lonjakan tegangan menggunakan dioda klem</h3></summary>
<p><strong>Brief:</strong> Resistor seri dan dioda klem membatasi arus/tegangan input digital; bukan antarmuka untuk tegangan tinggi atau lonjakan berenergi besar.</p>
<h4>Tujuan</h4><p>Rancang contoh klem Arduino UNO R3 5 V, telusuri arus saat input melampaui rel catu, dan tentukan kapan klem sederhana tak memadai.</p>
<h4>Poin bahasan</h4><ul><li>Sinyal → resistor seri → pin; dioda ke GND dan rel 5 V membatasi polaritas positif/negatif.</li><li>Resistor membatasi arus, bukan menetapkan tegangan pin; hasil bergantung pada dioda, rel, dan bentuk lonjakan.</li><li>Dioda ke 5 V mengalirkan arus ke catu. Verifikasi kemampuan rel menyerap arus, kondisi papan mati, dan datasheet komponen.</li><li>Gunakan ground bersama. Sinyal 12 V kontinu memerlukan pembagi atau antarmuka level, bukan klem.</li><li>Sumber: Arduino UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet; verifikasi rating dioda pilihan pada datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>V<sub>IN</sub>: tegangan sumber; R<sub>S</sub>: resistor seri; V<sub>F</sub>: jatuh tegangan maju; I<sub>D</sub>: arus dioda. Klem positif ke rel 5 V memberi pendekatan V<sub>pin</sub> ≈ 5 V + V<sub>F</sub>; ini bukan jaminan batas aman pin.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat klem positif aktif: I<sub>D</sub> ≈ (V<sub>IN</sub> − 5 V − V<sub>F</sub>)/R<sub>S</sub>. Untuk 12 V, V<sub>F</sub>=0,3 V, R<sub>S</sub>=10 kΩ: I<sub>D</sub>≈0,67 mA. Periksa rating resistor/dioda dan jalur arus, termasuk saat papan mati. Ukur gelombang dengan alat sesuai; jangan menguji pin memakai lonjakan berbahaya.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar input tombol dengan R<sub>S</sub>=10 kΩ dan dioda ke GND serta rel 5 V. Hitung arus untuk 12 V, V<sub>F</sub>=0,3 V; ulangi untuk −5 V, identifikasi dioda yang menghantar, dan jelaskan mengapa arus saja tak membuktikan pin aman.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB atau EMI lanjut. Bukan proteksi petir, ESD berenergi tinggi, atau jalur industri.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 8D (pengondisian input sakelar dan debouncing perangkat keras), menyiapkan Bab 9 (antarmuka rangkaian). Uji di breadboard dengan kabel pendek; periksa rel catu sebelum menyambungkan sinyal.</p>
<h4>Kesalahan umum</h4><p>12 V langsung ke pin; polaritas dioda terbalik; resistor seri dihilangkan; arus ke rel 5 V diabaikan; klem dipakai untuk sinyal kontinu; atau hitungan pendekatan dianggap menjamin batas pin terpenuhi.</p>
</details>
</details>


<details>
<summary><h2>Bab 9: Antarmuka Output Digital dan Penggerak Beban Arus Tinggi</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan cara mengendalikan LED, buzzer, relay, solenoida, dan motor DC tanpa melampaui batas arus pin mikrokontroler.</p>

<details>
<summary><h3>A. Resistor seri pembatas arus LED indikator pada logika 5 V</h3></summary>
<p><strong>Brief:</strong> Rancang LED indikator pada keluaran digital 5 V dan verifikasi arus terhadap batas pin Arduino UNO R3.</p>
<h4>Tujuan</h4><p>Hitung resistor dari tegangan catu, tegangan maju, dan arus sasaran; verifikasi arus aktual serta bedakan arus rancangan dari batas maksimum pin.</p>
<h4>Poin bahasan</h4><ul><li>Susunan seri: pin keluaran–resistor–LED–GND; anoda LED menghadap pin untuk kendali aktif-tinggi.</li><li>Contoh: 5 V, V<sub>F</sub> = 2,0 V, sasaran 10 mA memberi R ideal 300 Ω; resistor 330 Ω menghasilkan sekitar 9,1 mA.</li><li>UNO R3: rekomendasi 20 mA DC per I/O; batas absolut 40 mA. Contoh di bawah rekomendasi.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066, docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf; rangkaian seri dan hukum Ohm.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R: resistansi (Ω); V<sub>OUT</sub>: tegangan keluaran, diasumsikan 5 V; V<sub>F</sub>: tegangan maju LED; I<sub>LED</sub>: arus (A). V<sub>F</sub> bergantung pada LED; 2,0 V adalah asumsi contoh, bukan spesifikasi universal.</p>
<h4>Rumus &amp; prosedur</h4><p>R = (V<sub>OUT</sub> − V<sub>F</sub>)/I<sub>LED</sub>. Hitung: (5 − 2,0)/0,010 = 300 Ω. Pilih nilai standar 330 Ω; verifikasi I = (5 − 2,0)/330 = 0,00909 A ≈ 9,1 mA. Untuk rancangan nyata, gunakan V<sub>F</sub> pada lembar data LED dan periksa kondisi catu serta toleransi resistor. Tiap LED memerlukan resistor seri sendiri.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan V<sub>F</sub> = 1,8 V, sasaran 8 mA, dan keluaran 5 V: R = (5 − 1,8)/0,008 = 400 Ω. Pilihan 470 Ω memberi sekitar 6,8 mA. Latihan: hitung untuk V<sub>F</sub> = 2,2 V dan sasaran 8 mA; pilih nilai standar di atas hasil ideal, lalu hitung arus aktual.</p>
<h4>Batas Cakupan</h4><p>Hanya resistor seri LED indikator pada logika 5 V; tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif luas, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Setelah Bab 8, sebelum Bab 9B; menjadi pembanding untuk beban yang memerlukan penggerak karena arusnya melampaui kemampuan pin mikrokontroler.</p>
<h4>Kesalahan umum</h4><p>Menghubungkan LED langsung ke pin, menjadikan batas absolut 40 mA sebagai sasaran, mengabaikan V<sub>F</sub>, atau menyamakan arus pada 300 Ω dan 330 Ω. Pada contoh, 330 Ω menurunkan sasaran 10 mA menjadi sekitar 9,1 mA.</p>
</details>
<details>
<summary><h3>B. BJT NPN 2N2222/PN2222 sebagai sakelar low-side</h3></summary>
<p><strong>Brief:</strong> Pilih, hitung, rakit, dan uji sakelar NPN agar arus beban terpisah dari pin Arduino.</p>
<h4>Tujuan</h4><p>Rancang sakelar beban DC, hitung resistor basis dengan β paksa, dan lindungi beban induktif. Arduino UNO R3 merekomendasikan maksimum 20 mA per I/O; ini bukan arus beban atau izin menggerakkan kumparan langsung.</p>
<h4>Poin bahasan</h4><ul>
<li>Jalur: +catu → beban → kolektor; emitor → ground. Satukan ground Arduino dan catu beban. Hubungkan pin digital ke basis melalui resistor.</li>
<li>Periksa datasheet varian/kemasan transistor: arus kolektor, tegangan, disipasi, dan pinout; susunan kaki antarprodusen dapat berbeda.</li>
<li>Contoh relay 12 V, 120 mA: β paksa 10 memberi I<sub>B</sub>=12 mA. Untuk pin 5 V dan V<sub>BE</sub>=0,8 V, R<sub>B</sub>=(5−0,8)/0,012=350 Ω; pilih 330 Ω, menghasilkan ≈12,7 mA (&lt;20 mA). Pasang dioda flyback antiparalel, katode ke +12 V; verifikasi rating transistor.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066, docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf; datasheet produsen transistor dan relay yang digunakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Low-side menempatkan transistor pada jalur balik beban ke ground. NPN memiliki basis (B), kolektor (C), emitor (E); R<sub>B</sub> membatasi I<sub>B</sub>, sedangkan I<sub>C</sub> ialah arus kolektor/beban. β paksa=I<sub>C</sub>/I<sub>B</sub> ialah rasio desain untuk mendorong saturasi, bukan penguatan minimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan I<sub>C</sub> dari datasheet beban; pilih β paksa konservatif, misalnya 10. Hitung I<sub>B</sub>=I<sub>C</sub>/β paksa dan R<sub>B</sub>=(V<sub>pin</sub>−V<sub>BE</sub>)/I<sub>B</sub>. Pilih nilai standar dengan arus pin di bawah rekomendasi. Periksa V<sub>CE(sat)</sub> dan disipasi pada kondisi kerja. Uji tanpa beban, ukur tegangan beban/transistor, hentikan jika komponen terlalu panas.</p>
<h4>Contoh &amp; latihan</h4><p>Relay 120 mA, dengan asumsi V<sub>CE(sat)</sub>=0,2 V: disipasi jenuh=0,2×0,12=0,024 W; cocokkan nilai aktual dengan datasheet. Latihan: hitung R<sub>B</sub> untuk LED 60 mA, β paksa 10, V<sub>pin</sub>=5 V, V<sub>BE</sub>=0,8 V; cek rating kolektor dan batas pin 20 mA.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), teori pasif (Buku 38), regulator (Buku 39), atau desain PCB/EMI lanjut (Buku 35). MOSFET, jembatan-H, dan kendali kecepatan motor dibahas terpisah.</p>
<h4>Keterkaitan</h4><p>Mengikuti 9A tentang antarmuka output dan mendahului 9C. Dapat diterapkan pada breadboard untuk LED, buzzer, relay, solenoida, atau motor DC kecil; cek rating dan dioda pelindung sesuai beban.</p>
<h4>Kesalahan umum</h4><p>Hindari beban langsung pada pin, ground terpisah, dioda flyback terbalik, dan R<sub>B</sub> berdasarkan β tipikal saja. UNO R3 merekomendasikan 20 mA dan mencantumkan 40 mA absolut per I/O; keduanya bukan nilai yang dapat dipertukarkan.</p>
</details>
<details>
<summary><h3>C. Pemilihan logic-level N-channel MOSFET (IRLZ44N/2N7000) untuk efisiensi tinggi</h3></summary>
<p><strong>Brief:</strong> Pilih MOSFET sakelar sisi rendah agar beban tidak mengambil arus besar dari pin Arduino.</p>
<h4>Tujuan</h4><p>Bedakan MOSFET daya IRLZ44N dan MOSFET sinyal 2N7000; verifikasi gerbang 5 V serta perkirakan rugi konduksi.</p>
<h4>Poin bahasan</h4><ul>
<li>UNO R3: logika 5 V; 20 mA/pin rekomendasi, 40 mA batas absolut, bukan target. Beban memakai catu sesuai, bukan pin.</li>
<li>Periksa R<sub>DS(on)</sub> yang dijamin pada V<sub>GS</sub> mendekati 5 V dan arus beban. V<sub>GS(th)</sub> menandai awal konduksi kecil, bukan nyala penuh.</li>
<li>IRLZ44N kandidat sakelar daya; 2N7000 untuk beban kecil. “Logic-level” tidak menjamin arus memadai: cek lembar data, kemasan, dan pembuangan panas.</li>
<li>Drain ke beban, source ke ground bersama, gate ke pin melalui resistor; pasang resistor gate-ke-ground. Relay/solenoida: dioda flyback paralel, katode ke positif catu.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet; lembar data resmi MOSFET terpilih.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>V<sub>GS</sub>: tegangan gate-source; R<sub>DS(on)</sub>: resistansi drain-source saat menyala; I<sub>D</sub>: arus drain. Sisi rendah: beban antara positif catu dan drain, source ke ground bersama.</p>
<h4>Rumus &amp; prosedur</h4><p>P≈I<sub>D</sub>²R<sub>DS(on)</sub>. Contoh, bukan spesifikasi: I<sub>D</sub>=1 A, R<sub>DS(on)</sub>=0,05 Ω memberi P≈0,05 W dan jatuh tegangan≈0,05 V. Verifikasi pada V<sub>GS</sub> operasi; cek batas arus, daya, suhu. Uji tanpa beban, ukur V<sub>GS</sub> dan tegangan drain saat aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Rancang sakelar relay 12 V, 80 mA: pilih kandidat dengan R<sub>DS(on)</sub> terjamin pada 5 V, hitung rugi dari lembar data, gambar polaritas dioda flyback, dan jelaskan mengapa kumparan tak boleh langsung ke pin UNO.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Setelah Bab 9B, sebelum Bab 9D; pemilihan menjadi dasar driver beban breadboard. Gunakan kawat inti tunggal 22–26 AWG; breadboard bukan jalur daya arus besar.</p>
<h4>Kesalahan umum</h4><p>Menganggap V<sub>GS(th)</sub> sebagai nyala penuh; memilih 2N7000 tanpa cek arus; melewatkan ground bersama; membalik dioda; memakai batas absolut pin sebagai arus kerja anjuran.</p>
</details>
<details>
<summary><h3>D. Pemasangan dioda flyback pada beban induktif (relay, solenoida, motor)</h3></summary>
<p><strong>Brief:</strong> Rancang dan uji dioda flyback pada beban induktif yang dikendalikan transistor/MOSFET, bukan pin Arduino.</p>
<h4>Tujuan</h4><p>Tentukan polaritas dioda, batas arus/tegangan, dan jalur pelepasan arus saat sakelar mati tanpa membebani pin mikrokontroler.</p>
<h4>Poin bahasan</h4><ul><li>Arus kumparan tak berubah seketika saat sakelar terbuka; tegangan induksi berisiko merusak sakelar semikonduktor. Dioda paralel memberi lintasan arus sementara.</li><li>Penggerak sisi rendah: katode ke positif catu beban, anode ke sisi kumparan menuju transistor/MOSFET. Dioda tak menghantar saat operasi normal.</li><li>Pilih arus maju awal ≥ arus beban saat pemutusan dan tegangan balik berulang di atas catu, bermargin sesuai kondisi. Dioda biasa memperlambat pelepasan relay dibanding penjepit tegangan lebih tinggi.</li><li>Sumber: Arduino® UNO R3 Official Datasheet; Microchip ATmega328P Datasheet; KiCad 9.0 Official Documentation; spesifikasi umum solderless breadboard.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dioda flyback ialah dioda penjepit antiparalel beban induktif. V<sub>S</sub>: tegangan catu; I<sub>L</sub>: arus kumparan sebelum pemutusan; L: induktansi. Energi tersimpan E = ½LI<sub>L</sub>². Gelang pada dioda aksial menandai katode.</p>
<h4>Rumus &amp; prosedur</h4><p>Arus dari spesifikasi atau I = V<sub>S</sub>/R. Contoh: 12 V, 120 Ω → 12/120 = 0,10 A; pilih arus maju terukur ≥ 0,10 A dan tegangan balik &gt; 12 V. Matikan catu; pasang dioda melintasi kumparan, cek polaritas/sambungan, lalu nyalakan. Pantau tegangan sakelar saat pemutusan. Jangan hubungkan kumparan ke pin I/O UNO (arus DC rekomendasi 20 mA per I/O). Gunakan catu beban tersendiri; satukan ground bila diperlukan penggerak.</p>
<h4>Contoh &amp; latihan</h4><p>Relay 5 V, 70 mA: tentukan arus maju minimum dan posisi gelang pada penggerak sisi rendah. Bandingkan waktu pelepasan relay dengan dioda biasa dan penjepit tegangan lebih tinggi; catat tegangan puncak sakelar. Motor DC satu arah: dioda paralel terminal motor. Jangan gunakan susunan tunggal pada keluaran jembatan-H tanpa memeriksa komutasi.</p>
<h4>Batas Cakupan</h4><p>Di luar cakupan: pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif mendalam, regulator switching/linier, desain PCB dan EMI lanjut. Breadboard hanya untuk uji arus rendah; kontak pegas 5–50 mΩ per klip bukan sambungan daya motor besar.</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 9C, sebelum Bab 9E. Terkait pemilihan transistor/MOSFET dan pemeriksaan catu beban relay, solenoida, motor.</p>
<h4>Kesalahan umum</h4><p>Dioda terbalik menyebabkan hubung singkat saat sakelar hidup; arus maju kurang dari arus kumparan; pin Arduino dianggap pemasok beban; dioda jauh dari beban memperpanjang lintasan penjepit. Motor berarah balik dapat terganggu oleh satu dioda paralel; sesuaikan penjepit dengan topologi.</p>
</details>
<details><summary><h3>E. Isolasi optokopler dan driver terintegrasi (ULN2003, L293D) di breadboard</h3></summary>
<p><strong>Brief:</strong> Rancang kendali beban tanpa mengalirkan arus beban melalui pin Arduino; bandingkan isolasi optik dan driver, lalu periksa keselamatan breadboard.</p>
<h4>Tujuan</h4><p>Memilih driver, menghitung resistor LED optokopler, membedakan sakelar sisi-rendah ULN2003 dari jembatan-H L293D, dan menguji rangkaian.</p>
<h4>Poin bahasan</h4><ul><li>UNO R3: 20 mA rekomendasi per pin; 40 mA batas absolut, bukan sasaran. LED 5 mA di bawah rekomendasi; motor tak boleh langsung ke pin I/O.</li><li>Optokopler memindahkan sinyal melalui cahaya: resistor membatasi arus LED masukan; keluaran memakai catu dan jalur balik tersendiri. Ground bersama membatalkan isolasi galvanik.</li><li>ULN2003: tujuh sakelar Darlington sisi-rendah dan dioda penjepit beban induktif. L293D: jembatan-H untuk arah motor. Cocokkan pin, tegangan, dan arus dengan datasheet.</li><li>Sumber: Arduino UNO R3 Official Datasheet; datasheet pabrikan optokopler, ULN2003, L293D; praktik breadboard solderless.</li></ul>
<h4>Definisi &amp; notasi</h4><p>V<sub>F</sub>: tegangan maju LED; I<sub>F</sub>: arus LED; R<sub>S</sub>: resistor seri. Masukan menerima kendali; keluaran terisolasi listrik. Driver nonisolasi memerlukan ground bersama, tetapi kedua sisi optokopler harus tetap terpisah.</p>
<h4>Rumus &amp; prosedur</h4><p>R<sub>S</sub>=(V<sub>IO</sub>−V<sub>F</sub>)/I<sub>F</sub>. Dengan V<sub>IO</sub>=5 V, V<sub>F</sub>=1,2 V, I<sub>F</sub>=5 mA: R=760 Ω; pilih 820 Ω, arus=(5−1,2)/820=4,63 mA. Verifikasi V<sub>F</sub> di datasheet. Pisahkan catu beban dari pin; periksa orientasi IC dan ground; uji tanpa beban. Ikuti polaritas dioda ULN2003 serta kanal dan catu motor L293D sesuai spesifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Kendalikan LED 5 V melalui optokopler, sekitar 5 mA, dengan 820 Ω. Gambar kendali solenoida via ULN2003; tandai catu, ground bersama, keluaran, dan dioda penjepit. Jelaskan mengapa ground optokopler tidak disatukan saat isolasi diperlukan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 9D menuju Bab 10; fokus prototipe breadboard. Gunakan kawat inti tunggal 22–26 AWG; breadboard tidak untuk arus motor besar.</p>
<h4>Kesalahan umum</h4><p>Motor langsung ke pin; menganggap 40 mA sebagai rekomendasi; lupa jalur balik driver nonisolasi; menyatukan ground hingga isolasi hilang; memasang IC terbalik; mengabaikan batas tegangan dan arus datasheet.</p></details>
</details>


<details>
<summary><h2>Bab 10: Antarmuka Sinyal Analog, Sensor, dan Translasi Level Logika</h2></summary>

<p><strong>Catatan:</strong> Membahas pengkondisian sinyal sensor analog ke pin ADC 10-bit serta cara menghubungkan bus I2C/SPI/UART lintas tegangan 5 V dan 3,3 V.</p>

<details>
<summary><h3>A. Resolusi ADC 10-bit (0–1023), referensi default 5 V, dan referensi internal 1,1 V</h3></summary>
<p><strong>Brief:</strong> Pemetaan tegangan sensor ke kode ADC Arduino UNO R3; bandingkan referensi 5 V dan 1,1 V dengan hitungan yang dapat diperiksa.</p>
<h4>Tujuan</h4><p>Perkirakan kode ADC 10-bit, langkah kuantisasi, dan referensi yang sesuai rentang sinyal sensor.</p>
<h4>Poin bahasan</h4><ul>
<li>UNO R3 berbasis ATmega328P, memiliki enam masukan analog A0–A5 dan logika 5 V. ADC 10-bit menghasilkan 2<sup>10</sup> = 1.024 kode (0–1023).</li>
<li>Referensi default 5 V: langkah ideal 5/1024 = 0,004883 V ≈ 4,88 mV. Tegangan mendekati 5 V memberi kode mendekati 1023.</li>
<li>Referensi internal nominal 1,1 V: langkah 1,1/1024 = 1,074 mV. Gunakan untuk sinyal dalam batas referensi; masukan 0–5 V memerlukan pengkondisian.</li>
<li>Nilai ideal berbeda dari bacaan nyata karena toleransi referensi, derau, dan kuantisasi.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet; Microchip AVR042.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>N = kode ADC (0–1023), V<sub>in</sub> = tegangan masukan analog, V<sub>ref</sub> = tegangan referensi. Resolusi nominal 10-bit berarti 1.024 tingkat kode; V<sub>ref</sub>/1024 adalah langkah ideal, bukan jaminan akurasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kode: N ≈ V<sub>in</sub> × 1024/V<sub>ref</sub>, dibatasi 0–1023. Tegangan: V<sub>in</sub> ≈ N × V<sub>ref</sub>/1024. Pada 5 V, 2,50 V memberi 2,50 × 1024/5 = 512 kode; pada 1,1 V, 0,55 V juga memberi 512. Pastikan masukan dalam rentang yang diizinkan, pilih referensi yang mencakup rentang sensor, lalu bandingkan bacaan dengan nilai ideal.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor 0–1,00 V dengan referensi 1,1 V: langkah ≈ 1,074 mV; pada 0,75 V, kode ideal ≈ 698. Latihan: 1,00 V dengan referensi 5 V menghasilkan ≈ 205. Pembulatan dan variasi rangkaian dapat mengubah bacaan beberapa hitungan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded, register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI tingkat lanjut.</p>
<h4>Keterkaitan</h4><p>Meneruskan perakitan Bab 9 dan menyiapkan Bab 10B tentang antarmuka sinyal. Pilih rentang tegangan sebelum menghubungkan sensor analog ke pin ADC.</p>
<h4>Kesalahan umum</h4><p>Memakai 1023 sebagai pembagi langkah; menganggap kode 1023 berarti tepat V<sub>ref</sub>; memilih 1,1 V untuk sinyal yang dapat melampauinya; menyamakan resolusi nominal dengan akurasi.</p>
</details>
<details>
<summary><h3>B. Pembagi tegangan resistif: sensor 5 V ke input 3,3 V</h3></summary>
<p><strong>Brief:</strong> Rancang, rakit, dan uji pembagi pasif untuk sensor analog 0–5 V sebelum masuk ADC maksimum 3,3 V.</p>
<h4>Tujuan</h4><p>Hitung rasio, pilih resistor, ukur keluaran, dan nilai batas aman sebelum menghubungkan sensor ke ADC.</p>
<h4>Poin bahasan</h4><ul>
<li>Resistor atas menghubungkan keluaran sensor ke simpul ADC; resistor bawah menghubungkan simpul ke ground. Satukan ground sensor dan penerima.</li>
<li>Pasangan 10 kΩ/20 kΩ mengubah 5,00 V menjadi 3,33 V; arus pembagi 0,167 mA, resistansi Thevenin sekitar 6,67 kΩ.</li>
<li>Periksa keluaran maksimum, toleransi resistor, dan lonjakan agar simpul tidak melampaui 3,3 V. Pembagi tidak mengubah protokol atau melindungi dari semua gangguan.</li>
<li>Hitung, rakit tanpa daya, ukur simpul terhadap ground, lalu sambungkan ke ADC. Bandingkan hasil dengan tegangan ukur dan periksa pengaruh beban.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066, docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf; Microchip ATmega328P Datasheet; praktik breadboard solderless dalam brief.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>R<sub>atas</sub> berada antara sensor dan simpul; R<sub>bawah</sub> antara simpul dan ground. V<sub>in</sub> ialah tegangan sensor terhadap ground bersama; V<sub>out</sub> ialah tegangan simpul ke ADC. Asumsi: batas ADC 3,3 V dan beban simpul tak berarti.</p>
<h4>Rumus &amp; prosedur</h4><p>V<sub>out</sub> = V<sub>in</sub> × R<sub>bawah</sub>/(R<sub>atas</sub> + R<sub>bawah</sub>). Untuk 5,00 V ke 3,00 V, rasio = 0,60; 10 kΩ/15 kΩ menghasilkan 3,00 V ideal. Arus = V<sub>in</sub>/(R<sub>atas</sub> + R<sub>bawah</sub>). Uji keluaran maksimum; sesuaikan impedansi sumber dan beban dengan kebutuhan ADC.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan 10 kΩ/20 kΩ, masukan 2,50 V dan 5,00 V menghasilkan 1,67 V dan 3,33 V ideal. Uji keamanan untuk sensor hingga 5,10 V pada ADC maksimum 3,3 V; tentukan rasio bermargin.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Sesudah 10A, subbab ini menghubungkan sensor analog ke ADC dan menjadi prasyarat 10C tentang translasi level logika digital. Tegangan referensi dan resolusi ADC hanya konteks, bukan konfigurasi perangkat lunak.</p>
<h4>Kesalahan umum</h4><p>Jangan menukar resistor tanpa hitung ulang, memisahkan ground, melampaui 3,3 V pada keluaran maksimum, atau mengukur tanpa acuan ground. Toleransi dan beban input dapat menggeser hasil dari nilai nominal.</p>
</details>
<details>
<summary><h3>C. Rangkaian level shifter bidireksional MOSFET (BSS138) untuk bus I2C</h3></summary>
<p><strong>Brief:</strong> Rancang, periksa, dan uji penerjemah dua arah BSS138 untuk bus I2C open-drain.</p>
<h4>Tujuan</h4><p>Rancang sambungan 3,3 V–5 V, pilih pull-up dari arus dan kapasitansi, lalu uji idle/rendah tanpa menganggap pin 5 V tahan 5 V.</p>
<h4>Poin bahasan</h4><ul><li>Per jalur, gate BSS138 ke 3,3 V, source ke SDA/SCL sisi 3,3 V, drain ke jalur sisi 5 V. Gunakan MOSFET kedua untuk jalur lainnya.</li><li>Pasang pull-up terpisah ke rel masing-masing: idle tinggi pada kedua sisi; saat salah satu sisi ditarik rendah, MOSFET meneruskan kondisi rendah.</li><li>Contoh awal: pull-up 4,7 kΩ per rel memberi arus rendah ≈0,70 mA (3,3 V) dan 1,06 mA (5 V), total ≈1,77 mA per jalur.</li><li>τ = R × C: 4,7 kΩ × 100 pF = 0,47 µs. Ukur bentuk gelombang bila kabel, perangkat, atau pull-up tambahan mengubah beban.</li><li>Sumber: Arduino® UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet; praktik dan spesifikasi umum solderless breadboard.</li></ul>
<h4>Definisi &amp; notasi</h4><p>V<sub>LV</sub>: rel 3,3 V; V<sub>HV</sub>: rel 5 V; R<sub>PU</sub>: resistor pull-up; C<sub>bus</sub>: kapasitansi total. SDA membawa data, SCL clock. Pasang satu MOSFET per jalur dengan source/drain sesuai sisi tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung arus rendah tiap pull-up: I = V/R; cocokkan dengan kemampuan perangkat bus. Matikan daya, satukan ground, pasang MOSFET dan pull-up ke rel masing-masing. Nyalakan: ukur idle SDA/SCL, yang harus mendekati 3,3 V dan 5 V pada sisi terkait. Tarik rendah dari kedua sisi bergantian; pastikan sisi lawan ikut rendah dan rel tidak terhubung langsung.</p>
<h4>Contoh &amp; latihan</h4><p>UNO R3 memakai logika 5 V; pin 3V3 berbatas 50 mA. Gambar penghubung ke perangkat 3,3 V dengan dua MOSFET, empat pull-up 4,7 kΩ, ground bersama, dan titik ukur. Hitung arus rendah serta τ pada C<sub>bus</sub> 100 pF; catat tegangan idle dan rendah terukur.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori pasif mendalam, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 10B dan mendahului Bab 10D. Hubungkan pemilihan rel dengan sensor analog dan ADC 10-bit Bab 10; jangan campur jalur analog dengan SDA/SCL.</p>
<h4>Kesalahan umum</h4><p>Jangan gabungkan SDA dan SCL pada satu MOSFET, tukar source/drain, abaikan ground, pasang pull-up hanya ke 5 V, atau tambah pull-up paralel tanpa hitung ulang arus. Pin 3V3 UNO R3 tidak boleh dibebani lebih dari 50 mA.</p>
</details>
<details>
<summary><h3>D. Filter low-pass RC sederhana pada input analog untuk meredam derau sampling</h3></summary>
<p><strong>Brief:</strong> Pilih dan uji filter RC satu kutub antara sensor dan ADC: frekuensi potong, respons, dan kompromi waktu respons.</p>
<h4>Tujuan</h4><p>Rancang filter untuk A0–A5 Arduino UNO R3; hitung frekuensi potong dan tegangan ADC, lalu nilai peredaman terhadap perubahan sinyal.</p>
<h4>Poin bahasan</h4><ul><li>Sensor → R seri → titik ukur ke pin analog; C dari titik itu ke GND. Satukan ground sensor dan papan.</li><li>Filter melemahkan frekuensi tinggi, bukan derau kuantisasi. ADC UNO R3 10-bit, referensi 5 V: 1 LSB ≈ 4,88 mV.</li><li>Cutoff lebih rendah meredam derau cepat, tetapi memperlambat respons. Ukur keluaran sensor sebelum memilih R dan C.</li><li>Sumber: Arduino UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet; praktik breadboard umum: kapasitansi parasitik antar-strip orde beberapa pF.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R: resistansi (Ω); C: kapasitansi (F); τ: konstanta waktu (s); f<sub>c</sub>: frekuensi potong (Hz). Pada f<sub>c</sub>, amplitudo = 0,707 masukan (−3 dB). Asumsi: impedansi sumber rendah dan beban ADC tak mengubah respons berarti.</p>
<h4>Rumus &amp; prosedur</h4><p>τ = RC; f<sub>c</sub> = 1/(2πRC). Untuk R = 4,7 kΩ, C = 100 nF: τ = 0,47 ms, f<sub>c</sub> ≈ 339 Hz; rasio amplitudo ≈ 0,989 pada 50 Hz dan ≈ 0,321 pada 1 kHz. Pasang dekat pin analog; amati tegangan dan kestabilan pembacaan. Waktu langkah ke ≈99% nilai akhir = 4,6τ = 2,16 ms.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sinyal sensor 10 Hz dan derau 1 kHz, rangkaian contoh memberi rasio ≈ 1,000 dan ≈ 0,321. Hitung f<sub>c</sub> untuk R = 10 kΩ, C = 100 nF; bandingkan respons 10 Hz dan 1 kHz. Asumsikan sumber ideal; jelaskan dampak τ.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Melanjutkan sensor dan ADC (Bab 10C), menjadi dasar antarmuka analog sebelum translasi level logika (Bab 10E). Cocokkan hasil hitung dengan batas tegangan masukan dan konfigurasi papan.</p>
<h4>Kesalahan umum</h4><p>Filter tak mengatasi semua derau. Hindari cutoff di bawah frekuensi perubahan sensor, ground terpisah, kapasitor ke rel positif, dan mengabaikan waktu tunggu. Resolusi 10-bit bukan akurasi 10-bit.</p>
</details>
<details>
<summary><h3>E. Kompensasi impedansi sumber agar waktu sampling ADC tetap akurat</h3></summary>
<p><strong>Brief:</strong> Nilai impedansi sumber terhadap pengisian kapasitor sampel ADC, lalu uji mitigasi pada prototipe.</p>
<h4>Tujuan</h4><p>Hubungkan sensor ke ADC 10-bit ATmega328P dengan galat pemantapan &lt;½ LSB sebelum konversi; bandingkan impedansi, waktu akuisisi, dan hasil ukur.</p>
<h4>Poin bahasan</h4><ul><li>Model masukan: kapasitor sampel diisi melalui resistansi keluaran sensor dan jalur; perubahan kanal/tegangan menampakkan pembebanan.</li><li>Contoh: clock ADC 125 kHz pada sistem 16 MHz, prescaler 128; siklus 8 µs. Periksa waktu akuisisi, bukan hanya laju pembaruan.</li><li>Bandingkan sumber rendah dan pembagi sensor beresistansi tinggi; setelah pindah kanal, catat beberapa bacaan dan selisih terhadap sumber rendah.</li><li>Mitigasi: turunkan resistansi Thévenin, gunakan pengikut tegangan, atau kapasitor dekat pin ADC; perhitungkan pemulihan sinyal dan laju baca.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P datasheet; AVR042.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R<sub>s</sub>: resistansi Thévenin sensor dan jalur; C<sub>s</sub>: kapasitansi sampel efektif; τ=R<sub>s</sub>C<sub>s</sub>. ADC 10-bit: ½ LSB=1/2048 skala penuh. C<sub>f</sub> menyediakan muatan lokal, tetapi diisi ulang melalui R<sub>s</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>Galat sisa RC=e<sup>−t/(R<sub>s</sub>C<sub>s</sub>)</sup>; syarat ½ LSB: t≥ln(2048)R<sub>s</sub>C<sub>s</sub>≈7,62R<sub>s</sub>C<sub>s</sub>. Ilustrasi C<sub>s</sub>=14 pF, R<sub>s</sub>=10 kΩ: τ=0,14 µs; t minimum≈1,07 µs. Nilai C<sub>s</sub> bukan jaminan; verifikasi waktu akuisisi pada datasheet dan konfigurasi ADC, termasuk saat pindah kanal.</p>
<h4>Contoh &amp; latihan</h4><p>Sumber 2,5 V, R<sub>s</sub>=100 kΩ, asumsi C<sub>s</sub>=14 pF: τ=1,4 µs; t untuk ½ LSB≈10,7 µs. Bandingkan dengan waktu akuisisi, uji setelah diberi buffer, lalu catat galat hitungan ADC 0–1023.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Kelanjutan Bab 10D, sebelum Bab 11: kaitkan impedansi dengan pembagi sensor dan pembacaan ADC, bukan translasi level I2C, SPI, atau UART.</p>
<h4>Kesalahan umum</h4><p>Menyamakan siklus ADC dengan akuisisi; menganggap 14 pF universal; menilai akurasi dari satu bacaan; memasang kapasitor besar tanpa menghitung pengisian ulang melalui resistansi sensor.</p>
</details>
</details>


<details>
<summary><h2>Bab 11: Ekosistem Shield Arduino R3: Standar Pinout dan Arsitektur Tumpuk</h2></summary>

<p><strong>Catatan:</strong> Menguraikan konvensi mekanis dan elektris standar pinout R3 agar shield komersial maupun kustom dapat ditumpuk dengan aman.</p>

<details>
<summary><h3>A. Pin SDA/SCL dekat AREF dan IOREF pada standar R3</h3></summary>
<p><strong>Brief:</strong> Identifikasi fungsi pin tambahan UNO R3 dan verifikasi kompatibilitas listrik shield bertumpuk; konektor cocok tidak menjamin tegangan cocok.</p>
<h4>Tujuan</h4><p>Identifikasi SDA, SCL, IOREF; bedakan jalur I²C dari catu daya dan periksa kompatibilitas sebelum memasang shield.</p>
<h4>Poin bahasan</h4><ul><li>SDA/SCL dekat AREF memberi akses tambahan ke I²C; pada UNO R3 terhubung ke fungsi A4/SDA dan A5/SCL, bukan bus terpisah.</li><li>IOREF adalah keluaran acuan level logika untuk deteksi oleh shield; UNO R3 berlogika 5 V. IOREF bukan catu beban shield.</li><li>Sebelum menumpuk: cocokkan orientasi header, petakan pin, verifikasi level shield terhadap IOREF, dan pastikan keluaran shield tidak memberi tegangan tak sesuai ke jalur sinyal.</li><li>Batas UNO: catu 5 V; rekomendasi 20 mA per I/O, absolut 40 mA per I/O. Batas ini bukan izin menarik arus itu dari IOREF atau semua pin serentak.</li><li>Sumber: Arduino® UNO R3 Official Datasheet, SKU A000066; Arduino® Mega 2560 Rev3 Official Datasheet, SKU A000067; Microchip ATmega328P Datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>SDA = data, SCL = clock pada I²C; label dekat AREF sama jalurnya dengan A4/A5. IOREF = acuan tegangan logika papan (UNO R3: 5 V). AREF adalah masukan referensi ADC, bukan IOREF.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa V<sub>logika shield</sub> ≤ V<sub>IOREF papan</sub> hanya bila shield memakai IOREF sebagai acuan; cek pula tegangan maksimum tiap pin. Shield 3,3 V pada UNO 5 V tidak otomatis aman: sinyal papan 5 V dapat melampaui toleransi masukan tanpa translasi level. Catat SDA, SCL, IOREF, level logika, dan status translasi.</p>
<h4>Contoh &amp; latihan</h4><p>Buat tabel kompatibilitas shield I²C 3,3 V dengan UNO R3: tandai SDA/SCL, tulis IOREF = 5 V, lalu tentukan kebutuhan translasi tiap jalur papan-ke-shield dari spesifikasi masukan. Konektor R3 yang cocok bukan bukti aman.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 10 dan sebelum Bab 11B; lanjutkan dari identifikasi pin R3 ke mekanika tumpuk dan pemeriksaan kompatibilitas shield.</p>
<h4>Kesalahan umum</h4><p>Menganggap SDA/SCL sebagai bus kedua; menyamakan AREF dan IOREF; memakai IOREF untuk mencatu beban; atau memasang shield 3,3 V pada UNO 5 V tanpa cek toleransi masukan dan translasi level.</p>
</details>
<details>
<summary><h3>B. Header tumpuk (stacking headers) kaki panjang dan clearance mekanis USB-B</h3></summary>
<p><strong>Brief:</strong> Ukur tinggi stacking header dan clearance USB-B pada UNO R3 sebelum menumpuk shield; dimensi komponen bervariasi.</p>
<h4>Tujuan</h4><p>Pilih header dari tinggi rakitan terukur, cek benturan shield–rumah USB-B, dan catat hasil uji.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan panjang kaki yang menembus PCB dan tinggi soket di atas PCB; ukur komponen aktual, bukan mengandalkan nama atau foto.</li><li>UNO R3 berukuran 68,6 × 53,4 mm; ukuran papan tidak menentukan tinggi USB-B. Ukur tonjolan konektor dan ruang shield terpisah.</li><li>Cek keselarasan baris header dengan soket shield serta kedalaman kaki; hindari kontak dengan papan bawah atau komponen antarlapisan.</li><li>Contoh: H = 12,0 mm, h = 9,5 mm, margin m = 1,0 mm; K = 12,0 − 9,5 − 1,0 = 1,5 mm.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; praktik pengukuran mekanis rakitan; spesifikasi umum breadboard solderless.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Stacking header: kaki panjang dan soket atas untuk papan berikutnya. Clearance USB-B, C: jarak minimum rumah konektor ke permukaan/komponen yang berpotensi berbenturan. H: ruang vertikal; h: tinggi rakitan pada titik yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>K = H − h − m, dengan m margin rancangan. Matikan daya, lepas kabel USB, lalu ukur H dan h dengan penggaris atau kaliper di titik terdekat. Uji pasang tanpa menekan papan; ukur C di sisi rumah USB-B dan cocokkan dengan bukaan shield.</p>
<h4>Contoh &amp; latihan</h4><p>Catat H, h, m, K, C pada UNO R3 dua lapis. Jika K = −0,5 mm, margin tidak terpenuhi: ganti header atau ubah bukaan shield, lalu ukur ulang. Ulangi dengan kabel USB-B terpasang dan tandai titik terdekat tepi shield.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Subbab 11A menetapkan acuan pinout; subbab ini memeriksa kecocokan fisik tumpukan; subbab 11C membahas batas antarmuka shield.</p>
<h4>Kesalahan umum</h4><p>Menyamakan panjang kaki dengan tinggi soket; mengukur tanpa kabel USB-B; mengabaikan komponen yang menonjol di bawah shield; atau memakai ukuran papan sebagai tinggi konektor.</p>
</details>
<details>
<summary><h3>C. Distribusi sinyal SPI melalui header ICSP agar lintas Uno dan Mega</h3></summary>
<p><strong>Brief:</strong> Rancang dan verifikasi jalur SPI shield via ICSP 2×3 agar sesuai pada Uno R3 dan Mega 2560 Rev3.</p>
<h4>Tujuan</h4><p>Tetapkan MOSI, MISO, SCK, daya, GND, dan RESET; bedakan nomor pin digital yang berubah dari fungsi SPI pada header.</p>
<h4>Poin bahasan</h4><ul>
<li>Beri footprint ICSP label fungsi; cocokkan orientasi pin 1 dengan gambar mekanis dan silkscreen, bukan asumsi arah pandang.</li>
<li>Uno R3: MOSI=D11, MISO=D12, SCK=D13, SS=D10. Mega 2560 Rev3: MOSI=D51, MISO=D50, SCK=D52, SS=D53. SS bukan pengganti tiga jalur SPI ICSP.</li>
<li>Ambil MOSI/MISO/SCK dari ICSP, bukan D11–D13 yang tidak memetakan SPI Mega. Jika memakai SS, tetapkan jalur dan verifikasi kompatibilitas papan sasaran.</li>
<li>Tanpa daya, uji kontinuitas kontak ICSP ke konektor: jalur langsung mendekati 0 Ω; antarnet tidak boleh hubung singkat. Periksa orientasi.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Arduino Mega 2560 Rev3 Official Datasheet, SKU A000067; docs.arduino.cc/resources/datasheets/.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SPI: antarmuka serial sinkron; MOSI membawa data dari pengendali, MISO menuju pengendali, SCK adalah clock, SS memilih perangkat. ICSP ialah header pemrograman 2×3 yang juga menyediakan SPI pada kedua papan R3. VCC/GND adalah catu/referensi; RESET aktif-rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemetaan: MOSI→MOSI, MISO→MISO, SCK→SCK, GND→GND; jangan silang MOSI/MISO. Buat skema dan footprint, cocokkan simbol dengan pinout resmi, lalu uji kontinuitas serta hubung singkat sebelum memberi daya. Sesuaikan tegangan logika shield dengan papan 5 V; tegangan ini bukan izin melampaui batas arus papan.</p>
<h4>Contoh &amp; latihan</h4><p>Shield memakai tiga jalur ICSP dan SS terpisah: D10 pada Uno, atau D53 bila Mega ditargetkan. Latihan: tabelkan kontinuitas enam kontak ICSP terhadap tiga net SPI dan GND sebelum dan sesudah shield dipasang.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux, ESD, komponen pasif, regulator switching/linier, atau desain PCB dan EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 11B tentang mekanis dan elektris shield; menyiapkan Bab 11D tentang kompatibilitas tumpukan dan konektor.</p>
<h4>Kesalahan umum</h4><p>Menganggap D11–D13 sebagai SPI semua papan; menukar MOSI/MISO; mencerminkan footprint ICSP; menganggap SS sebagai jalur SPI bersama; atau menilai kompatibilitas dari bentuk konektor saja.</p>
</details>
<details>
<summary><h3>D. Pemetaan konflik pin (pin clash) pada tumpukan shield bertingkat</h3></summary>
<p><strong>Brief:</strong> Audit perebutan pin dan kompatibilitas listrik shield UNO R3; catat pemetaan dan uji yang dapat diverifikasi.</p>
<h4>Tujuan</h4><p>Buat peta pin per shield, temukan pemakaian bersama, periksa batas arus, dan susun tabel konflik serta uji—bukan firmware.</p>
<h4>Poin bahasan</h4><ul>
<li>Inventarisasi pin, arah, fungsi, level logika, arus, dan kemungkinan alih fungsi. Bedakan konflik nama dari konflik listrik: input kompatibel dapat berbagi sinyal; keluaran yang menggerakkan sinyal berbeda berpotensi bertentangan.</li>
<li>Matriks: baris shield, kolom D0–D13 dan A0–A5; tandai pemakaian, lalu audit irisan. Audit daya dan ground terpisah.</li>
<li>UNO R3: 14 pin digital, 6 PWM (D3, D5, D6, D9, D10, D11), 6 input analog (A0–A5), logika 5 V; rekomendasi arus I/O 20 mA, batas absolut 40 mA—bukan target operasi.</li>
<li>Contoh: dua output berbagi D9, masing-masing 15 mA; 15 + 15 = 30 mA, melebihi rekomendasi 20 mA/I/O. Tandai konflik, ubah pemetaan atau gunakan antarmuka sesuai, lalu cek kebutuhan aktual pada dokumentasi shield.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Arduino® Mega 2560 Rev3 Official Datasheet (SKU A000067); Microchip ATmega328P Datasheet &amp; AVR042.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>P<sub>X</sub> = himpunan pin shield X; P<sub>A</sub> ∩ P<sub>B</sub> = pin bersama, bukan bukti sambungan aman. Klasifikasikan pin sebagai input, output, daya, ground, atau tidak digunakan; catat tegangan dan arus menurut sumber shield.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung C = P<sub>A</sub> ∩ P<sub>B</sub> untuk setiap pasangan dan seluruh tumpukan. Jumlahkan arus beban aktual pada tiap output; bandingkan dengan rekomendasi 20 mA UNO R3. Periksa arah output, logika 5 V, daya, dan konektor. Konflik tetap belum terselesaikan sampai pemetaan diubah atau kompatibilitas dibuktikan.</p>
<h4>Contoh &amp; latihan</h4><p>Shield A dan B memakai D9 sebagai output: irisan {D9}. Jika mengendalikan sinyal berbeda, tandai konflik, sekalipun arus gabungan belum diketahui. Latihan: untuk tiga shield pada D5, D9, A0, hitung irisan setiap pasangan dan catat data yang perlu diverifikasi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas firmware/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Melanjutkan mekanik dan pinout Bab 11C; menyiapkan pemilihan serta penumpukan shield Bab 11E. Pemetaan berlaku untuk UNO R3. Mega 2560 Rev3 memiliki jumlah dan pemetaan pin berbeda; audit terpisah.</p>
<h4>Kesalahan umum</h4><p>Jangan anggap nama pin sama berarti aman diparalelkan, kapasitas pin sama dengan catu daya, atau 40 mA sebagai arus kerja. Jangan abaikan arus/level logika yang tak tercantum. Data shield yang hilang berarti belum terverifikasi, bukan kompatibel.</p>
</details>
<details>
<summary><h3>E. Dokumentasi matriks alokasi pin dan jalur daya per lapisan shield</h3></summary>
<p><strong>Brief:</strong> Petakan pin dan daya tiap lapisan shield untuk memeriksa konflik serta batas listrik sebelum perakitan.</p>
<h4>Tujuan</h4><p>Hubungkan konektor UNO R3, fungsi pin, lapisan shield, jalur daya, dan arus beban. Matriks bukti kompatibilitas; bukan pengganti skema atau pengukuran.</p>
<h4>Poin bahasan</h4><ul><li>Catat D0–D13, A0–A5, 5V, 3V3, VIN, GND, RESET, AREF; tandai digunakan, diteruskan, atau NC. PWM: D3, D5, D6, D9, D10, D11.</li><li>Satu baris per pin; kolom UNO, shield bawah, tengah, atas. Catat fungsi, arah sinyal, tegangan logika, arus, konflik. Pin sejajar belum tentu bebas dipakai bersama.</li><li>Pisahkan jalur 5V, 3V3, VIN, GND; catat sumber, konektor, beban per lapisan, arus total perkiraan, titik ukur. UNO R3: 3V3 maksimum 50 mA; DC per I/O 20 mA rekomendasi, 40 mA absolut.</li><li>Catat revisi .kicad_sch/.kicad_pcb, ERC, DRC, plot Gerber, berkas bor, pemeriksaan 3D.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Arduino Mega 2560 Rev3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation.</li></ul>
<h4>Definisi &amp; notasi</h4><p>U=UNO; L1–L3=shield bawah ke atas; NC=tidak tersambung; !=konflik. I=arus datasheet; ΣI=jumlah beban. Bedakan batas rekomendasi dan absolut.</p>
<h4>Rumus &amp; prosedur</h4><p>Per rel: ΣI = I(U) + I(L1) + I(L2) + I(L3), dalam mA, hanya beban rel itu. Bandingkan dengan batas sumber terdokumentasi; jika tak tersedia, tandai “belum diverifikasi”. Periksa arus I/O dan konflik pin; samakan revisi pemeriksaan skema, konektor, jalur.</p>
<h4>Contoh &amp; latihan</h4><p>L1 menarik 18 mA dan L2 24 mA dari 3V3: ΣI=42 mA, tersisa 8 mA dari maksimum UNO R3 50 mA. L3 menambah 10 mA: ΣI=52 mA, melampaui batas 2 mA. Latihan: buat matriks tiga lapisan dan tandai pin yang dipakai bersama sebagai konflik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), desain PCB atau EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Menerapkan pinout dan tumpukan Bab 11; setelah 11D, sebelum Bab 12. Mega 2560 Rev3 berbeda ukuran dan jumlah I/O; catat sebagai variasi, bukan setara UNO R3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan batas rel 3V3; menyamakan 40 mA absolut dengan 20 mA rekomendasi; menghilangkan GND; menyalin pemetaan UNO ke Mega tanpa memeriksa konektor dan pin.</p>
</details>
</details>


<details>
<summary><h2>Bab 12: Prototyping dengan Shield Fungsional Utama</h2></summary>

<p><strong>Catatan:</strong> Mengkaji arsitektur perangkat keras, kebutuhan daya, dan wiring pendamping pada kategori shield paling umum di laboratorium.</p>

<details>
<summary><h3>A. Protoshield dan mini breadboard untuk sub-rangkaian eksperimental permanen</h3></summary>
<p><strong>Brief:</strong> Pasang sub-rangkaian teruji pada protoshield; gunakan mini breadboard yang dapat diganti. Verifikasi kecocokan mekanis, daya, dan wiring.</p>
<h4>Tujuan</h4><p>Petakan koneksi, periksa arus, dan dokumentasikan modul agar dapat diuji ulang tanpa mengubah wiring utama Arduino.</p>
<h4>Poin bahasan</h4><ul><li>Protoshield berlubang untuk sambungan menetap; mini breadboard solderless untuk eksperimen. Cocokkan header, orientasi, dan ruang: UNO R3 68,6 × 53,4 mm; Mega 2560 Rev3 101,52 × 53,3 mm.</li><li>Petakan rel 5 V, GND, sinyal; tandai rel yang terputus di tengah dan uji kontinuitas sebelum daya. Gunakan kawat inti tunggal 22–26 AWG.</li><li>UNO R3: rekomendasi maksimum 20 mA per I/O, batas absolut 40 mA; pin 3V3 maksimum 50 mA. Tujuh beban 8 mA = 56 mA, melampaui batas pin 3V3 (50 mA).</li><li>Kontak breadboard sekitar 5–50 mΩ per klip, kapasitansi antar-strip beberapa pF, frekuensi praktis hingga sekitar 5 MHz. Dokumentasikan dan uji sebelum menetapkan modul.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Arduino Mega 2560 Rev3 Official Datasheet; spesifikasi umum breadboard solderless.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Protoshield membawa rangkaian di atas papan mikrokontroler; mini breadboard menyediakan kontak tanpa solder. VCC: rel catu; GND: acuan; I/O: masukan/keluaran. Labeli pin dan tujuan, misalnya D9 → masukan modul.</p>
<h4>Rumus &amp; prosedur</h4><p>I<sub>total</sub> = I<sub>1</sub> + I<sub>2</sub> + … . Catat sumber, tegangan, dan arus cabang; batas pin ≠ kapasitas catu. Buat skema, pasang tanpa daya, cek polaritas dan kontinuitas, lalu ukur tegangan rel serta beban saat menyala. KiCad: simpan .kicad_sch dan .kicad_pcb; jalankan ERC dan DRC.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor 3 kabel pada UNO R3: VCC → 5 V, GND → GND, keluaran → A0. Petakan rel, ukur arus, pastikan 5 V dan GND tidak tersambung langsung; ulangi dengan rel terputus di tengah dan catat kontinuitas.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan pemeriksaan antarmuka perangkat keras Bab 11 dan menyiapkan Bab 12B tentang kategori shield fungsional berikutnya.</p>
<h4>Kesalahan umum</h4><p>Anggap rel breadboard selalu tersambung; campur 5 V dan 3,3 V tanpa verifikasi; bebani satu I/O melebihi rekomendasi; atau pasang modul tanpa memeriksa header dan ruang papan.</p>
</details>
<details>
<summary><h3>B. Motor driver shield (H-bridge) dan pemisahan jumper catu motor eksternal</h3></summary>
<p><strong>Brief:</strong> Periksa pemisahan daya logika dan motor; susunan jumper serta batas arus bergantung pada shield.</p>
<h4>Tujuan</h4><p>Menentukan jalur catu, jumper, dan batas driver sebelum wiring motor.</p>
<h4>Poin bahasan</h4><ul>
<li>Telusuri skema/label: masukan logika, masukan motor, GND, keluaran motor, dan jumper penghubung rel.</li>
<li>H-bridge membalik polaritas motor untuk mengatur arah; pin Arduino memberi sinyal kendali, bukan arus motor.</li>
<li>Catat tegangan dan arus motor, rentang masukan, serta batas arus driver dari dokumentasi shield.</li>
<li>Setelah jumper dilepas, verifikasi jalur catu motor terputus. Hubungkan GND bersama bila diperlukan sebagai referensi sinyal.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Arduino Mega 2560 Rev3 Official Datasheet, SKU A000067; dokumentasi shield terpilih untuk spesifikasi jumper dan driver.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>H-bridge: sakelar elektronik pembalik polaritas beban. VM: catu motor; VLOGIC: catu logika; IM: arus motor; GND: titik referensi. Fungsi jumper harus dipastikan dari skema; melepasnya tidak otomatis memutus GND.</p>
<h4>Rumus &amp; prosedur</h4><p>Daya masukan motor: P = VM × IM. Motor 6 V, 0,4 A: 2,4 W pada kondisi label; ini tidak membuktikan driver mampu menangani arus awal atau macet. Cocokkan rating driver, catu, polaritas, dan rentang tegangan. Matikan catu sebelum memindah jumper; ukur kontinuitas tanpa daya, sambungkan catu ke terminal yang ditetapkan, periksa VM, lalu uji tanpa beban pada tegangan rendah sesuai spesifikasi. UNO R3: rekomendasi 20 mA per I/O, batas absolut 40 mA—bukan rating keluaran motor.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk motor 6 V, 0,4 A dan masukan motor terpisah, diagramkan VM–driver–motor serta VLOGIC–shield–Arduino; tandai posisi jumper sesuai skema. Daya nominal = 2,4 W. Sebelum memilih catu, cari arus awal motor, rating kanal driver, dan batas tegangan masukan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++; soldering, flux, ESD; teori komponen pasif; regulator switching/linier; desain PCB atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 12A, mendahului Bab 12C. Pemeriksaan pin dan daya menjadi masukan wiring berikutnya. UNO: D0–D13; PWM pada D3, D5, D6, D9, D10, D11.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua jumper memisahkan VM–VLOGIC; memasok motor dari pin I/O; melepas GND tanpa memeriksa referensi kendali; memilih catu dari arus nominal saja tanpa memeriksa rating driver dan arus awal.</p>
</details>
<details>
<summary><h3>C. Data logging shield (SD card + RTC DS1307/DS3231) dan manajemen chip select SPI</h3></summary>
<p><strong>Brief:</strong> Rancang dan periksa shield pencatat data: SD melalui SPI, RTC DS1307/DS3231 melalui I²C. Fokus: antarmuka, daya, wiring, dan chip select (CS), bukan perakitan final.</p>
<h4>Tujuan</h4><p>Petakan host–SD–RTC, bedakan SPI/I²C, dan pastikan hanya perangkat SPI yang dituju aktif.</p>
<h4>Poin bahasan</h4><ul><li>Catat tegangan kerja Arduino, SD, dan RTC dari dokumentasi; jangan anggap semua modul SD menerima logika 5 V.</li><li>SPI: SCK, MOSI, MISO, CS; tiap perangkat memiliki CS sendiri. CS SD tidak aktif saat perangkat lain bertransaksi.</li><li>DS1307/DS3231 memakai I²C bersama pada SDA/SCL. Periksa pull-up dan tegangannya sebelum koneksi ke UNO 5 V.</li><li>Jumlahkan arus papan dan periferal. UNO R3: rekomendasi 20 mA/I/O, batas absolut 40 mA, maksimum pin 3V3 50 mA.</li><li>Sumber: Arduino UNO R3 Official Datasheet (SKU A000066); Arduino Mega 2560 Rev3 Official Datasheet (SKU A000067); Microchip ATmega328P Datasheet, AVR042; dokumentasi resmi RTC dan modul SD.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CS memilih perangkat SPI; SCK clock, MOSI data host-ke-perangkat, MISO data perangkat-ke-host. I²C memakai SDA (data) dan SCL (clock). RTC menjaga waktu; SD menyimpan catatan. Mega 2560 Rev3: SPI pin 50–53, I²C pin 20 (SDA)/21 (SCL); sesuaikan dengan papan.</p>
<h4>Rumus &amp; prosedur</h4><p>I_total = I_papan + I_SD + I_RTC + I_beban lain. Ambil arus dari lembar data; jangan lampaui rating sumber atau pin. Buat tabel sinyal, pin host, tegangan, dan keadaan CS saat diam. Uji tiap periferal, lalu keduanya; pastikan CS perangkat SPI tidak aktif bersamaan. Catat tegangan operasi, akses SD, dan pembacaan waktu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Mega, contohkan CS SD pin 10 dan perangkat SPI tambahan pin 9; bus SPI tetap pin 50–53. Latihan: tabelkan SPI, SDA/SCL, CS, dan tegangan; hitung I_total dari tiga nilai arus dokumentasi, lalu bandingkan dengan rating catu.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut. Ikuti spesifikasi modul aktual untuk tegangan dan arus.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 12B dan mendahului Bab 12D. Gunakan pemetaan pin dan anggaran daya untuk wiring shield serta pemeriksaan sistem berikutnya.</p>
<h4>Kesalahan umum</h4><p>CS bersama atau mengambang, asumsi logika SD 5 V, dan pull-up SDA/SCL tak diperiksa dapat memicu konflik atau kerusakan. Pin SPI Mega berbeda dari UNO; cek pinout sebelum memasang shield.</p>
</details>
<details>
<summary><h3>D. Ethernet/Wi-Fi shield dan pertimbangan lonjakan arus transmisi</h3></summary>
<p><strong>Brief:</strong> Cocokkan shield, papan, catu, dan wiring sebelum operasi; kebutuhan tegangan/arus shield berbeda dari batas papan.</p>
<h4>Tujuan</h4><p>Petakan antarmuka dan catu, nilai lonjakan arus dari spesifikasi atau ukur, lalu uji tegangan saat beban jaringan berubah.</p>
<h4>Poin bahasan</h4><ul>
<li>Verifikasi daya, ground, SPI, dan pin tambahan. UNO R3 berlogika 5 V; pin 3V3 maksimum 50 mA, bukan catu shield tanpa spesifikasi.</li>
<li>UNO R3: ATmega328P 16 MHz, 14 I/O digital, 6 PWM; rekomendasi 20 mA/I/O, batas absolut 40 mA—bukan target. Jangan alirkan arus radio melalui I/O.</li>
<li>Mega 2560 Rev3 memakai SPI pin 50–53. Periksa pemetaan dan tegangan; jangan anggap kompatibel dengan UNO.</li>
<li>Ukur dekat konektor saat siaga dan transmisi berulang; catat arus puncak, durasi, penurunan tegangan, dan metode. Gunakan catu sesuai spesifikasi shield.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066, docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf; Arduino Mega 2560 Rev3 Official Datasheet, SKU A000067, docs.arduino.cc/resources/datasheets/A000067-datasheet.pdf.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Lonjakan transmisi: kenaikan arus singkat saat radio mengirim. I<sub>puncak</sub> = arus maksimum terukur; ΔV = penurunan tegangan; R<sub>jalur</sub> = resistansi total kabel dan kontak; Δt = durasi. Nilai shield berasal dari spesifikasi atau ukur, bukan batas papan.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔV = I<sub>puncak</sub> × R<sub>jalur</sub>. Contoh: 0,30 A × 0,20 Ω = 0,06 V. Estimasi kapasitor ideal: C ≥ I × Δt/ΔV; 0,30 A selama 2 ms dengan batas 0,30 V memberi C ≥ 0,002 F = 2.000 µF. Estimasi ini bukan nilai final; cocokkan spesifikasi dan kemampuan catu, lalu ukur ulang.</p>
<h4>Contoh &amp; latihan</h4><p>Tabelkan tegangan shield dan arus pada siaga, awal transmisi, dan transmisi berulang. Catu 5,0 V turun ke 4,7 V: ΔV = 0,3 V; bandingkan rentang operasi shield. Ulangi dengan kabel lebih pendek dan ground kokoh, ubah satu variabel tiap uji.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator, desain PCB, atau EMI lanjut. Ikuti lembar spesifikasi shield.</p>
<h4>Keterkaitan</h4><p>Melanjutkan pemilihan shield Bab 12C dan menyiapkan integrasi Bab 12E; kaitkan arus dengan kapasitas catu dan batas papan.</p>
<h4>Kesalahan umum</h4><p>Menganggap pin 3V3 UNO mencatu semua radio; memakai 40 mA/I/O sebagai arus kerja; mengabaikan ground bersama; atau menganggap USB 500 mA khusus shield tanpa menghitung beban total dan kondisi catu.</p>
</details>
<details>
<summary><h3>E. Sensor/relay shield industrial dan isolasi terminal sekrup</h3></summary>
<p><strong>Brief:</strong> Nilai kecocokan shield sensor/relay, jalur daya, pemisahan logika-lapangan, dan wiring terminal sekrup. Periksa spesifikasi dan rakit prototipe tegangan rendah; label “industrial” bukan bukti isolasi.</p>
<h4>Tujuan</h4><p>Petakan terminal daya, sensor, relay, dan pin Arduino; hitung arus dari datasheet; periksa rangkaian sebelum memberi daya tanpa melampaui batas papan/modul.</p>
<h4>Poin bahasan</h4><ul>
<li>Pisahkan rating catu kumparan, kontak, dan level logika; verifikasi rating tiap terminal. Kompatibilitas Arduino tidak membuktikan kontak aman.</li>
<li>Pastikan diagram menyatakan apakah optoisolasi memisahkan sinyal, catu, dan ground. Tanpa bukti, anggap sisi logika dan lapangan tidak terisolasi.</li>
<li>UNO R3: logika 5 V; arus I/O rekomendasi 20 mA, batas absolut 40 mA; pin 3V3 maksimum 50 mA. Jangan catu kumparan dari I/O.</li>
<li>Buat tabel pin-terminal dan jumlahkan arus berdasarkan datasheet. <strong>Sumber:</strong> Arduino UNO R3 Official Datasheet; Arduino Mega 2560 Rev3 Official Datasheet; Microchip ATmega328P Datasheet, AVR042; praktik breadboard tanpa solder.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>NO: normal-terbuka; NC: normal-tertutup; COM: terminal bersama. VLOG: tegangan logika; VFIELD: tegangan sensor/beban. Catat isolasi hanya bila produsen menyatakan batas dan metode pemisahannya.</p>
<h4>Rumus &amp; prosedur</h4><p>I<sub>total</sub> = ΣI<sub>modul</sub>. Dua sensor 12 mA + indikator 8 mA = 32 mA; bandingkan dengan kapasitas catu yang dipakai. Sebelum nyala, cocokkan pin/polaritas dan rating, cek hubung singkat, lalu ukur catu tanpa beban. Kencangkan terminal sesuai torsi produsen; jepit konduktor, bukan isolasi kabel.</p>
<h4>Contoh &amp; latihan</h4><p>Petakan UNO R3, sensor 5 V/12 mA, dan shield relay (arus kumparan dari datasheet). Hitung arus total, tandai catu, petakan NO/NC/COM, lalu tentukan apakah spesifikasi shield membuktikan isolasi.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator, desain PCB, atau EMI lanjut. Jangan gunakan tegangan jaringan pada latihan.</p>
<h4>Keterkaitan</h4><p>Letakkan setelah 12D dan sebelum 12F; kaitkan pemilihan pin serta batas arus dengan Arduino, lalu lanjutkan ke kategori shield berikutnya.</p>
<h4>Kesalahan umum</h4><p>Jangan anggap semua terminal berbagi ground, samakan rating kontak dengan kumparan, atau jadikan 40 mA arus kerja. Breadboard memiliki resistansi kontak sekitar 5–50 mΩ per klip dan kapasitansi parasitik beberapa pF; bukan terminal lapangan atau jalur relay berarus besar.</p>
</details>
<details>
<summary><h3>F. LCD Keypad shield: pembagian tegangan tombol analog dan alokasi pin 4-bit</h3></summary>
<p><strong>Brief:</strong> Petakan jalur LCD, ukur ladder tombol di A0, lalu verifikasi daya dan kecocokan pin shield-Arduino.</p>
<h4>Tujuan</h4><p>Buat tabel pin, perkirakan kode ADC dari tegangan tombol, dan tandai hasil berimpit atau berubah-ubah.</p>
<h4>Poin bahasan</h4><ul>
<li>LCD 4-bit mengirim nibble bergantian melalui D4–D7; konvensi umum: RS=D8, Enable=D9. Verifikasi label atau skema shield.</li>
<li>Ladder resistor berbagi A0; ukur terhadap GND tanpa tombol dan saat tiap tombol ditekan.</li>
<li>ADC 10-bit, Vref 5 V: 1 hitungan ideal = 5/1024 ≈ 4,88 mV; 1,00 V ≈ 205 hitungan. Toleransi resistor dan Vref mengubah hasil nyata.</li>
<li>Pastikan shield cocok dengan header UNO dan logika 5 V. Arus rekomendasi per I/O UNO 20 mA; jangan suplai LCD atau lampu latar dari pin sinyal.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet. Pemetaan pin dan ambang tombol: rujuk skema atau pengukuran shield.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ADC mengubah tegangan analog menjadi kode digital. Untuk rentang 0–Vref, N = (Vin/Vref) × 1024 (dibatasi pada rentang 0–1023); Vin ialah tegangan A0. Ladder tombol menghasilkan level Vin berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat pin dari skema, ukur A0–GND dengan multimeter, lalu hitung N. Contoh: Vref=5,00 V dan Vin=2,00 V, N≈1023×2/5=409. Ulangi tiap tombol, tabelkan tegangan/kode, dan bandingkan jarak. Rentang berdekatan berisiko salah klasifikasi; jangan tetapkan ambang tanpa pengukuran berulang.</p>
<h4>Contoh &amp; latihan</h4><p>Ukur tanpa tombol dan empat tombol: lima keadaan. Contoh 0,50 V≈102 hitungan, 1,00 V≈205; selisih 103. Ulangi tiap keadaan lima kali dan catat minimum–maksimum untuk menilai pemisahan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, atau desain PCB/EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 12E dan menjadi dasar pemeriksaan antarmuka sebelum Bab 13. Kaitkan pemetaan dengan batas arus UNO dan dokumentasi shield spesifik.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua shield memakai pin sama; mengidentifikasi tombol hanya dari namanya; memakai 5 V nominal sebagai Vref terukur; atau mengabaikan variasi ADC dan beban lampu latar.</p>
</details>
</details>


<details>
<summary><h2>Bab 13: Perancangan Shield Kustom pada Perfboard dan Veroboard</h2></summary>

<p><strong>Catatan:</strong> Membimbing proses pembuatan shield purwarupa semi-permanen menggunakan perfboard lubang-titik atau stripboard dengan header offset non-standar.</p>

<details>
<summary><h3>A. Tantangan jarak pin non-kelipatan 0,1 inci antara D7 dan D8 pada Arduino</h3></summary>
<p><strong>Brief:</strong> Ukur ketidakcocokan jarak D7–D8 Arduino UNO R3 dengan kisi perfboard/stripboard dan pilih sambungan yang tidak memaksa header atau papan.</p>
<h4>Tujuan</h4><p>Bandingkan jarak pusat pin dengan pitch 2,54 mm, hitung selisih, lalu tentukan sambungan aman.</p>
<h4>Poin bahasan</h4><ul><li>Kisi 0,1 inci = 2,54 mm; D7–D8 UNO R3 sekitar 4,06 mm; selisih 1,52 mm.</li><li>Pasangan 4,06 mm tidak masuk lurus pada kisi 2,54 mm. Verifikasi papan melalui pengukuran atau gambar mekanis resmi, bukan skala layar.</li><li>Gunakan dua kawat pendek terpisah atau adaptor: kontak header Arduino ke jalur kisi perfboard.</li><li>Catat orientasi, nomor pin, jarak pusat, dan jalur; uji kontinuitas sebelum memasang shield.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); pitch perfboard 0,1 inci, verifikasi terhadap komponen nyata.</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>Pitch</em> ialah jarak pusat-ke-pusat kontak berurutan. p = 2,54 mm (kisi); d = jarak pusat D7–D8, sekitar 4,06 mm pada UNO R3. Periksa nilai aktual pada papan atau gambar mekanis terkait. Δ = d − p.</p>
<h4>Rumus &amp; prosedur</h4><p>Δ = 4,06 − 2,54 = 1,52 mm. Tandai D7/D8 dan ukur pusat pin; jangan menekuk header demi kecocokan. Pilih kawat terpisah atau adaptor, petakan kontak ke nomor pin, lalu periksa kontinuitas, hubungan singkat, orientasi, dan jarak bebas.</p>
<h4>Contoh &amp; latihan</h4><p>Kontak adaptor pada kisi berjarak 2,54 mm, sedangkan masukan D7–D8 4,06 mm: tangani selisih 1,52 mm. Sketsakan tampak atas, labeli pin, dan tentukan dua kawat. Ukur papan yang tersedia, hitung Δ, serta catat hasil dan ketidakpastian alat.</p>
<h4>Batas Cakupan</h4><p>Fokus: geometri header dan sambungan shield purwarupa. Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Dasar tata letak shield Subbab 13B dan pemeriksaan mekanis setelah Bab 12. Ukur ulang jarak pada setiap jenis papan.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua pin berjarak 2,54 mm; mengukur tepi, bukan pusat; menerapkan ukuran UNO ke Mega 2560; atau memaksa pin masuk ke lubang tak segaris. Akibatnya header bengkok, lubang rusak, atau D7/D8 tertukar.</p>
</details>
<details>
<summary><h3>B. Pemilihan matriks perfboard FR-4 versus phenolic dan stripboard tembaga</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pilih bahan dan pola tembaga shield semi-permanen; verifikasi kecocokan header Arduino serta beban sebelum dirakit.</p>
<h4>Poin bahasan</h4><ul><li>Perfboard FR-4 (serat kaca) dan phenolic (laminat kertas-resin) memiliki pad terisolasi; koneksi memerlukan jumper. Pilih menurut kekakuan, kondisi penggunaan, ketersediaan, biaya, dan mutu produk aktual.</li><li>Stripboard menghubungkan lubang sepanjang jalur tembaga. Tandai pemutusan dan uji kontinuitas agar celah terlewat tidak menyatukan net.</li><li>Ukur jarak antarpusat pin dan offset header pada papan sasaran; cocokkan dengan kisi. UNO R3 berukuran 68,6 × 53,4 mm, tetapi ukuran luar tidak menentukan posisi header.</li><li>Arus rekomendasi per pin UNO 20 mA; 40 mA batas absolut, bukan arus kerja. Clock ADC ATmega328P: 50–200 kHz; prescaler 128 pada 16 MHz menghasilkan 125 kHz.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation (skema, ERC/DRC).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perfboard: matriks lubang berpad terpisah; stripboard: lubang dengan jalur tembaga kontinu. Net ialah titik yang tersambung elektrik. FR-4/phenolic menyatakan bahan, bukan pola koneksi. Header offset non-standar menyimpang dari kisi asumsi; ukur antarpusat pin.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah lubang: N = pembulatan ke atas (L/k) + 1; L jarak antarpusat terjauh, k kisi. Untuk L = 25,4 mm dan k = 2,54 mm, N = 11. Ukur header, gambar skala 1:1, tandai potongan strip, lalu uji kontinuitas dan isolasi sebelum pemasangan.</p>
<h4>Contoh &amp; latihan</h4><p>Shield UNO: satu sensor analog, dua keluaran digital. Pilih perfboard untuk koneksi terpisah; stripboard bila jalur mengikuti kisi dan potongan mudah diperiksa. Catat titik header, lubang, dan net. Latihan: rentang 50,8 mm pada kisi 2,54 mm memerlukan 21 lubang.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemilihan matriks, tata letak, dan konektivitas shield; tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 13A (kebutuhan mekanis dan elektris), menyiapkan Bab 13C (tata letak dan verifikasi). KiCad memakai .kicad_sch dan ERC untuk skema; .kicad_pcb dan DRC untuk PCB.</p>
<h4>Kesalahan umum</h4><p>Menganggap lubang stripboard terisolasi, lupa memutus jalur, mengukur tepi papan alih-alih antarpusat header, atau memakai 40 mA sebagai arus kerja. Periksa dimensi, ketebalan, dan mutu produk; jangan memilih dari nama laminat saja.</p>
</details>
<details>
<summary><h3>C. Tata letak komponen blok daya, konektor eksternal, dan titik uji (test point)</h3></summary>
<p><strong>Brief:</strong> Tata letak blok daya dan antarmuka shield semi-permanen pada perfboard/stripboard: kompatibilitas header, jalur arus, akses konektor, dan pengukuran.</p>
<h4>Tujuan</h4><p>Rancang tata letak yang dapat diperiksa sebelum perakitan: lokasi masukan daya, rel, konektor eksternal, dan titik uji; verifikasi ukuran header terlebih dahulu.</p>
<h4>Poin bahasan</h4><ul>
<li>Kelompokkan masukan daya, proteksi yang digunakan, distribusi rel, dan beban; sambungkan rel dekat sumber agar jalur daya tidak melewati area sinyal.</li>
<li>Tempatkan konektor di tepi yang mudah dijangkau; labeli fungsi dan polaritas. Cocokkan jarak serta susunan header offset dengan Arduino fisik sebelum memotong bahan.</li>
<li>Sediakan TP berlabel pada GND, rel masukan/keluaran, dan sinyal yang diperiksa. Pastikan probe tidak menjembatani pad berdekatan.</li>
<li>Pada UNO R3, pin 3V3 adalah keluaran maksimum 50 mA; arus rekomendasi per I/O 20 mA.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet; praktik umum breadboard solderless.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TP = titik uji; GND = referensi bersama; VIN = masukan tegangan papan. Label rel konsisten: +5V, +3V3, VIN, GND. Perfboard memiliki pad terpisah; stripboard menghubungkan pad sepanjang strip sampai sambungan diputus.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan arus pada rel yang sama: I<sub>total</sub> = ΣI<sub>beban</sub>. Tiga beban 12 mA pada 3V3: 3 × 12 = 36 mA, di bawah batas UNO 50 mA dengan selisih 14 mA. Sketsa tampak atas; tandai orientasi papan, header, rel, konektor, TP. Telusuri kontinuitas strip, lalu periksa polaritas dan hubungan singkat dengan multimeter sebelum memasang shield.</p>
<h4>Contoh &amp; latihan</h4><p>Rancang shield UNO dengan masukan sensor 3,3 V, keluaran +5V, GND, dan dua sinyal; tandai TP kedua rel dan GND. Sensor 18 mA + modul 21 mA pada 3V3 = 39 mA, sisa kapasitas 11 mA. Atur konektor agar kabel tidak menutupi TP.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++; soldering, flux, dan ESD; teori komponen pasif; desain regulator switching/linier; desain PCB atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan pemilihan pola strip dan perencanaan sambungan Bab 13B; menyiapkan pemeriksaan serta perakitan Bab 13D.</p>
<h4>Kesalahan umum</h4><p>Menganggap pola stripboard seragam; menyalin posisi header tanpa mengukur; menukar polaritas; menyatukan VIN dengan +5V tanpa rancangan jelas; menempatkan TP di bawah konektor hingga tak terjangkau.</p>
</details>
<details>
<summary><h3>D. Teknik jumper kawat enamel/Kynar dan pemotongan jalur tembaga stripboard</h3></summary>
<p><strong>Brief:</strong> Petakan, potong, dan jumper shield pada perfboard/stripboard; dokumentasikan sebelum memasang header offset.</p>
<h4>Tujuan</h4><p>Terjemahkan skema ke peta lubang, putus strip pada titik terpilih, pasang jumper berisolasi, lalu verifikasi visual dan kontinuitas sebelum shield dipasang ke Arduino.</p>
<h4>Poin bahasan</h4><ul><li>Pilih Kynar berisolasi atau kawat enamel sesuai jarak/ruang. Ukur pusat lubang ke pusat lubang; sisakan 2–3 mm tiap ujung untuk membentuk kaki.</li><li>Tandai titik potong pada peta stripboard; putus tembaga dengan mata bor pemotong jalur, lalu pastikan cincin terputus penuh dan serpihan konduktif dibersihkan.</li><li>Multimeter: dua titik pada strip sama harus terhubung; kedua sisi pemutus harus terbuka. Setelah jumper, uji node tujuan dan tetangga untuk mendeteksi hubungan silang.</li><li>Sumber: Arduino UNO R3 dan Mega 2560 Rev3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation; spesifikasi umum solderless breadboard yang disediakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Stripboard menghubungkan lubang melalui jalur tembaga memanjang; perfboard tidak otomatis menghubungkan lubang. Pada peta: “X” = putus jalur, “J1” = jumper pertama, “GND” = ground. Kynar berisolasi; ujung kawat enamel harus dibersihkan dari lapisan isolasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemutus minimum untuk memisahkan dua bagian strip: 1, pada batas di antaranya. Orientasikan peta seperti papan, tandai rel daya/GND, dan hitung lubang dari tepi tetap. Potong, bersihkan, uji kontinuitas sebelum memasang komponen. Contoh: strip menghubungkan D5 ke LED dan resistor seri; untuk memisahkan node sebelah, potong sekali di antara sambungan. UNO R3 merekomendasikan 20 mA per I/O; 40 mA ialah batas absolut, bukan target.</p>
<h4>Contoh &amp; latihan</h4><p>Petakan shield UNO dengan header D5, GND, dan LED beresistor seri. Tandai dua titik pemutus yang mencegah D5 tersambung ke strip tetangga; gambar jumper berisolasi dari D5 ke LED. Catat pasangan terbuka/terhubung sebelum dan sesudah pemasangan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Mengikuti 13C (penataan shield), mendahului 13E (verifikasi rakitan). Cocokkan peta dengan skema KiCad (.kicad_sch) dan periksa konsistensinya sebelum tata letak.</p>
<h4>Kesalahan umum</h4><p>Pemutus tidak menembus cincin tembaga; serpihan menjembatani jalur; enamel belum terkupas; jumper terjepit di bawah header; peta dibaca dari sisi komponen, bukan sisi tembaga. Jangan hanya inspeksi visual: uji tiap pemutus dan koneksi ke node tetangga.</p>
</details>
<details>
<summary><h3>E. Verifikasi kontinuitas dan uji isolasi antar-jalur sebelum dicolok ke Arduino</h3></summary>
<p><strong>Brief:</strong> Pemeriksaan listrik dan mekanis shield pasif pada perfboard/veroboard sebelum dipasang ke Arduino.</p>
<h4>Tujuan</h4><p>Pastikan tiap jalur mencapai titik rencana, net berbeda tidak tersambung, dan orientasi serta jarak header cocok dengan pin Arduino sasaran; semua pemeriksaan dilakukan tanpa daya.</p>
<h4>Poin bahasan</h4><ul><li>Buat tabel net-ke-titik: nama net, pad awal/tujuan, pin header; cocokkan orientasi dan jarak header.</li><li>Ukur tiap net dengan multimeter mode resistansi atau buzzer. Kompensasi resistansi probe; jalur utuh mendekati 0 Ω dan ≤1 Ω setelah kompensasi.</li><li>Uji net terpisah, terutama 5 V–GND dan pin sinyal bersebelahan. Tanpa komponen penghubung, target isolasi &gt;1 MΩ; telusuri bacaan rendah.</li><li>Sumber: Arduino UNO R3 Official Datasheet dan Mega 2560 Rev3 Official Datasheet untuk identifikasi papan; praktik pengukuran multimeter untuk kontinuitas dan isolasi. Ambang isolasi bukan spesifikasi datasheet Arduino.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Net: kelompok pad yang harus terhubung. R<sub>ukur</sub>: resistansi terbaca; R<sub>jalur</sub> = R<sub>ukur</sub> − R<sub>probe</sub>. Terbuka: sambungan rencana tidak ada. Pada veroboard, strip tembaga membentuk net sampai diputus fisik.</p>
<h4>Rumus &amp; prosedur</h4><p>Lepas shield dari Arduino dan sumber daya; singkirkan beban eksternal. Satukan probe untuk mengukur R<sub>probe</sub>, misalnya 0,3 Ω. Ukur header ke pad tujuan: bacaan 0,7 Ω memberi R<sub>jalur</sub> = 0,7 − 0,3 = 0,4 Ω. Ukur pasangan net terpisah; balik polaritas probe bila komponen memengaruhi bacaan. Catat hasil, lokasi, dan tindak lanjut. Jangan ukur resistansi pada rangkaian bertegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Net 5 V menghubungkan header ke dua pad distribusi: ukur ketiga titik berpasangan. Bacaan 12 Ω menuntut penelusuran strip yang belum putus atau lintasan melalui komponen. Latihan: tabelkan empat net dan semua pasangan berbeda untuk uji isolasi.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB atau EMI lanjut. Pemeriksaan bukan pengganti rating arus maupun prosedur keselamatan sumber daya.</p>
<h4>Keterkaitan</h4><p>Ikuti peta jalur dan orientasi header Bab 13D. Hasil lulus menjadi prasyarat pemeriksaan pemasangan dan penggunaan shield di Bab 14.</p>
<h4>Kesalahan umum</h4><p>Jangan ukur saat shield terpasang atau berdaya; buzzer tidak membuktikan resistansi rendah. Jangan lewatkan pasangan 5 V–GND atau jalur paralel melalui komponen. Bacaan rendah yang belum dijelaskan berarti shield belum siap dicolokkan.</p>
</details>
</details>


<details>
<summary><h2>Bab 14: Manajemen Anggaran Daya dan Proteksi Sistem Prototipe</h2></summary>

<p><strong>Catatan:</strong> Menguraikan metodologi penyusunan power budget total untuk Arduino beserta tumpukan shield dan periferal eksternal.</p>

<details>
<summary><h3>A. Inventarisasi arus siaga dan arus puncak seluruh modul aktif</h3></summary>
<p><strong>Brief:</strong> Inventaris arus dari datasheet dan pengukuran untuk membandingkan kebutuhan Arduino, shield, periferal dengan kapasitas sumber dan jalur daya.</p>
<h4>Tujuan</h4><p>Daftar arus siaga dan puncak serentak tiap modul; tetapkan kondisi ukur dan tandai beban yang melampaui batas jalur.</p>
<h4>Poin bahasan</h4><ul>
<li>Catat tegangan, arus siaga/puncak, durasi, pemicu, serta asal angka: datasheet, ukur, atau asumsi.</li>
<li>Pisahkan rel USB 5 V, VIN/jack, pin 5 V, dan keluaran 3,3 V. UNO R3: batas pin 3V3 50 mA; polyfuse USB 500 mA bukan jatah periferal.</li>
<li>Contoh asumsi ukur: UNO 5 V 45/70 mA, sensor 8/15 mA, radio 12/80 mA (siaga/puncak). Total 65 mA siaga, 165 mA puncak serentak; bukan spesifikasi produk.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Arduino Mega 2560 Rev3 Official Datasheet, SKU A000067; Microchip ATmega328P Datasheet dan AVR042; spesifikasi umum breadboard solderless.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>I<sub>siaga,i</sub>: arus menetap modul ke-i pada kondisi tercatat; I<sub>puncak,i</sub>: arus tertinggi pada kondisi kerja tercatat. I<sub>total</sub> dijumlahkan per rel, bukan antarrel tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Per rel: I<sub>siaga,total</sub>=ΣI<sub>siaga,i</sub>; I<sub>puncak,total</sub>=ΣI<sub>puncak,i</sub> hanya bila puncak serentak. Catat titik ukur, tegangan, instrumen, durasi; ukur ulang saat semua beban aktif. Bandingkan rating sumber dan jalur, bukan hanya pin MCU. Batas absolut total VCC/GND ATmega328P 200 mA bukan sasaran operasi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk puncak 165 mA, gunakan sumber 5 V berkapasitas terukur minimal 200 mA, sebelum margin dan arus bagian lain. Ukur tiga modul saat siaga dan dipicu; hitung puncak serentak serta verifikasi asumsi simultan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering/flux/ESD, teori komponen pasif, regulator switching/linier, atau desain PCB/EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Meneruskan Bab 13 dan memasok data bagi Bab 14B: penilaian kapasitas sumber serta proteksi sistem prototipe.</p>
<h4>Kesalahan umum</h4><p>Menjadikan 200 mA batas absolut sebagai target; menjumlah puncak tak serentak tanpa asumsi; menyamakan rating polyfuse dengan kapasitas normal; mengabaikan arus papan Arduino atau jalur rel.</p>
</details>
<details>
<summary><h3>B. Perhitungan panas linier regulator on-board: P_d = (V_in − 5 V) × I_total</h3></summary>
<p><strong>Brief:</strong> Estimasi daya panas regulator linier 5 V untuk menilai jalur daya prototipe; bukan pengganti pemeriksaan batas termal komponen.</p>
<h4>Tujuan</h4><p>Hitung disipasi dari tegangan masukan dan arus beban, nilai dampak penumpukan shield, lalu verifikasi sebelum operasi kontinu.</p>
<h4>Poin bahasan</h4><ul>
<li>Rumus berlaku bila beban 5 V disuplai regulator linier onboard, bukan daya USB langsung ke rel 5 V.</li>
<li>Ukur/jumlahkan arus Arduino, shield, dan periferal dari keluaran regulator; kecualikan beban bercatu terpisah.</li>
<li>VIN 9 V, I_total 0,12 A: P_d = (9−5)×0,12 = 0,48 W.</li>
<li>UNO R3 merekomendasikan VIN 7–12 V dan mencantumkan regulator SPX1117M3-L-5; rentang VIN bukan jaminan termal untuk setiap beban.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Microchip ATmega328P Datasheet; praktik dan spesifikasi umum solderless breadboard.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>P_d: estimasi daya panas (W); V_in: tegangan masukan regulator (V); 5 V: keluaran nominal; I_total: arus beban rel 5 V (A). Model menganggap keluaran tepat 5 V dan mengabaikan arus diam serta rugi lain.</p>
<h4>Rumus &amp; prosedur</h4><p>P_d = (V_in − 5 V) × I_total. Catat V_in saat operasi dan arus beban maksimum, samakan satuan, lalu hitung. VIN 7,5 V dan 80 mA: (7,5−5)×0,080 = 0,20 W. Verifikasi suhu, spesifikasi termal, dan kondisi papan; hasil bukan batas aman universal.</p>
<h4>Contoh &amp; latihan</h4><p>VIN 9 V, Arduino dan shield menarik 150 mA: (9−5)×0,150 = 0,60 W. Latihan: pada VIN sama, arus 75 mA; hitung P_d dan tentukan apakah turun setengah.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), teori regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Gunakan inventaris arus Bab 14A sebagai I_total. Disipasi menjadi masukan Bab 14C untuk keputusan distribusi daya dan proteksi sistem.</p>
<h4>Kesalahan umum</h4><p>Abai arus shield; mencampur mA dan A; memakai tegangan USB sebagai V_in regulator; menganggap 0,60 W aman hanya karena VIN dalam rentang rekomendasi. Arus pin I/O bukan anggaran arus regulator.</p>
</details>
<details>
<summary><h3>C. Desain rel eksternal 5 V/12 V dengan common ground ke Arduino</h3></summary>
<p><strong>Brief:</strong> Rancang rel daya terpisah 5 V/12 V, common ground ke Arduino, dan verifikasi arus serta jalur sebelum perakitan.</p>
<h4>Tujuan</h4><p>Gambar rel 5 V dan 12 V yang terpisah, hitung arus tiap rel, dan tentukan sambungan ground sebagai acuan bersama sinyal Arduino dan periferal.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan catu eksternal 5 V dan 12 V; jangan satukan keluaran positifnya.</li><li>Satukan negatif kedua catu, ground Arduino, dan ground penggerak dalam common ground. Arus beban besar kembali langsung ke catu, bukan lewat pin I/O atau jalur balik Arduino.</li><li>Pin I/O hanya untuk kendali. UNO R3 berlogika 5 V; rekomendasi arus per I/O 20 mA, batas absolut 40 mA—bukan suplai beban.</li><li>Catat arus kerja dan awal tiap beban; pastikan kapasitas catu, kabel, konektor, dan penggerak mencukupi.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet; praktik umum solderless breadboard.</li></ul>
<h4>Definisi &amp; notasi</h4><p>V5/V12: tegangan positif rel eksternal; GND: referensi bersama; I5/I12: jumlah arus beban tiap rel. Common ground menyatukan referensi, bukan tegangan positif atau isolasi galvanik.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung I5 = ΣI5,k dan I12 = ΣI12,k. Contoh: 5 V, 120 mA + 80 mA: I5 = 200 mA; 12 V, 300 mA: I12 = 300 mA. Dengan cadangan desain 25%, pilih kapasitas ≥250 mA pada 5 V dan ≥375 mA pada 12 V. Pisahkan jalur positif dan ground; satukan ground di titik distribusi. Sebelum memasang Arduino, cek polaritas dan tegangan dengan multimeter. Jangan masukkan 12 V ke pin 5 V atau I/O.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor 5 V 35 mA, modul 5 V 150 mA, beban 12 V 450 mA. Dengan cadangan 25%: I5 = 185 mA → 231,25 mA; I12 = 562,5 mA. Tandai common ground dan jalur arus beban yang tidak melewati Arduino.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 14B (anggaran daya) dan mendahului Bab 14D (proteksi sistem prototipe); hasil hitung rel menjadi masukan pemilihan proteksi.</p>
<h4>Kesalahan umum</h4><p>Menyatukan positif 5 V dan 12 V; mengira common ground membuat semua tegangan aman bagi I/O; mengabaikan arus awal; atau melewatkan arus besar melalui ground Arduino.</p>
</details>
<details>
<summary><h3>D. Proteksi arus lebih (polyfuse/PTC), proteksi polaritas terbalik (MOSFET/Schottky)</h3></summary>
<p><strong>Brief:</strong> Pilih proteksi dari arus total, sumber, dan batas komponen; bedakan proteksi USB bawaan dari jalur catu prototipe.</p>
<h4>Tujuan</h4><p>Tetapkan arus normal/gangguan, pilih PTC dan proteksi polaritas, hitung rugi tegangan untuk Arduino, shield, dan periferal.</p>
<h4>Poin bahasan</h4><ul><li>Jumlahkan arus maksimum beban pada tegangan sama; bedakan arus normal, lonjakan, dan gangguan.</li><li>Polyfuse USB UNO R3 500 mA melindungi jalur USB, bukan seluruh sistem atau catu eksternal. PTC tambahan: I<sub>hold</sub> di atas arus kerja; cek kurva trip, suhu, dan waktu pada datasheet.</li><li>Schottky seri sederhana, tetapi menurunkan tegangan. MOSFET proteksi polaritas dapat mengurangi rugi; cek tegangan gate dan disipasi.</li><li>Batas absolut UNO I/O 40 mA bukan arus operasi; rekomendasi datasheet 20 mA/I/O. Pin 3V3: maksimum 50 mA.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet; datasheet PTC, Schottky, dan MOSFET terpilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I<sub>load</sub>: total arus beban; I<sub>hold</sub>: arus PTC tanpa trip pada kondisi tertentu; V<sub>F</sub>: jatuh maju dioda; R<sub>DS(on)</sub>: resistansi MOSFET aktif. Rating PTC dipengaruhi suhu dan pemasangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung I<sub>load</sub> = ΣI<sub>beban</sub>; pilih I<sub>hold</sub> di atas arus normal plus margin, tanpa melampaui batas sumber/kabel. Cek kurva trip untuk arus gangguan sasaran. P<sub>dioda</sub> ≈ I × V<sub>F</sub>; P<sub>MOSFET</sub> ≈ I² × R<sub>DS(on)</sub>. Pastikan tegangan pascaproteksi memenuhi beban.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 420 mA, 5 V, Schottky V<sub>F</sub> = 0,35 V: jatuh 0,35 V, rugi 0,147 W. MOSFET R<sub>DS(on)</sub> = 0,03 Ω: jatuh 0,0126 V, rugi ≈0,0053 W. Contoh; gunakan datasheet aktual. Latihan: hitung jatuh tegangan pada 300 mA.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Gunakan power budget Bab 14C untuk memilih proteksi; bawa arus dan tegangan pascaproteksi ke Bab 14E.</p>
<h4>Kesalahan umum</h4><p>Menyamakan I<sub>hold</sub> dan arus trip; mengabaikan jatuh tegangan Schottky; memilih MOSFET dari arus nominal tanpa mengecek R<sub>DS(on)</sub> pada tegangan gate aktual; menganggap polyfuse USB melindungi semua catu dan pin I/O.</p>
</details>
<details>
<summary><h3>E. Evaluasi ketahanan baterai Li-Ion/LiPo/NiMH untuk prototipe portabel</h3></summary>
<p><strong>Brief:</strong> Estimasi runtime tumpukan Arduino, shield, dan periferal dari beban aktual; wajib divalidasi pada perangkat.</p>
<h4>Tujuan</h4><p>Menyusun anggaran energi, mencocokkan rentang tegangan baterai dengan masukan sistem, dan merencanakan uji hingga batas pemakaian produsen.</p>
<h4>Poin bahasan</h4><ul><li>Catat arus dan durasi tiap keadaan: aktif, siaga, periferal menyala; hitung rata-rata berbobot waktu, bukan arus puncak.</li><li>Bandingkan energi Wh dan tegangan kerja baterai dengan kebutuhan sistem; tegangan nominal Li-Ion/LiPo atau NiMH tidak tetap selama pengosongan.</li><li>Perhitungkan kapasitas pakai, efisiensi, batas pemutusan, suhu, usia, dan lonjakan arus; semua mengurangi runtime nyata.</li><li>Sumber: Arduino UNO R3 Official Datasheet (SKU A000066); Arduino Mega 2560 Rev3 Official Datasheet (SKU A000067); Microchip ATmega328P Datasheet; KiCad 9.0 Official Documentation (konteks skema). Kapasitas dan kurva sel: lembar data baterai terpilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>C<sub>Ah</sub>: kapasitas Ah; V<sub>nom</sub>: tegangan nominal; E<sub>nom</sub> = V<sub>nom</sub> × C<sub>Ah</sub> (Wh); I<sub>avg</sub>: arus rata-rata; η: efisiensi jalur daya; f<sub>guna</sub>: fraksi kapasitas terpakai. Kapasitas label belum tentu tersedia pada beban dan kondisi uji.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur arus pada masukan dengan seluruh shield dan periferal. I<sub>avg</sub> = Σ(I<sub>i</sub> × t<sub>i</sub>)/Σt<sub>i</sub>. Runtime (jam) = (V<sub>nom</sub> × C<sub>Ah</sub> × f<sub>guna</sub> × η)/(V<sub>beban</sub> × I<sub>avg</sub>). Samakan satuan; ukur beberapa siklus, pantau tegangan, dan hentikan sesuai batas sel. Rumus energi ini pendekatan, bukan model kurva tegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Li-Ion 3,7 V, 2,2 Ah: E<sub>nom</sub> = 8,14 Wh. Dengan f<sub>guna</sub> = 0,80 dan η = 0,85, energi keluaran ≈ 5,54 Wh. Beban 5 V, 0,18 A = 0,90 W; runtime ≈ 6,15 jam. Fraksi dan efisiensi adalah asumsi, bukan spesifikasi sel. Latihan: ukur I<sub>avg</sub> prototipe; hitung ulang memakai kapasitas dan batas pemutusan dari lembar data.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Setelah Bab 14D, terapkan power budget pada sumber portabel; hubungkan dengan pemilihan catu daya dan kebutuhan beban sebelum Bab 15.</p>
<h4>Kesalahan umum</h4><p>Membagi mAh langsung dengan arus tanpa menyamakan tegangan; menganggap tegangan nominal konstan; memakai arus sesaat sebagai rata-rata; mengabaikan shield, efisiensi, dan batas pemutusan.</p>
</details>
</details>


<details>
<summary><h2>Bab 15: Kompatibilitas Bus Komunikasi dan Resolusi Konflik Periferal</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan aspek perangkat keras bus I2C, SPI, dan UART ketika beberapa shield dan modul breadboard berbagi jalur yang sama.</p>

<details>
<summary><h3>A. Perhitungan resistor pull-up paralel pada bus I2C multi-perangkat</h3></summary>
<p><strong>Brief:</strong> Hitung resistansi ekuivalen pull-up pada SDA/SCL bersama dan verifikasi tegangan, arus sink, serta kapasitansi bus.</p>
<h4>Tujuan</h4><p>Inventarisasi pull-up tiap modul, hitung nilai paralel per jalur, lalu tentukan apakah hasil layak diuji atau perlu perubahan perangkat keras.</p>
<h4>Poin bahasan</h4><ul><li>Pull-up pada SDA/SCL bersama bekerja paralel, bukan dijumlahkan.</li><li>4,7 kΩ, 10 kΩ, dan 4,7 kΩ menghasilkan R<sub>eq</sub> ≈ 1,90 kΩ. Pada 5 V, arus pendekatan saat rendah: 5/1.900 ≈ 2,63 mA; tegangan rendah aktual pin diabaikan.</li><li>Periksa tegangan pull-up, batas arus sink, kapasitansi bus, dan spesifikasi modul; resistor terlalu kecil menaikkan arus saat rendah.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet; kapasitansi parasitik antar-strip breadboard solderless berorde beberapa pF.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R<sub>i</sub>: tiap resistor yang terhubung ke SDA atau SCL; R<sub>eq</sub>: resistansi paralel total satu jalur; V<sub>PU</sub>: tegangan pull-up. Hitung SDA dan SCL terpisah bila susunannya berbeda. Pull-up internal ATmega328P bernilai 20–50 kΩ; perhitungkan status penggunaannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan 1/R<sub>eq</sub> = Σ(1/R<sub>i</sub>). Inventarisasi resistor papan utama dan modul, pastikan menuju tegangan sesuai, lalu hitung tiap jalur. Estimasi arus rendah: I ≈ V<sub>PU</sub>/R<sub>eq</sub>; 5 V/1,90 kΩ ≈ 2,63 mA per jalur yang ditahan rendah. Bandingkan dengan spesifikasi pin; ukur tegangan idle dan, bila alat memadai, bentuk naik sinyal.</p>
<h4>Contoh &amp; latihan</h4><p>Modul A dan B masing-masing memiliki pull-up SDA 4,7 kΩ; C tidak memilikinya. R<sub>eq</sub> = 4,7/2 = 2,35 kΩ; pada 5 V, arus pendekatan saat SDA rendah = 5/2.350 ≈ 2,13 mA. Latihan: tambahkan 10 kΩ pada C, hitung ulang R<sub>eq</sub> dan arus, lalu tentukan spesifikasi yang perlu diperiksa.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 14 dan sebelum Subbab 15B. Inventarisasi pull-up menjadi masukan pemeriksaan kompatibilitas bus I2C dengan modul dan shield.</p>
<h4>Kesalahan umum</h4><p>Jangan menjumlahkan resistor, menghitung hanya pull-up Arduino, atau menganggap semua modul memakai tegangan sama. R<sub>eq</sub> saja tidak membuktikan kompatibilitas: verifikasi kemampuan sink dan kapasitansi bus.</p>
</details>
<details>
<summary><h3>B. Penanganan konflik alamat I2C tetap melalui multiplexer TCA9548A</h3></summary>
<p><strong>Brief:</strong> Pisahkan perangkat I2C beralamat sama pada kanal TCA9548A agar tidak merespons bersamaan.</p>
<h4>Tujuan</h4><p>Rutekan perangkat beralamat tetap ke kanal berbeda; pilih kanal sebelum transaksi pada bus utama.</p>
<h4>Poin bahasan</h4><ul><li>TCA9548A memiliki 8 kanal I2C, dipilih melalui register kontrol. Tempatkan alamat duplikat pada kanal berbeda dan aktifkan satu kanalnya saja.</li><li>Alamat 7-bit multiplexer 0x70–0x77 ditentukan pin A0–A2; ketiganya rendah menghasilkan 0x70. Pin ini bukan untuk mengubah alamat perangkat hilir.</li><li>Register memakai bitmask: bit ke-n memilih kanal n; beberapa bit aktif menghubungkan beberapa kanal sekaligus.</li><li>Periksa tegangan logika, pull-up SDA/SCL, dan arus catu. UNO R3 memakai logika 5 V; pin 3V3 dibatasi 50 mA.</li><li>Sumber: TI, lembar data TCA9548A; Arduino, UNO R3 Official Datasheet (SKU A000066).</li></ul>
<h4>Definisi &amp; notasi</h4><p>SDA = data; SCL = clock. Alamat perangkat I2C dinyatakan 7-bit. Indeks kanal 0–7; 0x01 memilih kanal 0, 0x80 memilih kanal 7.</p>
<h4>Rumus &amp; prosedur</h4><p>Mask kanal tunggal = 1 &lt;&lt; n. Kanal 2: 1 &lt;&lt; 2 = 4 = 0x04. Sambungkan SDA/SCL pengendali ke sisi hulu dan perangkat beralamat sama ke kanal berbeda. Tulis 0x04 ke register, akses perangkat kanal 2, lalu tulis 0x00 untuk memutus semua kanal. Untuk kanal 3, gunakan 0x08. Pastikan kanal yang memuat alamat duplikat tidak aktif bersamaan.</p>
<h4>Contoh &amp; latihan</h4><p>Dua sensor beralamat tetap 0x3C pada kanal 2 dan 3: pilih 0x04 untuk sensor pertama, 0x08 untuk kedua. Latihan: mask kanal 5 dan nilai semua kanal nonaktif? Jawaban: 0x20 dan 0x00.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded atau register C++, soldering/flux/ESD, teori komponen pasif, regulator switching/linier, maupun desain PCB/EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Setelah Bab 15A dan sebelum Bab 15C; menghubungkan diagnosis konflik bus I2C dengan pemilihan kanal perangkat keras.</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan kanal 2 dan 3 bersamaan saat keduanya memuat perangkat 0x3C membuat keduanya menerima transaksi. TCA9548A memisahkan jalur hilir, bukan mengubah alamat sensor.</p>
</details>
<details>
<summary><h3>C. Topologi chip select (CS/SS) aktif-rendah pada bus SPI multi-slave</h3></summary>
<p><strong>Brief:</strong> Rancang dan periksa pemilihan periferal SPI multi-slave berbagi jalur pada breadboard.</p>
<h4>Tujuan</h4><p>Gambar topologi, hitung jalur CS, dan kenali konflik keluaran MISO.</p>
<h4>Poin bahasan</h4><ul><li>Semua slave berbagi SCK dan MOSI; MISO hanya boleh tersambung ke jalur bersama bila slave tak terpilih melepasnya (impedansi tinggi).</li><li>Satu CS terpisah per slave: aktif-rendah, level 0 memilih dan 1 melepas. Jaga semua CS=1 saat bus diam dan reset.</li><li>N slave memerlukan N jalur CS independen; 2 slave perlu 2 CS, bukan CS bersama. Verifikasi polaritas, tegangan logika, dan perilaku MISO pada lembar data.</li><li>Breadboard: kawat inti tunggal 22–26 AWG, jalur sesingkat mungkin; kapasitansi antar-strip beberapa pF, frekuensi praktis ≤5 MHz.</li><li>Sumber: lembar data resmi Arduino UNO R3 dan Mega 2560 Rev3; praktik breadboard solderless untuk kawat dan batas frekuensi. Verifikasi CS/MISO pada lembar data periferal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CS/SS memilih slave; garis atas (CS̅) berarti aktif-rendah. SCK=clock, MOSI=data pengendali→slave, MISO=data slave→pengendali. Terpilih: CS̅=0. SCK, MOSI, MISO bersama; CS̅ khusus tiap slave.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalur CS langsung=N untuk N slave; 3 slave→3 CS̅. Matikan daya, telusuri jalur bersama dan CS̅ masing-masing. Sebelum transfer, set semua CS̅=1; set tepat satu ke 0, transfer, lalu kembalikan ke 1. Beberapa slave terpilih dapat menggerakkan MISO bersamaan; jangan asumsikan semua modul melepas MISO.</p>
<h4>Contoh &amp; latihan</h4><p>2 modul berbagi SCK/MOSI/MISO; gunakan CS̅_A dan CS̅_B pada pin berbeda. Pilih A: A=0, B=1; pilih B: A=1, B=0. Latihan: gambar 4 modul SPI yang berbagi 3 jalur bus (SCK, MOSI, MISO) dan memiliki 4 jalur CS̅ independen; tandai seluruh CS̅ pada kondisi idle (=1) dan satu CS̅ aktif (=0) saat transfer.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 15B dan menyiapkan Bab 15D: bedakan data bersama dari pemilihan tiap periferal.</p>
<h4>Kesalahan umum</h4><p>CS̅ bersama memilih beberapa slave; CS̅ mengambang saat power-up dapat memilih slave tanpa sengaja. MISO yang tidak high-impedance dapat konflik meski hanya satu CS̅ dimaksudkan aktif.</p>
</details>
<details>
<summary><h3>D. Cegah tabrakan pin Serial0 (D0/D1) saat unggah USB</h3></summary>
<p><strong>Brief:</strong> Identifikasi konflik listrik Serial0; isolasi periferal sebelum unggah USB.</p>
<h4>Tujuan</h4><p>Kenali perangkat berbagi D0/D1, cegah keluaran saling menggerakkan jalur, dan uji unggah tanpa periferal yang menguasai pin.</p>
<h4>Poin bahasan</h4><ul><li>Pada UNO R3, D0=RX dan D1=TX Serial0; keduanya terhubung ke antarmuka USB-serial berbasis ATmega16U2. Periferal di jalur ini dapat mengganggu unggah.</li><li>Keluaran periferal pada D0 dapat bertentangan dengan data USB-serial; keluaran D1 dapat bertentangan dengan periferal yang juga menggerakkan jalur. Tabrakan berarti dua keluaran menetapkan level logika berbeda pada satu jalur.</li><li>Sebelum unggah: matikan papan, lepaskan jumper/konektor dari D0 dan D1, nyalakan kembali, lalu coba unggah. Pin yang tak dipakai aplikasi tetap dapat konflik saat unggah.</li><li>Pemeriksaan tanpa daya: pastikan tidak ada sambungan langsung keluaran periferal ke D0/D1. Setelah unggah berhasil, sambungkan periferal satu per satu dan uji komunikasi.</li><li>Sumber: Arduino® UNO R3 Official Datasheet (SKU A000066); Arduino® Mega 2560 Rev3 Official Datasheet (SKU A000067), pemetaan Serial0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Serial0 ialah UART perangkat keras pada UNO R3: D0/RX menerima data, D1/TX mengirim data. Arah pin relatif terhadap papan, bukan periferal.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan: (1) catat modul pada D0/D1; (2) matikan daya; (3) lepaskan kedua jalur dari modul berkeluaran aktif; (4) unggah via USB; (5) sambungkan kembali satu per satu. Pada Mega 2560, Serial1 memakai D19/RX1 dan D18/TX1; pindahkan perangkat serial hanya jika rancangan dan perangkat lunak mendukung. Verifikasi fungsi pin pengganti.</p>
<h4>Contoh &amp; latihan</h4><p>UNO R3: modul mengirim ke D0, indikator serial terhubung ke D1, unggah gagal. Matikan papan, lepas kedua sambungan, lalu ulangi unggah USB. Latihan: tabelkan periferal dan pin D0/D1; tentukan sambungan yang dilepas serta urutan penyambungan kembali.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 15C tentang berbagi jalur komunikasi dan menyiapkan Bab 15E tentang konflik periferal lain; fokusnya Serial0 saat unggah USB.</p>
<h4>Kesalahan umum</h4><p>Mengira D0/D1 hanya aktif setelah program berjalan; melepas USB, bukan mengisolasi periferal; atau menyambungkan semua modul sekaligus sehingga sumber gangguan sulit dilacak.</p>
</details>
<details>
<summary><h3>E. Terminasi pendek dan pemisahan clock dari sinyal analog</h3></summary>
<p><strong>Brief:</strong> Kurangi gangguan bus panjang dan kopling clock ke masukan analog pada breadboard/shield.</p>
<h4>Tujuan</h4><p>Pendekkan jalur I2C, SPI, UART; uji terminasi bila perlu; jauhkan tepi clock dari masukan analog.</p>
<h4>Poin bahasan</h4><ul>
<li>Utamakan point-to-point, minimalkan cabang dan hindari rantai bercabang panjang. Breadboard solderless memiliki kapasitansi parasitik antar-strip beberapa pF; frekuensi praktis sekitar 5 MHz, bergantung susunan.</li>
<li>I2C: periksa pull-up modul dan shield sebelum menambah resistor; pull-up paralel menurunkan resistansi ekuivalen. Tak ada nilai resistor atau panjang kabel universal.</li>
<li>SPI: dekatkan SCK ke ground, jauhkan dari A0–A5/kabel analog. Jika ringing terlihat, uji resistor seri dekat sumber; ubah satu nilai per percobaan dan amati ujung penerima.</li>
<li>UART: pendekkan TX/RX dan gunakan ground bersama. Tanpa clock sendiri, UART dapat terganggu kopling clock bus lain atau gangguan kabel.</li>
<li>Sumber: Arduino UNO R3 dan Mega 2560 Rev3 Official Datasheet; ATmega328P Datasheet; spesifikasi/praktik breadboard solderless.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Cabang menyimpang dari jalur utama ke modul. SCK = clock SPI; SDA/SCL = data/clock I2C. R<sub>eq</sub> = resistansi ekuivalen pull-up paralel. Terminasi seri dipasang dekat sumber, bukan antara jalur dan ground.</p>
<h4>Rumus &amp; prosedur</h4><p>Dua pull-up: R<sub>eq</sub> = (R<sub>1</sub>R<sub>2</sub>)/(R<sub>1</sub> + R<sub>2</sub>). Contoh 4,7 kΩ paralel 4,7 kΩ = 2,35 kΩ. Catat susunan, pendekkan cabang, uji komunikasi dan analog. Jika ringing tampak, uji resistor seri; tentukan nilai lewat pengukuran.</p>
<h4>Contoh &amp; latihan</h4><p>Hubungkan sensor I2C dan SPI ke UNO R3 5 V. Tandai pull-up, ukur R<sub>eq</sub> tanpa daya, catat panjang cabang. Bandingkan A0 saat SCK diam/aktif, lalu jauhkan SCK dari kabel A0 dan ulangi. Catat hasil; satu pengukuran tak membuktikan penyebab.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 15D tentang konflik periferal dan menyiapkan Bab 16. Fokus: tata letak prototipe serta pengujian bus bersama, bukan protokol.</p>
<h4>Kesalahan umum</h4><p>Menambah pull-up tanpa pemeriksaan; otomatis memasang terminasi ke ground; membiarkan cabang SCK panjang; menyimpulkan gangguan analog dari satu pembacaan. Batas praktis breadboard bukan jaminan keandalan.</p>
</details>
</details>


<details>
<summary><h2>Bab 16: Kegagalan Umum Prototipe Breadboard-Arduino dan Mitigasinya</h2></summary>

<p><strong>Catatan:</strong> Menganalisis mode kegagalan fisik, kelistrikan, dan mekanis paling sering ditemui saat merakit prototipe Arduino di breadboard.</p>

<details>
<summary><h3>A. Kontak longgar, rel daya terbelah tidak terjumper, dan drop tegangan tersembunyi</h3></summary>
<p><strong>Brief:</strong> Lacak gangguan breadboard dengan memeriksa kontak, kesinambungan rel daya, dan drop tegangan sebelum menyalahkan Arduino atau komponen.</p>
<h4>Tujuan</h4><p>Telusuri daya dari sumber ke beban, uji sambungan tidak stabil, dan perkirakan drop pada kontak. Resistansi kontak adalah kisaran praktik, bukan jaminan tiap breadboard.</p>
<h4>Poin bahasan</h4><ul><li>Periksa kaki/jumper yang tidak masuk penuh, kawat terlalu kecil, dan klip pegas aus; breadboard lazim menerima kawat inti tunggal 22–26 AWG.</li><li>Rel positif atau ground dapat terputus di tengah. Jangan anggap segmennya tersambung: jumper antarsegmen dan uji kontinuitas tanpa daya.</li><li>Ukur tegangan sumber dan langsung pada beban saat aktif; bandingkan untuk melacak drop pada kabel, klip, atau sambungan berantai.</li><li>Perkiraan resistansi kontak: 5–50 mΩ/klip. Pada 100 mA melalui empat kontak 20 mΩ, drop = 8 mV; kontak buruk dapat memberi nilai lebih besar atau berubah-ubah.</li><li>UNO R3: acuan logika 5 V; 20 mA/I/O adalah rekomendasi arus DC, bukan sasaran untuk memasok beban dari pin.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet; praktik dan spesifikasi umum solderless breadboard.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kontak longgar: sambungan mekanis dengan resistansi tak stabil. Rel terbelah: dua segmen konduktor daya tanpa sambungan internal. V<sub>drop</sub>: beda tegangan sumber–beban; I: arus (A); R: resistansi (Ω).</p>
<h4>Rumus &amp; prosedur</h4><p>V<sub>drop</sub> = I × R<sub>jalur</sub>. Matikan daya; uji kontinuitas tiap segmen rel dan jumper. Nyalakan rangkaian, ukur sumber dan beban saat aktif, lalu hitung selisih. Goyangkan jumper perlahan sambil mengamati pembacaan untuk menemukan kontak intermiten. Jangan ukur resistansi pada rangkaian bertegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Sumber 5,00 V, beban 4,82 V pada 60 mA: drop = 0,18 V; R ekuivalen = 0,18/0,06 = 3 Ω. Uji tiap sambungan, periksa rel terbelah, ganti satu jumper, ukur ulang, dan catat lokasi perubahan serta nilai.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux/ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 15 dan sebelum Subbab 16B; hasilnya menjadi dasar diagnosis prototipe lain pada Bab 16.</p>
<h4>Kesalahan umum</h4><p>Jangan anggap rel selalu utuh, menyimpulkan jalur sehat dari pengukuran tanpa beban, atau menyamakan arus absolut komponen dengan nilai operasi anjuran. Pastikan ground bersama saat membandingkan tegangan.</p>
</details>
<details>
<summary><h3>B. Resonansi dan reset tak terduga akibat lonjakan arus motor/relay (brown-out)</h3></summary>
<p><strong>Brief:</strong> Diagnosis reset akibat jatuh tegangan dan dering; ukur, pisahkan arus beban, uji mitigasi.</p>
<h4>Tujuan</h4><p>Bedakan brown-out dari gangguan sesaat, telusuri arus pada breadboard, dan bandingkan sebelum/sesudah mitigasi. Motor atau relay tidak boleh langsung ke pin Arduino.</p>
<h4>Poin bahasan</h4><ul><li>Arus awal motor/relay melalui jalur bersama; resistansi kontak/kabel menurunkan tegangan. Induktansi kabel dan kapasitansi parasitik dapat memicu dering saat arus berubah.</li><li>Petakan catu 5 V, ground, rel breadboard, sambungan Arduino. Kontak breadboard sekitar 5–50 mΩ/klip; dua kontak 50 mΩ pada 0,30 A menghasilkan jatuh tegangan 0,03 V, di luar kabel dan sumber.</li><li>Bandingkan tegangan di papan dan Arduino saat beban mulai/dilepas. Osiloskop menangkap transien; catat minimum, durasi, pemicu. Multimeter saja dapat melewatkannya.</li><li>Uji catu beban terpisah dengan ground bersama, jalur arus beban di luar rel Arduino, kapasitor dekat beban/driver, dan dioda flyback berpolaritas benar pada kumparan DC. Gunakan driver sesuai.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; praktik breadboard solderless (resistansi kontak, kapasitansi parasitik).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Brown-out: VCC turun hingga operasi terganggu atau reset; ambang bergantung konfigurasi MCU. ΔV=I·R; perkiraan kapasitor ΔV≈I·Δt/C. Dering ialah osilasi transien, bukan bukti tunggal brown-out.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh: 0,30 A selama 1 ms pada 1.000 µF memberi ΔV=0,30×0,001/0,001=0,30 V, dengan arus konstan dan resistansi seri diabaikan. Ukur VCC papan dan beban saat penyalaan; ulangi dengan catu terpisah, bandingkan minimum tegangan dan reset. Verifikasi; kapasitor saja belum tentu cukup.</p>
<h4>Contoh &amp; latihan</h4><p>UNO reset saat relay DC aktif: gambar lintasan arus, ukur 5 V saat relay aktif/nonaktif, lalu uji dioda flyback dan catu terpisah. Catat selisih tegangan dan reset berulang; jangan simpulkan dari pengukuran statis tunggal.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux, ESD, teori pasif mendalam, regulator switching/linier, atau desain PCB/EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Setelah Bab 16A, sebelum Bab 16C; kaitkan hasil dengan pemeriksaan sambungan breadboard.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua reset brown-out; melewatkan arus motor ke I/O (maksimum rekomendasi UNO 20 mA/I/O); membalik dioda flyback; atau mengukur jauh dari papan.</p>
</details>
<details>
<summary><h3>C. Kerusakan regulator akibat VIN &gt; 12 V atau beban servo dari pin 5V</h3></summary>
<p><strong>Brief:</strong> Bedakan batas VIN dari kemampuan arus; evaluasi panas regulator dan jatuh tegangan rel 5 V saat servo bekerja.</p>
<h4>Tujuan</h4><p>Kenali risiko termal regulator Arduino UNO R3, gunakan VIN rekomendasi 7–12 V, dan catu servo terpisah tanpa menghubungkan keluaran positif 5 V.</p>
<h4>Poin bahasan</h4><ul>
<li>UNO R3 mencantumkan rentang VIN rekomendasi 7–12 V dan batas 6–20 V; 20 V bukan sasaran operasi kontinu atau jaminan aman pada semua beban.</li>
<li>Estimasi panas regulator linier: P ≈ (VIN − 5 V) × I. Pada VIN 12 V, I 0,10 A: 0,70 W; pada 15 V dan arus sama: 1,00 W. Bukan ambang kerusakan; pembuangan panas memengaruhi suhu.</li>
<li>Arus servo berubah saat mulai, tertahan, atau berbalik arah; puncaknya dapat menurunkan rel 5 V, memicu reset/gangguan. Batas 20 mA per I/O bukan kapasitas arus pin 5V.</li>
<li>Catu servo dari suplai 5 V sesuai spesifikasi; satukan ground dengan Arduino, jangan satukan keluaran positif. Ukur VIN dan rel 5 V selama gerak servo; catat tegangan minimum dan kondisi uji.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066 (rentang VIN, regulator SPX1117M3-L-5, spesifikasi I/O); praktik pengukuran prototipe berbeban.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>VIN: masukan catu papan; 5V: rel logika; I: arus beban (A); P: estimasi panas regulator. Servo ialah beban elektromekanis dengan arus berubah menurut gerak dan beban mekanis.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P = (VIN − 5) × I (V, A). Catat VIN, arus, dan tegangan rel 5 V tanpa beban serta saat servo bergerak. Hentikan uji jika tegangan atau suhu tidak aman; rumus bukan batas termal komponen.</p>
<h4>Contoh &amp; latihan</h4><p>VIN 12 V, I 0,15 A: P ≈ (12 − 5) × 0,15 = 1,05 W. Jelaskan mengapa hasil menuntut evaluasi panas, bukan membuktikan papan rusak. Ulangi pengukuran rel 5 V dengan servo bercatu terpisah dan ground bersama.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier mendalam, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 16B dan sebelum Bab 16D; kaitkan dengan pemeriksaan sambungan dan distribusi daya breadboard. Fokus: regulator UNO dan catu servo.</p>
<h4>Kesalahan umum</h4><p>Menyamakan batas VIN 20 V dengan rekomendasi; menaikkan VIN tanpa evaluasi panas; mencatu servo dari 5V papan tanpa memeriksa jatuh tegangan; menghubungkan keluaran positif catu servo ke rel 5V tanpa mencegah arus balik.</p>
</details>
<details>
<summary><h3>D. Jumper panjang: kopling noise dan induktansi</h3></summary>
<p><strong>Brief:</strong> Diagnosis dan mitigasi jumper panjang pada prototipe Arduino di breadboard; risiko ditentukan panjang, luas loop, jalur balik, dan tepi sinyal—bukan panjang tertentu yang selalu menyebabkan gagal.</p>
<h4>Tujuan</h4><p>Kenali kopling noise dan lonjakan tegangan akibat induktansi; uji mitigasi melalui perubahan tata letak dan pengukuran terkontrol.</p>
<h4>Poin bahasan</h4><ul><li>Loop sinyal-jalur balik yang melebar meningkatkan kopling medan. Jumper panjang tidak otomatis menjadi antena efektif; efeknya bergantung frekuensi, geometri, dan sumber gangguan.</li><li>Estimasi kasar kawat lurus: 1 nH/mm; 100 mm ≈ 100 nH, bergantung jalur balik. Dari V=L·di/dt, perubahan 20 mA/100 ns menghasilkan ≈20 mV pada 100 nH.</li><li>Pendekkan jumper; rapatkan jalur balik atau puntir sinyal-ground; jauhkan dari kabel motor dan sakelar; pasang kapasitor bypass dekat pin catu. Catat panjang dan posisi, lalu bandingkan gejala.</li><li>Kapasitansi parasitik antar-strip breadboard berorde beberapa pF; praktik lazim ≤5 MHz. Ini bukan batas aman universal untuk semua rangkaian atau tepi sinyal.</li><li>Sumber: praktik dan spesifikasi umum solderless breadboard; Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042. Datasheet memberi konteks papan, bukan angka induktansi jumper.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jumper menghubungkan baris breadboard atau breadboard ke Arduino. L: induktansi (H); i: arus (A); t: waktu (s); V: tegangan induksi (V). Luas loop ialah area antara jalur pergi dan balik arus.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan V=L·di/dt untuk estimasi orde besaran: 100 nH × 0,02 A / 100 ns = 0,02 V. Catat panjang dan jalur balik; ukur titik yang sama, lalu pendekkan jumper atau rapatkan jalur balik, satu perubahan per uji. Catat lonjakan atau pemicu palsu; probe dan kabel ukur juga mengubah loop.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk input sensor 10 cm dari Arduino, bandingkan sinyal-ground terpisah dengan pasangan rapat pada rute sama. Catat panjang, kabel daya di dekatnya, dan pembacaan menyimpang selama 60 detik tiap susunan. Latihan: di/dt=0,1 A/µs dan L=100 nH memberi tegangan induksi 10 mV.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 16C, sebelum Bab 16E. Periksa kontak dan catu: gejala serupa dapat berasal dari sambungan longgar, bukan hanya induktansi atau kopling noise.</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap jumper panjang antena; memperlakukan 1 nH/mm sebagai nilai pasti; memakai rumus dengan satuan tak konsisten; mengubah panjang, posisi, dan catu sekaligus sehingga penyebab perubahan tak terisolasi.</p>
</details>
<details>
<summary><h3>E. Salah sambung RX–RX/TX–TX serta pin D13 terbebani LED internal</h3></summary>
<p><strong>Brief:</strong> Diagnosis sambungan UART searah dan beban LED bawaan D13; periksa jalur, batas arus, lalu verifikasi sebelum daya diberikan.</p>
<h4>Tujuan</h4><p>Telusuri sambungan UART, nilai dampak beban D13, dan koreksi rangkaian tanpa melampaui rekomendasi arus pin.</p>
<h4>Poin bahasan</h4><ul><li>Silang sambungan: TX perangkat A→RX B, RX A→TX B, serta GND bersama. RX–RX/TX–TX gagal sebagai pasangan komunikasi; cocokkan label dan orientasi modul sebelum menyalakan.</li><li>UNO R3: UART utama D0/RX, D1/TX. Mega 2560: Serial0 0/1, Serial1 19/18, Serial2 17/16, Serial3 15/14; nomor UART berbeda antarpapan.</li><li>LED bawaan D13 dapat membebani sinyal. Lepas LED eksternal, ukur pin, bandingkan hasil; LED bukan satu-satunya kemungkinan penyebab.</li><li>UNO R3: 20 mA per I/O rekomendasi, bukan target; 40 mA batas absolut per I/O. ATmega328P: 200 mA total pada VCC/GND; bedakan batas total dari batas pin.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Arduino Mega 2560 Rev3 Official Datasheet, SKU A000067; Microchip ATmega328P Datasheet; praktik breadboard solderless 22–26 AWG.</li></ul>
<h4>Definisi &amp; notasi</h4><p>UART ialah serial asinkron; TX keluaran pengirim, RX masukan penerima. D13 ialah pin digital 13; GND referensi tegangan bersama. UNO memakai logika I/O 5 V; mA menyatakan arus.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema: A.TX→B.RX, B.TX→A.RX, A.GND→B.GND. Matikan daya; cocokkan label dan kontinuitas, lalu uji satu arah per giliran. Beban resistif: I = V/R; pada 5 V dan 1 kΩ, I ideal = 5 mA. Jika ada LED, hitung dengan tegangan jatuhnya; jaga arus pin di bawah rekomendasi 20 mA dan periksa beban gabungan.</p>
<h4>Contoh &amp; latihan</h4><p>Modul berpin TX, RX, GND dipasang TX-ke-TX dan RX-ke-RX: gambar tiga sambungan benar dan jelaskan fungsi GND bersama. Pada UNO, beban LED D13 1 kΩ memberi arus ideal 5 mA; jelaskan selisih hasil ukur dan uji pengaruh LED bawaan dengan melepas beban eksternal.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori pasif mendalam, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Setelah Bab 16D sebagai kelanjutan diagnosis sambungan dan beban prototipe; lanjutkan ke Bab 17 tanpa mendahului materinya.</p>
<h4>Kesalahan umum</h4><p>TX-ke-TX, GND terlewat, atau nomor UART UNO disamakan dengan Mega. Jangan jadikan 40 mA arus kerja rekomendasi atau abaikan LED bawaan D13. Diagnosis terpisah: periksa kabel, orientasi pin, kontinuitas, dan beban; satu gejala bukan bukti kerusakan.</p>
</details>
</details>


<details>
<summary><h2>Bab 17: Perencanaan Transisi dari Prototipe Breadboard ke PCB</h2></summary>

<p><strong>Catatan:</strong> Menyusun prosedur terstruktur untuk memindahkan rangkaian yang sudah teruji di breadboard menjadi skematik bersih dan siap difabrikasi.</p>

<details>
<summary><h3>A. Pembekuan desain (design freeze), BOM final, dan verifikasi spesifikasi komponen</h3></summary>
<p><strong>Brief:</strong> Bekukan rangkaian breadboard teruji sebagai acuan, dokumentasikan komponen dan batas operasi sebelum skematik PCB.</p>
<h4>Tujuan</h4><p>Menetapkan design freeze terlacak, menyusun BOM final, dan memverifikasi kecocokan tegangan, arus, fungsi, serta koneksi komponen.</p>
<h4>Poin bahasan</h4><ul><li>Catat revisi, tanggal, kondisi uji, dan hasil ukur. Perubahan memerlukan revisi baru; jangan menimpa catatan lama.</li><li>BOM memuat referensi skematik, nama, nilai/nomor bagian, toleransi, jumlah, kemasan, status verifikasi; cocokkan nomor bagian dengan datasheet pabrikan.</li><li>UNO R3: logika 5 V, 14 pin digital (6 PWM), 6 masukan analog, arus rekomendasi 20 mA/I/O. Jangan gunakan batas absolut 40 mA/pin sebagai arus kerja.</li><li>Nilai keterbatasan breadboard: kontak klip sekitar 5–50 mΩ, kapasitansi antar-strip beberapa pF, praktik hingga sekitar 5 MHz.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; dokumentasi resmi KiCad 9.0; spesifikasi umum solderless breadboard.</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>Design freeze</em>: versi rangkaian acuan dokumentasi. BOM (<em>bill of materials</em>): daftar komponen, jumlah, dan spesifikasi. VCC = catu positif; GND = ground. Toleransi dan rentang operasi mengikuti datasheet.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah = komponen/papan × jumlah papan + cadangan. Contoh: 3 × 4 + 2 = 14 resistor. Bekukan koneksi, foto, dan hasil ukur; verifikasi rentang tegangan/arus, pinout, serta kemasan tiap entri; tandai lulus atau perlu klarifikasi. ATmega328P: clock 16 MHz, ADC 125 kHz dengan prescaler 128, dalam rentang ADC 50–200 kHz.</p>
<h4>Contoh &amp; latihan</h4><p>UNO R3 dan 3 LED: catat BOM 3 LED dan resistor seri, pin, polaritas, logika 5 V, serta arus tiap cabang. Dua papan, 4 konektor/papan, cadangan 10%: 4 × 2 × 1,10 = 8,8; bulatkan ke atas, siapkan 9.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux/ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti uji prototipe Bab 16 dan memasok Bab 17B. Skema pascapembekuan dapat didokumentasikan sebagai .kicad_sch; ERC dan tahapan PCB dibahas berikutnya.</p>
<h4>Kesalahan umum</h4><p>Memakai batas absolut sebagai nilai kerja; BOM tanpa nomor bagian; mengabaikan pinout; mengubah rangkaian tanpa revisi; menganggap breadboard setara sambungan PCB.</p>
</details>
<details>
<summary><h3>B. Mengganti modul breakout dengan komponen diskret atau footprint langsung</h3></summary>
<p><strong>Brief:</strong> Tentukan penggantian breakout teruji yang mempertahankan fungsi, pinout, dan catu daya.</p>
<h4>Tujuan</h4><p>Inventarisasi modul, verifikasi komponen pengganti, lalu perbarui skematik dan pemeriksaan fabrikasi. Hasil: keputusan komponen dan footprint, bukan PCB lengkap.</p>
<h4>Poin bahasan</h4><ul>
<li>Catat nomor komponen, pin, tegangan, dan rangkaian tambahan; bedakan sensor dari regulator, pull-up, dan konverter level.</li>
<li>Footprint langsung hanya jika nomor komponen, varian paket, pitch, penomoran pin, dan batas listrik cocok dengan datasheet. Modul bukan chip: periksa komponen tambahannya.</li>
<li>ATmega328P mandiri: tentukan clock; konfigurasi 16 MHz memakai kristal dan 2 kapasitor 22 pF. Pasang decoupling keramik 100 nF pada VCC, AVCC, AREF sesuai rujukan; pull-up RESET eksternal 10 kΩ disarankan.</li>
<li>UNO R3: logika 5 V, 14 I/O digital, 6 masukan analog; rekomendasi arus per I/O 20 mA, bukan target penjumlahan tanpa cek batas chip.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation; spesifikasi umum solderless breadboard.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Breakout ialah papan modul dengan komponen, mungkin beserta rangkaian pendukung. Komponen diskret dipasang langsung pada PCB; footprint ialah pola pad dan geometri paket. VCC/GND: catu positif/ground; 100 nF = 0,1 µF.</p>
<h4>Rumus &amp; prosedur</h4><p>Alur: (1) dokumentasikan sambungan breadboard dan fungsi pin; (2) telusuri skema/datasheet modul; (3) tandai rangkaian pendukung yang harus dipertahankan; (4) pilih komponen dan footprint dari datasheet; (5) salin net ke skematik bersih dan jalankan ERC. Tiga kapasitor 100 nF = 3 × 100 nF = 300 nF nominal; total ini tidak menggantikan penempatan pada tiap pin. Breadboard: kontak pegas sekitar 5–50 mΩ/klip, kapasitansi parasitik beberapa pF; uji hingga sekitar 5 MHz tidak menjamin PCB identik.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor breakout VCC, GND, SDA, SCL dengan 2 pull-up 4,7 kΩ ke 3,3 V: catat resistor sebelum memilih chip langsung. Buat tabel 4 pin, tegangan logika, fungsi pendukung, nomor komponen, footprint; tandai data belum terverifikasi untuk ditelusuri.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan inventarisasi prototipe Bab 17A, menyiapkan pemeriksaan dan keluaran desain Bab 17C. Berkas KiCad: .kicad_sch dan .kicad_pcb; ERC memeriksa skematik, DRC memeriksa PCB.</p>
<h4>Kesalahan umum</h4><p>Menghapus pull-up/regulator pada breakout; memilih footprint hanya dari nama paket; menganggap pin 5 V aman bagi semua sensor; menjumlahkan arus pin tanpa cek batas; menganggap kontak breadboard membuktikan sambungan PCB.</p>
</details>
<details>
<summary><h3>C. Konversi rangkaian minimal ATmega328P mandiri (AVR042) dari papan Uno</h3></summary>
<p><strong>Brief:</strong> Pindahkan rangkaian ATmega328P teruji di Uno/breadboard ke skematik dan PCB untuk validasi sebelum fabrikasi.</p>
<h4>Tujuan</h4><p>Pisahkan fungsi inti dari fitur Uno; catat sambungan dan validasi skematik serta keluaran PCB.</p>
<h4>Poin bahasan</h4><ul><li>Pertahankan ATmega328P, catu 5 V, RESET, kristal 16 MHz + 2 × 22 pF, dan I/O terpakai.</li><li>Uno memakai ATmega16U2 untuk USB; rancangan mandiri perlu jalur pemrograman atau bootloader.</li><li>Pasang 100 nF dekat VCC, AVCC, AREF; pull-up RESET aktif-rendah 10 kΩ.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rangkaian minimal hanya memuat fungsi ATmega328P yang diperlukan. VCC/GND: rel catu/ground; AVCC: catu analog; AREF: referensi ADC; RESET aktif-rendah dipicu logika rendah. Uno menyediakan 5 V, clock 16 MHz, Flash 32 kB (termasuk bootloader 0,5 kB), SRAM 2 kB, EEPROM 1 kB; kapasitas ini milik ATmega328P, bukan ATmega16U2.</p>
<h4>Rumus &amp; prosedur</h4><p>Inventarisasi pin, tujuan, tegangan, arus. Gambar koneksi terpakai di .kicad_sch; tambahkan catu, ground, RESET 10 kΩ, kristal 16 MHz + 2 × 22 pF, dan 100 nF pada VCC/AVCC/AREF. Jalankan ERC, susun .kicad_pcb, jalankan DRC, plot Gerber dan berkas bor, lalu tinjau 3D Viewer. ADC: 16.000.000 ÷ 128 = 125.000 Hz (125 kHz), dalam rentang 50–200 kHz.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk prototipe D3, A0, dan serial, catat pin sebelum melepas Uno; buat skematik mandiri dengan 5 V, jalur pemrograman, dan 100 nF pada tiga titik. Tandai komponen Uno yang tak dipindahkan dan jelaskan pemrograman tanpa ATmega16U2.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator, atau desain PCB/EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Meneruskan Bab 17B dan menyiapkan pemeriksaan Bab 17D. Breadboard: resistansi kontak 5–50 mΩ, kapasitansi parasitik beberapa pF, frekuensi praktis hingga 5 MHz; validasi ulang pada PCB.</p>
<h4>Kesalahan umum</h4><p>Menganggap ATmega16U2 bagian rangkaian minimal; melewatkan AVCC/100 nF; memasang kristal tanpa 2 × 22 pF; menyamakan arus pin dengan kapasitas catu. Batas absolut total VCC/GND 200 mA dan sink per grup pin 100 mA bukan sasaran operasi. I/O Uno: rekomendasi 20 mA, batas absolut 40 mA.</p>
</details>
<details>
<summary><h3>D. Test point, header ISP, jumper debug, dan indikator daya PCB</h3></summary>
<p><strong>Brief:</strong> Tetapkan titik ukur dan akses pemrograman/debug pada skematik sebelum tata letak PCB final.</p>
<h4>Tujuan</h4><p>Memungkinkan pengujian PCB transisi breadboard tanpa menyentuh jalur secara langsung.</p>
<h4>Poin bahasan</h4><ul><li>Sediakan TP berlabel GND, +5V, RESET, dan sinyal penting; pastikan pad terjangkau probe dan GND dekat titik ukur.</li><li>Untuk ATmega328P, header ISP memuat MOSI, MISO, SCK, RESET, VCC, GND; tandai pin 1 dan cocokkan orientasi konektor.</li><li>Jumper debug memutus/menghubungkan fungsi, misalnya LED; dokumentasikan label posisi terbuka/tertutup dan default.</li><li>LED 5 V, Vf 2 V, arus 2 mA: R=(5−2)/0,002=1.500 Ω.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Test point (TP): pad ukur; ISP: pemrograman dalam-sistem; jumper: penghubung lepas-pasang; Vf: tegangan maju LED. Samakan nama net pada skematik dan silkscreen, misalnya TP_5V, TP_RESET.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan TP pada rel daya, GND, RESET, dan sinyal uji. RESET aktif-rendah memakai pull-up eksternal 10 kΩ; tiap VCC/AVCC/AREF mendapat decoupling keramik 100 nF. Daya resistor LED: (5−2)×0,002=0,006 W; pilih rating di atasnya. Jalankan ERC pada .kicad_sch, perbarui .kicad_pcb, jalankan DRC, lalu periksa akses TP dan header.</p>
<h4>Contoh &amp; latihan</h4><p>Pada ATmega328P 5 V, dekatkan TP_5V dan TP_GND; letakkan TP_RESET dekat header ISP dan gunakan resistor LED 1,5 kΩ. Sketsakan koneksi 6 kontak, tandai pin 1 serta orientasi. Latihan: tentukan 3 TP untuk masukan sensor dan keluaran digital, lengkap dengan nama net dan posisi probe.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Melanjutkan pemetaan rangkaian Bab 17C dan menyiapkan pemeriksaan konektivitas Bab 17E; skematik ditinjau di Schematic Editor KiCad.</p>
<h4>Kesalahan umum</h4><p>Hindari TP tanpa label net, orientasi header ISP terbalik, dan LED langsung ke 5 V tanpa resistor. Arus 40 mA per I/O ialah batas absolut, bukan arus kerja; datasheet UNO R3 merekomendasikan 20 mA per I/O.</p>
</details>
<details>
<summary><h3>E. Daftar periksa uji regresi fungsional sebelum menghasilkan file layout</h3></summary>
<p><strong>Brief:</strong> Prosedur untuk memastikan rangkaian breadboard tetap memenuhi persyaratan sebelum skematik dan layout disiapkan.</p>
<h4>Tujuan</h4><p>Menghasilkan bukti uji berulang, mencatat penyimpangan, dan memutuskan lanjut atau tahan sebelum berkas layout dibuat.</p>
<h4>Poin bahasan</h4><ul><li>Bekukan versi rangkaian, pin, catu, dan fungsi; foto breadboard serta labeli kabel agar dapat direplikasi.</li><li>Tanpa daya, cocokkan jalur 5 V, GND, polaritas, dan kontinuitas koneksi dengan skema; catat hasil ukur.</li><li>Nyalakan dengan batas arus rancangan; ukur rel dan pin uji, lalu bandingkan dengan rentang penerimaan.</li><li>Ulangi fungsi dan kondisi masukan yang mewakili penggunaan; catat keluaran, waktu respons bila disyaratkan, serta hasil siklus daya.</li><li>Sumber: Arduino UNO R3 Official Datasheet; ATmega328P Datasheet; AVR042; KiCad 9.0 Official Documentation; spesifikasi umum solderless breadboard.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Uji regresi mengulang uji fungsi yang lulus setelah perubahan atau pemindahan rangkaian. V<sub>CC</sub> = catu logika; I = arus. Lulus jika semua hasil dalam batas penerimaan tercatat.</p>
<h4>Rumus &amp; prosedur</h4><p>UNO R3 memakai logika 5 V; arus DC rekomendasi per I/O 20 mA, batas absolut 40 mA—bukan sasaran desain. Jumlahkan arus beban tiap pin dan cocokkan dengan batas rancangan. Urutan: inspeksi tanpa daya → ukur catu → uji I/O satu per satu → uji gabungan → siklus daya. Contoh: 3 × 8 = 24 mA; jangan tempatkan beban itu pada satu pin dengan asumsi batas rekomendasi 20 mA. Catat alat, titik ukur, nilai, kriteria lulus, dan revisi.</p>
<h4>Contoh &amp; latihan</h4><p>Buat tabel uji prototipe UNO: LED D9, masukan analog A0, dan serial bila digunakan. Ulangi tiap kasus 3 kali. Jika satu hasil gagal kriteria, tahan layout, periksa sambungan, lalu ulangi kasus terkait dan regresi fungsi yang bergantung padanya.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering/flux/ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 17D: hasil uji menjadi dasar pemeriksaan skematik sebelum berkas .kicad_pcb dibuat. ERC, DRC, plot Gerber, dan berkas bor dibahas kemudian; bukan pengganti uji fungsi.</p>
<h4>Kesalahan umum</h4><p>LED menyala bukan bukti semua fungsi lulus; jangan abaikan pencatatan tegangan, arus gabungan, atau pembaruan skema saat kabel berubah. Kontak pegas breadboard memiliki resistansi sekitar 5–50 mΩ per klip dan kapasitansi parasitik beberapa pF; hasil breadboard tidak membuktikan perilaku layout akhir.</p>
</details>
</details>


<details>
<summary><h2>Bab 18: Alur Kerja Skematik ke Gerber di KiCad 9</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan langkah praktis menangkap skematik, menetapkan footprint, menjalankan ERC/DRC, hingga menghasilkan paket fabrikasi Gerber dan drill.</p>

<details>
<summary><h3>A. Proyek KiCad (.kicad_sch, .kicad_pcb) dan pustaka</h3></summary>
<p><strong>Brief:</strong> Menyiapkan proyek KiCad 9 yang tertata dan dapat dibuka ulang; fokus berkas, pustaka, dan data papan Arduino, bukan desain siap produksi.</p>
<h4>Tujuan</h4><p>Membuat skematik dan papan terkait, memilih pustaka, mencatat dimensi acuan, lalu menyiapkan pemeriksaan ERC/DRC dan ekspor fabrikasi.</p>
<h4>Poin bahasan</h4><ul><li>Buat folder dan proyek bernama sama, misalnya <code>prototipe_uno</code>; kenali <code>.kicad_sch</code> dan <code>.kicad_pcb</code>, lalu buka melalui proyek.</li><li>Tempatkan simbol dari pustaka terdaftar; tetapkan footprint komponen/konektor. Cocokkan nomor pin-pad, bukan nama saja.</li><li>Bedakan pustaka global dan khusus proyek; catat sumber, nama simbol/footprint, serta perubahan tabel agar proyek portabel.</li><li>Acuan mekanis dari datasheet resmi: UNO R3 68,6 × 53,4 mm; Mega 2560 Rev3 101,52 × 53,3 mm. Dimensi bukan verifikasi footprint.</li><li>Sumber: dokumentasi KiCad 9.0, <code>docs.kicad.org/9.0/en/getting_started_in_kicad/</code>; Arduino UNO R3 SKU A000066 dan Mega 2560 Rev3 SKU A000067, <code>docs.arduino.cc/resources/datasheets/</code>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><code>.kicad_sch</code>: skematik; <code>.kicad_pcb</code>: papan. Simbol mewakili komponen; footprint menentukan pola pad. ERC memeriksa skematik, DRC memeriksa papan.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan: buat proyek → simpan skematik → tetapkan footprint → perbarui papan dari skematik → simpan papan. UNO: 68,6 × 53,4 mm; luas persegi panjang = 68,6 × 53,4 = 3.663,24 mm², bukan luas tembaga atau batas produksi.</p>
<h4>Contoh &amp; latihan</h4><p>Buat <code>adapter_uno</code>, tempatkan simbol konektor, pilih footprint sesuai komponen fisik, lalu catat pustaka dan footprint. Salin proyek untuk Mega; bandingkan 101,52 × 53,3 mm dengan UNO. Lebar hampir sama tidak membuktikan pola header identik.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Menyiapkan berkas dan pustaka setelah Bab 17. Subbab 18B melanjutkan skematik, footprint, ERC/DRC, plot Gerber, dan berkas drill.</p>
<h4>Kesalahan umum</h4><p>Jangan mencampur nama proyek/berkas, memilih footprint dari nama saja, atau menyimpulkan jarak dan susunan pad dari dimensi papan. Pastikan pustaka tersedia di komputer lain dan simpan perubahan.</p>
</details>
<details>
<summary><h3>B. Skematik bersih, net label, power symbol, ERC</h3></summary>
<p><strong>Brief:</strong> Susun skematik KiCad 9 yang terbaca dan tersambung sesuai rancangan; tinjau ERC sebelum penetapan footprint di Subbab 18C.</p>
<h4>Tujuan</h4><p>Menghasilkan skematik dengan konektivitas jelas dan tanpa galat ERC yang belum ditinjau.</p>
<h4>Poin bahasan</h4><ul>
<li>Susun komponen menurut fungsi/alur sinyal; konsistenkan referensi dan nilai. Pakai net label untuk kabel panjang atau persilangan ambigu.</li>
<li>ATmega328P 16 MHz: tandai VCC, AVCC, GND, RESET aktif-rendah, kristal, dua kapasitor 22 pF; tempatkan bypass 100 nF dekat pin catu relevan.</li>
<li>Power symbol menamai net, bukan sumber fisik. Tambahkan PWR_FLAG hanya pada net yang menerima daya dari sumber yang tak dikenali ERC.</li>
<li>Jalankan ERC setelah anotasi dan penetapan tipe pin; telaah galat/peringatan, koreksi, lalu ulangi.</li>
<li>Sumber: KiCad 9.0 Official Documentation (Schematic Editor, ERC); Microchip ATmega328P Datasheet, AVR042; Arduino UNO R3 Official Datasheet, SKU A000066.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Net ialah himpunan pin tersambung elektrik. Label identik, misalnya SDA, menghubungkan net sesuai lingkup KiCad. GND dan +5V menamai net, bukan bukti catu nyata. ERC memeriksa konsistensi pin/koneksi, bukan fungsi rangkaian.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat proyek dan lembar .kicad_sch; letakkan simbol, anotasi, gambar kabel, lalu labeli ujung kabel. Persilangan tanpa simpul tidak otomatis tersambung. Tetapkan tipe pin catu; pakai PWR_FLAG bila perlu. Jalankan ERC dan periksa tiap lokasi temuan. Contoh clock ADC: 16.000.000 ÷ 128 = 125.000 Hz, dalam rentang Microchip 50–200 kHz; ini konteks desain, bukan cek ERC.</p>
<h4>Contoh &amp; latihan</h4><p>Buat lembar minimum ATmega328P dengan +5V, GND, RESET, XTAL1, XTAL2. Pasang kristal 16 MHz antara XTAL1–XTAL2; hubungkan tiap sisi melalui kapasitor 22 pF ke GND. Jalankan ERC, catat jumlah galat/peringatan sebelum dan sesudah koreksi; pastikan ejaan label yang harus sama identik.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Subbab 18A menyiapkan proyek; bagian ini menetapkan konektivitas. Subbab 18C melanjutkan footprint, DRC, dan keluaran fabrikasi.</p>
<h4>Kesalahan umum</h4><p>Mengira power symbol sebagai catu nyata; salah membedakan label net; membiarkan pin tanpa koneksi tanpa penanda; atau mengabaikan peringatan ERC. Skematik bersih bukan bukti validasi listrik maupun DRC lulus.</p>
</details>
<details>
<summary><h3>C. Asosiasi footprint standar through-hole/SMD dan pembaruan ke PCB</h3></summary>
<p><strong>Brief:</strong> Petakan simbol ke footprint di KiCad 9, sinkronkan skematik ke PCB, lalu verifikasi koneksi dan dimensi sebelum fabrikasi.</p>
<h4>Tujuan</h4><p>Tetapkan footprint THT atau SMD, perbarui PCB dari skematik, dan periksa hasil sebelum fabrikasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Simbol menyatakan fungsi dan pin; footprint menentukan pad, pitch, dan pola pemasangan. Cocokkan datasheet serta dimensi fisik, bukan sekadar nama.</li>
<li>Tetapkan footprint lewat properti simbol atau alat penetapan di Schematic Editor. THT: periksa pitch kaki dan diameter lubang; SMD: cocokkan kemasan, misalnya 0603 metrik, nominal 1,6 × 0,8 mm.</li>
<li>Simpan .kicad_sch, jalankan ERC, lalu Update PCB from Schematic untuk mengirim komponen dan koneksi ke .kicad_pcb. Tinjau perubahan sebelum diterapkan; sinkronkan ulang setelah perubahan skematik.</li>
<li>Di PCB Editor, tempatkan footprint, verifikasi orientasi pin 1 dan jarak mekanis, lalu jalankan DRC. ERC memeriksa aturan listrik skematik; DRC memeriksa aturan papan, termasuk jarak dan koneksi belum dirutekan.</li>
<li>Sumber: KiCad 9.0 Official Documentation, Schematic Editor, PCB Editor, ERC, DRC: docs.kicad.org/9.0/en/getting_started_in_kicad/.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>THT memakai kaki melalui lubang berlapis; SMD dipasang pada pad permukaan. Footprint memetakan nomor pad ke nomor pin simbol. Pitch ialah jarak pusat-ke-pusat pad berurutan; 2,54 mm lazim pada header, tetapi harus cocok dengan komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Deret N pin berpitch p: jarak pusat pin pertama–terakhir = (N − 1) × p. Header 6 pin, p = 2,54 mm: 5 × 2,54 = 12,70 mm. Cocokkan datasheet, tetapkan footprint, jalankan ERC, perbarui PCB, tempatkan komponen, jalankan DRC, lalu bereskan pelanggaran sebelum plot Gerber dan membuat drill files.</p>
<h4>Contoh &amp; latihan</h4><p>Buat skematik header 1×6 dan resistor 0603; tetapkan footprint dan perbarui PCB. Verifikasi jarak pusat pin pertama–terakhir 12,70 mm serta jumlah pad resistor sesuai simbol. Catat satu temuan ERC atau DRC, perbaiki, lalu periksa ulang.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Berada setelah Bab 18B dan sebelum Bab 18D; penetapan footprint menyiapkan pemeriksaan papan dan keluaran fabrikasi dalam alur Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memilih dari nama saja, menukar nomor pad, mengabaikan pitch atau diameter kaki, dan lupa sinkronisasi skematik menimbulkan ketidakcocokan. ERC tidak menggantikan DRC; DRC tidak membuktikan fungsi rangkaian.</p>
</details>
<details>
<summary><h3>D. Tata letak board outline shield, copper zone GND, dan aturan DRC dasar</h3></summary>
<p><strong>Brief:</strong> Alur KiCad 9 untuk menggambar outline shield, menghubungkan copper zone GND, memeriksa DRC, dan menyiapkan berkas fabrikasi. UNO R3 hanya acuan mekanis, bukan pola shield universal.</p>
<h4>Tujuan</h4><p>Membuat kontur tertutup, menempatkan footprint sesuai papan target, mengisi zone GND, lalu menilai DRC sebelum ekspor Gerber dan drill.</p>
<h4>Poin bahasan</h4><ul><li>Ukur header dan lubang dari datasheet atau papan fisik. UNO R3 berukuran 68,6 × 53,4 mm; ukuran luar tidak menetapkan jarak pin atau koordinat lubang.</li><li>Gambar kontur tertutup di Edge.Cuts. Cocokkan tepi dan konektor dengan overlay footprint; dimensi luar saja tidak menjamin kecocokan.</li><li>Buat copper zone pada lapisan terpilih, tetapkan net GND, isi ulang, lalu cek sambungan termal, clearance, dan koneksi pad GND.</li><li>Tetapkan aturan proyek, jalankan DRC, tinjau tiap temuan, lalu gunakan File→Plot Gerber dan Generate Drill Files. Sumber: Arduino UNO R3 Official Datasheet; KiCad 9.0 Official Documentation, PCB Editor, DRC, Gerber, dan drill.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Board outline ialah kontur potong di Edge.Cuts; copper zone ialah area tembaga pada net tertentu. Clearance adalah jarak minimum antartembaga. Lebar jalur dan diameter bor dinyatakan dalam mm. DRC memeriksa desain terhadap aturan terkonfigurasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh aturan awal: lebar jalur sinyal minimum 0,25 mm, clearance 0,25 mm, bor via 0,30 mm. Ini bukan standar KiCad; sesuaikan dengan fabrikator. Di PCB Editor, gambar Edge.Cuts tertutup, tempatkan header dan lubang, buat zone GND di F.Cu atau B.Cu, isi ulang, lalu jalankan DRC. Selesaikan error batas papan, clearance, dan koneksi tak tersambung. Tinjau plot Gerber serta drill.</p>
<h4>Contoh &amp; latihan</h4><p>Gambar persegi panjang 68,6 × 53,4 mm sebagai latihan geometri saja; dimensi UNO R3 tidak menjamin kompatibilitas. Tempatkan header dari hasil ukur papan target, tambahkan zone GND, dan jalankan DRC. Catat jumlah error sebelum dan sesudah memperbaiki satu pelanggaran clearance; pastikan Edge.Cuts tertutup.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup embedded atau register C++ (Bidang 02), soldering, flux, ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching atau linier (Buku 39), serta desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Melanjutkan penetapan footprint dan pemeriksaan skematik Bab 18C; menyiapkan ekspor fabrikasi Bab 18E.</p>
<h4>Kesalahan umum</h4><p>Mengganti koordinat header dengan dimensi papan; membiarkan Edge.Cuts terbuka; lupa mengisi ulang zone; membiarkan pad tanpa net; atau mengekspor Gerber tanpa memeriksa layer dan berkas drill.</p>
</details>
<details>
<summary><h3>E. Ekspor Gerber, Excellon, dan inspeksi pra-order 3D</h3></summary>
<p><strong>Brief:</strong> Ekspor papan KiCad yang diperiksa menjadi paket fabrikasi, lalu inspeksi visual sebelum pemesanan.</p>
<h4>Tujuan</h4><p>Menyusun ekspor Gerber dan Excellon di KiCad 9, mencocokkan keluaran dengan lapisan pilihan, serta memeriksa footprint dan orientasi di 3D Viewer.</p>
<h4>Poin bahasan</h4><ul><li>Buka .kicad_pcb yang benar; jalankan DRC dan tinjau temuan. ERC memeriksa skematik, DRC memeriksa PCB.</li><li>File→Plot Gerber: pilih tembaga dan lapisan produksi yang diminta, lalu plot ke folder khusus. Cocokkan nama/jumlah berkas dengan lapisan; hindari dokumentasi yang tak diperlukan.</li><li>Generate Drill Files menghasilkan Excellon. Samakan satuan dan format koordinat dengan pabrik; periksa jumlah lubang dan simpan bersama Gerber.</li><li>Di 3D Viewer, cek posisi, arah, tinggi komponen bermodel 3D. Ini inspeksi visual, bukan validasi aturan pabrik atau pengganti verifikasi berkas. <strong>Sumber:</strong> KiCad 9.0 Official Documentation, Getting Started: Schematic Editor, PCB Editor, ERC, DRC, Plot Gerber, Generate Drill Files, 3D Viewer; docs.kicad.org/9.0/en/getting_started_in_kicad/.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gerber memuat pola lapisan papan untuk fabrikasi; Excellon memuat koordinat dan ukuran lubang. ERC = pemeriksaan aturan skematik; DRC = aturan desain PCB. “Lapisan” berarti lapisan produksi Plot, bukan lapisan tampilan 3D.</p>
<h4>Rumus &amp; prosedur</h4><p>Tak ada rumus konversi: ekspor mengikuti geometri dan lapisan pilihan. Urutan: simpan papan → DRC/tinjau → plot lapisan pabrik → hasilkan Excellon dengan satuan/format disepakati → tinjau keluaran → inspeksi 3D. Papan 2 lapis: plot tembaga atas-bawah serta lapisan produksi yang diminta; buat bor terpisah, bukan sebagai lapisan tembaga.</p>
<h4>Contoh &amp; latihan</h4><p>Arduino UNO R3 berukuran 68,6 × 53,4 mm: jumlah Gerber ditentukan lapisan desain, bukan ukuran. Catat nama keluaran, lapisan asal, satuan bor, dan hasil 3D; footprint tanpa model tandai “tidak dapat dinilai secara visual”, bukan lulus.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35). Inspeksi 3D tak menjamin mutu fabrikasi.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 18D setelah pemeriksaan papan dan mendahului Bab 19. Paket produksi harus sesuai skematik, footprint, dan tata letak yang disetujui.</p>
<h4>Kesalahan umum</h4><p>Mengirim Gerber tanpa bor; memilih lapisan keliru; memakai satuan/format bor yang tak disepakati; ekspor sebelum menyimpan; menganggap 3D menggantikan DRC atau verifikasi paket.</p>
</details>
</details>


<details>
<summary><h2>Bab 19: Pertimbangan Mekanis, Thermal Relief, dan Integrasi Enclosure</h2></summary>

<p><strong>Catatan:</strong> Membahas aspek fisik prototipe saat berpindah dari meja uji ke kotak pelindung, termasuk ventilasi, pengikatan mekanis, dan akses konektor.</p>

<details>
<summary><h3>A. Standar standoff M3/M2.5, clearance baut terhadap jalur tembaga, dan getaran</h3></summary>
<p><strong>Brief:</strong> Periksa baut, keepout tembaga, kekencangan, akses konektor, dan getaran sebelum board dipasang dalam enclosure.</p>
<h4>Tujuan</h4><p>Pilih standoff M3 atau M2.5, hitung zona bebas tembaga, dan inspeksi pemasangan. Jangan anggap ukuran lubang atau pola board universal.</p>
<h4>Poin bahasan</h4><ul><li>Ulir nominal M3 = 3 mm; M2.5 = 2,5 mm. Nilai awal lubang bebas: 3,2 mm dan 2,7 mm, masing-masing memberi kelonggaran radial 0,1 mm. Verifikasi baut, toleransi fabrikasi, dan bahan panel.</li><li>Tentukan keepout dari tepi lubang dan margin; cek kepala baut, ring, standoff, komponen, serta konduktor.</li><li>Letakkan penyangga dekat titik pemasangan; nilai kelenturan saat kabel dipasang. Sebelum/sesudah uji getaran, cek pergeseran, baut kendur, retak, dan konektor terlepas.</li><li>UNO R3: 68,6 × 53,4 mm, massa 25 g. Gunakan dimensi untuk cek ruang; ukur posisi lubang pada board aktual.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; KiCad 9.0 Official Documentation, PCB Editor dan 3D Viewer. Ukuran lubang di atas nilai awal desain, bukan kutipan standar resmi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>d</em>: diameter nominal ulir; <em>D</em>: diameter lubang bebas; <em>m</em>: margin tembaga dari tepi lubang; <em>R</em>: jari-jari keepout dari pusat. Standoff menjaga jarak board dari enclosure.</p>
<h4>Rumus &amp; prosedur</h4><p><em>R = D/2 + m</em>. M3: D = 3,2 mm, m = 1,0 mm, sehingga R = 2,6 mm dan diameter keepout minimum 5,2 mm. Buat lingkaran berpusat pada lubang; cek jarak kepala baut dan ring. Ukur tinggi standoff, tutup enclosure tanpa daya, cek kabel tidak tertarik/terjepit. Setelah uji getaran sesuai proyek, inspeksi visual dan kekencangan ulang.</p>
<h4>Contoh &amp; latihan</h4><p>M2.5: D = 2,7 mm, m = 0,8 mm; R = 2,15 mm, diameter keepout = 4,3 mm. Gambar zona pada tata letak dan cek jalur, ring, serta komponen. Catat kondisi sebelum dan sesudah board digoyangkan dengan metode sama.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Meneruskan evaluasi prototipe Bab 18 ke integrasi enclosure Bab 19B. Ukuran lubang, tinggi standoff, dan akses konektor menjadi masukan pemeriksaan ventilasi serta tata letak mekanis.</p>
<h4>Kesalahan umum</h4><p>Menyamakan diameter ulir dan lubang; membuat keepout tanpa margin; menebak pola lubang dari dimensi luar board; atau menguji getaran tanpa membandingkan baut dan konektor sebelum/sesudah.</p>
</details>
<details>
<summary><h3>B. Posisi port USB-B, jack DC, dan terminal blok terhadap dinding enclosure</h3></summary>
<p><strong>Brief:</strong> Tetapkan acuan dan bukaan agar konektor dapat diakses tanpa benturan atau mengganggu pemasangan papan.</p>
<h4>Tujuan</h4><p>Petakan konektor terhadap dinding, tentukan bukaan dari komponen aktual, dan verifikasi ruang sebelum membuat panel.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan bidang acuan (sisi dalam dinding), garis tengah konektor, dan sisi papan; catat jarak serta tinggi tiap konektor.</li><li>Ukur konektor dan kepala kabel, termasuk tonjolan serta ruang pasang-lepas. Bukaan harus meloloskan benda terbesar dengan kelonggaran yang diuji pada purwarupa.</li><li>UNO R3 berukuran 68,6 × 53,4 mm; jack DC 2,1 × 5,5 mm. Papan 68,6 mm yang dipusatkan pada ruang 80 mm menyisakan 5,7 mm per sisi: (80 − 68,6)/2; belum termasuk konektor dan tiang pengikat.</li><li>Sediakan akses obeng dan kabel pada terminal blok. Periksa radius tekuk, tarikan kabel, serta benturan saat penutup dipasang.</li><li>Sumber: Arduino UNO R3 Official Datasheet (SKU A000066), Arduino Mega 2560 Rev3 Official Datasheet (SKU A000067), dan KiCad 9.0 Official Documentation.</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>d</em>: jarak bidang acuan ke garis tengah konektor; <em>h</em>: tinggi garis tengah dari dasar enclosure; <em>w</em>, <em>t</em>: lebar dan tinggi bukaan. Ukur dalam mm dan nyatakan sisi dinding yang menjadi acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Celah nominal per sisi = (lebar ruang dalam − lebar papan)/2. Ukur <em>d</em> dan <em>h</em> dengan konektor terpasang, lalu pindahkan koordinat ke panel. Tentukan <em>w</em> dan <em>t</em> dari konektor atau kepala kabel aktual. Buat pola uji, pasang papan dan tutup enclosure; uji pemasangan serta pelepasan kabel sebelum menetapkan bukaan.</p>
<h4>Contoh &amp; latihan</h4><p>Ruang 80 mm dan UNO R3 memberi celah nominal 5,7 mm per sisi, bukan jarak aman jack ke dinding. Ukur posisi jack dan USB-B dari tepi papan. Gambar panel berskala; uji plug agar tidak menyentuh dinding. Ulangi untuk terminal blok dengan kabel dan obeng.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded, register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Meneruskan pertimbangan mekanis dan thermal relief pada 19A, lalu menjadi masukan integrasi enclosure 19C. Skematik dan PCB KiCad membantu telaah tata letak; verifikasi ukuran pada komponen fisik.</p>
<h4>Kesalahan umum</h4><p>Mengukur dari tepi papan tanpa acuan; menyamakan ukuran jack dengan bukaan; mengabaikan kepala kabel, ruang obeng, atau tebal dinding; menganggap celah pemusatan menjamin konektor bebas benturan.</p>
</details>
<details>
<summary><h3>C. Evaluasi panas komponen daya di ruang tertutup tanpa aliran udara paksa</h3></summary>
<p><strong>Brief:</strong> Ukur kenaikan suhu prototipe dalam enclosure tertutup untuk menilai kelayakan tata letak dan ventilasi pasif.</p>
<h4>Tujuan</h4><p>Uji dengan beban nyata; catat suhu lingkungan dan komponen. Uji meja terbuka tidak mewakili kondisi dalam kotak.</p>
<h4>Poin bahasan</h4><ul><li>Petakan sumber panas (regulator, beban daya, konektor); catat tegangan dan arus pada beban operasi terberat.</li><li>Uji rendam termal tanpa kipas: ukur suhu sekitar, permukaan komponen, dan udara dekat komponen sejak awal hingga perubahan suhu melambat.</li><li>Jaga ruang aliran udara alami; pastikan komponen dan ventilasi pasif tidak terhalang breadboard, kabel, atau pemasangan.</li><li>Arduino UNO R3 berukuran 68,6 × 53,4 mm dan memakai regulator SPX1117M3-L-5. Dimensi dan nama regulator bukan batas suhu aman.</li><li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; praktik pengukuran termal prototipe dengan pencatatan suhu dan beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>P = daya (W), V = tegangan (V), I = arus (A); T<sub>a</sub> = suhu lingkungan dan T<sub>c</sub> = suhu komponen (°C). ΔT = T<sub>c</sub> − T<sub>a</sub>; tahanan termal efektif θ = ΔT/P (°C/W), khusus untuk susunan dan kondisi uji.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P = V × I. Uji prototipe pada orientasi dan enclosure rencana dengan beban terberat yang diizinkan. Ukur T<sub>a</sub> dan T<sub>c</sub> tiap 5 menit; akhiri setelah tiga bacaan berurutan berubah &lt;1 °C, atau hentikan saat batas komponen terdokumentasi terlampaui. Contoh: 5 V × 0,10 A = 0,50 W; T<sub>a</sub> = 25 °C, T<sub>c</sub> = 55 °C memberi ΔT = 30 °C dan θ = 60 °C/W. Ini hasil contoh, bukan spesifikasi UNO.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan enclosure tertutup dan ventilasi pasif. Catat suhu tiap 5 menit, V, I, orientasi, dan posisi sensor; bandingkan suhu akhir serta ΔT. Tandai titik terpanas; evaluasi jarak komponen atau bukaan ventilasi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux, ESD, komponen pasif, teori regulator switching/linier, desain PCB atau EMI lanjut. Ikuti batas suhu resmi komponen.</p>
<h4>Keterkaitan</h4><p>Melanjutkan penilaian mekanis Bab 19B ke kondisi enclosure; menjadi masukan penempatan konektor dan akses saat kotak terpasang pada Bab 19D.</p>
<h4>Kesalahan umum</h4><p>Ukur hanya suhu ruang, gunakan beban terlalu ringan, letakkan sensor jauh dari komponen, atau terapkan satu θ ke semua enclosure. Jangan tutup ventilasi dengan kabel atau jadikan batas absolut arus pin sebagai target termal.</p>
</details>
<details>
<summary><h3>D. Pengamanan kabel eksternal: strain relief dan konektor terkunci (JST/Molex)</h3></summary>
<p><strong>Brief:</strong> Blueprint detail mekanis dan pemeriksaan kabel eksternal sebelum prototipe masuk enclosure; bukan instruksi perakitan lengkap.</p>
<h4>Tujuan</h4><p>Rancang jalur dan penahan tarikan agar gaya tidak membebani sambungan listrik; pastikan konektor dapat dilepas tanpa membuka atau menekuk kabel berlebihan.</p>
<h4>Poin bahasan</h4><ul>
<li>Petakan jalur konektor–penahan: sisi tetap/bergerak, panjang bebas, titik gesek, dan ruang membuka pengunci.</li>
<li>Pilih konektor terkunci JST/Molex berdasar jumlah kontak, ukuran kabel, arus, tegangan, dan metode pemasangan sesuai lembar data seri. Merek tidak menjamin pasangan kompatibel.</li>
<li>Jepit selubung, bukan konduktor. Hindari deformasi selubung; tambahkan pembatas tarikan sebelum header papan.</li>
<li>Catat gaya uji proyek; lakukan tarikan terkontrol dan periksa pergeseran, pengunci, selubung, serta kontinuitas sebelum/sesudah. Jangan menyebut gaya uji sebagai rating konektor tanpa dukungan lembar data.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet, SKU A000066; Arduino® Mega 2560 Rev3 Official Datasheet, SKU A000067; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation; praktik umum breadboard solderless dari sumber primer yang ditetapkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p><em>Strain relief</em>: penahan mekanis yang mengurangi transfer tarikan/tekukan ke terminasi. <em>Pitch</em>: jarak antarpusat kontak; <em>radius tekuk</em>: radius lintasan kabel. F = gaya uji (N), L = panjang bebas (mm), R = radius tekuk (mm); patuhi spesifikasi kabel.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan L dari tepi penahan ke konektor dan ukur R terkecil. Contoh rancangan: L = 30 mm, R = 12 mm; bukan batas aman universal. Cocokkan R dengan spesifikasi kabel, lalu verifikasi ruang buka pengunci dan akses jari sebelum mengunci enclosure.</p>
<h4>Contoh &amp; latihan</h4><p>Rancang keluaran kabel empat jalur dari enclosure prototipe UNO. Catat seri, jumlah kontak, rentang kabel, dan rating terverifikasi; jepit selubung. Tabel inspeksi memuat F uji yang ditetapkan tim dan kontinuitas sebelum/sesudah. Jika konektor hanya bisa dilepas dengan menarik kabel, revisi akses.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 19C dan mendahului Bab 19E. Dimensi UNO R3, 68,6 × 53,4 mm, dan Mega 2560 Rev3, 101,52 × 53,3 mm, memeriksa ruang pemasangan, bukan ukuran konektor.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan gesekan tanpa kait; memilih pasangan berdasar merek; menjepit inti kabel; mengabaikan radius tekuk; atau memakai gaya uji tanpa mencatatnya sebagai kriteria proyek.</p>
</details>
<details>
<summary><h3>E. Rencana perakitan berlapis untuk perawatan dan penggantian modul</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun prototipe berlapis yang dapat dilepas berurutan agar papan kendali, distribusi daya, dan modul fungsi dapat diperiksa atau diganti tanpa membongkar seluruh enclosure; menjembatani meja uji dan unit terlindung.</p>
<h4>Poin bahasan</h4><ul>
<li>Susun tiga lapis: alas/pengikat, papan kendali, modul konektor/fungsi. Labeli konektor dan dokumentasikan urutan pelepasan.</li>
<li>Dimensi dan massa: UNO R3 68,6 × 53,4 mm, 25 g; Mega 2560 Rev3 101,52 × 53,3 mm, 37 g. Sisakan ruang kabel, jack, dan akses tangan.</li>
<li>Gunakan konektor antarlapis yang dapat dicabut tanpa menarik kabel; pisahkan daya dan sinyal dengan label konsisten serta akses saat enclosure tertutup.</li>
<li>Breadboard solderless hanya untuk uji meja: kawat inti tunggal 22–26 AWG, kontak sekitar 5–50 mΩ/klip, kapasitansi parasitik beberapa pF, praktis hingga sekitar 5 MHz; bukan sambungan kokoh untuk unit bergerak.</li>
<li>Sumber: Arduino UNO R3 dan Mega 2560 Rev3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; KiCad 9.0 Official Documentation; spesifikasi umum breadboard solderless.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Lapisan ialah kelompok komponen yang dilepas sebagai satu tahap servis. Akses servis berarti konektor/pengikat terjangkau tanpa melepas lapisan lain. Tetapkan ID, misalnya L1 alas, L2 kendali, L3 fungsi, konsisten pada gambar dan daftar konektor.</p>
<h4>Rumus &amp; prosedur</h4><p>Luas papan: A = panjang × lebar. UNO: 68,6 × 53,4 = 3.663,24 mm²; Mega: 101,52 × 53,3 = 5.411,016 mm². Ukur papan/konektor, tentukan titik pengikat, gambar lapisan, periksa akses kabel saat tutup terpasang, lalu uji pelepasan tiap lapisan. Catat alat dan urutan servis; verifikasi jarak bebas terhadap komponen dan enclosure aktual.</p>
<h4>Contoh &amp; latihan</h4><p>Prototipe UNO: L1 alas, L2 kendali, L3 sensor berkonektor. Labeli VIN, GND, dan sinyal; VIN yang direkomendasikan 7–12 V, arus DC I/O rekomendasi 20 mA. Gambar tampak atas berskala, ukur ruang kabel, dan buktikan L3 dapat dilepas tanpa mencabut L2.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux/ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan mekanis, thermal relief, dan akses enclosure Bab 19D; menyiapkan Bab 20. Untuk PCB, KiCad menyediakan .kicad_sch, .kicad_pcb, ERC, DRC, Plot Gerber, Generate Drill Files, dan 3D Viewer.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan jack/arah cabut saat mengukur; menutup pengikat lapisan bawah; menganggap kontak breadboard sambungan permanen. Uji akses servis dan bongkar-pasang sebelum menetapkan enclosure.</p>
</details>
</details>


<details>
<summary><h2>Bab 20: Validasi Akhir, Dokumentasi Teknis, dan Checklist Siap Produksi</h2></summary>

<p><strong>Catatan:</strong> Menutup proses rekayasa dengan standar pengujian verifikasi prototipe, dokumentasi revisi, serta kriteria kesiapan sebelum produksi pilot.</p>

<details>
<summary><h3>A. Protokol uji bench: kontinuitas, tegangan rel tanpa/dengan beban, dan derau</h3></summary>
<p><strong>Brief:</strong> Urutkan uji terukur jalur, catu, dan derau prototipe sebelum keputusan kesiapan produksi pilot.</p>
<h4>Tujuan</h4><p>Buat catatan uji berulang: titik ukur, beban, alat, hasil, dan kriteria lulus sesuai rancangan.</p>
<h4>Poin bahasan</h4><ul><li>Tanpa daya, petakan rel positif dan ground; periksa hubungan singkat ant rel.</li><li>Ukur tegangan rel tanpa beban dan dengan beban terukur di titik yang sama.</li><li>Amati derau memakai osiloskop; catat probe, bandwidth, kopling, dan rentang waktu.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet dan AVR042; praktik breadboard solderless: 22–26 AWG, resistansi kontak sekitar 5–50 mΩ/klip, kapasitansi parasitik beberapa pF, frekuensi praktis ≤5 MHz.</li></ul>
<h4>Definisi &amp; notasi</h4><p>V<sub>NL</sub>: tegangan tanpa beban; V<sub>L</sub>: tegangan berbeban; ΔV = V<sub>NL</sub> − V<sub>L</sub>; V<sub>pp</sub>: derau puncak-ke-puncak. Catat polaritas, lokasi probe, arus beban, dan kondisi catu.</p>
<h4>Rumus &amp; prosedur</h4><p>Lepas daya; ukur kontinuitas ujung-ke-ujung dan resistansi antarel, kompensasikan resistansi kabel probe, lalu bandingkan dengan batas rancangan, bukan buzzer saja. Nyalakan prototipe; ukur rel di keluaran catu dan ujung beban tanpa beban, lalu ulangi dengan beban terukur. Hitung ΔV dan jatuh tegangan: 100 × ΔV/V<sub>NL</sub>. Contoh: 5,00 V tanpa beban, 4,85 V pada 100 mA → ΔV 0,15 V atau 3%; bandingkan dengan batas proyek. Ukur derau di titik beban dengan ground probe pendek; rekam V<sub>pp</sub> pada rentang waktu dan bandwidth sama sebelum/sesudah beban. Batas arus pin UNO bukan kapasitas rel: rekomendasi I/O 20 mA; maksimum pin 3V3 50 mA.</p>
<h4>Contoh &amp; latihan</h4><p>Ulangi tiga kali pengukuran rel 5 V tanpa beban dan pada 100 mA. Catat nilai, ΔV, V<sub>pp</sub>, titik ukur, serta lulus/gagal terhadap batas rancangan yang ditetapkan sebelum uji.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering, flux, ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan perakitan dan pemeriksaan Bab 19; hasil mendukung dokumentasi revisi dan kriteria kesiapan produksi pilot Bab 20B.</p>
<h4>Kesalahan umum</h4><p>Mengukur resistansi saat bertegangan; mengganti titik ukur; mengabaikan resistansi kontak breadboard; membandingkan V<sub>pp</sub> dengan bandwidth atau pemasangan probe berbeda; meluluskan uji tanpa kriteria numerik awal.</p>
</details>
<details>
<summary><h3>B. Pencatatan log perubahan revisi skematik, BOM, dan versi perangkat keras</h3></summary>
<p><strong>Brief:</strong> Jejak perubahan mencocokkan skematik, BOM, dan perangkat keras teruji sebelum produksi pilot.</p>
<h4>Tujuan</h4><p>Telusuri perubahan dari permintaan hingga verifikasi; tautkan setiap unit uji ke revisi skematik, BOM, dan perangkat keras yang dipakai.</p>
<h4>Poin bahasan</h4><ul><li>Beri kode revisi terpisah, mis. SCH-R03 dan PCB-R02; catat tanggal, penyusun, alasan, serta lembar/konektor terdampak.</li><li>Catat perubahan BOM per nomor referensi: nilai/nomor komponen, kuantitas, status penggantian; verifikasi spesifikasi komponen pengganti.</li><li>Identifikasi rakitan, mis. HW-R02; tautkan foto/hasil ukur, prosedur verifikasi, dan status lulus/gagal.</li><li>Arsipkan sumber KiCad 9.0 (.kicad_sch, .kicad_pcb), ERC/DRC, Gerber, dan berkas bor per revisi.</li><li>Sumber: Arduino UNO R3 Datasheet (SKU A000066), Arduino Mega 2560 Rev3 Datasheet (SKU A000067), Microchip ATmega328P Datasheet dan AVR042, KiCad 9.0 Documentation: docs.kicad.org/9.0/en/getting_started_in_kicad/.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Revisi mengidentifikasi keadaan berkas/rakitan pada titik perubahan, bukan versi perangkat lunak. Log memuat ID, tanggal, revisi asal/tujuan, deskripsi, dampak BOM, pemeriksa, dan bukti verifikasi. Contoh: CHG-007, SCH-R02→R03, ganti konektor J1; PCB-R02 tetap; uji menunggu.</p>
<h4>Rumus &amp; prosedur</h4><p>Ajukan ID; simpan berkas sebelum/sesudah; perbarui skematik dan BOM; jalankan ERC/DRC; putuskan revisi PCB; rakit unit berlabel, verifikasi, lalu setujui/tolak. Rekonsiliasi: 2 unit × 3 resistor = 6; bila satu unit memakai 4, selisih +1 per unit. Tahan rilis hingga penyebab selesai. Jangan ubah revisi tanpa log.</p>
<h4>Contoh &amp; latihan</h4><p>UNO R3: ATmega328P, clock 16 MHz, logika 5 V; ini persyaratan rakitan, bukan bukti validasi rangkaian eksternal. Latihan: ubah R3 dari 10 kΩ ke 4,7 kΩ; catat revisi terdampak, jumlah BOM, uji ulang, dan bukti penerimaan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++, soldering, flux/ESD, teori komponen pasif, regulator switching/linier, desain PCB, atau EMI lanjut.</p>
<h4>Keterkaitan</h4><p>Meneruskan validasi Bab 20A dan menyediakan rekaman terkendali untuk kesiapan produksi pilot Bab 20C.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan dampak BOM; menamai berkas “final”; menguji satu revisi tetapi meluluskan revisi lain; menganggap ERC/DRC menggantikan uji fungsi perangkat keras.</p>
</details>
<details>
<summary><h3>C. Peta konektor, diagram blok sistem, dan panduan wiring</h3></summary>
<p><strong>Brief:</strong> Selaraskan tiga artefak agar pin dapat diverifikasi dan prototipe dirakit tanpa menebak.</p>
<h4>Tujuan</h4><p>Dokumentasikan koneksi sebelum produksi pilot: identitas konektor, arah sinyal, batas listrik, dan revisi konsisten.</p>
<h4>Poin bahasan</h4><ul>
<li>Catat kode konektor, pin, fungsi, arah, tegangan logika, batas arus, pin tak terpakai, dan revisi.</li>
<li>Diagramkan sumber daya → pengendali → beban; bedakan aliran daya/sinyal dan beri tegangan antarmuka.</li>
<li>Wiring: matikan daya, cocokkan label, sambungkan ground bersama, cek polaritas dan hubung singkat, lalu nyalakan.</li>
<li>UNO R3: 14 pin digital, 6 masukan analog, logika 5 V; rekomendasi 20 mA/I/O, bukan target operasi.</li>
<li>Sumber: Arduino® UNO R3 Official Datasheet, SKU A000066; Arduino® Mega 2560 Rev3 Official Datasheet, SKU A000067; KiCad 9.0 Official Documentation; Microchip ATmega328P Datasheet dan AVR042; praktik umum solderless breadboard.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Peta konektor mengaitkan pin fisik dengan fungsi; J1-1 = pin 1 konektor J1, GND = ground, VIN = masukan tegangan, IN/OUT = arah relatif terhadap modul. Diagram blok menunjukkan subsistem, bukan pin satu per satu. Strip daya breadboard mungkin terputus di tengah; cek kontinuitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Anggaran arus: I<sub>total</sub> = jumlah arus beban. Tiga beban × 6 mA = 18 mA; di bawah rekomendasi 20 mA hanya bila pada satu pin. Periksa pula batas sumber. Cocokkan tabel koneksi dengan diagram, lalu uji kontinuitas tanpa daya. Breadboard: kawat inti tunggal 22–26 AWG; resistansi kontak klip 5–50 mΩ, kapasitansi parasitik antar-strip beberapa pF.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor 3 kabel ke UNO R3: VCC→5 V, GND→GND, OUT→A0. Tandai A0 sebagai masukan analog; ukur OUT terhadap GND sebelum menyambungkan dan pastikan dalam rentang masukan. Diagramkan sensor→UNO→keluaran; minta pemeriksa menelusuri 3 sambungan dari tabel tanpa bantuan lisan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering, flux, ESD (Buku 34), teori komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB dan EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Menerjemahkan validasi Bab 20B menjadi dokumen rakit dan pemeriksaan pilot; Bab 20D memakai peta koneksi untuk checklist kesiapan produksi.</p>
<h4>Kesalahan umum</h4><p>Jangan samakan nomor pin Arduino dengan kaki mikrokontroler, anggap rail breadboard selalu utuh, hilangkan referensi ground, atau abaikan revisi. Mega 2560 memakai I2C pin 20 (SDA) dan 21 (SCL), bukan pin A4/A5 seperti pada UNO R3.</p>
</details>
<details>
<summary><h3>D. Prosedur burn-in uji ketahanan jangka pendek dan pemantauan suhu komponen</h3></summary>
<p><strong>Brief:</strong> Jalankan uji berulang tercatat untuk mendeteksi gangguan dini dan pemanasan abnormal; ambang penyaringan proyek bukan batas suhu pabrikan.</p>
<h4>Tujuan</h4><p>Memastikan prototipe berfungsi selama uji jangka pendek, menemukan koneksi terputus-putus atau panas abnormal, dan meninjau hasil sebelum produksi pilot.</p>
<h4>Poin bahasan</h4><ul><li>Catat konfigurasi, revisi, catu, beban, suhu ruang, fungsi wajib; foto susunan.</li><li>Uji tanpa beban lalu dengan beban terukur. UNO R3: 20 mA/pin I/O rekomendasi batas arus DC, bukan sasaran; 40 mA/pin batas absolut.</li><li>Ukur suhu ruang dan titik tetap (regulator, mikrokontroler, konektor) dengan alat/cara sama; catat tegangan, arus, waktu, gejala.</li><li>Sumber: Arduino UNO R3 Official Datasheet; Microchip ATmega328P Datasheet; praktik solderless breadboard (22–26 AWG, resistansi kontak sekitar 5–50 mΩ/klip). Batas suhu: lembar data komponen terpasang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Burn-in ialah operasi prototipe terpantau selama durasi uji proyek, bukan sertifikasi umur pakai. T<sub>a</sub>: suhu ruang; T<sub>i</sub>: suhu titik komponen ke-i; ΔT<sub>i</sub> = T<sub>i</sub> − T<sub>a</sub>. Satuan: °C, V, A, menit.</p>
<h4>Rumus &amp; prosedur</h4><p>Protokol contoh: 60 menit, ukur tiap 10 menit pada menit 0, 10, 20, 30, 40, 50, 60. Jalankan fungsi dan beban representatif; rekam T<sub>a</sub>, T<sub>i</sub>, tegangan, arus, status. Contoh: 24°C ruang, regulator 43°C → ΔT=19°C. Hentikan jika ΔT≥20°C, titik ≥60°C, melampaui batas datasheet, atau fungsi gagal. Ambang 20°C/60°C ialah penyaringan internal, bukan spesifikasi Arduino. Putus daya aman, simpan hasil, investigasi sebelum mengulang.</p>
<h4>Contoh &amp; latihan</h4><p>UNO R3, VIN 9 V (rentang rekomendasi 7–12 V). Menit 30: ruang 25°C, regulator 47°C → ΔT=22°C; hentikan pada ambang ΔT≥20°C. Latihan: buat tabel delapan waktu ukur prototipe berbeban; tandai pelampauan dan tindakan korektif tanpa mengubah konfigurasi saat uji.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman embedded/register C++, soldering/flux/ESD, teori komponen pasif, regulator switching/linier, PCB, atau EMI lanjut. Batas operasi resmi mengikuti datasheet.</p>
<h4>Keterkaitan</h4><p>Simpan konfigurasi dan hasil bersama dokumentasi revisi Bab 20C; gunakan hasil serta status lulus/gagal untuk checklist kesiapan produksi pilot Bab 20E.</p>
<h4>Kesalahan umum</h4><p>Menganggap 60 menit membuktikan keandalan jangka panjang; membandingkan suhu tanpa T<sub>a</sub>; memindah probe; meneruskan uji setelah ambang; atau menganggap 40 mA/pin sebagai arus kerja rekomendasi.</p>
</details>
<details>
<summary><h3>E. Gerbang persetujuan akhir: kriteria lulus dari prototipe menuju produksi pilot</h3></summary>
<p><strong>Brief:</strong> Ubah verifikasi menjadi keputusan terdokumentasi: lanjut ke pilot, revisi, atau hentikan.</p>
<h4>Tujuan</h4><p>Pastikan prototipe memenuhi persyaratan, dapat dirakit ulang secara konsisten, dan memiliki berkas produksi terlacak.</p>
<h4>Poin bahasan</h4><ul>
<li>Uji fungsi dan antarmuka minimal 10 siklus daya; catat hasil tiap siklus, tegangan catu, dan kondisi beban.</li>
<li>UNO R3: verifikasi logika 5 V dan desain I/O maksimum 20 mA per pin. Batas absolut 40 mA bukan arus kerja; catat pin, beban, dan hasil ukur.</li>
<li>Gunakan kawat inti tunggal 22–26 AWG pada breadboard. Sinyal &gt;5 MHz tidak lulus tanpa validasi khusus.</li>
<li>Bekukan revisi skematik/PCB; tutup pelanggaran ERC/DRC atau catat pengecualian beralasan. Cocokkan Gerber dan bor dengan revisi yang disetujui.</li>
<li>Sumber: Arduino UNO R3 Official Datasheet, SKU A000066; Microchip ATmega328P Datasheet; KiCad 9.0 Official Documentation; praktik breadboard solderless pada sumber bab.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Gerbang lulus adalah keputusan tertulis dengan kriteria terukur terpenuhi. V<sub>CC</sub>: tegangan catu; I<sub>IO</sub>: arus pin. Revisi mengendalikan identitas skematik, PCB, daftar komponen, dan laporan uji.</p>
<h4>Rumus &amp; prosedur</h4><p>Tingkat lulus = (uji lulus ÷ seluruh uji) × 100%. Tetapkan kriteria sebelum uji; catat unit, kondisi, hasil ukur, dan deviasi. Contoh: 10/10 = 100%; 9/10 = 90%, sehingga gagal jika syarat 100%. Setujui pilot setelah risiko terbuka memiliki pemilik dan tindakan tercatat.</p>
<h4>Contoh &amp; latihan</h4><p>UNO R3 lulus 10 siklus, tetapi satu pin memasok 25 mA. Gerbang belum lulus: hasil siklus tidak mengesahkan beban yang melampaui rekomendasi 20 mA. Revisi beban, ulangi uji, dan lampirkan laporan bertanggal.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman embedded/register C++ (Bidang 02), soldering/flux/ESD (Buku 34), komponen pasif (Buku 38), regulator switching/linier (Buku 39), atau desain PCB/EMI lanjut (Buku 35).</p>
<h4>Keterkaitan</h4><p>Gunakan verifikasi dan dokumentasi revisi Bab 20D sebagai masukan; teruskan keputusan serta tindakan ke penutup siap produksi.</p>
<h4>Kesalahan umum</h4><p>Menyetujui hanya karena prototipe menyala; mengabaikan hasil gagal; mencampur revisi berkas; atau memakai batas absolut pin sebagai rekomendasi operasi.</p>
</details>
</details>


<h2>Daftar Pustaka dan Sumber Primer</h2>
<ul>
  <li>Arduino S.r.l. (2026). <em>Arduino® UNO R3 Product Reference Manual / Datasheet (SKU A000066)</em>. https://docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf</li>
  <li>Arduino S.r.l. (2026). <em>Arduino® Mega 2560 Rev3 Product Reference Manual / Datasheet (SKU A000067)</em>. https://docs.arduino.cc/resources/datasheets/A000067-datasheet.pdf</li>
  <li>Arduino Documentation. <em>UNO Rev3 &amp; Mega 2560 Rev3 Hardware Documentation</em>. https://docs.arduino.cc/hardware/uno-rev3 | https://docs.arduino.cc/hardware/mega-2560/</li>
  <li>Microchip Technology Inc. <em>ATmega328P 8-bit AVR Microcontroller Datasheet</em> &amp; <em>Application Note AVR042</em>.</li>
  <li>KiCad Project (2025–2026). <em>Getting Started in KiCad 9.0</em>. https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html</li>
  <li>BusBoard Prototype Systems / standar industri <em>solderless breadboard</em> (22–26 AWG solid core, ~5–50 mΩ/klip, ≤5 MHz praktis).</li>
</ul>
