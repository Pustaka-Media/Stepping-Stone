<h1>Arus yang Mencurigakan: MCSA dan Analisis Motor</h1>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> Motor current signature analysis (MCSA): prinsip analisis spektrum arus motor; deteksi broken rotor bar, eccentricity, winding problems, beban tidak seimbang, cavitation pompa sekilas; insulation resistance (IR) dan polarization index (PI); kapan MCSA dipilih dibanding getaran; integrasi dengan Buku 33 (Rekayasa Terapan dan Keandalan). TIDAK membahas desain motor dan teori elektromagnet (milik bidang 04 KELISTRIKAN), tidak membahas proteksi motor penuh dan relay (milik bidang 04 KELISTRIKAN), dan tidak membahas desain belitan maupun perancangan VFD.</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
  <li>ISO 20958:2013, <em>Condition monitoring and diagnostics of machine systems — Electrical signature analysis of three-phase induction motors</em> (sideband <em>f</em><sub>1</sub>(1 &plusmn; 2<em>s</em>), ambang indikasi batang rotor patah sekitar &minus;50 dB terhadap fundamental).</li>
  <li>IEEE 43-2013, <em>Recommended Practice for Testing Insulation Resistance of Electric Machinery</em> (PI = IR<sub>10</sub>/IR<sub>1</sub> &ge; 2,0 untuk kelas B/F/H; koreksi suhu ke 40 &deg;C).</li>
  <li>Buku 33 (Rekayasa Terapan dan Keandalan), integrasi analisis getaran dengan diagnostik arus motor.</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan MCSA dan Uji Tahanan Isolasi dalam PdM Motor</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan peran analisis spektrum arus motor (MCSA) secara online dan uji IR/PI secara offline sesuai ISO 20958:2013 serta IEEE 43-2013.</p>
  <details>
  <summary><h3>A. Posisi MCSA pada pemeliharaan motor induksi tiga fasa</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Posisi MCSA pada pemeliharaan motor induksi tiga fasa pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Posisi MCSA pada pemeliharaan motor induksi tiga fasa secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Motor sebagai transduser: anomali listrik dan beban mekanik termodulasi pada arus stator beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Posisi MCSA pada pemeliharaan motor induksi tiga fasa mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Motor sebagai transduser: anomali listrik dan beban mekanik termodulasi pada arus stator. 2. Periksa ketidakseimbangan arus dan tegangan tiga fasa secara serentak untuk mengonfirmasi temuan A. Posisi MCSA pada pemeliharaan motor induksi tiga fasa berasal dari gangguan stator atau sumber PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dengan menjepit tang arus (CT) pada kabel fasa di dalam panel MCC, motor bawah air atau di zona berbahaya dapat dipantau dari ruang kontrol. <em>Latihan:</em> Sebutkan tiga jenis motor atau lokasi pemasangan yang sangat diuntungkan oleh pemantauan MCSA jarak jauh.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 1.A berada pada operasional posisi MCSA pada pemeliharaan motor induksi tiga fasa (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Buku 33 untuk perbandingan metode getaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap MCSA hanya dapat dilakukan langsung di bodi mesin.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan pengujian online (MCSA/ESA) dan offline (IR/PI)</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Perbedaan pengujian online (MCSA/ESA) dan offline (IR/PI) mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Perbedaan pengujian online (MCSA/ESA) dan offline (IR/PI) secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Online: saat motor berbeban (&ge;70% nominal); offline: saat motor berhenti dan terisolasi penuh dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Perbedaan pengujian online (MCSA/ESA) dan offline (IR/PI) meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Online: saat motor berbeban (&ge;70% nominal); offline: saat motor berhenti dan terisolasi penuh. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada B. Perbedaan pengujian online (MCSA/ESA) dan offline (IR/PI).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> MCSA menangkap retak batang rotor dan eksentrisitas saat beroperasi, sedangkan uji IR/PI mengukur kelembapan dan degradasi isolasi belitan. <em>Latihan:</em> Kelompokkan enam jenis gejala kerusakan motor ke dalam uji online atau uji offline.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 1.B membahas perbedaan pengujian online (MCSA/ESA) dan offline (IR/PI) sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Memisahkan prosedur online pada Bab 4–7 dari uji offline IR/PI pada Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencoba menangkap batang rotor retak hanya dengan megger tahanan isolasi.</p>
  </details>
  <details>
  <summary><h3>C. Peluang deteksi dini pada kurva P-F motor industri</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Peluang deteksi dini pada kurva P-F motor industri pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Peluang deteksi dini pada kurva P-F motor industri (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Indikasi sideband rotor patah sering muncul jauh sebelum getaran poros dan panas bodi meningkat tajam beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Peluang deteksi dini pada kurva P-F motor industri selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Indikasi sideband rotor patah sering muncul jauh sebelum getaran poros dan panas bodi meningkat tajam. 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik C. Peluang deteksi dini pada kurva P-F motor industri untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Tren amplitudo sideband &minus;56 dB ke &minus;45 dB dalam 6 bulan memberi waktu cukup untuk menyiapkan rotor cadangan saat shutdown. <em>Latihan:</em> Hitung selisih waktu respons jika anomali arus muncul pada minggu ke-4 dari total 24 minggu sebelum gagal.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 1.C membatasi diri pada praktik peluang deteksi dini pada kurva P-F motor industri (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemantauan suhu di Buku 35 dan vibrasi di Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menunggu motor gagal start baru melakukan pemeriksaan arus pertama kali.</p>
  </details>
  <details>
  <summary><h3>D. Ruang lingkup standar ISO 20958:2013 dan IEEE 43-2013</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Ruang lingkup standar ISO 20958:2013 dan IEEE 43-2013 mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Ruang lingkup standar ISO 20958:2013 dan IEEE 43-2013 (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan ISO 20958:2013 mengatur ESA motor induksi tiga fasa; IEEE 43-2013 mengatur uji IR &amp; PI dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Ruang lingkup standar ISO 20958:2013 dan IEEE 43-2013 dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. ISO 20958:2013 mengatur ESA motor induksi tiga fasa; IEEE 43-2013 mengatur uji IR &amp; PI. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. Ruang lingkup standar ISO 20958:2013 dan IEEE 43-2013.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Mengacu dua standar ini memastikan ambang evaluasi sideband dan batas PI seragam antar analis dan vendor. <em>Latihan:</em> Sebutkan satu contoh parameter yang dibakukan oleh ISO 20958:2013 dan satu oleh IEEE 43-2013.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 1.D khusus mencakup terapan ruang lingkup standar ISO 20958:2013 dan IEEE 43-2013 untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar tata kelola mutu program Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menetapkan ambang lulus/gagal berdasarkan tebakan pribadi tanpa rujukan standar.</p>
  </details>
  <details>
  <summary><h3>E. Batas kewenangan dengan bidang 04 KELISTRIKAN</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Batas kewenangan dengan bidang 04 KELISTRIKAN pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Batas kewenangan dengan bidang 04 KELISTRIKAN terhadap batas kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Fokus Buku 37 ialah diagnostik kondisi mesin; desain belitan dan setelan proteksi relay berada di bidang 04 beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Batas kewenangan dengan bidang 04 KELISTRIKAN merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fokus Buku 37 ialah diagnostik kondisi mesin; desain belitan dan setelan proteksi relay berada di bidang 04. 2. Periksa ketidakseimbangan arus dan tegangan tiga fasa secara serentak untuk mengonfirmasi temuan E. Batas kewenangan dengan bidang 04 KELISTRIKAN berasal dari gangguan stator atau sumber PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat ditemukan arus tak seimbang berat atau IR sangat rendah, analis menyerahkan tindak lanjut perbaikan kelistrikan ke insinyur listrik. <em>Latihan:</em> Jelaskan perbedaan peran antara analis PdM dan insinyur proteksi listrik pada kejadian trip motor.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 1.E dibatasi pada evaluasi batas kewenangan dengan bidang 04 kelistrikan (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi Batas Cakupan Buku 37.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengubah setelan relay beban lebih sendiri tanpa perhitungan koordinasi bidang 04.</p>
  </details>
  <details>
  <summary><h3>F. Struktur biaya awal dan manfaat bagi pabrik menengah</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Struktur biaya awal dan manfaat bagi pabrik menengah mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Struktur biaya awal dan manfaat bagi pabrik menengah (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Satu alat uji ESA/MCSA portabel dapat memindai puluhan motor dari satu ruang panel MCC terpusat dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Struktur biaya awal dan manfaat bagi pabrik menengah mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Satu alat uji ESA/MCSA portabel dapat memindai puluhan motor dari satu ruang panel MCC terpusat. 2. Susun urutan bukti dari pengujian MCC hingga verifikasi pasca-overhaul untuk menutup analisis F. Struktur biaya awal dan manfaat bagi pabrik menengah secara tuntas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Waktu inspeksi per motor berkurang drastis dibanding membuka akses fisik mesin di area tinggi atau panas. <em>Latihan:</em> Sebutkan dua penghematan operasional dari pemantauan terpusat di ruang panel MCC.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 1.F berada pada operasional struktur biaya awal dan manfaat bagi pabrik menengah (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar evaluasi ekonomi program pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membeli instrumen canggih tanpa memetakan daftar motor kritis yang akan dipantau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Dasar Kelajuan Sinkron, Slip, dan Spektrum Arus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca rumus kecepatan sinkron, slip rotor, dan resolusi frekuensi FFT yang wajib dikuasai sebelum membaca puncak sideband.</p>
  <details>
  <summary><h3>A. Kecepatan sinkron dan jumlah kutub motor AC</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Kecepatan sinkron dan jumlah kutub motor AC dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Kecepatan sinkron dan jumlah kutub motor AC (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca <em>n</em><sub>s</sub> = (120 &middot; <em>f</em><sub>1</sub>) / <em>P</em> [RPM] secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>n</em><sub>s</sub> = kecepatan sinkron (RPM); <em>f</em><sub>1</sub> = frekuensi jala-jala/suplai (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. <em>n</em><sub>s</sub> = (120 &middot; <em>f</em><sub>1</sub>) / <em>P</em> [RPM]. 2. Catat arus, tegangan, RPM aktual, dan hasil evaluasi A. Kecepatan sinkron dan jumlah kutub motor AC merujuk panduan ISO 20958:2013 agar data dapat ditelusuri ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor 4 kutub pada jaringan <em>f</em><sub>1</sub> = 50 Hz memiliki kecepatan sinkron <em>n</em><sub>s</sub> = (120 &times; 50) / 4 = 1.500 RPM. <em>Latihan:</em> Hitung kecepatan sinkron untuk motor 2 kutub, 6 kutub, dan 8 kutub pada frekuensi jala-jala 50 Hz.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 2.A membatasi diri pada praktik kecepatan sinkron dan jumlah kutub motor AC (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak perhitungan slip pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memasukkan kecepatan pelat nama (mis. 1.475 RPM) sebagai kecepatan sinkron.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan slip (s) dan frekuensi slip</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Perhitungan slip (s) dan frekuensi slip sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Perhitungan slip (s) dan frekuensi slip secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada <em>s</em> = (<em>n</em><sub>s</sub> &minus; <em>n</em><sub>r</sub>) / <em>n</em><sub>s</sub>; frekuensi slip <em>f</em><sub>s</sub> = <em>s</em> &middot; <em>f</em><sub>1</sub> serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>n</em><sub>s</sub> = kecepatan sinkron (RPM); <em>n</em><sub>r</sub> = kecepatan aktual rotor (RPM); <em>f</em><sub>1</sub> = frekuensi jala-jala/suplai (Hz); <em>f</em><sub>s</sub> = frekuensi slip (Hz); <em>s</em> = slip rotor tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: <em>s</em> = (<em>n</em><sub>s</sub> &minus; <em>n</em><sub>r</sub>) / <em>n</em><sub>s</sub>; frekuensi slip <em>f</em><sub>s</sub> = <em>s</em> &middot; <em>f</em><sub>1</sub>. 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik B. Perhitungan slip (s) dan frekuensi slip untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika motor 4 kutub (1.500 RPM) berputar pada 1.470 RPM pada beban uji, maka <em>s</em> = (1.500 &minus; 1.470) / 1.500 = 0,02 (2,0%) dan <em>f</em><sub>s</sub> = 0,02 &times; 50 = 1,0 Hz. <em>Latihan:</em> Hitung nilai slip dan <em>f</em><sub>s</sub> bila motor 2 kutub 50 Hz berputar pada 2.940 RPM.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 2.B khusus mencakup terapan perhitungan slip (s) dan frekuensi slip untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan letak tepat sideband batang rotor patah pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan slip pelat nama beban penuh saat motor sedang berjalan pada beban 50%.</p>
  </details>
  <details>
  <summary><h3>C. Skala logaritmik dB terhadap fundamental arus</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Skala logaritmik dB terhadap fundamental arus dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Skala logaritmik dB terhadap fundamental arus secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca <em>L</em><sub>dB</sub> = 20 log<sub>10</sub>(<em>I</em><sub>sb</sub> / <em>I</em><sub>1</sub>) [dB] secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>I</em><sub>sb</sub>, <em>I</em><sub>1</sub> = amplitudo arus sideband dan fundamental (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. <em>L</em><sub>dB</sub> = 20 log<sub>10</sub>(<em>I</em><sub>sb</sub> / <em>I</em><sub>1</sub>) [dB]. 2. Catat arus, tegangan, RPM aktual, dan hasil evaluasi C. Skala logaritmik dB terhadap fundamental arus merujuk panduan ISO 20958:2013 agar data dapat ditelusuri ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sideband arus sebesar 0,10 A pada motor berarus fundamental 100 A memiliki level 20 log<sub>10</sub>(0,001) = &minus;60 dB. <em>Latihan:</em> Hitung level dB jika amplitudo sideband terukur 0,50 A pada arus fundamental 50 A.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 2.C dibatasi pada evaluasi skala logaritmik db terhadap fundamental arus (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan amplitudo terukur dengan ambang &minus;50 dB ISO 20958:2013.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membaca spektrum skala linier sehingga puncak sideband kecil tertelan oleh puncak 50 Hz.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan resolusi frekuensi FFT (&Delta;f) dan durasi rekam</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Kebutuhan resolusi frekuensi FFT (&Delta;f) dan durasi rekam sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Kebutuhan resolusi frekuensi FFT (&Delta;f) dan durasi rekam (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada <em>&Delta;f</em> = 1 / <em>T</em><sub>rekam</sub> [Hz]; untuk memisahkan sideband 0,3–1 Hz dibutuhkan <em>&Delta;f</em> &le; 0,05–0,10 Hz serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>f</em> = resolusi frekuensi FFT (Hz); <em>T</em><sub>rekam</sub> = durasi perekaman sinyal (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: <em>&Delta;f</em> = 1 / <em>T</em><sub>rekam</sub> [Hz]; untuk memisahkan sideband 0,3–1 Hz dibutuhkan <em>&Delta;f</em> &le; 0,05–0,10 Hz. 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik D. Kebutuhan resolusi frekuensi FFT (&Delta;f) dan durasi rekam untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Untuk mencapai resolusi 0,05 Hz, waktu perekaman sinyal arus minimal adalah <em>T</em><sub>rekam</sub> = 1 / 0,05 = 20 detik. <em>Latihan:</em> Tentukan durasi perekaman minimum bila dikehendaki resolusi spektrum 0,02 Hz (20 mHz).</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 2.D berada pada operasional kebutuhan resolusi frekuensi FFT (&delta;f) dan durasi rekam (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan pengaturan instrumen uji pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari merekam arus hanya 2 detik sehingga sideband 0,5 Hz melebur bersama puncak 50 Hz.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh fungsi jendela (windowing) dan kebocoran spektral</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Pengaruh fungsi jendela (windowing) dan kebocoran spektral dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Pengaruh fungsi jendela (windowing) dan kebocoran spektral (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Gunakan jendela Hanning/Flattop untuk menekan kebocoran spektral dari puncak fundamental besar secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Pengaruh fungsi jendela (windowing) dan kebocoran spektral meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan jendela Hanning/Flattop untuk menekan kebocoran spektral dari puncak fundamental besar. 2. Verifikasi kecukupan resolusi frekuensi (Δf ≤ 0,05 Hz) supaya puncak berdekatan pada analisis E. Pengaruh fungsi jendela (windowing) dan kebocoran spektral tidak melebur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Tanpa windowing tepat, kaki puncak 50 Hz dapat menutupi sideband rendah di sekitarnya dan memicu alarm palsu. <em>Latihan:</em> Jelaskan mengapa puncak fundamental arus 50 Hz yang sangat dominan menuntut dinamika rentang dinamis tinggi.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 2.E membahas pengaruh fungsi jendela (windowing) dan kebocoran spektral sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keakuratan pengukuran spektrum pada Bab 4, Bab 5, dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan jendela rectangular sempit untuk memisahkan dua frekuensi berdekatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Instrumentasi Pengukuran Arus dan Protokol Keselamatan MCC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pemilihan tang arus (CT), syarat beban operasi, dan keselamatan kerja saat menyambungkan sensor di dalam panel listrik.</p>
  <details>
  <summary><h3>A. Pemilihan transformator arus (CT) presisi dan rentang dinamis</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Pemilihan transformator arus (CT) presisi dan rentang dinamis bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Pemilihan transformator arus (CT) presisi dan rentang dinamis (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Pastikan rasio lilitan, linearitas fase, dan tingkat derau CT memadai hingga pita &ge;2 kHz agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Pemilihan transformator arus (CT) presisi dan rentang dinamis merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Pastikan rasio lilitan, linearitas fase, dan tingkat derau CT memadai hingga pita &ge;2 kHz. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada A. Pemilihan transformator arus (CT) presisi dan rentang dinamis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penjepit CT dengan kesalahan fase besar dapat mengacaukan perhitungan analisis daya dan vektor Park pada ESA. <em>Latihan:</em> Sebutkan dua sifat CT yang penting saat mengukur harmonik tinggi untuk deteksi eksentrisitas.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 3.A dibatasi pada evaluasi pemilihan transformator arus (CT) presisi dan rentang dinamis (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan mutu data masukan bagi Bab 4, Bab 5, dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memakai tang ampere clamp meter sederhana untuk merekam gelombang FFT.</p>
  </details>
  <details>
  <summary><h3>B. Syarat beban minimum agar pengujian MCSA valid</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Syarat beban minimum agar pengujian MCSA valid pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Syarat beban minimum agar pengujian MCSA valid (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Usahakan beban operasi &ge;60%–75% nominal agar arus rotor dan slip cukup besar dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>s</em> = slip rotor tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Usahakan beban operasi &ge;60%–75% nominal agar arus rotor dan slip cukup besar. 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik B. Syarat beban minimum agar pengujian MCSA valid untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada beban sangat rendah (&lt;25%), slip terlalu kecil sehingga sideband batang rotor patah menempel rapat di 50 Hz dan sulit dipisahkan. <em>Latihan:</em> Mengapa menguji motor pompa pada kondisi katup tekan tertutup penuh tidak disarankan untuk MCSA?</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 3.B berada pada operasional syarat beban minimum agar pengujian MCSA valid (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari negatif palsu pada inspeksi Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menerbitkan status 'rotor sehat' dari pengujian motor tanpa beban.</p>
  </details>
  <details>
  <summary><h3>C. Pengambilan sinyal tiga fasa (arus + tegangan) untuk ESA penuh</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Pengambilan sinyal tiga fasa (arus + tegangan) untuk ESA penuh bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Pengambilan sinyal tiga fasa (arus + tegangan) untuk ESA penuh secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Ukur 3 arus fasa + 3 tegangan fasa secara serentak untuk memisahkan gangguan jaringan dari cacat motor agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Pengambilan sinyal tiga fasa (arus + tegangan) untuk ESA penuh meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Ukur 3 arus fasa + 3 tegangan fasa secara serentak untuk memisahkan gangguan jaringan dari cacat motor. 2. Periksa ketidakseimbangan arus dan tegangan tiga fasa secara serentak untuk mengonfirmasi temuan C. Pengambilan sinyal tiga fasa (arus + tegangan) untuk ESA penuh berasal dari gangguan stator atau sumber PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dengan ESA, harmonik tegangan masuk jala-jala dapat dibedakan dari harmonik yang dibangkitkan oleh motor sendiri. <em>Latihan:</em> Apa keunggulan menambah pengukuran tegangan dibandingkan analisis arus satu fasa saja?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 3.C membahas pengambilan sinyal tiga fasa (arus + tegangan) untuk ESA penuh sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari evaluasi ketidakseimbangan sumber pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menuduh motor rusak padahal distorsi berasal dari suplai harmonik pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Protokol keselamatan listrik dan koordinasi APD di panel MCC</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Protokol keselamatan listrik dan koordinasi APD di panel MCC pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Protokol keselamatan listrik dan koordinasi APD di panel MCC secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Pemasangan CT dilakukan personel listrik berwenang dengan PTW dan APD busur api sesuai kategori panel dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Protokol keselamatan listrik dan koordinasi APD di panel MCC selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Pemasangan CT dilakukan personel listrik berwenang dengan PTW dan APD busur api sesuai kategori panel. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. Protokol keselamatan listrik dan koordinasi APD di panel MCC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Gunakan CT terpasang permanen (bila tersedia) atau terminal uji arus agar pintu panel tidak perlu dibuka berulang kali. <em>Latihan:</em> Sebutkan tiga langkah keamanan wajib sebelum menjepitkan sensor arus di dalam kubikel MCC.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 3.D membatasi diri pada praktik protokol keselamatan listrik dan koordinasi APD di panel MCC (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti disiplin keselamatan kerja pabrik (bidang 04 KELISTRIKAN).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menjepitkan tang arus ke konduktor telanjang tanpa pengawasan dan APD tahan busur.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi kondisi stabil dan kecepatan putar aktual</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Verifikasi kondisi stabil dan kecepatan putar aktual bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Verifikasi kondisi stabil dan kecepatan putar aktual (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Catat beban arus (A), tegangan (V), dan putaran poros aktual (RPM) selama perekaman berlangsung agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Verifikasi kondisi stabil dan kecepatan putar aktual dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Catat beban arus (A), tegangan (V), dan putaran poros aktual (RPM) selama perekaman berlangsung. 2. Korelasikan modulasi arus rendah dengan data operasi peralatan yang digerakkan guna memastikan diagnosis E. Verifikasi kondisi stabil dan kecepatan putar aktual akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika beban berubah naik-turun cepat (seperti mesin press), gunakan rekaman rata-rata atau pilih jendela waktu beban paling stabil. <em>Latihan:</em> Bagaimana strategi akuisisi data bila motor menggerakkan beban berfluktuasi cepat?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 3.E khusus mencakup terapan verifikasi kondisi stabil dan kecepatan putar aktual untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat verifikasi pergeseran slip pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap semua garis di dekat 50 Hz berasal dari rotor tanpa mencatat putaran poros.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Deteksi Batang Rotor Patah (Broken Rotor Bar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara mendalam mekanisme pembentukan sideband akibat batang rotor patah atau retak cincin ujung sesuai ISO 20958:2013.</p>
  <details>
  <summary><h3>A. Fisika ketidaksimetrian arus rotor dan pembentukan sideband</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Fisika ketidaksimetrian arus rotor dan pembentukan sideband mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Fisika ketidaksimetrian arus rotor dan pembentukan sideband terhadap batas kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Frekuensi sideband batang rotor: <em>f</em><sub>brb</sub> = <em>f</em><sub>1</sub>(1 &plusmn; 2<em>s</em>) dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>f</em><sub>1</sub> = frekuensi jala-jala/suplai (Hz); <em>f</em><sub>brb</sub> = frekuensi sideband batang rotor patah (Hz); <em>s</em> = slip rotor tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Frekuensi sideband batang rotor: <em>f</em><sub>brb</sub> = <em>f</em><sub>1</sub>(1 &plusmn; 2<em>s</em>). 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik A. Fisika ketidaksimetrian arus rotor dan pembentukan sideband untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Untuk <em>f</em><sub>1</sub> = 50 Hz dan slip <em>s</em> = 0,02, sideband muncul di <em>f</em><sub>bawah</sub> = 48,0 Hz dan <em>f</em><sub>atas</sub> = 52,0 Hz. <em>Latihan:</em> Hitung frekuensi sideband bawah dan atas bila <em>f</em><sub>1</sub> = 50 Hz dan <em>s</em> = 0,015.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 4.A membahas fisika ketidaksimetrian arus rotor dan pembentukan sideband sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Inti standar diagnostik ISO 20958:2013.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengira sideband hanya muncul di sisi bawah saja dan mengabaikan puncak atas.</p>
  </details>
  <details>
  <summary><h3>B. Ambang evaluasi keparahan amplitudo sideband (ISO 20958:2013)</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Ambang evaluasi keparahan amplitudo sideband (ISO 20958:2013) pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Ambang evaluasi keparahan amplitudo sideband (ISO 20958:2013) (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Acuan umum: &lt;&minus;54 dB sehat; &minus;50 s.d. &minus;45 dB indikasi awal; &gt;&minus;40 dB indikasi berat/kritis beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Ambang evaluasi keparahan amplitudo sideband (ISO 20958:2013) selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Acuan umum: &lt;&minus;54 dB sehat; &minus;50 s.d. &minus;45 dB indikasi awal; &gt;&minus;40 dB indikasi berat/kritis. 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik B. Ambang evaluasi keparahan amplitudo sideband (ISO 20958:2013) untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika selisih puncak fundamental ke sideband menyempit dari 58 dB menjadi 44 dB, kerusakan batang rotor makin meluas. <em>Latihan:</em> Klasifikasikan tingkat keparahan motor bila sideband bawah berada pada &minus;47 dB terhadap fundamental.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 4.B membatasi diri pada praktik ambang evaluasi keparahan amplitudo sideband (ISO 20958:2013) (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan jadwal penghentian dan inspeksi visual rotor.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menunggu selisih menjadi 0 dB sebelum bertindak.</p>
  </details>
  <details>
  <summary><h3>C. Uji dua beban berbeda untuk membedakan cacat rotor vs beban</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Uji dua beban berbeda untuk membedakan cacat rotor vs beban mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Uji dua beban berbeda untuk membedakan cacat rotor vs beban (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Sideband batang rotor berpindah mengikuti perubahan slip; sideband beban mekanik tetap pada frekuensi poros dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>s</em> = slip rotor tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sideband batang rotor berpindah mengikuti perubahan slip; sideband beban mekanik tetap pada frekuensi poros. 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik C. Uji dua beban berbeda untuk membedakan cacat rotor vs beban untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat beban dinaikkan dari 50% ke 85%, slip membesar sehingga jarak sideband dari 50 Hz ikut melebar. <em>Latihan:</em> Mengapa uji pada dua kondisi beban berbeda adalah cara paling andal menghindari positif palsu?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 4.C khusus mencakup terapan uji dua beban berbeda untuk membedakan cacat rotor vs beban untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari salah diagnosis pada penggerak kompresor atau gearbox.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari langsung memvonis rotor patah hanya dari satu kali rekaman beban tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena suara dentuman lambat (thrum/beat) 2sf1</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Fenomena suara dentuman lambat (thrum/beat) 2sf1 pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Fenomena suara dentuman lambat (thrum/beat) 2sf1 secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Arus rotor patah menghasilkan modulasi torsi pada 2<em>sf</em><sub>1</sub> (~0,5–3 Hz) yang terasa sebagai bunyi berdenyut beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>s</em> = slip rotor tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Arus rotor patah menghasilkan modulasi torsi pada 2<em>sf</em><sub>1</sub> (~0,5–3 Hz) yang terasa sebagai bunyi berdenyut. 2. Catat arus, tegangan, RPM aktual, dan hasil evaluasi D. Fenomena suara dentuman lambat (thrum/beat) 2sf1 merujuk panduan ISO 20958:2013 agar data dapat ditelusuri ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada slip 0,02 dan 50 Hz, denyut torsi terjadi 2 &times; 0,02 &times; 50 = 2 kali per detik. <em>Latihan:</em> Hitung frekuensi denyut torsi jika motor 60 Hz beroperasi pada slip 0,01.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 4.D dibatasi pada evaluasi fenomena suara dentuman lambat (thrum/beat) 2sf1 (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan spektrum arus dengan gejala fisik yang didengar operator.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan keluhan bunyi berdenyut halus pada motor besar berdaya tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan deteksi pada motor berduct pendingin atau 2-kutub</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Keterbatasan deteksi pada motor berduct pendingin atau 2-kutub mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Keterbatasan deteksi pada motor berduct pendingin atau 2-kutub secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Retak di bawah cincin penahan (retaining ring) motor 2/4 kutub besar terkadang tetap dialiri arus semu dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Keterbatasan deteksi pada motor berduct pendingin atau 2-kutub mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Retak di bawah cincin penahan (retaining ring) motor 2/4 kutub besar terkadang tetap dialiri arus semu. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada E. Keterbatasan deteksi pada motor berduct pendingin atau 2-kutub.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada beberapa konstruksi rotor khusus, arus tetap melompat melewati cincin sehingga sinyal MCSA menjadi lebih lemah. <em>Latihan:</em> Sebutkan alasan mengapa konstruksi rotor berdesain khusus perlu didukung uji tambahan saat overhaul.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 4.E berada pada operasional keterbatasan deteksi pada motor berduct pendingin atau 2-kutub (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menekankan batas interpretasi menurut ISO 20958:2013.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menjamin 100% bebas retak awal pada semua konstruksi rotor besar hanya dari satu pengukuran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Deteksi Eksentrisitas Celah Udara (Air-Gap Eccentricity)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas ciri spektrum arus untuk eksentrisitas statis, dinamis, dan campuran akibat ketidakpusatan rotor terhadap stator.</p>
  <details>
  <summary><h3>A. Perbedaan eksentrisitas statis dan dinamis</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Perbedaan eksentrisitas statis dan dinamis sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Perbedaan eksentrisitas statis dan dinamis (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Statis: celah minimum tetap di satu titik stator; dinamis: titik celah minimum berputar bersama rotor serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Perbedaan eksentrisitas statis dan dinamis dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Statis: celah minimum tetap di satu titik stator; dinamis: titik celah minimum berputar bersama rotor. 2. Periksa ketidakseimbangan arus dan tegangan tiga fasa secara serentak untuk mengonfirmasi temuan A. Perbedaan eksentrisitas statis dan dinamis berasal dari gangguan stator atau sumber PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Rumah bantalan yang aus membuat rotor turun (statis), sementara poros bengkok menciptakan celah berputar (dinamis). <em>Latihan:</em> Jelaskan bagaimana perubahan gaya tarik magnetik tak seimbang (UMP) mempercepat keausan bantalan.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 5.A khusus mencakup terapan perbedaan eksentrisitas statis dan dinamis untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan analisis getaran 2x frekuensi listrik di Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap eksentrisitas hanya masalah mekanik tanpa konsekuensi elektromagnetik.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi lewat alur rotor (Rotor Slot Passing Frequency / RSPF)</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Frekuensi lewat alur rotor (Rotor Slot Passing Frequency / RSPF) dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Frekuensi lewat alur rotor (Rotor Slot Passing Frequency / RSPF) terhadap batas kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca <em>f</em><sub>rspf</sub> = <em>f</em><sub>1</sub> &middot; [ (<em>R</em> / <em>p</em>) (1 &minus; <em>s</em>) &plusmn; <em>n</em><sub>w</sub> ] secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>f</em><sub>1</sub> = frekuensi jala-jala/suplai (Hz); <em>f</em><sub>rspf</sub> = frekuensi lewat alur rotor / RSPF (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. <em>f</em><sub>rspf</sub> = <em>f</em><sub>1</sub> &middot; [ (<em>R</em> / <em>p</em>) (1 &minus; <em>s</em>) &plusmn; <em>n</em><sub>w</sub> ]. 2. Bandingkan puncak frekuensi slot rotor (RSPF) dan sideband terhadap baseline pasca-overhaul dalam pemeriksaan B. Frekuensi lewat alur rotor (Rotor Slot Passing Frequency / RSPF).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Analisis resolusi tinggi di sekitar <em>f</em><sub>RSPF</sub> menampilkan pita samping &plusmn;<em>f</em><sub>r</sub> yang membesar saat eksentrisitas meningkat. <em>Latihan:</em> Mengapa data jumlah batang rotor (<em>R</em>) dari pabrikan sangat membantu ketepatan diagnosis eksentrisitas?</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 5.B dibatasi pada evaluasi frekuensi lewat alur rotor (rotor slot passing frequency / RSPF) (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti pedoman spektral ISO 20958:2013.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menebak puncak frekuensi tinggi tanpa mengetahui jumlah batang rotor atau jumlah kutub.</p>
  </details>
  <details>
  <summary><h3>C. Tanda awal penurunan kinerja dan harmonik ruang</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Tanda awal penurunan kinerja dan harmonik ruang sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Tanda awal penurunan kinerja dan harmonik ruang (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Kenaikan amplitudo harmonik pita tinggi disertai getaran 100 Hz (2<em>f</em><sub>1</sub>) pada rangka motor serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>f</em><sub>1</sub> = frekuensi jala-jala/suplai (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Kenaikan amplitudo harmonik pita tinggi disertai getaran 100 Hz (2<em>f</em><sub>1</sub>) pada rangka motor. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada C. Tanda awal penurunan kinerja dan harmonik ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemeriksaan gabungan MCSA dan vibrasi (Buku 33) memisahkan kelonggaran dudukan dari eksentrisitas celah udara. <em>Latihan:</em> Sebutkan dua gejala fisik lain yang sering menyertai eksentrisitas berat pada motor besar.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 5.C berada pada operasional tanda awal penurunan kinerja dan harmonik ruang (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah gesekan rotor terhadap inti stator (rotor-stator rub).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membiarkan getaran 100 Hz tinggi berlarut-larut tanpa menguji celah udara.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kualitas pemasangan bantalan dan kelurusan poros</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Pengaruh kualitas pemasangan bantalan dan kelurusan poros dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Pengaruh kualitas pemasangan bantalan dan kelurusan poros (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Pemasangan rumah bantalan miring atau baut fondasi tidak rata memicu eksentrisitas statis secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Pengaruh kualitas pemasangan bantalan dan kelurusan poros meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pemasangan rumah bantalan miring atau baut fondasi tidak rata memicu eksentrisitas statis. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. Pengaruh kualitas pemasangan bantalan dan kelurusan poros.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Setelah perbaikan misalignment dan pengencangan fondasi, amplitudo puncak eksentrisitas turun nyata pada pemindaian ulang. <em>Latihan:</em> Sebutkan dua langkah mekanik yang wajib dicek saat terjadi peningkatan eksentrisitas mendadak.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 5.D membahas pengaruh kualitas pemasangan bantalan dan kelurusan poros sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perawatan mekanik keandalan dengan diagnostik listrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti rotor utuh padahal masalah hanya berasal dari end-bell longgar.</p>
  </details>
  <details>
  <summary><h3>E. Prioritas pemantauan tren pada motor tegangan menengah</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Prioritas pemantauan tren pada motor tegangan menengah sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Prioritas pemantauan tren pada motor tegangan menengah secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Simpan spektrum RSPF baseline segera setelah overhaul agar perubahan kecil 6 dB cepat terdeteksi serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Prioritas pemantauan tren pada motor tegangan menengah selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Simpan spektrum RSPF baseline segera setelah overhaul agar perubahan kecil 6 dB cepat terdeteksi. 2. Bandingkan puncak frekuensi slot rotor (RSPF) dan sideband terhadap baseline pasca-overhaul dalam pemeriksaan E. Prioritas pemantauan tren pada motor tegangan menengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Perbandingan tren terhadap baseline jauh lebih akurat dibanding mengandalkan satu ambang mutlak universal. <em>Latihan:</em> Mengapa ambang mutlak eksentrisitas bervariasi antar pabrikan motor?</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 5.E membatasi diri pada praktik prioritas pemantauan tren pada motor tegangan menengah (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi evaluasi tren ISO 20958:2013.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memakai batas dB motor kecil untuk menilai motor kompresor tegangan menengah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Anomali Belitan Stator, Hubung Singkat Antar Lilitan, dan Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pengenalan gangguan belitan stator lewat analisis arus tiga fasa dan vektor Park tanpa masuk ke perancangan lilitan detail (bidang 04 KELISTRIKAN).</p>
  <details>
  <summary><h3>A. Pengenalan tanda hubung singkat antar lilitan (shorted turns)</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Pengenalan tanda hubung singkat antar lilitan (shorted turns) pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Pengenalan tanda hubung singkat antar lilitan (shorted turns) (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Kenaikan harmonik tertentu dan ketidaksimetrian arus antar tiga fasa pada tegangan seimbang dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Pengenalan tanda hubung singkat antar lilitan (shorted turns) mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Kenaikan harmonik tertentu dan ketidaksimetrian arus antar tiga fasa pada tegangan seimbang. 2. Catat frekuensi keluaran aktual VFD saat pengambilan spektrum A. Pengenalan tanda hubung singkat antar lilitan (shorted turns) agar pita sisi tidak keliru dibandingkan dengan data 50 Hz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Hubung singkat beberapa lilitan dapat berkembang cepat menjadi kebakaran isolasi bila tidak ditangani dini. <em>Latihan:</em> Sebutkan perbedaan utama gejala shorted turns dibanding batang rotor patah.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 6.A berada pada operasional pengenalan tanda hubung singkat antar lilitan (shorted turns) (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Eskalasi segera ke insinyur listrik (bidang 04).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap ketidakseimbangan arus kecil sebagai hal wajar tanpa memeriksa tegangan.</p>
  </details>
  <details>
  <summary><h3>B. Metode vektor Park arus tiga fasa</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Metode vektor Park arus tiga fasa bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Metode vektor Park arus tiga fasa (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Plot arus sumbu <em>i</em><sub>d</sub> vs <em>i</em><sub>q</sub>: motor sehat membentuk lingkaran mulus; cacat belitan memipihkan jadi elips agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Metode vektor Park arus tiga fasa meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Plot arus sumbu <em>i</em><sub>d</sub> vs <em>i</em><sub>q</sub>: motor sehat membentuk lingkaran mulus; cacat belitan memipihkan jadi elips. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada B. Metode vektor Park arus tiga fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ketidakseimbangan fasa mengubah lintasan lingkaran menjadi lonjong sehingga mudah terlihat secara visual oleh operator. <em>Latihan:</em> Bagaimana bentuk lintasan vektor Park saat ketiga arus fasa motor seimbang sempurna?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 6.B membahas metode vektor park arus tiga fasa sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Dirujuk pada catatan ISO 20958:2013 mengenai analisis tiga fasa serentak.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan plot vektor Park tanpa memastikan sensor CT memiliki rasio seragam.</p>
  </details>
  <details>
  <summary><h3>C. Analisis arus urutan negatif (negative sequence current)</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Analisis arus urutan negatif (negative sequence current) pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Analisis arus urutan negatif (negative sequence current) terhadap batas kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Kenaikan arus urutan negatif menandakan ketidaksimetrian listrik pada stator atau sumber suplai dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Analisis arus urutan negatif (negative sequence current) selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Kenaikan arus urutan negatif menandakan ketidaksimetrian listrik pada stator atau sumber suplai. 2. Periksa ketidakseimbangan arus dan tegangan tiga fasa secara serentak untuk mengonfirmasi temuan C. Analisis arus urutan negatif (negative sequence current) berasal dari gangguan stator atau sumber PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Membandingkan urutan negatif tegangan dan arus membedakan masalah jaringan dari masalah belitan motor. <em>Latihan:</em> Mengapa arus urutan negatif kecil tetap memicu pemanasan rotor berlebih?</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 6.C membatasi diri pada praktik analisis arus urutan negatif (negative sequence current) (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar pemeriksaan kualitas daya pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti motor padahal masalah sebenarnya terletak pada sambungan kabel panel.</p>
  </details>
  <details>
  <summary><h3>D. Uji konfirmasi offline dengan resistansi belitan dan induktansi</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Uji konfirmasi offline dengan resistansi belitan dan induktansi bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Uji konfirmasi offline dengan resistansi belitan dan induktansi (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Bandingkan nilai R dan L antar fasa U-V-W; ketidakseimbangan &gt;1%–2% perlu investigasi agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Uji konfirmasi offline dengan resistansi belitan dan induktansi dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Bandingkan nilai R dan L antar fasa U-V-W; ketidakseimbangan &gt;1%–2% perlu investigasi. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. Uji konfirmasi offline dengan resistansi belitan dan induktansi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Uji MCSA yang mencurigakan selalu dikonfirmasi saat mesin berhenti dengan alat ukur presisi rendah-ohm. <em>Latihan:</em> Tentukan nilai simpangan maksimum resistansi fasa bila rata-rata ketiga fasa adalah 2,00 &Omega; (batas 1,5%).</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 6.D khusus mencakup terapan uji konfirmasi offline dengan resistansi belitan dan induktansi untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengujian online dengan uji offline IR/PI pada Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan multimeter standar biasa untuk membedakan selisih resistansi belitan 0,02 &Omega;.</p>
  </details>
  <details>
  <summary><h3>E. Eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Lampirkan data spektrum, arus fasa, rasio tegangan, dan hasil uji IR/PI sebelum keputusan rewind dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Lampirkan data spektrum, arus fasa, rasio tegangan, dan hasil uji IR/PI sebelum keputusan rewind. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada E. Eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dokumentasi lengkap mempercepat bengkel gulung ulang memverifikasi lokasi kerusakan inti stator. <em>Latihan:</em> Sebutkan empat data wajib pada tiket eskalasi dugaan cacat belitan stator.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 6.E dibatasi pada evaluasi eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga sinergi PdM dengan bidang 04 KELISTRIKAN.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari meneruskan keluhan panas motor ke bengkel tanpa menyertakan catatan arus tiga fasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Beban Tidak Seimbang, Kualitas Daya, dan Kavitasi Pompa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana gangguan mekanik dari mesin yang digerakkan serta ketidakseimbangan tegangan suplai ikut terekam dalam spektrum arus motor.</p>
  <details>
  <summary><h3>A. Dampak ketidakseimbangan tegangan suplai terhadap arus motor</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Dampak ketidakseimbangan tegangan suplai terhadap arus motor pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Dampak ketidakseimbangan tegangan suplai terhadap arus motor secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Ketidakseimbangan tegangan 1% dapat memicu ketidakseimbangan arus 6–10 kali lipat beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Dampak ketidakseimbangan tegangan suplai terhadap arus motor selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ketidakseimbangan tegangan 1% dapat memicu ketidakseimbangan arus 6–10 kali lipat. 2. Catat arus, tegangan, RPM aktual, dan hasil evaluasi A. Dampak ketidakseimbangan tegangan suplai terhadap arus motor merujuk panduan ISO 20958:2013 agar data dapat ditelusuri ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika tegangan antar fasa menyimpang 2%, motor dapat mengalami panas berlebih meskipun beban poros masih di bawah nominal. <em>Latihan:</em> Hitung perkiraan ketidakseimbangan arus jika ketidakseimbangan tegangan terukur 1,5% (pakai faktor 8&times;).</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 7.A membatasi diri pada praktik dampak ketidakseimbangan tegangan suplai terhadap arus motor (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Berkoordinasi dengan audit kualitas daya (bidang 04).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari melaporkan panas stator sebagai cacat internal motor tanpa mengukur tegangan tiga fasa.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi beban berdenyut dan gangguan transmisi (belt/gear)</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Identifikasi beban berdenyut dan gangguan transmisi (belt/gear) mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Identifikasi beban berdenyut dan gangguan transmisi (belt/gear) (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Sabuk kendur atau roda gigi aus memunculkan sideband pada <em>f</em><sub>1</sub> &plusmn; <em>f</em><sub>sabuk/gear</sub> dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>f</em><sub>1</sub> = frekuensi jala-jala/suplai (Hz); <em>s</em> = slip rotor tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sabuk kendur atau roda gigi aus memunculkan sideband pada <em>f</em><sub>1</sub> &plusmn; <em>f</em><sub>sabuk/gear</sub>. 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik B. Identifikasi beban berdenyut dan gangguan transmisi (belt/gear) untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Frekuensi sideband akibat sabuk biasanya tidak bergerak bersama slip rotor saat beban diubah. <em>Latihan:</em> Bagaimana cara membedakan sideband sabuk-V aus dari sideband batang rotor patah?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 7.B khusus mencakup terapan identifikasi beban berdenyut dan gangguan transmisi (belt/gear) untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan MCSA dengan diagnosis mekanik Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membongkar motor sehat ketika sumber modulasi berasal dari sabuk penggerak.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi sekilas kavitasi pompa melalui fluktuasi arus</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Deteksi sekilas kavitasi pompa melalui fluktuasi arus pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Deteksi sekilas kavitasi pompa melalui fluktuasi arus (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Kavitasi memicu pita derau acak lebar di dasar spektrum arus akibat lonjakan torsi mikro impeller beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Deteksi sekilas kavitasi pompa melalui fluktuasi arus merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kavitasi memicu pita derau acak lebar di dasar spektrum arus akibat lonjakan torsi mikro impeller. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada C. Deteksi sekilas kavitasi pompa melalui fluktuasi arus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ketika katup isap dibuka penuh dan tekanan isap pulih, derau pita lebar pada spektrum arus ikut turun drastis. <em>Latihan:</em> Sebutkan satu keunggulan dan satu keterbatasan MCSA untuk mendeteksi kavitasi dibandingkan ultrasonik (Buku 36).</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 7.C dibatasi pada evaluasi deteksi sekilas kavitasi pompa melalui fluktuasi arus (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan kavitasi pompa di Buku 36.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan MCSA sebagai satu-satunya alat ukur untuk memantau kavitasi ringan.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh harmonik jaringan (VFD dan beban non-linier)</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Pengaruh harmonik jaringan (VFD dan beban non-linier) mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Pengaruh harmonik jaringan (VFD dan beban non-linier) terhadap batas kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Harmonik ke-5 dan ke-7 pada jala-jala menimbulkan torsi pengganggu dan pemanasan tambahan motor dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Pengaruh harmonik jaringan (VFD dan beban non-linier) mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Harmonik ke-5 dan ke-7 pada jala-jala menimbulkan torsi pengganggu dan pemanasan tambahan motor. 2. Catat frekuensi keluaran aktual VFD saat pengambilan spektrum D. Pengaruh harmonik jaringan (VFD dan beban non-linier) agar pita sisi tidak keliru dibandingkan dengan data 50 Hz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pengukuran tegangan dan arus serentak membantu membedakan sumber harmonik dari VFD atau beban pabrik lain. <em>Latihan:</em> Mengapa motor yang dipasang di belakang VFD memiliki latar spektrum arus lebih ramai?</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 7.D berada pada operasional pengaruh harmonik jaringan (VFD dan beban non-linier) (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah baca puncak harmonik switching VFD sebagai cacat motor.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpulkan terjadi hubung singkat internal hanya karena muncul puncak harmonik ke-5.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi kondisi mekanik penggerak sebelum overhaul motor</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Verifikasi kondisi mekanik penggerak sebelum overhaul motor pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Verifikasi kondisi mekanik penggerak sebelum overhaul motor (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Lepaskan kopling bila perlu saat uji lanjutan untuk memastikan gejala murni berasal dari motor beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Verifikasi kondisi mekanik penggerak sebelum overhaul motor meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lepaskan kopling bila perlu saat uji lanjutan untuk memastikan gejala murni berasal dari motor. 2. Susun urutan bukti dari pengujian MCC hingga verifikasi pasca-overhaul untuk menutup analisis E. Verifikasi kondisi mekanik penggerak sebelum overhaul motor secara tuntas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemisahan uji motor tanpa beban membantu memvalidasi apakah ketidakseimbangan arus murni internal. <em>Latihan:</em> Buat daftar singkat tiga pengecekan luar motor sebelum memutuskan menurunkan motor dari dudukannya.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 7.E membahas verifikasi kondisi mekanik penggerak sebelum overhaul motor sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Menghemat biaya bongkar-pasang motor yang tidak perlu.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menurunkan motor dari fondasi setiap kali muncul anomali arus tanpa uji beban penggerak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Uji Tahanan Isolasi (IR) dan Polarization Index (PI) — IEEE 43-2013</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan prosedur aman pengujian tahanan isolasi DC, koreksi suhu ke 40 &deg;C, dan interpretasi PI sesuai IEEE 43-2013.</p>
  <details>
  <summary><h3>A. Pemilihan tegangan uji DC sesuai tegangan nominal motor</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Pemilihan tegangan uji DC sesuai tegangan nominal motor dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Pemilihan tegangan uji DC sesuai tegangan nominal motor secara konsisten (IEEE 43-2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca IEEE 43-2013 Tabel 1: motor &lt;1.000 V pakai 500 V DC; 1.000–2.500 V pakai 500–1.000 V DC; 2.501–5.000 V pakai 1.000–2.500 V DC secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Pemilihan tegangan uji DC sesuai tegangan nominal motor merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. IEEE 43-2013 Tabel 1: motor &lt;1.000 V pakai 500 V DC; 1.000–2.500 V pakai 500–1.000 V DC; 2.501–5.000 V pakai 1.000–2.500 V DC. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada A. Pemilihan tegangan uji DC sesuai tegangan nominal motor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Menguji motor 400 V dengan 5.000 V DC berisiko melubangi isolasi yang masih sehat. <em>Latihan:</em> Tentukan tegangan uji DC yang tepat untuk motor induksi 380 V dan motor 3,3 kV menurut IEEE 43-2013.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 8.A dibatasi pada evaluasi pemilihan tegangan uji DC sesuai tegangan nominal motor (IEEE 43-2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat keselamatan utama pengujian offline belitan.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyetel alat uji megger ke tegangan tertinggi untuk semua kelas motor.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur uji 1 menit (IR1) dan 10 menit (PI)</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Prosedur uji 1 menit (IR1) dan 10 menit (PI) sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Prosedur uji 1 menit (IR1) dan 10 menit (PI) secara sah dan terukur (IEEE 43-2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada PI = IR<sub>10</sub> / IR<sub>1</sub>; catat pembacaan tepat di menit ke-1 dan menit ke-10 serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IR<sub>1</sub>/IR<sub>10</sub> = tahanan isolasi pada menit ke-1 dan ke-10 (M&Omega;).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: PI = IR<sub>10</sub> / IR<sub>1</sub>; catat pembacaan tepat di menit ke-1 dan menit ke-10. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada B. Prosedur uji 1 menit (IR1) dan 10 menit (PI).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika IR<sub>1</sub> = 250 M&Omega; dan IR<sub>10</sub> = 700 M&Omega;, maka PI = 700 / 250 = 2,80 (kondisi baik untuk kelas B/F/H). <em>Latihan:</em> Hitung nilai PI dan tentukan status kondisinya bila IR<sub>1</sub> = 120 M&Omega; dan IR<sub>10</sub> = 156 M&Omega;.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 8.B berada pada operasional prosedur uji 1 menit (IR1) dan 10 menit (PI) (IEEE 43-2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Kriteria resmi kondisi kelembapan isolasi IEEE 43-2013.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menghentikan tes pada menit ke-3 lalu mengekstrapolasi sendiri nilai menit ke-10.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;C</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;C dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;C (IEEE 43-2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca <em>R</em><sub>C</sub> = <em>K</em><sub>T</sub> &times; <em>R</em><sub>T</sub>, dengan <em>K</em><sub>T</sub> = 0,5<sup>(40 &minus; <em>T</em>)/10</sup> (sistem termoset) secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>R</em><sub>C</sub> = tahanan isolasi terkoreksi pada 40 &deg;C (M&Omega;); <em>K</em><sub>T</sub> = faktor koreksi suhu isolasi tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. <em>R</em><sub>C</sub> = <em>K</em><sub>T</sub> &times; <em>R</em><sub>T</sub>, dengan <em>K</em><sub>T</sub> = 0,5<sup>(40 &minus; <em>T</em>)/10</sup> (sistem termoset). 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada C. Koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor bersuhu 20 &deg;C yang terbaca 400 M&Omega; memiliki faktor <em>K</em><sub>T</sub> = 0,5<sup>2</sup> = 0,25 sehingga nilai terkoreksi ke 40 &deg;C adalah 100 M&Omega;. <em>Latihan:</em> Hitung nilai tahanan isolasi terkoreksi ke 40 &deg;C jika pengukuran pada suhu belitan 30 &deg;C menghasilkan 280 M&Omega;.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 8.C membahas koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;c sebatas diagnostik kondisi (IEEE 43-2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir akibat suhu mesin hangat vs dingin.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membandingkan langsung angka IR motor dingin 20 &deg;C dengan motor panas 60 &deg;C.</p>
  </details>
  <details>
  <summary><h3>D. Ambang batas minimum IR1 dan PI menurut kelas isolasi</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Ambang batas minimum IR1 dan PI menurut kelas isolasi sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Ambang batas minimum IR1 dan PI menurut kelas isolasi (IEEE 43-2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada IEEE 43-2013: PI &ge; 2,0 untuk kelas B/F/H; IR<sub>1</sub> &ge; 100 M&Omega; (belitan modern) atau (kV + 1) M&Omega; (pra-1970) serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IR<sub>1</sub>/IR<sub>10</sub> = tahanan isolasi pada menit ke-1 dan ke-10 (M&Omega;).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: IEEE 43-2013: PI &ge; 2,0 untuk kelas B/F/H; IR<sub>1</sub> &ge; 100 M&Omega; (belitan modern) atau (kV + 1) M&Omega; (pra-1970). 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. Ambang batas minimum IR1 dan PI menurut kelas isolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor kelas F yang baru keluar dari lingkungan lembap dengan PI = 1,3 tidak boleh langsung diberi tegangan uji tinggi (hipot). <em>Latihan:</em> Jelaskan mengapa PI relatif bebas dari pengaruh suhu sementara nilai IR tunggal sangat sensitif suhu.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 8.D membatasi diri pada praktik ambang batas minimum IR1 dan PI menurut kelas isolasi (IEEE 43-2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Memandu keputusan pengeringan (baking) sebelum energisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari melakukan uji hipot tegangan tinggi pada belitan basah dengan PI &lt; 1,5.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur pengosongan muatan (discharge) wajib pasca-uji</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Prosedur pengosongan muatan (discharge) wajib pasca-uji dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Prosedur pengosongan muatan (discharge) wajib pasca-uji terhadap batas kerja (IEEE 43-2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Hubungkan belitan ke pentanahan minimal sama lamanya dengan waktu uji (umumnya &ge;10–40 menit untuk motor besar) hingga tegangan sisa &lt;20 V secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Prosedur pengosongan muatan (discharge) wajib pasca-uji dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan belitan ke pentanahan minimal sama lamanya dengan waktu uji (umumnya &ge;10–40 menit untuk motor besar) hingga tegangan sisa &lt;20 V. 2. Periksa ketidakseimbangan arus dan tegangan tiga fasa secara serentak untuk mengonfirmasi temuan E. Prosedur pengosongan muatan (discharge) wajib pasca-uji berasal dari gangguan stator atau sumber PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Belitan motor tegangan menengah menyimpan energi kapasitif berbahaya jika langsung disentuh sesudah megger dilepas. <em>Latihan:</em> Mengapa pencatatan kelembapan relatif dan titik embun wajib melengkapi hasil uji IR/PI?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 8.E khusus mencakup terapan prosedur pengosongan muatan (discharge) wajib pasca-uji untuk PdM motor (IEEE 43-2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Protokol keselamatan mutlak IEEE 43-2013.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari melepas kabel ground pengaman sesaat setelah angka layar kembali ke nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Interpretasi Lanjutan IR/PI dan Pemeliharaan Isolasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu menerjemahkan kurva pengisian arus bocor, mengenali isolasi sangat tinggi pada mesin modern, dan merencanakan pengeringan belitan.</p>
  <details>
  <summary><h3>A. Arti nilai IR sangat tinggi pada belitan epoksi modern</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Arti nilai IR sangat tinggi pada belitan epoksi modern bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Arti nilai IR sangat tinggi pada belitan epoksi modern (IEEE 43-2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Pada sistem termoset modern dengan IR &gt;5.000 M&Omega;, nilai PI kadang turun mendekati 1 tanpa berarti rusak agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Arti nilai IR sangat tinggi pada belitan epoksi modern meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Pada sistem termoset modern dengan IR &gt;5.000 M&Omega;, nilai PI kadang turun mendekati 1 tanpa berarti rusak. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada A. Arti nilai IR sangat tinggi pada belitan epoksi modern.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> IEEE 43-2013 menjelaskan bahwa arus bocor sudah sangat kecil sehingga perubahan dari menit ke-1 ke ke-10 didominasi derau alat. <em>Latihan:</em> Kapan nilai PI di bawah 2,0 tetap dapat diterima secara teknis menurut IEEE 43-2013?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 9.A membahas arti nilai IR sangat tinggi pada belitan epoksi modern sebatas diagnostik kondisi (IEEE 43-2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pengeringan tidak perlu pada motor epoksi kering.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memvonis motor baru bermasalah hanya karena PI = 1,6 saat IR1 mencapai 12.000 M&Omega;.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosa kontaminasi debu konduktif dan minyak</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Diagnosa kontaminasi debu konduktif dan minyak pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Diagnosa kontaminasi debu konduktif dan minyak secara konsisten (IEEE 43-2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Kurva mendatar rendah pada IR dan PI mendekati 1,0–1,4 mengindikasikan lembap, debu karbon, atau oli dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Diagnosa kontaminasi debu konduktif dan minyak selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Kurva mendatar rendah pada IR dan PI mendekati 1,0–1,4 mengindikasikan lembap, debu karbon, atau oli. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada B. Diagnosa kontaminasi debu konduktif dan minyak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pembersihan semprot pelarut dielektrik dan pengovenan memulihkan nilai IR dari 15 M&Omega; ke 450 M&Omega;. <em>Latihan:</em> Bedakan tindakan pemulihan antara isolasi lembap murni dengan isolasi retak tua akibat panas.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 9.B membatasi diri pada praktik diagnosa kontaminasi debu konduktif dan minyak (IEEE 43-2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung perencanaan overhaul motor di bengkel.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari langsung mengecat pernis baru di atas lapisan oli dan debu konduktif.</p>
  </details>
  <details>
  <summary><h3>C. Catatan historis dan perbandingan tren musiman</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Catatan historis dan perbandingan tren musiman bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Catatan historis dan perbandingan tren musiman secara sah dan terukur (IEEE 43-2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Bandingkan nilai <em>R</em><sub>C</sub> (40 &deg;C) pada kelembapan setara dari tahun ke tahun agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>R</em><sub>C</sub> = tahanan isolasi terkoreksi pada 40 &deg;C (M&Omega;).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Bandingkan nilai <em>R</em><sub>C</sub> (40 &deg;C) pada kelembapan setara dari tahun ke tahun. 2. Simpan spektrum referensi, kondisi beban aktual (%), dan status evaluasi C. Catatan historis dan perbandingan tren musiman di sistem CMMS untuk pembandingan periodik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penurunan bertahap 50% setiap tahun menandakan penuaan atau kontaminasi progresif meski angka masih di atas batas 100 M&Omega;. <em>Latihan:</em> Mengapa penurunan tren 60% lebih mengkhawatirkan daripada angka mutlak yang sedikit di atas batas?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 9.C khusus mencakup terapan catatan historis dan perbandingan tren musiman untuk PdM motor (IEEE 43-2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin catatan riwayat CMMS.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari hanya menyimpan angka tes terakhir dan membuang hasil uji tahun-tahun sebelumnya.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur pengeringan aman dan uji ulang sebelum start</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Prosedur pengeringan aman dan uji ulang sebelum start pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Prosedur pengeringan aman dan uji ulang sebelum start (IEEE 43-2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Pengeringan terkendali (umumnya &le;90–105 &deg;C sesuai kelas) disertai pembacaan IR tiap jam hingga stabil naik dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Prosedur pengeringan aman dan uji ulang sebelum start merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Pengeringan terkendali (umumnya &le;90–105 &deg;C sesuai kelas) disertai pembacaan IR tiap jam hingga stabil naik. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. Prosedur pengeringan aman dan uji ulang sebelum start.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kenaikan nilai IR stabil selama 3 jam berturut-turut menandakan kelembapan inti telah keluar. <em>Latihan:</em> Sebutkan dua risiko bila pengeringan dilakukan terlalu cepat pada suhu melampaui batas material.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 9.D dibatasi pada evaluasi prosedur pengeringan aman dan uji ulang sebelum start (IEEE 43-2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan keandalan pengembalian motor ke produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengoperasikan kembali motor yang sempat terendam banjir hanya setelah dijemur sebentar.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan hasil uji offline untuk kesiapan komisioning</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Pelaporan hasil uji offline untuk kesiapan komisioning bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Pelaporan hasil uji offline untuk kesiapan komisioning (IEEE 43-2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Cantumkan tegangan uji, suhu belitan, kelembapan, IR1, IR10, PI, IR40&deg;C, serta status lulus/tahan agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Pelaporan hasil uji offline untuk kesiapan komisioning mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Cantumkan tegangan uji, suhu belitan, kelembapan, IR1, IR10, PI, IR40&deg;C, serta status lulus/tahan. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada E. Pelaporan hasil uji offline untuk kesiapan komisioning.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Lembar uji lengkap menjadi bukti sah serah terima perbaikan dari bengkel ke pabrik. <em>Latihan:</em> Susun lima kolom inti untuk formulir pelaporan uji tahanan isolasi motor.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 9.E berada pada operasional pelaporan hasil uji offline untuk kesiapan komisioning (IEEE 43-2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pelaporan terpadu pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menulis catatan 'megger oke' tanpa mencantumkan satuan, tegangan uji, dan suhu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kapan Memilih MCSA Dibandingkan Analisis Getaran (Buku 33)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan keputusan praktis memilih MCSA, vibrasi, atau keduanya agar waktu dan anggaran tim keandalan tepat sasaran.</p>
  <details>
  <summary><h3>A. Kelebihan utama MCSA pada kerusakan elektrik internal</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Kelebihan utama MCSA pada kerusakan elektrik internal mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Kelebihan utama MCSA pada kerusakan elektrik internal (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Unggul untuk batang rotor patah, retak cincin ujung, ketidaksimetrian stator, dan kualitas daya dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Kelebihan utama MCSA pada kerusakan elektrik internal dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Unggul untuk batang rotor patah, retak cincin ujung, ketidaksimetrian stator, dan kualitas daya. 2. Periksa ketidakseimbangan arus dan tegangan tiga fasa secara serentak untuk mengonfirmasi temuan A. Kelebihan utama MCSA pada kerusakan elektrik internal berasal dari gangguan stator atau sumber PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kerusakan batang rotor yang masih awal sering terdeteksi lebih tegas di spektrum arus daripada di spektrum getaran. <em>Latihan:</em> Berikan tiga contoh kasus di mana MCSA menjadi pilihan utama mengalahkan pengukuran vibrasi.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 10.A khusus mencakup terapan kelebihan utama MCSA pada kerusakan elektrik internal untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Berintegrasi erat dengan Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memaksakan sensor vibrasi saja untuk mendiagnosis masalah rotor listrik.</p>
  </details>
  <details>
  <summary><h3>B. Kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Unggul untuk ketidakseimbangan massa, misalignment, kelonggaran fondasi, dan cacat bantalan gelinding beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Unggul untuk ketidakseimbangan massa, misalignment, kelonggaran fondasi, dan cacat bantalan gelinding. 2. Satukan bukti arus listrik dengan hasil getaran atau ultrasonik agar tindak lanjut pemeliharaan pada B. Kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan tervalidasi lintas metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Puncak frekuensi 1x RPM dan BPFO/BPFI di akselerometer memberi kejelasan diagnosis mekanik yang tak tertandingi. <em>Latihan:</em> Berikan tiga contoh kerusakan mesin di mana analisis getaran wajib diprioritaskan.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 10.B dibatasi pada evaluasi kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keseimbangan peran antara Buku 37 dan Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengharapkan MCSA menggantikan seluruh fungsi analisis vibrasi bantalan.</p>
  </details>
  <details>
  <summary><h3>C. Faktor aksesibilitas fisik dan keselamatan lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Faktor aksesibilitas fisik dan keselamatan lingkungan mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Faktor aksesibilitas fisik dan keselamatan lingkungan secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan MCSA ideal untuk pompa celup, blower tertutup, area beracun, atau zona suhu tinggi karena diukur dari MCC dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Faktor aksesibilitas fisik dan keselamatan lingkungan mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. MCSA ideal untuk pompa celup, blower tertutup, area beracun, atau zona suhu tinggi karena diukur dari MCC. 2. Korelasikan modulasi arus rendah dengan data operasi peralatan yang digerakkan guna memastikan diagnosis C. Faktor aksesibilitas fisik dan keselamatan lingkungan akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Operator tidak perlu menyelam atau masuk ke ruang terbatas hanya untuk memeriksa kesehatan motor. <em>Latihan:</em> Hitung penghematan waktu bila satu tim memeriksa 20 motor di area terpisah langsung dari satu panel MCC.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 10.C berada pada operasional faktor aksesibilitas fisik dan keselamatan lingkungan (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan jadwal inspeksi rutin Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan motor sulit dijangkau dari daftar pemantauan hanya karena tak bisa ditempel akselerometer.</p>
  </details>
  <details>
  <summary><h3>D. Matriks keputusan gabungan: MCSA + Vibrasi + Termografi</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Matriks keputusan gabungan: MCSA + Vibrasi + Termografi pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Matriks keputusan gabungan: MCSA + Vibrasi + Termografi secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Gabungkan ketiga metode pada motor kritis berdaya besar (&gt;100 kW) atau motor tanpa unit cadangan beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Matriks keputusan gabungan: MCSA + Vibrasi + Termografi meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan ketiga metode pada motor kritis berdaya besar (&gt;100 kW) atau motor tanpa unit cadangan. 2. Satukan bukti arus listrik dengan hasil getaran atau ultrasonik agar tindak lanjut pemeliharaan pada D. Matriks keputusan gabungan: MCSA + Vibrasi + Termografi tervalidasi lintas metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Konfirmasi lintas metode memangkas perintah overhaul keliru secara drastis. <em>Latihan:</em> Susun kriteria sederhana kapan cukup satu teknik dan kapan wajib memakai kombinasi penuh.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 10.D membahas matriks keputusan gabungan: MCSA + vibrasi + termografi sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Penyatuan konsep Buku 33, Buku 35, dan Buku 37.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memperlakukan semua motor kecil 1 kW dengan protokol uji mahal yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Studi skenario pemilihan alat untuk empat jenis motor pabrik</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Studi skenario pemilihan alat untuk empat jenis motor pabrik mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Studi skenario pemilihan alat untuk empat jenis motor pabrik (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Contoh: pompa submersible (MCSA), kipas besar (MCSA + Vib), gearbox konveyor (Vib), motor VFD kritis (MCSA + IR/PI) dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Studi skenario pemilihan alat untuk empat jenis motor pabrik selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Contoh: pompa submersible (MCSA), kipas besar (MCSA + Vib), gearbox konveyor (Vib), motor VFD kritis (MCSA + IR/PI). 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada E. Studi skenario pemilihan alat untuk empat jenis motor pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemetaan matriks ini mempermudah manajer menyusun standar strategi PdM tahunan. <em>Latihan:</em> Tentukan teknik utama dan pendukung untuk motor penggerak crusher 250 kW.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 10.E membatasi diri pada praktik studi skenario pemilihan alat untuk empat jenis motor pabrik (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan langsung dengan Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membeli perangkat lunak diagnosis otomatis tanpa memahami kapan alatnya paling tepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perancangan Rute MCSA dan Manajemen Baseline Motor</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci cara mengelompokkan aset motor, menjadwalkan pengujian berbeban stabil, dan menyimpan spektrum dasar.</p>
  <details>
  <summary><h3>A. Klasifikasi kekritisan motor dan interval inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Klasifikasi kekritisan motor dan interval inspeksi sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Klasifikasi kekritisan motor dan interval inspeksi terhadap batas kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Kelas A (triwulanan/bulanan), Kelas B (semesteran), Kelas C (tahunan atau saat overhaul) serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Klasifikasi kekritisan motor dan interval inspeksi mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Kelas A (triwulanan/bulanan), Kelas B (semesteran), Kelas C (tahunan atau saat overhaul). 2. Susun urutan bukti dari pengujian MCC hingga verifikasi pasca-overhaul untuk menutup analisis A. Klasifikasi kekritisan motor dan interval inspeksi secara tuntas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor kompresor utama dan pompa umpan boiler masuk Kelas A karena dampak henti produksinya sangat tinggi. <em>Latihan:</em> Klasifikasikan tiga motor produksi utama, cadangan, dan utilitas ke dalam jadwal pengujian.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 11.A berada pada operasional klasifikasi kekritisan motor dan interval inspeksi (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Tersambung dengan inventaris aset di CMMS pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menguji motor cadangan jarang jalan lebih sering dibanding motor produksi utama.</p>
  </details>
  <details>
  <summary><h3>B. Standardisasi penamaan motor dan data pelat nama</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Standardisasi penamaan motor dan data pelat nama dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Standardisasi penamaan motor dan data pelat nama (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Catat kW, tegangan, arus nominal, RPM, kutub, jumlah batang rotor (jika ada), dan ID MCC secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>s</em> = slip rotor tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat kW, tegangan, arus nominal, RPM, kutub, jumlah batang rotor (jika ada), dan ID MCC. 2. Susun urutan bukti dari pengujian MCC hingga verifikasi pasca-overhaul untuk menutup analisis B. Standardisasi penamaan motor dan data pelat nama secara tuntas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kelengkapan data pelat nama mencegah kesalahan perhitungan slip dan eksentrisitas saat analisis ulang. <em>Latihan:</em> Sebutkan empat data pelat nama wajib sebelum memulai sesi perekaman MCSA pertama.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 11.B membahas standardisasi penamaan motor dan data pelat nama sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat analisis tren jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpan file rekaman hanya dengan kode acak tanggal tanpa ID aset.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan jendela waktu beban puncak yang konsisten</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Pemilihan jendela waktu beban puncak yang konsisten sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Pemilihan jendela waktu beban puncak yang konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Rekam pada beban operasi paling mendekati 75%–100% dan konsisten antar periode serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Pemilihan jendela waktu beban puncak yang konsisten selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Rekam pada beban operasi paling mendekati 75%–100% dan konsisten antar periode. 2. Korelasikan modulasi arus rendah dengan data operasi peralatan yang digerakkan guna memastikan diagnosis C. Pemilihan jendela waktu beban puncak yang konsisten akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Konsistensi beban memastikan amplitudo sideband dapat dibandingkan secara adil dari satu kuartal ke kuartal berikut. <em>Latihan:</em> Mengapa perubahan beban dari 80% ke 30% antar pengujian mengganggu grafik tren?</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 11.C membatasi diri pada praktik pemilihan jendela waktu beban puncak yang konsisten (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada syarat beban Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengambil rekaman sembarang saat produksi sedang berhenti sebagian.</p>
  </details>
  <details>
  <summary><h3>D. Penyimpanan spektrum baseline pasca-komisioning/overhaul</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Penyimpanan spektrum baseline pasca-komisioning/overhaul dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Penyimpanan spektrum baseline pasca-komisioning/overhaul secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Rekam baseline setelah motor baru beroperasi stabil minimal 1 minggu pada beban normal secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Penyimpanan spektrum baseline pasca-komisioning/overhaul dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam baseline setelah motor baru beroperasi stabil minimal 1 minggu pada beban normal. 2. Verifikasi kecukupan resolusi frekuensi (Δf ≤ 0,05 Hz) supaya puncak berdekatan pada analisis D. Penyimpanan spektrum baseline pasca-komisioning/overhaul tidak melebur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Baseline yang bersih memudahkan identifikasi dini pergeseran puncak kecil sebelum berkembang parah. <em>Latihan:</em> Kapan sebuah motor wajib dibuatkan spektrum baseline baru?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 11.D khusus mencakup terapan penyimpanan spektrum baseline pasca-komisioning/overhaul untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi protokol kontrol kualitas pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan rekaman motor bermasalah sebagai acuan baseline.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi jadwal rute MCSA ke kalender CMMS</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Integrasi jadwal rute MCSA ke kalender CMMS sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Integrasi jadwal rute MCSA ke kalender CMMS secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Kode rute di perangkat ESA cocok langsung dengan nomor aset motor di CMMS serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Integrasi jadwal rute MCSA ke kalender CMMS merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Kode rute di perangkat ESA cocok langsung dengan nomor aset motor di CMMS. 2. Satukan bukti arus listrik dengan hasil getaran atau ultrasonik agar tindak lanjut pemeliharaan pada E. Integrasi jadwal rute MCSA ke kalender CMMS tervalidasi lintas metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sinkronisasi ini memudahkan tim listrik menyiapkan izin kerja MCC sesuai jadwal bulanan. <em>Latihan:</em> Susun contoh kode rute untuk tiga motor pompa di gedung utilitas utama.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 11.E dibatasi pada evaluasi integrasi jadwal rute MCSA ke kalender CMMS (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani operasi lapangan dengan integrasi CMMS pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengatur pengujian dadakan tanpa koordinasi jadwal dengan operator produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Analisis Tren, Integrasi Vibrasi (Buku 33), dan Pelaporan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menyusun grafik tren, menggabungkan bukti vibrasi Buku 33, serta menerbitkan laporan diagnostik motor yang ringkas.</p>
  <details>
  <summary><h3>A. Grafik tren amplitudo sideband dan nilai IR terkoreksi</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Grafik tren amplitudo sideband dan nilai IR terkoreksi pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Grafik tren amplitudo sideband dan nilai IR terkoreksi (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Plot level dB sideband rotor dan IR40&deg;C per tanggal uji bersama persentase beban dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Grafik tren amplitudo sideband dan nilai IR terkoreksi selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Plot level dB sideband rotor dan IR40&deg;C per tanggal uji bersama persentase beban. 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik A. Grafik tren amplitudo sideband dan nilai IR terkoreksi untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kenaikan konsisten 2–3 dB per kuartal menjadi peringatan jauh lebih tajam daripada satu angka tunggal. <em>Latihan:</em> Tentukan indikator tren yang menunjukkan laju degradasi batang rotor mulai dipercepat.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 12.A membatasi diri pada praktik grafik tren amplitudo sideband dan nilai IR terkoreksi (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan data historis baseline yang disimpan pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menilai kondisi motor hanya dari satu foto spektrum tanpa riwayat sebelumnya.</p>
  </details>
  <details>
  <summary><h3>B. Konfirmasi lintas teknik dengan spektrum vibrasi Buku 33</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Konfirmasi lintas teknik dengan spektrum vibrasi Buku 33 bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Konfirmasi lintas teknik dengan spektrum vibrasi Buku 33 terhadap batas kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Tampilkan spektrum arus di atas spektrum getaran pada sumbu terkoordinasi untuk konfirmasi silang agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Konfirmasi lintas teknik dengan spektrum vibrasi Buku 33 dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Tampilkan spektrum arus di atas spektrum getaran pada sumbu terkoordinasi untuk konfirmasi silang. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada B. Konfirmasi lintas teknik dengan spektrum vibrasi Buku 33.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Puncak 2sf1 di spektrum getaran menguatkan temuan sideband rotor patah pada MCSA. <em>Latihan:</em> Jelaskan bagaimana konfirmasi dua teknik membantu menghindari kesalahan keputusan penghentian lini.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 12.B khusus mencakup terapan konfirmasi lintas teknik dengan spektrum vibrasi buku 33 untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 37 dan Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan laporan vibrasi yang bertentangan dengan hasil MCSA tanpa investigasi.</p>
  </details>
  <details>
  <summary><h3>C. Struktur lembar laporan diagnostik motor satu halaman</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Struktur lembar laporan diagnostik motor satu halaman pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Struktur lembar laporan diagnostik motor satu halaman (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Muat ID motor, kondisi beban, spektrum utama, nilai dB, IR/PI, diagnosis, prioritas, dan tindakan dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Struktur lembar laporan diagnostik motor satu halaman merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Muat ID motor, kondisi beban, spektrum utama, nilai dB, IR/PI, diagnosis, prioritas, dan tindakan. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada C. Struktur lembar laporan diagnostik motor satu halaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Satu lembar padat memungkinkan manajer perawatan memutuskan apakah motor menunggu shutdown atau segera diganti. <em>Latihan:</em> Sebutkan tiga elemen grafik/angka wajib pada halaman depan laporan motor kritis.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 12.C dibatasi pada evaluasi struktur lembar laporan diagnostik motor satu halaman (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Lampiran standar tiket WO di CMMS Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengirim berkas ratusan halaman spektrum mentah tanpa kesimpulan tindakan.</p>
  </details>
  <details>
  <summary><h3>D. Penulisan rekomendasi tindakan yang jelas dan realistis</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Penulisan rekomendasi tindakan yang jelas dan realistis bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Penulisan rekomendasi tindakan yang jelas dan realistis (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Format: [Tindakan] + [Batas waktu] + [Konfirmasi uji ulang] + [Mitigasi sementara] agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Penulisan rekomendasi tindakan yang jelas dan realistis mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Format: [Tindakan] + [Batas waktu] + [Konfirmasi uji ulang] + [Mitigasi sementara]. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. Penulisan rekomendasi tindakan yang jelas dan realistis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Contoh: 'Pantau ulang MCSA dalam 30 hari pada beban &gt;75% dan siapkan rotor cadangan untuk jadwal shutdown Q2.' <em>Latihan:</em> Perbaiki kalimat 'Motor agak aneh arusnya' menjadi instruksi teknis siap pakai.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 12.D berada pada operasional penulisan rekomendasi tindakan yang jelas dan realistis (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan kecepatan respons tim pemeliharaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memerintahkan penggantian motor mahal tanpa opsi pemantauan sementara.</p>
  </details>
  <details>
  <summary><h3>E. Arsip spektrum mentah untuk audit dan tinjauan ulang</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Arsip spektrum mentah untuk audit dan tinjauan ulang pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Arsip spektrum mentah untuk audit dan tinjauan ulang secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Simpan file data mentah (RAW/CSV) beserta metadata pelat nama selama minimal umur pakai motor dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Arsip spektrum mentah untuk audit dan tinjauan ulang meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Simpan file data mentah (RAW/CSV) beserta metadata pelat nama selama minimal umur pakai motor. 2. Verifikasi kecukupan resolusi frekuensi (Δf ≤ 0,05 Hz) supaya puncak berdekatan pada analisis E. Arsip spektrum mentah untuk audit dan tinjauan ulang tidak melebur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat motor digulung ulang, perbandingan data sebelum-sesudah membuktikan mutu pengerjaan bengkel. <em>Latihan:</em> Mengapa arsip tangkapan layar gambar saja kurang memadai untuk pengolahan ulang FFT?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 12.E membahas arsip spektrum mentah untuk audit dan tinjauan ulang sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin integritas jejak audit mutu Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menghapus file rekaman asli setiap pergantian tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Tindak Lanjut dan Integrasi dengan CMMS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan alur tiket CMMS untuk setiap anomali arus dan isolasi motor hingga diverifikasi lulus pasca-perbaikan.</p>
  <details>
  <summary><h3>A. Alur penerbitan tiket CMMS berdasarkan tingkat keparahan</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Alur penerbitan tiket CMMS berdasarkan tingkat keparahan pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Alur penerbitan tiket CMMS berdasarkan tingkat keparahan (Buku 24).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah P1 (kritis: IR sangat rendah/arcing/BRB berat) &rarr; segera; P2 &rarr; shutdown terdekat; P3 &rarr; pantau ketat beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Alur penerbitan tiket CMMS berdasarkan tingkat keparahan merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. P1 (kritis: IR sangat rendah/arcing/BRB berat) &rarr; segera; P2 &rarr; shutdown terdekat; P3 &rarr; pantau ketat. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada A. Alur penerbitan tiket CMMS berdasarkan tingkat keparahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penerapan matriks prioritas mencegah menumpuknya pekerjaan darurat yang mengganggu jadwal rutin. <em>Latihan:</em> Susun contoh batas SLA untuk temuan PI = 1,2 dan temuan sideband rotor &minus;51 dB.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 13.A dibatasi pada evaluasi alur penerbitan tiket CMMS berdasarkan tingkat keparahan (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada konsep manajemen aset Buku 24.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membiarkan seluruh laporan motor tersimpan di email tanpa dibuatkan order kerja.</p>
  </details>
  <details>
  <summary><h3>B. Umpan balik penutupan tiket dan temuan visual overhaul</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Umpan balik penutupan tiket dan temuan visual overhaul mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Umpan balik penutupan tiket dan temuan visual overhaul (Buku 24).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Saat motor dibongkar, cocokkan temuan fisik (jumlah batang retak/noda lembap) dengan prediksi MCSA dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Umpan balik penutupan tiket dan temuan visual overhaul mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Saat motor dibongkar, cocokkan temuan fisik (jumlah batang retak/noda lembap) dengan prediksi MCSA. 2. Susun urutan bukti dari pengujian MCC hingga verifikasi pasca-overhaul untuk menutup analisis B. Umpan balik penutupan tiket dan temuan visual overhaul secara tuntas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Umpan balik fisik meningkatkan akurasi interpretasi analis untuk motor sejenis berikutnya. <em>Latihan:</em> Mengapa foto visual rotor atau belitan saat overhaul sangat berharga bagi tim PdM?</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 13.B berada pada operasional umpan balik penutupan tiket dan temuan visual overhaul (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus pembelajaran teknik PdM.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menutup tiket overhaul tanpa mencatat kondisi aktual di dalam motor.</p>
  </details>
  <details>
  <summary><h3>C. Uji terima pasca-perbaikan (acceptance test)</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Uji terima pasca-perbaikan (acceptance test) pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Uji terima pasca-perbaikan (acceptance test) terhadap batas kerja (Buku 24).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Motor hasil rewind wajib lulus IR/PI (IEEE 43-2013) sebelum dipasang, lalu diambil baseline MCSA baru beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Uji terima pasca-perbaikan (acceptance test) meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Motor hasil rewind wajib lulus IR/PI (IEEE 43-2013) sebelum dipasang, lalu diambil baseline MCSA baru. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada C. Uji terima pasca-perbaikan (acceptance test).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Langkah ganda ini mencegah motor cacat dari bengkel dipasang langsung ke jalur produksi kritis. <em>Latihan:</em> Sebutkan dua uji wajib sebelum motor hasil overhaul dinyatakan siap beroperasi penuh.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 13.C membahas uji terima pasca-perbaikan (acceptance test) sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan uji offline dan online di akhir siklus perbaikan.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari langsung menyalakan motor hasil gulung ulang tanpa pemeriksaan IR/PI penerimaan.</p>
  </details>
  <details>
  <summary><h3>D. KPI kinerja program pemantauan kondisi motor</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti KPI kinerja program pemantauan kondisi motor mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada KPI kinerja program pemantauan kondisi motor (Buku 24).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan KPI: % rute selesai, % akurasi diagnosis (hit rate), pengurangan motor terbakar tak terduga dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen KPI kinerja program pemantauan kondisi motor selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. KPI: % rute selesai, % akurasi diagnosis (hit rate), pengurangan motor terbakar tak terduga. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. KPI kinerja program pemantauan kondisi motor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penurunan jumlah kegagalan motor mendadak menunjukkan program berjalan efektif. <em>Latihan:</em> Hitung hit rate diagnosis jika 9 dari 10 temuan yang diperiksa fisik sesuai dengan prediksi awal.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 13.D membatasi diri pada praktik KPI kinerja program pemantauan kondisi motor (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan utama evaluasi tahunan manajemen pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengukur keberhasilan hanya dari jumlah rekaman spektrum yang diambil.</p>
  </details>
  <details>
  <summary><h3>E. Perencanaan suku cadang rotor dan motor cadangan</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Perencanaan suku cadang rotor dan motor cadangan pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Perencanaan suku cadang rotor dan motor cadangan (Buku 24).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Gunakan daftar tren motor berisiko P2 untuk memesan suku cadang jauh sebelum gagal beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Perencanaan suku cadang rotor dan motor cadangan dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan daftar tren motor berisiko P2 untuk memesan suku cadang jauh sebelum gagal. 2. Simpan spektrum referensi, kondisi beban aktual (%), dan status evaluasi E. Perencanaan suku cadang rotor dan motor cadangan di sistem CMMS untuk pembandingan periodik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Waktu tunggu pengadaan motor tegangan menengah bisa mencapai berbulan-bulan sehingga deteksi dini sangat bernilai. <em>Latihan:</em> Bagaimana tren MCSA membantu menekan biaya penyimpanan suku cadang berlebih?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 13.E khusus mencakup terapan perencanaan suku cadang rotor dan motor cadangan untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perawatan prediktif dengan manajemen logistik.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menunggu motor benar-benar mati baru mencari pemasok suku cadang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Manajemen Mutu, SOP, dan Kompetensi Analis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan SOP pengujian online/offline, kalibrasi alat ukur, kompetensi personel, serta audit internal berkala.</p>
  <details>
  <summary><h3>A. Penyusunan SOP MCSA dan uji tahanan isolasi terpadu</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Penyusunan SOP MCSA dan uji tahanan isolasi terpadu dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Penyusunan SOP MCSA dan uji tahanan isolasi terpadu secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Cantumkan ruang lingkup, K3 MCC, rasio CT, syarat beban, resolusi FFT, koreksi suhu, dan pelaporan secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Penyusunan SOP MCSA dan uji tahanan isolasi terpadu meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cantumkan ruang lingkup, K3 MCC, rasio CT, syarat beban, resolusi FFT, koreksi suhu, dan pelaporan. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada A. Penyusunan SOP MCSA dan uji tahanan isolasi terpadu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> SOP baku memastikan pergantian teknisi tidak menurunkan konsistensi data tren pabrik. <em>Latihan:</em> Sebutkan tiga elemen kunci yang membedakan SOP operasional MCSA dari ringkasan teori umum.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 14.A membahas penyusunan SOP MCSA dan uji tahanan isolasi terpadu sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan praktik dengan ISO 20958:2013 dan IEEE 43-2013.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membiarkan setiap analis memilih durasi rekam dan windowing secara acak.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi instrumen uji arus, megger, dan probe suhu</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Kalibrasi instrumen uji arus, megger, dan probe suhu sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Kalibrasi instrumen uji arus, megger, dan probe suhu (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Catat sertifikat kalibrasi tahunan serta cek cepat fungsi nol dan kontinuitas sebelum turun lapangan serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Kalibrasi instrumen uji arus, megger, dan probe suhu selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Catat sertifikat kalibrasi tahunan serta cek cepat fungsi nol dan kontinuitas sebelum turun lapangan. 2. Catat arus, tegangan, RPM aktual, dan hasil evaluasi B. Kalibrasi instrumen uji arus, megger, dan probe suhu merujuk panduan ISO 20958:2013 agar data dapat ditelusuri ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Megger yang tidak terkalibrasi dapat menampilkan angka IR meleset jauh pada kondisi lembap. <em>Latihan:</em> Langkah apa yang diambil bila uji cek mandiri alat menunjukkan selisih melebihi toleransi?</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 14.B membatasi diri pada praktik kalibrasi instrumen uji arus, megger, dan probe suhu (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga validitas bukti hukum dan asuransi.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari tetap memakai alat uji yang jatuh atau kabel uji retak tanpa pemeriksaan.</p>
  </details>
  <details>
  <summary><h3>C. Pembinaan analis dan tinjauan sejawat (peer review)</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Pembinaan analis dan tinjauan sejawat (peer review) dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Pembinaan analis dan tinjauan sejawat (peer review) (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Bentuk jenjang pengumpul data MCC, analis spektrum, dan peninjau akhir untuk temuan kritis secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Pembinaan analis dan tinjauan sejawat (peer review) dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk jenjang pengumpul data MCC, analis spektrum, dan peninjau akhir untuk temuan kritis. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada C. Pembinaan analis dan tinjauan sejawat (peer review).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Validasi silang oleh analis senior menekan risiko salah diagnosis akibat harmonik VFD. <em>Latihan:</em> Mengapa validasi rekan sejawat penting sebelum merekomendasikan penggantian motor besar?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 14.C khusus mencakup terapan pembinaan analis dan tinjauan sejawat (peer review) untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan keandalan tata kelola program.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengandalkan satu orang analis tanpa kaderisasi dan cadangan kompetensi.</p>
  </details>
  <details>
  <summary><h3>D. Audit internal berkala kualitas arsip dan kepatuhan K3</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Audit internal berkala kualitas arsip dan kepatuhan K3 sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Audit internal berkala kualitas arsip dan kepatuhan K3 terhadap batas kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Periksa sampel laporan: kelengkapan data beban, resolusi &Delta;f, koreksi 40 &deg;C, dan penutupan WO serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Audit internal berkala kualitas arsip dan kepatuhan K3 merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Periksa sampel laporan: kelengkapan data beban, resolusi &Delta;f, koreksi 40 &deg;C, dan penutupan WO. 2. Verifikasi kecukupan resolusi frekuensi (Δf ≤ 0,05 Hz) supaya puncak berdekatan pada analisis D. Audit internal berkala kualitas arsip dan kepatuhan K3 tidak melebur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Audit rutin semesteran mengungkap kekurangan kecil seperti lupa mencatat suhu belitan saat uji megger. <em>Latihan:</em> Susun empat butir daftar periksa audit mutu laporan MCSA dan IR/PI.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 14.D dibatasi pada evaluasi audit internal berkala kualitas arsip dan kepatuhan k3 (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keberlanjutan mutu jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari tidak pernah mengevaluasi kualitas laporan sampai terjadi kerusakan motor besar.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan perubahan (MOC) pada modifikasi VFD/motor</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Pengelolaan perubahan (MOC) pada modifikasi VFD/motor dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Pengelolaan perubahan (MOC) pada modifikasi VFD/motor (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Penggantian motor atau perubahan penggerak VFD memicu pembaruan data pelat nama dan baseline baru secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Pengelolaan perubahan (MOC) pada modifikasi VFD/motor mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Penggantian motor atau perubahan penggerak VFD memicu pembaruan data pelat nama dan baseline baru. 2. Catat frekuensi keluaran aktual VFD saat pengambilan spektrum E. Pengelolaan perubahan (MOC) pada modifikasi VFD/motor agar pita sisi tidak keliru dibandingkan dengan data 50 Hz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Data jumlah kutub dan batang rotor baru wajib dimasukkan ke sistem agar perhitungan frekuensi tetap akurat. <em>Latihan:</em> Mengapa perubahan dari start langsung (DOL) ke VFD mengharuskan pengambilan ulang spektrum baseline?</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 14.E berada pada operasional pengelolaan perubahan (MOC) pada modifikasi VFD/motor (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi rute dan baseline motor pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan spektrum baseline motor lama setelah motor diganti unit baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Evaluasi Ekonomi dan ROI Program Pemantauan Motor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membimbing penyusunan bukti nilai finansial program MCSA dan IR/PI berdasarkan pencegahan kerusakan motor besar dan pengurangan waktu henti.</p>
  <details>
  <summary><h3>A. Menghitung biaya kerusakan motor yang dicegah</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Menghitung biaya kerusakan motor yang dicegah bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Menghitung biaya kerusakan motor yang dicegah secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Manfaat = biaya henti dicegah + selisih perbaikan dini vs kerusakan fatal inti stator/rotor agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Menghitung biaya kerusakan motor yang dicegah dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Manfaat = biaya henti dicegah + selisih perbaikan dini vs kerusakan fatal inti stator/rotor. 2. Periksa ketidakseimbangan arus dan tegangan tiga fasa secara serentak untuk mengonfirmasi temuan A. Menghitung biaya kerusakan motor yang dicegah berasal dari gangguan stator atau sumber PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Deteksi dini batang rotor patah menghindari pecahnya rotor yang dapat menghancurkan belitan stator senilai ratusan juta rupiah. <em>Latihan:</em> Hitung penghematan bersih bila perbaikan terencana Rp45.000.000 mencegah kerusakan fatal dan henti senilai Rp260.000.000.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 15.A khusus mencakup terapan menghitung biaya kerusakan motor yang dicegah untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung justifikasi investasi program.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan biaya perbaikan dini dengan biaya penggantian total motor baru.</p>
  </details>
  <details>
  <summary><h3>B. Dampak efisiensi energi motor yang sehat</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Dampak efisiensi energi motor yang sehat pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Dampak efisiensi energi motor yang sehat secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Batang rotor patah dan arus tak seimbang menaikkan rugi tembaga dan menurunkan efisiensi operasi dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Dampak efisiensi energi motor yang sehat merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Batang rotor patah dan arus tak seimbang menaikkan rugi tembaga dan menurunkan efisiensi operasi. 2. Catat arus, tegangan, RPM aktual, dan hasil evaluasi B. Dampak efisiensi energi motor yang sehat merujuk panduan ISO 20958:2013 agar data dapat ditelusuri ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Memperbaiki sumber ketidakseimbangan tegangan juga menurunkan suhu kerja dan memperpanjang umur isolasi. <em>Latihan:</em> Mengapa penurunan efisiensi motor 2% pada motor 200 kW yang berjalan 8.000 jam sangat terasa di tagihan listrik?</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 15.B dibatasi pada evaluasi dampak efisiensi energi motor yang sehat (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan keandalan motor dengan agenda penghematan energi.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan biaya rugi energi harian dari motor yang berjalan panas.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan ROI dan payback period program</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Perhitungan ROI dan payback period program bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Perhitungan ROI dan payback period program (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran ROI = [(Manfaat total &minus; Biaya program) / Biaya program] &times; 100% agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ROI = Return on Investment (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: ROI = [(Manfaat total &minus; Biaya program) / Biaya program] &times; 100%. 2. Simpan spektrum referensi, kondisi beban aktual (%), dan status evaluasi C. Perhitungan ROI dan payback period program di sistem CMMS untuk pembandingan periodik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Biaya tahunan Rp160.000.000 (alat/jasa/pelatihan) dengan manfaat tervalidasi Rp480.000.000 menghasilkan ROI 200,0% (payback 4,0 bulan). <em>Latihan:</em> Hitung ROI program bila biaya tahunan Rp120.000.000 dan total manfaat yang terverifikasi Rp300.000.000.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 15.C berada pada operasional perhitungan ROI dan payback period program (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan persetujuan anggaran dari manajemen puncak.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menghitung manfaat tanpa memasukkan biaya pelatihan dan kalibrasi alat.</p>
  </details>
  <details>
  <summary><h3>D. Keputusan layanan internal vs konsultan spesialis ESA</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Keputusan layanan internal vs konsultan spesialis ESA pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Keputusan layanan internal vs konsultan spesialis ESA (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Pabrik besar beraset banyak lebih hemat membangun tim internal; pabrik kecil efisien memakai kontraktor tahunan dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Keputusan layanan internal vs konsultan spesialis ESA meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Pabrik besar beraset banyak lebih hemat membangun tim internal; pabrik kecil efisien memakai kontraktor tahunan. 2. Catat arus, tegangan, RPM aktual, dan hasil evaluasi D. Keputusan layanan internal vs konsultan spesialis ESA merujuk panduan ISO 20958:2013 agar data dapat ditelusuri ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Banyak pabrik menggabungkan uji IR/PI rutin oleh teknisi internal dengan survei ESA spesialis dua kali setahun. <em>Latihan:</em> Sebutkan dua kriteria penentu apakah pabrik perlu membeli alat ESA sendiri atau menyewa jasa.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 15.D membahas keputusan layanan internal vs konsultan spesialis ESA sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan perencanaan sumber daya dan kompetensi analis pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membeli alat mahal yang jarang dipakai karena kurangnya pelatihan analis.</p>
  </details>
  <details>
  <summary><h3>E. Laporan nilai tambah tahunan untuk manajemen</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Laporan nilai tambah tahunan untuk manajemen bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Laporan nilai tambah tahunan untuk manajemen terhadap batas kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Sajikan grafik penurunan kegagalan motor kritis, kenaikan MTBF, dan nilai rupiah henti yang dicegah agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MTBF = rata-rata selang waktu antar kegagalan (jam atau bulan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Sajikan grafik penurunan kegagalan motor kritis, kenaikan MTBF, dan nilai rupiah henti yang dicegah. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada E. Laporan nilai tambah tahunan untuk manajemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Bukti angka terverifikasi menjaga kesinambungan pendanaan program perawatan prediktif. <em>Latihan:</em> Mengapa mencatat motor yang 'berhasil diselamatkan' sama pentingnya dengan mencatat motor rusak?</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 15.E membatasi diri pada praktik laporan nilai tambah tahunan untuk manajemen (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan keluaran teknis CMMS pada Bab 13 ke tingkat manajemen.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyampaikan laporan tahunan hanya berupa daftar grafik spektrum tanpa ringkasan finansial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Diagnostik Motor dengan Penggerak Frekuensi Variabel (VFD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tantangan khusus pemantauan arus dan tahanan isolasi pada motor yang dikendalikan inverter atau VFD.</p>
  <details>
  <summary><h3>A. Karakteristik spektrum arus pada keluaran PWM VFD</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Karakteristik spektrum arus pada keluaran PWM VFD mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Karakteristik spektrum arus pada keluaran PWM VFD (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Frekuensi fundamental berubah sesuai setelan Hz; harmonik switching PWM memperkaya spektrum tinggi dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Karakteristik spektrum arus pada keluaran PWM VFD mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Frekuensi fundamental berubah sesuai setelan Hz; harmonik switching PWM memperkaya spektrum tinggi. 2. Catat frekuensi keluaran aktual VFD saat pengambilan spektrum A. Karakteristik spektrum arus pada keluaran PWM VFD agar pita sisi tidak keliru dibandingkan dengan data 50 Hz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Merekam pada frekuensi referensi tetap (mis. 50 Hz atau 40 Hz) mempermudah perbandingan tren antar periode. <em>Latihan:</em> Mengapa penting mencatat frekuensi keluaran VFD saat mengambil rekaman MCSA?</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 16.A berada pada operasional karakteristik spektrum arus pada keluaran PWM VFD (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3 dan Bab 8 untuk instalasi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan rumus slip 50 Hz saat motor sebenarnya sedang dijalankan pada 32 Hz.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya arus poros (shaft current) dan fluting bantalan</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Bahaya arus poros (shaft current) dan fluting bantalan pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Bahaya arus poros (shaft current) dan fluting bantalan secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Tegangan mode bersama (common-mode) memicu lucutan listrik lewat bantalan sehingga muncul cacat alur beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Bahaya arus poros (shaft current) dan fluting bantalan meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tegangan mode bersama (common-mode) memicu lucutan listrik lewat bantalan sehingga muncul cacat alur. 2. Catat arus, tegangan, RPM aktual, dan hasil evaluasi B. Bahaya arus poros (shaft current) dan fluting bantalan merujuk panduan ISO 20958:2013 agar data dapat ditelusuri ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kombinasi deteksi ultrasonik/vibrasi (Buku 33/36) dan inspeksi cincin pentanahan poros mencegah kerusakan dini. <em>Latihan:</em> Sebutkan dua tindakan mitigasi umum untuk mencegah arus poros pada motor VFD.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 16.B membahas bahaya arus poros (shaft current) dan fluting bantalan sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Eskalasi perlindungan kelistrikan merujuk bidang 04 KELISTRIKAN.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti bantalan berulang kali tanpa memeriksa tegangan poros.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran IR/PI pada motor VFD dan pengamanan inverter</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Pengukuran IR/PI pada motor VFD dan pengamanan inverter mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Pengukuran IR/PI pada motor VFD dan pengamanan inverter secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Wajib lepas kabel motor dari terminal keluaran inverter sebelum menerapkan tegangan DC megger dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Pengukuran IR/PI pada motor VFD dan pengamanan inverter selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Wajib lepas kabel motor dari terminal keluaran inverter sebelum menerapkan tegangan DC megger. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada C. Pengukuran IR/PI pada motor VFD dan pengamanan inverter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Tegangan uji 500–1.000 V DC dari megger dapat merusak modul semikonduktor IGBT di dalam VFD jika tidak dipisahkan. <em>Latihan:</em> Jelaskan langkah isolasi wajib sebelum melakukan uji IR pada motor yang terhubung ke VFD.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 16.C membatasi diri pada praktik pengukuran IR/PI pada motor VFD dan pengamanan inverter (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prosedur keselamatan uji offline IR/PI pada Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menguji megger langsung dari busbar tanpa memutuskan sambungan inverter.</p>
  </details>
  <details>
  <summary><h3>D. Batas pendinginan motor VFD pada putaran rendah</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Batas pendinginan motor VFD pada putaran rendah pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Batas pendinginan motor VFD pada putaran rendah (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Aliran kipas internal turun drastis di bawah 30 Hz sehingga suhu stator dapat naik meski arus normal beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Batas pendinginan motor VFD pada putaran rendah dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aliran kipas internal turun drastis di bawah 30 Hz sehingga suhu stator dapat naik meski arus normal. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. Batas pendinginan motor VFD pada putaran rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pantau kondisi suhu stator (Buku 35) bersama data beban arus agar isolasi tidak menua cepat. <em>Latihan:</em> Mengapa pemantauan gabungan suhu dan arus lebih penting pada motor VFD putaran rendah?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 16.D khusus mencakup terapan batas pendinginan motor VFD pada putaran rendah untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 37 dengan termografi Buku 35.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan batas operasi kontinu motor standar dengan motor berpendingin mandiri.</p>
  </details>
  <details>
  <summary><h3>E. Baseline bertahap untuk beberapa titik kecepatan kerja</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Baseline bertahap untuk beberapa titik kecepatan kerja mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Baseline bertahap untuk beberapa titik kecepatan kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Simpan spektrum baseline pada minimal dua titik operasi dominan (mis. 35 Hz dan 50 Hz) dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Baseline bertahap untuk beberapa titik kecepatan kerja merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan spektrum baseline pada minimal dua titik operasi dominan (mis. 35 Hz dan 50 Hz). 2. Verifikasi kecukupan resolusi frekuensi (Δf ≤ 0,05 Hz) supaya puncak berdekatan pada analisis E. Baseline bertahap untuk beberapa titik kecepatan kerja tidak melebur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Perbandingan terhadap titik operasi yang setara mencegah kesalahan baca akibat perubahan beban kipas/pompa. <em>Latihan:</em> Kapan diperlukan lebih dari satu spektrum baseline untuk sebuah motor VFD?</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 16.E dibatasi pada evaluasi baseline bertahap untuk beberapa titik kecepatan kerja (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pengelolaan rute Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membandingkan spektrum 30 Hz bulan ini dengan spektrum 50 Hz bulan lalu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Analisis Kegagalan Motor dan Penyelidikan Akar Masalah (RCFA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu cara menggabungkan data historis MCSA, IR/PI, dan temuan fisik overhaul untuk mencegah kegagalan berulang.</p>
  <details>
  <summary><h3>A. Pemetaan bukti listrik dan mekanik pasca-kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Pemetaan bukti listrik dan mekanik pasca-kegagalan sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Pemetaan bukti listrik dan mekanik pasca-kegagalan (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Kumpulkan log relay, tren MCSA, hasil IR/PI terakhir, foto kerusakan belitan, dan catatan bantalan serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Pemetaan bukti listrik dan mekanik pasca-kegagalan selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Kumpulkan log relay, tren MCSA, hasil IR/PI terakhir, foto kerusakan belitan, dan catatan bantalan. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada A. Pemetaan bukti listrik dan mekanik pasca-kegagalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Integrasi seluruh bukti memisahkan apakah kerusakan berawal dari gangguan listrik, panas, atau masalah mekanik. <em>Latihan:</em> Sebutkan empat data wajib yang dikumpulkan dalam 24 jam pertama setelah kegagalan motor kritis.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 17.A membatasi diri pada praktik pemetaan bukti listrik dan mekanik pasca-kegagalan (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung proses RCFA bersama Buku 24 dan Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membuang komponen rusak ke tempat rongsokan sebelum difoto dan didokumentasikan.</p>
  </details>
  <details>
  <summary><h3>B. Mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Panas berlebih merata: overload; satu fasa gosong: single-phasing; lilitan awal rusak: lonjakan tegangan secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Panas berlebih merata: overload; satu fasa gosong: single-phasing; lilitan awal rusak: lonjakan tegangan. 2. Periksa ketidakseimbangan arus dan tegangan tiga fasa secara serentak untuk mengonfirmasi temuan B. Mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan berasal dari gangguan stator atau sumber PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pola visual belitan saat dibongkar menjadi bukti pamungkas untuk memvalidasi akar masalah listrik. <em>Latihan:</em> Apa arti visual jika hanya satu kelompok fasa belitan yang hangus sementara dua fasa lain masih utuh?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 17.B khusus mencakup terapan mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas disiplin bidang 04 KELISTRIKAN.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyalahkan kualitas merek motor tanpa menyelidiki kondisi suplai listrik.</p>
  </details>
  <details>
  <summary><h3>C. Memvalidasi akurasi diagnosis MCSA dari inspeksi rotor</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Memvalidasi akurasi diagnosis MCSA dari inspeksi rotor sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Memvalidasi akurasi diagnosis MCSA dari inspeksi rotor secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Bandingkan jumlah dan posisi retak batang rotor aktual dengan estimasi keparahan sideband sebelumnya serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Memvalidasi akurasi diagnosis MCSA dari inspeksi rotor merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Bandingkan jumlah dan posisi retak batang rotor aktual dengan estimasi keparahan sideband sebelumnya. 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik C. Memvalidasi akurasi diagnosis MCSA dari inspeksi rotor untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Hasil perbandingan ini mengkalibrasi ulang tingkat kepercayaan model evaluasi lokal di pabrik. <em>Latihan:</em> Mengapa pencatatan jumlah batang patah aktual berguna bagi peningkatan analisis di masa depan?</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 17.C dibatasi pada evaluasi memvalidasi akurasi diagnosis MCSA dari inspeksi rotor (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup umpan balik peningkatan mutu analisis pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari tidak pernah mengevaluasi kembali kesesuaian prediksi dengan kondisi bongkar fisik.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun tindakan korektif permanen untuk mencegah ulang</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Menyusun tindakan korektif permanen untuk mencegah ulang dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Menyusun tindakan korektif permanen untuk mencegah ulang secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Pisahkan tindakan sementara (ganti motor) dari tindakan akar masalah (perbaiki ventilasi/tegangan/pelumasan) secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Menyusun tindakan korektif permanen untuk mencegah ulang mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan tindakan sementara (ganti motor) dari tindakan akar masalah (perbaiki ventilasi/tegangan/pelumasan). 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. Menyusun tindakan korektif permanen untuk mencegah ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Rekomendasi RCFA harus memiliki penanggung jawab dan tenggat waktu yang dilacak di CMMS. <em>Latihan:</em> Berikan satu contoh tindakan korektif permanen untuk kegagalan motor akibat debu lembap.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 17.D berada pada operasional menyusun tindakan korektif permanen untuk mencegah ulang (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat keandalan aset jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari berhenti pada tindakan mengganti motor baru tanpa menghapus penyebab kerusakan.</p>
  </details>
  <details>
  <summary><h3>E. Berbagi pelajaran (lessons learned) antar tim pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Berbagi pelajaran (lessons learned) antar tim pemeliharaan sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Berbagi pelajaran (lessons learned) antar tim pemeliharaan (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Terbitkan ringkasan 1 halaman berisi gejala awal, akar masalah, dan tanda peringatan dini untuk tim lain serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Berbagi pelajaran (lessons learned) antar tim pemeliharaan meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tolok ukur: Terbitkan ringkasan 1 halaman berisi gejala awal, akar masalah, dan tanda peringatan dini untuk tim lain. 2. Catat arus, tegangan, RPM aktual, dan hasil evaluasi E. Berbagi pelajaran (lessons learned) antar tim pemeliharaan merujuk panduan ISO 20958:2013 agar data dapat ditelusuri ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Satu pelajaran dari kegagalan pompa di lini A dapat menyelamatkan lima motor identik di lini B. <em>Latihan:</em> Sebutkan tiga bagian utama lembar pelajaran kegagalan motor agar mudah dipahami operator.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 17.E membahas berbagi pelajaran (lessons learned) antar tim pemeliharaan sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi budaya perbaikan berkelanjutan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpan hasil investigasi hanya di folder pribadi tanpa disebarkan ke tim terkait.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Diagnostik Motor dari MCC hingga Overhaul</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh konsep dalam Buku 37 melalui tiga skenario pabrik dan panduan 90 hari memulai program.</p>
  <details>
  <summary><h3>A. Kasus 1: Motor pompa air pendingin 160 kW dengan sideband rotor</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Kasus 1: Motor pompa air pendingin 160 kW dengan sideband rotor pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Kasus 1: Motor pompa air pendingin 160 kW dengan sideband rotor terhadap batas kerja (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Data: 4 kutub, 50 Hz, <em>n</em><sub>r</sub> = 1.473 RPM (<em>s</em> = 0,018), sideband di 48,2 Hz dan 51,8 Hz pada &minus;43 dB dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>n</em><sub>r</sub> = kecepatan aktual rotor (RPM); <em>s</em> = slip rotor tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Data: 4 kutub, 50 Hz, <em>n</em><sub>r</sub> = 1.473 RPM (<em>s</em> = 0,018), sideband di 48,2 Hz dan 51,8 Hz pada &minus;43 dB. 2. Evaluasi selisih amplitudo sideband terhadap fundamental (dB) pada topik A. Kasus 1: Motor pompa air pendingin 160 kW dengan sideband rotor untuk membedakan indikasi bar retak dari fluktuasi beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Uji dua beban memastikan puncak bergeser mengikuti slip; overhaul saat shutdown menemukan 2 batang rotor retak sebelum merusak stator. <em>Latihan:</em> Hitung ulang letak sideband bila beban turun sehingga kecepatan naik menjadi 1.482 RPM.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 18.A dibatasi pada evaluasi kasus 1: motor pompa air pendingin 160 kW dengan sideband rotor (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3, Bab 4, Bab 11, Bab 12, dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menunda pemeriksaan hingga motor tidak sanggup start saat puncak produksi.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Motor blower dengan PI rendah pasca-musim hujan</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Kasus 2: Motor blower dengan PI rendah pasca-musim hujan bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Kasus 2: Motor blower dengan PI rendah pasca-musim hujan (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Data: kelas F, 380 V, IR<sub>1</sub> = 85 M&Omega;, IR<sub>10</sub> = 110 M&Omega;, PI = 1,29 pada 28 &deg;C agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IR<sub>1</sub>/IR<sub>10</sub> = tahanan isolasi pada menit ke-1 dan ke-10 (M&Omega;).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Data: kelas F, 380 V, IR<sub>1</sub> = 85 M&Omega;, IR<sub>10</sub> = 110 M&Omega;, PI = 1,29 pada 28 &deg;C. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada B. Kasus 2: Motor blower dengan PI rendah pasca-musim hujan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sesuai IEEE 43-2013, motor ditahan dan dikeringkan dalam oven terkendali hingga IR terkoreksi 40 &deg;C melampaui 100 M&Omega; dan PI = 2,4. <em>Latihan:</em> Hitung nilai PI awal dan jelaskan mengapa motor tidak boleh langsung diuji tegangan tinggi.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 18.B berada pada operasional kasus 2: motor blower dengan PI rendah pasca-musim hujan (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum prosedur dan interpretasi IR/PI pada Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memaksa menyalakan motor lembap hingga terjadi hubung singkat fasa ke tanah.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Kolaborasi MCSA dan vibrasi pada motor VFD 90 kW</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Kasus 3: Kolaborasi MCSA dan vibrasi pada motor VFD 90 kW pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Kasus 3: Kolaborasi MCSA dan vibrasi pada motor VFD 90 kW (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Data: bunyi mendengung dan arus tak seimbang 4%; spektrum vibrasi normal rendah dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Kasus 3: Kolaborasi MCSA dan vibrasi pada motor VFD 90 kW meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: Data: bunyi mendengung dan arus tak seimbang 4%; spektrum vibrasi normal rendah. 2. Catat frekuensi keluaran aktual VFD saat pengambilan spektrum C. Kasus 3: Kolaborasi MCSA dan vibrasi pada motor VFD 90 kW agar pita sisi tidak keliru dibandingkan dengan data 50 Hz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemeriksaan tegangan fasa dan kualitas daya menunjukkan masalah di sambungan inverter, bukan pada rotor atau bantalan. <em>Latihan:</em> Jelaskan penghematan biaya dari verifikasi listrik sebelum membongkar motor mekanik.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 18.C membahas kasus 3: kolaborasi MCSA dan vibrasi pada motor VFD 90 kW sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 7, Bab 10, dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membongkar bantalan dan rotor ketika sumber anomali berada di suplai listrik.</p>
  </details>
  <details>
  <summary><h3>D. Rencana 90 hari memulai program MCSA dan IR/PI pabrik</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Rencana 90 hari memulai program MCSA dan IR/PI pabrik bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Rencana 90 hari memulai program MCSA dan IR/PI pabrik secara konsisten (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Hari 1–30: inventaris motor kritis &amp; SOP; Hari 31–60: uji IR/PI &amp; baseline MCSA perdana; Hari 61–90: integrasi CMMS &amp; laporan awal agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Rencana 90 hari memulai program MCSA dan IR/PI pabrik selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kriteria: Hari 1–30: inventaris motor kritis &amp; SOP; Hari 31–60: uji IR/PI &amp; baseline MCSA perdana; Hari 61–90: integrasi CMMS &amp; laporan awal. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada D. Rencana 90 hari memulai program MCSA dan IR/PI pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pendekatan bertahap dimulai dari 20–30 motor paling kritis agar hasil cepat terlihat dan terkelola. <em>Latihan:</em> Modifikasi tahapan 90 hari pertama bila sebagian besar motor pabrik tidak memiliki data jumlah batang rotor.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 18.D membatasi diri pada praktik rencana 90 hari memulai program MCSA dan IR/PI pabrik (ISO 20958:2013), di luar teori elektromagnetik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan praktis implementasi seluruh Buku 37.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari langsung memantau ratusan motor kecil tanpa mengutamakan unit kritis terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa kesiapan audit mutu tahunan program</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Daftar periksa kesiapan audit mutu tahunan program pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Daftar periksa kesiapan audit mutu tahunan program secara sah dan terukur (ISO 20958:2013).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme 10 butir kunci: SOP, K3 MCC, kalibrasi CT/megger, arsip spektrum mentah, koreksi suhu 40 &deg;C, KPI CMMS, ROI dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ROI = Return on Investment (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Parameter: 10 butir kunci: SOP, K3 MCC, kalibrasi CT/megger, arsip spektrum mentah, koreksi suhu 40 &deg;C, KPI CMMS, ROI. 2. Koreksi bacaan tahanan isolasi ke suhu acuan 40°C sesuai IEEE 43-2013 sebelum menilai status kelayakan pada E. Daftar periksa kesiapan audit mutu tahunan program.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Tinjauan berkala memastikan konsistensi teknis sesuai ISO 20958:2013 dan IEEE 43-2013. <em>Latihan:</em> Tambahkan dua butir khusus untuk fasilitas yang mengoperasikan banyak motor tegangan menengah 6 kV.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 18.E khusus mencakup terapan daftar periksa kesiapan audit mutu tahunan program untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian manajemen mutu dan audit pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan audit arsip hingga terjadi kegagalan motor kritis.</p>
  </details>
</details>
