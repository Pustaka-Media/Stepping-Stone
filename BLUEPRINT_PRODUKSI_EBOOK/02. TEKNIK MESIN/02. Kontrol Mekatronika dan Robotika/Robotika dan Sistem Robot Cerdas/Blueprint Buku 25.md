<h1>Mesin yang Menyerupai Kita: Sejarah, Anatomi, dan Klasifikasi Robot</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok Robotika dan Sistem Robot Cerdas | Blueprint Buku 25 | Cakupan 20 bab, 102 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Sejarah robotika dari otomaton hingga robot modern; definisi robot menurut ISO 8373:2021; anatomi robot: mekanik (link, joint, manipulator), aktuator (pengantar — rincian milik rumpun Sensor dan Aktuator), end-effector, controller, dan power; klasifikasi: robot industri, mobile, humanoid, kolaboratif, servis; kegunaan dan aplikasi per industri; anatomi sel robot pabrik. TIDAK membahas kinematika (milik Buku 27 (Kontrol Mekatronika dan Robotika) dan seterusnya), tidak membahas sensor detail (milik rumpun Sensor dan Aktuator), dan tidak membahas standar keselamatan lengkap (milik Buku 34 (Kontrol Mekatronika dan Robotika)).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>ISO 8373:2021. <em>Robotics — Vocabulary</em> (Ed. 3). Geneva: International Organization for Standardization.</li>
<li>Craig, J. J. (2018). <em>Introduction to Robotics: Mechanics and Control</em> (Ed. 4). Harlow: Pearson Education.</li>
<li>Niku, S. B. (2020). <em>Introduction to Robotics: Analysis, Control, Applications</em> (Ed. 3). Hoboken: Wiley.</li>
<li>Siciliano, B., &amp; Khatib, O. (Eds.). (2016). <em>Springer Handbook of Robotics</em> (Ed. 2). Cham: Springer.</li>
<li>ISO 9409-1:2004. <em>Manipulating industrial robots — Mechanical interfaces — Part 1: Plates</em>. Geneva: ISO.</li>
<li>ISO 9283:1998. <em>Manipulating industrial robots — Performance criteria and related test methods</em>. Geneva: ISO.</li>
</ul>

<h2>Daftar Bab Buku 25</h2>

