<h1>Operasi Paralel Generator Sinkron</h1>

<p><strong>Identitas Berkas:</strong> Bidang 04 (04. KELISTRIKAN) | Cabang: 03. Mesin Listrik, Motor, dan Transformator | Rumpun: Mesin Sinkron dan Generator | Buku 11 dari rumpun Mesin Sinkron dan Generator | Nomor Urut Master Tracker: 104 (Baris 111).</p>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Synchronization (voltage, frequency, phase, phase sequence); synchronizing lamp/P.T.; load sharing (MW and MVAR); reverse power relay. TIDAK membahas islanding (dibahas di bidang 04 KELISTRIKAN, rumpun Integrasi Energi Terbarukan dan Jaringan Cerdas).</p>

<p><strong>Struktur:</strong> 23 bab, 118 subbab (Bab 4, 11, dan 18 memuat 6 subbab; 20 bab lainnya memuat 5 subbab).</p>

<p><strong>Sumber Acuan Utama:</strong></p>
<ul>
  <li>[S1] Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (Edisi ke-5). McGraw-Hill. <a href="https://elcom-team.com/Subjects/%D8%A2%D9%84%D8%A7%D8%AA%20%D9%83%D9%87%D8%B1%D8%A8%D8%A7%D8%A6%D9%8A%D8%A9%201/%D8%A7%D9%84%D9%83%D8%AA%D8%A8%20%D9%88%20%D8%A7%D9%84%D8%AD%D9%84%D9%88%D9%84/machine-book-(5th-ed)-compressed.pdf">Tautan PDF</a></li>
  <li>[S2] Fitzgerald, A. E., Kingsley, C. Jr., &amp; Umans, S. D. (2003). <em>Electric Machinery</em> (Edisi ke-6, ISBN 0-07-112193-5). McGraw-Hill. <a href="https://uodiyala.edu.iq/uploads/PDF%20ELIBRARY%20UODIYALA/EL99/Electric%20Machinery.pdf">Tautan PDF</a></li>
  <li>[S3] Caterpillar. <em>Generator Set Compliance with IEEE Standard 1547-2018</em> (Technical White Paper). <a href="https://www.cat.com/en_TH/by-industry/electric-power/Articles/White-papers/generator-set-compliance-with-ieee-standard-1547.html">Tautan Dokumen</a></li>
  <li>[S4] DCA UK (2026). <em>What Is Parallel Operation and Synchronization in Generator Systems</em>. <a href="https://www.dcauk.org/articles/what-is-parallel-operation-and-synchronization-in-generator-systems">Tautan Artikel</a></li>
  <li>[S5] RelayProtect (2026). <em>How Generator Differential Protection Works: 87G (IEEE Std C37.102-2023 &amp; IEC 60255-1:2022)</em>. <a href="https://relayprotect.com/generator-differential-protection-working-principle/">Tautan Artikel</a></li>
</ul>

<details>
<summary><h2>Bab 1: Alasan Teknis dan Arsitektur Operasi Paralel Generator Sinkron</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas alasan teknis, pilihan arsitektur, dan prinsip dasar operasi paralel generator sinkron dalam batas topik buku.</p>

<details>
<summary><h3>A. Keandalan Pasokan dengan Kriteria N+1</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menilai kecukupan kapasitas generator saat satu unit terbesar tidak tersedia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana konfigurasi N+1 mempertahankan kemampuan memasok beban setelah satu unit generator mengalami gangguan atau menjalani pemeliharaan.</p>
<h4>Poin bahasan</h4><p>Kriteria N+1 berarti kapasitas unit yang tersisa setelah satu unit terbesar dilepas masih mampu melayani beban rencana. Evaluasi harus memperhitungkan kapasitas kontinu, faktor daya, derating suhu dan ketinggian, serta batas kemampuan mesin penggerak. Generator yang terhubung paralel juga memerlukan pembagian beban MW dan MVAR yang sesuai rating setiap unit [S1] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>N adalah jumlah unit yang diperlukan untuk memenuhi beban rencana, sedangkan N+1 menunjukkan tersedianya satu unit tambahan. P<sub>i</sub> adalah daya aktif unit i dalam kW; P<sub>L</sub> adalah beban aktif total dalam kW. Kapasitas siaga tidak dihitung sebagai kapasitas tersedia jika unit tersebut tidak dapat dioperasikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dasar N+1: jumlah kapasitas kontinu unit yang tersisa setelah unit terbesar dikeluarkan harus lebih dari atau sama dengan beban rencana. Prosedur: tetapkan beban puncak, pilih unit yang dianggap tidak tersedia, hitung kapasitas tersisa setelah derating, lalu periksa kecukupan daya aktif dan daya semu serta batas pembagian beban.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: terdapat tiga generator, masing-masing berkapasitas kontinu 500 kW, dan beban rencana 900 kW. Jika satu unit 500 kW tidak tersedia, kapasitas tersisa adalah 2 × 500 = 1.000 kW. Margin kapasitasnya 1.000 − 900 = 100 kW, sehingga syarat daya aktif N+1 terpenuhi. Beban setiap unit yang tersisa pada pembagian rata adalah 900 ÷ 2 = 450 kW, atau 90 persen dari rating masing-masing. Latihan: fasilitas memiliki empat unit 400 kW dan beban puncak 1.050 kW; hitung kapasitas tersisa serta margin setelah satu unit terbesar tidak tersedia.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan kapasitas berdasarkan profil gangguan jaringan atau membahas islanding. Penilaian N+1 di sini terbatas pada ketersediaan kapasitas generator dan pembagian beban.</p>
<h4>Keterkaitan</h4><p>Kriteria N+1 menjadi dasar penentuan jumlah unit, skema pemeliharaan bergilir, dan kebutuhan konfigurasi busbar yang dijelaskan pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menjumlahkan rating nominal tanpa derating, mengabaikan unit terbesar saat uji kontingensi, atau menganggap kapasitas kW dan kVA dapat dipertukarkan tanpa memeriksa faktor daya.</p>
</details>

<details>
<summary><h3>B. Efisiensi Bahan Bakar pada Kurva Beban</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana pemilihan jumlah unit yang beroperasi memengaruhi konsumsi bahan bakar pada beban tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan konsumsi bahan bakar beberapa unit pada satu titik beban dengan menggunakan kurva konsumsi yang dinyatakan secara eksplisit.</p>
<h4>Poin bahasan</h4><p>Konsumsi bahan bakar per kWh tidak selalu tetap terhadap beban. Keputusan jumlah unit yang dijalankan perlu mempertimbangkan kurva konsumsi, batas beban minimum dan maksimum, efisiensi mesin penggerak, serta kemampuan generator membagi MW dan MVAR setelah tersinkron [S1] [S2] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>F adalah laju konsumsi bahan bakar dalam liter per jam, P adalah daya aktif dalam kW, dan F(P) adalah model kurva konsumsi ilustratif. Konsumsi spesifik bahan bakar pada suatu titik adalah F dibagi P, dengan satuan liter per kWh.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk model ilustratif F(P) = 30 + 0,20P + 0,0001P² liter per jam, hitung F setiap unit pada pembagian beban yang dipilih, jumlahkan hasilnya, lalu bandingkan konsumsi total untuk beban sistem yang sama. Model ini hanya berlaku dalam rentang operasi yang diasumsikan dan bukan kurva pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: beban total 800 kW dilayani oleh dua unit identik, masing-masing pada 400 kW. Konsumsi satu unit adalah 30 + (0,20 × 400) + (0,0001 × 400²) = 126 liter per jam; konsumsi dua unit adalah 252 liter per jam. Jika satu unit mampu beroperasi pada 800 kW, konsumsinya adalah 30 + (0,20 × 800) + (0,0001 × 800²) = 254 liter per jam. Berdasarkan model ini, dua unit menghemat 254 − 252 = 2 liter per jam pada titik tersebut. Sebelum memilih konfigurasi, operator tetap harus memeriksa batas operasi, cadangan kapasitas, serta kebutuhan daya reaktif. Latihan: gunakan model yang sama untuk membandingkan satu unit pada 600 kW dengan dua unit pada 300 kW per unit; nyatakan konsumsi total masing-masing.</p>
<h4>Batas Cakupan</h4><p>Perhitungan menggunakan kurva contoh, bukan data konsumsi pabrikan. Pembahasan tidak mencakup optimasi otomatis berbasis prakiraan beban atau islanding.</p>
<h4>Keterkaitan</h4><p>Pembagian MW menentukan titik kerja mesin penggerak pada kurva bahan bakar, sementara pembagian MVAR dan faktor daya turut membatasi kemampuan generator yang sedang beroperasi.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap pembagian beban rata selalu paling hemat, mengabaikan konsumsi tanpa beban, atau membandingkan liter per jam tanpa memastikan total daya keluaran dan batas operasi setara.</p>
</details>

<details>
<summary><h3>C. Pemeliharaan Bergilir Tanpa Padamnya Beban Terlayani</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun prinsip pemeliharaan bergilir dengan memanfaatkan kapasitas unit lain dan prosedur sinkronisasi yang benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan urutan perencanaan untuk mengeluarkan satu generator dari operasi tanpa memutus beban yang tetap dapat dilayani oleh unit-unit lain.</p>
<h4>Poin bahasan</h4><p>Sebelum unit dikeluarkan, pastikan kapasitas tersisa mencukupi beban dan setiap unit tidak melampaui rating kW maupun kVA. Untuk memasukkan unit pengganti ke bus hidup, verifikasi urutan fasa, tegangan, frekuensi, dan sudut fasa dengan instrumen sinkronisasi, termasuk lampu sinkron atau P.T. yang sesuai rancangan. Setelah pemutus ditutup, naikkan beban secara terkendali dan periksa pembagian MW serta MVAR [S1] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>Δf adalah selisih frekuensi generator masuk terhadap bus dalam hertz; Δθ adalah selisih sudut fasa dalam derajat. P<sub>cadangan</sub> adalah kapasitas aktif unit yang masih tersedia setelah beban dilayani, bukan sekadar jumlah rating terpasang.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan selisih frekuensi kecil dan stabil, laju perubahan sudut fasa kira-kira 360 × Δf derajat per detik. Urutan kerja: verifikasi kapasitas N+1, cocokkan urutan fasa, ukur tegangan dan frekuensi, amati sudut fasa melalui alat yang disetujui, tutup pemutus pada kondisi yang diizinkan prosedur, lalu pindahkan beban secara bertahap sebelum mengisolasi unit untuk pemeliharaan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: frekuensi generator masuk 50,1 Hz dan frekuensi bus 50,0 Hz, sehingga Δf = 0,1 Hz. Laju perubahan sudut kira-kira 360 × 0,1 = 36 derajat per detik. Jika sudut awal 5 derajat dan bergerak menuju titik sefasa, waktu perkiraan untuk mencapai titik tersebut adalah 5 ÷ 36 = 0,139 detik. Karena sudut terus berubah, operator harus mengikuti indikasi sinkronisasi dan prosedur pemutus, bukan mengandalkan perkiraan waktu saja. Latihan: jika selisih frekuensi 0,08 Hz dan sudut awal 4 derajat bergerak menuju sefasa, hitung laju perubahan sudut dan waktu perkiraannya.</p>
<h4>Batas Cakupan</h4><p>Keberlanjutan layanan bergantung pada kecukupan kapasitas dan konfigurasi instalasi. Subbab ini tidak membahas islanding atau prosedur rinci isolasi keselamatan kerja.</p>
<h4>Keterkaitan</h4><p>Pemeliharaan bergilir mengandalkan kecukupan N+1, prosedur sinkronisasi, dan fleksibilitas busbar yang dibahas pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah melepas unit sebelum memeriksa kapasitas tersisa, menggunakan indikasi urutan fasa yang tidak terverifikasi, atau memindahkan beban tanpa memantau MW, MVAR, tegangan, dan batas arus.</p>
</details>

<details>
<summary><h3>D. Arsitektur Busbar Tunggal dan Ganda</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan jalur koneksi dan fleksibilitas operasi busbar tunggal dengan busbar ganda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan pengaruh pilihan busbar terhadap pengaturan unit, pelaksanaan pemeliharaan, dan kebutuhan perangkat switching.</p>
<h4>Poin bahasan</h4><p>Busbar tunggal menghubungkan beberapa generator dan penyulang pada satu bus bersama, dengan susunan sederhana tetapi gangguan atau pemeliharaan bus dapat berdampak pada bagian yang terhubung. Busbar ganda menyediakan dua bus yang dapat dipilih melalui perangkat switching, sehingga memberi fleksibilitas penataan dan pemeliharaan dengan kebutuhan interlock, proteksi, serta prosedur operasi yang lebih kompleks. Kedua susunan tetap memerlukan pengukuran yang benar untuk sinkronisasi dan pembagian beban [S2] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>Busbar adalah penghantar bersama tempat generator dan penyulang terhubung. P.T. adalah transformator tegangan yang menyediakan sinyal pengukuran untuk rangkaian sinkronisasi atau proteksi sesuai rancangan. Pemutus adalah perangkat untuk menghubungkan atau memisahkan rangkaian daya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan konfigurasi, petakan sumber, bus, pemutus, P.T., penyulang, serta titik pemisahan. Periksa rating arus dan kemampuan hubung singkat berdasarkan studi sistem, lalu pastikan logika interlock mencegah urutan switching yang tidak diizinkan. Setiap generator yang akan diparalelkan harus memenuhi pemeriksaan tegangan, frekuensi, urutan fasa, dan sudut fasa sebelum pemutus ditutup.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dua generator masing-masing berkapasitas 500 kW dipasang pada bus tunggal dan melayani beban 700 kW. Jika satu unit dikeluarkan untuk pemeliharaan, kapasitas tersisa 500 kW, sehingga kekurangan terhadap beban adalah 700 − 500 = 200 kW. Mengubah susunan menjadi busbar ganda saja tidak menambah kapasitas generator; sistem tetap memerlukan kapasitas sumber yang cukup atau pengurangan beban sesuai rancangan. Latihan: tiga generator 400 kW melayani beban 850 kW; hitung margin kapasitas aktif setelah satu unit tidak tersedia dan jelaskan informasi topologi yang perlu diperiksa sebelum merencanakan pemeliharaan bus.</p>
<h4>Batas Cakupan</h4><p>Uraian ini merupakan perbandingan konseptual, bukan desain proteksi atau diagram satu garis untuk instalasi tertentu. Penilaian tidak mencakup islanding.</p>
<h4>Keterkaitan</h4><p>Arsitektur bus memengaruhi pilihan titik ukur P.T., urutan pemutus, dan keluwesan mengeluarkan generator untuk pemeliharaan bergilir.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap busbar ganda otomatis menjamin pasokan tanpa gangguan, mengabaikan interlock, atau menyamakan fleksibilitas switching dengan tambahan kapasitas pembangkitan.</p>
</details>

<details>
<summary><h3>E. Evolusi Standar Paralel Modern dan Batas Proteksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menempatkan prinsip mesin listrik, praktik sinkronisasi, dan acuan standar dalam kerangka pemeriksaan yang terukur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana pemahaman dasar generator sinkron dilengkapi oleh acuan teknis modern untuk sinkronisasi dan proteksi.</p>
<h4>Poin bahasan</h4><p>Prinsip elektromagnetik dan karakteristik mesin menjadi dasar analisis generator sinkron, sedangkan penerapan paralel memerlukan verifikasi sinkronisasi serta proteksi yang sesuai dengan instalasi. Acuan yang disediakan mencakup IEEE 1547-2018 dalam dokumen Caterpillar, materi paralel dan sinkronisasi DCA UK, serta prinsip proteksi generator yang merujuk ANSI 32 dan IEEE C37.102-2023. Relevansi dan persyaratan yang mengikat harus dikonfirmasi terhadap yurisdiksi, kontrak, dan dokumen resmi proyek [S1] [S3] [S4] [S5].</p>
<h4>Definisi &amp; notasi</h4><p>ANSI 32 adalah fungsi proteksi daya arah yang dapat digunakan untuk mendeteksi daya balik sesuai penerapan dan setelan. MW menyatakan daya aktif; MVAR menyatakan daya reaktif. Reverse power relay mengawasi kondisi daya aktif mengalir masuk ke generator, yang dapat menunjukkan mesin penggerak tidak lagi memasok daya mekanis yang diperlukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan pemeriksaan paralel mencakup urutan fasa yang sama, tegangan yang sesuai, frekuensi yang sesuai, dan sudut fasa yang dapat diterima oleh prosedur serta perangkat yang digunakan. Lampu sinkron atau P.T. menyediakan indikasi pengukuran sesuai rancangan. Setelah penyambungan, pantau pembagian MW melalui pengendalian daya mesin penggerak dan pembagian MVAR melalui sistem eksitasi, lalu verifikasi fungsi proteksi termasuk reverse power relay dengan prosedur uji yang disetujui. Nilai setelan tidak ditetapkan dalam bab ini.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: generator beroperasi pada 400 V, 50,0 Hz, dan sudut fasa bus terukur 0 derajat. Generator masuk terukur 396 V, 50,1 Hz, dengan sudut fasa 5 derajat serta urutan fasa yang sama. Selisih tegangan adalah 400 − 396 = 4 V, yaitu 4 ÷ 400 × 100 = 1 persen terhadap tegangan bus. Selisih frekuensi adalah 0,1 Hz. Angka tersebut hanya menggambarkan hasil pengukuran; keputusan penyambungan tetap harus memenuhi batas pada prosedur dan perangkat yang berlaku. Latihan: generator masuk terukur 398 V terhadap bus 400 V, frekuensinya 49,98 Hz terhadap bus 50,00 Hz, dan sudut fasanya 3 derajat; hitung selisih tegangan dalam persen dan selisih frekuensinya.</p>
<h4>Batas Cakupan</h4><p>Pembahasan tidak menetapkan setelan proteksi atau menyatakan bahwa satu dokumen berlaku untuk semua instalasi. Islanding tidak dibahas. Fungsi ANSI 40 dan 87G hanya disebut sebagai acuan proteksi pada sumber, bukan sebagai topik analisis rinci bab ini.</p>
<h4>Keterkaitan</h4><p>Standar dan prosedur melengkapi konsep N+1, pemeliharaan, susunan busbar, serta pembagian MW dan MVAR yang telah dibahas pada subbab sebelumnya.</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memperlakukan materi ringkasan sebagai pengganti standar resmi, menganggap angka contoh sebagai batas penyambungan universal, atau mengabaikan pengujian reverse power relay dan verifikasi alat ukur.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Sinkronisasi dan Empat Syarat Utama Koneksi Bus</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pemeriksaan tegangan, frekuensi, sudut fasa, dan urutan fasa sebelum generator sinkron dikopel ke bus, termasuk penggunaan fasor, slip frekuensi, lampu sinkronisasi, P.T., dan batas sinkronisasi IEEE 1547-2018. Batas standar tersebut dibedakan dari setelan operasional pabrikan dan persyaratan interkoneksi setempat.</p>

<details>
<summary><h3>A. Empat Syarat Sinkronisasi dan Makna Fisiknya</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan empat pemeriksaan listrik dengan risiko jika pemutus ditutup sebelum syaratnya terpenuhi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan syarat tegangan, frekuensi, sudut fasa, dan urutan fasa sebagai pemeriksaan sebelum generator disambungkan ke bus hidup.</p>
<h4>Poin bahasan</h4><p>Tegangan terminal generator dan bus perlu cukup dekat agar tidak timbul arus perata besar; frekuensinya perlu dekat agar sudut relatif tidak bergeser cepat; sudut fasa perlu dekat nol pada saat penutupan; dan urutan fasa harus sama agar pasangan fasa yang dikopel benar. Keempat syarat saling melengkapi, bukan saling menggantikan [S1] [S2].</p>
<h4>Definisi &amp; notasi</h4><p>V<sub>g</sub> dan V<sub>b</sub> adalah tegangan generator dan bus pada besaran ukur yang sama, umumnya tegangan antar-fasa RMS. f<sub>g</sub> dan f<sub>b</sub> adalah frekuensi masing-masing, sedangkan Δθ adalah sudut fasa generator dikurangi sudut fasa bus. Urutan fasa menyatakan urutan waktu lintasan fasa, misalnya ABC atau ACB.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung selisih tegangan ΔV = |V<sub>g</sub> − V<sub>b</sub>| dan selisih frekuensi Δf = f<sub>g</sub> − f<sub>b</sub>. Verifikasi urutan fasa dengan alat uji urutan fasa sebelum kopling. Sesuaikan tegangan eksitasi dan kecepatan penggerak mula, kemudian tunggu Δθ mendekati nol dalam jendela yang ditentukan sebelum memberi perintah tutup pemutus.</p>
<h4>Contoh &amp; latihan</h4><p>Bus tegangan menengah bernilai 6.600 V dan generator 6.534 V. Selisih tegangan adalah |6.534 − 6.600| = 66 V, atau 66/6.600 × 100% = 1%. Jika frekuensi generator 50,05 Hz dan bus 50,00 Hz, maka Δf = 0,05 Hz. Apabila beda sudut terukur 8°, kedua nilai beda tersebut tidak dengan sendirinya membuktikan urutan fasa benar; urutan tetap harus diuji terpisah. Latihan: untuk bus 415 V dan generator 407 V, hitung persentase selisih tegangan terhadap bus dan nyatakan pemeriksaan lain yang belum terjawab.</p>
<h4>Batas Cakupan</h4><p>Pembahasan berfokus pada sinkronisasi generator sinkron ke bus. Bab ini tidak membahas islanding, rancangan sistem proteksi menyeluruh, atau prosedur kerja langsung pada peralatan bertegangan.</p>
<h4>Keterkaitan</h4><p>Empat pemeriksaan ini menjadi dasar untuk membaca diagram fasor pada Subbab B, memahami laju perubahan sudut pada Subbab C, dan menafsirkan batas sinkronisasi pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap frekuensi yang sama menjamin sudut fasa sudah sesuai, menyamakan urutan fasa dengan sudut sesaat, atau membandingkan tegangan dengan besaran ukur yang berbeda.</p>
</details>

<details>
<summary><h3>B. Representasi Fasor Dua Sumber AC</h3></summary>
<p><strong>Catatan:</strong> Fasor memperlihatkan beda magnitudo dan sudut dua sumber AC pada frekuensi yang sama sebagai besaran kompleks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan diagram dan notasi fasor untuk menafsirkan kecocokan tegangan serta sudut fasa generator terhadap bus.</p>
<h4>Poin bahasan</h4><p>Pada representasi fasor RMS, panjang vektor menunjukkan magnitudo tegangan dan arah menunjukkan sudut fasa terhadap acuan yang sama. Jika frekuensi kedua sumber berbeda, diagram fasor relatif berputar; karena itu, kesesuaian sudut hanya bermakna pada waktu pengamatan tertentu. Dasar representasi fasor dan rangkaian AC dibahas dalam rujukan mesin listrik [S1] [S2].</p>
<h4>Definisi &amp; notasi</h4><p>Fasor bus ditulis V̲<sub>b</sub> = V<sub>b</sub>∠θ<sub>b</sub>, dan fasor generator V̲<sub>g</sub> = V<sub>g</sub>∠θ<sub>g</sub>. Beda fasor adalah ΔV̲ = V̲<sub>g</sub> − V̲<sub>b</sub>; besar beda fasor tidak sama dengan selisih aritmetika magnitudo jika sudut keduanya berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dua fasor, besar beda fasor memenuhi |ΔV̲| = √(V<sub>g</sub><sup>2</sup> + V<sub>b</sub><sup>2</sup> − 2V<sub>g</sub>V<sub>b</sub> cos Δθ). Bandingkan fasor pada basis tegangan dan acuan sudut yang sama. Pada kondisi mendekati sinkron, Δθ mendekati nol dan magnitudo kedua fasor juga mendekati sama.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil V<sub>b</sub> = 400 V∠0° dan V<sub>g</sub> = 396 V∠10°. Maka |ΔV̲| = √(396² + 400² − 2 × 396 × 400 × cos 10°) = √(156816 + 160000 − 316800 × 0,984808) ≈ √4828,8 ≈ 69,5 V. Nilai ini jauh lebih besar daripada selisih magnitudo 4 V karena sudut fasanya berbeda. Latihan: hitung besar beda fasor untuk 415 V∠0° dan 410 V∠5°, dengan cos 5° ≈ 0,996195.</p>
<h4>Batas Cakupan</h4><p>Model fasor di sini mengasumsikan keadaan sinusoidal dan digunakan untuk penalaran sinkronisasi. Analisis transien elektromagnetik saat penutupan pemutus tidak dikembangkan.</p>
<h4>Keterkaitan</h4><p>Diagram fasor membantu menjelaskan mengapa kesamaan tegangan saja tidak cukup. Perputaran sudut relatif yang timbul akibat Δf dibahas pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Mengurangi magnitudo tegangan lalu menyebut hasilnya sebagai besar beda fasor tanpa memperhitungkan sudut, atau menggunakan sudut dari acuan yang tidak sama.</p>
</details>

<details>
<summary><h3>C. Slip Frekuensi dan Waktu Perubahan Sudut</h3></summary>
<p><strong>Catatan:</strong> Slip frekuensi menentukan seberapa cepat sudut relatif antara generator dan bus berubah sebelum pemutus menutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung selisih frekuensi dan memperkirakan waktu yang tersedia sebelum sudut relatif berubah melewati nilai sasaran.</p>
<h4>Poin bahasan</h4><p>Slip frekuensi dalam konteks sinkronisasi adalah selisih frekuensi listrik generator terhadap bus, bukan slip rotor motor induksi. Besar dan tanda Δf menentukan laju serta arah perubahan sudut relatif. Slip yang kecil memberi waktu lebih panjang untuk mengamati jendela sudut, tetapi tetap memerlukan pertimbangan waktu kerja pemutus [S1] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>Δf = f<sub>g</sub> − f<sub>b</sub>, dalam hertz. Δθ adalah sudut generator terhadap bus dalam derajat. T<sub>beat</sub> = 1/|Δf| adalah waktu satu putaran penuh sudut relatif apabila Δf tidak nol dan dianggap konstan.</p>
<h4>Rumus &amp; prosedur</h4><p>Laju sudut relatif dalam derajat per detik adalah d(Δθ)/dt = 360° × Δf. Untuk memperkirakan waktu menuju sudut sasaran, gunakan t = Δθ<sub>perlu</sub>/(360° × |Δf|), dengan sudut dinyatakan dalam derajat dan asumsi Δf konstan. Perhitungkan pula jeda antara perintah tutup dan kontak pemutus menutup.</p>
<h4>Contoh &amp; latihan</h4><p>Generator 50,10 Hz dan bus 50,00 Hz menghasilkan Δf = 0,10 Hz. Laju perubahan sudut relatif adalah 360 × 0,10 = 36°/s, sedangkan T<sub>beat</sub> = 1/0,10 = 10 s. Jika saat pengamatan sudutnya 18° dan sudut sasaran 0° berada pada arah gerak berikutnya, waktu perkiraan menuju sasaran adalah 18/36 = 0,50 s. Latihan: generator 49,96 Hz terhubung untuk disinkronkan dengan bus 50,00 Hz; hitung Δf bertanda, laju sudut relatif, dan waktu satu putaran relatif.</p>
<h4>Batas Cakupan</h4><p>Perkiraan ini menganggap frekuensi stabil selama interval hitung. Perubahan kecepatan penggerak mula, waktu operasi pemutus, dan dinamika mesin perlu dinilai terpisah dalam penerapan.</p>
<h4>Keterkaitan</h4><p>Slip menjelaskan gerak fasor relatif dan menjadi masukan saat memilih saat penutupan. Batas nilai beda frekuensi yang dipakai untuk sinkronisasi diringkas pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan tanda Δf, mengartikan 1/|Δf| sebagai waktu menuju sudut nol dari sembarang sudut awal, atau mengabaikan waktu kerja pemutus.</p>
</details>

<details>
<summary><h3>D. Peta Batas Sinkronisasi IEEE 1547-2018</h3></summary>
<p><strong>Catatan:</strong> Tabel batas sinkronisasi IEEE 1547-2018 memetakan beda frekuensi, tegangan, dan sudut terhadap kelas kapasitas DER agregat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca batas sinkronisasi dalam IEEE 1547-2018 secara berjenjang dan membedakannya dari batas operasi abnormal tegangan atau frekuensi.</p>
<h4>Poin bahasan</h4><p>Untuk sinkronisasi DER sinkron, nilai pada tabel persyaratan sinkronisasi IEEE 1547-2018 makin ketat seiring kenaikan kapasitas agregat: sampai dengan 500 kVA, beda frekuensi 0,3 Hz, beda tegangan 10%, dan beda sudut 20°; lebih dari 500 sampai dengan 1.500 kVA, 0,2 Hz, 5%, dan 15°; lebih dari 1.500 kVA, 0,1 Hz, 3%, dan 10°. Terapkan edisi standar, ketentuan otoritas interkoneksi, serta nilai yang lebih ketat jika dipersyaratkan; rujukan teknis membahas kepatuhan generator terhadap standar tersebut [S3].</p>
<h4>Definisi &amp; notasi</h4><p>Kapasitas agregat adalah kapasitas DER yang dinilai pada titik interkoneksi sesuai ketentuan standar. Beda tegangan dinyatakan sebagai persentase terhadap tegangan nominal yang menjadi acuan pemeriksaan; beda sudut adalah selisih fasa pada saat sinkronisasi. Tabel ini berkenaan dengan parameter sinkronisasi, bukan seluruh peta trip dan ride-through.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung beda tegangan persentase sebagai |V<sub>g</sub> − V<sub>b</sub>|/V<sub>acuan</sub> × 100%. Tentukan kelas kapasitas agregat, lalu periksa bahwa besar |Δf|, beda tegangan persentase, dan besar beda sudut masing-masing tidak melampaui nilai kelasnya. Pastikan urutan fasa cocok secara terpisah karena batas beda sudut tidak mengesahkan urutan fasa yang keliru.</p>
<h4>Contoh &amp; latihan</h4><p>DER agregat 800 kVA berada pada kelas lebih dari 500 sampai dengan 1.500 kVA. Untuk V<sub>acuan</sub> = 400 V, beda tegangan maksimum 5% setara dengan 0,05 × 400 = 20 V. Misalkan V<sub>g</sub> = 412 V dan V<sub>b</sub> = 400 V, maka beda tegangan 12/400 × 100% = 3%; Δf = 0,18 Hz dan beda sudut 12°. Ketiganya berada dalam batas kelas tersebut, dengan asumsi urutan fasa benar. Latihan: tentukan kelulusan tiga parameter untuk DER agregat 1.800 kVA, V<sub>acuan</sub> 480 V, beda tegangan 12 V, |Δf| 0,08 Hz, dan beda sudut 9°.</p>
<h4>Batas Cakupan</h4><p>Angka di atas adalah batas parameter sinkronisasi yang dirujuk dari IEEE 1547-2018, bukan rekomendasi universal untuk setiap generator atau pengganti persetujuan interkoneksi. Bab ini tidak menguraikan persyaratan abnormal operating performance secara lengkap.</p>
<h4>Keterkaitan</h4><p>Peta toleransi mengubah pemeriksaan pada Subbab A hingga C menjadi kriteria numerik yang dapat diverifikasi. Pemantauan parameter saat mendekati jendela penutupan dibahas pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menerapkan batas kelas kapasitas yang salah, memakai nilai batas sinkronisasi sebagai setelan proteksi gangguan, atau menganggap lolos tiga angka berarti urutan fasa boleh berbeda.</p>
</details>

<details>
<summary><h3>E. Pengamatan Sinkronisasi dengan Lampu dan P.T.</h3></summary>
<p><strong>Catatan:</strong> Lampu sinkronisasi dan transformator potensial membantu operator mengamati beda fasa serta tegangan sebelum penutupan, tetapi tidak menggantikan verifikasi seluruh syarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan prinsip pengamatan beda fasa menggunakan lampu sinkronisasi dan pengukuran tegangan menggunakan P.T. atau transformator tegangan.</p>
<h4>Poin bahasan</h4><p>Pada metode tiga lampu, hubungan lampu yang dipasang antara fasa bersesuaian dapat membuat terang atau redup berubah mengikuti beda tegangan sesaat; pola perubahan antarlampu memberi petunjuk tentang beda frekuensi dan urutan fasa. P.T. menurunkan tegangan untuk pengukuran dan pengamatan instrumen. Pemilihan sambungan, polaritas, rasio, serta pengamanan rangkaian ukur harus sesuai rancangan dan prosedur pabrikan [S4] [S1].</p>
<h4>Definisi &amp; notasi</h4><p>P.T. adalah transformator potensial atau transformator tegangan untuk pengukuran. Metode lampu gelap mengamati saat beda tegangan pada lampu mendekati minimum; metode lampu terang mengamati kondisi lain sesuai konfigurasi sambungan. Indikasi visual dipengaruhi topologi lampu dan tidak boleh ditafsirkan tanpa diagram sambungan yang benar.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan diagram sambungan yang telah disetujui untuk memastikan lampu mengukur pasangan fasa yang dimaksud. Periksa rasio dan polaritas P.T., amati urutan perubahan indikasi, lalu bandingkan pembacaan tegangan, frekuensi, dan sudut dengan kriteria yang berlaku. Perintah penutupan hanya dilakukan oleh personel berwenang setelah semua syarat terpenuhi, interlock sesuai, dan prosedur keselamatan fasilitas dipatuhi.</p>
<h4>Contoh &amp; latihan</h4><p>P.T. berasio 400:100 V mengukur tegangan bus sekunder 100 V ketika tegangan primer bus 400 V. Jika pembacaan sisi generator pada sekunder P.T. adalah 99 V dengan rasio yang sama, tegangan primer generator yang terhitung adalah 99 × 4 = 396 V. Selisih terhadap bus adalah 4 V atau 1% dari 400 V. Indikasi itu hanya menilai magnitudo; beda frekuensi, sudut fasa, dan urutan fasa tetap perlu diperiksa. Latihan: P.T. berasio 480:120 V menunjukkan 118 V di sisi generator dan 120 V di sisi bus; hitung tegangan primer generator dan persentase selisih terhadap bus.</p>
<h4>Batas Cakupan</h4><p>Uraian ini menjelaskan prinsip indikasi, bukan gambar pengawatan universal atau instruksi penyambungan pada peralatan bertegangan. Rancangan aktual harus mengacu pada diagram, rating, dan prosedur fasilitas.</p>
<h4>Keterkaitan</h4><p>Pengamatan lampu dan P.T. menyediakan indikasi bagi penilaian syarat pada Subbab A, pembacaan fasor pada Subbab B, dan penerapan batas pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap pola lampu sendiri membuktikan semua syarat terpenuhi, menukar fasa tanpa mengulangi uji urutan, atau lupa mengoreksi pembacaan sekunder P.T. dengan rasionya.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Kesamaan Tegangan Terminal dan Dampak Arus Sirkulasi Reaktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas selisih magnitudo tegangan, impedansi internal generator, arus sirkulasi reaktif, pemanasan belitan stator, serta penyesuaian eksitasi sebelum breaker ditutup.</p>

<details>
<summary><h3>A. Selisih Magnitudo Tegangan dan Arus Antar-Sumber</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengaruh perbedaan magnitudo tegangan terhadap arus yang timbul ketika dua generator diparalelkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa kesamaan magnitudo tegangan terminal diperlukan sebelum menghubungkan generator ke bus.</p>
<h4>Poin bahasan</h4><p>Untuk sumber dengan frekuensi dan sudut fasa yang sama, selisih magnitudo tegangan mendorong arus sirkulasi yang terutama bersifat reaktif. Besar arus bergantung pada selisih tegangan dan impedansi total lintasan antar-sumber [S1].</p>
<h4>Definisi &amp; notasi</h4><p>E_g adalah tegangan internal generator per fasa, V_bus adalah tegangan bus per fasa, ΔV adalah selisih magnitudo, dan I_circ adalah arus sirkulasi. Nilai magnitudo selisih ditulis |E_g − V_bus|; tanda minus di sini menyatakan pengurangan, bukan operasi penurunan teks.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan magnitudo, ΔV = ||E_g| − |V_bus||. Dengan sudut fasa yang sama dan impedansi dominan induktif, perkiraan arus satu lintasan ialah I_circ = ΔV ÷ |Z_Σ|. Bandingkan tegangan pada basis yang sama, pastikan rasio transformasi sesuai, lalu hitung arus menggunakan impedansi total kedua sumber dan penghubung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: |E_g| = 240 V per fasa, |V_bus| = 236 V per fasa, dan |Z_Σ| = 0,40 Ω. Maka ΔV = |240 − 236| = 4 V, sehingga I_circ = 4 ÷ 0,40 = 10 A. Latihan: generator memiliki tegangan 242 V per fasa, bus 238 V per fasa, dan impedansi total 0,50 Ω; hitung ΔV dan perkiraan I_circ.</p>
<h4>Batas Cakupan</h4><p>Analisis ini mengisolasi selisih magnitudo dengan asumsi frekuensi dan sudut fasa sama. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4><p>Kesamaan magnitudo diperiksa bersama kesamaan frekuensi, sudut fasa, dan urutan fasa sebelum breaker ditutup.</p>
<h4>Kesalahan umum</h4><p>Membandingkan tegangan generator dan bus pada basis fasa yang berbeda, atau menganggap kesamaan magnitudo saja menjamin arus sirkulasi kecil.</p>
</details>

<details>
<summary><h3>B. Peran X_s dan X_d'' dalam Arus Sirkulasi</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemilihan reaktansi yang tepat untuk memperkirakan arus keadaan tunak dan respons awal transien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan penggunaan reaktansi sinkron X_s dan reaktansi subtransien X_d'' dalam analisis arus antar-generator.</p>
<h4>Poin bahasan</h4><p>X_s digunakan dalam model keadaan tunak mesin sinkron, sedangkan X_d'' mewakili respons sumbu langsung pada selang subtransien setelah gangguan atau perubahan mendadak. Pemilihan parameter harus sesuai dengan rentang waktu analisis [S2].</p>
<h4>Definisi &amp; notasi</h4><p>X_s adalah reaktansi sinkron per fasa, X_d'' adalah reaktansi subtransien sumbu langsung per fasa, dan X_Σ adalah jumlah reaktansi seri generator serta impedansi penghubung. Notasi per-unit hanya boleh dijumlahkan jika semua nilai dinyatakan pada basis yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dua generator dengan tegangan internal sefasa dan impedansi dominan reaktif, I_circ ≈ ΔV ÷ (X_1 + X_2 + X_link). Gunakan X_s untuk estimasi keadaan tunak. Untuk taksiran awal subtransien pada kejadian mendadak, gunakan X_d'' sesuai data mesin dan model gangguan; hasil tersebut bukan pengganti arus tunak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh keadaan tunak: dua generator identik memiliki X_s = 0,60 Ω per fasa, X_link = 0,10 Ω, dan ΔV = 6 V per fasa. X_Σ = 0,60 + 0,60 + 0,10 = 1,30 Ω, sehingga I_circ ≈ 6 ÷ 1,30 = 4,62 A. Jika X_d'' tiap generator 0,20 Ω, taksiran awal subtransien dengan model yang sama ialah 6 ÷ (0,20 + 0,20 + 0,10) = 12 A. Latihan: hitung kedua taksiran untuk ΔV = 5 V, X_s tiap unit 0,50 Ω, X_d'' tiap unit 0,18 Ω, dan X_link 0,08 Ω.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini memakai model reaktansi sederhana dan mengabaikan resistansi, saturasi, serta dinamika pengatur eksitasi. Tidak membahas islanding.</p>
<h4>Keterkaitan</h4><p>Nilai reaktansi membantu menentukan besarnya arus sirkulasi yang mungkin muncul akibat ketidakcocokan tegangan sebelum penutupan breaker.</p>
<h4>Kesalahan umum</h4><p>Menggunakan X_d'' untuk menyatakan arus tunak, atau menjumlahkan impedansi dalam per-unit yang memiliki basis berbeda.</p>
</details>

<details>
<summary><h3>C. Arus Sirkulasi Reaktif dan Pemanasan Stator</h3></summary>
<p><strong>Catatan:</strong> Fokus pada hubungan arus sirkulasi dengan rugi tembaga dan pemanasan belitan stator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung arus sirkulasi dari selisih tegangan dan memperkirakan dampak termalnya pada belitan stator.</p>
<h4>Poin bahasan</h4><p>Arus reaktif tetap menghasilkan rugi resistif pada belitan karena rugi tembaga bergantung pada kuadrat arus. Arus sirkulasi yang berlangsung dapat menambah pemanasan meskipun pertukaran daya aktif kecil [S1].</p>
<h4>Definisi &amp; notasi</h4><p>I_circ adalah arus per fasa, R_a adalah resistansi efektif belitan per fasa pada suhu kerja, dan P_Cu adalah rugi tembaga tiga fasa. Untuk sistem seimbang, P_Cu ≈ 3 I_circ² R_a.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung I_circ dari ΔV ÷ |Z_Σ| dengan model yang sesuai. Selanjutnya hitung P_Cu = 3 I_circ² R_a. Bandingkan arus dengan batas kontinu dan batas termal pabrikan; jangan menggunakan hasil perkiraan sebagai pengganti pemantauan suhu dan proteksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: I_circ = 12 A dan R_a = 0,08 Ω per fasa. P_Cu = 3 × 12² × 0,08 = 34,56 W. Jika arus meningkat menjadi 18 A, P_Cu = 3 × 18² × 0,08 = 77,76 W; kenaikan rugi adalah 77,76 − 34,56 = 43,20 W. Latihan: tentukan rugi tembaga dan kenaikannya saat arus berubah dari 10 A menjadi 16 A dengan R_a = 0,06 Ω per fasa.</p>
<h4>Batas Cakupan</h4><p>Estimasi tidak memodelkan distribusi temperatur, ventilasi, atau perubahan resistansi terhadap suhu. Tidak membahas islanding.</p>
<h4>Keterkaitan</h4><p>Pengendalian selisih tegangan sebelum breaker ditutup mengurangi arus sirkulasi dan rugi tambahan pada stator.</p>
<h4>Kesalahan umum</h4><p>Menghitung rugi tiga fasa tanpa faktor tiga, atau menyimpulkan bahwa arus reaktif tidak menimbulkan pemanasan.</p>
</details>

<details>
<summary><h3>D. Kompensasi Eksitasi Sebelum Penutupan Breaker</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penyesuaian arus eksitasi untuk menyamakan magnitudo tegangan sebelum generator disambungkan ke bus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun langkah koreksi eksitasi yang aman dan terukur sebelum penutupan breaker generator.</p>
<h4>Poin bahasan</h4><p>Arus eksitasi mengatur tegangan internal generator dalam batas kemampuan mesin dan sistem eksitasi. Operator perlu membandingkan pembacaan tegangan generator dengan bus, mengoreksi eksitasi bertahap, lalu memeriksa kembali seluruh syarat sinkronisasi sebelum memberi perintah penutupan [S4].</p>
<h4>Definisi &amp; notasi</h4><p>I_f adalah arus eksitasi, V_g adalah tegangan terminal generator, dan V_bus adalah tegangan bus. AVR adalah pengatur tegangan otomatis yang mengendalikan eksitasi sesuai mode operasi dan setelan yang berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur V_g dan V_bus pada sisi ukur yang sesuai. Koreksi I_f secara bertahap sampai selisih magnitudo berada dalam toleransi prosedur dan pabrikan. Verifikasi kesamaan frekuensi, sudut fasa, serta urutan fasa dengan perangkat sinkronisasi yang sesuai. Tutup breaker hanya setelah semua syarat terpenuhi; setelah tersambung, pantau arus dan respons AVR.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: target bus adalah 400 V antarfasa dan pembacaan generator 392 V antarfasa. Selisihnya 400 − 392 = 8 V, atau 8 ÷ 400 × 100% = 2%. Jika prosedur fasilitas menetapkan toleransi 1%, kondisi ini belum memenuhi syarat. Setelah penyesuaian eksitasi, pembacaan generator menjadi 398 V; selisih relatifnya 2 ÷ 400 × 100% = 0,5%, sehingga pemeriksaan magnitudo memenuhi toleransi contoh tersebut, tetapi syarat sinkronisasi lain tetap harus diperiksa. Latihan: bus 415 V dan generator 407 V; hitung selisih relatif, lalu tentukan apakah memenuhi toleransi 1%.</p>
<h4>Batas Cakupan</h4><p>Toleransi pada contoh hanya ilustrasi dan bukan setelan universal. Ikuti prosedur pabrikan serta aturan fasilitas. Tidak membahas islanding.</p>
<h4>Keterkaitan</h4><p>Penyesuaian eksitasi menyelaraskan magnitudo tegangan; perangkat sinkronisasi tetap diperlukan untuk memeriksa frekuensi, fasa, dan urutan fasa.</p>
<h4>Kesalahan umum</h4><p>Mengubah eksitasi terlalu cepat, memakai pembacaan yang tidak sebanding, atau menutup breaker hanya karena magnitudo tegangan sudah sesuai.</p>
</details>

<details>
<summary><h3>E. Verifikasi Sinkronisasi dan Evaluasi Setelah Paralel</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pemeriksaan akhir kondisi listrik dan pemantauan arus reaktif setelah breaker ditutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan pemeriksaan kesamaan tegangan dengan indikator sinkronisasi serta pemantauan pembagian daya reaktif setelah penyambungan.</p>
<h4>Poin bahasan</h4><p>Lampu sinkronisasi atau perangkat ukur berbasis P.T. dapat membantu membandingkan kondisi tegangan dan sudut fasa sesuai rangkaian yang dirancang. Setelah paralel, ketidakcocokan setelan eksitasi dapat terlihat sebagai pertukaran daya reaktif dan arus stator. Pembagian MW terutama dikendalikan oleh masukan daya penggerak mula, sedangkan pembagian MVAR dipengaruhi eksitasi [S3].</p>
<h4>Definisi &amp; notasi</h4><p>P.T. adalah potential transformer atau transformator tegangan untuk pengukuran dan rangkaian sinkronisasi. MW menyatakan daya aktif, MVAR menyatakan daya reaktif, dan faktor daya menunjukkan hubungan daya aktif dengan daya semu.</p>
<h4>Rumus &amp; prosedur</h4><p>Ikuti diagram rangkaian lampu atau P.T. dan batas alat yang ditetapkan pabrikan. Sebelum breaker ditutup, konfirmasikan urutan fasa, frekuensi, sudut fasa, serta magnitudo tegangan. Setelah penutupan, amati arus stator, MW, MVAR, faktor daya, dan alarm. Bila arus atau MVAR tidak wajar, ikuti prosedur operasi untuk menstabilkan pembagian beban dan mengidentifikasi penyebab.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: generator tiga fasa dengan tegangan 400 V antarfasa dan arus 50 A memiliki daya semu S = √3 × 400 × 50 = 34.641 VA, atau sekitar 34,64 kVA. Jika faktor dayanya 0,80, daya aktif P = 34,64 × 0,80 = 27,71 kW. Daya reaktif Q = 34,64 × √(1 − 0,80²) = 20,78 kVAR. Latihan: untuk generator 415 V antarfasa, arus 40 A, dan faktor daya 0,90, hitung S, P, dan Q.</p>
<h4>Batas Cakupan</h4><p>Pembahasan mencakup pemeriksaan sinkronisasi dan pengamatan pembagian MW serta MVAR pada operasi paralel. Tidak membahas islanding.</p>
<h4>Keterkaitan</h4><p>Pengamatan pascapenyambungan menguji apakah penyesuaian tegangan dan eksitasi menghasilkan arus serta pembagian daya reaktif yang sesuai.</p>
<h4>Kesalahan umum</h4><p>Menganggap lampu sinkronisasi menggantikan pemeriksaan semua syarat, atau mengira perubahan eksitasi merupakan cara utama untuk mengatur MW.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Penyetelan Frekuensi, Slip, dan Kecepatan Sudut Rotor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyamaan frekuensi generator incoming dengan bus berjalan, arah perubahan sudut fasor, pengaturan governor, dan syarat slip sebelum pemutus ditutup.</p>

<details>
<summary><h3>A. Hubungan Frekuensi, Jumlah Kutub, dan Kecepatan Sinkron</h3></summary>
<p><strong>Catatan:</strong> Kecepatan sinkron ditentukan oleh frekuensi listrik dan jumlah kutub mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kecepatan putar medan magnet dan rotor generator sinkron dari frekuensi serta jumlah kutubnya.</p>
<h4>Poin bahasan</h4><p>Hubungan n<sub>s</sub> = 120f/p menunjukkan kecepatan sinkron dalam putaran per menit, dengan f sebagai frekuensi listrik dalam hertz dan p sebagai jumlah kutub. Pada operasi sinkron, rotor terkunci secara magnetis pada medan putar, sehingga kecepatannya sama dengan kecepatan sinkron [S1] [S2].</p>
<h4>Definisi &amp; notasi</h4><p>n<sub>s</sub> adalah kecepatan sinkron dalam rpm, f adalah frekuensi dalam Hz, p adalah jumlah kutub, dan ω<sub>m</sub> adalah kecepatan sudut mekanis rotor dalam rad/s. Hubungan kecepatan sudutnya ialah ω<sub>m</sub> = 2πn<sub>s</sub>/60 = 4πf/p.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung n<sub>s</sub> = 120f/p. Pastikan frekuensi dinyatakan dalam Hz dan p adalah jumlah kutub total, bukan jumlah pasangan kutub. Untuk mendapatkan ω<sub>m</sub>, ubah rpm menjadi rad/s dengan mengalikan n<sub>s</sub> dengan 2π/60.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: generator empat kutub pada 50 Hz memiliki n<sub>s</sub> = 120 × 50/4 = 1500 rpm. Kecepatan sudutnya ialah ω<sub>m</sub> = 2π × 1500/60 = 50π ≈ 157,08 rad/s. Latihan: hitung kecepatan sinkron generator enam kutub yang beroperasi pada 60 Hz.</p>
<h4>Batas Cakupan</h4><p>Fokus bagian ini adalah hubungan frekuensi dan kecepatan mesin sinkron; rincian desain rotor dan karakteristik mesin tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Kecepatan sinkron menjadi acuan untuk menilai apakah frekuensi generator incoming sudah sesuai dengan frekuensi bus sebelum sinkronisasi.</p>
<h4>Kesalahan umum</h4><p>Menggunakan jumlah pasangan kutub sebagai p atau mencampur satuan rpm dengan rad/s menghasilkan kecepatan yang keliru.</p>
</details>

<details>
<summary><h3>B. Selisih Frekuensi dan Fenomena Beat Frequency</h3></summary>
<p><strong>Catatan:</strong> Selisih frekuensi menentukan laju perubahan sudut fasor antara generator incoming dan bus berjalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan hubungan selisih frekuensi, laju pergeseran sudut fase, dan periode beat pada indikator sinkronisasi.</p>
<h4>Poin bahasan</h4><p>Jika frekuensi generator incoming berbeda dari frekuensi bus, sudut fase relatif berubah terhadap waktu. Besar laju perubahan itu sebanding dengan Δf = |f<sub>incoming</sub> − f<sub>bus</sub>|, sedangkan periode beat idealnya T<sub>beat</sub> = 1/Δf. Lampu sinkronisasi atau alat ukur sinkron dapat memperlihatkan perubahan relatif tersebut [S2] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>Δf adalah besar selisih frekuensi dalam Hz. T<sub>beat</sub> adalah waktu untuk satu siklus penuh perubahan fase relatif. Istilah beat di sini merujuk pada perubahan relatif sinyal yang diamati, bukan perubahan frekuensi nominal bus.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Δf = |f<sub>incoming</sub> − f<sub>bus</sub>|, lalu T<sub>beat</sub> = 1/Δf jika Δf tidak sama dengan nol. Secara bertanda, laju perubahan sudut relatif dalam derajat per detik adalah 360° × (f<sub>incoming</sub> − f<sub>bus</sub>).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: bus berada pada 50,00 Hz dan generator incoming pada 50,20 Hz. Δf = |50,20 − 50,00| = 0,20 Hz, sehingga T<sub>beat</sub> = 1/0,20 = 5 s. Sudut relatif bertambah dengan laju 360° × 0,20 = 72° per detik. Latihan: bus 60,00 Hz dan generator incoming 59,90 Hz; hitung Δf dan periode beat-nya.</p>
<h4>Batas Cakupan</h4><p>Perhitungan menganggap frekuensi kedua sumber tetap selama interval pengamatan; respons dinamis governor dan perubahan beban tidak dimodelkan.</p>
<h4>Keterkaitan</h4><p>Periode beat membantu operator memperkirakan seberapa cepat kondisi fase bergeser ketika frekuensi belum sama.</p>
<h4>Kesalahan umum</h4><p>Menganggap Δf sebagai persentase slip tanpa menyebut basisnya, atau mengabaikan tanda selisih saat menentukan arah pergeseran sudut.</p>
</details>

<details>
<summary><h3>C. Arah Putar Fasor Incoming terhadap Bus Berjalan</h3></summary>
<p><strong>Catatan:</strong> Tanda selisih frekuensi menentukan apakah fasor tegangan incoming bergerak mendahului atau tertinggal terhadap fasor bus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan arah pergerakan relatif fasor incoming dan bus dari tanda selisih frekuensi.</p>
<h4>Poin bahasan</h4><p>Dengan sudut relatif didefinisikan sebagai θ<sub>rel</sub> = θ<sub>incoming</sub> − θ<sub>bus</sub>, laju sudut relatifnya adalah 360° × (f<sub>incoming</sub> − f<sub>bus</sub>) per detik. Frekuensi incoming lebih tinggi membuat sudut relatif bertambah; frekuensi incoming lebih rendah membuatnya berkurang. Arah gerak yang tampak pada instrumen bergantung pada konvensi indikator dan susunan fasor [S1] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>Fasor adalah representasi besar dan sudut suatu besaran sinusoidal. θ<sub>incoming</sub> dan θ<sub>bus</sub> adalah sudut fase tegangan pada titik ukur yang bersesuaian. Istilah mendahului dan tertinggal merujuk pada perubahan sudut fase relatif, bukan urutan fase.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Δf<sub>bertanda</sub> = f<sub>incoming</sub> − f<sub>bus</sub>. Jika nilainya positif, fasor incoming bergerak maju relatif terhadap bus; jika negatif, fasor incoming bergerak mundur relatif terhadap bus. Amati indikator sinkron sesuai petunjuk pabrikan dan pastikan urutan fase telah benar sebelum menilai sudut fase.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: f<sub>incoming</sub> = 49,90 Hz dan f<sub>bus</sub> = 50,00 Hz, maka Δf<sub>bertanda</sub> = −0,10 Hz. Laju sudut relatif = 360° × (−0,10) = −36° per detik; sudut relatif berkurang. Latihan: tentukan arah perubahan sudut relatif dan lajunya jika incoming 60,15 Hz dan bus 60,00 Hz.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas arah fase relatif setelah titik ukur dan urutan fase yang benar telah dipastikan; identifikasi atau perbaikan sambungan urutan fase tidak dirinci.</p>
<h4>Keterkaitan</h4><p>Arah pergerakan fasor, bersama besar selisih frekuensi, membantu menentukan kapan sudut fase mendekati kondisi yang diizinkan untuk penutupan pemutus.</p>
<h4>Kesalahan umum</h4><p>Menyamakan arah putar fasor relatif dengan arah putar mekanis rotor, atau menyimpulkan urutan fase hanya dari arah gerak indikator.</p>
</details>

<details>
<summary><h3>D. Penyesuaian Frekuensi dengan Speed Governor</h3></summary>
<p><strong>Catatan:</strong> Speed governor digunakan untuk mengatur masukan mekanis prime mover agar frekuensi generator incoming mendekati frekuensi bus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan prosedur koreksi frekuensi yang terkendali sebelum generator incoming disinkronkan.</p>
<h4>Poin bahasan</h4><p>Perubahan setelan governor mengubah masukan mekanis dan kecepatan rotor, sehingga frekuensi terminal generator berubah. Sebelum pemutus ditutup, sesuaikan frekuensi incoming secara bertahap mendekati bus dan amati arah pergeseran fasor. Setelah paralel, respons governor dan setelannya juga memengaruhi pembagian daya aktif, sesuai karakteristik pengaturan unit [S2] [S3] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>Governor adalah pengendali kecepatan atau daya mekanis prime mover. Δf<sub>bertanda</sub> = f<sub>incoming</sub> − f<sub>bus</sub> menunjukkan apakah frekuensi incoming perlu dinaikkan atau diturunkan. Daya aktif dinyatakan dalam MW.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur kedua frekuensi dengan instrumen yang sesuai. Jika Δf<sub>bertanda</sub> positif, turunkan setelan kecepatan secara bertahap; jika negatif, naikkan setelan secara bertahap. Tunggu respons stabil, amati kembali Δf dan arah pergeseran fasor, lalu ikuti batas frekuensi, laju perubahan, dan prosedur operasi yang ditetapkan untuk unit serta pemutus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: bus 50,00 Hz dan incoming 49,80 Hz menghasilkan Δf<sub>bertanda</sub> = −0,20 Hz. Incoming berada 0,20 Hz di bawah bus, sehingga setelan governor dinaikkan bertahap; sesudah respons stabil, frekuensi diukur ulang sebelum keputusan sinkronisasi. Latihan: bus 60,00 Hz dan incoming 60,12 Hz; tentukan arah koreksi governor yang diperlukan.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak menetapkan besaran langkah governor atau setelan kendali universal; nilai tersebut mengikuti petunjuk pabrikan dan prosedur fasilitas.</p>
<h4>Keterkaitan</h4><p>Pengaturan governor mengurangi Δf, memperlambat pergeseran sudut relatif, dan mendukung pembagian MW yang terkendali setelah paralel.</p>
<h4>Kesalahan umum</h4><p>Mengubah setelan terlalu cepat tanpa menunggu respons unit, atau mengira koreksi eksitasi sebagai cara utama mengatur frekuensi dan daya aktif.</p>
</details>

<details>
<summary><h3>E. Pemuatan Awal Kecil dan Pencegahan Daya Balik</h3></summary>
<p><strong>Catatan:</strong> Setelah pemutus ditutup, masukan mekanis perlu dinaikkan secara terkendali agar generator tidak langsung menyerap daya aktif dari bus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan hubungan masukan mekanis, daya aktif awal, dan risiko kondisi daya balik setelah sinkronisasi.</p>
<h4>Poin bahasan</h4><p>Setelah generator tersambung ke bus, setelan governor dan masukan mekanis menentukan kecenderungan pembagian daya aktif. Jika masukan mekanis tidak mencukupi, generator dapat menyerap daya aktif dari bus untuk menggerakkan prime mover, yaitu kondisi daya balik yang dapat dideteksi oleh proteksi reverse power atau ANSI 32. Pemuatan awal kecil yang terkendali membantu memastikan arah daya aktif sesuai prosedur, tetapi bukan pengganti pemeriksaan proteksi [S3] [S5].</p>
<h4>Definisi &amp; notasi</h4><p>Daya aktif P adalah komponen daya yang dipertukarkan dalam MW. Daya ekspor berarti generator memasok daya ke bus; daya impor berarti generator menyerap daya dari bus. ANSI 32 adalah fungsi proteksi daya arah yang dapat digunakan untuk mendeteksi daya balik sesuai setelan dan penerapannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Ikuti prosedur sinkronisasi dan batas operasi unit. Setelah pemutus ditutup, verifikasi arah dan nilai daya aktif pada alat ukur, lalu naikkan masukan mekanis secara bertahap menuju setelan operasi yang diperintahkan. Bila daya aktif menunjukkan impor yang tidak diinginkan atau alarm proteksi muncul, ikuti prosedur operasi dan proteksi yang berlaku; jangan menonaktifkan fungsi proteksi untuk mempertahankan paralel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: setelah penutupan pemutus, pengukuran menunjukkan P = −0,10 MW dengan konvensi positif untuk ekspor. Tanda negatif berarti unit mengimpor 0,10 MW; operator memverifikasi pembacaan dan mengikuti prosedur unit untuk mengoreksi masukan mekanis atau menangani trip, bukan menganggap tanda tersebut sebagai ekspor. Latihan: dengan konvensi yang sama, tafsirkan P = +0,25 MW dan jelaskan arah aliran daya aktif.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak memberikan nilai ambang, waktu tunda, atau setelan ANSI 32 universal; setelan dan respons proteksi mengikuti studi koordinasi serta dokumentasi pabrikan.</p>
<h4>Keterkaitan</h4><p>Sesudah kondisi daya aktif terkendali, pembagian MW dapat disesuaikan melalui pengaturan masukan mekanis; pembagian MVAR berkaitan dengan eksitasi dan berada di luar fokus bagian ini.</p>
<h4>Kesalahan umum</h4><p>Menganggap pemutus yang sudah tertutup menjamin generator mengekspor daya, atau menaikkan masukan mekanis tanpa memeriksa arah pembacaan daya.</p>
</details>

<details>
<summary><h3>F. Batas Slip dan Keputusan Penutupan Pemutus</h3></summary>
<p><strong>Catatan:</strong> Penutupan pemutus hanya dilakukan bila slip frekuensi, sudut fase, tegangan, dan urutan fase memenuhi kriteria yang ditetapkan untuk instalasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai selisih frekuensi sebelum penutupan pemutus serta memahami bahwa batas slip maksimum harus ditetapkan untuk peralatan dan skema proteksi yang digunakan.</p>
<h4>Poin bahasan</h4><p>Slip frekuensi sinkronisasi dapat dinyatakan sebagai Δf = |f<sub>incoming</sub> − f<sub>bus</sub>|, sedangkan persentase selisih terhadap frekuensi bus dapat dinyatakan sebagai 100 × Δf/f<sub>bus</sub>. Tidak ada satu batas maksimum universal yang aman untuk semua unit; kriteria penutupan mempertimbangkan kemampuan pemutus, sudut fase, besar tegangan, urutan fase, sistem ukur, dan spesifikasi pabrikan. Relai pemeriksa sinkron dapat menghambat penutupan di luar jendela yang disetel [S3] [S4] [S5].</p>
<h4>Definisi &amp; notasi</h4><p>Slip frekuensi adalah selisih antara frekuensi incoming dan bus. Δf menyatakan besar selisih dalam Hz; f<sub>bus</sub> menjadi basis jika selisih dinyatakan dalam persen. Sudut penutupan adalah beda sudut fase saat kontak pemutus menyentuh, termasuk pengaruh waktu operasi pemutus.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Δf = |f<sub>incoming</sub> − f<sub>bus</sub>| dan slip persen = 100 × Δf/f<sub>bus</sub>. Bandingkan hasil dengan batas yang disahkan untuk unit, alat sinkronisasi, pemutus, dan relai pemeriksa sinkron. Sebelum menutup, pastikan juga tegangan dan urutan fase sesuai serta sudut fase berada dalam jendela yang diizinkan; sertakan waktu penutupan pemutus bila prosedur atau sistem mengharuskannya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: bus 50,00 Hz dan incoming 50,05 Hz memberi Δf = |50,05 − 50,00| = 0,05 Hz. Slip persen terhadap bus = 100 × 0,05/50,00 = 0,10%. Nilai itu hanya hasil hitung, bukan pernyataan bahwa slip tersebut memenuhi batas penutupan; keputusan harus dibandingkan dengan kriteria instalasi. Latihan: bus 60,00 Hz dan incoming 59,94 Hz; hitung Δf dan slip persen terhadap bus, lalu sebutkan informasi lain yang wajib diperiksa sebelum pemutus ditutup.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak menetapkan angka batas slip, sudut penutupan, atau waktu pemutus sebagai standar universal; gunakan setelan dan prosedur yang disahkan untuk instalasi terkait.</p>
<h4>Keterkaitan</h4><p>Keputusan penutupan menggabungkan frekuensi dan arah pergeseran fasor dengan pemeriksaan tegangan, sudut fase, serta urutan fase. Sesudah paralel, pengaturan governor mendukung pembagian MW dan pengaturan eksitasi berkaitan dengan pembagian MVAR.</p>
<h4>Kesalahan umum</h4><p>Menggunakan batas slip tanpa memeriksa sumber dan penerapannya, mengabaikan sudut fase atau waktu penutupan pemutus, serta menganggap kecocokan frekuensi saja cukup untuk sinkronisasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Sudut Fasa, Sinkronisasi Nol, dan Torsi Hentak Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sudut beda fasa saat breaker ditutup, waktu operasi mekanis breaker, torsi transien, dan gaya elektromagnetik pada belitan ujung stator dalam batas prosedur sinkronisasi generator.</p>

<details>
<summary><h3>A. Beda Sudut Fasa dan Perhitungan Sudut Penutupan</h3></summary>
<p><strong>Catatan:</strong> Sudut beda fasa saat kontak breaker menyentuh ditentukan dari beda sudut fasa terukur dan perubahan sudut selama waktu operasi breaker.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan beda sudut antara tegangan generator dan bus pada saat kontak breaker menutup, bukan hanya pada saat pengukuran.</p>
<h4>Poin bahasan</h4><p>Sudut beda fasa δ dapat dinyatakan sebagai sudut tegangan generator dikurangi sudut tegangan bus. Jika frekuensi berbeda, δ berubah terhadap waktu; karena itu pembacaan sudut harus dikaitkan dengan waktu penutupan kontak breaker. Pengukuran tegangan, frekuensi, dan urutan fasa tetap menjadi pemeriksaan sinkronisasi sebelum penutupan [S1] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>δ(t) adalah beda sudut fasa dalam derajat listrik; δ₀ adalah beda sudut pada waktu perintah tutup; Δf adalah frekuensi generator dikurangi frekuensi bus dalam hertz; t adalah waktu dalam sekon. Tanda positif menunjukkan fasa generator mendahului bus menurut konvensi ini.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan δ(t) = δ₀ + 360° Δf t. Prosedurnya: ukur beda sudut dan frekuensi sesaat, catat waktu dari perintah tutup hingga kontak menyentuh, lalu hitung sudut pada saat kontak. Untuk Δf yang berubah, gunakan integral δ(t) = δ₀ + 360° ∫Δf(t) dt.</p>
<h4>Contoh &amp; latihan</h4><p>Generator mendahului bus 6°, Δf = 0,10 Hz, dan waktu dari perintah tutup hingga kontak menyentuh 0,080 s. Perubahan sudut = 360° × 0,10 × 0,080 = 2,88°. Maka δ saat kontak = 6° + 2,88° = 8,88°. Latihan: generator tertinggal 4°, Δf = 0,06 Hz dan waktu penutupan 0,12 s; hitung δ saat kontak dengan konvensi tanda di atas.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini membahas beda sudut untuk sinkronisasi generator ke bus. Pembahasan tidak mencakup operasi islanding atau pengaturan proteksi jaringan.</p>
<h4>Keterkaitan</h4><p>Nilai δ saat kontak menjadi masukan untuk menilai arus penyamaan dan torsi transien pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan sudut pada saat tombol ditekan sebagai sudut saat kontak menutup, atau membalik tanda Δf tanpa mengubah konvensi sudut.</p>
</details>

<details>
<summary><h3>B. Sinkronisasi Nol, Urutan Fasa, dan Indikasi Lampu</h3></summary>
<p><strong>Catatan:</strong> Sinkronisasi nol mengacu pada kondisi beda sudut yang mendekati nol ketika kontak breaker menyentuh, dengan tegangan, frekuensi, dan urutan fasa sesuai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pemeriksaan sinkronisasi yang diperlukan sebelum memerintahkan penutupan breaker dan keterbatasan indikasi lampu sinkronisasi.</p>
<h4>Poin bahasan</h4><p>Urutan fasa harus sama; tegangan dan frekuensi harus berada dalam batas yang ditetapkan prosedur instalasi; beda sudut harus berada dalam jendela penerimaan pada saat kontak menutup. Lampu sinkronisasi atau transformator tegangan dapat membantu menunjukkan hubungan fasa, tetapi tidak menggantikan pemeriksaan instrumen dan interlock yang tervalidasi [S3] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>Sinkronisasi nol adalah sasaran δ mendekati 0° pada saat kontak tersambung, bukan klaim bahwa semua besaran nyata tepat identik. P.T. berarti transformator tegangan. Urutan fasa adalah susunan waktu mencapai puncak fasa, misalnya ABC.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa urutan fasa, tegangan, dan frekuensi terlebih dahulu. Amati perubahan indikasi sudut menggunakan alat sinkronisasi yang sesuai. Jika beda frekuensi kecil dan stabil, prediksi δ saat kontak memakai δkontak = δperintah + 360° Δf t_close. Pastikan metode pengukuran sudut dan polaritas P.T. telah diverifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Bus dan generator memiliki urutan ABC. Tegangan masing-masing 6,60 kV dan 6,54 kV, frekuensi masing-masing 50,00 Hz dan 50,02 Hz, beda sudut saat perintah 3°, dan waktu penutupan 0,10 s. Perbedaan tegangan relatif terhadap bus = 0,06 ÷ 6,60 × 100% = 0,91%. Perubahan sudut selama penutupan = 360° × 0,02 × 0,10 = 0,72°, sehingga δkontak = 3,72°. Kelayakan akhir tetap bergantung pada batas penerimaan instalasi. Latihan: untuk beda sudut awal 2°, Δf = 0,015 Hz, dan t_close = 0,12 s, hitung beda sudut saat kontak.</p>
<h4>Batas Cakupan</h4><p>Subbab ini terbatas pada pemeriksaan sinkronisasi voltage, frequency, phase, dan phase sequence serta penggunaan lampu atau P.T. Tidak membahas islanding.</p>
<h4>Keterkaitan</h4><p>Ketidakcocokan urutan fasa tidak dapat diperbaiki dengan kompensasi sudut awal; waktu tutup mekanis dibahas pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap lampu gelap selalu membuktikan sinkronisasi aman, padahal pola lampu bergantung pada rangkaian dan sambungan P.T.</p>
</details>

<details>
<summary><h3>C. Waktu Tutup Mekanis CB dan Kompensasi Sudut Awal</h3></summary>
<p><strong>Catatan:</strong> Perintah tutup diberikan lebih awal daripada sasaran sudut kontak untuk mengimbangi jeda mekanis breaker.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sudut lead yang diperlukan dari beda frekuensi dan waktu tutup mekanis breaker.</p>
<h4>Poin bahasan</h4><p>Waktu t_close adalah jeda dari perintah tutup sampai kontak utama menyentuh, sesuai definisi dan metode pengujian breaker. Pada beda frekuensi konstan, sudut berubah selama jeda tersebut. Kompensasi lead harus mengikuti tanda Δf dan dikalibrasi terhadap waktu operasi breaker yang terukur, bukan sekadar nilai nominal katalog [S3] [S4].</p>
<h4>Definisi &amp; notasi</h4><p>t_close adalah waktu tutup dalam sekon; δtarget adalah sudut sasaran saat kontak; δcommand adalah sudut saat perintah; Δf = fg − fbus. Lead angle adalah pergeseran sudut perintah yang diperlukan agar sudut kontak mencapai sasaran.</p>
<h4>Rumus &amp; prosedur</h4><p>δtarget = δcommand + 360° Δf t_close, sehingga δcommand = δtarget − 360° Δf t_close. Ukur t_close dengan metode uji yang sesuai, tentukan Δf dan konvensi tanda, hitung δcommand, lalu verifikasi hasil penutupan melalui rekaman pengukuran.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sasaran δtarget = 0°, generator mendahului bus dengan Δf = 0,08 Hz, dan t_close = 0,075 s, lead angle = 360° × 0,08 × 0,075 = 2,16°. Maka perintah diberikan saat δcommand = −2,16°, yaitu generator tertinggal 2,16° menurut konvensi tanda subbab A. Saat kontak menutup, perubahan +2,16° menghasilkan δtarget = 0°. Latihan: hitung δcommand untuk sasaran 0°, Δf = −0,05 Hz, dan t_close = 0,090 s.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini terbatas pada kompensasi waktu mekanis untuk sinkronisasi. Tidak menetapkan batas operasi universal; nilai penerimaan harus mengikuti spesifikasi breaker dan prosedur instalasi.</p>
<h4>Keterkaitan</h4><p>Ketidakpastian waktu kontak menyebabkan ketidakpastian sudut aktual, yang kemudian memengaruhi transien elektromagnetik pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai lead positif tanpa memperhatikan tanda Δf, atau menganggap waktu perintah sama dengan waktu kontak.</p>
</details>

<details>
<summary><h3>D. Torsi Sinkronisasi Transien saat Breaker Menutup</h3></summary>
<p><strong>Catatan:</strong> Beda sudut dan beda tegangan saat kontak menutup dapat menghasilkan arus serta torsi elektromagnetik transien pada poros generator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan daya penyamaan dan torsi sinkronisasi dari beda sudut pada model generator sederhana.</p>
<h4>Poin bahasan</h4><p>Untuk model fasor sederhana, daya pertukaran bergantung pada besar tegangan internal, tegangan bus, reaktansi sinkron, dan sin δ. Torsi elektromagnetik terkait dengan daya melalui kecepatan sudut mekanis. Model ini memberi estimasi kondisi tunak atau kuasi-tunak, bukan simulasi lengkap transien dengan redaman, eksitasi, dan dinamika poros [S1] [S2].</p>
<h4>Definisi &amp; notasi</h4><p>V dan E adalah tegangan fasa RMS; Xs adalah reaktansi sinkron per fasa; δ adalah sudut antara fasor E dan V; P adalah daya tiga fasa; ωm adalah kecepatan sudut mekanis dalam radian per sekon; T adalah torsi elektromagnetik.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan asumsi resistansi stator diabaikan, P ≈ 3VE sin δ ÷ Xs dan T ≈ P ÷ ωm. Gunakan nilai per fasa dan satuan konsisten, hitung P terlebih dahulu, lalu bagi dengan ωm. Tanda sin δ menunjukkan arah pertukaran daya menurut konvensi fasor yang dipakai.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil V = 6,35 kV RMS per fasa, E = 6,35 kV RMS per fasa, Xs = 2,00 Ω per fasa, δ = 5°, dan ωm = 157,1 rad/s. Daya maksimum model = 3 × 6350² ÷ 2,00 = 60.483.750 W. Karena sin 5° = 0,08716, P ≈ 60.483.750 × 0,08716 = 5.271.764 W atau 5,27 MW. Torsi ≈ 5.271.764 ÷ 157,1 = 33.557 N·m. Latihan: gunakan V = E = 400 V per fasa, Xs = 1,2 Ω, δ = 3°, dan ωm = 188,5 rad/s untuk menghitung P dan T.</p>
<h4>Batas Cakupan</h4><p>Hasil adalah estimasi model fasor tanpa saturasi, resistansi, dinamika pengatur, atau analisis rinci poros. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4><p>Torsi transien dapat menimbulkan beban mekanis pada rotor dan poros; gaya elektromagnetik lokal pada belitan ujung dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mencampur tegangan saluran dengan tegangan fasa dalam rumus tiga fasa, atau membagi daya dengan kecepatan dalam putaran per menit tanpa konversi ke radian per sekon.</p>
</details>

<details>
<summary><h3>E. Gaya Elektromagnetik Belitan Ujung Stator</h3></summary>
<p><strong>Catatan:</strong> Arus transien saat penutupan dapat meningkatkan gaya elektromagnetik pada penghantar, termasuk bagian ujung belitan yang memerlukan penyangga mekanis memadai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan ketergantungan gaya elektromagnetik pada arus dan memperkirakan gaya ideal antara dua penghantar sejajar sebagai ilustrasi.</p>
<h4>Poin bahasan</h4><p>Gaya elektromagnetik penghantar meningkat sebanding dengan kuadrat arus untuk geometri tetap. Pada belitan ujung nyata, arah arus, bentuk penghantar, jarak, panjang efektif, serta jalur fluks menentukan distribusi gaya; rumus dua penghantar sejajar hanya pendekatan ilustratif. Penilaian kekuatan mekanis memerlukan data desain mesin dan analisis pabrikan [S1] [S2].</p>
<h4>Definisi &amp; notasi</h4><p>F adalah gaya dalam newton; μ₀ = 4π × 10⁻⁷ H/m adalah permeabilitas ruang bebas; I adalah arus dalam ampere; l adalah panjang sejajar dalam meter; r adalah jarak antarpenghantar dalam meter. Rumus ideal berikut menganggap dua penghantar panjang sejajar dengan arus sama arah.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dua penghantar sejajar, F ≈ μ₀ I² l ÷ (2πr). Jika arus berubah dari I₁ ke I₂ pada geometri tetap, rasio gaya ideal adalah F₂ ÷ F₁ = (I₂ ÷ I₁)². Gunakan arus yang relevan terhadap keadaan transien dan jangan menafsirkan model sederhana sebagai batas desain belitan.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan dua penghantar memiliki arus puncak 2.000 A, panjang sejajar 0,30 m, dan jarak 0,020 m. F ≈ (4π × 10⁻⁷ × 2.000² × 0,30) ÷ (2π × 0,020) = 12 N. Jika arus menjadi 4.000 A dengan geometri tetap, gaya ideal menjadi 12 × (4.000 ÷ 2.000)² = 48 N. Latihan: hitung gaya ideal untuk I = 1.500 A, l = 0,25 m, dan r = 0,015 m.</p>
<h4>Batas Cakupan</h4><p>Contoh bukan penilaian kekuatan belitan ujung, batas aman mesin, atau pengganti analisis desain pabrikan. Pembahasan terbatas pada efek elektromagnetik saat sinkronisasi, tanpa islanding.</p>
<h4>Keterkaitan</h4><p>Beda sudut penutupan dan kondisi transien memengaruhi arus, sedangkan waktu tutup dan lead angle menentukan sudut ketika arus penyamaan mulai mengalir.</p>
<h4>Kesalahan umum</h4><p>Menganggap gaya seluruh belitan ujung sama dengan gaya dua kawat sejajar, atau menggunakan nilai arus RMS ketika model yang digunakan memerlukan arus puncak sesaat.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Verifikasi Urutan Fasa dan Risiko Salah Sambung Konduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas verifikasi urutan fasa sebelum penyinkronan generator, penafsiran tegangan beda, serta risiko salah sambung; pengujian dan penyambungan pada instalasi bertegangan hanya boleh dilakukan oleh personel berkualifikasi dengan prosedur keselamatan dan proteksi yang sesuai.</p>

<details>
<summary><h3>A. Makna Urutan Fasa ABC/RST dan ACB/RTS</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan urutan fasa berdasarkan arah perubahan sudut fasor, bukan sekadar nama terminal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bahwa ABC/RST dan ACB/RTS menyatakan dua urutan fasa berlawanan, sehingga urutan pada generator harus sesuai dengan urutan pada bus sebelum penyinkronan.</p>
<h4>Poin bahasan</h4><p>Dalam sistem tiga fasa, ABC atau RST menunjukkan urutan fasa positif, sedangkan ACB atau RTS menunjukkan urutan fasa negatif. Penamaan huruf dapat berbeda antarinstalasi; yang menentukan adalah urutan waktu fasor melewati titik acuan. Urutan fasa yang keliru tidak dapat diperbaiki dengan menyamakan besar tegangan dan frekuensi saja [S1][S2].</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan R, S, T sebagai nama konduktor fasa. Urutan RST berarti fasa R mendahului S, dan S mendahului T, dengan beda sudut ideal 120 derajat. Urutan RTS berarti arah urutannya terbalik. Notasi tegangan fasa-ke-netral ditulis V<sub>ph</sub>, sedangkan tegangan antarfasa ditulis V<sub>LL</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sistem seimbang, fasor tegangan fasa dapat ditulis V<sub>R</sub> = V<sub>ph</sub>∠0°, V<sub>S</sub> = V<sub>ph</sub>∠−120°, dan V<sub>T</sub> = V<sub>ph</sub>∠+120° pada urutan RST. Pada urutan RTS, posisi fasor S dan T bertukar. Verifikasi urutan kedua sumber dengan alat ukur yang sesuai sebelum mengizinkan proses penyinkronan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: fasor RST memiliki sudut R = 0°, S = −120°, dan T = +120°. Selisih sudut R ke S adalah −120°, lalu S ke T adalah +240° atau ekuivalen −120° setelah satu putaran, sehingga urutan sikliknya RST. Latihan: tuliskan sudut fasor untuk urutan RTS jika fasa R dijadikan acuan 0°.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada identifikasi urutan fasa untuk penyinkronan generator; tidak membahas perubahan konfigurasi jaringan, operasi islanding, atau perancangan sistem proteksi.</p>
<h4>Keterkaitan</h4><p>Urutan fasa adalah pemeriksaan tersendiri di samping kesesuaian tegangan, frekuensi, dan sudut fasa. Sesudah identifikasi, metode rotasi medan magnet dan phase sequence meter dapat digunakan sebagai pemeriksaan lanjutan.</p>
<h4>Kesalahan umum</h4><p>Menganggap label terminal yang sama menjamin urutan fasa sama, atau menyimpulkan urutan hanya dari pembacaan besar tegangan. Besar tegangan dapat seimbang ketika urutannya tetap salah.</p>
</details>

<details>
<summary><h3>B. Rotasi Medan Magnet sebagai Dasar Urutan Fasa</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah hubungan antara urutan arus tiga fasa, arah putaran medan magnet stator, dan indikasi urutan fasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaitkan perubahan urutan fasa dengan perubahan arah rotasi medan magnet berputar pada mesin sinkron.</p>
<h4>Poin bahasan</h4><p>Arus tiga fasa yang seimbang dan berurutan membentuk medan magnet berputar. Menukar dua fasa membalik urutan fasa dan arah rotasi medan. Prinsip ini menjelaskan mengapa pertukaran konduktor bukan koreksi yang boleh dilakukan tanpa verifikasi, terutama ketika generator akan diparalelkan dengan bus [S1][S2].</p>
<h4>Definisi &amp; notasi</h4><p>Frekuensi listrik dinyatakan dengan f dalam hertz dan jumlah kutub mesin dengan P. Kecepatan sinkron medan magnet adalah n<sub>s</sub> dalam putaran per menit. Arah rotasi medan ditentukan oleh urutan waktu arus pada fasa-fasa stator.</p>
<h4>Rumus &amp; prosedur</h4><p>Kecepatan sinkron memenuhi n<sub>s</sub> = 120f/P. Persamaan ini menentukan besar kecepatan, bukan arah putaran; arah bergantung pada urutan fasa. Untuk verifikasi, bandingkan urutan fasa generator dengan bus menggunakan metode ukur yang disetujui, tanpa menjadikan percobaan perubahan sambungan pada sistem bertegangan sebagai metode pemeriksaan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: mesin dua kutub pada 50 Hz memiliki n<sub>s</sub> = 120 × 50 / 2 = 3.000 putaran per menit. Jika urutan tiga fasa dibalik dengan menukar dua fasa, besar n<sub>s</sub> tetap 3.000 putaran per menit, tetapi arah medan magnet berbalik. Latihan: hitung kecepatan sinkron mesin enam kutub pada 60 Hz dan nyatakan apakah rumus tersebut menentukan arah medan.</p>
<h4>Batas Cakupan</h4><p>Uraian berfokus pada prinsip medan putar untuk memahami urutan fasa. Pembahasan tidak mencakup prosedur pengawatan mesin yang sedang beroperasi atau operasi islanding.</p>
<h4>Keterkaitan</h4><p>Prinsip rotasi medan menjelaskan mengapa detektor urutan fasa memberikan indikasi berbeda untuk RST dan RTS. Hasil verifikasi ini melengkapi pemeriksaan sinkronisasi sebelum penutupan pemutus.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan arah medan hanya dari nilai frekuensi, atau menganggap pembalikan urutan mengubah besar kecepatan sinkron. Frekuensi dan jumlah kutub menentukan besar kecepatan; urutan menentukan arah.</p>
</details>

<details>
<summary><h3>C. Detektor Urutan Fasa dan Pemeriksaan dengan Lampu Sinkronisasi</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah penggunaan phase sequence meter sebagai alat verifikasi urutan serta pembedaan fungsinya dari lampu sinkronisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan informasi yang diberikan detektor urutan fasa dan batas informasi yang diperoleh dari metode lampu sinkronisasi atau transformator tegangan.</p>
<h4>Poin bahasan</h4><p>Phase sequence meter menunjukkan urutan fasa sumber yang diuji, dengan cara dan batas penggunaan mengikuti spesifikasi alat. Lampu sinkronisasi atau rangkaian pengukuran melalui P.T. membantu membandingkan tegangan antarsumber dan perubahan sudut fasa, tetapi susunan indikator harus sesuai rancangan. Hasil urutan fasa perlu diperiksa sebelum menafsirkan kondisi lampu untuk penyinkronan [S1][S4].</p>
<h4>Definisi &amp; notasi</h4><p>Phase sequence meter adalah alat ukur yang mengindikasikan urutan fasa pada terminal pengukuran. P.T. adalah potential transformer atau transformator tegangan yang menurunkan tegangan untuk pengukuran dan rangkaian indikasi sesuai desain. Lampu sinkronisasi menunjukkan hubungan tegangan yang ditentukan oleh topologi pemasangannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Ikuti rating tegangan, kategori ukur, diagram sambungan, dan petunjuk alat; pengukuran pada instalasi bertegangan harus dilakukan personel berwenang dengan alat pelindung dan prosedur setempat. Catat urutan generator dan bus secara terpisah. Jangan memakai nyala atau padam lampu sebagai bukti tunggal bahwa urutan fasa benar, karena indikasinya bergantung pada rangkaian lampu dan koneksi P.T.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: alat yang disetujui untuk sistem 400 V menunjukkan RST pada bus dan RTS pada generator. Hasil ini menyatakan urutan tidak cocok; pada bus 400 V antarfasa (V<sub>p</sub> = 400/√3 ≈ 230,9 V), dua fasa yang tertukar mengalami beda sudut 120° sehingga tegangan selisih antarfasa mencapai |ΔV| = 2 × 230,9 × sin 60° = 400 V (dan hingga 2 × 400 = 800 V pada kondisi ekstrem antarfasa berlawanan saat sudut putar terus berubah), jauh melampaui toleransi aman sinkronisasi. Latihan: sebuah phase sequence meter menunjukkan urutan yang sama pada bus dan generator, tetapi satu lampu sinkronisasi menyala terang. Sebutkan dua pemeriksaan lain yang diperlukan sebelum menyimpulkan kondisi penyinkronan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas interpretasi alat ukur dan indikator pada konteks penyinkronan. Tidak memberikan instruksi pengawatan lapangan yang spesifik dan tidak membahas operasi islanding.</p>
<h4>Keterkaitan</h4><p>Hasil phase sequence meter memastikan urutan sebelum analisis beda tegangan dan sudut fasa. Lampu sinkronisasi atau P.T. menjadi bagian pemeriksaan berikutnya, bersama kecocokan tegangan dan frekuensi.</p>
<h4>Kesalahan umum</h4><p>Menggunakan phase sequence meter di luar ratingnya, mengabaikan urutan probe, atau memperlakukan indikasi satu lampu sebagai pengganti pemeriksaan urutan fasa dan parameter sinkronisasi lainnya.</p>
</details>

<details>
<summary><h3>D. Tegangan Beda pada Ketidaksesuaian Urutan dan Sudut 120 Derajat</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung beda fasor dengan definisi tegangan yang tegas dan menghindari salah tafsir terhadap faktor 2√3 V<sub>L</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tegangan beda antara dua fasor dan menjelaskan bahwa hasil bergantung pada apakah V<sub>L</sub> menyatakan tegangan fasa-ke-netral atau tegangan antarfasa.</p>
<h4>Poin bahasan</h4><p>Untuk dua fasor dengan besar sama V dan beda sudut 120°, besar selisih vektor adalah √3V. Jika V<sub>L</sub> didefinisikan sebagai tegangan fasa-ke-netral, hasil satu pasangan fasor adalah √3V<sub>L</sub>, bukan 2√3V<sub>L</sub>. Ekspresi 2√3V<sub>L</sub> dapat muncul sebagai batas penjumlahan konservatif dua besar selisih √3V<sub>L</sub>; itu bukan hasil fasor tunggal yang otomatis berlaku pada semua kondisi salah urutan. Untuk sistem seimbang, V<sub>LL</sub> = √3V<sub>ph</sub> [S1][S2].</p>
<h4>Definisi &amp; notasi</h4><p>Dalam subbab ini V<sub>L</sub> secara khusus berarti tegangan fasa-ke-netral, bukan tegangan antarfasa. V<sub>LL</sub> berarti tegangan antarfasa. Beda fasor adalah magnitudo hasil pengurangan dua fasor, bukan penjumlahan skalar nilai RMS kecuali dinyatakan sebagai batas konservatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk fasor sama besar V dengan beda sudut θ, ΔV = √(V² + V² − 2V²cosθ). Pada θ = 120°, ΔV = √3V. Karena V<sub>LL</sub> = √3V<sub>L</sub>, beda antara fasor fasa-ke-netral yang terpisah 120° sama dengan V<sub>LL</sub>. Jika konteks rangkaian tertentu menghasilkan dua komponen beda yang dijumlahkan secara konservatif, batas skalar jumlahnya 2√3V<sub>L</sub>; nilai aktual harus ditentukan dari diagram fasor rangkaian, bukan diasumsikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: misalkan V<sub>L</sub> = 230 V fasa-ke-netral. Untuk satu pasang fasor dengan sudut 120°, ΔV = √3 × 230 V = 398,4 V. Batas konservatif jumlah dua komponen sebesar 2√3 × 230 V = 796,7 V. Nilai kedua bukan beda fasor tunggal; nilai antarfasa sistem seimbang adalah V<sub>LL</sub> = √3 × 230 V = 398,4 V. Latihan: dengan V<sub>L</sub> = 120 V, hitung beda satu pasang fasor 120° dan batas konservatif 2√3V<sub>L</sub>, lalu jelaskan perbedaan maknanya.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini menerangkan geometri fasor untuk analisis konseptual. Nilai gangguan aktual bergantung pada impedansi generator, transformator, kabel, titik sambung, dan karakteristik proteksi; bab ini tidak digunakan untuk menetapkan rating peralatan.</p>
<h4>Keterkaitan</h4><p>Ketidaksesuaian urutan dapat membuat fasor yang dipertemukan tidak cocok walaupun nilai RMS masing-masing sumber sama. Analisis ini mendasari penjelasan risiko saat konduktor disambungkan pada kondisi salah.</p>
<h4>Kesalahan umum</h4><p>Menggunakan V<sub>L</sub> dengan arti berbeda dalam satu perhitungan, mengalikan hasil fasor tunggal dengan dua tanpa alasan rangkaian, atau menyebut batas konservatif sebagai tegangan aktual pada terminal.</p>
</details>

<details>
<summary><h3>E. Risiko Hubung Singkat Keras akibat Salah Sambung</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah konsekuensi elektroteknis dan respons proteksi ketika sumber dengan urutan fasa tidak cocok disambungkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan mengapa salah urutan atau salah pasangan konduktor dapat menimbulkan arus transien besar, tekanan mekanis, dan kerusakan peralatan.</p>
<h4>Poin bahasan</h4><p>Jika pemutus menyambungkan sumber dengan fasor yang tidak cocok, beda tegangan di antara terminal yang dipertemukan dapat mendorong arus sirkulasi atau arus gangguan besar, dibatasi oleh impedansi total sistem. Kejadian dapat menghasilkan gaya elektromagnetik, pemanasan, penurunan tegangan, kerusakan isolasi, dan operasi proteksi. Besar arus tidak dapat dihitung dari urutan fasa saja; analisis memerlukan data impedansi dan konfigurasi sistem [S3][S5].</p>
<h4>Definisi &amp; notasi</h4><p>Hubung singkat keras adalah gangguan dengan impedansi lintasan rendah sehingga arus prospektif dapat sangat besar. I<sub>sc</sub> menyatakan arus hubung singkat, dan Z<sub>eq</sub> adalah impedansi ekuivalen sumber serta lintasan gangguan. ANSI 87G merujuk pada proteksi diferensial generator; ANSI 32 merujuk pada proteksi daya arah atau daya balik sesuai aplikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan fasor sederhana, I<sub>sc</sub> ≈ ΔV/Z<sub>eq</sub>. Persamaan ini hanya perkiraan awal; evaluasi nyata perlu mempertimbangkan impedansi subtransien generator, kontribusi sumber lain, transformator, kabel, dan waktu pemutusan proteksi. Verifikasi urutan fasa, tegangan, frekuensi, serta sudut fasa sebelum penyinkronan, dan jangan menutup pemutus bila pemeriksaan gagal. Pengujian serta kajian proteksi harus mengikuti rancangan dan prosedur personel berwenang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh hitung ilustratif, bukan nilai desain: jika beda tegangan ekuivalen ΔV = 400 V dan impedansi total lintasan Z<sub>eq</sub> = 0,20 Ω, maka I<sub>sc</sub> ≈ 400 / 0,20 = 2.000 A. Nilai ini menunjukkan sensitivitas arus terhadap impedansi rendah; sistem nyata dapat memiliki nilai berbeda dan harus dihitung berdasarkan data peralatan. Latihan: dengan ΔV = 300 V dan Z<sub>eq</sub> = 0,15 Ω, hitung arus perkiraan serta sebutkan dua data sistem yang perlu diperoleh sebelum penilaian proteksi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menjelaskan risiko dan prinsip estimasi, bukan prosedur untuk sengaja menimbulkan gangguan atau panduan penyetelan proteksi. Cakupan buku tetap pada penyinkronan, lampu sinkronisasi atau P.T., pembagian beban MW dan MVAR, serta reverse power relay; tidak membahas islanding.</p>
<h4>Keterkaitan</h4><p>Verifikasi urutan fasa mencegah penutupan pada keadaan yang tidak cocok. Setelah penyinkronan yang benar, pengaturan pembagian beban MW dan MVAR serta pemantauan reverse power relay menjadi topik operasi paralel terkait.</p>
<h4>Kesalahan umum</h4><p>Menganggap pemutus atau relay pasti mencegah semua kerusakan, menyamakan arus aktual dengan nilai dari contoh ilustratif, atau mencoba menguji dugaan salah urutan melalui penutupan pemutus.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Trafo Tegangan (P.T.) untuk Pengukuran Sinkronisasi Tegangan Menengah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan trafo tegangan atau voltage transformer (VT/PT) untuk pengukuran dan pemeriksaan sinkronisasi generator pada sistem tegangan menengah. Pekerjaan pada rangkaian tegangan menengah hanya boleh dilakukan personel kompeten dengan prosedur keselamatan, diagram, dan peralatan yang sesuai.</p>

<details>
<summary><h3>A. Rasio Transformasi dan Pengukuran Tegangan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: rasio PT, tegangan primer dan sekunder, serta penerapan hasil pengukuran untuk membandingkan tegangan generator dan bus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara menafsirkan rasio transformasi PT dan menggunakan tegangan sekunder untuk memperkirakan tegangan primer dalam pemeriksaan sinkronisasi.</p>
<h4>Poin bahasan</h4>
<p>PT menurunkan tegangan sistem ke tingkat yang sesuai untuk alat ukur dan relai. Rasio nominal harus sesuai dengan tegangan sistem, sambungan, dan tegangan sekunder peralatan. Pembacaan sekunder hanya mewakili tegangan primer jika rasio, polaritas, sambungan, dan kondisi PT benar [S1] [S2]. Pemeriksaan sinkronisasi juga memerlukan penilaian frekuensi, sudut fase, dan urutan fase, bukan tegangan saja [S4].</p>
<h4>Definisi &amp; notasi</h4>
<p>V<sub>p</sub> adalah tegangan primer PT; V<sub>s</sub> adalah tegangan sekunder; K adalah rasio transformasi tegangan, yaitu V<sub>p</sub> dibagi V<sub>s</sub>. Nilai nameplate dapat menyatakan tegangan antarfasa atau tegangan fasa-netral, sehingga jenis nilai yang dibandingkan harus sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>K = V<sub>p</sub> / V<sub>s</sub>. Dengan demikian, V<sub>p</sub> = K × V<sub>s</sub>. Sebelum menggunakan hasil ukur, cocokkan nameplate PT dengan diagram satu garis dan diagram pengawatan. Pastikan pula meter atau relai terhubung pada terminal serta konfigurasi yang benar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: PT dengan rasio 11.000 V/110 V memiliki K = 100. Jika tegangan sekunder terukur 108 V, tegangan primer yang diperkirakan adalah 100 × 108 V = 10.800 V. Selisih terhadap tegangan primer nominal 11.000 V adalah 200 V.</p>
<p>Latihan: PT berasio 6.600 V/110 V menunjukkan 105 V di sisi sekunder. Hitung rasio K dan perkiraan tegangan primernya.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini membahas pengukuran tegangan untuk sinkronisasi, bukan perancangan isolasi PT, koordinasi isolasi, atau pengujian tegangan tinggi.</p>
<h4>Keterkaitan</h4>
<p>Rasio PT menjadi dasar untuk membandingkan tegangan generator dengan tegangan bus dan membaca instrumen sinkronisasi pada rangkaian sekunder.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan tegangan antarfasa dengan tegangan fasa-netral, mengabaikan rasio PT, atau menganggap nilai sekunder yang tampak benar selalu membuktikan rangkaian primer dan pengawatan PT sehat.</p>
</details>

<details>
<summary><h3>B. Konfigurasi Y-Y dan Open-Delta</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: fungsi sambungan Y-Y dan open-delta dalam pengukuran tiga fasa serta konsekuensi pemilihan konfigurasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali sambungan Y-Y dan open-delta pada rangkaian PT serta memahami batas penggunaannya dalam pengukuran sinkronisasi.</p>
<h4>Poin bahasan</h4>
<p>Pada Y-Y, tiga PT disambungkan dalam konfigurasi bintang pada sisi primer dan sekunder sesuai diagram sistem. Sambungan ini dapat menyediakan besaran fasa-netral dan antarfasa bila sistem dan rancangan mendukungnya. Open-delta memakai dua PT untuk memperoleh tegangan antarfasa tertentu; konfigurasi ini tidak menyediakan seluruh besaran tiga fasa dengan kemampuan yang sama seperti tiga PT dalam Y-Y. Pemilihan sambungan harus mengikuti sistem pembumian, kebutuhan ukur, polaritas, dan rancangan proteksi [S1] [S2]. Penilaian urutan fase untuk sinkronisasi tetap harus dilakukan dengan metode yang sesuai, bukan disimpulkan dari satu pembacaan tegangan saja [S4].</p>
<h4>Definisi &amp; notasi</h4>
<p>Y-Y adalah sambungan bintang pada sisi primer dan sekunder. Open-delta adalah susunan delta yang menggunakan dua unit PT dan memiliki satu sisi delta yang terbuka. V<sub>LL</sub> menyatakan tegangan antarfasa dan V<sub>LN</sub> menyatakan tegangan fasa-netral.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sistem tiga fasa seimbang dengan sambungan bintang, besar tegangan antarfasa adalah √3 kali besar tegangan fasa-netral. Verifikasi setiap polaritas terminal dan hubungan antarfasa berdasarkan diagram pabrikan. Jangan menyimpulkan polaritas hanya dari posisi fisik kabel atau terminal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada sistem seimbang dengan V<sub>LN</sub> = 110 V di sisi sekunder Y, V<sub>LL</sub> = √3 × 110 V ≈ 190,5 V. Nilai tersebut adalah tegangan antarfasa sekunder, bukan tegangan primer.</p>
<p>Latihan: Pada sisi sekunder sambungan Y, tegangan fasa-netral terukur 63,5 V. Hitung perkiraan tegangan antarfasa untuk sistem seimbang.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini tidak menetapkan konfigurasi universal untuk setiap sistem. Diagram, pembumian, dan fungsi proteksi instalasi menentukan sambungan yang diizinkan.</p>
<h4>Keterkaitan</h4>
<p>Konfigurasi PT menentukan besaran dan referensi fase yang tersedia bagi voltmeter, lampu sinkronisasi, alat pemeriksa urutan fase, dan relai.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap open-delta setara dengan tiga PT pada semua fungsi, mengabaikan tegangan fasa-netral, atau menghubungkan terminal berdasarkan asumsi tanpa pemeriksaan diagram dan polaritas.</p>
</details>

<details>
<summary><h3>C. Kelas Akurasi untuk Pengukuran dan Proteksi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: perbedaan kebutuhan akurasi pengukuran dan proteksi serta cara membaca penandaan nameplate PT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bahwa kelas akurasi dipilih berdasarkan fungsi PT dan bahwa persyaratan pengukuran tidak selalu sama dengan persyaratan proteksi.</p>
<h4>Poin bahasan</h4>
<p>Kelas akurasi menunjukkan kinerja PT dalam kondisi dan rentang yang ditentukan standar serta pabrikan. Kelas untuk pengukuran ditujukan pada ketelitian pembacaan dalam rentang ukur yang ditentukan; kelas untuk proteksi ditujukan agar keluaran tetap berguna bagi relai pada kondisi yang ditentukan. Penandaan, batas, dan cara pengujian harus ditafsirkan berdasarkan standar produk dan nameplate, bukan hanya angka kelasnya [S1] [S2]. Kinerja relai proteksi juga bergantung pada keseluruhan rantai ukur, konfigurasi, dan pengaturan sistem [S5].</p>
<h4>Definisi &amp; notasi</h4>
<p>Kelas akurasi adalah penandaan kinerja yang ditetapkan menurut standar terkait. Burden adalah beban sekunder yang tersambung ke PT, biasanya dinyatakan dalam VA. Nameplate memuat informasi seperti rasio, kelas, burden, frekuensi, dan tingkat isolasi sesuai jenis PT.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inventarisasi beban sekunder yang tersambung, tentukan fungsi masing-masing rangkaian, lalu cocokkan kebutuhan akurasi dan burden dengan nameplate serta spesifikasi perangkat. Gunakan standar yang dinyatakan pabrikan untuk menafsirkan batas kinerja; jangan menerapkan toleransi dari kelas atau standar lain tanpa verifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu PT memiliki sirkuit sekunder terpisah yang pada nameplate ditandai untuk pengukuran dan proteksi. Meter tegangan dipasang pada sirkuit pengukuran dan relai pada sirkuit proteksi. Sebagai verifikasi numerik, apabila belitan pengukuran berkapasitas burden 15 VA dibebani voltmeter 3 VA, synchroscope 5 VA, dan rugi kabel sekunder 2 VA, maka total beban 10 VA (66,7% rating) masih memenuhi syarat kelas akurasi; jika total beban mencapai 18 VA (120%), rasio pengukuran berisiko menyimpang. Penandaan pada satu sirkuit tidak otomatis berlaku bagi sirkuit yang lain.</p>
<p>Latihan: Nameplate PT mencantumkan kelas dan burden untuk dua sirkuit sekunder. Buat daftar informasi yang perlu dicocokkan sebelum meter dan relai dihubungkan ke masing-masing sirkuit.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan angka toleransi kelas yang berlaku untuk semua PT. Rujuk standar yang dinyatakan pada nameplate, spesifikasi proyek, dan dokumentasi pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Akurasi pengukuran tegangan memengaruhi penilaian kecocokan tegangan sebelum sinkronisasi; kinerja sirkuit proteksi bergantung pada kecocokan PT, burden, dan perangkat yang terhubung.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kelas pengukuran dengan kelas proteksi, mengabaikan standar yang dipakai pabrikan, atau memilih PT hanya berdasarkan rasio tanpa mengecek kelas dan burden.</p>
</details>

<details>
<summary><h3>D. Burden VA dan Pengaruhnya terhadap Kinerja PT</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: menghitung burden sekunder dan memeriksa kesesuaiannya dengan kapasitas yang dinyatakan pabrikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung beban semu perangkat pada sekunder PT dan memahami pentingnya menjaga beban tersebut dalam batas yang ditetapkan.</p>
<h4>Poin bahasan</h4>
<p>Burden total mencakup beban meter, relai, alat sinkronisasi, lampu indikator, serta rugi kabel sekunder. Beban yang berlebihan dapat mengganggu kinerja akurasi PT. Nilai batas burden dan kondisi penerapannya harus mengikuti nameplate serta standar yang berlaku untuk PT tersebut [S1] [S2]. Pengawatan sekunder perlu dinilai sebagai satu rangkaian, sebab penambahan perangkat atau panjang kabel dapat mengubah burden total.</p>
<h4>Definisi &amp; notasi</h4>
<p>S adalah daya semu dalam VA; V adalah tegangan sekunder dalam volt; I adalah arus sekunder dalam ampere; R adalah resistansi total kabel dalam ohm. Untuk beban satu fasa, S = V × I. Rugi kabel resistif dapat diperkirakan dengan I²R pada rangkaian yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlahkan burden perangkat pada rangkaian yang sama dengan memperhatikan metode penjumlahan yang sesuai untuk faktor daya dan jenis bebannya. Tambahkan kontribusi kabel berdasarkan arus serta resistansinya. Bandingkan hasil dengan rating burden pada nameplate. Bila data beban tidak tersedia, peroleh data dari dokumentasi pabrikan atau pengukuran yang sesuai oleh personel kompeten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada sekunder 110 V, meter menarik 0,020 A dan relai menarik 0,030 A. Dengan asumsi faktor daya mendekati satu dan mengabaikan kabel, burden gabungan adalah 110 × (0,020 + 0,030) = 5,5 VA.</p>
<p>Latihan: Pada sekunder 110 V, dua perangkat masing-masing menarik 0,015 A dan 0,025 A. Dengan asumsi faktor daya mendekati satu dan mengabaikan kabel, hitung burden gabungannya.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan sederhana ini tidak menggantikan data burden pabrikan, perhitungan kabel lengkap, atau evaluasi respons transien dan kinerja proteksi.</p>
<h4>Keterkaitan</h4>
<p>Burden yang sesuai membantu mempertahankan kinerja pengukuran tegangan yang dipakai untuk membandingkan generator dengan bus.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan hanya beban meter, melupakan kabel atau perangkat tambahan, dan menganggap burden maksimum yang tercantum selalu menjadi target operasi.</p>
</details>

<details>
<summary><h3>E. Isolasi dan Pengamanan Sekering PT</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: pengamanan rangkaian PT sebelum inspeksi atau penggantian sekering, dengan mengutamakan prosedur kerja aman dan instruksi instalasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan prinsip pengamanan rangkaian sekunder PT dan sekeringnya sebelum pekerjaan, serta mencegah kesalahan yang dapat menimbulkan bahaya atau kerusakan peralatan.</p>
<h4>Poin bahasan</h4>
<p>Pekerjaan harus mengikuti prosedur keselamatan lokasi, izin kerja, diagram, dan instruksi pabrikan. Isolasi sumber terkait, lakukan penguncian dan pelabelan sesuai prosedur, lalu verifikasi ketiadaan tegangan dengan alat yang sesuai dan telah diperiksa. Perlakukan seluruh terminal sebagai bertegangan sampai verifikasi dilakukan. Jangan pernah menghubung-singkatkan sekunder PT; tindakan tersebut dapat menghasilkan arus berbahaya dan merusak peralatan. Gunakan sekering dengan tipe dan rating yang ditentukan, dan jangan mengganti sekering saat rangkaian belum diamankan [S1] [S2]. Proteksi generator harus tetap dipertimbangkan dalam konteks keseluruhan rancangan sistem [S5].</p>
<h4>Definisi &amp; notasi</h4>
<p>Isolasi adalah pemisahan sumber energi menggunakan sarana yang ditetapkan untuk instalasi. Sekering PT adalah perangkat proteksi pada rangkaian PT sesuai desain. Penguncian dan pelabelan adalah pengendalian agar perangkat isolasi tidak dioperasikan tanpa izin selama pekerjaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ikuti urutan kerja yang disahkan untuk instalasi: identifikasi rangkaian dan sumbernya; informasikan pekerjaan kepada pihak terkait; isolasi sesuai prosedur; terapkan penguncian dan pelabelan; verifikasi ketiadaan tegangan dengan alat yang sesuai; lakukan pekerjaan hanya dalam batas izin kerja; lalu pasang kembali penutup dan pengaman, lepaskan penguncian sesuai prosedur, dan verifikasi status rangkaian sebelum pengoperasian. Jika rangkaian tidak dapat dipastikan aman, hentikan pekerjaan dan minta penilaian personel berwenang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk PT berkapasitas burden 30 VA pada tegangan sekunder 110 V, arus nominal sekunder adalah I<sub>n</sub> = 30 ÷ 110 ≈ 0,27 A sehingga rating sekering umumnya dipilih pada kisaran 1 A–2 A sesuai kurva koordinasi pabrikan agar tidak putus oleh lonjakan magnetisasi sesaat. Sebelum inspeksi sekering pada rangkaian sekunder PT 110 V, petugas mengacu pada diagram, mengamankan sumber sesuai prosedur lokasi, menerapkan penguncian dan pelabelan, lalu memverifikasi ketiadaan tegangan dengan alat yang sesuai. Setelah kondisi aman dikonfirmasi, sekering diperiksa dan hanya diganti dengan tipe serta rating yang ditentukan pabrikan. Nilai 110 V adalah tegangan nominal sekunder, bukan pernyataan bahwa rangkaian aman disentuh.</p>
<p>Latihan: Susun urutan pemeriksaan dokumen dan pengamanan yang harus dipenuhi sebelum teknisi berwenang memeriksa sekering sekunder PT, termasuk tindakan jika ketiadaan tegangan tidak dapat dipastikan.</p>
<h4>Batas Cakupan</h4>
<p>Uraian ini bukan instruksi untuk bekerja langsung pada peralatan bertegangan. Prosedur rinci, alat pelindung, jarak aman, dan metode isolasi ditentukan oleh peraturan serta prosedur keselamatan instalasi yang berlaku.</p>
<h4>Keterkaitan</h4>
<p>Rangkaian PT yang terisolasi atau sekering yang putus dapat menghilangkan sinyal tegangan ke alat ukur dan relai. Status rangkaian harus dipastikan sebelum hasil pengukuran digunakan untuk keputusan sinkronisasi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sekering sekunder sebagai bukti isolasi, bekerja tanpa verifikasi ketiadaan tegangan, memasang rating sekering yang tidak sesuai, atau menghubung-singkatkan sekunder PT saat pemeriksaan.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Metode Lampu Sinkronisasi: Gelap, Terang, dan Putar (Two-Bright One-Dark)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan penggunaan lampu sinkronisasi untuk memeriksa beda tegangan, frekuensi, sudut fase, dan urutan fase sebelum generator diparalelkan. Lampu adalah alat indikasi, bukan pengganti instrumen ukur, pemeriksaan rangkaian, atau prosedur operasi yang disetujui.</p>

<details><summary><h3>A. Prinsip Rangkaian Lampu Sinkronisasi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya ialah membedakan indikasi kesesuaian fase dari indikasi beda fase dan memahami batas informasi yang diberikan lampu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara rangkaian lampu membandingkan tegangan generator masuk dengan tegangan busbar serta mengidentifikasi kondisi yang perlu diperiksa sebelum penutupan pemutus.</p>
<h4>Poin bahasan</h4>
<p>Lampu sinkronisasi dipasang pada rangkaian sekunder transformator tegangan atau pada titik ukur bertegangan rendah yang sesuai. Pola nyala bergantung pada sambungan lampu, besar dan beda fase tegangan, frekuensi relatif, serta urutan fase. Tegangan dan frekuensi perlu diperiksa dengan alat ukur; pola lampu saja tidak memastikan semua syarat sinkronisasi terpenuhi. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>V<sub>sec</sub></strong> adalah tegangan sekunder transformator tegangan yang menjadi acuan rangkaian lampu. <strong>ΔV</strong> adalah beda magnitudo tegangan generator dan busbar. <strong>Δf</strong> adalah selisih frekuensi generator terhadap busbar. <strong>δ</strong> adalah beda sudut fase pada titik ukur. <strong>Urutan fase</strong> adalah urutan perubahan fase, misalnya ABC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua tegangan dengan magnitudo sama, beda tegangan fasor pada lampu yang tersambung di antara keduanya adalah |V<sub>L</sub>| = 2V<sub>sec</sub>|sin(δ/2)|. Nilai ini menjadi nol saat δ = 0° dan mencapai 2V<sub>sec</sub> saat δ = 180°. Sebelum memakai pola lampu, pastikan diagram sambungan, identitas fase, rating lampu, transformator tegangan, dan perlindungan rangkaian telah diverifikasi oleh personel kompeten.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika V<sub>sec</sub> = 110 V dan δ = 60°, beda tegangan lampu ialah 2 × 110 × sin 30° = 110 V. Perhitungan ini mengasumsikan kedua tegangan memiliki magnitudo sama.</p>
<p><strong>Latihan:</strong> Dengan V<sub>sec</sub> = 100 V dan δ = 120°, hitung besar beda tegangan pada lampu yang membandingkan dua tegangan tersebut. Nyatakan asumsi yang digunakan.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini membahas indikasi lampu pada proses sinkronisasi generator. Pembahasan tidak mencakup islanding, rancangan proteksi lengkap, atau penggantian interlock dan prosedur operasi.</p>
<h4>Keterkaitan</h4>
<p>Prinsip ini menjadi dasar untuk membaca rangkaian tiga lampu gelap, tiga lampu terang, dan kombinasi dua terang satu gelap pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap lampu yang padam membuktikan tegangan, frekuensi, urutan fase, dan sudut fase semuanya benar. Padamnya lampu hanya menunjukkan keadaan rangkaian pada titik dan saat pengamatan tersebut.</p>
</details>

<details><summary><h3>B. Metode Tiga Lampu Gelap (Three-Dark)</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya ialah sambungan lampu fase-sepadan, kondisi padam serentak, dan keterbatasan pemeriksaan urutan fase.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan cara membaca tiga lampu yang masing-masing menghubungkan fase generator masuk dengan fase busbar yang bersesuaian.</p>
<h4>Poin bahasan</h4>
<p>Dalam sambungan tiga lampu gelap, setiap lampu membandingkan satu fase generator dengan fase busbar yang sama. Jika tegangan dan sudut fase cocok, beda tegangan pada tiap lampu mendekati nol sehingga ketiganya padam. Bila frekuensi berbeda, terang lampu berubah mengikuti pergeseran sudut fase. Keserentakan padam harus ditafsirkan bersama verifikasi urutan fase dan pengukuran listrik. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>L1, L2, L3</strong> adalah lampu pada pasangan fase sepadan. <strong>δ(t)</strong> adalah beda sudut fase yang berubah terhadap waktu jika frekuensi berbeda. Kondisi gelap berarti beda tegangan pada lampu berada di bawah tingkat yang menghasilkan cahaya jelas, bukan berarti tegangan sistem hilang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pasangan fase dengan magnitudo sama, tegangan lampu mengikuti |V<sub>L</sub>| = 2V<sub>sec</sub>|sin(δ/2)|. Dengan sambungan tiga fase sepadan dan urutan fase benar, lampu-lampu mencapai keadaan gelap bersama saat δ mendekati 0°. Amati pola dan laju perubahan nyala, lalu gunakan voltmeter, frekuensimeter, dan prosedur sinkronisasi yang ditetapkan untuk keputusan penutupan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pada V<sub>sec</sub> = 120 V dan δ = 0°, tegangan beda pada masing-masing pasangan sepadan secara ideal adalah 2 × 120 × sin 0° = 0 V. Karena itu, ketiga lampu idealnya padam.</p>
<p><strong>Latihan:</strong> Jika V<sub>sec</sub> = 100 V dan beda sudut fase 30°, hitung tegangan beda pada satu lampu dengan asumsi magnitudo kedua tegangan sama.</p>
<h4>Batas Cakupan</h4>
<p>Metode ini tidak memberikan pembacaan numerik presisi untuk Δf atau δ. Jangan menganggap kesamaan waktu padam sebagai satu-satunya bukti urutan fase benar.</p>
<h4>Keterkaitan</h4>
<p>Berbeda dari metode gelap, metode terang memakai sambungan silang yang membuat lampu menyala saat kondisi fase mendekati kesesuaian.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan fase telah cocok hanya dari satu lampu yang padam, padahal dua lampu lain masih menyala atau pola nyala tidak serentak. Ketidakserentakan dapat mengindikasikan urutan fase keliru, sambungan salah, atau masalah rangkaian.</p>
</details>

<details><summary><h3>C. Metode Tiga Lampu Terang (Three-Bright)</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya ialah sambungan silang, kondisi terang mendekati sinkron, dan pemilihan rating lampu terhadap tegangan maksimum rangkaian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pola tiga lampu terang dan alasan rating lampu harus mencakup tegangan beda maksimum yang mungkin muncul.</p>
<h4>Poin bahasan</h4>
<p>Pada susunan terang, lampu dipasang menyilang antara fase generator dan fase busbar yang berbeda sesuai diagram rangkaian. Dengan urutan fase yang benar dan beda fase mendekati nol, beda tegangan pada sambungan silang dapat mendekati tegangan antarfase, sehingga ketiga lampu tampak terang. Untuk dua tegangan fase bermagnitudo V<sub>sec</sub> yang dapat berada berlawanan fase, beda maksimum idealnya 2V<sub>sec</sub>; lampu dan rangkaian harus memiliki rating yang sesuai. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Sambungan silang</strong> menghubungkan fase generator dengan fase busbar berbeda menurut konfigurasi yang dirancang. <strong>V<sub>lampu,maks</sub></strong> adalah tegangan maksimum yang dapat muncul pada terminal lampu. <strong>Rating 2V<sub>sec</sub></strong> berarti rating tegangan lampu sekurang-kurangnya dua kali tegangan sekunder acuan, jika konfigurasi rangkaian memang memungkinkan beda maksimum tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua tegangan dengan magnitudo sama, V<sub>lampu</sub> = 2V<sub>sec</sub>|sin(δ/2)|. Pada δ = 180°, hasilnya 2V<sub>sec</sub>; pada δ = 0°, hasilnya nol untuk pasangan fase sepadan, sedangkan susunan silang menunjukkan beda tegangan sesuai pergeseran fase antarfase pada diagramnya. Tentukan rating dari skema aktual, nilai sekunder transformator tegangan, tegangan transien yang diizinkan, dan spesifikasi lampu. Jangan menetapkan rating hanya dari perkiraan pola nyala.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika V<sub>sec</sub> = 115 V, rating acuan 2V<sub>sec</sub> adalah 2 × 115 = 230 V. Lampu yang dipilih harus memiliki rating yang memenuhi atau melampaui tegangan maksimum rancangan, dengan mempertimbangkan spesifikasi dan standar yang berlaku.</p>
<p><strong>Latihan:</strong> Untuk V<sub>sec</sub> = 100 V, hitung rating acuan 2V<sub>sec</sub>. Jelaskan mengapa rating aktual tetap harus diperiksa terhadap diagram rangkaian dan spesifikasi komponen.</p>
<h4>Batas Cakupan</h4>
<p>Nilai 2V<sub>sec</sub> adalah batas acuan untuk konfigurasi beda dua tegangan fase yang dijelaskan, bukan rating universal bagi semua rangkaian lampu sinkronisasi.</p>
<h4>Keterkaitan</h4>
<p>Susunan dua terang satu gelap menggabungkan indikasi sambungan silang dengan satu lampu fase-sepadan, sehingga pola keadaan sinkron lebih mudah dibedakan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan lampu dengan rating sama dengan V<sub>sec</sub> tanpa meninjau beda maksimum pada sambungan. Kesalahan lain ialah menganggap ketiga lampu harus padam saat sinkron pada susunan yang dirancang untuk menunjukkan keadaan terang.</p>
</details>

<details><summary><h3>D. Kombinasi Dua Terang Satu Gelap (Two-Bright One-Dark)</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya ialah susunan satu lampu fase-sepadan dan dua lampu silang, serta pembacaan pola untuk memeriksa urutan fase dan arah pergeseran frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan pola dua lampu terang dan satu lampu gelap saat sinkron serta cara menafsirkan perubahan pola ketika frekuensi generator berbeda dari frekuensi busbar.</p>
<h4>Poin bahasan</h4>
<p>Dalam konfigurasi two-bright one-dark, satu lampu menghubungkan fase yang bersesuaian dan dua lampu lainnya disambungkan silang sesuai diagram. Ketika kondisi sinkron tercapai dengan urutan fase yang benar, lampu fase-sepadan padam dan dua lampu silang menyala. Arah perubahan pola terhadap waktu dapat menunjukkan apakah frekuensi generator lebih tinggi atau lebih rendah, tetapi kesimpulan bergantung pada pemetaan fase dan susunan sambungan yang telah diverifikasi. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>L<sub>D</sub></strong> adalah lampu fase-sepadan yang menjadi gelap saat sudut fase mendekati nol. <strong>L<sub>B1</sub></strong> dan <strong>L<sub>B2</sub></strong> adalah lampu silang yang terang pada kondisi sinkron dalam konfigurasi ini. <strong>f<sub>G</sub></strong> dan <strong>f<sub>B</sub></strong> masing-masing adalah frekuensi generator masuk dan busbar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selisih frekuensi adalah Δf = f<sub>G</sub> − f<sub>B</sub>. Jika Δf positif, sudut fase relatif bergerak ke arah yang ditentukan oleh konvensi urutan fase dan sambungan; jika Δf negatif, arah geraknya berlawanan. Sebelum memakai arah putaran atau urutan kedipan untuk menyatakan generator terlalu cepat atau terlalu lambat, cocokkan perubahan pola dengan diagram fase yang telah diuji. Gunakan frekuensimeter atau sinkroskop sebagai verifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika frekuensi busbar 50,00 Hz dan generator 50,10 Hz, Δf = 50,10 − 50,00 = +0,10 Hz. Generator berfrekuensi lebih tinggi, sehingga beda sudut fase bergerak dengan laju relatif 360° × 0,10 = 36° per detik.</p>
<p><strong>Latihan:</strong> Frekuensi busbar 60,00 Hz dan generator 59,92 Hz. Hitung Δf dan laju perubahan sudut relatif dalam derajat per detik. Nyatakan apakah generator terlalu cepat atau terlalu lambat.</p>
<h4>Batas Cakupan</h4>
<p>Arah gerak lampu tidak boleh ditafsirkan tanpa verifikasi urutan fase, polaritas transformator tegangan, dan pemasangan lampu. Lampu tidak menentukan sendiri sudut penutupan yang aman.</p>
<h4>Keterkaitan</h4>
<p>Pola ini menghubungkan pemeriksaan fase dengan pemeriksaan frekuensi relatif dan menyediakan dasar untuk menilai keterbatasan ketelitian pengamatan manual.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut arah putaran tertentu sebagai tanda terlalu cepat tanpa mengetahui konfigurasi fase. Arti arah dapat berbalik jika sambungan atau urutan fase berbeda.</p>
</details>

<details><summary><h3>E. Penentuan Arah Kecepatan dan Batas Ketelitian Manual</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya ialah membedakan generator terlalu cepat atau terlalu lambat, memahami rating lampu ganda, dan membatasi keputusan berdasarkan pengamatan mata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memberikan dasar untuk menafsirkan laju perubahan pola lampu, memeriksa rating 2V<sub>sec</sub>, serta menjelaskan mengapa penentuan sudut fase manual memiliki ketidakpastian.</p>
<h4>Poin bahasan</h4>
<p>Frekuensi generator yang lebih tinggi daripada busbar menghasilkan pergeseran sudut relatif dalam satu arah; frekuensi yang lebih rendah menghasilkan arah sebaliknya. Nilai Δf dapat dihitung dari frekuensi terukur, sedangkan lampu memberi indikasi kualitatif tentang laju dan pola perubahan. Untuk sambungan yang dapat mengalami beda maksimum dua kali tegangan sekunder acuan, gunakan rating lampu sekurang-kurangnya 2V<sub>sec</sub> sesuai desain. Kedipan, waktu reaksi pengamat, perbedaan intensitas, dan pencahayaan sekitar membatasi penentuan sudut secara manual. [S1] [S2] [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Generator terlalu cepat</strong> berarti f<sub>G</sub> lebih besar daripada f<sub>B</sub>; <strong>terlalu lambat</strong> berarti f<sub>G</sub> lebih kecil daripada f<sub>B</sub>. <strong>Periode selisih</strong> adalah waktu satu siklus penuh perubahan sudut relatif. <strong>Ketidakpastian manual</strong> mencakup keterbatasan persepsi dan pengukuran waktu oleh pengamat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Δf = f<sub>G</sub> − f<sub>B</sub>. Untuk Δf bukan nol, laju perubahan sudut relatif adalah 360°|Δf| per detik, dan periode satu siklus relatif adalah 1/|Δf| detik. Tentukan tanda Δf dengan pembacaan alat ukur, kemudian cocokkan arah pola lampu dengan konfigurasi fase tervalidasi. Untuk lampu yang mungkin menerima beda maksimum 2V<sub>sec</sub>, pastikan rating lampu memenuhi nilai tersebut serta persyaratan rangkaian. Jangan memilih sudut penutupan hanya dengan memperkirakan kedipan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika f<sub>G</sub> = 50,08 Hz dan f<sub>B</sub> = 50,00 Hz, Δf = +0,08 Hz. Laju perubahan sudut relatif adalah 360° × 0,08 = 28,8° per detik, sedangkan periode relatifnya 1/0,08 = 12,5 detik. Untuk V<sub>sec</sub> = 110 V, nilai acuan rating ganda adalah 2 × 110 = 220 V.</p>
<p><strong>Latihan:</strong> Generator 60,00 Hz dibandingkan dengan busbar 60,12 Hz. Hitung tanda dan besar Δf, laju perubahan sudut relatif, serta periode relatif. Jika V<sub>sec</sub> = 120 V, hitung nilai acuan 2V<sub>sec</sub>.</p>
<h4>Batas Cakupan</h4>
<p>Pengamatan lampu tidak memberikan ketelitian sudut seperti instrumen ukur dan tidak menjamin penutupan aman. Bab ini tidak membahas islanding; proteksi daya balik, pembagian beban MW, dan pembagian beban MVAR berada di luar prosedur lampu, meskipun tetap termasuk lingkup operasi paralel pada buku.</p>
<h4>Keterkaitan</h4>
<p>Hasil pemeriksaan sinkronisasi mendahului pembahasan operasi paralel, pembagian beban aktif dan reaktif, serta fungsi proteksi daya balik dalam bagian lain buku. Pemilihan peralatan dan praktik operasi perlu mengacu pada standar serta panduan yang berlaku.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan mata untuk memperkirakan sudut penutupan dengan presisi, menyamakan arah pola lampu pada semua konfigurasi, atau mengabaikan rating 2V<sub>sec</sub>. Gunakan pengukuran, diagram rangkaian tervalidasi, interlock, dan prosedur setempat sebagai dasar keputusan.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Sinkroskop Analog, Digital, dan Relay Check-Sync (ANSI 25)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas alat indikasi dan fungsi permisif untuk menyinkronkan generator ke bus hidup. Batas tegangan, frekuensi, sudut fase, dan waktu penutupan harus mengikuti rancangan serta prosedur pabrikan; contoh angka di bawah bersifat ilustratif.</p>

<details>
<summary><h3>A. Dasar Sinkroskop dan Syarat Sinkronisasi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: membaca beda frekuensi, beda sudut fase, dan urutan fase sebelum pemutus ditutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi sinkroskop dan kondisi listrik yang perlu diperiksa sebelum generator diparalelkan dengan bus.</p>
<h4>Poin bahasan</h4>
<p>Sinkronisasi memerlukan kesesuaian tegangan, frekuensi, sudut fase, serta urutan fase antara generator dan bus. Sinkroskop menunjukkan arah dan laju pergeseran fase, tetapi tidak dengan sendirinya membuktikan bahwa urutan fase benar. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p>V<sub>G</sub> dan V<sub>B</sub> adalah tegangan generator dan bus; f<sub>G</sub> dan f<sub>B</sub> adalah frekuensinya; Δf = f<sub>G</sub> − f<sub>B</sub>; Δφ adalah sudut fase generator relatif terhadap bus. Urutan fase menyatakan urutan perubahan fase, misalnya ABC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Δf = f<sub>G</sub> − f<sub>B</sub>. Periksa kesesuaian tegangan dan urutan fase dengan alat ukur serta prosedur yang ditetapkan. Amati sinkroskop untuk menilai arah gerak dan kedekatan sudut fase. Jangan menutup pemutus hanya berdasarkan posisi jarum jika kondisi lain belum diverifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bus 50,00 Hz dan generator 50,10 Hz menghasilkan Δf = 0,10 Hz. Generator mendahului bus karena frekuensinya lebih tinggi, sehingga sudut relatifnya bergerak maju. Latihan: bus 60,00 Hz dan generator 59,96 Hz; tentukan Δf dan arah relatif pergeseran fase.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada sinkronisasi tegangan, frekuensi, sudut fase, dan urutan fase. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Persyaratan ini menjadi dasar pembacaan sinkroskop analog dan digital pada subbab berikutnya serta pemeriksaan permisif relay ANSI 25.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kesesuaian frekuensi saja sudah cukup, atau menyimpulkan urutan fase benar hanya dari gerak jarum sinkroskop.</p>
</details>

<details>
<summary><h3>B. Sinkroskop Analog: Jarum, Fast/Slow, dan Posisi Jam 12</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: menafsirkan arah putaran jarum, kecepatan relatif, dan posisi mendekati jam 12.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan cara operator membaca sinkroskop analog dan memperkirakan saat yang sesuai untuk perintah penutupan.</p>
<h4>Poin bahasan</h4>
<p>Jarum berputar mengikuti beda frekuensi relatif. Label fast atau slow pada skala menunjukkan apakah generator mendahului atau tertinggal terhadap bus, tetapi orientasi label dan arah gerak harus dikonfirmasi pada instrumen yang digunakan. Posisi jam 12 lazim menandakan kedekatan fase, dengan syarat kalibrasi dan rangkaian ukur benar. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p>Fast berarti frekuensi generator lebih tinggi daripada frekuensi bus; slow berarti frekuensi generator lebih rendah. Posisi jam 12 adalah acuan visual pada skala sinkroskop, bukan jaminan bahwa sudut fase tepat nol pada semua konfigurasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beda frekuensi tetap, waktu satu putaran jarum adalah T = 1/|Δf|. Periksa tanda fast/slow pada manual panel. Atur frekuensi generator sesuai prosedur, amati jarum mendekati posisi jam 12, lalu perhitungkan waktu penutupan pemutus dan sudut fase yang diizinkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika |Δf| = 0,20 Hz, satu putaran memerlukan T = 1/0,20 = 5 s. Bila Δf = +0,20 Hz, generator fast terhadap bus. Latihan: hitung waktu satu putaran saat Δf = −0,05 Hz dan nyatakan apakah generator fast atau slow.</p>
<h4>Batas Cakupan</h4>
<p>Sinkroskop analog dibahas sebagai alat indikasi, bukan pengganti pengujian urutan fase atau pemeriksaan tegangan.</p>
<h4>Keterkaitan</h4>
<p>Pembacaan analog menjadi pembanding praktis bagi tampilan sinkroskop digital dan bagi pemeriksaan sudut fase oleh relay check-sync.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap jarum yang berada di jam 12 selalu berarti aman menutup, tanpa memperhitungkan arah gerak, waktu operasi pemutus, toleransi sudut, dan keandalan pengukuran.</p>
</details>

<details>
<summary><h3>C. Sinkroskop Dibandingkan dengan Lampu Sinkronisasi dan P.T.</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: membedakan informasi sudut dan frekuensi yang ditampilkan sinkroskop dari pola terang-gelap lampu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan sinkroskop dengan metode lampu sinkronisasi serta menjelaskan peran transformator tegangan atau P.T.</p>
<h4>Poin bahasan</h4>
<p>Sinkroskop memberi indikasi arah dan laju beda fase secara kontinu. Lampu sinkronisasi menunjukkan beda tegangan sesaat pada titik pengukuran; pola perubahan terang dan gelap dapat membantu operator menilai pergeseran fase, bergantung pada sambungan lampu. P.T. menurunkan tegangan ke tingkat yang sesuai bagi pengukuran dan rangkaian sinkronisasi. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>P.T. adalah potential transformer atau transformator tegangan. Metode tiga lampu dapat memakai sambungan terang-gelap yang bergantung pada konfigurasi fase; karena itu, arti pola lampu harus dibaca sesuai diagram rangkaian, bukan diasumsikan sama pada semua panel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan tegangan sisi generator dan bus melalui P.T. dengan rasio serta polaritas yang benar. Untuk metode lampu, verifikasi susunan lampu dan urutan fase sebelum operasi. Gunakan sinkroskop atau lampu bersama alat ukur lain untuk memastikan tegangan, frekuensi, fase, dan urutan fase berada dalam batas yang ditentukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: P.T. dengan rasio 11 000:110 memiliki rasio 100:1. Tegangan primer 10 800 V menghasilkan tegangan sekunder ideal 108 V. Latihan: tentukan tegangan sekunder ideal untuk tegangan primer 10 500 V dengan P.T. 11 000:110.</p>
<h4>Batas Cakupan</h4>
<p>Uraian mencakup lampu sinkronisasi dan P.T. untuk pengukuran sinkronisasi. Tidak membahas rancangan rinci proteksi transformator.</p>
<h4>Keterkaitan</h4>
<p>Metode lampu memberi indikasi visual yang dapat dibandingkan dengan sinkroskop analog atau tampilan digital sebelum pemeriksaan check-sync.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap lampu padam selalu menandakan sinkron, atau mengabaikan rasio, polaritas, dan sambungan fase P.T.</p>
</details>

<details>
<summary><h3>D. Sinkroskop Digital dan Logika Permisif ANSI 25</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: menggabungkan batas beda tegangan, beda frekuensi, dan beda sudut fase sebagai syarat permissive.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi sinkroskop digital dan logika relay check-sync ANSI 25 dalam mengizinkan atau menahan penutupan pemutus.</p>
<h4>Poin bahasan</h4>
<p>Relay ANSI 25 membandingkan besaran dari generator dan bus, lalu memberikan permissive hanya ketika kriteria yang dikonfigurasi terpenuhi. Kriteria lazim mencakup ΔV, Δf, dan Δφ. Sinkroskop digital dapat menampilkan besaran-besaran tersebut, tetapi nilai tampilan dan logika relay harus diverifikasi terhadap diagram serta setelan aktual. [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>ΔV adalah beda magnitudo tegangan; Δf adalah beda frekuensi; Δφ adalah beda sudut fase. ANSI 25 adalah fungsi pemeriksaan sinkronisasi. Permissive adalah izin logika, bukan perintah otomatis untuk menutup pemutus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh bentuk kriteria: |ΔV| ≤ V<sub>lim</sub>, |Δf| ≤ f<sub>lim</sub>, dan |Δφ| ≤ φ<sub>lim</sub>. Nilai batas harus ditetapkan dari studi sistem, kemampuan pemutus, dan petunjuk pabrikan. Uji pengukuran, polaritas, input, keluaran permissive, dan jalur trip sesuai prosedur commissioning yang disetujui.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: V<sub>G</sub> = 400 V dan V<sub>B</sub> = 392 V memberi ΔV = 8 V atau 2% terhadap 400 V. Jika batas ilustratif ditetapkan 3%, syarat ΔV terpenuhi. Latihan: Δf = 0,08 Hz dengan batas 0,10 Hz dan Δφ = 7° dengan batas 10°; tentukan apakah kedua syarat tersebut terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemeriksaan sinkronisasi ANSI 25. Bab ini tidak membahas detail fungsi proteksi lain seperti ANSI 32, 40, atau 87G.</p>
<h4>Keterkaitan</h4>
<p>Permissive ANSI 25 dapat menjadi bagian dari rangkaian kendali pemutus dan berhubungan dengan jendela waktu serta interlock yang dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap keluaran permissive menjamin semua kondisi sistem aman, atau memakai setelan dari aplikasi lain tanpa verifikasi koordinasi dan waktu operasi pemutus.</p>
</details>

<details>
<summary><h3>E. Jendela Waktu, Waktu Pemutus, dan Interlock Dead-Bus/Live-Line</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: mengatur masa berlaku permissive dan membedakan penutupan ke bus hidup dari skema dead-bus yang dirancang khusus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan jendela waktu relay check-sync serta fungsi interlock untuk kondisi bus hidup dan bus mati.</p>
<h4>Poin bahasan</h4>
<p>Jendela waktu membatasi berapa lama permissive tetap berlaku setelah syarat sinkronisasi terpenuhi. Pengaturan perlu mempertimbangkan waktu keluaran relay, waktu mekanis pemutus, dan laju perubahan sudut akibat Δf. Interlock live-line mencegah penutupan bila syarat sinkronisasi bus hidup tidak terpenuhi. Interlock dead-bus hanya boleh mengizinkan penutupan pada konfigurasi yang memang dirancang untuk itu, dengan verifikasi bus mati dan sumber generator yang sesuai. [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Jendela waktu adalah interval validitas permissive. t<sub>CB</sub> adalah waktu operasi pemutus. Dead-bus berarti tegangan bus terukur di bawah ambang yang ditetapkan; live-line berarti bus terdeteksi bertegangan. Ambang dan logika deteksi harus ditentukan oleh desain sistem.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan perubahan sudut selama waktu penutupan adalah Δφ<sub>tambahan</sub> = 360° × Δf × t<sub>CB</sub>. Setel jendela waktu berdasarkan analisis waktu dan toleransi fase, lalu uji interlock live-line dan dead-bus dengan prosedur commissioning yang aman. Pastikan kegagalan sensor atau hilangnya sinyal tidak menghasilkan permissive yang tidak diinginkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Δf = 0,10 Hz dan t<sub>CB</sub> = 0,05 s menghasilkan perubahan sudut perkiraan 360° × 0,10 × 0,05 = 1,8°. Latihan: pada Δf = 0,08 Hz dan t<sub>CB</sub> = 0,10 s, hitung perubahan sudut perkiraan selama penutupan.</p>
<h4>Batas Cakupan</h4>
<p>Interlock dibahas khusus untuk operasi sinkronisasi generator ke bus dan skema dead-bus/live-line yang dirancang. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Jendela waktu menghubungkan batas Δφ dari relay ANSI 25 dengan waktu nyata penutupan pemutus, sedangkan interlock melengkapi pemeriksaan sinkroskop dan pengukuran tegangan.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan jendela permissive terlalu lama, mengabaikan waktu pemutus, atau memakai logika dead-bus tanpa verifikasi independen dan persetujuan desain.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Otomatisasi Sinkronisasi dengan Automatic Synchronizer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fungsi automatic synchronizer (perangkat sinkronisasi otomatis), antarmuka kendali ke governor dan AVR, kompensasi waktu penutupan breaker, pengamanan kegagalan sinkronisasi, serta pemantauan dan kendali melalui SCADA/Modbus. Setelan aktual harus mengikuti data pabrikan, studi sistem, dan prosedur commissioning.</p>

<details>
<summary><h3>A. Arsitektur dan urutan kerja automatic synchronizer</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: jalur pengukuran, logika keputusan, keluaran kendali, dan urutan izin penutupan breaker.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan bagaimana automatic synchronizer mengukur dua sumber tegangan, menyelaraskan kondisi generator masuk dengan bus, lalu memberi perintah penutupan breaker hanya ketika syarat sinkronisasi terpenuhi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Rantai fungsi: transformator tegangan atau masukan pengukuran, pengondisi sinyal, pengukuran beda tegangan dan frekuensi, estimasi sudut fase, logika izin, keluaran bias, serta keluaran perintah breaker. [S1]</li>
<li>Perangkat mengukur tegangan generator masuk dan bus pada konfigurasi fase yang ditentukan pabrikan. Salah urutan fase atau polaritas pengukuran dapat membuat indikasi sudut tidak benar. [S2]</li>
<li>Urutan kendali: verifikasi masukan dan urutan fase, koreksi frekuensi serta tegangan, prediksi sudut saat kontak breaker menutup, pemeriksaan seluruh batas izin, kemudian kirim perintah penutupan. [S3]</li>
<li>Automatic synchronizer tidak menggantikan fungsi proteksi generator atau breaker. Proteksi dan interlock eksternal tetap harus dirancang serta diuji secara terpisah. [S4]</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<ul>
<li><em>V<sub>g</sub></em>: tegangan generator masuk; <em>V<sub>b</sub></em>: tegangan bus. Nilai harus dibandingkan pada basis pengukuran yang sama.</li>
<li><em>f<sub>g</sub></em> dan <em>f<sub>b</sub></em>: frekuensi generator dan bus; <em>Δf = f<sub>g</sub> − f<sub>b</sub></em>.</li>
<li><em>Δφ</em>: sudut fase generator terhadap bus, menurut konvensi tanda dan fase acuan perangkat.</li>
<li><em>Sync-check</em>: fungsi pemeriksaan independen atau eksternal yang mengizinkan penutupan hanya saat syarat sinkronisasi dan interlock terkait terpenuhi.</li>
</ul>

<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Pastikan rasio transformator tegangan, urutan fase, tegangan nominal, frekuensi nominal, dan konfigurasi masukan sesuai gambar rangkaian serta manual perangkat.</li>
<li>Ukur <em>V<sub>g</sub></em>, <em>V<sub>b</sub></em>, <em>f<sub>g</sub></em>, <em>f<sub>b</sub></em>, dan <em>Δφ</em>. Perangkat dapat menghitung beda tegangan relatif sebagai <em>ΔV% = 100 × (V<sub>g</sub> − V<sub>b</sub>) / V<sub>b</sub></em>.</li>
<li>Berikan koreksi ke governor dan AVR melalui keluaran yang disetujui pabrikan. Jangan mengaktifkan keluaran penutupan sebelum syarat izin dan interlock terpenuhi.</li>
<li>Gunakan sync-check sebagai lapisan verifikasi penutupan bila diwajibkan rancangan. Catat masukan, keluaran bias, status izin, dan hasil uji breaker.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Bus dan generator sama-sama memiliki tegangan nominal 11.000 V. Saat pengukuran menunjukkan 11.000 V pada bus dan 10.890 V pada generator, maka <em>ΔV% = 100 × (10.890 − 11.000) / 11.000 = −1%</em>. Tanda negatif menunjukkan tegangan generator 1% di bawah tegangan bus. Angka ini hanya contoh pengukuran; kelayakannya sebagai batas izin harus ditetapkan oleh spesifikasi proyek.</p>
<p><strong>Latihan:</strong> Tuliskan empat besaran listrik yang perlu diperiksa sebelum perintah penutupan, lalu jelaskan mengapa pemeriksaan urutan fase tidak dapat digantikan oleh pemeriksaan beda frekuensi.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak merancang rangkaian proteksi lengkap, pemilihan rating breaker, atau pengendalian operasi sistem di luar sinkronisasi. Pembahasan dibatasi pada penyelarasan tegangan, frekuensi, fase, urutan fase, dan izin penutupan.</p>

<h4>Keterkaitan</h4>
<p>Arsitektur ini menjadi dasar untuk memahami kendali PID dan antarmuka bias pada Subbab B, serta kompensasi waktu breaker pada Subbab C. Lampu sinkronisasi dan pemeriksaan P.T. dapat digunakan sebagai sarana verifikasi lapangan sesuai prosedur keselamatan.</p>

<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap indikasi frekuensi cocok sudah cukup untuk menutup breaker tanpa memeriksa sudut fase dan urutan fase.</li>
<li>Menggunakan nilai pengukuran dari rasio P.T. yang keliru atau membandingkan besaran pada basis tegangan berbeda.</li>
<li>Menganggap keluaran automatic synchronizer sebagai pengganti sync-check, interlock, atau proteksi.</li>
</ul>
</details>

<details>
<summary><h3>B. Kendali PID dan antarmuka speed bias serta voltage bias</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: koreksi kecepatan dan tegangan melalui keluaran kendali yang kompatibel dengan governor serta AVR.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan cara pengendali mengubah kesalahan frekuensi dan tegangan menjadi sinyal bias, termasuk batas, arah aksi, dan pemeriksaan antarmuka.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pengendali dapat memakai aksi proporsional, integral, dan derivatif untuk mengurangi kesalahan ukur; struktur dan parameter aktual bergantung pada perangkat serta dinamika prime mover. [S1]</li>
<li>Speed bias mengubah referensi governor agar frekuensi generator mendekati frekuensi bus. Bentuk antarmuka dapat berupa tegangan analog, misalnya rentang ±10 V jika memang didukung, atau PWM dengan skala dan isolasi yang ditentukan pabrikan. [S2]</li>
<li>Voltage bias mengubah referensi AVR untuk mengurangi selisih tegangan generator dan bus. Rentang sinyal, polaritas, impedansi, serta perilaku saat kabel putus harus diverifikasi. [S3]</li>
<li>Uji komisioning perlu memastikan bahwa tanda aksi benar: perintah koreksi menaikkan atau menurunkan frekuensi maupun tegangan sesuai kebutuhan, tanpa osilasi atau saturasi berkepanjangan. [S4]</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<ul>
<li><em>e(t)</em>: kesalahan kendali; misalnya <em>e<sub>f</sub> = f<sub>b</sub> − f<sub>g</sub></em> untuk kesalahan frekuensi menurut konvensi contoh ini.</li>
<li><em>u(t)</em>: keluaran kendali; dapat berupa speed bias atau voltage bias setelah skala dan pembatasan.</li>
<li><em>K<sub>p</sub></em>, <em>K<sub>i</sub></em>, dan <em>K<sub>d</sub></em>: gain proporsional, integral, dan derivatif. Satuannya bergantung pada besaran masukan dan keluaran.</li>
<li><em>Anti-windup</em>: metode untuk membatasi penumpukan aksi integral ketika keluaran mencapai batas.</li>
</ul>

<h4>Rumus &amp; prosedur</h4>
<p>Bentuk PID ideal dapat ditulis sebagai <em>u(t) = K<sub>p</sub>e(t) + K<sub>i</sub>∫e(t)dt + K<sub>d</sub>de(t)/dt</em>. Rumus tersebut menggambarkan struktur kendali, bukan nilai penyetelan universal.</p>
<ol>
<li>Konfirmasikan jenis masukan kendali governor dan AVR, rentang sinyal, impedansi, isolasi, polaritas, serta kondisi aman saat sinyal hilang.</li>
<li>Uji arah aksi dengan prosedur terkendali: perintah speed bias harus menghasilkan respons frekuensi yang diharapkan; voltage bias harus menghasilkan respons tegangan yang diharapkan.</li>
<li>Atur gain berdasarkan respons mesin dan rekomendasi pabrikan. Gunakan pembatas keluaran dan anti-windup bila tersedia.</li>
<li>Validasi pada beberapa kondisi operasi yang disetujui, lalu rekam respons, overshoot, waktu stabil, dan status saturasi.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika sistem memakai masukan speed bias −10 V hingga +10 V yang diskalakan linier menjadi −1 Hz hingga +1 Hz, maka bias +2,0 V setara dengan koreksi referensi +0,20 Hz. Perhitungan: 2,0 V ÷ 10 V × 1 Hz = 0,20 Hz. Skala ini adalah asumsi contoh, bukan standar antarmuka universal.</p>
<p><strong>Latihan:</strong> Pada antarmuka yang sama, hitung koreksi referensi untuk bias −3,5 V dan jelaskan dua pemeriksaan yang perlu dilakukan sebelum menghubungkan sinyal ke governor.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan gain PID, skala sinyal, atau jenis keluaran yang berlaku untuk semua perangkat. PWM tidak boleh langsung dianggap setara dengan ±10 V; konversi, frekuensi PWM, isolasi, dan skala harus mengikuti dokumentasi pabrikan.</p>

<h4>Keterkaitan</h4>
<p>Speed bias dan voltage bias menyediakan koreksi yang dipantau automatic synchronizer. Setelah keadaan mendekati cocok, prediksi waktu penutupan breaker pada Subbab C menentukan saat perintah penutupan diberikan.</p>

<h4>Kesalahan umum</h4>
<ul>
<li>Membalik polaritas sehingga koreksi justru memperbesar kesalahan.</li>
<li>Menghubungkan keluaran analog ke masukan PWM, atau sebaliknya, tanpa antarmuka konversi yang disetujui.</li>
<li>Menyetel PID terlalu agresif hingga frekuensi atau tegangan berosilasi di sekitar nilai sasaran.</li>
<li>Mengabaikan batas keluaran, kondisi kabel putus, isolasi, dan penumpukan integral.</li>
</ul>
</details>

<details>
<summary><h3>C. Prediksi sudut fase dan kompensasi waktu tutup breaker</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: memperkirakan perubahan sudut selama jeda antara perintah penutupan dan sentuhan kontak breaker.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan alasan automatic synchronizer perlu mengompensasi waktu mekanis breaker agar kontak utama bertemu pada sudut fase yang masih berada dalam batas yang disetujui.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Ketika frekuensi generator berbeda sedikit dari bus, sudut fase berubah terhadap waktu; laju perubahannya terkait dengan beda frekuensi. [S1]</li>
<li>Waktu dari keluaran perintah sampai kontak breaker menutup disebut waktu tutup breaker, <em>t<sub>cb</sub></em>. Nilai ukur dan variasinya perlu diperoleh dari data pabrikan atau uji breaker. [S2]</li>
<li>Perangkat dapat mengeluarkan perintah sebelum sudut fase mencapai sasaran penutupan, dengan memperhitungkan beda frekuensi dan <em>t<sub>cb</sub></em>. [S3]</li>
<li>Waktu breaker, toleransi, variasi mekanis, dan kriteria sudut akhir harus ditinjau dalam commissioning serta pemeliharaan. [S4]</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<ul>
<li><em>t<sub>cb</sub></em>: waktu antara perintah penutupan dan kontak breaker menutup, dalam sekon.</li>
<li><em>Δf</em>: frekuensi generator dikurangi frekuensi bus, dalam hertz.</li>
<li><em>Δφ</em>: sudut fase generator relatif terhadap bus, dalam derajat.</li>
<li><em>Δφ<sub>cb</sub></em>: perubahan sudut yang diperkirakan selama waktu tutup breaker.</li>
</ul>

<h4>Rumus &amp; prosedur</h4>
<p>Dengan beda frekuensi yang dianggap konstan selama interval pendek, perubahan sudut diperkirakan menggunakan <em>Δφ<sub>cb</sub> = 360° × Δf × t<sub>cb</sub></em>. Tanda perubahan mengikuti konvensi tanda <em>Δf</em> dan definisi sudut pada perangkat.</p>
<ol>
<li>Ukur atau konfirmasikan <em>t<sub>cb</sub></em> untuk breaker dan rangkaian trip-close yang digunakan.</li>
<li>Pastikan pengaturan waktu pada synchronizer sesuai jalur keluaran aktual, termasuk relai perantara bila ada.</li>
<li>Periksa arah putaran sudut dari tanda beda frekuensi. Validasi prediksi dengan pencatatan sudut saat perintah dan saat kontak menutup, menggunakan metode uji yang disetujui.</li>
<li>Tinjau ulang kompensasi bila breaker, koil, rangkaian kendali, atau kondisi mekanis berubah.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk beda frekuensi <em>Δf = +0,10 Hz</em> dan waktu tutup <em>t<sub>cb</sub> = 0,080 s</em>, perubahan sudut yang diperkirakan adalah <em>360° × 0,10 × 0,080 = 2,88°</em>. Dengan konvensi tanda tersebut, sudut bertambah 2,88° selama waktu tutup.</p>
<p><strong>Latihan:</strong> Hitung perubahan sudut selama waktu tutup 0,120 s bila beda frekuensi −0,05 Hz. Nyatakan juga arah perubahan menurut konvensi rumus.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan ini mengasumsikan beda frekuensi konstan selama interval pendek dan tidak mencakup model rinci mekanisme breaker. Nilai batas sudut, beda frekuensi, serta metode pengukuran harus ditentukan oleh rancangan sistem dan dokumentasi peralatan.</p>

<h4>Keterkaitan</h4>
<p>Kompensasi <em>t<sub>cb</sub></em> memakai hasil pengukuran beda frekuensi dan sudut dari arsitektur Subbab A, serta bergantung pada respons kendali bias Subbab B. Status dan waktu operasi breaker dapat dicatat melalui sistem pemantauan pada Subbab E.</p>

<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap perintah penutupan dan sentuhan kontak terjadi pada saat yang sama.</li>
<li>Memasukkan waktu operasi dalam milisekon seolah-olah nilainya sekon, sehingga prediksi sudut menjadi keliru.</li>
<li>Mengabaikan tanda beda frekuensi atau menggunakan polaritas sudut yang tidak sesuai konfigurasi perangkat.</li>
<li>Menggunakan waktu tutup dari breaker lain atau data yang tidak lagi mewakili kondisi peralatan.</li>
</ul>
</details>

<details>
<summary><h3>D. Batas izin, sync timeout, dan respons kegagalan sinkronisasi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: penghentian upaya otomatis yang tidak berhasil, pencatatan sebab, dan pencegahan perintah penutupan yang tidak memenuhi syarat.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menetapkan pemahaman tentang batas izin sinkronisasi dan fungsi sync timeout agar upaya penyelarasan yang berlangsung terlalu lama berakhir dalam kondisi aman dan dapat ditindaklanjuti.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Batas izin dapat mencakup selisih tegangan, beda frekuensi, sudut fase, urutan fase, status tegangan, dan kondisi interlock. Nilainya perlu ditetapkan berdasarkan studi dan spesifikasi peralatan. [S1]</li>
<li>Sync timeout membatasi durasi satu upaya sinkronisasi. Saat waktu habis tanpa terpenuhinya syarat, perangkat seharusnya membatalkan upaya dan memberi alarm atau status gagal sesuai rancangan. [S2]</li>
<li>Logika kegagalan perlu membedakan kondisi seperti pengukuran tidak valid, urutan fase salah, keluaran bias mencapai batas, breaker tidak merespons, atau syarat sinkronisasi belum terpenuhi. [S3]</li>
<li>Proteksi seperti reverse power relay merupakan fungsi terpisah yang menangani kondisi operasi tertentu; fungsi tersebut tidak menggantikan izin sinkronisasi maupun sync timeout. [S5]</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<ul>
<li><em>T<sub>sync</sub></em>: batas durasi satu upaya sinkronisasi sebelum perangkat menyatakan timeout.</li>
<li><em>Sync timeout</em>: status kegagalan karena syarat sinkronisasi tidak terpenuhi sebelum <em>T<sub>sync</sub></em> berakhir.</li>
<li><em>Permissive</em>: kondisi logika yang mengizinkan tahap berikutnya, misalnya perintah penutupan breaker.</li>
<li><em>Fail-safe</em>: respons rancangan yang mencegah keluaran penutupan saat kondisi masukan atau status perangkat tidak dapat dipercaya.</li>
</ul>

<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Tetapkan batas tegangan, frekuensi, dan sudut fase beserta sumber persetujuan teknisnya; jangan menyalin setelan contoh tanpa validasi proyek.</li>
<li>Tetapkan <em>T<sub>sync</sub></em> sesuai urutan kendali, respons governor dan AVR, serta batas operasi yang disetujui. Pastikan timer kembali ke kondisi awal hanya melalui logika yang jelas.</li>
<li>Jika timeout terjadi, batalkan urutan otomatis, blokir perintah penutupan, tampilkan kode sebab, dan simpan waktu kejadian serta nilai pengukuran terakhir.</li>
<li>Sebelum mencoba kembali, operator atau prosedur otomatis yang disetujui harus memverifikasi penyebab kegagalan dan memastikan kondisi aman.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika timer disetel 30 s dan urutan sinkronisasi dimulai pada pukul 10.15.00, timeout terjadi pada pukul 10.15.30 apabila syarat izin belum terpenuhi. Selisih waktu adalah 30 s. Nilai ini hanya ilustrasi fungsi timer, bukan rekomendasi setelan.</p>
<p><strong>Latihan:</strong> Buat daftar tiga status atau pengukuran yang perlu direkam saat timeout untuk membantu teknisi membedakan gangguan pengukuran dari respons governor yang tidak memadai.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas logika upaya sinkronisasi dan penanganan timeout, bukan perancangan proteksi lengkap atau penetapan setelan universal. Tidak membahas islanding.</p>

<h4>Keterkaitan</h4>
<p>Timeout memakai status pengukuran dan keluaran bias dari Subbab A dan B, serta umpan balik waktu breaker dari Subbab C. Status alarm dan sebab kegagalan dapat diteruskan ke SCADA sebagaimana dibahas pada Subbab E.</p>

<h4>Kesalahan umum</h4>
<ul>
<li>Membiarkan perintah penutupan tetap aktif setelah timeout.</li>
<li>Menghapus alarm tanpa mencatat penyebab atau memeriksa kualitas pengukuran.</li>
<li>Mengatur timeout terlalu singkat sehingga urutan normal tidak selesai, atau terlalu panjang tanpa justifikasi teknis.</li>
<li>Menganggap relay reverse power dapat mencegah penutupan yang tidak sinkron.</li>
</ul>
</details>

<details>
<summary><h3>E. Integrasi SCADA/Modbus, pemantauan, dan pengujian fungsi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: pemetaan data, kualitas komunikasi, otorisasi perintah, dan pembuktian fungsi sinkronisasi melalui pengujian terencana.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan bagaimana data dan status automatic synchronizer dapat dipantau melalui SCADA/Modbus, serta bagaimana memastikan komunikasi tidak melemahkan interlock dan keselamatan kendali.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan register dapat mencakup tegangan, frekuensi, beda frekuensi, sudut fase, status permissive, status breaker, keluaran bias, alarm, dan sync timeout. Alamat serta skala register bergantung pada pabrikan. [S2]</li>
<li>Dokumentasikan jenis register, urutan byte, faktor skala, satuan, nilai invalid, hak akses, dan perilaku saat komunikasi terputus. [S3]</li>
<li>Perintah jarak jauh harus dibatasi oleh otorisasi, interlock lokal, pemeriksaan status, dan kebijakan operasi. Kehilangan komunikasi tidak boleh menghasilkan perintah penutupan yang tidak disengaja. [S4]</li>
<li>Gunakan pencatatan kejadian untuk meninjau urutan pengukuran, koreksi bias, izin, perintah, umpan balik breaker, dan alarm kegagalan. [S5]</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<ul>
<li><em>SCADA</em>: sistem supervisi, akuisisi data, dan kendali jarak jauh.</li>
<li><em>Modbus</em>: protokol komunikasi industri; perangkat dapat memakai Modbus RTU atau Modbus TCP sesuai konfigurasi.</li>
<li><em>Register</em>: lokasi data yang dibaca atau ditulis menurut peta komunikasi perangkat.</li>
<li><em>Quality flag</em>: penanda apakah data valid, kedaluwarsa, atau tidak tersedia.</li>
</ul>

<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Ambil peta register resmi dan cocokkan alamat, format data, satuan, skala, tanda, dan hak baca-tulis dengan konfigurasi SCADA.</li>
<li>Uji pembacaan data dengan membandingkan nilai SCADA terhadap tampilan lokal alat pada kondisi yang sama.</li>
<li>Uji status komunikasi terputus dan pemulihannya. Pastikan quality flag berubah sesuai rancangan dan perintah kendali tidak dijalankan hanya berdasarkan data kedaluwarsa.</li>
<li>Validasi perintah jarak jauh menggunakan prosedur uji yang disetujui, interlock aktif, dan koordinasi operator. Catat waktu, pengguna, perintah, hasil, serta alarm.</li>
<li>Uji urutan sinkronisasi melalui simulasi atau metode commissioning yang disetujui sebelum pengoperasian normal; pastikan jalur proteksi dan interlock tetap berfungsi.</li>
</ol>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah register menyimpan frekuensi dalam satuan 0,01 Hz. Nilai mentah 5.000 berarti 5.000 × 0,01 Hz = 50,00 Hz. Jika peta register menyatakan nilai mentah 5.001, maka tampilan yang benar adalah 50,01 Hz.</p>
<p><strong>Latihan:</strong> Peta register menetapkan skala 0,1 V dan nilai mentah tegangan 3.987. Hitung nilai tegangan yang ditampilkan, lalu sebutkan dua pemeriksaan yang diperlukan sebelum menyatakan pembacaan itu valid.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan peta register, alamat, atau kebijakan kendali jarak jauh yang berlaku untuk semua perangkat. Pengukuran dan operasi tetap harus mengikuti diagram proyek, dokumentasi pabrikan, kebijakan keamanan sistem, dan prosedur keselamatan.</p>

<h4>Keterkaitan</h4>
<p>SCADA menyajikan hasil arsitektur dan kendali pada Subbab A dan B, termasuk kompensasi breaker pada Subbab C serta alarm timeout pada Subbab D. Tren data dapat membantu evaluasi load sharing MW dan MVAR setelah generator tersinkronisasi, tetapi fungsi tersebut berada di luar urutan sinkronisasi otomatis yang dibahas di sini.</p>

<h4>Kesalahan umum</h4>
<ul>
<li>Mengasumsikan skala register, urutan byte, atau alamat sama pada semua perangkat Modbus.</li>
<li>Mengabaikan quality flag dan memakai data yang kedaluwarsa untuk keputusan kendali.</li>
<li>Mengizinkan perintah penutupan jarak jauh melewati interlock lokal atau prosedur otorisasi.</li>
<li>Menguji komunikasi tanpa memeriksa bahwa kehilangan komunikasi menghasilkan kondisi keluaran yang aman.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 11: Karakteristik Bus Tak Terhingga (Infinite Bus) vs Jaringan Terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan bus tak terhingga dan jaringan terbatas dalam konteks sinkronisasi, perubahan beban aktif dan reaktif, serta kestabilan tegangan. Pembahasan dibatasi pada operasi generator sinkron paralel; islanding tidak dibahas.</p>

<details><summary><h3>A. Definisi dan Asumsi Bus Tak Terhingga</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada arti tegangan dan frekuensi tetap sebagai model acuan jaringan besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kondisi yang membuat tegangan dan frekuensi bus dianggap tetap ketika generator tersambung paralel.</p>
<h4>Poin bahasan</h4>
<p>Bus tak terhingga adalah model jaringan dengan kapasitas dan inersia efektif yang begitu besar dibanding generator yang dikaji sehingga perubahan keluaran generator tidak mengubah tegangan, frekuensi, atau sudut fase bus secara berarti. Istilah “tak terhingga” merupakan pendekatan analisis, bukan klaim bahwa jaringan benar-benar tak terbatas. Sebelum pemutus ditutup, tegangan, frekuensi, urutan fase, dan sudut fase generator harus sesuai dengan bus. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>V<sub>b</sub> adalah magnitudo tegangan bus; f<sub>b</sub> adalah frekuensi bus; θ<sub>b</sub> adalah sudut fase bus. Pada model ideal, ketiganya tetap selama gangguan atau perubahan beban yang dikaji tidak mengubah kondisi jaringan secara berarti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model ideal: V<sub>b</sub> = konstan dan f<sub>b</sub> = konstan. Kecepatan sinkron terkait dengan frekuensi melalui n<sub>s</sub> = 120f/P, dengan n<sub>s</sub> dalam putaran per menit dan P jumlah kutub. Dalam praktik, ukur tegangan, frekuensi, urutan fase, dan beda sudut sebelum sinkronisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator enam kutub pada sistem 60 Hz memiliki kecepatan sinkron n<sub>s</sub> = 120 × 60 ÷ 6 = 1.200 putaran per menit. Dalam model bus tak terhingga, perubahan beban satu generator tidak mengubah frekuensi bus 60 Hz secara berarti. Latihan: hitung kecepatan sinkron mesin enam kutub pada frekuensi bus 50 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Model ini tidak memprediksi perubahan frekuensi atau tegangan yang besar pada jaringan lemah. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Asumsi bus tak terhingga menjadi acuan untuk membandingkan respons generator dan jaringan terbatas pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tegangan dan frekuensi bus selalu benar-benar konstan pada setiap jaringan nyata, termasuk jaringan kecil atau jaringan dengan kapasitas gangguan rendah.</p>
</details>

<details><summary><h3>B. Diagram Fasor Generator terhadap Grid</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada hubungan fasor tegangan generator, arus, dan bus setelah sinkronisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membaca diagram fasor sederhana untuk menghubungkan eksitasi, faktor daya, daya aktif, dan daya reaktif.</p>
<h4>Poin bahasan</h4>
<p>Setelah sinkronisasi, tegangan terminal generator sefrekuensi dengan bus dan berputar dengan kecepatan sudut yang sama. Untuk model generator silindris dengan tahanan jangkar diabaikan, hubungan fasornya dapat ditulis E = V + jX<sub>s</sub>I. Perubahan eksitasi mengubah hubungan fasor dan pertukaran daya reaktif; perubahan daya mekanis mengubah sudut daya serta pertukaran daya aktif. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>E adalah tegangan internal generator per fase; V adalah tegangan terminal per fase; I adalah arus stator; X<sub>s</sub> adalah reaktansi sinkron; δ adalah sudut antara E dan V. Simbol j menyatakan rotasi fasor 90 derajat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan model sederhana dan sudut δ, daya aktif tiga fase diperkirakan P = 3VE sin δ ÷ X<sub>s</sub>. Daya reaktif bergantung pada magnitudo E dan V serta konvensi tanda arus. Gunakan tegangan per fase dan satuan konsisten; rumus ini mengabaikan tahanan stator dan rugi-rugi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: V = 230 V per fase, E = 250 V per fase, X<sub>s</sub> = 1 Ω, dan δ = 30°. Maka P = 3 × 230 × 250 × sin 30° ÷ 1 = 86.250 W, atau 86,25 kW. Latihan: hitung P untuk V = 230 V, E = 250 V, X<sub>s</sub> = 1 Ω, dan δ = 20°.</p>
<h4>Batas Cakupan</h4>
<p>Diagram dan rumus merupakan pendekatan keadaan tunak generator sinkron. Pembahasan tidak mencakup pemodelan transien terperinci.</p>
<h4>Keterkaitan</h4>
<p>Konsep fasor membantu menjelaskan pembagian MW dan MVAR serta respons AVR pada subbab D dan E.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur tegangan saluran dengan tegangan per fase dalam rumus tiga fase, atau menganggap perubahan eksitasi sebagai pengatur utama daya aktif.</p>
</details>

<details><summary><h3>C. Kurva Rumah Beban Aktif dan Reaktif</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pembacaan kurva P–Q untuk melihat pembagian MW dan MVAR antargenerator paralel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kurva rumah sebagai gambaran hubungan titik operasi generator dengan batas daya aktif dan reaktifnya.</p>
<h4>Poin bahasan</h4>
<p>Kurva P–Q menempatkan daya aktif P pada sumbu mendatar dan daya reaktif Q pada sumbu tegak. Batas operasi dapat berasal dari arus stator, arus medan, pemanasan, daya penggerak mula, dan batas kestabilan. Pada generator paralel, pembagian MW terutama dipengaruhi setelan governor atau daya mekanis, sedangkan pembagian MVAR dipengaruhi eksitasi dan karakteristik pengaturan tegangan. Kurva rumah membantu memeriksa titik operasi, tetapi tidak menggantikan data pabrikan. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>P adalah daya aktif dalam kW atau MW; Q adalah daya reaktif dalam kvar atau Mvar; S adalah daya semu dalam kVA atau MVA; faktor daya pf = P ÷ S. Dengan konvensi beban induktif, Q positif menyatakan penyerapan daya reaktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>S = √(P² + Q²). Untuk faktor daya pf, P = S × pf dan besar Q = S × √(1 − pf²). Tandai titik operasi pada diagram P–Q, lalu bandingkan dengan batas kemampuan generator yang diberikan pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator beroperasi pada P = 800 kW dan pf = 0,8 lagging. S = 800 ÷ 0,8 = 1.000 kVA; Q = √(1.000² − 800²) = 600 kvar. Latihan: hitung S dan Q untuk P = 600 kW pada pf = 0,8 lagging.</p>
<h4>Batas Cakupan</h4>
<p>Nilai batas kemampuan aktual harus diambil dari kurva pabrikan dan kondisi pendinginan mesin. Bab ini tidak menetapkan kurva kemampuan universal.</p>
<h4>Keterkaitan</h4>
<p>Kurva P–Q menghubungkan pengaturan governor dan AVR dengan kapasitas operasi serta pembagian beban di antara generator.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kW dengan kVA, mengabaikan tanda lagging atau leading pada Q, atau menggunakan titik operasi di luar batas pabrikan.</p>
</details>

<details><summary><h3>D. Respons Governor pada Grid Besar dan Jaringan Terbatas</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada perubahan daya aktif dan frekuensi saat setelan governor berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan dampak perubahan daya mekanis pada generator yang tersambung ke grid besar dan jaringan terbatas.</p>
<h4>Poin bahasan</h4>
<p>Pada grid besar yang dimodelkan sebagai bus tak terhingga, kenaikan masukan mekanis governor terutama menaikkan daya aktif yang disalurkan generator; frekuensi grid berubah sangat kecil. Pada jaringan terbatas, perubahan daya mekanis dapat mengubah frekuensi sistem secara nyata karena kapasitas pembangkit dan inersia total terbatas. Governor dengan droop membantu membagi perubahan MW antarmesin; karakteristik dan setelan unit harus dikoordinasikan. [S1] [S2] [S3] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>ΔP<sub>m</sub> adalah perubahan daya mekanis; ΔP<sub>e</sub> adalah perubahan daya listrik; Δf adalah perubahan frekuensi. Droop menyatakan perubahan frekuensi relatif terhadap perubahan keluaran daya dalam wilayah kendali governor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam pendekatan keadaan tunak, keseimbangan daya aktif memerlukan jumlah daya mekanis efektif setara dengan daya listrik dan rugi-rugi. Droop dapat ditulis R = (Δf/f<sub>nom</sub>) ÷ (ΔP/P<sub>nom</sub>) dengan tanda dan skala mengikuti konvensi pabrikan. Periksa batas daya, respons governor, dan pembagian MW setelah perubahan setelan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: unit 1.000 kW dengan droop 4% mengalami kenaikan keluaran 50% dari daya nominal. Perubahan frekuensi statik yang terkait droop adalah 0,04 × 0,50 × 50 Hz = 1 Hz; arah perubahan bergantung pada konvensi dan respons kendali. Latihan: untuk unit 800 kW dengan droop 5%, hitung besar perubahan frekuensi statik pada perubahan keluaran 25% dari nominal pada sistem 50 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Contoh droop menjelaskan kemiringan karakteristik statik, bukan hasil simulasi dinamis atau setelan yang direkomendasikan. Islanding tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan respons ini menjadi dasar memahami mengapa perubahan governor lebih nyata pada jaringan kecil daripada pada grid besar.</p>
<h4>Kesalahan umum</h4>
<p>Mengharapkan governor satu generator menaikkan frekuensi grid besar secara berarti, atau mengabaikan pembagian MW dengan generator paralel lain.</p>
</details>

<details><summary><h3>E. Respons AVR dan Pembagian MVAR</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada eksitasi generator, tegangan terminal, dan pertukaran daya reaktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan dampak perubahan AVR pada grid besar dari dampaknya pada jaringan terbatas.</p>
<h4>Poin bahasan</h4>
<p>Pada grid besar yang tegar, tegangan bus berubah kecil ketika eksitasi satu generator berubah; perubahan eksitasi terutama memengaruhi pertukaran MVAR generator dengan grid. Pada jaringan terbatas, perubahan eksitasi dapat mengubah tegangan bus secara lebih nyata karena kemampuan sumber dan kekuatan jaringan lebih kecil. Pengaturan droop tegangan atau kompensasi arus silang dapat membantu pembagian MVAR antargenerator paralel. [S1] [S2] [S3] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>AVR adalah pengatur tegangan otomatis yang mengendalikan arus medan. MVAR menyatakan daya reaktif. Tegangan bus adalah tegangan bersama pada titik sambung generator dan beban.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sistem tiga fase seimbang, S = √3 V<sub>L</sub>I<sub>L</sub> dan Q = √(S² − P²), dengan V<sub>L</sub> dan I<sub>L</sub> sebagai nilai saluran. Sesudah perubahan setelan AVR, pantau tegangan terminal, arus stator, faktor daya, dan pembagian MVAR; pastikan semuanya tetap dalam batas peralatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator tiga fase pada 400 V saluran dan 100 A memiliki S = √3 × 400 × 100 = 69.282 VA atau sekitar 69,3 kVA. Jika P = 55,4 kW, maka Q = √(69,282² − 55,4²) ≈ 41,6 kvar. Latihan: hitung Q untuk S = 100 kVA dan P = 80 kW.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan mengasumsikan sistem seimbang dan mengabaikan harmonisa serta rugi-rugi. Batas tegangan dan arus harus mengacu pada data peralatan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi pembahasan governor: governor dominan dalam pengaturan MW, sedangkan AVR dominan dalam pengaturan eksitasi dan pembagian MVAR.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap AVR generator pada grid besar dapat mengatur tegangan seluruh grid secara bebas, atau menaikkan eksitasi tanpa memeriksa arus medan dan batas kemampuan generator.</p>
</details>

<details><summary><h3>F. Kestabilan Tegangan Bus dan Pemeriksaan Operasi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada faktor yang menjaga tegangan bus tetap dalam batas operasi saat generator paralel berbagi beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum pemeriksaan tegangan bus dan membedakan ketegaran bus tak terhingga dari kerentanan jaringan terbatas.</p>
<h4>Poin bahasan</h4>
<p>Kestabilan tegangan berkaitan dengan kemampuan sistem mempertahankan tegangan dalam batas yang dapat diterima ketika beban atau kondisi operasi berubah. Grid besar dapat tampak tegar terhadap perubahan satu generator, tetapi tegangan tetap dipengaruhi gangguan, aliran daya reaktif, dan kondisi jaringan. Jaringan terbatas lebih sensitif terhadap perubahan beban MVAR, impedansi, serta kemampuan eksitasi. Pemeriksaan operasi meliputi pengukuran tegangan dan frekuensi, pembagian MW dan MVAR, serta kepatuhan terhadap batas generator dan proteksi. [S1] [S2] [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Kestabilan tegangan adalah kemampuan sistem mempertahankan tegangan bus pada rentang operasi yang ditetapkan. ΔV menyatakan perubahan tegangan; Q adalah daya reaktif; Z<sub>th</sub> adalah impedansi ekuivalen jaringan yang dilihat dari bus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk perubahan kecil pada jaringan sederhana, perubahan tegangan dipengaruhi oleh impedansi jaringan dan komponen daya reaktif beban. Pendekatan ΔV ≈ Z<sub>th</sub>ΔI hanya berlaku sebagai hubungan fasor dan tidak menggantikan analisis sistem tenaga. Prosedur: verifikasi kondisi sinkron, tutup pemutus sesuai prosedur, pantau V, f, MW, MVAR, arus, dan faktor daya, lalu pastikan nilai tetap dalam batas yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tegangan bus nominal 400 V dengan batas operasi ilustratif ±5% memiliki rentang 380–420 V, sebab 400 × 0,95 = 380 V dan 400 × 1,05 = 420 V. Batas nyata harus mengikuti standar dan spesifikasi instalasi. Latihan: tentukan rentang ilustratif ±5% untuk bus nominal 11 kV.</p>
<h4>Batas Cakupan</h4>
<p>Rentang contoh bukan persyaratan universal. Bab ini tidak membahas islanding, studi aliran daya lengkap, atau koordinasi proteksi secara terperinci.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan asumsi bus tak terhingga, fasor, kurva P–Q, respons governor, dan respons AVR menjadi daftar pemeriksaan operasi paralel.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tegangan bus yang tampak stabil membuktikan semua parameter generator aman, atau mengabaikan arus, faktor daya, pembagian MVAR, dan batas proteksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Mekanisme Berbagi Daya Aktif (MW) dan Pengaturan Governor Droop</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan frekuensi dan daya aktif pada governor droop, pengaruh perubahan set-point, pembagian MW antarunit, serta kestabilan respons mekanis. Pembahasan terbatas pada operasi paralel generator sinkron dan tidak mencakup islanding.</p>

<details><summary><h3>A. Karakteristik Droop Frekuensi–Daya Aktif</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: membaca kemiringan karakteristik droop dan membedakan frekuensi tanpa beban dari frekuensi saat daya aktif meningkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan penurunan frekuensi acuan governor terhadap kenaikan daya aktif serta mengenali parameter yang membentuk karakteristik droop.</p>
<h4>Poin bahasan</h4>
<p>Karakteristik droop linear dapat ditulis f = f_nl − s_P·P. Di sini, f_nl adalah frekuensi acuan tanpa beban, P adalah daya aktif keluaran, dan s_P adalah kemiringan droop dalam satuan frekuensi per daya. Ketika P bertambah, frekuensi acuan governor menurun menurut kemiringan tersebut. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p>f adalah frekuensi acuan governor dalam hertz; f_nl adalah frekuensi acuan tanpa beban dalam hertz; P adalah daya aktif dalam megawatt; dan s_P adalah kemiringan karakteristik dalam hertz per megawatt. Tanda minus menunjukkan arah penurunan frekuensi acuan saat daya meningkat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan f = f_nl − s_P·P. Untuk dua titik operasi, s_P = (f_1 − f_2)/(P_2 − P_1), dengan P_2 lebih besar dari P_1 sehingga s_P bernilai positif. Pastikan satuan daya dan frekuensi konsisten sebelum menghitung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Generator memiliki f_nl = 50,0 Hz dan s_P = 0,40 Hz/MW. Pada P = 3,0 MW, frekuensi acuannya adalah 50,0 − (0,40 × 3,0) = 48,8 Hz. Nilai ini adalah frekuensi acuan karakteristik droop, bukan pernyataan bahwa bus paralel akan beroperasi pada frekuensi tersebut saat terhubung ke sistem yang kaku.</p>
<p>Latihan: Sebuah unit memiliki f_nl = 50,0 Hz dan s_P = 0,30 Hz/MW. Hitung frekuensi acuannya pada keluaran 4,0 MW.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas karakteristik governor untuk pembagian daya aktif. Pengaturan tegangan dan daya reaktif, sinkronisasi, serta proteksi dibahas sebagai topik terpisah; islanding tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Karakteristik ini menjadi dasar untuk memahami persen droop, pergeseran set-point governor, dan pembagian beban antarunit yang bekerja paralel.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan f_nl dengan frekuensi bus saat unit sedang berbagi beban, atau mengabaikan satuan s_P saat memasukkan daya dalam MW.</p>
</details>

<details><summary><h3>B. Persen Droop dan Penetapan Kemiringan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: menghubungkan persen droop dengan perubahan frekuensi dari kondisi tanpa beban ke beban penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung persen droop dan menafsirkan rentang pengaturan 3%–5% dalam konteks frekuensi nominal dan kapasitas unit.</p>
<h4>Poin bahasan</h4>
<p>Persen droop menyatakan perubahan frekuensi antara kondisi tanpa beban dan beban penuh sebagai persentase frekuensi nominal. Rentang 3%–5% dapat digunakan sebagai rentang pengaturan droop yang lazim pada pembahasan pembagian beban, tetapi nilai yang dipakai harus mengikuti spesifikasi governor dan persyaratan sistem. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>R_d adalah persen droop; f_n adalah frekuensi nominal; Δf_FL adalah selisih frekuensi acuan antara tanpa beban dan beban penuh; dan P_r adalah daya aktif nominal unit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>R_d = (Δf_FL/f_n) × 100%. Untuk karakteristik linear yang memakai rentang daya dari nol sampai P_r, s_P = Δf_FL/P_r. Prosedurnya: tentukan f_n, tentukan Δf_FL dari setelan atau data pabrikan, hitung R_d, lalu hitung s_P dengan kapasitas daya yang sama basisnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Unit 50 Hz dengan droop 4% memiliki Δf_FL = 0,04 × 50 = 2 Hz. Jika daya nominalnya 5 MW, maka s_P = 2/5 = 0,40 Hz/MW. Pada unit 60 Hz dengan droop 3%, perubahan frekuensi dari tanpa beban ke beban penuh adalah 0,03 × 60 = 1,8 Hz.</p>
<p>Latihan: Unit 50 Hz berkapasitas 8 MW disetel pada droop 5%. Hitung Δf_FL dan s_P dalam Hz/MW.</p>
<h4>Batas Cakupan</h4>
<p>Rumus ini mengasumsikan karakteristik droop linear pada rentang beban yang dinilai. Batas operasi, toleransi frekuensi, dan setelan aktual harus mengacu pada dokumentasi peralatan serta prosedur operasi yang berlaku.</p>
<h4>Keterkaitan</h4>
<p>Nilai s_P membantu membandingkan respons governor antarunit. Untuk membagi beban secara proporsional, droop perlu dinilai bersama kapasitas nominal serta kesesuaian set-point unit-unit.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan angka persen langsung sebagai Hz, memakai frekuensi nominal yang salah, atau membandingkan kemiringan dua unit tanpa memperhatikan kapasitas nominal masing-masing.</p>
</details>

<details><summary><h3>C. Perubahan Set-Point tanpa Mengubah Droop</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: membedakan pergeseran garis karakteristik governor dari perubahan kemiringan droop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana perubahan set-point mengubah kontribusi MW suatu unit tanpa mengubah nilai droop yang telah ditetapkan.</p>
<h4>Poin bahasan</h4>
<p>Perubahan set-point governor dapat menggeser intersep frekuensi acuan, sementara kemiringan karakteristik droop tetap. Dalam operasi paralel, perubahan tersebut mengubah pembagian daya aktif antarunit; tindakan ini berbeda dari mengubah persen droop, yang mengubah kemiringan respons terhadap daya. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>f_nl adalah intersep karakteristik tanpa beban. Δf_sp adalah perubahan set-point frekuensi acuan. s_P adalah kemiringan droop tetap. Setelah set-point bergeser, karakteristik dapat ditulis f = (f_nl + Δf_sp) − s_P·P.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk perubahan frekuensi acuan Δf_sp dengan s_P tetap, perubahan daya teoritis pada karakteristik satu unit adalah ΔP = Δf_sp/s_P. Verifikasi respons aktual melalui pengukuran MW, frekuensi bus, dan batas operasi. Ubah set-point secara bertahap sesuai prosedur fasilitas dan pantau unit-unit paralel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika s_P = 0,40 Hz/MW dan set-point dinaikkan 0,20 Hz, perubahan daya teoritis unit adalah 0,20/0,40 = 0,50 MW. Nilai ini mengasumsikan karakteristik linear dan kondisi sistem yang memungkinkan pergeseran tersebut; hasil aktual bergantung pada respons unit lain serta pengaturan sistem.</p>
<p>Latihan: Sebuah unit memiliki s_P = 0,25 Hz/MW. Hitung perubahan daya teoritis jika set-point dinaikkan 0,15 Hz, dengan droop tetap.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada pengaruh set-point terhadap daya aktif pada unit paralel. Pengaturan frekuensi sistem secara menyeluruh dan operasi islanding tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Pergeseran set-point digunakan untuk mengatur pembagian MW setelah unit tersinkron dan berada pada bus bersama. Sinkronisasi tegangan, frekuensi, urutan fasa, dan sudut fasa tetap harus memenuhi prosedur yang berlaku sebelum penyambungan.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah set-point lalu menganggap droop ikut berubah, atau menaikkan set-point tanpa memantau respons MW dan batas kemampuan unit lain.</p>
</details>

<details><summary><h3>D. Pembagian MW Proporsional pada Unit Berbeda Kapasitas</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: menghitung pembagian daya aktif proporsional berdasarkan kapasitas unit dan kesesuaian droop per unit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung target pembagian MW untuk unit dengan kapasitas berbeda dan mengenali syarat agar pembagian proporsional dapat tercapai.</p>
<h4>Poin bahasan</h4>
<p>Jika unit memiliki persen droop yang sama pada basis frekuensi nominal yang sama, karakteristik ternormalisasi kapasitasnya sesuai, dan set-point selaras, pembagian daya aktif dapat mengikuti proporsi kapasitas nominal. Ketidaksesuaian set-point atau droop dapat membuat pembagian aktual menyimpang dari proporsi tersebut. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>P_r,i adalah kapasitas nominal unit ke-i; P_i adalah keluaran daya aktif unit ke-i; P_T adalah total daya aktif yang dibagi; dan P_i/P_r,i adalah tingkat pembebanan relatif unit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pembagian proporsional kapasitas, P_i = P_T × P_r,i/(ΣP_r). Hitung jumlah kapasitas unit, tentukan bagian setiap unit, lalu periksa bahwa jumlah keluaran unit sama dengan P_T. Pastikan batas operasi dan setelan governor memungkinkan target tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua generator berkapasitas 3 MW dan 6 MW berbagi total beban 6 MW. Jumlah kapasitasnya 9 MW. Unit 3 MW menerima 6 × 3/9 = 2 MW, sedangkan unit 6 MW menerima 6 × 6/9 = 4 MW. Keduanya bekerja pada tingkat pembebanan 66,7% kapasitas nominal.</p>
<p>Latihan: Tiga unit berkapasitas 2 MW, 4 MW, dan 6 MW berbagi total 6 MW secara proporsional. Hitung target keluaran masing-masing unit.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan mengasumsikan kemampuan unit memadai, pembagian beban aktif berada dalam batas yang diizinkan, serta setelan droop dan set-point mendukung pembagian tersebut. Pembagian MVAR tidak dibahas di bagian ini.</p>
<h4>Keterkaitan</h4>
<p>Pembagian proporsional menerapkan prinsip persen droop pada unit berbeda kapasitas. Hasilnya perlu diverifikasi dengan pembacaan MW tiap unit dan pemantauan frekuensi bus.</p>
<h4>Kesalahan umum</h4>
<p>Membagi MW sama rata meskipun kapasitas unit berbeda, atau menganggap kapasitas saja menjamin pembagian proporsional tanpa memeriksa droop dan set-point.</p>
</details>

<details><summary><h3>E. Respons Transien dan Stabilitas Osilasi Mekanis</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: mengenali osilasi daya dan frekuensi setelah perubahan beban atau set-point serta menerapkan pemantauan yang aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi respons mekanis berosilasi dan menjelaskan langkah pemantauan serta penyesuaian yang menghindari gangguan pembagian beban.</p>
<h4>Poin bahasan</h4>
<p>Perubahan beban atau set-point dapat memicu respons transien pada governor dan sistem mekanis penggerak. Osilasi MW yang bertahan dapat menandakan ketidakcocokan pengaturan, dinamika penggerak, atau interaksi antarunit. Droop menentukan karakteristik pembagian daya, sedangkan peredaman respons transien bergantung pada desain dan penyetelan sistem kendali. [S1] [S2] [S3] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>Respons transien adalah perubahan sementara frekuensi dan daya setelah gangguan operasi. Osilasi mekanis adalah variasi berulang pada respons putaran atau daya penggerak. Peredaman menggambarkan berkurangnya amplitudo osilasi seiring waktu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan karakteristik statik f = f_nl − s_P·P untuk memperkirakan pembagian keadaan tunak, bukan untuk memodelkan osilasi transien. Setelah perubahan kecil yang diizinkan, pantau frekuensi, MW tiap unit, dan tren osilasi. Jika osilasi menetap atau membesar, hentikan penyesuaian lanjutan, ikuti prosedur operasi, dan minta pemeriksaan personel berwenang terhadap pengaturan governor serta sistem penggerak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua unit berbagi beban 4,0 MW. Setelah set-point unit pertama dinaikkan, pembacaan sesaat unit tersebut berubah dari 1,8 MW menjadi 2,2 MW, lalu berayun 2,0 MW dan 2,1 MW pada pengamatan berikutnya. Amplitudo ayunan tampak mengecil dari 0,2 MW menjadi 0,1 MW terhadap 2,0 MW, tetapi operator tetap perlu mengikuti prosedur fasilitas dan memastikan respons mereda sebelum melanjutkan penyesuaian.</p>
<p>Latihan: Setelah perubahan set-point, osilasi MW sebuah unit berturut-turut memiliki amplitudo 0,30 MW, 0,24 MW, dan 0,18 MW. Jelaskan pola yang ditunjukkan dan sebutkan dua besaran yang perlu dipantau bersama MW.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas pengenalan osilasi dan tindakan pemantauan operasional, bukan penyetelan parameter kendali rinci atau analisis dinamis tingkat lanjut. Tidak mencakup islanding.</p>
<h4>Keterkaitan</h4>
<p>Respons transien melengkapi pemahaman tentang droop dan pembagian MW keadaan tunak. Penyambungan paralel tetap bergantung pada pemeriksaan sinkronisasi, termasuk tegangan, frekuensi, urutan fasa, dan sudut fasa.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap osilasi singkat sebagai kondisi stabil, terus mengubah set-point saat osilasi belum mereda, atau menyimpulkan karakteristik transien hanya dari persamaan droop keadaan tunak.</p>
</details>
</details>

<details><summary><h2>Bab 13: Pembagian Beban Aktif Dua Generator Paralel dan Pergeseran Frekuensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembagian daya aktif dan hubungan antara beban dengan frekuensi pada dua generator sinkron yang telah tersinkronisasi dan bekerja paralel. Contoh menganggap kurva governor linier pada rentang operasi yang dibahas; batas daya, respons transien, dan toleransi peralatan tetap harus diperiksa pada spesifikasi pabrikan.</p>

<details><summary><h3>A. Model Droop dan Notasi Dua Generator</h3></summary><p><strong>Catatan:</strong> Tetapkan model kurva frekuensi-daya aktif sebelum menghitung titik kerja bersama.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana kemiringan droop yang berbeda memengaruhi pembagian beban aktif dan frekuensi sistem.</p>
<h4>Poin bahasan</h4>
<p>Kurva governor droop menghubungkan frekuensi dengan daya aktif generator. Untuk dua unit paralel, keduanya bekerja pada frekuensi sistem yang sama, sedangkan daya yang dipikul masing-masing ditentukan oleh setelan referensi dan kemiringan kurvanya. Droop dan karakteristik mesin sinkron dibahas dalam konteks operasi generator pada [S1] dan [S2]; prinsip operasi paralel diringkas dalam [S4].</p>
<h4>Definisi &amp; notasi</h4>
<ul>
<li><var>f</var> adalah frekuensi sistem dalam Hz; <var>f</var><sub>0</sub> adalah frekuensi nominal, yaitu 50 Hz.</li>
<li><var>P</var><sub>1</sub> dan <var>P</var><sub>2</sub> adalah daya aktif generator 1 dan 2 dalam MW.</li>
<li><var>s</var><sub>P1</sub> dan <var>s</var><sub>P2</sub> adalah kemiringan droop dalam Hz/MW. Nilainya positif; semakin besar nilainya, semakin besar penurunan frekuensi untuk kenaikan daya sebesar satu MW.</li>
<li><var>b</var><sub>1</sub> dan <var>b</var><sub>2</sub> adalah intersep frekuensi masing-masing kurva pada daya nol, dalam Hz. Intersep mencerminkan setelan referensi governor pada model statis.</li>
<li><var>P</var><sub>L</sub> adalah total beban aktif yang dipikul kedua generator, dengan rugi-rugi jaringan diabaikan pada contoh dasar.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Model kurva droop linier untuk unit ke-<var>i</var> adalah <var>f</var> = <var>b</var><sub>i</sub> − <var>s</var><sub>Pi</sub><var>P</var><sub>i</sub>. Pada keadaan tunak paralel, frekuensi pada kedua kurva sama dan <var>P</var><sub>L</sub> = <var>P</var><sub>1</sub> + <var>P</var><sub>2</sub>. Jika acuan kedua governor sama, <var>b</var><sub>1</sub> = <var>b</var><sub>2</sub>, unit dengan kemiringan droop lebih kecil memikul porsi daya lebih besar, selama tidak ada batas operasi yang tercapai.</p>
<p>Untuk droop persentase, kemiringan dalam Hz/MW bergantung pada rentang daya acuan unit dan rentang frekuensi droop. Karena itu, angka droop persentase tidak boleh dibandingkan langsung tanpa memperhitungkan basis MW masing-masing generator.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Generator 1 memiliki rentang acuan 4 MW dan droop 4% dari 50 Hz. Penurunan frekuensi sepanjang rentang tersebut adalah 2 Hz, sehingga <var>s</var><sub>P1</sub> = 2/4 = 0,5 Hz/MW. Generator 2 memiliki rentang acuan 2 MW dan droop 5%, sehingga penurunan frekuensinya 2,5 Hz dan <var>s</var><sub>P2</sub> = 2,5/2 = 1,25 Hz/MW. Dengan intersep sama, kemiringan droop Generator 2 lebih curam.</p>
<p><strong>Latihan:</strong> Sebuah unit berkapasitas acuan 3 MW memiliki droop 4% pada 50 Hz. Hitung kemiringan droop dalam Hz/MW.</p>
<h4>Batas Cakupan</h4>
<p>Model ini membahas kurva tunak daya aktif dan frekuensi. Model tidak menggantikan pengaturan pabrikan, studi stabilitas, pemeriksaan batas termal, atau analisis transien.</p>
<h4>Keterkaitan</h4>
<p>Model ini melanjutkan pembahasan sinkronisasi dan pengaturan governor, lalu menjadi dasar perhitungan analitis serta pembacaan grafik pada subbab berikutnya. Pembagian daya reaktif MVAR merupakan topik berbeda dan tidak dihitung dengan kurva droop daya aktif ini.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap generator yang paralel harus selalu memikul daya aktif sama besar.</li>
<li>Mencampur satuan Hz/MW dengan droop persentase tanpa mengubah basis.</li>
<li>Mengabaikan bahwa intersep governor yang berbeda dapat mengubah pembagian beban.</li>
</ul>
</details>

<details><summary><h3>B. Perhitungan Analitis Titik Kerja Bersama</h3></summary><p><strong>Catatan:</strong> Gunakan kesamaan frekuensi dan keseimbangan daya untuk memperoleh <var>f</var><sub>sys</sub>, <var>P</var><sub>1</sub>, dan <var>P</var><sub>2</sub>.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun penyelesaian analitis untuk dua kurva droop dengan kemiringan dan intersep yang dapat berbeda.</p>
<h4>Poin bahasan</h4>
<p>Dalam operasi paralel tunak, kedua generator mengikuti frekuensi sistem yang sama. Persamaan kurva droop dan jumlah daya aktif menyediakan tiga hubungan untuk memperoleh tiga besaran yang dicari. Dasar karakteristik mesin dan operasi generator paralel dirujuk pada [S1], [S2], dan [S4].</p>
<h4>Definisi &amp; notasi</h4>
<p><var>f</var><sub>sys</sub> adalah frekuensi kerja bersama. <var>P</var><sub>L</sub> adalah total daya aktif beban. <var>b</var><sub>1</sub>, <var>b</var><sub>2</sub>, <var>s</var><sub>P1</sub>, dan <var>s</var><sub>P2</sub> mengikuti definisi subbab A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari kurva masing-masing unit, <var>P</var><sub>1</sub> = (<var>b</var><sub>1</sub> − <var>f</var><sub>sys</sub>)/<var>s</var><sub>P1</sub> dan <var>P</var><sub>2</sub> = (<var>b</var><sub>2</sub> − <var>f</var><sub>sys</sub>)/<var>s</var><sub>P2</sub>. Substitusi ke <var>P</var><sub>1</sub> + <var>P</var><sub>2</sub> = <var>P</var><sub>L</sub> memberi:
</p>
<p><var>f</var><sub>sys</sub> = [<var>b</var><sub>1</sub>/<var>s</var><sub>P1</sub> + <var>b</var><sub>2</sub>/<var>s</var><sub>P2</sub> − <var>P</var><sub>L</sub>]/[1/<var>s</var><sub>P1</sub> + 1/<var>s</var><sub>P2</sub>].</p>
<p>Langkah kerja: masukkan nilai dalam satuan konsisten; hitung <var>f</var><sub>sys</sub>; hitung setiap daya dari kurva unit; lalu verifikasi jumlah daya sama dengan <var>P</var><sub>L</sub> dan hasilnya berada di dalam batas operasi generator.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Ambil <var>b</var><sub>1</sub> = <var>b</var><sub>2</sub> = 50,5 Hz, <var>s</var><sub>P1</sub> = 0,5 Hz/MW, <var>s</var><sub>P2</sub> = 1,25 Hz/MW, dan <var>P</var><sub>L</sub> = 3 MW. Maka <var>f</var><sub>sys</sub> = (101 + 40,4 − 3)/ (2 + 0,8) = 49,4286 Hz. Diperoleh <var>P</var><sub>1</sub> = (50,5 − 49,4286)/0,5 = 2,1429 MW dan <var>P</var><sub>2</sub> = (50,5 − 49,4286)/1,25 = 0,8571 MW. Jumlahnya 3,0000 MW.</p>
<p><strong>Latihan:</strong> Untuk <var>b</var><sub>1</sub> = 50,4 Hz, <var>b</var><sub>2</sub> = 50,6 Hz, <var>s</var><sub>P1</sub> = 0,4 Hz/MW, <var>s</var><sub>P2</sub> = 0,8 Hz/MW, dan <var>P</var><sub>L</sub> = 2 MW, hitung frekuensi bersama dan daya masing-masing unit.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan mengasumsikan kurva linier, beban aktif total diketahui, dan tidak ada pembatas daya aktif yang membatasi keluaran. Jika salah satu unit mencapai batasnya, model dua kurva bebas ini perlu diselesaikan ulang dengan batas tersebut diperhitungkan.</p>
<h4>Keterkaitan</h4>
<p>Hasil analitis dapat diperiksa dengan perpotongan grafis pada subbab C. Penggunaan nilai acuan yang tepat menghubungkan pembagian beban dengan prosedur pemulihan frekuensi pada subbab D.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menggunakan frekuensi nominal sebagai frekuensi sistem tanpa menyelesaikan persamaan.</li>
<li>Menghitung daya dengan urutan pengurangan terbalik sehingga daya keluar negatif tanpa makna operasi yang sesuai.</li>
<li>Tidak memeriksa bahwa <var>P</var><sub>1</sub> + <var>P</var><sub>2</sub> = <var>P</var><sub>L</sub>.</li>
</ul>
</details>

<details><summary><h3>C. Perhitungan Grafis dengan Titik Potong Kurva</h3></summary><p><strong>Catatan:</strong> Gunakan grafik frekuensi terhadap daya untuk melihat pembagian beban sebagai perpotongan dua kurva pada frekuensi bersama.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan konstruksi grafis yang konsisten dengan penyelesaian analitis dan menunjukkan pengaruh kemiringan droop.</p>
<h4>Poin bahasan</h4>
<p>Setiap generator diwakili garis <var>f</var> = <var>b</var><sub>i</sub> − <var>s</var><sub>Pi</sub><var>P</var><sub>i</sub>. Untuk suatu frekuensi uji, baca daya dari kedua garis, jumlahkan, lalu sesuaikan frekuensi sampai jumlah daya sama dengan beban. Grafik ini menggambarkan kesetimbangan governor dan operasi paralel sebagaimana dibahas pada [S1], [S2], serta [S4].</p>
<h4>Definisi &amp; notasi</h4>
<p>Sumbu vertikal menunjukkan frekuensi dalam Hz. Sumbu horizontal untuk masing-masing kurva menunjukkan daya generator terkait dalam MW. Titik kerja bersama harus memenuhi frekuensi sama, sedangkan jumlah koordinat daya kedua unit memenuhi total beban.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Gambar garis masing-masing unit memakai intersep <var>b</var><sub>i</sub> dan kemiringan −<var>s</var><sub>Pi</sub>.</li>
<li>Pilih frekuensi uji, lalu hitung atau baca <var>P</var><sub>1</sub> dan <var>P</var><sub>2</sub> pada frekuensi tersebut.</li>
<li>Jumlahkan daya. Jika jumlahnya kurang dari <var>P</var><sub>L</sub>, frekuensi uji perlu diturunkan agar keluaran pada kurva droop naik. Jika jumlahnya lebih dari <var>P</var><sub>L</sub>, frekuensi uji perlu dinaikkan.</li>
<li>Ulangi sampai jumlah daya cocok dengan beban, lalu baca <var>f</var><sub>sys</sub>, <var>P</var><sub>1</sub>, dan <var>P</var><sub>2</sub>. Gunakan skala yang cukup teliti dan konfirmasi angka dengan perhitungan analitis.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk data subbab B pada frekuensi uji 49,5 Hz, garis Generator 1 memberi <var>P</var><sub>1</sub> = (50,5 − 49,5)/0,5 = 2 MW. Garis Generator 2 memberi <var>P</var><sub>2</sub> = (50,5 − 49,5)/1,25 = 0,8 MW. Jumlah 2,8 MW kurang dari beban 3 MW, sehingga frekuensi uji diturunkan. Titik yang memenuhi beban adalah sekitar 49,4286 Hz dengan pembagian 2,1429 MW dan 0,8571 MW.</p>
<p><strong>Latihan:</strong> Pada data contoh yang sama, tentukan daya kedua unit pada frekuensi uji 49,4 Hz dan nyatakan apakah jumlah dayanya kurang dari, sama dengan, atau lebih dari beban 3 MW.</p>
<h4>Batas Cakupan</h4>
<p>Pembacaan grafis memberi ketelitian yang bergantung pada skala dan ketebalan garis. Grafik tunak ini tidak menunjukkan laju perubahan frekuensi atau osilasi sesaat setelah gangguan beban.</p>
<h4>Keterkaitan</h4>
<p>Metode grafis memvisualisasikan solusi aljabar subbab B. Pergeseran perpotongan saat beban berubah menjadi dasar untuk memahami arah perubahan frekuensi pada subbab D.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mencari satu titik potong pada sumbu daya total tanpa memastikan frekuensi kedua unit sama.</li>
<li>Menggunakan skala daya yang tidak sesuai dengan satuan atau basis generator.</li>
<li>Menganggap hasil pembacaan grafik kasar sudah cukup untuk menyetel peralatan.</li>
</ul>
</details>

<details><summary><h3>D. Pergeseran Titik Kerja saat Beban Berubah dan Koreksi ke 50 Hz</h3></summary><p><strong>Catatan:</strong> Bedakan perubahan frekuensi akibat perubahan beban dari tindakan operator menggeser referensi governor.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pergeseran titik kerja ketika beban naik atau turun dan prosedur koreksi frekuensi tunak kembali ke nominal 50 Hz.</p>
<h4>Poin bahasan</h4>
<p>Dengan referensi tetap dan kurva droop menurun, kenaikan total beban menggeser titik kerja ke frekuensi lebih rendah, sedangkan penurunan beban menggesernya ke frekuensi lebih tinggi. Mengubah referensi governor menggeser kurva dan dapat mengubah pembagian daya antarunit. Kaitan pengaturan governor, operasi generator, serta pemantauan frekuensi dibahas dalam [S1], [S2], [S3], dan [S4].</p>
<h4>Definisi &amp; notasi</h4>
<p><var>f</var><sub>nom</sub> = 50 Hz adalah frekuensi nominal sistem. <var>ΔP</var><sub>L</sub> adalah perubahan total beban. <var>Δb</var> adalah perubahan bersama pada intersep kedua kurva bila kedua referensi dinaikkan dengan nilai sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika kedua intersep dinaikkan sebesar <var>Δb</var> dan beban tetap, frekuensi tunak juga naik sebesar <var>Δb</var> pada model linier tersebut. Karena itu, untuk mengoreksi hasil awal <var>f</var><sub>sys</sub> ke 50 Hz sambil mempertahankan pembagian daya yang sama, pergeseran bersama yang diperlukan adalah <var>Δb</var> = 50 − <var>f</var><sub>sys</sub>. Setelah perubahan, hitung ulang daya dan verifikasi batas operasi; koreksi berbeda pada masing-masing governor dapat mengubah pembagian beban.</p>
<ol>
<li>Pastikan kondisi sinkron, pembacaan frekuensi, pengukuran daya aktif, dan mode pengendali sesuai prosedur fasilitas.</li>
<li>Tentukan frekuensi tunak serta pembagian daya dari pengukuran dan kurva governor.</li>
<li>Jika kebijakan operasi mengharuskan pemulihan ke 50 Hz, lakukan penyesuaian referensi governor bertahap sesuai prosedur pabrikan dan sistem pengendali.</li>
<li>Pantau frekuensi sistem dan MW tiap generator setelah setiap perubahan. Hentikan atau koreksi langkah bila batas, alarm, atau respons tidak sesuai.</li>
<li>Konfirmasikan frekuensi berada pada sasaran operasi yang ditetapkan dan pembagian daya tetap dalam batas aman. Jangan mengubah setelan proteksi untuk memaksakan frekuensi nominal.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pada contoh subbab B, beban 3 MW menghasilkan <var>f</var><sub>sys</sub> = 49,4286 Hz dengan <var>P</var><sub>1</sub> = 2,1429 MW dan <var>P</var><sub>2</sub> = 0,8571 MW. Kekurangan terhadap 50 Hz adalah 0,5714 Hz. Jika kedua intersep dinaikkan bersama sebesar 0,5714 Hz, model memprediksi frekuensi 50 Hz pada beban tetap. Daya tetap 2,1429 MW dan 0,8571 MW karena selisih antara intersep baru dan frekuensi naik dengan nilai yang sama pada kedua kurva.</p>
<p><strong>Latihan:</strong> Dengan frekuensi awal 49,7 Hz dan beban tetap, hitung pergeseran bersama intersep yang diperlukan untuk mencapai 50 Hz menurut model linier. Jelaskan satu pemeriksaan operasi yang perlu dilakukan sebelum dan sesudah penyesuaian.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur ini merupakan kerangka perhitungan dan verifikasi, bukan instruksi untuk melewati interlock atau mengubah pengaturan proteksi. Tindakan lapangan wajib mengikuti prosedur fasilitas, persetujuan operator berwenang, batas pabrikan, dan ketentuan jaringan yang berlaku.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan kurva dan titik kerja dari subbab A sampai C. Pengaturan daya aktif melalui governor harus dibedakan dari pengaturan tegangan dan pembagian MVAR, yang menggunakan mekanisme pengendalian berbeda.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengubah referensi satu generator saja lalu menganggap pembagian MW tidak berubah.</li>
<li>Menganggap pengembalian frekuensi ke 50 Hz otomatis memastikan semua daya generator berada dalam batas.</li>
<li>Menyamakan respons transien sesaat dengan frekuensi tunak setelah governor dan sistem mencapai keseimbangan.</li>
</ul>
</details>

<details><summary><h3>E. Verifikasi Operasi, Batas Daya, dan Proteksi</h3></summary><p><strong>Catatan:</strong> Gunakan hasil hitung sebagai dasar pemeriksaan operasi, bukan sebagai pengganti pengukuran dan proteksi generator.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengintegrasikan perhitungan pembagian beban dengan pemeriksaan batas generator, kondisi sinkron, serta fungsi proteksi yang relevan.</p>
<h4>Poin bahasan</h4>
<p>Sebelum dan sesudah perubahan beban atau referensi governor, operator perlu membandingkan daya aktif terukur dengan hasil perhitungan dan batas unit. Kondisi paralel yang aman juga bergantung pada sinkronisasi tegangan, frekuensi, urutan fasa, dan sudut fasa. Proteksi generator seperti reverse power harus dipahami sesuai fungsi dan setelan yang disetujui; rujukan operasi paralel dan proteksi terkait tersedia pada [S3], [S4], dan [S5].</p>
<h4>Definisi &amp; notasi</h4>
<ul>
<li><var>P</var><sub>i,ukur</sub> adalah daya aktif unit ke-<var>i</var> dari instrumen atau sistem metering.</li>
<li><var>P</var><sub>i,hitung</sub> adalah daya hasil model droop pada frekuensi dan beban yang sama.</li>
<li>Reverse power relay atau proteksi ANSI 32 mendeteksi kondisi arah daya aktif terbalik menurut konfigurasi dan setelan proteksi yang disetujui.</li>
<li>Ketidakcocokan antara nilai hitung dan ukur dapat berasal dari kesalahan data, rugi-rugi, batas governor, atau karakteristik sistem yang tidak tercakup model sederhana.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Periksa kesesuaian data: frekuensi, MW total, MW masing-masing unit, intersep, kemiringan droop, dan batas operasi.</li>
<li>Hitung ulang titik kerja dengan persamaan subbab B, lalu verifikasi jumlah daya dan arah perubahan yang diperkirakan.</li>
<li>Bandingkan hasil dengan instrumen; selidiki selisih yang melampaui toleransi fasilitas sebelum mengubah setelan.</li>
<li>Pastikan fungsi sinkronisasi, pengukuran, alarm, dan proteksi bekerja sesuai prosedur. Jangan menonaktifkan atau mengubah setelan reverse power relay untuk mengatasi pembagian beban yang tidak sesuai.</li>
<li>Catat kondisi awal, perubahan setelan yang diizinkan, frekuensi akhir, daya tiap unit, dan hasil verifikasi.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pada titik kerja contoh subbab B, model memprediksi <var>P</var><sub>1</sub> = 2,1429 MW dan <var>P</var><sub>2</sub> = 0,8571 MW, dengan jumlah 3,0000 MW. Jika meter menunjukkan 2,10 MW dan 0,90 MW, jumlah terukur tetap 3,00 MW, tetapi pembagian berbeda dari prediksi. Operator perlu memeriksa setelan aktual, pengukuran, dan kondisi governor menurut prosedur fasilitas, bukan langsung mengubah setelan proteksi.</p>
<p><strong>Latihan:</strong> Hasil hitung menunjukkan 1,6 MW dan 1,4 MW, sedangkan meter menunjukkan 1,5 MW dan 1,5 MW. Tuliskan dua pemeriksaan yang patut dilakukan sebelum menyimpulkan bahwa model droop tidak sesuai.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas operasi islanding. Pembahasan proteksi hanya memberi konteks pemeriksaan dan tidak menetapkan nilai pickup, waktu tunda, metode pengujian, atau koordinasi relay; hal tersebut memerlukan studi dan persetujuan tenaga ahli berwenang.</p>
<h4>Keterkaitan</h4>
<p>Verifikasi ini menutup alur dari model droop hingga koreksi frekuensi. Materi berhubungan dengan sinkronisasi dan load sharing MW, sedangkan pembagian MVAR ditentukan terutama oleh pengaturan eksitasi dan tegangan, bukan oleh persamaan droop MW pada bab ini.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap kecocokan jumlah MW membuktikan pembagian antarunit juga sesuai.</li>
<li>Mengabaikan ketidakpastian meter atau kondisi governor ketika membandingkan hasil.</li>
<li>Mengubah setelan relay atau melewati interlock sebagai pengganti pemeriksaan operasi.</li>
<li>Mencampur analisis daya aktif MW dengan pembagian daya reaktif MVAR.</li>
</ul>
</details>
</details>

<details><summary><h2>Bab 14: Mekanisme Berbagi Daya Reaktif (MVAR) dan Karakteristik Droop AVR</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembagian daya reaktif pada generator sinkron yang bekerja paralel, karakteristik droop AVR, kompensasi arus kuadratur, serta hubungan eksitasi medan dengan faktor daya. Pengaturan daya aktif dibahas hanya sebagai konteks pembeda dari pengaturan daya reaktif.</p>

<details><summary><h3>A. Dasar Pembagian Daya Reaktif pada Generator Paralel</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: memahami mengapa tegangan dan eksitasi memengaruhi aliran MVAR antara generator yang terhubung pada bus bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan tegangan terminal, eksitasi medan, dan daya reaktif ketika generator sinkron beroperasi paralel.</p>
<h4>Poin bahasan</h4>
<p>Daya reaktif ditentukan terutama oleh kondisi eksitasi dan beda tegangan internal generator terhadap bus. AVR mengatur eksitasi untuk mempertahankan tegangan atau mengikuti karakteristik droop yang ditetapkan. Pembagian MVAR perlu dipahami terpisah dari pembagian MW, yang terutama berkaitan dengan penggerak mula. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Q</strong> adalah daya reaktif, dinyatakan dalam var, kvar, atau MVAR. <strong>V</strong> adalah tegangan terminal atau tegangan bus sesuai konteks. <strong>I_f</strong> adalah arus eksitasi medan. Dengan konvensi generator, Q positif berarti generator menyuplai daya reaktif ke bus, sedangkan Q negatif berarti generator menyerap daya reaktif dari bus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sistem tiga fase seimbang, besar daya semu memenuhi S = √(P² + Q²), dengan P sebagai daya aktif. Dalam pendekatan fasor, hubungan daya reaktif pada bus dipengaruhi oleh besar dan sudut tegangan serta impedansi generator dan jaringan. Prosedur pemeriksaan: catat tegangan bus, daya aktif dan reaktif tiap unit, faktor daya, serta status AVR; lalu bandingkan pembagian Q antarunit pada kondisi operasi yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Generator A menyuplai P = 400 kW dan Q = 300 kvar. Daya semunya S = √(400² + 300²) = 500 kVA, sehingga faktor dayanya 400/500 = 0,80. Untuk konvensi generator, Q positif menunjukkan unit menyuplai daya reaktif.</p>
<p><strong>Latihan:</strong> Generator B menghasilkan P = 600 kW dan menyuplai Q = 450 kvar. Hitung daya semu dan faktor dayanya.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pembagian daya reaktif di antara generator sinkron paralel. Tidak membahas operasi islanding, perancangan AVR rinci, atau analisis aliran daya sistem yang luas.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menjadi dasar untuk memahami kurva droop pada subbab B, kompensasi arus pada subbab C, pembagian antarunit pada subbab D, dan kaitan eksitasi dengan faktor daya pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan pengaturan MW dengan pengaturan MVAR; menganggap perubahan tegangan bus selalu berarti perubahan daya aktif; atau mengabaikan konvensi tanda Q saat menafsirkan apakah generator menyuplai atau menyerap daya reaktif.</p>
</details>

<details><summary><h3>B. Kurva Droop Tegangan–Daya Reaktif pada AVR</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: menafsirkan kemiringan droop dan perubahan tegangan referensi terhadap daya reaktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan persamaan droop untuk memperkirakan perubahan tegangan saat keluaran daya reaktif generator berubah.</p>
<h4>Poin bahasan</h4>
<p>Karakteristik droop menurunkan tegangan referensi efektif AVR ketika daya reaktif keluaran meningkat. Sifat ini membantu beberapa generator berbagi beban reaktif tanpa saling mengoreksi tegangan secara berlebihan. Besar droop dan basis daya reaktif harus ditetapkan dengan konsisten. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan droop yang digunakan ialah <strong>V = V_nl − s_Q·Q</strong>. <strong>V_nl</strong> adalah tegangan tanpa beban reaktif menurut karakteristik droop, <strong>s_Q</strong> adalah kemiringan droop dengan satuan tegangan per satuan Q, dan <strong>Q</strong> adalah daya reaktif keluaran menurut konvensi yang dinyatakan. Jika Q dinyatakan dalam per-unit, s_Q juga harus memakai basis per-unit yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung tegangan, nyatakan Q dan s_Q pada basis yang sama, lalu substitusikan ke V = V_nl − s_Q·Q. Jika droop dinyatakan sebagai persentase terhadap Q basis, penurunan tegangan pada Q tertentu adalah persentase droop dikalikan fraksi Q terhadap basis tersebut dan dikalikan tegangan nominal. Kemiringan lebih besar menghasilkan perubahan tegangan efektif yang lebih besar untuk perubahan Q yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah AVR memiliki V_nl = 400 V dan droop 5% pada Q basis 300 kvar. Pada Q = 150 kvar, fraksi beban reaktif adalah 150/300 = 0,5. Penurunan tegangan adalah 0,05 × 0,5 × 400 = 10 V, sehingga V = 390 V.</p>
<p><strong>Latihan:</strong> Dengan V_nl = 415 V, droop 4% pada Q basis 500 kvar, dan Q = 250 kvar, hitung tegangan menurut karakteristik droop tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan ini merupakan pendekatan karakteristik pengaturan AVR, bukan model lengkap dinamika generator, saturasi magnetik, atau impedansi jaringan. Pembahasan tidak mencakup pengaturan tegangan untuk operasi islanding.</p>
<h4>Keterkaitan</h4>
<p>Droop menyediakan hubungan yang dapat dipadankan antargenerator. Kompensasi arus kuadratur pada subbab C dapat menghasilkan sinyal koreksi tegangan yang mendukung karakteristik pembagian Q tersebut.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur basis per-unit dengan nilai fisik; menerapkan persentase droop penuh pada setiap nilai Q; atau menukar tanda Q tanpa menyesuaikan konvensi, sehingga arah perubahan tegangan menjadi keliru.</p>
</details>

<details><summary><h3>C. Kompensasi Arus Kuadratur dengan Droop CT</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: memahami bagaimana CT droop membaca komponen arus reaktif untuk membentuk koreksi tegangan AVR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi transformator arus droop dan hubungan komponen arus kuadratur dengan sinyal masukan pengaturan tegangan.</p>
<h4>Poin bahasan</h4>
<p>Pada pengaturan droop berbasis CT, arus generator diambil melalui transformator arus dan digunakan untuk membentuk kompensasi tegangan yang sebanding dengan komponen reaktif arus. Polaritas dan hubungan fasor CT harus benar agar kenaikan arus reaktif menghasilkan arah koreksi yang sesuai. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>CT droop</strong> adalah transformator arus yang menyediakan sinyal arus untuk kompensasi droop AVR. <strong>Arus kuadratur</strong> di sini berarti komponen arus yang berhubungan dengan daya reaktif relatif terhadap tegangan acuan. <strong>Droop compensation</strong> adalah sinyal tegangan koreksi yang besarnya mengikuti komponen tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sistem tiga fase seimbang, daya reaktif dapat diperkirakan dengan Q = √3·V_LL·I_L·sin φ, dengan φ sebagai sudut antara tegangan fase dan arus fase menurut konvensi operasi. Prosedur pemeriksaan meliputi memastikan rasio dan polaritas CT sesuai rancangan, memeriksa koneksi ke rangkaian kompensasi AVR, kemudian mengamati perubahan tegangan referensi saat beban reaktif berubah secara terkendali sesuai prosedur pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada generator tiga fase dengan V_LL = 400 V, I_L = 100 A, dan sin φ = 0,6, besar daya reaktif adalah √3 × 400 × 100 × 0,6 ≈ 41,6 kvar. Nilai ini menggambarkan komponen reaktif arus yang dapat menjadi dasar sinyal kompensasi; rasio CT dan rangkaian AVR menentukan skala koreksi aktual.</p>
<p><strong>Latihan:</strong> Hitung daya reaktif untuk V_LL = 415 V, I_L = 80 A, dan sin φ = 0,5 pada sistem tiga fase seimbang.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini menjelaskan prinsip kompensasi arus, bukan diagram pengawatan khusus, pemilihan rasio CT, atau prosedur penyetelan untuk model AVR tertentu. Pekerjaan pada rangkaian CT harus mengikuti prosedur keselamatan dan petunjuk pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Sinyal CT droop membantu AVR merespons arus reaktif sebagaimana dijelaskan oleh kurva droop pada subbab B. Pengaturan yang sepadan antarmesin mendukung pembagian MVAR yang dibahas pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap CT droop mengukur MW secara langsung; mengabaikan polaritas dan hubungan fasor; atau menyamakan besar arus CT dengan besar sinyal tegangan koreksi tanpa memperhitungkan rangkaian AVR.</p>
</details>

<details><summary><h3>D. Pengimbangan Arus Reaktif pada Unit Identik dan Berbeda Rating</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: membandingkan pembagian Q dalam nilai absolut dan dalam per-unit untuk unit dengan kapasitas sama maupun berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan cara menilai apakah generator paralel berbagi daya reaktif secara seimbang sesuai kapasitas masing-masing.</p>
<h4>Poin bahasan</h4>
<p>Unit identik dengan karakteristik droop dan setelan tegangan yang cocok dapat berbagi Q secara seimbang. Untuk unit berbeda rating, pembagian yang proporsional dinilai terhadap kapasitas reaktif atau basis yang ditetapkan, bukan hanya dengan membandingkan nilai kvar mentah. Ketidakcocokan setelan tegangan dapat menyebabkan satu unit menanggung porsi Q yang tidak sebanding. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Q_rated</strong> adalah kapasitas daya reaktif acuan suatu unit. <strong>Q per-unit</strong> adalah rasio Q operasi terhadap Q_rated. <strong>Berbagi proporsional</strong> berarti rasio Q operasi terhadap kapasitas acuan sebanding antarmesin, dengan mempertimbangkan batas kemampuan dan setelan kontrol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung q_pu = Q/Q_rated untuk setiap unit. Bandingkan nilai q_pu dan tegangan terminal masing-masing. Jika dua unit memiliki droop persentase yang sama, basis droop sesuai rating, dan tegangan tanpa beban yang selaras, perubahan Q cenderung terbagi sesuai kapasitas reaktifnya. Perbedaan impedansi, setelan, atau batas eksitasi dapat mengubah hasil aktual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua unit memiliki kapasitas reaktif acuan masing-masing 300 kvar dan 600 kvar. Dengan karakteristik droop persentase yang sama dan kondisi tegangan yang sepadan, pembagian total Q = 450 kvar secara proporsional adalah 150 kvar untuk unit pertama dan 300 kvar untuk unit kedua. Keduanya bekerja pada 150/300 = 0,5 per-unit dan 300/600 = 0,5 per-unit.</p>
<p><strong>Latihan:</strong> Dua generator memiliki kapasitas reaktif acuan 250 kvar dan 500 kvar. Jika total Q yang harus dibagi adalah 600 kvar secara proporsional terhadap kapasitas, tentukan Q masing-masing unit.</p>
<h4>Batas Cakupan</h4>
<p>Contoh mengasumsikan kapasitas reaktif tersedia dan droop kompatibel. Kemampuan aktual dibatasi oleh rating mesin, batas eksitasi, suhu, tegangan, dan kondisi jaringan. Tidak membahas operasi islanding.</p>
<h4>Keterkaitan</h4>
<p>Kesamaan karakteristik droop dari subbab B dan kompensasi CT dari subbab C mendukung pembagian Q. Dampak ketidakseimbangan pada faktor daya tiap mesin dijelaskan pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Mengharapkan pembagian kvar yang sama pada unit berbeda rating; membandingkan Q tanpa membaginya dengan kapasitas acuan; atau mengabaikan batas kemampuan reaktif tiap generator.</p>
</details>

<details><summary><h3>E. Pengaruh Arus Eksitasi Medan terhadap Faktor Daya Tiap Mesin</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: menghubungkan perubahan I_f dengan pertukaran daya reaktif dan faktor daya tiap generator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana perubahan eksitasi medan memengaruhi suplai atau serapan Q dan faktor daya generator yang beroperasi paralel.</p>
<h4>Poin bahasan</h4>
<p>Pada daya aktif dan tegangan bus yang relatif tetap, peningkatan eksitasi medan cenderung membuat generator menyuplai lebih banyak daya reaktif; pengurangan eksitasi cenderung mengurangi suplai Q atau membuat generator menyerap Q. Perubahan Q ini mengubah sudut arus dan faktor daya masing-masing mesin. Batas kemampuan eksitasi dan operasi mesin harus diperhatikan. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>I_f</strong> adalah arus medan rotor. <strong>Faktor daya</strong> adalah P/S atau, untuk kondisi sinusoidal seimbang, cos φ. Dalam konvensi generator yang digunakan di bab ini, unit yang menyuplai Q memiliki arus tertinggal terhadap tegangan terminal; unit yang menyerap Q memiliki arus mendahului tegangan terminal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan S = √(P² + Q²) dan faktor daya = P/S. Untuk menilai pengaruh eksitasi, catat P, Q, faktor daya, dan I_f sebelum serta sesudah perubahan setelan yang diizinkan. Kenaikan I_f biasanya menggeser Q ke arah suplai, sedangkan penurunan I_f menggesernya ke arah serapan; respons pastinya dipengaruhi karakteristik mesin dan AVR.</p>
<h4>Contoh &amp; latihan</h4>
<p>Generator menyuplai P = 400 kW dan Q = 300 kvar. S = √(400² + 300²) = 500 kVA dan faktor daya = 0,80. Jika eksitasi dinaikkan sehingga Q menjadi 400 kvar sementara P tetap 400 kW, S = √(400² + 400²) ≈ 565,7 kVA dan faktor daya ≈ 400/565,7 = 0,707. Menurut konvensi generator, unit tetap menyuplai daya reaktif.</p>
<p><strong>Latihan:</strong> Generator menyuplai P = 600 kW dan menyerap Q = 250 kvar. Hitung daya semu dan besar faktor dayanya, lalu nyatakan apakah arus mendahului atau tertinggal menurut konvensi bab ini.</p>
<h4>Batas Cakupan</h4>
<p>Hubungan ini bersifat konseptual dan mengasumsikan P relatif tetap selama perubahan eksitasi. Pembahasan tidak mencakup kurva kapabilitas lengkap, pembatas eksitasi, sistem proteksi, atau operasi islanding.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan pembagian Q pada subbab A dan D dengan aksi AVR serta droop pada subbab B dan C. Perubahan eksitasi pada satu unit dapat mengubah pembagian MVAR dan faktor daya unit-unit paralel.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kenaikan eksitasi selalu menaikkan MW; menyamakan faktor daya unit dengan faktor daya bus; atau menafsirkan arah arus mendahului dan tertinggal tanpa menyatakan konvensi tanda Q.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Kurva Kapabilitas Generator pada Kondisi Operasi Paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas operasi generator sinkron pada diagram daya aktif dan reaktif, serta koordinasi batas tersebut dengan pembagian beban reaktif dan fungsi AVR. Nilai kapabilitas dan setelan proteksi harus mengikuti data pabrikan, studi sistem, dan prosedur operasi yang berlaku.</p>

<details><summary><h3>A. Membaca Kurva Kapabilitas dan Batas Termal Armatur</h3></summary><p><strong>Catatan:</strong> Fokus teknis pada batas arus stator yang dinyatakan sebagai daya semu maksimum.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara membaca batas termal armatur pada diagram kapabilitas generator serta memeriksa apakah kombinasi MW dan MVAR berada dalam batas arus stator.</p>
<h4>Poin bahasan</h4><p>Batas termal armatur berasal dari kemampuan belitan stator membawa arus tanpa melampaui kenaikan suhu yang diizinkan. Pada diagram P–Q, batas ini berbentuk lingkaran berpusat di titik asal apabila tegangan terminal dianggap tetap. Daya aktif dan reaktif yang dibagi beberapa unit harus diperiksa untuk setiap generator, bukan hanya pada total bus. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4><p>P adalah daya aktif dalam MW; Q adalah daya reaktif dalam Mvar; S adalah daya semu dalam MVA; VLL adalah tegangan antarfasa; IL adalah arus saluran; dan pf adalah faktor daya. Tanda Q positif di sini menyatakan generator memasok daya reaktif induktif ke sistem.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung daya semu dengan S = √(P² + Q²). Untuk generator tiga fasa, S = √3 × VLL × IL. Batas arus armatur pada kondisi tegangan dan pendinginan yang ditetapkan adalah S ≤ Srated. Prosedurnya: ambil P dan Q tiap unit dari pengukuran yang sama waktunya, hitung S, lalu bandingkan terhadap rating dan kurva pabrikan. Jika tegangan terminal berbeda dari nilai basis atau kondisi lingkungan menyimpang, gunakan batas terkoreksi yang disahkan pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: generator berating 10 MVA, 6,6 kV memasok P = 8 MW dan Q = 6 Mvar. S = √(8² + 6²) = 10 MVA, sehingga tepat berada pada batas rating armatur. Arus saluran pada kondisi tersebut adalah 10.000.000 ÷ (√3 × 6.600) ≈ 874,8 A. Latihan: generator 12,5 MVA memasok 9 MW dan 7 Mvar. Hitung S dan tentukan apakah titik operasi memenuhi batas arus armatur.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pemeriksaan beban armatur dalam operasi paralel. Bab ini tidak membahas islanding ataupun penentuan rating generator dari rancangan termal belitan.</p>
<h4>Keterkaitan</h4><p>Pembagian MW dan MVAR menentukan koordinat tiap unit pada diagram P–Q. Pemeriksaan batas armatur menjadi langkah awal sebelum menilai batas pemanasan rotor dan batas under-excitation.</p>
<h4>Kesalahan umum</h4><p>Menganggap pembagian MW yang seimbang otomatis menjamin arus stator aman, mengabaikan Q, atau membandingkan daya aktif saja dengan rating MVA.</p>
</details>

<details><summary><h3>B. Batas Pemanasan Rotor dan Operasi Over-Excitation</h3></summary><p><strong>Catatan:</strong> Fokus teknis pada batas arus medan rotor ketika generator memasok daya reaktif.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan hubungan eksitasi, daya reaktif keluaran, dan batas pemanasan rotor pada sisi over-excitation kurva kapabilitas.</p>
<h4>Poin bahasan</h4><p>Eksitasi yang meningkat umumnya menaikkan kemampuan generator memasok MVAR pada kondisi jaringan tertentu, tetapi arus medan yang berlebihan memanaskan belitan rotor. Batas kontinu ditentukan oleh rating arus medan, sistem pendingin, suhu, dan kurva pabrikan. Batas daya reaktif bukan angka universal yang dapat diterapkan tanpa memperhatikan P, tegangan, dan kondisi mesin. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4><p>If adalah arus medan rotor; Q adalah daya reaktif keluaran generator; P adalah daya aktif; dan OEL adalah over-excitation limiter yang membatasi eksitasi berlebih. Over-excitation berarti eksitasi melampaui kondisi yang diperlukan untuk faktor daya satu, sesuai konvensi operasi generator.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemeriksaan termal rotor dilakukan dengan membandingkan If aktual terhadap batas kontinu pabrikan pada kondisi operasi terkait. Pada pendekatan model dua sumbu sederhana, batas arus medan dapat digambarkan sebagai lingkaran pergeseran pada bidang P–Q; pusat dan jari-jarinya bergantung pada parameter mesin dan tegangan. Jangan menetapkan batas Q hanya dari rumus pendekatan tanpa kurva kapabilitas yang tervalidasi. Periksa alarm OEL, arus medan, suhu rotor yang tersedia, serta tren Q dan tegangan terminal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada titik operasi yang dicakup kurva pabrikan, batas arus medan kontinu tercantum 320 A. Pembacaan If sebesar 304 A memakai 304 ÷ 320 × 100% = 95% dari batas tersebut. Nilai ini belum melampaui batas kontinu, tetapi margin hanya 5% dan perlu dinilai terhadap akurasi instrumen serta kondisi pendinginan. Latihan: batas kontinu suatu unit adalah 280 A dan If terbaca 266 A. Hitung persentase pemakaian batas dan sisa margin dalam ampere.</p>
<h4>Batas Cakupan</h4><p>Bab ini menjelaskan batas termal rotor dan fungsi pembatas eksitasi, bukan desain sistem eksitasi, pengujian termal, atau penyetelan proteksi tanpa studi teknik.</p>
<h4>Keterkaitan</h4><p>OEL menjaga operasi agar tidak menetap di luar batas pemanasan rotor. Saat generator paralel berbagi MVAR, perubahan setelan tegangan atau eksitasi dapat menggeser Q dan mendekatkan unit ke batas ini.</p>
<h4>Kesalahan umum</h4><p>Menganggap Q maksimum selalu konstan untuk semua nilai P, mengabaikan arus medan aktual, atau menonaktifkan OEL untuk mempertahankan pembagian MVAR.</p>
</details>

<details><summary><h3>C. Batas Under-Excitation dan Pemanasan Stator End-Core</h3></summary><p><strong>Catatan:</strong> Fokus teknis pada batas daya reaktif rendah atau negatif dan fungsi UEL.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa operasi under-excitation dapat dibatasi oleh pemanasan daerah ujung inti stator dan stabilitas, serta bagaimana batas tersebut ditampilkan pada kurva kapabilitas.</p>
<h4>Poin bahasan</h4><p>Ketika eksitasi dikurangi, generator dapat menyerap daya reaktif dari sistem. Pada kondisi tersebut, distribusi fluks di daerah ujung inti stator dapat meningkatkan pemanasan lokal. Batas under-excitation atau minimum excitation limit (MEL) membatasi operasi pada sisi penyerapan MVAR. Letak dan bentuk batas bergantung pada rancangan mesin dan data pabrikan. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4><p>Under-excitation adalah kondisi eksitasi di bawah kondisi faktor daya satu; dengan konvensi bab ini, Q negatif menunjukkan generator menyerap MVAR. UEL adalah under-excitation limiter. MEL adalah batas eksitasi minimum yang ditetapkan bagi operasi aman.</p>
<h4>Rumus &amp; prosedur</h4><p>Plotkan P dan Q terukur pada diagram P–Q dengan tanda Q yang konsisten. Bandingkan titik tersebut dengan batas under-excitation dan batas stabilitas yang ditentukan pabrikan atau studi sistem. Periksa status UEL, tegangan terminal, arus medan, serta indikasi alarm. Jangan menyimpulkan bahwa titik aman hanya karena S berada di bawah rating armatur; batas end-core dan stabilitas dapat lebih ketat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: unit menghasilkan P = 6 MW dan menyerap Q = 2 Mvar, sehingga Q = −2 Mvar menurut konvensi bab ini. S = √(6² + (−2)²) = √40 ≈ 6,32 MVA. Walaupun nilai ini di bawah rating armatur 8 MVA, titik tersebut hanya dapat dinyatakan aman setelah dibandingkan dengan batas under-excitation spesifik unit. Latihan: unit berating 7,5 MVA menghasilkan 5 MW dan menyerap 3 Mvar. Hitung S dan sebutkan batas tambahan yang wajib diperiksa sebelum menyatakan operasi aman.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada batas under-excitation, pemanasan end-core, dan stabilitas yang ditampilkan dalam kurva. Tidak mencakup analisis kestabilan transien atau operasi islanding.</p>
<h4>Keterkaitan</h4><p>UEL mencegah titik operasi bergerak melewati batas minimum eksitasi. Dalam operasi paralel, unit yang menyerap MVAR dapat mengubah pembagian reaktif dan memengaruhi tegangan bus serta margin unit lain.</p>
<h4>Kesalahan umum</h4><p>Mengartikan Q negatif sebagai kesalahan pengukuran, menyamakan batas armatur dengan batas under-excitation, atau mematikan UEL tanpa persetujuan dan kajian teknis.</p>
</details>

<details><summary><h3>D. Koordinasi OEL dan UEL pada AVR Saat Berbagi MVAR</h3></summary><p><strong>Catatan:</strong> Fokus teknis pada interaksi pembagian daya reaktif, AVR, OEL, dan UEL antargenerator paralel.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pemeriksaan koordinasi pembatas eksitasi agar pembagian MVAR antargenerator tetap terkendali dan tiap unit mematuhi kurva kapabilitasnya.</p>
<h4>Poin bahasan</h4><p>AVR mengatur eksitasi untuk mengendalikan tegangan, sedangkan droop reaktif atau kompensasi silang dapat membantu pembagian MVAR antarmesin. OEL membatasi eksitasi berlebih; UEL membatasi eksitasi terlalu rendah. Ketika salah satu limiter bekerja, respons pengatur dapat berubah dan pembagian MVAR bisa bergeser. Verifikasi harus mencakup skema kontrol, polaritas kompensasi, setelan limiter, dan respons aktual sistem. [S3] [S4]</p>
<h4>Definisi &amp; notasi</h4><p>AVR adalah automatic voltage regulator; OEL adalah pembatas eksitasi berlebih; UEL adalah pembatas eksitasi rendah; droop reaktif adalah karakteristik yang membuat referensi tegangan berubah terhadap keluaran reaktif; dan MVAR adalah satuan daya reaktif.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat tegangan bus, P, Q, If, status limiter, dan referensi AVR pada setiap unit. Bandingkan pembagian Q dengan kapasitas dan batas kurva tiap mesin. Uji perubahan beban reaktif sesuai prosedur pabrikan, amati unit yang mencapai OEL atau UEL, lalu pastikan unit lain tidak terdorong melewati batasnya. Setelan dan koordinasi limiter harus mengacu pada studi, manual pabrikan, serta filosofi proteksi fasilitas; jangan mengubah setelan saat operasi tanpa otorisasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dua unit paralel masing-masing berating 10 MVA. Unit A menghasilkan 2 Mvar dan Unit B menghasilkan 6 Mvar, sehingga total keluaran reaktif 8 Mvar. Pembagian aktual adalah 25% pada A dan 75% pada B. Jika B mendekati OEL, operator perlu mengikuti prosedur pembagian beban reaktif yang disetujui dan memastikan respons tidak membawa A melewati batasnya. Latihan: total Q dua unit adalah 10 Mvar; unit pertama menghasilkan 4 Mvar. Hitung Q unit kedua dan persentase kontribusi masing-masing.</p>
<h4>Batas Cakupan</h4><p>Bab ini membahas pembagian MVAR dan koordinasi AVR serta limiter dalam operasi paralel. Cakupan tidak meliputi pengaturan islanding atau pengembangan algoritma kendali khusus.</p>
<h4>Keterkaitan</h4><p>Koordinasi limiter menghubungkan kurva kapabilitas setiap unit dengan pengendalian tegangan bus dan pembagian MVAR. Batas termal armatur tetap perlu diperiksa karena pembagian Q juga memengaruhi MVA tiap unit.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua AVR memiliki karakteristik pembagian reaktif yang sama, mengabaikan status limiter, atau menaikkan referensi tegangan satu unit tanpa menilai dampaknya pada Q unit lain.</p>
</details>

<details><summary><h3>E. Menetapkan dan Mempertahankan Operasi Aman di Dalam Kurva</h3></summary><p><strong>Catatan:</strong> Fokus teknis pada pemeriksaan margin operasi, pemantauan, dan respons terhadap pendekatan batas kapabilitas.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun pemeriksaan praktis agar setiap generator paralel beroperasi di dalam batas armatur, rotor, under-excitation, dan batas lain pada kurva pabrikan.</p>
<h4>Poin bahasan</h4><p>Operasi aman dinilai per unit berdasarkan titik P–Q dan kondisi aktual mesin. Pemeriksaan mencakup arus stator, arus medan, tegangan, status OEL atau UEL, serta margin terhadap batas kurva. Nilai batas kontinu, kemampuan sementara, dan ketentuan pendinginan harus dibedakan. Informasi proteksi generator harus selaras dengan dokumentasi dan studi koordinasi yang berlaku. [S5] [S1]</p>
<h4>Definisi &amp; notasi</h4><p>Margin adalah jarak operasi terhadap batas yang relevan menurut satuan atau ukuran yang ditetapkan fasilitas. Titik P–Q adalah pasangan daya aktif dan reaktif unit pada waktu tertentu. Batas kontinu adalah batas yang diizinkan untuk operasi berkelanjutan sesuai kurva pabrikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap unit: ukur P, Q, tegangan, arus stator, dan If; hitung S = √(P² + Q²); plot titik P–Q; periksa batas armatur, pemanasan rotor, under-excitation, dan batas lain yang berlaku; lalu pastikan limiter serta alarm berfungsi. Gunakan pengukuran yang tersinkron dan satu konvensi tanda Q. Jika titik mendekati atau melewati batas, ikuti prosedur operasi fasilitas dan instruksi pabrikan, bukan memperkirakan batas dengan kurva unit lain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: unit 8 MVA menghasilkan P = 6 MW dan Q = 4 Mvar. S = √(36 + 16) = √52 ≈ 7,21 MVA, yaitu sekitar 90,1% dari rating armatur. Nilai ini berada di bawah batas MVA, tetapi belum cukup untuk memastikan aman: titik tersebut tetap harus diperiksa terhadap batas rotor dan batas under-excitation atau batas kurva lain yang relevan. Latihan: unit 6,25 MVA beroperasi pada P = 4 MW dan Q = 3 Mvar. Hitung S, persentase pemakaian rating, dan daftar pemeriksaan batas yang diperlukan sebelum menyatakan titik operasi aman.</p>
<h4>Batas Cakupan</h4><p>Bab ini memberikan kerangka pemeriksaan kurva untuk operasi paralel. Bab ini tidak menetapkan setelan proteksi universal, prosedur sinkronisasi lengkap, atau tindakan untuk operasi islanding.</p>
<h4>Keterkaitan</h4><p>Kurva kapabilitas merangkum keterkaitan pembagian MW dan MVAR dengan batas fisik generator. Batas-batas tersebut melengkapi pemeriksaan sinkronisasi, pembagian beban, dan fungsi proteksi yang dibahas dalam cakupan buku.</p>
<h4>Kesalahan umum</h4><p>Menyatakan operasi aman hanya dari nilai MVA, memakai kurva tanpa memastikan identitas dan kondisi rating unit, mencampur konvensi tanda Q, atau mengabaikan alarm limiter dan perubahan kondisi pendinginan.</p>
</details>

</details>

<details>
<summary><h2>Bab 16: Operasi Paralel pada Mode Isochronous dan Load Sharing Line</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaturan frekuensi dan pembagian daya aktif generator yang beroperasi paralel, termasuk koordinasi melalui load sharing line analog atau jaringan digital. Pembahasan dibatasi pada operasi paralel dan proteksi terkait; islanding tidak dibahas.</p>

<details>
<summary><h3>A. Dasar Isochronous Load Sharing dan Respons Frekuensi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada hubungan antara pengendali kecepatan, frekuensi sistem, dan pembagian daya aktif.</p>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan pengaturan isochronous serta menjelaskan mengapa pembagian beban aktif memerlukan koordinasi saat beberapa unit bekerja bersama.</p>
  <p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi pengendali isochronous dalam menjaga frekuensi dan prinsip pembagian daya aktif di antara generator paralel.</p>
<h4>Poin bahasan</h4>
<p>Mode isochronous mengatur kecepatan agar frekuensi bertahan pada nilai referensi ketika beban berubah. Dalam operasi paralel, unit yang berbagi beban perlu mengoordinasikan perintah daya agar frekuensi sistem stabil dan kontribusi tiap unit sesuai setelan. Perubahan daya aktif terutama dikendalikan melalui torsi penggerak mula, sedangkan tegangan dan daya reaktif berkaitan dengan sistem eksitasi. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>f</strong> adalah frekuensi listrik dalam hertz (Hz), <strong>f<sub>ref</sub></strong> adalah frekuensi referensi, <strong>P</strong> adalah daya aktif dalam kilowatt (kW) atau megawatt (MW), dan <strong>P<sub>rated</sub></strong> adalah daya aktif nominal. Isochronous berarti pengendali berupaya mempertahankan frekuensi pada setelan, bukan membiarkan frekuensi turun sebanding dengan kenaikan beban.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk generator sinkron dengan jumlah kutub <strong>N<sub>p</sub></strong>, hubungan kecepatan sinkron dan frekuensi adalah <strong>n<sub>s</sub> = 120f/N<sub>p</sub></strong>, dengan n<sub>s</sub> dalam putaran per menit. Prosedur konseptual: ukur frekuensi dan daya aktif, bandingkan frekuensi dengan referensi, lalu sesuaikan perintah bahan bakar atau torsi penggerak mula. Pada sistem paralel, gunakan skema pembagian beban yang disetujui agar koreksi tiap unit tidak saling bertentangan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Generator delapan kutub pada frekuensi 50 Hz mempunyai kecepatan sinkron n<sub>s</sub> = 120 × 50 ÷ 8 = 750 rpm. Jika pengendali isochronous mempertahankan referensi 50 Hz, frekuensi sasaran tetap 50 Hz saat beban berubah, selama kapasitas dan respons penggerak mula mencukupi.</p>
<p><strong>Latihan:</strong> Hitung kecepatan sinkron generator enam kutub pada frekuensi 50 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas dinamika rinci mesin penggerak, desain kendali otomatis, ataupun operasi islanding. Penjelasan berfokus pada respons frekuensi dan pembagian daya aktif.</p>
<h4>Keterkaitan</h4>
<p>Dasar ini mendukung pembahasan load sharing line analog dan digital, karakteristik droop, serta pemilihan unit yang mengatur frekuensi sistem.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pengendalian frekuensi dan pembagian daya reaktif sebagai fungsi yang sama. Mengabaikan batas kapasitas unit juga dapat membuat target pembagian beban tidak realistis.</p>
</details>

<details>
<summary><h3>B. Load Sharing Line Analog dan Digital</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pertukaran sinyal pembagian beban dan konsekuensi pemasangan serta konfigurasi komunikasi.</p>
<p><strong>Catatan:</strong> Subbab ini membandingkan load sharing line analog dengan pertukaran data digital melalui CAN atau Ethernet, termasuk pemeriksaan dasar sebelum unit diparalelkan.</p>
  <p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan bagaimana sinyal load sharing membantu beberapa pengendali membagi daya aktif dan apa yang harus diperiksa pada antarmuka komunikasinya.</p>
<h4>Poin bahasan</h4>
<p>Load sharing line analog dapat membawa sinyal bersama yang mewakili ketidakseimbangan beban atau perintah koreksi governor. Sistem digital dapat bertukar data daya, status, dan perintah melalui protokol yang didukung perangkat, misalnya CAN atau Ethernet. Media komunikasi saja tidak menjamin kompatibilitas: pemetaan data, skala, polaritas, konfigurasi, batas waktu, dan perilaku saat sinyal hilang harus sesuai dengan dokumentasi produsen. [S3] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Load sharing line</strong> adalah jalur sinyal antarpengendali untuk koordinasi pembagian beban. <strong>CAN</strong> adalah jaringan komunikasi serial yang lazim dipakai untuk pertukaran data kendali. <strong>Ethernet</strong> adalah teknologi jaringan yang dapat membawa data pengendalian jika perangkat dan protokol aplikasinya memang dirancang untuk itu. <strong>Setpoint</strong> adalah nilai sasaran daya atau frekuensi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pembagian proporsional, target daya unit ke-i dapat dinyatakan sebagai <strong>P<sub>i,target</sub> = P<sub>total</sub> × P<sub>i,rated</sub> ÷ ΣP<sub>rated</sub></strong>, jika unit menggunakan fraksi pembebanan yang sama dan seluruh unit tersedia. Sebelum operasi, verifikasi diagram kabel, terminasi jaringan sesuai rancangan, alamat atau identitas node, laju komunikasi, skala sinyal, urutan fase pengukuran daya, alarm komunikasi, dan respons sistem terhadap kehilangan data.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dua unit berkapasitas 500 kW dan 1.000 kW memasok total 900 kW dengan pembagian proporsional. Target unit pertama adalah 900 × 500 ÷ 1.500 = 300 kW; target unit kedua adalah 900 × 1.000 ÷ 1.500 = 600 kW. Jumlahnya 900 kW.</p>
<p><strong>Latihan:</strong> Dua generator berkapasitas 400 kW dan 600 kW memasok 700 kW. Hitung target daya masing-masing jika pembagian proporsional digunakan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas prinsip antarmuka dan koordinasi, bukan konfigurasi spesifik perangkat, pemrograman jaringan, atau panduan penelusuran gangguan pada merek tertentu.</p>
<h4>Keterkaitan</h4>
<p>Load sharing line memungkinkan pengendali isochronous saling mengoordinasikan kontribusi daya. Penerapan praktisnya terkait dengan pengaturan droop dan pemilihan unit yang bertugas mengatur frekuensi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap CAN dan Ethernet dapat dipertukarkan tanpa penyesuaian protokol. Kesalahan skala, polaritas sinyal analog, atau pemetaan data digital dapat membuat pembagian beban menyimpang.</p>
</details>

<details>
<summary><h3>C. Perbedaan Droop dan Isochronous</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada karakteristik frekuensi terhadap beban dan dampaknya pada operasi paralel.</p>
<p><strong>Catatan:</strong> Subbab ini membedakan respons droop dan isochronous serta menunjukkan cara membaca setelan droop sebagai kemiringan karakteristik governor.</p>
  <p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan cara kedua mode merespons perubahan beban dan memahami mengapa droop memudahkan pembagian beban tanpa sinyal komunikasi aktif antarpengendali.</p>
<h4>Poin bahasan</h4>
<p>Pada droop, frekuensi atau setpoint kecepatan turun secara terencana ketika keluaran daya meningkat. Karakteristik tersebut membantu unit-unit berbagi perubahan beban secara stabil. Pada isochronous, pengendali berusaha mempertahankan frekuensi tetap; ketika beberapa unit memakai mode ini secara paralel, diperlukan koordinasi pembagian beban agar masing-masing tidak saling mengoreksi. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Droop</strong> adalah perubahan frekuensi antara kondisi tanpa beban dan beban penuh, dinyatakan sebagai persentase frekuensi nominal. <strong>Isochronous</strong> adalah pengaturan yang mempertahankan frekuensi pada referensi. <strong>Δf</strong> adalah perubahan frekuensi dan <strong>ΔP</strong> adalah perubahan daya aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Droop persentase dapat dihitung dengan <strong>R = (f<sub>tanpa beban</sub> − f<sub>beban penuh</sub>) ÷ f<sub>nominal</sub> × 100%</strong>. Untuk respons mendekati linear, perubahan frekuensi pada fraksi beban x dapat diperkirakan sebagai <strong>Δf = R × f<sub>nominal</sub> × x</strong>, dengan R ditulis sebagai pecahan desimal. Nilai dan prosedur penyetelan harus mengikuti spesifikasi pengendali dan generator.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Generator 50 Hz dengan droop 4% memiliki perubahan frekuensi tanpa beban ke beban penuh sebesar 0,04 × 50 = 2 Hz. Pada setengah beban, penurunan terhadap kondisi tanpa beban diperkirakan 1 Hz, dengan asumsi karakteristik linear.</p>
<p><strong>Latihan:</strong> Generator 60 Hz memiliki droop 3%. Hitung perubahan frekuensi dari tanpa beban ke beban penuh, lalu tentukan perkiraan penurunannya pada seperempat beban dengan asumsi linear.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan merupakan gambaran karakteristik steady-state. Subbab ini tidak menguraikan pemodelan respons transien governor atau penyetelan parameter kendali.</p>
<h4>Keterkaitan</h4>
<p>Pemahaman droop membantu menentukan kombinasi unit base-load dan swing unit, serta menjelaskan mengapa beberapa unit droop dapat berbagi beban tanpa satu unit tunggal memegang kendali frekuensi secara isochronous.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan droop dengan kesalahan pengaturan atau menganggap mode isochronous selalu cocok untuk semua unit paralel. Mengabaikan kapasitas nominal saat menetapkan pembagian beban juga menghasilkan pembagian yang tidak proporsional.</p>
</details>

<details>
<summary><h3>D. Risiko Hunting pada Dua Unit Isochronous Tanpa Komunikasi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada interaksi koreksi governor ketika dua unit mencoba mempertahankan frekuensi yang sama tanpa koordinasi pembagian beban.</p>
<p><strong>Catatan:</strong> Subbab ini menjelaskan penyebab hunting, gejala yang dapat diamati, dan pendekatan pencegahan melalui rancangan sistem yang disetujui produsen.</p>
  <p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali mengapa dua pengendali isochronous tanpa mekanisme koordinasi dapat saling berlawanan dalam mengoreksi daya dan menimbulkan osilasi pembagian beban.</p>
<h4>Poin bahasan</h4>
<p>Jika dua unit mengukur frekuensi yang hampir sama dan masing-masing berusaha memperbaikinya secara independen, sedikit perbedaan pengukuran, respons, atau setelan dapat membuat satu unit menaikkan daya sementara unit lain menurunkannya. Koreksi berulang dapat menimbulkan hunting pada daya aktif dan frekuensi. Risiko bergantung pada rancangan pengendali, karakteristik mesin, dan kondisi sistem; komunikasi atau skema load sharing yang sesuai membantu mengoordinasikan respons. [S3] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Hunting</strong> adalah osilasi berulang pada variabel operasi, seperti daya aktif atau frekuensi, akibat interaksi kendali yang tidak cukup teredam. <strong>Ketidakseimbangan pembagian beban</strong> berarti keluaran daya unit tidak mengikuti target atau kapasitas relatifnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah daya aktif unit paralel memenuhi <strong>P<sub>total</sub> = ΣP<sub>i</sub></strong>. Untuk pemeriksaan operasi, amati tren P<sub>i</sub>, frekuensi, status komunikasi, dan alarm pengendali secara bersamaan. Pastikan hanya skema kendali yang dirancang dan disetujui yang digunakan untuk koordinasi; jangan mengubah setelan atau melepas jalur komunikasi saat unit berbeban tanpa prosedur operasi resmi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dua unit masing-masing berkapasitas 500 kW memasok total 600 kW. Target pembagian sama adalah 300 kW per unit. Jika pembacaan berubah berulang antara 340 kW dan 260 kW pada unit pertama, sementara unit kedua berubah berlawanan, pola itu menunjukkan pembagian yang berosilasi dan perlu diperiksa terhadap tren frekuensi, sinyal sharing, serta respons governor.</p>
<p><strong>Latihan:</strong> Dua unit berkapasitas sama menunjukkan keluaran yang berayun berlawanan, tetapi frekuensi rata-rata mendekati nominal. Sebutkan tiga data operasi yang perlu ditinjau sebelum menyimpulkan penyebabnya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak memberikan prosedur untuk memintas interlock, menonaktifkan proteksi, atau mengubah parameter kendali saat operasi. Diagnosis dan tindakan harus mengikuti prosedur pabrikan serta kewenangan operator yang berlaku.</p>
<h4>Keterkaitan</h4>
<p>Risiko hunting menjadi pertimbangan utama dalam pemilihan mode isochronous, rancangan load sharing line, dan kombinasi unit droop dengan satu unit pengatur frekuensi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap frekuensi rata-rata yang tampak stabil berarti pembagian beban juga stabil. Mengubah setelan satu unit tanpa memeriksa respons unit lain dapat memperburuk osilasi.</p>
</details>

<details>
<summary><h3>E. Kombinasi Unit Base-Load Droop dan Swing Unit Isochronous</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pembagian peran unit droop yang memasok beban dasar dan unit isochronous yang menyeimbangkan perubahan beban.</p>
<p><strong>Catatan:</strong> Subbab ini menguraikan cara kerja kombinasi tersebut, contoh perhitungan daya, serta batas operasi dan proteksi yang perlu diperhatikan.</p>
  <p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pembagian peran antara unit base-load dalam mode droop dan swing unit dalam mode isochronous tanpa menyamakan fungsi pengaturan daya aktif dengan pengaturan daya reaktif.</p>
<h4>Poin bahasan</h4>
<p>Unit base-load droop dapat diatur untuk memasok target daya tertentu, sementara swing unit isochronous mengoreksi selisih daya agar frekuensi tetap mendekati referensi. Kenaikan beban sistem yang tidak ditanggung unit base-load akan meningkatkan keluaran swing unit, selama kapasitasnya mencukupi. Pengaturan eksitasi tetap perlu dikoordinasikan untuk pembagian MVAR. Pemeriksaan proteksi daya balik juga relevan agar kondisi daya aktif mengalir menuju generator tidak diabaikan. [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Unit base-load</strong> adalah unit yang dioperasikan pada target daya aktif yang ditetapkan. <strong>Swing unit</strong> adalah unit yang menyerap perubahan selisih antara total beban dan keluaran unit lain, sekaligus mengatur frekuensi dalam konfigurasi ini. <strong>MVAR</strong> adalah satuan daya reaktif. <strong>ANSI 32</strong> merujuk pada fungsi proteksi daya arah, termasuk penerapan proteksi daya balik sesuai rancangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua unit, keseimbangan daya aktif dapat ditulis <strong>P<sub>beban</sub> = P<sub>base</sub> + P<sub>swing</sub></strong>, dengan mengabaikan rugi-rugi pada contoh sederhana. Karena itu, <strong>P<sub>swing</sub> = P<sub>beban</sub> − P<sub>base</sub></strong>. Prosedur konseptual: tetapkan target base-load sesuai batas operasi, pastikan swing unit berada pada mode dan rentang yang diizinkan, pantau frekuensi serta keluaran keduanya, lalu pastikan pembagian MVAR dan setelan proteksi telah diverifikasi oleh pihak berwenang.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Beban aktif total adalah 800 kW. Unit base-load diatur memasok 500 kW, sehingga swing unit memasok 800 − 500 = 300 kW. Jika beban naik menjadi 900 kW dan setpoint base-load tetap 500 kW, swing unit perlu memasok 900 − 500 = 400 kW, selama tidak melampaui batas operasinya.</p>
<p><strong>Latihan:</strong> Beban total 1.200 kW, sedangkan unit base-load memasok 750 kW. Hitung keluaran swing unit. Jika beban kemudian turun menjadi 1.050 kW dan setpoint base-load tidak berubah, hitung keluaran swing unit yang baru.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas islanding, pengaturan pembangkit berbasis jaringan utilitas, atau penyetelan rinci relai. Koordinasi MVAR, proteksi daya balik, serta batas operasi harus mengikuti studi sistem dan dokumentasi peralatan.</p>
<h4>Keterkaitan</h4>
<p>Kombinasi ini menerapkan perbedaan droop dan isochronous dalam pembagian peran. Keberhasilannya bergantung pada koordinasi load sharing, kemampuan swing unit, pengaturan eksitasi, dan proteksi generator.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap unit base-load selalu mempertahankan keluaran tepat pada setpoint tanpa mempertimbangkan karakteristik droop dan batas operasinya. Kesalahan lain adalah menyamakan daya aktif kW dengan daya reaktif MVAR atau mengabaikan koordinasi proteksi daya balik.</p>
</details>
</details>

<details><summary><h2>Bab 17: Arus Sirkulasi Antar Generator: Penyebab, Dampak Termal, dan Mitigasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arus sirkulasi fundamental akibat perbedaan tegangan dan pengaturan AVR, arus harmonisa ketiga pada netral yang terhubung paralel, pitch belitan 2/3, NGR, serta pemantauan arus netral. Pembahasan mengandaikan generator sinkron tiga fase yang bekerja paralel dan tersambung sesuai rancangan sistem.</p>

<details><summary><h3>A. Arus Sirkulasi Fundamental akibat Mismatch Tegangan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada beda tegangan internal generator paralel, lintasan arus sirkulasi, serta dampak pembagian MVAR dan pemanasan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana perbedaan magnitudo tegangan generator yang sudah tersinkron dapat menimbulkan arus reaktif sirkulasi, dan menghubungkannya dengan setelan AVR serta kemampuan termal generator.</p>
<h4>Poin bahasan</h4>
<p>Dengan frekuensi, urutan fase, dan sudut fase yang sesuai, beda magnitudo tegangan internal tetap dapat mendorong arus di antara generator. Arus ini terutama bersifat reaktif bila beda sudut fasor kecil dan impedansi dominan reaktif. Besarnya dipengaruhi impedansi sinkron atau impedansi ekivalen pada lintasan antarmesin. Perbedaan setelan tegangan tanpa koordinasi AVR dapat membuat satu unit memasok MVAR sementara unit lain menyerapnya. Arus sirkulasi menambah pemanasan belitan dan dapat membebani kemampuan arus generator. Penilaian harus memakai data nameplate, kurva kapabilitas, dan pengukuran saat operasi. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>E₁, E₂:</strong> tegangan internal per fase generator 1 dan 2. <strong>Z₁, Z₂:</strong> impedansi ekivalen per fase kedua generator pada kondisi analisis. <strong>Icir:</strong> arus sirkulasi yang mengalir dari unit dengan tegangan internal lebih tinggi menuju unit dengan tegangan internal lebih rendah. Fasor menyatakan magnitudo dan sudut; persamaan sederhana berikut menganggap sudut fasor sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua generator dengan beda sudut diabaikan, pendekatan arus sirkulasi per fase adalah Icir = (E₁ − E₂) / (Z₁ + Z₂). Jika impedansi terutama reaktif, arus tersebut terutama reaktif. Prosedur pemeriksaan: verifikasi kesamaan rasio tegangan dan sambungan trafo bila ada; ukur tegangan terminal tiap unit; periksa setelan, droop, dan respons AVR; bandingkan MVAR tiap unit; lalu sesuaikan setelan mengikuti prosedur pabrikan sambil mengawasi arus, suhu, dan batas operasi. Jangan mengubah setelan saat kondisi operasi tidak stabil.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dua generator memiliki tegangan internal per fase 6.350 V dan 6.300 V. Impedansi ekivalen masing-masing adalah j0,20 Ω dan j0,30 Ω. Dengan beda sudut diabaikan, besar arus sirkulasi adalah 50 V dibagi 0,50 Ω, yaitu 100 A per fase. Sifatnya reaktif karena impedansi total murni reaktif pada pendekatan ini. Nilai tersebut belum menyatakan apakah operasi aman; arus harus dibandingkan dengan rating, kondisi pendinginan, dan data pabrikan.</p>
<p><strong>Latihan:</strong> Dua unit memiliki beda tegangan internal per fase 36 V dan impedansi ekivalen masing-masing j0,15 Ω serta j0,25 Ω. Hitung besar pendekatan arus sirkulasi per fase, lalu jelaskan pengukuran apa yang perlu diperiksa sebelum mengoreksi AVR.</p>
<h4>Batas Cakupan</h4>
<p>Bahasan dibatasi pada arus sirkulasi akibat mismatch tegangan dan kaitannya dengan AVR serta pembagian MVAR. Sinkronisasi mencakup pemeriksaan tegangan, frekuensi, fase, urutan fase, lampu sinkronisasi, dan P.T. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Materi ini terkait dengan penyamaan tegangan sebelum pemaralelan, pengaturan pembagian MVAR, dan pemantauan arus generator. Arus sirkulasi fundamental berbeda dari arus harmonisa ketiga yang dibahas pada subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kesesuaian frekuensi dan fase otomatis menjamin pembagian MVAR seimbang; mengubah setelan AVR hanya berdasarkan satu pembacaan sesaat; dan menganggap semua arus reaktif yang terukur merupakan arus sirkulasi tanpa memeriksa beban serta konfigurasi sistem.</p>
</details>

<details><summary><h3>B. Harmonisa Ketiga dan Arus pada Netral Bersama</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada komponen urutan nol harmonisa triplen, hubungan netral paralel, dan jalur arus antarbelitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan mengapa harmonisa ketiga dapat bertambah pada titik netral bersama dan bagaimana arus netral perlu dinilai berdasarkan konfigurasi generator.</p>
<h4>Poin bahasan</h4>
<p>Harmonisa ketiga merupakan harmonisa triplen. Pada sistem tiga fase, komponen harmonisa ketiga antar fase dapat sefase, sehingga tidak saling meniadakan di titik netral sebagaimana komponen fundamental seimbang. Jika netral beberapa generator dihubungkan bersama, konfigurasi tersebut dapat menyediakan lintasan bagi arus sirkulasi harmonisa. Nilai dan jalurnya bergantung pada konstruksi belitan, pitch, impedansi urutan nol, pembumian, serta susunan konduktor netral. Arus netral yang tinggi dapat memanaskan konduktor, sambungan, dan belitan. Pengukuran serta penilaian harus mempertimbangkan spektrum harmonisa, bukan hanya nilai RMS total. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Triplen:</strong> harmonisa dengan nomor kelipatan tiga, seperti harmonisa ketiga dan kesembilan. <strong>I₃:</strong> komponen arus harmonisa ketiga. <strong>Iₙ:</strong> arus pada konduktor netral. <strong>Netral bersama:</strong> hubungan listrik antara titik netral generator yang diparalelkan sesuai rancangan. Arus harmonisa aktual ditentukan oleh sumber harmonisa dan impedansi lintasan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tiga arus harmonisa ketiga yang sama besar dan sefase di titik netral, pendekatan besar arus netral harmonisa ketiga adalah Iₙ,₃ = 3I₃. Ini merupakan kasus ideal; ketidakseimbangan dan impedansi jaringan dapat mengubah hasil pengukuran. Prosedur pemeriksaan meliputi identifikasi titik netral dan ikatan pembumian, pengukuran arus netral dengan alat yang sesuai, analisis spektrum, pemeriksaan pemanasan sambungan, serta pencocokan hasil dengan diagram satu garis dan batas pabrikan. Jangan memutus netral atau ikatan pembumian tanpa kajian rekayasa dan prosedur keselamatan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika masing-masing dari tiga fase memiliki arus harmonisa ketiga 4 A yang sefase di titik netral, pendekatan arus netral harmonisa ketiga adalah 3 × 4 A = 12 A. Angka ini hanya menggambarkan komponen ketiga pada kondisi ideal, bukan arus netral total yang mencakup fundamental atau harmonisa lain.</p>
<p><strong>Latihan:</strong> Tiga arus harmonisa ketiga fase masing-masing sebesar 2,5 A dan sefase. Hitung pendekatan arus netral komponen ketiga dan sebutkan dua pemeriksaan instalasi yang perlu dilakukan sebelum menyimpulkan penyebabnya.</p>
<h4>Batas Cakupan</h4>
<p>Bahasan berfokus pada harmonisa ketiga dan lintasan netral pada generator paralel. Tidak menetapkan ambang universal arus netral; nilai penerimaan harus mengacu pada rancangan, standar yang berlaku, dan petunjuk pabrikan. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Arus harmonisa ketiga dipengaruhi konstruksi belitan dan pitch pada subbab C serta konfigurasi netral dan NGR pada subbab D. Pemantauan kondisi ini dibahas lebih lanjut pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap arus fundamental seimbang berarti arus netral selalu nol; menyimpulkan seluruh arus netral berasal dari harmonisa ketiga; dan mengubah hubungan netral tanpa menilai sistem proteksi serta rancangan pembumian.</p>
</details>

<details><summary><h3>C. Pitch Belitan 2/3 untuk Menekan Harmonisa Ketiga</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada efek pitch belitan 2/3 terhadap gaya gerak listrik harmonisa ketiga dan pertimbangan rancangan generator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prinsip pemendekan pitch belitan menjadi 2/3 pitch penuh dan batas interpretasi manfaatnya terhadap harmonisa ketiga serta arus netral.</p>
<h4>Poin bahasan</h4>
<p>Pada belitan dengan pitch pendek, sisi kumparan tidak berjarak satu pitch kutub penuh. Pitch 2/3 berarti jarak sisi kumparan dua pertiga pitch penuh, setara dengan pemendekan listrik 60 derajat pada konstruksi yang dirujuk. Koefisien pitch harmonisa ke-n dapat dinyatakan sebagai kpn = cos(nε/2), dengan ε sudut pemendekan listrik. Untuk harmonisa ketiga dan ε = 60 derajat, kₚ₃ = cos 90 derajat = 0 pada model ideal. Pemendekan ini menekan komponen harmonisa ketiga pada tegangan induksi belitan, tetapi tidak dengan sendirinya menjamin arus netral nol dalam mesin nyata. Dampak terhadap komponen fundamental, faktor belitan, dan kinerja generator harus diperhitungkan dalam desain. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Pitch penuh:</strong> jarak kumparan satu pitch kutub. <strong>ε:</strong> sudut pemendekan pitch dalam derajat listrik. <strong>kpn:</strong> koefisien pitch untuk harmonisa ke-n. <strong>Harmonisa ketiga:</strong> komponen dengan frekuensi tiga kali frekuensi fundamental.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Koefisien pitch harmonisa ke-n adalah kpn = cos(nε/2). Untuk pitch 2/3, pemendekan terhadap pitch penuh adalah 1/3 × 180 derajat listrik, sehingga ε = 60 derajat listrik. Pada harmonisa ketiga, kp3 = cos(3 × 60/2) = cos 90 derajat = 0. Untuk fundamental, kp1 = cos 30 derajat, sekitar 0,866. Ini adalah faktor pitch saja; faktor distribusi dan detail rancangan belitan juga memengaruhi tegangan harmonisa serta fundamental.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Belitan pitch 2/3 memiliki ε = 60 derajat listrik. Faktor pitch fundamentalnya cos 30 derajat, sekitar 0,866, sedangkan faktor pitch harmonisa ketiganya cos 90 derajat, yaitu nol pada model ideal. Karena faktor distribusi tidak dihitung, nilai tersebut bukan prediksi lengkap keluaran mesin.</p>
<p><strong>Latihan:</strong> Belitan memiliki pemendekan 40 derajat listrik. Hitung faktor pitch fundamental dan harmonisa ketiganya menggunakan kpn = cos(nε/2), lalu jelaskan mengapa hasil faktor pitch saja belum cukup untuk menetapkan arus netral aktual.</p>
<h4>Batas Cakupan</h4>
<p>Bahasan menjelaskan prinsip faktor pitch, bukan prosedur rewinding atau perubahan konstruksi generator yang sudah beroperasi. Keputusan desain harus mengikuti data pabrikan dan analisis mesin. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Pitch belitan memengaruhi besarnya sumber tegangan harmonisa yang dapat mendorong arus pada rangkaian netral. Evaluasi tetap perlu digabungkan dengan konfigurasi netral, NGR, dan pengukuran harmonisa.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pitch 2/3 menghilangkan seluruh harmonisa; menyamakan faktor pitch dengan arus netral terukur; dan mengabaikan pengaruh faktor distribusi, impedansi, serta konstruksi aktual belitan.</p>
</details>

<details><summary><h3>D. NGR dan Pengaruhnya pada Rangkaian Netral</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada fungsi resistor pentanahan netral, batas pengaruhnya terhadap arus harmonisa, dan koordinasi proteksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan fungsi NGR dalam membatasi arus gangguan ke tanah dari mitigasi arus sirkulasi harmonisa ketiga di antara generator paralel.</p>
<h4>Poin bahasan</h4>
<p>NGR adalah resistor yang dipasang pada jalur pembumian titik netral menurut rancangan sistem. Fungsinya membatasi arus gangguan fase-ke-tanah dan membantu koordinasi deteksi gangguan. NGR bukan pengganti pengaturan AVR dan bukan solusi universal untuk arus sirkulasi harmonisa ketiga. Dampaknya terhadap arus netral ditentukan oleh letak pemasangan, hubungan netral antarmesin, dan lintasan arus yang tersedia. Pada sistem generator paralel, skema pembumian tiap unit harus dirancang sebagai satu sistem yang terkoordinasi. Rating NGR, peralatan pengukuran, dan elemen proteksi harus sesuai desain serta petunjuk pabrikan. [S2] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>NGR:</strong> neutral grounding resistor, yaitu resistor pembumian netral. <strong>Vₙ:</strong> tegangan netral-ke-tanah yang relevan untuk perhitungan rancangan. <strong>Rₙ:</strong> nilai resistansi NGR. <strong>I₍g₎:</strong> arus yang melalui NGR pada kondisi yang ditetapkan. Simbol ini tidak menyatakan bahwa arus harmonisa selalu mengalir melalui NGR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan resistif sederhana, arus melalui NGR dihitung dengan I₍g₎ = Vₙ / Rₙ. Nilai ini hanya berlaku untuk tegangan dan kondisi yang digunakan dalam rancangan; analisis sistem nyata perlu mempertimbangkan impedansi sumber, transformator, dan jalur gangguan. Prosedur peninjauan: cocokkan diagram satu garis dengan sambungan aktual; verifikasi rating kontinu dan durasi NGR; periksa kontinuitas sambungan serta sensor arus; dan pastikan proteksi gangguan tanah dikoordinasikan. Jangan memasang atau mengubah NGR hanya untuk mengatasi arus netral harmonisa tanpa studi sistem.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk tegangan netral-ke-tanah 120 V dan NGR 12 Ω, arus resistif sederhana adalah 120 V dibagi 12 Ω, yaitu 10 A. Ini merupakan hitungan arus pada kondisi yang diasumsikan, bukan penetapan rating NGR atau besarnya arus sirkulasi harmonisa.</p>
<p><strong>Latihan:</strong> Pada kondisi perhitungan yang ditetapkan, tegangan netral-ke-tanah adalah 150 V dan resistansi NGR 15 Ω. Hitung arus resistif sederhana dan sebutkan dua data tambahan yang harus diperiksa sebelum menilai kesesuaian NGR.</p>
<h4>Batas Cakupan</h4>
<p>Bahasan membatasi NGR pada fungsi pembumian netral dan hubungannya dengan pemantauan arus. Pemilihan rating dan skema pembumian memerlukan rancangan sistem serta koordinasi proteksi yang sesuai. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Skema NGR harus dibaca bersama konfigurasi netral pada subbab B dan sistem pengukuran arus netral pada subbab E. Pengendalian arus fundamental akibat mismatch tegangan dibahas pada subbab A.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap NGR selalu menghilangkan harmonisa ketiga; memakai persamaan arus sederhana tanpa memeriksa impedansi dan kondisi operasi; serta memodifikasi hubungan pembumian tanpa menilai proteksi gangguan tanah.</p>
</details>

<details><summary><h3>E. Pemantauan Arus Netral dan Tindakan Mitigasi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada metode pemantauan, interpretasi tren, pemeriksaan sebab, dan tindakan korektif yang aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pendekatan pemantauan yang membedakan arus netral fundamental, harmonisa, dan arus melalui NGR, serta mengarahkan tindakan mitigasi berdasarkan bukti pengukuran.</p>
<h4>Poin bahasan</h4>
<p>Pemantauan arus netral perlu mencatat konfigurasi generator, arus fase, MVAR, tegangan, status AVR, suhu, dan kondisi beban agar perubahan dapat ditafsirkan. Alat ukur true-RMS menunjukkan besaran gabungan, sedangkan analisis harmonisa membantu mengidentifikasi komponen ketiga. Sensor pada konduktor netral dan pada jalur NGR tidak selalu mengukur lintasan arus yang sama. Tren yang meningkat perlu ditindaklanjuti dengan pemeriksaan sambungan netral, kesesuaian setelan AVR, ketidakseimbangan, spektrum harmonisa, serta konfigurasi pembumian. Tindakan mitigasi harus mempertahankan perlindungan dan batas operasi pabrikan. [S1] [S2] [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p><strong>Nilai RMS:</strong> ukuran efektif arus, yang dapat mencakup fundamental dan harmonisa. <strong>Spektrum harmonisa:</strong> hasil penguraian besaran berkala menurut frekuensi komponennya. <strong>Tren:</strong> perubahan hasil ukur dari waktu ke waktu pada kondisi operasi yang dicatat. <strong>CT:</strong> transformator arus untuk pengukuran atau proteksi sesuai rating dan pemasangan yang dirancang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk komponen harmonisa yang berbeda frekuensi, nilai RMS gabungan ideal dihitung sebagai akar jumlah kuadrat komponen: Irms = √(I₁² + I₂² + I₃² + …). Prosedur pemantauan: catat kondisi operasi dan konfigurasi; ukur arus tiap fase, netral, serta NGR pada titik yang ditetapkan; rekam nilai RMS dan spektrum; bandingkan antarunit dan terhadap batas pabrikan; lalu periksa tren suhu dan koneksi. Jika ditemukan kenaikan, verifikasi alat ukur dan pemasangan sensor sebelum mengubah AVR, skema netral, atau proteksi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika arus fundamental 10 A dan harmonisa ketiga 3 A, dengan harmonisa lain diabaikan, nilai RMS gabungan adalah √(10² + 3²) A = √109 A, sekitar 10,44 A. Nilai ini tidak sama dengan penjumlahan aritmetika 13 A karena komponen berada pada frekuensi berbeda.</p>
<p><strong>Latihan:</strong> Hasil analisis menunjukkan arus fundamental 8 A dan harmonisa ketiga 6 A, dengan komponen lain diabaikan. Hitung nilai RMS gabungan dan usulkan dua data operasi yang harus dicatat untuk menilai apakah perubahan nilai tersebut terkait perubahan beban atau konfigurasi generator.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan ambang alarm universal, setelan relay, atau prosedur pengujian yang menggantikan instruksi pabrikan. Evaluasi dan tindakan harus dilakukan personel berwenang dengan prosedur keselamatan. Pembahasan tidak mencakup islanding.</p>
<h4>Keterkaitan</h4>
<p>Pemantauan melengkapi pemeriksaan mismatch tegangan dan pembagian MVAR, analisis harmonisa ketiga, pemilihan pitch belitan, serta evaluasi NGR. Saat penyambungan paralel, verifikasi tegangan, frekuensi, fase, dan urutan fase tetap diperlukan; lampu sinkronisasi atau P.T. digunakan sesuai rancangan sistem.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan pengukuran dari titik sensor yang berbeda seolah-olah mengukur lintasan yang sama; memakai nilai RMS saja untuk mendiagnosis harmonisa; mengubah AVR atau pembumian tanpa pencatatan kondisi; dan mengabaikan tren suhu serta batas pabrikan.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Relay Daya Balik (ANSI 32) dan Pencegahan Efek Motorisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja relay daya balik ANSI 32, motorisasi generator ketika torsi penggerak hilang, penentuan pickup dan tunda waktu, serta pengujian injeksi sekunder. Nilai setting akhir harus ditentukan dari data unit, sistem pengukuran, koordinasi proteksi, dan petunjuk pabrikan.</p>

<details>
<summary><h3>A. Mekanisme Motorisasi dan Aliran Daya Balik</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya adalah perubahan generator sinkron menjadi motor ketika masukan torsi prime mover tidak mencukupi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana aliran daya aktif berbalik dan mengapa kondisi tersebut dapat membahayakan prime mover.</p>
<h4>Poin bahasan</h4>
<p>Generator paralel menyerap daya aktif dari bus ketika torsi penggerak hilang atau turun cukup jauh. Medan magnet putar sistem tetap menjaga mesin sinkron berputar, sehingga mesin bertindak sebagai motor dan memberikan torsi kepada prime mover. Besarnya daya motorisasi bergantung pada jenis mesin serta kondisi operasinya. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Motorisasi adalah operasi generator sinkron yang menyerap daya aktif untuk mempertahankan putaran dan menyuplai torsi mekanis ke prime mover. Gunakan konvensi daya aktif positif untuk ekspor dari generator ke bus; daya terukur negatif berarti impor dari bus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk daya aktif tiga fasa seimbang, P = √3 × VLL × IL × cos φ, dengan P dalam watt, VLL tegangan antarfasa, IL arus saluran, dan cos φ faktor daya. Torsi elektromagnetik dapat diperkirakan dengan T = Pmek / ω, dengan Pmek daya mekanis dan ω kecepatan sudut dalam radian per sekon. Saat mendeteksi daya aktif negatif, relay membandingkan nilai terukur dengan pickup sesuai arah daya yang disetel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Generator berdaya nominal 10 MW mengalami impor daya aktif 0,5 MW. Daya yang diserap adalah 0,5 ÷ 10 × 100% = 5% dari rating nominal. Angka ini menunjukkan arah dan tingkat impor, tetapi keputusan trip tetap mengikuti pickup dan waktu yang telah dikoordinasikan. Latihan: hitung persentase daya balik bila unit 8 MW mengimpor 0,24 MW.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada motorisasi dan proteksi daya balik generator paralel. Pembahasan tidak mencakup islanding, desain prime mover, atau analisis rinci kestabilan sistem tenaga.</p>
<h4>Keterkaitan</h4>
<p>Mekanisme ini menjadi dasar pemahaman karakteristik daya balik, pemilihan pickup relay ANSI 32, dan evaluasi respons saat pengujian.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap penurunan daya ekspor sebagai motorisasi. Penurunan ekspor belum tentu berarti daya telah berbalik; tanda dan arah daya aktif harus diverifikasi dengan polaritas transformator arus dan transformator tegangan yang benar.</p>
</details>

<details>
<summary><h3>B. Daya Motorisasi Tipikal Berdasarkan Jenis Prime Mover</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya adalah penggunaan kisaran daya motorisasi tipikal sebagai informasi awal, bukan sebagai setting universal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi kisaran daya yang mungkin diserap generator ketika prime mover tidak lagi menghasilkan torsi penggerak yang memadai.</p>
<h4>Poin bahasan</h4>
<p>Kisaran tipikal daya motorisasi terhadap daya nominal generator adalah turbin uap 0,5%–3%, diesel 5%–15%, hidro 0,2%–2%, dan turbin gas 20%–50%. Kisaran ini merupakan panduan awal; nilai aktual bergantung pada rancangan unit, kondisi mekanis, sistem bantu, serta data pabrikan. Gunakan data unit dan studi proteksi sebelum menetapkan pickup. [S1] [S2] [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Pmotorisasi adalah daya aktif yang diserap saat mesin bekerja sebagai motor. Prated adalah rating daya aktif generator yang menjadi basis persentase. Persentase daya motorisasi = Pmotorisasi ÷ Prated × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengubah kisaran persentase menjadi daya: Pmotorisasi = persentase × Prated. Gunakan basis rating yang sama saat membandingkan data, misalnya MW generator pada kondisi operasi yang ditentukan. Verifikasi nilai hasil terhadap data pabrikan dan kemampuan relay mengukur daya kecil dengan akurat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Generator turbin uap berdaya 20 MW memiliki kisaran tipikal 0,5%–3%. Batas kisaran dayanya adalah 0,005 × 20 = 0,1 MW dan 0,03 × 20 = 0,6 MW. Latihan: tentukan kisaran daya motorisasi tipikal untuk generator hidro 15 MW dengan rentang 0,2%–2%.</p>
<h4>Batas Cakupan</h4>
<p>Kisaran tersebut tidak menggantikan pengujian atau petunjuk pabrikan dan tidak boleh diterapkan langsung sebagai setting relay. Bab ini tidak membahas islanding maupun analisis rinci konsumsi daya bantu.</p>
<h4>Keterkaitan</h4>
<p>Perkiraan daya motorisasi membantu membentuk rentang awal pickup. Rentang tersebut selanjutnya perlu diperiksa terhadap sensitivitas pengukuran, kondisi operasi, dan kebutuhan koordinasi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap angka tipikal berlaku sama untuk semua unit dalam satu kategori prime mover. Menggunakan persentase tanpa memastikan basis rating dan konvensi arah daya juga dapat menghasilkan setting yang tidak tepat.</p>
</details>

<details>
<summary><h3>C. Penentuan Pickup Relay Daya Balik ANSI 32</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya adalah memilih ambang daya balik yang dapat mendeteksi kondisi berbahaya tanpa menyebabkan operasi keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami pertimbangan teknis dalam menetapkan pickup daya balik berdasarkan kebutuhan unit dan pengukuran relay.</p>
<h4>Poin bahasan</h4>
<p>IEEE C37.102-2023 menjadi acuan proteksi generator, tetapi pickup bukan satu angka universal untuk semua unit. Penentuan harus mempertimbangkan karakteristik prime mover, daya motorisasi yang diperkirakan, akurasi pengukuran, kondisi operasi, rasio dan polaritas transformator instrumen, serta rekomendasi pabrikan. [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Pickup adalah ambang operasi daya balik yang digunakan fungsi ANSI 32. Satuan setting dapat berupa watt, kilowatt, megawatt, atau persentase daya nominal, sesuai cara relay dan dokumen setting menyatakan nilai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dengan memperoleh data daya motorisasi dan rating unit. Nyatakan perkiraan daya balik sebagai persentase rating, kemudian konversikan ke satuan yang dipakai relay. Verifikasi basis pengukuran, rasio transformator instrumen, arah daya, rentang pengukuran, dan kriteria pabrikan. Pastikan pickup berada di atas kondisi impor normal yang mungkin terjadi dan cukup sensitif terhadap motorisasi yang perlu dideteksi. Tetapkan hasil melalui studi koordinasi dan uji fungsi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Generator 10 MW memiliki pickup awal 2% dari rating. Nilainya 0,02 × 10 = 0,2 MW atau 200 kW daya balik. Angka ini hanya contoh perhitungan, bukan rekomendasi setting untuk semua unit. Latihan: hitung pickup sebesar 1,5% untuk generator berdaya 12 MW.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan setting operasional dan tidak menggantikan kajian proteksi unit. Pembahasan tidak mencakup islanding.</p>
<h4>Keterkaitan</h4>
<p>Pickup digunakan bersama tunda waktu untuk menentukan respons relay. Keduanya perlu diperiksa melalui pengujian injeksi sekunder dan validasi sistem pengukuran.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin pickup dari unit lain hanya karena daya nominal atau jenis prime mover tampak serupa. Mengabaikan polaritas transformator arus dapat menyebabkan relay salah mengenali arah daya.</p>
</details>

<details>
<summary><h3>D. Tunda Waktu dan Pembedaan dari Directional Overcurrent</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya adalah koordinasi waktu ANSI 32 serta perbedaan prinsip pengukuran dengan proteksi arus lebih terarah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi tunda waktu dan membedakan pengukuran daya aktif berarah dari pengukuran arus berarah.</p>
<h4>Poin bahasan</h4>
<p>Tunda waktu membantu mencegah trip akibat kondisi transien atau perubahan sesaat, sementara waktu aktual harus diselaraskan dengan respons prime mover, kondisi unit, dan koordinasi proteksi. Fungsi ANSI 32 menilai arah serta besar daya aktif; directional overcurrent menilai arus yang melampaui ambang dan arah arus. ANSI 32 bukan pengganti fungsi arus lebih terarah. [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Tunda waktu adalah durasi yang disetel sebelum perintah trip diberikan setelah kondisi pickup terpenuhi sesuai logika relay. Directional overcurrent menggabungkan elemen arus lebih dengan elemen arah; ANSI 32 beroperasi berdasarkan daya aktif berarah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi dasar dapat dinyatakan sebagai kondisi operasi saat daya balik melampaui pickup secara berkesinambungan selama tunda waktu yang disetel. Pastikan logika relay, pembatasan waktu, reset timer, dan keluaran trip mengikuti dokumen pabrikan. Pilih waktu berdasarkan studi koordinasi, kebutuhan prime mover, dan pengujian, bukan dengan menyalin angka generik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu uji memverifikasi bahwa daya balik melampaui pickup selama 2,5 sekon dan setelan tunda waktu yang sedang dievaluasi adalah 3 sekon, elemen tunda waktu tersebut belum mencapai batas operasi pada saat uji berakhir. Latihan: jelaskan perbedaan besaran utama yang dinilai ANSI 32 dan directional overcurrent.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan angka tunda waktu untuk unit tertentu. Pembahasan tentang proteksi arus lebih hanya untuk membedakan prinsip, bukan merancang koordinasi lengkap.</p>
<h4>Keterkaitan</h4>
<p>Tunda waktu melengkapi pickup. Keduanya diuji untuk memastikan kondisi daya balik yang relevan menghasilkan respons yang diharapkan tanpa trip akibat perubahan singkat.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan daya balik dengan arus lebih terarah. Arus saja tidak menyatakan besar daya aktif, karena tegangan, faktor daya, dan arah daya turut menentukan pengukuran ANSI 32.</p>
</details>

<details>
<summary><h3>E. Pengujian Injeksi Sekunder Relay ANSI 32</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya adalah pemeriksaan fungsi relay melalui injeksi sinyal sekunder menggunakan prosedur aman dan dokumen pengujian yang disetujui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa arah daya, pickup, tunda waktu, indikasi, dan keluaran trip relay tanpa menginjeksikan daya primer ke generator.</p>
<h4>Poin bahasan</h4>
<p>Pengujian harus memeriksa konfigurasi relay, polaritas dan penetapan kanal tegangan serta arus, arah daya, nilai pickup, tunda waktu, alarm, dan kontak keluaran. Gunakan prosedur keselamatan, penghambatan trip yang disetujui bila diperlukan, serta pemulihan seluruh rangkaian setelah pengujian. [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Injeksi sekunder adalah pemberian sinyal uji pada masukan sekunder relay untuk memeriksa respons elemen proteksi. V dan I adalah nilai sinyal uji, φ adalah sudut antara tegangan dan arus, dan t adalah waktu operasi yang tercatat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa dokumen setting dan diagram sebelum menghubungkan alat uji. Pastikan relay membaca arah aliran daya yang benar. Dengan alat uji yang sesuai, berikan kondisi uji pada arah daya balik, naikkan besaran daya aktif secara bertahap menuju pickup, lalu catat respons elemen. Uji kembali dengan kondisi yang tidak memenuhi arah operasi. Untuk pemeriksaan waktu, terapkan kondisi pickup dan ukur waktu hingga perubahan keluaran yang ditetapkan. Bandingkan hasil dengan toleransi pabrikan dan kriteria uji yang disetujui. Setelah selesai, pulihkan konfigurasi normal dan verifikasi status rangkaian trip.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada uji elemen berwaktu, kondisi pickup diterapkan selama 2,8 sekon dengan tunda waktu uji 3,0 sekon. Bila tidak ada pemicu keluaran sebelum 3,0 sekon, hasil tersebut sesuai dengan perilaku dasar tunda waktu, dengan tetap memperhitungkan toleransi relay dan alat uji. Latihan: susun tiga pemeriksaan yang dapat memastikan elemen tidak bekerja pada arah daya yang salah.</p>
<h4>Batas Cakupan</h4>
<p>Uraian ini tidak memberikan instruksi untuk memodifikasi rangkaian bertegangan atau mengoperasikan unit saat pengujian. Pengujian harus dilaksanakan oleh personel kompeten sesuai prosedur fasilitas dan pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Hasil uji memvalidasi setting pickup dan tunda waktu serta membantu memastikan bahwa pengukuran arah daya telah dipetakan dengan benar.</p>
<h4>Kesalahan umum</h4>
<p>Menguji nilai pickup tetapi tidak menguji arah daya, waktu operasi, logika keluaran, dan pemulihan rangkaian. Mengabaikan rasio atau polaritas masukan juga dapat membuat hasil uji tampak benar padahal pengukuran tidak mewakili konfigurasi operasi.</p>
</details>

<details>
<summary><h3>F. Integrasi Proteksi, Verifikasi, dan Batas Penerapan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknisnya adalah menyatukan data motorisasi, setting relay, pengujian, dan dokumentasi untuk mencegah dampak operasi sebagai motor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun langkah verifikasi yang menghubungkan karakteristik prime mover dengan penerapan dan pemeliharaan fungsi ANSI 32.</p>
<h4>Poin bahasan</h4>
<p>Evaluasi proteksi mencakup data prime mover, rating generator, kisaran daya motorisasi, setting pickup dan tunda waktu, pemetaan pengukuran, logika trip, serta bukti pengujian. Dokumentasikan asumsi dan sumber setting; tinjau kembali bila konfigurasi unit atau sistem proteksi berubah. [S1] [S2] [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Verifikasi adalah pembandingan antara rancangan, konfigurasi relay, dan hasil uji untuk memastikan fungsi bekerja sesuai kriteria. Rekaman uji memuat nilai setting, kondisi uji, hasil ukur, waktu operasi, status keluaran, tanggal, dan identitas peralatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun lembar pemeriksaan yang mencatat rating unit, kisaran motorisasi, pickup dalam satuan relay dan persentase rating, tunda waktu, arah daya, serta toleransi uji. Cocokkan data dengan dokumen pabrikan dan studi koordinasi. Lakukan pengujian injeksi sekunder sesuai prosedur, catat hasil aktual, selidiki penyimpangan, dan pastikan pemulihan rangkaian sebelum unit dikembalikan ke layanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk generator 5 MW dengan pickup 1% rating, nilai pickup setara dengan 0,01 × 5 = 0,05 MW atau 50 kW. Catatan commissioning memuat nilai tersebut bersama basis rating, polaritas, tunda waktu yang disetujui, dan hasil uji aktual. Latihan: sebutkan data yang perlu ditinjau ulang setelah penggantian relay ANSI 32.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini membahas relay daya balik dan pencegahan efek motorisasi pada generator paralel. Sinkronisasi, lampu sinkronisasi atau P.T., serta pembagian beban MW dan MVAR hanya disebut sebagai konteks terkait; islanding tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Proteksi ANSI 32 melengkapi pembahasan sinkronisasi dan pembagian beban dalam operasi paralel. Pemahaman arah daya dan hasil pengujian membantu menjaga kesesuaian antara kondisi operasi dan konfigurasi proteksi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pengujian berhasil hanya karena relay menunjukkan indikasi pickup. Pengujian juga perlu memeriksa arah, waktu, keluaran trip, konsistensi konfigurasi, dan pemulihan sistem; hasilnya harus terdokumentasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Koordinasi Proteksi Kehilangan Eksitasi (ANSI 40) dan Ketidakseimbangan Arus (ANSI 46)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip proteksi ANSI 40 dan ANSI 46 pada generator sinkron yang beroperasi paralel. Nilai setting akhir harus mengikuti data mesin, karakteristik rele, studi sistem, serta petunjuk pabrikan; contoh numerik di bawah bersifat ilustratif.</p>

<details><summary><h3>A. Dasar Lintasan Impedansi Kehilangan Eksitasi pada Bidang R-X</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada perubahan impedansi terukur ketika eksitasi generator menurun atau hilang.</p>
<p><strong>Catatan:</strong> Menghubungkan kondisi medan rotor dengan pengukuran impedansi rele ANSI 40 dan lintasan pada bidang R-X.</p>
  <p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa kehilangan eksitasi dapat membuat impedansi yang terlihat dari terminal generator bergerak ke wilayah operasi rele.</p>
<h4>Poin bahasan</h4>
<p>Impedansi terukur diperoleh dari besaran tegangan dan arus yang dipasok ke rele. Saat eksitasi melemah, pertukaran daya reaktif dan kondisi elektromagnetik mesin berubah; lintasan impedansi dapat memasuki karakteristik mho offset. Lokasi dan arah lintasan bergantung pada mesin, titik operasi, transformator tegangan, serta rangkaian ukur. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>R adalah komponen resistif impedansi, X adalah komponen reaktif, Z adalah impedansi kompleks, V adalah tegangan, dan I adalah arus. Bidang R-X menempatkan R pada sumbu mendatar dan X pada sumbu tegak. ANSI 40 adalah fungsi proteksi kehilangan eksitasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Impedansi semu dapat dinyatakan sebagai Z = V/I untuk besaran yang sesuai dengan koneksi rele. Basis impedansi tiga fase adalah Z<sub>base</sub> = V<sub>LL</sub><sup>2</sup>/S<sub>3φ</sub>. Sebelum membaca lintasan, pastikan rasio dan polaritas transformator arus serta tegangan, skala sekunder, dan konvensi tanda daya reaktif sudah benar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk generator 13,8 kV dan 100 MVA, Z<sub>base</sub> = 13,8<sup>2</sup>/100 = 1,9044 Ω. Nilai ini menjadi basis konversi impedansi per-unit; nilai tersebut bukan setting rele. Latihan: hitung Z<sub>base</sub> generator 11 kV, 50 MVA, lalu jelaskan data apa yang diperlukan sebelum menetapkan zona ANSI 40.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menetapkan setting universal dan tidak membahas studi lengkap stabilitas sistem. Islanding tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Interpretasi lintasan R-X menjadi dasar pemilihan zona pada subbab B serta pembeda gangguan eksitasi dari ayunan daya pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua generator memiliki lintasan impedansi dan arah gerak yang sama, atau menerapkan impedansi basis tanpa memastikan konsistensi sisi primer dan sekunder.</p>
</details>

<details><summary><h3>B. Koordinasi Offset Mho Zone 1 dan Zone 2 ANSI 40</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada cakupan, waktu tunda, dan koordinasi dua zona karakteristik offset mho.</p>
<p><strong>Catatan:</strong> Menyusun pendekatan setting berbasis data mesin dan studi lintasan impedansi, bukan memakai angka generik sebagai aturan.</p>
  <p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami fungsi zona pertama dan kedua serta alasan penggunaan offset dan penundaan waktu yang terkoordinasi.</p>
<h4>Poin bahasan</h4>
<p>Karakteristik offset mho umumnya digunakan untuk mendeteksi lintasan impedansi yang berkaitan dengan kehilangan eksitasi. Zone 1 dapat disetel untuk respons lebih cepat pada kondisi yang didefinisikan studi; Zone 2 dapat memberi cakupan tambahan dengan penundaan yang sesuai. Bentuk, arah, cakupan, logika, dan waktu operasi harus diperiksa terhadap kemampuan generator serta skenario operasi paralel. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Zone 1 dan Zone 2 adalah zona pengukuran impedansi dengan karakteristik dan logika operasi masing-masing. Offset adalah pergeseran karakteristik mho terhadap titik asal bidang R-X. T<sub>1</sub> dan T<sub>2</sub> menyatakan waktu tunda zona terkait.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tidak ada satu rumus setting yang berlaku untuk semua unit. Prosedur rekayasa: kumpulkan reaktansi dan data generator, hitung impedansi basis, verifikasi polaritas serta koneksi ukur, plot lintasan operasi dan karakteristik rele, lalu uji cakupan dan koordinasi waktu untuk kedua zona. Pastikan logika trip sesuai filosofi proteksi unit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika impedansi basis sebuah unit adalah 1,9044 Ω, maka impedansi primer 0,50 Ω setara 0,50/1,9044 = 0,2626 per-unit. Konversi ini hanya menunjukkan skala; tidak menetapkan jangkauan zona. Latihan: untuk unit dengan Z<sub>base</sub> 2,00 Ω, konversikan impedansi 0,80 Ω ke per-unit dan susun tiga pemeriksaan sebelum zona mho disetujui.</p>
<h4>Batas Cakupan</h4>
<p>Nilai jangkauan, offset, dan waktu tidak diberikan sebagai rekomendasi setting. Islanding tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Setting ANSI 40 harus mempertimbangkan operasi paralel dan tetap terkoordinasi dengan alarm, trip, serta proteksi lain yang relevan.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin setting dari generator lain tanpa membandingkan impedansi mesin, rasio transformator ukur, karakteristik rele, dan hasil studi.</p>
</details>

<details><summary><h3>C. ANSI 46 dan Batas Pemanasan Rotor akibat Arus Urutan Negatif</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada arus urutan negatif I<sub>2</sub>, pemanasan rotor, dan batas termal I<sub>2</sub><sup>2</sup>·t.</p>
<p><strong>Catatan:</strong> Menguraikan cara rele ANSI 46 mengawasi ketidakseimbangan arus dan mengoordinasikan respons terhadap kemampuan termal mesin.</p>
  <p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan arus urutan negatif dengan pemanasan rotor serta penggunaan batas integral termal dalam proteksi.</p>
<h4>Poin bahasan</h4>
<p>Ketidakseimbangan arus stator menghasilkan komponen urutan negatif. Medan urutan negatif berputar relatif terhadap rotor dan dapat menimbulkan arus serta pemanasan pada bagian rotor. Batas kemampuan umumnya dinyatakan melalui konstanta termal mesin dan karakteristik arus urutan negatif; data pabrikan harus menjadi acuan. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>I<sub>2</sub> adalah komponen arus urutan negatif, biasanya dinyatakan dalam per-unit dari arus nominal. K adalah konstanta batas termal yang dalam contoh dapat dinyatakan dalam per-unit kuadrat detik. I<sub>2</sub><sup>2</sup>·t adalah ukuran akumulasi termal pada kondisi arus konstan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk arus konstan, pemeriksaan sederhana memakai I<sub>2</sub><sup>2</sup>·t ≤ K. Maka waktu teoritis hingga mencapai batas ialah t = K/I<sub>2</sub><sup>2</sup>, dengan syarat satuan dan kurva cocok dengan definisi pabrikan. Untuk arus berubah, rele dapat mengintegrasikan akumulasi termal berdasarkan algoritmanya; jangan mengganti karakteristik pabrikan dengan pendekatan arus konstan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan asumsi ilustratif K = 10 per-unit kuadrat detik dan I<sub>2</sub> konstan 0,15 per-unit, t = 10/(0,15<sup>2</sup>) = 444,44 detik. Angka K ini hanya untuk latihan, bukan batas generator tertentu. Latihan: gunakan K ilustratif 8 per-unit kuadrat detik dan I<sub>2</sub> konstan 0,20 per-unit untuk menghitung waktu teoritis hingga batas termal.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menggantikan kurva pemanasan-pendinginan, batas kontinu, atau data nameplate pabrikan. Islanding tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>ANSI 46 melengkapi ANSI 40: fungsi pertama mengawasi ketidakseimbangan arus dan dampak termalnya, sedangkan ANSI 40 mengawasi kondisi kehilangan eksitasi melalui besaran impedansi.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai I<sub>2</sub> tanpa basis arus yang benar, mengabaikan riwayat pemanasan, atau menganggap nilai K ilustratif berlaku bagi semua rotor.</p>
</details>

<details><summary><h3>D. Koordinasi Alarm dan Trip saat Generator Beroperasi Paralel</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada urutan respons operator dan proteksi saat ANSI 40 atau ANSI 46 mendeteksi kondisi abnormal.</p>
<p><strong>Catatan:</strong> Membedakan alarm sebagai peringatan dari trip sebagai tindakan proteksi, dengan mempertimbangkan beban aktif dan reaktif bersama.</p>
  <p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun kerangka koordinasi alarm dan trip yang mempertimbangkan waktu respons rele, batas mesin, serta keadaan operasi paralel.</p>
<h4>Poin bahasan</h4>
<p>Alarm dapat memberi kesempatan untuk memeriksa indikasi eksitasi, tegangan, arus, dan pembagian MW serta MVAR. Trip harus mengikuti logika proteksi yang disetujui dan batas termal atau operasi mesin; alarm tidak boleh menunda trip yang diwajibkan oleh kondisi berbahaya. Verifikasi koordinasi mencakup waktu, keluaran rele, pemutus, interlock, dan prosedur operator. [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Alarm adalah sinyal peringatan tanpa perintah pemisahan langsung. Trip adalah perintah proteksi untuk membuka pemutus sesuai filosofi unit. MW menunjukkan daya aktif, sedangkan MVAR menunjukkan daya reaktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur koordinasi: tentukan kondisi pemicu; tetapkan ambang alarm dan tindakan operator berdasarkan studi; tetapkan logika trip dan waktu berdasarkan kemampuan mesin; periksa koordinasi dengan fungsi proteksi terkait; lakukan pengujian injeksi sekunder dan uji logika sesuai prosedur keselamatan. Untuk ANSI 46, evaluasi akumulasi termal; untuk ANSI 40, evaluasi lintasan dan waktu operasi tiap zona.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika generator memasok 8 MW dan 3 MVAR, besar daya semunya adalah √(8<sup>2</sup> + 3<sup>2</sup>) = √73 = 8,54 MVA. Besaran ini membantu pemeriksaan kondisi beban, tetapi tidak menentukan ambang alarm atau trip. Latihan: generator memasok 6 MW dan 8 MVAR; hitung daya semu dan jelaskan mengapa hasil itu saja belum cukup untuk menentukan setting ANSI 40 atau ANSI 46.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menetapkan prosedur switching spesifik lokasi dan tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Koordinasi alarm dan trip menggunakan hasil analisis zona ANSI 40 dari subbab B serta batas termal ANSI 46 dari subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan alarm dengan trip, atau menetapkan penundaan yang membuat proteksi melampaui batas termal dan kemampuan operasi generator.</p>
</details>

<details><summary><h3>E. Membedakan Kehilangan Eksitasi dari Ayunan Daya Stabil</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada perubahan lintasan impedansi dan bukti pendukung untuk membedakan kehilangan eksitasi dari ayunan daya stabil.</p>
<p><strong>Catatan:</strong> Menghindari trip yang tidak tepat dengan menilai dinamika lintasan, status eksitasi, daya reaktif, dan respons rele secara terpadu.</p>
  <p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali bahwa lintasan impedansi sesaat yang mendekati zona proteksi tidak dengan sendirinya membuktikan kehilangan eksitasi.</p>
<h4>Poin bahasan</h4>
<p>Ayunan daya stabil dapat menyebabkan perubahan tegangan, arus, sudut, dan impedansi terukur yang berosilasi. Kehilangan eksitasi umumnya ditelaah melalui lintasan R-X, kondisi tegangan dan arus, respons daya reaktif, serta status sistem eksitasi. Waktu lintasan, arah gerak, dan elemen supervisi dapat membantu membedakan keadaan, tetapi keputusan harus mengikuti studi dan filosofi proteksi yang telah diuji. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Ayunan daya stabil adalah osilasi keadaan sistem yang tetap mempertahankan sinkronisme. Lintasan impedansi adalah urutan titik impedansi terukur terhadap waktu. Supervisi adalah logika tambahan yang mengizinkan atau menahan operasi elemen rele sesuai kriteria desain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rekaman gangguan dengan cap waktu untuk membandingkan lintasan Z(t), tegangan, arus, MW, MVAR, dan sinyal eksitasi. Periksa apakah lintasan hanya melintasi zona sesaat atau memenuhi logika operasi yang dirancang. Evaluasi fungsi power swing blocking atau supervisi lain hanya jika tersedia dan tervalidasi pada rele; jangan menganggapnya selalu aktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam rekaman ilustratif, impedansi terukur berada di dalam zona karakteristik selama 0,12 detik, sedangkan waktu tunda zona yang diasumsikan untuk latihan adalah 0,30 detik. Durasi itu lebih singkat 0,18 detik daripada waktu tunda, sehingga elemen bertunda tersebut tidak mencapai waktu operasi pada asumsi ini. Latihan: gunakan lintasan yang berada di zona selama 0,40 detik dengan waktu tunda 0,30 detik; tentukan apakah syarat waktu terpenuhi dan sebutkan dua bukti lain yang perlu diperiksa sebelum menyimpulkan kehilangan eksitasi.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak menggantikan analisis stabilitas, evaluasi rekaman gangguan, atau kajian setelan rele. Islanding tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan yang benar mengurangi risiko salah operasi dan melengkapi koordinasi ANSI 40, ANSI 46, alarm, serta trip pada subbab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan kehilangan eksitasi hanya dari satu sampel impedansi, mengabaikan waktu tunda, atau menahan proteksi tanpa dasar desain dan validasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Gangguan Sinkronisasi, Fenomena Out-of-Step, dan Pole Slipping (ANSI 78)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas respons dinamis generator sinkron terhadap gangguan dan kehilangan stabilitas sudut, termasuk prinsip deteksi out-of-step ANSI 78 serta pertimbangan pemutusan breaker. Nilai proteksi dan prosedur operasi harus ditetapkan berdasarkan studi sistem, karakteristik mesin, dan dokumentasi pabrikan.</p>

<details><summary><h3>A. Persamaan Ayunan dan Dinamika Sudut Rotor</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada hubungan ketakseimbangan daya dengan percepatan rotor selama dan setelah gangguan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan persamaan ayunan, notasi sudut rotor, dan makna fisik percepatan serta perlambatan rotor pada generator sinkron yang terhubung paralel.</p>
<h4>Poin bahasan</h4>
<p>Persamaan ayunan menyatakan bahwa selisih daya mekanis masukan dan daya listrik keluaran mengubah kecepatan serta sudut rotor. Analisis lazim memakai model rotor koheren dan besaran per unit, dengan asumsi yang harus dinyatakan, seperti tegangan terminal atau tegangan internal yang dianggap konstan. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p>δ adalah sudut rotor listrik terhadap referensi medan putar sinkron, dalam radian listrik. Pm adalah daya mekanis masukan per unit, Pe adalah daya listrik keluaran per unit, H adalah konstanta inersia dalam detik, dan ωs adalah kecepatan sudut listrik sinkron dalam radian per detik. Persamaan mengabaikan redaman bila suku redaman tidak ditambahkan secara eksplisit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam bentuk per unit, persamaan ayunan tanpa redaman ialah (2H/ωs) d²δ/dt² = Pm − Pe. Dengan koefisien redaman D, bentuk yang diperluas dapat ditulis (2H/ωs) d²δ/dt² + D dδ/dt = Pm − Pe. Prosedurnya: tentukan kondisi operasi awal, tetapkan kurva Pe terhadap δ sebelum dan sesudah gangguan, lalu hitung percepatan rotor dari selisih Pm dan Pe pada setiap tahap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator 60 Hz memiliki H = 5 s. Maka ωs = 2π × 60 = 376,99 rad/s. Jika selama gangguan Pm − Pe = 0,20 per unit dan D diabaikan, percepatan sudut adalah (376,99/(2 × 5)) × 0,20 = 7,54 rad/s². Nilai ini adalah percepatan sudut listrik, bukan percepatan mekanis dalam putaran per menit.</p>
<p>Latihan: Generator 50 Hz memiliki H = 4 s. Saat gangguan, Pm − Pe = 0,15 per unit. Hitung percepatan sudut listrik dengan redaman diabaikan.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan ini tidak dengan sendirinya menentukan setelan relay atau menjamin kestabilan. Pemodelan rinci dapat memerlukan dinamika eksitasi, governor, redaman, jaringan, serta model mesin yang lebih lengkap. Pembahasan tidak mencakup islanding.</p>
<h4>Keterkaitan</h4>
<p>Persamaan ayunan menjadi dasar perhitungan kriteria luas sama pada subbab B dan menjelaskan mengapa ketakseimbangan daya saat gangguan memicu osilasi torsi elektromagnetik yang dibahas pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur sudut listrik dengan sudut mekanis tanpa memperhitungkan jumlah pasangan kutub; memakai H seolah-olah satuan energi; atau menganggap Pm langsung berubah seketika mengikuti Pe saat terjadi gangguan.</p>
</details>

<details><summary><h3>B. Kriteria Luas Sama pada Gangguan Busbar Paralel</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada percepatan dan perlambatan rotor ketika gangguan pada busbar mengubah kemampuan transfer daya generator paralel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan kriteria luas sama untuk menjelaskan syarat kestabilan transien pada gangguan busbar paralel dalam model sederhana.</p>
<h4>Poin bahasan</h4>
<p>Ketika gangguan busbar menurunkan daya listrik yang dapat disalurkan, daya mekanis yang tersisa mempercepat rotor. Setelah gangguan dibersihkan, daya listrik dapat melampaui daya mekanis dan memperlambat rotor. Kriteria luas sama membandingkan energi percepatan dan perlambatan pada kurva daya-sudut, dengan asumsi model klasik dan kondisi pascagangguan yang terdefinisi. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>δ0 adalah sudut rotor awal, δc adalah sudut saat gangguan dibersihkan, δmax adalah sudut maksimum ayunan pertama, Pa = Pm − Pe adalah daya percepatan, dan Pd = Pe − Pm adalah daya perlambatan ketika bernilai positif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Luas percepatan Aa = ∫ dari δ0 sampai δc (Pm − Pe,g) dδ. Luas perlambatan Ad = ∫ dari δc sampai δmax (Pe,p − Pm) dδ. Untuk batas kestabilan ayunan pertama, Aa = Ad; kestabilan memerlukan perlambatan yang cukup untuk menghentikan kenaikan sudut sebelum melewati batas kritis. Subskrip g menunjukkan kondisi gangguan dan p menunjukkan kondisi pascagangguan. Prosedur: susun kurva daya-sudut untuk tiap kondisi, tentukan δ0, integralkan luas, lalu cari δc atau δmax yang memenuhi keseimbangan energi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sebelum gangguan Pe = 1,0 sin δ per unit dan Pm = 0,8 per unit. Sudut awal memenuhi sin δ0 = 0,8, sehingga δ0 = 53,13°. Saat gangguan, anggap Pe,g = 0,2 sin δ. Jika gangguan dibersihkan pada δc = 60°, luas percepatan adalah 0,8(δc − δ0) + 0,2(cos δc − cos δ0) = 0,0523 per unit-radian, dengan sudut dalam radian pada integral. Angka ini hanya luas percepatan; penilaian kestabilan lengkap memerlukan luas perlambatan pascagangguan.</p>
<p>Latihan: Dengan Pm = 0,7 per unit, Pe,g = 0,1 sin δ, dan δ0 = 45°, hitung luas percepatan sampai δc = 55° dalam per unit-radian.</p>
<h4>Batas Cakupan</h4>
<p>Kriteria luas sama adalah pendekatan analitis untuk sistem yang disederhanakan, bukan pengganti studi kestabilan transien pada model jaringan dan mesin yang sesuai. Respons perlindungan, urutan pemutusan, dan kemungkinan perubahan konfigurasi jaringan harus dimodelkan tersendiri. Pembahasan tidak mencakup islanding.</p>
<h4>Keterkaitan</h4>
<p>Hasil analisis ini membantu memahami apakah rotor kembali menuju sinkronisme atau terus menyimpang. Penyimpangan sudut yang berlanjut dapat menghasilkan pola impedansi yang dipantau oleh fungsi ANSI 78 pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung luas dengan sudut dalam derajat tanpa konversi ke radian; membandingkan luas dari kurva gangguan yang keliru; atau menganggap luas sama saja sebagai kriteria lengkap untuk semua model dan semua ayunan.</p>
</details>

<details><summary><h3>C. Osilasi Torsi Mekanis dan Tekanan Elektromekanis</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada perubahan torsi akselerasi dan torsi elektromagnetik selama gangguan sinkronisasi serta pole slipping.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan bagaimana ayunan sudut rotor menimbulkan osilasi torsi, beban mekanis siklik, dan tekanan pada komponen generator serta poros penggerak.</p>
<h4>Poin bahasan</h4>
<p>Ketakseimbangan antara torsi mekanis penggerak dan torsi elektromagnetik mempercepat atau memperlambat rotor. Saat sudut daya berayun, torsi elektromagnetik juga berubah, sehingga poros dan kopling dapat menerima beban dinamis. Besar serta konsekuensi ayunan bergantung pada inersia, redaman, karakteristik penggerak mula, jaringan, dan durasi gangguan. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Tm adalah torsi mekanis penggerak, Te adalah torsi elektromagnetik, J adalah momen inersia, dan ωm adalah kecepatan sudut mekanis. Torsi percepatan bersih ialah Tm − Te. Pole slipping adalah pergeseran sudut rotor yang berkelanjutan sehingga rotor kehilangan kestabilan sinkron terhadap referensi sistem; fenomena ini dapat menimbulkan ayunan torsi besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persamaan mekanis rotasi ialah J dωm/dt = Tm − Te − Td, dengan Td mewakili torsi redaman sesuai konvensi model. Untuk menilai tekanan dinamis, rekam atau simulasi sudut rotor, kecepatan, daya, dan torsi terhadap waktu; identifikasi puncak, frekuensi ayunan, serta jumlah ayunan sebelum pemulihan atau pemutusan. Jangan menyamakan torsi poros sesaat dengan daya aktif tanpa memperhitungkan kecepatan sudut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada kecepatan mekanis 1.500 putaran per menit, ωm = 2π × 1.500/60 = 157,08 rad/s. Jika torsi mekanis 8.000 N·m dan torsi elektromagnetik 7.000 N·m, torsi percepatan bersih sebelum memperhitungkan redaman adalah 1.000 N·m. Daya mekanis yang bersesuaian dengan torsi mekanis tersebut pada kecepatan itu adalah 8.000 × 157,08 = 1.256.640 W, atau sekitar 1,257 MW.</p>
<p>Latihan: Pada 1.800 putaran per menit, hitung daya yang bersesuaian dengan torsi elektromagnetik 5.000 N·m.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menilai batas kekuatan poros atau umur lelah komponen. Penilaian mekanis memerlukan data pabrikan dan model penggerak mula. Bab ini tidak menetapkan ambang torsi universal dan tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Osilasi torsi adalah konsekuensi fisik dari dinamika sudut pada subbab A dan gangguan daya pada subbab B. Fungsi ANSI 78 pada subbab D mengamati besaran listrik yang dapat merefleksikan perubahan sudut tersebut, bukan mengukur torsi poros secara langsung.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap torsi selalu sebanding dengan daya tanpa mempertimbangkan kecepatan; menyimpulkan kondisi mekanis hanya dari satu sampel daya; atau menyebut semua osilasi sesaat sebagai pole slipping.</p>
</details>

<details><summary><h3>D. Deteksi Out-of-Step dengan Blinder Impedansi ANSI 78</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada prinsip pengamatan lintasan impedansi dan pembedaannya dari kondisi gangguan lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana fungsi out-of-step ANSI 78 dapat menggunakan elemen blinder impedansi untuk mengenali ayunan daya dan pole slipping.</p>
<h4>Poin bahasan</h4>
<p>Elemen blinder memantau perubahan impedansi tampak pada bidang resistansi-reaktansi ketika sudut antara sumber tegangan berubah. Logika relay dapat memanfaatkan urutan lintasan, waktu lintas antarblind, dan elemen pengawas untuk membedakan ayunan stabil dari kondisi out-of-step, sesuai desain relay dan studi proteksi. ANSI 78 bukan pengganti koordinasi dengan perlindungan generator lain. [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Zapp adalah impedansi tampak yang dihitung dari besaran tegangan dan arus oleh relay. Blinder adalah batas karakteristik pada bidang impedansi. R dan X masing-masing menyatakan komponen resistif dan reaktif. Karakteristik, jumlah blind, arah lintasan, waktu tunda, serta logika trip berbeda menurut aplikasi dan pabrikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Impedansi tampak dasar dinyatakan sebagai Zapp = V/I untuk besaran yang sesuai dengan konfigurasi relay. Prosedur studi: tentukan lokasi transformator instrumen dan zona yang diamati; simulasikan lintasan impedansi untuk gangguan dan ayunan daya; periksa lintasan terhadap karakteristik blinder; tetapkan logika pengawasan dan waktu; lalu verifikasi koordinasi trip dengan studi sistem. Setelan tidak boleh ditentukan hanya dari satu contoh lintasan teoritis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: relay menerima V = 6.000 V dan I = 100 A pada rangkaian pengukuran yang sesuai. Besar impedansi tampak adalah 60 Ω. Nilai ini dapat dibandingkan dengan karakteristik blinder yang telah dirancang untuk aplikasi tersebut, tetapi satu titik pengukuran saja tidak membuktikan bahwa terjadi out-of-step; diperlukan lintasan terhadap waktu dan logika relay.</p>
<p>Latihan: Tegangan yang diukur relay adalah 4.800 V dan arusnya 80 A. Hitung besar impedansi tampak dan sebutkan satu informasi tambahan yang diperlukan sebelum menyimpulkan operasi ANSI 78.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini menjelaskan prinsip, bukan setelan numerik universal atau prosedur konfigurasi relay tertentu. Penentuan karakteristik harus memakai studi sistem, data mesin, transformator instrumen, dan petunjuk pabrikan. Pembahasan tidak mencakup islanding.</p>
<h4>Keterkaitan</h4>
<p>Lintasan impedansi yang diamati ANSI 78 berkaitan dengan perubahan sudut dan daya pada subbab B serta osilasi torsi pada subbab C. Keputusan relay untuk memerintahkan pemutusan perlu memperhitungkan kemampuan breaker membatasi kondisi asinkron.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu nilai impedansi sebagai bukti pasti pole slipping; menyamakan fungsi ANSI 78 dengan elemen jarak tanpa meninjau logika relay; atau menyalin setelan dari instalasi lain tanpa studi koordinasi.</p>
</details>

<details><summary><h3>E. Pemutusan Breaker dan Arus Melintasi Titik Nol</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada peran titik nol arus dalam pemadaman busur saat breaker membuka setelah perintah proteksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan antara perintah trip, pemisahan kontak breaker, titik nol arus, dan kemampuan pemutusan ketika generator mengalami kondisi out-of-step.</p>
<h4>Poin bahasan</h4>
<p>Perintah trip tidak membuat arus berhenti seketika. Setelah kontak breaker mulai membuka, busur dapat tetap menghantarkan arus sampai arus mencapai titik nol alami atau titik nol yang relevan bagi teknologi pemutusan. Breaker kemudian harus memulihkan kekuatan dielektrik untuk menahan tegangan transien pemulihan. Kemampuan pemutusan dan waktu operasi perlu diperiksa terhadap rating peralatan serta studi proteksi. [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>ttrip adalah waktu dari deteksi hingga perintah trip, topen adalah waktu mekanis pembukaan kontak, dan tclear adalah waktu total hingga arus terputus. Titik nol arus adalah saat nilai sesaat arus melintasi nol. Tegangan transien pemulihan muncul melintasi kontak setelah pemutusan arus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu total pemutusan dapat diperkirakan sebagai tclear = ttrip + topen + waktu pemadaman busur, dengan definisi setiap komponen mengikuti dokumentasi relay dan breaker. Prosedur evaluasi: verifikasi waktu relay dan breaker; identifikasi arus serta tegangan pemulihan yang diperkirakan; pastikan rating pemutusan memadai; dan tinjau koordinasi dengan proteksi generator serta sistem. Waktu mencapai titik nol bergantung pada bentuk gelombang dan frekuensi, sehingga tidak boleh dianggap tetap untuk semua keadaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: relay memberi perintah trip 30 ms setelah deteksi, waktu pembukaan breaker 50 ms, dan waktu pemadaman busur 10 ms. Perkiraan waktu total dari deteksi hingga arus terputus adalah 30 + 50 + 10 = 90 ms. Perkiraan ini berlaku hanya jika angka waktu tersebut berasal dari spesifikasi atau pengukuran yang sesuai dengan kondisi operasi.</p>
<p>Latihan: Jika waktu relay 25 ms, waktu pembukaan 45 ms, dan waktu pemadaman busur 15 ms, hitung perkiraan waktu total pemutusan dari saat deteksi.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menggantikan pengujian breaker, pemeriksaan rating, atau analisis transien pemulihan. Pemilihan dan koordinasi peralatan harus mengikuti standar yang berlaku serta data pabrikan. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Pemutusan breaker mengakhiri arus dari jalur yang diputus, tetapi keberhasilannya bergantung pada deteksi dan keputusan proteksi. Karena itu, ANSI 78 pada subbab D harus dikoordinasikan dengan kemampuan pemutus, sementara analisis ayunan dan torsi pada subbab A sampai C menjelaskan kondisi dinamis yang mendahului trip.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap arus berhenti tepat ketika kontak mulai bergerak; mengabaikan waktu total relay dan breaker; atau menyimpulkan bahwa arus nol saja menjamin pemutusan tanpa mempertimbangkan pemulihan dielektrik dan rating breaker.</p>
</details>
</details>

<details><summary><h2>Bab 21: Komisioning, Pengujian Pre-Synchronization, dan Prosedur Startup Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kerangka komisioning untuk personel kompeten dengan prosedur kerja, izin, perangkat uji, dan batas penerimaan yang disetujui. Ikuti manual pabrikan, diagram satu garis, studi proteksi, serta peraturan yang berlaku; jangan menutup pemutus atau mengubah setelan proteksi di luar kewenangan. Cakupan terbatas pada operasi paralel generator sinkron dan tidak membahas islanding.</p>

<details><summary><h3>A. Persiapan Komisioning, Isolasi, dan LOTO</h3></summary><p><strong>Catatan:</strong> Tetapkan kondisi aman, batas kerja, tanggung jawab, dan bukti bahwa peralatan siap diuji.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun prasyarat komisioning sebelum pengujian listrik atau mekanis dimulai, termasuk pengendalian energi berbahaya melalui lockout/tagout (LOTO).</p>
<h4>Poin bahasan</h4>
<ul><li>Tinjau diagram satu garis, diagram kontrol, daftar sumber energi, manual, izin kerja, analisis bahaya, dan rencana komunikasi.</li><li>Identifikasi semua sumber yang dapat memberi energi: generator, jaringan, rangkaian kendali, pemanas, baterai, pegas mekanis, tekanan fluida, serta energi tersimpan pada kapasitor.</li><li>Lakukan urutan LOTO sesuai prosedur fasilitas: pemberitahuan, penghentian normal, pemisahan sumber, pemasangan kunci dan tag, pelepasan atau pengamanan energi tersimpan, lalu verifikasi kondisi aman dengan metode yang disetujui.</li><li>Instrumen pembuktian tegangan harus sesuai kategori dan rentang kerja; verifikasi fungsi instrumen sebelum dan sesudah pemeriksaan sesuai prosedur setempat. Uji hanya oleh personel berkualifikasi.</li><li>Jangan menganggap tombol stop, interlock, lampu indikator, atau posisi tampilan kendali sebagai pengganti isolasi fisik dan verifikasi. Pelepasan LOTO mengikuti otorisasi dan tata cara fasilitas.</li><li>Referensi: [S3] untuk konteks kepatuhan set generator; [S5] untuk konteks proteksi generator.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LOTO adalah penguncian dan pelabelan titik isolasi untuk mencegah pelepasan energi yang tidak dikehendaki. <em>Zero-energy state</em> berarti energi berbahaya telah dipisahkan atau dikendalikan dan keadaan aman telah diverifikasi sesuai prosedur. PT adalah transformator tegangan, sedangkan CT adalah transformator arus.</p>
<h4>Rumus &amp; prosedur</h4>
<ol><li>Rapat pra-kerja: tetapkan lingkup, personel berwenang, batas area, urutan uji, kriteria berhenti, dan sarana komunikasi.</li><li>Petakan sumber energi dan titik isolasi pada diagram yang telah disahkan. Isolasi tiap sumber yang relevan, pasang kunci dan tag individual, lalu kendalikan energi tersimpan.</li><li>Verifikasi kondisi aman menggunakan metode dan alat yang disetujui fasilitas. Periksa kembali batas kerja dan pastikan personel memahami bahwa uji bertegangan hanya boleh dilakukan pada tahap yang diizinkan dalam rencana komisioning.</li><li>Untuk pengujian yang mengharuskan energi dipulihkan, hentikan pekerjaan, keluarkan personel dan alat dari zona bahaya, lepaskan LOTO hanya melalui otorisasi, lakukan uji terkendali, lalu isolasi ulang sebelum pekerjaan lanjutan.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tim menemukan dua sumber yang dapat memberi energi ke rangkaian kendali. Keduanya dicatat pada daftar isolasi dan masing-masing harus ditangani sesuai prosedur fasilitas. Jika seorang pemeriksa memasang satu kunci untuk satu titik isolasi, jumlah kunci yang terpasang pada titik itu adalah satu; titik kedua tetap membutuhkan pengendalian tersendiri. Angka ini hanya contoh pencatatan, bukan pengganti verifikasi keselamatan.</p>
<p>Latihan: Susun daftar pemeriksaan LOTO untuk panel generator yang memiliki suplai kendali terpisah dan energi tersimpan. Nyatakan bukti verifikasi yang harus ditinjau sebelum pekerjaan dimulai.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas kerangka LOTO dan koordinasi komisioning, bukan instruksi untuk melakukan pekerjaan listrik bertegangan. Nilai, titik isolasi, dan metode pembuktian harus berasal dari dokumen fasilitas dan penilaian risiko yang disahkan.</p>
<h4>Keterkaitan</h4>
<p>LOTO menjadi prasyarat pemeriksaan visual, pengujian isolasi, pemeriksaan rangkaian CT/PT, dan setiap pekerjaan pemeliharaan. Pengujian yang memerlukan generator beroperasi dilakukan sebagai pekerjaan terkendali dengan pengamanan khusus, bukan dengan mengabaikan LOTO.</p>
<h4>Kesalahan umum</h4>
<ul><li>Mengunci hanya pemutus utama tanpa memeriksa suplai bantu atau sumber balik.</li><li>Mengandalkan indikator posisi atau lampu panel tanpa verifikasi yang ditetapkan.</li><li>Melepas tag orang lain tanpa otorisasi dan prosedur fasilitas.</li><li>Mengubah lingkup uji tanpa meninjau ulang bahaya, izin, dan batas isolasi.</li></ul>
</details>

<details><summary><h3>B. Pemeriksaan Instalasi dan Daftar Periksa Pre-Synchronization</h3></summary><p><strong>Catatan:</strong> Pastikan mesin, rangkaian ukur, urutan fasa, dan fungsi kendali memenuhi kriteria yang disahkan sebelum izin sinkronisasi diberikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghasilkan daftar periksa pra-sinkronisasi yang dapat ditelusuri, termasuk pemeriksaan insulation resistance, polaritas CT/PT, rotasi fasa, serta verifikasi governor dan AVR.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemeriksaan visual: identitas kabel, kekencangan terminal sesuai spesifikasi, pembumian, kebersihan, penghalang, kondisi pemutus, dan kecocokan diagram dengan instalasi aktual.</li><li>Uji insulation resistance dilakukan dengan metode, tegangan uji, durasi, batas penerimaan, serta pelepasan muatan setelah uji yang ditentukan pabrikan dan standar proyek. Lepaskan atau lindungi perangkat elektronik yang tidak boleh menerima tegangan uji tersebut.</li><li>Periksa rasio dan polaritas CT/PT terhadap gambar, terminal sekunder, rangkaian meter, relay, dan fungsi pengukuran. Rangkaian sekunder CT tidak boleh dibiarkan terbuka saat primer berarus; penanganannya harus oleh personel kompeten dengan prosedur yang disetujui.</li><li>Konfirmasi rotasi fasa generator dan bus dengan alat serta metode yang disetujui. Urutan fasa harus cocok; tegangan, frekuensi, dan sudut fasa juga harus memenuhi jendela sinkronisasi yang ditetapkan.</li><li>Uji respons governor dan AVR pada mode yang direncanakan. Verifikasi setpoint, batas, arah respons, droop yang dikonfigurasi, fungsi pembatas, serta sinyal pengukuran terhadap dokumen yang disahkan.</li><li>Referensi: [S1] dan [S2] untuk prinsip mesin sinkron; [S4] untuk konteks operasi paralel; [S5] untuk prinsip proteksi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Insulation resistance adalah resistansi isolasi yang diukur pada kondisi uji tertentu. CT mengubah arus primer menjadi besaran sekunder terukur; PT mengubah tegangan primer menjadi besaran sekunder terukur. Rotasi fasa adalah urutan fasa, misalnya ABC. Governor mengatur masukan mekanis dan terutama daya aktif; AVR mengatur eksitasi dan terutama tegangan serta daya reaktif. Droop adalah karakteristik perubahan setpoint terhadap beban menurut konfigurasi kendali.</p>
<h4>Rumus &amp; prosedur</h4>
<ol><li>Catat identitas mesin, kondisi lingkungan, instrumen, tanggal kalibrasi, konfigurasi rangkaian, dan kriteria penerimaan sebelum pengujian.</li><li>Lakukan pengukuran insulation resistance hanya pada rangkaian yang telah dipersiapkan. Bandingkan hasil dengan batas pabrikan atau standar proyek; jangan menetapkan satu nilai universal untuk semua mesin dan kondisi.</li><li>Periksa rasio, terminal, polaritas, dan kontinuitas sekunder CT/PT terhadap gambar. Verifikasi pembacaan serta arah daya dengan metode komisioning yang disetujui.</li><li>Konfirmasi rotasi fasa pada sisi generator dan sisi bus. Bila urutan berbeda atau hasil tidak konsisten, hentikan proses dan koreksi melalui prosedur rekayasa yang disahkan.</li><li>Simulasikan atau uji respons governor dan AVR sesuai rencana uji. Rekam setpoint, respons, alarm, limiter, dan hasil dibandingkan dengan kurva atau toleransi pabrikan.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: CT berasio 800:5 A memiliki rasio 160:1. Pada arus primer 400 A, arus sekunder idealnya 400 ÷ 160 = 2,5 A. Pembacaan yang menyimpang harus ditelusuri terhadap rasio, polaritas, beban sekunder, dan instrumen; angka ideal ini bukan kriteria penerimaan lapangan.</p>
<p>Latihan: PT berasio 11.000:110 V menyuplai 110 V sekunder saat tegangan primer 11.000 V. Hitung tegangan sekunder ideal saat tegangan primer 10.450 V dan sebutkan dua pemeriksaan yang diperlukan sebelum menyimpulkan rangkaian ukur benar.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan nilai insulation resistance, tegangan uji, toleransi sinkronisasi, atau setelan droop universal. Pengaturan harus merujuk pada pabrikan, studi sistem, dan persetujuan pihak berwenang. Tidak membahas operasi islanding.</p>
<h4>Keterkaitan</h4>
<p>Hasil daftar periksa ini menjadi prasyarat uji dead-bus closure, uji sinkronisasi, serta pembagian beban MW dan MVAR. Pengukuran CT/PT yang keliru dapat memengaruhi sinkronisasi dan proteksi, termasuk indikasi reverse power.</p>
<h4>Kesalahan umum</h4>
<ul><li>Menerapkan tegangan uji insulation resistance pada elektronik yang masih terhubung.</li><li>Menganggap rasio CT/PT benar tanpa memeriksa polaritas dan terminal.</li><li>Mengabaikan urutan fasa karena besar tegangan dan frekuensi tampak sesuai.</li><li>Mengubah droop atau setelan AVR tanpa rekaman nilai awal, otorisasi, dan pemeriksaan stabilitas.</li></ul>
</details>

<details><summary><h3>C. Verifikasi Sinkronisasi dan Uji Dead-Bus Closure</h3></summary><p><strong>Catatan:</strong> Penutupan pemutus hanya dilakukan melalui skema yang disahkan, interlock aktif, kriteria penerimaan terdokumentasi, dan otorisasi operator.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi fungsi sinkronisasi dan membatasi risiko penutupan pemutus pada kondisi bus mati yang telah dibuktikan, bukan diasumsikan.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat paralel mencakup kesesuaian tegangan, frekuensi, sudut fasa, dan urutan fasa. Jendela penerimaan dan waktu pemutus harus ditetapkan dalam studi serta dokumen proyek.</li><li>Periksa konfigurasi synchronizing lamp atau PT, sumber pengukuran, indikator, relay sinkronisasi, interlock, dan rangkaian trip sebelum uji fungsional.</li><li>Uji dead-bus closure hanya untuk skema yang dirancang dan disetujui untuk tujuan itu. Buktikan bus mati dengan metode independen yang ditentukan, pastikan tidak ada sumber lain yang dapat memberi energi, lalu verifikasi permissive dan interlock.</li><li>Dead-bus closure bukan pengganti pemeriksaan sinkronisasi ketika bus bertegangan. Jangan menutup pemutus bila status bus meragukan, indikasi tegangan tidak konsisten, atau proteksi/interlock tidak sehat.</li><li>Referensi: [S1] dan [S2] untuk karakteristik mesin; [S3] untuk konteks kepatuhan interkoneksi; [S4] untuk sinkronisasi paralel.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>ΔV adalah selisih tegangan antarsumber yang dibandingkan; Δf adalah selisih frekuensi; Δφ adalah selisih sudut fasa. Dead-bus adalah bus yang dibuktikan tidak bertegangan sesuai metode proyek. Synchronizing lamp memberi indikasi hubungan fasa melalui rangkaian lampu dan PT, tetapi tidak menggantikan relay atau pemeriksaan yang diwajibkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kecepatan sinkron memenuhi n<sub>s</sub> = 120f ÷ P, dengan n<sub>s</sub> dalam putaran per menit, f dalam hertz, dan P jumlah kutub. Untuk dua sumber dengan selisih frekuensi Δf, laju perubahan sudut relatif ideal adalah 360° × Δf per detik; karena itu waktu pemutus dan laju perubahan sudut harus diperhitungkan dalam setelan yang disahkan.</p>
<ol><li>Periksa rasio dan polaritas PT, urutan fasa, indikasi tegangan, frekuensi, sudut fasa, relay sinkronisasi, pemutus, trip, serta interlock.</li><li>Untuk uji sinkronisasi dengan bus bertegangan, gunakan permissive dan jendela penerimaan yang disahkan; rekam besaran saat perintah tutup dan saat kontak utama menutup.</li><li>Untuk uji dead-bus, amankan dan buktikan kondisi bus sesuai prosedur proyek. Konfirmasikan seluruh sumber yang mungkin terhubung, permissive dead-bus, dan persetujuan operator sebelum tindakan penutupan yang direncanakan.</li><li>Hentikan uji jika terdapat perbedaan antara indikasi, pengukuran independen, dan status aktual pemutus atau bus.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Generator empat kutub pada 50 Hz memiliki kecepatan sinkron n<sub>s</sub> = 120 × 50 ÷ 4 = 1.500 putaran per menit. Jika selisih frekuensi dua sumber adalah 0,1 Hz, sudut relatif ideal berubah 36° per detik. Nilai ini membantu menjelaskan kebutuhan mempertimbangkan waktu pemutus, bukan menetapkan jendela penerimaan.</p>
<p>Latihan: Dua sumber memiliki selisih frekuensi 0,05 Hz. Hitung laju perubahan sudut relatif ideal dalam derajat per detik dan jelaskan mengapa keputusan menutup pemutus tetap harus memakai setelan proyek.</p>
<h4>Batas Cakupan</h4>
<p>Uji ini tidak mengizinkan penutupan pemutus tanpa pengamanan, tidak menetapkan batas ΔV, Δf, atau Δφ universal, dan tidak mencakup operasi islanding. Setiap pengujian penutupan harus tercantum dalam rencana komisioning yang disetujui.</p>
<h4>Keterkaitan</h4>
<p>Hasil uji ini mengandalkan pemeriksaan CT/PT dan rotasi fasa pada Subbab B. Sinkronisasi yang benar mendahului pengujian beban nol dan step load serta menjadi dasar pembagian MW dan MVAR.</p>
<h4>Kesalahan umum</h4>
<ul><li>Menganggap bus mati berdasarkan satu lampu indikator saja.</li><li>Mengabaikan sumber alternatif atau kemungkinan suplai balik ke bus.</li><li>Menyamakan kecocokan tegangan dan frekuensi dengan kecocokan urutan serta sudut fasa.</li><li>Mengabaikan waktu operasi pemutus saat menilai kondisi sinkronisasi.</li></ul>
</details>

<details><summary><h3>D. Startup Terkendali, Sinkronisasi Beban Nol, dan Step Load</h3></summary><p><strong>Catatan:</strong> Uji dilakukan bertahap dengan pemantauan, batas berhenti yang ditetapkan sebelumnya, dan personel yang berwenang mengendalikan pemutus serta beban.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa startup, sinkronisasi pada kondisi beban nol, dan respons generator terhadap tahap beban 25%, 50%, dan 100% dari basis daya yang telah ditetapkan.</p>
<h4>Poin bahasan</h4>
<ul><li>Sebelum startup, verifikasi pelumasan, pendinginan, bahan bakar atau sumber energi penggerak, ventilasi, perangkat keselamatan, kondisi mekanis, dan alarm sesuai manual.</li><li>Stabilkan tegangan dan frekuensi generator, lalu lakukan sinkronisasi melalui skema yang disetujui. Setelah pemutus paralel ditutup, pastikan pembagian beban awal sesuai rencana.</li><li>Step load dilakukan pada basis yang dinyatakan jelas, misalnya persentase rating kW untuk beban aktif. Pembebanan MVAR dan faktor daya dipantau serta dikendalikan terpisah sesuai kemampuan mesin dan studi.</li><li>Setiap tahap memerlukan waktu stabilisasi dan kriteria penerimaan pabrikan untuk frekuensi, tegangan, arus, temperatur, getaran, alarm, dan respons kendali. Jangan melanjutkan tahap jika ada kondisi di luar batas.</li><li>Periksa pembagian MW melalui governor dan MVAR melalui AVR atau kompensasi reaktif yang disetujui. Pastikan indikasi arah daya benar dan proteksi, termasuk reverse power, tersedia sesuai filosofi proteksi.</li><li>Referensi: [S1] dan [S2] untuk prinsip mesin sinkron; [S3] dan [S4] untuk konteks set generator paralel; [S5] untuk proteksi generator.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>P<sub>r</sub> adalah daya aktif rating yang dipilih sebagai basis uji. P<sub>tahap</sub> adalah target daya aktif pada tahap tertentu. MW menyatakan daya aktif; MVAR menyatakan daya reaktif. Beban nol dalam konteks uji berarti target daya aktif awal sesuai rencana setelah sinkronisasi, bukan kondisi mesin tanpa energi atau tanpa arus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>P<sub>tahap</sub> = persentase tahap × P<sub>r</sub>. Contoh bila basis rating adalah 400 kW: 25% = 100 kW, 50% = 200 kW, dan 100% = 400 kW. Pastikan basis rating sesuai rating generator dan batas sistem, bukan sekadar angka nameplate yang tidak relevan terhadap konfigurasi uji.</p>
<ol><li>Ikuti urutan startup pabrikan dan pastikan kondisi stabil sebelum mengaktifkan urutan sinkronisasi.</li><li>Lakukan sinkronisasi pada kondisi beban nol sesuai prosedur, kemudian verifikasi status pemutus, daya aktif, daya reaktif, arus, tegangan, frekuensi, dan alarm.</li><li>Naikkan beban aktif bertahap ke 25%, 50%, lalu 100% dari P<sub>r</sub>, hanya jika setiap tahap memenuhi waktu stabilisasi dan kriteria proyek. Catat respons transien dan keadaan stabil.</li><li>Pantau MVAR dan faktor daya pada setiap tahap. Jangan menganggap pembagian MW yang seimbang menjamin pembagian MVAR yang seimbang.</li><li>Jika respons melampaui batas atau proteksi/alarm bekerja, hentikan kenaikan beban dan jalankan prosedur penanganan yang disetujui.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Generator dengan basis uji 400 kW diuji bertahap. Targetnya 100 kW pada 25%, 200 kW pada 50%, dan 400 kW pada 100%. Kenaikan dari tahap 25% ke 50% adalah 200 − 100 = 100 kW. Tahap 100% hanya dilakukan bila rating dan batas sistem mengizinkannya.</p>
<p>Latihan: Untuk generator dengan basis uji 600 kW, hitung target 25%, 50%, dan 100%. Tentukan selisih daya aktif antara tahap 50% dan 100%.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan lama stabilisasi, batas transien, faktor daya, atau kapasitas pembebanan universal. Kriteria tersebut berasal dari pabrikan, studi sistem, prosedur fasilitas, dan rating peralatan. Tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Pengujian bergantung pada hasil LOTO dan daftar periksa pra-sinkronisasi, serta fungsi sinkronisasi dan pemutus yang telah diverifikasi. Data tahap beban menjadi bukti performa governor, AVR, dan pembagian MW/MVAR.</p>
<h4>Kesalahan umum</h4>
<ul><li>Menggunakan rating kVA sebagai basis target kW tanpa memperhitungkan faktor daya dan batas yang disetujui.</li><li>Menaikkan beban sebelum data tahap sebelumnya stabil dan ditinjau.</li><li>Mencampur evaluasi daya aktif dengan daya reaktif.</li><li>Menganggap target 100% wajib dicapai meskipun batas proyek atau kondisi mesin tidak mengizinkan.</li></ul>
</details>

<details><summary><h3>E. Evaluasi Hasil, Proteksi, dan Serah Terima Komisioning</h3></summary><p><strong>Catatan:</strong> Tutup komisioning hanya setelah anomali diselesaikan, rekaman uji ditinjau, dan status operasi disetujui pemilik sistem.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonsolidasikan hasil pengujian, mengonfirmasi fungsi proteksi dan pembagian beban, serta memastikan dokumentasi startup aman tersedia untuk operasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Rekam data sebelum, selama, dan sesudah uji: kondisi alat, konfigurasi, nilai ukur, alarm, respons pemutus, hasil sinkronisasi, tahap beban, serta nama dan otorisasi personel.</li><li>Periksa konsistensi indikasi MW dan MVAR terhadap meter, CT/PT, polaritas, dan arah daya. Selidiki ketidaksesuaian sebelum menerima hasil.</li><li>Uji proteksi hanya menurut prosedur dan injeksi yang disetujui. Reverse power relay, ANSI 32, harus diverifikasi sesuai studi koordinasi dan filosofi proteksi tanpa mengubah setelan di luar otorisasi.</li><li>Tinjau alarm dan fungsi proteksi lain yang termasuk dalam lingkup proyek. Pengujian proteksi tidak boleh menonaktifkan fungsi keselamatan untuk mengizinkan operasi.</li><li>Serah terima mencakup diagram akhir, daftar setelan yang disetujui, laporan uji, daftar anomali dan penyelesaiannya, status LOTO, serta batas operasi yang ditetapkan pemilik.</li><li>Referensi: [S3] untuk konteks kepatuhan; [S4] untuk operasi paralel; [S5] untuk proteksi dan ANSI 32; [S1] dan [S2] untuk prinsip mesin.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>ANSI 32 adalah fungsi proteksi arah daya yang dapat digunakan untuk mendeteksi reverse power sesuai rancangan. MW menunjukkan aliran daya aktif dan MVAR menunjukkan aliran daya reaktif. Laporan komisioning adalah rekaman terkontrol yang menunjukkan prosedur, hasil, penyimpangan, dan persetujuan.</p>
<h4>Rumus &amp; prosedur</h4>
<ol><li>Bandingkan setiap hasil uji dengan kriteria penerimaan yang telah disetujui sebelum pengujian. Catat penyimpangan tanpa menghapus data asli.</li><li>Verifikasi polaritas dan arah pembacaan daya melalui metode uji yang disahkan. Pastikan pengujian reverse power relay dilakukan dengan prosedur yang mencegah operasi tak dikehendaki dan tidak mengandalkan perubahan setelan tanpa izin.</li><li>Tinjau pembagian MW dan MVAR, kestabilan tegangan dan frekuensi, respons governor/AVR, status interlock, serta kejadian alarm atau trip.</li><li>Tetapkan tindakan korektif, penanggung jawab, bukti penutupan, dan persetujuan. Jika kriteria belum terpenuhi, tandai peralatan belum diterima untuk operasi sesuai lingkup tersebut.</li><li>Serahkan dokumen terkendali dan lakukan pengarahan kepada operator tentang batas operasi, komunikasi, respons alarm, serta prosedur penghentian yang disahkan.</li></ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada tahap 50% dari basis uji 400 kW, target daya aktif adalah 200 kW. Jika rekaman menunjukkan 200 kW pada meter utama dan 20 kVAR pada meter reaktif, nilai tersebut harus dibandingkan dengan toleransi dan kondisi uji proyek; kecocokan target MW saja tidak membuktikan hasil MVAR atau proteksi telah diterima.</p>
<p>Latihan: Sebuah uji pada basis 600 kW merekam daya 300 kW pada tahap 50%, tetapi indikator MVAR berbeda antara meter utama dan sistem kendali. Susun tiga pemeriksaan berurutan sebelum laporan ditandatangani.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup evaluasi komisioning generator sinkron paralel, pembagian MW/MVAR, dan proteksi yang relevan. Tidak menetapkan setelan relay, tidak memberi izin operasi tanpa persetujuan, dan tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Serah terima menggabungkan bukti LOTO, pemeriksaan pra-sinkronisasi, uji dead-bus yang disetujui, sinkronisasi beban nol, serta uji step load. Dokumen ini menjadi masukan bagi pemeliharaan dan operasi rutin.</p>
<h4>Kesalahan umum</h4>
<ul><li>Menerima hasil berdasarkan satu meter tanpa memeriksa rantai CT/PT dan konsistensi pengukuran.</li><li>Mengabaikan anomali karena unit berhasil tersinkronisasi atau mencapai target MW.</li><li>Mengubah setelan relay untuk menghilangkan alarm tanpa analisis dan persetujuan.</li><li>Menutup pekerjaan tanpa daftar anomali, rekaman konfigurasi, dan persetujuan serah terima.</li></ul>
</details>
</details>

<details>
<summary><h2>Bab 22: Kepatuhan Interkoneksi Paralel terhadap IEEE Std 1547-2018</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persyaratan interkoneksi DER yang relevan bagi generator sinkron yang beroperasi paralel. Nilai pengaturan dan penerapan persyaratan harus dikonfirmasi terhadap kategori DER, ketentuan utilitas, perjanjian interkoneksi, dan edisi standar yang berlaku.</p>

<details><summary><h3>A. Batas Sinkronisasi sebelum Penyambungan Paralel</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pemeriksaan tegangan, frekuensi, sudut fasa, urutan fasa, dan izin penutupan pemutus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara memeriksa kesesuaian kondisi generator dengan sistem sebelum pemutus interkoneksi ditutup.</p>
<h4>Poin bahasan</h4>
<p>IEEE Std 1547-2018 menetapkan batas sinkronisasi menurut rating agregat DER untuk penyambungan ke sistem. Untuk rating sampai dengan 500 kVA, nilai batas yang dicantumkan adalah beda frekuensi 0,3 Hz, beda tegangan 10 persen, dan beda sudut fasa 20°. Untuk rating lebih dari 500 kVA sampai dengan 1.500 kVA, nilainya 0,2 Hz, 5 persen, dan 15°. Untuk rating lebih dari 1.500 kVA, nilainya 0,1 Hz, 3 persen, dan 10°. Verifikasi tabel standar dan persyaratan utilitas tetap diperlukan sebelum menetapkan setelan. Urutan fasa harus cocok; relay sinkronisasi atau fungsi pemeriksaan sinkronisme dapat mencegah penutupan di luar batas. [S1] [S2] [S3] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>ΔV adalah beda magnitudo tegangan generator dan sistem; Δf adalah beda frekuensi; Δφ adalah beda sudut fasa pada saat penutupan. Rating agregat DER dinyatakan dalam kVA. Urutan fasa menyatakan urutan kemunculan fasa, misalnya ABC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung beda tegangan relatif sebagai ΔV persen = 100 × |Vg − Vs| ÷ Vs. Hitung Δf = |fg − fs|. Ukur Δφ pada sisi generator dan sistem menggunakan relay sinkronisme atau alat ukur yang sesuai. Verifikasi urutan fasa dan polaritas rangkaian tegangan. Tutup pemutus hanya jika seluruh besaran berada dalam batas yang disetujui dan interlock mengizinkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: DER berating 400 kVA memiliki batas beda tegangan 10 persen. Jika tegangan sistem 400 V dan tegangan generator 436 V, maka ΔV = 100 × 36 ÷ 400 = 9 persen. Jika beda frekuensi 0,25 Hz dan beda sudut 18°, ketiga nilai masih di dalam batas kategori rating tersebut, dengan asumsi urutan fasa benar dan setelan utilitas tidak lebih ketat.</p>
<p>Latihan: Untuk DER 1.200 kVA, tentukan apakah beda tegangan 4 persen, beda frekuensi 0,18 Hz, dan beda sudut 12° berada dalam batas tabel yang disebutkan pada subbab ini.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada kondisi sinkronisasi sebelum penutupan. Tidak membahas operasi islanding.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan dapat menggunakan lampu sinkronisasi atau PT dengan pengukuran dan relay yang sesuai. Hasilnya menjadi prasyarat untuk pembagian beban MW dan MVAR setelah penyambungan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap beda tegangan saja cukup, mengabaikan urutan fasa, memakai rating satu unit alih-alih rating agregat yang berlaku, atau memperlakukan angka tabel sebagai pengganti persyaratan interkoneksi setempat.</p>
</details>

<details><summary><h3>B. Rentang Ride-Through Tegangan dan Frekuensi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada kemampuan DER tetap terhubung atau merespons gangguan tegangan dan frekuensi sesuai kategori dan pengaturan interkoneksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan persyaratan ride-through dari batas sinkronisasi saat awal penyambungan.</p>
<h4>Poin bahasan</h4>
<p>Ride-through menjelaskan respons DER terhadap kondisi tegangan atau frekuensi sistem setelah terhubung. IEEE Std 1547-2018 mengelompokkan persyaratan berdasarkan kategori kinerja dan menyediakan kurva serta rentang waktu untuk kondisi tegangan dan frekuensi. Kategori, pengaturan yang dipilih, dan ketentuan utilitas menentukan respons yang berlaku. Batas sinkronisasi pada subbab A bukan batas ride-through dan tidak boleh digunakan untuk menafsirkan kurva ride-through. [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>Ride-through adalah kemampuan atau kewajiban DER untuk tetap terhubung selama kondisi sistem tertentu dalam durasi yang ditetapkan. V pu adalah tegangan per-unit terhadap tegangan nominal. f adalah frekuensi terukur, sedangkan t adalah durasi kondisi abnormal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Normalisasikan tegangan dengan V pu = V terukur ÷ V nominal. Catat profil V pu dan f terhadap waktu, lalu cocokkan dengan kategori dan kurva yang berlaku dalam standar serta pengaturan interkoneksi. Pastikan fungsi proteksi tidak memutus DER sebelum batas waktu ride-through yang diwajibkan, kecuali kondisi lain yang diizinkan menjadi dasar pemutusan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada sistem nominal 400 V, pengukuran 360 V menghasilkan V pu = 360 ÷ 400 = 0,90 pu. Nilai ini hanya menyatakan tingkat tegangan; keputusan apakah DER harus tetap terhubung bergantung pada kategori, durasi gangguan, kurva yang berlaku, dan pengaturan yang disepakati.</p>
<p>Latihan: Sistem nominal 480 V mengalami tegangan 432 V selama 0,5 s. Hitung V pu dan sebutkan informasi tambahan yang diperlukan untuk menilai ride-through.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menetapkan satu kurva universal untuk semua DER dan tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Koordinasikan fungsi relay tegangan dan frekuensi dengan kontrol generator serta persyaratan utilitas. Dokumentasikan kategori dan setelan yang digunakan.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan ride-through dengan toleransi sinkronisasi, mengabaikan durasi gangguan, atau menggunakan kurva kategori yang tidak sesuai dengan perjanjian interkoneksi.</p>
</details>

<details><summary><h3>C. Kontrol Daya Reaktif dan Fungsi Volt-VAR</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pengaturan MVAR untuk mendukung tegangan di titik sambung dan koordinasi fungsi kontrol DER.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prinsip kurva volt-VAR dan hubungannya dengan kemampuan daya reaktif generator.</p>
<h4>Poin bahasan</h4>
<p>IEEE Std 1547-2018 mencakup fungsi dukungan tegangan dan daya reaktif DER, termasuk volt-VAR, dengan persyaratan yang terkait kategori serta pengaturan interkoneksi. Volt-VAR mengubah perintah daya reaktif berdasarkan tegangan terukur. Kemampuan aktual dibatasi oleh rating generator, kemampuan eksitasi, faktor daya, dan batas termal; setelan kurva harus dikoordinasikan dengan utilitas. Pembagian MVAR antargenerator perlu diperiksa agar batas unit tidak terlampaui. [S1] [S2] [S3] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>Q adalah daya reaktif dalam var atau MVAR. V adalah tegangan terukur. Kurva volt-VAR memetakan tegangan terhadap perintah Q, dengan zona mati dan titik-titik karakteristik sesuai setelan yang disetujui.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk keluaran tiga fasa seimbang, S = √(P² + Q²), dengan P dalam MW, Q dalam MVAR, dan S dalam MVA. Periksa kemampuan Q pada nilai P operasi yang direncanakan. Uji kurva dengan simulasi atau injeksi sinyal sesuai prosedur komisioning, lalu verifikasi arah respons, zona mati, kemiringan, batas Q, serta koordinasi pengendali tegangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Generator beroperasi pada P = 0,80 MW dan Q = 0,60 MVAR. Daya semunya S = √(0,80² + 0,60²) = √1 = 1,00 MVA. Titik operasi ini tepat 1,00 MVA; kelayakannya tetap harus diperiksa terhadap kurva kapabilitas dan batas pabrikan.</p>
<p>Latihan: Unit menghasilkan P = 1,20 MW dan Q = 0,50 MVAR. Hitung daya semu dan jelaskan pemeriksaan yang diperlukan sebelum menetapkan titik operasi paralel.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menetapkan angka kemampuan Q universal dan tidak membahas operasi islanding.</p>
<h4>Keterkaitan</h4>
<p>Volt-VAR terkait dengan pembagian MVAR, pengaturan eksitasi generator sinkron, tegangan titik sambung, dan koordinasi proteksi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pengendali volt-VAR dapat melampaui kemampuan eksitasi, tidak memeriksa interaksi beberapa pengendali tegangan, atau mencampur konvensi tanda daya reaktif tanpa verifikasi.</p>
</details>

<details><summary><h3>D. Distorsi Arus Injeksi dan TDD</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pengukuran distorsi arus dan pembedaan TDD dari ukuran distorsi arus yang digunakan IEEE Std 1547-2018.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan cara membaca hasil uji harmonisa tanpa menyamakan besaran dengan penyebut yang berbeda.</p>
<h4>Poin bahasan</h4>
<p>IEEE Std 1547-2018 menetapkan persyaratan distorsi arus untuk DER dengan acuan arus terukur atau rated-current-based distortion sesuai definisi standar. TDD, yang lazim digunakan dalam pembahasan IEEE 519, merujuk pada distorsi permintaan total dengan arus permintaan maksimum sebagai acuan. Karena penyebut dan konteksnya berbeda, laporan uji harus menyebut besaran, titik ukur, arus acuan, komponen harmonisa yang dihitung, dan standar yang dipakai. Jangan menyatakan hasil TDD sebagai bukti kepatuhan IEEE 1547 tanpa pemetaan yang sah terhadap definisi standar tersebut. [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>Ih adalah arus harmonisa orde h; I1 adalah arus komponen fundamental; IL adalah arus permintaan maksimum pada titik ukur sesuai definisi yang digunakan. TDD adalah distorsi arus total relatif terhadap arus permintaan maksimum; definisi distorsi arus dalam IEEE 1547 harus mengikuti penyebut yang ditetapkan standar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pengukuran TDD, bentuk lazimnya adalah TDD persen = 100 × √(Σ Ih²) ÷ IL, dengan rentang orde harmonisa mengikuti metode dan standar yang dinyatakan. Untuk uji kepatuhan IEEE 1547, gunakan rumus, acuan arus, rentang harmonisa, dan titik sambung yang dinyatakan dalam edisi standar yang berlaku. Catat kondisi beban, instrumen, jendela pengukuran, serta ketidakpastian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika arus harmonisa terukur 3 A dan arus permintaan maksimum IL = 100 A, TDD = 100 × 3 ÷ 100 = 3 persen. Angka tersebut merupakan hasil TDD berdasarkan data itu saja dan belum membuktikan kepatuhan IEEE 1547.</p>
<p>Latihan: Arus harmonisa total 4 A dan IL = 160 A. Hitung TDD dan tuliskan dua informasi tambahan yang perlu dicatat agar hasil dapat ditafsirkan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menetapkan batas numerik universal tanpa merujuk tabel, definisi, dan kondisi pengujian yang berlaku. Tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Hasil harmonisa dilengkapi dengan catatan titik sambung, kondisi generator, rating DER, dan instrumen untuk mendukung evaluasi kepatuhan interkoneksi.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan arus fundamental sebagai penyebut TDD, menyebut TDD sebagai besaran IEEE 1547 tanpa memeriksa definisi, atau membandingkan pengukuran dari titik dan kondisi operasi yang berbeda.</p>
</details>

<details><summary><h3>E. Dokumentasi Uji Tipe dan Komisioning</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada bukti kepatuhan produk dan verifikasi instalasi di lokasi sebelum operasi paralel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun daftar dokumentasi yang dapat ditelusuri untuk pengujian tipe DER dan komisioning sistem interkoneksi.</p>
<h4>Poin bahasan</h4>
<p>Dokumentasi perlu membedakan laporan uji tipe dari hasil komisioning instalasi. Paket bukti sebaiknya mencantumkan identitas unit dan perangkat antarmuka, konfigurasi, kategori dan setelan yang disetujui, metode serta hasil uji, instrumen, tanggal, personel, dan penyimpangan. Untuk generator paralel, sertakan pemeriksaan sinkronisasi, fungsi volt-VAR bila digunakan, respons ride-through sesuai cakupan pengujian, dan hasil distorsi arus dengan definisi metrik yang jelas. Simpan persetujuan utilitas dan versi dokumen yang berlaku. [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Uji tipe menilai rancangan atau model peralatan berdasarkan prosedur yang ditetapkan. Komisioning memverifikasi pemasangan, konfigurasi, fungsi, dan dokumentasi pada lokasi proyek. Setelan adalah parameter proteksi atau kontrol yang disahkan untuk instalasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun daftar pemeriksaan dengan kolom: item, kriteria penerimaan, metode uji, hasil, bukti, dan persetujuan. Cocokkan nomor model serta firmware dengan sertifikat atau laporan uji tipe. Verifikasi polaritas PT dan CT, urutan fasa, batas sinkronisasi, logika izin pemutus, arah kontrol daya reaktif, dan setelan proteksi. Rekam nilai aktual, segel atau pengendalian perubahan setelan, serta tindak lanjut setiap ketidaksesuaian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Saat uji sinkronisasi DER 400 kVA, beda tegangan 8 persen, beda frekuensi 0,20 Hz, dan beda sudut 15° berada di dalam batas 10 persen, 0,3 Hz, dan 20° yang disebut untuk rating sampai dengan 500 kVA. Catatan komisioning tetap harus menunjukkan urutan fasa benar, hasil interlock, instrumen, dan persetujuan setelan.</p>
<p>Latihan: Buat daftar lima bukti yang akan diminta sebelum menerima paket komisioning generator paralel, termasuk satu bukti uji harmonisa.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini memberi kerangka dokumentasi, bukan pengganti prosedur sertifikasi, persyaratan utilitas, atau standar pengujian yang berlaku. Tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Dokumentasi menghubungkan hasil uji tipe dengan kondisi terpasang, termasuk sinkronisasi, pembagian MW dan MVAR, serta fungsi reverse power relay bila dipersyaratkan desain proteksi.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan sertifikat model tanpa memeriksa konfigurasi aktual, tidak mencatat versi setelan, memakai hasil uji tanpa kondisi dan titik ukur, atau tidak menutup tindak lanjut atas hasil yang gagal.</p>
</details>
</details>

<details>
<summary><h2>Bab 23: Studi Kasus Operasi Paralel Multi-Unit dan Sintesis Praktik Terbaik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konfigurasi tiga generator sinkron 2,5 MW, 11 kV, 50 Hz, pembagian beban aktif dan reaktif, pelepasan satu unit untuk pemeliharaan, serta evaluasi proteksi daya balik ANSI 32. Contoh pengaturan bersifat ilustratif; keputusan operasional wajib mengikuti data pabrikan, studi proteksi, prosedur lokasi, dan persetujuan personel berwenang.</p>

<details><summary><h3>A. Konfigurasi Sistem dan Persiapan Operasi Paralel</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: data nominal, pemeriksaan sebelum sinkronisasi, dan batas kemampuan yang digunakan dalam studi kasus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan model sistem tiga unit dan merangkum pemeriksaan yang diperlukan sebelum generator dioperasikan paralel dengan bus bersama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi terdiri atas tiga generator sinkron, masing-masing berdaya aktif nominal 2,5 MW, tegangan nominal 11 kV, dan frekuensi 50 Hz. Untuk contoh, faktor daya nominal diasumsikan 0,8 lagging sehingga kapasitas semu nominal tiap unit adalah 3,125 MVA.</li>
<li>Sebelum pemutus generator ditutup, cocokkan tegangan, frekuensi, urutan fasa, dan sudut fasa generator terhadap bus. Gunakan lampu sinkronisasi atau instrumen P.T. yang sesuai, interlock, serta prosedur operasi yang disetujui. [S1] [S2] [S4]</li>
<li>Verifikasi rasio dan polaritas P.T. serta C.T., fungsi pengukuran, pembagian beban MW dan MVAR, dan koordinasi proteksi. Rujukan untuk penerapan paralel dan proteksi harus diperiksa terhadap dokumentasi pabrikan serta standar yang berlaku di lokasi. [S3] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li><em>P</em>: daya aktif dalam MW; <em>Q</em>: daya reaktif dalam MVAR; <em>S</em>: daya semu dalam MVA.</li>
<li><em>V</em><sub>LL</sub>: tegangan antarfasa; <em>I</em><sub>L</sub>: arus saluran; <em>f</em>: frekuensi; <em>cos φ</em>: faktor daya.</li>
<li>Untuk contoh ini, kapasitas semu nominal per unit 3,125 MVA merupakan asumsi berdasarkan 2,5 MW pada faktor daya 0,8, bukan data nameplate yang berlaku universal.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Hubungan daya tiga fasa seimbang: S = √3 V<sub>LL</sub>I<sub>L</sub>, P = S cos φ, dan S² = P² + Q². Dengan asumsi nameplate tersebut, arus nominal perkiraan adalah 3,125 MVA ÷ (√3 × 11 kV) = 164,0 A. Sebelum penutupan pemutus, pastikan urutan fasa cocok, tegangan dan frekuensi berada dalam batas yang disetujui, serta beda sudut fasa memenuhi kriteria pabrikan dan prosedur lokasi. Jangan menggunakan contoh angka sebagai batas penutupan universal.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pada faktor daya nominal asumsi 0,8, daya semu satu unit adalah 2,5 MW ÷ 0,8 = 3,125 MVA. Arus saluran nominal perkiraan pada 11 kV adalah 3.125.000 ÷ (√3 × 11.000) = 164,0 A.</p>
<p><strong>Latihan:</strong> Dengan asumsi faktor daya nominal 0,8, hitung daya semu nominal gabungan tiga unit dan arus nominal perkiraan tiap unit pada 11 kV. Nyatakan asumsi yang digunakan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup penyelarasan tegangan, frekuensi, fasa, urutan fasa, lampu sinkronisasi atau P.T., pembagian MW dan MVAR, serta rele daya balik. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Konfigurasi dan pemeriksaan awal menjadi landasan untuk pembagian beban sebelum dan sesudah satu generator dilepas pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap angka kapasitas semu hasil asumsi sebagai rating nameplate tanpa memeriksanya.</li>
<li>Mengabaikan urutan fasa atau kesalahan rasio dan polaritas P.T. maupun C.T.</li>
<li>Menutup pemutus hanya berdasarkan satu indikasi, tanpa prosedur dan interlock yang berlaku.</li>
</ul>
</details>

<details><summary><h3>B. Pembagian Beban dan Transisi Satu Unit Keluar</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: mempertahankan pasokan bus bersama dan membagi MW serta MVAR secara terkendali ketika satu unit disiapkan untuk pemeliharaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan perencanaan pelepasan satu unit dari tiga unit paralel, dengan pemeriksaan kapasitas unit yang tersisa dan pembagian beban aktif serta reaktif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan beban aktif terutama dikelola melalui pengatur penggerak mula dan sistem pembagian MW; perubahan eksitasi dan pengaturan tegangan terkait dengan pembagian MVAR. Respons aktual bergantung pada jenis pengatur dan konfigurasi sistem. [S1] [S2]</li>
<li>Sebelum melepas unit, pastikan dua unit yang tersisa mampu melayani beban puncak yang diperkirakan, termasuk kebutuhan MVAR, batas arus, batas eksitasi, serta margin operasi yang ditentukan pabrikan.</li>
<li>Kurangi beban unit yang akan dilepas secara terkendali, amati pembagian MW/MVAR dan parameter bus, lalu buka pemutus sesuai urutan operasi yang disahkan. Pelepasan unit tidak boleh diasumsikan aman hanya karena total MW berada di bawah kapasitas aktif gabungan. [S3] [S4]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li><em>P</em><sub>beban</sub> dan <em>Q</em><sub>beban</sub>: kebutuhan aktif dan reaktif pada bus bersama.</li>
<li><em>P</em><sub>i</sub> dan <em>Q</em><sub>i</sub>: kontribusi aktif dan reaktif generator ke-i.</li>
<li>Berbagi beban setara berarti kontribusi tiap unit disesuaikan dengan kapasitas, batas operasi, serta pengaturan pembagian beban yang telah diverifikasi; bukan selalu pembagian angka yang sama.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk contoh pembagian setara, P<sub>i</sub> = P<sub>beban</sub>/n dan Q<sub>i</sub> = Q<sub>beban</sub>/n, dengan <em>n</em> jumlah unit beroperasi. Periksa S<sub>i</sub> = √(P<sub>i</sub>² + Q<sub>i</sub>²), arus, faktor daya, serta batas kemampuan generator. Prosedur: tinjau tren beban dan cadangan; pastikan kapasitas dua unit tersisa; turunkan kontribusi unit yang akan keluar secara bertahap; pantau bus, MW, MVAR, arus, dan alarm; kemudian buka pemutus dan amankan unit sesuai prosedur pemeliharaan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Misalkan beban bus 4,2 MW dan 1,8 MVAR. Dengan tiga unit berbagi setara, tiap unit memikul 1,4 MW dan 0,6 MVAR. Setelah satu unit dilepas dan dua unit berbagi setara, masing-masing memikul 2,1 MW dan 0,9 MVAR. Daya semu tiap unit setelah transisi adalah √(2,1² + 0,9²) = √5,22 = 2,285 MVA, di bawah asumsi rating 3,125 MVA. Pemeriksaan ini belum menggantikan verifikasi batas arus, eksitasi, faktor daya, kondisi aktual, dan persyaratan cadangan.</p>
<p><strong>Latihan:</strong> Beban bus adalah 4,6 MW dan 2,0 MVAR. Hitung MW, MVAR, dan MVA tiap unit jika dua unit berbagi setara; lalu bandingkan MVA hasil hitung dengan asumsi rating 3,125 MVA per unit.</p>
<h4>Batas Cakupan</h4>
<p>Contoh mengasumsikan pembagian setara untuk menjelaskan neraca beban. Bab ini tidak membahas islanding atau menetapkan urutan switching yang menggantikan prosedur lokasi.</p>
<h4>Keterkaitan</h4>
<p>Transisi yang direncanakan memberi konteks bagi evaluasi rele daya balik pada daya beban rendah di Subbab C.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Memeriksa MW saja tanpa menghitung MVAR, MVA, arus, dan kemampuan eksitasi.</li>
<li>Menganggap setelan pembagian beban selalu menghasilkan pembagian tepat sama.</li>
<li>Melepas unit tanpa pemantauan respons unit yang tersisa dan kondisi bus.</li>
</ul>
</details>

<details><summary><h3>C. Penalaan Ulang ANSI 32 pada Daya Beban Rendah</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: memahami potensi nuisance trip dan mengevaluasi setelan rele daya balik tanpa mengorbankan perlindungan penggerak mula.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pendekatan aman untuk menilai operasi ANSI 32 saat beban generator rendah dan menentukan kebutuhan verifikasi sebelum perubahan setelan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rele ANSI 32 mendeteksi arah daya berdasarkan besaran dan polaritas pengukuran yang dikonfigurasi. Pada generator sinkron, fungsi daya balik dapat melindungi penggerak mula dari kondisi ketika generator menyerap daya aktif dari bus. [S2] [S5]</li>
<li>Pada daya rendah, akurasi transduser, rasio dan polaritas C.T./P.T., toleransi pengukuran, fluktuasi daya, serta waktu tunda dapat memengaruhi keputusan rele. Diagnosis harus memeriksa rangkaian pengukuran dan rekaman kejadian sebelum mengubah setelan.</li>
<li>Ambang daya balik dan waktu operasi harus didasarkan pada kebutuhan penggerak mula, rekomendasi pabrikan, studi koordinasi, serta uji sekunder dan komisioning yang disetujui. Jangan menaikkan ambang atau menambah waktu tunda hanya untuk menghilangkan trip tanpa analisis risiko. [S3] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li>ANSI 32: fungsi rele arah daya. Tanda positif atau negatif bergantung pada konvensi polaritas dan arah daya yang dipilih dalam skema proteksi.</li>
<li><em>P</em><sub>set</sub>: ambang daya operasi yang disetujui; <em>t</em><sub>d</sub>: waktu tunda rele yang disetujui.</li>
<li>Daya balik sesaat dan durasi gangguan harus dinilai terhadap respons penggerak mula serta karakteristik rele, bukan melalui satu angka generik.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Daya aktif tiga fasa seimbang dapat diperiksa menggunakan P = √3 V<sub>LL</sub>I<sub>L</sub>cos φ, dengan tanda arah ditentukan oleh polaritas pengukuran dan konfigurasi rele. Prosedur evaluasi: amankan dan tinjau rekaman kejadian; verifikasi polaritas, rasio, serta kabel C.T./P.T.; cocokkan arah daya dan pengukuran rele dengan kondisi uji; bandingkan kejadian dengan kebutuhan pabrikan penggerak mula; lakukan studi koordinasi; minta persetujuan perubahan; lalu uji fungsi dan dokumentasikan hasil sebelum mengembalikan skema ke layanan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk ilustrasi pengukuran saja, bila generator pada 11 kV dan 50 A memiliki faktor daya 0,8, daya aktif terukur besarnya √3 × 11.000 × 50 × 0,8 = 762.102 W, atau sekitar 0,762 MW. Perhitungan ini tidak menetapkan ambang ANSI 32; arah aliran dan validitas pengukuran tetap harus diverifikasi.</p>
<p><strong>Latihan:</strong> Pada tegangan 11 kV, arus 20 A, dan faktor daya 0,75, hitung besar daya aktif tiga fasa. Sebutkan dua pemeriksaan yang diperlukan sebelum menilai pembacaan tersebut sebagai daya balik.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada prinsip evaluasi ANSI 32 saat daya rendah. Tidak ada setelan ambang atau waktu tunda yang ditetapkan sebagai nilai universal. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Keandalan fungsi ANSI 32 bergantung pada pengukuran dan kondisi operasi yang juga harus diperiksa dalam prosedur transisi Subbab B.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengubah setelan hanya untuk menghentikan trip tanpa memeriksa polaritas dan rangkaian pengukuran.</li>
<li>Menggunakan angka ambang generik tanpa data penggerak mula, rele, dan studi koordinasi.</li>
<li>Menganggap perubahan waktu tunda atau ambang tidak memengaruhi perlindungan mekanis.</li>
</ul>
</details>

<details><summary><h3>D. Verifikasi Sinkronisasi, Pembagian Beban, dan Proteksi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: langkah verifikasi setelah perubahan konfigurasi dan pemeriksaan perilaku pembagian beban sebelum operasi rutin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan kerangka pemeriksaan untuk memastikan sinkronisasi, pembagian MW/MVAR, dan fungsi proteksi sesuai rancangan setelah unit kembali beroperasi atau konfigurasi sistem berubah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa kecocokan tegangan, frekuensi, sudut fasa, dan urutan fasa sebelum penyambungan. Lampu sinkronisasi atau P.T. harus dipasang dan dibaca sesuai diagram serta prosedur sistem. [S1] [S2] [S4]</li>
<li>Sesudah penyambungan, amati pembagian MW dan MVAR, arus, tegangan bus, faktor daya, serta respons pengatur. Perubahan beban kecil yang terkendali dapat digunakan dalam uji yang direncanakan dan disetujui untuk mengonfirmasi respons sistem.</li>
<li>Uji rele dan rangkaian pengukuran mengikuti prosedur pabrikan serta program pemeliharaan. Verifikasi fungsi proteksi tidak berarti menonaktifkan perlindungan atau melakukan uji gangguan pada sistem yang sedang beroperasi. [S3] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li>Kesalahan pembagian beban: selisih antara kontribusi aktual tiap unit dan nilai atau proporsi yang ditargetkan dalam rancangan.</li>
<li>Uji fungsional: pemeriksaan terkontrol terhadap pengukuran, logika, alarm, dan keluaran rele menggunakan metode serta kondisi pengujian yang disetujui.</li>
<li>Rekaman tren: catatan bertanggal mengenai nilai operasi, kondisi unit, alarm, dan tindakan operator.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk target pembagian setara, hitung P<sub>target</sub> = P<sub>beban</sub>/n dan Q<sub>target</sub> = Q<sub>beban</sub>/n, lalu bandingkan dengan pengukuran tiap unit dan batas operasinya. Susun catatan sebelum, selama, dan sesudah pengujian; pastikan instrumen terkalibrasi; catat mode pengatur; tinjau alarm; dan minta pemeriksaan personel berwenang. Kriteria penerimaan harus berasal dari dokumen teknis proyek dan pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika dua unit berbagi beban 3,6 MW dan 1,2 MVAR secara setara, target tiap unit adalah 1,8 MW dan 0,6 MVAR. MVA tiap unit = √(1,8² + 0,6²) = √3,6 = 1,897 MVA. Nilai tersebut berada di bawah asumsi rating 3,125 MVA, tetapi tetap perlu diverifikasi terhadap batas arus, eksitasi, dan rating aktual.</p>
<p><strong>Latihan:</strong> Dua unit berbagi 4,0 MW dan 1,5 MVAR dengan target setara. Hitung target MW, MVAR, dan MVA per unit serta susun tiga parameter operasi yang perlu dicatat.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas verifikasi operasi paralel dan pengujian terencana. Pembahasan tidak mencakup islanding atau instruksi pengujian proteksi yang melanggar keselamatan.</p>
<h4>Keterkaitan</h4>
<p>Catatan verifikasi yang baik menjadi masukan bagi jadwal pemeliharaan dan ringkasan praktik operasional pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap pembacaan MW dan MVAR akurat tanpa memeriksa instrumen dan rangkaian pengukuran.</li>
<li>Menerima hasil pengujian tanpa kriteria proyek atau dokumentasi pabrikan.</li>
<li>Tidak mencatat konfigurasi, mode pengatur, atau perubahan setelan saat pengujian.</li>
</ul>
</details>

<details><summary><h3>E. Sintesis Praktik Terbaik Operasional dan Pemeliharaan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: menyatukan praktik operasi, pencatatan, pemeliharaan, dan pengelolaan perubahan untuk sistem tiga unit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum praktik yang membantu menjaga operasi paralel terkendali dan memastikan tindakan pemeliharaan dapat ditelusuri serta dievaluasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gunakan daftar periksa sinkronisasi yang mencakup tegangan, frekuensi, sudut fasa, urutan fasa, lampu sinkronisasi atau P.T., status interlock, dan komunikasi operator. [S1] [S2] [S4]</li>
<li>Catat MW, MVAR, arus, tegangan, frekuensi, faktor daya, alarm, perubahan beban, dan identitas unit secara konsisten. Tinjau kecenderungan untuk mendeteksi pembagian beban tidak wajar sebelum menjadi gangguan.</li>
<li>Kelola perubahan setelan, termasuk ANSI 32, melalui peninjauan teknis, persetujuan, salinan setelan, uji yang sesuai, dan pembaruan dokumen. Jadwal inspeksi dan pengujian proteksi mengikuti pabrikan, standar yang berlaku, dan program pemeliharaan fasilitas. [S3] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li>Daftar periksa: urutan verifikasi terdokumentasi sebelum, selama, dan sesudah tindakan operasi yang relevan.</li>
<li>Pengendalian perubahan: proses peninjauan, persetujuan, penerapan, pengujian, dan pencatatan modifikasi teknis.</li>
<li>Cadangan operasi: kapasitas tersedia yang dinilai sesuai kriteria fasilitas dan tidak hanya berdasarkan jumlah MW nameplate.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Sebelum melepas unit, bandingkan beban yang diperkirakan dengan kemampuan unit tersisa pada sisi MW, MVAR, MVA, arus, eksitasi, dan batas pabrikan. Terapkan pengurangan beban unit secara terkendali sesuai prosedur; pantau parameter bus dan unit; lalu dokumentasikan pembukaan pemutus serta status pengamanan pemeliharaan. Sebelum unit dikembalikan, verifikasi penyelesaian pekerjaan, uji yang disyaratkan, status proteksi, dan kesiapan sinkronisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dengan beban 4,2 MW dan 1,8 MVAR, dua unit berbagi setara masing-masing 2,1 MW dan 0,9 MVAR. Besar MVA tiap unit 2,285 MVA. Catatan operasi sebaiknya memuat nilai sebelum dan sesudah transisi, status alarm, setelan yang berlaku, serta identitas pemberi persetujuan. Penghitungan ini merupakan pemeriksaan awal, bukan persetujuan otomatis untuk melepas unit.</p>
<p><strong>Latihan:</strong> Rancang daftar periksa singkat untuk melepas satu dari tiga unit 2,5 MW, 11 kV, 50 Hz guna pemeliharaan. Daftar harus mencakup setidaknya satu pemeriksaan kapasitas, dua parameter pembagian beban, satu pemeriksaan proteksi, dan satu persyaratan dokumentasi.</p>
<h4>Batas Cakupan</h4>
<p>Sintesis ini terbatas pada operasi paralel generator, sinkronisasi, pembagian MW/MVAR, rele daya balik, dan pemeliharaan terkait. Bab ini tidak membahas islanding.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum pemeriksaan konfigurasi, transisi pelepasan unit, evaluasi ANSI 32, dan verifikasi teknis yang diuraikan pada Subbab A sampai D.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengandalkan ingatan operator tanpa daftar periksa dan pencatatan yang dapat ditelusuri.</li>
<li>Mengembalikan unit ke layanan tanpa memastikan status pekerjaan, setelan, dan proteksi.</li>
<li>Menyetujui perubahan setelan tanpa tinjauan teknis, pengujian, dan pembaruan dokumen.</li>
</ul>
</details>
</details>
