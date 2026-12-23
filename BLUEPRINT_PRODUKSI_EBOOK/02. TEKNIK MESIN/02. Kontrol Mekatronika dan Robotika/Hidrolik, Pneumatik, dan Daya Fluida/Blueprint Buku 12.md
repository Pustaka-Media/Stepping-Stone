<h1>Aman dan Andal: ISO 4413/4414, Energi Tersimpan, dan Troubleshooting</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok Hidrolik, Pneumatik, dan Daya Fluida | Blueprint Buku 12 | Cakupan 20 bab, 102 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Keselamatan sistem daya fluida menurut ISO 4413:2010 (hidrolik) dan ISO 4414:2010 (pneumatik): energi tersimpan (akumulator/receiver), depressurize dan lockout/tagout (LOTO) ke ISO 14118:2017, kegagalan komponen (hose burst), kebisingan, dan ergonomi; pemeriksaan pra-start-up (level, temperatur, kebocoran, clogging); troubleshooting terstruktur: gejala → penyebab (tekanan hilang, kecepatan turun, panas berlebih, noise, kebocoran) → tindakan; preventive maintenance; commissioning dan serah terima. Pengantar keselamatan ISO 4413:2010/ISO 4414:2010 pada tingkat pengantar ada di Buku 01 (Kontrol Mekatronika dan Robotika); di sini penerapan dan rinciannya. TIDAK membahas pengembangan prosedur LOTO lengkap (milik rumpun K3 dan Ergonomi Industri di Rekayasa Terapan dan Keandalan), tidak membahas manajemen pemeliharaan aset lengkap dan RCM (milik rumpun Manajemen Perawatan dan RCM di Rekayasa Terapan dan Keandalan), dan tidak membahas analisis kegagalan dan FMEA (milik rumpun Analisis Kegagalan Mesin dan FMEA di Rekayasa Terapan dan Keandalan).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>ISO 4413:2010. <em>Hydraulic fluid power — General rules and safety requirements for systems and their components</em>. Geneva: ISO.</li>
<li>ISO 4414:2010. <em>Pneumatic fluid power — General rules and safety requirements for systems and their components</em>. Geneva: ISO.</li>
<li>ISO 14118:2017. <em>Safety of machinery — Prevention of unexpected start-up</em>. Geneva: ISO.</li>
<li>ISO 4406:2021. <em>Hydraulic fluid power — Fluids — Method for coding the level of contamination by solid particles</em>. Geneva: ISO.</li>
<li>ISO 8573-1:2010. <em>Compressed air — Part 1: Contaminants and purity classes</em>. Geneva: ISO.</li>
<li>Esposito, A. (2014). <em>Fluid Power with Applications</em> (Ed. 7). Harlow: Pearson Education.</li>
<li>Parr, A. (2011). <em>Hydraulics and Pneumatics: A Technician's and Engineer's Guide</em> (Ed. 3). Oxford: Butterworth-Heinemann.</li>
</ul>

<h2>Daftar Bab Buku 12</h2>