<details>
<summary><h2>Bab 1: Dari Otomaton Kuno hingga Kelahiran Robotika Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri garis sejarah perkembangan mesin otomatis dari mekanisme jam kuno hingga robot industri terprogram pertama.</p>
  <details>
  <summary><h3>A. Otomaton Mekanis di Era Kuno dan Renaisans</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami perbedaan antara otomaton berbasis urutan mekanis tetap dengan robot yang dapat diprogram ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan antara otomaton berbasis urutan mekanis tetap dengan robot yang dapat diprogram ulang.</p>
  <h4>Poin bahasan</h4><p>Sejak zaman Heron dari Iskandariah dan era al-Jazari hingga mekanisme jam Eropa abad ke-18, manusia merancang boneka mekanis bergerak memakai roda gigi, cam, dan pemberat. Seluruh geraknya bersifat kaku tanpa umpan balik sensor maupun kemampuan ubah program.</p>
  <h4>Definisi &amp; notasi</h4><p>Otomaton adalah mekanisme penggerak mandiri berurutan tetap tanpa pemrograman ulang maupun adaptasi sensorik (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Garis evolusi: Otomaton (urutan tetap) → Mesin NC (program kaku) → Robot Terprogram (adaptif &amp; dapat diubah).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah figur jam mekanis yang membunyikan lonceng setiap jam penuh bukan robot menurut definisi modern karena gerakannya tidak dapat diubah tanpa memahat ulang roda gigi cam. Latihan: sebutkan dua keterbatasan utama otomaton mekanis dibanding robot pabrik.</p>
  <h4>Batas Cakupan</h4><p>Pengantar sejarah teknik robotika; tidak membahas kronologi budaya secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar definisi robot ISO 8373:2021 pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyebut setiap mesin mekanis otomatis kuno sebagai robot dalam arti teknis modern.</p>
  </details>
  <details>
  <summary><h3>B. Asal Kata Robot dan Pengaruh Sastra Karel Čapek</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan lahirnya istilah &#x27;robot&#x27; pada drama R.U.R. tahun 1920 serta dampaknya terhadap persepsi masyarakat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan lahirnya istilah &#x27;robot&#x27; pada drama R.U.R. tahun 1920 serta dampaknya terhadap persepsi masyarakat.</p>
  <h4>Poin bahasan</h4><p>Istilah robot diperkenalkan oleh penulis Ceko Karel Čapek dalam drama <em>Rossum&#x27;s Universal Robots</em> (1920) yang berasal dari kata <em>robota</em> (kerja paksa). Dalam sastra, robot sering digambarkan menyerupai manusia, padahal mayoritas robot nyata justru berbentuk lengan industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Isaac Asimov kemudian memopulerkan istilah &#x27;robotics&#x27; dan etika imajiner Tiga Hukum Robotika pada fiksi ilmiah 1940-an (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontras konsep: Robot fiksi (meniru bentuk manusia) vs Robot teknik (dioptimalkan untuk fungsi tugas).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini las bodi mobil, bentuk lengan artikulasi 6-sumbu jauh lebih efisien, cepat, dan kuat dibandingkan bentuk tubuh humanoid berkaki dua. Latihan: mengapa fiksi ilmiah sering membentuk ekspektasi keliru mengenai wujud robot industri?</p>
  <h4>Batas Cakupan</h4><p>Konteks historis terminologi robotika.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan klasifikasi humanoid vs industri pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh robot nyata harus memiliki kepala, dua tangan, dan dua kaki.</p>
  </details>
  <details>
  <summary><h3>C. Unimate (1961): Robot Industri Pertama di Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi terobosan George Devol dan Joseph Engelberger yang melahirkan industri robotika modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi terobosan George Devol dan Joseph Engelberger yang melahirkan industri robotika modern.</p>
  <h4>Poin bahasan</h4><p>George Devol mematenkan konsep manipulator terprogram pada 1954 dan bersama Joseph Engelberger membangun Unimate. Pada 1961, Unimate dipasang di pabrik General Motors untuk mengambil dan menumpuk komponen logam die-casting panas yang berbahaya bagi pekerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Unimate menggunakan penggerak hidrolik dan memori drum magnetik untuk menyimpan urutan titik posisi (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tonggak kunci: 1954 (Paten Programmed Article Transfer) → 1961 (Instalasi GM) → Era otomasi berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu unit Unimate mampu menggantikan kerja berulang manusia di dekat tungku bersuhu di atas 300 C tanpa kelelahan dan konsisten selama 24 jam. Latihan: sebutkan dua alasan mengapa industri otomotif menjadi pengadopsi robot pertama.</p>
  <h4>Batas Cakupan</h4><p>Sejarah awal robotika industri.</p>
  <h4>Keterkaitan</h4><p>Menuju era robot listrik dan kontrol mikroprosesor pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira robot pabrik pertama sudah memakai motor servo listrik dan komputer digital modern.</p>
  </details>
  <details>
  <summary><h3>D. Revolusi Kontrol Komputer: Stanford Arm dan PUMA</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis peralihan dari robot hidrolik berat menuju lengan bertenaga listrik terintegrasi komputer mini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis peralihan dari robot hidrolik berat menuju lengan bertenaga listrik terintegrasi komputer mini.</p>
  <h4>Poin bahasan</h4><p>Pada akhir 1960-an hingga 1970-an, Victor Scheinman mengembangkan Stanford Arm bertenaga listrik yang sepenuhnya dikendalikan komputer. Desain ini melahirkan PUMA 560 (1978) yang menjadi prototipe robot industri 6-sumbu modern sekaligus alat riset universitas.</p>
  <h4>Definisi &amp; notasi</h4><p>PUMA (Programmable Universal Machine for Assembly) mempopulerkan konfigurasi lengan artikulasi 6 derajat kebebasan (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peralihan penggerak: Hidrolik berat (era 1960-an) → Servo listrik presisi (era akhir 1970-an).</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan PUMA 560 berkapasitas beban ringan (~2,5 kg) memiliki akurasi pengulangan sekitar 0,1 mm sehingga cocok untuk perakitan komponen elektronik kecil. Latihan: sebutkan satu keunggulan utama motor servo listrik dibanding penggerak hidrolik untuk ruang bersih.</p>
  <h4>Batas Cakupan</h4><p>Tonggak desain mekanik elektrikal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anatomi lengan artikulasi di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran komputasi digital yang memungkinkan pemrograman lintasan halus.</p>
  </details>
  <details>
  <summary><h3>E. Lahirnya Robot Kolaboratif (Cobot) Abad ke-21</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menelusuri kemunculan robot ringan berbatas gaya yang dirancang bekerja berdampingan dengan manusia tanpa pagar kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri kemunculan robot ringan berbatas gaya yang dirancang bekerja berdampingan dengan manusia tanpa pagar kaku.</p>
  <h4>Poin bahasan</h4><p>Memasuki dekade 2000-an, kebutuhan fleksibilitas produksi skala kecil melahirkan generasi cobot seperti produk Universal Robots (2008). Berbekal sensor torsi sambungan dan konstruksi bulat ringan, cobot dapat langsung dihentikan dengan sentuhan tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cobot menggeser paradigma dari pemisahan fisik penuh menuju kolaborasi aman berbasis pembatasan daya dan gaya (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evolusi sel pabrik: 1960-an (pagar penuh) → 2010-an (ruang kerja berbagi dengan pembatasan gaya/kecepatan).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah cobot berbeban 5 kg dapat diprogram hanya dengan menuntun tangannya secara langsung (hand-guiding) ke titik kerja dalam waktu kurang dari 15 menit. Latihan: sebutkan satu situasi di mana robot industri berpagar tetap lebih unggul daripada cobot.</p>
  <h4>Batas Cakupan</h4><p>Pengantar sejarah cobot; aturan keselamatan lengkap ada di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke klasifikasi cobot pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap cobot otomatis aman dalam semua aplikasi meskipun memegang pisau tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pilar Perkembangan Robotika: Mekanik, Kendali, dan Kecerdasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas empat generasi evolusi robotika serta disiplin ilmu yang menyusun satu sistem robot utuh.</p>
  <details>
  <summary><h3>A. Empat Generasi Evolusi Sistem Robot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengelompokkan kemajuan robot dari pemutar ulang gerak buta hingga agen otonom yang belajar dari lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan kemajuan robot dari pemutar ulang gerak buta hingga agen otonom yang belajar dari lingkungan.</p>
  <h4>Poin bahasan</h4><p>Generasi pertama mengulang lintasan tetap tanpa sensor eksternal. Generasi kedua memakai sensor dasar (sentuh/optik). Generasi ketiga bersifat adaptif dengan visi komputer dan perencanaan gerak. Generasi keempat mengintegrasikan kecerdasan buatan dan kolaborasi multi-robot.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi generasi robotik mencerminkan peningkatan derajat persepsi, otonomi, dan fleksibilitas tugas (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gen 1 (Play-back) → Gen 2 (Sensor dasar) → Gen 3 (Cerdas/Visi) → Gen 4 (Otonom/Kolaboratif).</p>
  <h4>Contoh &amp; latihan</h4><p>Robot las titik era 1980-an yang tetap mengelas udara kosong saat pelat mobil tidak ada termasuk Generasi 1. Latihan: klasifikasikan robot AMR gudang yang mampu memutar jalur menghindari kotak jatuh di lorong.</p>
  <h4>Batas Cakupan</h4><p>Kerangka klasifikasi historis teknologi.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan konsep otonomi ISO 8373:2021 Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kemampuan pemrograman cepat dengan tingkat otonomi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Robotika sebagai Disiplin Interdisipliner</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan kontribusi teknik mesin, teknik elektro, ilmu komputer, dan ergonomi dalam membangun robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kontribusi teknik mesin, teknik elektro, ilmu komputer, dan ergonomi dalam membangun robot.</p>
  <h4>Poin bahasan</h4><p>Tidak ada satu cabang ilmu tunggal yang sanggup merancang robot modern. Teknik mesin merancang struktur, transmisi, dan kinematika; teknik elektro menangani motor, catu daya, dan elektronika; ilmu komputer membangun algoritma kontrol, persepsi, dan AI.</p>
  <h4>Definisi &amp; notasi</h4><p>Robotika menyatukan subsistem mekanis, aktuasi, penginderaan, pemrosesan, dan antarmuka manusia dalam satu loop tertutup (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>4 pilar: Mekanik (tubuh) + Elektro/Aktuator (otot/saraf) + Sensor (indera) + Komputasi (otak).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat robot gagal mengangkat beban tepat waktu, masalahnya bisa berasal dari kelemahan torsi gearbox (mesin), lonjakan arus driver (elektro), atau keterlambatan kode (komputer). Latihan: sebutkan contoh masalah robot yang menuntut kolaborasi insinyur mesin dan perangkat lunak.</p>
  <h4>Batas Cakupan</h4><p>Gambaran umum disiplin teknik.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan batas seri buku Kontrol Mekatronika dan Robotika.</p>
  <h4>Kesalahan umum</h4><p>Fokus hanya pada kecanggihan algoritma sambil mengabaikan kekakuan mekanis lengan.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Mikroprosesor dan Sensor Murah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis bagaimana turunnya harga sensor MEMS, kamera CMOS, dan komputasi tertanam memicu ledakan robot servis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana turunnya harga sensor MEMS, kamera CMOS, dan komputasi tertanam memicu ledakan robot servis.</p>
  <h4>Poin bahasan</h4><p>Penurunan biaya IMU, LiDAR solid-state, dan prosesor hemat daya memungkinkan robot keluar dari pabrik besar menuju rumah, gudang kecil, hingga pertanian. Sebelum tahun 2000, sensor pemetaan ruangan seharga ratusan juta rupiah.</p>
  <h4>Definisi &amp; notasi</h4><p>Aksesibilitas komponen komputasi dan sensor mempercepat transisi robot dari aplikasi khusus ke produk massal (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh dampak: harga laser scanner navigasi turun drastis sehingga robot vakum rumah tangga menjadi terjangkau luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot pembersih lantai modern memakai sensor optik, bumper, dan pemetaan digital untuk membersihkan seluruh kamar tanpa menabrak berulang. Latihan: sebutkan dua komponen utama yang membuat robot mobile modern jauh lebih ringan dibanding versi 1990-an.</p>
  <h4>Batas Cakupan</h4><p>Konteks perkembangan teknologi modern.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan robot servis Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran penting pengurangan biaya sensor terhadap adopsi pasar massal.</p>
  </details>
  <details>
  <summary><h3>D. Peran Standarisasi Global dalam Pertumbuhan Robotika</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan manfaat standar internasional seperti ISO 8373 dan ISO 9409 bagi ekosistem vendor dan pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan manfaat standar internasional seperti ISO 8373 dan ISO 9409 bagi ekosistem vendor dan pengguna.</p>
  <h4>Poin bahasan</h4><p>Standar bersama menyatukan istilah teknis, pola baut flensa pergelangan tangan, serta protokol komunikasi. Berkat standar seperti ISO 9409-1, gripper dari satu produsen dapat dipasang langsung ke lengan robot dari produsen berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Harmonisasi standar internasional ISO/TC 299 menurunkan hambatan integrasi dan memperjelas syarat keselamatan lintas negara (ISO 8373:2021; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Standar kunci: ISO 8373:2021 (kosakata), ISO 9409-1 (flensa mekanis), ISO 10218 (keselamatan industri, dirujuk Buku 34).</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik yang mengganti lengan robot rusak dengan merek lain tetap dapat memakai kembali alat las lama karena pola baut flensa sama-sama memenuhi ISO 9409-1. Latihan: sebutkan satu kerugian jika tidak ada standar kosakata robot global.</p>
  <h4>Batas Cakupan</h4><p>Gambaran peran standar; aturan keselamatan rinci dibahas di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke definisi resmi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membeli end-effector khusus tanpa memeriksa kesesuaian pola baut flensa standar.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Membedakan Otomasi Kaku, Otomasi Fleksibel, dan Robot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan lini perakitan satu produk berkecepatan tinggi dengan sel robot yang dapat berganti tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan lini perakitan satu produk berkecepatan tinggi dengan sel robot yang dapat berganti tugas.</p>
  <h4>Poin bahasan</h4><p>Mesin cetak botol khusus (hard automation) memproduksi ratusan unit per menit tetapi hanya bisa membuat satu ukuran botol. Robot (flexible automation) berkecepatan sedang namun dapat diprogram ulang dalam hitungan menit untuk produk berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva volume vs variasi menentukan apakah perusahaan lebih hemat memakai mesin khusus atau sel robotik (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Volume tinggi/variasi rendah → Otomasi kaku; Volume sedang/variasi beragam → Robot fleksibel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik baut standar memproduksi jutaan unit identik per hari memakai mesin tempa khusus, bukan lengan robotik 6-sumbu. Latihan: pilih jenis otomasi terbaik untuk bengkel las pesanan khusus yang mengganti bentuk produk tiap hari.</p>
  <h4>Batas Cakupan</h4><p>Analisis pemilihan teknologi tingkat awal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan aplikasi industri Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai robot mahal untuk tugas yang jauh lebih cepat dan murah dikerjakan mekanisme cam sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Definisi Resmi Robot Menurut ISO 8373:2021</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas definisi formal robot, otonomi, serta pembedaan antara robot, manipulator, dan perangkat robotik menurut ISO 8373:2021.</p>
  <details>
  <summary><h3>A. Elemen Wajib Definisi Robot (ISO 8373:2021)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi tiga kriteria utama: mekanisme teraktuasi, terprogram pada dua atau lebih sumbu, dan memiliki derajat otonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga kriteria utama: mekanisme teraktuasi, terprogram pada dua atau lebih sumbu, dan memiliki derajat otonomi.</p>
  <h4>Poin bahasan</h4><p>Menurut edisi ketiga ISO 8373:2021, robot adalah mekanisme teraktuasi yang dapat diprogram pada dua atau lebih sumbu dengan tingkat otonomi tertentu, bergerak di lingkungannya untuk menjalankan tugas yang dimaksudkan. Pembaruan 2021 menggantikan edisi 2012.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 8373:2021 (Edisi ke-3, November 2021) membagi kategori utama menjadi robot industri, robot servis, dan robot medis (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga syarat uji: 1. Teraktuasi (energi ke gerak); 2. Terprogram ≥ 2 sumbu; 3. Memiliki derajat otonomi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pemanggang roti otomatis tidak memenuhi definisi robot karena tidak memiliki aktuasi gerak terprogram dua sumbu. Latihan: uji apakah pintu geser otomatis supermarket termasuk robot menurut ISO 8373:2021.</p>
  <h4>Batas Cakupan</h4><p>Analisis definisi kosakata ISO 8373:2021; syarat keselamatan spesifik dibahas di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menjadi filter pembeda seluruh sistem pada Bab 12 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merujuk edisi lama ISO 8373:2012 tanpa memperhatikan pembaruan istilah di edisi 2021.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Derajat Otonomi vs Teleoperasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan sistem yang mengambil keputusan sendiri berdasarkan persepsi sensor dari alat yang sepenuhnya disetir manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sistem yang mengambil keputusan sendiri berdasarkan persepsi sensor dari alat yang sepenuhnya disetir manusia.</p>
  <h4>Poin bahasan</h4><p>ISO 8373:2021 mendefinisikan otonomi sebagai kemampuan menjalankan tugas yang dimaksud berdasarkan status saat ini dan penginderaan tanpa intervensi manusia. Alat bedah atau drone yang dikendalikan joystick penuh berstatus teleoperasi, bukan robot otonom penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat otonomi berada pada spektrum kontinu dari kendali manual langsung hingga otonomi penuh di lingkungan dinamis (ISO 8373:2021; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Spektrum: Manual penuh → Teleoperasi berbantuan → Semi-otonom → Otonom penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan penjinak bom yang menyalin setiap gerak joystick operator berstatus teleoperated manipulator; bila ia mampu kembali sendiri ke titik awal saat sinyal putus, ia mulai memiliki fungsi otonom terbatas. Latihan: di posisi mana Anda menempatkan mesin cuci otomatis modern?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan konseptual otonomi dasar.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk klasifikasi mobile robot Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap kendaraan remote control mainan sebagai robot otonom.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan Robot, Manipulator, dan Robotic Device</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan istilah yang tepat saat menyusun spesifikasi teknis agar tidak rancu antara lengan mekanis dan sistem robot lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan istilah yang tepat saat menyusun spesifikasi teknis agar tidak rancu antara lengan mekanis dan sistem robot lengkap.</p>
  <h4>Poin bahasan</h4><p>Manipulator adalah mekanisme mesin yang terdiri dari rangkaian link dan joint untuk menggenggam atau memindahkan benda. Satu unit manipulator belum menjadi robot utuh tanpa kontroler, sistem pemrograman, dan fungsi otonomi.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 8373:2021 memisahkan <em>robot</em>, <em>manipulator</em>, <em>robot system</em>, dan <em>robotic device</em> (misal perangkat bantu eksoskeleton; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan konseptual: Robot = Manipulator/Platform + Controller + Power + Pemrograman/Otonomi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kran pengangkat kayu yang dikendalikan langsung oleh tuas hidrolik operator disebut manipulator manual, bukan robot industri. Latihan: jelaskan perbedaan antara <em>robot</em> dan <em>robot system</em> saat membeli unit pabrik.</p>
  <h4>Batas Cakupan</h4><p>Ketepatan terminologi rekayasa.</p>
  <h4>Keterkaitan</h4><p>Dasar penamaan komponen Bab 4 hingga Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyebut sebuah rangka lengan tanpa motor dan tanpa kontroler sebagai &#x27;robot siap pakai&#x27;.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Resmi ISO 8373:2021 (Industri, Servis, Medis)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami pembagian fungsional utama standar berdasarkan lingkungan pemakaian dan sifat tugasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pembagian fungsional utama standar berdasarkan lingkungan pemakaian dan sifat tugasnya.</p>
  <h4>Poin bahasan</h4><p>Robot industri ditujukan untuk aplikasi manufaktur otomatis (tetap atau bergerak). Robot servis menjalankan tugas berguna bagi manusia atau peralatan di luar otomasi industri, sedangkan robot medis mencakup aplikasi klinis/bedah khusus. Edisi 2021 turut menambahkan istilah robot modular dan wearable.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 8373:2021 memperluas kosakata mencakup <em>medical robot</em> dan <em>wearable robot</em> guna mengikuti pertumbuhan industri global (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>3 domain besar ISO: Industrial (pabrik), Service (profesional/personal), Medical (kesehatan).</p>
  <h4>Contoh &amp; latihan</h4><p>Robot pengecat mobil di pabrik masuk domain Industrial, robot pengantar makanan di hotel masuk Service, dan lengan bantu bedah ortopedi masuk Medical. Latihan: apakah robot las yang dipasang di atas kendaraan bergerak di galangan kapal masuk domain industri atau servis?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi terminologi standar global.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan Bab 12 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu jenis standar keselamatan berlaku seragam untuk robot mainan, pabrik, dan bedah.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Robot vs Mesin CNC dan AGV Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguji batas definisi pada mesin perkakas otomatis dan kendaraan pemandu rel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji batas definisi pada mesin perkakas otomatis dan kendaraan pemandu rel.</p>
  <h4>Poin bahasan</h4><p>Mesin CNC memiliki beberapa sumbu terprogram presisi tinggi, namun dirancang khusus sebagai mesin pemotong material dengan ruang kerja tertutup tetap. Menurut standar, mesin CNC dikelompokkan sebagai <em>machine tool</em>, bukan robot industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan praktis terletak pada fleksibilitas fungsi umum dan interaksi terhadap lingkungan (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mesin CNC = proses pemesinan khusus; Robot Industri = multi-guna (las, angkat, rakit, cat).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lengan 6-sumbu di lini sama bisa berganti tugas dari mengelas menjadi mengangkat palet cukup dengan mengganti gripper dan program. Latihan: mengapa AGV pengikut garis magnetik kaku disebut memiliki derajat otonomi lebih rendah dibanding AMR?</p>
  <h4>Batas Cakupan</h4><p>Pemisahan batas kategori peralatan industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan robot mobile Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan mesin bubut CNC standar ke dalam laporan inventaris jumlah lengan robot pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Anatomi Umum Sistem Robot: Enam Subsistem Inti</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan pandangan menyeluruh atas keenam blok fungsional penyusun robot sebelum masing-masing dibedah di bab berikutnya.</p>
  <details>
  <summary><h3>A. Diagram Blok Subsistem Robot Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali hubungan antara struktur mekanik, aktuator, transmisi, sensor, kontroler, end-effector, dan catu daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali hubungan antara struktur mekanik, aktuator, transmisi, sensor, kontroler, end-effector, dan catu daya.</p>
  <h4>Poin bahasan</h4><p>Setiap robot bekerja sebagai sistem tertutup: kontroler mengirim perintah daya menuju aktuator, aktuator menggerakkan struktur mekanik dan end-effector, sensor membaca posisi maupun lingkungan lalu mengembalikan umpan balik ke kontroler.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur loop tertutup (closed-loop) memungkinkan koreksi kesalahan posisi secara terus-menerus selama gerak (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur energi: Power → Controller/Drive → Actuator → Mechanical Arm → End-Effector (umpan balik via Sensor).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika salah satu link tertahan beban lebih berat dari perkiraan, sensor arus atau encoder mendeteksi keterlambatan gerak sehingga kontroler meningkatkan torsi atau memicu alarm beban lebih. Latihan: sebutkan dua komponen yang termasuk dalam kategori subsistem kontroler.</p>
  <h4>Batas Cakupan</h4><p>Gambaran tingkat blok; detail kinematika matematis ada di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Peta jalan bagi Bab 5 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membahas kinerja robot hanya dari spesifikasi lengan mekanis tanpa memperhatikan daya dan kontroler.</p>
  </details>
  <details>
  <summary><h3>B. Parameter Kinerja Utama Robot (Payload, Reach, Repeatability)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca empat spesifikasi katalog terpenting: beban angkat, jangkauan maksimum, akurasi, dan keterulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca empat spesifikasi katalog terpenting: beban angkat, jangkauan maksimum, akurasi, dan keterulangan.</p>
  <h4>Poin bahasan</h4><p>Payload adalah massa maksimum yang dapat dibawa di ujung flensa termasuk berat end-effector itu sendiri. Reach adalah jarak terjauh dari sumbu pusat dasar ke ujung pergelangan. Repeatability mengukur seberapa rapat robot kembali ke titik yang sama berulang kali.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 9283 mendefinisikan pengujian pose <em>accuracy</em> (kedekatan ke target) dan <em>repeatability</em> (konsistensi pengulangan; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beban kerja aman: Payload_katalog ≥ massa_benda + massa_gripper.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot ber-payload 10 kg yang memakai gripper seberat 2,5 kg hanya boleh mengangkat benda kerja maksimal 7,5 kg. Latihan: mana yang lebih penting untuk mengambil komponen tetap berulang kali — accuracy atau repeatability?</p>
  <h4>Batas Cakupan</h4><p>Pembacaan spesifikasi dasar pemilihan robot.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada pemilihan robot sel pabrik Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kapasitas payload katalog hanya untuk berat benda kerja tanpa menghitung berat gripper.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Ruang Kerja (Workspace / Work Envelope)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami batas volume ruang tiga dimensi yang dapat dijangkau oleh ujung pergelangan tangan robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas volume ruang tiga dimensi yang dapat dijangkau oleh ujung pergelangan tangan robot.</p>
  <h4>Poin bahasan</h4><p>Bentuk ruang kerja bergantung penuh pada jenis sambungan dan panjang lengan: silinder untuk robot SCARA, kotak untuk Kartesian, dan menyerupai bola berongga untuk lengan artikulasi 6-sumbu. Area di luar maupun di dekat tiang dasar merupakan zona mati (dead zone).</p>
  <h4>Definisi &amp; notasi</h4><p>Workspace ditentukan secara geometris oleh jangkauan panjang link serta batas sudut mekanis setiap joint (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan tata letak: tempatkan semua meja kerja di dalam 40%–85% radius maksimum untuk menghindari peregangan ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot berjangkauan 1.400 mm bekerja paling lincah dan kaku ketika titik kerja berada di jarak 600–1.100 mm dari sumbu dasar. Latihan: mengapa objek yang terlalu dekat dengan tiang dasar robot 6-sumbu kadang sulit dicapai?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan kualitatif ruang kerja; perhitungan kinematika maju/balik ada di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam perancangan sel robot Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Merancang meja ambil-taruh tepat di titik jangkauan terjauh 100% katalog.</p>
  </details>
  <details>
  <summary><h3>D. Derajat Kebebasan (Degrees of Freedom / DOF)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan jumlah gerak independen minimum untuk menempatkan dan mengorientasikan benda di ruang 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah gerak independen minimum untuk menempatkan dan mengorientasikan benda di ruang 3D.</p>
  <h4>Poin bahasan</h4><p>Untuk mencapai posisi sembarang (x, y, z) di ruang 3D dibutuhkan 3 DOF translasi. Untuk mengatur orientasi bebas (roll, pitch, yaw) di titik tersebut dibutuhkan 3 DOF rotasi tambahan, sehingga manipulator serbaguna memerlukan minimal 6 DOF.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut ISO 8373:2021, jumlah sumbu independen mencerminkan kebebasan konfigurasi manipulator dalam ruang tugas (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisi (3: x,y,z) + Orientasi (3: roll,pitch,yaw) = 6 DOF penuh; robot lebih dari 6 DOF disebut redundant.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot paletisasi hanya membutuhkan 4 DOF (x, y, z, dan putaran sumbu vertikal yaw) karena kardus selalu diletakkan rata menghadap ke atas. Latihan: mengapa robot dengan 7 DOF (redundant) sangat bermanfaat saat bekerja di ruang penuh rintangan?</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar derajat kebebasan tanpa persamaan matriks DH.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan sendi mekanis Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membeli robot 6-sumbu mahal untuk tugas sederhana memindah karton datar yang cukup memakai 4-sumbu.</p>
  </details>
  <details>
  <summary><h3>E. Peran Rasio Kekuatan terhadap Berat (Payload-to-Weight)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan efisiensi struktur robot industri berat vs cobot ringan dari rasio beban angkat terhadap massa total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi struktur robot industri berat vs cobot ringan dari rasio beban angkat terhadap massa total.</p>
  <h4>Poin bahasan</h4><p>Robot industri konvensional umumnya memiliki massa rangka 10 hingga 30 kali lipat beban angkatnya demi kekakuan tinggi dan kecepatan kilat. Robot kolaboratif modern mengejar desain ringan dengan rasio lebih tinggi agar mudah dipindahkan dan aman saat tumbukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa struktur yang rendah menekan energi kinetik benturan sekaligus membatasi kekakuan getaran ujung lengan (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio P/W = Payload_max / Massa_robot_total.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot industri bermassa 250 kg mengangkat 10 kg (rasio 0,04) agar mampu melaju di atas 2 m/s tanpa bergetar, sedangkan cobot 18 kg mengangkat 5 kg (rasio 0,28) pada kecepatan lebih rendah. Latihan: hitung rasio P/W untuk cobot bermassa 30 kg dengan payload 12 kg.</p>
  <h4>Batas Cakupan</h4><p>Pemahaman dasar kompromi kekakuan dan massa.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk bahasan struktur link Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kecepatan robot ringan dan robot besi cor berat tanpa mempertimbangkan kekakuan struktur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Anatomi Mekanik: Link, Joint, Arm, dan Wrist</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur tulang dan sendi robot yang menentukan bentuk ruang kerja, kekuatan, serta kelincahan gerak.</p>
  <details>
  <summary><h3>A. Rangka Penghubung (Link) dan Pemilihan Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih material link (aluminium cor, baja, serat karbon) sesuai tuntutan kekakuan, massa, dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih material link (aluminium cor, baja, serat karbon) sesuai tuntutan kekakuan, massa, dan biaya.</p>
  <h4>Poin bahasan</h4><p>Link adalah batang kaku yang menghubungkan dua sendi berturutan. Lengan pangkal menanggung momen terbesar sehingga harus sangat kaku, sedangkan lengan ujung dibuat ringan guna menekan inersia motor saat percepatan cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Defleksi lentur ujung lengan berbanding terbalik dengan kekakuan lentur E·I material dan penampang link (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Profil umum: pangkal = besi cor/baja; lengan atas = paduan aluminium cor berongga; lengan khusus cepat = CFRP.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti lengan baja pejal pada robot delta dengan tabung serat karbon memangkas inersia drastis sehingga laju ambil-taruh melampaui 120 produk per menit. Latihan: mengapa bentuk penampang berongga kotak/tabung lebih baik daripada batang pejal untuk link robot?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan kualitatif struktur; perhitungan tegangan FEA ada di buku mekanika struktur.</p>
  <h4>Keterkaitan</h4><p>Melengkapi anatomi dasar Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menambah beban pelindung baja berat di ujung lengan yang menguras torsi motor sendi.</p>
  </details>
  <details>
  <summary><h3>B. Jenis Sendi Utama: Revolute (R) dan Prismatic (P)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan sendi putar (engsel) dari sendi geser (linier) sebagai pembentuk konfigurasi robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sendi putar (engsel) dari sendi geser (linier) sebagai pembentuk konfigurasi robot.</p>
  <h4>Poin bahasan</h4><p>Dua jenis sendi dasar berderajat kebebasan tunggal adalah sendi revolute (R) yang menghasilkan gerak rotasi sudut dan sendi prismatic (P) yang menghasilkan gerak lurus translasi. Kombinasi kedua sendi inilah yang membentuk seluruh famili robot industri.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 8373:2021 mendefinisikan <em>joint</em> sebagai penghubung mekanis dua benda kaku yang membatasi gerak relatifnya (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Notasi rantai: R = rotasi (derajat/rad), P = geser (mm/m). Contoh: Kartesian = PPP, SCARA = RRP, Artikulasi = RRR.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot Kartesian gantry yang memindahkan kotak sepanjang rel X, Y, dan Z memakai tiga sendi prismatic (PPP). Latihan: sebutkan jenis sendi pada bahu, siku, dan pergelangan tangan lengan manusia.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi sendi 1-DOF standar; tidak membahas analisis matriks Jacobian.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar klasifikasi struktur robot Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara sumbu translasi prismatic dengan gerak rotasi revolute saat membaca kode konfigurasi.</p>
  </details>
  <details>
  <summary><h3>C. Pembagian Sumbu Primer (Arm) vs Sumbu Sekunder (Wrist)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami peran tiga sumbu utama pemindah posisi dan tiga sumbu pergelangan pengatur orientasi alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran tiga sumbu utama pemindah posisi dan tiga sumbu pergelangan pengatur orientasi alat.</p>
  <h4>Poin bahasan</h4><p>Sumbu 1, 2, dan 3 membentuk <em>arm</em> (base, shoulder, elbow) yang bertugas membawa pergelangan menuju koordinat titik kerja. Sumbu 4, 5, dan 6 membentuk <em>wrist</em> (roll, pitch, yaw) berukuran ringkas yang memutar arah alat sesuai bentuk benda.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut ISO 8373:2021, <em>robotic arm</em> memuat sumbu primer, sedangkan <em>robotic wrist</em> memuat sumbu sekunder penopang end-effector (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsitektur klasik 6-sumbu: 3 sumbu Arm (posisi besar) + 3 sumbu Wrist (orientasi halus).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengelasan pipa melengkung, tiga sumbu lengan menahan jarak tetap sementara tiga sumbu pergelangan memutar obor las agar selalu tegak lurus permukaan pipa. Latihan: mengapa motor pergelangan biasanya ditempatkan lebih ringan atau dipindah ke arah siku lewat sabuk/poros?</p>
  <h4>Batas Cakupan</h4><p>Pembagian fungsi struktur lengan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan end-effector Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang beban berat jauh dari pusat pergelangan tanpa memeriksa batas torsi inersia sumbu 5 dan 6.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Rantai Terbuka (Serial) vs Rantai Tertutup (Parallel)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan kelenturan jangkauan robot serial terhadap kekakuan dan kecepatan ekstrem robot paralel (Delta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelenturan jangkauan robot serial terhadap kekakuan dan kecepatan ekstrem robot paralel (Delta).</p>
  <h4>Poin bahasan</h4><p>Robot serial menyusun sendi secara berurutan seperti rantai tunggal (base → link 1 → link 2 → ujung) sehingga ruang kerjanya sangat luas namun beban motor pangkal besar. Robot paralel menopang satu platform dengan beberapa lengan sejajar sekaligus sehingga sangat ringan dan cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada manipulator paralel, seluruh motor penggerak dapat diletakkan diam di rangka atas sehingga massa bergerak sangat kecil (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Serial (Artikulasi): jangkauan luas &amp; lentur; Paralel (Delta): kecepatan sangat tinggi &amp; kaku, jangkauan sempit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik cokelat memakai robot delta 3-lengan di atas konveyor cepat untuk mengambil ratusan permen per menit, tugas yang terlalu lambat bagi lengan serial berat. Latihan: sebutkan satu kekurangan utama robot paralel dibanding lengan artikulasi.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan anatomi mekanis tingkat atas.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk aplikasi pengemasan cepat Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih robot paralel untuk tugas mengelas ke dalam rongga bodi mobil yang sempit.</p>
  </details>
  <details>
  <summary><h3>E. Mekanisme Transmisi: Harmonic Drive, Cycloidal, dan Belt</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali peran peredam kecepatan presisi ber-backlash sangat rendah pada sendi robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran peredam kecepatan presisi ber-backlash sangat rendah pada sendi robot.</p>
  <h4>Poin bahasan</h4><p>Motor servo listrik berputar sangat cepat (2.000–4.000 rpm) tetapi bertorsi kecil. Robot memakai gearbox presisi tinggi seperti harmonic drive (untuk beban ringan-menengah) dan cycloidal/RV reducer (untuk sumbu pangkal berat) agar bebas kelonggaran balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Backlash adalah celah putar mati antar gigi saat arah gerak dibalik yang merusak ketelitian pengulangan posisi (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio reduksi tipikal sendi robot berkisar 50:1 hingga 160:1 untuk melipatgandakan torsi motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor servo ber-torsi 2 N·m yang dipasangkan dengan harmonic drive rasio 100:1 (efisiensi 0,8) menghasilkan torsi keluaran sekitar 160 N·m. Latihan: hitung torsi keluaran jika rasio reduksi 80:1 dengan efisiensi 0,85.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan fungsi transmisi mekanis; perancangan profil gigi ada di buku elemen mesin.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan aktuator Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gearbox roda gigi taji industri biasa yang ber-backlash besar pada sendi robot presisi.</p>
  </details>
  <details>
  <summary><h3>F. Singularitas Mekanis Secara Intuitif (Tanpa Matematika)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali posisi batas di mana dua sumbu sendi sejajar sehingga lengan kehilangan sebagian kebebasan gerak arah lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali posisi batas di mana dua sumbu sendi sejajar sehingga lengan kehilangan sebagian kebebasan gerak arah lurus.</p>
  <h4>Poin bahasan</h4><p>Ketika lengan artikulasi terentang lurus penuh atau ketika sumbu 4 dan sumbu 6 pergelangan tepat sejajar, robot berada pada konfigurasi singularitas. Di posisi tersebut, perintah gerak lurus kecil justru memicu putaran sangat cepat pada motor tertentu atau gagal melintas.</p>
  <h4>Definisi &amp; notasi</h4><p>Singularitas terjadi saat mekanisme kehilangan satu atau lebih arah kecepatan ujung efektif secara sesaat (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga tipe klasik 6-sumbu: wrist singularity (sumbu 4 &amp; 6 sejajar), elbow singularity (lengan lurus), shoulder singularity (pusat pergelangan di sumbu dasar).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika obor las diperintahkan melintas tepat di atas tiang pangkal robot, sumbu 1 terpaksa berputar 180 derajat seketika untuk menjaga arah lurus. Latihan: sebutkan satu cara tata letak meja kerja yang membantu menghindari singularitas lengan lurus.</p>
  <h4>Batas Cakupan</h4><p>Pemahaman fisik intuitif; analisis determinan Jacobian dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan workspace Bab 4 dan pengantar kinematika Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan titik kerja utama tepat di perpanjangan lurus maksimum lengan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aktuator Robotika Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas gambaran umum penggerak listrik, hidrolik, dan pneumatik sebagai &#x27;otot&#x27; robot; rincian teknis dibahas di rumpun Sensor dan Aktuator.</p>
  <details>
  <summary><h3>A. Motor Servo Listrik (AC/DC Brushless) sebagai Standar Utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mengapa mayoritas lengan robot dan cobot modern mengandalkan motor servo listrik tanpa sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa mayoritas lengan robot dan cobot modern mengandalkan motor servo listrik tanpa sikat.</p>
  <h4>Poin bahasan</h4><p>Motor servo listrik menawarkan kontrol posisi dan kecepatan sangat presisi, kebersihan tinggi (tanpa kebocoran oli), kebisingan rendah, serta kemudahan integrasi dengan penggerak digital. Umpan balik encoder terpadu menjaga akurasi gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut ISO 8373:2021, aktuator robot adalah mekanisme daya yang mengubah energi listrik, hidrolik, atau pneumatik menjadi gerak (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keunggulan: akurat, bersih, efisien, mudah diintegrasikan dengan pengereman elektrik (holding brake).</p>
  <h4>Contoh &amp; latihan</h4><p>Hampir seluruh lengan artikulasi berbeban 1 kg hingga 200 kg modern memakai motor AC servo sinkron magnet permanen lengkap dengan rem pegas pengunci saat listrik mati. Latihan: sebutkan fungsi rem mekanis (fail-safe brake) yang terpasang di belakang motor sendi bahu robot.</p>
  <h4>Batas Cakupan</h4><p>Hanya tingkat pengantar; rincian desain dan kontrol motor dibahas di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan hidrolik dan pneumatik di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Memakai motor induksi AC biasa tanpa encoder untuk mencoba mengatur sudut sendi robot presisi.</p>
  </details>
  <details>
  <summary><h3>B. Penggerak Hidrolik untuk Beban Ekstrem dan Kekuatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi aplikasi terbatas di mana kepadatan gaya hidrolik masih tak tergantikan oleh motor listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi aplikasi terbatas di mana kepadatan gaya hidrolik masih tak tergantikan oleh motor listrik.</p>
  <h4>Poin bahasan</h4><p>Sistem hidrolik mampu menghasilkan torsi dan gaya sangat besar dalam ukuran kecil berkat tekanan kerja 150–300 bar. Oleh sebab itu, aktuator hidrolik tetap dipakai pada robot berkaki besar luar ruang, lengan bawah laut, dan manipulator beban sangat berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan daya tinggi hidrolik dibayar oleh kebutuhan unit pompa, selang bertekanan, panas oli, dan risiko kebocoran (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocok: beban lebih dari 500 kg / kondisi kejut berat / robot konstruksi; Kurang cocok: ruang bersih makanan &amp; elektronik.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot quadruped berat untuk misi lapangan ekstrem sempat memakai aktuator hidrolik guna menahan lonjakan benturan saat mendarat dari lompatan. Latihan: sebutkan dua kekurangan penggerak hidrolik jika dipasang di pabrik perakitan semikonduktor.</p>
  <h4>Batas Cakupan</h4><p>Pengantar tingkat perbandingan; detail sistem hidrolik ada di kelompok Daya Fluida.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan energi penggerak robot.</p>
  <h4>Kesalahan umum</h4><p>Mengusulkan penggerak hidrolik berminyak untuk robot perakitan makanan steril tanpa alasan kuat.</p>
  </details>
  <details>
  <summary><h3>C. Penggerak Pneumatik untuk End-Effector Cepat dan Ringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali peran dominan udara terkompresi pada gripper buka-tutup dan alat pegang vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran dominan udara terkompresi pada gripper buka-tutup dan alat pegang vakum.</p>
  <h4>Poin bahasan</h4><p>Walaupun jarang dipakai sebagai sendi lengan presisi tinggi akibat sifat udara yang kompresibel, pneumatik sangat populer untuk menggerakkan gripper paralel, pemegang vakum, serta pendorong pelontar produk di ujung lengan robot.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya ringan, bobot kecil, dan kecepatan buka-tutup tinggi menjadikan pneumatik favorit untuk end-effector biner (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peran umum: sendi lengan utama = servo listrik; gripper/vakum ujung lengan = pneumatik.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan robot 6-sumbu listrik mengangkat botol dari konveyor memakai suction cup vakum pneumatik berbiaya murah yang ringan di pergelangan. Latihan: mengapa pneumatik sulit dipakai untuk menghentikan sendi lengan di sembarang sudut tengah secara kaku?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan peran pneumatik pada robot; rangkaian rinci ada di Buku 10–11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kelompok sebelumnya (Hidrolik &amp; Pneumatik) dengan Robotika.</p>
  <h4>Kesalahan umum</h4><p>Melupakan berat selang udara kaku yang ikut ditekuk bolak-balik di sepanjang lengan robot.</p>
  </details>
  <details>
  <summary><h3>D. Penggerak Terpadu (Integrated Actuator Modules) pada Cobot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal modul sendi modern yang menyatukan motor, gearbox, encoder, sensor torsi, dan driver dalam satu silinder ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal modul sendi modern yang menyatukan motor, gearbox, encoder, sensor torsi, dan driver dalam satu silinder ringkas.</p>
  <h4>Poin bahasan</h4><p>Cobot dan robot humanoid generasi baru menyatukan seluruh komponen sendi ke dalam satu modul kompak yang dihubungkan lewat kabel daya dan bus data melingkar di dalam pipa lengan. Hal ini merampingkan bentuk dan memudahkan perbaikan tukar-modul.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain modular memungkinkan penggantian satu sendi rusak tanpa membongkar ulang seluruh rangkaian kabel internal (ISO 8373:2021; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi modul sendi: Motor BLDC + Harmonic/Planetary Gear + Dual Encoder + Sensor Torsi + Board Driver.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sendi siku cobot mengalami kerusakan gigi, teknisi cukup melepas 6 baut, mencabut dua konektor bus, lalu memasang modul sendi cadangan dalam 30 menit. Latihan: sebutkan satu keunggulan kabel internal (<em>hollow shaft</em>) dibanding kabel luar menggantung.</p>
  <h4>Batas Cakupan</h4><p>Gambaran tren desain sendi modular.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan anatomi cobot Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membuka paksa modul sendi tersegel pabrik tanpa alat kalibrasi torsi ulang.</p>
  </details>
  <details>
  <summary><h3>E. Peran Pengereman dan Penahan Beban Saat Daya Hilang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami perbedaan rem penahan statis (holding brake) dan pengereman dinamis saat stop darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan rem penahan statis (holding brake) dan pengereman dinamis saat stop darurat.</p>
  <h4>Poin bahasan</h4><p>Saat catu daya listrik pabrik padam mendadak, lengan robot yang mengangkat beban 15 kg bisa langsung ambruk menimpa benda kerja atau pekerja. Rem pegas elektromagnetik mengunci poros motor secara otomatis begitu arus listrik terputus.</p>
  <h4>Definisi &amp; notasi</h4><p>Holding brake dirancang menahan posisi diam (statis), bukan untuk menyerap berulang energi berhenti kecepatan penuh (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya ON → koil rem membuka poros; Daya OFF/E-Stop → pegas mengunci poros otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat tombol E-stop ditekan, kontroler terlebih dahulu mengerem motor secara elektrik selama beberapa milidetik hingga hampir diam, baru rem mekanis mengunci penuh. Latihan: sebutkan risiko keausan jika rem statis sering dipakai menghentikan robot dari kecepatan puncak.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan fitur keselamatan dasar sendi; detail keselamatan ada di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan subsistem daya pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melepas kawat pelepas rem manual di lengan vertikal tanpa menahan bobot lengan lebih dulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: End-Effector: Tangan dan Alat Kerja Robot</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas ragam ujung kerja robot baik berupa pencengkeram (gripper) maupun alat proses (las, cat, dispensing).</p>
  <details>
  <summary><h3>A. Klasifikasi Utama: Gripper vs Process Tool</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan alat pemegang benda kerja dari alat yang mengubah bentuk atau permukaan benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan alat pemegang benda kerja dari alat yang mengubah bentuk atau permukaan benda.</p>
  <h4>Poin bahasan</h4><p>End-effector (sering disebut EOAT — <em>End of Arm Tooling</em>) dipasang pada flensa ujung pergelangan. Gripper berfungsi mengambil, menahan, dan melepaskan objek. Process tool berfungsi melakukan operasi langsung seperti pengelasan, penyemprotan cat, atau pemotongan.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 8373:2021 mendefinisikan <em>end-effector</em> sebagai perangkat yang dirancang khusus untuk dipasang pada antarmuka mekanis manipulator agar robot dapat menjalankan tugasnya (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua kelompok besar: Gripper (menangani objek) &amp; Process Tool (memproses objek).</p>
  <h4>Contoh &amp; latihan</h4><p>Robot perakitan memakai gripper paralel dua jari untuk memasang baut, sedangkan robot bodi mobil memakai obor las listrik atau pistol cat putar sebagai alat proses. Latihan: sebutkan dua contoh alat proses selain las dan cat.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi fungsional EOAT; tidak membahas desain detail mekanisme jari kompleks.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti anatomi wrist Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sebuah robot sudah siap bekerja langsung dari pabrik tanpa perencanaan EOAT.</p>
  </details>
  <details>
  <summary><h3>B. Gripper Mekanis (Paralel, Angular, dan Tiga Jari)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih jenis rahang mekanis berdasarkan bentuk geometris benda (kotak, silinder, atau tak beraturan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis rahang mekanis berdasarkan bentuk geometris benda (kotak, silinder, atau tak beraturan).</p>
  <h4>Poin bahasan</h4><p>Gripper paralel menggerakkan dua rahang saling mendekat sejajar sehingga ideal untuk balok atau bidang datar. Gripper tiga jari (self-centering) memastikan benda silinder seperti poros logam atau botol selalu terkunci tepat di sumbu tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya jepit gripper mekanis harus melampaui gaya berat ditambah gaya percepatan gerak robot dikali faktor gesek (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya jepit minimal (gesekan): F_jepit ≥ SF · m · (g + a) / (2 · mu).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengangkat benda 2 kg pada percepatan 5 m/s^2 dengan koefisien gesek 0,2 dan faktor keamanan 2, dibutuhkan gaya jepit per jari sekitar 2 x 2 x (9,81 + 5) / 0,4 ≈ 148 N. Latihan: hitung gaya jepit jika benda hanya diangkat pelan (a ≈ 0).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan dan perhitungan dasar gripper mekanis.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan payload robot Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan gaya inersia saat robot berbelok cepat sehingga benda terlepas melayang.</p>
  </details>
  <details>
  <summary><h3>C. Gripper Vakum (Suction Cup) dan Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan cengkeraman non-rahang untuk pelat datar, kaca, kardus, serta lembaran baja feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan cengkeraman non-rahang untuk pelat datar, kaca, kardus, serta lembaran baja feromagnetik.</p>
  <h4>Poin bahasan</h4><p>Suction cup vakum sangat efektif mengangkat permukaan rata kedap udara seperti kaca layar, panel kayu lapis, atau karton. Gripper magnetik (permanen berpenggerak listrik atau elektromagnet) memegang pelat baja meski permukaannya berlubang atau berminyak.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya hisap vakum F = |ΔP| · A_efektif dengan faktor keamanan tambahan terhadap kebocoran tepi benda (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Suction cup: butuh permukaan relatif rata; Magnet: khusus bahan feromagnetik (baja karbon/besi).</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai empat suction cup berdiameter 60 mm pada vakum −60 kPa menghasilkan gaya angkat teoritis sekitar 678 N untuk mengangkat panel kaca lebar secara merata tanpa lentur. Latihan: mengapa suction cup biasa gagal mengangkat keranjang kawat berlubang?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan prinsip gripper non-mekanis.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan bahasan vakum Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Mengangkat pelat kaca tipis hanya di satu titik tengah yang memicu retak lentur.</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka Mekanis ISO 9409-1 dan Automatic Tool Changer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami standar pola baut flensa pergelangan dan mekanisme ganti alat otomatis di tengah siklus kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami standar pola baut flensa pergelangan dan mekanisme ganti alat otomatis di tengah siklus kerja.</p>
  <h4>Poin bahasan</h4><p>Flensa pergelangan robot industri mematuhi standar ISO 9409-1 sehingga dudukan gripper seragam lintas merek. Dengan Automatic Tool Changer (ATC), satu robot dapat meletakkan gripper di rak dan mengunci obor las secara otomatis dalam hitungan detik.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 9409-1 menetapkan dimensi lingkaran baut (pitch circle diameter) serta pin penentu posisi agar presisi alat terjaga (ISO 8373:2021; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>ATC menyatukan kunci mekanis, konektor sinyal listrik, dan jalur udara dalam satu blok sambung.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sel fleksibel memakai satu lengan robot untuk mengambil pelat dengan vacuum gripper, meletakkannya di dudukan, lalu menukar alat ke spindle bor menggunakan ATC. Latihan: sebutkan keuntungan finansial memakai ATC dibanding membeli dua robot terpisah.</p>
  <h4>Batas Cakupan</h4><p>Antarmuka mekanis standar ujung lengan.</p>
  <h4>Keterkaitan</h4><p>Menunjang fleksibilitas sel robot Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang baut EOAT terlalu panjang hingga menembus permukaan dalam housing motor sumbu 6.</p>
  </details>
  <details>
  <summary><h3>E. Soft Gripper dan Gripper Adaptif untuk Benda Rapuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal pencengkeram lentur berbahan silikon/elastomer untuk menangani buah, kue, atau bentuk tidak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal pencengkeram lentur berbahan silikon/elastomer untuk menangani buah, kue, atau bentuk tidak seragam.</p>
  <h4>Poin bahasan</h4><p>Rahang logam kaku berisiko memar pada buah segar atau sulit mencengkeram objek bervariasi ukuran. Soft gripper memakai rongga udara elastomer atau jari fleksibel (underactuated) yang membungkus kontur benda secara lembut.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan mekanis pasif (passive compliance) memungkinkan adaptasi bentuk tanpa membutuhkan puluhan sensor gaya (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasi utama: industri pangan segar, pertanian, e-commerce barang campuran, dan perakitan lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Gripper lunak bertekanan udara rendah mampu memindahkan buah tomat matang ke kotak kemasan tanpa merusak kulitnya. Latihan: sebutkan satu batasan soft gripper dibandingkan gripper paralel logam.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan singkat perkembangan gripper lunak.</p>
  <h4>Keterkaitan</h4><p>Menunjang pembahasan robot layanan/pangan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai soft gripper berbahan silikon lunak pada lingkungan pengelasan panas bertemperatur tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Controller, Teach Pendant, dan Pemrograman Dasar Robot</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan peran kontroler sebagai pusat komputasi gerak dan perangkat ajar (teach pendant) untuk interaksi operator.</p>
  <details>
  <summary><h3>A. Fungsi Kontroler Robot dan Servo Amplifier</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan peran prosesor gerak utama dari penguat daya (servo drive) yang mengirim arus ke setiap motor sendi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran prosesor gerak utama dari penguat daya (servo drive) yang mengirim arus ke setiap motor sendi.</p>
  <h4>Poin bahasan</h4><p>Kontroler robot terdiri atas komputer perencana lintasan (motion planner), sistem pengaman, modul I/O eksternal, serta jajaran servo amplifier yang mengubah perintah digital posisi menjadi arus listrik berpresisi tinggi ke tiap motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontroler menerjemahkan perintah posisi tingkat tinggi menjadi koordinasi halus seluruh sumbu secara serentak (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lapisan dalam kabinet kontroler: CPU Utama → Kartu Keselamatan → Servo Drives → I/O Komunikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat robot diminta bergerak garis lurus di ruang 3D, komputer menghitung ratusan titik sudut sendi per detik sehingga seluruh 6 motor bergerak bersamaan secara mulus. Latihan: sebutkan fungsi utama modul I/O di dalam kabinet kontroler robot.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan arsitektur perangkat keras kontroler; teori kontrol PID dan dinamika ada di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aktuator Bab 6 dengan daya Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kabinet kontroler di area basah atau bersuhu ekstrem tanpa sistem pendingin panel.</p>
  </details>
  <details>
  <summary><h3>B. Teach Pendant dan Mode Operasi (Manual vs Auto)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali tombol keselamatan three-position enabling switch serta pemisahan mode pengajaran dan mode produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tombol keselamatan three-position enabling switch serta pemisahan mode pengajaran dan mode produksi.</p>
  <h4>Poin bahasan</h4><p>Teach pendant adalah layar kendali genggam bertombol darurat yang dipakai teknisi untuk menggerakkan robot secara manual saat merekam titik kerja. Tombol <em>deadman / enabling switch</em> tiga posisi wajib ditahan di posisi tengah agar robot mau bergerak dalam mode manual.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 10218 membatasi kecepatan manual (teach mode) umumnya maksimal 250 mm/s demi keselamatan programmer di dalam sel (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>3 posisi enabling switch: Lepas = STOP; Tengah = IZIN JALAN; Tekan keras panik = STOP.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika programmer tersandung kaget saat mengajar titik di dekat meja las, refleks melepas atau meremas kuat teach pendant seketika menghentikan robot. Latihan: mengapa kecepatan mode teach dibatasi jauh lebih rendah daripada mode otomatis?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan perangkat ajar dasar; aturan keselamatan lengkap ada di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan anatomi sel Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengikat tombol enabling switch dengan tali agar robot tetap bergerak tanpa dipegang programmer.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Koordinat Dasar: Joint, World, dan Tool</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami tiga kerangka acuan gerak saat operator menekan tombol panah di teach pendant.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami tiga kerangka acuan gerak saat operator menekan tombol panah di teach pendant.</p>
  <h4>Poin bahasan</h4><p>Dalam mode Joint, setiap sumbu (J1–J6) berputar sendiri-sendiri. Dalam mode World, ujung alat bergerak lurus sejajar sumbu X, Y, Z ruang pabrik. Dalam mode Tool, pergerakan mengikuti arah moncong gripper atau obor las itu sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi Tool Center Point (TCP) adalah titik kerja tepat di ujung alat yang menjadi pusat putar dan hitung lintasan robot (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi TCP wajib dilakukan ulang setiap kali ujung obor las bengkok atau diganti jenis baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mendekatkan obor las miring ke sudut sambungan pelat, memakai mode Tool memungkinkan operator mendorong lurus mengikuti arah kawat las tanpa menggeser samping. Latihan: sebutkan gejala gerak bila TCP tidak terkalibrasi akurat saat memutar orientasi ujung alat.</p>
  <h4>Batas Cakupan</h4><p>Konsep intuitif sistem koordinat; transformasi matriks homogen dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar menuju kinematika di Buku 27.</p>
  <h4>Kesalahan umum</h4><p>Menyalin titik program dari satu robot ke robot lain tanpa memverifikasi akurasi kalibrasi TCP.</p>
  </details>
  <details>
  <summary><h3>D. Metode Pemrograman: Online Teaching vs Offline Programming</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan pengajaran langsung di mesin nyata terhadap simulasi pemrograman di komputer kantor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pengajaran langsung di mesin nyata terhadap simulasi pemrograman di komputer kantor.</p>
  <h4>Poin bahasan</h4><p>Online teaching (jogging/hand-guiding) cepat untuk tugas sederhana namun mengharuskan lini produksi berhenti sementara waktu. Offline programming (OLP) memakai model 3D sel pabrik di komputer agar program disusun tanpa menghentikan mesin aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>OLP sangat efisien untuk tugas lintasan rumit seperti pengecatan bodi mobil yang memiliki ribuan titik koordinat (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tugas singkat/sederhana → Online teaching; Lintasan kompleks &amp; downtime mahal → Offline programming.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik otomotif memprogram jalur las untuk model mobil baru sepenuhnya di komputer 3D sebelum fisik rangka mobil pertama tiba di lini. Latihan: sebutkan satu tantangan utama saat memindahkan program offline ke robot fisik nyata.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan metode pemrograman dasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan integrasi sel Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan offline programming tanpa verifikasi kering (dry run) berkecepatan rendah di robot nyata.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi Kontroler ke Ekosistem Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui cara kontroler robot bertukar sinyal izin dan status dengan PLC, konveyor, serta sistem SCADA/IIoT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui cara kontroler robot bertukar sinyal izin dan status dengan PLC, konveyor, serta sistem SCADA/IIoT.</p>
  <h4>Poin bahasan</h4><p>Robot pabrik jarang bekerja sendirian. Kontroler terhubung ke PLC lini melalui bus industri (PROFINET, EtherNet/IP, Modbus TCP) guna saling bertukar sinyal seperti &#x27;Benda Siap Ambil&#x27;, &#x27;Mulai Tugas&#x27;, &#x27;Selesai&#x27;, dan &#x27;Alarm Fault&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi protokol standar memungkinkan koordinasi sinkron antara robot, konveyor, dan pelindung pintu keselamatan (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal jabat tangan minimum: <code>Part_Present</code> → <code>Robot_Busy</code> → <code>Cycle_Done</code> / <code>Robot_Fault</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor baru menggerakkan palet berikutnya hanya setelah robot mengirim sinyal <code>Clear_of_Zone = 1</code> guna mencegah tabrakan. Latihan: sebutkan manfaat mengirim status <code>Robot_Fault</code> ke layar utama lini atau gateway IIoT.</p>
  <h4>Batas Cakupan</h4><p>Gambaran tingkat tinggi antarmuka sel; detail protokol ada di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 24 (IIoT/PLC) dengan kelompok Robotika.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan jeda timer buta tanpa sinyal konfirmasi status dari robot dan konveyor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Subsistem Daya (Power Supply) dan Distribusi Energi Robot</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sumber daya listrik/baterai, efisiensi konsumsi energi, serta manajemen panas pada sistem robot.</p>
  <details>
  <summary><h3>A. Daya Listrik AC Jaringan untuk Robot Industri Tetap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali kebutuhan suplai 1 fasa atau 3 fasa serta proteksi kualitas daya bagi kabinet kontroler robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kebutuhan suplai 1 fasa atau 3 fasa serta proteksi kualitas daya bagi kabinet kontroler robot.</p>
  <h4>Poin bahasan</h4><p>Robot stasioner umumnya disuplai listrik AC 3 fasa (380–400 VAC) untuk lengan berkapasitas besar, atau 1 fasa (220–240 VAC) bagi cobot dan robot meja kecil. Kualitas tegangan yang stabil mencegah alarm drive trip.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi regeneratif saat robot mengerem beban berat dapat menaikkan tegangan bus DC sehingga memerlukan resistor rem (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cobot ringan ~ 200–500 W (1 fasa); Robot industri sedang/besar ~ 3–15 kW (3 fasa).</p>
  <h4>Contoh &amp; latihan</h4><p>Menghubungkan 4 robot las berat tanpa menyeimbangkan fasa atau memasang proteksi lonjakan dapat memicu alarm over-voltage ketika semua lengan mengerem serentak. Latihan: sebutkan fungsi utama resistor regeneratif di dalam kabinet kontroler.</p>
  <h4>Batas Cakupan</h4><p>Kebutuhan daya dasar; instalasi listrik gedung berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi anatomi subsistem Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel ekstensi kantor tipis untuk menyuplai kontroler robot industri.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Baterai untuk Robot Mobile dan Humanoid</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami kompromi kapasitas energi (Wh), berat, waktu isi ulang, dan sistem manajemen baterai (BMS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kompromi kapasitas energi (Wh), berat, waktu isi ulang, dan sistem manajemen baterai (BMS).</p>
  <h4>Poin bahasan</h4><p>Robot mobile (AMR/AGV) dan humanoid bergantung penuh pada baterai isi ulang, umumnya litium-ion (LFP atau NMC). Waktu operasi ditentukan oleh total konsumsi daya motor, sensor, dan komputer terhadap kapasitas baterai yang tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu operasi efektif T_op ≈ (Kapasitas_Wh · DoD · eta) / P_rata-rata dengan Depth of Discharge (DoD) umum 0,8 (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>LFP lebih aman dan berumur siklus panjang; NMC berdensitas energi lebih tinggi untuk bobot ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah AMR berbaterai 1.200 Wh (DoD 0,8, efisiensi 0,9) dengan beban rata-rata 180 W sanggup beroperasi kontinu sekitar (1200 x 0,8 x 0,9)/180 = 4,8 jam sebelum mengisi daya. Latihan: hitung waktu operasi bila beban rata-rata naik menjadi 240 W.</p>
  <h4>Batas Cakupan</h4><p>Estimasi daya dasar robot bergerak; kimia sel baterai rinci tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada bahasan robot mobile Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan baterai litium hingga 0% terus-menerus yang memangkas drastis umur siklusnya.</p>
  </details>
  <details>
  <summary><h3>C. Baterai Cadangan Encoder (Zeroing / Mastering Data)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui fungsi baterai kecil terpisah di badan robot yang menyimpan posisi referensi sudut sendi saat listrik mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui fungsi baterai kecil terpisah di badan robot yang menyimpan posisi referensi sudut sendi saat listrik mati.</p>
  <h4>Poin bahasan</h4><p>Banyak robot industri memakai encoder multi-putaran yang membutuhkan daya kecil dari baterai litium di pangkal lengan untuk mengingat hitungan putaran ketika listrik utama dimatikan. Jika baterai habis, posisi nol (mastering) hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Hilangnya data mastering memaksa kalibrasi ulang seluruh sumbu agar program titik robot kembali akurat (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perawatan wajib: ganti baterai encoder setiap 1–2 tahun atau segera saat peringatan <em>Battery Low</em> muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti baterai encoder saat listrik kontroler tetap menyala menjaga nilai sudut absolut tetap tersimpan tanpa kehilangan posisi nol. Latihan: mengapa berbahaya langsung menekan tombol RUN otomatis jika peringatan baterai encoder habis muncul?</p>
  <h4>Batas Cakupan</h4><p>Perawatan praktis penting di pabrik.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan akurasi sistem koordinat Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mematikan listrik kabinet robot terlebih dahulu saat mengganti baterai cadangan encoder.</p>
  </details>
  <details>
  <summary><h3>D. Dress Pack (Pengelolaan Kabel dan Selang di Lengan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami pentingnya jalur kabel fleksibel internal maupun eksternal agar bebas tertarik atau terkelupas saat sumbu berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pentingnya jalur kabel fleksibel internal maupun eksternal agar bebas tertarik atau terkelupas saat sumbu berputar.</p>
  <h4>Poin bahasan</h4><p>Sinyal encoder, daya motor, listrik sensor gripper, serta selang udara vakum harus ikut bergerak melewati enam sendi putar. Paket pelindung kabel (<em>dress pack</em>) menjaga agar kabel tidak kusut, terjepit, atau patah akibat tekukan jutaan siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan kabel lelah tekuk merupakan salah satu sumber gangguan waktu henti paling sering pada sel robot industri (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan instalasi: gunakan kabel robotic-flex, beri kelonggaran gerak rotasi ±180 derajat, dan lindungi dengan pipa bergelombang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel robot las titik memasang dress pack pegas penarik di atas lengan atas agar selang air pendingin dan kabel las tidak menyentuh rangka panas mobil. Latihan: sebutkan gejala khas kabel sensor gripper putus sebagian di dalam dress pack.</p>
  <h4>Batas Cakupan</h4><p>Praktik mekanis pendukung keandalan lengan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi anatomi end-effector Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kabel udara gripper menjuntai bebas di sekitar siku sehingga mudah tersangkut benda kerja.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Energi dan Mode Hemat Daya (Standby)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurangi konsumsi listrik robot saat menunggu barang dengan mengoptimalkan profil kecepatan dan rem parkir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi konsumsi listrik robot saat menunggu barang dengan mengoptimalkan profil kecepatan dan rem parkir.</p>
  <h4>Poin bahasan</h4><p>Mengurangi percepatan puncak sebesar 15% sering hanya menambah waktu siklus sepersekian detik tetapi memangkas konsumsi listrik motor secara nyata. Selain itu, mengaktifkan mode standby ketika konveyor kosong mencegah pemborosan daya penahan gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya puncak mekanis P = T · omega meningkat cepat terhadap kebutuhan percepatan sudut lengan (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi hemat: haluskan kurva percepatan, turunkan massa gripper, aktifkan auto-standby saat idle panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti gripper baja 6 kg menjadi aluminium 2,8 kg memangkas konsumsi energi lengan 20% sekaligus memperpanjang umur gearbox. Latihan: sebutkan dua alasan mengapa gripper seringan mungkin selalu dianjurkan pada robot cepat.</p>
  <h4>Batas Cakupan</h4><p>Kesadaran efisiensi operasi sistem robot.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemantauan energi pada Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan semua pergerakan pemindahan kosong pada kecepatan maksimum 100% tanpa kebutuhan target siklus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penginderaan Robot (Tingkat Pengantar): Proprioseptif vs Eksteroseptif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan peran indera internal dan eksternal bagi otonomi robot; rincian fisika sensor dibahas di rumpun Sensor dan Aktuator.</p>
  <details>
  <summary><h3>A. Sensor Proprioseptif (Memantau Keadaan Tubuh Sendiri)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali peran encoder, sensor arus/torsi, dan IMU dalam mengetahui posisi, kecepatan, dan keseimbangan internal robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran encoder, sensor arus/torsi, dan IMU dalam mengetahui posisi, kecepatan, dan keseimbangan internal robot.</p>
  <h4>Poin bahasan</h4><p>Sensor proprioseptif mengukur kondisi di dalam struktur robot itu sendiri — analog dengan kemampuan manusia merasakan letak lengannya saat mata tertutup. Contoh utamanya adalah encoder sudut sendi, sensor arus motor, dan giroskop/akselerometer (IMU).</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 8373:2021 mengelompokkan fungsi penginderaan internal sebagai penopang kendali gerak dan kestabilan mekanis (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga sensor internal utama: Encoder (sudut/kecepatan), Sensor Torsi/Arus (beban), IMU (orientasi/getaran).</p>
  <h4>Contoh &amp; latihan</h4><p>Encoder 17-bit mampu membagi satu putaran penuh poros motor menjadi 131.072 titik posisi untuk menjamin ketelitian gerak lengan. Latihan: sebutkan alasan mengapa robot berkaki humanoid sangat bergantung pada data IMU.</p>
  <h4>Batas Cakupan</h4><p>Hanya tingkat pengantar; rincian desain elektronik sensor ada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem umpan balik kontroler Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan robot dapat menghindari rintangan tak dikenal hanya bermodalkan encoder internal.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Eksteroseptif (Memantau Lingkungan Luar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal kamera visi, LiDAR, ultrasonik, dan sensor jarak sebagai indera robot membaca benda di sekitarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal kamera visi, LiDAR, ultrasonik, dan sensor jarak sebagai indera robot membaca benda di sekitarnya.</p>
  <h4>Poin bahasan</h4><p>Untuk menyesuaikan diri dengan posisi benda acak atau menghindari pekerja yang melintas, robot memerlukan sensor eksteroseptif. Kamera 2D/3D mengenali bentuk dan posisi komponen, sedangkan LiDAR dan radar memetakan dinding serta rintangan ruangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penginderaan eksternal menaikkan derajat otonomi robot dari pengulang gerak buta menjadi sistem adaptif (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kamera 2D/3D → identifikasi benda/lokasi; LiDAR/Ultrasonik → jarak &amp; penghindaran tabrakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan robot pengambil komponen acak di kotak (bin picking) memakai kamera kedalaman 3D di atas kotak untuk menghitung koordinat ambil sebelum turun. Latihan: sebutkan satu kondisi lingkungan yang dapat mengganggu pembacaan kamera optik biasa.</p>
  <h4>Batas Cakupan</h4><p>Gambaran peran persepsi dasar; algoritma visi komputer mendalam berada di Bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat utama bagi AMR Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang kamera visi presisi tanpa pencahayaan tetap sehingga perubahan bayangan jendela menggagalkan deteksi.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Gaya-Torsi (Force-Torque Sensor) di Pergelangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bagaimana robot &#x27;merasakan&#x27; tekanan sentuhan saat menyisipkan komponen presisi atau memoles permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana robot &#x27;merasakan&#x27; tekanan sentuhan saat menyisipkan komponen presisi atau memoles permukaan.</p>
  <h4>Poin bahasan</h4><p>Bila pin logam dimasukkan ke lubang berjarak celah 0,05 mm hanya memakai posisi encoder, sedikit saja ketidaksejajaran akan membuat pin macet. Sensor gaya-torsi 6-sumbu di pergelangan memungkinkan robot merasakan hambatan samping dan menyesuaikan posisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran gaya dan momen tiga sumbu (F_x, F_y, F_z, M_x, M_y, M_z) mendukung kendali kepatuhan aktif (<em>active compliance</em>; Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasi khas: <em>peg-in-hole assembly</em>, pemolesan permukaan lengkung, dan uji tekan kualitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot pemoles bodi keran menjaga gaya tekan konstan 15 N ke batu gerinda walaupun bentuk coran sedikit berbeda tiap unit. Latihan: mengapa cobot umumnya tidak perlu sensor gaya tambahan di pergelangan untuk sekadar mendeteksi tabrakan ringan?</p>
  <h4>Batas Cakupan</h4><p>Pengantar konsep penginderaan gaya.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan cobot Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas beban kejut maksimum sensor gaya-torsi yang mudah rusak bila menabrak meja keras.</p>
  </details>
  <details>
  <summary><h3>D. Sensor pada End-Effector (Part Presence dan Stroke)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menambahkan konfirmasi sederhana bahwa benda benar-benar sudah tergenggam sebelum lengan mulai berayun cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan konfirmasi sederhana bahwa benda benar-benar sudah tergenggam sebelum lengan mulai berayun cepat.</p>
  <h4>Poin bahasan</h4><p>Sensor magnetik di badan gripper pneumatik atau sensor vakum pada suction cup memberi tahu kontroler apakah jari menutup pada ukuran benda yang benar (bukan menutup kosong karena barang tidak ada).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi genggaman mencegah gerak siklus sia-sia dan meminimalkan risiko menjatuhkan benda kerja (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Status genggaman: Terbuka (sensor 1), Tertutup pegang benda (tengah), Tertutup kosong (sensor 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika kotak kosong terdeteksi oleh sensor vakum tidak aktif, robot langsung memicu ulang langkah ambil atau menyalakan alarm pakan habis. Latihan: sebutkan manfaat menggabungkan sensor stroke gripper dengan kecepatan ayun robot.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan sensor sederhana pada EOAT.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan gripper Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan robot langsung melaju membawa &#x27;angin kosong&#x27; sepanjang 10 langkah berikutnya.</p>
  </details>
  <details>
  <summary><h3>E. Konsep Sensor Fusion Secara Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa penggabungan beberapa sensor berbeda menghasilkan persepsi yang jauh lebih andal daripada satu sensor tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa penggabungan beberapa sensor berbeda menghasilkan persepsi yang jauh lebih andal daripada satu sensor tunggal.</p>
  <h4>Poin bahasan</h4><p>Tidak ada satu sensor yang sempurna di segala cuaca dan permukaan: kamera hebat mengenali warna tetapi buruk di gelap, LiDAR presisi mengukur jarak tetapi lemah pada dinding kaca bening. Menggabungkan keduanya menutupi kelemahan masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor fusion memadukan data dari beragam modalitas sensor guna menurunkan ketidakpastian estimasi posisi dan lingkungan (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh umum AMR: Roda Encoder (halus jangka pendek) + IMU (sudut) + LiDAR (koreksi peta jangka panjang).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika dinding lorong terbuat dari kaca transparan yang tembus oleh sinar laser LiDAR, sensor ultrasonik atau bumper optik segera mengambil alih deteksi jarak pendek. Latihan: sebutkan satu kelemahan bila robot mobile hanya mengandalkan hitungan putaran roda tanpa sensor luar.</p>
  <h4>Batas Cakupan</h4><p>Konsep tingkat tinggi penggabungan data sensor.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan navigasi robot mobile Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu jenis sensor tunggal untuk keselamatan di ruang terbuka publik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengantar Klasifikasi Robot Berdasarkan Geometri dan Tugas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan kriteria sistematis pengelompokan robot modern mulai dari bentuk fisik, jenis mobilitas, hingga domain pemakaian.</p>
  <details>
  <summary><h3>A. Empat Sumbu Klasifikasi Robot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengelompokkan robot berdasarkan mobilitas, struktur kinematik, tingkat otonomi, dan bidang aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan robot berdasarkan mobilitas, struktur kinematik, tingkat otonomi, dan bidang aplikasi.</p>
  <h4>Poin bahasan</h4><p>Sebuah robot tidak cukup dijelaskan dengan satu label tunggal. Klasifikasi teknis memandang apakah ia diam atau bergerak (statis vs mobile), konfigurasi mekanisnya (artikulasi, SCARA, delta), derajat otonomi, serta lingkungan kerjanya (industri, servis, medis).</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan multi-sumbu selaras dengan taksonomi istilah dalam ISO 8373:2021 (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh lengkap: &#x27;Robot industri (aplikasi), statis (mobilitas), artikulasi 6-DOF (struktur), semi-otonom (kendali)&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah cobot yang dipasang di atas kendaraan AMR membentuk sistem <em>mobile manipulator</em> yang menggabungkan sifat kolaboratif, mobilitas otonom, dan jangkauan artikulasi. Latihan: klasifikasikan robot pemotong rumput halaman rumah menurut keempat sumbu tersebut.</p>
  <h4>Batas Cakupan</h4><p>Kerangka klasifikasi konseptual sebelum membedah tiap kelas pada Bab 12 hingga Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menyambung definisi ISO 8373:2021 Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah klasifikasi industri (berdasarkan struktur) dengan kategori pemasaran umum.</p>
  </details>
  <details>
  <summary><h3>B. Robot Statis (Fixed-Base) vs Robot Bergerak (Mobile)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan efisiensi ruang kerja terikat lantai dengan fleksibilitas jelajah robot beroda, berkaki, atau terbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi ruang kerja terikat lantai dengan fleksibilitas jelajah robot beroda, berkaki, atau terbang.</p>
  <h4>Poin bahasan</h4><p>Robot statis dibaut kokoh ke lantai atau rangka mesin sehingga mampu menanggung beban berat dan presisi sangat tinggi di bawah 0,05 mm. Robot mobile mengorbankan sedikit kekakuan demi jangkauan area seluas seluruh gedung pabrik atau luar ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Mobilitas memperluas ruang kerja dari lokal terbatas menjadi lintas fasilitas namun menambah tantangan navigasi dan daya baterai (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Statis: presisi tinggi, daya listrik kontinu; Mobile: jangkauan luas, bertenaga baterai.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah robot las statis melayani satu meja kerja seluas 2 m persegi selama 10 tahun, sedangkan AMR gudang menempuh jarak 8 km setiap shift memindahkan rak barang. Latihan: sebutkan satu keunggulan dan satu tantangan utama menggabungkan lengan statis di atas platform mobile.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan domain mobilitas dasar.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 12 (Industri Statis) dan Bab 13 (Mobile).</p>
  <h4>Kesalahan umum</h4><p>Memasang lengan berpresisi mikron di atas kendaraan tanpa mekanisme pengunci stabilisasi lantai.</p>
  </details>
  <details>
  <summary><h3>C. Robot Tunggal vs Sistem Multi-Robot (Swarm / Fleet)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan koordinasi dua lengan yang bekerja serentak pada satu benda dari kawanan ratusan AMR di gudang besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan koordinasi dua lengan yang bekerja serentak pada satu benda dari kawanan ratusan AMR di gudang besar.</p>
  <h4>Poin bahasan</h4><p>Di lini bodi mobil, beberapa lengan las bekerja berbarengan dengan zona gerak saling beririsan yang dikunci sinkron oleh PLC. Pada gudang e-commerce, perangkat lunak <em>fleet manager</em> mengatur ratusan robot mobile agar bebas macet di persimpangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinasi multi-robot memadukan alokasi tugas, pencegahan tabrakan, dan berbagi peta ruangan secara terpusat atau terdistribusi (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dual-arm/Multi-arm = zona kerja berbagi presisi tinggi; Fleet AMR = manajemen lalu lintas &amp; antrean tugas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem manajemen armada memerintahkan AMR terdekat dengan baterai di atas 40% untuk mengambil pesanan rak di lorong 4. Latihan: sebutkan risiko yang muncul bila dua robot las di satu rangka mobil tidak memiliki interlock zona berbagi.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan sistem majemuk tingkat atas.</p>
  <h4>Keterkaitan</h4><p>Terkait komunikasi pabrik Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan beberapa robot otonom di satu lorong sempit tanpa protokol prioritas persimpangan.</p>
  </details>
  <details>
  <summary><h3>D. Pemetaan Istilah Umum Robot Industri Internasional</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali singkatan dan nama famili populer yang sering muncul di katalog pabrikan robot dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali singkatan dan nama famili populer yang sering muncul di katalog pabrikan robot dunia.</p>
  <h4>Poin bahasan</h4><p>Industri menggunakan istilah baku seperti 6-axis articulated, SCARA (<em>Selective Compliance Articulated Robot Arm</em>), Delta/Parallel, Cartesian/Gantry, Cobot, AGV (<em>Automated Guided Vehicle</em>), dan AMR (<em>Autonomous Mobile Robot</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Keseragaman istilah katalog mempermudah perbandingan spesifikasi antar merek seperti FANUC, KUKA, ABB, Yaskawa, dan Universal Robots (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan: SCARA (rakit cepat datar), Delta (ambil-taruh super cepat), Artikulasi (serbaguna 6-DOF).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat membaca tender &#x27;3 unit robot SCARA 4-sumbu reach 600 mm&#x27;, insinyur langsung memahami bahwa mesin tersebut dirancang untuk perakitan vertikal cepat di bidang datar. Latihan: cocokkan jenis robot untuk memindahkan kotak sepanjang 10 m di atas lini pengepakan.</p>
  <h4>Batas Cakupan</h4><p>Kosa kata praktis insinyur otomasi.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira istilah &#x27;AGV&#x27; dan &#x27;AMR&#x27; berarti teknologi navigasi yang persis sama.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Awal Pemilihan Kelas Robot Berdasarkan Kebutuhan Tugas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun panduan seleksi awal memakai empat pertanyaan kunci: beban, kecepatan, ruang kerja, dan interaksi manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan seleksi awal memakai empat pertanyaan kunci: beban, kecepatan, ruang kerja, dan interaksi manusia.</p>
  <h4>Poin bahasan</h4><p>Pemilihan kelas robot dimulai dari mengidentifikasi apakah benda harus diangkat di satu tempat atau berpindah antar ruang, berapa massa total plus gripper, seberapa cepat waktu siklus, dan apakah operator bekerja dekat dengannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan kelas mekanis yang tepat sejak awal menghemat biaya instalasi dan meminimalkan kerumitan pemrograman (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>4 pertanyaan seleksi: 1. Diam atau pindah? 2. Payload &amp; jangkauan? 3. Kecepatan siklus? 4. Perlu berbagi ruang dengan manusia?</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memasang sekrup mini berkecepatan 1 unit/detik di meja berjarak 40 cm, robot SCARA ringan jauh lebih tepat dan ekonomis dibanding lengan 6-sumbu 50 kg. Latihan: pilih kelas robot awal untuk membantu merakit komponen ringan langsung bersama satu operator di meja sempit.</p>
  <h4>Batas Cakupan</h4><p>Panduan seleksi awal non-matematis.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke contoh aplikasi industri Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih kelas robot hanya karena tampilannya futuristik atau mengikuti merek populer tanpa mencocokkan profil tugas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Klasifikasi Robot Industri: Kartesian, SCARA, Delta, dan Artikulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur, keunggulan, keterbatasan, dan aplikasi khas empat keluarga utama robot industri statis.</p>
  <details>
  <summary><h3>A. Robot Kartesian dan Gantry (Konfigurasi PPP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis robot bersumbu gerak lurus saling tegak lurus untuk aplikasi presisi luas dan beban berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis robot bersumbu gerak lurus saling tegak lurus untuk aplikasi presisi luas dan beban berat.</p>
  <h4>Poin bahasan</h4><p>Robot Kartesian terdiri dari tiga sumbu linier X, Y, Z yang menghasilkan ruang kerja berbentuk kotak balok. Tipe gantry menopang sumbu pada rangka jembatan di atas sehingga sangat kaku untuk bentang lebar hingga belasan meter.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur prismatic PPP membuat hubungan posisi ruang sangat langsung dan kaku di seluruh sudut ruang kerja (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keunggulan: murah, mudah dirakit modular, bentang panjang; Kelemahan: memakan rangka besar dan sulit masuk rongga samping.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gantry 3-sumbu sepanjang 8 m memindahkan lembaran kaca besar dari truk menuju mesin potong tanpa memerlukan ruang lantai ekstra untuk tiang robot. Latihan: sebutkan satu keunggulan tipe gantry dibanding tipe kantilever Kartesian untuk beban berat.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi fisik tingkat pengantar; analisis kinematika ada di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan notasi sendi PPP dari Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai robot Kartesian sederhana untuk tugas mengelas di bawah lekukan bodi mobil.</p>
  </details>
  <details>
  <summary><h3>B. Robot SCARA (Konfigurasi RRP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami desain lengan kaku vertikal dan lentur horizontal yang merajai industri perakitan elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami desain lengan kaku vertikal dan lentur horizontal yang merajai industri perakitan elektronik.</p>
  <h4>Poin bahasan</h4><p>SCARA memiliki dua sendi putar horizontal untuk menempatkan koordinat (X, Y) secara cepat serta satu sumbu vertikal Z (prismatic) untuk naik-turun. Desainnya sangat kaku menahan gaya tekan vertikal dan unggul pada tugas <em>pick-and-place</em> bidang datar.</p>
  <h4>Definisi &amp; notasi</h4><p>SCARA (Selective Compliance Articulated Robot Arm) dikembangkan oleh Hiroshi Makino untuk perakitan komponen presisi (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>DOF standar: 4 sumbu (X, Y, Z, rotasi yaw); jangkauan lazim 300–1.000 mm; repeatability ~0,01–0,02 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Di pabrik perakitan ponsel, deretan robot SCARA memasang pelindung logam dan sekrup mikro ke papan PCB pada laju di bawah 0,5 s per siklus. Latihan: mengapa robot SCARA sulit memiringkan benda kerja sebesar 90 derajat tanpa alat tambahan?</p>
  <h4>Batas Cakupan</h4><p>Profil aplikasi khas SCARA.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pilihan SCARA dibanding 6-sumbu.</p>
  <h4>Kesalahan umum</h4><p>Memilih SCARA untuk mengecat permukaan melengkung tiga dimensi dari berbagai sudut miring.</p>
  </details>
  <details>
  <summary><h3>C. Robot Delta / Paralel Berkecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengevaluasi struktur tiga lengan ringan paralel yang dirancang untuk pemilahan kilat benda ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi struktur tiga lengan ringan paralel yang dirancang untuk pemilahan kilat benda ringan.</p>
  <h4>Poin bahasan</h4><p>Robot delta menggantung terbalik di atas konveyor dan menggerakkan platform ujung lewat tiga pasang lengan serat karbon sejajar. Karena seluruh motor diam di rangka atas, inersia bergerak sangat kecil sehingga mampu mencapai percepatan luar biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Manipulator paralel tipe delta (ditemukan Reymond Clavel) meminimalkan massa bergerak demi waktu siklus sub-detik (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas payload umumnya rendah (0,5–8 kg); kecepatan tinggi (hingga 100–150 pick/min pada lintasan pendek).</p>
  <h4>Contoh &amp; latihan</h4><p>Industri biskuit dan farmasi menempatkan robot delta di atas konveyor berjalan dilengkapi kamera visi untuk menyusun ratusan kemasan per menit ke dalam boks karton. Latihan: sebutkan dua keterbatasan utama robot delta dibanding lengan artikulasi.</p>
  <h4>Batas Cakupan</h4><p>Profil kemampuan dasar robot paralel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan rantai tertutup Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memaksa robot delta mengangkat blok mesin baja seberat 25 kg.</p>
  </details>
  <details>
  <summary><h3>D. Robot Artikulasi 6-Sumbu (Konfigurasi RRRRRR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai fleksibilitas penuh manipulator paling populer di dunia untuk las, cat, penanganan mesin, dan perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai fleksibilitas penuh manipulator paling populer di dunia untuk las, cat, penanganan mesin, dan perakitan.</p>
  <h4>Poin bahasan</h4><p>Lengan artikulasi menyerupai struktur bahu, siku, dan pergelangan tangan manusia dengan enam sendi putar. Konfigurasi ini mampu mencapai hampir semua titik di dalam ruang kerjanya dari berbagai sudut orientasi, termasuk masuk ke celah sempit mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Manipulator artikulasi 6-DOF memiliki ruang kerja terbesar per unit luas lantai dasar yang ditempatinya (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Payload bervariasi ekstrem dari 1 kg hingga lebih dari 1.000 kg; jangkauan 0,5 m hingga 3,9 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam jalur produksi mobil, satu deretan robot artikulasi bertugas mengelas titik, menyemprot primer cat, memasang kaca depan, dan memindahkan rangka antar stasiun. Latihan: sebutkan satu alasan mengapa lantai dasar yang kecil menguntungkan pabrik padat.</p>
  <h4>Batas Cakupan</h4><p>Gambaran umum robot paling serbaguna di industri.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke robot silindris/polar di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Memakai 6-sumbu hanya karena serbaguna padahal tugas datar sederhana cukup memakai SCARA yang lebih cepat dan hemat.</p>
  </details>
  <details>
  <summary><h3>E. Robot Silindris, Polar, dan Paletisasi 4-Sumbu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali konfigurasi klasik serta robot khusus penumpukan kardus (palletizing) yang tahan beban berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali konfigurasi klasik serta robot khusus penumpukan kardus (palletizing) yang tahan beban berat.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi silindris (RPP) dan polar/sferis (RRP awal seperti Unimate) kini mulai jarang digunakan kecuali aplikasi khusus. Sebaliknya, robot palletizing 4-sumbu dengan tautan paralel tetap populer karena mampu mengangkat kardus 50–300 kg secara cepat dan awet.</p>
  <h4>Definisi &amp; notasi</h4><p>Robot palletizing menjaga orientasi flensa tetap sejajar lantai secara mekanis sehingga hanya butuh 4 motor terkendali (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasi utama palletizing: penumpukan karung semen, kardus minuman, dan galon ke atas palet kayu.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot paletisasi 4-sumbu di akhir lini pabrik susu sanggup menyusun 15 kardus berbobot 18 kg setiap menit sepanjang tiga shift tanpa lelah. Latihan: mengapa robot palletizing sering tidak membutuhkan sumbu pitch dan roll?</p>
  <h4>Batas Cakupan</h4><p>Melengkapi seluruh famili robot statis industri.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan robot industri tetap sebelum masuk robot mobile.</p>
  <h4>Kesalahan umum</h4><p>Memasang lengan 6-sumbu ringan untuk menumpuk ribuan karung berat yang lebih awet ditangani palletizer 4-sumbu.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Ringkas Empat Keluarga Robot Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyajikan sintesis kriteria kecepatan, kekakuan, jangkauan, dan biaya untuk memilih antara Kartesian, SCARA, Delta, dan Artikulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan sintesis kriteria kecepatan, kekakuan, jangkauan, dan biaya untuk memilih antara Kartesian, SCARA, Delta, dan Artikulasi.</p>
  <h4>Poin bahasan</h4><p>Setiap famili robot memiliki keunggulan spesifik yang sulit saling menggantikan. Membandingkan mereka secara berdampingan pada sumbu ruang kerja, jumlah sumbu, kecepatan siklus, dan beban maksimum mempercepat penyaringan awal sebelum studi rinci.</p>
  <h4>Definisi &amp; notasi</h4><p>Seleksi keluarga manipulator meminimalkan jumlah sumbu yang tidak terpakai guna menekan biaya dan perawatan (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan cepat: Bidang kotak luas → Kartesian; Rakit datar cepat → SCARA; Sortir ringan kilat → Delta; 3D serbaguna → Artikulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu pabrik obat memakai Kartesian untuk memindah baki, Delta untuk menyusun blister ke kotak, SCARA untuk menutup botol, dan 4-sumbu untuk paletisasi akhir. Latihan: sebutkan mengapa kombinasi beberapa famili robot dalam satu lini sering lebih hemat dibanding satu merek seragam 6-sumbu.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan seleksi robot industri statis.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan Bab 12 sebelum masuk robot mobile Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membeli satu famili robot tunggal untuk seluruh tugas tanpa menimbang waktu siklus dan biaya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Klasifikasi Robot Mobile: AGV, AMR, Berkaki, dan Drone</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas robot yang mampu berpindah tempat secara terpandu maupun otonom di lantai pabrik, udara, dan medan tidak rata.</p>
  <details>
  <summary><h3>A. AGV (Automated Guided Vehicle) vs AMR (Autonomous Mobile Robot)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan kendaraan pemandu jalur tetap (pita magnet/rel) dari kendaraan bernavigasi peta otonom dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kendaraan pemandu jalur tetap (pita magnet/rel) dari kendaraan bernavigasi peta otonom dinamis.</p>
  <h4>Poin bahasan</h4><p>AGV mengikuti jalur fisik tetap seperti pita magnetik di lantai, kawat tanam, atau reflektor tetap; jika ada kotak menghalangi, AGV hanya berhenti menunggu. AMR memakai LiDAR dan kamera untuk memetakan ruangan (SLAM) serta memutar rute menghindari rintangan secara otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan kunci terletak pada kemandirian navigasi dinamis dan kemudahan perubahan rute tanpa modifikasi lantai (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>AGV: jalur kaku, biaya ubah rute tinggi. AMR: navigasi bebas rintangan, ubah rute lewat perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat tata letak rak gudang digeser 3 meter, AMR cukup memindai peta baru dalam 20 menit sementara AGV menuntut pembongkaran dan penempelan ulang pita magnetik. Latihan: sebutkan satu kondisi di mana AGV sederhana tetap masih menguntungkan.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tingkat konsep; algoritma SLAM dan path planning dibahas di buku Robotika lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan sensor eksteroseptif Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyebut AGV pengikut garis hitam kaku sebagai AMR hanya karena memakai baterai litium.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Penggerak Beroda: Differential Drive, Omnidirectional, Ackermann</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali tiga pola roda yang menentukan kemampuan belok dan kelincahan di lorong gudang sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tiga pola roda yang menentukan kemampuan belok dan kelincahan di lorong gudang sempit.</p>
  <h4>Poin bahasan</h4><p>Differential drive memakai dua roda berpenggerak terpisah sehingga mampu berputar di tempat dengan konstruksi sederhana. Roda omnidirectional (mecanum/swerve) mampu bergerak menyamping tanpa memutar badan. Ackermann meniru mekanisme kemudi mobil untuk kecepatan luar ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jenis penggerak menentukan kendala non-holonomik (tidak bisa langsung meluncur menyamping) vs holonomik (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Differential: paling murah &amp; populer untuk AMR gudang; Mecanum: lorong sangat sempit; Ackermann: truk otonom luar ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>AMR pengangkat palet di pabrik perakitan memakai differential drive agar dapat berputar tepat di titik tengah saat masuk ke bawah meja rak. Latihan: sebutkan satu kelemahan roda mecanum pada lantai pabrik yang kotor berpasir.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan konfigurasi mekanis roda dasar.</p>
  <h4>Keterkaitan</h4><p>Relevan bagi pemilihan baterai Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai roda mecanum kecil pada jalan aspal luar ruang berbatu.</p>
  </details>
  <details>
  <summary><h3>C. Robot Berkaki (Quadruped dan Biped) untuk Medan Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan keunggulan robot berkaki menaiki tangga dan melewati puing dibandingkan kendaraan beroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan robot berkaki menaiki tangga dan melewati puing dibandingkan kendaraan beroda.</p>
  <h4>Poin bahasan</h4><p>Roda membutuhkan permukaan relatif rata. Robot berkaki empat (quadruped) seperti robot inspeksi tambang dan kilang mampu melangkahi pipa, menaiki tangga kisi besi, dan menjaga keseimbangan pada tanah berlumpur dengan kontak tanah diskrit.</p>
  <h4>Definisi &amp; notasi</h4><p>Robot berkaki membutuhkan koordinasi dinamika keseimbangan tinggi dan konsumsi daya per jarak lebih besar daripada roda (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keunggulan: navigasi tangga &amp; medan kasar; Kelemahan: efisiensi energi lebih rendah &amp; biaya mekanis tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah robot quadruped otonom membawa kamera termal menyusuri dek anjungan lepas pantai bertangga curam guna memeriksa panas katup gas secara harian. Latihan: mengapa gudang berlantai epoksi rata tetap lebih hemat memakai AMR beroda daripada robot berkaki?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan robot berkaki fungsional.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke robot humanoid Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan robot berkaki mahal untuk mengantar paket di lorong lantai keramik rata.</p>
  </details>
  <details>
  <summary><h3>D. Robot Udara (UAV / Drone) untuk Inspeksi dan Pemetaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami peran wahana udara nirawak (multirotor dan fixed-wing) dalam pemantauan infrastruktur luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran wahana udara nirawak (multirotor dan fixed-wing) dalam pemantauan infrastruktur luas.</p>
  <h4>Poin bahasan</h4><p>Drone multirotor mampu melayang diam (hover) untuk mengambil foto detail retakan jembatan, panel surya, atau menara transmisi listrik tanpa memanjat. Tipe sayap tetap (fixed-wing) menjangkau pemetaan lahan pertanian ratusan hektare dengan baterai lebih awet.</p>
  <h4>Definisi &amp; notasi</h4><p>UAV (Unmanned Aerial Vehicle) memanfaatkan gaya angkat aerodinamis sehingga sensitif terhadap angin, berat payload, dan regulasi ruang udara (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Multirotor: inspeksi dekat &amp; hover; Fixed-wing: survei pemetaan jarak jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Inspeksi cerobong asap pabrik memakai drone berkandang pelindung (cage drone) memangkas kebutuhan pemasangan perancah mahal dan risiko jatuh pekerja. Latihan: sebutkan dua keterbatasan utama drone untuk misi inspeksi di dalam gedung sempit.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan umum domain robotika udara.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum klasifikasi robot mobile.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan drone berkapasitas angkat kecil tanpa memperhitungkan berat tambahan kamera termal.</p>
  </details>
  <details>
  <summary><h3>E. Robot Bawah Air (ROV dan AUV) Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali robot pengawas kabel bawah laut, pipa minyak, dan lambung kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali robot pengawas kabel bawah laut, pipa minyak, dan lambung kapal.</p>
  <h4>Poin bahasan</h4><p>ROV (Remotely Operated Vehicle) terhubung ke kapal permukaan lewat kabel tether untuk daya tak terbatas dan video langsung (teleoperasi). AUV (Autonomous Underwater Vehicle) berenang mandiri memakai baterai untuk survei pemetaan dasar laut luas.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkungan bawah air memblokir sinyal radio Wi-Fi/GPS sehingga navigasi bergantung pada sonar akustik dan IMU (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>ROV = ber-tether &amp; dikendalikan operator; AUV = tanpa kabel &amp; otonom.</p>
  <h4>Contoh &amp; latihan</h4><p>Perusahaan energi memeriksa korosi pipa gas di kedalaman 200 m memakai ROV lengkap dengan lengan pembersih dan kamera tahan tekanan air. Latihan: mengapa sinyal GPS tidak bisa dipakai untuk memandu AUV di bawah permukaan laut?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan singkat robot akuatik.</p>
  <h4>Keterkaitan</h4><p>Menutup ragam domain mobilitas Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira drone radio biasa bisa langsung digunakan untuk komunikasi di dalam air.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Robot Humanoid: Bentuk Manusia, Peluang, dan Batas Teknis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas alasan perancangan robot menyerupai tubuh manusia, komponen tantangan utamanya, serta realitas penerapannya.</p>
  <details>
  <summary><h3>A. Mengapa Merancang Robot Berbentuk Humanoid?</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami argumen kesesuaian dengan infrastruktur buatan manusia (tangga, pintu, meja, gagang alat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami argumen kesesuaian dengan infrastruktur buatan manusia (tangga, pintu, meja, gagang alat).</p>
  <h4>Poin bahasan</h4><p>Seluruh gedung, tangga, rak, dan peralatan tangan manusia dirancang mengikuti ukuran tubuh manusia. Humanoid bertujuan bekerja di lingkungan tersebut tanpa perlu merombak total tata letak pabrik atau rumah sakit yang sudah ada.</p>
  <h4>Definisi &amp; notasi</h4><p>Antropomorfisme bertujuan memanfaatkan langsung lingkungan fisik serta perkakas yang sudah dioptimalkan bagi anatomi manusia (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelebihan potensial: kompatibel dengan pintu/tangga/alat manusia; fleksibilitas multi-tugas tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih memasang lift khusus baru di gedung lama, robot humanoid dirancang menaiki tangga yang sama untuk membawa kotak kecil antar lantai. Latihan: sebutkan satu tugas rumah tangga atau logistik yang lebih cocok dikerjakan humanoid dibanding AMR datar.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan konseptual; dinamika berjalan bipedal lanjutan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti evolusi sastra Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bentuk humanoid selalu lebih cepat dan murah daripada robot industri khusus di pabrik terstruktur.</p>
  </details>
  <details>
  <summary><h3>B. Tantangan Keseimbangan Dinamis Bipedal (Zero Moment Point)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali kerumitan menjaga robot bertumpu dua kaki agar tidak jatuh saat berjalan atau mendorong benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kerumitan menjaga robot bertumpu dua kaki agar tidak jatuh saat berjalan atau mendorong benda.</p>
  <h4>Poin bahasan</h4><p>Berdiri dan berjalan di atas dua kaki secara alami tidak stabil secara statis. Kontroler humanoid harus terus menghitung posisi pusat massa dan titik tumpu (ZMP) ratusan kali per detik agar tubuh seimbang saat melangkah atau tersenggol.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep Zero Moment Point (ZMP) membantu menjaga proyeksi gaya inersia dan gravitasi tetap berada di dalam poligon tumpuan telapak kaki (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Poligon tumpuan dua kaki jauh lebih sempit daripada empat roda sehingga menuntut kontrol keseimbangan aktif terus-menerus.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat robot humanoid mengangkat kotak 10 kg di depan dada, tubuh bagian atasnya harus sedikit condong ke belakang untuk menjaga keseimbangan pusat massa. Latihan: mengapa beberapa humanoid gudang modern memilih memasang roda di bagian kaki bawahnya?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan intuitif keseimbangan; tidak menurunkan persamaan dinamika penuh.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan stabilitas roda Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira tantangan terbesar humanoid hanya pada tampilan wajah estetis, bukan keseimbangan dan torsi kaki.</p>
  </details>
  <details>
  <summary><h3>C. Kerumitan Tangan Humanoid (Dexterous Hand)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa meniru 20+ derajat kebebasan tangan manusia dengan kekuatan tinggi masih menjadi tantangan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa meniru 20+ derajat kebebasan tangan manusia dengan kekuatan tinggi masih menjadi tantangan besar.</p>
  <h4>Poin bahasan</h4><p>Tangan manusia sangat lincah sekaligus peka terhadap sentuhan lembut maupun genggaman kuat. Menempatkan belasan motor mini, kabel tendon, dan sensor sentuh dalam ukuran telapak tangan manusia tetap mahal, panas, dan rentan rusak dibanding gripper paralel.</p>
  <h4>Definisi &amp; notasi</h4><p>Aktuasi tangan multi-jari sering memakai mekanisme underactuated atau tendon demi menghemat bobot dan ruang di telapak (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gripper paralel: 1 DOF, kuat, murah, awet. Tangan dexterous: 10–20+ DOF, luwes, kompleks, mahal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagian besar humanoid industri tahap awal masih memakai gripper 2 atau 3 jari yang tangguh untuk mengangkat karton daripada tangan 5 jari berbiaya sangat tinggi. Latihan: sebutkan dua kelemahan memakai puluhan motor kecil di dalam jari robot.</p>
  <h4>Batas Cakupan</h4><p>Gambaran tantangan desain tangan robotik.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan EOAT industri Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan kerumitan mekanis saat merancang manipulasi benda kecil lunak.</p>
  </details>
  <details>
  <summary><h3>D. Batas Energi Baterai dan Kepadatan Torsi Humanoid</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis mengapa daya tahan baterai humanoid saat ini umumnya hanya beberapa jam kerja aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa daya tahan baterai humanoid saat ini umumnya hanya beberapa jam kerja aktif.</p>
  <h4>Poin bahasan</h4><p>Humanoid membutuhkan puluhan aktuator torsi tinggi yang aktif serentak hanya untuk berdiri tegak melawan gravitasi, berjalan, dan mengolah data persepsi AI. Akibatnya, baterai yang ringan hanya mampu bertahan 2–5 jam sebelum perlu diisi atau ditukar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompromi massa baterai vs beban sendi kaki menciptakan batas ketat pada durasi kerja otonom bipedal (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin berat baterai → semakin besar torsi kaki → semakin boros energi gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beroperasi tiga shift penuh, sistem humanoid gudang umumnya merencanakan skema tukar baterai cepat (<em>hot-swappable</em>) atau dok pengisian otomatis berkala. Latihan: sebutkan dua cara mengurangi pemborosan daya saat humanoid sedang diam menunggu perintah.</p>
  <h4>Batas Cakupan</h4><p>Analisis batasan fisik daya dasar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus waktu operasi baterai Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bobot baterai dalam perhitungan efisiensi mobilitas robot berkaki.</p>
  </details>
  <details>
  <summary><h3>E. Realitas Penerapan Humanoid vs Robot Spesialis di Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai secara objektif kapan humanoid layak dipertimbangkan dibanding lengan industri atau AMR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara objektif kapan humanoid layak dipertimbangkan dibanding lengan industri atau AMR.</p>
  <h4>Poin bahasan</h4><p>Untuk tugas tetap berulang berkecepatan tinggi (seperti mengelas 1.000 bodi mobil per hari), lengan 6-sumbu spesialis selalu jauh lebih cepat, lebih presisi, dan jauh lebih murah daripada humanoid. Humanoid menyasar celah tugas campuran di ruang kerja manusia yang tidak seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan ekonomi humanoid ditentukan oleh biaya per jam kerja dibandingkan kombinasi AMR + lengan khusus (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tugas tetap cepat → Robot Industri Spesialis; Angkut lantai rata → AMR; Ruang manusia tak terstruktur → Potensi Humanoid.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik otomotif menempatkan lengan artikulasi untuk las berat dan menguji coba humanoid hanya pada tugas sortir komponen acak di rak manual. Latihan: sebutkan dua kriteria yang harus terpenuhi agar humanoid layak secara ekonomis di pabrik.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi realistis aplikasi robot humanoid.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan klasifikasi humanoid.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh robot industri cepat di lini perakitan dengan humanoid hanya karena mengikuti tren media.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Robot Kolaboratif (Cobot): Bekerja Aman Bersama Manusia</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas ciri anatomi, mode interaksi, dan batasan praktis robot kolaboratif; rincian standar keselamatan lengkap dibahas di Buku 34.</p>
  <details>
  <summary><h3>A. Ciri Fisik Cobot Dibanding Robot Industri Konvensional</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi desain permukaan bulat, bebas titik jepit, bobot ringan, dan sensor torsi sendi pada cobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi desain permukaan bulat, bebas titik jepit, bobot ringan, dan sensor torsi sendi pada cobot.</p>
  <h4>Poin bahasan</h4><p>Cobot dirancang khusus agar kontak fisik tak sengaja dengan operator tidak menyebabkan cedera serius. Rangkanya membulat halus untuk memperluas bidang tekan saat tumbukan, sambungannya menutup celah jepit (<em>pinch point</em>), dan beratnya mudah dipindah satu atau dua orang.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar kosakata ISO 8373:2021 dan kerangka kerja kolaboratif membedakan robot industri tradisional berpagar dari sistem kerja kolaboratif (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ciri khas: bobot 12–40 kg, sudut membulat, kabel dalam pipa, pembatas gaya &amp; daya (PFL).</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi mampu memindahkan sebuah cobot payload 5 kg seberat 18 kg dari stasiun pemeriksaan ke stasiun pengepakan hanya dalam satu sore tanpa menyewa forklift. Latihan: mengapa bentuk bodi bulat meminimalkan tekanan (Pa) saat lengan cobot tidak sengaja menyenggol bahu pekerja?</p>
  <h4>Batas Cakupan</h4><p>Ciri anatomi dasar; aturan keselamatan lengkap ada di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan sejarah lahirnya cobot Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira cobot memiliki kekuatan dan kecepatan setara robot industri besi cor seberat 500 kg.</p>
  </details>
  <details>
  <summary><h3>B. Empat Mode Kolaborasi Manusia–Robot (Tingkat Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal konsep Safety-Rated Monitored Stop, Hand-Guiding, Speed and Separation Monitoring, dan Power and Force Limiting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal konsep Safety-Rated Monitored Stop, Hand-Guiding, Speed and Separation Monitoring, dan Power and Force Limiting.</p>
  <h4>Poin bahasan</h4><p>Kolaborasi manusia dan robot tidak selalu berarti keduanya bersentuhan terus. Ada empat skema umum: berhenti terpantau saat manusia masuk, penuntunan tangan langsung, pelambatan berdasarkan jarak sensor, dan pembatasan daya/gaya saat menyentuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat metode operasi kolaboratif merupakan terminologi baku industri (rincian standar keselamatan dan ISO/TS 15066 dibahas di Buku 34; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keempat mode: SMS (stop) | HG (tuntun tangan) | SSM (pantau jarak) | PFL (batas gaya).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada stasiun muat mesin CNC, cobot bekerja cepat saat operator jauh, lalu melambat otomatis saat operator mendekat 1 m ke meja kerja (prinsip SSM). Latihan: sebutkan manfaat mode Hand-Guiding saat operator ingin mengajarkan posisi baru di bengkel.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan definisi empat mode; kalkulasi batas nyeri/biomekanik ada di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan dengan Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan seluruh aplikasi kolaboratif hanya dengan mode pembatasan gaya sentuh (PFL).</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan, Presisi, dan Payload Khas Cobot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami titik kompromi kinerja antara keamanan interaksi fisik dan produktivitas waktu siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami titik kompromi kinerja antara keamanan interaksi fisik dan produktivitas waktu siklus.</p>
  <h4>Poin bahasan</h4><p>Demi menjaga energi benturan tetap rendah saat bekerja tanpa pagar, kecepatan linier ujung cobot umumnya dibatasi di bawah 250–1.000 mm/s di dekat manusia. Payload komersial lazim berkisar 3 kg hingga 30 kg dengan keterulangan sekitar 0,03–0,05 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas energi kinetik aman membatasi secara fisis kombinasi massa gerak dan kecepatan puncak cobot (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Payload umum: 3–30 kg; Repeatability: 0,02–0,1 mm; Kecepatan dekat manusia lebih lambat dari robot berpagar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tugas pengemasan ringan 6 siklus/menit di samping operator, cobot sangat ideal; namun untuk 40 siklus/menit dengan beban 15 kg, robot industri berpagar tetap wajib dipakai. Latihan: sebutkan dua keuntungan non-kecepatan cobot bagi UMKM manufaktur.</p>
  <h4>Batas Cakupan</h4><p>Karakteristik kinerja umum cobot.</p>
  <h4>Keterkaitan</h4><p>Membantu seleksi aplikasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membeli cobot untuk menggantikan robot industri kecepatan penuh lalu kecewa karena waktu siklus melambat.</p>
  </details>
  <details>
  <summary><h3>D. Miskonsepsi &#x27;Cobot Selalu Aman Tanpa Penilaian Risiko&#x27;</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mengapa keselamatan ditentukan oleh aplikasi utuh (cobot + gripper + benda kerja + lingkungan), bukan lengan semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa keselamatan ditentukan oleh aplikasi utuh (cobot + gripper + benda kerja + lingkungan), bukan lengan semata.</p>
  <h4>Poin bahasan</h4><p>Sebuah cobot bersertifikasi aman sekalipun akan berubah menjadi sangat berbahaya apabila ujung lengannya dipasangi pisau tajam, obor las panas, atau membawa balok baja berujung lancip. Setiap instalasi wajib melalui penilaian risiko aplikasi lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep <em>collaborative application</em> menegaskan bahwa status aman melekat pada seluruh sistem kerja, bukan unit lengan saja (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus kesadaran: Aplikasi Aman = Lengan Cobot + EOAT Bulat/Aman + Benda Kerja + Lingkungan + Analisis Risiko (Buku 34).</p>
  <h4>Contoh &amp; latihan</h4><p>Cobot yang menjalankan tugas penyekrupan harus memakai pelindung ujung obeng dan membatasi kecepatan turun guna mencegah cedera tusukan pada jari pekerja. Latihan: sebutkan satu contoh benda kerja yang membuat aplikasi cobot tetap wajib diberi pagar atau tirai cahaya.</p>
  <h4>Batas Cakupan</h4><p>Peringatan konseptual keselamatan; metodologi ISO 10218/TS 15066 dibahas di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan Batas Cakupan Buku 25.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasang cobot di samping pekerja tanpa melakukan kajian bahaya ujung alat.</p>
  </details>
  <details>
  <summary><h3>E. Fleksibilitas Pemasangan dan Pemrograman Cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali kemudahan integrasi cobot pada produksi batch kecil (high-mix, low-volume).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kemudahan integrasi cobot pada produksi batch kecil (high-mix, low-volume).</p>
  <h4>Poin bahasan</h4><p>Cobot dilengkapi antarmuka grafis intuitif berbasis ikon di teach pendant yang memungkinkan operator tanpa latar belakang pemrogram membuat urutan tugas sederhana dalam hitungan jam. Ini cocok bagi bengkel yang sering berganti jenis produk tiap minggu.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan waktu setup dan kurva belajar menjadikan cobot solusi masuk akal bagi industri menengah-kecil (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocok: High-Mix Low-Volume (sering ganti tugas); Robot Tradisional: Low-Mix High-Volume (satu tugas bertahun-tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik komponen lokal memakai satu cobot yang pada pagi hari memuat mesin bubut dan pada sore hari berpindah membantu inspeksi visual kotak kemasan. Latihan: sebutkan satu keuntungan memakai cobot berdaya 220 VAC satu fasa dibanding 3 fasa.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi fleksibilitas operasional.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke robot servis Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan antarmuka mudah berarti cobot bisa diintegrasikan ke mesin lain tanpa pemahaman sinyal I/O dasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Robot Servis, Medis, dan Wearable</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas robot di luar lantai pabrik sesuai klasifikasi ISO 8373:2021, meliputi layanan profesional, personal, kesehatan, dan eksoskeleton.</p>
  <details>
  <summary><h3>A. Robot Servis Profesional (Logistik, Kebersihan, Pertanian)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal robot komersial yang bekerja di gudang, mal, bandara, perkebunan, dan gedung perkantoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal robot komersial yang bekerja di gudang, mal, bandara, perkebunan, dan gedung perkantoran.</p>
  <h4>Poin bahasan</h4><p>ISO 8373:2021 mendefinisikan robot servis sebagai robot yang menjalankan tugas berguna bagi manusia atau peralatan di luar aplikasi otomasi industri. Kategori profesional dioperasikan oleh staf terlatih untuk pembersihan gedung, penyemprotan pertanian, hingga pengantaran logistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasar robot servis profesional tumbuh pesat didorong kekurangan tenaga kerja dan penurunan harga sensor LiDAR/visi (ISO 8373:2021; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh domain: Logistik gudang, Pembersih lantai bandara, Inspeksi surya, Panen/sprayer pertanian.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot pembersih lantai otonom di bandara internasional menyapu dan mengepel ribuan meter persegi area terbuka pada malam hari lalu kembali mengisi air dan baterai sendiri. Latihan: sebutkan satu tantangan lingkungan unik yang dihadapi robot layanan di ruang publik dibanding di dalam pabrik.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi domain servis profesional.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti tiga domain ISO 8373:2021 Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan desain robot pabrik berpagar langsung ke lorong ramai pengunjung umum.</p>
  </details>
  <details>
  <summary><h3>B. Robot Servis Personal dan Domestik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami karakteristik robot konsumen seperti penyedot debu rumah, pemotong rumput, dan robot edukasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami karakteristik robot konsumen seperti penyedot debu rumah, pemotong rumput, dan robot edukasi.</p>
  <h4>Poin bahasan</h4><p>Robot servis personal digunakan langsung oleh masyarakat awam tanpa pelatihan teknis khusus. Oleh karena itu prioritas desainnya meliputi harga terjangkau, antarmuka sangat sederhana, pengamanan benturan lunak, dan perawatan minimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ISO 8373:2021 memisahkan <em>personal service robot</em> dari <em>professional service robot</em> berdasarkan keahlian penggunanya (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas desain: aman untuk anak/hewan peliharaan, suara senyap, biaya rendah, perawatan otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot vakum rumah tangga memetakan ruangan lewat sensor sederhana, kembali ke dok saat baterai tinggal 20%, dan mengosongkan kotak debunya secara mandiri. Latihan: mengapa tingkat kebisingan menjadi faktor jauh lebih penting pada robot rumah tangga dibanding robot pabrik?</p>
  <h4>Batas Cakupan</h4><p>Gambaran umum robot konsumen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum klasifikasi servis.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor keamanan hewan peliharaan dan jari anak saat merancang roda atau bilah robot domestik.</p>
  </details>
  <details>
  <summary><h3>C. Robot Medis: Bedah, Rehabilitasi, dan Logistik Rumah Sakit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali peran presisi tinggi robot teleoperasi bedah dan alat bantu pemulihan gerak pasien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran presisi tinggi robot teleoperasi bedah dan alat bantu pemulihan gerak pasien.</p>
  <h4>Poin bahasan</h4><p>ISO 8373:2021 secara khusus memasukkan kategori <em>medical robot</em>. Robot bedah invasif minimal menyaring getaran tangan dokter dan memperkecil gerakan sehingga sayatan lebih presisi. Robot rehabilitasi membantu pasien stroke melatih gerak sendi secara konsisten terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Robot medis harus memenuhi regulasi perangkat kesehatan sangat ketat terkait keandalan, sterilisasi, dan keselamatan pasien (ISO 8373:2021; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga peran medis: Bedah presisi (teleoperasi), Rehabilitasi fisik, dan Pengantaran obat/linen otonom.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem bedah laparoskopi robotik memungkinkan dokter mengendalikan instrumen mikro melalui konsol layar 3D beresolusi tinggi sambil duduk ergonomis. Latihan: mengapa sebagian besar robot bedah tetap berstatus teleoperasi berbantuan dokter alih-alih otonom penuh?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan singkat kategori medis; aspek klinis/medis bukan cakupan buku teknik ini.</p>
  <h4>Keterkaitan</h4><p>Mencerminkan pembaruan definisi edisi 2021.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan standar kualitas sertifikasi robot gudang dengan robot bedah.</p>
  </details>
  <details>
  <summary><h3>D. Robot Wearable dan Eksoskeleton</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami perbedaan eksoskeleton pasif (pegas) dan aktif (bermotor) untuk membantu beban kerja fisik manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan eksoskeleton pasif (pegas) dan aktif (bermotor) untuk membantu beban kerja fisik manusia.</p>
  <h4>Poin bahasan</h4><p>Istilah <em>wearable robot</em> ditambahkan resmi pada ISO 8373:2021. Perangkat ini dikenakan langsung di tubuh pengguna guna menopang bahu saat pekerjaan di atas kepala, mengurangi beban punggung saat mengangkat kotak, atau membantu mobilitas lansia.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksoskeleton aktif memadukan aktuator ringan dengan sensor niat gerak pengguna, sedangkan versi pasif memanfaatkan pegas/elastomer (ISO 8373:2021; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasif: tanpa baterai, ringan, murah; Aktif: bertenaga motor, bantu gaya besar, butuh baterai &amp; sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Di lini perakitan bawah mobil, teknisi memakai eksoskeleton bahu pasif yang memindahkan bobot lengan ke pinggul sehingga kelelahan otot menurun drastis. Latihan: sebutkan satu risiko ergonomi bila eksoskeleton dipasang tidak sesuai ukuran tubuh pekerja.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan konsep perangkat bantu robotik tubuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembaruan ISO 8373:2021.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua eksoskeleton wajib memakai motor listrik besar dan baterai berat.</p>
  </details>
  <details>
  <summary><h3>E. Aspek Sosial, Etika, dan Penerimaan Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Men menyadari pentingnya faktor kenyamanan psikologis manusia saat berinteraksi dengan robot di ruang publik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Men menyadari pentingnya faktor kenyamanan psikologis manusia saat berinteraksi dengan robot di ruang publik.</p>
  <h4>Poin bahasan</h4><p>Robot servis yang bergerak terlalu cepat mendekati pasien lansia atau tidak memberi indikator arah gerak (lampu sein/suara halus) dapat memicu rasa cemas. Penerimaan pengguna menuntut perilaku robot yang ramah, jelas niat geraknya, dan menghormati privasi kamera.</p>
  <h4>Definisi &amp; notasi</h4><p>Keberhasilan robot servis sangat bergantung pada kepercayaan dan kenyamanan interaksi manusia–robot (HRI; Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip HRI praktis: sinyal arah jelas, kecepatan tenang dekat manusia, privasi data kamera terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot pengantar obat di koridor rumah sakit menyalakan lampu proyeksi panah lembut di lantai sebelum berbelok agar perawat dan pengunjung mudah mengantisipasi geraknya. Latihan: sebutkan satu kekhawatiran privasi saat menempatkan robot berkamera di lingkungan rumah atau rumah sakit.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan dasar faktor manusia pada robot layanan.</p>
  <h4>Keterkaitan</h4><p>Menutup klasifikasi seluruh famili robot.</p>
  <h4>Kesalahan umum</h4><p>Mendesain robot layanan hanya berfokus pada efisiensi lintasan tanpa memperhitungkan kenyamanan orang sekitar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Robotika di Berbagai Sektor Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan penggunaan nyata robot pada otomotif, elektronik, makanan-minuman, logistik, dan pertanian.</p>
  <details>
  <summary><h3>A. Industri Otomotif: Pengelasan, Pengecatan, dan Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mengapa otomotif tetap menjadi pengguna terbesar lengan robot berat di seluruh dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa otomotif tetap menjadi pengguna terbesar lengan robot berat di seluruh dunia.</p>
  <h4>Poin bahasan</h4><p>Satu lini bodi mobil dapat memakai ratusan lengan artikulasi 6-sumbu yang bekerja tanpa henti untuk pengelasan titik (<em>spot welding</em>), pengelasan busur (<em>arc welding</em>), penyemprotan cat berpresisi, serta pemasangan kaca dan pintu.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi kualitas las dan perlindungan pekerja dari asap beracun/pelarut cat menjadikan otomotif pelopor adopsi robotika (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ciri sektor: payload menengah-berat (50–300 kg), keandalan ekstrem, siklus ketat kurang dari 60 s per bodi.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot pengecat mobil memakai pistol atomisasi putar elektrostatis yang memangkas pemborosan cat hingga 20% sekaligus menghilangkan paparan uap kimia pada manusia. Latihan: sebutkan satu aplikasi baru di pabrik mobil listrik yang membutuhkan robot berbeban sangat berat.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan aplikasi sektor manufaktur besar.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan klasifikasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira robot otomotif hanya dipakai untuk merakit bagian mesin, bukan pengecatan dan inspeksi.</p>
  </details>
  <details>
  <summary><h3>B. Industri Elektronik dan Semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis tuntutan kebersihan ruang bersih (<em>cleanroom</em>) dan presisi mikrometer pada perakitan gadget.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis tuntutan kebersihan ruang bersih (<em>cleanroom</em>) dan presisi mikrometer pada perakitan gadget.</p>
  <h4>Poin bahasan</h4><p>Produksi papan sirkuit PCB, layar datar, dan chip memerlukan robot SCARA, Kartesian ultra-presisi, dan lengan artikulasi kompak bersegel khusus agar tidak menyebarkan debu partikel mikroskopis maupun muatan listrik statis (ESD).</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkungan ruang bersih (ISO Class 3–5) mensyaratkan pelumas khusus dan pelapisan bebas serpih partikel (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ciri sektor: payload kecil (0,5–10 kg), kecepatan sangat tinggi, keterulangan ≤ 0,02 mm, aman ESD.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot pengambil wafer silikon bekerja di dalam ruang hampa dengan pergerakan sangat halus agar kepingan kristal rapuh tidak retak atau tergores. Latihan: mengapa selang udara pneumatik terbuka dihindari di sekitar wafer semikonduktor?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan aplikasi presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan SCARA Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai robot industri standar tanpa pelapisan anti-ESD dan tanpa segel ruang bersih di pabrik chip.</p>
  </details>
  <details>
  <summary><h3>C. Industri Makanan, Minuman, dan Farmasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami syarat higienis, material tahan korosi (baja tahan karat), serta kemampuan pencucian bertekanan (washdown).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami syarat higienis, material tahan korosi (baja tahan karat), serta kemampuan pencucian bertekanan (washdown).</p>
  <h4>Poin bahasan</h4><p>Pada industri pangan segar dan obat, robot wajib memakai baja tahan karat atau pelapis tahan bahan kimia pencuci (rating IP67/IP69K) serta pelumas <em>food-grade</em>. Aplikasi terpopuler meliputi pemilahan cepat memakai robot delta dan paletisasi akhir lini.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain higienis mencegah celah penumpukan bakteri serta tahan semprotan air panas pembersihan rutin (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasi khas: Pick-and-place cepat (Delta), pengemasan primer, dan palletizing karton (4-sumbu).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah robot delta berstandar IP69K mengambil adonan kue kering langsung dari konveyor lalu menyusunnya ke baki panggang tanpa risiko kontaminasi oli. Latihan: mengapa sudut tajam dan celah baut terbuka dihindari pada robot makanan?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan aplikasi sektor higienis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan soft gripper Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai oli hidrolik mineral biasa pada alat pengolah makanan terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Logistik, Pergudangan, dan E-Commerce</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai perpaduan AMR pengangkut rak dengan lengan robot penyortir paket di pusat distribusi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai perpaduan AMR pengangkut rak dengan lengan robot penyortir paket di pusat distribusi modern.</p>
  <h4>Poin bahasan</h4><p>Ledakan belanja daring memicu kebutuhan pemrosesan ribuan pesanan berbeda tiap jam. Armada AMR membawa rak langsung ke meja pengemas (<em>goods-to-person</em>), sementara lengan robot bervisi 3D menyortir dan menumpuk kardus beragam ukuran ke palet.</p>
  <h4>Definisi &amp; notasi</h4><p>Model <em>goods-to-person</em> memangkas hingga 60%–70% waktu jalan kaki pekerja di dalam gudang raksasa (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua pilar gudang otomatis: Mobilitas (AMR/AGV) + Manipulasi (Arm dengan kamera 3D &amp; suction gripper).</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem sortir gudang memakai suction cup adaptif untuk memindahkan 500 paket plastik/karton acak per jam tanpa harus memprogram bentuk masing-masing paket. Latihan: sebutkan satu tantangan utama saat robot memegang kantong plastik lunak (<em>polybag</em>).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan aplikasi logistik modern.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 13 (AMR) dengan Bab 7 (Vakum).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengotomatiskan gudang yang belum memiliki barcode atau sistem manajemen stok (WMS) rapi.</p>
  </details>
  <details>
  <summary><h3>E. Sektor Manufaktur Umum, Pengelasan UMKM, dan Pertanian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi peluang adopsi praktis di luar pabrik raksasa, termasuk pemuatan mesin CNC dan pengelasan batch kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peluang adopsi praktis di luar pabrik raksasa, termasuk pemuatan mesin CNC dan pengelasan batch kecil.</p>
  <h4>Poin bahasan</h4><p>Bengkel logam menengah kini banyak memanfaatkan cobot untuk menjaga mesin bubut CNC terus bekerja saat operator beristirahat (<em>machine tending</em>) atau pengelasan berulang sederhana. Di pertanian, robot membantu penyemprotan tepat sasaran dan pemetikan buah.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan biaya investasi membuat ROI otomatisasi sel kecil tercapai dalam 12–24 bulan bahkan untuk produksi non-massal (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peluang cepat UMKM: Machine Tending CNC, Pengelasan sederhana, Palletizing ujung lini.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bengkel permesinan lokal memasang satu cobot di depan mesin bubut CNC sehingga jam kerja efektif mesin naik dari 6 jam/hari menjadi 14 jam/hari. Latihan: sebutkan satu tantangan kondisi luar ruang yang membuat robot pertanian jauh lebih sulit dirancang dibanding robot pabrik.</p>
  <h4>Batas Cakupan</h4><p>Gambaran luas adopsi lintas sektor.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan anatomi sel robot Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira robot hanya bermanfaat bagi perusahaan raksasa dengan ribuan karyawan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Anatomi Sel Robot Pabrik (Robotic Workcell)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tata letak lengkap satu sel robot industri beserta komponen pendukung, pengaman fisik, dan alur material.</p>
  <details>
  <summary><h3>A. Komponen Penyusun Satu Sel Robot Utuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi seluruh elemen di dalam sel selain lengan robot: dudukan pedestal, pengumpan, EOAT, pengaman, dan panel kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi seluruh elemen di dalam sel selain lengan robot: dudukan pedestal, pengumpan, EOAT, pengaman, dan panel kendali.</p>
  <h4>Poin bahasan</h4><p>Lengan robot hanyalah sebagian dari sel kerja pabrik. Satu sel utuh terdiri atas dasar kokoh (pedestal), jig/fixture penahan benda, konveyor masuk/keluar, alat ujung (EOAT), sistem visi (bila perlu), kabinet kontroler/PLC, dan batas pengaman fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja siklus sel dibatasi oleh koordinasi mulus antara robot, fixture, dan aliran material masuk-keluar (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Komponen sel: Robot + Pedestal + EOAT + Jig/Fixture + Feeder/Conveyor + Safeguard + PLC/Controller.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek sel las otomatis, biaya lengan robot sering kali hanya 35%–50% dari total anggaran karena sisanya habis untuk fixture presisi, pagar keselamatan, dan instalasi. Latihan: mengapa pedestal robot wajib dibaut jangkar ke lantai beton tebal?</p>
  <h4>Batas Cakupan</h4><p>Anatomi fungsional sel kerja; perancangan detail pagar keselamatan ada di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh subsistem Bab 4 hingga Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membuat anggaran pabrik hanya menghitung harga beli unit lengan robot tanpa biaya fixture dan pengaman.</p>
  </details>
  <details>
  <summary><h3>B. Pengumpan Benda (Feeder), Jig, dan Orientasi Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami pentingnya menyajikan benda kerja pada posisi dan arah konsisten agar siklus robot cepat dan andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pentingnya menyajikan benda kerja pada posisi dan arah konsisten agar siklus robot cepat dan andal.</p>
  <h4>Poin bahasan</h4><p>Robot tanpa sistem visi kompleks menuntut benda tiba di titik ambil yang sama persis. <em>Bowl feeder</em>, rel gravitasi, atau fixture klem pneumatik memastikan setiap komponen terkunci akurat sebelum robot turun mengambilnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengendalian orientasi mekanis menyederhanakan pemrograman sekaligus memangkas waktu siklus dibandingkan pencarian kamera (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua strategi: Orientasi mekanis (feeder/jig presisi) vs Fleksibel (kamera visi 2D/3D).</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai jig pemandu V-block sederhana untuk menahan pipa baja yang akan dilas memangkas kesalahan posisi hingga di bawah 0,2 mm tanpa memerlukan kamera 3D mahal. Latihan: kapan penggunaan kamera visi lebih menguntungkan dibanding membeli bowl feeder khusus?</p>
  <h4>Batas Cakupan</h4><p>Komponen penyaji benda kerja dalam sel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem jig pneumatik Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan komponen secara acak di meja datar padahal robot tidak dilengkapi kamera visi.</p>
  </details>
  <details>
  <summary><h3>C. Tata Letak Zona Aman, Pagar, dan Tirai Cahaya (Tingkat Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali peran pagar pembatas, pintu interlock, dan light curtain dalam menjaga jarak pekerja dari gerak robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran pagar pembatas, pintu interlock, dan light curtain dalam menjaga jarak pekerja dari gerak robot.</p>
  <h4>Poin bahasan</h4><p>Pada sel robot industri konvensional berkecepatan tinggi, pagar perimeter memisahkan manusia dari jangkauan maksimum lengan. Jika pintu servis dibuka atau tangan memotong tirai cahaya di area muat barang, robot otomatis berhenti aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Rincian teknis jarak aman, kategori keselamatan, dan standar ISO 10218-1/2 dibahas lengkap pada Buku 34 (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lapisan proteksi fisik umum: Pagar kawat baja + Door Interlock + Light Curtain + Area Scanner lantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja putar dua sisi (<em>index table</em>) memungkinkan operator memuat benda kerja di sisi aman luar pagar sementara robot mengelas penuh di sisi dalam. Latihan: sebutkan manfaat meja putar dua sisi terhadap produktivitas operator dan robot.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan anatomi pengaman sel; standar keselamatan lengkap milik Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan terhadap Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Membuat celah pagar cukup besar sehingga tangan atau tubuh pekerja bisa menjangkau lengan robot aktif.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Aliran Material dan Ergonomi Stasiun Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang arah masuk bahan baku, keluar produk jadi, dan posisi operator agar tidak terjadi silang jalur yang membuang waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang arah masuk bahan baku, keluar produk jadi, dan posisi operator agar tidak terjadi silang jalur yang membuang waktu.</p>
  <h4>Poin bahasan</h4><p>Tata letak sel berbentuk huruf U atau sejajar konveyor memudahkan operator memantau lampu menara status (<em>stack light</em>) dan mengisi ulang bahan tanpa mengganggu lintasan robot. Pastikan tinggi meja muat berada di kisaran nyaman pinggang.</p>
  <h4>Definisi &amp; notasi</h4><p>Tata letak ringkas memangkas pemborosan gerak non-produktif sekaligus meningkatkan efisiensi pengawasan satu operator (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinggi meja muat ergonomis umum: 0,85–1,0 m dari permukaan lantai kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan jalur masuk bahan mentah tepat di samping jalur keluar karton jadi memotong jarak gerak pekerja hingga separuh dibanding desain lurus memanjang. Latihan: sebutkan arti standar warna lampu stack light (hijau, kuning, merah) pada sel robot.</p>
  <h4>Batas Cakupan</h4><p>Prinsip tata letak dasar sel pabrik.</p>
  <h4>Keterkaitan</h4><p>Menunjang integrasi lini di Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk palet bahan mentah di depan pintu akses darurat atau menutupi pandangan ke tombol E-stop.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Waktu Siklus dan Bottleneck Sel Robot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung kapasitas produksi sel dengan menjumlahkan waktu gerak, waktu proses, dan jeda tunggu peralatan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas produksi sel dengan menjumlahkan waktu gerak, waktu proses, dan jeda tunggu peralatan lain.</p>
  <h4>Poin bahasan</h4><p>Kecepatan puncak robot saja tidak menentukan output pabrik jika robot harus menunggu lama mesin CNC selesai memotong atau konveyor lambat tiba. Memetakan grafik waktu (<em>timing chart</em>) menyingkap langkah mana yang benar-benar menjadi penghambat (bottleneck).</p>
  <h4>Definisi &amp; notasi</h4><p>Throughput sel = 3.600 / T_siklus_bottleneck dalam unit per jam (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_sel = T_ambil + T_pindah + T_proses + T_taruh + T_tunggu_sinyal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gerak robot hanya butuh 6 s tetapi proses las berlangsung 14 s, maka total siklus adalah 20 s (180 unit/jam); mempercepat kecepatan robot 2 kali lipat hanya menghemat 3 s total. Latihan: hitung output per jam bila T_siklus sel diturunkan dari 20 s menjadi 15 s.</p>
  <h4>Batas Cakupan</h4><p>Analisis dasar keseimbangan waktu sel.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perencanaan awal proyek sel Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membeli robot super cepat padahal waktu siklus seluruh sel sebenarnya ditahan oleh proses pemanasan mesin lama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Perencanaan Awal Sel Robot Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan penyusunan konsep awal satu sel robot paletisasi dari spesifikasi tugas hingga gambaran tata letak.</p>
  <details>
  <summary><h3>A. Menetapkan Spesifikasi Tugas dan Target Produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merumuskan data masukan wajib: dimensi produk, massa, pola susun palet, dan target unit per menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan data masukan wajib: dimensi produk, massa, pola susun palet, dan target unit per menit.</p>
  <h4>Poin bahasan</h4><p>Kasus: pabrik makanan ingin mengotomatiskan penumpukan kardus berukuran 400 × 300 × 250 mm berbobot 12 kg dari ujung konveyor ke atas dua palet kayu (1.200 × 1.000 mm). Target laju: 12 kardus per menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi awal yang tajam mencegah perubahan desain mahal di tengah tahap perakitan sel (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Data inti: Dimensi &amp; massa kardus (12 kg), target 12 unit/min (siklus ≤ 5 s/unit), tinggi tumpukan 1,6 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Target 12 kardus per menit memberi anggaran waktu siklus maksimum 5,0 s untuk mengambil, mengayun, meletakkan, dan kembali ke konveyor. Latihan: sebutkan dua informasi tambahan mengenai kardus yang wajib ditanyakan sebelum memilih gripper.</p>
  <h4>Batas Cakupan</h4><p>Perencanaan konsep tingkat awal; perhitungan struktural pondasi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 4, Bab 11, dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memulai gambar desain sel sebelum mengetahui berat maksimum dan variasi ukuran kardus.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Kelas Robot, Payload, dan Jangkauan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan apakah robot palletizing 4-sumbu, artikulasi 6-sumbu, atau cobot yang paling cocok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah robot palletizing 4-sumbu, artikulasi 6-sumbu, atau cobot yang paling cocok.</p>
  <h4>Poin bahasan</h4><p>Beban kardus 12 kg ditambah perkiraan berat vacuum gripper 4,5 kg menghasilkan total payload 16,5 kg. Memilih robot palletizing 4-sumbu ber-payload 40 kg dan reach 2,1 m memberi margin kecepatan tinggi serta menjangkau penuh dua palet di kiri-kanan konveyor.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin kapasitas payload minimal 25%–50% menjaga umur gearbox dan mempertahankan percepatan pada waktu siklus ketat (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Payload total = 12 kg + 4,5 kg = 16,5 kg → pilih rating ≥ 25–40 kg; Reach ≥ jarak tepi jauh palet (~2,1 m).</p>
  <h4>Contoh &amp; latihan</h4><p>Pemakaian dua stasiun palet (Pallet A dan Pallet B) membuat robot tetap menumpuk di Pallet B saat forklift menukar Pallet A yang sudah penuh. Latihan: mengapa cobot kecil ber-payload 10 kg langsung gugur dalam seleksi awal kasus ini?</p>
  <h4>Batas Cakupan</h4><p>Latihan seleksi kelas robot nyata.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih robot ber-payload tepat 16 kg untuk beban 16,5 kg yang berisiko memicu alarm overload.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan End-Effector Vakum dan Sumber Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang ukuran pad vakum/bantalan spons dan mengecek kesesuaian daya udara serta listrik sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang ukuran pad vakum/bantalan spons dan mengecek kesesuaian daya udara serta listrik sel.</p>
  <h4>Poin bahasan</h4><p>Untuk permukaan atas kardus karton yang agak berpori, dipilih gripper vakum area luas (foam gripper) atau 4 buah suction cup diameter 80 mm dilengkapi ejektor vakum berdaya hisap kuat. Periksa pula suplai listrik 3 fasa dan tekanan udara 6 bar yang stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan gaya angkat vakum pada kardus berpori dan gerak cepat umumnya diambil minimal 2,5 hingga 3 kali berat benda (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya angkat min = 3 × 12 kg × 9,81 m/s² ≈ 353 N (tidak termasuk akselerasi samping ekstrem).</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan pompa/ejektor vakum berkapasitas besar menjaga tekanan hisap stabil walaupun permukaan karton sedikit berkerut. Latihan: sebutkan sensor wajib pada gripper vakum untuk mencegah kardus jatuh saat terayun.</p>
  <h4>Batas Cakupan</h4><p>Konsep pemilihan EOAT dan utilitas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih suction cup kecil untuk kardus tipis beralur yang mudah sobek di satu titik.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Tata Letak, Alur Palet, dan Pengaman Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun sketsa zona kerja, pagar pembatas, tirai cahaya di sisi keluar palet, serta titik inspeksi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun sketsa zona kerja, pagar pembatas, tirai cahaya di sisi keluar palet, serta titik inspeksi operator.</p>
  <h4>Poin bahasan</h4><p>Konveyor kardus masuk di tengah; Pallet A diletakkan di sisi kiri dan Pallet B di sisi kanan. Pagar keselamatan mengelilingi tiga sisi, sedangkan sisi depan akses forklift dipasang tirai cahaya (<em>light curtain</em>) dengan fungsi <em>muting</em> terkendali (rincian keselamatan ada di Buku 34).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan zona tukar palet dan zona kerja robot memungkinkan produksi kontinu tanpa henti ganti palet (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tata letak: Konveyor masuk tengah | Robot di pedestal | Pallet A (kiri) &amp; B (kanan) | Panel kontrol luar pagar.</p>
  <h4>Contoh &amp; latihan</h4><p>Penempatan lampu menara dan layar HMI di luar pagar sisi depan memudahkan operator memantau jumlah tumpukan tanpa membuka pintu pengaman. Latihan: sebutkan satu risiko bila lantai di sekitar palet tidak diberi garis marka batas posisi forklift.</p>
  <h4>Batas Cakupan</h4><p>Sketsa tata letak konseptual.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kabinet kontroler robot di dalam pagar sehingga teknisi harus masuk zona berbahaya saat mengecek alarm.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kelayakan dan Risiko Utama Proyek</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa hambatan potensial seperti kualitas lem kardus, variasi ukuran SKU, serta kesiapan tim perawatan internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa hambatan potensial seperti kualitas lem kardus, variasi ukuran SKU, serta kesiapan tim perawatan internal.</p>
  <h4>Poin bahasan</h4><p>Sebelum pengadaan, tim mengecek apakah lem dasar kardus cukup kuat saat diangkat dari atas oleh vakum, serta menyiapkan pelatihan singkat penggantian suction cup dan reset alarm bagi teknisi shift. Hasil evaluasi awal menentukan kelayakan lanjut ke tahap rekayasa rinci.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi fisik prototipe genggaman pada sampel produk asli mencegah kegagalan serius saat commissioning (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib sebelum beli: uji angkat vakum pada 5 variasi kardus nyata (termasuk kondisi lembap).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian awal mengungkap selotip penutup kardus kadang terkelupas saat diangkat cepat sehingga desain gripper ditambah penyangga bawah tipis atau spesifikasi selotip ditingkatkan. Latihan: sebutkan dua keuntungan melibatkan operator pengemas lama saat merancang proyek sel paletisasi.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kelayakan konsep awal.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus perencanaan Buku 25.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani kontrak pembelian robot sebelum menguji apakah kemasan produk tahan diangkat dengan vakum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis Robotika Dasar dan Peta Lanjut Seri Robotika</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum pemahaman utuh sejarah, anatomi, dan klasifikasi robot serta mengarahkan pembaca ke buku kinematika, sensor, dan keselamatan.</p>
  <details>
  <summary><h3>A. Ringkasan Evolusi, Definisi, dan Anatomi Inti</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan hubungan erat antara definisi ISO 8373:2021, enam subsistem robot, dan klasifikasi tugas modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan hubungan erat antara definisi ISO 8373:2021, enam subsistem robot, dan klasifikasi tugas modern.</p>
  <h4>Poin bahasan</h4><p>Dari otomaton kaku hingga cobot dan AMR otonom, setiap robot sejati memadukan mekanisme teraktuasi, pemrograman multi-sumbu, serta derajat otonomi tertentu (ISO 8373:2021). Keenam subsistem (mekanik, aktuator, end-effector, sensor, kontroler, daya) bekerja serentak dalam loop tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguasaan anatomi dan terminologi baku memungkinkan komunikasi akurat lintas insinyur mesin, elektro, dan perangkat lunak (Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilar penguasaan: Definisi ISO 8373:2021 + 6 Subsistem + Konfigurasi (PPP/RRP/Delta/6R) + Anatomi Sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang insinyur pemula yang menguasai fondasi buku ini langsung mampu membaca datasheet robot baru dari merek mana pun secara kritis. Latihan: sebutkan perbedaan paling mendasar antara manipulator manual dan sistem robot lengkap.</p>
  <h4>Batas Cakupan</h4><p>Sintesis ringkas seluruh Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menutup alur Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempelajari rumus matematika matriks kinematika tanpa memahami fungsi fisik sendi dan ruang kerja.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan ke Buku Kinematika Robot (Buku 27 dst.)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa pemahaman geometri link, joint, DOF, dan sistem koordinat menjadi prasyarat wajib kinematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa pemahaman geometri link, joint, DOF, dan sistem koordinat menjadi prasyarat wajib kinematika.</p>
  <h4>Poin bahasan</h4><p>Buku ini sengaja membahas anatomi dan konsep ruang kerja secara intuitif tanpa penurunan matriks rumit. Pemodelan matematis posisi maju (<em>forward kinematics</em>), pencarian sudut sendi balik (<em>inverse kinematics</em>), parameter Denavit-Hartenberg, dan Jacobian dikupas di Buku 27 dan seterusnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Visualisasi fisik rantai R/P dan titik TCP sangat mempermudah pemahaman transformasi koordinat 3D (Craig, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta lanjut: Buku 25 (Anatomi &amp; Klasifikasi) → Buku 27+ (Kinematika, Dinamika, &amp; Perencanaan Lintasan).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengetahuan tentang beda mode Joint, World, dan Tool di Bab 8 langsung membantu saat menurunkan matriks transformasi homogen pertama di Buku 27. Latihan: sebutkan dua parameter geometri yang dibutuhkan untuk menghitung posisi ujung lengan 2-sendi datar.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan batas cakupan menuju buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan Batas Cakupan Buku 25.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan konsep TCP fisik sebelum masuk perhitungan transformasi ujung alat.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan ke Rumpun Sensor dan Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi tempat pendalaman motor servo, driver, encoder, LiDAR, serta kamera visi secara teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tempat pendalaman motor servo, driver, encoder, LiDAR, serta kamera visi secara teknis.</p>
  <h4>Poin bahasan</h4><p>Buku 25 hanya memperkenalkan peran motor, baterai, encoder, dan sensor dari sudut pandang fungsi subsistem robot. Rincian fisika pengukuran, pengkondisian sinyal, rangkaian driver PWM, dan kontrol kecepatan motor dibahas lengkap di rumpun Sensor dan Aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan buku menjaga kedalaman pembahasan tiap topik tanpa membebani pembaca pengantar dengan detail sirkuit elektronika (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta rujukan: Rumpun Sensor dan Aktuator (dimulai setelah kelompok Robotika dalam cabang Kontrol Mekatronika).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika proyek Anda menuntut perancangan ulang rangkaian driver BLDC khusus atau kalibrasi IMU tingkat register, lanjutkan studi ke rumpun Sensor dan Aktuator. Latihan: sebutkan satu sensor proprioseptif dan satu sensor eksteroseptif yang ingin Anda pelajari lebih dalam.</p>
  <h4>Batas Cakupan</h4><p>Navigasi lintas rumpun dalam cabang yang sama.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 6 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencari skema PCB penguat sinyal encoder di buku pengantar anatomi robot.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Standar Keselamatan Lengkap (Buku 34)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menegaskan batas antara pengantar kesadaran risiko robot dengan implementasi standar keselamatan ISO 10218 dan kolaborasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas antara pengantar kesadaran risiko robot dengan implementasi standar keselamatan ISO 10218 dan kolaborasi.</p>
  <h4>Poin bahasan</h4><p>Semua pembahasan pagar sel, mode teach, dan empat mode cobot dalam buku ini bersifat pengenalan konseptual. Persyaratan desain keselamatan terperinci, penilaian risiko formal, jarak aman pemisahan, dan batas gaya biomekanik kolaborasi dikupas penuh pada Buku 34.</p>
  <h4>Definisi &amp; notasi</h4><p>Penerapan praktis robotika di industri wajib mematuhi standar keselamatan resmi untuk melindungi nyawa pekerja (ISO 8373:2021; Siciliano &amp; Khatib, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta rujukan: Buku 25 (Pengantar Sel &amp; Cobot) → Buku 34 (Keselamatan Robot Industri &amp; Kolaboratif Lengkap).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum menyalakan sel robot berkecepatan tinggi bersama operator, tim keselamatan selalu merujuk protokol lengkap pada Buku 34. Latihan: sebutkan dua kesalahan paling umum tentang keamanan cobot yang dibahas pada Bab 15.</p>
  <h4>Batas Cakupan</h4><p>Penegasan batas cakupan keselamatan.</p>
  <h4>Keterkaitan</h4><p>Selaras penuh dengan Batas Cakupan awal buku.</p>
  <h4>Kesalahan umum</h4><p>Menganggap membaca bab pengantar cobot sudah cukup untuk mensertifikasi sel robot produksi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Akhir Mandiri: Membedah Satu Robot Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengajak pembaca mempraktikkan seluruh konsep buku dengan menyusun profil teknis satu unit robot komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajak pembaca mempraktikkan seluruh konsep buku dengan menyusun profil teknis satu unit robot komersial.</p>
  <h4>Poin bahasan</h4><p>Pilih satu model robot nyata (lengan industri, cobot, AMR, atau drone), unduh lembar datanya, lalu identifikasi: klasifikasi ISO 8373:2021, jenis/jumlah sendi, DOF, payload total, reach, repeatability, jenis aktuator, EOAT khas, dan aplikasi utamanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan bedah datasheet nyata mengubah hafalan konsep menjadi keterampilan rekayasa praktis (Niku, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek 1 halaman: Model | Kelas ISO | Struktur Sendi | DOF | Payload/Reach | Repeatability | Daya | Aplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Membandingkan satu datasheet cobot 5 kg dengan satu datasheet SCARA 6 kg secara berdampingan langsung memperjelas kompromi desain kecepatan, kekakuan, dan bobot. Latihan: tuliskan satu paragraf rekomendasi singkat mana yang lebih cocok untuk lini perakitan komponen kecil.</p>
  <h4>Batas Cakupan</h4><p>Penutup evaluasi mandiri Buku 25.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca masuk ke perjalanan mendalam seri Robotika dan Sistem Robot Cerdas.</p>
  <h4>Kesalahan umum</h4><p>Menilai kemampuan sebuah robot hanya dari video demo pemasaran tanpa membaca lembar spesifikasi teknisnya.</p>
  </details>
</details>
