<h1>Pikiran yang Terjaga: Ergonomi Kognitif dan Fatigue</h1>

<h2>Daftar Bab Buku 68</h2>

<p><strong>Batas Cakupan:</strong> Ergonomi kognitif: mental workload; human error modes dan latent conditions (model Reason pengantar); alarm fatigue dan vigilance; rotasi shift dan manajemen fatigue (FRMS pengantar); interface HMI (desain milik rumpun PLC, SCADA, dan Otomasi Pabrik — di sini hanya ergonomi interface); pengambilan keputusan di bawah tekanan. TIDAK membahas desain HMI teknis detail (milik rumpun PLC, SCADA, dan Otomasi Pabrik di Kontrol Mekatronika dan Robotika), tidak membahas psikologi kerja dan konseling penuh (milik bidang 12 PSIKOLOGI), dan tidak membahas pemrograman alarm di sistem kontrol (milik rumpun PLC, SCADA, dan Otomasi Pabrik)</p>

<details>
<summary><h2>Bab 1: Peta Konsep Ergonomi Kognitif dan Sistem Sosioteknis Industri</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan peran manusia sebagai pengolah informasi di lantai pabrik dan ruang kendali, serta menempatkan buku ini di cabang K3 dan Ergonomi Industri.</p>

  <details>
  <summary><h3>A. Ruang lingkup ergonomi kognitif dibanding ergonomi fisik</h3></summary>

<p><strong>Catatan:</strong> Subbab 1A berfokus pada ruang lingkup ergonomi kognitif dibanding ergonomi fisik sebagai bagian operasional dari kerangka Bab 1, menghubungkan konsep prasyarat fisika dan statistika dasar menuju penerapan pada Bab 1B (Model pengolahan informasi manusia dalam ruang kendali).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fokus ergonomi kognitif dan ergonomi fisik serta mengidentifikasi titik temu keduanya dalam analisis pekerjaan industri.</p>

  <h4>Poin bahasan</h4>
  <p>Evolusi otomatisasi menggeser peran operator dari pengerahan gaya otot menjadi pemantauan, diagnosis, dan pengambilan keputusan. Ergonomi kognitif menelaah persepsi, perhatian, memori kerja, beban mental, dan respons terhadap kelelahan. Keterkaitan dengan ergonomi fisik tetap erat melalui postur pantau, keterbacaan layar, dan tata letak konsol kendali.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Ergonomi kognitif</em> adalah disiplin yang menyesuaikan tuntutan pemrosesan informasi pada tugas, alat, dan lingkungan dengan kapasitas mental manusia. <em>Mental stress</em> adalah tuntutan eksternal tugas, sedangkan <em>mental strain</em> adalah respons internal langsung pada individu menurut kerangka ISO 10075-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi domain masalah dilakukan dengan tiga langkah: (1) petakan tuntutan sensorik, keputusan, dan motorik; (2) pisahkan pemicu fisik (gaya, postur, getaran) dari pemicu kognitif (ambiguitas alarm, tekanan waktu); (3) pilih metode evaluasi yang sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator mesin CNC mengeluhkan kesalahan pemasukan nilai offset pada giliran malam. Meski tombol nyaman dijangkau secara fisik, akar masalah mencakup kontras layar rendah dan tekanan waktu pergantian perkakas. Latihan: klasifikasikan lima insiden ruang kendali ke domain fisik, kognitif, atau gabungan.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 1A membatasi bahasan secara khusus pada <em>Ruang lingkup ergonomi kognitif dibanding ergonomi fisik</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada prasyarat fisika dan statistika dasar, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 1B (Model pengolahan informasi manusia dalam ruang kendali); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh bab berikutnya; merujuk pada ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran) dan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ergonomi hanya seputar tinggi meja dan kursi kerja sehingga faktor beban mental, perhatian, dan kelelahan diabaikan.</p>

  </details>

  <details>
  <summary><h3>B. Model pengolahan informasi manusia dalam ruang kendali</h3></summary>

<p><strong>Catatan:</strong> Subbab 1B berfokus pada model pengolahan informasi manusia dalam ruang kendali sebagai bagian operasional dari kerangka Bab 1, menghubungkan konsep Bab 1A (Ruang lingkup ergonomi kognitif dibanding ergonomi fisik) menuju penerapan pada Bab 1C (Perspektif sistem sosioteknis dan interaksi manusia-mesin).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri alur informasi dari stimulus hingga tindakan korektif menggunakan model pengolahan informasi manusia.</p>

  <h4>Poin bahasan</h4>
  <p>Manusia menerima stimulus melalui indra penglihatan dan pendengaran, menginterpretasikannya menggunakan memori jangka panjang, memproses pilihan pada memori kerja terbatas, memilih keputusan, lalu mengeksekusi tindakan dengan umpan balik berulang. Keterlambatan atau distorsi pada salah satu tahap memicu galat operasional.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi waktu reaksi total $T_r$ didekati sebagai penjumlahan waktu persepsi $t_p$, pemrosesan/keputusan $t_k$, dan eksekusi motorik $t_m$: $T_r = t_p + t_k + t_m$. <em>Memori kerja</em> memiliki kapasitas terbatas dan sangat rentan terhadap interupsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan kognitif: (1) catat setiap indikator pemicu (visual/auditori); (2) uraikan arti yang harus ditafsirkan operator; (3) identifikasi alternatif tindakan; (4) ukur jeda umpan balik sistem setelah tombol ditekan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat suhu reaktor melonjak, operator membutuhkan 0,4 s untuk melihat alarm, 1,8 s untuk membaca grafik tren dan memutuskan membuka katup pendingin, serta 0,8 s untuk mengklik kontrol; total waktu respons awal $T_r = 3{,}0\,\mathrm{s}$. Latihan: petakan alur informasi pada prosedur penghentian darurat pompa sentrifugal.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 1B membatasi bahasan secara khusus pada <em>Model pengolahan informasi manusia dalam ruang kendali</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 1A (Ruang lingkup ergonomi kognitif dibanding ergonomi fisik), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 1C (Perspektif sistem sosioteknis dan interaksi manusia-mesin); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi Bab 2 (perhatian &amp; memori), Bab 6 (deteksi sinyal), dan Bab 12 (keputusan); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan operator dapat membaca, memutus, dan bertindak seketika tanpa memperhatikan jeda kognitif maupun keterbatasan memori kerja.</p>

  </details>

  <details>
  <summary><h3>C. Perspektif sistem sosioteknis dan interaksi manusia-mesin</h3></summary>

<p><strong>Catatan:</strong> Subbab 1C berfokus pada perspektif sistem sosioteknis dan interaksi manusia-mesin sebagai bagian operasional dari kerangka Bab 1, menghubungkan konsep Bab 1B (Model pengolahan informasi manusia dalam ruang kendali) menuju penerapan pada Bab 1D (Peran buku dalam ekosistem K3 dan rekayasa keandalan).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kegagalan operasional sebagai hasil interaksi elemen manusia, teknologi, prosedur, dan organisasi.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam sistem sosioteknis, performa operator dipengaruhi oleh mutu alat ukur, kejelasan prosedur tertulis, budaya keselamatan, serta pola jadwal kerja. Mengganti operator tanpa memperbaiki rancangan sistem tidak akan menurunkan laju kejadian nyaris celaka (<em>near miss</em>).</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Sistem sosioteknis</em> menggabungkan subsistem teknis (mesin, otomasi, sensor) dan subsistem sosial (operator, tim, kepemimpinan, aturan shift). <em>Umpan balik</em> (<em>feedback</em>) adalah sinyal keadaan sistem yang kembali ke operator setelah aksi dilakukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit interaksi sederhana menggunakan empat lapis: (1) manusia (kompetensi, kelelahan); (2) tugas dan prosedur (langkah ambigu, interupsi); (3) antarmuka dan peralatan (tampilan, alarm); (4) lingkungan organisasi (beban staf, tekanan produksi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kesalahan pencatatan batch kimia terulang pada tiga operator berbeda di akhir shift. Evaluasi sistem menemukan formulir manual ganda dan pencahayaan ruang kendali redup. Latihan: susun diagram empat lapis untuk satu kasus keterlambatan respons alarm di instalasi utilitas.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 1C membatasi bahasan secara khusus pada <em>Perspektif sistem sosioteknis dan interaksi manusia-mesin</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 1B (Model pengolahan informasi manusia dalam ruang kendali), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 1D (Peran buku dalam ekosistem K3 dan rekayasa keandalan); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan model Reason di Bab 4–5 dan ergonomi antarmuka di Bab 11; rujukan Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan akar masalah tunggal berupa kelalaian individu sebelum memeriksa rancangan tugas, alat, dan konteks organisasi.</p>

  </details>

  <details>
  <summary><h3>D. Peran buku dalam ekosistem K3 dan rekayasa keandalan</h3></summary>

<p><strong>Catatan:</strong> Subbab 1D berfokus pada peran buku dalam ekosistem k3 dan rekayasa keandalan sebagai bagian operasional dari kerangka Bab 1, menghubungkan konsep Bab 1C (Perspektif sistem sosioteknis dan interaksi manusia-mesin) menuju penerapan pada Bab 1E (Konsep dasar kinerja optimal dan kurva beban-performa).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan posisi bahasan ergonomi kognitif dan kelelahan terhadap disiplin keselamatan proses, FMEA, dan otomasi pabrik.</p>

  <h4>Poin bahasan</h4>
  <p>Kegagalan manusia sering menjadi mata rantai terakhir sebelum kecelakaan industri. Buku ini menjembatani prinsip rekayasa keandalan dengan batasan kognitif manusia agar perancang sistem kendali, manajer operasi, dan praktisi K3 memiliki bahasa kuantitatif yang seragam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Human Factors</em> menekankan kesesuaian rancangan sistem dengan kemampuan dan keterbatasan manusia. <em>Kesadaran situasional</em> (<em>situation awareness</em>) adalah pemahaman akurat terhadap keadaan proses saat ini dan proyeksi ke depan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasikan temuan ergonomi kognitif ke kajian K3 melalui alur: (1) identifikasi tugas kritis keselamatan; (2) nilai potensi beban mental, kelelahan, dan alarm berlebih; (3) rancang penghalang berlapis sebelum mengandalkan kewaspadaan manusia semata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada analisis risiko penggantian filter bertekanan, tinjauan ergonomi kognitif menemukan prosedur mengandalkan hafalan urutan penutupan lima katup. Penambahan penandaan urutan fisik menurunkan risiko salah langkah. Latihan: hubungkan dua tugas pemeliharaan kritis di pabrik dengan risiko kognitif dominan.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 1D membatasi bahasan secara khusus pada <em>Peran buku dalam ekosistem K3 dan rekayasa keandalan</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 1C (Perspektif sistem sosioteknis dan interaksi manusia-mesin), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 1E (Konsep dasar kinerja optimal dan kurva beban-performa); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung cabang Analisis Kegagalan Mesin dan FMEA pada rumpun yang sama; merujuk pada Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8 dan ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pelatihan ulang operator sudah cukup untuk menggantikan perbaikan rancangan penghalang teknis dan prosedur.</p>

  </details>

  <details>
  <summary><h3>E. Konsep dasar kinerja optimal dan kurva beban-performa</h3></summary>

<p><strong>Catatan:</strong> Subbab 1E berfokus pada konsep dasar kinerja optimal dan kurva beban-performa sebagai bagian operasional dari kerangka Bab 1, menghubungkan konsep Bab 1D (Peran buku dalam ekosistem K3 dan rekayasa keandalan) menuju penerapan pada Bab 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan dampak beban berlebih (overload) maupun beban kurang (underload) terhadap kewaspadaan dan mutu keputusan.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan antara aktivasi mental dan performa kerja umumnya tidak linear: tuntutan terlalu rendah menimbulkan kebosanan dan penurunan kewaspadaan (<em>monotony</em>), sedangkan tuntutan terlalu tinggi memicu penyempitan perhatian dan kesalahan keputusan. Desain kerja ideal menjaga operator berada pada pita beban optimal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Underload</em> adalah kondisi tuntutan informasi jauh di bawah kapasitas sehingga menurunkan tingkat aktivasi. <em>Overload</em> adalah kondisi laju informasi melampaui kapasitas pemrosesan memori kerja dan waktu tersedia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi keseimbangan beban kerja dilakukan secara kualitatif dan kuantitatif pada tiga kondisi operasi: keadaan normal (stabil), transisi (<em>start-up/shut-down</em>), dan keadaan abnormal atau darurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada operasi kilang normal, operator hanya menghadapi sedikit sinyal selama berjam-jam sehingga rawan kantuk (<em>underload</em>). Saat gangguan pasokan uap terjadi, 40 alarm muncul serentak sehingga memicu <em>overload</em>. Latihan: petakan tiga fase produksi yang masing-masing rawan <em>underload</em> atau <em>overload</em>.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 1E membatasi bahasan secara khusus pada <em>Konsep dasar kinerja optimal dan kurva beban-performa</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 1D (Peran buku dalam ekosistem K3 dan rekayasa keandalan), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 2; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan beban kerja mental pada Bab 2–3 serta penurunan kewaspadaan di Bab 7; rujukan ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran). Sumber: Wickens et al. (2022), ISBN 978-1-032-01173-8, Bab 1–2; ISO 10075-1:2017.</p>

  <h4>Kesalahan umum</h4>
  <p>Berfokus hanya pada pengurangan beban puncak saat darurat sambil mengabaikan risiko penurunan kewaspadaan pada operasi monoton.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Perhatian, Memori Kerja, dan Kesadaran Situasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme kognitif inti yang membatasi kemampuan operator memantau banyak variabel proses secara bersamaan.</p>

  <details>
  <summary><h3>A. Perhatian selektif dan pemindaian visual instrumen</h3></summary>

<p><strong>Catatan:</strong> Subbab 2A berfokus pada perhatian selektif dan pemindaian visual instrumen sebagai bagian operasional dari kerangka Bab 2, menghubungkan konsep Bab 1 menuju penerapan pada Bab 2B (Perhatian terbagi dan teori sumber daya ganda).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang prioritas pemantauan visual berdasarkan keterlihatan, ekspektasi, usaha pemindaian, dan nilai informasi.</p>

  <h4>Poin bahasan</h4>
  <p>Operator tidak dapat membaca seluruh layar sekaligus. Perhatian selektif mengatur bagaimana mata berpindah antar-indikator menggunakan prinsip <em>SEEV</em> (<em>Salience, Effort, Expectancy, Value</em>): indikator menonjol dan mudah dijangkau yang sering berubah serta bernilai tinggi akan paling sering dipantau.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Perhatian selektif</em> adalah penyaringan informasi relevan dari gangguan latar belakang. <em>Change blindness</em> adalah kegagalan menyadari perubahan lambat atau mendadak di layar ketika fokus berada di area lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan perbaikan tata letak pantau: (1) tempatkan parameter kritis di zona pandang utama; (2) seragamkan penandaan perubahan abnormal; (3) minimalkan perpindahan kepala maupun pergantian jendela layar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: indikator level tangki cadangan berada di submenu ketiga sehingga terlambat disadari saat katup bocor. Menampilkannya sebagai grafik ringkas di layar utama memangkas waktu deteksi. Latihan: hitung berapa klik yang dibutuhkan untuk memantau lima parameter kritis pada satu proses produksi.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 2A membatasi bahasan secara khusus pada <em>Perhatian selektif dan pemindaian visual instrumen</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 1, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 2B (Perhatian terbagi dan teori sumber daya ganda); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung ergonomi layar ruang kendali pada Bab 11 dan ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013); sumber Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh parameter penting pada satu tingkat tampilan penuh sesak sehingga setiap elemen saling berebut perhatian.</p>

  </details>

  <details>
  <summary><h3>B. Perhatian terbagi dan teori sumber daya ganda</h3></summary>

<p><strong>Catatan:</strong> Subbab 2B berfokus pada perhatian terbagi dan teori sumber daya ganda sebagai bagian operasional dari kerangka Bab 2, menghubungkan konsep Bab 2A (Perhatian selektif dan pemindaian visual instrumen) menuju penerapan pada Bab 2C (Kapasitas memori kerja dan risiko interupsi tugas).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa dua tugas yang memakai modalitas sama lebih mudah saling mengganggu daripada tugas lintas modalitas.</p>

  <h4>Poin bahasan</h4>
  <p>Menurut teori sumber daya ganda, kinerja tugas ganda menurun tajam bila kedua tugas sama-sama menuntut indra penglihatan, pemrosesan verbal, atau respons manual. Memadukan petunjuk visual dengan nada peringatan singkat mengurangi interferensi pada beban menengah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Dual-task interference</em> adalah penurunan performa ketika dua tugas dilakukan serentak karena berebut kapasitas pemrosesan yang sama. Dimensi utama mencakup tahap (persepsi/kognisi vs respons), kode (spasial vs verbal), dan modalitas (visual vs auditori).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi konflik tugas: (1) daftarkan seluruh pasangan tugas paralel di ruang kendali; (2) tandai pasangan dengan modalitas dan kode serupa; (3) alihkan peringatan mendesak ke saluran auditori terbedakan atau jadwalkan ulang tugas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator yang membaca instruksi teks perbaikan sambil menerima laporan lisan di radio mengalami kesalahan pencatatan angka lebih tinggi karena keduanya memakai kode verbal. Latihan: beri saran perbaikan untuk dua tugas paralel di jalur inspeksi kualitas.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 2B membatasi bahasan secara khusus pada <em>Perhatian terbagi dan teori sumber daya ganda</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 2A (Perhatian selektif dan pemindaian visual instrumen), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 2C (Kapasitas memori kerja dan risiko interupsi tugas); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait beban kerja mental (Bab 3) dan perancangan alarm auditori-visual (Bab 8); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pekerja berpengalaman kebal terhadap penurunan performa saat melakukan dua tugas verbal atau visual secara bersamaan.</p>

  </details>

  <details>
  <summary><h3>C. Kapasitas memori kerja dan risiko interupsi tugas</h3></summary>

<p><strong>Catatan:</strong> Subbab 2C berfokus pada kapasitas memori kerja dan risiko interupsi tugas sebagai bagian operasional dari kerangka Bab 2, menghubungkan konsep Bab 2B (Perhatian terbagi dan teori sumber daya ganda) menuju penerapan pada Bab 2D (Memori jangka panjang, model mental, dan chunking).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi tugas yang rentan terhadap lupa prospektif akibat interupsi dan keterbatasan memori kerja.</p>

  <h4>Poin bahasan</h4>
  <p>Memori kerja menyimpan informasi sementara selama hitungan detik hingga puluhan detik saat operator membandingkan angka atau menjalankan urutan langkah. Interupsi singkat—seperti panggilan telepon atau alarm tak mendesak—sering menghapus konteks langkah terakhir sehingga operator melewati tahapan penting.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Memori kerja</em> adalah penyimpanan sementara berkapasitas terbatas untuk manipulasi informasi aktif. <em>Prospective memory</em> adalah ingatan untuk menjalankan tindakan yang direncanakan di masa mendatang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi lupa akibat interupsi: (1) gunakan daftar periksa fisik atau digital berpenanda posisi; (2) terapkan jeda singkat untuk menuliskan titik berhenti sebelum melayani interupsi; (3) kurangi keharusan mengingat kode atau angka lintas layar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teknisi sedang menguji kebocoran jalur pipa lalu diminta menjawab pesan radio; sekembalinya, ia mengira baut flensa terakhir sudah dikencangkan. Penanda visual pada setiap langkah mencegah pelompatan tahapan. Latihan: rancang mekanisme penanda progres untuk prosedur penggantian katup.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 2C membatasi bahasan secara khusus pada <em>Kapasitas memori kerja dan risiko interupsi tugas</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 2B (Perhatian terbagi dan teori sumber daya ganda), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 2D (Memori jangka panjang, model mental, dan chunking); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan klasifikasi galat <em>lapse</em> James Reason pada Bab 4; rujukan Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0 dan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharuskan operator menghafal nilai batas proses dan langkah peralihan tanpa menyediakan tampilan bantu yang persisten.</p>

  </details>

  <details>
  <summary><h3>D. Memori jangka panjang, model mental, dan chunking</h3></summary>

<p><strong>Catatan:</strong> Subbab 2D berfokus pada memori jangka panjang, model mental, dan chunking sebagai bagian operasional dari kerangka Bab 2, menghubungkan konsep Bab 2C (Kapasitas memori kerja dan risiko interupsi tugas) menuju penerapan pada Bab 2E (Kesadaran situasional tiga tingkat (SA Level 1–3)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peran model mental akurat dan bias pengalaman dalam memandu diagnosis gangguan mesin.</p>

  <h4>Poin bahasan</h4>
  <p>Operator senior mengelompokkan banyak sinyal menjadi pola bermakna (<em>chunking</em>) berdasarkan pengalaman sehingga jauh lebih cepat mengenali gejala gangguan awal. Namun, model mental yang usang setelah modifikasi mesin atau pembaruan perangkat lunak dapat menyebabkan salah tafsir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Model mental</em> adalah representasi internal cara kerja sistem di benak operator. <em>Chunking</em> adalah penyatuan beberapa potongan informasi menjadi satu unit makna terpadu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeliharaan akurasi model mental dilakukan melalui: (1) pelatihan penyegaran setiap ada perubahan alat; (2) simulasi skenario jarang terjadi; (3) konsistensi visual tampilan dengan aliran fisik pipa dan mesin di lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah arah aliran bypass diubah dalam pemeliharaan tahunan, operator lama tetap memutar katup sesuai peta mental lama. Pembaruan diagram P&amp;ID dan simulasi transisi mencegah kekeliruan. Latihan: identifikasi dua situasi perubahan alat yang memerlukan pembaruan model mental.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 2D membatasi bahasan secara khusus pada <em>Memori jangka panjang, model mental, dan chunking</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 2C (Kapasitas memori kerja dan risiko interupsi tugas), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 2E (Kesadaran situasional tiga tingkat (SA Level 1–3)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait kesalahan berbasis pengetahuan (Bab 4) dan keputusan naturalistik (Bab 12); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap senioritas otomatis menjamin pemahaman yang benar ketika tata letak peralatan atau logika operasi telah berubah.</p>

  </details>

  <details>
  <summary><h3>E. Kesadaran situasional tiga tingkat (SA Level 1–3)</h3></summary>

<p><strong>Catatan:</strong> Subbab 2E berfokus pada kesadaran situasional tiga tingkat (sa level 1–3) sebagai bagian operasional dari kerangka Bab 2, menghubungkan konsep Bab 2D (Memori jangka panjang, model mental, dan chunking) menuju penerapan pada Bab 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis apakah kegagalan operator terjadi pada tahap persepsi, pemahaman, atau proyeksi keadaan sistem.</p>

  <h4>Poin bahasan</h4>
  <p>Kesadaran situasional mencakup tiga tingkat berjenjang: Level 1 (persepsi sinyal penting), Level 2 (pemahaman arti gabungan sinyal terhadap sasaran), dan Level 3 (proyeksi keadaan sistem dalam beberapa menit ke depan). Kesalahan paling banyak di industri terjadi pada Level 1 akibat data tidak tampak atau terlewat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi tingkat kesadaran situasional: $SA_1$ (persepsi elemen lingkungan), $SA_2$ (komprehensi makna saat ini), dan $SA_3$ (proyeksi status masa depan). <em>Tunnel vision</em> terjadi ketika fokus berlebihan pada satu indikator memangkas $SA_1$ untuk area lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit kesadaran situasional dilakukan dengan pertanyaan terstruktur pada jeda simulasi: (1) parameter apa yang sedang berubah? ($SA_1$); (2) apa penyebab dan dampaknya bagi operasi saat ini? ($SA_2$); (3) apa yang akan terjadi 10 menit lagi jika tidak diintervensi? ($SA_3$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator melihat tekanan pompa turun ($SA_1$ berhasil), tetapi gagal mengaitkannya dengan getaran bantalan ($SA_2$ gagal), sehingga tidak memperkirakan trip otomatis dalam 5 menit ($SA_3$ gagal). Latihan: buat tiga pertanyaan evaluasi $SA_1$–$SA_3$ untuk sistem pendingin kompresor.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 2E membatasi bahasan secara khusus pada <em>Kesadaran situasional tiga tingkat (SA Level 1–3)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 2D (Memori jangka panjang, model mental, dan chunking), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 3; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka diagnosis bagi pengambilan keputusan di bawah tekanan (Bab 12) dan evaluasi antarmuka (Bab 11); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan data mentah dalam jumlah besar tanpa menyediakan ringkasan tren yang membantu pemahaman ($SA_2$) dan proyeksi ($SA_3$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Konsep dan Pengukuran Beban Kerja Mental (Mental Workload)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas konsep beban kerja mental menurut ISO 10075 serta tiga keluarga metode pengukuran: subjektif, kinerja tugas, dan fisiologis.</p>

  <details>
  <summary><h3>A. Pembedaan mental stress dan mental strain menurut ISO 10075</h3></summary>

<p><strong>Catatan:</strong> Subbab 3A berfokus pada pembedaan mental stress dan mental strain menurut iso 10075 sebagai bagian operasional dari kerangka Bab 3, menghubungkan konsep Bab 2 menuju penerapan pada Bab 3B (Metode penilaian subjektif: NASA-TLX, SWAT, dan Rating Scale Mental Effort).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan istilah beban kerja mental secara presisi dengan memisahkan tuntutan tugas dari dampak internal pekerja.</p>

  <h4>Poin bahasan</h4>
  <p>ISO 10075-1 menghindari definisi tunggal yang kabur dengan membagi domain beban kerja mental menjadi <em>mental stress</em> (seluruh pengaruh eksternal yang bekerja pada manusia) dan <em>mental strain</em> (reaksi langsung dalam individu yang dipengaruhi keterampilan, pengalaman, dan kelelahan). Pemisahan ini membantu rekayasa merancang ulang faktor eksternal terlebih dahulu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Mental stress</em> ($S_m$): tuntutan kognitif tugas, kecepatan waktu, kondisi lingkungan, dan faktor organisasi. <em>Mental strain</em> ($R_m$): aktivasi, kelelahan mental, monotoni, atau penurunan kewaspadaan yang timbul pada operator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis berdasar ISO 10075: (1) inventarisasi sumber $S_m$ (kompleksitas informasi, tekanan waktu, gangguan bising); (2) nilai kondisi individu yang memoderasi (jam kerja, pelatihan); (3) amati dampak jangka pendek dan jangka panjang $R_m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua operator menghadapi laju 25 perintah inspeksi per jam ($S_m$ sama). Operator baru mengalami kelelahan jauh lebih cepat ($R_m$ lebih tinggi) karena belum menguasai pola cacat. Latihan: uraikan lima pemicu $S_m$ dan tiga indikator $R_m$ di stasiun pengemasan.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 3A membatasi bahasan secara khusus pada <em>Pembedaan mental stress dan mental strain menurut ISO 10075</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 2, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 3B (Metode penilaian subjektif: NASA-TLX, SWAT, dan Rating Scale Mental Effort); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk langsung pada ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran) serta terhubung dengan Bab 1E dan Bab 9. Sumber: ISO 10075-1:2017; ISO/FDIS 10075-2; ISO 10075-3; Hart & Staveland (1988) / Hart (2006) NASA-TLX.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan beban tugas objektif dengan tingkat stres psikologis klinis yang berbeda ruang lingkupnya.</p>

  </details>

  <details>
  <summary><h3>B. Metode penilaian subjektif: NASA-TLX, SWAT, dan Rating Scale Mental Effort</h3></summary>

<p><strong>Catatan:</strong> Subbab 3B berfokus pada metode penilaian subjektif: nasa-tlx, swat, dan rating scale mental effort sebagai bagian operasional dari kerangka Bab 3, menghubungkan konsep Bab 3A (Pembedaan mental stress dan mental strain menurut ISO 10075) menuju penerapan pada Bab 3C (Perhitungan skor NASA-TLX berbobot dan Raw TLX).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih instrumen subjektif yang tepat berdasarkan sensitivitas, kemudahan lapangan, dan kemampuan diagnostik.</p>

  <h4>Poin bahasan</h4>
  <p>Pengukuran subjektif menanyakan persepsi operator segera setelah tugas selesai. <em>NASA-TLX</em> menggunakan enam dimensi diagnostik; <em>SWAT</em> mengelompokkan waktu, usaha mental, dan stres psikologis; sedangkan <em>RSME</em> menawarkan satu skala garis cepat 0–150 untuk pengukuran berulang di lapangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Enam subskala NASA-TLX: <em>Mental Demand</em> ($MD$), <em>Physical Demand</em> ($PD$), <em>Temporal Demand</em> ($TD$), <em>Performance</em> ($OP$), <em>Effort</em> ($EF$), dan <em>Frustration</em> ($FR$), masing-masing dinilai pada skala 0–100 (dengan catatan skala performa bersifat terbalik: nilai rendah berarti merasa berhasil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih metode dengan panduan: (1) gunakan NASA-TLX bila ingin mendiagnosis sumber beban paling dominan; (2) gunakan Raw TLX (tanpa pembobotan berpasangan) bila waktu responden sangat terbatas; (3) terapkan segera setelah tugas selesai untuk mencegah bias ingatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pengujian prosedur baru ruang kendali, skor NASA-TLX mengungkap beban tinggi pada <em>Temporal Demand</em> tetapi rendah pada <em>Physical Demand</em>, sehingga perbaikan difokuskan pada penyederhanaan urutan konfirmasi. Latihan: bandingkan kelebihan RSME dan NASA-TLX untuk evaluasi tugas inspeksi singkat.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 3B membatasi bahasan secara khusus pada <em>Metode penilaian subjektif: NASA-TLX, SWAT, dan Rating Scale Mental Effort</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 3A (Pembedaan mental stress dan mental strain menurut ISO 10075), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 3C (Perhitungan skor NASA-TLX berbobot dan Raw TLX); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan primer Hart &amp; Staveland (1988) dan Hart (2006) mengenai metode penilaian beban kerja mental NASA-TLX dan ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran); menjadi input bagi subbab 3C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengumpulkan kuesioner beban mental berjam-jam atau berhari-hari setelah shift selesai sehingga nilai terdistorsi oleh ingatan akhir saja.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan skor NASA-TLX berbobot dan Raw TLX</h3></summary>

<p><strong>Catatan:</strong> Subbab 3C berfokus pada perhitungan skor nasa-tlx berbobot dan raw tlx sebagai bagian operasional dari kerangka Bab 3, menghubungkan konsep Bab 3B (Metode penilaian subjektif: NASA-TLX, SWAT, dan Rating Scale Mental Effort) menuju penerapan pada Bab 3D (Pengukuran kinerja tugas primer dan tugas sekunder).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor beban kerja mental gabungan menggunakan pembobotan 15 pasangan dimensi dan membandingkannya dengan Raw TLX.</p>

  <h4>Poin bahasan</h4>
  <p>Pembobotan NASA-TLX dihasilkan dari perbandingan berpasangan antara enam subskala ($\binom{6}{2} = 15$ pasang). Setiap kali suatu dimensi dipilih sebagai pemicu beban lebih dominan, bobotnya bertambah 1 sehingga total bobot selalu bernilai 15.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor berbobot (<em>Weighted Workload</em>, $WWL$) dan skor tanpa bobot (<em>Raw TLX</em>): $WWL = \frac{1}{15}\sum_{i=1}^{6} r_i w_i$ dengan $\sum_{i=1}^{6} w_i = 15$, dan $\mathrm{Raw\,TLX} = \frac{1}{6}\sum_{i=1}^{6} r_i$. Rentang hasil akhir adalah 0 hingga 100.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) kumpulkan rating $r_i$ (0–100) untuk keenam dimensi; (2) kumpulkan bobot $w_i$ (0–5) dari 15 pasangan; (3) kalikan tiap $r_i w_i$, jumlahkan, lalu bagi 15; (4) laporkan profil per dimensi agar diagnosis tetap terbaca.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: diketahui rating $MD=80$, $PD=20$, $TD=75$, $OP=30$, $EF=70$, $FR=50$ dengan bobot $w_{MD}=4$, $w_{PD}=1$, $w_{TD}=4$, $w_{OP}=2$, $w_{EF}=3$, $w_{FR}=1$ (jumlah bobot $15$). Total $\sum r_i w_i = 320 + 20 + 300 + 60 + 210 + 50 = 960$, sehingga $WWL = 960/15 = 64.0$. Sementara $\mathrm{Raw\,TLX} = (80+20+75+30+70+50)/6 = 325/6 \approx 54.17$. Latihan: hitung ulang $WWL$ jika $FR$ naik menjadi 80.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 3C membatasi bahasan secara khusus pada <em>Perhitungan skor NASA-TLX berbobot dan Raw TLX</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 3B (Metode penilaian subjektif: NASA-TLX, SWAT, dan Rating Scale Mental Effort), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 3D (Pengukuran kinerja tugas primer dan tugas sekunder); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 3B dan Bab 3F; merujuk pada Hart &amp; Staveland (1988) dan Hart (2006) mengenai metode penilaian beban kerja mental NASA-TLX.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi hasil perkalian rating dan bobot dengan 6 (jumlah subskala) alih-alih 15 (jumlah total perbandingan berpasangan).</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran kinerja tugas primer dan tugas sekunder</h3></summary>

<p><strong>Catatan:</strong> Subbab 3D berfokus pada pengukuran kinerja tugas primer dan tugas sekunder sebagai bagian operasional dari kerangka Bab 3, menghubungkan konsep Bab 3C (Perhitungan skor NASA-TLX berbobot dan Raw TLX) menuju penerapan pada Bab 3E (Indikator fisiologis beban mental dan keterbatasannya).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi cadangan kapasitas mental operator melalui degradasi waktu reaksi dan ketepatan pada tugas sekunder.</p>

  <h4>Poin bahasan</h4>
  <p>Ketika tuntutan tugas utama naik, operator dapat mempertahankan performa tugas primer dengan menguras cadangan kapasitas mental. Metode tugas sekunder (misalnya merespons nada acak ringan) mendeteksi penyusutan cadangan ini sebelum kegagalan nyata terjadi pada tugas primer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Tugas primer</em>: aktivitas operasional utama yang harus dijaga mutunya. <em>Tugas sekunder</em>: tugas uji ringan yang ditambahkan untuk mengukur sisa kapasitas perhatian. <em>Intrusivitas</em> adalah risiko tugas sekunder mengganggu keselamatan tugas primer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengujian: (1) pastikan uji dilakukan di simulator bila berisiko keselamatan; (2) ukur garis dasar kinerja tugas sekunder secara tunggal; (3) bandingkan penurunan akurasi atau kenaikan waktu reaksi saat digabung dengan tugas primer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di simulator ruang kendali, laju klik peringatan audio uji melambat dari 0,55 s menjadi 0,92 s saat dua gangguan berlangsung serentak, meski variabel proses masih terkendali. Itu menandakan kapasitas cadangan hampir habis. Latihan: pilih satu tugas sekunder non-invasif untuk simulasi perakitan.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 3D membatasi bahasan secara khusus pada <em>Pengukuran kinerja tugas primer dan tugas sekunder</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 3C (Perhitungan skor NASA-TLX berbobot dan Raw TLX), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 3E (Indikator fisiologis beban mental dan keterbatasannya); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung deteksi risiko overload pada Bab 1E dan Bab 12; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan tugas sekunder uji di proses berisiko tinggi yang sedang beroperasi nyata sehingga justru membahayakan operator.</p>

  </details>

  <details>
  <summary><h3>E. Indikator fisiologis beban mental dan keterbatasannya</h3></summary>

<p><strong>Catatan:</strong> Subbab 3E berfokus pada indikator fisiologis beban mental dan keterbatasannya sebagai bagian operasional dari kerangka Bab 3, menghubungkan konsep Bab 3D (Pengukuran kinerja tugas primer dan tugas sekunder) menuju penerapan pada Bab 3F (Triangulasi indikator dan kriteria validitas pengukuran).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami kegunaan serta keterbatasan praktis metrik fisiologis seperti variabilitas denyut jantung dan ukuran pupil.</p>

  <h4>Poin bahasan</h4>
  <p>Indikator fisiologis merekam respons otonom secara kontinu tanpa meminta operator mengisi skala di tengah pekerjaan. Variabilitas denyut jantung (HRV) cenderung turun, sedangkan laju kedip dan pelebaran pupil berubah ketika tuntutan kognitif meningkat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>HRV</em> (<em>Heart Rate Variability</em>) adalah variasi selang waktu antar-detak jantung ($R\text{-}R$ interval). <em>Artefak gerak</em> adalah gangguan sinyal sensor akibat aktivitas fisik, bicara, atau perubahan pencahayaan ruangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penerapan yang sahih: (1) selalu catat garis dasar istirahat individu; (2) kendalikan faktor perancu (kafein, suhu ruang, aktivitas fisik); (3) padukan dengan skor subjektif dan data kinerja untuk menghindari salah tafsir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pupil operator melebar saat melihat layar terang lalu redup—bukan semata akibat lonjakan beban mental, melainkan refleks cahaya lingkungan. Latihan: jelaskan dua faktor perancu utama bila memakai denyut jantung untuk mengukur beban mental mekanik.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 3E membatasi bahasan secara khusus pada <em>Indikator fisiologis beban mental dan keterbatasannya</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 3D (Pengukuran kinerja tugas primer dan tugas sekunder), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 3F (Triangulasi indikator dan kriteria validitas pengukuran); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pengukuran kelelahan objektif di Bab 9; rujukan ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran) dan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan lonjakan tunggal denyut jantung sebagai beban mental tinggi tanpa memisahkan pengaruh aktivitas fisik atau suhu ruang.</p>

  </details>

  <details>
  <summary><h3>F. Triangulasi indikator dan kriteria validitas pengukuran</h3></summary>

<p><strong>Catatan:</strong> Subbab 3F berfokus pada triangulasi indikator dan kriteria validitas pengukuran sebagai bagian operasional dari kerangka Bab 3, menghubungkan konsep Bab 3E (Indikator fisiologis beban mental dan keterbatasannya) menuju penerapan pada Bab 4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan data subjektif, kinerja, dan fisiologis secara kritis agar rekomendasi ergonomi tidak bias.</p>

  <h4>Poin bahasan</h4>
  <p>Tidak ada satu indikator beban kerja mental yang sempurna untuk semua situasi. Ketika tuntutan masih moderat, indikator subjektif dan fisiologis dapat meningkat sementara akurasi kinerja tetap datar (efek kompensasi usaha). Triangulasi membantu melihat gambaran utuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Sensitivitas</em> adalah kemampuan alat membedakan tingkat tuntutan tugas. <em>Diagnostisitas</em> adalah kemampuan alat menunjukkan dimensi penyebab beban (waktu, visual, memori). <em>Disosiasi</em> terjadi saat dua metrik menunjukkan arah berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur triangulasi: (1) tentukan satu metrik kinerja, satu metrik subjektif, dan bila memungkinkan satu metrik fisiologis/observasional; (2) bandingkan tren lintas tiga fase beban; (3) telusuri penyebab bila terjadi disosiasi antar-metrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: skor NASA-TLX naik dari 42 menjadi 68 saat skenario dua alarm berbarengan, tetapi waktu tanggap tetap stabil karena operator menambah usaha. Tanpa triangulasi, sistem tampak aman padahal cadangan mental menipis. Latihan: interpretasikan situasi ketika kinerja turun namun skor subjektif rendah.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 3F membatasi bahasan secara khusus pada <em>Triangulasi indikator dan kriteria validitas pengukuran</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 3E (Indikator fisiologis beban mental dan keterbatasannya), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 4; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan menjadi panduan evaluasi bagi Bab 8 dan Bab 15; rujukan ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran). Sumber: ISO 10075-1:2017; ISO/FDIS 10075-2; ISO 10075-3; Hart & Staveland (1988) / Hart (2006) NASA-TLX.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu angka tunggal (misalnya rata-rata skor kuesioner) tanpa memeriksa profil kinerja nyata maupun sebaran antar-operator.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Klasifikasi Galat Manusia (Human Error Modes)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah taksonomi kesalahan manusia menurut James Reason dan kerangka perilaku berbasis keterampilan, aturan, dan pengetahuan (SRK) Rasmussen.</p>

  <details>
  <summary><h3>A. Slip, lapse, mistake, dan pelanggaran (violation)</h3></summary>