<details>
<summary><h2>Bab 1: Kerangka Keselamatan Daya Fluida ISO 4413 dan ISO 4414</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan prinsip keselamatan wajib pada sistem hidrolik (ISO 4413:2010) dan pneumatik (ISO 4414:2010) di lingkungan industri.</p>
  <details>
  <summary><h3>A. Ruang Lingkup dan Perbedaan ISO 4413:2010 vs ISO 4414:2010</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan fokus bahaya utama antara sistem hidrolik bertekanan tinggi dan sistem pneumatik kompresibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fokus bahaya utama antara sistem hidrolik bertekanan tinggi dan sistem pneumatik kompresibel.</p>
  <h4>Poin bahasan</h4><p>ISO 4413:2010 menetapkan aturan umum dan syarat keselamatan bagi mesin yang memakai daya hidrolik, termasuk bahaya semburan cairan bertekanan tinggi dan panas oli. ISO 4414:2010 mengatur sistem pneumatik dengan penekanan pada ekspansi energi udara tersimpan dan kebisingan buang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua standar berlaku sebagai standar keselamatan tipe B2/C untuk perancangan, perakitan, dan modifikasi sistem daya fluida (ISO 4413:2010; ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokus bahaya: Hidrolik = injeksi kulit &amp; kebakaran oli; Pneumatik = gerak cambuk selang &amp; ekspansi gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin press hibrida yang memakai unit daya 180 bar dan penjepit udara 6 bar wajib diaudit terhadap ISO 4413:2010 untuk sisi oli serta ISO 4414:2010 untuk sisi udara. Latihan: sebutkan dua bahaya spesifik yang tidak ada pada pneumatik tetapi kritis pada hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penerapan operasional dan rincian standar; pengantar awal ada di Buku 01.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan seluruh pembahasan keselamatan Bab 2 hingga Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu daftar periksa hidrolik sudah otomatis memenuhi seluruh klausul keselamatan pneumatik.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Pencegahan Risiko Melalui Desain (Three-Step Method)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan hierarki mitigasi bahaya: desain inheren aman, pelindung teknis, dan informasi penggunaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hierarki mitigasi bahaya: desain inheren aman, pelindung teknis, dan informasi penggunaan.</p>
  <h4>Poin bahasan</h4><p>Standar keselamatan menuntut risiko dihilangkan sejak pemilihan komponen (misalnya memilih selang berating tekanan cukup dan membatasi tekanan relief). Jika bahaya belum hilang, tambahkan pelindung fisik dan katup isolasi, baru terakhir label peringatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode tiga langkah ISO 12100 dirujuk langsung oleh klausul persyaratan keselamatan ISO 4413:2010 dan ISO 4414:2010 (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan prioritas: 1. Desain inheren aman → 2. Safeguard teknis → 3. Informasi/label/SOP.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempelkan stiker &#x27;Awas Selang Panas&#x27; saja tidak cukup bila selang bertekanan 200 bar bisa dipasang di dekat wajah operator; solusi utama adalah memindahkan rute atau memasang sleeve pelindung. Latihan: berikan contoh penerapan ketiga langkah untuk risiko ledakan tangki akumulator.</p>
  <h4>Batas Cakupan</h4><p>Penerapan praktis tingkat rekayasa daya fluida; penilaian risiko formal pabrik dibahas di K3.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan komponen pengaman pada Bab 3 hingga Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke langkah ketiga (stiker peringatan) tanpa mencoba perlindungan teknis.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya Injeksi Fluida Hidrolik Bertekanan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis cedera serius akibat semburan oli dari lubang pin-hole pada tekanan di atas 70 bar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis cedera serius akibat semburan oli dari lubang pin-hole pada tekanan di atas 70 bar.</p>
  <h4>Poin bahasan</h4><p>Semburan fluida hidrolik halus dari selang retak dapat menembus kulit manusia tanpa terlihat seperti luka besar. Oli mineral beracun di dalam jaringan tubuh memicu kerusakan jaringan cepat dan tergolong keadaan darurat medis.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran bocor bertekanan tinggi dapat menembus pelindung kulit normal pada tekanan mulai sekitar 7 bar untuk jarum tajam dan 70 bar untuk retakan selang (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan inspeksi mutlak: dilarang keras meraba selang bertekanan dengan tangan kosong; gunakan karton atau kayu.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi yang menggeser potongan karton sepanjang sambungan bertekanan 160 bar akan melihat noda oli seketika apabila terdapat lubang pin-hole mikro. Latihan: tindakan medis apa yang wajib dilakukan jika terkena dugaan injeksi oli hidrolik?</p>
  <h4>Batas Cakupan</h4><p>Mitigasi bahaya teknis dan operasional; tindakan klinis medis dirujuk ke tenaga dokter.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kewajiban sleeve pelindung hose burst pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai sarung tangan kulit biasa sambil meraba sambungan hidrolik aktif untuk mencari titik rembes.</p>
  </details>
  <details>
  <summary><h3>D. Risiko Gerak Tak Terduga Saat Kegagalan Suplai Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi skenario berbahaya ketika listrik padam, selang pecah, atau tekanan turun mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi skenario berbahaya ketika listrik padam, selang pecah, atau tekanan turun mendadak.</p>
  <h4>Poin bahasan</h4><p>Ketika pasokan listrik atau tekanan udara terputus tiba-tiba, beban vertikal dapat jatuh karena gravitasi sementara katup bistabil dapat menahan energi sisa di sisi lain. Perancangan wajib menentukan kondisi aman (fail-safe state) setiap aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4413:2010 dan ISO 4414:2010 mewajibkan hilangnya atau pulihnya energi tidak menimbulkan bahaya gerak tak terkendali (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis wajib: periksa perilaku setiap silinder pada 3 kejadian: daya putus, tekanan turun, dan daya pulih.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder angkat cetakan vertikal 250 kg dilengkapi pilot-operated check valve atau rem mekanis sehingga cetakan tidak meluncur turun saat listrik pabrik padam. Latihan: sebutkan dampak bahaya bila katup 5/2 monostabil dipakai tanpa analisis posisi aman saat listrik mati.</p>
  <h4>Batas Cakupan</h4><p>Analisis fungsional komponen pengaman dasar; perhitungan SIL/PL ISO 13849-1:2023 ada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke manajemen energi tersimpan di Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap memutus MCB utama selalu menghentikan seluruh potensi gerak mesin daya fluida.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Teknis Wajib untuk Kepatuhan Standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun kelengkapan diagram skematik, pelabelan batas tekanan, dan instruksi perawatan sesuai standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kelengkapan diagram skematik, pelabelan batas tekanan, dan instruksi perawatan sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Setiap unit daya fluida wajib memiliki diagram sirkuit lengkap yang diperbarui sesuai instalasi fisik (as-built), daftar komponen bersertifikat, penandaan titik isolasi energi, dan batas tekanan operasi maksimum pada pelat nama mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4413:2010 dan ISO 4414:2010 mensyaratkan penandaan permanen untuk nilai tekanan maksimum dan arah putar pompa (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi label wajib unit daya: Tekanan kerja nominal, Tekanan relief maks, Jenis fluida/viskositas, Tahun uji bejana.</p>
  <h4>Contoh &amp; latihan</h4><p>Penandaan &#x27;MAX 180 BAR — ISO VG 46&#x27; yang dicetak tahan minyak mencegah teknisi mengisi oli roda gigi kental yang bisa merusak pompa piston. Latihan: sebutkan tiga risiko bila pelat batas tekanan tangki udara hilang.</p>
  <h4>Batas Cakupan</h4><p>Standar administrasi teknis unit mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat pemeriksaan pada tahap commissioning Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan unit mesin impor tanpa terjemahan instruksi isolasi energi dan skema terbaru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Identifikasi dan Pengelolaan Energi Tersimpan (Stored Energy)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan sumber energi tersembunyi pada akumulator hidrolik, tangki receiver udara, dan beban mekanis terangkat.</p>
  <details>
  <summary><h3>A. Jenis Energi Tersimpan pada Sistem Daya Fluida</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan seluruh lokasi tempat energi potensial tetap tersisa walaupun motor pompa dan kompresor sudah mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan seluruh lokasi tempat energi potensial tetap tersisa walaupun motor pompa dan kompresor sudah mati.</p>
  <h4>Poin bahasan</h4><p>Energi tersimpan tidak hanya berada di akumulator hidrolik dan tangki receiver udara. Energi juga tersimpan dalam bentuk gas bertekanan di pipa cabang, beban gravitasi menggantung, pegas tertekan, dan volume terperangkap di belakang check valve.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi potensial gas terkompresi dalam tangki V pada tekanan absolut p_1 mengikuti pendekatan ekspansi isotermal (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_gas = p_1 · V · ln(p_1 / p_0) dengan p_1, p_0 dalam Pa absolut dan V dalam m^3.</p>
  <h4>Contoh &amp; latihan</h4><p>Receiver udara 0,1 m^3 pada 7 bar absolut (700 kPa) menyimpan energi sekitar 700e3 x 0,1 x ln(7) ≈ 136 kJ — setara energi peluru kaliber besar. Latihan: hitung energi tersimpan bila volume tangki diperbesar menjadi 0,25 m^3.</p>
  <h4>Batas Cakupan</h4><p>Kuantifikasi bahaya dasar energi tersimpan; perhitungan desain bejana tekan ASME berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dasar kewajiban depressurize pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira mematikan sakelar listrik kompresor langsung membuat tekanan di tangki receiver turun ke nol.</p>
  </details>
  <details>
  <summary><h3>B. Akumulator Hidrolik: Risiko Pengosongan dan Pre-Charge Gas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan bahaya spesifik akumulator bladder/piston berisi gas nitrogen dan prosedur pengosongan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya spesifik akumulator bladder/piston berisi gas nitrogen dan prosedur pengosongan aman.</p>
  <h4>Poin bahasan</h4><p>Akumulator hidrolik menyimpan oli bertekanan tinggi menggunakan bantalan gas nitrogen. Bila saluran pembuang (bleed valve) tidak dibuka setelah pompa mati, akumulator tetap siap melontarkan aliran oli berbahaya meskipun unit daya tidak berdengung.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4413:2010 mewajibkan alat pelepas tekanan otomatis atau manual yang aman serta penandaan &#x27;Hanya isi Nitrogen&#x27; pada akumulator (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan mutlak: dilarang mengisi akumulator dengan udara terkompresi atau oksigen (risiko ledakan diesel).</p>
  <h4>Contoh &amp; latihan</h4><p>Mencampur oksigen murni atau udara bertekanan dengan kabut oli hidrolik di dalam akumulator dapat memicu ledakan spontan saat tekanan naik cepat. Latihan: sebutkan mengapa katup pembuang akumulator harus dicek lewat manometer lokal sebelum membongkar selang.</p>
  <h4>Batas Cakupan</h4><p>Keselamatan operasional akumulator; pemilihan ukuran kapasitas akumulator ada di buku hidrolik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan syarat isolasi LOTO pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membongkar fitting akumulator saat jarum manometer masih menunjukkan tekanan sisa 40 bar.</p>
  </details>
  <details>
  <summary><h3>C. Receiver Udara dan Ekspansi Gas Saat Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali bahaya pecahnya tangki udara akibat korosi dalam dan katup pengaman (safety relief) macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahaya pecahnya tangki udara akibat korosi dalam dan katup pengaman (safety relief) macet.</p>
  <h4>Poin bahasan</h4><p>Kondensat air di dasar tangki receiver memicu korosi dinding baja dari dalam yang tidak terlihat mata. Selain itu, bila safety relief valve macet tertutup karena karat, kenaikan tekanan berlebih dapat menyebabkan tangki meledak hebat.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4414:2010 mensyaratkan relief valve pengaman bersegel dengan kapasitas buang melebihi aliran maksimum kompresor (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan rutin: tarik tuas uji relief valve berkala dan pastikan drain kondensat otomatis aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki 500 L bertekanan 8 bar yang kehilangan 2 mm ketebalan dinding akibat karat bawah berisiko gagal getas saat uji beban puncak. Latihan: sebutkan dua tanda awal adanya korosi internal parah pada tangki udara.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan keselamatan operasional receiver; uji hidrostatik resmi dilakukan inspektur berlisensi.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan perawatan drainase pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mematikan katup drainase otomatis karena berisiko bising tanpa menggantinya dengan jadwal kuras harian.</p>
  </details>
  <details>
  <summary><h3>D. Beban Gravitasi dan Energi Pegas pada Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengamankan beban angkat vertikal dan silinder berpegas kuat agar tidak jatuh atau memantul saat tekanan dibuang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamankan beban angkat vertikal dan silinder berpegas kuat agar tidak jatuh atau memantul saat tekanan dibuang.</p>
  <h4>Poin bahasan</h4><p>Sebelum melepas selang silinder vertikal atau membuka cetakan berat, beban wajib diturunkan ke landasan bawah atau ditopang menggunakan balok pengaman mekanis (safety block/pin). Energi pegas silinder kerja tunggal juga harus dibebaskan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penopang mekanis fisik menahan beban gravitasi secara independen dari integritas seal atau katup (ISO 4413:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman: Turunkan beban ke posisi energi terendah → Pasang pin/balok pengaman → Baru buang tekanan fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengganti seal silinder tekan atas bermassa 800 kg, teknisi memasang dua balok baja berkapasitas beban 2 ton di bawah meja press sebelum melepas selang. Latihan: mengapa membuang tekanan dulu sebelum mengganjal beban sangat berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Mitigasi bahaya gravitasi saat perawatan mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian tak terpisahkan dari prosedur LOTO Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Bekerja di bawah lengan hidrolik yang hanya ditahan oleh tekanan oli di dalam selang.</p>
  </details>
  <details>
  <summary><h3>E. Volume Fluida Terperangkap di Belakang Katup Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mendeteksi kantong tekanan sisa di antara katup 5/3 closed center, check valve, dan silinder kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kantong tekanan sisa di antara katup 5/3 closed center, check valve, dan silinder kerja.</p>
  <h4>Poin bahasan</h4><p>Membuang tekanan di manifold sumber tidak selalu mengosongkan udara atau oli di antara port katup tertutup dan silinder. Kantong fluida terperangkap inilah yang paling sering menyemburkan oli ke wajah teknisi saat fitting mulai diputar kendur.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi energi nol wajib dilakukan melalui pembacaan manometer lokal tepat di cabang yang akan dibuka (ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teknik buka fitting aman: tutupi mur dengan kain tebal, kendurkan setengah putaran perlahan untuk memeriksa desis sisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unit press yang memakai PO check valve, jalur sumber sudah 0 bar tetapi sisi belakang silinder masih menyimpan 120 bar oli. Latihan: sebutkan dua cara memastikan sisi terkunci benar-benar kosong sebelum dibongkar.</p>
  <h4>Batas Cakupan</h4><p>Keselamatan pembongkaran komponen harian.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti sifat PO check dan closed center dari Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung melepas baut flange selang tanpa memeriksa keberadaan pilot check valve di antara katup dan silinder.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Depressurize, Pencegahan Start-Up (ISO 14118:2017), dan LOTO</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci langkah pengosongan tekanan aman serta penerapan isolasi energi dan penguncian sesuai ISO 14118:2017.</p>
  <details>
  <summary><h3>A. Prinsip Pencegahan Start-Up Tak Terduga (ISO 14118:2017)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami standar internasional penghentian dan isolasi mesin agar tidak aktif kembali selama perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami standar internasional penghentian dan isolasi mesin agar tidak aktif kembali selama perawatan.</p>
  <h4>Poin bahasan</h4><p>ISO 14118:2017 menjelaskan langkah teknis dan manajerial guna mencegah mesin menyala secara tidak sengaja saat teknisi berada di zona bahaya. Pemutusan daya hanya aman apabila diikuti pembuangan energi sisa dan penguncian fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar EN ISO 14118:2018 (adopsi identik ISO 14118:2017) berlaku untuk mencegah start-up tak terduga dari listrik, hidrolik, maupun pneumatik (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga syarat utama ISO 14118:2017: 1. Isolasi suplai; 2. Disipasi energi sisa; 3. Penguncian/pengamanan agar tak dapat diaktifkan kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup isolasi bola (ball valve) tipe lockable 3/2 di hulu FRL memenuhi syarat isolasi sekaligus pembuangan udara sisa ke atmosfer. Latihan: mengapa katup 2/2 biasa tidak memenuhi syarat penuh ISO 14118:2017 untuk pneumatik?</p>
  <h4>Batas Cakupan</h4><p>Penerapan prinsip isolasi tingkat daya fluida; pengembangan SOP LOTO perusahaan lengkap ada di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti identifikasi energi tersimpan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Hanya menekan tombol Stop atau E-stop saat akan memasukkan tangan ke dalam cetakan mesin.</p>
  </details>
  <details>
  <summary><h3>B. Urutan 6 Langkah Penguncian dan Pengosongan Energi (LOTO)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melaksanakan urutan baku isolasi, penguncian, pembuangan tekanan, dan verifikasi energi nol sebelum kerja servis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan urutan baku isolasi, penguncian, pembuangan tekanan, dan verifikasi energi nol sebelum kerja servis.</p>
  <h4>Poin bahasan</h4><p>Prosedur LOTO daya fluida berjalan konsisten: beri tahu operator, matikan mesin normal, isolasi sumber listrik dan fluida, pasang gembok dan label pribadi, buang seluruh energi tersimpan, lalu coba start ulang untuk memverifikasi kondisi nol energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi energi nol (Try-out / Zero Energy State) memastikan tidak ada katup yang bocor atau sumber kedua tersembunyi (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan 6 langkah: Notify → Shutdown → Isolate → Lock &amp; Tag → Depressurize/Block → Verify (0 bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah gembok dipasang pada ball valve 3/2 dan MCB pompa, teknisi menunggu jarum manometer turun ke 0 bar dan mencoba menekan tombol Start untuk memastikan mesin tidak bereaksi. Latihan: apa yang harus dilakukan bila tekanan tetap tidak turun ke 0 bar saat katup isolasi ditutup?</p>
  <h4>Batas Cakupan</h4><p>Penerapan langsung di lantai perawatan daya fluida.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak sebelum semua pekerjaan troubleshooting Bab 11–15.</p>
  <h4>Kesalahan umum</h4><p>Meminjamkan kunci gembok LOTO pribadi kepada rekan kerja lain untuk &#x27;menghemat waktu&#x27;.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Katup Isolasi dan Pembuang Tekanan (Lockable Dump)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memasang ball valve 3/2 berkunci untuk pneumatik dan blok isolator akumulator untuk hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang ball valve 3/2 berkunci untuk pneumatik dan blok isolator akumulator untuk hidrolik.</p>
  <h4>Poin bahasan</h4><p>Katup isolasi pneumatik ideal berbentuk ball valve 3/2 dengan lubang gembok yang saat posisi OFF sekaligus membuang udara hilir lewat muffler buang. Di sisi hidrolik, blok isolasi otomatis atau manual membuka jalur oli dari akumulator ke tangki (tank).</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4414:2010 menuntut perangkat isolasi udara mudah dijangkau, jelas terlihat status buka-tutupnya, dan dapat dikunci posisi tertutup (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisi aman: handle tegak lurus pipa (OFF/Buang), dipasang gembok personal pada braket pengunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti keran gerbang lama yang tidak punya lubang gembok dengan ball valve 3/2 lockable memangkas waktu persiapan servis dari 10 menit menjadi 1 menit. Latihan: jelaskan perbedaan status handle terbuka dan tertutup pada valve isolasi standar.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan perangkat keras isolasi dasar.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan soft-start dan dump valve dari Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengunci tuas katup dalam posisi &#x27;ON&#x27; atau memakai rantai tipis yang mudah dilepas tanpa kunci.</p>
  </details>
  <details>
  <summary><h3>D. Pembuangan Sisa Energi Terkendali pada Sistem Tekanan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatur laju depressurize agar tidak menimbulkan semburan udara bising, embun beku, atau lonjakan balik tangki oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur laju depressurize agar tidak menimbulkan semburan udara bising, embun beku, atau lonjakan balik tangki oli.</p>
  <h4>Poin bahasan</h4><p>Membuang tekanan tangki besar sekaligus lewat katup kecil berkecepatan penuh dapat memicu suara di atas 105 dB(A), hentakan selang, serta mendinginkan seal secara ekstrem. Gunakan needle valve atau muffler berkapasitas besar saat pengosongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengosongan bertahap menurunkan risiko kejut mekanis dan paparan kebisingan impulsif (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buka katup bleed perlahan hingga aliran teratur; pastikan ujung buang mengarah menjauh dari wajah dan tubuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengosongkan akumulator 10 L dari 180 bar ke tangki, katup jarum dibuka sekitar seperempat putaran sambil mengamati jarum manometer turun stabil dalam 20 s. Latihan: mengapa oli tangki dapat meluap bila akumulator besar dikosongkan ke tangki yang sudah penuh?</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan pembuangan lokal.</p>
  <h4>Keterkaitan</h4><p>Melindungi operator saat inspeksi dan servis rutin.</p>
  <h4>Kesalahan umum</h4><p>Membuka baut sumbat ujung pipa sebagai cara darurat untuk membuang tekanan terperangkap.</p>
  </details>
  <details>
  <summary><h3>E. Pelepasan LOTO dan Pengisian Ulang Bertahap yang Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan area kerja bersih dari peralatan dan personel sebelum melepas gembok dan mengembalikan tekanan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan area kerja bersih dari peralatan dan personel sebelum melepas gembok dan mengembalikan tekanan kerja.</p>
  <h4>Poin bahasan</h4><p>Sebelum melepas gembok, periksa semua pelindung mesin sudah terpasang kembali, tidak ada kunci inggris tertinggal di jalur silinder, dan seluruh teknisi sudah keluar dari zona bahaya. Pengisian udara atau oli dimulai secara perlahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Restorasi energi bertahap memakai soft-start valve pneumatik atau relief minimum hidrolik mencegah benturan awal (ISO 4413:2010; ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan rilis: Cek area &amp; alat → Pasang guard → Lepas gembok pribadi → Buka katup perlahan → Pantau tekanan &amp; bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika sistem hidrolik baru diisi kembali setelah penggantian selang, pompa dijalankan tanpa beban (relief rendah) untuk membuang udara terjebak sebelum tekanan kerja 150 bar dipasang penuh. Latihan: mengapa masing-masing teknisi wajib memasang dan melepas gemboknya sendiri pada kerja tim?</p>
  <h4>Batas Cakupan</h4><p>Prosedur penutupan isolasi dasar.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan pra-start-up Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuka penuh katup udara 7 bar tanpa memeriksa apakah silinder masih dalam kondisi tertahan balok pengaman.</p>
  </details>
  <details>
  <summary><h3>F. Penanganan Kunci Kelompok (Group Lockout) untuk Perawatan Tim</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatur pengamanan energi fluida ketika beberapa teknisi dari divisi berbeda bekerja bersama pada satu mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur pengamanan energi fluida ketika beberapa teknisi dari divisi berbeda bekerja bersama pada satu mesin.</p>
  <h4>Poin bahasan</h4><p>Ketika tim mekanik, listrik, dan hidrolik bekerja serentak pada satu unit press besar, setiap personel tetap wajib memasang gembok pribadinya. Semua kunci gembok titik isolasi utama disimpan dalam satu kotak terkunci bersama (group lockbox).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip satu orang satu gembok menjamin energi tidak dapat dipulihkan sebelum seluruh personel selesai (ISO 14118:2017; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur group lockout: Isolasi utama dikunci → Kunci dimasukkan ke lockbox → Tiap teknisi memasang gembok pribadi di lockbox.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat teknisi hidrolik selesai terlebih dahulu dan melepas gemboknya, katup isolasi tetap terkunci aman karena gembok teknisi listrik masih menempel di kotak bersama. Latihan: mengapa prosedur ini tidak boleh digantikan oleh satu mandor saja yang memegang gembok?</p>
  <h4>Batas Cakupan</h4><p>Koordinasi teknis dasar tim servis; SOP K3 group lockout perusahaan lengkap ada di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur 6 langkah LOTO pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menitipkan kunci gembok kepada rekan kerja yang masih di dalam area mesin saat waktu istirahat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kegagalan Komponen: Hose Burst, Whipping, dan Pencegahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyebab kegagalan fatal selang fleksibel, efek cambuk selang lepas, serta cara pencegahannya.</p>
  <details>
  <summary><h3>A. Analisis Penyebab Utama Pecahnya Selang (Hose Burst)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali akar penyebab kerusakan selang seperti abrasi gesek, radius tekuk sempit, panas berlebih, dan penuaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali akar penyebab kerusakan selang seperti abrasi gesek, radius tekuk sempit, panas berlebih, dan penuaan.</p>
  <h4>Poin bahasan</h4><p>Mayoritas kegagalan selang bukan akibat cacat pabrik melainkan pemasangan yang salah: selang bergesekan dengan tepi tajam rangka mesin, terpelintir saat dikencangkan, ditekuk melebihi radius minimum, atau melebihi batas temperatur fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar instalasi ISO 4413:2010 melarang selang terpelintir (torsional twist) saat diberi tekanan kerja (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan umur pakai umum: periksa berkala setiap 6 bulan; pertimbangkan ganti preventif tiap 4–6 tahun pada aplikasi berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Selang hidrolik bertekuk tajam di dekat ferrule cepat mengalami kelelahan kawat baja penguat (wire braid) sehingga pecah tepat 2 cm dari sambungan. Latihan: sebutkan dampak membiarkan selang tekanan tinggi terus bergesekan dengan pelat baja bergetar.</p>
  <h4>Batas Cakupan</h4><p>Inspeksi dan pencegahan kegagalan mekanis selang.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan bahaya injeksi Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengecat seluruh bodi selang karet yang menutupi retakan halus dan menghilangkan informasi rating tekanan.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya Selang Mencambuk (Hose Whipping) dan Whip-Check</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengamankan sambungan selang udara dan oli besar agar tidak melesat liar saat fitting terlepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamankan sambungan selang udara dan oli besar agar tidak melesat liar saat fitting terlepas.</p>
  <h4>Poin bahasan</h4><p>Ketika selang bertekanan terlepas dari sambungan, gaya reaksi semburan fluida mendorong ujung selang bergerak liar berkecepatan sangat tinggi (efek cambuk) yang sanggup mematahkan tulang atau memecahkan kaca.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya reaksi semburan awal mendekati F_reaksi ≈ p · A_selang (untuk aliran bebas bisa melampaui gaya statis; Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada selang ID 25 mm bertekanan 7 bar, gaya dorong ujung lepas mencapai sekitar 344 N dan berayun tak terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Selang udara utama berdiameter 1 inci antar manifold wajib dipasang kabel penahan whip-check baja atau rantai pengaman yang ditambatkan ke rangka kokoh. Latihan: sebutkan bahaya whip-check yang dipasang kendur melampaui panjang selang.</p>
  <h4>Batas Cakupan</h4><p>Mitigasi mekanis sambungan bertekanan.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada jalur suplai besar di lantai pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menyambung selang udara besar dengan klem cacing sekrup tipis tanpa tali pengaman.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan Protective Sleeve dan Guard Pelindung Semburan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih sarung pelindung tahan abrasi dan peredam semburan untuk selang yang berdekatan dengan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sarung pelindung tahan abrasi dan peredam semburan untuk selang yang berdekatan dengan operator.</p>
  <h4>Poin bahasan</h4><p>Protective sleeve berbahan nilon tenun padat dipasang menyelubungi selang hidrolik di area dekat operator. Bila selang pecah, sleeve menahan pancaran tajam oli sehingga tekanan hilang perlahan menjadi tetesan aman alih-alih menyembur.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4413:2010 mewajibkan pelindung selang bila jaraknya kurang dari 1 m dari posisi operator dan berisiko pecah (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jenis pelindung: spiral wrap (anti-gesek), sleeve nilon (anti-burst), fire sleeve (tahan panas).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin injeksi plastik di dekat posisi tangan operator, selang cetakan 140 bar dibungkus sleeve nilon anti-burst dan diikat klem setiap 50 cm. Latihan: kapan pelindung spiral plastik biasa tidak memadai untuk menggantikan burst sleeve?</p>
  <h4>Batas Cakupan</h4><p>Perlindungan teknis selang sesuai standar.</p>
  <h4>Keterkaitan</h4><p>Menurunkan risiko injeksi oli Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasang spiral wrap tipis dengan anggapan mampu menahan semburan oli 200 bar.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Radius Tekuk, Panjang Gerak, dan Routing Anti-Puntir</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan panduan panjang ekstra dan posisi garis cetak (layline) saat merangkai selang fleksibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan panduan panjang ekstra dan posisi garis cetak (layline) saat merangkai selang fleksibel.</p>
  <h4>Poin bahasan</h4><p>Garis teks tercetak sepanjang punggung selang (layline) harus tetap lurus saat dikencangkan agar selang bebas puntiran. Sediakan sedikit kelonggaran panjang karena selang bisa memendek 2%–4% ketika diberi tekanan penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Puntiran sebesar 7 derajat saja dapat memangkas umur kelelahan siklus tekanan selang hingga separuh (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelengkungan aman: R_pasang ≥ R_min katalog; sediakan ekstra panjang ~5% pada jalur bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Selang sepanjang 1.000 mm yang ditarik lurus kencang akan menarik sambungan fitting saat diberi tekanan 180 bar akibat pemendekan elastis hingga 30 mm. Latihan: jelaskan guna memakai adaptor siku 90 derajat pada ruang sempit.</p>
  <h4>Batas Cakupan</h4><p>Pedoman perakitan selang cabang.</p>
  <h4>Keterkaitan</h4><p>Menjaga kestabilan jangka panjang rangkaian daya fluida.</p>
  <h4>Kesalahan umum</h4><p>Menekuk paksa selang lurus di belakang fitting agar muat di ruang panel sempit.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya Temperatur Ekstrem dan Kebakaran Fluida</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah kontak semburan oli mineral mudah terbakar dengan permukaan panas di atas titik nyalanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kontak semburan oli mineral mudah terbakar dengan permukaan panas di atas titik nyalanya.</p>
  <h4>Poin bahasan</h4><p>Fluida hidrolik berbasis minyak bumi dapat menyala jika menyembur ke permukaan panas seperti manifold knalpot atau elemen pemanas plastik. Gunakan pelindung panas (shield) atau beralih ke fluida tahan api (fire-resistant fluid).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik nyala (flash point) oli mineral umum berada di kisaran 180–220 C, sedangkan auto-ignition di sekitar 300–350 C (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak aman: jauhkan selang oli dari pipa uap panas atau pasang sekat pelat logam pemantul panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Di area tungku peleburan atau mesin cetak injeksi bersuhu 280 C, penggunaan selang berpelindung api dan fluida ester fosfat atau air-glikol mencegah kebakaran besar saat selang bocor. Latihan: sebutkan mengapa tidak boleh memakai air untuk memadamkan kebakaran genangan oli hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Keselamatan kebakaran dasar sistem hidrolik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke aspek lingkungan kerja di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Merutekan selang hidrolik menempel langsung di sisi penutup elemen pemanas ekstruder.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengendalian Kebisingan, Getaran, dan Ergonomi Daya Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas paparan kebisingan industri, sumber getaran pompa/katup, serta prinsip ergonomi perawatan.</p>
  <details>
  <summary><h3>A. Sumber Kebisingan Sistem Hidrolik dan Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi penyumbang derau utama mulai dari kavitasi pompa, semburan buang udara, hingga getaran pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyumbang derau utama mulai dari kavitasi pompa, semburan buang udara, hingga getaran pipa.</p>
  <h4>Poin bahasan</h4><p>Pada pneumatik, penyumbang bising terbesar adalah udara buang cepat dari katup dan pistol angin pembersih (sering melampaui 95 dB(A)). Pada hidrolik, kebisingan berasal dari getaran mekanis pompa, kavitasi udara masuk, dan denyut tekanan pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Paparan kebisingan kerja rata-rata harian 8 jam lazim dibatasi 85 dB(A) untuk mencegah gangguan pendengaran permanen (ISO 4413:2010; ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi suara berlipat dua setiap kenaikan 3 dB(A); pengurangan 10 dB(A) terasa separuh lebih pelan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan bising buang katup dari 94 dB(A) menjadi 76 dB(A) dengan muffler menurunkan energi akustik lebih dari 60 kali lipat. Latihan: sebutkan dua gejala bunyi khas pompa hidrolik yang mengalami kavitasi.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan sumber bising mesin; survei dosimetri K3 pabrik dibahas di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan muffler di Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksa pekerja hanya memakai penyumbat telinga tanpa mencoba memasang muffler atau nosel hening.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Muffler dan Nosel Tiup Berisik Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menurunkan bising pembuangan udara tanpa mencekik laju aliran balik silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bising pembuangan udara tanpa mencekik laju aliran balik silinder.</p>
  <h4>Poin bahasan</h4><p>Muffler sintered bronze atau polietilen memecah aliran jet udara cepat menjadi pancaran mikro yang jauh lebih tenang. Untuk pistol tiup pembersih, gunakan nosel multi-lubang bertipe air-entrainment sesuai standar keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Air-entrainment nozzle menghasilkan gaya tiup efektif dengan tekanan keluar rendah dan bising jauh di bawah 85 dB(A; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kondisi muffler secara rutin: muffler yang tersumbat oli meningkatkan tekanan balik dan merusak gerak silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti pipa terbuka tiup serbuk dengan nosel keselamatan berperedam menurunkan bising dari 102 dB(A) ke 79 dB(A) sekaligus menghemat pemakaian udara. Latihan: sebutkan dampak membiarkan sumbat muffler retak terbuka.</p>
  <h4>Batas Cakupan</h4><p>Mitigasi kebisingan lokal pneumatik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke manajemen getaran mekanis di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai pipa tembaga terbuka langsung untuk meniup serbuk logam ke udara.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian Getaran Pipa, Klem, dan Isolator Motor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah keretakan lelah (fatigue) pada sambungan tubing dan fitting akibat denyut tekanan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah keretakan lelah (fatigue) pada sambungan tubing dan fitting akibat denyut tekanan berulang.</p>
  <h4>Poin bahasan</h4><p>Pompa hidrolik menghasilkan riak tekanan (pressure ripple) yang menggetarkan pipa panjang tak bertumpu. Memasang klem pipa plastik (clamp series) pada jarak teratur dan dudukan karet isolator di bawah motor menekan getaran dan derau struktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Klem pipa penyerap getaran meredam resonansi mekanis sebelum menyebabkan retak di akar ulir fitting (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak maksimum klem pipa lurus hidrolik: kira-kira 1,0 m untuk pipa 10 mm hingga 1,5 m untuk pipa 20 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan dua klem polipropilena dan satu bagian selang pendek sebagai peredam fleksibel di keluaran pompa menghilangkan suara dengung nyaring pada tangki baja. Latihan: mengapa pipa baja kaku tidak boleh diikat langsung ke rangka tanpa lapisan polimer?</p>
  <h4>Batas Cakupan</h4><p>Pemasangan mekanis anti-getaran tingkat mesin.</p>
  <h4>Keterkaitan</h4><p>Mengurangi risiko kebocoran sambungan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pipa 2 m menggantung bebas hanya bertumpu pada ulir port katup di kedua ujungnya.</p>
  </details>
  <details>
  <summary><h3>D. Ergonomi Tata Letak Titik Inspeksi dan Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menempatkan manometer, gelas ukur oli, keran drain, dan katup isolasi di ketinggian yang mudah dijangkau aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan manometer, gelas ukur oli, keran drain, dan katup isolasi di ketinggian yang mudah dijangkau aman.</p>
  <h4>Poin bahasan</h4><p>Desain mesin yang ergonomis memastikan teknisi tidak perlu memanjat rangka licin atau membungkuk di bawah bagian bergerak hanya untuk membaca level oli atau menekan tombol darurat. Akses mudah juga mempercepat kepatuhan inspeksi harian.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4413:2010 dan ISO 4414:2010 menganjurkan penempatan titik penyetelan rutin dalam jangkauan operator berdiri normal (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang ketinggian nyaman pembacaan &amp; operasi katup manual: sekitar 0,9 m hingga 1,6 m dari lantai kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan gelas ukur level oli dan termometer ke sisi luar tangki setinggi 1,2 m membuat operator dapat memeriksa kondisi setiap pergantian shift dalam 5 detik. Latihan: sebutkan bahaya menempatkan ball valve isolasi LOTO tepat di atas pipa uap panas setinggi 2,5 m.</p>
  <h4>Batas Cakupan</h4><p>Ergonomi dasar peralatan daya fluida; antropometri menyeluruh dibahas di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Mendukung rutinitas pemeriksaan pra-start Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan filter isap hidrolik tersembunyi rapat di balik penutup las permanen.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Tumpahan Fluida dan Permukaan Kerja Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyiapkan baki penampung tetesan (drip tray) dan prosedur pembersihan cepat agar lantai kerja bebas risiko terpeleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan baki penampung tetesan (drip tray) dan prosedur pembersihan cepat agar lantai kerja bebas risiko terpeleset.</p>
  <h4>Poin bahasan</h4><p>Tetesan kecil oli hidrolik dari sambungan servis cepat menciptakan lantai yang sangat licin. Menyediakan drip pan di bawah manifold katup, alas penyerap (oil absorbent pad), dan pembuangan limbah sesuai aturan lingkungan menjaga keselamatan area.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengelolaan tumpahan oli mencegah kecelakaan terpeleset sekaligus melindungi saluran air dari pencemaran hidrokarbon (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fasilitas wajib area unit hidrolik: drip tray berkapasitas memadai, spill kit penyerap, dan tempat limbah B3 tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengganti elemen filter oli 15 L, menaruh nampan tampung datar mencegah 2 L oli sisa menggenang di jalur jalan forklift. Latihan: sebutkan dua bahaya menggunakan serbuk gergaji halus kering untuk menyerap tumpahan oli besar.</p>
  <h4>Batas Cakupan</h4><p>Praktik kebersihan dan keselamatan area fluida.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek K3 operasional mesin sebelum masuk pemeriksaan sistem.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan genangan oli di dekat unit daya selama berhari-hari tanpa perbaikan sumber bocor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kebersihan Fluida, Filtrasi, dan Standar ISO 4406</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengendalian kontaminasi partikel dan air sebagai penentu utama keandalan komponen hidrolik dan pneumatik.</p>
  <details>
  <summary><h3>A. Dampak Kontaminasi Partikel pada Celah Presisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan bagaimana partikel tak kasat mata berukuran 5–15 mikron menggerus spool katup dan pompa piston.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana partikel tak kasat mata berukuran 5–15 mikron menggerus spool katup dan pompa piston.</p>
  <h4>Poin bahasan</h4><p>Celah internal di antara spool katup dan dinding bodi hanya berkisar 3 hingga 10 mikron, jauh lebih kecil dari diameter rambut manusia (70 mikron). Partikel keras yang masuk memicu keausan tiga benda, kebocoran dalam, dan kemacetan spool.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebih dari 70% kegagalan dini sistem hidrolik berakar pada kontaminasi fluida padat dan air (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas pandang mata manusia normal sekitar 40 mikron; artinya oli yang tampak jernih belum tentu bersih secara hidraulik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotoran sebesar 10 mikron yang tidak terlihat mata dapat membentuk goresan mikroskopis di pelat katup pompa piston sehingga debit turun 15% dalam beberapa bulan. Latihan: sebutkan dua sumber masuknya kotoran baru ke dalam tangki hidrolik tertutup.</p>
  <h4>Batas Cakupan</h4><p>Dasar pengendalian kontaminasi operasional; analisis tribologi mendalam ada di rumpun Tribologi.</p>
  <h4>Keterkaitan</h4><p>Menjadi akar penyebab utama gejala macet dan panas pada Bab 11–13.</p>
  <h4>Kesalahan umum</h4><p>Menuangkan oli baru langsung dari drum terbuka ke tangki hidrolik tanpa melewati corong filter halus.</p>
  </details>
  <details>
  <summary><h3>B. Membaca Kode Kebersihan Oli ISO 4406</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menafsirkan tiga angka kode ISO 4406 (misal 18/16/13) untuk jumlah partikel di atas 4, 6, dan 14 mikron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan tiga angka kode ISO 4406 (misal 18/16/13) untuk jumlah partikel di atas 4, 6, dan 14 mikron.</p>
  <h4>Poin bahasan</h4><p>Kode ISO 4406 menyatakan jumlah partikel per 1 mL oli dalam skala logaritmik basis 2. Setiap kenaikan 1 angka berarti jumlah partikel berlipat ganda. Tiga angka tersebut berurutan mewakili ukuran ≥4 µm(c), ≥6 µm(c), dan ≥14 µm(c).</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4406 menjadi bahasa baku global untuk menentukan target kebersihan pompa dan katup (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Target umum: katup proporsional 16/14/11; pompa piston standar 18/16/13; pompa roda gigi 20/18/15.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil lab oli berubah dari 18/16/13 menjadi 19/17/14, jumlah kotoran di dalam sistem sudah berlipat dua kali lebih banyak dan filter wajib segera diperiksa. Latihan: berapa kali lipat kenaikan jumlah partikel dari kode 16 ke kode 19?</p>
  <h4>Batas Cakupan</h4><p>Pembacaan standar kebersihan dasar.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemantauan preventif pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap oli baru dari drum segel pabrik sudah selalu memenuhi target kebersihan 16/14/11.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Beta Ratio dan Posisi Filter (Suction, Pressure, Return)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan efisiensi filtrasi beta dan membedakan peran filter balik, filter tekan, dan saringan isap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan efisiensi filtrasi beta dan membedakan peran filter balik, filter tekan, dan saringan isap.</p>
  <h4>Poin bahasan</h4><p>Saringan isap (suction strainer) hanya menangkap benda besar (100–150 mikron) agar tidak memicu kavitasi pompa. Filter balik (return) menyaring mayoritas kotoran sebelum oli kembali ke tangki, sedangkan filter tekan melindungi katup presisi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio Beta x = jumlah partikel ukuran ≥ x di hulu dibagi jumlah di hilir; Beta_10 ≥ 200 berarti efisiensi 99,5% (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi (%) = (1 - 1/Beta) · 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen filter dengan Beta_5 = 100 menangkap 99% partikel berukuran 5 mikron atau lebih dalam satu kali lintasan. Latihan: hitung efisiensi penangkapan partikel apabila nilai Beta_10 = 75.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan dasar elemen filter; perancangan manifold filtrasi khusus berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan deteksi filter tersumbat (clogging) di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang elemen filter kertas terlalu halus pada jalur isap pompa sehingga pompa mengalami kavitasi parah.</p>
  </details>
  <details>
  <summary><h3>D. Bahaya Air dan Oksidasi pada Fluida Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mendeteksi kontaminasi air bebas/emulsi yang menyebabkan korosi, busa, dan kerusakan pelumasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kontaminasi air bebas/emulsi yang menyebabkan korosi, busa, dan kerusakan pelumasan.</p>
  <h4>Poin bahasan</h4><p>Air masuk ke tangki lewat pernapasan udara lembap (breather), kondensasi malam hari, atau bocornya penukar panas berpendingin air. Oli mineral yang keruh seperti susu menandakan adanya air teremulsi di atas ambang aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Kadar air ideal oli hidrolik industri dijaga di bawah 200–500 ppm agar kekuatan film oli tidak anjlok (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat lapangan: uji tetes pelat panas (crackle test) mendeteksi suara letupan uap air bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Peningkatan kadar air dari 100 ppm ke 1.000 ppm dapat memangkas umur lelah bantalan rol pompa piston hingga separuh. Latihan: sebutkan komponen pada tutup tangki yang membantu menahan uap air masuk.</p>
  <h4>Batas Cakupan</h4><p>Pemantauan sederhana lapangan; teknologi dehidrasi vakum lanjutan di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penyebab bunyi bising dan oli berbusa pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tutup breather tangki hilang sehingga uap lembap dan debu bengkel terisap bebas.</p>
  </details>
  <details>
  <summary><h3>E. Standar Kualitas Udara Terkompresi ISO 8573-1 untuk Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan kelas partikel, titik embun, dan kandungan oli udara tekan bagi katup dan silinder industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kelas partikel, titik embun, dan kandungan oli udara tekan bagi katup dan silinder industri.</p>
  <h4>Poin bahasan</h4><p>Sama seperti hidrolik, pneumatik menuntut udara kering dan bersih. Standar ISO 8573-1 mengkodekan kualitas udara dalam tiga digit [Partikel : Air : Oli]; mayoritas sistem katup pabrik umum mensyaratkan kelas 4:4:3 atau 4:4:4.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode ISO 8573-1 memisahkan batas massa/jumlah partikel, titik embun tekanan (PDP), dan uap oli (mg/m^3) (ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Digit tengah kelas 4 = PDP ≤ +3 C; kelas 3 = PDP ≤ -20 C (untuk area dingin/luar ruang).</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang produksi makanan tanpa pengering membiarkan kelas air jatuh ke 7 sehingga embun menetes di lubang muffler katup 5/2. Latihan: mengapa katup presisi berudara bersih modern rusak bila dicampur udara berminyak kental dari kompresor lama?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan kualitas udara operasional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan uap air Buku 10 dengan perawatan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penggantian elemen filter FRL selama bertahun-tahun hingga berubah menjadi penyumbat tekanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Manajemen Panas, Kavitasi, dan Kestabilan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas temperatur operasi fluida hidrolik serta pencegahan fenomena kavitasi dan aerasi.</p>
  <details>
  <summary><h3>A. Rentang Temperatur Operasi Ideal dan Dampak Overheating</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan ambang temperatur aman oli tangki untuk menjaga viskositas dan keawetan seal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang temperatur aman oli tangki untuk menjaga viskositas dan keawetan seal.</p>
  <h4>Poin bahasan</h4><p>Oli hidrolik umumnya dirancang bekerja optimum pada 40–55 C. Di atas 65–70 C, viskositas turun tajam memicu kebocoran internal, laju oksidasi berlipat ganda, dan seal elastomer mengeras serta retak.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Arrhenius perkiraan: setiap kenaikan 10 C di atas 60 C memangkas separuh umur kimiawi oli mineral (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang alarm umum: peringatan pada 65 C; henti proteksi otomatis pada 75–80 C.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit daya yang bekerja terus pada 75 C memerlukan penggantian oli empat kali lebih sering dibanding unit yang stabil pada 55 C. Latihan: sebutkan dua gejala awal yang tampak pada mesin saat oli mulai terlalu panas.</p>
  <h4>Batas Cakupan</h4><p>Batas operasional panas dasar; perhitungan perpindahan panas penukar kalor dibahas di buku hidrolik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke diagnosis panas berlebih pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai kipas angin lantai mengarah ke tangki alih-alih mencari sumber panas internal seperti relief bocor.</p>
  </details>
  <details>
  <summary><h3>B. Sumber Panas Internal: Rugi Tekanan dan Relief Valve</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung daya panas yang terbuang akibat penurunan tekanan tanpa menghasilkan kerja mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya panas yang terbuang akibat penurunan tekanan tanpa menghasilkan kerja mekanis.</p>
  <h4>Poin bahasan</h4><p>Setiap penurunan tekanan yang tidak menggerakkan beban berubah langsung menjadi panas. Relief valve yang terus-menerus membuka membuang aliran pompa Q pada tekanan p adalah penyumbang panas nomor satu di sistem hidrolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya panas terbuang P_heat (kW) = (Delta_p_bar · Q_Lpm) / 600 (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_heat (kW) = (p · Q) / 600.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa 30 L/min yang membuang seluruh alirannya lewat relief valve 150 bar saat mesin diam menghasilkan panas (150 x 30)/600 = 7,5 kW — setara lima pemanas air! Latihan: hitung panas yang timbul bila aliran bocor internal 6 L/min melewati celah jatuh tekan 120 bar.</p>
  <h4>Batas Cakupan</h4><p>Analisis cepat sumber panas untuk troubleshooting.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada kasus panas Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyetel relief valve terlalu rendah sehingga sebagian aliran pompa selalu bocor ke tangki selama siklus.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan Kavitasi vs Aerasi pada Pompa Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali perbedaan suara, gejala, dan penyebab antara terbentuknya gelembung uap (kavitasi) dan masuknya udara luar (aerasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan suara, gejala, dan penyebab antara terbentuknya gelembung uap (kavitasi) dan masuknya udara luar (aerasi).</p>
  <h4>Poin bahasan</h4><p>Kavitasi terjadi saat tekanan di jalur isap pompa turun di bawah tekanan uap oli sehingga terbentuk gelembung uap yang meledak ganas saat masuk zona tekan tinggi. Aerasi terjadi bila udara luar tersedot masuk lewat klem kendor atau level oli terlalu rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Suara kavitasi terdengar seperti kerikil beradu di dalam logam pompa dan menggerus permukaan metal (pitting; Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kavitasi: cek strainer isap mampet, viskositas terlalu kental, atau pipa isap terlalu sempit. Aerasi: cek oli berbusa di tangki dan seal poros pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bunyi berisik muncul hanya 5 menit saat pagi dingin lalu hilang saat oli hangat, penyebab utamanya kavitasi akibat viskositas oli dingin terlalu kental melewati strainer isap sempit. Latihan: sebutkan gejala visual pada kaca level tangki yang menandakan aerasi.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik dasar gejala pompa.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke troubleshooting bunyi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pompa rusak akibat kavitasi tanpa membersihkan strainer isap yang tersumbat sehingga pompa baru ikut hancur.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Water Hammer dan Lonjakan Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurangi lonjakan tekanan sesaat (pressure spike) akibat penutupan katup terlalu cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi lonjakan tekanan sesaat (pressure spike) akibat penutupan katup terlalu cepat.</p>
  <h4>Poin bahasan</h4><p>Mengubah arah aliran oli berkecepatan tinggi secara mendadak memicu gelombang kejut tekanan yang sanggup meledakkan selang atau merusak manometer. Solusinya meliputi katup pengatur perpindahan lunak (soft-shift), akumulator peredam, dan perpanjangan waktu gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan tekanan impulsif Δp = ρ · a · Δv berbanding lurus dengan kecepatan aliran fluida (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan manometer berperedam gliserin dan batas kecepatan pipa tekan 3–5 m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur tekan sepanjang 8 m, katup solenoid cepat tanpa peredam mampu menghasilkan lonjakan sesaat 280 bar pada sistem kerja 160 bar. Latihan: sebutkan tanda fisik pada selang atau fitting yang menunjukkan sering terjadi lonjakan tekanan.</p>
  <h4>Batas Cakupan</h4><p>Mitigasi kejut tekanan dasar.</p>
  <h4>Keterkaitan</h4><p>Mendukung keawetan selang Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup solenoid respons kilat pada mesin press berat berpipa panjang tanpa proteksi relief lokal.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Fluid Level dan Temperatur Switch Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menambahkan pengaman otomatis pemati motor pompa bila level oli terlalu rendah atau temperatur melampaui batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan pengaman otomatis pemati motor pompa bila level oli terlalu rendah atau temperatur melampaui batas.</p>
  <h4>Poin bahasan</h4><p>Sakelar level minimum (low-level float switch) mencegah pompa berjalan kering jika terjadi kebocoran selang besar. Sakelar temperatur tinggi menghentikan motor saat pendingin mati atau kotor sebelum oli teroksidasi parah.</p>
  <h4>Definisi &amp; notasi</h4><p>Proteksi interlock tangki menghentikan sumber energi secara dini untuk menghindari kerusakan berantai mahal (ISO 4413:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkaian proteksi: Level_OK AND Temp_OK wajib seri pada sirkuit pengaktifan motor pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat selang balik lepas di tengah malam, float switch langsung mematikan motor pompa dalam 10 s sehingga tersisa 70% oli dan pompa selamat dari rusak total. Latihan: mengapa alarm peringatan suhu sebaiknya diset 5–10 C lebih rendah daripada batas henti otomatis?</p>
  <h4>Batas Cakupan</h4><p>Proteksi perangkat keras tangki dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup landasan keandalan sebelum masuk pemeriksaan pra-start.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jumper pintas (bypass) pada sakelar level tangki yang sering berbunyi alih-alih menambah oli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemeriksaan Pra-Start-Up (Pre-Start-Up Inspection)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun daftar periksa visual dan fisik wajib sebelum motor pompa atau suplai udara diaktifkan.</p>
  <details>
  <summary><h3>A. Pemeriksaan Level Fluida dan Kondisi Visual Oli</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi tinggi oli tangki di antara batas minimum-maksimum serta kejernihan warna tanpa busa atau susu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi tinggi oli tangki di antara batas minimum-maksimum serta kejernihan warna tanpa busa atau susu.</p>
  <h4>Poin bahasan</h4><p>Level oli diperiksa saat semua silinder berada di posisi mundur (volume tangki penuh maksimum) dan kondisi dingin. Warna oli berubah gelap menyengat menandakan oksidasi panas, sedangkan keruh putih menandakan air.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan visual level dilakukan melalui kaca intip (sight glass) tanpa membuka tutup tangki (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus: posisi di rentang hijau, tidak ada busa tebal, tidak berbau gosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika level oli tiba-tiba berada di bawah garis merah padahal minggu lalu penuh, jangan langsung tambah oli — periksa titik bocor di jalur mesin dahulu. Latihan: mengapa silinder yang tertinggal maju bisa menipu pembacaan level oli tangki?</p>
  <h4>Batas Cakupan</h4><p>Checklist harian operator sebelum start.</p>
  <h4>Keterkaitan</h4><p>Mencegah aerasi dan kavitasi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengisi oli sampai penuh melewati garis batas atas sehingga meluap saat silinder mundur kembali.</p>
  </details>
  <details>
  <summary><h3>B. Pemeriksaan Temperatur Awal dan Pemanasan Dingin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan oli tidak terlalu kental di bawah batas minimum saat start pagi di lingkungan dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan oli tidak terlalu kental di bawah batas minimum saat start pagi di lingkungan dingin.</p>
  <h4>Poin bahasan</h4><p>Di daerah sejuk atau ruangan ber-AC kuat, viskositas oli dingin melonjak drastis sehingga memperberat tarikan pompa dan memicu kavitasi. Lakukan pemanasan tanpa beban (circulation/jogging) hingga mencapai sekitar 25–30 C.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas viskositas start maksimum pompa umumnya sekitar 800–1.000 cSt (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur start dingin: jalankan pompa posisi netral (tanpa tekanan tinggi) selama 5–10 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit hidrolik yang langsung ditekan ke 200 bar saat oli masih 10 C menunjukkan lonjakan suara kasar pompa akibat kavitasi sesaat. Latihan: sebutkan kerugian membiarkan pemanas oli tangki menyala terus saat musim panas.</p>
  <h4>Batas Cakupan</h4><p>Prosedur start aman harian.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan siklus beban penuh 3 detik setelah menekan tombol ON di pagi hari dingin.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Kebocoran Eksternal dan Rembesan Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melakukan penyisiran visual seluruh jalur selang, fitting, seal batang silinder, dan mangkuk FRL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan penyisiran visual seluruh jalur selang, fitting, seal batang silinder, dan mangkuk FRL.</p>
  <h4>Poin bahasan</h4><p>Cari genangan baru di bawah manifold, noda lembap minyak di sekitar batang silinder, atau bunyi desis udara sebelum mesin diberi beban penuh. Pemeriksaan singkat di bawah 2 menit mampu mencegah henti lini darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rembesan basah di seal batang menandakan awal keausan wiper atau seal utama yang harus dijadwalkan ganti (ISO 4413:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Area fokus: fitting pompa, selang bergerak, seal rod silinder, dan drain mangkuk filter udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Ditemukannya tetesan ringan 1 tetes per 10 detik di fitting tangki saat start pagi dapat diperbaiki saat jeda istirahat sebelum menjadi kebocoran besar. Latihan: ingat aturan Bab 1 — alat bantu apa yang dipakai untuk memeriksa semburan halus bertekanan?</p>
  <h4>Batas Cakupan</h4><p>Inspeksi visual pra-operasi.</p>
  <h4>Keterkaitan</h4><p>Mendukung pencatatan pemeliharaan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengelap bersih rembesan oli tiap pagi dengan kain tanpa mencatat atau memperbaikinya.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa Indikator Penyumbatan Filter (Clogging Indicator)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca indikator visual hijau-merah atau sakelar elektrik Delta_p pada rumah filter hidrolik dan pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca indikator visual hijau-merah atau sakelar elektrik Delta_p pada rumah filter hidrolik dan pneumatik.</p>
  <h4>Poin bahasan</h4><p>Ketika elemen filter semakin kotor, perbedaan tekanan antara sisi masuk dan keluar meningkat hingga menggeser pin indikator ke zona merah. Saat kondisi dingin, indikator kadang menunjukkan merah palsu sehingga perlu dibaca ulang setelah temperatur kerja normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator penyumbatan (clogging indicator) aktif pada ambang sekitar 75%–85% tekanan bypass valve filter (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: baca indikator saat fluida berada pada temperatur operasi normal (di atas 35 C).</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen filter balik yang sudah merah akan membuka katup bypass sehingga seluruh oli kotor mengalir langsung kembali ke tangki tanpa tersaring. Latihan: sebutkan mengapa status indikator clogging merah palsu bisa muncul pada pagi dingin.</p>
  <h4>Batas Cakupan</h4><p>Pengecekan status filtrasi harian.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menekan kembali tombol reset indikator merah tanpa mengganti elemen filter di dalamnya.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Posisi Guard, Katup Isolasi, dan Manometer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan seluruh penutup pengaman terpasang, keran suplai udara terbuka mulus, dan manometer tidak rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh penutup pengaman terpasang, keran suplai udara terbuka mulus, dan manometer tidak rusak.</p>
  <h4>Poin bahasan</h4><p>Sebelum memulai operasi, pastikan semua pintu pengaman terkunci, tidak ada balok pengganjal tertinggal di bawah press, jarum manometer berada di nol saat sistem kosong, dan tombol E-stop dalam posisi terlepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Inspeksi integritas fisik perangkat keselamatan memastikan tidak ada pelepasan sementara yang terlupa (ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat: 1. Guard tertutup; 2. E-stop siap; 3. Jarum manometer normal (tanpa cairan bocor); 4. Drain filter kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Jarum manometer yang membeku di angka 3 bar saat mesin mati menandakan tabung Bourdon rusak dan harus segera diganti agar tidak menipu verifikasi nol energi. Latihan: sebutkan tiga hal yang langsung membatalkan izin start mesin pada pemeriksaan pagi.</p>
  <h4>Batas Cakupan</h4><p>Penutup pemeriksaan pra-start-up.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metodologi troubleshooting terstruktur Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan mesin meskipun kaca penutup pengaman area potong masih dilepas untuk servis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Metodologi Troubleshooting Terstruktur: Gejala ke Tindakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kerangka sistematis enam langkah pelacakan gangguan guna menemukan akar masalah secara cepat dan aman.</p>
  <details>
  <summary><h3>A. Alur Diagnostik: Gejala → Hipotesis → Uji → Akar → Tindakan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan disiplin berpikir runtut agar teknisi tidak terjebak menebak dan mengganti komponen sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan disiplin berpikir runtut agar teknisi tidak terjebak menebak dan mengganti komponen sehat.</p>
  <h4>Poin bahasan</h4><p>Troubleshooting terstruktur dimulai dari mengamati fakta (gejala terukur, kapan muncul, apa yang baru berubah), menyusun daftar kemungkinan penyebab paling mudah diuji, melakukan isolasi langkah demi langkah, memperbaiki akar masalah, lalu memverifikasi perbaikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan berbasis bukti mencegah penggantian suku cadang mahal secara acak (parts cannon; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>6 langkah: 1. Kumpulkan data; 2. Pastikan aman (LOTO bila bongkar); 3. Isolasi cabang; 4. Uji terukur; 5. Perbaiki akar; 6. Catat &amp; uji ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum membongkar pompa hidrolik seharga puluhan juta karena tekanan rendah, teknisi mengecek setelan relief dan tegangan solenoid unloading terlebih dulu — ternyata hanya katup unloading yang macet kotoran. Latihan: mengapa pertanyaan &#x27;apa yang terakhir berubah?&#x27; sangat efektif pada kasus mendadak?</p>
  <h4>Batas Cakupan</h4><p>Kerangka berpikir umum; metode FMEA mendalam ada di rumpun Analisis Kegagalan.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan untuk seluruh Bab 10 hingga Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti tiga komponen sekaligus sehingga tidak pernah tahu komponen mana yang sebenarnya rusak.</p>
  </details>
  <details>
  <summary><h3>B. Mengumpulkan Informasi Operator dan Riwayat Operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengajukan pertanyaan tepat kepada operator untuk menyempitkan kemungkinan kerusakan dalam 2 menit pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajukan pertanyaan tepat kepada operator untuk menyempitkan kemungkinan kerusakan dalam 2 menit pertama.</p>
  <h4>Poin bahasan</h4><p>Operator adalah sumber data terbaik tentang apakah gangguan muncul perlahan selama berminggu-minggu (indikasi aus/kotor) atau seketika dalam satu langkah (indikasi patah/putus/loncat). Tanyakan juga suhu, bunyi aneh, dan alarm sebelum mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi gangguan mendadak vs bertahap langsung membedakan kegagalan struktural dari keausan progresif (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga pertanyaan kunci: Kapan mulai? Muncul mendadak atau perlahan? Apakah selalu terjadi atau sesekali?</p>
  <h4>Contoh &amp; latihan</h4><p>Gangguan &#x27;tekanan makin lama makin lemah setiap siang hari saat ruangan panas&#x27; segera mengarah pada keausan internal pompa/silinder atau oli terlalu encer. Latihan: jika mesin gagal total tepat setelah penggantian elemen filter, area mana yang pertama diperiksa?</p>
  <h4>Batas Cakupan</h4><p>Teknik wawancara lapangan non-teknis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembacaan logbook perawatan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penjelasan operator dan langsung memutar seluruh sekrup penyetel di blok manifold.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Pembagian Area (Half-Split) pada Sistem Daya Fluida</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membelah sistem menjadi segmen sumber daya, distribusi/katup, dan aktuator beban agar pencarian cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membelah sistem menjadi segmen sumber daya, distribusi/katup, dan aktuator beban agar pencarian cepat.</p>
  <h4>Poin bahasan</h4><p>Menggunakan titik uji tekanan (test port) dan manual override katup, teknisi dapat memastikan apakah masalah berasal dari unit pembangkit tekanan (pompa/kompresor), jalur katup kontrol, atau aktuator beban akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode half-split memotong ruang pencarian sebesar 50% pada setiap kali pengujian tunggal (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek sumber (test port P) → Cek manual override katup arah → Cek sisi beban (silinder/mekanis).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan di port P normal 160 bar tetapi silinder A tetap diam saat manual override ditekan, maka pompa dan listrik sehat; fokus langsung ke katup macet, seal piston jebol, atau beban mekanis terjepit. Latihan: sebutkan kesimpulan bila tekanan di port P sendiri hanya 20 bar.</p>
  <h4>Batas Cakupan</h4><p>Strategi isolasi efisien untuk teknisi lapangan.</p>
  <h4>Keterkaitan</h4><p>Mirip prinsip pemisahan domain Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Mengetes satu per satu seluruh 20 titik dari ujung paling jauh tanpa melihat tekanan sumber utama terlebih dulu.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Alat Ukur Dasar Troubleshooting</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih dan menggunakan manometer uji, termometer IR, flow meter portabel, dan multimeter secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan menggunakan manometer uji, termometer IR, flow meter portabel, dan multimeter secara aman.</p>
  <h4>Poin bahasan</h4><p>Indra mata dan telinga tidak cukup mengukur parameter presisi. Pasang manometer uji lewat quick-connect test port (Minimess), gunakan termometer inframerah tanpa menyentuh pipa panas, dan multimeter untuk sinyal solenoid.</p>
  <h4>Definisi &amp; notasi</h4><p>Quick-connect test port memungkinkan pembacaan tekanan aman hingga 400 bar tanpa membongkar fitting utama (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peralatan wajib tas teknisi: Manometer 0–10 bar &amp; 0–250 bar, IR thermometer, Multimeter, senter, kain/karton uji bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan termometer IR, teknisi melihat bodi relief valve bersuhu 82 C sementara pipa lain hanya 48 C — langsung menunjuk kebocoran pintas relief tanpa menyentuh apa pun. Latihan: mengapa termometer IR kadang meleset pada permukaan logam mengkilap (baja krom)?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan instrumen ukur lapangan.</p>
  <h4>Keterkaitan</h4><p>Alat utama pada Bab 10 hingga Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu manometer tua di tangki yang jarumnya melenceng untuk seluruh keputusan diagnostik.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Emas: Jangan Memutar Relief Valve Sebagai Uji Pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari bahaya fatal menaikkan tekanan relief untuk menutupi keausan pompa atau kebocoran silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari bahaya fatal menaikkan tekanan relief untuk menutupi keausan pompa atau kebocoran silinder.</p>
  <h4>Poin bahasan</h4><p>Kesalahan paling sering di lapangan adalah memutar baut relief valve ke kanan (menaikkan tekanan) setiap kali silinder terasa lemah. Tindakan ini dapat melampaui rating pipa, memecahkan selang, dan membahayakan keselamatan operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Relief valve adalah alat pengaman batas atas, bukan kompensator komponen aus atau bocor (ISO 4413:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai posisi awal sekrup relief dengan spidol cat sebelum melakukan kalibrasi resmi yang terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Memaksa tekanan kerja naik dari 160 bar ke 220 bar demi mengompensasi seal silinder bocor menyebabkan selang tua di mesin pecah seketika. Latihan: kapan satu-satunya waktu yang dibenarkan untuk menyetel ulang relief valve?</p>
  <h4>Batas Cakupan</h4><p>Aturan keselamatan utama troubleshooting.</p>
  <h4>Keterkaitan</h4><p>Melindungi kepatuhan terhadap ISO 4413:2010 Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan sekrup penyetel relief valve sampai habis &#x27;supaya mesin jadi lebih bertenaga&#x27;.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Troubleshooting: Tekanan Hilang atau Tidak Mencapai Target</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tabel diagnosis gejala kehilangan tekanan total maupun sebagian pada hidrolik dan pneumatik.</p>
  <details>
  <summary><h3>A. Gejala Tekanan Nol (0 bar) pada Unit Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa penyebab tidak adanya tekanan sama sekali dari motor pompa hingga katup unloading.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa penyebab tidak adanya tekanan sama sekali dari motor pompa hingga katup unloading.</p>
  <h4>Poin bahasan</h4><p>Tekanan nol pada pompa yang berputar dapat dipicu arah putar motor terbalik, kopling poros patah, level oli sangat rendah sehingga pompa tak memompa, atau katup relief/unloading macet terbuka penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji cepat: periksa tanda panah arah putar bodi pompa terhadap kipas belakang motor listrik (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan cek 0 bar: 1. Putaran motor; 2. Kopling poros; 3. Level oli; 4. Relief/unloading terbuka; 5. Kerusakan pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Tepat setelah perbaikan panel listrik 3 fasa, pompa mendengung namun tekanan 0 bar; pengecekan visual membuktikan kipas motor berputar terbalik akibat dua fasa tertukar. Latihan: sebutkan gejala khas apabila karet kopling spider di antara motor dan pompa hancur.</p>
  <h4>Batas Cakupan</h4><p>Diagnosis kasus tekanan nol hidrolik.</p>
  <h4>Keterkaitan</h4><p>Mengikuti alur Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung melepas pompa dari tangki sebelum memastikan motor berputar ke arah yang benar.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan Rendah di Bawah Setelan Relief</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan penyebab antara bocor pintas internal di silinder/katup vs pompa yang sudah aus parah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab antara bocor pintas internal di silinder/katup vs pompa yang sudah aus parah.</p>
  <h4>Poin bahasan</h4><p>Jika tekanan hanya mampu naik ke 90 bar padahal target 160 bar, isolasi cabang aktuator dengan menutup jalur kerja sementara. Bila tekanan di port P segera melonjak normal ke 160 bar, kebocoran terletak pada seal silinder atau katup hilir.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian dead-head singkat (dengan relief aktif terverifikasi) memisahkan pompa aus dari beban bocor (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek suhu: titik bocor internal selalu menjadi jauh lebih panas dari komponen sekitarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat silinder penjepit terisolasi, tekanan unit daya kembali penuh 160 bar sehingga dipastikan seal piston silinder penjepit sobek meloloskan oli ke sisi balik. Latihan: mengapa pengujian penutupan jalur hanya boleh dilakukan bila relief valve dipastikan bekerja normal?</p>
  <h4>Batas Cakupan</h4><p>Analisis tekanan tidak tercapai hidrolik.</p>
  <h4>Keterkaitan</h4><p>Terkait deteksi panas bocor Bab 7 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pompa pasti rusak padahal penyebab sebenarnya hanya satu seal silinder bocor.</p>
  </details>
  <details>
  <summary><h3>C. Tekanan Jatuh Saat Beban Puncak pada Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mendiagnosis turunnya tekanan kerja jaringan udara dari 6 bar menjadi 4 bar saat beberapa silinder bergerak serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis turunnya tekanan kerja jaringan udara dari 6 bar menjadi 4 bar saat beberapa silinder bergerak serentak.</p>
  <h4>Poin bahasan</h4><p>Penurunan tekanan dinamis (pressure droop) menandakan kapasitas suplai tercekik di salah satu titik: filter FRL kotor, selang suplai terlalu kecil, kopling cepat (quick coupler) sempit, atau kompresor pabrik sudah kurang kapasitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan pembacaan manometer saat diam (statis) vs saat bergerak cepat (dinamis) di hulu dan hilir FRL (ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta_p_FRL dinamis lebih dari 0,5 bar menandakan elemen filter tersumbat atau ukuran port FRL kekecilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Manometer sebelum FRL tetap 6,5 bar tetapi sesudah FRL jatuh ke 4,1 bar ketika silinder besar maju; penggantian elemen filter kotor langsung memulihkan tekanan kerja. Latihan: sebutkan dampak memasang tiga quick coupler mini seri di jalur suplai.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik penurunan tekanan pneumatik.</p>
  <h4>Keterkaitan</h4><p>Berakar pada perhitungan jatuh tekan Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan regulator sumber kompresor ke 8 bar untuk mengompensasi filter FRL yang mampet.</p>
  </details>
  <details>
  <summary><h3>D. Kegagalan Regulator Tekanan (Creeping Pressure)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mendeteksi kerusakan diafragma atau dudukan poppet regulator yang membuat tekanan hilir terus merayap naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kerusakan diafragma atau dudukan poppet regulator yang membuat tekanan hilir terus merayap naik.</p>
  <h4>Poin bahasan</h4><p>Jika tekanan cabang perlahan naik menyamai tekanan sumber utama meski kenop regulator tidak diputar, kotoran terselip di dudukan poppet atau segel dalam regulator aus. Pada hidrolik, ini dapat merusak komponen bertekanan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan merayap (pressure creep) mengancam peralatan hilir yang hanya dirancang untuk tekanan tereduksi (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanda pasti: saat mesin diam, jarum manometer cabang terus bergerak naik melampaui nilai setelan.</p>
  <h4>Contoh &amp; latihan</h4><p>Regulator cabang penjepit plastik yang disetel 3 bar merayap naik menjadi 5,8 bar dalam 5 menit dan memecahkan seluruh benda uji sebelum operator sadar. Latihan: sebutkan alat pengaman cadangan yang melindungi cabang tersebut dari tekanan lebih.</p>
  <h4>Batas Cakupan</h4><p>Gangguan katup pengatur tekanan.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan bahasan relief lokal Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ulang kenop regulator berulang-ulang tanpa membersihkan partikel karat dari dudukannya.</p>
  </details>
  <details>
  <summary><h3>E. Tekanan Hilang Intermiten Akibat Kontrol Elektrikal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan drop tekanan sesaat dengan katup unloading solenoid yang kehilangan tegangan atau sensor tekanan rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan drop tekanan sesaat dengan katup unloading solenoid yang kehilangan tegangan atau sensor tekanan rusak.</p>
  <h4>Poin bahasan</h4><p>Sering kali gangguan tekanan yang hilang lalu muncul sendiri bukan disebabkan mekanis fluida, melainkan relay kontrol katup unloading atau sambungan konektor solenoid yang kendor bergetar.</p>
  <h4>Definisi &amp; notasi</h4><p>Memantau LED konektor solenoid saat gejala tekanan drop berlangsung memisahkan masalah elektrikal dari hidrolik (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika LED mati tepat saat tekanan turun → lacak rangkaian listrik/PLC/kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan sistem turun ke 5 bar setiap forklift besar lewat di samping mesin karena getaran menggoyangkan soket DIN solenoid unloading yang bautnya hilang. Latihan: sebutkan langkah pengamanan untuk konektor DIN yang sering terlepas oleh getaran.</p>
  <h4>Batas Cakupan</h4><p>Integrasi pelacakan lintas domain.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teknik bagi-dua Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Membongkar komponen mekanis pompa padahal kerusakan hanya di baut soket listrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Troubleshooting: Kecepatan Turun dan Aktuator Lambat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas diagnosis sistematis ketika silinder atau motor kehilangan laju kerja normalnya.</p>
  <details>
  <summary><h3>A. Hubungan Aliran (Flow) terhadap Kecepatan Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengingat prinsip dasar bahwa tekanan menghasilkan gaya sedangkan laju aliran menentukan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat prinsip dasar bahwa tekanan menghasilkan gaya sedangkan laju aliran menentukan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Kecepatan silinder turun hampir selalu menandakan berkurangnya debit aktual yang mencapai piston. Penyebabnya bisa berupa hambatan luar (pencekikan/kotoran) atau aliran yang bocor pergi ke jalur lain sebelum sempat mendorong beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan silinder v = Q_eff / A_piston; setiap kebocoran internal ΔQ langsung mengurangi kecepatan aktual (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_hilang = Q_pompa - (v_aktual · A_piston).</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder bore 80 mm (luas 50,3 cm^2) disuplai 15 L/min semestinya melaju 5 cm/s; jika aktual hanya 3,5 cm/s berarti sekitar 4,5 L/min aliran hilang ke kebocoran dalam atau relief. Latihan: hitung Q_hilang jika laju turun menjadi 2,5 cm/s.</p>
  <h4>Batas Cakupan</h4><p>Analisis kecepatan hidrolik dasar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti alur diagnosis Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tekanan kerja relief valve untuk mencoba mempercepat silinder yang alirannya bocor.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Hambatan Aliran dan Muffler/Selang Tercekik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menemukan selang terlipat, penyetelan flow control bergeser, atau lapisan dalam selang terkelupas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan selang terlipat, penyetelan flow control bergeser, atau lapisan dalam selang terkelupas.</p>
  <h4>Poin bahasan</h4><p>Selang tua kadang mengalami kerusakan lapisan karet dalam (inner liner collapse) yang bertindak seperti katup searah tak terlihat meski bagian luarnya masih tampak mulus. Pada pneumatik, muffler penuh oli menghambat buang sehingga gerak melambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Hambatan sisi buang memicu tekanan balik berlebih yang melawan gaya dorong efektif silinder (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat pneumatik: lepas sementara muffler (hati-hati suara keras); jika kecepatan normal kembali, ganti muffler.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembersihan atau penggantian muffler tersumbat oli pada silinder bore 63 mm memulihkan waktu siklus dari 4,2 s kembali ke 1,8 s. Latihan: sebutkan gejala visual pada silinder hidrolik jika lapisan dalam selang balik terkelupas.</p>
  <h4>Batas Cakupan</h4><p>Pelacakan hambatan aliran pasif.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan pembahasan muffler Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Membuka sekrup throttle penuh untuk menutupi muffler atau filter yang sudah mampet.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kebocoran Internal (Bypass) pada Seal Piston</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi apakah oli atau udara menerobos dari sisi tekan ke sisi buang melewati seal piston aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi apakah oli atau udara menerobos dari sisi tekan ke sisi buang melewati seal piston aus.</p>
  <h4>Poin bahasan</h4><p>Kebocoran bypass paling mudah diuji saat piston berada penuh di ujung langkah. Setelah melepas selang sisi buang (dengan prosedur aman), adanya aliran fluida keluar terus-menerus saat sisi tekan diberi daya membuktikan seal piston rusak.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji bypass ujung langkah membedakan kerusakan seal piston dari penurunan debit pompa (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman uji hidrolik: gunakan tekanan tereduksi, arahkan selang lepas ke ember bersih, cegah semburan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silinder press 150 bar yang bergerak sangat lambat, uji bypass menunjukkan oli menyembur 5 L/min melewati sisi buang sehingga seal piston wajib diganti. Latihan: apa kesimpulan bila sama sekali tidak ada fluida keluar dari port buang saat uji bypass?</p>
  <h4>Batas Cakupan</h4><p>Uji cepat lapangan tanpa alat flow meter mahal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penyebab panas lokal di bodi silinder.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seal piston bocor terus karena menganggap cukup menambah waktu siklus.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Viskositas Fluida dan Beban Mekanis Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan perlambatan akibat oli kental/dingin dari gesekan rel panduan mekanis yang kering atau macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perlambatan akibat oli kental/dingin dari gesekan rel panduan mekanis yang kering atau macet.</p>
  <h4>Poin bahasan</h4><p>Beban mekanis macet (bearing aus, rel kotor, baut mounting tidak sejajar) menaikkan tekanan kerja sambil memperlambat langkah. Sebaliknya, oli dingin kental menaikkan rugi gesek seluruh sistem secara seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan gesekan mekanis menuntut tekanan p_beban lebih tinggi sehingga makin mendekati ambang buka relief valve (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ciri beban macet: tekanan naik mendekati relief + kecepatan turun + bunyi mengerang mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat piston dilepas dari kait mekanisnya, silinder melaju mulus normal sehingga kerusakan dipastikan terletak pada bantalan linier meja kerja yang seret. Latihan: sebutkan ciri khas bila pelambatan justru terjadi akibat oli terlalu encer panas.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan masalah mekanis vs daya fluida.</p>
  <h4>Keterkaitan</h4><p>Mendukung sinergi perawatan dengan tim mekanik.</p>
  <h4>Kesalahan umum</h4><p>Membongkar unit katup hidrolik mahal ketika masalah sebenarnya hanya rel geser meja kering tak berpelumas.</p>
  </details>
  <details>
  <summary><h3>E. Gerak Silinder Tersendat (Stick-Slip) dan Udara Terjebak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghilangkan gerak melompat-lompat akibat gelembung udara di dalam oli hidrolik atau penyetelan meter-in.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan gerak melompat-lompat akibat gelembung udara di dalam oli hidrolik atau penyetelan meter-in.</p>
  <h4>Poin bahasan</h4><p>Oli hidrolik hampir tak kompresibel, tetapi sedikit saja kantong udara terjebak di puncak silinder menjadikannya bersifat pegas elastis. Hal ini menghasilkan getaran gerak tersendat (spongy/jerky) terutama saat mulai bergerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompresibilitas udara sekitar 20.000 kali lebih besar dari oli mineral bersih (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan perbaikan: lakukan bleeding udara dari titik tertinggi silinder/manifold pada tekanan rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder hidrolik baru yang langsung diuji bergetar keras segera bergerak halus setelah teknisi mengendurkan baut bleed di ujung tutup atas hingga gelembung buih berhenti keluar. Latihan: sebutkan lokasi terbaik memasang katup pembuang udara otomatis pada silinder horizontal panjang.</p>
  <h4>Batas Cakupan</h4><p>Solusi praktis udara terjebak.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari stick-slip gesekan kering pada Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira silinder bergetar pasti disebabkan seal baru terlalu ketat sehingga mengamplas dinding barel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Troubleshooting: Kebocoran Eksternal dan Internal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik deteksi, klasifikasi tingkat kebocoran, dan perbaikan permanen sambungan bocor.</p>
  <details>
  <summary><h3>A. Klasifikasi Tingkat Kebocoran Oli dan Udara</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan rembesan lembap (sweating), tetesan berkala, hingga aliran kontinu untuk prioritas perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rembesan lembap (sweating), tetesan berkala, hingga aliran kontinu untuk prioritas perbaikan.</p>
  <h4>Poin bahasan</h4><p>Tidak semua kebocoran menuntut henti lini seketika, tetapi semua wajib dicatat dan dijadwalkan. Rembesan tipis dipantau, tetesan reguler diperbaiki saat jeda shift, dan semburan aktif wajib langsung dihentikan demi keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas perbaikan menggabungkan risiko keselamatan (injeksi/terpeleset), dampak lingkungan, dan biaya energi (ISO 4413:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala lapangan: Kelas 1 (lembap), Kelas 2 (tetesan menumpuk), Kelas 3 (menetes jatuh), Kelas 4 (mengalir/menyembur).</p>
  <h4>Contoh &amp; latihan</h4><p>Kebocoran Kelas 3 di selang manifold 180 bar dapat menghabiskan puluhan liter oli per minggu dan langsung dinaikkan status menjadi perbaikan segera. Latihan: mengapa kebocoran udara Kelas 3 tidak meninggalkan noda tetapi tetap merugikan besar?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi prioritas pemeliharaan dasar.</p>
  <h4>Keterkaitan</h4><p>Mendukung logbook inspeksi harian Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebocoran Kelas 2 sampai selang akhirnya pecah total saat puncak produksi.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Kebocoran Udara dengan Air Sabun dan Detektor Ultrasonik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menemukan titik bocor tak terlihat pada fitting push-in, seal FRL, dan silinder pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan titik bocor tak terlihat pada fitting push-in, seal FRL, dan silinder pneumatik.</p>
  <h4>Poin bahasan</h4><p>Di pabrik bising, telinga manusia hanya mampu mendengar kebocoran udara besar. Semprotan air sabun menghasilkan gelembung jelas pada lubang mikro, sedangkan detektor ultrasonik menangkap desis frekuensi tinggi (40 kHz) dari jarak beberapa meter.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit kebocoran ultrasonik efektif mengidentifikasi kebocoran 10–30% total pemakaian udara terkompresi pabrik (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat: beri label tag bernomor di setiap titik bocor saat mesin diam bertekanan, ukur estimasi ukuran lubang, lalu jadwalkan perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Survei 2 jam dengan air sabun di satu lini pengepakan menemukan 14 fitting push-in bocor dengan rugi total sekitar 95 NL/min. Latihan: hitung total biaya kebocoran tahunan jika 1 NL/min setara Rp45.000/tahun.</p>
  <h4>Batas Cakupan</h4><p>Teknik deteksi praktis lapangan; audit energi pabrik lengkap di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan lubang bocor Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengecek kebocoran hanya saat seluruh kompresor dan mesin sedang berisik beroperasi penuh.</p>
  </details>
  <details>
  <summary><h3>C. Penyebab Utama Kebocoran Fitting: Over-Torque vs Kurang Kencang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan torsi pengencangan standar untuk fitting tirus (NPT/BSPT), lurus ber-O-ring (BSPP/ORB), dan JIC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan torsi pengencangan standar untuk fitting tirus (NPT/BSPT), lurus ber-O-ring (BSPP/ORB), dan JIC.</p>
  <h4>Poin bahasan</h4><p>Mengencangkan ulir tirus secara brutal meretakkan bodi aluminium katup, sedangkan mengencangkan fitting flare JIC berlebihan merusak bibir kerucut. Gunakan dua kunci pas (back-up wrench) dan ikuti tabel torsi pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Segel fitting paralel mengandalkan O-ring/bonded seal, bukan gaya jepit ulir logam (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan instalasi: gunakan sealant PTFE hanya pada ulir tirus (mulai ulir kedua); hindari pita PTFE pada fitting O-ring atau JIC.</p>
  <h4>Contoh &amp; latihan</h4><p>Sisa sobekan pita PTFE yang masuk lewat ulir pertama sering menyangkut di lubang jarum katup kontrol kecepatan. Latihan: mengapa O-ring bekas sebaiknya diganti baru setiap kali sambungan dibongkar?</p>
  <h4>Batas Cakupan</h4><p>Praktik perakitan sambungan dasar.</p>
  <h4>Keterkaitan</h4><p>Menurunkan tingkat kebocoran berulang Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melilitkan pita teflon tebal pada fitting JIC 37 derajat yang menyegel di bidang kerucut logamnya.</p>
  </details>
  <details>
  <summary><h3>D. Kerusakan Seal Batang Silinder dan Wiper Ring</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali penyebab rembesan oli di sekitar batang piston akibat barel/batang tergores atau tidak sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali penyebab rembesan oli di sekitar batang piston akibat barel/batang tergores atau tidak sejajar.</p>
  <h4>Poin bahasan</h4><p>Seal batang yang selalu bocor kembali meski baru diganti biasanya disebabkan permukaan krom batang piston tergores, cacat tekuk akibat benturan alat, atau beban samping tinggi yang merusak bushing pemandu.</p>
  <h4>Definisi &amp; notasi</h4><p>Integritas lapisan krom keras batang piston (Ra umum 0,1–0,4 µm) menentukan umur pakai seal elastomer (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan wajib saat ganti seal: raba batang (kondisi 0 bar) untuk mendeteksi goresan tajam, cek kelurusan, dan ganti wiper ring bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti seal batang 3 kali dalam 4 bulan terhenti setelah ditemukan goresan percikan las kecil pada batang krom yang selalu menyayat bibir seal. Latihan: sebutkan fungsi utama wiper ring di sisi paling luar tutup silinder.</p>
  <h4>Batas Cakupan</h4><p>Pemecahan masalah seal dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahaya beban samping Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang seal baru melewati ujung ulir tajam batang piston tanpa selongsong pelindung sehingga bibir seal langsung robek.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi Kebocoran Internal Katup Kontrol Arah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan apakah katup spool mengalami keausan silang antara port suplai, port kerja, dan port buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan apakah katup spool mengalami keausan silang antara port suplai, port kerja, dan port buang.</p>
  <h4>Poin bahasan</h4><p>Pada katup hidrolik maupun pneumatik, bila udara/oli terus merembes keluar dari port buang atau membuat silinder merayap bergerak sendiri (drifting) saat katup di posisi netral, dudukan poppet atau O-ring spool sudah aus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian drift silinder memisahkan kebocoran spool katup dari kebocoran seal piston (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara uji: kunci port kerja dengan sumbat tekanan; jika silinder diam, bocor ada di katup; jika tetap merayap, bocor ada di seal piston.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder penjepit yang perlahan melonggar saat posisi katup 5/3 closed center dipastikan mengalami kebocoran O-ring spool karena saat port kerja disumbat posisi bertahan kokoh. Latihan: sebutkan risiko keselamatan jika silinder vertikal mengalami drifting.</p>
  <h4>Batas Cakupan</h4><p>Diagnosis kebocoran dalam katup dasar.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pemeriksaan internal Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti seluruh silinder mahal padahal sumber drifting hanya O-ring katup 5/3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Troubleshooting: Panas Berlebih (Overheating) pada Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tabel pelacakan akar panas berlebih mulai dari efisiensi pendingin hingga kebocoran internal tersembunyi.</p>
  <details>
  <summary><h3>A. Memeriksa Kapasitas Pembuangan Panas vs Beban Siklus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan panas yang dihasilkan unit hidrolik terhadap kapasitas kipas atau air pendingin (oil cooler).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan panas yang dihasilkan unit hidrolik terhadap kapasitas kipas atau air pendingin (oil cooler).</p>
  <h4>Poin bahasan</h4><p>Jika temperatur oli naik lambat sepanjang hari dan melebihi 65 C, ada dua kemungkinan besar: sumber panas internal bertambah besar (kebocoran/relief) atau kemampuan buang panas pendingin menurun (sirip berdebu, kipas mati, air kerak).</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan termal tercapai saat laju pembangkitan panas sama dengan laju pembuangan panas Q_gen = Q_reject (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat pendingin: ukur selisih suhu pipa masuk dan keluar cooler (Delta_T sehat biasanya 5–12 C).</p>
  <h4>Contoh &amp; latihan</h4><p>Unit hidrolik yang tiba-tiba stabil di 74 C memiliki suhu masuk cooler 72 C dan keluar 71 C; pembersihan debu berminyak di sirip radiator langsung mengembalikan temperatur ke 52 C. Latihan: sebutkan tanda jika katup air pendingin tertutup atau berkerak kapur.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi termal operasional dasar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti dasar temperatur Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menambah kapasitas tangki oli tanpa memperbaiki pendingin kotor atau kebocoran relief.</p>
  </details>
  <details>
  <summary><h3>B. Mencari Titik Panas Tersembunyi Menggunakan Termometer IR</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan suhu tiap komponen di blok manifold untuk menangkap jalur pintas bertekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan suhu tiap komponen di blok manifold untuk menangkap jalur pintas bertekanan tinggi.</p>
  <h4>Poin bahasan</h4><p>Setiap kali oli mengalir melewati celah sempit bertekanan tinggi tanpa melakukan kerja, suhu logam tepat di hilir celah tersebut melonjak tajam dibanding jalur lain. Pindai relief valve, sequence valve, dan bodi silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan temperatur lokal ΔT ≈ Δp_bar / (rho · c_p) ≈ 0,06 C per bar untuk oli mineral (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila Δp = 150 bar terbuang seluruhnya di satu katup, suhu lokal oli di hilir katup langsung naik sekitar 9 C melampaui suhu suplai.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil pindai IR menunjukkan port T relief valve utama bersuhu 84 C sedangkan seluruh blok manifold di 51 C — bukti kuat relief valve bocor pintas terus-menerus. Latihan: bagaimana mengatasi pantulan mengkilap pipa baja krom saat memakai termometer IR?</p>
  <h4>Batas Cakupan</h4><p>Diagnostik termal lapangan cepat.</p>
  <h4>Keterkaitan</h4><p>Alat ukur utama dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh langsung bodi katup hidrolik overheating dengan tangan telanjang untuk memeriksa panas.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Viskositas Salah (Terlalu Kental vs Terlalu Encer)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan bagaimana kesalahan memilih grade ISO VG menaikkan gesekan fluida maupun kebocoran internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kesalahan memilih grade ISO VG menaikkan gesekan fluida maupun kebocoran internal.</p>
  <h4>Poin bahasan</h4><p>Oli yang terlalu kental (misal ISO VG 100 di ruang dingin) menaikkan rugi gesek pipa dan memaksa pompa bekerja lebih berat menghasilkan panas. Sebaliknya, oli terlalu encer (ISO VG 22 di sistem panas) meningkatkan kebocoran dalam yang juga memanaskan oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan grade viskositas ISO VG wajib mengikuti rentang temperatur operasi dan rekomendasi pabrikan pompa (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilihan paling umum sistem industri suhu 40–55 C adalah ISO VG 46 (atau ISO VG 32/68 sesuai spesifikasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi yang keliru menambah 40 L oli roda gigi VG 220 ke tangki hidrolik VG 46 menyebabkan lonjakan panas dan suara kavitasi berat dalam 30 menit. Latihan: mengapa viskositas terlalu encer memperburuk kebocoran internal pompa?</p>
  <h4>Batas Cakupan</h4><p>Diagnosa kesesuaian fluida.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pelabelan ISO 4413:2010 Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mencampur beberapa merek dan grade oli berbeda tanpa memeriksa kompatibilitas aditif.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Level Oli Rendah pada Waktu Tinggal Tangki</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung pengaruh berkurangnya volume oli terhadap waktu pelepasan panas dan udara di dalam tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh berkurangnya volume oli terhadap waktu pelepasan panas dan udara di dalam tangki.</p>
  <h4>Poin bahasan</h4><p>Tangki hidrolik berfungsi membuang panas lewat dindingnya dan memberi waktu bagi gelembung udara naik ke permukaan. Bila level oli turun separuh akibat kebocoran, waktu tinggal (residence time) anjlok dan temperatur naik drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume tangki standar umumnya dirancang sekitar 3 hingga 5 kali debit pompa per menit (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_tinggal = V_oli_aktual / Q_pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa 30 L/min dengan tangki 120 L memiliki waktu tinggal 4 menit; bila bocor menyisakan 60 L, waktu tinggal jatuh ke 2 menit sehingga busa tidak sempat pecah dan suhu meroket. Latihan: sebutkan dampak lain jika tangki diletakkan rapat di sudut sempit tanpa aliran udara.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kapasitas tangki operasional.</p>
  <h4>Keterkaitan</h4><p>Melengkapi inspeksi level Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit hidrolik beroperasi terus dengan level oli tepat di batas minimum kaca intip.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Sistem Rangkaian Unloading Saat Mesin Idle</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan pompa tidak membuang oli lewat relief valve ketika tidak ada silinder yang sedang bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pompa tidak membuang oli lewat relief valve ketika tidak ada silinder yang sedang bergerak.</p>
  <h4>Poin bahasan</h4><p>Pada unit dengan pompa volume tetap (fixed displacement), selama mesin berhenti menunggu benda kerja, katup pengarah posisi netral (tandem/open center) atau katup unloading wajib mengembalikan aliran pompa ke tangki bertekanan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Bekerja pada tekanan unloading (~5–15 bar) menghemat lebih dari 85% daya panas dibanding terus menahan tekanan relief penuh (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek saat idle: pastikan jarum manometer utama turun rendah ketika tidak ada perintah gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Koordinator menemukan katup tandem 4/3 macet bergeser sedikit sehingga aliran idle tertahan di 140 bar, memanaskan oli sampai 79 C hanya dalam 2 jam. Latihan: hitung panas terbuang (kW) pada aliran 20 L/min bila tekanan idle 10 bar vs 150 bar.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan efisiensi siklus idle.</p>
  <h4>Keterkaitan</h4><p>Menggunakan rumus daya panas Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai katup 4/3 closed center pada pompa debit tetap tanpa memasang katup unloading terpisah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Troubleshooting: Noise, Getaran Abnormal, dan Kerusakan Dini</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum identifikasi bunyi dengung, ketukan, dan desis untuk mencegah kerusakan fatal pompa dan katup.</p>
  <details>
  <summary><h3>A. Peta Bunyi Pompa Hidrolik: Kavitasi, Aerasi, dan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan suara kerikil (kavitasi), desis buih (aerasi), dan ketukan teratur (bantalan/kopling rusak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan suara kerikil (kavitasi), desis buih (aerasi), dan ketukan teratur (bantalan/kopling rusak).</p>
  <h4>Poin bahasan</h4><p>Telinga terlatih dapat membedakan tiga pola suara utama pompa. Kavitasi terdengar kasar seperti batu kerikil di dalam logam, aerasi terdengar seperti bunyi berderak halus disertai busa oli di tangki, sedangkan kerusakan mekanis seirama putaran poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji cepat aerasi: oleskan sedikit oli atau krim cukur di sekitar sambungan isap dan seal poros pompa saat berjalan; bila suara seketika mereda, titik tersebut menghisap udara luar (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola suara: Kerikil tajam = kavitasi; Berisik + busa tangki = aerasi; Ketukan ritmis = bantalan/kopling.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah meneteskan oli pada flensa pipa isap, suara kasar pompa hilang selama 10 detik, membuktikan gasket isap bocor mengisap udara masuk. Latihan: sebutkan dampak jangka panjang membiarkan pompa berjalan dalam kondisi kavitasi ringan.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik akustik dasar pompa.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti teori Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyetel kekencangan baut dudukan pompa ketika suara kasar sebenarnya berasal dari strainer isap tersumbat.</p>
  </details>
  <details>
  <summary><h3>B. Bunyi Dengung (Chattering) pada Relief Valve</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mendiagnosis osilasi tekanan cepat yang menimbulkan suara gemeretak nyaring di katup pengaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis osilasi tekanan cepat yang menimbulkan suara gemeretak nyaring di katup pengaman.</p>
  <h4>Poin bahasan</h4><p>Relief valve bisa berosilasi membuka-menutup ratusan kali per detik akibat pegas lemah, dudukan aus, udara terjebak, atau resonansi dengan volume pipa. Getaran ini menghancurkan dudukan logam dengan cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Chattering relief valve memicu gelombang lonjakan tekanan yang mempercepat pecahnya selang dan kerusakan manometer (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: kendurkan sedikit baut setelan relief lalu kembalikan ke posisi semula; buang udara terjebak; periksa ukuran pipa drain.</p>
  <h4>Contoh &amp; latihan</h4><p>Suara teriakan melengking saat beban mencapai tekanan puncak mereda seketika setelah udara terjebak di port pilot relief valve dibuang. Latihan: sebutkan alasan lain memakai pipa drain terlalu panjang dan sempit pada relief tipe pilot.</p>
  <h4>Batas Cakupan</h4><p>Gangguan stabilitas katup tekanan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan water hammer Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan relief valve terus bergetar kencang karena menganggap hanya suara biasa saat tekanan penuh.</p>
  </details>
  <details>
  <summary><h3>C. Getaran Kuat Akibat Misalignment Motor–Pompa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa kelurusan sumbu poros motor listrik dan pompa hidrolik yang memicu bunyi dan keausan seal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelurusan sumbu poros motor listrik dan pompa hidrolik yang memicu bunyi dan keausan seal.</p>
  <h4>Poin bahasan</h4><p>Meskipun kopling fleksibel dapat menoleransi ketidaksejajaran sangat kecil, kesalahan sudut atau offset yang terlalu besar menimbulkan beban radial berat pada bantalan depan pompa dan mengoyak karet kopling cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidaksejajaran poros (misalignment) menjadi penyebab umum patahnya poros pompa dan kebocoran seal poros depan (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi umum kopling elastomer: periksa dengan penggaris lurus/feeler gauge atau dial indicator sesuai katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian dua kali karet spider kopling dalam 3 bulan terhenti setelah ditemukan ketebalan shim di bawah kaki motor kiri kurang 1,5 mm. Latihan: sebutkan gejala visual pada kopling elastomer yang menandakan misalignment berat.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan kelurusan mekanis dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan getaran pipa Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut dudukan pompa paksa untuk &#x27;menarik&#x27; poros yang tidak sejajar agar masuk ke kopling.</p>
  </details>
  <details>
  <summary><h3>D. Bunyi Ledakan / Ketukan (Decompression Shock)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah benturan keras di pipa balik saat silinder besar bertekanan tinggi tiba-tiba beralih langkah mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah benturan keras di pipa balik saat silinder besar bertekanan tinggi tiba-tiba beralih langkah mundur.</p>
  <h4>Poin bahasan</h4><p>Pada silinder press besar dengan volume oli 50 L pada 200 bar, energi elastis kompresibilitas oli dilepas seketika begitu katup 4/3 berpindah. Ini menghasilkan suara ledakan tumpul (bang) yang menggetarkan seluruh rangka mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kompresibilitas oli E_c = 0,5 · V · p^2 / Beta; semakin besar volume dan tekanan semakin kuat kejutannya (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi teknis: pasang katup decompression (throttle bertahap) atau beri jeda transisi posisi netral sebelum membuka jalur balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan jeda dekompresi 0,3 s memakai orifis kecil sebelum membuka penuh katup arah menghilangkan suara dentuman keras mesin press 200 ton. Latihan: mengapa masalah dekompresi jarang terasa pada silinder kecil berlangkah pendek?</p>
  <h4>Batas Cakupan</h4><p>Mitigasi kejut pelepasan tekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Terkait pengendalian lonjakan tekanan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bunyi dentuman rangka sampai akhirnya sambungan pipa baja las retak bocor.</p>
  </details>
  <details>
  <summary><h3>E. Bunyi Impulsif dan Dengung Koil Solenoid Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali bunyi dengung 50/60 Hz pada solenoid AC yang kotor dan desis bocor di port buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bunyi dengung 50/60 Hz pada solenoid AC yang kotor dan desis bocor di port buang.</p>
  <h4>Poin bahasan</h4><p>Pada solenoid AC, jika inti besi tidak dapat menutup rapat karena debu atau tegangan turun, arus naik drastis dan timbul suara dengung keras. Di sisi udara, muffler yang lepas atau pecah menimbulkan ledakan bising setiap kali silinder berpindah.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengung solenoid AC menandakan celah udara tersisa pada inti magnet yang berisiko membakar lilitan koil (ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan: matikan daya, bongkar dan bersihkan inti plunger dari sisa oli/debu; pastikan muffler utuh terpasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti satu muffler G1/4 pecah dan membersihkan plunger solenoid 220 VAC menghilangkan suara bising mengganggu sekaligus menurunkan suhu koil dari 88 C ke 49 C. Latihan: sebutkan mengapa solenoid DC tidak menimbulkan suara dengung 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik bising komponen pneumatik dan solenoid.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan solenoid Buku 11 dengan keselamatan bising Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan solenoid AC berdengung keras berhari-hari sampai kumparan terbakar dan menimbulkan asap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Troubleshooting Terpadu: Hidrolik dan Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan enam langkah diagnosis pada tiga skenario gangguan nyata di lantai produksi.</p>
  <details>
  <summary><h3>A. Kasus 1: Press Hidrolik Lemah Saat Siang Hari</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memecahkan masalah kombinasi penurunan tekanan bertahap dan panas tinggi pada mesin press 150 ton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecahkan masalah kombinasi penurunan tekanan bertahap dan panas tinggi pada mesin press 150 ton.</p>
  <h4>Poin bahasan</h4><p>Gejala: pagi hari (suhu 35 C) mesin menekan normal 180 bar, tetapi pukul 13.00 (suhu 76 C) tekanan mentok di 135 bar dan bunyi pompa agak kasar. Data menunjukkan sirip pendingin oli tertutup debu serbuk gergaji dan oli sudah gelap pekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Interaksi panas berlebih → viskositas turun → kebocoran internal meningkat → tekanan puncak gagal tercapai (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Akar masalah ganda: sirip cooler mampet + oli teroksidasi lewat batas umur pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Tindakan: bersihkan pendingin, uji temperatur stabil kembali ke 52 C, lalu ganti oli ISO VG 46 berikut elemen filter balik; tekanan puncak kembali normal 180 bar. Latihan: mengapa masalah selalu memburuk di siang hari bukan saat pagi dingin?</p>
  <h4>Batas Cakupan</h4><p>Studi kasus diagnostik terpadu.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 7, Bab 10, dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti pompa baru tanpa membersihkan radiator cooler dan mengganti oli rusak.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Lini Pneumatik Melambat Saat Dua Stasiun Jalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menemukan hambatan suplai bersama ketika beban puncak dua cabang aktif serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan hambatan suplai bersama ketika beban puncak dua cabang aktif serentak.</p>
  <h4>Poin bahasan</h4><p>Gejala: tiap stasiun bekerja cepat bila dijalankan sendiri, tetapi begitu stasiun 1 dan stasiun 2 bergerak bersamaan, silinder keduanya melambat hampir separuh. Tekanan di kompresor terbaca stabil 7,0 bar.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan tekanan dinamis di saluran distribusi bersama menjadi akar gejala interaksi antar stasiun (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji: bandingkan manometer di hulu vs hilir filter FRL utama saat kedua stasiun maju serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Terukur 6,9 bar sebelum FRL dan jatuh ke 3,9 bar tepat sesudah FRL; ditemukan elemen filter 5 mikron yang tidak pernah diganti 3 tahun dan selang cabang hanya ID 6 mm. Latihan: sebutkan ukuran perbaikan paling efektif untuk menghilangkan jatuh tekan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus jaringan pneumatik cabang.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 10 dan Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Membeli kompresor tambahan mahal padahal sumber rugi hanya filter kotor dan selang sempit.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Silinder Penjepit Drifting Saat Posisi Tahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan secara aman apakah kehilangan gaya jepit berasal dari seal silinder, PO check, atau katup 4/3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara aman apakah kehilangan gaya jepit berasal dari seal silinder, PO check, atau katup 4/3.</p>
  <h4>Poin bahasan</h4><p>Gejala: setelah menjepit benda selama 20 detik, gaya jepit turun drastis dan jarum manometer cabang merosot dari 120 bar ke 60 bar. Penutup mesin aman sudah terpasang dan uji kebocoran luar tidak menemukan tetesan.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode isolasi bertahap memisahkan bocor eksternal, bocor seal piston, dan bocor dudukan katup (ISO 4413:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan uji: tutup keran isolasi antara PO check dan silinder; amati penurunan jarum manometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Jarum tekanan tetap turun cepat meski jalur ke PO check tertutup, sehingga silinder dipastikan bocor bypass internal; pembongkaran menemukan satu cincin O-ring cadangan terpotong saat servis sebelumnya. Latihan: alat pengaman apa yang wajib dipasang sebelum membongkar silinder beban berat?</p>
  <h4>Batas Cakupan</h4><p>Studi kasus isolasi kebocoran dalam.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2, Bab 3, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengganti PO check valve dan katup 4/3 secara acak tanpa melakukan uji isolasi port.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Katup Solenoid Aktif Tetapi Silinder Tidak Bergerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menelusuri gangguan lintas domain listrik-udara menggunakan prinsip pemisahan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri gangguan lintas domain listrik-udara menggunakan prinsip pemisahan cepat.</p>
  <h4>Poin bahasan</h4><p>Gejala: operator menekan Start, lampu LED konektor katup 5/2 menyala terang, tetapi silinder pendorong diam. Tidak ada bunyi buang udara terdengar.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur manual override dalam 10 detik membagi area masalah antara aktuator elektrikal dan sistem mekanis-udara (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekan override → bila gerak berarti koil putus/inti kotor; bila tetap diam berarti udara tertutup/tekanan kurang/mekanis macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika manual override ditekan, silinder tetap tidak bergerak; pembacaan manometer FRL masih 6 bar namun ternyata katup flow control meter-out di ujung silinder tertutup rapat oleh teknisi sebelumnya. Latihan: sebutkan dampak membiarkan flow control tanpa kenop pengunci setelan.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus lintas domain elektro-pneumatik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 dengan Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Mengganti solenoid dan kartu PLC saat akar masalah hanya katup jarum flow control tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Laporan Root Cause Singkat untuk Pencegahan Ulang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum hasil investigasi kasus agar pelajaran kerusakan dibagikan ke seluruh shift perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum hasil investigasi kasus agar pelajaran kerusakan dibagikan ke seluruh shift perawatan.</p>
  <h4>Poin bahasan</h4><p>Setiap kali gangguan besar selesai, tulis satu halaman ringkas berisi gejala awal, bukti ukur, akar masalah sejati, perbaikan yang dilakukan, serta tindakan pencegahan agar kegagalan serupa tidak terulang pada mesin kembar lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan koreksi terstruktur menghentikan siklus perbaikan berulang (firefighting) di lantai produksi (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format 5 baris: Gejala | Bukti Ukur | Akar Masalah | Perbaikan | Pencegahan Permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbagi laporan kasus filter FRL mampet mendorong tim perawatan menambahkan jadwal inspeksi filter seragam di seluruh 12 stasiun pabrik. Latihan: sebutkan mengapa lampiran foto kerusakan seal atau termogram IR sangat membantu laporan.</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi ringkas operasional; analisis FMEA formal ada di rumpun Analisis Kegagalan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke manajemen pemeliharaan preventif Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menutup tiket perawatan hanya dengan menulis &#x27;Sudah diperbaiki, mesin jalan&#x27; tanpa mencatat akar masalah.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Uji Cepat Diagnosa Lintas Komponen (Troubleshooting Matrix)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun tabel ringkas hubungan gejala utama terhadap tiga penyebab paling sering untuk respons darurat cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ringkas hubungan gejala utama terhadap tiga penyebab paling sering untuk respons darurat cepat.</p>
  <h4>Poin bahasan</h4><p>Memiliki matriks satu halaman yang menempel di pintu panel memangkas waktu berpikir saat tekanan produksi tinggi. Matriks memetakan gejala tekanan hilang, lambat, panas, bocor, dan bising ke langkah pemeriksaan pertama yang paling mungkin.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks diagnostik terstruktur mempercepat penerapan metode half-split bagi teknisi junior (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format matriks: Gejala | Cek Pertama (Murah/Cepat) | Cek Kedua | Penyebab Umum.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gejala &#x27;panas berlebih + tekanan turun siang hari&#x27;, baris cek pertama langsung menunjuk pembersihan sirip cooler dan pembacaan suhu lokal relief valve memakai termometer IR. Latihan: buat satu baris matriks untuk gejala &#x27;silinder pneumatik bergerak terbalik dari perintah&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan bantu cepat di lantai produksi.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 10 hingga Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan panduan diagnostik hanya dalam bentuk buku tebal di lemari kantor manajer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Preventive Maintenance (PM) Terjadwal untuk Daya Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun jadwal perawatan berkala harian, bulanan, dan tahunan guna menjaga keandalan sistem hidrolik dan pneumatik.</p>
  <details>
  <summary><h3>A. Perawatan Harian Operator (Autonomous Care)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan rutinitas pengecekan 5 menit setiap pergantian shift tanpa membongkar komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan rutinitas pengecekan 5 menit setiap pergantian shift tanpa membongkar komponen.</p>
  <h4>Poin bahasan</h4><p>Pekerjaan harian yang paling efektif meliputi pembacaan manometer kerja, kaca level oli, temperatur tangki, pembuangan air mangkuk FRL (jika manual), dan pengamatan bunyi/tetesan baru di sekitar mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencegahan dini oleh operator menangkap penyimpangan kecil sebelum berubah menjadi kerusakan besar (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Durasi kurang dari 5 menit; catat di kartu cek mesin (tanda hijau = normal, merah = lapor teknisi).</p>
  <h4>Contoh &amp; latihan</h4><p>Tindakan operator mencatat kenaikan temperatur oli bertahap dari 48 C ke 60 C selama 4 hari memberi waktu teknisi menjadwalkan pembersihan cooler saat akhir pekan. Latihan: sebutkan tiga hal yang tidak boleh dikerjakan operator tanpa prosedur LOTO.</p>
  <h4>Batas Cakupan</h4><p>Dasar perawatan harian operator; program TPM menyeluruh ada di rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan inspeksi pra-start Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kartu cek diisi asal centang hijau tanpa melihat mesin fisik sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Jadwal Mingguan dan Bulanan Teknisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merinci tugas pembersihan sirip pendingin, cek kondisi selang, indikator clogging, dan uji fungsi E-stop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merinci tugas pembersihan sirip pendingin, cek kondisi selang, indikator clogging, dan uji fungsi E-stop.</p>
  <h4>Poin bahasan</h4><p>Secara mingguan hingga bulanan, teknisi memeriksa indikator filter, membersihkan kisi radiator udara/oli, menguji pengoperasian drain otomatis, memeriksa tegangan klem pipa, dan mendengarkan kebocoran udara saat jam istirahat.</p>
  <h4>Definisi &amp; notasi</h4><p>Inspeksi bulanan menjaga efisiensi pendinginan dan kebersihan fluida sesuai target ISO 4406 dan ISO 8573-1 (ISO 4413:2010; ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Item bulanan: 1. Uji proof-test E-stop &amp; guard; 2. Cek seluruh muffler; 3. Audit selang aus; 4. Cek gas pre-charge akumulator.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan bulanan menemukan satu selang fleksibel mulai bergesekan dengan baut rangka dan segera dilapisi spiral wrap sebelum pecah. Latihan: mengapa pemeriksaan pre-charge nitrogen akumulator wajib memakai alat charging kit resmi?</p>
  <h4>Batas Cakupan</h4><p>Rencana PM bulanan praktis.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip keselamatan Bab 3–5.</p>
  <h4>Kesalahan umum</h4><p>Menunda tugas PM bulanan berbulan-bulan karena jadwal produksi sedang padat.</p>
  </details>
  <details>
  <summary><h3>C. Jadwal Tahunan: Penggantian Elemen Filter, Oli, dan Selang Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan penggantian preventif berbasis jam kerja dan hasil analisis kondisi oli laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan penggantian preventif berbasis jam kerja dan hasil analisis kondisi oli laboratorium.</p>
  <h4>Poin bahasan</h4><p>Alih-alih mengganti oli hanya berdasarkan tanggal kalender, padukan jam kerja (mis. 2.000–4.000 jam) dengan sampel uji lab oli (viskositas, kadar air, ISO 4406, dan keausan logam). Elemen filter selalu diganti mengikuti indikator clogging atau jadwal tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeliharaan berbasis kondisi (condition-based) menghindari pembuangan oli sehat sekaligus mencegah oli rusak terus dipakai (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan ganti: Filter udara/oli tiap 1 tahun atau saat indikator merah; evaluasi ganti oli berdasarkan hasil lab.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji sampel oli tahunan membuktikan oli tangki 500 L masih sehat (17/15/12, air 120 ppm) sehingga cukup difiltrasi halus ulang tanpa biaya buang limbah baru. Latihan: sebutkan dua parameter sampel oli yang langsung menuntut penggantian oli segera.</p>
  <h4>Batas Cakupan</h4><p>Dasar perawatan tahunan unit daya fluida; strategi RCM lengkap berada di rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Memperpanjang umur komponen hidrolik dan pneumatik.</p>
  <h4>Kesalahan umum</h4><p>Mengisi ulang oli baru ke tangki kotor penuh lumpur tanpa menguras dan membersihkan dasar tangki.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Pengambilan Sampel Oli yang Bersih dan Representatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan teknik sampling agar debu luar tidak mengotori botol uji laboratorium dan menipu hasil ISO 4406.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik sampling agar debu luar tidak mengotori botol uji laboratorium dan menipu hasil ISO 4406.</p>
  <h4>Poin bahasan</h4><p>Botol sampel harus bersih bersertifikat lab. Ambil sampel dari titik uji tekanan aktif (aliran turbulen di jalur kembali/tekanan saat temperatur kerja normal), bukan dari keran drain dasar tangki yang penuh endapan mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Sampel diambil dari jalur sirkulasi aktif pada temperatur kerja setelah membuang aliran awal sekitar 200–300 mL (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: Bersihkan ujung valve → Buka alir bilas → Isi botol 80% → Tutup cepat → Beri label tanggal &amp; jam kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel yang diambil dari dasar tangki menghasilkan kode palsu 23/21/18 akibat endapan karat mati sehingga teknisi hampir membuang oli yang sebenarnya masih bersih. Latihan: mengapa botol sampel harus diisi sekitar 80% penuh dan bukan 100% luber?</p>
  <h4>Batas Cakupan</h4><p>Tata cara dasar pengambilan sampel minyak.</p>
  <h4>Keterkaitan</h4><p>Mendukung akurasi evaluasi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai botol air mineral bekas untuk menampung sampel uji kebersihan partikel ISO 4406.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan Suku Cadang Kritis dan Seal Kit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyimpan karet seal, elemen filter, dan selang cadangan dengan benar agar tidak mengeras rusak di gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan karet seal, elemen filter, dan selang cadangan dengan benar agar tidak mengeras rusak di gudang.</p>
  <h4>Poin bahasan</h4><p>Komponen elastomer (O-ring, seal piston, bladder akumulator, dan selang karet) mengalami penuaan oleh ozon, cahaya UV, panas tinggi, dan tekanan tindihan. Simpan di plastik gelap sejuk menurut aturan masa simpan ISO 2230 (FIFO).</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem FIFO (First In First Out) mencegah pemasangan seal tua yang elastisitasnya sudah menurun (ISO 4413:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi simpan ideal: suhu 15–25 C, gelap, bebas motor listrik penghasil ozon, tidak digantung pada paku tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Seal nitril (NBR) yang disimpan 7 tahun di dekat jendela kaca terbuka ditemukan kaku dan retak saat dipasang ke silinder. Latihan: sebutkan empat suku cadang pneumatik yang wajib selalu tersedia di stok bengkel.</p>
  <h4>Batas Cakupan</h4><p>Manajemen dasar suku cadang daya fluida.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan stok elektro-pneumatik Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk selang cadangan bertekanan tinggi dengan beban kotak besi berat di atasnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Audit Energi Ringkas dan Peningkatan Keandalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas peluang penghematan energi dan peningkatan waktu operasi mesin melalui langkah praktis berbasis data.</p>
  <details>
  <summary><h3>A. Memantau Efisiensi Daya Udara Terkompresi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi lima pemborosan terbesar udara tekan: kebocoran, penggunaan salah, tekanan berlebih, jatuh tekan, dan idling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lima pemborosan terbesar udara tekan: kebocoran, penggunaan salah, tekanan berlebih, jatuh tekan, dan idling.</p>
  <h4>Poin bahasan</h4><p>Udara terkompresi adalah salah satu bentuk energi termahal di pabrik karena hanya sekitar 10%–15% daya listrik kompresor yang benar-benar berubah menjadi kerja mekanis berguna. Mengurangi tekanan kerja 1 bar saja dapat menghemat sekitar 6%–7% daya kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan setelan tekanan sumber dari 7,5 bar ke 6,5 bar secara signifikan menurunkan kebocoran dan konsumsi listrik (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus praktis: setiap penurunan tekanan suplai 1 bar menghemat ~6%–7% energi kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik dengan daya kompresor 100 kW yang berhasil menurunkan tekanan dari 7,5 bar ke 6,5 bar (setelah memperbaiki pipa mampet) menghemat ~6,5 kW terus-menerus. Latihan: sebutkan alasan pemakaian udara tekan untuk meniup serbuk lantai harus dibatasi.</p>
  <h4>Batas Cakupan</h4><p>Efisiensi energi operasional dasar.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan perbaikan kebocoran Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan kompresor utama ke 8 bar hanya karena satu mesin di ujung gedung berpipa terlalu sempit.</p>
  </details>
  <details>
  <summary><h3>B. Indikator Keandalan Sederhana: MTBF dan MTTR</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencatat rata-rata selang waktu antar kerusakan (MTBF) dan rata-rata waktu perbaikan (MTTR) unit daya fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat rata-rata selang waktu antar kerusakan (MTBF) dan rata-rata waktu perbaikan (MTTR) unit daya fluida.</p>
  <h4>Poin bahasan</h4><p>Memantau MTBF mengukur seberapa jarang mesin rusak, sedangkan MTTR mengukur seberapa cepat tim berhasil memperbaikinya. Pemasangan test port, label rapi, dan stok suku cadang kritis memangkas nilai MTTR secara nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF = total jam operasi normal dibagi jumlah kegagalan; MTTR = total jam henti perbaikan dibagi jumlah kegagalan (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketersediaan sederhana (Availability) = MTBF / (MTBF + MTTR).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin dengan MTBF 195 jam dan MTTR 5 jam memiliki ketersediaan 195/200 = 97,5%. Latihan: hitung ketersediaan baru apabila stok suku cadang memangkas MTTR menjadi 2 jam.</p>
  <h4>Batas Cakupan</h4><p>Metrik dasar pemantauan kinerja bengkel; manajemen RCM kompleks dibahas di rumpun Manajemen Perawatan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti catatan logbook Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya berfokus mengejar perbaikan cepat tanpa menurunkan jumlah kerusakan berulang.</p>
  </details>
  <details>
  <summary><h3>C. Upgrade Komponen Sederhana untuk Umur Lebih Panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mempertimbangkan penggantian bertahap komponen lemah seperti manometer kering ke gliserin atau fitting plastik ke logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempertimbangkan penggantian bertahap komponen lemah seperti manometer kering ke gliserin atau fitting plastik ke logam.</p>
  <h4>Poin bahasan</h4><p>Selama siklus perbaikan, pilih peningkatan kecil yang bermakna: mengganti manometer jarum kering yang sering rusak dengan tipe berperedam gliserin, memasang drain otomatis di mangkuk FRL tersembunyi, atau menambah pelindung spiral pada selang rawan gesek.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan inkremental pada titik lemah berulang menaikkan keandalan tanpa investasi merombak mesin (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas upgrade: titik yang gagal lebih dari 2 kali dalam setahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti satu buah silinder bore 50 mm tanpa sensor dengan varian magnetik serta bracket aluminium kokoh menghilangkan penyetelan tuas limit switch mekanis mingguan. Latihan: sebutkan satu contoh upgrade kecil untuk mengurangi bising buang.</p>
  <h4>Batas Cakupan</h4><p>Penerapan peningkatan kecil berkelanjutan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke manajemen perubahan teknis Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melakukan modifikasi jalur keselamatan tanpa mencatat perubahan pada gambar skematik.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Awal Tren Anomali dengan Pencatatan Rutin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca pergeseran perlahan pada grafik waktu siklus, temperatur oli, dan arus motor pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca pergeseran perlahan pada grafik waktu siklus, temperatur oli, dan arus motor pompa.</p>
  <h4>Poin bahasan</h4><p>Kegagalan komponen jarang terjadi tanpa tanda. Kenaikan bertahap arus motor pompa, temperatur kerja tangki yang naik 1 C setiap bulan, atau waktu langkah melambat 0,2 s adalah alarm awal keausan yang memberi waktu persiapan perbaikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemantauan tren (trend monitoring) mendeteksi degradasi komponen jauh sebelum melampaui ambang alarm keras (ISO 4413:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan angka operasional bulanan terhadap nilai acuan dasar (baseline) saat commissioning.</p>
  <h4>Contoh &amp; latihan</h4><p>Temperatur stabil unit hidrolik yang perlahan naik dari 49 C (Januari) ke 61 C (Mei) pada beban sama memicu pembersihan pendingin dan pemeriksaan relief sebelum musim panas. Latihan: mengapa nilai baseline commissioning wajib disimpan di berkas mesin?</p>
  <h4>Batas Cakupan</h4><p>Dasar pemantauan prediktif sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data commissioning Bab 19 dengan operasi harian.</p>
  <h4>Kesalahan umum</h4><p>Menunggu mesin berhenti total dengan alarm merah baru mulai melihat data riwayat operasi.</p>
  </details>
  <details>
  <summary><h3>E. Pelatihan Operator dan Budaya Keselamatan Fluida</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membangun kesadaran seluruh tim mengenai bahaya energi tersimpan, injeksi oli, dan pelaporan dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun kesadaran seluruh tim mengenai bahaya energi tersimpan, injeksi oli, dan pelaporan dini.</p>
  <h4>Poin bahasan</h4><p>Teknologi pengaman paling canggih tetap bisa dikalahkan apabila pekerja mengikat tombol pengaman atau melepas pelindung demi mengejar target. Pelatihan singkat praktis tentang risiko injeksi kulit, LOTO, dan kebisingan membangun budaya kerja aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompetensi personel merupakan syarat wajib untuk keselamatan pengoperasian dan perawatan dalam ISO 4413:2010 dan ISO 4414:2010 (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Materi pelatihan inti: 1. Bahaya injeksi &amp; whipping; 2. Penggunaan LOTO 6 langkah; 3. Cek harian; 4. Cara lapor dini.</p>
  <h4>Contoh &amp; latihan</h4><p>Demonstrasi visual potongan karton tertembus semburan bertekanan membuat operator jauh lebih sadar untuk tidak pernah meraba selang bocor dengan tangan. Latihan: sebutkan dua topik keselamatan yang wajib disampaikan kepada teknisi baru.</p>
  <h4>Batas Cakupan</h4><p>Penguatan faktor manusia dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup keterkaitan antara teknis dan budaya aman.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan teknisi magang membongkar manifold hidrolik 200 bar tanpa pengawasan dan verifikasi LOTO.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Manajemen Perubahan, Modifikasi, dan Kepatuhan Ulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengatur langkah pengamanan ketika suatu sistem daya fluida mengalami penggantian komponen atau perubahan fungsi.</p>
  <details>
  <summary><h3>A. Risiko Modifikasi Darurat (Temporary Bypass / Jumper)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari pembiaran selang pintas, sumbat pengaman, atau bypass interlock setelah perbaikan darurat selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pembiaran selang pintas, sumbat pengaman, atau bypass interlock setelah perbaikan darurat selesai.</p>
  <h4>Poin bahasan</h4><p>Modifikasi sementara yang dimaksudkan hanya 1 jam saat shift malam sering kali terlupa dan bertahan bertahun-tahun hingga memicu kecelakaan. Setiap perubahan sementara wajib diberi label merah bertanggal dan batas waktu pencabutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keselamatan melarang penghilangan atau pemintasan perangkat pengaman tanpa penilaian ulang risiko (ISO 4413:2010; ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip MOC (Management of Change): tidak ada modifikasi fungsi permanen tanpa persetujuan teknis dan pembaruan gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti sementara sakelar pintu interlock yang rusak dengan kawat jumper pada mesin potong pernah mengakibatkan cedera berat tiga hari kemudian. Latihan: sebutkan prosedur aman bila komponen pengganti identik belum tersedia malam itu.</p>
  <h4>Batas Cakupan</h4><p>Pengendalian risiko modifikasi dasar.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas keselamatan Bab 1–3.</p>
  <h4>Kesalahan umum</h4><p>Mengubah setelan tekanan relief lebih tinggi dari desain pabrik secara permanen tanpa izin rekayasa.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Kompatibilitas Suku Cadang Pengganti</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan rating tekanan, jenis fluida, seal elastomer, dan arah aliran komponen pengganti sama atau lebih baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan rating tekanan, jenis fluida, seal elastomer, dan arah aliran komponen pengganti sama atau lebih baik.</p>
  <h4>Poin bahasan</h4><p>Mengganti katup bertekanan kerja 315 bar dengan model mirip berating 210 bar atau memasang seal NBR di sistem fluida ester fosfat dapat menimbulkan kegagalan fatal mendadak. Selalu cek lembar data (datasheet) pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompatibilitas kimiawi fluida–seal menentukan ketahanan pembengkakan atau pengerasan karet (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist substitusi: 1. Rating tekanan maks; 2. Laju aliran (C/Cv); 3. Tegangan koil; 4. Material seal (NBR/FKM/EPDM); 5. Pola port.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang seal NBR standar pada sistem tahan api ester fosfat menyebabkan seal membengkak parah dan mengunci spool katup hanya dalam dua hari. Latihan: sebutkan dua parameter listrik yang wajib diperiksa saat mengganti solenoid katup.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi teknis substitusi komponen.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan pembelian suku cadang.</p>
  <h4>Kesalahan umum</h4><p>Memilih suku cadang hanya berdasarkan kemiripan bentuk luar dan ukuran ulir.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Ulang Setelah Modifikasi Sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjalankan uji tekanan, uji fungsi, dan uji pengaman ulang setiap kali selesai melakukan perubahan pipa atau katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji tekanan, uji fungsi, dan uji pengaman ulang setiap kali selesai melakukan perubahan pipa atau katup.</p>
  <h4>Poin bahasan</h4><p>Modifikasi pada satu cabang sering memengaruhi keseimbangan tekanan balik atau waktu siklus cabang lain. Oleh karena itu, setiap perubahan besar memerlukan uji verifikasi terkendali mirip commissioning mini sebelum produksi kembali penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian verifikasi pasca-modifikasi membuktikan bahwa perubahan tidak memunculkan bahaya baru (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib: 1. Uji kebocoran; 2. Uji tekanan batas relief; 3. Uji interlock &amp; E-stop; 4. Cek gerak siklus normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah mengganti katup 5/2 dengan tipe quick exhaust agar siklus lebih cepat, tim melakukan uji ulang bantalan ujung dan energi hentam untuk memastikan baut mounting tetap kuat. Latihan: sebutkan risiko jika modifikasi langsung diserahkan ke produksi penuh tanpa uji ulang.</p>
  <h4>Batas Cakupan</h4><p>Kontrol kualitas setelah perbaikan besar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi menuju proses commissioning penuh Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji tekanan dan kebocoran setelah mengganti rangkaian pipa baja bertekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Pembaruan As-Built Drawing dan Label Fisik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan gambar skematik, tabel I/O, dan tanda peringatan pada mesin selalu mencerminkan kondisi terbaru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan gambar skematik, tabel I/O, dan tanda peringatan pada mesin selalu mencerminkan kondisi terbaru.</p>
  <h4>Poin bahasan</h4><p>Skema yang usang jauh lebih berbahaya daripada tidak ada skema karena menyesatkan teknisi saat isolasi energi LOTO. Setiap komponen baru yang dipasang wajib diberi kode ISO 1219-2 yang selaras dengan dokumen terbaru.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian dokumen as-built dengan kondisi fisik adalah syarat kepatuhan ISO 4413:2010 dan ISO 4414:2010 (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat revisi: tanggal, nomor revisi, nama pengubah, dan alasan perubahan pada blok judul gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika tangki akumulator kedua ditambahkan untuk kecepatan tinggi, pembaruan skema dan label LOTO memastikan teknisi berikutnya tahu ada dua titik energi tersimpan yang wajib dikosongkan. Latihan: siapa pihak yang wajib diberitahu setelah skema mesin direvisi?</p>
  <h4>Batas Cakupan</h4><p>Tata kelola dokumentasi teknis mesin.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan disiplin pelabelan sejak Buku 10 dan Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan gambar revisi baru hanya di laptop pribadi tanpa mencetak salinan untuk pintu panel mesin.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Audit Formal dan Transisi ke Spesialis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali kapan modifikasi mesin menuntut evaluasi ulang analisis risiko K3, FMEA, atau sertifikasi SIL/PL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan modifikasi mesin menuntut evaluasi ulang analisis risiko K3, FMEA, atau sertifikasi SIL/PL.</p>
  <h4>Poin bahasan</h4><p>Penggantian komponen setara (like-for-like) cukup dikelola oleh tim pemeliharaan internal. Namun penambahan kecepatan tinggi, pengubahan fungsi pengaman, atau desain ulang mesin baru wajib melibatkan spesialis keselamatan mesin dan kajian K3.</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan signifikan fungsi atau tingkat bahaya mesin memicu kewajiban penilaian risiko ulang (ISO 4413:2010; ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujukan lintas buku: SIL/PL ISO 13849-1:2023 di Buku 22; LOTO perusahaan di K3; FMEA di Analisis Kegagalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan tekanan mesin press dari 120 bar ke 200 bar dan mengubah kontrol tombol menjadi sensor otomatis wajib melalui penilaian risiko ulang menyeluruh. Latihan: sebutkan perbedaan antara perawatan rutin dan modifikasi signifikan mesin.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan batas kewenangan dan cakupan antar disiplin.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kepatuhan standar penuh sebelum serah terima Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melakukan perubahan kapasitas beban di luar desain struktural rangka tanpa persetujuan perancang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Prosedur Commissioning dan Serah Terima Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tahapan pengujian terurut dari pembilasan pipa (flushing), uji fungsi, hingga penandatanganan serah terima.</p>
  <details>
  <summary><h3>A. Flushing Pipa Hidrolik dan Blow-Down Pipa Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membersihkan geram las, serbuk ulir, dan kotoran perakitan sebelum menyambungkan aktuator dan katup presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membersihkan geram las, serbuk ulir, dan kotoran perakitan sebelum menyambungkan aktuator dan katup presisi.</p>
  <h4>Poin bahasan</h4><p>Kegagalan fatal paling sering terjadi di minggu pertama mesin baru akibat kotoran perakitan tertinggal di dalam pipa. Sirkuit hidrolik wajib dibilas (flushing) memakai bypass loop sampai memenuhi kode kebersihan target; pipa pneumatik ditiup bersih (blow-down).</p>
  <h4>Definisi &amp; notasi</h4><p>Flushing menargetkan kode kebersihan ISO 4406 minimal satu tingkat lebih baik dari syarat komponen paling peka (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah flushing hidrolik: lepas/bypass katup servo dan silinder → sirkulasi kecepatan tinggi lewat filter eksternal → cek partikel → baru sambung kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembersihan pipa baja las baru selama 6 jam menangkap ratusan butir kerak las yang sebelumnya akan langsung menyumbat katup proporsional bernilai mahal. Latihan: mengapa filter balik sementara wajib diganti setelah proses flushing selesai?</p>
  <h4>Batas Cakupan</h4><p>Tahap persiapan wajib sebelum start-up unit baru.</p>
  <h4>Keterkaitan</h4><p>Menerapkan standar kebersihan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengalirkan oli pertama dari pipa baja yang baru dilas menuju silinder dan pompa piston presisi.</p>
  </details>
  <details>
  <summary><h3>B. Uji Tekanan Bertahap (Pressure Test) dan Pemeriksaan Bocor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menaikkan tekanan sistem secara bertingkat sambil memeriksa seluruh sambungan, klem, dan keutuhan pengelasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaikkan tekanan sistem secara bertingkat sambil memeriksa seluruh sambungan, klem, dan keutuhan pengelasan.</p>
  <h4>Poin bahasan</h4><p>Setelah sistem terisi penuh dan udara dibuang, tekanan uji dinaikkan bertahap (misal 25%, 50%, 75%, hingga 100% tekanan kerja) sambil menahan beberapa menit di tiap tahap untuk mengamati tetesan atau desis bocor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian bertahap memberi waktu aman menghentikan uji sebelum terjadi kegagalan katastropik pada sambungan cacat (ISO 4413:2010; ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selama uji tekanan, personel non-esensial dilarang berada di dekat jalur selang atau di garis semburan fitting.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tahap 50% (80 bar), ditemukan satu sambungan las flange mulai menetes tipis; tekanan langsung dinolkan dengan LOTO untuk perbaikan las sebelum melanjutkan ke 160 bar. Latihan: sebutkan mengapa uji pneumatik tekanan sangat tinggi jauh lebih berbahaya daripada uji hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan pengujian awal.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan protokol keselamatan Bab 1 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Langsung menetapkan tekanan kerja penuh saat pertama kali menekan tombol start unit baru.</p>
  </details>
  <details>
  <summary><h3>C. Uji Penyetelan Relief Valve, Akumulator, dan Parameter Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengalibrasi batas tekanan maksimum, tekanan cabang, waktu siklus, dan kecepatan langkah sesuai desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalibrasi batas tekanan maksimum, tekanan cabang, waktu siklus, dan kecepatan langkah sesuai desain.</p>
  <h4>Poin bahasan</h4><p>Setiap setelan relief valve diverifikasi terhadap manometer terkalibrasi lalu disegel/ditandai dengan cat indikator agar tidak berubah sembarangan. Pre-charge akumulator nitrogen diperiksa dan dicatat bersama kecepatan aktual tiap silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencatatan seluruh nilai parameter awal membentuk data acuan dasar (baseline) untuk pemeliharaan masa depan (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Parameter baseline wajib: Tekanan utama, Tekanan relief, Setelan tiap regulator cabang, Suhu stabil, Waktu siklus, Arus motor pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencatat arus motor pompa 18,4 A dan suhu stabil 48 C pada hari serah terima membantu tim mendeteksi anomali ketika dua tahun kemudian arus melonjak ke 24 A. Latihan: mengapa sekrup penyetel relief valve diberi tanda cat atau penutup pengunci setelah selesai uji?</p>
  <h4>Batas Cakupan</h4><p>Tahap kalibrasi dan pengambilan baseline.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemantauan tren Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah mencatat nilai tekanan dan arus motor normal saat mesin masih baru.</p>
  </details>
  <details>
  <summary><h3>D. Uji Fungsi Pengaman: E-Stop, Guard, dan Fail-Safe Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membuktikan secara nyata bahwa seluruh fitur keselamatan bekerja benar saat kondisi gangguan disimulasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara nyata bahwa seluruh fitur keselamatan bekerja benar saat kondisi gangguan disimulasikan.</p>
  <h4>Poin bahasan</h4><p>Jangan pernah mengasumsikan pengaman bekerja hanya dari gambar. Uji setiap tombol E-stop, buka setiap pintu pengaman saat siklus berjalan, simulasi listrik padam, dan simulasi tekanan udara turun guna memverifikasi posisi aman setiap aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi fungsi pengaman adalah syarat wajib sebelum mesin boleh diserahkan kepada operator produksi (ISO 4413:2010; ISO 4414:2010; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist uji: E-stop (waktu henti &amp; buang tekanan), Guard open, Power loss, Low pressure, Two-hand anti-tie-down.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat simulasi putus listrik dilakukan pada mesin baru, teknisi menemukan silinder penjepit atas turun perlahan karena kebocoran pilot check valve; perbaikan segera diselesaikan sebelum berita acara diteken. Latihan: sebutkan dua kondisi pengujian yang sering terlewat pada commissioning terburu-buru.</p>
  <h4>Batas Cakupan</h4><p>Uji penerimaan keselamatan lapangan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti seluruh syarat Bab 1–3.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani berita acara serah terima hanya setelah mencoba siklus normal tanpa menguji E-stop.</p>
  </details>
  <details>
  <summary><h3>E. Berita Acara Serah Terima (SAT) dan Paket Dokumentasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyerahkan paket buku manual, skema final, hasil uji kebersihan/tekanan, dan pelatihan operator kepada pemilik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyerahkan paket buku manual, skema final, hasil uji kebersihan/tekanan, dan pelatihan operator kepada pemilik mesin.</p>
  <h4>Poin bahasan</h4><p>Site Acceptance Test (SAT) tuntas ketika seluruh daftar cek lulus tanpa temuan kritis terbuka (punch list bersih), operator dan teknisi menerima pelatihan dasar pengoperasian serta LOTO, dan paket dokumentasi lengkap diserahkan dalam format cetak maupun digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Paket serah terima memastikan pengoperasian aman dan perawatan berkelanjutan sepanjang umur aset (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi paket SAT: As-built drawing, Datasheets komponen, Laporan uji tekanan/kebersihan, SOP LOTO lokal, Daftar suku cadang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Adanya daftar punch list resmi memisahkan kekurangan kecil kosmetik (seperti stiker label miring) dari cacat keselamatan kritis yang menunda izin operasi mesin. Latihan: sebutkan pihak yang sebaiknya menandatangani berita acara serah terima SAT.</p>
  <h4>Batas Cakupan</h4><p>Penutupan proyek commissioning dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus hidup pemasangan menuju operasi rutin.</p>
  <h4>Kesalahan umum</h4><p>Menerima mesin dari kontraktor sebelum menerima diagram skematik final dan panduan isolasi energi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis Operasional dan Jembatan Lintas Disiplin</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kerangka kerja aman dan andal sistem daya fluida serta memetakan rujukan lanjutan ke disiplin terkait.</p>
  <details>
  <summary><h3>A. Prinsip Inti Operasi Aman Daya Fluida (Checklist Emas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan sepuluh kebiasaan paling kritis yang menjaga operator dan teknisi selamat setiap hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan sepuluh kebiasaan paling kritis yang menjaga operator dan teknisi selamat setiap hari.</p>
  <h4>Poin bahasan</h4><p>Keselamatan daya fluida bertumpu pada kebiasaan konsisten: tidak pernah meraba selang bertekanan, selalu mengunci dan membuang energi tersimpan (ISO 14118:2017) sebelum servis, memakai pelindung selang, menjaga kebersihan oli/udara, dan tidak pernah memutar relief valve sembarangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Disiplin harian kepatuhan ISO 4413:2010 dan ISO 4414:2010 secara drastis menurunkan kecelakaan kerja dan kerusakan mahal (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>5 aturan mutlak: 1. Zero-energy check; 2. No hand leak check; 3. Block hanging loads; 4. Never bypass guards; 5. Follow relief limits.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempelkan ringkasan 5 aturan mutlak tahan minyak tepat di pintu ruang unit hidrolik mengingatkan setiap teknisi sebelum memulai pekerjaan servis mendadak. Latihan: sebutkan satu aturan tambahan spesifik untuk tim Anda yang bekerja di area bising.</p>
  <h4>Batas Cakupan</h4><p>Sintesis operasional Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengalaman bertahun-tahun membuat teknisi kebal dari kecelakaan energi tersimpan.</p>
  </details>
  <details>
  <summary><h3>B. Keterkaitan dengan Keselamatan Fungsional ISO 13849-1:2023</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami batas antara persyaratan daya fluida dasar (ISO 4413/4414) dengan perhitungan Performance Level (PL/SIL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas antara persyaratan daya fluida dasar (ISO 4413/4414) dengan perhitungan Performance Level (PL/SIL).</p>
  <h4>Poin bahasan</h4><p>Buku ini membahas aturan keselamatan teknis dan prosedural komponen daya fluida. Untuk menentukan kategori arsitektur, MTTF_d, cakupan diagnostik (DC), dan target PL/SIL bagi rangkaian pengaman kompleks, rujuk Buku 22 (Kontrol Mekatronika dan Robotika).</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4413:2010 dan ISO 4414:2010 mengacu pada ISO 13849-1 untuk keandalan bagian terkait keselamatan sistem kendali (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta rujukan: Buku 12 (teknis komponen, LOTO, troubleshooting) → Buku 22 (PL/SIL ISO 13849-1:2023).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin press mewajibkan target PL d atau PL e karena risiko amputasi tinggi, desain katup dump ganda berpemantau posisi divalidasi menggunakan metode Buku 22. Latihan: mengapa katup tunggal standar biasanya tidak memadai untuk fungsi keselamatan PL e?</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan lintas buku seri.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi batas dengan Buku 10, 11, dan 22.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan sistem sudah memenuhi PL d hanya karena sudah memakai ball valve lockable.</p>
  </details>
  <details>
  <summary><h3>C. Transisi ke Manajemen Perawatan (RCM) dan Analisis Kegagalan (FMEA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan perawatan harian serta troubleshooting lapangan dengan metodologi keandalan tingkat pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan perawatan harian serta troubleshooting lapangan dengan metodologi keandalan tingkat pabrik.</p>
  <h4>Poin bahasan</h4><p>Data gejala, MTBF/MTTR, dan laporan akar masalah yang dikumpulkan dari Buku 12 merupakan bahan baku utama bagi tim keandalan. Penerapan lengkap RCM (Reliability-Centered Maintenance) dan FMEA dibahas khusus di rumpun Rekayasa Terapan dan Keandalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengumpulan data kegagalan akurat di tingkat mesin menentukan ketepatan strategi perawatan aset pabrik (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur data: Logbook Bab 16 → Analisis MTBF/MTTR Bab 17 → RCM &amp; FMEA pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah mencatat enam kegagalan pompa berturut-turut dalam setahun, data historis dikirim ke tim keandalan untuk evaluasi FMEA dan perancangan ulang filter isap. Latihan: sebutkan manfaat utama menghubungkan laporan troubleshooting bengkel ke sistem CMMS pabrik.</p>
  <h4>Batas Cakupan</h4><p>Batas rujukan ke rumpun keandalan dan perawatan.</p>
  <h4>Keterkaitan</h4><p>Memetakan kelanjutan studi bagi pembaca.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data perbaikan di kertas terpisah yang hilang saat pergantian staf.</p>
  </details>
  <details>
  <summary><h3>D. Keterkaitan dengan Pengembangan Prosedur LOTO Perusahaan dan K3</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan isolasi energi lokal mesin dari tata kelola program K3, izin kerja (PTW), dan audit keselamatan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan isolasi energi lokal mesin dari tata kelola program K3, izin kerja (PTW), dan audit keselamatan pabrik.</p>
  <h4>Poin bahasan</h4><p>Penerapan ISO 14118:2017 di buku ini fokus pada isolasi energi fluida pada level mesin. Penyusunan kebijakan LOTO tingkat perusahaan, sistem gembok kelompok (group lockbox), izin kerja ruang terbatas, dan audit K3 resmi dikupas di rumpun K3 dan Ergonomi Industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinergi desain teknis mesin dan prosedur manajerial K3 menciptakan sistem perlindungan berlapis (ISO 14118:2017; Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cakupan buku ini: teknis katup isolasi &amp; depressurize. Cakupan K3: kebijakan PTW, ergonomi pabrik, dan pelatihan legalitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perbaikan tangki udara besar yang melibatkan tim listrik, mekanik, dan pembersih, gembok individual semua tim disatukan dalam group lockbox sesuai prosedur K3 pabrik. Latihan: sebutkan satu risiko bila prosedur tertulis K3 tidak mencantumkan titik isolasi energi tersimpan hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan ke rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3 secara menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan satu gembok bersama untuk tim lintas divisi tanpa kontrol izin kerja.</p>
  </details>
  <details>
  <summary><h3>E. Penutup Evaluasi Kesiapan Operasional Daya Fluida</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan daftar uji pemahaman akhir bagi pembaca sebelum menerapkan audit dan troubleshooting di fasilitas nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar uji pemahaman akhir bagi pembaca sebelum menerapkan audit dan troubleshooting di fasilitas nyata.</p>
  <h4>Poin bahasan</h4><p>Kesiapan praktis tercermin dari kemampuan mengidentifikasi seluruh titik energi tersimpan, melaksanakan 6 langkah LOTO, membaca kode ISO 4406/8573-1, memecahkan masalah dengan metode half-split tanpa memutar relief sembarangan, serta menyelesaikan commissioning dengan dokumentasi utuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompetensi terpadu menjamin sistem daya fluida berjalan aman, efisien energi, dan berumur panjang (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji akhir mandiri: petakan 1 mesin pabrik (sumber energi, titik LOTO, batas tekanan/suhu, dan rencana cek harian).</p>
  <h4>Contoh &amp; latihan</h4><p>Melakukan latihan audit 30 menit pada satu unit daya fluida di bengkel sendiri biasanya langsung menemukan 3–5 peluang perbaikan cepat seperti label hilang, muffler bising, atau titik rembes. Latihan: susun satu daftar aksi prioritas perbaikan keselamatan untuk mesin terdekat di tempat kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Penutup seri Buku 10–12 kelompok Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan rangkaian dari dasar pneumatik (Buku 10), elektro-pneumatik (Buku 11), hingga keselamatan &amp; troubleshooting (Buku 12).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan teori keselamatan hanya sebagai hafalan ujian tanpa audit nyata di lingkungan kerja.</p>
  </details>
</details>
