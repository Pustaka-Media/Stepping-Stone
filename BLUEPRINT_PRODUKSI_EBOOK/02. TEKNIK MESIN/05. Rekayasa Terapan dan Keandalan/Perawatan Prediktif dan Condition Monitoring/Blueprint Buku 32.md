<h1>Peta Condition Monitoring: Memilih Teknologi yang Tepat</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas peta jalan dan strategi pemilihan teknologi <em>condition monitoring</em> (CM): filosofi program CM dan kurva P-F, perbandingan enam teknologi inti (analisis getaran, analisis oli, termografi inframerah, ultrasonik udara/struktur, <em>Motor Current Signature Analysis</em>/MCSA, dan <em>performance monitoring</em>), pemilihan kombinasi teknologi per kelas aset (pompa, motor, <em>gearbox</em>, kompresor, kipas/<em>fan</em>, dan <em>belt conveyor</em>), penentuan interval pengukuran, serta fase implementasi program CM. Standar ISO 20816-1:2016 disebut sebagai rujukan konteks; perhitungan dan pemilihan zona getaran detail berada di Buku 33. Buku ini <strong>TIDAK</strong> membahas analisis spektrum getaran teknis (milik Buku 33), tidak membahas pemodelan statistik alarm (milik Buku 39), dan tidak membahas prosedur lapangan penyelarasan/penyeimbangan presisi (milik Buku 38).</p>

<p><strong>Daftar Pustaka Primer:</strong></p>
<ul>
  <li><strong>[S1]</strong> ISO 17359:2018 — <em>Condition monitoring and diagnostics of machine systems — General guidelines</em>.</li>
  <li><strong>[S2]</strong> ISO 20816-1:2016 — <em>Mechanical vibration — Measurement and evaluation of machine vibration — Part 1: General guidelines</em>.</li>
  <li><strong>[S3]</strong> ISO 18434-1:2008 — <em>Condition monitoring and diagnostics of machines — Thermography — Part 1: General procedures</em>.</li>
  <li><strong>[S4]</strong> ISO 18436-4:2014 — <em>Condition monitoring and diagnostics of machines — Requirements for qualification and assessment of personnel — Part 4: Field lubricant analysis</em>.</li>
  <li><strong>[S5]</strong> ISO 13374-1:2003 — <em>Condition monitoring and diagnostics of machines — Data processing, communication and presentation — Part 1: General guidelines</em>.</li>
  <li><strong>[S6]</strong> ISO 18436-2:2014 — <em>Condition monitoring and diagnostics of machines — Requirements for qualification and assessment of personnel — Part 2: Vibration condition monitoring and diagnostics</em>.</li>
  <li><strong>[S7]</strong> ISO 4406:2021 — <em>Hydraulic fluid power — Fluids — Method for coding the level of contamination by solid particles</em>.</li>
</ul>

<p><strong>Peta Bab (18 Bab, 92 Subbab, 644 Brief):</strong> Bab 1–3 (Filosofi CM, Kurva P-F, &amp; Audit Kekritisan Aset), Bab 4–9 (Profil Enam Teknologi Inti: Getaran, Oli, Termografi, Ultrasonik, MCSA, &amp; <em>Performance Monitoring</em>), Bab 10–12 (Matriks Pemilihan per Kelas Aset: Pompa, Motor, <em>Gearbox</em>, Kompresor, <em>Fan</em>, &amp; Konveyor), Bab 13–15 (Kombinasi Saling Melengkapi, Interval &amp; Akuisisi Data), Bab 16–18 (Kelayakan Ekonomi, Fase Implementasi, &amp; Evaluasi Kematangan Program CM).</p>

