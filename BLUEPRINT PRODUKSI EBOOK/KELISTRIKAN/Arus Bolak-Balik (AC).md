<details>
<summary><strong>Buku 1: Fondasi Arus Bolak-Balik dan Bentuk Gelombang Sinusoidal</strong></summary>

**Fokus:** Membangun bahasa dasar arus bolak-balik: bentuk gelombang sinus, besaran amplitudo, frekuensi, dan fasa, nilai efektif dan rata-rata, konvensi tanda, serta perilaku daya sesaat pada tiap elemen pasif secara terpisah.

**Posisi dalam seri:** Buku pembuka dari dua belas buku; menyediakan pengertian, konvensi, dan keterampilan membaca gelombang yang dipakai seluruh buku berikutnya, dari fasor sampai pengukuran eksperimen.

**Prasyarat:** Aljabar sekolah menengah (manipulasi persamaan, pangkat, dan akar) serta pengertian dasar arus, tegangan, dan resistansi dari materi arus searah; trigonometri yang diperlukan disegarkan kembali pada Bab 2 sehingga pembaca tidak dituntut menguasainya lebih dahulu.

**Jalur inti dan pengayaan:** Jalur inti mencakup Bab 1 sampai Bab 15 yang wajib dibaca berurutan; Bab 2 boleh dibaca sambil lalu oleh pembaca yang telah lancar trigonometri; Bab 9, Bab 10, dan Bab 16 bersifat pengayaan yang memperkaya pemahaman bentuk gelombang dan melatih penerapan berangka.

**Capaian pembelajaran:** Pembaca mampu membaca persamaan gelombang sinusoidal beserta seluruh parameternya, menghitung nilai puncak, puncak ke puncak, efektif, dan rata-rata, menjelaskan beda fasa dua gelombang berfrekuensi sama, menerapkan konvensi tanda tegangan-arus secara konsisten, serta menjelaskan perilaku daya sesaat pada resistor, induktor, dan kapasitor.

**Batas cakupan:** Belum memakai fasor dan bilangan kompleks (Buku 2), belum memakai impedansi (Buku 3), pembahasan daya berhenti pada daya sesaat tiap elemen tanpa perumusan daya aktif, reaktif, dan semu (Buku 5), osiloskop hanya pada pembacaan dasar (Buku 12), dan prosedur keselamatan rinci milik berkas Keselamatan Kerja Kelistrikan. Standar produksi seluruh seri: checklist berikut berlaku otomatis pada setiap Brief yang meminta hitungan sehingga tidak perlu diulang di tiap Brief, yaitu penulis wajib mendefinisikan simbol dan konvensi tanda, menyatakan asumsi serta batas model, memakai satuan SI pada data dan hasil, dan memeriksa dimensi; semua besaran numerik pada contoh harus disertai satuan. Khusus Brief yang memuat data numerik atau meminta hasil angka, Brief itu wajib menyebut eksplisit satuan SI data dan hasil serta pemeriksaan dimensinya.

<details>
<summary><strong>Bab 1: Arus Bolak-Balik Dibandingkan Arus Searah dan Alasan Pemilihannya</strong></summary>

**Fokus bab:** Menetapkan pembeda mendasar arus searah dan arus bolak-balik serta alasan teknis sistem tenaga memilih arus bolak-balik sebagai baku penyaluran.

**Capaian bab:** Pembaca mampu menjelaskan perbedaan DC dan AC dari bentuk gelombangnya, menyebutkan alasan transformasi tegangan sebagai keunggulan utama AC, dan menyebut situasi ketika DC tetap lebih tepat.

**Batas bab:** Berhenti pada perbandingan kualitatif dan satu ilustrasi angka; besaran AC dikuantifikasi mulai Bab 4, nilai efektif di Bab 7, dan konversi AC-DC tidak dibahas karena milik berkas Elektronika Daya.

<details>
<summary>A. Karakteristik Arus Searah dan Sumbernya yang Konstan</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan karakteristik arus searah beserta sumber-sumbernya yang konstan. Cakupan: definisi DC sebagai arus yang besar dan arahnya tetap terhadap waktu, contoh sumber seperti baterai, aki, dan keluaran catu daya DC, grafik arus terhadap waktu berupa garis mendatar, serta pemakaian umum pada elektronika dan penyimpanan energi. Kedalaman: penjelasan kualitatif disertai satu sketsa grafik yang diberi label sumbu dan nilai, tanpa analisis rangkaian. Notasi: i(t) untuk arus sesaat dalam ampere, I untuk arus konstan dalam ampere, dan t untuk waktu dalam sekon, semuanya didefinisikan pada kemunculan pertama. Asumsi dan batas: sumber dianggap konstan ideal tanpa riak; DC beriak hanya disinggung sebagai pengait ke Buku 11 dan tidak dianalisis. Kesalahan umum: menganggap setiap sumber berbaterai pasti ideal konstan tanpa memperhatikan penurunan tegangan saat berbeban. Keterkaitan: menjadi pembanding bagi subbab B dan motivasinya dipakai ulang pada Bab 7 subbab A ketika gagasan kesetaraan pemanasan diperkenalkan.

</details>

<details>
<summary>B. Karakteristik Arus Bolak-Balik dan Arahnya yang Berubah Periodik</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan karakteristik arus bolak-balik sebagai arus yang besar dan arahnya berubah secara periodik. Cakupan: definisi AC, sketsa grafik arus terhadap waktu berbentuk sinus dengan setengah siklus positif dan negatif, makna pengulangan periodik, serta contoh sumber AC seperti jaringan listrik dan alternator. Kedalaman: pengenalan kualitatif dengan satu sketsa grafik; persamaan matematis sinusoidal baru disajikan di Bab 4 dan tidak diturunkan di sini. Notasi: i(t) untuk arus sesaat dalam ampere dan t untuk waktu dalam sekon; istilah periode diperkenalkan secara visual tanpa simbol terlebih dahulu. Asumsi dan batas: hanya AC periodik yang dibahas; sinyal acak dan tidak periodik berada di luar cakupan seluruh buku. Kesalahan umum: mengira AC hanyalah arus yang besarnya berubah padahal arahnya juga berbalik setiap setengah siklus. Keterkaitan: menyambung subbab A sebagai pasangan pembanding dan menjadi fondasi bagi Bab 4 tentang anatomi gelombang sinusoidal.

</details>

<details>
<summary>C. Sejarah Persaingan Distribusi Listrik dan Kemenangan Sistem AC</summary>

**Brief:** Tujuan: pembaca dapat menceritakan secara ringkas konteks historis persaingan distribusi DC dan AC serta faktor teknis penentu kemenangannya. Cakupan: upaya elektrifikasi kota pada akhir abad kesembilan belas, keterbatasan distribusi DC bertegangan rendah untuk jarak jauh, peran transformator dalam menaikkan dan menurunkan tegangan AC, serta konsekuensi pilihan itu bagi arsitektur jaringan listrik modern. Kedalaman: narasi historis dua sampai tiga paragraf yang berfokus pada argumen teknis, bukan pada detail tanggal dan tokoh. Notasi: tidak memperkenalkan simbol baru; istilah transformator, tegangan tinggi, dan rugi saluran didefinisikan singkat pada kemunculan pertama. Asumsi dan batas: sejarah dipakai sebagai motivasi belajar; klaim peristiwa dibatasi pada fakta yang lazim diterima literatur teknik dan tidak memerlukan angka yang harus diverifikasi. Kesalahan umum: mereduksi pembahasan menjadi kisah persaingan tokoh sehingga melupakan argumen teknis inti tentang transformasi tegangan. Keterkaitan: menyambung subbab D yang memperinci keunggulan transformasi dan menjadi motivasi mempelajari seluruh seri AC sampai Buku 10 tentang sistem tiga fasa.

</details>

<details>
<summary>D. Kemudahan Transformasi Tegangan sebagai Keunggulan Utama AC</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa kemudahan transformasi tegangan menjadikan AC unggul untuk penyaluran daya jarak jauh. Cakupan: prinsip bahwa transformator hanya bekerja pada arus yang berubah terhadap waktu, penaikan tegangan untuk transmisi guna memperkecil arus saluran, penurunan tegangan untuk distribusi dan konsumsi, serta hubungan kualitatif rugi penghantar terhadap kuadrat arus. Kedalaman: penjelasan kualitatif disertai satu ilustrasi angka perbandingan arus pada dua tingkat tegangan untuk daya kirim yang sama; teori transformator menjadi milik Buku 9 dan berkas Transformator. Notasi: P untuk daya dalam watt, V untuk tegangan dalam volt, dan I untuk arus dalam ampere, didefinisikan saat ilustrasi disusun. Asumsi dan batas: ilustrasi mengandaikan daya terkirim sama dan hambatan saluran tetap; rugi transformator belum diperhitungkan dan dinyatakan sebagai penyederhanaan; hasil ilustrasi diperiksa dimensinya melalui hubungan P = V I. Kesalahan umum: mengklaim transformator dapat menaikkan tegangan DC sama mudahnya dengan AC. Keterkaitan: menjadi fondasi efisiensi penyaluran pada Buku 6 Bab 1 sampai Bab 3 dan menyambung Buku 9 Bab 9 tentang transformator ideal.

</details>

<details>
<summary>E. Situasi Ketika Arus Searah Tetap Menjadi Pilihan yang Tepat</summary>

**Brief:** Tujuan: pembaca dapat mengidentifikasi situasi ketika DC lebih tepat dipilih daripada AC dan menjelaskan alasannya. Cakupan: rangkaian elektronika dan penyimpanan energi berbasis baterai, proses elektrokimia seperti penyepuhan dan elektrolisis, transmisi jarak sangat jauh berbasis konverter, serta pembangkitan energi surya yang secara alami menghasilkan DC. Kedalaman: enumerasi empat sampai lima kasus disertai penjelasan satu sampai dua kalimat per kasus; perancangan konverter tidak disentuh karena milik berkas Elektronika Daya. Notasi: tidak ada simbol baru; istilah konverter dan penyearah didefinisikan singkat pada kemunculan pertama. Asumsi dan batas: pembahasan dibatasi pada kesesuaian aplikasi, bukan perbandingan ekonomi rinci; klaim keunggulan per kasus dinyatakan sebagai kecenderungan umum, bukan hukum mutlak. Kesalahan umum: menyimpulkan bahwa AC selalu unggul pada semua keadaan sehingga mengabaikan dominasi DC di tingkat perangkat elektronika. Keterkaitan: melengkapi perbandingan Bab 1 dan menjadi pengait ke Buku 11 Bab 1 yang membahas penyearah sebagai beban nonlinier penghasil gelombang tak sinusoidal.

</details>

<details>
<summary>F. Besaran AC yang Ditemui pada Instalasi Rumah dan Industri</summary>

**Brief:** Tujuan: pembaca dapat menyebutkan besaran-besaran AC yang lazim dijumpai pada instalasi nyata beserta orde besarnya. Cakupan: tegangan rumah satu fasa 220 V dan tegangan garis tiga fasa 380 V dalam praktik Indonesia, frekuensi jaringan 50 Hz, daya peralatan rumah tangga dalam rentang puluhan watt sampai beberapa kilowatt, arus beban industri dalam puluhan sampai ratusan ampere, serta makna angka-angka pada pelat nama dan meteran listrik. Kedalaman: pengenalan dan pembacaan angka beserta satuannya tanpa perhitungan lanjutan; angka dipakai sebagai konteks pengenal. Notasi: V untuk tegangan dalam volt, f untuk frekuensi dalam hertz, P untuk daya dalam watt, dan I untuk arus dalam ampere. Asumsi dan batas: angka tipikal merujuk praktik umum Indonesia dan ditandai sebagai nilai kontekstual yang perlu verifikasi standar setempat bila dikutip sebagai ketentuan resmi; nilai per pelanggan bergantung daya tersambung. Kesalahan umum: membaca angka 220 V pada pelat nama sebagai tegangan puncak, padahal itu nilai efektif yang baru didefinisikan pada Bab 7. Keterkaitan: angka-angka konteks ini dipakai ulang pada Bab 7 subbab E dan menjadi data awal studi kasus Bab 16 serta sistem tiga fasa Buku 10 Bab 4.

</details>

</details>

<details>
<summary><strong>Bab 2: Prasyarat Trigonometri untuk Analisis AC</strong></summary>

**Fokus bab:** Menyegarkan alat trigonometri yang secara langsung dipakai membaca dan memanipulasi gelombang sinusoidal.

**Capaian bab:** Pembaca lancar mengubah satuan sudut, membaca grafik sinus dan kosinus, memakai identitas sudut untuk menggabungkan gelombang, dan menentukan waktu dari nilai gelombang.

**Batas bab:** Trigonometri disajikan hanya sejauh yang dibutuhkan AC; penurunan identitas secara lengkap milik rujukan matematika; belum diterapkan pada persamaan rangkaian yang sesungguhnya.

<details>
<summary>A. Pengukuran Sudut dalam Radian dan Derajat</summary>

**Brief:** Tujuan: pembaca dapat mengonversi sudut antara derajat dan radian serta menjelaskan mengapa radian dipakai secara alami pada persamaan gelombang AC. Cakupan: definisi radian sebagai rasio panjang busur terhadap jari-jari, kesetaraan 180 derajat sama dengan π radian, nilai radian sudut-sudut istimewa 30, 45, 60, 90, 120, 180, dan 360 derajat, serta kaitan satu siklus penuh gelombang dengan 2π radian. Kedalaman: kelancaran prosedural konversi dua arah dengan beberapa contoh angka; konversi disajikan sebagai senarai bernomor, bukan tabel. Notasi: θ untuk sudut, π sebagai konstanta lingkaran; satuan derajat dan radian disebut eksplisit pada setiap angka sehingga pemeriksaan dimensi sudut konsisten. Asumsi dan batas: sudut diperlakukan sebagai besaran tak berdimensi; campuran satuan dalam satu persamaan dilarang dan dinyatakan tegas. Kesalahan umum: mencampur derajat dan radian dalam satu perhitungan, misalnya menghitung sinus dari setengah π yang dimaksudkan sebagai derajat. Keterkaitan: menjadi prasyarat Bab 4 sampai Bab 6 yang menuliskan argumen (ωt + φ) dan Buku 2 Bab 4 yang mengonversi sudut fasor.

</details>

<details>
<summary>B. Grafik Fungsi Sinus dan Kosinus serta Periodisitasnya</summary>

**Brief:** Tujuan: pembaca dapat mensketsa dan membaca grafik fungsi sinus serta kosinus berikut periode dan nilai-nilai kuncinya. Cakupan: bentuk grafik pada satu dan dua siklus, nilai fungsi pada sudut istimewa 0, π/2, π, 3π/2, dan 2π, periodisitas 2π untuk kedua fungsi, serta pembacaan titik maksimum, minimum, dan titik nol beserta kemiringannya. Kedalaman: sketsa dari titik-titik kunci tanpa kalkulus; grafik menjadi alat visual utama untuk gelombang tegangan dan arus pada seluruh buku. Notasi: sin θ dan cos θ sebagai fungsi tak berdimensi; sumbu mendatar boleh berupa sudut θ dalam radian atau waktu t dalam sekon, keduanya didefinisikan saat dipakai. Asumsi dan batas: amplitudo fungsi dianggap satu; penskalaan ke amplitudo Vm baru dilakukan di Bab 4. Kesalahan umum: mengira periode fungsi sinus adalah π atau menggambar bentuk yang terbalik fasa tanpa disadari. Keterkaitan: langsung dipakai Bab 4 untuk sketsa gelombang sinusoidal dan Bab 9 untuk membandingkannya dengan gelombang persegi, segitiga, dan gigi gergaji.

</details>

<details>
<summary>C. Pergeseran Fasa antara Fungsi Sinus dan Kosinus</summary>

**Brief:** Tujuan: pembaca dapat menunjukkan bahwa kosinus adalah sinus yang bergeser 90 derajat dan memakai relasi itu untuk menyeragamkan bentuk gelombang. Cakupan: identitas cos θ = sin(θ + π/2), verifikasi visual pada dua grafik yang ditumpangkan, pengertian mendahului dan tertinggal untuk dua fungsi berfrekuensi sama, serta alasan penyeragaman bentuk penting sebelum gelombang dibandingkan atau dijumlahkan. Kedalaman: identitas dinyatakan lalu diverifikasi numerik pada tiga sampai empat sudut istimewa; penurunan dari lingkaran satuan tidak dilakukan. Notasi: sudut pergeseran π/2 radian atau 90 derajat disebut eksplisit satuannya pada tiap kemunculan. Asumsi dan batas: kedua fungsi beramplitudo sama dan berfrekuensi sama; beda fasa sembarang antara dua gelombang ditangani terpisah pada Bab 11. Kesalahan umum: menyatakan sinus mendahului kosinus tanpa menyebut besar pergeserannya atau terbalik menyebut arah pergeseran. Keterkaitan: menjadi jembatan ke Bab 6 tentang sudut fasa awal dan ke Buku 2 Bab 11 subbab B tentang penyeragaman sinus ke kosinus sebelum transformasi fasor.

</details>

<details>
<summary>D. Identitas Jumlah dan Selisih Sudut yang Dipakai pada AC</summary>

**Brief:** Tujuan: pembaca dapat memakai identitas jumlah dan selisih sudut untuk menjabarkan dan menggabungkan ungkapan sinusoidal. Cakupan: identitas sinus dan kosinus dari jumlah serta selisih dua sudut, penjabaran sin(ωt + φ) menjadi gabungan suku sin ωt dan cos ωt, dan pemakaian sebaliknya untuk menggabungkan dua suku berfrekuensi sama menjadi satu sinusoida tunggal. Kedalaman: identitas dipakai langsung tanpa pembuktian; prosedur penggabungan ditunjukkan pada satu contoh berangka lengkap. Notasi: A dan B sebagai sudut dengan satuan konsisten, ω dalam radian per sekon, φ dalam radian atau derajat dengan penyebutan eksplisit. Asumsi dan batas: identitas berlaku untuk semua sudut riil; penerapan dibatasi pada bentuk sinusoidal berfrekuensi sama karena hanya bentuk itu yang terbahas di buku ini. Kesalahan umum: salah tanda pada identitas selisih sudut dan mencampur satuan derajat dengan radian di dalam satu identitas. Keterkaitan: dipakai Bab 7 subbab B pada penurunan nilai efektif dan Buku 2 Bab 13 subbab B yang menggabungkan sinusoida berfrekuensi sama melalui fasor.

</details>

<details>
<summary>E. Relasi Segitiga Siku-Siku untuk Menggabungkan Amplitudo Komponen</summary>

**Brief:** Tujuan: pembaca dapat menggabungkan dua komponen yang saling tegak lurus menjadi satu besaran resultan lengkap dengan besar dan arahnya. Cakupan: teorema Pythagoras untuk resultan dua komponen tegak lurus, definisi tangens sebagai rasio sisi depan terhadap sisi samping, contoh menggabungkan komponen A sin ωt dan B cos ωt menjadi amplitudo √(A² + B²) dengan sudut arctan(B/A), serta pertimbangan kuadran saat menentukan sudut resultan. Kedalaman: prosedur diterapkan pada satu contoh numerik penuh; penurunan formal trigonometri dilewati. Notasi: A dan B sebagai amplitudo komponen dengan satuan sama, misalnya volt; resultan bersatuan sama; sudut dinyatakan dalam derajat atau radian secara eksplisit dan diperiksa kewajarannya terhadap kuadran. Asumsi dan batas: kedua komponen wajib berfrekuensi sama dan berbeda fasa 90 derajat; syarat ini dipenuhi pasangan sinus dan kosinus; bila frekuensi berbeda, penggabungan cara ini tidak berlaku dan dirujuk ke Buku 4 Bab 9. Kesalahan umum: menjumlahkan dua amplitudo secara aritmetik seolah fasanya sama. Keterkaitan: menjadi dasar matematis Buku 2 Bab 3 dan Bab 4 tentang bentuk polar dan konversinya serta segitiga impedansi pada Buku 3 Bab 5.

</details>

<details>
<summary>F. Menyelesaikan Persamaan Trigonometri Sederhana untuk Menentukan Waktu</summary>

**Brief:** Tujuan: pembaca dapat menentukan waktu ketika gelombang sinusoidal mencapai nilai tertentu melalui penyelesaian persamaan trigonometri sederhana. Cakupan: penyelesaian persamaan berbentuk sin(ωt + φ) = c untuk t, nilai utama arcus sinus beserta solusi kedua di dalam satu siklus, contoh menentukan waktu tegangan pertama kali mencapai nilai puncak, dan interpretasi solusi banyak karena sifat periodik. Kedalaman: prosedur lengkap pada dua contoh berangka; solusi umum dengan penambahan kelipatan periode dinyatakan tanpa pembuktian. Notasi: t dalam sekon, ω dalam radian per sekon, φ dalam radian, c tak berdimensi pada rentang −1 sampai 1; satuan hasil disebut eksplisit dan diperiksa dimensinya melalui hubungan ωt yang harus bersudut radian. Asumsi dan batas: persamaan memiliki solusi hanya bila nilai mutlak c tidak melebihi 1; kasus di luar rentang itu dinyatakan tidak bersolusi. Kesalahan umum: hanya mengambil nilai utama arcus sinus sehingga kehilangan solusi kedua di dalam siklus yang sama. Keterkaitan: dipakai Bab 11 subbab D untuk menghitung beda fasa dari selisih waktu dan menyambung Buku 12 Bab 4 tentang pengukuran beda fasa melalui selisih waktu dua jejak.

</details>

</details>

<details>
<summary><strong>Bab 3: Sumber Sinusoidal Ideal dan Pembangkitan Tegangan AC</strong></summary>

**Fokus bab:** Menetapkan model sumber sinusoidal ideal dan gambaran fisis pembangkitannya pada generator.

**Capaian bab:** Pembaca mampu menyatakan karakteristik sumber sinusoidal ideal, menjelaskan model kumparan berputar dalam medan magnet, dan menyebut frekuensi nominal sistem tenaga beserta alasannya.

**Batas bab:** Generator nyata dengan regulasi tegangan, rugi, dan kendalinya tidak dibahas karena milik berkas Pembangkit Tenaga Listrik; model ideal di sini hanya menjadi sumber bagi analisis rangkaian.

<details>
<summary>A. Sumber Tegangan Sinusoidal Ideal dan Simbol Rangkaiannya</summary>

**Brief:** Tujuan: pembaca dapat mengenali dan menggambar sumber tegangan sinusoidal ideal pada diagram rangkaian beserta pelabelannya. Cakupan: definisi sumber ideal yang tegangan terminalnya mengikuti fungsi sinusoidal terlepas dari arus yang ditarik, simbol lingkaran dengan tanda gelombang sinus di dalamnya, pelabelan amplitudo dan frekuensi pada gambar, serta perbedaannya terhadap simbol sumber DC ideal. Kedalaman: pengenalan dan penggambaran yang benar; karakteristik sumber nyata tidak dibahas. Notasi: v_s(t) = Vm sin(ωt + φ) sebagai tegangan sumber dalam volt, Vm amplitudo puncak dalam volt, ω frekuensi sudut dalam radian per sekon, dan φ sudut fasa awal dalam derajat atau radian yang disebut eksplisit. Asumsi dan batas: impedansi dalam sumber dianggap nol; pengaruh impedansi sumber baru muncul pada Buku 4 Bab 10 melalui rangkaian ekivalen Thevenin. Kesalahan umum: menggambar simbol sumber AC tetapi memberinya label nilai puncak tanpa menyebut satuannya. Keterkaitan: sumber model ini menjadi masukan seluruh analisis Bab 4 sampai Bab 16 dan seluruh buku berikutnya mulai Buku 2.

</details>

<details>
<summary>B. Kumparan Berputar dalam Medan Magnet sebagai Model Generator</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan gambaran fisis pembangkitan tegangan bolak-balik oleh kumparan yang berputar dalam medan magnet. Cakupan: susunan kumparan, medan magnet, dan cincin geser, pengertian fluks magnet yang menembus kumparan, perubahan fluks akibat perputaran sebagai sumber tegangan imbas, serta kaitan kecepatan putar dengan frekuensi gelombang yang dihasilkan. Kedalaman: penjelasan kualitatif disertai satu sketsa susunan; hukum imbas Faraday dinyatakan sebagai prinsip tanpa penurunan matematis penuh karena penurunan formalnya milik berkas fisika dan tidak dibutuhkan bab-bab berikutnya. Notasi: fluks magnet dilambangkan Φ dalam weber, jumlah lilitan N tanpa satuan, dan frekuensi f dalam hertz; setiap lambang didefinisikan pada kemunculan pertama. Asumsi dan batas: medan magnet dianggap seragam dan putaran dianggap berkecepatan tetap; kondisi transien saat generator dihidupkan tidak dibahas. Kesalahan umum: mengira tegangan timbul karena kumparan menyentuh magnet, bukan karena perubahan fluks yang menembus kumparan. Keterkaitan: model ini dipakai lagi secara ringkas pada Buku 9 Bab 1 dan Bab 2 ketika induktansi dan fluks bersama diperkenalkan.

</details>

<details>
<summary>C. Alasan Bentuk Gelombang yang Dihasilkan Bersifat Sinusoidal</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa tegangan imbas generator ideal berbentuk sinus terhadap waktu. Cakupan: ketergantungan fluks yang menembus kumparan pada kosinus sudut putar, laju perubahan fluks yang menghasilkan bentuk sinus, pengertian bahwa perputaran seragam memetakan sudut linear terhadap waktu, dan alasan bentuk sinus istimewa karena turunannya tetap berbentuk sinus. Kedalaman: penjelasan sebab-akibat dua sampai tiga paragraf tanpa penurunan kalkulus formal; sifat turunan sinus dipakai sebagai argumen kualitatif. Notasi: sudut putar θ dalam radian, waktu t dalam sekon, dan hubungan θ = ωt diperkenalkan dengan ω dalam radian per sekon. Asumsi dan batas: berlaku untuk medan seragam dan putaran seragam; generator nyata dapat menghasilkan gelombang terdistorsi yang menjadi topik Buku 11. Kesalahan umum: menganggap bentuk sinus sebagai kebetulan tanpa kaitan dengan geometri perputaran. Keterkaitan: menjadi dasar penerimaan gelombang sinus sebagai bentuk baku Bab 4 dan alasan pemakaian fasor pada Buku 2 Bab 10.

</details>

<details>
<summary>D. Frekuensi Nominal Sistem Tenaga 50 Hz dan 60 Hz</summary>

**Brief:** Tujuan: pembaca dapat menyebutkan frekuensi nominal sistem tenaga di berbagai wilayah dan menjelaskan faktor yang menentukannya. Cakupan: frekuensi 50 Hz sebagai baku Indonesia dan sebagian besar Eropa serta Asia, frekuensi 60 Hz di Amerika Utara dan sebagian Asia, kaitan frekuensi dengan kecepatan putar dan jumlah kutub generator secara kualitatif, dan alasan kedua baku hidup berdampingan secara historis. Kedalaman: pengenalan angka baku beserta konteks; hubungan kecepatan putar, jumlah kutub, dan frekuensi dinyatakan sebagai pengertian tanpa penurunan. Notasi: f dalam hertz; angka 50 Hz dan 60 Hz selalu ditulis dengan satuannya. Asumsi dan batas: frekuensi jaringan nyata berfluktuasi kecil di sekitar nilai nominal; analisis fluktuasi frekuensi milik berkas Sistem Tenaga Listrik. Kesalahan umum: mengira semua negara memakai 50 Hz atau mencampur data peralatan 60 Hz ke perhitungan jaringan 50 Hz. Keterkaitan: angka 50 Hz menjadi frekuensi kerja contoh-contoh hitungan seluruh seri, pertama kali dipakai pada Bab 5 subbab E dan studi kasus Bab 16.

</details>

<details>
<summary>E. Sumber Arus Sinusoidal Ideal dan Pemakaiannya dalam Analisis</summary>

**Brief:** Tujuan: pembaca dapat mengenali sumber arus sinusoidal ideal dan menjelaskan kapan model itu dipakai dalam analisis rangkaian. Cakupan: definisi sumber arus ideal yang mengalirkan arus sinusoidal terlepas dari tegangan terminalnya, simbol dan pelabelannya, pemakaian sebagai model penyederhana bagi pembangkit arus dan rangkaian elektronik tertentu, serta hubungan sumber arus dan sumber tegangan melalui transformasi sumber. Kedalaman: pengenalan model dan satu contoh pemakaian singkat; transformasi sumber hanya disebut dan rinciannya menjadi milik Buku 4 Bab 11. Notasi: i_s(t) = Im sin(ωt + φ) dengan Im amplitudo arus puncak dalam ampere; satuan setiap besaran disebut eksplisit. Asumsi dan batas: admitansi dalam sumber dianggap nol sehingga benar-benar ideal; sumber nyata selalu memiliki batas kepatuhan tegangan yang perlu dinyatakan penulis bila contoh memakainya. Kesalahan umum: menganggap sumber arus dapat dipasang paralel sembarangan tanpa memperhatikan arah referensi arusnya. Keterkaitan: melengkapi subbab A dan dipakai pada analisis superposisi Buku 4 Bab 8 serta rangkaian sumber bergantung Buku 4 Bab 13.

</details>

<details>
<summary>F. Informasi pada Pelat Nama Sumber AC dan Maknanya</summary>

**Brief:** Tujuan: pembaca dapat membaca pelat nama sumber atau perangkat AC dan menerjemahkan setiap angka menjadi besaran yang dipelajari bab ini. Cakupan: arti tegangan nominal sebagai nilai efektif, arti frekuensi nominal, arti daya atau arus nominal, arti jumlah fasa pada perangkat tiga fasa, dan cara menerjemahkan pelat nama menjadi parameter Vm, f, dan P untuk perhitungan. Kedalaman: pembacaan terbimbing pada dua contoh pelat nama fiktif yang realistis; perhitungan lanjutan ditunda ke Bab 7 dan Bab 16. Notasi: V untuk tegangan efektif dalam volt, f dalam hertz, P dalam watt, dan I dalam ampere; tiap angka pelat nama dipasangkan dengan simbolnya. Asumsi dan batas: pelat nama menyatakan nilai nominal pada kondisi kerja yang ditentukan pabrikan; penyimpangan kondisi nyata dibahas pada Buku 11 dan berkas Pengukuran Listrik. Kesalahan umum: menafsirkan tegangan pelat nama sebagai tegangan puncak sehingga seluruh perhitungan berikutnya salah sebesar faktor √2. Keterkaitan: menjadi pengait langsung ke Bab 7 subbab E tentang 220 V sebagai nilai efektif dan ke studi kasus Bab 16 subbab A.

</details>

</details>

<details>
<summary><strong>Bab 4: Anatomi Gelombang Sinusoidal v(t) = Vm sin(ωt + φ)</strong></summary>

**Fokus bab:** Membedah persamaan gelombang sinusoidal menjadi parameter-parameter yang masing-masing bermakna fisis dan dapat dibaca dari grafik.

**Capaian bab:** Pembaca mampu menuliskan persamaan gelombang dari parameternya, mensketsa gelombangnya, dan membaca kembali parameter dari grafik dengan satuan yang benar.

**Batas bab:** Hanya gelombang sinusoidal tunggal; gabungan dua gelombang dibahas di Bab 11, bentuk gelombang lain di Bab 9, dan representasi fasor dari persamaan ini menjadi milik Buku 2.

<details>
<summary>A. Nilai Sesaat dan Maknanya pada Waktu Tertentu</summary>

**Brief:** Tujuan: pembaca dapat menghitung dan menafsirkan nilai sesaat gelombang sinusoidal pada waktu tertentu. Cakupan: definisi nilai sesaat v(t) sebagai tegangan pada satu saat, contoh menghitung v pada beberapa waktu terpilih dalam satu siklus, penelusuran perubahan nilai dari nol ke puncak lalu kembali, dan makna tanda negatif sebagai polaritas yang berbalik. Kedalaman: substitusi langsung ke persamaan dengan kalkulasi contoh lengkap untuk tiga waktu; tanpa kalkulus. Notasi: v(t) dalam volt, t dalam sekon, Vm dalam volt, ω dalam radian per sekon, dan φ dalam radian atau derajat yang disebut eksplisit; setiap hasil numerik disertai satuan volt dan diperiksa kewajarannya terhadap rentang −Vm sampai +Vm. Asumsi dan batas: persamaan dianggap menggambarkan gelombang ideal tanpa distorsi; alat ukur nyata tidak menampilkan nilai sesaat melainkan nilai efektif yang dibahas Bab 7 dan Bab 8. Kesalahan umum: memasukkan argumen bersatuan derajat ke fungsi sinus yang disetel radian atau sebaliknya. Keterkaitan: menyambung Bab 2 subbab F tentang menentukan waktu dari nilai gelombang dan menjadi dasar pembacaan osiloskop pada Bab 15.

</details>

<details>
<summary>B. Amplitudo Puncak Vm dan Nilai Puncak ke Puncak</summary>

**Brief:** Tujuan: pembaca dapat membedakan amplitudo puncak dan nilai puncak ke puncak serta menghitung keduanya dari persamaan atau grafik. Cakupan: definisi Vm sebagai simpangan maksimum dari nol, definisi nilai puncak ke puncak Vpp sebagai selisih maksimum dan minimum, hubungan Vpp = 2Vm untuk sinus simetris, pembacaan keduanya dari grafik, dan konteks pemakaian masing-masing pada pelat nama versus tampilan osiloskop. Kedalaman: definisi dilanjutkan dua contoh berangka dari persamaan dan dari sketsa grafik. Notasi: Vm dan Vpp dalam volt untuk tegangan, Im dan Ipp dalam ampere untuk arus; hubungan Vpp = 2Vm dinyatakan dengan satuan yang konsisten. Asumsi dan batas: hubungan Vpp = 2Vm hanya berlaku untuk gelombang sinus tanpa komponen searah; gelombang dengan komponen searah (offset DC) dibahas sekilas sebagai pengecualian dan pemeriksaannya melalui sketsa. Kesalahan umum: melaporkan hasil ukur osiloskop puncak ke puncak sebagai amplitudo puncak tanpa membagi dua. Keterkaitan: nilai puncak ini menjadi bahan Bab 7 untuk menurunkan nilai efektif dan Bab 15 subbab B untuk pembacaan skala vertikal osiloskop.

</details>

<details>
<summary>C. Peran Setiap Simbol dalam Persamaan Gelombang Sinusoidal</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan peran dan satuan setiap simbol pada persamaan v(t) = Vm sin(ωt + φ) tanpa terkecuali. Cakupan: penelusuran satu per satu simbol v(t), Vm, ω, t, φ, dan fungsi sinus itu sendiri; satuan tiap simbol; besaran turunan seperti frekuensi f dan periode T yang diperkenalkan singkat sebagai pengait Bab 5; serta contoh menuliskan persamaan lengkap dari data verbal. Kedalaman: inventarisasi sistematis disertai satu contoh penyusunan persamaan dari deskripsi kata-kata. Notasi: seluruh simbol didefinisikan ulang secara terkumpul di sini: v(t) volt, Vm volt, ω radian per sekon, t sekon, f hertz, T sekon, φ derajat atau radian; konsistensi satuan sudut ditekankan. Asumsi dan batas: bentuk persamaan memakai fungsi sinus sebagai konvensi baku seri ini; bentuk kosinus setara dan penyeragamannya menjadi topik Buku 2 Bab 11 subbab B. Kesalahan umum: menuliskan φ dalam derajat di dalam persamaan yang ω-nya radian per sekon tanpa konversi. Keterkaitan: menjadi rujukan definisi simbol bagi Bab 5, Bab 6, dan seluruh seri; penyatuan bentuk sinus dan kosinus dilanjutkan di Buku 2 Bab 11.

</details>

<details>
<summary>D. Mensketsa Gelombang Sinusoidal dari Persamaannya</summary>

**Brief:** Tujuan: pembaca dapat mensketsa gelombang sinusoidal secara akurat langsung dari persamaannya. Cakupan: prosedur bertahap menentukan nilai awal pada t = 0, titik-titik puncak positif dan negatif pertama, titik-titik nol, dan bentuk satu siklus penuh; pengaruh φ positif yang menggeser grafik ke kiri dan φ negatif ke kanan; serta penandaan sumbu dengan satuan yang benar. Kedalaman: prosedur diterapkan pada tiga contoh persamaan yang berbeda parameter, masing-masing disketsa lengkap dengan nilai kunci. Notasi: sumbu tegak v dalam volt, sumbu mendatar t dalam sekon atau milisekon; nilai kunci seperti Vm, −Vm, dan nol ditandai pada sketsa. Asumsi dan batas: sketsa bersifat kualitatif terukur, bukan gambar berskala presisi; presisi pengukuran grafik menjadi urusan osiloskop pada Bab 15. Kesalahan umum: menggeser grafik ke arah yang salah ketika φ positif atau melupakan bahwa pergeseran fasa setara dengan pergeseran waktu sebesar φ dibagi ω. Keterkaitan: menyambung Bab 2 subbab B tentang grafik sinus dan menjadi keterampilan dasar untuk Bab 11 yang membandingkan dua gelombang pada satu sumbu waktu.

</details>

<details>
<summary>E. Membaca Parameter Gelombang dari Grafik Tegangan terhadap Waktu</summary>

**Brief:** Tujuan: pembaca dapat mengekstrak seluruh parameter gelombang sinusoidal dari grafik tegangan terhadap waktu. Cakupan: membaca Vm dari simpangan maksimum, membaca T dari jarak dua puncak berurutan, menghitung f = 1/T, membaca pergeseran waktu titik nol pertama untuk memperoleh φ = −ω t₀ dengan t₀ waktu titik nol naik terdekat, lalu merangkai persamaan lengkapnya. Kedalaman: prosedur ekstraksi diterapkan pada dua grafik contoh berangka; hasil diperiksa dengan mensketsa ulang persamaan yang diperoleh. Notasi: Vm dalam volt, T dalam sekon atau milisekon, f dalam hertz, t₀ dalam sekon, dan φ dalam radian atau derajat yang disebut eksplisit; satuan hasil konversi diperiksa dimensinya. Asumsi dan batas: grafik dianggap menggambarkan sinus murni; bila bentuk terdistorsi, parameter puncak dan periode masih terbaca tetapi konsep fasa tunggal tidak lagi utuh dan dirujuk ke Buku 11. Kesalahan umum: menentukan t₀ dari titik nol yang salah arah sehingga tanda φ terbalik. Keterkaitan: menjadi latihan terpadu Bab 4 dan dipakai langsung pada Bab 15 subbab B dan C ketika osiloskop menampilkan grafik yang sama.

</details>

<details>
<summary>F. Satuan Setiap Besaran dalam Persamaan Sinusoidal</summary>

**Brief:** Tujuan: pembaca dapat menuliskan satuan yang benar untuk setiap besaran gelombang dan melakukan konversi antar awalan satuan secara disiplin. Cakupan: satuan volt, ampere, sekon, hertz, radian per sekon, dan derajat untuk besaran terkait; konversi awalan mili, mikro, kilo, dan mega dengan contoh angka; aturan bahwa argumen fungsi trigonometri harus tak berdimensi; serta pemeriksaan dimensi sederhana pada persamaan gelombang. Kedalaman: latihan konversi berangka dan satu demonstrasi pemeriksaan dimensi argumen ωt + φ. Notasi: simbol satuan baku SI ditulis konsisten: V, A, s, Hz, rad/s, dan derajat; awalan dinyatakan sebagai faktor pangkat sepuluh. Asumsi dan batas: hanya satuan SI yang dipakai seluruh seri; satuan non-SI seperti menit untuk waktu dilarang muncul dalam perhitungan tanpa konversi eksplisit. Kesalahan umum: menuliskan frekuensi dalam radian per sekon tetapi periode dalam menit, atau memperlakukan derajat sebagai berdimensi sama dengan radian tanpa faktor konversi. Keterkaitan: menutup Bab 4 dan menjadi disiplin kerja untuk semua bab hitungan seri ini serta diperluas ke impedansi pada Buku 3 Bab 13.

</details>

</details>

<details>
<summary><strong>Bab 5: Frekuensi, Frekuensi Sudut, dan Periode</strong></summary>

**Fokus bab:** Menetapkan tiga besaran pengukur kecepatan perubahan gelombang beserta hubungan timbal baliknya.

**Capaian bab:** Pembaca mampu mengonversi antara f, T, dan ω pada contoh berangka, serta menjelaskan mengapa ω yang dipakai dalam persamaan rangkaian.

**Batas bab:** Hanya besaran frekuensi gelombang tunggal; campuran frekuensi dirujuk ke Buku 4 Bab 9 dan spektrum harmonisa ke Buku 11.

<details>
<summary>A. Frekuensi sebagai Jumlah Siklus per Sekon dan Satuan Hertz</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan frekuensi dan menghitungnya dari pengamatan jumlah siklus dalam selang waktu tertentu. Cakupan: definisi f sebagai jumlah siklus per sekon, satuan hertz dan lambangnya, contoh menghitung f dari data sepuluh siklus dalam 0,2 sekon, rentang frekuensi yang dijumpai dalam teknik dari jaringan 50 Hz sampai sinyal radio, dan pembedaan frekuensi gelombang dari kecepatan rambatnya. Kedalaman: definisi disertai dua contoh perhitungan langsung dari data hitungan siklus. Notasi: f dalam hertz, jumlah siklus N tak berdimensi, selang waktu Δt dalam sekon; hasil perhitungan selalu disertai satuan Hz. Asumsi dan batas: gelombang dianggap periodik sempurna sehingga frekuensinya tunggal dan tetap; gelombang dengan frekuensi berubah tidak dibahas di buku ini. Kesalahan umum: menyamakan frekuensi dengan periode atau melaporkan hasil bagi yang terbalik. Keterkaitan: menyambung Bab 3 subbab D tentang frekuensi nominal dan menjadi masukan hubungan timbal balik pada subbab D bab ini.

</details>

<details>
<summary>B. Periode sebagai Waktu Tempuh Satu Siklus Penuh</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan periode dan mengukurnya dari grafik gelombang. Cakupan: definisi T sebagai waktu satu siklus penuh, cara menandainya dari puncak ke puncak atau dari titik nol naik ke titik nol naik berikutnya, contoh membaca T dari grafik osiloskop berskala waktu, dan orde besarnya untuk 50 Hz yaitu 20 milisekon. Kedalaman: definisi disertai contoh pembacaan grafik berangka dan konversi satuan milisekon ke sekon. Notasi: T dalam sekon, milisekon ditulis ms dengan faktor konversi 1 ms = 0,001 s dinyatakan eksplisit; hasil disertai satuan. Asumsi dan batas: pengukuran periode dari grafik mengandaikan skala waktu alat diketahui dan terpercaya; ketidakpastian pembacaan dibahas pada Buku 12 Bab 3 dan Bab 10. Kesalahan umum: mengukur dari puncak ke lembah yang hanya setengah periode. Keterkaitan: menjadi pasangan subbab A dan dipakai pada Bab 11 subbab D untuk mengubah selisih waktu menjadi beda fasa.

</details>

<details>
<summary>C. Frekuensi Sudut ω = 2πf dan Satuan Radian per Sekon</summary>

**Brief:** Tujuan: pembaca dapat menghitung frekuensi sudut dari frekuensi dan menjelaskan makna fisis serta satuannya. Cakupan: definisi ω = 2πf, satuan radian per sekon, tafsiran ω sebagai laju tempuh sudut argumen gelombang, perhitungan ω untuk jaringan 50 Hz yaitu 100π atau sekitar 314,16 rad/s, dan alasan notasi ω lebih ringkas di dalam persamaan. Kedalaman: perhitungan langsung disertai satu penjelasan tafsiran geometris perputaran fasor secara kualitatif sebagai pengait Buku 2. Notasi: ω dalam rad/s, f dalam Hz, π sebagai konstanta; satuan hasil disebut eksplisit dan diperiksa dimensinya sebagai radian per sekon. Asumsi dan batas: hubungan berlaku untuk gelombang sinus periodik tunggal; komponen berfrekuensi banyak masing-masing memiliki ω sendiri seperti dibahas Buku 11 Bab 3. Kesalahan umum: memasukkan f dalam hertz ke persamaan yang menuntut ω, atau lupa faktor 2π. Keterkaitan: menyambung Bab 4 subbab C tentang peran simbol dan menjadi besaran kunci reaktansi pada Buku 3 Bab 3 dan Bab 4.

</details>

<details>
<summary>D. Hubungan Timbal Balik antara f, T, dan ω</summary>

**Brief:** Tujuan: pembaca dapat berpindah bebas di antara f, T, dan ω memakai hubungan timbal baliknya. Cakupan: ketiga hubungan f = 1/T, T = 1/f, dan ω = 2πf = 2π/T; contoh konversi dua arah dari data yang berbeda-beda; dan penyusunan peta konversi sebagai senarai bernomor yang mudah dirujuk. Kedalaman: latihan konversi enam contoh angka mencakup ketiga besaran; setiap hasil diperiksa dengan mengonversinya kembali. Notasi: f dalam Hz, T dalam s, ω dalam rad/s; konsistensi satuan dijaga dan hasil akhir selalu bersatuan. Asumsi dan batas: hubungan berlaku untuk gelombang periodik tunggal; pada gelombang campuran, tiap komponen punya pasangan f, T, ω sendiri. Kesalahan umum: memakai T = 2π/ω tertukar dengan ω = 2π/T karena hafalan yang tidak dimengerti. Keterkaitan: merangkum subbab A sampai C dan dipakai berulang pada seluruh perhitungan seri, terdekat pada Bab 7 dan Bab 11.

</details>

<details>
<summary>E. Contoh Perhitungan Konversi f, T, dan ω dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan soal konversi frekuensi, periode, dan frekuensi sudut pada kasus-kasus nyata sistem tenaga dan elektronika. Cakupan: kasus jaringan 50 Hz lengkap dengan T = 20 ms dan ω = 100π rad/s, kasus frekuensi jala-jala 60 Hz sebagai pembanding, kasus sinyal audio 1 kHz, dan kasus frekuensi radio 100 MHz; setiap kasus dikerjakan lengkap dari data ke ketiga besaran. Kedalaman: empat contoh penuh dengan langkah tertulis, satuan pada setiap angka, dan pemeriksaan dimensi pada setiap hasil bagi. Notasi: f dalam Hz sampai MHz, T dalam s sampai µs, ω dalam rad/s; awalan satuan dikonversi eksplisit sebelum berhitung. Asumsi dan batas: semua gelombang dianggap sinus ideal; penyimpangan nyata di luar cakupan contoh. Kesalahan umum: salah menempatkan awalan satuan, misalnya menghitung 1 kHz sebagai 100 Hz, sehingga hasil berorde salah. Keterkaitan: menjadi latihan terpadu Bab 5 dan angkanya dipakai ulang pada Buku 3 Bab 3 subbab F dan Bab 4 subbab F tentang reaktansi.

</details>

<details>
<summary>F. Alasan ω Lebih Praktis daripada f dalam Persamaan Rangkaian</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan alasan frekuensi sudut ω yang muncul dalam persamaan rangkaian, bukan frekuensi f. Cakupan: kemunculan ω secara alami dari turunan fungsi sinus terhadap waktu, bentuk reaktansi ωL dan 1/(ωC) yang ringkas, argumen fasa ωt yang bersatuan radian, dan perbandingan penulisan persamaan dengan ω versus dengan 2πf. Kedalaman: penjelasan konseptual dengan dua perbandingan bentuk persamaan; penurunan kalkulus penuh tidak dilakukan di sini karena turunan sinus dibahas lebih dalam pada Buku 2 Bab 14. Notasi: ω dalam rad/s, L dalam henry, C dalam farad diperkenalkan sebagai pratinjau Buku 3 dengan definisi singkat. Asumsi dan batas: kepraktisan ω berlaku pada domain analisis sinusoidal; pada laporan pengukuran lapangan f lebih umum dipakai dan keduanya harus bisa saling diterjemahkan. Kesalahan umum: mencampur ω dan f dalam satu persamaan sehingga faktor 2π hilang atau berlebih. Keterkaitan: menyiapkan pemakaian ω pada Buku 2 Bab 14 dan Buku 3 Bab 3 dan Bab 4 serta menyambung Bab 4 subbab C.

</details>

</details>
<details>
<summary><strong>Bab 6: Fasa dan Sudut Fasa Awal</strong></summary>

**Fokus bab:** Menetapkan pengertian fasa gelombang dan sudut fasa awal sebagai penanda posisi siklus pada t = 0.

**Capaian bab:** Pembaca mampu membaca dan menuliskan sudut fasa awal, mensketsa gelombang bergeser fasa, dan memakai satuan sudut secara konsisten.

**Batas bab:** Hanya fasa satu gelombang terhadap acuan waktu; beda fasa antara dua gelombang dibahas pada Bab 11 dan representasi fasornya pada Buku 2.

<details>
<summary>A. Argumen Gelombang (ωt + φ) dan Makna Fisisnya</summary>

**Brief:** Tujuan: pembaca dapat menafsirkan argumen (ωt + φ) sebagai posisi sudut siklus gelombang pada waktu t. Cakupan: pengertian argumen sebagai sudut total yang ditempuh sejak t = 0, kontribusi ωt sebagai bagian yang berjalan dan φ sebagai bagian tetap, tafsiran satu siklus penuh sebagai perubahan argumen sebesar 2π, dan contoh menghitung argumen pada waktu tertentu. Kedalaman: penafsiran konseptual dengan dua contoh numerik; hubungan ke perputaran fasor disebut sekilas dan diperdalam di Buku 2 Bab 9. Notasi: argumen bersudut radian, ω dalam rad/s, t dalam sekon, φ dalam radian atau derajat yang disebut eksplisit; keseragaman satuan sudut dalam satu perhitungan diwajibkan. Asumsi dan batas: gelombang dianggap sinus tunggal yang mulai diamati pada t = 0; pemilihan t = 0 bebas dan memengaruhi nilai φ. Kesalahan umum: memperlakukan φ sebagai besaran berdimensi waktu, bukan sudut. Keterkaitan: menyambung Bab 4 subbab C tentang peran simbol dan menjadi dasar beda fasa Bab 11 serta definisi fasor Buku 2 Bab 10.

</details>

<details>
<summary>B. Sudut Fasa Awal φ pada Saat t = 0</summary>

**Brief:** Tujuan: pembaca dapat menentukan dan menafsirkan sudut fasa awal suatu gelombang. Cakupan: definisi φ sebagai nilai argumen pada t = 0, cara memperolehnya dari v(0) = Vm sin φ, contoh gelombang dengan φ nol, positif, dan negatif, serta makna fisis φ sebagai posisi awal siklus. Kedalaman: perhitungan φ dari satu sampai dua data nilai awal, termasuk pemakaian arcus sinus dan diskusi dua solusi yang mungkin. Notasi: φ dalam derajat atau radian, v(0) dalam volt, Vm dalam volt; satuan sudut dinyatakan pada setiap angka. Asumsi dan batas: penentuan φ dari satu nilai awal bersifat ambigu tanpa informasi arah gerak gelombang, sehingga data kedua atau sketsa diperlukan; ambiguitas ini dinyatakan terbuka. Kesalahan umum: mengambil solusi arcus sinus pertama tanpa memeriksa kuadran yang sesuai sketsa. Keterkaitan: menyambung Bab 2 subbab F tentang persamaan trigonometri dan dipakai pada Bab 4 subbab E untuk membaca parameter dari grafik.

</details>

<details>
<summary>C. Gelombang dengan φ Positif dan φ Negatif serta Sketsanya</summary>

**Brief:** Tujuan: pembaca dapat mensketsa dan membedakan gelombang dengan sudut fasa awal positif dan negatif. Cakupan: φ positif sebagai pergeseran grafik ke kiri terhadap gelombang acuan, φ negatif sebagai pergeseran ke kanan, kesetaraan pergeseran sudut dengan pergeseran waktu t₀ = φ/ω, dan latihan mensketsa dua gelombang dengan φ berbeda pada satu sumbu. Kedalaman: sketsa dua sampai tiga contoh berangka lengkap dengan penandaan titik puncak pertama. Notasi: φ dalam derajat atau radian, t₀ dalam sekon; konversi sudut ke waktu dinyatakan eksplisit dengan satuan. Asumsi dan batas: kedua gelombang dibandingkan pada frekuensi dan amplitudo yang sama; perbedaan amplitudo tidak mengubah makna pergeseran fasa. Kesalahan umum: mengira φ positif menggeser grafik ke kanan karena terbalik mengingat arah. Keterkaitan: menjadi prasyarat langsung Bab 11 tentang beda fasa dua gelombang dan latihan sketsanya menyambung Bab 4 subbab D.

</details>

<details>
<summary>D. Gelombang Referensi Berfasa Nol sebagai Pembanding</summary>

**Brief:** Tujuan: pembaca dapat menetapkan satu gelombang sebagai referensi berfasa nol dan menyatakan gelombang lain relatif terhadapnya. Cakupan: pengertian kebebasan memilih acuan fasa karena hanya beda fasa yang terukur, penetapan gelombang dengan φ = 0 sebagai referensi, penulisan ulang gelombang lain relatif terhadap referensi tersebut, dan contoh pada sepasang gelombang tegangan dan arus. Kedalaman: prosedur pengacuan diterapkan pada satu contoh berangka dua gelombang. Notasi: indeks 1 dan 2 untuk gelombang pertama dan kedua, φ₁ dan φ₂ dalam satuan sudut yang sama, beda fasa dinyatakan sebagai selisih keduanya. Asumsi dan batas: pengacuan ulang tidak mengubah selisih fasa; kebebasan ini hanya berlaku dalam satu rangkaian berfrekuensi tunggal. Kesalahan umum: melaporkan fasa mutlak seolah bermakna fisis tanpa menyebut referensinya. Keterkaitan: menjadi dasar menggambar diagram fasor pada Buku 2 Bab 12 subbab B dan pengukuran beda fasa Bab 11.

</details>

<details>
<summary>E. Pengukuran φ dalam Derajat dan Radian secara Konsisten</summary>

**Brief:** Tujuan: pembaca dapat menyatakan sudut fasa dalam derajat maupun radian dan berpindah antar keduanya tanpa cacat. Cakupan: konversi φ derajat ke radian dan sebaliknya, kebiasaan praktik lapangan yang memakai derajat untuk beda fasa, kebiasaan analisis matematis yang memakai radian, dan latihan menuliskan satu gelombang dalam kedua satuan. Kedalaman: latihan konversi empat contoh angka dengan pemeriksaan hasil melalui konversi balik. Notasi: faktor konversi π radian = 180 derajat ditulis eksplisit; setiap nilai φ disertai satuannya. Asumsi dan batas: kedua satuan sah asal konsisten; pencampuran dalam satu persamaan dilarang dan diperiksa melalui dimensi argumen yang harus homogen. Kesalahan umum: kalkulator dalam mode derajat dipakai menghitung sin(ωt) dengan ω radian per sekon tanpa konversi. Keterkaitan: menyambung Bab 2 subbab A dan menjadi disiplin penulisan sudut pada Buku 2 Bab 4 dan Bab 11 serta seluruh perhitungan fasor berikutnya.

</details>

<details>
<summary>F. Kesalahan Umum dalam Menentukan Tanda dan Fasa Gelombang</summary>

**Brief:** Tujuan: pembaca dapat mengenali dan menghindari kesalahan yang lazim terjadi saat menentukan tanda dan fasa gelombang. Cakupan: katalog kesalahan berupa terbaliknya tanda φ, tertukarnya sinus dan kosinus sebagai bentuk acuan, hilangnya tanda negatif amplitudo yang sesungguhnya setara pergeseran 180 derajat, serta kesalahan membaca grafik yang digeser; setiap kesalahan disertai cara mendeteksi dan membetulkannya. Kedalaman: setiap butir katalog diilustrasikan dengan contoh salah dan pembetulannya secara berpasangan. Notasi: mengikuti notasi Bab 4 dengan v(t), Vm, ω, dan φ; identitas −sin x = sin(x ± π) dinyatakan dengan satuan radian eksplisit. Asumsi dan batas: katalog dibatasi pada kesalahan manipulasi bentuk gelombang tunggal; kesalahan pengukuran alat dibahas terpisah pada Buku 12. Kesalahan umum: subbab ini sendiri adalah daftarnya; penekanannya pada kebiasaan memeriksa ulang dengan sketsa cepat setiap hasil manipulasi. Keterkaitan: menutup Bab 6 dan menjadi bekal kehati-hatian untuk Bab 11 serta transformasi fasor Buku 2 Bab 11.

</details>

</details>

<details>
<summary><strong>Bab 7: Nilai Efektif (RMS) dan Penurunannya untuk Gelombang Sinusoidal</strong></summary>

**Fokus bab:** Menetapkan nilai efektif sebagai ukuran kemampuan kerja gelombang AC dan menurunkannya untuk gelombang sinus.

**Capaian bab:** Pembaca mampu menjelaskan makna rms melalui kesetaraan pemanasan, menurunkan Vrms = Vm/√2, dan memakai nilai efektif pada contoh berangka.

**Batas bab:** Penurunan dilakukan khusus sinus penuh; rms gelombang tak sinus dihitung lewat faktor pada Bab 10 dan spektrum pada Buku 11 Bab 4.

<details>
<summary>A. Gagasan Kesetaraan Pemanasan terhadap Arus Searah</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan makna nilai efektif melalui kesetaraan efek pemanasan terhadap arus searah. Cakupan: percobaan pikiran dua resistor identik yang dialiri DC dan AC, syarat kedua resistor menghasilkan kalor sama dalam waktu sama, definisi nilai efektif arus AC sebagai nilai DC yang memenuhi syarat itu, dan alasan gagasan panas dipilih karena efek kerja yang teramati. Kedalaman: penjelasan konseptual dengan satu ilustrasi angka sederhana; penurunan matematis menyusul di subbab B dan C. Notasi: I_rms dalam ampere sebagai arus efektif, i(t) dalam ampere sebagai arus sesaat, R dalam ohm; hubungan kalor dan daya dirujuk dari Bab 13. Asumsi dan batas: resistor dianggap murni dan nilainya tidak bergantung suhu; efek kulit pada frekuensi tinggi di luar cakupan. Kesalahan umum: mengira nilai efektif adalah rata-rata sederhana dari nilai sesaat. Keterkaitan: menyambung daya sesaat resistor Bab 13 dan menjadi dasar definisi alat ukur pada Bab 8 subbab E serta Buku 12 Bab 2.

</details>

<details>
<summary>B. Tiga Langkah Perhitungan RMS: Kuadratkan, Rata-ratakan, Akarkan</summary>

**Brief:** Tujuan: pembaca dapat menerapkan prosedur umum perhitungan nilai efektif dari bentuk gelombang apa pun. Cakupan: langkah menguadratkan fungsi sesaat, langkah merata-ratakan kuadrat selama satu periode penuh dengan integral atau rata-rata grafis, langkah mengakarkan hasilnya, dan penerapan prosedurnya pada satu contoh sederhana selain sinus sebagai pemanasan. Kedalaman: prosedur dinyatakan umum lalu dicontohkan; integral yang dibutuhkan dibatasi pada integral dasar yang hasilnya ditunjukkan langkah demi langkah. Notasi: notasi rata-rata satu periode ditulis sebagai suku integral dibagi T dengan T dalam sekon; hasil rms bersatuan sama dengan fungsi asalnya, misalnya volt untuk tegangan. Asumsi dan batas: fungsi harus periodik agar rms terdefinisi mantap; untuk sinyal tak periodik konsep ini tidak dipakai di seri ini. Kesalahan umum: merata-ratakan pada setengah periode untuk gelombang yang tidak simetris sehingga hasilnya keliru. Keterkaitan: prosedur ini dipakai subbab C untuk sinus, Bab 10 untuk gelombang lain melalui faktornya, dan Buku 11 Bab 4 untuk spektrum harmonisa.

</details>

<details>
<summary>C. Penurunan Vrms = Vm/√2 untuk Gelombang Sinusoidal</summary>

**Brief:** Tujuan: pembaca dapat menurunkan sendiri hubungan Vrms = Vm/√2 dari prosedur tiga langkah. Cakupan: pengkuadratan v(t) = Vm sin(ωt + φ), pemakaian identitas kuadrat sinus yang rata-ratanya setengah, perhitungan rata-rata satu periode, penarikan akar sehingga diperoleh Vm dibagi √2, dan penegasan bahwa hasil tidak bergantung pada φ. Kedalaman: penurunan lengkap langkah demi langkah yang wajib bisa dituliskan ulang pembaca tanpa melihat buku. Notasi: Vm dalam volt, Vrms dalam volt, identitas sin²x = (1 − cos 2x)/2 dinyatakan eksplisit; rata-rata cos 2x selama satu periode sama dengan nol ditunjukkan. Asumsi dan batas: berlaku untuk sinus penuh satu periode; gelombang terdistorsi tidak mengikuti faktor √2 dan penanganannya dirujuk ke Buku 11 Bab 4; hasil diperiksa dimensinya tetap volt. Kesalahan umum: menganggap faktor √2 berlaku untuk semua bentuk gelombang. Keterkaitan: menyambung subbab B, menjadi dasar Irms = Im/√2 pada subbab D, dan faktor ini dipakai di seluruh perhitungan nilai efektif seri termasuk Buku 3 Bab 13.

</details>

<details>
<summary>D. Nilai Efektif Arus Irms dan Maknanya bagi Penghantar</summary>

**Brief:** Tujuan: pembaca dapat menghitung arus efektif dan menghubungkannya dengan kemampuan hantar arus penghantar. Cakupan: penerapan penurunan subbab C pada arus sehingga Irms = Im/√2, makna arus efektif sebagai ukuran efek panas pada penghantar, contoh menghitung arus efektif dari arus puncak terukur, dan kaitan pemilihan ukuran penghantar dengan arus efektif. Kedalaman: dua contoh perhitungan berangka dari data puncak ke efektif dan sebaliknya. Notasi: Im dan Irms dalam ampere; faktor √2 sekitar 1,414 ditulis dengan ketelitian yang dinyatakan; satuan hasil selalu ampere. Asumsi dan batas: penghantar dianggap bekerja di bawah batas suhu izinnya; perhitungan ampasitas rinci milik berkas Instalasi Listrik dan tidak dimasuki. Kesalahan umum: memilih penghantar berdasarkan arus puncak sehingga ukuran terkecil keliru. Keterkaitan: menyambung subbab C dan menjadi arus yang dipakai pada perhitungan daya Buku 5 serta pengukuran Buku 12 Bab 2.

</details>

<details>
<summary>E. Tegangan Rumah 220 V sebagai Nilai Efektif, Bukan Puncak</summary>

**Brief:** Tujuan: pembaca dapat menegaskan bahwa angka tegangan jaringan yang lazim disebut adalah nilai efektif dan menghitung nilai puncaknya. Cakupan: makna 220 V pada instalasi rumah Indonesia sebagai Vrms, perhitungan tegangan puncak Vm = √2 × 220 V sekitar 311 V, penjelasan mengapa angka efektif yang dibakukan, dan implikasi nilai puncak terhadap persyaratan isolasi peralatan. Kedalaman: perhitungan langsung dengan satu contoh angka lengkap beserta pembahasan implikasinya dua sampai tiga kalimat. Notasi: Vrms = 220 V, Vm sekitar 311 V, faktor √2 dinyatakan; hasil disertai satuan volt dan diperiksa terhadap hubungan subbab C. Asumsi dan batas: nilai 220 V adalah nominal; tegangan nyata berfluktuasi dalam batas toleransi yang rinciannya milik berkas Sistem Tenaga Listrik; angka nominal ditandai perlu verifikasi regulasi setempat bila dikutip resmi. Kesalahan umum: merancang ketahanan isolasi berdasarkan 220 V padahal puncaknya mencapai sekitar 311 V. Keterkaitan: menyambung Bab 1 subbab F tentang besaran instalasi dan Bab 3 subbab F tentang pelat nama; angka ini dipakai pada studi kasus Bab 16.

</details>

<details>
<summary>F. Alasan Alat Ukur dan Pelat Nama Memakai Nilai Efektif</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa nilai efektif menjadi bahasa baku alat ukur dan pelat nama peralatan AC. Cakupan: nilai efektif sebagai satu-satunya besaran yang setara langsung dengan efek kerja dan panas, konsistensi perbandingan AC dan DC melalui rms, alasan pelat nama motor dan pemanas memakai rms, dan pengantar perbedaan cara alat mengukur rms yang dibahas tuntas nanti. Kedalaman: penjelasan argumentatif tiga sampai empat paragraf tanpa perhitungan baru. Notasi: Vrms dan Irms sebagai besaran pelat nama; simbol lain mengikuti bab ini. Asumsi dan batas: alat ukur murah tidak selalu mengukur rms sejati; penyimpangan itu menjadi topik Bab 8 subbab C dan Buku 12 Bab 2 sehingga di sini hanya disebut sebagai pengait. Kesalahan umum: menganggap semua alat ukur AC otomatis menampilkan rms sejati untuk segala bentuk gelombang. Keterkaitan: menutup Bab 7, menyambung Bab 8 tentang nilai rata-rata dan alat ukur, serta Buku 12 Bab 2 tentang true RMS.

</details>

</details>

<details>
<summary><strong>Bab 8: Nilai Rata-Rata dan Perbandingannya dengan Nilai Efektif</strong></summary>

**Fokus bab:** Menetapkan nilai rata-rata gelombang, menunjukkan perbedaannya dari nilai efektif, dan menjelaskan konsekuensinya bagi alat ukur.

**Capaian bab:** Pembaca mampu menghitung nilai rata-rata setengah periode, menjelaskan mengapa rata-rata satu periode nol, dan menerangkan prinsip alat ukur rata-rata terkoreksi.

**Batas bab:** Hanya gelombang periodik; alat ukur dibahas sebatas prinsip, spesifikasi dan ketidakpastian alat milik Buku 12 dan berkas Pengukuran Listrik.

<details>
<summary>A. Nilai Rata-Rata Gelombang Sinusoidal Satu Periode Penuh Sama dengan Nol</summary>

**Brief:** Tujuan: pembaca dapat menunjukkan bahwa nilai rata-rata gelombang sinus satu periode penuh adalah nol dan menafsirkan maknanya. Cakupan: perhitungan rata-rata integral sinus selama satu periode yang saling meniadakan antara setengah siklus positif dan negatif, tafsiran bahwa nol bukan berarti tidak ada energi, dan pembedaan rata-rata nilai fungsi dari rata-rata kuadratnya. Kedalaman: satu penurunan integral singkat disertai argumen simetri grafis. Notasi: notasi rata-rata satu periode seperti Bab 7 subbab B; v(t) dalam volt dan T dalam sekon. Asumsi dan batas: berlaku untuk sinus simetris tanpa komponen DC; gelombang dengan komponen searah (offset) memiliki rata-rata tak nol yang sama dengan besar komponen searah itu. Kesalahan umum: menyimpulkan dari rata-rata nol bahwa tegangan AC tidak berbahaya atau tidak bekerja. Keterkaitan: menjadi alasan diperlukannya nilai efektif Bab 7 dan nilai rata-rata setengah periode pada subbab B bab ini.

</details>

<details>
<summary>B. Nilai Rata-Rata Setengah Periode dan Cara Menghitungnya</summary>

**Brief:** Tujuan: pembaca dapat menghitung nilai rata-rata gelombang sinus selama setengah periode. Cakupan: penurunan rata-rata setengah siklus yang menghasilkan 2Vm/π sekitar 0,637 Vm, contoh perhitungan untuk Vrms 220 V sehingga diperoleh nilai rata-rata setengah periode sekitar 198 V, tafsiran mengapa setengah periode yang dipakai, dan perbandingan angkanya terhadap Vrms. Kedalaman: penurunan integral singkat dilanjutkan dua contoh berangka dengan satuan lengkap. Notasi: V_avg dalam volt, Vm dalam volt, konstanta π; faktor 2/π sekitar 0,637 dinyatakan eksplisit; hasil diperiksa dimensinya tetap volt. Asumsi dan batas: berlaku untuk sinus penuh tanpa distorsi; faktor 0,637 tidak boleh dipakai pada gelombang terdistorsi. Kesalahan umum: memakai faktor 0,637 untuk gelombang yang ternyata bukan sinus murni. Keterkaitan: angka 0,637 menjadi dasar faktor koreksi alat ukur pada subbab C dan E serta pembanding pada Bab 10 tentang faktor bentuk.

</details>

<details>
<summary>C. Konsep Penyearahan sebagai Dasar Alat Ukur Nilai Rata-Rata</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan prinsip kerja alat ukur AC jenis rata-rata yang menyearahkan sinyal lebih dahulu. Cakupan: gagasan penyearahan penuh yang membuat rata-rata tidak lagi nol, pengukuran rata-rata gelombang terserahkan oleh rangkaian alat, pengalian tampilan dengan faktor koreksi 1,11 agar menunjukkan rms sinus, dan batasan bahwa koreksi itu hanya sahih untuk sinus murni. Kedalaman: penjelasan blok fungsional alat tanpa skema rangkaian rinci; angka faktor 1,11 diturunkan dari rasio 0,707 dibagi 0,637. Notasi: faktor bentuk sinus 1,11 sebagai rasio tak berdimensi; V_avg dan Vrms dalam volt. Asumsi dan batas: rincian rangkaian penyearah milik berkas Elektronika Analog dan Elektronika Daya sehingga hanya prinsipnya yang dipakai; penyimpangan alat pada gelombang terdistorsi dibahas Buku 12 Bab 2. Kesalahan umum: memercayai pembacaan alat rata-rata pada gelombang terdistorsi karena mengira faktor koreksinya universal. Keterkaitan: menyambung Bab 10 tentang faktor bentuk dan menjadi dasar perbandingan alat ukur pada Buku 12 Bab 2 subbab A.

</details>

<details>
<summary>D. Perbedaan Nilai Rata-Rata dan Nilai Efektif pada Gelombang Sinus</summary>

**Brief:** Tujuan: pembaca dapat membedakan dan menghubungkan nilai rata-rata setengah periode dengan nilai efektif pada gelombang sinus. Cakupan: perbandingan angka 0,637 Vm terhadap 0,707 Vm, rasio keduanya sebagai faktor bentuk 1,11, contoh menghitung kedua nilai dari satu data Vm, dan penegasan bahwa kedua nilai mengukur aspek berbeda sehingga tidak saling menggantikan. Kedalaman: tabel perbandingan dilarang sehingga sajian memakai senarai bernomor; dua contoh perhitungan lengkap disertakan. Notasi: V_avg dan Vrms dalam volt, Vm dalam volt, faktor-faktor numerik 0,637, 0,707, dan 1,11 dinyatakan dengan ketelitian tiga angka. Asumsi dan batas: perbandingan khusus sinus; untuk gelombang lain faktornya berbeda dan dihitung pada Bab 10. Kesalahan umum: menukar pemakaian kedua nilai dalam perhitungan daya yang seharusnya memakai rms. Keterkaitan: merangkum subbab A sampai C dan menjadi masukan langsung Bab 10 subbab A tentang definisi faktor bentuk.

</details>

<details>
<summary>E. Rasio Kedua Nilai sebagai Dasar Faktor Koreksi Alat Ukur</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan asal faktor koreksi tampilan alat ukur rata-rata dan batas keberlakuannya. Cakupan: penurunan faktor koreksi sebagai rasio Vrms terhadap V_avg untuk sinus yaitu 1,11, cara pabrikan menanamkan faktor itu pada skala atau perangkat lunak alat, simulasi kesalahan pembacaan ketika alat rata-rata dipakai pada gelombang persegi atau terdistorsi, dan pengantar istilah alat terkoreksi sinus. Kedalaman: satu contoh kuantitatif kesalahan pembacaan alat rata-rata terhadap gelombang bukan sinus dengan angka perkiraan yang jelas asumsinya. Notasi: faktor koreksi tak berdimensi; tegangan dalam volt; persentase kesalahan dihitung dari selisih pembacaan terhadap nilai benar. Asumsi dan batas: contoh kesalahan memakai faktor bentuk Bab 10 yang belum diturunkan sehingga hasilnya dinyatakan sebagai pratayang dan dihitung ulang di Buku 12 Bab 2; alat dianggap ideal selain metode deteksinya. Kesalahan umum: mengira faktor 1,11 adalah konstanta alat yang berlaku untuk semua bentuk gelombang. Keterkaitan: menyambung subbab C dan D, diperdalam pada Bab 10, dan diverifikasi praktis pada Buku 12 Bab 2 subbab A dan B.

</details>

<details>
<summary>F. Kondisi ketika Nilai Rata-Rata Lebih Relevan daripada Nilai Efektif</summary>

**Brief:** Tujuan: pembaca dapat mengenali situasi ketika besaran rata-rata justru yang dibutuhkan, bukan rms. Cakupan: pengukuran komponen DC pada gelombang campuran, proses elektrokimia yang lajunya mengikuti muatan rata-rata, pencacahan muatan total yang dipindahkan arus, dan pembacaan alat ukur kumparan putar tanpa penyearah. Kedalaman: enumerasi empat situasi dengan penjelasan singkat dan satu contoh perhitungan muatan dari arus rata-rata. Notasi: muatan Q dalam coulomb sebagai integral arus terhadap waktu, I_avg dalam ampere, selang waktu dalam sekon; satuan hasil dinyatakan eksplisit. Asumsi dan batas: pada konteks daya dan panas, rms tetap satu-satunya ukuran yang benar; subbab ini hanya meluruskan bahwa kedua besaran punya wilayah pakai masing-masing. Kesalahan umum: memakai rms untuk menghitung muatan total atau memakai rata-rata untuk menghitung daya. Keterkaitan: menutup Bab 8, memperkaya pemahaman Bab 7, dan menjadi catatan pembanding pada Buku 12 Bab 2 saat memilih alat ukur.

</details>

</details>

<details>
<summary><strong>Bab 9: Gelombang Periodik Tak Sinusoidal: Persegi, Segitiga, dan Gigi Gergaji</strong></summary>

**Fokus bab:** Mengenalkan tiga keluarga gelombang periodik bukan sinus beserta parameter khas masing-masing.

**Capaian bab:** Pembaca mampu mensketsa dan membaca parameter gelombang persegi, segitiga, dan gigi gergaji serta menyebut sumber-sumbernya dalam praktik.

**Batas bab:** Analisis spektral ketiga gelombang tidak dilakukan di sini; dekomposisi harmonisa menjadi milik Buku 11 Bab 2 dan Bab 3.

<details>
<summary>A. Karakteristik Gelombang Persegi dan Siklus Tugasnya</summary>

**Brief:** Tujuan: pembaca dapat mendeskripsikan gelombang persegi beserta pengertian siklus tugas dan mensketsanya dari data. Cakupan: definisi gelombang persegi ideal dengan dua tingkat nilai, pengertian siklus tugas sebagai rasio waktu tingkat tinggi terhadap periode, kasus khusus tugas 50 persen yang simetris, amplitudo puncak ke puncak, dan contoh sketsa dari data berangka. Kedalaman: pengenalan parameter dengan dua contoh sketsa berangka berbeda siklus tugas. Notasi: V tinggi dan V rendah dalam volt, T dalam sekon, siklus tugas dalam persen yang didefinisikan eksplisit rasionya. Asumsi dan batas: gelombang persegi ideal memiliki tepi naik seketika; tepi nyata yang landai disebut sebagai penyimpangan dan tidak dianalisis. Kesalahan umum: menyebut semua gelombang kotak sebagai persegi 50 persen tanpa memeriksa siklus tugasnya. Keterkaitan: menjadi bahan hitungan faktor bentuk dan faktor puncak Bab 10 serta bahan dekomposisi harmonisa Buku 11 Bab 2 subbab E.

</details>

<details>
<summary>B. Gelombang Segitiga dan Kemiringannya yang Linier</summary>

**Brief:** Tujuan: pembaca dapat mendeskripsikan dan mensketsa gelombang segitiga dari parameternya. Cakupan: definisi gelombang segitiga simetris yang naik dan turun linear, kemiringan sebagai rasio perubahan tegangan terhadap waktu, nilai puncak dan periode, perbandingan bentuknya terhadap sinus dalam hal kelembutan perubahan, dan contoh sketsa berangka. Kedalaman: pengenalan dengan satu contoh perhitungan kemiringan dari data puncak dan periode. Notasi: Vm dalam volt, T dalam sekon, kemiringan dalam volt per sekon yang dihitung dari 4Vm/T untuk segitiga simetris; satuan hasil dinyatakan eksplisit. Asumsi dan batas: segitiga dianggap simetris; bentuk tak simetris diperlakukan sebagai gigi gergaji pada subbab C. Kesalahan umum: menukar segitiga simetris dengan gigi gergaji karena keduanya bersisi miring. Keterkaitan: menjadi bahan Bab 10 subbab D dan pembanding kandungan harmonisa pada Buku 11 Bab 3.

</details>

<details>
<summary>C. Gelombang Gigi Gergaji dan Ketidaksimetrisannya</summary>

**Brief:** Tujuan: pembaca dapat mendeskripsikan gelombang gigi gergaji dan membedakannya dari segitiga. Cakupan: bentuk ramp naik perlahan yang diikuti jatuh curam atau sebaliknya, parameter kemiringan dan periode, sumber gelombang ini pada rangkaian penyapu dan pembangkit fungsi, serta sketsa dari data berangka. Kedalaman: pengenalan dengan satu contoh sketsa dan penunjukan sisi curamnya. Notasi: Vm dalam volt, T dalam sekon, waktu naik dan waktu jatuh dinyatakan terpisah bila tak simetris. Asumsi dan batas: hanya bentuk periodik yang dibahas; komponen DC yang mungkin menumpang dinyatakan sebagai pergeseran tingkat dasar. Kesalahan umum: mengira gigi gergaji dan segitiga memiliki faktor bentuk yang sama padahal berbeda. Keterkaitan: melengkapi keluarga gelombang Bab 9 dan menjadi bahan perhitungan faktor Bab 10 subbab D.

</details>

<details>
<summary>D. Sifat Periodik Umum yang Dimiliki Ketiga Gelombang</summary>

**Brief:** Tujuan: pembaca dapat menyatakan sifat-sifat yang menyatukan ketiga gelombang periodik bukan sinus dalam satu kerangka pengertian. Cakupan: definisi periodisitas x(t + T) = x(t), frekuensi sebagai 1/T yang sama pengertiannya dengan sinus, nilai puncak dan puncak ke puncak yang tetap terdefinisi, kemungkinan menghitung rata-rata dan rms melalui prosedur Bab 7 dan Bab 8, dan perbedaan mendasar kandungan frekuensinya terhadap sinus murni. Kedalaman: perbandingan konseptual dengan daftar bernomor; perhitungan faktor spesifik diserahkan ke Bab 10. Notasi: T dalam sekon, f dalam hertz, x(t) sebagai fungsi gelombang umum bersatuan sesuai besaran. Asumsi dan batas: prosedur rms tiga langkah berlaku umum tetapi integralnya lebih panjang; hasilnya dikutip pada Bab 10 tanpa penurunan ulang. Kesalahan umum: mengira konsep frekuensi dan rms hanya milik gelombang sinus. Keterkaitan: menyatukan subbab A sampai C, menyiapkan Bab 10, dan menjadi pintu masuk gagasan spektrum pada Buku 11 Bab 2.

</details>

<details>
<summary>E. Sumber Ketiga Gelombang pada Rangkaian Elektronika</summary>

**Brief:** Tujuan: pembaca dapat menyebut sumber praktis yang menghasilkan gelombang persegi, segitiga, dan gigi gergaji dalam peralatan nyata. Cakupan: keluaran rangkaian digital dan sinyal jam (clock) sebagai gelombang persegi, pembangkit fungsi laboratorium yang menyediakan ketiganya, rangkaian penyapu pada tampilan dan osiloskop lawas sebagai sumber gigi gergaji, modulasi lebar pulsa sebagai gelombang persegi bersiklus tugas berubah, serta konteks catu daya mode sakelar. Kedalaman: pengenalan deskriptif per sumber tanpa analisis rangkaian pembangkitnya. Notasi: tidak ada simbol baru; istilah clock, PWM, dan SMPS dikeja dan didefinisikan pada kemunculan pertama. Asumsi dan batas: rangkaian pembangkit detail milik berkas Elektronika Analog dan Elektronika Daya; di sini cukup pengenalan asal-usul gelombang. Kesalahan umum: mengira gelombang bukan sinus hanya fenomena laboratorium padahal mendominasi peralatan modern. Keterkaitan: menyambung Bab 1 subbab E tentang peran DC dan elektronika serta menjadi motivasi kuat bagi Buku 11 Bab 1 tentang beban nonlinier.

</details>

<details>
<summary>F. Mensketsa Ketiga Gelombang dengan Amplitudo dan Periode Benar</summary>

**Brief:** Tujuan: pembaca dapat mensketsa ketiga gelombang bukan sinus secara akurat dari data amplitudo, periode, dan siklus tugas. Cakupan: prosedur sketsa bertahap untuk persegi, segitiga, dan gigi gergaji; penandaan sumbu dengan satuan; penggambaran dua siklus untuk menegaskan periodisitas; dan latihan membandingkan tiga sketsa pada amplitudo dan periode yang sama. Kedalaman: latihan menggambar tiga gelombang dari tiga set data berangka dengan pemeriksaan silang antar sketsa. Notasi: Vm dalam volt, T dalam milisekon atau sekon, nilai sumbu ditandai lengkap; konsistensi skala antar sketsa diwajibkan agar perbandingan jujur. Asumsi dan batas: sketsa manual dianggap cukup untuk pemahaman; pengukuran presisi bentuk gelombang memakai osiloskop pada Bab 15 dan Buku 12. Kesalahan umum: menggambar sisi curam gigi gergaji terlalu landai sehingga tertukar dengan segitiga. Keterkaitan: menutup Bab 9 dan menjadi bekal membaca bentuk gelombang pada Bab 10, Bab 15, dan Buku 11 Bab 1.

</details>

</details>

<details>
<summary><strong>Bab 10: Faktor Bentuk dan Faktor Puncak pada Gelombang Periodik</strong></summary>

**Fokus bab:** Menetapkan dua faktor penciri bentuk gelombang dan menghitungnya untuk sinus serta ketiga gelombang bukan sinus.

**Capaian bab:** Pembaca mampu menghitung faktor bentuk dan faktor puncak dari data gelombang dan menafsirkan maknanya bagi alat ukur serta isolasi.

**Batas bab:** Faktor dihitung untuk empat bentuk gelombang baku; gelombang terdistorsi nyata dianalisis melalui spektrum pada Buku 11 Bab 4 dan Bab 5.

<details>
<summary>A. Definisi Faktor Bentuk sebagai Rasio Nilai Efektif terhadap Rata-Rata</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan faktor bentuk dan menghitungnya dari data rms dan rata-rata suatu gelombang. Cakupan: definisi faktor bentuk sebagai Vrms dibagi V_avg setengah periode, alasan rasio ini mencirikan ketajaman bentuk gelombang, penurunan nilai 1,11 untuk sinus dari faktor 0,707 dibagi 0,637, dan satuan rasio yang tak berdimensi. Kedalaman: definisi diikuti satu contoh perhitungan dari data terukur berangka. Notasi: faktor bentuk tanpa satuan, Vrms dan V_avg dalam volt; pembilang dan penyebut wajib bersatuan sama dan dinyatakan. Asumsi dan batas: nilai rata-rata yang dipakai adalah rata-rata setengah periode atau rata-rata nilai mutlak; konvensi ini dinyatakan agar rasio terdefinisi tunggal. Kesalahan umum: memakai rata-rata satu periode yang bernilai nol sehingga rasio tak terdefinisi. Keterkaitan: menyambung Bab 8 subbab D dan E serta menjadi separuh bahan perhitungan subbab C dan D bab ini.

</details>

<details>
<summary>B. Definisi Faktor Puncak sebagai Rasio Nilai Puncak terhadap Efektif</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan faktor puncak dan menghitungnya dari data puncak dan rms. Cakupan: definisi faktor puncak atau crest factor sebagai Vm dibagi Vrms, penurunan nilai √2 sekitar 1,414 untuk sinus, makna faktor puncak sebagai ukuran ketajaman puncak gelombang, dan contoh perhitungan dari data berangka. Kedalaman: definisi diikuti dua contoh perhitungan langsung. Notasi: faktor puncak tak berdimensi, Vm dan Vrms dalam volt; pasangan data wajib dari gelombang yang sama. Asumsi dan batas: untuk gelombang dengan beberapa puncak berbeda, Vm adalah puncak tertinggi mutlak; gelombang terdistorsi nyata memiliki faktor puncak tinggi yang implikasinya dibahas Buku 11 dan Buku 12 Bab 2 subbab D. Kesalahan umum: mencampur data puncak satu gelombang dengan rms gelombang lain. Keterkaitan: menjadi pasangan subbab A, dipakai subbab C dan D, serta mendasari batas crest factor alat true RMS pada Buku 12 Bab 2.

</details>

<details>
<summary>C. Faktor Bentuk dan Faktor Puncak Gelombang Sinusoidal</summary>

**Brief:** Tujuan: pembaca dapat menghitung dan menghafal kedua faktor untuk gelombang sinus beserta penurunannya. Cakupan: perhitungan faktor bentuk 1,11 dari 0,707 dibagi 0,637, perhitungan faktor puncak √2 dari Vm dibagi 0,707 Vm, penyajian kedua hasil sebagai angka baku yang dipakai seluruh seri, dan contoh penerapan untuk memeriksa konsistensi data alat ukur. Kedalaman: penurunan angka dari hasil Bab 7 dan Bab 8 secara runtut, diikuti satu contoh pemeriksaan data. Notasi: angka 1,11 dan 1,414 dinyatakan dengan ketelitian yang konsisten; seluruh tegangan dalam volt. Asumsi dan batas: kedua angka hanya sah untuk sinus murni; pemakaian pada gelombang lain dilarang dan menjadi isi subbab D. Kesalahan umum: memakai 1,11 atau 1,414 pada gelombang terdistorsi tanpa koreksi. Keterkaitan: merangkum Bab 7 dan Bab 8 untuk sinus dan menjadi pembanding bagi subbab D serta alat ukur Buku 12 Bab 2.

</details>

<details>
<summary>D. Faktor Bentuk dan Faktor Puncak Gelombang Persegi, Segitiga, dan Gigi Gergaji</summary>

**Brief:** Tujuan: pembaca dapat menghitung kedua faktor untuk gelombang persegi simetris, segitiga simetris, dan gigi gergaji dari rms dan rata-ratanya. Cakupan: hasil baku faktor bentuk 1,00 dan faktor puncak 1,00 untuk persegi simetris; faktor bentuk 2Vm/√3 dibagi 2Vm/π yaitu √3π/3 sekitar 1,155 dan faktor puncak √3 sekitar 1,732 untuk segitiga; nilai gigi gergaji yang identik dengan segitiga untuk bentuk ramp linier simetris waktunya; serta penelusuran satu penurunan sebagai contoh dan pengutipan sisanya. Kedalaman: satu penurunan penuh untuk persegi, satu untuk segitiga, dan hasil gigi gergaji dikutip dengan rujukan silang ke prosedurnya. Notasi: rms dan rata-rata tiap gelombang dalam volt, faktor tak berdimensi; setiap angka hasil disertai penurunannya atau rujukan penurunannya. Asumsi dan batas: bentuk dianggap ideal dan simetris; penyimpangan bentuk nyata menggeser faktor dan dihitung ulang dari data bila diperlukan. Kesalahan umum: mengira semua gelombang punya faktor puncak 1,414 seperti sinus. Keterkaitan: menyambung subbab A sampai C, menjadi dasar diagnosis alat ukur Bab 8 subbab E, dan pengantar spektrum harmonisa Buku 11 Bab 3.

</details>

<details>
<summary>E. Makna Faktor Puncak bagi Alat Ukur dan Ketahanan Isolasi</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dua konsekuensi praktis faktor puncak pada alat ukur dan desain isolasi. Cakupan: kemampuan puncak alat ukur yang terbatas sehingga gelombang berpuncak tinggi terpotong dan pembacaan salah, arti batas crest factor pada spesifikasi alat true RMS, tegangan puncak sebagai penentu tekanan listrik pada isolasi meskipun rmsnya wajar, dan contoh gelombang terdistorsi dengan faktor puncak tinggi di jaringan nyata. Kedalaman: penjelasan dua bidang aplikasi disertai satu ilustrasi angka pembanding puncak terhadap rms. Notasi: tegangan puncak dalam volt atau kilovolt, rms dalam satuan sama; rasio keduanya sebagai faktor puncak. Asumsi dan batas: spesifikasi alat merujuk lembar data pabrikan yang perlu verifikasi saat dikutip; desain isolasi rinci milik bidang teknik tegangan tinggi di luar cakupan seri. Kesalahan umum: memilih alat ukur atau isolasi hanya berdasar nilai rms. Keterkaitan: menyambung Bab 7 subbab E tentang puncak 311 V dan menjadi pengait Buku 12 Bab 2 subbab D serta Buku 11 Bab 4 subbab D.

</details>

<details>
<summary>F. Menghitung Kedua Faktor dari Data Gelombang Terukur</summary>

**Brief:** Tujuan: pembaca dapat menghitung faktor bentuk dan faktor puncak dari data gelombang hasil pengukuran dan menafsirkan bentuk gelombangnya. Cakupan: prosedur dari data Vm, Vrms, dan V_avg terukur menuju kedua faktor, pemakaian faktor sebagai sidik jari bentuk gelombang dengan membandingkannya ke angka baku subbab C dan D, diagnosis campuran bentuk ketika faktor tidak cocok dengan satu pola baku, dan satu contoh lengkap berangka. Kedalaman: satu contoh perhitungan penuh dari data ke kesimpulan bentuk beserta pemeriksaan konsistensi angka. Notasi: data terukur dalam volt dengan ketelitian alat dinyatakan; faktor tak berdimensi dihitung dengan angka penting yang wajar. Asumsi dan batas: data dianggap bebas galat besar; ketidakpastian pengukuran memperumit diagnosis dan dirujuk ke Buku 12 Bab 10. Kesalahan umum: menyimpulkan bentuk gelombang dari satu faktor saja tanpa memeriksa faktor lainnya. Keterkaitan: menutup Bab 10, mempraktikkan gabungan Bab 7 sampai Bab 9, dan menjadi alat diagnosis awal pada Buku 11 Bab 1 subbab E.

</details>

</details>
<details>
<summary><strong>Bab 11: Beda Fasa antara Dua Gelombang Berfrekuensi Sama</strong></summary>

**Fokus bab:** Menetapkan beda fasa sebagai besaran pembanding dua gelombang berfrekuensi sama beserta konvensi dan cara menghitungnya.

**Capaian bab:** Pembaca mampu menentukan beda fasa dari persamaan, grafik, atau selisih waktu, serta menyatakan mana yang mendahului dan mana yang tertinggal.

**Batas bab:** Hanya dua gelombang berfrekuensi sama; gelombang berbeda frekuensi tidak memiliki beda fasa tetap dan dirujuk ke Buku 4 Bab 9; representasi fasornya milik Buku 2.

<details>
<summary>A. Definisi Beda Fasa dan Cara Membacanya dari Grafik</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan beda fasa dua gelombang berfrekuensi sama dan membacanya dari grafik bersama. Cakupan: definisi beda fasa sebagai selisih argumen kedua gelombang yang bernilai tetap, cara membaca selisih waktu titik nol naik kedua kurva pada satu sumbu, konversi selisih waktu menjadi sudut melalui perbandingan terhadap periode, dan contoh pembacaan dari sketsa berangka. Kedalaman: prosedur pembacaan grafik dengan dua contoh berangka lengkap satuannya. Notasi: beda fasa φ dalam derajat atau radian, selisih waktu Δt dalam sekon atau milisekon, T dalam sekon; hubungan φ = 360° × Δt/T dinyatakan eksplisit. Asumsi dan batas: kedua gelombang wajib berfrekuensi sama agar beda fasa bermakna tetap; syarat ini diperiksa lebih dahulu sebelum menghitung. Kesalahan umum: membandingkan puncak gelombang pertama dengan titik nol gelombang kedua. Keterkaitan: menyambung Bab 4 subbab E tentang membaca grafik dan menjadi dasar pengukuran osiloskop pada Bab 15 serta Buku 12 Bab 4.

</details>

<details>
<summary>B. Istilah Mendahului dan Tertinggal antara Dua Gelombang</summary>

**Brief:** Tujuan: pembaca dapat menyatakan dengan benar gelombang mana yang mendahului dan mana yang tertinggal beserta besarannya. Cakupan: definisi mendahului ketika puncak atau titik nol naik tiba lebih awal, definisi tertinggal sebagai lawannya, cara menyatakan hubungan itu dalam satu kalimat baku, dan latihan menentukan hubungan pada tiga pasang gelombang contoh. Kedalaman: latihan klasifikasi pada contoh berangka dan grafis tanpa perhitungan lanjut. Notasi: φ₁ dan φ₂ sebagai fasa awal masing-masing gelombang dalam satuan sudut sama; beda fasa dinyatakan sebagai φ₁ dikurangi φ₂ dengan interpretasi tandanya. Asumsi dan batas: pernyataan mendahului atau tertinggal selalu relatif terhadap pasangan yang dibanding; tanpa pasangan, istilah itu tidak bermakna. Kesalahan umum: menyebut gelombang mendahului hanya karena amplitudonya lebih besar. Keterkaitan: istilah ini menjadi bahasa baku penjelasan sifat induktif dan kapasitif pada Buku 3 Bab 12 serta daya pada Buku 5 Bab 7.

</details>

<details>
<summary>C. Gelombang Sefasa dan Gelombang Berlawanan Fasa</summary>

**Brief:** Tujuan: pembaca dapat mengenali dua kasus khusus beda fasa yaitu sefasa dan berlawanan fasa beserta ciri grafiknya. Cakupan: beda fasa nol dengan kedua titik nol dan puncak berimpit, beda fasa 180 derajat dengan puncak yang satu berimpit lembah yang lain, penjumlahan dua gelombang sefasa yang saling menguatkan, penjumlahan dua gelombang berlawanan fasa yang saling mengurangi, dan contoh penerapannya pada polaritas sumber seri. Kedalaman: pembahasan dua kasus khusus dengan sketsa dan satu contoh penjumlahan berangka tiap kasus. Notasi: beda fasa 0 dan 180 derajat atau 0 dan π radian ditulis dengan satuan eksplisit; amplitudo dalam volt. Asumsi dan batas: kedua gelombang berfrekuensi sama; penjumlahan dilakukan aljabar pada setiap waktu. Kesalahan umum: mengira berlawanan fasa sama dengan beda fasa 90 derajat. Keterkaitan: kasus khusus ini menjadi dasar pemeriksaan hasil pada Buku 2 Bab 5 dan interpretasi diagram fasor Buku 2 Bab 12 subbab C.

</details>

<details>
<summary>D. Menghitung Beda Fasa dari Selisih Waktu Δt</summary>

**Brief:** Tujuan: pembaca dapat menghitung beda fasa dari data selisih waktu dua kejadian yang setara pada dua gelombang. Cakupan: pemilihan pasangan kejadian yang konsisten seperti titik nol naik ke titik nol naik, rumus φ = 360° × Δt/T atau φ = 2π Δt/T, contoh perhitungan dari data osiloskop dengan T = 20 ms dan Δt = 5 ms sehingga φ = 90 derajat, dan penentuan tanda mendahului atau tertinggal dari urutan kejadian. Kedalaman: tiga contoh perhitungan berangka dengan satuan lengkap dan pemeriksaan dimensi rasio Δt/T yang tak bersatuan. Notasi: Δt dan T dalam satuan waktu sama, φ dalam derajat atau radian yang disebut eksplisit; hasil dinyatakan sebagai sudut. Asumsi dan batas: frekuensi kedua gelombang harus sama; Δt wajib lebih kecil dari T agar tidak salah lipatan sudut. Kesalahan umum: salah memilih pasangan kejadian sehingga beda fasa keliru separuh siklus. Keterkaitan: menjadi metode pengukuran utama Bab 15 dan Buku 12 Bab 4 subbab B dan C serta menyambung Bab 2 subbab F.

</details>

<details>
<summary>E. Beda Fasa yang Dibatasi Sampai 180 Derajat dan Pelipatan Sudut</summary>

**Brief:** Tujuan: pembaca dapat menormalkan beda fasa ke rentang baku dan menjelaskan alasan pembatasannya. Cakupan: pengertian bahwa beda fasa 270 derajat setara dengan −90 derajat, konvensi pelaporan pada rentang −180 sampai 180 derajat atau 0 sampai 180 derajat disertai sebutan mendahului atau tertinggal, prosedur pelipatan sudut dengan penambahan atau pengurangan 360 derajat, dan contoh menormalkan beberapa hasil perhitungan. Kedalaman: prosedur normalisasi diterapkan pada empat contoh angka. Notasi: sudut dalam derajat dengan rentang dinyatakan eksplisit pada setiap laporan hasil. Asumsi dan batas: pelipatan sah karena periodisitas 360 derajat; pilihan rentang pelaporan harus konsisten dalam satu dokumen. Kesalahan umum: melaporkan beda fasa 300 derajat tanpa pelipatan sehingga menyulitkan interpretasi. Keterkaitan: menyambung subbab D dan menjadi konvensi pelaporan sudut fasor pada Buku 2 Bab 3 dan Bab 11 serta diagram fasor Buku 2 Bab 12.

</details>

<details>
<summary>F. Kesalahan Potensial dalam Membaca Beda Fasa dan Pencegahannya</summary>

**Brief:** Tujuan: pembaca dapat mengidentifikasi sumber kesalahan pengukuran dan perhitungan beda fasa serta menerapkan langkah pencegahannya. Cakupan: katalog kesalahan berupa pemilihan titik acuan yang tidak konsisten, skala waktu osiloskop yang salah baca, probe terbalik polaritasnya, pencampuran satuan derajat dan radian, serta membandingkan gelombang berbeda frekuensi; setiap kesalahan dilengkapi cara mendeteksi dan mencegahnya. Kedalaman: katalog lima butir dengan ilustrasi singkat per butir dan satu contoh koreksi perhitungan. Notasi: mengikuti subbab D dengan Δt, T, dan φ; satuan dinyatakan pada setiap angka ilustrasi. Asumsi dan batas: katalog dibatasi pada kesalahan pembacaan dan perhitungan dasar; ketidakpastian alat secara kuantitatif milik Buku 12 Bab 10. Kesalahan umum: tidak memeriksa ulang konsistensi titik acuan ketika hasil tampak aneh. Keterkaitan: menutup Bab 11 dan menjadi daftar periksa praktis untuk pengukuran fasa pada Buku 12 Bab 4 dan Bab 5.

</details>

</details>

<details>
<summary><strong>Bab 12: Konvensi Tanda dan Arah Referensi Tegangan-Arus</strong></summary>

**Fokus bab:** Menetapkan konvensi tanda dan arah referensi yang menjadi tata bahasa seluruh analisis rangkaian seri ini, termasuk penetapan sekali untuk seluruh seri atas konvensi reaktansi bertanda.

**Capaian bab:** Pembaca mampu menetapkan arah referensi, menerapkan konvensi tanda pasif, menafsirkan tanda daya sesaat, dan menjaga konsistensi pada gambar rangkaian.

**Batas bab:** Konvensi ditetapkan sebagai aturan main; penerapannya pada impedansi kompleks diperdalam di Buku 3 dan pada hukum Kirchhoff fasor di Buku 4.

<details>
<summary>A. Kebutuhan Arah Referensi yang Konsisten dalam Analisis AC</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa arah referensi wajib ditetapkan sebelum berhitung pada rangkaian AC. Cakupan: sifat besaran AC yang berubah tanda terhadap waktu sehingga arah sebenarnya tidak tetap, pengertian arah referensi sebagai kesepakatan bukan kenyataan fisis, keharusan menetapkan referensi tegangan dan arus pada setiap komponen dua terminal, dan konsekuensi hasil negatif yang berarti arah sebenarnya berlawanan referensi. Kedalaman: penjelasan konseptual dengan satu contoh rangkaian sederhana bercabang dua. Notasi: panah referensi arus dan tanda plus-minus referensi tegangan diperkenalkan sebagai elemen gambar wajib; i(t) dan v(t) selalu berpasangan dengan referensinya. Asumsi dan batas: setelah ditetapkan, referensi tidak boleh diubah di tengah perhitungan; pengubahan menuntut peninjauan ulang seluruh tanda hasil. Kesalahan umum: mengganti arah referensi di tengah jalan sehingga tanda hasil kacau. Keterkaitan: menjadi fondasi seluruh analisis seri, pertama dipakai penuh pada Buku 3 Bab 1 dan hukum Kirchhoff fasor Buku 4 Bab 1 subbab D.

</details>

<details>
<summary>B. Konvensi Tanda Pasif dan Konvensi Tanda Aktif</summary>

**Brief:** Tujuan: pembaca dapat menerapkan konvensi tanda pasif dan aktif serta memilihnya secara sadar pada setiap komponen. Cakupan: definisi konvensi tanda pasif ketika arus referensi masuk ke terminal positif referensi tegangan sehingga daya positif berarti diserap, definisi konvensi aktif sebagai kebalikannya yang lazim untuk sumber, contoh penerapan pada resistor dan pada sumber, serta pernyataan resmi konvensi reaktansi bertanda untuk seluruh seri: reaktansi induktif X_L bernilai positif, reaktansi kapasitif X_C bernilai negatif dengan X_C = −1/(ωC), dan reaktansi total adalah bagian imajiner impedansi X = Im(Z), sebagai akibat langsung konvensi pasif yang dipakai konsisten mulai Buku 3. Kedalaman: penerapan pada dua contoh komponen dengan pemeriksaan tanda daya; pernyataan konvensi reaktansi ditulis sebagai aturan seri yang akan diulang singkat di Buku 3 Bab 5 subbab A. Notasi: v dan i dengan referensinya, p = v i dalam watt, X_L dan X_C dalam ohm, ω dalam rad/s, C dalam farad. Asumsi dan batas: konvensi bertanda ini berbeda dari sebagian buku teks yang menulis X_C sebagai nilai positif; perbedaan itu dinyatakan terbuka dan seluruh seri memakai konvensi bertanda. Kesalahan umum: mencampur kedua konvensi dalam satu persamaan daya. Keterkaitan: menjadi rujukan resmi konvensi tanda seri ini, diulang di Buku 3 Bab 5 subbab A, dan dipakai pada penurunan impedansi Buku 3 Bab 3 dan Bab 4.

</details>

<details>
<summary>C. Menetapkan Arah Referensi pada Komponen Dua Terminal</summary>

**Brief:** Tujuan: pembaca dapat memasang arah referensi tegangan dan arus secara benar dan seragam pada diagram rangkaian. Cakupan: prosedur memilih dan menggambar panah arus serta polaritas tegangan pada resistor, sumber, dan komponen penyimpan energi, kebiasaan memilih referensi pasif untuk beban dan aktif untuk sumber, penomoran variabel yang konsisten seperti v₁ dan i₁ untuk komponen yang sama, serta contoh pada rangkaian tiga komponen. Kedalaman: latihan menggambar referensi pada dua diagram rangkaian sederhana. Notasi: indeks angka untuk membedakan komponen; setiap pasangan v dan i memakai indeks yang sama; satuan tidak muncul pada tahap penetapan referensi. Asumsi dan batas: komponen dianggap dua terminal; komponen tiga terminal seperti transformator diperlakukan sebagai gabungan pasangan terminal mulai Buku 9. Kesalahan umum: memakai indeks berbeda untuk tegangan dan arus komponen yang sama sehingga pasangan datanya hilang. Keterkaitan: menyambung subbab A dan B dan menjadi keterampilan gambar yang dipakai pada analisis mesh dan node Buku 4 Bab 3 dan Bab 5.

</details>

<details>
<summary>D. Tanda Daya Sesaat Positif dan Negatif serta Arah Aliran Energi</summary>

**Brief:** Tujuan: pembaca dapat menafsirkan tanda daya sesaat sebagai arah aliran energi pada satu saat. Cakupan: daya positif pada konvensi pasif berarti komponen menyerap energi, daya negatif berarti mengembalikan energi ke rangkaian, contoh penafsiran pada resistor yang selalu positif serta pada induktor dan kapasitor yang berganti tanda, dan pengertian aliran energi bolak-balik sebagai pratayang Bab 14. Kedalaman: penafsiran tanda pada tiga contoh nilai sesaat berangka tanpa penurunan baru. Notasi: p(t) dalam watt sebagai hasil kali v(t) volt dan i(t) ampere; tanda p dibaca sesuai konvensi pasif subbab B. Asumsi dan batas: tafsiran berlaku sesaat; rata-rata aliran energi baru bermakna setelah dirata-ratakan satu periode pada Bab 13 dan Buku 5 Bab 2. Kesalahan umum: menyimpulkan komponen rusak karena daya sesaatnya pernah negatif. Keterkaitan: menjadi dasar Bab 13 dan Bab 14 tentang daya sesaat tiap elemen serta tanda daya aktif dan reaktif Buku 5 Bab 3 dan Bab 4.

</details>

<details>
<summary>E. Penerapan Konvensi yang Konsisten pada Gambar Rangkaian</summary>

**Brief:** Tujuan: pembaca dapat menyajikan satu rangkaian lengkap dengan seluruh referensi dan tanda yang konsisten siap dianalisis. Cakupan: prosedur memeriksa tiap komponen memiliki pasangan referensi, pemeriksaan sumber memakai konvensi aktif dan beban pasif, penulisan persamaan rangkaian langsung dari gambar tanpa ragu tanda, dan contoh rangkaian dua loop yang diberi referensi lengkap. Kedalaman: satu contoh penyajian lengkap disertai pemeriksaan silang antar komponen. Notasi: seluruh variabel bertanda dan berindeks konsisten; tidak ada angka sehingga satuan belum muncul. Asumsi dan batas: contoh dibatasi rangkaian elemen lumped; distribusi parameter saluran transmisi di luar cakupan seri. Kesalahan umum: meninggalkan satu komponen tanpa referensi lalu menebak tandanya saat menghitung. Keterkaitan: menutup rangkaian subbab konvensi dan langsung dipakai Buku 3 Bab 7 dan Bab 8 serta persiapan analisis Buku 4 Bab 2.

</details>

<details>
<summary>F. Kesalahan Analisis akibat Konvensi Tanda yang Tidak Konsisten</summary>

**Brief:** Tujuan: pembaca dapat mengenali gejala dan akar kesalahan tanda yang paling sering merusak hasil analisis AC. Cakupan: katalog gejala seperti daya sumber terhitung positif padahal mengirim, arus cabang bertanda tak wajar, dan hasil yang benar besar tetapi salah tanda; penelusuran akar masalah ke referensi yang berubah di tengah perhitungan; prosedur audit tanda langkah demi langkah pada hasil yang mencurigakan; dan dua contoh kasus salah tanda dengan pembetulannya. Kedalaman: dua contoh kasus lengkap dari gejala ke diagnosis ke koreksi. Notasi: mengikuti subbab sebelumnya; pemeriksaan dilakukan pada tanda, bukan besar nilai. Asumsi dan batas: audit tanda melengkapi, bukan menggantikan, pemeriksaan kewajaran besar nilai yang dibahas Buku 4 Bab 14. Kesalahan umum: membuang tanda negatif hasil karena dianggap salah, padahal tanda itu informasi arah yang sah. Keterkaitan: menutup Bab 12 dan menjadi bekal disiplin tanda untuk impedansi Buku 3 serta verifikasi hasil Buku 4 Bab 14 dan Buku 5 Bab 12.

</details>

</details>

<details>
<summary><strong>Bab 13: Daya Sesaat pada Resistor</strong></summary>

**Fokus bab:** Menetapkan perilaku daya sesaat pada resistor sebagai komponen yang seluruh dayanya berubah menjadi kalor.

**Capaian bab:** Pembaca mampu menuliskan p(t) resistor, menjelaskan denyut ganda frekuensinya, dan menghitung energi satu periode dari data berangka.

**Batas bab:** Hanya resistor ideal; formalisasi daya rata-rata sebagai P dan kerangka Q serta S milik Buku 5; daya induktor dan kapasitor di Bab 14.

<details>
<summary>A. Konsep Daya Sesaat sebagai Hasil Kali v(t) dan i(t)</summary>

**Brief:** Tujuan: pembaca dapat merumuskan dan menghitung daya sesaat pada komponen dua terminal mana pun. Cakupan: definisi p(t) = v(t) i(t) pada konvensi tanda pasif, contoh menghitung p pada beberapa saat dalam satu siklus untuk resistor berangka, satuan watt sebagai volt dikali ampere, dan gambaran bentuk gelombang daya yang diperoleh. Kedalaman: perhitungan langsung pada empat titik waktu terpilih dalam satu periode. Notasi: p dalam watt, v dalam volt, i dalam ampere; hasil setiap titik disertai satuan dan diperiksa dimensinya sebagai perkalian volt-ampere. Asumsi dan batas: nilai sesaat berubah cepat sehingga konsep ini pelengkap, bukan pengganti, daya rata-rata yang diformalkan pada Buku 5 Bab 2; pengukuran daya sesaat langsung jarang dilakukan di lapangan. Kesalahan umum: menghitung daya dari rms tegangan dikali rms arus lalu menyebutnya daya sesaat. Keterkaitan: menyambung Bab 12 subbab D tentang tanda daya dan menjadi pintu masuk Bab 14 serta Buku 5 Bab 1 tentang beban umum.

</details>

<details>
<summary>B. Daya Resistor yang Selalu Bernilai Positif dan Maknanya</summary>

**Brief:** Tujuan: pembaca dapat menunjukkan bahwa daya sesaat resistor selalu positif dan menafsirkan maknanya secara energi. Cakupan: argumen bahwa v dan i resistor selalu sefasa sehingga hasil kalinya tak pernah negatif, tafsiran aliran energi satu arah dari rangkaian ke resistor, perubahan seluruh energi menjadi kalor, dan perbandingan singkat dengan komponen penyimpan energi yang dayanya berganti tanda. Kedalaman: argumen tanda disertai sketsa p(t) resistor dan satu contoh numerik pada saat arus negatif. Notasi: v_R dan i_R sefasa dengan referensi pasif; p_R dalam watt selalu tak negatif. Asumsi dan batas: resistor dianggap ideal tanpa komponen reaktif parasitik; pada frekuensi sangat tinggi induktansi lilitan resistor nyata mulai berperan dan dirujuk ke Buku 3 Bab 14. Kesalahan umum: mengira saat arus negatif daya juga negatif pada resistor. Keterkaitan: menjadi kontras pembuka Bab 14 dan dasar pengertian daya aktif pada resistor di Buku 5 Bab 8.

</details>

<details>
<summary>C. Bentuk Gelombang Daya Berdenyut pada Frekuensi Ganda</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dan mensketsa bentuk gelombang daya resistor yang berdenyut pada dua kali frekuensi tegangan. Cakupan: asal denyut dari kuadrat fungsi sinus, identitas sin kuadrat yang menghasilkan komponen tetap dikurangi kosinus frekuensi ganda, frekuensi daya 100 Hz untuk tegangan 50 Hz, nilai minimum nol dan maksimum 2 kali daya rata-rata, serta sketsa p(t) terhadap v(t) pada satu sumbu waktu. Kedalaman: penjelasan dengan identitas trigonometri dari Bab 2 subbab D dan sketsa lengkap satu periode tegangan. Notasi: p(t) dalam watt, f daya = 2f sumber dalam hertz; identitas sin²x = (1 − cos 2x)/2 dipakai eksplisit. Asumsi dan batas: berlaku untuk resistor linear; resistor nonlinear seperti termistor menyimpang dan tidak dibahas. Kesalahan umum: mengira daya berdenyut pada frekuensi yang sama dengan tegangan. Keterkaitan: menyambung Bab 7 subbab C yang memakai identitas sama dan menjadi pratayang uraian p(t) beban umum di Buku 5 Bab 1 subbab B dan C.

</details>

<details>
<summary>D. Energi yang Didesipasikan sebagai Kalor selama Satu Periode</summary>

**Brief:** Tujuan: pembaca dapat menghitung energi kalor yang dihasilkan resistor selama satu periode dan beberapa periode. Cakupan: hubungan energi sebagai integral daya terhadap waktu, hasil untuk satu periode yang setara dengan daya rata-rata dikali T, contoh numerik resistor 100 ohm berarus puncak 2 A pada 50 Hz selama satu periode dan selama satu jam, serta konversi joule ke kilowatt-jam. Kedalaman: dua contoh perhitungan lengkap dari data ke energi dengan satuan dan pemeriksaan dimensi. Notasi: W atau E untuk energi dalam joule, P rata-rata dalam watt, T dalam sekon, R dalam ohm, konversi 1 kWh = 3,6 MJ dinyatakan eksplisit. Asumsi dan batas: nilai R dianggap konstan terhadap suhu; perubahan R akibat pemanasan disebut sebagai penyimpangan nyata tanpa dihitung. Kesalahan umum: mencampur satuan jam dan sekon dalam perhitungan kilowatt-jam. Keterkaitan: menyambung Bab 7 subbab A tentang kesetaraan pemanasan dan menjadi dasar perhitungan tagihan energi pada Buku 5 Bab 15 serta rugi saluran Buku 6 Bab 3.

</details>

<details>
<summary>E. Contoh Perhitungan Daya Sesaat Resistor dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan daya sesaat resistor secara lengkap dari data spesifikasi perangkat. Cakupan: kasus resistor pemanas 220 V rms 440 watt yang ditelusuri nilai hambatannya, arus puncaknya, persamaan v(t) dan i(t)-nya, persamaan p(t)-nya, nilai p pada t = 2,5 ms dan t = 5 ms, serta pemeriksaan bahwa rata-rata p kembali ke 440 watt. Kedalaman: penyelesaian runtut tujuh langkah dengan satuan pada setiap angka dan pemeriksaan dimensi tiap hasil bagi. Notasi: V rms 220 volt, P 440 watt, R dalam ohm dari P = V²/R, ω = 100π rad/s, t dalam sekon atau milisekon dinyatakan eksplisit. Asumsi dan batas: resistor ideal dan tegangan dianggap sinus murni; distorsi jaringan nyata diabaikan dan dirujuk ke Buku 11. Kesalahan umum: memasukkan nilai rms ke persamaan sesaat tanpa mengubahnya ke puncak lebih dahulu. Keterkaitan: merangkum Bab 13 dan memakai keterampilan Bab 4 sampai Bab 7; kasus serupa dipakai ulang pada Buku 5 Bab 8 subbab E.

</details>

<details>
<summary>F. Mengaitkan Perhitungan Daya dengan Pengamatan Pemanasan Resistor</summary>

**Brief:** Tujuan: pembaca dapat menghubungkan angka perhitungan daya dengan gejala pemanasan yang teramati dan batasan daya komponen. Cakupan: tafsiran watt sebagai laju produksi kalor, peringkat daya resistor dan akibat melampauinya, gejala visual dan bau resistor yang kelebihan daya, peran pendinginan dan suhu sekitar, serta keselamatan menyentuh komponen panas. Kedalaman: penjelasan praktik lapangan dengan daftar bernomor; tanpa perhitungan baru. Notasi: peringkat daya dalam watt; suhu sekitar dalam derajat celsius disebut sebagai faktor penurunan peringkat (derating) yang rinciannya milik lembar data pabrikan. Asumsi dan batas: pembahasan kualitatif; analisis termal rinci di luar cakupan seri; aspek keselamatan lengkap milik berkas Keselamatan Kerja Kelistrikan. Kesalahan umum: mengganti resistor terbakar dengan nilai ohm benar tetapi peringkat daya lebih kecil. Keterkaitan: menutup Bab 13 dengan konteks praktik dan menyambung catatan keselamatan Buku 12 Bab 13 serta pemilihan komponen Buku 3 Bab 14.

</details>

</details>

<details>
<summary><strong>Bab 14: Daya Sesaat pada Induktor dan Kapasitor</strong></summary>

**Fokus bab:** Menetapkan perilaku daya sesaat induktor dan kapasitor sebagai komponen penyimpan energi yang dayanya berganti tanda.

**Capaian bab:** Pembaca mampu menjelaskan pertukaran energi medan magnet dan medan listrik, mensketsa p(t) komponen reaktif, dan membandingkannya dengan resistor.

**Batas bab:** Hubungan fasa 90 derajat diterima sebagai pengamatan kualitatif; penurunannya lewat impedansi milik Buku 3; daya reaktif Q sebagai besaran formal milik Buku 5 Bab 4 dan Bab 10.

<details>
<summary>A. Pengamatan Kualitatif Arus Tertinggal 90 Derajat pada Induktor</summary>

**Brief:** Tujuan: pembaca dapat menerima dan menafsirkan fakta bahwa pada induktor arus tertinggal 90 derajat dari tegangan sebelum alat fasor tersedia. Cakupan: penjelasan intuitif bahwa induktor melawan perubahan arus sehingga puncak arus tercapai setelah puncak tegangan, sketsa v(t) dan i(t) dengan beda fasa seperempat siklus, pernyataan hasil tanpa penurunan formal, dan penegasan bahwa penurunan ketat memakai jωL disajikan nanti. Kedalaman: pengamatan kualitatif dengan sketsa; tidak ada aljabar kompleks di bab ini. Notasi: v_L dan i_L dengan referensi pasif, beda fasa 90 derajat atau π/2 radian dinyatakan eksplisit. Asumsi dan batas: induktor dianggap ideal tanpa resistansi lilitan; penyimpangan model nyata dirujuk ke Buku 3 Bab 14 subbab A. Kesalahan umum: mencoba menurunkan hubungan fasa ini dengan aljabar DC yang tidak berlaku. Keterkaitan: menjadi prasyarat subbab B dan dasar penurunan formal pada Buku 3 Bab 3 serta diagram fasor Buku 2 Bab 12.

</details>

<details>
<summary>B. Daya Sesaat Induktor yang Bergantian Positif dan Negatif</summary>

**Brief:** Tujuan: pembaca dapat mensketsa dan menafsirkan daya sesaat induktor yang berganti tanda dua kali setiap siklus. Cakupan: bentuk p_L(t) sebagai hasil kali sinus dan kosinus yang menghasilkan sinusoida frekuensi ganda tanpa komponen tetap, interval seperempat siklus penyerapan dan pengembalian energi, tafsiran fisik pengisian dan pengosongan medan magnet, dan rata-rata satu periode yang bernilai nol. Kedalaman: sketsa p_L(t) disandingkan dengan v_L(t) dan i_L(t) pada satu sumbu waktu, disertai penjelasan interval tandanya. Notasi: p_L dalam watt, frekuensi daya 2f sumber dalam hertz; rata-rata nol dinyatakan sebagai hasil, bukan asumsi. Asumsi dan batas: induktor ideal tanpa rugi; induktor nyata memiliki komponen daya positif kecil dari resistansi lilitannya. Kesalahan umum: menyimpulkan induktor tidak bekerja karena daya rata-ratanya nol. Keterkaitan: menyambung subbab A, dikontraskan dengan resistor Bab 13, dan diformalkan sebagai daya reaktif Q pada Buku 5 Bab 9.

</details>

<details>
<summary>C. Pengamatan Kualitatif Tegangan Tertinggal 90 Derajat pada Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat menerima dan menafsirkan fakta bahwa pada kapasitor tegangan tertinggal 90 derajat dari arus. Cakupan: penjelasan intuitif bahwa tegangan kapasitor tumbuh seiring akumulasi muatan sehingga puncaknya tiba setelah puncak arus, sketsa v_C(t) dan i_C(t), perbandingan cermin dengan kasus induktor, dan pernyataan bahwa penurunan formalnya memakai 1/(jωC) nanti. Kedalaman: pengamatan kualitatif dengan sketsa sejajar format subbab A. Notasi: v_C dan i_C dengan referensi pasif, beda fasa 90 derajat dinyatakan eksplisit arah mendahuluinya. Asumsi dan batas: kapasitor ideal tanpa kebocoran dan tanpa ESR; model nyata dirujuk ke Buku 3 Bab 14 subbab B. Kesalahan umum: menukar pernyataan sehingga menyebut tegangan mendahului arus pada kapasitor. Keterkaitan: menjadi prasyarat subbab D dan dasar penurunan Buku 3 Bab 4 serta perbandingan perilaku elemen di subbab F bab ini.

</details>

<details>
<summary>D. Daya Sesaat Kapasitor dan Pertukaran Energinya</summary>

**Brief:** Tujuan: pembaca dapat mensketsa dan menafsirkan daya sesaat kapasitor yang juga berganti tanda pada frekuensi ganda. Cakupan: bentuk p_C(t) yang serupa dengan induktor tetapi berlawanan fasa dengannya, interval pengisian medan listrik dan pengembaliannya, fakta bahwa pada setiap saat jumlah daya induktor dan kapasitor ideal dapat saling meniadakan dalam rangkaian seri tertentu, dan rata-rata nol satu periode. Kedalaman: sketsa p_C(t) dan pembahasan interval energi, disertai catatan pratayang pertukaran L dan C yang menjadi inti resonansi Buku 7. Notasi: p_C dalam watt, frekuensi daya 2f; tanda dibaca pada konvensi pasif Bab 12. Asumsi dan batas: kapasitor ideal; arus bocor dan ESR membuat komponen positif kecil pada kenyataannya. Kesalahan umum: mengira kapasitor menyerap daya seperti resistor karena lampunya menyala saat dihubungkan. Keterkaitan: menyambung subbab C, menjadi pratayang resonansi Buku 7 Bab 1 subbab B, dan diformalkan sebagai Q kapasitor pada Buku 5 Bab 10.

</details>

<details>
<summary>E. Konsep Penyimpanan Energi pada Medan Magnet dan Medan Listrik</summary>

**Brief:** Tujuan: pembaca dapat menghitung energi sesaat yang tersimpan dalam induktor dan kapasitor serta menghubungkannya dengan daya. Cakupan: rumus energi induktor W = ½ L i² dan kapasitor W = ½ C v², tafsiran daya sebagai laju perubahan energi tersimpan, siklus energi dari nol ke maksimum lalu kembali nol setiap setengah siklus, contoh numerik energi maksimum induktor 100 mH berarus puncak 2 A yaitu 0,2 joule, dan contoh kapasitor 10 µF pada puncak 311 V yaitu sekitar 0,48 joule. Kedalaman: dua contoh perhitungan lengkap dengan satuan joule dan pemeriksaan dimensi dari henry-ampere kuadrat serta farad-volt kuadrat. Notasi: W dalam joule, L dalam henry, C dalam farad, i dan v nilai sesaat dalam ampere dan volt. Asumsi dan batas: komponen dianggap linier sehingga rumus kuadrat berlaku; inti magnet jenuh menyimpang dan dirujuk ke berkas Transformator. Kesalahan umum: memakai nilai rms ke dalam rumus energi sesaat yang menuntut nilai sesaat. Keterkaitan: menyambung Bab 14 subbab B dan D, menjadi dasar energi kumparan terkopel Buku 9 Bab 6, dan bahaya energi tersimpan pada Buku 6 Bab 13 serta Buku 12 Bab 13.

</details>

<details>
<summary>F. Perbandingan Perilaku Energi Resistor, Induktor, dan Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat merangkum dan membedakan perilaku daya serta energi ketiga elemen pasif dalam satu perbandingan sistematis. Cakupan: perbandingan arah aliran energi satu arah pada resistor versus bolak-balik pada induktor dan kapasitor, perbandingan tanda p(t), perbandingan bentuk gelombang daya, perbandingan penyimpanan energi menjadi kalor versus medan magnet versus medan listrik, dan penyajian sebagai senarai bernomor karena tabel dilarang. Kedalaman: sintesis Bab 13 dan Bab 14 dalam daftar bernomor lengkap yang siap dirujuk bab-bab berikutnya. Notasi: p_R, p_L, p_C dalam watt; W_L dan W_C dalam joule; seluruh simbol mengacu definisi bab ini dan Bab 13. Asumsi dan batas: semua elemen dianggap ideal; penyimpangan nyata dirangkum rujukannya ke Buku 3 Bab 14. Kesalahan umum: menganggap induktor dan kapasitor identik karena sama-sama berrata-rata nol padahal jenis medan dan hubungan fasanya berlawanan. Keterkaitan: menutup Bab 14, merangkum bekal daya sebelum formalisasi P, Q, dan S pada Buku 5, dan dipakai sebagai rujukan sifat elemen di Buku 3 Bab 12.

</details>

</details>

<details>
<summary><strong>Bab 15: Pembacaan Dasar Osiloskop untuk Gelombang AC</strong></summary>

**Fokus bab:** Melatih pembacaan dasar osiloskop untuk memperoleh amplitudo, periode, dan frekuensi gelombang AC.

**Capaian bab:** Pembaca mampu mengatur osiloskop untuk tampilan stabil, membaca Vm dan T dari skala, menghitung f, dan mengoreksi pembacaan sesuai sikap probe.

**Batas bab:** Hanya pembacaan dasar satu dan dua kanal; metode pengukuran beda fasa, probe rinci, dan ketidakpastian milik Buku 12; keselamatan rinci milik berkas Keselamatan Kerja Kelistrikan.

<details>
<summary>A. Osiloskop sebagai Penampil Tegangan terhadap Waktu</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan fungsi osiloskop dan bagian-bagian utama pengendali tampilannya. Cakupan: peran osiloskop menampilkan v terhadap t secara langsung berbeda dari multimeter yang hanya menampilkan angka, fungsi skala vertikal volt per divisi, skala horizontal sekon per divisi, dan sistem pemicu yang menstabilkan gambar; pengenalan kanal satu dan kanal dua. Kedalaman: pengenalan fungsional tiap pengendali tanpa prosedur pengukuran yang rinci. Notasi: satuan skala vertikal volt/div dan horizontal s/div atau ms/div didefinisikan saat pertama dipakai. Asumsi dan batas: osiloskop dianggap jenis umum laboratorium; osiloskop penyimpan digital mengikuti logika pembacaan yang sama; teori alat rinci milik berkas Pengukuran Listrik. Kesalahan umum: mengira osiloskop mengukur arus langsung padahal yang ditampilkan selalu tegangan. Keterkaitan: menjadi pintu Bab 15 dan dasar seluruh pengukuran osiloskop Buku 12 Bab 3 sampai Bab 5.

</details>

<details>
<summary>B. Membaca Amplitudo Puncak dari Skala Vertikal</summary>

**Brief:** Tujuan: pembaca dapat menghitung tegangan puncak dari jumlah divisi dan skala vertikal yang terpasang. Cakupan: prosedur menghitung jumlah divisi dari garis tengah ke puncak, perkalian dengan volt per divisi, penerapan koreksi probe ×10, contoh berangka tiga divisi pada 2 V/div dengan probe ×1 sehingga Vm = 6 V, dan konversi ke Vrms dengan faktor √2 sebagai latihan silang. Kedalaman: dua contoh pembacaan lengkap dengan koreksi probe dan pemeriksaan hasil melalui konversi rms. Notasi: Vm dalam volt, skala dalam V/div, faktor probe ×1 atau ×10 disebut eksplisit; Vrms turunan dalam volt. Asumsi dan batas: garis tengah referensi dianggap sudah dikalibrasi pada nol; ketidakpastian pembacaan divisi disebut dan rinciannya milik Buku 12 Bab 10. Kesalahan umum: lupa mengalikan faktor probe ×10 sehingga hasil sepuluh kali lebih kecil. Keterkaitan: menyambung Bab 4 subbab B dan E tentang amplitudo dan menjadi dasar pengukuran Buku 12 Bab 3 subbab B.

</details>

<details>
<summary>C. Membaca Periode dari Skala Horizontal dan Menghitung Frekuensi</summary>

**Brief:** Tujuan: pembaca dapat menentukan periode dari tampilan osiloskop lalu menghitung frekuensinya. Cakupan: prosedur mengukur jarak divisi antara dua puncak berurutan, perkalian dengan sekon per divisi, perhitungan f = 1/T, contoh berangka empat divisi pada 5 ms/div sehingga T = 20 ms dan f = 50 Hz, serta pemeriksaan silang terhadap frekuensi jaringan. Kedalaman: dua contoh pembacaan lengkap termasuk satu dengan skala mikrodetik untuk sinyal audio. Notasi: T dalam sekon atau milisekon, skala dalam s/div, f dalam hertz; konversi awalan dinyatakan eksplisit sebelum membagi. Asumsi dan batas: gelombang dianggap periodik stabil; pemicu yang buruk membuat pengukuran jarak tidak sah dan gejalanya disebut singkat. Kesalahan umum: salah mengalikan jumlah divisi dengan skala atau salah menempatkan koma desimal pada milisekon. Keterkaitan: menyambung Bab 5 subbab B dan menjadi prosedur baku pengukuran Buku 12 Bab 3 subbab C.

</details>

<details>
<summary>D. Probe ×1 dan ×10 serta Koreksi Pembacaannya</summary>

**Brief:** Tujuan: pembaca dapat memilih sikap probe yang tepat dan mengoreksi pembacaan sesuai sikapnya. Cakupan: perbedaan probe ×1 yang meneruskan tegangan apa adanya dan ×10 yang membagi sepuluh sebelum masuk alat, alasan sikap ×10 mengurangi pembebanan rangkaian, keharusan mengeset osiloskop atau mengalikan manual sesuai sikap, dan contoh pembacaan yang salah setel beserta koreksinya. Kedalaman: penjelasan pilihan dan dua contoh koreksi berangka. Notasi: faktor ×1 dan ×10 sebagai pembagi tak berdimensi; tegangan dalam volt sebelum dan sesudah koreksi. Asumsi dan batas: probe dianggap terkompensasi; kompensasi probe dan efek kapasitansinya dibahas lebih dalam pada Buku 12 Bab 9. Kesalahan umum: memakai probe ×10 tetapi setelan alat ×1 sehingga hasil terbaca sepuluh kali lebih besar. Keterkaitan: menyambung subbab B dan menjadi prasyarat pengukuran presisi Buku 12 Bab 9 subbab A.

</details>

<details>
<summary>E. Perbedaan Tampilan Osiloskop dan Angka pada Multimeter</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa osiloskop dan multimeter AC menunjukkan angka berbeda untuk gelombang yang sama. Cakupan: osiloskop menampilkan bentuk dan nilai puncak sesaat, multimeter menampilkan satu angka rms hasil deteksi internalnya, kasus sinus murni ketika Vrms meter sama dengan Vm osiloskop dibagi √2, kasus gelombang terdistorsi ketika keduanya tampak bertentangan karena metode deteksi alat, dan cara memakai keduanya saling melengkapi. Kedalaman: satu contoh rekonsiliasi angka berangka untuk sinus dan satu ilustrasi kualitatif untuk gelombang terdistorsi. Notasi: Vm dari osiloskop dalam volt, Vrms dari meter dalam volt, faktor √2 sebagai jembatan keduanya. Asumsi dan batas: meter dianggap rata-rata terkoreksi atau true RMS sesuai jenisnya; pembedaan jenis meter diperdalam Buku 12 Bab 2. Kesalahan umum: menyimpulkan salah satu alat rusak padahal perbedaannya wajar karena besaran yang ditampilkan berbeda. Keterkaitan: menyambung Bab 7 subbab F dan Bab 8 subbab C serta menjadi motivasi pengukuran terpadu pada Buku 12 Bab 2 dan Bab 3.

</details>

<details>
<summary>F. Aspek Keselamatan Dasar saat Menghubungkan Probe (rujukan berkas Keselamatan Kerja Kelistrikan)</summary>

**Brief:** Tujuan: pembaca dapat menerapkan aturan keselamatan minimum sebelum dan saat menghubungkan probe osiloskop ke rangkaian bertegangan. Cakupan: bahaya tegangan jaringan 220 V rms dengan puncak sekitar 311 V, aturan bahwa bumi penjepit probe tersambung ke rangka alat dan ke bumi, bahaya menghubungkan penjepit ke titik yang tidak sepotensial bumi sehingga terjadi hubung singkat, pemeriksaan batas tegangan maksimum probe dan alat, serta ikhtisar alat pelindung dan kebiasaan satu tangan. Kedalaman: daftar periksa bernomor delapan butir yang wajib dilalui sebelum mengukur. Notasi: tegangan dalam volt rms dan puncak; batas alat dikutip dari spesifikasi yang perlu verifikasi lembar data. Asumsi dan batas: hanya ikhtisar; prosedur keselamatan lengkap, nilai ambang bahaya tubuh manusia, dan APD rinci milik berkas Keselamatan Kerja Kelistrikan dan diringkas ulang pada Buku 12 Bab 13. Kesalahan umum: menjepitkan probe bumi (ground probe) ke titik sembarang pada rangkaian yang tidak berbumi. Keterkaitan: menutup Bab 15 dan menjadi rujukan keselamatan seluruh praktikum Buku 12 serta pemasangan kapasitor koreksi Buku 6 Bab 13.

</details>

</details>

<details>
<summary><strong>Bab 16: Workshop Terapan: Karakterisasi Gelombang AC Rumah Tangga dengan Angka Nyata</strong></summary>

**Fokus bab:** Menerapkan seluruh konsep Bab 1 sampai Bab 15 pada satu kasus karakterisasi gelombang dan beban rumah tangga berangka nyata.

**Capaian bab:** Pembaca mampu menelusuri data pelat nama menjadi parameter gelombang lengkap, menghitung arus dan faktor gelombang, serta memeriksa kewajaran seluruh hasil.

**Batas bab:** Kasus dibatasi satu fasa sinus murni; beban tiga fasa milik Buku 10 dan beban terdistorsi milik Buku 11.

<details>
<summary>A. Membaca Data Pelat Nama Perangkat 220 V 50 Hz</summary>

**Brief:** Tujuan: pembaca dapat mengekstrak seluruh besaran yang diperlukan dari pelat nama perangkat rumah tangga sebagai data awal kasus. Cakupan: pelat nama contoh pemanas air 220 V, 50 Hz, 880 W; penafsiran tiap angka sebagai Vrms, frekuensi nominal, dan daya aktif; identifikasi besaran yang tidak tertulis seperti Vm, T, ω, dan I yang harus dihitung; serta penyusunan daftar data diketahui dan ditanyakan. Kedalaman: pembacaan terbimbing yang menghasilkan daftar data terstruktur sebelum perhitungan dimulai. Notasi: Vrms = 220 volt, f = 50 hertz, P = 880 watt; setiap angka pelat nama dipasangkan simbol dan satuannya. Asumsi dan batas: perangkat dianggap resistif murni sebagai penyederhanaan kasus; penyimpangan beban induktif nyata dibahas mulai Buku 5. Kesalahan umum: langsung menghitung tanpa mendaftar data sehingga satuan tertukar di tengah jalan. Keterkaitan: menyambung Bab 3 subbab F dan membuka rantai perhitungan subbab B sampai F bab ini.

</details>

<details>
<summary>B. Menghitung Nilai Puncak, Puncak ke Puncak, ω, dan T dari Data Nominal</summary>

**Brief:** Tujuan: pembaca dapat menurunkan seluruh parameter gelombang dari data nominal pelat nama. Cakupan: perhitungan Vm = √2 × 220 V sekitar 311 V, Vpp = 2Vm sekitar 622 V, T = 1/50 Hz = 20 ms, ω = 2π × 50 sekitar 314,16 rad/s, penulisan persamaan lengkap v(t) = 311 sin(314,16 t) volt dengan φ = 0 sebagai pilihan acuan, dan pemeriksaan tiap hasil dengan konversi balik. Kedalaman: lima perhitungan runtut dengan satuan pada setiap langkah dan pemeriksaan dimensi di akhir tiap langkah. Notasi: Vm dan Vpp dalam volt, T dalam milisekon lalu sekon, ω dalam rad/s; faktor √2 dan 2π dinyatakan eksplisit sumbernya dari Bab 7 dan Bab 5. Asumsi dan batas: tegangan dianggap sinus murni tanpa distorsi; toleransi tegangan jaringan nyata diabaikan dalam kasus ini dan dicatat sebagai penyederhanaan. Kesalahan umum: melaporkan ω tanpa satuan rad/s atau menghitung T dalam menit. Keterkaitan: memakai hasil Bab 4, Bab 5, dan Bab 7; persamaan v(t) ini menjadi masukan subbab C dan pembanding sketsa Bab 4 subbab D.

</details>

<details>
<summary>C. Menghitung Arus Efektif dari Daya dan Tegangan Nominal</summary>

**Brief:** Tujuan: pembaca dapat menghitung arus yang ditarik perangkat dari daya dan tegangan nominalnya lalu menuliskan persamaan arusnya. Cakupan: perhitungan I = P/V = 880/220 = 4 A untuk beban resistif, penegasan syarat faktor daya satu pada beban resistif, perhitungan Im = √2 × 4 A sekitar 5,66 A, penulisan i(t) = 5,66 sin(314,16 t) ampere sefasa dengan v(t), dan tafsiran 4 A terhadap pemilihan penghantar dan pengaman secara kualitatif. Kedalaman: perhitungan lengkap berangka dengan penjelasan syarat berlakunya rumus P = V I. Notasi: I dan Im dalam ampere, P dalam watt, V dalam volt; hubungan I = P/V diperiksa dimensinya sebagai watt per volt sama dengan ampere. Asumsi dan batas: rumus hanya eksak untuk beban resistif sinus murni; untuk beban berfaktor daya lain rumusnya menjadi I = P/(V cos φ) yang diperkenalkan Buku 5 Bab 7 dan Buku 6 Bab 2. Kesalahan umum: memakai rumus resistif untuk beban motor yang faktor dayanya di bawah satu sehingga arusnya terhitung terlalu kecil. Keterkaitan: menyambung Bab 7 subbab D dan menjadi dasar pembahasan arus saluran pada Buku 6 Bab 1 serta pengukuran Buku 12 Bab 8.

</details>

<details>
<summary>D. Mengevaluasi Faktor Bentuk dan Faktor Puncak Gelombang Sinus Jala-Jala</summary>

**Brief:** Tujuan: pembaca dapat mengevaluasi kedua faktor bentuk untuk kasus gelombang jaringan dan menafsirkan hasilnya. Cakupan: perhitungan faktor puncak Vm/Vrms = 311/220 = √2 sekitar 1,414, perhitungan faktor bentuk 1,11 dari data rms dan rata-rata, verifikasi bahwa hasil cocok dengan angka baku sinus pada Bab 10 subbab C, penafsiran kecocokan sebagai konfirmasi gelombang masih sinus murni, dan diskusi singkat faktor puncak terhadap ketahanan isolasi peralatan rumah. Kedalaman: dua perhitungan faktor lengkap dengan pembandingan ke angka baku dan satu paragraf interpretasi. Notasi: faktor tak berdimensi; tegangan dalam volt konsisten dari subbab B. Asumsi dan batas: evaluasi mengandaikan data jaringan ideal; jaringan terdistorsi nyata menghasilkan faktor puncak lebih tinggi yang dianalisis Buku 11 Bab 4 dan Bab 5. Kesalahan umum: menghitung faktor dari data dua gelombang berbeda. Keterkaitan: memakai Bab 10 subbab C dan E; penyimpangan faktor pada beban nyata menjadi topik Buku 11 Bab 1 dan Buku 12 Bab 2.

</details>

<details>
<summary>E. Menelusuri Pengaruh Penyimpangan Frekuensi terhadap Periode</summary>

**Brief:** Tujuan: pembaca dapat menghitung sensitivitas periode dan ω terhadap penyimpangan frekuensi jaringan di sekitar nilai nominalnya. Cakupan: perhitungan T dan ω pada f = 49,5 Hz dan f = 50,5 Hz sebagai batas penyimpangan wajar, perbandingan perubahan T terhadap perubahan f, tafsiran mengapa alat berbasis waktu dapat terpengaruh, dan catatan bahwa stabilitas frekuensi dijaga pengelola sistem. Kedalaman: dua set perhitungan pembanding lengkap dengan tabel dilarang sehingga hasil disajikan sebagai senarai bernomor. Notasi: f dalam hertz, T dalam milisekon dengan ketelitian tiga angka signifikan, ω dalam rad/s; satuan dijaga konsisten antar kasus. Asumsi dan batas: rentang penyimpangan 49,5 sampai 50,5 Hz dipakai sebagai ilustrasi dan perlu verifikasi standar kualitas daya setempat bila dikutip sebagai ketentuan; analisis stabilitas sistem milik berkas Sistem Tenaga Listrik. Kesalahan umum: menganggap periode tetap 20 ms padahal frekuensi nyata menyimpang. Keterkaitan: memakai Bab 5 subbab D dan menjadi pengait kualitas frekuensi pada Buku 11 Bab 11 subbab A.

</details>

<details>
<summary>F. Menyusun Hasil Perhitungan dan Memeriksa Kewajaran Satuannya</summary>

**Brief:** Tujuan: pembaca dapat merangkum seluruh hasil kasus menjadi laporan mini yang tertib satuan dan terkendali kewajarannya. Cakupan: penyusunan daftar hasil lengkap Vrms, Vm, Vpp, T, f, ω, I, Im, P, faktor bentuk, dan faktor puncak dalam satu senarai bernomor; prosedur pemeriksaan dimensi tiap besaran; pemeriksaan kewajaran orde besar tiap hasil terhadap pengalaman sehari-hari; dan format penyajian hasil yang siap dipakai pada bab-bab berikut dan buku berikutnya. Kedalaman: sintesis penuh kasus subbab A sampai E disertai tiga contoh pemeriksaan kewajaran berangka. Notasi: seluruh simbol dan satuan terkumpul didefinisikan ulang sekali sebagai rangkuman seri Bab 1 sampai Bab 15. Asumsi dan batas: laporan mini bersifat latihan; format laporan pengukuran lengkap dengan ketidakpastian menjadi milik Buku 12 Bab 15. Kesalahan umum: melaporkan angka tanpa satuan atau dengan satuan yang tidak konsisten antar baris. Keterkaitan: menutup Buku 1 secara utuh dan menjadi format kerja untuk workshop Buku 2 Bab 16, Buku 3 Bab 15, serta laporan akhir Buku 12 Bab 15.

</details>

</details>

</details>
<details>
<summary><strong>Buku 2: Bilangan Kompleks dan Fasor sebagai Alat Analisis AC</strong></summary>

**Fokus:** Menyediakan alat matematika bilangan kompleks dan fasor untuk memindahkan persoalan arus bolak-balik keadaan tunak dari domain waktu yang penuh trigonometri ke domain aljabar yang ringkas.

**Posisi dalam seri:** Buku alat kedua dari dua belas buku; menjadi jembatan antara bahasa gelombang Buku 1 dan analisis impedansi serta rangkaian pada Buku 3 dan Buku 4.

**Prasyarat:** Trigonometri dan pembacaan gelombang sinusoidal dari Buku 1 Bab 2, Bab 4, dan Bab 6; aljabar pangkat dan akar tingkat sekolah menengah; belum diperlukan keterampilan analisis rangkaian.

**Jalur inti dan pengayaan:** Jalur inti mencakup Bab 2 sampai Bab 15 dan wajib dikuasai berurutan; Bab 1 bersifat motivasional; Bab 16 adalah workshop terapan berangka; pembaca yang telah lancar bilangan kompleks tetap wajib membaca Bab 10 sampai Bab 15 karena konvensi fasor seri ini ditetapkan di sana.

**Capaian pembelajaran:** Pembaca mampu mengubah bilangan kompleks antar bentuk kartesius, polar, dan eksponensial, melakukan empat operasi dasar dan konjugasi, mentransformasi sinusoida menjadi fasor dan sebaliknya, menggambar diagram fasor, menerapkan sifat turunan dan integral dalam domain fasor, serta menguji keberlakuan fasor sebelum menganalisis rangkaian.

**Batas cakupan:** Hanya alat matematika dan transformasinya; analisis rangkaian utuh milik Buku 3 dan Buku 4; perilaku transien tidak dibahas karena fasor tidak berlaku padanya; dekomposisi spektral gelombang tak sinus milik Buku 11; pembuktian matematis ketat identitas Euler milik rujukan matematika dan tidak dilakukan di sini.

<details>
<summary><strong>Bab 1: Kebutuhan Bilangan Kompleks dalam Analisis AC</strong></summary>

**Fokus bab:** Menumbuhkan motivasi pemakaian bilangan kompleks dengan memperlihatkan kesulitan jalan trigonometri langsung.

**Capaian bab:** Pembaca mampu menjelaskan masalah apa yang diselesaikan bilangan kompleks dalam analisis AC dan memetakan alur belajar buku ini.

**Batas bab:** Hanya motivasi dan peta belajar; teknik sebenarnya dimulai Bab 2; contoh rangkaian nyata belum diberikan.

<details>
<summary>A. Kesulitan Memanipulasi Fungsi Sinus secara Langsung</summary>

**Brief:** Tujuan: pembaca dapat merasakan sendiri kesulitan menjumlahkan dan mendiferensiasi sinusoida secara trigonometri langsung. Cakupan: demonstrasi penjumlahan dua sinusoida berbeda fasa memakai identitas sudut yang panjang dan rawan salah, perbandingan jumlah langkah dengan cara yang akan datang, contoh turunan dan integral sinusoida yang berulang memunculkan kosinus, serta pernyataan masalah bahwa rangkaian L dan C mengubah persamaan menjadi persamaan diferensial. Kedalaman: satu demonstrasi penuh penjumlahan trigonometri dua gelombang berangka untuk memperlihatkan kerumitannya; tidak diselesaikan sampai tuntas agar kontrasnya terasa. Notasi: v₁ dan v₂ dalam volt dengan fasa φ₁ dan φ₂ dalam derajat; identitas yang dipakai dirujuk dari Buku 1 Bab 2 subbab D. Asumsi dan batas: kedua gelombang berfrekuensi sama; kasus berbeda frekuensi memang tidak pernah dapat diringkas menjadi satu sinusoida dan itu dirujuk ke Buku 4 Bab 9. Kesalahan umum: menganggap cara trigonometri langsung salah; cara itu benar tetapi tidak praktis untuk rangkaian besar. Keterkaitan: menjadi motivasi seluruh Buku 2 dan pembanding hasilnya ditampilkan lagi pada Bab 13 subbab E serta Bab 16 subbab D.

</details>

<details>
<summary>B. Peran Bilangan Kompleks dalam Meringkas Amplitudo dan Fasa</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan gagasan besar bahwa satu bilangan kompleks mampu membawa amplitudo dan fasa sekaligus. Cakupan: kebutuhan menyimpan dua informasi gelombang yaitu besar Vm dan sudut φ, gagasan memadukan keduanya menjadi satu objek aljabar, pratinjau bahwa operasi pada gelombang menjadi operasi pada bilangan, dan contoh satu pasang data gelombang yang ditulis sebagai satu bilangan kompleks. Kedalaman: penjelasan konseptual dengan satu contoh penulisan; operasi sebenarnya baru dilatih mulai Bab 4. Notasi: pasangan (Vm, φ) ditulis informal sebagai Vm ∠ φ sebagai pratinjau notasi polar Bab 3; satuan Vm volt dan φ derajat disebut eksplisit. Asumsi dan batas: frekuensi tidak ikut disimpan karena seragam di seluruh rangkaian tunak; batasan ini ditegaskan lagi di Bab 10 subbab C. Kesalahan umum: mengira bilangan kompleks adalah bilangan khayali tanpa makna fisis padahal ia wadah informasi yang terukur. Keterkaitan: menyambung subbab A dan membuka jalan ke Bab 2 serta definisi fasor Bab 10.

</details>

<details>
<summary>C. Gambaran Perpindahan dari Domain Waktu ke Domain Fasor</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan secara garis besar alur kerja analisis domain fasor dari awal sampai kembali ke waktu. Cakupan: tiga langkah besar berupa transformasi sinusoida ke fasor, penyelesaian aljabar kompleks, dan transformasi balik ke fungsi waktu; analogi pemakaian logaritma untuk menyederhanakan perkalian pada masa lalu; pernyataan bahwa seluruh buku ini melatih ketiga langkah itu; dan contoh skema alur pada satu masalah sederhana. Kedalaman: penjelasan alur dengan diagram kalimat bernomor; contoh masalah penuh ditunda ke Bab 11 dan Bab 16. Notasi: istilah domain waktu dan domain fasor didefinisikan pada kemunculan pertama; v(t) versus V sebagai pasangan lambang yang dipakai konsisten seluruh seri. Asumsi dan batas: alur hanya sah untuk keadaan tunak sinusoidal; syarat ini menjadi isi Bab 15. Kesalahan umum: mengira hasil akhir analisis fasor adalah bilangan kompleks itu sendiri padahal harus dikembalikan menjadi fungsi waktu. Keterkaitan: menjadi kerangka berpikir seluruh buku; diwujudkan prosedural pada Bab 11 dan dipraktikkan penuh pada Buku 3 mulai Bab 1.

</details>

<details>
<summary>D. Pemakaian Historis Bilangan Kompleks dalam Teknik Elektro</summary>

**Brief:** Tujuan: pembaca dapat menyebut secara ringkas jejak pemakaian bilangan kompleks dalam teknik elektro dan alasan notasi j. Cakupan: pemakaian metode simbolik untuk arus bolak-balik sejak akhir abad kesembilan belas, alasan insinyur listrik memakai j karena i telah dipakai untuk arus sesaat, penerimaan luas notasi kompleks pada analisis tenaga dan telekomunikasi, serta kedudukan metode fasor sebagai standar kerja sampai kini. Kedalaman: narasi pendek dua paragraf berfokus pada alasan praktis notasi, bukan sejarah murni. Notasi: j sebagai satuan imajiner dan i sebagai arus sesaat; kedua lambang dibedakan tegas sejak awal. Asumsi dan batas: klaim historis dibatasi pada garis besar yang lazim diterima literatur teknik; tanggal dan nama rinci tidak diwajibkan. Kesalahan umum: menuliskan i untuk satuan imajiner dalam naskah kelistrikan sehingga bertabrakan dengan lambang arus. Keterkaitan: menyiapkan kesepakatan notasi Bab 2 subbab A dan F serta konsistensi notasi seluruh seri sampai Buku 12.

</details>

<details>
<summary>E. Peta Belajar Buku Ini dan Kemampuan yang Dituju</summary>

**Brief:** Tujuan: pembaca dapat menavigasi struktur Buku 2 dan mengetahui kemampuan akhir yang dituntut dari setiap babnya. Cakupan: pemetaan Bab 2 sampai Bab 9 sebagai aljabar kompleks, Bab 10 sampai Bab 12 sebagai konsep dan gambar fasor, Bab 13 dan Bab 14 sebagai sifat operasi, Bab 15 sebagai pagar keberlakuan, Bab 16 sebagai latihan terpadu; penunjukan bab yang boleh dibaca cepat bagi yang sudah lancar; dan daftar periksa kemampuan mandiri sebagai alat uji diri. Kedalaman: orientasi navigasional dengan daftar bernomor; tidak ada materi teknis baru. Notasi: penomoran bab dan subbab dirujuk eksplisit agar pembaca dapat melompat dengan sadar. Asumsi dan batas: peta mengandaikan pembaca menempuh Buku 1 lebih dahulu; tanpa itu Bab 10 akan kehilangan konteks gelombangnya. Kesalahan umum: melompat langsung ke fasor tanpa menguasai konversi polar yang menjadi sumber sebagian besar kesalahan hitung nanti. Keterkaitan: menutup Bab 1 dan menjadi pemandu urutan baca sampai Bab 16 serta jembatan ke Buku 3 Bab 1.

</details>

</details>

<details>
<summary><strong>Bab 2: Satuan Imajiner dan Bentuk Kartesius Bilangan Kompleks</strong></summary>

**Fokus bab:** Menetapkan satuan imajiner j, pangkat siklisnya, dan bentuk kartesius sebagai bentuk kerja pertama bilangan kompleks.

**Capaian bab:** Pembaca mampu memakai aturan j² = −1, mengidentifikasi bagian real dan imajiner, serta menguji kesamaan dua bilangan kompleks.

**Batas bab:** Hanya bentuk kartesius dan sifat j; bidang kompleks dan bentuk polar milik Bab 3; operasi perkalian lengkap di Bab 6.

<details>
<summary>A. Definisi Satuan j sebagai Akar Kuadrat Negatif Satu dan Alasan Bukan i</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan satuan imajiner j dan menjelaskan alasan pemilihan lambang itu dalam teknik elektro. Cakupan: definisi j melalui sifat j² = −1 tanpa mempersoalkan keberadaannya sebagai bilangan riil, peran j sebagai operator pemutar yang makna geometrisnya datang di Bab 9, alasan historis pemilihan j karena i dipakai untuk arus sesaat, dan kesepakatan penulisan j di depan angka seperti 3j atau j3 yang dipakai konsisten seri ini. Kedalaman: definisi operasional disertai contoh menulis lima bilangan kompleks sederhana. Notasi: j satuan imajiner tak bersatuan; i(t) tetap milik arus dalam ampere; bentuk penulisan hasil kali j dengan angka dinyatakan baku. Asumsi dan batas: j diperlakukan sebagai objek aljabar dengan satu aturan kuadrat; konstruksi matematis bilangan kompleks tidak diperlukan untuk memakainya. Kesalahan umum: menulis √(−a)√(−b) = √(ab) untuk a dan b positif yang tidak sah pada bilangan negatif. Keterkaitan: menjadi fondasi Bab 2 sampai Bab 9 dan alasan notasi ini menyambung Bab 1 subbab D.

</details>

<details>
<summary>B. Pangkat Siklis Satuan j: j, j², j³, dan j⁴</summary>

**Brief:** Tujuan: pembaca dapat menyederhanakan pangkat j berapa pun melalui siklus empatannya. Cakupan: penjabaran j¹ = j, j² = −1, j³ = −j, j⁴ = 1 dan pengulangannya, prosedur menyederhanakan pangkat besar dengan membagi modulo empat, contoh menyederhanakan j¹³ dan j¹⁰⁰, serta kaitan siklus ini dengan rotasi 90 derajat yang dijelaskan Bab 9. Kedalaman: latihan penyederhanaan enam pangkat berbeda termasuk satu pangkat negatif j pangkat −1 = −j. Notasi: pangkat ditulis sebagai superskrip angka; hasil selalu satu dari empat nilai j, −1, −j, atau 1. Asumsi dan batas: siklus berlaku untuk pangkat bilangan bulat; pangkat pecahan tidak dipakai di seri ini. Kesalahan umum: menghitung j³ sebagai j atau lupa bahwa j pangkat negatif satu sama dengan −j. Keterkaitan: dipakai setiap perkalian kartesius Bab 6 subbab A dan muncul kembali sebagai rotasi pada Bab 9 subbab B.

</details>

<details>
<summary>C. Bentuk Kartesius z = a + jb dan Komponen Penyusunnya</summary>

**Brief:** Tujuan: pembaca dapat menuliskan dan membaca bilangan kompleks dalam bentuk kartesius beserta komponen-komponennya. Cakupan: bentuk umum z = a + jb dengan a bagian real dan b bagian imajiner, penegasan bahwa b sendiri adalah bilangan riil tanpa j, contoh lima bilangan kompleks dari berbagai kuadran tanda, kasus khusus bilangan murni real dan murni imajiner, serta penulisan nol kompleks. Kedalaman: pengenalan bentuk dengan latihan menuliskan lima bilangan dari deskripsi kata-kata. Notasi: z sebagai lambang umum bilangan kompleks, a = Re(z) dan b = Im(z) keduanya bilangan riil tak bersatuan dalam konteks matematika murni. Asumsi dan batas: dalam aplikasi listrik, a dan b akan bersatuan sama, misalnya volt, yang ditegaskan mulai Bab 10. Kesalahan umum: menuliskan bagian imajiner sebagai jb lalu menyebut b sudah termasuk j sehingga menghitung ganda. Keterkaitan: menjadi bentuk kerja Bab 5 untuk penjumlahan dan Bab 6 untuk perkalian; pasangan polarnya datang di Bab 3.

</details>

<details>
<summary>D. Bagian Real dan Bagian Imajiner dari Suatu Bilangan Kompleks</summary>

**Brief:** Tujuan: pembaca dapat mengekstrak bagian real dan bagian imajiner dari bilangan kompleks yang diberikan dalam bentuk apa pun. Cakupan: operator Re dan Im beserta hasilnya yang selalu bilangan riil, contoh ekstraksi dari bentuk kartesius langsung, keharusan merapikan lebih dahulu bila ungkapan belum baku seperti (2 + j3)(j2), latihan mengekstrak dari hasil operasi campuran, dan penafsiran tanda negatif pada bagian imajiner. Kedalaman: latihan ekstraksi pada enam bilangan termasuk dua yang harus disederhanakan lebih dahulu. Notasi: Re(z) dan Im(z) sebagai fungsi bernilai riil; hasil ekstraksi ditulis tanpa j. Asumsi dan batas: ekstraksi hanya bermakna pada bentuk kartesius baku; dari bentuk polar harus dikonversi dulu dengan prosedur Bab 4. Kesalahan umum: menyertakan j pada hasil Im(z) sehingga besaran menjadi kompleks lagi. Keterkaitan: menyambung subbab C, menjadi alat pemeriksaan hasil pada Bab 6 subbab C, dan dipakai membaca komponen daya aktif serta reaktif pada Buku 5 Bab 11 subbab B.

</details>

<details>
<summary>E. Syarat Kesamaan Dua Bilangan Kompleks</summary>

**Brief:** Tujuan: pembaca dapat menguji kesamaan dua bilangan kompleks dan memakainya untuk menyelesaikan persamaan. Cakupan: syarat dua bilangan kompleks sama bila bagian real sama dan bagian imajiner sama secara terpisah, contoh menyelesaikan persamaan kompleks menjadi dua persamaan riil, pemakaian syarat ini untuk menemukan dua besaran tak diketahui yang tersembunyi dalam satu persamaan kompleks, dan kaitannya dengan pemecahan satu persamaan rangkaian menjadi komponen real dan imajiner. Kedalaman: dua contoh penyelesaian persamaan kompleks lengkap langkahnya. Notasi: z₁ = a₁ + jb₁ dan z₂ = a₂ + jb₂; kesamaan ditulis sebagai pasangan syarat a₁ = a₂ dan b₁ = b₂. Asumsi dan batas: kesamaan diuji pada bentuk kartesius; dari bentuk polar kesamaan berarti modulus sama dan sudut sama modulo 360 derajat. Kesalahan umum: menyamakan modulus saja lalu menyimpulkan bilangannya sama. Keterkaitan: menjadi alat pemecah persamaan pada Bab 5 dan Bab 6 serta dasar penyelesaian sistem fasor di Buku 4 Bab 3 dan Bab 4.

</details>

<details>
<summary>F. Operasi Sederhana dengan j dan Kesalahan yang Sering Terjadi</summary>

**Brief:** Tujuan: pembaca dapat melakukan operasi dasar yang melibatkan j dengan benar dan mengenali jebakan aljabar yang lazim. Cakupan: penjumlahan dan pengurangan suku-suku ber-j seperti pada aljabar biasa, perkalian j dengan bilangan riil, penyederhanaan bentuk seperti 2j × 3j = −6, jebakan akar bilangan negatif pada subbab A yang diulang sebagai peringatan, dan sepuluh latihan campuran pendek dengan kunci pemeriksaan mandiri. Kedalaman: latihan prosedural sepuluh butir yang seluruhnya memakai aturan Bab 2. Notasi: seluruh hasil dinyatakan dalam bentuk a + jb baku; angka tak berdimensi dalam konteks latihan murni. Asumsi dan batas: latihan dibatasi bilangan tanpa satuan; satuan masuk ketika z menjadi fasor di Bab 10. Kesalahan umum: menuliskan hasil akhir sebagai b + ja sehingga bagian real dan imajiner tertukar diam-diam. Keterkaitan: memantapkan Bab 2 sebagai keseluruhan dan menjadi prasyarat kelancaran Bab 4, Bab 5, dan Bab 6.

</details>

</details>

<details>
<summary><strong>Bab 3: Bidang Kompleks dan Bentuk Polar</strong></summary>

**Fokus bab:** Memberi makna geometris bilangan kompleks melalui bidang kompleks dan menetapkan bentuk polar sebagai bahasa alami fasor.

**Capaian bab:** Pembaca mampu melukis bilangan kompleks pada bidangnya, menghitung modulus dan argumen, serta menuliskan bentuk polar z = |z| ∠ θ.

**Batas bab:** Geometri dibatasi pada bidang kompleks; konversi angka ke dan dari kartesius dilatih di Bab 4; operasi pada bentuk polar di Bab 6.

<details>
<summary>A. Bidang Kompleks dengan Sumbu Real dan Sumbu Imajiner</summary>

**Brief:** Tujuan: pembaca dapat melukis bilangan kompleks sebagai titik pada bidang kompleks. Cakupan: definisi sumbu mendatar sebagai sumbu real dan sumbu tegak sebagai sumbu imajiner, pelukisan lima bilangan contoh dari keempat kuadran, kedudukan bilangan real murni pada sumbu mendatar dan imajiner murni pada sumbu tegak, serta kedudukan titik asal sebagai nol kompleks. Kedalaman: latihan melukis enam titik dari bentuk kartesius yang diberikan. Notasi: sumbu berlabel Re dan Im tanpa satuan pada tahap ini; koordinat titik ditulis (a, b) pasangan bilangan riil. Asumsi dan batas: bidang dianggap datar Euclidean biasa; tidak ada struktur tambahan yang dibutuhkan. Kesalahan umum: menukar posisi sumbu sehingga kuadran bilangan tergambar cermin. Keterkaitan: menjadi dasar geometris Bab 4 tentang konversi dan Bab 9 tentang rotasi; gambar fasor Buku 2 Bab 12 hidup di bidang ini.

</details>

<details>
<summary>B. Bilangan Kompleks sebagai Vektor Posisi pada Bidang</summary>

**Brief:** Tujuan: pembaca dapat menafsirkan bilangan kompleks sebagai vektor posisi dari titik asal ke titik (a, b). Cakupan: tafsiran vektor dengan panjang dan arah, kesamaan penjumlahan kompleks dengan penjumlahan vektor yang dipakai Bab 5, pengertian bahwa arah vektor membawa informasi fasa, dan contoh menggambar dua vektor kompleks beserta resultannya secara grafis. Kedalaman: penjelasan tafsiran dengan satu contoh penjumlahan grafis metode jajar genjang. Notasi: vektor posisi dilambangkan sama dengan bilangannya z; panjang dan arah menjadi modulus dan argumen pada subbab C dan D. Asumsi dan batas: tafsiran vektor bersifat geometris dua dimensi; tidak boleh dirancukan dengan vektor fisis tiga dimensi ruang. Kesalahan umum: mengira arah vektor kompleks adalah arah arus di ruang nyata. Keterkaitan: menyiapkan penjumlahan grafis Bab 5 subbab B dan diagram fasor Bab 12 serta Buku 3 Bab 5 tentang segitiga impedansi.

</details>

<details>
<summary>C. Modulus |z| sebagai Jarak dari Titik Asal</summary>

**Brief:** Tujuan: pembaca dapat menghitung modulus bilangan kompleks dan menafsirkannya sebagai panjang vektor. Cakupan: definisi |z| = √(a² + b²) dari teorema Pythagoras, contoh perhitungan untuk tiga bilangan berangka, sifat modulus selalu riil tak negatif, makna modulus sebagai amplitudo ketika z menjadi fasor, dan penulisan notasi |z| dengan garis tegak yang akan sering muncul. Kedalaman: perhitungan langsung tiga contoh dengan satuan ditunda ke konteks fasor. Notasi: |z| atau modulus tak bersatuan pada tahap matematika; a dan b komponen kartesius. Asumsi dan batas: rumus Pythagoras berlaku pada bidang datar; ketika a dan b bersatuan sama hasil |z| bersatuan sama pula yang ditegaskan di Bab 10. Kesalahan umum: menghitung |a + jb| sebagai a + b atau melupakan pengkuadratan tanda negatif. Keterkaitan: menyambung Bab 2 subbab E dan Buku 1 Bab 2 subbab E, menjadi setengah bahan konversi Bab 4, dan amplitudo fasor Bab 10 serta impedansi Buku 3 Bab 5 subbab C.

</details>

<details>
<summary>D. Argumen sebagai Sudut terhadap Sumbu Real Positif</summary>

**Brief:** Tujuan: pembaca dapat menentukan argumen bilangan kompleks dengan memperhatikan kuadrannya. Cakupan: definisi argumen sebagai sudut dari sumbu real positif berarah berlawanan jarum jam, perhitungan dasar arctan(b/a) dan keharusan koreksi kuadran, kasus khusus bilangan pada sumbu seperti argumen 90, 180, dan −90 derajat, ketakunikan argumen modulo 360 derajat, dan kesepakatan nilai utama pada rentang −180 sampai 180 derajat. Kedalaman: penentuan argumen untuk lima bilangan dari empat kuadran berbeda sebagai latihan. Notasi: arg z atau θ dalam derajat atau radian eksplisit; nilai utama dinyatakan rentangnya. Asumsi dan batas: koreksi kuadran wajib karena arctan hanya mengenal dua kuadran; prosedur praktisnya dilatih di Bab 4 subbab C. Kesalahan umum: memakai arctan(b/a) mentah untuk bilangan kuadran dua atau tiga sehingga sudut salah 180 derajat. Keterkaitan: menjadi setengah kedua konversi Bab 4 dan sudut fasa fasor Bab 10 serta sudut impedansi Buku 3 Bab 5 subbab D.

</details>

<details>
<summary>E. Bentuk Polar z = |z| ∠ θ dan Cara Penulisannya</summary>

**Brief:** Tujuan: pembaca dapat menuliskan bilangan kompleks dalam bentuk polar dengan notasi yang baku dan konsisten. Cakupan: bentuk z = |z| ∠ θ sebagai pasangan modulus dan argumen, makna simbol ∠ yang dibaca sudut, contoh menulis lima bilangan dari data modulus dan sudut, perbandingan informasi yang dibawa bentuk polar terhadap kartesius, dan kesepakatan satuan sudut yang dinyatakan setiap penulisan. Kedalaman: latihan penulisan lima bilangan dan pembacaan balik informasinya. Notasi: |z| tak bersatuan pada tahap ini, θ dalam derajat sebagai baku default seri untuk sudut fasor kecuali dinyatakan radian; simbol ∠ dipakai konsisten. Asumsi dan batas: bentuk polar kehilangan kemudahan penjumlahan sehingga pemilihan bentuk disesuaikan operasi yang akan dilakukan seperti dirangkum Bab 4 subbab E. Kesalahan umum: menuliskan ∠ tanpa menyebut satuan sudut sehingga derajat dan radian tercampur. Keterkaitan: menjadi bahasa utama fasor Bab 10 sampai Bab 12 dan bentuk penyajian hasil pada Buku 3 dan Buku 4 seluruhnya.

</details>

<details>
<summary>F. Mensketsa Bilangan Kompleks dalam Bentuk Kartesius dan Polar</summary>

**Brief:** Tujuan: pembaca dapat menyajikan satu bilangan kompleks sekaligus dalam kedua bentuk dan kedua gambarnya secara konsisten. Cakupan: prosedur dua arah dari kartesius ke sketsa titik dan vektor, dari polar ke sketsa dengan jangka dan busur derajat, penyandingan lima bilangan dalam kedua bentuk dan kedua sketsa, pemeriksaan konsistensi kuadran antara angka dan gambar, serta kebiasaan memberi label lengkap pada sketsa. Kedalaman: latihan penyajian lima bilangan lengkap dua bentuk dua gambar dengan pemeriksaan silang. Notasi: kedua bentuk ditulis berdampingan sebagai pasangan; sudut pada sketsa ditandai busur berlabel. Asumsi dan batas: sketsa manual cukup untuk pemahaman; presisi gambar tidak dinilai selama kuadran dan urutan panjang benar. Kesalahan umum: gambar berada di kuadran yang berbeda dari angkanya karena salah tanda saat melukis. Keterkaitan: merangkum Bab 3, menjadi pemeriksaan visual konversi Bab 4, dan kebiasaan melukis ini dipakai ulang pada diagram fasor Bab 12 serta Buku 3 Bab 2 subbab D.

</details>

</details>

<details>
<summary><strong>Bab 4: Konversi antara Bentuk Kartesius dan Polar</strong></summary>

**Fokus bab:** Melatih konversi dua arah kartesius-polar sebagai keterampilan hitung yang paling sering dipakai seluruh seri.

**Capaian bab:** Pembaca mampu mengonversi bilangan kompleks ke dua arah dengan koreksi kuadran yang benar dan satuan sudut yang konsisten.

**Batas bab:** Konversi bilangan tanpa satuan; konversi besaran listrik bersatuan dan maknanya masuk Bab 10 dan Buku 3.

<details>
<summary>A. Menghitung Modulus dari Komponen Real dan Imajiner</summary>

**Brief:** Tujuan: pembaca dapat menghitung modulus dari bentuk kartesius secara cepat dan akurat. Cakupan: penerapan |z| = √(a² + b²) pada enam contoh mencakup keempat kuadran, penanganan tanda negatif yang hilang saat dikuadratkan, perhitungan dengan angka berkoma dan awalan, pemakaian kalkulator secara tertib, dan pemeriksaan hasil dengan menaksir letak modulus di antara |a| dan |a| + |b|. Kedalaman: latihan enam perhitungan lengkap dengan pemeriksaan taksiran pada tiap butir. Notasi: a dan b riil; |z| hasil selalu tak negatif; angka ditulis dengan jumlah angka penting yang konsisten. Asumsi dan batas: pada tahap ini bilangan tanpa satuan; ketika dipakai untuk fasor, satuan a dan b wajib sama agar modulus bersatuan sama seperti ditegaskan Bab 10 subbab B. Kesalahan umum: salah menekan tanda pada kalkulator sehingga akar dari bilangan negatif muncul sebagai galat. Keterkaitan: menyambung Bab 3 subbab C dan menjadi langkah pertama konversi kartesius ke polar subbab C bab ini.

</details>

<details>
<summary>B. Menghitung Argumen dengan Fungsi Arcus Tangens</summary>

**Brief:** Tujuan: pembaca dapat menghitung argumen dasar dengan arcus tangens dan menyadari keterbatasan fungsi itu. Cakupan: rumus dasar θ = arctan(b/a) untuk kuadran satu, contoh perhitungan tiga bilangan kuadran satu, demonstrasi kegagalan rumus dasar pada kuadran dua dan tiga, pengenalan fungsi atan2 dua argumen pada kalkulator dan pemrograman, serta kebiasaan selalu menggambar titik sebelum memercayai sudut. Kedalaman: tiga contoh berhasil dan dua contoh gagal yang dianalisis penyebabnya. Notasi: θ dalam derajat sebagai default; arctan dan atan2 dibedakan penulisannya. Asumsi dan batas: atan2 dianggap tersedia pada alat hitung pembaca; bila tidak ada, koreksi manual subbab C wajib dipakai. Kesalahan umum: memercayai keluaran arctan tanpa memeriksa kuadran titik. Keterkaitan: menyambung Bab 3 subbab D dan menjadi bahan baku koreksi kuadran subbab C; keterampilan ini dipakai setiap analisis fasor Buku 3 dan Buku 4.

</details>

<details>
<summary>C. Koreksi Kuadran dalam Menentukan Sudut Argumen</summary>

**Brief:** Tujuan: pembaca dapat menerapkan aturan koreksi kuadran sehingga argumen selalu benar untuk setiap kombinasi tanda a dan b. Cakupan: daftar aturan bernomor untuk keempat kuadran dan keempat kasus sumbu, penambahan atau pengurangan 180 derajat ketika a negatif, penanganan a = 0 dengan sudut ±90 derajat, contoh penuh mengonversi z = −3 + j4 menjadi 5 ∠ 126,87°, dan latihan delapan bilangan mencakup semua kasus. Kedalaman: aturan dinyatakan sebagai senarai bernomor lalu dilatihkan pada delapan contoh dengan kunci. Notasi: sudut hasil dalam derajat dengan satu desimal; modulus dibulatkan wajar dan dinyatakan ketelitiannya. Asumsi dan batas: aturan mengandaikan bentuk kartesius sudah baku; ungkapan belum disederhanakan harus dirapikan lebih dahulu seperti latihan Bab 2 subbab E. Kesalahan umum: lupa koreksi 180 derajat untuk kuadran tiga sehingga sudut jatuh di kuadran satu. Keterkaitan: melengkapi subbab A dan B menjadi prosedur konversi utuh subbab berikut; hasil latihan ini dipakai pada contoh fasor Bab 10 dan Bab 11.

</details>

<details>
<summary>D. Konversi dari Polar ke Kartesius dengan Sinus dan Kosinus</summary>

**Brief:** Tujuan: pembaca dapat mengubah bentuk polar menjadi kartesius memakai sinus dan kosinus sudutnya. Cakupan: rumus a = |z| cos θ dan b = |z| sin θ, contoh penuh mengonversi 10 ∠ −30° menjadi 8,66 − j5, penanganan sudut negatif dan sudut lebih dari 90 derajat, penjagaan tanda komponen melalui kuadran sudut, dan latihan enam konversi dengan pemeriksaan balik ke polar. Kedalaman: enam contoh konversi lengkap dengan pemeriksaan balik memakai subbab A sampai C. Notasi: hasil dalam bentuk a + jb baku; cos dan sin dihitung pada mode derajat yang dinyatakan eksplisit. Asumsi dan batas: pemeriksaan balik wajib karena galat mode sudut kalkulator adalah sumber kesalahan terbesar; angka hasil dibulatkan dua desimal. Kesalahan umum: kalkulator dalam mode radian padahal sudut derajat sehingga komponen meleset jauh. Keterkaitan: menutup rantai konversi dua arah dan menjadi prosedur baku membaca hasil perkalian polar ke kartesius pada Bab 6 serta analisis Buku 4.

</details>

<details>
<summary>E. Konversi Sudut dalam Derajat dan Radian secara Konsisten</summary>

**Brief:** Tujuan: pembaca dapat melakukan seluruh konversi dalam derajat maupun radian dan berpindah di tengah perhitungan tanpa cacat. Cakupan: konversi sudut polar ke radian dan sebaliknya, pelaksanaan konversi polar-kartesius pada kedua satuan, penegasan bahwa hasil a dan b tidak bergantung satuan sudut asal kalkulator disetel benar, contoh pasangan perhitungan identik dalam dua satuan, dan kebiasaan menuliskan mode sudut pada lembar kerja. Kedalaman: satu contoh konversi dikerjakan dua kali dalam dua satuan dan dibandingkan hasilnya sampai ketelitian yang dinyatakan. Notasi: faktor π radian = 180 derajat; sudut radian ditulis dengan π bila tepat seperti π/6. Asumsi dan batas: kedua satuan sah; pencampuran dalam satu ungkapan trigonometri dilarang dan pemeriksaannya melalui kesamaan hasil dua jalur. Kesalahan umum: mengonversi sudut tetapi lupa menyetel mode kalkulator sehingga hasil tetap salah. Keterkaitan: menyambung Buku 1 Bab 6 subbab E dan menjadi disiplin sudut pada transformasi fasor Bab 11 serta perhitungan impedansi Buku 3 Bab 5.

</details>

<details>
<summary>F. Latihan Konversi dengan Angka Nyata dan Pemeriksaan Hasil</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan paket latihan konversi yang meniru besaran nyata rangkaian AC dan memeriksa hasilnya secara mandiri. Cakupan: sepuluh latihan konversi dua arah memakai angka yang meniru nilai teknik seperti 220 ∠ 0, 311 ∠ 90°, 12,5 − j21,7, dan 0,4 + j0,9; prosedur pemeriksaan mandiri melalui konversi balik dan sketsa kuadran; pencatatan ketelitian dan pembulatan yang konsisten; serta penyusunan ringkasan kesalahan pribadi dari hasil latihan. Kedalaman: paket latihan lengkap dengan kunci dan prosedur pemeriksaan silang dua arah. Notasi: angka latihan disiapkan bersatuan volt, ampere, atau ohm sebagai jembatan ke Bab 10; satuan ditulis pada setiap hasil. Asumsi dan batas: latihan mengandaikan penguasaan subbab A sampai E; hasil yang meleset ditelusuri ke subbab penyebabnya, bukan dihafal ulang. Kesalahan umum: memeriksa dengan jalur yang sama sehingga galat sistematis tidak terdeteksi. Keterkaitan: memantapkan Bab 4 dan menjadi prasyarat hitung Bab 5, Bab 6, dan transformasi fasor Bab 11; angka latihannya dipakai ulang pada Bab 16.

</details>

</details>

<details>
<summary><strong>Bab 5: Penjumlahan dan Pengurangan Bilangan Kompleks</strong></summary>

**Fokus bab:** Menetapkan operasi penjumlahan dan pengurangan kompleks beserta tafsiran vektornya sebagai dasar penggabungan fasor.

**Capaian bab:** Pembaca mampu menjumlah dan mengurang bilangan kompleks pada bentuk kartesius, menafsirkannya secara geometris, dan menggabungkan dua fasor tegangan.

**Batas bab:** Penjumlahan hanya pada kartesius; perkalian dan pembagian polar milik Bab 6; makna listrik penggabungan fasor ditegaskan di Bab 13.

<details>
<summary>A. Penjumlahan Komponen demi Komponen pada Bentuk Kartesius</summary>

**Brief:** Tujuan: pembaca dapat menjumlahkan bilangan kompleks dengan menjumlahkan bagian real dan imajiner secara terpisah. Cakupan: aturan (a₁ + jb₁) + (a₂ + jb₂) = (a₁ + a₂) + j(b₁ + b₂), contoh penjumlahan tiga bilangan sekaligus, penegasan bahwa bentuk polar harus dikonversi dulu sebelum dijumlahkan, latihan enam penjumlahan dengan angka positif dan negatif campuran, dan pemeriksaan hasil dengan jalur grafis sekilas. Kedalaman: latihan prosedural enam butir lengkap dengan bentuk akhir kartesius baku. Notasi: indeks 1 dan 2 membedakan operand; hasil selalu dirapikan ke a + jb. Asumsi dan batas: penjumlahan lebih dari dua bilangan bersifat asosiatif sehingga urutannya bebas; pada fasor, seluruh operand wajib berfrekuensi sama seperti ditegaskan Bab 13. Kesalahan umum: menjumlahkan modulus dan sudut secara langsung pada bentuk polar. Keterkaitan: menyambung konversi Bab 4 subbab D dan menjadi operasi inti penggabungan fasor Bab 13 serta analisis node Buku 4 Bab 3.

</details>

<details>
<summary>B. Interpretasi Geometris Penjumlahan sebagai Penjumlahan Vektor</summary>

**Brief:** Tujuan: pembaca dapat menafsirkan penjumlahan kompleks sebagai penyambungan vektor pada bidang dan memakainya untuk memeriksa hasil. Cakupan: metode segitiga dan jajar genjang penjumlahan vektor, contoh menggambar penjumlahan dua bilangan dari Bab 5 subbab A secara grafis, penafsiran pengurangan sebagai penjumlahan vektor lawan, pemakaian sketsa sebagai alat deteksi salah tanda, dan satu latihan menggambar resultan tiga vektor. Kedalaman: dua contoh gambar lengkap dengan pembacaan koordinat hasil dan pembandingannya terhadap hasil aljabar. Notasi: vektor digambar pada sumbu Re dan Im; resultan ditandai berbeda dari operand. Asumsi dan batas: ketelitian gambar terbatas sehingga verifikasi final tetap aljabar; gambar berfungsi sebagai pemeriksaan kewajaran. Kesalahan umum: menggambar vektor kedua dari titik asal, bukan dari ujung vektor pertama. Keterkaitan: menyambung Bab 3 subbab B dan menjadi dasar visual penggabungan fasor pada diagram Bab 12 subbab D.

</details>

<details>
<summary>C. Pengurangan sebagai Penjumlahan dengan Lawan Bilangan</summary>

**Brief:** Tujuan: pembaca dapat melakukan pengurangan kompleks secara benar melalui konsep lawan bilangan. Cakupan: definisi −z = −a − jb sebagai lawan penjumlahan, prosedur z₁ − z₂ = z₁ + (−z₂), contoh pengurangan yang menghasilkan perpindahan kuadran, tafsiran selisih sebagai vektor dari ujung z₂ ke ujung z₁, dan latihan enam pengurangan termasuk kasus selisih nol. Kedalaman: latihan prosedural enam butir dengan dua di antaranya diperiksa grafis. Notasi: tanda minus operand ditulis eksplisit sebelum penjumlahan; hasil dirapikan ke bentuk baku. Asumsi dan batas: pengurangan fasor nantinya mewakili selisih tegangan dua titik yang maknanya dipakai pada hukum Kirchhoff tegangan Buku 4 Bab 1. Kesalahan umum: hanya menegatifkan bagian real atau bagian imajiner saja. Keterkaitan: melengkapi subbab A dan B; operasi selisih ini menjadi tulang punggung persamaan node Buku 4 Bab 3 subbab C.

</details>

<details>
<summary>D. Alasan Bentuk Polar Tidak Praktis untuk Penjumlahan</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa penjumlahan langsung pada bentuk polar tidak berlaku dan memilih bentuk yang tepat per operasi. Cakupan: demonstrasi angka bahwa 5 ∠ 0° ditambah 5 ∠ 90° bukan 10 ∠ 45°, penjelasan geometris melalui vektor, prosedur baku konversi ke kartesius sebelum menjumlah lalu kembali ke polar bila diperlukan, serta penyusunan aturan pilih bentuk sebagai senarai bernomor: polar untuk kali-bagi, kartesius untuk tambah-kurang. Kedalaman: satu demonstrasi lengkap dengan perhitungan kedua jalur dan perbandingan hasilnya. Notasi: bentuk polar dan kartesius ditulis berdampingan pada demonstrasi; satuan belum dipakai. Asumsi dan batas: aturan pilih bentuk bersifat praktis dan menghemat galat; kasus khusus penjumlahan sefasa atau berlawanan fasa dapat dikerjakan langsung pada polar dan disebut sebagai pengecualian. Kesalahan umum: menjumlah sudut dan modulus secara terpisah lalu percaya hasilnya. Keterkaitan: menyiapkan pembagian kerja operasi dengan Bab 6 dan dirangkum menjadi kebiasaan kerja pada Bab 16 serta seluruh perhitungan Buku 3 dan Buku 4.

</details>

<details>
<summary>E. Contoh Menggabungkan Dua Fasor Tegangan melalui Penjumlahan Kompleks</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan masalah penggabungan dua tegangan sinusoidal berfrekuensi sama memakai penjumlahan kompleks sebagai pratinjau fasor. Cakupan: kasus dua sumber seri v₁(t) = 10 sin(ωt) volt dan v₂(t) = 10 sin(ωt + 90°) volt, penulisan masing-masing sebagai bilangan kompleks 10 + j0 dan 0 + j10 secara pratinjau, penjumlahan menjadi 10 + j10, konversi ke polar 14,14 ∠ 45°, penulisan hasil waktu v(t) = 14,14 sin(ωt + 45°) volt, dan pembandingan dengan jalur trigonometri Bab 1 subbab A. Kedalaman: satu contoh penuh dua jalur yang menghasilkan jawaban identik sebagai bukti keunggulan metode. Notasi: tegangan dalam volt, sudut dalam derajat, ω dalam rad/s yang nilainya tidak memengaruhi hasil karena sama; satuan hasil dinyatakan eksplisit. Asumsi dan batas: kedua gelombang berfrekuensi sama dan rangkaian dianggap tunak; contoh memakai puncak, sedangkan konvensi efektif ditetapkan Bab 10 subbab D. Kesalahan umum: menjumlahkan amplitudo 10 + 10 = 20 tanpa memperhitungkan fasa. Keterkaitan: menjadi pratinjau konkret transformasi Bab 11, pembanding motivasinya adalah Bab 1 subbab A, dan kasusnya diulang sistematis pada Bab 13 subbab E.

</details>

</details>
<details>
<summary><strong>Bab 6: Perkalian dan Pembagian Bilangan Kompleks</strong></summary>

**Fokus bab:** Menetapkan operasi perkalian dan pembagian pada kedua bentuk beserta tafsiran geometrisnya sebagai penskalaan dan rotasi.

**Capaian bab:** Pembaca mampu mengali dan membagi bilangan kompleks pada bentuk kartesius maupun polar dan menafsirkan efek geometris tiap operasi.

**Batas bab:** Operasi bilangan murni; penerapan pada impedansi dan daya kompleks milik Buku 3 dan Buku 5; konjugat sebagai alat pembagian diperkenalkan di sini dan didalami Bab 7.

<details>
<summary>A. Perkalian Bentuk Kartesius dengan Distribusi dan Aturan j² = −1</summary>

**Brief:** Tujuan: pembaca dapat mengalikan dua bilangan kompleks bentuk kartesius secara aljabar yang tertib. Cakupan: distribusi suku demi suku (a₁ + jb₁)(a₂ + jb₂), pengelompokan suku real dan imajiner dengan mengganti j² menjadi −1, rumus hasil (a₁a₂ − b₁b₂) + j(a₁b₂ + a₂b₁), contoh perkalian (3 + j4)(1 − j2) = 11 − j2, dan latihan lima perkalian dengan pemeriksaan melalui jalur polar. Kedalaman: satu contoh dijabarkan penuh lalu lima latihan prosedural dengan kunci. Notasi: seluruh hasil dalam bentuk a + jb baku; angka tanpa satuan pada bab ini. Asumsi dan batas: hasil perkalian kartesius wajib bisa diverifikasi melalui jalur polar Bab 6 subbab B; selisih hanya boleh dari pembulatan. Kesalahan umum: lupa mengganti j² dengan −1 sehingga tanda suku real salah. Keterkaitan: menyambung aturan pangkat j Bab 2 subbab B dan menjadi operasi pembentuk impedansi seri-paralel Buku 3 Bab 7 dan Bab 8.

</details>

<details>
<summary>B. Perkalian Bentuk Polar: Modulus Dikalikan dan Sudut Dijumlahkan</summary>

**Brief:** Tujuan: pembaca dapat mengalikan bilangan kompleks bentuk polar dengan mengalikan modulus dan menjumlahkan sudutnya. Cakupan: aturan |z₁z₂| = |z₁||z₂| dan sudut hasil θ₁ + θ₂, contoh 5 ∠ 30° dikali 2 ∠ 15° menjadi 10 ∠ 45°, tafsiran sebagai peregangan sepanjang faktor |z₂| diikuti rotasi sebesar θ₂, penanganan sudut hasil yang keluar dari rentang nilai utama dengan pelipatan 360 derajat, dan latihan lima perkalian polar. Kedalaman: lima latihan lengkap dengan pelipatan sudut dan pemeriksaan satu butir melalui jalur kartesius. Notasi: modulus dan sudut hasil ditulis dalam bentuk polar baku; satuan sudut derajat dinyatakan eksplisit. Asumsi dan batas: aturan ini alasan utama bentuk polar disukai untuk perkalian; kebalikannya berlaku untuk penjumlahan seperti ditetapkan Bab 5 subbab D. Kesalahan umum: mengalikan sudut alih-alih menjumlahkannya. Keterkaitan: menjadi mesin hitung diagram fasor Bab 12, perkalian jω pada Bab 14, dan perhitungan tegangan fasorial V = Z I pada Buku 3 Bab 1 dan seluruh Buku 4.

</details>

<details>
<summary>C. Pembagian Bentuk Kartesius dengan Mengalikan Konjugat Penyebut</summary>

**Brief:** Tujuan: pembaca dapat membagi bilangan kompleks bentuk kartesius dengan merasionalkan penyebut melalui konjugat. Cakupan: prosedur mengalikan pembilang dan penyebut dengan konjugat penyebut, penyebut berubah menjadi a² + b² yang riil, contoh (3 + j4)/(1 − j2) dikerjakan penuh menjadi (−5 + j10)/5 = −1 + j2, pratinjau sifat konjugat yang didalami Bab 7, dan latihan lima pembagian. Kedalaman: satu contoh dijabarkan penuh dan lima latihan dengan kunci serta pemeriksaan satu butir lewat jalur polar. Notasi: hasil akhir bentuk a + jb baku; penyebut riil setelah rasionalisasi ditulis eksplisit. Asumsi dan batas: penyebut tidak boleh nol kompleks; kasus penyebut mendekati nol disebut sebagai kondisi tak stabil numerik. Kesalahan umum: hanya mengalikan penyebut dengan konjugat tanpa mengalikan pembilang. Keterkaitan: memakai konjugat Bab 7 subbab D dan menjadi operasi inti admitansi Y = 1/Z pada Buku 3 Bab 6 serta pembagi tegangan fasorial Buku 3 Bab 10.

</details>

<details>
<summary>D. Pembagian Bentuk Polar: Modulus Dibagi dan Sudut Dikurangkan</summary>

**Brief:** Tujuan: pembaca dapat membagi bilangan kompleks bentuk polar dengan membagi modulus dan mengurangkan sudutnya. Cakupan: aturan modulus hasil |z₁|/|z₂| dan sudut hasil θ₁ − θ₂, contoh 10 ∠ 45° dibagi 5 ∠ 30° menjadi 2 ∠ 15°, tafsiran geometris sebagai pengerutan dan rotasi balik, penanganan sudut negatif hasil, dan latihan lima pembagian polar dengan pemeriksaan silang satu butir melalui kartesius. Kedalaman: lima latihan lengkap dengan tafsiran geometris pada dua di antaranya. Notasi: bentuk polar baku dengan sudut derajat eksplisit; pelipatan sudut ke rentang utama bila diperlukan. Asumsi dan batas: penyebut tidak nol; pembagian polar adalah jalur tercepat sehingga menjadi pilihan default ketika data sudah polar. Kesalahan umum: menjumlahkan sudut alih-alih mengurangkannya atau terbalik menempatkan operand. Keterkaitan: menjadi pasangan subbab B dan dipakai langsung pada pembagian fasor arus I = V/Z di Buku 3 Bab 1 serta fungsi alih H(jω) pada Buku 8 Bab 2.

</details>

<details>
<summary>E. Makna Geometris Perkalian sebagai Penskalaan dan Rotasi</summary>

**Brief:** Tujuan: pembaca dapat menafsirkan setiap perkalian kompleks sebagai kombinasi penskalaan panjang dan rotasi sudut pada bidang. Cakupan: dekomposisi efek perkalian menjadi peregangan sebesar modulus pengali dan rotasi sebesar sudut pengali, contoh khusus perkalian dengan 2 ∠ 90° sebagai penggandaan disertai rotasi seperempat putaran, visualisasi berantai tiga perkalian berturut-turut, kaitan dengan perkalian j sebagai rotasi murni yang didalami Bab 9, dan pemakaian tafsiran ini untuk menduga hasil sebelum menghitung. Kedalaman: penjelasan visual dengan tiga contoh berantai yang digambar dan dikonfirmasi angka. Notasi: modulus sebagai faktor skala tak bersatuan, sudut sebagai rotasi dalam derajat; arah rotasi positif berlawanan jarum jam dinyatakan tegas. Asumsi dan batas: tafsiran geometris berlaku umum untuk semua bilangan kompleks; pada konteks fasor, rotasi bermakna pergeseran fasa yang ditetapkan Bab 9 subbab D. Kesalahan umum: mengira perkalian selalu memperbesar panjang padahal modulus pengali di bawah satu justru memperkecil. Keterkaitan: menyiapkan Bab 9 tentang rotasi dan menjadi intuisi kunci memahami jω pada turunan fasor Bab 14 serta pergeseran fasa impedansi Buku 3 Bab 2 sampai Bab 4.

</details>

<details>
<summary>F. Latihan Perkalian dan Pembagian Fasor dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan paket latihan operasi kali-bagi pada angka yang meniru besaran listrik nyata. Cakupan: sepuluh latihan campuran seperti (220 ∠ 0°)(0,05 ∠ −30°), (12 + j16)/(3 − j4), dan (j314 × 0,002)(1 − j1); pengerjaan dengan pemilihan bentuk yang tepat per operasi sesuai aturan Bab 5 subbab D; pemeriksaan mandiri dua jalur pada tiga butir terpilih; serta pencatatan hasil dalam bentuk polar dan kartesius sekaligus. Kedalaman: paket latihan lengkap dengan kunci, tiga di antaranya diperiksa silang dua jalur. Notasi: angka disiapkan bersatuan volt, ampere, dan ohm sebagai jembatan ke fasor Bab 10; satuan hasil dinyatakan pada setiap butir. Asumsi dan batas: latihan mengandaikan penguasaan Bab 4 sampai Bab 6; kesalahan yang tersisa ditelusuri ke subbab penyebabnya. Kesalahan umum: memilih bentuk yang salah untuk operasinya sehingga perhitungan panjang dan rawan galat. Keterkaitan: memantapkan Bab 6 dan menjadi prasyarat langsung transformasi fasor Bab 11 serta seluruh hitungan impedansi Buku 3.

</details>

</details>

<details>
<summary><strong>Bab 7: Konjugat Kompleks dan Sifat-Sifatnya</strong></summary>

**Fokus bab:** Menetapkan konjugat kompleks beserta sifat-sifat yang membuatnya alat kerja penting pada pembagian dan daya.

**Capaian bab:** Pembaca mampu membentuk konjugat, memakai sifat z z* = |z|², dan menjelaskan peran konjugat pada rasionalisasi serta pratinjau daya kompleks.

**Batas bab:** Konjugat sebagai alat aljabar; penerapan penuh pada daya kompleks S = V I* milik Buku 5 Bab 11 dan beban konjugat milik Buku 4 Bab 12.

<details>
<summary>A. Definisi Konjugat sebagai Pembalikan Tanda Bagian Imajiner</summary>

**Brief:** Tujuan: pembaca dapat membentuk konjugat bilangan kompleks pada kedua bentuknya. Cakupan: definisi z* = a − jb untuk z = a + jb, konjugat pada bentuk polar sebagai modulus sama dengan sudut dinegasikan, contoh konjugat lima bilangan dari empat kuadran, letak z dan z* yang cermin terhadap sumbu real, dan notasi bintang yang dipakai konsisten seri ini. Kedalaman: latihan membentuk konjugat delapan bilangan dengan sketsa cermin dua di antaranya. Notasi: z* sebagai lambang konjugat; pada polar ditulis |z| ∠ −θ; satuan mengikuti bilangan asalnya ketika diterapkan pada fasor. Asumsi dan batas: konjugat bilangan real murni adalah dirinya sendiri; sifat ini dipakai pada pemeriksaan hasil di tahap lanjut. Kesalahan umum: menegatifkan bagian real juga atau menuliskan konjugat sebagai −z. Keterkaitan: menyambung Bab 2 subbab C dan menjadi alat subbab B sampai D; notasi bintang ini kelak dibaca sebagai konjugat arus pada daya kompleks Buku 5 Bab 11.

</details>

<details>
<summary>B. Hasil Kali Bilangan dengan Konjugatnya Sama dengan Kuadrat Modulus</summary>

**Brief:** Tujuan: pembaca dapat menunjukkan dan memakai sifat z z* = |z|² sebagai jembatan antara bentuk kartesius dan besaran. Cakupan: penurunan singkat (a + jb)(a − jb) = a² + b², kesamaan hasil dengan kuadrat modulus Bab 3 subbab C, contoh numerik tiga bilangan, pemakaian sifat untuk menghitung kuadrat panjang tanpa akar, dan pratinjau pemakaiannya pada daya nyata sebagai V I* yang hasilnya terkait daya aktif. Kedalaman: penurunan satu baris diikuti tiga contoh dan satu latihan pemeriksaan. Notasi: |z|² dalam kuadrat satuan asal; hasil kali selalu riil tak negatif yang menjadi ciri pemeriksaan. Asumsi dan batas: sifat berlaku umum tanpa pengecualian; pada fasor bersatuan, z z* bersatuan kuadrat misalnya volt kuadrat yang maknanya muncul di Buku 5. Kesalahan umum: mengharapkan hasil imajiner padahal sifat ini justru penghasil bilangan riil. Keterkaitan: menjadi dasar rasionalisasi subbab D dan pratinjau daya kompleks Buku 5 Bab 11 subbab A serta syarat beban konjugat Buku 4 Bab 12 subbab B.

</details>

<details>
<summary>C. Jumlah dan Selisih Bilangan Kompleks dengan Konjugatnya</summary>

**Brief:** Tujuan: pembaca dapat memakai sifat jumlah dan selisih z dengan z* untuk mengekstrak bagian real dan imajiner. Cakupan: penurunan z + z* = 2a sebagai pengganda bagian real, penurunan z − z* = j2b sebagai pengganda bagian imajiner, contoh pemakaian mengekstrak komponen tanpa operator Re dan Im, kaitan dengan pemisahan komponen sefasa dan kuadratur pada gelombang, dan latihan empat butir. Kedalaman: dua penurunan singkat diikuti empat latihan ekstraksi. Notasi: a = (z + z*)/2 dan b = (z − z*)/(2j) dinyatakan sebagai rumus ekstraksi; j di penyebut dirasionalkan sesuai Bab 6 subbab C. Asumsi dan batas: sifat-sifat ini identitas aljabar murni yang berlaku selalu; pemakaiannya pada pemisahan komponen fasor menjadi alat bantu pemeriksaan. Kesalahan umum: lupa membagi dua sehingga hasil ekstraksi menjadi ganda. Keterkaitan: melengkapi subbab B, menjadi alat pemeriksaan komponen daya aktif dan reaktif pada Buku 5 Bab 11 subbab B, dan menyambung operator Re serta Im Bab 2 subbab D.

</details>

<details>
<summary>D. Peran Konjugat dalam Merasionalkan Pembagian Kompleks</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dan menerapkan peran konjugat sebagai perasional penyebut secara sadar, bukan hafalan. Cakupan: alasan mengalikan dengan z*/z* tidak mengubah nilai karena hasilnya satu, perubahan penyebut menjadi riil melalui sifat subbab B, prosedur lengkap pembagian kartesius sebagai pengulangan terstruktur dari Bab 6 subbab C, contoh pembagian fasor yang akan sering muncul seperti V/Z dengan Z = 3 + j4, dan latihan empat pembagian dengan penyebut kompleks. Kedalaman: satu contoh penuh konteks listrik dilanjutkan empat latihan. Notasi: tegangan dalam volt dan impedansi dalam ohm pada contoh; hasil arus dalam ampere dengan kedua bentuk polar dan kartesius. Asumsi dan batas: contoh listrik bersifat pratinjau karena impedansi baru didefinisikan Buku 3; angka dipilih agar prosedur terlihat jelas. Kesalahan umum: mengalikan konjugat hanya pada penyebut sehingga nilai pecahan berubah. Keterkaitan: mengukuhkan Bab 6 subbab C dan menjadi prosedur baku menghitung arus fasor pada Buku 3 Bab 1 serta admitansi Buku 3 Bab 6.

</details>

<details>
<summary>E. Kaitan Konjugat dengan Daya Kompleks (rujukan Buku 5 Bab 11)</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan secara konseptual mengapa daya kompleks didefinisikan dengan konjugat arus, sebagai motivasi lanjut mempelajari konjugat. Cakupan: pratinjau definisi S = V I* dengan V dan I fasor efektif, alasan pemilihan konjugat agar sudut S menjadi selisih sudut tegangan dan arus yaitu sudut daya, hasil bagian real sebagai daya aktif dan imajiner sebagai daya reaktif tanpa penurunan penuh, dan penegasan bahwa pembahasan lengkapnya milik Buku 5. Kedalaman: motivasi konseptual satu sampai dua contoh angka sederhana; penurunan dan penerapan penuh ditunda ke Buku 5 Bab 11. Notasi: S dalam volt-ampere, V dalam volt efektif, I dalam ampere efektif; bintang pada I dibaca konjugat sesuai subbab A. Asumsi dan batas: pratinjau dibatasi agar tidak mendahului definisi fasor efektif Bab 10 subbab D; pembaca dirujuk tidak menghitung daya dulu sebelum Buku 5. Kesalahan umum: memakai I tanpa konjugat sehingga sudut daya berubah tanda dan jenis beban terbaca terbalik. Keterkaitan: menjadi motivator penguasaan Bab 7 dan rujukan baliknya adalah Buku 5 Bab 11 subbab A dan C serta syarat beban konjugat Buku 4 Bab 12.

</details>

</details>

<details>
<summary><strong>Bab 8: Identitas Euler dan Bentuk Eksponensial</strong></summary>

**Fokus bab:** Menetapkan identitas Euler dan bentuk eksponensial sebagai tulisan paling ringkas untuk rotasi dan fasor.

**Capaian bab:** Pembaca mampu menyatakan dan memverifikasi numerik identitas Euler, menulis bilangan kompleks dalam bentuk eksponensial, dan menjelaskan kesetaraan ketiga bentuk.

**Batas bab:** Identitas diterima dan diverifikasi numerik, tidak diturunkan dari deret; bentuk eksponensial menjadi notasi antara menuju definisi fasor Bab 10.

<details>
<summary>A. Pernyataan Identitas Euler dan Makna Setiap Simbolnya</summary>

**Brief:** Tujuan: pembaca dapat menuliskan identitas Euler dengan benar dan menjelaskan makna setiap simbolnya. Cakupan: pernyataan e^(jθ) = cos θ + j sin θ, definisi e sebagai basis logaritma natural sekitar 2,718, θ sebagai sudut riil dalam radian, ruas kanan sebagai titik pada lingkaran satuan, tafsiran bahwa e^(jθ) adalah operator rotasi sebesar θ; dan kedudukan identitas ini sebagai jembatan aljabar dan trigonometri. Kedalaman: pernyataan dan penjelasan simbol per simbol; penurunan dari deret tidak dilakukan dan dirujuk ke literatur matematika. Notasi: eksponen ditulis sebagai e pangkat jθ; θ dalam radian wajib karena bentuk ini; konversi derajat dinyatakan bila data awal derajat. Asumsi dan batas: identitas berlaku untuk semua θ riil; pemakaiannya pada eksponen kompleks umum tidak diperlukan seri ini. Kesalahan umum: memasukkan θ derajat langsung ke eksponen tanpa konversi radian. Keterkaitan: menjadi dasar bentuk eksponensial subbab C dan definisi fasor Bab 10 serta operasi rotasi Bab 9.

</details>

<details>
<summary>B. Verifikasi Numerik Identitas Euler pada Beberapa Sudut Istimewa</summary>

**Brief:** Tujuan: pembaca dapat meyakini kebenaran identitas Euler melalui verifikasi numerik pada sudut-sudut istimewa. Cakupan: pengujian pada θ = 0, π/6, π/4, π/3, π/2, dan π dengan menghitung kedua ruas memakai kalkulator, penyajian hasil sebagai senarai bernomor karena tabel dilarang, pembahasan ketelitian dan pembulatan, dan latihan verifikasi mandiri pada dua sudut pilihan pembaca. Kedalaman: enam verifikasi penuh dua ruas dengan angka empat desimal dan satu latihan mandiri. Notasi: sudut dalam radian dan derajat ditulis berdampingan; hasil ruas riil dan imajiner dibandingkan eksplisit. Asumsi dan batas: verifikasi numerik membuktikan konsisten, bukan membuktikan matematis; batas ini dinyatakan jujur kepada pembaca. Kesalahan umum: mode derajat pada kalkulator saat menghitung e^(jθ) dengan θ radian sehingga kedua ruas tampak tidak cocok. Keterkaitan: menguatkan subbab A, menjadi bekal kepercayaan untuk Bab 9 dan Bab 10, serta melengkapi verifikasi sudut Bab 4 subbab E.

</details>

<details>
<summary>C. Bentuk Eksponensial Bilangan Kompleks dan Cara Membacanya</summary>

**Brief:** Tujuan: pembaca dapat menulis dan membaca bilangan kompleks dalam bentuk eksponensial z = |z| e^(jθ). Cakupan: penyusunan bentuk eksponensial dari modulus dan argumen, pembacaan sebagai panjang dikali operator rotasi, contoh menulis lima bilangan dari bentuk polar Bab 3, kesetaraan |z| ∠ θ dengan |z| e^(jθ), dan konteks pemakaiannya yang paling berguna pada perkalian, pembagian, dan turunan. Kedalaman: latihan menulis lima bilangan dan satu contoh perkalian melalui penambahan eksponen. Notasi: e^(jθ) dengan θ radian; bila sudut derajat dipakai, konversinya dinyatakan pada baris yang sama. Asumsi dan batas: bentuk eksponensial jarang dipakai di laporan praktik lapangan yang menyukai polar; kedudukannya sebagai notasi antara menuju fasor dinyatakan. Kesalahan umum: menuliskan sudut derajat pada eksponen sehingga nilai numeriknya salah besar. Keterkaitan: menyambung subbab A dan menjadi bahasa rotasi Bab 9 serta notasi pembanding pada definisi fasor Bab 10 subbab B.

</details>

<details>
<summary>D. Kasus Khusus Identitas Euler pada Sudut π dan Maknanya</summary>

**Brief:** Tujuan: pembaca dapat menurunkan dan menafsirkan kasus-kasus khusus identitas Euler yang menjadi titik orientasi bidang kompleks. Cakupan: penurunan e^(jπ) = −1 dan e^(jπ/2) = j serta e^(−jπ/2) = −j dari identitas umum, tafsiran setiap kasus sebagai rotasi setengah putaran dan seperempat putaran, pemakaian kasus j dan −j untuk memeriksa perkalian dengan satuan imajiner, dan latihan menulis empat titik orientasi lain termasuk −1 dan 1 sebagai rotasi. Kedalaman: penurunan substitusi langsung empat kasus dengan tafsiran rotasi masing-masing. Notasi: sudut π, π/2, dan −π/2 dalam radian; hasilnya bilangan khusus j, −j, −1, dan 1 tanpa bagian imajiner atau real. Asumsi dan batas: kasus khusus ini menjadi jangkar pemeriksaan cepat setiap perhitungan rotasi; penyimpangan hasil dari titik orientasi menandakan galat. Kesalahan umum: menganggap e^(jπ) = 1 karena lupa tanda negatif dari cos π. Keterkaitan: menyambung siklus pangkat j Bab 2 subbab B, rotasi Bab 9 subbab B dan C, serta pemeriksaan cepat pada seluruh perhitungan fasor berikutnya.

</details>

<details>
<summary>E. Kesetaraan Bentuk Kartesius, Polar, dan Eksponensial</summary>

**Brief:** Tujuan: pembaca dapat berpindah bebas antar ketiga bentuk penulisan bilangan kompleks dan memilih bentuk terpraktis per keperluan. Cakupan: pemetaan satu bilangan contoh ke tiga bentuknya secara berdampingan sebagai senarai, ringkasan keunggulan tiap bentuk berupa kartesius untuk tambah-kurang, polar dan eksponensial untuk kali-bagi-pangkat, prosedur pemilihan bentuk sebelum memulai perhitungan, dan latihan menyajikan lima bilangan dalam tiga bentuk sekaligus. Kedalaman: latihan penyajian lima bilangan tiga bentuk dengan pemeriksaan konsistensi modulus dan kuadran. Notasi: a + jb setara |z| ∠ θ setara |z| e^(jθ); satuan sudut radian pada eksponensial dan derajat pada polar dinyatakan berdampingan. Asumsi dan batas: ketiga bentuk menyatakan objek yang sama sehingga hasil akhir boleh disajikan dalam bentuk yang diminta soal; konsistensi dalam satu dokumen wajib. Kesalahan umum: mencampur bentuk di tengah satu perhitungan tanpa konversi. Keterkaitan: merangkum Bab 3, Bab 4, dan Bab 8 menjadi satu keterampilan utuh yang dipakai pada transformasi fasor Bab 11 dan seluruh buku analisis berikutnya.

</details>

</details>

<details>
<summary><strong>Bab 9: Rotasi dalam Bidang Kompleks</strong></summary>

**Fokus bab:** Menetapkan perkalian kompleks sebagai rotasi dan menghubungkan rotasi fasor dengan gelombang sinus yang teramati.

**Capaian bab:** Pembaca mampu menjelaskan efek rotasi perkalian dengan e^(jθ), j, dan −1, serta memvisualisasikan proyeksi fasor berputar menjadi gelombang sinus.

**Batas bab:** Rotasi sebagai geometri bidang kompleks; penerapannya sebagai pergeseran fasa sinyal ditegaskan Bab 10 dan Buku 3.

<details>
<summary>A. Perkalian dengan Faktor Eksponensial sebagai Rotasi Berlawanan Arah Jarum Jam</summary>

**Brief:** Tujuan: pembaca dapat menunjukkan bahwa mengalikan bilangan kompleks dengan e^(jθ) memutarnya berlawanan arah jarum jam sebesar θ tanpa mengubah panjangnya. Cakupan: argumen panjang bahwa |e^(jθ)| = 1 sehingga modulus tak berubah, argumen sudut hasil yang bertambah θ, contoh memutar 3 + j4 sebesar 30 derajat dan menghitung hasilnya, arah negatif untuk eksponen e^(−jθ), dan latihan tiga rotasi berangka. Kedalaman: tiga contoh rotasi penuh dengan hasil kartesius dan polar serta sketsa satu di antaranya. Notasi: sudut rotasi θ dalam derajat atau radian eksplisit; modulus hasil diperiksa sama dengan modulus asal sebagai verifikasi. Asumsi dan batas: rotasi murni tanpa penskalaan terjadi hanya bila modulus pengali tepat satu; pengali umum menghasilkan rotasi sekaligus skala seperti Bab 6 subbab E. Kesalahan umum: mengira perkalian selalu memutar searah jarum jam tanpa melihat tanda sudut. Keterkaitan: menyambung Bab 8 subbab C dan menjadi mekanisme pergeseran fasa impedansi pada Buku 3 Bab 2 sampai Bab 4 serta jω Bab 14.

</details>

<details>
<summary>B. Perkalian dengan j sebagai Rotasi Sebesar 90 Derajat</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dan memakai perkalian dengan j sebagai operator rotasi seperempat putaran. Cakupan: pembuktian singkat j = e^(jπ/2) sehingga perkalian dengan j menambah sudut 90 derajat, contoh 1 dikali j menjadi j dan j dikali j menjadi −1 sebagai dua rotasi berturut, perkalian dengan −j sebagai rotasi 270 derajat atau −90 derajat, tafsiran pada fasor bahwa mengali j berarti mendahului seperempat siklus, dan latihan empat rotasi j berantai. Kedalaman: empat latihan rotasi berantai dengan hasil diperiksa terhadap titik orientasi Bab 8 subbab D. Notasi: j dan −j sebagai operator rotasi; sudut 90 dan −90 derajat ditulis eksplisit setiap pemunculan. Asumsi dan batas: rotasi j tepat 90 derajat hanya pada bidang kompleks; kaitan fisisnya dengan hubungan tegangan-arus induktor dan kapasitor baru sah setelah definisi fasor Bab 10. Kesalahan umum: menganggap j sekadar akar negatif satu tanpa makna rotasi sehingga tanda hasil sering keliru. Keterkaitan: menyambung Bab 2 subbab B dan menjadi kunci memahami Z = jωL pada Buku 3 Bab 3 serta faktor jω turunan fasor Bab 14 subbab A.

</details>

<details>
<summary>C. Perkalian dengan Negatif Satu sebagai Rotasi 180 Derajat</summary>

**Brief:** Tujuan: pembaca dapat menafsirkan perkalian dengan −1 sebagai rotasi setengah putaran dan memakainya pada pemeriksaan tanda. Cakupan: pembuktian −1 = e^(jπ) dari Bab 8 subbab D, contoh memutar sembarang bilangan dengan −1 dan membandingkan hasilnya dengan konjugat, perbedaan rotasi 180 derajat dan pencerminan konjugat, tafsiran pada gelombang bahwa mengali −1 setara membalik polaritas referensi, dan latihan tiga butir pembanding −z terhadap z*. Kedalaman: tiga latihan perbandingan dengan sketsa cermin dan rotasi pada satu contoh. Notasi: −z dan z* ditulis berdampingan untuk dibandingkan; keduanya sama hanya bila z berada pada sumbu real atau imajiner. Asumsi dan batas: kebalikan polaritas referensi ini sesuai konvensi Buku 1 Bab 12 sehingga makna fisisnya dirujuk ke sana. Kesalahan umum: menyamakan pembalikan tanda dengan konjugasi. Keterkaitan: menyambung konjugat Bab 7 subbab A dan konvensi tanda Buku 1 Bab 12; dipakai lagi pada pembacaan wattmeter bertanda negatif Buku 10 Bab 13 subbab D.

</details>

<details>
<summary>D. Rotasi sebagai Model Pergeseran Fasa Gelombang Sinusoidal</summary>

**Brief:** Tujuan: pembaca dapat menghubungkan rotasi bidang kompleks dengan pergeseran fasa antar gelombang yang dipelajari Buku 1. Cakupan: korespondensi satu-satu antara rotasi sebesar θ dan penambahan fasa θ pada sinusoida berfrekuensi sama, contoh gelombang yang didahului 90 derajat sebagai hasil perkalian j, penegasan bahwa beda fasa tetap karena kedua gelombang berputar dengan laju sama, dan pratinjau bahwa fasor adalah gelombang yang dibekukan saat rotasinya. Kedalaman: penjelasan korespondensi dengan dua contoh gelombang dan sketsa pasangan bidangnya. Notasi: θ rotasi dalam derajat identik dengan beda fasa dalam derajat; ω keduanya sama dan tidak memengaruhi korespondensi. Asumsi dan batas: korespondensi sah hanya untuk frekuensi sama; dua fasor berbeda ω berputar berbeda laju sehingga sudut relatifnya berubah terus dan tidak dapat dijumlahkan seperti ditegaskan Bab 13 dan Buku 4 Bab 9. Kesalahan umum: membayangkan fasor berputar dengan kecepatan berbeda lalu heran jumlahnya tidak tetap. Keterkaitan: menjadi jembatan konseptual ke definisi fasor Bab 10 dan dasar diagram fasor beku Bab 12 serta tafsiran sudut impedansi Buku 3 Bab 12.

</details>

<details>
<summary>E. Visualisasi Proyeksi Fasor Berputar menjadi Gelombang Sinus</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan gambaran fasor berputar yang proyeksinya pada sumbu tegak membentuk gelombang sinus terhadap waktu. Cakupan: gambaran vektor sepanjang Vm berputar dengan laju ω, proyeksi komponen tegak sebagai Vm sin(ωt + φ), kesamaan bayangan gerak ini dengan kumparan generator Buku 1 Bab 3, penjelasan bahwa membekukan gambar pada t = 0 menghasilkan fasor analisis, dan sketsa tiga posisi berturut yang diproyeksikan ke sumbu waktu. Kedalaman: penjelasan visual dengan sketsa tiga posisi dan satu tabel waktu dilarang sehingga posisi disajikan bernomor. Notasi: Vm dalam volt, ω dalam rad/s, sudut (ωt + φ) dalam radian; proyeksi tegak dibaca sebagai nilai sesaat v(t). Asumsi dan batas: visualisasi berlaku untuk sinus murni; gelombang terdistorsi tidak memiliki satu fasor berputar tunggal dan dirujuk ke Buku 11. Kesalahan umum: mengira fasor analisis ikut berputar saat dijumlahkan padahal yang dijumlah adalah keadaan beku t = 0. Keterkaitan: menyatukan Buku 1 Bab 3 dan Bab 4 dengan Bab 10 buku ini; visualisasi ini menjadi dasar diagram fasor Bab 12 subbab A.

</details>

</details>

<details>
<summary><strong>Bab 10: Definisi Fasor dan Motivasi Pemakaiannya</strong></summary>

**Fokus bab:** Menetapkan definisi resmi fasor, konvensi puncaknya, dan keuntungan pemakaiannya sebagai inti seluruh buku.

**Capaian bab:** Pembaca mampu mendefinisikan fasor, memilih konvensi puncak atau efektif secara sadar, dan menjelaskan mengapa persamaan diferensial berubah menjadi aljabar.

**Batas bab:** Definisi dan motivasi; prosedur transformasi langkah demi langkah milik Bab 11; keberlakuan dan batasnya milik Bab 15.

<details>
<summary>A. Keadaan Tunak Sinusoidal sebagai Konteks Berlakunya Fasor</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan pengertian keadaan tunak sinusoidal sebagai satu-satunya konteks tempat fasor sah dipakai. Cakupan: pengertian rangkaian linier yang seluruh sumbernya sinusoidal berfrekuensi sama telah bekerja lama sehingga transien awal telah lenyap, ciri bahwa setiap tegangan dan arus cabang berbentuk sinus berfrekuensi sama dengan amplitudo dan fasa tetap, pembedaan dari kondisi transien penyalaan dan dari kondisi gelombang tak sinus, serta contoh mengenali konteks tunak dari deskripsi soal. Kedalaman: penjelasan konseptual dengan tiga contoh situasi yang diklasifikasi tunak atau bukan. Notasi: istilah keadaan tunak sinusoidal didefinisikan sekali dan dipakai konsisten; frekuensi tunggal ω dalam rad/s. Asumsi dan batas: kelinearan rangkaian mengandaikan elemen R, L, C konstan; elemen nonlinear melanggar syarat dan dibahas sebagai beban nonlinier Buku 11 Bab 1. Kesalahan umum: menerapkan fasor pada soal penyalaan kapasitor yang jelas-jelas transien. Keterkaitan: menjadi syarat pertama daftar periksa Bab 15 subbab E dan prasyarat seluruh analisis Buku 3 dan Buku 4.

</details>

<details>
<summary>B. Definisi Fasor sebagai Bilangan Kompleks Pembawa Amplitudo dan Fasa</summary>

**Brief:** Tujuan: pembaca dapat menyatakan definisi resmi fasor dan menuliskannya dalam notasi baku seri ini. Cakupan: definisi fasor V sebagai bilangan kompleks yang modulusnya menyatakan amplitudo dan argumennya menyatakan fasa awal dari sinusoida v(t) = Vm cos(ωt + φ), penulisan V = Vm ∠ φ atau Vm e^(jφ), penegasan bahwa ω tidak tertulis di dalam fasor tetapi melekat pada konteks rangkaian, perbedaan huruf besar untuk fasor dan kecil untuk fungsi waktu, dan contoh menuliskan fasor dari dua gelombang tegangan dan arus. Kedalaman: definisi formal diikuti tiga contoh penulisan dari fungsi waktu yang diberikan. Notasi: V dan I huruf besar bercetak tegas sebagai fasor; Vm dan φ dari fungsi waktu asal; konvensi kosinus sebagai bentuk acuan ditetapkan dan dipakai seluruh seri. Asumsi dan batas: definisi mengunci bentuk acuan kosinus; gelombang sinus wajib diseragamkan lebih dahulu melalui Bab 2 subbab C Buku 1 dan prosedur Bab 11 subbab B buku ini. Kesalahan umum: menyertakan ω ke dalam lambang fasor atau lupa bahwa fasor bukan fungsi waktu. Keterkaitan: menyambung Bab 1 subbab B dan Bab 9 subbab E; definisi ini menjadi jantung transformasi Bab 11 dan seluruh analisis Buku 3 dan Buku 4.

</details>

<details>
<summary>C. Alasan Frekuensi Tersirat Sama untuk Seluruh Fasor Satu Rangkaian</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa satu frekuensi tunggal boleh dianggap tersirat untuk semua fasor dalam satu analisis. Cakupan: argumen bahwa rangkaian linier dengan sumber berfrekuensi tunggal menghasilkan respons cabang berfrekuensi tunggal yang sama, akibatnya faktor e^(jωt) sama untuk semua besaran dan dapat dicoret dari kedua ruas persamaan, keuntungan pencoretan yang mengubah persamaan diferensial menjadi aljabar, dan peringatan bahwa begitu frekuensi bercampur seluruh argumen gugur. Kedalaman: penjelasan argumen pencoretan faktor bersama dengan satu ilustrasi persamaan sebelum dan sesudah. Notasi: ω tunggal dalam rad/s sebagai konteks tetap; faktor e^(jωt) ditulis eksplisit saat pencoretan dijelaskan. Asumsi dan batas: berlaku selama semua sumber berfrekuensi sama; kasus dua frekuensi menuntut analisis terpisah per frekuensi seperti ditetapkan Buku 4 Bab 9. Kesalahan umum: menjumlahkan fasor dari dua frekuensi berbeda karena keduanya tampak sekadar bilangan kompleks. Keterkaitan: menyambung Bab 9 subbab D dan menjadi dasar sah penjumlahan fasor Bab 13 serta syarat daftar periksa Bab 15 subbab A.

</details>

<details>
<summary>D. Konvensi Fasor Puncak dibandingkan Fasor Nilai Efektif</summary>

**Brief:** Tujuan: pembaca dapat memilih dan menyatakan konvensi fasor puncak atau efektif secara sadar dan konsisten. Cakupan: definisi fasor puncak berm modulus Vm dan fasor efektif berm modulus Vrms = Vm/√2, argumen fasa yang identik pada kedua konvensi, kebiasaan bidang sistem tenaga memakai efektif dan bidang sinyal kadang memakai puncak, pernyataan resmi bahwa seri ini memakai fasor efektif sebagai default kecuali dinyatakan lain, dan contoh menulis satu gelombang dalam kedua konvensi. Kedalaman: satu contoh dwikonvensi lengkap disertai pembahasan kapan hasil perhitungan kedua konvensi berbeda. Notasi: Vrms dalam volt dan Vm dalam volt; faktor √2 dinyatakan eksplisit; pilihan konvensi wajib disebut pada awal setiap penyelesaian soal. Asumsi dan batas: rumus daya Buku 5 disusun untuk fasor efektif sehingga konsistensi konvensi menentukan benar tidaknya angka daya. Kesalahan umum: mencampur konvensi dalam satu perhitungan sehingga daya meleset faktor dua. Keterkaitan: menyambung nilai efektif Buku 1 Bab 7 dan menjadi konvensi baku perhitungan daya Buku 5 Bab 11 serta pengukuran Buku 12.

</details>

<details>
<summary>E. Keuntungan Fasor: Persamaan Diferensial Menjadi Persamaan Aljabar</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan perbandingan langsung penyelesaian masalah yang sama melalui persamaan diferensial dan melalui fasor. Cakupan: contoh rangkaian RL seri sederhana yang persamaan waktunya memuat turunan di/dt, penyelesaian singkat jalur fasor yang menggantinya dengan perkalian jωL, perbandingan jumlah langkah dan potensi galat kedua jalur, pernyataan bahwa seluruh keunggulan analisis AC modern berakar pada perubahan ini, dan pratinjau penurunan sifat turunan pada Bab 14. Kedalaman: satu contoh perbandingan dua jalur pada angka sederhana dengan penyelesaian fasor penuh dan jalur diferensial hanya dipersiapkan bentuknya. Notasi: R dalam ohm, L dalam henry, ω dalam rad/s, jωL dalam ohm sebagai pratinjau impedansi; satuan dinyatakan eksplisit. Asumsi dan batas: contoh memakai angka sederhana agar kontras metode terlihat; penyelesaian lengkap persamaan diferensial tidak dilakukan dan tidak dibutuhkan seri ini. Kesalahan umum: menganggap fasor menyelesaikan masalah yang lebih mudah, padahal masalahnya sama dan fasor hanya memangkas pekerjaannya. Keterkaitan: menjadi klimaks motivasi Bab 1 dan pratinjau Bab 14; diwujudkan penuh sebagai impedansi pada Buku 3 Bab 3 dan analisis Buku 4.

</details>

<details>
<summary>F. Kondisi Ketika Fasor Tidak Boleh Dipakai (rujukan Bab 15)</summary>

**Brief:** Tujuan: pembaca dapat mengenali sejak dini tiga kondisi yang membuat fasor tidak sah dipakai sebelum mempelajari rincianya. Cakupan: ringkasan tiga larangan yaitu sumber tak sinusoidal, rangkaian nonlinear, dan persoalan transien; satu contoh gejala tiap kondisi dari deskripsi soal; pernyataan bahwa mengenali kondisi sama pentingnya dengan menghitung; dan rujukan silang ke pembahasan lengkap Bab 15. Kedalaman: pengenalan tiga kondisi dengan tiga contoh klasifikasi soal singkat. Notasi: tidak ada notasi baru; istilah transien, nonlinear, dan tak sinusoidal didefinisikan satu kalimat masing-masing. Asumsi dan batas: ringkasan sengaja dangkal karena pembahasan utuh ada di Bab 15; pembaca dilarang menyimpulkan kebolehan pemakaian dari ringkasan ini saja. Kesalahan umum: langsung menerapkan fasor karena soal menyebut kata AC tanpa memeriksa bentuk gelombang dan kelinearan. Keterkaitan: menjadi penanda maju ke Bab 15 dan berhubungan dengan superposisi beda frekuensi Buku 4 Bab 9 serta domain Fourier Buku 11 Bab 2.

</details>

</details>

<details>
<summary><strong>Bab 11: Transformasi Domain Waktu ke Domain Fasor dan Sebaliknya</strong></summary>

**Fokus bab:** Melatih prosedur baku transformasi dua arah fungsi waktu dan fasor dengan disiplin bentuk acuan dan satuan.

**Capaian bab:** Pembaca mampu mengubah fungsi waktu menjadi fasor dan sebaliknya secara benar termasuk penyeragaman sinus ke kosinus.

**Batas bab:** Transformasi besaran tunggal; penggabungan beberapa fasor milik Bab 13; penerapan pada elemen rangkaian milik Buku 3.

<details>
<summary>A. Mentransformasi Gelombang Kosinus menjadi Fasor Amplitudo dan Sudut</summary>

**Brief:** Tujuan: pembaca dapat mentransformasi gelombang berbentuk kosinus langsung menjadi fasornya. Cakupan: prosedur membaca Vm dan φ dari v(t) = Vm cos(ωt + φ) lalu menulis V = Vm ∠ φ, tiga contoh transformasi dengan sudut positif, negatif, dan nol, penulisan ω konteks di baris terpisah karena tidak masuk lambang fasor, dan latihan enam transformasi langsung dengan kunci. Kedalaman: enam latihan prosedural lengkap dengan penulisan konteks frekuensi yang benar. Notasi: Vm dalam volt atau besaran asal, φ dalam derajat sebagai penyajian baku, ω dalam rad/s ditulis pada baris konteks; konvensi fasor efektif atau puncak dinyatakan di kepala latihan. Asumsi dan batas: fungsi waktu wajib sudah berbentuk kosinus; bila masih sinus, subbab B berlaku lebih dahulu. Kesalahan umum: memindahkan ω ke dalam sudut fasor atau menulis fasor sebagai fungsi waktu. Keterkaitan: melaksanakan definisi Bab 10 subbab B menjadi prosedur; latihan angkanya dipakai ulang pada workshop Bab 16 subbab A.

</details>

<details>
<summary>B. Menyeragamkan Fungsi Sinus menjadi Kosinus sebelum Transformasi</summary>

**Brief:** Tujuan: pembaca dapat menyeragamkan setiap sinusoida ke bentuk kosinus melalui pergeseran 90 derajat sebelum mentransformasikannya. Cakupan: identitas sin x = cos(x − 90°) dan −sin x = cos(x + 90°), contoh menyeragamkan v(t) = 10 sin(ωt + 30°) menjadi 10 cos(ωt − 60°), penanganan tanda negatif amplitudo dengan membaliknya bersama pergeseran 180 derajat, prosedur tiga langkah seragamkan-transformasi-periksa, dan latihan enam butir campuran sinus dan kosinus. Kedalaman: enam latihan penyeragaman dilanjutkan transformasi fasor dengan kunci dua tahap. Notasi: pergeseran ±90 dan 180 derajat dinyatakan eksplisit pada tiap langkah; hasil akhir fasor dalam bentuk polar. Asumsi dan batas: penyeragaman tidak mengubah gelombang fisisnya, hanya penulisannya; pemeriksaan melalui sketsa cepat dianjurkan pada kasus bertanda negatif. Kesalahan umum: menambah 90 derajat padahal identitas menuntut pengurangan, sehingga fasa salah seperempat siklus. Keterkaitan: memakai identitas Buku 1 Bab 2 subbab C dan Bab 6 subbab F buku ini; menjadi langkah wajib transformasi seluruh contoh seri termasuk Buku 3 dan Buku 4.

</details>

<details>
<summary>C. Transformasi Balik dari Fasor ke Fungsi Waktu</summary>

**Brief:** Tujuan: pembaca dapat mengembalikan fasor hasil analisis menjadi fungsi waktu yang dapat diukur dan digambar. Cakupan: prosedur menulis v(t) = Re{V e^(jωt)} secara eksplisit menjadi Vm cos(ωt + φ), contoh transformasi balik tiga fasor termasuk satu bersudut negatif, penegasan bahwa hasil akhir analisis rangkaian wajib dikembalikan ke domain waktu, penanganan konvensi efektif dengan mengalikan √2 lebih dahulu, dan latihan enam transformasi balik. Kedalaman: enam latihan dengan dua di antaranya dari konvensi fasor efektif sehingga perlu dikali √2. Notasi: Vm dalam volt hasil konversi, ω konteks rangkaian dinyatakan sebelum menulis fungsi, φ derajat; Re{} sebagai operator bagian real Bab 2 subbab D. Asumsi dan batas: transformasi balik mengandaikan ω diketahui dari konteks sumber; tanpa ω fungsi waktu tidak dapat ditulis dan itu dinyatakan sebagai data wajib soal. Kesalahan umum: menuliskan fungsi waktu dari fasor efektif tanpa mengalikan √2 sehingga amplitudo kurang 29 persen. Keterkaitan: menutup siklus transformasi Bab 11 dan menjadi langkah terakhir setiap penyelesaian soal Buku 3, Buku 4, serta workshop Bab 16 subbab C.

</details>

<details>
<summary>D. Konsistensi Frekuensi pada Transformasi Dua Arah</summary>

**Brief:** Tujuan: pembaca dapat menjaga konsistensi frekuensi sebagai syarat sah setiap transformasi dua arah. Cakupan: pernyataan bahwa fasor dan fungsi waktu asalnya wajib berbagi ω yang sama, prosedur menuliskan ω konteks di kepala setiap penyelesaian, pemeriksaan bahwa operasi aljabar fasor tidak pernah mengubah ω, kasus khusus rangkaian dengan beberapa frekuensi yang menuntut satu konteks fasor per frekuensi, dan latihan mengidentifikasi ω konteks dari soal cerita. Kedalaman: penjelasan aturan diikuti empat latihan identifikasi konteks frekuensi. Notasi: ω dalam rad/s atau f dalam hertz pada kepala penyelesaian; indeks ω₁ dan ω₂ diperkenalkan untuk kasus dua frekuensi sebagai pratinjau Buku 4 Bab 9. Asumsi dan batas: satu konteks fasor untuk satu frekuensi; pencampuran konteks dalam satu aljabar dilarang keras dan menjadi kesalahan paling berbahaya yang dicegah subbab ini. Kesalahan umum: menjumlahkan fasor dari dua konteks frekuensi berbeda karena lupa kepala penyelesaiannya. Keterkaitan: menguatkan Bab 10 subbab C dan menyiapkan superposisi beda frekuensi Buku 4 Bab 9 serta rms total Buku 11 Bab 4.

</details>

<details>
<summary>E. Latihan Transformasi dengan Angka Nyata dan Satuan Sudut yang Jelas</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan paket latihan transformasi dua arah pada angka yang meniru besaran instalasi nyata. Cakupan: sepuluh latihan dua arah seperti v(t) = 311 cos(100πt + 30°) volt menjadi fasor efektif 220 ∠ 30° volt dan sebaliknya, campuran bentuk sinus yang menuntut penyeragaman, satu butir kasus dua frekuensi untuk melatih pemisahan konteks, dan prosedur kunci jawaban dua tahap agar kesalahan terlokalisasi. Kedalaman: paket latihan lengkap dengan kunci bertahap dan penandaan butir tersulit. Notasi: tegangan dalam volt dan arus dalam ampere, ω = 100π rad/s untuk kasus 50 Hz dinyatakan eksplisit, sudut derajat; konvensi fasor efektif dipakai sebagai default seri. Asumsi dan batas: latihan mengandaikan penguasaan Bab 10 dan subbab A sampai D; butir kasus dua frekuensi hanya menuntut pemisahan konteks, bukan penyelesaiannya. Kesalahan umum: tidak menyatakan konvensi puncak atau efektif di kepala jawaban sehingga kunci tampak tidak cocok. Keterkaitan: memantapkan Bab 11 dan menjadi prasyarat langsung Buku 3 Bab 1 yang mendefinisikan impedansi dari rasio fasor hasil latihan ini.

</details>

</details>
<details>
<summary><strong>Bab 12: Fasor Tegangan, Fasor Arus, dan Diagram Fasor</strong></summary>

**Fokus bab:** Melatih penggambaran fasor tegangan dan arus dalam diagram fasor sebagai alat baca hubungan fasa rangkaian.

**Capaian bab:** Pembaca mampu menggambar diagram fasor dari data rangkaian sederhana, memilih referensi, dan membaca beda fasa dari gambarnya.

**Batas bab:** Diagram untuk rangkaian sederhana satu sumber; diagram rangkaian kompleks mengikuti analisis Buku 3 dan Buku 4.

<details>
<summary>A. Fasor Tegangan dan Fasor Arus pada Komponen Dua Terminal</summary>

**Brief:** Tujuan: pembaca dapat menuliskan pasangan fasor tegangan dan arus untuk komponen dua terminal dari data fungsinya. Cakupan: transformasi v(t) dan i(t) komponen menjadi pasangan V dan I, contoh pasangan untuk resistor yang sefasa, induktor yang arus tertinggal 90 derajat, dan kapasitor yang arus mendahului 90 derajat sebagai pengamatan kualitatif hasil Buku 1 Bab 14, penegasan bahwa kedua fasor berbagi ω konteks yang sama, dan latihan menulis tiga pasangan fasor dari data fungsi waktu. Kedalaman: tiga latihan transformasi pasangan lengkap dengan penyataan konvensi efektif di kepala jawaban. Notasi: V dan I fasor efektif dalam volt dan ampere, sudut dalam derajat; indeks komponen seperti V_R dan I_L diperkenalkan. Asumsi dan batas: hubungan fasa 90 derajat diterima dari pengamatan Buku 1 dan baru diturunkan ketat melalui impedansi pada Buku 3 Bab 3 dan Bab 4. Kesalahan umum: menggambar fasor arus dan tegangan komponen yang berbeda seolah satu pasangan. Keterkaitan: menyambung transformasi Bab 11 dan menjadi bahan diagram subbab B; hubungan fasa per elemen diformalkan Buku 3 Bab 2 sampai Bab 4.

</details>

<details>
<summary>B. Menggambar Diagram Fasor dengan Memilih Fasor Referensi</summary>

**Brief:** Tujuan: pembaca dapat menggambar diagram fasor yang rapi dengan memilih satu fasor sebagai referensi sudut nol. Cakupan: prosedur memilih referensi yang biasanya arus pada rangkaian seri atau tegangan pada rangkaian paralel, penggambaran fasor lain relatif terhadap referensi sesuai sudut masing-masing, kebiasaan menggambar berlawanan arah jarum jam untuk sudut positif, pelabelan panjang dan sudut pada tiap panah, dan contoh menggambar tiga fasor dari data sudut 0, 37, dan −53 derajat. Kedalaman: dua contoh diagram lengkap dari data fasor yang diberikan, satu kasus seri dan satu kasus paralel. Notasi: panjang panah proporsional modulus dalam volt atau ampere dengan skala gambar dinyatakan; sudut derajat ditandai busur. Asumsi dan batas: diagram adalah gambar beku t = 0 sesuai visualisasi Bab 9 subbab E; pemilihan referensi bebas dan tidak mengubah selisih sudut antar fasor. Kesalahan umum: menggambar panjang panah tidak proporsional sehingga pembacaan relatif menyesatkan. Keterkaitan: menyambung Bab 9 subbab D dan E; diagram ini menjadi alat periksa hasil analisis Buku 3 Bab 7 dan Buku 4 serta pengukuran beda fasa Buku 12 Bab 4.

</details>

<details>
<summary>C. Membaca Beda Fasa Langsung dari Diagram Fasor</summary>

**Brief:** Tujuan: pembaca dapat membaca beda fasa dan hubungan mendahului-tertinggal langsung dari diagram fasor. Cakupan: prosedur mengukur sudut antara dua panah dari referensi yang sama, penentuan mana yang mendahului dari arah putaran, pembacaan kasus-kasus khusus 0, 90, dan 180 derajat sebagai verifikasi cepat, contoh membaca beda fasa tegangan-arus untuk menyimpulkan jenis beban secara kualitatif, dan latihan membaca tiga diagram. Kedalaman: tiga latihan pembacaan dengan kesimpulan mendahului atau tertinggal beserta besarnya. Notasi: beda fasa dalam derajat dibaca berlawanan arah jarum jam sebagai positif; kesimpulan ditulis dalam kalimat baku pasangan subbab B Buku 1 Bab 11. Asumsi dan batas: pembacaan grafis bersifat pendekatan; nilai eksak tetap dari perhitungan fasor sehingga diagram berfungsi sebagai alat paham dan periksa. Kesalahan umum: membaca selisih sudut terhadap sumbu mendatar, bukan terhadap fasor pasangannya. Keterkaitan: menyambung istilah Buku 1 Bab 11 subbab B dan menjadi jembatan ke penentuan sifat induktif-kapasitif Buku 3 Bab 12 serta faktor daya Buku 5 Bab 7.

</details>

<details>
<summary>D. Menggabungkan Fasor secara Grafis dan secara Analitis</summary>

**Brief:** Tujuan: pembaca dapat menggabungkan fasor melalui dua jalur yaitu grafis dan analitis lalu membandingkan keduanya sebagai pemeriksaan. Cakupan: penggabungan grafis metode poligon bersambung pada diagram, penggabungan analitis melalui penjumlahan kartesius Bab 5, contoh menggabungkan tiga fasor tegangan seri dengan kedua jalur dan membandingkan hasilnya, toleransi selisih yang wajar untuk jalur grafis, dan pemilihan jalur analitis sebagai pemutus akhir. Kedalaman: satu contoh lengkap dua jalur dengan tiga fasor dan pembahasan selisih hasilnya. Notasi: fasor dalam volt efektif; hasil grafis dibaca dari skala gambar yang dinyatakan, hasil analitis dalam polar dua desimal. Asumsi dan batas: ketelitian grafis terbatas alat gambar; bila selisih melebihi toleransi, yang diperiksa adalah gambarnya bukan aljabarnya. Kesalahan umum: memercayai hasil grafis melebihi ketelitian penggarisnya. Keterkaitan: memakai Bab 5 subbab B dan Bab 12 subbab B; keterampilan ini menjadi pemeriksaan visual hasil perhitungan tegangan seri pada Buku 3 Bab 7 subbab C.

</details>

<details>
<summary>E. Contoh Diagram Fasor untuk Rangkaian Sederhana (rujukan Buku 3)</summary>

**Brief:** Tujuan: pembaca dapat menyusun diagram fasor lengkap satu rangkaian seri sederhana sebagai pratinjau analisis impedansi. Cakupan: kasus rangkaian seri resistor dan induktor dengan arus referensi I = 2 ∠ 0° ampere, tegangan resistor sefasa arus sebesar 60 ∠ 0° volt, tegangan induktor mendahului 90 derajat sebesar 80 ∠ 90° volt, penjumlahan fasor menjadi tegangan sumber 100 ∠ 53,13° volt, penggambaran keempat fasor pada satu diagram, dan pembacaan bahwa sumber mendahului arus sebagai ciri beban induktif. Kedalaman: satu contoh penuh dari data ke diagram ke kesimpulan dengan angka yang diperiksa melalui Pythagoras 60-80-100. Notasi: arus dalam ampere dan tegangan dalam volt efektif; sudut derajat; skala gambar dinyatakan; pemeriksaan 60² + 80² = 100² ditunjukkan eksplisit. Asumsi dan batas: nilai tegangan elemen diberikan sebagai data, bukan dihitung dari L dan ω, karena impedansi belum didefinisikan; perhitungan asalnya menyusul pada Buku 3 Bab 3 dan Bab 7. Kesalahan umum: menjumlahkan 60 + 80 = 140 volt secara aritmetik tanpa memperhitungkan fasa. Keterkaitan: menjadi pratinjau konkret Buku 3 Bab 7 subbab C dan D; kasus sama dihitung ulang dari komponen sebenarnya pada Buku 3 Bab 7 subbab E.

</details>

</details>

<details>
<summary><strong>Bab 13: Sifat Linier dan Superposisi dalam Domain Fasor</strong></summary>

**Fokus bab:** Menetapkan sifat linier transformasi fasor yang menjamin sahnya penjumlahan dan penskalaan sinusoida berfrekuensi sama.

**Capaian bab:** Pembaca mampu menggabungkan beberapa sinusoida berfrekuensi sama melalui fasor dan menjelaskan mengapa hasilnya tetap satu sinusoida.

**Batas bab:** Sifat linier untuk frekuensi sama; superposisi rangkaian banyak sumber termasuk beda frekuensi milik Buku 4 Bab 8 dan Bab 9.

<details>
<summary>A. Sifat Linier Transformasi dari Gelombang Sinus ke Fasor</summary>

**Brief:** Tujuan: pembaca dapat menyatakan dan menguji sifat linier transformasi fasor sebagai jaminan operasi aljabar yang sah. Cakupan: pernyataan sifat bahwa transformasi penjumlahan sama dengan penjumlahan transformasi dan transformasi kelipatan sama dengan kelipatan transformasi, pengujian numerik sifat pada satu pasangan gelombang contoh, akibat bahwa semua hukum aljabar linier berlaku di domain fasor, dan kaitan dengan sahnya memindahkan persamaan rangkaian ke domain fasor. Kedalaman: satu pengujian numerik penuh dua ruas sebagai demonstrasi sifat. Notasi: operator transformasi ditulis sebagai panah dari v(t) ke V; konstanta pengali k riil tak bersatuan pada pengujian. Asumsi dan batas: kelinearan transformasi berbeda dari kelinearan komponen; syarat rangkaian linier dibahas terpisah pada Bab 15 subbab A. Kesalahan umum: mengira sifat linier berlaku lintas frekuensi padahal hanya untuk frekuensi sama. Keterkaitan: menyambung definisi Bab 10 subbab B dan menjadi dasar sah superposisi sumber Buku 4 Bab 8 serta penggabungan Bab 13 subbab B dan E.

</details>

<details>
<summary>B. Penjumlahan Sinusoida Berfrekuensi Sama melalui Penjumlahan Fasor</summary>

**Brief:** Tujuan: pembaca dapat menjumlahkan beberapa sinusoida berfrekuensi sama dengan menjumlahkan fasornya. Cakupan: prosedur tiga langkah transformasi tiap suku, penjumlahan kartesius, transformasi balik hasil, contoh menjumlahkan 10 cos(ωt) dan 10 cos(ωt + 90°) menjadi 14,14 cos(ωt + 45°), penanganan suku bertanda negatif melalui pergeseran 180 derajat, dan latihan empat penjumlahan dua sampai tiga suku. Kedalaman: empat latihan lengkap dua arah dengan kunci dan satu pemeriksaan grafis. Notasi: amplitudo dalam satuan besaran asal misalnya volt, sudut derajat, ω konteks dinyatakan di kepala; hasil akhir fungsi waktu ditulis lengkap. Asumsi dan batas: seluruh suku wajib berfrekuensi sama; campuran frekuensi dilarang dan dirujuk ke Buku 4 Bab 9. Kesalahan umum: menjumlahkan amplitudo langsung tanpa transformasi fasor ketika fasa berbeda. Keterkaitan: melanjutkan demonstrasi Bab 5 subbab E secara sistematis, memakai identitas Buku 1 Bab 2 subbab D sebagai pembanding, dan menjadi alat analisis sumber seri Buku 4.

</details>

<details>
<summary>C. Hasil Penjumlahan Berfrekuensi Sama Selalu Berupa Satu Sinusoida</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dan membuktikan secara contoh bahwa jumlah sinusoida berfrekuensi sama selalu sinusoida tunggal berfrekuensi sama. Cakupan: argumen aljabar bahwa jumlah fasor adalah satu bilangan kompleks sehingga wujud waktunya satu kosinus, demonstrasi numerik menjumlahkan tiga sinusoida berbeda amplitudo dan fasa lalu memverifikasi hasilnya titik demi titik pada empat waktu terpilih, kasus khusus hasil nol ketika fasor saling meniadakan, dan penegasian kemungkinan hasil berupa gelombang cacat selama frekuensi sama. Kedalaman: satu demonstrasi tiga suku dengan verifikasi empat titik waktu dan satu kasus hasil nol. Notasi: titik waktu pemeriksaan dinyatakan dalam pecahan periode seperti t = T/8 agar ω tidak perlu angka; amplitudo dalam volt. Asumsi dan batas: verifikasi titik bersifat konfirmasi numerik bukan pembuktian umum; pembuktian umum mengikuti dari sifat linier subbab A. Kesalahan umum: menduga jumlah dua sinus bisa berbentuk lain misalnya berdenyut, padahal denyut hanya terjadi pada frekuensi berbeda yang dekat. Keterkaitan: menguatkan subbab A dan B; kasus hasil nol menjadi dasar arus netral nol pada beban tiga fasa seimbang Buku 10 Bab 7 subbab D.

</details>

<details>
<summary>D. Perkalian dengan Skalar dan Penskalaan Amplitudo Fasor</summary>

**Brief:** Tujuan: pembaca dapat menerapkan penskalaan fasor oleh bilangan riil dan memahami maknanya pada gelombang. Cakupan: perkalian fasor dengan skalar riil positif yang mengubah amplitudo tanpa mengubah fasa, skalar negatif yang sekaligus membalik fasa 180 derajat, contoh penskalaan pada pembagi tegangan resistif sederhana, perbedaan penskalaan skalar riil dengan perkalian kompleks umum yang ikut memutar fasa, dan latihan empat penskalaan. Kedalaman: empat latihan penskalaan dengan pembahasan efek amplitudo dan fasa masing-masing. Notasi: skalar k riil tak bersatuan atau bersatuan rasio; hasil dalam bentuk polar untuk memperlihatkan fasa yang tetap atau terbalik. Asumsi dan batas: penskalaan oleh bilangan kompleks bukan topik subbab ini dan mengikuti aturan Bab 6 subbab B yang memutar fasa. Kesalahan umum: mengira mengalikan dengan −2 hanya mengubah besar padahal fasa juga berbalik. Keterkaitan: menyambung rotasi Bab 9 subbab C dan menjadi pratinjau pembagi tegangan Buku 3 Bab 10 serta penguatan pada fungsi alih Buku 8 Bab 3.

</details>

<details>
<summary>E. Contoh Menggabungkan Dua Sumber Sinusoidal Berfrekuensi Sama</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan kasus penggabungan dua sumber seri berfrekuensi sama secara fasorial lengkap dan memaknainya. Cakupan: kasus dua sumber seri v₁(t) = 200√2 cos(ωt + 30°) dan v₂(t) = 100√2 cos(ωt − 60°) volt, transformasi ke fasor efektif 200 ∠ 30° dan 100 ∠ −60°, penjumlahan kartesius menjadi hasil sekitar 280,2 ∠ −8,2° volt, transformasi balik ke fungsi waktu total, pemeriksaan bahwa amplitudo total berada di antara selisih dan jumlah amplitudo yaitu 100 sampai 300 volt efektif, dan tafsiran fisis sumber seri yang saling menguatkan sebagian. Kedalaman: satu kasus penuh enam langkah dengan pemeriksaan kewajaran besar hasil. Notasi: tegangan efektif dalam volt, sudut derajat, ω konteks 2π kali 50 Hz dinyatakan; hasil akhir ditulis sebagai fungsi waktu lengkap satuan. Asumsi dan batas: kedua sumber dianggap ideal dan serasi frekuensinya; pemasangan sumber nyata seri menuntut pemeriksaan arus yang diizinkan pabrikan dan itu di luar cakupan contoh. Kesalahan umum: menjumlahkan 200 + 100 = 300 volt tanpa fasa atau mengurangkannya mentah-mentah. Keterkaitan: menggabungkan Bab 11, Bab 12, dan Bab 13 menjadi satu kasus utuh; kasus serupa muncul pada hukum Kirchhoff tegangan fasor Buku 4 Bab 1 subbab B.

</details>

</details>

<details>
<summary><strong>Bab 14: Operasi Turunan dan Integral dalam Domain Fasor</strong></summary>

**Fokus bab:** Menetapkan padanan operasi kalkulus waktu menjadi perkalian dan pembagian dengan jω di domain fasor.

**Capaian bab:** Pembaca mampu mengganti turunan dengan jω dan integral dengan pembagian jω, serta memaknai rotasi 90 derajat yang menyertainya.

**Batas bab:** Sifat dinyatakan dan diverifikasi, tidak diturunkan formal dari kalkulus; penerapannya pada persamaan elemen menjadi milik Buku 3.

<details>
<summary>A. Turunan Sinusoida sebagai Perkalian dengan Faktor jω</summary>

**Brief:** Tujuan: pembaca dapat menyatakan dan memakai padanan bahwa menurunkan sinusoida terhadap waktu sama dengan mengalikan fasornya dengan jω. Cakupan: pernyataan aturan d/dt berpadanan dengan kali jω, contoh menerapkan aturan pada fasor V = 100 ∠ 30° volt dengan ω = 100π rad/s sehingga hasil 31416 ∠ 120° volt per sekon, penjelasan penambahan 90 derajat dari faktor j dan penskalaan oleh ω, verifikasi dengan menurunkan fungsi waktu secara trigonometri langsung, dan latihan tiga penerapan aturan. Kedalaman: tiga latihan penuh dengan satu di antaranya diverifikasi jalur trigonometri. Notasi: ω dalam rad/s, hasil turunan bersatuan volt per sekon untuk tegangan; sudut hasil dinyatakan derajat setelah konversi kontribusi 90 derajat. Asumsi dan batas: aturan berlaku hanya untuk sinusoida tunak berfrekuensi tunggal; bentuk gelombang lain menuntut pendekatan spektral Buku 11. Kesalahan umum: lupa mengalikan besar dengan ω sehingga hanya fasanya yang diputar. Keterkaitan: menyambung rotasi j Bab 9 subbab B dan menjadi kunci penurunan Z = jωL pada Buku 3 Bab 3 subbab B.

</details>

<details>
<summary>B. Integral Sinusoida sebagai Pembagian dengan Faktor jω</summary>

**Brief:** Tujuan: pembaca dapat menyatakan dan memakai padanan bahwa mengintegralkan sinusoida terhadap waktu sama dengan membagi fasornya dengan jω. Cakupan: pernyataan aturan integral berpadanan dengan bagi jω, contoh integrasi fasor arus 5 ∠ 20° ampere dengan ω = 100π menghasilkan 0,0159 ∠ −70° coulomb, penjelasan pengurangan 90 derajat dan pengecilan sebesar ω, verifikasi melalui integral trigonometri langsung pada satu contoh, dan latihan tiga penerapan termasuk kasus tanpa konstanta integrasi karena tunak. Kedalaman: tiga latihan penuh dengan satu verifikasi jalur trigonometri dan pembahasan lenyapnya konstanta integrasi pada keadaan tunak. Notasi: hasil integral bersatuan ampere-sekon yaitu coulomb untuk arus; pembagian dengan j ditulis perkalian dengan −j dibagi ω agar prosedur eksplisit. Asumsi dan batas: konstanta integrasi diabaikan karena hanya komponen sinusoidal tunak yang dipertahankan; komponen transien lenyap sesuai syarat Bab 10 subbab A. Kesalahan umum: membagi besar dengan ω tetapi lupa memutar fasa −90 derajat. Keterkaitan: menjadi pasangan subbab A dan kunci penurunan Z = 1/(jωC) pada Buku 3 Bab 4 subbab B serta arus kapasitor i = C dv/dt.

</details>

<details>
<summary>C. Makna Perkalian jω sebagai Rotasi 90 Derajat disertai Penskalaan ω</summary>

**Brief:** Tujuan: pembaca dapat memisahkan dan menafsirkan dua efek faktor jω yaitu rotasi dan penskalaan secara mandiri. Cakupan: dekomposisi jω sebagai modulus ω dengan sudut 90 derajat, efek rotasi sebagai pergeseran fasa mendahului seperempat siklus, efek penskalaan sebagai penguatan sebanding frekuensi, contoh pemisahan kedua efek pada satu operasi turunan, dan implikasi bahwa makin tinggi frekuensi makin besar hasil turunan yang menjadi benih perilaku induktor dan kapasitor. Kedalaman: satu contoh dekomposisi penuh diikuti diskusi implikasi frekuensi dua paragraf. Notasi: jω dalam rad/s sebagai faktor kompleks; modulus dan argumennya dinyatakan terpisah eksplisit. Asumsi dan batas: dekomposisi berlaku karena bentuk polar unik; implikasi frekuensi baru menjadi rumus reaktansi pada Buku 3 sehingga di sini masih kualitatif. Kesalahan umum: memperlakukan jω sebagai satu angka riil sehingga rotasinya hilang. Keterkaitan: menyambung Bab 6 subbab B dan Bab 9 subbab B; implikasi frekuensinya diwujudkan sebagai X_L = ωL pada Buku 3 Bab 3 subbab C dan X_C = −1/(ωC) pada Buku 3 Bab 4 subbab C.

</details>

<details>
<summary>D. Kaitan Sifat Ini dengan Persamaan Induktor dan Kapasitor (rujukan Buku 3 Bab 3-4)</summary>

**Brief:** Tujuan: pembaca dapat melihat pratinjau bagaimana aturan turunan fasor melahirkan impedansi induktor dan kapasitor. Cakupan: persamaan waktu induktor v = L di/dt yang menjadi V = jωL I setelah transformasi, persamaan waktu kapasitor i = C dv/dt yang menjadi I = jωC V atau V = I/(jωC), pengamatan bahwa kedua hubungan kini aljabar biasa, penegasan bahwa pembahasan lengkap beserta satuannya milik Buku 3, dan latihan menulis ulang dua persamaan waktu menjadi bentuk fasornya. Kedalaman: pratinjau dua penurunan satu langkah masing-masing tanpa pembahasan reaktansi. Notasi: L dalam henry, C dalam farad, jωL dan 1/(jωC) dalam ohm sebagai pratinjau; satuan dinyatakan eksplisit walau pembahasan tuntasnya di Buku 3. Asumsi dan batas: elemen dianggap linier dan ideal; model nyata dengan resistansi parasit milik Buku 3 Bab 14. Kesalahan umum: menghafal jωL dan 1/(jωC) tanpa menyadari keduanya lahir dari aturan turunan dan integral subbab A dan B. Keterkaitan: menjadi jembatan eksplisit ke Buku 3 Bab 3 subbab B dan Bab 4 subbab B; pembaca dirujuk melanjutkan ke sana setelah menuntaskan Bab 15.

</details>

<details>
<summary>E. Verifikasi Hasil Operasi Fasor terhadap Perhitungan Trigonometri Langsung</summary>

**Brief:** Tujuan: pembaca dapat memverifikasi hasil operasi turunan dan integral fasor melalui perhitungan trigonometri langsung sebagai kebiasaan periksa. Cakupan: prosedur verifikasi tiga langkah yaitu kerjakan dengan fasor, kerjakan dengan identitas trigonometri Buku 1 Bab 2, bandingkan fungsi waktu hasilnya, contoh verifikasi penuh turunan arus i(t) = 5 cos(ωt + 20°) ampere pada ω = 100π rad/s melalui kedua jalur, pembahasan efisiensi kedua jalur, dan latihan dua verifikasi mandiri. Kedalaman: satu verifikasi penuh dua jalur diikuti dua latihan mandiri dengan kunci. Notasi: kedua jalur wajib menghasilkan fungsi waktu identik dalam ampere per sekon untuk kasus turunan arus; toleransi selisih hanya dari pembulatan angka. Asumsi dan batas: verifikasi trigonometri praktis untuk satu suku tetapi melelahkan untuk banyak suku sehingga fasor tetap jalur kerja utama. Kesalahan umum: membandingkan hasil di tengah jalan sebelum kedua jalur mencapai bentuk yang sama. Keterkaitan: menutup Bab 14 dengan kebiasaan verifikasi yang dilanjutkan pada Buku 4 Bab 14 tentang penelusuran kesalahan hitung dan Buku 12 Bab 12 tentang validasi model.

</details>

</details>

<details>
<summary><strong>Bab 15: Keterbatasan Fasor: Tunak Sinusoidal, Transien, dan Tak Sinusoidal</strong></summary>

**Fokus bab:** Menetapkan pagar keberlakuan fasor agar alat ini tidak dipakai melampaui wilayah sahnya.

**Capaian bab:** Pembaca mampu menguji tiga syarat keberlakuan fasor pada sebuah soal dan memilih jalur analisis yang tepat bila syarat gagal.

**Batas bab:** Pagar dinyatakan dengan contoh klasifikasi; metode pengganti seperti transien dan Fourier hanya ditunjuk rujukannya, tidak diajarkan.

<details>
<summary>A. Syarat Keberlakuan: Sumber Sinusoidal, Rangkaian Linier, dan Keadaan Tunak</summary>

**Brief:** Tujuan: pembaca dapat menyebutkan dan menguji tiga syarat keberlakuan analisis fasor pada sebuah persoalan. Cakupan: syarat sumber sinusoidal berfrekuensi tunggal atau kumpulan frekuensi yang dipisah, syarat rangkaian linier dengan R, L, C konstan, syarat keadaan tunak setelah transien lenyap, prosedur pengujian tiga pertanyaan sebelum memilih metode, dan tiga contoh soal yang diuji syaratnya satu per satu. Kedalaman: tiga contoh pengujian lengkap dengan putusan boleh atau tidak boleh memakai fasor beserta alasannya. Notasi: tidak ada notasi baru; ketiga syarat dirumuskan sebagai daftar periksa tiga pertanyaan yang dipakai konsisten. Asumsi dan batas: soal campuran sebagian syarat dapat dipecah menjadi beberapa tahap analisis; pemecahan itu ditunjukkan pada subbab D. Kesalahan umum: hanya memeriksa bentuk sumber tanpa memeriksa kelinearan komponen dan status tunak. Keterkaitan: merangkum Bab 10 subbab A dan F menjadi prosedur operasional; daftar periksa ini wajib dilampirkan pada setiap penyelesaian soal Buku 3 dan Buku 4 mulai Bab 2 subbab A.

</details>

<details>
<summary>B. Alasan Fasor Tidak Dapat Menggambarkan Perilaku Transien</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa analisis fasor buta terhadap perilaku transien penyalaan rangkaian. Cakupan: ciri transien sebagai perubahan amplitudo dan bentuk terhadap waktu yang tidak periodik, asal transien dari syarat awal energi penyimpan yang tidak cocok dengan sumber, gambaran kualitatif penyalaan rangkaian RL dan RC sebagai contoh, alasan fasor hanya memuat amplitudo dan fasa tetap sehingga tidak punya tempat bagi komponen yang meluruh, dan penunjukan metode transien yang benar sebagai rujukan luar seri. Kedalaman: penjelasan kualitatif dengan satu sketsa perbandingan bentuk gelombang transien terhadap tunak; tanpa penyelesaian persamaan diferensial. Notasi: istilah transien dan tunak didefinisikan kontras; waktu peluruhan disebut kualitatif tanpa konstanta waktu rumus karena milik rujukan luar. Asumsi dan batas: pembahasan dibatasi pada pengenalan sebab kegagalan fasor; analisis transien lengkap dinyatakan di luar cakupan seluruh seri dan pemiliknya dirujuk ke literatur rangkaian lanjut. Kesalahan umum: memakai impedansi untuk menghitung arus puncak penyalaan kapasitor yang bisa jauh melebihi arus tunak. Keterkaitan: menyambung syarat ketiga Bab 15 subbab A dan Buku 2 Bab 10 subbab F; kasus arus inrush kapasitor koreksi dirujuk praktis ke Buku 6 Bab 6 subbab B.

</details>

<details>
<summary>C. Alasan Fasor Tidak Langsung Berlaku untuk Gelombang Tak Sinusoidal</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa gelombang periodik bukan sinus tidak dapat diwakili satu fasor tunggal. Cakupan: fakta bahwa gelombang tak sinus memuat banyak frekuensi sekaligus, ketidakmungkinan satu bilangan kompleks mewakili banyak komponen frekuensi, gagasan memecah gelombang menjadi sinusoida-sinusoida penyusun lalu memfasorkan tiap komponen secara terpisah, penunjukan deret Fourier sebagai alat pemecahnya yang dipakai Buku 11 tanpa penurunan, dan contoh klasifikasi gelombang persegi Buku 1 Bab 9 sebagai bukan kandidat fasor tunggal. Kedalaman: penjelasan konseptual dengan satu ilustrasi pemecahan dua komponen; dekomposisi sebenarnya dirujuk ke Buku 11 Bab 2. Notasi: istilah komponen frekuensi dan spektrum diperkenalkan ringan; simbol ω_h untuk frekuensi komponen orde h disiapkan sebagai pratinjau Buku 11. Asumsi dan batas: pemecahan spektral hanya sah untuk gelombang periodik atau hampir periodik; sinyal acak sepenuhnya berada di luar cakupan seri. Kesalahan umum: memfasorkan nilai puncak gelombang persegi lalu menghitung impedansi seolah sinus. Keterkaitan: menyambung Buku 1 Bab 9 dan Bab 10 serta menjadi pintu masuk Buku 11 Bab 1 dan Bab 2; kasus alat ukur yang tertipu bentuk gelombang dirujuk ke Buku 12 Bab 2.

</details>

<details>
<summary>D. Gambaran Penanganan Banyak Frekuensi dengan Superposisi (rujukan Buku 4 Bab 9 dan Buku 11)</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan strategi umum menganalisis rangkaian yang mengandung banyak frekuensi sekaligus. Cakupan: prinsip menganalisis tiap frekuensi secara terpisah dengan konteks fasor dan nilai elemen ω sendiri, penjumlahan hasil akhir di domain waktu karena fasor beda frekuensi tidak boleh dijumlah, pratinjau penerapan pada dua sumber beda frekuensi di Buku 4 Bab 9 dan pada spektrum harmonisa di Buku 11, perhitungan rms total dari komponen-komponen sebagai hasil antara yang penting, dan contoh skema alur strategi pada kasus dua frekuensi. Kedalaman: penjelasan strategi dengan satu skema alur bernomor; perhitungan penuh dirujuk ke buku pemiliknya. Notasi: ω₁ dan ω₂ untuk dua frekuensi konteks; rms total dinyatakan sebagai akar jumlah kuadrat komponen sebagai pratinjau Buku 11 Bab 4 subbab A. Asumsi dan batas: strategi menuntut rangkaian linier agar superposisi sah; pada beban nonlinear strategi ini tidak berlaku dan justru beban semacam itu sumber harmonisanya. Kesalahan umum: menjumlahkan fasor dua frekuensi karena keduanya tampak bilangan kompleks biasa. Keterkaitan: menyambung Bab 11 subbab D dan menjadi jembatan eksplisit ke Buku 4 Bab 9 serta Buku 11 Bab 4 dan Bab 6.

</details>

<details>
<summary>E. Daftar Periksa Keberlakuan Fasor sebelum Memulai Analisis</summary>

**Brief:** Tujuan: pembaca dapat menyusun dan memakai daftar periksa keberlakuan fasor sebagai kebiasaan kerja wajib sebelum berhitung. Cakupan: daftar periksa lima pertanyaan berupa apakah sumber sinusoidal atau dapat diurai per frekuensi, apakah semua elemen linier, apakah yang diminta keadaan tunak, apakah frekuensi tunggal atau perlu pemisahan konteks, dan apakah hasil akhirnya perlu dikembalikan ke domain waktu; prosedur menjawab tiap pertanyaan dari data soal; contoh pemakaian pada dua soal berbeda putusan; dan format penulisan jawaban periksa di kepala lembar penyelesaian. Kedalaman: dua contoh soal diuji dengan daftar lengkap dan putusan metode ditulis di kepala penyelesaian. Notasi: daftar periksa dinomori satu sampai lima dan dirujuk dengan nomornya pada buku-buku berikut; tidak ada simbol matematis baru. Asumsi dan batas: daftar periksa bersifat keputusan metode, bukan pengganti pemahaman konsep Bab 15; soal yang gagal periksa tetap harus diarahkan ke metode yang tepat. Kesalahan umum: melewati pemeriksaan karena soal tampak rutin padahal mengandung elemen nonlinear tersembunyi seperti lampu pijar yang resistansinya berubah. Keterkaitan: menutup Bab 15 dan Buku 2 secara prosedural; daftar ini dikutip ulang pada Buku 3 Bab 1 subbab A, Buku 4 Bab 2 subbab A, dan pemeriksaan akhir Buku 12 Bab 1.

</details>

</details>

<details>
<summary><strong>Bab 16: Workshop Fasor: Manipulasi Data Gelombang Nyata</strong></summary>

**Fokus bab:** Menerapkan seluruh alat Buku 2 pada satu kasus data gelombang nyata dari pengukuran, dari transformasi sampai verifikasi.

**Capaian bab:** Pembaca mampu mengolah data ukur dua gelombang menjadi fasor, menggabungkannya, mengembalikan ke fungsi waktu, dan memverifikasi hasilnya.

**Batas bab:** Kasus satu frekuensi dengan data teranggap; pengukuran sebenarnya beserta ketidakpastiannya milik Buku 12.

<details>
<summary>A. Mentransformasi Data Gelombang Hasil Ukur menjadi Fasor</summary>

**Brief:** Tujuan: pembaca dapat mengolah data hasil pengukuran osiloskop menjadi pasangan fasor yang siap dianalisis. Cakupan: data kasus berupa dua tegangan terukur pada rangkaian seri dengan amplitudo puncak 169,7 volt dan 282,8 volt serta selisih waktu puncak 2,5 ms pada periode 20 ms, konversi puncak ke efektif dengan membagi √2, konversi selisih waktu menjadi sudut melalui perbandingan periode, penulisan kedua fasor efektif dalam bentuk polar dan kartesius, serta pencatatan ω konteks dari periode. Kedalaman: satu kasus pengolahan data lima langkah lengkap dengan satuan pada tiap angka dan pemeriksaan dimensi rasio waktu. Notasi: V₁ dan V₂ fasor efektif dalam volt, sudut dalam derajat hasil konversi 2,5 ms dari 20 ms sama dengan 45 derajat, ω = 2π/0,02 s = 100π rad/s. Asumsi dan batas: data dianggap bebas galat karena kasus latihan; pada data nyata ketidakpastian pengukuran wajib dihitung menurut Buku 12 Bab 10 dan berkas Pengukuran Listrik. Kesalahan umum: memakai amplitudo puncak sebagai modulus fasor efektif sehingga seluruh hasil berikutnya tidak konsisten dengan rumus daya. Keterkaitan: memakai Bab 11 subbab A dan Buku 1 Bab 11 subbab D; fasor hasil subbab ini menjadi masukan subbab B dan C bab ini.

</details>

<details>
<summary>B. Menggabungkan Dua Fasor Tegangan dari Pengukuran Rangkaian Seri</summary>

**Brief:** Tujuan: pembaca dapat menggabungkan dua fasor tegangan hasil olahan data menjadi fasor tegangan total dengan kedua jalur aljabar. Cakupan: penjumlahan kartesius kedua fasor dari subbab A, konversi hasil ke polar dengan koreksi kuadran, pemeriksaan grafis melalui diagram fasor berskala, pembandingan besar hasil terhadap batas kewajaran selisih sampai jumlah amplitudo, dan penafsiran sudut hasil sebagai beda fasa total terhadap referensi. Kedalaman: satu kasus penggabungan penuh dua jalur aljabar dan grafis dengan pembahasan selisihnya. Notasi: hasil dalam volt efektif polar dua desimal dan kartesius dua desimal; diagram berskala dinyatakan volt per sentimeter. Asumsi dan batas: kedua tegangan sefrekuensi sehingga penjumlahan fasor sah menurut Bab 13 subbab A; bila data nyata menunjukkan frekuensi berbeda, strategi Bab 15 subbab D yang berlaku. Kesalahan umum: lupa koreksi kuadran sehingga sudut hasil jatuh di kuadran yang salah. Keterkaitan: memakai Bab 5 subbab A, Bab 4 subbab C, dan Bab 12 subbab D; hasilnya menjadi bahan subbab C dan pembanding pengukuran Buku 12 Bab 3.

</details>

<details>
<summary>C. Mentransformasi Fasor Hasil Gabungan kembali ke Fungsi Waktu</summary>

**Brief:** Tujuan: pembaca dapat menyajikan hasil akhir analisis sebagai fungsi waktu yang siap dibandingkan dengan tampilan osiloskop. Cakupan: transformasi balik fasor total menjadi v(t) = Vm cos(ωt + φ) dengan mengalikan modulus efektif dengan √2, penulisan lengkap dengan satuan dan ω konteks, konversi ke bentuk sinus bila diminta dengan pergeseran 90 derajat, sketsa satu siklus hasil untuk pemeriksaan visual, dan pernyataan bahwa bentuk fungsi waktu inilah yang terukur alat. Kedalaman: satu transformasi balik penuh dengan dua penyajian bentuk kosinus dan sinus serta sketsa bernilai kunci. Notasi: Vm hasil dalam volt, φ dalam derajat, ω = 100π rad/s dinyatakan pada fungsi; sketsa menandai puncak, lembah, dan titik nol pertama. Asumsi dan batas: konvensi kosinus sebagai acuan sesuai Bab 10 subbab B; bila soal meminta bentuk sinus, penyeragaman Bab 11 subbab B bekerja arah sebaliknya. Kesalahan umum: lupa mengalikan √2 saat kembali ke puncak atau salah arah pergeseran saat mengubah ke sinus. Keterkaitan: memakai Bab 11 subbab C dan Buku 1 Bab 4 subbab D; fungsi hasil menjadi pembanding langsung pengukuran osiloskop pada Buku 12 Bab 3 subbab B dan C.

</details>

<details>
<summary>D. Memverifikasi Hasil Gabungan dengan Identitas Trigonometri</summary>

**Brief:** Tujuan: pembaca dapat memverifikasi hasil penggabungan fasor melalui jalur trigonometri murni sebagai bukti silang yang independen. Cakupan: penulisan kedua fungsi waktu asal dari data subbab A, penjumlahan memakai identitas jumlah sudut Buku 1 Bab 2 subbab D, penyederhanaan menjadi satu sinusoida dengan amplitudo dan fasa hasil trigonometri, pembandingan angka dengan hasil fasor subbab B dan C sampai ketelitian yang dinyatakan, dan pembahasan mengapa kedua jalur wajib sama menurut sifat linier. Kedalaman: satu verifikasi penuh jalur trigonometri dengan perbandingan angka akhir dua jalur. Notasi: amplitudo puncak dalam volt dan sudut derajat pada kedua jalur; selisih hasil dilaporkan dalam persen terhadap nilai fasor. Asumsi dan batas: verifikasi memakai angka kasus yang sama persis; pembulatan berbeda diperbolehkan selama selisih di bawah setengah persen. Kesalahan umum: salah menerapkan identitas sehingga verifikasi tampak gagal padahal yang keliru adalah jalur verifikasinya. Keterkaitan: memakai Buku 1 Bab 2 subbab D dan Bab 13 subbab C buku ini; kebiasaan verifikasi silang ini menjadi budaya kerja Buku 4 Bab 14 dan Buku 12 Bab 12.

</details>

<details>
<summary>E. Mendokumentasikan Langkah Kerja dan Memeriksa Kewajaran Satuan</summary>

**Brief:** Tujuan: pembaca dapat mendokumentasikan seluruh alur workshop secara tertib sebagai latihan budaya kerja engineering yang terlacak. Cakupan: format dokumentasi lima bagian berupa data dan asumsi, daftar periksa keberlakuan fasor, langkah transformasi, langkah aljabar, dan verifikasi serta kesimpulan; pemeriksaan satuan pada setiap baris perhitungan dari volt puncak sampai volt efektif sampai fungsi waktu; pemeriksaan kewajaran orde besar tiap hasil; penandaan angka yang kelak perlu verifikasi alat pada data nyata; dan penyajian hasil akhir dalam satu paragraf kesimpulan. Kedalaman: penyusunan dokumentasi lengkap kasus subbab A sampai D sebagai contoh format yang ditiru. Notasi: seluruh besaran bersatuan eksplisit per baris; konversi satuan ditandai sebagai langkah tersendiri agar teraudit. Asumsi dan batas: dokumentasi latihan ini lebih ringan daripada laporan pengukuran penuh yang formatnya milik Buku 12 Bab 15. Kesalahan umum: menuliskan rantai persamaan tanpa satuan sehingga kesalahan konversi tak terdeteksi sampai hasil akhir. Keterkaitan: menutup Buku 2 dengan budaya dokumentasi yang menyambung Buku 1 Bab 16 subbab F dan menjadi format kerja seluruh studi kasus Buku 3 sampai Buku 12.

</details>

</details>

</details>
<details>
<summary><strong>Buku 3: Impedansi, Admitansi, dan Rangkaian Elementer di Domain Fasor</strong></summary>

**Fokus:** Menetapkan impedansi dan admitansi sebagai model elemen R, L, C serta gabungannya pada keadaan tunak sinusoidal, lengkap dengan pembagian tegangan-arus fasorial dan penentuan sifat rangkaian.

**Posisi dalam seri:** Buku ketiga dari dua belas dan buku pertama yang menganalisis rangkaian; mengisi alat fasor Buku 2 dengan isi kelistrikan dan menjadi prasyarat langsung analisis jaringan Buku 4 serta seluruh perhitungan daya Buku 5 dan Buku 6.

**Prasyarat:** Bilangan kompleks dan fasor Buku 2, khususnya konversi bentuk Bab 4, operasi Bab 5 dan Bab 6, serta transformasi dua arah Bab 11; bentuk gelombang dan konvensi tanda Buku 1 Bab 4 dan Bab 12; trigonometri dasar Buku 1 Bab 2.

**Jalur inti dan pengayaan:** Jalur inti mencakup Bab 1 sampai Bab 13 yang wajib dikuasai berurutan; Bab 14 pengayaan penting tentang model elemen nyata yang menjadi rujukan buku-buku lanjut; Bab 15 workshop perancangan berangka sebagai latihan terpadu.

**Capaian pembelajaran:** Pembaca mampu menghitung impedansi dan admitansi tiap elemen pada frekuensi tertentu, mereduksi rangkaian seri, paralel, dan campuran, menerapkan pembagi tegangan dan pembagi arus fasorial, menentukan sifat induktif atau kapasitif rangkaian, menghitung seluruh besaran dalam nilai efektif, serta menilai kapan model ideal masih layak dipakai.

**Batas cakupan:** Teorema dan metode jaringan lanjut seperti node, mesh, Thevenin, Norton, dan superposisi milik Buku 4 dengan bukti umumnya milik berkas Analisis Rangkaian Listrik; kopling magnetik dan transformator milik Buku 9; daya formal P, Q, S milik Buku 5; respons terhadap perubahan frekuensi sebagai fungsi milik Buku 8; konvensi tanda reaktansi mengikuti ketetapan Buku 1 Bab 12 yaitu X_L positif dan X_C negatif.

<details>
<summary><strong>Bab 1: Konsep Impedansi sebagai Generalisasi Resistansi</strong></summary>

**Fokus bab:** Menetapkan impedansi sebagai perluasan hukum Ohm ke domain fasor beserta makna kompleksnya.

**Capaian bab:** Pembaca mampu menyatakan definisi Z = V/I, menjelaskan komponen besar dan sudutnya, dan menempatkan impedansi tiga elemen secara garis besar.

**Batas bab:** Definisi dan gambaran umum; penurunan per elemen milik Bab 2 sampai Bab 4; gabungan elemen milik Bab 7 dan Bab 8.

<details>
<summary>A. Hukum Ohm pada Arus Searah sebagai Titik Tolak</summary>

**Brief:** Tujuan: pembaca dapat mengaktifkan kembali hukum Ohm arus searah sebagai kerangka yang akan diperluas ke dunia bolak-balik. Cakupan: pernyataan V = I R dengan makna tiap besaran dan satuannya, sifat resistansi sebagai penghalang aliran yang tidak menggeser waktu, keterbatasan hukum Ohm DC ketika elemen menyimpan energi, pertanyaan penuntun apa yang menggantikan R ketika arus dan tegangan tidak lagi sefasa, dan satu contoh DC sederhana sebagai pembanding yang akan dihidupkan ulang dalam versi AC. Kedalaman: tinjauan ulang singkat satu contoh dengan penegasan apa yang bertahan dan apa yang harus diperluas. Notasi: V dalam volt, I dalam ampere, R dalam ohm sesuai kebiasaan Buku 1 dan materi DC; pemeriksaan dimensi V = I R ditunjukkan sekali. Asumsi dan batas: rangkaian DC dianggap telah dikuasai pembaca dari materi arus searah; bila belum, berkas Dasar-Dasar Kelistrikan dan Arus Searah (DC) menjadi rujukan pendahuluan. Kesalahan umum: membawa kebiasaan DC bahwa tegangan dan arus selalu sebanding sesaat ke ranah AC tanpa syarat. Keterkaitan: menjadi titik tolak definisi impedansi subbab B; pasangan berkas rujukan DC-nya adalah Arus Searah (DC).md dan Analisis Rangkaian Listrik.md pada kategori KELISTRIKAN.

</details>

<details>
<summary>B. Definisi Impedansi sebagai Rasio Fasor Tegangan terhadap Fasor Arus</summary>

**Brief:** Tujuan: pembaca dapat menyatakan definisi operasional impedansi dan memakainya pada data fasor yang diketahui. Cakupan: definisi Z = V/I dengan V dan I fasor efektif satu komponen dua terminal, penegasan bahwa Z sendiri bukan fasor karena tidak mewakili gelombang waktu melainkan parameter rangkaian, makna Z sebagai operator yang memetakan fasor arus ke fasor tegangan, contoh menghitung Z dari data V = 100 ∠ 30° volt dan I = 5 ∠ −15° ampere menjadi 20 ∠ 45° ohm, dan penulisan hukum Ohm fasorial dalam tiga susunan Z = V/I, V = Z I, I = V/Z. Kedalaman: definisi diikuti dua contoh perhitungan dari data fasor dan pemeriksaan melalui perkalian balik. Notasi: Z dalam ohm, V dalam volt efektif, I dalam ampere efektif; pembagian fasor memakai aturan polar Buku 2 Bab 6 subbab D; pemeriksaan dimensi volt per ampere sama dengan ohm ditunjukkan. Asumsi dan batas: definisi berlaku pada keadaan tunak sinusoidal sesuai daftar periksa Buku 2 Bab 15; untuk elemen nonlinear rasio ini bergantung amplitudo dan tidak dipakai seri ini. Kesalahan umum: menulis Z sebagai fungsi waktu z(t) atau menyertakan ω ke dalam lambangnya. Keterkaitan: menyambung hukum Ohm subbab A dan definisi fasor Buku 2 Bab 10; tiga susunan rumus ini menjadi mesin hitung seluruh Bab 2 sampai Bab 15 dan Buku 4.

</details>

<details>
<summary>C. Impedansi sebagai Bilangan Kompleks dengan Besar dan Sudut</summary>

**Brief:** Tujuan: pembaca dapat membaca dua informasi yang dibawa impedansi yaitu besar perbandingan dan pergeseran fasa. Cakupan: bentuk polar Z = |Z| ∠ θ dengan |Z| rasio amplitudo tegangan terhadap arus dan θ beda fasa tegangan dikurangi arus, bentuk kartesius Z = R + jX yang diperkenalkan sebagai pratinjau Bab 5, tafsiran θ positif berarti tegangan mendahului arus dan θ negatif sebaliknya, contoh membaca makna 20 ∠ 45° ohm dari subbab B sebagai kalimat lengkap, dan latihan menerjemahkan tiga impedansi menjadi kalimat tafsiran. Kedalaman: tiga latihan penerjemahan angka menjadi tafsiran fisis dua arah. Notasi: |Z| dalam ohm, θ dalam derajat, tanda θ dibaca sesuai konvensi Buku 1 Bab 11 subbab B; bentuk kartesius pratinjau memakai R dan X dalam ohm. Asumsi dan batas: tafsiran fasa mengandaikan referensi pasif Buku 1 Bab 12; bila referensi aktif dipakai, tanda tafsiran wajib disesuaikan. Kesalahan umum: membaca besar |Z| sebagai satu-satunya informasi dan mengabaikan sudutnya. Keterkaitan: menyambung konversi polar-kartesius Buku 2 Bab 4 dan menjadi kerangka segitiga impedansi Bab 5 serta penentuan sifat rangkaian Bab 12.

</details>

<details>
<summary>D. Satuan Ohm untuk Impedansi dan Konsistensi Dimensinya</summary>

**Brief:** Tujuan: pembaca dapat menjaga konsistensi satuan dan dimensi pada setiap perhitungan impedansi. Cakupan: satuan ohm untuk Z, R, X, |Z| tanpa kecuali, penelusuran dimensi dari volt per ampere, awalan kiloohm dan miliohm dengan contoh konversi, kesalahan berdimensi yang muncul bila L dan C dimasukkan tanpa satuannya, dan prosedur pemeriksaan dimensi cepat pada hasil reduksi rangkaian. Kedalaman: latihan konversi empat nilai impedansi antar awalan dan dua pemeriksaan dimensi hasil rumus. Notasi: ohm ditulis dengan lambang dan kata secara bergantian namun konsisten; kiloohm dan miliohm dengan faktor pangkat sepuluh eksplisit. Asumsi dan batas: satuan non-ohm seperti siemens untuk admitansi memiliki bab sendiri yaitu Bab 6 dan tidak dicampur di sini. Kesalahan umum: menghitung reaktansi dengan induktansi dalam milihenry tanpa mengonversi sehingga hasil berorde seribu kali salah. Keterkaitan: menyambung disiplin satuan Buku 1 Bab 4 subbab F dan menjadi prasyarat perhitungan reaktansi Bab 3 dan Bab 4 serta perhitungan efektif Bab 13.

</details>

<details>
<summary>E. Gambaran Impedansi Tiga Elemen Pasif R, L, dan C</summary>

**Brief:** Tujuan: pembaca dapat memperoleh peta awal impedansi ketiga elemen pasif sebelum masing-masing diturunkan pada babnya. Cakupan: ringkasan berurutan bahwa resistor berimpedansi R tanpa sudut, induktor berimpedansi jωL yang bersudut +90 derajat, kapasitor berimpedansi 1/(jωC) yang bersudut −90 derajat, ketergantungan dua yang terakhir pada frekuensi, dan penegasan bahwa penurunan lengkap beserta maknanya ada di Bab 2, Bab 3, dan Bab 4. Kedalaman: peta pengenalan satu halaman dengan tiga contoh angka sangat sederhana sebagai pencicip, bukan pengganti penurunan. Notasi: R, L dalam henry, C dalam farad, ω dalam rad/s; hasil impedansi dalam ohm; contoh pencicip memakai 50 Hz. Asumsi dan batas: elemen dianggap ideal; penyimpangan nyata dibahas Bab 14; contoh pencicip tidak boleh dikutip sebagai hasil kerja. Kesalahan umum: menghafal ketiga rumus dari peta ini tanpa memahami asal-usulnya sehingga tanda sudut sering terbalik. Keterkaitan: menjadi daftar isi hidup Bab 2 sampai Bab 4 dan pratinjau yang diwujudkan penuh pada penurunan masing-masing bab tersebut serta segitiga impedansi Bab 5.

</details>

</details>

<details>
<summary><strong>Bab 2: Impedansi Resistor: Tegangan dan Arus Sefasa</strong></summary>

**Fokus bab:** Menurunkan impedansi resistor dari hukum Ohm fasorial dan menetapkan makna fasa nolnya.

**Capaian bab:** Pembaca mampu menurunkan Z_R = R, menjelaskan ketiadaan pergeseran fasa, dan menghitung arus atau tegangan resistor dalam nilai efektif.

**Batas bab:** Resistor ideal; resistansi parasitik komponen lain dan ketergantungan suhu disinggung di Bab 14 dan tidak dianalisis.

<details>
<summary>A. Penurunan Impedansi Resistor dari Hukum Ohm Bentuk Fasor</summary>

**Brief:** Tujuan: pembaca dapat menurunkan sendiri impedansi resistor dari hubungan waktu dan transformasi fasor. Cakupan: hubungan waktu v_R(t) = R i(t), transformasi kedua ruas menjadi fasor dengan sifat linier Buku 2 Bab 13 subbab A, penyusunan Z_R = V/I = R sebagai bilangan kompleks bersudut nol, contoh menghitung arus pada R = 44 ohm dengan V = 220 ∠ 0° volt efektif sehingga I = 5 ∠ 0° ampere, dan pemeriksaan hasil melalui perkalian balik. Kedalaman: penurunan tiga baris diikuti dua contoh perhitungan penuh dengan satuan dan pemeriksaan dimensi. Notasi: R dalam ohm, V dalam volt efektif, I dalam ampere efektif; Z_R ditulis R + j0 untuk menegaskan bentuk kompleksnya. Asumsi dan batas: resistor linier dan nilainya tetap terhadap frekuensi; pada frekuensi sangat tinggi efek parasitik muncul dan dirujuk ke Bab 14. Kesalahan umum: merasa penurunan ini sepele lalu melewatinya padahal pola penurunan yang sama dipakai untuk induktor dan kapasitor. Keterkaitan: memakai sifat transformasi Buku 2 Bab 13 dan menjadi pola bagi penurunan Bab 3 subbab B dan Bab 4 subbab B; contoh 44 ohm menyambung kasus pemanas Buku 1 Bab 16.

</details>

<details>
<summary>B. Sudut Fasa Nol dan Makna Tegangan-Arus yang Sefasa</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan makna fisis dan grafis sudut impedansi nol pada resistor. Cakupan: pernyataan bahwa tegangan dan arus resistor mencapai puncak dan titik nol pada saat yang sama, penggambaran diagram fasor V_R dan I_R yang berimpit arah, penghubungan dengan daya sesaat resistor yang selalu positif pada Buku 1 Bab 13 subbab B, makna sefasa sebagai tanda seluruh energi diserahkan menjadi kalor tanpa penyimpanan, dan latihan menggambar diagram fasor dua kasus resistor berbeda nilai. Kedalaman: penjelasan makna dengan dua sketsa diagram fasor dan rujukan silang perilaku daya. Notasi: sudut 0 derajat ditulis eksplisit pada kedua fasor; besar fasor dalam volt dan ampere efektif. Asumsi dan batas: kelinearan resistor menjamin sudut tetap nol pada semua amplitudo dan frekuensi; komponen nyata dapat menyimpang kecil yang dirujuk Bab 14. Kesalahan umum: mengira sefasa berarti kedua gelombang identik padahal amplitudonya berbeda sesuai nilai R. Keterkaitan: menyambung Buku 1 Bab 13 dan Buku 2 Bab 12 subbab A; kontras 90 derajatnya hadir pada Bab 3 subbab D dan Bab 4 subbab D serta menjadi titik nol skala sifat rangkaian Bab 12 subbab C.

</details>

<details>
<summary>C. Impedansi Resistor yang Tidak Bergantung Frekuensi</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dan memanfaatkan sifat impedansi resistor yang datar terhadap frekuensi. Cakupan: pernyataan Z_R = R untuk semua ω dalam model ideal, perbandingan dengan L dan C yang impedansinya berubah terhadap frekuensi sebagai pratinjau Bab 8 dan Buku 8, implikasi bahwa resistor tidak menggeser fasa pada frekuensi berapa pun, contoh perhitungan arus resistor pada dua frekuensi berbeda dengan hasil sama, dan catatan batas model pada frekuensi sangat tinggi. Kedalaman: dua contoh perbandingan frekuensi dengan pembahasan implikasinya satu paragraf. Notasi: ω₁ dan ω₂ dalam rad/s untuk dua kasus frekuensi; R dalam ohm tetap; arus hasil dalam ampere efektif. Asumsi dan batas: kedataran berlaku pada model ideal; pada frekuensi radio induktansi kawat dan kapasitansi antar lilitan resistor nyata mulai berperan dan dirujuk Bab 14 subbab C. Kesalahan umum: mengira pada arus searah resistor berubah menjadi nol ohm atau tak hingga. Keterkaitan: menjadi pembanding tetap bagi Bab 3 subbab C dan Bab 4 subbab E serta dasar pemahaman mengapa filter memerlukan L atau C pada Buku 8 Bab 1 subbab B.

</details>

<details>
<summary>D. Diagram Fasor Tegangan dan Arus pada Resistor</summary>

**Brief:** Tujuan: pembaca dapat menggambar dan membaca diagram fasor resistor sebagai diagram paling sederhana yang menjadi kerangka diagram rangkaian gabungan. Cakupan: prosedur menggambar I_R sebagai referensi sepanjang sumbu real, V_R yang berimpit dengannya sepanjang R kali lebih panjang, contoh rangkaian seri resistor dan sumber yang diagramnya dimulai dari kasus ini, pelabelan panjang panah dengan nilai efektif beserta satuannya, dan latihan menggambar tiga kasus dengan nilai berbeda. Kedalaman: tiga latihan gambar lengkap dengan skala yang dinyatakan dan pembacaan rasio panjang sebagai verifikasi R. Notasi: panjang panah sebanding modulus fasor dalam volt dan ampere; skala gambar dinyatakan eksplisit misalnya 1 cm sama dengan 50 volt. Asumsi dan batas: gambar berlaku untuk keadaan tunak; proporsi panjang wajib benar agar diagram berfungsi sebagai alat periksa seperti diajarkan Buku 2 Bab 12 subbab B. Kesalahan umum: menggambar V_R dan I_R dengan skala satuan berbeda tanpa penyesuaian sehingga rasio visual menyesatkan. Keterkaitan: menyambung Buku 2 Bab 12 dan menjadi batu pertama diagram fasor rangkaian seri Bab 7 subbab C dan rangkaian paralel Bab 8 subbab C.

</details>

<details>
<summary>E. Contoh Perhitungan Resistor dengan Nilai Efektif dan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan resistor AC lengkap dalam nilai efektif pada kasus peralatan nyata. Cakupan: kasus setrika listrik 220 volt 440 watt yang hambatan kerjanya dihitung 110 ohm dari P = V²/R sebagai pengait Buku 1 Bab 16, arus efektif 2 ampere dan arus puncaknya, persamaan waktu v(t) dan i(t) yang sefasa, daya sesaat maksimum 2P dan rata-ratanya 440 watt sebagai pengulangan, serta pemeriksaan seluruh hasil dengan dimensi. Kedalaman: satu kasus penuh enam langkah berangka dengan satuan pada tiap langkah dan verifikasi silang antar langkah. Notasi: V dan I efektif dalam volt dan ampere, Vm dan Im puncak dalam satuan sama, P dalam watt, R dalam ohm; faktor √2 dinyatakan setiap konversi. Asumsi dan batas: nilai 110 ohm adalah hambatan panas saat bekerja; hambatan dingin berbeda dan disinggung sebagai sifat nyata elemen pemanas tanpa dihitung; daya formal dibahas tuntas Buku 5. Kesalahan umum: memakai hambatan dingin hasil ukur multimeter untuk menghitung arus kerja sehingga hasil meleset. Keterkaitan: merangkum Bab 2 dan menyambung kasus Buku 1 Bab 16 subbab C; perhitungan daya lengkapnya menjadi milik Buku 5 Bab 8 subbab A.

</details>

</details>

<details>
<summary><strong>Bab 3: Impedansi Induktor Z = jωL</strong></summary>

**Fokus bab:** Menurunkan impedansi induktor dari hubungan tegangan-arusnya dan menetapkan perilaku reaktansi induktif terhadap frekuensi.

**Capaian bab:** Pembaca mampu menurunkan Z_L = jωL, menghitung X_L pada frekuensi kerja, dan menjelaskan makna tegangan mendahului arus 90 derajat.

**Batas bab:** Induktor ideal; resistansi lilitan dan perilaku frekuensi tinggi milik Bab 14; energi dan kopling magnetik milik Buku 9.

<details>
<summary>A. Relasi Tegangan-Arus Induktor di Domain Waktu</summary>

**Brief:** Tujuan: pembaca dapat menuliskan dan menafsirkan hubungan waktu tegangan-arus induktor sebelum ditransformasikan. Cakupan: pernyataan v_L(t) = L di/dt dengan makna tiap lambang dan satuannya, tafsiran bahwa tegangan muncul hanya ketika arus berubah, akibat arus konstan membuat tegangan nol sehingga induktor ideal hubung singkat pada DC, contoh menghitung v_L sesaat dari fungsi arus sinusoidal dengan penurunan trigonometri, dan pengamatan bahwa hasil penurunan adalah kosinus yaitu sinus yang bergeser 90 derajat. Kedalaman: satu contoh penurunan trigonometri penuh dari i(t) ke v_L(t) yang memperlihatkan lahirnya pergeseran fasa. Notasi: L dalam henry, i dalam ampere, v_L dalam volt, t dalam sekon; pemeriksaan dimensi henry kali ampere per sekon sama dengan volt ditunjukkan sekali. Asumsi dan batas: induktor linier dengan L tetap; inti jenuh membuat L bergantung arus dan berada di luar cakupan yang dirujuk ke berkas Transformator dan Mesin Listrik. Kesalahan umum: menuliskan v = L i tanpa turunan sehingga seluruh perilaku dinamis hilang. Keterkaitan: menyambung pengamatan kualitatif Buku 1 Bab 14 subbab A dan menjadi bahan transformasi subbab B; sifat turunannya adalah penerapan langsung Buku 2 Bab 14 subbab A.

</details>

<details>
<summary>B. Transformasi ke Domain Fasor yang Menghasilkan Z = jωL</summary>

**Brief:** Tujuan: pembaca dapat menurunkan impedansi induktor melalui transformasi fasor hubungan waktunya. Cakupan: transformasi v_L = L di/dt menjadi V = L(jωI) memakai aturan turunan Buku 2 Bab 14 subbab A, penyusunan Z_L = V/I = jωL, pembacaan hasilnya sebagai modulus ωL dengan sudut +90 derajat, contoh menghitung Z_L untuk L = 0,1 H pada 50 Hz sehingga diperoleh j31,42 ohm atau 31,42 ∠ 90° ohm, dan verifikasi melalui perkalian balik V = Z_L I. Kedalaman: penurunan empat baris diikuti dua contoh angka pada frekuensi berbeda dengan satuan lengkap dan pemeriksaan dimensi. Notasi: Z_L dan X_L dalam ohm, L dalam henry, ω = 2πf dalam rad/s; bentuk jωL dan polar disajikan berdampingan. Asumsi dan batas: penurunan mengandaikan tunak sinusoidal sesuai daftar periksa Buku 2 Bab 15; pada transien hubungan waktu subbab A yang berlaku. Kesalahan umum: menghilangkan faktor j sehingga pergeseran fasa lenyap dari hasil. Keterkaitan: mewujudkan pratinjau Buku 2 Bab 14 subbab D; hasilnya menjadi bahan segitiga impedansi Bab 5, rangkaian seri Bab 7, dan filter Buku 8.

</details>

<details>
<summary>C. Reaktansi Induktif X_L = ωL dan Ketergantungannya pada Frekuensi</summary>

**Brief:** Tujuan: pembaca dapat menghitung reaktansi induktif pada frekuensi mana pun dan menjelaskan tren ketergantungannya. Cakupan: definisi X_L = ωL = 2πfL sebagai bagian imajiner Z_L sesuai konvensi bertanda Buku 1 Bab 12, perhitungan X_L pada tiga frekuensi contoh untuk satu induktor yang sama, penjelasan proporsionalitas lurus terhadap f sehingga induktor makin menghalangi frekuensi tinggi, perilaku batas pada f mendekati nol sebagai hubung singkat dan f sangat tinggi sebagai hampir terbuka, dan contoh penerapan pada coil penghantar dan ballast lampu. Kedalaman: tiga perhitungan frekuensi lengkap dengan pembahasan tren dan dua perilaku batas. Notasi: X_L dalam ohm bertanda positif, f dalam hertz, L dalam henry dan milihenry dengan konversi eksplisit; satuan hasil diperiksa dimensinya sebagai hertz kali henry sama dengan ohm. Asumsi dan batas: model ideal mengabaikan resistansi lilitan dan kapasitansi parasitik; batas keberlakuannya dirujuk Bab 14 subbab A dan C. Kesalahan umum: memakai L dalam milihenry langsung ke rumus tanpa konversi ke henry. Keterkaitan: menyambung subbab B dan menjadi lawan pasangan X_C pada Bab 4 subbab C; ketergantungan frekuensi ini menjadi jantung kerja filter lolos atas dan tolak pita Buku 8 serta resonansi Buku 7.

</details>

<details>
<summary>D. Tegangan Mendahului Arus 90 Derajat dan Makna Fisisnya</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan sudut +90 derajat impedansi induktor sebagai pernyataan tegangan mendahului arus beserta makna fisisnya. Cakupan: pembacaan sudut Z_L = 90 derajat sebagai selisih fasa tegangan dikurangi arus, penggambaran diagram fasor V_L tegak lurus di depan I_L, makna fisis bahwa puncak tegangan terjadi saat arus berubah paling cepat yaitu di titik nol arus, penghubungan dengan penyimpanan energi medan magnet Buku 1 Bab 14 subbab E, dan latihan menggambar diagram fasor dua kasus induktor berbeda frekuensi. Kedalaman: penjelasan makna fisis dua paragraf dengan dua sketsa diagram fasor berskala. Notasi: sudut 90 derajat atau π/2 radian eksplisit; V_L dalam volt dan I_L dalam ampere efektif pada sketsa. Asumsi dan batas: hubungan 90 derajat eksak hanya untuk induktor ideal; resistansi lilitan nyata menggeser sudut menjadi sedikit di bawah 90 derajat yang dihitung Bab 14 subbab A. Kesalahan umum: membalik pernyataan menjadi arus mendahului tegangan pada indutor. Keterkaitan: mengonfirmasi pengamatan kualitatif Buku 1 Bab 14 subbab A dan menjadi kontras cermin Bab 4 subbab D; sudut ini menentukan sifat induktif rangkaian pada Bab 12 subbab A dan faktor daya tertinggal Buku 5 Bab 7 subbab B.

</details>

<details>
<summary>E. Perilaku Induktor pada Arus Searah dan pada Frekuensi Sangat Tinggi</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dua perilaku batas induktor dan memakainya untuk pemeriksaan kewajaran hasil. Cakupan: perilaku DC dengan ω = 0 sehingga Z_L = 0 dan induktor ideal menjadi hubung singkat pada keadaan tunak DC, perilaku frekuensi sangat tinggi dengan Z_L menuju tak hingga sehingga induktor menahan perubahan cepat, pemakaian kedua batas sebagai alat periksa hasil perhitungan reaktansi, contoh transisi perilaku dari 0 Hz ke 50 Hz ke 100 kHz untuk L = 10 mH, dan kaitan perilaku ini dengan fungsi choke penyekat frekuensi. Kedalaman: empat titik frekuensi dihitung lengkap lalu dirangkai menjadi kurva verbal tren X_L terhadap f. Notasi: L = 10 mH dikonversi eksplisit ke 0,01 H; f dalam hertz sampai kilohertz; X_L dalam ohm dan kiloohm dengan satuan dinyatakan. Asumsi dan batas: pada frekuensi sangat tinggi kapasitansi antar lilitan membuat induktor nyata justru beresonansi dan berperilaku kapasitif; batas model ini ditandai dan dirujuk Bab 14 subbab C. Kesalahan umum: menganggap induktor terbuka pada DC atau hubung singkat pada frekuensi tinggi secara terbalik. Keterkaitan: menyambung Bab 3 subbab C dan menjadi alat periksa pada Bab 8 dan Buku 8 Bab 1; perilaku choke-nya dipakai pada reaktor Buku 6 Bab 13 dan filter Buku 8 Bab 9 subbab E.

</details>

<details>
<summary>F. Contoh Perhitungan Reaktansi Induktor 50 Hz dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan induktor pada frekuensi jaringan secara lengkap sebagai latihan baku. Cakupan: kasus ballast lampu tabung dengan L = 1,2 H pada jaringan 220 volt 50 Hz, perhitungan ω = 100π rad/s sekitar 314,16 rad/s, perhitungan X_L = ωL sekitar 377 ohm, perhitungan arus efektif bila ballast dianggap murni induktif sekitar 0,584 ampere dengan sudut arus tertinggal 90 derajat, penulisan persamaan waktu i(t), dan pemeriksaan kewajaran bahwa arus ini jauh lebih kecil daripada arus resistor bernilai sama. Kedalaman: satu kasus penuh enam langkah dengan satuan pada tiap angka, pemeriksaan dimensi per langkah, dan satu paragraf tafsiran hasil. Notasi: L dalam henry, ω dalam rad/s, X_L dalam ohm, I dalam ampere efektif dan Im dalam ampere puncak; sudut dinyatakan derajat pada hasil fasor. Asumsi dan batas: ballast dianggap induktor murni tanpa resistansi lilitan sebagai penyederhanaan latihan; koreksi model nyata ditugaskan sebagai latihan lanjutan merujuk Bab 14 subbab A. Kesalahan umum: melaporkan arus tanpa menyatakan sudut fasanya sehingga informasi tertinggal 90 derajat hilang. Keterkaitan: merangkum Bab 3 seluruhnya; kasus sejenis dengan resistansi lilitan dikerjakan ulang pada Bab 14 subbab A dan Bab 7 subbab E serta menjadi beban contoh resonansi Buku 7 Bab 10.

</details>

</details>

<details>
<summary><strong>Bab 4: Impedansi Kapasitor Z = 1/(jωC)</strong></summary>

**Fokus bab:** Menurunkan impedansi kapasitor dari hubungan tegangan-arusnya dan menetapkan perilaku reaktansi kapasitif terhadap frekuensi.

**Capaian bab:** Pembaca mampu menurunkan Z_C = 1/(jωC), menghitung X_C bertanda negatif, dan menjelaskan makna arus mendahului tegangan 90 derajat.

**Batas bab:** Kapasitor ideal; ESR dan induktansi parasitik milik Bab 14; energi medan listrik telah dibahas Buku 1 Bab 14 dan tidak diulang.

<details>
<summary>A. Relasi Tegangan-Arus Kapasitor di Domain Waktu</summary>

**Brief:** Tujuan: pembaca dapat menuliskan dan menafsirkan hubungan waktu arus-tegangan kapasitor sebelum transformasi fasor. Cakupan: pernyataan i_C(t) = C dv/dt dengan makna tiap lambang dan satuannya, tafsiran bahwa arus mengalir hanya ketika tegangan berubah, akibat tegangan konstan membuat arus nol sehingga kapasitor ideal terbuka pada DC, contoh menghitung i_C sesaat dari fungsi tegangan sinusoidal dengan penurunan trigonometri, dan pengamatan lahirnya pergeseran 90 derajat dengan arus di depan. Kedalaman: satu contoh penurunan penuh dari v(t) ke i_C(t) yang memperlihatkan arus mendahului. Notasi: C dalam farad dan mikrofarad dengan konversi eksplisit, v dalam volt, i_C dalam ampere, t dalam sekon; pemeriksaan dimensi farad kali volt per sekon sama dengan ampere ditunjukkan. Asumsi dan batas: kapasitor linier tanpa arus bocor; bocor dan ESR elemen nyata dirujuk Bab 14 subbab B. Kesalahan umum: menukar peran turunan sehingga menuliskan v = C di/dt yang merupakan rumus induktor dengan lambang tertukar. Keterkaitan: menyambung Buku 1 Bab 14 subbab C dan menjadi bahan transformasi subbab B; pola penurunannya cermin dari Bab 3 subbab A.

</details>

<details>
<summary>B. Transformasi ke Domain Fasor yang Menghasilkan Z = 1/(jωC)</summary>

**Brief:** Tujuan: pembaca dapat menurunkan impedansi kapasitor melalui transformasi fasor hubungan waktunya. Cakupan: transformasi i_C = C dv/dt menjadi I = C(jωV) memakai aturan Buku 2 Bab 14 subbab A, penyusunan Z_C = V/I = 1/(jωC), perapian bentuk dengan mengalikan −j/−j sehingga Z_C = −j/(ωC), pembacaan sebagai modulus 1/(ωC) dengan sudut −90 derajat, contoh menghitung Z_C untuk C = 100 µF pada 50 Hz sehingga diperoleh sekitar −j31,83 ohm atau 31,83 ∠ −90° ohm, dan verifikasi perkalian balik. Kedalaman: penurunan lima baris termasuk perapian bentuk diikuti dua contoh angka pada frekuensi berbeda. Notasi: C dikonversi ke farad sebelum dihitung, ω dalam rad/s, Z_C dalam ohm; kesetaraan 1/j = −j dinyatakan eksplisit sebagai alat perapian yang dipakai seluruh seri. Asumsi dan batas: penurunan sah untuk tunak sinusoidal; pada penyalaan pertama kapasitor menarik arus transien besar yang dibahas praktis pada Buku 6 Bab 6 subbab B. Kesalahan umum: lupa bahwa 1/j sama dengan −j sehingga tanda sudut terbalik menjadi +90 derajat. Keterkaitan: mewujudkan pratinjau Buku 2 Bab 14 subbab D; hasilnya menjadi bahan Bab 5, Bab 8, prinsip kapasitor koreksi Buku 6, dan resonansi Buku 7.

</details>

<details>
<summary>C. Reaktansi Kapasitif X_C = −1/(ωC) dan Tanda Negatifnya</summary>

**Brief:** Tujuan: pembaca dapat menghitung reaktansi kapasitif sesuai konvensi bertanda seri dan menjelaskan makna tanda negatifnya. Cakupan: definisi X_C = −1/(ωC) sebagai bagian imajiner Z_C sesuai konvensi reaktansi bertanda yang ditetapkan Buku 1 Bab 12 subbab B dan diulang Bab 5 subbab A buku ini, perhitungan X_C pada tiga frekuensi untuk satu kapasitor, tren berbanding terbalik dengan f sehingga kapasitor makin menghambat frekuensi rendah, perilaku batas DC sebagai terbuka dan frekuensi tinggi sebagai hampir hubung singkat, dan contoh penerapan pada kapasitor kopling dan kapasitor koreksi. Kedalaman: tiga perhitungan frekuensi lengkap dengan dua perilaku batas dan pembahasan tren. Notasi: X_C dalam ohm selalu bertanda negatif pada konvensi ini, C dalam farad dengan konversi mikrofarad eksplisit, f dalam hertz; beberapa buku teks menulis besar positif dan perbedaan konvensi dinyatakan terbuka. Asumsi dan batas: model ideal tanpa ESR dan induktansi parasitik; batas frekuensi atas keberlakuan dirujuk Bab 14 subbab B dan C. Kesalahan umum: mencampur konvensi bertanda dengan konvensi besar positif dalam satu perhitungan sehingga tanda X total kacau. Keterkaitan: menjadi pasangan cermin Bab 3 subbab C; penjumlahan X_L dan X_C bertanda inilah yang menghasilkan resonansi Buku 7 Bab 2 subbab A dan sifat rangkaian Bab 12 subbab B.

</details>

<details>
<summary>D. Arus Mendahului Tegangan 90 Derajat dan Makna Fisisnya</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan sudut −90 derajat impedansi kapasitor sebagai arus mendahului tegangan beserta makna fisisnya. Cakupan: pembacaan sudut Z_C = −90 derajat sebagai tegangan tertinggal arus, penggambaran diagram fasor I_C di depan V_C, makna fisis bahwa arus pengisian maksimum justru saat tegangan masih nol dan berhenti saat tegangan puncak, penghubungan dengan penyimpanan energi medan listrik Buku 1 Bab 14 subbab E, jembatan ingatan arus leading pada kapasitor, dan latihan menggambar dua diagram fasor kasus kapasitor. Kedalaman: penjelasan makna fisis dua paragraf dengan dua sketsa diagram berskala dan satu jembatan ingatan. Notasi: sudut −90 derajat eksplisit; V_C dalam volt dan I_C dalam ampere efektif pada sketsa berskala dinyatakan. Asumsi dan batas: hubungan eksak untuk kapasitor ideal; ESR nyata menggeser sudut sedikit ke arah nol yang dihitung Bab 14 subbab B. Kesalahan umum: menyatakan tegangan mendahului arus pada kapasitor karena tertukar dengan induktor. Keterkaitan: menjadi cermin Bab 3 subbab D dan penentu sifat kapasitif rangkaian Bab 12 subbab B; makna mendahului ini menjadi dasar faktor daya leading Buku 5 Bab 7 subbab C dan prinsip kapasitor koreksi Buku 6 Bab 4.

</details>

<details>
<summary>E. Perilaku Kapasitor pada Arus Searah dan pada Frekuensi Sangat Tinggi</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dua perilaku batas kapasitor dan memakainya sebagai alat periksa kewajaran. Cakupan: perilaku DC tunak dengan ω = 0 sehingga |Z_C| tak hingga dan kapasitor ideal terbuka, perilaku frekuensi sangat tinggi dengan |Z_C| menuju nol sehingga kapasitor menjadi jalur lolos, transisi perilaku yang dihitung pada empat titik frekuensi untuk C = 1 µF, pemakaian kedua batas untuk memeriksa hasil perhitungan rangkaian campuran, dan kaitan perilaku dengan fungsi kapasitor kopling dan kapasitor tapis. Kedalaman: empat titik frekuensi dihitung lengkap lalu dirangkai menjadi tren verbal |Z_C| terhadap f yang dikontraskan dengan tren Bab 3 subbab E. Notasi: C = 1 µF dikonversi eksplisit ke 10⁻⁶ F; f dari 0 Hz sampai 1 MHz; |Z_C| dalam ohm sampai megaohm dengan satuan dinyatakan. Asumsi dan batas: pada frekuensi sangat tinggi induktansi parasitik kaki dan pelat membuat kapasitor nyata beresonansi lalu bersifat induktif; batas ini ditandai dan dirujuk Bab 14 subbab B dan C. Kesalahan umum: menganggap kapasitor lolos pada DC atau menghambat total pada frekuensi tinggi secara terbalik. Keterkaitan: menjadi cermin Bab 3 subbab E dan alat periksa Bab 8 serta dasar kerja filter lolos bawah dan lolos atas Buku 8 Bab 8 dan Bab 9.

</details>

<details>
<summary>F. Contoh Perhitungan Reaktansi Kapasitor 50 Hz dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan kapasitor pada frekuensi jaringan secara lengkap sebagai latihan baku pasangan Bab 3. Cakupan: kasus kapasitor koreksi kecil C = 50 µF pada jaringan 220 volt 50 Hz, perhitungan X_C = −1/(ωC) sekitar −63,66 ohm, perhitungan arus efektif sekitar 3,46 ampere dengan sudut mendahului 90 derajat, penulisan persamaan waktu i(t) dan v(t), perhitungan daya sesaat yang berganti tanda dengan rata-rata nol sebagai konfirmasi Buku 1 Bab 14, dan pemeriksaan kewajaran bahwa kapasitor besar menarik arus besar tanpa daya aktif. Kedalaman: satu kasus penuh enam langkah dengan satuan tiap angka, pemeriksaan dimensi per langkah, dan tafsiran hasil dua kalimat. Notasi: C dalam farad hasil konversi, X_C dalam ohm bertanda negatif, I dalam ampere efektif, sudut derajat; daya dalam watt dengan nilai rata-rata nol dinyatakan eksplisit. Asumsi dan batas: kapasitor ideal tanpa ESR; arus 3,46 ampere tanpa daya aktif ini justru fenomena yang dimanfaatkan koreksi faktor daya Buku 6 dan dibatasi risikonya oleh reaktor Buku 11 Bab 13. Kesalahan umum: melaporkan besar arus saja tanpa sudut fasa sehingga sifat mendahului hilang dari catatan. Keterkaitan: merangkum Bab 4 dan menjadi cermin contoh Bab 3 subbab F; kasus ini dilanjutkan sebagai kapasitor koreksi sesungguhnya pada Buku 6 Bab 5 subbab E.

</details>

</details>

<details>
<summary><strong>Bab 5: Reaktansi, Resistansi, dan Segitiga Impedansi</strong></summary>

**Fokus bab:** Menyatukan resistansi dan reaktansi ke dalam satu bilangan impedansi beserta geometri segitiganya.

**Capaian bab:** Pembaca mampu berpindah antara bentuk kartesius dan polar impedansi, menggambar segitiga impedansi, dan membaca besar serta sudut dari komponen.

**Batas bab:** Impedansi satu pintu gabungan seri R-L-C; admitansi sebagai kebalikannya milik Bab 6; reduksi rangkaian milik Bab 7 sampai Bab 9.

<details>
<summary>A. Bentuk Kartesius Impedansi Z = R + jX</summary>

**Brief:** Tujuan: pembaca dapat menuliskan setiap impedansi dalam bentuk kartesius dan mengidentifikasi kedua komponennya. Cakupan: bentuk umum Z = R + jX dengan R resistansi sebagai bagian real dan X reaktansi sebagai bagian imajiner, penegasan ulang konvensi reaktansi bertanda seri yang ditetapkan Buku 1 Bab 12 subbab B yaitu X_L = ωL bernilai positif, X_C = −1/(ωC) bernilai negatif, dan X = Im(Z) sebagai bagian imajiner impedansi, sehingga X total = X_L + X_C dapat positif, negatif, atau nol, contoh menyusun Z dari data R = 30 ohm, L = 0,1 H, C = 100 µF pada 50 Hz, pemeriksaan satuan kedua komponen yang wajib sama-sama ohm, dan latihan menulis Z tiga kombinasi elemen. Kedalaman: satu contoh penyusunan lengkap dari data komponen diikuti tiga latihan kombinasi. Notasi: R dan X dalam ohm, X bertanda sesuai konvensi; pengulangan konvensi ini adalah yang kedua dan terakhir sesuai keputusan verifikasi kerangka sehingga penulis naskah tidak tergelincir ke konvensi besar positif. Asumsi dan batas: bentuk kartesius mengandaikan frekuensi tunggal tertentu; setiap perubahan frekuensi mengubah X dan menuntut penyusunan ulang. Kesalahan umum: memasukkan X_C positif lalu mengurangkannya manual sehingga rawan salah tanda ganda. Keterkaitan: menyatukan Bab 2 sampai Bab 4 menjadi satu bentuk kerja; bentuk ini menjadi bahan konversi subbab C dan D serta admitansi Bab 6 dan seluruh analisis Buku 4.

</details>

<details>
<summary>B. Reaktansi Total sebagai Gabungan Efek Induktor dan Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat menghitung reaktansi total gabungan beberapa induktor dan kapasitor pada satu frekuensi. Cakupan: penjumlahan aljabar X = ΣX_L + ΣX_C dengan tanda masing-masing, contoh gabungan dua induktor dan satu kapasitor pada 50 Hz dengan perhitungan per elemen lebih dahulu, tiga kemungkinan tanda hasil yaitu positif netral-induktif, negatif kapasitif, dan nol resistif murni, makna kasus nol sebagai kondisi resonansi yang dipelajari tuntas nanti, dan latihan tiga gabungan dengan kunci. Kedalaman: satu contoh penuh tiga elemen diikuti tiga latihan gabungan. Notasi: tiap X elemen dalam ohm bertanda; indeks elemen dipakai konsisten; hasil total diperiksa satuannya ohm. Asumsi dan batas: seluruh elemen seri pada frekuensi sama; gabungan paralel tidak dijumlahkan begini dan menjadi topik Bab 8 melalui admitansi. Kesalahan umum: menjumlahkan besar reaktansi tanpa tanda lalu baru memberi tanda di akhir sehingga kasus saling meniadakan terlewat. Keterkaitan: memakai Bab 3 subbab C dan Bab 4 subbab C; kasus X total nol menjadi pintu resonansi seri Buku 7 Bab 2 dan syarat faktor daya satu Buku 6.

</details>

<details>
<summary>C. Besar Impedansi |Z| = √(R² + X²)</summary>

**Brief:** Tujuan: pembaca dapat menghitung besar impedansi dari komponen resistansi dan reaktansinya. Cakupan: rumus |Z| = √(R² + X²) sebagai teorema Pythagoras bidang kompleks sesuai Buku 2 Bab 3 subbab C, contoh menghitung |Z| untuk R = 30 ohm dan X = 40 ohm menjadi 50 ohm, contoh kasus X negatif yang kuadratnya tetap positif, tafsiran |Z| sebagai rasio Vrms terhadap Irms yang terukur, dan latihan empat perhitungan termasuk satu dari data tegangan dan arus. Kedalaman: empat latihan perhitungan dengan satu pemeriksaan balik melalui data ukur. Notasi: |Z| dalam ohm tak pernah negatif; komponen R dan X dalam ohm bertanda; hubungan |Z| = V/I dinyatakan sebagai definisi operasional pembanding. Asumsi dan batas: rumus berlaku pada frekuensi tunggal karena X bergantung frekuensi; |Z| bukan jumlah aritmetik R + X dan kesalahan ini dijadikan peringatan. Kesalahan umum: menghitung |Z| sebagai R + X atau R + |X| secara aritmetik. Keterkaitan: menyambung modulus Buku 2 Bab 3 dan menjadi sisi miring segitiga subbab E; perhitungan arus efektif dari |Z| dipakai Bab 7 subbab E dan Bab 13 serta seluruh Buku 4.

</details>

<details>
<summary>D. Sudut Impedansi melalui Arcus Tangens Rasio X terhadap R</summary>

**Brief:** Tujuan: pembaca dapat menghitung sudut impedansi dengan koreksi kuadran yang benar dan menafsirkan tandanya. Cakupan: rumus θ = arctan(X/R) dengan prosedur koreksi kuadran Buku 2 Bab 4 subbab C, contoh θ untuk R = 30 dan X = 40 menjadi sekitar 53,13 derajat, contoh X negatif menjadi sudut negatif, kasus R = 0 dengan sudut ±90 derajat, tafsiran tanda sudut sebagai sifat induktif atau kapasitif pratinjau Bab 12, dan latihan empat perhitungan sudut dengan pemeriksaan kuadran. Kedalaman: empat latihan lengkap dengan tafsiran tanda setiap hasil. Notasi: θ dalam derajat sebagai penyajian baku; rasio X/R tak bersatuan; rentang hasil −90 sampai 90 derajat untuk R positif dijelaskan alasannya. Asumsi dan batas: R positif selalu pada elemen pasif tanpa sumber; kasus R negatif muncul hanya pada rangkaian ekivalen tertentu Buku 4 Bab 10 dan tidak dibahas di sini. Kesalahan umum: menghitung arctan tanpa memeriksa tanda R sehingga kasus R negatif salah kuadran. Keterkaitan: menyambung konversi Buku 2 Bab 4 dan menjadi sudut segitiga subbab E; tafsiran tandanya menjadi materi Bab 12 serta sudut faktor daya Buku 5 Bab 6 dan Bab 7.

</details>

<details>
<summary>E. Segitiga Impedansi sebagai Visualisasi Hubungan R, X, dan |Z|</summary>

**Brief:** Tujuan: pembaca dapat menggambar segitiga impedansi dan memakainya sebagai alat hafalan visual dan pemeriksaan. Cakupan: konstruksi segitiga dengan sisi mendatar R, sisi tegak X bertanda, dan sisi miring |Z|, penggambaran dua segitiga untuk X positif dan X negatif, pembacaan sudut θ di antara R dan |Z|, kemiripan bentuk dengan segitiga daya yang akan datang dan segitiga tegangan rangkaian seri, serta latihan menggambar segitiga dari tiga data impedansi berbeda. Kedalaman: tiga latihan gambar berskala dengan pembacaan besar dan sudut dari gambar sebagai verifikasi perhitungan. Notasi: skala gambar dinyatakan ohm per sentimeter; sisi bertanda digambar ke atas untuk positif dan ke bawah untuk negatif; label lengkap pada tiap sisi. Asumsi dan batas: segitiga adalah alat bantu visual; hasil hitung aljabar tetap pemutus akhir; kesamaan bentuk dengan segitiga daya bukan kesamaan besaran dan dinyatakan agar tidak dirancukan. Kesalahan umum: menggambar sisi X tanpa arah tanda sehingga sudut terbaca selalu positif. Keterkaitan: menyatukan subbab C dan D secara visual; kembarannya sebagai segitiga tegangan muncul Bab 7 subbab D dan sebagai segitiga daya pada Buku 5 Bab 6 subbab A.

</details>

<details>
<summary>F. Latihan Konversi Bentuk Kartesius dan Polar Impedansi</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan paket latihan konversi dua arah impedansi sebagai keterampilan inti hitungan rangkaian AC. Cakupan: sepuluh latihan konversi dua arah memakai angka teknik nyata seperti 30 + j40 ohm, 50 ∠ −53,13° ohm, −j63,66 ohm, dan 100 ∠ 0° ohm; kewajiban menyatakan tanda X sesuai konvensi bertanda; pemeriksaan mandiri melalui segitiga dan kuadran; pencatatan ketelitian dua desimal; dan penelusuran kesalahan pribadi ke subbab penyebab di Bab 5 atau Buku 2 Bab 4. Kedalaman: paket sepuluh latihan dengan kunci dua tahap dan penandaan tiga butir tersulit. Notasi: seluruh hasil dalam ohm; bentuk polar bersudut derajat eksplisit; konversi memakai prosedur Buku 2 Bab 4 subbab A sampai D. Asumsi dan batas: latihan mengandaikan frekuensi tertentu telah menghasilkan angka R dan X; perhitungan dari L dan C pada frekuensi tertentu menjadi latihan Bab 3 dan Bab 4 serta Bab 13. Kesalahan umum: lalai koreksi kuadran pada kasus bagian real positif dengan imajiner negatif sehingga sudut tertulis positif. Keterkaitan: memantapkan Bab 5 sebagai keterampilan rutin; paket ini menjadi prasyarat kelancaran Bab 7 sampai Bab 13, analisis Buku 4, dan perhitungan daya Buku 5.

</details>

</details>
<details>
<summary><strong>Bab 6: Admitansi, Konduktansi, dan Suseptansi</strong></summary>

**Fokus bab:** Menetapkan admitansi sebagai kebalikan impedansi beserta komponen-komponennya sebagai alat kerja rangkaian paralel.

**Capaian bab:** Pembaca mampu menghitung Y dari Z dan sebaliknya, mengidentifikasi konduktansi dan suseptansi, serta memilih besaran yang tepat per topologi.

**Batas bab:** Alat kebalikan dan komponennya; penerapan pada gabungan paralel milik Bab 8 dan analisis node Buku 4.

<details>
<summary>A. Definisi Admitansi sebagai Kebalikan Impedansi dan Satuan Siemens</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan admitansi dan menghitungnya dari impedansi dengan satuan yang benar. Cakupan: definisi Y = 1/Z sebagai kemudahan mengalirkan arus berlawanan dengan impedansi sebagai penghambatannya, satuan siemens dengan lambang S dan sejarahnya sebagai mho, contoh menghitung Y dari Z = 30 + j40 ohm melalui rasionalisasi konjugat menjadi 0,012 − j0,016 S, hubungan hukum Ohm fasorial bentuk admitansi I = V Y, dan latihan empat konversi Z ke Y. Kedalaman: satu contoh penuh dengan rasionalisasi diikuti empat latihan konversi dengan kunci. Notasi: Y dalam siemens, Z dalam ohm; rasionalisasi memakai konjugat sesuai Buku 2 Bab 6 subbab C dan Bab 7 subbab D; pemeriksaan dimensi 1 per ohm dinyatakan. Asumsi dan batas: admitansi bukan kebalikan aritmetik per komponen pada gabungan seri sehingga tidak boleh dihitung komponen demi komponen lalu dijumlah; peringatan ini menjadi pintu Bab 8. Kesalahan umum: menghitung Y = 1/R + 1/(jX) secara sembarangan dari bagian-bagian Z. Keterkaitan: menyambung konjugat Buku 2 Bab 7 dan segitiga impedansi Bab 5; admitansi menjadi besaran utama Bab 8 subbab A dan analisis node fasor Buku 4 Bab 3 subbab C.

</details>

<details>
<summary>B. Konduktansi sebagai Bagian Real Admitansi</summary>

**Brief:** Tujuan: pembaca dapat mengidentifikasi dan menghitung konduktansi dari admitansi maupun impedansi. Cakupan: definisi G = Re(Y) dalam siemens, rumus G = R/(R² + X²) dari hasil rasionalisasi, kasus khusus rangkaian tanpa reaktansi dengan G = 1/R, contoh menghitung G untuk dua impedansi berbeda, dan tafsiran G sebagai bagian yang berkaitan dengan penyerapan daya aktif yang dibahas tuntas nanti. Kedalaman: dua contoh perhitungan lengkap dengan pembahasan kasus khusus dan pratinjau tafsiran daya. Notasi: G dalam siemens, R dan X dalam ohm; rumus G diturunkan sekali dari rasionalisasi agar bukan hafalan buta. Asumsi dan batas: G bukan sekadar 1/R kecuali X = 0; kekeliruan ini ditegaskan sebagai jebakan utama subbab. Kesalahan umum: menulis G = 1/R untuk rangkaian yang mengandung reaktansi. Keterkaitan: menyambung subbab A dan menjadi komponen persamaan node Buku 4 Bab 3; tafsiran penyerapan dayanya diwujudkan pada daya kompleks Buku 5 Bab 11 dan konduktansi beban gabungan Bab 8.

</details>

<details>
<summary>C. Suseptansi sebagai Bagian Imajiner Admitansi</summary>

**Brief:** Tujuan: pembaca dapat mengidentifikasi dan menghitung suseptansi serta menafsirkan tandanya. Cakupan: definisi B = Im(Y) dalam siemens, rumus B = −X/(R² + X²) dari hasil rasionalisasi, akibat tanda bahwa induktor murni memberi B negatif dan kapasitor murni memberi B positif, contoh menghitung B untuk Z induktif dan Z kapasitif, dan tafsiran B sebagai bagian yang berkaitan dengan pertukaran daya reaktif. Kedalaman: dua contoh perhitungan dengan pembahasan tanda dan tabel perbandingan dilarang sehingga disajikan senarai bernomor. Notasi: B dalam siemens bertanda; X dalam ohm bertanda sesuai konvensi Buku 1 Bab 12; hubungan tanda B berlawanan tanda X dinyatakan eksplisit sebagai ciri yang sering mengejutkan. Asumsi dan batas: pembalikan tanda antara X dan B murni akibat operasi kebalikan bilangan kompleks dan bukan kesalahan; penegasan ini mencegah koreksi tanda yang justru salah. Kesalahan umum: menuliskan B = 1/X atau menyamakan tanda B dengan tanda X. Keterkaitan: menyambung subbab A dan B; suseptansi menjadi alat kerja resonansi paralel Buku 7 Bab 8 subbab A dan admitansi cabang filter Buku 8.

</details>

<details>
<summary>D. Kondisi ketika Admitansi Lebih Praktis daripada Impedansi</summary>

**Brief:** Tujuan: pembaca dapat memilih besaran kerja yang tepat antara impedansi dan admitansi berdasarkan topologi rangkaian. Cakupan: keunggulan admitansi untuk cabang-cabang paralel karena Y total cukup dijumlahkan, keunggulan impedansi untuk elemen seri karena Z total cukup dijumlahkan, contoh satu rangkaian campuran yang menunjukkan perpindahan besaran kerja di tengah penyelesaian, aturan praktis pemilihan sebagai senarai bernomor, dan latihan mengidentifikasi besaran kerja tepat untuk tiga topologi. Kedalaman: tiga latihan identifikasi dengan satu contoh campuran yang memperlihatkan perpindahan Z ke Y. Notasi: Z dalam ohm dan Y dalam siemens pada contoh yang sama; perpindahan ditandai sebagai langkah eksplisit. Asumsi dan batas: kedua besaran setara informasi sehingga pilihan adalah soal efisiensi kerja dan pengurangan peluang galat, bukan kebenaran hasil. Kesalahan umum: memaksakan impedansi pada rangkaian paralel banyak cabang sehingga berulang kali memakai rumus hasil kali dibagi jumlah yang rawan galat. Keterkaitan: menyambung Bab 7 subbab A dan menjadi persiapan Bab 8; aturan pilih ini dipakai lagi pada analisis node versus mesh Buku 4 Bab 7 dan admitansi resonansi paralel Buku 7 Bab 8.

</details>

<details>
<summary>E. Konversi Impedansi ke Admitansi dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan paket latihan konversi Z-Y dua arah pada angka yang meniru komponen nyata. Cakupan: sepuluh latihan dua arah seperti Z = 50 ∠ 53,13° ohm menjadi Y = 0,02 ∠ −53,13° S, Z = −j63,66 ohm menjadi Y = j0,0157 S, dan Z = 100 ohm menjadi Y = 0,01 S; konversi melalui jalur polar sebagai jalan cepat dan jalur kartesius sebagai pemeriksaan; pencatatan hasil dalam kedua bentuk; dan penelusuran galat tanda pada suseptansi. Kedalaman: paket sepuluh latihan dengan kunci dua jalur dan penandaan dua butir penjebak tanda. Notasi: hasil dalam siemens dengan prefiks milisiemens bila kecil; sudut derajat eksplisit; jalur polar memakai aturan bagi Buku 2 Bab 6 subbab D. Asumsi dan batas: latihan angka meniru komponen 50 Hz dari Bab 3 dan Bab 4 agar konteksnya nyata; ketelitian empat desimal untuk siemens yang kecil. Kesalahan umum: kehilangan tanda negatif suseptansi induktif saat berpindah jalur perhitungan. Keterkaitan: memantapkan Bab 6 dan menjadi prasyarat hitung Bab 8, Bab 9, serta resonansi paralel Buku 7 Bab 8 dan Bab 9.

</details>

</details>

<details>
<summary><strong>Bab 7: Gabungan Impedansi Seri</strong></summary>

**Fokus bab:** Menetapkan aturan gabungan seri impedansi beserta pembagian tegangan dan sudut resultannya.

**Capaian bab:** Pembaca mampu menghitung Z total rangkaian seri R-L-C, membagi tegangan secara fasorial, dan menentukan sudut fasa resultan.

**Batas bab:** Hanya gabungan seri; paralel milik Bab 8; campuran milik Bab 9; analisis jaringan umum milik Buku 4.

<details>
<summary>A. Impedansi Total Rangkaian Seri sebagai Jumlah Seluruh Z</summary>

**Brief:** Tujuan: pembaca dapat menghitung impedansi total rangkaian seri dengan menjumlahkan impedansi kompleks tiap elemen. Cakupan: penurunan aturan Z_total = Z₁ + Z₂ + ... dari hukum Kirchhoff tegangan fasor dan arus sama pada semua elemen seri, contoh menjumlahkan R = 30 ohm dengan Z_L = j40 ohm menjadi 30 + j40 ohm atau 50 ∠ 53,13° ohm, penegasan bahwa penjumlahan wajib dalam bentuk kartesius sesuai Buku 2 Bab 5 subbab D, perluasan aturan ke campuran R, L, dan C melalui reaktansi bertanda Bab 5 subbab B, dan latihan tiga rangkaian seri. Kedalaman: penurunan singkat dari Kirchhoff diikuti tiga latihan perhitungan dengan kunci dua bentuk. Notasi: Z per elemen dan Z_total dalam ohm; penjumlahan komponen real dan imajiner dipisahkan eksplisit; hasil disajikan kartesius dan polar. Asumsi dan batas: seluruh elemen dialiri arus sama pada frekuensi sama; syarat tunak sinusoidal Buku 2 Bab 15 tetap berlaku. Kesalahan umum: menjumlahkan besar impedansi secara aritmetik 30 + 40 = 70 ohm tanpa fasa. Keterkaitan: memakai hukum Kirchhoff pratinjau Buku 4 Bab 1 dan penjumlahan kompleks Buku 2 Bab 5; aturan ini menjadi dasar pembagian tegangan subbab C dan contoh subbab E.

</details>

<details>
<summary>B. Menjumlahkan Komponen Resistif dan Reaktif secara Terpisah</summary>

**Brief:** Tujuan: pembaca dapat melaksanakan penjumlahan seri secara terstruktur dengan memisahkan komponen resistif dan reaktif. Cakupan: prosedur dua kolom menjumlahkan seluruh R dan seluruh X secara terpisah sebelum menyusun Z_total, contoh rangkaian R-L-C seri dengan R = 20 ohm, X_L = 50 ohm, X_C = −35 ohm sehingga X total = 15 ohm dan Z = 20 + j15 ohm, perhitungan besar dan sudut hasil, pemeriksaan bahwa kasus X total nol menghasilkan Z murni resistif, dan latihan empat rangkaian dengan variasi tanda X. Kedalaman: empat latihan penuh dua kolom dengan satu kasus resonan sebagai penanda khusus. Notasi: kolom R dan kolom X dalam ohm; tanda X_C negatif sesuai konvensi Buku 1 Bab 12; hasil akhir kartesius dan polar. Asumsi dan batas: pemisahan kolom hanya sah untuk elemen seri; pada paralel pemisahan dilakukan pada G dan B melalui admitansi di Bab 8. Kesalahan umum: memasukkan X_C sebagai positif ke kolom lalu mengurangkannya di akhir sehingga salah tanda ganda ketika sudah negatif. Keterkaitan: menyambung Bab 5 subbab B dan menjadi prosedur baku contoh subbab E; kasus X total nol menjadi pintu resonansi seri Buku 7 Bab 2 dan Bab 3.

</details>

<details>
<summary>C. Pembagian Fasor Tegangan pada Impedansi yang Diserikan</summary>

**Brief:** Tujuan: pembaca dapat menghitung tegangan tiap elemen seri secara fasorial dan memverifikasi jumlahnya kembali ke tegangan sumber. Cakupan: prosedur menghitung arus bersama I = V/Z_total lebih dahulu, perhitungan tegangan per elemen melalui V_k = Z_k I, contoh rangkaian seri dari subbab B dengan sumber 220 ∠ 0° volt yang dihitung arusnya lalu ketiga tegangan elemennya, verifikasi jumlah fasor ketiga tegangan sama dengan sumber, dan pengamatan bahwa jumlah besar tegangan elemen dapat melebihi besar tegangan sumber tanpa melanggar hukum Kirchhoff. Kedalaman: satu contoh penuh dari sumber ke tiga tegangan elemen dengan verifikasi penjumlahan fasor. Notasi: seluruh tegangan dalam volt efektif bersudut derajat; arus dalam ampere; verifikasi disajikan sebagai penjumlahan kartesius eksplisit. Asumsi dan batas: verifikasi wajib fasorial bukan aritmetik besar; fenomena tegangan elemen melebihi sumber paling dramatis saat resonansi dan dirujuk ke Buku 7 Bab 4. Kesalahan umum: menjumlahkan besar tegangan elemen secara aritmetik lalu menyimpulkan hasil salah padahal penjumlahannya yang keliru. Keterkaitan: memakai hukum Ohm fasorial Bab 1 subbab B dan menjadi praktik awal pembagi tegangan Bab 10; verifikasi fasorialnya menjadi budaya periksa Buku 4 Bab 14.

</details>

<details>
<summary>D. Sudut Fasa Resultan Rangkaian Seri R-L-C</summary>

**Brief:** Tujuan: pembaca dapat menentukan dan menafsirkan sudut fasa resultan rangkaian seri R-L-C dari komponennya. Cakupan: perhitungan θ = arctan(X_total/R) untuk rangkaian subbab B menjadi sekitar 36,87 derajat tertinggal, tafsiran θ positif sebagai arus tertinggal dari tegangan sumber yaitu beban induktif, tafsiran θ negatif sebagai beban kapasitif, kasus θ nol saat X_L = X_C, penggambaran segitiga tegangan sumber yang sebangun segitiga impedansi, dan latihan menentukan sifat tiga rangkaian seri berbeda data. Kedalaman: tiga latihan penentuan sudut dan sifat dengan segitiga tegangan digambar untuk salah satunya. Notasi: θ dalam derajat bertanda; perbandingan sebangun segitiga impedansi Bab 5 subbab E dan segitiga tegangan dinyatakan eksplitik. Asumsi dan batas: penafsiran sifat mengandaikan R positif; rangkaian dengan R nol bersifat murni reaktif dan sudutnya ±90 derajat. Kesalahan umum: membaca sifat dari elemen yang ada tanpa menghitung X total sehingga rangkaian L-C yang ternyata kapasitif disebut induktif. Keterkaitan: menyambung Bab 5 subbab D dan menjadi dasar faktor daya Buku 5 Bab 7; penentuan sifat lengkapnya menjadi materi Bab 12 dan koreksinya motivasi Buku 6 Bab 1.

</details>

<details>
<summary>E. Contoh Perhitungan Rangkaian Seri dengan Nilai Efektif dan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan satu rangkaian seri R-L-C nyata dari data komponen sampai seluruh besaran cabang. Cakupan: kasus koil ballast R = 40 ohm dan L = 0,15 H seri dengan kapasitor C = 20 µF pada 220 volt 50 Hz; perhitungan X_L sekitar 47,12 ohm dan X_C sekitar −159,15 ohm; Z total sekitar 40 − j112,03 ohm atau 118,99 ∠ −70,34° ohm; arus efektif sekitar 1,85 ∠ +70,34° ampere mendahului; tegangan tiap elemen; verifikasi jumlah fasor; dan simpulan rangkaian bersifat kapasitif kuat. Kedalaman: satu kasus penuh tujuh langkah dengan satuan tiap angka, pemeriksaan dimensi dua langkah kunci, dan tafsiran hasil. Notasi: nilai efektif volt dan ampere, sudut derajat, R ohm, L henry, C farad hasil konversi eksplisit dari mikrofarad; semua hasil intermediate dituliskan. Asumsi dan batas: komponen ideal; pada kenyataan ESR kapasitor dan resistansi koil mengubah sudut yang koreksinya menjadi latihan Bab 14; arus mendahului besar ini contoh kondisi yang dikoreksi Buku 6. Kesalahan umum: mengonversi 20 µF menjadi 0,02 F alih-alih 2 × 10⁻⁵ F sehingga X_C salah seribu kali. Keterkaitan: merangkum Bab 3 sampai Bab 7 dalam satu kasus; kasus ini diolah ulang dengan elemen nyata pada Bab 14 subbab E dan menjadi beban latihan analisis node Buku 4 Bab 3.

</details>

</details>

<details>
<summary><strong>Bab 8: Gabungan Impedansi Paralel dan Admitansi Paralel</strong></summary>

**Fokus bab:** Menetapkan aturan gabungan paralel melalui admitansi dan rumus dua impedansi beserta pembagian arusnya.

**Capaian bab:** Pembaca mampu menghitung Z total rangkaian paralel, membagi arus cabang secara fasorial, dan menentukan sifat resultannya.

**Batas bab:** Hanya gabungan paralel murni; campuran seri-paralel milik Bab 9; analisis node umum milik Buku 4 Bab 3.

<details>
<summary>A. Admitansi Total Rangkaian Paralel sebagai Jumlah Seluruh Y</summary>

**Brief:** Tujuan: pembaca dapat menghitung admitansi total rangkaian paralel dengan menjumlahkan admitansi cabang. Cakupan: penurunan aturan Y_total = Y₁ + Y₂ + ... dari hukum Kirchhoff arus fasor dan tegangan sama pada semua cabang, contoh dua cabang resistif dan kapasitif yang Y-nya dijumlahkan langsung, konversi hasil ke impedansi melalui Z = 1/Y, penegasan kepraktisan jalur admitansi sesuai Bab 6 subbab D, dan latihan tiga rangkaian paralel dua cabang. Kedalaman: penurunan singkat diikuti tiga latihan dengan kunci dalam Y dan Z sekaligus. Notasi: Y cabang dan total dalam siemens, Z total dalam ohm; penjumlahan komponen G dan B dipisahkan seperti pola Bab 7 subbab B. Asumsi dan batas: seluruh cabang bertegangan sama pada frekuensi sama; cabang yang memuat sumber tidak dijumlahkan begini dan memerlukan analisis Buku 4. Kesalahan umum: menjumlahkan impedansi cabang paralel secara langsung seperti pola seri. Keterkaitan: memakai admitansi Bab 6 dan menjadi cermin Bab 7 subbab A; aturan ini dasar pembagian arus subbab C dan persamaan node Buku 4 Bab 3 subbab C.

</details>

<details>
<summary>B. Rumus Gabungan Dua Impedansi Paralel dan Batas Pemakaiannya</summary>

**Brief:** Tujuan: pembaca dapat memakai rumus hasil kali dibagi jumlah untuk dua impedansi paralel dengan sadar batasnya. Cakupan: penurunan Z = Z₁Z₂/(Z₁ + Z₂) dari aturan admitansi, contoh menghitung gabungan Z₁ = j40 ohm dan Z₂ = −j25 ohm dengan hasil yang menunjukkan sifat gabungan, peringatan bahwa pembagian kompleks wajib polar atau konjugat sesuai Buku 2 Bab 6, batas pemakaian praktis hanya dua cabang karena tiga cabang lebih cepat melalui admitansi, dan latihan tiga gabungan dua cabang termasuk kasus tanda berlawanan. Kedalaman: tiga latihan penuh dengan satu kasus khusus Z₁ + Z₂ mendekati nol yang dibahas sebagai kondisi resonansi paralel pratinjau. Notasi: Z dalam ohm kartesius dan polar; operasi kali bagi memakai aturan polar Buku 2 Bab 6 subbab B dan D secara eksplisit. Asumsi dan batas: kasus penyebut mendekati nol menghasilkan Z sangat besar yang merupakan ciri resonansi paralel Buku 7 Bab 8 dan bukan kesalahan hitung. Kesalahan umum: memaksakan rumus dua cabang secara berulang untuk banyak cabang sehingga galat menumpuk. Keterkaitan: menyambung subbab A dan menjadi alat cepat Bab 9; kasus penyebut kecil menjadi pintu resonansi paralel Buku 7 Bab 8 subbab B.

</details>

<details>
<summary>C. Pembagian Fasor Arus pada Cabang-Cabang Paralel</summary>

**Brief:** Tujuan: pembaca dapat menghitung arus tiap cabang paralel secara fasorial dan memverifikasi jumlahnya sama dengan arus sumber. Cakupan: prosedur menghitung tegangan bersama lebih dahulu bila yang diketahui arus total, perhitungan arus cabang I_k = V/Z_k atau melalui pembagi arus Bab 11, contoh dua cabang dari subbab B dengan sumber arus 10 ∠ 0° ampere yang dihitung pembagian arusnya, verifikasi jumlah fasor arus cabang sama dengan arus sumber, dan pengamatan bahwa besar arus cabang dapat melebihi arus total pada cabang reaktif berlawanan. Kedalaman: satu contoh penuh dengan verifikasi fasorial dan satu latihan mandiri tiga cabang. Notasi: arus dalam ampere efektif bersudut derajat; verifikasi kartesius eksplisit; tegangan bersama dalam volt. Asumsi dan batas: verifikasi wajib fasorial; fenomena arus cabang melebihi arus total mencapai puncaknya pada resonansi paralel dan dirujuk Buku 7 Bab 8 subbab C. Kesalahan umum: membagi arus total secara proporsional besar impedansi terbalik tanpa fasa. Keterkaitan: cermin Bab 7 subbab C dan menjadi praktik awal pembagi arus Bab 11; verifikasinya menjadi budaya periksa analisis node Buku 4 Bab 6 subbab C.

</details>

<details>
<summary>D. Sifat Resultan Rangkaian Paralel R-L-C</summary>

**Brief:** Tujuan: pembaca dapat menentukan sifat induktif atau kapasitif rangkaian paralel R-L-C dari admitansinya. Cakupan: perhitungan B total sebagai jumlah suseptansi cabang dengan B_L negatif dan B_C positif, penentuan sudut admitansi dan sudut impedansi resultan yang berlawanan tanda, contoh rangkaian paralel R, L, C pada 50 Hz yang ternyata bersifat kapasitif meskipun mengandung induktor, penjelasan mengapa sifat paralel dapat berlawanan intuisi dari sifat seri, dan latihan menentukan sifat tiga rangkaian paralel. Kedalaman: tiga latihan penentuan sifat melalui jalur admitansi lengkap dengan pembahasan satu kasus kontra-intuitif. Notasi: B dalam siemens bertanda; sudut Y dan sudut Z dinyatakan berpasangan dengan hubungan tanda berlawanan; hasil dalam polar. Asumsi dan batas: penentuan sifat melalui B total hanya sah pada frekuensi kerja tertentu; perubahan frekuensi dapat membalik sifat yang menjadi topik resonansi Buku 7 Bab 8. Kesalahan umum: menyimpulkan sifat dari keberadaan elemen L atau C, bukan dari perhitungan B total pada frekuensi kerja. Keterkaitan: cermin Bab 7 subbab D dan menjadi dasar penentuan sifat umum Bab 12; kasus pembalikan sifat terhadap frekuensi menjadi materi selektivitas Buku 7 dan filter Buku 8.

</details>

<details>
<summary>E. Contoh Perhitungan Rangkaian Paralel dengan Nilai Efektif dan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan satu rangkaian paralel nyata lengkap sebagai pasangan contoh seri Bab 7. Cakupan: kasus beban industri kecil berupa cabang motor dimodelkan R = 60 ohm seri L = 0,2 H, cabang pemanas R = 110 ohm, dan cabang kapasitor koreksi C = 40 µF, semuanya paralel pada 220 volt 50 Hz; perhitungan admitansi tiap cabang; Y total dan Z total; arus total dan arus tiap cabang; sudut fasa total; dan simpulan sifat rangkaian sebelum dan sesudah cabang kapasitor dipasang. Kedalaman: satu kasus penuh delapan langkah dengan satuan tiap angka dan pemeriksaan kekekalan arus sebagai verifikasi. Notasi: G dan B per cabang dalam siemens empat desimal, arus dalam ampere, sudut derajat; perbandingan sebelum-sesudah kapasitor disajikan sebagai senarai bernomor. Asumsi dan batas: model motor sebagai R-L seri adalah penyederhanaan; model motor nyata lebih rumit dan milik berkas Mesin Listrik; kapasitor ideal tanpa ESR. Kesalahan umum: menghitung admitansi cabang motor sebagai 1/R dikurangi j/(ωL) tanpa merasionalkan Z cabang lebih dahulu. Keterkaitan: merangkum Bab 6 sampai Bab 8; kasus cabang kapasitor ini menjadi titik awal pembahasan koreksi faktor daya Buku 6 Bab 4 dan Bab 5 serta beban latihan node Buku 4 Bab 3.

</details>

</details>

<details>
<summary><strong>Bab 9: Reduksi Rangkaian RLC Campuran Seri-Paralel</strong></summary>

**Fokus bab:** Menetapkan prosedur sistematis mereduksi rangkaian campuran RLC menjadi satu impedansi ekivalen.

**Capaian bab:** Pembaca mampu mereduksi rangkaian campuran bertahap dari ujung terjauh sumber, menjaga bentuk fasor konsisten, dan memeriksa hasilnya.

**Batas bab:** Reduksi satu sumber pasif; rangkaian yang tidak dapat direduksi seri-paralel memerlukan analisis node atau mesh Buku 4.

<details>
<summary>A. Langkah Sistematis Reduksi dari Cabang Terjauh Sumber</summary>

**Brief:** Tujuan: pembaca dapat menerapkan prosedur reduksi bertahap yang tertib pada rangkaian campuran. Cakupan: aturan memulai dari kelompok elemen terjauh dari sumber, penandaan kelompok seri dan paralel pada gambar sebelum menghitung, penggantian tiap kelompok dengan ekivalennya sambil menggambar ulang rangkaian yang menyusut, pengulangan sampai tersisa satu impedansi, dan contoh penandaan pada rangkaian tiga kelompok. Kedalaman: satu contoh penandaan dan urutan reduksi tanpa menghitung, sebagai pelatihan prosedur murni. Notasi: Z ekivalen sementara diberi indeks kelompok seperti Z_A dan Z_B agar jejak reduksi teraudit; satuan ohm konsisten. Asumsi dan batas: prosedur berlaku untuk rangkaian satu sumber yang seluruhnya tereduksi seri-paralel; rangkaian jembatan seimbang atau tidak tereduksi diarahkan ke Buku 4 Bab 3. Kesalahan umum: mereduksi dari sisi sumber sehingga kelompok paralel terlewat atau terpotong salah. Keterkaitan: memakai aturan Bab 7 subbab A dan Bab 8 subbab A dan B sebagai alat per langkah; prosedur ini menjadi langkah pertama analisis terstruktur Buku 4 Bab 2 subbab D.

</details>

<details>
<summary>B. Menggabungkan Seri dan Paralel secara Bergantian dengan Disiplin</summary>

**Brief:** Tujuan: pembaca dapat melaksanakan reduksi bergantian seri-paralel tanpa tertukar aturan. Cakupan: kartu aturan dua baris yaitu seri jumlahkan Z dalam kartesius dan paralel jumlahkan Y atau pakai rumus dua cabang, contoh reduksi penuh rangkaian empat elemen dengan dua pergantian aturan, penulisan tiap langkah sebagai persamaan bernomor agar galat terlokalisasi, pemeriksaan tiap langkah dengan menghitung balik dari ekivalen ke kelompok asal, dan latihan satu rangkaian lima elemen. Kedalaman: satu contoh penuh bertahap diikuti satu latihan mandiri dengan kunci per langkah. Notasi: setiap Z sementara dalam ohm kartesius dan polar; nomor langkah dipakai sebagai rujukan pemeriksaan; hasil akhir Z_total ditandai jelas. Asumsi dan batas: disiplin bentuk kerja dinyatakan di awal yaitu kartesius untuk penjumlahan dan polar untuk kali-bagi sesuai Buku 2 Bab 5 subbab D. Kesalahan umum: menerapkan aturan seri pada kelompok yang sebenarnya paralel karena gambar sudah tidak digambar ulang. Keterkaitan: mengukuhkan Bab 7 dan Bab 8 sebagai alat; latihan lima elemennya menjadi jembatan ke contoh dua cabang subbab E dan analisis mesh Buku 4 Bab 5.

</details>

<details>
<summary>C. Menjaga Bentuk Fasor Tetap Konsisten selama Proses Reduksi</summary>

**Brief:** Tujuan: pembaca dapat menjaga konsistensi penyajian bilangan kompleks selama reduksi sehingga galat bentuk tidak menumpuk. Cakupan: aturan menyajikan hasil tiap langkah dalam kartesius dan polar sekaligus, alasan langkah penjumlahan membutuhkan kartesius dan langkah kali bagi membutuhkan polar, larangan membulatkan sudut atau komponen di tengah rangkaian langkah, kebijakan pembulatan akhir dengan ketelitian dinyatakan, dan contoh dampak pembulatan dini pada hasil akhir arus. Kedalaman: satu demonstrasi perbandingan dua jalur pembulatan dengan selisih hasil akhir yang dihitung persentasenya. Notasi: bentuk ganda per langkah ditulis berdampingan; ketelitian minimum empat angka signifikan selama proses dan dua desimal pada laporan akhir. Asumsi dan batas: kebijakan pembulatan berlaku umum untuk seluruh perhitungan seri dan dirujuk ulang pada Buku 4 Bab 4 subbab C. Kesalahan umum: menyimpan hanya bentuk polar lalu memaksa penjumlahan sehingga konversi berulang mengundang galat. Keterkaitan: memakai konversi Buku 2 Bab 4 dan aturan pilih bentuk Bab 5 subbab D; kebijakan ini menjadi standar kerja studi kasus Bab 15 dan seluruh Buku 4.

</details>

<details>
<summary>D. Memeriksa Hasil Reduksi melalui Jalur Perhitungan Admitansi</summary>

**Brief:** Tujuan: pembaca dapat memverifikasi hasil reduksi melalui jalur perhitungan alternatif sebagai kebiasaan periksa silang. Cakupan: gagasan bahwa reduksi yang sama dapat dikerjakan melalui admitansi total dari susunan lain, contoh memeriksa Z_total hasil subbab B dengan menghitung Y_total cabang demi cabang lalu membandingkan 1/Y terhadap Z, kriteria penerimaan selisih pembulatan di bawah setengah persen, tindakan bila selisih besar yaitu menelusuri langkah bernomor, dan latihan memeriksa satu hasil reduksi yang sengaja disisipkan galat. Kedalaman: satu pemeriksaan penuh dan satu latihan menemukan galat tersisip dengan penunjukan langkah penyebabnya. Notasi: Z dan Y pembanding dalam ohm dan siemens; selisih dilaporkan persen terhadap nilai jalur pertama. Asumsi dan batas: pemeriksaan silang sah bila kedua jalur benar-benar independen prosedurnya; mengulang jalur yang sama bukan pemeriksaan. Kesalahan umum: menganggap kecocokan besar saja cukup tanpa memeriksa sudut fasanya juga. Keterkaitan: memakai Bab 6 subbab E sebagai alat dan menjadi miniatur verifikasi silang node-mesh Buku 4 Bab 15 subbab D serta validasi model Buku 12 Bab 12.

</details>

<details>
<summary>E. Contoh Reduksi Rangkaian Campuran Dua Cabang dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan reduksi lengkap satu rangkaian campuran nyata dari gambar sampai arus sumber dan tegangan tiap kelompok. Cakupan: kasus cabang atas R₁ = 30 ohm seri L = 95,5 mH, cabang bawah R₂ = 60 ohm seri C = 53 µF, keduanya paralel lalu seri dengan R₃ = 10 ohm ke sumber 220 volt 50 Hz; reduksi bertahap bernomor; perhitungan Z_total; arus sumber; tegangan lintas R₃ dan lintas gabungan paralel; arus kedua cabang; verifikasi Kirchhoff arus pada simpul gabungan; dan simpulan sifat rangkaian. Kedalaman: satu kasus penuh sembilan langkah dengan satuan tiap angka dan dua verifikasi eksplisit. Notasi: seluruh Z dalam ohm kartesius dan polar, arus ampere, tegangan volt, sudut derajat; langkah bernomor menjadi jejak audit. Asumsi dan batas: komponen ideal pada 50 Hz; nilai L dan C dipilih agar X_L dan X_C bulat sekitar 30 ohm dan −60 ohm sehingga angka latihan bersih; pemilihan nilai semacam ini menjadi keterampilan Bab 15. Kesalahan umum: menghitung arus cabang dari tegangan sumber penuh, bukan dari tegangan gabungan paralel hasil pembagian. Keterkaitan: merangkum Bab 5 sampai Bab 9; kasus ini menjadi beban latihan Thevenin Buku 4 Bab 10 dan bahan pembanding simulasi SPICE Buku 12 Bab 12 subbab E.

</details>

</details>

<details>
<summary><strong>Bab 10: Pembagi Tegangan dalam Bentuk Fasor</strong></summary>

**Fokus bab:** Menetapkan rumus pembagi tegangan fasorial sebagai alat hitung paling sering dipakai pada rangkaian seri.

**Capaian bab:** Pembaca mampu menghitung tegangan sebagian rangkaian seri secara fasorial lengkap dengan besar dan pergeseran fasanya.

**Batas bab:** Pembagi tegangan impedansi pasif; ketergantungan hasil terhadap frekuensi sebagai fungsi alih milik Buku 8.

<details>
<summary>A. Rumus Umum Pembagi Tegangan untuk Dua Impedansi Seri</summary>

**Brief:** Tujuan: pembaca dapat menurunkan dan memakai rumus pembagi tegangan fasorial dua impedansi. Cakupan: penurunan V₁ = V × Z₁/(Z₁ + Z₂) dari arus bersama I = V/(Z₁ + Z₂), pernyataan rumus untuk n impedansi seri dengan penyebut Z_total, contoh menghitung tegangan pada Z₁ = 30 ohm dari pasangan seri dengan Z₂ = j40 ohm pada sumber 100 ∠ 0° volt, penyajian hasil dalam polar dengan besar dan sudut, dan latihan tiga pembagian dengan kombinasi R, L, C. Kedalaman: penurunan tiga baris diikuti tiga latihan penuh dengan kunci dua bentuk. Notasi: V sumber dan V bagian dalam volt efektif; Z dalam ohm; pembagian kompleks memakai polar Buku 2 Bab 6 subbab D; sudut hasil derajat eksplisit. Asumsi dan batas: rumus berlaku untuk elemen seri berfrekuensi sama dalam keadaan tunak; beban yang dipasang paralel pada Z₂ mengubah pasangan dan menuntut reduksi Bab 9 lebih dahulu. Kesalahan umum: membagi tegangan sebanding besar impedansi tanpa memperhitungkan sudut sehingga hasil fasorial salah. Keterkaitan: memakai hukum Ohm Bab 1 dan penjumlahan Bab 7; rumus ini menjadi bahan fungsi alih Buku 8 Bab 2 subbab C dan pembagi fasanya dipakai pengukuran Buku 12.

</details>

<details>
<summary>B. Pembagian Besar Tegangan dan Pergeseran Fasanya Sekaligus</summary>

**Brief:** Tujuan: pembaca dapat menafsirkan hasil pembagi tegangan sebagai perubahan besar sekaligus pergeseran fasa. Cakupan: pemisahan efek modulus yaitu rasio |Z₁|/|Z_total| dan efek sudut yaitu selisih sudut Z₁ dikurangi Z_total, contoh kasus pembagi R-C yang keluarannya tertinggal, kasus pembagi L-R yang keluarannya mendahului, penggambaran pasangan fasor masuk dan keluar pada satu diagram, dan latihan menafsirkan tiga hasil pembagian dalam kalimat besar dan fasa. Kedalaman: tiga latihan tafsiran hasil angka menjadi kalimat fisis lengkap dengan diagram satu kasus. Notasi: fasor masuk dan keluar dalam volt; rasio modulus tak bersatuan; selisih sudut derajat; diagram berskala dinyatakan. Asumsi dan batas: tafsiran mengandaikan pembacaan sudut pada konvensi pasif; pergeseran fasa oleh pembagi inilah prinsip kerja filter penggeser fasa Buku 8. Kesalahan umum: melaporkan besar hasil saja sehingga informasi pergeseran fasa yang justru fungsi pembaginya hilang. Keterkaitan: menyambung Bab 10 subbab A dan menjadi jembatan ke fungsi alih Buku 8 Bab 3 subbab C dan D serta pengukuran beda fasa Buku 12 Bab 4.

</details>

<details>
<summary>C. Merancang Pembagi Tegangan dengan Pergeseran Fasa Tertentu</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan masalah rancangan memilih komponen agar pembagi menghasilkan pergeseran fasa dan rasio tegangan yang diminta. Cakupan: kasus merancang pembagi R-C yang menggeser fasa keluaran tepat −30 derajat pada 50 Hz, penurunan syarat sudut dari arctan(−X_C/R) = −30 derajat sehingga R = √3 X_C, pemilihan C = 1 µF lalu perhitungan R sekitar 5,45 kiloohm, perhitungan rasio besar keluaran terhadap masukan, dan pemeriksaan rancangan dengan menghitung ulang fasor keluaran. Kedalaman: satu rancangan penuh lima langkah dari syarat ke nilai komponen ke verifikasi. Notasi: R dalam ohm dan kiloohm, C dalam farad hasil konversi, X_C dalam ohm negatif, sudut derajat; satuan tiap hasil dinyatakan. Asumsi dan batas: rancangan mengabaikan pembebanan oleh rangkaian tujuan; bila beban terpasang, impedansinya wajib masuk perhitungan dan itu menjadi topik Buku 8 Bab 14 subbab C. Kesalahan umum: memilih komponen dari rasio besar saja tanpa memeriksa syarat sudutnya. Keterkaitan: memakai Bab 4 subbab C dan Bab 10 subbab B; keterampilan rancangan ini menjadi inti filter Buku 8 Bab 8 subbab D dan Bab 9 subbab D serta workshop Bab 15.

</details>

<details>
<summary>D. Ketergantungan Hasil Pembagian pada Frekuensi (rujukan Buku 8)</summary>

**Brief:** Tujuan: pembaca dapat menunjukkan bahwa hasil pembagi tegangan berubah terhadap frekuensi sehingga rangkaian yang sama menyaring frekuensi secara alami. Cakupan: perhitungan keluaran pembagi R-C pada tiga frekuensi 100 Hz, 1 kHz, dan 10 kHz dengan C tetap, penyajian hasil sebagai senarai bernomor yang memperlihatkan pelemahan menaik terhadap frekuensi, pengenalan istilah lolos bawah secara kualitatif, penjelasan bahwa pembahasan sistematisnya sebagai fungsi alih milik Buku 8, dan latihan menghitung satu titik frekuensi tambahan. Kedalaman: tiga perhitungan titik frekuensi penuh dengan satu paragraf interpretasi tren. Notasi: f dalam hertz dan kilohertz, |V keluaran| dalam volt, perbandingan terhadap masukan dalam rasio dan persen; sudut hasil dilaporkan derajat. Asumsi dan batas: sumber dianggap amplitudo tetap pada semua frekuensi; kenyataan sumber dan beban berubah terhadap frekuensi dibahas Buku 8 Bab 1. Kesalahan umum: mengira hasil pembagi berlaku pada semua frekuensi karena rumusnya tampak umum. Keterkaitan: menjadi motivator langsung Buku 8 Bab 1 dan Bab 8; contoh R-C yang sama dihitung ulang sebagai fungsi alih pada Buku 8 Bab 2 subbab E.

</details>

<details>
<summary>E. Contoh Perhitungan Pembagi Tegangan Fasorial dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan kasus pembagi tegangan pada rangkaian distribusi sederhana secara lengkap. Cakupan: kasus kabel distribusi berimpedansi Z_kabel = 0,5 + j0,3 ohm yang mensuplai beban Z_beban = 20 + j15 ohm dari sumber 220 volt 50 Hz; perhitungan tegangan yang benar-benar diterima beban melalui pembagi; besar jatuh tegangan pada kabel dan persentasenya; sudut penerimaan beban; tafsiran mengapa beban induktif memperbesar jatuh tegangan; dan latihan variasi beban resistif murni sebagai pembanding. Kedalaman: satu kasus penuh enam langkah dengan dua variasi beban dan perbandingan hasilnya. Notasi: tegangan dalam volt efektif, impedansi dalam ohm, jatuh tegangan dalam volt dan persen; sudut derajat; hasil diperiksa kewajarannya terhadap pengalaman tegangan rumah yang sedikit di bawah nominal. Asumsi dan batas: kabel dimodelkan R-L seri pendek; model saluran panjang di luar cakupan seri; angka jatuh tegangan contoh ditandai wajar bila di bawah beberapa persen sesuai praktik yang perlu verifikasi standar setempat. Kesalahan umum: menghitung tegangan beban dengan mengurangi besar tegangan sumber dan besar jatuh kabel secara aritmetik. Keterkaitan: memakai Bab 7 dan Bab 10 subbab A; kasus jatuh tegangan ini menjadi motivasi rugi dan regulasi tegangan pada Buku 6 Bab 1 subbab D dan sistem tiga fasa Buku 10.

</details>

</details>
<details>
<summary><strong>Bab 11: Pembagi Arus dalam Bentuk Fasor</strong></summary>

**Fokus bab:** Menetapkan rumus pembagi arus fasorial sebagai pasangan pembagi tegangan pada rangkaian paralel.

**Capaian bab:** Pembaca mampu menghitung arus cabang secara fasorial dari arus total untuk dua cabang maupun banyak cabang, dan memverifikasi hasilnya dengan hukum Kirchhoff arus.

**Batas bab:** Pembagi arus impedansi pasif; hukum Kirchhoff secara formal dan sistematis milik Buku 4 Bab 1; interaksi banyak sumber milik Buku 4 Bab 13.

<details>
<summary>A. Rumus Umum Pembagi Arus untuk Dua Cabang Paralel</summary>

**Brief:** Tujuan: pembaca dapat menurunkan dan memakai rumus pembagi arus fasorial dua cabang paralel. Cakupan: penurunan I₁ = I_total × Z₂/(Z₁ + Z₂) dari tegangan bersama V = I_total × Z_paralel, penegasan bahwa pembagi arus memakai impedansi cabang yang berlawanan di pembilang sebagai kebalikan struktur pembagi tegangan, contoh menghitung arus dua cabang Z₁ = 30 ohm dan Z₂ = j40 ohm dari arus total 10 ∠ 0° ampere, penyajian hasil fasor besar dan sudut, dan latihan tiga pembagian dengan kombinasi R, L, C. Kedalaman: penurunan tiga baris diikuti tiga latihan penuh dengan kunci dua bentuk. Notasi: I_total dan arus cabang dalam ampere efektif; Z dalam ohm; operasi kali bagi memakai aturan polar Buku 2 Bab 6 subbab D; sudut derajat eksplisit. Asumsi dan batas: rumus dua cabang hanya berlaku untuk pasangan paralel murni; cabang ketiga menuntut bentuk admitansi subbab B atau reduksi Bab 9. Kesalahan umum: memakai Z₁ di pembilang sehingga perbandingan arus cabang terbalik. Keterkaitan: cermin Bab 10 subbab A dan memakai admitansi Bab 8 subbab A; rumus ini dipakai pada arus cabang resonansi paralel Buku 7 Bab 8 dan analisis Buku 4.

</details>

<details>
<summary>B. Memakai Admitansi untuk Menyederhanakan Pembagian Arus</summary>

**Brief:** Tujuan: pembaca dapat membagi arus ke banyak cabang paralel melalui rasio admitansi yang lebih sederhana dan tahan galat. Cakupan: penurunan I_k = I_total × Y_k/Y_total dari tegangan bersama V = I_total/Y_total, alasan admitansi meniadakan operasi bagi berulang sesuai Bab 6 subbab D, contoh pembagian arus ke tiga cabang memakai admitansi dari kasus Bab 8 subbab E, penyajian tiap arus cabang dalam polar, perbandingan jumlah langkah dengan jalur impedansi, dan latihan tiga cabang berbeda kombinasi. Kedalaman: satu contoh tiga cabang penuh diikuti satu latihan mandiri dengan kunci. Notasi: Y per cabang dan total dalam siemens empat desimal; arus dalam ampere efektif; perbandingan admitansi tak bersatuan; sudut derajat eksplisit. Asumsi dan batas: bentuk admitansi sah untuk cabang pasif berfrekuensi sama; cabang yang memuat sumber menuntut superposisi Buku 4 Bab 13. Kesalahan umum: membagi arus sebanding besar admitansi saja tanpa memperhitungkan sudut fasanya. Keterkaitan: memakai Bab 6 subbab E dan menjadi alat arus simpul analisis node Buku 4 Bab 3 subbab C; pola rasio Y ini muncul lagi pada arus sirkulatif resonansi paralel Buku 7 Bab 8 subbab C.

</details>

<details>
<summary>C. Distribusi Arus pada Cabang Induktif dan Cabang Kapasitif</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan pola distribusi arus antara cabang induktif dan cabang kapasitif beserta konsekuensi besarnya. Cakupan: ciri cabang induktif menarik arus tertinggal dan cabang kapasitif menarik arus mendahului terhadap tegangan bersama, contoh dua cabang Z_L = j40 ohm dan Z_C = −j25 ohm dari satu tegangan bersama yang arusnya dihitung lalu digambar berhadapan hampir 180 derajat, penjelasan bahwa kedua arus cabang reaktif ini saling mengurangi secara fasor sehingga arus total dapat jauh lebih kecil daripada tiap arus cabang, kondisi ekstrem saat besar kedua arus hampir sama sebagai pratinjau resonansi paralel, dan latihan menggambar diagram fasor arus tiga cabang R, L, C. Kedalaman: satu contoh penuh dua cabang reaktif dengan diagram fasor arus dan satu latihan tiga cabang. Notasi: arus cabang dalam ampere efektif bersudut derajat; diagram berskala dinyatakan ampere per sentimeter; selisih fasa dua cabang reaktif sekitar 180 derajat dinyatakan eksplisit. Asumsi dan batas: pembahasan pada frekuensi tetap; perubahan frekuensi menggeser perbandingan distribusi dan menjadi topik resonansi Buku 7 Bab 8. Kesalahan umum: menjumlahkan besar arus cabang secara aritmetik lalu heran arus totalnya jauh lebih kecil. Keterkaitan: memakai Bab 3 subbab D dan Bab 4 subbab D; fenomena arus sirkulatif ini menjadi inti resonansi paralel Buku 7 Bab 8 subbab C dan arus kapasitor bank Buku 6 Bab 5.

</details>

<details>
<summary>D. Memeriksa Hasil Pembagian dengan Hukum Kirchhoff Arus (rujukan Buku 4 Bab 1)</summary>

**Brief:** Tujuan: pembaca dapat menjadikan hukum Kirchhoff arus sebagai verifikasi wajib setiap hasil pembagian arus. Cakupan: pernyataan hukum Kirchhoff arus dalam bentuk fasor yaitu jumlah fasor arus masuk simpul sama dengan jumlah fasor arus keluar, prosedur verifikasi tiga langkah menjumlahkan arus cabang secara kartesius lalu membandingkan dengan arus total, contoh verifikasi pada kasus subbab B dengan penjumlahan komponen real dan imajiner eksplisit, kriteria penerimaan selisih hanya sebatas pembulatan, tindakan penelusuran langkah bernomor bila selisih besar, dan penegasan bahwa pernyataan formal dan pembuktian hukum Kirchhoff menjadi milik Buku 4 Bab 1. Kedalaman: satu verifikasi penuh berangka dengan kriteria penerimaan dan prosedur penelusuran galat. Notasi: arus dalam ampere efektif kartesius untuk penjumlahan dan polar untuk pelaporan; selisih verifikasi dilaporkan dalam ampere dan persen; simpul ditandai pada gambar rangkaian. Asumsi dan batas: verifikasi memakai hukum Kirchhoff arus sebagai alat periksa yang diterima; penurunan formalnya dari kekekalan muatan tidak diulang di sini dan dirujuk Buku 4 Bab 1. Kesalahan umum: memverifikasi dengan menjumlahkan besar arus bukan fasor sehingga verifikasi lolos palsu atau gagal palsu. Keterkaitan: menyambung subbab B dan C serta budaya periksa Bab 9 subbab D; hukum Kirchhoff arus versi formalnya menjadi fondasi analisis node Buku 4 Bab 3 dan verifikasi rangkaian tiga fasa Buku 10.

</details>

<details>
<summary>E. Contoh Perhitungan Pembagi Arus Fasorial dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan kasus pembagi arus pada simpul distribusi kecil secara lengkap dari data sampai verifikasi. Cakupan: kasus arus total 20 ∠ −20° ampere masuk simpul dua cabang yaitu motor Z₁ = 15 + j20 ohm dan pemanas Z₂ = 40 ohm; perhitungan impedansi paralel; pembagian arus kedua cabang melalui rumus dua cabang; perhitungan arus cabang melalui jalur admitansi sebagai pembanding; verifikasi Kirchhoff arus; perhitungan tegangan simpul; dan tafsiran cabang motor menarik arus lebih besar dengan sudut lebih tertinggal. Kedalaman: satu kasus penuh tujuh langkah dengan satuan tiap angka, dua jalur perhitungan, dan verifikasi eksplisit. Notasi: arus dalam ampere efektif, impedansi dalam ohm kartesius dan polar, admitansi dalam siemens, tegangan simpul dalam volt; sudut derajat pada setiap hasil fasor. Asumsi dan batas: model motor R-L seri adalah penyederhanaan; model motor nyata lebih rumit dan menjadi milik berkas Mesin Listrik; panel nyata bercabang banyak ditangani bentuk admitansi subbab B. Kesalahan umum: menghitung arus cabang dari tegangan sumber 220 volt padahal dalam kasus ini yang diketahui adalah arus total di simpul. Keterkaitan: merangkum Bab 8 sampai Bab 11; kasus simpul distribusi ini menjadi miniatur yang diperluas pada Buku 6 Bab 9 subbab E dan perhitungan daya tiap cabangnya milik Buku 5 Bab 8.

</details>

</details>

<details>
<summary><strong>Bab 12: Sudut Fasa dan Penentuan Sifat Induktif atau Kapasitif</strong></summary>

**Fokus bab:** Menetapkan kriteria penentuan sifat rangkaian dari sudut fasa dan tanda reaktansinya pada frekuensi kerja.

**Capaian bab:** Pembaca mampu mengklasifikasikan sifat rangkaian dari perhitungan maupun dari data ukur, dan menghubungkannya dengan arah beda fasa tegangan-arus.

**Batas bab:** Klasifikasi sifat satu pintu pada frekuensi tertentu; koreksi sifat melalui kapasitor atau reaktor milik Buku 6 dan Buku 11.

<details>
<summary>A. Konvensi Tanda Sudut Positif untuk Rangkaian Bersifat Induktif</summary>

**Brief:** Tujuan: pembaca dapat menetapkan dan memakai konvensi bahwa sudut impedansi positif menandai rangkaian bersifat induktif. Cakupan: pernyataan konvensi θ_Z = sudut V dikurangi sudut I sehingga θ_Z positif berarti tegangan mendahului arus yaitu arus tertinggal, kesetaraan tiga penanda sifat induktif yaitu θ_Z positif, X total positif, dan B total negatif, contoh mengklasifikasikan Z = 30 + j40 ohm dan Z = 118,99 ∠ −70,34° ohm dari Bab 7 subbab E sebagai pasangan kontras, jembatan ingatan arus tertinggal pada beban induktif seperti motor dan ballast, dan latihan mengklasifikasikan empat impedansi. Kedalaman: empat latihan klasifikasi dengan penyebutan ketiga penanda sekaligus untuk tiap hasil. Notasi: θ_Z dalam derajat bertanda; X dalam ohm bertanda sesuai konvensi Buku 1 Bab 12; B dalam siemens dengan tanda berlawanan dinyatakan eksplisit. Asumsi dan batas: konvensi mengandaikan referensi pasif; klasifikasi berlaku pada frekuensi kerja tertentu sesuai subbab D. Kesalahan umum: membaca sifat dari jenis elemen yang terpasang bukan dari tanda hasil hitung. Keterkaitan: memakai Bab 5 subbab B dan D serta Bab 3 subbab D; kriteria ini menjadi bahasa kerja faktor daya tertinggal Buku 5 Bab 7 subbab B dan syarat koreksi Buku 6 Bab 4.

</details>

<details>
<summary>B. Sifat Kapasitif ketika Reaktansi Total Bernilai Negatif</summary>

**Brief:** Tujuan: pembaca dapat mengenali dan menafsirkan rangkaian bersifat kapasitif dari reaktansi total negatif. Cakupan: pernyataan kesetaraan X total negatif, θ_Z negatif, B total positif, dan arus mendahului tegangan, contoh rangkaian Bab 7 subbab E yang X totalnya sekitar −112 ohm sehingga kapasitif kuat meski memuat induktor, penjelasan bahwa penentu sifat adalah jumlah bertanda bukan kehadiran elemen, kasus rangkaian kapasitor dominan pada panel yang banyak memakai kapasitor koreksi, contoh beban kapasitif nyata seperti kabel panjang tanpa beban dan bank kapasitor, dan latihan mengklasifikasikan empat admitansi. Kedalaman: empat latihan klasifikasi dari data admitansi dengan konversi ke impedansi sebagai pemeriksaan. Notasi: X dalam ohm negatif, B dalam siemens positif, sudut derajat negatif; istilah mendahului dan leading dipakai berpasangan sekali lalu konsisten mendahului. Asumsi dan batas: klasifikasi dari admitansi menuntut kehati-hatian tanda karena B berlawanan tanda dengan X sesuai Bab 6 subbab C. Kesalahan umum: menyimpulkan induktif dari keberadaan induktor padahal X_C lebih besar sehingga total negatif. Keterkaitan: cermin subbab A dan memakai Bab 4 subbab D serta Bab 6 subbab C; sifat kapasitif berlebih ini menjadi masalah yang justru dikoreksi dengan reaktor pada Buku 11 Bab 13.

</details>

<details>
<summary>C. Sifat Resistif Murni ketika Reaktansi Total Bernilai Nol</summary>

**Brief:** Tujuan: pembaca dapat mengenali keadaan khusus reaktansi total nol dan memaknai konsekuensinya. Cakupan: ciri X_L + X_C = 0 dengan Z = R murni dan θ_Z = 0, makna arus sefasa tegangan dan seluruh tegangan sumber jatuh pada resistansi, contoh menghitung frekuensi yang membuat X total nol untuk L = 0,1 H dan C = 100 µF sebagai pratinjau rumus resonansi f = 1/(2π√(LC)), tegangan elemen L dan C yang saling meniadakan secara fasor meski masing-masing dapat besar, makna keadaan ini sebagai faktor daya satu yang menjadi sasaran koreksi, dan penegasan pembahasan sistematisnya milik resonansi. Kedalaman: satu contoh perhitungan frekuensi nol reaktansi lengkap dengan pemeriksaan X_L dan X_C pada frekuensi tersebut. Notasi: f hasil dalam hertz; X per elemen dalam ohm bertanda; rumus resonansi diperkenalkan sebagai pratinjau dengan catatan penurunan lengkapnya di Buku 7 Bab 2. Asumsi dan batas: contoh mengandaikan rangkaian seri; pada paralel keadaan B total nol menghasilkan impedansi maksimum yang berbeda watak dan milik Buku 7 Bab 8. Kesalahan umum: menyimpulkan tegangan L dan C masing-masing nol padahal yang nol adalah jumlah fasornya. Keterkaitan: memakai Bab 5 subbab B, Bab 3 subbab C, dan Bab 4 subbab C; keadaan ini menjadi definisi resonansi seri Buku 7 Bab 2 subbab A dan sasaran koreksi faktor daya satu Buku 6 Bab 4 subbab A.

</details>

<details>
<summary>D. Menentukan Sifat Rangkaian dari Data Ukur Tanpa Mengetahui Elemennya</summary>

**Brief:** Tujuan: pembaca dapat mengklasifikasikan sifat kotak hitam rangkaian hanya dari data pengukuran tegangan, arus, dan beda fasanya. Cakupan: prosedur ukur tiga data yaitu V_rms, I_rms, dan beda fasa antara keduanya, perhitungan |Z| = V_rms/I_rms dan θ_Z dari beda fasa ukur, penyusunan Z = |Z| ∠ θ lalu klasifikasi sifat dari tandanya, contoh kotak hitam terukur 220 volt, 4,4 ampere, arus tertinggal 36,87 derajat sehingga Z = 50 ∠ 36,87° ohm bersifat induktif, keterangan alat ukur yang mampu memberikan beda fasa dirujuk ke Buku 12 tanpa rincian, dan latihan mengklasifikasikan tiga set data ukur. Kedalaman: tiga latihan klasifikasi dari data ukur lengkap dengan perhitungan R dan X tersiratnya. Notasi: V_rms volt, I_rms ampere, beda fasa derajat dengan keterangan tertinggal atau mendahului; Z hasil dalam ohm polar lalu kartesius. Asumsi dan batas: data ukur dianggap tunak sinusoidal pada satu frekuensi yang dicatat; ketidakpastian alat ukur dan prosedur pengukurannya milik berkas Pengukuran Listrik dan Buku 12. Kesalahan umum: mengabaikan catatan tertinggal atau mendahului pada data ukur sehingga tanda θ_Z tertukar. Keterkaitan: memakai subbab A sampai C dan |Z| Bab 5 subbab C; keterampilan kotak hitam ini menjadi dasar pengukuran faktor daya Buku 5 Bab 14 dan identifikasi beban Buku 12.

</details>

<details>
<summary>E. Pengaruh Sifat Rangkaian terhadap Arah Beda Fasa Tegangan-Arus</summary>

**Brief:** Tujuan: pembaca dapat merangkai pengaruh sifat rangkaian terhadap arah beda fasa sebagai satu pernyataan utuh dua arah. Cakupan: rantai lengkap sifat induktif menyebabkan tegangan mendahului arus menyebabkan faktor daya tertinggal, rantai cermin kapasitif, rantai resistif dengan beda fasa nol, latihan menerjemahkan enam hasil impedansi dan admitansi menjadi kalimat arah beda fasa lengkap, penjelasan mengapa arah beda fasa inilah yang menentukan arah aliran daya reaktif sebagai pratinjau Buku 5, dan penyusunan ringkasan bab sebagai senarai bernomor tiga sifat dengan tiga penandanya. Kedalaman: enam latihan penerjemahan dua arah plus satu senarai ringkasan yang disusun pembaca sendiri sebagai latihan. Notasi: arah dinyatakan konsisten mendahului dan tertinggal sesuai Buku 1 Bab 11 subbab B; sudut derajat bertanda; istilah faktor daya disebut sebagai pratinjau tanpa rumus. Asumsi dan batas: penerjemahan mengandaikan referensi sumber tegangan fasa nol; referensi lain menggeser sudut mutlak tanpa mengubah selisih dan arah relatifnya. Kesalahan umum: menukar pasangan tertinggal dengan kapasitif karena jembatan ingatan tidak pernah dilatih dua arah. Keterkaitan: merangkum Bab 12 dan menyambung Bab 3 subbab D serta Bab 10 subbab B; arah beda fasa ini menjadi penentu tanda daya reaktif Buku 5 Bab 3 dan arah koreksi Buku 6 Bab 4.

</details>

</details>

<details>
<summary><strong>Bab 13: Perhitungan Rangkaian AC dengan Nilai Efektif</strong></summary>

**Fokus bab:** Menyatukan kerja fasor Bab 1 sampai Bab 12 ke dalam disiplin perhitungan bernilai efektif yang konsisten dan teraudit.

**Capaian bab:** Pembaca mampu memilih dan mempertahankan konvensi fasor efektif, mengonversi satuan sebelum berhitung, mengikuti alur kerja baku, dan memeriksa hasil dengan dimensi.

**Batas bab:** Disiplin perhitungan satu pintu; daya reaktif dan semu formal milik Buku 5; pengukuran alat nilai efektif milik Buku 12.

<details>
<summary>A. Konsistensi Pilihan Fasor Puncak atau Fasor Efektif dalam Satu Perhitungan</summary>

**Brief:** Tujuan: pembaca dapat menetapkan satu konvensi fasor di awal perhitungan dan mempertahankannya sampai hasil akhir tanpa campur aduk. Cakupan: dua konvensi yang sah yaitu fasor puncak dengan modulus Vm dan Im serta fasor efektif dengan modulus V_rms dan I_rms yang berbeda faktor √2, penetapan kesepakatan seri ini memakai fasor efektif sebagai baku sesuai Buku 2 Bab 10 subbab C, larangan mencampur kedua konvensi dalam satu rangkaian perhitungan, prosedur menyatakan konvensi di kepala lembar kerja, contoh satu perhitungan yang sengaja dicampur untuk memperlihatkan galat faktor √2 sekitar 41 persen pada besar hasil, dan latihan memperbaiki tiga baris perhitungan yang campur aduk. Kedalaman: tiga latihan perbaikan dengan penjelasan letak dan besar galat tiap kasus. Notasi: Vm dan Im dengan subscript m untuk puncak, V_rms dan I_rms untuk efektif, keduanya dalam volt dan ampere; faktor √2 ≈ 1,414 dinyatakan setiap konversi. Asumsi dan batas: sudut fasa identik pada kedua konvensi sehingga hanya modulus yang berbeda; daya yang dihitung dari fasor efektif langsung benar sementara dari fasor puncak perlu faktor setengah yang dibahas Buku 5 Bab 2. Kesalahan umum: mengambil tegangan puncak dari nama alat lalu memasukkannya ke rumus daya efektif tanpa konversi. Keterkaitan: menyambung Buku 1 Bab 9 dan Buku 2 Bab 10; konsistensi ini menjadi syarat perhitungan daya Buku 5 Bab 2 subbab B dan seluruh studi kasus seri.

</details>

<details>
<summary>B. Alasan Nilai Efektif Menjadi Baku dalam Perhitungan Sistem Tenaga</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa nilai efektif dipilih sebagai baku penamaan dan perhitungan di dunia tenaga listrik. Cakupan: alasan fisis bahwa nilai efektif menyatakan kemampuan menghasilkan kalor yang setara dengan arus searah sesuai Buku 1 Bab 9, alasan praktis bahwa daya rata-rata P = V_rms I_rms cos φ berbentuk paling sederhana dalam nilai efektif, alasan penamaan bahwa tegangan jaringan 220 volt dan 380 volt adalah nilai efektif sehingga seluruh nama peralatan mengikutinya, alasan kerugian bahwa rugi panas konduktor sebanding kuadrat arus efektif, dan contoh membaca pelat nama peralatan sebagai data efektif. Kedalaman: penjelasan empat alasan dengan satu contoh pembacaan pelat nama lengkap. Notasi: V_rms dan I_rms dalam volt dan ampere; P dalam watt; faktor √2 muncul hanya saat menyebut puncak misalnya 311 volt untuk 220 volt efektif. Asumsi dan batas: penamaan efektif berlaku untuk sistem sinusoidal; pada gelombang terdistorsi muncul perbedaan efektif dan rata-rata yang menjadi topik Buku 11 Bab 6. Kesalahan umum: menganggap angka 220 volt pada stop kontak adalah tegangan puncak. Keterkaitan: menyambung Buku 1 Bab 9 dan Buku 2 Bab 10 subbab C; alasan daya akan dibuktikan tuntas pada Buku 5 Bab 2 dan perbedaan akibat distorsi dibahas Buku 11 Bab 6 dan Bab 7.

</details>

<details>
<summary>C. Disiplin Konversi Satuan kV, mA, mH, dan µF sebelum Berhitung</summary>

**Brief:** Tujuan: pembaca dapat menerapkan prosedur konversi satuan ke besaran pokok SI sebelum setiap perhitungan impedansi. Cakupan: tabel konversi dilarang sehingga disajikan senarai bernomor yaitu kilo ke 10³, mili ke 10⁻³, mikro ke 10⁻⁶ untuk volt, ampere, henry, dan farad, alasan konversi awal bahwa rumus ωL dan 1/(ωC) hanya benar dalam satuan pokok, contoh mengonversi 20 kV, 5 mA, 95,5 mH, dan 53 µF ke satuan pokok lengkap dengan pangkat sepuluh, perhitungan X_L dan X_C dari hasil konversi sebagai bukti dampak galat konversi, dan latihan mengonversi sepuluh nilai komponen. Kedalaman: sepuluh latihan konversi diikuti dua perhitungan reaktansi yang memperlihatkan orde besar hasil. Notasi: satuan pokok volt, ampere, henry, farad, ohm, siemens; faktor pangkat sepuluh ditulis eksplisit 10⁻⁶ bukan 0,000001 agar jejak dimensi terbaca; hasil konversi dipakai langsung ke rumus. Asumsi dan batas: awalan lain seperti mega dan nano jarang pada komponen daya 50 Hz dan cukup dikenali pola pangkatnya. Kesalahan umum: memasukkan 53 µF sebagai 53 ke rumus sehingga X_C salah sejuta kali, atau 95,5 mH sebagai 95,5 sehingga X_L salah seribu kali. Keterkaitan: memakai disiplin satuan Buku 1 Bab 4 subbab F; prosedur ini menjadi langkah wajib alur kerja subbab D dan seluruh perhitungan komponen pada Buku 6 sampai Buku 11.

</details>

<details>
<summary>D. Alur Kerja Perhitungan dari Data Diketahui ke Besaran yang Diminta</summary>

**Brief:** Tujuan: pembaca dapat mengikuti dan menuliskan alur kerja baku perhitungan rangkaian AC yang teraudit langkah demi langkah. Cakupan: alur enam langkah yaitu tulis data diketahui dengan satuan pokok, nyatakan konvensi fasor efektif dan referensi fasa, identifikasi besaran diminta dan topologi, pilih alat dari kotak Bab 5 sampai Bab 12, hitung bertahap dengan langkah bernomor dan satuan pada tiap angka, periksa hasil dengan dimensi dan kewajaran orde besar, contoh penerapan alur pada soal singkat satu paragraf, dan latihan menyusun alur untuk dua soal tanpa menghitungnya. Kedalaman: dua latihan penyusunan rencana kerja lengkap enam langkah tanpa eksekusi hitungan. Notasi: langkah bernomor menjadi jejak audit; satuan ditulis pada setiap angka intermediate; referensi fasa dinyatakan di langkah dua sebagai sudut nol. Asumsi dan batas: alur mengandaikan soal keadaan tunak satu frekuensi; soal transien atau multifrekuensi memerlukan perluasan yang dibahas Buku 2 Bab 15 dan Buku 11 Bab 4. Kesalahan umum: langsung menghitung tanpa menulis data dan konvensi sehingga di tengah jalan satuan dan referensi bercampur. Keterkaitan: menyatukan subbab A sampai C dengan kotak alat Bab 5 sampai Bab 12; alur ini menjadi kerangka wajib penyelesaian studi kasus Bab 15 dan seluruh soal Buku 4.

</details>

<details>
<summary>E. Contoh Komprehensif Perhitungan Nilai Efektif dengan Pemeriksaan Dimensi</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan dan meniru satu perhitungan komprehensif yang menjalankan seluruh disiplin bab ini dari data sampai verifikasi. Cakupan: kasus rangkaian seri R = 40 ohm, L = 95,5 mH, C = 53 µF pada sumber 220 volt 50 Hz; konversi satuan ke pokok; penetapan konvensi efektif dan referensi; perhitungan X_L sekitar 30 ohm dan X_C sekitar −60 ohm; Z total 40 − j30 ohm atau 50 ∠ −36,87° ohm; arus efektif 4,4 ∠ +36,87° ampere; tegangan tiap elemen; verifikasi jumlah fasor tegangan; pemeriksaan dimensi tiga langkah kunci; dan simpulan sifat kapasitif. Kedalaman: satu contoh penuh sepuluh langkah dengan satuan tiap angka, tiga pemeriksaan dimensi eksplisit, dan satu paragraf tafsiran. Notasi: seluruh besaran efektif; sudut derajat; nilai antara dibulatkan empat angka signifikan sesuai kebijakan Bab 9 subbab C; hasil akhir dua desimal. Asumsi dan batas: komponen ideal; model nyata dengan DCR dan ESR menjadi versi lanjut pada Bab 14 subbab E; daya tiap elemen tidak dihitung di sini karena milik Buku 5. Kesalahan umum: melewatkan verifikasi jumlah fasor tegangan sehingga galat tanda tidak terdeteksi sampai akhir. Keterkaitan: merangkum Bab 1 sampai Bab 13 dalam satu kasus; kasus serupa dengan komponen nyata dikerjakan pada Bab 14 dan versi tiga fasanya menjadi Buku 10 Bab 4.

</details>

</details>
<details>
<summary><strong>Bab 14: Model Elemen Nyata dan Batas Keberlakuan Model Ideal</strong></summary>

**Fokus bab:** Memperkenalkan model elemen nyata dengan parasitiknya dan menetapkan kapan model ideal masih layak dipakai.

**Capaian bab:** Pembaca mampu menyusun model nyata kumparan dan kapasitor, membaca parameternya dari lembar data, dan memutuskan tingkat model yang dibutuhkan.

**Batas bab:** Model parasitik orde pertama; pengukuran parameter milik berkas Pengukuran Listrik dan Buku 12; model frekuensi tinggi rinci milik berkas Elektronika Analog.

<details>
<summary>A. Resistansi Seri Kumparan (DCR) dan Pengaruhnya pada Impedansi</summary>

**Brief:** Tujuan: pembaca dapat menyusun model nyata kumparan sebagai induktansi dengan resistansi seri dan menghitung perubahan impedansinya. Cakupan: asal DCR dari resistansi kawat lilitan yang diukur pada arus searah, model Z_kumparan = R_DCR + jωL, contoh kumparan L = 0,15 H dengan DCR = 40 ohm pada 50 Hz yang impedansinya bergeser dari 47,12 ∠ 90° ohm ideal menjadi sekitar 61,7 ∠ 49,7° ohm nyata, akibat sudut tidak lagi 90 derajat sehingga ada daya aktif terserap, makna fisis DCR sebagai sumber panas kumparan, dan latihan dua kumparan berbeda DCR. Kedalaman: dua latihan perhitungan model nyata dengan perbandingan sudut dan besar terhadap model ideal. Notasi: R_DCR dalam ohm, L dalam henry, Z dalam ohm polar dan kartesius; istilah DCR didefinisikan pada kemunculan pertama sebagai resistansi kumparan yang terukur pada arus searah. Asumsi dan batas: DCR dianggap tetap terhadap frekuensi; pada frekuensi tinggi resistansi efektif naik karena efek kulit yang menjadi topik subbab C. Kesalahan umum: memakai model induktor murni untuk kumparan daya sehingga menghitung daya aktifnya nol padahal panas DCR nyata. Keterkaitan: memperbaiki contoh Bab 3 subbab F dan Bab 7 subbab E; DCR menjadi parameter kunci beban resonansi Buku 7 Bab 10 dan rugi reaktor Buku 11 Bab 13 subbab C.

</details>

<details>
<summary>B. Resistansi Seri Ekivalen (ESR) dan Induktansi Parasitik Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat menyusun model nyata kapasitor dan menghitung pengaruh ESR serta induktansi parasitiknya. Cakupan: asal ESR dari resistansi pelat, kaki, dan rugi dielektrik yang dimodelkan sebagai resistansi seri, model Z_kapasitor = R_ESR − j/(ωC), contoh kapasitor 50 µF dengan ESR = 0,5 ohm pada 50 Hz yang sudutnya bergeser dari −90 derajat ideal menjadi sekitar −89,5 derajat, induktansi parasitik kaki dan gulungan pelat sebagai induktansi seri kecil yang dominan pada frekuensi tinggi, akibat gabungan ESR dan parasitik terhadap arus ripple kapasitor koreksi, dan latihan dua kapasitor berbeda ESR. Kedalaman: dua latihan perhitungan model nyata dengan pembahasan orde dampak ESR pada sudut di 50 Hz. Notasi: R_ESR dalam ohm dan miliohm, C dalam farad, ESL dalam nanohenry dan mikrohenry; istilah ESR dan ESL diperkenalkan dengan kepanjangannya pada kemunculan pertama. Asumsi dan batas: pada 50 Hz dampak ESR terhadap sudut kecil namun terhadap panas dan umur kapasitor besar; dampak frekuensi tinggi milik subbab C. Kesalahan umum: mengabaikan ESR pada perhitungan arus besar kapasitor bank sehingga rugi panas dan umur layanan ditaksir terlalu optimistis. Keterkaitan: memperbaiki contoh Bab 4 subbab F dan kasus Bab 8 subbab E; ESR menjadi parameter pembanding kualitas kapasitor koreksi Buku 6 Bab 5 dan kapasitor filter Buku 8 Bab 9 subbab E.

</details>

<details>
<summary>C. Batas Frekuensi Keberlakuan Model Ideal dan Gambaran Resonansi Diri</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan batas frekuensi model ideal dan fenomena resonansi diri komponen nyata. Cakupan: kapasitor nyata dengan ESL membentuk rangkaian seri L-C yang beresonansi diri pada frekuensi tertentu sehingga di atasnya kapasitor justru bersifat induktif, kumparan nyata dengan kapasitansi antar lilitan beresonansi diri sehingga di atasnya kumparan bersifat kapasitif, contoh menghitung frekuensi resonansi diri kapasitor 1 µF dengan ESL = 10 nH melalui rumus pratinjau f = 1/(2π√(LC)), pernyataan rentang layak model ideal yaitu jauh di bawah resonansi diri, kenaikan resistansi efektif kumparan karena efek kulit dan efek proksimitas secara kualitatif, dan latihan menaksir frekuensi resonansi diri dua komponen. Kedalaman: dua latihan taksiran frekuensi resonansi diri dengan pembahasan makna batas layak. Notasi: ESL dalam henry hasil konversi nanohenry, C dalam farad, f resonansi diri dalam hertz dan megahertz; rumus resonansi pratinjau Buku 7 Bab 2 dipakai sebagai alat taksiran. Asumsi dan batas: pada jaringan 50 Hz komponen daya bekerja jauh di bawah resonansi diri sehingga model ideal dan koreksi ESR-DCR umumnya cukup; elektronik daya pensakelaran dan filter frekuensi tinggi wajib memeriksa batas ini. Kesalahan umum: memakai kapasitor untuk menyaring riak frekuensi tinggi tanpa memeriksa resonansi dirinya sehingga penyaringan gagal. Keterkaitan: melengkapi subbab A dan B; resonansi diri menjadi peringatan pada filter Buku 8 Bab 9, snubber Buku 6, dan kapasitor tapis keluaran inverter yang pensakelarannya dibahas berkas Elektronika Daya.

</details>

<details>
<summary>D. Membaca Parameter Model Nyata dari Lembar Data Komponen</summary>

**Brief:** Tujuan: pembaca dapat menemukan dan menerjemahkan parameter model nyata dari lembar data komponen ke dalam perhitungan impedansi. Cakupan: jenis data lembar yang relevan yaitu nilai nominal dan toleransi, DCR kumparan, ESR atau faktor rugi tan δ kapasitor, arus maksimum dan kenaikan suhu, contoh menerjemahkan baris data kapasitor dengan tan δ = 0,005 menjadi ESR ≈ tan δ/(ωC) untuk 50 µF pada 50 Hz sekitar 0,32 ohm, contoh menerjemahkan data kumparan 0,15 H dengan DCR 40 ohm dan arus nominal 2 ampere menjadi model dan batas pemakaian, praktik mencatat frekuensi pengukuran data lembar karena parameter diukur pada frekuensi tertentu, dan latihan menerjemahkan dua cuplikan data lembar. Kedalaman: dua latihan penerjemahan data lembar menjadi model impedansi lengkap dengan satuannya. Notasi: tan δ tak bersatuan, ESR dalam ohm, DCR dalam ohm, arus nominal dalam ampere efektif; hubungan ESR ≈ tan δ/(ωC) dinyatakan sebagai hampiran orde pertama. Asumsi dan batas: data lembar produsen berbeda formatnya dan sebagian nilai tipikal bukan jaminan; angka contoh disusun mengikuti pola umum industri dan untuk produk tertentu perlu verifikasi lembar data aslinya. Kesalahan umum: memakai nilai nominal tanpa toleransi sebagai angka pasti dalam perhitungan yang peka. Keterkaitan: memakai subbab A dan B sebagai kerangka model; keterampilan membaca data lembar ini dipakai pemilihan komponen Buku 6 Bab 5, Buku 8, dan validasi model Buku 12 Bab 12.

</details>

<details>
<summary>E. Kriteria Memilih Model Ideal atau Model Nyata sesuai Kebutuhan Analisis</summary>

**Brief:** Tujuan: pembaca dapat memutuskan tingkat kerumitan model yang layak melalui kriteria eksplisit bukan kebiasaan. Cakupan: kriteria keputusan sebagai senarai bernomor yaitu bandingkan dampak parasitik terhadap besaran yang dianalisis, bila pergeseran sudut atau besar di bawah ketelitian yang dibutuhkan maka model ideal cukup, bila analisis menyangkut panas, umur, atau rugi maka model nyata wajib, bila frekuensi kerja mendekati resonansi diri maka model ideal dilarang, contoh keputusan untuk tiga kasus yaitu perhitungan arus beban 50 Hz cukup ideal, perhitungan rugi kapasitor bank wajib ESR, dan filter pensakelaran wajib resonansi diri, serta penerapan keputusan pada kasus Bab 7 subbab E dengan DCR dan ESR yang dihitung ulang sudutnya. Kedalaman: tiga keputusan beralasan plus satu perhitungan ulang kasus nyata lengkap. Notasi: ketelitian kebutuhan dinyatakan persen; dampak parasitik dinyatakan selisih sudut derajat dan selisih besar persen; model terpilih dicatat eksplisit di kepala perhitungan. Asumsi dan batas: keputusan model dicatat sebagai bagian jawaban sehingga pembaca lain dapat mengaudit; perubahan keputusan wajib disertai alasan baru. Kesalahan umum: selalu memakai model ideal karena lebih mudah lalu melaporkan rugi panas nol yang fiktif. Keterkaitan: merangkum Bab 14 dan menyambung kebijakan batas model Buku 1 Bab 12 subbab E; kriteria ini dipakai ulang pada pemilihan model beban Buku 5, filter Buku 8, dan validasi pengukuran Buku 12 Bab 12.

</details>

</details>

<details>
<summary><strong>Bab 15: Aplikasi: Merancang Jaringan Impedansi Sederhana pada 50 Hz</strong></summary>

**Fokus bab:** Workshop perancangan berangka yang memadukan seluruh alat Buku 3 dalam satu tugas rancang-jelas-verifikasi.

**Capaian bab:** Pembaca mampu merancang jaringan impedansi untuk spesifikasi besar dan sudut tertentu, memilih komponen nyata, memverifikasi rancangan, dan mengevaluasi sensitivitasnya.

**Batas bab:** Jaringan satu pintu pasif pada satu frekuensi; rancangan filter sebagai fungsi frekuensi milik Buku 8; ketersediaan komponen pasar perlu verifikasi.

<details>
<summary>A. Menyusun Spesifikasi Target Besar Impedansi dan Sudut Fasanya</summary>

**Brief:** Tujuan: pembaca dapat menerjemahkan kebutuhan aplikasi menjadi spesifikasi impedansi target yang terukur. Cakupan: contoh kebutuhan nyata yaitu jaringan pembatas arus untuk koil kontaktor tambahan yang harus menarik 0,2 ampere dari 220 volt 50 Hz dengan arus tertinggal sekitar 60 derajat, perhitungan spesifikasi target |Z| = 220/0,2 = 1100 ohm dan θ = +60 derajat, konversi target ke komponen R = |Z| cos θ = 550 ohm dan X = |Z| sin θ sekitar 952,6 ohm, pemeriksaan kewajaran daya yang akan terserap R sekitar 22 watt sebagai pertimbangan panas, dan latihan menyusun spesifikasi untuk dua kebutuhan berbeda. Kedalaman: satu spesifikasi penuh empat langkah diikuti dua latihan penyusunan spesifikasi. Notasi: |Z| dalam ohm, θ derajat, R dan X dalam ohm, P taksiran dalam watt; alur spesifikasi mengikuti kerangka kerja Bab 13 subbab D. Asumsi dan batas: spesifikasi satu frekuensi 50 Hz; bila jaringan akan dilalui harmonisa maka spesifikasi tambahan milik Buku 11. Kesalahan umum: menetapkan besar target tanpa sudut sehingga rancangan bebas tak terkendali sifatnya. Keterkaitan: memakai segitiga impedansi Bab 5 subbab C sampai E; spesifikasi ini menjadi masukan pemilihan topologi subbab B dan perhitungan komponen subbab C.

</details>

<details>
<summary>B. Memilih Topologi Seri atau Paralel beserta Nilai Komponennya</summary>

**Brief:** Tujuan: pembaca dapat memilih topologi yang mewujudkan spesifikasi dengan pertimbangan ketersediaan komponen dan disipasi panas. Cakupan: pemetaan spesifikasi R = 550 ohm dan X_L = 952,6 ohm ke topologi seri R-L sebagai pilihan alami, pertimbangan alternatif topologi paralel melalui konversi admitansi Bab 6 dan alasan seri lebih sederhana untuk beban arus kecil, pertimbangan nilai komponen baku yang tersedia di pasar sehingga R dipilih 560 ohm dan L dipilih 3 H dengan X_L sekitar 942 ohm, pemeriksaan ulang spesifikasi dengan nilai baku yaitu |Z| sekitar 1097 ohm dan sudut sekitar 59,3 derajat, dan latihan memilih topologi untuk spesifikasi kapasitif. Kedalaman: satu pemilihan penuh dengan substitusi nilai baku dan pemeriksaan ulang spesifikasi. Notasi: R dalam ohm nilai baku, L dalam henry, X_L dalam ohm; selisih terhadap target dinyatakan persen dan derajat. Asumsi dan batas: ketersediaan nilai baku 560 ohm dan 3 H diasumsikan untuk latihan; pada pelaksanaan nyata ketersediaan pasar perlu verifikasi katalog distributor. Kesalahan umum: mempertahankan nilai hitung eksak yang tidak tersedia lalu merangkai banyak komponen tanpa memeriksa disipasi masing-masing. Keterkaitan: memakai Bab 6 subbab D untuk pertimbangan topologi dan Bab 7 subbab A untuk realisasi seri; nilai baku terpilih menjadi masukan perhitungan detail subbab C.

</details>

<details>
<summary>C. Menghitung Nilai L dan C dari Target Reaktansi dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menghitung nilai induktansi dan kapasitansi dari target reaktansi pada frekuensi kerja secara terbalik. Cakupan: penurunan rumus balik L = X_L/(2πf) dari X_L = 2πfL, contoh menghitung L untuk X_L = 952,6 ohm pada 50 Hz menjadi sekitar 3,03 H lalu pembulatan ke nilai baku 3 H, penurunan rumus balik C = −1/(2πf X_C) untuk target kapasitif, contoh menghitung C untuk X_C = −400 ohm pada 50 Hz menjadi sekitar 7,96 µF lalu pembulatan ke 8,2 µF nilai baku, perhitungan ulang reaktansi dengan nilai baku terpilih, dan latihan menghitung L dan C untuk tiga target reaktansi berbeda. Kedalaman: tiga latihan perhitungan balik lengkap dengan pembulatan ke nilai baku dan perhitungan ulang dampaknya. Notasi: L dalam henry, C dalam farad dan mikrofarad hasil konversi eksplisit, X dalam ohm bertanda, f = 50 Hz; konversi satuan mengikuti disiplin Bab 13 subbab C. Asumsi dan batas: nilai baku mengikuti deret preferensi umum; deret nilai baku yang persis tersedia perlu verifikasi katalog; induktor 3 H berinti besi memiliki DCR signifikan yang wajib masuk model Bab 14 subbab A. Kesalahan umum: menghitung C dari besar X_C positif lalu lupa tanda sehingga hasil rumus negatif tak bermakna. Keterkaitan: membalik Bab 3 subbab C dan Bab 4 subbab C; keterampilan ini menjadi inti penalaan rangkaian resonansi Buku 7 Bab 10 dan pemilihan kapasitor koreksi Buku 6 Bab 5.

</details>

<details>
<summary>D. Memverifikasi Rancangan melalui Perhitungan Ulang Mandiri</summary>

**Brief:** Tujuan: pembaca dapat memverifikasi rancangan jaringan impedansi melalui perhitungan ulang independen sebelum direalisasikan. Cakupan: prosedur verifikasi tiga jalur yaitu perhitungan ulang Z dari nilai komponen terpilih, perhitungan arus dan sudut yang dihasilkan lalu dibandingkan dengan spesifikasi, dan pemeriksaan daya serta disipasi tiap komponen terhadap peringkatnya, contoh verifikasi rancangan subbab B dengan hasil arus sekitar 0,2006 ampere tertinggal 59,3 derajat terhadap spesifikasi 0,2 ampere tertinggal 60 derajat, kriteria penerimaan selisih di bawah 5 persen, dan latihan memverifikasi satu rancangan yang sengaja disisipkan galat. Kedalaman: satu verifikasi penuh tiga jalur dan satu latihan menemukan galat tersisip. Notasi: hasil verifikasi dilaporkan sebagai pasangan angka rancangan terhadap spesifikasi beserta selisih persen; kriteria penerimaan dinyatakan eksplisit sebelum membandingkan. Asumsi dan batas: verifikasi di atas kertas mendahului pengukuran; verifikasi pengukuran dengan alat dan ketidakpastiannya milik Buku 12 dan berkas Pengukuran Listrik. Kesalahan umum: memverifikasi dengan mengulang jalur perhitungan yang sama persis sehingga galat metode tidak terdeteksi. Keterkaitan: memakai budaya periksa silang Bab 9 subbab D; verifikasi ini menjadi langkah kelima alur Bab 13 subbab D dan pola yang sama dipakai verifikasi rancangan filter Buku 8 Bab 15.

</details>

<details>
<summary>E. Mengevaluasi Sensitivitas Rancangan terhadap Toleransi Komponen</summary>

**Brief:** Tujuan: pembaca dapat mengevaluasi rentang keluaran rancangan akibat toleransi komponen dan memutuskan apakah rancangan cukup kokoh. Cakupan: pengertian toleransi sebagai rentang penyimpangan nilai nyata dari nominal misalnya ±5 persen untuk resistor dan ±10 persen untuk kapasitor umum, prosedur evaluasi kasus terburuk dengan menghitung spesifikasi pada kombinasi ekstrem, contoh rancangan subbab B dengan R toleransi ±5 persen dan L toleransi ±10 persen yang menghasilkan rentang arus sekitar 0,18 sampai 0,22 ampere dan rentang sudut sekitar 55 sampai 64 derajat, penilaian apakah rentang masih memenuhi kebutuhan aplikasi, dan latihan mengevaluasi sensitivitas satu rancangan kapasitif. Kedalaman: satu evaluasi kasus terburuk penuh dengan rentang hasil dan keputusan kokoh atau tidak. Notasi: toleransi dalam persen; rentang hasil dalam ampere dan derajat; kombinasi ekstrem dihitung minimal dua yaitu terkecil dan terbesar impedansi. Asumsi dan batas: evaluasi kasus terburuk mengandaikan komponen menyimpang searah yang pesimistis; pendekatan statistik lebih halus dan di luar cakupan; angka toleransi contoh bersifat umum dan untuk komponen tertentu perlu verifikasi lembar data. Kesalahan umum: mengevaluasi sensitivitas hanya pada satu komponen padahal kombinasi dua komponen yang menentukan rentang. Keterkaitan: melengkapi subbab D dan memakai Bab 14 subbab D untuk data toleransi; evaluasi serupa muncul pada penalaan resonansi Buku 7 Bab 12 dan stabilitas keluaran catu daya yang penyearahnya milik berkas Elektronika Daya.

</details>

</details>

</details>
