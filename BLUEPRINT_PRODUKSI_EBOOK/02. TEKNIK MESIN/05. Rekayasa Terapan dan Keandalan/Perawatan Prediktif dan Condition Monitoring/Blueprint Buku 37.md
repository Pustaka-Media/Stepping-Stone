<h1>Arus yang Mencurigakan: MCSA dan Analisis Motor</h1>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> Motor current signature analysis (MCSA): prinsip analisis spektrum arus motor; deteksi broken rotor bar, eccentricity, winding problems, beban tidak seimbang, cavitation pompa sekilas; insulation resistance (IR) dan polarization index (PI); kapan MCSA dipilih dibanding getaran; integrasi dengan Buku 33 (Rekayasa Terapan dan Keandalan). TIDAK membahas desain motor dan teori elektromagnet (milik bidang 04 KELISTRIKAN), tidak membahas proteksi motor penuh dan relay (milik bidang 04 KELISTRIKAN), dan tidak membahas desain belitan maupun perancangan VFD.</p>

<p><strong>Rujukan Standar Utama:</strong></p>
<ul>
  <li>ISO 20958:2013, <em>Condition monitoring and diagnostics of machine systems — Electrical signature analysis of three-phase induction motors</em> (sideband <em>f</em><sub>1</sub>(1 &plusmn; 2<em>s</em>), ambang indikasi batang rotor patah sekitar &minus;50 dB terhadap fundamental).</li>
  <li>IEEE 43-2013, <em>Recommended Practice for Testing Insulation Resistance of Electric Machinery</em> (PI = IR<sub>10</sub>/IR<sub>1</sub> &ge; 2,0 untuk kelas B/F/H; koreksi suhu ke 40 &deg;C).</li>
  <li>Buku 33 (Rekayasa Terapan dan Keandalan), integrasi analisis getaran dengan diagnostik arus motor.</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan MCSA dan Uji Tahanan Isolasi dalam PdM Motor</h2></summary>

