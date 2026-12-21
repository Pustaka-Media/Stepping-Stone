<h1>Beban yang Bertumpuk: Aturan Miner dan Kriteria Goodman-Gerber-Soderberg</h1>

<h2>Daftar Bab Buku 43</h2>

<p><strong>Batas Cakupan:</strong> Kombinasi tegangan rata-rata dan tegangan amplitudo pada satu siklus maupun blok bertingkat; kriteria Soderberg, Modified Goodman, parabola Gerber, Elips ASME, Morrow, Langer, SWT, Walker, serta adaptasi material rapuh dan tegangan geser; penerapan faktor konsentrasi tegangan lelah Kf dan Kfm; konversi tegangan ekivalen terbalik penuh; akumulasi kerusakan menurut aturan Palmgren-Miner, Miner elementer/Haibach, serta pendekatan kurva kerusakan Manson-Halford; dan studi kasus poros transmisi, baut pra-beban, serta pegas heliks. TIDAK mengulang penurunan faktor Marin (Buku 42), penurunan Kt/q (Buku 39), tekuk kolom (Buku 41), maupun mekanika retakan Paris/LEFM dan beban acak berbasis spektrum PSD (Buku 46).</p>

<details>
<summary><h2>Bab 1: Karakterisasi Siklus Tegangan Berfluktuasi dan Kuadran Tegangan Rata-Rata</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memisahkan tegangan amplitudo dari tegangan rata-rata pada pembebanan amplitudo konstan serta memetakan posisinya pada bidang Haigh.</p>
  <details>
  <summary><h3>A. Dekomposisi Tegangan Maksimum dan Minimum menjadi Rata-Rata dan Amplitudo</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pasangan tegangan puncak dan lembah menjadi komponen statik dan dinamik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan rata-rata, amplitudo, dan rentang dari riwayat beban sinusoidal tunggal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Identifikasi tegangan puncak dan lembah dalam satu periode stabil.</li>
    <li>Perbedaan komponen statik (midrange) dan komponen bolak-balik (alternating).</li>
    <li>Konvensi tanda bahwa amplitudo selalu bernilai non-negatif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_max dan sigma_min (MPa): tegangan maksimum dan minimum; sigma_m (MPa): tegangan rata-rata; sigma_a (MPa): amplitudo tegangan; Delta_sigma (MPa): rentang tegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sigma_m = (sigma_max + sigma_min)/2, sigma_a = |sigma_max - sigma_min|/2, dan Delta_sigma = sigma_max - sigma_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang tarik mengalami sigma_max = 280 MPa dan sigma_min = 40 MPa. Diperoleh sigma_m = 160,0 MPa, sigma_a = 120,0 MPa, dan Delta_sigma = 240,0 MPa. Latihan: hitung ulang untuk sigma_max = 190 MPa dan sigma_min = -70 MPa (kunci: sigma_m = 60,0 MPa; sigma_a = 130,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk siklus uniaksial amplitudo konstan tanpa variasi frekuensi; perhitungan batas lelah dasar tetap merujuk Buku 42.</p>
  <h4>Keterkaitan</h4><p>Prasyarat dari Buku 42 tentang siklus dasar S-N dan menjadi input langsung bagi seluruh kriteria Bab 2 hingga Bab 9. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  <h4>Kesalahan umum</h4><p>Menulis sigma_a sebagai bilangan negatif ketika tegangan minimum lebih besar dalam tanda tekan; amplitudo selalu absolut.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Tegangan R dan Rasio Amplitudo A sebagai Indeks Bentuk Siklus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rasio tak berdimensi R dan A dengan tiga rezim pembebanan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan pembebanan sebagai terbalik penuh, berdenyut, atau fluktuatif tarik berdasarkan nilai R dan A.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Definisi rasio tegangan R dan rasio amplitudo A.</li>
    <li>Kasus batas R = -1 (terbalik penuh), R = 0 (berdenyut tarik), dan R = 1 (statik murni).</li>
    <li>Konversi timbal balik antara (R, A) dan (sigma_m, sigma_a).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R (-): rasio sigma_min/sigma_max; A (-): rasio sigma_a/sigma_m; tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = sigma_min/sigma_max, A = sigma_a/sigma_m = (1 - R)/(1 + R), dan sigma_a = sigma_m*(1 - R)/(1 + R) untuk R != -1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: siklus dengan sigma_max = 240 MPa dan sigma_min = 60 MPa memberi R = 0,250 dan A = 0,600. Cek rasio langsung sigma_a/sigma_m = 90/150 = 0,600. Latihan: tentukan R untuk sigma_max = 120 MPa dan sigma_min = -120 MPa (kunci: R = -1,000; A tak hingga).</p>
  <h4>Batas Cakupan</h4><p>R tidak terdefinisi bila sigma_max = 0 (kompresi murni puncak nol); kasus tersebut dianalisis melalui nilai absolut atau Subbab 8A.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan hasil uji S-N standar (R = -1) pada Buku 42 dengan kondisi operasi nyata (R != -1) pada bab berikutnya. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Rezim Pembebanan Berdenyut Tarik, Fluktuatif Campuran, dan Statik Dominan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan karakter fisik setiap rasio siklus pada komponen struktural mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali jenis siklus beban dari komponen nyata seperti gigi roda gigi, pegas, dan batang penghubung.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Karakteristik gigi roda gigi satu arah (R = 0).</li>
    <li>Karakteristik pegas katup berpra-beban (0 < R < 1).</li>
    <li>Transisi dari kelelahan dominan ke luluh statik saat A mendekati nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rezim berdenyut tarik: sigma_min = 0, sehingga sigma_a = sigma_m = sigma_max/2; rezim beban statik dominan: A < 0,25.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila rasio A <= 0,25, lakukan verifikasi awal terhadap batas luluh Sy sebelum optimasi umur lelah karena mode kegagalan statik cenderung mendahului.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegas katup bekerja antara sigma_min = 210 MPa dan sigma_max = 390 MPa. Diperoleh sigma_m = 300,0 MPa, sigma_a = 90,0 MPa, R = 0,538, dan A = 0,300, sehingga masih perlu evaluasi lelah sekaligus luluh. Latihan: cek rasio A untuk baut berpra-beban 400 hingga 440 MPa (kunci: A = 0,048).</p>
  <h4>Batas Cakupan</h4><p>Belum menghitung faktor keamanan; fokus hanya pada pengenalan rezim tegangan dan prioritas pemeriksaan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani klasifikasi fisik komponen ke studi kasus pegas dan baut pada Bab 14. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Bidang Haigh (Diagram Tegangan Rata-Rata vs Amplitudo)</h3></summary>
  <p><strong>Catatan:</strong> Membaca sumbu koordinat, titik jangkar material, dan arti geometris setiap titik kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memplot titik operasi (sigma_m, sigma_a) serta titik batas Se, Sy, dan Sut secara akurat pada diagram Haigh.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sumbu horizontal sigma_m dan sumbu vertikal sigma_a.</li>
    <li>Penempatan batas daya tahan terkoreksi Se pada sumbu vertikal.</li>
    <li>Penempatan batas luluh Sy dan tarik ultimit Sut pada sumbu horizontal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Diagram Haigh: grafik dua dimensi dengan sumbu absis sigma_m (MPa) dan ordinat sigma_a (MPa); Se (MPa): batas daya tahan terkoreksi Marin dari Buku 42; Sy (MPa): kuat luluh tarik; Sut (MPa): kuat tarik ultimit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan skala sumbu seragam, plot (0, Se), (Sy, 0), (Sut, 0), lalu plot titik kerja P(sigma_m, sigma_a) dan tarik garis beban dari titik asal (0, 0) melalui P.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja AISI 1045 cold-drawn memiliki Sut = 630 MPa, Sy = 530 MPa, dan Se = 225 MPa. Titik operasi sigma_max = 300 MPa, sigma_min = 100 MPa dipetakan ke P(sigma_m = 200,0, sigma_a = 100,0) MPa. Kemiringan garis beban r = sigma_a/sigma_m = 0,50. Latihan: tentukan kemiringan r untuk P(150, 225) MPa (kunci: r = 1,50).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kuadran pertama (sigma_m >= 0); kuadran kedua (tekan) dibahas khusus pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi kanvas geometris bersama untuk Bab 2 (Soderberg), Bab 3 (Goodman), Bab 4 (Gerber), Bab 5 (ASME/Morrow), dan Bab 6 (Langer). <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 3 & 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Arti Kemiringan Garis Beban r dan Kondisi Pembebanan Proporsional</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan garis beban dari titik asal sah dipakai untuk mengukur faktor keamanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kemiringan garis beban dan membedakan skenario beban proporsional dari beban rata-rata konstan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persamaan garis beban proporsional sigma_a = r*sigma_m.</li>
    <li>Skenario beban rata-rata tetap dengan amplitudo meningkat.</li>
    <li>Skenario amplitudo tetap dengan tegangan rata-rata meningkat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>r = sigma_a/sigma_m (-): kemiringan garis beban; S_a dan S_m (MPa): koordinat titik potong garis beban dengan kurva batas kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pembebanan proporsional, skala beban n menaikkan (sigma_m, sigma_a) secara serentak menjadi (n*sigma_m, n*sigma_a) sampai menyentuh kurva batas pada (S_m, S_a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik P(120, 90) MPa memiliki kemiringan r = 0,750. Bila beban digandakan proporsional 1,6 kali, titik bergeser ke (192,0, 144,0) MPa dengan r tetap 0,750. Latihan: tentukan koordinat baru bila hanya sigma_a naik 50% (kunci: sigma_m = 120 MPa, sigma_a = 135 MPa, r = 1,125).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup lintasan beban non-proporsional multiasial yang menjadi cakupan buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penurunan faktor keamanan n_f pada Bab 7. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Konsistensi Input Batas Daya Tahan Se dari Buku 42</h3></summary>
  <p><strong>Catatan:</strong> Memastikan bahwa nilai Se yang dimasukkan ke diagram Haigh telah terkoreksi faktor Marin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi bahwa data material (Se, Sy, Sut) siap dipakai tanpa mencampur batas uji spesimen R.R. Moore dengan komponen nyata.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Perbedaan Se_prime spesimen uji dengan Se komponen terkoreksi.</li>
    <li>Pencatatan faktor keandalan, ukuran, dan permukaan sebelum plotting.</li>
    <li>Pemeriksaan satuan konsisten dalam MPa atau ksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Se_prime (MPa): batas daya tahan benda uji lentur berputar; Se = ka*kb*kc*kd*ke*Se_prime (MPa): batas daya tahan terkoreksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua koordinat pada diagram Haigh menggunakan satuan yang sama dan nilai Se telah melalui pengalian faktor Marin ka hingga ke sesuai Buku 42.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja dengan Sut = 700 MPa (Se_prime = 350 MPa) dan produk faktor Marin 0,62 menghasilkan Se = 217,0 MPa. Menggunakan 350 MPa secara keliru pada sumbu vertikal melebih-lebihkan batas lelah sebesar 61,3%. Latihan: hitung galat persen jika produk Marin 0,70 diabaikan (kunci: 42,9%).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan rumus faktor Marin ka hingga ke karena telah dituntaskan di Buku 42.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang pemeriksaan data sebelum memasuki Bab 2 hingga Bab 5. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai Se_prime mentah sebagai sumbu vertikal diagram Haigh sehingga faktor keamanan tampak aman secara semu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kriteria Soderberg dan Batas Luluh sebagai Acuan Konservatif</h2></summary>
<p><strong>Catatan:</strong> Menguraikan persamaan garis Soderberg yang menghubungkan Se dengan Sy sehingga mencegah luluh sekaligus kegagalan lelah dalam satu persamaan linear.</p>
  <details>
  <summary><h3>A. Persamaan Garis Soderberg pada Kuadran Pertama</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk normalisasi dan bentuk faktor keamanan garis Soderberg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis dan menerapkan persamaan Soderberg untuk mengevaluasi keamanan komponen baja.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk garis lurus dari (0, Se) ke (Sy, 0).</li>
    <li>Substitusi titik skala (n_f*sigma_m, n_f*sigma_a) untuk mencari faktor keamanan.</li>
    <li>Alasan mengapa Soderberg tidak pernah melampaui batas luluh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_f (-): faktor keamanan kelelahan Soderberg; Sy (MPa): kuat luluh tarik; Se (MPa): batas daya tahan terkoreksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_a/Se + sigma_m/Sy = 1/n_f, sehingga n_f = 1 / (sigma_a/Se + sigma_m/Sy).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja dengan Se = 220 MPa, Sy = 380 MPa memikul sigma_a = 95 MPa dan sigma_m = 110 MPa. Nilai sigma_a/Se + sigma_m/Sy = 0,7213, memberi n_f = 1,386. Latihan: hitung n_f bila sigma_m turun ke 60 MPa (kunci: n_f = 1,696).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk material liat di kuadran pertama (sigma_m >= 0); terlalu konservatif bagi desain ringan berbiaya ketat.</p>
  <h4>Keterkaitan</h4><p>Memakai titik plot Bab 1D dan menjadi pembanding paling konservatif terhadap Goodman pada Bab 3. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Geometris Mengapa Soderberg Selalu Berada di Bawah Garis Luluh</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan posisi relatif garis Soderberg terhadap garis Langer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa titik aman Soderberg selalu memenuhi sigma_a + sigma_m <= Sy.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kondisi tipikal Se < Sy pada baja rekayasa.</li>
    <li>Ketidaksamaan sigma_a/Se >= sigma_a/Sy untuk setiap sigma_a >= 0.</li>
    <li>Konsekuensi tanpa perlunya cek Langer terpisah pada Soderberg.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Garis Langer: sigma_a + sigma_m = Sy (MPa); kondisi fisik baja karbon dan paduan: Se < Sy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena Se < Sy, maka sigma_a/Sy + sigma_m/Sy <= sigma_a/Se + sigma_m/Sy <= 1, sehingga sigma_a + sigma_m <= Sy selalu terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Se = 200 MPa, Sy = 400 MPa, dan titik tepat pada garis Soderberg dengan sigma_m = 200 MPa, diperoleh sigma_a = 200*(1 - 200/400) = 100,0 MPa. Jumlah sigma_a + sigma_m = 300 MPa < 400 MPa (Sy). Latihan: uji untuk sigma_m = 320 MPa (kunci: sigma_a = 40 MPa, jumlah = 360 MPa < 400 MPa).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada material getas yang tidak memiliki kuat luluh yang tegas.</p>
  <h4>Keterkaitan</h4><p>Memberi dasar perbandingan geometris terhadap cek luluh siklus pertama pada Bab 6. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan Dimensi Minimum Batang Berbasis Kriteria Soderberg</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan Soderberg secara balik untuk menghitung luas penampang atau diameter minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung diameter poros atau luas batang tarik untuk mencapai target faktor keamanan Soderberg.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ekspresi tegangan dalam fungsi gaya aksial atau momen lentur.</li>
    <li>Isolasi parameter geometri penampang (A atau d^3).</li>
    <li>Pembulatan dimensi ke ukuran standar pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>F_a, F_m (N): gaya amplitudo dan rata-rata; M_a, M_m (N.mm): momen lentur amplitudo dan rata-rata; d (mm): diameter poros bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batang aksial: A_min = n_f*(F_a/Se + F_m/Sy). Untuk poros lentur bulat: d_min = [ (32*n_f/pi)*(M_a/Se + M_m/Sy) ]^(1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros lentur memikul M_a = 180 N.m (180.000 N.mm) dan M_m = 240 N.m (240.000 N.mm), Se = 210 MPa, Sy = 360 MPa, target n_f = 2,0. Nilai M_a/Se + M_m/Sy = 1.523,81 mm^3. Maka d_min = 31,43 mm, dibulatkan ke ukuran standar 32 mm. Latihan: hitung A_min batang tarik dengan F_a = 12 kN, F_m = 18 kN, n_f = 1,8 (kunci: A_min = 192,9 mm^2).</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan tidak ada konsentrasi tegangan (Kf = 1); integrasi Kf dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memakai bentuk aljabar Bab 2A untuk aplikasi desain praktis sebelum diperbandingkan dengan Goodman pada Bab 3. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Sensitivitas Faktor Keamanan Soderberg terhadap Variasi Se dan Sy</h3></summary>
  <p><strong>Catatan:</strong> Mengukur perubahan n_f akibat toleransi proses manufaktur atau perlakuan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar penurunan n_f ketika Se atau Sy turun akibat variasi kualitas material.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Turunan parsial n_f terhadap Se dan terhadap Sy.</li>
    <li>Identifikasi parameter dominan berdasarkan rasio sigma_a/Se vs sigma_m/Sy.</li>
    <li>Prioritas kendali mutu (finishing permukaan vs kekuatan luluh).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_term = sigma_a/Se (-); M_term = sigma_m/Sy (-); bobot sensitivitas relatif terhadap masing-masing suku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila S_term >> M_term, peningkatan Se (misalnya poles permukaan) paling efektif menaikkan n_f; bila M_term >> S_term, pemilihan material ber-Sy lebih tinggi lebih dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sigma_a = 100 MPa, sigma_m = 180 MPa, Se = 250 MPa, Sy = 360 MPa, maka S_term = 0,400 dan M_term = 0,500, dengan n_f awal = 1,111. Jika Sy naik 20% menjadi 432 MPa, n_f naik ke 1,224 (+10,2%). Latihan: hitung kenaikan n_f jika Se yang naik 20% (kunci: n_f = 1,200; +8,0%).</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas lokal linear berlaku di sekitar titik desain nominal.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan optimasi desain akhir pada Bab 19. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 3 & 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Kriteria Soderberg Tepat Dipilih dan Kapan Dinilai Terlalu Konservatif</h3></summary>
  <p><strong>Catatan:</strong> Panduan pemilihan berbasis risiko kegagalan dan regulasi keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan secara rasional apakah sebuah komponen kritis layak memakai Soderberg atau beralih ke Goodman/ASME.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Aplikasi berkonsekuensi katastropik (lifting lug, pengait kerekan, katup tekan).</li>
    <li>Penalti bobot dan biaya akibat ukuran penampang berlebih.</li>
    <li>Perbandingan historis standar industri yang beralih dari Soderberg ke Goodman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penalti massa (%): selisih relatif massa batang hasil desain Soderberg terhadap Goodman pada beban identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua desain poros lentur dengan panjang dan material sama, rasio massa m_Soderberg/m_Goodman = (d_Soderberg/d_Goodman)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan Se = 220 MPa, Sy = 350 MPa, Sut = 580 MPa, sigma_a = 80 MPa, sigma_m = 140 MPa, rasio beban Soderberg = 0,7636 dan Goodman = 0,6050. Rasio d^3 = 1,262, sehingga rasio massa poros bulat = 1,168 (+16,8% lebih berat). Latihan: bandingkan penalti massa untuk sigma_m = 40 MPa (kunci: sekitar +6,9%).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi biaya siklus hidup atau analisis keandalan probabilistik penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian Soderberg dan membuka pembahasan Goodman pada Bab 3. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kriteria Goodman yang Dimodifikasi untuk Material Liat</h2></summary>
<p><strong>Catatan:</strong> Menguraikan garis Goodman yang dimodifikasi dari Se ke Sut sebagai standar paling luas dalam perancangan elemen mesin di industri.</p>
  <details>
  <summary><h3>A. Persamaan Garis Modified Goodman dan Makna Fisik Sut</h3></summary>
  <p><strong>Catatan:</strong> Mengapa Sut dipakai sebagai titik jangkar horizontal alih-alih Sy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan Modified Goodman dan menghitung faktor keamanan kelelahannya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Garis lurus dari (0, Se) ke (Sut, 0).</li>
    <li>Perbedaan Goodman klasik dan Modified Goodman.</li>
    <li>Hubungan linear antara tegangan rata-rata tarik dan sisa kapasitas amplitudo.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_f (-): faktor keamanan Modified Goodman; Sut (MPa): kuat tarik ultimit; Se (MPa): batas daya tahan terkoreksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_a/Se + sigma_m/Sut = 1/n_f, sehingga n_f = 1 / (sigma_a/Se + sigma_m/Sut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja AISI 1045 (Sut = 600 MPa, Se = 240 MPa) memikul sigma_a = 100 MPa dan sigma_m = 120 MPa. Diperoleh sigma_a/Se + sigma_m/Sut = 0,6167, maka n_f = 1,622. Latihan: hitung n_f bila Se = 200 MPa (kunci: n_f = 1,429).</p>
  <h4>Batas Cakupan</h4><p>Modified Goodman wajib dipasangkan dengan pemeriksaan luluh Langer (Bab 6) karena garisnya dapat memotong di atas Sy.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembanding dari Soderberg Bab 2 dan menuju perhitungan dimensi serta persilangan garis luluh pada subbab berikutnya. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Titik Potong Modifikasi Goodman dengan Garis Luluh Langer</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas tepat saat kegagalan berpindah dari kelelahan menuju luluh statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat titik potong (S_m,crit, S_a,crit) antara garis Goodman dan garis Langer.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sistem dua persamaan linear dua variabel.</li>
    <li>Penentuan kemiringan batas r_crit = S_a,crit / S_m,crit.</li>
    <li>Interpretasi visual wilayah dominasi lelah vs wilayah dominasi luluh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_m,crit, S_a,crit (MPa): koordinat titik potong; r_crit (-): kemiringan garis beban kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan sigma_a/Se + sigma_m/Sut = 1 bersama sigma_a + sigma_m = Sy untuk memperoleh S_m,crit = (Sy - Se)*Sut / (Sut - Se) dan S_a,crit = Sy - S_m,crit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja dengan Sut = 600 MPa, Sy = 360 MPa, Se = 240 MPa memberi S_m,crit = (360-240)*600/(600-240) = 200,0 MPa dan S_a,crit = 160,0 MPa. Kemiringan batas r_crit = 0,80. Jika r < 0,80 maka luluh mengendalikan desain. Latihan: cari titik potong untuk Sut = 800, Sy = 550, Se = 300 MPa (kunci: S_m,crit = 400 MPa, S_a,crit = 150 MPa).</p>
  <h4>Batas Cakupan</h4><p>Hanya valid bila Se < Sy < Sut.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 6 mengenai verifikasi luluh siklus pertama. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Desain Cepat Diameter Poros dan Luas Penampang dengan Modified Goodman</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan Goodman menjadi rumus ukuran minimum siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan dimensi penampang komponen untuk target umur tak terbatas pada n_f tertentu.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penerapan untuk gaya aksial berfluktuasi.</li>
    <li>Penerapan untuk lentur berfluktuasi tanpa torsi.</li>
    <li>Pengecekan ulang dimensi akhir terhadap batas luluh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>d_min (mm): diameter minimum poros bulat; A_min (mm^2): luas penampang minimum batang aksial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Poros lentur: d_min = [ (32*n_f/pi)*(M_a/Se + M_m/Sut) ]^(1/3). Batang aksial: A_min = n_f*(F_a/Se + F_m/Sut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros lentur memikul M_a = 150 N.m dan M_m = 250 N.m dengan Se = 230 MPa, Sut = 620 MPa, target n_f = 1,8. Diperoleh M_a/Se + M_m/Sut = 1.055,40 mm^3, sehingga d_min = 26,85 mm (pilih 28 mm). Cek sigma_max pada d = 28 mm: 185,6 MPa. Latihan: hitung A_min untuk F_a = 20 kN, F_m = 30 kN, n_f = 1,5 (kunci: A_min = 203,0 mm^2).</p>
  <h4>Batas Cakupan</h4><p>Khusus beban uniaksial tunggal tanpa konsentrasi tegangan; kombinasi lentur-torsi dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 2C dengan kriteria yang lebih ekonomis secara bobot. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Wilayah Aman dan Tidak Aman pada Diagram Goodman Berskala</h3></summary>
  <p><strong>Catatan:</strong> Melakukan uji visual serta aljabar untuk beberapa kondisi operasi dalam satu komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kumpulan titik beban operasi dan mengidentifikasi titik yang melanggar selubung Goodman.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Aturan batas sigma_a/Se + sigma_m/Sut <= 1.</li>
    <li>Pengaruh penambahan beban statik tambahan terhadap pergeseran titik kerja ke kanan.</li>
    <li>Identifikasi titik kerja kritis di antara beberapa mode operasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks utilisasi U_G = sigma_a/Se + sigma_m/Sut (-); aman bila U_G <= 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung U_G untuk setiap kondisi beban i; titik dengan nilai U_G terbesar merupakan kondisi operasi penentu (governing load case).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan Se = 240 MPa dan Sut = 640 MPa, evaluasi Titik 1 (sigma_m=120, sigma_a=120) memberi U_G = 0,688 (aman), Titik 2 (200, 140) memberi U_G = 0,896 (aman, kritis), dan Titik 3 (280, 150) memberi U_G = 1,062 (gagal). Latihan: tentukan batas sigma_a maksimum pada sigma_m = 280 MPa agar U_G = 1 (kunci: 135,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan urutan terjadinya beban ketika ketiga kondisi muncul bergantian; dibahas pada Bab 15 hingga 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar praktis bagi evaluasi spektrum bertingkat di paruh kedua buku. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 3 & 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Goodman untuk Material Baja Kekuatan Tinggi dan Batas Keamanan Konservatifnya</h3></summary>
  <p><strong>Catatan:</strong> Menguji tingkat konservatisme garis Goodman ketika membandingkannya dengan data uji baja paduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa garis Goodman tetap populer walaupun secara statistik lebih konservatif daripada Gerber pada baja liat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Posisi data uji baja paduan liat di atas garis Goodman.</li>
    <li>Alasan keamanan akibat sebaran (scatter) data lelah eksperimental.</li>
    <li>Risiko pada material berkekerasan sangat tinggi atau sensitif takik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Deviasi konservatisme: selisih relatif prediksi kekuatan amplitudo Goodman terhadap kurva rata-rata uji Gerber pada sigma_m yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sigma_a,Goodman = Se*(1 - sigma_m/Sut) terhadap sigma_a,Gerber = Se*(1 - (sigma_m/Sut)^2) pada nilai rasio x = sigma_m/Sut yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x = sigma_m/Sut = 0,40 dengan Se = 250 MPa, Goodman membatasi amplitudo pada 150,0 MPa sedangkan Gerber membolehkan 210,0 MPa (selisih 60,0 MPa atau 40,0% lebih tinggi). Latihan: hitung selisih persen pada x = 0,50 (kunci: +50,0%).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan bersifat deterministik; distribusi probabilitas kegagalan dirujuk ke studi keandalan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Langsung membuka pembahasan parabola Gerber pada Bab 4. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>F. Catatan Kritis: Kapan Modified Goodman Tidak Boleh Dipakai Sendiri</h3></summary>
  <p><strong>Catatan:</strong> Daftar cek kegagalan batas validitas garis Goodman pada kasus khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali situasi ketika Modified Goodman harus ditambah atau diganti dengan kriteria lain.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kondisi sigma_m tinggi yang melewati garis Langer.</li>
    <li>Komponen dengan beban tekan murni (sigma_m < 0).</li>
    <li>Kasus suhu tinggi di mana rangkak (creep) mulai mendominasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Suhu batas rangkak baja karbon umumnya mulai signifikan di atas sekitar 0,3 hingga 0,4 kali suhu leleh absolut (Kelvin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib lakukan dua cek paralel: (1) n_f Goodman dan (2) n_y Langer. Ambil n_min = min(n_f, n_y) sebagai faktor keamanan akhir komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja dengan Sut = 700 MPa, Sy = 400 MPa, Se = 280 MPa memikul sigma_m = 350 MPa dan sigma_a = 80 MPa. Goodman memberi n_f = 1,273 (tampak aman), tetapi Langer memberi n_y = 0,930 (luluh terjadi lebih dulu!). Latihan: tentukan sigma_m maksimum agar tidak luluh pada sigma_a = 80 MPa dengan n_y = 1,2 (kunci: sigma_m = 253,3 MPa).</p>
  <h4>Batas Cakupan</h4><p>Efek rangkak suhu tinggi di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan wajib Bab 3 ke Bab 6 (Langer) dan Bab 8 (kuadran tekan). <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan komponen aman hanya berdasarkan n_f Goodman tanpa menghitung faktor keamanan luluh siklus pertama n_y.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Parabola Gerber dan Hubungannya dengan Data Uji Eksperimental</h2></summary>
<p><strong>Catatan:</strong> Menguraikan kurva kuadratik Gerber yang mengikuti kecenderungan rata-rata data eksperimen material liat pada tegangan rata-rata tarik.</p>
  <details>
  <summary><h3>A. Persamaan Parabola Gerber dan Turunan Kuadratik Faktor Keamanan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bentuk implisit serta solusi eksplisit akar positif untuk n_f Gerber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung faktor keamanan parabola Gerber tanpa kesalahan tanda akar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persamaan garis lengkung sigma_a/Se + (sigma_m/Sut)^2 = 1.</li>
    <li>Substitusi beban proporsional (n_f*sigma_m, n_f*sigma_a).</li>
    <li>Penyelesaian persamaan kuadrat dalam n_f.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_f (-): faktor keamanan Gerber; koefisien kuadrat B = sigma_a/Se dan A = (sigma_m/Sut)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan kuadrat: (sigma_m/Sut)^2 * n_f^2 + (sigma_a/Se) * n_f - 1 = 0. Solusi positif: n_f = 0,5 * (Sut/sigma_m)^2 * (sigma_a/Se) * [ -1 + sqrt(1 + (2*sigma_m*Se/(Sut*sigma_a))^2) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Sut = 600 MPa, Se = 240 MPa) memikul sigma_a = 100 MPa dan sigma_m = 120 MPa. Diperoleh A = (120/600)^2 = 0,0400, B = 100/240 = 0,4167. Akar positif 0,04*n^2 + 0,4167*n - 1 = 0 adalah n_f = 2,012. Bandingkan dengan Goodman: 1,622. Latihan: hitung n_f Gerber bila sigma_m = 180 MPa (kunci: n_f = 1,743).</p>
  <h4>Batas Cakupan</h4><p>Valid pada sigma_m >= 0; karena suku sigma_m dikuadratkan, jangan langsung memasukkan sigma_m negatif tanpa kajian Bab 8.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembanding dari Modified Goodman Bab 3 ke kurva non-linear. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Kecocokan Kurva Gerber terhadap Sekumpulan Data Uji Baja Liat</h3></summary>
  <p><strong>Catatan:</strong> Membahas alasan statistik mengapa Gerber menggambarkan nilai median (50%), bukan batas bawah aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan makna kurva median Gerber dari kurva desain konservatif Goodman.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sebaran data eksperimen baja liat di sekitar parabola Gerber.</li>
    <li>Implikasi probabilitas gagal 50% bila memakai Gerber tanpa faktor keamanan memadai.</li>
    <li>Kapan desain berbasis rata-rata dapat diterima (analisis kegagalan forensik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kurva median: batas yang dilewati kira-kira separuh populasi spesimen uji pada kondisi tegangan serupa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan deviasi terhadap data uji (sigma_m,i, sigma_a,i), hitung residu e_i = sigma_a,i/Se + (sigma_m,i/Sut)^2 - 1; residu mendekati nol menandakan kecocokan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga sampel uji baja (Se = 250 MPa, Sut = 600 MPa) gagal pada (150, 230), (150, 218), dan (150, 242) MPa. Prediksi Gerber pada sigma_m = 150 MPa adalah 234,38 MPa (rata-rata sampel = 230 MPa, galat hanya -4,38 MPa). Prediksi Goodman hanya 187,50 MPa (seluruh sampel gagal jauh di atas garis). Latihan: hitung residu e pada titik (150, 218) (kunci: e = -0,0655).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis statistik Weibull atau kurva P-S-N untuk keandalan tinggi 99,9%.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konteks statistik di balik pemilihan faktor keamanan pada Bab 7. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Batas Potong Parabola Gerber dengan Garis Luluh Langer</h3></summary>
  <p><strong>Catatan:</strong> Menemukan wilayah kecil tegangan rata-rata tinggi tempat garis Langer memotong di bawah parabola Gerber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat titik potong Gerber dengan Langer dan memastikan keamanan statik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persamaan gabungan sigma_a/Se + (sigma_m/Sut)^2 = 1 dan sigma_a + sigma_m = Sy.</li>
    <li>Pengurangan aljabar menjadi persamaan kuadrat dalam sigma_m.</li>
    <li>Perbandingan lebar zona potong Langer pada Gerber dibanding Goodman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_m,G (MPa): tegangan rata-rata di titik potong Gerber-Langer; r_G (-): kemiringan garis beban kritis Gerber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi sigma_a = Sy - sigma_m ke persamaan Gerber menghasilkan (1/Sut^2)*sigma_m^2 - (1/Se)*sigma_m + (Sy/Se - 1) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja Sut = 600 MPa, Sy = 360 MPa, Se = 240 MPa. Persamaan menjadi sigma_m^2/360000 - sigma_m/240 + 0,5 = 0. Dikalikan 360.000: sigma_m^2 - 1500*sigma_m + 180000 = 0. Akar kecil yang berada di bawah Sy adalah S_m,G = 131,53 MPa, sehingga S_a,G = 228,47 MPa. Latihan: hitung r_G pada titik tersebut (kunci: r_G = 1,75).</p>
  <h4>Batas Cakupan</h4><p>Wilayah potong Gerber dengan Langer jauh lebih lebar dibanding Goodman, sehingga pengecekan luluh menjadi mutlak.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke prosedur ganda pada Bab 6. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Desain Dimensi Komponen Menggunakan Persamaan Gerber</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan ukuran penampang minimum pada pembebanan kombinasi tarik atau lentur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan faktor keamanan target n_f ke persamaan Gerber untuk menghitung diameter poros bulat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pemetaan M_a dan M_m ke bentuk persamaan kubik dalam d^3.</li>
    <li>Penggunaan faktor koreksi n_f*M_a dan n_f*M_m.</li>
    <li>Verifikasi silang dengan n_y Langer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>C_a = 32*n_f*M_a / (pi*Se) dan C_m = 32*n_f*M_m / (pi*Sut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan menjadi (C_m/d^3)^2 + (C_a/d^3) = 1. Tetapkan Z = d^3, maka Z = 0,5*(C_a + sqrt(C_a^2 + 4*C_m^2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: M_a = 150 N.m, M_m = 250 N.m, Se = 230 MPa, Sut = 620 MPa, n_f = 1,8. Diperoleh C_a = 11.957,4 mm^3 dan C_m = 7.393,0 mm^3. Maka Z = 15.486,6 mm^3, sehingga d_min = 24,93 mm. Latihan: bandingkan dengan d_min Goodman Bab 3C (kunci: Gerber lebih ramping sekitar 1,92 mm).</p>
  <h4>Batas Cakupan</h4><p>Untuk desain industri umum tanpa uji komponen khusus, pastikan n_f Gerber lebih tinggi daripada n_f Goodman untuk mengimbangi sifat mediannya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rumus desain penampang dari Bab 2C dan 3C. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>E. Ketidaksesuaian Gerber untuk Material Rapuh dan Tegangan Rata-Rata Tekan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas fisik dan matematis parabola Gerber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua jebakan utama jika persamaan Gerber diterapkan di luar wilayah validnya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sifat simetris parabola yang keliru memprediksi penurunan batas lelah pada sigma_m tekan.</li>
    <li>Material rapuh yang lebih cocok pada model linear/modifikasi Goodman atau Smith-Watson-Topper.</li>
    <li>Mengapa Gerber jarang tercantum pada kode desain struktural konservatif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Simetri kuadratik: (-sigma_m/Sut)^2 = (+sigma_m/Sut)^2, bertentangan dengan bukti fisik bahwa tekan menghambat bukaan retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi penerapan persamaan Gerber secara ketat pada domain 0 <= sigma_m <= Sy untuk logam liat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sigma_m = -200 MPa dimasukkan secara mentah ke rumus Gerber (Sut = 600 MPa, Se = 240 MPa), prediksi amplitudo batas turun menjadi 213,3 MPa, padahal secara eksperimental baja justru sanggup menahan minimal 240 MPa. Latihan: sebutkan batas bawah amplitudo konservatif di kuadran tekan (kunci: sigma_a = Se = 240 MPa).</p>
  <h4>Batas Cakupan</h4><p>Model khusus kuadran tekan dibahas lebih dalam pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke kriteria alternatif Bab 5 (ASME dan Morrow). <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 3 & 9, Wiley.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tegangan rata-rata tekan bertanda negatif ke suku kuadrat parabola Gerber sehingga menghasilkan prediksi batas lelah yang keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kriteria Elips ASME dan Koreksi Morrow untuk Kelelahan Logam</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan dua kurva non-linear populer: Elips ASME untuk perancangan poros resmi dan koreksi Morrow berbasis kekuatan patah sejati.</p>
  <details>
  <summary><h3>A. Persamaan Elips ASME dan Faktor Keamanan Poros</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kurva elips seperempat lingkaran yang menghubungkan Se dengan Sy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan Elips ASME untuk komponen poros liat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persamaan (sigma_a/Se)^2 + (sigma_m/Sy)^2 = 1.</li>
    <li>Karakter kombinasi antara kecocokan eksperimen dan jaminan anti-luluh.</li>
    <li>Sejarah adopsi dalam kode ANSI/ASME B106.1M.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_f (-): faktor keamanan Elips ASME; Se (MPa): batas daya tahan terkoreksi; Sy (MPa): kuat luluh tarik.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_f = 1 / sqrt( (sigma_a/Se)^2 + (sigma_m/Sy)^2 ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Se = 220 MPa, Sy = 380 MPa) memikul sigma_a = 95 MPa dan sigma_m = 110 MPa. Nilai (95/220)^2 + (110/380)^2 = 0,2703, memberi n_f = 1,924. Bandingkan dengan Soderberg Bab 2A (1,386). Latihan: hitung n_f Elips ASME jika sigma_m = 190 MPa (kunci: n_f = 1,514).</p>
  <h4>Batas Cakupan</h4><p>Menjamin tidak terjadi luluh hanya jika garis beban melalui titik nol dan Se < Sy; pada tegangan rata-rata sangat tinggi kurva berimpit dekat Sy.</p>
  <h4>Keterkaitan</h4><p>Memosisikan Elips ASME di antara Soderberg (Bab 2) dan Gerber (Bab 4). <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Posisi Relatif Elips ASME terhadap Garis Langer dan Soderberg</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkungan kuadran pertama elips terhadap segitiga aman Soderberg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa Elips ASME selalu lebih longgar daripada Soderberg namun selalu aman terhadap luluh.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ketidaksamaan sqrt(x^2 + y^2) <= x + y untuk x, y >= 0.</li>
    <li>Verifikasi titik pada Elips ASME terhadap garis sigma_a + sigma_m = Sy.</li>
    <li>Pengecualian geometris bila Se mendekati atau melampaui Sy.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Variabel ternormalisasi x = sigma_a/Se dan y = sigma_m/Sy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk x, y >= 0 dengan x^2 + y^2 = 1 dan Se < Sy, periksa apakah maksimum fungsi sigma_a + sigma_m = Se*x + Sy*y melampaui Sy menggunakan ketidaksamaan Cauchy-Schwarz: nilai maksimumnya adalah sqrt(Se^2 + Sy^2) > Sy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Se = 220 MPa dan Sy = 380 MPa, nilai maksimum sigma_a + sigma_m di sepanjang Elips ASME adalah 439,1 MPa (> 380 MPa). Jadi Elips ASME tetap memotong sedikit di atas garis Langer! Latihan: hitung titik potong pada sigma_m = 300 MPa (kunci: sigma_a ASME = 135,1 MPa vs Langer = 80,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Ini menjadi alasan wajibnya pengecekan luluh paralel ketika desain memakai Elips ASME pada A sangat rendah.</p>
  <h4>Keterkaitan</h4><p>Mempertegas kehati-hatian pembacaan Bab 5A dan langsung mengarah ke Bab 6. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Elips ASME otomatis bebas luluh seperti Soderberg hanya karena penyebut horizontalnya memakai Sy.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Morrow Berbasis Kekuatan Patah Sejati sigma_f_prime</h3></summary>
  <p><strong>Catatan:</strong> Mengganti Sut dengan koefisien kekuatan lelah/patah sejati pada persamaan garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan persamaan Morrow untuk baja paduan berkekuatan tinggi maupun sedang.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hubungan garis Morrow sigma_a/Se + sigma_m/sigma_f_prime = 1.</li>
    <li>Perkiraan sigma_f_prime sekitar Sut + 345 MPa untuk baja.</li>
    <li>Alasan mengapa Morrow lebih realistis untuk logam dengan keuletan tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_f_prime (MPa): koefisien kekuatan lelah sejati (mendekati tegangan patah sejati sigma_f).</p>
  <h4>Rumus &amp; prosedur</h4><p>n_f = 1 / ( sigma_a/Se + sigma_m/sigma_f_prime ). Untuk baja tanpa data uji tarik sejati, aproksimasi kasar sigma_f_prime ≈ Sut + 345 MPa (hanya valid sebagai estimasi awal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Sut = 600 MPa, estimasi sigma_f_prime = 945 MPa, Se = 240 MPa) memikul sigma_a = 100 MPa dan sigma_m = 120 MPa. Diperoleh n_f Morrow = 1,839, sedikit lebih longgar dibanding Modified Goodman (1,622). Latihan: hitung n_f Morrow jika sigma_f_prime terukur = 900 MPa (kunci: n_f = 1,818).</p>
  <h4>Batas Cakupan</h4><p>Jangan memakai aproksimasi +345 MPa untuk paduan aluminium, titanium, atau baja sangat getas.</p>
  <h4>Keterkaitan</h4><p>Mengenalkan parameter regangan-umur yang lebih mendalam pada mata kuliah atau buku kelelahan lanjut. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Empat Model untuk Baja Paduan Standar</h3></summary>
  <p><strong>Catatan:</strong> Merangkum angka faktor keamanan dari Soderberg, Goodman, ASME-Elliptic, Gerber, dan Morrow pada satu titik uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan keempat hingga kelima kriteria dari paling konservatif hingga paling longgar pada kasus numerik tunggal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kalkulasi paralel satu set beban dan material.</li>
    <li>Interpretasi visual rentang faktor keamanan.</li>
    <li>Pemilihan model berdasarkan ketersediaan data material.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Urutan tipikal pada R sedang: Soderberg <= Goodman <= ASME-Elliptic/Morrow <= Gerber (tergantung rasio r dan rasio Sy/Sut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan kelima rumus pada (Se, Sy, Sut, sigma_f_prime, sigma_m, sigma_a) identik dan susun peringkat n_f beserta n_y Langer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja AISI 4140 (Sut = 1000 MPa, Sy = 655 MPa, Se = 350 MPa, sigma_f_prime = 1345 MPa) dengan sigma_a = 150 MPa, sigma_m = 200 MPa. Soderberg: 1,363; Goodman: 1,591; ASME-Elliptic: 1,900; Morrow: 1,732; Gerber: 1,971. Latihan: cek n_y Langer (kunci: n_y = 1,871).</p>
  <h4>Batas Cakupan</h4><p>Peringkat ASME-Elliptic terhadap Morrow dapat bertukar jika rasio Sy/Sut jauh berbeda.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan matriks perbandingan grafis dan keputusan desain pada Bab 7. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>E. Desain Penampang Poros Bulat Menggunakan Rumus Tertutup Elips ASME</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk eksplisit diameter poros untuk pembebanan lentur berfluktuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung diameter minimum poros bulat dengan Elips ASME.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Substitusi tegangan lentur 32M/(pi*d^3).</li>
    <li>Isolasi d^3 dengan akar kuadrat jumlah kuadrat.</li>
    <li>Pembulatan ke ukuran katalog bantalan terdekat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>d_min (mm): diameter minimum poros bulat; M_a, M_m (N.mm): momen lentur amplitudo dan rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>d_min = [ (32*n_f/pi) * sqrt( (M_a/Se)^2 + (M_m/Sy)^2 ) ]^(1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: M_a = 180 N.m, M_m = 240 N.m, Se = 210 MPa, Sy = 360 MPa, n_f = 2,0. Nilai sqrt((180000/210)^2+(240000/360)^2) = 1.085,9 mm^3, memberi d_min = 28,07 mm (pilih 28 mm). Bandingkan Soderberg Bab 2C (32 mm). Latihan: hitung pengurangan berat relatif 28 mm vs 32 mm (kunci: -23,4%).</p>
  <h4>Batas Cakupan</h4><p>Hanya lentur murni tanpa torsi dan tanpa Kf; poros dengan torsi tetap dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok kriteria utama sebelum masuk ke analisis luluh siklus pertama di Bab 6. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pemeriksaan Luluh Siklus Pertama dengan Garis Langer</h2></summary>
<p><strong>Catatan:</strong> Menjadikan pemeriksaan luluh statik sebagai gerbang keselamatan paralel pada setiap titik desain kelelahan.</p>
  <details>
  <summary><h3>A. Persamaan Garis Langer dan Faktor Keamanan Luluh n_y</h3></summary>
  <p><strong>Catatan:</strong> Mencegah deformasi permanen pada siklus beban pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan luluh siklus pertama dari komponen tegangan rata-rata dan amplitudo.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tegangan puncak sigma_max = sigma_m + sigma_a.</li>
    <li>Persamaan garis lurus dari (0, Sy) ke (Sy, 0).</li>
    <li>Aturan paralel n_akhir = min(n_f, n_y).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_y (-): faktor keamanan luluh siklus pertama; Sy (MPa): kuat luluh tarik.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_y = Sy / (sigma_a + sigma_m) untuk sigma_m >= 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja (Sy = 420 MPa) bekerja dengan sigma_m = 240 MPa dan sigma_a = 110 MPa. Diperoleh n_y = 420 / (240 + 110) = 1,200. Bila beban puncak berpotensi naik 25%, luluh akan terjadi seketika pada siklus pertama. Latihan: hitung sigma_a maksimum jika sigma_m = 240 MPa dan n_y minimum = 1,5 (kunci: sigma_a = 40,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas luluh uniaksial tarik; kondisi multiaksial memakai von Mises ekivalen (Bab 13).</p>
  <h4>Keterkaitan</h4><p>Melengkapi setiap perhitungan Goodman (Bab 3), Gerber (Bab 4), dan ASME (Bab 5). <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Peta Dualitas Kegagalan: Wilayah Lelah vs Wilayah Luluh</h3></summary>
  <p><strong>Catatan:</strong> Membagi bidang Haigh menjadi dua zona mode kegagalan dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan mode kegagalan yang akan terjadi lebih dahulu bila beban dinaikkan proporsional.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Garis batas kemiringan r_crit dari titik asal ke perpotongan kurva.</li>
    <li>Ciri visual titik kerja di kiri-atas vs kanan-bawah r_crit.</li>
    <li>Dampak fisik masing-masing mode kegagalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>r_crit (-): kemiringan kritis garis beban tempat n_f = n_y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila r = sigma_a/sigma_m > r_crit, maka n_f < n_y (kelelahan mengendalikan); bila r < r_crit, maka n_y < n_f (luluh mengendalikan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan Goodman (Sut = 640 MPa, Sy = 400 MPa, Se = 250 MPa), titik potong S_m,crit = (400-250)*640/(640-250) = 246,2 MPa, S_a,crit = 153,8 MPa, sehingga r_crit = 0,625. Titik P(300, 80) memiliki r = 0,267 < 0,625, jadi luluh mendahului lelah. Latihan: uji titik Q(150, 180) (kunci: r = 1,200, kelelahan mendahului luluh).</p>
  <h4>Batas Cakupan</h4><p>Asumsi batas luluh tegas tanpa pengerasan regangan siklik.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan klasifikasi otomatis dalam algoritma pemilihan kriteria di Bab 7. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Peran Kekuatan Luluh Lokal pada Takik Tajam dan Reduksi Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan luluh lokal kecil pada dasar takik diperbolehkan dibanding luluh penampang penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan luluh mikro terlokalisasi dengan luluh global yang merusak fungsi komponen.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penerapan Kf pada tegangan amplitudo dibanding tegangan rata-rata.</li>
    <li>Pendekatan konservatif (Kf pada keduanya) vs pendekatan luluh lokal.</li>
    <li>Redistribusi tegangan sisa tekan pasca-luluh awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kf (-): faktor konsentrasi tegangan lelah (diambil dari Buku 39); Kfm (-): faktor untuk komponen rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan Dowling/Shigley untuk material liat: bila Kf*(sigma_a + sigma_m) <= Sy, maka Kfm = Kf. Bila melampaui Sy tetapi Kf*sigma_a < Sy, gunakan Kfm = (Sy - Kf*sigma_a)/sigma_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang bertakik (Sy = 450 MPa, Kf = 1,8) mengalami sigma_a,nom = 100 MPa dan sigma_m,nom = 180 MPa. Cek 1,8*(100+180) = 504 MPa > 450 MPa. Maka Kfm = (450 - 180)/180 = 1,500 (turun dari 1,8 akibat luluh lokal). Latihan: hitung Kfm jika sigma_a,nom = 80 MPa dan sigma_m,nom = 200 MPa (kunci: Kfm = 1,53).</p>
  <h4>Batas Cakupan</h4><p>Khusus material liat yang mampu mengalami redistribusi plastis; pada material rapuh gunakan Kf penuh.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pendalaman Bab 10 mengenai penerapan Kf pada beban berfluktuasi. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Deformasi Plastis akibat Beban Puncak Sesaat (Overload)</h3></summary>
  <p><strong>Catatan:</strong> Menilai konsekuensi satu kali kejutan beban tinggi terhadap status luluh komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung margin keamanan terhadap kejadian overload operasi 20% hingga 50%.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konsep faktor beban dinamis sesaat.</li>
    <li>Pergeseran titik kerja sementara di atas garis Langer.</li>
    <li>Keputusan penggantian komponen pasca-overload.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>k_ov (-): pengali beban puncak sesaat; sigma_ov = k_ov*(sigma_m + sigma_a) (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek n_y,ov = Sy / sigma_ov. Bila n_y,ov < 1, komponen berisiko mengalami deformasi permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen (Sy = 380 MPa) beroperasi pada sigma_m = 170 MPa dan sigma_a = 100 MPa (n_y normal = 1,407). Jika terjadi overload k_ov = 1,35, tegangan puncak melonjak ke 364,5 MPa dan n_y,ov turun ke 1,043 (masih aman tipis). Latihan: pada k_ov berapa luluh tepat dimulai? (kunci: k_ov = 1,407).</p>
  <h4>Batas Cakupan</h4><p>Belum memodelkan efek perlambatan retak akibat tegangan sisa tekan pasca-overload (dibahas singkat di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas luluh dengan analisis kerusakan akibat lonjakan beban di Bab 17. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 3 & 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Terpadu Pra-Desain untuk Beban Statik dan Siklik</h3></summary>
  <p><strong>Catatan:</strong> Alur keputusan lima langkah sebelum mengunci ukuran akhir komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit mandiri lengkap untuk satu kondisi pembebanan amplitudo konstan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Input data material (Se, Sy, Sut) dan geometri.</li>
    <li>Klasifikasi rasio R dan A.</li>
    <li>Pengecekan paralel n_f dan n_y serta pemilihan nilai terkecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_design (-): faktor keamanan desain minimum yang ditetapkan spesifikasi proyek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terima desain hanya jika min(n_f, n_y) >= n_design dan toleransi dimensi telah memenuhi standar manufaktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target n_design = 1,60. Hasil kalkulasi memberi n_f Goodman = 1,85 dan n_y Langer = 1,48. Keputusan: TOLAK karena n_y < 1,60 walaupun n_f tampak aman. Solusi cepat: naikkan Sy material atau perbesar penampang minimal 1,081 kali untuk aksial. Latihan: tentukan rasio diameter minimum untuk poros lentur (kunci: d_baru/d_lama = 1,026).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk satu kondisi beban amplitudo konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi sebelum membandingkan seluruh garis beban secara geometris di Bab 7. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-11 s.d. 6-17), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Perbandingan Geometris Garis Beban dan Faktor Keamanan dari Titik Nol</h2></summary>
<p><strong>Catatan:</strong> Menguraikan cara membaca faktor keamanan secara geometris melalui tiga lintasan pembebanan berbeda pada diagram Haigh.</p>
  <details>
  <summary><h3>A. Skenario 1: Beban Proporsional (Garis Beban dari Titik Nol)</h3></summary>
  <p><strong>Catatan:</strong> Kasus paling umum ketika beban rata-rata dan amplitudo berasal dari sumber gaya yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan n_f dengan mempertahankan rasio r = sigma_a/sigma_m konstan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rasio jarak geometris OP_batas / OP.</li>
    <li>Titik potong S_a = n_f*sigma_a dan S_m = n_f*sigma_m.</li>
    <li>Aplikasi pada katup bertekanan 0 hingga P_max.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>OP: panjang vektor dari (0,0) ke titik kerja (sigma_m, sigma_a); OP_batas: panjang vektor ke kurva kegagalan pada kemiringan r yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Goodman: n_f = 1 / (sigma_a/Se + sigma_m/Sut), dengan S_m = n_f*sigma_m dan S_a = n_f*sigma_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Se = 240 MPa, Sut = 600 MPa) pada P(120, 100) MPa. Diperoleh n_f = 1,622, titik potong S_m = 194,6 MPa, S_a = 162,2 MPa. Cek panjang vektor: 1,622. Latihan: cek rasio S_a/S_m terhadap sigma_a/sigma_m (kunci: sama-sama 0,833).</p>
  <h4>Batas Cakupan</h4><p>Khusus lintasan proporsional; tidak sah jika beban statik (misal berat sendiri) tetap konstan.</p>
  <h4>Keterkaitan</h4><p>Mengeneralisasi perhitungan n_f dari Bab 2 hingga Bab 5. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Skenario 2: Tegangan Rata-Rata Konstan (Garis Beban Vertikal)</h3></summary>
  <p><strong>Catatan:</strong> Kasus ketika komponen memikul beban mati tetap lalu amplitudo getaran dinaikkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan terhadap kenaikan amplitudo saja (n_a).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Lintasan vertikal ke atas dari titik kerja P(sigma_m, sigma_a).</li>
    <li>Batas amplitudo diizinkan S_a pada sigma_m tetap.</li>
    <li>Perbedaan signifikan antara n_a dan n_f proporsional.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_a (-): faktor keamanan terhadap kenaikan amplitudo pada tegangan rata-rata tetap; S_a,max (MPa): batas ordinat kurva di absis sigma_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Goodman: S_a,max = Se*(1 - sigma_m/Sut), sehingga n_a = S_a,max / sigma_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data sama dengan Subbab 7A (Se = 240, Sut = 600, sigma_m = 120, sigma_a = 100 MPa). Diperoleh S_a,max = 240*(1 - 120/600) = 192,0 MPa, sehingga n_a = 1,920 (lebih besar daripada n_f proporsional 1,622!). Latihan: hitung n_a jika sigma_m = 300 MPa (kunci: n_a = 1,200).</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila sumber tegangan rata-rata (misal prategang baut atau berat mati) terbukti tidak ikut membesar.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada analisis pegas dan baut pra-beban di Bab 14. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Skenario 3: Amplitudo Konstan (Garis Beban Horizontal)</h3></summary>
  <p><strong>Catatan:</strong> Kasus ketika getaran konstan tetapi beban rata-rata statik meningkat secara bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan n_m terhadap lonjakan beban rata-rata.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Lintasan horizontal ke kanan dari titik kerja.</li>
    <li>Batas tegangan rata-rata S_m,max pada sigma_a tetap.</li>
    <li>Aplikasi pada jembatan dengan beban truk makin berat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_m (-): faktor keamanan tegangan rata-rata pada amplitudo tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Goodman: S_m,max = Sut*(1 - sigma_a/Se), sehingga n_m = S_m,max / sigma_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data sama dengan Subbab 7A (Se = 240, Sut = 600, sigma_m = 120, sigma_a = 100 MPa). Diperoleh S_m,max = 600*(1 - 100/240) = 350,0 MPa, sehingga n_m = 2,917. Latihan: hitung batas S_m,max Langer bila Sy = 360 MPa (kunci: S_m,max = 260 MPa, n_m,y = 2,167).</p>
  <h4>Batas Cakupan</h4><p>Waspadai bahwa batas horizontal Langer sering memotong jauh sebelum S_m,max Goodman.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding ketiga skenario faktor keamanan pada satu titik kerja. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Skenario 4: Garis Beban Berawal dari Tegangan Pra-Beban (sigma_i, 0)</h3></summary>
  <p><strong>Catatan:</strong> Menangani baut atau pegas yang memiliki tegangan awal saat kondisi beban kerja nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar garis beban yang bertitik awal di (sigma_i, 0), bukan (0, 0).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Definisi tegangan awal sigma_i saat komponen dirakit.</li>
    <li>Perubahan sigma_m = sigma_i + sigma_a ketika beban kerja berdenyut dari nol.</li>
    <li>Rumus n_f untuk kemiringan 45 derajat dari titik (sigma_i, 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_i (MPa): tegangan pra-beban awal; titik potong (S_m, S_a) memenuhi S_a = S_m - sigma_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Modified Goodman dengan beban kerja berdenyut (sigma_min = sigma_i): n_f = Se*(Sut - sigma_i) / [ sigma_a*(Sut + Se) ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegas baja (Sut = 1200 MPa, Se = 300 MPa) memiliki tegangan pra-beban sigma_i = 250 MPa. Saat bekerja, sigma_max = 450 MPa (sigma_a = 100 MPa, sigma_m = 350 MPa). Diperoleh n_f = 300*(1200-250)/[100*(1200+300)] = 1,900. Latihan: hitung n_f proporsional biasa dari titik asal (kunci: n_f = 1,600, lebih konservatif).</p>
  <h4>Batas Cakupan</h4><p>Persamaan khusus berlaku bila sigma_i tetap stabil dan tidak mengendur selama operasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis bagi studi kasus Bab 14. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  <h4>Kesalahan umum</h4><p>Mengukur faktor keamanan pegas atau baut dari titik nol (0,0) tanpa membedakan apakah prategang ikut dikalikan faktor beban.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Keempat Skenario Faktor Keamanan dalam Satu Tabel Kasus</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pengaruh lintasan beban terhadap angka n pada titik operasi identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih definisi faktor keamanan yang paling sesuai dengan mekanisme kenaikan beban di lapangan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Matriks numerik perbandingan n_f, n_a, n_m, dan n_pra.</li>
    <li>Aturan pelaporan wajib mencantumkan asumsi lintasan beban.</li>
    <li>Pencegahan salah tafsir saat menyerahkan laporan desain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laporan faktor keamanan lengkap harus menyertakan nilai n, nama kriteria, dan asumsi lintasan beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung seluruh skenario yang relevan lalu nyatakan secara eksplisit skenario mana yang mencerminkan risiko fisik terbesar pada mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja Se = 240, Sut = 600, Sy = 360, P(120, 100) MPa: n_f proporsional Goodman = 1,622, n_a vertikal = 1,920, n_m horizontal = 2,917, n_y Langer = 1,636. Nilai paling kecil adalah 1,622 (proporsional Goodman). Latihan: sebutkan asumsi yang wajib ditulis bila perancang memilih n_a = 1,920 (kunci: tegangan rata-rata 120 MPa dijamin konstan).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk beban acak tak terduga dengan kedua komponen berubah tak berkorelasi.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis kuadran pertama dan beralih ke kuadran tekan di Bab 8. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 3 & 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>F. Penentuan Kemiringan Garis Beban Minimum agar Bebas Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perubahan rasio beban akibat modifikasi counterweight atau pegas pengimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar pergeseran sigma_m yang diperlukan agar titik gagal kembali masuk wilayah aman.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Teknik perancangan counterweight untuk memindahkan titik kerja ke kiri.</li>
    <li>Batasan ruang fisik dan berat tambahan.</li>
    <li>Evaluasi ulang n_f dan n_y setelah pergeseran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Delta_sigma_m (MPa): pengurangan tegangan rata-rata melalui penyeimbangan statik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencapai target n_f pada Modified Goodman tanpa mengubah sigma_a, butuh sigma_m,baru <= Sut*(1/n_f - sigma_a/Se).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen (Se = 240, Sut = 600) pada sigma_a = 150 MPa, sigma_m = 200 MPa hanya memiliki n_f = 1,043. Untuk menaikkan n_f ke 1,25 tanpa mengubah amplitudo, maka sigma_m,baru <= 600*(0,8 - 0,625) = 105,0 MPa (harus dikurangi 95,0 MPa). Latihan: hitung pengurangan yang diperlukan jika target n_f = 1,10 (kunci: 29,5 MPa).</p>
  <h4>Batas Cakupan</h4><p>Efek pengimbang statik tidak boleh memicu lonjakan inersia atau resonansi baru.</p>
  <h4>Keterkaitan</h4><p>Mendukung opsi keputusan desain pada Bab 19. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengaruh Tegangan Rata-Rata Tekan dan Batas Validitas Kuadran Kedua</h2></summary>
<p><strong>Catatan:</strong> Membahas mengapa tegangan rata-rata negatif cenderung melindungi komponen dari pertumbuhan retak serta batas luluh tekannya.</p>
  <details>
  <summary><h3>A. Perilaku Fisik Tegangan Rata-Rata Tekan pada Inisiasi dan Penutupan Retak</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme fisis mengapa kuadran kedua lebih toleran terhadap beban siklik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan efek tegangan rata-rata tarik dan tekan terhadap umur lelah logam.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penutupan permukaan retak (crack closure) akibat tegangan tekan.</li>
    <li>Peningkatan batas amplitudo pada R < -1.</li>
    <li>Alasan mengapa model konservatif menjaga sigma_a = Se pada sigma_m < 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kuadran kedua Haigh: wilayah sigma_m < 0 dan sigma_a >= 0; S_yc (MPa): kuat luluh tekan material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan desain konservatif Shigley: untuk sigma_m < 0, gunakan kriteria sigma_a <= Se (garis mendatar) sampai menyentuh garis luluh tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Se = 260 MPa, Sy = 400 MPa) memikul sigma_max = 100 MPa dan sigma_min = -400 MPa. Diperoleh sigma_m = -150,0 MPa dan sigma_a = 250,0 MPa. Cek lelah konservatif: n_f = 260/250 = 1,040. Cek luluh tekan: n_yc = 400/|-400| = 1,000 (luluh tekan mengendalikan!). Latihan: hitung n_f jika garis Goodman diteruskan miring tanpa batas (kunci: hasil terlalu optimis dan berbahaya bila tak terverifikasi uji).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada komponen tidak langsing; bila komponen rentan tekuk, periksa kestabilan kolom dari Buku 41.</p>
  <h4>Keterkaitan</h4><p>Mengambil prasyarat tekuk kolom Buku 41 dan melengkapi analisis kuadran pertama Bab 2 hingga Bab 6. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Garis Luluh Tekan Kuadran Kedua dan Risiko Deformasi Plastis</h3></summary>
  <p><strong>Catatan:</strong> Membatasi sisi kiri diagram Haigh agar komponen tidak gepeng atau tekuk lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memplot garis batas |sigma_m| + sigma_a = S_yc pada kuadran kedua.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persamaan garis luluh tekan: -sigma_m + sigma_a = S_yc.</li>
    <li>Perbedaan S_yc dan S_yt pada material tertentu.</li>
    <li>Pemeriksaan paralel n_f vs n_yc.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_yc (MPa): kuat luluh tekan (untuk baja liat umumnya dianggap S_yc ≈ Sy).</p>
  <h4>Rumus &amp; prosedur</h4><p>n_yc = S_yc / (sigma_a - sigma_m) untuk sigma_m < 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (S_yc = 420 MPa, Se = 250 MPa) mengalami sigma_m = -200 MPa dan sigma_a = 180 MPa. Cek luluh tekan: n_yc = 420 / (180 - (-200)) = 1,105. Cek lelah: n_f = 250/180 = 1,389. Luluh tekan yang mengendalikan desain. Latihan: tentukan sigma_m tekan maksimum agar n_yc = 1,2 pada sigma_a = 150 MPa (kunci: sigma_m = -200 MPa).</p>
  <h4>Batas Cakupan</h4><p>Untuk besi cor dan material rapuh, kekuatan tekan jauh melampaui tarik sehingga batasnya berbeda (Subbab 9C).</p>
  <h4>Keterkaitan</h4><p>Melengkapi garis Langer kuadran pertama dari Bab 6. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan Tegangan Sisa Tekan dari Shot Peening dan Rolling</h3></summary>
  <p><strong>Catatan:</strong> Memperlakukan tegangan sisa tekan permukaan seperti pergeseran sigma_m ke arah kiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peningkatan faktor keamanan akibat penambahan tegangan sisa tekan terukur.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konsep superposisi sigma_m,eff = sigma_m,aplikasi + sigma_res.</li>
    <li>Metode shot peening, cold rolling, dan carburizing.</li>
    <li>Risiko relaksasi tegangan sisa bila terjadi luluh lokal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_res (MPa): tegangan sisa permukaan (bernilai negatif bila tekan); sigma_m,eff (MPa): tegangan rata-rata efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_m,eff = sigma_m + sigma_res. Substitusikan sigma_m,eff ke rumus Modified Goodman (dengan batas bawah sigma_m,eff = 0 bila konservatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegas daun (Se = 280 MPa, Sut = 1100 MPa) bekerja dengan sigma_m = 320 MPa dan sigma_a = 180 MPa (n_f awal = 1,071). Setelah shot peening menghasilkan sigma_res = -180 MPa, maka sigma_m,eff = 140 MPa dan n_f naik menjadi 1,298 (+21,2%). Latihan: hitung n_f bila sigma_res = -250 MPa (kunci: n_f = 1,415).</p>
  <h4>Batas Cakupan</h4><p>Efek tegangan sisa hanya bertahan bila suhu operasi rendah dan tidak terjadi luluh bolak-balik yang merelaksasinya.</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi perlakuan permukaan dalam keputusan desain Bab 19. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 3 & 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Kesalahan Ekstrapolasi Lurus Goodman ke Kuadran Tekan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya mengekstrapolasi garis lurus Goodman melampaui sumbu vertikal tanpa batas datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi mengapa garis lurus Goodman yang diperpanjang ke kiri terlalu optimis pada baja paduan tinggi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bukti uji eksperimen yang cenderung mendatar atau melengkung landai di kuadran tekan.</li>
    <li>Kepekaan terhadap cacat mikro dan geser internal pada beban tekan tinggi.</li>
    <li>Rekomendasi standar desain untuk memotong garis di sigma_a = Se.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Over-estimasi amplitudo: selisih nilai garis ekstrapolasi Se*(1 - sigma_m/Sut) terhadap garis datar Se.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih persen ekstrapolasi semu = (|sigma_m| / Sut) * 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja Sut = 800 MPa, Se = 320 MPa, dan sigma_m = -240 MPa, ekstrapolasi garis lurus Goodman memberi batas amplitudo 416,0 MPa (+30,0% di atas Se). Jika cacat permukaan ada, desain ini berisiko gagal dini. Latihan: berapa batas yang disarankan Shigley untuk desain konservatif? (kunci: 320,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Hanya material uji tertentu dengan sertifikasi khusus (seperti pegas katup teruji) yang boleh mengambil kredit kuadran tekan.</p>
  <h4>Keterkaitan</h4><p>Mempertegas batas domain dari Subbab 3A. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai n_f > 1 di kuadran tekan menggunakan ekstrapolasi miring Goodman pada komponen yang belum diuji kelelahan.</p>
  </details>
  <details>
  <summary><h3>E. Cek Cepat Kombinasi Beban Tekan Siklik dan Stabilitas Kolom</h3></summary>
  <p><strong>Catatan:</strong> Integrasi aturan lelah kuadran tekan dengan beban tekuk kritis Euler/Johnson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah batang tekan langsing gagal lebih dulu karena lelah atau karena tekuk.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Perhitungan tegangan puncak tekan sigma_max,c = |sigma_min|.</li>
    <li>Pembandingan terhadap tegangan kritis tekuk sigma_cr dari Buku 41.</li>
    <li>Prioritas pengecekan untuk batang penggerak (connecting rod).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_buckling = sigma_cr / |sigma_min| (-): faktor keamanan tekuk pada siklus tekan puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil faktor keamanan akhir batang tekan sebagai n_min = min(n_f, n_yc, n_buckling).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang penggerak memiliki Se = 240 MPa, S_yc = 400 MPa, sigma_cr tekuk = 260 MPa, memikul sigma_max = 60 MPa dan sigma_min = -220 MPa (sigma_m = -80 MPa, sigma_a = 140 MPa). Diperoleh n_f = 1,714, n_yc = 1,818, dan n_buckling = 1,182. Tekuk yang paling kritis! Latihan: hitung n_buckling jika penampang diperkaku sehingga sigma_cr = 380 MPa (kunci: n_buckling = 1,727).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tekuk dinamik impak frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan kembali konsep Buku 41 ke dalam alur cek kelelahan Buku 43. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kriteria Smith-Watson-Topper dan Pemilihan Model untuk Material Rapuh</h2></summary>
<p><strong>Catatan:</strong> Memperluas cakupan kriteria ke parameter energi regangan-tegangan SWT serta modifikasi khusus untuk material rapuh seperti besi cor kelabu.</p>
  <details>
  <summary><h3>A. Persamaan Parameter Smith-Watson-Topper (SWT) dan Bentuk Tegangan Ekivalen</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tegangan puncak dan amplitudo dalam satu parameter perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan amplitudo terbalik ekivalen menggunakan rumus SWT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk klasik SWT = sqrt(sigma_max * sigma_a).</li>
    <li>Hubungan fisik dengan energi bukaan retak.</li>
    <li>Syarat mutlak bahwa sigma_max harus positif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_ar,SWT (MPa): tegangan amplitudo terbalik penuh ekivalen menurut SWT; sigma_max = sigma_m + sigma_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_ar,SWT = sqrt(sigma_max * sigma_a) untuk sigma_max > 0. Bila sigma_max <= 0, diasumsikan tidak ada kerusakan lelah tarik menurut model SWT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: siklus berdenyut tarik sigma_max = 300 MPa dan sigma_min = 0 MPa (sigma_a = 150 MPa) menghasilkan sigma_ar,SWT = sqrt(300*150) = 212,13 MPa. Untuk komponen ber-Se = 240 MPa, faktor keamanan SWT adalah n_f = 240/212,13 = 1,131. Latihan: hitung sigma_ar,SWT untuk sigma_max = 280 MPa, sigma_min = 40 MPa (kunci: 183,30 MPa).</p>
  <h4>Batas Cakupan</h4><p>SWT tidak cocok untuk material dengan kepekaan tekan kuat atau rasio R sangat negatif tanpa kalibrasi tambahan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alternatif Morrow (Bab 5C) dan menuju konversi ekivalen pada Bab 11. <strong>Sumber:</strong> Smith, Watson, & Topper (1970), A Stress-Strain Function for the Fatigue of Metals, Journal of Materials, 5(4), 767-778.</p>
  </details>
  <details>
  <summary><h3>B. Penerapan SWT untuk Paduan Aluminium dan Titanium Berkinerja Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa industri kedirgantaraan sering memilih SWT atau Walker dibanding Goodman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tingkat ketelitian prediksi SWT terhadap Modified Goodman pada paduan aluminium 6061-T6 dan 7075-T6.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sifat aluminium yang tidak memiliki batas daya tahan mendatar sejati.</li>
    <li>Penggunaan kekuatan lelah terbatas S_f pada N siklus tertentu (dari Buku 42).</li>
    <li>Evaluasi ketelitian pada R > 0 tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_f (MPa): kekuatan lelah aluminium pada siklus acuan (misal 5*10^8 siklus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti Se dengan S_f(N) pada rumus Goodman atau bandingkan sigma_ar,SWT langsung terhadap S_f(N).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aluminium 6061-T6 (Sut = 310 MPa, S_f = 96 MPa pada 5x10^8 siklus) mengalami sigma_max = 140 MPa dan sigma_min = 40 MPa (sigma_m = 90, sigma_a = 50 MPa). Goodman memberi n_f = 1,233. SWT memberi sigma_ar = 83,67 MPa dan n_f = 1,147. Latihan: hitung selisih persen prediksi n_f kedua model (kunci: sekitar 7,4%).</p>
  <h4>Batas Cakupan</h4><p>Data S_f aluminium wajib dicantumkan bersama jumlah siklus acuan N.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan kurva S-N non-ferro pada Buku 42. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Kelelahan untuk Material Rapuh (Besi Cor Kelabu)</h3></summary>
  <p><strong>Catatan:</strong> Modifikasi garis batas lelah akibat asimetri kuat tarik vs kuat tekan yang sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kriteria Goodman yang dimodifikasi dan Smith-Dolan untuk material rapuh.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Perbedaan perilaku besi cor kelabu terhadap baja liat (S_uc sekitar 3 hingga 4 kali S_ut).</li>
    <li>Ketiadaan luluh sehingga garis Langer tidak digunakan.</li>
    <li>Persamaan kuadran tarik dan kuadran tekan besi cor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_ut (MPa): kuat tarik ultimit besi cor; S_uc (MPa): kuat tekan ultimit; S_e (MPa): batas daya tahan lentur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sigma_m >= 0 (Shigley Bagian 6-15): sigma_a/Se + sigma_m/Sut = 1. Pada sigma_m < 0: perhatikan kecenderungan kenaikan garis menuju batas tekan yang jauh lebih tinggi daripada S_ut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: besi cor ASTM 30 (Sut = 214 MPa, Suc = 752 MPa, Se = 96 MPa) memikul sigma_a = 45 MPa dan sigma_m = 60 MPa. Dengan garis Goodman: n_f = 1 / (45/96 + 60/214) = 1,335. Latihan: tentukan batas sigma_a pada sigma_m = 100 MPa (kunci: 51,1 MPa).</p>
  <h4>Batas Cakupan</h4><p>Pada material rapuh selalu terapkan Kf penuh pada sigma_a maupun sigma_m (tanpa reduksi luluh lokal).</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas cakupan material rapuh pada buku ini. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Walker dengan Parameter Kepekaan Tegangan Rata-Rata gamma</h3></summary>
  <p><strong>Catatan:</strong> Mengenal parameter kalibrasi eksperimental yang menjembatani Goodman dan SWT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami arti fisik eksponen gamma Walker dalam pemodelan kurva R != -1.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bentuk persamaan sigma_ar = sigma_max^(1-gamma) * sigma_a^gamma.</li>
    <li>Kasus khusus gamma = 0,5 yang tepat sama dengan SWT.</li>
    <li>Keterkaitan gamma dengan kepekaan material terhadap tegangan rata-rata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>gamma (-): parameter material empiris Walker (tipikal baja liat: 0,4 hingga 0,7).</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_ar = sigma_max^(1-gamma) * sigma_a^gamma = sigma_a * [ 2 / (1 - R) ]^(1-gamma).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk R = 0, sigma_a = 120 MPa (sigma_max = 240 MPa), dan gamma = 0,6: sigma_ar = 240^0,4 * 120^0,6 = 158,34 MPa. Bandingkan dengan gamma = 0,5 (SWT): 169,71 MPa. Latihan: hitung sigma_ar jika gamma = 0,7 (kunci: 147,7 MPa).</p>
  <h4>Batas Cakupan</h4><p>Nilai gamma harus diambil dari data eksperimen paduan spesifik, bukan ditebak sembarangan.</p>
  <h4>Keterkaitan</h4><p>Memberikan wawasan lanjut bagi pembaca yang menggunakan perangkat lunak CAE. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Kriteria Berdasarkan Jenis Material dan Ketersediaan Data</h3></summary>
  <p><strong>Catatan:</strong> Panduan ringkas memilih satu kriteria kerja yang tepat tanpa kebingungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kriteria yang paling tepat dari enam opsi yang dibahas sepanjang Bab 2 hingga Bab 9.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pohon keputusan cepat: liat vs rapuh, baja vs aluminium.</li>
    <li>Pengaruh ketersediaan data sigma_f_prime dan gamma.</li>
    <li>Standar konservatif saat data uji komponen terbatas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan: baja liat umum -> Modified Goodman + Langer; kode poros -> ASME-Elliptic + Langer; analisis forensik rata-rata -> Gerber; aluminium -> SWT/Walker; besi cor -> Goodman tanpa Langer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan sifat material dan tingkat risiko terlebih dahulu, lalu dokumentasikan alasan pemilihan model dalam laporan teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kasus pemilihan untuk poros transmisi industri dari baja AISI 1045 (risiko sedang, tanpa data uji komponen). Rekomendasi: Modified Goodman + Langer dengan target n_f >= 1,5. Kasus kedua: braket pesawat aluminium 7075-T6 dengan data uji multi-R tersedia -> rekomendasi: SWT/Walker. Latihan: tentukan pilihan untuk pengait kerekan baja kritis (kunci: Soderberg atau Goodman dengan faktor keamanan tinggi).</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti aturan kode industri spesifik (ASME BPVC, DNV, atau Eurocode) bila proyek terikat regulasi.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian pertama buku (kriteria satu siklus) sebelum memasuki aplikasi takik dan beban gabungan di Bab 10 hingga Bab 14. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penerapan Faktor Konsentrasi Tegangan Lelah pada Komponen Berfluktuasi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan cara memasang Kf dan Kfm ke komponen tegangan amplitudo dan rata-rata sesuai pendekatan konservatif dan luluh lokal.</p>
  <details>
  <summary><h3>A. Perbedaan Penempatan Kf pada Komponen Dinamik dan Statik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa semua teori sepakat mengalikan Kf pada sigma_a tetapi berbeda pendapat pada sigma_m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis tegangan lokal maksimum yang masuk ke diagram Haigh.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penerapan universal sigma_a,lokal = Kf * sigma_a,nom.</li>
    <li>Perbedaan Kfm untuk material liat vs rapuh.</li>
    <li>Rujukan asal nilai Kf dari sensitivitas takik Buku 39.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_a,nom, sigma_m,nom (MPa): tegangan nominal; Kf (-): faktor konsentrasi tegangan lelah; Kfm (-): faktor untuk tegangan rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_a = Kf * sigma_a,nom; sigma_m = Kfm * sigma_m,nom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja bertakik (Kf = 1,75) memikul sigma_a,nom = 80 MPa dan sigma_m,nom = 110 MPa. Tegangan amplitudo lokal pasti sebesar 140,0 MPa. Jika material rapuh, sigma_m lokal = 192,5 MPa. Latihan: berapa sigma_a lokal jika Kf naik menjadi 2,10? (kunci: 168,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Penurunan geometri Kt dan kurva sensitivitas takik q tetap berada di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menggunakan input langsung dari Buku 39 ke dalam persamaan Bab 3 hingga Bab 5. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Pendekatan Konservatif (Kfm = Kf) pada Material Liat dan Rapuh</h3></summary>
  <p><strong>Catatan:</strong> Metode paling sederhana yang direkomendasikan Shigley untuk desain awal aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode Kfm = Kf dan mengecek batas keamanannya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Substitusi Kf ke kedua suku Goodman.</li>
    <li>Kesederhanaan aljabar untuk iterasi cepat.</li>
    <li>Dampak jika komponen justru berukuran terlalu besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_f,konservatif (-): faktor keamanan dengan Kf dipasang penuh pada sigma_a maupun sigma_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_f = 1 / [ Kf*(sigma_a,nom/Se + sigma_m,nom/Sut) ] untuk Modified Goodman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Se = 240 MPa, Sut = 600 MPa, Kf = 1,60) memikul sigma_a,nom = 70 MPa dan sigma_m,nom = 90 MPa. Tanpa Kf: n_f = 2,264. Dengan Kf penuh: n_f = 1,415. Latihan: hitung n_f konservatif jika Kf = 2,00 (kunci: n_f = 1,132).</p>
  <h4>Batas Cakupan</h4><p>Untuk material liat dengan beban puncak mendekati luluh, metode ini mungkin terlalu konservatif sehingga dapat dibandingkan dengan Subbab 10C.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas bawah bagi evaluasi luluh lokal di subbab berikutnya. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Tiga Kasus Dowling untuk Menentukan Kfm pada Material Liat</h3></summary>
  <p><strong>Catatan:</strong> Metode fisik yang memperhitungkan redistribusi tegangan akibat luluh lokal di dasar takik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai Kfm tepat dari tiga rentang kondisi luluh.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kasus 1: elastis penuh (Kfm = Kf).</li>
    <li>Kasus 2: luluh lokal sebagian (Kfm = (Sy - Kf*|sigma_a,nom|)/|sigma_m,nom|).</li>
    <li>Kasus 3: luluh pada amplitudo saja (Kfm = 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_max,lokal = Kf * (sigma_a,nom + sigma_m,nom) (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila Kf*(sigma_a + sigma_m) <= Sy, pakai Kfm = Kf. Bila Kf*(sigma_a + sigma_m) > Sy dan Kf*sigma_a < Sy, pakai Kfm = (Sy - Kf*sigma_a)/sigma_m. Bila Kf*sigma_a >= Sy, pakai Kfm = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja liat (Sy = 420 MPa, Kf = 2,0) mengalami sigma_a,nom = 120 MPa, sigma_m,nom = 140 MPa. Cek 2,0*(120+140) = 520 MPa > 420 MPa (terjadi luluh lokal). Cek 2,0*120 = 240 MPa < 420 MPa. Maka Kfm = (420 - 240)/140 = 1,286. Latihan: tentukan Kfm bila sigma_a,nom = 220 MPa (kunci: Kfm = 0).</p>
  <h4>Batas Cakupan</h4><p>Khusus logam liat dengan keuletan memadai; dilarang diterapkan pada besi cor atau baja getas.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan rumus awal Subbab 6C. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Hasil n_f antara Kfm = Kf, Kfm Dowling, dan Kfm = 1</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan spektrum faktor keamanan berdasarkan asumsi takik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai seberapa besar perbedaan desain akibat pemilihan model Kfm.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pengujian satu kasus pelat berlubang dengan beban tarik berdenyut.</li>
    <li>Mengapa Kfm = 1 (mengabaikan takik pada sigma_m) hanya boleh bila ada bukti luluh penuh.</li>
    <li>Dokumentasi pilihan konservatif vs optimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang ketidakpastian pemodelan takik: selisih relatif antara n_f Kfm = Kf dan n_f Kfm Dowling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketiga nilai n_f pada titik operasi identik menggunakan Modified Goodman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Sut = 620 MPa, Sy = 420 MPa, Se = 240 MPa, Kf = 2,0) pada sigma_a,nom = 100 MPa, sigma_m,nom = 130 MPa. Kfm = 2,0: n_f = 0,798. Kfm Dowling = (420-200)/130 = 1,692: n_f = 0,842. Kfm = 1,0: n_f = 0,959. Latihan: periksa apakah ada indikasi gagal pada pendekatan Kfm = 2,0 (kunci: ya, n_f = 0,798 < 1).</p>
  <h4>Batas Cakupan</h4><p>Saat ragu terhadap perilaku material nyata di lapangan, pilih pendekatan konservatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian verifikasi kritis sebelum studi kasus poros pada Bab 13. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>E. Takik Ganda dan Konsentrasi Tegangan pada Bahu Poros Berjari-Jari Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menangani lokasi kritis dengan beberapa fitur geometri berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari kesalahan mengalikan dua nilai Kf berbeda secara serentak tanpa analisis interaksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Prinsip jari-jari fillet bahu poros sebagai pengurang Kf utama.</li>
    <li>Pemilihan satu lokasi kritis paling dominan untuk dianalisis.</li>
    <li>Kapan fitur alur pasak (keyway) lebih kritis daripada fillet.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kf,bahu dan Kf,pasak: faktor konsentrasi tegangan lelah yang dievaluasi pada dua penampang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung n_f terpisah pada setiap lokasi kritis (bahu dan alur pasak) dengan diameter lokal masing-masing, lalu ambil nilai minimumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahu poros d = 30 mm (Kf = 1,65, M_a = 120 N.m, M_m = 150 N.m) dan alur pasak d = 34 mm (Kf = 2,14, M_a = 100 N.m, M_m = 120 N.m). Tegangan nominal bahu: sigma_a = 45,3 MPa (lokal 74,7 MPa). Nominal pasak: sigma_a = 25,9 MPa (lokal 55,5 MPa). Bahu poros lebih kritis! Latihan: hitung ulang jika jari-jari bahu diperbesar sehingga Kf turun ke 1,35 (kunci: bahu poros masih sedikit lebih kritis dengan sigma_a lokal 61,1 MPa).</p>
  <h4>Batas Cakupan</h4><p>Jika dua takik sangat berdekatan (jarak < 1 kali kedalaman takik), gunakan simulasi elemen hingga (FEA).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri poros ke keputusan revisi fillet pada Bab 19. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  <h4>Kesalahan umum</h4><p>Mengambil Kf tertinggi dari satu titik dan menggabungkannya dengan momen lentur tertinggi dari titik poros yang berbeda.</p>
  </details>
  <details>
  <summary><h3>F. Perlakuan Khusus Komponen Berlubang dan Sambungan Baut pada Beban Tarik</h3></summary>
  <p><strong>Catatan:</strong> Aplikasi Kfm pada pelat sambungan bertumpuk dengan konsentrasi lubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung luas bersih dan faktor keamanan lelah pelat berlubang.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Perbedaan tegangan bruto vs tegangan bersih pada penampang lubang.</li>
    <li>Penentuan Kt dari rasio diameter lubang terhadap lebar pelat.</li>
    <li>Cek paralel geser dan tumpu baut (rujuk Buku 11/12 bila perlu).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>A_net = (w - d_h)*t (mm^2): luas penampang bersih pelat berlubang lebar w dan tebal t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sigma_a,nom = F_a / A_net dan sigma_m,nom = F_m / A_net, lalu terapkan Kf pada Modified Goodman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja (w = 80 mm, t = 10 mm, d_h = 20 mm, A_net = 600 mm^2, Kf = 2,1, Se = 220 MPa, Sut = 580 MPa) ditarik oleh F_a = 18 kN dan F_m = 27 kN. Nominal: sigma_a = 30,0 MPa, sigma_m = 45,0 MPa. Dengan Kf penuh: sigma_a,lokal = 63,0 MPa, sigma_m,lokal = 94,5 MPa. Diperoleh n_f = 2,226. Latihan: hitung n_f bila lebar pelat dinaikkan ke 100 mm dengan Kf = 2,2 (kunci: n_f = 2,844).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fretting fatigue pada kontak baut yang kendor.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan takik ke konversi tegangan ekivalen di Bab 11. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 3 & 9, Wiley.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Konversi Tegangan Fluktuasi ke Tegangan Ekivalen Terbalik Penuh</h2></summary>
<p><strong>Catatan:</strong> Mengubah pasangan (sigma_m, sigma_a) menjadi satu nilai tegangan amplitudo ekivalen sigma_ar agar dapat dihubungkan kembali ke kurva S-N Buku 42.</p>
  <details>
  <summary><h3>A. Konsep Tegangan Terbalik Ekivalen sigma_ar dari Garis Goodman</h3></summary>
  <p><strong>Catatan:</strong> Menarik garis lurus sejajar batas Goodman dari titik kerja hingga memotong sumbu vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sigma_ar dari kombinasi tegangan rata-rata dan amplitudo.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persamaan sigma_ar = sigma_a / (1 - sigma_m/Sut).</li>
    <li>Arti fisik: tegangan bolak-balik murni (R = -1) yang menghasilkan umur sama.</li>
    <li>Kegunaan utama untuk estimasi umur terbatas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_ar (MPa): tegangan amplitudo terbalik penuh ekivalen (R = -1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Modified Goodman: sigma_ar = sigma_a / (1 - sigma_m/Sut) untuk sigma_m < Sut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Sut = 600 MPa) memikul sigma_a = 160 MPa dan sigma_m = 150 MPa. Diperoleh sigma_ar = 160 / (1 - 150/600) = 213,33 MPa. Jika Se = 240 MPa, komponen masih berada di bawah batas lelah; jika Se = 190 MPa, komponen masuk domain umur terbatas! Latihan: hitung sigma_ar bila sigma_m naik ke 240 MPa (kunci: 266,7 MPa).</p>
  <h4>Batas Cakupan</h4><p>Nilai sigma_ar tidak valid jika sigma_m >= Sut atau bila tegangan puncak melampaui Sy.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung kriteria tegangan rata-rata Buku 43 ke persamaan Basquin Buku 42. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Tegangan Terbalik Ekivalen dari Kriteria Gerber, Soderberg, dan ASME</h3></summary>
  <p><strong>Catatan:</strong> Rumus konversi paralel untuk ketiga kriteria selain Goodman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sigma_ar dengan konsisten sesuai kriteria yang dipilih tim desain.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Soderberg: sigma_ar = sigma_a / (1 - sigma_m/Sy).</li>
    <li>Gerber: sigma_ar = sigma_a / (1 - (sigma_m/Sut)^2).</li>
    <li>ASME-Elliptic: sigma_ar = sigma_a / sqrt(1 - (sigma_m/Sy)^2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi model: kriteria untuk menghitung sigma_ar harus sama dengan kriteria yang digunakan menentukan faktor keamanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan (sigma_m, sigma_a) ke rumus sigma_ar pilihan lalu bandingkan terhadap kurva S-N (Se atau a*N^b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Sut = 600, Sy = 400 MPa) memikul sigma_a = 150 MPa, sigma_m = 120 MPa. Goodman: 187,5 MPa; Soderberg: 214,3 MPa; Gerber: 156,2 MPa; ASME: 157,2 MPa. Latihan: urutkan keempat hasil dari paling konservatif (kunci: Soderberg > Goodman > ASME > Gerber).</p>
  <h4>Batas Cakupan</h4><p>Hindari mencampur sigma_ar Goodman dengan umur eksperimen kalibrasi Gerber dalam satu laporan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan input tegangan ekivalen untuk perhitungan umur N di Subbab 11C. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Umur Lelah Terbatas N menggunakan Persamaan Basquin</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sigma_ar dengan koefisien Basquin (a, b) dari Buku 42.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung prediksi jumlah siklus sampai gagal untuk beban berfluktuasi beramplitudo tinggi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus a = (f*Sut)^2 / Se dan b = -(1/3)*log10(f*Sut/Se).</li>
    <li>Inversi Basquin: N = (sigma_ar / a)^(1/b).</li>
    <li>Batas validitas rentang 10^3 <= N <= 10^6 siklus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a (MPa), b (-): konstanta kurva S-N Basquin (lihat Buku 42); f (-): fraksi kekuatan pada 10^3 siklus; N (siklus): umur prediksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sigma_ar, cek apakah sigma_ar > Se. Bila ya dan sigma_ar < f*Sut, hitung N = (sigma_ar / a)^(1/b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Sut = 600 MPa, f = 0,9, Se = 200 MPa) memberi a = 540^2/200 = 1.458,00 MPa dan b = -0,14379. Untuk sigma_a = 180 MPa dan sigma_m = 180 MPa, Goodman memberi sigma_ar = 257,14 MPa. Maka N = (257,14/1458)^(1/-0,14379) = 174.154 siklus. Latihan: berapa umur N jika sigma_m turun menjadi 120 MPa? (kunci: sekitar 438.900 siklus).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan di bawah 10^3 siklus termasuk low-cycle fatigue (LCF) dan memerlukan metode regangan-umur.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi wajib sebelum menjumlahkan fraksi siklus n_i/N_i pada aturan Palmgren-Miner Bab 15. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Umur Lelah Menjadi Jam Operasi atau Kilometer Tempuh</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan siklus abstrak N menjadi jadwal perawatan nyata di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung masa pakai komponen dalam jam, hari, atau kilometer operasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hubungan antara putaran poros rpm dan siklus per menit.</li>
    <li>Komponen dengan beberapa siklus beban per satu putaran.</li>
    <li>Penetapan interval inspeksi preventif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_rpm (putaran/menit): kecepatan putar; k_c (-): jumlah siklus tegangan per putaran; L_jam (jam): umur operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_jam = N / (60 * n_rpm * k_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros berputar pada 1500 rpm (k_c = 1 siklus/putaran) memiliki umur prediksi N = 180.000 siklus. Maka L_jam = 180.000 / (60 * 1500) = 2,00 jam (gagal sangat cepat!). Jika rpm diturunkan atau diameter diperbesar sehingga N = 9,0e6 siklus, umur menjadi 100,0 jam. Latihan: hitung L_jam bila satu putaran memuat 2 puncak beban (kunci: separuh waktu semula).</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan kecepatan putar konstan tanpa waktu henti maupun lonjakan start-stop.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran analitis Bab 11 ke evaluasi jadwal pemeliharaan Bab 16. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 3 & 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Periksa Ulang: Apakah Tegangan Ekivalen Berada di Luar Wilayah Basquin</h3></summary>
  <p><strong>Catatan:</strong> Prosedur penanganan bila sigma_ar terlalu tinggi atau terlalu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari ekstrapolasi salah ketika N keluar dari rentang 10^3 hingga 10^6 siklus.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kasus sigma_ar <= Se: umur tak terbatas (baja).</li>
    <li>Kasus sigma_ar >= f*Sut: gagal di bawah 1000 siklus (LCF atau luluh statik).</li>
    <li>Tindakan koreksi jika hasil perhitungan tidak realistis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas domain Basquin baja karbon: Se < sigma_ar < f*Sut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pemeriksaan cabang sebelum menghitung pangkat 1/b untuk mencegah kesalahan numerik atau prediksi tak bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sigma_ar = 560 MPa pada baja dengan f*Sut = 540 MPa, rumus Basquin memberi N < 1000 siklus (777 siklus). Desain ini tidak sah sebagai analisis HCF dan harus didesain ulang. Latihan: sebutkan batas umur untuk sigma_ar = 195 MPa bila Se = 200 MPa (kunci: tak terbatas).</p>
  <h4>Batas Cakupan</h4><p>Khusus baja; logam non-ferro tidak memiliki batas datar Se sejati.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang keamanan numerik sebelum aturan Miner Bab 15. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  <h4>Kesalahan umum</h4><p>Menulis prediksi umur seperti N = 12 siklus dari rumus Basquin HCF tanpa menyadari bahwa komponen sudah memasuki rezim plastis LCF.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Diagram Batas Lelah Tegangan Geser dan Torsi Berfluktuasi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan adaptasi diagram Haigh untuk poros torsi, pegas heliks, dan sambungan pasak yang didominasi tegangan geser.</p>
  <details>
  <summary><h3>A. Konversi Parameter Material Normal ke Geser (S_se, S_sy, dan S_su)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batas lelah dan kekuatan statik tarik dengan ekivalen gesernya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter geser untuk membuat diagram Haigh torsi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Faktor beban torsi kc = 0,59 (energi distorsi).</li>
    <li>Hubungan S_sy = 0,577*Sy menurut teori von Mises.</li>
    <li>Aproksimasi kuat geser ultimit S_su ≈ 0,67*Sut (untuk pegas baja kawat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_se (MPa): batas daya tahan geser terkoreksi; S_sy (MPa): kuat luluh geser; S_su (MPa): kuat geser ultimit.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_se = 0,59 * Se_lentur (atau kc = 0,59 dalam rumus Marin); S_sy = 0,577 * Sy; S_su ≈ 0,67 * Sut (umum pada baja kawat pegas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja poros (Sut = 700 MPa, Sy = 480 MPa, Se_lentur = 260 MPa) memberi S_se = 153,4 MPa, S_sy = 277,0 MPa, dan S_su = 469,0 MPa. Latihan: hitung S_se bila Se_lentur = 300 MPa (kunci: 177,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Konstanta 0,67 untuk S_su adalah aproksimasi empiris baja pegas; untuk baja struktur umum cek literatur pabrikan.</p>
  <h4>Keterkaitan</h4><p>Memakai aturan von Mises Buku 38 dan faktor kc Buku 42. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Modified Goodman dan Soderberg dalam Tegangan Geser</h3></summary>
  <p><strong>Catatan:</strong> Mengadaptasi garis batas lelah langsung pada bidang (tau_m, tau_a).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan torsi berfluktuasi tanpa mencampur besaran normal dan geser.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Goodman geser: tau_a/S_se + tau_m/S_su = 1/n_fs.</li>
    <li>Soderberg geser: tau_a/S_se + tau_m/S_sy = 1/n_fs.</li>
    <li>Luluh geser: n_ys = S_sy / (tau_a + tau_m).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>tau_a, tau_m (MPa): amplitudo dan rata-rata tegangan geser; n_fs (-): faktor keamanan lelah geser.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_fs = 1 / (tau_a/S_se + tau_m/S_su) dan n_ys = S_sy / (tau_a + tau_m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros torsi (S_se = 153 MPa, S_su = 469 MPa, S_sy = 277 MPa) mengalami tau_max = 160 MPa dan tau_min = 40 MPa (tau_m = 100 MPa, tau_a = 60 MPa). Goodman geser memberi n_fs = 1,652 dan luluh geser memberi n_ys = 1,731. Latihan: hitung n_fs Soderberg geser (kunci: n_fs = 1,328).</p>
  <h4>Batas Cakupan</h4><p>Khusus torsi murni tanpa momen lentur; bila lentur hadir bersamaan, gunakan Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menerapkan bentuk aljabar Bab 2 dan Bab 3 ke koordinat tegangan geser. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Zimmerli untuk Pegas Heliks Bertegangan Rata-Rata Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Data batas daya tahan geser independen untuk baja pegas berdiameter kawat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kriteria Goodman geser khusus pegas dengan nilai S_sa dan S_sm Zimmerli.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mengapa semua baja pegas karbon/paduan memiliki batas lelah torsi hampir seragam.</li>
    <li>Nilai standar tak di-peened (S_sa = 241 MPa, S_sm = 379 MPa).</li>
    <li>Nilai setelah shot peened (S_sa = 398 MPa, S_sm = 534 MPa).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_sa, S_sm (MPa): data kekuatan lelah torsi berdenyut dari pengujian Zimmerli (tanpa koreksi faktor Marin tambahan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menurut Shigley Bab 10: S_se = S_sa / (1 - S_sm/S_su), lalu gunakan tau_a/S_se + tau_m/S_su = 1/n_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat pegas tak di-peened dengan S_su = 1200 MPa (S_sa = 241, S_sm = 379 MPa) menghasilkan S_se = 241/(1 - 379/1200) = 352,3 MPa. Untuk tau_a = 120 MPa dan tau_m = 450 MPa, n_f = 1,397. Latihan: hitung kenaikan n_f jika pegas di-shot peened (kunci: n_f meningkat signifikan).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kawat baja pegas diameter di bawah 10 mm dengan data Zimmerli resmi.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung bagi studi kasus pegas pada Bab 14. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 10 (Bagian 10-9, Desain Pegas Mekanis dan Data Zimmerli), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Tegangan Rata-Rata Geser terhadap Arah Retak Torsi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pegas dan poros torsi lebih tahan terhadap torsi rata-rata statik dibanding lentur rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara ringkas mengapa retak kelelahan torsi kadang menyimpang 45 derajat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tegangan normal tarik maksimum bekerja pada bidang 45 derajat terhadap sumbu poros.</li>
    <li>Pengaruh rendahnya tegangan rata-rata geser pada retak Mode II/III.</li>
    <li>Batas kehati-hatian ketika ada alur pasak tajam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Modus geser murni bekerja pada poros bulat mulus; takik alur pasak memicu konsentrasi tegangan lokal K_fs.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan K_fs khusus geser pada komponen amplitudo tau_a,nom sebelum masuk ke persamaan Goodman geser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros torsi ber-alur pasak memiliki K_fs = 1,60. Jika tau_a,nom = 45 MPa dan tau_m,nom = 80 MPa (S_se = 153 MPa, S_su = 469 MPa), maka tau_a,lokal = 72 MPa dan tau_m,lokal = 128 MPa (konservatif), sehingga n_fs = 1,345. Latihan: hitung n_fs jika alur pasak dihilangkan (K_fs = 1,0) (kunci: n_fs = 2,152).</p>
  <h4>Batas Cakupan</h4><p>Detail mekanika retak 45 derajat dibahas mendalam di Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori takik Bab 10 dengan torsi murni. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 3 & 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Desain Poros Penggerak Torsi Berdenyut pada Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Contoh perhitungan ujung-ke-ujung untuk poros yang hanya memikul torsi satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung diameter minimum poros torsi berdenyut dari T_min dan T_max.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus tau = 16*T / (pi*d^3).</li>
    <li>Identifikasi T_a dan T_m.</li>
    <li>Pengecekan paralel terhadap batas luluh geser.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T_max, T_min (N.mm): torsi puncak dan lembah; d_min (mm): diameter poros minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>d_min = [ (16*n_fs/pi) * (T_a/S_se + T_m/S_su) ]^(1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros kompresor memikul T_min = 80 N.m hingga T_max = 320 N.m (T_m = 200 N.m, T_a = 120 N.m) dengan S_se = 150 MPa, S_su = 460 MPa, n_fs = 1,8. Diperoleh d_min = 22,45 mm (pilih 24 mm). Cek luluh geser pada d = 24 mm: tau_max = 117,9 MPa. Latihan: hitung diameter minimum jika target n_fs = 2,2 (kunci: 24,0 mm dibulatkan ke 25 mm).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan momen lentur dari sabuk/pulley; kombinasi lentur-torsi dituntaskan pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan langsung ke analisis kombinasi beban di Bab 13. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kombinasi Mode Beban Statik dan Dinamik pada Poros Mesin</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan lentur bolak-balik, torsi konstan, dan aksial melalui metode tegangan ekivalen von Mises sesuai standar Shigley DE-Goodman dan DE-ASME.</p>
  <details>
  <summary><h3>A. Prinsip Energi Distorsi untuk Menggabungkan Tegangan Amplitudo dan Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kita menghitung dua tegangan von Mises terpisah: sigma_a_prime dan sigma_m_prime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan komponen amplitudo dan rata-rata von Mises dari lentur, aksial, dan torsi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pemisahan semua komponen menjadi grup bolak-balik vs grup rata-rata.</li>
    <li>Pemasangan Kf pada komponen lentur/aksial dan K_fs pada torsi.</li>
    <li>Syarat bahwa faktor beban kc = 1 dipakai karena von Mises telah mengonversi torsi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_a_prime, sigma_m_prime (MPa): tegangan amplitudo dan rata-rata ekivalen von Mises.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_a_prime = sqrt( (Kf*sigma_a_bend + Kf_ax*sigma_a_ax/0,85)^2 + 3*(Kfs*tau_a)^2 ); sigma_m_prime = sqrt( (Kf*sigma_m_bend + Kf_ax*sigma_m_ax)^2 + 3*(Kfs*tau_m)^2 ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros berputar memikul lentur bolak-balik murni (sigma_a = 90 MPa, Kf = 1,5) dan torsi tetap (tau_m = 60 MPa, Kfs = 1,3). Diperoleh sigma_a_prime = 1,5*90 = 135,0 MPa dan sigma_m_prime = sqrt(3)*1,3*60 = 135,1 MPa. Latihan: hitung sigma_a_prime jika ada tambahan torsi bolak-balik tau_a = 20 MPa (kunci: 142,3 MPa).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk pembebanan proporsional atau sefase; beban luar fase memerlukan analisis fatigue multiasial lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori von Mises Buku 38 dan tegangan geser Bab 12. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Poros DE-Goodman untuk Lentur Bolak-Balik dan Torsi Konstan</h3></summary>
  <p><strong>Catatan:</strong> Rumus desain diameter poros paling terkenal dalam buku teks teknik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan dan diameter poros langsung dari M_a dan T_m.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Substitusi sigma_a_prime dan sigma_m_prime ke garis Modified Goodman.</li>
    <li>Penyederhanaan bentuk standar ketika M_m = 0 dan T_a = 0.</li>
    <li>Pemilihan ukuran standar poros.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>d (mm): diameter poros; M_a (N.mm): momen lentur amplitudo; T_m (N.mm): torsi rata-rata konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1/n_f = (16/(pi*d^3)) * [ (2*Kf*M_a)/Se + sqrt(3)*(Kfs*T_m)/Sut ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros (d = 35 mm, Se = 210 MPa, Sut = 620 MPa, Kf = 1,6, Kfs = 1,4) memikul M_a = 200 N.m dan T_m = 300 N.m. Nilai 16/(pi*35^3) = 0,0001188. Suku dalam kurung = 2*1,6*200000/210 + 1,732*1,4*300000/620 = 4.220,9 mm^3. Maka 1/n_f = 0,5014, memberi n_f = 1,994. Latihan: hitung diameter minimum untuk target n_f = 2,0 (kunci: 35,03 mm, pilih 36 mm atau 38 mm sesuai ukuran standar).</p>
  <h4>Batas Cakupan</h4><p>Wajib tetap memeriksa luluh statik siklus pertama DE-Langer.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Modified Goodman Bab 3 pada poros transmisi nyata. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Poros DE-ASME Elliptic (Standar ANSI/ASME B106.1M)</h3></summary>
  <p><strong>Catatan:</strong> Rumus desain poros yang sedikit lebih ringkas dibanding DE-Goodman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan persamaan DE-ASME Elliptic dan membandingkannya dengan DE-Goodman.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Substitusi sigma_a_prime dan sigma_m_prime ke Elips ASME.</li>
    <li>Penggunaan Sy pada suku torsi konstan.</li>
    <li>Alasan adopsi luas di industri transmisi daya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>d_min (mm): diameter poros minimum menurut standar DE-ASME Elliptic.</p>
  <h4>Rumus &amp; prosedur</h4><p>d_min = { (16*n_f/pi) * sqrt( [2*Kf*M_a/Se]^2 + 3*[Kfs*T_m/Sy]^2 ) }^(1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gunakan data poros Subbab 13B (Sy = 420 MPa, Se = 210 MPa, M_a = 200 N.m, T_m = 300 N.m, Kf = 1,6, Kfs = 1,4, n_f = 2,0). Nilai akar kuadrat = 3.505,4. Diperoleh d_min = 32,93 mm (pilih 35 mm). Latihan: bandingkan n_f DE-ASME dengan DE-Goodman pada d = 35 mm (kunci: DE-ASME = 2,40 vs DE-Goodman = 1,99).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembebanan impak luar biasa atau vibrasi torsi resonansi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Elips ASME Bab 5 dengan perancangan poros terpadu. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan Luluh Statik Poros dengan Von Mises Puncak</h3></summary>
  <p><strong>Catatan:</strong> Memastikan poros tidak melengkung permanen akibat beban lentur dan torsi puncak bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan luluh n_y poros transmisi menggunakan persamaan von Mises.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konservatif: n_y = Sy / (sigma_a_prime + sigma_m_prime).</li>
    <li>Tepat von Mises puncak: gabungkan M_max dan T_max terlebih dahulu.</li>
    <li>Perbandingan kedua pendekatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sigma_max_prime (MPa): tegangan ekivalen von Mises dari momen dan torsi puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan cepat Shigley: n_y = Sy / (sigma_a_prime + sigma_m_prime).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada poros d = 35 mm Subbab 13B, sigma_a_prime = 76,0 MPa dan sigma_m_prime = 86,4 MPa. Dengan Sy = 420 MPa, diperoleh n_y cepat = 2,586. Latihan: cek apakah n_y masih di atas 1,50 (kunci: ya, n_y = 2,59).</p>
  <h4>Batas Cakupan</h4><p>Jika tegangan maksimum akibat puncak start-up motor jauh lebih tinggi dari torsi nominal, gunakan T_start.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 (Langer) ke sistem beban kombinasi. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>E. Iterasi Pengukuran Ulang karena Ketergantungan Faktor Ukuran k_b terhadap d</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan lingkaran ketergantungan ketika d mengubah k_b dan k_b mengubah Se.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan 2 langkah iterasi konvergensi ukuran poros secara rapi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tebakan awal d_0 (atau k_b = 0,85).</li>
    <li>Pembaruan k_b = 1,24*d^(-0,107) atau 1,51*d^(-0,157).</li>
    <li>Pemeriksaan konvergensi ketika d_baru sama dengan d standar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Iterasi desain: siklus pembaruan Se -> d_min -> pembulatan d_std -> hitung ulang k_b -> verifikasi n_f aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari k_b = 0,85, hitung d_1, bulatkan ke ukuran katalog, lalu hitung ulang k_b dan n_f sesungguhnya pada diameter terpilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tebakan awal d = 30 mm memberi k_b = 1,24*30^(-0,107) = 0,862. Jika hasil desain memberi d_1 = 42 mm, perbarui k_b = 1,24*42^(-0,107) = 0,831 (turun 3,5%). Maka Se ikut turun dan n_f wajib dihitung ulang. Latihan: hitung k_b untuk d = 60 mm (rumus > 51 mm: 1,51*d^(-0,157)) (kunci: 0,794).</p>
  <h4>Batas Cakupan</h4><p>Pembaruan Kf bahu poros juga dapat diperlukan bila rasio D/d dan r/d berubah saat d diubah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali faktor ukuran Buku 42 dengan rumus diameter Bab 13B. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan diameter akhir poros tanpa memperbarui faktor ukuran k_b dan faktor konsentrasi Kf setelah diameter membesar atau mengecil.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Akhir Poros Transmisi dari Daya Motor dan Putaran</h3></summary>
  <p><strong>Catatan:</strong> Alur kerja nyata mengubah daya kW dan rpm menjadi putaran torsi T_m lalu n_f poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengerjakan desain poros transmisi lengkap dari spesifikasi daya motor listrik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konversi torsi T_m = 9550 * P(kW) / n(rpm) dalam N.m.</li>
    <li>Pembentukan diagram gaya geser dan momen lentur.</li>
    <li>Penggabungan ke persamaan DE-Goodman dan DE-Langer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P (kW): daya yang ditransmisikan; n (rpm): putaran poros; T_m (N.m): torsi rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_m = 9550 * P / n (dalam N.m). Hitung reaksi tumpuan, cari M_a maksimum di lokasi kritis, lalu evaluasi DE-Goodman dan n_y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 15 kW berputar 960 rpm mentransmisikan torsi T_m = 9550 * 15 / 960 = 149,22 N.m. Bila momen lentur di bahu poros adalah M_a = 160 N.m, diameter 32 mm, Se = 205 MPa, Sut = 600 MPa, Kf = 1,5, Kfs = 1,3, maka n_f DE-Goodman = 2,218. Latihan: hitung torsi jika daya naik menjadi 22 kW pada rpm yang sama (kunci: 218,9 N.m).</p>
  <h4>Batas Cakupan</h4><p>Jika motor sering start-stop mendadak, tambahkan torsi beban awal dinamis ke dalam perhitungan T_a.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis amplitudo konstan kombinasi dan bersiap menuju studi kasus komponen bertegangan rata-rata tinggi di Bab 14. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-12 s.d. 6-16), McGraw-Hill.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Tegangan Rata-Rata Tinggi pada Baut Pra-Beban dan Pegas Heliks</h2></summary>
<p><strong>Catatan:</strong> Mengaplikasikan diagram Haigh dan garis beban non-asal pada dua elemen mesin klasik yang selalu bekerja dengan tegangan awal tinggi.</p>
  <details>
  <summary><h3>A. Baut Berpra-Beban: Bagian Beban Eksternal yang Dipikul Baut</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pra-beban tepat mengurangi amplitudo tegangan yang dirasakan ulir baut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sigma_i, sigma_a, dan sigma_m baut menggunakan konstanta kekakuan sambungan C.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rasio kekakuan sambungan C = k_b / (k_b + k_m).</li>
    <li>Pemisahan gaya beban kerja menjadi porsi baut C*P dan porsi pelat (1-C)*P.</li>
    <li>Dampak langsung terhadap posisi titik kerja baut di sisi kanan diagram Haigh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>C (-): konstanta kekakuan sambungan; F_i (N): gaya pra-beban baut; A_t (mm^2): luas tegangan tarik ulir; P (N): beban tarik luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>sigma_i = F_i/A_t; sigma_a = C*P / (2*A_t); sigma_m = sigma_i + sigma_a (untuk beban berdenyut 0 hingga P).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut M12 kelas 8.8 (A_t = 84,3 mm^2, Sut = 800 MPa, Sp = 600 MPa, Se = 129 MPa setelah ulir Kf) memiliki F_i = 38 kN dan C = 0,25. Jika beban luar berdenyut 0 hingga 20 kN, maka sigma_i = 450,8 MPa, sigma_a = 29,7 MPa, dan sigma_m = 480,4 MPa. Latihan: hitung sigma_a bila baut kendor sehingga C efektif naik menjadi 0,60 (kunci: 71,2 MPa).</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan sambungan tidak mengalami pemisahan pelat (separation); jika F_i kurang, amplitudo melonjak drastis.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan garis beban dari (sigma_i, 0) Subbab 7D. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17), Bab 8 & Bab 10, McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Keamanan Lelah Baut Menggunakan Modified Goodman Non-Asal</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi keamanan ulir baut terhadap kelelahan dan batas bukti (proof strength).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan n_f baut berpra-beban serta cek luluh proof strength n_p.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rumus n_f = Se*(Sut - sigma_i) / [ sigma_a*(Sut + Se) ].</li>
    <li>Pengecekan batas beban bukti n_p = S_p / (sigma_i + 2*sigma_a).</li>
    <li>Pentingnya menjaga pra-beban dalam batas aman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_p (MPa): kekuatan bukti (proof strength) baut; n_p (-): faktor keamanan terhadap beban bukti.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_f = Se*(Sut - sigma_i) / [ sigma_a*(Sut + Se) ]; n_p = S_p / (sigma_i + 2*sigma_a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lanjutkan data Subbab 14A (Sut = 800, Sp = 600, Se = 129, sigma_i = 450,8, sigma_a = 29,7 MPa). Diperoleh n_f = 129*(800-450,8) / [29,7*(800+129)] = 1,633. Cek beban bukti: n_p = 600 / (450,8 + 59,4) = 1,176. Latihan: hitung n_f jika Se turun menjadi 100 MPa (kunci: n_f = 1,306).</p>
  <h4>Batas Cakupan</h4><p>Nilai Se baut sangat dipengaruhi metode pembuatan ulir (rolled vs cut thread) dan telah memasukkan Kf ulir.</p>
  <h4>Keterkaitan</h4><p>Mengevaluasi dua batas paralel sebagaimana ditekankan pada Bab 6. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17), Bab 8 & Bab 10, McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Pegas Heliks Kompresi: Faktor Wahl dan Siklus Geser Berdenyut</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tegangan geser torsi pegas dengan data Zimmerli dari Subbab 12C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan lelah pegas heliks kompresi untuk beban F_min hingga F_max.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Indeks pegas C_s = D/d dan faktor koreksi Wahl K_B.</li>
    <li>Perhitungan tau_a dan tau_m dari gaya F_a dan F_m.</li>
    <li>Aplikasi kriteria Zimmerli-Goodman pada pegas katup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_B = (4*C_s + 2)/(4*C_s - 3) (-): faktor Bergstrasser; d (mm): diameter kawat; D (mm): diameter lilitan rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>tau_a = K_B * 8*F_a*D / (pi*d^3); tau_m = K_B * 8*F_m*D / (pi*d^3). Hitung batas daya tahan geser ekivalen S_se = S_sa / (1 - S_sm/S_su), lalu evaluasi faktor keamanan Goodman geser Zimmerli n_f = 1 / (tau_a/S_se + tau_m/S_su).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegas kompresi (d = 3 mm, D = 24 mm, C_s = 8, K_B = 34/29 = 1,172) memikul F_min = 60 N hingga F_max = 180 N (F_m = 120 N, F_a = 60 N). Diperoleh tau_a = 159,2 MPa dan tau_m = 318,5 MPa. Dengan S_su = 1200 MPa, S_se Zimmerli = 352,2 MPa (Subbab 12C), n_f = 1,395. Latihan: hitung kenaikan tau_a jika d diperkecil ke 2,5 mm (kunci: naik sekitar 73%).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fenomena surge (resonansi lilitan pegas) dan tekuk pegas langsing.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil Subbab 12C ke kasus desain pegas nyata. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17), Bab 8 & Bab 10, McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Pengenduran Pra-Beban (Relaxation) terhadap Umur Lelah</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kehilangan 15% gaya pra-beban baut sering berujung pada kegagalan lelah cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan tegangan dan risiko pemisahan pelat akibat pengenduran awal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penurunan F_i akibat creep gasket atau embedment permukaan.</li>
    <li>Lonjakan drastis C efektif saat celah mulai terbuka.</li>
    <li>Strategi pengencangan ulang (re-torquing) dalam pemeliharaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>F_i,loss (%): persentase kehilangan pra-beban awal selama jam operasi awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung F_i,sisa = (1 - F_i,loss)*F_i dan periksa syarat anti-separasi F_i,sisa > (1 - C)*P_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sambungan baut Subbab 14A memiliki F_i = 38 kN, C = 0,25, dan P_max = 20 kN. Batas separasi adalah (1-0,25)*20 = 15 kN. Jika baut mengendur 40% menjadi 22,8 kN, sambungan masih rapat. Tetapi jika beban melonjak ke P_max = 35 kN, batas separasi naik ke 26,25 kN (> 22,8 kN) sehingga sambungan membuka! Latihan: hitung batas separasi jika C = 0,40 dan P_max = 35 kN (kunci: 21,0 kN).</p>
  <h4>Batas Cakupan</h4><p>Model korosi atau pelonggaran akibat getaran melintang (transverse vibration) tidak dimodelkan secara dinamis di sini.</p>
  <h4>Keterkaitan</h4><p>Memberikan kesadaran lapangan bahwa asumsi sigma_i konstan pada Bab 7D memiliki syarat ketat. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik Aman untuk Elemen Bertegangan Rata-Rata Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Tiga prinsip perancangan baut dan pegas agar tetap tahan lelah jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan rekomendasi peningkatan umur lelah baut dan pegas pada evaluasi desain.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menjaga kekakuan pelat terjepit jauh lebih tinggi daripada baut (mengecilkan C).</li>
    <li>Memilih shot peening untuk pegas katup berkecepatan tinggi.</li>
    <li>Menghindari takik tajam atau ulir yang dipotong kasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hierarki perbaikan: (1) turunkan C, (2) tingkatkan Se (rolled thread/shot peening), (3) perbesar penampang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi efisiensi setiap tindakan melalui perbandingan kenaikan n_f per tambahan biaya atau massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sambungan baut Subbab 14A, menurunkan C dari 0,25 ke 0,15 (mengganti gasket lunak dengan pelat baja) langsung memangkas sigma_a sebesar 40%, menaikkan n_f dari 1,63 menjadi 2,72. Latihan: sebutkan dampak jika baut malah dikencangkan melebihi proof strength (kunci: luluh permanen dan penurunan n_p).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup elemen mekanikal tanpa pengaruh suhu kriogenik maupun korosi air laut.</p>
  <h4>Keterkaitan</h4><p>Menutup paruh pertama (beban amplitudo konstan) dan membuka paruh kedua buku tentang akumulasi kerusakan blok beban (Bab 15). <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17), Bab 8 & Bab 10, McGraw-Hill.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi gaya pra-beban baut dengan alasan agar tegangan rata-rata turun, padahal hal itu justru memicu pemisahan pelat dan lonjakan amplitudo fatal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aturan Akumulasi Kerusakan Palmgren-Miner untuk Blok Beban Bertingkat</h2></summary>
<p><strong>Catatan:</strong> Memasuki pembebanan amplitudo berubah-ubah: menjumlahkan fraksi siklus n_i/N_i hingga mencapai ambang kerusakan kritis D = 1.</p>
  <details>
  <summary><h3>A. Hipotesis Linear Palmgren-Miner dan Arti Fisik Fraksi Siklus</h3></summary>
  <p><strong>Catatan:</strong> Formulasi klasik bahwa setiap tingkat tegangan menghabiskan sebagian kapasitas umur komponen secara proporsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis persamaan Miner dan menghitung indeks kerusakan kumulatif D.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Latar belakang historis Palmgren (1924) dan Miner (1945).</li>
    <li>Rasio siklus n_i / N_i pada setiap tingkat tegangan i.</li>
    <li>Syarat kegagalan teoritis ketika jumlah D = 1,0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_i (siklus): jumlah siklus aktual pada tingkat tegangan i; N_i (siklus): umur lelah murni dari kurva S-N pada tingkat tegangan i; D (-): indeks kerusakan kumulatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>D = sum(n_i / N_i) untuk i = 1 sampai k. Kegagalan diprediksi saat D >= 1 (atau D >= C_crit bila memakai nilai empiris konservatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja memikul n_1 = 20.000 siklus pada N_1 = 50.000 siklus, dan n_2 = 150.000 siklus pada N_2 = 500.000 siklus. Nilai D = 20.000/50.000 + 150.000/500.000 = 0,40 + 0,30 = 0,70. Komponen masih memiliki sisa fraksi teoritis 0,30 sebelum gagal. Latihan: berapa siklus tambahan n_3 yang diperbolehkan pada tingkat N_3 = 200.000 siklus agar D = 1,0? (kunci: 60.000 siklus).</p>
  <h4>Batas Cakupan</h4><p>Asumsi linear murni mengabaikan efek urutan beban (dibahas lengkap pada Bab 17 dan Bab 18).</p>
  <h4>Keterkaitan</h4><p>Mengambil input umur N_i dari Bab 11C (persamaan Basquin dengan tegangan ekivalen sigma_ar). <strong>Sumber:</strong> Miner, M. A. (1945), Cumulative Damage in Fatigue, Journal of Applied Mechanics, 12(3), A159-A164.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Umur N_i Tiap Blok Beban dengan Tegangan Rata-Rata Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kriteria Modified Goodman (sigma_ar,i) dengan aturan Palmgren-Miner dalam satu tabel kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memproses beberapa blok beban yang masing-masing memiliki (sigma_m,i, sigma_a,i) berlainan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Langkah 1: ubah setiap (sigma_m,i, sigma_a,i) menjadi sigma_ar,i.</li>
    <li>Langkah 2: cek apakah sigma_ar,i <= Se (N_i tak terbatas, fraksi = 0).</li>
    <li>Langkah 3: hitung N_i via Basquin dan jumlahkan n_i/N_i.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel kerja Miner: kolom i, sigma_m,i, sigma_a,i, sigma_ar,i, n_i, N_i, dan d_i = n_i/N_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sigma_ar,i <= Se (baja, model Miner standar), maka d_i = 0. Jika sigma_ar,i > Se, gunakan N_i = (sigma_ar,i/a)^(1/b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (a = 1458 MPa, b = -0,14379, Se = 200 MPa, Sut = 600 MPa). Blok 1: 10.000 siklus pada sigma_a = 190, sigma_m = 200 MPa -> sigma_ar,1 = 285,0 MPa -> N_1 = 85.152 siklus -> d_1 = 0,117. Blok 2: 500.000 siklus pada sigma_a = 140, sigma_m = 150 MPa -> sigma_ar,2 = 186,7 MPa (< 200 MPa) -> d_2 = 0. Total D = 0,117. Latihan: apakah Blok 2 benar-benar tidak merusak jika retak sudah mulai dari Blok 1? (kunci: lihat Subbab 15E).</p>
  <h4>Batas Cakupan</h4><p>Konservatif terhadap beban puncak jarang tetap perlu dicermati bila muncul LCF.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung Bab 11 (Basquin) dan Bab 15A (Miner). <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17) dan Bab 7 (Desain Poros), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Jumlah Pengulangan Blok (Repetisi B) hingga Gagal</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa banyak siklus misi kerja atau blok harian yang sanggup ditahan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah repetisi blok B dan menerjemahkannya ke jam atau tahun operasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Definisi D_blok sebagai kerusakan akibat satu kali urutan blok.</li>
    <li>Persamaan B = 1 / D_blok.</li>
    <li>Penggunaan faktor keamanan umur B_izin = B / n_umur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>D_blok (-): kerusakan total satu blok misi (misal 1 hari kerja atau 1000 km); B (-): jumlah repetisi blok hingga gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>B = 1 / sum(n_i / N_i)_blok. Jika satu blok setara T_blok jam, maka umur total = B * T_blok jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu blok misi harian (8 jam) memuat 500 siklus beban tinggi (N = 40.000) dan 4.000 siklus beban sedang (N = 400.000). D_blok = 500/40.000 + 4.000/400.000 = 0,0125 + 0,0100 = 0,0225. Maka B = 1 / 0,0225 = 44,4 hari kerja (setara 356 jam). Latihan: hitung umur dalam tahun jika 1 tahun = 250 hari kerja dan dipakai faktor keamanan umur 2,0 (kunci: 0,089 tahun atau sekitar 22 hari!).</p>
  <h4>Batas Cakupan</h4><p>B harus dievaluasi ulang jika pola kerja musiman atau beban puncak berubah.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada contoh spektrum kerja di Bab 16. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Modifikasi Kemiringan Miner untuk Blok di Bawah Se (Haibach/Miner Elementary)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa standar industri seperti Eurocode 3 dan FKM kadang tetap menghitung kerusakan di bawah Se.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami perbedaan Miner asli (cut-off di Se) dengan Miner modifikasi (kemiringan diperpanjang).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Fenomena penurunan batas lelah efektif akibat retak mikro dari blok tegangan tinggi.</li>
    <li>Perpanjangan kurva S-N di bawah Se tanpa garis mendatar (Miner elementer).</li>
    <li>Modifikasi Haibach dengan kemiringan berubah menjadi 2m - 1 (atau 1/(2|b|-1)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>m = -1/b (-): eksponen kemiringan kurva S-N; pada Haibach, bagian di bawah N = 10^6 memakai eksponen 2m - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sigma_ar,i < Se pada model Miner Elementer, tetap hitung N_i = (sigma_ar,i/a)^(1/b) sehingga d_i > 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (Se = 200 MPa, N_e = 10^6, b = -0,1438 atau m = 6,95). Jika ada 2x10^6 siklus pada sigma_ar = 175 MPa (< 200 MPa): Miner asli memberi d_i = 0. Miner elementer memberi N = 10^6 * (175/200)^(-6,954) = 2.530.941 siklus, sehingga d_i = 0,790! Latihan: mengapa model Miner asli bisa terlalu optimis pada beban bercampur? (kunci: mengabaikan pertumbuhan retak oleh beban kecil setelah inisiasi).</p>
  <h4>Batas Cakupan</h4><p>Konvensi kemiringan Haibach wajib mengikuti kode proyek (Eurocode 3 EN 1993-1-9 memakai m=3 lalu m=5 untuk sambungan las).</p>
  <h4>Keterkaitan</h4><p>Memberikan kesadaran standar industri modern melampaui model buku teks dasar. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Penurunan Kurva S-N Terkini (Model Shigley untuk Kerusakan Awal)</h3></summary>
  <p><strong>Catatan:</strong> Metode grafis untuk memprediksi sisa umur setelah terjadi kerusakan blok tinggi pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan pergeseran kurva S-N ke kiri-bawah setelah satu blok pra-beban.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pergeseran titik 10^3 siklus pada log-log S-N menurut pendekatan Shigley Bagian 6-17.</li>
    <li>Menghitung sisa umur N_2_sisa untuk tegangan di bawah Se awal.</li>
    <li>Keterbatasan praktis karena sifat empirisnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N_e_prime (siklus): batas lutut baru setelah kerusakan blok 1; S_e_prime_baru (MPa): batas daya tahan baru yang menurun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah n_1 siklus pada tingkat 1 (S_1, N_1), sisa kapasitas N_2_sisa dapat didekati lewat kurva S-N baru yang menghubungkan titik (n_1_sisa, S_1) dengan batas lelah yang telah terdegradasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen mengalami beban tinggi 70% dari umurnya (n_1/N_1 = 0,70). Menurut aturan Miner, sisa fraksi di tingkat kedua tinggal 0,30. Bila tingkat kedua semula berumur N_2 = 300.000 siklus, sisa umurnya adalah 90.000 siklus. Latihan: hitung ulang sisa umur bila beban awal ternyata menghabiskan 85% umur (kunci: 45.000 siklus).</p>
  <h4>Batas Cakupan</h4><p>Metode grafis Shigley bersifat heuristik; verifikasi uji sangat disarankan untuk komponen keselamatan kritis.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke pembahasan efek urutan beban di Bab 17. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17) dan Bab 7 (Desain Poros), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>F. Kesalahan Umum: Menggunakan Tegangan Maksimum Tunggal Menggantikan Tabel Miner</h3></summary>
  <p><strong>Catatan:</strong> Mengapa desain berdasarkan satu beban tertinggi atau satu beban rata-rata sama-sama meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi dengan angka mengapa spektrum beban harus diolah penuh dalam tabel Miner.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Risiko desain hanya berdasarkan beban puncak (terlalu boros bila jarang terjadi).</li>
    <li>Risiko desain hanya berdasarkan beban rata-rata (fatal bila puncak merusak cepat).</li>
    <li>Keseimbangan melalui penjumlahan fraksi siklus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan rata-rata tertimbang siklus vs kerusakan tertimbang siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai D dari tabel Miner lengkap terhadap hasil perhitungan jika seluruh siklus diasumsikan bekerja pada tegangan rata-rata spektrum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 100 siklus pada N = 1.000 (d = 0,10) + 99.900 siklus pada sigma_ar < Se (d = 0). Rata-rata tegangan sangat rendah sehingga tampak aman tak terbatas, padahal 100 siklus puncak sudah menghabiskan 10% umur! Latihan: berapa siklus puncak tersebut akan menggagalkan komponen secara penuh? (kunci: setelah 10 blok atau 1.000 siklus puncak).</p>
  <h4>Batas Cakupan</h4><p>Pada komponen yang selalu bekerja di bawah Se di setiap blok, desain amplitudo konstan sudah memadai.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan studi penghitungan fraksi umur di Bab 16. <strong>Sumber:</strong> Miner, M. A. (1945), Cumulative Damage in Fatigue, Journal of Applied Mechanics, 12(3), A159-A164.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan seluruh riwayat tegangan menjadi satu nilai lalu memasukkannya ke rumus S-N tanpa menghitung kerusakan masing-masing tingkat secara terpisah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Penghitungan Fraksi Umur Terpakai dan Sisa Umur pada Spektrum Terbatas</h2></summary>
<p><strong>Catatan:</strong> Menerapkan aturan Palmgren-Miner pada histogram beban nyata dari mesin kendaraan, pompa, atau struktur industri.</p>
  <details>
  <summary><h3>A. Membaca Histogram Blok Beban dan Mengonversi Persentase ke Siklus</h3></summary>
  <p><strong>Catatan:</strong> Mengubah data lapangan dalam bentuk persentase waktu atau kilometer menjadi jumlah siklus n_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel histogram beban lengkap dari catatan operasi mesin.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konversi persentase p_i menjadi fraksi alpha_i = p_i / 100.</li>
    <li>Hitung umur total N_total = 1 / sum(alpha_i / N_i).</li>
    <li>Keterkaitan dengan kecepatan putar atau frekuensi kerja berbeda tiap blok.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>alpha_i (-): fraksi jumlah siklus pada tingkat tegangan i terhadap total siklus (sum(alpha_i) = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>N_total = 1 / sum(alpha_i / N_i). Pastikan alpha_i adalah fraksi siklus, bukan semata fraksi waktu bila frekuensi tiap mode berubah!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin beroperasi pada 20% siklus tegangan tinggi (N_1 = 5x10^4), 30% sedang (N_2 = 5x10^5), dan 50% rendah (N_3 = 5x10^6). Nilai sum(alpha_i/N_i) = 0,00000470. Maka N_total = 212.766 siklus! Perhatikan bahwa 20% beban tinggi menyumbang 85,1% dari total kerusakan. Latihan: hitung ulang N_total jika beban tinggi dikurangi menjadi 10% dan dipindah ke beban rendah (kunci: 367.647 siklus).</p>
  <h4>Batas Cakupan</h4><p>Pengolahan sinyal acak mentah menjadi histogram (rainflow counting) berada di luar cakupan inti buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 15C ke bentuk data industri yang paling umum. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Sisa Umur Komponen Bekas Pakai (Residual Life Assessment)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan sisa jam kerja aman komponen yang sudah pernah beroperasi bertahun-tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sisa siklus yang tersisa ketika komponen dipindah ke kondisi kerja baru.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hitung kerusakan historis D_lama = sum(n_lama / N_lama).</li>
    <li>Tentukan sisa anggaran kerusakan D_sisa = D_crit - D_lama.</li>
    <li>Konversi D_sisa ke n_baru_max = D_sisa * N_baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>D_crit (-): batas kerusakan kritis desain (umumnya 1,0 nominal atau 0,5 konservatif).</p>
  <h4>Rumus &amp; prosedur</h4><p>n_baru_max = (D_crit - D_lama) * N_baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros mesin sudah bekerja 120.000 siklus pada N_lama = 400.000 siklus (D_lama = 0,30). Jika dipindah ke beban lebih berat dengan N_baru = 100.000 siklus dan target D_crit = 1,0, sisa umurnya = (1,0 - 0,30) * 100.000 = 70.000 siklus. Jika memakai batas konservatif D_crit = 0,70, sisa umurnya tinggal 40.000 siklus. Latihan: hitung sisa jam bila poros baru berputar 1000 rpm (kunci: 1,17 jam pada D_crit = 1,0).</p>
  <h4>Batas Cakupan</h4><p>Penilaian sisa umur komponen aktual wajib didampingi inspeksi tak merusak (NDT) untuk memastikan belum ada retak makro.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan Miner dengan keputusan pemeliharaan prediktif. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi Tingkat Beban Dominan melalui Diagram Pareto Kerusakan</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan perbaikan desain pada blok yang paling banyak menghabiskan umur komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase kontribusi kerusakan tiap blok beban.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kontribusi persen c_i = (d_i / D_total) * 100%.</li>
    <li>Mengapa 5% siklus tertinggi sering menyumbang > 80% total kerusakan.</li>
    <li>Dampak memangkas amplitudo blok dominan sebesar 10%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>c_i (%): persentase kontribusi kerusakan blok ke-i terhadap kerusakan total.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_i = [ (n_i / N_i) / sum(n_j / N_j) ] * 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari Subbab 16A, Blok 1 (d_1/alpha = 4,0e-6), Blok 2 (6,0e-7), Blok 3 (1,0e-7). Total = 4,7e-6. Kontribusi: Blok 1 = 85,1%, Blok 2 = 12,8%, Blok 3 = 2,1%. Artinya memperkecil beban puncak pada Blok 1 memberi peningkatan umur jauh lebih besar daripada menghilangkan Blok 3! Latihan: hitung ulang N_total jika Blok 1 saja yang umurnya digandakan menjadi 10^5 siklus (kunci: 370.370 siklus, naik 74%).</p>
  <h4>Batas Cakupan</h4><p>Analisis Pareto berlaku untuk ranking proporsional; tidak menggantikan pemeriksaan luluh statik.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat diagnostik utama untuk Bab 19. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17) dan Bab 7 (Desain Poros), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Sensitivitas Umur Total terhadap Variasi 10% Amplitudo Beban</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan betapa curamnya sensitivitas umur lelah terhadap kenaikan beban kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara numerik efek pangkat Basquin pada kenaikan tegangan 10%.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rasio umur N_baru / N_lama = (sigma_baru / sigma_lama)^(1/b).</li>
    <li>Untuk b tipikal sekitar -0,10 hingga -0,14, kenaikan tegangan 10% memangkas umur lebih dari separuh.</li>
    <li>Implikasi pada kontrol beban berlebih di lapangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>m = -1/b (-): eksponen kemiringan S-N (tipikal baja m = 7 hingga 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>N_baru / N_lama = (1 + delta)^(-m), dengan delta adalah fraksi kenaikan tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja dengan m = 8 (b = -0,125), kenaikan tegangan hanya 10% (delta = 0,10) memangkas umur menjadi (1,10)^(-8) = 0,467 kali umur semula (hilang 53,3% umur!). Latihan: hitung sisa persen umur jika tegangan naik 20% dengan m = 8 (kunci: hanya 23,3% tersisa).</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas sesungguhnya bisa lebih besar bila kenaikan beban melewati batas luluh lokal.</p>
  <h4>Keterkaitan</h4><p>Menekankan pentingnya akurasi pengukuran beban dan perhitungan Kf di Bab 10. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Faktor Keamanan Desain Berbasis Umur vs Berbasis Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan faktor keamanan umur (n_N) dari faktor keamanan tegangan (n_sigma).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaporkan kedua jenis faktor keamanan secara jelas tanpa mencampurkannya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hubungan n_N = (n_sigma)^m.</li>
    <li>Mengapa n_N = 2,0 tidak seaman n_sigma = 2,0.</li>
    <li>Standar praktik perancangan yang menyarankan n_sigma >= 1,5.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n_sigma (-): faktor keamanan tegangan; n_N (-): faktor keamanan umur (rasio siklus gagal terhadap siklus desain).</p>
  <h4>Rumus &amp; prosedur</h4><p>n_N = N_prediksi / N_target. Untuk menyetarakan dengan faktor keamanan tegangan: n_sigma ≈ n_N^(1/m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk m = 8, bila laporan hanya menulis faktor keamanan umur n_N = 2,0, maka margin terhadap kenaikan tegangan hanyalah 2^(1/8) = 1,091 (hanya 9,1% cadangan tegangan!). Sebaliknya, n_sigma = 1,5 setara dengan n_N = 1,5^8 = 25,6. Latihan: hitung n_sigma setara untuk n_N = 5,0 pada m = 8 (kunci: 1,223).</p>
  <h4>Batas Cakupan</h4><p>Jangan membandingkan n_N dari satu proyek dengan n_sigma dari proyek lain.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis histogram linear Miner sebelum mengkritisi kelemahan model linear pada Bab 17. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 9, Wiley.</p>
  <h4>Kesalahan umum</h4><p>Menganggap faktor keamanan umur 2 kali lipat berarti komponen aman menahan beban 2 kali lebih besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Efek Urutan Beban dan Keterbatasan Model Linear Miner</h2></summary>
<p><strong>Catatan:</strong> Membahas mengapa hasil pengujian nyata sering menyimpang dari D = 1 akibat interaksi urutan beban tinggi-ke-rendah dan rendah-ke-tinggi.</p>
  <details>
  <summary><h3>A. Urutan Tinggi-ke-Rendah (H-L): Mengapa D Gagal Sering Kurang dari 1</h3></summary>
  <p><strong>Catatan:</strong> Fenomena eksperimental ketika beban berat di awal mempercepat kegagalan pada beban ringan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme fisik dan risiko tidak konservatif Miner pada urutan H-L.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Beban tinggi di awal dengan cepat menumbuhkan inti retak mikro.</li>
    <li>Beban rendah selanjutnya langsung masuk tahap perambatan retak.</li>
    <li>Rentang eksperimen tipikal nilai jumlah D_crit = 0,4 hingga 0,8 pada urutan H-L.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Urutan H-L (High-to-Low): blok tegangan tinggi mendahului blok tegangan rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk desain aman pada urutan H-L tanpa uji khusus, perancang kerap menerapkan batas ambang D_izin = 0,50 (bahkan 0,25 hingga 0,30 di beberapa kode las).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji dua blok baja pada urutan H-L: blok tinggi dijalankan n_1/N_1 = 0,40. Prediksi linear Miner mengharapkan sisa blok rendah n_2/N_2 = 0,60, tetapi uji nyata gagal saat n_2/N_2 = 0,35 (total D = 0,75 < 1,0!). Latihan: jika desain memakai batas aman D_izin = 0,50, apakah masih tersisa umur blok rendah setelah n_1/N_1 = 0,40? (kunci: ya, tersisa 0,10).</p>
  <h4>Batas Cakupan</h4><p>Model kuantitatif yang memprediksi nilai D < 1 pada H-L dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kritik asumsi linear dari Bab 15A. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>B. Urutan Rendah-ke-Tinggi (L-H): Efek Penguatan (Coaxing) dan D > 1</h3></summary>
  <p><strong>Catatan:</strong> Mengapa blok beban rendah di awal kadang justru membuat komponen hidup lebih lama dari prediksi Miner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme pengerasan regangan dan mengapa D dapat mencapai 1,2 hingga 1,5 pada urutan L-H.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tahap inisiasi retak yang lambat pada tegangan rendah.</li>
    <li>Efek coaxing pada baja karbon yang mengalami penuaan regangan.</li>
    <li>Mengapa desain tetap dilarang mengandalkan D > 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Urutan L-H (Low-to-High): blok tegangan rendah mendahului blok tegangan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara konservatif dalam desain rekayasa, tetap batasi jumlah fraksi D <= 1,0 walaupun pola pembebanan diasumsikan L-H.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian urutan L-H dengan n_1/N_1 = 0,50 pada beban rendah dapat bertahan hingga n_2/N_2 = 0,85 pada beban tinggi (total D = 1,35). Namun jika satu kali beban tinggi menyelinap di awal, kondisi kembali ke H-L yang berbahaya. Latihan: sebutkan alasan mengapa standar tidak membolehkan nilai D = 1,35 untuk desain umum (kunci: ketidakpastian urutan riil di lapangan).</p>
  <h4>Batas Cakupan</h4><p>Efek coaxing sangat lemah atau hilang pada paduan aluminium.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan pembanding langsung terhadap Subbab 17A. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>C. Perlambatan Retak akibat Overload Sesaat dan Tegangan Sisa Tekan</h3></summary>
  <p><strong>Catatan:</strong> Kasus khusus ketika satu lonjakan beban sangat besar justru menunda perambatan retak sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kerusakan inisiasi cepat oleh H-L dengan perlambatan retak oleh overload tunggal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pembentukan zona plastis tekan di ujung retak pasca-overload tarik.</li>
    <li>Fenomena crack retardation pada komponen berretak.</li>
    <li>Mengapa efek ini berbeda pada spesimen mulus vs bertakik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Zona plastis ujung retak: area luluh tarik yang saat beban dilepas ditekan balik oleh material elastis di sekelilingnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk desain elemen mesin tanpa retak awal, jangan mengandalkan overload untuk memperpanjang umur karena overload dapat memicu luluh global (Bab 6D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja (Sy = 400 MPa) dengan retak mikro menerima overload tarik sesaat yang menciptakan tegangan sisa tekan di ujung retak sehingga laju tumbuh retak turun selama 10^4 siklus berikutnya. Namun jika overload terlalu besar (melebihi batas luluh bersih penampang), komponen langsung berubah bentuk. Latihan: ke buku mana analisis perambatan retak detail dirujuk? (kunci: Buku 46).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme penutupan retak dan persamaan Paris adalah cakupan penuh Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas tegas cakupan antara Buku 43 dan Buku 46. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Rentang Empiris Nilai D Kritis dalam Literatur dan Standar Industri</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rentang realistis D_crit di berbagai kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih faktor ambang kerusakan D_crit yang sesuai dengan tingkat ketidakpastian spektrum.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mengapa pengujian laboratorium rata-rata menunjukkan rentang D antara 0,7 hingga 1,3 (dan ekstrem 0,25 hingga 4,0).</li>
    <li>Rekomendasi D_crit dalam standar Eurocode 3, DNV, dan pedoman penerbangan.</li>
    <li>Hubungan antara tingkat redundansi struktur dan nilai D_izin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>D_izin (-): ambang kerusakan maksimum yang diperbolehkan dalam perhitungan desain (juga disebut DFF atau Design Fatigue Factor terbalik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam kode lepas pantai (misal DNV-RP-C203), DFF = 1 hingga 10 dipakai (artinya D_izin = 1/DFF = 0,10 hingga 1,0 tergantung aksesibilitas inspeksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sambungan struktur tak dapat diinspeksi di bawah air mensyaratkan DFF = 10 (D_izin = 0,10). Jika perhitungan Miner satu siklus masa pakai memberi D_hitung = 0,08, struktur aman (0,08 <= 0,10). Jika D_hitung = 0,22, struktur wajib dipertebal. Latihan: berapa D_izin untuk struktur darat yang mudah diinspeksi dengan DFF = 3? (kunci: 0,333).</p>
  <h4>Batas Cakupan</h4><p>Aturan kode spesifik selalu mengungguli angka buku teks umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan nilai konservatif untuk penentuan umur di Bab 19. <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 9, Wiley.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Aturan Miner Linear Masih Sangat Andal Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan batas praktis penggunaan model Miner di dunia rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi pembebanan nyata tempat Miner bekerja akurat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Riwayat beban acak stasioner yang tercampur merata tanpa blok terpisah ekstrem.</li>
    <li>Semua blok tegangan berada cukup jauh di atas batas luluh.</li>
    <li>Kombinasi dengan kalibrasi eksperimen komponen skala penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Beban tercampur merata: blok-blok berulang ribuan kali sehingga perbedaan urutan awal merata secara statistik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika komponen mengalami ribuan pengulangan blok pendek berurutan (B >> 100), galat efek urutan cenderung saling meniadakan dan Miner kembali mendekati akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros kendaraan yang melewati 10.000 siklus campuran aspal mulus-kasar setiap 100 km memiliki ribuan pengulangan blok selama 200.000 km. Dalam kasus ini, Miner linear dengan D_izin = 0,5 hingga 1,0 merupakan metode standar industri. Latihan: bandingkan dengan kasus komponen yang hanya mengalami 1 blok H-L panjang sebelum patah (kunci: gunakan model non-linear Bab 18).</p>
  <h4>Batas Cakupan</h4><p>Tetap wajib mengecek kemungkinan beban kejut ekstrem di luar spektrum normal.</p>
  <h4>Keterkaitan</h4><p>Membuka pembahasan model non-linear Manson-Halford di Bab 18. <strong>Sumber:</strong> Miner, M. A. (1945), Cumulative Damage in Fatigue, Journal of Applied Mechanics, 12(3), A159-A164.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pendekatan Damage Curve Manson-Halford untuk Urutan Dua Tingkat</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan alternatif non-linear yang mampu menangkap fenomena D < 1 pada urutan H-L dan D > 1 pada urutan L-H.</p>
  <details>
  <summary><h3>A. Persamaan Eksponen Damage Curve untuk Dua Blok Beban</h3></summary>
  <p><strong>Catatan:</strong> Formulasi non-linear Manson-Halford yang menggantikan garis lurus Miner dengan kurva pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi siklus gagal blok kedua pada pengujian dua tingkat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konsep kurva kerusakan D = (n/N)^q dengan eksponen q bergantung pada N.</li>
    <li>Persamaan hubungan dua blok: (n_1/N_1)^((N_1/N_2)^0,4) + (n_2/N_2) = 1.</li>
    <li>Mengapa eksponen ini menghasilkan D < 1 untuk H-L dan D > 1 untuk L-H.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p = (N_1 / N_2)^0,4 (-): eksponen interaksi urutan beban Manson-Halford (untuk orde N_1, N_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus prediksi sisa fraksi blok kedua: n_2/N_2 = 1 - (n_1/N_1)^((N_1/N_2)^0,4).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: urutan H-L dengan N_1 = 10.000 siklus, N_2 = 1.000.000 siklus, dan n_1/N_1 = 0,50. Nilai p = (10^4 / 10^6)^0,4 = (0,01)^0,4 = 0,1585. Maka (n_1/N_1)^p = 0,50^0,1585 = 0,8960, sehingga sisa fraksi n_2/N_2 = 0,1040 dan total D = 0,604 (jauh di bawah 1,0!). Latihan: hitung ulang jika urutan dibalik menjadi L-H (kunci: p = 6,31, total D sekitar 1,49).</p>
  <h4>Batas Cakupan</h4><p>Model asli dirancang untuk regangan-umur/multi-blok berurutan; angka eksponen 0,4 bersifat empiris dan dapat bervariasi antar material.</p>
  <h4>Keterkaitan</h4><p>Menjawab secara matematis fenomena kualitatif Bab 17A dan 17B. <strong>Sumber:</strong> Manson, S. S., & Halford, G. R. (1981), Practical Implementation of the Double Linear Damage Rule and Damage Curve Approach for Treating Cumulative Fatigue Damage, International Journal of Fracture, 17(2), 169-192.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Numerik Prediksi Miner vs Manson-Halford pada Rasio N_1/N_2</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seberapa jauh penyimpangan Miner seiring makin lebarnya perbedaan kedua tingkat tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sensitivitas total D terhadap rasio N_1/N_2.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rasio dekat (N_1/N_2 = 0,5) -> Manson-Halford hampir sama dengan Miner.</li>
    <li>Rasio lebar (N_1/N_2 = 0,001) -> penyimpangan ekstrem.</li>
    <li>Kapan model linear cukup memadai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio umur blok R_N = N_1 / N_2 (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi D_total = x + (1 - x^(R_N^0,4)) pada x = n_1/N_1 = 0,50 untuk variasi R_N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x = 0,50: bila R_N = 1,0 maka D = 1,000; bila R_N = 0,1 maka p = 0,398, D = 0,741; bila R_N = 0,01 maka D = 0,604; bila R_N = 0,001 maka p = 0,063, D = 0,543. Latihan: pada R_N berapa D_total mulai turun di bawah 0,70? (kunci: sekitar R_N < 0,059).</p>
  <h4>Batas Cakupan</h4><p>Jangan menerapkan persamaan H-L jika blok pertama hanya terdiri dari beberapa siklus luluh statik.</p>
  <h4>Keterkaitan</h4><p>Memperkuat dasar keputusan apakah cukup memakai Miner di Bab 17E. <strong>Sumber:</strong> Manson, S. S., & Halford, G. R. (1981), Practical Implementation of the Double Linear Damage Rule and Damage Curve Approach for Treating Cumulative Fatigue Damage, International Journal of Fracture, 17(2), 169-192.</p>
  </details>
  <details>
  <summary><h3>C. Perluasan ke Urutan Tiga Blok Beban secara Rekursif</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip Damage Curve dari blok 1 ke blok 2 lalu ke blok 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak posisi kerusakan ekivalen secara berurutan pada tiga tingkat tegangan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konversi kerusakan akhir blok 1 ke fraksi ekivalen blok 2.</li>
    <li>Penjumlahan n_2/N_2 aktual dengan fraksi ekivalen tersebut.</li>
    <li>Penerusan ke blok 3 menggunakan eksponen (N_2/N_3)^0,4.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>x_2,eq (-): fraksi siklus ekivalen pada tingkat 2 setelah memikul blok 1; x_2,tot = x_2,eq + n_2/N_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>x_2,eq = (n_1/N_1)^((N_1/N_2)^0,4); lalu x_3,eq = (x_2,eq + n_2/N_2)^((N_2/N_3)^0,4); sisa blok 3 = 1 - x_3,eq.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: N_1 = 10^4 (n_1/N_1 = 0,20), N_2 = 10^5 (n_2/N_2 = 0,20), N_3 = 10^6. Diperoleh x_2,eq = 0,20^(0,1^0,4) = 0,527. Maka x_2,tot = 0,727. Lalu x_3,eq = (x_2,tot)^(0,1^0,4) = 0,881. Sisa fraksi blok 3 = 0,119 (sangat kecil dibanding Miner 0,60!). Latihan: bandingkan total fraksi kegagalan Manson-Halford terhadap batas Miner linear D = 1,0 (kunci: Manson-Halford gagal pada D = 0,20 + 0,20 + 0,119 = 0,519, sedangkan Miner linear memprediksi sisa blok 3 = 0,600).</p>
  <h4>Batas Cakupan</h4><p>Sangat sensitif terhadap galat nilai N_i; cocok sebagai analisis banding forensik atau riset lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengeneralisasi Subbab 18A ke urutan tiga tingkat. <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Double Linear Damage Rule (DLDR) secara Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan dua tahap linear: inisiasi retak (Fase I) dan perambatan retak (Fase II).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami gagasan di balik DLDR tanpa tenggelam dalam kompleksitas numerik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mengapa satu kurva S-N sebenarnya menggabungkan dua mekanisme fisik.</li>
    <li>Titik transisi Fase I ke Fase II yang bergantung pada tingkat tegangan.</li>
    <li>Keunggulan DLDR dibanding Miner tunggal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N_I (siklus): umur tahap inisiasi retak mikro; N_II (siklus): umur tahap perambatan retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara konseptual, blok pertama merusak Fase I lalu Fase II secara berurutan; kegagalan terjadi ketika sum(n_i/N_I,i) = 1 dan sum(n_i/N_II,i) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tegangan tinggi, retak bisa mulai sangat cepat (misal 20% umur) sehingga 80% sisanya adalah perambatan. Pada tegangan rendah, inisiasi dapat memakan 80% umur. Perbedaan proporsi inilah yang menyebabkan efek urutan H-L merugikan. Latihan: sebutkan manfaat praktis memahami pemisahan ini untuk jadwal inspeksi (kunci: inspeksi NDT difokuskan pada fase perambatan sebelum gagal).</p>
  <h4>Batas Cakupan</h4><p>Detail penentuan parameter empiris DLDR untuk paduan tertentu dirujuk ke publikasi asli Manson & Halford.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kelelahan S-N (Buku 43) dengan mekanika retak (Buku 46). <strong>Sumber:</strong> Manson, S. S., & Halford, G. R. (1981), Practical Implementation of the Double Linear Damage Rule and Damage Curve Approach for Treating Cumulative Fatigue Damage, International Journal of Fracture, 17(2), 169-192.</p>
  </details>
  <details>
  <summary><h3>E. Keputusan Model: Miner vs Manson-Halford dalam Praktik Desain</h3></summary>
  <p><strong>Catatan:</strong> Kriteria praktis memilih kesederhanaan industri vs ketelitian urutan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih model akumulasi kerusakan yang proporsional dengan ketersediaan data dan risiko proyek.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Penggunaan Miner + D_izin konservatif untuk spektrum acak tercampur.</li>
    <li>Penggunaan Manson-Halford untuk investigasi kegagalan urutan dua/tiga blok ekstrem.</li>
    <li>Pentingnya uji validasi bila komponen sangat kritis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan rekayasa pragmatis: hindari mengandalkan model non-linear tanpa verifikasi data material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Miner sebagai standar utama dengan faktor keamanan memadai; jalankan Manson-Halford sebagai cek sensitivitas jika riwayat beban didominasi urutan H-L berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen mengalami 1 blok beban tinggi (20% umur) diikuti beban rendah hingga habis. Miner memprediksi sisa 80%, Manson-Halford memprediksi sisa 35% (R_N = 0,01). Solusi desain aman: gunakan D_izin = 0,30 atau perkuat komponen agar beban rendah turun di bawah Se. Latihan: mana yang harus dipilih jika tidak ada kepastian urutan blok? (kunci: Miner dengan D_izin konservatif <= 0,5).</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti perangkat lunak analisis fatigue spektrum acak penuh (FE-safe/nCode).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan menuju bab penutup keputusan desain (Bab 19). <strong>Sumber:</strong> Stephens et al. (2001), Metal Fatigue in Engineering, ed. ke-2, Bab 9, Wiley.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Penutup dan Keputusan Desain: Revisi Geometri, Material, atau Pra-Beban</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan seluruh metode Buku 43 dalam satu alur evaluasi desain menyeluruh dan perbandingan opsi perbaikan biaya-efektif.</p>
  <details>
  <summary><h3>A. Skenario Kasus Lengkap: Poros Mixer Berbeban Kombinasi dan Dua Blok</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan DE-Goodman, DE-Langer, dan aturan Miner dalam satu studi kasus industri terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedah spesifikasi poros mixer dari awal hingga keluar putusan lulus atau gagal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Input material AISI 1045, faktor Marin, dan geometri bahu poros.</li>
    <li>Evaluasi beban normal (blok 1) vs beban pengadukan berat (blok 2).</li>
    <li>Pemeriksaan luluh statik dan umur kumulatif Miner.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Skenario kerja: 90% siklus pada beban normal dan 10% siklus pada beban berat (momen dan torsi naik 50%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sigma_a_prime dan sigma_m_prime tiap blok, cek n_y puncak, ubah ke sigma_ar via Goodman, lalu hitung D untuk target 10^7 siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros d = 36 mm (Se = 210 MPa, Sut = 620 MPa, Sy = 420 MPa, Kf = 1,70, Kfs = 1,40). Blok normal: M_a = 310 N.m, T_m = 400 N.m memberi sigma_a_prime = 115,1 MPa, sigma_m_prime = 105,9 MPa, sehingga n_f = 1,391 (aman). Blok berat (+50%): M_a = 465 N.m, T_m = 600 N.m memberi sigma_a_prime = 172,6 MPa, sigma_m_prime = 158,8 MPa, sehingga n_f turun menjadi 0,928 (gagal lelah; umur terbatas). Latihan: hitung n_y pada blok berat (kunci: n_y = 420 / (172,6 + 158,8) = 1,27, tidak luluh statik namun patah lelah).</p>
  <h4>Batas Cakupan</h4><p>Menjadi data dasar yang akan dioptimalkan melalui tiga opsi pada Subbab 19B hingga 19D.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan seluruh alat dari Bab 3, Bab 6, Bab 10, Bab 13, dan Bab 15. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17) dan Bab 7 (Desain Poros), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>B. Opsi 1: Memperbesar Jari-Jari Fillet untuk Menurunkan Kf</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dampak perbaikan geometri murah tanpa menambah diameter poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lonjakan n_f akibat peningkatan jari-jari fillet bahu poros.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Biaya rendah karena hanya mengubah tool radius pembubutan.</li>
    <li>Penurunan Kf dari 1,70 menjadi 1,30 dan Kfs dari 1,40 menjadi 1,18.</li>
    <li>Batas ruang ketika ukuran bahu dudukan bantalan sudah mentok.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi geometri: kenaikan n_f per nol persen tambahan massa poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang nilai DE-Goodman menggunakan nilai Kf dan Kfs baru tanpa mengubah diameter d = 36 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada blok berat Subbab 19A (M_a = 465 N.m, T_m = 600 N.m, d = 36 mm), jika Kf turun 1,70 menjadi 1,30 dan Kfs turun 1,40 menjadi 1,18, maka sigma_a_prime turun ke 132,0 MPa dan sigma_m_prime turun ke 133,9 MPa. Faktor keamanan blok berat naik dari 0,928 menjadi 1,184 (lulus &gt; 1,15). Latihan: apakah perubahan fillet juga memperpanjang umur Miner menjadi tak terbatas? (kunci: ya, karena n_f &gt; 1,0).</p>
  <h4>Batas Cakupan</h4><p>Perbesar fillet hanya jika masih cukup bidang sandar bagi ring dalam bantalan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan hubungan geometri-takik dari Buku 39 dan Bab 10. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17) dan Bab 7 (Desain Poros), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>C. Opsi 2: Memperbesar Diameter Poros vs Pengaruh Berat dan Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi opsi klasik menaikkan ukuran diameter d terhadap efek pangkat tiga d^3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung diameter minimum baru dan penalti massa serta biaya komponen pendamping.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Keunggulan daya tahan karena tegangan turun sebanding 1/d^3.</li>
    <li>Dampak peningkatan diameter terhadap harga bantalan, seal, dan rumah bantalan.</li>
    <li>Koreksi faktor ukuran k_b setelah diameter membesar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio penalti massa poros = (d_baru / d_lama)^2; rasio penurunan tegangan ≈ (d_lama / d_baru)^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih diameter standar lebih besar (misal 40 mm), perbarui faktor k_b, lalu hitung ulang n_f blok berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memperbesar poros Subbab 19A dari 36 mm ke 40 mm mengurangi tegangan sebesar 27,1% dan menaikkan n_f blok berat dari 0,928 menjadi 1,273 (sebelum koreksi ulang k_b). Penalti massa poros adalah +23,5%, namun juga memaksa penggantian bantalan ukuran lebih besar. Latihan: cek persentase penurunan k_b dari d = 36 mm ke d = 40 mm (kunci: -1,1%).</p>
  <h4>Batas Cakupan</h4><p>Pilihan tepat bila modifikasi fillet tidak memungkinkan atau beban masa depan diprediksi masih naik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan iterasi faktor ukuran dari Subbab 13E. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17) dan Bab 7 (Desain Poros), McGraw-Hill.</p>
  </details>
  <details>
  <summary><h3>D. Opsi 3: Peningkatan Mutu Material atau Shot Peening Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menilai trade-off ketika geometri tidak boleh berubah sama sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan upgrade baja AISI 1045 ke baja paduan AISI 4140 QT terhadap opsi geometri.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kenaikan Sut, Sy, dan Se dari pergantian material atau heat treatment.</li>
    <li>Peringatan kenaikan sensitivitas takik q pada baja sangat keras.</li>
    <li>Pilihan perlakuan shot peening lokal di sekitar fillet.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Trade-off biaya-kinerja: rasio harga material per kg dibanding rasio kenaikan n_f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kembali Se_prime dan k_a pada material baru, pastikan n_f blok berat melampaui target tanpa memicu kerapuhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti AISI 1045 (Sut = 620 MPa, Se = 210 MPa) dengan AISI 4140 QT (Sut = 950 MPa, Se = 290 MPa setelah k_a dan k_b) langsung menaikkan n_f blok berat (d = 36 mm, Kf = 1,70, Kfs = 1,40, M_a = 465 N.m, T_m = 600 N.m) dari 0,928 menjadi 1,312 tanpa mengubah ukuran bantalan maupun rumah poros. Latihan: sebutkan satu risiko utama bila kekerasan baja dinaikkan terlalu ekstrem (kunci: sensitivitas takik q meningkat dan material menjadi lebih rapuh).</p>
  <h4>Batas Cakupan</h4><p>Periksa ketersediaan stok lokal dan biaya permesinan sebelum mengunci material eksotis.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan opsi material dengan Bab 8C (tegangan sisa) dan Buku 42 (faktor Marin). <strong>Sumber:</strong> Dowling (2013), Mechanical Behavior of Materials, ed. ke-4, Bab 9-10, Pearson.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Keputusan Akhir dan Jembatan Menuju Buku 44 hingga Buku 46</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 43 dengan format matriks pilihan desain dan batas pemindahan materi ke buku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel keputusan desain berbasis skor teknis-ekonomi serta memahami peta kelanjutan seri buku.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rekap perbandingan tiga opsi perbaikan (Fillet vs Diameter vs Material).</li>
    <li>Rekomendasi urutan prioritas: (1) Fillet, (2) Perlakuan permukaan/Material, (3) Perbesaran diameter.</li>
    <li>Pemetaan batas ke Buku 44 (Termal/Creep), Buku 45 (Korosi/Aus), dan Buku 46 (Mekanika Retakan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Seri Buku Kekuatan Material: Buku 42 (Kurva S-N & Marin), Buku 43 (Goodman/Miner), Buku 44-46 (Mekanisme Kegagalan Lanjut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan opsi dari biaya terendah dengan dampak kenaikan n_f tertinggi yang masih memenuhi batas ruang dan keandalan proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada poros mixer Subbab 19A, Opsi 1 (revisi fillet ke jari-jari lebih besar) dipilih sebagai solusi nomor satu karena mengangkat n_f blok berat dari 0,928 menjadi 1,184 dengan biaya permesinan minimal dan nol tambahan massa. Jika ruang bantalan tak mengizinkan, Opsi 3 (AISI 4140 QT, n_f = 1,312) dipilih. Latihan: buat justifikasi satu kalimat kapan buku lanjutan tentang mekanika retakan (Buku 46) wajib digunakan (kunci: ketika komponen sudah terdeteksi memiliki retak awal atau cacat las melalui NDT).</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 43; seluruh analisis kelelahan beban acak spektrum penuh dan mekanika retak (LEFM, Paris Law) diteruskan ke buku seri selanjutnya.</p>
  <h4>Keterkaitan</h4><p>Menyatukan benang merah dari Bab 1 hingga Bab 19 dan mengarahkan pembaca ke kelanjutan seri di Pustaka-Media/Stepping-Stone. <strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's Mechanical Engineering Design, ed. ke-11, Bab 6 (Bagian 6-17) dan Bab 7 (Desain Poros), McGraw-Hill.</p>
  </details>
</details>

