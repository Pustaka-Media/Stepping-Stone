<h1>Perancangan Percobaan: Randomisasi, Blok, dan Replikasi</h1>

<p><strong>Identitas Berkas:</strong> Bidang 01. Matematika &mdash; Cabang 11. Statistika &mdash; Kelompok 06. Perancangan Eksperimen dan Pengendalian Kualitas &mdash; Blueprint Buku 24.</p>
<p><strong>Batas Cakupan:</strong> prinsip perancangan percobaan &mdash; randomisasi, blok, dan replikasi &mdash; beserta faktor, taraf, unit percobaan, pseudoreplikasi, rancangan acak lengkap (RAL), rancangan acak kelompok lengkap (RAKL), rancangan bujur sangkar latin ringkas (RBSL), galat percobaan, penaksiran awal jumlah ulangan, serta kajian kasus lapangan. Analisis komputasional ANOVA satu arah dan uji tindak lanjut menjadi milik Buku 25; ANOVA faktorial dan interaksi menjadi milik Buku 26; pengendalian kualitas statistika menjadi milik Buku 27; penarikan contoh non-eksperimental menjadi milik Buku 33.</p>

<h2>Daftar Bab Buku 24</h2>

<details>
<summary><h2>Bab 1: Gagasan perancangan percobaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan fondasi perancangan percobaan sebagai strategi pengumpulan data terencana untuk memisahkan pengaruh perlakuan dari keragaman latar.</p>

  <details>
  <summary><h3>A. Percobaan terencana versus pengamatan pasif</h3></summary>

  <p><strong>Catatan:</strong> Membedakan studi eksperimental yang memanipulasi perlakuan secara aktif dari studi observasional yang sekadar mencatat keadaan alami.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa manipulasi aktif disertai pengacakan memungkinkan penarikan kesimpulan sebab-akibat yang jauh lebih kuat daripada korelasi semata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ciri studi eksperimental: peneliti menetapkan perlakuan dan mengendalikan penempatannya pada unit.</li><li>Ciri studi observasional: subjek memilih atau menerima kondisi sendiri sehingga rawan variabel perancu (<em>confounder</em>).</li><li>Contoh perbandingan pada riset pertanian dan uji klinik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Perancangan percobaan</em> (<em>design of experiments</em>) adalah rencana terstruktur untuk menetapkan perlakuan pada unit percobaan guna meminimalkan bias dan mengukur variasi acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembeda: (1) periksa apakah peneliti mengintervensi variabel input; (2) cek apakah pengalokasian dilakukan acak; (3) identifikasi potensi faktor perancu yang tidak terkendali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan hasil panen sawah yang kebetulan dipupuk petani berbeda bersifat observasional, sedangkan membagikan dua jenis pupuk secara acak ke 20 petak seragam bersifat eksperimental. Latihan: klasifikasikan tiga skenario riset kesehatan dan industri menjadi eksperimen atau observasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode survei sampel non-eksperimental menjadi milik Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik berangkat seluruh prinsip Fisher pada Bab 4–5 dan pemilihan rancangan Bab 10. <em>Sumber rujukan:</em> Fisher (1935), hlm. 8; Montgomery (2019), Seksi 1.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hubungan sebab-akibat langsung dari data observasional tanpa mengendalikan faktor perancu.</p>

  </details>

  <details>
  <summary><h3>B. Tiga prinsip dasar Fisher: randomisasi, replikasi, blok</h3></summary>

  <p><strong>Catatan:</strong> Merangkum tiga pilar utama rancangan percobaan modern yang saling melengkapi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan fungsi spesifik masing-masing pilar terhadap pencegahan bias, estimasi galat, dan peningkatan ketelitian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Randomisasi: mencegah bias penempatan sistematis dan melandasi asumsi independensi galat.</li><li>Replikasi: menyediakan ulangan sejati untuk menaksir besarnya galat percobaan.</li><li>Pengendalian lokal (<em>blocking</em>): mengelompokkan unit serupa agar variasi lingkungan dapat dipisahkan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga prinsip Fisher (1935): <em>randomization</em> (pengacakan), <em>replication</em> (ulangan), dan <em>local control</em> (pengelompokan/blok).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan awal: pastikan setiap rancangan mencantumkan (1) mekanisme pengacakan, (2) jumlah ulangan $r \ge 2$, dan (3) strategi pengelompokan bila ada gradien lingkungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam uji pengeringan biji kopi di tiga tingkat kelembapan ruang berbeda, ruang menjadi blok, setiap alat uji mendapat urutan acak, dan tiap perlakuan diulang 3 kali per blok. Latihan: identifikasi pilar mana yang hilang jika seluruh sampel perlakuan A diletakkan di rak atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penurunan rumus uji F ANOVA (milik Buku 25–26).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka utama yang dirinci terpisah pada Bab 4, Bab 5, dan Bab 7. <em>Sumber rujukan:</em> Fisher (1935), Bab 2; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengulang banyak kali di lokasi yang sama sudah menggantikan fungsi pengacakan.</p>

  </details>

  <details>
  <summary><h3>C. Tujuan percobaan: perbandingan, penyaringan, dan optimasi</h3></summary>

  <p><strong>Catatan:</strong> Mengelompokkan sasaran utama suatu eksperimen agar struktur rancangan selaras dengan pertanyaan penelitian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca membedakan percobaan perbandingan sederhana dari rancangan penyaringan faktor majemuk atau optimasi respons.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Percobaan perbandingan: menilai apakah beberapa perlakuan berbeda efeknya.</li><li>Penyaringan faktor: memilih sedikit faktor berpengaruh di antara banyak kandidat.</li><li>Optimasi awal: mencari kombinasi kondisi kerja terbaik (tahap lanjut).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sasaran percobaan menentukan jumlah faktor ($k$), jumlah taraf ($a$), serta kompleksitas rancangan yang dibutuhkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perumusan tujuan: (1) tulis satu pertanyaan spesifik; (2) tetapkan variabel respons terukur beserta satuannya; (3) tentukan apakah fokus buku ini (perbandingan 1 faktor atau blok) memadai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan empat formula cat dinding berdasarkan daya lekat (N/mm<sup>2</sup>) adalah percobaan perbandingan satu faktor. Latihan: rumuskan tujuan terukur untuk uji ketahanan kemasan makanan terhadap kelembapan.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan permukaan respons (RSM) dan penyaringan fraksional tidak dibahas pada buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memandu penetapan faktor dan taraf di Bab 2. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.3; Dean, Voss &amp; Draguljić (2017), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai pengumpulan data lapangan sebelum merumuskan pertanyaan perbandingan dan ukuran keberhasilan respons.</p>

  </details>

  <details>
  <summary><h3>D. Variabel respons, faktor terkendali, dan faktor pengganggu</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan jenis variabel yang terlibat dalam satu eksperimen secara konseptual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih identifikasi faktor pengganggu yang dapat dikontrol lewat blok, yang diacak lewat randomisasi, dan yang ditahan konstan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Variabel respons ($Y$): luaran kuantitatif terukur dari tiap unit.</li><li>Faktor perlakuan ($A$): input yang sengaja diubah tarafnya oleh peneliti.</li><li>Faktor pengganggu (<em>nuisance factor</em>): kondisi latar yang memengaruhi $Y$ namun bukan objek utama perbandingan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kategori faktor pengganggu: terukur &amp; terkendali (dikelola lewat blok), terukur namun tak terkendali (kovariat, di luar buku ini), serta tak teramati (dinetralkan lewat randomisasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan: buat tabel tiga kolom berisi <code>Variabel</code>, <code>Peran</code>, dan <code>Cara Kendali</code> (konstan / blok / acak) sebelum membuat denah lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada uji kecepatan larut tablet, waktu larut (detik) adalah respons, jenis bahan pengisi adalah faktor perlakuan, sedangkan teknisi penguji dan suhu air adalah faktor pengganggu. Latihan: petakan tiga jenis variabel pada percobaan daya kecambah benih.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kovarians (ANCOVA) berada di luar cakupan Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan faktor dan taraf Bab 2 serta blok Bab 7. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.2; Kuehl (2000), Seksi 1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan faktor pengganggu besar (seperti operator berbeda) melebur ke perlakuan sehingga menimbulkan perancu.</p>

  </details>

  <details>
  <summary><h3>E. Siklus perancangan dan eksekusi eksperimen</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan urutan tahap kerja dari perumusan masalah hingga kesiapan data masuk ke tahap analisis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan bahwa keberhasilan analisis statistika sangat ditentukan oleh keputusan desain sebelum angka pertama dicatat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tahap perencanaan: masalah, respons, faktor, unit, dan pemilihan rancangan.</li><li>Tahap pelaksanaan: pengacakan, pelabelan, penerapan perlakuan seragam, dan pencatatan kondisi tak terduga.</li><li>Tahap serah terima: validasi kelengkapan data sebelum menuju analisis Buku 25.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja 6 tahap: Masalah &rarr; Respons &rarr; Faktor &rarr; Rancangan &amp; Ulangan &rarr; Eksekusi Acak &rarr; Verifikasi Data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pra-eksekusi: (1) denah acak tercetak; (2) instrumen ukur terkalibrasi; (3) protokol perlakuan tertulis; (4) lembar catat gangguan lapangan tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada uji pelapis anti-karat, lembar catat lapangan merekam kelembapan ruang harian dan gangguan listrik agar kejadian luar biasa tidak hilang. Latihan: susun daftar periksa 4 langkah sebelum percobaan laboratorium kimia sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan uji hipotesis ANOVA diserahkan ke Buku 25 dan 26.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi peta menyeluruh yang nanti dipraktikkan penuh pada Bab 18. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.4; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang percobaan hanya di atas kertas tanpa protokol pelaksanaan lapangan yang konsisten.</p>

  </details>

  <details>
  <summary><h3>F. Posisi Buku 24 di dalam rumpun eksperimen dan mutu</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan batas cakupan Buku 24 terhadap Buku 25, 26, 27, dan 33 agar urutan belajar tetap rapi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pembaca memahami bahwa keluaran buku ini adalah rancangan percobaan siap analisis, bukan kalkulasi tabel ANOVA atau peta kendali.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Buku 24: prinsip desain, faktor, unit, randomisasi, blok, replikasi, RAL, RAKL, RBSL ringkas.</li><li>Buku 25–26: komputasi ANOVA satu arah, uji lanjut, dan ANOVA faktorial/interaksi.</li><li>Buku 27: pengendalian kualitas statistika; Buku 33: penarikan contoh survei.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta keterkaitan: $\text{Buku 24 (desain)} \rightarrow \text{Buku 25 (ANOVA 1 arah)} \rightarrow \text{Buku 26 (faktorial)} \mid \text{Buku 27 (mutu)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan buku ini untuk menghasilkan denah rancangan dan matriks ulangan yang valid sebelum melangkah ke analisis data di Buku 25.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika seorang peneliti bertanya bagaimana menyusun denah petak 4 varietas padi di lahan miring, jawabannya berada di Buku 24; cara menghitung uji lanjut Tukey berada di Buku 25. Latihan: tentukan buku tujuan untuk tiga pertanyaan metodologis berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab navigasi seri; tidak mengulang teori teknis buku tetangga.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup orientasi Bab 1 sebelum masuk ke Bab 2. <em>Sumber rujukan:</em> Montgomery (2019), Bab 1; Gomez &amp; Gomez (1984), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan komputasi tabel ANOVA penuh ke tahap perancangan hingga mengaburkan tujuan utama buku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Faktor dan taraf</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah definisi operasional faktor, taraf, perlakuan, serta kontrol agar struktur pembanding eksperimen tegas dan dapat dieksekusi.</p>

  <details>
  <summary><h3>A. Pengertian faktor dan taraf perlakuan</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan pembeda jelas antara nama variabel yang dimanipulasi dan nilai spesifik yang diuji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan penulisan notasi standar jumlah taraf ($a$ atau $t$) dan penyusunan tabel perlakuan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Faktor: variabel input bebas yang ditetapkan peneliti (mis. jenis pupuk, suhu panggang).</li><li>Taraf (<em>level</em>): nilai atau kategori spesifik dari faktor (mis. 150&deg;C, 175&deg;C, 200&deg;C).</li><li>Perlakuan (<em>treatment</em>): satu taraf pada percobaan satu faktor, atau satu kombinasi taraf pada percobaan majemuk.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah perlakuan total untuk satu faktor dilambangkan $t$ (atau $a$). Pada faktor suhu dengan taraf $\{150, 175, 200\}^\circ\text{C}$, berlaku $t = 3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tulis nama faktor dan satuannya; (2) daftarkan seluruh taraf secara eksplisit; (3) beri kode ringkas ($T_1, T_2, \dots, T_t$) untuk keperluan pengacakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: faktor 'jenis pakan ayam' dengan taraf {pakan standar, pakan dedak fermentasi, pakan tepung ikan} memiliki $t = 3$ perlakuan. Latihan: tentukan faktor, taraf, dan kode perlakuan untuk uji ketahanan kain terhadap jenis deterjen.</p>

  <h4>Batas Cakupan</h4>
  <p>Interaksi dua faktor atau lebih hanya diperkenalkan sekilas; analisisnya menjadi milik Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1D ke definisi unit percobaan Bab 3. <em>Sumber rujukan:</em> Dean, Voss &amp; Draguljić (2017), Seksi 2.1; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan istilah faktor dengan taraf, misalnya menyebut 'ada 3 faktor' padahal hanya 1 faktor dengan 3 dosis berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Faktor kualitatif versus faktor kuantitatif</h3></summary>

  <p><strong>Catatan:</strong> Membedakan faktor kategorik tanpa urutan numerik dari faktor berskala kontinu yang dapat diinterpolasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan implikasi jenis faktor terhadap pemilihan jarak antar-taraf dan batasan interpretasi hasil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Faktor kualitatif: varietas benih, merek pelumas, metode pengajaran (tidak ada nilai di antara taraf).</li><li>Faktor kuantitatif: dosis pupuk (kg/ha), kecepatan putar (rpm), konsentrasi larutan (M).</li><li>Jarak antar-taraf yang seragam atau logaritmik pada faktor kuantitatif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk faktor kuantitatif, rentang uji $[x_{\min}, x_{\max}]$ membatasi kesimpulan hanya di dalam rentang tersebut (hindari ekstrapolasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perancangan: (1) identifikasi skala faktor; (2) jika kuantitatif, pilih taraf minimum, tengah, dan maksimum yang relevan praktis; (3) catat batas satuan pengukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dosis nitrogen {0, 60, 120, 180} kg/ha adalah kuantitatif berjarak tetap 60 kg/ha, sedangkan varietas {A, B, C, D} bersifat kualitatif. Latihan: tentukan jenis faktor dan pilih rentang taraf wajar untuk uji waktu perendaman benih.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan regresi polinomial atas taraf kuantitatif menjadi milik rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu penyusunan soal cerita uji pupuk di Bab 15 dan varietas padi di Bab 18. <em>Sumber rujukan:</em> Montgomery (2019), Bab 3; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih taraf kuantitatif yang terlalu berdekatan sehingga perbedaan efek tenggelam oleh galat pengukuran.</p>

  </details>

  <details>
  <summary><h3>C. Perlakuan kontrol positif dan negatif</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan peran tolok ukur (<em>baseline</em>) untuk menilai apakah perlakuan baru benar-benar memberi peningkatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan fungsi kontrol negatif (tanpa intervensi/plasebo) dari kontrol positif (standar terbaik saat ini).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kontrol negatif: kondisi tanpa perlakuan atau pembawa netral (mis. dosis 0 kg/ha).</li><li>Kontrol positif: metode atau produk standar yang sudah terbukti bekerja.</li><li>Pentingnya menyertakan kontrol pada setiap blok/pengacakan secara setara.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek relatif diukur terhadap pembanding: $\Delta_i = \mu_i - \mu_{\text{kontrol}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain: selalu sertakan minimal satu perlakuan kontrol yang diperlakukan identik dalam pengacakan, pencatatan, dan kondisi lingkungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam uji pupuk organik baru, 0 kg/ha menjadi kontrol negatif, sedangkan pupuk urea dosis anjuran menjadi kontrol positif. Latihan: tentukan kontrol negatif dan positif untuk uji bahan pengawet makanan alami.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan etika uji klinik plasebo manusia (cakupan Bidang 05).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat validitas pembanding sebelum memilih rancangan di Bab 6–8. <em>Sumber rujukan:</em> Hurlbert (1984), hlm. 190–191; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan kelompok kontrol di luar pengacakan sehingga kondisinya berbeda sistematis dari kelompok perlakuan.</p>

  </details>

  <details>
  <summary><h3>D. Keseragaman penerapan perlakuan</h3></summary>

  <p><strong>Catatan:</strong> Menjamin bahwa setiap taraf perlakuan diaplikasikan dengan prosedur yang konsisten pada seluruh ulangannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi sumber variasi tak sengaja akibat perbedaan cara aplikasi antar-teknisi atau antar-hari.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Standar operasional penerapan perlakuan (volume, waktu, suhu, alat ukur).</li><li>Pengaruh operator atau efek belajar bila satu petugas menerapkan semua perlakuan secara berurutan.</li><li>Catatan deviasi lapangan bila terjadi keterlambatan aplikasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perlakuan sah bila selisih teramati berasal dari perbedaan taraf, bukan dari ketidakkonsistenan prosedur aplikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: buat lembar protokol ringkas (bahan, alat, durasi, urutan langkah) dan lakukan uji coba kalibrasi alat sebelum aplikasi ke unit percobaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pupuk A disebar pagi hari sebelum hujan sementara pupuk B disebar sore hari sesudah hujan, perbedaan hasil tercampur waktu aplikasi. Latihan: tulis tiga aturan keseragaman untuk eksperimen uji daya tahan baterai.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta kendali pemantauan proses berulang menjadi milik Buku 27.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi besarnya galat percobaan yang akan diulas di Bab 9. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2; Montgomery (2019), Seksi 1.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan perlakuan yang sama diterapkan dengan dosis atau durasi yang berubah-ubah antar-ulangan.</p>

  </details>

  <details>
  <summary><h3>E. Merancang rentang taraf dan menghindari perancu perlakuan</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi apakah dua faktor yang berubah bersamaan telah menyamarkan penyebab sejati respons.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih deteksi perancu perlakuan (<em>confounding</em>) sebelum denah percobaan dikunci.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bila taraf A1 selalu memakai mesin 1 dan A2 memakai mesin 2, faktor perlakuan tercampur mesin.</li><li>Menjaga prinsip 'ubah hanya faktor yang diteliti' (<em>ceteris paribus</em> pada variabel latar).</li><li>Pertimbangan biaya dan keselamatan pada taraf ekstrem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perancu sempurna terjadi ketika setiap taraf perlakuan berpasangan satu-satu dengan kondisi latar berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit cepat: periksa tabel penugasan perlakuan; pastikan tidak ada variabel non-target yang berubah persis mengikuti kode perlakuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji formula kue A dengan oven gas dan formula B dengan oven listrik membuat efek formula tercampur bersama jenis oven. Latihan: temukan dan perbaiki perancu pada skenario uji pelarut kimia di dua ruang berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan faktorial tercampur (<em>confounded factorial blocks</em>) tingkat lanjut tidak dicakup di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan unit percobaan Bab 3 dan kesalahan umum Bab 12. <em>Sumber rujukan:</em> Dean, Voss &amp; Draguljić (2017), Seksi 2.2; Hurlbert (1984), hlm. 191.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji bahan baru sambil sekaligus mengganti alat produksi sehingga penyebab perubahan tidak teridentifikasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Unit percobaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas antara unit percobaan tempat perlakuan diberikan dan unit pengamatan tempat data diukur guna mencegah pseudoreplikasi.</p>

  <details>
  <summary><h3>A. Definisi unit percobaan versus unit pengamatan</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan satuan fisik terkecil penerima perlakuan dari satuan fisik tempat angka respons dicatat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih identifikasi kedua unit pada skenario pertanian, laboratorium, pendidikan, dan industri.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Unit percobaan (<em>experimental unit</em>): entitas terkecil yang secara independen menerima satu penugasan perlakuan acak.</li><li>Unit pengamatan (<em>observational/sampling unit</em>): entitas tempat nilai respons $Y$ diukur.</li><li>Kasus ketika keduanya sama versus ketika satu unit percobaan memuat beberapa unit pengamatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah ulangan sejati $r$ ditentukan oleh banyaknya <em>unit percobaan</em> per perlakuan, bukan banyaknya unit pengamatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji identifikasi: tanyakan 'benda apa yang diacak untuk menerima perlakuan secara mandiri?' Itulah unit percobaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila satu kelas berisi 30 siswa diberi satu metode mengajar bersama, unit percobaannya adalah <em>kelas</em> (bukan siswa); siswa adalah unit pengamatan. Latihan: tentukan unit percobaan dan unit pengamatan pada percobaan 4 kolam ikan berisi masing-masing 25 ekor.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan hierarkis campuran (<em>nested random effects</em>) di luar cakupan Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan utama memahami pseudoreplikasi (3C) dan replikasi sejati (Bab 5). <em>Sumber rujukan:</em> Hurlbert (1984), hlm. 189–191; Kuehl (2000), Seksi 1.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung 30 siswa dalam 1 kelas perlakuan sebagai 30 ulangan independen.</p>

  </details>

  <details>
  <summary><h3>B. Syarat independensi antar-unit percobaan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan respons satu unit tidak memengaruhi atau 'bocor' ke respons unit lain di sekitarnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi efek tumpahan (<em>spillover</em>), persaingan tepi, atau gangguan ruang yang merusak asumsi independensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Efek pinggir/batas (<em>border effect</em>) pada petak lahan pertanian yang bertetangga.</li><li>Kebocoran uap, suara, atau panas antar-wadah percobaan.</li><li>Penggunaan jarak penyangga (<em>buffer zone</em>) atau partisi fisik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Independensi menuntut respons $Y_{ij}$ pada unit ke-$(i,j)$ tidak bergantung pada perlakuan yang diberikan ke unit tetangga $(i',j')$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencegahan: (1) identifikasi jalur interaksi fisik/biologis antar-unit; (2) pasang batas penyangga atau ambil data hanya dari bagian tengah petak; (3) catat jarak aman antar-unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada uji varietas padi, 1–2 baris terluar petak sering dipakai sebagai tanaman pinggir (tidak dipanen sebagai data) untuk menghindari naungan dan rembesan pupuk dari petak sebelah. Latihan: sarankan cara menjaga independensi pada uji aroma parfum di ruang panelis.</p>

  <h4>Batas Cakupan</h4>
  <p>Model spasial untuk mengatasi korelasi antar-petak dibahas pada literatur lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan studi kasus petak padi di Bab 18. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 14 (efek pinggir); Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanen seluruh pinggiran petak lahan bersebelahan sehingga terjadi bias akibat persaingan cahaya atau rembesan air.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali dan mencegah pseudoreplikasi</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan konsep pseudoreplikasi menurut Hurlbert (1984) dan dampaknya terhadap kesimpulan eksperimen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pengukuran berulang pada unit yang sama dari ulangan percobaan yang independen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Definisi pseudoreplikasi: memperlakukan sub-sampel atau pengukuran berulang sebagai ulangan sejati untuk menguji efek perlakuan.</li><li>Tipe sederhana: hanya 1 petak per perlakuan tetapi diukur di 10 titik.</li><li>Dampak: varians galat tampak terlalu kecil dan klaim perbedaan menjadi semu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila tiap perlakuan hanya diterapkan pada 1 unit percobaan ($r=1$) lalu diambil $m=10$ sub-sampel, maka $df_{\text{galat sejati}} = 0$, bukan $t(m-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Deteksi 2 langkah: (1) hitung berapa kali perlakuan benar-benar diterapkan secara terpisah dan acak; (2) jika rata-rata sub-sampel harus dihitung dulu per unit percobaan, lakukan sebelum analisis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan dua oven dengan memanggang 20 roti di Oven A dan 20 roti di Oven B menghasilkan 20 sub-sampel per oven, bukan 20 ulangan oven yang independen. Latihan: perbaiki desain tersebut agar terhindar dari pseudoreplikasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail komputasi uji <em>nested ANOVA</em> diserahkan ke teks rancangan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke Bab 5 (Replikasi) dan kesalahan umum Bab 12. <em>Sumber rujukan:</em> Hurlbert (1984), hlm. 187–194; Dean, Voss &amp; Draguljić (2017), Seksi 2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah jumlah sensor atau titik potong pengukuran pada satu wadah tunggal lalu mengklaim telah memperbesar ukuran sampel.</p>

  </details>

  <details>
  <summary><h3>D. Keseragaman awal dan ukuran unit percobaan</h3></summary>

  <p><strong>Catatan:</strong> Menilai keseimbangan antara luas/ukuran unit percobaan, biaya operasional, dan kestabilan respons.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan unit terlalu kecil (rentan gangguan mikro) atau terlalu besar (memboroskan anggaran dan mengurangi jumlah ulangan).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ukuran unit fisik yang terlalu kecil menghasilkan ragam acak sangat tinggi.</li><li>Ukuran unit terlalu besar membatasi jumlah ulangan dalam lahan/waktu tetap.</li><li>Penyeragaman awal (usia bibit, bobot awal, bahan baku satu batch).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada total luas lahan tetap $L$, hubungan antara ukuran petak $u$ dan jumlah petak $N$ adalah $N = \lfloor L / u \rfloor$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tentukan ukuran minimum unit agar efek pinggir tidak mendominasi; (2) hitung kapasitas total $N$; (3) bagi secara proporsional ke perlakuan dan ulangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan luas lahan uji 480 m<sup>2</sup> dan 4 varietas, ukuran petak 20 m<sup>2</sup> memungkinkan 24 petak ($r=6$ ulangan), sedangkan petak 40 m<sup>2</sup> hanya memungkinkan 12 petak ($r=3$ ulangan). Latihan: bandingkan dampak terhadap ruang gerak derajat bebas galat.</p>

  <h4>Batas Cakupan</h4>
  <p>Kurva heterogenitas tanah Smith tidak diturunkan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan jumlah petak pada Bab 6–8 dan Bab 16. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 14; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat sedikit petak berukuran raksasa sehingga ulangan kurang dan galat sulit ditaksir.</p>

  </details>

  <details>
  <summary><h3>E. Penandaan dan pelabelan unit di lapangan</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan sistem pengkodean unit percobaan yang unik, tahan gangguan, dan mencegah tertukarnya perlakuan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun praktik pencatatan yang meminimalkan kesalahan manusia selama pelaksanaan dan panen data.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kode unik dua bagian: nomor blok/urutan unit dan kode perlakuan.</li><li>Bahan label tahan cuaca untuk percobaan luar ruang (padi, kebun, korosi).</li><li>Penggunaan denah cadangan untuk verifikasi bila label fisik hilang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format kode contoh: <code>B2-U05-T3</code> (Blok 2, Unit ke-5, Perlakuan 3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cetak denah sesuai hasil randomisasi; (2) beri label fisik di lokasi yang sama pada tiap unit; (3) cocokkan ulang label sebelum pengukuran respons.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada uji 4 varietas padi di 3 blok (12 petak), pelabelan unik <code>B1-P1</code> s.d. <code>B3-P4</code> disertai papan kedap air mencegah data tertukar saat penimbangan gabah. Latihan: rancang skema penandaan untuk 18 botol kultur di inkubator 3 rak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi basis data laboratorium otomatis (LIMS).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebagai syarat eksekusi pengacakan Bab 4. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2; Montgomery (2019), Seksi 1.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan ingatan lokasi tanpa label tertulis atau peta denah permanen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Randomisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan alasan matematis, mekanisme pelaksanaan, serta dokumentasi pengacakan agar penempatan perlakuan bebas dari bias.</p>

  <details>
  <summary><h3>A. Fungsi randomisasi dalam menghilangkan bias</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana pengacakan menyeimbangkan baik faktor pengganggu yang diketahui maupun yang tak teramati secara jangka panjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan pengacakan dengan validitas asumsi independensi galat pada analisis statistika.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mencegah bias subjektif peneliti (memilih unit terbaik untuk perlakuan favorit).</li><li>Mendistribusikan variasi tak diketahui secara adil di antara semua perlakuan.</li><li>Melindungi urutan eksekusi dari tren waktu (mis. keausan alat atau kelelahan operator).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara matematis, pengacakan membuat galat percobaan dapat diperlakukan sebagai peubah acak saling bebas dan memvalidasi uji inferensi (Fisher, 1935).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas: baik penugasan perlakuan ke unit <em>maupun</em> urutan waktu pengukuran/pengujian harus diacak bila memungkinkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seluruh sampel perlakuan A diuji pagi hari dan perlakuan B sore hari, suhu ruang dapat membiaskan hasil; mengacak urutan A dan B menetralkan bias waktu. Latihan: jelaskan potensi bias bila sampel terbaik dipilih manual untuk obat baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal teori uji permutasi acak berada di luar cakupan Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari prosedur pengacakan pada Bab 6, 7, 8, dan latihan Bab 13. <em>Sumber rujukan:</em> Fisher (1935), Bab 2; Montgomery (2019), Seksi 1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun perlakuan secara berselang-seling rapi (A, B, C, A, B, C) dan menganggapnya sudah acak.</p>

  </details>

  <details>
  <summary><h3>B. Pengacakan penuh versus pengacakan terbatas</h3></summary>

  <p><strong>Catatan:</strong> Membedakan pengacakan bebas tanpa sekat dari pengacakan yang dilakukan khusus di dalam setiap blok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kecocokan jenis pengacakan terhadap rancangan RAL, RAKL, dan RBSL.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pengacakan penuh (<em>complete randomization</em>): setiap unit berpeluang sama menerima perlakuan apa pun (digunakan di RAL).</li><li>Pengacakan terbatas dalam blok: setiap blok memperoleh satu set perlakuan lengkap yang diacak independen (digunakan di RAKL).</li><li>Pengacakan baris-kolom dengan syarat tidak ada pengulangan di baris/kolom sama (RBSL).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada RAL dengan $N = tr$ unit, terdapat $\frac{(tr)!}{(r!)^t}$ susunan alokasi unik; pada RAKL dengan $b$ blok, terdapat $(t!)^b$ susunan unik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan ada atau tidaknya blok; (2) bila tanpa blok, acak semua $N$ unit sekaligus; (3) bila ada blok, ulangi pengacakan independen untuk tiap blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $t=3$ perlakuan dan $b=4$ blok di RAKL, tiap blok berisi urutan acak dari $\{A, B, C\}$ tersendiri; terdapat $(3!)^4 = 1.296$ kemungkinan denah. Latihan: hitung banyaknya susunan unik RAL untuk $t=2, r=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengacakan skema <em>split-plot</em> berada di luar cakupan Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 6–8. <em>Sumber rujukan:</em> Kuehl (2000), Bab 2 &amp; 8; Dean, Voss &amp; Draguljić (2017), Bab 3 &amp; 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu urutan acak yang sama persis untuk semua blok (gagal mengacak ulang per blok).</p>

  </details>

  <details>
  <summary><h3>C. Metode pengacakan manual dan digital</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan cara konkret menghasilkan urutan acak yang adil, baik dengan undian, tabel angka acak, maupun perangkat lunak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penggunaan langkah teknis yang dapat diaudit dan diulang (<em>reproducible</em>).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Undian kertas/lot: praktis untuk jumlah unit kecil ($N \le 20$).</li><li>Tabel angka acak: menetapkan titik mulai acak dan aturan baca terarah.</li><li>Pembangkit digital (fungsi acak ter-<em>seed</em> pada spreadsheet/R/Python).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan <em>seed</em> tetap (mis. <code>seed = 2026</code>) memastikan urutan acak dapat direkonstruksi kembali bila denah diaudit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur digital sederhana: (1) buat kolom berisi kode perlakuan sebanyak ulangan; (2) bangkitkan bilangan acak seragam $(0,1)$ di sebelahnya; (3) urutkan berdasarkan bilangan acak tersebut; (4) simpan nilai hasil akhir sebagai nilai statis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 unit dengan perlakuan {A, A, B, B, C, C} diberi nilai acak {0,72; 0,15; 0,88; 0,34; 0,51; 0,09}; setelah diurutkan menaik, diperoleh urutan penugasan [C, A, B, C, A, B]. Latihan: lakukan pengacakan serupa untuk 8 unit dua perlakuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma kriptografi pembangkit bilangan acak bukan fokus bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan praktik pengacakan Bab 13. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2; Montgomery (2019), Seksi 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan fungsi <code>RAND()</code> di spreadsheet menghitung ulang setiap kali berkas dibuka sehingga denah berubah.</p>

  </details>

  <details>
  <summary><h3>D. Dokumentasi dan keterlacakan denah pengacakan</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan perlunya merekam proses, alat, tanggal, serta hasil final randomisasi sebelum eksekusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin transparansi ilmiah agar tidak muncul kecurigaan manipulasi penempatan perlakuan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Simpan: daftar unit awal, metode/<em>seed</em> pengacakan, tabel hasil, dan peta spasial final.</li><li>Tanggal penguncian denah sebelum pengamatan dimulai.</li><li>Penjelasan tertulis jika ada unit yang terpaksa ditukar karena kendala teknis nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paket audit randomisasi minimum: <code>Metode</code> + <code>Seed/Aturan</code> + <code>Tabel Penugasan Final</code> + <code>Tanggal</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: ekspor denah final ke format statis (PDF/gambar) sebelum membawa alat ke lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: denah uji 4 varietas padi diarsipkan sebagai matriks $3 \times 4$ beserta kode <em>seed</em> dan keterangan orientasi mata angin (arah kemiringan lahan). Latihan: buat templat catatan dokumentasi untuk pengacakan 12 pot tanaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar regulasi pengacakan uji klinik FDA/BPOM tidak diulas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung standar pelaporan integritas pada Bab 18. <em>Sumber rujukan:</em> Dean, Voss &amp; Draguljić (2017), Bab 3; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaksanakan pengacakan di papan tulis lalu menghapusnya tanpa menyimpan salinan permanen.</p>

  </details>

  <details>
  <summary><h3>E. Penempatan acak di waktu dan ruang</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi risiko pola pengelompokan kebetulan dan tren lingkungan dengan menerapkan pengacakan ganda bila perlu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep <em>interspersion</em> (penyebaran perlakuan) menurut Hurlbert (1984) agar perlakuan tidak berkumpul di satu sudut.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghindari pola kebetulan di mana seluruh ulangan perlakuan A berkumpul di sisi utara.</li><li>Pengacakan urutan pelaksanaan pengukuran/panen guna menghindari bias waktu.</li><li>Kapan menggunakan blok sebagai solusi struktural dibanding mengulang pengacakan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Interspersion</em> menuntut ulangan dari perlakuan berbeda tersebar saling berselang secara wajar di ruang atau waktu percobaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: setelah pengacakan penuh, lihat denah spasial; jika ada gradien lingkungan kuat (mis. arah aliran air), beralihlah ke pengacakan berblok (RAKL), bukan memilih-milih hasil acak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada laboratorium dengan 12 pengujian harian yang memerlukan waktu 45 menit per uji, acak juga urutan pembacaan sampel agar pemanasan alat tidak membebani satu perlakuan saja. Latihan: evaluasi dua denah acak sederhana terhadap potensi tren suhu.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan <em>optimal spatial design</em> lanjut di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebagai pengantar langsung ke Bab 5 (Replikasi). <em>Sumber rujukan:</em> Hurlbert (1984), hlm. 191–193; Montgomery (2019), Seksi 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang hasil pengacakan lalu mengulang undian berkali-kali secara subjektif tanpa aturan objektif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Replikasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan peran ulangan sejati dalam menyediakan taksiran galat percobaan, meningkatkan ketelitian dugaan, dan menjaga kestabilan derajat bebas.</p>

  <details>
  <summary><h3>A. Fungsi replikasi dalam menaksir galat percobaan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa tanpa ulangan sejati, tidak ada cara membedakan pengaruh perlakuan dari keragaman alami antar-unit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana selisih antar-ulangan pada perlakuan yang sama menjadi ukuran galat percobaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Satu unit per perlakuan ($r=1$) tidak menyisakan derajat bebas untuk menghitung varians galat.</li><li>Ulangan sejati mengukur seberapa besar respons bervariasi meski perlakuannya identik.</li><li>Replikasi memvalidasi pembandingan selisih rata-rata antar-perlakuan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada RAL seimbang ($t$ perlakuan, $r$ ulangan per perlakuan), derajat bebas galat adalah $df_E = t(r - 1)$. Bila $r = 1$, maka $df_E = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan: hitung $df_E$ pada setiap rancangan awal; pastikan nilainya memadai untuk menaksir keragaman latar secara stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $t=4$ varietas dan $r=3$ ulangan per varietas, tersedia $df_E = 4(3-1) = 8$. Jika $r=1$, maka $df_E = 0$ sehingga pengujian statistik mustahil dilakukan. Latihan: hitung $df_E$ untuk $t=5$ pada $r=2, 3, 4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan nilai-F ANOVA dari $df_E$ menjadi milik Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat dasar bagi seluruh rancangan Bab 6–8 dan Bab 16. <em>Sumber rujukan:</em> Fisher (1935), Bab 2; Montgomery (2019), Seksi 1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan percobaan hanya dengan satu unit per perlakuan karena menganggap alat ukur sudah sangat presisi.</p>

  </details>

  <details>
  <summary><h3>B. Ulangan sejati versus pengukuran berulang (duplikasi)</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan perbedaan antara menerapkan perlakuan pada unit terpisah dan mengukur satu unit berulang kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kapan pengukuran berulang berguna (menekan galat alat ukur) dan mengapa ia tidak menggantikan ulangan sejati.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ulangan sejati (<em>true replication</em>): persiapan perlakuan dan unit eksperimen terpisah.</li><li>Duplikasi/pengukuran ulang (<em>repeated measurement/subsampling</em>): menimbang atau membaca ulang unit yang sama.</li><li>Rumus galat baku hanya membesar ketajamannya bila $r$ sejati bertambah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika varians antar-unit $\sigma_u^2$ dan varians alat ukur $\sigma_m^2$, maka $\text{Var}(\bar{Y}) = \frac{\sigma_u^2}{r} + \frac{\sigma_m^2}{rm}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keputusan alokasi biaya: jika variasi biologis/unit ($\sigma_u^2$) jauh lebih besar daripada ketelitian timbangan ($\sigma_m^2$), alokasikan dana untuk menambah $r$, bukan menambah $m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menimbang 1 mangkuk gabah sebanyak 5 kali hanya mengurangi kesalahan baca timbangan, tidak mengukur perbedaan kesuburan tanah antar-petak. Latihan: klasifikasikan 4 aktivitas laboratorium sebagai ulangan sejati atau pengukuran ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendugaan komponen varians $\sigma_u^2$ dan $\sigma_m^2$ dibahas pada analisis lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Subbab 3C tentang pseudoreplikasi. <em>Sumber rujukan:</em> Hurlbert (1984), hlm. 190–191; Kuehl (2000), Seksi 1.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi satu adonan roti menjadi dua potongan lalu mengklaim keduanya adalah dua ulangan pembuatan adonan.</p>

  </details>

  <details>
  <summary><h3>C. Replikasi seimbang versus tidak seimbang</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan rancangan dengan jumlah ulangan sama di tiap perlakuan dari rancangan yang kehilangan unit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan efisiensi, ketangguhan terhadap pelanggaran asumsi, dan kemudahan analisis pada rancangan seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Seimbang (<em>balanced</em>): setiap perlakuan memiliki jumlah ulangan $r_1 = r_2 = \dots = r_t = r$.</li><li>Tidak seimbang (<em>unbalanced</em>): $r_i$ berbeda karena kehilangan unit atau batas biaya.</li><li>Risiko berkurangnya ketelitian pada perlakuan dengan ulangan paling sedikit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk total anggaran unit tetap $N$, ketelitian perbandingan dua perlakuan optimal ketika ulangannya seimbang ($r_1 = r_2 = N/2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip desain: rencanakan selalu rancangan seimbang sejak awal; bila ada risiko gagal panen atau unit rusak, pertimbangkan cadangan ulangan merata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: total 12 pot untuk 3 perlakuan menghasilkan $r=4$ seimbang; membagi menjadi {6, 4, 2} menurunkan ketelitian pembandingan perlakuan ketiga. Latihan: jelaskan konsekuensi praktis bila 2 unit pada perlakuan kontrol mati di tengah percobaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penanganan data hilang secara aljabar pada ANOVA diserahkan ke Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan praktis pada Bab 16 dan Bab 17. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 3.3; Dean, Voss &amp; Draguljić (2017), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Merencanakan jumlah ulangan tidak seimbang tanpa alasan kuat sehingga perbandingan menjadi kurang efisien.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh replikasi terhadap lebar galat baku</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan hubungan akar kuadrat antara jumlah ulangan dan penyempitan keragaman rata-rata perlakuan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca melihat prinsip hasil yang menurun (<em>diminishing returns</em>) saat menambah ulangan secara berlebihan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Galat baku rata-rata perlakuan sebanding dengan $1/\sqrt{r}$.</li><li>Menaikkan $r$ dari 2 ke 8 memangkas $SE$ separuhnya; menaikkannya dari 8 ke 14 memberi penghematan jauh lebih kecil.</li><li>Pertimbangan titik temu antara ketelitian dan biaya eksperimen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat baku rata-rata satu perlakuan: $SE = \frac{\sigma}{\sqrt{r}}$. Rasio penyempitan dari $r_1$ ke $r_2$ adalah $\sqrt{r_1 / r_2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah banding: (1) tetapkan perkiraan simpangan baku $\sigma$; (2) hitung $SE$ untuk $r=2, 4, 8, 16$; (3) nilai apakah biaya tambahan sepadan dengan penghematan $SE$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\sigma = 10$ unit, $SE(r=4) = 5,00$ dan $SE(r=9) = 3,33$, sedangkan $SE(r=16) = 2,50$ (membutuhkan 4 kali lipat biaya dari $r=4$ untuk memangkas setengahnya). Latihan: hitung $SE$ untuk $\sigma = 6$ pada $r = 4$ dan $r = 36$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ukuran sampel formal berbasis daya uji $1-\beta$ berada pada Buku 15 dan diringkas kembali di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi langsung untuk Bab 16. <em>Sumber rujukan:</em> Kuehl (2000), Bab 2; Montgomery (2019), Seksi 3.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan menggandakan jumlah ulangan dari $r=4$ ke $r=8$ akan memangkas galat baku hingga 50%.</p>

  </details>

  <details>
  <summary><h3>E. Strategi merencanakan ulangan pada keterbatasan sumber daya</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan panduan praktis ketika anggaran, lahan, atau waktu membatasi total unit percobaan yang tersedia.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan jumlah taraf perlakuan yang diuji dengan jumlah ulangan minimum yang sah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengurangi jumlah taraf yang kurang penting agar tiap taraf mendapat ulangan memadai.</li><li>Memakai informasi varians dari studi pendahuluan atau literatur sejenis.</li><li>Menyisakan margin cadangan jika probabilitas kerusakan unit tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pedoman praktis agronomi/laboratorium: upayakan $df_E$ minimal sekitar $10$–$12$ bila memungkinkan agar taksiran galat stabil (Gomez &amp; Gomez, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur alokasi: (1) tetapkan kapasitas maksimum $N_{\max}$; (2) periksa apakah $t(r-1) \ge 10$; (3) bila kurang, kurangi jumlah taraf atau cari tambahan ruang/waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika ruang hanya cukup untuk 12 pot, menguji 6 perlakuan ($r=2$, $df_E=6$) menghasilkan taksiran galat lemah; memfokuskan ke 3 atau 4 perlakuan terbaik ($r=4$ atau $3$) menghasilkan desain lebih kokoh. Latihan: pilih kombinasi $(t, r)$ paling bijak untuk batas $N_{\max} = 18$.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi biaya multi-tahap tingkat lanjut berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum masuk ke tiga rancangan klasik pada Bab 6–8. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2; Montgomery (2019), Seksi 3.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan terlalu banyak perlakuan dalam ruang sempit hingga tiap perlakuan hanya kebagian 1 atau 2 ulangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Rancangan acak lengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas Rancangan Acak Lengkap (RAL / Completely Randomized Design) sebagai desain dasar paling sederhana untuk kondisi lingkungan yang homogen.</p>

  <details>
  <summary><h3>A. Syarat homogenitas lingkungan pada RAL</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kondisi tunggal yang membuat Rancangan Acak Lengkap (RAL) menjadi pilihan tepat dan paling efisien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan lingkungan terkendali (laboratorium, inkubator seragam) dari lingkungan heterogen (lahan miring, ruang dengan perbedaan suhu).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Seluruh $N = tr$ unit percobaan diasumsikan memiliki kondisi dasar seragam.</li><li>Tidak ada sumber keragaman sistematis yang memerlukan pengelompokan blok.</li><li>Contoh ideal: cawan petri dalam satu inkubator stabil, reaktor batch identik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RAL (<em>Completely Randomized Design</em>, CRD) hanya memuat satu sumber pengendalian desain, yakni pengacakan penuh tanpa blok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan: periksa apakah tidak ada gradien cahaya, suhu, kesuburan, atau perbedaan waktu pelaksanaan yang kuat antar-unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji 3 jenis media tumbuh bakteri masing-masing 5 cawan petri di dalam satu inkubator bersuhu konstan 37&deg;C sangat cocok menggunakan RAL. Latihan: nilai apakah percobaan pemupukan di lereng bukit layak memakai RAL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis ANOVA RAL (milik Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding dasar bagi RAKL (Bab 7) dan RBSL (Bab 8). <em>Sumber rujukan:</em> Montgomery (2019), Seksi 3.1; Gomez &amp; Gomez (1984), Seksi 2.2.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan RAL pada lahan lapangan yang bergradien jelas karena alasan kemudahannya semata.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi denah dan alokasi perlakuan RAL</h3></summary>

  <p><strong>Catatan:</strong> Melatih penyusunan langkah demi langkah penugasan $t$ perlakuan pada $N$ unit percobaan secara acak penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan peta denah fisik siap pakai lengkap dengan kode perlakuan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyiapkan daftar bernomor $1, 2, \dots, N$.</li><li>Menyusun urutan acak penuh menggunakan tabel angka acak atau pembangkit digital ber-<em>seed</em>.</li><li>Memetakan nomor urut hasil pengacakan ke tata letak ruang laboratorium/rak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada RAL seimbang: $N = t \times r$. Bila tidak seimbang: $N = \sum_{i=1}^t r_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) daftarkan unit; (2) gandakan tiap kode perlakuan sebanyak $r$ kali; (3) acak daftar kode perlakuan; (4) pasangkan satu-satu ke nomor unit dan gambar denah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $t=3$ (A, B, C) dan $r=4$ ($N=12$ botol), satu hasil pengacakan menghasilkan denah 3 baris &times; 4 kolom: [B, A, C, B / C, B, A, A / A, C, B, C]. Latihan: verifikasi bahwa masing-masing huruf muncul tepat 4 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengacakan khusus dengan kendala tata letak spasial lanjutan tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan langsung Bab 4B–4C pada desain RAL. <em>Sumber rujukan:</em> Kuehl (2000), Bab 2; Gomez &amp; Gomez (1984), Seksi 2.2.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh ulangan dari perlakuan yang sama berderet dalam satu baris penuh.</p>

  </details>

  <details>
  <summary><h3>C. Kelebihan derajat bebas galat pada RAL</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan keunggulan utama RAL dibanding RAKL saat lingkungan benar-benar seragam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara matematis bagaimana ketiadaan blok memaksimalkan derajat bebas galat $df_E$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada RAL: $df_{\text{total}} = tr - 1$, $df_{\text{perlakuan}} = t - 1$, $df_{\text{galat}} = t(r - 1)$.</li><li>Tanpa pengurangan derajat bebas untuk blok ($(b-1)$).</li><li>Pentingnya $df_E$ yang lebih besar saat jumlah total unit terbatas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih derajat bebas galat terhadap RAKL dengan $b=r$ blok adalah $df_{E,\text{RAL}} - df_{E,\text{RAKL}} = r - 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur banding: hitung $df_E$ untuk RAL dan RAKL pada ukuran percobaan yang sama; jika lingkungan homogen, pertahankan RAL agar tidak 'membuang' $r-1$ derajat bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $t=4, r=3$ ($N=12$), RAL memiliki $df_E = 4(2) = 8$, sedangkan RAKL hanya memiliki $df_E = (4-1)(3-1) = 6$ (kehilangan 2 derajat bebas). Latihan: hitung selisih $df_E$ untuk $t=3, r=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tabel nilai kritis $F$ ANOVA (cakupan Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi argumen pemilihan rancangan di Bab 10. <em>Sumber rujukan:</em> Dean, Voss &amp; Draguljić (2017), Seksi 3.1; Montgomery (2019), Seksi 4.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan blok buatan tanpa adanya perbedaan kondisi nyata sehingga justru memperkecil $df_E$.</p>

  </details>

  <details>
  <summary><h3>D. Model linier konseptual RAL</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan struktur aditif sederhana yang menghubungkan nilai respons dengan rata-rata umum, efek perlakuan, dan galat acak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca memahami posisi setiap komponen variasi sebelum nanti diuji pada Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Komponen rata-rata keseluruhan ($\mu$).</li><li>Komponen efek perlakuan ke-$i$ ($\tau_i$).</li><li>Komponen galat acak unit ke-$j$ dalam perlakuan ke-$i$ ($\varepsilon_{ij}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model aditif RAL: $Y_{ij} = \mu + \tau_i + \varepsilon_{ij}$, dengan $i=1,\dots,t$, $j=1,\dots,r_i$, dan asumsi $\varepsilon_{ij} \stackrel{\text{i.i.d.}}{\sim} N(0, \sigma^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara baca: tiap angka respons teramati merupakan gabungan dari nilai dasar, dorongan spesifik perlakuan, dan fluktuasi acak unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila rata-rata panen umum $\mu = 50$ g/pot, pupuk A memberi efek $\tau_A = +6$ g, dan fluktuasi acak satu pot $\varepsilon_{A1} = -2$ g, maka respons terukur ialah $Y_{A1} = 50 + 6 - 2 = 54$ g. Latihan: tafsirkan makna $\sigma^2$ dalam model tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendugaan parameter dan pengujian hipotesis $H_0: \tau_i = 0$ sepenuhnya menjadi milik Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi jembatan simbolik seragam ke RAKL (Bab 7) dan RBSL (Bab 8). <em>Sumber rujukan:</em> Montgomery (2019), Seksi 3.2; Kuehl (2000), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan indeks ganda $(i,j)$ atau menganggap galat $\varepsilon_{ij}$ boleh saling berkorelasi.</p>

  </details>

  <details>
  <summary><h3>E. Fleksibilitas RAL terhadap unit yang hilang</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan operasional RAL ketika beberapa unit percobaan rusak atau mati di tengah pelaksanaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa struktur analisis RAL tetap utuh meski $r_i$ menjadi tidak sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tidak seperti blok yang membutuhkan penyesuaian sel kosong, RAL tetap bekerja langsung pada data tersisa.</li><li>Dampak berkurangnya $df_E$ tepat sebesar banyaknya unit yang hilang.</li><li>Kewajiban mencatat alasan kehilangan unit untuk memastikan tidak ada bias sistematis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $h$ unit hilang secara acak dari desain awal $N=tr$, maka derajat bebas galat tersisa menjadi $df_E = tr - h - t$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) catat penyebab hilangnya unit; (2) cek apakah kehilangan terpusat pada satu perlakuan saja (potensi bias perlakuan!); (3) sesuaikan nilai $df_E$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada desain $t=3, r=5$ ($df_E=12$), jika 2 tabung pecah saat sentrifugasi (bukan karena perlakuan), analisis berlanjut dengan ukuran sampel $\{5, 4, 4\}$ dan $df_E = 10$. Latihan: jelaskan bahaya bila kedua tabung pecah justru berasal dari perlakuan suhu tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus pendugaan data hilang Yates untuk RAKL tidak diuraikan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan pertimbangan pada perbandingan risiko lapangan Bab 17. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Seksi 2.2.1; Dean, Voss &amp; Draguljić (2017), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus catatan unit yang rusak tanpa memeriksa apakah kerusakan dipicu oleh perlakuan itu sendiri.</p>

  </details>

  <details>
  <summary><h3>F. Contoh terpadu perancangan RAL skala laboratorium</h3></summary>

  <p><strong>Catatan:</strong> Merangkai seluruh elemen RAL dalam satu kasus mini yang konkret dan siap dieksekusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi model lembar rancangan lengkap sebelum berpindah ke rancangan berblok di Bab 7.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus: uji pengaruh 4 jenis larutan pengawet kayu terhadap daya serap air (%) dalam ruang uji seragam.</li><li>Penetapan $t=4, r=4, N=16$ balok kayu seragam, $df_E = 12$.</li><li>Denah acak penuh, protokol perendaman, dan lembar catat respons.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter desain: <code>Desain = RAL</code>, $t=4$, $r=4$, $N=16$, $df_E = 4(4-1) = 12$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun: (1) identifikasi unit (balok kayu); (2) pastikan homogenitas ruang; (3) acak 16 balok; (4) verifikasi keseimbangan jumlah perlakuan; (5) siapkan tabel catat data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 16 balok kayu dari satu batang pohon yang sama diacak penuh ke larutan {L1, L2, L3, L4}. Setiap balok diberi kode unik <code>U01–U16</code> sebelum dicelup selama 24 jam. Latihan: modifikasi lembar rancangan tersebut bila hanya tersedia 12 balok kayu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung hasil rata-rata akhir atau uji beda nyata (cakupan Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan contoh konkret sebelum masuk ke blok Bab 7. <em>Sumber rujukan:</em> Montgomery (2019), Bab 3; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil balok kayu dari 4 pohon berbeda tanpa menjadikannya blok lalu tetap memakai RAL.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Rancangan acak kelompok</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas Rancangan Acak Kelompok Lengkap (RAKL / Randomized Complete Block Design) sebagai strategi utama mengendalikan satu sumber keragaman lingkungan yang diketahui.</p>

  <details>
  <summary><h3>A. Prinsip pengelompokan (blocking) pada satu sumber variasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan ide inti membagi unit heterogen menjadi kelompok-kelompok (blok) yang seragam di dalamnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan kaidah klasik: seragam di dalam blok, berbeda antar-blok.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sumber heterogenitas yang jelas: gradien kemiringan lahan, hari produksi, batch bahan baku, atau operator.</li><li>Dengan blok, variasi antar-blok dapat dikeluarkan dari galat percobaan.</li><li>Contoh klasik: lahan miring dibagi melintang searah garis kontur.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip utama: $\text{Variasi dalam blok} \ll \text{Variasi antar-blok}$ agar pemblokan efektif menekan galat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penentuan blok: (1) identifikasi satu faktor pengganggu paling besar; (2) susun blok tegak lurus terhadap arah gradiennya; (3) pastikan unit di dalam tiap blok semirip mungkin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lahan dengan kesuburan menurun dari utara ke selatan, blok disusun memanjang timur–barat sehingga setiap blok memiliki tingkat kesuburan seragam. Latihan: tentukan arah penyusunan blok untuk rumah kaca dengan naungan matahari di sisi timur.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan blok tak lengkap seimbang (BIBD) berada di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perpanjangan langsung dari keterbatasan RAL Bab 6. <em>Sumber rujukan:</em> Fisher (1935), Bab 2; Montgomery (2019), Seksi 4.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun blok searah dengan gradien kemiringan sehingga kesuburan di dalam satu blok tetap tidak seragam.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi denah dan pengacakan independen per blok</h3></summary>

  <p><strong>Catatan:</strong> Melatih penyusunan denah RAKL yang mewajibkan setiap blok memuat seluruh $t$ perlakuan secara acak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin makna 'lengkap' (<em>complete</em>) dan kemandirian pengacakan di setiap kelompok.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jumlah unit dalam tiap blok sama persis dengan jumlah perlakuan ($t$).</li><li>Tiap blok mendapat pengacakan terpisah (independen) dari blok lainnya.</li><li>Total unit percobaan adalah $N = t \times b$, dengan $b$ banyaknya blok.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam matriks RAKL berukuran $b \times t$, setiap baris (blok) adalah satu permutasi lengkap dari himpunan $\{T_1, \dots, T_t\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bagi $N$ unit ke dalam $b$ blok homogen; (2) acak urutan $t$ perlakuan untuk Blok 1; (3) ulangi proses pengacakan dari awal untuk Blok 2 hingga Blok $b$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $t=4$ perlakuan dan $b=3$ blok ($N=12$), Blok 1 = [C, A, D, B], Blok 2 = [B, D, A, C], Blok 3 = [D, C, B, A]. Latihan: susun satu denah acak baru untuk $t=3$ dan $b=4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan blok dengan ulangan ganda per perlakuan di dalam blok tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai penuh pada kajian kasus varietas padi Bab 18. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Seksi 2.2.2; Kuehl (2000), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin satu urutan acak Blok 1 ke seluruh blok lain (tidak mengacak independen per blok).</p>

  </details>

  <details>
  <summary><h3>C. Partisi derajat bebas pada RAKL</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana pemblokan memisahkan $(b-1)$ derajat bebas dari total menjadi komponen blok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dengan tepat derajat bebas galat $df_E$ untuk rancangan RAKL.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$df_{\text{total}} = tb - 1$.</li><li>$df_{\text{perlakuan}} = t - 1$ dan $df_{\text{blok}} = b - 1$.</li><li>$df_{\text{galat}} = (t - 1)(b - 1)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas partisi: $(t-1) + (b-1) + (t-1)(b-1) = tb - 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: hitung ketiga komponen $df$, lalu jumlahkan untuk memastikan sama persis dengan $N - 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada RAKL $t=4$ perlakuan dan $b=5$ blok ($N=20$), diperoleh $df_{\text{perlakuan}} = 3$, $df_{\text{blok}} = 4$, dan $df_{\text{galat}} = 3 \times 4 = 12$. Total $3 + 4 + 12 = 19 = 20 - 1$. Latihan: hitung partisi $df$ untuk $t=5, b=4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Komputasi jumlah kuadrat dan rasio $F$ ANOVA menjadi porsi Buku 25–26.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan $df_E$ terhadap RAL Subbab 6C. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 4.1; Dean, Voss &amp; Draguljić (2017), Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung derajat bebas galat RAKL dengan rumus RAL ($t(b-1)$) sehingga lupa mengurangi $(b-1)$ milik blok.</p>

  </details>

  <details>
  <summary><h3>D. Model aditif RAKL dan asumsi tanpa interaksi blok-perlakuan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan struktur matematis respons pada RAKL beserta syarat penting aditivitas efek blok dan perlakuan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadarkan pembaca bahwa bila blok bereaksi berbeda secara drastis terhadap tiap perlakuan, model sederhana RAKL tidak lagi tepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Penambahan suku efek blok $\beta_j$ pada model dasar.</li><li>Makna asumsi aditivitas: selisih antar-perlakuan konsisten di semua blok.</li><li>Pengaruh jika terdapat interaksi blok &times; perlakuan nyata (terserap ke galat).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model aditif RAKL: $Y_{ij} = \mu + \tau_i + \beta_j + \varepsilon_{ij}$, dengan $i=1,\dots,t$, $j=1,\dots,b$, dan $\varepsilon_{ij} \stackrel{\text{i.i.d.}}{\sim} N(0, \sigma^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nalar awal: sebelum memakai blok, tanyakan apakah perlakuan terbaik di Blok 1 juga diharapkan menjadi terbaik di Blok 2 (beda hanya tingkat dasar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kesuburan tanah Blok 1 menaikkan panen semua varietas secara seragam sebesar $+1{,}2$ ton/ha dibanding Blok 2, asumsi aditif terpenuhi. Latihan: beri satu contoh situasi ketika blok justru berinteraksi dengan perlakuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji formal non-aditivitas Tukey tidak dibahas di buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penegas batas terhadap ANOVA faktorial berinteraksi di Buku 26. <em>Sumber rujukan:</em> Kuehl (2000), Bab 8; Montgomery (2019), Seksi 4.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap blok dapat diuji seolah-olah perlakuan acak tanpa memperhatikan keterbatasan randomisasinya.</p>

  </details>

  <details>
  <summary><h3>E. Efisiensi relatif RAKL dibanding RAL</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana efektivitas pemblokan dinilai dari seberapa besar keragaman antar-blok berhasil diserap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi intuisi praktis kapan pengorbanan $(b-1)$ derajat bebas terbayar oleh turunnya ragam galat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bila variasi antar-blok besar, RAKL jauh lebih presisi dibanding RAL.</li><li>Bila variasi antar-blok sangat kecil (lahan sebenarnya homogen), RAKL sedikit kurang efisien karena hilangnya $(b-1)$ derajat bebas.</li><li>Konsep efisiensi relatif (RE) secara ringkas sebagai tolok ukur retrospektif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator kualitatif: pemblokan bernilai guna tinggi apabila rasio ragam blok terhadap ragam galat melampaui 1 secara nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi setelah percobaan: bandingkan apakah perbedaan antar-blok memang besar; gunakan informasi ini sebagai bekal merancang studi berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam uji pengeringan benih di 4 hari berbeda dengan fluktuasi cuaca tajam, pemblokan berdasarkan hari jelas sangat efisien menurunkan galat. Latihan: jelaskan kapan RE bernilai mendekati atau di bawah 100%.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus lengkap koreksi Fisher untuk RE dicatat hanya untuk rujukan lanjut di Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pertimbangan pemilihan rancangan di Bab 10. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Seksi 2.2.2; Kuehl (2000), Seksi 8.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek hari pelaksanaan pada percobaan panjang padahal suhu lingkungan berubah tajam antar-hari.</p>

  </details>

  <details>
  <summary><h3>F. Contoh terpadu perancangan RAKL di lini pabrik</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan seluruh konsep blok pada konteks industri manufaktur yang melibatkan beberapa batch bahan baku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa RAKL tidak hanya berlaku bagi petak pertanian, melainkan sangat luas di bidang teknik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus: membandingkan 3 formula pelumas terhadap keausan logam pada 4 batch logam berbeda.</li><li>Batch logam menjadi blok ($b=4$); 3 formula diacak di tiap batch ($t=3$, $N=12$, $df_E=6$).</li><li>Pemisahan variasi antar-batch dari efek sejati pelumas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter desain: <code>Desain = RAKL</code>, $t=3$, $b=4$, $N=12$, $df_E = (3-1)(4-1) = 6$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun: (1) definisikan blok (batch); (2) pastikan tiap batch menghasilkan 3 spesimen identik; (3) acak penempatan formula di tiap batch; (4) dokumentasikan kode <code>B1–B4</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 batch baja pemasok berbeda masing-masing dipotong menjadi 3 sampel uji gesek. Formula {F1, F2, F3} diacak terpisah pada setiap batch sehingga perbedaan kekerasan baja antar-batch terserap ke blok. Latihan: ubah desain bila tersedia 5 batch logam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan perhitungan uji lanjut antar-formula (cakupan Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum melangkah ke blok dua arah (RBSL) di Bab 8. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 4.1; Dean, Voss &amp; Draguljić (2017), Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji formula F1 pada Batch 1–2 dan formula F2 pada Batch 3–4 sehingga batch tercampur dengan perlakuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Rancangan bujur sangkar latin ringkas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan Rancangan Bujur Sangkar Latin (RBSL / Latin Square Design) secara ringkas untuk mengendalikan dua sumber keragaman lingkungan sekaligus.</p>

  <details>
  <summary><h3>A. Pengendalian dua sumber faktor pengganggu sekaligus</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan situasi khusus ketika satu blok tidak cukup karena terdapat dua gradien lingkungan yang saling tegak lurus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana baris dan kolom dalam matriks bujur sangkar mengontrol dua faktor pengganggu tanpa menambah jumlah unit secara meledak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Contoh dua gradien: kesuburan lahan (utara–selatan) sekaligus naungan pohon (barat–timur).</li><li>Contoh industri: jenis mesin (baris) dan operator/shift kerja (kolom).</li><li>Syarat ketat: jumlah baris, jumlah kolom, dan jumlah perlakuan harus sama ($t \times t$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RBSL orde-$t$ menempatkan $t$ perlakuan ke dalam kisi $t \times t$ ($N = t^2$ unit) sehingga tiap perlakuan muncul tepat satu kali di setiap baris dan kolom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek kelayakan: (1) pastikan ada 2 faktor pengganggu besar; (2) pastikan keduanya tidak saling berinteraksi kuat dengan perlakuan; (3) pastikan keduanya memiliki tepat $t$ kategori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji 4 jenis ban ($t=4$) pada 4 mobil berbeda (baris) dan 4 posisi roda (kolom) menggunakan tepat $4^2 = 16$ pengamatan. Latihan: identifikasi pasangan baris dan kolom untuk uji 3 jenis bahan bakar pada 3 mobil dan 3 pengemudi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bujur sangkar Graeco-Latin (3 faktor pengganggu) tidak dibahas dalam buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 6 (0 blok) dan Bab 7 (1 blok). <em>Sumber rujukan:</em> Montgomery (2019), Seksi 4.2; Gomez &amp; Gomez (1984), Seksi 2.2.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai RBSL padahal jumlah operator adalah 3 sementara jumlah perlakuan adalah 5.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi bujur sangkar standar dan pengacakan</h3></summary>

  <p><strong>Catatan:</strong> Melatih cara membuat satu kisi bujur sangkar Latin sah lalu mengacak baris, kolom, dan label perlakuannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada pelanggaran syarat muncul tunggal per baris dan kolom.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bentuk standar (<em>standard square</em>): baris pertama dan kolom pertama tersusun berurutan (A, B, C, D).</li><li>Acak urutan seluruh baris secara bebas.</li><li>Acak urutan seluruh kolom, dan acak penetapan huruf ke nama perlakuan nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $t=4$, terdapat 4 bujur sangkar tereduksi berbeda dan 576 total susunan RBSL yang sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis bentuk baku $t \times t$; (2) tukar posisi baris menurut permutasi acak; (3) tukar posisi kolom menurut permutasi acak; (4) verifikasi ulang bahwa tiap huruf muncul tepat sekali di tiap baris dan kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kisi sah $4 \times 4$ setelah pengacakan: Baris 1 [B, D, A, C], Baris 2 [C, A, D, B], Baris 3 [A, C, B, D], Baris 4 [D, B, C, A]. Latihan: periksa apakah ada huruf ganda pada salah satu baris atau kolomnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengacakan lintas-siklus untuk rancangan <em>crossover</em> farmasi lanjut tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip randomisasi Bab 4 ke desain dua arah. <em>Sumber rujukan:</em> Kuehl (2000), Bab 8; Montgomery (2019), Seksi 4.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai langsung kisi diagonal berpola tetap (A-B-C-D tergeser) tanpa mengacak baris dan kolomnya.</p>

  </details>

  <details>
  <summary><h3>C. Derajat bebas galat dan batas ukuran orde-t</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kelemahan utama RBSL pada jumlah perlakuan kecil ($t=3$) akibat sempitnya derajat bebas galat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca mengevaluasi kapan RBSL terlalu rapuh secara derajat bebas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$df_{\text{total}} = t^2 - 1$.</li><li>$df_{\text{baris}} = t - 1$, $df_{\text{kolom}} = t - 1$, $df_{\text{perlakuan}} = t - 1$.</li><li>$df_{\text{galat}} = (t - 1)(t - 2)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan cepat: $t=3 \Rightarrow df_E = 2$; $t=4 \Rightarrow df_E = 6$; $t=5 \Rightarrow df_E = 12$; $t=6 \Rightarrow df_E = 20$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: hindari RBSL tunggal untuk $t \le 3$ karena $df_E = 2$ sangat tidak stabil; biasanya RBSL paling efektif pada rentang $4 \le t \le 8$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $t=3$, dari $9$ total unit ($df_{\text{total}}=8$), baris, kolom, dan perlakuan masing-masing mengambil $2$ derajat bebas sehingga galat hanya tersisa $2$. Latihan: hitung $df_E$ untuk RBSL orde $t=5$ dan $t=7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pengulangan beberapa bujur sangkar Latin ($r$ replikasi bujur sangkar) hanya disinggung sebagai solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi parameter penting pada tabel pemilihan rancangan Bab 10–11. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 4.2; Gomez &amp; Gomez (1984), Seksi 2.2.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih RBSL $3 \times 3$ tunggal lalu heran karena estimasi galat sangat tidak stabil.</p>

  </details>

  <details>
  <summary><h3>D. Model aditif RBSL dan syarat tanpa interaksi</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan struktur linier respons yang memisahkan efek baris, kolom, dan perlakuan secara aditif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa interaksi di antara ketiga komponen akan merusak estimasi galat pada RBSL.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Komponen baris ($\alpha_i$), kolom ($\beta_j$), dan perlakuan ($\tau_k$).</li><li>Asumsi bahwa efek baris tidak berubah menurut kolom maupun perlakuan.</li><li>Konsekuensi bila interaksi nyata justru muncul (galat membengkak).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model RBSL: $Y_{ijk} = \mu + \alpha_i + \beta_j + \tau_k + \varepsilon_{ijk}$, dengan $i, j, k \in \{1,\dots,t\}$ dan $\varepsilon_{ijk} \stackrel{\text{i.i.d.}}{\sim} N(0, \sigma^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek awal: pastikan secara fisis baris, kolom, dan perlakuan bekerja saling menambah (tidak saling membalik peringkat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika Mobil 1 selalu lebih boros 0,5 km/L pada semua jenis ban dan semua posisi roda, asumsi aditif baris terpenuhi. Latihan: sebutkan satu kasus di mana posisi roda justru berinteraksi tajam dengan jenis ban.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis ANOVA komputasional RBSL.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas terhadap rancangan faktorial Buku 26. <em>Sumber rujukan:</em> Dean, Voss &amp; Draguljić (2017), Bab 10; Kuehl (2000), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai RBSL untuk meneliti interaksi antara baris dan kolom padahal keduanya harus diasumsikan tidak berinteraksi.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan praktis dan kehilangan data di RBSL</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kerentanan RBSL dibanding RAL dan RAKL ketika satu sel rusak atau nilai $t$ terlalu besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca mempertimbangkan risiko operasional sebelum berkomitmen pada struktur bujur sangkar kaku.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk $t$ besar (mis. $t=10$), dibutuhkan $N=100$ unit sehingga mahal dan sulit menjaga homogenitas.</li><li>Hilangnya satu unit merusak simetri keseimbangan baris dan kolom sekaligus.</li><li>Mengapa pengulangan RBSL penuh lebih rumit daripada menambah satu blok RAKL.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertumbuhan jumlah unit bersifat kuadratik: $N = t^2$, dibandingkan linear $N = tr$ pada RAL/RAKL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi risiko: bila probabilitas kerusakan unit di lapangan tinggi, pertimbangkan apakah RAKL dengan blok cadangan lebih aman daripada RBSL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan perlakuan dari $t=4$ ke $t=8$ melipatgandakan unit RBSL dari $16$ menjadi $64$ (naik 4 kali lipat). Latihan: bandingkan jumlah unit $t=6$ antara RBSL dan RAKL ($b=4$).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur substitusi data hilang di RBSL tidak dihitung pada buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup komparatif menuju galat percobaan Bab 9. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Seksi 2.2.3; Montgomery (2019), Seksi 4.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan RBSL pada lahan yang sangat rawan banjir tanpa mempertimbangkan dampak hilangnya beberapa petak.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan perbandingan struktural RAL, RAKL, dan RBSL</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan ketiga rancangan klasik dalam satu tabel keputusan cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperjelas perbedaan jumlah blok, struktur pengacakan, total unit, dan rumus $df_E$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>RAL: 0 blok, pengacakan penuh, $df_E = t(r-1)$.</li><li>RAKL: 1 blok, pengacakan per blok, $df_E = (t-1)(b-1)$.</li><li>RBSL: 2 blok ortogonal, acak baris-kolom-label, $df_E = (t-1)(t-2)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom perbandingan: <code>Rancangan</code> | <code>Faktor Pengganggu</code> | <code>Pengacakan</code> | <code>Total Unit</code> | <code>df Galat</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini untuk menyaring kandidat rancangan berdasarkan jumlah gradien lingkungan yang jelas diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh untuk $t=4$ ($N=16$): RAL ($r=4$) &rarr; $df_E=12$; RAKL ($b=4$) &rarr; $df_E=9$; RBSL ($4\times 4$) &rarr; $df_E=6$. Latihan: lengkapi baris yang sama untuk $t=5, N=25$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus perbandingan struktur; contoh kasus penuh disatukan di Bab 10 dan 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan langsung mengantar ke Bab 9 &amp; Bab 10. <em>Sumber rujukan:</em> Montgomery (2019), Bab 3–4; Kuehl (2000), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih rancangan berdasarkan kebiasaan rekan kerja alih-alih jumlah sumber variasi nyata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Galat percobaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah sumber, sifat, dan strategi pengendalian galat percobaan sebagai ukuran keragaman latar yang menentukan kepekaan eksperimen.</p>

  <details>
  <summary><h3>A. Pengertian galat percobaan versus kesalahan kerja</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan variasi alami acak antar-unit (<em>experimental error</em>) dari kelalaian teknis manusia (<em>mistake/blunder</em>).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa galat percobaan adalah fenomena tak terhindarkan yang wajib diukur, sedangkan kelalaian harus dicegah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Galat percobaan: variasi respons antara dua unit yang diberi perlakuan identik.</li><li>Kesalahan kerja: salah takar dosis, salah catat angka, atau tertukarnya label sampel.</li><li>Kesalahan kerja tidak bisa diperbaiki dengan menambah ulangan acak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol ragam galat percobaan adalah $\sigma^2$ (diduga dari $s^2$ atau $MS_E$ pada tahap analisis).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit data: bila muncul angka sangat ganjil, periksa buku catatan lapangan apakah itu kesalahan tulis sebelum langsung menyebutnya variasi alami.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih bobot panen $0{,}3$ kg antar-petak padi varietas sama adalah galat percobaan alami; tertukarnya karung panen petak A dan B adalah kesalahan kerja. Latihan: klasifikasikan empat kejadian lapangan menjadi galat alami atau kelalaian kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode statistika pendeteksian pencilan formal dibahas pada analisis data (Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari seluruh bab rancangan dan pengelolaan lapangan Bab 17. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2; Montgomery (2019), Seksi 1.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus data yang dianggap 'terlalu tinggi atau rendah' hanya karena tidak sesuai dugaan tanpa bukti kesalahan kerja.</p>

  </details>

  <details>
  <summary><h3>B. Sumber-sumber utama galat percobaan</h3></summary>

  <p><strong>Catatan:</strong> Menginventarisasi asal variasi acak dari karakteristik unit, lingkungan mikro, hingga alat ukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca menelusuri komponen mana yang paling layak dikendalikan pada anggaran terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Variabilitas bawaan unit (genetik bibit, sifat batch bahan baku).</li><li>Heterogenitas lingkungan mikro (cahaya, kelembapan, posisi rak).</li><li>Galat prosedur aplikasi dan ketidakpresisian instrumen pengukuran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total ragam galat: $\sigma^2_{\text{total}} = \sigma^2_{\text{unit}} + \sigma^2_{\text{lingkungan}} + \sigma^2_{\text{aplikasi}} + \sigma^2_{\text{ukur}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur diagnosis: (1) periksa konsistensi alat ukur; (2) periksa keseragaman bahan baku; (3) periksa gradien ruang; (4) prioritaskan pengendalian sumber terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila timbangan memiliki ketelitian $0{,}01$ g namun variasi antar-sampel mencapai $5$ g, mengganti timbangan mahal tidak banyak menurunkan $\sigma^2_{\text{total}}$. Latihan: susun urutan prioritas pengendalian sumber galat pada percobaan pengeringan gabah.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis dekomposisi komponen varians lanjut menjadi milik teks lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2D dan Bab 3D dengan Bab 17. <em>Sumber rujukan:</em> Kuehl (2000), Bab 1; Gomez &amp; Gomez (1984), Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira membeli sensor lebih mahal otomatis menyelesaikan masalah variasi bahan baku yang tidak seragam.</p>

  </details>

  <details>
  <summary><h3>C. Koefisien keragaman sebagai indikator mutu percobaan</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan metrik CV (<em>coefficient of variation</em>) sebagai ukuran relatif galat percobaan terhadap rata-rata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memudahkan perbandingan tingkat keandalan eksperimen antar-variabel atau antar-musim yang bersatuan sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>CV menyatakan simpangan baku galat dalam persen terhadap rata-rata keseluruhan.</li><li>CV rendah menandakan kontrol percobaan relatif ketat; CV tinggi menandakan variasi latar besar.</li><li>Konteks bidang: percobaan laboratorium lazim memiliki CV lebih kecil daripada percobaan lapangan terbuka.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{CV} = \frac{s}{\bar{Y}} \times 100\%$ (hanya bermakna pada skala rasio dengan $\bar{Y} > 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi praktis: bandingkan CV Anda terhadap kisaran tipikal studi sejenis di literatur (mis. percobaan hasil gabah lapangan vs uji kimia laboratorium).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: percobaan dengan $\bar{Y} = 5{,}0$ ton/ha dan $s = 0{,}5$ ton/ha memiliki $\text{CV} = (0{,}5/5{,}0)\times 100\% = 10\%$. Latihan: hitung CV untuk $\bar{Y} = 80$ g dan $s = 12$ g.</p>

  <h4>Batas Cakupan</h4>
  <p>CV tidak cocok digunakan bila data berada pada skala interval dengan titik nol sembarang (mis. suhu Celsius).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi indikator ringkas yang juga dirujuk pada Buku 25 dan Bab 18. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Seksi 2.2 (CV percobaan agronomi).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan patokan kaku 'CV harus di bawah 5%' untuk semua jenis eksperimen biologi lapangan terbuka.</p>

  </details>

  <details>
  <summary><h3>D. Strategi menekan galat percobaan sejak tahap desain</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan tindakan nyata guna memperkecil ragam galat tanpa merusak validitas eksternal studi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan pemilihan bahan seragam, blok yang tepat, kalibrasi alat, dan efek pinggir sebagai satu paket kendali.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pemilihan materi percobaan homogen (mis. berat awal serupa).</li><li>Penerapan blok yang tepat sasaran (RAKL atau RBSL).</li><li>Pelatihan operator dan standarisasi protokol pengukuran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan $\sigma$ setengahnya berdampak sama kuatnya terhadap ketelitian ($SE$) seperti melipatgandakan jumlah ulangan $4$ kali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist penekan galat: (1) bahan seragam? (2) gradien utama sudah diblok? (3) alat terkalibrasi? (4) tepi petak diberi penyangga?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyeragamkan bobot bibit awal sebelum ditempatkan ke pot mengurangi $\sigma$ dari $4$ g menjadi $2$ g, setara menghemat 4 kali lipat jumlah pot yang dibutuhkan. Latihan: pilih dua tindakan termurah untuk menekan galat di laboratorium kampus.</p>

  <h4>Batas Cakupan</h4>
  <p>Trade-off antara pengendalian terlalu ketat dan kemampuan generalisasi dibahas di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis ulangan Bab 16. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.4; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan penambahan ulangan besar-besaran sebagai satu-satunya cara memperbaiki desain yang berantakan.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan galat percobaan dengan kemampuan mendeteksi efek</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara intuitif bagaimana rasio sinyal perlakuan terhadap derau galat menentukan kepekaan percobaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadi jembatan alami menuju rumus estimasi jumlah ulangan pada Bab 16.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sinyal: selisih nyata yang ingin dideteksi ($\delta$).</li><li>Derau: simpangan baku galat percobaan ($\sigma$).</li><li>Ketika rasio $\delta / \sigma$ kecil, eksperimen membutuhkan lebih banyak ulangan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sinyal terhadap derau terstandar: $d = \frac{\delta}{\sigma}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi konseptual: bila perbedaan target $\delta$ lebih kecil dari $0{,}5\sigma$, rancangan berulangan kecil hampir pasti kesulitan menangkapnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mendeteksi peningkatan hasil panen sebesar $0{,}4$ ton/ha jauh lebih mudah bila $\sigma = 0{,}2$ ton/ha ($d=2{,}0$) dibanding bila $\sigma = 0{,}8$ ton/ha ($d=0{,}5$). Latihan: hitung rasio $d$ untuk $\delta = 5$ unit dan $\sigma = 10$ unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan formal kurva daya uji dan analisis varians penuh menjadi milik Buku 15 dan 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan langsung menjadi pintu masuk Bab 10 (Memilih Rancangan). <em>Sumber rujukan:</em> Montgomery (2019), Seksi 3.7; Dean, Voss &amp; Draguljić (2017), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan kecil secara angka pasti mudah terdeteksi tanpa melihat besarnya ragam galat latar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Memilih rancangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan alur keputusan praktis untuk memilih di antara RAL, RAKL, dan RBSL berdasarkan struktur lingkungan, jumlah faktor pengganggu, dan batasan sumber daya.</p>

  <details>
  <summary><h3>A. Diagram alur pemilihan berdasarkan jumlah gradien</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan pohon keputusan sederhana yang menanyakan jumlah sumber variasi pengganggu utama di lokasi percobaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pemilihan rancangan bertumpu pada kondisi fisik nyata, bukan kebiasaan atau selera pribadi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Nol sumber variasi besar (lingkungan seragam) &rarr; RAL.</li><li>Satu sumber variasi besar (gradien tanah/hari/batch) &rarr; RAKL.</li><li>Dua sumber variasi besar ortogonal dengan kategori sama banyak ($t \times t$) &rarr; RBSL.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah efisiensi: pilih rancangan paling sederhana yang tetap berhasil mengeluarkan seluruh sumber variasi besar yang diketahui.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) daftar semua faktor pengganggu yang mungkin; (2) tandai yang sangat kuat dan terkendali; (3) hitung banyaknya (0, 1, atau 2) lalu tetapkan desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji ketahanan 4 merek cat di satu dinding dengan paparan hujan seragam cocok memakai RAL; di 4 dinding berbeda arah mata angin cocok memakai RAKL; jika sekaligus diuji di 4 ketinggian dinding berbeda, RBSL $4\times 4$ dapat dipilih. Latihan: tentukan rancangan untuk uji 3 jenis pakan di 5 kandang berbeda suhu.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan rancangan faktorial majemuk atau <em>split-plot</em> dibahas di Buku 26 dan teks lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan seluruh Bab 6–8 menjadi alat pilih praktis. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.4; Gomez &amp; Gomez (1984), Seksi 2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai RAKL padahal ruang laboratorium sudah terkendali penuh sehingga kehilangan derajat bebas galat.</p>

  </details>

  <details>
  <summary><h3>B. Menilai kapan lingkungan cukup homogen untuk RAL</h3></summary>

  <p><strong>Catatan:</strong> Memberi kriteria lapangan guna memastikan apakah variasi antar-unit memang cukup kecil untuk pengacakan penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi risiko meremehkan gradien lingkungan tersembunyi di ruang kerja atau rumah kaca.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pemeriksaan fisik: suhu, cahaya, kelembapan, sumber air, dan kesamaan batch bahan baku.</li><li>Catatan histori: apakah lokasi tersebut pernah menunjukkan tren posisi pada uji sebelumnya?</li><li>Keputusan konservatif: bila ragu akan adanya satu gradien nyata, pertimbangkan blok.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RAL sah ketika seluruh unit memiliki peluang awal yang serupa tanpa pola spasial atau temporal yang jelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 4 titik homogenitas: (1) sumber bahan sama? (2) kondisi iklim mikro seragam? (3) operator konsisten? (4) durasi pelaksanaan singkat?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inkubator modern bersirkulasi udara merata mendukung RAL, sedangkan meja dekat jendela kaca yang terkena sinar matahari pagi menuntut blok jarak dari jendela. Latihan: evaluasi homogenitas ruang praktikum komputer untuk eksperimen antarmuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji formal homogenitas varians (Levene/Bartlett) berada di luar cakupan rancangan awal (lihat Buku 16 &amp; 25).</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas syarat Bab 6A dan memandu latihan Bab 14. <em>Sumber rujukan:</em> Kuehl (2000), Bab 2; Montgomery (2019), Seksi 3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh meja laboratorium seragam tanpa memeriksa posisi ventilasi pendingin ruang atau jendela.</p>

  </details>

  <details>
  <summary><h3>C. Pertimbangan jumlah perlakuan dan kapasitas unit</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi keselarasan antara jumlah taraf perlakuan ($t$), kapasitas anggaran ($N_{\max}$), dan batas minimum derajat bebas galat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca menghindari rancangan yang sah di atas kertas tetapi mustahil dieksekusi di lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Syarat $N = tr$ pada RAL/RAKL versus $N = t^2$ pada RBSL.</li><li>Kesesuaian kapasitas ruang per blok terhadap jumlah perlakuan $t$.</li><li>Menyederhanakan jumlah perlakuan bila anggaran terbatas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas minimum praktis: upayakan $df_E \ge 6$ untuk studi pendahuluan dan $df_E \ge 10$–$12$ bila sumber daya memadai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: hitung kapasitas maksimum unit $N_{\max}$, periksa $df_E$ untuk tiap opsi rancangan, lalu pangkas taraf sekunder bila $df_E$ terlalu kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $t=3$ dan kapasitas $N_{\max}=9$, RBSL ($df_E=2$) sangat berisiko; RAKL 3 blok ($df_E=4$) atau RAL ($df_E=6$) lebih stabil. Latihan: bandingkan opsi RAL, RAKL, dan RBSL untuk $t=5$ dan $N_{\max}=25$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rancangan blok tak lengkap seimbang (BIBD).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5E dengan perencanaan jumlah ulangan Bab 16. <em>Sumber rujukan:</em> Dean, Voss &amp; Draguljić (2017), Bab 3; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih RBSL $6 \times 6$ padahal lahan hanya muat untuk 24 petak.</p>

  </details>

  <details>
  <summary><h3>D. Menyeimbangkan ketelitian statistik dan kemudahan eksekusi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kompromi operasional antara desain rumit berpresisi tinggi dan desain sederhana yang minim risiko salah kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengutamakan keterlaksanaan lapangan agar pengacakan dan pelabelan tidak gagal di tengah jalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Makin rumit struktur blok, makin tinggi risiko tertukarnya label atau jadwal aplikasi.</li><li>Keunggulan RAKL sebagai desain 'tengah' yang kuat dan mudah dikelola tim kecil.</li><li>Memperhitungkan lama waktu penyiapan unit dalam satu blok.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keandalan lapangan = $\text{ketelitian desain} \times (1 - \text{risiko kesalahan eksekusi})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: bila tim pelaksana terbatas, pastikan blok dapat diselesaikan seluruhnya dalam satu hari kerja agar kondisi lingkungan tetap seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam uji rasa 5 sampel minuman, membagi panelis per hari (blok = hari) dengan urutan acak jauh lebih mudah dikelola daripada memaksakan RBSL multi-sesi yang melelahkan panelis. Latihan: rancang strategi pemblokan sederhana untuk uji 4 metode pendinginan beton.</p>

  <h4>Batas Cakupan</h4>
  <p>Manajemen proyek penelitian berskala industri tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan risiko nyata pada Bab 17. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.4; Kuehl (2000), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan desain rumit yang membingungkan petugas lapangan sehingga berujung pada kesalahan penempatan perlakuan.</p>

  </details>

  <details>
  <summary><h3>E. Alasan tertulis pemilihan rancangan dalam protokol</h3></summary>

  <p><strong>Catatan:</strong> Melatih kebiasaan mendokumentasikan justifikasi pemilihan RAL, RAKL, atau RBSL dalam satu paragraf ringkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadikan alasan metodologis transparan dan mudah diaudit oleh peninjau sejawat atau dosen pembimbing.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sebutkan unit percobaan, faktor, jumlah taraf, dan potensi sumber variasi utama.</li><li>Jelaskan mengapa rancangan terpilih lebih baik daripada dua opsi lainnya.</li><li>Catat batasan asumsi yang harus dipantau selama pelaksanaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen protokol: <code>Rancangan Terpilih</code>, <code>Alasan Pemblokan/Non-Blok</code>, <code>df_E</code>, dan <code>Mitigasi Risiko</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu paragraf terstruktur berisi 3 kalimat sebelum menggambar denah final.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'RAKL ($t=4, b=4, N=16, df_E=9$) dipilih karena lahan miring memiliki satu gradien kesuburan jelas arah utara–selatan sehingga pemblokan tegak lurus lereng menekan galat, sementara tidak terdapat gradien kedua yang menuntut RBSL.' Latihan: tulis justifikasi serupa untuk uji 3 jenis baterai di inkubator seragam.</p>

  <h4>Batas Cakupan</h4>
  <p>Format praregistrasi uji klinik medis khusus berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju tabel siap pakai Bab 11. <em>Sumber rujukan:</em> Dean, Voss &amp; Draguljić (2017), Bab 1; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menulis nama rancangan di proposal tanpa menjelaskan alasan ekologis atau teknis pemilihannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel rancangan dan pemakaian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun alat bantu kerja berupa lembar ringkasan rancangan, tabel pemetaan derajat bebas, matriks denah lapangan, dan checklist audit pra-eksekusi.</p>

  <details>
  <summary><h3>A. Templat ringkasan spesifikasi percobaan</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan satu tabel identitas tunggal yang mengunci seluruh parameter desain sebelum pelaksanaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memudahkan serah terima data yang bersih dari perancang lapangan ke analis statistika.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Baris wajib: Judul/Tujuan, Respons &amp; Satuan, Faktor &amp; Taraf, Unit Percobaan, Unit Pengamatan.</li><li>Baris desain: Rancangan, Jumlah Ulangan/Blok, Total Unit ($N$), $df_E$, Metode &amp; <em>Seed</em> Acak.</li><li>Kolom catatan batas atau pengecualian protokol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan templat menjamin tidak ada ambiguitas antara unit acak dan unit ukur saat data masuk ke Buku 25.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: isi seluruh baris bersama tim sebelum mencetak label unit dan melakukan penyiapan bahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh entri: <code>Respons: Bobot gabah kering giling (ton/ha)</code> | <code>Unit Percobaan: Petak 4x5 m</code> | <code>Unit Pengamatan: Area panen bersih 3x4 m</code>. Latihan: lengkapi templat spesifikasi untuk uji ketebalan lapisan cat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi lembar kerja otomatis berbasis API.</p>

  <h4>Keterkaitan</h4>
  <p>Menghimpun seluruh Bab 1–10 ke satu format siap pakai. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.4; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirimkan berkas angka respons ke analis tanpa mencantumkan kolom blok maupun definisi unit percobaan.</p>

  </details>

  <details>
  <summary><h3>B. Tabel rumus total unit dan partisi derajat bebas</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan tabel referensi cepat perhitungan $N$ dan $df$ untuk RAL, RAKL, dan RBSL.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempercepat verifikasi aritmetika desain tanpa salah menukar rumus antar-rancangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>RAL: $df_{\text{perlakuan}} = t-1$, $df_E = t(r-1)$, $df_{\text{total}} = tr-1$.</li><li>RAKL: $df_{\text{perlakuan}} = t-1$, $df_{\text{blok}} = b-1$, $df_E = (t-1)(b-1)$.</li><li>RBSL: $df_{\text{baris}}=df_{\text{kolom}}=df_{\text{perlakuan}}=t-1$, $df_E = (t-1)(t-2)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip cek jumlah: jumlah seluruh derajat bebas sumber variasi ditambah $df_E$ harus selalu tepat sama dengan $N - 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara pakai: pilih baris sesuai desain, substitusi angka $t$ serta $r/b$, lalu verifikasi penjumlahan total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi untuk $t=5, b=4$ pada RAKL ($N=20$): $4 + 3 + 12 = 19 = 20 - 1$ (cocok). Latihan: lengkapi baris verifikasi untuk RBSL orde $t=6$ ($N=36$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel partisi ANOVA faktorial dua faktor menjadi milik Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pegangan ringkas saat mengerjakan latihan Bab 14 dan 16. <em>Sumber rujukan:</em> Montgomery (2019), Bab 3–4; Kuehl (2000), Bab 2 &amp; 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pengurangan 1 pada total unit sehingga menjumlahkan $df$ menjadi $N$, bukan $N-1$.</p>

  </details>

  <details>
  <summary><h3>C. Format matriks denah lapangan dan kode unit</h3></summary>

  <p><strong>Catatan:</strong> Mengatur tata letak visual denah fisik agar mencerminkan orientasi sebenarnya di lahan atau ruang laboratorium.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan penempatan perlakuan saat petugas di lapangan membaca tabel angka acak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sertakan arah mata angin / arah gradien lingkungan (mis. lereng turun ke selatan).</li><li>Tampilkan batas penyangga/jalan inspeksi antar-petak atau antar-blok.</li><li>Gunakan kode ringkas yang memadukan lokasi dan kode perlakuan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sel denah memuat <code>[Kode Unit] | [Kode Perlakuan]</code>, misalnya <code>B1-P2 | V3</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: gambar kisi sesuai proporsi ruang nyata, salin hasil pengacakan ke setiap sel, lalu tambahkan legenda nama perlakuan di bawah peta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh legenda: <code>V1 = Ciherang (kontrol)</code>, <code>V2 = Inpari 32</code>, dst. Arah panah menandai gradien aliran irigasi dari barat ke timur. Latihan: gambar denah berlegenda untuk RAKL 3 perlakuan &times; 3 blok di rak bertingkat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak GIS pemetaan spasial presisi.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 13 dan Bab 18. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2; Hurlbert (1984), hlm. 191.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak denah tanpa penunjuk arah gradien sehingga blok secara tidak sengaja diputar 90 derajat saat pemasangan.</p>

  </details>

  <details>
  <summary><h3>D. Format lembar pencatatan data respons siap analisis</h3></summary>

  <p><strong>Catatan:</strong> Merancang struktur tabel baris-kolom panjang (<em>tidy/long format</em>) yang langsung kompatibel dengan perangkat lunak statistik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari format tabel melebar penuh warna yang menyulitkan pemeriksaan ulang dan perhitungan ANOVA.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Satu baris mewakili tepat satu unit percobaan (atau satu sub-sampel bila dicatat sebelum dirata-rata).</li><li>Kolom baku: <code>ID_Unit</code>, <code>Blok/Baris</code>, <code>Kolom</code>, <code>Perlakuan</code>, <code>Respons</code>, <code>Catatan</code>.</li><li>Pemisahan tegas antara sel kosong (data hilang) dan angka nol nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format panjang: setiap kolom adalah satu variabel; satuan dicantumkan di nama kolom atau kamus data, bukan digabung di dalam sel angka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: siapkan templat kosong sebelum pengamatan; masukkan angka dengan desimal seragam dan beri tanda <code>NA</code> bila unit gagal diamati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: <code>B1-P2, 1, -, V3, 6.45, Normal</code> (gabah ton/ha). Latihan: ubah tabel matriks $3\times 4$ menjadi format panjang 12 baris.</p>

  <h4>Batas Cakupan</h4>
  <p>Skrip pembersihan data R/Python tingkat lanjut dibahas pada rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kelancaran serah terima ke Buku 25. <em>Sumber rujukan:</em> Dean, Voss &amp; Draguljić (2017), Bab 1; Montgomery (2019), Seksi 1.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis '6,45 ton' langsung di dalam sel angka sehingga tidak terbaca oleh perangkat lunak analisis.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa audit rancangan sebelum eksekusi</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan checklist enam butir terakhir untuk memeriksa kelayakan total desain sebelum biaya lapangan dikeluarkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangkap cacat fatal (seperti pseudoreplikasi atau perancu) sejak di meja perancangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cek 1: Apakah unit percobaan sudah dibedakan dari unit pengamatan?</li><li>Cek 2: Apakah tersedia kontrol yang relevan?</li><li>Cek 3: Apakah pengacakan benar-benar independen dan terdokumentasi <em>seed</em>-nya?</li><li>Cek 4–6: Apakah $df_E$ cukup, arah blok tepat, dan tidak ada perancu?</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesiapan: keenam butir wajib berstatus <code>YA</code> (atau alasan pengecualian tertulis) sebelum percobaan dimulai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan peninjauan bersama satu rekan independen yang tidak terlibat dalam penyusunan denah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh temuan audit: pada draf uji pupuk, petugas berencana menaruh semua kontrol di pinggir utara 'agar mudah diamati'. Cek 3 dan Cek 6 langsung menangkap bias posisi tersebut. Latihan: audit satu rancangan sederhana teman Anda memakai 6 butir ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit statistik inferensial pasca-panen menjadi milik Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 11 menuju katalog kesalahan Bab 12. <em>Sumber rujukan:</em> Hurlbert (1984), hlm. 190–194; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membeli bahan dan memulai penanaman sebelum denah dan daftar cek ditinjau ulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum perancangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah enam kekeliruan fatal yang paling sering merusak validitas percobaan beserta cara pencegahan praktisnya.</p>

  <details>
  <summary><h3>A. Pseudoreplikasi: salah menghitung jumlah ulangan</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kekeliruan menyamakan sub-sampel atau pengukuran ulang di satu wadah dengan ulangan sejati.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak fatal pseudoreplikasi terhadap kesimpulan palsu pada eksperimen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Satu akuarium berisi 20 ikan bukan 20 ulangan perlakuan suhu air.</li><li>Sepuluh kali membaca pH dari satu gelas kimia bukan 10 ulangan formulasi.</li><li>Cara memperbaiki: pisahkan wadah perlakuan sesuai unit percobaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan emas Hurlbert (1984): bila seluruh sub-sampel terkena perlakuan dari satu wadah/penerapan tunggal, nilai $r$ tetap sama dengan $1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Deteksi: telusuri mundur dari angka respons ke saat perlakuan diberikan; hitung berapa wadah independen yang menerima masing-masing taraf.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh perbaikan: daripada 1 rumah kaca berisi 20 pot untuk suhu panas dan 1 rumah kaca untuk suhu normal, gunakan minimal beberapa ruang tumbuh terpisah per taraf suhu. Latihan: koreksi kasus pseudoreplikasi pada uji metode mengajar dua kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis model tersarang (<em>nested</em>) kompleks di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas Subbab 3C dan 5B. <em>Sumber rujukan:</em> Hurlbert (1984), hlm. 187–194; Dean, Voss &amp; Draguljić (2017), Seksi 2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Meyakini semakin banyak sub-sampel diambil dari satu petak tunggal akan menyembuhkan ketiadaan ulangan petak.</p>

  </details>

  <details>
  <summary><h3>B. Menukar pengacakan dengan pola berselang-seling</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi anggapan keliru bahwa susunan sistematis (A, B, C, A, B, C) sudah bebas bias.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahaya resonansi pola sistematis dengan tren berkala lingkungan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bila lahan memiliki galur irigasi berulang tiap 3 petak, pola A-B-C berulang membuat A selalu jatuh di saluran basah.</li><li>Pola sistematis menghilangkan dasar probabilistik uji inferensi.</li><li>Wajib diganti pengacakan independen berbasis tabel atau digital.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pengacakan sah, setiap permutasi perlakuan yang diperbolehkan desain memiliki peluang sama untuk terpilih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi: gantikan pola manual berulang dengan hasil pengurutan bilangan acak ber-<em>seed</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: menyusun pot 1–9 sebagai [A, B, C, A, B, C, A, B, C] di sepanjang pipa tetes. Benar: acak independen tiap blok di RAKL. Latihan: jelaskan potensi bias bila pengujian mesin selalu dimulai dari bahan A setiap pagi.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain kuasi-eksperimen sistematis khusus tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan aturan Bab 4. <em>Sumber rujukan:</em> Fisher (1935), Bab 2; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pola A-B-C berulang terlihat 'lebih rapi' dan karenanya lebih baik dari hasil pengacakan.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan perancu antara perlakuan dan waktu/operator</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan rusaknya inferensi ketika pelaksanaan satu perlakuan selalu terikat pada hari, alat, atau teknisi berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan cara memutus perancu melalui penugasan silang atau pemblokan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Perancu hari: seluruh uji A hari Senin, seluruh uji B hari Selasa.</li><li>Perancu alat: timbangan 1 untuk A, timbangan 2 untuk B.</li><li>Solusi: setiap hari/operator menangani seluruh perlakuan secara acak (blok).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila perlakuan $T_i$ selalu berpasangan dengan kondisi latar $L_i$, efek teramati ialah $\tau_i + \lambda_i$ yang tidak dapat dipisahkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbaikan: jadikan hari/operator/alat sebagai blok di RAKL sehingga semua perlakuan hadir setara di setiap kondisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: Teknisi 1 mengukur seluruh sampel perlakuan kontrol, Teknisi 2 mengukur perlakuan uji. Benar: tiap teknisi mengukur separuh kontrol dan separuh uji dalam urutan acak. Latihan: hilangkan perancu pada skenario uji pengawet susu di dua kulkas.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan tercampur parsial (<em>fractional factorial confounding</em>) tidak diulas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 2E dan Bab 7. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.2 &amp; 4.1; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan perbedaan alat setelah data terkumpul karena gagal membagi beban alat secara merata.</p>

  </details>

  <details>
  <summary><h3>D. Menempatkan blok searah dengan gradien lingkungan</h3></summary>

  <p><strong>Catatan:</strong> Mengkritisi kesalahan arah orientasi blok yang gagal menciptakan keseragaman di dalam blok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan dampak terbaliknya efisiensi pemblokan akibat salah arah sumbu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Blok seharusnya memotong gradien secara tegak lurus (sejajar garis kontur).</li><li>Bila blok sejajar arah lereng, bagian atas dan bawah blok tetap berbeda drastis.</li><li>Akibatnya keragaman lingkungan justru terjebak di dalam galat percobaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemblokan efektif meminimalkan ragam dalam blok $\sigma^2_{\text{dalam}}$ dan memaksimalkan selisih antar-blok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbaikan: gambar kontur atau panah arah gradien (cahaya, aliran air, kemiringan), lalu putar orientasi blok 90 derajat dari panah tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sawah yang miring dari utara (tinggi) ke selatan (rendah), tiap blok harus memanjang barat–timur (Blok 1 di utara, Blok 2 di tengah, Blok 3 di selatan). Latihan: betulkan denah blok pada meja tanam yang disinari lampu dari sisi kiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan tren spasial kontinu berada di luar cakupan Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 7A. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Seksi 2.2.2; Montgomery (2019), Seksi 4.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih bentuk blok kotak persegi secara sembarang tanpa memetakan arah gradien lokasi.</p>

  </details>

  <details>
  <summary><h3>E. Terlalu sedikit ulangan atau tidak menyertakan kontrol</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kegagalan memperoleh kesimpulan bermakna saat ulangan terlalu tipis ($df_E$ sempit) atau pembanding dasar hilang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan perlunya keseimbangan antara ambisi jumlah perlakuan dan kecukupan bukti.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$r=1$ atau $df_E \le 2$ membuat taksiran ragam galat sangat rapuh.</li><li>Tanpa kontrol, peningkatan relatif terhadap standar tidak dapat dibuktikan.</li><li>Perbaikan: fokuskan ke sedikit perlakuan utama dengan ulangan memadai dan kontrol jelas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiadaan kontrol memutus perbandingan $\Delta_i = \mu_i - \mu_{\text{kontrol}}$; $df_E$ terlalu kecil menurunkan stabilitas estimasi $\sigma^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit dini: sebelum memulai, periksa adanya perlakuan kontrol serta pastikan $df_E$ memenuhi ambang rencana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji 8 jenis pupuk masing-masing 1 petak tanpa petak kontrol tidak memberi kesimpulan sah mengenai pupuk mana yang melampaui praktik baku. Latihan: usulkan revisi jumlah taraf dan ulangan untuk batas 16 petak.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan kurva daya formal diserahkan ke Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2C dan Bab 5E. <em>Sumber rujukan:</em> Kuehl (2000), Bab 1; Fisher (1935), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengorbankan petak kontrol demi memuat satu varietas uji tambahan.</p>

  </details>

  <details>
  <summary><h3>F. Tidak mendokumentasikan kejadian luar biasa di lapangan</h3></summary>

  <p><strong>Catatan:</strong> Mengulas bahaya hilangnya informasi tentang gangguan acak (<em>non-demonic intrusion</em>) seperti hama, mati lampu, atau salah siram.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan pentingnya buku catatan harian agar kejanggalan data dapat ditafsirkan secara jujur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Contoh gangguan: satu petak diserang tikus, listrik inkubator padam 2 jam, satu wadah tumpah.</li><li>Pencatatan segera dengan cap waktu dan ID unit terdampak.</li><li>Transparansi pelaporan apakah data diikutkan atau diberi perlakuan khusus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gangguan tak terduga (<em>non-demonic intrusion</em>, Hurlbert 1984) dapat merusak independensi atau meratakan efek perlakuan bila tak terdeteksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: sediakan kolom <code>Catatan Lapangan</code> pada lembar kerja harian; tulis bahkan kejadian kecil beserta dugaan dampaknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencatat 'Hujan lebat merendam petak B2-P4 selama 4 jam pada hari ke-12' memberi dasar objektif saat meninjau nilai panen rendah di petak tersebut. Latihan: buat templat log gangguan 4 kolom untuk eksperimen fermentasi 7 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode imputasi statistik data hilang dibahas pada analisis lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebagai bekal latihan Bab 13–14. <em>Sumber rujukan:</em> Hurlbert (1984), hlm. 191; Montgomery (2019), Seksi 1.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan catatan kegagalan teknis agar hasil terlihat 'mulus'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan randomisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih keterampilan teknis menghasilkan, memverifikasi, dan mendokumentasikan denah pengacakan untuk RAL, RAKL, dan RBSL.</p>

  <details>
  <summary><h3>A. Latihan pengacakan penuh untuk RAL</h3></summary>

  <p><strong>Catatan:</strong> Mempraktikkan penugasan acak penuh dari daftar perlakuan seimbang ke petak/botol bernomor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pemakaian aturan objektif tanpa campur tangan subjektif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus: $t=3$ formula minuman (A, B, C) dan $r=4$ ulangan ($N=12$ botol).</li><li>Langkah menempelkan bilangan acak ber-<em>seed</em> lalu mengurutkan.</li><li>Pemeriksaan jumlah akhir kemunculan tiap huruf.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat validitas RAL: setiap perlakuan muncul tepat $r=4$ kali dan tidak ada urutan pola yang dipaksakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan: (1) tulis 12 label; (2) pasangkan bilangan acak; (3) urutkan naik; (4) pindahkan ke denah 2&times;6; (5) cek keseimbangan frekuensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil sah: [C, A, B, A, C, B / B, A, C, C, B, A] (masing-masing 4 kali). Latihan: lakukan pengacakan penuh serupa untuk $t=4, r=3$ ($N=12$ cawan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung nilai respons akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 4B dan Bab 6B. <em>Sumber rujukan:</em> Kuehl (2000), Bab 2; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah satu dua posisi secara manual setelah melihat hasil acak karena merasa ada dua huruf berdekatan.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pengacakan independen per blok pada RAKL</h3></summary>

  <p><strong>Catatan:</strong> Melatih penyusunan denah RAKL dengan pengacakan terpisah untuk setiap blok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak terjadi penyalinan urutan antar-blok.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus: $t=4$ metode pengawetan dan $b=3$ blok suhu ruang ($N=12$).</li><li>Pengacakan Blok 1, lalu pengacakan ulang independen Blok 2, dan Blok 3.</li><li>Pencatatan denah akhir matriks $3 \times 4$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah RAKL: tiap baris memuat himpunan penuh $\{T_1, T_2, T_3, T_4\}$ masing-masing tepat satu kali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: jalankan prosedur pengacakan sebanyak $b$ kali terpisah; beri kode unik blok dan unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil sah: Blok 1 [D, B, A, C], Blok 2 [A, D, C, B], Blok 3 [C, A, B, D]. Latihan: buat denah baru untuk $t=3$ perlakuan dan $b=5$ blok menggunakan undian kertas atau fungsi acak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas blok tak lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 7B. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Seksi 2.2.2; Montgomery (2019), Seksi 4.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengacak 1 blok lalu menggeser secara siklik ke blok berikutnya.</p>

  </details>

  <details>
  <summary><h3>C. Latihan pengacakan baris dan kolom pada RBSL</h3></summary>

  <p><strong>Catatan:</strong> Mempraktikkan transformasi bujur sangkar Latin standar menjadi kisi acak yang sah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengecekan integritas syarat tunggal di setiap baris dan kolom setelah pertukaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus: $t=4$ orde bujur sangkar ($N=16$).</li><li>Permutasi acak urutan baris, kemudian permutasi acak urutan kolom.</li><li>Pemetaan acak label huruf A–D ke perlakuan nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah RBSL: untuk setiap baris $i$ dan setiap kolom $j$, himpunan kode di dalamnya tepat berukuran $t$ tanpa duplikat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) mulai dari kisi standar $4 \times 4$; (2) acak baris; (3) acak kolom; (4) audit tiap baris dan kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari standar [A,B,C,D / B,C,D,A / C,D,A,B / D,A,B,C], tukar urutan baris ke [3,1,4,2] lalu urutan kolom ke [2,4,1,3] menghasilkan kisi sah baru. Latihan: jalankan urutan pertukaran berbeda dan buktikan keabsahannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengacakan bujur sangkar Graeco-Latin tidak dilatihkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8B secara praktis. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 4.2; Kuehl (2000), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar dua sel tunggal secara acak tanpa menukar seluruh baris/kolom sehingga menimbulkan huruf ganda.</p>

  </details>

  <details>
  <summary><h3>D. Latihan mengacak urutan waktu pelaksanaan pengujian</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara mengacak urutan pengukuran atau penyiapan sampel harian di samping pengacakan ruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekan bias kelelahan operator, perubahan suhu ruang harian, dan pergeseran kalibrasi alat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus: 12 sampel dari 3 perlakuan yang harus dibaca satu per satu oleh spektrofotometer.</li><li>Membuat daftar urutan baca acak #1 s.d. #12.</li><li>Mencatat waktu baca aktual di lembar log.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengacakan ganda memisahkan urutan pengamatan dari indeks kode perlakuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: setelah kode unit ditetapkan, bangkitkan satu kolom acak baru khusus untuk menentukan nomor urut waktu pembacaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: urutan baca #1–#4 adalah [B2, A4, C1, B1], bukan seluruh A1–A4 dibaca lebih dahulu. Latihan: susun jadwal baca acak untuk 9 sampel dalam 3 sesi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan antrean operasional pabrik skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4E. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.2 &amp; 3.1; Dean, Voss &amp; Draguljić (2017), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur seluruh sampel perlakuan A di pagi hari dan seluruh perlakuan B di sore hari.</p>

  </details>

  <details>
  <summary><h3>E. Latihan audit kesalahan pada hasil pengacakan</h3></summary>

  <p><strong>Catatan:</strong> Menguji kemampuan pembaca menemukan cacat tersembunyi pada contoh denah pengacakan orang lain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan prinsip RAL, RAKL, dan RBSL dalam bentuk soal evaluasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mendeteksi perlakuan hilang atau ganda dalam blok RAKL.</li><li>Mendeteksi duplikat kolom pada RBSL.</li><li>Mendeteksi pola sistematis berulang yang menyamar sebagai acak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Output audit: <code>Status (Sah/Cacat)</code>, <code>Lokasi Cacat</code>, dan <code>Cara Perbaikan</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa frekuensi per perlakuan, syarat per blok/baris/kolom, serta ketiadaan pola manual teratur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh cacat: pada kisi RBSL $3\times 3$ tertulis [A,B,C / B,A,C / C,A,B]; kolom 3 memuat dua huruf C dan kolom 2 memuat dua huruf A. Latihan: audit tiga denah contoh singkat lalu perbaiki kesalahannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus verifikasi denah sebelum pengumpulan data.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum masuk ke latihan memilih rancangan Bab 14. <em>Sumber rujukan:</em> Kuehl (2000), Bab 8; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa jumlah total tiap perlakuan tanpa mengecek sebarannya di dalam setiap baris, kolom, atau blok.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan memilih rancangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengasah ketajaman menentukan rancangan terbaik (RAL, RAKL, atau RBSL) beserta perhitungan $N$ dan $df_E$ dari ragam soal cerita lintas disiplin.</p>

  <details>
  <summary><h3>A. Latihan skenario laboratorium seragam (RAL)</h3></summary>

  <p><strong>Catatan:</strong> Melatih identifikasi lingkungan homogen dan pemanfaatan RAL dengan tepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pemetaan faktor, taraf, unit, ulangan, serta $df_E$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus uji 4 suhu pengeringan bahan dalam satu oven terkendali.</li><li>Kasus uji 3 jenis katalis kimia pada reaktor kaca seragam.</li><li>Pengecekan alasan mengapa blok tidak diperlukan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban memuat: <code>Rancangan</code>, <code>Alasan</code>, <code>N</code>, dan <code>df_E</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan tidak ada faktor pengganggu besar; (2) pilih RAL; (3) hitung $N=tr$ dan $df_E=t(r-1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: 3 jenis katalis, masing-masing 5 labu Erlenmeyer seragam di satu pengaduk magnetik suhu ruang stabil &rarr; RAL, $N=15$, $df_E=12$. Latihan: selesaikan analisis untuk 4 suhu pengeringan dengan 4 ulangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rancangan faktorial dua suhu &times; katalis.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 dan Bab 10A–10B. <em>Sumber rujukan:</em> Montgomery (2019), Bab 3; Kuehl (2000), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan blok semu seperti 'nomor botol' padahal seluruh botol identik.</p>

  </details>

  <details>
  <summary><h3>B. Latihan skenario dengan satu gradien nyata (RAKL)</h3></summary>

  <p><strong>Catatan:</strong> Melatih pengenalan satu faktor pengganggu besar dan penetapan arah pemblokan yang tepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah hilangnya ketelitian akibat membiarkan variasi besar masuk ke galat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus uji 3 merek bensin pada 5 mobil berbeda.</li><li>Kasus uji 4 metode pendinginan susu di 4 hari produksi berbeda.</li><li>Kasus lahan berlereng satu arah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Blok = faktor pengganggu utama; pastikan seluruh $t$ perlakuan muncul di tiap blok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi sumber variasi terbesar; (2) jadikan blok ($b$); (3) hitung $N=tb$ dan $df_E=(t-1)(b-1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: menguji 3 merek bensin pada 5 mobil berbeda (mobil = blok) &rarr; RAKL ($t=3, b=5, N=15, df_E=8$). Latihan: tentukan desain dan $df_E$ untuk uji 4 metode pendinginan pada 4 hari berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung uji ANOVA RAKL.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7 dan Bab 10A. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 4.1; Dean, Voss &amp; Draguljić (2017), Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji merek bensin 1 hanya di Mobil 1–2 sehingga mobil tercampur dengan merek bensin.</p>

  </details>

  <details>
  <summary><h3>C. Latihan skenario dua faktor pengganggu ortogonal (RBSL)</h3></summary>

  <p><strong>Catatan:</strong> Melatih pengenalan kondisi khusus ketika baris dan kolom sama-sama bergradien serta berukuran sama dengan $t$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan efisiensi penghematan unit RBSL sekaligus pengecekan batas $df_E$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus uji 4 formula pakan pada 4 sapi dan 4 periode waktu.</li><li>Kasus uji 5 jenis lapisan aspal di 5 lajur dan 5 segmen jalan.</li><li>Cek syarat jumlah kategori sama ($t \times t$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RBSL sah jika: 2 gradien ortogonal, tanpa interaksi kuat, dan $|\text{baris}| = |\text{kolom}| = t$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi baris &amp; kolom; (2) verifikasi ukurannya sama dengan $t$; (3) hitung $N=t^2$ dan $df_E=(t-1)(t-2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: 4 formula pakan diuji pada 4 sapi (baris) selama 4 periode waktu (kolom) &rarr; RBSL $4\times 4$, $N=16$, $df_E=6$. Latihan: hitung $N$ dan $df_E$ untuk kasus 5 lapisan aspal di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyesuaian efek sisa (<em>carryover</em>) rancangan periode.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 secara kontekstual. <em>Sumber rujukan:</em> Kuehl (2000), Bab 8; Montgomery (2019), Seksi 4.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai RBSL untuk 3 perlakuan dengan 4 blok dan 5 waktu yang ukurannya tidak sama.</p>

  </details>

  <details>
  <summary><h3>D. Latihan soal campuran dengan informasi pengecoh</h3></summary>

  <p><strong>Catatan:</strong> Melatih kepekaan menyaring informasi tidak relevan dari soal cerita sebelum menetapkan desain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindarkan pembaca dari pemblokan berlebihan terhadap variabel yang sebenarnya tidak memengaruhi respons.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pengecoh warna wadah, nama petugas pencatat pasif, atau urutan alfabet bahan.</li><li>Membedakan faktor pengganggu sejati dari atribut kosmetik.</li><li>Penjelasan alasan penolakan rancangan alternatif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pilihan wajib disertai satu kalimat mengapa dua rancangan lain tidak dipilih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tulis semua variabel yang disebut di soal; (2) saring hanya variabel yang secara fisik/biologis memengaruhi $Y$; (3) tentukan rancangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila 3 jenis pupuk diuji di 12 pot sama besar di satu meja seragam namun pot diberi stiker warna berbeda untuk hiasan, warna stiker bukan blok &rarr; tetap RAL ($df_E=9$). Latihan: pecahkan dua soal campuran yang memuat satu pengecoh teknis.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan tiga desain utama buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji sintesis Bab 10–11. <em>Sumber rujukan:</em> Dean, Voss &amp; Draguljić (2017), Bab 1; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan setiap kata benda di soal cerita menjadi faktor blok tanpa alasan fisis.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memperbaiki rancangan lapangan yang keliru</h3></summary>

  <p><strong>Catatan:</strong> Melatih diagnosis dan restrukturisasi desain cacat menjadi rancangan yang memenuhi prinsip Fisher.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk kesiapan menghadapi proposal penelitian nyata di dunia akademik maupun industri.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mendeteksi perancu, pseudoreplikasi, dan kurangnya blok sekaligus.</li><li>Menyusun ulang denah, unit percobaan, dan $df_E$ baru.</li><li>Estimasi kasar biaya tambahan bila ulangan harus diperbesar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur jawaban: <code>Cacat Desain Awal</code> &rarr; <code>Dampak Risiko</code> &rarr; <code>Rancangan Perbaikan</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: audit menggunakan checklist 6 butir Bab 11E, lalu susun rancangan baru yang lolos semua butir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peneliti menguji obat A pada 10 pasien pria muda dan obat B pada 10 pasien lansia wanita (perancu usia &amp; jenis kelamin). Perbaikan: gunakan blok usia/jenis kelamin atau acak penuh kedua obat di dalam tiap kelompok. Latihan: perbaiki kasus uji pengeringan ikan pada dua lokasi berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sampai tahap desain ulang siap eksekusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum studi terapan Bab 15. <em>Sumber rujukan:</em> Hurlbert (1984), hlm. 191–194; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbaiki hanya satu cacat kecil sambil membiarkan perancu utama tetap utuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita uji dua pupuk</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah satu studi terapan skala menengah mengenai perbandingan dua jenis pupuk menggunakan prinsip lengkap Buku 24.</p>

  <details>
  <summary><h3>A. Merumuskan masalah dan memetakan variabel uji pupuk</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan kebutuhan petani/peneliti membandingkan pupuk organik cair dan pupuk anorganik standar menjadi desain operasional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan variabel respons, kontrol, unit percobaan, serta potensi gradien lahan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Perlakuan: $T_1$ = pupuk anorganik standar (kontrol positif), $T_2$ = pupuk organik cair baru ($t=2$).</li><li>Respons: bobot buah tomat segar per petak (kg/petak).</li><li>Unit percobaan: petak berukuran $2\text{ m} \times 3\text{ m}$ ($N=10$ petak).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter awal: $t=2$, $r=5$ ulangan per perlakuan, $N=10$ petak; pada RAL tersedia $df_E = 2(5-1) = 8$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tetapkan ukuran petak &amp; jarak penyangga 0,5 m; (2) pastikan bibit seragam; (3) periksa arah kemiringan lahan sebelum memilih RAL atau RAKL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lahan datar berdrainase merata memungkinkan RAL ($N=10, df_E=8$); bila terdapat lereng miring jelas, gunakan RAKL 5 blok ($N=10, df_E=4$). Latihan: bandingkan keunggulan kedua opsi tersebut bila variasi tanah cukup kuat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung uji $t$ dua sampel atau ANOVA (milik Buku 16 &amp; 25).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penerapan konkret dari Bab 1–14. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2; Montgomery (2019), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji pupuk baru pada separuh lahan bagian atas dan pupuk standar di separuh bagian bawah tanpa pengacakan.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan protokol aplikasi seragam dan batas penyangga</h3></summary>

  <p><strong>Catatan:</strong> Mengatur detail teknis agar perbedaan hasil benar-benar berasal dari jenis pupuk, bukan selisih penyiraman atau waktu aplikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melindungi independensi antar-petak dari rembesan pupuk lewat aliran air.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jadwal pemupukan seragam di pagi hari pada seluruh petak.</li><li>Parit pemisah atau jarak penyangga 0,5 m antar-petak mencegah rembesan.</li><li>Panen data hanya dari tanaman inti bagian tengah petak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek tepi diminimalkan dengan menyisakan 1 baris tanaman penyangga di sekeliling area panen inti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: susun SOP 5 butir (takar dosis, waktu aplikasi, volume air siram, pemeliharaan hama merata, dan metode penimbangan buah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap petak menerima volume air irigasi sama (10 liter/hari) dengan alat ukur terkalibrasi agar tidak muncul bias kelembapan. Latihan: tambahkan dua aturan pencegahan bias saat pemanenan buah tomat bertahap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kandungan kimia tanah rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2D dan Bab 3B ke lapangan. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 14; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyiram petak berdekatan secara langsung tanpa saluran penyangga sehingga pupuk organik merembes ke petak kontrol.</p>

  </details>

  <details>
  <summary><h3>C. Menjalankan pengacakan dan menggambar denah 10 petak</h3></summary>

  <p><strong>Catatan:</strong> Menyusun denah penempatan 10 petak secara acak penuh (opsi RAL) lengkap dengan kode unit dan legenda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan keterlacakan prosedur pengacakan sehingga dapat diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Daftar 5 kode <code>T1</code> dan 5 kode <code>T2</code>.</li><li>Pengacakan digital ber-<em>seed</em> menghasilkan peta 2 baris &times; 5 kolom.</li><li>Verifikasi keseimbangan jumlah serta sebaran ruang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format denah: Baris 1 = [P1:T2, P2:T1, P3:T1, P4:T2, P5:T1]; Baris 2 = [P6:T1, P7:T2, P8:T2, P9:T1, P10:T2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: hitung jumlah <code>T1</code> (5 petak) dan <code>T2</code> (5 petak); pastikan tidak berkumpul seluruhnya di satu baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada denah di atas, Baris 1 berisi tiga <code>T1</code> dan dua <code>T2</code>; Baris 2 berisi dua <code>T1</code> dan tiga <code>T2</code> — tersebar seimbang secara spasial. Latihan: buat ulang denah apabila lahan miring sehingga menjadi RAKL 5 blok.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis uji permutasi atas denah tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4C dan Bab 11C. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 3.1; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memindahkan petak <code>P5</code> agar berselang-seling sempurna (T2-T1-T2-T1-T2) secara manual.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun lembar data dan mencatat gangguan lapangan</h3></summary>

  <p><strong>Catatan:</strong> Menyiapkan format panjang 10 baris siap isi beserta log pemantauan kondisi cuaca atau serangan hama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan alur pencatatan profesional sejak penanaman hingga penimbangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kolom: <code>ID_Petak</code>, <code>Baris</code>, <code>Perlakuan</code>, <code>Bobot_kg</code>, <code>Catatan_Gangguan</code>.</li><li>Pencatatan bila ada satu tanaman mati atau terendam hujan di salah satu petak.</li><li>Pemisahan data petak inti dari pengamatan visual pendukung.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan analisis: setiap sel angka memuat bilangan desimal seragam tanpa teks satuan di dalamnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: verifikasi ulang kode label fisik petak sebelum angka bobot ditulis ke kolom <code>Bobot_kg</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh log: <code>P7, 2, T2, 14.20, Normal</code>; <code>P3, 1, T1, 13.85, Hama ringan daun bawah</code>. Latihan: tambahkan kolom jumlah buah per petak sebagai variabel pengamatan pendukung.</p>

  <h4>Batas Cakupan</h4>
  <p>Data dalam contoh hanya ilustrasi pembelajaran perancangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 11D dan Bab 12F. <em>Sumber rujukan:</em> Dean, Voss &amp; Draguljić (2017), Bab 1; Hurlbert (1984), hlm. 191.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan berat buah seluruh 5 petak T1 menjadi satu angka tunggal sehingga informasi ulangan hilang.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi batas kesimpulan dan kesiapan menuju Buku 16/25</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan informasi apa yang sudah sah disimpulkan dari desain dan apa yang masih memerlukan uji inferensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga batas tegas antara kualitas desain pengumpulan data dan kesimpulan beda nyata statistika.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Validitas perbandingan pada lokasi, musim tanam, dan varietas tomat tertentu.</li><li>Belum ada klaim 'pupuk baru terbukti unggul' sebelum data diuji dengan uji $t$ / ANOVA.</li><li>Saran replikasi pada musim tanam berbeda untuk memperluas generalisasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status akhir Bab 15: <code>Desain Valid &rarr; Data Siap Uji (Buku 16/25)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau ulang checklist 6 butir Bab 11E pada rancangan akhir sebelum masuk tahap analisis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila hasil uji dua pupuk hanya dikerjakan di satu musim kemarau, laporan desain mencantumkan catatan batas bahwa hasil belum tentu sama di musim hujan. Latihan: susun satu saran perbaikan bila lahan ternyata memiliki dua gradien.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis uji hipotesis beda dua rata-rata menjadi milik Buku 16 dan 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan mengantar ke Bab 16 (Menaksir banyak ulangan). <em>Sumber rujukan:</em> Montgomery (2019), Bab 3; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan pupuk baru 'lebih unggul signifikan' murni dari denah atau perbandingan rata-rata kasar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir banyak ulangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan rumus hampiran praktis dan intuisi untuk menentukan jumlah ulangan awal yang memadai sebelum percobaan dijalankan.</p>

  <details>
  <summary><h3>A. Empat bahan utama penaksir jumlah ulangan</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi parameter yang harus ditetapkan atau diperkirakan agar perhitungan $r$ tidak bersifat tebak-tebakan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan kualitatif antara tiap parameter dan besarnya kebutuhan ulangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Selisih minimum bermakna ($\delta$): makin kecil selisih yang ingin dideteksi, makin besar $r$.</li><li>Perkiraan simpangan baku galat ($\sigma$): makin bising data, makin besar $r$.</li><li>Taraf nyata ($\alpha$) dan daya uji sasaran ($1-\beta$, diulas lengkap di Buku 15).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan proporsionalitas: $r \propto \left(\frac{\sigma}{\delta}\right)^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah persiapan: (1) tetapkan $\delta$ berdasarkan nilai ekonomis/praktis; (2) peroleh estimasi $\sigma$ dari uji pendahuluan atau literatur; (3) tentukan tingkat keyakinan kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika selisih yang dianggap bermakna dipotong setengahnya ($\delta \to \delta/2$), maka kebutuhan ulangan melonjak $4$ kali lipat! Latihan: sebutkan dampak terhadap $r$ bila simpangan baku $\sigma$ ternyata dua kali lebih besar dari dugaan awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis formal kurva karakteristik operasi (OC) menjadi milik Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan rasio sinyal-derau Bab 9E. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 3.7; Kuehl (2000), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih jumlah ulangan $r=3$ sebagai 'aturan wajib universal' tanpa mempedulikan $\sigma$ dan $\delta$.</p>

  </details>

  <details>
  <summary><h3>B. Rumus hampiran sederhana jumlah ulangan dua perlakuan</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan rumus hampiran Normal praktis untuk menaksir ulangan per perlakuan guna mendeteksi selisih $\delta$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan langsung dan pembulatan ke atas ke bilangan bulat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Hampiran cepat berbasis galat baku selisih dua rata-rata.</li><li>Versi dasar dengan $z_{\alpha/2} = 1{,}96$ dan $z_{\beta} = 0{,}84$ (daya $\approx 80\%$).</li><li>Kewajiban selalu membulatkan hasil ke atas (<em>ceiling</em>).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus hampiran perbandingan dua rata-rata: $r \approx \left\lceil \frac{2 (z_{\alpha/2} + z_{\beta})^2 \sigma^2}{\delta^2} \right\rceil$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) masukkan $\sigma$ dan $\delta$ bersatuan sama; (2) kuadratkan rasio $(z_{\alpha/2} + z_{\beta})\sigma / \delta$; (3) kalikan 2; (4) bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\sigma = 4$ kg, target deteksi $\delta = 3$ kg, $\alpha=0{,}05$ dua arah ($z_{0,025}=1{,}96$), dan daya 80% ($z_{0,20}=0{,}84$): $r \approx 2 \times (2{,}80 \times 4 / 3)^2 = 2 \times 13{,}94 = 27{,}88 \rightarrow 28$ ulangan/perlakuan. Latihan: hitung ulang jika $\delta$ dilonggarkan menjadi $4$ kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan eksak dengan sebaran-$t$ non-sentral berada di Buku 15 dan perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi alat hitung cepat yang melengkapi intuisi Bab 5D. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 3.7; Dean, Voss &amp; Draguljić (2017), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan angka $27{,}2$ ke bawah menjadi $27$, atau mencampur satuan gram untuk $\sigma$ dan kilogram untuk $\delta$.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir varians awal lewat studi pendahuluan (pilot)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan cara memperoleh perkiraan $\sigma$ yang realistis ketika belum ada referensi literatur sejenis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan nilai ekonomis menjalankan percobaan skala kecil sebelum berkomitmen pada eksperimen besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Studi pendahuluan (<em>pilot study</em>) kecil untuk mengukur variasi dasar dan menguji protokol.</li><li>Penggunaan rentang kasar ($\sigma \approx \text{Rentang} / 4$) sebagai taksiran awal sangat kasar bila data minim.</li><li>Memakai data literatur jurnal sejenis (mis. CV lapangan dari Gomez &amp; Gomez).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran kasar dari CV literatur: $\hat{\sigma} = \frac{\text{CV}\%}{100} \times \bar{Y}_{\text{dugaan}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cari 1–2 studi serupa; (2) bila tidak ada, jalankan pilot kecil; (3) uji sensitivitas rumus $r$ untuk $\sigma$ rendah, sedang, dan tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila literatur melaporkan panen padi rata-rata $5{,}0$ ton/ha dengan CV $10\%$, maka taksiran awal simpangan baku ialah $\hat{\sigma} = 0{,}10 \times 5{,}0 = 0{,}50$ ton/ha. Latihan: taksir $\hat{\sigma}$ dari $\bar{Y}=80$ unit dan CV $15\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembaruan desain adaptif sekuensial.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menilai kelayakan jumlah blok pada Bab 18. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2; Kuehl (2000), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $\sigma$ dari laboratorium tertutup untuk merancang eksperimen lapangan terbuka.</p>

  </details>

  <details>
  <summary><h3>D. Menyesuaikan jumlah ulangan dengan batas anggaran</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan langkah realistis ketika hasil rumus $r$ melampaui jumlah unit maksimum yang mampu dibiayai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah peneliti menghentikan proyek atau memaksakan studi yang terlalu kecil tanpa menyadari risikonya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Opsi 1: kurangi jumlah taraf perlakuan sekunder.</li><li>Opsi 2: tekan $\sigma$ melalui pemblokan lebih baik atau penyeragaman unit.</li><li>Opsi 3: terima $\delta$ deteksi yang lebih besar dan nyatakan batasannya secara terbuka.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis sensitivitas terbalik: untuk $r_{\text{tersedia}}$, hitung selisih minimum realistis $\delta_{\min} \approx (z_{\alpha/2}+z_{\beta})\sigma\sqrt{2/r}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: bila $r_{\text{ideal}} > r_{\text{anggaran}}$, laporkan besarnya $\delta_{\min}$ yang masih mampu dideteksi dengan desain terbatas tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila anggaran hanya cukup untuk $r=8$ (bukan $28$) dengan $\sigma=4$ kg, maka $\delta_{\min} \approx 2{,}80 \times 4 \times \sqrt{2/8} = 5{,}6$ kg. Peneliti tahu bahwa efek kecil ($<3$ kg) kemungkinan besar akan terlewat. Latihan: hitung $\delta_{\min}$ untuk $r=12$ dan $\sigma=6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis daya multi-perlakuan lengkap menjadi milik Buku 15 dan 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan keputusan nyata Bab 17. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 3.7; Dean, Voss &amp; Draguljić (2017), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memangkas $r$ dari 28 menjadi 4 tanpa menyesuaikan atau mengungkapkan batas deteksi $\delta_{\min}$.</p>

  </details>

  <details>
  <summary><h3>E. Menambah margin cadangan untuk risiko kehilangan unit</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan cara menambahkan penyangga jumlah ulangan awal bila penelitian memiliki risiko kerusakan atau gugurnya unit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga agar jumlah akhir unit utuh tetap memenuhi target $df_E$ dan ketelitian yang direncanakan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Risiko gagal panen, hama, pecahnya tabung gelas, atau mundurnya responden.</li><li>Rumus koreksi tingkat bertahan ($1 - p_{\text{hilang}}$).</li><li>Pentingnya menyebarkan cadangan secara merata di semua perlakuan/blok.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah ulangan perencanaan: $r_{\text{rencana}} = \left\lceil \frac{r_{\text{target}}}{1 - p_{\text{hilang}}} \right\rceil$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: perkirakan laju kehilangan wajar ($p_{\text{hilang}}$) dari pengalaman sebelumnya, hitung $r_{\text{rencana}}$, lalu pastikan ruang mencukupi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila target akhir adalah $r=10$ petak utuh dan pengalaman menunjukkan risiko gagal 15% ($p_{\text{hilang}}=0{,}15$), maka rencanakan $\lceil 10 / 0{,}85 \rceil = 12$ petak per perlakuan. Latihan: hitung $r_{\text{rencana}}$ untuk target $r=16$ dan risiko gagal 20%.</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi imputasi bila kehilangan tetap terjadi tidak diulas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju realitas lapangan Bab 17. <em>Sumber rujukan:</em> Kuehl (2000), Bab 2; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah unit pas-pasan sehingga hilangnya 2 unit saja langsung merusak rancangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Rancangan dan galat nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini mempertemukan teori perancangan ideal dengan tantangan dunia nyata: keterbatasan fisik, kompromi generalisasi, dan pengendalian mutu operasional.</p>

  <details>
  <summary><h3>A. Keseimbangan kontrol ketat dan daya generalisasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dilema klasik: lingkungan super-terkontrol menekan galat tetapi mempersempit ruang berlakunya kesimpulan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca menyesuaikan tingkat kontrol dengan tujuan penerapan (eksplorasi laboratorium vs rekomendasi lapangan).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Laboratorium seragam menghasilkan validitas internal tinggi dan galat kecil.</li><li>Pengujian multi-lokasi/musim meningkatkan validitas eksternal bagi pengguna akhir.</li><li>Peran blok dalam menangkap variasi nyata tanpa mencemari galat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang inferensi sah suatu eksperimen terbatas pada rentang kondisi tempat unit percobaan diambil dan diacak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi: tanyakan apakah hasil akan diterapkan hanya di ruang terkendali atau di beragam kondisi nyata; bila yang kedua, hadirkan variasi tersebut sebagai blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji formula pakan hanya pada 1 galur ayam petelur di kandang ber-AC tidak langsung berlaku bagi peternakan terbuka; mengujinya di 3 tipe kandang (sebagai blok) memperluas generalisasi. Latihan: identifikasi batas ruang inferensi pada uji pupuk dalam pot rumah kaca.</p>

  <h4>Batas Cakupan</h4>
  <p>Model efek acak multi-lokasi berada di luar cakupan Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 9D ke pelaporan batas di Bab 18. <em>Sumber rujukan:</em> Kuehl (2000), Bab 1; Hurlbert (1984), hlm. 189.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi hasil percobaan skala tabung reaksi langsung ke lini produksi pabrik skala penuh.</p>

  </details>

  <details>
  <summary><h3>B. Menghadapi keterbatasan fisik ruang dan jadwal</h3></summary>

  <p><strong>Catatan:</strong> Menawarkan solusi desain praktis ketika seluruh unit tidak dapat dijalankan serentak dalam satu ruangan atau satu hari.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah kendala jadwal menjadi struktur blok waktu atau ruang yang bersih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bila kapasitas alat hanya 4 unit/hari sementara dibutuhkan 12 unit, jalankan dalam 3 hari sebagai 3 blok.</li><li>Pastikan seluruh perlakuan terwakili lengkap di tiap hari pengujian.</li><li>Menjaga keseragaman prosedur antar-sesi waktu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip blok waktu: <code>1 Sesi/Hari = 1 Blok Lengkap RAKL</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: daripada menghabiskan Hari 1 khusus untuk perlakuan A, selesaikan 1 set lengkap seluruh perlakuan di Hari 1, ulangi di Hari 2, dan seterusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk uji 4 sampel beton dengan alat uji tekan berkapasitas 4 balok/hari selama 4 hari, jadikan Hari 1–4 sebagai blok RAKL sehingga efek pengerasan waktu terserap ke blok. Latihan: atur jadwal pengujian 3 formula obat pada mesin berkapasitas 3 sampel per giliran kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rancangan blok tak lengkap untuk keterbatasan kapasitas lebih kecil dari $t$.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7A ke kendala nyata. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 4.1; Dean, Voss &amp; Draguljić (2017), Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengerjakan seluruh ulangan perlakuan A lebih dulu pada minggu pertama karena dianggap lebih praktis.</p>

  </details>

  <details>
  <summary><h3>C. Mengelola perbedaan antar-petugas dan alat ukur</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan cara mencegah variasi tersembunyi akibat teknik pembacaan yang sedikit berbeda di antara anggota tim.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan kalibrasi bersama, penyamaan metode, dan pembagian kerja berbasis blok.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bias operator dapat menyamar sebagai efek perlakuan bila tiap petugas memegang satu perlakuan khusus.</li><li>Kalibrasi bersama pada sampel referensi sebelum pengambilan data resmi.</li><li>Pencatatan kode petugas dan nomor seri alat di lembar data.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengendalian petugas: jadikan <code>Operator = Blok</code> bila jumlah petugas memadai, atau lakukan pelatihan penyamaan SOP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) buat panduan baca visual/angka bersama; (2) uji keseragaman hasil baca dua petugas pada 3 sampel sama; (3) acak penugasan atau gunakan sistem blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada penilaian mutu visual daun tanaman, dua pengamat dapat berbeda standar skor; menugaskan Pengamat 1 menilai penuh Blok 1–2 dan Pengamat 2 menilai penuh Blok 3–4 mengendalikan bias antar-pengamat. Latihan: jelaskan risiko bila Pengamat 1 menilai kontrol dan Pengamat 2 menilai perlakuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode formal <em>Gage R&amp;R</em> (pengukuran sistem) menjadi bahasan pengendalian mutu lanjutan (Buku 27).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 12C tentang perancu operator. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.4; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan dua alat ukur berbeda merek dipakai tanpa kalibrasi silang pada perlakuan berlainan.</p>

  </details>

  <details>
  <summary><h3>D. Menyikapi data hilang dan gangguan lapangan secara jujur</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan protokol keputusan etis saat sebagian unit rusak karena faktor eksternal di luar kendali peneliti.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin pelaporan utuh tanpa memanipulasi angka demi memaksakan kelengkapan tabel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Catat penyebab kerusakan setiap unit yang hilang.</li><li>Bedakan kehilangan acak murni (petir, botol pecah) dari kehilangan akibat efek perlakuan (dosis terlalu toksik mematikan tanaman).</li><li>Serahkan catatan lengkap ke tahap analisis (Buku 25) tanpa mengisi angka rekaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip kejujuran data: tandai sel gagal sebagai <code>NA</code>/hilang disertai catatan penyebab; jangan menggantinya dengan angka nol atau rata-rata secara diam-diam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) arsipkan foto/catatan gangguan; (2) periksa apakah kehilangan terkonsentrasi pada satu perlakuan; (3) lampirkan tabel unit utuh dan hilang pada laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika 1 dari 4 petak varietas A rusak karena saluran air jebol, tandai sebagai hilang akibat faktor eksternal dan catat di log; berbeda bila seluruh petak A mati karena kerentanan penyakit. Latihan: tentukan tindakan pencatatan yang etis untuk satu sampel budaya mikroba yang terkontaminasi jamur.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus pendugaan sel hilang di RAKL tidak dibahas pada buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 12F. <em>Sumber rujukan:</em> Hurlbert (1984), hlm. 191; Kuehl (2000), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi nilai <code>0</code> pada sel yang rusak akibat kecelakaan sehingga rata-rata perlakuan anjlok palsu.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi retrospektif untuk perbaikan eksperimen berikutnya</h3></summary>

  <p><strong>Catatan:</strong> Membentuk budaya belajar dari setiap siklus percobaan untuk memperkecil galat dan menghemat biaya pada studi lanjutan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan nilai CV, perbedaan antar-blok, dan catatan gangguan sebagai masukan desain generasi berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tinjau apakah blok yang dipilih benar-benar menyerap variasi besar.</li><li>Periksa apakah ukuran unit dan jumlah ulangan sudah memadai.</li><li>Simpan perkiraan simpangan baku aktual sebagai modal rumus Bab 16 bagi proyek berikutnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus perbaikan: <code>Desain Awal &rarr; Pelaksanaan &rarr; Evaluasi CV &amp; Log Gangguan &rarr; Desain Lanjutan</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 3 butir refleksi singkat tepat setelah data selesai dikumpulkan selagi ingatan lapangan masih segar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pada percobaan tahun pertama Blok Utara–Selatan tidak menunjukkan selisih nyata tetapi jadwal penyiraman pagi vs sore berbeda jauh, tahun berikutnya blok diarahkan ke waktu penyiraman. Latihan: susun 3 pertanyaan evaluasi retrospektif untuk eksperimen laboratorium kampus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi berurutan multi-tahap (RSM).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebagai pengantar proyek puncak Bab 18. <em>Sumber rujukan:</em> Montgomery (2019), Seksi 1.4; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menutup berkas begitu laporan selesai tanpa mencatat pelajaran teknis bagi studi berikutnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus percobaan empat varietas padi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh keterampilan Buku 24 dalam satu proyek perancangan percobaan agronomi klasik untuk membandingkan empat varietas padi pada lahan bergradien kesuburan.</p>

  <details>
  <summary><h3>A. Latar masalah dan spesifikasi variabel percobaan padi</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan tujuan, perlakuan, kontrol, dan variabel respons dari uji daya hasil empat varietas padi sawah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengunci batas definisi operasional sebelum merancang blok dan pengacakan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Perlakuan ($t=4$): <code>V1</code> (varietas lokal/kontrol positif), <code>V2</code>, <code>V3</code>, dan <code>V4</code> (varietas unggul uji).</li><li>Variabel respons utama: bobot gabah kering giling pada kadar air standar 14% (ton/ha).</li><li>Unit percobaan: petak sawah berukuran $4\text{ m} \times 5\text{ m}$ ($20\text{ m}^2$); area panen inti $3\text{ m} \times 4\text{ m}$ ($12\text{ m}^2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh faktor pemupukan, pengendalian hama, dan pengelolaan air dijaga seragam di seluruh petak sesuai rekomendasi baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) definisikan keempat varietas beserta asal benih; (2) tetapkan ukuran petak &amp; area panen bersih; (3) tulis definisi respons termasuk koreksi kadar air 14%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penimbangan gabah pada kadar air berbeda dapat membiaskan hasil; menyeragamkan ke kadar air 14% menjamin perbandingan adil. Latihan: identifikasi satu variabel respons pendukung yang relevan (mis. tinggi tanaman atau jumlah anakan produktif).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung hasil akhir ANOVA atau uji beda nyata lanjut (cakupan Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1–3 ke konteks agronomi klasik. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2 &amp; 14; Kuehl (2000), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanen seluruh luas $20\text{ m}^2$ tanpa menyisihkan baris pinggir sehingga bias naungan antar-varietas masuk ke data.</p>

  </details>

  <details>
  <summary><h3>B. Analisis gradien lahan dan pemilihan RAKL</h3></summary>

  <p><strong>Catatan:</strong> Menilai kondisi fisik lahan sawah untuk membenarkan pemilihan Rancangan Acak Kelompok Lengkap (RAKL).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan arah pemblokan yang tepat terhadap gradien kesuburan dan irigasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pengamatan lahan: saluran irigasi masuk dari sisi utara dan lahan sedikit menurun ke selatan.</li><li>Satu gradien utama utara–selatan &rarr; pilih RAKL dengan blok memanjang timur–barat.</li><li>Tidak ada gradien timur–barat yang kuat sehingga RBSL tidak diperlukan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan rancangan: <code>RAKL</code> (<em>Randomized Complete Block Design</em>) dengan blok tegak lurus terhadap arah aliran air dan kemiringan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) petakan batas lahan dan arah kemiringan; (2) potong lahan melintang menjadi beberapa blok sejajar kontur; (3) pastikan tiap blok menampung tepat 4 petak berdampingan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok 1 ditempatkan dekat saluran masuk utara (paling subur/basah), Blok 2–3 di tengah, dan Blok 4 di sisi selatan (lebih kering). Dengan demikian, variasi irigasi terserap ke blok. Latihan: jelaskan mengapa arah blok tidak boleh dibuat memanjang utara–selatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila di lapangan ternyata muncul dua gradien kuat, alihkan pertimbangan ke RBSL $4\times 4$ (Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7A dan Bab 10A–10E. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Seksi 2.2.2; Montgomery (2019), Seksi 4.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai RAL di lahan irigasi miring hanya karena terlihat lebih sederhana.</p>

  </details>

  <details>
  <summary><h3>C. Penentuan jumlah blok, total petak, dan derajat bebas</h3></summary>

  <p><strong>Catatan:</strong> Menghitung ukuran percobaan ($N$) serta partisi derajat bebas untuk memastikan kecukupan penaksir galat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan ketelitian rancangan dengan keterbatasan luas lahan sawah yang tersedia.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dengan $t=4$ varietas dan $b=4$ blok: $N = 4 \times 4 = 16$ petak.</li><li>Partisi derajat bebas: $df_{\text{perlakuan}} = 3$, $df_{\text{blok}} = 3$, $df_{\text{galat}} = (4-1)(4-1) = 9$, $df_{\text{total}} = 15$.</li><li>Luas bersih petak $16 \times 20\text{ m}^2 = 320\text{ m}^2$ (ditambah pematang dan jarak penyangga).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek partisi: $3 + 3 + 9 = 15 = 16 - 1$. Nilai $df_E = 9$ memadai untuk perbandingan awal agronomi 4 varietas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cek kapasitas luas lahan terhadap $N=16$ petak plus pematang; (2) hitung partisi $df$; (3) periksa apakah menambah 1 blok lagi ($b=5, df_E=12$) masih memungkinkan bila lahan cukup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila lahan memiliki ruang untuk 20 petak, menambah Blok 5 menaikkan $df_E$ dari $9$ menjadi $12$ dan memperkuat kestabilan taksiran galat. Latihan: hitung ulang total luas dan $df_E$ bila tersedia $b=3$ blok.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung nilai kritis $F$ atau selang kepercayaan Tukey (cakupan Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5E, Bab 7C, dan Bab 11B. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2; Montgomery (2019), Seksi 4.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung luas pematang dan saluran antar-petak sehingga denah tidak muat di lahan aktual.</p>

  </details>

  <details>
  <summary><h3>D. Pengacakan independen per blok dan denah 16 petak</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan denah lengkap $4 \times 4$ hasil pengacakan independen di setiap blok lengkap dengan kode unit fisik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadi contoh cetak biru lapangan yang langsung dapat dibawa petugas tanam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Blok 1 (Utara): [B1-P1:V3, B1-P2:V1, B1-P3:V4, B1-P4:V2]</li><li>Blok 2: [B2-P1:V2, B2-P2:V4, B2-P3:V1, B2-P4:V3]</li><li>Blok 3: [B3-P1:V4, B3-P2:V3, B3-P3:V2, B3-P4:V1]</li><li>Blok 4 (Selatan): [B4-P1:V1, B4-P2:V2, B4-P3:V3, B4-P4:V4]</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah terpenuhi: setiap baris (blok) memuat tepat satu kemunculan dari masing-masing {V1, V2, V3, V4} dengan urutan acak tersendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: (1) pastikan kode petak unik <code>B1-P1</code> s.d. <code>B4-P4</code>; (2) periksa kemunculan V1–V4 di tiap blok; (3) cantumkan orientasi mata angin dan posisi saluran irigasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit cepat: varietas kontrol V1 muncul di P2 (Blok 1), P3 (Blok 2), P4 (Blok 3), dan P1 (Blok 4) — tersebar merata di seluruh kolom lahan. Latihan: buat papan label tahan air sesuai urutan Blok 1 dan Blok 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengacakan dilakukan menggunakan prosedur Bab 4C dan didokumentasikan bersama <em>seed</em> tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan langsung Bab 7B, Bab 11C, dan Bab 13B. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Seksi 2.2.2; Kuehl (2000), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan V1 selalu di sisi paling kiri (P1) tiap blok sehingga berpotensi menimbulkan bias batas barat.</p>

  </details>

  <details>
  <summary><h3>E. Protokol pelaksanaan, pencatatan, dan audit kesiapan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun protokol tanam, pemeliharaan, panen bersih, dan templat data panjang siap serah terima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup perancangan dengan jaminan mutu sebelum pekerjaan lapangan dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Semua kegiatan (pengolahan tanah, tanam, pemupukan, panen) dikerjakan blok demi blok pada hari yang sama bila mungkin.</li><li>Log harian mencatat hujan ekstrem, hama, atau gangguan irigasi per kode petak.</li><li>Templat lembar data panjang 16 baris: <code>ID_Petak, Blok, Varietas, Gabah_ton_ha, Catatan</code>.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan protokol: jalankan checklist 6 butir Bab 11E sebelum benih disemai di lahan percobaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) verifikasi penanda petak; (2) selesaikan satu blok tuntas sebelum pindah blok; (3) panen area inti $3\times 4$ m dan konversi ke kadar air 14%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan protokol: 'Blok 1 ditanam penuh pagi hari pertama; Blok 2 sore hari pertama; Blok 3–4 hari kedua' agar perbedaan waktu tanam ikut terserap ke dalam efek blok. Latihan: lakukan audit 6 butir Bab 11E terhadap seluruh rancangan Bab 18.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan statistik akhir dari data panen aktual.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan data bersih untuk analisis ANOVA satu arah/blok di Buku 25. <em>Sumber rujukan:</em> Gomez &amp; Gomez (1984), Bab 2 &amp; 14; Montgomery (2019), Seksi 1.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menanam V1 seluruhnya di hari pertama dan V4 di hari terakhir sehingga waktu tanam bercampur dengan varietas.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan serah terima ke tahap analisis (Buku 25–27)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan peta batas akhir Buku 24 dan menjelaskan jenis analisis lanjutan yang siap dijalankan atas data yang dihasilkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan kesinambungan antara desain yang kuat di Buku 24 dan inferensi tepat di buku-buku berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Keluaran Buku 24: protokol eksperimen, denah acak, $N=16$, $df_E=9$, dan lembar data siap isi.</li><li>Buku 25: menghitung tabel ANOVA satu arah/blok dan uji lanjut antar-varietas.</li><li>Buku 26: bila di musim berikutnya ditambahkan faktor kedua (mis. dosis pupuk nitrogen) menjadi rancangan faktorial.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta kelanjutan: <code>Buku 24 (desain valid) &rarr; Buku 25 (ANOVA &amp; uji lanjut) &rarr; Buku 26 (faktorial &amp; interaksi)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur serah terima: serahkan berkas spesifikasi (Bab 11A), peta denah (Bab 18D), log lapangan, dan data format panjang (Bab 18E) secara utuh dalam satu paket arsip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pertanyaan lanjutan menuju Buku 25: 'Apakah terdapat perbedaan daya hasil nyata di antara V1–V4 setelah efek blok dikeluarkan?' Latihan: susun satu pertanyaan faktorial menuju Buku 26 apabila ingin menguji interaksi varietas &times; dosis nitrogen.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfungsi sebagai penutup seri dan pemetaan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 24 dalam kelompok 06. Perancangan Eksperimen dan Pengendalian Kualitas. <em>Sumber rujukan:</em> Montgomery (2019), Bab 3–5; Gomez &amp; Gomez (1984), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirimkan hanya deretan angka panen tanpa menyertakan kolom blok dan catatan gangguan lapangan.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Dean, A., Voss, D., &amp; Draguljić, D. (2017). <em>Design and Analysis of Experiments</em> (2nd ed.). Springer. DOI: <a href="https://doi.org/10.1007/978-3-319-52250-0">10.1007/978-3-319-52250-0</a>.</li>
  <li>Fisher, R. A. (1935). <em>The Design of Experiments</em>. Oliver and Boyd Ltd.</li>
  <li>Gomez, K. A., &amp; Gomez, A. A. (1984). <em>Statistical Procedures for Agricultural Research</em> (2nd ed., An IRRI Book). John Wiley &amp; Sons.</li>
  <li>Hurlbert, S. H. (1984). Pseudoreplication and the design of ecological field experiments. <em>Ecological Monographs</em>, 54(2), 187&ndash;211.</li>
  <li>Kuehl, R. O. (2000). <em>Design of Experiments: Statistical Principles of Research Design and Analysis</em> (2nd ed.). Duxbury/Thomson Learning. ISBN 978-0-534-36834-0.</li>
  <li>Montgomery, D. C. (2019). <em>Design and Analysis of Experiments</em> (10th ed.). Wiley. ISBN 978-1-119-49244-3.</li>
</ul>