<p><em>Konteks bab:</em> Bab pembuka memetakan peran analisis spektrum arus motor (MCSA) secara online dan uji IR/PI secara offline sesuai ISO 20958:2013 serta IEEE 43-2013.</p>

  <details>
  <summary><h3>A. Posisi MCSA pada pemeliharaan motor induksi tiga fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil posisi mcsa pada pemeliharaan motor induksi tiga fasa berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan posisi mcsa pada pemeliharaan motor induksi tiga fasa sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Motor sebagai transduser: anomali listrik dan beban mekanik termodulasi pada arus stator.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada posisi mcsa pada pemeliharaan motor induksi tiga fasa.</li>
    <li>Pencegahan kekeliruan: menganggap MCSA hanya dapat dilakukan langsung di bodi mesin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah posisi mcsa pada pemeliharaan motor induksi tiga fasa dibakukan agar rekaman spektrum dan laporan kedudukan mcsa dan uji tahanan isolasi dalam pdm motor konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Motor sebagai transduser: anomali listrik dan beban mekanik termodulasi pada arus stator.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan posisi mcsa pada pemeliharaan motor induksi tiga fasa.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan IEEE 43-2013.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dengan menjepit tang arus (CT) pada kabel fasa di dalam panel MCC, motor bawah air atau di zona berbahaya dapat dipantau dari ruang kontrol.</p>
  <p><em>Latihan:</em> Sebutkan tiga jenis motor atau lokasi pemasangan yang sangat diuntungkan oleh pemantauan MCSA jarak jauh.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 1.A berada pada operasional posisi mcsa pada pemeliharaan motor induksi tiga fasa (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Buku 33 untuk perbandingan metode getaran.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap MCSA hanya dapat dilakukan langsung di bodi mesin.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah posisi mcsa pada pemeliharaan motor induksi tiga fasa untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan pengujian online (MCSA/ESA) dan offline (IR/PI)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik perbedaan pengujian online (mcsa/esa) dan offline (ir/pi) menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan perbedaan pengujian online (mcsa/esa) dan offline (ir/pi) sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Online: saat motor berbeban (&ge;70% nominal); offline: saat motor berhenti dan terisolasi penuh.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada perbedaan pengujian online (mcsa/esa) dan offline (ir/pi).</li>
    <li>Pencegahan kekeliruan: mencoba menangkap batang rotor retak hanya dengan megger tahanan isolasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol perbedaan pengujian online (mcsa/esa) dan offline (ir/pi) menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam kedudukan mcsa dan uji tahanan isolasi dalam pdm motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Online: saat motor berbeban (&ge;70% nominal); offline: saat motor berhenti dan terisolasi penuh.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan perbedaan pengujian online (mcsa/esa) dan offline (ir/pi).</li>
    <li>Evaluasi margin peringatan sesuai ketentuan IEEE 43-2013.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> MCSA menangkap retak batang rotor dan eksentrisitas saat beroperasi, sedangkan uji IR/PI mengukur kelembapan dan degradasi isolasi belitan.</p>
  <p><em>Latihan:</em> Kelompokkan enam jenis gejala kerusakan motor ke dalam uji online atau uji offline.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 1.B membahas perbedaan pengujian online (mcsa/esa) dan offline (ir/pi) sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Memisahkan prosedur Bab 4–9 (online) dan Bab 10–11 (offline).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mencoba menangkap batang rotor retak hanya dengan megger tahanan isolasi.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren perbedaan pengujian online (mcsa/esa) dan offline (ir/pi) (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Peluang deteksi dini pada kurva P-F motor industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan peluang deteksi dini pada kurva p-f motor industri (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan peluang deteksi dini pada kurva p-f motor industri sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Indikasi sideband rotor patah sering muncul jauh sebelum getaran poros dan panas bodi meningkat tajam.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada peluang deteksi dini pada kurva p-f motor industri.</li>
    <li>Pencegahan kekeliruan: menunggu motor gagal start baru melakukan pemeriksaan arus pertama kali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis peluang deteksi dini pada kurva p-f motor industri mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji kedudukan mcsa dan uji tahanan isolasi dalam pdm motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Indikasi sideband rotor patah sering muncul jauh sebelum getaran poros dan panas bodi meningkat tajam.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan peluang deteksi dini pada kurva p-f motor industri.</li>
    <li>Periksa anomali berulang sesuai ketentuan IEEE 43-2013.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Tren amplitudo sideband &minus;56 dB ke &minus;45 dB dalam 6 bulan memberi waktu cukup untuk menyiapkan rotor cadangan saat shutdown.</p>
  <p><em>Latihan:</em> Hitung selisih waktu respons jika anomali arus muncul pada minggu ke-4 dari total 24 minggu sebelum gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 1.C membatasi diri pada praktik peluang deteksi dini pada kurva p-f motor industri (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemantauan suhu di Buku 35 dan vibrasi di Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menunggu motor gagal start baru melakukan pemeriksaan arus pertama kali.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan peluang deteksi dini pada kurva p-f motor industri (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Ruang lingkup standar ISO 20958:2013 dan IEEE 43-2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep ruang lingkup standar iso 20958:2013 dan ieee 43-2013 secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan ruang lingkup standar iso 20958:2013 dan ieee 43-2013 sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: ISO 20958:2013 mengatur ESA motor induksi tiga fasa; IEEE 43-2013 mengatur uji IR &amp; PI.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada ruang lingkup standar iso 20958:2013 dan ieee 43-2013.</li>
    <li>Pencegahan kekeliruan: menetapkan ambang lulus/gagal berdasarkan tebakan pribadi tanpa rujukan standar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran ruang lingkup standar iso 20958:2013 dan ieee 43-2013 menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam kedudukan mcsa dan uji tahanan isolasi dalam pdm motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): ISO 20958:2013 mengatur ESA motor induksi tiga fasa; IEEE 43-2013 mengatur uji IR &amp; PI.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan ruang lingkup standar iso 20958:2013 dan ieee 43-2013.</li>
    <li>Hitung parameter spektrum sesuai ketentuan IEEE 43-2013.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Mengacu dua standar ini memastikan ambang evaluasi sideband dan batas PI seragam antar analis dan vendor.</p>
  <p><em>Latihan:</em> Sebutkan satu contoh parameter yang dibakukan oleh ISO 20958:2013 dan satu oleh IEEE 43-2013.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1.D khusus mencakup terapan ruang lingkup standar iso 20958:2013 dan ieee 43-2013 untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar tata kelola mutu program Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menetapkan ambang lulus/gagal berdasarkan tebakan pribadi tanpa rujukan standar.</p>

  <p><strong>Catatan:</strong> Simpan catatan ruang lingkup standar iso 20958:2013 dan ieee 43-2013 beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>E. Batas kewenangan dengan bidang 04 KELISTRIKAN</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis batas kewenangan dengan bidang 04 kelistrikan sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan batas kewenangan dengan bidang 04 kelistrikan sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Fokus Buku 37 ialah diagnostik kondisi mesin; desain belitan dan setelan proteksi relay berada di bidang 04.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada batas kewenangan dengan bidang 04 kelistrikan.</li>
    <li>Pencegahan kekeliruan: mengubah setelan relay beban lebih sendiri tanpa perhitungan koordinasi bidang 04.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi batas kewenangan dengan bidang 04 kelistrikan membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada kedudukan mcsa dan uji tahanan isolasi dalam pdm motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Fokus Buku 37 ialah diagnostik kondisi mesin; desain belitan dan setelan proteksi relay berada di bidang 04.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan batas kewenangan dengan bidang 04 kelistrikan.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan IEEE 43-2013.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat ditemukan arus tak seimbang berat atau IR sangat rendah, analis menyerahkan tindak lanjut perbaikan kelistrikan ke insinyur listrik.</p>
  <p><em>Latihan:</em> Jelaskan perbedaan peran antara analis PdM dan insinyur proteksi listrik pada kejadian trip motor.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1.E dibatasi pada evaluasi batas kewenangan dengan bidang 04 kelistrikan (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi Batas Cakupan Buku 37.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengubah setelan relay beban lebih sendiri tanpa perhitungan koordinasi bidang 04.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan batas kewenangan dengan bidang 04 kelistrikan dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>F. Struktur biaya awal dan manfaat bagi pabrik menengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil struktur biaya awal dan manfaat bagi pabrik menengah berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan struktur biaya awal dan manfaat bagi pabrik menengah sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Satu alat uji ESA/MCSA portabel dapat memindai puluhan motor dari satu ruang panel MCC terpusat.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada struktur biaya awal dan manfaat bagi pabrik menengah.</li>
    <li>Pencegahan kekeliruan: membeli instrumen canggih tanpa memetakan daftar motor kritis yang akan dipantau.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah struktur biaya awal dan manfaat bagi pabrik menengah dibakukan agar rekaman spektrum dan laporan kedudukan mcsa dan uji tahanan isolasi dalam pdm motor konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Satu alat uji ESA/MCSA portabel dapat memindai puluhan motor dari satu ruang panel MCC terpusat.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan struktur biaya awal dan manfaat bagi pabrik menengah.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan IEEE 43-2013.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Waktu inspeksi per motor berkurang drastis dibanding membuka akses fisik mesin di area tinggi atau panas.</p>
  <p><em>Latihan:</em> Sebutkan dua penghematan operasional dari pemantauan terpusat di ruang panel MCC.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 1.F berada pada operasional struktur biaya awal dan manfaat bagi pabrik menengah (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar evaluasi ekonomi program pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membeli instrumen canggih tanpa memetakan daftar motor kritis yang akan dipantau.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah struktur biaya awal dan manfaat bagi pabrik menengah untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 1 (Kedudukan MCSA dan Uji Tahanan Isolasi dalam PdM Motor) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 2: Dasar Kelajuan Sinkron, Slip, dan Spektrum Arus</h2></summary>

<p><em>Konteks bab:</em> Bab ini membekali pembaca rumus kecepatan sinkron, slip rotor, dan resolusi frekuensi FFT yang wajib dikuasai sebelum membaca puncak sideband.</p>

  <details>
  <summary><h3>A. Kecepatan sinkron dan jumlah kutub motor AC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan kecepatan sinkron dan jumlah kutub motor ac (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan kecepatan sinkron dan jumlah kutub motor ac sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: <em>n</em><sub>s</sub> = (120 &middot; <em>f</em><sub>1</sub>) / <em>P</em> [RPM].</li>
    <li>Contoh perhitungan dan verifikasi hasil pada kecepatan sinkron dan jumlah kutub motor ac.</li>
    <li>Pencegahan kekeliruan: memasukkan kecepatan pelat nama (mis. 1.475 RPM) sebagai kecepatan sinkron.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis kecepatan sinkron dan jumlah kutub motor ac mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji dasar kelajuan sinkron, slip, dan spektrum arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): <em>n</em><sub>s</sub> = (120 &middot; <em>f</em><sub>1</sub>) / <em>P</em> [RPM].</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan kecepatan sinkron dan jumlah kutub motor ac.</li>
    <li>Periksa anomali berulang sesuai ketentuan teori mesin sinkron.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor 4 kutub pada jaringan <em>f</em><sub>1</sub> = 50 Hz memiliki kecepatan sinkron <em>n</em><sub>s</sub> = (120 &times; 50) / 4 = 1.500 RPM.</p>
  <p><em>Latihan:</em> Hitung kecepatan sinkron untuk motor 2 kutub, 6 kutub, dan 8 kutub pada frekuensi jala-jala 50 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 2.A membatasi diri pada praktik kecepatan sinkron dan jumlah kutub motor ac (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak perhitungan slip pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memasukkan kecepatan pelat nama (mis. 1.475 RPM) sebagai kecepatan sinkron.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan kecepatan sinkron dan jumlah kutub motor ac (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan slip (s) dan frekuensi slip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep perhitungan slip (s) dan frekuensi slip secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan perhitungan slip (s) dan frekuensi slip sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: <em>s</em> = (<em>n</em><sub>s</sub> &minus; <em>n</em><sub>r</sub>) / <em>n</em><sub>s</sub>; frekuensi slip <em>f</em><sub>s</sub> = <em>s</em> &middot; <em>f</em><sub>1</sub>.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada perhitungan slip (s) dan frekuensi slip.</li>
    <li>Pencegahan kekeliruan: menggunakan slip pelat nama beban penuh saat motor sedang berjalan pada beban 50%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran perhitungan slip (s) dan frekuensi slip menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam dasar kelajuan sinkron, slip, dan spektrum arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): <em>s</em> = (<em>n</em><sub>s</sub> &minus; <em>n</em><sub>r</sub>) / <em>n</em><sub>s</sub>; frekuensi slip <em>f</em><sub>s</sub> = <em>s</em> &middot; <em>f</em><sub>1</sub>.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan perhitungan slip (s) dan frekuensi slip.</li>
    <li>Hitung parameter spektrum sesuai ketentuan teori mesin sinkron.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika motor 4 kutub (1.500 RPM) berputar pada 1.470 RPM pada beban uji, maka <em>s</em> = (1.500 &minus; 1.470) / 1.500 = 0,02 (2,0%) dan <em>f</em><sub>s</sub> = 0,02 &times; 50 = 1,0 Hz.</p>
  <p><em>Latihan:</em> Hitung nilai slip dan <em>f</em><sub>s</sub> bila motor 2 kutub 50 Hz berputar pada 2.940 RPM.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2.B khusus mencakup terapan perhitungan slip (s) dan frekuensi slip untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan letak tepat sideband batang rotor patah pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan slip pelat nama beban penuh saat motor sedang berjalan pada beban 50%.</p>

  <p><strong>Catatan:</strong> Simpan catatan perhitungan slip (s) dan frekuensi slip beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>C. Skala logaritmik dB terhadap fundamental arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis skala logaritmik db terhadap fundamental arus sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan skala logaritmik db terhadap fundamental arus sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: <em>L</em><sub>dB</sub> = 20 log<sub>10</sub>(<em>I</em><sub>sb</sub> / <em>I</em><sub>1</sub>) [dB].</li>
    <li>Contoh perhitungan dan verifikasi hasil pada skala logaritmik db terhadap fundamental arus.</li>
    <li>Pencegahan kekeliruan: membaca spektrum skala linier sehingga puncak sideband kecil tertelan oleh puncak 50 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi skala logaritmik db terhadap fundamental arus membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada dasar kelajuan sinkron, slip, dan spektrum arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): <em>L</em><sub>dB</sub> = 20 log<sub>10</sub>(<em>I</em><sub>sb</sub> / <em>I</em><sub>1</sub>) [dB].</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan skala logaritmik db terhadap fundamental arus.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan teori mesin sinkron.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sideband arus sebesar 0,10 A pada motor berarus fundamental 100 A memiliki level 20 log<sub>10</sub>(0,001) = &minus;60 dB.</p>
  <p><em>Latihan:</em> Hitung level dB jika amplitudo sideband terukur 0,50 A pada arus fundamental 50 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2.C dibatasi pada evaluasi skala logaritmik db terhadap fundamental arus (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan amplitudo terukur dengan ambang &minus;50 dB ISO 20958:2013.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membaca spektrum skala linier sehingga puncak sideband kecil tertelan oleh puncak 50 Hz.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan skala logaritmik db terhadap fundamental arus dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Kebutuhan resolusi frekuensi FFT (&Delta;f) dan durasi rekam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil kebutuhan resolusi frekuensi fft (&delta;f) dan durasi rekam berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan kebutuhan resolusi frekuensi fft (&delta;f) dan durasi rekam sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: <em>&Delta;f</em> = 1 / <em>T</em><sub>rekam</sub> [Hz]; untuk memisahkan sideband 0,3–1 Hz dibutuhkan <em>&Delta;f</em> &le; 0,05–0,10 Hz.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada kebutuhan resolusi frekuensi fft (&delta;f) dan durasi rekam.</li>
    <li>Pencegahan kekeliruan: merekam arus hanya 2 detik sehingga sideband 0,5 Hz melebur bersama puncak 50 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah kebutuhan resolusi frekuensi fft (&delta;f) dan durasi rekam dibakukan agar rekaman spektrum dan laporan dasar kelajuan sinkron, slip, dan spektrum arus konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): <em>&Delta;f</em> = 1 / <em>T</em><sub>rekam</sub> [Hz]; untuk memisahkan sideband 0,3–1 Hz dibutuhkan <em>&Delta;f</em> &le; 0,05–0,10 Hz.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan kebutuhan resolusi frekuensi fft (&delta;f) dan durasi rekam.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan teori mesin sinkron.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Untuk mencapai resolusi 0,05 Hz, waktu perekaman sinyal arus minimal adalah <em>T</em><sub>rekam</sub> = 1 / 0,05 = 20 detik.</p>
  <p><em>Latihan:</em> Tentukan durasi perekaman minimum bila dikehendaki resolusi spektrum 0,02 Hz (20 mHz).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 2.D berada pada operasional kebutuhan resolusi frekuensi fft (&delta;f) dan durasi rekam (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan pengaturan instrumen uji pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari merekam arus hanya 2 detik sehingga sideband 0,5 Hz melebur bersama puncak 50 Hz.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah kebutuhan resolusi frekuensi fft (&delta;f) dan durasi rekam untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh fungsi jendela (windowing) dan kebocoran spektral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik pengaruh fungsi jendela (windowing) dan kebocoran spektral menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pengaruh fungsi jendela (windowing) dan kebocoran spektral sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Gunakan jendela Hanning/Flattop untuk menekan kebocoran spektral dari puncak fundamental besar.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pengaruh fungsi jendela (windowing) dan kebocoran spektral.</li>
    <li>Pencegahan kekeliruan: menggunakan jendela rectangular sempit untuk memisahkan dua frekuensi berdekatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol pengaruh fungsi jendela (windowing) dan kebocoran spektral menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam dasar kelajuan sinkron, slip, dan spektrum arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Gunakan jendela Hanning/Flattop untuk menekan kebocoran spektral dari puncak fundamental besar.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan pengaruh fungsi jendela (windowing) dan kebocoran spektral.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan teori mesin sinkron.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Tanpa windowing tepat, kaki puncak 50 Hz dapat menutupi sideband rendah di sekitarnya dan memicu alarm palsu.</p>
  <p><em>Latihan:</em> Jelaskan mengapa puncak fundamental arus 50 Hz yang sangat dominan menuntut dinamika rentang dinamis tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 2.E membahas pengaruh fungsi jendela (windowing) dan kebocoran spektral sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keakuratan pengukuran Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan jendela rectangular sempit untuk memisahkan dua frekuensi berdekatan.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren pengaruh fungsi jendela (windowing) dan kebocoran spektral (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 2 (Dasar Kelajuan Sinkron, Slip, dan Spektrum Arus) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 3: Instrumentasi Pengukuran Arus dan Protokol Keselamatan MCC</h2></summary>

<p><em>Konteks bab:</em> Bab ini menjelaskan pemilihan tang arus (CT), syarat beban operasi, dan keselamatan kerja saat menyambungkan sensor di dalam panel listrik.</p>

  <details>
  <summary><h3>A. Pemilihan transformator arus (CT) presisi dan rentang dinamis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis pemilihan transformator arus (ct) presisi dan rentang dinamis sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pemilihan transformator arus (ct) presisi dan rentang dinamis sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Pastikan rasio lilitan, linearitas fase, dan tingkat derau CT memadai hingga pita &ge;2 kHz.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pemilihan transformator arus (ct) presisi dan rentang dinamis.</li>
    <li>Pencegahan kekeliruan: memakai tang ampere clamp meter sederhana untuk merekam gelombang FFT.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pemilihan transformator arus (ct) presisi dan rentang dinamis membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada instrumentasi pengukuran arus dan protokol keselamatan mcc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Pastikan rasio lilitan, linearitas fase, dan tingkat derau CT memadai hingga pita &ge;2 kHz.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan pemilihan transformator arus (ct) presisi dan rentang dinamis.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan keselamatan kerja MCC.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penjepit CT dengan kesalahan fase besar dapat mengacaukan perhitungan analisis daya dan vektor Park pada ESA.</p>
  <p><em>Latihan:</em> Sebutkan dua sifat CT yang penting saat mengukur harmonik tinggi untuk deteksi eksentrisitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3.A dibatasi pada evaluasi pemilihan transformator arus (ct) presisi dan rentang dinamis (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan mutu data masukan bagi Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memakai tang ampere clamp meter sederhana untuk merekam gelombang FFT.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan pemilihan transformator arus (ct) presisi dan rentang dinamis dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Syarat beban minimum agar pengujian MCSA valid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil syarat beban minimum agar pengujian mcsa valid berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan syarat beban minimum agar pengujian mcsa valid sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Usahakan beban operasi &ge;60%–75% nominal agar arus rotor dan slip cukup besar.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada syarat beban minimum agar pengujian mcsa valid.</li>
    <li>Pencegahan kekeliruan: menerbitkan status 'rotor sehat' dari pengujian motor tanpa beban.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah syarat beban minimum agar pengujian mcsa valid dibakukan agar rekaman spektrum dan laporan instrumentasi pengukuran arus dan protokol keselamatan mcc konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Usahakan beban operasi &ge;60%–75% nominal agar arus rotor dan slip cukup besar.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan syarat beban minimum agar pengujian mcsa valid.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan keselamatan kerja MCC.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada beban sangat rendah (&lt;25%), slip terlalu kecil sehingga sideband batang rotor patah menempel rapat di 50 Hz dan sulit dipisahkan.</p>
  <p><em>Latihan:</em> Mengapa menguji motor pompa pada kondisi katup tekan tertutup penuh tidak disarankan untuk MCSA?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 3.B berada pada operasional syarat beban minimum agar pengujian mcsa valid (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari negatif palsu pada inspeksi Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menerbitkan status 'rotor sehat' dari pengujian motor tanpa beban.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah syarat beban minimum agar pengujian mcsa valid untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Pengambilan sinyal tiga fasa (arus + tegangan) untuk ESA penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik pengambilan sinyal tiga fasa (arus + tegangan) untuk esa penuh menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pengambilan sinyal tiga fasa (arus + tegangan) untuk esa penuh sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Ukur 3 arus fasa + 3 tegangan fasa secara serentak untuk memisahkan gangguan jaringan dari cacat motor.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pengambilan sinyal tiga fasa (arus + tegangan) untuk esa penuh.</li>
    <li>Pencegahan kekeliruan: menuduh motor rusak padahal distorsi berasal dari suplai harmonik pabrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol pengambilan sinyal tiga fasa (arus + tegangan) untuk esa penuh menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam instrumentasi pengukuran arus dan protokol keselamatan mcc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Ukur 3 arus fasa + 3 tegangan fasa secara serentak untuk memisahkan gangguan jaringan dari cacat motor.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan pengambilan sinyal tiga fasa (arus + tegangan) untuk esa penuh.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan keselamatan kerja MCC.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dengan ESA, harmonik tegangan masuk jala-jala dapat dibedakan dari harmonik yang dibangkitkan oleh motor sendiri.</p>
  <p><em>Latihan:</em> Apa keunggulan menambah pengukuran tegangan dibandingkan analisis arus satu fasa saja?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 3.C membahas pengambilan sinyal tiga fasa (arus + tegangan) untuk esa penuh sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari evaluasi ketidakseimbangan sumber pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menuduh motor rusak padahal distorsi berasal dari suplai harmonik pabrik.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren pengambilan sinyal tiga fasa (arus + tegangan) untuk esa penuh (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Protokol keselamatan listrik dan koordinasi APD di panel MCC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan protokol keselamatan listrik dan koordinasi apd di panel mcc (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan protokol keselamatan listrik dan koordinasi apd di panel mcc sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Pemasangan CT dilakukan personel listrik berwenang dengan PTW dan APD busur api sesuai kategori panel.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada protokol keselamatan listrik dan koordinasi apd di panel mcc.</li>
    <li>Pencegahan kekeliruan: menjepitkan tang arus ke konduktor telanjang tanpa pengawasan dan APD tahan busur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis protokol keselamatan listrik dan koordinasi apd di panel mcc mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji instrumentasi pengukuran arus dan protokol keselamatan mcc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Pemasangan CT dilakukan personel listrik berwenang dengan PTW dan APD busur api sesuai kategori panel.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan protokol keselamatan listrik dan koordinasi apd di panel mcc.</li>
    <li>Periksa anomali berulang sesuai ketentuan keselamatan kerja MCC.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Gunakan CT terpasang permanen (bila tersedia) atau terminal uji arus agar pintu panel tidak perlu dibuka berulang kali.</p>
  <p><em>Latihan:</em> Sebutkan tiga langkah keamanan wajib sebelum menjepitkan sensor arus di dalam kubikel MCC.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 3.D membatasi diri pada praktik protokol keselamatan listrik dan koordinasi apd di panel mcc (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikuti disiplin keselamatan kerja pabrik (bidang 04 KELISTRIKAN).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menjepitkan tang arus ke konduktor telanjang tanpa pengawasan dan APD tahan busur.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan protokol keselamatan listrik dan koordinasi apd di panel mcc (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi kondisi stabil dan kecepatan putar aktual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep verifikasi kondisi stabil dan kecepatan putar aktual secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan verifikasi kondisi stabil dan kecepatan putar aktual sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Catat beban arus (A), tegangan (V), dan putaran poros aktual (RPM) selama perekaman berlangsung.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada verifikasi kondisi stabil dan kecepatan putar aktual.</li>
    <li>Pencegahan kekeliruan: menganggap semua garis di dekat 50 Hz berasal dari rotor tanpa mencatat putaran poros.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran verifikasi kondisi stabil dan kecepatan putar aktual menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam instrumentasi pengukuran arus dan protokol keselamatan mcc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Catat beban arus (A), tegangan (V), dan putaran poros aktual (RPM) selama perekaman berlangsung.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan verifikasi kondisi stabil dan kecepatan putar aktual.</li>
    <li>Hitung parameter spektrum sesuai ketentuan keselamatan kerja MCC.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika beban berubah naik-turun cepat (seperti mesin press), gunakan rekaman rata-rata atau pilih jendela waktu beban paling stabil.</p>
  <p><em>Latihan:</em> Bagaimana strategi akuisisi data bila motor menggerakkan beban berfluktuasi cepat?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3.E khusus mencakup terapan verifikasi kondisi stabil dan kecepatan putar aktual untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat verifikasi pergeseran slip pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap semua garis di dekat 50 Hz berasal dari rotor tanpa mencatat putaran poros.</p>

  <p><strong>Catatan:</strong> Simpan catatan verifikasi kondisi stabil dan kecepatan putar aktual beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 3 (Instrumentasi Pengukuran Arus dan Protokol Keselamatan MCC) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 4: Deteksi Batang Rotor Patah (Broken Rotor Bar)</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah secara mendalam mekanisme pembentukan sideband akibat batang rotor patah atau retak cincin ujung sesuai ISO 20958:2013.</p>

  <details>
  <summary><h3>A. Fisika ketidaksimetrian arus rotor dan pembentukan sideband</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik fisika ketidaksimetrian arus rotor dan pembentukan sideband menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan fisika ketidaksimetrian arus rotor dan pembentukan sideband sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Frekuensi sideband batang rotor: <em>f</em><sub>brb</sub> = <em>f</em><sub>1</sub>(1 &plusmn; 2<em>s</em>).</li>
    <li>Contoh perhitungan dan verifikasi hasil pada fisika ketidaksimetrian arus rotor dan pembentukan sideband.</li>
    <li>Pencegahan kekeliruan: mengira sideband hanya muncul di sisi bawah saja dan mengabaikan puncak atas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol fisika ketidaksimetrian arus rotor dan pembentukan sideband menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam deteksi batang rotor patah (broken rotor bar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Frekuensi sideband batang rotor: <em>f</em><sub>brb</sub> = <em>f</em><sub>1</sub>(1 &plusmn; 2<em>s</em>).</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan fisika ketidaksimetrian arus rotor dan pembentukan sideband.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan analisis sideband rotor.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Untuk <em>f</em><sub>1</sub> = 50 Hz dan slip <em>s</em> = 0,02, sideband muncul di <em>f</em><sub>bawah</sub> = 48,0 Hz dan <em>f</em><sub>atas</sub> = 52,0 Hz.</p>
  <p><em>Latihan:</em> Hitung frekuensi sideband bawah dan atas bila <em>f</em><sub>1</sub> = 50 Hz dan <em>s</em> = 0,015.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 4.A membahas fisika ketidaksimetrian arus rotor dan pembentukan sideband sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Inti standar diagnostik ISO 20958:2013.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengira sideband hanya muncul di sisi bawah saja dan mengabaikan puncak atas.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren fisika ketidaksimetrian arus rotor dan pembentukan sideband (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Ambang evaluasi keparahan amplitudo sideband (ISO 20958:2013)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan ambang evaluasi keparahan amplitudo sideband (iso 20958:2013) (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan ambang evaluasi keparahan amplitudo sideband (iso 20958:2013) sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Acuan umum: &lt;&minus;54 dB sehat; &minus;50 s.d. &minus;45 dB indikasi awal; &gt;&minus;40 dB indikasi berat/kritis.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada ambang evaluasi keparahan amplitudo sideband (iso 20958:2013).</li>
    <li>Pencegahan kekeliruan: menunggu selisih menjadi 0 dB sebelum bertindak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis ambang evaluasi keparahan amplitudo sideband (iso 20958:2013) mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji deteksi batang rotor patah (broken rotor bar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Acuan umum: &lt;&minus;54 dB sehat; &minus;50 s.d. &minus;45 dB indikasi awal; &gt;&minus;40 dB indikasi berat/kritis.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan ambang evaluasi keparahan amplitudo sideband (iso 20958:2013).</li>
    <li>Periksa anomali berulang sesuai ketentuan analisis sideband rotor.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika selisih puncak fundamental ke sideband menyempit dari 58 dB menjadi 44 dB, kerusakan batang rotor makin meluas.</p>
  <p><em>Latihan:</em> Klasifikasikan tingkat keparahan motor bila sideband bawah berada pada &minus;47 dB terhadap fundamental.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 4.B membatasi diri pada praktik ambang evaluasi keparahan amplitudo sideband (iso 20958:2013) (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan jadwal penghentian dan inspeksi visual rotor.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menunggu selisih menjadi 0 dB sebelum bertindak.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan ambang evaluasi keparahan amplitudo sideband (iso 20958:2013) (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Uji dua beban berbeda untuk membedakan cacat rotor vs beban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep uji dua beban berbeda untuk membedakan cacat rotor vs beban secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan uji dua beban berbeda untuk membedakan cacat rotor vs beban sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Sideband batang rotor berpindah mengikuti perubahan slip; sideband beban mekanik tetap pada frekuensi poros.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada uji dua beban berbeda untuk membedakan cacat rotor vs beban.</li>
    <li>Pencegahan kekeliruan: langsung memvonis rotor patah hanya dari satu kali rekaman beban tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran uji dua beban berbeda untuk membedakan cacat rotor vs beban menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam deteksi batang rotor patah (broken rotor bar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Sideband batang rotor berpindah mengikuti perubahan slip; sideband beban mekanik tetap pada frekuensi poros.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan uji dua beban berbeda untuk membedakan cacat rotor vs beban.</li>
    <li>Hitung parameter spektrum sesuai ketentuan analisis sideband rotor.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat beban dinaikkan dari 50% ke 85%, slip membesar sehingga jarak sideband dari 50 Hz ikut melebar.</p>
  <p><em>Latihan:</em> Mengapa uji pada dua kondisi beban berbeda adalah cara paling andal menghindari positif palsu?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4.C khusus mencakup terapan uji dua beban berbeda untuk membedakan cacat rotor vs beban untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari salah diagnosis pada penggerak kompresor atau gearbox.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari langsung memvonis rotor patah hanya dari satu kali rekaman beban tunggal.</p>

  <p><strong>Catatan:</strong> Simpan catatan uji dua beban berbeda untuk membedakan cacat rotor vs beban beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>D. Fenomena suara dentuman lambat (thrum/beat) 2sf1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis fenomena suara dentuman lambat (thrum/beat) 2sf1 sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan fenomena suara dentuman lambat (thrum/beat) 2sf1 sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Arus rotor patah menghasilkan modulasi torsi pada 2<em>sf</em><sub>1</sub> (~0,5–3 Hz) yang terasa sebagai bunyi berdenyut.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada fenomena suara dentuman lambat (thrum/beat) 2sf1.</li>
    <li>Pencegahan kekeliruan: mengabaikan keluhan bunyi berdenyut halus pada motor besar berdaya tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi fenomena suara dentuman lambat (thrum/beat) 2sf1 membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada deteksi batang rotor patah (broken rotor bar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Arus rotor patah menghasilkan modulasi torsi pada 2<em>sf</em><sub>1</sub> (~0,5–3 Hz) yang terasa sebagai bunyi berdenyut.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan fenomena suara dentuman lambat (thrum/beat) 2sf1.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan analisis sideband rotor.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada slip 0,02 dan 50 Hz, denyut torsi terjadi 2 &times; 0,02 &times; 50 = 2 kali per detik.</p>
  <p><em>Latihan:</em> Hitung frekuensi denyut torsi jika motor 60 Hz beroperasi pada slip 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4.D dibatasi pada evaluasi fenomena suara dentuman lambat (thrum/beat) 2sf1 (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan spektrum arus dengan gejala fisik yang didengar operator.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan keluhan bunyi berdenyut halus pada motor besar berdaya tinggi.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan fenomena suara dentuman lambat (thrum/beat) 2sf1 dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan deteksi pada motor berduct pendingin atau 2-kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil keterbatasan deteksi pada motor berduct pendingin atau 2-kutub berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan keterbatasan deteksi pada motor berduct pendingin atau 2-kutub sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Retak di bawah cincin penahan (retaining ring) motor 2/4 kutub besar terkadang tetap dialiri arus semu.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada keterbatasan deteksi pada motor berduct pendingin atau 2-kutub.</li>
    <li>Pencegahan kekeliruan: menjamin 100% bebas retak awal pada semua konstruksi rotor besar hanya dari satu pengukuran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah keterbatasan deteksi pada motor berduct pendingin atau 2-kutub dibakukan agar rekaman spektrum dan laporan deteksi batang rotor patah (broken rotor bar) konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Retak di bawah cincin penahan (retaining ring) motor 2/4 kutub besar terkadang tetap dialiri arus semu.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan keterbatasan deteksi pada motor berduct pendingin atau 2-kutub.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan analisis sideband rotor.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada beberapa konstruksi rotor khusus, arus tetap melompat melewati cincin sehingga sinyal MCSA menjadi lebih lemah.</p>
  <p><em>Latihan:</em> Sebutkan alasan mengapa konstruksi rotor berdesain khusus perlu didukung uji tambahan saat overhaul.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 4.E berada pada operasional keterbatasan deteksi pada motor berduct pendingin atau 2-kutub (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan batas interpretasi menurut ISO 20958:2013.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menjamin 100% bebas retak awal pada semua konstruksi rotor besar hanya dari satu pengukuran.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah keterbatasan deteksi pada motor berduct pendingin atau 2-kutub untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 4 (Deteksi Batang Rotor Patah (Broken Rotor Bar)) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 5: Deteksi Eksentrisitas Celah Udara (Air-Gap Eccentricity)</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengulas ciri spektrum arus untuk eksentrisitas statis, dinamis, dan campuran akibat ketidakpusatan rotor terhadap stator.</p>

  <details>
  <summary><h3>A. Perbedaan eksentrisitas statis dan dinamis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep perbedaan eksentrisitas statis dan dinamis secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan perbedaan eksentrisitas statis dan dinamis sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Statis: celah minimum tetap di satu titik stator; dinamis: titik celah minimum berputar bersama rotor.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada perbedaan eksentrisitas statis dan dinamis.</li>
    <li>Pencegahan kekeliruan: menganggap eksentrisitas hanya masalah mekanik tanpa konsekuensi elektromagnetik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran perbedaan eksentrisitas statis dan dinamis menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam deteksi eksentrisitas celah udara (air-gap eccentricity).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Statis: celah minimum tetap di satu titik stator; dinamis: titik celah minimum berputar bersama rotor.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan perbedaan eksentrisitas statis dan dinamis.</li>
    <li>Hitung parameter spektrum sesuai ketentuan frekuensi celah udara.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Rumah bantalan yang aus membuat rotor turun (statis), sementara poros bengkok menciptakan celah berputar (dinamis).</p>
  <p><em>Latihan:</em> Jelaskan bagaimana perubahan gaya tarik magnetik tak seimbang (UMP) mempercepat keausan bantalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5.A khusus mencakup terapan perbedaan eksentrisitas statis dan dinamis untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan analisis getaran 2x frekuensi listrik di Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap eksentrisitas hanya masalah mekanik tanpa konsekuensi elektromagnetik.</p>

  <p><strong>Catatan:</strong> Simpan catatan perbedaan eksentrisitas statis dan dinamis beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi lewat alur rotor (Rotor Slot Passing Frequency / RSPF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis frekuensi lewat alur rotor (rotor slot passing frequency / rspf) sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan frekuensi lewat alur rotor (rotor slot passing frequency / rspf) sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: <em>f</em><sub>rspf</sub> = <em>f</em><sub>1</sub> &middot; [ (<em>R</em> / <em>p</em>) (1 &minus; <em>s</em>) &plusmn; <em>n</em><sub>w</sub> ].</li>
    <li>Contoh perhitungan dan verifikasi hasil pada frekuensi lewat alur rotor (rotor slot passing frequency / rspf).</li>
    <li>Pencegahan kekeliruan: menebak puncak frekuensi tinggi tanpa mengetahui jumlah batang rotor atau jumlah kutub.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi frekuensi lewat alur rotor (rotor slot passing frequency / rspf) membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada deteksi eksentrisitas celah udara (air-gap eccentricity).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): <em>f</em><sub>rspf</sub> = <em>f</em><sub>1</sub> &middot; [ (<em>R</em> / <em>p</em>) (1 &minus; <em>s</em>) &plusmn; <em>n</em><sub>w</sub> ].</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan frekuensi lewat alur rotor (rotor slot passing frequency / rspf).</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan frekuensi celah udara.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Analisis resolusi tinggi di sekitar <em>f</em><sub>rspf</sub> menampilkan pita samping &plusmn;<em>f</em><sub>r</sub> yang membesar saat eksentrisitas meningkat.</p>
  <p><em>Latihan:</em> Mengapa data jumlah batang rotor (<em>R</em>) dari pabrikan sangat membantu ketepatan diagnosis eksentrisitas?</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5.B dibatasi pada evaluasi frekuensi lewat alur rotor (rotor slot passing frequency / rspf) (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikuti pedoman spektral ISO 20958:2013.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menebak puncak frekuensi tinggi tanpa mengetahui jumlah batang rotor atau jumlah kutub.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan frekuensi lewat alur rotor (rotor slot passing frequency / rspf) dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Tanda awal penurunan kinerja dan harmonik ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil tanda awal penurunan kinerja dan harmonik ruang berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan tanda awal penurunan kinerja dan harmonik ruang sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Kenaikan amplitudo harmonik pita tinggi disertai getaran 100 Hz (2<em>f</em><sub>1</sub>) pada rangka motor.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada tanda awal penurunan kinerja dan harmonik ruang.</li>
    <li>Pencegahan kekeliruan: membiarkan getaran 100 Hz tinggi berlarut-larut tanpa menguji celah udara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah tanda awal penurunan kinerja dan harmonik ruang dibakukan agar rekaman spektrum dan laporan deteksi eksentrisitas celah udara (air-gap eccentricity) konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Kenaikan amplitudo harmonik pita tinggi disertai getaran 100 Hz (2<em>f</em><sub>1</sub>) pada rangka motor.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan tanda awal penurunan kinerja dan harmonik ruang.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan frekuensi celah udara.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemeriksaan gabungan MCSA dan vibrasi (Buku 33) memisahkan kelonggaran dudukan dari eksentrisitas celah udara.</p>
  <p><em>Latihan:</em> Sebutkan dua gejala fisik lain yang sering menyertai eksentrisitas berat pada motor besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 5.C berada pada operasional tanda awal penurunan kinerja dan harmonik ruang (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah gesekan rotor terhadap inti stator (rotor-stator rub).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membiarkan getaran 100 Hz tinggi berlarut-larut tanpa menguji celah udara.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah tanda awal penurunan kinerja dan harmonik ruang untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh kualitas pemasangan bantalan dan kelurusan poros</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik pengaruh kualitas pemasangan bantalan dan kelurusan poros menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pengaruh kualitas pemasangan bantalan dan kelurusan poros sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Pemasangan rumah bantalan miring atau baut fondasi tidak rata memicu eksentrisitas statis.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pengaruh kualitas pemasangan bantalan dan kelurusan poros.</li>
    <li>Pencegahan kekeliruan: mengganti rotor utuh padahal masalah hanya berasal dari end-bell longgar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol pengaruh kualitas pemasangan bantalan dan kelurusan poros menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam deteksi eksentrisitas celah udara (air-gap eccentricity).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Pemasangan rumah bantalan miring atau baut fondasi tidak rata memicu eksentrisitas statis.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan pengaruh kualitas pemasangan bantalan dan kelurusan poros.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan frekuensi celah udara.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Setelah perbaikan misalignment dan pengencangan fondasi, amplitudo puncak eksentrisitas turun nyata pada pemindaian ulang.</p>
  <p><em>Latihan:</em> Sebutkan dua langkah mekanik yang wajib dicek saat terjadi peningkatan eksentrisitas mendadak.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 5.D membahas pengaruh kualitas pemasangan bantalan dan kelurusan poros sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perawatan mekanik keandalan dengan diagnostik listrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti rotor utuh padahal masalah hanya berasal dari end-bell longgar.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren pengaruh kualitas pemasangan bantalan dan kelurusan poros (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Prioritas pemantauan tren pada motor tegangan menengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan prioritas pemantauan tren pada motor tegangan menengah (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan prioritas pemantauan tren pada motor tegangan menengah sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Simpan spektrum RSPF baseline segera setelah overhaul agar perubahan kecil 6 dB cepat terdeteksi.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada prioritas pemantauan tren pada motor tegangan menengah.</li>
    <li>Pencegahan kekeliruan: memakai batas dB motor kecil untuk menilai motor kompresor tegangan menengah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis prioritas pemantauan tren pada motor tegangan menengah mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji deteksi eksentrisitas celah udara (air-gap eccentricity).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Simpan spektrum RSPF baseline segera setelah overhaul agar perubahan kecil 6 dB cepat terdeteksi.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan prioritas pemantauan tren pada motor tegangan menengah.</li>
    <li>Periksa anomali berulang sesuai ketentuan frekuensi celah udara.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Perbandingan tren terhadap baseline jauh lebih akurat dibanding mengandalkan satu ambang mutlak universal.</p>
  <p><em>Latihan:</em> Mengapa ambang mutlak eksentrisitas bervariasi antar pabrikan motor?</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 5.E membatasi diri pada praktik prioritas pemantauan tren pada motor tegangan menengah (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi evaluasi tren ISO 20958:2013.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memakai batas dB motor kecil untuk menilai motor kompresor tegangan menengah.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan prioritas pemantauan tren pada motor tegangan menengah (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 5 (Deteksi Eksentrisitas Celah Udara (Air-Gap Eccentricity)) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 6: Anomali Belitan Stator, Hubung Singkat Antar Lilitan, dan Fasa</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyajikan pengenalan gangguan belitan stator lewat analisis arus tiga fasa dan vektor Park tanpa masuk ke perancangan lilitan detail (bidang 04 KELISTRIKAN).</p>

  <details>
  <summary><h3>A. Pengenalan tanda hubung singkat antar lilitan (shorted turns)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil pengenalan tanda hubung singkat antar lilitan (shorted turns) berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pengenalan tanda hubung singkat antar lilitan (shorted turns) sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Kenaikan harmonik tertentu dan ketidaksimetrian arus antar tiga fasa pada tegangan seimbang.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pengenalan tanda hubung singkat antar lilitan (shorted turns).</li>
    <li>Pencegahan kekeliruan: menganggap ketidakseimbangan arus kecil sebagai hal wajar tanpa memeriksa tegangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah pengenalan tanda hubung singkat antar lilitan (shorted turns) dibakukan agar rekaman spektrum dan laporan anomali belitan stator, hubung singkat antar lilitan, dan fasa konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Kenaikan harmonik tertentu dan ketidaksimetrian arus antar tiga fasa pada tegangan seimbang.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan pengenalan tanda hubung singkat antar lilitan (shorted turns).</li>
    <li>Terapkan rumus koreksi sesuai ketentuan vektor Park tiga fasa.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Hubung singkat beberapa lilitan dapat berkembang cepat menjadi kebakaran isolasi bila tidak ditangani dini.</p>
  <p><em>Latihan:</em> Sebutkan perbedaan utama gejala shorted turns dibanding batang rotor patah.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 6.A berada pada operasional pengenalan tanda hubung singkat antar lilitan (shorted turns) (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Eskalasi segera ke insinyur listrik (bidang 04).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap ketidakseimbangan arus kecil sebagai hal wajar tanpa memeriksa tegangan.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah pengenalan tanda hubung singkat antar lilitan (shorted turns) untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Metode vektor Park arus tiga fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik metode vektor park arus tiga fasa menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan metode vektor park arus tiga fasa sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Plot arus sumbu <em>i</em><sub>d</sub> vs <em>i</em><sub>q</sub>: motor sehat membentuk lingkaran mulus; cacat belitan memipihkan jadi elips.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada metode vektor park arus tiga fasa.</li>
    <li>Pencegahan kekeliruan: menggunakan plot vektor Park tanpa memastikan sensor CT memiliki rasio seragam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol metode vektor park arus tiga fasa menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam anomali belitan stator, hubung singkat antar lilitan, dan fasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Plot arus sumbu <em>i</em><sub>d</sub> vs <em>i</em><sub>q</sub>: motor sehat membentuk lingkaran mulus; cacat belitan memipihkan jadi elips.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan metode vektor park arus tiga fasa.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan vektor Park tiga fasa.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ketidakseimbangan fasa mengubah lintasan lingkaran menjadi lonjong sehingga mudah terlihat secara visual oleh operator.</p>
  <p><em>Latihan:</em> Bagaimana bentuk lintasan vektor Park saat ketiga arus fasa motor seimbang sempurna?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 6.B membahas metode vektor park arus tiga fasa sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Dirujuk pada catatan ISO 20958:2013 mengenai analisis tiga fasa serentak.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan plot vektor Park tanpa memastikan sensor CT memiliki rasio seragam.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren metode vektor park arus tiga fasa (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Analisis arus urutan negatif (negative sequence current)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan analisis arus urutan negatif (negative sequence current) (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan analisis arus urutan negatif (negative sequence current) sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Kenaikan arus urutan negatif menandakan ketidaksimetrian listrik pada stator atau sumber suplai.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada analisis arus urutan negatif (negative sequence current).</li>
    <li>Pencegahan kekeliruan: mengganti motor padahal masalah sebenarnya terletak pada sambungan kabel panel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis analisis arus urutan negatif (negative sequence current) mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji anomali belitan stator, hubung singkat antar lilitan, dan fasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Kenaikan arus urutan negatif menandakan ketidaksimetrian listrik pada stator atau sumber suplai.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan analisis arus urutan negatif (negative sequence current).</li>
    <li>Periksa anomali berulang sesuai ketentuan vektor Park tiga fasa.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Membandingkan urutan negatif tegangan dan arus membedakan masalah jaringan dari masalah belitan motor.</p>
  <p><em>Latihan:</em> Mengapa arus urutan negatif kecil tetap memicu pemanasan rotor berlebih?</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 6.C membatasi diri pada praktik analisis arus urutan negatif (negative sequence current) (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar pemeriksaan kualitas daya Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti motor padahal masalah sebenarnya terletak pada sambungan kabel panel.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan analisis arus urutan negatif (negative sequence current) (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Uji konfirmasi offline dengan resistansi belitan dan induktansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep uji konfirmasi offline dengan resistansi belitan dan induktansi secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan uji konfirmasi offline dengan resistansi belitan dan induktansi sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Bandingkan nilai R dan L antar fasa U-V-W; ketidakseimbangan &gt;1%–2% perlu investigasi.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada uji konfirmasi offline dengan resistansi belitan dan induktansi.</li>
    <li>Pencegahan kekeliruan: menggunakan multimeter standar biasa untuk membedakan selisih resistansi belitan 0,02 &Omega;.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran uji konfirmasi offline dengan resistansi belitan dan induktansi menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam anomali belitan stator, hubung singkat antar lilitan, dan fasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Bandingkan nilai R dan L antar fasa U-V-W; ketidakseimbangan &gt;1%–2% perlu investigasi.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan uji konfirmasi offline dengan resistansi belitan dan induktansi.</li>
    <li>Hitung parameter spektrum sesuai ketentuan vektor Park tiga fasa.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Uji MCSA yang mencurigakan selalu dikonfirmasi saat mesin berhenti dengan alat ukur presisi rendah-ohm.</p>
  <p><em>Latihan:</em> Tentukan nilai simpangan maksimum resistansi fasa bila rata-rata ketiga fasa adalah 2,00 &Omega; (batas 1,5%).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6.D khusus mencakup terapan uji konfirmasi offline dengan resistansi belitan dan induktansi untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengujian online dengan uji offline Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan multimeter standar biasa untuk membedakan selisih resistansi belitan 0,02 &Omega;.</p>

  <p><strong>Catatan:</strong> Simpan catatan uji konfirmasi offline dengan resistansi belitan dan induktansi beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>E. Eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Lampirkan data spektrum, arus fasa, rasio tegangan, dan hasil uji IR/PI sebelum keputusan rewind.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik.</li>
    <li>Pencegahan kekeliruan: meneruskan keluhan panas motor ke bengkel tanpa menyertakan catatan arus tiga fasa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada anomali belitan stator, hubung singkat antar lilitan, dan fasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Lampirkan data spektrum, arus fasa, rasio tegangan, dan hasil uji IR/PI sebelum keputusan rewind.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan vektor Park tiga fasa.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dokumentasi lengkap mempercepat bengkel gulung ulang memverifikasi lokasi kerusakan inti stator.</p>
  <p><em>Latihan:</em> Sebutkan empat data wajib pada tiket eskalasi dugaan cacat belitan stator.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6.E dibatasi pada evaluasi eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga sinergi PdM dengan bidang 04 KELISTRIKAN.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari meneruskan keluhan panas motor ke bengkel tanpa menyertakan catatan arus tiga fasa.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan eskalasi kerusakan isolasi stator ke tim pemeliharaan listrik dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 6 (Anomali Belitan Stator, Hubung Singkat Antar Lilitan, dan Fasa) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 7: Beban Tidak Seimbang, Kualitas Daya, dan Kavitasi Pompa</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas bagaimana gangguan mekanik dari mesin yang digerakkan serta ketidakseimbangan tegangan suplai ikut terekam dalam spektrum arus motor.</p>

  <details>
  <summary><h3>A. Dampak ketidakseimbangan tegangan suplai terhadap arus motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan dampak ketidakseimbangan tegangan suplai terhadap arus motor (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan dampak ketidakseimbangan tegangan suplai terhadap arus motor sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Ketidakseimbangan tegangan 1% dapat memicu ketidakseimbangan arus 6–10 kali lipat.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada dampak ketidakseimbangan tegangan suplai terhadap arus motor.</li>
    <li>Pencegahan kekeliruan: melaporkan panas stator sebagai cacat internal motor tanpa mengukur tegangan tiga fasa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis dampak ketidakseimbangan tegangan suplai terhadap arus motor mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji beban tidak seimbang, kualitas daya, dan kavitasi pompa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Ketidakseimbangan tegangan 1% dapat memicu ketidakseimbangan arus 6–10 kali lipat.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan dampak ketidakseimbangan tegangan suplai terhadap arus motor.</li>
    <li>Periksa anomali berulang sesuai ketentuan kualitas daya motor.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika tegangan antar fasa menyimpang 2%, motor dapat mengalami panas berlebih meskipun beban poros masih di bawah nominal.</p>
  <p><em>Latihan:</em> Hitung perkiraan ketidakseimbangan arus jika ketidakseimbangan tegangan terukur 1,5% (pakai faktor 8&times;).</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 7.A membatasi diri pada praktik dampak ketidakseimbangan tegangan suplai terhadap arus motor (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Berkoordinasi dengan audit kualitas daya (bidang 04).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melaporkan panas stator sebagai cacat internal motor tanpa mengukur tegangan tiga fasa.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan dampak ketidakseimbangan tegangan suplai terhadap arus motor (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Identifikasi beban berdenyut dan gangguan transmisi (belt/gear)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep identifikasi beban berdenyut dan gangguan transmisi (belt/gear) secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan identifikasi beban berdenyut dan gangguan transmisi (belt/gear) sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Sabuk kendur atau roda gigi aus memunculkan sideband pada <em>f</em><sub>1</sub> &plusmn; <em>f</em><sub>sabuk/gear</sub>.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada identifikasi beban berdenyut dan gangguan transmisi (belt/gear).</li>
    <li>Pencegahan kekeliruan: membongkar motor sehat ketika sumber modulasi berasal dari sabuk penggerak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran identifikasi beban berdenyut dan gangguan transmisi (belt/gear) menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam beban tidak seimbang, kualitas daya, dan kavitasi pompa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Sabuk kendur atau roda gigi aus memunculkan sideband pada <em>f</em><sub>1</sub> &plusmn; <em>f</em><sub>sabuk/gear</sub>.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan identifikasi beban berdenyut dan gangguan transmisi (belt/gear).</li>
    <li>Hitung parameter spektrum sesuai ketentuan kualitas daya motor.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Frekuensi sideband akibat sabuk biasanya tidak bergerak bersama slip rotor saat beban diubah.</p>
  <p><em>Latihan:</em> Bagaimana cara membedakan sideband sabuk-V aus dari sideband batang rotor patah?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7.B khusus mencakup terapan identifikasi beban berdenyut dan gangguan transmisi (belt/gear) untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan MCSA dengan diagnosis mekanik Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membongkar motor sehat ketika sumber modulasi berasal dari sabuk penggerak.</p>

  <p><strong>Catatan:</strong> Simpan catatan identifikasi beban berdenyut dan gangguan transmisi (belt/gear) beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>C. Deteksi sekilas kavitasi pompa melalui fluktuasi arus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis deteksi sekilas kavitasi pompa melalui fluktuasi arus sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan deteksi sekilas kavitasi pompa melalui fluktuasi arus sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Kavitasi memicu pita derau acak lebar di dasar spektrum arus akibat lonjakan torsi mikro impeller.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada deteksi sekilas kavitasi pompa melalui fluktuasi arus.</li>
    <li>Pencegahan kekeliruan: menggunakan MCSA sebagai satu-satunya alat ukur untuk memantau kavitasi ringan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi deteksi sekilas kavitasi pompa melalui fluktuasi arus membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada beban tidak seimbang, kualitas daya, dan kavitasi pompa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Kavitasi memicu pita derau acak lebar di dasar spektrum arus akibat lonjakan torsi mikro impeller.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan deteksi sekilas kavitasi pompa melalui fluktuasi arus.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan kualitas daya motor.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ketika katup isap dibuka penuh dan tekanan isap pulih, derau pita lebar pada spektrum arus ikut turun drastis.</p>
  <p><em>Latihan:</em> Sebutkan satu keunggulan dan satu keterbatasan MCSA untuk mendeteksi kavitasi dibandingkan ultrasonik (Buku 36).</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7.C dibatasi pada evaluasi deteksi sekilas kavitasi pompa melalui fluktuasi arus (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan kavitasi pompa di Buku 36.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan MCSA sebagai satu-satunya alat ukur untuk memantau kavitasi ringan.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan deteksi sekilas kavitasi pompa melalui fluktuasi arus dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh harmonik jaringan (VFD dan beban non-linier)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil pengaruh harmonik jaringan (vfd dan beban non-linier) berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pengaruh harmonik jaringan (vfd dan beban non-linier) sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Harmonik ke-5 dan ke-7 pada jala-jala menimbulkan torsi pengganggu dan pemanasan tambahan motor.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pengaruh harmonik jaringan (vfd dan beban non-linier).</li>
    <li>Pencegahan kekeliruan: menyimpulkan terjadi hubung singkat internal hanya karena muncul puncak harmonik ke-5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah pengaruh harmonik jaringan (vfd dan beban non-linier) dibakukan agar rekaman spektrum dan laporan beban tidak seimbang, kualitas daya, dan kavitasi pompa konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Harmonik ke-5 dan ke-7 pada jala-jala menimbulkan torsi pengganggu dan pemanasan tambahan motor.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan pengaruh harmonik jaringan (vfd dan beban non-linier).</li>
    <li>Terapkan rumus koreksi sesuai ketentuan kualitas daya motor.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pengukuran tegangan dan arus serentak membantu membedakan sumber harmonik dari VFD atau beban pabrik lain.</p>
  <p><em>Latihan:</em> Mengapa motor yang dipasang di belakang VFD memiliki latar spektrum arus lebih ramai?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 7.D berada pada operasional pengaruh harmonik jaringan (vfd dan beban non-linier) (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah baca puncak harmonik switching VFD sebagai cacat motor.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpulkan terjadi hubung singkat internal hanya karena muncul puncak harmonik ke-5.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah pengaruh harmonik jaringan (vfd dan beban non-linier) untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi kondisi mekanik penggerak sebelum overhaul motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik verifikasi kondisi mekanik penggerak sebelum overhaul motor menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan verifikasi kondisi mekanik penggerak sebelum overhaul motor sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Lepaskan kopling bila perlu saat uji lanjutan untuk memastikan gejala murni berasal dari motor.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada verifikasi kondisi mekanik penggerak sebelum overhaul motor.</li>
    <li>Pencegahan kekeliruan: menurunkan motor dari fondasi setiap kali muncul anomali arus tanpa uji beban penggerak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol verifikasi kondisi mekanik penggerak sebelum overhaul motor menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam beban tidak seimbang, kualitas daya, dan kavitasi pompa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Lepaskan kopling bila perlu saat uji lanjutan untuk memastikan gejala murni berasal dari motor.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan verifikasi kondisi mekanik penggerak sebelum overhaul motor.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan kualitas daya motor.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemisahan uji motor tanpa beban membantu memvalidasi apakah ketidakseimbangan arus murni internal.</p>
  <p><em>Latihan:</em> Buat daftar singkat tiga pengecekan luar motor sebelum memutuskan menurunkan motor dari dudukannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 7.E membahas verifikasi kondisi mekanik penggerak sebelum overhaul motor sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Menghemat biaya bongkar-pasang motor yang tidak perlu.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menurunkan motor dari fondasi setiap kali muncul anomali arus tanpa uji beban penggerak.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren verifikasi kondisi mekanik penggerak sebelum overhaul motor (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 7 (Beban Tidak Seimbang, Kualitas Daya, dan Kavitasi Pompa) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 8: Uji Tahanan Isolasi (IR) dan Polarization Index (PI) — IEEE 43-2013</h2></summary>

<p><em>Konteks bab:</em> Bab ini menjelaskan prosedur aman pengujian tahanan isolasi DC, koreksi suhu ke 40 &deg;C, dan interpretasi PI sesuai IEEE 43-2013.</p>

  <details>
  <summary><h3>A. Pemilihan tegangan uji DC sesuai tegangan nominal motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis pemilihan tegangan uji dc sesuai tegangan nominal motor sesuai pedoman IEEE 43-2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pemilihan tegangan uji dc sesuai tegangan nominal motor sesuai IEEE 43-2013.</li>
    <li>Persamaan atau tolok ukur inti: IEEE 43-2013 Tabel 1: motor &lt;1.000 V pakai 500 V DC; 1.000–2.500 V pakai 500–1.000 V DC; 2.501–5.000 V pakai 1.000–2.500 V DC.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pemilihan tegangan uji dc sesuai tegangan nominal motor.</li>
    <li>Pencegahan kekeliruan: menyetel alat uji megger ke tegangan tertinggi untuk semua kelas motor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pemilihan tegangan uji dc sesuai tegangan nominal motor membedakan nilai nominal, terukur, serta terkoreksi sesuai IEEE 43-2013 pada uji tahanan isolasi (ir) dan polarization index (pi) — ieee 43-2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (IEEE 43-2013): IEEE 43-2013 Tabel 1: motor &lt;1.000 V pakai 500 V DC; 1.000–2.500 V pakai 500–1.000 V DC; 2.501–5.000 V pakai 1.000–2.500 V DC.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan pemilihan tegangan uji dc sesuai tegangan nominal motor.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan prosedur uji isolasi DC.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Menguji motor 400 V dengan 5.000 V DC berisiko melubangi isolasi yang masih sehat.</p>
  <p><em>Latihan:</em> Tentukan tegangan uji DC yang tepat untuk motor induksi 380 V dan motor 3,3 kV menurut IEEE 43-2013.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8.A dibatasi pada evaluasi pemilihan tegangan uji dc sesuai tegangan nominal motor (IEEE 43-2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat keselamatan utama pengujian offline belitan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyetel alat uji megger ke tegangan tertinggi untuk semua kelas motor.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan pemilihan tegangan uji dc sesuai tegangan nominal motor dilakukan terhadap data baseline setara (IEEE 43-2013).</p>

  </details>

  <details>
  <summary><h3>B. Prosedur uji 1 menit (IR1) dan 10 menit (PI)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil prosedur uji 1 menit (ir1) dan 10 menit (pi) berdasarkan IEEE 43-2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan prosedur uji 1 menit (ir1) dan 10 menit (pi) sesuai IEEE 43-2013.</li>
    <li>Persamaan atau tolok ukur inti: PI = IR<sub>10</sub> / IR<sub>1</sub>; catat pembacaan tepat di menit ke-1 dan menit ke-10.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada prosedur uji 1 menit (ir1) dan 10 menit (pi).</li>
    <li>Pencegahan kekeliruan: menghentikan tes pada menit ke-3 lalu mengekstrapolasi sendiri nilai menit ke-10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah prosedur uji 1 menit (ir1) dan 10 menit (pi) dibakukan agar rekaman spektrum dan laporan uji tahanan isolasi (ir) dan polarization index (pi) — ieee 43-2013 konsisten menurut IEEE 43-2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (IEEE 43-2013): PI = IR<sub>10</sub> / IR<sub>1</sub>; catat pembacaan tepat di menit ke-1 dan menit ke-10.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan prosedur uji 1 menit (ir1) dan 10 menit (pi).</li>
    <li>Terapkan rumus koreksi sesuai ketentuan prosedur uji isolasi DC.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika IR<sub>1</sub> = 250 M&Omega; dan IR<sub>10</sub> = 700 M&Omega;, maka PI = 700 / 250 = 2,80 (kondisi baik untuk kelas B/F/H).</p>
  <p><em>Latihan:</em> Hitung nilai PI dan tentukan status kondisinya bila IR<sub>1</sub> = 120 M&Omega; dan IR<sub>10</sub> = 156 M&Omega;.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 8.B berada pada operasional prosedur uji 1 menit (ir1) dan 10 menit (pi) (IEEE 43-2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria resmi kondisi kelembapan isolasi IEEE 43-2013.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menghentikan tes pada menit ke-3 lalu mengekstrapolasi sendiri nilai menit ke-10.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah prosedur uji 1 menit (ir1) dan 10 menit (pi) untuk kebutuhan audit mutu tahunan (IEEE 43-2013).</p>

  </details>

  <details>
  <summary><h3>C. Koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;C</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;c menurut IEEE 43-2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;c sesuai IEEE 43-2013.</li>
    <li>Persamaan atau tolok ukur inti: <em>R</em><sub>C</sub> = <em>K</em><sub>T</sub> &times; <em>R</em><sub>T</sub>, dengan <em>K</em><sub>T</sub> = 0,5<sup>(40 &minus; <em>T</em>)/10</sup> (sistem termoset).</li>
    <li>Contoh perhitungan dan verifikasi hasil pada koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;c.</li>
    <li>Pencegahan kekeliruan: membandingkan langsung angka IR motor dingin 20 &deg;C dengan motor panas 60 &deg;C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;c menegaskan pembedaan besaran online dan offline (IEEE 43-2013) dalam uji tahanan isolasi (ir) dan polarization index (pi) — ieee 43-2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (IEEE 43-2013): <em>R</em><sub>C</sub> = <em>K</em><sub>T</sub> &times; <em>R</em><sub>T</sub>, dengan <em>K</em><sub>T</sub> = 0,5<sup>(40 &minus; <em>T</em>)/10</sup> (sistem termoset).</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;c.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan prosedur uji isolasi DC.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor bersuhu 20 &deg;C yang terbaca 400 M&Omega; memiliki faktor <em>K</em><sub>T</sub> = 0,5<sup>2</sup> = 0,25 sehingga nilai terkoreksi ke 40 &deg;C adalah 100 M&Omega;.</p>
  <p><em>Latihan:</em> Hitung nilai tahanan isolasi terkoreksi ke 40 &deg;C jika pengukuran pada suhu belitan 30 &deg;C menghasilkan 280 M&Omega;.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 8.C membahas koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;c sebatas diagnostik kondisi (IEEE 43-2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir akibat suhu mesin hangat vs dingin.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membandingkan langsung angka IR motor dingin 20 &deg;C dengan motor panas 60 &deg;C.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren koreksi suhu tahanan isolasi ke suhu acuan 40 &deg;c (IEEE 43-2013).</p>

  </details>

  <details>
  <summary><h3>D. Ambang batas minimum IR1 dan PI menurut kelas isolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan ambang batas minimum ir1 dan pi menurut kelas isolasi (IEEE 43-2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan ambang batas minimum ir1 dan pi menurut kelas isolasi sesuai IEEE 43-2013.</li>
    <li>Persamaan atau tolok ukur inti: IEEE 43-2013: PI &ge; 2,0 untuk kelas B/F/H; IR<sub>1</sub> &ge; 100 M&Omega; (belitan modern) atau (kV + 1) M&Omega; (pra-1970).</li>
    <li>Contoh perhitungan dan verifikasi hasil pada ambang batas minimum ir1 dan pi menurut kelas isolasi.</li>
    <li>Pencegahan kekeliruan: melakukan uji hipot tegangan tinggi pada belitan basah dengan PI &lt; 1,5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis ambang batas minimum ir1 dan pi menurut kelas isolasi mengikuti standar IEEE 43-2013 dan dipakai ulang di lembar uji uji tahanan isolasi (ir) dan polarization index (pi) — ieee 43-2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (IEEE 43-2013): IEEE 43-2013: PI &ge; 2,0 untuk kelas B/F/H; IR<sub>1</sub> &ge; 100 M&Omega; (belitan modern) atau (kV + 1) M&Omega; (pra-1970).</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan ambang batas minimum ir1 dan pi menurut kelas isolasi.</li>
    <li>Periksa anomali berulang sesuai ketentuan prosedur uji isolasi DC.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor kelas F yang baru keluar dari lingkungan lembap dengan PI = 1,3 tidak boleh langsung diberi tegangan uji tinggi (hipot).</p>
  <p><em>Latihan:</em> Jelaskan mengapa PI relatif bebas dari pengaruh suhu sementara nilai IR tunggal sangat sensitif suhu.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 8.D membatasi diri pada praktik ambang batas minimum ir1 dan pi menurut kelas isolasi (IEEE 43-2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Memandu keputusan pengeringan (baking) sebelum energisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melakukan uji hipot tegangan tinggi pada belitan basah dengan PI &lt; 1,5.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan ambang batas minimum ir1 dan pi menurut kelas isolasi (IEEE 43-2013).</p>

  </details>

  <details>
  <summary><h3>E. Prosedur pengosongan muatan (discharge) wajib pasca-uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep prosedur pengosongan muatan (discharge) wajib pasca-uji secara sah merujuk IEEE 43-2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan prosedur pengosongan muatan (discharge) wajib pasca-uji sesuai IEEE 43-2013.</li>
    <li>Persamaan atau tolok ukur inti: Hubungkan belitan ke pentanahan minimal sama lamanya dengan waktu uji (umumnya &ge;10–40 menit untuk motor besar) hingga tegangan sisa &lt;20 V.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada prosedur pengosongan muatan (discharge) wajib pasca-uji.</li>
    <li>Pencegahan kekeliruan: melepas kabel ground pengaman sesaat setelah angka layar kembali ke nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran prosedur pengosongan muatan (discharge) wajib pasca-uji menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu IEEE 43-2013 dalam uji tahanan isolasi (ir) dan polarization index (pi) — ieee 43-2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (IEEE 43-2013): Hubungkan belitan ke pentanahan minimal sama lamanya dengan waktu uji (umumnya &ge;10–40 menit untuk motor besar) hingga tegangan sisa &lt;20 V.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan prosedur pengosongan muatan (discharge) wajib pasca-uji.</li>
    <li>Hitung parameter spektrum sesuai ketentuan prosedur uji isolasi DC.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Belitan motor tegangan menengah menyimpan energi kapasitif berbahaya jika langsung disentuh sesudah megger dilepas.</p>
  <p><em>Latihan:</em> Mengapa pencatatan kelembapan relatif dan titik embun wajib melengkapi hasil uji IR/PI?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8.E khusus mencakup terapan prosedur pengosongan muatan (discharge) wajib pasca-uji untuk PdM motor (IEEE 43-2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Protokol keselamatan mutlak IEEE 43-2013.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melepas kabel ground pengaman sesaat setelah angka layar kembali ke nol.</p>

  <p><strong>Catatan:</strong> Simpan catatan prosedur pengosongan muatan (discharge) wajib pasca-uji beserta kondisi beban dan pelat nama merujuk IEEE 43-2013.</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 8 (Uji Tahanan Isolasi (IR) dan Polarization Index (PI) — IEEE 43-2013) mengacu pada IEEE 43-2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 9: Interpretasi Lanjutan IR/PI dan Pemeliharaan Isolasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini membantu menerjemahkan kurva pengisian arus bocor, mengenali isolasi sangat tinggi pada mesin modern, dan merencanakan pengeringan belitan.</p>

  <details>
  <summary><h3>A. Arti nilai IR sangat tinggi pada belitan epoksi modern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik arti nilai ir sangat tinggi pada belitan epoksi modern menurut IEEE 43-2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan arti nilai ir sangat tinggi pada belitan epoksi modern sesuai IEEE 43-2013.</li>
    <li>Persamaan atau tolok ukur inti: Pada sistem termoset modern dengan IR &gt;5.000 M&Omega;, nilai PI kadang turun mendekati 1 tanpa berarti rusak.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada arti nilai ir sangat tinggi pada belitan epoksi modern.</li>
    <li>Pencegahan kekeliruan: memvonis motor baru bermasalah hanya karena PI = 1,6 saat IR1 mencapai 12.000 M&Omega;.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol arti nilai ir sangat tinggi pada belitan epoksi modern menegaskan pembedaan besaran online dan offline (IEEE 43-2013) dalam interpretasi lanjutan ir/pi dan pemeliharaan isolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (IEEE 43-2013): Pada sistem termoset modern dengan IR &gt;5.000 M&Omega;, nilai PI kadang turun mendekati 1 tanpa berarti rusak.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan arti nilai ir sangat tinggi pada belitan epoksi modern.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan evaluasi tren isolasi.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> IEEE 43-2013 menjelaskan bahwa arus bocor sudah sangat kecil sehingga perubahan dari menit ke-1 ke ke-10 didominasi derau alat.</p>
  <p><em>Latihan:</em> Kapan nilai PI di bawah 2,0 tetap dapat diterima secara teknis menurut IEEE 43-2013?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 9.A membahas arti nilai ir sangat tinggi pada belitan epoksi modern sebatas diagnostik kondisi (IEEE 43-2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah pengeringan tidak perlu pada motor epoksi kering.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memvonis motor baru bermasalah hanya karena PI = 1,6 saat IR1 mencapai 12.000 M&Omega;.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren arti nilai ir sangat tinggi pada belitan epoksi modern (IEEE 43-2013).</p>

  </details>

  <details>
  <summary><h3>B. Diagnosa kontaminasi debu konduktif dan minyak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan diagnosa kontaminasi debu konduktif dan minyak (IEEE 43-2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan diagnosa kontaminasi debu konduktif dan minyak sesuai IEEE 43-2013.</li>
    <li>Persamaan atau tolok ukur inti: Kurva mendatar rendah pada IR dan PI mendekati 1,0–1,4 mengindikasikan lembap, debu karbon, atau oli.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada diagnosa kontaminasi debu konduktif dan minyak.</li>
    <li>Pencegahan kekeliruan: langsung mengecat pernis baru di atas lapisan oli dan debu konduktif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis diagnosa kontaminasi debu konduktif dan minyak mengikuti standar IEEE 43-2013 dan dipakai ulang di lembar uji interpretasi lanjutan ir/pi dan pemeliharaan isolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (IEEE 43-2013): Kurva mendatar rendah pada IR dan PI mendekati 1,0–1,4 mengindikasikan lembap, debu karbon, atau oli.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan diagnosa kontaminasi debu konduktif dan minyak.</li>
    <li>Periksa anomali berulang sesuai ketentuan evaluasi tren isolasi.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pembersihan semprot pelarut dielektrik dan pengovenan memulihkan nilai IR dari 15 M&Omega; ke 450 M&Omega;.</p>
  <p><em>Latihan:</em> Bedakan tindakan pemulihan antara isolasi lembap murni dengan isolasi retak tua akibat panas.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 9.B membatasi diri pada praktik diagnosa kontaminasi debu konduktif dan minyak (IEEE 43-2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perencanaan overhaul motor di bengkel.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari langsung mengecat pernis baru di atas lapisan oli dan debu konduktif.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan diagnosa kontaminasi debu konduktif dan minyak (IEEE 43-2013).</p>

  </details>

  <details>
  <summary><h3>C. Catatan historis dan perbandingan tren musiman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep catatan historis dan perbandingan tren musiman secara sah merujuk IEEE 43-2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan catatan historis dan perbandingan tren musiman sesuai IEEE 43-2013.</li>
    <li>Persamaan atau tolok ukur inti: Bandingkan nilai <em>R</em><sub>C</sub> (40 &deg;C) pada kelembapan setara dari tahun ke tahun.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada catatan historis dan perbandingan tren musiman.</li>
    <li>Pencegahan kekeliruan: hanya menyimpan angka tes terakhir dan membuang hasil uji tahun-tahun sebelumnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran catatan historis dan perbandingan tren musiman menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu IEEE 43-2013 dalam interpretasi lanjutan ir/pi dan pemeliharaan isolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (IEEE 43-2013): Bandingkan nilai <em>R</em><sub>C</sub> (40 &deg;C) pada kelembapan setara dari tahun ke tahun.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan catatan historis dan perbandingan tren musiman.</li>
    <li>Hitung parameter spektrum sesuai ketentuan evaluasi tren isolasi.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penurunan bertahap 50% setiap tahun menandakan penuaan atau kontaminasi progresif meski angka masih di atas batas 100 M&Omega;.</p>
  <p><em>Latihan:</em> Mengapa penurunan tren 60% lebih mengkhawatirkan daripada angka mutlak yang sedikit di atas batas?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9.C khusus mencakup terapan catatan historis dan perbandingan tren musiman untuk PdM motor (IEEE 43-2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin catatan riwayat CMMS.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari hanya menyimpan angka tes terakhir dan membuang hasil uji tahun-tahun sebelumnya.</p>

  <p><strong>Catatan:</strong> Simpan catatan catatan historis dan perbandingan tren musiman beserta kondisi beban dan pelat nama merujuk IEEE 43-2013.</p>

  </details>

  <details>
  <summary><h3>D. Prosedur pengeringan aman dan uji ulang sebelum start</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis prosedur pengeringan aman dan uji ulang sebelum start sesuai pedoman IEEE 43-2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan prosedur pengeringan aman dan uji ulang sebelum start sesuai IEEE 43-2013.</li>
    <li>Persamaan atau tolok ukur inti: Pengeringan terkendali (umumnya &le;90–105 &deg;C sesuai kelas) disertai pembacaan IR tiap jam hingga stabil naik.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada prosedur pengeringan aman dan uji ulang sebelum start.</li>
    <li>Pencegahan kekeliruan: mengoperasikan kembali motor yang sempat terendam banjir hanya setelah dijemur sebentar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi prosedur pengeringan aman dan uji ulang sebelum start membedakan nilai nominal, terukur, serta terkoreksi sesuai IEEE 43-2013 pada interpretasi lanjutan ir/pi dan pemeliharaan isolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (IEEE 43-2013): Pengeringan terkendali (umumnya &le;90–105 &deg;C sesuai kelas) disertai pembacaan IR tiap jam hingga stabil naik.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan prosedur pengeringan aman dan uji ulang sebelum start.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan evaluasi tren isolasi.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kenaikan nilai IR stabil selama 3 jam berturut-turut menandakan kelembapan inti telah keluar.</p>
  <p><em>Latihan:</em> Sebutkan dua risiko bila pengeringan dilakukan terlalu cepat pada suhu melampaui batas material.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9.D dibatasi pada evaluasi prosedur pengeringan aman dan uji ulang sebelum start (IEEE 43-2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan keandalan pengembalian motor ke produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengoperasikan kembali motor yang sempat terendam banjir hanya setelah dijemur sebentar.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan prosedur pengeringan aman dan uji ulang sebelum start dilakukan terhadap data baseline setara (IEEE 43-2013).</p>

  </details>

  <details>
  <summary><h3>E. Pelaporan hasil uji offline untuk kesiapan komisioning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil pelaporan hasil uji offline untuk kesiapan komisioning berdasarkan IEEE 43-2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pelaporan hasil uji offline untuk kesiapan komisioning sesuai IEEE 43-2013.</li>
    <li>Persamaan atau tolok ukur inti: Cantumkan tegangan uji, suhu belitan, kelembapan, IR1, IR10, PI, IR40&deg;C, serta status lulus/tahan.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pelaporan hasil uji offline untuk kesiapan komisioning.</li>
    <li>Pencegahan kekeliruan: menulis catatan 'megger oke' tanpa mencantumkan satuan, tegangan uji, dan suhu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah pelaporan hasil uji offline untuk kesiapan komisioning dibakukan agar rekaman spektrum dan laporan interpretasi lanjutan ir/pi dan pemeliharaan isolasi konsisten menurut IEEE 43-2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (IEEE 43-2013): Cantumkan tegangan uji, suhu belitan, kelembapan, IR1, IR10, PI, IR40&deg;C, serta status lulus/tahan.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan pelaporan hasil uji offline untuk kesiapan komisioning.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan evaluasi tren isolasi.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Lembar uji lengkap menjadi bukti sah serah terima perbaikan dari bengkel ke pabrik.</p>
  <p><em>Latihan:</em> Susun lima kolom inti untuk formulir pelaporan uji tahanan isolasi motor.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 9.E berada pada operasional pelaporan hasil uji offline untuk kesiapan komisioning (IEEE 43-2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pelaporan terpadu pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menulis catatan 'megger oke' tanpa mencantumkan satuan, tegangan uji, dan suhu.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah pelaporan hasil uji offline untuk kesiapan komisioning untuk kebutuhan audit mutu tahunan (IEEE 43-2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 9 (Interpretasi Lanjutan IR/PI dan Pemeliharaan Isolasi) mengacu pada IEEE 43-2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 10: Kapan Memilih MCSA Dibandingkan Analisis Getaran (Buku 33)</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyediakan panduan keputusan praktis memilih MCSA, vibrasi, atau keduanya agar waktu dan anggaran tim keandalan tepat sasaran.</p>

  <details>
  <summary><h3>A. Kelebihan utama MCSA pada kerusakan elektrik internal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep kelebihan utama mcsa pada kerusakan elektrik internal secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan kelebihan utama mcsa pada kerusakan elektrik internal sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Unggul untuk batang rotor patah, retak cincin ujung, ketidaksimetrian stator, dan kualitas daya.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada kelebihan utama mcsa pada kerusakan elektrik internal.</li>
    <li>Pencegahan kekeliruan: memaksakan sensor vibrasi saja untuk mendiagnosis masalah rotor listrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran kelebihan utama mcsa pada kerusakan elektrik internal menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam kapan memilih mcsa dibandingkan analisis getaran (buku 33).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Unggul untuk batang rotor patah, retak cincin ujung, ketidaksimetrian stator, dan kualitas daya.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan kelebihan utama mcsa pada kerusakan elektrik internal.</li>
    <li>Hitung parameter spektrum sesuai ketentuan Buku 33 (Rekayasa Terapan dan Keandalan).</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kerusakan batang rotor yang masih awal sering terdeteksi lebih tegas di spektrum arus daripada di spektrum getaran.</p>
  <p><em>Latihan:</em> Berikan tiga contoh kasus di mana MCSA menjadi pilihan utama mengalahkan pengukuran vibrasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10.A khusus mencakup terapan kelebihan utama mcsa pada kerusakan elektrik internal untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Berintegrasi erat dengan Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memaksakan sensor vibrasi saja untuk mendiagnosis masalah rotor listrik.</p>

  <p><strong>Catatan:</strong> Simpan catatan kelebihan utama mcsa pada kerusakan elektrik internal beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>B. Kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Unggul untuk ketidakseimbangan massa, misalignment, kelonggaran fondasi, dan cacat bantalan gelinding.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan.</li>
    <li>Pencegahan kekeliruan: mengharapkan MCSA menggantikan seluruh fungsi analisis vibrasi bantalan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada kapan memilih mcsa dibandingkan analisis getaran (buku 33).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Unggul untuk ketidakseimbangan massa, misalignment, kelonggaran fondasi, dan cacat bantalan gelinding.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan Buku 33 (Rekayasa Terapan dan Keandalan).</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Puncak frekuensi 1x RPM dan BPFO/BPFI di akselerometer memberi kejelasan diagnosis mekanik yang tak tertandingi.</p>
  <p><em>Latihan:</em> Berikan tiga contoh kerusakan mesin di mana analisis getaran wajib diprioritaskan.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10.B dibatasi pada evaluasi kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keseimbangan peran antara Buku 37 dan Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengharapkan MCSA menggantikan seluruh fungsi analisis vibrasi bantalan.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan kelebihan utama vibrasi pada kerusakan mekanik poros &amp; bantalan dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Faktor aksesibilitas fisik dan keselamatan lingkungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil faktor aksesibilitas fisik dan keselamatan lingkungan berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan faktor aksesibilitas fisik dan keselamatan lingkungan sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: MCSA ideal untuk pompa celup, blower tertutup, area beracun, atau zona suhu tinggi karena diukur dari MCC.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada faktor aksesibilitas fisik dan keselamatan lingkungan.</li>
    <li>Pencegahan kekeliruan: mengabaikan motor sulit dijangkau dari daftar pemantauan hanya karena tak bisa ditempel akselerometer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah faktor aksesibilitas fisik dan keselamatan lingkungan dibakukan agar rekaman spektrum dan laporan kapan memilih mcsa dibandingkan analisis getaran (buku 33) konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): MCSA ideal untuk pompa celup, blower tertutup, area beracun, atau zona suhu tinggi karena diukur dari MCC.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan faktor aksesibilitas fisik dan keselamatan lingkungan.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan Buku 33 (Rekayasa Terapan dan Keandalan).</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Operator tidak perlu menyelam atau masuk ke ruang terbatas hanya untuk memeriksa kesehatan motor.</p>
  <p><em>Latihan:</em> Hitung penghematan waktu bila satu tim memeriksa 20 motor di area terpisah langsung dari satu panel MCC.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 10.C berada pada operasional faktor aksesibilitas fisik dan keselamatan lingkungan (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menyederhanakan jadwal inspeksi rutin Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan motor sulit dijangkau dari daftar pemantauan hanya karena tak bisa ditempel akselerometer.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah faktor aksesibilitas fisik dan keselamatan lingkungan untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Matriks keputusan gabungan: MCSA + Vibrasi + Termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik matriks keputusan gabungan: mcsa + vibrasi + termografi menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan matriks keputusan gabungan: mcsa + vibrasi + termografi sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Gabungkan ketiga metode pada motor kritis berdaya besar (&gt;100 kW) atau motor tanpa unit cadangan.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada matriks keputusan gabungan: mcsa + vibrasi + termografi.</li>
    <li>Pencegahan kekeliruan: memperlakukan semua motor kecil 1 kW dengan protokol uji mahal yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol matriks keputusan gabungan: mcsa + vibrasi + termografi menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam kapan memilih mcsa dibandingkan analisis getaran (buku 33).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Gabungkan ketiga metode pada motor kritis berdaya besar (&gt;100 kW) atau motor tanpa unit cadangan.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan matriks keputusan gabungan: mcsa + vibrasi + termografi.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan Buku 33 (Rekayasa Terapan dan Keandalan).</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Konfirmasi lintas metode memangkas perintah overhaul keliru secara drastis.</p>
  <p><em>Latihan:</em> Susun kriteria sederhana kapan cukup satu teknik dan kapan wajib memakai kombinasi penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 10.D membahas matriks keputusan gabungan: mcsa + vibrasi + termografi sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Penyatuan konsep Buku 33, Buku 35, dan Buku 37.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memperlakukan semua motor kecil 1 kW dengan protokol uji mahal yang sama.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren matriks keputusan gabungan: mcsa + vibrasi + termografi (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Studi skenario pemilihan alat untuk empat jenis motor pabrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan studi skenario pemilihan alat untuk empat jenis motor pabrik (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan studi skenario pemilihan alat untuk empat jenis motor pabrik sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Contoh: pompa submersible (MCSA), kipas besar (MCSA + Vib), gearbox konveyor (Vib), motor VFD kritis (MCSA + IR/PI).</li>
    <li>Contoh perhitungan dan verifikasi hasil pada studi skenario pemilihan alat untuk empat jenis motor pabrik.</li>
    <li>Pencegahan kekeliruan: membeli perangkat lunak diagnosis otomatis tanpa memahami kapan alatnya paling tepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis studi skenario pemilihan alat untuk empat jenis motor pabrik mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji kapan memilih mcsa dibandingkan analisis getaran (buku 33).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Contoh: pompa submersible (MCSA), kipas besar (MCSA + Vib), gearbox konveyor (Vib), motor VFD kritis (MCSA + IR/PI).</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan studi skenario pemilihan alat untuk empat jenis motor pabrik.</li>
    <li>Periksa anomali berulang sesuai ketentuan Buku 33 (Rekayasa Terapan dan Keandalan).</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemetaan matriks ini mempermudah manajer menyusun standar strategi PdM tahunan.</p>
  <p><em>Latihan:</em> Tentukan teknik utama dan pendukung untuk motor penggerak crusher 250 kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 10.E membatasi diri pada praktik studi skenario pemilihan alat untuk empat jenis motor pabrik (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan langsung dengan Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membeli perangkat lunak diagnosis otomatis tanpa memahami kapan alatnya paling tepat.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan studi skenario pemilihan alat untuk empat jenis motor pabrik (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 10 (Kapan Memilih MCSA Dibandingkan Analisis Getaran (Buku 33)) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 11: Perancangan Rute MCSA dan Manajemen Baseline Motor</h2></summary>

<p><em>Konteks bab:</em> Bab ini merinci cara mengelompokkan aset motor, menjadwalkan pengujian berbeban stabil, dan menyimpan spektrum dasar.</p>

  <details>
  <summary><h3>A. Klasifikasi kekritisan motor dan interval inspeksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil klasifikasi kekritisan motor dan interval inspeksi berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan klasifikasi kekritisan motor dan interval inspeksi sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Kelas A (triwulanan/bulanan), Kelas B (semesteran), Kelas C (tahunan atau saat overhaul).</li>
    <li>Contoh perhitungan dan verifikasi hasil pada klasifikasi kekritisan motor dan interval inspeksi.</li>
    <li>Pencegahan kekeliruan: menguji motor cadangan jarang jalan lebih sering dibanding motor produksi utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah klasifikasi kekritisan motor dan interval inspeksi dibakukan agar rekaman spektrum dan laporan perancangan rute mcsa dan manajemen baseline motor konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Kelas A (triwulanan/bulanan), Kelas B (semesteran), Kelas C (tahunan atau saat overhaul).</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan klasifikasi kekritisan motor dan interval inspeksi.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan manajemen rute motor.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor kompresor utama dan pompa umpan boiler masuk Kelas A karena dampak henti produksinya sangat tinggi.</p>
  <p><em>Latihan:</em> Klasifikasikan tiga motor produksi utama, cadangan, dan utilitas ke dalam jadwal pengujian.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 11.A berada pada operasional klasifikasi kekritisan motor dan interval inspeksi (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Tersambung dengan inventaris CMMS Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menguji motor cadangan jarang jalan lebih sering dibanding motor produksi utama.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah klasifikasi kekritisan motor dan interval inspeksi untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Standardisasi penamaan motor dan data pelat nama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik standardisasi penamaan motor dan data pelat nama menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan standardisasi penamaan motor dan data pelat nama sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Catat kW, tegangan, arus nominal, RPM, kutub, jumlah batang rotor (jika ada), dan ID MCC.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada standardisasi penamaan motor dan data pelat nama.</li>
    <li>Pencegahan kekeliruan: menyimpan file rekaman hanya dengan kode acak tanggal tanpa ID aset.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol standardisasi penamaan motor dan data pelat nama menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam perancangan rute mcsa dan manajemen baseline motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Catat kW, tegangan, arus nominal, RPM, kutub, jumlah batang rotor (jika ada), dan ID MCC.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan standardisasi penamaan motor dan data pelat nama.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan manajemen rute motor.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kelengkapan data pelat nama mencegah kesalahan perhitungan slip dan eksentrisitas saat analisis ulang.</p>
  <p><em>Latihan:</em> Sebutkan empat data pelat nama wajib sebelum memulai sesi perekaman MCSA pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 11.B membahas standardisasi penamaan motor dan data pelat nama sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat analisis tren jangka panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpan file rekaman hanya dengan kode acak tanggal tanpa ID aset.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren standardisasi penamaan motor dan data pelat nama (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan jendela waktu beban puncak yang konsisten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan pemilihan jendela waktu beban puncak yang konsisten (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pemilihan jendela waktu beban puncak yang konsisten sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Rekam pada beban operasi paling mendekati 75%–100% dan konsisten antar periode.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pemilihan jendela waktu beban puncak yang konsisten.</li>
    <li>Pencegahan kekeliruan: mengambil rekaman sembarang saat produksi sedang berhenti sebagian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis pemilihan jendela waktu beban puncak yang konsisten mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji perancangan rute mcsa dan manajemen baseline motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Rekam pada beban operasi paling mendekati 75%–100% dan konsisten antar periode.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan pemilihan jendela waktu beban puncak yang konsisten.</li>
    <li>Periksa anomali berulang sesuai ketentuan manajemen rute motor.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Konsistensi beban memastikan amplitudo sideband dapat dibandingkan secara adil dari satu kuartal ke kuartal berikut.</p>
  <p><em>Latihan:</em> Mengapa perubahan beban dari 80% ke 30% antar pengujian mengganggu grafik tren?</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 11.C membatasi diri pada praktik pemilihan jendela waktu beban puncak yang konsisten (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada syarat beban Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengambil rekaman sembarang saat produksi sedang berhenti sebagian.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan pemilihan jendela waktu beban puncak yang konsisten (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Penyimpanan spektrum baseline pasca-komisioning/overhaul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep penyimpanan spektrum baseline pasca-komisioning/overhaul secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan penyimpanan spektrum baseline pasca-komisioning/overhaul sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Rekam baseline setelah motor baru beroperasi stabil minimal 1 minggu pada beban normal.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada penyimpanan spektrum baseline pasca-komisioning/overhaul.</li>
    <li>Pencegahan kekeliruan: menggunakan rekaman motor bermasalah sebagai acuan baseline.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran penyimpanan spektrum baseline pasca-komisioning/overhaul menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam perancangan rute mcsa dan manajemen baseline motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Rekam baseline setelah motor baru beroperasi stabil minimal 1 minggu pada beban normal.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan penyimpanan spektrum baseline pasca-komisioning/overhaul.</li>
    <li>Hitung parameter spektrum sesuai ketentuan manajemen rute motor.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Baseline yang bersih memudahkan identifikasi dini pergeseran puncak kecil sebelum berkembang parah.</p>
  <p><em>Latihan:</em> Kapan sebuah motor wajib dibuatkan spektrum baseline baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11.D khusus mencakup terapan penyimpanan spektrum baseline pasca-komisioning/overhaul untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi protokol kontrol kualitas Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan rekaman motor bermasalah sebagai acuan baseline.</p>

  <p><strong>Catatan:</strong> Simpan catatan penyimpanan spektrum baseline pasca-komisioning/overhaul beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi jadwal rute MCSA ke kalender CMMS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis integrasi jadwal rute mcsa ke kalender cmms sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan integrasi jadwal rute mcsa ke kalender cmms sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Kode rute di perangkat ESA cocok langsung dengan nomor aset motor di CMMS.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada integrasi jadwal rute mcsa ke kalender cmms.</li>
    <li>Pencegahan kekeliruan: mengatur pengujian dadakan tanpa koordinasi jadwal dengan operator produksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi integrasi jadwal rute mcsa ke kalender cmms membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada perancangan rute mcsa dan manajemen baseline motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Kode rute di perangkat ESA cocok langsung dengan nomor aset motor di CMMS.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan integrasi jadwal rute mcsa ke kalender cmms.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan manajemen rute motor.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sinkronisasi ini memudahkan tim listrik menyiapkan izin kerja MCC sesuai jadwal bulanan.</p>
  <p><em>Latihan:</em> Susun contoh kode rute untuk tiga motor pompa di gedung utilitas utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11.E dibatasi pada evaluasi integrasi jadwal rute mcsa ke kalender cmms (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani operasi lapangan dengan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengatur pengujian dadakan tanpa koordinasi jadwal dengan operator produksi.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan integrasi jadwal rute mcsa ke kalender cmms dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 11 (Perancangan Rute MCSA dan Manajemen Baseline Motor) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 12: Analisis Tren, Integrasi Vibrasi (Buku 33), dan Pelaporan</h2></summary>

<p><em>Konteks bab:</em> Bab ini menjelaskan cara menyusun grafik tren, menggabungkan bukti vibrasi Buku 33, serta menerbitkan laporan diagnostik motor yang ringkas.</p>

  <details>
  <summary><h3>A. Grafik tren amplitudo sideband dan nilai IR terkoreksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan grafik tren amplitudo sideband dan nilai ir terkoreksi (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan grafik tren amplitudo sideband dan nilai ir terkoreksi sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Plot level dB sideband rotor dan IR40&deg;C per tanggal uji bersama persentase beban.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada grafik tren amplitudo sideband dan nilai ir terkoreksi.</li>
    <li>Pencegahan kekeliruan: menilai kondisi motor hanya dari satu foto spektrum tanpa riwayat sebelumnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis grafik tren amplitudo sideband dan nilai ir terkoreksi mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji analisis tren, integrasi vibrasi (buku 33), dan pelaporan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Plot level dB sideband rotor dan IR40&deg;C per tanggal uji bersama persentase beban.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan grafik tren amplitudo sideband dan nilai ir terkoreksi.</li>
    <li>Periksa anomali berulang sesuai ketentuan pelaporan diagnostik.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kenaikan konsisten 2–3 dB per kuartal menjadi peringatan jauh lebih tajam daripada satu angka tunggal.</p>
  <p><em>Latihan:</em> Tentukan indikator tren yang menunjukkan laju degradasi batang rotor mulai dipercepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 12.A membatasi diri pada praktik grafik tren amplitudo sideband dan nilai ir terkoreksi (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan data historis Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menilai kondisi motor hanya dari satu foto spektrum tanpa riwayat sebelumnya.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan grafik tren amplitudo sideband dan nilai ir terkoreksi (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Konfirmasi lintas teknik dengan spektrum vibrasi Buku 33</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep konfirmasi lintas teknik dengan spektrum vibrasi buku 33 secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan konfirmasi lintas teknik dengan spektrum vibrasi buku 33 sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Tampilkan spektrum arus di atas spektrum getaran pada sumbu terkoordinasi untuk konfirmasi silang.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada konfirmasi lintas teknik dengan spektrum vibrasi buku 33.</li>
    <li>Pencegahan kekeliruan: mengabaikan laporan vibrasi yang bertentangan dengan hasil MCSA tanpa investigasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran konfirmasi lintas teknik dengan spektrum vibrasi buku 33 menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam analisis tren, integrasi vibrasi (buku 33), dan pelaporan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Tampilkan spektrum arus di atas spektrum getaran pada sumbu terkoordinasi untuk konfirmasi silang.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan konfirmasi lintas teknik dengan spektrum vibrasi buku 33.</li>
    <li>Hitung parameter spektrum sesuai ketentuan pelaporan diagnostik.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Puncak 2sf1 di spektrum getaran menguatkan temuan sideband rotor patah pada MCSA.</p>
  <p><em>Latihan:</em> Jelaskan bagaimana konfirmasi dua teknik membantu menghindari kesalahan keputusan penghentian lini.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12.B khusus mencakup terapan konfirmasi lintas teknik dengan spektrum vibrasi buku 33 untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 37 dan Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan laporan vibrasi yang bertentangan dengan hasil MCSA tanpa investigasi.</p>

  <p><strong>Catatan:</strong> Simpan catatan konfirmasi lintas teknik dengan spektrum vibrasi buku 33 beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>C. Struktur lembar laporan diagnostik motor satu halaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis struktur lembar laporan diagnostik motor satu halaman sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan struktur lembar laporan diagnostik motor satu halaman sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Muat ID motor, kondisi beban, spektrum utama, nilai dB, IR/PI, diagnosis, prioritas, dan tindakan.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada struktur lembar laporan diagnostik motor satu halaman.</li>
    <li>Pencegahan kekeliruan: mengirim berkas ratusan halaman spektrum mentah tanpa kesimpulan tindakan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi struktur lembar laporan diagnostik motor satu halaman membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada analisis tren, integrasi vibrasi (buku 33), dan pelaporan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Muat ID motor, kondisi beban, spektrum utama, nilai dB, IR/PI, diagnosis, prioritas, dan tindakan.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan struktur lembar laporan diagnostik motor satu halaman.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan pelaporan diagnostik.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Satu lembar padat memungkinkan manajer perawatan memutuskan apakah motor menunggu shutdown atau segera diganti.</p>
  <p><em>Latihan:</em> Sebutkan tiga elemen grafik/angka wajib pada halaman depan laporan motor kritis.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12.C dibatasi pada evaluasi struktur lembar laporan diagnostik motor satu halaman (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Lampiran standar tiket WO di CMMS Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengirim berkas ratusan halaman spektrum mentah tanpa kesimpulan tindakan.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan struktur lembar laporan diagnostik motor satu halaman dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Penulisan rekomendasi tindakan yang jelas dan realistis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil penulisan rekomendasi tindakan yang jelas dan realistis berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan penulisan rekomendasi tindakan yang jelas dan realistis sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Format: [Tindakan] + [Batas waktu] + [Konfirmasi uji ulang] + [Mitigasi sementara].</li>
    <li>Contoh perhitungan dan verifikasi hasil pada penulisan rekomendasi tindakan yang jelas dan realistis.</li>
    <li>Pencegahan kekeliruan: memerintahkan penggantian motor mahal tanpa opsi pemantauan sementara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah penulisan rekomendasi tindakan yang jelas dan realistis dibakukan agar rekaman spektrum dan laporan analisis tren, integrasi vibrasi (buku 33), dan pelaporan konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Format: [Tindakan] + [Batas waktu] + [Konfirmasi uji ulang] + [Mitigasi sementara].</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan penulisan rekomendasi tindakan yang jelas dan realistis.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan pelaporan diagnostik.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Contoh: 'Pantau ulang MCSA dalam 30 hari pada beban &gt;75% dan siapkan rotor cadangan untuk jadwal shutdown Q2.'</p>
  <p><em>Latihan:</em> Perbaiki kalimat 'Motor agak aneh arusnya' menjadi instruksi teknis siap pakai.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 12.D berada pada operasional penulisan rekomendasi tindakan yang jelas dan realistis (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan kecepatan respons tim pemeliharaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memerintahkan penggantian motor mahal tanpa opsi pemantauan sementara.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah penulisan rekomendasi tindakan yang jelas dan realistis untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Arsip spektrum mentah untuk audit dan tinjauan ulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik arsip spektrum mentah untuk audit dan tinjauan ulang menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan arsip spektrum mentah untuk audit dan tinjauan ulang sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Simpan file data mentah (RAW/CSV) beserta metadata pelat nama selama minimal umur pakai motor.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada arsip spektrum mentah untuk audit dan tinjauan ulang.</li>
    <li>Pencegahan kekeliruan: menghapus file rekaman asli setiap pergantian tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol arsip spektrum mentah untuk audit dan tinjauan ulang menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam analisis tren, integrasi vibrasi (buku 33), dan pelaporan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Simpan file data mentah (RAW/CSV) beserta metadata pelat nama selama minimal umur pakai motor.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan arsip spektrum mentah untuk audit dan tinjauan ulang.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan pelaporan diagnostik.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat motor digulung ulang, perbandingan data sebelum-sesudah membuktikan mutu pengerjaan bengkel.</p>
  <p><em>Latihan:</em> Mengapa arsip tangkapan layar gambar saja kurang memadai untuk pengolahan ulang FFT?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 12.E membahas arsip spektrum mentah untuk audit dan tinjauan ulang sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin integritas jejak audit mutu Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menghapus file rekaman asli setiap pergantian tahun.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren arsip spektrum mentah untuk audit dan tinjauan ulang (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 12 (Analisis Tren, Integrasi Vibrasi (Buku 33), dan Pelaporan) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 13: Tindak Lanjut dan Integrasi dengan CMMS</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan alur tiket CMMS untuk setiap anomali arus dan isolasi motor hingga diverifikasi lulus pasca-perbaikan.</p>

  <details>
  <summary><h3>A. Alur penerbitan tiket CMMS berdasarkan tingkat keparahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis alur penerbitan tiket cmms berdasarkan tingkat keparahan sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan alur penerbitan tiket cmms berdasarkan tingkat keparahan sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: P1 (kritis: IR sangat rendah/arcing/BRB berat) &rarr; segera; P2 &rarr; shutdown terdekat; P3 &rarr; pantau ketat.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada alur penerbitan tiket cmms berdasarkan tingkat keparahan.</li>
    <li>Pencegahan kekeliruan: membiarkan seluruh laporan motor tersimpan di email tanpa dibuatkan order kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi alur penerbitan tiket cmms berdasarkan tingkat keparahan membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada tindak lanjut dan integrasi dengan cmms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): P1 (kritis: IR sangat rendah/arcing/BRB berat) &rarr; segera; P2 &rarr; shutdown terdekat; P3 &rarr; pantau ketat.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan alur penerbitan tiket cmms berdasarkan tingkat keparahan.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan Buku 24 (Rekayasa Terapan dan Keandalan).</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penerapan matriks prioritas mencegah menumpuknya pekerjaan darurat yang mengganggu jadwal rutin.</p>
  <p><em>Latihan:</em> Susun contoh batas SLA untuk temuan PI = 1,2 dan temuan sideband rotor &minus;51 dB.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13.A dibatasi pada evaluasi alur penerbitan tiket cmms berdasarkan tingkat keparahan (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada konsep manajemen aset Buku 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membiarkan seluruh laporan motor tersimpan di email tanpa dibuatkan order kerja.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan alur penerbitan tiket cmms berdasarkan tingkat keparahan dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Umpan balik penutupan tiket dan temuan visual overhaul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil umpan balik penutupan tiket dan temuan visual overhaul berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan umpan balik penutupan tiket dan temuan visual overhaul sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Saat motor dibongkar, cocokkan temuan fisik (jumlah batang retak/noda lembap) dengan prediksi MCSA.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada umpan balik penutupan tiket dan temuan visual overhaul.</li>
    <li>Pencegahan kekeliruan: menutup tiket overhaul tanpa mencatat kondisi aktual di dalam motor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah umpan balik penutupan tiket dan temuan visual overhaul dibakukan agar rekaman spektrum dan laporan tindak lanjut dan integrasi dengan cmms konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Saat motor dibongkar, cocokkan temuan fisik (jumlah batang retak/noda lembap) dengan prediksi MCSA.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan umpan balik penutupan tiket dan temuan visual overhaul.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan Buku 24 (Rekayasa Terapan dan Keandalan).</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Umpan balik fisik meningkatkan akurasi interpretasi analis untuk motor sejenis berikutnya.</p>
  <p><em>Latihan:</em> Mengapa foto visual rotor atau belitan saat overhaul sangat berharga bagi tim PdM?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 13.B berada pada operasional umpan balik penutupan tiket dan temuan visual overhaul (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus pembelajaran teknik PdM.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menutup tiket overhaul tanpa mencatat kondisi aktual di dalam motor.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah umpan balik penutupan tiket dan temuan visual overhaul untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Uji terima pasca-perbaikan (acceptance test)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik uji terima pasca-perbaikan (acceptance test) menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan uji terima pasca-perbaikan (acceptance test) sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Motor hasil rewind wajib lulus IR/PI (IEEE 43-2013) sebelum dipasang, lalu diambil baseline MCSA baru.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada uji terima pasca-perbaikan (acceptance test).</li>
    <li>Pencegahan kekeliruan: langsung menyalakan motor hasil gulung ulang tanpa pemeriksaan IR/PI penerimaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol uji terima pasca-perbaikan (acceptance test) menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam tindak lanjut dan integrasi dengan cmms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Motor hasil rewind wajib lulus IR/PI (IEEE 43-2013) sebelum dipasang, lalu diambil baseline MCSA baru.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan uji terima pasca-perbaikan (acceptance test).</li>
    <li>Evaluasi margin peringatan sesuai ketentuan Buku 24 (Rekayasa Terapan dan Keandalan).</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Langkah ganda ini mencegah motor cacat dari bengkel dipasang langsung ke jalur produksi kritis.</p>
  <p><em>Latihan:</em> Sebutkan dua uji wajib sebelum motor hasil overhaul dinyatakan siap beroperasi penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 13.C membahas uji terima pasca-perbaikan (acceptance test) sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan uji offline dan online di akhir siklus perbaikan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari langsung menyalakan motor hasil gulung ulang tanpa pemeriksaan IR/PI penerimaan.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren uji terima pasca-perbaikan (acceptance test) (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. KPI kinerja program pemantauan kondisi motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan kpi kinerja program pemantauan kondisi motor (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan kpi kinerja program pemantauan kondisi motor sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: KPI: % rute selesai, % akurasi diagnosis (hit rate), pengurangan motor terbakar tak terduga.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada kpi kinerja program pemantauan kondisi motor.</li>
    <li>Pencegahan kekeliruan: mengukur keberhasilan hanya dari jumlah rekaman spektrum yang diambil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis kpi kinerja program pemantauan kondisi motor mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji tindak lanjut dan integrasi dengan cmms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): KPI: % rute selesai, % akurasi diagnosis (hit rate), pengurangan motor terbakar tak terduga.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan kpi kinerja program pemantauan kondisi motor.</li>
    <li>Periksa anomali berulang sesuai ketentuan Buku 24 (Rekayasa Terapan dan Keandalan).</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penurunan jumlah kegagalan motor mendadak menunjukkan program berjalan efektif.</p>
  <p><em>Latihan:</em> Hitung hit rate diagnosis jika 9 dari 10 temuan yang diperiksa fisik sesuai dengan prediksi awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 13.D membatasi diri pada praktik kpi kinerja program pemantauan kondisi motor (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Masukan utama evaluasi tahunan manajemen Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengukur keberhasilan hanya dari jumlah rekaman spektrum yang diambil.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan kpi kinerja program pemantauan kondisi motor (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Perencanaan suku cadang rotor dan motor cadangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep perencanaan suku cadang rotor dan motor cadangan secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan perencanaan suku cadang rotor dan motor cadangan sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Gunakan daftar tren motor berisiko P2 untuk memesan suku cadang jauh sebelum gagal.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada perencanaan suku cadang rotor dan motor cadangan.</li>
    <li>Pencegahan kekeliruan: menunggu motor benar-benar mati baru mencari pemasok suku cadang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran perencanaan suku cadang rotor dan motor cadangan menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam tindak lanjut dan integrasi dengan cmms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Gunakan daftar tren motor berisiko P2 untuk memesan suku cadang jauh sebelum gagal.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan perencanaan suku cadang rotor dan motor cadangan.</li>
    <li>Hitung parameter spektrum sesuai ketentuan Buku 24 (Rekayasa Terapan dan Keandalan).</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Waktu tunggu pengadaan motor tegangan menengah bisa mencapai berbulan-bulan sehingga deteksi dini sangat bernilai.</p>
  <p><em>Latihan:</em> Bagaimana tren MCSA membantu menekan biaya penyimpanan suku cadang berlebih?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13.E khusus mencakup terapan perencanaan suku cadang rotor dan motor cadangan untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perawatan prediktif dengan manajemen logistik.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menunggu motor benar-benar mati baru mencari pemasok suku cadang.</p>

  <p><strong>Catatan:</strong> Simpan catatan perencanaan suku cadang rotor dan motor cadangan beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 13 (Tindak Lanjut dan Integrasi dengan CMMS) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 14: Manajemen Mutu, SOP, dan Kompetensi Analis</h2></summary>

<p><em>Konteks bab:</em> Bab ini menetapkan SOP pengujian online/offline, kalibrasi alat ukur, kompetensi personel, serta audit internal berkala.</p>

  <details>
  <summary><h3>A. Penyusunan SOP MCSA dan uji tahanan isolasi terpadu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik penyusunan sop mcsa dan uji tahanan isolasi terpadu menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan penyusunan sop mcsa dan uji tahanan isolasi terpadu sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Cantumkan ruang lingkup, K3 MCC, rasio CT, syarat beban, resolusi FFT, koreksi suhu, dan pelaporan.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada penyusunan sop mcsa dan uji tahanan isolasi terpadu.</li>
    <li>Pencegahan kekeliruan: membiarkan setiap analis memilih durasi rekam dan windowing secara acak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol penyusunan sop mcsa dan uji tahanan isolasi terpadu menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam manajemen mutu, sop, dan kompetensi analis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Cantumkan ruang lingkup, K3 MCC, rasio CT, syarat beban, resolusi FFT, koreksi suhu, dan pelaporan.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan penyusunan sop mcsa dan uji tahanan isolasi terpadu.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan IEEE 43-2013.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> SOP baku memastikan pergantian teknisi tidak menurunkan konsistensi data tren pabrik.</p>
  <p><em>Latihan:</em> Sebutkan tiga elemen kunci yang membedakan SOP operasional MCSA dari ringkasan teori umum.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 14.A membahas penyusunan sop mcsa dan uji tahanan isolasi terpadu sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan praktik dengan ISO 20958:2013 dan IEEE 43-2013.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membiarkan setiap analis memilih durasi rekam dan windowing secara acak.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren penyusunan sop mcsa dan uji tahanan isolasi terpadu (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Kalibrasi instrumen uji arus, megger, dan probe suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan kalibrasi instrumen uji arus, megger, dan probe suhu (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan kalibrasi instrumen uji arus, megger, dan probe suhu sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Catat sertifikat kalibrasi tahunan serta cek cepat fungsi nol dan kontinuitas sebelum turun lapangan.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada kalibrasi instrumen uji arus, megger, dan probe suhu.</li>
    <li>Pencegahan kekeliruan: tetap memakai alat uji yang jatuh atau kabel uji retak tanpa pemeriksaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis kalibrasi instrumen uji arus, megger, dan probe suhu mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji manajemen mutu, sop, dan kompetensi analis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Catat sertifikat kalibrasi tahunan serta cek cepat fungsi nol dan kontinuitas sebelum turun lapangan.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan kalibrasi instrumen uji arus, megger, dan probe suhu.</li>
    <li>Periksa anomali berulang sesuai ketentuan IEEE 43-2013.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Megger yang tidak terkalibrasi dapat menampilkan angka IR meleset jauh pada kondisi lembap.</p>
  <p><em>Latihan:</em> Langkah apa yang diambil bila uji cek mandiri alat menunjukkan selisih melebihi toleransi?</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 14.B membatasi diri pada praktik kalibrasi instrumen uji arus, megger, dan probe suhu (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga validitas bukti hukum dan asuransi.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari tetap memakai alat uji yang jatuh atau kabel uji retak tanpa pemeriksaan.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan kalibrasi instrumen uji arus, megger, dan probe suhu (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Pembinaan analis dan tinjauan sejawat (peer review)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep pembinaan analis dan tinjauan sejawat (peer review) secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pembinaan analis dan tinjauan sejawat (peer review) sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Bentuk jenjang pengumpul data MCC, analis spektrum, dan peninjau akhir untuk temuan kritis.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pembinaan analis dan tinjauan sejawat (peer review).</li>
    <li>Pencegahan kekeliruan: mengandalkan satu orang analis tanpa kaderisasi dan cadangan kompetensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran pembinaan analis dan tinjauan sejawat (peer review) menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam manajemen mutu, sop, dan kompetensi analis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Bentuk jenjang pengumpul data MCC, analis spektrum, dan peninjau akhir untuk temuan kritis.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan pembinaan analis dan tinjauan sejawat (peer review).</li>
    <li>Hitung parameter spektrum sesuai ketentuan IEEE 43-2013.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Validasi silang oleh analis senior menekan risiko salah diagnosis akibat harmonik VFD.</p>
  <p><em>Latihan:</em> Mengapa validasi rekan sejawat penting sebelum merekomendasikan penggantian motor besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14.C khusus mencakup terapan pembinaan analis dan tinjauan sejawat (peer review) untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan keandalan tata kelola program.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengandalkan satu orang analis tanpa kaderisasi dan cadangan kompetensi.</p>

  <p><strong>Catatan:</strong> Simpan catatan pembinaan analis dan tinjauan sejawat (peer review) beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>D. Audit internal berkala kualitas arsip dan kepatuhan K3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis audit internal berkala kualitas arsip dan kepatuhan k3 sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan audit internal berkala kualitas arsip dan kepatuhan k3 sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Periksa sampel laporan: kelengkapan data beban, resolusi &Delta;f, koreksi 40 &deg;C, dan penutupan WO.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada audit internal berkala kualitas arsip dan kepatuhan k3.</li>
    <li>Pencegahan kekeliruan: tidak pernah mengevaluasi kualitas laporan sampai terjadi kerusakan motor besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi audit internal berkala kualitas arsip dan kepatuhan k3 membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada manajemen mutu, sop, dan kompetensi analis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Periksa sampel laporan: kelengkapan data beban, resolusi &Delta;f, koreksi 40 &deg;C, dan penutupan WO.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan audit internal berkala kualitas arsip dan kepatuhan k3.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan IEEE 43-2013.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Audit rutin semesteran mengungkap kekurangan kecil seperti lupa mencatat suhu belitan saat uji megger.</p>
  <p><em>Latihan:</em> Susun empat butir daftar periksa audit mutu laporan MCSA dan IR/PI.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14.D dibatasi pada evaluasi audit internal berkala kualitas arsip dan kepatuhan k3 (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keberlanjutan mutu jangka panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari tidak pernah mengevaluasi kualitas laporan sampai terjadi kerusakan motor besar.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan audit internal berkala kualitas arsip dan kepatuhan k3 dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Pengelolaan perubahan (MOC) pada modifikasi VFD/motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil pengelolaan perubahan (moc) pada modifikasi vfd/motor berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pengelolaan perubahan (moc) pada modifikasi vfd/motor sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Penggantian motor atau perubahan penggerak VFD memicu pembaruan data pelat nama dan baseline baru.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pengelolaan perubahan (moc) pada modifikasi vfd/motor.</li>
    <li>Pencegahan kekeliruan: menggunakan spektrum baseline motor lama setelah motor diganti unit baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah pengelolaan perubahan (moc) pada modifikasi vfd/motor dibakukan agar rekaman spektrum dan laporan manajemen mutu, sop, dan kompetensi analis konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Penggantian motor atau perubahan penggerak VFD memicu pembaruan data pelat nama dan baseline baru.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan pengelolaan perubahan (moc) pada modifikasi vfd/motor.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan IEEE 43-2013.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Data jumlah kutub dan batang rotor baru wajib dimasukkan ke sistem agar perhitungan frekuensi tetap akurat.</p>
  <p><em>Latihan:</em> Mengapa perubahan dari start langsung (DOL) ke VFD mengharuskan pengambilan ulang spektrum baseline?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 14.E berada pada operasional pengelolaan perubahan (moc) pada modifikasi vfd/motor (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi rute Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan spektrum baseline motor lama setelah motor diganti unit baru.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah pengelolaan perubahan (moc) pada modifikasi vfd/motor untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 14 (Manajemen Mutu, SOP, dan Kompetensi Analis) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 15: Evaluasi Ekonomi dan ROI Program Pemantauan Motor</h2></summary>

<p><em>Konteks bab:</em> Bab ini membimbing penyusunan bukti nilai finansial program MCSA dan IR/PI berdasarkan pencegahan kerusakan motor besar dan pengurangan waktu henti.</p>

  <details>
  <summary><h3>A. Menghitung biaya kerusakan motor yang dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep menghitung biaya kerusakan motor yang dicegah secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan menghitung biaya kerusakan motor yang dicegah sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Manfaat = biaya henti dicegah + selisih perbaikan dini vs kerusakan fatal inti stator/rotor.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada menghitung biaya kerusakan motor yang dicegah.</li>
    <li>Pencegahan kekeliruan: menyamakan biaya perbaikan dini dengan biaya penggantian total motor baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran menghitung biaya kerusakan motor yang dicegah menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam evaluasi ekonomi dan roi program pemantauan motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Manfaat = biaya henti dicegah + selisih perbaikan dini vs kerusakan fatal inti stator/rotor.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan menghitung biaya kerusakan motor yang dicegah.</li>
    <li>Hitung parameter spektrum sesuai ketentuan evaluasi finansial program.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Deteksi dini batang rotor patah menghindari pecahnya rotor yang dapat menghancurkan belitan stator senilai ratusan juta rupiah.</p>
  <p><em>Latihan:</em> Hitung penghematan bersih bila perbaikan terencana Rp45.000.000 mencegah kerusakan fatal dan henti senilai Rp260.000.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15.A khusus mencakup terapan menghitung biaya kerusakan motor yang dicegah untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung justifikasi investasi program.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan biaya perbaikan dini dengan biaya penggantian total motor baru.</p>

  <p><strong>Catatan:</strong> Simpan catatan menghitung biaya kerusakan motor yang dicegah beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>B. Dampak efisiensi energi motor yang sehat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis dampak efisiensi energi motor yang sehat sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan dampak efisiensi energi motor yang sehat sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Batang rotor patah dan arus tak seimbang menaikkan rugi tembaga dan menurunkan efisiensi operasi.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada dampak efisiensi energi motor yang sehat.</li>
    <li>Pencegahan kekeliruan: mengabaikan biaya rugi energi harian dari motor yang berjalan panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dampak efisiensi energi motor yang sehat membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada evaluasi ekonomi dan roi program pemantauan motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Batang rotor patah dan arus tak seimbang menaikkan rugi tembaga dan menurunkan efisiensi operasi.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan dampak efisiensi energi motor yang sehat.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan evaluasi finansial program.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Memperbaiki sumber ketidakseimbangan tegangan juga menurunkan suhu kerja dan memperpanjang umur isolasi.</p>
  <p><em>Latihan:</em> Mengapa penurunan efisiensi motor 2% pada motor 200 kW yang berjalan 8.000 jam sangat terasa di tagihan listrik?</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15.B dibatasi pada evaluasi dampak efisiensi energi motor yang sehat (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan keandalan motor dengan agenda penghematan energi.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan biaya rugi energi harian dari motor yang berjalan panas.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan dampak efisiensi energi motor yang sehat dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan ROI dan payback period program</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil perhitungan roi dan payback period program berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan perhitungan roi dan payback period program sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: ROI = [(Manfaat total &minus; Biaya program) / Biaya program] &times; 100%.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada perhitungan roi dan payback period program.</li>
    <li>Pencegahan kekeliruan: menghitung manfaat tanpa memasukkan biaya pelatihan dan kalibrasi alat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah perhitungan roi dan payback period program dibakukan agar rekaman spektrum dan laporan evaluasi ekonomi dan roi program pemantauan motor konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): ROI = [(Manfaat total &minus; Biaya program) / Biaya program] &times; 100%.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan perhitungan roi dan payback period program.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan evaluasi finansial program.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Biaya tahunan Rp160.000.000 (alat/jasa/pelatihan) dengan manfaat tervalidasi Rp480.000.000 menghasilkan ROI 200,0% (payback 4,0 bulan).</p>
  <p><em>Latihan:</em> Hitung ROI program bila biaya tahunan Rp120.000.000 dan total manfaat yang terverifikasi Rp300.000.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 15.C berada pada operasional perhitungan roi dan payback period program (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan persetujuan anggaran dari manajemen puncak.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menghitung manfaat tanpa memasukkan biaya pelatihan dan kalibrasi alat.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah perhitungan roi dan payback period program untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Keputusan layanan internal vs konsultan spesialis ESA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik keputusan layanan internal vs konsultan spesialis esa menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan keputusan layanan internal vs konsultan spesialis esa sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Pabrik besar beraset banyak lebih hemat membangun tim internal; pabrik kecil efisien memakai kontraktor tahunan.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada keputusan layanan internal vs konsultan spesialis esa.</li>
    <li>Pencegahan kekeliruan: membeli alat mahal yang jarang dipakai karena kurangnya pelatihan analis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol keputusan layanan internal vs konsultan spesialis esa menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam evaluasi ekonomi dan roi program pemantauan motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Pabrik besar beraset banyak lebih hemat membangun tim internal; pabrik kecil efisien memakai kontraktor tahunan.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan keputusan layanan internal vs konsultan spesialis esa.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan evaluasi finansial program.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Banyak pabrik menggabungkan uji IR/PI rutin oleh teknisi internal dengan survei ESA spesialis dua kali setahun.</p>
  <p><em>Latihan:</em> Sebutkan dua kriteria penentu apakah pabrik perlu membeli alat ESA sendiri atau menyewa jasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 15.D membahas keputusan layanan internal vs konsultan spesialis esa sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan perencanaan sumber daya Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membeli alat mahal yang jarang dipakai karena kurangnya pelatihan analis.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren keputusan layanan internal vs konsultan spesialis esa (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Laporan nilai tambah tahunan untuk manajemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan laporan nilai tambah tahunan untuk manajemen (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan laporan nilai tambah tahunan untuk manajemen sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Sajikan grafik penurunan kegagalan motor kritis, kenaikan MTBF, dan nilai rupiah henti yang dicegah.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada laporan nilai tambah tahunan untuk manajemen.</li>
    <li>Pencegahan kekeliruan: menyampaikan laporan tahunan hanya berupa daftar grafik spektrum tanpa ringkasan finansial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis laporan nilai tambah tahunan untuk manajemen mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji evaluasi ekonomi dan roi program pemantauan motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Sajikan grafik penurunan kegagalan motor kritis, kenaikan MTBF, dan nilai rupiah henti yang dicegah.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan laporan nilai tambah tahunan untuk manajemen.</li>
    <li>Periksa anomali berulang sesuai ketentuan evaluasi finansial program.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Bukti angka terverifikasi menjaga kesinambungan pendanaan program perawatan prediktif.</p>
  <p><em>Latihan:</em> Mengapa mencatat motor yang 'berhasil diselamatkan' sama pentingnya dengan mencatat motor rusak?</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 15.E membatasi diri pada praktik laporan nilai tambah tahunan untuk manajemen (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan keluaran teknis CMMS Bab 15 ke tingkat manajemen.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyampaikan laporan tahunan hanya berupa daftar grafik spektrum tanpa ringkasan finansial.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan laporan nilai tambah tahunan untuk manajemen (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 15 (Evaluasi Ekonomi dan ROI Program Pemantauan Motor) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 16: Diagnostik Motor dengan Penggerak Frekuensi Variabel (VFD)</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas tantangan khusus pemantauan arus dan tahanan isolasi pada motor yang dikendalikan inverter atau VFD.</p>

  <details>
  <summary><h3>A. Karakteristik spektrum arus pada keluaran PWM VFD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil karakteristik spektrum arus pada keluaran pwm vfd berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan karakteristik spektrum arus pada keluaran pwm vfd sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Frekuensi fundamental berubah sesuai setelan Hz; harmonik switching PWM memperkaya spektrum tinggi.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada karakteristik spektrum arus pada keluaran pwm vfd.</li>
    <li>Pencegahan kekeliruan: menggunakan rumus slip 50 Hz saat motor sebenarnya sedang dijalankan pada 32 Hz.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah karakteristik spektrum arus pada keluaran pwm vfd dibakukan agar rekaman spektrum dan laporan diagnostik motor dengan penggerak frekuensi variabel (vfd) konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Frekuensi fundamental berubah sesuai setelan Hz; harmonik switching PWM memperkaya spektrum tinggi.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan karakteristik spektrum arus pada keluaran pwm vfd.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan IEEE 43-2013.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Merekam pada frekuensi referensi tetap (mis. 50 Hz atau 40 Hz) mempermudah perbandingan tren antar periode.</p>
  <p><em>Latihan:</em> Mengapa penting mencatat frekuensi keluaran VFD saat mengambil rekaman MCSA?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 16.A berada pada operasional karakteristik spektrum arus pada keluaran pwm vfd (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3 dan Bab 8 untuk instalasi modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan rumus slip 50 Hz saat motor sebenarnya sedang dijalankan pada 32 Hz.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah karakteristik spektrum arus pada keluaran pwm vfd untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Bahaya arus poros (shaft current) dan fluting bantalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik bahaya arus poros (shaft current) dan fluting bantalan menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan bahaya arus poros (shaft current) dan fluting bantalan sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Tegangan mode bersama (common-mode) memicu lucutan listrik lewat bantalan sehingga muncul cacat alur.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada bahaya arus poros (shaft current) dan fluting bantalan.</li>
    <li>Pencegahan kekeliruan: mengganti bantalan berulang kali tanpa memeriksa tegangan poros.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol bahaya arus poros (shaft current) dan fluting bantalan menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam diagnostik motor dengan penggerak frekuensi variabel (vfd).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Tegangan mode bersama (common-mode) memicu lucutan listrik lewat bantalan sehingga muncul cacat alur.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan bahaya arus poros (shaft current) dan fluting bantalan.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan IEEE 43-2013.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kombinasi deteksi ultrasonik/vibrasi (Buku 33/36) dan inspeksi cincin pentanahan poros mencegah kerusakan dini.</p>
  <p><em>Latihan:</em> Sebutkan dua tindakan mitigasi umum untuk mencegah arus poros pada motor VFD.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 16.B membahas bahaya arus poros (shaft current) dan fluting bantalan sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Eskalasi perlindungan kelistrikan merujuk bidang 04 KELISTRIKAN.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti bantalan berulang kali tanpa memeriksa tegangan poros.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren bahaya arus poros (shaft current) dan fluting bantalan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran IR/PI pada motor VFD dan pengamanan inverter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan pengukuran ir/pi pada motor vfd dan pengamanan inverter (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pengukuran ir/pi pada motor vfd dan pengamanan inverter sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Wajib lepas kabel motor dari terminal keluaran inverter sebelum menerapkan tegangan DC megger.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pengukuran ir/pi pada motor vfd dan pengamanan inverter.</li>
    <li>Pencegahan kekeliruan: menguji megger langsung dari busbar tanpa memutuskan sambungan inverter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis pengukuran ir/pi pada motor vfd dan pengamanan inverter mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji diagnostik motor dengan penggerak frekuensi variabel (vfd).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Wajib lepas kabel motor dari terminal keluaran inverter sebelum menerapkan tegangan DC megger.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan pengukuran ir/pi pada motor vfd dan pengamanan inverter.</li>
    <li>Periksa anomali berulang sesuai ketentuan IEEE 43-2013.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Tegangan uji 500–1.000 V DC dari megger dapat merusak modul semikonduktor IGBT di dalam VFD jika tidak dipisahkan.</p>
  <p><em>Latihan:</em> Jelaskan langkah isolasi wajib sebelum melakukan uji IR pada motor yang terhubung ke VFD.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 16.C membatasi diri pada praktik pengukuran ir/pi pada motor vfd dan pengamanan inverter (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat K3 dan perlindungan aset Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menguji megger langsung dari busbar tanpa memutuskan sambungan inverter.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan pengukuran ir/pi pada motor vfd dan pengamanan inverter (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Batas pendinginan motor VFD pada putaran rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep batas pendinginan motor vfd pada putaran rendah secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan batas pendinginan motor vfd pada putaran rendah sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Aliran kipas internal turun drastis di bawah 30 Hz sehingga suhu stator dapat naik meski arus normal.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada batas pendinginan motor vfd pada putaran rendah.</li>
    <li>Pencegahan kekeliruan: menyamakan batas operasi kontinu motor standar dengan motor berpendingin mandiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran batas pendinginan motor vfd pada putaran rendah menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam diagnostik motor dengan penggerak frekuensi variabel (vfd).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Aliran kipas internal turun drastis di bawah 30 Hz sehingga suhu stator dapat naik meski arus normal.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan batas pendinginan motor vfd pada putaran rendah.</li>
    <li>Hitung parameter spektrum sesuai ketentuan IEEE 43-2013.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pantau kondisi suhu stator (Buku 35) bersama data beban arus agar isolasi tidak menua cepat.</p>
  <p><em>Latihan:</em> Mengapa pemantauan gabungan suhu dan arus lebih penting pada motor VFD putaran rendah?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16.D khusus mencakup terapan batas pendinginan motor vfd pada putaran rendah untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 37 dengan termografi Buku 35.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan batas operasi kontinu motor standar dengan motor berpendingin mandiri.</p>

  <p><strong>Catatan:</strong> Simpan catatan batas pendinginan motor vfd pada putaran rendah beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>E. Baseline bertahap untuk beberapa titik kecepatan kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis baseline bertahap untuk beberapa titik kecepatan kerja sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan baseline bertahap untuk beberapa titik kecepatan kerja sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Simpan spektrum baseline pada minimal dua titik operasi dominan (mis. 35 Hz dan 50 Hz).</li>
    <li>Contoh perhitungan dan verifikasi hasil pada baseline bertahap untuk beberapa titik kecepatan kerja.</li>
    <li>Pencegahan kekeliruan: membandingkan spektrum 30 Hz bulan ini dengan spektrum 50 Hz bulan lalu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baseline bertahap untuk beberapa titik kecepatan kerja membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada diagnostik motor dengan penggerak frekuensi variabel (vfd).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Simpan spektrum baseline pada minimal dua titik operasi dominan (mis. 35 Hz dan 50 Hz).</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan baseline bertahap untuk beberapa titik kecepatan kerja.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan IEEE 43-2013.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Perbandingan terhadap titik operasi yang setara mencegah kesalahan baca akibat perubahan beban kipas/pompa.</p>
  <p><em>Latihan:</em> Kapan diperlukan lebih dari satu spektrum baseline untuk sebuah motor VFD?</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16.E dibatasi pada evaluasi baseline bertahap untuk beberapa titik kecepatan kerja (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pengelolaan rute Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membandingkan spektrum 30 Hz bulan ini dengan spektrum 50 Hz bulan lalu.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan baseline bertahap untuk beberapa titik kecepatan kerja dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 16 (Diagnostik Motor dengan Penggerak Frekuensi Variabel (VFD)) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 17: Analisis Kegagalan Motor dan Penyelidikan Akar Masalah (RCFA)</h2></summary>

<p><em>Konteks bab:</em> Bab ini memandu cara menggabungkan data historis MCSA, IR/PI, dan temuan fisik overhaul untuk mencegah kegagalan berulang.</p>

  <details>
  <summary><h3>A. Pemetaan bukti listrik dan mekanik pasca-kegagalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan pemetaan bukti listrik dan mekanik pasca-kegagalan (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan pemetaan bukti listrik dan mekanik pasca-kegagalan sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Kumpulkan log relay, tren MCSA, hasil IR/PI terakhir, foto kerusakan belitan, dan catatan bantalan.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada pemetaan bukti listrik dan mekanik pasca-kegagalan.</li>
    <li>Pencegahan kekeliruan: membuang komponen rusak ke tempat rongsokan sebelum difoto dan didokumentasikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis pemetaan bukti listrik dan mekanik pasca-kegagalan mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji analisis kegagalan motor dan penyelidikan akar masalah (rcfa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Kumpulkan log relay, tren MCSA, hasil IR/PI terakhir, foto kerusakan belitan, dan catatan bantalan.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan pemetaan bukti listrik dan mekanik pasca-kegagalan.</li>
    <li>Periksa anomali berulang sesuai ketentuan RCFA keandalan motor.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Integrasi seluruh bukti memisahkan apakah kerusakan berawal dari gangguan listrik, panas, atau masalah mekanik.</p>
  <p><em>Latihan:</em> Sebutkan empat data wajib yang dikumpulkan dalam 24 jam pertama setelah kegagalan motor kritis.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 17.A membatasi diri pada praktik pemetaan bukti listrik dan mekanik pasca-kegagalan (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung proses RCFA bersama Buku 24 dan Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membuang komponen rusak ke tempat rongsokan sebelum difoto dan didokumentasikan.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan pemetaan bukti listrik dan mekanik pasca-kegagalan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Panas berlebih merata: overload; satu fasa gosong: single-phasing; lilitan awal rusak: lonjakan tegangan.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan.</li>
    <li>Pencegahan kekeliruan: menyalahkan kualitas merek motor tanpa menyelidiki kondisi suplai listrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam analisis kegagalan motor dan penyelidikan akar masalah (rcfa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Panas berlebih merata: overload; satu fasa gosong: single-phasing; lilitan awal rusak: lonjakan tegangan.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan.</li>
    <li>Hitung parameter spektrum sesuai ketentuan RCFA keandalan motor.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pola visual belitan saat dibongkar menjadi bukti pamungkas untuk memvalidasi akar masalah listrik.</p>
  <p><em>Latihan:</em> Apa arti visual jika hanya satu kelompok fasa belitan yang hangus sementara dua fasa lain masih utuh?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17.B khusus mencakup terapan mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas disiplin bidang 04 KELISTRIKAN.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyalahkan kualitas merek motor tanpa menyelidiki kondisi suplai listrik.</p>

  <p><strong>Catatan:</strong> Simpan catatan mengenali pola kerusakan belitan akibat panas, lembap, atau lonjakan beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

  <details>
  <summary><h3>C. Memvalidasi akurasi diagnosis MCSA dari inspeksi rotor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis memvalidasi akurasi diagnosis mcsa dari inspeksi rotor sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan memvalidasi akurasi diagnosis mcsa dari inspeksi rotor sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Bandingkan jumlah dan posisi retak batang rotor aktual dengan estimasi keparahan sideband sebelumnya.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada memvalidasi akurasi diagnosis mcsa dari inspeksi rotor.</li>
    <li>Pencegahan kekeliruan: tidak pernah mengevaluasi kembali kesesuaian prediksi dengan kondisi bongkar fisik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi memvalidasi akurasi diagnosis mcsa dari inspeksi rotor membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada analisis kegagalan motor dan penyelidikan akar masalah (rcfa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Bandingkan jumlah dan posisi retak batang rotor aktual dengan estimasi keparahan sideband sebelumnya.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan memvalidasi akurasi diagnosis mcsa dari inspeksi rotor.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan RCFA keandalan motor.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Hasil perbandingan ini mengkalibrasi ulang tingkat kepercayaan model evaluasi lokal di pabrik.</p>
  <p><em>Latihan:</em> Mengapa pencatatan jumlah batang patah aktual berguna bagi peningkatan analisis di masa depan?</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17.C dibatasi pada evaluasi memvalidasi akurasi diagnosis mcsa dari inspeksi rotor (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup umpan balik mutu Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari tidak pernah mengevaluasi kembali kesesuaian prediksi dengan kondisi bongkar fisik.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan memvalidasi akurasi diagnosis mcsa dari inspeksi rotor dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Menyusun tindakan korektif permanen untuk mencegah ulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil menyusun tindakan korektif permanen untuk mencegah ulang berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan menyusun tindakan korektif permanen untuk mencegah ulang sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Pisahkan tindakan sementara (ganti motor) dari tindakan akar masalah (perbaiki ventilasi/tegangan/pelumasan).</li>
    <li>Contoh perhitungan dan verifikasi hasil pada menyusun tindakan korektif permanen untuk mencegah ulang.</li>
    <li>Pencegahan kekeliruan: berhenti pada tindakan mengganti motor baru tanpa menghapus penyebab kerusakan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah menyusun tindakan korektif permanen untuk mencegah ulang dibakukan agar rekaman spektrum dan laporan analisis kegagalan motor dan penyelidikan akar masalah (rcfa) konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Pisahkan tindakan sementara (ganti motor) dari tindakan akar masalah (perbaiki ventilasi/tegangan/pelumasan).</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan menyusun tindakan korektif permanen untuk mencegah ulang.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan RCFA keandalan motor.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Rekomendasi RCFA harus memiliki penanggung jawab dan tenggat waktu yang dilacak di CMMS.</p>
  <p><em>Latihan:</em> Berikan satu contoh tindakan korektif permanen untuk kegagalan motor akibat debu lembap.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 17.D berada pada operasional menyusun tindakan korektif permanen untuk mencegah ulang (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat keandalan aset jangka panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari berhenti pada tindakan mengganti motor baru tanpa menghapus penyebab kerusakan.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah menyusun tindakan korektif permanen untuk mencegah ulang untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Berbagi pelajaran (lessons learned) antar tim pemeliharaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik berbagi pelajaran (lessons learned) antar tim pemeliharaan menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan berbagi pelajaran (lessons learned) antar tim pemeliharaan sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Terbitkan ringkasan 1 halaman berisi gejala awal, akar masalah, dan tanda peringatan dini untuk tim lain.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada berbagi pelajaran (lessons learned) antar tim pemeliharaan.</li>
    <li>Pencegahan kekeliruan: menyimpan hasil investigasi hanya di folder pribadi tanpa disebarkan ke tim terkait.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol berbagi pelajaran (lessons learned) antar tim pemeliharaan menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam analisis kegagalan motor dan penyelidikan akar masalah (rcfa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Terbitkan ringkasan 1 halaman berisi gejala awal, akar masalah, dan tanda peringatan dini untuk tim lain.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan berbagi pelajaran (lessons learned) antar tim pemeliharaan.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan RCFA keandalan motor.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Satu pelajaran dari kegagalan pompa di lini A dapat menyelamatkan lima motor identik di lini B.</p>
  <p><em>Latihan:</em> Sebutkan tiga bagian utama lembar pelajaran kegagalan motor agar mudah dipahami operator.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 17.E membahas berbagi pelajaran (lessons learned) antar tim pemeliharaan sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi budaya perbaikan berkelanjutan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpan hasil investigasi hanya di folder pribadi tanpa disebarkan ke tim terkait.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren berbagi pelajaran (lessons learned) antar tim pemeliharaan (ISO 20958:2013).</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 17 (Analisis Kegagalan Motor dan Penyelidikan Akar Masalah (RCFA)) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Diagnostik Motor dari MCC hingga Overhaul</h2></summary>

<p><em>Konteks bab:</em> Bab penutup menyatukan seluruh konsep dalam Buku 37 melalui tiga skenario pabrik dan panduan 90 hari memulai program.</p>

  <details>
  <summary><h3>A. Kasus 1: Motor pompa air pendingin 160 kW dengan sideband rotor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penguasaan praktis kasus 1: motor pompa air pendingin 160 kw dengan sideband rotor sesuai pedoman ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan kasus 1: motor pompa air pendingin 160 kw dengan sideband rotor sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Data: 4 kutub, 50 Hz, <em>n</em><sub>r</sub> = 1.473 RPM (<em>s</em> = 0,018), sideband di 48,2 Hz dan 51,8 Hz pada &minus;43 dB.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada kasus 1: motor pompa air pendingin 160 kw dengan sideband rotor.</li>
    <li>Pencegahan kekeliruan: menunda pemeriksaan hingga motor tidak sanggup start saat puncak produksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kasus 1: motor pompa air pendingin 160 kw dengan sideband rotor membedakan nilai nominal, terukur, serta terkoreksi sesuai ISO 20958:2013 pada studi kasus terpadu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Data: 4 kutub, 50 Hz, <em>n</em><sub>r</sub> = 1.473 RPM (<em>s</em> = 0,018), sideband di 48,2 Hz dan 51,8 Hz pada &minus;43 dB.</p>
  <ul>
    <li>Catat data pelat nama motor pada bahasan kasus 1: motor pompa air pendingin 160 kw dengan sideband rotor.</li>
    <li>Uji kestabilan sinyal rekaman sesuai ketentuan IEEE 43-2013.</li>
    <li>Tarik kesimpulan tren sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Uji dua beban memastikan puncak bergeser mengikuti slip; overhaul saat shutdown menemukan 2 batang rotor retak sebelum merusak stator.</p>
  <p><em>Latihan:</em> Hitung ulang letak sideband bila beban turun sehingga kecepatan naik menjadi 1.482 RPM.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18.A dibatasi pada evaluasi kasus 1: motor pompa air pendingin 160 kw dengan sideband rotor (ISO 20958:2013); proteksi relay rinci merujuk bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3, Bab 5, Bab 14, dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menunda pemeriksaan hingga motor tidak sanggup start saat puncak produksi.</p>

  <p><strong>Catatan:</strong> Pastikan pembandingan kasus 1: motor pompa air pendingin 160 kw dengan sideband rotor dilakukan terhadap data baseline setara (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>B. Kasus 2: Motor blower dengan PI rendah pasca-musim hujan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah kemampuan memverifikasi hasil kasus 2: motor blower dengan pi rendah pasca-musim hujan berdasarkan ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan kasus 2: motor blower dengan pi rendah pasca-musim hujan sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Data: kelas F, 380 V, IR<sub>1</sub> = 85 M&Omega;, IR<sub>10</sub> = 110 M&Omega;, PI = 1,29 pada 28 &deg;C.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada kasus 2: motor blower dengan pi rendah pasca-musim hujan.</li>
    <li>Pencegahan kekeliruan: memaksa menyalakan motor lembap hingga terjadi hubung singkat fasa ke tanah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah kasus 2: motor blower dengan pi rendah pasca-musim hujan dibakukan agar rekaman spektrum dan laporan studi kasus terpadu konsisten menurut ISO 20958:2013.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Data: kelas F, 380 V, IR<sub>1</sub> = 85 M&Omega;, IR<sub>10</sub> = 110 M&Omega;, PI = 1,29 pada 28 &deg;C.</p>
  <ul>
    <li>Pastikan instrumen terkalibrasi pada bahasan kasus 2: motor blower dengan pi rendah pasca-musim hujan.</li>
    <li>Terapkan rumus koreksi sesuai ketentuan IEEE 43-2013.</li>
    <li>Konfirmasi lintas metode sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sesuai IEEE 43-2013, motor ditahan dan dikeringkan dalam oven terkendali hingga IR terkoreksi 40 &deg;C melampaui 100 M&Omega; dan PI = 2,4.</p>
  <p><em>Latihan:</em> Hitung nilai PI awal dan jelaskan mengapa motor tidak boleh langsung diuji tegangan tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 18.B berada pada operasional kasus 2: motor blower dengan pi rendah pasca-musim hujan (ISO 20958:2013); analisis getaran penuh ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 10 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memaksa menyalakan motor lembap hingga terjadi hubung singkat fasa ke tanah.</p>

  <p><strong>Catatan:</strong> Arsipkan bukti mentah kasus 2: motor blower dengan pi rendah pasca-musim hujan untuk kebutuhan audit mutu tahunan (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>C. Kasus 3: Kolaborasi MCSA dan vibrasi pada motor VFD 90 kW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus utama berada pada penerapan diagnostik kasus 3: kolaborasi mcsa dan vibrasi pada motor vfd 90 kw menurut ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan kasus 3: kolaborasi mcsa dan vibrasi pada motor vfd 90 kw sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Data: bunyi mendengung dan arus tak seimbang 4%; spektrum vibrasi normal rendah.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada kasus 3: kolaborasi mcsa dan vibrasi pada motor vfd 90 kw.</li>
    <li>Pencegahan kekeliruan: membongkar bantalan dan rotor ketika sumber anomali berada di suplai listrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi simbol kasus 3: kolaborasi mcsa dan vibrasi pada motor vfd 90 kw menegaskan pembedaan besaran online dan offline (ISO 20958:2013) dalam studi kasus terpadu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Data: bunyi mendengung dan arus tak seimbang 4%; spektrum vibrasi normal rendah.</p>
  <ul>
    <li>Pilih titik ukur konsisten pada bahasan kasus 3: kolaborasi mcsa dan vibrasi pada motor vfd 90 kw.</li>
    <li>Evaluasi margin peringatan sesuai ketentuan IEEE 43-2013.</li>
    <li>Dokumentasikan temuan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemeriksaan tegangan fasa dan kualitas daya menunjukkan masalah di sambungan inverter, bukan pada rotor atau bantalan.</p>
  <p><em>Latihan:</em> Jelaskan penghematan biaya dari verifikasi listrik sebelum membongkar motor mekanik.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 18.C membahas kasus 3: kolaborasi mcsa dan vibrasi pada motor vfd 90 kw sebatas diagnostik kondisi (ISO 20958:2013), mengecualikan perancangan VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 8, Bab 12, dan integrasi Buku 33.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membongkar bantalan dan rotor ketika sumber anomali berada di suplai listrik.</p>

  <p><strong>Catatan:</strong> Perbarui prioritas pemantauan berdasarkan pergeseran tren kasus 3: kolaborasi mcsa dan vibrasi pada motor vfd 90 kw (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>D. Rencana 90 hari memulai program MCSA dan IR/PI pabrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bagian ini membekali teknisi mengenali penyimpangan rencana 90 hari memulai program mcsa dan ir/pi pabrik (ISO 20958:2013).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan rencana 90 hari memulai program mcsa dan ir/pi pabrik sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: Hari 1–30: inventaris motor kritis &amp; SOP; Hari 31–60: uji IR/PI &amp; baseline MCSA perdana; Hari 61–90: integrasi CMMS &amp; laporan awal.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada rencana 90 hari memulai program mcsa dan ir/pi pabrik.</li>
    <li>Pencegahan kekeliruan: langsung memantau ratusan motor kecil tanpa mengutamakan unit kritis terlebih dahulu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan teknis rencana 90 hari memulai program mcsa dan ir/pi pabrik mengikuti standar ISO 20958:2013 dan dipakai ulang di lembar uji studi kasus terpadu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): Hari 1–30: inventaris motor kritis &amp; SOP; Hari 31–60: uji IR/PI &amp; baseline MCSA perdana; Hari 61–90: integrasi CMMS &amp; laporan awal.</p>
  <ul>
    <li>Amati parameter lingkungan pada bahasan rencana 90 hari memulai program mcsa dan ir/pi pabrik.</li>
    <li>Periksa anomali berulang sesuai ketentuan IEEE 43-2013.</li>
    <li>Susun rekomendasi tindakan sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pendekatan bertahap dimulai dari 20–30 motor paling kritis agar hasil cepat terlihat dan terkelola.</p>
  <p><em>Latihan:</em> Modifikasi tahapan 90 hari pertama bila sebagian besar motor pabrik tidak memiliki data jumlah batang rotor.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 18.D membatasi diri pada praktik rencana 90 hari memulai program mcsa dan ir/pi pabrik (ISO 20958:2013), di luar teori elektromagnetik murni.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan praktis implementasi seluruh Buku 37.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari langsung memantau ratusan motor kecil tanpa mengutamakan unit kritis terlebih dahulu.</p>

  <p><strong>Catatan:</strong> Sertakan verifikasi keselamatan saat meneruskan temuan rencana 90 hari memulai program mcsa dan ir/pi pabrik (ISO 20958:2013).</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa kesiapan audit mutu tahunan program</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep daftar periksa kesiapan audit mutu tahunan program secara sah merujuk ISO 20958:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep terapan daftar periksa kesiapan audit mutu tahunan program sesuai ISO 20958:2013.</li>
    <li>Persamaan atau tolok ukur inti: 10 butir kunci: SOP, K3 MCC, kalibrasi CT/megger, arsip spektrum mentah, koreksi suhu 40 &deg;C, KPI CMMS, ROI.</li>
    <li>Contoh perhitungan dan verifikasi hasil pada daftar periksa kesiapan audit mutu tahunan program.</li>
    <li>Pencegahan kekeliruan: mengabaikan audit arsip hingga terjadi kegagalan motor kritis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran daftar periksa kesiapan audit mutu tahunan program menggunakan satuan SI (Hz, A, V, RPM, dB, M&Omega;, &deg;C) mengacu ISO 20958:2013 dalam studi kasus terpadu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan kerja (ISO 20958:2013): 10 butir kunci: SOP, K3 MCC, kalibrasi CT/megger, arsip spektrum mentah, koreksi suhu 40 &deg;C, KPI CMMS, ROI.</p>
  <ul>
    <li>Verifikasi izin dan kondisi beban pada bahasan daftar periksa kesiapan audit mutu tahunan program.</li>
    <li>Hitung parameter spektrum sesuai ketentuan IEEE 43-2013.</li>
    <li>Cocokkan terhadap ambang standar sebelum menerbitkan tiket kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Tinjauan berkala memastikan konsistensi teknis sesuai ISO 20958:2013 dan IEEE 43-2013.</p>
  <p><em>Latihan:</em> Tambahkan dua butir khusus untuk fasilitas yang mengoperasikan banyak motor tegangan menengah 6 kV.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18.E khusus mencakup terapan daftar periksa kesiapan audit mutu tahunan program untuk PdM motor (ISO 20958:2013), bukan desain belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian manajemen mutu Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan audit arsip hingga terjadi kegagalan motor kritis.</p>

  <p><strong>Catatan:</strong> Simpan catatan daftar periksa kesiapan audit mutu tahunan program beserta kondisi beban dan pelat nama merujuk ISO 20958:2013.</p>

  </details>

<p><strong>Catatan:</strong> Penyelesaian Bab 18 (Studi Kasus Terpadu: Diagnostik Motor dari MCC hingga Overhaul) mengacu pada ISO 20958:2013 sebagai dasar menuju bab selanjutnya.</p>

</details>
