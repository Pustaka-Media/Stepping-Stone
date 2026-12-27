<h1>Blueprint Buku 18: Benda yang Dicetak, Benda yang Salah: Kontrol Kualitas AM</h1>

<ul>
<li><strong>Bidang:</strong> 02. TEKNIK MESIN</li>
<li><strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur</li>
<li><strong>Rumpun:</strong> Manufaktur Aditif dan Pencetakan 3D</li>
<li><strong>Nomor Buku:</strong> 18</li>
<li><strong>Judul Kerja:</strong> <em>Benda yang Dicetak, Benda yang Salah: Kontrol Kualitas AM</em></li>
<li><strong>Target Pembaca:</strong> Insinyur penjaminan mutu (<em>QA</em>), inspektor <em>NDT</em>, operator produksi <em>AM</em>, dan pengelola kualifikasi pemasok</li>
<li><strong>Versi &amp; Status:</strong> Edisi Produksi 1.0 (18 Bab, 91 Subbab) — Edisi standar terverifikasi: <em>ISO/ASTM 52920:2023</em> &amp; <em>ISO/ASTM 52904:2024</em></li>
</ul>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Kualitas hasil AM: dimensi (CMM → Buku 28 (Teknik Produksi dan Manufaktur) di cabang ini), porositas (CT scan), densitas Archimedes, uji tarik pengantar (→ rumpun Pengujian Material dan Analisis Kegagalan di Material dan Metalurgi untuk laboratorium); acceptance criteria; kegagalan lapisan (delamination) dan mitigasi; dokumentasi dan traceability; standar kualifikasi part AM (ISO/ASTM 52920:2023 dan ISO/ASTM 52904:2024). TIDAK membahas pengujian material laboratorium penuh (milik rumpun Pengujian Material dan Analisis Kegagalan di Material dan Metalurgi), tidak membahas CMM secara mendalam (milik Buku 28), dan tidak membahas desain DFAM (milik Buku 17).</p>

<details>
<summary><h2>Bab 1: Peta Kontrol Kualitas dan Kualifikasi Manufaktur Aditif</h2></summary>

<p><strong>Catatan:</strong> Menempatkan peran inspeksi mutu AM menurut ISO/ASTM 52920:2023 dan menegaskan batas cakupan terhadap Buku 28 serta laboratorium material.</p>

  <details>
  <summary><h3>A. Mengapa Kontrol Kualitas AM Berbeda dari Manufaktur Konvensional</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keterkaitan langsung antara proses pembentukan material lapis-demi-lapis dan keutuhan komponen akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga pemicu variasi mutu unik pada komponen manufaktur aditif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada AM, material dan geometri terbentuk bersamaan dalam satu proses</li>
    <li>Variasi kecil pada daya laser, aliran gas, atau lot serbuk dapat memicu cacat internal tersembunyi</li>
    <li>Inspeksi akhir saja tidak cukup tanpa pengendalian parameter proses (in-process control)</li>
    <li>Diperlukan kombinasi uji dimensi, densitas, NDT, dan kupon saksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Special Process adalah proses yang mutunya tidak dapat sepenuhnya diverifikasi tanpa merusak komponen akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hierarki kendali mutu AM: validasi mesin (IQ) → validasi jendela proses (OQ) → validasi batch (PQ) → pemantauan produksi seri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: poros logam PBF tampak mulus di luar tetapi dapat menyembunyikan pori lack-of-fusion di dalam; sehingga verifikasi proses dan CT/Archimedes wajib dijalankan. Latihan: mengapa AM tergolong 'special process' dalam manajemen mutu industri? (Kunci: material dan bentuk terbentuk serentak sehingga mutu internal tak terlihat dari pemeriksaan visual luar). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen mutu ISO 9001 umum secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh pembahasan inspeksi dan kualifikasi pada Bab 2–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan pemeriksaan visual dan kaliper luar saja untuk meluluskan komponen beban kritis.</p>

  </details>

  <details>
  <summary><h3>B. Peta Standar Kualifikasi: ISO/ASTM 52920:2023 dan 52904:2024</h3></summary>

  <p><strong>Catatan:</strong> Memperjelas edisi standar kualifikasi terbaru untuk situs produksi industri dan aplikasi kritis PBF logam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan fungsi ISO/ASTM 52920:2023, ISO/ASTM 52904:2024, ISO/ASTM 52901, dan ISO/ASTM 52902.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO/ASTM 52920:2023 (terbit 28 Juni 2023): persyaratan kualifikasi proses dan situs produksi AM industri</li>
    <li>ISO/ASTM 52904:2024: praktik kendali proses PBF logam untuk aplikasi kritis</li>
    <li>ISO/ASTM 52901: persyaratan umum pemesanan dan pembelian komponen AM</li>
    <li>ISO/ASTM 52902: test artifact untuk mengevaluasi kapabilitas geometris mesin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Quality Management System (QMS) khusus AM melengkapi ISO 9001, EN 9100, IATF 16949, atau ISO 13485.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan acuan dokumen: kontrak pesanan (52901) → kualifikasi situs &amp; lini (52920:2023) → kendali PBF kritis (52904:2024).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok komponen dirgantara mengaudit fasilitasnya memakai ISO/ASTM 52920:2023 agar audit berulang dari pelanggan dapat dikurangi. Latihan: edisi tahun berapa ISO/ASTM 52920 terbaru yang telah terbit resmi? (Kunci: 2023). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites; ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup persyaratan regulasi hukum medis FDA/MDR secara administratif penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka standar bagi Bab 13 hingga Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip edisi standar lama atau draft tanpa memverifikasi tahun terbit resmi.</p>

  </details>

  <details>
  <summary><h3>C. Anatomi Cacat Utama AM dan Dampaknya pada Kinerja</h3></summary>

  <p><strong>Catatan:</strong> Memetakan hubungan antara jenis cacat (dimensi, porositas, delaminasi, retak) dan modus kegagalan produk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan masing-masing cacat khas AM dengan metode deteksi yang paling efektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Porositas gas (bulat): berasal dari gas terperangkap/keyhole, berdampak sedang pada fatigue</li>
    <li>Lack of fusion / delaminasi (tajam memanjang): memicu konsentrasi tegangan tinggi dan patah dini</li>
    <li>Warpage dan penyimpangan dimensi: menggagalkan perakitan dan mengganggu datum</li>
    <li>Kekasaran permukaan tinggi: menjadi titik inisiasi retak kelelahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kekritisan cacat berdasarkan bentuk (bulat vs tajam) dan lokasi (permukaan vs inti).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks cacat-ke-metode: dimensi → CMM/scanner; porositas global → Archimedes; cacat internal lokal → CT scan; retak permukaan → PT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah retak permukaan mikro 0,2 mm jauh lebih berbahaya bagi umur lelah poros putar dibanding pori gas bulat 0,1 mm di pusat netral. Latihan: metode uji mana yang paling tepat untuk mendeteksi cacat lack-of-fusion internal 3D tanpa memotong komponen? (Kunci: X-Ray CT scan). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanika perpatahan Paris Law lanjutan dirujuk ke rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan metode uji pada Bab 3 hingga Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai seluruh pori dengan persentase volume yang sama tanpa membedakan pori bulat dari celah tajam.</p>

  </details>

  <details>
  <summary><h3>D. Batas Cakupan Buku 18 terhadap Buku 28 dan Laboratorium Material</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan batas bahasan inspeksi praktis AM agar tidak tumpang tindih dengan metrologi umum atau lab material.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan topik milik Buku 18 versus rujukan ke Buku 28 dan rumpun Pengujian Material.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan inti: kontrol mutu khusus AM (dimensi praktis, CT scan porositas, Archimedes, uji tarik pengantar, acceptance criteria, delaminasi, traceability, ISO/ASTM 52920:2023)</li>
    <li>Rujukan keluar: pengoperasian, kalibrasi, dan pemrograman CMM mendalam (milik Buku 28)</li>
    <li>Rujukan keluar: pengujian material laboratorium penuh seperti fatigue/creep/fraktografi SEM lanjut (rumpun Pengujian Material dan Analisis Kegagalan)</li>
    <li>Rujukan keluar: perancangan aturan desain DFAM (milik Buku 17)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas antarmuka memisahkan pemeriksaan lantai produksi AM dari sertifikasi laboratorium khusus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan tiga cek batas sebelum menyusun SOP inspeksi: fokus cacat AM, kriteria penerimaan batch, dan jejak digital.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 18 menetapkan fitur CTQ mana yang wajib diukur dan toleransi lulusnya, sedangkan metode pemrograman probe CMM dirujuk ke Buku 28. Latihan: sebutkan pemilik bahasan untuk pengujian laboratorium material penuh. (Kunci: rumpun Pengujian Material dan Analisis Kegagalan). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mendefinisikan batas cakupan tingkat buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan seluruh bab dengan seri Teknik Produksi dan Manufaktur.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelipkan teori lengkap pengoperasian CMM Buku 28 ke dalam buku kontrol mutu AM.</p>

  </details>

  <details>
  <summary><h3>E. Siklus Umpan Balik Mutu dari Inspeksi ke Parameter Proses</h3></summary>

  <p><strong>Catatan:</strong> Membangun alur koreksi terstruktur saat komponen gagal memenuhi kriteria penerimaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang siklus deteksi–analisis akar masalah–tindakan koreksi (CAPA) pada produksi AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pisahkan barang gagal ke area karantina agar tidak terkirim</li>
    <li>Kumpulkan seluruh log mesin, nomor lot bahan baku, dan posisi build box</li>
    <li>Bedakan akar masalah bahan, mesin, parameter, atau kesalahan desain CAD</li>
    <li>Validasi ulang parameter setelah perbaikan sebelum membuka kembali produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CAPA (Corrective and Preventive Action) dan NCR (Non-Conformance Report).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan respons: tahan batch → catat NCR → telusuri digital thread → uji hipotesis akar masalah → verifikasi ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ditemukan 4 unit di sudut belakang pelat mengalami delaminasi; log menunjukkan aliran gas pelindung tersumbat sebagian di sisi kanan, sehingga nozzle dibersihkan dan PQ ulang parsial dijalankan. Latihan: apa langkah pertama segera setelah komponen kritis ditemukan di luar toleransi? (Kunci: karantina batch dan penerbitan laporan ketidaksesuaian / NCR). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode statistik Six Sigma lanjutan dibahas pada rumpun Pengendalian Mutu dan Six Sigma.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar penanganan ketidaksesuaian pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang komponen gagal begitu saja tanpa menyelidiki penyebabnya pada log mesin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pengendalian Bahan Baku dan Kesiapan Pra-Cetak</h2></summary>