<p><strong>Catatan:</strong> Subbab 4A berfokus pada slip, lapse, mistake, dan pelanggaran (violation) sebagai bagian operasional dari kerangka Bab 4, menghubungkan konsep Bab 3 menuju penerapan pada Bab 4B (Tingkat kendali SRK: Skill-Based, Rule-Based, Knowledge-Based).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan secara tepat antara kesalahan eksekusi (slip/lapse), kesalahan rencana (mistake), dan penyimpangan sengaja (violation).</p>

  <h4>Poin bahasan</h4>
  <p>Taksonomi James Reason memisahkan kegagalan tidak sengaja dari penyimpangan aturan yang disengaja. Mengetahui jenis galat sangat menentukan jenis perbaikan: <em>slip</em> diatasi dengan desain pembeda kontrol, sedangkan <em>violation</em> membutuhkan evaluasi kepraktisan prosedur dan budaya kerja.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Slip</em>: niat benar tetapi aksi motorik meleset (salah tekan tombol sebelah). <em>Lapse</em>: kegagalan memori kerja (lupa menutup katup akhir). <em>Mistake</em>: rencana atau diagnosis keliru meski aksi sesuai rencana. <em>Violation</em>: penyimpangan disengaja dari prosedur demi efisiensi atau kebiasaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon klasifikasi cepat: (1) apakah tindakan disengaja menyimpang dari prosedur? Jika ya → <em>violation</em>; (2) jika tidak, apakah rencana awalnya benar? Jika salah → <em>mistake</em>; (3) jika benar, apakah terjadi di eksekusi fisik (<em>slip</em>) atau karena lupa langkah (<em>lapse</em>)?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator berniat mematikan Pompa A namun menekan saklar Pompa B di sebelahnya karena label serupa (<em>slip</em>). Sebaliknya, melewati langkah verifikasi ganda karena dianggap menghambat target shift adalah <em>violation</em> rutin. Latihan: klasifikasikan empat contoh kejadian industri ke empat kategori Reason.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 4A membatasi bahasan secara khusus pada <em>Slip, lapse, mistake, dan pelanggaran (violation)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 3, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 4B (Tingkat kendali SRK: Skill-Based, Rule-Based, Knowledge-Based); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan primer Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0; mendasari Bab 5 (model Swiss Cheese).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan semua kesalahan manusia sebagai 'lalai' sehingga solusi tidak menyentuh mekanisme kognitif pemicunya.</p>

  </details>

  <details>
  <summary><h3>B. Tingkat kendali SRK: Skill-Based, Rule-Based, Knowledge-Based</h3></summary>

