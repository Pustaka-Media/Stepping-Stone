<h1>GD&amp;T: Posisi, Datum, dan Profil</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Geometrical Dimensioning and Tolerancing (GD&amp;T) berdasarkan ISO 1101:2017 dan ASME Y14.5-2018: simbol-simbol geometri (form, orientation, location, profile, runout); datum dan Datum Reference Frame (DRF 3-2-1); true position, runout, dan penggantian concentricity/symmetry; modifier MMC/LMC/RFS, bonus tolerance, dan virtual condition; profil 2D/3D dan composite control; analisis stack-up 1D dengan GD&amp;T; perbedaan praktis ASME vs ISO; pengantar MBD/PMI; serta jembatan inspeksi ke CMM. TIDAK membahas toleransi ukuran linear dasar dan suaian poros-lubang penuh (milik Buku 26), tidak membahas pemrograman dan pengoperasian CMM 3D penuh (milik Buku 28), tidak membahas perhitungan ketidakpastian GUM lengkap (milik Buku 23), dan tidak membahas desain fungsional produk penuh.</p>

<details>
<summary><h2>Bab 1: Fondasi GD&amp;T dan Bahasa Gambar Geometris</h2></summary>
<p><em>Catatan:</em> Memahami keterbatasan dimensi koordinat plus-minus serta peran GD&amp;T dalam menyatukan desain, produksi, dan inspeksi.</p>
  <details>
  <summary><h3>A. Mengapa Dimensi Koordinat (+/-) Tidak Cukup</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kelemahan zona toleransi persegi pada perakitan pola lubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara matematis keunggulan zona silinder GD&amp;T dibanding zona kotak koordinat.</p>
  <h4>Poin bahasan</h4><p>Zona persegi +/- memotong ruang aman di sudut diagonal sehingga menolak komponen yang sebenarnya masih bisa dirakit.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas zona silinder = pi/4 x d^2; luas zona kotak = s^2; rasio tambahan area = 57%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung sisi kotak koordinat s = T_pos / akar(2). (2) Bandingkan luas kotak s^2 dengan luas lingkaran pi x (T_pos/2)^2. (3) Hitung persen tambahan zona aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Toleransi posisi diametral 0,20 mm setara dengan kotak koordinat +/-0,071 mm (sisi 0,141 mm). Luas lingkaran = 0,0314 mm^2 dibanding kotak = 0,0200 mm^2 (+57% lebih luas tanpa mengubah fungsi). Latihan: untuk zona silinder 0,50 mm, hitung sisi kotak +/- yang masih muat di dalamnya (kunci: 0,50 / akar(2) = 0,354 mm atau +/-0,177 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran linear dasar dan suaian poros-lubang (Buku 26).</p>
  <h4>Keterkaitan</h4><p>Alasan utama industri beralih ke GD&amp;T. Sumber: ASME Y14.5-2018; Cogorno (2011), Bab 1.</p>
  </details>
  <details>
  <summary><h3>B. ISO 1101:2017 vs ASME Y14.5-2018</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua standar GD&amp;T utama dunia agar tidak terjadi salah tafsir gambar lintas negara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan aturan amplop (envelope principle) serta simbol concentricity/symmetry.</p>
  <h4>Poin bahasan</h4><p>ASME Y14.5-2018 memakai Rule #1 (envelope) secara default dan menghapus simbol concentricity/symmetry; ISO 1101:2017 memakai prinsip independensi.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO = Independency Principle (perlu simbol E dalam lingkaran untuk envelope); ASME = Rule #1 default.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca blok judul gambar untuk memastikan standar acuan. (2) Cek apakah Rule #1 berlaku pada ukuran fitur. (3) Sesuaikan metode inspeksi (2-titik vs mating size).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah poros 25 +/-0,1 mm di bawah ISO 1101 hanya membatasi ukuran lokal 2-titik, sehingga bisa melengkung 0,15 mm selama lokalnya 25,0 mm; di bawah ASME Y14.5, total diameter kawin maksimum terkunci di 25,1 mm. Latihan: jika lubang 30 +/-0,2 mm dibuat sesuai ASME Y14.5 dan berdiameter aktual 29,8 mm (MMC), berapa maksimum kelengkungan yang masih diizinkan oleh Rule #1? (kunci: 0,0 mm, harus lurus sempurna).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar gambar elektrik IEC.</p>
  <h4>Keterkaitan</h4><p>Wajib dicek sebelum menafsirkan gambar vendor global. Sumber: ISO 1101:2017 Klausul 1; ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>C. Anatomi Feature Control Frame (FCF)</h3></summary>
  <p><strong>Catatan:</strong> Membaca urutan kotak simbol, nilai toleransi, modifier, dan datum dari kiri ke kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan instruksi geometris lengkap hanya dari satu bingkai persegi panjang.</p>
  <h4>Poin bahasan</h4><p>Kotak 1 = simbol karakteristik; Kotak 2 = bentuk zona, nilai, modifier; Kotak 3-5 = datum primer, sekunder, tersier.</p>
  <h4>Definisi &amp; notasi</h4><p>FCF = Feature Control Frame; TED / Basic Dimension = dimensi eksak dalam kotak tanpa toleransi langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi simbol di kotak kiri. (2) Baca diameter/lebar zona toleransi dan simbol M/L/P. (3) Baca urutan datum A, B, C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bingkai [Posisi | dia. 0,25 (M) | A | B | C], kotak pertama adalah posisi, kedua adalah zona silinder 0,25 mm pada MMC, dan datum dibaca berurutan A (primer), B (sekunder), C (tersier). Latihan: jika modifier (M) memberi bonus 0,10 mm, berapa total toleransi posisi aktual? (kunci: 0,35 mm).</p>
  <h4>Batas Cakupan</h4><p>Pemrograman CMM untuk membaca FCF otomatis dibahas pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Pintu masuk membaca setiap gambar GD&amp;T. Sumber: ISO 1101:2017 Klausul 6; Cogorno (2011), Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Lima Kelompok Karakteristik Geometris</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan seluruh simbol GD&amp;T ke dalam 5 keluarga fungsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kontrol bentuk, profil, orientasi, lokasi, dan runout dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Form (tanpa datum), Profile (opsional datum), Orientation (perlu datum), Location (perlu datum), Runout (datum sumbu).</p>
  <h4>Definisi &amp; notasi</h4><p>14 simbol klasik ISO 1101 (ASME 2018 memakai 12 simbol setelah menghapus concentricity dan symmetry).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan apakah fitur dikendalikan sendiri (Form) atau relatif terhadap datum (Orientation/Location/Runout). (2) Pilih simbol paling spesifik. (3) Hindari menggabungkan dua kontrol redundan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10 simbol pada gambar flensa pompa, 2 kontrol Form (flatness, cylindricity = 20%), 2 Orientation (perpendicularity, parallelism = 20%), 4 Location (position = 40%), dan 2 Runout (20%) sehingga 80% kontrol memerlukan datum. Latihan: bila 12 dari 15 simbol di gambar memerlukan datum, berapa persen yang merupakan kontrol non-Form? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran kekasaran permukaan mikro (Ra/Rz) dibahas pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Peta besar seluruh bab Buku 27. Sumber: ISO 1101:2017 Tabel 3-4.</p>
  </details>
  <details>
  <summary><h3>E. Basic Dimension (TED) dan Hierarki Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran dimensi teoritis eksak yang selalu dibingkai kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan basic dimension (tanpa toleransi +/-) dari toleransi umum blok judul.</p>
  <h4>Poin bahasan</h4><p>Basic dimension hanya menetapkan lokasi pusat zona toleransi, bukan batas terima langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>TED (Theoretically Exact Dimension, ISO) = Basic Dimension (ASME), tidak tunduk pada ISO 2768.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai seluruh dimensi berbingkai kotak. (2) Cari FCF yang mengacu pada fitur tersebut. (3) Hitung batas aktual dari FCF, bukan dari +/- blok judul.</p>
  <h4>Contoh &amp; latihan</h4><p>Jarak antar-lubang [50,00] dengan FCF posisi dia. 0,20 mm mengizinkan pusat lubang bergeser +/-0,10 mm dari posisi eksak 50,00 mm (rentang 49,90 hingga 50,10 mm). Latihan: jika jarak basic adalah [80,00] dan toleransi posisi dia. 0,40 mm, berapa jarak terjauh antar-pusat yang masih lulus (asumsi satu sumbu)? (kunci: 80,40 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk toleransi ukuran linear fitur (tetap pakai +/- atau ISO 286).</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan operator menerapkan +/- umum pada dimensi kotak. Sumber: ISO 1101:2017 Klausul 7.</p>
  </details>
  <details>
  <summary><h3>F. Posisi Buku 27 terhadap Buku 26 dan Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alur kerja dari limit &amp; fit ke GD&amp;T lalu ke verifikasi CMM 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tanggung jawab teknis ketiga buku agar tidak terjadi tumpang tindih.</p>
  <h4>Poin bahasan</h4><p>Buku 26 mengatur ukuran dan fit; Buku 27 mengatur bentuk, datum, posisi; Buku 28 mengatur inspeksi 3D dengan CMM.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi GPS: ISO 286 -> ISO 1101 / ASME Y14.5 -> ISO 10360.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan ukuran dan fit lubang/poros (Buku 26). (2) Tambahkan datum dan GD&amp;T fungsional (Buku 27). (3) Buat rencana pengukuran 3D CMM (Buku 28).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1 rumah bantalan dengan 12 spesifikasi, 4 adalah ukuran linear (33,3%, Buku 26), 5 adalah datum dan posisi GD&amp;T (41,7%, Buku 27), dan 3 adalah rencana inspeksi CMM (25%, Buku 28). Latihan: bila 15 fitur gambar butuh 6 ukuran ISO 286 dan 9 simbol GD&amp;T, berapa persen porsi Buku 27? (kunci: 60%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman CMM otomatis penuh maupun desain fungsi produk.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan membuka pembahasan kontrol bentuk di Bab 2. Sumber: ISO 1101:2017 Klausul 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Toleransi Bentuk (Form Controls)</h2></summary>
<p><em>Catatan:</em> Mengendalikan kelurusan, kerataan, kebulatan, dan silindrisitas tanpa memerlukan datum.</p>
  <details>
  <summary><h3>A. Kelurusan (Straightness) Garis Elemen dan Sumbu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kelurusan permukaan garis dari kelurusan sumbu tengah fitur ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas variasi sumbu poros ketika diberi simbol kelurusan dengan modifier MMC.</p>
  <h4>Poin bahasan</h4><p>Kelurusan elemen permukaan tidak memakai datum dan harus lebih kecil dari toleransi ukuran; kelurusan sumbu boleh memakai MMC.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol garis lurus (-); VC (Virtual Condition) poros = MMC + T_straightness.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek apakah panah FCF menempel pada garis permukaan atau garis dimensi diameter. (2) Jika di permukaan, batasi variasi per garis elemen. (3) Jika di dimensi, hitung bonus MMC.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros 20 +/-0,2 mm (MMC = 20,2 mm) dengan kelurusan sumbu dia. 0,1 mm (M) memiliki Virtual Condition = 20,2 + 0,1 = 20,3 mm; bila poros aktual berukuran 19,9 mm, bonus = 0,3 mm sehingga kelurusan izin menjadi 0,4 mm. Latihan: hitung VC poros 30 +/-0,1 mm dengan kelurusan dia. 0,05 mm (M) (kunci: 30,15 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengendalikan orientasi poros terhadap bahu datum.</p>
  <h4>Keterkaitan</h4><p>Penting untuk pin dan poros panjang agar tidak macet. Sumber: ISO 1101:2017 Klausul 17; Cogorno (2011), Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Kerataan (Flatness) pada Permukaan Penyetel</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan gelombang permukaan agar dua bidang kontak merapat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak dua bidang sejajar tempat seluruh titik permukaan wajib berada.</p>
  <h4>Poin bahasan</h4><p>Kerataan tidak memakai datum; sering diterapkan pada datum primer A agar benda tidak bergoyang di meja ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>T_flat = z_max - z_min di antara dua bidang sejajar optimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil data tinggi z di beberapa titik permukaan (meja granit/dial/CMM). (2) Cari selisih titik tertinggi dan terendah relatif terhadap bidang referensi optimal. (3) Bandingkan dengan nilai T_flat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran 9 titik pada muka flensa menghasilkan titik tertinggi +0,035 mm dan terendah -0,020 mm sehingga deviasi kerataan = 0,055 mm (gagal jika batas 0,05 mm). Latihan: jika nilai ekstrem adalah +0,018 mm dan -0,022 mm pada batas flatness 0,05 mm, apakah lulus dan berapa marginnya? (kunci: 0,040 mm, lulus margin 0,010 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengendalikan ketegaklurusan atau kemiringan terhadap bidang lain.</p>
  <h4>Keterkaitan</h4><p>Sering menjadi syarat awal bagi datum primer A. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
  <details>
  <summary><h3>C. Kebulatan (Circularity / Roundness)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah bentuk oval atau tri-lobe pada setiap penampang lingkaran tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar pita dua lingkaran sepusat pada satu irisan aksial.</p>
  <h4>Poin bahasan</h4><p>Setiap penampang silinder diukur independen tanpa mengacu sumbu datum.</p>
  <h4>Definisi &amp; notasi</h4><p>T_circ = r_luar - r_dalam (daerah cincin di satu penampang).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang benda pada mesin ukur kebulatan atau CMM. (2) Ambil minimal beberapa puluh titik di satu irisan lingkaran. (3) Hitung selisih jari-jari terbesar dan terkecil dari pusat optimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil ukur satu irisan poros menunjukkan jari-jari maksimum 15,008 mm dan minimum 14,996 mm sehingga kesalahan kebulatan = 0,012 mm (12 um). Latihan: jika batas kebulatan bantalan adalah 0,008 mm dan hasil ukur adalah 0,011 mm, berapa mikrometer melebihi batas? (kunci: 3 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak mendeteksi taper (tirus) sepanjang poros.</p>
  <h4>Keterkaitan</h4><p>Krusial untuk cincin bantalan dan seal hidrolik. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
  <details>
  <summary><h3>D. Silindrisitas (Cylindricity)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kebulatan, kelurusan elemen, dan kesejajaran sisi (taper) dalam satu zona 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa silindrisitas jauh lebih mahal diukur dibanding kebulatan.</p>
  <h4>Poin bahasan</h4><p>Silindrisitas mengunci seluruh permukaan silinder di antara dua silinder koaksial dengan beda jari-jari T_cyl.</p>
  <h4>Definisi &amp; notasi</h4><p>T_cyl = R_max - R_min di seluruh panjang dan keliling silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pindai permukaan silinder pada minimal 3 penampang aksial (depan, tengah, belakang). (2) Evaluasi deviasi 3D gabungan. (3) Bandingkan terhadap T_cyl.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros hidrolik 40 mm memiliki kebulatan 0,005 mm namun diameter ujung depan 40,010 mm dan belakang 39,990 mm (taper 0,020 mm, beda jari-jari 0,010 mm), sehingga silindrisitas gabungan mencapai ~0,015 mm. Latihan: jika batas silindrisitas adalah 0,012 mm dan hasil 3D adalah 0,009 mm, berapa persen kapasitas toleransi yang terpakai? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran pemindaian 3D penuh dilakukan di CMM (Buku 28).</p>
  <h4>Keterkaitan</h4><p>Kontrol bentuk paling lengkap untuk piston dan spool hidrolik. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Kontrol Form Tanpa Over-Spec</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pemasangan silindrisitas mahal bila kebulatan sederhana sudah memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan waktu inspeksi dan biaya pemesinan antara kebulatan dan silindrisitas.</p>
  <h4>Poin bahasan</h4><p>Silindrisitas memerlukan gerinda presisi tinggi dan pemindaian penuh; gunakan hanya untuk permukaan luncur kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan biaya = (Biaya_cyl - Biaya_circ) x Volume.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji apakah taper benar-benar merusak fungsi. (2) Jika tidak, cukup gunakan kebulatan atau andalkan Rule #1 (ASME). (3) Pastikan nilai T_form selalu &lt; T_size.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti spesifikasi silindrisitas 0,005 mm menjadi kebulatan 0,008 mm pada 1 poros motor umum memangkas biaya gerinda Rp 30 rb/unit; untuk 500 unit/tahun hemat Rp 15 jt. Latihan: jika waktu ukur CMM turun dari 12 menit menjadi 4 menit per unit untuk 100 unit, berapa jam kerja CMM dihemat? (kunci: 13,3 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kekasaran permukaan (Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan disiplin desain ekonomis. Sumber: Cogorno (2011), Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Datum dan Datum Reference Frame (DRF)</h2></summary>
<p><em>Catatan:</em> Membangun sistem koordinat 3D yang konsisten antara desain, fixture pemesinan, dan CMM.</p>
  <details>
  <summary><h3>A. Aturan 3-2-1 untuk Datum Reference Frame</h3></summary>
  <p><strong>Catatan:</strong> Mengunci seluruh enam derajat kebebasan (6 DOF) benda kerja kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah titik kontak pada datum primer (3 titik), sekunder (2 titik), dan tersier (1 titik).</p>
  <h4>Poin bahasan</h4><p>Benda kaku memiliki 3 translasi (X, Y, Z) dan 3 rotasi (Rx, Ry, Rz); DRF 3-2-1 menguncinya tepat secara berurutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Primer = 3 titik (mengunci 3 DOF); Sekunder = 2 titik (2 DOF); Tersier = 1 titik (1 DOF).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih permukaan terluas/fungsional sebagai Datum A (3 titik). (2) Pilih bidang tegak lurus sebagai Datum B (2 titik). (3) Pilih bidang penghenti akhir sebagai Datum C (1 titik).</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat persegi yang diletakkan di meja granit (A: kunci Z, Rx, Ry = 3 DOF), disandarkan ke rel samping (B: kunci Y, Rz = 2 DOF), dan disentuhkan ke stopper depan (C: kunci X = 1 DOF) mengunci total 6/6 DOF (100%). Latihan: jika sebuah pelat hanya menyentuh datum A dan datum B (tanpa datum C), berapa DOF yang masih bebas? (kunci: 1 DOF translasi).</p>
  <h4>Batas Cakupan</h4><p>Benda fleksibel (non-rigid) memerlukan penahan khusus yang tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Inti seluruh pengukuran CMM di Buku 28. Sumber: ISO 1101:2017; Cogorno (2011), Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Datum Primer, Sekunder, dan Tersier</h3></summary>
  <p><strong>Catatan:</strong> Mengutamakan fungsi perakitan nyata dibanding sekadar kemudahan cekam mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan urutan [A | B | C] dari [B | A | C] terhadap stabilitas benda kerja.</p>
  <h4>Poin bahasan</h4><p>Urutan pembacaan datum menentukan bidang mana yang menempel rapat pertama kali pada datum simulator.</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan urutan A dan B mengubah orientasi sumbu koordinat sehingga menggeser nilai ukur lubang.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan permukaan kontak terbesar saat benda dipasang di mesin. (2) Jadikan permukaan itu datum primer A. (3) Pastikan B dan C saling tegak lurus atau membentuk sumbu pusat stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kotak sepanjang 200 mm x lebar 20 mm, jika sisi pendek 20 mm keliru dijadikan datum primer A dengan kemiringan 0,1 mm, ujung jauh di 200 mm menyimpang 1,0 mm (amplifikasi 10x!). Latihan: bila rasio panjang terhadap lebar datum adalah 150 mm / 30 mm, berapa faktor amplifikasi kemiringan? (kunci: 5,0x).</p>
  <h4>Batas Cakupan</h4><p>Prosedur alignment 3-2-1 di software CMM dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menghindari pergeseran hasil ukur antara supplier dan pelanggan. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>C. Datum Feature of Size (Lubang/Poros sebagai Datum)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sumbu silinder atau bidang tengah sebagai datum pada komponen berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan datum bidang rata dari datum sumbu fitur ukuran.</p>
  <h4>Poin bahasan</h4><p>Poros dan lubang berfungsi memusatkan rakitan sehingga sumbunya menjadi datum ideal bagi posisi baut dan runout.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu datum disimulasikan oleh mandrel/chuck terkembang (atau silinder inscribed/circumscribed).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tempatkan segitiga datum tepat segaris dengan garis dimensi diameter. (2) Tentukan apakah datum dipakai pada RFS (default) atau MMB (M). (3) Verifikasi ketepatan ukuran fitur datum terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros berdiameter 50 mm menjadi Datum A; 6 lubang baut pada lingkaran PCD 120 mm diacu ke A sehingga simpangan pusat dihitung radial dari sumbu 50 mm (jarak nominal 60 mm). Latihan: jika pusat lubang baut terukur pada (X=60,04, Y=0,03) mm relatif terhadap sumbu Datum A, hitung deviasi radial dan posisi diametralnya (kunci: radial 0,05 mm; posisi dia. 0,10 mm).</p>
  <h4>Batas Cakupan</h4><p>Datum shift akibat MMB dibahas ringkas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Sangat umum pada flensa, hub, dan roda gigi. Sumber: Cogorno (2011), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Datum Target untuk Permukaan Cor atau Kasar</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan titik, garis, atau area kecil terdefinisi agar benda cor tidak goyang di fixture.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca notasi lingkaran terbagi A1, A2, A3 pada gambar komponen pengecoran.</p>
  <h4>Poin bahasan</h4><p>Menggunakan seluruh bidang cor yang melengkung sebagai datum A menghasilkan pengukuran tidak berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Area target bulat ditulis dengan diameter (mis. dia. 10 mm) di bagian atas lingkaran datum target.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan 3 lokasi target A1, A2, A3 berjarak sejauh mungkin. (2) Tentukan ukuran pad kontak (mis. dia. 12 mm). (3) Rancang pin fixture tepat di koordinat basic target tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada casing aluminium cor 400 x 300 mm, memakai 3 datum target A1-A3 (dia. 12 mm) menurunkan variasi pengulangan (repeatability) pengukuran dari 0,18 mm menjadi 0,03 mm (-83,3%). Latihan: jika jarak A1 ke A2 diperbesar dari 150 mm ke 300 mm pada beda tinggi 0,15 mm, turun dari berapa ke berapa sudut kemiringannya (tan theta)? (kunci: dari 0,0010 ke 0,0005 rad, turun 50%).</p>
  <h4>Batas Cakupan</h4><p>Desain fixture las dan jig tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengecoran ke pemesinan CNC presisi. Sumber: ISO 1101:2017; ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Salah Pilih Datum terhadap Hasil Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kesalahan urutan datum bisa menolak lot komponen yang baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih hasil ukur akibat ketidakstabilan benda pada datum sempit.</p>
  <h4>Poin bahasan</h4><p>Datum primer yang terlalu kecil atau kasar melipatgandakan ketidakpastian orientasi seluruh fitur turunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kesalahan sudut ~ deviasi_datum / rentang_datum.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa luas bidang datum primer dibanding ukuran total part. (2) Uji pengulangan pengukuran 3 kali dengan pemasangan ulang (re-clamping). (3) Perbaiki urutan datum jika variasi antar-pasang melebihi 20% toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila toleransi posisi 0,20 mm tetapi variasi pengulangan akibat datum sempit mencapai 0,08 mm (40% toleransi), hampir separuh anggaran toleransi habis dimakan ketidakpastian setup. Latihan: bila variasi setup berhasil diturunkan ke 0,02 mm dari toleransi 0,20 mm, berapa persen anggaran toleransi yang tersisa untuk proses pemesinan? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Studi Gage R&amp;R penuh dibahas pada Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan penekanan stabilitas inspeksi. Sumber: Cogorno (2011), Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Toleransi Orientasi (Orientation Controls)</h2></summary>
<p><em>Catatan:</em> Mengendalikan sudut hubungan antar-fitur (tegak lurus, sejajar, dan miring) terhadap datum.</p>
  <details>
  <summary><h3>A. Ketegaklurusan (Perpendicularity) Bidang dan Sumbu</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sudut 90 derajat antara permukaan bahu poros atau dinding blok terhadap datum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan zona dua bidang sejajar dari zona silinder untuk sumbu lubang.</p>
  <h4>Poin bahasan</h4><p>Ketegaklurusan mengendalikan sudut 90 derajat sekaligus bertindak mengendalikan kerataan bidang itu sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol siku (_|_); sudut nominal selalu 90 derajat tanpa perlu ditulis.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Letakkan Datum A pada meja granit atau sumbu utama. (2) Pindai garis/bidang vertikal dengan dial indicator atau CMM. (3) Hitung selisih bacaan maksimum sepanjang tinggi H.</p>
  <h4>Contoh &amp; latihan</h4><p>Blok tinggi 100 mm dengan batas ketegaklurusan 0,05 mm terhadap Datum A tidak boleh miring lebih dari sudut arctan(0,05/100) = 0,0286 derajat; jika terbaca 0,035 mm maka lulus (margin 0,015 mm). Latihan: untuk tinggi 200 mm dan batas tegak lurus 0,08 mm, berapa maksimum penyimpangan sudut dalam derajat? (kunci: ~0,0229 derajat).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengendalikan jarak posisi bidang dari datum lain.</p>
  <h4>Keterkaitan</h4><p>Penting untuk bahu bantalan dan dudukan baut. Sumber: ISO 1101:2017 Klausul 17; Cogorno (2011), Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Kesejajaran (Parallelism)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga dua permukaan atau sumbu tetap sejajar pada jarak konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa kesejajaran bidang sekaligus membatasi kerataan bidang terukur.</p>
  <h4>Poin bahasan</h4><p>Sering dipakai pada rel pemandu mesin, pelat atas-bawah cetakan, dan blok pengganjal.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona dua bidang sejajar berjarak T_par yang sejajar dengan Datum A.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dudukkan permukaan Datum A di meja ukur. (2) Geser dial indicator melintasi seluruh permukaan atas. (3) Selisih nilai tertinggi dan terendah adalah deviasi kesejajaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat die set 300 x 200 mm memiliki bacaan tinggi +0,02 mm di kiri dan -0,01 mm di kanan sehingga kesejajaran = 0,03 mm (lulus bila batas 0,05 mm). Latihan: jika nilai tertinggi 25,040 mm dan terendah 24,995 mm, hitung deviasi kesejajaran (kunci: 0,045 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengunci ketebalan absolut pelat (tetap diatur dimensi ukuran).</p>
  <h4>Keterkaitan</h4><p>Kunci kelancaran gerak linear dan penjepitan cetakan. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
  <details>
  <summary><h3>C. Kemiringan Sudut (Angularity)</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan permukaan miring selain 0 dan 90 derajat relatif terhadap datum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan basic angle (mis. [30 derajat]) bersama bingkai angularity.</p>
  <h4>Poin bahasan</h4><p>Berbeda dengan toleransi sudut (+/- derajat) yang melebar makin jauh dari titik sudut, angularity menjaga lebar pita konstan sepanjang bidang.</p>
  <h4>Definisi &amp; notasi</h4><p>T_ang = lebar seragam dua bidang sejajar pada sudut basic theta.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis sudut teoritis dalam kotak basic dimension. (2) Pasang bingkai angularity dengan T_ang dalam mm. (3) Inspeksi menggunakan sine bar atau CMM.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bidang miring [45 derajat] sepanjang 100 mm, toleransi sudut +/-0,5 derajat menciptakan celah lebar 100 x tan(0,5 derajat) = 0,87 mm di ujung; memakai angularity 0,20 mm menjaga lebar pita seragam 0,20 mm (4,35x lebih ketat di ujung). Latihan: berapa lebar penyimpangan di ujung bidang 50 mm akibat toleransi sudut +/-1 derajat? (kunci: ~0,873 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas geometri ulir atau roda gigi konis.</p>
  <h4>Keterkaitan</h4><p>Solusi profesional untuk permukaan miring dan dudukan katup. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>D. Ketegaklurusan Sumbu dengan Modifier MMC</h3></summary>
  <p><strong>Catatan:</strong> Mengizinkan kelonggaran orientasi tambahan saat diameter lubang/poros menjauh dari MMC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bonus tolerance pada sumbu pin yang berdiri tegak lurus terhadap pelat.</p>
  <h4>Poin bahasan</h4><p>Penerapan MMC memperbesar peluang lolos inspeksi tanpa mengganggu perakitan kawin.</p>
  <h4>Definisi &amp; notasi</h4><p>T_aktual = T_perp_MMC + |Ukuran_aktual - MMC|.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan ukuran MMC pin (diameter terbesar). (2) Hitung selisih MMC dengan diameter aktual. (3) Jumlahkan ke toleransi tegak lurus awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pin dia. 10,0 +/-0,1 mm (MMC = 10,1 mm) dengan tegak lurus dia. 0,10 mm (M) terhadap Datum A memiliki VC = 10,2 mm. Bila pin aktual 9,9 mm, bonus = 0,2 mm sehingga tegak lurus izin = 0,30 mm. Latihan: hitung izin tegak lurus bila ukuran aktual pin adalah 10,0 mm (kunci: 0,20 mm).</p>
  <h4>Batas Cakupan</h4><p>Modifier MMC hanya sah pada fitur ukuran (FOS), bukan bidang datar tunggal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan orientasi langsung ke Bab 7 (MMC/LMC). Sumber: Cogorno (2011), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Nilai Orientation terhadap Size dan Form</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hierarki nilai toleransi selalu logis (T_form &lt; T_orientation &lt; T_size).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan desain saat batas tegak lurus lebih besar dari batas toleransi ukuran.</p>
  <h4>Poin bahasan</h4><p>Aturan emas: orientasi bidang selalu lebih kecil dari toleransi ukuran jarak agar tetap bermakna.</p>
  <h4>Definisi &amp; notasi</h4><p>T_size &gt; T_orientation &gt;= T_form (untuk kontrol bidang).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan nilai T pada FCF orientasi terhadap toleransi dimensi tinggi/lebar. (2) Jika T_orientation lebih besar, perbaiki salah satu nilai. (3) Cek juga bila ada kontrol kerataan pada bidang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah dinding tinggi 50 +/-0,05 mm (total pita 0,10 mm) yang diberi ketegaklurusan 0,15 mm tidak efektif karena ukuran lebih ketat daripada orientasinya; turunkan ke 0,04 mm. Latihan: bila lebar balok 40 +/-0,1 mm (T_size = 0,20 mm), berapa saran rentang rasional untuk kesejajaran? (kunci: &lt; 0,20 mm, mis. 0,05-0,10 mm).</p>
  <h4>Batas Cakupan</h4><p>Pengecualian terjadi bila menggunakan modifier MMC/LMC.</p>
  <h4>Keterkaitan</h4><p>Checklist audit cepat FCF orientasi. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Toleransi Lokasi: True Position</h2></summary>
<p><em>Catatan:</em> Menguasai simbol paling penting dalam GD&amp;T untuk menentukan letak pusat lubang dan pola baut.</p>
  <details>
  <summary><h3>A. Konsep Zona Silinder True Position</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi deviasi koordinat X dan Y menjadi satu nilai posisi diametral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung toleransi posisi aktual dari data koordinat hasil ukur CMM.</p>
  <h4>Poin bahasan</h4><p>Jika posisi menyimpang delta_x dan delta_y dari basic dimension, maka posisi diametral adalah 2 kali jarak radial.</p>
  <h4>Definisi &amp; notasi</h4><p>T_pos_aktual = 2 x akar(Delta_x^2 + Delta_y^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil deviasi Delta_x dan Delta_y dari koordinat basic. (2) Hitung akar(Delta_x^2 + Delta_y^2). (3) Kalikan 2 lalu bandingkan dengan batas FCF.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lubang terukur Delta_x = +0,06 mm dan Delta_y = -0,08 mm dari posisi basic; jarak radial = 0,10 mm sehingga posisi diametral = 2 x 0,10 = 0,20 mm (tepat lulus jika FCF dia. 0,20 mm). Latihan: hitung posisi diametral bila Delta_x = 0,03 mm dan Delta_y = 0,04 mm (kunci: 0,10 mm).</p>
  <h4>Batas Cakupan</h4><p>Untuk alur atau fitur non-silinder digunakan zona dua bidang sejajar tanpa simbol dia.</p>
  <h4>Keterkaitan</h4><p>Rumus inti seluruh inspeksi lubang di CMM. Sumber: ISO 1101:2017; Cogorno (2011), Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Floating Fastener</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran lubang bebas untuk dua pelat yang diikat baut dan mur terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan batas toleransi posisi dari diameter baut terbesar dan lubang terkecil.</p>
  <h4>Poin bahasan</h4><p>Digunakan saat kedua pelat sama-sama memiliki lubang tembus (clearance hole) untuk baut.</p>
  <h4>Definisi &amp; notasi</h4><p>T_pos = H_min - F_max (untuk kedua pelat).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil diameter baut maksimum F_max (mis. M10 = 10,0 mm). (2) Ambil diameter lubang terkecil H_min (MMC lubang). (3) Kurangkan untuk mendapat T_pos diametral pada MMC.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pelat diikat baut M8 (F_max = 8,0 mm) dengan lubang 8,8 +/-0,2 mm (H_min = 8,6 mm) menghasilkan T_pos = 8,6 - 8,0 = 0,60 mm (M) pada kedua pelat. Latihan: hitung T_pos untuk baut M12 (F_max = 12,0 mm) dan lubang 13,5 +/-0,2 mm (kunci: 13,3 - 12,0 = 1,30 mm).</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup perhitungan kekuatan tarik baut (Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada desain flensa dan tutup mesin. Sumber: Cogorno (2011), Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Fixed Fastener</h3></summary>
  <p><strong>Catatan:</strong> Menghitung toleransi posisi saat satu pelat berulir (tapped hole) dan pelat lawan berlubang tembus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi selisih celah lubang baut secara rata (atau berbobot) ke kedua pelat.</p>
  <h4>Poin bahasan</h4><p>Pada fixed fastener, posisi baut terkunci di pelat berulir sehingga anggaran celah harus dibagi dua.</p>
  <h4>Definisi &amp; notasi</h4><p>T_pos = (H_min - F_max) / 2 (pembagian simetris).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan H_min lubang tembus dan F_max baut. (2) Hitung selisih total H_min - F_max. (3) Bagi 2 untuk tiap pelat (atau alokasi 60/40 untuk kemudahan tap).</p>
  <h4>Contoh &amp; latihan</h4><p>Baut M10 (F_max = 10,0 mm) pada pelat berulir dan lubang tembus 11,0 +/-0,2 mm (H_min = 10,8 mm) memberi anggaran total 0,80 mm sehingga T_pos masing-masing pelat = 0,80 / 2 = 0,40 mm (M). Latihan: jika H_min - F_max = 1,0 mm dan dibagi 60% untuk lubang ulir serta 40% untuk lubang tembus, hitung masing-masing T_pos (kunci: 0,60 mm dan 0,40 mm).</p>
  <h4>Batas Cakupan</h4><p>Prosedur Projected Tolerance Zone (P) dibahas di Subbab 5E.</p>
  <h4>Keterkaitan</h4><p>Mencegah baut macet saat mengikat tutup ke casing berulir. Sumber: Cogorno (2011), Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Pola Lubang Melingkar (Bolt Circle / PCD)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lokasi pola baut seragam menggunakan sudut dan diameter lingkaran bagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hasil ukur CMM untuk pola 4, 6, atau 8 lubang melingkar.</p>
  <h4>Poin bahasan</h4><p>Satu FCF posisi berlaku untuk seluruh pola bila diawali teks jumlah seperti '6X'.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat nominal lubang ke-i: X = R cos(theta_i), Y = R sin(theta_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan jari-jari lingkaran R = PCD / 2. (2) Hitung sudut tiap lubang 360 / n derajat. (3) Hitung selisih radial dan tangensial tiap lubang aktual terhadap basic.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pola 6X lubang PCD 100 mm (R = 50 mm), jarak sudut antar-lubang adalah 60 derajat; jika lubang ke-2 terukur pada X = 25,03 mm dan Y = 43,34 mm (nominal 25,00 dan 43,301 mm), maka Delta_x = 0,03, Delta_y = 0,039 sehingga posisi diametral = 2 x 0,049 = 0,098 mm. Latihan: berapa jarak sudut antar-lubang untuk pola 8X baut seragam? (kunci: 45 derajat).</p>
  <h4>Batas Cakupan</h4><p>Composite Position Control untuk pola terhadap datum dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Standar gambar flensa pipa dan motor listrik. Sumber: ISO 1101:2017; ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>E. Projected Tolerance Zone (P) untuk Lubang Ulir</h3></summary>
  <p><strong>Catatan:</strong> Mencegah baut miring keluar menabrak dinding lubang tembus pelat lawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang proyeksi minimum (P) berdasarkan tebal pelat lawan.</p>
  <h4>Poin bahasan</h4><p>Pada fixed fastener tebal, sedikit kemiringan lubang ulir membesar di permukaan atas pelat lawan.</p>
  <h4>Definisi &amp; notasi</h4><p>P_min &gt;= tebal_pelat_lawan_maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur ketebalan maksimum pelat tutup yang akan dibaut. (2) Tambahkan simbol (P) dan nilai tinggi proyeksi di dalam FCF posisi. (3) Gunakan pin ekstensi setinggi P saat inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika baut masuk ke pelat dasar setebal 20 mm lalu mengikat tutup setebal 16 mm, sedikit kemiringan 0,2 derajat membuat baut bergeser 16 x tan(0,2 derajat) = 0,056 mm ekstra di mulut tutup; simbol (P) 16 memastikan kemiringan dihitung hingga tinggi 16 mm. Latihan: bila tebal tutup adalah 24 +/-0,5 mm, berapa nilai minimum tinggi proyeksi (P)? (kunci: 24,5 mm).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran pin ekstensi di CMM dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Solusi kritis bagi rakitan fixed fastener tebal. Sumber: ASME Y14.5-2018.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Concentricity, Symmetry, dan Runout</h2></summary>
<p><em>Catatan:</em> Mengendalikan kesesumbuan, kesimetrian, dan goyangan putar poros terhadap sumbu datum.</p>
  <details>
  <summary><h3>A. Circular Runout (Battement Lingkaran)</h3></summary>
  <p><strong>Catatan:</strong> Mengontrol kombinasi kebulatan dan eksentrisitas pada satu penampang putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca nilai Total Indicator Reading (TIR) saat poros diputar 360 derajat.</p>
  <h4>Poin bahasan</h4><p>Inspeksi paling cepat dan praktis untuk bantalan, pulley, dan permukaan putar di meja bubut atau V-block.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol satu panah miring; nilai = selisih jarum maksimum dan minimum (TIR) per posisi aksial.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tumpu benda pada sumbu Datum A-B. (2) Tempelkan dial indicator tegak lurus permukaan. (3) Putar 360 derajat penuh dan catat TIR maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tiga posisi pengukuran poros, terbaca TIR 0,02 mm, 0,03 mm, dan 0,025 mm; karena maksimumnya 0,03 mm &lt;= batas 0,04 mm, poros dinyatakan lulus (margin 0,01 mm). Latihan: jika jarum dial bergerak dari -0,018 mm ke +0,014 mm, berapa nilai TIR-nya? (kunci: 0,032 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak mendeteksi perbedaan ukuran antar-penampang (taper).</p>
  <h4>Keterkaitan</h4><p>Favorit ruang produksi karena mudah diukur dengan dial gauge. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
  <details>
  <summary><h3>B. Total Runout (Battement Total)</h3></summary>
  <p><strong>Catatan:</strong> Mengontrol seluruh permukaan silinder sekaligus (kebulatan, kelurusan, taper, dan eksentrisitas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan Total Runout dengan Circular Runout dalam hal biaya dan fungsi.</p>
  <h4>Poin bahasan</h4><p>Saat benda berputar 360 derajat, jarum dial digeser perlahan sepanjang seluruh panjang silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol dua panah miring terhubung; TIR diambil di seluruh area permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tumpu benda pada Datum A-B. (2) Putar poros kontinu sambil menggeser dial sepanjang panjang L. (3) Ambil selisih bacaan ekstrem absolut (max - min).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pompa panjang 150 mm yang memiliki Circular Runout 0,02 mm di tiap titik tetapi miring 0,04 mm dari ujung kiri ke kanan akan menghasilkan Total Runout sebesar ~0,06 mm (gagal jika batas 0,04 mm). Latihan: bila bacaan terendah di seluruh silinder -0,020 mm dan tertinggi +0,025 mm, hitung Total Runout (kunci: 0,045 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak dipakai bila cukup kontrol Circular Runout karena biaya mesin lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Standar bagi poros turbin dan dudukan seal mekanikal. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
  <details>
  <summary><h3>C. Penggantian Concentricity dengan Runout atau Position</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan ASME Y14.5-2018 menghapus simbol concentricity.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pengganti fungsional yang lebih jelas dan mudah diukur di lantai produksi.</p>
  <h4>Poin bahasan</h4><p>Concentricity mengontrol titik tengah berlawanan yang sulit diukur dan sangat mahal di CMM; 95% kasus sebenarnya butuh runout atau posisi.</p>
  <h4>Definisi &amp; notasi</h4><p>ASME Y14.5-2018: gunakan Position (RFS) atau Runout sebagai ganti Concentricity.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Evaluasi apakah benda berputar (pilih Runout) atau statis (pilih Position). (2) Hapus simbol concentricity pada gambar baru berstandar ASME. (3) Verifikasi ketersediaan alat ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti concentricity 0,02 mm (butuh pemindaian CMM 15 menit) dengan Circular Runout 0,03 mm (dial gauge 2 menit) memangkas waktu inspeksi sebesar 86,7% tanpa mengorbankan kinerja bantalan. Latihan: bila lot berisi 60 poros, berapa jam inspeksi yang dihemat oleh pengurangan 13 menit/poros? (kunci: 13 jam).</p>
  <h4>Batas Cakupan</h4><p>ISO 1101:2017 masih mendefinisikan simbol coaxiality/concentricity untuk keseimbangan massa.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah pakai simbol mahal yang usang. Sumber: ASME Y14.5-2018; ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>D. Symmetry vs Position untuk Alur Pasak dan Slot</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kontrol posisi zona dua bidang sejajar untuk menggantikan simbol simetri yang rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung deviasi bidang tengah alur terhadap bidang tengah datum.</p>
  <h4>Poin bahasan</h4><p>ASME Y14.5-2018 juga menghapus simbol symmetry; kontrol Position lebih mudah diverifikasi oleh CMM.</p>
  <h4>Definisi &amp; notasi</h4><p>T_pos = 2 x |offset_bidang_tengah|.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur jarak dinding kiri dan kanan alur terhadap Datum A. (2) Hitung selisih offset pusat alur dari sumbu tengah part. (3) Kalikan 2 untuk mendapat deviasi posisi aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah alur lebar 10 mm di tengah balok lebar 40 mm memiliki dinding kiri pada 14,96 mm dan kanan pada 25,04 mm; pusat alur tepat di 20,00 mm (offset 0,00 mm). Jika kiri 14,90 dan kanan 24,90, pusat bergeser ke 19,90 mm (offset 0,10 mm -> posisi = 0,20 mm). Latihan: hitung deviasi posisi bila pusat alur bergeser 0,07 mm dari sumbu datum (kunci: 0,14 mm).</p>
  <h4>Batas Cakupan</h4><p>Detail pengukuran dua sisi simetris di CMM dibahas pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Membuat gambar alur pasak bersih dan mudah diinspeksi. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>E. Runout pada Permukaan Muka (Axial Runout)</h3></summary>
  <p><strong>Catatan:</strong> Mengontrol goyangan muka flensa atau bahu poros saat sumbu berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan wobble bahu bantalan dari ketidaksikuan statis.</p>
  <h4>Poin bahasan</h4><p>Axial runout diukur dengan meletakkan ujung dial sejajar sumbu putar pada jari-jari tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>TIR_aksial diukur per putaran 360 derajat pada permukaan muka.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tumpu sumbu Datum A pada V-block/center. (2) Sentuhkan jarum dial tegak lurus ke muka flensa pada radius R. (3) Putar penuh dan catat selisih jarum maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika muka flensa kopling berputar pada diameter ukur 120 mm menghasilkan TIR 0,03 mm, maka kemiringan muka terhadap sumbu adalah arctan(0,03/120) = 0,0143 derajat. Latihan: bila diameter ukur 100 mm dan batas TIR aksial 0,05 mm, luluskah komponen dengan TIR 0,042 mm dan berapa marginnya? (kunci: lulus, margin 0,008 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kontrol jarak panjang bahu poros.</p>
  <h4>Keterkaitan</h4><p>Penting bagi keselarasan kopling dan cakram rem. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Material Condition Modifiers (MMC, LMC, RFS) dan Bonus Tolerance</h2></summary>
<p><em>Catatan:</em> Menguasai cara mengoptimalkan biaya manufaktur dengan bonus toleransi geometris tanpa merusak perakitan.</p>
  <details>
  <summary><h3>A. Pengertian MMC, LMC, dan RFS</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tiga kondisi material untuk lubang (fitur internal) dan poros (fitur eksternal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai MMC dan LMC tanpa tertukar antara lubang dan poros.</p>
  <h4>Poin bahasan</h4><p>MMC (Maximum Material Condition) = bagian terberat (lubang terkecil / poros terbesar); LMC = bagian teringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lubang: MMC = terkecil, LMC = terbesar. Poros: MMC = terbesar, LMC = terkecil. RFS = tanpa bonus.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi apakah fitur berupa lubang atau poros. (2) Tentukan kondisi saat material paling banyak (MMC). (3) Tentukan kondisi saat material paling sedikit (LMC).</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 12,0 +/-0,2 mm memiliki MMC = 11,8 mm dan LMC = 12,2 mm; poros 12,0 +/-0,2 mm memiliki MMC = 12,2 mm dan LMC = 11,8 mm. Latihan: tentukan MMC dan LMC untuk lubang 25,0 +0,3/-0,1 mm (kunci: MMC = 24,9 mm; LMC = 25,3 mm).</p>
  <h4>Batas Cakupan</h4><p>Simbol modifier hanya boleh dipasang pada fitur ukuran (FOS).</p>
  <h4>Keterkaitan</h4><p>Konsep dasar untuk menghitung bonus di seluruh GD&amp;T. Sumber: Cogorno (2011), Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Bonus Tolerance pada MMC</h3></summary>
  <p><strong>Catatan:</strong> Menambah jatah toleransi geometris sebesar selisih ukuran aktual terhadap MMC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat tabel bonus sederhana yang siap dipakai oleh operator CNC dan inspektor QC.</p>
  <h4>Poin bahasan</h4><p>Semakin jauh ukuran aktual lubang/poros dari MMC (menuju LMC), semakin besar kelonggaran posisi yang diizinkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bonus = |Ukuran_aktual - MMC|; T_total = T_FCF + Bonus.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur diameter aktual fitur. (2) Hitung selisihnya terhadap MMC. (3) Jumlahkan ke nilai toleransi dalam FCF.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 10,0 +/-0,2 mm (MMC = 9,8 mm) dengan posisi dia. 0,20 mm (M): jika lubang aktual terukur 10,1 mm, bonus = 0,30 mm sehingga toleransi posisi total = 0,50 mm. Latihan: berapa toleransi posisi total jika lubang aktual terukur tepat pada batas LMC (10,2 mm)? (kunci: 0,20 + 0,40 = 0,60 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh digunakan pada fitur yang menuntut dinding tipis minimum (gunakan LMC).</p>
  <h4>Keterkaitan</h4><p>Penghemat scrap terbesar dalam gambar teknik modern. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>C. Virtual Condition (VC) untuk Merancang Functional Gauge</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas amplop terburuk yang tidak boleh ditembus atau dilewati fitur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat rumus VC lubang dan VC poros untuk perakitan pasti 100%.</p>
  <h4>Poin bahasan</h4><p>VC menentukan ukuran pin gauge penerima (receiver gauge) guna memeriksa lusinan lubang dalam hitungan detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Lubang (MMC): VC = MMC - T_geo. Poros (MMC): VC = MMC + T_geo.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil nilai MMC fitur. (2) Kurangkan T_geo untuk lubang atau tambahkan T_geo untuk poros. (3) Gunakan nilai VC sebagai ukuran dasar functional gauge.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 10,2 +/-0,2 mm (MMC = 10,0 mm) dengan posisi dia. 0,30 mm (M) memiliki VC = 10,0 - 0,30 = 9,70 mm (semua baut &lt;= 9,70 mm dijamin masuk). Latihan: hitung VC poros 10,0 +/-0,1 mm (MMC = 10,1 mm) dengan posisi dia. 0,20 mm (M) (kunci: 10,1 + 0,20 = 10,30 mm).</p>
  <h4>Batas Cakupan</h4><p>Toleransi pembuatan gauge sendiri mengikuti standar gage-making terpisah.</p>
  <h4>Keterkaitan</h4><p>Jembatan desain menuju inspeksi cepat tanpa CMM. Sumber: Cogorno (2011), Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Kapan Menggunakan LMC untuk Menjaga Ketebalan Dinding</h3></summary>
  <p><strong>Catatan:</strong> Melindungi fitur tepi atau dinding tipis agar tidak jebol saat pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak dinding minimum (minimum wall thickness) menggunakan LMC.</p>
  <h4>Poin bahasan</h4><p>LMC dipakai ketika batas kritis desain adalah kekuatan dinding minimum, bukan kelonggaran perakitan baut.</p>
  <h4>Definisi &amp; notasi</h4><p>Bonus LMC = |LMC - Ukuran_aktual|; dinding_min dihitung dari batas terburuk lubang terbesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan jarak nominal pusat lubang ke tepi pelat. (2) Kurangkan setengah LMC lubang dan setengah toleransi posisi. (3) Pastikan sisa dinding aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 20,0 +/-0,2 mm (LMC = 20,2 mm) berjarak 16,0 mm dari tepi pelat dengan posisi dia. 0,40 mm (L) memiliki ketebalan dinding minimum 16,0 - 10,1 - 0,20 = 5,70 mm. Latihan: jika lubang aktual terukur 19,8 mm (MMC), berapa bonus LMC yang didapat? (kunci: 20,2 - 19,8 = 0,40 mm).</p>
  <h4>Batas Cakupan</h4><p>Jarang dipakai dibanding MMC kecuali pada casting dinding tipis.</p>
  <h4>Keterkaitan</h4><p>Pelengkap keselamatan struktur pada komponen ringan. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>E. Bonus Tambahan: Datum Shift (MMB)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali keuntungan kelonggaran tambahan saat fitur datum juga diizinkan bergeser pada MMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bonus toleransi fitur (lokal) dari datum shift (global untuk pola).</p>
  <h4>Poin bahasan</h4><p>Datum shift tidak menambah jatah tiap lubang secara independen, melainkan menggeser atau memutar seluruh pola bersama-sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Shift_max = |Ukuran_datum_aktual - MMB_datum|.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek apakah huruf datum di FCF disertai simbol (M). (2) Ukur ukuran aktual datum. (3) Gunakan pergeseran bersama pola saat mengevaluasi dengan functional gauge.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika datum lubang B memiliki MMB 20,0 mm dan terukur 20,2 mm, seluruh pola 4 lubang dapat digeser bersama hingga 0,2 mm (datum shift) untuk lulus uji gauge. Latihan: bila datum poros memiliki MMB 25,0 mm dan aktual 24,85 mm, berapa besar datum shift maksimum? (kunci: 0,15 mm).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan datum shift 3D otomatis ditangani software CMM (Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dengan tingkat lanjut GD&amp;T praktis. Sumber: ASME Y14.5-2018.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Toleransi Profil (Profile of a Line and Surface)</h2></summary>
<p><em>Catatan:</em> Mengontrol bentuk bebas 2D/3D, permukaan lengkung, dan batas tepi dengan fleksibilitas tinggi.</p>
  <details>
  <summary><h3>A. Profile of a Line (2D) vs Profile of a Surface (3D)</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara kontrol irisan 2D dan amplop permukaan 3D penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cakupan kontrol profil yang mampu membatasi bentuk, orientasi, lokasi, dan ukuran sekaligus.</p>
  <h4>Poin bahasan</h4><p>Profile adalah simbol serbaguna paling kuat untuk bodi otomotif, sudu turbin, dan komponen cetak 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol setengah lingkaran (line) vs setengah lingkaran tertutup (surface).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan apakah cukup dikontrol per penampang (line) atau seluruh permukaan (surface). (2) Definisikan bentuk ideal memakai basic dimensions atau model CAD 3D. (3) Tetapkan nilai lebar zona profil.</p>
  <h4>Contoh &amp; latihan</h4><p>Profil permukaan 0,40 mm bilateral simetris menciptakan amplop +/-0,20 mm di sekitar CAD nominal; deviasi tertinggi +0,16 mm dan terendah -0,18 mm dinyatakan lulus (rentang total 0,34 mm &lt;= 0,40 mm). Latihan: bila deviasi CMM menunjukkan +0,25 mm dan -0,10 mm pada profil bilateral 0,40 mm, apakah lulus? (kunci: gagal, +0,25 mm melewati batas +0,20 mm).</p>
  <h4>Batas Cakupan</h4><p>Pengolahan point cloud CAD comparison dilakukan pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Kunci spesifikasi komponen kontur modern. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
  <details>
  <summary><h3>B. Profil Bilateral Simetris, Asimetris, dan Unilateral</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan simbol U dalam lingkaran (UZ / unequal) untuk menggeser zona profil ke dalam atau keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas dalam dan luar zona profil asimetris sesuai kebutuhan kelonggaran cat atau celah.</p>
  <h4>Poin bahasan</h4><p>Sangat berguna pada cetakan injeksi atau bodi yang akan dilapisi cat/coating.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas luar = nilai setelah simbol (U); batas dalam = T_total - nilai luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca total lebar zona di depan simbol (U). (2) Baca jatah ke arah luar material di belakang simbol (U). (3) Hitung sisa jatah ke arah dalam material.</p>
  <h4>Contoh &amp; latihan</h4><p>Profil [0,60 (U) 0,10] memberi jatah 0,10 mm ke arah luar material dan 0,50 mm ke arah dalam material (total 0,60 mm). Latihan: untuk profil [0,40 (U) 0,00] (seluruhnya ke dalam material), berapa batas ke arah luar dan ke dalam? (kunci: 0,00 mm luar; 0,40 mm dalam).</p>
  <h4>Batas Cakupan</h4><p>ISO 1101 memakai simbol UZ untuk konsep serupa dengan tanda +/-.</p>
  <h4>Keterkaitan</h4><p>Mengakomodasi kebutuhan pelapisan dan perakitan rapat. Sumber: ASME Y14.5-2018; ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>C. Simbol All Around dan All Over</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan satu kontrol profil ke seluruh tepi keliling atau seluruh permukaan benda 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penulisan ulang 10 FCF serupa di setiap sisi pelat.</p>
  <h4>Poin bahasan</h4><p>Lingkaran kecil di siku leader line berarti 'All Around' (keliling penampang); dua lingkaran konsentris berarti 'All Over'.</p>
  <h4>Definisi &amp; notasi</h4><p>All Around = semua segmen tepi tertutup dalam tampilan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tempatkan simbol lingkaran di tekukan garis penunjuk FCF. (2) Pastikan seluruh kontur terdefinisi oleh CAD/basic dimensions. (3) Beri pengecualian eksplisit jika ada sisi datum yang berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pelat bracket segi-8 memiliki 8 tepi luar; satu FCF profil All Around menghemat 7 bingkai gambar berulang (-87,5% kepadatan anotasi). Latihan: bila model 3D punya 12 permukaan aktif dan 1 FCF All Over menggantikan 11 bingkai tambahan, berapa persen pengurangan anotasi? (kunci: 91,7%).</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh mencakup permukaan datum kecuali dimaksudkan.</p>
  <h4>Keterkaitan</h4><p>Membuat gambar MBD/CAD 3D jauh lebih ringkas. Sumber: ISO 1101:2017 Klausul 6.</p>
  </details>
  <details>
  <summary><h3>D. Composite Position dan Composite Profile</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kontrol ketat antar-lubang dalam satu pola dari kontrol longgar lokasi pola terhadap datum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dua baris nilai dalam satu FCF posisi atau profil.</p>
  <h4>Poin bahasan</h4><p>Baris atas (PLTZF) mengendalikan posisi pola terhadap datum A-B-C; baris bawah (FRTZF) mengendalikan jarak ketat antar-lubang.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai bawah selalu lebih kecil dari nilai atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca baris atas untuk memeriksa jarak seluruh grup ke tepi/datum. (2) Baca baris bawah untuk memeriksa ketepatan jarak relatif antar-lubang dalam grup. (3) Pastikan baris bawah mengulang datum primer saja bila hanya orientasi yang dijaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola 4 lubang baut memakai baris atas dia. 0,80 mm ke A-B-C dan baris bawah dia. 0,20 mm ke A; artinya pola boleh bergeser 0,80 mm dari tepi pelat, tetapi antar-lubang tetap presisi 0,20 mm agar baut tutup masuk mulus. Latihan: jika anggaran total posisi 1,0 mm dipecah menjadi baris atas 1,0 mm dan baris bawah 0,25 mm, berapa rasio kelonggaran grup vs antar-lubang? (kunci: 4,0x).</p>
  <h4>Batas Cakupan</h4><p>Verifikasi composite di CMM dibahas pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menekan biaya mesin CNC sambil menjaga presisi rakitan. Sumber: Cogorno (2011), Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Profil pada Komponen Cetak 3D dan Casting</h3></summary>
  <p><strong>Catatan:</strong> Menyusun spesifikasi geometri efisien untuk permukaan organik bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengombinasikan datum target (Bab 3D) dengan profil All Over (Bab 8C).</p>
  <h4>Poin bahasan</h4><p>Dimensi linear +/- biasa gagal menjelaskan bentuk bebas; profil 3D CAD menjadi satu-satunya bahasa akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Persen lulus = (titik dalam zona / total titik scan) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci DRF pada 3 datum target casting. (2) Terapkan Profile of a Surface 1,0 mm All Over. (3) Verifikasi penyimpangan dengan pemindai optik atau CMM.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemindaian 3D pada 1.000 titik permukaan cor menghasilkan 960 titik di dalam pita profil +/-0,5 mm (tingkat kesesuaian 96%) dan 40 titik melebihi batas di zona sirip. Latihan: jika toleransi profil diperlebar menjadi +/-0,6 mm dan 25 dari 40 titik tadi masuk, berapa persen kesesuaian baru? (kunci: 98,5%).</p>
  <h4>Batas Cakupan</h4><p>Detail parameter proses manufaktur aditif berada di rumpun Manufaktur Aditif.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan aplikasi manufaktur modern. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Studi Kasus Pembacaan Gambar dan Inspeksi</h2></summary>
<p><em>Catatan:</em> Menyatukan simbol-simbol GD&amp;T pada lima komponen teknik nyata.</p>
  <details>
  <summary><h3>A. Kasus 1: Pelat Flensa 4 Lubang Baut</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Datum A (muka), Datum B (pusat lubang besar), dan FCF posisi 4X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kelulusan tiap lubang lengkap dengan bonus MMC.</p>
  <h4>Poin bahasan</h4><p>Kombinasi khas pada pompa, motor, dan sambungan pipa industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Data per lubang: ukuran aktual, bonus, batas izin, posisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci Datum A dan B. (2) Ukur ukuran dan deviasi X, Y keempat lubang. (3) Bandingkan posisi aktual terhadap batas izin MMC + bonus.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 10,2 +/-0,2 mm (MMC = 10,0 mm) dengan FCF dia. 0,25 mm (M) | A | B. Jika lubang aktual 10,2 mm (bonus 0,20 mm), batas izin = 0,45 mm; hasil ukur dX=0,12, dY=0,16 memberi posisi 0,40 mm (LULUS, margin 0,05 mm). Latihan: hitung batas izin dan status bila lubang aktual 10,1 mm dengan dX=0,15 dan dY=0,15 (kunci: izin 0,35 mm; aktual 0,424 mm, GAGAL).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas torsi pengencangan baut flensa.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 3, Bab 5, dan Bab 7. Sumber: Cogorno (2011), Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Poros Bertingkat Bantalan dan Seal</h3></summary>
  <p><strong>Catatan:</strong> Membaca kombinasi diameter ISO 286 dengan runout dan ketegaklurusan bahu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan pemeriksaan poros di atas V-block.</p>
  <h4>Poin bahasan</h4><p>Bahu poros menjaga posisi aksial bantalan; eksentrisitas dudukan seal menyebabkan kebocoran oli.</p>
  <h4>Definisi &amp; notasi</h4><p>A-B adalah datum sumbu bersama dua bantalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa ukuran 40 k6 dan 38 h11 (Buku 26). (2) Tumpu pada datum bersama A-B. (3) Ukur Circular Runout dudukan seal dan Perpendicularity bahu.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan seal diukur TIR = 0,035 mm (batas 0,05 mm = lulus); bahu bantalan terukur 0,018 mm (batas 0,02 mm = lulus). Latihan: bila dua titik ukur dudukan A dan B masing-masing memiliki kebulatan 0,006 mm dan 0,005 mm terhadap batas 0,008 mm, berapa margin sisa pada dudukan A? (kunci: 0,002 mm).</p>
  <h4>Batas Cakupan</h4><p>Penggambaran ulir ujung poros tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Integrasi Buku 26 dan Bab 6 Buku 27. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Braket Lengan Berbentuk L</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan ketegaklurusan dua bidang siku dan posisi pin pengunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran datum primer, sekunder, dan tersier pada bagian yang tidak simetris.</p>
  <h4>Poin bahasan</h4><p>Braket L rentan mengalami sudut pegas (springback) pasca-bending atau las.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi vertikal 120 mm dengan batas tegak lurus 0,10 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci bidang alas sebagai Datum A. (2) Ukur tegak lurus dinding vertikal terhadap A. (3) Evaluasi posisi lubang pin terhadap A dan B.</p>
  <h4>Contoh &amp; latihan</h4><p>Dinding vertikal terukur 0,06 mm di titik 60 mm dan 0,14 mm di titik 120 mm sehingga melampaui batas 0,10 mm sebesar 0,04 mm (gagal tegak lurus). Latihan: bila tinggi dinding 80 mm dan kemiringan maksimal yang diizinkan 0,06 mm, berapa persen toleransi terpakai jika hasil ukur 0,045 mm? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Teknik koreksi pelurusan mekanik dibahas di bengkel fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak nyata datum A pada komponen L. Sumber: Cogorno (2011), Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Tutup Rumah Gearbox (Housing Cover)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kerataan muka, datum target, dan profil All Around.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sambungan gasket tidak bocor dan baut tutup selaras.</p>
  <h4>Poin bahasan</h4><p>Tutup tipis mudah melengkung saat diklem jika flatness tidak dikendalikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas flatness = 0,10 mm; jarak 6 lubang = fixed fastener.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa kerataan permukaan paking tanpa gaya klem berlebih. (2) Cek posisi 6 lubang baut dengan modifier MMC. (3) Verifikasi profil tepi luar All Around.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 6 titik pengukuran permukaan paking (batas 0,10 mm), titik tertinggi +0,04 mm dan terendah -0,03 mm menghasilkan flatness 0,07 mm (lulus, margin 0,03 mm). Latihan: bila 4 titik di sudut menghasilkan +0,06, +0,05, -0,04, dan -0,06 mm, luluskah batas flatness 0,10 mm? (kunci: 0,12 mm, GAGAL).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan jenis bahan paking berada di rumpun Material.</p>
  <h4>Keterkaitan</h4><p>Contoh lengkap aplikasi GD&amp;T pada casing cor. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Evaluasi Biaya QC Sebelum dan Sesudah GD&amp;T</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dampak finansial penerapan MMC dan bonus tolerance pada tingkat reject.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur penurunan biaya scrap tanpa mengubah mesin CNC.</p>
  <h4>Poin bahasan</h4><p>Tanpa MMC, banyak komponen sedikit meleset koordinat langsung dibuang padahal secara fungsi masih masuk baut.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan = jumlah_unit_terselamatkan x biaya_per_unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil data reject posisi dari lot bulan lalu. (2) Hitung ulang kelulusan setelah menambahkan bonus MMC. (3) Laporkan persen pengurangan scrap ke manajemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lot 500 pelat (biaya Rp 200 rb/unit), 40 pelat (8%) awalnya ditolak di bawah koordinat +/-; setelah menerapkan MMC bonus, 30 pelat kembali lulus (reject turun ke 2%), menghemat Rp 6 jt per lot. Latihan: jika produksi 12 lot/tahun, berapa total penghematan tahunan? (kunci: Rp 72 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk biaya pelatihan operator GD&amp;T.</p>
  <h4>Keterkaitan</h4><p>Bukti bisnis nyata mengapa GD&amp;T bernilai tinggi. Sumber: Cogorno (2011), Bab 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perbedaan Penting ASME vs ISO dalam Praktik</h2></summary>
<p><em>Catatan:</em> Mencegah salah terima produk ekspor/impor akibat beda interpretasi default kedua standar.</p>
  <details>
  <summary><h3>A. Aturan Amplop (Rule #1) vs Independency</h3></summary>
  <p><strong>Catatan:</strong> Mengenali apakah ukuran lokal otomatis membatasi bentuk kelengkungan atau tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan simbol E dalam lingkaran pada gambar ISO bila fungsi perakitan membutuhkan batas amplop.</p>
  <h4>Poin bahasan</h4><p>ISO 1101 menganggap ukuran dan bentuk berdiri sendiri (independen) kecuali dinyatakan lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol (E) pada ISO = Envelope requirement (setara Rule #1 ASME).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek blok judul standar gambar (ISO vs ASME). (2) Untuk gambar ISO, cek apakah ada simbol (E) pada fitur kawin. (3) Sesuaikan metode pemeriksaan gauge.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 50 H7 pada gambar ISO tanpa (E) bisa memiliki ukuran lokal 50,010 mm tetapi bengkok 0,030 mm dan masih dianggap lulus oleh sebagian vendor; menambahkan (E) mengunci amplop di 50,000 mm. Latihan: pada poros ASME 40,0 +/-0,1 mm dengan ukuran lokal aktual 40,05 mm, berapa maksimum kelengkungan yang masih diizinkan Rule #1? (kunci: 0,05 mm).</p>
  <h4>Batas Cakupan</h4><p>Rincian ISO 14405-1 lengkap tidak dibahas di buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Sumber perbedaan paling sering antara pabrik AS dan Eropa/Jepang. Sumber: ISO 1101:2017; ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>B. Simbol Datum dan Datum Target</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan notasi huruf datum dan penanganan ukuran datum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan operator CMM memahami arti MMB pada kedua standar.</p>
  <h4>Poin bahasan</h4><p>Sebagian simbol tampak serupa tetapi aturan perhitungannya untuk ukuran datum berbeda tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>ASME: MMB (Maximum Material Boundary); ISO: memakai simbol (M) pada referensi datum.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi huruf datum di FCF. (2) Periksa modifier pada setiap huruf datum. (3) Terapkan simulator sesuai standar pada blok judul.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 15 gambar proyek lintas negara yang diaudit, 3 gambar (20%) tidak mencantumkan standar acuan di blok judul sehingga memicu tafsir ganda antara vendor Jepang (ISO) dan klien AS (ASME). Latihan: bila 4 dari 20 gambar vendor kehilangan penanda standar, berapa persen gambar yang jelas standarnya? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Pelatihan perangkat lunak CAD tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Wajib dicek pada kontrak manufaktur internasional. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi Profil: UZ (ISO) vs U (ASME)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan zona profil tidak simetris antar-kedua standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pergeseran zona profil terbalik arah keluar/dalam material.</p>
  <h4>Poin bahasan</h4><p>ASME memakai simbol (U) dengan angka offset ke luar; ISO memakai UZ diikuti tanda + (keluar) atau - (kedalam).</p>
  <h4>Definisi &amp; notasi</h4><p>ASME [0,4 (U) 0,1] setara ISO [0,4 UZ -0,1] (pusat zona geser ke dalam 0,1 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar garis nominal permukaan. (2) Plot zona profil sesuai arah luar/dalam material. (3) Pastikan nilai maksimum keluar dan dalam sama antara kedua notasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada profil 0,60 mm ASME dengan (U) 0,10 mm (batas luar +0,10 mm, dalam -0,50 mm), pusat pita terletak pada -0,20 mm dari nominal sehingga ekuivalen dengan ISO [0,60 UZ -0,20]. Latihan: tentukan nilai pergeseran pusat zona untuk profil ASME [0,80 (U) 0,10] (kunci: +0,10 ke luar, -0,70 ke dalam, pusat di -0,30 mm -> UZ -0,30).</p>
  <h4>Batas Cakupan</h4><p>Notasi offset 3D kompleks dibahas pada standar penuh ISO 1101.</p>
  <h4>Keterkaitan</h4><p>Menjaga keselarasan gambar pemasok global. Sumber: ISO 1101:2017; ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Simbol Usang pada Gambar Lama</h3></summary>
  <p><strong>Catatan:</strong> Mengenali simbol concentricity dan symmetry pada cetak biru lama sebelum revisi 2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga agar produk warisan tetap dapat diproduksi dan diverifikasi secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Banyak mesin industri masih memakai gambar tahun 1990-an yang mencantumkan standar ASME Y14.5M-1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Gambar lama tetap sah sesuai edisi standar yang tertulis di blok judulnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca tahun standar pada blok judul. (2) Jangan memaksa aturan 2018 pada gambar 1994 tanpa ECN. (3) Saat merevisi gambar, perbarui ke Position atau Runout.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 50 gambar warisan mesin lama, 10 gambar (20%) masih memakai concentricity; mengubah 10 gambar tersebut ke Runout memangkas biaya audit rata-rata Rp 1 jt/gambar (total Rp 10 jt). Latihan: bila 8 dari 40 gambar masih memakai edisi lama, berapa persen gambar yang sudah modern? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsip historis ANSI Y14.5-1982.</p>
  <h4>Keterkaitan</h4><p>Membantu insinyur perawatan membaca cetak biru tua. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Sinkronisasi Standar Antar-Tim</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa singkat untuk memastikan desain, vendor, dan QC memakai aturan sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat standar acuan, satuan, dan pengecualian di halaman depan dokumen gambar.</p>
  <h4>Poin bahasan</h4><p>Kejelasan 1 baris teks di blok judul menghemat puluhan jam sengketa kualitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan standar (%) = (gambar jelas standar / total gambar) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Wajibkan baris 'GD&amp;T per ISO 1101:2017' atau 'ASME Y14.5-2018'. (2) Nyatakan suhu acuan 20 derajat C. (3) Konfirmasi ulang dalam rapat pre-production vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit pada 30 paket RFQ menemukan 27 sudah jelas mencantumkan standar (90%) dan 3 belum; memperbaiki 3 RFQ sebelum PO mencegah keterlambatan produksi. Latihan: bila 18 dari 25 dokumen lulus checklist sinkronisasi, berapa persen yang perlu perbaikan? (kunci: 28%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Panduan aman rilis gambar ke rantai pasok global. Sumber: ISO 1101:2017; ASME Y14.5-2018.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisis Tumpukan Toleransi (Stack-Up) dengan GD&amp;T</h2></summary>
<p><em>Catatan:</em> Menggabungkan batas ukuran linear (Buku 26) dengan deviasi orientasi dan posisi dalam 1D/2D.</p>
  <details>
  <summary><h3>A. Memasukkan Toleransi Posisi ke Loop Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan setengah nilai posisi ke anggaran celah worst-case.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung celah sisa dinding atau jarak tepi ketika lubang memiliki FCF posisi.</p>
  <h4>Poin bahasan</h4><p>Posisi diametral T_pos memberi pergeseran radial +/- T_pos/2 dari sumbu basic.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi posisi pada 1 sumbu = +/- (T_pos / 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung nominal jarak dari dimensi basic. (2) Tambahkan +/- (T_size/2) dari fitur. (3) Tambahkan +/- (T_pos/2) dari FCF posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pusat lubang dia. 10 +/-0,1 mm berada [20,0] mm dari tepi pelat dengan posisi dia. 0,40 mm. Sisa dinding nominal = 20,0 - 5,0 = 15,0 mm; variasi = 0,1 + 0,2 = 0,3 mm sehingga dinding minimum = 14,7 mm. Latihan: hitung dinding minimum bila posisi diperlonggar ke dia. 0,60 mm (kunci: 14,6 mm).</p>
  <h4>Batas Cakupan</h4><p>Tumpukan 3D Monte Carlo berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Buku 26 dan Buku 27 dalam perhitungan nyata. Sumber: Cogorno (2011), Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Memasukkan Bonus Tolerance ke Stack-Up</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran ekstrem terbesar yang sah saat fitur berada di LMC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jarak tepi tidak gagal saat lubang membesar dan menerima bonus penuh.</p>
  <h4>Poin bahasan</h4><p>Saat fitur pada LMC, toleransi posisi menjadi T_FCF + T_size sehingga pergeseran pusat maksimum membesar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran radial ekstrem = (T_FCF + T_size) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil nilai T_FCF dan lebar total ukuran fitur T_size. (2) Jumlahkan keduanya untuk mendapat T_pos maksimum di LMC. (3) Masukkan setengahnya ke loop jarak dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 10,0 +/-0,2 mm (T_size = 0,4 mm) dengan posisi dia. 0,20 mm (M) memiliki T_pos maksimum 0,60 mm di LMC (10,2 mm). Jarak nominal ke tepi 12,0 mm memberi dinding minimum = 12,0 - 5,1 - 0,30 = 6,60 mm. Latihan: hitung dinding minimum bila jarak nominal hanya 10,0 mm (kunci: 10,0 - 5,1 - 0,30 = 4,60 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaruh datum shift MMB pada tumpukan multi-part.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan kritis lupa menghitung bonus saat cek dinding tipis. Sumber: Cogorno (2011), Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Tumpukan Ketegaklurusan pada Jarak Jauh</h3></summary>
  <p><strong>Catatan:</strong> Menghitung amplifikasi sudut miring terhadap jarak kontak ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kesebangunan segitiga untuk mencari simpangan ujung balok atau pin.</p>
  <h4>Poin bahasan</h4><p>Kemiringan kecil pada dasar dapat menimbulkan pergeseran besar di puncak lengan panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_ujung = T_perp x (L_total / L_datum).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur panjang referensi datum L_datum dan panjang total lengan L_total. (2) Hitung rasio amplifikasi L_total / L_datum. (3) Kalikan dengan T_perp.</p>
  <h4>Contoh &amp; latihan</h4><p>Bidang penopang setinggi 50 mm diberi ketegaklurusan 0,05 mm tetapi menopang lengan sepanjang 250 mm (rasio 5x); ujung lengan dapat bergeser hingga 5 x 0,05 = 0,25 mm. Latihan: jika T_perp = 0,04 mm pada tinggi 40 mm dan panjang lengan 200 mm, hitung simpangan ujung maksimum (kunci: 0,20 mm).</p>
  <h4>Batas Cakupan</h4><p>Defleksi elastis akibat beban gaya dibahas di Mekanika Kekuatan Material.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahaya meremehkan amplifikasi sudut. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi RSS untuk Kombinasi Ukuran dan Posisi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketatnya toleransi dengan metode statistik akar jumlah kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil tumpukan dinding worst-case vs RSS.</p>
  <h4>Poin bahasan</h4><p>Penerapan RSS cocok untuk produksi massal terukur dengan Cpk stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>T_RSS = akar(t_size^2 + t_pos^2 + ...).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Konversi semua penyumbang variasi menjadi setengah-pita t_i. (2) Kuadratkan dan jumlahkan. (3) Tarik akar kuadrat lalu bandingkan terhadap worst-case.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan t_size = 0,10 mm, t_pos = 0,20 mm, dan t_edge = 0,15 mm: worst-case = 0,45 mm, sedangkan RSS = akar(0,01 + 0,04 + 0,0225) = 0,269 mm (-40,2% lebih ramping). Latihan: hitung T_RSS untuk t_1 = 0,12 mm dan t_2 = 0,16 mm (kunci: 0,20 mm).</p>
  <h4>Batas Cakupan</h4><p>Jangan gunakan RSS bila hanya membuat 1-5 unit prototipe.</p>
  <h4>Keterkaitan</h4><p>Mendukung efisiensi biaya komponen massal. Sumber: Cogorno (2011), Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Audit Ulang Rancangan Saat Terjadi Interferensi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah sistematis mencari penyumbang terbesar (Pareto) di tabel tumpukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfokuskan pengetatan hanya pada 1-2 penyumbang variasi teratas.</p>
  <h4>Poin bahasan</h4><p>Hukum Pareto berlaku pada stack-up: 2 dimensi biasanya memakan lebih dari 70% total variasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi (%) = (t_i / T_worst) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urutkan seluruh kontributor t_i dari terbesar ke terkecil. (2) Hitung persen kontribusi masing-masing. (3) Perketat hanya item nomor 1 atau ubah skema datum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada total tumpukan 0,80 mm dari 4 item (0,40; 0,20; 0,10; 0,10 mm), item pertama menyumbang 50% dan dua teratas 75%; memangkas item 1 menjadi 0,20 mm langsung menekan total ke 0,60 mm (-25%). Latihan: bila 3 kontributor bernilai 0,30; 0,15; dan 0,05 mm, berapa persen kontribusi item terbesar? (kunci: 60%).</p>
  <h4>Batas Cakupan</h4><p>Optimasi software CETOL/3DCS tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan metode perbaikan praktis. Sumber: Cogorno (2011), Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Verifikasi dan Metode Inspeksi GD&amp;T</h2></summary>
<p><em>Catatan:</em> Menjembatani gambar GD&amp;T ke ruang inspeksi menggunakan alat meja granit hingga CMM.</p>
  <details>
  <summary><h3>A. Pengukuran Tradisional dengan Meja Granit dan Dial Indicator</h3></summary>
  <p><strong>Catatan:</strong> Menginspeksi kerataan, kesejajaran, ketegaklurusan, dan runout tanpa CMM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan alat konvensional sudah memadai dan ekonomis.</p>
  <h4>Poin bahasan</h4><p>Kombinasi granite surface plate, height gauge, V-block, dan dial indicator mampu memeriksa 60-70% kontrol GD&amp;T dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi dial umumnya 0,01 mm atau 0,001 mm (mengikuti aturan 1:10).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bersihkan permukaan meja granit dan benda kerja. (2) Pasang datum simulator (V-block/siku). (3) Catat selisih bacaan tertinggi dan terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan kesejajaran pelat di meja granit hanya memakan 3 menit dibanding 15 menit setup CMM (-80% waktu tunggu antrean QC). Latihan: untuk 20 pelat, berapa menit waktu yang dihemat dengan metode meja granit? (kunci: 240 menit = 4 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak efisien untuk profil 3D bebas atau composite position.</p>
  <h4>Keterkaitan</h4><p>Solusi biaya rendah untuk bengkel skala kecil-menengah. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>B. Functional Gauge (Receiver Gauge) untuk Produksi Massal</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa pola lubang bermodifier MMC secara serentak dalam satu langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran pin gauge berdasarkan Virtual Condition.</p>
  <h4>Poin bahasan</h4><p>Receiver gauge langsung meniru komponen kawin terburuk sehingga menjamin rakitan 100%.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran pin gauge lubang = VC = MMC_lubang - T_pos.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung VC lubang menggunakan MMC dan T_pos. (2) Posisikan pin di koordinat basic dengan ketelitian lebih tinggi (~10x lebih ketat). (3) Uji apakah pelat masuk penuh tanpa dipaksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Memeriksa 500 pelat 4 lubang memakai functional gauge butuh 10 detik/pelat (83 menit total) dibanding 3 menit/pelat di CMM (1.500 menit, hemat 94,4%). Latihan: jika investasi gauge Rp 6 jt menghemat 20 jam kerja CMM @Rp 350 rb/jam, berapa penghematan bersih batch pertama? (kunci: Rp 1 jt).</p>
  <h4>Batas Cakupan</h4><p>Gauge hanya memberi putusan Lulus/Gagal tanpa angka deviasi tren.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Virtual Condition ke lantai produksi. Sumber: Cogorno (2011), Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Wajib Menggunakan CMM 3D</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria fitur yang terlalu kompleks atau mahal untuk alat manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi profile of a surface, datum target 3D, dan composite position sebagai kandidat utama CMM.</p>
  <h4>Poin bahasan</h4><p>CMM memberikan data angka X, Y, Z lengkap untuk analisis tren statistik dan root cause.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kepatutan: fitur 3D kompleks atau toleransi &lt; 0,02 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Saring daftar FCF gambar untuk mencari kontrol 3D/profil/komposit. (2) Cek akurasi CMM MPE_E terhadap toleransi (aturan 1:5 hingga 1:10). (3) Jadwalkan ke Buku 28.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rumah transmisi memiliki 24 simbol GD&amp;T: 14 dapat dicek alat manual (58,3%) dan 10 wajib CMM (41,7%), sehingga inspeksi dibagi seimbang agar CMM tidak macet. Latihan: bila 9 dari 18 simbol memerlukan CMM, berapa persen beban inspeksi dialihkan ke CMM? (kunci: 50%).</p>
  <h4>Batas Cakupan</h4><p>Cara kerja probe, kalibrasi, dan alignment CMM dibahas lengkap di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung dari Buku 27 ke Buku 28. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Rencana Inspeksi (Inspection Plan) dari FCF</h3></summary>
  <p><strong>Catatan:</strong> Memetakan setiap simbol GD&amp;T ke alat ukur, frekuensi sampel, dan format laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel balon gambar (ballooned drawing) yang siap dipakai QC.</p>
  <h4>Poin bahasan</h4><p>Ballooning memastikan tidak ada satu pun simbol pada gambar terlewat saat pemeriksaan artikel pertama (FAI).</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan rencana = (item terpetakan / total balon) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Beri nomor balon unik pada seluruh dimensi dan FCF. (2) Tulis metode ukur (dial, gauge, CMM) untuk tiap nomor. (3) Tentukan frekuensi (100% atau sampling).</p>
  <h4>Contoh &amp; latihan</h4><p>Gambar flensa dengan 25 balon (10 dimensi ISO 286 + 15 simbol GD&amp;T) dipetakan tuntas 25/25 (100%) sehingga inspektor baru langsung bekerja sesuai SOP. Latihan: bila 22 dari 25 balon telah memiliki metode ukur jelas, berapa persen kelengkapan inspection plan? (kunci: 88%).</p>
  <h4>Batas Cakupan</h4><p>Format spesifik AS9102 aerospace berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Praktik standar departemen mutu manufaktur. Sumber: Cogorno (2011), Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Ketidaksesuaian GD&amp;T dan Tindak Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan laporan merah CMM menjadi aksi korektif pada mesin CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kesalahan offset koordinat dari kesalahan kemiringan fixture.</p>
  <h4>Poin bahasan</h4><p>Laporan deviasi berpola seragam menunjukkan offset; pola acak menunjukkan getaran atau keausan alat.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi offset = -(rata-rata deviasi X, Y).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tinjau nilai deviasi X, Y rata-rata dari 3 sampel. (2) Jika pola konsisten searah, geser offset datum CNC sebesar nilai negatifnya. (3) Ukur ulang 1 artikel verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 4 lubang baut konsisten bergeser Delta_x = +0,12 mm dan Delta_y = -0,08 mm, menggeser offset program CNC sebesar (-0,12, +0,08) mm langsung menurunkan posisi diametral dari 0,288 mm ke &lt; 0,04 mm (-86%). Latihan: bila rata-rata pergeseran adalah dX = -0,09 mm dan dY = +0,06 mm, berapa nilai koreksi offset yang dimasukkan? (kunci: +0,09 mm dan -0,06 mm).</p>
  <h4>Batas Cakupan</h4><p>Pemrograman ulang G-code dibahas di rumpun Teknologi Pemesinan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dengan umpan balik proses nyata. Sumber: ISO 10360-2:2009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: GD&amp;T untuk Proses Manufaktur Khusus</h2></summary>
<p><em>Catatan:</em> Menyesuaikan aturan datum dan kontrol geometri pada pengelasan, pengecoran, sheet metal, dan plastik.</p>
  <details>
  <summary><h3>A. GD&amp;T pada Struktur Las (Weldment)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi distorsi panas pengelasan dengan toleransi realistis dan pemesinan pasca-las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan datum sementara pada bagian yang akan di-machining ulang setelah pengelasan.</p>
  <h4>Poin bahasan</h4><p>Pengelasan menimbulkan tegangan sisa dan melengkung 1-3 mm; mustahil meminta flatness 0,05 mm langsung dari hasil las.</p>
  <h4>Definisi &amp; notasi</h4><p>Machining allowance pasca-las umumnya 3-6 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Beri toleransi kasar ISO 13920 pada badan las. (2) Tambahkan allowance pada pad kontak. (3) Lakukan proses CNC akhir dan pasang GD&amp;T presisi hanya di permukaan hasil CNC.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka las 1.000 mm yang melengkung 2,5 mm setelah las akan tetap lulus datum A bila diberi allowance 5 mm pada pad dudukan motor lalu di-frais rata hingga flatness 0,10 mm. Latihan: bila distorsi las diperkirakan 3 mm dan keamanan tambahan 2 mm, berapa minimum allowance pada permukaan kawin? (kunci: 5 mm).</p>
  <h4>Batas Cakupan</h4><p>Prosedur parameter pengelasan dibahas di rumpun Pengelasan.</p>
  <h4>Keterkaitan</h4><p>Mencegah biaya straightening berlebihan pada rangka besar. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>B. GD&amp;T pada Komponen Lembaran Logam (Sheet Metal)</h3></summary>
  <p><strong>Catatan:</strong> Mengakomodasi sifat fleksibel dan springback saat menekuk pelat tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih modifier keadaan bebas (free state) atau restrained state saat inspeksi.</p>
  <h4>Poin bahasan</h4><p>Pelat tipis melendut oleh berat sendiri sehingga perlu diikat pada fixture simulasi perakitan.</p>
  <h4>Definisi &amp; notasi</h4><p>Restrained state note: 'Diukur saat dijepit pada datum target dengan torsi X Nm'.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan titik datum di area kaku dekat baut. (2) Beri catatan klem pengukuran bila part fleksibel. (3) Berikan toleransi posisi lebih longgar pada lubang setelah garis tekuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat baja tebal 1,5 mm sepanjang 600 mm melendut 1,2 mm di meja granit tanpa klem; setelah dijepit di 4 titik baut simulasi, kerataan aktualnya 0,25 mm (lulus batas 0,40 mm). Latihan: bila tanpa klem terbaca 0,80 mm dan batas adalah 0,50 mm, berapa persen penurunan deviasi saat klem memangkas bacaan ke 0,20 mm? (kunci: 75%).</p>
  <h4>Batas Cakupan</h4><p>Radius tekuk minimum berada di rumpun Pembentukan Logam.</p>
  <h4>Keterkaitan</h4><p>Penting bagi industri bodi mesin dan panel listrik. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>C. GD&amp;T pada Komponen Pengecoran (Casting)</h3></summary>
  <p><strong>Catatan:</strong> Memakai datum target dan profil untuk menyatukan cetakan kasar dengan pemesinan CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan koordinat datum target yang bebas dari garis pemisah cetakan (parting line).</p>
  <h4>Poin bahasan</h4><p>Parting line memiliki flash/burr yang merusak keakuratan datum jika dipakai sebagai permukaan kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak aman datum target dari parting line minimal 5-10 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Letakkan datum target pada dinding datar bersih jauh dari parting line. (2) Gunakan profile of a surface 1-2 mm untuk bodi luar cor. (3) Beri flatness/position ketat hanya pada area machining.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan datum target 12 mm menjauhi parting line memangkas selisih tinggi antar-cetakan dari 0,80 mm menjadi 0,15 mm (-81,3%). Latihan: jika 1 casting punya 24 fitur dan 6 di antaranya dimachining CNC, berapa persen fitur yang memakai toleransi ketat? (kunci: 25%).</p>
  <h4>Batas Cakupan</h4><p>Desain sistem saluran tuang dibahas di rumpun Pengecoran.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengecoran dengan kualitas pemesinan akhir. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>D. GD&amp;T pada Injeksi Plastik dan Komponen Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penolakan akibat warpage dan penyusutan tidak merata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rata-rata ketebalan dinding, flatness longgar, dan modifier MMC pada boss baut.</p>
  <h4>Poin bahasan</h4><p>Plastik memiliki variasi penyusutan 0,5-2,0% sehingga tidak tepat diberi toleransi logam CNC.</p>
  <h4>Definisi &amp; notasi</h4><p>T_plastik umum 3-5x lebih lebar dari logam CNC untuk ukuran sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek material (amorf vs kristalin) untuk risiko warpage. (2) Terapkan Profile All Over berbasis CAD. (3) Gunakan MMC pada lubang boss agar baut tetap mudah masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Housing plastik lebar 120 mm dengan toleransi posisi boss dia. 0,40 mm (M) pada lubang 4,2 +/-0,2 mm menghasilkan VC = 3,60 mm, aman untuk baut M3,5 meski terjadi susut minor. Latihan: hitung VC lubang boss 5,4 +/-0,2 mm (MMC = 5,2 mm) dengan posisi dia. 0,50 mm (M) (kunci: 4,70 mm).</p>
  <h4>Batas Cakupan</h4><p>Analisis aliran cetakan (moldflow) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan desain plastik dengan batas realistis cetakan. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>E. GD&amp;T pada Komponen Cetak 3D (Additive Manufacturing)</h3></summary>
  <p><strong>Catatan:</strong> Mengontrol deformasi termal dan kekasaran pasca-cetak dengan orientasi cetak tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fitur hasil cetak langsung (as-built) dari fitur pasca-CNC.</p>
  <h4>Poin bahasan</h4><p>Permukaan cetak 3D logam (LPBF) sering melengkung saat dilepas dari build plate.</p>
  <h4>Definisi &amp; notasi</h4><p>Surface Profile as-built logam umumnya 0,4-0,8 mm; pasca-CNC 0,05-0,10 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Beri catatan area datum pasca-machining. (2) Gunakan profile untuk saluran organik dalam. (3) Jadwalkan pemindaian CT/CMM untuk fitur kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Braket cetak 3D logam menghemat berat 40% (dari 2,0 kg menjadi 1,2 kg); hanya 4 lubang bantalan (20% luas permukaan) yang di-CNC untuk mencapai IT7 dan tegak lurus 0,03 mm. Latihan: bila 20% permukaan di-machining dan 80% dibiarkan as-built, berapa penghematan biaya finis dibanding machining 100%? (kunci: ~80% luas tidak perlu di-machining).</p>
  <h4>Batas Cakupan</h4><p>Detail parameter laser cetak 3D dibahas di rumpun Manufaktur Aditif.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dengan teknologi mutakhir. Sumber: ISO 1101:2017.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kesalahan Umum dalam Penggunaan GD&amp;T</h2></summary>
<p><em>Catatan:</em> Menghindari jebakan desain paling sering yang membuat gambar tidak terbaca atau biaya meledak.</p>
  <details>
  <summary><h3>A. Memasang Simbol Orientation Tanpa Datum</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembuatan FCF cacat aturan pada ketegaklurusan, kesejajaran, atau angularity.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kelengkapan kotak datum pada setiap kontrol orientasi, lokasi, dan runout.</p>
  <h4>Poin bahasan</h4><p>Simbol tegak lurus tanpa datum tidak memiliki referensi sudut 90 derajat sehingga ditolak oleh inspektor.</p>
  <h4>Definisi &amp; notasi</h4><p>Form = 0 datum wajib; Orientation/Location/Runout &gt;= 1 datum wajib.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa seluruh FCF pada gambar. (2) Pastikan tidak ada kotak datum kosong pada simbol orientasi/lokasi/runout. (3) Hapus datum bila memang simbol Form (flatness, circularity).</p>
  <h4>Contoh &amp; latihan</h4><p>Audit 40 gambar menemukan 3 bingkai ketegaklurusan tanpa huruf datum (7,5% cacat aturan), yang segera memicu RFI dari vendor. Latihan: jika 27 dari 30 bingkai FCF sudah benar aturan datumnya, berapa persen tingkat akurasi gambar? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk kesalahan format warna CAD.</p>
  <h4>Keterkaitan</h4><p>Cek dasar sebelum menandatangani gambar teknik. Sumber: ISO 1101:2017 Klausul 6.</p>
  </details>
  <details>
  <summary><h3>B. Memasang Modifier (M) pada Bidang Datar Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan modifier MMC/LMC hanya dipakai pada fitur ukuran (FOS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bidang datar (tidak punya diameter/lebar) dari fitur ukuran (lubang, poros, slot).</p>
  <h4>Poin bahasan</h4><p>Flatness (M) atau Perpendicularity bidang (M) tidak sah secara matematis karena tidak ada ukuran MMC.</p>
  <h4>Definisi &amp; notasi</h4><p>MMC/LMC sah hanya bila ada batas ukuran atas dan bawah berpasangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi target panah FCF. (2) Jika target adalah permukaan tunggal, hapus simbol (M)/(L). (3) Jika target adalah garis dimensi diameter/lebar, (M)/(L) diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 18 simbol modifier (M) pada satu gambar rakitan, 2 di antaranya salah tempel pada datum bidang datar (11,1% kesalahan) dan wajib dihapus agar program CMM tidak error. Latihan: bila 14 dari 16 penggunaan (M) sah pada fitur ukuran, berapa persen validitasnya? (kunci: 87,5%).</p>
  <h4>Batas Cakupan</h4><p>Aturan pengecualian khusus pada ASME lama tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghindari kebingungan tim inspeksi dan software CMM. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>C. Memberi Datum Ganda Tidak Fungsional</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemaksaan datum C pada fitur simetris yang tidak memiliki arah rotasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan cukup memakai 1 atau 2 datum (A-B) tanpa memaksakan datum C.</p>
  <h4>Poin bahasan</h4><p>Menambahkan datum C pada flensa bundar simetris tanpa alur pasak menciptakan biaya fixture palsu.</p>
  <h4>Definisi &amp; notasi</h4><p>Flensa bulat bebas putar cukup memakai [A | B] (5 DOF terkunci, rotasi bebas).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek apakah benda benar-benar punya fitur penghenti putar (keyway/lubang penepat). (2) Jika tidak ada, cukup berhenti di datum sekunder. (3) Sederhanakan FCF.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus datum C fiktif pada 10 gambar flensa bundar memangkas waktu setup CMM rata-rata 5 menit/part (total hemat 50 menit per batch 10 unit). Latihan: bila 1 batch 60 unit menghemat 4 menit/unit, berapa jam kerja CMM dihemat? (kunci: 4 jam).</p>
  <h4>Batas Cakupan</h4><p>Pengecualian pola lubang yang diindeks satu sama lain tetap memakai datum A-B.</p>
  <h4>Keterkaitan</h4><p>Menjaga gambar tetap ramping dan masuk akal. Sumber: Cogorno (2011), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi Bentuk Lebih Besar dari Toleransi Ukuran</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kewajaran angka flatness atau cylindricity terhadap batas ukuran +/-.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap kontrol bentuk memperketat, bukan melonggarkan, kontrol ukuran.</p>
  <h4>Poin bahasan</h4><p>Kerataan 0,30 mm pada ketebalan pelat 10 +/-0,1 mm (total pita 0,20 mm) adalah kontradiksi logis.</p>
  <h4>Definisi &amp; notasi</h4><p>T_form &lt; T_size (aturan umum tanpa modifier MMC).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung lebar pita ukuran T_size. (2) Bandingkan dengan angka T_form pada permukaan terkait. (3) Perkecil T_form hingga &lt;= 0,5 x T_size bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tebal pelat 12 +/-0,10 mm (T_size = 0,20 mm), flatness seharusnya &lt;= 0,08 mm (40% pita ukuran), bukan 0,25 mm. Latihan: bila diameter poros memiliki T_size = 0,040 mm, berapa batas atas kebulatan yang masuk akal (aturan 50%)? (kunci: 0,020 mm).</p>
  <h4>Batas Cakupan</h4><p>Pengecualian berlaku untuk kelurusan sumbu bermodifier MMC.</p>
  <h4>Keterkaitan</h4><p>Audit kewajaran numerik setiap FCF. Sumber: ISO 1101:2017 Klausul 17.</p>
  </details>
  <details>
  <summary><h3>E. Over-Tolerancing Akibat Kurang Memahami Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan kebiasaan menaruh posisi dia. 0,02 mm pada semua lubang secara merata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lonjakan ongkos produksi saat posisi diperketat 5x lipat tanpa alasan.</p>
  <h4>Poin bahasan</h4><p>Posisi dia. 0,02 mm menuntut mesin jig borer ber-AC, sedangkan lubang baut cukup dia. 0,50 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio biaya meningkat tajam saat T_pos turun di bawah 0,05 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung kebutuhan posisi riil memakai rumus fastener Bab 5B-C. (2) Berikan angka terlonggar yang masih menjamin rakitan. (3) Tandai fitur benar-benar kritis sebagai CTQ.</p>
  <h4>Contoh &amp; latihan</h4><p>Melonggarkan 4 lubang tutup dari posisi dia. 0,05 mm menjadi dia. 0,40 mm (sesuai rumus fixed fastener) memangkas ongkos CNC dari Rp 300 rb menjadi Rp 140 rb/unit (hemat Rp 160 rb/unit, atau Rp 16 jt per 100 unit). Latihan: jika 1 unit hemat Rp 120 rb untuk 250 unit/tahun, berapa total penghematan? (kunci: Rp 30 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi harga vendor.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dengan kesadaran biaya. Sumber: Cogorno (2011), Bab 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perbandingan Cepat: Tabel Simbol dan Aplikasi</h2></summary>
<p><em>Catatan:</em> Merangkum matriks keputusan cepat untuk memilih simbol GD&amp;T yang tepat.</p>
  <details>
  <summary><h3>A. Kapan Memakai Flatness vs Parallelism vs Perpendicularity</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga kontrol bidang paling sering dipakai pada pelat dan blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring berdasarkan apakah bidang berdiri sendiri atau terikat sudut 0/90 derajat ke datum.</p>
  <h4>Poin bahasan</h4><p>Flatness (0 datum), Parallelism (sudut 0 derajat ke datum), Perpendicularity (sudut 90 derajat ke datum).</p>
  <h4>Definisi &amp; notasi</h4><p>Flatness hanya membatasi bentuk sendiri; kedua lainnya membatasi orientasi sekaligus bentuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika bidang adalah datum primer A, pakai Flatness. (2) Jika bidang berlawanan muka A, pakai Parallelism. (3) Jika bidang tegak lurus A, pakai Perpendicularity.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu balok 6 sisi: 1 sisi menjadi Datum A (Flatness 0,02 mm), 1 sisi atas sejajar A (Parallelism 0,04 mm), 2 sisi tegak lurus A (Perpendicularity 0,05 mm), dan 2 sisi sisanya ukuran bebas (33,3% sisi kritis). Latihan: jika 6 dari 10 sisi casing perlu kontrol sudut 90 derajat terhadap A, simbol apa yang digunakan? (kunci: Perpendicularity).</p>
  <h4>Batas Cakupan</h4><p>Sudut selain 0 dan 90 derajat menggunakan Angularity.</p>
  <h4>Keterkaitan</h4><p>Panduan instan saat menggambar di CAD. Sumber: ISO 1101:2017 Tabel 3.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Memakai Circularity vs Cylindricity vs Runout</h3></summary>
  <p><strong>Catatan:</strong> Memilih kontrol terbaik untuk komponen berputar berdasarkan kebutuhan biaya dan alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kombinasi optimal untuk poros motor, bantalan, dan silinder hidrolik.</p>
  <h4>Poin bahasan</h4><p>Circularity (irisan 2D, 0 datum), Cylindricity (3D penuh, 0 datum), Runout (terikat sumbu datum).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya inspeksi naik dari Circular Runout &lt; Circularity &lt; Total Runout &lt; Cylindricity.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika prioritasnya goyangan terhadap sumbu bearing, pilih Runout. (2) Jika hanya bentuk lingkaran penampang, pilih Circularity. (3) Jika butuh kedap 3D penuh seperti spool hidrolik, pilih Cylindricity.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih Circular Runout 0,03 mm dibanding kombinasi Cylindricity + Coaxiality memangkas waktu inspeksi dari 14 menit ke 2 menit per poros (-85,7%). Latihan: untuk 30 poros, berapa menit total penghematan waktu inspeksi? (kunci: 360 menit = 6 jam).</p>
  <h4>Batas Cakupan</h4><p>Kekasaran arah keliling tetap diatur simbol Ra.</p>
  <h4>Keterkaitan</h4><p>Menghindari pemborosan pada komponen rotasi. Sumber: ISO 1101:2017 Tabel 3.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Memakai Position vs Profile</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fitur ukuran (lubang/slot) dari permukaan kontur bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan simbol posisi pada sumbu/bidang tengah dan profil pada permukaan luar.</p>
  <h4>Poin bahasan</h4><p>Position hanya berlaku untuk fitur ukuran (FOS); Profile berlaku untuk permukaan tunggal maupun pola kontur.</p>
  <h4>Definisi &amp; notasi</h4><p>Position = FOS (bisa pakai M/L); Profile = permukaan/garis (bisa pakai U/UZ).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika target memiliki diameter atau lebar (lubang, pin, alur), pakai Position. (2) Jika target adalah sisi luar, lengkungan, atau kurva bebas, pakai Profile. (3) Pastikan datum memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sebuah bracket, 4 lubang baut memakai Position (40% fitur), 2 tepi luar kontur memakai Profile (20%), dan 4 fitur lain ukuran linear (40%). Latihan: bila dari 20 fitur kritis 12 adalah lubang/slot dan 8 adalah kontur bebas, berapa persen yang memakai Position? (kunci: 60%).</p>
  <h4>Batas Cakupan</h4><p>Composite berlaku untuk keduanya (Bab 8D).</p>
  <h4>Keterkaitan</h4><p>Kaidah bersih mencegah salah simbol. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Modifier Penting dan Artinya</h3></summary>
  <p><strong>Catatan:</strong> Merangkum simbol lingkaran M, L, P, E, F, dan U dalam satu rujukan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari salah ketik modifier yang mengubah algoritma evaluasi CMM.</p>
  <h4>Poin bahasan</h4><p>M (MMC), L (LMC), P (Projected zone), E (Envelope ISO), F (Free state), U/UZ (Unequal profile).</p>
  <h4>Definisi &amp; notasi</h4><p>Masing-masing modifier mengubah rumus batas izin secara spesifik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek fungsi bonus (M/L) dan arah proyeksi baut (P). (2) Gunakan (E) pada gambar ISO bila butuh batas amplop. (3) Jangan gabungkan (M) dengan permukaan datar.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan (M) dan (P) bersama pada 8 lubang ulir fixed fastener meloloskan 100% rakitan tutup tanpa memaksa pengetatan mesin CNC. Latihan: berapa kombinasi modifier maksimum pada 1 FCF posisi lubang ulir tebal yang memakai batas MMC dan tinggi proyeksi 15 mm? (kunci: 2 modifier yaitu (M) dan (P) 15).</p>
  <h4>Batas Cakupan</h4><p>Simbol langka seperti Tangent Plane (T) hanya dirujuk pada standar penuh.</p>
  <h4>Keterkaitan</h4><p>Kamus ringkas meja kerja desainer. Sumber: ISO 1101:2017; ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Emas Menjaga Rasio T_geo terhadap T_size</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan panduan awal angka toleransi saat membuat rancangan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai awal wajar bagi flatness, perpendicularity, dan position sebelum analisis stack-up rinci.</p>
  <h4>Poin bahasan</h4><p>Titik awal praktis mencegah angka ekstrem terlalu ketat atau terlalu longgar di draf pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>T_form ~ 0,25-0,50 x T_size; T_orientation ~ 0,50 x T_size.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil T_size komponen dari ISO 286 (Buku 26). (2) Terapkan pengali awal 0,25-0,50 untuk kontrol bentuk/orientasi. (3) Uji kembali terhadap fungsi perakitan dan stack-up.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros 40 k6 (T_size = 16 um) diberi kebulatan awal 0,5 x 16 = 8 um dan silindrisitas 0,5 x 16 = 8 um sebagai titik mulai yang ekonomis. Latihan: untuk lubang 80 H7 (T_size = 30 um), berapa patokan awal kebulatan praktis pada rasio 0,4? (kunci: 12 um).</p>
  <h4>Batas Cakupan</h4><p>Nilai akhir tetap wajib divalidasi analisis fungsi dan stack-up.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan panduan angka cepat. Sumber: Cogorno (2011), Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Template Praktis GD&amp;T untuk Tim Rekayasa</h2></summary>
<p><em>Catatan:</em> Menyediakan lima instrumen dokumentasi siap pakai agar penerapan GD&amp;T rapi.</p>
  <details>
  <summary><h3>A. Template 1: Tabel Pemilihan Datum Reference Frame</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan alasan teknis pemilihan Datum A, B, dan C pada proyek baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi fungsi kontak, jumlah DOF terkunci, dan jenis simulator datum.</p>
  <h4>Poin bahasan</h4><p>Dokumentasi DRF mencegah revisi urutan datum di tengah produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan = (kolom terisi / total kolom) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftarkan ketiga datum A, B, C. (2) Catat jenis fitur (bidang/poros/target) dan DOF terkunci. (3) Tanda tangani oleh desain dan tim CMM.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lembar DRF untuk gearbox 3 komponen (18 sel wajib) diisi tuntas dalam 15 menit dan menekan pertanyaan setup CMM hingga 70%. Latihan: jika 15 dari 18 sel terisi sebelum rapat desain, berapa persen kelengkapan template? (kunci: 83,3%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan catatan resmi pada gambar CAD.</p>
  <h4>Keterkaitan</h4><p>Langkah awal setiap gambar baru. Sumber: Cogorno (2011), Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Template 2: Kalkulator Bonus Tolerance dan VC</h3></summary>
  <p><strong>Catatan:</strong> Mempermudah operator dan inspektor menghitung kelulusan lubang bermodifier MMC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi kolom Ukuran Aktual, MMC, Bonus, T_FCF, T_Izin, dan Status.</p>
  <h4>Poin bahasan</h4><p>Kalkulator tabel mengurangi salah hitung manual penjumlahan bonus di lantai produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Bonus = |Aktual - MMC|; Status = LULUS bila Aktual_Pos &lt;= T_FCF + Bonus.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Masukkan batas MMC dan T_FCF sekali di baris header. (2) Input ukuran aktual dan koordinat tiap sampel. (3) Baca status otomatis Lulus/Gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar hitung sederhana pada 25 sampel meloloskan 6 sampel tambahan (24%) yang sebelumnya salah ditolak karena bonus tidak dihitung. Latihan: jika dalam 40 sampel, 4 gagal di batas RFS tetapi 3 lulus dengan bonus MMC, berapa persen tingkat kelulusan akhir? (kunci: 39/40 = 97,5%).</p>
  <h4>Batas Cakupan</h4><p>Software CMM umumnya menghitung bonus otomatis (Buku 28).</p>
  <h4>Keterkaitan</h4><p>Sangat berguna bagi bengkel tanpa CMM otomatis penuh. Sumber: ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>C. Template 3: Lembar Stack-Up 1D + GD&amp;T</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kontribusi ukuran linear dan posisi/orientasi dalam satu tabel rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan kolom arah (+) dan (-) serta metode Worst-Case vs RSS.</p>
  <h4>Poin bahasan</h4><p>Satu lembar kerja terdokumentasi menjadi bukti teknis kuat saat terjadi rapat MRB.</p>
  <h4>Definisi &amp; notasi</h4><p>C_min = Nominal - T_worst (atau RSS).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Masukkan tiap segmen linear beserta tanda (+)/(-). (2) Tambahkan baris kontribusi posisi (T_pos/2) dan orientasi. (3) Bandingkan hasil akhir C_min terhadap target &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel 6 baris untuk jarak dinding lubang baut rampung dalam 20 menit dan membuktikan sisa dinding 2,40 mm (lulus target &gt;= 2,0 mm, margin +20%). Latihan: jika target minimum dinding 3,0 mm dan hasil C_min adalah 2,7 mm, berapa defisit yang harus diperbaiki? (kunci: 0,3 mm).</p>
  <h4>Batas Cakupan</h4><p>Analisis 3D toleransi kompleks memerlukan perangkat lunak khusus.</p>
  <h4>Keterkaitan</h4><p>Mencegah cacat perakitan sebelum cetak cetakan atau mold. Sumber: Cogorno (2011), Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Template 4: Ballooned Drawing dan Rencana Inspeksi FAI</h3></summary>
  <p><strong>Catatan:</strong> Menomori setiap FCF dan menghubungkannya ke alat ukur serta frekuensi inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan 100% fitur GD&amp;T memiliki rencana verifikasi yang terukur.</p>
  <h4>Poin bahasan</h4><p>Menghindari situasi desainer menaruh simbol canggih yang tidak punya alat ukur di pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan alat ukur (%) = (balon punya alat layak / total balon) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Beri nomor balon pada seluruh simbol GD&amp;T. (2) Petakan tiap nomor ke dial gauge, functional gauge, atau CMM. (3) Verifikasi ketersediaan alat sebelum PO rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit pada 30 balon FCF menemukan 27 siap diukur internal (90%) dan 3 profil kompleks harus dikirim ke lab CMM eksternal. Latihan: bila 16 dari 20 balon dapat diukur dengan alat meja granit internal, berapa persen cakupan alat internal? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan jadwal kalibrasi alat dibahas pada Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menutup celah antara gambar dan kemampuan QC. Sumber: Cogorno (2011), Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Template 5: Checklist Audit Rilis Gambar GD&amp;T (12 Poin)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan nol cacat standar sebelum gambar disetujui masuk lini produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa standar acuan, datum wajib, modifier FOS, basic dimensions, dan logika angka.</p>
  <h4>Poin bahasan</h4><p>Audit 12 poin menekan revisi gambar ECN akibat salah simbol GD&amp;T hingga lebih dari 50%.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor = (poin lulus / 12) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek baris standar ISO/ASME di blok judul. (2) Pastikan setiap simbol selain Form punya datum. (3) Verifikasi tidak ada (M) di permukaan datar.</p>
  <h4>Contoh &amp; latihan</h4><p>Gambar yang meraih skor 12/12 (100%) langsung dirilis; skor 10/12 (83,3%) ditahan untuk revisi 2 poin minor terlebih dahulu. Latihan: jika baru 9 dari 12 poin terpenuhi, berapa persen skor dan berapa item sisa? (kunci: 75%, sisa 3 item).</p>
  <h4>Batas Cakupan</h4><p>Review kekuatan material tetap terpisah pada tim desain struktur.</p>
  <h4>Keterkaitan</h4><p>Penutup blok template praktis. Sumber: ISO 1101:2017; ASME Y14.5-2018.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengantar Model-Based Definition (MBD) dan 3D PMI</h2></summary>
<p><em>Catatan:</em> Menyiapkan pembaca menghadapi transisi dari gambar 2D kertas ke anotasi 3D langsung pada CAD.</p>
  <details>
  <summary><h3>A. Apa Itu PMI (Product Manufacturing Information)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara FCF GD&amp;T dan datum ditempel langsung ke permukaan model 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali standar ISO 16792 untuk presentasi anotasi 3D yang terbaca manusia dan mesin.</p>
  <h4>Poin bahasan</h4><p>MBD mengurangi kesalahan transkripsi manual saat membuat gambar 2D dari model 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi PMI (%) = (waktu lama - waktu baru) / waktu lama x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih permukaan fungsional pada CAD 3D. (2) Sematkan datum dan FCF secara semantik (bukan sekadar teks). (3) Ekspor dalam format netral STEP AP242.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan PMI memangkas waktu pembuatan gambar komponen kompleks dari 16 jam menjadi 6 jam (-62,5% waktu desain) sekaligus siap dibaca langsung software CMM. Latihan: bila 1 tim membuat 20 model per bulan dan menghemat 8 jam per model, berapa jam kerja dihemat per bulan? (kunci: 160 jam).</p>
  <h4>Batas Cakupan</h4><p>Lisensi dan konfigurasi software CAD komersial tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Tren industri modern menuju pabrik pintar. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>B. Semantic vs Graphic Annotation di CAD</h3></summary>
  <p><strong>Catatan:</strong> Membedakan teks FCF gambar biasa dari data terstruktur yang bisa dibaca mesin CMM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tautan permukaan (associativity) tetap utuh saat diekspor.</p>
  <h4>Poin bahasan</h4><p>Anotasi semantik menyimpan tipe toleransi, nilai, modifier, dan ID permukaan secara digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat keterbacaan mesin = (FCF semantik / total FCF) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan fitur native GD&amp;T di software CAD (bukan kotak catatan teks). (2) Verifikasi warna highlight permukaan terkait. (3) Uji impor STEP AP242 di viewer CMM.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 18 dari 20 FCF pada file STEP AP242 bersifat semantik (90%), pemrogram CMM hanya perlu melengkapi 2 fitur secara manual (hemat 80% waktu pemrograman awal). Latihan: bila 15 dari 25 FCF terbaca otomatis di CMM, berapa persen efisiensi otomatisasi awal? (kunci: 60%).</p>
  <h4>Batas Cakupan</h4><p>Pembuatan program DMIS/CMM detail dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 27 ke otomasi CMM. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>C. Mengendalikan Variasi dengan Warna dan Section Plane 3D</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan tampilan irisan 3D untuk menjelaskan profil dan lubang dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat pandangan potongan yang jelas tanpa tumpang tindih garis anotasi.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan tampilan (saved views) membuat operator mudah memutar model 3D di tablet bengkel.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata FCF per saved view idealnya &lt;= 6 simbol.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan FCF berdasarkan fungsi (1 view untuk datum, 1 view untuk pola lubang, 1 view untuk profil). (2) Aktifkan section plane pada lubang dalam. (3) Verifikasi keterbacaan di sudut miring.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi 24 FCF ke dalam 4 saved views (rata-rata 6 FCF/view) menurunkan waktu pencarian informasi operator dari 5 menit menjadi 1 menit per fitur (-80%). Latihan: jika ada 35 FCF dan dibatasi maks 7 FCF per view, berapa minimal saved view yang harus dibuat? (kunci: 5 view).</p>
  <h4>Batas Cakupan</h4><p>Pengaturan hardware tablet lantai produksi di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Standar penyajian MBD yang ramah operator. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>D. Kesiapan Rantai Pasok untuk Gambar Tanpa Kertas</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah vendor pemesinan siap menerima model STEP AP242 dibanding PDF 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan fase transisi hibrida (PDF 2D + model 3D PMI) dengan aman.</p>
  <h4>Poin bahasan</h4><p>Sebagian vendor kecil masih bergantung pada PDF 2D sehingga validasi kesiapan wajib dilakukan sebelum transisi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan vendor (%) = (vendor lulus uji baca 3D / total vendor) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kirim 1 file uji STEP AP242 kepada semua vendor aktif. (2) Verifikasi mereka bisa membaca nilai datum dan FCF. (3) Pertahankan PDF ringkasan untuk vendor yang belum siap.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 15 vendor aktif, 9 vendor (60%) sudah siap penuh MBD/PMI dan 6 vendor (40%) masih membutuhkan paket PDF hibrida selama masa transisi 12 bulan. Latihan: jika 3 vendor tambahan berhasil ditingkatkan kemampuannya, berapa persen kesiapan baru? (kunci: 12/15 = 80%).</p>
  <h4>Batas Cakupan</h4><p>Kontrak legal kepemilikan IP file CAD berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Langkah realistis migrasi digital manufaktur. Sumber: ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi MBD ke Perangkat Lunak CMM (Jembatan Buku 28)</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana file PMI menghemat waktu pemrograman pemeriksaan 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur CAD PMI -> Impor CMM -> Eksekusi Probe -> Laporan Peta Warna.</p>
  <h4>Poin bahasan</h4><p>Integrasi langsung menghilangkan kesalahan ketik nilai toleransi oleh programmer CMM.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan error ketik = dari rata-rata ~3% menjadi 0% pada fitur semantik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ekspor model 3D ber-PMI. (2) Impor ke software CMM untuk memunculkan FCF otomatis. (3) Lakukan kalibrasi probe dan alignment sesuai Buku 28.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah komponen 50 fitur yang membutuhkan 4 jam input toleransi manual dapat diimpor otomatis dalam 10 menit (-95,8% waktu input awal). Latihan: jika 1 operator menghemat 3,5 jam untuk setiap 12 komponen baru per tahun, berapa jam kerja dihemat setahun? (kunci: 42 jam).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lengkap CMM dimulai pada Blueprint Buku 28.</p>
  <h4>Keterkaitan</h4><p>Membuka transisi langsung ke Buku 28. Sumber: ISO 10360-2:2009; ISO 1101:2017.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis GD&amp;T dan Transisi ke Buku 28 (CMM)</h2></summary>
<p><em>Catatan:</em> Menyatukan seluruh prinsip posisi, datum, profil, dan modifier serta menyiapkan kesiapan inspeksi 3D.</p>
  <details>
  <summary><h3>A. Rangkuman Lima Pilar Utama GD&amp;T</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis hubungan Form, Datum DRF, Orientation/Location, Modifier, dan Profile.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi satu komponen lengkap dengan mengintegrasikan kelima pilar.</p>
  <h4>Poin bahasan</h4><p>Desain GD&amp;T yang baik memisahkan fungsi, menghemat biaya, dan menjamin keterukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor penguasaan 5 pilar (%) = (pilar dikuasai / 5) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan kontrol Form menjaga datum primer. (2) Kunci DRF 3-2-1. (3) Terapkan Position/Profile dengan modifier MMC yang ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tim yang kuat di datum (90%), posisi (85%), dan bonus (80%), tetapi lemah di profil (40%) dan stack-up (45%) hanya meraih rata-rata 68%; menaikkan dua pilar lemah ke 80% mengangkat rata-rata ke 83% (+15 poin persen). Latihan: hitung skor rata-rata bila nilai kelima pilar adalah 90, 80, 85, 75, dan 70 (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran aktual 3D menggunakan CMM dibahas penuh di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Ringkasan padat seluruh isi Buku 27. Sumber: ISO 1101:2017; ASME Y14.5-2018.</p>
  </details>
  <details>
  <summary><h3>B. Menerjemahkan FCF ke Bahasa Probe CMM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan berapa minimum titik probe matematis yang dibutuhkan tiap simbol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan minimum matematis (mis. 3 titik bidang) dari praktik baik inspeksi CMM.</p>
  <h4>Poin bahasan</h4><p>Mengambil hanya jumlah titik minimum matematis tidak dapat mendeteksi kesalahan bentuk (flatness/kebulatan).</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum matematis bidang = 3 titik; lingkaran = 3 titik; silinder = 6 titik. Praktik baik: 2-3x lipat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi tipe fitur geometri pada FCF. (2) Tentukan jumlah titik minimum matematis. (3) Tambah titik sebar merata untuk mendeteksi bentuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur flatness bidang dengan 3 titik selalu menghasilkan 0,000 mm (palsu sempurna); mengambil 9 titik tersebar merata baru mengungkap gelombang 0,032 mm. Latihan: jika minimum matematis lingkaran 3 titik dan praktik baik menggunakan 4x lipat, berapa titik probe yang direkomendasikan? (kunci: 12 titik).</p>
  <h4>Batas Cakupan</h4><p>Strategi scanning dan filtrasi Gauss dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori geometri Buku 27 ke akuisisi data Buku 28. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Terpadu Penutup Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Menguji pembaca menghitung true position, bonus MMC, virtual condition, dan fixed fastener sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan satu kasus gambar flensa dari awal hingga keputusan lulus/gagal.</p>
  <h4>Poin bahasan</h4><p>Simulasi kesiapan insinyur sebelum turun meninjau gambar vendor nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>VC_lubang = MMC - T_pos; Posisi_aktual = 2 x akar(dX^2 + dY^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung T_pos dari rumus fixed fastener (H_min - F_max)/2. (2) Hitung VC lubang. (3) Verifikasi sampel dengan ukuran aktual dan dX, dY.</p>
  <h4>Contoh &amp; latihan</h4><p>Baut M8 (F_max = 8,0 mm), lubang 9,0 +/-0,2 mm (MMC = 8,8 mm): T_pos = (8,8 - 8,0)/2 = 0,40 mm (M), VC = 8,40 mm. Bila sampel aktual 9,0 mm (bonus 0,20 mm), batas izin = 0,60 mm; hasil dX=0,18, dY=0,24 -> posisi 0,60 mm (tepat lulus!). Latihan: jika dX=0,20 dan dY=0,20, berapa posisi aktualnya? (kunci: 0,566 mm, lulus).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk pemrograman software CMM.</p>
  <h4>Keterkaitan</h4><p>Validasi kompetensi akhir pembaca Buku 27. Sumber: Cogorno (2011), Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Kaitan Lanjutan ke Ketidakpastian Ukur (Buku 23)</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa keputusan Lulus/Gagal dekat batas GD&amp;T dipengaruhi ketidakpastian alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konsep guard banding sederhana pada batas posisi CMM.</p>
  <h4>Poin bahasan</h4><p>Hasil ukur posisi 0,198 mm pada batas 0,200 mm belum pasti lulus bila ketidakpastian CMM adalah 0,005 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas terima aman = T_FCF - U_CMM.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek spesifikasi ketidakpastian U_CMM dari sertifikat ISO 10360. (2) Kurangkan dari batas FCF untuk komponen kritis. (3) Evaluasi ulang nilai yang jatuh di zona abu-abu.</p>
  <h4>Contoh &amp; latihan</h4><p>Batas posisi 0,200 mm dengan U_CMM = 0,006 mm memberi batas terima ketat 0,194 mm dan batas tolak pasti 0,206 mm (zona abu-abu 0,012 mm atau 6% toleransi). Latihan: jika T_FCF = 0,100 mm dan U_CMM = 0,004 mm, hitung batas terima aman guard-banded (kunci: 0,096 mm).</p>
  <h4>Batas Cakupan</h4><p>Kalkulasi lengkap anggaran ketidakpastian GUM berada di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menutup celah antara teori toleransi ideal dan metrologi nyata. Sumber: ISO 10360-2:2009.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Pembaca Sebelum Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi 5 kompetensi inti GD&amp;T sudah dikuasai sebelum masuk CMM 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring kesiapan pembaca dalam membaca FCF, menyusun DRF 3-2-1, menghitung true position, bonus MMC, dan profil.</p>
  <h4>Poin bahasan</h4><p>Pembaca yang tuntas menguasai 5 kompetensi ini siap langsung mempelajari strategi probing dan alignment CMM di Buku 28.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan = (kompetensi terpenuhi / 5) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji diri membaca FCF tanpa melihat catatan. (2) Hitung 1 kasus true position + bonus MMC. (3) Tentukan urutan datum 3-2-1 untuk 1 komponen L.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang meraih skor 5/5 (100%) siap melangkah ke Buku 28; jika 3/5 (60%), ulangi Bab 3, Bab 5, dan Bab 7. Latihan: bila 4 dari 5 kompetensi telah tercapai, berapa persen kesiapan saat ini? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Blueprint Buku 27.</p>
  <h4>Keterkaitan</h4><p>Transisi langsung ke Blueprint Buku 28. Sumber: ISO 1101:2017; ISO 10360-2:2009.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>International Organization for Standardization. (2017).</strong> <em>ISO 1101:2017: Geometrical product specifications (GPS) - Geometrical tolerancing - Tolerances of form, orientation, location and run-out</em>. Geneva: ISO. <a href="https://cdn.standards.iteh.ai/samples/66777/accb9f85e8b64f108b5b205a0471539c/ISO-1101-2017.pdf">https://cdn.standards.iteh.ai/samples/66777/accb9f85e8b64f108b5b205a0471539c/ISO-1101-2017.pdf</a></li>
  <li><strong>American Society of Mechanical Engineers. (2018).</strong> <em>ASME Y14.5-2018: Dimensioning and Tolerancing</em> (ringkasan teknis Mitutoyo). <a href="https://www.mitutoyo.com/webfoo/wp-content/uploads/ASME_Y14.5-2018_Salsbury.pdf">https://www.mitutoyo.com/webfoo/wp-content/uploads/ASME_Y14.5-2018_Salsbury.pdf</a></li>
  <li><strong>Cogorno, G. R. (2011).</strong> <em>Geometric Dimensioning and Tolerancing for Mechanical Design</em> (2nd ed.). New York, NY: McGraw-Hill. ISBN <code>978-0-07-177212-9</code>. <a href="https://library.polinema.ac.id/book/lumajang/354/geometric-dimensioning-and-tolerancing-for-mechanical-design-2nd-edition">https://library.polinema.ac.id/book/lumajang/354/geometric-dimensioning-and-tolerancing-for-mechanical-design-2nd-edition</a></li>
  <li><strong>International Organization for Standardization. (2010).</strong> <em>ISO 286-1:2010: Geometrical product specifications (GPS) - ISO code system for tolerances on linear sizes - Part 1</em>. Geneva: ISO. <a href="https://www.scribd.com/document/445000532/BS-EN-ISO-286-1-2010-ISO-pdf">https://www.scribd.com/document/445000532/BS-EN-ISO-286-1-2010-ISO-pdf</a></li>
  <li><strong>International Organization for Standardization. (2009).</strong> <em>ISO 10360-2:2009: Geometrical product specifications (GPS) - Acceptance and reverification tests for coordinate measuring machines (CMM) - Part 2</em>. Geneva: ISO. <a href="https://cdn.standards.iteh.ai/samples/40954/baad7453cc18425894e6d3ae50aed66d/ISO-10360-2-2009.pdf">https://cdn.standards.iteh.ai/samples/40954/baad7453cc18425894e6d3ae50aed66d/ISO-10360-2-2009.pdf</a></li>
</ol>