<details>
<summary><h2>Bab 1: Filosofi Condition Monitoring dan Kerangka ISO 17359</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan tujuan utama pemantauan kondisi (CM) sebagai jembatan deteksi dini sebelum kerusakan fungsional terjadi, mengacu pada pedoman umum ISO 17359:2018.</p>

  <details>
  <summary><h3>A. Tujuan Program Condition Monitoring: Deteksi Dini, Bukan Perbaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran CM dalam mendeteksi perubahan kondisi fisik mesin sejak dini agar tindakan perbaikan dapat direncanakan tanpa gangguan mendadak [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>On-condition maintenance</em>, pencegahan kegagalan fungsional, dan integrasi dengan perencanaan kerja.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan CM diukur dari rasio kegagalan yang terdeteksi lebih awal: <em>D</em><sub>CM</sub> = <em>N</em><sub>terdeteksi dini</sub> / <em>N</em><sub>total kegagalan</sub> × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) identifikasi aset kritis yang berdampak besar bila mati mendadak, (2) pilih parameter fisik yang berubah saat degradasi mulai terjadi, (3) lakukan pengukuran berkala atau kontinu, (4) terjemahkan tren menjadi perintah kerja terencana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 10 kerusakan bantalan tahun ini, 8 terdeteksi lewat CM sebelum macet sehingga <em>D</em><sub>CM</sub> = 8/10 × 100% = 80%. Latihan: jika 9 dari 12 anomali terdeteksi lebih awal, hitung <em>D</em><sub>CM</sub>. Kunci jawaban: 75%.</p>

  <h4>Batas Cakupan</h4>
  <p>CM tidak memperbaiki mesin sendiri maupun menggantikan perawatan proaktif eliminasi akar masalah (Buku 29).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi kurva P-F Bab 2 dan kerangka seleksi aset Bab 3.</p>

  </details>

  <details>
  <summary><h3>B. Siklus Kerja Baku ISO 17359 dari Audit hingga Tindak Lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan alur sistematis pemilihan teknologi CM mengacu [S1]: audit aset, tinjauan mode gagal, pemilihan parameter, pengukuran, dan evaluasi.</p>

  <h4>Poin bahasan</h4>
  <p>Audit biaya-manfaat, daftar mode kegagalan (FMEA ringan), penentuan titik ukur, dan umpan balik efektivitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat simpul utama [S1]: (1) Identifikasi aset, (2) Penilaian keandalan &amp; kekritisan, (3) Strategi CM &amp; teknik ukur, (4) Evaluasi tren &amp; perbaikan berkelanjutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) susun inventaris peralatan utama, (2) petakan mode kegagalan dominan tiap aset, (3) cocokkan mode kegagalan dengan gejala terukur yang paling cepat muncul, (4) jalankan pengukuran dan tinjau hasil tiap kuartal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum membeli sensor mahal, audit menunjukkan 70% downtime berasal dari 8 pompa proses sehingga fokus CM awal diarahkan ke 8 unit tersebut. Latihan: sebutkan urutan logis 3 tahap awal sebelum memasang alat CM. Kunci jawaban: inventaris/kekritisan aset, pemetaan mode kegagalan, lalu pemilihan teknik ukur. Perhitungan: jika 8 dari 80 pompa di pabrik adalah aset kritis Kelas A, porsinya = 8/80 × 100% = 10%. Latihan: bila 12 dari 60 aset adalah Kelas A, berapa persen porsinya? Kunci jawaban: 20%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman perangkat lunak analitik atau desain sensor internal.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan secara berurutan pada Bab 3 dan Bab 17.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan CM dengan Strategi Reaktif, Preventif, dan Proaktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memosisikan CM secara tepat bersama strategi lain agar organisasi tidak memakai teknologi mahal pada aset murah yang cukup dijalankan hingga rusak [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>Run-to-failure</em> (RTF), PM berbasis waktu, PdM/CM berbasis kondisi, dan proaktif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pemilihan: aset bernilai rendah &amp; non-kritis &rarr; RTF; mode aus terkait umur pasti &rarr; PM terjadwal; mode acak bergejala dini &rarr; CM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) evaluasi dampak keselamatan dan biaya berhenti tiap aset, (2) terapkan CM hanya bila biaya pemantauan jauh lebih rendah dari biaya kerusakan mendadak, (3) kombinasikan CM dengan perbaikan akar penyebab bila anomali berulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lampu ruang gudang memakai RTF, ganti filter udara berjadwal memakai PM, sedangkan kompresor utama memakai CM getaran dan oli. Latihan: mengapa motor kecil non-kritis dengan cadangan siap pakai tidak perlu analisis oli rutin? Kunci jawaban: biaya pemantauan melebihi nilai risiko kegagalannya. Perhitungan: bila 1 pompa kritis (risiko Rp 200 juta/tahun) dipantau CM Rp 10 juta/tahun, rasio biaya terhadap risiko = 10/200 × 100% = 5%. Latihan: jika biaya pantau Rp 12 juta dan risiko Rp 150 juta, berapa persen rasionya? Kunci jawaban: 8%.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail manajemen perawatan proaktif dibahas penuh pada Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan matriks kekritisan Bab 3.</p>

  </details>

  <details>
  <summary><h3>D. Indikator Fisik Degradasi: Gesekan, Panas, Getaran, dan Kimia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan gejala awal kerusakan mesin ke empat domain fisika agar pembaca memahami mengapa satu teknologi saja tidak cukup [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Partikel aus (kimia/oli), gesekan frekuensi tinggi (ultrasonik), gaya dinamis (getaran), dan panas berlebih (termografi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap mode kegagalan memancarkan tanda fisik pada waktu berbeda sebelum kegagalan fungsional terjadi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) daftarkan gejala fisik untuk tiap mode gagal utama, (2) pilih teknologi yang menangkap gejala paling dini (bukan menunggu suara bising terdengar telinga), (3) konfirmasi temuan memakai teknologi kedua bila diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerusakan bantalan mula-mula tampak lewat partikel logam dan ultrasonik, diikuti spektrum getaran, dan akhirnya kenaikan suhu sebelum macet total. Latihan: urutkan munculnya gejala bantalan dari paling dini ke paling akhir—suhu sangat panas, ultrasonik gesekan, macet total. Kunci jawaban: ultrasonik gesekan, suhu sangat panas, macet total. Perhitungan: bila deteksi ultrasonik memberi peringatan 60 hari sebelum gagal sedangkan panas ekstrem hanya 3 hari, selisih waktu persiapan = 57 hari. Latihan: jika getaran memberi 30 hari dan panas 4 hari, berapa hari tambahan waktu reaksi? Kunci jawaban: 26 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman mekanisme tribologi berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke kurva P-F Bab 2 dan perbandingan Bab 4–9.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan Umum Saat Memulai Program CM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari jebakan pemula seperti membeli alat tanpa rencana rute, mengumpulkan data tanpa ditindaklanjuti, atau mengandalkan satu teknologi untuk semua masalah [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>Data-rich information-poor</em>, ketiadaan pemilik tindak lanjut, dan salah ekspektasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai CM = 0 apabila temuan anomali tidak pernah diubah menjadi <em>work order</em> perbaikan sebelum mesin rusak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) mulai dari lingkup kecil (aset kritis terbatas), (2) siapkan alur kerja resmi dari laporan CM ke perencana pemeliharaan, (3) latih analis internal atau gunakan jasa terverifikasi, (4) ukur keberhasilan lewat temuan yang berhasil dicegah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik membeli kamera termografi canggih tetapi gagal mencegah kebakaran panel karena tidak ada jadwal rute triwulanan. Latihan: sebutkan 1 kesalahan fatal selain membeli alat tanpa pelatihan. Kunci jawaban: tidak menindaklanjuti laporan anomali menjadi jadwal perbaikan (atau memantau aset non-kritis). Perhitungan: jika 10 dari 12 temuan CM diubah menjadi WO tepat waktu, tingkat eksekusi = 10/12 × 100% = 83,3%. Latihan: jika 15 dari 15 temuan ditindaklanjuti, berapa persen tingkat eksekusinya? Kunci jawaban: 100%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelolaan anggaran strategis jangka panjang dibahas pada Bab 16–17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 1 dengan rencana implementasi Bab 17.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kurva P-F dan Pemilihan Jendela Deteksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konsep interval P-F (dari potensi kegagalan terdeteksi hingga kegagalan fungsional) untuk menentukan teknologi tercepat dan interval rute pengukuran yang rasional.</p>

  <details>
  <summary><h3>A. Memahami Titik P (Potensial) dan Titik F (Fungsional)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan kurva P-F sebagai dasar penentuan seberapa awal suatu teknologi CM memberi waktu persiapan perbaikan [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Titik P (<em>potential failure</em>), titik F (<em>functional failure</em>), dan <em>lead time</em> perbaikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Interval <em>P-F</em> = waktu antara kondisi mulai terdeteksi (P) hingga aset gagal menjalankan fungsinya (F).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) identifikasi tanda P untuk mode kegagalan kritis, (2) ukur rata-rata waktu persiapan suku cadang dan tenaga kerja, (3) pilih teknologi yang memiliki interval P-F lebih panjang dari waktu persiapan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pengadaan bantalan khusus butuh 3 minggu, teknologi yang hanya memberi peringatan 3 hari sebelum rusak (panas ekstrem) tidak mencukupi. Latihan: jika waktu persiapan perbaikan 14 hari, berapa minimal interval P-F yang dibutuhkan agar perbaikan terencana? Kunci jawaban: &gt; 14 hari (lebih aman &ge; 28 hari).</p>

  <h4>Batas Cakupan</h4>
  <p>Interval P-F sangat bergantung pada beban dan kondisi lingkungan; angka literatur bersifat rentang indikatif.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 14 (penentuan interval rute).</p>

  </details>

  <details>
  <summary><h3>B. Aturan Emas Interval Pengukuran P-F/2 atau P-F/3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi pengukuran CM yang ekonomis tanpa kehilangan peluang mendeteksi kerusakan sebelum mencapai titik F [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Interval rute <em>I</em><sub>CM</sub>, faktor pembagi 2 atau 3, dan keseimbangan biaya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus praktis: <em>I</em><sub>CM</sub> &le; <em>Interval P-F</em> / 2 (standar minimum), atau <em>P-F</em> / 3 untuk aset sangat kritis agar minimal ada 2–3 kali pembacaan di zona degradasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) estimasi interval P-F terpendek yang wajar untuk mode gagal dominan, (2) bagi dengan 2 (atau 3 untuk aset kritis), (3) sesuaikan ke jadwal rute mingguan/bulanan terdekat, (4) pantau apakah ada kegagalan lolos di antara dua pengukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mode gagal bantalan terdeteksi getaran dengan estimasi P-F = 60 hari; memakai aturan P-F/2 memberikan interval rute &le; 30 hari (bulanan), atau P-F/3 = 20 hari. Latihan: jika P-F = 90 hari dan dipakai aturan P-F/3, berapa hari interval rutenya? Kunci jawaban: 30 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk kerusakan mendadak instan (tanpa gejala P sebelumnya) seperti sambaran petir atau patah kejut.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada Bab 14 (desain rute CM).</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan Posisi Enam Teknologi di Sepanjang Kurva P-F</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan analisis oli, ultrasonik, getaran, MCSA, termografi, dan indikator kinerja pada urutan waktu deteksi yang realistis [S1], [S3].</p>

  <h4>Poin bahasan</h4>
  <p>Tahap awal (kimia/ultrasonik), tahap menengah (getaran/MCSA), dan tahap akhir (suhu/suara bising).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum pada keausan mekanis berputar: oli/ultrasonik memberi peringatan lebih awal (minggu hingga bulan) dibanding suhu permukaan tinggi atau suara kasar telinga (hari hingga jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) petakan teknologi yang tersedia di pabrik pada garis waktu P-F, (2) gunakan teknologi awal untuk aset ber-<em>lead time</em> suku cadang panjang, (3) gunakan kombinasi dua lapis untuk aset kritis tanpa cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>gearbox</em> kritis, analisis oli bulanan menangkap keausan awal gigi sementara getaran memantau perkembangan retak/kelonggaran sebelum panas muncul. Latihan: manakah yang umumnya lebih dini mendeteksi gesekan awal bantalan—analisis ultrasonik atau sentuhan tangan panas? Kunci jawaban: analisis ultrasonik. Perhitungan: bila analisis oli mendeteksi aus pada minggu ke-1 dan panas baru naik di minggu ke-12, tambahan <em>lead time</em> = 11 minggu (77 hari). Latihan: selisih deteksi minggu ke-2 ke minggu ke-10 memberi berapa hari tambahan? Kunci jawaban: 56 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Posisi kurva bisa bergeser untuk masalah listrik (termografi panel menangkap panas sambungan jauh lebih dini daripada getaran).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan rinci Bab 4–9 dan Bab 13.</p>

  </details>

  <details>
  <summary><h3>D. Menangani Kegagalan Cepat yang Tidak Terjangkau Rute Berkala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memutuskan kapan aset membutuhkan pemantauan kontinu daring (<em>online monitoring</em>) alih-alih alat ukur genggam bulanan [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Interval P-F sangat pendek (&lt; 1 minggu), sensor terpasang permanen, dan alarm otomatis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika <em>P-F</em> &lt; 2× interval rute manual yang praktis dijalankan (mis. P-F hanya 2–3 hari), maka rute manual bulanan tidak efektif dan wajib memakai sensor daring atau kontrol proteksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tandai mode gagal yang berkembang cepat (mis. kavitasi ekstrem atau lonjakan arus motor), (2) evaluasi biaya sensor kontinu sederhana (suhu/getaran RMS), (3) hubungkan ke sistem alarm ruang kontrol, (4) pertahankan rute manual untuk konfirmasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turbin utama bernilai tinggi dengan P-F retak kecil pendek menggunakan sensor getaran permanen kontinu, bukan inspeksi bulanan. Latihan: jika interval P-F suatu kerusakan hanya 4 hari, apakah rute pengukuran 14 hari efektif? Kunci jawaban: tidak efektif (kerusakan bisa selesai sebelum jadwal ukur berikutnya).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail arsitektur sistem SCADA/alarm statistik merujuk Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan dengan kompresor dan aset kritis Bab 11.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Efektivitas Interval P-F dari Data Nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbarui estimasi interval P-F berdasarkan histori penemuan aktual di fasilitas sendiri, bukan hanya angka buku teks [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Kalibrasi interval, laju progresi nyata, dan optimasi jam kerja analis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dalam 12 bulan ditemukan nol anomali terlewat tetapi laju degradasi selalu lambat (&gt; 6 bulan), interval dapat diperpanjang bertahap guna menghemat biaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) catat tanggal pertama anomali muncul dan tanggal perbaikan aktual, (2) bandingkan tren keparahan dengan prediksi awal, (3) sesuaikan interval rute per kelas aset tiap tahun, (4) laporkan efisiensi jam inspeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inspeksi oli pada <em>gearbox</em> ringan yang stabil selama 8 kali berturut-turut diperpanjang dari bulanan menjadi triwulanan sehingga menghemat biaya uji sebesar 67%. Latihan: jika dari 12 uji/tahun diubah menjadi 4 uji/tahun, berapa persen penghematan biaya uji? Kunci jawaban: 66,7%.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memperpanjang interval pada aset yang baru mengalami perbaikan besar atau perubahan beban kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penunjang evaluasi Bab 18.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Audit Kekritisan Aset untuk Fokus Investasi CM</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan metode sederhana menentukan aset mana yang pantas mendapatkan teknologi CM lengkap, CM dasar, atau cukup pemeliharaan reaktif.</p>

  <details>
  <summary><h3>A. Matriks Skor Kekritisan Aset (Keselamatan, Produksi, Biaya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun peringkat kekritisan peralatan menggunakan kombinasi dampak keselamatan, kehilangan produksi, dan biaya perbaikan [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Kelas A (kritis tinggi), Kelas B (sedang), Kelas C (rendah), dan bobot penilaian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh bobot sederhana: <em>Skor</em> = 0,4 × <em>S</em><sub>K3</sub> + 0,4 × <em>S</em><sub>produksi</sub> + 0,2 × <em>S</em><sub>biaya</sub> (skala 1–5 tiap faktor).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) kumpulkan tim operasi, pemeliharaan, dan K3, (2) nilai seluruh aset utama pada skala 1–5, (3) urutkan dari skor tertinggi, (4) tetapkan batas kelas A (&ge; 4,0), B (2,5–3,9), dan C (&lt; 2,5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa tanpa cadangan dengan skor K3 = 3, produksi = 5, biaya = 4 menghasilkan <em>Skor</em> = 0,4(3) + 0,4(5) + 0,2(4) = 1,2 + 2,0 + 0,8 = 4,0 (Kelas A). Latihan: jika K3 = 2, produksi = 3, biaya = 2, berapa skor dan kelasnya? Kunci jawaban: 0,8 + 1,2 + 0,4 = 2,4 (Kelas C).</p>

  <h4>Batas Cakupan</h4>
  <p>Penyesuaian bobot dapat diubah sesuai kebijakan risiko perusahaan masing-masing.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan cakupan pemilihan teknologi pada Bab 10–12.</p>

  </details>

  <details>
  <summary><h3>B. Dampak Redundansi (Aset Tunggal vs Cadangan Siaga)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perlakuan CM antara aset tunggal (<em>single point of failure</em>) dan aset dengan unit cadangan siap pakai (<em>duty-standby</em>) [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>Single point of failure</em> (SPOF), unit <em>standby</em>, dan keandalan paralel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aset SPOF tidak memiliki pengaman bila mati mendadak sehingga otomatis mendapat prioritas CM satu tingkat lebih tinggi dibanding aset ganda sejenis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cek apakah aset memiliki cadangan panas/siaga yang langsung mengambil alih, (2) uji kesiapan unit cadangan secara berkala agar tidak macet saat dibutuhkan, (3) fokuskan pemantauan paling rapat pada SPOF, (4) gunakan pemantauan lebih hemat pada pasangan cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik punya 1 kompresor utama tunggal (SPOF &rarr; wajib CM getaran + oli + suhu) dan 2 pompa transfer bergantian (CM rute bulanan standar). Latihan: mengapa unit cadangan tetap wajib dicek berkala walau jarang berjalan? Kunci jawaban: mencegah macet karat/isolasi lembap atau gagal <em>start</em> saat unit utama rusak. Perhitungan: biaya pantau 1 SPOF Rp 12 juta/tahun vs 2 unit <em>duty-standby</em> (risiko turun) Rp 6 juta/tahun menghemat Rp 6 juta pada jalur bercadangan. Latihan: bila 4 unit bercadangan masing-masing hemat Rp 4 juta/tahun, berapa total penghematan? Kunci jawaban: Rp 16 juta/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian diagram blok keandalan seri-paralel penuh dibahas pada rumpun Teknik Keandalan.</p>

  <h4>Keterkaitan</h4>
  <p>Mempengaruhi anggaran program Bab 16.</p>

  </details>

  <details>
  <summary><h3>C. Mengelompokkan Mode Kegagalan Dominan Sebelum Memilih Alat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencocokkan riwayat kegagalan nyata tiap kelas aset dengan teknologi CM yang paling relevan sesuai [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Mode gagal mekanis, elektrikal, hidrolik/termal, dan rasio kegagalan historis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan tepat sasaran mencegah pembelian alat yang tidak peka terhadap mode gagal dominan di pabrik sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tarik catatan gangguan 12 bulan terakhir, (2) hitung persentase kegagalan mekanis vs elektrikal vs pelumasan, (3) pilih teknologi inti yang menutup &ge; 70% penyebab tersebut, (4) tunda teknologi tambahan sampai fondasi stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika 65% gangguan pabrik adalah panel listrik longgar dan sambungan kabel panas, pembelian kamera termografi lebih mendesak daripada alat ultrasonik canggih. Latihan: jika 80% gangguan motor berasal dari bantalan dan ketidakselarasan poros, teknologi apa yang paling tepat diprioritaskan? Kunci jawaban: analisis getaran (dilengkapi ultrasonik/pelumasan). Perhitungan: jika termografi menutup 65% gangguan listrik dan analisis getaran menutup 15% gangguan mekanis terpisah, total cakupan = 65% + 15% = 80%. Latihan: 55% + 25% mode gagal terpisah tertutup; berapa totalnya? Kunci jawaban: 80%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan FMEA desain produk baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis Bab 4–9.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Over-Monitoring pada Aset Berisiko Rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas bawah yang jelas agar tim CM tidak membuang jam kerja menganalisis ratusan kipas angin kecil atau pompa air taman [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Rasio biaya CM terhadap nilai risiko, kapasitas jam kerja analis, dan efisiensi rute.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas praktis: biaya tahunan pemantauan satu aset idealnya &lt; 10%–20% dari eksposur biaya tahunan kegagalan mendadak aset tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung total waktu tempuh dan uji per aset Kelas C, (2) alihkan aset Kelas C ke inspeksi visual sederhana operator atau RTF, (3) fokuskan waktu analis untuk mendalami tren aset Kelas A, (4) evaluasi ulang setahun sekali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghabiskan Rp 6 juta/tahun untuk uji lab oli pada <em>gearbox</em> murah bernilai risiko Rp 5 juta/tahun tidak ekonomis. Latihan: bila eksposur risiko aset Rp 100 juta/tahun, berapa batas anggaran CM konservatif pada 10%? Kunci jawaban: Rp 10 juta/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Aset kecil tetap wajib dipantau bila kegagalannya menyangkut keselamatan jiwa atau lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kelayakan finansial Bab 16.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi Daftar Induk Aset CM (CM Master List)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun satu tabel induk berisi seluruh aset terpilih, kelas kekritisan, teknologi yang ditugaskan, serta interval pengukurannya [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>CM Master List</em>, ID aset seragam, rute terstruktur, dan penanggung jawab.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan metadata induk = aset dengan ID + teknologi + interval + titik ukur lengkap / total aset Kelas A &amp; B × 100% (target 100%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan nomor tag aset yang sama dengan CMMS, (2) cantumkan teknologi primer dan sekunder, (3) tetapkan interval hari/minggu/bulan, (4) perbarui daftar setiap ada aset baru atau pensiun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 50 aset Kelas A &amp; B, seluruh 50 unit sudah memiliki ID, teknologi, dan interval pada daftar induk (100%). Latihan: sebutkan 3 kolom wajib minimal dalam <em>CM Master List</em>. Kunci jawaban: ID/nama aset, kelas kekritisan, dan teknologi + interval ukur. Perhitungan: bila 45 dari 50 aset di <em>CM Master List</em> telah memiliki ID, teknologi, dan interval lengkap, kelengkapan = 45/50 × 100% = 90%. Latihan: jika 48 dari 50 lengkap, berapa persen? Kunci jawaban: 96%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi jembatan langsung ke desain rute Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok fondasi Bab 1–3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teknologi 1: Analisis Getaran (Ringkasan Strategis)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memosisikan analisis getaran sebagai teknologi andalan untuk mesin berputar, mencakup kekuatan, batas deteksi, serta rujukan ke ISO 20816-1:2016 (detail penuh berada di Buku 33).</p>

  <details>
  <summary><h3>A. Kekuatan Utama Analisis Getaran pada Mesin Berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan jenis masalah mekanis yang paling efektif dideteksi melalui getaran tanpa memasuki rumus pemrosesan sinyal rinci [S1], [S2].</p>

  <h4>Poin bahasan</h4>
  <p>Ketidakseimbangan (<em>unbalance</em>), ketidaksejajaran (<em>misalignment</em>), kelonggaran mekanis, dan cacat bantalan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebagai rujukan konteks standar, ISO 20816-1:2016 [S2] menjadi payung umum pengukuran dan evaluasi getaran mesin; perhitungan zona evaluasi detail berada di Buku 33.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) prioritaskan analisis getaran pada mesin berputar berkecepatan menengah-tinggi (umumnya &ge; 600 rpm), (2) ukur pada tiga sumbu (horizontal, vertikal, aksial) di rumah bantalan, (3) bandingkan tren nilai keseluruhan dan spektrum, (4) tindak lanjuti sesuai rekomendasi analis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pompa sentrifugal 1.500 rpm, ketidakseimbangan massa dan ketidaksejajaran poros cepat terbaca melalui kenaikan getaran pada 1× dan 2× putaran sebelum suhu meningkat. Latihan: sebutkan 3 cacat klasik mesin berputar yang paling cocok dideteksi getaran. Kunci jawaban: ketidakseimbangan, ketidaksejajaran, dan kelonggaran/kerusakan bantalan. Perhitungan: pada pompa 1.500 rpm, frekuensi putar dasar 1× rpm = 1.500/60 = 25 Hz dan 2× rpm = 50 Hz. Latihan: berapa Hz nilai 1× rpm dan 2× rpm untuk motor 3.000 rpm? Kunci jawaban: 50 Hz dan 100 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail spektrum FFT, perhitungan, dan pemilihan zona ISO 20816 berada penuh di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan analisis oli Bab 5 dan ultrasonik Bab 7.</p>

  </details>

  <details>
  <summary><h3>B. Kapan Getaran Membutuhkan Perhatian Khusus (Kecepatan Rendah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali keterbatasan sensor getaran standar saat memantau poros berkecepatan sangat rendah seperti <em>kiln</em>, konveyor berat, atau pengaduk lambat [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Sinyal lemah rpm rendah, batas respons frekuensi akselerometer, dan alternatif ultrasonik/oli.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kecepatan di bawah ~100–300 rpm, energi getaran dinamis sangat kecil sehingga metode standar kurang peka menangkap cacat dini bantalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cek rentang kecepatan operasi mesin, (2) untuk poros sangat lambat, pertimbangkan sensor khusus frekuensi rendah atau kombinasikan dengan analisis oli &amp; ultrasonik, (3) pastikan waktu rekam sinyal cukup panjang, (4) jangan mengandalkan nilai RMS kasar saja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan <em>pulley</em> konveyor 45 rpm lebih efektif dipantau lewat analisis oli/gemuk dan deteksi gesekan ultrasonik dibandingkan akselerometer standar. Latihan: mengapa sinyal getaran standar melemah pada poros lambat? Kunci jawaban: gaya dinamis dan energi tumbukan cacat per satuan waktu jauh lebih kecil. Perhitungan: untuk merekam 10 putaran penuh, poros 1.500 rpm butuh 10/(1.500/60) = 0,4 detik, sedangkan poros lambat 45 rpm butuh 10/(45/60) = 13,3 detik. Latihan: berapa detik untuk 5 putaran penuh pada poros 30 rpm? Kunci jawaban: 10,0 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik <em>low-frequency demodulation</em> khusus dibahas pada Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemilihan teknologi konveyor Bab 12.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali Masalah yang Tidak Terbaca Baik oleh Getaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami titik buta analisis getaran agar pengguna tidak salah mengira mesin aman padahal terdapat cacat kimia, listrik statis, atau panas [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Kontaminasi air dalam oli, titik panas sambungan kabel, dan kelelahan pelumas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Getaran tidak mengukur sifat kimia oli (viskositas, kadar air, oksidasi) maupun tahanan kontak terminal listrik diam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) kombinasikan getaran dengan uji oli untuk mengetahui kesehatan pelumas, (2) gunakan termografi untuk panel listrik dan isolasi panas, (3) gunakan MCSA untuk batang rotor motor patah di beban penuh, (4) hindari menganggap nilai getaran rendah = bebas risiko total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor dengan sambungan kabel kendor di kotak terminal bisa memiliki getaran rendah 1,0 mm/s tetapi memanas hingga 110 °C dan berisiko terbakar. Latihan: teknologi apa yang lebih tepat daripada getaran untuk mendeteksi kadar air dalam oli <em>gearbox</em>? Kunci jawaban: analisis oli (uji laboratorium). Perhitungan: bila 2 dari 10 mode kegagalan motor adalah panas sambungan listrik (tak terbaca getaran), cakupan getaran tunggal = 8/10 × 100% = 80%. Latihan: jika 3 dari 10 tidak terbaca getaran, berapa persen cakupan getaran? Kunci jawaban: 70%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagnosis cacat listrik tegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung sinergi lintas teknologi Bab 13.</p>

  </details>

  <details>
  <summary><h3>D. Kebutuhan Kompetensi dan Alat Ukur Getaran Dasar vs Lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan alat skrining getaran genggam sederhana (nilai RMS) dari penganalisis spektrum (FFT) untuk memilih tingkat investasi yang pas [S1], [S2].</p>

  <h4>Poin bahasan</h4>
  <p><em>Vibration pen/meter</em> (skrining) vs <em>FFT analyzer</em> (diagnosis) dan kualifikasi personel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Alat skrining murah memberi tanda “aman/waspada” cepat untuk operator, tetapi tidak mampu membedakan apakah penyebabnya <em>unbalance</em>, <em>misalignment</em>, atau bantalan rusak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan <em>meter</em> sederhana untuk inspeksi rutin cepat bila belum ada analis internal, (2) siapkan analis tersertifikasi atau jasa luar menggunakan <em>FFT analyzer</em> untuk aset Kelas A, (3) tandai titik ukur dengan cat/pelat tetap agar posisi ulang konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik menengah memakai operator untuk cek RMS mingguan pada 30 pompa, lalu memanggil analis spektrum hanya saat angka melewati ambang waspada. Latihan: apa kelemahan utama alat <em>vibration pen</em> sederhana? Kunci jawaban: hanya membaca angka total (RMS) tanpa memisahkan sumber frekuensi cacat. Perhitungan: jika <em>vibration pen</em> seharga Rp 10 juta dipakai untuk 30 pompa vs <em>FFT analyzer</em> Rp 150 juta, rasio investasi alat = 1:15. Latihan: berapa persen biaya <em>vibration pen</em> Rp 15 juta dibanding <em>FFT analyzer</em> Rp 150 juta? Kunci jawaban: 10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan sertifikasi analis getaran rinci mengacu standar ISO 18436-2 [S6].</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 16 (model internal vs jasa luar).</p>

  </details>

  <details>
  <summary><h3>E. Kriteria Memilih Pengumpulan Data Rute vs Sensor Permanen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah mesin cukup diukur dengan alat portabel bulanan atau membutuhkan sensor getaran terpasang tetap [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Akses lokasi aman, bahaya lingkungan kerja, dan kekritisan produksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor permanen dianjurkan bila: (1) posisi bantalan sulit/berbahaya dijangkau saat operasi, (2) aset berisiko tinggi (SPOF), atau (3) perubahan kondisi berlangsung cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) evaluasi kemudahan akses fisik dan paparan panas/gas/putaran saat operasi, (2) hitung biaya sensor permanen vs jam kerja dan risiko inspeksi manual, (3) pasang kotak sambung eksternal (<em>junction box</em>) bila sensor terpasang di dalam ruang tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kipas ventilasi panas di dalam cerobong memakai sensor permanen dengan kabel ditarik ke panel luar sehingga analis tidak perlu membuka pelindung saat mesin jalan. Latihan: sebutkan 2 alasan memilih sensor permanen dibanding alat genggam. Kunci jawaban: akses berbahaya/terhalang saat operasi dan kebutuhan pemantauan kontinu aset sangat kritis. Perhitungan: bila 3 dari 20 titik ukur berada di ruang berbahaya panas (&gt; 55 °C), porsi kandidat sensor permanen = 3/20 × 100% = 15%. Latihan: bila 4 dari 25 titik sulit dijangkau, berapa persen? Kunci jawaban: 16%.</p>

  <h4>Batas Cakupan</h4>
  <p>Konfigurasi sistem alarm otomatis terhubung DCS dibahas pada Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan ke teknologi berikutnya Bab 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknologi 2: Analisis Oli dan Tribologi Terapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana analisis oli mendeteksi kesehatan pelumas, kontaminasi, dan keausan logam dini jauh sebelum komponen mengalami cacat mekanis besar.</p>

  <details>
  <summary><h3>A. Tiga Pilar Informasi dari Satu Laporan Uji Oli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai tiga kelompok parameter utama pada laporan laboratorium oli: kesehatan oli, kontaminasi, dan partikel keausan logam mengacu [S1], [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Viskositas/oksidasi/TAN, air/debu/kode partikel, serta spektrometri logam aus (Fe, Cu, Cr, Pb).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan seimbang menjawab tiga pertanyaan: (1) apakah oli masih layak? (2) apakah ada kotoran masuk? (3) bagian mesin mana yang sedang aus?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) periksa kesesuaian sampel dengan oli acuan (<em>baseline</em>), (2) cek kontaminasi air dan debu terlebih dahulu (sebagai pemicu awal), (3) evaluasi perubahan viskositas, (4) pantau tren kenaikan logam aus dalam ppm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kenaikan silikon (debu) diikuti lonjakan besi (Fe) pada <em>gearbox</em> menunjukkan segel poros bocor yang menyebabkan abrasi roda gigi. Latihan: sebutkan 3 pilar evaluasi pada laporan analisis oli. Kunci jawaban: kondisi/sifat oli, tingkat kontaminasi, dan partikel keausan logam. Perhitungan: kadar besi (Fe) naik dari 15 ppm ke 45 ppm menunjukkan kenaikan (45−15)/15 × 100% = 200% (3× lipat). Latihan: bila tembaga (Cu) naik dari 8 ppm ke 20 ppm, berapa persen kenaikannya? Kunci jawaban: 150%.</p>

  <h4>Batas Cakupan</h4>
  <p>Formulasi kimia aditif dan teori tribologi rinci berada di rumpun Tribologi dan Pelumasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan analisis getaran Bab 4 dan matriks <em>gearbox</em> Bab 11.</p>

  </details>

  <details>
  <summary><h3>B. Aset yang Paling Diuntungkan oleh Analisis Oli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kelas mesin yang paling ideal dipantau dengan uji oli rutin: <em>gearbox</em>, sistem hidrolik, kompresor, dan mesin diesel/turbin [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Volume oli besar, pelumas sirkulasi tertutup, dan biaya ganti oli mahal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin mahal harga penggantian komponen dan volume oli tangki, semakin besar pengembalian finansial program uji oli berkala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) prioritaskan sistem hidrolik presisi, <em>gearbox</em> kritis, dan turbin bervolume besar, (2) pertimbangkan analisis gemuk hanya pada bantalan besar kritis yang sulit diganti, (3) lewati uji oli rutin untuk mesin kecil bervolume oli sangat sedikit (&lt; 2 L) kecuali untuk audit berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>gearbox</em> utama bervolume 400 L diuji tiap triwulan untuk mencegah penggantian oli prematur sekaligus mendeteksi keausan gigi dini. Latihan: mengapa sistem hidrolik tekanan tinggi sangat cocok dipantau dengan analisis oli? Kunci jawaban: celah katup sangat sempit sehingga sangat peka terhadap partikel halus dan perubahan viskositas. Perhitungan: tangki 400 L dengan oli Rp 100.000/L bernilai Rp 40 juta; uji lab 4×/tahun @ Rp 1 juta = Rp 4 juta/tahun (10% nilai isi oli). Latihan: bila nilai oli Rp 50 juta dan biaya uji Rp 4 juta/tahun, berapa persen rasionya? Kunci jawaban: 8%.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail standar pengambilan sampel dan target kebersihan ISO 4406 [S7] dibahas juga pada Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pemilihan aset Bab 10–12.</p>

  </details>

  <details>
  <summary><h3>C. Kelebihan Analisis Oli dalam Deteksi Paling Dini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa keausan mikroskopis dan kontaminasi kimia muncul di oli jauh lebih cepat dibanding lonjakan getaran besar [S1], [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Deteksi dini tahap mikro, pencegahan abrasi lanjutan, dan perpanjangan interval ganti oli.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah jadwal ganti oli dari kalender tetap menjadi berbasis kondisi dapat menghemat 20%–40% biaya pelumas sekaligus menurunkan risiko kegagalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) catat viskositas awal dan nilai aditif oli baru, (2) pantau tren setiap 3–6 bulan untuk <em>gearbox</em> atau sesuai jam operasi, (3) lakukan filtrasi korektif bila hanya kotor partikel tanpa kerusakan aditif, (4) ganti oli hanya saat batas kimia terlewati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah unit hidrolik menghemat 1.000 L oli/tahun (Rp 40 juta) karena uji lab membuktikan oli masih layak pakai meski kalender lama menyarankan ganti total. Latihan: bila biaya oli Rp 35 juta/tahun turun 30% berkat ganti berbasis kondisi, berapa penghematannya? Kunci jawaban: Rp 10,5 juta/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Syaratnya: titik pengambilan sampel harus benar-benar bersih dan representatif.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan kurva P-F Bab 2.</p>

  </details>

  <details>
  <summary><h3>D. Keterbatasan Analisis Oli dan Risiko Bias Sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kondisi di mana analisis oli gagal memberi peringatan tepat, seperti salah titik sampling, penambahan oli baru berlebih (<em>top-up</em>), atau cacat listrik [S4].</p>

  <h4>Poin bahasan</h4>
  <p><em>Makeup oil dilution</em>, sampel mati di dasar tangki, dan kegagalan lelah mendadak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan oli baru dalam jumlah besar secara rutin mengencerkan konsentrasi logam aus sehingga tren terlihat turun padahal keausan tetap tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) wajib catat jumlah <em>top-up</em> oli sejak sampel terakhir pada formulir lab, (2) ambil sampel dari jalur aliran aktif sebelum filter, (3) gunakan botol bersih segel pabrik, (4) jangan membandingkan hasil dari dua laboratorium berbeda metode tanpa kalibrasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tangki 100 L kehilangan 30 L oli akibat bocor lalu diisi ulang (<em>top-up</em>) 30 L oli baru bulan ini (volume tetap 100 L), angka ppm partikel aus terukur sekitar 30/100 = 30% lebih rendah secara semu. Latihan: mengapa mengambil sampel langsung dari keran dasar tangki menghasilkan hasil tidak akurat? Kunci jawaban: kotoran/air mengendap di dasar sehingga memberikan pembacaan terlalu kotor palsu.</p>

  <h4>Batas Cakupan</h4>
  <p>Penanganan limbah oli bekas mengikuti ketentuan lingkungan hidup.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan data lintas teknologi Bab 15.</p>

  </details>

  <details>
  <summary><h3>E. Memilih Uji Laboratorium Eksternal vs Kit Uji Cepat Lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan kecepatan hasil dengan kedalaman analisis saat memilih layanan lab luar atau alat uji cepat portabel [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Waktu tunggu lab (<em>turnaround time</em>), biaya per sampel, dan skrining cepat air/viskositas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan lab terakreditasi untuk tren lengkap rutin, dan alat uji lapangan cepat hanya untuk pemeriksaan segera pascagangguan atau penerimaan drum baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tetapkan paket uji standar per jenis mesin (tidak semua butuh uji mahal yang sama), (2) negosiasikan waktu lapor lab maksimal 3–5 hari kerja, (3) siapkan alur eskalasi telepon langsung untuk hasil tingkat kritis, (4) arsipkan semua laporan secara digital.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji rutin bulanan 20 unit dikirim ke lab luar, sementara tes retak air sederhana (<em>crackle test</em>) dipakai di bengkel untuk cek cepat tangki basah. Latihan: sebutkan 1 keunggulan lab terakreditasi dibanding alat uji cepat lapangan. Kunci jawaban: mampu membaca jenis elemen logam aus (Fe, Cu, Cr) dan oksidasi secara kuantitatif dan presisi. Perhitungan: untuk 20 unit × 4 uji/tahun = 80 sampel, waktu lapor lab 4 hari kerja dibanding hasil cepat lapangan langsung (0 hari) memberi jeda evaluasi 4 hari. Latihan: jika biaya lab Rp 750.000/sampel untuk 40 sampel/tahun, berapa anggaran tahunannya? Kunci jawaban: Rp 30 juta/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar kompetensi analis pelumas lapangan mengacu pada ISO 18436-4 [S4].</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi anggaran Bab 16.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teknologi 3: Termografi Inframerah (ISO 18434-1)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kegunaan termografi inframerah non-kontak untuk mendeteksi anomali panas pada instalasi listrik, isolasi termal, serta komponen mekanis dari jarak aman.</p>

  <details>
  <summary><h3>A. Prinsip Kerja dan Aplikasi Utama Termografi Inframerah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana kamera termografi memetakan radiasi panas permukaan menjadi citra suhu sesuai prosedur umum [S3].</p>

  <h4>Poin bahasan</h4>
  <p>Emisivitas (<em>ε</em>), radiasi inframerah, citra termal, dan perbandingan suhu antarkomponen sejenis (Δ<em>T</em>).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan praktis pembanding: perbedaan suhu Δ<em>T</em> antara dua fasa listrik berbeban serupa memberi indikator cepat adanya sambungan longgar/korosi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan beban alat minimal ~40%–50% rating agar panas anomali muncul jelas, (2) arahkan kamera tegak lurus (hindari pantulan cahaya luar), (3) bandingkan fasa R-S-T atau bantalan identik, (4) simpan foto termal beserta foto visual asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terminal fasa S menunjukkan 88 °C sementara fasa R dan T pada 45 °C (Δ<em>T</em> = 43 °C &rarr; prioritas perbaikan segera). Latihan: jika fasa A = 42 °C dan fasa B = 67 °C pada beban seimbang, berapa Δ<em>T</em>-nya? Kunci jawaban: 25 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Termografi hanya mengukur suhu <strong>permukaan luar</strong>; tidak dapat menembus kaca biasa atau pintu panel tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam pada aset motor &amp; panel Bab 10.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan Emisivitas dan Pantulan yang Menipu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah salah baca suhu pada permukaan logam mengilap (aluminium, baja tahan karat, tembaga telanjang) sesuai [S3].</p>

  <h4>Poin bahasan</h4>
  <p>Emisivitas rendah (&lt; 0,2) vs permukaan dicat/teroksidasi (&gt; 0,85) dan suhu pantulan latar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Logam mengilap memantulkan panas tubuh penguji atau lampu ruangan sehingga pembacaan suhu dapat meleset puluhan derajat jika nilai <em>ε</em> tidak disesuaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan selotip listrik hitam buram (<em>ε</em> ≈ 0,95) sebagai titik acuan pada logam mengilap bila aman dijangkau, (2) atur nilai <em>ε</em> kamera sesuai material, (3) hindari sudut pandang terlalu miring, (4) periksa apakah titik panas adalah pantulan lampu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa tembaga mengilap (<em>ε</em> ≈ 0,07) dapat terlihat dingin padahal panas; menempelkan pita hitam acuan (saat aman/mati) mengembalikan pembacaan akurat. Latihan: mengapa kamera termal tidak bisa langsung mengukur suhu melalui jendela kaca biasa? Kunci jawaban: kaca memblokir radiasi inframerah dan memantulkan panas ruangan. Perhitungan: pipa tembaga terbaca 38 °C pada <em>ε</em> salah vs suhu sebenarnya 74 °C setelah ditempel pita hitam (<em>ε</em> = 0,95) menimbulkan selisih kesalahan 74 − 38 = 36 °C. Latihan: terbaca 45 °C vs aktual 70 °C; berapa °C kesalahannya? Kunci jawaban: 25 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur kalibrasi optik laboratorium mengikuti pedoman rinci [S3].</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan data inspeksi Bab 15.</p>

  </details>

  <details>
  <summary><h3>C. Keunggulan Termografi untuk Panel Listrik dan Ruang Panas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memosisikan termografi sebagai alat pilihan pertama untuk mencegah kebakaran panel listrik, trafo, dan kerusakan isolasi tungku [S3].</p>

  <h4>Poin bahasan</h4>
  <p>Inspeksi tanpa henti produksi, deteksi jarak aman, dan verifikasi jendela inframerah (<em>IR window</em>).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk panel tertutup bertegangan menengah/tinggi, inspeksi aman dilakukan melalui jendela khusus transmisi inframerah (<em>IR window</em>) tanpa membuka pintu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) buka pintu panel hanya dengan izin kerja listrik dan APD busur api (<em>arc flash</em>) bila belum ada <em>IR window</em>, (2) pindai seluruh pemutus arus, kontaktor, dan sambungan busbar, (3) catat arus beban saat pengambilan gambar, (4) jadwalkan perbaikan saat pemadaman terencana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: survei termografi tahunan pada 40 panel menemukan 3 sambungan longgar yang berpotensi memicu kebakaran sebelum terjadi gangguan listrik. Latihan: sebutkan 1 keuntungan memasang <em>IR window</em> pada panel tegangan menengah. Kunci jawaban: inspeksi dapat dilakukan cepat tanpa membuka pintu sehingga menurunkan risiko paparan busur api. Perhitungan: inspeksi 40 panel melalui <em>IR window</em> @ 2 menit = 80 menit vs membuka pintu ber-APD penuh @ 12 menit = 480 menit, menghemat 400 menit (83,3%). Latihan: 20 panel × (10 − 2) menit = berapa menit dihemat? Kunci jawaban: 160 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar keselamatan kerja listrik bertegangan mengikuti regulasi K3 kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi MCSA Bab 8 untuk kelengkapan kesehatan motor listrik.</p>

  </details>

  <details>
  <summary><h3>D. Keterbatasan Termografi pada Mesin Mekanis Berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kenaikan suhu luar rumah bantalan sering baru muncul pada tahap degradasi lanjut dibanding sinyal getaran atau ultrasonik [S1], [S3].</p>

  <h4>Poin bahasan</h4>
  <p>Jeda termal (<em>thermal lag</em>), pendinginan aliran udara, dan deteksi tahap akhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan suhu bantalan 10–20 °C dapat menjadi tanda pelumasan kurang atau kerusakan parah, namun mungkin terlambat untuk beberapa komponen berkecepatan tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan termografi pada mekanikal sebagai skrining cepat tambahan (mis. mengecek <em>steam trap</em>, kopling panas, ban rem macet), (2) jangan menganggap suhu normal = bantalan 100% bebas cacat retak awal, (3) konfirmasi dengan getaran atau ultrasonik bila suhu naik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kipas luar ruangan terkena angin dingin, rumah bantalan retak dapat tampak normal secara termal walau getarannya sudah tinggi. Latihan: untuk memantau kondisi bantalan pompa kritis secara dini, manakah yang lebih sensitif—getaran atau termografi luar? Kunci jawaban: getaran (dan ultrasonik). Perhitungan: kenaikan suhu bantalan dari 50 °C ke 68 °C berarti Δ<em>T</em> = 18 °C (sudah melewati batas waspada 10–15 °C). Latihan: jika suhu awal 48 °C naik ke 60 °C, berapa Δ<em>T</em>-nya? Kunci jawaban: 12 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghindari ketergantungan berlebih pada satu alat.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait dengan kurva P-F Bab 2.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria Memilih Kamera Termal Sesuai Kebutuhan Pabrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari pembelian kamera resolusi rendah atau spesifikasi terlalu tinggi tanpa kecocokan jarak target dan ukuran objek [S3].</p>

  <h4>Poin bahasan</h4>
  <p>Resolusi detektor (piksel), rentang suhu, sensitivitas termal (NETD), dan rasio jarak-ke-titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin kecil ukuran baut terminal dan semakin jauh jarak inspeksi, semakin tinggi resolusi piksel kamera yang dibutuhkan agar suhu tidak tercampur latar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan objek terkecil dan jarak aman inspeksi terjauh, (2) pilih kamera beresolusi memadai (umumnya minimal 160×120 untuk dasar, 320×240+ untuk industri rutin), (3) pastikan kamera memiliki fokus yang baik dan fitur gabung foto visual, (4) jadwalkan kalibrasi berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kamera termal saku murah memadai untuk cek pipa jarak 1 m, tetapi kurang akurat untuk terminal kecil di langit-langit setinggi 6 m. Latihan: sebutkan 2 spesifikasi utama saat memilih kamera termografi industri. Kunci jawaban: resolusi detektor (piksel) dan rentang suhu/sensitivitas termal. Perhitungan: kamera dengan rasio jarak-ke-titik 120:1 pada jarak 6 m memiliki diameter titik ukur 6.000/120 = 50 mm. Latihan: pada jarak 3 m dengan rasio yang sama, berapa mm diameter titik ukurnya? Kunci jawaban: 25 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merekomendasikan merek dagang spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keputusan investasi Bab 16.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Teknologi 4: Analisis Ultrasonik Udara dan Struktur</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas peran ultrasonik (di atas 20 kHz) dalam menangkap kebocoran gas/udara bertekanan, pelumasan bantalan dini, serta fenomena listrik seperti corona dan arcing.</p>

  <details>
  <summary><h3>A. Prinsip Ultrasonik: Menangkap Gesekan, Turbulensi, dan Ionisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa frekuensi tinggi (&ge; 20 kHz) sangat terarah dan tahan terhadap kebisingan latar pabrik yang umumnya berfrekuensi rendah [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Sinyal frekuensi tinggi, sifat sangat terarah (<em>directional</em>), dan konversi heterodin ke suara terdengar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Telinga manusia mendengar hingga ~20 kHz, sedangkan alat ultrasonik memfokuskan rentang sekitar 20–100 kHz (paling umum ~40 kHz) yang cepat melemah di udara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan mode udara (<em>airborne</em>) untuk kebocoran gas/udara dan listrik, (2) gunakan probe kontak (<em>structure-borne</em>) untuk bantalan dan <em>steam trap</em>, (3) simpan nilai dasar dB tiap aset, (4) bandingkan perubahan terhadap titik referensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suara desis kecil kebocoran udara tekan yang tenggelam oleh suara mesin 90 dBA tetap tertangkap jernih lewat pemindai ultrasonik. Latihan: mengapa sinyal ultrasonik mudah digunakan untuk melacak lokasi tepat sumber bocor? Kunci jawaban: gelombangnya sangat terarah dan cepat melemah menjauhi sumber. Perhitungan: frekuensi ultrasonik standar 40 kHz berada 40 − 20 = 20 kHz di atas batas atas pendengaran manusia (20 kHz). Latihan: berapa kHz di atas ambang dengar untuk sinyal 38 kHz? Kunci jawaban: 18 kHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian las ultrasonik ketebalan pelat (NDT UT).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi deteksi kebocoran udara/kompresor Bab 11.</p>

  </details>

  <details>
  <summary><h3>B. Deteksi Kebocoran Udara Tekan dan Gas untuk Penghematan Energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan nilai ekonomi cepat survei ultrasonik kebocoran sistem udara bertekanan dan vakum [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Survei titik bocor, penandaan <em>tag</em> lokasi, dan estimasi rugi kW kompresor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem udara tekan industri, kebocoran yang tidak diperbaiki sering menghabiskan 20%–30% total konsumsi listrik kompresor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pindai seluruh sambungan pipa, selang, katup, dan FRL saat sistem bertekanan, (2) beri label <em>tag</em> lokasi dan taksir tingkat kebocoran dari angka dB, (3) catat dalam daftar kerja perbaikan bengkel, (4) pindai ulang setelah perbaikan untuk verifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menutup kebocoran yang membuang 15% beban kompresor 100 kW menghemat sekitar 15 kW terus-menerus selama jam operasi. Latihan: jika konsumsi kompresor 80 kW dan 25% hilang akibat bocor, berapa kW terbuang sia-sia? Kunci jawaban: 20 kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Gas berbahaya/beracun tetap wajib memakai detektor gas keselamatan khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi argumen ROI tercepat pada Bab 16.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan Dini Bantalan dan Pelumasan Berbasis Kondisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan probe kontak ultrasonik untuk mendengar kenaikan gesekan mikroskopis dan mencegah pelumasan berlebih maupun kurang [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>Condition-based greasing</em>, kenaikan dB dari <em>baseline</em> (+8 dB peringatan, +16 dB bahaya praktis), dan pencegahan <em>over-greasing</em>.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara praktis pada pemantauan bantalan, kenaikan &ge; 8 dB di atas nilai dasar menandakan gesekan awal/kebutuhan pelumas, sementara tetap naik setelah dilumasi menandakan kerusakan permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) catat angka dB dasar saat bantalan sehat, (2) pantau secara rutin pada titik kontak yang sama, (3) bila dB turun kembali ke dasar setelah diberi gemuk sedikit, masalah adalah kurang lumas, (4) jika dB justru naik atau tidak berubah, hentikan pompa gemuk dan cek cacat mekanis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan dengan <em>baseline</em> 30 dB terbaca 40 dB (naik +10 dB); pemberian sedikit gemuk menurunkannya kembali ke 31 dB sehingga terhindar dari kerusakan kering. Latihan: jika dB tetap 46 dB setelah pelumasan ringan dari dasar 30 dB, apa tindakan yang tepat? Kunci jawaban: hentikan penambahan gemuk dan jadwalkan diagnosis getaran/inspeksi bantalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Harus tetap mematuhi batas volume gemuk aman pada Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Berkolaborasi erat dengan getaran Bab 4 dan analisis oli Bab 5.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi Fenomena Listrik: Corona, Tracking, dan Arcing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan ultrasonik udara untuk menangkap suara percikan listrik tegangan menengah/tinggi melalui celah udara panel tertutup [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>Corona</em>, <em>surface tracking</em>, <em>arcing</em>, dan keamanan inspeksi jarak jauh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari termografi yang terhalang pintu baja, ultrasonik mampu mendeteksi suara pelepasan listrik melalui celah ventilasi atau sambungan pintu panel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pindai sepanjang celah pintu dan kisi ventilasi panel tegangan menengah sebelum membukanya, (2) dengarkan suara mendesis (corona) atau letupan (arcing), (3) konfirmasi temuan dengan analisis spektrum atau tim listrik, (4) jaga jarak aman sesuai aturan tegangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemindaian ultrasonik mendeteksi <em>tracking</em> pada isolator lembap sebelum timbul kegagalan hubung singkat yang merusak gardu. Latihan: apa keunggulan ultrasonik dibanding termografi saat memeriksa panel listrik yang tidak boleh dibuka pintunya? Kunci jawaban: ultrasonik dapat menangkap suara pelepasan listrik melalui celah pintu tanpa membuka panel. Perhitungan: jika inspeksi 20 panel tertutup memakai ultrasonik memakan 1,5 menit/panel (30 menit total) vs membuka panel 10 menit/panel (200 menit), penghematan waktu = 170 menit (85%). Latihan: 12 panel × 2 menit vs 8 menit; berapa menit dihemat? Kunci jawaban: 72 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis tingkat lanjut pelepasan muatan parsial (PD) memakai instrumen khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan termografi Bab 6/C.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Ultrasonik dan Cara Mengatasinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali batasan seperti tidak adanya informasi spektrum mekanis detail (mis. sulit membedakan <em>unbalance</em> vs <em>misalignment</em>) dan sifat sangat sensitif posisi probe [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Penempatan probe tidak konsisten, pantulan gelombang udara, dan sifat skrining awal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Geser posisi probe beberapa milimeter atau tekan terlalu miring dapat mengubah pembacaan dB secara signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tandai titik kontak logam bersih (tanpa cat tebal) untuk pengulangan konsisten, (2) selalu padukan ultrasonik dengan getaran untuk diagnosis akar mekanis, (3) gunakan perisai fokus (<em>horn</em>) di area bising terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suara <em>unbalance</em> halus jarang terbaca tajam di frekuensi ultrasonik tinggi sehingga getaran tetap diperlukan untuk analisis poros. Latihan: sebutkan 1 kekurangan utama ultrasonik untuk analisis pompa. Kunci jawaban: kurang mampu membedakan sumber mekanis berfrekuensi rendah seperti <em>unbalance</em> atau <em>misalignment</em>. Perhitungan: bila 1 probe miring memberi variasi ±6 dB terhadap <em>baseline</em> 30 dB (rentang 24–36 dB), ketidakpastian = 20%. Latihan: jika <em>baseline</em> 40 dB bervariasi ±4 dB, berapa rentangnya? Kunci jawaban: 36–44 dB.</p>

  <h4>Batas Cakupan</h4>
  <p>Mendorong pemakaian multi-teknologi Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi ke MCSA Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teknologi 5: Motor Current Signature Analysis (MCSA)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas peran MCSA untuk memantau kesehatan motor induksi listrik dari arus fasa di dalam panel MCC tanpa perlu menyentuh mesin yang berlokasi panas atau terpencil.</p>

  <details>
  <summary><h3>A. Prinsip Kerja MCSA dari Panel Kontrol Motor (MCC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana anomali elektrik maupun mekanis motor memodulasi bentuk gelombang arus fasa yang dapat dibaca langsung di panel [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Tang arus presisi (<em>CT clamp</em>), pita samping frekuensi (<em>sidebands</em>), dan pengukuran tanpa mematikan mesin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena diukur di panel MCC, MCSA ideal untuk motor pompa bawah air (<em>submersible</em>), kipas cerobong panas, atau motor di ruang berbahaya yang tidak bisa dijangkau sensor getaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pasang tang arus di kabel fasa dalam panel MCC dengan izin kerja listrik, (2) pastikan motor bekerja pada beban stabil (&ge; 60%–70% disarankan agar sinyal cacat jelas), (3) rekam sinyal arus cukup lama untuk resolusi frekuensi, (4) evaluasi tren antarwaktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor kipas cerobong panas bersuhu sekitar 80 °C tidak aman disentuh alat getaran genggam saat operasi sehingga MCSA dari panel MCC menjadi cara praktis memantau batang rotornya. Latihan: sebutkan 1 keunggulan lokasi pengukuran MCSA dibanding getaran. Kunci jawaban: pengukuran dilakukan dari panel MCC tanpa mendekati lokasi mesin yang berbahaya/terendam. Perhitungan: motor berating 120 A yang bekerja pada arus 85 A saat uji MCSA berada pada beban 85/120 × 100% = 70,8% (lulus syarat &ge; 60%–70%). Latihan: bila arus aktual 90 A dari rating 120 A, berapa persen bebannya? Kunci jawaban: 75%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemrosesan matematika transformasi spektrum arus mendalam tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi termografi panel Bab 6 dan profil motor Bab 10.</p>

  </details>

  <details>
  <summary><h3>B. Cacat yang Paling Efektif Dideteksi oleh MCSA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kekuatan khas MCSA: batang rotor patah/retak (<em>broken rotor bar</em>), eksentrisitas celah udara, dan beban mekanis berosilasi [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>Broken rotor bar</em>, cincin ujung retak, dan eksentrisitas statis/dinamis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batang rotor yang patah sering menimbulkan kenaikan getaran ringan saja pada awal kerusakan, tetapi memicu penurunan torsi, panas lebih, dan gagal <em>start</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) terapkan MCSA rutin pada motor daya besar (&ge; 75 kW atau motor kritis tegangan menengah), (2) bandingkan hasil dengan kondisi awal motor sehat, (3) jadwalkan pengujian listrik statis lanjutan bila ditemukan indikasi serius, (4) evaluasi jadwal perbaikan saat <em>turnaround</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deteksi dini 1 batang rotor retak pada motor kompresor besar memungkinkan pemesanan rotor pengganti sebelum motor terbakar saat <em>start-up</em> berikutnya. Latihan: cacat motor internal apa yang lebih spesifik dideteksi MCSA dibandingkan termografi luar? Kunci jawaban: batang rotor patah/retak atau eksentrisitas celah udara. Perhitungan: jika 1 motor MV (risiko mati mendadak Rp 500 juta) dipantau MCSA Rp 15 juta/tahun, rasio biaya terhadap risiko = 15/500 × 100% = 3%. Latihan: biaya Rp 20 juta dan risiko Rp 400 juta; berapa persen rasionya? Kunci jawaban: 5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah isolasi belitan tahap awal tetap memerlukan uji statis/ESA lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pemilihan aset motor Bab 10.</p>

  </details>

  <details>
  <summary><h3>C. Prasyarat Beban Stabil dan Tantangan Motor dengan VFD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kondisi operasi yang membuat pembacaan MCSA menjadi sulit atau tidak akurat, terutama beban sangat ringan dan fluktuasi VFD [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Beban minimum, fluktuasi torsi proses, dan harmonisa <em>inverter</em> (VFD).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada beban motor di bawah ~40%–50%, arus <em>slip</em> sangat kecil sehingga indikator batang rotor patah mudah tenggelam oleh gangguan sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) catat persentase arus aktual dibanding arus rating papan nama saat mengukur, (2) jadwalkan pengambilan data saat operasi proses penuh dan stabil, (3) untuk motor VFD, gunakan analis berpengalaman yang memahami distorsi harmonisa, (4) jangan membandingkan data beban rendah dengan beban penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor 100 A yang hanya menarik 30 A (30%) saat uji mungkin memberi hasil negatif palsu sehingga perlu diulang saat produksi penuh. Latihan: mengapa pembacaan MCSA lebih mudah diandalkan pada beban 80% dibanding beban 25%? Kunci jawaban: arus rotor lebih tinggi sehingga jejak cacat menonjol jelas di atas derau sinyal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain filter harmonisa VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kombinasi multi-teknologi Bab 13.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Duplikasi Antara MCSA dan Pengujian Listrik Statis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peran MCSA daring (saat motor jalan) dari pengujian tahanan isolasi/induktansi statis (saat motor mati) [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Pemantauan <em>online</em> (MCSA) vs uji <em>offline</em> (<em>megger</em>, <em>polarization index</em>, <em>surge test</em>).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MCSA melihat perilaku beban dan rotor saat hidup, sedangkan pengujian statis memeriksa kekuatan isolasi belitan terhadap tanah dan antarbelitan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan MCSA selama mesin beroperasi normal, (2) jadwalkan uji isolasi statis hanya saat penghentian perawatan terencana, (3) gunakan temuan MCSA sebagai pemicu uji statis lebih mendalam, (4) catat tren kedua jenis uji dalam satu riwayat motor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor yang menunjukkan perubahan anomali arus diprioritaskan menjalani uji statis lengkap pada penghentian bulanan berikutnya. Latihan: kapan pengujian tahanan isolasi (<em>megger</em>) dilakukan? Kunci jawaban: saat motor berhenti dan terisolasi listrik (<em>offline</em>). Perhitungan: bila 12 motor besar menjalani MCSA 2×/tahun (24 uji/tahun) dan uji statis 1×/tahun saat berhenti (12 uji/tahun), total evaluasi tahunan = 36 kali. Latihan: 8 motor dengan 2× MCSA dan 1× uji statis per tahun; berapa total evaluasi? Kunci jawaban: 24 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur keselamatan LOTO listrik merujuk standar K3 kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 15 (integrasi data).</p>

  </details>

  <details>
  <summary><h3>E. Kapan Investasi MCSA Layak Secara Finansial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas ukuran atau kekritisan motor yang membuat program MCSA memberikan nilai tambah lebih tinggi dari biayanya [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Motor tegangan menengah (MV), motor berdaya besar, dan jasa inspeksi berkala vs beli alat sendiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fasilitas dengan sedikit motor besar (&lt; 10 unit), menggunakan jasa inspeksi eksternal 1–2×/tahun biasanya jauh lebih ekonomis dibanding membeli alat dan melatih spesialis sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung jumlah motor Kelas A berdaya besar atau sulit diakses, (2) bandingkan biaya jasa luar tahunan dengan biaya pembelian alat + pelatihan, (3) mulai dari pengujian tahunan pada motor paling kritis, (4) perluas hanya bila terbukti bermanfaat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik dengan 6 motor MV kritis memanggil jasa MCSA tahunan sebesar Rp 30 juta/tahun dibanding investasi alat penuh Rp 300 juta+. Latihan: jika biaya sewa jasa Rp 25 juta/tahun dan risiko gagal 1 motor Rp 250 juta, berapa rasio risiko terhadap biaya pantau? Kunci jawaban: 10:1.</p>

  <h4>Batas Cakupan</h4>
  <p>Mendukung analisis biaya Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi ke teknologi keenam Bab 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teknologi 6: Performance Monitoring (Pemantauan Kinerja Proses)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana data operasi harian (tekanan, aliran, suhu proses, dan konsumsi daya) menjadi teknologi CM paling murah karena sensornya sering sudah terpasang di pabrik.</p>

  <details>
  <summary><h3>A. Memanfaatkan Data DCS/SCADA yang Sudah Ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah data operasi harian (laju aliran, tekanan, suhu, arus) menjadi indikator dini keausan atau penyumbatan mesin [S1], [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Efisiensi hidrolik/termal, penurunan kapasitas, dan tren perbandingan terhadap kurva desain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio efisiensi relatif = (kinerja aktual / kinerja referensi saat bersih) × 100%; penurunan &gt; 5%–10% pada beban sama adalah sinyal degradasi nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) ambil data operasi stabil saat mesin baru/sehabis servis sebagai garis dasar, (2) normalisasi pembacaan terhadap laju aliran atau beban yang sama, (3) pantau tren mingguan/bulanan, (4) selidiki bila arus naik sementara keluaran turun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa proses butuh arus naik dari 50 A ke 58 A (+16%) untuk menghasilkan debit sama menandakan peningkatan gesekan dalam atau erosi celah impeler. Latihan: jika keluaran pompa turun dari 100 m<sup>3</sup>/jam ke 88 m<sup>3</sup>/jam pada tekanan tetap, berapa persen penurunannya? Kunci jawaban: 12%.</p>

  <h4>Batas Cakupan</h4>
  <p>Data instrumen proses wajib terkalibrasi; sensor kotor dapat memicu tren palsu.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi data mekanis Bab 4–8.</p>

  </details>

  <details>
  <summary><h3>B. Indikator Kinerja Spesifik: Pompa, Kompresor, dan Penukar Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun parameter kunci yang paling peka untuk tiga aset energi besar tanpa memasuki teori termodinamika mendalam [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Head vs debit (pompa), suhu buang vs daya (kompresor), dan selisih suhu/Δ<em>P</em> (penukar kalor).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan penurunan tekanan (Δ<em>P</em>) melewati filter atau penukar kalor pada laju aliran tetap menandakan penyumbatan (<em>fouling</em>) yang makin parah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) catat pasangan nilai aliran dan beda tekanan pada kondisi bersih, (2) pantau suhu udara keluar kompresor terhadap suhu ruang, (3) jadwalkan pembersihan saat efisiensi turun di bawah ambang ekonomis, (4) dokumentasikan pemulihan performa pascaservis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Δ<em>P</em> penukar kalor naik dari 0,4 bar (bersih) menjadi 0,9 bar (+125%) pada laju aliran sama menandakan saatnya pembersihan terjadwal. Latihan: bila daya spesifik kompresor naik dari 6,0 kW per m<sup>3</sup>/menit menjadi 6,6 kW per m<sup>3</sup>/menit, berapa persen kenaikannya? Kunci jawaban: 10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan energi pabrik penuh merujuk rumpun Manajemen Energi dan Utilitas Pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 10 dan Bab 11.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali Batas Performance Monitoring (Terlambat untuk Retak Lokal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa penurunan performa proses jarang mendeteksi retak kecil bantalan atau batang rotor hingga kerusakan sudah cukup besar [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Sensitivitas agregat vs cacat lokal, variasi bahan baku, dan kebutuhan verifikasi mekanis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan performa sering baru terbaca setelah keausan memengaruhi celah aliran atau konsumsi daya secara makro.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan <em>performance monitoring</em> sebagai peringatan pelengkap dan pemicu optimasi efisiensi energi, (2) tetap pakai getaran/oli untuk memantau bantalan dan roda gigi, (3) koreksi analisis dari pengaruh suhu lingkungan atau variasi bahan baku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan bola pompa yang mulai <em>pitting</em> belum menaikkan konsumsi arus motor secara terukur, namun sudah terbaca lewat getaran. Latihan: mengapa data proses tidak bisa menggantikan analisis oli pada <em>gearbox</em> besar? Kunci jawaban: data proses tidak mendeteksi partikel logam aus maupun kontaminasi air di dalam pelumas. Perhitungan: bila efisiensi pompa turun dari 75% ke 72% (selisih 3 poin persentase), rugi daya pada motor 100 kW naik sekitar 4 kW. Latihan: penurunan efisiensi 10% pada beban 50 kW menaikkan daya masukan sekitar berapa kW (aproksimasi linear)? Kunci jawaban: ~5,6 kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan statistik alarm multivariat dibahas pada Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keseimbangan portofolio Bab 13.</p>

  </details>

  <details>
  <summary><h3>D. Menjaga Kualitas Sensor dan Validasi Data Operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah keputusan pemeliharaan keliru akibat alat ukur tekanan, aliran, atau suhu yang bergeser kalibrasinya (<em>drift</em>) [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Kalibrasi instrumen, sinyal macet (<em>flatline</em>), dan cek silang sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip pengolahan data [S5]: data sampah menghasilkan keputusan salah (<em>garbage in, garbage out</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) periksa secara berkala apakah angka sensor berubah wajar saat mesin hidup/mati, (2) cocokkan nilai sensor panel dengan alat ukur genggam terkalibrasi saat anomali muncul, (3) bersihkan pipa impuls pengukur tekanan dari endapan, (4) masukkan instrumen kritis ke jadwal kalibrasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alarm suhu bantalan tinggi di ruang kontrol ternyata berasal dari kabel RTD kendor setelah dicek ulang memakai termometer inframerah terkalibrasi. Latihan: apa langkah pertama sebelum membongkar pompa karena angka debit panel mendadak turun 30%? Kunci jawaban: verifikasi validitas sensor aliran dan posisi katup. Perhitungan: RTD panel terbaca 85 °C sedangkan termometer terkalibrasi membaca 68 °C menunjukkan galat <em>drift</em> +17 °C (25% relatif terhadap 68 °C). Latihan: panel 50 °C vs acuan 40 °C; berapa °C dan berapa persen galatnya? Kunci jawaban: +10 °C (25%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur kalibrasi metrologi laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung manajemen data Bab 15.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Cepat Enam Teknologi CM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan keunggulan, biaya relatif, dan domain kegagalan utama keenam teknologi dalam satu pandangan komparatif [S1], [S2], [S3], [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Getaran (mekanis berputar), oli (pelumas/aus), termografi (panas/listrik), ultrasonik (bocor/gesekan dini), MCSA (motor/panel), dan <em>performance</em> (efisiensi/aliran).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan praktis selalu memetakan: <em>aset &rarr; mode gagal dominan &rarr; teknologi paling sensitif &amp; terjangkau</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan tabel pembandingan saat menyusun proposal anggaran CM, (2) hindari memilih satu teknologi hanya karena alatnya sudah dimiliki, (3) gabungkan minimal 2 teknologi saling melengkapi untuk aset Kelas A, (4) tinjau ulang kecocokan tiap tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk motor-pompa kritis, kombinasi getaran (poros/bantalan) + termografi (terminal listrik) + kinerja aliran/tekanan menutup tiga domain risiko sekaligus. Latihan: pasangkan masalah ini ke teknologi paling tepat—kebocoran udara tekan vs sambungan kabel panel panas. Kunci jawaban: kebocoran udara tekan = ultrasonik, sambungan panel panas = termografi. Perhitungan: jika 1 paket multi-teknologi menutup 5 dari 6 mode kegagalan dominan pompa, cakupan deteksi = 5/6 × 100% = 83,3%. Latihan: 4 dari 5 mode tertutup; berapa persen cakupannya? Kunci jawaban: 80%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup blok pengenalan teknologi Bab 4–9 sebelum masuk ke pemilihan per kelas aset Bab 10–12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan utama ke Bab 10 (pompa &amp; motor).</p>

  </details>

  <details>
  <summary><h3>F. Peran Inspeksi Pancaindra Operator sebagai Teknologi Nol-Biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan pengamatan harian operator (lihat, dengar, cium, rasa getar ringan secara aman) sebagai lapis terluar sebelum teknologi instrumen bekerja [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>Look-listen-feel</em> aman, pelaporan anomali awal, dan disiplin rute keliling.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi visual sederhana tidak memerlukan investasi alat mahal tetapi sangat efektif menangkap kebocoran oli, baut lepas, sabuk berdecit, atau bau hangus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) latih operator mengenali kondisi normal mesinnya (suara halus, level oli jelas, bebas bocor), (2) sediakan daftar periksa singkat 5 menit per shift, (3) larang menyentuh bagian berputar atau sangat panas secara langsung, (4) teruskan temuan ke tim CM untuk validasi instrumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator melaporkan bau karet hangus pada penutup motor sehingga tim mekanik segera menghentikan kipas dan menyelamatkan motor dari kebakaran. Latihan: sebutkan 2 contoh anomali yang cepat tertangkap oleh inspeksi visual operator tanpa alat khusus. Kunci jawaban: kebocoran oli/tetesan di lantai dan baut fondasi atau sabuk aus/kendur. Perhitungan: jika operator melaporkan 6 temuan visual/minggu dan 2 di antaranya mencegah berhenti mendadak dalam sebulan, rasio nilai tambah = 2/24 × 100% = 8,3% (sangat tinggi dibanding biaya nol). Latihan: 10 laporan/minggu selama 4 minggu = berapa laporan/bulan? Kunci jawaban: 40 laporan/bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak boleh menggantikan pemeriksaan instrumen kuantitatif pada aset Kelas A.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sinergi Bab 13 dan penguatan budaya Bab 17.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemilihan Teknologi CM untuk Pompa dan Motor Listrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penentuan paket teknologi pemantauan yang tepat bagi dua aset paling umum di pabrik: pompa sentrifugal dan motor induksi listrik.</p>

  <details>
  <summary><h3>A. Paket CM Optimal untuk Pompa Sentrifugal Kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kombinasi teknologi yang menutup mode kegagalan dominan pompa: bantalan, segel, ketidaksejajaran, kavitasi, dan erosi impeler [S1], [S2].</p>

  <h4>Poin bahasan</h4>
  <p>Getaran (primer), <em>performance</em> debit/tekanan (sekunder), dan ultrasonik/oli (bila bervolume besar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pompa Kelas A umumnya memakai paket 2–3 teknologi: getaran bulanan + pantau tekanan/arus harian + cek oli/suhu berkala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan titik ukur getaran di rumah bantalan pompa dan motor tetap bertanda jelas, (2) pantau tekanan isap-buang untuk gejala kavitasi, (3) gunakan analisis oli pada pompa pelumas bak besar, (4) pantau kebocoran segel secara visual harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa proses 75 kW yang mengalami 2 kali kavitasi setahun terbantu dengan menggabungkan pemantauan tekanan isap harian (mendeteksi <em>strainer</em> tersumbat) dan getaran bulanan. Latihan: sebutkan teknologi utama untuk mendeteksi penurunan efisiensi akibat impeler pompa aus. Kunci jawaban: <em>performance monitoring</em> (head vs debit/arus). Perhitungan: bila erosi impeler menurunkan <em>head</em> pompa dari 50 m menjadi 44 m, penurunan = (50−44)/50 × 100% = 12%. Latihan: jika arus naik dari 60 A ke 69 A untuk debit sama, berapa persen kenaikan arusnya? Kunci jawaban: 15%.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail perbaikan akar masalah pompa dibahas penuh pada Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi Bab 4 dan Bab 9.</p>

  </details>

  <details>
  <summary><h3>B. Penyesuaian Teknologi untuk Pompa Selam (Submersible) dan Tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi kendala fisik pompa yang tidak terjangkau alat ukur genggam karena terendam air atau di dalam sumur [S1].</p>

  <h4>Poin bahasan</h4>
  <p>MCSA dari panel MCC, sensor getaran terendam permanen (bila ekonomis), dan pantau arus/debit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pompa selam tanpa sensor bawaan, MCSA dari panel kontrol ditambah pemantauan arus-debit adalah kombinasi paling praktis dan aman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pindahkan titik pantau ke panel listrik MCC (arus, tegangan, MCSA), (2) pantau laju pemompaan terhadap tinggi muka air sumur, (3) jadwalkan uji tahanan isolasi kabel/motor saat pemeliharaan berhenti, (4) evaluasi sensor permanen bila pompa sangat kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor pompa air limbah bawah tanah dipantau lewat MCSA tiap 3 bulan dan arus operasi harian sehingga teknisi tidak perlu sering masuk ruang terbatas berisiko gas. Latihan: mengapa <em>vibration pen</em> genggam tidak dapat dipakai pada pompa selam yang sedang bekerja? Kunci jawaban: bodi pompa terendam di dalam sumur sehingga tidak bisa disentuh langsung. Perhitungan: jasa MCSA 4×/tahun @ Rp 4 juta = Rp 16 juta/tahun dibanding sensor getaran terendam permanen Rp 80 juta (umur 5 tahun &rarr; Rp 16 juta/tahun + kabel); titik impasnya sekitar 5 tahun. Latihan: bila MCSA 2×/tahun @ Rp 4 juta, berapa biaya tahunannya? Kunci jawaban: Rp 8 juta/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur masuk ruang terbatas (<em>confined space</em>) mengikuti standar K3.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 8/A (MCSA).</p>

  </details>

  <details>
  <summary><h3>C. Paket CM Optimal untuk Motor Induksi Tegangan Rendah vs Menengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kedalaman teknologi antara motor kecil standar dan motor besar tegangan menengah (MV) yang berbiaya ganti tinggi [S1], [S3].</p>

  <h4>Poin bahasan</h4>
  <p>Motor LV standar (getaran + termografi panel) vs motor MV kritis (+ MCSA + analisis oli + uji isolasi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang praktis pengelompokan: motor &ge; 100 kW atau motor tanpa cadangan (SPOF) mendapat paket multi-teknologi penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) kelompokkan motor menurut daya, tegangan, dan kekritisan produksi, (2) pasang paket getaran + termografi untuk motor produksi umum, (3) tambahkan MCSA dan pemantauan suhu belitan untuk motor MV, (4) gunakan RTF atau cek operator untuk motor kecil murah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor MV 500 kW tanpa cadangan memakai getaran + MCSA + termografi terminal + oli bantalan luncur, sedangkan motor konveyor kecil 3 kW cukup dicek visual/suara. Latihan: sebutkan 2 teknologi utama untuk motor listrik standar di luar analisis getaran. Kunci jawaban: termografi inframerah (panel/terminal) dan MCSA (atau uji isolasi saat mati). Perhitungan: dari 40 motor pabrik, 6 unit berdaya &ge; 100 kW (6/40 × 100% = 15%) diprioritaskan mendapat paket multi-teknologi penuh. Latihan: jika 8 dari 40 motor berdaya &ge; 100 kW, berapa persen porsinya? Kunci jawaban: 20%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain ulang belitan motor.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dan Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Duplikasi Uji pada Pasangan Motor-Pompa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelaraskan jadwal pengukuran motor dan pompa dalam satu rute kunjungan agar menghemat waktu kerja analis [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Rute terpadu <em>drive train</em>, pembacaan serentak beban sama, dan satu laporan kesehatan unit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengukur motor minggu ini dan pompa minggu depan menimbulkan perbedaan beban proses sehingga menyulitkan diagnosis kopling.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gabungkan motor dan pompa sebagai satu pasangan peralatan pada daftar rute CMMS, (2) rekam data getaran dan suhu pada sesi operasi stabil yang sama, (3) laporkan satu status kesehatan gabungan (Normal/Waspada/Bahaya), (4) kirim satu rekomendasi perbaikan terpadu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggabungan rute memangkas waktu jalan kaki teknisi hingga 30% dibanding rute motor terpisah dari rute pompa. Latihan: mengapa pengambilan data motor dan pompa sebaiknya dilakukan saat kondisi beban yang sama? Kunci jawaban: agar pembacaan getaran dan interaksi kopling mencerminkan kondisi operasi yang konsisten. Perhitungan: menyatukan rute motor dan pompa memangkas durasi kunjungan dari 100 menit menjadi 70 menit, menghemat 30 menit (30%). Latihan: dari 80 menit menjadi 60 menit, berapa persen penghematannya? Kunci jawaban: 25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Mendukung efisiensi rute Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 13 (integrasi temuan).</p>

  </details>

  <details>
  <summary><h3>E. Checklist Pemilihan Teknologi Pompa & Motor Siap Pakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan acuan cepat 4 pertanyaan sebelum menetapkan teknologi CM bagi unit pompa atau motor baru [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Kekritisan, aksesibilitas fisik, jenis pelumasan (gemuk/oli), dan daya/tegangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kelayakan paket lengkap terpenuhi bila aset masuk Kelas A dan mudah dijangkau (atau bernilai sangat tinggi sehingga layak dipasang sensor tetap).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cek kelas kekritisan (Bab 3), (2) cek akses langsung saat operasi, (3) identifikasi jenis bantalan (oli vs gemuk) dan apakah berdaya MV, (4) kunci pilihan di <em>CM Master List</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa proses Kelas A, akses mudah, bantalan oli, motor 110 kW &rarr; paket: getaran bulanan + oli triwulanan + termografi panel + pantau tekanan harian. Latihan: motor 15 kW, Kelas C, cadangan tersedia; paket apa yang paling ekonomis? Kunci jawaban: inspeksi visual operator/skrining dasar (tidak perlu paket lengkap mahal). Perhitungan: paket CM pompa Kelas A (Rp 12 juta/tahun) vs Kelas C visual operator (Rp 1 juta/tahun) berbeda Rp 11 juta/unit/tahun. Latihan: untuk 10 pompa Kelas C, berapa total penghematan dibanding memaksakan paket Kelas A? Kunci jawaban: Rp 110 juta/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan pompa &amp; motor sebelum beralih ke <em>gearbox</em> dan kompresor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola kerja bagi Bab 11 dan Bab 12.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pemilihan Teknologi CM untuk Gearbox dan Kompresor</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan pemilihan teknologi CM bagi dua mesin berbiaya overhaul mahal: gearbox industri (kecepatan rendah–menengah) dan kompresor udara/gas.</p>

  <details>
  <summary><h3>A. Mengapa Analisis Oli dan Getaran Wajib Berpasangan pada Gearbox</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan sinergi oli dan getaran dalam mendeteksi kerusakan gigi (<em>pitting</em>, abrasi, retak) serta keausan bantalan <em>gearbox</em> [S1], [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Partikel logam Fe/Cr di oli, kontaminasi air, dan frekuensi kontak gigi (<em>gear mesh</em>).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>gearbox</em> berbeban berat, oli menangkap keausan halus dan air sejak awal, sementara getaran mengonfirmasi keparahan mekanis dan posisi poros bermasalah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) jadwalkan analisis oli rutin (setiap 3–6 bulan untuk unit kritis), (2) lakukan pengambilan data getaran pada poros masukan (rpm tinggi) dan poros keluaran (rpm rendah), (3) periksa suhu luar dengan termografi bila ada gejala panas, (4) gabungkan temuan sebelum memutuskan <em>overhaul</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji oli menunjukkan lonjakan Fe dan partikel serpihan besar; verifikasi getaran memastikan bantalan poros tengah mulai rusak sehingga perbaikan dapat dijadwalkan saat berhenti akhir pekan. Latihan: mengapa analisis oli saja belum tentu cukup untuk <em>gearbox</em> besar? Kunci jawaban: oli tidak selalu menunjukkan lokasi tepat bantalan/poros yang longgar atau tidak sejajar. Perhitungan: bila kombinasi oli + getaran mendeteksi 9 dari 10 cacat <em>gearbox</em> (90%) dibanding getaran saja 6 dari 10 (60%), peningkatan cakupan = +30 poin persentase. Latihan: oli saja 5/10 (50%) vs gabungan 9/10 (90%); berapa kenaikannya? Kunci jawaban: +40 poin persentase.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan frekuensi <em>gear mesh</em> (GMF) rinci dibahas pada Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4 dan Bab 5 secara bersamaan.</p>

  </details>

  <details>
  <summary><h3>B. Penyesuaian CM untuk Gearbox Berkecepatan Rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan strategi CM efektif ketika poros keluaran <em>gearbox</em> berputar sangat lambat (di bawah 100 rpm) sesuai [S1] dan [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Kombinasi oli + ultrasonik kontak + getaran frekuensi rendah (pada poros masukan bila perlu).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin rendah rpm poros keluaran, semakin besar ketergantungan pada analisis oli dan pemeriksaan visual gigi (borescope) saat berhenti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) ukur getaran pada poros masukan yang masih berputar cepat (mis. 1.500 rpm), (2) gunakan probe ultrasonik pada rumah bantalan keluaran yang lambat, (3) jaga rutin uji oli bersih ISO 4406 [S7], (4) lakukan inspeksi visual gigi melalui tutup inspeksi tiap tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>gearbox</em> pengaduk dengan poros keluaran 30 rpm dipantau utama lewat oli triwulanan + ultrasonik bulanan + borescope tahunan. Latihan: poros mana pada <em>gearbox</em> penurun kecepatan yang paling mudah dibaca alat getaran standar? Kunci jawaban: poros masukan (input shaft) karena berputar lebih cepat. Perhitungan: <em>gearbox</em> dengan poros masukan 1.500 rpm dan poros keluaran 30 rpm memiliki rasio reduksi 1.500/30 = 50:1. Latihan: jika input 1.500 rpm dan output 50 rpm, berapa rasio reduksinya? Kunci jawaban: 30:1.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan borescope memerlukan penghentian dan isolasi mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Bab 4/B.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan Teknologi CM untuk Kompresor Sekrup (Rotary Screw)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih teknologi inti bagi kompresor udara sekrup yang banyak dipakai di pabrik manufaktur [S1], [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Analisis oli (penting untuk oksidasi &amp; air), getaran bantalan/motor, ultrasonik bocor, dan suhu buang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompresor sekrup bekerja pada suhu oli tinggi sehingga degradasi oksidasi oli dan penyumbatan separator sering menjadi pemicu utama gangguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) jadwalkan uji oli berkala guna memantau viskositas, TAN, dan kontaminasi air, (2) pantau suhu udara keluar dan beda tekanan separator (<em>performance</em>), (3) lakukan getaran rutin pada bantalan penggerak, (4) adakan survei ultrasonik kebocoran jaringan pipa udara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kenaikan suhu buang kompresor dari 85 °C ke 98 °C mendorong pengecekan <em>oil cooler</em> sebelum unit mengalami <em>trip</em> otomatis saat jam sibuk. Latihan: sebutkan 2 teknologi paling berdampak bagi keandalan sekaligus penghematan energi kompresor sekrup. Kunci jawaban: analisis oli + <em>performance monitoring</em> (dan ultrasonik untuk kebocoran pipa). Perhitungan: kenaikan suhu buang kompresor dari 85 °C ke 98 °C berarti naik (98−85)/85 × 100% = 15,3% (+13 °C). Latihan: jika naik dari 80 °C ke 92 °C, berapa °C dan berapa persen kenaikannya? Kunci jawaban: +12 °C (15%).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain sistem pengering udara (<em>air dryer</em>) tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5, 7, dan 9.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan Teknologi CM untuk Kompresor Torak (Reciprocating)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan pemilihan teknologi terhadap getaran alami yang tinggi dan gerak bolak-balik pada kompresor torak [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Katup isap/buang panas (termografi/ultrasonik), oli karter, dan perbandingan tekanan antar-tingkat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai getaran keseluruhan kompresor torak secara alami jauh lebih tinggi dan berdenyut dibanding mesin putar murni sehingga mudah memicu salah baca bila memakai batas pompa standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan termografi pada tutup katup untuk mendeteksi katup bocor panas (lebih panas dari normal), (2) gunakan ultrasonik kontak untuk mendengar kebocoran katup internal, (3) pantau tekanan/suhu antar-tingkat (<em>interstage</em>), (4) uji oli karter secara berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu tutup katup buang silinder 2 terbaca 155 °C sementara silinder 1 hanya 115 °C (Δ<em>T</em> = 40 °C), menandakan katup bocor yang perlu diganti saat jadwal berhenti. Latihan: teknologi apa yang sangat efektif menangkap kebocoran katup kompresor torak tanpa membongkar silinder? Kunci jawaban: termografi inframerah dan/atau ultrasonik kontak.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kurva P-V silinder khusus memerlukan penganalisis kompresor torak tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan perbedaan mesin putar vs bolak-balik.</p>

  </details>

  <details>
  <summary><h3>E. Checklist Pemilihan Teknologi Gearbox & Kompresor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan ringkasan keputusan cepat untuk memastikan kombinasi teknologi pada <em>gearbox</em> dan kompresor sudah proporsional [S1], [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Volume oli, rasio kecepatan, jenis mesin (sekrup/torak), dan dampak berhenti produksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi minimal Kelas A: 2 teknologi pelengkap (mis. <em>gearbox</em> = oli + getaran; kompresor = oli + <em>performance</em>/termografi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) periksa volume oli dan kemudahan akses titik sampling, (2) verifikasi kecepatan poros untuk menyesuaikan metode getaran, (3) tentukan frekuensi rute (oli triwulanan, getaran bulanan, termografi/suhu bulanan-triwulanan), (4) simpan ke <em>CM Master List</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>gearbox</em> 250 L Kelas A dipilih memakai oli triwulanan, getaran poros input bulanan, dan termografi bantal blok tiap bulan. Latihan: jika kompresor torak menunjukkan lonjakan suhu di salah satu katup, teknologi konfirmasi cepat apa yang disarankan? Kunci jawaban: ultrasonik kontak (cek aliran balik gas). Perhitungan: jika uji oli 4×/tahun @ Rp 1 juta (Rp 4 juta) ditambah getaran 12×/tahun @ Rp 0,5 juta (Rp 6 juta), total biaya CM <em>gearbox</em> = Rp 10 juta/tahun. Latihan: 2 uji oli @ Rp 1,2 juta + 6 getaran @ Rp 0,5 juta = berapa per tahun? Kunci jawaban: Rp 5,4 juta/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 sebelum beralih ke kipas (<em>fan</em>) dan <em>belt conveyor</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada Bab 13 (integrasi temuan).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pemilihan Teknologi CM untuk Fan, Blower, dan Belt Conveyor</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penentuan teknologi CM bagi peralatan yang sering terpapar debu, panas, atau bentangan jarak jauh seperti kipas industri (fan/blower) dan belt conveyor.</p>

  <details>
  <summary><h3>A. Paket CM untuk Fan dan Blower Berkecepatan Tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi masalah klasik kipas seperti penumpukan debu di impeler (<em>unbalance</em>), resonansi rangka, dan keausan sabuk V-belt [S1], [S2].</p>

  <h4>Poin bahasan</h4>
  <p>Getaran poros/rumah bantalan (primer), termografi sabuk/bantalan, dan ultrasonik pelumasan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kipas industri rentan terhadap <em>unbalance</em> bertahap karena debu menempel tidak merata sehingga pemantauan getaran berkala sangat efisien mencegah kerusakan bantalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) ukur getaran di rumah bantalan sisi penggerak dan sisi beban, (2) periksa suhu sabuk dan kelurusan puli memakai termografi/laser, (3) jadwalkan pembersihan impeler berbasis tren getaran (bukan menunggu rusak), (4) gunakan sensor tetap bila kipas di posisi panas/tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tren getaran kipas exhaust naik perlahan tiap bulan akibat kerak debu; pembersihan impeler terencana mengembalikan getaran dari 5,5 mm/s ke 1,6 mm/s. Latihan: masalah utama apa yang paling sering muncul pada kipas di jalur udara berdebu? Kunci jawaban: ketidakseimbangan (<em>unbalance</em>) akibat penumpukan debu tidak merata di bilah. Perhitungan: pembersihan impeler menurunkan getaran kipas dari 5,5 mm/s menjadi 1,6 mm/s, reduksi (5,5−1,6)/5,5 × 100% = 70,9%. Latihan: dari 4,0 mm/s ke 1,2 mm/s, berapa persen penurunannya? Kunci jawaban: 70%.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur penyeimbangan lapangan merujuk Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Bab 4 dan Bab 6.</p>

  </details>

  <details>
  <summary><h3>B. Memilih CM untuk Sistem Belt Conveyor Berbentang Panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pendekatan berjenjang yang ekonomis untuk ratusan <em>idler roller</em> dan beberapa <em>drive pulley</em> di sepanjang konveyor [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Pendekatan dua lapis: unit penggerak (getaran + oli) vs ratusan rol jalur (termografi/ultrasonik/inspeksi cepat).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ekonomis memasang analisis getaran spektrum bulanan pada 300 rol kecil murah; gunakan skrining cepat inframerah/ultrasonik saat berjalan menyusuri jalur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) fokuskan CM lengkap (getaran + oli) pada motor, <em>gearbox</em>, dan bantalan <em>head/tail pulley</em>, (2) lakukan jalan inspeksi cepat dengan kamera termal atau ultrasonik untuk menemukan rol macet yang memanas (risiko kebakaran sabuk), (3) laporkan lokasi nomor rangka rol untuk penggantian saat berhenti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu survei termografi sepanjang konveyor 200 m menemukan 2 rol pengembalian bersuhu 95 °C (rol lain 35 °C) yang macet sebelum memotong sabuk karet. Latihan: mengapa rol konveyor yang macet berbahaya selain mempercepat keausan? Kunci jawaban: gesekan panas pada sabuk karet berpotensi memicu kebakaran. Perhitungan: inspeksi termografi 200 m menemukan 2 rol panas dari 200 rol (1% rol bermasalah) dengan biaya survei jauh di bawah bongkar manual. Latihan: bila 3 rol panas dari 150 rol, berapa persen rol terdeteksi bermasalah? Kunci jawaban: 2%.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbaikan fisik tumpahan material dan penyelarasan sabuk dibahas pada Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan efisiensi biaya Bab 3/D.</p>

  </details>

  <details>
  <summary><h3>C. Mengatasi Akses Sulit dan Debu pada Bantalan Conveyor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan teknik ukur aman pada bantal blok di ketinggian, bawah corong, atau area berputar tertutup pelindung [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Perpanjangan pipa pelumas/titik ukur, ultrasonik tanpa sentuh dekat, dan kamera termal jarak jauh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Utamakan keselamatan inspektor: jangan pernah melepas pelindung sabuk atau melangkah di atas konveyor hidup hanya demi menempelkan sensor getaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan termografi dari jarak aman di luar pagar pelindung untuk cek panas bantalan/sabuk, (2) pasang konektor kabel permanen untuk titik getaran di dalam pelindung, (3) jadwalkan pembersihan sensor berkala dari debu tebal, (4) pakai LOTO untuk inspeksi fisik dekat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasang kabel sensor pendek ke kotak baca di luar pagar pengaman memungkinkan pengukuran getaran <em>head pulley</em> tanpa risiko tersangkut putaran. Latihan: sebutkan 1 alat CM non-kontak yang aman dipakai dari luar pagar pengaman konveyor berjalan. Kunci jawaban: kamera termografi inframerah (atau pemindai ultrasonik udara jarak dekat aman). Perhitungan: jika jarak aman pengamatan termografi dari luar pagar 2,0 m dan kecepatan konveyor 2,5 m/s, waktu paparan risiko terjepit mekanis bagi inspektor = 0 detik karena tanpa kontak. Latihan: dari 8 titik ukur sulit yang dipindahkan konektornya ke luar pagar, berapa persen yang aman dijangkau tanpa bongkar bila total ada 10 titik? Kunci jawaban: 80%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar konstruksi pelindung mesin rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan kriteria akses Bab 4/E.</p>

  </details>

  <details>
  <summary><h3>D. Memantau Kopling, V-Belt, dan Rantai Penggerak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan termografi dan inspeksi visual/stroboskop untuk memantau komponen transmisi daya antara motor dan beban [S1], [S3].</p>

  <h4>Poin bahasan</h4>
  <p>Sabuk panas akibat selip, ketidakselarasan puli, dan keausan pin rantai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selip sabuk menimbulkan panas gesekan tinggi dan kerugian efisiensi listrik; perbedaan suhu &gt; 10 °C pada satu sabuk dibanding pasangan sabuknya menandakan tegangan tidak merata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pindai sabuk yang sedang berjalan dengan kamera termal dari luar pelindung jala, (2) periksa serbuk karet hitam di lantai (tanda awal aus/tidak sejajar), (3) jadwalkan pengecekan tegangan saat berhenti, (4) evaluasi lampu stroboskop untuk inspeksi rantai/kopling saat hidup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu sabuk terluar 68 °C dibanding dua sabuk lainnya 48 °C menandakan ketegangan tidak seimbang yang segera diperbaiki sebelum putus. Latihan: tanda visual murah apa di lantai bawah konveyor yang menandakan masalah penyelarasan V-belt? Kunci jawaban: tumpukan serbuk karet hitam halus hasil kikisan sabuk. Perhitungan: suhu sabuk terluar 68 °C dibanding sabuk lain 48 °C menghasilkan Δ<em>T</em> = 20 °C (melewati ambang praktis 10 °C). Latihan: jika 62 °C vs 47 °C, berapa Δ<em>T</em> dan statusnya? Kunci jawaban: 15 °C (melewati ambang 10 °C).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail perbaikan alignment puli berada di Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemantauan <em>drive train</em> Bab 10/D.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Matriks Cepat Pemilihan Teknologi Enam Kelas Aset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan rekomendasi Bab 10–12 ke dalam satu peta acuan siap pakai untuk tim keandalan pabrik [S1], [S2], [S3], [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Pompa, motor, <em>gearbox</em>, kompresor, <em>fan</em>, dan <em>belt conveyor</em>.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kelas aset dipasangkan minimal 1 teknologi <strong>primer</strong> (penutup mode gagal dominan) dan 1 teknologi <strong>sekunder</strong> (pelengkap domain berbeda).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pompa = getaran + <em>performance</em>, (2) motor = getaran + termografi (+ MCSA untuk MV), (3) <em>gearbox</em> = oli + getaran (+ ultrasonik bila lambat), (4) kompresor = oli + <em>performance</em>/termografi, (5) <em>fan</em> = getaran + termografi/ultrasonik, (6) konveyor = getaran/oli penggerak + termografi jalur rol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik baru dengan 10 pompa, 2 <em>gearbox</em>, dan 1 konveyor langsung dapat menyusun kebutuhan alat/jasa awal tanpa menebak-nebak. Latihan: sebutkan pasangan teknologi primer dan sekunder paling tepat untuk <em>gearbox</em> kritis. Kunci jawaban: analisis oli dan analisis getaran. Perhitungan: 10 pompa + 2 <em>gearbox</em> + 1 konveyor = 13 aset utama yang membutuhkan minimal 13 × 2 = 26 pasangan teknologi primer-sekunder pada daftar induk. Latihan: untuk 8 aset dengan masing-masing 2 teknologi, berapa total penugasan teknologi? Kunci jawaban: 16 penugasan.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks adalah panduan awal; tetap sesuaikan dengan histori kegagalan spesifik lokasi (Bab 3/C).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan sinergi Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kombinasi Teknologi yang Saling Melengkapi (Multi-Tech)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menggabungkan dua atau lebih teknologi CM secara cerdas agar saling mengonfirmasi temuan dan menekan alarm palsu tanpa membengkakkan anggaran.</p>

  <details>
  <summary><h3>A. Konsep Pertahanan Berlapis dalam Diagnosis Aset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana kombinasi dua domain fisik berbeda meningkatkan keyakinan keputusan sebelum membongkar mesin [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Konfirmasi silang (<em>cross-validation</em>), penurunan <em>false positive</em>, dan ketepatan diagnosis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan <em>overhaul</em> besar pada aset Kelas A sebaiknya didukung minimal 2 bukti independen apabila memungkinkan (mis. oli kotor logam + spektrum getaran bantalan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tetapkan teknologi pemicu skrining cepat, (2) tentukan teknologi konfirmasi bila ambang waspada dilewati, (3) jangan membongkar aset mahal hanya berdasarkan satu angka sensor tunggal yang belum dicek ulang, (4) catat semua bukti pada satu tiket rekomendasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu bantalan naik 15 °C dikonfirmasi ulang dengan getaran (normal) dan cek termometer kontak ternyata hanya akibat sensor panel bergeser; pembongkaran sia-sia berhasil dihindari. Latihan: mengapa konfirmasi silang dengan teknologi kedua sangat penting sebelum menghentikan lini produksi utama? Kunci jawaban: menurunkan risiko alarm palsu dan biaya berhenti produksi yang tidak perlu. Perhitungan: verifikasi teknologi kedua seharga Rp 1 juta yang mencegah 1 pembongkaran salah senilai Rp 35 juta menghasilkan rasio manfaat-biaya 35:1. Latihan: biaya cek Rp 2 juta mencegah bongkar sia-sia Rp 40 juta; berapa rasio manfaat-biayanya? Kunci jawaban: 20:1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak semua aset perlu 3–4 teknologi sekaligus; batasi pada aset Kelas A.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3 dan Bab 9/E.</p>

  </details>

  <details>
  <summary><h3>B. Skenario Sinergi 1: Deteksi Dini Kegagalan Bantalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan ultrasonik, analisis oli, getaran, dan suhu dalam alur waktu yang tepat untuk mengawal umur bantalan kritis [S1], [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Urutan deteksi: gesekan awal (ultrasonik) &rarr; partikel aus (oli) &rarr; cacat fisik (getaran) &rarr; panas akhir (termografi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan berurutan menghemat waktu analis: gunakan ultrasonik/oli sebagai penyaring dini dan getaran spektrum untuk menentukan waktu sisa perbaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) lacak perubahan dB ultrasonik untuk memandu pelumasan, (2) gunakan uji oli pada sistem bak untuk memantau air/debu, (3) aktifkan analisis getaran lebih rapat saat gejala mulai naik, (4) jadwalkan penggantian saat lonjakan getaran mengonfirmasi cacat nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan menunjukkan kenaikan +9 dB ultrasonik dan diperiksa getaran; terbukti belum rusak parah sehingga cukup pelumasan ulang dan pemantauan diperketat dari bulanan ke mingguan. Latihan: jika oli menunjukkan kenaikan partikel besi dan getaran juga mengonfirmasi cacat lintasan, apa langkah logis selanjutnya? Kunci jawaban: rencanakan penggantian bantalan secara terjadwal sebelum macet. Perhitungan: kenaikan ultrasonik +9 dB dari dasar 30 dB (menjadi 39 dB) melewati batas peringatan praktis +8 dB (kelebihan 1 dB di atas ambang). Latihan: jika <em>baseline</em> 28 dB naik ke 38 dB, berapa dB kenaikannya? Kunci jawaban: +10 dB.</p>

  <h4>Batas Cakupan</h4>
  <p>Kebutuhan pemeliharaan proaktif pelumasan tetap mengikuti Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan kurva P-F Bab 2.</p>

  </details>

  <details>
  <summary><h3>C. Skenario Sinergi 2: Membedakan Masalah Elektrik dan Mekanis pada Motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memadukan MCSA, getaran, dan termografi untuk menghindari kesalahan menuduh bantalan atau pompa ketika sumber gangguan sebenarnya adalah listrik [S1], [S3].</p>

  <h4>Poin bahasan</h4>
  <p>Ketidakseimbangan fasa, sambungan kendor, batang rotor patah, dan getaran resonansi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila motor bergetar tetapi hilang seketika saat sakelar listrik diputus (<em>coast-down</em>), masalahnya umumnya bersifat elektrikal/elektromagnetik, bukan <em>unbalance</em> mekanis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cek termografi kotak terminal dan panel MCC, (2) cek arus tiga fasa/MCSA untuk ketidakseimbangan fasa atau batang rotor, (3) cek getaran di rumah bantalan, (4) tentukan tim penindak lanjut (mekanik vs listrik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim mekanik hampir membongkar motor karena getaran naik, namun cek termografi menunjukkan satu fasa longgar di terminal sehingga arus tidak seimbang. Latihan: apa petunjuk sederhana untuk memisahkan sumber getaran mekanis dari gangguan elektromagnetik pada motor? Kunci jawaban: gangguan elektromagnetik langsung menghilang seketika saat daya listrik diputus (meski poros masih berputar melambat). Perhitungan: bila 3 fasa motor normal terbaca 40 A, 40 A, 41 A (rata-rata 40,3 A; deviasi maks 1,7%) tetapi saat terminal longgar terbaca 40 A, 40 A, 52 A (rata-rata 44 A; deviasi 18,2%), ketidakseimbangan melonjak > 10×. Latihan: hitung rata-rata arus 30 A, 32 A, dan 28 A. Kunci jawaban: 30 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian tegangan tinggi dilakukan oleh personel listrik berlisensi.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 4, Bab 6, dan Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Redundansi yang Memboroskan Biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kapan penambahan teknologi kedua justru tidak memberi informasi baru yang sepadan dengan biayanya [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Tumpang tindih fungsi, analisis nilai tambah informasi, dan penyederhanaan portofolio.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip hemat: setiap teknologi tambahan harus menutup <strong>minimal 1 mode kegagalan kritis baru</strong> yang belum terdeteksi baik oleh teknologi primer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bandingkan daftar mode kegagalan yang tertutup oleh tiap teknologi, (2) hapus pengujian mahal yang tidak pernah mengubah keputusan perbaikan selama 2 tahun, (3) alihkan anggaran ke aset kritis yang belum terpantau, (4) evaluasi ulang tiap tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menjalankan uji oli lab mahal setiap bulan pada pompa kecil murah yang sudah aman dipantau getaran sederhana adalah pemborosan anggaran. Latihan: syarat apa yang harus dipenuhi sebelum menambahkan teknologi CM ketiga pada satu aset? Kunci jawaban: mampu menutup mode kegagalan kritis yang belum tercakup dua teknologi sebelumnya. Perhitungan: menghapus 1 uji redundan seharga Rp 1,5 juta/kuartal pada 10 aset menghemat 10 × 4 × Rp 1,5 juta = Rp 60 juta/tahun. Latihan: 8 aset × 2 uji/tahun × Rp 2 juta; berapa penghematan tahunannya? Kunci jawaban: Rp 32 juta/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Mendukung kelayakan biaya Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Bab 3/D.</p>

  </details>

  <details>
  <summary><h3>E. Menyatukan Laporan Multi-Teknologi dalam Satu Status Aset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan hasil dari berbagai tim (getaran, oli, termografi, listrik) dalam satu ringkasan visual sederhana bagi perencana dan manajer pabrik [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Status lampu lalu lintas (Hijau-Kuning-Merah), aturan kondisi terburuk (<em>worst-case rule</em>), dan satu daftar prioritas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan agregasi status: apabila getaran = Hijau, termografi = Hijau, tetapi oli = Merah, maka status gabungan aset tersebut otomatis menjadi <strong>Merah</strong> (perlu tindakan segera).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) standarisasi kode status 3 warna lintas seluruh teknologi, (2) gabungkan temuan dalam satu rapat mingguan terpadu, (3) buat tepat satu rekomendasi tindakan per aset agar tidak saling bertabrakan, (4) lacak hingga status kembali Hijau pascaperbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu laporan mingguan 1 halaman yang merangkum 50 aset jauh lebih dibaca manajer daripada 4 berkas PDF terpisah masing-masing 20 halaman. Latihan: jika pompa berstatus getaran Kuning, oli Hijau, dan tekanan isap Merah, apa status keseluruhannya? Kunci jawaban: Merah (mengikuti indikator terburuk).</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur integrasi data lebih lanjut dibahas pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok strategi teknis sebelum Bab 14 (interval &amp; rute).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Desain Rute, Interval Pengukuran, dan Standar Eksekusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara merancang rute pengukuran yang efisien, menetapkan interval yang konsisten, serta memastikan pengulangan titik ukur yang akurat.</p>

  <details>
  <summary><h3>A. Menyusun Rute Pengukuran Berdasarkan Geografi dan Kekritisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan aset berdasarkan lokasi fisik dan interval waktu agar teknisi tidak membuang waktu berjalan bolak-balik di pabrik [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Pengelompokan area, rute mingguan/bulanan/triwulanan, dan kapasitas jam kerja per rute.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target waktu efektif satu rute alat portabel adalah sekitar 2–4 jam kerja bersih agar kualitas pengamatan analis tetap terjaga dan tidak kelelahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) petakan seluruh aset <em>CM Master List</em> pada denah area pabrik, (2) pisahkan rute Kelas A (lebih sering) dari Kelas B, (3) urutkan titik ukur searah aliran jalan logis, (4) hitung durasi standar termasuk jeda keselamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penataan ulang rute 40 pompa dari urutan abjad menjadi urutan area memotong waktu tempuh teknisi dari 4 jam menjadi 2,5 jam (hemat 37,5%). Latihan: dari 240 menit turun ke 180 menit, berapa persen penghematan waktu? Kunci jawaban: 25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan shift pabrik secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan output <em>CM Master List</em> Bab 3/E.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan Interval Awal untuk Enam Teknologi CM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan rentang interval awal yang realistis sebelum fasilitas memiliki data historis sendiri untuk kalibrasi P-F [S1], [S3], [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Interval getaran, oli, termografi, ultrasonik, MCSA, dan <em>performance</em>.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Acuan awal praktis untuk aset Kelas A: <em>performance</em> = harian/mingguan, getaran &amp; ultrasonik = bulanan, oli &amp; termografi = triwulanan (panel listrik umumnya 6–12 bulanan), MCSA = 6–12 bulanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan acuan awal sesuai kelas aset dan beban kerja, (2) percepat interval 2× lipat apabila status aset masuk zona Kuning (waspada), (3) lakukan evaluasi pasca-12 bulan untuk menyesuaikan interval, (4) jangan melompati jadwal saat musim sibuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>gearbox</em> Kelas A awalnya diuji oli tiap 3 bulan; saat kadar partikel aus masuk batas waspada, interval dipercepat menjadi tiap 1 bulan sampai akar masalah ditemukan. Latihan: bila status aset normal dan interval awal bulanan lalu diperketat 2× lipat saat waspada, berapa interval barunya? Kunci jawaban: setiap 2 minggu (setengah bulan).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan statistik dinamis interval/alarm berada di Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan kurva P-F Bab 2/B.</p>

  </details>

  <details>
  <summary><h3>C. Standardisasi Titik Ukur dan Kondisi Beban Saat Pengambilan Data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap pengukuran ulang diambil pada titik fisik dan kondisi operasi yang identik agar tren antarwaktu valid [S1], [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Tanda permanen titik ukur (<em>pad/dot</em>), pencatatan beban/rpm, dan suhu kerja stabil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengukur getaran saat mesin baru jalan 5 menit dingin dibanding setelah 4 jam beban penuh dapat memicu selisih pembacaan yang menyesatkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cat tanda titik ukur dengan warna terang atau pasang kancing logam permanen, (2) catat persen beban, tekanan, atau arus aktual setiap kali mengambil data, (3) pastikan mesin sudah mencapai suhu operasi normal, (4) catat bila ada perubahan perawatan baru saja dilakukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbandingan foto termal panel listrik pada beban 20% pagi hari vs 85% siang hari tidak sebanding karena panas sebanding kuadrat arus (<em>I</em><sup>2</sup>·<em>R</em>). Latihan: mengapa perbandingan suhu sambungan kabel wajib mencatat arus beban saat foto diambil? Kunci jawaban: panas sambungan naik kuadratik mengikuti arus sehingga arus berbeda menghasilkan suhu berbeda meski kondisi sambungan sama. Perhitungan: karena rugi panas sambungan sebanding kuadrat arus (<em>I</em><sup>2</sup>·<em>R</em>), beban 85 A menghasilkan panas (85/20)<sup>2</sup> ≈ 18,1× lipat dibanding beban 20 A. Latihan: beban 60 A vs 30 A menghasilkan berapa kali lipat panas sambungan? Kunci jawaban: 4× lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga keutuhan data tren Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku untuk seluruh teknologi Bab 4–9.</p>

  </details>

  <details>
  <summary><h3>D. Protokol Eskalasi Cepat Ketika Menemukan Anomali Kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan alur komunikasi darurat agar temuan bahaya tidak tertimbun di dalam file laporan mingguan saat mesin terancam rusak atau terbakar [S1], [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Ambang eskalasi cepat, pemberitahuan lisan + tertulis, dan kewenangan menghentikan unit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Temuan tingkat Merah (risiko keselamatan jiwa, kebakaran panel, atau kerusakan fatal segera) wajib dilaporkan langsung dalam &le; 1–2 jam setelah terdeteksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tetapkan daftar kontak pengawas operasi dan pemeliharaan tiap shift, (2) hubungi langsung lewat telepon/radio saat menemukan kondisi kritis, (3) susul dengan ringkasan tertulis berisi bukti dan saran tindakan segera, (4) pantau hingga aset diamankan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inspektur termografi menemukan terminal trafo 140 °C langsung menelepon manajer listrik dalam 15 menit alih-alih menunggu rapat laporan hari Jumat. Latihan: berapa batas waktu ideal untuk melaporkan temuan Merah berisiko kebakaran panel? Kunci jawaban: segera (dalam hitungan menit hingga maksimal 1–2 jam). Perhitungan: eskalasi langsung dalam 15 menit (0,25 jam) dibanding menunggu rapat mingguan 5 hari (120 jam) memberi waktu reaksi 119,75 jam lebih cepat. Latihan: bila terdeteksi Senin pagi dan dilaporkan dalam 1 jam vs menunggu Jumat (96 jam), berapa jam lebih cepat? Kunci jawaban: 95 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Selaras dengan prinsip eskalasi darurat K3 lokasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus tindak lanjut Bab 17.</p>

  </details>

  <details>
  <summary><h3>E. Mengukur Kepatuhan Jadwal Rute CM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memantau kedisiplinan pelaksanaan jadwal CM agar tidak ada titik kritis yang terlewat berbulan-bulan tanpa disadari [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>Route compliance</em> (%), alasan aset dilewati (<em>missed asset</em>), dan penjadwalan ulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Kepatuhan Rute</em> (%) = jumlah aset selesai diukur sesuai jadwal / total aset dalam rute × 100% (target &ge; 95%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung persentase aset selesai diukur di tiap akhir bulan, (2) catat alasan bila ada unit dilewati (mis. sedang berhenti atau rusak), (3) jadwalkan ulang unit yang sedang berhenti begitu kembali beroperasi, (4) tinjau hambatan bila kepatuhan &lt; 90%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 40 aset pada rute bulanan, 36 selesai diukur dan 4 sedang berhenti pemeliharaan sehingga kepatuhan mentah 90% (atau 100% dari aset yang beroperasi). Latihan: jika 38 dari 40 aset selesai diukur tepat waktu, berapa persen kepatuhan rutenya? Kunci jawaban: 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi salah satu KPI inti pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi ke Bab 14/F.</p>

  </details>

  <details>
  <summary><h3>F. Penanganan Unit yang Sedang Mati atau Standby Saat Jadwal Rute</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan prosedur jelas untuk aset cadangan yang jarang menyala agar tetap terpantau kondisinya tanpa mengganggu produksi [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Jadwal <em>run-test</em> berkala, rotasi operasi mingguan, dan pencatatan status <em>standby</em>.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran getaran dan arus hanya valid saat unit berjalan pada beban operasional normal; menandai unit “diam” terus-menerus menyembunyikan risiko gagal <em>start</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) koordinasikan jadwal rotasi pompa/kompresor cadangan dengan operator sebelum hari rute, (2) ukur segera setelah unit mencapai suhu/beban stabil, (3) untuk unit yang lama berhenti, lakukan uji putar ringan atau cek tahanan isolasi motor sebelum dinyalakan penuh, (4) pastikan unit benar-benar siap pakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2 pompa cadangan dijadwalkan bertukar giliran tiap awal minggu tepat satu hari sebelum jadwal rute CM bulanan sehingga semua unit terukur merata. Latihan: mengapa berbahaya bila pompa cadangan tidak pernah diuji jalan saat rute CM? Kunci jawaban: bantalan/segel dapat macet dan kerusakan baru ketahuan tepat ketika unit utama gagal. Perhitungan: jika 4 dari 40 pompa berstatus <em>standby</em> dirotasi tiap minggu, seluruh 4 pompa selesai diukur dalam 1 siklus rute bulanan (cakupan 100%). Latihan: jika 3 dari 5 unit <em>standby</em> berhasil diuji bulan ini, berapa persen cakupannya? Kunci jawaban: 60%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup blok manajemen rute sebelum masuk ke Bab 15 (pengolahan data).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan redundansi Bab 3/B.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Arsitektur Data, Pelaporan, dan Integrasi CMMS (ISO 13374-1)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas alur pengolahan data CM dari sensor hingga menjadi perintah kerja perbaikan yang terintegrasi rapi dalam CMMS mengacu pada kerangka umum ISO 13374-1:2003.</p>

  <details>
  <summary><h3>A. Enam Blok Pemrosesan Data Mengacu ISO 13374-1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alur standar perubahan data mentah menjadi keputusan pemeliharaan terstruktur sesuai kerangka [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Akuisisi data, manipulasi data, deteksi keadaan, penilaian kesehatan, prediksi umur, dan saran keputusan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Enam blok [S5] menjamin bahwa data mentah tidak berhenti di grafik rumit, melainkan berujung pada <em>advisory generation</em> (saran tindakan konkret).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan data dikumpulkan dengan ID aset baku (akuisisi), (2) bersihkan anomali sensor salah (manipulasi), (3) bandingkan dengan batas normal/waspada (deteksi), (4) simpulkan tingkat keparahan dan sisa waktu aman, (5) kirim saran tindakan ke perencana kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik getaran naik dari 1,5 mm/s ke 5,2 mm/s diterjemahkan menjadi rekomendasi jelas: “Jadwalkan ganti bantalan sisi beban pompa P-102 dalam 3 minggu ke depan.” Latihan: apa keluaran akhir yang paling penting dari keenam blok [S5] bagi tim pemeliharaan? Kunci jawaban: saran tindakan/keputusan perbaikan yang jelas dan terjadwal. Perhitungan: kenaikan getaran dari 1,5 mm/s ke 5,2 mm/s berarti naik (5,2−1,5)/1,5 × 100% = 246,7% (+3,7 mm/s). Latihan: dari 2,0 mm/s ke 5,0 mm/s, berapa persen kenaikannya? Kunci jawaban: 150%.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar protokol jaringan komunikasi perangkat lunak tidak dibahas teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung penyusunan laporan Bab 13/E.</p>

  </details>

  <details>
  <summary><h3>B. Menghubungkan Laporan CM ke Work Order CMMS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun jembatan praktis agar setiap temuan Kuning/Merah langsung memicu nomor perintah kerja (WO) yang dapat dilacak hingga tuntas [S1], [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Integrasi tiket, kode penanda sumber CM, dan verifikasi pascaperbaikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks konversi temuan = temuan Waspada/Bahaya yang berubah menjadi WO resmi / total temuan Waspada/Bahaya × 100% (target 100%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) lampirkan bukti foto/grafik langsung ke dalam WO CMMS, (2) beri label asal “PdM/CM” agar manfaat program mudah dilacak, (3) minta teknisi mencatat kondisi rusak sebenarnya saat membongkar (umpan balik akurasi), (4) lakukan ukur ulang pascaperbaikan untuk memastikan masalah hilang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 15 temuan Waspada kuartal ini, seluruh 15 temuan dibuatkan WO resmi dan 14 di antaranya terkonfirmasi saat pembongkaran (akurasi 93,3%). Latihan: mengapa umpan balik temuan fisik bengkel setelah bongkar penting bagi analis CM? Kunci jawaban: mengkalibrasi ketepatan diagnosis sehingga mengurangi salah tafsir di masa depan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi teknis perangkat lunak CMMS merek tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penentu keberhasilan Bab 18.</p>

  </details>

  <details>
  <summary><h3>C. Mengatur Ambang Peringatan Awal (Baseline, Alert, Alarm)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tingkat peringatan sederhana agar tim bereaksi konsisten terhadap kenaikan tren tanpa menunggu angka kritis [S1], [S5].</p>

  <h4>Poin bahasan</h4>
  <p><em>Baseline</em> (normal), <em>Alert</em> (kuning: perketat pantau/rencanakan), dan <em>Alarm</em> (merah: tindakan segera).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan praktis berbasis riwayat sendiri: <em>Alert</em> awal dapat dipicu saat parameter naik signifikan (mis. +50% hingga +100% dari <em>baseline</em> stabil) walau belum melewati batas pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) kumpulkan 3–6 pengukuran stabil awal untuk menetapkan <em>baseline</em>, (2) tetapkan batas <em>Alert</em> dan <em>Alarm</em> merujuk standar pabrikan/ISO bila tersedia, (3) hindari terlalu banyak alarm palsu yang membuat tim mengabaikan layar, (4) evaluasi ulang batas setelah mesin direnovasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa sehat memiliki <em>baseline</em> getaran 1,2 mm/s; kenaikan ke 2,6 mm/s (+117%) langsung memicu pemantauan lebih rapat meski belum melampaui batas bahaya keras. Latihan: bila <em>baseline</em> 1,5 mm/s naik ke 3,0 mm/s, berapa persen kenaikannya? Kunci jawaban: 100% (berlipat ganda).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan statistik alarm lanjutan (mis. batas dinamis/PCA) dibahas penuh pada Buku 39.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas cakupan terhadap Buku 39.</p>

  </details>

  <details>
  <summary><h3>D. Standar Penamaan Berkas, Cadangan Data, dan Kepemilikan Data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah hilangnya data historis CM selama bertahun-tahun saat teknisi pindah kerja atau komputer rusak [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Konvensi penamaan seragam, <em>cloud/server backup</em>, dan retensi data jangka panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data tren mesin idealnya disimpan minimal 3–5 tahun agar pola musiman dan riwayat pasca-<em>overhaul</em> tetap dapat ditelusuri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gunakan format nama baku (<em>ID_Aset_Teknologi_YYYY-MM-DD</em>), (2) simpan berkas di server bersama perusahaan (bukan hanya di laptop pribadi analis), (3) jadwalkan pencadangan otomatis mingguan, (4) pastikan data dari jasa luar diserahkan dalam format terbuka (CSV/PDF).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat vendor jasa getaran berganti, perusahaan tidak kehilangan 3 tahun riwayat grafik karena semua laporan dan data mentah telah diarsipkan di server internal. Latihan: mengapa berbahaya bila kontrak jasa luar tidak mewajibkan penyerahan data mentah/historis? Kunci jawaban: perusahaan terkunci pada satu vendor dan kehilangan jejak tren saat berganti penyedia. Perhitungan: retensi data 5 tahun × 12 laporan bulanan = 60 berkas tren per aset (atau 3.000 berkas untuk 50 aset). Latihan: 3 tahun × 4 laporan triwulanan × 20 aset = berapa berkas? Kunci jawaban: 240 berkas.</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjang keberlanjutan Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan kualitas informasi Bab 15/A.</p>

  </details>

  <details>
  <summary><h3>E. Menyajikan Temuan CM untuk Manajemen Non-Teknis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan grafik frekuensi atau ppm logam menjadi dampak jadwal produksi, risiko berhenti mendadak, dan biaya [S1], [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan eksekutif 1 halaman, bahasa dampak bisnis, dan penghematan biaya terhindar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Manajemen puncak membutuhkan jawaban atas tiga hal: (1) aset mana berisiko mati? (2) kapan perbaikan harus dilakukan? (3) berapa biaya perbaikan terencana vs darurat?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hindari jargon teknis berlebih pada halaman pertama laporan, (2) soroti 3–5 temuan paling berdampak finansial atau keselamatan, (3) sajikan estimasi kerugian yang berhasil dihindari, (4) sertakan grafik tren penurunan downtime.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dibanding menulis “lonjakan BPFO pada harmonisa ke-3”, tulis “bantalan pompa umpan utama retak ringan; ganti terjadwal Sabtu ini biaya Rp 15 juta vs risiko mati mendadak Rp 180 juta.” Latihan: ubah laporan teknis “terminal fasa S 95 °C” menjadi kalimat keputusan bagi manajer produksi. Kunci jawaban: “Sambungan kabel panel X sangat panas berisiko kebakaran; perlu pemadaman terencana 1 jam akhir pekan untuk pengencangan.” Perhitungan: penggantian terencana Rp 15 juta dibanding berhenti mendadak Rp 180 juta menghemat selisih Rp 165 juta (91,7%). Latihan: terencana Rp 25 juta vs darurat Rp 125 juta; berapa persen penghematannya? Kunci jawaban: 80%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi senjata komunikasi pada Bab 16 (justifikasi anggaran).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok sistem data sebelum evaluasi bisnis Bab 16.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kelayakan Ekonomi: Jasa Luar vs Membangun Tim Internal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membantu pembaca menghitung titik impas (payback) program CM serta memutuskan kapan menggunakan jasa pihak ketiga, tim internal, atau model campuran (hybrid).</p>

  <details>
  <summary><h3>A. Membandingkan Tiga Model Pelaksanaan CM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelebihan dan kekurangan model 100% internal, 100% jasa luar (<em>outsourcing</em>), dan model campuran (<em>hybrid</em>) [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Biaya tetap vs variabel, ketersediaan alat, kecepatan respons, dan penguasaan keahlian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model <em>hybrid</em> sering paling efisien bagi pabrik menengah: inspeksi rutin ringan (RMS, termografi dasar, sampling oli) dilakukan internal, sedangkan diagnosis mendalam/MCSA memakai jasa tersertifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung jumlah aset Kelas A dan B serta volume uji per tahun, (2) evaluasi ketersediaan personel internal yang bisa dilatih, (3) bandingkan biaya total tahunan ketiga opsi, (4) pertimbangkan risiko kehilangan waktu respons bila hanya mengandalkan vendor jauh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik dengan 25 aset kritis melatih 1 teknisi mengambil data getaran/oli rutin dan mengontrak analis spektrum luar untuk kunjungan triwulanan. Latihan: sebutkan 1 keuntungan utama model jasa luar dibanding membangun tim internal sejak hari pertama. Kunci jawaban: tidak perlu investasi awal alat mahal dan langsung mendapat tenaga analis berpengalaman. Perhitungan: untuk 25 aset kritis, estimasi biaya tahunan <em>outsourcing</em> penuh Rp 180 juta, internal penuh Rp 240 juta, dan <em>hybrid</em> Rp 150 juta — model <em>hybrid</em> menghemat Rp 30 juta dibanding <em>outsourcing</em>. Latihan: bila internal Rp 200 juta dan <em>hybrid</em> Rp 140 juta, berapa persen penghematannya? Kunci jawaban: 30%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup negosiasi hukum kontrak jasa.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pertimbangan MCSA Bab 8/E dan oli Bab 5/E.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Biaya Total Kepemilikan (TCO) Program Internal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung seluruh biaya tersembunyi program CM internal agar tidak hanya melihat harga beli alat semata [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Harga alat, kalibrasi tahunan, lisensi perangkat lunak, pelatihan/sertifikasi, dan jam kerja analis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>TCO Tahunan</em> = (Biaya alat / umur ekonomis) + biaya kalibrasi + lisensi + pelatihan + biaya tenaga kerja yang dialokasikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bagi harga beli alat dengan umur pakai 5 tahun (penyusutan sederhana), (2) tambahkan biaya kalibrasi dan pemeliharaan tahunan, (3) masukkan porsi gaji dan pelatihan analis, (4) bandingkan dengan penawaran kontrak jasa luar setahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alat seharga Rp 250 juta (umur 5 tahun &rarr; Rp 50 juta/tahun) + kalibrasi/lisensi Rp 20 juta + tenaga Rp 80 juta = Rp 150 juta/tahun. Latihan: bila harga alat Rp 150 juta (umur 5 tahun) dengan biaya rutin Rp 40 juta/tahun, berapa TCO tahunannya? Kunci jawaban: Rp 70 juta/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan bunga pinjaman atau perpajakan untuk penyaringan awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input utama perhitungan ROI Bab 16/C.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung ROI dan Payback dari Penghematan Kegagalan Terhindar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kelayakan investasi program CM memakai angka penghematan konservatif dari kerusakan besar yang berhasil dicegah [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Biaya kerusakan terhindar, penurunan downtime, penghematan energi, dan periode pengembalian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>ROI</em> (%) = ((Manfaat tahunan bersih − Biaya CM tahunan) / Biaya CM tahunan) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung rata-rata kerugian produksi dan biaya perbaikan darurat dari kejadian historis, (2) asumsikan porsi konservatif yang bisa dicegah dini (mis. 40%–60% pada tahun pertama), (3) tambahkan penghematan energi (mis. tutup bocor udara tekan), (4) validasi angka bersama bagian keuangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: program CM menelan Rp 150 juta/tahun dan mencegah 2 gangguan pompa/kompresor senilai total Rp 360 juta/tahun; <em>ROI</em> = ((360−150)/150) × 100% = 140%. Latihan: biaya CM Rp 100 juta/tahun dan manfaat bersih Rp 250 juta/tahun; hitung <em>ROI</em>. Kunci jawaban: 150%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari mengklaim 100% penghematan secara instan di tahun pertama karena adopsi butuh waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung persetujuan anggaran peta jalan Bab 17.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Jebakan Kontrak Jasa CM yang Tidak Berkualitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan perjanjian dengan penyedia jasa luar mencakup cakupan aset jelas, standar kualifikasi analis, waktu lapor, dan kepemilikan data [S4].</p>

  <h4>Poin bahasan</h4>
  <p>Kualifikasi personel (ISO 18436), SLA waktu lapor, dan penyerahan data mentah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas analisis lebih penting daripada harga murah per titik ukur; satu diagnosis keliru dapat menghabiskan puluhan juta rupiah biaya bongkar sia-sia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) minta salinan sertifikat analis yang akan datang ke lokasi, (2) tetapkan batas waktu penyerahan laporan (mis. &le; 3–5 hari kerja) dan eskalasi langsung temuan Merah, (3) wajibkan penyerahan riwayat data mentah, (4) evaluasi akurasi diagnosis setiap 6 bulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 10 rekomendasi perbaikan vendor dalam setahun, 9 terbukti akurat saat mesin dibongkar (akurasi 90%). Latihan: sebutkan 2 klausul wajib saat memilih vendor jasa CM. Kunci jawaban: standar kualifikasi/sertifikasi analis dan batas waktu pelaporan (SLA) plus kepemilikan data.</p>

  <h4>Batas Cakupan</h4>
  <p>Terkait erat dengan kepemilikan data Bab 15/D.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat keandalan program jangka panjang.</p>

  </details>

  <details>
  <summary><h3>E. Prioritasi Pembelian Alat Berdasarkan Dampak Tercepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan tahapan pembelian alat ketika anggaran perusahaan terbatas (bertahap, tidak langsung membeli semua teknologi) [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Tahap 1 (<em>quick wins</em>), Tahap 2 (aset inti), dan Tahap 3 (teknologi spesialis).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Umumnya urutan paling cepat balik modal untuk pabrik campuran: (1) kamera termografi + uji oli luar, (2) ultrasonik (hemat energi bocor udara), (3) alat getaran lengkap, (4) MCSA spesialis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cocokan urutan dengan daftar mode gagal dominan Bab 3/C, (2) beli satu alat dulu dan buktikan penghematannya dalam 6 bulan, (3) gunakan penghematan nyata untuk membiayai alat tahap berikutnya, (4) latih pengguna sebelum alat tiba.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik berbiaya listrik kompresor tinggi membeli pemindai ultrasonik lebih dulu dan menghemat Rp 120 juta/tahun dari penutupan kebocoran udara untuk mendanai kontrak getaran. Latihan: mengapa berbahaya membeli 4 alat teknologi sekaligus pada kuartal pertama? Kunci jawaban: tim belum sempat terlatih dan berisiko alat tidak terpakai/data tidak ditindaklanjuti. Perhitungan: investasi pemindai ultrasonik Rp 60 juta yang menghemat kebocoran udara Rp 120 juta/tahun mencapai <em>payback</em> = (60/120) × 12 = 6,0 bulan. Latihan: investasi Rp 45 juta, hemat Rp 90 juta/tahun; berapa bulan <em>payback</em>? Kunci jawaban: 6,0 bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi dasar penyusunan fase implementasi Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan finansial dengan pelaksanaan nyata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Fase Implementasi Program Condition Monitoring</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun tahapan praktis membangun program CM selama 12 bulan, mulai dari proyek percontohan kecil hingga integrasi penuh ke dalam budaya pemeliharaan pabrik.</p>

  <details>
  <summary><h3>A. Fase 1 (Bulan 1–3): Perencanaan, Audit Kekritisan, dan Pilot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun fondasi yang benar sebelum turun ke lapangan: menentukan aset Kelas A, memilih teknologi tepat, dan menyiapkan tim inti [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Daftar induk aset, <em>baseline</em> awal, SOP eskalasi, dan 10–20 aset percontohan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target akhir Bulan 3: <em>CM Master List</em> disetujui, peran internal/vendor ditetapkan, dan tanda titik ukur terpasang pada aset percontohan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) selesaikan matriks kekritisan Bab 3, (2) pilih 10–20 aset paling berdampak sebagai proyek percontohan, (3) sepakati alur kerja dari laporan CM ke WO CMMS, (4) berikan pengenalan singkat kepada operator dan pengawas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memulai dengan 15 unit teratas (pompa utama, <em>gearbox</em> inti, kompresor) memungkinkan penyempurnaan proses dalam 90 hari tanpa kewalahan. Latihan: sebutkan 2 hasil utama yang harus selesai di akhir Fase 1. Kunci jawaban: <em>CM Master List</em> aset kritis dan penetapan alur pelaporan/eskalasi ke CMMS. Perhitungan: memilih 15 aset pilot dari total 50 aset Kelas A menghasilkan cakupan awal 15/50 × 100% = 30%. Latihan: jika 12 dari 40 aset Kelas A masuk tahap pilot, berapa persen cakupannya? Kunci jawaban: 30%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak disarankan langsung memantau 100% aset pabrik pada bulan pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjalankan langsung Bab 1–3 dan Bab 14.</p>

  </details>

  <details>
  <summary><h3>B. Fase 2 (Bulan 4–6): Eksekusi Pengukuran dan Tangkapan Awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan rute pertama untuk mengumpulkan <em>baseline</em>, memperbaiki kualitas data, serta mencetak kemenangan cepat (<em>quick wins</em>) [S1], [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Pengukuran <em>baseline</em>, koreksi titik ukur, dan publikasi keberhasilan awal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target akhir Bulan 6: kepatuhan rute pilot &ge; 90% dan minimal 1–2 perbaikan terencana berhasil dicegah dari temuan awal CM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) jalankan rute secara disiplin sesuai interval, (2) perbaiki hambatan akses atau titik sampling yang kotor, (3) rayakan dan laporkan setiap gangguan yang berhasil dicegah ke manajemen, (4) latih teknisi membaca laporan sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penemuan 1 sambungan panel panas dan 1 bantalan kipas aus pada bulan ke-5 langsung membangun kepercayaan manajemen terhadap program CM. Latihan: mengapa publikasi kemenangan awal (<em>quick win</em>) penting pada bulan ke-4 hingga ke-6? Kunci jawaban: menjaga dukungan manajemen dan semangat tim lapangan untuk fase perluasan. Perhitungan: bila 18 dari 20 titik ukur pilot selesai pada jadwal pertama, kepatuhan rute pilot = 18/20 × 100% = 90%. Latihan: jika 19 dari 20 selesai, berapa persen? Kunci jawaban: 95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan seluruh temuan pilot terkonfirmasi baik saat pembongkaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 14 dan Bab 15.</p>

  </details>

  <details>
  <summary><h3>C. Fase 3 (Bulan 7–9): Perluasan Cakupan dan Sinergi Lintas Teknologi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas program ke seluruh aset Kelas A dan B terpilih sambil memadukan minimal dua teknologi saling melengkapi pada mesin terpenting [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Ekspansi cakupan, integrasi multi-teknologi, dan penyempurnaan batas <em>Alert/Alarm</em>.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target akhir Bulan 9: cakupan &ge; 80% aset Kelas A dan laporan gabungan lintas teknologi mulai dibahas pada rapat mingguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tambahkan aset gelombang kedua ke daftar rute, (2) sesuaikan batas <em>Alert</em> memakai data <em>baseline</em> yang terkumpul selama 6 bulan, (3) hilangkan duplikasi atau pengecekan yang tidak perlu, (4) tingkatkan keterampilan analis lewat kasus nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah 15 aset pilot stabil, cakupan diperluas menjadi 45 aset meliputi seluruh pompa kritis, <em>gearbox</em>, dan panel distribusi utama. Latihan: bila 36 dari 45 aset Kelas A telah terpantau aktif, berapa persen cakupannya? Kunci jawaban: 80%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pantau beban jam kerja analis agar tidak melebihi kapasitas saat menambah aset.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 13 dan Bab 16.</p>

  </details>

  <details>
  <summary><h3>D. Fase 4 (Bulan 10–12): Pelembagaan dan Perbaikan Berkelanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengunci program CM menjadi kebiasaan kerja tetap yang tidak bergantung pada semangat satu individu saja [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Audit tahunan, kalibrasi interval P-F, tinjauan biaya-manfaat, dan target tahun kedua.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target akhir Bulan 12: kepatuhan rute &ge; 95%, konversi temuan ke WO = 100%, dan laporan ROI tahunan divalidasi bagian keuangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) evaluasi kembali seluruh interval pengukuran memakai data aktual setahun, (2) masukkan persyaratan kesiapan CM (titik ukur/<em>port sampling</em>) ke spesifikasi pembelian mesin baru, (3) perbarui rencana pelatihan staf pengganti, (4) susun anggaran tahun berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: program yang terdokumentasi dan diintegrasikan ke rapat rutin pabrik tetap berjalan stabil walau koordinator awalnya pindah tugas. Latihan: apa tujuan memasukkan titik ukur CM ke spesifikasi pembelian mesin baru? Kunci jawaban: memastikan aset baru langsung siap dipantau sejak hari pertama tanpa modifikasi ulang. Perhitungan: jika 100% dari 12 mesin baru mencantumkan port sampling dan tanda titik ukur sejak FAT, rasio kesiapan CM = 12/12 × 100% = 100%. Latihan: jika 9 dari 12 mesin baru siap pakai CM, berapa persen rasionya? Kunci jawaban: 75%.</p>

  <h4>Batas Cakupan</h4>
  <p>Terhubung dengan siklus umpan balik desain Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan evaluasi kematangan akhir Bab 18.</p>

  </details>

  <details>
  <summary><h3>E. Mengelola Resistensi Teknisi dan Operator Saat Transisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani keraguan umum seperti anggapan bahwa CM menambah beban kerja atau meragukan keahlian teknisi senior [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Komunikasi tujuan positif, pelibatan operator sejak awal, dan pengurangan kerja darurat lembur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CM bertujuan membantu teknisi bekerja lebih tenang, terencana, dan aman—bukan menggantikan peran mereka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) libatkan teknisi berpengalaman saat memilih titik ukur dan memeriksa temuan, (2) tunjukkan bagaimana CM menurunkan gangguan lembur tengah malam, (3) berikan umpan balik terbuka setiap kali prediksi CM terbukti benar di lapangan, (4) jaga agar rapat tetap fokus solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah seorang mekanik senior menyaksikan sendiri bantalan aus ringan sesuai grafik sebelum macet, ia menjadi pendukung paling aktif program CM. Latihan: sebutkan 1 pesan kunci untuk mengurangi resistensi teknisi terhadap program CM. Kunci jawaban: CM mengurangi pekerjaan darurat mendadak dan membuat jadwal perbaikan lebih terencana dan aman. Perhitungan: bila program CM menurunkan jam lembur darurat teknisi dari 80 jam/bulan menjadi 32 jam/bulan, penurunan = (80−32)/80 × 100% = 60%. Latihan: dari 60 jam/bulan menjadi 24 jam/bulan, berapa persen penurunannya? Kunci jawaban: 60%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup blok implementasi sebelum evaluasi kematangan Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan budaya keandalan jangka panjang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Indikator Kinerja dan Evaluasi Kematangan Program CM</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan KPI utama untuk mengukur kesehatan program condition monitoring serta matriks evaluasi diri tingkat kematangan dari tahap awal hingga unggul.</p>

  <details>
  <summary><h3>A. KPI Proses: Kepatuhan Rute dan Waktu Tunggu Laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur apakah aktivitas CM dijalankan tepat waktu sehingga cukup memberi jarak persiapan sebelum kerusakan terjadi [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Kepatuhan rute (&ge; 95%), waktu tunggu laporan (&le; 3–5 hari), dan tingkat data valid.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Kepatuhan Laporan Tepat Waktu</em> = jumlah laporan terbit dalam SLA / total rute dilaksanakan × 100% (target &ge; 95%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) lacak persentase aset selesai diukur per bulan, (2) pantau hari jeda dari pengukuran sampai laporan tersedia bagi perencana, (3) perbaiki hambatan administratif atau alat rusak yang memperlambat laporan, (4) sajikan pada tinjauan bulanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 20 kunjungan/rute dalam setahun, 19 laporan terbit dalam 3 hari kerja sehingga kepatuhan = 19/20 × 100% = 95%. Latihan: bila 17 dari 20 laporan tepat waktu, berapa persen kepatuhannya? Kunci jawaban: 85%.</p>

  <h4>Batas Cakupan</h4>
  <p>KPI proses yang tinggi belum otomatis menjamin nol kerusakan bila temuan tidak ditindaklanjuti.</p>

  <h4>Keterkaitan</h4>
  <p>Diimbangi KPI hasil pada Bab 18/B.</p>

  </details>

  <details>
  <summary><h3>B. KPI Hasil: Rasio Deteksi Dini dan Akurasi Diagnosis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur seberapa efektif CM benar-benar menangkap kerusakan sebelum terjadi downtime mendadak dan seberapa akurat rekomendasinya [S1].</p>

  <h4>Poin bahasan</h4>
  <p><em>CM Detection Rate</em>, akurasi prediksi saat pembongkaran, dan penurunan gangguan mendadak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Akurasi Diagnosis</em> (%) = jumlah rekomendasi CM yang terbukti benar saat bongkar / total WO berbasis CM yang selesai × 100% (target &ge; 85%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bandingkan jumlah kerusakan yang tertangkap CM vs yang gagal mendadak (<em>miss</em>), (2) periksa kembali tiap laporan yang meleset untuk belajar penyebabnya, (3) catat penurunan downtime tak terencana per kuartal, (4) bagikan hasil ke seluruh tim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 20 WO yang berasal dari laporan CM, 18 terbukti mengalami cacat sesuai prediksi analis sehingga akurasi = 18/20 × 100% = 90%. Latihan: jika 16 dari 20 WO akurat, hitung akurasinya. Kunci jawaban: 80%.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi akar setiap kejadian <em>miss</em> agar teknologi atau interval dapat diperbaiki.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ukuran langsung nilai tambah Bab 1.</p>

  </details>

  <details>
  <summary><h3>C. Mengaudit Aset yang Lolos Tanpa Terdeteksi (Failure Review)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkaji setiap kegagalan mendadak pada aset yang sebenarnya masuk daftar CM untuk memperbaiki celah teknologi atau interval [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Tinjauan kegagalan lolos, salah teknologi, salah interval, atau temuan terabaikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat penyebab klasik kegagalan lolos: (1) mode gagal tidak tercakup teknologi terpilih, (2) interval rute terlalu panjang dibanding P-F, (3) data tidak akurat/salah titik, (4) temuan sudah dilaporkan tetapi WO ditunda terlalu lama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) adakan tinjauan singkat 30 menit pasca-kegagalan mendadak pada aset Kelas A, (2) petakan ke salah satu dari 4 penyebab klasik, (3) sesuaikan strategi CM (tambah teknologi, perpendek interval, atau perbaiki disiplin eksekusi WO), (4) arsipkan pelajaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>gearbox</em> gagal mendadak padahal getaran bulanan normal; tinjauan mengungkap belum ada uji oli sehingga diputuskan menambah uji oli triwulanan. Latihan: sebutkan 2 kemungkinan penyebab bila aset yang sudah masuk rute CM tetap mengalami kerusakan mendadak. Kunci jawaban: interval rute terlalu jarang dibanding P-F dan mode gagal tidak terbaca oleh teknologi yang dipakai (atau WO temuan ditunda). Perhitungan: bila dari 5 kegagalan lolos dalam setahun, 3 disebabkan interval terlalu panjang dan 2 karena teknologi tidak sesuai, porsi masalah interval = 3/5 × 100% = 60%. Latihan: jika 2 dari 8 kegagalan lolos akibat WO ditunda, berapa persen porsinya? Kunci jawaban: 25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbaikan sistem, bukan mencari kambing hitam.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dan Bab 13.</p>

  </details>

  <details>
  <summary><h3>D. Matriks Kematangan Program CM 5 Tingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai posisi fasilitas saat ini secara jujur dari tingkat Reaktif (1) hingga Terintegrasi Unggul (5) untuk merencanakan langkah tahun berikutnya [S1], [S5].</p>

  <h4>Poin bahasan</h4>
  <p>Skala 1–5 pada lima pilar: Cakupan &amp; Kekritisan, Teknologi &amp; Interval, Kualitas Data/CMMS, Kompetensi, dan Tindak Lanjut/ROI.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kematangan = rata-rata nilai kelima pilar (1,0–5,0); target sehat tahun pertama umumnya naik dari tingkat 1–2 menuju 3 (Terkelola).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) nilai kelima pilar bersama tim lintas fungsi tiap 6–12 bulan, (2) identifikasi 2 pilar terlemah, (3) fokuskan rencana kerja kuartal berikutnya untuk menutup celah tersebut, (4) pantau kemajuan dari tahun ke tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: skor 5 pilar berturut-turut 3,5; 3,0; 3,0; 2,5; dan 3,0 menghasilkan rata-rata = 15,0 / 5 = 3,0 (Terkelola). Latihan: jika skor lima pilar adalah 2, 3, 3, 4, dan 3, berapa rata-ratanya? Kunci jawaban: 3,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Penilaian kematangan harus didukung bukti dokumen dan kondisi lapangan nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan siklus evaluasi Bab 1–17.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Penutup: Kesiapan Memilih Teknologi yang Tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum sepuluh prinsip penutup agar pembaca selalu mengawali pemilihan teknologi dari kebutuhan keandalan aset, bukan tren alat terbaru [S1].</p>

  <h4>Poin bahasan</h4>
  <p>Kekritisan lebih dulu, P-F realistis, sinergi minimum, kualitas data, dan penutupan loop WO.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Formula keberhasilan CM: <em>Teknologi tepat + Interval tepat + Data valid + Tindak lanjut tepat waktu = Keandalan meningkat</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) periksa apakah aset sudah masuk kelas kekritisan yang layak, (2) cocokkan mode gagal dengan teknologi primer &amp; sekunder, (3) pastikan interval lebih pendek dari P-F/2, (4) verifikasi kepemilikan data dan jalur eskalasi cepat, (5) tinjau ulang nilai ekonomi tiap tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum membeli teknologi baru bernilai ratusan juta, uji terlebih dahulu 5 pertanyaan utama (aset mana, mode gagal apa, berapa P-F-nya, siapa penindak lanjutnya, dan berapa estimasi ROI). Latihan: tuliskan 4 unsur formula keberhasilan CM. Kunci jawaban: teknologi tepat, interval tepat, data valid, dan tindak lanjut tepat waktu. Perhitungan: bila 4 dari 5 pertanyaan kesiapan (kekritisan, teknologi, P-F, tindak lanjut, ROI) telah terjawab lengkap sebelum beli alat, kesiapan = 4/5 × 100% = 80%. Latihan: bila 5 dari 5 terjawab lengkap, berapa persen kesiapannya? Kunci jawaban: 100%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi penutup komprehensif Buku 32 sebagai peta strategis sebelum mendalami teknik spesifik pada Buku 33–41.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca yang membutuhkan pendalaman getaran dan ISO 20816 ke Buku 33.</p>

  </details>

</details>
