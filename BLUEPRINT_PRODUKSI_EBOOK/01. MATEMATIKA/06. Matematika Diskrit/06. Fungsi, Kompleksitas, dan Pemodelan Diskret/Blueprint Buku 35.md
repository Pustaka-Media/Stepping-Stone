<h1>Perumusan dan Pemodelan Masalah Diskret</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Identitas Blueprint:</strong> Bidang 01. Matematika &mdash; Cabang 06. Matematika Diskrit &mdash; Rumpun 06. Fungsi, Kompleksitas, dan Pemodelan Diskret &mdash; Berkas <code>Blueprint Buku 35.md</code>.</p>
<p><strong>Batas Cakupan:</strong> memformulasikan kasus nyata ke struktur diskret — penghitungan, graf, relasi, atau rekursi — beserta asumsi eksplisit dan pemeriksaannya; teknik penyelesaian perhitungan, graf, dan rekursi menjadi milik rumpun 02-05, siklus pemodelan kontinu lintas-bidang menjadi milik Matematika Terapan Buku 02, peluang menjadi milik cabang Probabilitas.</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Mahasiswa tingkat awal matematika, ilmu komputer, dan teknik industri serta pembelajar mandiri yang sudah mengenal himpunan, fungsi, kaidah pencacahan dasar, konsep graf, dan relasi rekursi sederhana.</p>