<p><strong>Catatan:</strong> Memastikan serbuk, filamen, dan resin memenuhi syarat kimia, ukuran, serta kebersihan sebelum siklus cetak dimulai.</p>

  <details>
  <summary><h3>A. Verifikasi Sertifikat Material (CoA) dan Nomor Lot</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kelengkapan dokumen masuk dari pemasok serbuk atau resin sebelum masuk gudang aktif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit Certificate of Analysis (CoA) terhadap spesifikasi pesanan ISO/ASTM 52901.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cocokkan komposisi kimia paduan, rentang ukuran partikel (D10/D50/D90), dan kadar kelembapan</li>
    <li>Pastikan nomor lot unik tercatat untuk setiap wadah</li>
    <li>Pisahkan material berstatus 'belum diperiksa' dari area produksi</li>
    <li>Tolak kiriman dengan segel rusak atau kemasan bocor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Certificate of Analysis (CoA) adalah dokumen resmi hasil uji mutu lot dari pemasok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek 3 titik wajib: kode paduan/polimer, rentang D50/distribusi, dan tanggal kedaluwarsa (resin).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lot serbuk AlSi10Mg tiba dengan CoA mencantumkan Si 9,8%, Mg 0,35%, dan D50 = 32 µm (sesuai rentang target 25–45 µm) sehingga dilepas ke produksi. Latihan: tindakan apa yang wajib dilakukan jika nomor lot pada drum tidak cocok dengan dokumen CoA? (Kunci: tahan/karantina bahan dan konfirmasi ke pemasok). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites; ISO/ASTM 52900:2021 (dikonfirmasi 2025) &amp; ISO/ASTM 52901 / 52902).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode laboratorium pengujian kimia penuh (ICP-OES/LECO) dirujuk ke rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang masuk digital thread pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menuangkan serbuk baru ke dalam hopper tanpa memverifikasi CoA dan segel wadah.</p>

  </details>

  <details>
  <summary><h3>B. Pemantauan Kelembapan dan Pengayakan Serbuk Daur Ulang</h3></summary>

  <p><strong>Catatan:</strong> Mencegah aglomerasi dan inklusi serpihan spatter dari serbuk yang telah dipakai berulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan prosedur pengayakan dan pemeriksaan kadar air serbuk sebelum cetak ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengayakan getar memisahkan gumpalan spatter logam atau kerak polimer</li>
    <li>Kelembapan berlebih memicu porositas hidrogen pada paduan aluminium dan aliran serbuk tersendat</li>
    <li>Catat jumlah siklus pemakaian ulang setiap wadah serbuk</li>
    <li>Gunakan rasio penyegaran (refresh ratio) yang ditetapkan pada SOP material</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran bukaan ayakan d_mesh (µm) dan batas kelembapan relatif penyimpanan RH (%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kontrol: saring 100% serbuk daur ulang dan simpan pada ruang kering RH &lt;= 30–40%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serbuk Ti-6Al-4V daur ulang disaring lewat ayakan 63 µm di lingkungan inert untuk membuang partikel spatter kasar yang dapat memicu goresan recoater. Latihan: mengapa kelembapan berbahaya pada serbuk aluminium L-PBF? (Kunci: uap air terurai saat pelelehan laser memicu gas hidrogen dan porositas bulat). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Karakterisasi reologi powder penuh merujuk ke rumpun Metalurgi Serbuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan risiko cacat porositas yang dibahas pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai saringan sama untuk dua paduan logam berbeda tanpa pembersihan menyeluruh (kontaminasi silang).</p>

  </details>

  <details>
  <summary><h3>C. Inspeksi Kebersihan Ruang Bangun dan Pelat Dasar</h3></summary>

  <p><strong>Catatan:</strong> Mencegah inklusi benda asing (FOD) dan kegagalan daya lekat lapisan pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan checklist pra-cetak untuk kebersihan optik, recoater, dan kerataan pelat dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO/ASTM 52920:2023 mewajibkan alat dan media operasi bebas kontaminasi asing (FOD)</li>
    <li>Periksa kerataan pelat dasar (flatness) dan bebas minyak/sidik jari</li>
    <li>Periksa keausan tepi pisau recoater dan kebersihan kaca pelindung laser</li>
    <li>Verifikasi kemurnian dan tekanan gas pelindung argon/nitrogen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Foreign Object Debris (FOD) adalah serpihan atau kontaminan tak diinginkan di area proses.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pra-cetak: (1) pelat bersih &amp; rata; (2) kaca optik jernih; (3) pisau recoater utuh; (4) sensor oksigen normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sedikit residu serbuk logam di kaca pelindung laser menyerap energi sinar dan menyebabkan kurang fusi serentak di seluruh pelat. Latihan: sebutkan contoh FOD sederhana yang sering mengganggu lapisan pertama L-PBF. (Kunci: serpihan spatter lama, minyak sidik jari di pelat, atau debu di kaca optik). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur perbaikan optik internal laser hanya dilakukan teknisi OEM.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kegagalan delaminasi lapisan awal Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pembersihan kaca pelindung laser demi memulai cetak lebih cepat.</p>

  </details>

  <details>
  <summary><h3>D. Validasi Kondisi Lingkungan Ruang Produksi</h3></summary>

  <p><strong>Catatan:</strong> Memantau suhu, kelembapan, getaran, dan tekanan udara agar hasil antar-hari konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi faktor lingkungan yang wajib dikendalikan sesuai ISO/ASTM 52920:2023.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jaga suhu ruang stabil (lazim 20–25 °C) tanpa sumber panas/dingin satu sisi</li>
    <li>Hindari getaran lantai dari mesin pres berat di sebelah printer presisi</li>
    <li>Pantau kadar oksigen ruang dan fungsi ekstraksi asap lokal</li>
    <li>Catat log suhu dan kelembapan ruangan secara otomatis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas termal ruang Delta_T (°C) dan kelembapan relatif RH (%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang alarm penyimpangan apabila suhu ruang bergeser &gt;±3 °C dari setelan acuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinar matahari langsung di jendela dekat printer polimer menyebabkan sisi kanan ranjang mengembang lebih cepat sehingga komponen melengkung. Latihan: sebutkan dua faktor lingkungan fisik yang diatur dalam ISO/ASTM 52920:2023. (Kunci: kebersihan/kendali iklim ruangan dan bebas sumber panas lokal satu sisi). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain arsitektur HVAC industri penuh berada pada rumpun utilitas pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung syarat kualifikasi situs produksi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh printer AM presisi tepat di depan pintu pemuatan barang terbuka yang sering berubah suhu.</p>

  </details>

  <details>
  <summary><h3>E. Kalibrasi Pra-Cetak dan Penandaan Alat Bantu Khusus</h3></summary>

  <p><strong>Catatan:</strong> Memastikan seluruh alat pengukur dan wadah kerja teridentifikasi unik untuk mencegah tertukar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kontrol kalibrasi sensor kritis dan penandaan alat kerja sesuai ISO/ASTM 52920:2023.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek status tanggal kalibrasi termokopel, sensor oksigen, dan power meter laser</li>
    <li>Beri label warna/kode unik pada sikat, sekop, dan wadah tiap paduan</li>
    <li>Verifikasi ulang ketinggian nol (homing) platform bangun sebelum mulai</li>
    <li>Tahan proses apabila satu sensor kritis melewati jatuh tempo kalibrasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status kalibrasi aktif (validitas sertifikat ukur) dan identifikasi unik peralatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan berhenti otomatis: bila sensor O2 atau laser power meter kedaluwarsa, dilarang melepas batch kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh perkakas pembersih AlSi10Mg diberi label biru sedangkan Ti-6Al-4V diberi label kuning guna mencegah kontaminasi silang antar-paduan. Latihan: mengapa perkakas tangan sederhana seperti kuas dan sekop harus ditandai unik per material? (Kunci: mencegah kontaminasi silang antar-serbuk paduan berbeda). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode kalibrasi laboratorium terakreditasi ISO 17025 berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kontrol pra-cetak menuju pemeriksaan dimensi Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sensor oksigen yang belum dikalibrasi ulang selama dua tahun berturut-turut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Inspeksi Dimensi dan Geometri Praktis AM</h2></summary>

<p><strong>Catatan:</strong> Membahas verifikasi dimensi komponen AM, pemakaian test artifact ISO/ASTM 52902, dan rujukan antarmuka CMM ke Buku 28.</p>

  <details>
  <summary><h3>A. Penggunaan Test Artifact Geometris (ISO/ASTM 52902)</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi kemampuan aktual mesin mencetak akurasi, resolusi, dan fitur kecil secara berkala.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun uji berkala kemampuan geometris mesin menggunakan benda uji standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO/ASTM 52902 menyediakan benda uji standar untuk linear accuracy, circularity, resolution, dan surface texture</li>
    <li>Cetak benda uji di pusat dan empat sudut pelat guna memetakan keseragaman bidang XY</li>
    <li>Bandingkan tren hasil ukur tiap bulan untuk mendeteksi keausan optik atau sumbu mekanik</li>
    <li>Simpan data sebagai dasar pembaruan jendela toleransi desain (Buku 17)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Test artifact geometris terukur terhadap nilai nominal CAD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung deviasi rata-rata dan rentang sebaran (range) antar-sudut pelat bangun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deviasi lubang uji di sudut kanan bawah membesar dari 0,04 mm menjadi 0,14 mm setelah 6 bulan; menandakan perlunya kalibrasi ulang fokus scanner laser. Latihan: standar ISO/ASTM mana yang mengatur benda uji kemampuan geometris AM? (Kunci: ISO/ASTM 52902). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025) &amp; ISO/ASTM 52901 / 52902).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail pembuatan program inspeksi otomatis CMM dirujuk ke Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan data umpan balik ke perpustakaan desain Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan mesin akurat hanya dari pengukuran satu kubus kecil di tengah pelat.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi Dimensi Cepat: Kaliper, Mikrometer, dan Pin Gauge</h3></summary>

  <p><strong>Catatan:</strong> Memilih alat ukur tangan yang tepat untuk penyaringan cepat di lantai produksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan baca alat ukur tangan akibat kekasaran permukaan as-built AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaliper/mikrometer bertumpu pada puncak kekasaran sehingga ukuran luar cenderung terbaca sedikit besar</li>
    <li>Pin gauge (go/no-go) efektif untuk memeriksa lubang baut seri secara cepat</li>
    <li>Radius gauge dan thread gauge membantu cek cepat fitur standar</li>
    <li>Jangan gunakan alat ukur tangan kasar untuk komponen elastomer lunak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas ketelitian alat (rule of ten): ketidakpastian alat &lt;= 1/10 pita toleransi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pin gauge untuk keputusan cepat lulus/tolak lubang produksi seri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lubang baut nominal 6,0 mm (toleransi +0,2/-0,1 mm) diperiksa cepat dengan pin GO = 5,90 mm dan NO-GO = 6,20 mm. Latihan: mengapa ukuran luar komponen as-built AM sering terbaca sedikit lebih besar saat diukur kaliper dibanding CMM? (Kunci: rahang kaliper menumpang pada puncak kekasaran permukaan). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prinsip interferometri kalibrasi mikrometer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang cepat sebelum pemeriksaan CMM atau scanner.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan pin NO-GO masuk lubang hingga mengubah bentuk dinding nilon tipis.</p>

  </details>

  <details>
  <summary><h3>C. Antarmuka Inspeksi CMM (Rujukan ke Buku 28)</h3></summary>

  <p><strong>Catatan:</strong> Menentukan fitur kritis GD&amp;T mana yang harus dikirim ke mesin CMM tanpa mengulang teori CMM dari Buku 28.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan daftar fitur CTQ dan referensi datum yang jelas untuk tim metrologi CMM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kirim fitur kerataan datum, kesilindrisan, konsentrisitas, dan posisi lubang ke CMM</li>
    <li>Pastikan suhu komponen telah stabil pada 20 ± 1 °C sebelum pengukuran</li>
    <li>Lampirkan dokumen posisi datum primer, sekunder, dan tersier dari gambar 2D</li>
    <li>Hasil laporan CMM diarsipkan bersama nomor seri komponen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Feature Control Frame GD&amp;T dan daftar CTQ pada gambar teknik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur koordinasi: QA AM menentukan CTQ &amp; batas lulus → tim CMM (Buku 28) menjalankan pengukuran → QA AM memutus status batch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dudukan bearing manifold ber-toleransi posisi 0,05 mm diukur pada CMM menggunakan datum A, B, dan C yang ditetapkan pada TDP. Latihan: ke buku mana detail pemrograman dan pengoperasian CMM dirujuk dalam cabang ini? (Kunci: Buku 28). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh teori pemrograman, probe styling, dan ketidakpastian CMM mendalam milik Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 18 dengan Buku 28 secara bersih tanpa duplikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur komponen langsung sesaat setelah keluar dari oven stress relief yang masih hangat.</p>

  </details>

  <details>
  <summary><h3>D. Pemindaian Optik 3D (Structured Light) dan Peta Warna Deviasi</h3></summary>

  <p><strong>Catatan:</strong> Menangkap ribuan titik permukaan organik secara cepat untuk mendeteksi pelengkungan global.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca color map deviasi hasil perbandingan data scan 3D terhadap model CAD nominal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemindai optik menangkap geometri kompleks bebas sentuhan dalam hitungan menit</li>
    <li>Menghasilkan peta deviasi warna (merah = berlebih/material plus; biru = kurang/material minus)</li>
    <li>Sangat cocok untuk memeriksa lengkungan bracket organik hasil topologi (Buku 17)</li>
    <li>Permukaan mengilap atau bening butuh semprotan bubuk pengurang pantul tipis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deviasi normal permukaan e_n (mm) terhadap CAD referensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan best-fit alignment untuk cek bentuk lokal, dan datum alignment untuk cek kesesuaian posisi rakit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil scan bracket menunjukkan ujung lengan kanan berwarna biru -0,45 mm (melengkung ke bawah di luar toleransi ±0,30 mm). Latihan: jenis penyelarasan (alignment) mana yang harus dipakai untuk memeriksa apakah lubang baut cocok ke rangka? (Kunci: datum alignment). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengolahan algoritma mesh registration lanjutan berada di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan inspeksi bentuk ke kompensasi balik CAD Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memakai best-fit alignment yang dapat menyembunyikan pergeseran datum perakitan.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Kekasaran Permukaan As-Built vs Finished</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kekasaran rata-rata (Ra) dan puncak-ke-lembah (Rz) untuk memastikan kesiapan fungsi dan NDT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan titik pengukuran kekasaran pada bidang upskin, vertikal, dan downskin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekasaran AM bervariasi menurut sudut orientasi: downskin paling kasar, upskin paling halus</li>
    <li>Ukur Ra dan Rz memakai profilometer sentuh atau optik non-kontak</li>
    <li>Kekasaran tinggi menurunkan umur kelelahan dan mengganggu uji NDT penetran/UT</li>
    <li>Cantumkan nilai batas Ra maksimum hanya pada permukaan yang memengaruhi fungsi/aliran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arithmetic Mean Roughness Ra (µm) dan Maximum Height Rz (µm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengukuran tegak lurus arah garis lapisan (across build lines) agar pembacaan konservatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dinding miring 45° logam PBF memiliki Ra 11 µm as-built; setelah blasting dan electropolishing turun menjadi Ra 2,5 µm. Latihan: ke arah mana jarum profilometer sebaiknya digerakkan untuk membaca kekasaran AM secara konservatif? (Kunci: tegak lurus arah garis lapisan). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan sensor interferometri optik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan verifikasi kesiapan permukaan sebelum uji NDT Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur sejajar satu garis lapisan sehingga hasil Ra tampak jauh lebih halus dari kenyataan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pengukuran Densitas Metode Archimedes</h2></summary>

<p><strong>Catatan:</strong> Menguraikan prosedur praktis, kelebihan, dan jebakan sumber galat pengukuran densitas Archimedes pada sampel AM.</p>

  <details>
  <summary><h3>A. Prinsip Kerja dan Prosedur Uji Densitas Archimedes</h3></summary>

  <p><strong>Catatan:</strong> Menghitung massa jenis curah sampel AM dari penimbangan di udara dan di dalam fluida uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan langkah penimbangan kering dan terendam secara berulang dan akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Timbang sampel kering bersih di udara (m_dry)</li>
    <li>Rendam sampel ke dalam air deionisasi/etanol bersuhu terukur lalu catat massa basah (m_wet)</li>
    <li>Pastikan tidak ada gelembung udara menempel pada permukaan kasar sampel</li>
    <li>Gunakan etanol bila sampel sangat kasar karena tegangan permukaannya lebih rendah dari air</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>rho_s = [m_dry / (m_dry - m_wet)] × rho_f; rho_rel = (rho_s / rho_theo) × 100%; P = 100% - rho_rel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Air pada 20 °C memiliki rho_f ≈ 0,9982 g/cm^3; catat suhu fluida setiap sesi pengukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kupon Ti-6Al-4V (rho_theo = 4,43 g/cm^3) ditimbang m_dry = 12,00 g dan m_wet = 9,28 g dalam air (rho_f = 0,998 g/cm^3). Penyelesaian: rho_s = [12,00 / 2,72] × 0,998 = 4,403 g/cm^3 → rho_rel = 99,4% (porositas 0,6%). Latihan: hitung rho_rel bila m_wet = 9,25 g dengan m_dry tetap. (Kunci: 98,3%). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pengujian laboratorium ASTM B962 penuh dirujuk ke rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi uji skrining cepat sebelum analisis CT scan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan gelembung udara halus menempel di sampel hingga densitas terbaca terlalu rendah.</p>

  </details>

  <details>
  <summary><h3>B. Sensitivitas terhadap Densitas Teoritis Paduan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keterbatasan utama Archimedes yang sangat bergantung pada nilai acuan rho_theo.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dampak selisih tipis asumsi densitas teoritis terhadap persen porositas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Riset TCSME 2026 menyoroti sensitivitas tinggi Archimedes terhadap nilai rho_theo material</li>
    <li>Perubahan kecil komposisi kimia antar-lot (misal penguapan elemen volatil) menggeser rho_theo</li>
    <li>Gunakan nilai rho_theo dari lembar data paduan spesifik atau sampel padat referensi HIP</li>
    <li>Jangan mencampur nilai densitas baja tempa lama untuk paduan AM khusus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat porositas Delta_P akibat ketidakpastian densitas teoritis Delta_rho_theo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih 0,05 g/cm^3 pada baja 8,0 g/cm^3 menggeser estimasi porositas sebesar ~0,6 poin persen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika densitas sampel 7,90 g/cm^3 dibandingkan rho_theo = 7,95 g/cm^3 memberi porositas 0,63%, tetapi memakai acuan 8,00 g/cm^3 memberi 1,25% (hampir dua kali lipat). Latihan: mengapa Archimedes pada densitas &gt;99% tetap perlu diverifikasi metalografi/CT? (Kunci: sangat sensitif terhadap ketidakpastian kecil nilai rho_theo dan ukuran gelembung). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan densitas kisi teoritis berbasis difraksi sinar-X di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan kombinasi metode pada Bab 5.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka densitas tabel umum buku lama untuk paduan super baru.</p>

  </details>

  <details>
  <summary><h3>C. Penanganan Sampel Berpori Terbuka (Coating/Infiltrasi)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah cairan masuk ke dalam pori terbuka yang menyebabkan densitas terbaca tinggi palsu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode penyegelan lapisan lilin/pernis tipis untuk sampel BJT atau hijau berpori terbuka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika fluida uji meresap masuk ke pori terbuka, volume terdesak mengecil dan rho_s terbaca palsu tinggi</li>
    <li>Lapisi sampel berpori terbuka dengan lilin tipis atau lapisan kedap air (vacuum oil) terukur massanya</li>
    <li>Koreksi rumus perhitungan dengan memasukkan massa serta volume lapisan penutup</li>
    <li>Hanya gunakan uji rendam langsung untuk sampel berpori tertutup (lazim rho_rel &gt;= 93%)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Massa sampel ber-lapisan m_coat dan massa jenis lilin rho_wax (g/cm^3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_sample = V_total - (m_coat - m_dry) / rho_wax.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sampel BJT berpori terbuka diuji tanpa pelapis menunjukkan 96% palsu, padahal setelah dilapisi lilin densitas sebenarnya hanya 89%. Latihan: apa akibat langsung jika cairan masuk ke pori terbuka saat menimbang m_wet? (Kunci: m_wet menjadi terlalu berat sehingga nilai densitas terbaca tinggi palsu). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas porosimetri merkuri intrusi tekanan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji densitas komponen BJT dari Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Merendam sampel hijau atau berpori terbuka langsung ke dalam air tanpa penyegelan.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Penempatan Kupon Densitas pada Pelat Bangun</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan kupon kecil di zona kritis guna mendeteksi ketidakseragaman energi di seluruh ranjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tata letak 5 kupon densitas standar di pelat bangun PBF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Letakkan kupon di 4 sudut dan 1 titik pusat pelat bangun</li>
    <li>Berikan nomor penanda lokasi unik pada tiap kupon sebelum dipotong</li>
    <li>Perbandingan pusat vs sudut mengungkap masalah fokus lensa atau aliran gas</li>
    <li>Simpan grafik tren densitas per lokasi untuk deteksi dini kerusakan mesin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta sebaran densitas spasial (sudut A, B, C, D, dan pusat O).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas alarm selisih spasial: jika rentang (max - min) antar-kupon &gt;0,5–1,0%, periksa kalibrasi optik/aliran gas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kupon pusat mencapai 99,6% sedangkan kupon sisi outlet gas turun ke 98,1%; pemeriksaan menemukan filter gas kotor mengurangi laju sapuan asap. Latihan: mengapa minimal 5 kupon (4 sudut + pusat) lebih baik daripada 1 kupon di tengah? (Kunci: menangkap variasi spasial fokus laser dan distribusi aliran gas di seluruh pelat). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Penentuan jumlah sampel uji tarik penuh dibahas di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung kendali aliran gas Buku 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh kupon saksi rapat di tengah pelat yang selalu memiliki kondisi optik terbaik.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Cepat Kepatuhan Densitas dan Keterbatasannya</h3></summary>

  <p><strong>Catatan:</strong> Mengetahui secara jujur informasi apa yang diberikan Archimedes dan apa yang tidak dapat dilihatnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dua sampel berdensitas sama 99,5% dapat memiliki umur lelah sangat berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Archimedes hanya memberi angka porositas rata-rata global (bulk porosity)</li>
    <li>Tidak mampu menunjukkan ukuran pori terbesar, bentuk tajam/bulat, maupun lokasi dekat permukaan</li>
    <li>Satu retak lack-of-fusion besar di tepi bisa tak mengubah persen densitas global secara drastis</li>
    <li>Gunakan sebagai alat pantau rutin, namun verifikasi komponen kritis dengan CT scan/metalografi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Porositas rata-rata global versus ukuran cacat kritis maksimum (critical defect size).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah keputusan: Archimedes lolos → lanjut inspeksi lokal (CT/PT/UT) sesuai kelas kekritisan komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sampel A memiliki ratusan pori gas mikro 15 µm (densitas 99,5%) sedangkan sampel B memiliki satu retak 600 µm di tepi (juga 99,5%); sampel B jauh lebih berbahaya untuk beban lelah. Latihan: sebutkan satu kelemahan mendasar metode Archimedes dibanding X-Ray CT. (Kunci: tidak bisa mengetahui bentuk, lokasi, maupun ukuran pori tunggal terbesar). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Model prediksi umur lelah berbasis statistik nilai ekstrem berada di rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung menuju X-Ray CT scan pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui rilis komponen dirgantara kritis hanya berdasarkan angka Archimedes 99,5%.</p>

  </details>

  <details>
  <summary><h3>F. Kalibrasi Timbangan dan Kontrol Suhu Fluida Uji</h3></summary>

  <p><strong>Catatan:</strong> Memastikan ketelitian pembacaan densitas Archimedes tidak terganggu oleh hanyutan timbangan atau perubahan suhu air.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh perubahan suhu fluida terhadap densitas air acuan rho_f.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lakukan pengecekan bobot standar (check weight) sebelum setiap sesi uji densitas</li>
    <li>Ukur suhu air deionisasi atau etanol menggunakan termometer terkalibrasi</li>
    <li>Lindungi timbangan dari angin AC menggunakan penutup kaca (draft shield)</li>
    <li>Catat suhu aktual fluida di lembar kerja untuk koreksi otomatis rho_f</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian timbangan analitik (0,1 mg atau 0,001 g) dan suhu fluida T_f (°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel densitas air baku terhadap suhu (misal 20 °C = 0,9982 g/cm^3; 25 °C = 0,9970 g/cm^3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengabaikan kenaikan suhu air dari 20 °C ke 25 °C menggeser densitas terhitung baja 8,00 g/cm^3 sekitar 0,010 g/cm^3. Latihan: komponen pelindung apa di timbangan analitik yang mencegah gangguan angin ruangan? (Kunci: penutup kaca / draft shield). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026)).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur kalibrasi ISO/IEC 17025 timbangan laboratorium dirujuk ke lab terakreditasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur pengujian densitas Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menimbang kupon kecil dengan kipas pendingin ruangan langsung mengarah ke meja timbangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Inspeksi Porositas Volumetrik dengan X-Ray CT Scan</h2></summary>

<p><strong>Catatan:</strong> Mengulas cara kerja tomografi sinar-X terkomputasi, resolusi voxel, artefak citra, serta perbandingan terhadap Archimedes dan SEM.</p>

  <details>
  <summary><h3>A. Prinsip Kerja X-Ray Computed Tomography (CT) untuk AM</h3></summary>

  <p><strong>Catatan:</strong> Memetakan posisi, volume, dan bentuk seluruh pori internal dalam tiga dimensi tanpa merusak komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alur akuisisi proyeksi 2D hingga rekonstruksi model 3D volumetrik pada X-Ray CT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sampel berputar 360° di antara sumber sinar-X dan detektor panel datar</li>
    <li>Ratusan hingga ribuan citra radiografi 2D direkonstruksi menjadi volume 3D berbasis voxel</li>
    <li>Perbedaan serapan sinar-X memisahkan logam padat dari rongga udara (pori/serbuk terjebak)</li>
    <li>Mampu mengukur sekaligus geometri internal tersembunyi (saluran pendingin/kisi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Voxel adalah piksel 3D; ukuran voxel v_ct (µm) menentukan batas deteksi cacat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Resolusi voxel pendekatan: v_ct ≈ D_obj / N_pix (dengan D_obj diameter objek maksimum dan N_pix lebar piksel detektor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen titanium berdiameter 30 mm dipindai pada detektor 2.000 piksel menghasilkan v_ct = 15 µm. Latihan: hitung v_ct jika diameter objek membesar menjadi 80 mm dengan detektor sama. (Kunci: 40 µm). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika tabung sinar-X berenergi MeV secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterbatasan Archimedes dari Bab 4.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memindai komponen baja tebal berukuran besar dengan harapan mendeteksi pori 10 µm.</p>

  </details>

  <details>
  <summary><h3>B. Batas Resolusi Voxel dan Ukuran Cacat Terdeteksi Minimum</h3></summary>

  <p><strong>Catatan:</strong> Menghindari klaim keliru bahwa tidak adanya indikasi di CT berarti nihil cacat mikro.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas ukuran cacat minimum yang dapat dipercaya berdasarkan ukuran voxel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu cacat butuh minimal 2–3 voxel di tiap sumbu agar dapat dibedakan dari noise citra</li>
    <li>Riset TCSME 2026 menegaskan keterbatasan µCT terhadap pori di bawah batas resolusi voxel</li>
    <li>Komponen besar memaksa perbesaran jarak sehingga ukuran voxel ikut membesar (resolusi turun)</li>
    <li>Gunakan pemindaian lokal (ROI scan) atau potong sampel kupon bila butuh resolusi super tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas deteksi cacat andal d_det ≈ 3 × v_ct (µm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu laporkan nilai ukuran voxel yang dipakai di dalam setiap laporan inspeksi CT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila laporan CT memakai v_ct = 25 µm, batas deteksi andal berada pada sekitar d_det = 75 µm; pori berukuran 20 µm tidak akan terlihat jelas. Latihan: berapa ukuran voxel maksimum yang dibutuhkan untuk mendeteksi cacat kritis 90 µm secara andal? (Kunci: &lt;= 30 µm). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma segmentasi otomatis berbasis pembelajaran mesin tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: Trans. Can. Soc. Mech. Eng. (2026)). Menjadi syarat penulisan acceptance criteria porositas Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima laporan CT bertuliskan '0 pori' tanpa memeriksa berapa ukuran voxel pemindaiannya.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali Artefak Citra CT: Beam Hardening dan Scattering</h3></summary>

  <p><strong>Catatan:</strong> Mencegah salah tafsir antara bayangan artefak rekonstruksi dan cacat porositas asli.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga artefak umum pada CT scan logam berdensitas tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beam hardening: tepi luar komponen tampak lebih terang sedangkan bagian dalam tampak gelap palsu</li>
    <li>Streak artifact: garis gelap/terang memancar dari sudut tajam atau ketebalan logam tak seragam</li>
    <li>Ring artifact: pola cincin melingkar akibat piksel detektor cacat</li>
    <li>Mitigasi: gunakan filter tembaga/timah, tegangan kV sesuai, dan kalibrasi detektor rutin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Artefak rekonstruksi adalah gangguan visual citra yang bukan cacat fisik sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek ulang indikasi mencurigakan pada sudut rotasi berbeda atau irisan ortogonal (XY, XZ, YZ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bayangan gelap di sudut pertemuan dua dinding tebal logam semula diduga kurang fusi, namun pemeriksaan filter dan irisan lain membuktikannya sebagai streak artifact. Latihan: mengapa objek logam padat tebal rentan mengalami beam hardening? (Kunci: sinar-X berenergi rendah terserap lebih dulu di tepi luar dibanding energi tinggi). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Rekonstruksi koreksi artefak perangkat lunak vendor berada di luar lingkup bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menekan risiko false reject pada inspeksi Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menolak komponen mahal akibat pola garis artefak tanpa verifikasi inspektor terlatih.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Distribusi Pori, Sferisitas, dan Posisi Kritis</h3></summary>

  <p><strong>Catatan:</strong> Mengekstrak metrik bentuk dan jarak ke permukaan dari data 3D CT untuk evaluasi kelelahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan indikasi pori bulat aman dari cacat datar tajam di dekat permukaan beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter keluaran utama: diameter ekuivalen, volume pori, sferisitas, dan jarak ke dinding luar</li>
    <li>Cacat pipih tajam (sferisitas rendah &lt;0,5) berisiko jauh lebih tinggi dari pori bulat</li>
    <li>Pori dekat permukaan (subsurface) jauh lebih berbahaya daripada pori jauh di dalam inti</li>
    <li>Ekspor daftar cacat terbesar (top-10 defects) untuk peninjauan rekayasa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sferisitas S_p = [pi^(1/3) × (6V)^(2/3)] / A_s (bernilai 1,0 untuk bola sempurna).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dua filter: S_p &lt; 0,5 (cek potensi lack-of-fusion) dan jarak ke tepi &lt; 1 mm (subsurface kritis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 1.200 pori yang terdeteksi CT, 1.198 berbentuk bulat kecil di dalam inti (S_p &gt; 0,8), tetapi 2 cacat pipih S_p = 0,32 terletak 0,4 mm dari permukaan sehingga komponen ditolak. Latihan: cacat mana lebih berisiko bagi beban tarik siklis: pori bulat di tengah atau pori pipih di dekat permukaan? (Kunci: pori pipih di dekat permukaan). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi FEA berbasis mesh cacat CT langsung tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke kriteria penerimaan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa angka persen porositas total CT tanpa mengaudit sferisitas dan lokasi cacat terbesar.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Terpadu: Archimedes vs X-Ray CT vs SEM/Metalografi</h3></summary>

  <p><strong>Catatan:</strong> Memilih kombinasi metode paling efisien biaya untuk uji rutin seri dan validasi kualifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keunggulan dan keterbatasan ketiga metode ukur porositas menurut riset TCSME 2026.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Archimedes: cepat, murah, non-destruktif, namun sensitif terhadap rho_theo dan tak melihat lokasi/bentuk</li>
    <li>X-Ray CT: non-destruktif 3D penuh, melihat bentuk &amp; lokasi, tetapi mahal dan dibatasi voxel/ukuran logam</li>
    <li>SEM/Metalografi optik: resolusi sub-mikrometer terbaik, tetapi merusak sampel dan hanya memotret bidang 2D</li>
    <li>Strategi cerdas: gabungkan Archimedes rutin + metalografi saat OQ + CT untuk komponen kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga dimensi perbandingan: Destruktif/Non-Destruktif, Resolusi, dan Biaya per Sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih Archimedes untuk monitoring batch harian, CT untuk kualifikasi/kritis, dan SEM untuk investigasi akar masalah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini produksi menjalankan 100% Archimedes pada kupon batch dan 10% CT scan pada komponen dirgantara kritis; jika muncul anomali, sampel dibelah untuk evaluasi SEM. Latihan: metode mana yang memberi resolusi sub-mikrometer tertinggi tetapi bersifat destruktif dan 2D? (Kunci: SEM / metalografi optik). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail teknik preparasi SEM lanjutan berada di rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian porositas menuju uji tak rusak permukaan/volumetrik lain Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan CT scan 100% pada suku cadang non-kritis murah sehingga biaya inspeksi melebihi harga cetak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Metode Uji Tak Rusak (NDT) Lain untuk AM</h2></summary>

<p><strong>Catatan:</strong> Mengulas penerapan praktis Dye Penetrant (PT), Ultrasonic (UT), Radiography (RT), dan Eddy Current pada komponen AM.</p>

  <details>
  <summary><h3>A. Dye Penetrant Testing (PT) untuk Retak Permukaan Terbuka</h3></summary>

  <p><strong>Catatan:</strong> Mendeteksi retak halus, delaminasi tepi, dan porositas yang tembus ke permukaan komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan syarat kekasaran permukaan agar uji PT tidak memunculkan banyak indikasi palsu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PT efektif, murah, dan dapat dilakukan pada logam non-magnetik (Al, Ti, Inconel, SS316L)</li>
    <li>Hanya mendeteksi cacat yang terbuka ke permukaan luar</li>
    <li>Permukaan as-built kasar memerangkap cairan penetran sehingga menimbulkan latar belakang merah palsu</li>
    <li>Lakukan blasting/machining/electropolishing terkendali sebelum pengujian PT</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikasi linear (retak) vs indikasi bulat (pori permukaan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan wajib: bersihkan → oles penetran → waktu dwell → hapus berlebih → oles developer → inspeksi cahaya UV/putih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbaikan cladding poros katup dihaluskan dengan bubut terlebih dahulu sebelum uji PT guna memastikan bebas retak batas las. Latihan: mengapa uji PT sulit ditafsirkan langsung pada dinding logam PBF kasar as-built? (Kunci: cairan penetran tersangkut di lembah kekasaran permukaan sehingga memicu indikasi palsu). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications; ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikasi resmi personel NDT (ISO 9712 / ASNT) berada pada lembaga sertifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji porositas internal Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sikat kawat kasar sebelum PT yang justru menutup mulut retak tipis.</p>

  </details>

  <details>
  <summary><h3>B. Ultrasonic Testing (UT) untuk Komponen Tebal dan Delaminasi</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa bagian dalam blok logam tebal yang sulit ditembus oleh X-Ray CT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelayakan UT berdasarkan geometri dinding dan kekasaran kontak transduser.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>UT memancarkan gelombang bunyi frekuensi tinggi untuk mendeteksi pantulan dari bidang delaminasi</li>
    <li>Sangat cocok untuk komponen DED/WAAM berdinding tebal datar yang telah dimesin rata</li>
    <li>Kurang cocok untuk permukaan sangat kasar atau geometri kisi organik rumit</li>
    <li>Phased array UT (PAUT) meningkatkan cakupan pemindaian bidang las besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Refleksi gema belakang (back-wall echo) dan indikasi pantulan cacat internal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan couplant (gel/air) merata pada permukaan yang cukup halus agar energi bunyi masuk penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dinding struktural WAAM setebal 30 mm diratakan mesin milling lalu dipindai PAUT untuk memastikan tidak ada delaminasi antar-lapisan. Latihan: cacat AM apa yang paling mudah memantulkan gelombang UT tegak lurus permukaan? (Kunci: delaminasi datar sejajar permukaan/antar-lapisan). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain transduser piezoelektrik UT tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi komponen DED besar Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memindai UT langsung di atas permukaan WAAM bergelombang tanpa pemesinan rata.</p>

  </details>

  <details>
  <summary><h3>C. Radiography Testing (RT) 2D sebagai Alternatif Cepat CT</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan foto sinar-X 2D untuk menyaring cacat besar pada batch produksi sedang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kecepatan biaya RT 2D terhadap keterbatasan tumpang tindih bayangan proyeksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>RT lebih cepat dan jauh lebih murah dibanding CT scan 3D</li>
    <li>Cocok untuk memeriksa sumbatan saluran dalam atau pori gas besar</li>
    <li>Kelemahan: tidak menunjukkan kedalaman posisi cacat secara 3D kecuali dipotret multi-sudut</li>
    <li>Membutuhkan proteksi ruang radiasi sinar-X berizin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator kualitas citra (Image Quality Indicator / IQI) untuk verifikasi kontras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan wire/hole IQI di tiap eksposur film/detektor agar sensitivitas foto tervalidasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengecekan 100 unit saluran pendingin sederhana cukup memakai RT 2D guna memastikan bebas serbuk menyumbat di tikungan. Latihan: keterbatasan utama apa yang membedakan RT 2D dari CT scan 3D? (Kunci: proyeksi 2D menumpuk seluruh ketebalan sehingga kedalaman pasti cacat tidak langsung terbaca). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Kalkulasi perisai radiasi ruang RT mengikuti regulasi keselamatan nuklir/radiasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi opsi ekonomis di bawah CT scan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penempatan IQI sehingga ketajaman foto RT tidak bisa diaudit.</p>

  </details>

  <details>
  <summary><h3>D. Inspeksi Boroskop dan Uji Aliran untuk Saluran Internal</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi kebersihan serta kebebasan sumbatan pada saluran pendingin atau ducting rumit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan kombinasi pemeriksaan visual endoskopi dan uji aliran udara/fluida.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Boroskop serat optik kecil masuk langsung ke tikungan saluran yang tak terjangkau mata</li>
    <li>Uji aliran (air/air flow check) memastikan penurunan tekanan sesuai rentang nominal</li>
    <li>Cek keberadaan butiran serbuk lepas dengan saringan di ujung keluaran</li>
    <li>Wajib dijalankan pada seluruh manifold pendingin konformal dan penukar kalor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan tekanan delta_P (kPa) pada laju debit uji Q_test (L/menit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahan komponen apabila delta_P terukur jauh melampaui nilai desain (indikasi sumbatan serbuk).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah manifold pendingin menunjukkan delta_P 45% lebih tinggi dari simulasi; pemeriksaan boroskop menemukan gumpalan serbuk tertahan di tikungan sempit. Latihan: metode sederhana non-radiasi apa yang efektif memverifikasi tak ada sumbatan dalam saluran? (Kunci: uji aliran / pressure drop plus boroskop). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan dinamika fluida CFD rinci berada pada rumpun Mekanika Fluida.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti rancangan saluran internal Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim penukar kalor cetak 3D ke pelanggan tanpa pernah mengalirkan fluida uji.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Pemilihan Metode NDT Sesuai Bentuk dan Material</h3></summary>

  <p><strong>Catatan:</strong> Merangkum panduan praktis memilih satu atau gabungan metode NDT paling ekonomis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kombinasi NDT tepat untuk tiga skenario komponen AM nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen PBF kritis dirgantara: PT (luar) + CT (dalam)</li>
    <li>Komponen DED tebal rata: PT (luar) + PAUT (dalam)</li>
    <li>Manifold polimer seri: uji tekanan/bocor + boroskop</li>
    <li>Seluruh inspektor NDT harus berkualifikasi sesuai standar industri terkait</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi NDT komplementer (surface + volumetric).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tentukan metode NDT sejak tahap desain TDP (Buku 17) agar akses alat terjamin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: braket titanium tipis kritis dipasangkan PT untuk retak permukaan dan CT untuk cacat subsurface. Latihan: kombinasi NDT mana yang paling tepat untuk balok DED baja tebal yang telah dimesin rata? (Kunci: PT untuk permukaan dan UT/PAUT untuk internal). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications; ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan spesifikasi kontrak pelanggan khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian NDT menuju uji mekanik pengantar Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan uji UT pada struktur kisi gyroid penuh yang memantulkan gelombang ke segala arah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Uji Tarik Pengantar dan Kupon Saksi (Witness Coupon)</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan peran kupon saksi untuk memantau kekuatan batch produksi secara rutin dengan merujuk pengujian lab penuh ke rumpun Pengujian Material.</p>

  <details>
  <summary><h3>A. Fungsi Kupon Saksi dalam Produksi AM</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan sifat mekanik sampel uji dengan kondisi proses nyata komponen utama di pelat sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan posisi dan orientasi cetak kupon saksi agar mewakili komponen produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kupon saksi (witness coupon) dicetak bersamaan di dalam build box yang sama</li>
    <li>Mencerminkan riwayat gas, laser, dan lot serbuk yang dialami komponen asli</li>
    <li>Wajib disertakan dalam arah XY (datar) dan Z (tegak) untuk memantau anisotropi</li>
    <li>Kupon juga dapat diikutkan ke dalam siklus perlakuan panas yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Co-built test artifact (istilah resmi ISO/ASTM 52920:2023).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jarak kupon cukup aman dari zona semburan asap atau tepi paling panas pelat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap build logam seri menyertakan 3 batang uji tarik vertikal (Z) dan 3 datar (XY) yang ikut di-stress relief sebelum diuji. Latihan: istilah apa yang digunakan ISO/ASTM 52920:2023 untuk kupon uji yang dicetak bersamaan dengan komponen? (Kunci: co-built test artifact). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian material laboratorium lengkap (fatigue, creep, fracture toughness) milik rumpun Pengujian Material dan Analisis Kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung kendali batch pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji kupon saksi tanpa mengikutsertakannya dalam proses perlakuan panas yang dijalani komponen asli.</p>

  </details>

  <details>
  <summary><h3>B. Membaca Kurva Tegangan-Regangan Dasar: YS, UTS, dan Elongasi</h3></summary>

  <p><strong>Catatan:</strong> Memahami tiga indikator paling utama dalam laporan uji tarik rutin komponen AM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung regangan dan menilai apakah hasil uji memenuhi ambang minimum spesifikasi material.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Yield Strength (sigma_y, offset 0,2%): batas awal deformasi plastis permanen</li>
    <li>Ultimate Tensile Strength (UTS): tegangan maksimum sebelum patah/necking</li>
    <li>Elongation at Break (A, %): indikator keuletan; sangat peka terhadap porositas atau oksidasi</li>
    <li>Penurunan elongasi drastis sering menjadi sinyal pertama cacat kurang fusi atau kontaminasi gas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan sigma = F / A_0 (MPa); regangan epsilon = delta_L / L_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek ketiga nilai (YS, UTS, A%) terhadap batas minimum standar paduan; jangan hanya melihat UTS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spesimen SS316L (A_0 = 50 mm^2) mulai luluh di 18 kN dan mencapai beban puncak 28 kN → sigma_y = 360 MPa; UTS = 560 MPa. Latihan: hitung tegangan puncak jika A_0 = 40 mm^2 dan beban puncak 22 kN. (Kunci: 550 MPa). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail kalibrasi ekstensometer dan hukum konstitutif plastisitas milik rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan angka verifikasi untuk kriteria penerimaan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Meluluskan batch hanya karena UTS tinggi padahal elongasi jatuh ke 2% (sangat getas).</p>

  </details>

  <details>
  <summary><h3>C. Memantau Anisotropi Sifat Mekanik (XY vs Z)</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi selisih kekuatan antar-arah cetak untuk memverifikasi keutuhan ikatan antar-lapisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase derajat anisotropi dari pasangan data uji XY dan Z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ikatan antar-lapisan yang baik menghasilkan selisih kekuatan XY vs Z yang kecil</li>
    <li>Anisotropi ekstrem pada elongasi Z menandakan kurang fusi atau oksidasi di batas lapisan</li>
    <li>Bandingkan tren anisotropi antar-batch sebagai indikator awal degradasi proses</li>
    <li>Catat apakah sampel telah di-HIP atau di-annealing sebelum uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derajat anisotropi kekuatan An = |UTS_XY - UTS_Z| / UTS_XY × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target ideal produksi teroptimasi: An &lt;= 5–10% pada kekuatan tarik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batch pertama mencatat UTS_XY = 580 MPa dan UTS_Z = 545 MPa (An = 6,0%). Batch kedua turun ke UTS_Z = 470 MPa (An = 19,0%) → indikasi cacat antar-lapisan. Latihan: hitung An bila UTS_XY = 500 MPa dan UTS_Z = 460 MPa. (Kunci: 8,0%). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori tekstur kristalografis EBSD penuh dirujuk ke rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas aktual ke asumsi desain orientasi Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak kupon saksi hanya mendatar XY sehingga kelemahan sumbu Z tidak pernah terdeteksi.</p>

  </details>

  <details>
  <summary><h3>D. Uji Kekerasan (Rockwell/Vickers) sebagai Skrining Cepat</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa konsistensi perlakuan panas dan keseragaman lapisan secara cepat tanpa menghancurkan komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan uji kekerasan sebagai verifikasi cepat pasca-perlakuan panas aging/tempering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kekerasan jauh lebih murah dan cepat dibanding pemotongan batang tarik</li>
    <li>Memverifikasi apakah siklus aging (misal 17-4PH H900 atau AlSi10Mg T6) berjalan benar</li>
    <li>Perubahan kekerasan tak normal menandakan salah suhu tungku atau salah material</li>
    <li>Korelasi kekerasan-ke-UTS hanya bersifat pendekatan kasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala Rockwell C (HRC) untuk baja keras; Vickers (HV) untuk mikro/cladding; Shore A/D untuk polimer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil minimal 3–5 titik indentasi pada lokasi berbeda untuk mendapatkan rata-rata representatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen baja 17-4PH pasca-aging H900 harus berada di kisaran 40–44 HRC; hasil terukur 28 HRC mengungkap siklus oven gagal mencapai suhu target. Latihan: skala kekerasan apa yang umum dipakai untuk menguji polimer kaku seperti PA12 MJF? (Kunci: Shore D). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori indentasi plastis dan mikro-kekerasan Nanoindentation berada di rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi post-processing termal.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan uji kekerasan hanya satu titik tepat di atas pori permukaan atau tepi tajam.</p>

  </details>

  <details>
  <summary><h3>E. Kapan Merujuk ke Pengujian Laboratorium Material Penuh</h3></summary>

  <p><strong>Catatan:</strong> Menentukan batas kapan kupon saksi rutin sudah tak memadai dan butuh pengujian terakreditasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi skenario yang wajib dikirim ke laboratorium Pengujian Material independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kualifikasi material baru atau pemasok serbuk baru (karakterisasi penuh)</li>
    <li>Aplikasi keselamatan jiwa (implan medis, dirgantara, komponen bertekanan tinggi)</li>
    <li>Investigasi kegagalan lapangan (fraktografi SEM, analisis kimia LECO)</li>
    <li>Uji kelelahan (fatigue S-N) dan ketangguhan retak (K_IC)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan laboratorium terakreditasi ISO/IEC 17025.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hasil lab penuh untuk membentuk nilai baseline; gunakan kupon saksi rutin untuk memantau kestabilan seri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika perusahaan mengadopsi paduan baru, 100% pengujian S-N dan analisis gas dikirim ke lab terakreditasi sebelum beralih ke kupon saksi rutin. Latihan: sebutkan dua jenis uji lanjut yang dirujuk ke rumpun Pengujian Material penuh. (Kunci: uji fatigue S-N dan fraktografi SEM / uji kimia penuh). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas cakupan Buku 18 terhadap laboratorium material.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian uji mekanik pengantar menuju kriteria penerimaan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kupon saksi tunggal sederhana sebagai pengganti uji kelelahan S-N dirgantara.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kriteria Penerimaan (Acceptance Criteria) dan Kelas Mutu</h2></summary>

<p><strong>Catatan:</strong> Merumuskan batas lulus/tolak terukur untuk dimensi, porositas, cacat permukaan, dan sifat mekanik berdasarkan kekritisan fungsi.</p>

  <details>
  <summary><h3>A. Pengelompokan Kelas Kekritisan Komponen AM</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan ketatnya inspeksi dan biaya mutu dengan dampak kegagalan komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi komponen menjadi Kelas A (kritis), Kelas B (penting), dan Kelas C (umum).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelas A (kritis): kegagalan mengancam keselamatan jiwa/sistem utama (inspeksi 100% CT/PT + kupon)</li>
    <li>Kelas B (penting): kegagalan menurunkan performa atau memicu downtime (sampling NDT + kupon batch)</li>
    <li>Kelas C (umum/non-struktural): kegagalan hanya estetik/ringan (inspeksi visual + dimensi dasar)</li>
    <li>Klasifikasi ditetapkan bersama tim desain dan QA sejak awal TDP</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kekritisan desain (Criticality Class A/B/C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasikan anggaran inspeksi terbesar ke Kelas A agar biaya total mutu tetap proporsional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: braket sayap pesawat masuk Kelas A (wajib CT + kupon tarik), sedangkan cover pelindung tombol masuk Kelas C (cukup visual dan kaliper). Latihan: mengapa seluruh komponen AM tidak sebaiknya dipaksa masuk ke Kelas A? (Kunci: biaya dan waktu inspeksi melambung tinggi tanpa manfaat keselamatan sepadan). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications; ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan klasifikasi resmi regulasi dirgantara NASA/FAA.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung penetapan sampling Bab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mencantumkan kelas kekritisan pada kontrak pesanan sehingga vendor menebak sendiri standar inspeksinya.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan Ambang Batas Porositas dan Ukuran Cacat Maksimum</h3></summary>

  <p><strong>Catatan:</strong> Mengubah batas kualitatif 'bebas pori' menjadi angka terukur yang dapat diaudit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan kriteria penerimaan porositas total, ukuran pori tunggal, dan jarak antar-pori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari kalimat samar seperti 'bebas cacat' yang mustahil diverifikasi secara fisik</li>
    <li>Tetapkan 3 parameter: porositas total maksimum (%), diameter pori terbesar (µm), dan syarat jarak ke permukaan</li>
    <li>Sesuaikan ambang batas dengan resolusi voxel CT yang dipakai</li>
    <li>Cantumkan juga batas khusus cacat berbentuk tajam (lack-of-fusion)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga metrik lulus: P_tot &lt;= P_max, d_max &lt;= d_izin, dan sferisitas S_p &gt;= S_min.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: bila dua pori berjarak lebih kecil dari diameter pori terbesarnya, perlakukan sebagai satu gugus cacat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen Kelas B menetapkan P_tot &lt;= 0,5%, d_max &lt;= 300 µm, dan tidak ada cacat S_p &lt; 0,5 dalam jarak 1 mm dari permukaan. Latihan: mengapa kalimat 'komponen harus 100% bebas pori' tidak operasional dalam kontrak QA? (Kunci: tidak ada alat uji tak rusak yang beresolusi tak terbatas untuk membuktikan nol mutlak). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications; Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai ambang pasti mengikuti desain beban dan kode produk masing-masing.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: ISO/ASTM 52904:2024). Menghubungkan data CT Bab 5 ke keputusan lulus/tolak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kriteria '0 porositas' tanpa menyebut metode uji maupun batas resolusi deteksi.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria Penerimaan Dimensi, Kerataan, dan Permukaan</h3></summary>

  <p><strong>Catatan:</strong> Menyelaraskan toleransi gambar dengan kemampuan alami proses AM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel kriteria lulus dimensi as-built versus pasca-CNC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pisahkan tabel toleransi fitur as-built dari fitur pasca-pemesinan CNC</li>
    <li>Gunakan standar AM (bukan ISO 2768 logam) untuk bidang as-built</li>
    <li>Tetapkan batas Ra maksimum hanya di permukaan segel, bantalan, atau saluran fluida</li>
    <li>Tentukan apakah inspeksi berlaku sebelum atau sesudah vapor smoothing/blasting</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas spesifikasi atas (USL) dan bawah (LSL) untuk setiap fitur CTQ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap parameter harus memiliki metode ukur resmi yang disepakati (misal CMM atau pin gauge).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dudukan bearing ditetapkan 30,000 +0,021/-0,000 mm (as-machined, CMM), sedangkan dinding luar ditetapkan ±0,30 mm (as-built, kaliper/scanner). Latihan: informasi status finishing apa yang wajib tertulis agar tak terjadi sengketa inspeksi? (Kunci: as-built/as-printed atau as-finished/as-machined). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Simbol GD&amp;T rinci dibahas pada cabang gambar teknik/Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti kontrol dimensi Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur batas toleransi as-built dan pasca-CNC dalam satu catatan umum tanpa pembeda.</p>

  </details>

  <details>
  <summary><h3>D. Rencana Pengambilan Sampel (100% vs Batch Sampling AQL)</h3></summary>

  <p><strong>Catatan:</strong> Menentukan frekuensi pengujian yang realistis untuk prototipe, batch pilot, dan produksi seri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih strategi inspeksi 100%, batch sampling, atau AQL sesuai kematangan proses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilot run (batch 1–3): wajib inspeksi ketat (sering 100% dimensi CTQ + kupon)</li>
    <li>Produksi seri stabil (Cpk &gt;= 1,33): boleh beralih ke sampling berkala AQL</li>
    <li>Komponen Kelas A kritis keselamatan tetap menuntut inspeksi NDT 100%</li>
    <li>Kembalikan ke inspeksi ketat jika terjadi kegagalan berulang atau pergantian parameter</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Acceptable Quality Limit (AQL) dan ukuran sampel n dari ukuran lot N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan peralihan (switching rules): normal → ketat saat ditolak → longgar setelah beberapa lot berturut-turut lulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batch seri 500 bracket Kelas C memakai inspeksi dimensi penuh pada 32 sampel (AQL umum); jika ditemukan cacat melebihi batas tolak, seluruh 500 unit diperiksa ulang. Latihan: kapan inspeksi 100% wajib dipertahankan meski proses sudah berjalan seri lama? (Kunci: untuk komponen Kelas A kritis keselamatan). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel penuh ANSI/ASQ Z1.4 berada di rumpun Pengendalian Mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas proses Bab 12 ke beban kerja QA.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan sampling kecil pada pilot run pertama sebelum kestabilan proses terbukti.</p>

  </details>

  <details>
  <summary><h3>E. Alur Keputusan Lulus, Perbaikan (Rework), Konsesi, dan Tolak</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kewenangan keputusan yang jelas ketika ditemukan penyimpangan dari kriteria penerimaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tindakan Use-As-Is (konsesi), Rework, dan Scrap pada Material Review Board (MRB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lulus (Pass): memenuhi 100% kriteria penerimaan yang disepakati</li>
    <li>Rework: dapat diperbaiki ulang (misal poles atau bubut ulang) hingga memenuhi spesifikasi penuh</li>
    <li>Use-As-Is (Konsesi): sedikit menyimpang tetapi secara teknis masih aman — wajib persetujuan tertulis pelanggan</li>
    <li>Scrap: gagal kritis keselamatan atau tak dapat diperbaiki — wajib dimusnahkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Material Review Board (MRB) terdiri dari wakil Desain, QA, dan Produksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menyembunyikan rework atau konsesi; seluruh keputusan dicatat di rekam digital batch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dinding luar braket Kelas B berdeviasi +0,38 mm (batas ±0,30 mm) tanpa mengganggu ruang rakit; MRB menerbitkan permohonan konsesi tertulis kepada pelanggan sebelum dikirim. Latihan: siapa yang wajib menyetujui keputusan Use-As-Is pada komponen yang sedikit meleset dari spesifikasi? (Kunci: tim MRB dan persetujuan tertulis pelanggan). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek hukum jaminan garansi produk berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok kriteria penerimaan menuju kegagalan lapisan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Meloloskan barang di luar spesifikasi secara diam-diam tanpa persetujuan konsesi resmi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kegagalan Lapisan (Delaminasi), Retak, dan Mitigasinya</h2></summary>

<p><strong>Catatan:</strong> Membedah akar penyebab delaminasi antar-lapisan, kurang fusi, retak termal, dan langkah pencegahan praktis di mesin.</p>

  <details>
  <summary><h3>A. Mekanisme Terjadinya Delaminasi pada Logam dan Polimer</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana tegangan tarik vertikal sisa merobek ikatan lemah antar-lapisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penyebab fisik delaminasi pada PBF logam dibanding FDM/polimer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada PBF logam: kombinasi kurang fusi, oksidasi tipis antar-lapis, dan tegangan sisa tarik memicu robekan tepi</li>
    <li>Pada FDM/polimer: pendinginan udara terlalu cepat (draft) membuat lapisan atas menyusut dan mengelupas dari lapisan bawah</li>
    <li>Delaminasi sering dimulai dari sudut tajam eksternal tempat tegangan terkonsentrasi</li>
    <li>Pemulihan komponen yang telah terdelaminasi hampir mustahil (langsung scrap)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan tarik sisa normal sigma_zz (MPa) terhadap kuat ikat antar-lapisan sigma_bond.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi rawan delaminasi: sigma_zz &gt; sigma_bond.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sudut pelat baja PBF terlepas dari support dan melengkung ke atas saat dicetak karena tegangan termal melampaui kekuatan ikat gigi support. Latihan: di lokasi geometris mana delaminasi paling sering dimulai? (Kunci: sudut tajam eksternal atau area ujung panjang yang tak terjangkar). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Model mekanika perpatahan antarmuka transien berada di rumpun Simulasi Proses AM.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan cacat fisik langsung ke panduan orientasi Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah daya laser terus menerus saat delaminasi akibat aliran gas buruk tanpa membersihkan filter.</p>

  </details>

  <details>
  <summary><h3>B. Diagnosis Kurang Fusi (Lack of Fusion) dan Keyhole</h3></summary>

  <p><strong>Catatan:</strong> Memetakan dua ekstrem energi cetak yang sama-sama merusak keutuhan lapisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ciri visual mikroskop lack-of-fusion (energi kurang) versus keyhole (energi berlebih).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lack of fusion: energi terlalu rendah → kolam leleh dangkal gagal menyambung lapisan bawah; bentuk cacat tak beraturan/tajam</li>
    <li>Keyhole: energi terlalu tinggi → uap logam membentuk rongga dalam lalu runtuh memerangkap gelembung gas bulat dalam</li>
    <li>Pengendalian dilakukan melalui pemetaan jendela parameter (process window)</li>
    <li>Pantau juga perubahan fokus optik dan ketebalan lapisan serbuk aktual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Volumetric Energy Density (VED) E_v = P / (v × h × t) (J/mm^3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga kombinasi P, v, h, dan t berada tepat di pusat jendela proses (menghindari zona terlalu dingin dan terlalu panas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penurunan daya laser akibat lensa kotor membuat E_v turun di bawah ambang aman sehingga memicu cacat kurang fusi memanjang berisi serbuk belum meleleh. Latihan: cacat apa yang umumnya muncul akibat energi laser terlalu tinggi? (Kunci: porositas keyhole / penguapan logam). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi jendela parameter spesifik tiap paduan logam dibahas di Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan penyebab bentuk pori pada analisis CT Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menaikkan daya laser tanpa memeriksa jarak hatch spacing dan kecepatan scan.</p>

  </details>

  <details>
  <summary><h3>C. Mitigasi Delaminasi Melalui Strategi Thermal &amp; Support</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan perbaikan parameter dan penyangga untuk menekan tegangan tarik di ujung komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kombinasi mitigasi efektif untuk menghentikan terulangnya delaminasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan pemanasan awal pelat dasar (preheating) guna menurunkan gradien termal</li>
    <li>Perkuat penyangga di sudut terluar dan beri fillet/chamfer pereda tegangan</li>
    <li>Lakukan stress relief sebelum melepas komponen dari pelat dasar</li>
    <li>Pada FDM, tutup ruang cetak (enclosure) dan turunkan kipas pendingin pada lapisan awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gradien suhu delta_T = T_melt - T_bed (°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menaikkan T_bed memperkecil delta_T sehingga tegangan sisa termal ikut turun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan suhu pelat dasar PBF dari 80 °C ke 180 °C dan memperkuat support tepi menghentikan delaminasi pada bracket titanium panjang 160 mm. Latihan: sebutkan dua langkah pencegahan delaminasi pada sisi proses (mesin). (Kunci: pemanasan awal pelat dasar dan pemastian kemurnian gas/lensa optik). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan elemen pemanas internal pelat dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan desain pengendali distorsi Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas klem atau memotong komponen logam sebelum siklus stress relief dijalankan.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi Cacat Lapisan Secara Real-Time (In-Situ Monitoring)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan kamera optik, pirometer, dan sensor cahaya kolam leleh untuk menangkap kegagalan dini.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran sensor dalam-proses untuk memangkas pemborosan cetak puluhan jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kamera ranjang (powder bed camera) mendeteksi goresan recoater atau tepi melengkung sebelum makin parah</li>
    <li>Fotodioda/pirometer memantau kestabilan suhu kolam leleh (melt pool signature)</li>
    <li>Jika terdeteksi anomali berulang, operator dapat menghentikan cetak lebih awal</li>
    <li>Data pemantauan disimpan sebagai bagian dari digital thread kualitas batch</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melt pool signature adalah sinyal intensitas optik/termal kolam leleh per titik waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur ambang alarm otomatis agar mesin memberi peringatan dini saat lonjakan spatter atau area kurang serbuk terdeteksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kamera lapisan ke-420 mendeteksi tepi melengkung terang akibat tabrakan recoater; job dihentikan langsung sehingga menghemat 18 jam jam mesin dan serbuk. Latihan: jenis cacat permukaan ranjang apa yang langsung terdeteksi oleh kamera lapisan atas? (Kunci: goresan recoater, kekurangan serbuk, atau tepi komponen mencuat). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications; ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma computer vision pendeteksi anomali berada pada bidang 08 Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Memasok data otomatis ke sistem ketertelusuran Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sinyal peringatan kamera lapisan hingga cetakan hancur dan merusak pisau recoater.</p>

  </details>

  <details>
  <summary><h3>E. Investigasi Kegagalan Singkat: Pohon Akar Masalah (5-Why)</h3></summary>

  <p><strong>Catatan:</strong> Menelusuri kegagalan cetak hingga ke penyebab dasar mesin, bahan, atau desain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun analisis 5-Why sederhana untuk kasus delaminasi berulang di lantai produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis gejala fisik teramati secara faktual (tanpa menyalahkan operator)</li>
    <li>Telusuri ke belakang: bahan → lingkungan → optik/gas → parameter → file desain</li>
    <li>Bedakan antara penyebab gejala sementara dan akar masalah permanen</li>
    <li>Simpan kesimpulan ke buku catatan pelajaran (lessons learned)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode analisis akar masalah 5-Why terstruktur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi setiap jawaban 'Mengapa?' menggunakan bukti nyata dari log mesin atau pemeriksaan fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Delaminasi di sisi kiri → karena daya laser lemah → karena kaca optik buram → karena filter asap jenuh → karena jadwal ganti filter tidak terpasang di CMMS. Latihan: mengapa analisis 5-Why harus berbasis data log nyata dan bukan dugaan? (Kunci: agar tindakan koreksi tepat sasaran dan masalah tak terulang). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Metodologi investigasi kegagalan metalurgi lanjut dirujuk ke rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 menuju dokumentasi mutu dan ketertelusuran Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada 'human error' tanpa memperbaiki sistem pencegahan otomatis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Dokumentasi Mutu dan Ketertelusuran (Traceability)</h2></summary>

<p><strong>Catatan:</strong> Menyusun rantai bukti digital dari nomor lot bahan baku hingga sertifikat pelepasan akhir komponen AM.</p>

  <details>
  <summary><h3>A. Arsitektur Rantai Digital (Digital Thread) Komponen AM</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan seluruh rekaman desain, bahan, mesin, pasca-proses, dan inspeksi dalam satu indeks unik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan elemen wajib digital thread agar penelusuran balik (recall) berjalan cepat dan akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas unik: nomor seri komponen atau ID batch terhubung ke file CAD revisi resmi</li>
    <li>Riwayat bahan: nomor lot serbuk/resin, CoA pemasok, dan jumlah siklus pakai ulang</li>
    <li>Riwayat proses: ID mesin, versi firmware, log oksigen/laser/suhu, dan peta posisi pelat</li>
    <li>Riwayat verifikasi: hasil CMM, CT, Archimedes, perlakuan panas, dan kupon saksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan rekam digital D_trace = (parameter wajib terekam / total parameter wajib) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Standar rilis industri terkelola: D_trace = 100% tanpa jeda rekaman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu komponen katup gagal di lapangan; lewat ID laser-marked pada badannya, QA langsung menarik log oksigen, lot serbuk, dan grafik tungku dari 18 bulan lalu dalam 10 menit. Latihan: sebutkan 4 kelompok data utama dalam digital thread komponen AM. (Kunci: identitas/CAD, bahan baku, proses cetak, dan pasca-proses/inspeksi). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur basis data cloud ERP mengacu pada bidang 08 Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh catatan Bab 2 hingga Bab 9 menjadi satu arsip.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan laporan CT di satu komputer operator tanpa penautan ke nomor seri komponen.</p>

  </details>

  <details>
  <summary><h3>B. Penandaan Identitas Fisik (Part Marking) pada Komponen AM</h3></summary>

  <p><strong>Catatan:</strong> Memastikan setiap komponen fisik selalu dapat ditelusuri tanpa merusak integritas mekaniknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode penandaan (emboss/deboss cetak, laser marking, vibro-peen) di area bebas tegangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tentukan zona penandaan di gambar 2D pada area non-kritis bertegangan rendah</li>
    <li>Deboss cetak langsung efektif untuk ID batch besar yang tahan blasting</li>
    <li>Laser marking/DataMatrix cocok untuk nomor seri unik per buah komponen logam</li>
    <li>Hindari penandaan terlalu dalam di tepi fillet karena menjadi titik awal retak lelah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode DataMatrix/QR atau penomoran alfanumerik terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kedalaman deboss cetak lazim 0,4–0,6 mm agar tetap terbaca setelah pembersihan permukaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap bracket seri diberi kode DataMatrix laser di sisi samping kaki baut yang bertegangan rendah sehingga mudah dipindai selama siklus hidupnya. Latihan: mengapa kode seri tidak boleh diukir dalam di dekat lubang beban kritis? (Kunci: lekuk ukiran bertindak sebagai penumpuk tegangan dan titik awal retak lelah). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar simbologi barcode internasional berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan aturan emboss Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan label stiker kertas pada komponen logam yang kemudian terhapus di tahap blasting atau oven.</p>

  </details>

  <details>
  <summary><h3>C. Kartu Perjalanan Produksi (Manufacturing Traveler)</h3></summary>

  <p><strong>Catatan:</strong> Mencatat setiap tahapan fisik dari keluar printer hingga pengemasan dengan tanda tangan penanggung jawab.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan stasiun wajib pada kartu traveler batch AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cantumkan ID batch, nomor revisi berkas, material, dan jumlah unit</li>
    <li>Setiap stasiun (cetak, depowder, stress relief, potong, CNC, NDT, QC) wajib bertanda tangan dan tanggal</li>
    <li>Laporkan langsung jumlah unit lolos, rework, dan scrap di tiap perpindahan stasiun</li>
    <li>Tidak boleh melanjutkan ke stasiun berikut jika stasiun sebelumnya belum disahkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Manufacturing Traveler / Job Card sebagai catatan riwayat proses fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih jumlah (jumlah masuk != lolos + rework + scrap) langsung menghentikan pelepasan batch untuk rekonsiliasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batch berisi 24 unit keluar printer; 1 patah saat lepas support → traveler mencatat 23 lolos ke stress relief dan 1 scrap dengan foto alasan. Latihan: tindakan apa yang wajib dilakukan jika jumlah fisik berbeda dengan angka traveler? (Kunci: hentikan perpindahan batch dan lakukan rekonsiliasi). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan aplikasi MES elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah kehilangan unit selama pasca-proses.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi seluruh tanda tangan kartu traveler sekaligus di akhir minggu setelah barang siap kirim.</p>

  </details>

  <details>
  <summary><h3>D. Sertifikat Kesesuaian (Certificate of Conformance / CoC)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun dokumen jaminan resmi yang menyatakan batch telah diproduksi dan diuji sesuai pesanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan informasi wajib pada CoC dari pemasok atau unit produksi internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merujuk nomor PO pelanggan, nama/revisi part, material, dan standar kualifikasi</li>
    <li>Menyertakan ringkasan hasil inspeksi dimensi, densitas, NDT, dan perlakuan panas</li>
    <li>Mencatat secara transparan seluruh konsesi/MRB yang telah disetujui</li>
    <li>Ditandatangani perwakilan resmi bagian Quality Assurance</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Certificate of Conformance (CoC) sebagai dokumen rilis komersial utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan salinan digital CoC bersama seluruh lampiran hasil uji sesuai masa retensi kontrak (lazim 7–10 tahun).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kiriman 50 unit manifold dilengkapi CoC yang menautkan CoA serbuk, grafik oven, hasil uji kebocoran, dan laporan dimensi CMM. Latihan: dokumen apa yang harus dilampirkan bila ada deviasi kecil yang sudah disetujui pelanggan pada CoC? (Kunci: nomor dokumen konsesi / MRB tertulis). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites; ISO/ASTM 52900:2021 (dikonfirmasi 2025) &amp; ISO/ASTM 52901 / 52902).</p>

  <h4>Batas Cakupan</h4>
  <p>Ketentuan hukum liabilitas produk berada di luar ruang lingkup teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat penutup pengiriman komponen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menandatangani CoC seragam generik tanpa mengaudit kesesuaian nomor lot dan data uji aktual.</p>

  </details>

  <details>
  <summary><h3>E. Retensi Arsip dan Kesiapan Audit Pelanggan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan seluruh bukti digital dan fisik tertata rapi agar mudah ditemukan saat audit mendadak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur folder arsip terkendali dan masa simpan dokumen mutu AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pisahkan arsip per nomor pesanan/batch dengan penamaan baku tanpa spasi acak</li>
    <li>Sediakan pencadangan (backup) ganda untuk log mesin dan data CT berukuran besar</li>
    <li>Tetapkan masa retensi sesuai industri (umum 5–10 tahun; dirgantara sering sepanjang umur armada)</li>
    <li>Lakukan audit internal tahunan untuk menguji kecepatan penelusuran 1 komponen acak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit trail lengkap: mampu menelusuri dari nomor seri → seluruh data proses dalam waktu singkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji simulasi recall internal minimal 1 kali setahun sebagai bagian dari pemeliharaan QMS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam audit pelanggan, tim QA berhasil membuka seluruh berkas produksi (CAD, CoA, log laser, CT, CoC) untuk 1 nomor seri acak dalam 4 menit. Latihan: mengapa data CT scan membutuhkan kebijakan pencadangan khusus? (Kunci: ukuran berkas volumetrik sangat besar dan tidak boleh terhapus saat penyimpanan lokal penuh). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Kebijakan keamanan siber cloud tingkat korporasi merujuk ke bidang 08 Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju kualifikasi proses Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus log mesin otomatis setiap 30 hari karena keterbatasan ruang disk komputer printer.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kualifikasi Proses Industri: IQ, OQ, dan PQ (ISO/ASTM 52920:2023)</h2></summary>

<p><strong>Catatan:</strong> Menjabarkan tahapan validasi formal mesin, jendela parameter, dan performa batch produksi agar hasil selalu berulang.</p>

  <details>
  <summary><h3>A. Installation Qualification (IQ): Verifikasi Sistem dan Utilitas</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan mesin dan peralatan pendukung terpasang benar, aman, dan terkalibrasi sebelum diuji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa IQ untuk mesin AM, stasiun pengayakan, dan oven perlakuan panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi kelistrikan, gas pelindung, sistem vakum, dan ventilasi exhaust lokal</li>
    <li>Cocokkan nomor seri mesin, versi perangkat lunak, dan daftar suku cadang awal</li>
    <li>Periksa seluruh sertifikat kalibrasi awal sensor suhu, oksigen, dan daya laser</li>
    <li>Pastikan seluruh interlock keselamatan dan E-stop berfungsi sempurna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Installation Qualification (IQ) adalah bukti terdokumentasi bahwa fasilitas terpasang sesuai spesifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>IQ harus lulus penuh sebelum satu pun pengujian jendela proses (OQ) boleh dimulai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim QA memeriksa stabilitas suplai argon 99,999%, kalibrasi sensor O2, dan versi firmware sebelum menandatangani berita acara IQ printer L-PBF baru. Latihan: tahap kualifikasi mana yang memverifikasi kesesuaian instalasi utilitas dan kalibrasi awal sensor? (Kunci: Installation Qualification / IQ). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail instalasi konstruksi gedung pabrik mengacu pada bidang 10 Teknik Sipil.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kontrol kesiapan pra-cetak Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap mesin baru yang sudah menyala di lantai pabrik otomatis lulus IQ tanpa pengujian tertulis.</p>

  </details>

  <details>
  <summary><h3>B. Operational Qualification (OQ): Validasi Jendela Parameter</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa mesin dan peralatan pendukung mampu berjalan konsisten di batas atas, tengah, dan bawah parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang build plate pengujian OQ menggunakan test artifact dan kupon densitas/tarik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji stabilitas hasil cetak di seluruh sudut dan tinggi pelat bangun</li>
    <li>Verifikasi konsistensi densitas, akurasi dimensi (ISO/ASTM 52902), dan sifat mekanik dasar</li>
    <li>Kualifikasi pula peralatan pasca-proses seperti oven curing/stress relief dan stasiun ayak</li>
    <li>Dokumentasikan jendela parameter resmi yang diizinkan (frozen parameter set)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operational Qualification (OQ) membuktikan proses berjalan terkendali di batas operasi aman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh peralatan pendukung (sieving, blasting, furnace) juga wajib masuk lingkup validasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: build OQ mencetak 5 kupon densitas, 3 pasang batang tarik XY/Z, dan 2 artifact geometris; seluruh hasil memenuhi batas spesifikasi sehingga parameter dikunci. Latihan: selain printer utama, peralatan apa lagi yang wajib divalidasi dalam ruang lingkup OQ? (Kunci: peralatan pasca-proses seperti stasiun pengayakan serbuk dan tungku perlakuan panas). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites; ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode statistik eksperimen DOE penuh dibahas pada rumpun Pengendalian Mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan metode Archimedes Bab 4 dan uji tarik Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah daya laser atau ketebalan lapisan secara bebas setelah parameter dibekukan di dokumen OQ.</p>

  </details>

  <details>
  <summary><h3>C. Performance Qualification (PQ): Validasi Konsistensi 3 Batch</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan proses yang telah dibekukan mampu memproduksi komponen nyata secara berulang lintas batch.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kriteria lulus PQ untuk rilis produksi seri penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalankan minimal 3 batch produksi berurutan (lazimnya dengan lot serbuk/waktu berbeda bila mungkin)</li>
    <li>Sertakan komponen aktual plus kupon saksi (co-built test artifact)</li>
    <li>Verifikasi dimensi kritis mencapai Cpk &gt;= 1,33 dan 100% uji NDT/mekanik lulus</li>
    <li>Terbitkan dokumen persetujuan produksi seri (Production Part Approval)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Performance Qualification (PQ) adalah bukti nyata stabilitas output lintas batch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu dari 3 batch gagal memenuhi kriteria kritis, lakukan CAPA dan ulangi rangkaian PQ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga batch braket PBF berurutan menghasilkan densitas 99,6–99,8%, UTS di atas ambang, dan Cpk lubang = 1,45 sehingga dinyatakan lulus PQ. Latihan: berapa banyak batch berurutan yang lazim dipakai membuktikan konsistensi pada tahap PQ? (Kunci: minimal 3 batch berturut-turut). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Format persetujuan PPAP spesifik otomotif dirujuk ke IATF 16949.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat sebelum beralih ke sampling seri AQL Bab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencetak satu komponen tunggal yang berhasil lalu langsung mengklaim lini siap produksi seri.</p>

  </details>

  <details>
  <summary><h3>D. Pengendalian Perubahan dan Pemicu Kualifikasi Ulang (Re-Qualification)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah perubahan kecil diam-diam merusak mutu komponen yang sudah terkualifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi perubahan apa saja yang wajib memicu re-qualification penuh atau parsial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan pemasok serbuk/resin atau spesifikasi ukuran partikel</li>
    <li>Pembaruan perangkat lunak slicer, firmware mesin, atau penggantian sumber laser/printhead</li>
    <li>Perpindahan lokasi fisik mesin atau perubahan jenis gas pelindung</li>
    <li>Perubahan signifikan pada desain komponen atau jadwal perlakuan panas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Management of Change (MoC) adalah prosedur evaluasi dampak sebelum perubahan diterapkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan perubahan: minor (verifikasi kupon cepat) vs mayor (re-qualification OQ/PQ ulang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggantian sumber laser utama akibat kerusakan memicu re-qualification parsial menggunakan kupon densitas dan uji tarik sebelum produksi kritis dilanjutkan. Latihan: sebutkan 3 perubahan yang wajib memicu evaluasi kualifikasi ulang! (Kunci: ganti pemasok serbuk, pembaruan firmware/slicer, dan ganti sumber laser/printhead). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan desain komersial pemasaran.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi stabilitas parameter yang dicapai di Bab 11.B–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbarui versi perangkat lunak slicer produksi secara otomatis tanpa menguji dampaknya pada cetakan.</p>

  </details>

  <details>
  <summary><h3>E. Kompetensi Personel dalam Standar ISO/ASTM 52920:2023</h3></summary>

  <p><strong>Catatan:</strong> Memastikan setiap peran kunci dari operator mesin hingga inspektor memiliki pelatihan dan otorisasi teruji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks kompetensi personel untuk audit situs produksi AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator mesin: terlatih penanganan serbuk, pembersihan optik, K3 gas/laser, dan deteksi anomali</li>
    <li>Teknisi pasca-proses: terlatih stress relief, pemotongan substrat, dan blasting aman</li>
    <li>Inspektor QA/NDT: terlatih interpretasi CT/PT/UT, Archimedes, dan pembacaan GD&amp;T</li>
    <li>Simpan bukti rekaman pelatihan ulang berkala</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kualifikasi personel R_comp = (personel tersertifikasi / total personel bertugas) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target operasi terkualifikasi: R_comp = 100% di seluruh shift aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: auditor eksternal memeriksa matriks pelatihan dan memastikan hanya operator berotorisasi yang boleh mengubah file build atau mengisi ulang serbuk titanium. Latihan: mengapa kompetensi personel masuk sebagai syarat wajib di ISO/ASTM 52920:2023? (Kunci: kualitas AM sangat bergantung pada kepatuhan prosedur operator di setiap tahap). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Kurikulum universitas formal merujuk pada institusi pendidikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok kualifikasi menuju pengendalian statistik Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan personel magang baru menjalankan pencetakan komponen kritis tanpa pengawasan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pemantauan Statistik Proses (SPC) Pengantar untuk AM</h2></summary>

<p><strong>Catatan:</strong> Mengenalkan bagan kendali, Cp/Cpk, dan analisis tren mutu antar-batch untuk mencegah cacat sebelum terjadi.</p>

  <details>
  <summary><h3>A. Indeks Kemampuan Proses (Cp dan Cpk) pada Dimensi Kritis</h3></summary>

  <p><strong>Catatan:</strong> Mengukur apakah sebaran dimensi komponen benar-benar muat dan terpusat di dalam toleransi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Cp dan Cpk dari kumpulan sampel batch seri AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cp mengukur presisi sebaran relatif terhadap lebar pita toleransi</li>
    <li>Cpk mengukur apakah rata-rata proses sudah terpusat atau bergeser mendekati batas tolak</li>
    <li>Target industri umum: Cpk &gt;= 1,33 untuk proses seri stabil</li>
    <li>Bila Cp tinggi tapi Cpk rendah, koreksi offset/skala CAD biasanya cukup memperbaiki</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cp = (USL - LSL) / (6 × sigma_s); Cpk = min[(USL - x_bar)/(3 × sigma_s), (x_bar - LSL)/(3 × sigma_s)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan minimal 25–30 data dari beberapa batch agar taksiran sigma_s representatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lebar fitur nominal 25,00 ± 0,25 mm mencatat x_bar = 25,05 mm dan sigma_s = 0,05 mm → Cp = 0,50/0,30 = 1,67; Cpk = min(0,20/0,15; 0,30/0,15) = 1,33. Latihan: hitung Cpk jika rata-rata digeser tepat ke 25,00 mm. (Kunci: 1,67). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik Six Sigma DMAIC lengkap dibahas pada rumpun Pengendalian Mutu dan Six Sigma.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat kelulusan PQ Bab 11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap proses stabil hanya karena Cp = 1,8 tanpa memeriksa Cpk yang mungkin hanya 0,8.</p>

  </details>

  <details>
  <summary><h3>B. Bagan Kendali (Control Chart) untuk Densitas dan Dimensi</h3></summary>

  <p><strong>Catatan:</strong> Mendeteksi pergeseran proses perlahan sebelum menghasilkan satu pun barang di luar spesifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memantau tren data batch menggunakan batas kendali atas (UCL) dan bawah (LCL).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagan I-MR atau X-bar/R cocok untuk melacak densitas Archimedes dan satu fitur CTQ per batch</li>
    <li>Batas kendali dihitung dari variasi alami proses (±3 sigma), berbeda dari batas spesifikasi gambar</li>
    <li>Waspadai aturan tren: 7 titik berturut-turut naik/turun atau berada di satu sisi garis tengah</li>
    <li>Segera selidiki sinyal pergeseran (seperti lensa makin kotor atau serbuk makin tua)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>UCL = x_bar + 3 × sigma; LCL = x_bar - 3 × sigma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila ada titik melampaui UCL/LCL, lakukan verifikasi akar masalah walau barang belum keluar dari USL/LSL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: densitas Archimedes masih di atas spesifikasi 99,0%, namun tren 7 batch berturut-turut turun dari 99,7% ke 99,2%; pemeriksaan segera menemukan degradasi daya laser sebelum terjadi gagal batch. Latihan: apa beda batas kendali (UCL/LCL) dari batas spesifikasi (USL/LSL)? (Kunci: UCL/LCL mencerminkan perilaku alami proses, sedangkan USL/LSL adalah syarat desain pelanggan). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan bagan kendali atribut p/c/u lanjut dirujuk ke rumpun Pengendalian Mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data harian Bab 4 ke pencegahan dini.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas alarm kontrol chart dengan batas toleransi gambar teknik.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan Umur Pakai Serbuk dan Perubahan Sifat</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan jumlah siklus pemakaian ulang serbuk dengan kenaikan oksigen atau penurunan elongasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan titik potong penggantian/pencampuran ulang serbuk berdasarkan tren data uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada logam reaktif (Ti/Al), kadar oksigen dan nitrogen perlahan naik tiap siklus cetak</li>
    <li>Pada polimer (PA12), viskositas leleh naik akibat penuaan termal (orange peel)</li>
    <li>Plot nilai elongasi dan densitas terhadap jumlah siklus pakai serbuk</li>
    <li>Tetapkan batas maksimum reuse count atau rasio penyegaran tetap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Equivalent reuse count N_eff terhadap tren kadar oksigen atau elongasi patah A%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perketat frekuensi pemeriksaan kimia/aliran saat N_eff mendekati batas atas SOP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tren menunjukkan elongasi PA12 turun tajam bila rasio serbuk segar jatuh di bawah 20%, sehingga SOP mengunci rasio minimum 20–30%. Latihan: cacat permukaan apa yang khas muncul pada nilon PA12 daur ulang berlebih? (Kunci: permukaan kasar menyerupai kulit jeruk / orange peel). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kimia penuh oksigen/nitrogen gas inert dilakukan di laboratorium material.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kontrol serbuk Bab 2.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus memakai serbuk logam reaktif puluhan siklus tanpa uji kimia berkala.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Variansi Posisi Pelat (Build-Position Mapping)</h3></summary>

  <p><strong>Catatan:</strong> Memetakan perbedaan sistematis kualitas antara tepi depan, tepi belakang, dan pusat pelat bangun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi peta deviasi guna menemukan area mati aliran gas atau distorsi lensa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada PBF logam, aliran gas dari sisi inlet ke outlet dapat menimbulkan zona asap lebih tebal</li>
    <li>Area dekat tepi kaca optik berpotensi mengalami sedikit perubahan ukuran sorot</li>
    <li>Catat koordinat (X, Y) setiap komponen gagal atau kupon berdensitas rendah</li>
    <li>Gunakan peta panas (heatmap) kegagalan untuk memandu pembersihan sistem gas/optik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta koordinat (X, Y) sebaran cacat dan densitas per job.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika &gt;70% kegagalan terkumpul di satu kuadran pelat, prioritaskan pemeriksaan fisik sistem di kuadran tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta posisi menunjukkan seluruh komponen berpori tinggi berada di sisi kiri pelat; inspeksi menemukan saluran hisap asap sisi kiri terhalang tumpukan serbuk. Latihan: mengapa mencatat posisi (X, Y) tiap komponen di pelat penting untuk diagnosis? (Kunci: membantu mengenali pola cacat akibat aliran gas atau kalibrasi optik tak merata). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi aliran gas CFD ruang cetak dibahas pada Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemetaan kupon Bab 4.D ke pemeliharaan mesin.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengacak lokasi seluruh unit pasca-cetak sebelum dicatat sehingga pola geografis cacat hilang.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan KPI Mutu Bulanan untuk Tinjauan Manajemen</h3></summary>

  <p><strong>Catatan:</strong> Menyusun indikator kualitas yang ringkas dan dapat langsung ditindaklanjuti pimpinan pabrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung First-Pass Yield (FPY) dan tingkat scrap biaya mutu bulanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>First-Pass Yield (FPY): persen unit lulus inspeksi pertama tanpa rework</li>
    <li>Scrap Rate (%): rasio unit gagal total dibanding total unit dicetak</li>
    <li>Biaya Kualitas Buruk (COPQ): nilai material, jam mesin, dan tenaga kerja yang terbuang</li>
    <li>Jumlah NCR terbuka dan rata-rata waktu penyelesaian CAPA</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FPY = (unit lulus pertama / total unit dicetak) × 100%; Scrap Rate = (unit scrap / total unit) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau target kenaikan FPY dan penurunan COPQ setiap kuartal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 400 unit bulanan, 376 lulus pertama, 16 rework, dan 8 scrap → FPY = 94,0% dan Scrap Rate = 2,0%. Latihan: hitung FPY jika 360 unit lulus pertama dari total 400 unit. (Kunci: 90,0%). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Laporan akuntansi keuangan pabrik penuh berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju audit pemasok Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan jumlah unit yang berhasil dikirim sambil menyembunyikan angka unit yang di-scrap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Audit Pemasok dan Kualifikasi Biro Jasa AM</h2></summary>

<p><strong>Catatan:</strong> Menyediakan daftar periksa praktis bagi pembeli komponen AM saat mengevaluasi kemampuan mutu biro jasa eksternal.</p>

  <details>
  <summary><h3>A. Kriteria Awal Seleksi Pemasok Menurut ISO/ASTM 52920:2023</h3></summary>

  <p><strong>Catatan:</strong> Menilai kematangan sistem mutu biro jasa menggunakan kerangka standar internasional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan dokumen bukti yang wajib diminta sebelum mengeluarkan pesanan produksi seri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanyakan sertifikasi QMS aktif (ISO 9001, EN 9100, ISO 13485, atau kualifikasi ISO/ASTM 52920:2023)</li>
    <li>Verifikasi apakah pemasok mengontrol parameter proses secara terdokumentasi (IQ/OQ/PQ)</li>
    <li>Periksa kemampuan pemisahan material agar bebas kontaminasi silang</li>
    <li>Cek ketersediaan layanan pasca-proses dan NDT internal/subkontrak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar evaluasi pemasok (Supplier Qualification Checklist).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ISO/ASTM 52920:2023 menyatakan pemenuhan standar ini membantu memperkecil cakupan audit berulang dari pelanggan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perusahaan memilih Vendor B karena menyediakan paket CoA, kupon saksi XY/Z, dan catatan kalibrasi sensor aktif sesuai ISO/ASTM 52920:2023. Latihan: sebutkan satu manfaat langsung bagi pembeli bila pemasok telah memenuhi ISO/ASTM 52920:2023. (Kunci: mengurangi beban audit berulang dan meningkatkan jaminan konsistensi produksi). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek hukum penyusunan kontrak pembelian berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualifikasi internal Bab 11 ke rantai pasok luar.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih biro jasa komponen kritis semata berdasarkan penawaran harga terendah tanpa tinjauan QA.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun Spesifikasi Pemesanan (PO) Menurut ISO/ASTM 52901</h3></summary>

  <p><strong>Catatan:</strong> Menutup celah kesalahpahaman antara pembeli dan vendor sejak dokumen pesanan diterbitkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis isi spesifikasi pemesanan yang tidak ambigu dan dapat diverifikasi saat barang datang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebutkan kode material, proses AM, nomor revisi file, dan batas dimensi CTQ</li>
    <li>Tentukan apakah kupon saksi, uji densitas, atau NDT wajib disertakan</li>
    <li>Nyatakan persyaratan perlakuan panas, finishing permukaan, dan kemasan pelindung</li>
    <li>Cantumkan kewajiban CoC dan larangan perubahan parameter tanpa izin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Purchase Order (PO) teknis berbasis ISO/ASTM 52901.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap syarat wajib pada PO harus memiliki metode verifikasi yang jelas saat penerimaan barang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PO menyebut 'AlSi10Mg L-PBF, stress relief 300 °C/2 jam, kupon saksi XY/Z, Archimedes &gt;= 99,2%, laporan CMM datum A-B-C'. Latihan: standar ISO/ASTM mana yang secara khusus mengatur persyaratan umum komponen AM yang dibeli? (Kunci: ISO/ASTM 52901). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025) &amp; ISO/ASTM 52901 / 52902).</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat pajak dan pengiriman internasional (Incoterms) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi paket data teknis TDP dari Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim PO hanya tertulis 'cetak 10 buah bracket sesuai file STL terlampir'.</p>

  </details>

  <details>
  <summary><h3>C. Mengendalikan Subkontraktor Pasca-Proses (HIP/Heat Treat/NDT)</h3></summary>

  <p><strong>Catatan:</strong> Memastikan kendali mutu tidak putus ketika pemasok utama mengalihdayakan proses panas atau uji NDT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan aliran sertifikat (flow-down requirements) ke subkontraktor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak biro jasa menyerahkan proses HIP, elektropolishing, atau CT scan ke pihak ketiga</li>
    <li>Wajibkan pemasok utama mencantumkan nama dan sertifikasi subkontraktor yang dipakai</li>
    <li>Pastikan seluruh nomor lot dan instruksi suhu mengalir utuh tanpa salah salin</li>
    <li>Lampiran sertifikat asli dari subkontraktor harus masuk ke paket CoC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Flow-down requirements adalah penerusan syarat mutu pelanggan ke subkontraktor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah mengizinkan perpindahan subkontraktor proses kritis tanpa pemberitahuan dan persetujuan tertulis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasok utama memesan siklus HIP ke fasilitas pihak ketiga; grafik suhu-tekanan asli HIP wajib ikut dilampirkan pada CoC akhir yang dikirim ke pelanggan. Latihan: mengapa syarat mutu harus di-'flow-down' ke subkontraktor pasca-proses? (Kunci: menjaga rantai bukti utuh dan mencegah penurunan mutu akibat pihak ketiga yang tak terkualifikasi). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit langsung fasilitas pihak ketiga berada pada kebijakan pengadaan masing-masing perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan digital thread Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima laporan ringkas 'sudah di-HIP' tanpa menyertakan grafik siklus asli dari fasilitas HIP.</p>

  </details>

  <details>
  <summary><h3>D. Inspeksi Pengujian Artikel Pertama (First Article Inspection / FAI)</h3></summary>

  <p><strong>Catatan:</strong> Memvalidasi 100% fitur produk dari cetakan perdana sebelum pemasok diizinkan memproduksi seluruh kuantitas PO.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan tinjauan FAI menyeluruh untuk menyaring kesalahan skala, orientasi, atau toleransi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lakukan pengukuran 100% seluruh dimensi gambar, bukan hanya sampling kecil</li>
    <li>Cocokkan laporan material, densitas, kekerasan, dan hasil NDT sampel pertama</li>
    <li>Uji coba perakitan (fit check) dengan komponen pasangan nyata</li>
    <li>Beri tanda 'Lulus FAI' sebagai izin resmi membuka batch seri penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>First Article Inspection (FAI) adalah laporan verifikasi penuh barang produksi perdana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila ada 1 dimensi kritis gagal pada FAI, tahan produksi massal hingga koreksi dan FAI ulang lulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: FAI pada 2 unit perdana manifold menemukan satu lubang ulir miring 0,5°; kesalahan jig CNC diperbaiki sebelum 198 unit sisanya dikerjakan. Latihan: berapa persen fitur gambar teknik yang umumnya diperiksa pada tahap FAI? (Kunci: 100% seluruh dimensi/persyaratan). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Format formulir AS9102 dirujuk khusus untuk industri dirgantara.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan aman sebelum masuk produksi seri penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyuruh vendor langsung mencetak 500 unit sekaligus tanpa menahan sampel pertama untuk FAI.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Kinerja Pemasok Berkala (Supplier Scorecard)</h3></summary>

  <p><strong>Catatan:</strong> Memantau konsistensi ketepatan waktu, mutu barang datang, dan respons CAPA pemasok secara objektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung skor kinerja pemasok bulanan/kuartalan berdasarkan tiga metrik utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>On-Time Delivery (OTD): persen pengiriman tepat waktu</li>
    <li>Quality Acceptance Rate: persen lot yang lulus tanpa NCR/penolakan</li>
    <li>Responsiveness: kecepatan dan ketuntasan dalam menjawab NCR dan permintaan CAPA</li>
    <li>Gunakan skor untuk keputusan perpanjangan kontrak atau audit ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor pemasok S_sup = w_q × Q + w_d × OTD + w_r × R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan ambang tinjauan ulang bila tingkat penerimaan mutu turun di bawah 95%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vendor A mencetak OTD 92%, Mutu 98%, dan Respons 90% (bobot 30/50/20) → S_sup = 0,3×92 + 0,5×98 + 0,2×90 = 94,6%. Latihan: hitung skor jika bobot sama dan nilai Mutu turun ke 84%. (Kunci: 87,6%). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi negosiasi diskon volume tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 menuju manajemen ketidaksesuaian Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperpanjang kontrak pemasok yang sering terlambat dan lambat merespons NCR.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Penanganan Ketidaksesuaian (NCR), CAPA, dan Analisis Kegagalan</h2></summary>

<p><strong>Catatan:</strong> Mengelola penyimpangan produksi secara sistematis agar masalah yang sama tidak pernah terulang pada batch berikutnya.</p>

  <details>
  <summary><h3>A. Pemisahan dan Pelaporan Barang Tidak Sesuai (NCR)</h3></summary>

  <p><strong>Catatan:</strong> Menjaga agar komponen cacat tidak tercampur dengan stok lulus selama investigasi berlangsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi elemen wajib dalam laporan Non-Conformance Report (NCR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beri label merah/kuning 'QUARANTINE / HOLD' dan pindahkan secara fisik</li>
    <li>Catat nomor seri, deskripsi deviasi terukur, standar/gambar acuan, dan foto bukti</li>
    <li>Tentukan kuantitas terdampak serta periksa stok batch serupa di gudang</li>
    <li>Jangan melanjutkan pemrosesan sebelum status NCR diputuskan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Non-Conformance Report (NCR) adalah catatan resmi penyimpangan dari spesifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan secara fisik dan digital (kunci status di ERP/traveler) agar mustahil terkirim tak sengaja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 unit housing ditemukan retak di bibir snap-fit saat QC akhir; seluruh 3 unit diberi label tahan dan sisa batch diperiksa ulang 100%. Latihan: apa tujuan utama memindahkan barang ber-NCR ke area karantina fisik terkunci? (Kunci: mencegah barang cacat tercampur dan terkirim ke pelanggan). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klaim asuransi pengiriman.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti keputusan gagal dari Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan barang cacat di meja kerja yang sama dengan barang lulus inspeksi.</p>

  </details>

  <details>
  <summary><h3>B. Penahanan Cepat (Containment) dan Investigasi Cakupan</h3></summary>

  <p><strong>Catatan:</strong> Membatasi dampak kerusakan secara cepat sebelum akar masalah jangka panjang selesai dicari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan langkah containment 24 jam pertama setelah temuan cacat kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi jendela waktu produksi dan lot serbuk yang berpotensi sama</li>
    <li>Tarik dan periksa seluruh stok setengah jadi (WIP) maupun barang jadi di gudang</li>
    <li>Beri tahu pelanggan secepatnya apabila ada risiko barang terdampak sudah terkirim</li>
    <li>Lakukan penyortiran 100% sampai ditemukan batas batch bersih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Containment Action adalah tindakan sementara penahan risiko sebaran cacat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung cakupan mundur berdasarkan nomor lot bahan dan tanggal pemeliharaan mesin terakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika kalibrasi laser ditemukan meleset 15%, tim langsung mengunci seluruh 6 build yang dicetak sejak kalibrasi terakhir untuk inspeksi ulang. Latihan: siapa yang wajib segera diberi tahu jika barang kritis cacat terlanjur terkirim? (Kunci: pelanggan/penerima terkait melalui prosedur pemberitahuan resmi). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur penarikan produk (recall) regulasi publik berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan arsip digital thread Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu seluruh hasil investigasi lab tuntas 3 minggu baru memeriksa stok gudang yang sedang berjalan.</p>

  </details>

  <details>
  <summary><h3>C. Tindakan Koreksi dan Pencegahan Permanen (CAPA)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah akar masalah terkonfirmasi menjadi perbaikan prosedur, parameter, atau alat bantu nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan koreksi jangka pendek dari tindakan pencegahan jangka panjang pada sistem CAPA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koreksi: memperbaiki/membuang barang cacat yang sudah terjadi</li>
    <li>Tindakan korektif: menghapus akar penyebab agar cacat tidak terulang di lini yang sama</li>
    <li>Tindakan preventif: menerapkan perbaikan tersebut ke seluruh mesin/lini serupa</li>
    <li>Tetapkan pemilik tugas, tenggat waktu, dan bukti verifikasi efektivitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Corrective and Preventive Action (CAPA) tertutup hanya setelah efektivitas terbukti pada batch berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau minimal 3 batch produksi berikutnya untuk membuktikan masalah tidak muncul kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbaikan kaca optik kotor tak hanya membersihkan kaca hari itu (koreksi), tetapi menambahkan checklist pembersihan otomatis pra-cetak dan pengingat ganti filter (pencegahan). Latihan: kapan sebuah tiket CAPA baru boleh dinyatakan selesai/ditutup? (Kunci: setelah efektivitas tindakan terbukti nyata pada beberapa batch berikutnya). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Metodologi 8D lengkap dirujuk pada rumpun Pengendalian Mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis 5-Why Bab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup tiket CAPA begitu rencana tindakan ditulis tanpa memverifikasi hasilnya di lapangan.</p>

  </details>

  <details>
  <summary><h3>D. Dokumentasi Kegagalan Cetak untuk Pembelajaran Tim</h3></summary>

  <p><strong>Catatan:</strong> Mengubah data kegagalan mahal menjadi aset pengetahuan bersama di internal perusahaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun katalog contoh cacat visual (defect library) sebagai alat latih operator baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Foto dan beri keterangan jelas untuk setiap jenis cacat (spatter, delaminasi, goresan recoater, balling)</li>
    <li>Tautkan foto cacat dengan parameter penyebab dan tindakan perbaikannya</li>
    <li>Gunakan katalog saat briefing operator dan sesi DFM Review desainer</li>
    <li>Mengurangi laju kegagalan berulang saat pergantian personel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Katalog Cacat Internal (Internal Defect Library).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbarui katalog setiap kali ditemukan modus kegagalan atau material baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: foto perbandingan antara kurang fusi tajam dan porositas gas bulat ditempel di ruang metalografi untuk mempercepat penilaian visual inspektor baru. Latihan: sebutkan manfaat praktis memelihara katalog cacat internal bergambar. (Kunci: mempercepat pelatihan inspektor dan mencegah terulangnya kesalahan sama). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites; Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan standar klasifikasi metalografi resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pelatihan kompetensi personel Bab 11.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan foto kegagalan cetak karena takut dianggap menurunkan performa tim.</p>

  </details>

  <details>
  <summary><h3>E. Rujukan Analisis Kegagalan Laboratorium Lanjut</h3></summary>

  <p><strong>Catatan:</strong> Mengetahui kapan investigasi internal lantai produksi harus dinaikkan ke tim analisis kegagalan material.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengirim sampel patah kritis dengan pengemasan utuh agar bukti fraktografi tidak rusak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangan menyentuh, mengamplas, atau menggosok permukaan patahan komponen kritis</li>
    <li>Lindungi permukaan patahan dari kelembapan dan korosi saat pengiriman ke lab</li>
    <li>Sertakan riwayat beban operasi, suhu, dan rekaman digital thread lengkap</li>
    <li>Gunakan temuan lab (misal inisiasi fatigue dari pori subsurface) untuk memperbarui kriteria desain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraktografi SEM dan analisis komposisi mikro EDS sebagai bukti akar patah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penanganan barang bukti patah: segera keringkan, simpan dalam kantong desikan, tanpa pembersihan mekanis kasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua bagian poros patah dikirim utuh terpisah busa anti-gesek ke lab; hasil SEM mengungkap titik awal retak berasal dari inklusi oksida di permukaan bawah. Latihan: mengapa dua sisi patahan logam tidak boleh disatukan kembali secara manual sebelum pemeriksaan SEM? (Kunci: gesekan keduanya akan merusak detail mikro fraktografi permukaan patah). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur lengkap analisis kegagalan metalurgi berada pada rumpun Pengujian Material dan Analisis Kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan Buku 18 terhadap laboratorium material.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggosok permukaan patahan memakai sikat kawat sebelum mengirimnya ke analis kegagalan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kontrol Kualitas Khusus Berdasarkan Kategori Proses AM</h2></summary>

<p><strong>Catatan:</strong> Merangkum titik inspeksi paling rawan yang wajib mendapat perhatian berbeda antara PBF logam, PBF polimer, DED, dan Material Jetting.</p>

  <details>
  <summary><h3>A. Titik Kendali Kritis PBF Logam (SLM/DMLS/EBM)</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti empat titik paling rentan memicu cacat fatal pada peleburan ranjang serbuk logam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun checklist titik kendali khusus untuk lini PBF logam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemurnian gas inert (kadar O2 rendah) dan kestabilan laju aliran penyapu asap</li>
    <li>Kebersihan optik jendela laser dan ketepatan fokus sorot</li>
    <li>Kondisi pisau recoater dan kerataan lapisan serbuk</li>
    <li>Wajib stress relief sebelum pemotongan pelat dasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengacu khusus pada praktik kontrol proses ISO/ASTM 52904:2024.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau tren sensor O2 dan kamera lapisan secara kontinu selama cetak berlangsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kenaikan O2 di ruang bangun AlSi10Mg dari 0,05% ke 0,30% memicu oksidasi berlebih dan penurunan keuletan sehingga batch ditandai untuk uji tarik penuh. Latihan: standar mana yang khusus mengatur praktik kendali proses PBF logam aplikasi kritis? (Kunci: ISO/ASTM 52904:2024). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail operasional mesin PBF logam dibahas di Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan buku kontrol mutu dengan proses Buku 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecek kualitas gas hanya saat tabung baru dipasang tanpa memantau selama cetak panjang.</p>

  </details>

  <details>
  <summary><h3>B. Titik Kendali Kritis PBF Polimer (SLS/MJF)</h3></summary>

  <p><strong>Catatan:</strong> Menjaga keseragaman suhu ranjang, rasio penyegaran serbuk, dan kebersihan lampu pemanas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan parameter pemantauan wajib untuk batch produksi seri PA12/PA11.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio serbuk segar terhadap daur ulang (lazim 20% segar untuk MJF PA12)</li>
    <li>Kestabilan suhu dasar ranjang dan kebersihan kaca lampu IR/optik laser</li>
    <li>Kepatuhan waktu pendinginan lambat untuk mencegah warpage panel datar</li>
    <li>Verifikasi kelonggaran lubang dan fitur snap-fit menggunakan pin/go-no-go gauge</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga indikator khas: warna abu/permukaan kulit jeruk, akurasi lubang, dan ketahanan tekuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan bongkar kue serbuk sebelum suhu inti turun di bawah ambang aman SOP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemeriksaan visual menemukan permukaan kasar 'orange peel' pada komponen PA12 → akar masalah rasio serbuk segar turun di bawah 15%. Latihan: indikator visual cepat apa yang sering menandakan serbuk PA12 terlalu tua? (Kunci: permukaan kasar menyerupai kulit jeruk / orange peel). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian agen fusing/detailing MJF dibahas pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kontrol kualitas dengan Buku 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai serbuk polimer bekas terus menerus tanpa pencampuran ulang serbuk segar.</p>

  </details>

  <details>
  <summary><h3>C. Titik Kendali Kritis DED dan Binder Jetting Logam</h3></summary>

  <p><strong>Catatan:</strong> Memantau dilusi/suhu antar-lapisan pada DED serta kepadatan hijau dan siklus sinter pada BJT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan fokus inspeksi utama antara proses las terarah dan proses sinter tungku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DED: pantau suhu antar-lapisan (interpass), aliran gas pelindung, dan bebas retak/delaminasi UT/PT</li>
    <li>BJT: pantau bobot hijau komponen (green weight), integritas tepi, dan suhu tungku sintering</li>
    <li>BJT: ukur penyusutan aktual X/Y/Z untuk memantau pergeseran skala</li>
    <li>Keduanya menuntut verifikasi dimensi pasca-CNC pada fitur presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator utama DED (dilusi &amp; NDT UT/PT) vs BJT (bobot hijau &amp; densitas sinter).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji bobot hijau sebelum memasukkan komponen BJT mahal ke tungku sintering.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penurunan bobot hijau 4% pada batch BJT mengungkap nosel printhead mampat sebagian sehingga komponen dihentikan sebelum menghabiskan siklus tungku 36 jam. Latihan: mengapa pemeriksaan bobot hijau BJT sangat menghemat biaya? (Kunci: menangkap cacat cetak dini sebelum menghabiskan energi dan waktu siklus tungku sintering). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian fisika kolam leleh dan debinding dibahas pada Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kontrol kualitas dengan Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu komponen BJT keluar dari tungku sinter baru memeriksa apakah ada retak atau kurang pengikat.</p>

  </details>

  <details>
  <summary><h3>D. Titik Kendali Kritis Material Jetting (PolyJet) dan SLA/DLP</h3></summary>

  <p><strong>Catatan:</strong> Menjaga keakuratan cetak resin melalui kalibrasi nosel, kondisi lampu UV, dan prosedur pembersihan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan titik pemeriksaan harian untuk komponen fotopolimer presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pola semprot nosel (nozzle check) sebelum memulai tray multi-material PolyJet</li>
    <li>Verifikasi tanggal kedaluwarsa dan pengadukan resin</li>
    <li>Ukur kekerasan Shore A/D sebagai cek keberhasilan pengerasan UV</li>
    <li>Periksa tidak ada residu support basah atau lengkungan akibat perendaman berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nozzle health check dan batas waktu perendaman pembersihan support.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan cetak garis uji setiap awal shift produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu baris nosel mampat memicu garis kusam tipis di model transparan; pembersihan printhead segera memulihkan kejernihan cetak. Latihan: uji cepat apa yang wajib dijalankan sebelum memulai cetak tray besar PolyJet? (Kunci: nozzle check / pola uji semprot printhead). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian kombinasi Shore A digital dibahas pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan titik kendali antar-proses.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji pola semprot printhead sebelum menjalankan tray 15 jam.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Rencana Kontrol (Control Plan) Lintas Proses</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan seluruh titik pantau, frekuensi, alat ukur, dan rencana reaksi ke satu tabel kerja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun baris Control Plan sederhana yang siap ditempel di dekat mesin produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cantumkan: Tahap Proses, Parameter Kritis, Batas Spesifikasi, Alat Ukur, Frekuensi, dan Reaksi bila Gagal</li>
    <li>Tempatkan versi terbaru Control Plan tepat di area kerja operator</li>
    <li>Tinjau ulang tiap kali terjadi NCR atau pembaruan parameter</li>
    <li>Jadikan dokumen hidup penghubung tim desain, produksi, dan QA</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Control Plan adalah ringkasan operasional seluruh kendali mutu dari bahan masuk hingga pengiriman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap parameter kritis tanpa rencana reaksi yang jelas wajib segera dilengkapi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris Control Plan untuk sensor O2 L-PBF mencantumkan batas &lt;0,10%, pantau kontinu, reaksi bila &gt;0,15%: hentikan job otomatis dan periksa suplai gas. Latihan: sebutkan minimal 4 kolom wajib pada sebuah Control Plan produksi. (Kunci: parameter/tahap, batas spesifikasi, alat/metode ukur, frekuensi, dan rencana reaksi). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan format APQP otomotif lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 15 menuju sistem jaminan mutu Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan Control Plan tersimpan rapi di lemari manajer dan tidak pernah dilihat operator.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Keselamatan, Kepatuhan Etis, dan Risiko Kegagalan Produk</h2></summary>

<p><strong>Catatan:</strong> Menegaskan tanggung jawab keselamatan operasional saat pengujian mutu serta pencegahan risiko produk cacat lolos ke pengguna akhir.</p>

  <details>
  <summary><h3>A. Keselamatan Operator Saat Inspeksi dan Penyiapan Sampel</h3></summary>

  <p><strong>Catatan:</strong> Mengendalikan bahaya debu halus, bahan kimia penetran, dan radiasi sinar-X di area QC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi APD dan proteksi ruang yang wajib pada tiap stasiun inspeksi AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Area blasting/depowdering: respirator P100, sarung tangan, dan ekstraksi debu</li>
    <li>Area uji PT: sarung tangan nitril, ventilasi uap pelarut, dan pelindung mata</li>
    <li>Area RT/CT scan: ruang perisai radiasi berizin, interlock pintu, dan dosimeter personel</li>
    <li>Area potong sampel metalografi: pelindung mata dan penjepit aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki pengendalian risiko: eliminasi → substitusi → rekayasa → administratif → APD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan interlock teknis dan ventilasi tertutup di atas ketergantungan pada APD semata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang X-Ray CT dilengkapi lampu peringatan merah dan interlock pintu yang langsung memutus sinar-X bila pintu terbuka. Latihan: alat pantau pribadi apa yang wajib dikenakan operator di area pengujian radiografi/CT? (Kunci: dosimeter radiasi). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Regulasi keselamatan radiasi nasional berada pada otoritas resmi setempat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur inspeksi Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan bahan kimia uji PT yang mudah terbakar tepat di dekat area gerinda percikan api.</p>

  </details>

  <details>
  <summary><h3>B. Integritas Data Inspeksi dan Larangan Manipulasi Laporan</h3></summary>

  <p><strong>Catatan:</strong> Menjaga kejujuran teknis agar data hasil uji tidak pernah diubah untuk mengejar target kirim.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kontrol hak akses digital sehingga data mentah uji tidak dapat ditimpa diam-diam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci berkas mentah hasil CMM, CT scan, dan uji tarik sebagai read-only</li>
    <li>Dilarang keras mengulang uji kupon terus-menerus hanya untuk 'memilih angka yang lulus' (test to pass)</li>
    <li>Jika uji ulang memang sah (misal sampel meleset di ragum), catat hasil gagal awal dan alasan teknisnya</li>
    <li>Audit acak integritas log oleh manajer mutu independen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip Data Integrity ALCOA+ (Attributable, Legible, Contemporaneous, Original, Accurate).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap koreksi laporan wajib menyimpan rekam jejak siapa yang mengubah, kapan, dan alasannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spesimen tarik patah di luar daerah ukur (di rahang cekam); hasil dicatat tidak valid dengan foto bukti dan diuji ulang memakai sampel cadangan resmi. Latihan: mengapa praktik menguji ulang tanpa mencatat hasil gagal awal dilarang keras dalam QA? (Kunci: melanggar integritas data dan menyembunyikan masalah proses nyata). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek sanksi hukum pidana pemalsuan dokumen berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kredibilitas CoC Bab 10.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan tim produksi menekan target pengiriman dengan mengedit angka laporan QC.</p>

  </details>

  <details>
  <summary><h3>C. Pemisahan Wewenang Produksi dan Penjaminan Mutu (QA)</h3></summary>

  <p><strong>Catatan:</strong> Menjamin keputusan lulus/tolak komponen bebas dari konflik kepentingan jadwal pengiriman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kewenangan berhenti produksi (stop-line authority) bagi personel QA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tim QA harus melapor terpisah dari manajer target produksi</li>
    <li>Inspektor berwenang menghentikan batch saat ditemukan cacat kritis berulang</li>
    <li>Keputusan konsesi tetap membutuhkan tinjauan rekayasa dan izin pelanggan</li>
    <li>Budaya keselamatan di atas kecepatan pengiriman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stop-line authority adalah hak resmi menghentikan lini saat ancaman mutu/keselamatan muncul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat setiap penghentian lini sebagai peluang perbaikan sistem, bukan alasan hukuman personel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inspektor QA menahan pengiriman 30 katup pada hari Jumat karena indikasi retak tipis di uji PT meskipun manajer jadwal mendesak kirim segera. Latihan: mengapa fungsi QA sebaiknya tidak berada di bawah tekanan langsung target volume produksi? (Kunci: menjaga objektivitas keputusan lulus/tolak komponen). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur organisasi korporasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur MRB Bab 8.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan wewenang tunggal kepada supervisor shift produksi untuk menyetujui NCR kritis.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi Risiko Kegagalan Produk di Lapangan</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan data cacat mikro dengan potensi dampak keselamatan serta reputasi merek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan penilaian risiko sederhana sebelum menyetujui perubahan inspeksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung eksposur risiko bila suatu jenis cacat lolos ke pelanggan (escape risk)</li>
    <li>Komponen berisiko cedera wajib memiliki lapisan pertahanan inspeksi ganda (redundant checks)</li>
    <li>Pantau laporan garansi atau kegagalan lapangan untuk dikembalikan ke tim desain</li>
    <li>Perbarui acceptance criteria berdasarkan temuan performa nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat risiko R = Dampak Kegagalan (Severity) × Peluang Lolos Deteksi (Occurrence × Detection).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak boleh melonggarkan frekuensi inspeksi bila riwayat escape risk masih &gt;0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen pengunci kursi penumpang menggunakan pemeriksaan ganda (PT dan CT scan) untuk menurunkan peluang cacat lolos mendekati nol. Latihan: sebutkan contoh penerapan pertahanan ganda (redundant checks) pada inspeksi AM kritis. (Kunci: menggabungkan PT permukaan dan CT internal). (Sumber: ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications; ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis keamanan sistem FTA/FMECA dirgantara penuh merujuk ke standar khusus industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian risiko menuju implementasi QMS Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus tahap CT scan untuk menghemat biaya tanpa menggantinya dengan pengujian setara.</p>

  </details>

  <details>
  <summary><h3>E. Kepatuhan Standar Industri Khusus (Medis, Dirgantara, Otomotif)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana ISO/ASTM 52920:2023 menempel melengkapi standar QMS sektoral.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan pasangan standar QMS sektoral yang tepat untuk empat industri besar pengguna AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Industri umum: ISO 9001 + ISO/ASTM 52920:2023</li>
    <li>Dirgantara: EN/AS 9100 + ISO/ASTM 52920:2023 + ISO/ASTM 52904:2024</li>
    <li>Alat medis: ISO 13485 + ISO/ASTM 52920:2023</li>
    <li>Otomotif: IATF 16949 + ISO/ASTM 52920:2023</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aditif terhadap QMS eksisting (bukan menggantikan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemetaan klausul (gap analysis) untuk menutup celah spesifik AM di dalam QMS lama perusahaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik alat bedah yang sudah bersertifikat ISO 13485 menambahkan prosedur kontrol serbuk, kupon saksi, dan validasi IQ/OQ/PQ dari ISO/ASTM 52920:2023. Latihan: standar QMS induk mana yang lazim dipasangkan dengan ISO/ASTM 52920:2023 untuk sektor dirgantara? (Kunci: EN/AS 9100). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites; ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan registrasi edar alat medis nasional dirujuk ke otoritas kesehatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar peta jalan implementasi Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap memiliki sertifikat ISO 9001 umum otomatis membuktikan proses AM telah terkualifikasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Membangun Sistem Kontrol Kualitas AM di Perusahaan</h2></summary>

<p><strong>Catatan:</strong> Menyajikan peta jalan bertahap dari nol hingga kesiapan audit sertifikasi situs produksi AM.</p>

  <details>
  <summary><h3>A. Analisis Celah (Gap Analysis) Terhadap ISO/ASTM 52920:2023</h3></summary>

  <p><strong>Catatan:</strong> Memetakan jarak antara praktik produksi saat ini dan persyaratan standar industri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi prioritas perbaikan terbesar berdasarkan hasil audit mandiri awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai setiap area: lingkungan, bahan, parameter mesin, pasca-proses, uji, SDM, dan dokumen</li>
    <li>Kelompokkan celah menjadi Kritis (wajib segera), Mayor (sebelum sertifikasi), dan Minor</li>
    <li>Susun rencana anggaran untuk alat ukur, kalibrasi, atau pelatihan yang kurang</li>
    <li>Tetapkan jadwal pencapaian per kuartal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesiapan QMS AM = (jumlah butir terpenuhi / total butir evaluasi) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fokuskan sumber daya bulan pertama pada celah kritis seperti ketiadaan kalibrasi sensor dan nomor lot bahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit awal mengungkap ketiadaan prosedur pengayakan serbuk dan tidak adanya kupon saksi vertikal Z; kedua butir langsung menjadi prioritas #1. Latihan: area mana yang lazim menjadi celah kritis pertama pada bengkel AM baru? (Kunci: ketiadaan kalibrasi sensor, catatan lot serbuk, dan dokumentasi IQ/OQ/PQ). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsultasi sertifikasi pihak ketiga tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik awal implementasi praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mendaftar audit sertifikasi eksternal sebelum menutup celah kritis dasar.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan Kebutuhan Alat Ukur In-House vs Lab Eksternal</h3></summary>

  <p><strong>Catatan:</strong> Mengatur investasi belanja modal QA agar proporsional dengan volume dan kelas kekritisan komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih alat inspeksi dasar yang wajib dimiliki internal dibanding layanan NDT/lab sewa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wajib internal: kaliper/mikrometer terkalibrasi, pin gauge, timbangan Archimedes, profilometer sederhana</li>
    <li>Evaluasi sewa/outsourcing: X-Ray CT scan, uji tarik universal, HIP, dan analisis kimia LECO</li>
    <li>Hitung titik impas volume uji sebelum membeli mesin mahal seperti CMM atau CT</li>
    <li>Pastikan setiap lab eksternal memiliki akreditasi ISO/IEC 17025</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik impas pembelian alat N_buy = biaya sewa tahunan vs depresiasi + kalibrasi internal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan laboratorium terakreditasi eksternal untuk layanan mahal berfrekuensi rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel AM kecil membeli kit Archimedes dan pin gauge internal (USD 2.500), namun menyewa layanan CT scan dan uji tarik ke laboratorium terakreditasi tiap kali ada kualifikasi batch. Latihan: layanan uji mana yang umumnya lebih hemat disewa ke lab luar bagi bengkel skala kecil? (Kunci: X-Ray CT scan dan uji kimia/fatigue lengkap). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites; Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis leasing keuangan alat ukur.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pertimbangan biaya mutu Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli mesin X-Ray CT bernilai ratusan ribu dolar sebelum memiliki volume produksi tetap.</p>

  </details>

  <details>
  <summary><h3>C. Menulis SOP Inspeksi dan Instruksi Kerja Bergambar</h3></summary>

  <p><strong>Catatan:</strong> Membuat panduan ringkas yang jelas di meja kerja agar seluruh shift memeriksa dengan standar sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur satu lembar instruksi kerja visual untuk inspeksi rutin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan foto asli contoh 'LULUS' dan 'TOLAK' langsung di samping teks singkat</li>
    <li>Sebutkan alat ukur spesifik, toleransi tepat, dan jumlah sampel</li>
    <li>Tulis langkah pencegahan kesalahan umum (misal bersihkan gelembung di Archimedes)</li>
    <li>Berikan nomor dokumen terkendali dan tanggal berlaku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standard Operating Procedure (SOP) dan Work Instruction (WI) visual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji coba instruksi kerja dengan operator baru untuk memastikan tak ada kalimat ambigu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: WI Archimedes satu halaman menampilkan foto sampel kering, cara memiringkan di air untuk melepas gelembung, rumus hitung, dan ambang lulus 99,2%. Latihan: mengapa foto contoh 'lulus' dan 'tolak' sangat efektif pada instruksi kerja visual? (Kunci: menyamakan persepsi antar-shift dan mengurangi salah tafsir inspeksi). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem kontrol dokumen elektronik (DMS) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang konsistensi operasional harian.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis SOP berpuluh-puluh halaman penuh paragraf rapat tanpa gambar yang akhirnya tak dibaca operator.</p>

  </details>

  <details>
  <summary><h3>D. Melakukan Audit Internal dan Simulasi Audit Pelanggan</h3></summary>

  <p><strong>Catatan:</strong> Menguji kesiapan sistem mutu sendiri sebelum auditor eksternal datang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan audit internal berbasis sampel satu nomor seri komponen secara menyeluruh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih secara acak 2 nomor seri komponen dari pengiriman bulan lalu</li>
    <li>Telusuri mundur: CoC → hasil uji/CMM → traveler → log mesin → CoA serbuk → file CAD</li>
    <li>Periksa langsung kesesuaian fisik area karantina dan label kalibrasi alat</li>
    <li>Catat temuan kecil dan tutup melalui CAPA sebelum audit resmi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit vertical tracing dari produk jadi mundur hingga bahan baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika seluruh dokumen ditemukan utuh dan sesuai fisik dalam waktu &lt;15 menit, kesiapan audit dinilai baik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulasi audit internal menemukan 1 label kalibrasi timbangan hampir kedaluwarsa minggu depan sehingga segera dijadwalkan ulang sebelum auditor pelanggan tiba. Latihan: sebutkan arah penelusuran dalam simulasi audit 'vertical tracing'. (Kunci: dari nomor seri komponen/CoC mundur hingga bahan baku/CoA dan file CAD). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikasi auditor internal ISO 9001 resmi mengacu pada lembaga pelatihan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji keandalan digital thread Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem siap diaudit hanya karena seluruh file pernah diunggah ke server tanpa pernah dites telusur.</p>

  </details>

  <details>
  <summary><h3>E. Peta Jalan Perbaikan Berkelanjutan Mutu AM</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan data FPY, tren SPC, dan NCR untuk terus menekan biaya kegagalan dari tahun ke tahun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan target perbaikan terukur pada siklus tinjauan tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahun 1: stabilkan IQ/OQ/PQ, digital thread, dan inspeksi dasar (Archimedes + dimensi)</li>
    <li>Tahun 2: terapkan SPC rutin, pemantauan in-situ, dan penguatan pemasok</li>
    <li>Tahun 3: otomatisasi inspeksi scanner/CT dan sertifikasi penuh ISO/ASTM 52920:2023</li>
    <li>Rayakan dan bagikan penghematan biaya scrap kepada tim</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus Plan-Do-Check-Act (PDCA) untuk peningkatan mutu berkelanjutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan maksimal 3 prioritas perbaikan besar per tahun agar fokus sumber daya terjaga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perusahaan berhasil menurunkan tingkat scrap dari 8% di tahun pertama menjadi 2,1% di tahun kedua berkat pembersihan optik terjadwal dan kontrol rasio serbuk. Latihan: sebutkan 4 tahap siklus perbaikan berkelanjutan klasik PDCA. (Kunci: Plan, Do, Check, Act). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen perubahan budaya organisasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup implementasi menuju checklist akhir Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengejar otomatisasi AI mahal sebelum prosedur dasar kalibrasi dan pembersihan stabil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Daftar Uji Kesiapan Akhir Kontrol Kualitas AM</h2></summary>

<p><strong>Catatan:</strong> Menyatukan seluruh syarat standar, inspeksi, NDT, kualifikasi, dan dokumentasi ke dalam satu gerbang pelepasan akhir Buku 18.</p>

  <details>
  <summary><h3>A. Verifikasi Kepatuhan Standar dan Batas Cakupan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan acuan edisi standar mutakhir dipakai benar dan batas ke Buku 28 serta lab material bersih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfirmasi seluruh acuan edisi standar terkini sebelum pelepasan sistem mutu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO/ASTM 52920:2023 telah diterapkan sebagai payung kualifikasi proses dan situs</li>
    <li>ISO/ASTM 52904:2024 dipakai khusus untuk kendali PBF logam aplikasi kritis</li>
    <li>Batas ke Buku 28 (CMM rinci) dan rumpun Pengujian Material (lab penuh) terdokumentasi rapi</li>
    <li>Persyaratan pemesanan merujuk ISO/ASTM 52901 dan artifact geometris merujuk ISO/ASTM 52902</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa keselarasan standar versi aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau ulang pembaruan edisi ISO/ASTM setiap 12 bulan sekali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dokumen manual mutu perusahaan telah memperbarui rujukan lama menjadi ISO/ASTM 52920:2023 dan ISO/ASTM 52904:2024. Latihan: standar mana yang menjadi payung utama kualifikasi situs produksi AM industri? (Kunci: ISO/ASTM 52920:2023). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites; ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memverifikasi keselarasan edisi standar teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan kembali fondasi Bab 1 ke penutup buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menyimpan rujukan draft standar bertahun lama di dokumen kontrak resmi.</p>

  </details>

  <details>
  <summary><h3>B. Checklist Inspeksi Dimensi, Densitas, dan NDT</h3></summary>

  <p><strong>Catatan:</strong> Memastikan metode uji fisik cocok dengan kelas kekritisan dan batas resolusi alat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit kesiapan seluruh prosedur pengujian sebelum batch kritis dirilis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh fitur CTQ memiliki batas toleransi jelas (as-built vs as-machined) dan alat ukur terkalibrasi</li>
    <li>Uji Archimedes dijalankan dengan kontrol suhu fluida, pencegahan gelembung, dan rho_theo valid</li>
    <li>Laporan X-Ray CT wajib mencantumkan ukuran voxel dan evaluasi bentuk/lokasi cacat kritis</li>
    <li>Pengujian PT/UT/RT dilakukan oleh inspektor berkualifikasi pada kondisi permukaan sesuai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan uji gabungan (Dimensi + Densitas + NDT + Kupon).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada kriteria samar seperti 'bebas cacat' tanpa angka batas ukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum merilis lot katup Kelas B, seluruh hasil CMM, Archimedes &gt;= 99,2%, uji PT bebas retak, dan kupon tarik telah terlampir lengkap. Latihan: parameter apa yang wajib tertulis pada laporan CT scan agar batas deteksi bisa diaudit? (Kunci: ukuran voxel / resolusi pemindaian). (Sumber: Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092); ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit akreditasi ISO 17025 laboratorium luar.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum inti teknis Bab 3 hingga Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui laporan NDT tanpa memverifikasi kondisi kekasaran permukaan komponen saat diuji.</p>

  </details>

  <details>
  <summary><h3>C. Checklist Kualifikasi IQ/OQ/PQ dan SPC</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi bukti kestabilan jangka panjang mesin, proses, dan hasil batch.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh rekaman kualifikasi aktif dan tren SPC bebas sinyal bahaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>IQ/OQ/PQ lengkap dan ditandatangani (termasuk peralatan ayak/tungku pendukung)</li>
    <li>Cpk dimensi kritis memenuhi target &gt;= 1,33 pada produksi seri</li>
    <li>Tidak ada perubahan parameter/pemasok tanpa evaluasi ulang (MoC)</li>
    <li>Seluruh shift dioperasikan oleh personel tersertifikasi (R_comp = 100%)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status kualifikasi aktif (Qualified State).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Apabila terjadi perbaikan besar pada sumber laser atau tungku, status turun sementara hingga re-qualification lulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh 3 batch PQ bracket lulus dan bagan kendali SPC aktif tanpa tren mencurigakan selama 12 batch berikutnya. Latihan: apa yang harus dilakukan bila pemasok serbuk diganti setelah proses lulus PQ? (Kunci: jalankan Management of Change dan re-qualification yang sesuai). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan perangkat lunak SPC.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 11 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan status qualified setelah mengganti jenis firmware slicer tanpa pengujian ulang.</p>

  </details>

  <details>
  <summary><h3>D. Checklist Traceability, NCR/CAPA, dan Etika Data</h3></summary>

  <p><strong>Catatan:</strong> Memastikan rantai bukti dokumen mutu utuh, objektif, dan siap diaudit kapan saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit kelengkapan arsip digital thread dan pemisahan wewenang QA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Digital thread 100% utuh dari CoA serbuk hingga CoC pengiriman</li>
    <li>Arsip log dan data CT dicadangkan ganda sesuai masa retensi kontrak</li>
    <li>Area karantina fisik dan alur NCR/CAPA aktif dengan verifikasi efektivitas</li>
    <li>Prinsip data integrity (ALCOA+) dan wewenang stop-line QA dipatuhi penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integritas arsip mutu dan objektivitas keputusan rilis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan simulasi audit telusur cepat sebelum menyetujui kesiapan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh rekaman batch tersimpan rapi sebagai read-only dan setiap konsesi MRB memiliki persetujuan tertulis pelanggan. Latihan: sebutkan 2 prinsip utama etika data pada inspeksi mutu AM. (Kunci: data asli tak boleh ditimpa/dimanipulasi dan semua uji ulang harus mencatat hasil awal). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Ketentuan hukum retensi pajak berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 10, Bab 14, dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus log kegagalan uji awal agar persentase lulus tampak 100% di audit.</p>

  </details>

  <details>
  <summary><h3>E. Penutupan Gerbang Mutu Buku 18 dan Transisi ke Buku 19</h3></summary>

  <p><strong>Catatan:</strong> Gerbang verifikasi akhir penutup Buku 18 sebelum rangkaian seri beralih ke bahan AM lanjutan (Buku 19).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup evaluasi kesiapan kontrol kualitas AM secara menyeluruh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh 5 pilar (Standar, Inspeksi, Kualifikasi/SPC, Traceability/Etika, K3) berstatus LULUS</li>
    <li>Seluruh NCR kritis dan celah audit internal telah ditutup terverifikasi</li>
    <li>Katalog cacat internal siap membantu evaluasi tantangan material baru</li>
    <li>Pemahaman kontrol mutu siap diterapkan pada paduan menantang di Buku 19</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status Go-Live QA AM: SIAP PRODUKSI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahan rilis pengiriman apabila satu saja pilar keselamatan atau NDT kritis belum tuntas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini AM telah mengantongi kesiapan lengkap kontrol kualitas (Cpk = 1,45, D_trace = 100%, ISO/ASTM 52920:2023 terpenuhi) dan siap menerima paduan lanjut seperti Inconel 718 serta keramik di Buku 19. Latihan: sebutkan 5 pilar penentu kelulusan akhir gerbang mutu Buku 18. (Kunci: standar/batas, inspeksi/NDT, kualifikasi/SPC, traceability/etika, dan K3). (Sumber: ISO/ASTM 52920:2023, Additive manufacturing — Qualification principles — Requirements for industrial AM processes and production sites; ISO/ASTM 52904:2024, Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications; Trans. Can. Soc. Mech. Eng. 50:1-9 (2026), Evaluating different methods to measure porosity in AM metals (doi.org/10.1139/tcsme-2025-0092)).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 18; pembahasan material AM lanjutan (Al, Ti, Ni, Inconel, keramik, komposit) dilanjutkan pada Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menyerahkan tongkat estafet rangkaian Manufaktur Aditif ke Buku 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasuki produksi paduan logam mahal berisiko retak (Buku 19) tanpa sistem kontrol kualitas dasar yang stabil.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Standar Rujukan</h2></summary>
<ul>
  <li>ISO/ASTM. (2023). <em>ISO/ASTM 52920:2023 — Additive manufacturing — Qualification principles — Requirements for industrial additive manufacturing processes and production sites</em> (terbit 28 Juni 2023). https://standards.iteh.ai/catalog/standards/iso/7936bc5f-2cce-4bab-8598-1dfcaad4d87b/iso-astm-52920-2023</li>
  <li>ISO/ASTM. (2024). <em>ISO/ASTM 52904:2024 — Additive manufacturing — Process characteristics and performance — Practice for metal PBF for critical applications</em>. https://standards.iteh.ai/catalog/standards/cen/27c93706-096e-416c-aa9e-2a28cc3df842/en-iso-astm-52904-2024</li>
  <li>ISO/ASTM. (2021). <em>ISO/ASTM 52900:2021 — Additive manufacturing — Fundamentals and vocabulary</em>; serta <em>ISO/ASTM 52901</em> dan <em>ISO/ASTM 52902</em>. https://edufacturing.com/3d-printing-standards/</li>
  <li>Transactions of the Canadian Society for Mechanical Engineering. (2026). <em>Evaluating different methods to measure porosity in fused filament fabricated metals</em>, 50:1–9. https://cdnsciencepub.com/doi/10.1139/tcsme-2025-0092</li>
  <li>Qualified AM GmbH. (2023). <em>ISO/ASTM 52920:2023 AM Qualification Requirements Overview</em>. https://qualifiedam.com/standard/iso-astm-52920-2023/</li>
</ul>
</details>