<p><strong>Catatan:</strong> Subbab 4B berfokus pada tingkat kendali srk: skill-based, rule-based, knowledge-based sebagai bagian operasional dari kerangka Bab 4, menghubungkan konsep Bab 4A (Slip, lapse, mistake, dan pelanggaran (violation)) menuju penerapan pada Bab 4C (Pelanggaran rutin, situasional, dan luar biasa).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tugas industri ke tingkat keterampilan, aturan, atau pengetahuan beserta profil risiko galatnya.</p>

  <h4>Poin bahasan</h4>
  <p>Kerangka Rasmussen menjelaskan bahwa manusia beroperasi pada tiga mode kontrol: otomatis berbasis kebiasaan (<em>skill-based</em>), pencocokan gejala ke aturan <em>if-then</em> (<em>rule-based</em>), dan pemecahan masalah sadar dari prinsip dasar saat menghadapi situasi baru (<em>knowledge-based</em>).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi mode SRK: $SB$ (<em>Skill-Based</em>, otomatis, rendah usaha, rawan <em>slip/lapse</em>); $RB$ (<em>Rule-Based</em>, berbasis prosedur, rawan salah memilih aturan); $KB$ (<em>Knowledge-Based</em>, lambat, beban mental tinggi, rawan bias konfirmasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan tugas: (1) nilai seberapa sering tugas dilakukan; (2) periksa ketersediaan prosedur tertulis yang eksplisit; (3) cocokkan strategi mitigasi (kontrol fisik untuk $SB$, panduan keputusan jelas untuk $RB$, pelatihan prinsip sistem untuk $KB$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti posisi saklar rutin bekerja di tingkat $SB$; merespons alarm suhu tinggi mengikuti panduan SOP berada di tingkat $RB$; mendiagnosis dua kerusakan sensor simultan yang belum pernah terjadi menuntut mode $KB$. Latihan: tentukan mode SRK dominan untuk tiga situasi di lini manufaktur.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 4B membatasi bahasan secara khusus pada <em>Tingkat kendali SRK: Skill-Based, Rule-Based, Knowledge-Based</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 4A (Slip, lapse, mistake, dan pelanggaran (violation)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 4C (Pelanggaran rutin, situasional, dan luar biasa); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4A dan mengantar Bab 12 (keputusan di bawah tekanan); rujukan Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang prosedur darurat yang menuntut analisis mode $KB$ panjang saat waktu respons kurang dari dua menit.</p>

  </details>

  <details>
  <summary><h3>C. Pelanggaran rutin, situasional, dan luar biasa</h3></summary>

<p><strong>Catatan:</strong> Subbab 4C berfokus pada pelanggaran rutin, situasional, dan luar biasa sebagai bagian operasional dari kerangka Bab 4, menghubungkan konsep Bab 4B (Tingkat kendali SRK: Skill-Based, Rule-Based, Knowledge-Based) menuju penerapan pada Bab 4D (Bias kognitif pemicu kesalahan diagnosis).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan motivasi di balik penyimpangan prosedur untuk menemukan cacat pada rancangan aturan kerja.</p>

  <h4>Poin bahasan</h4>
  <p>Sebagian besar pelanggaran di pabrik bukan berniat sabotase, melainkan pelanggaran rutin (memotong jalan karena langkah berbelit) atau situasional (peralatan rusak atau suku cadang tidak tersedia). Pendekatan rekayasa fokus memperbaiki hambatan yang mendorong jalan pintas tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Pelanggaran rutin</em>: jalan pintas yang sudah menjadi kebiasaan harian kelompok. <em>Pelanggaran situasional</em>: penyimpangan terpaksa karena kondisi lapangan tidak sesuai asumsi prosedur. <em>Pelanggaran luar biasa</em>: penyimpangan jarang terjadi pada kondisi darurat ekstrem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pemicu pelanggaran: (1) bandingkan prosedur tertulis (<em>work-as-imagined</em>) dengan praktik nyata (<em>work-as-done</em>); (2) catat hambatan waktu, akses alat, atau langkah redundan; (3) perbarui prosedur atau desain alat agar cara aman menjadi cara paling mudah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator mematikan bunyi alarm batas bawah secara permanen karena alarm itu berbunyi setiap pergantian produk normal. Alih-alih menghukum operator, solusi tepat adalah menyetel logika mode operasi. Latihan: identifikasi penyebab sistemik satu pelanggaran rutin di area bengkel.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 4C membatasi bahasan secara khusus pada <em>Pelanggaran rutin, situasional, dan luar biasa</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 4B (Tingkat kendali SRK: Skill-Based, Rule-Based, Knowledge-Based), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 4D (Bias kognitif pemicu kesalahan diagnosis); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4A dengan kondisi laten organisasi pada Bab 5; rujukan Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memberi sanksi disiplin tanpa mengevaluasi apakah prosedur tersebut realistis dikerjakan dengan sumber daya tersedia.</p>

  </details>

  <details>
  <summary><h3>D. Bias kognitif pemicu kesalahan diagnosis</h3></summary>

<p><strong>Catatan:</strong> Subbab 4D berfokus pada bias kognitif pemicu kesalahan diagnosis sebagai bagian operasional dari kerangka Bab 4, menghubungkan konsep Bab 4C (Pelanggaran rutin, situasional, dan luar biasa) menuju penerapan pada Bab 4E (Perbedaan error recovery dan desain tahan salah (error tolerance)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bias konfirmasi, efek jangkar (anchoring), dan ketersediaan (availability) saat menganalisis gangguan proses.</p>

  <h4>Poin bahasan</h4>
  <p>Pada situasi abnormal bertekanan waktu, manusia mengandalkan heuristik cepat untuk menghemat energi mental. Bias konfirmasi membuat operator mencari data yang mendukung dugaan awal dan mengabaikan bukti tandingan yang justru menunjukkan akar masalah berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Confirmation bias</em>: kecenderungan menafsirkan sinyal baru untuk membenarkan hipotesis awal. <em>Anchoring</em>: terpaku pada informasi angka atau gejala pertama yang muncul. <em>Availability heuristic</em>: menilai kemungkinan gangguan hanya berdasarkan kejadian yang paling baru diingat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol penangkal bias di ruang kendali: (1) selalu rumuskan minimal dua hipotesis alternatif; (2) minta anggota tim kedua bertindak sebagai pemeriksa tandingan; (3) verifikasi data langsung dari instrumen independen sebelum mengabaikan alarm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah mendengar dua kegagalan pompa minggu lalu, operator menganggap penurunan tekanan baru juga akibat pompa rusak dan mengabaikan katup isap yang masih tertutup. Latihan: buat daftar tiga pertanyaan pemeriksa tandingan untuk gangguan kompresor.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 4D membatasi bahasan secara khusus pada <em>Bias kognitif pemicu kesalahan diagnosis</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 4C (Pelanggaran rutin, situasional, dan luar biasa), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 4E (Perbedaan error recovery dan desain tahan salah (error tolerance)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari strategi pengambilan keputusan di bawah tekanan pada Bab 12; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunci diagnosis awal terlalu cepat pada jam sibuk tanpa memeriksa parameter yang bertentangan dengan dugaan tersebut.</p>

  </details>

  <details>
  <summary><h3>E. Perbedaan error recovery dan desain tahan salah (error tolerance)</h3></summary>

<p><strong>Catatan:</strong> Subbab 4E berfokus pada perbedaan error recovery dan desain tahan salah (error tolerance) sebagai bagian operasional dari kerangka Bab 4, menghubungkan konsep Bab 4D (Bias kognitif pemicu kesalahan diagnosis) menuju penerapan pada Bab 5.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang mekanisme deteksi dan pemulihan galat manusia sebelum berkembang menjadi kegagalan serius.</p>

  <h4>Poin bahasan</h4>
  <p>Manusia tidak mungkin 100% bebas dari galat. Sistem yang tangguh menerima kenyataan tersebut dan menyediakan perlindungan tiga tahap: mencegah galat (<em>poka-yoke</em>), memudahkan deteksi dini kesalahan, dan menyediakan jalan pemulihan aman (<em>undo</em> atau konfirmasi tindakan irreversibel).</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Error tolerance</em>: kemampuan sistem menyerap atau menahan kesalahan operator tanpa mengakibatkan kerusakan atau cedera. <em>Forcing function</em>: pembatas fisik atau logika yang mencegah kelanjutan langkah bila syarat aman belum terpenuhi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritas hierarki pengendalian galat: (1) hilangkan peluang galat lewat desain fisik atau penguncian otomatis; (2) pasang peringatan umpan balik yang jelas dan segera; (3) buat tindakan kritis bersifat dua tahap konfirmasi dengan pesan konsekuensi spesifik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasangan konektor berbeda ukuran untuk saluran gas oksigen dan nitrogen adalah <em>forcing function</em> yang mencegah kesalahan sambung fatal akibat <em>slip</em>. Latihan: rancang satu fitur <em>error tolerance</em> untuk mencegah pengisian tangki dengan bahan kimia yang salah.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 4E membatasi bahasan secara khusus pada <em>Perbedaan error recovery dan desain tahan salah (error tolerance)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 4D (Bias kognitif pemicu kesalahan diagnosis), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 5; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 4A–D dengan prinsip ketahanan terhadap kesalahan di ISO 9241-110 (Bab 11); rujukan ISO 9241-110:2020 (7 prinsip interaksi ergonomi manusia-sistem). Sumber: Reason (1990), Human Error, ISBN 978-0-521-31419-0, Bab 1–3; Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan perintah 'hati-hati' di papan pengumuman sebagai pengganti pembatas fisik atau konfirmasi sistem.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Model Keju Swiss dan Kondisi Laten (Reason Pengantar)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana kelemahan tersembunyi di organisasi sejajar dengan kesalahan aktif di lapangan hingga menembus pertahanan berlapis.</p>

  <details>
  <summary><h3>A. Kegagalan aktif vs kondisi laten dalam pertahanan berlapis</h3></summary>

<p><strong>Catatan:</strong> Subbab 5A berfokus pada kegagalan aktif vs kondisi laten dalam pertahanan berlapis sebagai bagian operasional dari kerangka Bab 5, menghubungkan konsep Bab 4 menuju penerapan pada Bab 5B (Faktor pembentuk galat (Error-Promoting Conditions)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tindakan tidak aman di garis depan (active failures) dari kelemahan sistemik jangka panjang (latent conditions).</p>

  <h4>Poin bahasan</h4>
  <p>Kecelakaan besar jarang disebabkan oleh satu kesalahan operator tunggal. Model Keju Swiss James Reason menggambarkan lapisan pertahanan (rekayasa, prosedur, pelatihan, pengawasan) yang masing-masing memiliki lubang dinamis. Saat lubang-lubang tersebut sejajar sesaat, bahaya menembus hingga menimbulkan insiden.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Active failures</em>: galat atau pelanggaran operator garis depan yang dampaknya langsung terlihat. <em>Latent conditions</em>: keputusan desain, pengadaan, pemeliharaan, atau kebijakan manajemen yang tertidur lama sebelum memicu insiden.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan model Swiss Cheese: (1) identifikasi bahaya utama dan kerugian akhir; (2) urai seluruh lapisan pertahanan yang ada; (3) petakan lubang aktif saat kejadian dan lubang laten yang sudah lama ada di setiap lapisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator salah membuka katup pembuangan (kegagalan aktif). Lubang laten yang menyertainya meliputi tidak adanya kunci pengaman katup, label pudar selama dua tahun, dan prosedur yang tidak diperbarui. Latihan: petakan minimal tiga lubang laten dari satu kejadian nyaris celaka.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 5A membatasi bahasan secara khusus pada <em>Kegagalan aktif vs kondisi laten dalam pertahanan berlapis</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 4, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 5B (Faktor pembentuk galat (Error-Promoting Conditions)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan utama Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0; menjembatani Bab 4 ke analisis sistemik dan keandalan.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti menyelidiki begitu menemukan kesalahan operator terakhir (active failure) tanpa menelusuri kondisi laten di belakangnya.</p>

  </details>

  <details>
  <summary><h3>B. Faktor pembentuk galat (Error-Promoting Conditions)</h3></summary>

<p><strong>Catatan:</strong> Subbab 5B berfokus pada faktor pembentuk galat (error-promoting conditions) sebagai bagian operasional dari kerangka Bab 5, menghubungkan konsep Bab 5A (Kegagalan aktif vs kondisi laten dalam pertahanan berlapis) menuju penerapan pada Bab 5C (Perhitungan dasar probabilitas galat manusia seri dan paralel).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit kondisi kerja yang menaikkan peluang terjadinya galat aktif di lapangan.</p>

  <h4>Poin bahasan</h4>
  <p>Kondisi laten sering muncul di lapangan sebagai <em>error-promoting conditions</em> (EPC): tekanan jadwal, pergantian shift yang kacau, bising berlebih, pencahayaan buruk, kelelahan kumulatif, atau instruksi membingungkan. Menurunkan EPC mengurangi laju galat secara langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>EPC</em> (<em>Error-Promoting Conditions</em>) atau faktor pembentuk kinerja (<em>PSF</em>): faktor lokal di lingkungan kerja yang memperbesar probabilitas galat manusia. <em>Faktor pengali risiko</em> menunjukkan seberapa besar peluang galat meningkat dibandingkan kondisi ideal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit EPC harian: (1) apakah pencahayaan dan kebisingan mendukung konsentrasi? (2) apakah prosedur mutakhir dan terbaca? (3) apakah terdapat tekanan waktu ekstrem atau kekurangan staf? (4) apakah ada tanda kelelahan shift berulang?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inspeksi pengelasan malam hari di ruang pengap dengan penerangan rendah dan tenggat ketat memiliki kombinasi tiga EPC sekaligus. Latihan: beri skor prioritas perbaikan pada lima EPC yang paling sering muncul di area produksi.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 5B membatasi bahasan secara khusus pada <em>Faktor pembentuk galat (Error-Promoting Conditions)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 5A (Kegagalan aktif vs kondisi laten dalam pertahanan berlapis), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 5C (Perhitungan dasar probabilitas galat manusia seri dan paralel); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5A dengan rotasi shift dan fatigue di Bab 9–10; rujukan Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai risiko tugas hanya pada jam kerja pagi yang terang dan tenang tanpa memperhitungkan kondisi malam hari atau saat darurat.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan dasar probabilitas galat manusia seri dan paralel</h3></summary>

<p><strong>Catatan:</strong> Subbab 5C berfokus pada perhitungan dasar probabilitas galat manusia seri dan paralel sebagai bagian operasional dari kerangka Bab 5, menghubungkan konsep Bab 5B (Faktor pembentuk galat (Error-Promoting Conditions)) menuju penerapan pada Bab 5D (Budaya pelaporan dan just culture sebagai penguat pertahanan).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efek penambahan lapisan verifikasi independen terhadap probabilitas kegagalan sistem manusia.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam pendekatan keandalan manusia pengantar, dua tugas berurutan tanpa cadangan bekerja seperti rangkaian seri: kegagalan salah satu tahap menggagalkan misi. Sebaliknya, verifikasi independen oleh dua orang atau satu penghalang teknis bekerja paralel sehingga peluang kegagalan bersama menurun tajam—dengan syarat tidak ada ketergantungan umum (<em>common cause</em>).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi probabilitas galat manusia (<em>Human Error Probability</em>, $HEP$): untuk dua langkah seri independen, $P_{\text{seri}} = 1 - (1 - HEP_1)(1 - HEP_2)$. Untuk dua penghalang paralel independen, $P_{\text{paralel}} = HEP_1 \cdot HEP_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) estimasi nilai $HEP$ dasar tiap langkah atau gunakan data historis internal; (2) periksa apakah langkah kedua benar-benar independen dari yang pertama; (3) hitung probabilitas gabungan seri atau paralel sesuai struktur pertahanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: langkah pertama memiliki $HEP_1 = 0{,}02$ dan pemeriksaan kedua independen memiliki $HEP_2 = 0{,}05$. Jika dipasang sebagai dua syarat seri tanpa pengulangan, peluang gagal salah satu tahap $P_{\text{seri}} = 1 - (0{,}98)(0{,}95) = 0.0690$ (6.90%). Jika langkah kedua adalah verifikasi paralel independen sehingga keduanya harus gagal agar insiden terjadi, $P_{\text{paralel}} = 0{,}02 \times 0{,}05 = 0.0010$ (0.10%). Latihan: hitung ulang jika pemeriksa kedua hanya mengangguk karena kelelahan (ketergantungan tinggi).</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 5C membatasi bahasan secara khusus pada <em>Perhitungan dasar probabilitas galat manusia seri dan paralel</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 5B (Faktor pembentuk galat (Error-Promoting Conditions)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 5D (Budaya pelaporan dan just culture sebagai penguat pertahanan); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung integrasi ergonomi kognitif dengan analisis keandalan; rujukan Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pemeriksaan ulang oleh orang yang sama atau di waktu yang sama bersifat 100% independen padahal bias konfirmasi membuat keduanya berkorelasi.</p>

  </details>

  <details>
  <summary><h3>D. Budaya pelaporan dan just culture sebagai penguat pertahanan</h3></summary>

<p><strong>Catatan:</strong> Subbab 5D berfokus pada budaya pelaporan dan just culture sebagai penguat pertahanan sebagai bagian operasional dari kerangka Bab 5, menghubungkan konsep Bab 5C (Perhitungan dasar probabilitas galat manusia seri dan paralel) menuju penerapan pada Bab 5E (Prinsip penguatan pertahanan berlapis di lantai pabrik).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan kesalahan jujur, perilaku berisiko, dan perilaku ceroboh dalam kerangka budaya pelaporan K3.</p>

  <h4>Poin bahasan</h4>
  <p>Lubang laten hanya bisa ditutup sebelum kecelakaan terjadi bila pekerja berani melaporkan <em>near miss</em> dan cacat prosedur. <em>Just culture</em> membedakan kesalahan manusiawi (diberi dukungan sistem), perilaku berisiko akibat kebiasaan (diberi pembinaan &amp; perbaikan hambatan), dan pengabaian sadar atas risiko besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Just culture</em>: kerangka akuntabilitas adil yang mendukung pembelajaran organisasi tanpa menoleransi kesengajaan berbahaya. <em>Near miss</em>: kejadian tidak diinginkan yang hampir menimbulkan cedera atau kerusakan namun tertahan oleh penghalang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan umpan balik pelaporan: (1) permudah kanal pelaporan anonim maupun terbuka; (2) tindak lanjuti setiap laporan dengan perbaikan nyata dan umumkan hasilnya; (3) gunakan pertanyaan 'apa yang membuat langkah itu tampak masuk akal saat itu?'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang operator melaporkan dua label katup mirip yang hampir memicu salah buka. Manajemen segera mengganti warna dan ukuran label lalu memuji keterbukaan pelapor sehingga pelaporan serupa meningkat. Latihan: klasifikasikan tiga kasus penyimpangan kerja ke dalam kategori belajar, pembinaan, atau disiplin.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 5D membatasi bahasan secara khusus pada <em>Budaya pelaporan dan just culture sebagai penguat pertahanan</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 5C (Perhitungan dasar probabilitas galat manusia seri dan paralel), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 5E (Prinsip penguatan pertahanan berlapis di lantai pabrik); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4C dan menutup lingkar perbaikan kondisi laten; rujukan Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan laporan <em>near miss</em> atau menyalahkan pelapor sehingga masalah laten tetap tersembunyi hingga kecelakaan besar terjadi.</p>

  </details>

  <details>
  <summary><h3>E. Prinsip penguatan pertahanan berlapis di lantai pabrik</h3></summary>

<p><strong>Catatan:</strong> Subbab 5E berfokus pada prinsip penguatan pertahanan berlapis di lantai pabrik sebagai bagian operasional dari kerangka Bab 5, menghubungkan konsep Bab 5D (Budaya pelaporan dan just culture sebagai penguat pertahanan) menuju penerapan pada Bab 6.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang minimal tiga lapis penghalang independen untuk satu skenario bahaya operasional.</p>

  <h4>Poin bahasan</h4>
  <p>Pertahanan efektif memadukan beragam mekanisme—penghalang fisik/otomatis, peringatan dini yang mudah ditafsirkan, prosedur ringkas dengan verifikasi independen, dan rencana mitigasi akhir. Keragaman jenis pertahanan mencegah satu kegagalan tunggal menembus seluruh lapisan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Defense in depth</em>: strategi perlindungan berlapis yang saling independen. <em>Common-mode failure</em>: kondisi ketika satu faktor (misalnya kelelahan shift malam atau listrik padam) melumpuhkan beberapa lapis sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi lapisan: (1) pilih satu skenario bahaya tinggi; (2) petakan penghalang teknis, administratif, dan perilaku; (3) uji setiap penghalang terhadap risiko <em>common-mode failure</em> seperti kelelahan atau gangguan komunikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perlindungan terhadap luapan tangki kimia memadukan saklar level tinggi otomatis (teknis independen), alarm prioritas jelas di layar (kognitif), serta tanggul penampung sekunder (mitigasi fisik). Latihan: rancang tiga lapis pertahanan untuk mencegah start-up mesin saat teknisi masih di dalam.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 5E membatasi bahasan secara khusus pada <em>Prinsip penguatan pertahanan berlapis di lantai pabrik</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 5D (Budaya pelaporan dan just culture sebagai penguat pertahanan), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 6; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung materi Bab 5A–D menuju studi kasus alarm (Bab 8) dan ergonomi HMI (Bab 11); rujukan Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0 dan IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2), selaras ANSI/ISA-18.2 tentang manajemen sistem alarm industri proses.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung dua peringatan di layar yang sama dari satu sensor tunggal sebagai dua lapis pertahanan independen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teori Deteksi Sinyal dan Sensitivitas Operator</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghadirkan pendekatan kuantitatif teori deteksi sinyal (SDT) untuk mengevaluasi ketajaman operator membedakan sinyal bahaya dari derau latar belakang.</p>

  <details>
  <summary><h3>A. Empat kemungkinan hasil deteksi: Hit, Miss, False Alarm, Correct Rejection</h3></summary>

<p><strong>Catatan:</strong> Subbab 6A berfokus pada empat kemungkinan hasil deteksi: hit, miss, false alarm, correct rejection sebagai bagian operasional dari kerangka Bab 6, menghubungkan konsep Bab 5 menuju penerapan pada Bab 6B (Pemisahan sensitivitas (d') dan kriteria keputusan (beta)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks keputusan 2x2 untuk tugas inspeksi kualitas maupun pemantauan alarm industri.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam tugas deteksi ketidaknormalan, operator tidak pernah hanya membuat keputusan biner tanpa risiko. Keberadaan sinyal dan respons operator membentuk empat kategori yang saling bertukar untung-rugi antara keselamatan dan efisiensi operasional.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Hit</em> ($H$): sinyal ada dan terdeteksi. <em>Miss</em> ($M = 1-H$): sinyal ada tetapi terlewat. <em>False Alarm</em> ($FA$): tidak ada sinyal namun dilaporkan ada. <em>Correct Rejection</em> ($CR = 1-FA$): tidak ada sinyal dan tidak dilaporkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan matriks: (1) kumpulkan catatan peristiwa nyata dan verifikasi kondisi sebenarnya; (2) hitung laju $H = \text{Hit}/\text{Total Sinyal}$ dan laju $FA = \text{False Alarm}/\text{Total Tanpa Sinyal}$; (3) evaluasi biaya relatif dari <em>miss</em> dibanding <em>false alarm</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada inspeksi 200 komponen (20 cacat, 180 baik), operator mendeteksi 18 cacat ($H = 0{,}90$) dan menolak salah 18 komponen baik ($FA = 0{,}10$). Latihan: susun matriks 2x2 untuk 150 jam pengawasan getaran bearing dengan 10 gangguan nyata.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 6A membatasi bahasan secara khusus pada <em>Empat kemungkinan hasil deteksi: Hit, Miss, False Alarm, Correct Rejection</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 5, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 6B (Pemisahan sensitivitas (d') dan kriteria keputusan (beta)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar kuantitatif bagi Bab 7 (vigilance) dan Bab 8 (alarm fatigue); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan jumlah temuan benar (<em>hit</em>) tanpa mencatat laju <em>false alarm</em> sehingga kinerja tampak sempurna padahal memicu kepanikan berlebih.</p>

  </details>

  <details>
  <summary><h3>B. Pemisahan sensitivitas (d') dan kriteria keputusan (beta)</h3></summary>

<p><strong>Catatan:</strong> Subbab 6B berfokus pada pemisahan sensitivitas (d') dan kriteria keputusan (beta) sebagai bagian operasional dari kerangka Bab 6, menghubungkan konsep Bab 6A (Empat kemungkinan hasil deteksi: Hit, Miss, False Alarm, Correct Rejection) menuju penerapan pada Bab 6C (Kurva ROC dan pertukaran antara keselamatan serta efisiensi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penurunan kemampuan indra/alat dari pergeseran sikap kehati-hatian operator.</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan utama teori deteksi sinyal adalah memisahkan <em>sensitivitas</em> ($d'$, seberapa jelas sinyal terpisah dari derau) dari <em>kriteria respons</em> ($\beta$, seberapa berani atau konservatif operator melaporkan sinyal). Pelatihan dan perbaikan alat menaikkan $d'$, sedangkan insentif dan biaya salah mendeteksi menggeser $\beta$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi SDT: $d' = z(H) - z(FA)$ adalah indeks sensitivitas (satuan simpangan baku). $\beta = \frac{\phi(z(H))}{\phi(z(FA))}$ adalah rasio likelihood kriteria keputusan, di mana $\phi(z)$ adalah densitas normal baku. Nilai $\beta = 1$ berarti kriteria netral, $\beta < 1$ liberal, dan $\beta > 1$ konservatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) konversi laju $H$ dan $FA$ ke nilai skor-$z$ normal baku (hindari $0$ atau $1$ penuh dengan koreksi batas kecil bila perlu); (2) hitung $d' = z(H) - z(FA)$; (3) hitung $\beta$ untuk menentukan apakah operator terlalu ragu atau terlalu mudah memicu peringatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: jika $H = 0{,}90$ ($z(H) \approx 1.2815$) dan $FA = 0{,}10$ ($z(FA) \approx -1.2815$), maka sensitivitas operator adalah $d' = 1.2815 - (-1.2815) = 2.5631 \approx 2{,}56$, dan kriteria keputusan $\beta = \phi(1.2815)/\phi(-1.2815) = 1.00$ (netral). Latihan: jelaskan makna operasional jika $H$ turun ke 0,70 dan $FA$ juga turun ke 0,02.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 6B membatasi bahasan secara khusus pada <em>Pemisahan sensitivitas (d') dan kriteria keputusan (beta)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 6A (Empat kemungkinan hasil deteksi: Hit, Miss, False Alarm, Correct Rejection), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 6C (Kurva ROC dan pertukaran antara keselamatan serta efisiensi); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk menafsirkan efek cry-wolf di Bab 8; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira operator yang jarang melaporkan peringatan mengalami kehilangan ketajaman sensorik ($d'$ turun), padahal ia sekadar menggeser kriteria menjadi konservatif ($\beta$ naik).</p>

  </details>

  <details>
  <summary><h3>C. Kurva ROC dan pertukaran antara keselamatan serta efisiensi</h3></summary>

<p><strong>Catatan:</strong> Subbab 6C berfokus pada kurva roc dan pertukaran antara keselamatan serta efisiensi sebagai bagian operasional dari kerangka Bab 6, menghubungkan konsep Bab 6B (Pemisahan sensitivitas (d') dan kriteria keputusan (beta)) menuju penerapan pada Bab 6D (Pengaruh biaya konsekuensi dan probabilitas awal (base rate)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kurva Receiver Operating Characteristic (ROC) untuk menentukan titik operasi ambang alarm yang seimbang.</p>

  <h4>Poin bahasan</h4>
  <p>Kurva ROC memplot laju <em>hit</em> ($H$) pada sumbu vertikal terhadap laju <em>false alarm</em> ($FA$) pada sumbu horizontal untuk berbagai ambang keputusan. Menggeser titik ke kiri bawah memangkas gangguan palsu tetapi menaikkan risiko bahaya terlewat; meningkatkan $d'$ mendorong seluruh kurva ke pojok kiri atas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>ROC</em> (<em>Receiver Operating Characteristic</em>): kurva hubungan $H$ vs $FA$ pada tingkat sensitivitas $d'$ konstan. Diagonal $H = FA$ menunjukkan tebakan acak ($d' = 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penggunaan praktis ROC: (1) tetapkan batas atas laju <em>miss</em> yang dapat ditoleransi keselamatan; (2) periksa berapa laju <em>false alarm</em> yang ditimbulkan; (3) bila kedua angka masih tak layak, naikkan $d'$ melalui sensor lebih baik atau penyaringan derau sebelum mengubah ambang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor asap yang terlalu sensitif berada di kanan atas kurva ROC ($H = 0{,}99$, $FA = 0{,}35$) sehingga uap pengelasan memicu evakuasi palsu. Penyesuaian titik ambang dikombinasikan detektor ganda menggeser kinerja lebih dekat ke kiri atas. Latihan: sketsa perbandingan dua kurva ROC ($d' = 1{,}0$ dan $d' = 2{,}5$).</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 6C membatasi bahasan secara khusus pada <em>Kurva ROC dan pertukaran antara keselamatan serta efisiensi</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 6B (Pemisahan sensitivitas (d') dan kriteria keputusan (beta)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 6D (Pengaruh biaya konsekuensi dan probabilitas awal (base rate)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung penyetelan ambang peringatan di Bab 8 dan evaluasi sistem inspeksi; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Berusaha menekan <em>false alarm</em> menjadi nol murni dengan menggeser ambang sangat tinggi tanpa menyadari risiko <em>miss</em> pada kejadian darurat.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh biaya konsekuensi dan probabilitas awal (base rate)</h3></summary>

<p><strong>Catatan:</strong> Subbab 6D berfokus pada pengaruh biaya konsekuensi dan probabilitas awal (base rate) sebagai bagian operasional dari kerangka Bab 6, menghubungkan konsep Bab 6C (Kurva ROC dan pertukaran antara keselamatan serta efisiensi) menuju penerapan pada Bab 6E (Dampak alarm palsu berulang (efek cry-wolf)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kejadian langka cenderung memicu kriteria konservatif dan tingginya tingkat alarm terlewat.</p>

  <h4>Poin bahasan</h4>
  <p>Ketika peluang awal (<em>base rate</em>) gangguan berbahaya sangat rendah, operator secara alamiah bergeser ke kriteria lebih konservatif—menduga setiap sinyal aneh kemungkinan besar palsu. Sebaliknya, pada sistem berkonsekuensi fatal tinggi, rancangan perlu sengaja menyeimbangkan biaya <em>miss</em> jauh lebih besar dari biaya pemeriksaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Kriteria optimal</em> $\beta_{\text{opt}} = \frac{P(N)}{P(S)} \cdot \frac{V_{CR} + C_{FA}}{V_{H} + C_{M}}$, di mana $P(N)/P(S)$ adalah rasio peluang tanpa sinyal dibanding ada sinyal, dan $C, V$ adalah biaya/nilai hasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur penyesuaian kebijakan: (1) estimasi frekuensi awal bahaya; (2) tentukan konsekuensi biaya <em>miss</em> ($C_M$) dibanding biaya verifikasi palsu ($C_{FA}$); (3) terapkan prosedur verifikasi cepat agar operator tidak enggan merespons sinyal langka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada reaktor kimia, $C_M$ jauh melampaui $C_{FA}$ sehingga $\beta_{\text{opt}}$ harus dibuat rendah (lebih memilih pemeriksaan ekstra daripada mengabaikan potensi bahaya). Latihan: bandingkan posisi $\beta_{\text{opt}}$ antara alarm kebakaran gedung dan alarm pengingat isi ulang kertas printer.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 6D membatasi bahasan secara khusus pada <em>Pengaruh biaya konsekuensi dan probabilitas awal (base rate)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 6C (Kurva ROC dan pertukaran antara keselamatan serta efisiensi), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 6E (Dampak alarm palsu berulang (efek cry-wolf)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat relevan bagi pemahaman fenomena alarm fatigue di Bab 8; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tingginya rasio $P(N)/P(S)$ sehingga operator kehilangan kepercayaan ketika sebagian besar peringatan terbukti tidak berbahaya.</p>

  </details>

  <details>
  <summary><h3>E. Dampak alarm palsu berulang (efek cry-wolf)</h3></summary>

<p><strong>Catatan:</strong> Subbab 6E berfokus pada dampak alarm palsu berulang (efek cry-wolf) sebagai bagian operasional dari kerangka Bab 6, menghubungkan konsep Bab 6D (Pengaruh biaya konsekuensi dan probabilitas awal (base rate)) menuju penerapan pada Bab 6F (Aplikasi SDT pada inspeksi visual mutu produk).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme psikologis ketika operator mengabaikan alarm akibat keandalan peringatan rendah.</p>

  <h4>Poin bahasan</h4>
  <p><em>Efek cry-wolf</em> terjadi ketika alarm terlalu sering berbunyi akibat derau atau batas setel terlalu sempit. Operator secara sadar maupun tidak sadar menurunkan kepercayaan terhadap alarm, menunda waktu tanggap, atau mematikan bunyi peringatan sebelum memeriksa proses.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Nilai prediktif positif</em> (PPV): peluang bahwa alarm yang berbunyi benar-benar menandakan kondisi abnormal nyata, $\mathrm{PPV} = \frac{P(S) \cdot H}{P(S) \cdot H + P(N) \cdot FA}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diagnosis efek cry-wolf: (1) ukur persentase alarm yang tidak memerlukan tindakan operator (<em>nuisance alarms</em>); (2) catat rata-rata waktu tunda pengakuan (<em>acknowledge time</em>); (3) perbaiki logika pemicu di sumber teknisnya agar PPV meningkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila peluang gangguan nyata hanya $P(S)=0{,}05$, $H=0{,}95$, dan $FA=0{,}20$, maka $\mathrm{PPV} = (0{,}05 \times 0{,}95) / (0{,}0475 + 0{,}95 \times 0{,}20) \approx 0{,}20$ (hanya 20% alarm benar!). Latihan: hitung kenaikan PPV jika $FA$ ditekan menjadi 0,02.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 6E membatasi bahasan secara khusus pada <em>Dampak alarm palsu berulang (efek cry-wolf)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 6D (Pengaruh biaya konsekuensi dan probabilitas awal (base rate)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 6F (Aplikasi SDT pada inspeksi visual mutu produk); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung mengantar Bab 8 tentang manajemen alarm IEC 62682; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8 dan IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2), selaras ANSI/ISA-18.2 tentang manajemen sistem alarm industri proses.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghukum operator karena lambat merespons alarm sementara 80% alarm di ruang kendali terbukti merupakan gangguan palsu.</p>

  </details>

  <details>
  <summary><h3>F. Aplikasi SDT pada inspeksi visual mutu produk</h3></summary>

<p><strong>Catatan:</strong> Subbab 6F berfokus pada aplikasi sdt pada inspeksi visual mutu produk sebagai bagian operasional dari kerangka Bab 6, menghubungkan konsep Bab 6E (Dampak alarm palsu berulang (efek cry-wolf)) menuju penerapan pada Bab 7.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang perbaikan lingkungan inspeksi untuk menaikkan $d'$ alih-alih sekadar menuntut ketelitian lebih tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Pada inspeksi manual di ban berjalan, pencahayaan seragam, kontras latar belakang, perbesaran optik, dan contoh standar cacat nyata (<em>boundary samples</em>) menaikkan $d'$. Sebaliknya, menambah jam inspeksi tanpa jeda istirahat menurunkan sensitivitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Boundary sample</em>: contoh fisik produk tepat di batas lulus/tolak untuk menyamakan kriteria $\beta$ antar-inspektor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur peningkatan inspeksi: (1) sediakan penerangan terarah dan bebas silau; (2) pasang papan pembanding cacat batas; (3) batasi sesi inspeksi visual terus-menerus dan rotasikan tugas secara berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengubah pencahayaan inspeksi permukaan logam dari lampu menyebar menjadi pencahayaan miring (<em>low-angle lighting</em>) menonjolkan goresan halus sehingga $d'$ naik tanpa melambatnya laju kerja. Latihan: usulkan tiga perbaikan untuk meningkatkan $d'$ inspeksi kemasan farmasi.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 6F membatasi bahasan secara khusus pada <em>Aplikasi SDT pada inspeksi visual mutu produk</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 6E (Dampak alarm palsu berulang (efek cry-wolf)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 7; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7 mengenai penurunan kewaspadaan (vigilance decrement); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah kecepatan ban berjalan sambil menuntut inspektor mempertahankan $d'$ tinggi tanpa memperbaiki kontras pencahayaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Vigilance dan Penurunan Kewaspadaan (Vigilance Decrement)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tantangan tugas pemantauan jangka panjang yang monoton dan cara merancang rotasi serta stimulasi kerja untuk menjaga deteksi.</p>

  <details>
  <summary><h3>A. Karakteristik tugas vigilancia di industri modern</h3></summary>

<p><strong>Catatan:</strong> Subbab 7A berfokus pada karakteristik tugas vigilancia di industri modern sebagai bagian operasional dari kerangka Bab 7, menghubungkan konsep Bab 6 menuju penerapan pada Bab 7B (Kurva vigilance decrement dan faktor waktu di layar).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi ciri pekerjaan yang rawan mengalami kehilangan kewaspadaan meskipun tidak menguras tenaga fisik.</p>

  <h4>Poin bahasan</h4>
  <p>Otomasi memindahkan manusia ke peran pengawas pasif: jarang ada kejadian penting, sinyal tidak dapat diduga waktunya, dan tugas berlangsung lama tanpa variasi. Menurut ISO 10075-1, keadaan ini memicu <em>reduced vigilance</em>—berbeda dari kelelahan mental umum karena cepat pulih bila tugas divariasikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Vigilance</em>: kemampuan mempertahankan perhatian terfokus dan mendeteksi sinyal langka dalam rentang waktu panjang. <em>Monotoni</em>: keadaan aktivasi rendah akibat pengulangan tugas tanpa tantangan berarti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit kerawanan vigilance: (1) hitung rasio waktu pasif terhadap waktu aksi aktif; (2) ukur lamanya blok pemantauan tanpa istirahat; (3) nilai variasi sinyal dan keterlibatan fisik operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator pemantau layar kamera keamanan pabrik atau pengawas panel turbin uap pada beban tetap sering mengalami penurunan kesiagaan setelah 25–30 menit. Latihan: identifikasi dua pekerjaan di industri manufaktur yang memiliki risiko <em>reduced vigilance</em> tinggi.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 7A membatasi bahasan secara khusus pada <em>Karakteristik tugas vigilancia di industri modern</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 6, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 7B (Kurva vigilance decrement dan faktor waktu di layar); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk langsung pada ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran) dan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira duduk tenang di ruang ber-AC sambil menatap layar berarti tugas tersebut mudah dan tidak memerlukan jeda rotasi.</p>

  </details>

  <details>
  <summary><h3>B. Kurva vigilance decrement dan faktor waktu di layar</h3></summary>

<p><strong>Catatan:</strong> Subbab 7B berfokus pada kurva vigilance decrement dan faktor waktu di layar sebagai bagian operasional dari kerangka Bab 7, menghubungkan konsep Bab 7A (Karakteristik tugas vigilancia di industri modern) menuju penerapan pada Bab 7C (Perbedaan reduced vigilance, monotoni, dan mental fatigue).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan penurunan persentase deteksi selama blok pemantauan kontinu 30–60 menit.</p>

  <h4>Poin bahasan</h4>
  <p>Berbagai studi klasik menunjukkan laju deteksi sinyal langka paling tajam turun pada 15–30 menit pertama pengawasan tanpa henti, lalu melandai pada tingkat rendah. Hal ini terjadi baik akibat pengurangan sumber daya perhatian maupun pergeseran kriteria keputusan menjadi lebih konservatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Vigilance decrement</em>: penurunan tingkat deteksi benar ($H$) atau kenaikan waktu reaksi seiring bertambahnya durasi tugas pemantauan kontinu ($t_{\text{on-task}}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi sederhana: (1) bagi sesi pengawasan ke blok-blok 15 menit; (2) bandingkan tingkat deteksi dan waktu reaksi antar-blok; (3) jadwalkan jeda pemulihan atau pergantian tugas sebelum penurunan melewati batas aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada sesi uji deteksi 2 jam, operator mendeteksi 18 dari 20 sinyal pada 30 menit pertama (90%) namun hanya 13 dari 20 sinyal pada 30 menit terakhir (65%) — terjadi penurunan sebesar 25 poin persentase. Latihan: usulkan batas waktu blok pemantauan bila target deteksi minimum adalah 85%.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 7B membatasi bahasan secara khusus pada <em>Kurva vigilance decrement dan faktor waktu di layar</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 7A (Karakteristik tugas vigilancia di industri modern), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 7C (Perbedaan reduced vigilance, monotoni, dan mental fatigue); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 6 (SDT) ke strategi rotasi tugas pada Bab 7D; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kinerja rata-rata satu shift 8 jam penuh sehingga penurunan tajam pada jam-jam rawan tertutup oleh skor awal yang tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Perbedaan reduced vigilance, monotoni, dan mental fatigue</h3></summary>

<p><strong>Catatan:</strong> Subbab 7C berfokus pada perbedaan reduced vigilance, monotoni, dan mental fatigue sebagai bagian operasional dari kerangka Bab 7, menghubungkan konsep Bab 7B (Kurva vigilance decrement dan faktor waktu di layar) menuju penerapan pada Bab 7D (Strategi menjaga kewaspadaan: rotasi, umpan balik, dan sinyal buatan).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan strategi pemulihan yang tepat untuk monotoni, penurunan kewaspadaan, dan kelelahan mental sejati.</p>

  <h4>Poin bahasan</h4>
  <p>ISO 10075-1 membedakan ketiga kondisi tersebut secara tegas. Monotoni dan <em>reduced vigilance</em> adalah keadaan mirip kelelahan (<em>fatigue-like states</em>) yang lekas membaik saat jenis tugas atau lingkungan diubah. Sebaliknya, kelelahan mental sejati hanya pulih melalui istirahat atau tidur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Mental fatigue</em>: penurunan efisiensi fungsional sementara akibat intensitas, durasi, dan pola beban mental sebelumnya; pemulihannya menuntut istirahat. <em>Fatigue-like states</em>: cepat hilang ketika aktivitas divariasikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan respons cepat: (1) jika operator mengantuk di tugas monoton tetapi segar begitu pindah ke inspeksi lapangan → tangani dengan rotasi tugas; (2) jika performa tetap buruk di semua jenis tugas → beri waktu istirahat/tidur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan operator layar kendali untuk melakukan pengecekan logsheet keliling selama 15 menit menyegarkan kembali kewaspadaan bila penyebabnya adalah monotoni. Namun pada pekerja kurang tidur berat, rotasi tetap tidak memulihkan akurasi. Latihan: bedakan gejala dan solusi untuk tiga kasus karyawan lesu.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 7C membatasi bahasan secara khusus pada <em>Perbedaan reduced vigilance, monotoni, dan mental fatigue</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 7B (Kurva vigilance decrement dan faktor waktu di layar), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 7D (Strategi menjaga kewaspadaan: rotasi, umpan balik, dan sinyal buatan); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi sistem manajemen kelelahan (FRMS) di Bab 10; rujukan ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran). Sumber: Wickens et al. (2022), ISBN 978-1-032-01173-8, Bab 3 (Vigilance); ISO 10075-1:2017.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengatasi kelelahan akibat kurang tidur kronis hanya dengan mengganti variasi tugas atau menambah hiburan di ruang kerja.</p>

  </details>

  <details>
  <summary><h3>D. Strategi menjaga kewaspadaan: rotasi, umpan balik, dan sinyal buatan</h3></summary>

<p><strong>Catatan:</strong> Subbab 7D berfokus pada strategi menjaga kewaspadaan: rotasi, umpan balik, dan sinyal buatan sebagai bagian operasional dari kerangka Bab 7, menghubungkan konsep Bab 7C (Perbedaan reduced vigilance, monotoni, dan mental fatigue) menuju penerapan pada Bab 7E (Peran suhu, kebisingan, dan pencahayaan terhadap kewaspadaan).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi intervensi desain tugas untuk menahan laju vigilance decrement secara efektif.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga strategi berbasis bukti untuk menjaga kewaspadaan meliputi: (1) rotasi tugas rutin setiap 30–60 menit untuk tugas pengawasan ketat; (2) pemberian umpan balik berkala atas hasil deteksi; (3) peningkatan keterlibatan aktif melalui pemeriksaan berkala terstruktur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Knowledge of Results</em> (KR): umpan balik langsung mengenai apakah sinyal terdeteksi benar atau terlewat. <em>Sinyal uji buatan</em>: sisipan kejadian simulasi jarang untuk menjaga keterlibatan operator (harus dilakukan dengan transparan dan sesuai aturan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang paket penahan vigilance: (1) tetapkan durasi maksimal blok pantau pasif; (2) kombinasikan dengan tugas fisik ringan atau verifikasi lapangan; (3) pastikan pencahayaan dan suhu ruang kendali mendukung kesiagaan tanpa menyebabkan silau.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rotasi dua orang petugas inspeksi setiap 45 menit antara pengamatan layar X-ray dan pemeriksaan fisik mengurangi kelelahan mata sekaligus menjaga laju deteksi tetap tinggi sepanjang shift. Latihan: susun jadwal rotasi 4 jam untuk dua pekerja pemantau kualitas.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 7D membatasi bahasan secara khusus pada <em>Strategi menjaga kewaspadaan: rotasi, umpan balik, dan sinyal buatan</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 7C (Perbedaan reduced vigilance, monotoni, dan mental fatigue), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 7E (Peran suhu, kebisingan, dan pencahayaan terhadap kewaspadaan); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait tata ruang kendali ISO 11064 dan pencahayaan; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8 dan ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan kafein atau teguran lisan sebagai pengganti penjadwalan rotasi tugas dan jeda istirahat yang benar.</p>

  </details>

  <details>
  <summary><h3>E. Peran suhu, kebisingan, dan pencahayaan terhadap kewaspadaan</h3></summary>

<p><strong>Catatan:</strong> Subbab 7E berfokus pada peran suhu, kebisingan, dan pencahayaan terhadap kewaspadaan sebagai bagian operasional dari kerangka Bab 7, menghubungkan konsep Bab 7D (Strategi menjaga kewaspadaan: rotasi, umpan balik, dan sinyal buatan) menuju penerapan pada Bab 8.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi faktor lingkungan fisik dasar yang mempercepat atau menghambat penurunan kewaspadaan di ruang kendali.</p>

  <h4>Poin bahasan</h4>
  <p>Ruangan yang terlalu hangat dan redup mendorong rasa kantuk, sedangkan bising monoton berfrekuensi rendah meningkatkan beban usaha mendengarkan. Lingkungan kerja yang sejuk nyaman dan terang merata membantu menjaga tingkat aktivasi kognitif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Temperatur nyaman ruang kendali</em> umumnya berkisar $20\text{--}24\,^\circ\mathrm{C}$ dengan kelembapan relatif moderat dan kebisingan latar rendah agar komunikasi lisan tetap jernih tanpa menaikkan tekanan suara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan lingkungan singkat: (1) ukur suhu dan kelembapan di titik duduk operator; (2) cek pantulan silau pada layar dari jendela atau lampu plafon; (3) periksa tingkat bising latar agar tidak menyamarkan alarm auditori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menurunkan suhu ruang kendali malam hari dari $26\,^\circ\mathrm{C}$ menjadi $22\,^\circ\mathrm{C}$ serta menghilangkan pantulan lampu pada monitor memangkas keluhan mata lelah dan kantuk operator. Latihan: buat daftar periksa lingkungan 5 butir untuk satu ruang kendali lokal.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 7E membatasi bahasan secara khusus pada <em>Peran suhu, kebisingan, dan pencahayaan terhadap kewaspadaan</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 7D (Strategi menjaga kewaspadaan: rotasi, umpan balik, dan sinyal buatan), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 8; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip lingkungan pusat kendali ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang lampu sangat redup di ruang kendali malam hari hingga menghambat kewaspadaan sirkadian, atau sebaliknya membiarkan silau ekstrem di layar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Alarm Fatigue dan Prinsip Manajemen Alarm (IEC 62682 Pengantar)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas batas kognitif operator dalam menangani alarm serta kerangka siklus hidup manajemen alarm industri tanpa masuk ke pemrograman PLC/SCADA.</p>

  <details>
  <summary><h3>A. Pengertian alarm fatigue dan dampaknya bagi keselamatan proses</h3></summary>

<p><strong>Catatan:</strong> Subbab 8A berfokus pada pengertian alarm fatigue dan dampaknya bagi keselamatan proses sebagai bagian operasional dari kerangka Bab 8, menghubungkan konsep Bab 7 menuju penerapan pada Bab 8B (Ambang laju alarm terkelola menurut IEC 62682 / ISA-18.2).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan alarm sah, peringatan informasional, dan alarm pengganggu (nuisance alarms) serta dampak kognitifnya.</p>

  <h4>Poin bahasan</h4>
  <p><em>Alarm fatigue</em> terjadi ketika operator terpapar terlalu banyak peringatan yang tidak mendesak atau palsu sehingga kepekaan responsnya tumpul. Setiap alarm sejatinya adalah gangguan perhatian yang menuntut diagnosis dan aksi; jika tidak ada aksi yang diperlukan, sinyal itu seharusnya berstatus log atau informasi, bukan alarm.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Alarm</em> (menurut IEC 62682): sarana auditori dan/atau visual untuk memberitahukan operator mengenai malfungsi alat, penyimpangan proses, atau kondisi abnormal yang <em>memerlukan respons</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan setiap alarm: (1) apakah kondisi ini abnormal? (2) apakah ada konsekuensi bila diabaikan? (3) apakah ada tindakan jelas yang dapat dilakukan operator? Jika salah satu dijawab 'tidak', sinyal tersebut bukan alarm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peringatan 'pompa sedang berjalan normal' tidak memerlukan tindakan korektif sehingga harus dihapus dari daftar alarm aktif. Latihan: pilah lima notifikasi di pabrik ke kategori alarm sah, status informasi, atau alarm pengganggu.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 8A membatasi bahasan secara khusus pada <em>Pengertian alarm fatigue dan dampaknya bagi keselamatan proses</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 7, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 8B (Ambang laju alarm terkelola menurut IEC 62682 / ISA-18.2); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan primer IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2), selaras ANSI/ISA-18.2 tentang manajemen sistem alarm industri proses; melengkapi pembahasan efek cry-wolf di Bab 6E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan setiap perubahan sensor sebagai alarm prioritas tinggi dengan alasan 'untuk berjaga-jaga'.</p>

  </details>

  <details>
  <summary><h3>B. Ambang laju alarm terkelola menurut IEC 62682 / ISA-18.2</h3></summary>

<p><strong>Catatan:</strong> Subbab 8B berfokus pada ambang laju alarm terkelola menurut iec 62682 / isa-18.2 sebagai bagian operasional dari kerangka Bab 8, menghubungkan konsep Bab 8A (Pengertian alarm fatigue dan dampaknya bagi keselamatan proses) menuju penerapan pada Bab 8C (Badai alarm (alarm flood) dan penanda gangguan berulang).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah laju alarm di suatu ruang kendali berada pada zona aman, batas maksimum, atau kelebihan beban.</p>

  <h4>Poin bahasan</h4>
  <p>Standar IEC 62682 (selaras ANSI/ISA-18.2) menetapkan tolok ukur kuantitatif batas kemampuan manusia: sekitar 150 alarm per hari (~6 alarm/jam atau ~1 alarm/10 menit) dinilai sangat dapat diterima, sedangkan ~300 alarm per hari (~12 alarm/jam atau ~2 alarm/10 menit) merupakan batas maksimum terkelola.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi KPI laju alarm: $\lambda_{\text{jam}} = N_{\text{alarm}} / T_{\text{jam}}$, dan $\lambda_{\text{10m}} = \lambda_{\text{jam}} / 6$. Nilai rata-rata harian dihitung per posisi kerja operator (bukan digabung seluruh pabrik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penilaian KPI: (1) tarik log jumlah alarm aktif selama minimal satu minggu operasi normal; (2) hitung rata-rata per 24 jam, per jam, dan per 10 menit per operator; (3) bandingkan dengan ambang IEC 62682 untuk menetapkan prioritas rasionalisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: satu operator menerima 480 alarm dalam satu shift 12 jam. Laju alarm adalah $\lambda_{\text{jam}} = 480/12 = 40\,\text{alarm/jam}$, setara $\lambda_{\text{10m}} = 6.67\,\text{alarm/10 menit}$, atau proyeksi harian $\lambda_{\text{24j}} = 960\,\text{alarm/hari}$ — lebih dari tiga kali batas maksimum terkelola (300 alarm/hari). Latihan: hitung berapa persentase pengurangan alarm yang dibutuhkan agar mencapai zona sangat dapat diterima.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 8B membatasi bahasan secara khusus pada <em>Ambang laju alarm terkelola menurut IEC 62682 / ISA-18.2</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 8A (Pengertian alarm fatigue dan dampaknya bagi keselamatan proses), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 8C (Badai alarm (alarm flood) dan penanda gangguan berulang); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan resmi IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2), selaras ANSI/ISA-18.2 tentang manajemen sistem alarm industri proses; tidak membahas pengodean logika alarm di PLC/SCADA.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan jumlah alarm dari lima konsol operator berbeda atau membiarkan angka rata-rata harian menyembunyikan lonjakan alarm badai.</p>

  </details>

  <details>
  <summary><h3>C. Badai alarm (alarm flood) dan penanda gangguan berulang</h3></summary>

<p><strong>Catatan:</strong> Subbab 8C berfokus pada badai alarm (alarm flood) dan penanda gangguan berulang sebagai bagian operasional dari kerangka Bab 8, menghubungkan konsep Bab 8B (Ambang laju alarm terkelola menurut IEC 62682 / ISA-18.2) menuju penerapan pada Bab 8D (Prioritas alarm dan pengodean bentuk-warna yang ergonomis).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kondisi alarm flood serta memahami teknik konseptual penyaringan untuk menjaga fokus operator.</p>

  <h4>Poin bahasan</h4>
  <p><em>Alarm flood</em> terjadi ketika lebih dari 10 alarm masuk dalam rentang 10 menit pada satu posisi operator sehingga membaca dan memprioritaskan pesan menjadi mustahil. Biasanya satu kejadian induk (misalnya gangguan listrik sesaat) memicu puluhan alarm hilir beruntun.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Alarm flood</em>: periode ketika laju alarm melampaui 10 alarm per 10 menit per operator. <em>Chattering alarm</em>: alarm yang berulang kali aktif-mati dalam waktu singkat karena nilai proses berosilasi tepat di sekitar batas ambang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengurangan dampak banjir alarm: (1) identifikasi 10 alarm paling sering muncul (<em>bad actors</em>); (2) atasi <em>chattering</em> lewat perbaikan <em>deadband</em> atau tunda waktu bersama tim otomasi; (3) bedakan alarm penyebab utama dari alarm konsekuensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam 10 menit setelah pompa umpan trip, muncul 14 alarm berturut-turut sehingga melebihi ambang 10 alarm/10 menit. Pengelompokan prioritas membuat operator langsung melihat penyebab induk. Latihan: usulkan langkah penelaahan untuk 10 alarm teratas pada catatan mingguan ruang kendali.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 8C membatasi bahasan secara khusus pada <em>Badai alarm (alarm flood) dan penanda gangguan berulang</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 8B (Ambang laju alarm terkelola menurut IEC 62682 / ISA-18.2), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 8D (Prioritas alarm dan pengodean bentuk-warna yang ergonomis); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan konsep overload (Bab 1E) dan IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2), selaras ANSI/ISA-18.2 tentang manajemen sistem alarm industri proses.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan operator mampu membaca daftar panjang alarm gulir (<em>scrolling list</em>) saat badai alarm berlangsung.</p>

  </details>

  <details>
  <summary><h3>D. Prioritas alarm dan pengodean bentuk-warna yang ergonomis</h3></summary>

<p><strong>Catatan:</strong> Subbab 8D berfokus pada prioritas alarm dan pengodean bentuk-warna yang ergonomis sebagai bagian operasional dari kerangka Bab 8, menghubungkan konsep Bab 8C (Badai alarm (alarm flood) dan penanda gangguan berulang) menuju penerapan pada Bab 8E (Sepuluh tahap siklus hidup manajemen alarm secara ringkas).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pembagian prioritas alarm yang proporsional serta tidak hanya bergantung pada warna.</p>

  <h4>Poin bahasan</h4>
  <p>Jika seluruh alarm berstatus 'Kritis' dan berwarna merah, tidak ada lagi petunjuk mana yang harus ditangani lebih dulu. IEC 62682 menganjurkan distribusi prioritas wajar (sekitar 80% rendah, 15% sedang, 5% tinggi) dan penggunaan pengodean ganda (warna, bentuk ikon, teks, dan bunyi berbeda).</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Redundant coding</em>: penyampaian arti prioritas melalui minimal dua ciri fisik sekaligus (misalnya warna + bentuk geometri + pola nada) untuk membantu operator dengan keterbatasan penglihatan warna dan mencegah salah tafsir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi skema prioritas: (1) hitung proporsi distribusi prioritas alarm aktif; (2) periksa apakah prioritas ditentukan dari <em>konsekuensi</em> dan <em>waktu tersedia untuk bertindak</em>; (3) pastikan alarm tertinggi memakai bunyi dan simbol yang sangat khas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alarm darurat kebocoran gas diberi warna merah dengan segitiga dan bunyi terputus cepat, sedangkan alarm pengingat pemeliharaan berwarna biru-abu dengan kotak dan bunyi lembut singkat. Latihan: tinjau ulang apakah satu alarm yang waktunya masih 4 jam layak berstatus prioritas tinggi.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 8D membatasi bahasan secara khusus pada <em>Prioritas alarm dan pengodean bentuk-warna yang ergonomis</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 8C (Badai alarm (alarm flood) dan penanda gangguan berulang), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 8E (Sepuluh tahap siklus hidup manajemen alarm secara ringkas); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan ergonomi antarmuka HMI pada Bab 11; rujukan IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2), selaras ANSI/ISA-18.2 tentang manajemen sistem alarm industri proses dan ISO 9241-110:2020 (7 prinsip interaksi ergonomi manusia-sistem).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai warna merah untuk alarm minor maupun indikator mati-hidup rutin sehingga makna urgensi bahaya memudar.</p>

  </details>

  <details>
  <summary><h3>E. Sepuluh tahap siklus hidup manajemen alarm secara ringkas</h3></summary>

<p><strong>Catatan:</strong> Subbab 8E berfokus pada sepuluh tahap siklus hidup manajemen alarm secara ringkas sebagai bagian operasional dari kerangka Bab 8, menghubungkan konsep Bab 8D (Prioritas alarm dan pengodean bentuk-warna yang ergonomis) menuju penerapan pada Bab 9.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alur filosofi, identifikasi, rasionalisasi, pemantauan, hingga audit dalam siklus hidup manajemen alarm.</p>

  <h4>Poin bahasan</h4>
  <p>IEC 62682 menyusun sepuluh tahap manajemen alarm mulai dari <em>Philosophy</em>, <em>Identification</em>, <em>Rationalization</em>, <em>Detailed Design</em>, <em>Implementation</em>, <em>Operation</em>, <em>Maintenance</em>, <em>Monitoring &amp; Assessment</em>, <em>Management of Change</em>, hingga <em>Audit</em>. Keterlibatan tim K3 dan operator sangat krusial pada tahap filosofi dan rasionalisasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Rasionalisasi alarm</em>: proses meninjau setiap usulan alarm untuk menetapkan penyebab, konsekuensi, waktu respons, tindakan operator, dan prioritasnya dalam dokumen <em>Master Alarm Database</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kolaborasi K3–Operasi–Otomasi: (1) sepakati dokumen filosofi alarm; (2) lakukan rasionalisasi bersama operator senior; (3) pantau KPI bulanan; (4) kendalikan penambahan alarm baru melalui prosedur <em>Management of Change</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat proyek penambahan tangki baru selesai, tim mencegah munculnya 60 alarm duplikat dengan menjalankan rasionalisasi sebelum komisioning. Latihan: jelaskan dua peran utama operator ruang kendali pada tahap rasionalisasi.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 8E membatasi bahasan secara khusus pada <em>Sepuluh tahap siklus hidup manajemen alarm secara ringkas</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 8D (Prioritas alarm dan pengodean bentuk-warna yang ergonomis), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 9; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan primer IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2), selaras ANSI/ISA-18.2 tentang manajemen sistem alarm industri proses; tidak membahas detail teknis perangkat lunak konfigurasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan siapa saja menambah alarm baru di ruang kendali tanpa tinjauan dampak beban kognitif maupun pencatatan alasan perubahan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Ritme Sirkadian, Utang Tidur, dan Fisiologi Fatigue</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan dasar biologis rasa kantuk, bagaimana utang tidur menumpuk pada pekerja shift, dan dampaknya terhadap akurasi kognitif.</p>

  <details>
  <summary><h3>A. Ritme sirkadian dan jendela kerentanan malam hari</h3></summary>

<p><strong>Catatan:</strong> Subbab 9A berfokus pada ritme sirkadian dan jendela kerentanan malam hari sebagai bagian operasional dari kerangka Bab 9, menghubungkan konsep Bab 8 menuju penerapan pada Bab 9B (Model Dua Proses pengaturan kantuk (Proses S dan Proses C)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi jam-jam paling rentan terhadap penurunan performa akibat irama biologis manusia.</p>

  <h4>Poin bahasan</h4>
  <p>Tubuh manusia dikendalikan oleh jam biologis harian (~24 jam) yang mengatur suhu tubuh inti, hormon melatonin, dan tingkat kesiagaan. Titik terendah kesiagaan (<em>circadian nadir</em>) umumnya terjadi antara pukul 02.00 hingga 06.00 dini hari, disertai penurunan ringan kedua pada awal sore (sekitar 13.00–15.00).</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Ritme sirkadian</em>: siklus fisiologis dan perilaku berulang dalam periode sekitar 24 jam. <em>WOCL</em> (<em>Window of Circadian Low</em>): rentang waktu dini hari (sekitar 02.00–06.00) ketika laju reaksi paling lambat dan risiko kantuk tertinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan risiko berbasis jam kerja: (1) tandai seluruh tugas kritis keselamatan yang dijadwalkan di rentang WOCL; (2) hindari penjadwalan pekerjaan presisi tinggi yang tidak mendesak pada dini hari; (3) terapkan pengawasan ganda untuk tugas wajib pada WOCL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemeliharaan penggantian katup berisiko tinggi yang seharusnya bisa dilakukan pukul 09.00 dipaksakan pukul 03.00 pagi untuk menghemat waktu henti. Risiko salah pasang meningkat tajam. Latihan: identifikasi tiga tugas berisiko tinggi di fasilitas kerja yang berlangsung dalam WOCL.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 9A membatasi bahasan secara khusus pada <em>Ritme sirkadian dan jendela kerentanan malam hari</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 8, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 9B (Model Dua Proses pengaturan kantuk (Proses S dan Proses C)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar biologis bagi perancangan rotasi shift di Bab 10; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kemampuan kognitif pekerja pada pukul 03.00 pagi sama baiknya dengan pukul 10.00 siang asal ruang kerja cukup terang.</p>

  </details>

  <details>
  <summary><h3>B. Model Dua Proses pengaturan kantuk (Proses S dan Proses C)</h3></summary>

<p><strong>Catatan:</strong> Subbab 9B berfokus pada model dua proses pengaturan kantuk (proses s dan proses c) sebagai bagian operasional dari kerangka Bab 9, menghubungkan konsep Bab 9A (Ritme sirkadian dan jendela kerentanan malam hari) menuju penerapan pada Bab 9C (Akumulasi utang tidur dan penurunan kinerja kumulatif).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan interaksi antara dorongan tidur homeostatik dan dorongan kesiagaan sirkadian.</p>

  <h4>Poin bahasan</h4>
  <p>Tingkat kantuk ditentukan oleh dua mekanisme: Proses S (tekanan tidur homeostatik yang terus menumpuk selama seseorang terjaga dan berkurang saat tidur) dan Proses C (gelombang irama sirkadian harian). Ketika seseorang terjaga lama dan memasuki WOCL, kedua proses mendorong rasa kantuk ke puncak tertinggi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Proses S</em>: tekanan tidur yang meningkat sebagai fungsi durasi terjaga $t_{\text{awake}}$. <em>Proses C</em>: dorongan kesiagaan ritmis berbasis jam biologis harian. <em>Sleep inertia</em>: rasa limbung kognitif sesaat selama 15–30 menit segera setelah bangun dari tidur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan model untuk mengevaluasi jadwal: (1) periksa total jam terjaga sebelum akhir shift; (2) periksa apakah akhir shift jatuh tepat di WOCL; (3) beri waktu pemulihan sebelum pekerja mengemudi pulang atau mengambil keputusan kritis setelah tidur singkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator yang bangun pukul 06.00 pagi lalu bekerja lembur hingga pukul 04.00 dini hari sudah terjaga 22 jam (Proses S tinggi) tepat pada WOCL (Proses C rendah), menghasilkan penurunan kinerja drastis. Latihan: bandingkan risiko kantuk antara shift malam pertama dan shift pagi yang dimulai pukul 05.00.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 9B membatasi bahasan secara khusus pada <em>Model Dua Proses pengaturan kantuk (Proses S dan Proses C)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 9A (Ritme sirkadian dan jendela kerentanan malam hari), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 9C (Akumulasi utang tidur dan penurunan kinerja kumulatif); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menyambung Bab 9A dan menjadi landasan penjadwalan aman di Bab 10. Rujukan primer: ISO 10075-1:2017 (kelelahan mental); Wickens et al. (2022), Bab 11 (stres dan tidur); prinsip model dua proses Borbély (1982).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan operator langsung mengoperasikan alat berbahaya dalam beberapa menit setelah terbangun dari tidur siang singkat tanpa memperhitungkan <em>sleep inertia</em>.</p>

  </details>

  <details>
  <summary><h3>C. Akumulasi utang tidur dan penurunan kinerja kumulatif</h3></summary>

<p><strong>Catatan:</strong> Subbab 9C berfokus pada akumulasi utang tidur dan penurunan kinerja kumulatif sebagai bagian operasional dari kerangka Bab 9, menghubungkan konsep Bab 9B (Model Dua Proses pengaturan kantuk (Proses S dan Proses C)) menuju penerapan pada Bab 9D (Gejala kognitif kelelahan: microsleep, tunnel vision, dan pengambilan risiko).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung akumulasi utang tidur (sleep debt) sederhana pada rangkaian shift malam berurutan.</p>

  <h4>Poin bahasan</h4>
  <p>Tidur siang hari setelah shift malam rata-rata lebih pendek dan lebih terputus karena paparan cahaya, kebisingan rumah tangga, dan dorongan bangun sirkadian. Kekurangan 2–3 jam tidur per hari yang berulang beberapa hari berturut-turut menumpuk menjadi utang tidur signifikan meski pekerja tidak selalu merasa seberat itu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Utang tidur kumulatif</em>: $D_n = \sum_{i=1}^{n} \max(0, T_{\text{butuh}} - T_{\text{tidur}, i})$, dengan kebutuhan tidur dewasa umumnya berkisar 7–8 jam per hari (dalam contoh teknis digunakan acuan 8 jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) tentukan kebutuhan tidur acuan individu; (2) catat rata-rata tidur bersih harian selama satu rangkaian shift; (3) jumlahkan selisih harian; (4) rencanakan minimal dua malam tidur pemulihan penuh berturut-turut setelah rangkaian shift malam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: seorang pekerja membutuhkan 8,0 jam tidur per hari tetapi hanya memperoleh 5,5 jam selama 5 shift malam berturut-turut. Defisit harian adalah 2.5 jam, sehingga total utang tidur mencapai $D_5 = 5 \times 2.5 = 12.5\,\text{jam}$ — lebih dari satu malam penuh kehilangan tidur. Latihan: hitung utang tidur jika durasi tidur meningkat menjadi 6,5 jam per hari selama 4 hari.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 9C membatasi bahasan secara khusus pada <em>Akumulasi utang tidur dan penurunan kinerja kumulatif</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 9B (Model Dua Proses pengaturan kantuk (Proses S dan Proses C)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 9D (Gejala kognitif kelelahan: microsleep, tunnel vision, dan pengambilan risiko); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan batasan jumlah shift malam berurutan pada Bab 10; rujukan ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran). Sumber: ISO 10075-1:2017 (kelelahan mental); Wickens et al. (2022), Bab 11 (stres dan tidur); prinsip model dua proses Borbély (1982).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu kali tidur panjang selama 9 jam sudah cukup melunasi utang tidur yang menumpuk selama seminggu penuh.</p>

  </details>

  <details>
  <summary><h3>D. Gejala kognitif kelelahan: microsleep, tunnel vision, dan pengambilan risiko</h3></summary>

<p><strong>Catatan:</strong> Subbab 9D berfokus pada gejala kognitif kelelahan: microsleep, tunnel vision, dan pengambilan risiko sebagai bagian operasional dari kerangka Bab 9, menghubungkan konsep Bab 9C (Akumulasi utang tidur dan penurunan kinerja kumulatif) menuju penerapan pada Bab 9E (Pengaruh faktor non-kerja: perjalanan pulang-pergi dan kualitas lingkungan tidur).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tanda dini kelelahan kognitif pada diri sendiri maupun rekan kerja sebelum insiden terjadi.</p>

  <h4>Poin bahasan</h4>
  <p>Kelelahan berat memicu <em>microsleep</em> (jeda tidur tidak disadari selama beberapa detik), penyempitan perhatian (<em>tunnel vision</em>), kelambatan respons, kesulitan mengingat detail terbaru, serta meningkatnya kecenderungan mengambil jalan pintas untuk cepat selesai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Microsleep</em>: episode hilang kesadaran singkat selama 0,5 hingga beberapa detik ketika mata mungkin tetap tampak terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist observasi rekan kerja: (1) sering menguap, menggosok mata, atau kepala terangguk; (2) berulang kali melewatkan peringatan ringan atau mengulang pembacaan angka yang sama; (3) menjadi mudah tersinggung atau tergesa-gesa tanpa alasan jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator mengemudi forklift di area gudang tidak menyadari pejalan kaki di sisi samping selama 3 detik (<em>microsleep</em> + <em>tunnel vision</em>). Latihan: buat tiga langkah tindakan aman bila rekan kerja menunjukkan gejala kelelahan berat di tengah shift malam.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 9D membatasi bahasan secara khusus pada <em>Gejala kognitif kelelahan: microsleep, tunnel vision, dan pengambilan risiko</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 9C (Akumulasi utang tidur dan penurunan kinerja kumulatif), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 9E (Pengaruh faktor non-kerja: perjalanan pulang-pergi dan kualitas lingkungan tidur); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Mendukung intervensi pengawasan silang dan sistem pelaporan FRMS pada Bab 10. Rujukan primer: ISO 10075-1:2017 (kelelahan mental); Wickens et al. (2022), Bab 11 (stres dan tidur); prinsip model dua proses Borbély (1982).</p>

  <h4>Kesalahan umum</h4>
  <p>Memercayai klaim subjektif pekerja yang lelah bahwa ia 'masih kuat', karena kelelahan justru merusak kemampuan menilai kinerja diri sendiri.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh faktor non-kerja: perjalanan pulang-pergi dan kualitas lingkungan tidur</h3></summary>

<p><strong>Catatan:</strong> Subbab 9E berfokus pada pengaruh faktor non-kerja: perjalanan pulang-pergi dan kualitas lingkungan tidur sebagai bagian operasional dari kerangka Bab 9, menghubungkan konsep Bab 9D (Gejala kognitif kelelahan: microsleep, tunnel vision, dan pengambilan risiko) menuju penerapan pada Bab 10.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan waktu perjalanan pulang-pergi (commute) dan kondisi tempat istirahat ke dalam analisis beban kelelahan.</p>

  <h4>Poin bahasan</h4>
  <p>Kelelahan tidak berhenti atau dimulai di gerbang pabrik. Waktu perjalanan pulang-pergi yang panjang mengurangi peluang tidur efektif dan menambah risiko kecelakaan lalu lintas pasca-shift malam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Sleep opportunity</em>: selang waktu bebas yang benar-benar tersedia untuk tidur setelah dikurangi durasi shift, perjalanan pulang-pergi, makan, dan keperluan rumah tangga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung peluang tidur bersih: $T_{\text{peluang}} = 24 - T_{\text{shift}} - T_{\text{perjalanan}} - T_{\text{pribadi}}$. Jika shift 12 jam disertai perjalanan total 3 jam dan aktivitas pribadi 2 jam, peluang tidur maksimal tinggal 7 jam (sering kali tidur nyata jauh di bawah itu).</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: shift malam 12 jam terlihat hanya menyisakan 12 jam libur, namun setelah dikurangi perjalanan 2 jam dan rutinitas pribadi 2,5 jam, waktu tidur ideal sulit tercapai. Latihan: hitung $T_{\text{peluang}}$ untuk jadwal shift 8 jam vs 12 jam dengan jarak tempuh masing-masing. Perhitungan eksplisit peluang tidur: $T_{\text{peluang}} = 24 - 12 - 2 - 2{,}5 = 7{,}5\,\text{jam}$, sehingga terhadap target tidur 8,0 jam sudah terjadi defisit minimal 0,5 jam per hari bahkan sebelum memperhitungkan latensi tidur.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 9E membatasi bahasan secara khusus pada <em>Pengaruh faktor non-kerja: perjalanan pulang-pergi dan kualitas lingkungan tidur</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 9D (Gejala kognitif kelelahan: microsleep, tunnel vision, dan pengambilan risiko), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 10; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menyambung Bab 10 mengenai desain jadwal dan pengendalian risiko perjalanan pekerja shift. Rujukan primer: ISO 10075-1:2017 (kelelahan mental); Wickens et al. (2022), Bab 11 (stres dan tidur); prinsip model dua proses Borbély (1982).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung masa istirahat antar-shift hanya dari jam keluar sampai jam masuk pabrik tanpa memperhitungkan waktu perjalanan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Rotasi Shift dan Manajemen Fatigue (FRMS Pengantar)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas prinsip ergonomis penjadwalan shift serta pengantar Sistem Manajemen Risiko Kelelahan (FRMS) sebagai pendekatan berlapis berbasis risiko.</p>

  <details>
  <summary><h3>A. Prinsip arah rotasi maju (forward rotation)</h3></summary>

<p><strong>Catatan:</strong> Subbab 10A berfokus pada prinsip arah rotasi maju (forward rotation) sebagai bagian operasional dari kerangka Bab 10, menghubungkan konsep Bab 9 menuju penerapan pada Bab 10B (Perbandingan rotasi cepat vs rotasi lambat dan shift 8 vs 12 jam).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan rotasi maju (Pagi–Sore–Malam) dibandingkan rotasi mundur (Malam–Sore–Pagi) bagi jam biologis.</p>

  <h4>Poin bahasan</h4>
  <p>Jam biologis internal manusia cenderung sedikit lebih panjang dari 24 jam sehingga tubuh lebih mudah menunda waktu tidur (rotasi maju) daripada memajukan waktu tidur (rotasi mundur). Rotasi maju juga umumnya memberi selang istirahat antar-pergantian shift lebih panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Forward rotation</em> (rotasi searah jarum jam): Pagi → Sore → Malam → Libur. <em>Backward rotation</em>: Malam → Sore → Pagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi jadwal rotasi: (1) periksa urutan transisi shift; (2) hindari transisi cepat (<em>quick return</em>) kurang dari 11 jam antar-shift; (3) utamakan rotasi maju bila sistem kerja memakai pergantian mingguan atau cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pekerja berpindah dari Sore (15.00–23.00) ke Pagi (07.00–15.00) hanya memiliki jeda 8 jam di luar pabrik (<em>quick return</em>), memangkas waktu tidur menjadi kurang dari 5 jam. Latihan: ubah satu jadwal rotasi mundur menjadi rotasi maju dan hitung selisih jeda antar-shift.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 10A membatasi bahasan secara khusus pada <em>Prinsip arah rotasi maju (forward rotation)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 9, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 10B (Perbandingan rotasi cepat vs rotasi lambat dan shift 8 vs 12 jam); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti fisiologi ritme sirkadian di Bab 9; rujukan ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran). Sumber: ISO/FDIS 10075-2; ISO 10075-1:2017; prinsip Fatigue Risk Management System (FRMS) industri dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan perubahan mendadak dari shift malam ke shift pagi hanya karena kebutuhan pengisian absen sementara tanpa jeda istirahat cukup.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan rotasi cepat vs rotasi lambat dan shift 8 vs 12 jam</h3></summary>

<p><strong>Catatan:</strong> Subbab 10B berfokus pada perbandingan rotasi cepat vs rotasi lambat dan shift 8 vs 12 jam sebagai bagian operasional dari kerangka Bab 10, menghubungkan konsep Bab 10A (Prinsip arah rotasi maju (forward rotation)) menuju penerapan pada Bab 10C (Serah terima shift (shift handover) yang aman dari galat kognitif).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang kelebihan dan risiko sistem shift 8 jam dibanding 12 jam serta kecepatan pergantian blok malam.</p>

  <h4>Poin bahasan</h4>
  <p>Shift 12 jam memberikan lebih banyak hari libur berturut-turut sehingga disukai pekerja, tetapi menurunkan kewaspadaan pada 2–3 jam terakhir dan mempersempit peluang tidur harian. Rotasi cepat (2–3 malam berturut-turut) mencegah penumpukan utang tidur berat dibanding blok 7 malam penuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Shift 12 jam</em>: 2 shift per hari, beban harian panjang, waktu pemulihan harian ketat. <em>Shift 8 jam</em>: 3 shift per hari, beban harian lebih pendek namun jumlah hari kerja lebih banyak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pemilihan jadwal: (1) nilai tingkat beban kognitif/fisik dan risiko keselamatan proses; (2) pada tugas beban mental tinggi, batasi jumlah malam berturut-turut dan jadwal lembur; (3) sediakan jeda makan/istirahat lebih panjang pada shift 12 jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang kendali kilang yang memakai shift 12 jam dengan 2 malam lalu 3 hari libur menjaga utang tidur jauh lebih rendah daripada pola 6 malam berturut-turut. Latihan: susun tabel kelebihan-kekurangan jadwal 8 jam dan 12 jam untuk lini manufaktur presisi.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 10B membatasi bahasan secara khusus pada <em>Perbandingan rotasi cepat vs rotasi lambat dan shift 8 vs 12 jam</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 10A (Prinsip arah rotasi maju (forward rotation)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 10C (Serah terima shift (shift handover) yang aman dari galat kognitif); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip perancangan kondisi kerja ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran) dan perhitungan utang tidur Bab 9C. Sumber: ISO/FDIS 10075-2; ISO 10075-1:2017; prinsip Fatigue Risk Management System (FRMS) industri dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan shift 12 jam pada pekerjaan inspeksi visual monoton tanpa menambah jadwal rotasi tugas maupun pengawasan malam hari.</p>

  </details>

  <details>
  <summary><h3>C. Serah terima shift (shift handover) yang aman dari galat kognitif</h3></summary>

<p><strong>Catatan:</strong> Subbab 10C berfokus pada serah terima shift (shift handover) yang aman dari galat kognitif sebagai bagian operasional dari kerangka Bab 10, menghubungkan konsep Bab 10B (Perbandingan rotasi cepat vs rotasi lambat dan shift 8 vs 12 jam) menuju penerapan pada Bab 10D (Kerangka dasar FRMS: pendekatan berlapis berbasis risiko).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol serah terima shift terstruktur agar informasi kritis tidak hilang di antara dua tim.</p>

  <h4>Poin bahasan</h4>
  <p>Banyak insiden industri bermula dari miskomunikasi saat pergantian shift ketika tim keluar sedang lelah dan tim masuk belum memiliki kesadaran situasional penuh. Serah terima harus menggabungkan komunikasi tatap muka dua arah dan catatan tertulis baku.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Shift handover</em>: proses pengalihan wewenang, status proses, gangguan aktif, dan pekerjaan tertunda dari operator lama ke operator baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur serah terima 4 langkah: (1) rangkum status operasi normal/abnormal secara terstruktur (mis. metode <em>SBAR</em>: <em>Situation, Background, Assessment, Recommendation</em>); (2) soroti alarm yang ditahan atau peralatan sedang diperbaiki; (3) berikan kesempatan tim masuk bertanya balik (<em>read-back</em>); (4) tandatangani ringkasan serah terima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim malam tidak mencatat bahwa satu katup pengaman sedang di-bypass untuk pemeliharaan; tim pagi langsung menaikkan tekanan sistem. Penggunaan formulir handover wajib mencegah celaka ini. Latihan: buat kerangka catatan handover 5 poin untuk satu stasiun utilitas.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 10C membatasi bahasan secara khusus pada <em>Serah terima shift (shift handover) yang aman dari galat kognitif</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 10B (Perbandingan rotasi cepat vs rotasi lambat dan shift 8 vs 12 jam), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 10D (Kerangka dasar FRMS: pendekatan berlapis berbasis risiko); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menyambung kesadaran situasional (Bab 2E) dan pencegahan kondisi laten (Bab 5A). Rujukan primer: ISO/FDIS 10075-2; ISO 10075-1:2017; prinsip Fatigue Risk Management System (FRMS) industri dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan obrolan cepat sambil berjalan keluar gerbang atau sekadar membiarkan catatan tempel tak bertanggal di monitor.</p>

  </details>

  <details>
  <summary><h3>D. Kerangka dasar FRMS: pendekatan berlapis berbasis risiko</h3></summary>

<p><strong>Catatan:</strong> Subbab 10D berfokus pada kerangka dasar frms: pendekatan berlapis berbasis risiko sebagai bagian operasional dari kerangka Bab 10, menghubungkan konsep Bab 10C (Serah terima shift (shift handover) yang aman dari galat kognitif) menuju penerapan pada Bab 10E (Higiene tidur praktis dan strategi tidur singkat terkendali (power nap)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan empat lapis pertahanan utama dalam Sistem Manajemen Risiko Kelelahan (FRMS).</p>

  <h4>Poin bahasan</h4>
  <p><em>Fatigue Risk Management System</em> (FRMS) tidak berhenti pada pembatasan jam kerja (pendekatan preskriptif), tetapi melapisinya dengan pemantauan peluang tidur nyata, pengawasan gejala kelelahan, kontrol tugas lapangan, dan pelaporan kejadian akibat kelelahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>FRMS</em>: pendekatan manajemen berbasis data untuk memantau dan memitigasi risiko keselamatan terkait kelelahan secara berkelanjutan. Lapis 1: jadwal memberi peluang tidur cukup; Lapis 2: pekerja benar-benar mendapat tidur memadai; Lapis 3: deteksi gejala saat bertugas; Lapis 4: investigasi insiden terkait kelelahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Implementasi bertahap: (1) tetapkan kebijakan bersama pekerja dan manajemen; (2) pantau jam lembur, jadwal shift malam, dan laporan kelelahan; (3) sediakan ruang istirahat tenang dan transportasi aman pasca-shift malam bila perlu; (4) evaluasi tren secara berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika pekerja gagal mencapai tidur cukup akibat urusan keluarga darurat (Lapis 2 bocor), kebijakan <em>fit-for-duty</em> memperbolehkannya melapor tanpa takut sanksi untuk dialihkan ke tugas non-kritis (Lapis 3 menahan risiko). Latihan: petakan satu program perusahaan Anda ke empat lapis FRMS.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 10D membatasi bahasan secara khusus pada <em>Kerangka dasar FRMS: pendekatan berlapis berbasis risiko</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 10C (Serah terima shift (shift handover) yang aman dari galat kognitif), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 10E (Higiene tidur praktis dan strategi tidur singkat terkendali (power nap)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Melengkapi prinsip pertahanan berlapis (Bab 5E) dan fisiologi tidur (Bab 9). Rujukan primer: ISO/FDIS 10075-2; ISO 10075-1:2017; prinsip Fatigue Risk Management System (FRMS) industri dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka FRMS cukup berupa peraturan tertulis batas lembur maksimal tanpa memeriksa apakah pekerja benar-benar sempat tidur dan aman melapor.</p>

  </details>

  <details>
  <summary><h3>E. Higiene tidur praktis dan strategi tidur singkat terkendali (power nap)</h3></summary>

<p><strong>Catatan:</strong> Subbab 10E berfokus pada higiene tidur praktis dan strategi tidur singkat terkendali (power nap) sebagai bagian operasional dari kerangka Bab 10, menghubungkan konsep Bab 10D (Kerangka dasar FRMS: pendekatan berlapis berbasis risiko) menuju penerapan pada Bab 10F (Pengendalian risiko lembur mendadak dan indeks kelelahan jadwal).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum panduan praktis pendukung kualitas tidur bagi pekerja shift dan batasan tidur singkat saat istirahat.</p>

  <h4>Poin bahasan</h4>
  <p>Tidur siang hari dapat diperbaiki kualitasnya melalui ruang gelap (tirai penutup cahaya), suhu sejuk, peredam bising, serta pembatasan kafein 4–6 jam sebelum waktu tidur. Tidur singkat terencana 15–20 menit pada jam istirahat shift malam membantu menekan rasa kantuk tanpa memicu <em>sleep inertia</em> berat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Power nap</em>: tidur singkat 15–20 menit pada jam istirahat resmi di tempat yang aman dan tenang, diikuti jeda sadar singkat sebelum kembali ke tugas kritis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan praktis pekerja shift: (1) redupkan cahaya layar ponsel menjelang tidur siang; (2) pakai penutup mata atau penutup telinga bila lingkungan bising; (3) hindari makan berat tepat sebelum tidur; (4) bila tersedia fasilitas <em>nap</em> resmi, pasang alarm pengingat dan beri jeda bangun minimal 10–15 menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pekerja yang tidur siang 20 menit pada pukul 02.30 saat jeda resmi menunjukkan penurunan kesalahan deteksi selama sisa shift dibanding rekan tanpa jeda. Latihan: susun satu kartu panduan higiene tidur ringkas untuk pekerja shift malam baru.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 10E membatasi bahasan secara khusus pada <em>Higiene tidur praktis dan strategi tidur singkat terkendali (power nap)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 10D (Kerangka dasar FRMS: pendekatan berlapis berbasis risiko), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 10F (Pengendalian risiko lembur mendadak dan indeks kelelahan jadwal); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menyambung Bab 9B mengenai <em>sleep inertia</em> dan Bab 10D (FRMS). Rujukan primer: ISO/FDIS 10075-2; ISO 10075-1:2017; prinsip Fatigue Risk Management System (FRMS) industri dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidur lebih dari 45–60 menit pada jeda shift malam sehingga terjaga dalam keadaan grogi berat (<em>sleep inertia</em>) tepat saat menangani alarm penting.</p>

  </details>

  <details>
  <summary><h3>F. Pengendalian risiko lembur mendadak dan indeks kelelahan jadwal</h3></summary>

<p><strong>Catatan:</strong> Subbab 10F berfokus pada pengendalian risiko lembur mendadak dan indeks kelelahan jadwal sebagai bagian operasional dari kerangka Bab 10, menghubungkan konsep Bab 10E (Higiene tidur praktis dan strategi tidur singkat terkendali (power nap)) menuju penerapan pada Bab 11.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai titik rawan kelelahan dalam jadwal menggunakan kriteria jumlah jam beruntun, lembur, dan selang istirahat.</p>

  <h4>Poin bahasan</h4>
  <p>Jadwal yang terlihat sehat di atas kertas sering runtuh akibat lembur mendadak untuk menutup kekosongan staf. Memantau metrik jadwal secara rutin mencegah kelelahan terakumulasi diam-diam pada sekelompok kecil pekerja yang sering diminta lembur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator pemantauan jadwal sederhana: (1) jumlah hari kerja berturut-turut tanpa libur; (2) frekuensi jam kerja &gt; 60 jam/minggu; (3) jumlah transisi istirahat &lt; 11 jam; (4) persentase lembur di malam hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi bulanan: (1) tarik rekap jam kerja riil (bukan hanya jadwal rencana); (2) soroti pekerja yang melampaui ambang batas peringatan; (3) jadwalkan pemulihan tambahan atau tambah staf cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang teknisi senior selalu dipanggil setiap akhir pekan untuk mengatasi gangguan mesin sehingga bekerja 14 hari berturut-turut. Penjadwalan rotasi piket meratakan beban ke empat teknisi. Latihan: evaluasi satu contoh rekap jam kerja dua minggu untuk menemukan tiga titik rawan.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 10F membatasi bahasan secara khusus pada <em>Pengendalian risiko lembur mendadak dan indeks kelelahan jadwal</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 10E (Higiene tidur praktis dan strategi tidur singkat terkendali (power nap)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 11; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menutup Bab 10 dan merangkum penerapan FRMS tingkat pengantar. Rujukan primer: ISO/FDIS 10075-2; ISO 10075-1:2017; prinsip Fatigue Risk Management System (FRMS) industri dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengaudit jadwal kerja rencana tanpa membandingkannya dengan jam kerja aktual setelah ditambah lembur darurat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Ergonomi Antarmuka HMI (Prinsip Kognitif Pengantar)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas prinsip penyajian informasi dan interaksi manusia-sistem agar operator cepat memahami status proses tanpa tersesat dalam layar yang rumit.</p>

  <details>
  <summary><h3>A. Tujuh prinsip interaksi ISO 9241-110:2020</h3></summary>

<p><strong>Catatan:</strong> Subbab 11A berfokus pada tujuh prinsip interaksi iso 9241-110:2020 sebagai bagian operasional dari kerangka Bab 11, menghubungkan konsep Bab 10 menuju penerapan pada Bab 11B (Hierarki informasi dan desain HMI berkinerja tinggi (gambaran umum)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kemudahan dan kejelasan antarmuka operator menggunakan tujuh prinsip interaksi ergonomi standar.</p>

  <h4>Poin bahasan</h4>
  <p>ISO 9241-110:2020 merumuskan tujuh prinsip interaksi: kesesuaian dengan tugas, deskriptif diri (<em>self-descriptiveness</em>), kesesuaian dengan harapan pengguna, kemudahan dipelajari, keterkendalian (menggabungkan individualisasi), ketahanan terhadap kesalahan penggunaan (<em>use error robustness</em>), dan keterlibatan pengguna.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Self-descriptiveness</em>: layar langsung memberi tahu apa fungsi suatu kontrol dan status sistem saat ini tanpa harus membuka buku manual. <em>Use error robustness</em>: sistem mencegah atau memudahkan pemulihan dari kesalahan input.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi cepat satu layar HMI: (1) apakah istilah dan satuan langsung dipahami tanpa menebak? (2) apakah langkah rutin selesai dalam klik minimal? (3) apakah kesalahan ketik nilai batas otomatis ditolak dengan pesan jelas?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kolom masukan suhu yang langsung menampilkan rentang sah (mis. 50–120 °C) dan meminta konfirmasi bila operator mengetik 150 menerapkan prinsip ketahanan terhadap kesalahan. Latihan: nilai satu layar mesin di pabrik menggunakan minimal empat prinsip ISO 9241-110.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 11A membatasi bahasan secara khusus pada <em>Tujuh prinsip interaksi ISO 9241-110:2020</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 10, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 11B (Hierarki informasi dan desain HMI berkinerja tinggi (gambaran umum)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan resmi ISO 9241-110:2020 (7 prinsip interaksi ergonomi manusia-sistem); tidak membahas detail pengodean maupun desain teknis grafis SCADA. Sumber: ISO 9241-110:2020 (7 prinsip interaksi); ISO 11064-4:2013 (pusat kendali); IEC 62682:2022.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap layar yang penuh efek visual menarik otomatis baik secara ergonomis meski menyembunyikan informasi tugas penting.</p>

  </details>

  <details>
  <summary><h3>B. Hierarki informasi dan desain HMI berkinerja tinggi (gambaran umum)</h3></summary>

<p><strong>Catatan:</strong> Subbab 11B berfokus pada hierarki informasi dan desain hmi berkinerja tinggi (gambaran umum) sebagai bagian operasional dari kerangka Bab 11, menghubungkan konsep Bab 11A (Tujuh prinsip interaksi ISO 9241-110:2020) menuju penerapan pada Bab 11C (Kesesuaian stimulus-respons dan tata letak kontrol fisik).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat latar belakang redup dan warna kontras khusus kondisi abnormal bagi pemindaian cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Antarmuka klasik berwarna cerah dengan animasi putaran terus-menerus membanjiri penglihatan operator dengan derau visual. Pendekatan berkinerja tinggi menempatkan tampilan normal dalam nuansa netral (abu-abu lembut) dan menyimpan warna terang secara eksklusif untuk kondisi abnormal atau alarm.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Pop-out effect</em>: kemampuan mata menangkap segera satu elemen berwarna atau berbentuk berbeda di antara latar belakang yang tenang dan seragam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip penyusunan 4 tingkat layar (konseptual): Level 1 menampilkan gambaran umum seluruh unit; Level 2 menunjukkan satu unit proses; Level 3 memuat detail alat tunggal; Level 4 berisi diagnostik pemeliharaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika lima puluh pompa berstatus normal ditampilkan abu-abu tenang, satu pompa yang mengalami alarm suhu tinggi berwarna kuning-oranye langsung terlihat dalam kurang dari 1 detik. Latihan: jelaskan informasi apa yang seharusnya ada di layar gambaran umum Level 1.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 11B membatasi bahasan secara khusus pada <em>Hierarki informasi dan desain HMI berkinerja tinggi (gambaran umum)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 11A (Tujuh prinsip interaksi ISO 9241-110:2020), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 11C (Kesesuaian stimulus-respons dan tata letak kontrol fisik); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip alarm Bab 8D dan ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar pipa berwarna-warni mencolok untuk membedakan jenis fluida normal hingga warna peringatan bahaya tidak lagi menonjol.</p>

  </details>

  <details>
  <summary><h3>C. Kesesuaian stimulus-respons dan tata letak kontrol fisik</h3></summary>

<p><strong>Catatan:</strong> Subbab 11C berfokus pada kesesuaian stimulus-respons dan tata letak kontrol fisik sebagai bagian operasional dari kerangka Bab 11, menghubungkan konsep Bab 11B (Hierarki informasi dan desain HMI berkinerja tinggi (gambaran umum)) menuju penerapan pada Bab 11D (Penyajian grafik tren, rentang operasi, dan indikator analog vs digital).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kesalahan pemetaan kontrol-tampilan (compatibility) yang memicu salah gerak di bawah tekanan.</p>

  <h4>Poin bahasan</h4>
  <p>Ketika arah putar kenop atau urutan tombol berlawanan dengan urutan visual tampilan atau intuisi gerak alamiah, operator cenderung melakukan <em>slip</em> terutama saat terburu-buru atau lelah. Pemetaan spasial dan konseptual yang konsisten memangkas beban memori kerja.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Spatial compatibility</em>: posisi fisik tombol sesuai dengan posisi fisik indikator/mesin yang dikendalikannya. <em>Population stereotype</em>: harapan gerak umum (mis. memutar searah jarum jam untuk menambah nilai).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa kesesuaian: (1) pastikan urutan saklar dari kiri ke kanan cocok dengan urutan grafik di layar; (2) seragamkan posisi tombol 'Mulai' dan 'Berhenti' di semua panel sejenis; (3) beri jarak aman dan pelindung untuk tombol penghentian darurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panel lama menempatkan saklar Pompa 1–2–3 di bawah indikator Pompa 3–2–1; menukar pelabelan dan kabel ke urutan seragam memangkas insiden salah matikan pompa. Latihan: periksa satu panel mesin lokal untuk menemukan ketidaksesuaian spasial.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 11C membatasi bahasan secara khusus pada <em>Kesesuaian stimulus-respons dan tata letak kontrol fisik</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 11B (Hierarki informasi dan desain HMI berkinerja tinggi (gambaran umum)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 11D (Penyajian grafik tren, rentang operasi, dan indikator analog vs digital); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 4A (pencegahan slip) dan Bab 13 (kontrol motorik); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi standar tombol hijau/merah antar-panel berbeda di satu gedung sehingga membingungkan operator yang berpindah stasiun.</p>

  </details>

  <details>
  <summary><h3>D. Penyajian grafik tren, rentang operasi, dan indikator analog vs digital</h3></summary>

<p><strong>Catatan:</strong> Subbab 11D berfokus pada penyajian grafik tren, rentang operasi, dan indikator analog vs digital sebagai bagian operasional dari kerangka Bab 11, menghubungkan konsep Bab 11C (Kesesuaian stimulus-respons dan tata letak kontrol fisik) menuju penerapan pada Bab 11E (Prinsip ergonomi tata letak konsol dan jarak pandang (ISO 11064 pengantar)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih format indikator angka digital atau grafik skala analog sesuai kebutuhan pembacaan nilai presisi maupun tren.</p>

  <h4>Poin bahasan</h4>
  <p>Angka digital unggul ketika operator membutuhkan pembacaan nilai tepat (mis. berat 12,45 kg), namun buruk untuk menunjukkan laju perubahan atau seberapa dekat nilai dengan batas bahaya. Grafik tren dan indikator batang analog mempercepat pemahaman arah serta proyeksi ($SA_2$ dan $SA_3$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Moving pointer</em> pada skala tetap lebih mudah dipindai secara cepat dibandingkan angka digital yang terus berganti cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pedoman pemilihan format: (1) pakai angka digital untuk pembacaan kuantitatif akhir; (2) pakai grafik batang dengan pita rentang normal hijau/abu lembut untuk pemantauan status; (3) sertakan grafik tren 30–60 menit untuk variabel yang berubah lambat seperti suhu dan level.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melihat angka suhu '87,4 °C' saja tidak memberitahukan apakah suhu sedang stabil atau melesat naik. Menambah grafik tren 15 menit terakhir langsung memperjelas urgensi tindakan. Latihan: tentukan format tampilan terbaik untuk tekanan uap, penghitung produksi, dan kecepatan motor.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 11D membatasi bahasan secara khusus pada <em>Penyajian grafik tren, rentang operasi, dan indikator analog vs digital</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 11C (Kesesuaian stimulus-respons dan tata letak kontrol fisik), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 11E (Prinsip ergonomi tata letak konsol dan jarak pandang (ISO 11064 pengantar)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kesadaran situasional Bab 2E; rujukan ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013) dan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan puluhan kotak angka digital tanpa pita batas aman maupun grafik tren pada layar pemantauan ruang kendali.</p>

  </details>

  <details>
  <summary><h3>E. Prinsip ergonomi tata letak konsol dan jarak pandang (ISO 11064 pengantar)</h3></summary>

<p><strong>Catatan:</strong> Subbab 11E berfokus pada prinsip ergonomi tata letak konsol dan jarak pandang (iso 11064 pengantar) sebagai bagian operasional dari kerangka Bab 11, menghubungkan konsep Bab 11D (Penyajian grafik tren, rentang operasi, dan indikator analog vs digital) menuju penerapan pada Bab 12.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kesesuaian dasar jarak layar, sudut pandang, dan tinggi konsol pada ruang kendali.</p>

  <h4>Poin bahasan</h4>
  <p>ISO 11064-4 memandu tata letak stasiun kerja layar datar agar operator tidak harus mendongak terus-menerus atau memutar leher ekstrem saat memantau banyak layar. Tata letak melengkung ringan menjaga jarak fokus mata relatif seragam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Sudut pandang nyaman</em>: puncak area aktif layar kira-kira sejajar hingga sedikit di bawah garis mata horizontal ($0^\circ$ hingga $-15^\circ$). Jarak pandang layar teks kerja biasanya berkisar 0,50–0,75 m sesuai ukuran huruf.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan ergonomi dasar: (1) pastikan layar utama berada tepat di depan operator; (2) atur tinggi kursi sehingga bahu rileks dan mata tidak mendongak; (3) sediakan ruang cukup untuk dokumen SOP atau catatan serah terima shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: layar dinding informasi umum dipasang terlalu tinggi sehingga operator yang sering meliriknya mengalami nyeri leher dan mengurangi frekuensi pantauan. Latihan: ukur perkiraan sudut pandang layar utama dari posisi duduk nyaman di tempat kerja.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 11E membatasi bahasan secara khusus pada <em>Prinsip ergonomi tata letak konsol dan jarak pandang (ISO 11064 pengantar)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 11D (Penyajian grafik tren, rentang operasi, dan indikator analog vs digital), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 12; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan primer ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013); menghubungkan ergonomi fisik dan kognitif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk monitor besar hingga menutupi pandangan langsung operator terhadap rekan tim di ruang kendali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pengambilan Keputusan di Bawah Tekanan Waktu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas bagaimana operator menilai situasi darurat yang cepat berubah, hukum waktu reaksi pilihan, dan pelatihan ketahanan keputusan.</p>

  <details>
  <summary><h3>A. Keputusan analitis vs keputusan naturalistik (RPD)</h3></summary>

<p><strong>Catatan:</strong> Subbab 12A berfokus pada keputusan analitis vs keputusan naturalistik (rpd) sebagai bagian operasional dari kerangka Bab 12, menghubungkan konsep Bab 11 menuju penerapan pada Bab 12B (Hukum Hick-Hyman dan penyederhanaan jumlah pilihan aksi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan situasi yang cocok menggunakan perbandingan opsi analitis dari situasi darurat yang mengandalkan pengenalan pola.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam keadaan tenang, keputusan analitis membandingkan seluruh alternatif secara sistematis. Di bawah tekanan waktu dan ketidakpastian tinggi, operator ahli memakai <em>Recognition-Primed Decision</em> (RPD): mengenali kesamaan situasi dengan pengalaman sebelumnya, memilih satu rencana layak pertama, lalu mengevaluasi cepat di pikiran apakah rencana itu akan bekerja.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>RPD</em>: model pengambilan keputusan naturalistik ketika aksi pertama yang memuaskan (<em>satisficing</em>) segera dipilih dan disimulasikan secara mental, bukan mencari opsi paling optimal secara matematis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pendukung keputusan: (1) kenali tanda-tanda situasi kritis dengan cepat; (2) jalankan daftar periksa darurat teruji untuk situasi dikenal; (3) lakukan evaluasi tim singkat bila rencana pertama gagal atau gejala menyimpang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat alarm kebocoran gas utama berbunyi, operator berpengalaman segera menutup katup isolasi berdasarkan pola latihan darurat (RPD), lalu memverifikasi pembacaan tekanan turun. Latihan: jelaskan kapan perusahaan harus memakai analisis multi-opsi formal dibanding RPD.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 12A membatasi bahasan secara khusus pada <em>Keputusan analitis vs keputusan naturalistik (RPD)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 11, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 12B (Hukum Hick-Hyman dan penyederhanaan jumlah pilihan aksi); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 2D (model mental) dan Bab 4B (SRK); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuntut operator darurat membuat tabel pembobotan banyak opsi secara lengkap ketika waktu tanggap aman hanya 60 detik.</p>

  </details>

  <details>
  <summary><h3>B. Hukum Hick-Hyman dan penyederhanaan jumlah pilihan aksi</h3></summary>

<p><strong>Catatan:</strong> Subbab 12B berfokus pada hukum hick-hyman dan penyederhanaan jumlah pilihan aksi sebagai bagian operasional dari kerangka Bab 12, menghubungkan konsep Bab 12A (Keputusan analitis vs keputusan naturalistik (RPD)) menuju penerapan pada Bab 12C (Efek stres waktu terhadap penyempitan perhatian (stress narrowing)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perkiraan kenaikan waktu keputusan ketika jumlah pilihan tindakan atau menu bertambah.</p>

  <h4>Poin bahasan</h4>
  <p>Hukum Hick-Hyman menyatakan bahwa waktu reaksi pilihan meningkat seiring logaritma jumlah alternatif yang sama peluangnya. Memangkas opsi tidak relevan pada layar darurat maupun daftar tindakan mempercepat respons secara nyata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Hick-Hyman: $RT = a + b \log_2(n + 1)$, di mana $RT$ adalah waktu reaksi (s), $a$ adalah konstanta dasar persepsi-motorik (s), $b$ adalah laju pemrosesan informasi (s/bit), dan $n$ adalah jumlah pilihan setara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain antarmuka cepat: (1) identifikasi tindakan paling sering atau paling kritis; (2) kelompokkan opsi jarang pakai ke submenu sekunder; (3) hitung penghematan waktu teoritis ketika menu darurat disederhanakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: jika $a = 0{,}20\,\mathrm{s}$ dan $b = 0{,}15\,\mathrm{s/bit}$, menu berisi $n=3$ pilihan menghasilkan $RT = 0{,}20 + 0{,}15\log_2(4) = 0.50\,\mathrm{s}$. Jika menu diperluas menjadi $n=7$ pilihan setara, $RT = 0{,}20 + 0{,}15\log_2(8) = 0.65\,\mathrm{s}$ (bertambah 0.15 s). Latihan: hitung $RT$ bila jumlah pilihan menjadi 15.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 12B membatasi bahasan secara khusus pada <em>Hukum Hick-Hyman dan penyederhanaan jumlah pilihan aksi</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 12A (Keputusan analitis vs keputusan naturalistik (RPD)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 12C (Efek stres waktu terhadap penyempitan perhatian (stress narrowing)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11 (antarmuka) dan kecepatan respons darurat; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyediakan puluhan tombol opsi sejajar dengan peluang serupa pada jendela tindakan darurat sehingga operator bimbang memilih.</p>

  </details>

  <details>
  <summary><h3>C. Efek stres waktu terhadap penyempitan perhatian (stress narrowing)</h3></summary>

<p><strong>Catatan:</strong> Subbab 12C berfokus pada efek stres waktu terhadap penyempitan perhatian (stress narrowing) sebagai bagian operasional dari kerangka Bab 12, menghubungkan konsep Bab 12B (Hukum Hick-Hyman dan penyederhanaan jumlah pilihan aksi) menuju penerapan pada Bab 12D (Komunikasi tim darurat dan closed-loop communication).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi risiko terabaikannya sinyal sampingan ketika operator mengalami tekanan waktu ekstrem.</p>

  <h4>Poin bahasan</h4>
  <p>Tekanan waktu dan rasa terancam memicu penyempitan perhatian: fokus terkunci pada gejala paling mencolok sementara petunjuk penting di tepi tampilan atau komunikasi radio terlewat. Karena itu, prosedur darurat harus singkat, jelas, dan mengandalkan pemeriksaan silang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Perceptual narrowing</em>: pengurangan cakupan sinyal yang dipantau akibat tingginya gairah stres atau tekanan waktu. <em>Speed-accuracy trade-off</em>: kecenderungan tingkat kesalahan meningkat tajam ketika batas waktu dipersingkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penangkal: (1) pecah tindakan darurat menjadi langkah bernomor singkat dengan kalimat aktif; (2) tugaskan satu pengawas komunikasi untuk memantau waktu dan sinyal sekunder; (3) latih skenario di simulator untuk menurunkan rasa terkejut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam simulasi kegagalan pompa, operator terpaku menatap grafik arus motor dan tidak menyadari indikator tekanan saluran buang sudah melampaui batas. Latihan: tinjau satu SOP darurat dan pangkas kalimat bertele-tele menjadi instruksi pendek.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 12C membatasi bahasan secara khusus pada <em>Efek stres waktu terhadap penyempitan perhatian (stress narrowing)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 12B (Hukum Hick-Hyman dan penyederhanaan jumlah pilihan aksi), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 12D (Komunikasi tim darurat dan closed-loop communication); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait Bab 2E (kesadaran situasional) dan Bab 1E (overload); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun SOP darurat berbentuk paragraf panjang padat istilah teknis yang sulit dibaca dalam kondisi tegang.</p>

  </details>

  <details>
  <summary><h3>D. Komunikasi tim darurat dan closed-loop communication</h3></summary>

<p><strong>Catatan:</strong> Subbab 12D berfokus pada komunikasi tim darurat dan closed-loop communication sebagai bagian operasional dari kerangka Bab 12, menghubungkan konsep Bab 12C (Efek stres waktu terhadap penyempitan perhatian (stress narrowing)) menuju penerapan pada Bab 12E (Peran simulasi dan debriefing untuk ketahanan keputusan).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempraktikkan komunikasi tertutup (read-back) guna mencegah salah dengar instruksi kritis di tengah kebisingan.</p>

  <h4>Poin bahasan</h4>
  <p>Pada situasi darurat atau area mesin bising, komunikasi satu arah sangat rawan disalahartikan (mis. 'buka' terdengar 'tutup', atau 'dua puluh lima' terdengar 'dua lima'). <em>Closed-loop communication</em> memastikan pesan diterima dan dipahami sama persis sebelum aksi dilakukan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga langkah <em>closed-loop</em>: (1) <em>call-out</em> (pengirim menyebut nama tujuan dan perintah jelas); (2) <em>read-back</em> (penerima mengulang isi perintah secara verbatim); (3) <em>confirmation</em> (pengirim mengonfirmasi kebenaran pengulangan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur singkat: (1) hindari kata ganti ambigu ('itu', 'yang sebelah sana'); (2) sebut angka satu per satu ('satu-lima' bukan 'lima belas' bila bising); (3) tunggu konfirmasi sebelum mengeksekusi tindakan irreversibel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Teknisi Budi, tutup katup isolasi V-104.' → 'Dimengerti, menutup katup isolasi V-104.' → 'Benar, V-104.' Latihan: perbaiki dua contoh instruksi lapangan yang rawan salah tafsir menjadi format <em>closed-loop</em>.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 12D membatasi bahasan secara khusus pada <em>Komunikasi tim darurat dan closed-loop communication</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 12C (Efek stres waktu terhadap penyempitan perhatian (stress narrowing)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 12E (Peran simulasi dan debriefing untuk ketahanan keputusan); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Melengkapi serah terima shift pada Bab 10C dan mitigasi active failure di Bab 5. Rujukan primer: Wickens et al. (2022), ISBN 978-1-032-01173-8, Bab 8–9 (pengambilan keputusan naturalistik dan komunikasi); Reason (1990).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap anggukan kepala atau jawaban singkat 'oke' sudah cukup memastikan penerima memahami nomor katup yang tepat.</p>

  </details>

  <details>
  <summary><h3>E. Peran simulasi dan debriefing untuk ketahanan keputusan</h3></summary>

<p><strong>Catatan:</strong> Subbab 12E berfokus pada peran simulasi dan debriefing untuk ketahanan keputusan sebagai bagian operasional dari kerangka Bab 12, menghubungkan konsep Bab 12D (Komunikasi tim darurat dan closed-loop communication) menuju penerapan pada Bab 13.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kerangka latihan skenario darurat dan sesi tinjauan pasca-latihan (debriefing) yang konstruktif.</p>

  <h4>Poin bahasan</h4>
  <p>Keterampilan mengambil keputusan di bawah tekanan tidak cukup diajarkan lewat ceramah kelas. Latihan simulator berulang membentuk pola pengenalan cepat, sedangkan <em>debriefing</em> terstruktur menggali alasan keputusan, celah prosedur, dan dinamika koordinasi tim.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Table-top exercise</em>: simulasi diskusi skenario darurat tanpa menghentikan operasi nyata. <em>After-Action Review (AAR)</em>: evaluasi ringkas tentang apa yang direncanakan, apa yang terjadi, mengapa berbeda, dan perbaikan ke depan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur debriefing 4 pertanyaan: (1) apa tujuan yang ingin dicapai tim? (2) apa yang berjalan baik dan mana hambatan utama? (3) sinyal apa yang paling sulit dibaca saat kejadian? (4) satu perbaikan prosedur atau alat apa yang harus segera dikerjakan?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah simulasi padam listrik total, tim menyadari letak buku prosedur darurat sulit dicari dalam penerangan cadangan. Lampu senter dan salinan terbungkus langsung dipasang di laci konsol. Latihan: rancang satu skenario <em>table-top exercise</em> 30 menit.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 12E membatasi bahasan secara khusus pada <em>Peran simulasi dan debriefing untuk ketahanan keputusan</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 12D (Komunikasi tim darurat dan closed-loop communication), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 13; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung model mental Bab 2D dan just culture Bab 5D; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan simulasi darurat sebagai ujian yang memalukan peserta sehingga tim takut mengambil keputusan dan menyembunyikan celah sistem.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Hukum Interaksi Motorik dan Waktu Respons Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas batasan kecepatan dan ketepatan gerak tangan saat mengoperasikan tombol, layar sentuh, maupun panel kontrol di industri.</p>

  <details>
  <summary><h3>A. Batas kecepatan gerak tangan dan akurasi penunjukan</h3></summary>

<p><strong>Catatan:</strong> Subbab 13A berfokus pada batas kecepatan gerak tangan dan akurasi penunjukan sebagai bagian operasional dari kerangka Bab 13, menghubungkan konsep Bab 12 menuju penerapan pada Bab 13B (Penggunaan sarung tangan dan lingkungan getaran pada kontrol).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan terbalik antara kecepatan eksekusi gerak dan ketepatan mengenai target kontrol.</p>

  <h4>Poin bahasan</h4>
  <p>Gerakan mengklik ikon layar atau menekan tombol fisik terdiri dari dua fase: fase balistik cepat menuju sekitar target dan fase koreksi halus untuk tepat masuk ke batas target. Target yang terlalu kecil atau terlalu jauh memperlama fase koreksi dan meningkatkan risiko salah tekan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Index of Difficulty</em> ($ID$): ukuran kesulitan penunjukan target berbasis rasio jarak ($D$) dan lebar efektif target ($W$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan umum: (1) perbesar target kontrol yang sering dipakai atau darurat; (2) dekatkan tombol konfirmasi yang berurutan secara logis; (3) beri jarak aman di antara tombol yang memiliki efek berlawanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tombol 'Hentikan' kecil di sebelah tombol 'Setel Ulang' di layar sentuh berisiko salah tekan bila operator memakai sarung tangan kerja. Memperbesar target dan memberi jarak meminimalkan galat. Latihan: ukur diameter tombol fisik pada satu panel mesin dan evaluasi kenyamanannya.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 13A membatasi bahasan secara khusus pada <em>Batas kecepatan gerak tangan dan akurasi penunjukan</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 12, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 13B (Penggunaan sarung tangan dan lingkungan getaran pada kontrol); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ergonomi antarmuka Bab 11; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin tata letak ikon kecil aplikasi kantor ke layar sentuh lantai pabrik yang dioperasikan sambil berdiri atau bersarung tangan.</p>

  </details>

  <details>
  <summary><h3>B. Penggunaan sarung tangan dan lingkungan getaran pada kontrol</h3></summary>

<p><strong>Catatan:</strong> Subbab 13B berfokus pada penggunaan sarung tangan dan lingkungan getaran pada kontrol sebagai bagian operasional dari kerangka Bab 13, menghubungkan konsep Bab 13A (Batas kecepatan gerak tangan dan akurasi penunjukan) menuju penerapan pada Bab 13C (Perhitungan Hukum Fitts untuk target kontrol dan layar sentuh).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai penurunan ketangkasan akibat penggunaan APD sarung tangan dan getaran lantai.</p>

  <h4>Poin bahasan</h4>
  <p>Sarung tangan pelindung mengurangi kepekaan raba dan memperbesar lebar efektif jari. Oleh sebab itu, tombol panel industri memerlukan ukuran permukaan tekan dan jarak antar-tombol yang jauh lebih besar dibanding perangkat konsumen, serta umpan balik taktil ('klik') yang jelas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Umpan balik taktil</em>: perubahan gaya tekan yang langsung dirasakan jari saat saklar atau tombol benar-benar aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist uji panel lapangan: (1) uji pengoperasian dengan jenis sarung tangan APD wajib; (2) periksa apakah tombol terasa aktif tanpa harus menatap lama; (3) pastikan layar sentuh tetap responsif dan tidak memicu klik ganda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator mesin pres kesulitan menekan layar sentuh kapasitif tipis memakai sarung tangan tahan potong. Menambah saklar tekan fisik berlampu memulihkan kecepatan dan keandalan. Latihan: uji tiga tugas kendali sambil mengenakan APD standar area kerja.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 13B membatasi bahasan secara khusus pada <em>Penggunaan sarung tangan dan lingkungan getaran pada kontrol</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 13A (Batas kecepatan gerak tangan dan akurasi penunjukan), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 13C (Perhitungan Hukum Fitts untuk target kontrol dan layar sentuh); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Berhubungan dengan aspek error tolerance di Bab 4E. Rujukan primer: Wickens et al. (2022), ISBN 978-1-032-01173-8, Bab 6 & 10 (waktu reaksi dan hukum interaksi motorik); ISO 9241-110:2020.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang tombol sentuh rapat hanya berdasarkan pengujian jari telanjang di ruang perancang yang tenang.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan Hukum Fitts untuk target kontrol dan layar sentuh</h3></summary>

<p><strong>Catatan:</strong> Subbab 13C berfokus pada perhitungan hukum fitts untuk target kontrol dan layar sentuh sebagai bagian operasional dari kerangka Bab 13, menghubungkan konsep Bab 13B (Penggunaan sarung tangan dan lingkungan getaran pada kontrol) menuju penerapan pada Bab 13D (Pengelompokan tombol darurat dan pencegahan salah aktivasi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu gerak teoritis dan membandingkan efek penggandaan lebar target terhadap waktu penekanan.</p>

  <h4>Poin bahasan</h4>
  <p>Hukum Fitts memodelkan waktu gerak cepat menuju suatu target sebagai fungsi linear terhadap indeks kesulitan logaritmik. Memperbesar lebar target ($W$) atau memperpendek jarak ($D$) memangkas waktu gerak secara konsisten.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Hukum Fitts (formulasi Shannon/klasik): $MT = a + b \log_2\left(\frac{2D}{W}\right)$, di mana $MT$ adalah waktu gerak (s), $D$ adalah jarak ke pusat target (m), $W$ adalah lebar target searah gerak (m), serta $a$ dan $b$ adalah konstanta empiris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) ukur jarak $D$ dan lebar target $W$ dalam satuan SI yang sama (meter); (2) hitung indeks kesulitan $ID = \log_2(2D/W)$ (bit); (3) substitusikan $a$ dan $b$ untuk membandingkan dua rancangan panel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: diketahui $a = 0{,}10\,\mathrm{s}$, $b = 0{,}12\,\mathrm{s/bit}$, dan jarak gerak $D = 0{,}30\,\mathrm{m}$. Untuk target sempit $W_1 = 0{,}015\,\mathrm{m}$, $ID_1 = \log_2(0{,}60/0{,}015) = 5.32\,\mathrm{bit}$, sehingga $MT_1 = 0{,}10 + 0{,}12 \times 5.32 = 0.74\,\mathrm{s}$. Bila lebar target digandakan menjadi $W_2 = 0{,}030\,\mathrm{m}$, $ID_2 = 4.32\,\mathrm{bit}$ dan $MT_2 = 0.62\,\mathrm{s}$ (lebih cepat 0.12 s). Latihan: hitung $MT$ jika jarak $D$ dipangkas menjadi 0,15 m.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 13C membatasi bahasan secara khusus pada <em>Perhitungan Hukum Fitts untuk target kontrol dan layar sentuh</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 13B (Penggunaan sarung tangan dan lingkungan getaran pada kontrol), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 13D (Pengelompokan tombol darurat dan pencegahan salah aktivasi); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Hukum Hick-Hyman (Bab 12B); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai $D$ dalam sentimeter dan $W$ dalam milimeter secara bersamaan tanpa menyeragamkan satuan ke meter.</p>

  </details>

  <details>
  <summary><h3>D. Pengelompokan tombol darurat dan pencegahan salah aktivasi</h3></summary>

<p><strong>Catatan:</strong> Subbab 13D berfokus pada pengelompokan tombol darurat dan pencegahan salah aktivasi sebagai bagian operasional dari kerangka Bab 13, menghubungkan konsep Bab 13C (Perhitungan Hukum Fitts untuk target kontrol dan layar sentuh) menuju penerapan pada Bab 13E (Efek kelelahan otot ringan terhadap ketepatan kontrol kognitif).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan perlindungan fisik seperti penutup berengsel, tombol cekung, dan posisi berbeda untuk mencegah aktivasi tak sengaja.</p>

  <h4>Poin bahasan</h4>
  <p>Tombol dengan konsekuensi penghentian produksi total atau pelepasan bahan pemadam harus mudah dijangkau saat benar-benar darurat tetapi kebal terhadap senggolan siku atau bahu secara tidak sengaja.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Interlock fisik</em>: penutup pelindung, leher pembatas, atau syarat tekan ganda sebelum suatu fungsi kritis bekerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengamanan: (1) pisahkan zona kontrol rutin dari zona darurat; (2) pasang pelindung flip-cover transparan untuk tombol aksi irreversibel; (3) pastikan tombol <em>Emergency Stop</em> tetap satu gerakan tekan langsung tanpa penutup yang menghambat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tombol pelepas sistem pemadam ruang panel dilindungi kotak kaca atau penutup angkat, sedangkan tombol <em>E-Stop</em> mesin berupa jamur merah menonjol yang mudah ditekan telapak tangan. Latihan: tinjau tata letak tombol bahaya di satu stasiun kerja.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 13D membatasi bahasan secara khusus pada <em>Pengelompokan tombol darurat dan pencegahan salah aktivasi</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 13C (Perhitungan Hukum Fitts untuk target kontrol dan layar sentuh), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 13E (Efek kelelahan otot ringan terhadap ketepatan kontrol kognitif); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Selaras dengan prinsip error tolerance (Bab 4E) dan standar K3 permesinan. Rujukan primer: Wickens et al. (2022), ISBN 978-1-032-01173-8, Bab 6 & 10 (waktu reaksi dan hukum interaksi motorik); ISO 9241-110:2020.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang tombol penghentian total pabrik terlalu rendah dan tanpa penghalang tepat di dekat jalur lalu lintas sempit.</p>

  </details>

  <details>
  <summary><h3>E. Efek kelelahan otot ringan terhadap ketepatan kontrol kognitif</h3></summary>

<p><strong>Catatan:</strong> Subbab 13E berfokus pada efek kelelahan otot ringan terhadap ketepatan kontrol kognitif sebagai bagian operasional dari kerangka Bab 13, menghubungkan konsep Bab 13D (Pengelompokan tombol darurat dan pencegahan salah aktivasi) menuju penerapan pada Bab 14.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kaitan beban fisik lokal bahu-lengan dengan penurunan performa pada layar sentuh atau panel tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Memegang tangan terangkat terus-menerus untuk menekan layar tinggi menimbulkan kelelahan otot statis (<em>gorilla arm</em>), mendorong operator menyelesaikan tindakan dengan terburu-buru dan mengabaikan verifikasi pesan di layar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Beban statis lokal</em>: kontraksi otot berkepanjangan tanpa gerak dinamis yang mengurangi kenyamanan dan mempercepat keinginan mengakhiri interaksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Solusi desain: (1) tempatkan panel input aktif di rentang jangkau depan siku hingga dada; (2) hindari mewajibkan pengetikan panjang di layar berdiri; (3) sediakan penopang pergelangan tangan pada meja kendali duduk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan papan ketik dari rak setinggi bahu ke rak miring setinggi siku memangkas keluhan pegal dan menurunkan kesalahan ketik parameter produksi. Latihan: identifikasi satu tugas input manual yang berpotensi memicu kelelahan lengan.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 13E membatasi bahasan secara khusus pada <em>Efek kelelahan otot ringan terhadap ketepatan kontrol kognitif</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 13D (Pengelompokan tombol darurat dan pencegahan salah aktivasi), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 14; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait tata letak konsol ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013) dan interaksi fisik-kognitif Bab 1A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang layar sentuh transaksi utama sejajar bagian atas mata demi estetika dinding tanpa memperhitungkan kelelahan lengan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Otomasi, Kepercayaan Operator, dan Masalah Out-of-the-Loop</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tantangan interaksi manusia-otomasi: hilangnya kesadaran situasional saat sistem mengambil alih kontrol dan penyesuaian tingkat kepercayaan.</p>

  <details>
  <summary><h3>A. Tingkat otomasi (Levels of Automation) dari manual hingga otonom</h3></summary>

<p><strong>Catatan:</strong> Subbab 14A berfokus pada tingkat otomasi (levels of automation) dari manual hingga otonom sebagai bagian operasional dari kerangka Bab 14, menghubungkan konsep Bab 13 menuju penerapan pada Bab 14B (Sindrom out-of-the-loop (OOTL) dan waktu pemulihan ambil alih).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fungsi kendali ke spektrum tingkat otomasi pada tahap akuisisi data, analisis, keputusan, dan aksi.</p>

  <h4>Poin bahasan</h4>
  <p>Otomasi bukan pilihan biner antara 'manual penuh' atau 'otomatis penuh'. Sistem dapat mengotomasi pemindaian data dan saran tindakan sambil tetap menyerahkan keputusan akhir kepada manusia untuk menjaga keterlibatan situasional.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>LOA</em> (<em>Levels of Automation</em>): tingkatan pembagian peran antara mesin dan operator dalam empat tahap pemrosesan informasi (pengumpulan, interpretasi, pemilihan aksi, eksekusi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip penentuan LOA: (1) otomatiskan perhitungan berulang dan pemantauan presisi cepat; (2) pertahankan manusia tetap terlibat dalam keputusan berkonsekuensi tinggi; (3) pastikan operator selalu mengetahui status mode otomasi saat ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem otomatis memberi rekomendasi perubahan rasio campuran dan alasan teknisnya, namun menunggu persetujuan operator sebelum membuka katup utama. Latihan: petakan tiga tugas ruang kendali ke empat tahap LOA.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 14A membatasi bahasan secara khusus pada <em>Tingkat otomasi (Levels of Automation) dari manual hingga otonom</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 13, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 14B (Sindrom out-of-the-loop (OOTL) dan waktu pemulihan ambil alih); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan utama Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8; tidak membahas implementasi algoritma kontrol PLC/SCADA.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengotomasi seluruh keputusan mudah lalu membiarkan manusia tiba-tiba menangani kondisi ekstrem yang paling sulit sendirian.</p>

  </details>

  <details>
  <summary><h3>B. Sindrom out-of-the-loop (OOTL) dan waktu pemulihan ambil alih</h3></summary>

<p><strong>Catatan:</strong> Subbab 14B berfokus pada sindrom out-of-the-loop (ootl) dan waktu pemulihan ambil alih sebagai bagian operasional dari kerangka Bab 14, menghubungkan konsep Bab 14A (Tingkat otomasi (Levels of Automation) dari manual hingga otonom) menuju penerapan pada Bab 14C (Kalibrasi kepercayaan: complacency vs distrust).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa operator pasif membutuhkan waktu lebih lama untuk kembali memahami proses saat otomasi gagal.</p>

  <h4>Poin bahasan</h4>
  <p>Ketika sistem otomatis bekerja mulus berbulan-bulan, operator beralih menjadi pengawas pasif. Jika otomasi mendadak melepas kontrol karena gangguan sensor, operator mengalami <em>out-of-the-loop</em> (OOTL): kehilangan gambaran terkini proses sekaligus penurunan keterampilan manual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>OOTL</em> (<em>Out-of-the-Loop</em>): kondisi terputusnya pemahaman mental aktif operator dari dinamika proses akibat terlalu lama berada di luar siklus keputusan-aksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mitigasi OOTL: (1) tampilkan ringkasan tindakan apa yang sedang dikerjakan otomasi dan alasannya; (2) beri peringatan dini saat otomasi mendekati batas kemampuannya; (3) jadwalkan latihan berkala pengoperasian mode manual di simulator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat kontrol suhu otomatis macet akibat sensor beku, operator baru menyadarinya setelah alarm batas tinggi berbunyi dan membutuhkan beberapa menit untuk menebak posisi bukaan katup manual yang aman. Latihan: rancang satu penanda status agar operator tetap sadar apa yang dilakukan otomasi.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 14B membatasi bahasan secara khusus pada <em>Sindrom out-of-the-loop (OOTL) dan waktu pemulihan ambil alih</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 14A (Tingkat otomasi (Levels of Automation) dari manual hingga otonom), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 14C (Kalibrasi kepercayaan: complacency vs distrust); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung kesadaran situasional Bab 2E dan vigilance Bab 7; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan kerja sistem otomatis di balik layar tanpa indikator transparansi hingga operator terkejut saat sistem gagal.</p>

  </details>

  <details>
  <summary><h3>C. Kalibrasi kepercayaan: complacency vs distrust</h3></summary>

<p><strong>Catatan:</strong> Subbab 14C berfokus pada kalibrasi kepercayaan: complacency vs distrust sebagai bagian operasional dari kerangka Bab 14, menghubungkan konsep Bab 14B (Sindrom out-of-the-loop (OOTL) dan waktu pemulihan ambil alih) menuju penerapan pada Bab 14D (Mode confusion dan bahaya transisi mode tidak transparan).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan risiko terlalu percaya (over-trust/complacency) dan tidak percaya (under-trust/distrust) terhadap sistem otomatis.</p>

  <h4>Poin bahasan</h4>
  <p>Kepercayaan yang terkalibrasi dengan tepat berarti operator mengandalkan sistem ketika keandalannya tinggi dan waspada saat berada di luar batas desain. <em>Over-trust</em> menimbulkan kepuasan diri (<em>complacency</em>) sehingga pemeriksaan silang dihentikan; <em>under-trust</em> mendorong operator mematikan fitur pengaman berguna.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Automation bias</em>: kecenderungan mengutamakan saran sistem otomatis meski bertentangan dengan bukti indra atau instrumen independen lain. <em>Disuse</em>: pematian atau pengabaian sistem otomatis yang sebenarnya akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kalibrasi kepercayaan: (1) edukasi secara jujur batas kondisi kerja dan skenario gagal otomasi; (2) tampilkan tingkat kepastian atau mutu sinyal sensor; (3) perbaiki keandalan sistem bila operator terpaksa mematikannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator mematikan sistem peringatan penghalang otomatis karena terlalu sering salah baca debu (<em>disuse</em>), sehingga kehilangan perlindungan saat bahaya nyata muncul. Latihan: identifikasi satu contoh <em>automation bias</em> dan satu contoh <em>disuse</em> di tempat kerja.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 14C membatasi bahasan secara khusus pada <em>Kalibrasi kepercayaan: complacency vs distrust</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 14B (Sindrom out-of-the-loop (OOTL) dan waktu pemulihan ambil alih), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 14D (Mode confusion dan bahaya transisi mode tidak transparan); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait efek cry-wolf (Bab 6E) dan bias kognitif (Bab 4D); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempromosikan sistem otomasi baru sebagai '100% akurat dan bebas salah' sehingga memicu <em>complacency</em> di kalangan operator.</p>

  </details>

  <details>
  <summary><h3>D. Mode confusion dan bahaya transisi mode tidak transparan</h3></summary>

<p><strong>Catatan:</strong> Subbab 14D berfokus pada mode confusion dan bahaya transisi mode tidak transparan sebagai bagian operasional dari kerangka Bab 14, menghubungkan konsep Bab 14C (Kalibrasi kepercayaan: complacency vs distrust) menuju penerapan pada Bab 14E (Erosi keterampilan manual (skill decay) akibat otomasi panjang).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi risiko salah tafsir status mode kerja (mis. Otomatis vs Manual vs Siaga).</p>

  <h4>Poin bahasan</h4>
  <p><em>Mode confusion</em> terjadi ketika operator mengira sistem berada di Mode A padahal sistem sedang menjalankan Mode B (atau telah berpindah otomatis). Kesalahan ini sering berujung pada perintah kendali yang diabaikan sistem atau respons tak terduga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Mode awareness</em>: kesadaran akurat terhadap mode operasi aktif beserta konsekuensi perilaku tiap tombol pada mode tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pencegahan mode confusion: (1) tampilkan penanda mode aktif berukuran besar dan konsisten di tempat yang sama pada semua layar; (2) bunyikan nada pembeda lembut setiap terjadi perpindahan mode otomatis; (3) hindari terlalu banyak sub-mode tersembunyi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator menaikkan tuas daya namun tidak terjadi perubahan karena kontrol masih berada di mode 'Uji Lokal'. Penanda mode terang di sisi atas layar mencegah kebingungan. Latihan: periksa satu peralatan bermode ganda untuk memastikan kejelasan status mode aktifnya.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 14D membatasi bahasan secara khusus pada <em>Mode confusion dan bahaya transisi mode tidak transparan</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 14C (Kalibrasi kepercayaan: complacency vs distrust), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 14E (Erosi keterampilan manual (skill decay) akibat otomasi panjang); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan self-descriptiveness pada ISO 9241-110 (Bab 11A); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan status mode kerja hanya sebagai singkatan kecil tiga huruf di sudut bawah layar utama.</p>

  </details>

  <details>
  <summary><h3>E. Erosi keterampilan manual (skill decay) akibat otomasi panjang</h3></summary>

<p><strong>Catatan:</strong> Subbab 14E berfokus pada erosi keterampilan manual (skill decay) akibat otomasi panjang sebagai bagian operasional dari kerangka Bab 14, menghubungkan konsep Bab 14D (Mode confusion dan bahaya transisi mode tidak transparan) menuju penerapan pada Bab 14F (Prinsip desain adaptif dan transparansi sistem pengambil keputusan).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun strategi pemeliharaan kompetensi manual agar operator siap mengambil alih saat gangguan terjadi.</p>

  <h4>Poin bahasan</h4>
  <p>Keterampilan pemecahan masalah dan kendali manual menyusut bila tidak pernah dipakai dalam hitungan bulan atau tahun. Mengandalkan sistem otomatis selama bertahun-tahun lalu menuntut operator sempurna saat sistem rusak tanpa latihan adalah kondisi laten berbahaya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Skill decay</em>: penurunan kecepatan dan akurasi keterampilan prosedural serta diagnosis akibat kurangnya praktik nyata atau simulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Program pencegahan: (1) tetapkan daftar tugas manual darurat wajib; (2) jadwalkan sesi simulator atau latihan langsung terawasi minimal dua kali setahun; (3) catat parameter penguasaan sebagai syarat kesiapan bertugas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator ruang kendali baru tidak pernah mempraktikkan penghentian manual boiler secara penuh. Pelatihan simulator berkala memulihkan kepercayaan diri dan ketepatan urutan langkah. Latihan: tentukan tiga keterampilan manual kritis yang paling cepat mengalami <em>skill decay</em>.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 14E membatasi bahasan secara khusus pada <em>Erosi keterampilan manual (skill decay) akibat otomasi panjang</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 14D (Mode confusion dan bahaya transisi mode tidak transparan), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 14F (Prinsip desain adaptif dan transparansi sistem pengambil keputusan); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Melengkapi Bab 12E (simulasi keputusan) dan pencegahan kondisi laten Bab 5. Rujukan primer: Wickens et al. (2022), ISBN 978-1-032-01173-8, Bab 12 (otomasi dan kepercayaan); ISO 9241-110:2020.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap keberhasilan uji kompetensi saat penerimaan pegawai berlaku selamanya meski operator bertahun-tahun hanya menekan tombol otomatis.</p>

  </details>

  <details>
  <summary><h3>F. Prinsip desain adaptif dan transparansi sistem pengambil keputusan</h3></summary>

<p><strong>Catatan:</strong> Subbab 14F berfokus pada prinsip desain adaptif dan transparansi sistem pengambil keputusan sebagai bagian operasional dari kerangka Bab 14, menghubungkan konsep Bab 14E (Erosi keterampilan manual (skill decay) akibat otomasi panjang) menuju penerapan pada Bab 15.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan kriteria agar bantuan peringatan otomatis mudah dipahami alasannya oleh operator.</p>

  <h4>Poin bahasan</h4>
  <p>Sistem peringatan modern tidak cukup mengeluarkan perintah tunggal 'Matikan Unit'; ia harus menjelaskan secara ringkas pemicu utama, variabel pendukung, dan batas waktu yang tersisa. Transparansi membantu operator memvalidasi saran sistem dengan cepat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Transparansi sistem</em>: keterbukaan antarmuka dalam menjelaskan apa yang sedang dipantau, mengapa rekomendasi dibuat, dan apa batasan sensornya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga syarat tampilan transparan: (1) sebutkan gejala utama terukur; (2) tampilkan data pendukung berdampingan dengan saran; (3) sediakan jalan mudah bagi operator untuk memeriksa kembali pembacaan mentah sensor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dibanding menulis 'Peringatan Kritis #402', tampilan yang lebih aman menampilkan 'Suhu bantalan pompa P-12 naik 12 °C dalam 5 menit — periksa aliran pelumas'. Latihan: ubah dua kode peringatan singkat menjadi pesan transparan yang mendukung keputusan cepat.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 14F membatasi bahasan secara khusus pada <em>Prinsip desain adaptif dan transparansi sistem pengambil keputusan</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 14E (Erosi keterampilan manual (skill decay) akibat otomasi panjang), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 15; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan memperkuat integrasi dengan prinsip antarmuka Bab 11; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8 dan ISO 9241-110:2020 (7 prinsip interaksi ergonomi manusia-sistem).</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan kode angka kesalahan tanpa penjelasan bahasa manusia yang langsung memberi tahu penyebab dan arah verifikasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Metode Audit Ergonomi Kognitif dan Penilaian Cepat Lapangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum perangkat praktis yang dapat langsung dipakai oleh praktisi K3 dan insinyur operasi untuk mengaudit risiko kognitif di tempat kerja.</p>

  <details>
  <summary><h3>A. Hierarchical Task Analysis (HTA) untuk membedah tugas kritis</h3></summary>

<p><strong>Catatan:</strong> Subbab 15A berfokus pada hierarchical task analysis (hta) untuk membedah tugas kritis sebagai bagian operasional dari kerangka Bab 15, menghubungkan konsep Bab 14 menuju penerapan pada Bab 15B (Daftar periksa ergonomi kognitif untuk stasiun kerja dan ruang kendali).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah satu tugas kompleks menjadi subtugas dan rencana urutan agar potensi beban serta galat mudah terlihat.</p>

  <h4>Poin bahasan</h4>
  <p>Sebelum mengukur beban mental atau menulis SOP baru, tugas perlu dipetakan secara utuh. <em>Hierarchical Task Analysis</em> (HTA) menguraikan sasaran utama menjadi subtugas berlapis beserta <em>plan</em> (aturan urutan, pengulangan, atau percabangan keputusan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>HTA</em>: teknik dekomposisi tugas berbasis sasaran (bukan sekadar daftar gerak fisik) yang menampilkan hierarki langkah dan syarat pelaksanaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan HTA: (1) tentukan sasaran utama tugas; (2) pecah ke 3–7 subtugas tingkat pertama; (3) lanjutkan pemecahan hingga langkah cukup spesifik untuk diuji; (4) tambahkan keterangan <em>plan</em> di tiap simpul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tugas 'Mulai Ulang Kompresor' dipecah menjadi: verifikasi kondisi aman, buka katup siap, nyalakan pelumas, tunggu tekanan stabil, lalu hidupkan motor utama—dengan catatan urutan wajib. Latihan: buat kerangka HTA dua tingkat untuk prosedur pergantian rol mesin cetak.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 15A membatasi bahasan secara khusus pada <em>Hierarchical Task Analysis (HTA) untuk membedah tugas kritis</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 14, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 15B (Daftar periksa ergonomi kognitif untuk stasiun kerja dan ruang kendali); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal wajib bagi evaluasi beban mental (Bab 3) dan analisis galat (Bab 4); rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis langkah HTA hanya dari buku manual resmi tanpa mengamati cara pekerja benar-benar mengerjakan tugas di lapangan.</p>

  </details>

  <details>
  <summary><h3>B. Daftar periksa ergonomi kognitif untuk stasiun kerja dan ruang kendali</h3></summary>

<p><strong>Catatan:</strong> Subbab 15B berfokus pada daftar periksa ergonomi kognitif untuk stasiun kerja dan ruang kendali sebagai bagian operasional dari kerangka Bab 15, menghubungkan konsep Bab 15A (Hierarchical Task Analysis (HTA) untuk membedah tugas kritis) menuju penerapan pada Bab 15C (Wawancara terstruktur dan metode Critical Decision Method (CDM)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan daftar periksa terstruktur untuk menyaring titik rawan kognitif secara cepat sebelum kajian mendalam.</p>

  <h4>Poin bahasan</h4>
  <p>Audit mendalam untuk seluruh stasiun kerja pabrik memakan waktu dan biaya. Daftar periksa penyaringan (<em>screening checklist</em>) membantu menentukan area mana yang paling membutuhkan pengukuran NASA-TLX, rasionalisasi alarm, atau perbaikan jadwal shift.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima domain penyaringan: (1) keterbacaan tampilan dan tanda; (2) frekuensi dan kejelasan alarm; (3) risiko interupsi dan hafalan prosedur; (4) kualitas handover dan jadwal shift; (5) kesesuaian tombol fisik dan lingkungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pelaksanaan: (1) lakukan observasi minimal satu siklus kerja penuh dan satu pergantian shift; (2) beri nilai ya/sebagian/tidak beserta foto atau bukti spesifik; (3) urutkan prioritas temuan berdasarkan dampak keselamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil penyaringan menemukan stasiun pencampuran bahan kimia gagal di domain interupsi (telepon sering berbunyi saat penimbangan) dan penandaan wadah. Stasiun tersebut langsung diprioritaskan untuk perbaikan. Latihan: susun lima butir pertanyaan penyaringan untuk stasiun pengemasan.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 15B membatasi bahasan secara khusus pada <em>Daftar periksa ergonomi kognitif untuk stasiun kerja dan ruang kendali</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 15A (Hierarchical Task Analysis (HTA) untuk membedah tugas kritis), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 15C (Wawancara terstruktur dan metode Critical Decision Method (CDM)); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum standar ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran), ISO 9241-110:2020 (7 prinsip interaksi ergonomi manusia-sistem), dan ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013) ke instrumen cepat lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi daftar periksa dari ruang rapat tanpa mengamati beban nyata saat transisi shift atau gangguan proses.</p>

  </details>

  <details>
  <summary><h3>C. Wawancara terstruktur dan metode Critical Decision Method (CDM)</h3></summary>

<p><strong>Catatan:</strong> Subbab 15C berfokus pada wawancara terstruktur dan metode critical decision method (cdm) sebagai bagian operasional dari kerangka Bab 15, menghubungkan konsep Bab 15B (Daftar periksa ergonomi kognitif untuk stasiun kerja dan ruang kendali) menuju penerapan pada Bab 15D (Pengumpulan data KPI ergonomi kognitif dan indikator dini).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggali pengetahuan tersembunyi operator senior mengenai isyarat awal gangguan dan strategi pengambilan keputusan.</p>

  <h4>Poin bahasan</h4>
  <p>Prosedur tertulis sering melewatkan petunjuk halus yang dipakai operator ahli untuk mengenali masalah lebih dini. Metode <em>Critical Decision Method</em> (CDM) mewawancarai operator tentang satu kejadian sulit nyata untuk memetakan sinyal, dugaan awal, tekanan waktu, dan titik keputusan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>CDM</em>: teknik wawancara retrospektif terstruktur untuk memetakan proses kognitif pada insiden non-rutin nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Empat tahapan CDM: (1) pilih satu kejadian nyata yang menantang; (2) susun garis waktu kejadian bersama narasumber; (3) tanyakan isyarat apa yang dilihat dan pilihan apa yang dipertimbangkan pada titik keputusan penting; (4) rangkum kebutuhan alat bantu atau pelatihan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lewat wawancara CDM, operator mengungkapkan ia selalu mendengar perubahan halus bunyi katup jauh sebelum alarm tekanan muncul—pengetahuan ini lalu dimasukkan ke panduan inspeksi bagi operator baru. Latihan: siapkan tiga pertanyaan CDM untuk menggali insiden nyaris celaka.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 15C membatasi bahasan secara khusus pada <em>Wawancara terstruktur dan metode Critical Decision Method (CDM)</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 15B (Daftar periksa ergonomi kognitif untuk stasiun kerja dan ruang kendali), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 15D (Pengumpulan data KPI ergonomi kognitif dan indikator dini); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Mendukung pengembangan model mental (Bab 2D) dan pembelajaran RPD (Bab 12A). Rujukan primer: ISO 10075-3 (pengukuran beban kerja mental); Hart (2006) NASA-TLX; Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengarahkan wawancara menjadi sidang pencarian kesalahan sehingga narasumber bersikap defensif dan menyembunyikan informasi berharga.</p>

  </details>

  <details>
  <summary><h3>D. Pengumpulan data KPI ergonomi kognitif dan indikator dini</h3></summary>

<p><strong>Catatan:</strong> Subbab 15D berfokus pada pengumpulan data kpi ergonomi kognitif dan indikator dini sebagai bagian operasional dari kerangka Bab 15, menghubungkan konsep Bab 15C (Wawancara terstruktur dan metode Critical Decision Method (CDM)) menuju penerapan pada Bab 15E (Prioritas intervensi berdasarkan efektivitas dan biaya).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi indikator dini (leading) dan indikator akhir (lagging) untuk memantau efektivitas program.</p>

  <h4>Poin bahasan</h4>
  <p>Menunggu terjadinya kecelakaan (<em>lagging indicator</em>) tidak cukup untuk mencegah kegagalan kognitif. Perusahaan memerlukan indikator dini seperti kepatuhan KPI laju alarm, rasio jam lembur, ketuntasan daftar periksa handover, dan jumlah laporan <em>near miss</em>.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Leading indicator</em>: metrik proaktif kondisi sistem yang memprediksi risiko ke depan. <em>Lagging indicator</em>: metrik hasil kejadian yang sudah terjadi (cedera, kerusakan alat, salah batch).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penetapan dasbor K3 kognitif: (1) pilih maksimal 5–6 indikator bermakna; (2) tetapkan ambang batas hijau/kuning/merah; (3) tinjau bersama tim operasi setiap bulan dan pastikan setiap angka merah memicu aksi perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: naiknya persentase lembur malam dari 8% menjadi 22% selama dua bulan berturut-turut menjadi peringatan dini risiko kelelahan sebelum angka kesalahan produksi meningkat. Latihan: pilih dua <em>leading</em> dan dua <em>lagging indicator</em> untuk area ruang kendali.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 15D membatasi bahasan secara khusus pada <em>Pengumpulan data KPI ergonomi kognitif dan indikator dini</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 15C (Wawancara terstruktur dan metode Critical Decision Method (CDM)), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 15E (Prioritas intervensi berdasarkan efektivitas dan biaya); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menyambung Bab 8B (KPI alarm) dan Bab 10F (indikator jadwal). Rujukan primer: ISO 10075-3 (pengukuran beban kerja mental); Hart (2006) NASA-TLX; Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengumpulkan terlalu banyak metrik hingga tidak ada yang benar-benar ditinjau atau ditindaklanjuti secara berkala.</p>

  </details>

  <details>
  <summary><h3>E. Prioritas intervensi berdasarkan efektivitas dan biaya</h3></summary>

<p><strong>Catatan:</strong> Subbab 15E berfokus pada prioritas intervensi berdasarkan efektivitas dan biaya sebagai bagian operasional dari kerangka Bab 15, menghubungkan konsep Bab 15D (Pengumpulan data KPI ergonomi kognitif dan indikator dini) menuju penerapan pada Bab 16.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan perbaikan menggunakan matriks dampak keselamatan versus kemudahan pelaksanaan.</p>

  <h4>Poin bahasan</h4>
  <p>Rekomendasi audit harus diurutkan agar sumber daya terbatas menghasilkan pengurangan risiko terbesar lebih dulu. Perbaikan desain fisik sederhana, pelabelan jelas, dan penataan ulang alarm pengganggu sering memberikan dampak cepat dengan biaya rendah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Quick wins</em>: perbaikan berdampak tinggi dengan usaha implementasi rendah (mis. pembaruan label dan daftar periksa). <em>Proyek struktural</em>: perubahan desain layar penuh atau penambahan staf shift yang membutuhkan perencanaan anggaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan rencana aksi: (1) kelompokkan setiap temuan ke kategori dampak keselamatan (Tinggi/Sedang/Rendah) dan usaha (Cepat/Menengah/Panjang); (2) tetapkan penanggung jawab tunggal dan tenggat terukur; (3) verifikasi kembali setelah implementasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghapus 15 alarm pengganggu yang selalu aktif adalah <em>quick win</em> berdampak besar dibanding langsung merenovasi seluruh ruang kendali. Latihan: kelompokkan empat temuan audit ke kategori <em>quick win</em> atau proyek struktural.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 15E membatasi bahasan secara khusus pada <em>Prioritas intervensi berdasarkan efektivitas dan biaya</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 15D (Pengumpulan data KPI ergonomi kognitif dan indikator dini), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 16; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menjembatani hasil audit Bab 15 ke studi kasus terpadu di Bab 16–18. Rujukan primer: ISO 10075-3 (pengukuran beban kerja mental); Hart (2006) NASA-TLX; Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat daftar panjang rekomendasi tanpa penanggung jawab, tenggat waktu, maupun urutan prioritas risiko.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus: Ruang Kendali Proses dan Alarm Flood</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan konsep beban kerja mental, teori deteksi sinyal, alarm IEC 62682, dan interaksi otomasi dalam skenario ruang kendali.</p>

  <details>
  <summary><h3>A. Profil kasus dan analisis data log alarm pra-intervensi</h3></summary>

<p><strong>Catatan:</strong> Subbab 16A berfokus pada profil kasus dan analisis data log alarm pra-intervensi sebagai bagian operasional dari kerangka Bab 16, menghubungkan konsep Bab 15 menuju penerapan pada Bab 16B (Identifikasi active failures dan latent conditions pada insiden trip).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kondisi awal ruang kendali berdasarkan log laju alarm, rasio gangguan palsu, dan laporan operator.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam kasus sintetis ruang kendali pengolahan kimia, dua operator mengeluhkan sering kewalahan saat transisi beban. Audit 7 hari menemukan total 4.200 alarm per posisi operator (rata-rata 600 alarm/hari, atau 25 alarm/jam) dengan 62% di antaranya berasal dari hanya 12 alarm berulang tanpa kebutuhan aksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Data dasar kasus: laju harian $\lambda_{24j} = 600\,\text{alarm/hari}$ (2 kali lipat batas maksimum 300/hari dan 4 kali lipat target 150/hari menurut IEC 62682); laju 10 menit $\lambda_{10m} = 4{,}17$ alarm/10 menit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap diagnosis: (1) pisahkan alarm <em>nuisance</em> dari alarm sah; (2) petakan distribusi jam paling padat (biasanya saat pergantian shift dan transisi mode); (3) cocokkan dengan catatan keterlambatan respons operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena 62% alarm tidak memerlukan tindakan (sekitar 372 alarm/hari), penghapusan dan penyetelan ulang 12 sumber utama saja berpotensi memangkas beban harian dari 600 menjadi sekitar 228 alarm/hari (turun ke bawah batas maksimum 300/hari). Latihan: hitung berapa alarm lagi yang perlu dirasionalisasi untuk mencapai target 150 alarm/hari.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 16A membatasi bahasan secara khusus pada <em>Profil kasus dan analisis data log alarm pra-intervensi</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Definisi dasar alarm flood, ambang laju alarm, dan filosofi alarm diserahkan kembali ke Bab 8 (IEC 62682:2022) tanpa diulang di sini. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 15, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 16B (Identifikasi active failures dan latent conditions pada insiden trip); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan metode Bab 8B–C dan Bab 6E berdasarkan IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2), selaras ANSI/ISA-18.2 tentang manajemen sistem alarm industri proses.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membeli layar monitor tambahan lebih banyak tanpa memangkas jumlah alarm pengganggu yang masuk.</p>

  </details>

  <details>
  <summary><h3>B. Identifikasi active failures dan latent conditions pada insiden trip</h3></summary>

<p><strong>Catatan:</strong> Subbab 16B berfokus pada identifikasi active failures dan latent conditions pada insiden trip sebagai bagian operasional dari kerangka Bab 16, menghubungkan konsep Bab 16A (Profil kasus dan analisis data log alarm pra-intervensi) menuju penerapan pada Bab 16C (Intervensi rasionalisasi alarm dan pembaruan tampilan tren).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurai kejadian gangguan proses menjadi rantai kegagalan aktif dan lubang laten menggunakan model Keju Swiss.</p>

  <h4>Poin bahasan</h4>
  <p>Saat terjadi trip pompa pendingin sekunder, 19 alarm berbunyi dalam 4 menit (<em>alarm flood</em>). Operator terlambat menyadari suhu reaktor naik karena layar daftar alarm menutupi grafik tren utama dan dua alarm kritis memiliki warna serupa dengan peringatan rutin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lubang laten teridentifikasi: (1) tidak ada pemilahan prioritas alarm yang disiplin; (2) tampilan daftar alarm menimpa jendela grafik tren; (3) belum pernah ada latihan badai alarm pada simulator; (4) staf malam tidak cukup untuk membagi tugas diagnosis dan komunikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah rekonstruksi: (1) urutkan peristiwa menurut cap waktu log; (2) catat aksi operator beserta informasi yang tampak di layar saat itu; (3) hubungkan tiap kekeliruan dengan kondisi laten sistemik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tindakan operator mematikan bunyi alarm tanpa membaca penyebab induk adalah kegagalan aktif, sedangkan tidak adanya hierarki warna dan tata letak jendela tertutup adalah lubang laten rancangan. Latihan: sebutkan dua perbaikan teknis dan dua perbaikan administratif untuk mencegah pengulangan.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 16B membatasi bahasan secara khusus pada <em>Identifikasi active failures dan latent conditions pada insiden trip</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Definisi dasar alarm flood, ambang laju alarm, dan filosofi alarm diserahkan kembali ke Bab 8 (IEC 62682:2022) tanpa diulang di sini. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 16A (Profil kasus dan analisis data log alarm pra-intervensi), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 16C (Intervensi rasionalisasi alarm dan pembaruan tampilan tren); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan model Reason dari Bab 5 pada konteks ruang kendali nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan insiden hanya karena operator kurang sigap saat menerima 19 alarm dalam 4 menit.</p>

  </details>

  <details>
  <summary><h3>C. Intervensi rasionalisasi alarm dan pembaruan tampilan tren</h3></summary>

<p><strong>Catatan:</strong> Subbab 16C berfokus pada intervensi rasionalisasi alarm dan pembaruan tampilan tren sebagai bagian operasional dari kerangka Bab 16, menghubungkan konsep Bab 16B (Identifikasi active failures dan latent conditions pada insiden trip) menuju penerapan pada Bab 16D (Evaluasi pasca-intervensi: laju alarm, NASA-TLX, dan waktu respons).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kombinasi penyederhanaan alarm dan perbaikan tata letak visual tanpa mengganggu fungsi keselamatan.</p>

  <h4>Poin bahasan</h4>
  <p>Tim gabungan Operasi, K3, dan Otomasi melakukan rasionalisasi atas 12 alarm paling aktif: menghapus duplikat, menambah penanda mode saat unit mati (sehingga alarm tidak berbunyi saat pemeliharaan), dan memastikan grafik tren utama selalu tampak di layar terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan konseptual: (1) pemisahan jendela grafik tren dari daftar alarm; (2) distribusi ulang prioritas menjadi ~80% rendah, ~15% sedang, ~5% tinggi; (3) pemakaian latar belakang netral dengan warna tegas khusus alarm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah implementasi aman: (1) dokumentasikan setiap perubahan pada <em>Management of Change</em>; (2) uji coba terlebih dahulu di simulator bersama operator shift; (3) berikan penjelasan singkat alasan tiap perubahan kepada seluruh tim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah rasionalisasi, alarm 'tekanan rendah saat pompa mati untuk perawatan' tidak lagi membombardir layar sehingga operator dapat memfokuskan perhatian pada parameter unit yang benar-benar beroperasi. Latihan: usulkan cara menyusun layar ganda agar tren dan daftar alarm tidak saling menutupi.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 16C membatasi bahasan secara khusus pada <em>Intervensi rasionalisasi alarm dan pembaruan tampilan tren</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 16B (Identifikasi active failures dan latent conditions pada insiden trip), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 16D (Evaluasi pasca-intervensi: laju alarm, NASA-TLX, dan waktu respons); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Memadukan Bab 8E, Bab 11B, dan Bab 11D. Rujukan primer: IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2); ANSI/ISA-18.2; Reason (1990); Hart (2006) NASA-TLX.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan alarm keselamatan penting tanpa persetujuan analisis risiko hanya demi menurunkan angka KPI bulanan.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi pasca-intervensi: laju alarm, NASA-TLX, dan waktu respons</h3></summary>

<p><strong>Catatan:</strong> Subbab 16D berfokus pada evaluasi pasca-intervensi: laju alarm, nasa-tlx, dan waktu respons sebagai bagian operasional dari kerangka Bab 16, menghubungkan konsep Bab 16C (Intervensi rasionalisasi alarm dan pembaruan tampilan tren) menuju penerapan pada Bab 16E (Pelajaran lintas industri bagi ruang operasi selain proses kimia).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keberhasilan perbaikan ergonomi kognitif dengan membandingkan data sebelum dan sesudah intervensi.</p>

  <h4>Poin bahasan</h4>
  <p>Satu bulan pasca-perubahan, pemantauan menunjukkan penurunan laju alarm rata-rata dari 600 menjadi 135 alarm/hari (zona sangat dapat diterima IEC 62682), skor NASA-TLX transisi turun dari 74 menjadi 48, dan rata-rata waktu tanggap pada alarm prioritas tinggi membaik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Triangulasi hasil: perbaikan terbukti tidak hanya pada perasaan nyaman subjektif, tetapi juga pada metrik sistem (laju alarm) dan kinerja waktu tanggap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap pemeliharaan berkelanjutan: (1) jalankan tinjauan KPI alarm bulanan; (2) cegah penambahan kembali alarm tanpa prosedur persetujuan; (3) catat umpan balik baru pada rapat keselamatan triwulanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun terjadi satu gangguan listrik singkat, jumlah alarm selama 10 menit turun dari 19 menjadi 6 berkat peredaman alarm pengganggu dan kejelasan prioritas. Latihan: sebutkan satu risiko yang mungkin muncul 6 bulan kemudian jika audit rutin dihentikan.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 16D membatasi bahasan secara khusus pada <em>Evaluasi pasca-intervensi: laju alarm, NASA-TLX, dan waktu respons</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 16C (Intervensi rasionalisasi alarm dan pembaruan tampilan tren), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 16E (Pelajaran lintas industri bagi ruang operasi selain proses kimia); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan triangulasi Bab 3F dan indikator Bab 15D. Rujukan primer: IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2); ANSI/ISA-18.2; Reason (1990); Hart (2006) NASA-TLX.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap proyek selesai setelah hari peluncuran tanpa menjadwalkan pemantauan laju alarm agar tidak kembali membengkak.</p>

  </details>

  <details>
  <summary><h3>E. Pelajaran lintas industri bagi ruang operasi selain proses kimia</h3></summary>

<p><strong>Catatan:</strong> Subbab 16E berfokus pada pelajaran lintas industri bagi ruang operasi selain proses kimia sebagai bagian operasional dari kerangka Bab 16, menghubungkan konsep Bab 16D (Evaluasi pasca-intervensi: laju alarm, NASA-TLX, dan waktu respons) menuju penerapan pada Bab 17.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan prinsip pengendalian alarm flood ke fasilitas energi, pengolahan air, dan pusat data.</p>

  <h4>Poin bahasan</h4>
  <p>Masalah kelelahan alarm tidak eksklusif milik industri kimia. Pembangkit listrik, instalasi pengolahan air, maupun ruang pemantau jaringan server menghadapi tantangan identik: batas perhatian manusia tetap sekitar 1–2 peringatan per 10 menit saat harus melakukan diagnosis bermutu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip universal: setiap peringatan harus relevan, dapat ditindaklanjuti, diprioritaskan jelas, dan dibatasi lajunya sesuai kapasitas kognitif manusia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Adaptasi lintas sektor: (1) petakan siapa peran penanggung jawab respons pertama; (2) pisahkan log otomatis dari alarm tindakan manusia; (3) evaluasi performa alarm pada jam terpadat dan malam hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pusat data yang mengarahkan ribuan notifikasi status server ke satu kotak masuk utama membuat peringatan suhu kritis ruang pendingin terlewat. Pemisahan kanal prioritas menyelesaikan akar masalah. Latihan: terapkan prinsip ini ke satu sistem peringatan di luar industri kimia.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 16E membatasi bahasan secara khusus pada <em>Pelajaran lintas industri bagi ruang operasi selain proses kimia</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 16D (Evaluasi pasca-intervensi: laju alarm, NASA-TLX, dan waktu respons), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 17; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan transferabilitas standar IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2), selaras ANSI/ISA-18.2 tentang manajemen sistem alarm industri proses dan ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sektor non-kimia bebas dari risiko alarm fatigue hanya karena bahaya fisiknya berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus: Manajemen Shift dan Pencegahan Fatigue Manufaktur</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan penerapan fisiologi sirkadian, perhitungan utang tidur, serah terima shift, dan FRMS pada lini manufaktur berkecepatan tinggi.</p>

  <details>
  <summary><h3>A. Profil kasus jadwal lama dan tren kesalahan shift malam</h3></summary>

<p><strong>Catatan:</strong> Subbab 17A berfokus pada profil kasus jadwal lama dan tren kesalahan shift malam sebagai bagian operasional dari kerangka Bab 17, menghubungkan konsep Bab 16 menuju penerapan pada Bab 17B (Perancangan ulang jadwal ke rotasi maju cepat).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan peningkatan cacat kualitas dan insiden ringan dengan pola rotasi shift serta akumulasi lembur.</p>

  <h4>Poin bahasan</h4>
  <p>Sebuah pabrik komponen presisi menjalankan sistem 3 shift dengan rotasi mundur mingguan (Malam–Sore–Pagi) dan lembur akhir pekan rutin. Data 6 bulan menunjukkan 68% kesalahan pencatatan batch dan 72% kejadian nyaris celaka terjadi pada rentang pukul 02.00–05.30.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik rawan jadwal lama: (1) rotasi mundur dengan jeda transisi pendek; (2) 6 malam kerja berturut-turut; (3) puncak kesalahan bertepatan langsung dengan jendela kerentanan sirkadian (WOCL).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap diagnosis data: (1) plot frekuensi kesalahan dan insiden per jam dalam 24 jam (normalisasi terhadap jumlah jam kerja tiap shift); (2) hitung rata-rata tidur pekerja pada blok malam; (3) identifikasi hari paling rawan dalam seminggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lonjakan kesalahan tajam pada malam ke-4 hingga malam ke-6 mengindikasikan akumulasi utang tidur berperan besar di atas efek jam biologis semata. Latihan: jelaskan mengapa laju kesalahan harus dinormalisasi terhadap jumlah staf bertugas tiap shift.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 17A membatasi bahasan secara khusus pada <em>Profil kasus jadwal lama dan tren kesalahan shift malam</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 16, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 17B (Perancangan ulang jadwal ke rotasi maju cepat); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan konsep Bab 9A, Bab 9C, dan Bab 10A. Rujukan primer: ISO 10075-1:2017; ISO/FDIS 10075-2; prinsip FRMS dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan kedisiplinan pekerja shift malam tanpa melihat bahwa puncak kesalahan hampir selalu jatuh di WOCL dan hari malam terakhir.</p>

  </details>

  <details>
  <summary><h3>B. Perancangan ulang jadwal ke rotasi maju cepat</h3></summary>

<p><strong>Catatan:</strong> Subbab 17B berfokus pada perancangan ulang jadwal ke rotasi maju cepat sebagai bagian operasional dari kerangka Bab 17, menghubungkan konsep Bab 17A (Profil kasus jadwal lama dan tren kesalahan shift malam) menuju penerapan pada Bab 17C (Pembaruan prosedur handover dan penjadwalan tugas kritis).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun perubahan jadwal yang memperpanjang waktu pemulihan dan memangkas akumulasi utang tidur.</p>

  <h4>Poin bahasan</h4>
  <p>Tim perencana kerja merancang ulang jadwal dari rotasi mundur 6 malam menjadi rotasi maju cepat (2 Pagi – 2 Sore – 2 Malam – 4 Libur) atau siklus serupa yang menjamin jeda minimal 11 jam antar-shift serta dua malam pemulihan penuh setelah blok malam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target perubahan: memangkas jumlah malam berturut-turut dari 6 menjadi 2, menghapus transisi <em>quick return</em>, dan melindungi hari libur dari panggilan lembur berulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap transisi perubahan jadwal: (1) libatkan perwakilan pekerja untuk menilai dampak keluarga dan transportasi; (2) uji coba selama 3 bulan; (3) pantau kepuasan pekerja bersamaan dengan metrik kesalahan kualitas.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan hanya 2 shift malam berturut-turut (defisit tidur ~2,5 jam/hari), total utang tidur maksimal sebelum masa libur panjang turun drastis dari ~15 jam menjadi ~5 jam. Latihan: hitung selisih waktu tidur pemulihan yang dibutuhkan antara blok 6 malam vs 2 malam. Dengan notasi defisit kumulatif Bab 9C: $D_6 = 6 \times 2{,}5 = 15{,}0\,\text{jam}$ dibanding $D_2 = 2 \times 2{,}5 = 5{,}0\,\text{jam}$ (penurunan utang tidur puncak sebesar 10,0 jam).</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 17B membatasi bahasan secara khusus pada <em>Perancangan ulang jadwal ke rotasi maju cepat</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 17A (Profil kasus jadwal lama dan tren kesalahan shift malam), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 17C (Pembaruan prosedur handover dan penjadwalan tugas kritis); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menyambung Bab 10A–B dan perhitungan utang tidur Bab 9C. Rujukan primer: ISO 10075-1:2017; ISO/FDIS 10075-2; prinsip FRMS dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan jadwal baru secara sepihak tanpa mendiskusikan kesiapan transportasi dan penyesuaian jam istirahat makan.</p>

  </details>

  <details>
  <summary><h3>C. Pembaruan prosedur handover dan penjadwalan tugas kritis</h3></summary>

<p><strong>Catatan:</strong> Subbab 17C berfokus pada pembaruan prosedur handover dan penjadwalan tugas kritis sebagai bagian operasional dari kerangka Bab 17, menghubungkan konsep Bab 17B (Perancangan ulang jadwal ke rotasi maju cepat) menuju penerapan pada Bab 17D (Pengawasan kesehatan tidur dan kebijakan lapor kelelahan tanpa sanksi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeser tugas presisi tinggi keluar dari jendela WOCL dan menstandarkan serah terima antar-tim.</p>

  <h4>Poin bahasan</h4>
  <p>Selain mengubah pola shift, perusahaan memindahkan kalibrasi presisi dan pembersihan berisiko tinggi ke awal shift pagi (08.00–11.00). Proses serah terima shift malam-ke-pagi diformalkan selama 15 menit tumpang tindih dengan daftar periksa tertulis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Intervensi tambahan: tumpang tindih shift 15 menit untuk komunikasi dua arah (<em>closed-loop</em>) dan penandaan jelas status produk tertunda di papan kendali visual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) ukur berapa banyak gangguan muncul akibat informasi tak tersampaikan saat pergantian shift; (2) tinjau ulang isi daftar periksa setiap 3 bulan agar tetap ringkas dan relevan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan penggantian mata pisau presisi dari pukul 03.30 ke pukul 09.00 menurunkan jumlah kesalahan pemasangan sekaligus mempercepat waktu henti karena pekerja lebih segar. Latihan: tentukan dua aktivitas di shift malam yang sebaiknya digeser ke shift siang.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 17C membatasi bahasan secara khusus pada <em>Pembaruan prosedur handover dan penjadwalan tugas kritis</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 17B (Perancangan ulang jadwal ke rotasi maju cepat), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 17D (Pengawasan kesehatan tidur dan kebijakan lapor kelelahan tanpa sanksi); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Mengintegrasikan Bab 10C dan Bab 12D. Rujukan primer: ISO 10075-1:2017; ISO/FDIS 10075-2; prinsip FRMS dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan waktu tumpang tindih serah terima shift demi penghematan menit upah hingga memicu celah miskomunikasi mahal.</p>

  </details>

  <details>
  <summary><h3>D. Pengawasan kesehatan tidur dan kebijakan lapor kelelahan tanpa sanksi</h3></summary>

<p><strong>Catatan:</strong> Subbab 17D berfokus pada pengawasan kesehatan tidur dan kebijakan lapor kelelahan tanpa sanksi sebagai bagian operasional dari kerangka Bab 17, menghubungkan konsep Bab 17C (Pembaruan prosedur handover dan penjadwalan tugas kritis) menuju penerapan pada Bab 17E (Evaluasi dampak 6 bulan dan penyesuaian berkelanjutan).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pentingnya kanal pelaporan <em>fit-for-duty</em> yang aman untuk menangkap kebocoran Lapis 2 FRMS.</p>

  <h4>Poin bahasan</h4>
  <p>Program FRMS melatih pengawas mengenali tanda dini kelelahan dan menyediakan mekanisme rahasia bagi pekerja yang mengalami insomnia atau keadaan darurat keluarga sehingga tidak sempat tidur. Pekerja sementara dialihkan ke tugas berisiko rendah tanpa hukuman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Fatigue buddy system</em>: saling pantau antar-rekan kerja selama jam rawan 02.00–05.30 untuk menangkap tanda mengantuk berat atau kekeliruan berulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penerapan budaya aman: (1) sosialisasikan kebijakan secara berkala; (2) sediakan air minum, pencahayaan segar, dan ruang istirahat layak; (3) catat laporan secara agregat untuk memantau efektivitas jadwal tanpa menghakimi individu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang operator melapor hanya tidur 2 jam karena anaknya dirawat; ia dipindahkan dari mesin press ke tugas pengemasan ringan hari itu. Latihan: jelaskan potensi risiko jika pekerja merasa takut melapor kurang tidur.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 17D membatasi bahasan secara khusus pada <em>Pengawasan kesehatan tidur dan kebijakan lapor kelelahan tanpa sanksi</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 17C (Pembaruan prosedur handover dan penjadwalan tugas kritis), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 17E (Evaluasi dampak 6 bulan dan penyesuaian berkelanjutan); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menyambung Bab 5D (just culture) dan Bab 10D (FRMS). Rujukan primer: ISO 10075-1:2017; ISO/FDIS 10075-2; prinsip FRMS dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan pelaporan kelelahan sebagai alasan pemotongan kinerja sehingga pekerja memilih menyembunyikan rasa kantuknya.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi dampak 6 bulan dan penyesuaian berkelanjutan</h3></summary>

<p><strong>Catatan:</strong> Subbab 17E berfokus pada evaluasi dampak 6 bulan dan penyesuaian berkelanjutan sebagai bagian operasional dari kerangka Bab 17, menghubungkan konsep Bab 17D (Pengawasan kesehatan tidur dan kebijakan lapor kelelahan tanpa sanksi) menuju penerapan pada Bab 18.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai keberhasilan perubahan jadwal melalui penurunan insiden, perbaikan kualitas, dan tren ketidakhadiran.</p>

  <h4>Poin bahasan</h4>
  <p>Enam bulan setelah penerapan kombinasi rotasi maju cepat, pergeseran tugas kritis, handover terstruktur, dan kebijakan lapor aman, kejadian salah batch di shift malam turun signifikan serta keluhan lelah kronis berkurang. Kunci keberhasilan adalah pengendalian lembur agar pola baru tidak rusak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator keberhasilan: laju kesalahan ternormalisasi, kejadian nyaris celaka pada WOCL, kepatuhan waktu istirahat ≥ 11 jam, dan umpan balik kelelahan pekerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus tinjauan: (1) evaluasi KPI triwulanan; (2) audit apakah jam lembur mulai memakan jatah libur pemulihan; (3) sesuaikan kapasitas staf cadangan saat musim produksi puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika permintaan pesanan naik 20%, manajemen memilih menambah pekerja sementara terlatih alih-alih memangkas libur pemulihan tim tetap. Latihan: rancang indikator evaluasi 3 bulan untuk uji coba jadwal baru.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 17E membatasi bahasan secara khusus pada <em>Evaluasi dampak 6 bulan dan penyesuaian berkelanjutan</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 17D (Pengawasan kesehatan tidur dan kebijakan lapor kelelahan tanpa sanksi), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 18; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menutup studi kasus Bab 17 dan menghubungkan Bab 15D. Rujukan primer: ISO 10075-1:2017; ISO/FDIS 10075-2; prinsip FRMS dan Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan jadwal hanya dari penghematan biaya lembur tanpa memantau angka cacat produk dan keselamatan kerja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus: Ergonomi Kognitif dalam Pemeliharaan dan LOTO</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan konsep memori kerja, pencegahan lupa prospektif, komunikasi tertutup, dan error tolerance pada kegiatan pemeliharaan berisiko tinggi.</p>

  <details>
  <summary><h3>A. Risiko kognitif saat prosedur Lockout/Tagout (LOTO) multi-sumber</h3></summary>

<p><strong>Catatan:</strong> Subbab 18A berfokus pada risiko kognitif saat prosedur lockout/tagout (loto) multi-sumber sebagai bagian operasional dari kerangka Bab 18, menghubungkan konsep Bab 17 menuju penerapan pada Bab 18B (Daftar periksa eksekusi dan pencegahan lupa akibat interupsi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sumber lupa dan salah isolasi ketika teknisi harus memutus banyak sumber energi sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>Isolasi energi (<em>Lockout/Tagout</em>) sering dilakukan di ruang sempit, bising, penuh pipa berdekatan, dan di bawah tekanan produksi agar mesin segera hidup kembali. Lupa satu sumber energi tersimpan atau salah mengunci katup sebelah adalah contoh klasik <em>lapse</em> dan <em>slip</em> berkonsekuensi fatal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Zero energy state</em>: kondisi ketika seluruh sumber energi (listrik, hidrolik, pneumatik, gravitasi, termal) telah diisolasi dan dilepas tekanannya serta diverifikasi langsung (<em>try-out</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit kognitif LOTO: (1) periksa kejelasan dan kesamaan nama antara peta isolasi dengan label fisik di lapangan; (2) identifikasi risiko interupsi saat pemasangan gembok; (3) pastikan tahap pengujian ulang (<em>test before touch</em>) terpisah secara sadar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pompa paralel A dan B, label kedua pipa tertutup debu tebal sehingga teknisi mengunci katup A sementara ia membuka flensa B. Latihan: sebutkan dua pemicu <em>slip</em> dan dua pemicu <em>lapse</em> pada LOTO.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 18A membatasi bahasan secara khusus pada <em>Risiko kognitif saat prosedur Lockout/Tagout (LOTO) multi-sumber</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 17, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 18B (Daftar periksa eksekusi dan pencegahan lupa akibat interupsi); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 2C (interupsi) dan Bab 4A (slip/lapse); rujukan Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai keselamatan LOTO hanya dari ketersediaan gembok tanpa memastikan keterbacaan label fisik dan ketenangan pelaksanaan.</p>

  </details>

  <details>
  <summary><h3>B. Daftar periksa eksekusi dan pencegahan lupa akibat interupsi</h3></summary>

<p><strong>Catatan:</strong> Subbab 18B berfokus pada daftar periksa eksekusi dan pencegahan lupa akibat interupsi sebagai bagian operasional dari kerangka Bab 18, menghubungkan konsep Bab 18A (Risiko kognitif saat prosedur Lockout/Tagout (LOTO) multi-sumber) menuju penerapan pada Bab 18C (Verifikasi independen dan komunikasi tim pemeliharaan-operasi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang daftar periksa titik-demi-titik (step-by-step checkoff) yang tahan terhadap interupsi di lapangan.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar periksa LOTO tidak boleh sekadar daftar panjang yang ditandai sekaligus setelah selesai bekerja. Setiap langkah isolasi dan pembuangan energi sisa harus diberi tanda segera setelah fisik dikunci dan diuji.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Read-do checklist</em>: panduan langkah yang dibaca dan dikerjakan satu per satu secara berurutan (berbeda dari <em>do-confirm</em> yang dijalankan dari hafalan lalu diperiksa di akhir).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip daftar periksa efektif: (1) gunakan kalimat tindakan pendek dan nomor jelas; (2) cantumkan nomor tag fisik persis sama dengan pelat lapangan; (3) tandai titik berhenti wajib (<em>hold point</em>) untuk verifikasi tekanan nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teknisi yang dipanggil menjawab telepon di tengah urutan isolasi tetap dapat melanjutkan tepat dari kotak centang terakhir tanpa mengandalkan ingatan sementara. Latihan: ubah tiga kalimat prosedur LOTO naratif menjadi format <em>read-do checklist</em>.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 18B membatasi bahasan secara khusus pada <em>Daftar periksa eksekusi dan pencegahan lupa akibat interupsi</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 18A (Risiko kognitif saat prosedur Lockout/Tagout (LOTO) multi-sumber), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 18C (Verifikasi independen dan komunikasi tim pemeliharaan-operasi); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan mitigasi keterbatasan memori kerja di Bab 2C. Rujukan primer: Reason (1990), Human Error, ISBN 978-0-521-31419-0; ISO 11064-4:2013; Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi seluruh kolom centang daftar periksa di kantor sebelum atau sesudah pekerjaan selesai demi formalitas administrasi.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi independen dan komunikasi tim pemeliharaan-operasi</h3></summary>

<p><strong>Catatan:</strong> Subbab 18C berfokus pada verifikasi independen dan komunikasi tim pemeliharaan-operasi sebagai bagian operasional dari kerangka Bab 18, menghubungkan konsep Bab 18B (Daftar periksa eksekusi dan pencegahan lupa akibat interupsi) menuju penerapan pada Bab 18D (Penandaan visual lapangan dan kesesuaian label dengan P&ID).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pemeriksaan silang dua pihak dan komunikasi tertutup saat serah terima peralatan berenergi.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam pemeliharaan multi-disiplin (mekanik, listrik, instrumen, operasi), kesalahan koordinasi sering terjadi saat uji coba (<em>re-energizing</em>). Serah terima fisik kunci bersama (<em>group lock box</em>) disertai komunikasi <em>closed-loop</em> memastikan tidak ada pekerja tersisa di zona bahaya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Group lock box</em>: kotak kunci terpusat di mana kunci isolasi utama disimpan dan setiap teknisi memasang gembok pribadinya sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koordinasi aman: (1) rapatkan tim singkat pra-pekerjaan; (2) tunjuk satu pemimpin isolasi tunggal; (3) gunakan konfirmasi pengulangan verbal saat semua gembok dilepas sebelum energi dipulihkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu tim instrumen masih memeriksa sensor saat operator mengira seluruh pekerjaan mekanik telah selesai. Gembok pribadi di <em>group lock box</em> menjadi penghalang fisik mutlak terhadap penyalaan dini. Latihan: tuliskan alur dialog <em>closed-loop</em> sebelum menyalakan kembali motor kompresor.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 18C membatasi bahasan secara khusus pada <em>Verifikasi independen dan komunikasi tim pemeliharaan-operasi</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Definisi konseptual closed-loop communication dan mekanisme kesalahan komunikasi dasar diserahkan kembali ke Bab 12D tanpa diulang di sini. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 18B (Daftar periksa eksekusi dan pencegahan lupa akibat interupsi), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 18D (Penandaan visual lapangan dan kesesuaian label dengan P&ID); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menyambung Bab 5E (defense in depth) dan Bab 12D (closed-loop communication). Rujukan primer: Reason (1990), Human Error, ISBN 978-0-521-31419-0; ISO 11064-4:2013; Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Memercayai pemberitahuan lisan singkat 'area sudah aman' tanpa pengecekan visual gembok pribadi dan daftar nama pekerja.</p>

  </details>

  <details>
  <summary><h3>D. Penandaan visual lapangan dan kesesuaian label dengan P&ID</h3></summary>

<p><strong>Catatan:</strong> Subbab 18D berfokus pada penandaan visual lapangan dan kesesuaian label dengan p&id sebagai bagian operasional dari kerangka Bab 18, menghubungkan konsep Bab 18C (Verifikasi independen dan komunikasi tim pemeliharaan-operasi) menuju penerapan pada Bab 18E (Sintesis pencegahan galat manusia pada pemeliharaan kritis).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat pengodean warna, panah arah aliran, dan foto lokasi isolasi dalam mengurangi beban kognitif.</p>

  <h4>Poin bahasan</h4>
  <p>Pada kondisi darurat atau malam hari, menemukan katup tertentu di tengah labirin pipa menguras perhatian dan memicu kesalahan. Peta isolasi visual yang dilengkapi foto lokasi nyata dan nomor tag tahan cuaca mempercepat identifikasi secara akurat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Tag matching</em>: kesesuaian huruf-demi-huruf antara kode instrumen pada diagram, daftar periksa tertulis, dan pelat fisik di lapangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah peningkatan visual: (1) pasang pelat label tahan panas dan kontras tinggi; (2) cantumkan panah arah aliran dan tanda arah putar buka/tutup; (3) bersihkan atau ganti label yang mulai pudar pada audit rutin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambahkan foto kecil titik katup berwarna kontras pada lembar izin kerja memangkas waktu pencarian dan menurunkan risiko salah kunci pada teknisi baru. Latihan: periksa apakah ada ketidakcocokan kode antara gambar diagram dan lapangan di area kerja Anda.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 18D membatasi bahasan secara khusus pada <em>Penandaan visual lapangan dan kesesuaian label dengan P&ID</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 18C (Verifikasi independen dan komunikasi tim pemeliharaan-operasi), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 18E (Sintesis pencegahan galat manusia pada pemeliharaan kritis); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Selaras dengan prinsip spatial compatibility Bab 11C. Rujukan primer: Reason (1990), Human Error, ISBN 978-0-521-31419-0; ISO 11064-4:2013; Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sebutan lokal informal (mis. 'katup pojok dekat tangga lama') di prosedur tertulis resmi.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis pencegahan galat manusia pada pemeliharaan kritis</h3></summary>

<p><strong>Catatan:</strong> Subbab 18E berfokus pada sintesis pencegahan galat manusia pada pemeliharaan kritis sebagai bagian operasional dari kerangka Bab 18, menghubungkan konsep Bab 18D (Penandaan visual lapangan dan kesesuaian label dengan P&ID) menuju penerapan pada Bab 19.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan desain label, daftar periksa, waktu istirahat, dan verifikasi independen untuk menurunkan risiko tugas perawatan.</p>

  <h4>Poin bahasan</h4>
  <p>Pemeliharaan terencana sering dilakukan tepat saat jadwal penghentian pabrik (<em>turnaround</em>) yang padat lembur dan kelelahan. Perpaduan manajemen kelelahan (FRMS), kejelasan visual lapangan, komunikasi <em>closed-loop</em>, dan <em>group lock box</em> membentuk penghalang berlapis yang tangguh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Turnaround fatigue</em>: lonjakan risiko kelelahan selama periode penghentian pabrik singkat ketika jam kerja dan tekanan jadwal memuncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan persiapan <em>turnaround</em>: (1) rencanakan rotasi tim cadangan untuk tugas kritis malam hari; (2) verifikasi seluruh lembar LOTO visual sebelum penghentian; (3) adakan jeda tinjauan keselamatan singkat setiap awal shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membatasi lembur teknisi pengunci isolasi selama <em>turnaround</em> menjaga fokus verifikasi dan mencegah kecelakaan fatal akibat tergesa-gesa. Latihan: susun tiga aturan wajib perlindungan kognitif untuk pekerjaan pemeliharaan akhir pekan.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 18E membatasi bahasan secara khusus pada <em>Sintesis pencegahan galat manusia pada pemeliharaan kritis</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 18D (Penandaan visual lapangan dan kesesuaian label dengan P&ID), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 19; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menggabungkan Bab 5, Bab 10, Bab 12, dan Bab 15. Rujukan primer: Reason (1990), Human Error, ISBN 978-0-521-31419-0; ISO 11064-4:2013; Wickens et al. (2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Melonggarkan standar LOTO dan batasan jam kerja hanya karena tekanan target waktu menghidupkan kembali pabrik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis, Rujukan Standar Aktif, dan Peta Pengembangan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum keterpaduan ergonomi kognitif dengan kelelahan kerja, menyajikan daftar rujukan primer terverifikasi, serta memberi panduan batas lanjut.</p>

  <details>
  <summary><h3>A. Peta keterpaduan beban mental, galat, alarm, fatigue, dan HMI</h3></summary>

<p><strong>Catatan:</strong> Subbab 19A berfokus pada peta keterpaduan beban mental, galat, alarm, fatigue, dan hmi sebagai bagian operasional dari kerangka Bab 19, menghubungkan konsep Bab 18 menuju penerapan pada Bab 19B (Daftar pustaka primer dan standar internasional terverifikasi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sintesis menyeluruh bagaimana lima pilar ergonomi kognitif saling memengaruhi dalam keselamatan industri.</p>

  <h4>Poin bahasan</h4>
  <p>Kelima pilar buku ini membentuk satu sistem saling terkait: <em>alarm flood</em> menaikkan beban kerja mental; kelelahan menurunkan ketajaman deteksi sinyal ($d'$); antarmuka HMI yang rumit memperparah risiko <em>out-of-the-loop</em>; dan kondisi laten organisasi menyelaraskan seluruh kelemahan tersebut menjadi insiden nyata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerangka integratif: perbaikan berkelanjutan harus menyentuh rancangan tugas, antarmuka, alarm, dan jadwal kerja secara serentak — bukan memperbaiki satu aspek sambil membiarkan empat aspek lainnya rapuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan di tempat kerja: (1) mulai dari audit cepat (Bab 15); (2) selesaikan <em>quick wins</em> alarm dan pelabelan visual; (3) terapkan penjadwalan sehat dan budaya pelaporan adil; (4) ukur dan perbaiki secara berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik yang memperbaiki layar HMI tetapi tetap membiarkan rotasi shift 6 malam berturut-turut masih menghadapi laju kesalahan tinggi pada WOCL. Latihan: buat peta hubungan sebab-akibat sederhana antara lima pilar tersebut pada satu unit kerja pilihan Anda.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 19A membatasi bahasan secara khusus pada <em>Peta keterpaduan beban mental, galat, alarm, fatigue, dan HMI</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 18, sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 19B (Daftar pustaka primer dan standar internasional terverifikasi); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menyatukan seluruh Bab 1 hingga Bab 18 menjadi satu kerangka operasional utuh. Rujukan primer: IEC 62682:2022; ISO 10075-1:2017; ISO/FDIS 10075-2; ISO 9241-110:2020; ISO 11064-4:2013; Wickens et al. (2022); Reason (1990); Hart (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan proyek ergonomi HMI, manajemen alarm, dan K3 shift secara terpisah tanpa saling berbagi temuan risiko.</p>

  </details>

  <details>
  <summary><h3>B. Daftar pustaka primer dan standar internasional terverifikasi</h3></summary>

<p><strong>Catatan:</strong> Subbab 19B berfokus pada daftar pustaka primer dan standar internasional terverifikasi sebagai bagian operasional dari kerangka Bab 19, menghubungkan konsep Bab 19A (Peta keterpaduan beban mental, galat, alarm, fatigue, dan HMI) menuju penerapan pada Bab 19C (Batas disiplin dan rujukan lanjutan ke buku serta bidang terkait).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri literatur utama dan edisi standar aktif yang menjadi landasan teoretis serta praktis seluruh isi buku.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar berikut merangkum buku teks klasik, publikasi primer, serta standar internasional terverifikasi yang digunakan sebagai acuan dalam pengembangan materi ergonomi kognitif dan kelelahan industri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan buku teks dan artikel: (1) Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8; (2) Reason (1990), <em>Human Error</em>, Cambridge University Press, ISBN 978-0-521-31419-0; (3) Hart &amp; Staveland (1988) dan Hart (2006) mengenai metode penilaian beban kerja mental NASA-TLX.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Standar internasional aktif: (1) ISO 10075-1:2017 (prinsip umum &amp; definisi beban kerja mental), ISO 10075-2 (prinsip desain), dan ISO 10075-3 (pengukuran); (2) IEC 62682:2022 ed. 2.0 (ISBN 978-2-8322-6270-2), selaras ANSI/ISA-18.2 tentang manajemen sistem alarm industri proses; (3) ISO 9241-110:2020 (7 prinsip interaksi ergonomi manusia-sistem); (4) ISO 11064 seri (desain ergonomi pusat kendali, Bagian 1–7, termasuk Bagian 4:2013). Periksa pembaruan edisi resmi di katalog ISO atau IEC sebelum menerapkan persyaratan audit formal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menyusun filosofi alarm pabrik, tim merujuk langsung pada dokumen IEC 62682:2022 agar angka tolok ukur laju alarm dan istilah prioritas selaras dengan praktik global. Latihan: cocokkan setiap standar di atas dengan dua bab buku ini yang paling banyak menggunakannya.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 19B membatasi bahasan secara khusus pada <em>Daftar pustaka primer dan standar internasional terverifikasi</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Subbab ini hanya menyajikan sintesis pustaka primer terverifikasi; pembahasan konsep teknis tetap berada di Bab 1 hingga Bab 18. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 19A (Peta keterpaduan beban mental, galat, alarm, fatigue, dan HMI), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 19C (Batas disiplin dan rujukan lanjutan ke buku serta bidang terkait); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi acuan validasi bagi seluruh rujukan di Bab 1–18. Rujukan primer: IEC 62682:2022; ISO 10075-1:2017; ISO/FDIS 10075-2; ISO 9241-110:2020; ISO 11064-4:2013; Wickens et al. (2022); Reason (1990); Hart (2006). Model dua proses tidur mengacu pada prinsip klasik Borbély (1982) untuk Bab 9B, serta pedoman manajemen risiko kelelahan (FRMS) industri untuk Bab 10D dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip standar usang (mis. ISO 9241-110 edisi 2006) tanpa memeriksa revisi terbaru ISO 9241-110:2020.</p>

  </details>

  <details>
  <summary><h3>C. Batas disiplin dan rujukan lanjutan ke buku serta bidang terkait</h3></summary>

<p><strong>Catatan:</strong> Subbab 19C berfokus pada batas disiplin dan rujukan lanjutan ke buku serta bidang terkait sebagai bagian operasional dari kerangka Bab 19, menghubungkan konsep Bab 19B (Daftar pustaka primer dan standar internasional terverifikasi) menuju penerapan pada Bab 19D (Tantangan masa depan: AI pendamping operator dan kerja jarak jauh).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengetahui kapan harus melanjutkan kajian ke bidang otomasi pabrik, psikologi kerja, atau analisis kegagalan teknis.</p>

  <h4>Poin bahasan</h4>
  <p>Buku ini berhenti tepat pada batas rekayasa faktor manusia dan keselamatan operasional pengantar. Pendalaman pengodean HMI/SCADA dan logika PLC berada di rumpun Kontrol Mekatronika dan Robotika; analisis mendalam FMEA/RCA mekanis berada di cabang sebelah; sedangkan psikologi kerja klinis dan konseling penuh berada di bidang 12 PSIKOLOGI.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Batas disiplin</em> menjaga agar buku tetap fokus memberi nilai terapan tinggi bagi insinyur teknik mesin, operasi, dan praktisi K3 tanpa mengulang isi bidang lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan rujukan lanjut: (1) pilih buku PLC/SCADA untuk perancangan skrip alarm dan arsitektur jaringan kontrol; (2) pilih buku FMEA untuk analisis mode kegagalan komponen mekanis; (3) libatkan tenaga kesehatan/psikologi kerja bila menangani gangguan tidur klinis atau konseling individu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah menemukan alarm pengganggu di tahap rasionalisasi, tim K3 menyerahkan spesifikasi teknis <em>deadband</em> dan logika penyaringan kepada insinyur otomasi untuk diimplementasikan. Latihan: tentukan batas peran tim K3 dan tim otomasi pada satu proyek perbaikan ruang kendali.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 19C membatasi bahasan secara khusus pada <em>Batas disiplin dan rujukan lanjutan ke buku serta bidang terkait</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 19B (Daftar pustaka primer dan standar internasional terverifikasi), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 19D (Tantangan masa depan: AI pendamping operator dan kerja jarak jauh); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menjaga keselarasan batas cakupan seluruh repositori buku. Rujukan primer: IEC 62682:2022; ISO 10075-1:2017; ISO/FDIS 10075-2; ISO 9241-110:2020; ISO 11064-4:2013; Wickens et al. (2022); Reason (1990); Hart (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan gangguan tidur klinis pekerja dengan jadwal shift semata tanpa rujukan medis yang sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Tantangan masa depan: AI pendamping operator dan kerja jarak jauh</h3></summary>

<p><strong>Catatan:</strong> Subbab 19D berfokus pada tantangan masa depan: ai pendamping operator dan kerja jarak jauh sebagai bagian operasional dari kerangka Bab 19, menghubungkan konsep Bab 19C (Batas disiplin dan rujukan lanjutan ke buku serta bidang terkait) menuju penerapan pada Bab 19E (Rencana aksi 90 hari penerapan ergonomi kognitif dan FRMS dasar).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang peluang serta risiko kognitif baru dari penerapan sistem rekomendasi berbasis AI dan ruang kendali jarak jauh.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan sistem pendukung keputusan berbasis AI serta operasi terpusat jarak jauh membuka efisiensi baru tetapi juga memperbesar potensi <em>automation bias</em>, kehilangan isyarat indra langsung dari lapangan (suara/bau mesin), dan beban pemantauan lintas fasilitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Remote operation center</em>: pusat kendali terpusat yang mengawasi beberapa lokasi pabrik jauh melalui jaringan kamera dan sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertanyaan evaluasi sebelum menerapkan sistem baru: (1) apakah AI menjelaskan alasan rekomendasinya secara transparan? (2) bagaimana operator jarak jauh menggantikan isyarat fisik lapangan yang hilang? (3) siapa yang memegang kendali saat jaringan komunikasi terganggu?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengawasan tiga pabrik kecil dari satu ruang kendali pusat menuntut pembatasan tegas laju alarm gabungan agar satu operator tidak mengalami <em>overload</em> dari kejadian serentak di lokasi berbeda. Latihan: identifikasi dua tantangan ergonomi kognitif pada pemantauan drone atau robot inspeksi.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 19D membatasi bahasan secara khusus pada <em>Tantangan masa depan: AI pendamping operator dan kerja jarak jauh</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 19C (Batas disiplin dan rujukan lanjutan ke buku serta bidang terkait), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke Bab 19E (Rencana aksi 90 hari penerapan ergonomi kognitif dan FRMS dasar); analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas diskusi otomasi dan transparansi dari Bab 14; rujukan Wickens, Helton, Hollands, &amp; Banbury (2022), <em>Engineering Psychology and Human Performance</em>, ed. ke-5, Routledge, ISBN 978-1-032-01173-8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penambahan layar kamera dan algoritma cerdas otomatis meniadakan batas kapasitas perhatian manusia.</p>

  </details>

  <details>
  <summary><h3>E. Rencana aksi 90 hari penerapan ergonomi kognitif dan FRMS dasar</h3></summary>

<p><strong>Catatan:</strong> Subbab 19E berfokus pada rencana aksi 90 hari penerapan ergonomi kognitif dan frms dasar sebagai bagian operasional dari kerangka Bab 19, menghubungkan konsep Bab 19D (Tantangan masa depan: AI pendamping operator dan kerja jarak jauh) menuju penerapan pada implementasi lapangan dan buku lanjutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tahapan praktis 90 hari pertama untuk memulai perbaikan ergonomi kognitif dan kelelahan di fasilitas kerja.</p>

  <h4>Poin bahasan</h4>
  <p>Perubahan efektif dimulai dari langkah kecil yang terukur. Tiga puluh hari pertama fokus pada pemetaan data dasar; hari 31–60 berfokus pada <em>quick wins</em> alarm, pelabelan, dan handover; hari 61–90 mengevaluasi dampak awal dan menetapkan ritme pemantauan rutin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rencana 90 hari bersifat iteratif dan selalu melibatkan pekerja garis depan sebagai mitra desain (<em>participatory ergonomics</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahapan pelaksanaan: (1) Bulan 1: audit cepat, tarik log alarm dan jam kerja aktual; (2) Bulan 2: perbaiki 10 alarm teratas, standar handover, dan label kritis; (3) Bulan 3: uji coba penguatan budaya lapor kelelahan dan ukur ulang indikator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada akhir hari ke-90, pabrik kecil berhasil memotong alarm pengganggu hingga separuhnya, memperbarui lima label katup membingungkan, dan menerapkan jeda istirahat minimal 11 jam antar-shift. Latihan: tuliskan tiga target konkret 90 hari untuk unit kerja Anda.</p>

  <h4>Batas Cakupan</h4>
<p>Subbab Bab 19E membatasi bahasan secara khusus pada <em>Rencana aksi 90 hari penerapan ergonomi kognitif dan FRMS dasar</em> dalam konteks rekayasa kognitif dan keselamatan kerja. Pembahasan fondasi sebelumnya telah dituntaskan pada Bab 19D (Tantangan masa depan: AI pendamping operator dan kerja jarak jauh), sedangkan kelanjutan prosedur atau evaluasi lanjutannya diserahkan ke implementasi lapangan dan buku lanjutan; analisis fisiologis klinis maupun perancangan ergonomi antropometri fisik murni tetap berada di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
<p>Menutup buku dengan jembatan langsung menuju praktik lapangan berkelanjutan. Rujukan primer: IEC 62682:2022; ISO 10075-1:2017; ISO/FDIS 10075-2; ISO 9241-110:2020; ISO 11064-4:2013; Wickens et al. (2022); Reason (1990); Hart (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun rencana besar berjangka tahunan tanpa satu pun aksi kecil terukur yang selesai pada 30 hari pertama.</p>

  </details>

</details>