<details>
<summary><h2>Bab 1: Gagasan dan Hakikat Pemodelan Diskret</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menyaring kasus nyata menjadi objek diskret yang dapat didefinisikan dan diperiksa. Pembahasan dibatasi pada pembentukan serta pemeriksaan model, bukan teknik penyelesaian lanjut untuk penghitungan, graf, rekursi, model kontinu, atau peluang.</p>
  <details>
  <summary><h3>A. Abstraksi masalah nyata ke objek terhitung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada pemilihan unsur kasus nyata yang dapat direpresentasikan sebagai objek diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat menentukan objek yang dihitung, satuan pengamatan, dan asumsi yang diperlukan sebelum membangun model.</p>
  <h4>Poin bahasan</h4><p>Bedakan objek nyata dari representasinya; tentukan batas sistem, apa yang dianggap satu objek, rentang waktu pengamatan, serta unsur yang sengaja diabaikan. Model perlu mempertahankan informasi yang relevan terhadap pertanyaan, bukan seluruh detail kenyataan [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan hingga \(U\) menyatakan semesta objek yang diamati; \(X\subseteq U\) menyatakan objek yang memenuhi kriteria. Banyaknya objek ditulis \(|X|\). Nyatakan satuan hitung dan syarat keanggotaan \(X\) secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus dasar: jumlah objek yang memenuhi kriteria adalah \(|X|\). Prosedur: tetapkan pertanyaan; tentukan \(U\); definisikan syarat anggota \(X\); catat asumsi; uji apakah objek batas dan kasus khusus ditangani konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari 12 pesanan, 3 dibatalkan sebelum diproses; jika objek model ialah pesanan yang diproses, maka \(|X|=12-3=9\). Jawaban: ada 9 pesanan dalam himpunan pengamatan. Latihan inti: dari 20 pendaftar, 4 tidak memenuhi syarat, tentukan jumlah anggota himpunan pendaftar yang memenuhi syarat dan nyatakan asumsi pengamatan.</p>
  <h4>Batas Cakupan</h4><p>Subbab menetapkan objek dan hitungannya, tetapi tidak membahas teknik kombinatorika untuk menghitung susunan atau pilihan [S1][S7].</p>
  <h4>Keterkaitan</h4><p>Himpunan objek yang telah ditentukan menjadi dasar untuk membedakan model diskret dan kontinu serta mendefinisikan entitas dan relasi pada subbab berikutnya [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menghitung satu objek dengan satuan yang berubah-ubah, mengabaikan batas pengamatan, atau memasukkan pengecualian tanpa aturan keanggotaan yang jelas.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan model diskret versus model kontinu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan dasar pemilihan representasi diskret atau kontinu sesuai sifat besaran dan pertanyaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat mengenali domain nilai yang terpisah dan domain yang dapat berubah secara kontinu, serta menjelaskan alasan pemilihan model.</p>
  <h4>Poin bahasan</h4><p>Model diskret memakai objek terpisah, seperti orang, kursi, langkah, atau waktu dalam slot. Model kontinu memakai besaran yang dapat mengambil nilai dalam suatu interval, seperti panjang atau suhu. Besaran nyata dapat didiskretkan untuk tujuan tertentu, tetapi proses itu membawa asumsi dan kemungkinan kehilangan ketelitian [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Domain diskret \(D\) berupa himpunan nilai terpisah, misalnya \(\mathbb{Z}_{\ge 0}\); domain kontinu dapat berupa interval bilangan real, misalnya \([0,1]\subseteq\mathbb{R}\). Variabel jumlah orang lazimnya \(n\in\mathbb{Z}_{\ge0}\), sedangkan suhu \(T\in\mathbb{R}\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jenis objek, resolusi pengukuran, dan keluaran yang dibutuhkan. Jika jumlah kejadian yang sah hanya bilangan bulat, gunakan domain bilangan bulat; jika nilai pecahan bermakna bagi keputusan, nyatakan domain kontinu atau aturan pembulatan secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kapasitas ruang 24 kursi membatasi jumlah peserta \(n\) pada \(0\le n\le24\), \(n\in\mathbb{Z}\); nilai \(n=10{,}5\) tidak bermakna. Jawaban: domainnya \(\{0,1,\ldots,24\}\). Latihan inti: tentukan domain yang sesuai untuk jumlah paket terkirim dan lama perjalanan dalam menit jika diukur hingga sepersepuluh menit.</p>
  <h4>Batas Cakupan</h4><p>Subbab hanya membandingkan domain dan asumsi representasi; pemodelan kontinu lintas-bidang berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Pemilihan domain menentukan variabel, relasi, kendala, dan cara memeriksa kelayakan model [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua besaran yang dicatat sebagai bilangan otomatis diskret, atau membolehkan nilai pecahan untuk objek yang tidak dapat dibagi.</p>
  </details>
  <details>
  <summary><h3>C. Mengidentifikasi entitas, relasi, dan kendala kunci</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun komponen inti kasus menjadi entitas, hubungan ant entitas, dan syarat yang harus dipenuhi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat menerjemahkan keterangan kasus menjadi himpunan entitas, relasi, dan kendala yang dapat diuji.</p>
  <h4>Poin bahasan</h4><p>Identifikasi jenis entitas dan identitas tiap anggotanya; tentukan relasi yang relevan, termasuk arah atau urutan bila penting; lalu tuliskan kendala kapasitas, keanggotaan, atau kompatibilitas. Relasi dapat direpresentasikan sebagai himpunan pasangan terurut atau sebagai sisi graf sesuai struktur kasus [S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi biner \(R\) dari \(A\) ke \(B\) adalah himpunan bagian \(A\times B\). Pasangan \((a,b)\in R\) berarti entitas \(a\) berelasi dengan \(b\). Kendala adalah pernyataan yang membatasi nilai atau pasangan yang diperbolehkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun urutan kerja: daftar entitas; tetapkan identitas dan domainnya; definisikan arti \(R\); catat kendala sebagai persamaan atau pertidaksamaan; periksa tiap pasangan dan nilai terhadap definisi. Untuk relasi simetris, periksa apakah \((a,b)\in R\) mengharuskan \((b,a)\in R\).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: \(A=\{p_1,p_2\}\) adalah peserta dan \(B=\{k_1,k_2\}\) adalah kursi; jika \(R=\{(p_1,k_1),(p_2,k_2)\}\), maka \(|R|=2\) penempatan. Jawaban: setiap peserta pada contoh mendapat satu kursi. Latihan inti: tulis relasi penugasan yang sah untuk 3 pekerja dan 2 tugas, dengan syarat setiap pekerja paling banyak mendapat satu tugas.</p>
  <h4>Batas Cakupan</h4><p>Subbab membangun representasi relasi dan kendala, bukan mengajarkan algoritme pencarian lintasan atau optimasi graf [S2][S3].</p>
  <h4>Keterkaitan</h4><p>Representasi terstruktur ini memungkinkan model dijelaskan kepada pengambil keputusan dan menjadi bahan pemeriksaan asumsi [S2][S4].</p>
  <h4>Kesalahan umum</h4><p>Mencampur jenis entitas, membiarkan arah relasi ambigu, atau menuliskan kendala tanpa menentukan variabel yang dibatasinya.</p>
  </details>
  <details>
  <summary><h3>D. Peran representasi matematis dalam pengambilan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan model matematis dengan keputusan serta menekankan pemeriksaan kelayakan hasil terhadap konteks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat menjelaskan bagaimana representasi membuat pilihan dan konsekuensinya dapat dibandingkan tanpa menganggap model sebagai pengganti penilaian konteks.</p>
  <h4>Poin bahasan</h4><p>Tetapkan keputusan yang dicari, variabel keputusan, kendala, dan ukuran yang dipakai untuk membandingkan pilihan. Periksa apakah setiap solusi yang memenuhi rumus juga masuk akal di kasus nyata, serta apakah asumsi masih sesuai untuk tujuan keputusan [S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel keputusan \(x\) menyatakan pilihan yang dapat dikendalikan; himpunan layak \(F\) berisi pilihan yang memenuhi kendala; fungsi tujuan \(f(x)\) merangkum ukuran yang hendak dibandingkan. Model keputusan dapat ditulis sebagai mencari \(x\in F\) yang memaksimumkan atau meminimumkan \(f(x)\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan variabel keputusan; rumuskan batas sumber daya sebagai kendala; nyatakan ukuran keputusan dan satuannya; identifikasi pilihan layak; lalu validasi keluaran terhadap data dan konteks. Jangan menyamakan pilihan yang memenuhi rumus dengan keputusan yang otomatis tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: keputusan membeli \(x\) paket seharga 3 satuan biaya per paket dengan anggaran 12 memberi \(3x\le12\), \(x\in\mathbb{Z}_{\ge0}\); nilai layak terbesar adalah \(x=4\). Jawaban: paling banyak 4 paket, dengan asumsi paket tidak dapat dibeli sebagian dan tidak ada biaya lain. Latihan inti: rumuskan variabel dan kendala untuk membeli buku seharga 5 satuan dengan anggaran 23.</p>
  <h4>Batas Cakupan</h4><p>Subbab membahas struktur representasi keputusan; pembahasan metode optimasi dan algoritme penyelesaiannya tidak menjadi fokus bab ini [S2].</p>
  <h4>Keterkaitan</h4><p>Contoh antrean dan alokasi kursi pada subbab E memperlihatkan bagaimana entitas, domain, serta kendala membentuk pilihan yang dapat dinilai [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan, menghilangkan kendala yang berlaku di lapangan, atau menyimpulkan bahwa nilai optimum matematis pasti dapat diterapkan tanpa pemeriksaan.</p>
  </details>
  <details>
  <summary><h3>E. Contoh translasi sederhana: antrean dan alokasi kursi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperagakan penerjemahan dua situasi sederhana ke variabel, relasi, dan kendala diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat membentuk model dasar antrean dan penempatan peserta ke kursi dengan asumsi yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Untuk antrean, bedakan jumlah orang dari urutan mereka; untuk alokasi kursi, bedakan peserta, kursi, dan pasangan penempatan. Nyatakan kapasitas serta aturan satu orang per kursi, lalu periksa apakah model mewakili situasi yang ditanyakan [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Antrean berisi \(n\) orang dapat dinyatakan sebagai urutan \((p_1,\ldots,p_n)\), dengan \(n\in\mathbb{Z}_{\ge0}\). Alokasi kursi dinyatakan oleh relasi \(R\subseteq P\times K\), dengan \(P\) himpunan peserta dan \(K\) himpunan kursi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk antrean, tetapkan urutan kedatangan dan waktu pengamatan sebelum menghitung \(n\). Untuk alokasi, gunakan kendala setiap peserta mendapat paling banyak satu kursi dan setiap kursi ditempati paling banyak satu peserta; jika semua harus duduk, syaratnya tepat satu pasangan bagi tiap peserta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 5 orang masuk antrean dan 2 orang dilayani serta keluar; jika tidak ada kedatangan atau perubahan lain, jumlah tersisa \(5-2=3\). Untuk 3 peserta dan 4 kursi, penempatan \(R=\{(p_1,k_1),(p_2,k_3),(p_3,k_4)\}\) memenuhi aturan satu kursi per peserta dan satu peserta per kursi. Jawaban: antrean tersisa 3 orang; penempatan tersebut layak. Latihan inti: buat model untuk 4 peserta yang harus duduk pada 4 dari 6 kursi dengan larangan dua peserta tertentu duduk berdampingan.</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada translasi dan pemeriksaan kendala; penghitungan banyak susunan antrean atau penempatan dibahas dalam rumpun penghitungan, bukan di sini [S1][S7].</p>
  <h4>Keterkaitan</h4><p>Kedua contoh menerapkan pemilihan domain diskret, identifikasi relasi, dan penulisan kendala yang dijelaskan pada subbab A–D [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menganggap antrean hanya sebagai jumlah tanpa urutan, membolehkan kursi ganda, atau lupa menyatakan apakah seluruh peserta wajib mendapat kursi.</p>
  </details>
  <details>
  <summary><h3>F. Standar kejelasan definisi variabel dan domain diskrit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara menulis variabel dan domain agar setiap nilai yang diizinkan bermakna dan dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat mendefinisikan simbol, satuan, domain, dan batas nilai tanpa ambiguitas.</p>
  <h4>Poin bahasan</h4><p>Setiap variabel perlu memiliki arti, satuan, domain, batas, dan hubungan dengan entitas kasus. Bedakan bilangan bulat taknegatif dari bilangan bulat sembarang; nyatakan apakah batas termasuk atau tidak, serta jelaskan nilai khusus seperti nol [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh definisi lengkap: \(n=\) jumlah peserta yang hadir pada pukul 09.00, dalam satuan orang, dengan \(n\in\{0,1,\ldots,30\}\). Notasi \(x\in D\) menyatakan bahwa nilai variabel \(x\) harus berasal dari domain \(D\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap variabel, tuliskan nama simbol, arti operasional, satuan, domain, batas, dan sumber data. Uji konsistensi dengan memeriksa nilai minimum, maksimum, nol, serta satu nilai yang seharusnya ditolak; cocokkan semua pertidaksamaan dengan domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika \(n\) menyatakan jumlah kursi terisi dari 18 kursi, definisi yang konsisten ialah \(n\in\{0,1,\ldots,18\}\); nilai \(n=19\) ditolak oleh batas kapasitas. Jawaban: \(n=0\) dan \(n=18\) diizinkan, sedangkan \(n=19\) tidak. Latihan inti: definisikan variabel jumlah kendaraan yang masuk gerbang selama satu jam jika kapasitas pencatatan maksimum 250 kendaraan.</p>
  <h4>Batas Cakupan</h4><p>Subbab menstandarkan spesifikasi variabel dan domain untuk model diskret; analisis kompleksitas algoritme berada di luar fokus bab ini [S2].</p>
  <h4>Keterkaitan</h4><p>Definisi yang tegas membuat asumsi dan kendala pada seluruh bab dapat diperiksa serta dikomunikasikan secara konsisten [S3][S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan simbol sebelum mendefinisikannya, tidak menyebut satuan, menetapkan domain tanpa batas yang berasal dari kasus, atau mencampur nilai aktual dengan nilai perkiraan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tahapan Sistematis Merumuskan Model Diskret</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun alur dari kebutuhan nyata hingga model diskret yang dapat diperiksa sebelum dihitung. Pembahasan dibatasi pada penghitungan, graf, relasi, dan rekursi beserta asumsi serta uji kewajarannya, bukan teknik penyelesaiannya [S2][S3][S4].</p>
  <details>
  <summary><h3>A. Membaca kebutuhan masalah dan memisahkan informasi relevan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menerjemahkan tujuan, objek, dan informasi kasus menjadi unsur yang diperlukan untuk model diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan keluaran yang diminta, objek yang dihitung atau dihubungkan, serta data yang memengaruhi keluaran.</p>
  <h4>Poin bahasan</h4><p>Pisahkan tujuan, himpunan objek, atribut, hubungan, batas, dan informasi latar yang tidak mengubah model. Catat satuan serta makna setiap data; bedakan fakta yang diberikan dari tafsiran pemodel.</p>
  <h4>Definisi &amp; notasi</h4><p>Nyatakan himpunan objek sebagai \(V\), data masukan sebagai \(D\), dan keluaran yang dicari sebagai \(Y\). Model merupakan pemetaan \(M:(D,A)\mapsto Y\), dengan \(A\) himpunan asumsi yang dinyatakan eksplisit [S3][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis pertanyaan operasional; inventarisasi objek dan data; tandai hubungan yang relevan; lalu rumuskan jenis struktur yang sesuai—penghitungan, graf, relasi, atau rekursi. Periksa apakah tiap unsur yang dipilih berkontribusi pada keluaran [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tiga tugas harus dijadwalkan dan setiap tugas memiliki durasi satu jam; jika yang diminta hanya jumlah urutan, data durasi tidak mengubah model. Jawaban: \(3!=6\) urutan, dengan objek \(V=\{t_1,t_2,t_3\}\). Latihan inti: Dari lima halte dan daftar pasangan halte yang terhubung langsung, tentukan data yang relevan untuk memodelkan keterhubungan. Jawaban: lima simpul dan pasangan halte terhubung; nama penumpang tidak relevan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan struktur dan data, bukan mengajarkan teknik menghitung permutasi atau mencari lintasan pada graf; teknik tersebut berada di rumpun terkait [S1][S2].</p>
  <h4>Keterkaitan</h4><p>Himpunan objek dan hubungan yang dikenali di sini menjadi dasar asumsi, notasi, dan kendala pada subbab berikutnya [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Mencampur data latar dengan masukan yang benar-benar memengaruhi keluaran, atau mengabaikan satuan dan arti objek.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun daftar asumsi penyederhanaan secara eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mencatat penyederhanaan yang mengubah ruang kemungkinan atau tafsir model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat setiap keputusan pemodelan dapat diperiksa dan dampaknya terhadap hasil dapat ditelusuri.</p>
  <h4>Poin bahasan</h4><p>Nyatakan asumsi tentang keseragaman objek, urutan, pengulangan, arah hubungan, kapasitas, waktu, dan kelengkapan data. Untuk setiap asumsi, sebutkan alasan, konsekuensi, serta kondisi yang akan membatalkannya [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi \(a_i\) adalah pernyataan penyederhanaan; \(A=\{a_1,\ldots,a_k\}\) adalah daftar asumsi model. Hasil model selalu ditafsirkan bersyarat pada \(A\), bukan otomatis berlaku bagi semua situasi nyata [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tiap asumsi dalam bentuk yang dapat diuji: objek mana yang dianggap setara, apakah pengulangan diizinkan, dan apakah hubungan bersifat berarah. Bandingkan model dengan dan tanpa asumsi yang paling berpengaruh; catat perubahan ruang solusi secara kualitatif [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kode terdiri atas dua huruf dari alfabet berisi 3 huruf; dengan asumsi pengulangan diizinkan, jumlah kode \(3^2=9\), sedangkan tanpa pengulangan jumlahnya \(3\cdot2=6\). Jawaban: asumsi pengulangan mengubah jumlah dari 6 menjadi 9. Latihan inti: Catat asumsi untuk membentuk jadwal satu tugas per hari selama tiga hari. Jawaban: tiap tugas hanya dijadwalkan sekali, satu tugas menempati satu hari, dan semua hari memiliki kapasitas satu tugas.</p>
  <h4>Batas Cakupan</h4><p>Daftar asumsi menjelaskan kondisi model; penilaian kebijakan, optimasi jadwal, atau pembuktian hasil berada di luar fokus subbab ini [S2][S3].</p>
  <h4>Keterkaitan</h4><p>Asumsi menentukan apakah notasi perlu membedakan urutan, arah, pengulangan, atau kapasitas pada representasi berikutnya [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan asumsi dalam rumus, atau menyatakan asumsi tanpa menjelaskan dampaknya pada objek dan hasil yang dimodelkan.</p>
  </details>
  <details>
  <summary><h3>C. Memilih representasi simbolik yang paling ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah memilih notasi yang cukup untuk mempertahankan informasi penting tanpa membawa detail yang tidak diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah uraian verbal menjadi objek matematis yang mudah dibaca, diperiksa, dan digunakan dalam tahap perhitungan berikutnya.</p>
  <h4>Poin bahasan</h4><p>Gunakan himpunan untuk objek, pasangan berurutan untuk hubungan berarah, graf untuk keterhubungan, dan indeks untuk urutan atau perkembangan bertahap. Pilih representasi berdasarkan informasi yang harus dipertahankan, bukan berdasarkan kerumitan kasus [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Graf \(G=(V,E)\) terdiri atas himpunan simpul \(V\) dan sisi \(E\); relasi biner \(R\) pada \(V\) adalah himpunan bagian \(V\times V\). Barisan \(a_0,a_1,\ldots\) dapat dipakai untuk mewakili keadaan diskret berindeks [S3][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi objek sebagai simpul atau elemen; tentukan apakah hubungan berarah dan apakah pasangan berulang bermakna; definisikan variabel dan indeks; lalu uji apakah notasi dapat merekonstruksi seluruh informasi relevan. Hindari menambahkan struktur yang tidak didukung data [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk halte \(V=\{A,B,C\}\) dengan hubungan langsung dua arah \(A\leftrightarrow B\) dan \(B\leftrightarrow C\), representasi graf tak berarah memiliki \(E=\{\{A,B\},\{B,C\}\}\), sehingga \(|V|=3\) dan \(|E|=2\). Jawaban: dua sisi cukup merepresentasikan keterhubungan langsung. Latihan inti: Representasikan relasi “mengikuti” antara empat mata kuliah. Jawaban: gunakan simpul untuk mata kuliah dan sisi berarah \(x\to y\) bila \(x\) merupakan prasyarat \(y\).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memilih representasi; algoritme penelusuran graf, operasi relasi, dan evaluasi rekursi tidak dibahas sebagai teknik penyelesaian [S2][S3].</p>
  <h4>Keterkaitan</h4><p>Representasi simbolik menyediakan bahasa untuk menuliskan batas nilai variabel dan kendala logis secara tegas [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan graf berarah untuk hubungan yang dinyatakan simetris, atau menghilangkan indeks yang diperlukan untuk membedakan urutan.</p>
  </details>
  <details>
  <summary><h3>D. Merumuskan kendala logis dan batas nilai variabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menetapkan syarat yang harus dipenuhi setiap solusi agar sesuai dengan makna kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah model menerima penugasan, hubungan, atau nilai yang mustahil menurut uraian masalah.</p>
  <h4>Poin bahasan</h4><p>Tentukan domain setiap variabel, batas bawah dan atas, keutuhan bilangan, serta syarat kompatibilitas antarkomponen. Nyatakan aturan seperti tepat satu, paling banyak satu, tidak boleh bersamaan, atau harus terhubung dengan simbol yang tak ambigu [S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Domain \(D_i\) adalah himpunan nilai yang diizinkan bagi variabel \(x_i\). Kendala \(C(x_1,\ldots,x_n)\) membatasi penugasan; himpunan solusi layak ialah \(\{x\in D_1\times\cdots\times D_n:C(x)\}\) [S3][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jumlah objek, tetapkan \(x\in\mathbb{Z}_{\ge0}\); untuk kapasitas \(c\), gunakan \(0\le x\le c\). Terjemahkan kata kuantitas dengan cermat: “tepat satu” menjadi \(=1\), “paling banyak satu” menjadi \(\le1\), dan “sekurang-kurangnya satu” menjadi \(\ge1\). Periksa satuan dan konsistensi antarkendala [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah kendaraan membawa paling banyak 8 orang dan sudah mengangkut 3 orang; jumlah tambahan \(x\) memenuhi \(x\in\mathbb{Z}_{\ge0}\) dan \(3+x\le8\), sehingga \(x\le5\). Jawaban: domain tambahan yang layak ialah \(\{0,1,2,3,4,5\}\). Latihan inti: Nyatakan kendala untuk memilih tepat dua dari lima kandidat. Jawaban: variabel biner \(x_i\in\{0,1\}\) dengan \(\sum_{i=1}^{5}x_i=2\).</p>
  <h4>Batas Cakupan</h4><p>Perumusan kendala tidak mencakup algoritme pencarian solusi, optimasi, atau analisis kompleksitasnya [S2][S3].</p>
  <h4>Keterkaitan</h4><p>Domain dan kendala menjadi pemeriksaan pertama untuk menemukan model yang tidak sesuai sebelum nilai model dihitung atau ditafsirkan [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Membolehkan nilai pecahan untuk jumlah objek, memakai batas inklusif yang keliru, atau menyamakan “tepat satu” dengan “paling banyak satu”.</p>
  </details>
  <details>
  <summary><h3>E. Menyiapkan kriteria uji kewajaran sebelum menghitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menetapkan pemeriksaan independen agar ketidakcocokan model dapat diketahui sebelum hasil perhitungan digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tanda-tanda yang dapat menunjukkan salah tafsir, kendala yang terlewat, atau keluaran yang tidak masuk akal.</p>
  <h4>Poin bahasan</h4><p>Tetapkan pemeriksaan satuan, rentang nilai, kasus batas kecil, konsistensi jumlah, dan kesesuaian hasil dengan asumsi. Gunakan contoh kecil yang dapat diperiksa langsung untuk menguji struktur model, bukan untuk menggantikan pembuktiannya [S1][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria uji \(T\) adalah syarat kewajaran yang ditetapkan sebelum memperoleh hasil akhir. Kasus batas adalah masukan sederhana—misalnya \(n=0\) atau \(n=1\)—yang membantu memeriksa apakah definisi dan kendala bekerja sesuai maknanya [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan rentang keluaran dari domain; periksa satuan dan batas; uji kasus kecil secara langsung; bandingkan hasil model dengan interpretasi verbal; dan catat asumsi yang bila diubah dapat mengubah keluaran. Untuk relasi atau graf, periksa jumlah objek dan arah hubungan; untuk rekursi, pastikan kasus dasar selaras dengan definisi [S3][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Banyak pasangan tak berurutan dari \(n\) objek harus memenuhi \(P(0)=0\) dan \(P(1)=0\); untuk \(n=3\), pemeriksaan langsung memberi pasangan \(\{1,2\},\{1,3\},\{2,3\}\), sehingga \(P(3)=3\). Jawaban: rumus model \(P(n)=n(n-1)/2\) lolos pemeriksaan untuk \(n=0,1,3\). Latihan inti: Tetapkan uji kewajaran untuk jumlah sisi pada graf sederhana tak berarah dengan lima simpul. Jawaban: jumlah sisi harus bilangan bulat tak negatif dan tidak melebihi \(\binom{5}{2}=10\).</p>
  <h4>Batas Cakupan</h4><p>Uji kewajaran adalah pemeriksaan model, bukan jaminan formal bahwa semua hasil benar; teknik pembuktian dan penyelesaian berada di luar batas bab [S1][S2][S3].</p>
  <h4>Keterkaitan</h4><p>Kriteria uji menutup alur perumusan dan menjadi acuan saat model diterapkan pada perhitungan, graf, relasi, atau rekursi pada rumpun yang sesuai [S1][S2][S5].</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil yang tampak masuk akal pasti benar, atau baru menetapkan kriteria setelah melihat hasil sehingga pemeriksaan tidak lagi independen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Merumuskan Masalah ke Model Penghitungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan situasi nyata sebagai domain objek dan aturan penghitungan yang eksplisit. Bab ini tidak membahas teknik penyelesaian graf, rekursi, algoritma, atau peluang.</p>

  <details>
  <summary><h3>A. Mengidentifikasi aturan penjumlahan versus perkalian dalam kasus nyata</h3></summary>
<p><strong>Catatan:</strong> Pilih aturan penjumlahan untuk pilihan alternatif yang saling lepas dan aturan perkalian untuk tahapan yang dijalani bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan struktur “pilih salah satu” dari struktur “lakukan setiap tahap” sebelum menghitung banyak kemungkinan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan penjumlahan berlaku pada gabungan kasus yang saling lepas.</li>
<li>Aturan perkalian berlaku ketika satu hasil tersusun dari pilihan berurutan pada beberapa tahap.</li>
<li>Periksa apakah suatu hasil dapat masuk ke lebih dari satu kasus; jika ya, kasus belum saling lepas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan hasil saling lepas \(A_1,\ldots,A_k\), banyak hasil gabungannya adalah \(\sum_{i=1}^{k}|A_i|\). Jika setiap hasil dibentuk melalui tahap dengan masing-masing \(n_i\) pilihan yang tersedia bagi setiap hasil tahap sebelumnya, banyak hasilnya adalah \(\prod_{i=1}^{k}n_i\) [S3][S4].</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Nyatakan satu hasil sebagai objek yang dapat dibedakan.</li>
<li>Gambar pilihan sebagai kasus alternatif atau sebagai tahapan berurutan.</li>
<li>Untuk kasus alternatif, uji keterpisahan dan jumlahkan; untuk tahapan, periksa jumlah pilihan pada setiap tahap dan kalikan.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Kafe menawarkan 3 jenis sup atau 4 jenis roti sebagai satu pilihan pendamping; pelanggan memilih tepat satu dari kedua kategori. Kasus sup dan roti saling lepas, sehingga \(3+4=7\). Jika pelanggan memilih satu sup dan satu roti, pilihannya merupakan dua tahap, sehingga \(3\times4=12\). <strong>Jawaban:</strong> Ada 7 pilihan untuk memilih satu pendamping, atau 12 pasangan jika memilih satu dari setiap kategori.</p>
<p><strong>Latihan inti:</strong> Sebuah paket terdiri atas satu dari 5 minuman dan satu dari 3 ukuran gelas. Tentukan model penghitungan dan banyak paket.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya adalah menerjemahkan struktur pilihan menjadi penjumlahan atau perkalian, bukan membahas strategi algoritmik untuk menghitung kasus besar [S1][S3].</p>
<h4>Keterkaitan</h4>
<p>Aturan ini menjadi dasar pemodelan permutasi, kombinasi, dan pembagian kasus pada subbab berikutnya [S1][S7].</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan pilihan dari tahap yang harus dijalani bersama, atau mengalikan kasus alternatif yang sebenarnya hanya meminta satu pilihan.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan apakah urutan dan pengulangan objek relevan</h3></summary>
<p><strong>Catatan:</strong> Model penghitungan berubah ketika posisi membedakan hasil atau ketika objek boleh dipakai lebih dari sekali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah hasil dipandang sebagai susunan atau sebagai himpunan pilihan, serta menetapkan izin pengulangan secara eksplisit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susunan berbeda jika pertukaran posisi menghasilkan hasil yang berbeda.</li>
<li>Pilihan tanpa urutan menganggap kumpulan objek yang sama sebagai satu hasil.</li>
<li>Pengulangan bergantung pada aturan kasus, bukan pada bentuk objek yang dipilih.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk \(n\) objek berbeda yang mengisi \(r\) posisi, susunan dengan pengulangan memiliki \(n^r\) hasil. Tanpa pengulangan, banyak susunan adalah \(n(n-1)\cdots(n-r+1)\); jika urutan tidak relevan, banyak pilihan \(r\) objek adalah \(\binom nr\) [S1][S3][S7].</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Tentukan apa yang dihitung sebagai satu hasil.</li>
<li>Tukar posisi dua objek dan tanyakan apakah hasil berubah.</li>
<li>Tentukan apakah objek yang sudah dipilih masih boleh digunakan pada posisi berikutnya.</li>
<li>Pilih rumus yang sesuai dengan jawaban kedua pertanyaan itu.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Kode terdiri atas 4 digit, setiap digit dapat berupa 0–9, dan digit boleh berulang. Posisi membedakan kode, sehingga ada 10 pilihan pada setiap dari 4 posisi: \(10^4=10\times10\times10\times10=10.000\). <strong>Jawaban:</strong> Ada 10.000 kode.</p>
<p><strong>Latihan inti:</strong> Dari 7 buku berbeda, hitung banyak cara memilih 3 buku jika urutan tidak relevan, lalu jika ketiganya disusun pada rak.</p>
<h4>Batas Cakupan</h4>
<p>Rumus digunakan untuk mengodekan aturan urutan dan pengulangan dalam kasus; pembahasan teknik kombinatorika lanjutan berada di luar batas bab ini [S1][S7].</p>
<h4>Keterkaitan</h4>
<p>Keputusan tentang urutan dan pengulangan diperlukan saat memodelkan grup maupun kode akses [S3][S4].</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua kode sebagai pilihan tanpa urutan, atau menganggap semua pilihan objek mengizinkan pengulangan.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan pembagian grup dan konfigurasi kode akses</h3></summary>
<p><strong>Catatan:</strong> Pembagian grup dimodelkan dengan memperhatikan label dan ukuran grup, sedangkan kode akses dimodelkan sebagai posisi yang memiliki aturan simbol tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah aturan pembentukan grup atau kode menjadi objek matematis yang jelas, tanpa menyamakan dua hasil yang sebenarnya berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Grup berlabel dapat dibedakan berdasarkan nama atau perannya.</li>
<li>Grup tanpa label tidak dibedakan hanya karena urutan penulisan anggotanya berubah.</li>
<li>Kode akses biasanya merupakan susunan posisi; panjang, alfabet simbol, dan pengulangan harus dinyatakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk \(n\) orang berbeda yang dibagi menjadi grup berlabel berukuran \(n_1,\ldots,n_k\), dengan \(\sum_i n_i=n\), banyak pembagian adalah \(\frac{n!}{n_1!\cdots n_k!}\). Jika grup tidak berlabel dan ukurannya sama, pembagian yang hanya berbeda karena pertukaran label grup dihitung sekali [S3][S7].</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Nyatakan apakah anggota berbeda dan apakah grup berlabel.</li>
<li>Tentukan ukuran setiap grup serta apakah seluruh anggota harus digunakan.</li>
<li>Untuk kode, nyatakan panjang, himpunan simbol, posisi, dan izin pengulangan.</li>
<li>Hitung hasil sesuai struktur yang telah ditetapkan.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Delapan orang berbeda dibagi menjadi dua grup tanpa label, masing-masing berisi 3 dan 5 orang. Pilih anggota grup berukuran 3; sisanya otomatis membentuk grup berukuran 5. Banyaknya \(\binom83=\frac{8!}{3!5!}=56\). Karena ukuran grup berbeda, pemilihan grup berukuran 3 menentukan pembagian secara unik. <strong>Jawaban:</strong> Ada 56 pembagian.</p>
<p><strong>Latihan inti:</strong> Modelkan banyak kode 5 karakter dari alfabet 26 huruf jika pengulangan diizinkan, lalu nyatakan informasi apa yang berubah jika huruf tidak boleh berulang.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini menetapkan objek dan aturan pembagian atau kode; penerapan penghitungan lanjutan tidak menjadi pokok bahasan [S1][S3][S7].</p>
<h4>Keterkaitan</h4>
<p>Pemetaan grup dan kode menggabungkan aturan penjumlahan, perkalian, urutan, serta pengulangan dari subbab sebelumnya [S1][S4].</p>
<h4>Kesalahan umum</h4>
<p>Membagi atau tidak membagi hasil dengan faktor pertukaran grup tanpa memeriksa apakah grup berlabel atau berukuran sama.</p>
  </details>
  <details>
  <summary><h3>D. Memodelkan kendala larangan melalui komplemen</h3></summary>
<p><strong>Catatan:</strong> Larangan dapat diterjemahkan menjadi penghitungan seluruh hasil dikurangi hasil yang melanggar, asalkan kedua domain didefinisikan pada ruang hasil yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan komplemen sebagai model untuk syarat “tidak ada”, “setidaknya satu”, atau “bukan” ketika menghitung kasus langsung lebih rumit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan ruang semesta \(U\) dari semua hasil yang mungkin menurut aturan dasar.</li>
<li>Definisikan himpunan terlarang \(F\) atau himpunan pemenuhan syarat \(A\).</li>
<li>Pastikan komplemen diambil relatif terhadap \(U\), bukan terhadap ruang yang tidak dinyatakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk \(A\subseteq U\), komplemen \(A\) adalah \(U\setminus A\), sehingga \(|U\setminus A|=|U|-|A|\). Banyak hasil yang tidak melanggar larangan \(F\) adalah \(|U|-|F|\) [S3][S4].</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Hitung atau nyatakan seluruh hasil dalam \(U\).</li>
<li>Definisikan tepat kondisi yang dilarang.</li>
<li>Hitung hasil terlarang dalam domain \(U\).</li>
<li>Kurangkan hasil terlarang dari total.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pertimbangkan semua string biner sepanjang 6 karakter. Ada \(2^6=64\) string. String yang tidak memuat angka 1 hanya satu, yaitu 000000. Maka string yang memuat setidaknya satu angka 1 berjumlah \(64-1=63\). <strong>Jawaban:</strong> Ada 63 string.</p>
<p><strong>Latihan inti:</strong> Dari semua string biner sepanjang 5 karakter, hitung banyak string yang memuat setidaknya satu angka 0 dengan menggunakan komplemen.</p>
<h4>Batas Cakupan</h4>
<p>Komplemen digunakan sebagai cara memformulasikan kendala penghitungan, bukan sebagai pembahasan menyeluruh tentang prinsip inklusi-eksklusi [S1][S3].</p>
<h4>Keterkaitan</h4>
<p>Pendekatan komplemen bergantung pada definisi domain dan pemeriksaan keunikan hasil yang dibahas pada subbab E [S3][S4].</p>
<h4>Kesalahan umum</h4>
<p>Mengurangkan hasil terlarang yang dihitung dalam ruang berbeda dari ruang semesta, atau lupa memasukkan semua kasus pelanggaran.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi domain cacah agar tidak terjadi penghitungan ganda</h3></summary>
<p><strong>Catatan:</strong> Domain hasil perlu diperiksa agar setiap objek yang memenuhi syarat dihitung tepat satu kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan aturan pengelompokan kasus mencakup semua hasil yang dimaksud dan tidak memberi lebih dari satu representasi pada hasil yang sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelengkapan: setiap hasil yang sah berada dalam salah satu kasus.</li>
<li>Keterpisahan: satu hasil tidak berada dalam dua kasus berbeda.</li>
<li>Representasi: aturan pengodean hasil harus konsisten dan dapat diperiksa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kasus \(A_1,\ldots,A_k\) membentuk partisi domain \(U\) jika gabungannya sama dengan \(U\) dan setiap dua kasus berbeda saling lepas. Dalam keadaan itu, \(|U|=\sum_i|A_i|\) [S3][S4].</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Tulis domain \(U\) sebagai kondisi keanggotaan yang eksplisit.</li>
<li>Kelompokkan hasil berdasarkan aturan yang dapat diuji, misalnya nilai terkecil atau kasus pertama yang terpenuhi.</li>
<li>Uji bahwa tiap hasil masuk setidaknya satu kasus dan paling banyak satu kasus.</li>
<li>Jika kasus bertumpang tindih, susun ulang menjadi partisi atau gunakan koreksi irisan yang sesuai.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Hitung bilangan bulat dari 1 sampai 20 yang habis dibagi 2 atau 3. Ada \(\lfloor20/2\rfloor=10\) kelipatan 2 dan \(\lfloor20/3\rfloor=6\) kelipatan 3; 3 bilangan habis dibagi keduanya, yaitu kelipatan 6. Maka banyaknya \(10+6-3=13\). <strong>Jawaban:</strong> Ada 13 bilangan. Pengurangan 3 diperlukan karena irisan telah dihitung dua kali.</p>
<p><strong>Latihan inti:</strong> Dalam bilangan bulat 1 sampai 30, hitung banyak bilangan yang habis dibagi 4 atau 5; periksa irisan sebelum menjumlahkan.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya adalah menguji domain dan tumpang tindih dalam perumusan penghitungan, bukan mengembangkan teori umum prinsip inklusi-eksklusi [S1][S3].</p>
<h4>Keterkaitan</h4>
<p>Verifikasi domain mendasari aturan penjumlahan pada subbab A dan pengurangan komplemen pada subbab D [S3][S4].</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan ukuran kasus yang bertumpang tindih tanpa mengoreksi irisan, atau mengabaikan hasil yang tidak masuk kasus mana pun.</p>
  </details>
  <details>
  <summary><h3>F. Menghindari asumsi semu keseragaman antar-objek</h3></summary>
<p><strong>Catatan:</strong> Objek yang tampak serupa tidak boleh dianggap setara jika atribut atau perannya menghasilkan pilihan yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji apakah objek dalam kasus benar-benar dapat dipertukarkan sebelum menetapkan jumlah pilihan yang sama pada setiap tahap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bedakan identitas objek, atribut yang relevan, dan label yang hanya bersifat administratif.</li>
<li>Jumlah pilihan dapat berubah menurut objek yang telah dipilih.</li>
<li>Keseragaman perlu dinyatakan sebagai asumsi dan diperiksa terhadap konteks.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Objek setara untuk suatu model jika pertukaran objek tersebut tidak mengubah keanggotaan hasil sah maupun makna hasil. Jika banyak pilihan bergantung pada pilihan sebelumnya, tuliskan jumlah pilihan bersyarat pada setiap tahap, bukan memakai satu faktor yang sama tanpa alasan [S1][S3][S4].</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Daftar atribut objek yang memengaruhi kelayakan atau hasil.</li>
<li>Uji pertukaran dua objek dan catat apakah hasil tetap dianggap sama.</li>
<li>Periksa apakah pilihan pada tahap berikutnya bergantung pada objek sebelumnya.</li>
<li>Gunakan kelas objek atau jumlah pilihan bersyarat jika objek tidak seragam.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebuah pakaian dipilih dengan mengambil satu dari 3 kemeja berbeda dan satu dari 2 celana berbeda. Setiap kemeja dapat dipasangkan dengan kedua celana, sehingga terdapat \(3\times2=6\) pasangan. Menganggap semua kemeja sebagai satu jenis akan menghasilkan \(1\times2=2\), yang mengabaikan perbedaan kemeja. <strong>Jawaban:</strong> Ada 6 pasangan pakaian, dengan asumsi setiap kemeja dan celana dapat dipasangkan.</p>
<p><strong>Latihan inti:</strong> Sebuah kode dua posisi memakai simbol A, B, C pada posisi pertama dan hanya A atau C pada posisi kedua. Hitung banyak kode dan jelaskan mengapa jumlah pilihan tiap posisi tidak seragam.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini memeriksa asumsi keseragaman dalam model penghitungan diskret; pemodelan kontinu lintas-bidang berada di luar batas buku ini [S3][S4].</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan keseragaman melengkapi pemilihan aturan perkalian dan pengulangan, khususnya ketika pilihan antarposisi bergantung pada atribut objek [S1][S3].</p>
<h4>Kesalahan umum</h4>
<p>Menganggap jumlah pilihan tetap pada setiap tahap tanpa memeriksa batasan, perbedaan objek, atau ketergantungan antar-pilihan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Merumuskan Masalah ke Model Graf</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca menerjemahkan entitas dan hubungan dalam kasus nyata menjadi graf dengan asumsi yang dinyatakan serta diperiksa. Pembahasan berhenti pada perumusan, representasi, dan pemeriksaan model; algoritma untuk menyelesaikan masalah graf tidak dibahas.</p>
  <details>
  <summary><h3>A. Memetakan entitas nyata menjadi simpul dan interaksi menjadi sisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada penetapan simpul dan sisi agar setiap unsur model memiliki makna yang dapat ditelusuri ke kasus nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan entitas yang direpresentasikan sebagai simpul, hubungan yang direpresentasikan sebagai sisi, dan asumsi yang diperlukan agar pemetaan tidak ambigu [S3][S4][S6].</p>
  <h4>Poin bahasan</h4><p>Tetapkan unit analisis, identitas simpul, kriteria keberadaan sisi, serta perlakuan terhadap hubungan ganda dan hubungan suatu entitas dengan dirinya sendiri. Periksa apakah informasi penting hilang ketika beberapa entitas digabungkan menjadi satu simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf ditulis \(G=(V,E)\), dengan \(V\) himpunan simpul dan \(E\) himpunan sisi. Dalam graf tak berarah, sisi antara \(u\) dan \(v\) dapat ditulis \(\{u,v\}\); dalam graf berarah, sisi ditulis \((u,v)\) [S3][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel entitas dan atribut, tetapkan aturan “dua entitas berhubungan jika …”, lalu bentuk \(V\) dan \(E\) dari aturan itu. Uji aturan terhadap pasangan yang berhubungan dan yang tidak; nyatakan secara eksplisit apakah sisi berulang atau sisi dari simpul ke dirinya sendiri diperbolehkan [S4][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Empat halte \(V=\{A,B,C,D\}\); layanan langsung menghubungkan \(A\)–\(B\), \(B\)–\(C\), dan \(C\)–\(D\), sehingga \(|V|=4\) dan \(|E|=3\). Jawaban: pasangan halte yang tidak memiliki layanan langsung tidak dimasukkan sebagai sisi. Latihan inti: tentukan simpul dan kriteria sisi untuk jaringan peminjaman buku antarcabang, lalu nyatakan asumsi tentang peminjaman berulang.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini merumuskan representasi, bukan menghitung seluruh struktur graf atau mencari solusi optimal; teknik penghitungan kombinatorial dirujuk ke rumpun terkait [S1][S7].</p>
  <h4>Keterkaitan</h4><p>Pemetaan simpul dan sisi menjadi dasar untuk memilih arah relasi pada Subbab B dan menetapkan atribut sisi pada Subbab C [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua pasangan entitas sebagai sisi, mencampur entitas dengan atributnya, atau menggunakan kata “terhubung” tanpa menjelaskan syarat hubungan.</p>
  </details>
  <details>
  <summary><h3>B. Memilih graf tak berarah versus berarah sesuai asimetri relasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menautkan pilihan arah sisi dengan apakah relasi nyata berlaku dua arah atau hanya satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih graf berarah atau tak berarah berdasarkan makna relasi, bukan berdasarkan kemudahan gambar [S3][S4][S6].</p>
  <h4>Poin bahasan</h4><p>Bandingkan relasi simetris, seperti bertetangga, dengan relasi asimetris, seperti mengikuti akun atau menjadi prasyarat. Jelaskan bahwa hubungan dua arah dapat dimodelkan sebagai satu sisi tak berarah atau dua busur berlawanan arah hanya jika interpretasi modelnya konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi \(R\) simetris jika \(uRv\) mengakibatkan \(vRu\). Graf tak berarah memakai sisi \(\{u,v\}\), sedangkan graf berarah memakai busur \((u,v)\); busur \((u,v)\) tidak dengan sendirinya menyatakan adanya \((v,u)\) [S3][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap pasangan \((u,v)\), tanyakan apakah relasi yang dimodelkan mengharuskan hubungan balik. Jika ya untuk semua pasangan yang relevan, gunakan graf tak berarah; jika tidak, gunakan graf berarah dan catat arti orientasi busurnya. Periksa kesesuaian pilihan ini pada contoh batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika \(A\) menjadi prasyarat \(B\), tulis busur \(A\to B\); dari tiga mata kuliah dengan prasyarat \(A\to B\) dan \(B\to C\), terdapat 3 simpul dan 2 busur, tanpa menyimpulkan \(C\to B\). Jawaban: graf berarah karena relasi prasyarat tidak simetris. Latihan inti: modelkan hubungan “berteman” dan “mengikuti” pada media sosial, lalu jelaskan pilihan arah untuk masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menentukan jenis relasi dan orientasi, tetapi tidak menguji keberadaan siklus atau menyusun urutan penyelesaian tugas [S2][S3].</p>
  <h4>Keterkaitan</h4><p>Orientasi yang ditetapkan di sini dipakai saat memodelkan prasyarat dan komunikasi pada Subbab D; atribut numerik sisi dibahas pada Subbab C [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap busur otomatis memiliki pasangan balik, atau mengubah relasi satu arah menjadi tak berarah sehingga makna kasus berubah.</p>
  </details>
  <details>
  <summary><h3>C. Menambahkan bobot jarak, waktu, atau kapasitas pada sisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pencatatan nilai sisi beserta satuan dan arti operasionalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menambahkan bobot pada sisi tanpa mencampur jenis besaran atau menganggap bobot sebagai jawaban atas masalah optimasi [S2][S3][S6].</p>
  <h4>Poin bahasan</h4><p>Bedakan jarak, durasi, biaya, dan kapasitas; tetapkan satuan, sumber nilai, waktu pengukuran, serta apakah bobot berlaku pada arah tertentu. Jika satu hubungan memiliki beberapa atribut, gunakan fungsi bobot terpisah atau catatan atribut yang jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf berbobot dapat ditulis \(G=(V,E,w)\), dengan \(w:E\to\mathbb{R}\) sebagai fungsi bobot. Untuk kapasitas, nilai umumnya dibatasi \(c(e)\geq 0\); satuan dan domain harus sesuai dengan konteks [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan setiap sisi dan nilai atributnya, verifikasi satuan serta rentang yang mungkin, lalu tandai nilai yang tidak diketahui sebagai tidak tersedia—bukan sebagai nol. Periksa apakah bobot simetris; misalnya durasi perjalanan dapat berbeda menurut arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sisi \(A\to B\) memiliki jarak 6 km dan waktu 12 menit, sedangkan \(B\to A\) memiliki waktu 15 menit. Jawaban: catat jarak dan waktu sebagai atribut berbeda; waktu tidak simetris, sehingga satu nilai 12 menit tidak boleh dipakai untuk kedua arah. Latihan inti: tetapkan satuan dan bobot yang sesuai untuk jaringan pipa dengan kapasitas aliran.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan representasi bobot, bukan menghitung lintasan minimum, aliran maksimum, atau solusi optimasi lainnya [S2].</p>
  <h4>Keterkaitan</h4><p>Bobot dan atribut sisi memberi ketelitian pada model transportasi dan komunikasi di Subbab D; interpretasi arah tetap mengikuti Subbab B [S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Mencampur kilometer dengan menit, menganggap data hilang bernilai nol, atau menggunakan satu bobot untuk beberapa besaran yang berbeda makna.</p>
  </details>
  <details>
  <summary><h3>D. Memodelkan jaringan transportasi, prasyarat mata kuliah, dan komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan pilihan simpul, sisi, arah, dan bobot pada tiga jenis jaringan dengan asumsi yang dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun model graf untuk transportasi, prasyarat mata kuliah, dan komunikasi serta membedakan unsur yang sama dan yang khusus pada tiap kasus [S2][S3][S4].</p>
  <h4>Poin bahasan</h4><p>Pada transportasi, simpul dapat mewakili lokasi dan sisi layanan langsung; pada prasyarat, simpul mewakili mata kuliah dan busur menunjukkan ketergantungan; pada komunikasi, simpul mewakili perangkat dan sisi menunjukkan kanal yang tersedia. Nyatakan apakah layanan bersifat satu arah, apakah hubungan langsung saja yang dicatat, dan atribut apa yang relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk transportasi, gunakan \(G_T=(V_T,E_T,w)\); untuk prasyarat gunakan graf berarah \(G_P=(V_P,E_P)\); untuk komunikasi, gunakan \(G_K=(V_K,E_K)\), dengan arah atau bobot ditambahkan hanya bila sesuai. Simpul dan sisi masing-masing harus memiliki interpretasi nyata yang konsisten [S2][S3][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan unit analisis dan aturan sisi; pilih arah berdasarkan asimetri relasi; tambahkan atribut beserta satuannya; lalu periksa model dengan contoh yang diketahui dan kasus batas. Untuk prasyarat, pastikan orientasi busur menyatakan “harus ditempuh lebih dahulu”, bukan kebalikannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jaringan transportasi memiliki lokasi \(V=\{A,B,C\}\) dan layanan \(E=\{\{A,B\},\{B,C\}\}\), jadi terdapat 3 lokasi dan 2 layanan langsung. Jawaban: model ini tidak menyatakan adanya layanan langsung \(A\)–\(C\); hal itu tidak sama dengan menyatakan bahwa perjalanan antara keduanya mustahil melalui lokasi lain. Latihan inti: bentuk graf berarah untuk empat mata kuliah dengan dua prasyarat dan graf komunikasi untuk lima perangkat dengan kanal satu arah.</p>
  <h4>Batas Cakupan</h4><p>Contoh digunakan untuk memeriksa formulasi, bukan untuk menentukan rute terbaik, urutan kuliah yang sah, atau kapasitas komunikasi optimal [S2][S3].</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggabungkan pemetaan pada Subbab A, orientasi pada Subbab B, dan atribut sisi pada Subbab C sebelum batas algoritmik ditegaskan pada Subbab E [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keterhubungan tidak langsung dengan layanan langsung, membalik arti busur prasyarat, atau mengabaikan arah kanal komunikasi.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga batas cakupan agar tidak mengulang algoritma jalur terpendek</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi keluaran bab pada model graf yang terdefinisi dan terverifikasi, bukan pada algoritma penyelesaian masalah jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan pertanyaan pemodelan dari pertanyaan algoritmik dan menyatakan dengan tepat informasi yang diperlukan sebelum suatu algoritma dipilih [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Pertanyaan pemodelan meliputi apa simpul dan sisi, bagaimana orientasi ditentukan, apa arti bobot, serta asumsi mana yang telah diuji. Pertanyaan algoritmik meliputi cara mencari lintasan dengan total bobot minimum; pembahasannya berada di luar bab ini [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan adalah urutan simpul dengan sisi yang menghubungkan pasangan berurutan; panjang atau biayanya dapat didefinisikan sebagai jumlah bobot sisi pada lintasan jika konteks mengizinkan penjumlahan tersebut. Definisi ini menetapkan objek yang dibicarakan, bukan prosedur untuk menemukan optimum [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menyerahkan masalah ke pembahasan algoritma, dokumentasikan \(V\), \(E\), arah, fungsi bobot dan satuannya, simpul awal serta tujuan bila relevan, dan asumsi data. Periksa konsistensi representasi; jangan memaparkan langkah pencarian atau membandingkan kinerja algoritma jalur terpendek dalam bab ini [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Lintasan \(A\to B\to C\) dengan bobot 4 menit dan 7 menit memiliki total 11 menit berdasarkan penjumlahan kedua sisi. Jawaban: perhitungan itu hanya menilai lintasan yang sudah diberikan dan tidak membuktikan bahwa lintasan tersebut paling singkat. Latihan inti: tulis spesifikasi graf dan asumsi untuk perjalanan antarkota tanpa menjalankan algoritma pencarian lintasan.</p>
  <h4>Batas Cakupan</h4><p>Pencarian jalur terpendek, pembuktian optimalitas, serta analisis kompleksitas algoritmanya tidak diajarkan di sini dan menjadi materi algoritma terkait [S2]. Bab ini juga tidak mengembangkan pemodelan kontinu lintas bidang atau teori peluang.</p>
  <h4>Keterkaitan</h4><p>Spesifikasi graf yang lolos pemeriksaan dapat menjadi masukan bagi kajian algoritma pada rumpun terkait; bab ini melengkapi pemodelan diskret tanpa mengambil alih penyelesaian tersebut [S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Menyatakan satu lintasan yang telah dihitung sebagai lintasan optimal, menganggap bobot terkecil pada satu sisi menjamin total terbaik, atau memasukkan uraian algoritma ke dalam pembahasan formulasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Merumuskan Masalah ke Model Rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menyatakan keadaan diskret pada tahap tertentu melalui keadaan pada tahap sebelumnya, dengan asumsi yang dapat diperiksa. Bab ini merumuskan dan memeriksa model rekursi, bukan mengajarkan teknik untuk menyelesaikan atau menganalisis rekursi [S1][S3][S5].</p>
  <details>
  <summary><h3>A. Mengenali ketergantungan keadaan tahap n terhadap tahap sebelumnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengidentifikasi aturan transisi dari satu atau beberapa keadaan terdahulu ke keadaan saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan besaran keadaan dan menyatakan ketergantungannya sebagai aturan rekursif yang sesuai dengan proses nyata [S3][S4].</p>
  <h4>Poin bahasan</h4><p>Tetapkan apa yang dihitung pada tahap ke-n, apa yang dianggap tetap, dan peristiwa apa yang mengubah keadaan. Bedakan ketergantungan satu tahap sebelumnya dari ketergantungan beberapa tahap sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan a_n adalah keadaan atau jumlah objek pada tahap n. Rekursi orde satu berbentuk a_n=F(n,a_{n-1}); bentuk yang melibatkan a_{n-2} juga memerlukan keadaan dua tahap sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan tahap dan besaran; uraikan cara membentuk tahap baru dari tahap lama; tulis aturan transisi; lalu uji aturan itu pada beberapa tahap kecil yang dapat dihitung langsung. Pastikan setiap variabel dan asumsi mempunyai arti dalam kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: suatu persediaan bertambah 3 barang setiap tahap, dengan a_0=4, sehingga a_n=a_{n-1}+3 untuk n≥1; akibatnya a_1=7. Jawaban: keadaan tahap pertama adalah 7 barang. Latihan inti: tulis aturan rekursif untuk jumlah kursi yang bertambah 2 pada tiap baris, dengan 5 kursi pada baris pertama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada formulasi dan pemeriksaan aturan transisi; penyelesaian rekursi dan analisis kompleksitas berada di luar bab ini [S1][S2].</p>
  <h4>Keterkaitan</h4><p>Notasi rekursif menghubungkan pemodelan keadaan diskret dengan relasi dan fungsi diskret [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Mendefinisikan a_n tanpa satuan atau makna; menganggap perubahan tetap tanpa dukungan asumsi; atau menulis aturan yang tidak menentukan keadaan berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan indeks waktu atau ukuran masalah sebagai variabel diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah memilih indeks bilangan bulat yang mewakili tahap waktu atau ukuran masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan domain indeks, titik awal, dan arti setiap nilai indeks agar model tidak mencampur tahap atau ukuran yang berbeda [S4][S6].</p>
  <h4>Poin bahasan</h4><p>Indeks dapat menyatakan jumlah periode yang telah berlalu, jumlah objek, panjang susunan, atau ukuran masalah. Nyatakan apakah indeks dimulai dari 0 atau 1 dan apakah seluruh indeks bilangan bulat pada rentang tertentu diperbolehkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan n∈ℤ≥0 untuk tahap waktu nonnegatif atau n∈ℤ≥1 untuk ukuran positif. Besaran a_n merujuk pada keadaan yang terkait tepat dengan indeks n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan makna n secara operasional; pilih indeks awal yang cocok dengan data; nyatakan domain n; dan periksa bahwa setiap ruas rekursi merujuk pada indeks yang sudah terdefinisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika a_n menyatakan panjang susunan setelah n ubin ditempatkan, untuk n=4 indeks menyatakan empat ubin, bukan empat langkah setelah keadaan awal yang belum ditentukan. Jawaban: tetapkan n sebagai jumlah ubin dan domain n∈ℤ≥0 jika susunan kosong diizinkan. Latihan inti: tentukan makna indeks untuk jumlah lampu yang menyala setelah n tahap pemasangan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memilih dan mendefinisikan indeks untuk model diskret; pemodelan evolusi kontinu lintas-bidang tidak dibahas [S3][S4].</p>
  <h4>Keterkaitan</h4><p>Indeks yang jelas menjadi dasar untuk menetapkan kondisi awal dan domain berlakunya rekursi [S5][S6].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan n secara bergantian sebagai waktu dan ukuran; memulai indeks dari 1 tetapi memakai a_0; atau tidak menyebutkan apakah kasus n=0 mungkin terjadi.</p>
  </details>
  <details>
  <summary><h3>C. Merumuskan kondisi awal yang cocok dengan situasi nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menerjemahkan keadaan awal kasus menjadi nilai yang melengkapi aturan rekursif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai awal yang sesuai dengan deskripsi kasus dan cukup untuk menetapkan keadaan-keadaan berikutnya [S3][S5].</p>
  <h4>Poin bahasan</h4><p>Kondisi awal dapat menyatakan keadaan sebelum proses dimulai atau keadaan pada tahap pertama. Jumlah kondisi awal harus mengikuti banyaknya keadaan terdahulu yang dirujuk aturan, bukan dipilih sembarang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi awal adalah nilai seperti a_0=c atau a_1=c. Untuk rekursi yang memakai a_{n-1} dan a_{n-2}, umumnya diperlukan dua nilai awal yang sesuai dengan domain indeks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terjemahkan keadaan yang diberikan menjadi nilai a_k; pastikan indeks k sesuai definisi n; cocokkan banyak kondisi awal dengan ketergantungan rekursi; lalu uji apakah nilai awal dan aturan menghasilkan keadaan yang masuk akal pada tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah koloni berjumlah 6 individu pada tahap 0 dan bertambah 2 individu tiap tahap; modelnya a_0=6 dan a_n=a_{n-1}+2 untuk n≥1, sehingga a_1=8. Jawaban: kondisi awalnya enam individu pada tahap 0. Latihan inti: ubah keterangan “ada 10 bibit sebelum pertumbuhan mingguan dimulai” menjadi kondisi awal dengan indeks yang dinyatakan jelas.</p>
  <h4>Batas Cakupan</h4><p>Yang dibahas ialah konsistensi kondisi awal dengan kasus dan aturan; pembuktian sifat jangka panjang bukan fokus subbab ini [S1][S5].</p>
  <h4>Keterkaitan</h4><p>Kondisi awal bersama aturan transisi menentukan model rekursif yang dapat diuji terhadap data kasus [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai pada tahap 1 sebagai a_0 tanpa menjelaskan pergeseran indeks; mengabaikan keadaan kosong; atau memberi terlalu sedikit kondisi awal bagi aturan yang memerlukan lebih banyak keadaan terdahulu.</p>
  </details>
  <details>
  <summary><h3>D. Contoh translasi kasus penyusunan ubin, menara, dan pertumbuhan bertahap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menerjemahkan tiga jenis cerita menjadi aturan rekursif dengan asumsi dan kondisi awal eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan uraian kasus untuk menetapkan besaran, aturan transisi, domain, dan kondisi awal tanpa mengaburkan asumsi pemodelan [S3][S4][S7].</p>
  <h4>Poin bahasan</h4><p>Untuk ubin, tentukan ukuran papan dan orientasi ubin yang diizinkan; untuk menara, tetapkan banyak cakram dan aturan perpindahan; untuk pertumbuhan, nyatakan mekanisme penambahan pada tiap tahap. Perubahan asumsi dapat mengubah rekursinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan T_n adalah banyak cara menutup papan 2×n dengan ubin domino 2×1, H_n adalah banyak perpindahan minimum untuk memindahkan n cakram pada Menara Hanoi, dan P_n adalah jumlah individu setelah n tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan ubin domino yang menutup papan tanpa tumpang tindih, pisahkan susunan menurut bentuk bagian ujung: T_0=1, T_1=1, T_n=T_{n-1}+T_{n-2} untuk n≥2. Untuk Menara Hanoi klasik, satu cakram dipindahkan sekali dan sisa n−1 cakram dipindahkan dua kali: H_0=0, H_n=2H_{n-1}+1 untuk n≥1. Untuk pertumbuhan dengan satu individu awal dan setiap individu menghasilkan satu individu baru per tahap, P_0=1, P_n=2P_{n-1} untuk n≥1; asumsi ini berarti tidak ada kematian atau batas sumber daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk papan 2×3, T_3=T_2+T_1=(T_1+T_0)+T_1=3. Jawaban: terdapat 3 penutupan menurut asumsi ubin tersebut. Latihan inti: tulis ulang model pertumbuhan jika tiap tahap menambah tepat 4 individu, terlepas dari jumlah sebelumnya.</p>
  <h4>Batas Cakupan</h4><p>Contoh menunjukkan translasi dan pemeriksaan model, bukan pembahasan teknik penyelesaian umum, optimasi, atau analisis pertumbuhan asimtotik [S1][S2][S7].</p>
  <h4>Keterkaitan</h4><p>Model ubin mengaitkan pemisahan kasus dengan rekursi, sedangkan model menara dan pertumbuhan menunjukkan bahwa aturan transisi berasal dari struktur proses yang berbeda [S3][S7].</p>
  <h4>Kesalahan umum</h4><p>Menghitung susunan ubin tanpa mengelompokkan kasus secara saling lepas; mengabaikan aturan Menara Hanoi; atau menganggap pertumbuhan berlipat tanpa menyatakan mekanismenya.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa apakah model memerlukan satu atau dua tahap sebelumnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menguji banyaknya keadaan terdahulu yang benar-benar diperlukan oleh struktur kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih orde rekursi yang cukup untuk mewakili ketergantungan kasus, tanpa menghilangkan kemungkinan transisi atau menghitungnya berulang [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Ketergantungan satu tahap cukup bila semua cara membentuk keadaan n dapat diturunkan dari keadaan n−1 dengan informasi yang tersedia. Ketergantungan dua tahap diperlukan, misalnya, bila langkah pembentukan dapat memakai komponen berukuran 1 atau 2 dan kedua kasus harus dihitung terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekursi satu tahap menggunakan a_{n-1}; rekursi dua tahap menggunakan a_{n-1} dan a_{n-2}. Orde menyatakan indeks terdahulu yang dirujuk, bukan banyaknya operasi aritmetika dalam rumus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar atau uraikan pilihan terakhir yang membentuk objek tahap n; kelompokkan pilihan menurut ukuran bagian terakhir; petakan setiap kelompok ke keadaan terdahulu; pastikan kelompok lengkap dan tidak tumpang tindih; lalu tentukan kondisi awal yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: penutupan papan 2×n dengan domino dapat berakhir dengan satu domino tegak, menyisakan papan 2×(n−1), atau dua domino mendatar, menyisakan papan 2×(n−2); maka T_n=T_{n-1}+T_{n-2}. Dengan T_0=T_1=1, T_2=2. Jawaban: model memerlukan dua tahap sebelumnya karena kasus kedua menyisakan ukuran n−2. Latihan inti: periksa apakah model pertumbuhan dengan penambahan tetap 4 memerlukan a_{n-2}.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memeriksa struktur dan kecukupan orde rekursi; penyelesaian rekursi, termasuk penurunan rumus tertutup, berada di luar cakupan [S1][S5].</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan orde menghubungkan pemisahan kasus dalam penghitungan dengan pemilihan kondisi awal pada persamaan beda [S1][S5][S7].</p>
  <h4>Kesalahan umum</h4><p>Memilih orde hanya dari pola beberapa nilai awal; melupakan salah satu bentuk langkah terakhir; atau menjumlahkan kasus yang saling tumpang tindih sehingga objek terhitung lebih dari sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Asumsi, Penyederhanaan, dan Batas Keabsahan Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini memeriksa bagaimana asumsi menentukan struktur diskret dan kondisi ketika hasil model dapat ditafsirkan. Pembahasan dibatasi pada perumusan, pemeriksaan, dan dokumentasi model, bukan teknik menyelesaikan persoalan hitung, graf, atau rekursi.</p>
  <details>
  <summary><h3>A. Membedakan asumsi struktural dari asumsi kenyamanan hitung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan asumsi yang menetapkan makna model dari asumsi yang sekadar menyederhanakan representasi atau perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi asumsi yang mengubah himpunan objek, relasi, atau keluaran yang dimodelkan, serta asumsi yang hanya memudahkan analisis.</p>
  <h4>Poin bahasan</h4><p>Asumsi struktural mencakup apakah hubungan berarah, apakah objek dapat berulang, dan apakah kapasitas membatasi pilihan. Asumsi kenyamanan, seperti menganggap label seragam demi pencatatan, harus tetap menjaga struktur yang relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Nyatakan model sebagai \(M=(X,R,C)\), dengan \(X\) himpunan objek, \(R\) relasi, dan \(C\) kendala. Asumsi struktural mengubah \(X\), \(R\), atau \(C\); asumsi kenyamanan mengubah representasi tanpa mengubah himpunan solusi yang sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar asumsi, tandai komponen \(X,R,C\) yang dipengaruhi, lalu uji apakah penghapusan asumsi mengubah himpunan solusi \(\Omega(M)\). Jika \(\Omega\) berubah, asumsi itu substantif bagi rumusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tiga tugas harus ditempatkan pada tiga slot, satu tugas per slot; banyak penempatan adalah \(3!=6\). Jika diasumsikan slot tidak dibedakan, penempatan itu direduksi menjadi satu kelas. Jawaban: asumsi slot tak dibedakan mengubah struktur keluaran, bukan sekadar memudahkan hitung. Latihan inti: klasifikasikan asumsi “setiap pasangan tugas dapat bertukar slot” sebagai struktural atau kenyamanan, dan jelaskan pengaruhnya pada solusi.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menilai dampak asumsi pada rumusan, bukan mengajarkan teknik penghitungan permutasi [S1][S3][S7].</p>
  <h4>Keterkaitan</h4><p>Pembedaan ini menjadi dasar uji sensitivitas pada subbab B dan pencatatan trade-off pada subbab E [S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menyebut asumsi sebagai “sekadar penyederhanaan” tanpa memeriksa apakah asumsi tersebut menghapus solusi atau kendala nyata.</p>
  </details>
  <details>
  <summary><h3>B. Menguji sensitivitas rumusan saat satu asumsi dilonggarkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara membandingkan model dasar dengan model yang mengubah satu asumsi secara terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan bagian rumusan yang berubah ketika satu asumsi dilonggarkan, tanpa mencampuradukkan beberapa perubahan sekaligus.</p>
  <h4>Poin bahasan</h4><p>Tetapkan model dasar, pilih satu asumsi, rumuskan alternatifnya, lalu bandingkan domain, relasi, kendala, dan keluaran. Bedakan perubahan struktur dari perubahan nilai parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(M_0\) model dasar dan \(M_1\) model setelah pelonggaran asumsi \(a\). Perubahan himpunan solusi dapat dinyatakan sebagai \(\Delta\Omega=\Omega(M_1)\setminus\Omega(M_0)\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat \(a\), bentuk alternatif \(a'\), pertahankan asumsi lain, lalu periksa \(\Omega(M_0)\) dan \(\Omega(M_1)\) dengan contoh kecil atau argumen kesetaraan. Laporkan apakah solusi baru muncul, solusi lama hilang, atau hanya interpretasi yang berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari himpunan pilihan \(\{A,B\}\), model dasar mensyaratkan tepat satu pilihan, sehingga \(\Omega(M_0)=\{\{A\},\{B\}\}\). Jika syarat “tepat satu” dilonggarkan menjadi “paling banyak satu”, \(\Omega(M_1)=\{\varnothing,\{A\},\{B\}\}\). Jawaban: satu solusi baru, yaitu \(\varnothing\), muncul. Latihan inti: ulangi perbandingan jika pilihan \(A\) dan \(B\) tidak boleh muncul bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Uji ini menilai konsekuensi rumusan, bukan mengoptimalkan solusi atau menganalisis kompleksitas algoritma [S2][S3].</p>
  <h4>Keterkaitan</h4><p>Uji sensitivitas mendukung penetapan domain berlaku dan pengungkapan ketidakpastian pada subbab C dan D [S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Mengubah beberapa asumsi sekaligus sehingga sumber perubahan solusi tidak dapat diidentifikasi.</p>
  </details>
  <details>
  <summary><h3>C. Menyatakan batas domain berlakunya model secara eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan kondisi objek, waktu, dan konteks yang membuat representasi diskret layak digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis batas domain agar pembaca mengetahui kasus yang tercakup dan kasus yang tidak dapat disimpulkan dari model.</p>
  <h4>Poin bahasan</h4><p>Nyatakan jenis entitas, rentang indeks, satuan pengamatan, rentang waktu, dan kondisi pengecualian. Untuk relasi atau graf, sebutkan apakah simpul, sisi, arah, dan pengulangan diizinkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain \(D\) adalah himpunan kasus yang memenuhi prasyarat model; predikat \(P(x)\) menyatakan kelayakan kasus \(x\), sehingga \(D=\{x:P(x)\}\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis \(D\) sebagai syarat yang dapat diperiksa, kemudian uji batas inklusi, kasus ekstrem, dan contoh di luar domain. Tandai setiap kesimpulan sebagai berlaku hanya untuk \(x\in D\).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: model antrean diskret menghitung kedatangan per jam, dengan \(D=\{t\in\mathbb{Z}:0\le t\le 23\}\). Ada 24 indeks waktu; pengamatan pada \(t=24\) berada di luar domain. Jawaban: model hanya menyatakan jumlah per jam dalam satu hari yang ditetapkan. Latihan inti: tulis domain untuk jadwal tujuh hari dengan indeks hari mulai dari 1.</p>
  <h4>Batas Cakupan</h4><p>Penetapan domain tidak mencakup pemodelan kontinu atau siklus pemodelan kontinu lintas bidang [S3][S4][S6].</p>
  <h4>Keterkaitan</h4><p>Domain yang eksplisit diperlukan untuk menafsirkan uji sensitivitas serta mencegah generalisasi di luar kasus yang dirumuskan [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap indeks, satuan waktu, atau jenis objek sudah jelas padahal pembaca dapat menafsirkan batasnya secara berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Konsekuensi mengabaikan kendala kapasitas atau ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa solusi semu yang dapat muncul ketika kapasitas terbatas atau variasi data diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana kendala kapasitas dan ketidakpastian perlu dicatat dalam struktur model agar keluaran tidak ditafsirkan melampaui dukungannya.</p>
  <h4>Poin bahasan</h4><p>Kapasitas dapat ditulis sebagai batas pada jumlah atau beban objek; ketidakpastian dapat dinyatakan melalui beberapa skenario diskret. Jangan mengganti variasi yang diketahui dengan satu nilai tetap tanpa mencatat konsekuensinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk wadah \(j\), kapasitas \(K_j\) membatasi beban \(L_j\) melalui \(L_j\le K_j\). Skenario \(s\in S\) mewakili keadaan diskret yang berbeda, bukan peluang terjadinya keadaan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan kendala kapasitas pada himpunan solusi, lalu uji setiap skenario yang dinyatakan. Bandingkan hasil dengan model tanpa kendala; catat solusi yang menjadi tidak layak. Jika peluang diperlukan, serahkan pemodelannya ke rumpun Probabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tiga paket berbobot 2, 3, dan 4 kg ditempatkan pada satu wadah berkapasitas 8 kg. Tanpa kendala, ketiga paket dianggap dapat dimuat; dengan kendala, bebannya \(2+3+4=9\) kg sehingga tidak layak. Jawaban: model tanpa kapasitas menghasilkan solusi semu. Latihan inti: uji kelayakan paket berbobot 1, 3, dan 4 kg pada kapasitas 8 kg.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas representasi kendala dan skenario, bukan algoritma pengemasan, optimasi, atau perhitungan peluang [S2][S3][S4].</p>
  <h4>Keterkaitan</h4><p>Kendala dan skenario memperjelas asumsi struktural serta menyediakan bahan untuk dokumentasi trade-off pada subbab E [S2][S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua solusi kombinatorial dapat diterapkan secara fisik, atau menafsirkan skenario sebagai kejadian yang sama mungkin tanpa dasar.</p>
  </details>
  <details>
  <summary><h3>E. Mendokumentasikan trade-off antara akurasi dan kesederhanaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara mencatat bagian realitas yang dipertahankan, dihilangkan, dan berpotensi memengaruhi kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat pilihan penyederhanaan dapat ditinjau ulang dengan menyatakan manfaat, biaya, dan dampaknya terhadap keluaran model.</p>
  <h4>Poin bahasan</h4><p>Dokumentasikan tujuan model, asumsi, detail yang dihilangkan, alasan penghilangan, indikator ketepatan yang relevan, serta keadaan yang dapat membatalkan kesimpulan. Kesederhanaan tidak dengan sendirinya menjamin kecocokan.</p>
  <h4>Definisi &amp; notasi</h4><p>Model \(M_s\) adalah representasi sederhana dan \(M_r\) representasi yang mempertahankan detail tambahan. Selisih keluaran \(\delta(x)=f_r(x)-f_s(x)\) hanya bermakna jika keluaran sebanding dan tersedia untuk dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel asumsi–dampak–bukti–batas; uji beberapa kasus pembanding, laporkan \(\delta\) bila dapat dihitung, dan jelaskan detail yang tidak terukur. Jangan menyatakan akurasi numerik tanpa pembanding atau ukuran yang sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: model mengelompokkan 10 kejadian ke dalam dua kategori, sedangkan pencatatan rinci menemukan 7 dan 3 kejadian. Jika model sederhana memperkirakan pembagian 5 dan 5, selisih tiap kategori adalah 2 kejadian. Jawaban: penyederhanaan menghilangkan ketimpangan yang tampak pada data rinci. Latihan inti: tulis satu asumsi penyederhanaan untuk jadwal kelas dan jelaskan dampaknya pada kesimpulan.</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi ini tidak menetapkan metode estimasi atau validasi empiris lintas bidang; fokusnya pada keterlacakan asumsi dan konsekuensinya [S1][S4][S6].</p>
  <h4>Keterkaitan</h4><p>Catatan trade-off menyatukan batas domain, kapasitas, dan uji pelonggaran asumsi menjadi laporan model yang dapat diperiksa [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan model yang ringkas dengan model yang akurat, atau melaporkan selisih tanpa menjelaskan dasar pembanding.</p>
  </details>
  <details>
  <summary><h3>F. Audit etika dan bias saat menyederhanakan perilaku manusia</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaudit dampak kategori, relasi, dan asumsi perilaku terhadap kelompok manusia yang direpresentasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali siapa yang diwakili atau dihilangkan, serta mencegah penyederhanaan matematis disalahartikan sebagai gambaran lengkap perilaku manusia.</p>
  <h4>Poin bahasan</h4><p>Periksa sumber dan cakupan data, kategori yang digunakan, variasi antarkelompok, pihak yang menanggung akibat keputusan, dan kemungkinan penggunaan di luar tujuan awal. Asumsi perilaku harus dinyatakan sebagai pilihan pemodelan, bukan fakta universal.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(U\) populasi sasaran dan \(U_m\subseteq U\) populasi yang terwakili dalam model. Selisih cakupan \(U\setminus U_m\) menandai pihak yang tidak terwakili, tetapi tidak dengan sendirinya mengukur dampak bias.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat tujuan dan populasi; audit kategori dan data yang tidak tercakup; bandingkan konsekuensi model antarbagian populasi bila data sah tersedia; minta peninjauan pihak terdampak; dan batasi penggunaan jika representasi tidak memadai. Jangan menginferensikan peluang atau sifat individu dari kategori tanpa landasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari 20 calon yang memenuhi syarat, formulir model hanya mencatat 12 orang dari kelompok tertentu. Tingkat keterwakilannya \(12/20=0{,}6\), atau 60%. Jawaban: angka ini menunjukkan cakupan pencatatan untuk kelompok tersebut, bukan ukuran keadilan atau kemampuan individunya. Latihan inti: sebutkan dua pertanyaan audit sebelum memakai kategori lokasi sebagai wakil akses terhadap layanan.</p>
  <h4>Batas Cakupan</h4><p>Audit ini menilai asumsi dan risiko representasi dalam model diskret; bukan analisis probabilitas, kebijakan publik, atau penilaian kausal [S3][S4][S6].</p>
  <h4>Keterkaitan</h4><p>Audit etika melengkapi penetapan domain dan dokumentasi trade-off, terutama ketika simpul, relasi, atau kategori mewakili orang [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap data yang tersedia mewakili seluruh populasi, atau memperlakukan keluaran model sebagai penilaian objektif terhadap individu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pemeriksaan Hasil dan Validasi Model Diskret</h2></summary>
<p><strong>Catatan:</strong> Bab ini memeriksa konsistensi keluaran model diskret melalui kasus batas, pemeriksaan besaran, simulasi kecil, dan contoh tandingan. Pembahasan dibatasi pada validasi asumsi serta keputusan revisi model, bukan teknik penyelesaian perhitungan, graf, atau rekursi.</p>
  <details>
  <summary><h3>A. Menguji hasil model pada kasus ekstrem n = 0 dan n = 1</h3></summary>
  <p><strong>Catatan:</strong> Gunakan nilai terkecil untuk menguji definisi objek, kondisi awal, dan batas penjumlahan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan rumus atau struktur model menghasilkan nilai yang sesuai dengan arti kasus kosong dan kasus satu objek.</p>
  <h4>Poin bahasan</h4><p>Periksa apakah n = 0 memang diizinkan; bedakan hasil kosong, nilai identitas, dan kasus yang tidak terdefinisi. Untuk n = 1, cocokkan keluaran dengan satu objek tanpa pasangan atau interaksi yang mensyaratkan objek lain. Konvensi jumlah kosong perlu dinyatakan eksplisit [S1][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan M(n) menyatakan keluaran model untuk n objek. Kasus batas adalah masukan minimum yang diizinkan oleh definisi model; M(0) hanya bermakna jika keadaan tanpa objek termasuk dalam domain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan domain n, hitung M(0) dan M(1) dari definisi, lalu tafsirkan masing-masing keluaran dalam konteks. Jika M(n) didefinisikan melalui rekurensi, periksa bahwa kondisi awal dan domainnya mencakup nilai yang digunakan [S1][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jumlah pasangan tak berurutan dari n objek adalah M(n) = n(n − 1)/2; M(0) = 0 dan M(1) = 0. Jawaban: kedua keluaran sesuai karena belum ada pasangan yang dapat dibentuk. Latihan inti: uji model banyaknya sisi pada graf lengkap untuk n = 0 dan n = 1, dengan menyatakan konvensi graf kosong yang dipakai.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menguji konsistensi kasus batas, bukan mengajarkan teknik menghitung kombinasi atau membuktikan sifat graf [S2][S7].</p>
  <h4>Keterkaitan</h4><p>Kasus batas melengkapi pemeriksaan notasi dan definisi fungsi diskret [S3][S6], serta dapat mengungkap kondisi awal rekurensi yang tidak sesuai [S5].</p>
  <h4>Kesalahan umum</h4><p>Menganggap n = 0 selalu bermakna, memakai rumus tanpa memeriksa domain, atau menyamakan keluaran numerik nol dengan keadaan yang tidak terdefinisi.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa satuan, tanda non-negatif, dan kebulatan hasil cacah</h3></summary>
  <p><strong>Catatan:</strong> Periksa apakah dimensi, tanda, dan jenis bilangan keluaran cocok dengan besaran yang dimodelkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi keluaran yang mustahil secara semantik sebelum menafsirkan model sebagai representasi kasus nyata.</p>
  <h4>Poin bahasan</h4><p>Bedakan besaran cacah dari ukuran kontinu; cocokkan satuan masukan dan keluaran; pastikan jumlah objek tidak negatif dan bulat. Nilai pecahan atau negatif dapat menandakan salah tafsir variabel, domain yang keliru, atau asumsi yang tidak cocok [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan cacah berada pada ℤ≥0. Satuan menyatakan jenis besaran, misalnya orang, paket, atau sisi; operasi penjumlahan hanya sah jika besaran yang dijumlahkan sejenis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat satuan setiap variabel dan keluaran; telusuri satuan pada tiap operasi; lalu uji syarat keluaran C ∈ ℤ≥0 jika C menyatakan jumlah objek. Jangan membulatkan keluaran pecahan secara otomatis: tentukan apakah pecahan berasal dari pendekatan atau menunjukkan model yang tidak tepat [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika model jumlah pasangan memberi C = n(n − 1)/2 untuk n = 4 orang, C = 4 × 3/2 = 6 pasangan. Jawaban: satuan keluaran adalah pasangan dan nilainya bilangan bulat non-negatif. Latihan inti: periksa dimensi dan kemungkinan nilai keluaran model 3t, dengan t menyatakan jumlah hari, jika keluaran diklaim sebagai jumlah perjalanan.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak menggantikan analisis galat numerik atau pembulatan dalam model kontinu; fokusnya pada syarat semantik keluaran diskret [S3][S4].</p>
  <h4>Keterkaitan</h4><p>Notasi dan domain fungsi membantu memastikan masukan-keluaran konsisten [S3][S6]; penghitungan diskret menyediakan konteks untuk membedakan nilai cacah dari besaran lain [S1][S7].</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap angka bulat sebagai jumlah yang bermakna, mengabaikan satuan, atau membulatkan nilai pecahan tanpa menjelaskan aturan dan dampaknya.</p>
  </details>
  <details>
  <summary><h3>C. Mencocokkan keluaran model terhadap simulasi manual kecil</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan prediksi model dengan pencatatan langsung pada contoh berukuran kecil yang dapat diperiksa satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah aturan penerjemahan kasus nyata ke variabel, relasi, graf, atau rekurensi mereproduksi hasil yang dapat ditelusuri.</p>
  <h4>Poin bahasan</h4><p>Tetapkan contoh kecil, catat aturan yang berlaku, hitung hasil secara manual, lalu bandingkan dengan keluaran model. Pastikan simulasi memakai definisi objek dan batasan yang sama, bukan asumsi tersembunyi yang berbeda [S2][S3][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Simulasi manual kecil adalah pencatatan eksplisit keadaan atau objek pada masukan terbatas. Misalkan H(n) hasil pencatatan dan M(n) prediksi model; kecocokan pada contoh berarti H(n) = M(n), tetapi belum membuktikan kesesuaian untuk semua n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih n kecil; tulis setiap objek dan hubungan yang memenuhi aturan; hitung H(n); hitung M(n) secara terpisah; lalu bandingkan dan telusuri selisih jika ada. Untuk relasi atau graf, nyatakan dengan jelas apakah pasangan berurutan, pengulangan, atau gelang diperbolehkan [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Empat orang saling berjabat tangan tepat sekali; pencatatan pasangan menghasilkan 6 pasangan, sedangkan M(4) = 4 × 3/2 = 6. Jawaban: kedua cara cocok pada kasus ini. Latihan inti: untuk tiga titik, daftarkan sisi menurut aturan “setiap pasangan titik dihubungkan tepat satu sisi”, lalu cocokkan jumlahnya dengan model yang dipilih.</p>
  <h4>Batas Cakupan</h4><p>Simulasi kecil merupakan pemeriksaan, bukan bukti umum dan bukan pengganti algoritme untuk masukan besar [S2][S7].</p>
  <h4>Keterkaitan</h4><p>Pencatatan manual menghubungkan definisi graf dan relasi dengan situasi yang dimodelkan [S3][S6], serta dapat memeriksa nilai awal pada model rekursif [S5].</p>
  <h4>Kesalahan umum</h4><p>Menghitung satu objek lebih dari sekali, menghilangkan kasus yang memenuhi aturan, atau menyimpulkan model selalu benar hanya karena cocok pada satu contoh.</p>
  </details>
  <details>
  <summary><h3>D. Mencari contoh tandingan dari skenario nyata yang melanggar model</h3></summary>
  <p><strong>Catatan:</strong> Uji batas klaim model dengan mencari keadaan nyata yang memenuhi konteks tetapi tidak terwakili oleh asumsi atau prediksi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah asumsi model terlalu kuat, domainnya terlalu luas, atau variabelnya tidak menangkap faktor penting.</p>
  <h4>Poin bahasan</h4><p>Uraikan asumsi, cari skenario yang tampak termasuk domain, lalu periksa apakah aturan prediksi tetap berlaku. Contoh tandingan terhadap klaim umum cukup berupa satu kasus yang memenuhi syarat klaim tetapi menghasilkan keluaran berbeda [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh tandingan adalah kasus x dalam domain klaim yang membuat prediksi model M(x) tidak sesuai dengan hasil atau aturan konteks. Asumsi adalah kondisi yang diperlakukan berlaku saat model dibangun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis klaim dan asumsi secara eksplisit; cari x yang memenuhi domain; bandingkan M(x) dengan keadaan nyata; tentukan apakah kasus itu melanggar asumsi atau justru menunjukkan asumsi belum mencakup variasi penting. Jangan mengubah definisi setelah melihat hasil tanpa mencatat revisinya [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Model “setiap pasangan dari 4 orang berjabat tangan tepat sekali” memprediksi 6 jabat tangan. Jika dua orang tidak dapat bertemu, jumlah aktual paling banyak 5; skenario ini melanggar asumsi bahwa semua pasangan berinteraksi. Jawaban: rumus kombinasi tidak otomatis salah, tetapi penerapannya pada kejadian nyata memerlukan asumsi yang tidak terpenuhi. Latihan inti: cari skenario yang menggagalkan model “setiap simpul terhubung ke semua simpul lain” dalam jaringan pertemanan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menilai kecocokan asumsi dan representasi, bukan menyusun teori empiris atau mengukur peluang terjadinya skenario [S3][S6].</p>
  <h4>Keterkaitan</h4><p>Contoh tandingan membantu menilai definisi relasi dan graf [S3][S7] serta mengungkap kondisi yang tidak tercatat dalam formulasi masalah [S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu pengecualian yang melanggar asumsi sebagai bantahan terhadap model bersyarat, atau mengabaikan kasus yang termasuk domain hanya karena tidak sesuai prediksi.</p>
  </details>
  <details>
  <summary><h3>E. Memutuskan kapan model harus direvisi ulang</h3></summary>
  <p><strong>Catatan:</strong> Revisi diperlukan ketika ketidakcocokan menunjukkan masalah pada domain, asumsi, variabel, atau aturan representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kesalahan hitung setempat dari ketidakcocokan struktural yang menuntut perumusan ulang model.</p>
  <h4>Poin bahasan</h4><p>Periksa apakah data masukan dan perhitungan benar; telusuri sumber selisih; tentukan apakah asumsi dapat dipertahankan dengan mempersempit domain atau perlu diganti. Revisi dapat berupa penambahan variabel, perubahan relasi, penyesuaian kondisi awal, atau pernyataan batas penggunaan yang lebih tegas [S3][S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Revisi model adalah perubahan terdokumentasi pada definisi, domain, asumsi, atau pemetaan dari konteks ke struktur diskret. Validasi terbatas pada kasus uji yang diperiksa dan tidak menjamin kesesuaian universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan keputusan: verifikasi masukan dan operasi; ulangi pemeriksaan kasus batas serta simulasi kecil; klasifikasikan selisih sebagai kesalahan hitung, pelanggaran asumsi, atau kekurangan representasi; revisi bagian yang terdampak; lalu uji kembali kasus lama dan baru. Jika kegagalan hanya terjadi di luar domain yang dinyatakan, pertegas batas pemakaian alih-alih memperluas klaim [S3][S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Model lengkap untuk 4 orang memprediksi 6 pasangan; pencatatan kejadian menemukan hanya 5 karena satu pasangan tidak berinteraksi. Jawaban: jika yang dimodelkan adalah semua pasangan yang mungkin, model tetap sesuai; jika yang dimodelkan adalah jabat tangan aktual, revisi relasi atau tambahkan batasan interaksi. Latihan inti: tentukan apakah model perlu direvisi atau hanya domainnya dipersempit ketika asumsi “setiap pasangan bertemu” tidak berlaku pada sebagian hari.</p>
  <h4>Batas Cakupan</h4><p>Keputusan revisi berhenti pada formulasi dan validasi struktur diskret; optimasi, analisis kompleksitas, dan pemecahan model menjadi cakupan rumpun lain [S1][S2][S5].</p>
  <h4>Keterkaitan</h4><p>Revisi dapat mengubah fungsi atau relasi yang dirumuskan [S3][S6], kondisi awal persamaan beda [S5], maupun struktur kombinatorial yang digunakan [S1][S7].</p>
  <h4>Kesalahan umum</h4><p>Merevisi rumus tanpa mengidentifikasi sumber ketidakcocokan, mempertahankan asumsi yang telah dilanggar, atau memperluas klaim berdasarkan sedikit kasus yang cocok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kriteria Memilih Struktur Model yang Tepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu memilih struktur diskret berdasarkan jenis pertanyaan dan bukti yang tersedia pada kasus. Fokusnya ialah perumusan, asumsi, dan pemeriksaan model, bukan teknik penyelesaian graf, penghitungan, atau rekursi.</p>
  <details>
  <summary><h3>A. Membedakan pertanyaan banyak cara, struktur keterhubungan, dan evolusi tahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan model berdasarkan apakah kasus menanyakan jumlah kemungkinan, hubungan antarobjek, atau perubahan keadaan bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pertanyaan kasus ke struktur penghitungan, graf atau relasi, maupun rekursi dengan menyatakan objek, keadaan, dan keluaran yang dimaksud.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan “berapa banyak pilihan?” mengarah pada penghitungan; “siapa terhubung, bertentangan, atau bergantung pada siapa?” mengarah pada graf atau relasi; “bagaimana keadaan tahap berikutnya ditentukan?” mengarah pada rekursi. Satu kasus dapat memerlukan lebih dari satu struktur jika pertanyaannya berbeda [S1][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan objek \(V\) memuat entitas yang diamati. Relasi \(R\subseteq V\times V\) menyatakan pasangan yang memenuhi aturan tertentu; graf \(G=(V,E)\) menyatakan keterhubungan; keadaan tahap \(t\) ditulis \(x_t\); banyaknya objek yang memenuhi syarat ditulis \(N\) [S3][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan dahulu keluaran yang diminta: nilai \(N\), struktur \(E\) atau \(R\), atau hubungan transisi \(x_{t+1}=f(x_t,\ldots)\). Catat unit hitung, arti simpul dan sisi, atau arti indeks tahap; periksa apakah representasi mempertahankan seluruh syarat kasus [S1][S4][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: menu menawarkan 2 minuman dan 3 kudapan; bila satu dari tiap jenis dipilih, banyak pasangan pilihan \(N=2\cdot3=6\). Jawaban: pertanyaan jumlah pasangan memakai penghitungan, sedangkan pertanyaan “minuman mana cocok dengan kudapan mana?” memerlukan relasi pasangan. Latihan inti: untuk tugas berprasyarat yang berubah setiap minggu, tentukan keluaran dan struktur yang sesuai tanpa menghitung urutan pelaksanaannya.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan pilihan struktur dan asumsi; rumus penghitungan lanjut, algoritme graf, dan penyelesaian rekursi berada di luar cakupan bab [S1][S2][S5].</p>
  <h4>Keterkaitan</h4><p>Perbedaan ini menjadi dasar pemilihan graf konflik pada B, relasi prasyarat pada C, dan model perubahan tahap pada D [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua pertanyaan yang memuat kata “pilihan” sebagai penghitungan, padahal pilihan dapat dibatasi oleh konflik, ketergantungan, atau keadaan sebelumnya.</p>
  </details>
  <details>
  <summary><h3>B. Ciri kasus konflik dan pewarnaan yang mengarah ke graf</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan konflik antarpasangan sebagai sisi graf dan penugasan kategori sebagai warna simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan entitas dan konflik berpasangan dapat dimodelkan sebagai graf, serta menyatakan asumsi yang membuat model pewarnaan sahih.</p>
  <h4>Poin bahasan</h4><p>Gunakan simpul untuk objek yang diberi slot atau kategori, lalu hubungkan dua simpul jika keduanya tidak boleh menerima kategori yang sama. Contoh: ujian dengan peserta yang sama, pekerjaan yang memakai mesin sama pada waktu bersamaan, atau wilayah bertetangga yang harus dibedakan [S3][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Graf konflik tak berarah \(G=(V,E)\) memiliki \(uv\in E\) tepat ketika objek \(u\) dan \(v\) berkonflik. Penugasan kategori adalah fungsi \(c:V\to C\); syaratnya \(c(u)\ne c(v)\) untuk setiap \(uv\in E\) [S3][S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan unit simpul dan arti satu kategori, lalu tetapkan kriteria konflik secara eksplisit. Tambahkan sisi untuk setiap pasangan yang memenuhi kriteria; periksa apakah konflik benar-benar simetris dan apakah konflik bergantung pada waktu atau sumber daya tambahan yang belum dimodelkan [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tiga ujian \(A,B,C\) memiliki peserta bersama pada pasangan \(AB\) dan \(BC\), tetapi tidak pada \(AC\); maka \(V=\{A,B,C\}\) dan \(E=\{AB,BC\}\), sehingga jumlah sisi adalah 2. Jawaban: ujian \(A\) dan \(C\) tidak diwajibkan berbeda slot oleh graf ini. Latihan inti: rumuskan simpul dan sisi untuk empat pekerjaan yang berbagi satu mesin pada pasangan tertentu.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada pembentukan graf konflik dan syarat pewarnaan; pencarian jumlah warna minimum atau algoritme penjadwalan bukan tujuan subbab ini [S2][S7].</p>
  <h4>Keterkaitan</h4><p>Graf konflik dapat disandingkan dengan relasi prasyarat pada C atau direpresentasikan sebagai matriks ketetanggaan pada E [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Membuat sisi hanya karena dua objek tampak berkaitan, tanpa menetapkan aturan konflik; atau memakai graf tak berarah ketika hubungan sebenarnya berarah.</p>
  </details>
  <details>
  <summary><h3>C. Ciri kasus penjadwalan berurutan yang mengarah ke DAG atau relasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan prasyarat berarah dari konflik simetris ketika memodelkan urutan pekerjaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih relasi atau graf berarah untuk menyatakan bahwa satu kegiatan harus mendahului kegiatan lain, serta mengenali asumsi konsistensi urutannya.</p>
  <h4>Poin bahasan</h4><p>Jika \(u\) harus selesai sebelum \(v\) dimulai, catat hubungan berarah \(u\to v\). Model ini berbeda dari graf konflik: arah menyatakan prasyarat, sedangkan sisi konflik menyatakan larangan berlangsung bersamaan atau menerima kategori sama [S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi prasyarat \(R\subseteq V\times V\) memuat \((u,v)\) bila \(u\) mendahului \(v\). Graf berarah asiklik (DAG) \(D=(V,A)\) adalah graf berarah tanpa siklus berarah; DAG sesuai untuk prasyarat yang tidak saling mengharuskan kembali [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap prasyarat sebagai busur \(u\to v\). Periksa makna arah, kelengkapan pasangan prasyarat, serta ada tidaknya siklus; siklus menunjukkan prasyarat saling bertentangan atau asumsi kasus perlu ditinjau, bukan urutan yang dapat langsung diterapkan [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kegiatan \(A\) mendahului \(B\), dan \(B\) mendahului \(C\); busurnya \(A\to B\) dan \(B\to C\), berjumlah 2, dan relasi prasyarat juga menyiratkan \(A\) mendahului \(C\). Jawaban: model awal adalah DAG tanpa siklus. Latihan inti: periksa konsistensi prasyarat \(P\to Q\), \(Q\to R\), dan \(R\to P\), lalu jelaskan implikasinya bagi asumsi kasus.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memformulasikan dan memeriksa prasyarat, bukan menentukan jadwal optimal atau mengajarkan prosedur pengurutan graf [S2].</p>
  <h4>Keterkaitan</h4><p>Relasi berarah dapat dipasangkan dengan graf konflik jika kegiatan juga berbagi sumber daya; keduanya menjawab syarat yang berbeda [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Mengganti arah prasyarat dengan sisi tak berarah sehingga informasi “harus lebih dahulu” hilang, atau mengabaikan siklus yang menandakan ketidakselarasan.</p>
  </details>
  <details>
  <summary><h3>D. Ciri kasus transisi periodik yang mengarah ke rekursi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengenali keadaan bertahap ketika aturan pembaruan dan pola berkala perlu dinyatakan secara diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan keadaan pada indeks tahap dan aturan transisinya, serta menyatakan informasi awal dan asumsi periodisitas secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Rekursi sesuai ketika keadaan tahap berikutnya ditentukan oleh keadaan tahap sebelumnya atau sejumlah tahap terdahulu. Periodisitas dapat berada pada aturan transisi, masukan, atau keadaan; ketiganya tidak boleh disamakan tanpa pemeriksaan [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan keadaan \((x_t)_{t\ge0}\) mengikuti aturan \(x_{t+1}=F_t(x_t,\ldots,x_{t-r+1})\), dengan \(r\) banyak tahap terdahulu yang diperlukan. Aturan periodik berperiode \(p\) memenuhi \(F_{t+p}=F_t\); nilai awal harus diberikan agar model terdefinisi [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apa yang menjadi keadaan \(x_t\), satuan tahap, ketergantungan masa lalu, nilai awal, dan apakah aturan berulang setiap \(p\) tahap. Uji beberapa transisi awal terhadap deskripsi kasus; jangan menyimpulkan keadaan berulang hanya karena aturannya periodik [S1][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: lampu berganti keadaan setiap tahap menurut \(x_{t+1}=1-x_t\), dengan \(x_0=0\); diperoleh \(x_1=1\), \(x_2=0\), sehingga dua transisi pertama konsisten dengan aturan. Jawaban: aturan deterministik ini berulang dengan periode 2 untuk keadaan tersebut. Latihan inti: rumuskan aturan untuk giliran kerja yang berganti menurut pola tiga tahap dan nyatakan nilai awal yang dibutuhkan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada formulasi dan pemeriksaan aturan beda diskret; penyelesaian umum persamaan beda berada di luar cakupan [S5].</p>
  <h4>Keterkaitan</h4><p>Keadaan dan transisi dapat direpresentasikan pula sebagai simpul dan busur graf berarah, sedangkan indeks tahap menegaskan urutan waktu [S3][S5].</p>
  <h4>Kesalahan umum</h4><p>Tidak menyatakan nilai awal, mencampur indeks tahap dengan waktu kontinu, atau menganggap periodisitas masukan otomatis menjamin periodisitas semua besaran yang diamati.</p>
  </details>
  <details>
  <summary><h3>E. Menyandingkan dua representasi berbeda untuk kasus yang sama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa satu kasus dapat memiliki representasi berbeda yang menonjolkan aspek berlainan tanpa mengubah fakta dasarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua representasi dengan memeriksa kesetaraan makna, informasi yang dipertahankan, dan batas tiap representasi.</p>
  <h4>Poin bahasan</h4><p>Graf dapat disajikan sebagai daftar sisi atau matriks ketetanggaan; prasyarat dapat ditulis sebagai relasi pasangan atau diagram berarah. Pilihan bentuk bergantung pada pertanyaan dan ukuran informasi yang perlu dibaca, bukan pada tampilan semata [S3][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana tak berarah dengan simpul \(v_1,\ldots,v_n\), matriks ketetanggaan \(A\) memiliki \(A_{ij}=1\) jika \(v_iv_j\in E\), dan 0 jika tidak. Matriksnya simetris dan diagonalnya nol; daftar sisi mencatat pasangan yang bertetangga [S3][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun kedua representasi dari himpunan simpul dan aturan sisi yang sama. Cocokkan setiap entri \(A_{ij}\) dengan keanggotaan \(v_iv_j\) dalam daftar sisi, lalu periksa simetri, diagonal, dan apakah tidak ada sisi yang terlewat [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: graf dengan \(V=\{A,B,C\}\) dan \(E=\{AB,BC\}\) memiliki matriks ketetanggaan \(\begin{pmatrix}0&amp;1&amp;0\\1&amp;0&amp;1\\0&amp;1&amp;0\end{pmatrix}\); jumlah entri bernilai 1 adalah 4, yaitu dua kali jumlah sisi. Jawaban: daftar sisi memuat 2 pasangan, sementara matriks merekam kedua arah ketetanggaan. Latihan inti: ubah relasi prasyarat \(P\to Q\), \(P\to R\) menjadi daftar busur dan matriks ketetanggaan berarah.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini menilai kesetaraan representasi dan keterbacaan, bukan efisiensi algoritme atau operasi matriks [S2][S3].</p>
  <h4>Keterkaitan</h4><p>Representasi alternatif membantu memeriksa graf konflik B dan relasi prasyarat C, serta dapat memperjelas keadaan transisi D [S3][S5].</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua gambar setara hanya karena bentuknya mirip, padahal label simpul, arah busur, atau definisi konflik berbeda.</p>
  </details>
  <details>
  <summary><h3>F. Checklist triase pemilihan model satu menit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum pertanyaan cepat untuk memilih dan memeriksa model sebelum analisis dilanjutkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan keputusan awal yang dapat dipertanggungjawabkan tentang struktur diskret yang mewakili pertanyaan kasus.</p>
  <h4>Poin bahasan</h4><p>Triase dimulai dari keluaran yang diminta, lalu menguji apakah objek dihitung, pasangan keterhubungan atau konflik dicatat, prasyarat berarah diperlukan, atau keadaan berubah menurut tahap. Jika lebih dari satu jenis syarat hadir, gunakan representasi terpisah dan nyatakan hubungan antarmodel [S1][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist adalah urutan pemeriksaan: keluaran; unit objek; aturan pasangan; arah hubungan; indeks tahap dan keadaan; asumsi; serta uji konsistensi. Notasi yang dipilih harus mempunyai arti tetap pada seluruh model [S3][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam satu menit: (1) tulis pertanyaan keluaran; (2) tetapkan objek dan satuannya; (3) pilih penghitungan untuk jumlah, graf/relasi untuk pasangan, atau rekursi untuk transisi; (4) nyatakan asumsi dan nilai awal bila perlu; (5) uji satu contoh kecil dan cari konflik, arah yang terbalik, atau siklus tak terduga [S1][S3][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tiga tugas \(A,B,C\), dengan \(A\) mendahului \(B\) dan \(B\) bertentangan dengan \(C\); model awal memuat satu busur prasyarat dan satu sisi konflik. Jawaban: satu struktur saja tidak cukup karena syaratnya berbeda; hitungan relasi yang dicatat adalah 2 pasangan terikat, tetapi hanya satu di antaranya berarah. Latihan inti: terapkan lima langkah triase pada proses produksi dengan urutan tahap, batas kapasitas, dan keluaran berupa jumlah susunan yang sah.</p>
  <h4>Batas Cakupan</h4><p>Checklist memberi keputusan awal, bukan jaminan model lengkap; verifikasi domain dan konsekuensi asumsi tetap diperlukan. Penghitungan susunan dan penyelesaian kendala tidak dikerjakan di sini [S1][S2].</p>
  <h4>Keterkaitan</h4><p>Checklist menyatukan pembedaan struktur A, graf konflik B, prasyarat C, transisi D, dan pemeriksaan representasi E [S3][S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Memilih model dari kata kunci tanpa mendefinisikan objek dan aturan, atau meneruskan analisis sebelum menguji bahwa model mempertahankan syarat kasus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perumusan Model Penjadwalan dan Konflik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan konflik, prasyarat, slot, ruang, dan ketersediaan staf sebagai objek diskret dengan asumsi yang dinyatakan secara eksplisit. Bab ini tidak membahas teknik untuk menyelesaikan optimasi jadwal atau siklus pemodelan kontinu.</p>
  <details>
  <summary><h3>A. Memodelkan konflik jadwal ujian menjadi graf konflik</h3></summary>
  <p><strong>Catatan:</strong> Konflik ujian direpresentasikan sebagai ketetanggaan antara ujian yang tidak boleh berlangsung bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah data peserta ujian menjadi graf yang menyatakan pasangan ujian yang memerlukan waktu berbeda.</p>
  <h4>Poin bahasan</h4><p>Tetapkan satu simpul untuk setiap ujian; hubungkan dua simpul jika sedikitnya seorang peserta mengikuti kedua ujian. Asumsikan daftar peserta lengkap dan semua ujian berdurasi serta berjangka waktu seragam, kecuali dinyatakan lain [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Graf konflik sederhana tak berarah \(G=(V,E)\), dengan \(V\) himpunan ujian dan \(E=\{\{u,v\}:P(u)\cap P(v)\ne\varnothing\}\); \(P(u)\) adalah himpunan peserta ujian \(u\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap pasangan ujian berbeda \(u,v\), masukkan \(\{u,v\}\) ke \(E\) tepat ketika \(P(u)\cap P(v)\ne\varnothing\). Slot \(s:V\to T\) harus memenuhi \(s(u)\ne s(v)\) untuk setiap \(\{u,v\}\in E\); rumus ini menyatakan kendala model, bukan prosedur pencarian jadwal [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: \(P(A)=\{1,2\}\), \(P(B)=\{2,3\}\), dan \(P(C)=\{4\}\). Maka \(V=\{A,B,C\}\), \(E=\{\{A,B\}\}\), dan jumlah konflik adalah 1. Jawaban: hanya A dan B wajib berbeda slot. Latihan inti: tentukan \(E\) untuk \(P(A)=\{1,2\}\), \(P(B)=\{2,3\}\), \(P(C)=\{1,3\}\).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada pembentukan graf dan kendala slot; teknik pewarnaan graf atau optimasi jumlah slot tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Model ini memasok kendala konflik untuk subbab C dan menggunakan konsep graf diskret [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dua ujian hanya karena memiliki pengajar atau ruang yang sama, padahal definisi konflik peserta belum mencakup faktor tersebut; faktor tambahan harus dinyatakan sebagai asumsi atau kendala terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Memodelkan ketergantungan tugas proyek menjadi relasi urutan parsial</h3></summary>
  <p><strong>Catatan:</strong> Ketergantungan tugas dinyatakan sebagai relasi prasyarat yang menuntut urutan, tanpa menganggap semua pasangan tugas dapat dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merepresentasikan prasyarat proyek secara tepat agar tugas yang bergantung tidak dijadwalkan sebelum prasyaratnya.</p>
  <h4>Poin bahasan</h4><p>Bedakan prasyarat langsung dari ketergantungan transitif, serta nyatakan asumsi bahwa penyelesaian prasyarat mendahului dimulainya tugas lanjutan [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan tugas \(T\), tulis \(a\prec b\) jika tugas \(a\) harus selesai sebelum \(b\) dimulai. Relasi urutan parsial bersifat irrefleksif dan transitif; tidak setiap pasangan tugas harus terkait [S3][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap prasyarat langsung sebagai pasangan \((a,b)\), lalu nyatakan kendala waktu \(f(a)\leq s(b)\), dengan \(s(b)\) waktu mulai dan \(f(a)\) waktu selesai. Jika durasi \(a\) adalah \(d(a)\), maka \(f(a)=s(a)+d(a)\); asumsi satuan waktu dan makna batas kesetaraan perlu ditetapkan [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tugas A berdurasi 2 hari dan B berdurasi 3 hari, dengan A prasyarat B. Jika \(s(A)=1\), maka \(f(A)=3\) dan kendala memberi \(s(B)\geq3\). Jawaban: B tidak boleh mulai sebelum hari ke-3 menurut konvensi waktu yang digunakan. Latihan inti: tuliskan kendala untuk C berdurasi 4 hari yang menjadi prasyarat D.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membentuk relasi dan kendala waktu; penjadwalan proyek optimal dan perhitungan lintasan kritis berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Relasi prasyarat menjadi masukan pemeriksaan siklus pada subbab E dan terkait dengan relasi serta urutan parsial [S3][S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa semua tugas harus berurutan total, padahal dua tugas yang tidak memiliki hubungan prasyarat dapat berjalan tanpa urutan relatif.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan kendala slot waktu dan kapasitas ruang</h3></summary>
  <p><strong>Catatan:</strong> Slot dan ruang dimodelkan sebagai sumber daya diskret dengan batas kapasitas yang eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat kelayakan waktu dan ruang untuk kegiatan yang jumlah pesertanya diketahui.</p>
  <h4>Poin bahasan</h4><p>Tentukan himpunan slot dan ruang, kapasitas setiap ruang, jumlah peserta, serta apakah kegiatan boleh dibagi. Asumsikan kapasitas ruang adalah batas jumlah peserta dan satu kegiatan menempati satu ruang pada satu slot [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(A\) himpunan kegiatan, \(T\) himpunan slot, \(R\) himpunan ruang, \(n_a\) jumlah peserta kegiatan \(a\), dan \(c_r\) kapasitas ruang \(r\). Variabel biner \(x_{atr}=1\) berarti kegiatan \(a\) ditempatkan pada slot \(t\) di ruang \(r\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kegiatan ditempatkan tepat sekali: \(\sum_{t\in T}\sum_{r\in R}x_{atr}=1\). Ruang harus cukup: \(x_{atr}=1\Rightarrow n_a\leq c_r\). Untuk setiap pasangan kegiatan yang berbenturan dan ruang \(r\), nyatakan \(\sum_a x_{atr}\leq1\) pada slot yang sama; ketaksamaan ini mengasumsikan ruang tidak dapat dipakai bersamaan [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kegiatan berpeserta 28 orang memiliki pilihan ruang berkapasitas 24 dan 30. Kendala kapasitas menolak ruang pertama karena \(28&gt;24\), sedangkan ruang kedua memenuhi \(28\leq30\). Jawaban: hanya ruang berkapasitas 30 yang layak berdasarkan kapasitas. Latihan inti: uji kelayakan kegiatan 35 peserta pada ruang berkapasitas 30 dan 40.</p>
  <h4>Batas Cakupan</h4><p>Model ini menyatakan kelayakan kapasitas dan penggunaan ruang, bukan strategi optimasi atau penyelesaian numerik jadwal.</p>
  <h4>Keterkaitan</h4><p>Kendala slot dapat digabungkan dengan sisi konflik pada subbab A dan relasi prasyarat pada subbab B [S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap ruang berkapasitas cukup menjamin seluruh jadwal layak, tanpa memeriksa benturan waktu, ketersediaan ruang, atau kebutuhan khusus kegiatan.</p>
  </details>
  <details>
  <summary><h3>D. Memetakan alokasi staf dengan syarat ketersediaan</h3></summary>
  <p><strong>Catatan:</strong> Penugasan staf dirumuskan sebagai pencocokan antara kebutuhan kegiatan dan staf yang tersedia pada slot terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan secara formal staf mana yang dapat ditugaskan tanpa melanggar ketersediaan dan kebutuhan minimum kegiatan.</p>
  <h4>Poin bahasan</h4><p>Catat staf yang memenuhi kualifikasi, slot ketersediaannya, dan jumlah staf yang dibutuhkan. Asumsikan setiap staf hanya dapat menangani paling banyak satu kegiatan pada satu slot, kecuali kapasitas ganda dinyatakan [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(S\) himpunan staf, \(A\) kegiatan, \(T\) slot, dan \(q_a\) kebutuhan staf kegiatan \(a\). Himpunan \(K_{at}\subseteq S\) berisi staf yang tersedia dan memenuhi kualifikasi untuk kegiatan \(a\) pada slot \(t\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan variabel biner \(y_{sat}\), bernilai 1 jika staf \(s\) ditugaskan ke kegiatan \(a\) pada slot \(t\). Batasi \(y_{sat}=0\) untuk \(s\notin K_{at}\); bila kegiatan \(a\) berlangsung pada \(t\), syarat kebutuhan adalah \(\sum_{s\in K_{at}}y_{sat}\geq q_a\). Untuk setiap staf dan slot, \(\sum_{a\in A}y_{sat}\leq1\) [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kegiatan X membutuhkan 2 staf; pada slot 1, hanya Rani dan Bima tersedia serta memenuhi kualifikasi. Maka jumlah staf yang dapat ditugaskan adalah 2 dan syarat \(2\geq q_X=2\) terpenuhi. Jawaban: kebutuhan X dapat dipenuhi pada slot tersebut. Latihan inti: tentukan apakah kebutuhan 3 staf dapat dipenuhi jika hanya dua staf yang tersedia dan memenuhi kualifikasi.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membentuk kendala penugasan; pemerataan beban, preferensi staf, dan optimasi alokasi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Alokasi staf menambahkan kendala sumber daya pada model slot dan ruang di subbab C [S2][S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menghitung staf yang tersedia tanpa memeriksa kualifikasi atau menugaskan staf yang sama ke dua kegiatan serentak.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa konsistensi jadwal terhadap potensi siklus prasyarat</h3></summary>
  <p><strong>Catatan:</strong> Siklus dalam relasi prasyarat menunjukkan tuntutan urutan yang saling bertentangan dan perlu diperiksa sebelum jadwal disusun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi prasyarat yang membuat tugas secara langsung atau tidak langsung mensyaratkan dirinya sendiri.</p>
  <h4>Poin bahasan</h4><p>Representasikan tugas sebagai simpul dan prasyarat langsung \(a\) sebelum \(b\) sebagai busur \(a\to b\). Nyatakan asumsi bahwa semua prasyarat wajib dipenuhi dan urutan waktu bersifat ketat [S2][S3][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus terarah adalah rangkaian busur \(v_1\to v_2\to\cdots\to v_k\to v_1\). Graf tanpa siklus terarah (DAG) tidak memiliki rangkaian semacam itu; relasi prasyarat yang konsisten membentuk urutan parsial [S2][S3][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap prasyarat sebagai busur dan periksa apakah terdapat lintasan berarah yang kembali ke simpul asal. Jika \(a\prec b\) dan \(b\prec a\), tuntutan waktu ketat memberi \(s(a)&lt;s(b)&lt;s(a)\), suatu kontradiksi. Temuan siklus menandai model yang perlu ditinjau; pemeriksaan ini bukan teknik penyusunan jadwal [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: prasyarat \(A\to B\), \(B\to C\), dan \(C\to A\) membentuk siklus dengan panjang 3. Jawaban: ketiga prasyarat tidak dapat dipenuhi sebagai urutan ketat karena \(s(A)&lt;s(B)&lt;s(C)&lt;s(A)\). Latihan inti: tentukan apakah busur \(A\to B\), \(A\to C\), dan \(B\to C\) membentuk siklus.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada diagnosis konsistensi prasyarat; prosedur komputasional rinci untuk pencarian siklus dan penyelesaian ketergantungan tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini memvalidasi relasi pada subbab B sebelum kendala waktu dan sumber daya subbab C dan D diterapkan [S2][S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap lintasan sebagai siklus, atau mengabaikan bahwa siklus dapat terbentuk melalui beberapa prasyarat tidak langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perumusan Model Persediaan dan Kapasitas Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan persediaan sebagai keadaan diskrit yang berubah karena penerimaan dan permintaan, dengan asumsi waktu dan satuan yang dinyatakan eksplisit. Bab ini membatasi diri pada struktur, kendala, serta pemeriksaan model deterministik; teknik optimasi dan pemodelan peluang tidak dibahas.</p>
  <details>
  <summary><h3>A. Memodelkan stok harian sebagai rekursi masuk-keluar diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membentuk persamaan perubahan stok harian dengan urutan penerimaan dan permintaan yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan persamaan rekursif yang menghubungkan stok akhir satu hari dengan stok, penerimaan, dan permintaan pada hari berikutnya.</p>
  <h4>Poin bahasan</h4><p>Tentukan indeks hari, satuan barang, waktu pencatatan stok, serta apakah penerimaan terjadi sebelum permintaan. Asumsikan tidak ada barang rusak, retur, atau kekurangan yang belum dipenuhi; asumsi ini perlu dinyatakan sebelum memakai persamaan ( [S3], [S4], [S6] ).</p>
  <h4>Definisi &amp; notasi</h4><p><em>I<sub>t</sub></em> adalah stok pada akhir hari ke-<em>t</em>, <em>Q<sub>t</sub></em> penerimaan selama hari itu, dan <em>D<sub>t</sub></em> permintaan hari itu. Semua variabel berupa bilangan bulat taknegatif dalam satuan barang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan penerimaan masuk sebelum permintaan dan seluruh permintaan terpenuhi, gunakan <em>I<sub>t</sub> = I<sub>t−1</sub> + Q<sub>t</sub> − D<sub>t</sub></em>. Periksa bahwa <em>I<sub>t−1</sub> + Q<sub>t</sub> ≥ D<sub>t</sub></em>; jika tidak, asumsi pemenuhan penuh tidak berlaku dan perlu model kekurangan tersendiri. Bentuk rekursi dan indeks waktu selaras dengan pemodelan diskret pada [S1], [S3], dan [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: stok akhir kemarin 12 unit, penerimaan hari ini 5 unit, dan permintaan 9 unit, sehingga <em>I<sub>t</sub> = 12 + 5 − 9 = 8</em>. Jawaban: stok akhir 8 unit dan syarat pemenuhan terpenuhi. Latihan inti: tulis rekursi untuk penerimaan 3 unit dan permintaan 11 unit saat stok awal 6 unit; nyatakan apakah model pemenuhan penuh konsisten.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan persamaan stok dan asumsi transaksinya, bukan menentukan jadwal pemesanan terbaik atau menyelesaikan optimasi persediaan.</p>
  <h4>Keterkaitan</h4><p>Rekursi ini menjadi dasar kendala kapasitas pada subbab B dan pemeriksaan neraca pada subbab E; notasi rekursif terkait dengan [S1] dan [S5].</p>
  <h4>Kesalahan umum</h4><p>Mencampur stok awal dan akhir hari, mengurangkan permintaan sebelum mencatat penerimaan tanpa menyatakan urutannya, atau meneruskan stok negatif seolah-olah seluruh permintaan telah dipenuhi.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun kendala batas gudang maksimum dan titik pesan ulang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatakan kapasitas gudang dan aturan pemicu pesan ulang sebagai kendala atau kondisi diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan batas fisik penyimpanan dari ambang kebijakan yang memicu pemesanan.</p>
  <h4>Poin bahasan</h4><p>Nyatakan kapasitas maksimum, stok yang dihitung terhadap kapasitas, waktu tunggu pemasok, dan dasar pengukuran titik pesan ulang. Jika barang yang sedang dipesan diperhitungkan, gunakan posisi persediaan, bukan stok fisik saja ([S2], [S3], [S4]).</p>
  <h4>Definisi &amp; notasi</h4><p><em>K</em> adalah kapasitas maksimum gudang, <em>r</em> titik pesan ulang, dan <em>P<sub>t</sub></em> posisi persediaan pada waktu <em>t</em>, yaitu stok tersedia ditambah pesanan yang belum diterima dikurangi kekurangan tertunda bila modelnya memakai backlog.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kendala fisik adalah <em>0 ≤ I<sub>t</sub> ≤ K</em>. Aturan pemicu dapat ditulis <em>P<sub>t</sub> ≤ r</em> untuk mengajukan pesanan. Dalam model deterministik dengan permintaan harian tetap <em>d</em> dan waktu tunggu <em>L</em> hari, ambang sederhana untuk menutup permintaan selama waktu tunggu ialah <em>r = dL</em>; rumus ini bukan jaminan ketika permintaan atau waktu tunggu bervariasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kapasitas 40 unit, stok fisik 18 unit, pesanan tertunda 6 unit, dan ambang posisi persediaan 25 unit. Maka <em>P = 18 + 6 = 24 ≤ 25</em>, sehingga kondisi pesan ulang aktif; kapasitas tetap diperiksa terhadap stok fisik 18 unit. Jawaban: pemicu aktif dan stok fisik berada di bawah kapasitas. Latihan inti: untuk <em>d = 4</em> unit per hari dan <em>L = 3</em> hari, hitung ambang sederhana dan jelaskan asumsi yang diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Penetapan ambang dibahas sebagai formulasi kebijakan, bukan sebagai analisis biaya atau penentuan parameter optimal.</p>
  <h4>Keterkaitan</h4><p>Kendala kapasitas melengkapi rekursi stok pada subbab A; konsep relasi dan kendala diskret terkait dengan [S3], [S4], dan [S6].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kapasitas gudang dengan titik pesan ulang, menghitung pesanan tertunda sebagai stok fisik, atau mengabaikan waktu tunggu ketika menafsirkan ambang.</p>
  </details>
  <details>
  <summary><h3>C. Memodelkan permintaan bertingkat dan biaya simpan per periode</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merepresentasikan permintaan yang berubah menurut periode dan biaya simpan berdasarkan aturan pencatatan yang eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun indeks permintaan dan komponen biaya simpan tanpa menganggap permintaan sama pada setiap periode.</p>
  <h4>Poin bahasan</h4><p>Kelompokkan periode yang memiliki tingkat permintaan sama, atau tetapkan permintaan tersendiri untuk setiap periode. Nyatakan apakah biaya dikenakan pada stok awal atau stok akhir periode dan apakah tarifnya tetap atau berubah ([S1], [S3], [S7]).</p>
  <h4>Definisi &amp; notasi</h4><p><em>D<sub>t</sub></em> adalah permintaan periode <em>t</em>, <em>h<sub>t</sub></em> biaya simpan per unit untuk periode itu, dan <em>I<sub>t</sub></em> stok akhir. Tarif dinyatakan dalam satuan biaya per unit per periode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Modelkan permintaan bertingkat dengan <em>D<sub>t</sub> = d<sub>j</sub></em> untuk periode <em>t</em> dalam kelompok <em>j</em>. Jika biaya dikenakan pada stok akhir, tulis <em>C<sub>t</sub> = h<sub>t</sub>I<sub>t</sub></em> dan total biaya simpan <em>C = Σ<sub>t=1</sub><sup>T</sup> h<sub>t</sub>I<sub>t</sub></em>. Jangan mencampur definisi stok yang dikenai biaya dengan stok yang dipakai dalam rekursi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: permintaan dua periode berturut-turut adalah 4 dan 7 unit; stok akhir masing-masing 6 dan 3 unit, dengan tarif simpan 2 satuan biaya per unit per periode. Maka biaya simpan total <em>2(6) + 2(3) = 18</em>. Jawaban: 18 satuan biaya. Latihan inti: hitung biaya simpan untuk stok akhir 5, 2, dan 4 unit dengan tarif berturut-turut 1, 3, dan 2 satuan biaya per unit.</p>
  <h4>Batas Cakupan</h4><p>Perumusan biaya tidak mencakup pencarian kebijakan yang meminimalkan biaya maupun estimasi permintaan dari data.</p>
  <h4>Keterkaitan</h4><p>Permintaan per periode menjadi masukan rekursi pada subbab A dan dapat diuji melalui neraca subbab E; penjumlahan diskret terkait dengan [S1] dan [S7].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu angka permintaan untuk semua periode ketika tingkatnya berbeda, menghitung biaya pada stok yang tidak dinyatakan, atau menjumlahkan tarif dengan satuan yang tidak sepadan.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali kapan backlog atau kehilangan permintaan harus dipisahkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan permintaan tertunda dari permintaan yang hilang ketika stok tidak mencukupi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih variabel keadaan yang sesuai dengan cara kekurangan barang ditangani dalam kasus nyata.</p>
  <h4>Poin bahasan</h4><p>Backlog berarti permintaan yang belum terpenuhi tetap tercatat dan menunggu pemenuhan; kehilangan permintaan berarti bagian yang tidak terpenuhi tidak dibawa ke periode berikutnya. Kebijakan pemenuhan, urutan kedatangan, dan pencatatan permintaan harus dijelaskan ([S2], [S3], [S4]).</p>
  <h4>Definisi &amp; notasi</h4><p><em>H<sub>t</sub></em> adalah stok fisik tersedia, <em>B<sub>t</sub></em> backlog akhir periode, dan <em>X<sub>t</sub> = H<sub>t</sub> − B<sub>t</sub></em> posisi bersih. Stok fisik dan backlog tidak boleh digabung sebagai satu kuantitas yang tak dibedakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk backlog, gunakan neraca bersih <em>X<sub>t</sub> = X<sub>t−1</sub> + Q<sub>t</sub> − D<sub>t</sub></em>, lalu pisahkan <em>H<sub>t</sub> = max(X<sub>t</sub>, 0)</em> dan <em>B<sub>t</sub> = max(−X<sub>t</sub>, 0)</em>. Untuk kehilangan permintaan, definisikan pemenuhan <em>F<sub>t</sub> = min(H<sub>t−1</sub> + Q<sub>t</sub>, D<sub>t</sub>)</em>, kehilangan <em>L<sub>t</sub> = D<sub>t</sub> − F<sub>t</sub></em>, dan stok akhir <em>H<sub>t</sub> = H<sub>t−1</sub> + Q<sub>t</sub> − F<sub>t</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tersedia 5 unit, tidak ada penerimaan, dan permintaan 8 unit. Jawaban: pada backlog, stok fisik 0 dan backlog 3; pada kehilangan permintaan, stok fisik 0 dan kehilangan 3 tanpa kewajiban membawa kekurangan ke periode berikutnya. Latihan inti: tentukan variabel yang perlu dicatat untuk toko yang menolak pesanan ketika barang habis, lalu jelaskan apakah kekurangan periode ini mengubah permintaan periode depan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memisahkan struktur dua jenis kekurangan, tanpa memodelkan prioritas pelanggan, penalti, atau strategi pemenuhan.</p>
  <h4>Keterkaitan</h4><p>Pemisahan ini menentukan apakah persamaan sederhana subbab A tetap memadai; penggunaan relasi keadaan diskret terkait dengan [S3], [S4], dan [S6].</p>
  <h4>Kesalahan umum</h4><p>Mencatat backlog sebagai stok negatif tanpa menjelaskan artinya, menganggap kehilangan permintaan akan otomatis dipenuhi pada periode berikutnya, atau menghitung permintaan yang sama dua kali.</p>
  </details>
  <details>
  <summary><h3>E. Memverifikasi keseimbangan stok pada simulasi 4 periode</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguji konsistensi rekursi dan neraca kumulatif pada empat periode deterministik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa bahwa stok awal, penerimaan, permintaan, dan stok akhir seimbang pada setiap periode maupun secara keseluruhan.</p>
  <h4>Poin bahasan</h4><p>Gunakan data yang satuannya konsisten, hitung stok secara berurutan, dan pastikan permintaan dapat dipenuhi di setiap periode. Perbandingan rekursi lokal dengan neraca kumulatif membantu menemukan kesalahan indeks atau tanda ([S1], [S3], [S4]).</p>
  <h4>Definisi &amp; notasi</h4><p><em>I<sub>0</sub></em> adalah stok awal sebelum periode pertama; <em>Q<sub>t</sub></em> dan <em>D<sub>t</sub></em> adalah penerimaan dan permintaan periode <em>t</em>; <em>I<sub>t</sub></em> adalah stok akhir. Diasumsikan tidak ada backlog atau kehilangan permintaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap <em>t = 1, 2, 3, 4</em>, hitung <em>I<sub>t</sub> = I<sub>t−1</sub> + Q<sub>t</sub> − D<sub>t</sub></em> dan periksa <em>I<sub>t</sub> ≥ 0</em>. Setelah itu, cocokkan hasil dengan <em>I<sub>4</sub> = I<sub>0</sub> + ΣQ<sub>t</sub> − ΣD<sub>t</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: <em>I<sub>0</sub> = 10</em>, penerimaan empat periode berturut-turut 0, 8, 0, 5, dan permintaan 3, 6, 4, 7 unit. Jawaban: stok akhir berturut-turut 7, 9, 5, 3 unit; neraca kumulatif memberi <em>10 + 13 − 20 = 3</em>, sama dengan <em>I<sub>4</sub></em>. Latihan inti: gunakan data sama dengan penerimaan periode kedua 4 unit; hitung stok akhir setiap periode dan uji neraca kumulatif.</p>
  <h4>Batas Cakupan</h4><p>Simulasi ini merupakan pemeriksaan aritmetika model, bukan ramalan, optimasi, atau analisis ketidakpastian.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan menggunakan rekursi subbab A dan dapat diperluas dengan kendala kapasitas subbab B; penalaran urutan diskret dirujuk pada [S1], [S3], dan [S6].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan stok awal periode sebagai stok akhir, menjumlahkan penerimaan atau permintaan hanya untuk sebagian periode, dan tidak memeriksa stok negatif di tengah simulasi.</p>
  </details>
  <details>
  <summary><h3>F. Batas model deterministik tanpa variabilitas stokastik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatakan hal-hal yang tidak dapat disimpulkan dari model dengan masukan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pembacaan hasil deterministik sebagai jaminan ketika permintaan, waktu tunggu, atau penerimaan sebenarnya berubah-ubah.</p>
  <h4>Poin bahasan</h4><p>Model deterministik menetapkan nilai masukan tertentu untuk setiap periode dan menghasilkan lintasan stok yang bersyarat pada nilai tersebut. Ia tidak menyatakan peluang terjadinya permintaan, distribusi waktu tunggu, atau tingkat layanan; pembahasan peluang berada di luar batas buku ini ([S3], [S4], [S6]).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan deterministik ialah urutan nilai <em>(I<sub>0</sub>, I<sub>1</sub>, …, I<sub>T</sub>)</em> yang dihitung dari masukan tetap <em>(Q<sub>t</sub>, D<sub>t</sub>)</em>. Skenario adalah satu pilihan nilai masukan, bukan distribusi probabilitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung lintasan untuk masukan yang dinyatakan, lalu laporkan asumsi dan rentang penerapannya. Bila masukan dapat bervariasi, tandai hasil sebagai kondisional pada skenario; jangan menafsirkan satu lintasan sebagai nilai harapan atau jaminan stok aman. Pemodelan variasi stokastik memerlukan kerangka peluang tersendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: stok awal 10 unit, penerimaan 0, dan permintaan yang diasumsikan 4 unit per hari selama dua hari menghasilkan stok akhir <em>10 − 4 − 4 = 2</em> unit. Jawaban: 2 unit hanya untuk skenario permintaan tetap tersebut; hasil itu tidak menyatakan peluang stok habis. Latihan inti: sebutkan dua asumsi deterministik yang harus dicantumkan sebelum menggunakan hasil tersebut untuk menilai stok hari ketiga.</p>
  <h4>Batas Cakupan</h4><p>Analisis peluang, distribusi permintaan, simulasi stokastik, dan ukuran tingkat layanan tidak dibahas; semuanya berada di luar pemodelan deterministik bab ini.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membatasi interpretasi seluruh model pada subbab A–E; perbedaan struktur deterministik dan model diskret dibahas secara konseptual dalam [S3], [S4], dan [S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap skenario tetap sebagai ramalan pasti, menyebut stok positif sebagai bukti tingkat layanan tertentu, atau menyisipkan peluang tanpa mendefinisikan ruang hasil dan asumsi probabilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel Keputusan Pemilihan Model Diskret</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun cara memilih struktur diskret—penghitungan, graf, relasi, atau rekursi—berdasarkan masukan, asumsi, dan keluaran yang diminta. Bab ini membatasi diri pada perumusan serta pemeriksaan model, bukan teknik penyelesaian lanjut untuk struktur tersebut.</p>
  <details>
  <summary><h3>A. Menyusun matriks input masalah, struktur target, dan keluaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengubah deskripsi kasus menjadi matriks keputusan yang menghubungkan data, struktur matematis, dan hasil yang dicari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan format ringkas untuk memilih model tanpa mencampur data yang diketahui, asumsi, dan keluaran.</p>
  <h4>Poin bahasan</h4><p>Catat entitas, jumlah atau ukuran, hubungan, batasan, tahap waktu, serta bentuk keluaran. Cocokkan pola masalah: pilihan dan susunan mengarah ke penghitungan; keterhubungan atau rute mengarah ke graf; pasangan atau pemetaan mengarah ke relasi; keadaan berurutan yang bergantung pada keadaan sebelumnya mengarah ke rekursi [S1][S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan \(I\) untuk input, \(A\) untuk asumsi, \(M\) untuk struktur model, dan \(Y\) untuk keluaran. Satu baris matriks keputusan dapat ditulis \((I,A,M,Y,\text{data kurang})\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kolom: “ciri narasi”, “input terukur”, “asumsi”, “struktur target”, “keluaran”, “data yang belum ada”. Pilih \(M\) hanya jika struktur itu dapat merepresentasikan semua batasan yang relevan; tulis pemeriksaan konsistensi untuk setiap asumsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tiga titik layanan dan empat ruas penghubung diketahui; keluaran yang diminta ialah apakah semua titik saling terjangkau. Jawaban: input berupa himpunan 3 titik dan 4 ruas, target graf \(G=(V,E)\), keluaran sifat keterhubungan; data arah ruas perlu dicatat. Latihan inti: buat satu baris matriks untuk pembagian 12 barang identik ke 3 kotak.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memilih dan memeriksa representasi; algoritme pencarian lintasan, pembuktian keterhubungan, dan teknik menghitung berada di luar bab ini [S2][S7].</p>
  <h4>Keterkaitan</h4><p>Matriks menjadi dasar pemetaan narasi pada B dan pemeriksaan kelengkapan data pada D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua pasangan hubungan tak berarah, mengabaikan batasan kapasitas, atau menuliskan keluaran sebelum mendefinisikan input.</p>
  </details>
  <details>
  <summary><h3>B. Memetakan kata kunci narasi kasus ke simbol matematis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menerjemahkan istilah narasi menjadi objek dan relasi formal dengan arti yang dinyatakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah simbol dipilih hanya karena kemiripan kata, tanpa memeriksa makna operasionalnya.</p>
  <h4>Poin bahasan</h4><p>“setiap” dan “tepat satu” dapat menyatakan kuantifikasi atau keunikan; “terhubung” dapat menyatakan sisi graf atau relasi; “setelah” dan “bergantung pada” dapat menandakan urutan atau ketergantungan keadaan. Makna simbol harus ditetapkan dari konteks, bukan dari kata tunggal [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi biner \(R\subseteq X\times X\) menyatakan pasangan yang memenuhi hubungan tertentu. Graf \(G=(V,E)\) menyatakan simpul dan sisi; \(a_n\) dapat menyatakan nilai pada tahap ke-\(n\) dalam urutan diskret [S3][S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap frasa, tulis: entitas yang dirujuk, predikat atau hubungan, domain, dan syarat. Contoh: “akun \(x\) mengikuti akun \(y\)” menjadi \((x,y)\in R\), dengan arah pasangan ditetapkan eksplisit; jangan menyimpulkan simetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: \(X=\{A,B,C\}\), dan \(A\) mengikuti \(B\), \(B\) mengikuti \(C\); maka \(R=\{(A,B),(B,C)\}\) berisi 2 pasangan. Jawaban: relasi tersebut tidak menyatakan \((B,A)\) atau \((A,C)\) tanpa aturan tambahan. Latihan inti: formalkan “setiap tugas memiliki satu penanggung jawab” dengan himpunan tugas, orang, dan fungsi yang sesuai.</p>
  <h4>Batas Cakupan</h4><p>Fokusnya ialah penerjemahan dan ketepatan semantik, bukan penghitungan penutupan relasi atau analisis graf [S3][S6].</p>
  <h4>Keterkaitan</h4><p>Notasi hasil pemetaan mengisi kolom struktur target pada A dan menjadi bahan penentuan tahap pada C.</p>
  <h4>Kesalahan umum</h4><p>Mengubah “dapat” menjadi “harus”, menghilangkan arah hubungan, atau tidak menyebut domain simbol.</p>
  </details>
  <details>
  <summary><h3>C. Memisahkan kasus satu tahap dari multi-tahap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengenali apakah keluaran ditentukan dari satu konfigurasi atau dari rangkaian keadaan diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan apakah model memerlukan indeks tahap, keadaan antara, dan aturan transisi.</p>
  <h4>Poin bahasan</h4><p>Kasus satu tahap memiliki satu keputusan atau konfigurasi yang dinilai tanpa evolusi berurutan. Kasus multi-tahap memiliki keadaan \(x_n\) dan aturan yang menghubungkan tahap, misalnya melalui \(x_{n+1}=F(x_n,n)\); urutan kejadian saja belum cukup untuk membuktikan adanya ketergantungan [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan \(x_n\) ialah ringkasan kondisi pada tahap \(n\); aturan transisi \(F\) menetapkan keadaan berikutnya. Nilai awal \(x_0\) dan indeks tahap harus didefinisikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan apakah keluaran memerlukan riwayat atau tahap berikutnya. Jika tidak, modelkan satu konfigurasi. Jika ya, definisikan keadaan, kondisi awal, aturan transisi, dan batas tahap; periksa apakah keadaan cukup untuk menentukan transisi tanpa informasi tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: saldo awal 100 unit bertambah tetap 5 unit per periode; \(x_0=100\), \(x_{n+1}=x_n+5\), sehingga \(x_2=110\). Jawaban: ini model multi-tahap karena saldo tahap berikut bergantung pada tahap sebelumnya. Latihan inti: tentukan apakah penetapan satu jadwal rapat merupakan satu tahap atau multi-tahap, dan nyatakan asumsi yang diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini merumuskan urutan dan relasi rekursif, bukan membahas penyelesaian umum atau kestabilan persamaan beda [S5].</p>
  <h4>Keterkaitan</h4><p>Pembedaan tahap membantu memilih struktur pada A serta mengidentifikasi data riwayat yang mungkin kurang pada D.</p>
  <h4>Kesalahan umum</h4><p>Menyebut model multi-tahap hanya karena ada kata “waktu”, atau menulis rekursi tanpa nilai awal dan aturan transisi yang lengkap.</p>
  </details>
  <details>
  <summary><h3>D. Menandai kebutuhan data tambahan saat informasi soal belum lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mencatat kekurangan informasi yang dapat mengubah struktur model atau kesimpulannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan data yang hilang dari asumsi sementara dan menentukan pertanyaan klarifikasi yang relevan.</p>
  <h4>Poin bahasan</h4><p>Periksa domain, satuan atau ukuran, arah hubungan, batas kapasitas, aturan pengulangan, kondisi awal, horizon tahap, serta arti keluaran. Catat dampak tiap kekurangan: tidak berpengaruh, mengubah parameter, atau mengubah jenis model [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tandai data diketahui dengan \(K\), data belum diketahui dengan \(U\), dan asumsi eksplisit dengan \(A\). Status keluaran dapat dicatat sebagai pasti, bersyarat pada \(A\), atau belum dapat ditentukan dari \(K\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar \(U\); untuk setiap unsur, tulis pertanyaan klarifikasi dan konsekuensi jawabannya. Jangan mengganti data yang hilang dengan nilai rekaan. Bila memakai asumsi, nyatakan rentang berlakunya dan uji apakah perubahan asumsi mengubah representasi atau keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: soal menyebut 4 lokasi dan “beberapa rute”, tetapi tidak menyatakan arah atau jumlah rute; jawaban untuk model graf belum lengkap karena \(V\) diketahui dengan \(|V|=4\), sedangkan \(E\) dan sifat arah belum diketahui. Jawaban: minta daftar rute dan konfirmasi apakah rute dua arah. Latihan inti: tandai data kurang pada soal pembagian tugas yang tidak menyebut apakah seseorang boleh menerima lebih dari satu tugas.</p>
  <h4>Batas Cakupan</h4><p>Penandaan data kurang tidak mencakup inferensi statistik atau pengisian nilai menggunakan peluang [S3][S4].</p>
  <h4>Keterkaitan</h4><p>Daftar \(U\) melengkapi kolom “data yang belum ada” pada A dan mendukung uji skenario di E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan “tidak disebutkan” dengan “tidak ada”, atau menyajikan hasil bersyarat seolah-olah pasti.</p>
  </details>
  <details>
  <summary><h3>E. Menguji tabel keputusan pada tiga skenario lintas-domain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menguji konsistensi pemilihan model pada skenario kombinatorial, jaringan, dan proses berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah tabel keputusan membedakan struktur target dan menandai asumsi yang memengaruhi jawabannya.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap skenario, identifikasi input, target, keluaran, tahap, dan data tambahan; lalu nyatakan alasan pemilihan model. Skenario digunakan untuk validasi formulasi, bukan untuk mengajarkan algoritme penyelesaian [S1][S2][S5][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan \(\binom{n}{k}\) untuk banyak pilihan \(k\) objek dari \(n\) objek berbeda, \(G=(V,E)\) untuk graf, dan \(x_{n+1}=F(x_n)\) untuk transisi deterministik diskret [S1][S3][S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji berurutan: ekstrak frasa, nyatakan domain dan asumsi, pilih struktur, tentukan keluaran, lalu tandai data kurang. Tolak model jika gagal mewakili satu batasan yang dinyatakan dalam narasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: (1) memilih 2 dari 5 relawan tanpa urutan memberi \(\binom{5}{2}=10\) pilihan; (2) 4 simpang dengan ruas \(AB,BC,CD\) dimodelkan sebagai graf, tetapi keterjangkauan \(A\) ke \(D\) bersyarat pada ruas yang dianggap dua arah; (3) populasi awal 8 bertambah 2 per tahap, \(x_{n+1}=x_n+2\), sehingga \(x_3=14\). Jawaban: skenario pertama penghitungan, kedua graf dengan asumsi arah yang harus diperiksa, ketiga rekursi multi-tahap. Latihan inti: buat matriks keputusan untuk ketiga skenario, lalu ubah satu asumsi pada masing-masing dan jelaskan apakah target model berubah.</p>
  <h4>Batas Cakupan</h4><p>Contoh hanya menguji perumusan struktur diskret; metode menghitung pilihan secara umum, algoritme graf, dan penyelesaian rekursi berada di luar batas bab ini [S1][S2][S5][S7].</p>
  <h4>Keterkaitan</h4><p>Skenario menggabungkan matriks A, penerjemahan B, pembedaan tahap C, dan pencatatan ketidaklengkapan D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan \(\binom{n}{k}\) saat urutan atau pengulangan berpengaruh, menganggap graf tak berarah tanpa dasar, atau menghitung tahap rekursi dengan indeks awal yang keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum dalam Pemodelan Masalah Diskret</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengidentifikasi kekeliruan saat menerjemahkan kasus nyata menjadi penghitungan, graf, relasi, atau rekursi. Fokusnya adalah memperjelas objek, asumsi, batas, dan pemeriksaan model, bukan mengembangkan teknik penyelesaian lanjut [S3][S4][S6].</p>
  <details>
  <summary><h3>A. Mencampuradukkan model penghitungan dengan model urutan tanpa alasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pemilihan yang urutannya tidak relevan dari penempatan yang urutannya membedakan hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan apakah dua hasil yang hanya berbeda urutan harus dihitung sebagai hasil berbeda, dengan menyatakan asumsi identitas objek dan relevansi posisi [S1][S3][S7].</p>
  <h4>Poin bahasan</h4><p>Bedakan himpunan pilihan dari daftar berurutan; identifikasi apakah pertukaran dua objek mengubah hasil; tetapkan apakah pengulangan diperbolehkan sebelum memilih rumus.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi memilih k objek dari n tanpa membedakan urutan, dilambangkan C(n,k). Permutasi memilih dan menyusun k objek berbeda dari n, dilambangkan P(n,k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk objek berbeda tanpa pengulangan, C(n,k)=n!/[k!(n−k)!] dan P(n,k)=n!/(n−k)!. Prosedur: tulis apa yang dianggap satu hasil, uji apakah pertukaran posisi mengubahnya, lalu pilih model.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: memilih 2 dari 4 anggota untuk sebuah tim memberi C(4,2)=6 tim; menempatkan 2 dari 4 anggota pada jabatan berbeda memberi P(4,2)=12 penempatan. Jawaban: kedua model berbeda karena jabatan membedakan posisi. Latihan inti: tentukan model untuk memilih dua buku yang dipinjam sekaligus, lalu jelaskan asumsi urutannya. [S3][S7]</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemilihan model dan asumsi, bukan teknik lanjutan untuk menghitung kasus yang lebih kompleks.</p>
  <h4>Keterkaitan</h4><p>Model penghitungan terkait dengan kombinatorika dan prinsip pencacahan [S1][S7]; ketepatan interpretasi juga mendasari pemodelan diskret [S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan permutasi hanya karena data disebut “urutan”, tanpa memeriksa apakah perubahan posisi menghasilkan keluaran yang berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Lupa memasukkan kendala larangan atau kondisi batas nol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa larangan dan keadaan awal merupakan bagian dari model, bukan tambahan setelah hasil dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan himpunan objek yang dihitung mematuhi semua larangan dan nilai batas yang dinyatakan oleh konteks [S1][S3][S4].</p>
  <h4>Poin bahasan</h4><p>Terjemahkan larangan menjadi syarat formal; tentukan kondisi batas untuk rekursi; periksa apakah setiap kasus yang dihitung benar-benar mungkin.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan aₙ menyatakan banyaknya string biner panjang n tanpa dua angka 1 berurutan. Kondisi batas a₀=1 mewakili string kosong, sedangkan a₁=2 mewakili 0 dan 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n≥2, aₙ=aₙ₋₁+aₙ₋₂: string yang diawali 0 dilanjutkan string valid panjang n−1, sedangkan string yang diawali 1 harus dilanjutkan 0 lalu string valid panjang n−2. Catat larangan dan kondisi batas sebelum menggunakan relasi ini [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: a₂=a₁+a₀=2+1=3, yaitu 00, 01, 10; string 11 dilarang. Jawaban: ada 3 string valid, bukan 4 string biner tanpa kendala. Latihan inti: hitung a₃ dengan kondisi batas tersebut dan tuliskan string yang memenuhi larangan. [S3][S4]</p>
  <h4>Batas Cakupan</h4><p>Yang dibahas ialah representasi larangan dan kondisi batas; pembahasan teknik umum penyelesaian rekursi berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Model ini menghubungkan penghitungan dengan rekursi dan kondisi awal [S1][S5]; contoh relasi diskret dan representasinya juga dibahas dalam [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menghitung semua string tanpa menyaring string terlarang, atau menetapkan a₀=0 padahal ada tepat satu string kosong.</p>
  </details>
  <details>
  <summary><h3>C. Salah arah panah pada graf berarah untuk relasi prasyarat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan konvensi arah panah secara eksplisit agar graf prasyarat tidak menyatakan ketergantungan yang terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah pernyataan prasyarat menjadi graf berarah dengan arti simpul dan arah sisi yang dinyatakan serta diperiksa [S2][S3][S4].</p>
  <h4>Poin bahasan</h4><p>Tentukan apakah simpul menyatakan mata kuliah; definisikan arti sisi; uji arah dengan membaca sisi sebagai kalimat dan memeriksa konsistensinya terhadap prasyarat.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf berarah G=(V,E) memiliki himpunan simpul V dan sisi E⊆V×V. Dengan konvensi “prasyarat → mata kuliah”, sisi (u,v) menyatakan bahwa u harus diselesaikan sebelum v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap pernyataan “u adalah prasyarat bagi v”, masukkan (u,v) ke E. Setelah membangun graf, baca tiap sisi sebagai “u mendahului v” dan pastikan tidak muncul siklus jika seluruh relasi memang menyatakan urutan prasyarat yang harus dipenuhi [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika Matematika Diskret adalah prasyarat bagi Algoritma, sisi yang benar ialah Diskret → Algoritma; kedua mata kuliah memberi 2 simpul dan 1 sisi. Jawaban: panah berawal dari prasyarat dan berakhir pada mata kuliah yang bergantung padanya. Latihan inti: gambarkan sisi untuk “Aljabar harus lulus sebelum Kalkulus” dan jelaskan maknanya. [S2][S4]</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan representasi dan pemeriksaan arah; algoritma pengurutan topologis dan penerapannya tidak dikembangkan di sini.</p>
  <h4>Keterkaitan</h4><p>Graf merepresentasikan relasi ketergantungan; definisi graf dan relasi terkait dibahas dalam [S2][S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menggambar mata kuliah sebagai panah menuju prasyarat tanpa mendefinisikan konvensi, sehingga graf dibaca berlawanan dengan maksud kalimat.</p>
  </details>
  <details>
  <summary><h3>D. Menuliskan indeks awal rekursi yang meleset satu periode</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengharuskan indeks, definisi besaran, dan nilai awal selaras dengan periode yang benar-benar diamati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pergeseran indeks ketika menerjemahkan pengamatan berperiode menjadi relasi rekursi dan kondisi awal [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Tetapkan arti aₙ dan titik awal n; cocokkan setiap suku pada relasi dengan periode pengamatan; hitung beberapa suku awal untuk menguji konsistensi.</p>
  <h4>Definisi &amp; notasi</h4><p>aₙ menyatakan nilai pada periode ke-n. Jika periode pertama diberi indeks 0, nilai pertama adalah a₀; jika diberi indeks 1, nilai pertama adalah a₁. Kedua konvensi dapat digunakan, tetapi tidak boleh dicampur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk aₙ=2aₙ₋₁ dengan a₀=3, indeks n berlaku untuk n≥1. Prosedur pemeriksaan: tulis nilai awal beserta label periodenya, substitusikan satu langkah, lalu cocokkan hasil dengan periode berikutnya [S1][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: a₁=2a₀=6, a₂=12, dan a₃=24. Jawaban: nilai pada periode 3 ialah a₃=24 bila periode awal bernomor 0. Latihan inti: untuk aₙ=3aₙ₋₁ dan a₀=2, tuliskan a₁ serta a₂ berikut indeksnya. [S5]</p>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah konsistensi indeks dan kondisi awal, bukan metode umum penyelesaian persamaan beda.</p>
  <h4>Keterkaitan</h4><p>Penetapan indeks menghubungkan pengamatan diskret dengan persamaan beda dan rekursi [S1][S5].</p>
  <h4>Kesalahan umum</h4><p>Memberi nilai awal pada a₀, tetapi menganggap nilai itu sebagai periode pertama bernomor 1 tanpa mengubah indeks suku berikutnya.</p>
  </details>
  <details>
  <summary><h3>E. Over-modeling yang menambah kerumitan tanpa memperbaiki jawaban</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendorong model paling sederhana yang tetap mempertahankan informasi relevan dan memenuhi asumsi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari variabel, relasi, atau struktur tambahan yang tidak mengubah jawaban atas pertanyaan yang diajukan [S3][S4][S6].</p>
  <h4>Poin bahasan</h4><p>Nyatakan keluaran yang diminta; pisahkan informasi relevan dari rincian yang tidak memengaruhinya; bandingkan model sederhana dengan model yang lebih rinci melalui asumsi dan hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Model memadai jika merepresentasikan asumsi yang relevan untuk menjawab pertanyaan. Over-modeling terjadi ketika representasi menambah unsur yang tidak diperlukan untuk keluaran tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n keputusan biner independen tanpa kendala, banyak hasil adalah 2ⁿ. Gunakan prosedur: tetapkan hasil yang dihitung, tulis asumsi independensi dan pilihan tiap keputusan, kemudian tambahkan struktur hanya jika kendala atau ketergantungan mengubah himpunan hasil [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tiga sakelar independen, masing-masing memiliki dua keadaan, menghasilkan 2³=8 konfigurasi; tidak diperlukan graf prasyarat jika tidak ada ketergantungan. Jawaban: model tiga pilihan biner sudah cukup untuk menghitung konfigurasi. Latihan inti: sebutkan perubahan asumsi yang membuat graf ketergantungan diperlukan. [S3][S6]</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menilai kecukupan representasi diskret, bukan siklus pemodelan kontinu lintas bidang atau optimasi implementasi.</p>
  <h4>Keterkaitan</h4><p>Pemilihan representasi berkaitan dengan fungsi, relasi, penghitungan, dan graf diskret [S3][S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Membuat graf, rekursi, dan variabel tambahan untuk kasus yang telah sepenuhnya dijawab oleh penghitungan langsung, tanpa menunjukkan manfaat informasi tambahannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terstruktur Memilih dan Merumuskan Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pemilihan struktur penghitungan, graf, relasi, atau rekursi untuk menerjemahkan kasus nyata dengan asumsi yang dinyatakan secara eksplisit. Bab ini membahas perumusan dan pemeriksaan model, bukan teknik penyelesaian lanjut, optimasi operasional, peluang, atau pemodelan kontinu.</p>
  <details>
  <summary><h3>A. Studi kasus sistem parkir bertingkat dan kode akses</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini merumuskan kapasitas parkir sebagai himpunan ruang dan kode akses sebagai masalah penghitungan dengan syarat yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi objek, batas kapasitas, dan aturan kode sebelum menghitung kemungkinan yang memenuhi syarat.</p>
  <h4>Poin bahasan</h4><p>Ruang parkir dapat dimodelkan dengan pasangan lantai dan nomor ruang. Kode akses dimodelkan sebagai barisan simbol; aturan panjang, pengulangan, dan digit awal harus dinyatakan eksplisit [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan lantai \(F=\{1,2,3\}\), tiap lantai memiliki 20 ruang, dan kode berupa barisan empat digit dari \(\{0,\ldots,9\}\). Asumsikan ruang dibedakan dan digit kode tidak boleh berulang, sedangkan digit pertama bukan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitas parkir \(=|F|\cdot20\). Banyak kode yang sah dihitung dengan aturan perkalian: 9 pilihan untuk digit pertama, lalu 9, 8, dan 7 pilihan untuk digit berikutnya, sehingga \(9\cdot9\cdot8\cdot7\) [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kapasitas parkir \(=3\cdot20=60\) ruang; banyak kode \(=9\cdot9\cdot8\cdot7\). Jawaban: 60 ruang dan 4.536 kode. Latihan inti: rumuskan ulang banyak kode jika digit boleh berulang tetapi digit pertama tetap bukan nol.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini tidak memodelkan arus kendaraan, antrean, keamanan kriptografis, atau penjadwalan penggunaan ruang.</p>
  <h4>Keterkaitan</h4><p>Aturan perkalian dan penghitungan barisan berkaitan dengan kombinatorika dasar [S1][S7]; notasi himpunan dan fungsi berkaitan dengan fondasi matematika diskrit [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap kode sebagai himpunan tak berurutan, mengizinkan nol di posisi pertama tanpa dasar, atau menghitung ruang pada lantai yang tidak dibedakan.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus rute pengiriman kampus satu arah</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini menerjemahkan jalan satu arah menjadi graf berarah dan memeriksa apa yang dihitung sebagai rute.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan lokasi dan arah jalan secara terpisah serta menetapkan kriteria rute yang sah.</p>
  <h4>Poin bahasan</h4><p>Gunakan simpul untuk lokasi dan busur untuk jalan yang boleh dilalui. Bedakan rute sebagai urutan simpul dari rute sebagai urutan sisi apabila terdapat jalan paralel [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil \(V=\{S,A,B,C,T\}\) dan \(E=\{(S,A),(S,B),(A,C),(B,C),(C,T),(B,T)\}\). Rute dari \(S\) ke \(T\) adalah lintasan berarah pada graf \(G=(V,E)\); untuk contoh ini, setiap rute tidak mengulang simpul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun daftar penerus tiap simpul, lalu telusuri urutan busur yang berawal di \(S\) dan berakhir di \(T\). Pemeriksaan model memastikan setiap langkah mengikuti arah busur dan tidak memasukkan jalan yang tidak tersedia [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: rute yang terbentuk ialah \(S\to A\to C\to T\), \(S\to B\to C\to T\), dan \(S\to B\to T\). Jawaban: terdapat 3 rute tanpa pengulangan simpul. Latihan inti: tambahkan busur \((A,T)\), lalu rumuskan perubahan daftar rutenya.</p>
  <h4>Batas Cakupan</h4><p>Model ini tidak memasukkan waktu tempuh, kemacetan, kapasitas kendaraan, atau algoritme pencarian rute terpendek.</p>
  <h4>Keterkaitan</h4><p>Graf berarah dan representasi algoritmisnya dibahas dalam matematika diskrit dan algoritma [S2][S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah jalan, menyamakan simpul dengan sisi, atau menghitung urutan yang mengulang simpul meskipun definisi rute melarangnya.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus pelipatan kertas dan pertumbuhan bertahap</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini merumuskan perubahan berulang sebagai relasi rekurensi dan menyatakan asumsi idealisasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah aturan “setiap lipatan menggandakan ketebalan” menjadi model diskret yang indeksnya tidak ambigu.</p>
  <h4>Poin bahasan</h4><p>Nyatakan nilai awal, satuan, dan aturan transisi. Bedakan prediksi matematis dari perilaku fisik kertas pada lipatan nyata [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(t_n\) adalah ketebalan ideal setelah \(n\) lipatan, dengan \(t_0=0{,}1\) mm. Asumsikan setiap lipatan menggandakan ketebalan secara tepat dan tidak terjadi pemampatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Relasi rekurensinya \(t_{n+1}=2t_n\), untuk \(n\geq0\), sehingga \(t_n=t_0\,2^n\). Pemeriksaan dilakukan dengan menguji nilai awal dan memastikan setiap langkah memenuhi aturan penggandaan [S1][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: setelah 5 lipatan, \(t_5=0{,}1\cdot2^5=3{,}2\) mm. Jawaban: ketebalan ideal 3,2 mm. Latihan inti: rumuskan model jika tiap tahap menambah ketebalan tetap 0,1 mm, bukan menggandakannya.</p>
  <h4>Batas Cakupan</h4><p>Model tidak memperhitungkan dimensi kertas, batas jumlah lipatan, rongga lipatan, atau sifat material.</p>
  <h4>Keterkaitan</h4><p>Relasi rekurensi dan penyelesaian relasi beda merupakan topik matematika diskrit dan persamaan beda [S1][S5].</p>
  <h4>Kesalahan umum</h4><p>Memulai indeks dari \(n=1\) tanpa mengubah nilai awal, mencampur satuan, atau menyajikan model ideal sebagai hasil pengukuran fisik.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus penempatan server dan redundansi kabel</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini memisahkan cakupan layanan oleh server dari keterhubungan jaringan kabel sebagai dua struktur yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan himpunan layanan yang dicakup kandidat server serta arti redundansi yang hendak diperiksa.</p>
  <h4>Poin bahasan</h4><p>Untuk cakupan, gunakan himpunan zona dan himpunan zona yang dilayani setiap kandidat. Untuk kabel, gunakan graf dan nyatakan apakah redundansi berarti adanya lebih dari satu jalur antara lokasi tertentu [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan zona \(U=\{a,b,c\}\), dengan kandidat server \(x,y,z\) yang masing-masing melayani \(\{a,b\}\), \(\{b,c\}\), dan \(\{a,c\}\). Untuk model kabel terpisah, simpul menyatakan lokasi jaringan dan sisi menyatakan kabel yang tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Variabel biner \(u_i\) menyatakan apakah kandidat \(i\) dipilih. Rumuskan cakupan dengan syarat \(\sum_{i:\,j\in C_i}u_i\geq1\) untuk setiap zona \(j\); untuk redundansi kabel, nyatakan pasangan lokasi yang harus memiliki jalur alternatif sebelum menguji grafnya [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: memilih \(x\) dan \(y\) mencakup \(a,b,c\), sedangkan \(x\) sendiri tidak mencakup \(c\). Jawaban: dua server \(x,y\) memenuhi cakupan semua zona pada data contoh. Latihan inti: tambahkan syarat setiap zona harus dicakup sedikitnya dua server dan rumuskan kendalanya.</p>
  <h4>Batas Cakupan</h4><p>Contoh tidak menentukan biaya atau kapasitas server dan tidak membuktikan redundansi kabel; kedua hal itu memerlukan data serta kendala tambahan.</p>
  <h4>Keterkaitan</h4><p>Graf dan perumusan kendala diskret terkait dengan struktur graf dan model algoritmis [S2][S3]; cakupan himpunan terkait dengan penghitungan kombinatorial [S7].</p>
  <h4>Kesalahan umum</h4><p>Menganggap cakupan zona otomatis menjamin jalur kabel alternatif, atau menyimpulkan redundansi tanpa mendefinisikan kegagalan yang hendak ditoleransi.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus penugasan tim proyek bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini merumuskan penugasan sebagai relasi antara anggota tim dan proyek dengan syarat kelayakan yang eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan aturan kelayakan dan keunikan penugasan menjadi variabel serta kendala yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4><p>Relasi kelayakan membatasi pasangan anggota–proyek. Syarat setiap anggota mendapat tepat satu proyek dan setiap proyek mendapat tepat satu anggota harus dinyatakan secara terpisah [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Anggota \(M=\{A,B\}\), proyek \(P=\{P_1,P_2\}\), dan pasangan layak \(R=\{(A,P_1),(A,P_2),(B,P_2)\}\). Variabel \(x_{ij}\in\{0,1\}\) bernilai 1 jika anggota \(i\) ditugaskan ke proyek \(j\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan \(\sum_jx_{ij}=1\) untuk setiap anggota dan \(\sum_ix_{ij}=1\) untuk setiap proyek; tetapkan \(x_{ij}=0\) jika \((i,j)\notin R\). Periksa bahwa semua pasangan yang dipilih termasuk relasi kelayakan [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: karena \(B\) hanya layak untuk \(P_2\), maka \(x_{B,P_2}=1\); akibat syarat keunikan, \(A\) mendapat \(P_1\). Jawaban: penugasan tunggal yang memenuhi syarat ialah \(A\to P_1\), \(B\to P_2\). Latihan inti: hapus pasangan \((A,P_1)\), lalu tentukan apakah penugasan lengkap masih mungkin.</p>
  <h4>Batas Cakupan</h4><p>Model tidak membahas optimasi biaya, pembagian beban kerja, atau penyelesaian algoritmis masalah penugasan.</p>
  <h4>Keterkaitan</h4><p>Relasi, matriks biner, dan formulasi algoritmis berkaitan dengan matematika diskrit dan algoritma [S2][S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan kendala satu proyek per anggota, memperlakukan pasangan tak layak sebagai pilihan, atau mengira syarat setiap anggota terpakai menjamin setiap proyek terisi.</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi perbandingan dua formulasi pada soal yang sama</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini membandingkan dua representasi matematis untuk satu masalah penugasan agar kesetaraan asumsi dan solusi dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah dua formulasi memuat objek, batasan, dan himpunan solusi yang sama sebelum memilih representasi yang lebih sesuai.</p>
  <h4>Poin bahasan</h4><p>Gunakan soal penugasan pada Subbab E: dua anggota, dua proyek, pasangan layak \((A,P_1),(A,P_2),(B,P_2)\), serta syarat setiap anggota dan proyek terlibat tepat sekali. Bandingkan formulasi relasi sebagai pencocokan bipartit dengan formulasi variabel biner dan kendala [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Formulasi graf memakai graf bipartit dengan sisi layak antara anggota dan proyek; solusi adalah pencocokan yang mencakup semua simpul. Formulasi biner memakai \(x_{ij}\) dan kendala jumlah baris serta kolom sama dengan 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun graf hanya dari pasangan dalam \(R\), lalu cocokkan setiap sisi terpilih dengan variabel \(x_{ij}=1\). Uji kesetaraan dengan memeriksa bahwa setiap solusi graf memenuhi kendala biner dan setiap solusi biner menghasilkan pencocokan sempurna; bandingkan juga asumsi dan kemudahan pemeriksaannya [S2][S3][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pencocokan \(\{(A,P_1),(B,P_2)\}\) bersesuaian dengan \(x_{A,P_1}=x_{B,P_2}=1\) dan variabel lainnya 0. Jawaban: kedua formulasi menyatakan penugasan yang sama; pencocokan \(\{(A,P_2)\}\) tidak lengkap dan tidak memenuhi formulasi biner. Latihan inti: tambahkan anggota \(C\) yang hanya layak untuk \(P_1\), lalu periksa konsistensi kedua representasi.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini memeriksa kesetaraan perumusan, bukan kinerja algoritme pencarian solusi atau generalisasi ke model optimasi berbobot.</p>
  <h4>Keterkaitan</h4><p>Pencocokan graf dan formulasi biner memberi dua cara menyatakan kendala diskret; graf dan relasi merupakan struktur pokok dalam matematika diskrit [S2][S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Membandingkan formulasi dengan asumsi berbeda, menganggap satu contoh cukup membuktikan kesetaraan umum, atau mengabaikan solusi tidak lengkap saat memeriksa korespondensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Menyusun dan Menguji Asumsi Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca menyatakan, menguji, dan merevisi asumsi saat mengubah situasi nyata menjadi struktur diskret. Pembahasan dibatasi pada perumusan dan pemeriksaan model; teknik penyelesaian umum untuk penghitungan, graf, dan rekursi berada di luar cakupan bab ini [S3][S4][S6].</p>
  <details>
  <summary><h3>A. Merumuskan asumsi eksplisit pada masalah kapasitas ruang kelas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan kapasitas kelas sebagai batas diskret dengan asumsi yang dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan unsur, batas, dan asumsi model kapasitas ruang kelas agar kesimpulan tentang kecukupan ruang dapat ditelusuri [S3][S4].</p>
  <h4>Poin bahasan</h4><p>Tetapkan populasi yang dihitung, jumlah tempat duduk yang dapat digunakan, kebutuhan ruang yang mengurangi kapasitas, dan aturan pembulatan. Pisahkan kapasitas fisik dari keputusan tentang jumlah peserta yang diizinkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(N\) adalah jumlah peserta, \(S\) jumlah tempat duduk yang tersedia, dan \(B\) jumlah tempat duduk yang tidak dapat digunakan. Model kapasitas efektif ialah \(C=S-B\), dengan asumsi setiap peserta memerlukan satu tempat duduk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat asumsi, tentukan variabel, lalu periksa syarat kelayakan \(N\leq C\). Verifikasi bahwa satuan hitung konsisten dan bahwa \(S\) serta \(B\) merujuk pada ruang dan waktu penggunaan yang sama [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ruang memiliki 42 kursi, 2 kursi tidak dapat digunakan, dan kelas berisi 36 peserta. Jawaban: \(C=42-2=40\), sehingga \(36\leq40\); berdasarkan asumsi model, kapasitas mencukupi dengan sisa 4 tempat. Latihan inti: nyatakan asumsi tambahan yang diperlukan jika sebagian peserta membutuhkan lebih dari satu ruang kursi.</p>
  <h4>Batas Cakupan</h4><p>Model ini tidak menetapkan standar keselamatan atau ukuran ruang yang layak; standar tersebut harus ditentukan dari ketentuan yang relevan, bukan disimpulkan dari hitungan kursi.</p>
  <h4>Keterkaitan</h4><p>Representasi dengan variabel dan relasi ketaksamaan menghubungkan kasus nyata dengan pemodelan diskret dasar [S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh kursi selalu dapat digunakan, mencampur jumlah peserta terdaftar dengan jumlah yang hadir, atau menyamakan kapasitas hitung dengan kapasitas yang diizinkan.</p>
  </details>
  <details>
  <summary><h3>B. Menguji dampak penghapusan asumsi kedatangan seragam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan model kedatangan rata dengan data berkelompok untuk melihat informasi yang hilang akibat asumsi keseragaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah kesimpulan model berubah ketika asumsi kedatangan seragam diganti dengan catatan jumlah kedatangan per interval.</p>
  <h4>Poin bahasan</h4><p>Bedakan laju rata-rata dari pola per interval; periksa panjang interval dan kelengkapan pencatatan; serta nyatakan kesimpulan mana yang masih berlaku setelah asumsi diubah. Pemodelan dengan barisan dan penghitungan diskret mendukung pembacaan data per interval [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(a_i\) adalah jumlah peserta yang tiba pada interval ke-\(i\), dan \(T=\sum_{i=1}^{k}a_i\) jumlah kedatangan selama \(k\) interval. Kedatangan seragam berarti \(a_i=T/k\) untuk setiap \(i\), apabila nilai tersebut bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total \(T\) dan rata-rata \(T/k\); kemudian bandingkan dengan vektor observasi \((a_1,\ldots,a_k)\). Jika asumsi seragam dihapus, gunakan hitungan per interval dan batasi kesimpulan pada resolusi waktu serta data yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 30 peserta tiba dalam tiga interval 10 menit. Model seragam memberi \(30/3=10\) peserta per interval; catatan aktual menunjukkan \((12,10,8)\). Jawaban: total dan rata-rata tetap 30 dan 10, tetapi pola per interval tidak seragam; model rata-rata tidak menggambarkan puncak 12 peserta pada interval pertama. Latihan inti: bandingkan \((15,8,7)\) dengan model seragam dan nyatakan informasi yang berubah.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memodelkan peluang kedatangan atau memperkirakan pola masa depan; analisis probabilitas berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan asumsi ini menerapkan penggunaan barisan dan ringkasan penghitungan dalam matematika diskrit [S1][S3][S7].</p>
  <h4>Kesalahan umum</h4><p>Menganggap rata-rata sebagai pola aktual, menyimpulkan perilaku masa depan dari satu catatan, atau mengabaikan ukuran interval saat membandingkan data.</p>
  </details>
  <details>
  <summary><h3>C. Memperbaiki model terlalu sempit menjadi model bercabang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperluas satu asumsi tunggal menjadi beberapa cabang kondisi yang dinyatakan secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merevisi model yang hanya mewakili satu keadaan agar mencakup kemungkinan diskret yang relevan tanpa mencampur asumsi antar-keadaan.</p>
  <h4>Poin bahasan</h4><p>Identifikasi asumsi yang menutup kemungkinan lain, tentukan cabang berdasarkan kondisi yang dapat dibedakan, dan rumuskan keluaran model untuk tiap cabang. Pemisahan kasus merupakan cara terstruktur untuk menyatakan kondisi model [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(N\) adalah jumlah peserta terdaftar. Cabang \(j\) memiliki jumlah hadir \(A_j\) dan syarat kapasitas \(A_j\leq C\). Contoh cabang: semua hadir, sebagian mengikuti daring, atau sebagian tidak hadir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan himpunan kondisi \(J\), lalu nyatakan \(A_j\) untuk setiap \(j\in J\). Periksa agar setiap cabang memiliki definisi yang jelas, tidak saling bertentangan untuk satu kondisi yang sama, dan mencakup keadaan yang memang hendak dianalisis; jangan menetapkan nilai cabang tanpa dasar data atau aturan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: \(N=36\), kapasitas \(C=30\), dan model sempit menganggap semua peserta hadir di kelas, sehingga \(A=36\) dan syarat kapasitas gagal. Jawaban: model bercabang dapat menyatakan cabang hadir penuh \(A_1=36\) dan cabang 8 peserta mengikuti daring \(A_2=28\); cabang kedua memenuhi \(28\leq30\), tanpa menyatakan cabang mana yang pasti terjadi. Latihan inti: buat cabang untuk 4 peserta absen dan 4 peserta mengikuti sesi lain.</p>
  <h4>Batas Cakupan</h4><p>Cabang kondisi bukan prediksi tentang cabang yang paling mungkin dan bukan pula metode optimasi penjadwalan.</p>
  <h4>Keterkaitan</h4><p>Penyusunan kasus diskret berhubungan dengan relasi, himpunan, dan pemodelan kondisi dalam matematika diskrit [S3][S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap cabang sebagai peluang, memakai kondisi cabang yang tumpang tindih tanpa aturan, atau menambahkan cabang yang tidak menjawab pertanyaan model.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan asumsi yang dapat diverifikasi dari yang bersifat normatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan asumsi yang dapat diperiksa melalui bukti dari pilihan nilai yang memerlukan keputusan atau aturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan asumsi agar pembaca mengetahui mana yang dapat diuji dengan observasi dan mana yang harus dibenarkan sebagai keputusan normatif.</p>
  <h4>Poin bahasan</h4><p>Asumsi faktual, seperti jumlah kursi, dapat diverifikasi melalui pemeriksaan atau catatan. Asumsi normatif, seperti batas peserta yang dianggap layak, menyatakan pilihan nilai atau aturan dan tidak dibuktikan hanya dengan penghitungan [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Label \(V\) menandai asumsi yang dapat diverifikasi secara empiris atau administratif; label \(N\) menandai asumsi normatif yang perlu otoritas, kriteria, atau persetujuan yang dinyatakan. Label tersebut mengklasifikasikan dasar asumsi, bukan kebenaran kesimpulannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap asumsi, tulis pernyataan, jenis bukti atau kewenangan yang relevan, dan cara pemeriksaannya. Beri label \(V\) jika pemeriksaan bukti dapat menilai pernyataan faktual; beri label \(N\) jika penetapannya bergantung pada standar, kebijakan, atau pertimbangan nilai. Jika keduanya hadir, uraikan menjadi dua asumsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: “ruang memiliki 40 kursi yang dapat digunakan” berlabel \(V\), sedangkan “kelas sebaiknya dibatasi 30 peserta” berlabel \(N\). Jika \(N=32\), hitungan menunjukkan \(32\leq40\), tetapi tidak membuktikan bahwa batas normatif 30 telah dipenuhi. Jawaban: \(32\leq40\) benar, tetapi \(32\leq30\) salah; jadi kapasitas kursi mencukupi, sedangkan batas normatif tidak terpenuhi. Latihan inti: klasifikasikan pernyataan “maksimal 2 peserta per meja” dan sebutkan bukti atau aturan yang diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menentukan kebijakan kapasitas yang benar atau menggantikan ketentuan keselamatan dan regulasi yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Pemisahan pernyataan, definisi, dan kondisi membantu menjaga ketepatan model matematika diskrit [S3][S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menyajikan keputusan normatif seolah-olah hasil pengukuran, atau menganggap bukti bahwa suatu kondisi terjadi sebagai pembenaran bahwa kondisi itu patut dipilih.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun ringkasan keterbatasan untuk pembaca non-teknis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum batas model dengan bahasa langsung sambil mempertahankan hubungan antara asumsi, hasil, dan hal yang belum diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan yang memungkinkan pembaca non-teknis memahami apa yang ditunjukkan model, kondisi berlakunya, dan keterbatasannya.</p>
  <h4>Poin bahasan</h4><p>Ringkasan menyebut pertanyaan yang dimodelkan, data dan asumsi utama, hasil dalam bentuk yang mudah ditafsirkan, serta kondisi yang dapat mengubah hasil. Gunakan istilah teknis hanya jika diperlukan dan jelaskan maknanya [S3][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Keterbatasan model adalah kondisi yang membuat hasil tidak mencakup aspek tertentu dari situasi nyata. Nyatakan \(N\) sebagai jumlah yang diperkirakan hadir dan \(C\) sebagai kapasitas efektif; kesimpulan dasar \(N\leq C\) berlaku hanya jika definisi dan asumsi kedua besaran itu terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ringkasan dalam empat unsur: pertanyaan, asumsi dan sumber data, kesimpulan bersyarat, lalu keterbatasan serta kebutuhan pemeriksaan lanjutan. Pastikan setiap kesimpulan dapat ditautkan kembali ke variabel atau asumsi model; jangan menyatakan ketidakpastian sebagai kepastian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: terdapat 42 kursi, 2 tidak dapat digunakan, dan 36 peserta diperkirakan hadir; \(C=40\) dan selisih \(C-N=4\). Jawaban: “Berdasarkan jumlah kursi yang tercatat dan perkiraan kehadiran 36 orang, tersedia 4 tempat lebih banyak daripada jumlah peserta. Kesimpulan ini mengandaikan semua kursi lain dapat digunakan dan belum menilai standar keselamatan atau perubahan jumlah kehadiran.” Latihan inti: tulis ringkasan serupa untuk cabang dengan kapasitas 30 dan kehadiran 28.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan keterbatasan menjelaskan cakupan hasil model, bukan menggantikan audit data, penilaian keselamatan, atau penetapan kebijakan.</p>
  <h4>Keterkaitan</h4><p>Komunikasi batas dan asumsi melengkapi pemodelan diskret yang menggunakan definisi serta representasi eksplisit [S3][S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan syarat yang membuat kesimpulan berlaku, memakai istilah “pasti” untuk hasil bersyarat, atau menyembunyikan keterbatasan penting di balik angka akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemodelan Kasus Antrean Layanan Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan antrean sebagai sistem diskret dengan slot waktu, jumlah kedatangan, dan kapasitas layanan yang dinyatakan secara eksplisit. Pembahasan mencakup rekursi deterministik dan pemeriksaan asumsi, bukan teknik penyelesaian antrean probabilistik.</p>
  <details>
  <summary><h3>A. Mendefinisikan slot waktu, kedatangan, dan kapasitas layanan per periode</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan satuan waktu dan urutan kejadian agar kedatangan serta layanan dapat dihitung tanpa ambiguitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan slot waktu, jumlah kedatangan, kapasitas layanan, dan keadaan awal sebagai komponen model diskret yang terukur.</p>
  <h4>Poin bahasan</h4><p>Gunakan indeks periode n = 0, 1, 2, ...; A<sub>n</sub> menyatakan jumlah kedatangan selama periode n dan C<sub>n</sub> kapasitas layanan pada periode itu. Nyatakan apakah pelanggan yang datang dalam suatu periode dapat dilayani pada periode yang sama; bab ini memakai konvensi kedatangan dihitung sebelum layanan. Pastikan A<sub>n</sub>, C<sub>n</sub>, dan Q<sub>n</sub> berupa bilangan bulat tak negatif, serta semua besaran memakai satuan pelanggan per periode [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Q<sub>n</sub> adalah jumlah pelanggan yang menunggu tepat sebelum kedatangan periode n; A<sub>n</sub> adalah kedatangan pada periode n; C<sub>n</sub> adalah jumlah maksimum pelanggan yang dapat dilayani dalam periode n. Nilai Q<sub>0</sub> adalah kondisi awal yang harus diberikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan panjang slot dan batas pengamatan; tentukan titik pengukuran Q<sub>n</sub>; catat urutan kedatangan lalu layanan; tetapkan data A<sub>n</sub>, C<sub>n</sub>, dan Q<sub>0</sub>; periksa konsistensi satuan dan integritas jumlah pelanggan. Jika layanan berlangsung sebelum kedatangan, definisi keadaan dan indeks harus disesuaikan secara konsisten [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: slot satu jam, Q<sub>0</sub> = 2, A<sub>0</sub> = 3 pelanggan, dan C<sub>0</sub> = 4 pelanggan per slot; total tersedia untuk dilayani pada slot itu adalah 2 + 3 = 5 pelanggan. Jawaban: data menggambarkan satu slot dengan lima pelanggan sebelum layanan dan kapasitas empat. Latihan inti: tuliskan definisi keadaan dan data untuk loket dengan slot 30 menit, tiga pelanggan mula-mula, empat kedatangan, serta kapasitas lima pelanggan per slot.</p>
  <h4>Batas Cakupan</h4><p>Penetapan slot merupakan idealisasi: variasi waktu kedatangan dan durasi layanan di dalam slot tidak dimodelkan. Estimasi parameter dari data lapangan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Notasi keadaan dan indeks menjadi masukan untuk membangun relasi rekursif, sebagaimana pemodelan barisan diskret dalam [S1][S5].</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan menit dengan jam, mengubah definisi Q<sub>n</sub> di tengah model, atau tidak menjelaskan apakah kedatangan dapat dilayani pada slot yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun persamaan rekursi panjang antrean deterministik Q_n</h3></summary>
  <p><strong>Catatan:</strong> Bentuk persamaan yang memperbarui panjang antrean dari keadaan sebelumnya, kedatangan, dan kapasitas layanan yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan Q<sub>n</sub> dengan keadaan antrean pada periode berikutnya berdasarkan aturan layanan yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Untuk konvensi kedatangan sebelum layanan, jumlah pelanggan yang tersedia adalah Q<sub>n</sub> + A<sub>n</sub>. Layanan mengurangi jumlah tersebut sebanyak kapasitas yang benar-benar terpakai, yakni nilai terkecil antara jumlah tersedia dan C<sub>n</sub>. Asumsikan satu antrean, layanan tanpa pengalihan, dan kapasitas tidak dapat disimpan untuk periode berikutnya [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Q<sub>n+1</sub> adalah jumlah yang masih menunggu sesudah layanan periode n dan menjadi keadaan sebelum kedatangan periode n + 1. A<sub>n</sub> dan C<sub>n</sub> adalah data masukan periode n, bukan variabel acak dalam model deterministik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah yang dilayani pada periode n ialah min(Q<sub>n</sub> + A<sub>n</sub>, C<sub>n</sub>). Maka Q<sub>n+1</sub> = Q<sub>n</sub> + A<sub>n</sub> − min(Q<sub>n</sub> + A<sub>n</sub>, C<sub>n</sub>). Bentuk ekuivalennya, Q<sub>n+1</sub> = max(0, Q<sub>n</sub> + A<sub>n</sub> − C<sub>n</sub>). Hitung berurutan mulai dari Q<sub>0</sub>; setiap nilai menjadi masukan periode berikutnya [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Q<sub>0</sub> = 2, A<sub>0</sub> = 3, C<sub>0</sub> = 4; Q<sub>1</sub> = max(0, 2 + 3 − 4) = 1. Jawaban: satu pelanggan menunggu pada awal periode berikutnya. Latihan inti: dengan Q<sub>1</sub> = 1, A<sub>1</sub> = 2, dan C<sub>1</sub> = 5, hitung Q<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4><p>Rekurensi ini menyatakan perubahan jumlah, bukan waktu tunggu tiap pelanggan, panjang antrean rata-rata, atau mutu layanan.</p>
  <h4>Keterkaitan</h4><p>Persamaan rekursif mengubah uraian kasus menjadi aturan barisan yang dapat diperiksa langkah demi langkah [S1][S5].</p>
  <h4>Kesalahan umum</h4><p>Mengurangi kapasitas layanan secara langsung tanpa membatasi layanan oleh jumlah pelanggan yang tersedia, atau memakai Q<sub>n</sub> untuk titik waktu yang berbeda dari definisi awal.</p>
  </details>
  <details>
  <summary><h3>C. Memetakan batas nol agar panjang antrean tidak pernah negatif</h3></summary>
  <p><strong>Catatan:</strong> Gunakan batas bawah nol untuk mencegah model menghasilkan jumlah pelanggan menunggu yang mustahil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran nilai maksimum dengan nol dalam menjaga makna fisik dan sifat bilangan tak negatif dari panjang antrean.</p>
  <h4>Poin bahasan</h4><p>Jika C<sub>n</sub> lebih besar daripada Q<sub>n</sub> + A<sub>n</sub>, kapasitas tersisa tidak membuat jumlah pelanggan menjadi negatif. Seluruh pelanggan yang tersedia dilayani dan antrean berakhir nol. Jika kapasitas lebih kecil, sisanya menjadi antrean periode berikutnya [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>max(0, x) memilih nilai yang lebih besar antara nol dan x. Besaran Q<sub>n+1</sub> harus memenuhi Q<sub>n+1</sub> ≥ 0 untuk setiap periode, dengan syarat Q<sub>0</sub>, A<sub>n</sub>, dan C<sub>n</sub> tak negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung surplus bersih x = Q<sub>n</sub> + A<sub>n</sub> − C<sub>n</sub>; tetapkan Q<sub>n+1</sub> = max(0, x). Periksa dua kasus: jika x ≥ 0, antrean tersisa x; jika x &lt; 0, antrean tersisa 0. Bentuk ini setara dengan membatasi layanan aktual menjadi min(Q<sub>n</sub> + A<sub>n</sub>, C<sub>n</sub>) [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Q<sub>n</sub> = 1, A<sub>n</sub> = 1, C<sub>n</sub> = 5; Q<sub>n+1</sub> = max(0, 1 + 1 − 5) = 0. Jawaban: dua pelanggan tersedia dan keduanya dapat dilayani, sehingga tidak ada antrean tersisa. Latihan inti: hitung Q<sub>n+1</sub> untuk Q<sub>n</sub> = 4, A<sub>n</sub> = 0, C<sub>n</sub> = 2, lalu periksa bahwa hasilnya tak negatif.</p>
  <h4>Batas Cakupan</h4><p>Batas nol hanya menjamin kelayakan jumlah antrean; ia tidak menyatakan bahwa kapasitas yang menganggur dapat dipindahkan ke slot selanjutnya.</p>
  <h4>Keterkaitan</h4><p>Fungsi maksimum dan minimum menyatakan pembatasan nilai dalam aturan diskret, sementara rekursi meneruskan keadaan yang memenuhi batas tersebut [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Q<sub>n+1</sub> = Q<sub>n</sub> + A<sub>n</sub> − C<sub>n</sub> tanpa batas nol, atau menganggap kapasitas berlebih sebagai saldo layanan untuk periode berikutnya.</p>
  </details>
  <details>
  <summary><h3>D. Menganalisis skenario lonjakan kedatangan jam sibuk</h3></summary>
  <p><strong>Catatan:</strong> Telusuri dampak lonjakan kedatangan melalui data per periode dan rekurensi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan akumulasi antrean pada jam sibuk dengan kapasitas layanan, tanpa mengubah kasus menjadi model peluang.</p>
  <h4>Poin bahasan</h4><p>Lonjakan dapat dinyatakan sebagai A<sub>n</sub> yang meningkat pada beberapa slot berturut-turut. Jika jumlah kedatangan melampaui kapasitas, antrean bertambah; jika kapasitas kemudian melampaui kedatangan dan antrean yang ada, antrean dapat berkurang hingga nol. Catat urutan periode dan asumsi bahwa kapasitas serta kedatangan diketahui [S1][S3][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk periode n, surplus bersih d<sub>n</sub> = A<sub>n</sub> − C<sub>n</sub>. Dengan Q<sub>n</sub> sebagai keadaan awal periode, Q<sub>n+1</sub> = max(0, Q<sub>n</sub> + d<sub>n</sub>); d<sub>n</sub> positif menambah beban antrean sebelum batas nol diterapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel n, Q<sub>n</sub>, A<sub>n</sub>, C<sub>n</sub>, dan Q<sub>n+1</sub>; hitung tiap baris berurutan. Untuk memeriksa hasil, pastikan setiap nilai Q tak negatif dan jumlah layanan pada periode n tidak melebihi C<sub>n</sub> maupun Q<sub>n</sub> + A<sub>n</sub>. Selisih kumulatif kedatangan dan kapasitas hanya cukup untuk menentukan antrean tanpa batas nol jika kondisi awal serta periode antrean nol ditangani sesuai rekurensi [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Q<sub>0</sub> = 0; untuk tiga slot, A = (8, 7, 2) dan C = (5, 5, 5). Maka Q<sub>1</sub> = 3, Q<sub>2</sub> = 5, dan Q<sub>3</sub> = 2. Jawaban: setelah lonjakan dua slot, masih ada dua pelanggan menunggu setelah kapasitas slot ketiga digunakan. Latihan inti: dengan data yang sama, ubah C<sub>2</sub> menjadi 7 dan hitung antrean pada akhir slot ketiga.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan menggambarkan jumlah antrean pada batas slot, bukan waktu tunggu individu atau variasi kedatangan di dalam slot.</p>
  <h4>Keterkaitan</h4><p>Pengulangan aturan keadaan menghubungkan model antrean dengan penggunaan barisan dan rekursi dalam matematika diskret [S1][S5].</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan semua kedatangan jam sibuk tanpa memperhitungkan kapasitas pada setiap slot, atau menganggap kapasitas mendatang menghapus antrean sebelum slot tersebut terjadi.</p>
  </details>
  <details>
  <summary><h3>E. Menjelaskan batas model deterministik versus antrean probabilistik</h3></summary>
  <p><strong>Catatan:</strong> Bedakan keluaran pasti dari data tetap dengan analisis yang memasukkan ketidakpastian kedatangan atau layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan apa yang dapat disimpulkan dari rekurensi deterministik dan kapan pertanyaan memerlukan model probabilistik.</p>
  <h4>Poin bahasan</h4><p>Jika Q<sub>0</sub>, A<sub>n</sub>, dan C<sub>n</sub> ditentukan, rekurensi menghasilkan satu urutan antrean. Model ini dapat menjawab panjang antrean pada skenario masukan tertentu, tetapi tidak menghasilkan peluang antrean, distribusi waktu tunggu, atau risiko keterlambatan. Analisis kuantitas acak dan peluang termasuk ranah probabilitas, bukan bab ini [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Model deterministik memakai nilai masukan yang ditetapkan untuk setiap periode. Model probabilistik memperlakukan satu atau lebih masukan sebagai variabel acak dengan hukum peluang; simbol dan kesimpulan peluang memerlukan asumsi tambahan yang tidak diberikan oleh rekurensi deterministik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rekurensi deterministik bila masukan berupa skenario tetap: Q<sub>n+1</sub> = max(0, Q<sub>n</sub> + A<sub>n</sub> − C<sub>n</sub>). Sebelum menghitung, nyatakan sumber nilai masukan dan apakah nilai itu observasi, rencana, atau skenario. Jika pertanyaannya meminta peluang atau distribusi, tandai bahwa model ini tidak cukup dan perlukan perumusan probabilistik tersendiri; jangan menafsirkan variasi skenario sebagai peluang tanpa dasar [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk Q<sub>0</sub> = 0, A<sub>0</sub> = 6, dan C<sub>0</sub> = 4, diperoleh Q<sub>1</sub> = 2. Jawaban: dua pelanggan menunggu pada keadaan berikutnya dalam skenario tersebut; hasil ini bukan peluang antrean bernilai dua. Latihan inti: jelaskan mengapa data yang sama tidak cukup untuk menghitung peluang bahwa Q<sub>1</sub> melebihi tiga.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan distribusi kedatangan atau layanan, tidak menghitung peluang, dan tidak menganalisis sistem antrean probabilistik.</p>
  <h4>Keterkaitan</h4><p>Representasi keadaan dan rekurensi tetap berlandaskan pemodelan diskret; pembahasan peluang diarahkan ke rumpun Probabilitas, sedangkan teknik rekursi umum dirujuk ke cakupan terkait [S1][S3][S5].</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu urutan masukan sebagai gambaran semua kemungkinan, menyebut hasil skenario sebagai nilai harapan, atau menyimpulkan peluang tanpa menetapkan model probabilistik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menilai Kelayakan dan Keterbatasan Praktis Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini menilai apakah model diskret cukup sesuai tujuan, didukung data, dapat dihitung, dan aman digunakan dalam kondisi yang dinyatakan. Pembahasan berfokus pada pengujian asumsi dan kelayakan model, bukan pada teknik penyelesaian rinci penghitungan, graf, atau rekursi.</p>
  <details>
  <summary><h3>A. Mengukur kesesuaian keluaran model terhadap tujuan pemangku kepentingan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan ukuran kesesuaian keluaran terhadap sasaran dan batas keputusan yang ditetapkan pemangku kepentingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ukuran yang dapat diuji untuk membandingkan keluaran model dengan sasaran operasional, kebutuhan pengguna, dan batas toleransi yang disepakati.</p>
  <h4>Poin bahasan</h4><p>Bedakan sasaran yang wajib dipenuhi dari preferensi; tentukan keluaran yang diamati, unit ukur, periode evaluasi, toleransi, dan pihak yang berwenang menyetujuinya. Untuk keluaran prediksi diskret, bandingkan nilai model dengan catatan observasi pada kasus yang sepadan.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(y_i\) adalah keluaran teramati dan \(\hat y_i\) keluaran model untuk kasus ke-\(i\), dengan \(n\) kasus uji. Galat absolut rata-rata ialah \(E_1=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|\); ukuran ini bermakna jika keluaran memiliki skala numerik yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan terlebih dahulu kriteria penerimaan, misalnya \(E_1\leq\varepsilon\), serta kendala wajib \(g_j(\hat y)\leq 0\). Pilih kasus uji yang mewakili rentang penggunaan, hitung ukuran yang sesuai dengan tujuan, lalu laporkan jumlah kasus, pengecualian, ambang, dan hasil per kasus; jangan menyamakan kecocokan rata-rata dengan pemenuhan setiap kendala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: keluaran teramati \(y=(4,7,9)\) dan prediksi \(\hat y=(5,6,9)\), sehingga \(E_1=(1+1+0)/3=2/3\). Jawaban: jika ambang yang disepakati \(\varepsilon=1\), ukuran galat memenuhi ambang, tetapi kendala lain tetap perlu diperiksa. Latihan inti: tentukan ukuran kesesuaian yang tepat untuk model yang menghasilkan jumlah petugas per giliran dan jelaskan batas penerimaannya.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan preferensi organisasi atau membuktikan bahwa ukuran numerik tertentu mewakili seluruh kualitas layanan; penetapan tujuan dan ambang memerlukan keputusan pemangku kepentingan.</p>
  <h4>Keterkaitan</h4><p>Perumusan ukuran uji berkaitan dengan definisi fungsi dan representasi masalah diskret dalam [S3] dan [S4]; evaluasi asumsi model selaras dengan pentingnya spesifikasi masalah dalam [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengukur keluaran yang mudah dihitung tetapi tidak terkait tujuan, mengabaikan kendala wajib, atau memilih ambang setelah melihat hasil sehingga kriteria penerimaan berubah secara oportunistis.</p>
  </details>
  <details>
  <summary><h3>B. Menilai kebutuhan data nyata untuk mengkalibrasi parameter</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa apakah data nyata cukup relevan dan memadai untuk menaksir parameter model diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi parameter yang perlu dikalibrasi, sumber data yang sesuai, dan keterbatasan inferensi akibat data yang kurang, bias, atau tidak sebanding.</p>
  <h4>Poin bahasan</h4><p>Petakan setiap parameter ke definisi operasional, satuan, rentang, sumber pengamatan, dan periode berlakunya. Periksa kelengkapan, duplikasi, pencatatan kasus yang tidak terjadi, perubahan definisi, dan apakah data kalibrasi terpisah dari data pengujian.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(\theta=(\theta_1,\ldots,\theta_p)\) adalah vektor parameter dan \(D=\{x_1,\ldots,x_n\}\) data pengamatan. Parameter teridentifikasi secara praktis bila data dan struktur model memberi dasar yang cukup untuk membedakan nilai parameter yang relevan terhadap keluaran; banyaknya baris data saja tidak menjamin hal itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk frekuensi kejadian dengan \(k\) kejadian dari \(n\) pengamatan sebanding, estimasi dasar proporsi ialah \(\hat p=k/n\). Catat populasi sasaran dan aturan pencatatan, periksa apakah asumsi pengamatan sebanding layak, dokumentasikan ketidakpastian, lalu uji dampak nilai parameter alternatif pada keluaran. Rumus ini bukan pengganti rancangan sampel atau analisis inferensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari 40 hari pencatatan yang memenuhi definisi sama, keterlambatan terjadi pada 6 hari, sehingga \(\hat p=6/40=0{,}15\). Jawaban: 0,15 adalah proporsi pada data tersebut; generalisasi memerlukan pemeriksaan keterwakilan hari dan konsistensi pencatatan. Latihan inti: buat tabel parameter, definisi, sumber data, dan risiko mutu untuk model jumlah permintaan harian.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pengumpulan data sensitif tanpa dasar yang sah atau menetapkan teknik estimasi statistik lanjutan; inferensi peluang berada di rumpun Probabilitas.</p>
  <h4>Keterkaitan</h4><p>Notasi parameter dan rekursi diskret berkaitan dengan [S5], sedangkan pemodelan fungsi dan relasi diskret didukung oleh [S3] dan [S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap parameter sebagai fakta tetap, mencampurkan data kalibrasi dengan data uji tanpa penandaan, atau menafsirkan frekuensi sampel sebagai nilai universal tanpa memeriksa populasi dan periode.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa apakah kompleksitas ukuran masalah masih dapat dihitung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menilai pertumbuhan ukuran representasi dan kebutuhan komputasi agar kelayakan perhitungan dapat diperkirakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa ukuran kasus yang akan dimodelkan masih dapat diproses dengan sumber daya dan batas waktu yang tersedia, tanpa mengubah pemeriksaan kelayakan menjadi pelajaran algoritma.</p>
  <h4>Poin bahasan</h4><p>Catat parameter ukuran masukan, jumlah keadaan atau simpul, jumlah relasi atau sisi, panjang representasi, dan batas sumber daya. Bedakan ukuran masukan dari jumlah kemungkinan objek: masalah dengan representasi ringkas dapat memiliki ruang kemungkinan yang tumbuh cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas waktu \(T(n)\) menyatakan pertumbuhan jumlah operasi terhadap ukuran masukan \(n\), sedangkan kompleksitas ruang \(S(n)\) menyatakan pertumbuhan kebutuhan memori. Notasi \(O(f(n))\) memberi batas atas asimtotik hingga faktor konstanta untuk pertumbuhan yang dibandingkan; notasi itu sendiri bukan perkiraan waktu nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi \(n\), struktur yang direpresentasikan, dan pertumbuhan \(T(n)\) serta \(S(n)\) dari metode yang direncanakan. Bandingkan estimasi dengan anggaran nyata \(T(n)\leq T_{\max}\) dan \(S(n)\leq S_{\max}\), lalu uji beberapa ukuran masukan yang relevan dan laporkan perangkat serta kondisi pengujian. Analisis dan teknik algoritmik terperinci berada di luar subbab ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika model menyimpan seluruh pasangan terurut dari \(n=100\) unsur, jumlah pasangan termasuk pasangan diri ialah \(n^2=10.000\); untuk \(n=1.000\), jumlahnya \(1.000.000\). Jawaban: pertumbuhan kuadratik membuat kenaikan sepuluh kali pada \(n\) menghasilkan seratus kali pasangan. Latihan inti: identifikasi ukuran representasi untuk graf dengan \(v\) simpul dan paling banyak \(v(v-1)/2\) sisi.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada penilaian ukuran dan kelayakan sumber daya; pembuktian efisiensi dan rancangan algoritma penyelesaian menjadi ranah rumpun 02–05, selaras dengan [S2].</p>
  <h4>Keterkaitan</h4><p>Perbandingan pertumbuhan dan notasi asimtotik berkaitan dengan [S1] dan [S2]; representasi graf dan struktur diskret berkaitan dengan [S3] dan [S4].</p>
  <h4>Kesalahan umum</h4><p>Menganggap \(O(n^2)\) selalu tidak layak atau selalu layak, mengabaikan konstanta dan memori, atau mengukur hanya kasus kecil yang tidak mencerminkan ukuran penggunaan sebenarnya.</p>
  </details>
  <details>
  <summary><h3>D. Mengidentifikasi risiko keputusan bila asumsi dunia nyata bergeser</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan perubahan asumsi model dengan kemungkinan perubahan keluaran dan dampak keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat asumsi yang bila berubah dapat membuat rekomendasi model tidak berlaku, dan menetapkan sinyal untuk meninjau ulang keputusan.</p>
  <h4>Poin bahasan</h4><p>Daftarkan asumsi mengenai batas sistem, definisi keadaan, kapasitas, aturan relasi, serta kestabilan parameter. Untuk tiap asumsi, catat bukti pendukung, cara pemantauan, pihak terdampak, konsekuensi pelanggaran, dan tindakan sementara.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(A\) adalah asumsi dasar, \(A'\) kondisi yang bergeser, dan \(d(M,A)\) keputusan yang dihasilkan model \(M\) di bawah asumsi \(A\). Risiko keputusan muncul ketika \(d(M,A')\) berbeda secara material dari \(d(M,A)\) atau melanggar kendala keselamatan maupun keadilan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun skenario terbatas \(A_1,\ldots,A_r\), hitung keluaran yang relevan \(z_j=M(A_j)\), lalu bandingkan terhadap ambang keputusan \(\tau\). Tandai skenario ketika \(z_j\) melewati \(\tau\), keputusan berubah, atau kendala gagal; tetapkan pemicu pemantauan dan prosedur penghentian atau peninjauan. Skenario bukan ramalan probabilistik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kapasitas yang diasumsikan 10 unit menghasilkan rencana 9 unit; jika kapasitas turun menjadi 8, maka \(9&gt;8\) dan rencana melanggar batas. Jawaban: keputusan perlu dihentikan atau dihitung ulang sebelum diterapkan. Latihan inti: pilih tiga asumsi model penjadwalan dan tuliskan perubahan, indikator pemantauan, serta dampak keputusan untuk masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan peluang terjadinya skenario atau nilai kerugian harapan; analisis peluang merupakan cakupan cabang Probabilitas.</p>
  <h4>Keterkaitan</h4><p>Pengujian model terhadap variasi asumsi melengkapi pemodelan relasi dan batasan dalam [S3] dan [S4]; dampak perubahan parameter pada persamaan beda terkait dengan [S5].</p>
  <h4>Kesalahan umum</h4><p>Mencatat asumsi tanpa menetapkan indikator pemantauan, menganggap satu skenario alternatif mencakup semua perubahan, atau terus menggunakan rekomendasi setelah syarat dasarnya tidak lagi terpenuhi.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun rekomendasi perbaikan bertahap berbasis temuan uji</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah temuan pengujian menjadi urutan perbaikan yang dapat diverifikasi sebelum model diperluas penggunaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan tindakan perbaikan menurut dampak terhadap validitas, biaya pelaksanaan, ketergantungan, dan kemudahan pengujian ulang.</p>
  <h4>Poin bahasan</h4><p>Pisahkan temuan tentang data, asumsi, representasi, dan keluaran. Untuk setiap tindakan, tentukan penanggung jawab, keluaran yang diharapkan, kriteria selesai, pengujian ulang, dan syarat untuk melanjutkan ke tahap berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan status \(s\in\{\text{tahan},\text{perbaiki},\text{uji ulang},\text{lanjut terbatas}\}\). Suatu temuan \(f_i\) menjadi tindakan \(a_i\) bila terdapat hubungan yang dapat dijelaskan antara penyebab terukur, perubahan yang direncanakan, dan kriteria verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan tindakan secara kualitatif berdasarkan dampak dan urgensi, bukan dengan skor semu yang tidak divalidasi. Untuk tiap tindakan, tetapkan kondisi awal \(b_i\), kriteria target \(t_i\), dan hasil uji ulang \(r_i\); tandai selesai hanya jika \(r_i\) memenuhi \(t_i\) dan tidak merusak kendala lain yang telah disepakati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: uji menemukan 3 dari 20 kasus melanggar kapasitas, yaitu \(3/20=0{,}15\) kasus pada kumpulan uji. Jawaban: tindakan awal ialah menelusuri sumber pelanggaran kapasitas, memperbaiki representasi kendala bila diperlukan, lalu mengulang uji pada kasus yang sama dan kasus tambahan; proporsi uji bukan taksiran peluang umum. Latihan inti: susun tiga tahap perbaikan untuk model yang parameternya belum didukung data memadai.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan tata kelola proyek atau menjamin keberhasilan implementasi; rekomendasi harus disetujui pihak yang bertanggung jawab atas sistem nyata.</p>
  <h4>Keterkaitan</h4><p>Urutan pemeriksaan dan validasi spesifikasi berhubungan dengan praktik perancangan algoritma dalam [S2] serta pemodelan matematika diskret dalam [S3] dan [S6].</p>
  <h4>Kesalahan umum</h4><p>Mengusulkan perubahan tanpa kriteria selesai, menggabungkan terlalu banyak perubahan sehingga penyebab perbaikan tidak dapat ditelusuri, atau menyatakan model siap hanya karena satu uji ulang berhasil.</p>
  </details>
  <details>
  <summary><h3>F. Matriks kelayakan: sederhana, akurat, terverifikasi, dan etis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum kelayakan model melalui empat dimensi yang dinilai terpisah dan disertai bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan format keputusan yang transparan agar kesederhanaan, ketepatan, verifikasi, dan kelayakan etis tidak dilebur menjadi satu skor yang menutupi kelemahan.</p>
  <h4>Poin bahasan</h4><p>Nilai kesederhanaan dari keterjelasan struktur dan asumsi; akurasi dari ukuran kesesuaian yang ditetapkan; verifikasi dari pemeriksaan rumus, batas, dan implementasi; serta etika dari dampak pada pihak terdampak, privasi, akses, dan kemungkinan perlakuan tidak adil. Setiap nilai harus memiliki bukti dan penanggung jawab.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks \(K=(k_{ij})\) memuat dimensi \(i\in\{S,A,V,E\}\) dan butir pemeriksaan \(j\). Status tiap butir dapat berupa lulus, bersyarat, gagal, atau belum dinilai; status “belum dinilai” tidak boleh disamakan dengan lulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi setiap sel dengan status, bukti, dan tindak lanjut. Terapkan aturan gerbang: model tidak direkomendasikan untuk penggunaan yang berdampak jika ada butir keselamatan atau etika berstatus gagal, atau jika kriteria akurasi wajib tidak terpenuhi. Keputusan akhir mencatat ruang penggunaan yang diizinkan, batas, tanggal tinjau, dan pihak penyetuju.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: matriks empat dimensi memberi status sederhana=lulus, akurat=bersyarat, terverifikasi=lulus, etis=belum dinilai. Jawaban: model belum layak direkomendasikan untuk penggunaan berdampak karena dimensi etis belum dinilai dan akurasi masih bersyarat. Latihan inti: buat matriks empat dimensi untuk model penugasan giliran, dengan satu bukti dan satu kriteria keputusan bagi tiap dimensi.</p>
  <h4>Batas Cakupan</h4><p>Matriks ini alat dokumentasi dan peninjauan, bukan sertifikasi hukum atau pengganti penilaian etis oleh pihak terdampak; pembahasan peluang dan kerugian harapan tetap di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Ketepatan definisi, relasi, dan pembuktian terkait dengan [S3] dan [S4]; pemeriksaan batas perhitungan berhubungan dengan [S1] dan [S2], sedangkan prinsip pemodelan diskret juga dibahas dalam [S6] dan [S7].</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan semua dimensi menjadi satu skor yang memungkinkan kegagalan etis tertutupi akurasi tinggi, tidak menyimpan bukti untuk status, atau memakai label “terverifikasi” tanpa menyebut apa yang diperiksa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menggabungkan Beberapa Struktur Diskret dalam Satu Kasus</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan kasus yang memerlukan lebih dari satu struktur diskret dan menjelaskan hubungan antarsubmodelnya. Pembahasan dibatasi pada formulasi, asumsi, dan pemeriksaan konsistensi; teknik penyelesaian graf, penghitungan, dan rekursi dibahas dalam rumpun terkait.</p>
  <details>
  <summary><h3>A. Memadukan graf jaringan dengan penghitungan jalur valid</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan jalur yang memenuhi aturan kasus sebagai objek graf yang dapat dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan jaringan dan aturan kelayakan perjalanan menjadi graf berarah beserta himpunan jalur valid yang terdefinisi jelas.</p>
  <h4>Poin bahasan</h4><p>Tetapkan simpul sebagai lokasi atau keadaan, sisi sebagai perpindahan yang diizinkan, serta aturan validitas seperti larangan mengunjungi simpul tertentu atau batas jumlah langkah. Nyatakan apakah jalur dibedakan berdasarkan urutan sisi atau hanya berdasarkan simpul yang dilalui [S3][S4][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan graf berarah \(G=(V,E)\), simpul awal \(s\), simpul tujuan \(t\), dan himpunan jalur valid \(\mathcal{P}_{s,t}\). Jalur valid adalah urutan sisi yang berawal di \(s\), berakhir di \(t\), dan memenuhi seluruh kendala yang dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan jumlah objek sebagai \(N=|\mathcal{P}_{s,t}|\). Jika jalur dibatasi tepat \(k\) sisi, gunakan \(\mathcal{P}_{s,t}^{(k)}\) dan \(N_k=|\mathcal{P}_{s,t}^{(k)}|\); tetapkan terlebih dahulu apakah pengulangan simpul atau sisi diperbolehkan. Formulasi ini tidak menetapkan algoritme untuk menghitung \(N_k\) [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada sisi \(s\to a,\ s\to b,\ a\to t,\ b\to t,\ a\to b\), jalur sederhana dari \(s\) ke \(t\) adalah \(s\to a\to t,\ s\to b\to t,\ s\to a\to b\to t\), sehingga \(N=3\). Jawaban: tiga jalur, dengan simpul tidak berulang. Latihan inti: tambahkan larangan melewati \(b\), lalu tuliskan himpunan jalur valid dan jumlahnya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menentukan objek dan aturan validitas, bukan teknik pencacahan jalur atau optimasi lintasan; teknik tersebut berada pada rumpun graf dan penghitungan [S2][S7].</p>
  <h4>Keterkaitan</h4><p>Model jalur dapat menjadi masukan bagi submodel jadwal atau aliran stok, asalkan tiap perpindahan memiliki makna waktu dan kapasitas yang dinyatakan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jalur dengan urutan simpul tanpa menyatakan perlakuan terhadap sisi paralel, atau menyebut jalur “valid” tanpa mendefinisikan kendalanya.</p>
  </details>
  <details>
  <summary><h3>B. Memadukan model rekursi stok dengan jadwal pengiriman graf</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan perubahan stok per periode dengan pengiriman yang hanya dapat berlangsung melalui sisi dan jadwal tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun antarmuka antara keadaan stok berindeks waktu dan pengiriman berindeks sisi graf tanpa mengaburkan satuan atau waktu.</p>
  <h4>Poin bahasan</h4><p>Bedakan stok awal, penerimaan, pengiriman keluar, dan stok akhir. Nyatakan waktu tempuh sisi, periode pencatatan, serta apakah pengiriman tiba pada periode keberangkatan atau periode berikutnya [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk simpul \(v\) dan periode \(t\), \(I_{v,t}\) ialah stok akhir; \(D_{v,t}\) ialah penerimaan lokal; \(x_{uv,t}\) ialah jumlah wysyłki yang berangkat dari \(u\) ke \(v\) pada \(t\). Gunakan istilah “jumlah pengiriman” sebagai pengganti istilah asing pada implementasi model; \(L_{uv}\) menyatakan waktu tempuh sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis neraca \(I_{v,t}=I_{v,t-1}+D_{v,t}+\sum_{u:(u,v)\in E}x_{uv,t-L_{uv}}-\sum_{w:(v,w)\in E}x_{vw,t}\), dengan \(x_{uv,\tau}=0\) untuk \(\tau&lt;0\). Tetapkan syarat \(I_{v,t}\geq0\), satuan, dan batas kapasitas secara terpisah; persamaan hanya berlaku jika konvensi waktu kedatangan tersebut dipilih [S3][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: \(I_{v,0}=5\), \(D_{v,1}=2\), penerimaan terjadwal sebesar 3, dan pengiriman keluar sebesar 4 memberi \(I_{v,1}=5+2+3-4=6\). Jawaban: stok akhir 6 unit. Latihan inti: ubah waktu tempuh sisi menjadi dua periode dan tulis indeks penerimaan untuk stok pada periode \(t\).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini merumuskan neraca dan kesesuaian jadwal, bukan mencari jadwal optimal atau menyelesaikan persoalan aliran jaringan [S2][S5].</p>
  <h4>Keterkaitan</h4><p>Graf menyediakan sisi dan waktu tempuh; relasi rekursi menghubungkan stok antarperiode. Keduanya harus memakai himpunan simpul dan kalender yang kompatibel.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pengiriman sebagai penerimaan pada periode keberangkatan meskipun waktu tempuh positif, atau mencampur stok dalam unit barang dengan arus dalam unit barang per periode.</p>
  </details>
  <details>
  <summary><h3>C. Menjaga konsistensi indeks dan notasi antar-submodel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan aturan indeks agar simbol yang menghubungkan submodel selalu merujuk pada objek, periode, dan satuan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pergeseran arti variabel ketika graf, penghitungan, dan rekursi digabungkan.</p>
  <h4>Poin bahasan</h4><p>Buat kamus simbol; bedakan indeks simpul, sisi, periode, dan jenis barang; tetapkan apakah indeks waktu dimulai dari 0 atau 1. Catat domain dan satuan setiap variabel [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Nyatakan \(v\in V\), \((u,v)\in E\), dan \(t\in\{0,\ldots,T\}\). Misalnya, \(I_{v,t}\) adalah stok di \(v\) pada akhir periode \(t\), sedangkan \(x_{uv,t}\) adalah jumlah yang berangkat pada awal periode \(t\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap simbol, dokumentasikan nama, domain indeks, satuan, dan konvensi waktu. Periksa kesesuaian indeks pada setiap ruas persamaan; misalnya penerimaan pada \(t\) dari sisi dengan waktu tempuh \(L_{uv}\) harus merujuk keberangkatan \(t-L_{uv}\), bukan \(t\), bila kedatangan tertunda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika \(L_{uv}=2\) dan \(t=5\), jumlah yang tiba pada periode 5 adalah \(x_{uv,3}\). Jawaban: indeks keberangkatan 3. Latihan inti: buat kamus simbol untuk model dua simpul, satu sisi, dan tiga periode, termasuk satuan setiap variabel.</p>
  <h4>Batas Cakupan</h4><p>Aturan notasi membantu spesifikasi model dan tidak menggantikan pembuktian atau metode penyelesaian persamaan rekursi [S4][S5].</p>
  <h4>Keterkaitan</h4><p>Kamus simbol menjadi kontrak bersama bagi submodel graf, stok, dan penghitungan jalur, serta dasar pemeriksaan masukan-keluaran.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan \(t\) untuk periode sekaligus jumlah langkah tanpa penanda, mengubah arti “stok” dari stok awal menjadi stok akhir, atau menjumlahkan besaran dengan satuan berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Mengisolasi kesalahan saat dua submodel saling berinteraksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pemeriksaan untuk membedakan kesalahan pada submodel tunggal dari kesalahan pada sambungan antarsubmodel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan letak ketidakcocokan dengan menguji masukan, keluaran, dan asumsi penghubung secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Periksa validitas graf, konsistensi persamaan stok, domain indeks, konservasi jumlah, dan kecocokan kalender. Gunakan kasus kecil dengan nilai yang dapat diperiksa langsung sebelum menggabungkan kasus umum [S3][S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Sebut pemeriksaan lokal sebagai syarat yang hanya melibatkan satu submodel; pemeriksaan antarmuka menguji kesamaan objek atau nilai yang dipertukarkan oleh dua submodel, seperti sisi terjadwal dan arus keluar stok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi berurutan: (1) periksa domain dan satuan, (2) uji tiap submodel dengan masukan contoh, (3) cocokkan nilai keluaran dengan masukan pasangan, (4) uji neraca jumlah dan batas nonnegatif. Jika gagal, telusuri pertama kali nilai berbeda pada batas antarmuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: stok awal 8, penerimaan 1, dan pengiriman keluar 4 semestinya memberi stok akhir \(8+1-4=5\); jika submodel stok menerima pengiriman 5 dari jadwal, hasilnya \(8+1-5=4\). Jawaban: selisih satu unit berada pada nilai pengiriman antarmuka, bukan pada operasi penjumlahan stok. Latihan inti: rancang dua pemeriksaan untuk mendeteksi sisi yang tidak ada dalam graf tetapi tercantum pada jadwal.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan yang dijelaskan menguji konsistensi spesifikasi, bukan menjamin ketepatan asumsi dunia nyata atau membuktikan optimalitas solusi [S2][S4].</p>
  <h4>Keterkaitan</h4><p>Hasil pemeriksaan menjadi catatan asumsi dan dasar dokumentasi antarmuka pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengubah beberapa asumsi sekaligus saat menelusuri selisih, sehingga sumber kesalahan tidak dapat diisolasi; atau menganggap lolos pemeriksaan aritmetika berarti model sudah mewakili kasus dengan benar.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi antarmuka masukan-keluaran antar-submodel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan kontrak data agar setiap submodel menerima dan menghasilkan besaran dengan arti yang eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan pertukaran data, syarat penerimaan, dan keluaran yang dapat diperiksa ketika submodel disusun menjadi satu model kasus.</p>
  <h4>Poin bahasan</h4><p>Catat nama variabel, bentuk data, indeks, satuan, batas nilai, asumsi waktu, dan pihak yang menghasilkan atau memakai nilai. Tandai pula kondisi ketika data wajib tersedia atau boleh kosong [S3][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka masukan-keluaran adalah spesifikasi nilai yang diserahkan satu submodel kepada submodel lain. Contohnya, jadwal graf menghasilkan \(x_{uv,t}\), lalu model stok menggunakannya sebagai arus keluar atau penerimaan tertunda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap pertukaran, tulis format \((\text{nama},\text{indeks},\text{satuan},\text{syarat})\). Contoh kontrak: \(x_{uv,t}\in\mathbb{Z}_{\geq0}\), dalam unit barang, hanya untuk \((u,v)\in E\) dan \(0\leq t\leq T\); pemakai menggeser indeks sebesar waktu tempuh \(L_{uv}\).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: antarmuka menyerahkan \(x_{uv,2}=4\) unit dan \(L_{uv}=1\); submodel stok mencatat penerimaan 4 unit pada periode 3 sesuai konvensi kedatangan satu periode kemudian. Jawaban: nilai diterima pada indeks 3. Latihan inti: tulis kontrak untuk keluaran himpunan jalur valid, termasuk aturan urutan sisi dan penanganan jalur kosong.</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi ini menetapkan format dan makna pertukaran data, bukan merancang perangkat lunak atau algoritme komputasi tertentu.</p>
  <h4>Keterkaitan</h4><p>Kontrak antarmuka merangkum notasi bersama, asumsi waktu, dan hasil pemeriksaan konsistensi dari seluruh subbab.</p>
  <h4>Kesalahan umum</h4><p>Mendokumentasikan nama variabel tanpa domain atau satuan, tidak menyebut konvensi periode, atau membiarkan penghasil dan pemakai menafsirkan nilai kosong secara berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu: Pemodelan Tata Letak dan Alur Kantin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan denah, perpindahan, antrean, dan konfigurasi tempat duduk sebagai objek diskret yang dapat diperiksa dengan data. Bab ini tidak membahas algoritme untuk mencari lintasan atau menyelesaikan antrean secara optimal, analisis peluang, maupun pemodelan kontinu lintas bidang.</p>
  <details>
  <summary><h3>A. Inventarisasi simpul layanan, meja, dan koridor pada denah kantin</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah denah kantin menjadi inventaris objek dan keterhubungan diskret dengan batas pengamatan yang eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan unsur denah yang diperlukan agar model alur dan kapasitas tidak mencampur lokasi, fasilitas, serta ruang gerak.</p>
  <h4>Poin bahasan</h4><p>Catat pintu masuk, loket pesan dan bayar, titik pengambilan pesanan, meja, koridor, serta pintu keluar. Tetapkan skala denah, periode observasi, kapasitas kursi, dan aturan akses; tandai lokasi yang tidak dapat dilalui sebagai bukan koridor.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan himpunan simpul \(V=L\cup M\cup K\), dengan \(L\) lokasi layanan, \(M\) kelompok meja, dan \(K\) simpang koridor. Atribut simpul dapat berupa jenis, kapasitas \(c(v)\), dan koordinat denah; koridor yang menghubungkan dua lokasi dicatat terpisah sebagai sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan ID unik untuk setiap objek; tetapkan jenis, kapasitas, dan hubungan aksesnya dari denah; lalu periksa bahwa setiap sisi merujuk pada dua simpul terdaftar dan bahwa kapasitas meja sama dengan jumlah kursinya. Nyatakan asumsi, misalnya antrean tidak memakai ruang duduk dan furnitur tetap selama pengamatan [S3][S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: denah memuat pintu masuk \(I\), simpang \(K_1\), loket \(P\), titik ambil \(A\), dan kelompok meja \(M_1\) berkapasitas 4; jumlah simpul yang tercatat adalah \(5\). Jawaban: \(V=\{I,K_1,P,A,M_1\}\), dengan \(c(M_1)=4\). Latihan inti: inventarisasikan simpul dan kapasitas untuk denah dengan dua loket, tiga kelompok meja, dan satu koridor bercabang.</p>
  <h4>Batas Cakupan</h4><p>Inventarisasi tidak mengukur arus kontinu, merancang bangunan, atau menetapkan kapasitas berdasarkan standar keselamatan di luar data kasus.</p>
  <h4>Keterkaitan</h4><p>Inventaris ini menjadi himpunan simpul bagi graf pada Subbab B dan dasar pendataan kursi pada Subbab D [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap meja sebagai koridor, menghitung satu lokasi dua kali, atau mencantumkan kapasitas tanpa satuan dan dasar pengamatan.</p>
  </details>
  <details>
  <summary><h3>B. Memodelkan alur perpindahan pengunjung sebagai graf berarah berbobot</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merepresentasikan perpindahan yang diizinkan dan bobotnya tanpa menganggap bahwa model graf otomatis menentukan rute terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun graf berarah berbobot yang membedakan arah gerak, keterhubungan, dan ukuran biaya perjalanan yang diamati.</p>
  <h4>Poin bahasan</h4><p>Tentukan simpul dari inventaris denah, busur untuk arah yang dapat dilalui, serta bobot seperti jarak dalam meter atau waktu tempuh dalam detik. Catat apakah arah tertentu dilarang, hanya berlaku pada jam tertentu, atau berbagi ruang dengan arus balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf berarah berbobot \(G=(V,E,w)\) memiliki busur \(E\subseteq V\times V\) dan fungsi bobot \(w:E\to\mathbb{R}_{\ge0}\). Jika \(u\to v\) tidak dapat dilalui, busur tersebut tidak dimasukkan; bobot harus menyebut jenis dan satuannya [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk lintasan \(P=(v_0,\ldots,v_r)\), panjang berbobotnya adalah \(W(P)=\sum_{i=0}^{r-1}w(v_i,v_{i+1})\). Bentuk busur dari aturan akses denah, ukur bobot dengan metode yang sama, lalu cocokkan tiap busur dengan catatan lapangan; penjumlahan bobot mendeskripsikan lintasan tertentu, bukan membuktikan lintasan itu optimal [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: \(I\to K_1\) berbobot 6 m, \(K_1\to P\) 4 m, dan \(P\to A\) 3 m; maka \(W(I,K_1,P,A)=6+4+3=13\) m. Jawaban: jarak lintasan tercatat 13 m. Latihan inti: bentuk busur dan hitung bobot lintasan untuk pengunjung yang berjalan dari pintu masuk ke meja melalui titik ambil pesanan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengajarkan pencarian lintasan terpendek, aliran maksimum, atau simulasi gerak kerumunan.</p>
  <h4>Keterkaitan</h4><p>Graf memakai simpul Subbab A; arus yang dihitung pada Subbab E dapat dikaitkan dengan busur graf untuk menemukan lokasi yang perlu diperiksa [S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan busur dua arah dengan satu busur, menjumlahkan bobot berlainan satuan, atau memasukkan hubungan yang terhalang furnitur.</p>
  </details>
  <details>
  <summary><h3>C. Menyusun model antrean diskrit pada loket pembayaran jam puncak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatakan perubahan jumlah pengunjung dalam interval waktu diskret dengan data kedatangan dan pelayanan yang teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan variabel antrean dan aturan pembaruannya agar asumsi waktu, urutan pelayanan, serta batas kapasitas terlihat.</p>
  <h4>Poin bahasan</h4><p>Tentukan panjang interval \(\Delta t\), jumlah pengunjung datang \(a_t\), kapasitas pelayanan \(s_t\), serta jumlah yang menunggu \(q_t\) pada awal interval. Nyatakan apakah pelanggan yang datang dapat dilayani pada interval kedatangannya dan apakah antrean memiliki kapasitas maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk satu antrean dan satu loket, \(q_t\in\mathbb{Z}_{\ge0}\) adalah jumlah yang menunggu pada awal interval \(t\); \(a_t,s_t\in\mathbb{Z}_{\ge0}\) masing-masing jumlah kedatangan dan jumlah maksimum yang dapat dilayani per interval. Model berikut mengasumsikan pelayanan mendahulukan antrean awal dan kedatangan baru tidak langsung dilayani [S1][S3][S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan asumsi tersebut, \(q_{t+1}=\max(0,q_t-s_t)+a_t\). Catat \(q_0\), \(a_t\), dan \(s_t\) untuk interval yang sama; hitung pembaruan berurutan dan bandingkan hasilnya dengan jumlah antrean teramati. Jika aturan layanan berbeda, rumus harus disesuaikan dan asumsi dinyatakan [S3][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: \(q_0=3\), \(s_0=2\), dan \(a_0=4\); maka \(q_1=\max(0,3-2)+4=5\). Jawaban: pada awal interval berikutnya terdapat 5 orang menunggu. Latihan inti: hitung \(q_2\) jika \(s_1=3\) dan \(a_1=2\), dengan aturan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Model ini bukan teori peluang atau analisis waktu tunggu stokastik; pengukuran kapasitas pelayanan dan evaluasi kebijakan operasional berada di luar perumusan dasar.</p>
  <h4>Keterkaitan</h4><p>Nilai \(q_t\) dapat dipakai untuk memeriksa apakah ruang antrean memotong koridor yang tercatat pada Subbab A dan B [S3][S5].</p>
  <h4>Kesalahan umum</h4><p>Mencampur jumlah kedatangan per menit dengan kapasitas per lima menit, mengabaikan kondisi awal, atau memakai aturan pelayanan yang tidak sesuai urutan kejadian.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung kombinasi konfigurasi antrean dan tempat duduk valid</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung konfigurasi diskret yang memenuhi batas ruang dan aturan kompatibilitas yang telah ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan pilihan konfigurasi menjadi himpunan kandidat dan menghitung banyaknya pilihan yang sah, tanpa menganggap semua kombinasi layak secara fisik.</p>
  <h4>Poin bahasan</h4><p>Bedakan pilihan posisi antrean dari pilihan kelompok meja; tetapkan batas kapasitas, larangan menutup koridor, dan apakah urutan posisi dianggap berbeda. Nyatakan konfigurasi tidak valid sebelum melakukan penghitungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(Q\) himpunan 3 posisi antrean kandidat dan \(T\) himpunan 4 kelompok meja kandidat. Satu konfigurasi memilih satu posisi antrean dan dua kelompok meja berbeda; dua kelompok meja diperlakukan tak berurutan, sehingga pilihannya dihitung dengan kombinasi [S3][S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika semua pilihan kompatibel, banyak konfigurasi adalah \(|Q|\binom{|T|}{2}\). Jika terdapat pasangan terlarang atau posisi antrean yang menutup akses, keluarkan pilihan tersebut dari himpunan kandidat sebelum menghitung; rumus produk berlaku hanya bila kedua pilihan independen [S3][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari 3 posisi antrean dan 4 kelompok meja, dengan setiap pasangan meja dan posisi antrean dinyatakan valid, diperoleh \(3\binom{4}{2}=3\times6=18\) konfigurasi. Jawaban: 18 konfigurasi valid menurut asumsi contoh. Latihan inti: hitung ulang jika satu posisi antrean tidak kompatibel dengan dua dari empat pilihan pasangan meja.</p>
  <h4>Batas Cakupan</h4><p>Penghitungan tidak menentukan konfigurasi terbaik dan tidak menggantikan pemeriksaan ukuran ruang atau ketentuan aksesibilitas.</p>
  <h4>Keterkaitan</h4><p>Himpunan posisi dan meja berasal dari inventaris Subbab A; aturan kompatibilitas perlu diuji terhadap alur pada Subbab B serta antrean Subbab C [S3][S7].</p>
  <h4>Kesalahan umum</h4><p>Menghitung pasangan meja sebagai permutasi, mengalikan pilihan yang saling bergantung, atau menyebut konfigurasi valid sebelum menerapkan semua batasan.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kelayakan, titik macet, dan rekomendasi tata letak berbasis data</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji konsistensi model terhadap pengamatan dan menyusun rekomendasi yang dapat ditelusuri ke data serta asumsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah model tata letak memenuhi batas yang dicatat dan menunjukkan bagian yang perlu ditinjau berdasarkan ukuran diskret.</p>
  <h4>Poin bahasan</h4><p>Periksa kecocokan inventaris dengan denah, legalitas busur graf, satuan bobot, konsistensi hitungan antrean, kapasitas meja, serta kompatibilitas konfigurasi. Gunakan jumlah pengguna per interval pada simpang atau ruas sebagai indikator observasi, bukan klaim sebab-akibat otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan \(f_t(e)\) adalah jumlah pengunjung yang tercatat melewati busur \(e\) selama interval \(t\), dan \(r(e)\) adalah batas kapasitas operasional yang ditetapkan pengelola dalam satuan orang per interval. Rasio \(u_t(e)=f_t(e)/r(e)\), untuk \(r(e)>0\), menandai tingkat pemakaian relatif terhadap batas yang dinyatakan [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan \(u_t(e)\) dengan 1; nilai di atas 1 menandakan pengamatan melampaui batas yang diasumsikan dan perlu verifikasi. Cocokkan lonjakan \(q_t\) dengan lokasi antrean pada denah, periksa hambatan dan arah busur, lalu rekomendasikan perubahan hanya jika didukung pengukuran berulang serta tidak melanggar batas akses; dokumentasikan data sebelum dan sesudah untuk evaluasi [S2][S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada koridor dengan batas operasional \(r(e)=12\) orang per interval, tercatat \(f_t(e)=15\); maka \(u_t(e)=15/12=1{,}25\). Jawaban: catatan melampaui batas sebesar 25% dari nilai batas, sehingga koridor perlu diperiksa; angka ini sendiri belum membuktikan penyebab kemacetan. Latihan inti: bandingkan dua interval dengan \(r(e)=10\) dan catatan 8 serta 11 orang, lalu tuliskan pemeriksaan data yang diperlukan sebelum menyarankan perubahan.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak mengklaim membuktikan keselamatan bangunan, menghitung peluang kemacetan, atau mencari tata letak optimum; penilaian demikian memerlukan kriteria dan keahlian tambahan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan menyatukan simpul dan kapasitas Subbab A, graf Subbab B, dinamika antrean Subbab C, serta batas konfigurasi Subbab D [S2][S3][S4].</p>
  <h4>Kesalahan umum</h4><p>Menyebut lokasi sebagai titik macet hanya dari satu pengamatan, membandingkan interval berbeda tanpa penyesuaian, atau memberi rekomendasi yang tidak dapat dilacak ke batas dan data.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Terverifikasi</h2></summary>
<ul>
<li><strong>[S1]</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994). <em>Concrete Mathematics: A Foundation for Computer Science</em> (ed. ke-2). Addison-Wesley. ISBN 978-0-201-55802-9 (ISBN-10 0-201-55802-5).</li>
<li><strong>[S2]</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022). <em>Introduction to Algorithms</em> (ed. ke-4). The MIT Press. ISBN 978-0-262-04630-5.</li>
<li><strong>[S3]</strong> Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
<li><strong>[S4]</strong> Epp, S. S. (2020 [terbit Des 2018]). <em>Discrete Mathematics with Applications</em> (ed. ke-5). Cengage. ISBN 978-1-337-69419-3.</li>
<li><strong>[S5]</strong> Elaydi, S. (2005). <em>An Introduction to Difference Equations</em> (ed. ke-3). Springer. ISBN 0-387-23059-9.</li>
<li><strong>[S6]</strong> Levin, O. (2024). <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4). <a href="https://discrete.openmathbooks.org/dmoi4/dmoi4.html">https://discrete.openmathbooks.org/dmoi4/dmoi4.html</a></li>
<li><strong>[S7]</strong> Brualdi, R. A. (2010). <em>Introductory Combinatorics</em> (ed. ke-5). Pearson. ISBN 978-0-13-602040-0.</li>
</ul>
</details>
