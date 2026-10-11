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
<details>
<summary><strong>Buku 4: Analisis Rangkaian AC Tunak Sinusoidal</strong></summary>

**Fokus:** Metode analisis sistematis jaringan linier pada keadaan tunak sinusoidal: hukum Kirchhoff fasorial, analisis node, analisis mesh, superposisi satu dan banyak frekuensi, ekivalen Thevenin dan Norton, transfer daya maksimum ke beban kompleks, sumber bergantung, serta verifikasi hasil.

**Posisi dalam seri:** Buku keempat dari dua belas dan jantung analisis rangkaian seri ini; menggeneralisasi alat satu pintu Buku 3 menjadi metode jaringan sebarang, dan menjadi prasyarat langsung daya Buku 5, resonansi Buku 7, transformator Buku 9, dan sistem tiga fasa Buku 10.

**Prasyarat:** Buku 3 seluruhnya, khususnya impedansi dan admitansi Bab 1 sampai Bab 6, reduksi campuran Bab 9, dan pembagi Bab 10 sampai Bab 11; aljabar kompleks Buku 2 Bab 5 sampai Bab 7 dan transformasi fasor Buku 2 Bab 13; konvensi tanda dan referensi Buku 1 Bab 12.

**Jalur inti dan pengayaan:** Seluruh Bab 1 sampai Bab 14 adalah jalur inti yang wajib berurutan karena tiap metode menjadi alat verifikasi metode lain; Bab 15 studi kasus berangka sebagai latihan terpadu. Bukti umum teorema jaringan bersifat pengayaan dan berada di berkas Analisis Rangkaian Listrik.

**Capaian pembelajaran:** Pembaca mampu menyusun dan menyelesaikan sistem persamaan node dan mesh berkoefisien kompleks, menerapkan superposisi untuk sumber sefrekuensi dan berbeda frekuensi, menurunkan ekivalen Thevenin dan Norton termasuk rangkaian bersumber bergantung, menghitung syarat dan daya transfer maksimum ke beban kompleks, memilih metode analisis secara beralasan, serta memverifikasi hasil secara sistematis.

**Batas cakupan:** Bukti umum teorema jaringan yaitu superposisi, Thevenin, Norton, dan transfer daya maksimum milik berkas Analisis Rangkaian Listrik sehingga buku ini hanya menyatakan hasil lalu menerapkannya pada fasor; daya P, Q, S rinci milik Buku 5; aspek efisiensi penyaluran pada transfer daya maksimum milik Buku 6; rangkaian op-amp milik berkas Elektronika Analog; respons transien milik berkas rangkaian orde satu dan orde dua.

<details>
<summary><strong>Bab 1: Hukum Kirchhoff dalam Bentuk Fasor</strong></summary>

**Fokus bab:** Menetapkan hukum Kirchhoff arus dan tegangan dalam bentuk fasor sebagai fondasi seluruh metode analisis buku ini.

**Capaian bab:** Pembaca mampu menulis persamaan KCL dan KVL fasorial pada node dan loop mana pun dengan disiplin arah referensi yang konsisten.

**Batas bab:** Pernyataan dan penerapan hukum; penurunan formal dari kekekalan muatan dan energi tidak diulang dan milik berkas Analisis Rangkaian Listrik.

<details>
<summary>A. Hukum Kirchhoff Arus untuk Jumlah Fasor Arus pada Satu Node</summary>

**Brief:** Tujuan: pembaca dapat menulis hukum Kirchhoff arus dalam bentuk fasor pada sembarang node. Cakupan: pernyataan KCL fasorial yaitu jumlah fasor arus masuk node sama dengan jumlah fasor arus keluar, bentuk setara jumlah aljabar fasor sama dengan nol dengan tanda masuk positif, contoh node tiga cabang dengan I₁ = 4 ∠ 0° A, I₂ = 3 ∠ −90° A masuk dan I₃ keluar yang dihitung 5 ∠ −36,87° A, penegasan bahwa penjumlahan wajib fasorial bukan aritmetik besar, dan latihan dua node berbeda. Kedalaman: satu contoh penuh dengan penjumlahan kartesius eksplisit diikuti dua latihan. Notasi: arus dalam ampere efektif bersudut derajat; node ditandai bulat pada gambar; tanda masuk dan keluar dinyatakan di awal persamaan. Asumsi dan batas: berlaku pada keadaan tunak sinusoidal satu frekuensi; node dengan cabang bersumber arus dibahas langsung tanpa perlakuan khusus. Kesalahan umum: menjumlahkan besar arus 4 + 3 = 7 ampere dan melapor I₃ = 7 ampere padahal hasil fasorialnya 5 ampere. Keterkaitan: menyambung verifikasi KCL Bab 11 subbab D Buku 3 dan menjadi persamaan dasar analisis node Bab 3 buku ini.

</details>

<details>
<summary>B. Hukum Kirchhoff Tegangan untuk Jumlah Fasor Tegangan pada Satu Loop</summary>

**Brief:** Tujuan: pembaca dapat menulis hukum Kirchhoff tegangan dalam bentuk fasor pada sembarang loop. Cakupan: pernyataan KVL fasorial yaitu jumlah fasor tegangan mengelilingi loop tertutup sama dengan nol, disiplin tanda kenaikan dan penurunan tegangan saat mengelilingi loop, contoh loop seri sumber 220 ∠ 0° V dengan dua impedansi yang tegangan fasorialnya berjumlah kembali ke sumber, perbandingan dengan verifikasi Bab 7 subbab C Buku 3 yang memakai prosedur sama, dan latihan dua loop berbeda arah keliling. Kedalaman: satu contoh penuh dengan penjumlahan kartesius eksplisit diikuti dua latihan termasuk satu dengan arah keliling berlawanan. Notasi: tegangan dalam volt efektif bersudut derajat; arah keliling loop dinyatakan eksplisit sebelum menulis persamaan; tanda positif untuk penurunan searah keliling. Asumsi dan batas: berlaku untuk loop pada satu frekuensi; loop yang memuat sumber berbeda frekuensi tidak dapat ditulis dalam satu persamaan fasor dan menjadi topik Bab 9. Kesalahan umum: mencampur tanda konvensi pasif dan arah keliling sehingga satu suku bertanda ganda. Keterkaitan: menyambung Bab 7 subbab A Buku 3 dan menjadi persamaan dasar analisis mesh Bab 5 buku ini.

</details>

<details>
<summary>C. Alasan Kedua Hukum Tetap Berlaku untuk Amplitudo Kompleks</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan secara ringkas mengapa KCL dan KVL bentuk waktu tetap sah setelah ditransformasikan ke fasor. Cakupan: gagasan bahwa transformasi fasor bersifat linier sehingga penjumlahan gelombang sefrekuensi berkorespondensi satu-satu dengan penjumlahan fasornya, akibatnya persamaan jumlah arus sama dengan nol di domain waktu setara dengan persamaan jumlah fasor sama dengan nol, pernyataan bahwa pembuktian formal kekorespondensian ini milik Buku 2 Bab 13 dan berkas Analisis Rangkaian Listrik, contoh numerik kecil memeriksa kesetaraan pada satu node tiga cabang, dan penegasan syarat satu frekuensi sebagai batas kesahihan. Kedalaman: penjelasan konsep dua paragraf dengan satu pemeriksaan numerik kesetaraan domain waktu dan fasor. Notasi: i(t) untuk domain waktu dan I untuk fasor efektif; frekuensi tunggal ω dinyatakan sebagai syarat; Re{} disebut sekali sebagai jembatan kesetaraan. Asumsi dan batas: penjelasan berhenti pada tingkat linieritas transformasi; penurunan lengkap dari kekekalan muatan tidak diulang di sini. Kesalahan umum: mengira fasor adalah besaran fisis yang mengalir di kabel sehingga menjumlahkan fasor berbeda frekuensi. Keterkaitan: menyambung sifat linier transformasi Buku 2 Bab 13 subbab A; syarat satu frekuensi inilah yang melahirkan pemisahan analisis Bab 8 dan Bab 9 buku ini.

</details>

<details>
<summary>D. Disiplin Arah Referensi dan Tanda dalam Persamaan Fasor (menyambung Buku 1 Bab 12)</summary>

**Brief:** Tujuan: pembaca dapat menerapkan disiplin arah referensi secara konsisten sebelum menulis persamaan fasor apa pun. Cakupan: pengulangan terapan konvensi tanda pasif Buku 1 Bab 12 yaitu arus masuk terminal positif tegangan cabang, prosedur menetapkan dan menggambar arah referensi arus tiap cabang sebelum berhitung, aturan bahwa hasil negatif atau sudut terbalik bukan kesalahan melainkan informasi arah sebenarnya, contoh satu cabang yang arus hitungannya bersudut di luar rentang dugaan lalu ditafsirkan, dan latihan memberi arah referensi pada gambar jaringan lima cabang. Kedalaman: satu latihan penandaan gambar lengkap dan satu contoh tafsiran hasil bertanda mengejutkan. Notasi: arah referensi digambar sebagai panah berlabel I₁, I₂, dan seterusnya; sudut derajat; konvensi pasif dinyatakan per cabang. Asumsi dan batas: sekali arah referensi ditetapkan, seluruh persamaan wajib konsisten padanya sampai selesai; mengganti arah di tengah jalan adalah sumber galat tanda terbesar. Kesalahan umum: menulis persamaan KCL dari ingatan gambar tanpa arah referensi tercatat sehingga tanda suku bercampur. Keterkaitan: menerapkan Buku 1 Bab 12 subbab B dan C; disiplin ini menjadi syarat langkah persiapan Bab 2 subbab D dan penelusuran galat Bab 14 subbab E.

</details>

<details>
<summary>E. Contoh Penerapan Kedua Hukum pada Rangkaian Satu Loop</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan satu rangkaian satu loop lengkap memakai kedua hukum Kirchhoff fasorial sebagai miniatur seluruh buku. Cakupan: kasus loop sumber 220 ∠ 0° V seri R = 30 ohm, L dengan X_L = 50 ohm, dan C dengan X_C = −10 ohm; perhitungan Z total 30 + j40 ohm; arus loop 4,4 ∠ −53,13° A; tegangan tiap elemen melalui V = Z I; verifikasi KVL dengan menjumlahkan ketiga tegangan fasorial kembali ke sumber; penentuan sifat induktif dari sudut arus; dan tafsiran bahwa tegangan induktor melebihi tegangan sumber tanpa melanggar KVL. Kedalaman: satu kasus penuh enam langkah dengan satuan tiap angka dan verifikasi eksplisit. Notasi: nilai efektif volt dan ampere; reaktansi ohm bertanda sesuai konvensi Buku 1 Bab 12; sudut derajat; langkah bernomor. Asumsi dan batas: komponen ideal satu frekuensi 50 Hz; kasus ini diselesaikan ulang dengan metode formal Bab 3 dan Bab 5 sebagai pembanding. Kesalahan umum: memverifikasi KVL dengan menjumlahkan besar tegangan aritmetik lalu menyimpulkan ada galat. Keterkaitan: merangkum Bab 1 dan menyambung contoh Bab 7 subbab E Buku 3; loop yang sama diperumit menjadi jaringan dua loop pada Bab 2 subbab E dan studi kasus Bab 15.

</details>

</details>

<details>
<summary><strong>Bab 2: Langkah Persiapan Analisis Rangkaian Fasor</strong></summary>

**Fokus bab:** Menetapkan lima langkah persiapan wajib yang mendahului pemilihan metode dan perhitungan.

**Capaian bab:** Pembaca mampu memverifikasi syarat tunak, mentransformasi rangkaian ke domain fasor, memilih referensi, dan menyusun rencana penyelesaian tertulis.

**Batas bab:** Persiapan dan perencanaan; eksekusi metode milik Bab 3 sampai Bab 13.

<details>
<summary>A. Memastikan Syarat Tunak Sinusoidal Berfrekuensi Tunggal Terpenuhi</summary>

**Brief:** Tujuan: pembaca dapat menjalankan pemeriksaan syarat berlakunya analisis fasor sebelum metode apa pun dipilih. Cakupan: daftar periksa empat syarat yaitu seluruh sumber sinusoidal, seluruh frekuensi sumber sama untuk satu persamaan fasor, rangkaian linier, dan yang diamati keadaan tunak bukan transien, keputusan cabang bila syarat frekuensi tunggal gagal yaitu jalur superposisi banyak frekuensi Bab 9, keputusan cabang bila yang diminta transien yaitu keluar dari cakupan seri ke berkas transien, contoh menilai tiga deskripsi masalah apakah layak fasor atau tidak, dan latihan menilai empat soal. Kedalaman: empat latihan penilaian kelayakan dengan alasan per butir. Notasi: istilah tunak sinusoidal dipakai konsisten dengan Buku 2 Bab 15; frekuensi dinyatakan hertz; tidak ada simbol baru. Asumsi dan batas: daftar periksa ini versi terapan dari daftar Buku 2 Bab 15 subbab E yang diperluas dengan cabang keputusan metode. Kesalahan umum: langsung menulis persamaan fasor untuk soal yang memuat dua frekuensi berbeda. Keterkaitan: menyambung daftar periksa Buku 2 Bab 15; cabang keputusannya mengarah ke Bab 8, Bab 9, atau keluar seri sesuai hasil periksa.

</details>

<details>
<summary>B. Mentransformasi Seluruh Sumber dan Elemen ke Domain Fasor</summary>

**Brief:** Tujuan: pembaca dapat menggambar ulang rangkaian sepenuhnya dalam domain fasor sebagai langkah wajib sebelum analisis. Cakupan: prosedur transformasi tiap sumber waktu menjadi fasor efektif bersudut, transformasi tiap elemen menjadi impedansi atau admitansi pada frekuensi kerja, penggambaran ulang rangkaian dengan label Z dan fasor sumber menggantikan simbol elemen waktu, contoh transformasi jaringan dua loop dari deskripsi waktu ke gambar fasor lengkap, dan latihan mentransformasi satu jaringan tiga cabang. Kedalaman: satu contoh transformasi penuh diikuti satu latihan mandiri dengan kunci gambar. Notasi: sumber ditulis 220 ∠ 0° V bentuk efektif; elemen ditulis Z₁ = 30 + j40 ohm dan seterusnya; frekuensi kerja dicatat di kepala gambar. Asumsi dan batas: gambar fasor hanya sah pada satu frekuensi; untuk Bab 9 digambar terpisah per frekuensi dengan nilai Z berbeda tiap gambar. Kesalahan umum: menganalisis langsung dari gambar waktu sehingga nilai L dan C masuk perhitungan tanpa dikonversi ke reaktansi. Keterkaitan: memakai transformasi Buku 2 Bab 13 dan impedansi Buku 3 Bab 2 sampai Bab 4; gambar fasor ini menjadi bahan wajib metode Bab 3 sampai Bab 13.

</details>

<details>
<summary>C. Memilih Tegangan atau Arus Referensi Berfasa Nol</summary>

**Brief:** Tujuan: pembaca dapat menetapkan referensi fasa nol secara sadar dan menjelaskan mengapa pilihan itu tidak mengubah hasil fisis. Cakupan: aturan memilih sumber utama atau tegangan node kunci sebagai referensi bersudut nol, penjelasan bahwa seluruh sudut lain bersifat relatif terhadap referensi sehingga pergeseran referensi menggeser semua sudut seragam tanpa mengubah selisih fasa mana pun, contoh satu jaringan dihitung dengan dua referensi berbeda lalu selisih fasa cabangnya dibandingkan dan terbukti sama, kebiasaan mencatat pilihan referensi di kepala lembar kerja, dan latihan memilih referensi untuk tiga jaringan. Kedalaman: satu contoh perbandingan dua referensi dengan pemeriksaan invariansi selisih fasa. Notasi: referensi dinyatakan sebagai sudut 0 derajat eksplisit; selisih fasa dalam derajat sebagai besaran invarian; simbol φ dipakai untuk selisih fasa tegangan-arus satu cabang. Asumsi dan batas: invariansi berlaku untuk selisih fasa dan besar; sudut mutlak tiap fasor bergantung referensi dan tidak bermakna fisis sendiri. Kesalahan umum: memberi sudut sembarang pada dua sumber sekaligus tanpa satu pun referensi nol sehingga persamaan penuh sudut tak perlu. Keterkaitan: menyambung konvensi fasor efektif Buku 2 Bab 10 subbab C; pilihan referensi menjadi langkah ketiga alur kerja Bab 13 subbab D Buku 3 dan dipakai konsisten seluruh bab buku ini.

</details>

<details>
<summary>D. Merencanakan Metode Penyelesaian sebelum Mulai Menghitung</summary>

**Brief:** Tujuan: pembaca dapat menyusun rencana tertulis pemilihan metode sehingga perhitungan berjalan terarah dan teraudit. Cakupan: senarai keputusan berurutan yaitu hitung jumlah node esensial dan mesh, bandingkan jumlah persamaan yang dihasilkan tiap metode sesuai pratinjau Bab 7, periksa adanya sumber bergantung yang memengaruhi pilihan Bab 13, periksa apakah yang diminta hanya satu besaran sehingga ekivalen Thevenin Bab 10 mungkin lebih cepat, catatan rencana dalam tiga baris di kepala lembar kerja, dan latihan menyusun rencana untuk dua jaringan berbeda. Kedalaman: dua latihan penyusunan rencana lengkap tanpa eksekusi hitungan. Notasi: jumlah node esensial dan mesh dihitung dari gambar fasor subbab B; nama metode disebut eksplisit dalam rencana; tidak ada simbol baru. Asumsi dan batas: rencana boleh direvisi di tengah jalan bila ditemukan kesulitan, tetapi revisi wajib dicatat agar jejak audit terjaga. Kesalahan umum: mulai menghitung tanpa rencana lalu berganti metode di tengah sehingga dua sistem persamaan tercampur. Keterkaitan: memakai kriteria Bab 7 sebagai isi keputusan; rencana tertulis menjadi langkah keempat alur Bab 13 subbab D Buku 3 dan kerangka kerja studi kasus Bab 15.

</details>

<details>
<summary>E. Contoh Menyusun Rencana Penyelesaian untuk Jaringan Dua Loop</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan perencanaan lengkap satu jaringan dua loop dari deskripsi sampai rencana metode terpilih. Cakupan: kasus jaringan dua loop dengan sumber tegangan 220 ∠ 0° V di loop kiri, sumber 100 ∠ 90° V di loop kanan, cabang tengah Z = 20 + j20 ohm, dan impedansi sisi 30 + j40 ohm serta −j25 ohm; pemeriksaan syarat tunak satu frekuensi; transformasi ke gambar fasor; pemilihan referensi; hitung node esensial dua dan mesh dua sehingga kedua metode setara jumlahnya; keputusan memilih mesh karena kedua sumber adalah sumber tegangan; dan penulisan rencana tiga baris. Kedalaman: satu contoh perencanaan penuh lima langkah berhenti tepat sebelum eksekusi. Notasi: node esensial dan mesh dinyatakan jumlahnya; impedansi dalam ohm kartesius; sumber dalam volt efektif bersudut; rencana ditulis sebagai kalimat tiga baris. Asumsi dan batas: contoh berhenti di rencana; eksekusi jaringan ini dikerjakan pada Bab 6 subbab E dan Bab 15 sebagai pembanding dua metode. Kesalahan umum: menganggap metode node selalu lebih cepat padahal sumber tegangan tanpa resistansi seri membuatnya perlu perlakuan khusus. Keterkaitan: merangkum Bab 2 subbab A sampai D; jaringan yang sama dieksekusi dengan mesh pada Bab 6 subbab E dan dengan node pada Bab 15 subbab C sebagai verifikasi silang.

</details>

</details>

<details>
<summary><strong>Bab 3: Analisis Node Fasor: Menyusun Persamaan</strong></summary>

**Fokus bab:** Menetapkan prosedur penyusunan persamaan tegangan node berkoefisien kompleks dari hukum Kirchhoff arus.

**Capaian bab:** Pembaca mampu menentukan node esensial dan referensi, menulis KCL fasorial per node, dan menyusun sistem persamaan tegangan node.

**Batas bab:** Penyusunan persamaan; penyelesaian sistem kompleks milik Bab 4; perlakuan sumber bergantung milik Bab 13.

<details>
<summary>A. Menentukan Node Esensial dan Node Referensi pada Rangkaian AC</summary>

**Brief:** Tujuan: pembaca dapat mengidentifikasi node esensial dan memilih node referensi yang menguntungkan pada gambar fasor. Cakupan: definisi node esensial sebagai titik pertemuan tiga cabang atau lebih, aturan jumlah persamaan yaitu node esensial dikurangi satu referensi, kriteria memilih referensi yaitu node dengan cabang terbanyak atau node yang terhubung ke sumber tegangan agar tegangan node lain langsung diketahui sebagian, contoh menentukan node esensial dan referensi pada jaringan dua loop Bab 2 subbab E, dan latihan menghitung jumlah persamaan tiga jaringan berbeda. Kedalaman: tiga latihan penghitungan jumlah persamaan dengan pemilihan referensi beralasan. Notasi: node referensi ditandai simbol bumi pada gambar; tegangan node ditulis V₁, V₂ relatif terhadap referensi dalam volt efektif; jumlah persamaan dinyatakan N − 1 untuk N node esensial. Asumsi dan batas: node yang hanya memisahkan dua elemen seri bukanlah node esensial dan boleh dilebur; peleburan ini mengurangi jumlah persamaan dan wajib digambar ulang. Kesalahan umum: menghitung semua titik sambungan sebagai node esensial sehingga sistem persamaan membengkak tanpa perlu. Keterkaitan: memakai gambar fasor Bab 2 subbab B; jumlah persamaan ini menjadi pertimbangan utama pemilihan metode Bab 7 subbab A.

</details>

<details>
<summary>B. Menulis Hukum Kirchhoff Arus di Setiap Node dalam Bentuk Fasor</summary>

**Brief:** Tujuan: pembaca dapat menulis satu persamaan KCL fasorial yang benar untuk tiap node esensial. Cakupan: prosedur per node yaitu daftar arus cabang keluar node sebagai kebiasaan tanda seragam, penulisan tiap arus cabang melalui tegangan node dan impedansi cabang, penyusunan persamaan jumlah arus keluar sama dengan nol atau sama dengan sumber arus masuk, contoh menulis KCL pada dua node jaringan Bab 2 subbab E, dan latihan menulis persamaan tiga node tanpa menyelesaikannya. Kedalaman: tiga latihan penulisan persamaan dengan kunci yang membandingkan bentuk suku demi suku. Notasi: arus keluar positif sebagai kebiasaan yang dinyatakan sekali dan dipakai seragam; V node dalam volt; Z cabang dalam ohm; I = (V_a − V_b)/Z ditulis sebagai pola baku. Asumsi dan batas: kebiasaan tanda bebas dipilih asal seragam; campuran kebiasaan masuk dan keluar dalam satu sistem adalah sumber galat tanda utama. Kesalahan umum: menulis (V_b − V_a)/Z untuk cabang yang sama yang di node lain ditulis (V_a − V_b)/Z sehingga tanda suku tak konsisten. Keterkaitan: memakai KCL Bab 1 subbab A dan pola arus cabang subbab C bab ini; persamaan yang tersusun menjadi sistem yang diselesaikan Bab 4.

</details>

<details>
<summary>C. Menyatakan Arus Cabang sebagai Selisih Tegangan Node dibagi Impedansi</summary>

**Brief:** Tujuan: pembaca dapat menguasai pola aljabar tunggal yang menjadi bahan baku setiap suku persamaan node. Cakupan: penurunan pola I_ab = (V_a − V_b)/Z_ab dari hukum Ohm fasorial Buku 3 Bab 1 subbab B, bentuk admitansi yang setara I_ab = (V_a − V_b) Y_ab dan kapan lebih praktis, kasus cabang bersumber tegangan yang memerlukan node tambahan atau perlakuan sumber sebagai pasangan constraints, contoh menyatakan lima arus cabang jaringan tiga node dalam pola ini, dan latihan menulis pola untuk enam cabang berbeda jenis. Kedalaman: enam latihan penulisan pola cabang termasuk satu cabang bersumber tegangan yang ditandai khusus. Notasi: V_a dan V_b dalam volt efektif; Z dalam ohm dan Y dalam siemens; cabang bersumber tegangan ditandai sebagai kendala tambahan bukan suku admitansi. Asumsi dan batas: pola mengandaikan arah referensi arus dari a ke b tercatat pada gambar; tanpa catatan arah, tanda selisih rawan terbalik. Kesalahan umum: membagi selisih tegangan dengan admitansi atau mengalikan dengan impedansi karena tertukar pola. Keterkaitan: memakai hukum Ohm fasorial Buku 3 Bab 1 dan admitansi Buku 3 Bab 6; pola ini menjadi suku penyusun sistem Bab 3 subbab D dan juga bahan persamaan mesh melalui dualitas Bab 5.

</details>

<details>
<summary>D. Menyusun Persamaan Menjadi Sistem Linier Tegangan Node Kompleks</summary>

**Brief:** Tujuan: pembaca dapat merangkai persamaan per node menjadi satu sistem linier berkoefisien kompleks dalam bentuk matriks. Cakupan: pengelompokan suku per peubah sehingga sistem terbaca sebagai jumlah koefisien kali V node sama dengan ruas kanan sumber, pengenalan bentuk matriks G V = I dengan G matriks admitansi kompleks, sifat simetri matriks untuk rangkaian tanpa sumber bergantung sebagai alat periksa penyusunan, contoh menyusun sistem dua peubah jaringan Bab 2 subbab E lengkap dengan matriksnya, dan latihan menyusun sistem tiga node. Kedalaman: satu contoh penyusunan penuh dua peubah dan satu latihan tiga peubah dengan kunci matriks. Notasi: peubah V₁ dan V₂ dalam volt kompleks; koefisien dalam siemens; matriks ditulis dalam kurung siku baris demi baris; ruas kanan dalam ampere. Asumsi dan batas: penyusunan berhenti di sistem; teknik penyelesaiannya milik Bab 4; sumber bergantung membuat matriks tak simetris dan perlakuannya milik Bab 13. Kesalahan umum: memasukkan admitansi cabang bersama hanya ke satu persamaan padahal ia muncul di kedua persamaan node dengan tanda berlawanan. Keterkaitan: merangkum subbab A sampai C bab ini; sistem yang tersusun diselesaikan Bab 4 subbab A dan B serta diverifikasi simetrinya pada Bab 14 subbab C.

</details>

<details>
<summary>E. Contoh Penyusunan Persamaan Node untuk Rangkaian Tiga Node</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan penyusunan lengkap sistem node tiga peubah pada jaringan berangka nyata sampai bentuk siap selesaikan. Cakupan: kasus jaringan tiga node esensial selain referensi dengan cabang admitansi Y₁ = 0,02 S, Y₂ = −j0,04 S, Y₃ = 0,01 + j0,02 S dan sumber arus 2 ∠ 0° A serta 1 ∠ 90° A; penulisan KCL tiap node; penyusunan sistem 3 × 3 dalam bentuk matriks; pemeriksaan simetri koefisien silang; pencatatan rencana penyelesaian untuk Bab 4; dan latihan menyusun sistem jaringan tiga node berbeda data. Kedalaman: satu contoh penyusunan penuh berhenti di sistem matriks diikuti satu latihan mandiri. Notasi: admitansi dalam siemens kartesius; arus sumber dalam ampere efektif bersudut; matriks 3 × 3 dituliskan lengkap; peubah V₁ sampai V₃ dalam volt. Asumsi dan batas: contoh berhenti sebelum penyelesaian karena teknik eliminasi dan Cramer tiga peubah adalah isi Bab 4 subbab A dan B. Kesalahan umum: terburu-buru menyelesaikan dengan kalkulator sebelum sistem diperiksa simetri dan satuannya. Keterkaitan: menjadi bahan kerja Bab 4 subbab E yang menyelesaikan sistem ini tuntas; jaringan tiga node serupa muncul sebagai beban latihan verifikasi Bab 14 subbab C.

</details>

</details>

<details>
<summary><strong>Bab 4: Analisis Node Fasor: Menyelesaikan Sistem Persamaan Kompleks</strong></summary>

**Fokus bab:** Menguasai teknik penyelesaian sistem linier berkoefisien kompleks dan penurunan besaran cabang dari tegangan node.

**Capaian bab:** Pembaca mampu menyelesaikan sistem dua dan tiga peubah dengan eliminasi atau Cramer, menjaga konsistensi bentuk, dan menghitung arus cabang dari hasilnya.

**Batas bab:** Teknik aljabar linier kompleks terapan; teori determinan umum milik berkas matematika; verifikasi daya rinci milik Buku 5.

<details>
<summary>A. Metode Eliminasi dan Substitusi untuk Persamaan Linier Kompleks</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan sistem persamaan kompleks dengan eliminasi dan substitusi secara tertib. Cakupan: prosedur eliminasi yang identik dengan sistem riil hanya aritmetikanya kompleks, aturan operasi yaitu penjumlahan suku dalam kartesius dan perkalian pembagi dalam polar sesuai Buku 2 Bab 5 dan Bab 6, contoh menyelesaikan sistem dua peubah dari Bab 3 subbab D langkah demi langkah sampai V₁ dan V₂ diperoleh, kebiasaan menuliskan tiap operasi antara agar galat terlacak, dan latihan menyelesaikan sistem dua peubah berbeda. Kedalaman: satu contoh penuh bertahap dan satu latihan mandiri dengan kunci per langkah. Notasi: peubah dalam volt kompleks; koefisien dalam siemens; tiap langkah dinomori; hasil akhir disajikan kartesius dan polar. Asumsi dan batas: eliminasi paling praktis untuk dua peubah; untuk tiga peubah atau lebih Cramer atau alat bantu lebih tertib sebagaimana dibahas subbab B. Kesalahan umum: membagi persamaan dalam bentuk kartesius sehingga tiap suku terbagi rumit; pembagian wajib polar atau konjugat. Keterkaitan: memakai aritmetika Buku 2 Bab 5 sampai Bab 7; sistem yang diselesaikan berasal dari Bab 3 subbab D dan hasilnya diolah subbab D bab ini.

</details>

<details>
<summary>B. Metode Determinan Cramer untuk Sistem Kompleks Dua dan Tiga Peubah</summary>

**Brief:** Tujuan: pembaca dapat menerapkan aturan Cramer pada sistem berkoefisien kompleks dua dan tiga peubah. Cakupan: pernyataan aturan Cramer yaitu peubah sama dengan determinan matriks kolom terganti dibagi determinan matriks koefisien, perhitungan determinan 2 × 2 dan 3 × 3 dengan aritmetika kompleks termasuk kofaktor 3 × 3, contoh menyelesaikan sistem 2 × 2 jaringan Bab 3 subbab D melalui Cramer lalu dibandingkan hasilnya dengan eliminasi subbab A, contoh kerangka determinan 3 × 3 sistem Bab 3 subbab E, dan latihan satu sistem 2 × 2 dan satu kerangka 3 × 3. Kedalaman: satu contoh 2 × 2 penuh dengan verifikasi silang dan satu kerangka 3 × 3 yang dihitung determinan utamanya saja. Notasi: determinan ditulis det atau garis tegak; elemen matriks dalam siemens kompleks; hasil peubah dalam volt; perkalian silang determinan memakai aturan polar Buku 2 Bab 6. Asumsi dan batas: determinan nol berarti sistem singular dan menandakan kesalahan penyusunan atau referensi ganda; penanganannya dibahas sebagai periksa Bab 14 subbab E. Kesalahan umum: salah tanda kofaktor baris tengah pada determinan 3 × 3 sehingga seluruh hasil bergeser. Keterkaitan: memakai determinan Buku 2 Bab 8 bila tersedia atau dihitung langsung di sini; hasilnya dibandingkan eliminasi subbab A sebagai verifikasi metode dan menjadi pembanding pada contoh subbab E.

</details>

<details>
<summary>C. Menjaga Konsistensi Bentuk Polar dan Kartesius selama Perhitungan</summary>

**Brief:** Tujuan: pembaca dapat menerapkan aturan pilih bentuk secara disiplin selama penyelesaian sistem kompleks. Cakupan: kartu aturan yaitu penjumlahan dan pengurangan dalam kartesius, perkalian dan pembagian dalam polar, larangan menyimpan hasil hanya dalam satu bentuk ketika langkah berikutnya memerlukan bentuk lain, kebijakan ketelitian empat angka signifikan selama proses dan dua desimal pada laporan sesuai Buku 3 Bab 9 subbab C, contoh satu baris perhitungan yang memperlihatkan konversi bentuk di titik yang tepat, dan latihan memperbaiki tiga baris perhitungan yang bentuknya tertukar. Kedalaman: tiga latihan perbaikan dengan penjelasan letak ketidakefisienan atau galat tiap baris. Notasi: bentuk ganda ditulis berdampingan pada hasil antara kunci; sudut derajat; faktor konversi polar-kartesius memakai cos dan sin yang dihitung eksplisit. Asumsi dan batas: aturan ini mengikat seluruh perhitungan buku ini dan buku lanjut; penyimpangan diperbolehkan hanya untuk langkah trivial yang dicatat. Kesalahan umum: menjumlahkan dua fasor langsung dalam polar dengan menjumlahkan besar dan sudutnya. Keterkaitan: menerapkan Buku 2 Bab 4 dan kebijakan Buku 3 Bab 9 subbab C; disiplin ini menjadi salah satu butir penelusuran galat Bab 14 subbab D.

</details>

<details>
<summary>D. Menghitung Arus Cabang dari Tegangan Node yang Diperoleh</summary>

**Brief:** Tujuan: pembaca dapat menurunkan seluruh besaran cabang dari solusi tegangan node sebagai langkah penutup analisis. Cakupan: prosedur menghitung arus tiap cabang melalui pola I_ab = (V_a − V_b)/Z_ab dari subbab hasil, perhitungan tegangan elemen individual bila satu cabang memuat beberapa elemen seri melalui pembagi tegangan Buku 3 Bab 10, contoh menurunkan tiga arus cabang dari solusi sistem Bab 3 subbab D, verifikasi KCL pada satu node memakai arus hasil sebagai periksa cepat, dan latihan menurunkan arus cabang dari satu solusi node tiga peubah. Kedalaman: satu contoh penurunan tiga arus dengan verifikasi node dan satu latihan mandiri. Notasi: V node hasil dalam volt polar untuk pembagian; arus cabang dalam ampere efektif bersudut; verifikasi KCL ditulis sebagai penjumlahan kartesius yang hasilnya nol. Asumsi dan batas: penurunan arus cabang mengandaikan solusi node sudah benar; bila verifikasi KCL gagal, penelusuran kembali ke penyusunan Bab 3 bukan ke langkah ini. Kesalahan umum: menghitung arus cabang dari besar tegangan node saja tanpa sudut sehingga informasi fasa hilang. Keterkaitan: memakai pola Bab 3 subbab C dan pembagi Buku 3 Bab 10; verifikasi KCL-nya menjadi praktik awal budaya periksa Bab 14 subbab C.

</details>

<details>
<summary>E. Contoh Lengkap Analisis Node dengan Angka Nyata dan Verifikasi Hasil</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan analisis node utuh dari gambar fasor sampai verifikasi akhir pada jaringan berangka nyata. Cakupan: kasus jaringan dua node esensial dengan sumber tegangan 220 ∠ 0° V yang ditransformasikan lebih dahulu ke bentuk sumber arus ekivalen agar node murni, admitansi cabang 0,02 S dan 0,01 − j0,02 S dan 0,025 S, penyusunan sistem dua peubah, penyelesaian dengan Cramer, penurunan tiga arus cabang, verifikasi KCL kedua node, verifikasi silang satu loop dengan KVL, dan simpulan besaran yang diminta. Kedalaman: satu kasus penuh delapan langkah dengan satuan tiap angka dan dua verifikasi eksplisit. Notasi: seluruh besaran efektif; admitansi siemens; arus ampere; volt node; sudut derajat; langkah bernomor sebagai jejak audit. Asumsi dan batas: transformasi sumber ke Norton dipakai sebagai kemudahan dan dasar transformasinya milik Bab 11 subbab C; tanpa transformasi pun node tetap dapat disusun dengan kendala sumber tegangan. Kesalahan umum: lupa mengembalikan efek transformasi ketika yang diminta arus melalui sumber tegangan aslinya. Keterkaitan: merangkum Bab 3 dan Bab 4; jaringan sejenis diselesaikan ulang dengan mesh pada Bab 6 subbab E sebagai pembanding metode dan menjadi pola studi kasus Bab 15.

</details>

</details>

<details>
<summary><strong>Bab 5: Analisis Mesh Fasor: Menyusun Persamaan</strong></summary>

**Fokus bab:** Menetapkan prosedur penyusunan persamaan arus mesh berkoefisien kompleks dari hukum Kirchhoff tegangan.

**Capaian bab:** Pembaca mampu mengidentifikasi mesh, menulis KVL fasorial per mesh termasuk cabang bersama, dan menyusun sistem arus mesh.

**Batas bab:** Penyusunan persamaan mesh; penyelesaian sistem milik Bab 6; sumber bergantung milik Bab 13; mesh pada rangkaian tak planar tidak dibahas.

<details>
<summary>A. Definisi Mesh dan Arus Mesh beserta Konvensi Arahnya</summary>

**Brief:** Tujuan: pembaca dapat membedakan mesh dari loop umum dan menetapkan arus mesh dengan konvensi arah seragam. Cakupan: definisi mesh sebagai loop yang tidak memuat loop lain di dalamnya pada rangkaian planar, gagasan arus mesh sebagai arus khayal yang mengalir mengelilingi satu mesh, konvensi arah seragam searah jarum jam yang ditetapkan sekali untuk seluruh analisis, hubungan arus cabang sebagai kombinasi aljabar arus mesh pada cabang bersama, contoh mengidentifikasi tiga mesh pada jaringan planar dan menandai arus Iₐ, I_b, I_c, dan latihan mengidentifikasi mesh dua jaringan. Kedalaman: dua latihan identifikasi mesh dengan penandaan arus dan arah. Notasi: arus mesh ditulis Iₐ, I_b, dan seterusnya dalam ampere efektif; arah searah jarum jam dinyatakan sebagai kesepakatan; cabang bersama ditandai. Asumsi dan batas: metode mesh hanya berlaku pada rangkaian planar yang dapat digambar tanpa cabang bersilangan; jaringan tak planar diarahkan ke metode node. Kesalahan umum: menganggap setiap loop adalah mesh sehingga jumlah persamaan berlebih dan sistem tak bebas. Keterkaitan: menjadi pasangan dual analisis node Bab 3; syarat planar dan pemilihan metode dibahas Bab 7 subbab C.

</details>

<details>
<summary>B. Menulis Hukum Kirchhoff Tegangan per Mesh dalam Bentuk Fasor</summary>

**Brief:** Tujuan: pembaca dapat menulis persamaan KVL fasorial yang benar untuk tiap mesh dengan impedansi sendiri dan bersama. Cakupan: prosedur per mesh yaitu mengelilingi mesh searah konvensi dan menjumlahkan penurunan tegangan fasorial sama dengan kenaikan sumber, pola suku impedansi sendiri Z_sendiri I_mesh dan suku impedansi bersama dengan tanda negatif Z_bersama I_mesh_tetangga, contoh menulis dua persamaan mesh jaringan Bab 2 subbab E, latihan menulis persamaan tiga mesh tanpa menyelesaikan, dan pemeriksaan cepat koefisien silang yang wajib simetris untuk rangkaian tanpa sumber bergantung. Kedalaman: satu contoh dua persamaan penuh dan satu latihan tiga persamaan dengan kunci simetri. Notasi: Z sendiri dan bersama dalam ohm kartesius; sumber dalam volt efektif; persamaan disusun dengan peubah berurutan Iₐ lalu I_b; koefisien silang diperiksa sama. Asumsi dan batas: pola tanda negatif suku bersama lahir dari arah mesh seragam searah jarum jam; bila konvensi arah dicampur, pola wajib diturunkan ulang per cabang bersama. Kesalahan umum: melupakan suku impedansi bersama atau menulisnya bertanda positif. Keterkaitan: memakai KVL Bab 1 subbab B; sistem yang tersusun diselesaikan Bab 6 subbab A dan simetri koefisiennya menjadi alat periksa Bab 14 subbab C.

</details>

<details>
<summary>C. Menangani Cabang yang Dipakai Bersama oleh Dua Mesh</summary>

**Brief:** Tujuan: pembaca dapat menurunkan arus dan tegangan cabang bersama dari dua arus mesh yang memakainya. Cakupan: aturan arus cabang bersama sebagai selisih dua arus mesh sesuai arah referensi yaitu I_cabang = Iₐ − I_b untuk arah referensi searah Iₐ, contoh menghitung arus cabang tengah jaringan dua loop dari solusi sementara, penurunan tegangan cabang bersama melalui Z bersama kali arus selisih sebagai bahan verifikasi KVL dua mesh sekaligus, kasus khusus cabang bersama yang memuat sumber tegangan sehingga muncul di ruas kanan kedua persamaan dengan tanda berlawanan, dan latihan menurunkan arus dua cabang bersama dari data arus mesh. Kedalaman: dua latihan penurunan arus cabang bersama termasuk satu kasus dengan sumber di cabang bersama. Notasi: arah referensi arus cabang dinyatakan eksplisit pada gambar sebelum rumus selisih ditulis; arus dalam ampere efektif; tegangan dalam volt. Asumsi dan batas: aturan selisih mengandaikan kedua arus mesh berarah seragam; tanda hasil negatif berarti arah sebenarnya berlawanan referensi dan itu informasi sah. Kesalahan umum: melaporkan arus cabang bersama sebagai salah satu arus mesh saja padahal ia selisih keduanya. Keterkaitan: memakai Bab 5 subbab A dan B; arus cabang hasil selisih ini menjadi bahan verifikasi KCL Bab 6 subbab C dan interpretasi studi kasus Bab 15 subbab E.

</details>

<details>
<summary>D. Menyusun Persamaan Menjadi Sistem Linier Arus Mesh Kompleks</summary>

**Brief:** Tujuan: pembaca dapat merangkai persamaan mesh menjadi sistem linier berkoefisien kompleks dalam bentuk matriks. Cakupan: pengelompokan suku menjadi matriks Z I = V dengan Z matriks impedansi kompleks, sifat simetri matriks Z untuk rangkaian tanpa sumber bergantung sebagai cermin sifat matriks admitansi Bab 3 subbab D, contoh menyusun sistem 2 × 2 jaringan Bab 2 subbab E lengkap dengan matriks impedansinya, dualitas penyusunan node dan mesh sebagai satu paragraf pemantapan, dan latihan menyusun sistem 3 × 3 dari data tiga mesh. Kedalaman: satu contoh 2 × 2 penuh dan satu latihan 3 × 3 dengan kunci matriks. Notasi: koefisien matriks dalam ohm kartesius; peubah Iₐ sampai I_c dalam ampere; ruas kanan volt efektif; diagonal utama adalah jumlah impedansi mesh sendiri. Asumsi dan batas: penyusunan berhenti di sistem; penyelesaian dan penurunan arus cabang milik Bab 6; sumber bergantung merusak simetri dan ditangani Bab 13 subbab C. Kesalahan umum: menulis diagonal utama hanya impedansi cabang luar dan melupakan impedansi bersama yang juga dilalui arus mesh itu. Keterkaitan: cermin Bab 3 subbab D; dualitas node-mesh ini menjadi bahan pertimbangan pemilihan metode Bab 7 dan sistemnya diselesaikan Bab 6 subbab A.

</details>

<details>
<summary>E. Contoh Penyusunan Persamaan Mesh untuk Rangkaian Dua Mesh</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan penyusunan lengkap sistem mesh dua peubah pada jaringan Bab 2 subbab E sampai bentuk siap selesaikan. Cakupan: penandaan dua arus mesh searah jarum jam pada gambar fasor; identifikasi impedansi sendiri mesh kiri 60 + j40 ohm dan mesh kanan 20 − j5 ohm serta impedansi bersama 20 + j20 ohm; penulisan dua persamaan KVL; penyusunan matriks 2 × 2; pemeriksaan simetri koefisien silang −20 − j20 pada kedua posisi; penulisan ruas kanan dari kedua sumber dengan tanda sesuai arah keliling; dan pencatatan rencana penyelesaian Cramer untuk Bab 6. Kedalaman: satu contoh penyusunan penuh enam langkah berhenti tepat di sistem matriks. Notasi: impedansi ohm kartesius; sumber 220 ∠ 0° V dan 100 ∠ 90° V; koefisien silang negatif sesuai pola subbab B; peubah Iₐ dan I_b ampere. Asumsi dan batas: contoh memakai jaringan yang sama dengan rencana Bab 2 subbab E agar pembaca melihat kesinambungan persiapan dan penyusunan; penyelesaiannya sengaja tidak dicampur ke bab ini. Kesalahan umum: menulis ruas kanan mesh kanan sebagai 100 ∠ 90° tanpa memeriksa arah keliling terhadap polaritas sumber. Keterkaitan: mewujudkan rencana Bab 2 subbab E; sistem ini diselesaikan tuntas Bab 6 subbab A dan E lalu dibandingkan dengan solusi node Bab 15 subbab C.

</details>

</details>
<details>
<summary><strong>Bab 6: Analisis Mesh Fasor: Penyelesaian dan Verifikasi</strong></summary>

**Fokus bab:** Menyelesaikan sistem arus mesh berkoefisien kompleks, menurunkan arus cabang, dan memverifikasi hasil secara ganda.

**Capaian bab:** Pembaca mampu menyelesaikan sistem mesh dua dan tiga peubah, menghitung arus cabang dari kombinasi arus mesh, dan melacak kesalahan aljabar kompleks.

**Batas bab:** Penyelesaian dan verifikasi mesh; perbandingan pilihan metode milik Bab 7; sumber bergantung milik Bab 13.

<details>
<summary>A. Menyelesaikan Sistem Persamaan Linier Kompleks Arus Mesh</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan sistem arus mesh dengan teknik aljabar kompleks yang tepat. Cakupan: penyelesaian sistem 2 × 2 dari Bab 5 subbab E melalui Cramer dengan determinan utama dan dua determinan pengganti, perhitungan tiap determinan dalam kartesius dan pembagian hasil dalam polar, penyajian Iₐ dan I_b dalam kedua bentuk, pemeriksaan determinan utama tidak nol, dan latihan menyelesaikan sistem 2 × 2 berbeda data. Kedalaman: satu contoh penuh tiga determinan diikuti satu latihan mandiri dengan kunci. Notasi: determinan dalam satuan ohm kuadrat untuk 2 × 2; arus hasil dalam ampere efektif bersudut derajat; tiap operasi dinomori. Asumsi dan batas: untuk sistem 3 × 3 prosedur sama dengan kofaktor baris pertama sebagaimana kerangka Bab 4 subbab B; alat bantu hitung kompleks diperbolehkan asal langkah antara tetap dituliskan. Kesalahan umum: menghitung determinan dengan mengalikan besar dan menjumlahkan sudut tanpa memperluas suku silang kartesius. Keterkaitan: memakai Cramer Bab 4 subbab B dan sistem Bab 5 subbab E; hasilnya diolah subbab B dan C bab ini.

</details>

<details>
<summary>B. Menghitung Arus Cabang dari Kombinasi Arus-Arus Mesh</summary>

**Brief:** Tujuan: pembaca dapat menurunkan arus setiap cabang dari solusi arus mesh sesuai aturan cabang sendiri dan cabang bersama. Cakupan: aturan cabang luar yang arusnya sama dengan arus meshnya dan cabang bersama yang arusnya selisih dua arus mesh sesuai arah referensi, contoh menurunkan tiga arus cabang jaringan dua mesh dari hasil subbab A termasuk cabang tengah sebagai selisih, penyajian tiap arus cabang dalam polar dengan sudutnya, penandaan arah arus sebenarnya pada gambar hasil, dan latihan menurunkan empat arus cabang dari solusi tiga mesh. Kedalaman: satu contoh tiga cabang penuh dan satu latihan empat cabang dengan kunci. Notasi: I_cabang = Iₐ untuk cabang luar dan I_cabang = Iₐ − I_b untuk cabang bersama; arus ampere efektif; sudut derajat; arah sebenarnya ditandai panah tebal pada gambar. Asumsi dan batas: aturan selisih mengandaikan konvensi arah mesh seragam searah jarum jam dari Bab 5 subbab A. Kesalahan umum: melaporkan arus cabang bersama sebagai jumlah alih-alih selisih karena lupa arah kedua mesh berlawanan di cabang itu. Keterkaitan: memakai Bab 5 subbab C; arus cabang ini menjadi bahan verifikasi subbab C dan interpretasi daya studi kasus Bab 15 subbab E.

</details>

<details>
<summary>C. Memverifikasi Hasil dengan Hukum Kirchhoff Arus pada Satu Node</summary>

**Brief:** Tujuan: pembaca dapat menjadikan satu node yang belum terpakai sebagai tempat verifikasi silang hasil mesh. Cakupan: gagasan bahwa analisis mesh memakai KVL sehingga KCL pada satu node menjadi periksa yang benar-benar independen, prosedur menjumlahkan fasor arus cabang yang bertemu di satu node secara kartesius dan menuntut hasil nol, contoh verifikasi pada simpul cabang tengah jaringan dua mesh memakai arus hasil subbab B, kriteria penerimaan selisih hanya sebesar pembulatan, dan latihan memverifikasi satu node jaringan tiga mesh. Kedalaman: satu verifikasi penuh berangka dan satu latihan mandiri dengan kunci. Notasi: arus masuk node positif dan keluar negatif dinyatakan sekali; penjumlahan kartesius komponen real dan imajiner ditulis terpisah; sisa dinyatakan dalam miliampere. Asumsi dan batas: satu node cukup sebagai periksa cepat; kegagalan verifikasi menunjuk galat di penyusunan Bab 5 atau penyelesaian subbab A bukan di penurunan arus cabang yang polanya mekanis. Kesalahan umum: memverifikasi dengan KVL pada mesh yang persis dipakai menyusun persamaan sehingga verifikasi tidak independen. Keterkaitan: memakai KCL Bab 1 subbab A; budaya verifikasi independen ini menjadi butir Bab 14 subbab C dan pola verifikasi node-mesh studi kasus Bab 15 subbab D.

</details>

<details>
<summary>D. Kesalahan Hitung yang Tipikal pada Aljabar Kompleks dan Pelacakannya</summary>

**Brief:** Tujuan: pembaca dapat mengenali lima kesalahan aljabar kompleks paling sering dan prosedur melacaknya. Cakupan: senarai lima galat tipikal yaitu tanda suku impedansi bersama terbalik, pembagian dilakukan dalam kartesius tanpa konjugat, sudut tertukar antara derajat dan radian pada alat hitung, konversi polar ke kartesius dengan cos dan sin tertukar, serta pembulatan dini di tengah proses, gejala hasil tiap galat misalnya arus berorde tidak wajar atau verifikasi node gagal besar, prosedur pelacakan mundur dari verifikasi gagal ke langkah bernomor, contoh menemukan satu galat yang sengaja disisipkan pada sistem dua mesh, dan latihan melacak galat pada tiga baris perhitungan. Kedalaman: tiga latihan pelacakan dengan penunjukan langkah penyebab dan perbaikannya. Notasi: langkah bernomor dari Bab 4 subbab A menjadi jejak yang dilacak; gejala dinyatakan sebagai selisih persen terhadap nilai wajar. Asumsi dan batas: daftar galat berlaku untuk perhitungan tangan dan alat hitung; galat alat bantu numerik seperti singularitas semu dibahas Bab 14 subbab E. Kesalahan umum: mengulang seluruh perhitungan dari awal alih-alih melacak mundur sehingga galat yang sama terulang. Keterkaitan: melengkapi Bab 4 subbab C; daftar galat ini menjadi isi Bab 14 subbab D dan keterampilan wajib sebelum studi kasus Bab 15.

</details>

<details>
<summary>E. Contoh Lengkap Analisis Mesh dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan analisis mesh utuh dari gambar fasor sampai verifikasi pada jaringan yang sama dengan contoh node Bab 4 subbab E. Cakupan: kasus jaringan dua mesh dengan sumber 220 ∠ 0° V dan impedansi 30 + j40 ohm, 20 − j5 ohm, serta cabang bersama 25 ohm; penyusunan sistem dua persamaan; penyelesaian Cramer; penurunan arus cabang; verifikasi KCL satu node; perbandingan arus cabang tengah dengan hasil metode node Bab 4 subbab E yang selisihnya wajib nol dalam batas pembulatan; dan simpulan kesetaraan kedua metode. Kedalaman: satu kasus penuh tujuh langkah dengan satu perbandingan lintas metode sebagai puncak. Notasi: impedansi ohm kartesius; arus ampere efektif bersudut derajat; selisih lintas metode dilaporkan persen; langkah bernomor. Asumsi dan batas: angka dipilih agar kedua metode menghasilkan sistem dua peubah sehingga perbandingannya adil; jaringan tak sebanding ukurannya dibahas sebagai pertimbangan Bab 7. Kesalahan umum: membandingkan arus mesh dengan arus cabang metode node padahal yang setara adalah arus cabang sama dari kedua metode. Keterkaitan: merangkum Bab 5 dan Bab 6 serta menjadi pembanding langsung Bab 4 subbab E; perbandingan sistematis kedua metode menjadi isi Bab 7 subbab E.

</details>

</details>

<details>
<summary><strong>Bab 7: Memilih Metode Analisis Node atau Metode Mesh</strong></summary>

**Fokus bab:** Menetapkan kriteria keputusan pemilihan metode analisis agar jumlah persamaan dan peluang galat minimum.

**Capaian bab:** Pembaca mampu menghitung jumlah persamaan kedua metode untuk satu jaringan dan memilih metode dengan alasan tertulis.

**Batas bab:** Kriteria pemilihan untuk rangkaian planar; jaringan tak planar selalu node; metode matriks komputer di luar cakupan seri.

<details>
<summary>A. Jumlah Persamaan yang Harus Diselesaikan sebagai Pertimbangan Utama</summary>

**Brief:** Tujuan: pembaca dapat menghitung dan membandingkan jumlah persamaan yang dihasilkan kedua metode untuk satu jaringan. Cakupan: rumus jumlah persamaan node yaitu node esensial dikurangi satu dan rumus jumlah persamaan mesh yaitu jumlah mesh pada rangkaian planar, prosedur menghitung keduanya dari gambar fasor yang sama, contoh jaringan dengan dua node esensial dan tiga mesh sehingga node unggul jelas, contoh jaringan dengan empat mesh dan tiga node esensial sehingga node tetap unggul, aturan praktis bahwa setiap pengurangan satu persamaan mengurangi peluang galat secara nyata, dan latihan menghitung pasangan jumlah untuk tiga jaringan. Kedalaman: tiga latihan penghitungan pasangan jumlah persamaan dengan pilihan metode dan alasannya. Notasi: jumlah node esensial N dan jumlah mesh M dinyatakan dari gambar; persamaan node N − 1 dan persamaan mesh M; tidak ada simbol lain. Asumsi dan batas: perbandingan mengandaikan kedua metode sah yaitu rangkaian planar; bila tak planar, mesh gugur dan perbandingan tidak diperlukan. Kesalahan umum: menghitung node esensial termasuk node di antara dua elemen seri sehingga jumlah persamaan node tampak lebih besar. Keterkaitan: memakai Bab 3 subbab A dan Bab 5 subbab A; pertimbangan jumlah ini menjadi butir pertama strategi keputusan subbab D.

</details>

<details>
<summary>B. Ciri Rangkaian yang Menguntungkan Metode Node</summary>

**Brief:** Tujuan: pembaca dapat mengenali ciri rangkaian yang membuat metode node lebih cepat dan lebih tahan galat. Cakupan: senarai ciri menguntungkan node yaitu banyak cabang paralel, sumber arus dominan, jumlah node sedikit relatif terhadap mesh, rangkaian tak planar yang hanya node sanggup tangani, dan permintaan besaran berupa tegangan antar node, contoh jaringan pembagi arus banyak cabang yang persamaan nodenya langsung memakai admitansi, penjelasan bahwa admitansi cabang paralel cukup dijumlahkan sehingga koefisien tersusun cepat, dan latihan menilai dua jaringan apakah cocok node beserta alasannya. Kedalaman: dua latihan penilaian dengan alasan per ciri yang cocok. Notasi: admitansi dalam siemens sebagai bahasa alami metode node; jumlah node dan mesh disebut eksplisit pada tiap penilaian. Asumsi dan batas: ciri menguntungkan bersifat panduan bukan hukum; jaringan dengan sumber tegangan banyak tanpa impedansi seri justru menyulitkan node karena kendala tambahan. Kesalahan umum: memilih node hanya karena terbiasa padahal jaringan penuh sumber tegangan seri impedansi yang mesh-nya lebih ringkas. Keterkaitan: memakai admitansi Buku 3 Bab 6; ciri ini menjadi butir penilaian strategi keputusan subbab D dan pembandingnya ada di subbab C.

</details>

<details>
<summary>C. Ciri Rangkaian yang Menguntungkan Metode Mesh</summary>

**Brief:** Tujuan: pembaca dapat mengenali ciri rangkaian yang membuat metode mesh lebih cepat dan lebih tahan galat. Cakupan: senarai ciri menguntungkan mesh yaitu sumber tegangan dominan, struktur seri dan loop yang jelas, jumlah mesh sedikit relatif terhadap node, cabang bersama sedikit, dan permintaan besaran berupa arus loop atau arus cabang seri, contoh jaringan dua loop Bab 2 subbab E yang persamaan meshnya tersusun dalam dua baris, penjelasan bahwa sumber tegangan langsung menjadi ruas kanan tanpa transformasi, syarat planar sebagai batas mutlak metode, dan latihan menilai dua jaringan apakah cocok mesh beserta alasannya. Kedalaman: dua latihan penilaian dengan alasan per ciri yang cocok termasuk satu jaringan yang ditolak karena tak planar. Notasi: impedansi dalam ohm sebagai bahasa alami metode mesh; jumlah mesh dan node disebut eksplisit; istilah planar didefinisikan sekali pada kemunculan pertama. Asumsi dan batas: keunggulan mesh hilang pada rangkaian tak planar dan pada jaringan dengan banyak sumber arus yang menuntut kendala tambahan. Kesalahan umum: memaksakan mesh pada rangkaian yang gambarnya bersilangan tanpa mengecek apakah ia dapat digambar ulang menjadi planar. Keterkaitan: memakai Bab 5 seluruhnya; ciri ini menjadi butir penilaian strategi subbab D dan cermin dari subbab B.

</details>

<details>
<summary>D. Strategi Keputusan Metode dari Gambar Rangkaian yang Diberikan</summary>

**Brief:** Tujuan: pembaca dapat menjalankan strategi keputusan berurutan yang berakhir pada pilihan metode beralasan tertulis. Cakupan: urutan empat pertanyaan keputusan yaitu apakah rangkaian planar, berapa N − 1 dibandingkan M, jenis sumber mana yang dominan, dan besaran apa yang diminta, aturan bahwa jawaban pertanyaan pertama yang negatif langsung memilih node, contoh menerapkan strategi pada tiga jaringan berbeda dengan hasil pilihan berbeda, format catatan keputusan satu baris di kepala lembar kerja, dan latihan menjalankan strategi pada empat jaringan. Kedalaman: empat latihan strategi lengkap dengan catatan keputusan satu baris tiap jaringan. Notasi: N dan M dari subbab A; pilihan akhir ditulis node atau mesh atau campuran dengan alasan maksimal dua klausa; tidak ada simbol baru. Asumsi dan batas: strategi mengandaikan persiapan Bab 2 sudah selesai sehingga gambar fasor tersedia; untuk rangkaian dengan sumber bergantung pertimbangan tambahan Bab 13 disisipkan setelah pertanyaan kedua. Kesalahan umum: melompat langsung ke metode favorit tanpa menghitung N − 1 dan M sehingga pilihan tak teraudit. Keterkaitan: merangkum subbab A sampai C; strategi ini menjadi langkah perencanaan Bab 2 subbab D versi lengkap dan dipakai pada studi kasus Bab 15 subbab B.

</details>

<details>
<summary>E. Latihan Membandingkan Kedua Metode pada Rangkaian yang Sama</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan satu jaringan dengan kedua metode lalu membandingkan usaha dan hasilnya sebagai pemantapan pemilihan. Cakupan: kasus jaringan tiga cabang dua sumber yang dihitung jumlah persamaan kedua metodenya, penyelesaian penuh dengan node, penyelesaian penuh dengan mesh, perbandingan arus cabang hasil kedua metode yang wajib identik dalam batas pembulatan, perbandingan jumlah langkah dan titik rawan galat tiap metode, dan simpulan metode mana yang lebih efisien untuk jaringan ini beserta alasannya. Kedalaman: dua penyelesaian penuh paralel dengan lima titik perbandingan terstruktur. Notasi: arus pembanding dalam ampere efektif; selisih dilaporkan persen terhadap hasil metode pertama; jumlah langkah dihitung dari catatan bernomor kedua penyelesaian. Asumsi dan batas: latihan ini mengulang keterampilan Bab 3 sampai Bab 6 sehingga keduanya wajib dikuasai lebih dahulu; jaringan dipilih kecil agar dua penyelesaian muat dalam satu lembar kerja. Kesalahan umum: menyimpulkan metode lebih baik dari satu jaringan saja padahal keunggulan bersifat bergantung ciri sesuai subbab B dan C. Keterkaitan: merangkum Bab 3 sampai Bab 7; perbandingan hasil identik lintas metode menjadi pola verifikasi silang Bab 14 subbab C dan langkah Bab 15 subbab D.

</details>

</details>

<details>
<summary><strong>Bab 8: Superposisi Sumber Berfrekuensi Sama</strong></summary>

**Fokus bab:** Menerapkan teorema superposisi pada rangkaian fasor dengan banyak sumber berfrekuensi sama.

**Capaian bab:** Pembaca mampu menonaktifkan sumber dengan benar di domain fasor, menganalisis per sumber, dan menjumlahkan hasil secara fasorial.

**Batas bab:** Sumber sefrekuensi; bukti teorema milik berkas Analisis Rangkaian Listrik; daya tidak boleh disuperposisikan dan itu ditegaskan di sini.

<details>
<summary>A. Pernyataan Hasil Teorema Superposisi untuk Rangkaian Linier (tanpa penurunan ulang)</summary>

**Brief:** Tujuan: pembaca dapat menyatakan hasil teorema superposisi dalam bahasa fasor dan mengetahui letak bukti umumnya. Cakupan: pernyataan teorema yaiturespons rangkaian linier bersumber banyak sama dengan jumlah respons akibat tiap sumber bekerja sendiri dengan sumber lain dinonaktifkan, penegasan bahwa bukti umum dari linieritas persamaan rangkaian milik berkas Analisis Rangkaian Listrik dan tidak diulang di sini, syarat linieritas yaitu impedansi tetap tidak bergantung arus atau tegangan, pengecualian besaran yang tidak linier terhadap sumber yaitu daya karena bergantung kuadrat arus, dan contoh verbal memisahkan kontribusi dua sumber pada satu arus cabang. Kedalaman: pernyataan teorema satu paragraf dengan dua syarat dan satu pengecualian yang masing-masing diberi contoh verbal singkat. Notasi: respons ditulis I atau V dengan indeks kontribusi misalnya I′ dan I″; sumber dinomori; daya disebut sebagai besaran kuadratik. Asumsi dan batas: teorema berlaku untuk rangkaian linier tunak; komponen nonlinear seperti inti jenuh berada di luar cakupan seri. Kesalahan umum: menjumlahkan daya kontribusi per sumber seolah daya juga tersuperposisi. Keterkaitan: bukti umumnya milik berkas Analisis Rangkaian Listrik; penerapannya menjadi isi subbab B sampai E dan versi banyak frekuensinya Bab 9.

</details>

<details>
<summary>B. Menonaktifkan Sumber Tegangan dan Sumber Arus dalam Domain Fasor</summary>

**Brief:** Tujuan: pembaca dapat menonaktifkan tiap jenis sumber dengan benar sesuai aturan domain fasor. Cakupan: aturan sumber tegangan dinonaktifkan menjadi hubung singkat yaitu fasor nol volt, aturan sumber arus dinonaktifkan menjadi terbuka yaitu fasor nol ampere, penegasan bahwa sumber bergantung tidak pernah dinonaktifkan dan tetap aktif pada tiap kontribusi sesuai Bab 13 subbab D, prosedur menggambar ulang rangkaian per kontribusi agar impedansi yang tersisa terlihat jelas, contoh menggambar dua rangkaian kontribusi dari jaringan dua sumber, dan latihan menggambar rangkaian kontribusi untuk jaringan tiga sumber. Kedalaman: satu contoh dua gambar kontribusi dan satu latihan tiga sumber dengan kunci. Notasi: kontribusi ditandai aksen I′ untuk sumber satu aktif dan I″ untuk sumber dua aktif; hubung singkat digambar sebagai kawat dan terbuka sebagai celah; sumber bergantung digambar dengan simbol berlian tetap aktif. Asumsi dan batas: impedansi tidak berubah antar kontribusi karena frekuensi semua sumber sama; perbedaan dengan Bab 9 yang impedansinya berubah per frekuensi ditegaskan sebagai pembeda. Kesalahan umum: menonaktifkan sumber dengan memutus cabangnya alih-alih menggantinya hubung singkat untuk sumber tegangan. Keterkaitan: memakai aturan yang sama dengan pencarian Z_th Bab 10 subbab C; pengecualian sumber bergantung menjadi Bab 13 subbab D.

</details>

<details>
<summary>C. Menganalisis per Sumber lalu Menjumlahkan Fasor Hasilnya</summary>

**Brief:** Tujuan: pembaca dapat melaksanakan alur superposisi lengkap dan menjumlahkan kontribusi secara fasorial. Cakupan: alur tiga langkah menganalisis rangkaian kontribusi per sumber dengan metode bebas dari Bab 7, penjumlahan fasor kontribusi secara kartesius untuk besaran yang diminta, contoh menghitung arus satu cabang jaringan dua sumber melalui dua kontribusi lalu menjumlahkannya menjadi satu fasor hasil, perbandingan hasil dengan penyelesaian mesh langsung sebagai verifikasi, dan latihan superposisi dua sumber pada jaringan berbeda. Kedalaman: satu contoh penuh dua kontribusi dengan verifikasi silang metode dan satu latihan mandiri. Notasi: kontribusi dalam ampere efektif bersudut derajat; jumlah fasor dalam kartesius eksplisit; hasil akhir polar; metode tiap kontribusi dicatat. Asumsi dan batas: penjumlahan wajib fasorial karena kontribusi berbeda fasa; verifikasi silang dengan node atau mesh dianjurkan untuk contoh pertama tiap pembaca. Kesalahan umum: menjumlahkan besar kontribusi secara aritmetik sehingga sudut tiap kontribusi terbuang. Keterkaitan: memakai Bab 3 sampai Bab 7 sebagai alat per kontribusi; pola verifikasi silangnya menjadi budaya Bab 14 dan contoh angkanya dilanjutkan subbab E.

</details>

<details>
<summary>D. Kondisi ketika Superposisi Lebih Cepat daripada Node atau Mesh</summary>

**Brief:** Tujuan: pembaca dapat mengenali situasi yang membuat superposisi pilihan paling efisien. Cakupan: senarai kondisi menguntungkan superposisi yaitu hanya satu besaran yang diminta pada jaringan yang analisis penuhnya panjang, rangkaian kontribusi jauh lebih sederhana misalnya menjadi seri-paralel langsung, sumber yang saling independen secara struktur sehingga kontribusinya mudah dibaca, dan kebutuhan memahami peran tiap sumber secara fisis bukan hanya angka total, contoh kasus permintaan satu arus cabang yang melalui superposisi selesai dua rangkaian sederhana padahal mesh menuntut sistem tiga peubah, pertimbangan bahwa superposisi penuh untuk semua besaran justru lebih lambat, dan latihan menilai tiga situasi cocok atau tidak. Kedalaman: tiga latihan penilaian situasi dengan alasan dan satu contoh perbandingan usaha. Notasi: jumlah peubah sistem node atau mesh dibandingkan jumlah rangkaian kontribusi sederhana; istilah sederhana berarti tereduksi seri-paralel tanpa sistem persamaan. Asumsi dan batas: penilaian efisiensi bersifat kualitatif berdasar jumlah persamaan dan bentuk rangkaian kontribusi; tidak ada metrik formal. Kesalahan umum: memakai superposisi untuk meminta lima besaran sekaligus padahal satu analisis node memberi semuanya sekaligus. Keterkaitan: memakai kriteria Bab 7 sebagai pembanding; kondisi ini menjadi bahan pertimbangan rencana Bab 2 subbab D dan contoh penerapannya subbab E.

</details>

<details>
<summary>E. Contoh Superposisi Dua Sumber Berfrekuensi Sama dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan satu kasus superposisi lengkap berangka nyata sebagai latihan baku. Cakupan: kasus cabang tengah 20 + j20 ohm di antara sumber 220 ∠ 0° V dengan impedansi seri 30 + j40 ohm dan sumber 100 ∠ 90° V dengan impedansi seri 20 − j5 ohm yaitu jaringan Bab 2 subbab E; kontribusi I′ akibat sumber kiri dengan sumber kanan dihubung-singkatkan; kontribusi I″ dengan cara cermin; jumlah fasor arus cabang tengah; verifikasi terhadap hasil mesh Bab 6 subbab E yang wajib identik; perhitungan tegangan cabang tengah dari arus hasil; dan simpulan peran relatif tiap sumber. Kedalaman: satu kasus penuh enam langkah dengan verifikasi lintas metode eksplisit. Notasi: kontribusi dan hasil dalam ampere efektif bersudut derajat; impedansi ohm kartesius; tegangan volt; langkah bernomor. Asumsi dan batas: kedua sumber berfrekuensi 50 Hz sama sehingga satu domain fasor sah; daya cabang tengah tidak dihitung dengan superposisi karena kuadratik dan menjadi milik Buku 5. Kesalahan umum: menghitung kontribusi dengan membagi tegangan sumber pada impedansi cabang tengah saja tanpa memperhitungkan impedansi seri sumber yang tersisa. Keterkaitan: memakai jaringan Bab 2 subbab E dan pembanding Bab 6 subbab E; kasus dua frekuensi yang berbeda watak menjadi Bab 9 subbab E.

</details>

</details>

<details>
<summary><strong>Bab 9: Superposisi Sumber Berbeda Frekuensi</strong></summary>

**Fokus bab:** Menangani rangkaian dengan sumber berbeda frekuensi melalui analisis terpisah per frekuensi dan penjumlahan di domain waktu.

**Capaian bab:** Pembaca mampu menjelaskan larangan penjumlahan fasor lintas frekuensi, menganalisis per frekuensi dengan impedansi berbeda, dan menjumlahkan hasil di domain waktu.

**Batas bab:** Dua atau tiga frekuensi diskret; deret Fourier dan spektrum harmonisa milik Buku 11; nilai efektif campuran dirujuk ke Buku 11 Bab 4.

<details>
<summary>A. Alasan Fasor Berbeda Frekuensi Tidak Boleh Dijumlahkan Langsung</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa satu domain fasor hanya memuat satu frekuensi. Cakupan: gagasan bahwa fasor adalah perwakilan gelombang pada satu ω tertentu sehingga dua fasor berbeda ω mewakili fungsi waktu yang tidak dapat digabung menjadi satu sinusoida, contoh numerik menjumlahkan 50 Hz dan 150 Hz pada tiga titik waktu yang memperlihatkan hasilnya bukan sinusoida, akibat aturan bahwa tiap frekuensi dianalisis dalam domain fasornya sendiri, penegasan bahwa penjumlahan akhir wajib kembali ke domain waktu, dan latihan menilai tiga pasangan besaran boleh atau tidak dijumlahkan langsung. Kedalaman: satu contoh numerik tiga titik waktu dan tiga latihan penilaian. Notasi: ω₁ = 2πf₁ dan ω₂ = 2πf₂ dinyatakan terpisah; fungsi waktu ditulis v(t) = A cos(ω₁t + φ₁) + B cos(ω₂t + φ₂); fasor tiap komponen diberi indeks frekuensi. Asumsi dan batas: contoh memakai dua frekuensi; jumlah frekuensi lebih banyak hanya memperpanjang alur tanpa mengubah prinsip. Kesalahan umum: menjumlahkan fasor 220 ∠ 0° V pada 50 Hz dengan 30 ∠ 45° V pada 150 Hz menjadi satu fasor 250 volt yang tidak mewakili apa pun. Keterkaitan: menyambung sifat transformasi fasor Buku 2 Bab 13 dan nilai efektif campuran Buku 1 Bab 9 subbab E; aturan ini menjadi dasar alur subbab B dan C.

</details>

<details>
<summary>B. Menganalisis per Frekuensi dengan Nilai ω yang Berbeda pada Tiap Elemen</summary>

**Brief:** Tujuan: pembaca dapat menyusun analisis terpisah per frekuensi dengan impedansi yang dihitung ulang tiap frekuensi. Cakupan: aturan kunci bahwa Z_L = jωL dan Z_C = −1/(ωC) wajib dihitung ulang dengan ω masing-masing frekuensi sedangkan R tetap, prosedur menggambar satu rangkaian fasor terpisah per frekuensi, contoh jaringan R-L seri dengan sumber 50 Hz dan 150 Hz yang impedansinya dihitung pada kedua frekuensi lalu arus kontribusi masing-masing dicari, penandaan hasil dengan indeks frekuensi agar tidak tertukar, dan latihan menyusun dua analisis frekuensi untuk jaringan R-C. Kedalaman: satu contoh dua frekuensi penuh dengan dua gambar rangkaian dan satu latihan mandiri. Notasi: Z per frekuensi ditulis Z(ω₁) dan Z(ω₂); arus kontribusi I₁ dan I₂ berindeks frekuensi; satuan ohm dan ampere efektif; faktor perubahan reaktansi dinyatakan eksplisit yaitu X_L berbanding lurus f dan X_C berbanding terbalik f. Asumsi dan batas: analisis per frekuensi mengandaikan rangkaian linier sehingga prinsip superposisi sah; hasil tiap frekuensi adalah fasor di domainnya sendiri yang belum boleh digabung. Kesalahan umum: memakai impedansi hasil 50 Hz untuk analisis kontribusi 150 Hz. Keterkaitan: memakai impedansi Buku 3 Bab 3 dan Bab 4; kontribusi per frekuensi ini dijumlahkan di domain waktu pada subbab C.

</details>

<details>
<summary>C. Menjumlahkan Hasil Akhir di Domain Waktu, Bukan di Domain Fasor</summary>

**Brief:** Tujuan: pembaca dapat menggabungkan kontribusi berbeda frekuensi menjadi satu fungsi waktu yang benar. Cakupan: prosedur mengubah tiap fasor kontribusi kembali ke fungsi waktu sinusoidal melalui transformasi balik Buku 2 Bab 13 subbab B, penulisan hasil total sebagai jumlah fungsi waktu v(t) atau i(t) dengan ω berbeda, contoh menggabungkan dua kontribusi arus dari subbab B menjadi satu persamaan waktu dua suku, penjelasan bahwa hasil total bukan sinusoida sehingga tidak memiliki fasor tunggal, dan latihan menggabungkan dua kontribusi tegangan menjadi fungsi waktu. Kedalaman: satu contoh penggabungan penuh dan satu latihan mandiri dengan kunci persamaan waktu. Notasi: transformasi balik memakai cos sebagai konvensi seri sesuai Buku 2 Bab 10; amplitudo puncak √2 kali efektif dinyatakan saat menulis fungsi waktu; indeks suku per frekuensi. Asumsi dan batas: penggabungan hanya sah di domain waktu; setiap keperluan besaran turunan seperti nilai efektif total memakai aturan subbab D bukan penjumlahan fasor. Kesalahan umum: melaporkan arus total sebagai satu fasor hasil jumlah dua fasor berbeda frekuensi. Keterkaitan: memakai transformasi balik Buku 2 Bab 13 subbab B; hasil fungsi waktu ini menjadi bahan nilai efektif subbab D dan deret harmonisa Buku 11 Bab 2 dan Bab 4.

</details>

<details>
<summary>D. Nilai Efektif Total Gelombang Campuran Frekuensi (rujukan Buku 11 Bab 4)</summary>

**Brief:** Tujuan: pembaca dapat menghitung nilai efektif total gelombang campuran beberapa frekuensi dengan aturan akar jumlah kuadrat. Cakupan: aturan bahwa nilai efektif total gelombang dengan komponen frekuensi berbeda adalah akar dari jumlah kuadrat nilai efektif tiap komponen, alasan aturan dari ortogonalitas sinusoida berbeda frekuensi pada rata-rata satu periode yang dinyatakan kualitatif tanpa penurunan, contoh menghitung nilai efektif arus total dari kontribusi 4 ampere pada 50 Hz dan 1 ampere pada 150 Hz menjadi sekitar 4,12 ampere, penegasan bahwa fasor tidak boleh dijumlahkan tetapi nilai efektifnya dikuadratkan lalu dijumlahkan, rujukan penurunan umum dan kasus harmonisa ke Buku 11 Bab 4, dan latihan menghitung efektif total tiga kasus campuran. Kedalaman: tiga latihan perhitungan efektif total dengan satu kasus tiga komponen. Notasi: I_total = √(I₁² + I₂² + ...) dengan I tiap komponen nilai efektif ampere; komponen sefrekuensi dikecualikan dari aturan ini karena wajib dijumlahkan fasorial lebih dahulu. Asumsi dan batas: aturan berlaku antar komponen berbeda frekuensi saja; dua komponen sefrekuensi wajib digabung fasorial sebelum dikuadratkan dan pengecualian ini sering terlewat. Kesalahan umum: langsung mengakarkan jumlah kuadrat dua kontribusi sefrekuensi yang seharusnya dijumlahkan fasorial. Keterkaitan: memakai Buku 1 Bab 9 subbab E dan menjadi pratinjau Buku 11 Bab 4 tentang nilai efektif harmonisa; contoh angkanya dilanjutkan pada subbab E.

</details>

<details>
<summary>E. Contoh Dua Sumber Berbeda Frekuensi dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan satu kasus lengkap dua frekuensi dari transformasi sampai nilai efektif total. Cakupan: kasus rangkaian R = 30 ohm seri L = 0,1 H dengan sumber v₁(t) berupa 220 volt efektif 50 Hz dan sumber v₂(t) berupa 30 volt efektif 150 Hz yang terseri; perhitungan impedansi pada 50 Hz yaitu 30 + j31,4 ohm dan pada 150 Hz yaitu 30 + j94,2 ohm; arus kontribusi tiap frekuensi sebagai fasor di domainnya; transformasi balik kedua kontribusi ke fungsi waktu; penulisan i(t) total dua suku; perhitungan nilai efektif total melalui akar jumlah kuadrat; dan perhitungan daya rata-rata pada R sebagai I_total² R dengan catatan bahwa daya inilah besaran yang benar disuperposisi antar frekuensi. Kedalaman: satu kasus penuh tujuh langkah dengan satuan tiap angka dan satu catatan konseptual tentang daya. Notasi: ω₁ = 100π rad/s dan ω₂ = 300π rad/s; impedansi ohm kartesius; arus efektif ampere; i(t) dalam ampere sesaat dengan cos; daya dalam watt. Asumsi dan batas: R dianggap tetap pada kedua frekuensi padahal efek kulit menaikkannya sedikit pada 150 Hz dan catatan ini dirujuk ke Buku 3 Bab 14 subbab C; kasus harmonisa nyata milik Buku 11. Kesalahan umum: menjumlahkan kedua fasor arus lintas frekuensi sebelum kembali ke domain waktu. Keterkaitan: merangkum Bab 9 seluruhnya; nilai efektif campurannya menjadi Buku 11 Bab 4 dan perhitungan daya multfrekuensi menjadi Buku 5 Bab 12 subbab D.

</details>

</details>

<details>
<summary><strong>Bab 10: Teorema Thevenin dalam Domain Fasor</strong></summary>

**Fokus bab:** Menurunkan ekivalen Thevenin fasorial satu pintu dua terminal untuk menyederhanakan analisis beban.

**Capaian bab:** Pembaca mampu menghitung V_th dan Z_th termasuk kasus bersumber bergantung, lalu memakai ekivalen untuk menganalisis beban.

**Batas bab:** Ekivalen satu pintu; bukti teorema milik berkas Analisis Rangkaian Listrik; transfer daya maksimum dari ekivalen milik Bab 12.

<details>
<summary>A. Pernyataan Hasil Teorema Thevenin Bentuk Kompleks (tanpa penurunan ulang)</summary>

**Brief:** Tujuan: pembaca dapat menyatakan hasil teorema Thevenin dalam bentuk kompleks dan mengetahui letak bukti umumnya. Cakupan: pernyataan teorema yaitu setiap jaringan linier dua terminal dapat diganti sumber tegangan fasor V_th seri impedansi Z_th, definisi V_th sebagai tegangan rangkaian terbuka antar terminal dan Z_th sebagai impedansi yang terlihat dari terminal dengan sumber bebas dinonaktifkan, penegasan bahwa bukti umum milik berkas Analisis Rangkaian Listrik dan buku ini hanya menerapkan, manfaat ekivalen yaitu analisis ulang beban cukup satu pembagi tegangan tanpa mengulang seluruh jaringan, dan contoh verbal penggantian jaringan lima elemen menjadi dua elemen ekivalen. Kedalaman: pernyataan teorema satu paragraf dengan dua definisi dan satu contoh verbal manfaat. Notasi: V_th dalam volt efektif bersudut; Z_th dalam ohm kartesius dan polar; terminal pasangan ditandai a dan b pada gambar. Asumsi dan batas: teorema berlaku untuk jaringan linier tunak; ekivalen hanya sah terhadap pasangan terminal yang dipilih dan berubah bila terminalnya berbeda. Kesalahan umum: menganggap ekivalen Thevenin juga menggambarkan keadaan internal jaringan sehingga menghitung daya internal dari ekivalen. Keterkaitan: bukti umum milik berkas Analisis Rangkaian Listrik; V_th dan Z_th dihitung pada subbab B sampai D dan dipakai transfer daya Bab 12 serta ekivalen Norton Bab 11.

</details>

<details>
<summary>B. Menghitung Tegangan Rangkaian Terbuka V_th sebagai Fasor</summary>

**Brief:** Tujuan: pembaca dapat menghitung V_th dengan menganalisis jaringan dalam keadaan terminal terbuka. Cakupan: prosedur melepas beban sehingga terminal terbuka dan tidak ada arus melewatinya, konsekuensi kunci bahwa impedansi seri dengan terminal terbuka tidak mengalirkan arus sehingga tegangan jatuhnya nol, perhitungan tegangan terminal melalui pembagi tegangan atau analisis node seperlunya, contoh menghitung V_th jaringan dengan sumber 220 ∠ 0° V dan impedansi 30 + j40 ohm seri dengan cabang terbuka 20 ohm sehingga V_th sama dengan tegangan sumber karena arus nol, contoh kedua dengan dua sumber yang menuntut superposisi atau node, dan latihan menghitung V_th dua jaringan. Kedalaman: dua contoh penuh berbeda struktur dan dua latihan mandiri dengan kunci. Notasi: V_th dalam volt efektif bersudut derajat; kondisi terbuka dinyatakan I = 0 eksplisit sebagai alasan penyederhanaan; gambar terminal a-b ditandai. Asumsi dan batas: V_th wajib dihitung pada pasangan terminal yang ditetapkan di rencana Bab 2 subbab D; terminal berbeda menghasilkan V_th berbeda. Kesalahan umum: menghitung tegangan terminal dengan beban masih terpasang sehingga yang diperoleh bukan V_th. Keterkaitan: memakai pembagi tegangan Buku 3 Bab 10 dan node Bab 3; hasil V_th menjadi separuh ekivalen yang dilengkapi Z_th subbab C dan dipakai Bab 11 serta Bab 12.

</details>

<details>
<summary>C. Menghitung Z_th dengan Menonaktifkan Seluruh Sumber Bebas</summary>

**Brief:** Tujuan: pembaca dapat menghitung Z_th jaringan tanpa sumber bergantung melalui penonaktifan sumber dan reduksi impedansi. Cakupan: prosedur menonaktifkan sumber bebas yaitu tegangan menjadi hubung singkat dan arus menjadi terbuka sesuai Bab 8 subbab B, reduksi jaringan impedansi yang tersisa dilihat dari terminal terbuka melalui aturan seri-paralel Buku 3 Bab 7 sampai Bab 9, contoh menghitung Z_th jaringan 30 + j40 ohm paralel 20 ohm setelah sumber dinolkan menjadi sekitar 15,4 + j12,3 ohm, pemeriksaan kewajaran bahwa Z_th berada di antara nilai cabang terkecil dan terbesar untuk susunan paralel-seri, dan latihan menghitung Z_th dua jaringan. Kedalaman: dua latihan reduksi dengan kunci kartesius dan polar. Notasi: Z_th dalam ohm; sumber dinolkan ditandai pada gambar ulang; langkah reduksi bernomor seperti budaya Buku 3 Bab 9. Asumsi dan batas: prosedur subbab ini hanya sah bila tidak ada sumber bergantung; dengan sumber bergantung wajib jalur sumber uji subbab D. Kesalahan umum: menonaktifkan sumber dengan menghapus cabangnya sehingga topologi jaringan berubah dan Z_th salah. Keterkaitan: memakai aturan penonaktifan Bab 8 subbab B dan reduksi Buku 3 Bab 7 sampai Bab 9; pasangan V_th dan Z_th menjadi ekivalen yang diverifikasi silang dengan Norton Bab 11 subbab E.

</details>

<details>
<summary>D. Menentukan Z_th ketika Terdapat Sumber Bergantung melalui Sumber Uji</summary>

**Brief:** Tujuan: pembaca dapat menentukan Z_th jaringan bersumber bergantung melalui metode sumber uji. Cakupan: alasan Z_th tidak dapat dicari sekadar menonaktifkan sumber karena sumber bergantung tetap aktif dan ikut menentukan perbandingan tegangan-arus terminal, prosedur sumber uji yaitu memasang sumber tegangan uji V_u pada terminal yang sumber bebasnya sudah dinolkan lalu menghitung arus respons I_u sehingga Z_th = V_u/I_u, catatan bahwa hasil tidak bergantung nilai V_u yang dipilih sehingga boleh dipakai 1 ∠ 0° V untuk kemudahan, contoh menghitung Z_th satu jaringan dengan sumber bergantung arus sehingga hasilnya memuat kontribusi sumber bergantung, dan latihan satu jaringan sumber bergantung. Kedalaman: satu contoh penuh sumber uji dan satu latihan mandiri dengan kunci. Notasi: V_u dalam volt dan I_u dalam ampere sebagai besaran uji; Z_th = V_u/I_u dalam ohm; sumber bergantung ditulis dengan simbol koefisien misalnya g dalam siemens atau β tak bersatuan yang didefinisikan pada kemunculan pertama. Asumsi dan batas: sumber bebas wajib dinolkan lebih dahulu sementara sumber bergantung tetap utuh; metode ini juga menjadi alat Bab 13 subbab D. Kesalahan umum: ikut menonaktifkan sumber bergantung sehingga Z_th kehilangan suku kendalinya. Keterkaitan: memakai KCL dan KVL Bab 1 pada rangkaian uji; jenis dan perlakuan sumber bergantung diuraikan Bab 13 subbab A dan B; hasil Z_th dipakai ekivalen Bab 12 subbab C.

</details>

<details>
<summary>E. Contoh Ekivalen Thevenin yang Membekali Beban dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan penurunan ekivalen Thevenin lengkap lalu memakainya menganalisis beberapa beban. Cakupan: kasus jaringan sumber 220 ∠ 0° V dengan impedansi seri 30 + j40 ohm yang bercabang ke beban melalui impedansi 20 ohm; penetapan terminal a-b di sisi beban; perhitungan V_th; perhitungan Z_th dengan penonaktifan sumber; penulisan ekivalen Thevenin sebagai satu sumber seri satu impedansi; perhitungan arus dan tegangan tiga beban berbeda yaitu 20 ohm, 40 + j30 ohm, dan −j50 ohm dari ekivalen yang sama dengan satu rumus pembagi; perbandingan usaha dengan menganalisis ulang jaringan penuh untuk tiap beban; dan simpulan manfaat ekivalen. Kedalaman: satu kasus penuh delapan langkah dengan tiga variasi beban dari satu ekivalen. Notasi: V_th volt efektif; Z_th ohm kartesius dan polar; arus beban ampere; tegangan beban volt; sudut derajat; langkah bernomor. Asumsi dan batas: ekivalen hanya sah untuk pasangan terminal yang dipilih; daya yang diserap beban dari ekivalen benar tetapi daya internal jaringan aslinya tidak terwakili dan catatan ini menegaskan batas subbab A. Kesalahan umum: memakai ekivalen untuk menghitung daya yang dibangkitkan sumber asli. Keterkaitan: merangkum Bab 10; tiga beban ini menjadi bahan transfer daya maksimum Bab 12 subbab E dan pembanding Norton Bab 11 subbab E.

</details>

</details>
<details>
<summary><strong>Bab 11: Teorema Norton dan Transformasi Thevenin-Norton</strong></summary>

**Fokus bab:** Menurunkan ekivalen Norton fasorial dan menguasai transformasi dua arah antara bentuk Thevenin dan Norton.

**Capaian bab:** Pembaca mampu menghitung I_N dan Z_N, mentransformasikan sumber antar bentuk, dan memilih bentuk ekivalen paling praktis.

**Batas bab:** Ekivalen satu pintu; bukti teorema milik berkas Analisis Rangkaian Listrik; ekivalen untuk beban berubah-ubah milik Bab 12.

<details>
<summary>A. Pernyataan Hasil Teorema Norton Bentuk Kompleks (tanpa penurunan ulang)</summary>

**Brief:** Tujuan: pembaca dapat menyatakan hasil teorema Norton dalam bentuk kompleks dan hubungannya dengan Thevenin. Cakupan: pernyataan teorema yaitu jaringan linier dua terminal dapat diganti sumber arus fasor I_N paralel admitansi atau impedansi Z_N, definisi I_N sebagai arus hubung singkat antar terminal dan Z_N yang identik dengan Z_th, penegasan bahwa bukti umum milik berkas Analisis Rangkaian Listrik, manfaat bentuk Norton pada jaringan yang analisisnya berbasis node dan sumber arus, dan contoh verbal penggantian jaringan menjadi dua elemen paralel. Kedalaman: pernyataan satu paragraf dengan dua definisi dan satu contoh verbal. Notasi: I_N dalam ampere efektif bersudut; Z_N dalam ohm dengan catatan Z_N = Z_th; terminal a-b ditandai. Asumsi dan batas: ekivalen hanya sah pada pasangan terminal terpilih; kedua bentuk mewakili perilaku terminal yang sama persis. Kesalahan umum: mengira Norton dan Thevenin menghasilkan arus beban berbeda padahal keduanya ekivalen penuh di terminal. Keterkaitan: pasangan Bab 10; transformasi dua arahnya subbab C dan pemakaiannya pada transfer daya Bab 12.

</details>

<details>
<summary>B. Menghitung Arus Hubung Singkat I_N sebagai Fasor</summary>

**Brief:** Tujuan: pembaca dapat menghitung I_N dengan menganalisis jaringan dalam keadaan terminal dihubung-singkatkan. Cakupan: prosedur menghubungkan singkat terminal a-b lalu menghitung arus yang mengalir melalui penghubung itu, metode bebas dari Bab 7 untuk menghitungnya termasuk node dengan kendala tegangan nol, contoh menghitung I_N jaringan sumber 220 ∠ 0° V seri 30 + j40 ohm dengan terminal tepat setelah impedansi sehingga I_N = 220/(50 ∠ 53,13°) = 4,4 ∠ −53,13° A, contoh kedua dengan cabang paralel yang menuntut reduksi lebih dahulu, dan latihan menghitung I_N dua jaringan. Kedalaman: dua contoh penuh dan dua latihan mandiri dengan kunci polar. Notasi: I_N dalam ampere efektif bersudut derajat; kondisi hubung singkat dinyatakan V_ab = 0 eksplisit; arah I_N dari a ke b melalui penghubung. Asumsi dan batas: hubung singkat analisis adalah alat hitung bukan kondisi operasi nyata; arus hubung singkat fisik jaringan daya jauh lebih besar dan milik Buku 6 serta berkas Proteksi. Kesalahan umum: menghitung arus sumber lalu menganggapnya I_N padahal cabang lain ikut mengalirkan arus saat terminal dihubung-singkatkan. Keterkaitan: memakai Bab 1 sampai Bab 7 sebagai alat; pasangan V_th dan I_N menghasilkan Z_th = V_th/I_N sebagai periksa silang subbab E.

</details>

<details>
<summary>C. Transformasi Sumber antara Bentuk Thevenin dan Bentuk Norton</summary>

**Brief:** Tujuan: pembaca dapat mentransformasikan sumber antar kedua bentuk ekivalen sebagai alat penyederhanaan analisis. Cakupan: hubungan transformasi I_N = V_th/Z_th dengan Z tetap sama, transformasi balik V_th = I_N Z_N, kegunaan praktis mengubah sumber tegangan seri impedansi menjadi sumber arus paralel agar metode node murni berlaku dan sebaliknya untuk mesh, contoh mentransformasikan sumber 220 ∠ 0° V seri 30 + j40 ohm menjadi 4,4 ∠ −53,13° A paralel impedansi sama, catatan bahwa transformasi hanya ekivalen di terminal sehingga daya internal tidak kekal, dan latihan mentransformasikan dua sumber dua arah. Kedalaman: dua latihan transformasi dua arah dengan kunci polar. Notasi: V_th volt, I_N ampere, Z ohm kartesius dan polar; arah sumber arus hasil mengikuti polaritas tegangan asal. Asumsi dan batas: transformasi menuntut impedansi seri atau paralel yang menyertai sumber; sumber ideal tanpa impedansi pendamping tidak dapat ditransformasikan. Kesalahan umum: menghitung daya dari rangkaian hasil transformasi lalu membandingkannya dengan daya rangkaian asli yang distribusinya berbeda. Keterkaitan: dipakai pada contoh node Bab 4 subbab E; menjadi alat penyederhanaan Bab 13 dan Buku 6 serta dasar ekivalen sumber praktis Buku 5 Bab 8.

</details>

<details>
<summary>D. Memilih Bentuk Ekivalen yang Paling Praktis untuk Analisis Beban</summary>

**Brief:** Tujuan: pembaca dapat memilih bentuk ekivalen Thevenin atau Norton sesuai struktur analisis yang akan dijalankan. Cakupan: kriteria pilih yaitu bentuk Thevenin natural untuk beban seri dan pembagi tegangan sedangkan Norton natural untuk beban paralel dan pembagi arus, contoh kasus beban yang berubah-ubah nilainya lebih cepat dianalisis dari Thevenin karena satu rumus arus, contoh kasus banyak beban paralel lebih cepat dari Norton karena arus total tinggal dibagi admitansi, pertimbangan bahwa keduanya selalu dapat saling dikonversi sehingga pilihan murni soal efisiensi, dan latihan memilih bentuk untuk tiga situasi. Kedalaman: tiga latihan pemilihan dengan alasan satu kalimat tiap situasi. Notasi: bentuk ekivalen dicatat di kepala perhitungan; kriteria dinyatakan sebagai pasangan kondisi dan pilihan; tidak ada simbol baru. Asumsi dan batas: pilihan bentuk tidak mengubah hasil terminal mana pun; hanya jumlah langkah yang berbeda. Kesalahan umum: menurunkan kedua bentuk sekaligus padahal hanya satu yang dipakai sehingga usaha ganda. Keterkaitan: memakai transformasi subbab C; pilihan bentuk menjadi langkah rencana Bab 2 subbab D versi ekivalen dan dipakai studi kasus Bab 15 subbab B.

</details>

<details>
<summary>E. Contoh Ekivalen Norton dengan Angka Nyata dan Verifikasi Silang</summary>

**Brief:** Tujuan: pembaca dapat menurunkan ekivalen Norton lengkap dan memverifikasinya silang terhadap ekivalen Thevenin jaringan yang sama. Cakupan: kasus jaringan Bab 10 subbab E dengan terminal beban sama; perhitungan I_N melalui hubung singkat; perhitungan Z_N dengan penonaktifan sumber; pemeriksaan silang Z_th = V_th/I_N dari hasil Bab 10 yang wajib cocok; perhitungan arus tiga beban yang sama dengan Bab 10 subbab E dari ekivalen Norton; perbandingan ketiga arus hasil kedua ekivalen yang wajib identik; dan simpulan kesetaraan kedua bentuk. Kedalaman: satu kasus penuh enam langkah dengan dua verifikasi silang eksplisit. Notasi: I_N ampere efektif bersudut; Z ohm kartesius dan polar; arus beban hasil kedua jalur disajikan berpasangan; selisih dilaporkan persen. Asumsi dan batas: kecocokan wajib tepat dalam batas pembulatan; selisih besar menunjuk galat di salah satu jalur dan ditelusuri dengan Bab 14 subbab E. Kesalahan umum: memverifikasi Norton dengan menghitung ulang Norton melalui jalur yang sama sehingga verifikasi tidak independen. Keterkaitan: merangkum Bab 10 dan Bab 11; tiga beban pembanding ini menjadi titik awal transfer daya maksimum Bab 12 subbab E.

</details>

</details>

<details>
<summary><strong>Bab 12: Transfer Daya Maksimum ke Beban Kompleks</strong></summary>

**Fokus bab:** Menerapkan syarat transfer daya rata-rata maksimum dari ekivalen Thevenin ke beban kompleks yang dapat diatur.

**Capaian bab:** Pembaca mampu menyatakan syarat konjugat, menghitung daya maksimum, dan menangani kasus beban yang hanya besarnya dapat diatur.

**Batas bab:** Syarat dan perhitungan daya maksimum; penurunan buktinya milik berkas Analisis Rangkaian Listrik; efisiensi penyaluran milik Buku 6; daya rinci milik Buku 5.

<details>
<summary>A. Pernyataan Syarat Transfer Daya Rata-Rata Maksimum (tanpa penurunan ulang)</summary>

**Brief:** Tujuan: pembaca dapat menyatakan masalah dan syarat transfer daya maksimum dalam bahasa fasor serta mengetahui letak buktinya. Cakupan: rumusan masalah yaitu beban Z_L apa yang menyerap daya rata-rata terbesar dari jaringan yang dilihat dari terminalnya, pernyataan syarat bahwa daya rata-rata maksimum tercapai saat Z_L sama dengan konjugat kompleks Z_th, penegasan bahwa penurunan syarat melalui optimisasi milik berkas Analisis Rangkaian Listrik dan buku ini menerapkannya, konteks terapan yaitu penyesuaian beban antena kecil, keluaran penguat audio, dan masukan alat ukur, dan pembedaan tegas bahwa maksimum daya bukan maksimum efisiensi yang menjadi urusan Buku 6. Kedalaman: pernyataan masalah dan syarat dua paragraf dengan tiga konteks terapan singkat. Notasi: Z_L = R_L + jX_L beban dan Z_th = R_th + jX_th sumber dalam ohm; konjugat ditandai garis atas atau tanda bintang yang didefinisikan pada kemunculan pertama; daya dalam watt. Asumsi dan batas: syarat berlaku untuk jaringan linier tunak dengan beban yang R dan X-nya dapat diatur bebas; kasus pengaturan terbatas menjadi subbab D. Kesalahan umum: mengira transfer daya maksimum otomatis berarti sistem efisien padahal separuh daya terbuang di R_th. Keterkaitan: bukti milik berkas Analisis Rangkaian Listrik; syaratnya dipakai subbab B dan C serta menjadi pembanding efisiensi pada Buku 6 Bab 1 subbab D.

</details>

<details>
<summary>B. Syarat Beban Konjugat: Z_L Sama dengan Konjugat Z_th</summary>

**Brief:** Tujuan: pembaca dapat menerapkan syarat konjugat dan menafsirkan maknanya per komponen. Cakupan: penulisan syarat Z_L = R_th − jX_th sehingga R_L = R_th dan X_L = −X_th, tafsiran bahwa bagian reaktif beban meniadakan reaktansi sumber sehingga arus menjadi maksimum untuk kombinasi R-X tersebut dan faktor daya yang dilihat sumber menjadi satu, contoh menyusun Z_L untuk Z_th = 15,4 + j12,3 ohm dari Bab 10 subbab C menjadi 15,4 − j12,3 ohm, pemeriksaan bahwa total reaktansi loop nol, dan latihan menyusun Z_L konjugat untuk tiga Z_th berbeda. Kedalaman: tiga latihan penyusunan beban konjugat dengan satu pemeriksaan reaktansi total. Notasi: Z_th dan Z_L dalam ohm kartesius; konjugasi hanya membalik tanda bagian imajiner; kondisi X total nol dinyatakan sebagai ciri yang menghubungkan ke resonansi. Asumsi dan batas: beban konjugat adalah komponen yang dapat berupa kombinasi R-L-C sesuai tanda X_th; realisasi komponennya mengikuti keterampilan Buku 3 Bab 15. Kesalahan umum: mengonjugatkan seluruh Z_th termasuk bagian real sehingga R_L negatif yang tidak pasif. Keterkaitan: memakai konjugat Buku 2 Bab 7 dan ekivalen Bab 10; kondisi X total nol ini adalah resonansi seri Buku 7 Bab 2 yang muncul dalam konteks daya.

</details>

<details>
<summary>C. Menghitung Daya Maksimum dari Parameter Rangkaian Ekivalen Thevenin</summary>

**Brief:** Tujuan: pembaca dapat menghitung nilai daya maksimum dan distribusi dayanya dari parameter ekivalen. Cakupan: penurunan singkat arus pada beban konjugat yaitu I = V_th/(2R_th) karena reaktansi saling meniadakan, rumus daya maksimum P_maks = |V_th|²/(4R_th), contoh menghitung P_maks untuk V_th = 176 ∠ −33,7° V dan R_th = 15,4 ohm dari jaringan Bab 10 menjadi sekitar 504 watt, perhitungan daya yang terdisipasi di R_th yang sama besarnya sebagai konfirmasi efisiensi 50 persen, dan latihan menghitung P_maks tiga ekivalen berbeda. Kedalaman: tiga latihan perhitungan dengan satu pemeriksaan distribusi daya. Notasi: |V_th| nilai efektif volt; R_th ohm; P_maks watt; efisiensi 50 persen dinyatakan sebagai konsekuensi bukan kejutan. Asumsi dan batas: rumus berlaku untuk beban konjugat penuh; bila hanya besar Z_L dapat diatur, dayanya lebih kecil dan rumusnya berbeda sesuai subbab D. Kesalahan umum: memakai V_th puncak alih-alih efektif sehingga P_maks berlebih dua kali. Keterkaitan: memakai Bab 10 dan subbab B; daya rinci P, Q, S dari beban yang sama dihitung tuntas pada Buku 5 Bab 8 dan efisiensi penyalurannya Buku 6 Bab 1.

</details>

<details>
<summary>D. Kondisi Terbatas ketika Hanya Besar Impedansi Beban Dapat Diatur</summary>

**Brief:** Tujuan: pembaca dapat menangani kasus nyata ketika beban hanya dapat diatur besarnya dengan sudut tetap atau terkendala. Cakupan: pernyataan bahwa beban konjugat penuh sering tak tersedia sehingga yang diatur hanya |Z_L| dengan sudut beban tetap misalnya induktif karena beban motor, hasil klasik bahwa daya maksimum pada pengaturan besar saja tercapai saat |Z_L| = |Z_th| yang dinyatakan tanpa penurunan, contoh menghitung daya pada |Z_L| = |Z_th| untuk jaringan Bab 10 dengan sudut beban terkendala +30 derajat lalu membandingkannya dengan P_maks konjugat penuh, tafsiran selisih sebagai harga dari kendala beban, dan latihan satu kasus sudut tetap berbeda. Kedalaman: satu contoh perbandingan penuh dan satu latihan mandiri. Notasi: |Z_L| dan |Z_th| dalam ohm; sudut beban φ_L tetap dinyatakan derajat; daya dalam watt; selisih terhadap P_maks dilaporkan persen. Asumsi dan batas: hasil |Z_L| = |Z_th| untuk sudut tetap dinyatakan sebagai hasil yang diterima; penurunannya melalui optimisasi satu peubah milik berkas Analisis Rangkaian Listrik. Kesalahan umum: menerapkan syarat konjugat pada beban yang sudutnya terkendala sehingga rancangan tidak dapat direalisasi. Keterkaitan: memakai subbab B dan C sebagai pembanding; kendala sudut beban induktif ini menjadi motivasi nyata koreksi faktor daya Buku 6 Bab 1.

</details>

<details>
<summary>E. Contoh Perhitungan Penyesuaian Beban dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan satu masalah penyesuaian beban lengkap dari jaringan asal sampai realisasi komponen. Cakupan: kasus jaringan Bab 10 subbab E dengan terminal beban a-b; penurunan ekivalen Thevenin V_th dan Z_th; penentuan beban konjugat Z_L = R_th − jX_th; realisasi Z_L sebagai kombinasi resistor dan kapasitor atau induktor pada 50 Hz dengan menghitung nilai C atau L dari X yang diminta memakai rumus balik Buku 3 Bab 15 subbab C; perhitungan P_maks; perbandingan daya tiga beban sembarang dari Bab 10 subbab E terhadap P_maks sebagai penegas keunggulan beban konjugat; dan simpulan. Kedalaman: satu kasus penuh tujuh langkah dengan satu realisasi komponen berangka. Notasi: Z_L ohm kartesius; nilai komponen hasil dalam ohm lalu henry atau farad dengan konversi eksplisit; P_maks watt; perbandingan daya dalam persen terhadap P_maks. Asumsi dan batas: realisasi komponen mengabaikan parasitik; model nyata menjadi catatan Buku 3 Bab 14; efisiensi 50 persen pada P_maks diterima sebagai sifat syarat ini bukan cacat rancangan untuk aplikasi sinyal kecil. Kesalahan umum: melaporkan Z_L konjugat tanpa merelasikannya ke komponen nyata yang dapat dipasang. Keterkaitan: merangkum Bab 10 sampai Bab 12; keterampilan realisasi komponennya dari Buku 3 Bab 15 subbab C dan daya lengkap beban menyesuaikan ini milik Buku 5 Bab 8.

</details>

</details>

<details>
<summary><strong>Bab 13: Rangkaian AC dengan Sumber Bergantung</strong></summary>

**Fokus bab:** Menangani sumber bergantung dalam persamaan node, mesh, superposisi, dan pencarian impedansi ekivalen.

**Capaian bab:** Pembaca mampu mengenali empat jenis sumber bergantung, memasukkannya ke persamaan sebagai fasor, dan menjaga agar tidak dinonaktifkan.

**Batas bab:** Sumber bergantung linier pada rangkaian AC tunak; op-amp sebagai kasus nyata sumber bergantung milik berkas Elektronika Analog; bukti teorema tetap milik berkas Analisis Rangkaian Listrik.

<details>
<summary>A. Jenis-Jenis Sumber Bergantung dan Simbolnya dalam Rangkaian AC</summary>

**Brief:** Tujuan: pembaca dapat mengenali empat jenis sumber bergantung beserta lambang dan koefisiennya. Cakupan: empat jenis yaitu sumber tegangan dikendalikan tegangan dengan koefisien μ tak bersatuan, sumber tegangan dikendalikan arus dengan koefisien r dalam ohm, sumber arus dikendalikan tegangan dengan koefisien g dalam siemens, dan sumber arus dikendalikan arus dengan koefisien β tak bersatuan, simbol berlian yang membedakan dari sumber bebas berbunyi bulat, penegasan bahwa di domain fasor koefisiennya tetap dan besaran kendalinya adalah fasor, contoh mengenali jenis pada dua cuplikan rangkaian, dan latihan mengidentifikasi jenis dan koefisien tiga simbol sumber. Kedalaman: tiga latihan identifikasi dengan penulisan hubungan kendali tiap sumber. Notasi: μ, r, g, β didefinisikan pada kemunculan pertama dengan satuannya; besaran kendali ditulis V_x atau I_x dengan indeks yang dirujuk ke gambar; sumber bergantung ditulis μV_x dan seterusnya. Asumsi dan batas: koefisien dianggap konstan yaitu sumber bergantung linier; kasus nyata op-amp dan transistor sebagai sumber bergantung dirujuk ke berkas Elektronika Analog. Kesalahan umum: memperlakukan simbol berlian sebagai sumber bebas lalu menonaktifkannya saat superposisi. Keterkaitan: menjadi dasar perlakuan subbab B sampai D; contoh rangkaian penuhnya subbab E dan Z_th bersumber bergantung memakai sumber uji Bab 10 subbab D.

</details>

<details>
<summary>B. Memperlakukan Sumber Bergantung sebagai Fasor dalam Persamaan Node</summary>

**Brief:** Tujuan: pembaca dapat memasukkan sumber bergantung ke persamaan node melalui hubungan kendali yang dinyatakan dalam peubah node. Cakupan: prosedur tiga langkah yaitu tulis persamaan node seperti biasa dengan sumber bergantung sebagai suku sumber, nyatakan besaran kendali V_x atau I_x dalam peubah tegangan node, substitusikan hubungan kendali sehingga sistem hanya memuat peubah node, contoh satu jaringan dua node dengan sumber arus bergantung gV_x yang sistem akhirnya disusun, catatan bahwa matriks hasil umumnya tidak simetris dan itu sah, dan latihan menyusun sistem satu jaringan bersumber bergantung tegangan. Kedalaman: satu contoh penuh tiga langkah dan satu latihan mandiri dengan kunci sistem. Notasi: koefisien g dalam siemens dan μ tak bersatuan; peubah node V₁ dan V₂ dalam volt; besaran kendali dinyatakan eksplisit sebagai selisih peubah node; matriks tak simetris ditandai. Asumsi dan batas: substitusi hubungan kendali wajib selesai sebelum sistem diselesaikan; meninggalkan V_x sebagai peubah bebas tambahan membuat sistem kurang persamaan. Kesalahan umum: mengharapkan simetri matriks lalu mengoreksi tanda yang sebenarnya sudah benar. Keterkaitan: memakai pola Bab 3; asimetri matriks menjadi salah satu ciri yang diperiksa Bab 14 subbab C; versi mesh-nya subbab C.

</details>

<details>
<summary>C. Memperlakukan Sumber Bergantung dalam Persamaan Mesh</summary>

**Brief:** Tujuan: pembaca dapat memasukkan sumber bergantung ke persamaan mesh melalui hubungan kendali dalam peubah arus mesh. Cakupan: prosedur cermin subbab B yaitu tulis KVL per mesh, nyatakan besaran kendali dalam arus mesh misalnya I_x = Iₐ − I_b pada cabang bersama, substitusikan sehingga sistem hanya memuat peubah mesh, contoh satu jaringan dua mesh dengan sumber tegangan bergantung βI_x, catatan matriks impedansi yang umumnya tak simetris, dan latihan menyusun sistem satu jaringan bersumber bergantung arus. Kedalaman: satu contoh penuh dan satu latihan mandiri dengan kunci sistem. Notasi: β tak bersatuan dan r dalam ohm; I_x dinyatakan sebagai kombinasi arus mesh sesuai Bab 5 subbab C; peubah Iₐ dan I_b ampere; ruas kanan volt. Asumsi dan batas: bila besaran kendali adalah tegangan suatu elemen, nyatakan tegangan itu melalui impedansi kali arus mesh lebih dahulu; langkah tambahan ini sering terlewat. Kesalahan umum: menulis besaran kendali sebagai arus satu mesh padahal ia arus cabang bersama yang merupakan selisih. Keterkaitan: cermin subbab B dan memakai Bab 5; contoh gabungan kedua perlakuan dikerjakan pada subbab E.

</details>

<details>
<summary>D. Sumber Bergantung tidak Boleh Dinonaktifkan saat Superposisi atau Pencarian Z_th</summary>

**Brief:** Tujuan: pembaca dapat menerapkan aturan baku perlakuan sumber bergantung pada superposisi dan ekivalen. Cakupan: aturan tegas bahwa hanya sumber bebas yang dinonaktifkan sedangkan sumber bergantung tetap aktif penuh pada setiap kontribusi superposisi dan selama pencarian Z_th, alasan bahwa sumber bergantung adalah bagian model rangkaian bukan masukan luar, akibat pada Z_th yaitu metode sumber uji Bab 10 subbab D menjadi wajib karena reduksi sederhana tidak sah, contoh kesalahan klasik menghitung Z_th dengan menolkan sumber bergantung lalu membandingkannya dengan hasil sumber uji yang berbeda jauh, dan latihan menilai empat prosedur benar atau salah. Kedalaman: satu contoh perbandingan salah-benar dan empat latihan penilaian prosedur. Notasi: sumber bebas ditandai dinolkan dan sumber bergantung ditandai tetap aktif pada tiap gambar kontribusi; Z_th hasil sumber uji dalam ohm. Asumsi dan batas: aturan berlaku untuk sumber bergantung linier; bila besaran kendali berasal dari sumber bebas tertentu, kontribusi sumber itu tetap dihitung melalui besaran kendali yang berubah per kontribusi. Kesalahan umum: menonaktifkan sumber bergantung karena bentuknya sumber lalu kehilangan suku kendali dari Z_th. Keterkaitan: melengkapi Bab 8 subbab B dan Bab 10 subbab C dan D; contoh penerapan penuh pada jaringan bersumber bergantung dikerjakan subbab E.

</details>

<details>
<summary>E. Contoh Rangkaian dengan Sumber Bergantung dan Penyelesaian Lengkap</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan satu jaringan bersumber bergantung secara lengkap dari persamaan sampai ekivalen Thevenin. Cakupan: kasus jaringan dengan sumber tegangan bebas 100 ∠ 0° V, impedansi 20 ohm dan j30 ohm, serta sumber tegangan bergantung 0,5V_x dengan V_x adalah tegangan lintas 20 ohm; penulisan hubungan kendali dalam arus loop; penyusunan dan penyelesaian persamaan mesh satu loop yang memuat sumber bergantung; perhitungan arus dan V_x; pencarian V_th pada terminal keluaran; pencarian Z_th melalui sumber uji 1 ∠ 0° V dengan sumber bebas dinolkan dan sumber bergantung tetap aktif; dan pemeriksaan kewajaran bahwa Z_th berbeda dari hasil reduksi tanpa sumber bergantung. Kedalaman: satu kasus penuh tujuh langkah dengan dua perhitungan ekivalen. Notasi: μ = 0,5 tak bersatuan; V_x volt; arus ampere; Z_th ohm kartesius dan polar; sumber uji ditandai sebagai alat bukan bagian rangkaian asli. Asumsi dan batas: koefisien 0,5 dipilih agar angka bersih; koefisien yang membuat rangkaian tak stabil misalnya osilasi berada di luar cakupan tunak dan menjadi milik berkas rangkaian dinamik serta Elektronika Analog. Kesalahan umum: memasukkan sumber bergantung ke ruas kanan lalu lupa bahwa besaran kendalinya sendiri fungsi peubah yang dicari. Keterkaitan: merangkum Bab 5, Bab 10, dan Bab 13; pola sumber uji yang sama dipakai Z_th rangkaian op-amp pada berkas Elektronika Analog dan model transistor kecil sinyal.

</details>

</details>

<details>
<summary><strong>Bab 14: Pemeriksaan Kewajaran Hasil dan Penelusuran Kesalahan Hitung</strong></summary>

**Fokus bab:** Menetapkan lapisan-lapisan pemeriksaan hasil analisis dan prosedur sistematis menelusuri galat.

**Capaian bab:** Pembaca mampu memeriksa kewajaran besar, memverifikasi dengan Kirchhoff independen, mengenali galat aljabar kompleks, dan menelusuri sumbernya.

**Batas bab:** Pemeriksaan hasil analisis fasor; keseimbangan daya rinci milik Buku 5 Bab 12; ketidakpastian pengukuran milik Buku 12 dan berkas Pengukuran Listrik.

<details>
<summary>A. Memeriksa Kewajaran Besar Tegangan dan Arus terhadap Nilai Sumber</summary>

**Brief:** Tujuan: pembaca dapat menjalankan pemeriksaan kewajaran orde besar sebagai lapisan verifikasi pertama dan termurah. Cakupan: senarai pertanyaan kewajaran yaitu apakah arus cabang seorde tegangan sumber dibagi impedansi tipikal, apakah tegangan node berada di antara nilai sumber-sumber yang mengapitnya untuk jaringan pasif, apakah tidak ada hasil yang melebihi sumber pada jaringan tanpa resonansi atau sumber bergantung, dan apakah satuan serta orde tiap hasil konsisten dengan data, contoh menilai tiga hasil analisis yang satu di antaranya jelas tidak wajar karena arus 400 ampere dari sumber 220 volt pada impedansi puluhan ohm, tindakan menolak dan menghitung ulang bila kewajaran gagal sebelum verifikasi mahal dijalankan, dan latihan menilai kewajaran empat set hasil. Kedalaman: empat latihan penilaian dengan tindakan lanjut tiap putusan. Notasi: orde besar dinyatakan sebagai kisaran pangkat sepuluh; perbandingan terhadap taksiran V/Z tipikal; hasil yang ditolak ditandai dan alasannya dicatat. Asumsi dan batas: pemeriksaan kewajaran dapat meloloskan hasil yang salah halus sehingga tidak menggantikan verifikasi Kirchhoff subbab C; pada jaringan resonan atau bersumber bergantung arus besar bisa sah dan catatan ini mencegah penolakan keliru. Kesalahan umum: membuang hasil yang sebenarnya benar karena tidak menyadari jaringan mengandung sumber bergantung yang dapat memperbesar arus. Keterkaitan: memakai taksiran |Z| Buku 3 Bab 13 subbab A; lapisan ini menjadi langkah pertama alur penelusuran subbab E.

</details>

<details>
<summary>B. Memeriksa Keseimbangan Daya sebagai Verifikasi Silang (rujukan Buku 5 Bab 12)</summary>

**Brief:** Tujuan: pembaca dapat mengenal pemeriksaan keseimbangan daya sebagai verifikasi silang terkuat dan batas penggunaannya di buku ini. Cakupan: gagasan bahwa jumlah daya yang dibangkitkan sumber wajib sama dengan jumlah daya yang diserap elemen sebagai konsekuensi kekekalan energi, bentuk sederhana yang dapat dipakai sekarang yaitu daya aktif P = I²R total pada resistansi dibandingkan dengan V I cos φ tiap sumber dengan φ dari hasil analisis, contoh memeriksa keseimbangan daya aktif jaringan dua mesh dari hasil Bab 6 subbab E dengan angka yang cocok dalam batas pembulatan, penegasan bahwa keseimbangan daya lengkap mencakup daya reaktif dan semu milik Buku 5 Bab 12 sehingga di sini hanya versi aktifnya, dan latihan memeriksa keseimbangan daya aktif satu jaringan. Kedalaman: satu contoh pemeriksaan daya aktif penuh dan satu latihan mandiri. Notasi: P dalam watt; I²R per resistor dijumlahkan; cos φ dihitung dari sudut hasil analisis; selisih keseimbangan dilaporkan persen. Asumsi dan batas: versi aktif saja yang dipakai di buku ini karena Q dan S belum didefinisikan formal; ketidakcocokan besar menunjuk galat analisis bukan pelanggaran kekekalan energi. Kesalahan umum: memeriksa keseimbangan dengan daya semu V I tanpa faktor daya sehingga hasil tampak tidak seimbang padahal perbandingannya yang salah. Keterkaitan: rujukan lengkap Buku 5 Bab 12; lapisan ini menjadi verifikasi silang kedua pada alur subbab E dan pola standar studi kasus Bab 15 subbab D.

</details>

<details>
<summary>C. Verifikasi dengan Hukum Kirchhoff pada Node atau Loop yang Belum Terpakai</summary>

**Brief:** Tujuan: pembaca dapat memilih tempat verifikasi Kirchhoff yang benar-benar independen dari persamaan yang sudah dipakai. Cakupan: prinsip bahwa verifikasi hanya bermakna bila memakai persamaan yang tidak ikut menyusun solusi yaitu node atau loop yang belum terpakai, prosedur mencatat persamaan yang sudah terpakai lalu memilih sisa yang bebas, contoh verifikasi hasil node Bab 4 subbab E dengan KVL pada loop luar yang belum terpakai dan verifikasi hasil mesh dengan KCL satu node sesuai Bab 6 subbab C, kriteria penerimaan selisih sebesar pembulatan, dan latihan memilih dua tempat verifikasi independen untuk satu jaringan tiga node tiga mesh. Kedalaman: satu contoh verifikasi loop bebas dan satu latihan pemilihan tempat. Notasi: persamaan terpakai dan bebas dicatat sebagai senarai bernomor; selisih verifikasi dalam persen; tempat verifikasi ditandai pada gambar. Asumsi dan batas: jaringan dengan N node dan M mesh selalu menyisakan kombinasi persamaan bebas yang cukup; bila semua persamaan terpakai, verifikasi beralih ke keseimbangan daya subbab B. Kesalahan umum: memverifikasi dengan persamaan yang persis dipakai menyusun solusi sehingga verifikasi selalu lolos apa pun galatnya. Keterkaitan: memakai Bab 1 dan melengkapi Bab 4 subbab E serta Bab 6 subbab C; prinsip independensi verifikasi ini menjadi pola baku Buku 12 Bab 12 tentang validasi model.

</details>

<details>
<summary>D. Kesalahan Aljabar Kompleks yang Paling Sering Terjadi</summary>

**Brief:** Tujuan: pembaca dapat menguasai katalog galat aljabar kompleks beserta gejala dan koreksinya. Cakupan: katalog enam galat beserta gejala masing-masing yaitu penjumlahan dalam polar, pembagian tanpa konjugat, tertukarnya cos dan sin saat konversi, mode derajat dan radian pada alat hitung, tanda suku bersama yang terbalik pada mesh atau node, dan pembulatan dini yang menumpuk, contoh numerik kecil memperlihatkan besar galat tiap jenis misalnya hasil bagi tanpa konjugat yang sudutnya berlawanan tanda, pasangan gejala dan tersangka sebagai alat diagnosis cepat, dan latihan mendiagnosis empat baris perhitungan yang salah. Kedalaman: empat latihan diagnosis dengan penunjukan jenis galat dan koreksinya. Notasi: galat dinamai konsisten dengan daftar Bab 6 subbab D yang diperluas dua butir; contoh numerik memakai angka sederhana agar galatnya tampak jelas. Asumsi dan batas: katalog berlaku untuk perhitungan tangan dan alat hitung saku; galat pembulatan alat numerik komputer tidak dibahas. Kesalahan umum: mengoreksi satu gejala dengan mengubah tanda hasil akhir alih-alih menemukan galat di langkah antara. Keterkaitan: memperluas Bab 6 subbab D dan melengkapi Bab 4 subbab C; katalog ini menjadi bahan diagnosis pada alur penelusuran subbab E.

</details>

<details>
<summary>E. Alur Sistematis Menelusuri Sumber Kesalahan Hasil Analisis</summary>

**Brief:** Tujuan: pembaca dapat menjalankan alur penelusuran galat yang terstruktur ketika hasil tidak lolos verifikasi. Cakupan: alur lima langkah yaitu mulai dari lapisan termurah kewajaran subbab A, lalu verifikasi Kirchhoff independen subbab C, lalu keseimbangan daya subbab B, bila gagal telusuri mundur langkah bernomor dengan katalog subbab D, dan terakhir periksa ulang penyusunan persamaan terhadap gambar fasor, aturan bahwa penelusuran selalu dari gejala ke langkah bukan mengulang semua dari nol, contoh menelusuri satu galat tanda suku bersama yang disisipkan pada sistem dua mesh sampai ketemu langkahnya, kebiasaan mencatat galat pribadi ke dalam daftar periksa pribadi, dan latihan menelusuri satu kasus gagal verifikasi. Kedalaman: satu contoh penelusuran penuh dan satu latihan mandiri dengan kunci langkah penyebab. Notasi: langkah bernomor dari catatan perhitungan menjadi ruang pencarian; hasil tiap lapisan verifikasi dicatat lolos atau gagal sebagai peta penelusuran. Asumsi dan batas: alur mengandaikan catatan perhitungan bernomor sesuai disiplin Bab 9 subbab C Buku 3; tanpa jejak bernomor penelusuran mundur tidak mungkin. Kesalahan umum: mengulang seluruh perhitungan dengan tergesa sehingga galat sistematis yang sama terulang persis. Keterkaitan: merangkum Bab 14 seluruhnya; alur ini menjadi prosedur wajib studi kasus Bab 15 subbab D dan budaya kerja verifikasi Buku 12.

</details>

</details>

<details>
<summary><strong>Bab 15: Studi Kasus: Analisis Jaringan AC Dua Loop dengan Angka Nyata</strong></summary>

**Fokus bab:** Workshop terpadu menganalisis satu jaringan dua loop berangka nyata dengan dua metode dan interpretasi fisis lengkap.

**Capaian bab:** Pembaca mampu merencanakan, menyelesaikan, memverifikasi silang, dan menafsirkan analisis jaringan AC nyata dari awal sampai akhir.

**Batas bab:** Jaringan dua loop satu frekuensi; interpretasi daya memakai P = I²R dan VI cos φ dasar karena P, Q, S formal milik Buku 5.

<details>
<summary>A. Deskripsi Jaringan dan Data Komponen Berupa Nilai Nyata</summary>

**Brief:** Tujuan: pembaca dapat menerima deskripsi jaringan nyata dan menerjemahkannya menjadi data kerja yang lengkap. Cakupan: kasus jaringan distribusi kecil satu fasa yaitu sumber 220 volt 50 Hz dengan impedansi saluran 0,4 + j0,6 ohm menuju simpul beban, beban satu motor dimodelkan 20 + j15 ohm, beban dua pemanas 40 ohm, dan beban tiga lampu dimodelkan 60 − j80 ohm setelah kapasitor internalnya diperhitungkan; penerjemahan deskripsi menjadi gambar rangkaian dua loop tiga cabang beban; pencatatan data sebagai senarai bernomor dengan satuan pokok; identifikasi besaran yang diminta yaitu arus tiap beban, tegangan simpul beban, dan daya aktif tiap cabang; dan pemeriksaan awal syarat tunak satu frekuensi. Kedalaman: satu penerjemahan deskripsi penuh menjadi data dan gambar kerja. Notasi: impedansi ohm kartesius; sumber volt efektif 50 Hz; daya watt sebagai besaran diminta; gambar kerja ditandai terminal dan node. Asumsi dan batas: model beban adalah penyederhanaan yang sah untuk latihan; model motor nyata lebih rumit dan milik berkas Mesin Listrik; angka dipilih realistis untuk skala rumah dan bengkel kecil. Kesalahan umum: langsung menghitung tanpa menerjemahkan deskripsi menjadi gambar sehingga topologi salah baca. Keterkaitan: memakai persiapan Bab 2; jaringan ini diselesaikan subbab B sampai E dan menjadi miniatur distribusi yang diperluas Buku 6 Bab 9.

</details>

<details>
<summary>B. Perencanaan Metode dan Transformasi ke Domain Fasor</summary>

**Brief:** Tujuan: pembaca dapat menyusun rencana metode beralasan dan gambar fasor lengkap untuk jaringan studi kasus. Cakupan: transformasi seluruh elemen ke impedansi dan sumber ke fasor 220 ∠ 0° V dengan referensi dipilih pada sumber; penghitungan jumlah node esensial dua selain referensi dan jumlah mesh dua; penerapan strategi keputusan Bab 7 subbab D yang menghasilkan kedua metode setara jumlahnya sehingga keduanya akan dipakai sebagai verifikasi silang; catatan rencana tiga baris sesuai Bab 2 subbab D; pertimbangan bahwa admitansi tiga cabang beban memudahkan node; dan penyiapan tabel kerja langkah bernomor sebelum menghitung. Kedalaman: satu perencanaan penuh lima langkah berhenti sebelum eksekusi. Notasi: N − 1 = 1 persamaan node karena salah satu node terikat sumber dan M = 2 persamaan mesh dicatat eksplisit; admitansi beban dalam siemens dipersiapkan; rencana tiga baris ditulis sebagai kalimat. Asumsi dan batas: jumlah persamaan node bergantung pilihan referensi; dengan referensi di terminal sumber, node simpul beban menjadi satu-satunya peubah bebas dan itu keunggulan yang dicatat. Kesalahan umum: merencanakan dua metode tetapi hanya mengeksekusi satu sehingga verifikasi silang batal. Keterkaitan: memakai Bab 2 dan Bab 7; rencana ini dieksekusi subbab C dan D sebagai dua jalur yang hasilnya wajib bertemu.

</details>

<details>
<summary>C. Penyelesaian Lengkap dengan Metode Node</summary>

**Brief:** Tujuan: pembaca dapat mengeksekusi jalur node studi kasus dari persamaan sampai seluruh besaran yang diminta. Cakupan: penulisan admitansi total simpul beban sebagai jumlah admitansi saluran seri sumber dan tiga cabang beban; penyusunan satu persamaan node tunggal; perhitungan tegangan simpul V_b sekitar 208 ∠ −6,5° V; penurunan arus tiap beban melalui I = V_b/Z; perhitungan arus saluran; penurunan daya aktif tiap cabang melalui I²R; penyajian seluruh hasil dalam senarai bernomor bersatuan; dan persiapan data untuk verifikasi mesh. Kedalaman: satu eksekusi penuh tujuh langkah dengan satuan tiap angka. Notasi: V_b volt efektif bersudut; arus beban ampere; admitansi siemens empat desimal; daya watt; langkah bernomor sebagai jejak audit. Asumsi dan batas: persamaan node tunggal sah karena referensi dipilih di sumber; hasil ini menjadi acuan yang diverifikasi subbab D bukan dianggap benar otomatis. Kesalahan umum: menghitung arus beban dari tegangan sumber penuh 220 volt bukan dari tegangan simpul hasil. Keterkaitan: memakai Bab 3 dan Bab 4; hasilnya dibandingkan dengan mesh pada subbab D dan ditafsirkan subbab E.

</details>

<details>
<summary>D. Verifikasi Silang Hasil dengan Metode Mesh</summary>

**Brief:** Tujuan: pembaca dapat mengeksekusi jalur mesh secara independen dan membuktikan kedua jalur bertemu. Cakupan: penyusunan dua persamaan mesh dari gambar fasor subbab B; penyelesaian sistem dua peubah dengan Cramer; penurunan arus cabang beban dari kombinasi arus mesh; perbandingan tiap besaran dengan hasil node subbab C dengan selisih wajib di bawah setengah persen; pemeriksaan tambahan keseimbangan daya aktif total dibangkitkan melawan diserap; contoh tindakan penelusuran Bab 14 subbab E bila selisih besar termasuk satu galat yang sengaja disimulasikan pada catatan kaki latihan; dan simpulan hasil terverifikasi ganda. Kedalaman: satu eksekusi mesh penuh dengan dua lapisan verifikasi dan satu simulasi penelusuran galat. Notasi: Iₐ dan I_b ampere efektif; selisih node-mesh dilaporkan persen per besaran; daya aktif total watt pada kedua sisi keseimbangan; langkah bernomor. Asumsi dan batas: kecocokan dua metode membuktikan konsistensi aljabar bukan kebenaran model; kesalahan model misalnya salah baca topologi lolos dari verifikasi ini dan menjadi urusan subbab E serta Buku 12. Kesalahan umum: menyatakan terverifikasi padahal mesh dihitung dari arus node sebagai masukan sehingga tidak independen. Keterkaitan: memakai Bab 5, Bab 6, dan Bab 14; hasil ganda ini menjadi bahan tafsiran subbab E dan pola wajib seluruh studi kasus seri.

</details>

<details>
<summary>E. Interpretasi Fisis Hasil: Besar, Fasa, dan Arah Aliran Daya</summary>

**Brief:** Tujuan: pembaca dapat menerjemahkan angka hasil menjadi pernyataan fisis yang bermakna bagi keputusan teknik. Cakupan: tafsiran jatuh tegangan saluran sekitar 12 volt atau 5,5 persen sebagai penyebab tegangan beban di bawah nominal; tafsiran sudut arus motor yang tertinggal sebagai ciri beban induktif dan sudut cabang lampu yang mendahului sebagai efek kapasitor internal; pernyataan arah aliran daya aktif dari sumber ke seluruh beban dengan nilai per cabang; pengamatan bahwa cabang kapasitif menyuplai daya reaktif lokal yang meringankan saluran sebagai pratinjau koreksi faktor daya; penilaian apakah jaringan layak atau perlu perbaikan dengan kriteria kualitatif; dan latihan menafsirkan satu variasi data beban. Kedalaman: satu tafsiran penuh lima butir dari angka subbab C dan D ditambah satu latihan variasi. Notasi: jatuh tegangan dalam volt dan persen; sudut arus derajat dengan istilah tertinggal dan mendahului; daya aktif per cabang watt; arah aliran dinyatakan sumber ke beban. Asumsi dan batas: tafsiran daya memakai P = I²R dan VI cos φ dasar; dekomposisi P, Q, S formal menunggu Buku 5 sehingga istilah daya reaktif dipakai kualitatif; batas 5,5 persen jatuh tegangan dibandingkan praktik umum dan untuk ketentuan resmi perlu verifikasi standar setempat. Kesalahan umum: melaporkan angka tanpa kalimat tafsiran sehingga pembaca non-teknis tidak memperoleh makna. Keterkaitan: memakai Bab 12 subbab E Buku 3 tentang jatuh tegangan; tafsiran kapasitor internal menjadi pintu koreksi faktor daya Buku 6 Bab 1 dan daya reaktif formal Buku 5 Bab 3.

</details>

<details>
<summary>F. Pelajaran Metode yang Dapat Digeneralisasi ke Jaringan Lain</summary>

**Brief:** Tujuan: pembaca dapat menyarikan pelajaran metode dari studi kasus menjadi bekal yang berlaku untuk jaringan mana pun. Cakupan: senarai enam pelajaran tergeneralisasi yaitu terjemahkan deskripsi menjadi gambar sebelum menghitung, pilih referensi yang meminimumkan peubah, rencanakan dua metode bila ukurannya memungkinkan agar verifikasi silang gratis, jaga bentuk dan satuan tiap langkah, verifikasi berlapis dari termurah ke termahal, dan akhiri dengan tafsiran fisis bukan hanya angka; pemetaan tiap pelajaran ke bab pendukungnya sebagai rujukan ulang; contoh menerapkan senarai ini pada jaringan tiga node sebagai latihan rencana tanpa hitungan; penegasan bahwa pola yang sama dipakai buku-buku lanjut dengan kompleksitas bertambah; dan latihan menulis senarai pelajaran versi pribadi pembaca. Kedalaman: satu pemetaan enam pelajaran ke bab dan satu latihan rencana penerapan. Notasi: pelajaran dinomori 1 sampai 6 dan dirujuk ke bab dengan nomor eksplisit; tidak ada simbol atau angka baru. Asumsi dan batas: senarai pelajaran bersifat metode dan tidak menggantikan penguasaan isi tiap bab; pembaca dianjurkan mengulang bab yang dirujuk bila satu pelajaran terasa asing. Kesalahan umum: melompat ke buku berikutnya tanpa mampu mengulangi studi kasus ini dari deskripsi sampai tafsiran secara mandiri. Keterkaitan: merangkum Buku 4 seluruhnya dan menjadi jembatan metode ke daya Buku 5, resonansi Buku 7, dan tiga fasa Buku 10 yang jaringan studinya memakai pola kerja yang sama.

</details>

</details>

</details>
<details>
<summary><strong>Buku 5: Daya pada Rangkaian Arus Bolak-Balik</strong></summary>

**Fokus:** Tiga jenis daya pada tunak sinusoidal yaitu daya aktif P, daya reaktif Q, dan daya semu S, beserta segitiga daya, faktor daya, daya kompleks dan kekekalannya, daya per elemen, dan pengantar pembacaan wattmeter.

**Posisi dalam seri:** Buku kelima dari dua belas; melengkapi analisis rangkaian Buku 4 dengan bahasa energi dan menjadi motivasi langsung perbaikan faktor daya Buku 6, prasyarat daya tiga fasa Buku 10, dan daya nonsinusoidal Buku 11.

**Prasyarat:** Buku 3 seluruhnya khususnya nilai efektif Bab 13 dan sifat elemen Bab 2 sampai Bab 4; Buku 4 untuk beban gabungan dan verifikasi; nilai efektif dan daya sesaat Buku 1 Bab 9 dan Bab 13 sampai Bab 14; konjugat kompleks Buku 2 Bab 7.

**Jalur inti dan pengayaan:** Bab 1 sampai Bab 13 jalur inti berurutan; Bab 14 pengantar prinsip wattmeter yang aspek praktisnya milik Buku 12; Bab 15 studi kasus tagihan energi berangka sebagai latihan terpadu.

**Capaian pembelajaran:** Pembaca mampu menghitung P, Q, dan S dari data tegangan-arus, impedansi, maupun daya kompleks; menggambar segitiga daya dan menentukan faktor daya beserta sifatnya; memverifikasi hasil analisis melalui kekekalan daya kompleks; menghitung daya total gabungan beban seri dan paralel; serta menaksir energi dan arus saluran beban rumah tangga.

**Batas cakupan:** Metode dan ekonomi perbaikan faktor daya milik Buku 6; sistem dan daya tiga fasa milik Buku 10; daya nonsinusoidal dan daya distorsi milik Buku 11; penyambungan wattmeter praktis dan ketidakpastian ukur milik Buku 12 dan berkas Pengukuran Listrik; tarif listrik komersial rinci di luar cakupan seri.

<details>
<summary><strong>Bab 1: Daya Sesaat Beban Umum p(t) = v(t) i(t)</strong></summary>

**Fokus bab:** Membangun ungkapan daya sesaat beban umum berfasa dan menguraikannya menjadi komponen tetap dan berdenyut.

**Capaian bab:** Pembaca mampu menurunkan p(t) beban umum, menjelaskan denyut berfrekuensi ganda, dan mensketsa bentuk gelombangnya untuk berbagai sudut fasa.

**Batas bab:** Beban linier tunak sinusoidal; rata-rata periode penuh menjadi P milik Bab 2; energi penyimpanan elemen milik Bab 9 dan Bab 10.

<details>
<summary>A. Dari Daya Sesaat Komponen Tunggal ke Beban Umum Berfasa (menyambung Buku 1 Bab 13-14)</summary>

**Brief:** Tujuan: pembaca dapat menyusun ungkapan daya sesaat beban umum dari hasil kali tegangan dan arus yang berbeda fasa. Cakupan: penulisan v(t) = √2 V cos(ωt) dan i(t) = √2 I cos(ωt − φ) dengan V dan I nilai efektif serta φ selisih fasa tegangan dikurangi arus, hasil kali p(t) = v(t) i(t) sebagai titik tolak, penyambungan ke kasus komponen tunggal Buku 1 Bab 13 untuk resistor dan Bab 14 untuk L dan C sebagai kasus khusus φ = 0 dan φ = ±90 derajat, penegasan bahwa beban umum adalah campuran keduanya, dan latihan menuliskan p(t) untuk tiga nilai φ berbeda. Kedalaman: tiga latihan penulisan ungkapan dengan identifikasi kasus khusus tiap φ. Notasi: V dan I efektif volt dan ampere, φ derajat, ω rad/s, faktor √2 eksplisit pada amplitudo. Asumsi dan batas: tunak sinusoidal satu frekuensi; beban nonlinear membuat bentuk p(t) lain dan milik Buku 11. Kesalahan umum: menghilangkan √2 pada kedua amplitudo sehingga p(t) berlebih dua kali. Keterkaitan: menyambung Buku 1 Bab 13-14 dan menjadi bahan penguraian subbab B serta rata-rata Bab 2.

</details>

<details>
<summary>B. Menguraikan p(t) menjadi Komponen Tetap dan Komponen Berdenyut</summary>

**Brief:** Tujuan: pembaca dapat menguraikan p(t) beban umum menjadi suku tetap dan suku berdenyut melalui identitas trigonometri. Cakupan: penerapan identitas cos A cos B = ½[cos(A − B) + cos(A + B)] pada hasil kali subbab A, hasil penguraian p(t) = VI cos φ + VI cos(2ωt − φ) atau bentuk setara VI cos φ(1 + cos 2ωt) + VI sin φ sin 2ωt yang memisahkan bagian tak berdenyut dan bagian quadratur, identifikasi suku pertama sebagai cikal bakal daya aktif dan suku quadratur sebagai cikal bakal daya reaktif, pemeriksaan kasus φ = 0 dan φ = 90 derajat yang mengembalikan hasil Buku 1, dan latihan menguraikan dua kasus φ. Kedalaman: dua latihan penguraian penuh dengan pemeriksaan dua kasus khusus. Notasi: identitas trigonometri dinyatakan eksplisit sekali; suku-suku hasil dalam watt; bentuk quadratur memakai sin φ yang menghubungkan ke Bab 4. Asumsi dan batas: penguraian memakai identitas hasil kali kosinus dari Buku 1 Bab 2; kedua bentuk hasil setara dan dipilih sesuai keperluan gambar. Kesalahan umum: salah tanda pada suku selisih frekuensi karena tertukar A − B dengan B − A. Keterkaitan: memakai Buku 1 Bab 2 dan Bab 13; suku tetap menjadi P pada Bab 2 dan Bab 3 sedangkan suku quadratur menjadi Q pada Bab 4.

</details>

<details>
<summary>C. Frekuensi Denyut Daya yang Dua Kali Frekuensi Tegangan</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dan menghitung frekuensi denyut daya beserta konsekuensinya. Cakupan: pembacaan suku cos(2ωt − φ) sebagai denyut berfrekuensi 2ω yaitu 100 Hz pada jaringan 50 Hz, alasan penggandaan yaitu hasil kali dua sinusoida berfrekuensi sama, konsekuensi praktis denyut torsi pada motor dan kedip cahaya lampu pijar yang keduanya mengikuti 100 Hz, perhitungan periode denyut 10 milisekon, dan latihan menyatakan frekuensi dan periode denyut untuk tiga frekuensi jaringan berbeda. Kedalaman: tiga latihan perhitungan frekuensi denyut dengan satu paragraf konsekuensi praktis. Notasi: f dalam hertz, ω = 2πf rad/s, periode denyut T/2 dalam sekon dan milisekon. Asumsi dan batas: konsekuensi mekanis dan optis disebut kualitatif; analisis torsi motor rinci milik berkas Mesin Listrik. Kesalahan umum: menyatakan daya berdenyut pada 50 Hz sehingga periode dan konsekuensinya salah dua kali. Keterkaitan: menyambung pengamatan kedip Buku 1 Bab 1 dan menjadi dasar pengukuran riak daya pada Buku 12; suku denyut ini terbukti tak menyumbang rata-rata pada Bab 2 subbab B.

</details>

<details>
<summary>D. Makna Fisis Bagian Tetap dan Bagian Berdenyut</summary>

**Brief:** Tujuan: pembaca dapat menafsirkan kedua bagian p(t) sebagai aliran energi yang berbeda watak. Cakupan: tafsiran bagian tetap VI cos φ sebagai aliran energi satu arah netto dari sumber ke beban yang menjadi kerja berguna misalnya kalor dan mekanik, tafsiran bagian berdenyut quadratur VI sin φ sin 2ωt sebagai energi yang bolak-balik disimpan lalu dikembalikan tiap setengah periode denyut, analogi mekanis dorong gesek untuk bagian tetap dan pegas untuk bagian berdenyut, penjelasan bahwa beban menyerap netto hanya bagian tetap, dan latihan menafsirkan komposisi p(t) tiga beban berbeda φ. Kedalaman: tiga latihan tafsiran komposisi dengan kalimat energi per beban. Notasi: VI cos φ dan VI sin φ dalam watt sebagai amplitudo kedua bagian; arah energi dinyatakan sumber ke beban dan beban ke sumber bergantian. Asumsi dan batas: tafsiran energi bolak-balik dimaterialkan sebagai medan magnet dan medan listrik pada Bab 9 dan Bab 10. Kesalahan umum: menganggap bagian berdenyut sebagai rugi yang terbuang padahal energinya kembali ke sumber. Keterkaitan: menjadi jembatan makna Bab 3 dan Bab 4; penyimpanan energinya dihitung Bab 9 subbab D dan Bab 10 subbab D.

</details>

<details>
<summary>E. Contoh Perhitungan p(t) untuk Beban dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menghitung dan mengevaluasi p(t) beban nyata pada waktu-waktu terpilih. Cakupan: kasus beban 220 volt 50 Hz menarik 5 ampere efektif dengan arus tertinggal 36,87 derajat; penulisan v(t) dan i(t) eksplisit; penguraian p(t) menjadi 880(1 + cos(200πt − 36,87°)) watt ditambah suku quadratur 660 sin(200πt − 36,87°) watt atau bentuk setara hasil kali langsung; evaluasi p(t) pada empat titik waktu terpilih dalam satu periode denyut termasuk titik nol dan titik ekstrem; penafsiran tanda negatif sesaat sebagai pengembalian energi; dan latihan mengevaluasi p(t) beban berbeda φ pada tiga titik waktu. Kedalaman: satu contoh penuh lima langkah dan satu latihan mandiri. Notasi: nilai efektif volt dan ampere; cos 36,87° = 0,8 dan sin 36,87° = 0,6 dipakai eksplisit; waktu dalam milisekon; p(t) dalam watt sesaat. Asumsi dan batas: evaluasi titik waktu memakai kalkulator atau substitusi sudut istimewa; bentuk gelombang penuhnya digambar subbab F. Kesalahan umum: mengevaluasi suku 2ωt dengan ω alih-alih 2ω sehingga seluruh titik waktu salah. Keterkaitan: memakai Bab 1 subbab A sampai D; nilai rata-rata hasil evaluasi ini dikonfirmasi Bab 2 subbab E dan sketsanya subbab F.

</details>

<details>
<summary>F. Sketsa Bentuk Gelombang Daya untuk Berbagai Sudut Fasa</summary>

**Brief:** Tujuan: pembaca dapat mensketsa dan membaca bentuk gelombang daya untuk rentang sudut fasa dari nol sampai sembilan puluh derajat. Cakupan: ciri sketsa p(t) untuk φ = 0 yang seluruhnya positif beralas nol, φ = 90 derajat yang simetris murni berdenyut dengan rata-rata nol, dan φ antaranya yang bergeser ke bawah sampai menyentuh atau sedikit menembus sumbu nol, hubungan luas daerah positif netto dengan daya aktif dan luas bergantian dengan daya reaktif, prosedur sketsa tiga langkah dari amplitudo kedua suku, dan latihan mensketsa tiga kasus φ dengan sumbu berskala. Kedalaman: tiga latihan sketsa berskala dengan pembacaan luas kualitatif tiap kasus. Notasi: sumbu tegak watt dan sumbu datar milisekon atau derajat listrik 2ωt; amplitudo VI(1 + cos φ) dan titik minimum VI(cos φ − 1) dinyatakan sebagai patokan sketsa. Asumsi dan batas: sketsa kualitatif berskala patokan bukan plot presisi; plot presisi menjadi latihan alat gambar pada Buku 12 Bab 3. Kesalahan umum: menggambar p(t) berfrekuensi sama dengan v(t) padahal denyutnya dua kali lipat. Keterkaitan: memvisualkan Bab 1 seluruhnya; pembacaan luas menjadi intuisi rata-rata Bab 2 subbab A dan segitiga daya Bab 6.

</details>

</details>

<details>
<summary><strong>Bab 2: Daya Rata-Rata pada Keadaan Tunak Sinusoidal</strong></summary>

**Fokus bab:** Menurunkan daya rata-rata satu periode dan menetapkan peran cos φ sebagai penentunya.

**Capaian bab:** Pembaca mampu merata-ratakan p(t), menjelaskan lenyapnya suku berdenyut, dan menghitung P = VI cos φ pada kasus nyata.

**Batas bab:** Rata-rata periode penuh sinusoidal; definisi formal P sebagai besaran bernama milik Bab 3; energi kWh milik Bab 15.

<details>
<summary>A. Merata-ratakan Daya Sesaat selama Satu Periode Penuh</summary>

**Brief:** Tujuan: pembaca dapat melaksanakan operasi rata-rata periode pada p(t) dan memperoleh ungkapan daya rata-rata. Cakupan: definisi rata-rata sebagai integral p(t) dt dibagi T tanpa menuntut penurunan integral rinci sehingga cukup dinyatakan hasilnya, penerapan pada bentuk terurai Bab 1 subbab B, hasil bahwa suku tetap lolos utuh menjadi VI cos φ, pernyataan bahwa suku berdenyut memberi nol yang dibuktikan subbab B, penulisan lambang P untuk daya rata-rata, dan latihan merata-ratakan p(t) dua beban berbeda φ. Kedalaman: dua latihan rata-rata dengan hasil numerik. Notasi: P dalam watt; T periode 20 milisekon pada 50 Hz; integral ditulis sebagai operasi rata-rata tanpa perluasan langkah kalkulus. Asumsi dan batas: rata-rata diambil atas satu periode penuh denyut; rata-rata atas jendela sembarang tidak menghasilkan P dan catatan ini mencegah salah pakai. Kesalahan umum: merata-ratakan amplitudo puncak v dan i lalu mengalikannya sehingga hasil berlebih √2 kali √2 = 2 kali. Keterkaitan: memakai penguraian Bab 1 subbab B; hasilnya menjadi definisi operasional Bab 3 dan bukti nolnya subbab B bab ini.

</details>

<details>
<summary>B. Alasan Komponen Berdenyut Menyumbang Nol pada Rata-Rata</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa integral satu periode penuh dari sinusoida berfrekuensi berapa pun bernilai nol. Cakupan: argumen simetri bahwa luas positif dan negatif sinusoida lengkap saling meniadakan, pernyataan hasil untuk cos(2ωt − φ) berapa pun φ-nya, konfirmasi numerik dengan menghitung luas dua setengah periode denyut yang berlawanan tanda, kaitan dengan pengamatan energi bolak-balik Bab 1 subbab D yaitu energi yang dipinjam selalu dikembalikan dalam satu periode, dan latihan menunjukkan lenyapnya suku denyut pada dua ungkapan p(t). Kedalaman: dua latihan konfirmasi dengan satu pemeriksaan numerik luas. Notasi: 2ωt dalam derajat atau radian konsisten; luas dalam joule sebagai integral daya terhadap waktu dinyatakan sekali. Asumsi dan batas: lenyapnya suku berlaku untuk rata-rata satu periode penuh atau kelipatannya; untuk jendela pendek suku denyut justru dominan dan ini menjadi dasar pengukuran riak Buku 12. Kesalahan umum: mengira suku denyut hilang karena kecil padahal ia hilang karena simetri berapa pun amplitudonya. Keterkaitan: melengkapi Bab 2 subbab A dan Bab 1 subbab D; argumen simetri yang sama dipakai nilai efektif Buku 1 Bab 9 dan ortogonalitas harmonisa Buku 11 Bab 4.

</details>

<details>
<summary>C. Faktor cos φ sebagai Penentu Besar Daya Rata-Rata</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan peran cos φ dan menghitung dampaknya pada daya yang diserahkan. Cakupan: pembacaan P = VI cos φ bahwa untuk V dan I tetap daya aktif mengecil saat φ membesar, tabel dilarang sehingga disajikan tiga kasus berurutan yaitu φ = 0 dengan P = VI, φ = 60 derajat dengan P = 0,5 VI, dan φ = 90 derajat dengan P = 0, tafsiran bahwa arus yang sama besar mengantarkan daya berbeda tergantung fasanya, pengenalan istilah cos φ sebagai faktor daya yang dibakukan Bab 7, dan latihan menghitung P tiga beban dengan V dan I sama tetapi φ berbeda. Kedalaman: tiga latihan perhitungan dengan perbandingan hasil satu paragraf. Notasi: cos φ tak bersatuan; P watt; V volt dan I ampere efektif; φ derajat. Asumsi dan batas: perbandingan mengandaikan V dan I dijaga tetap; pada kenyataan beban berφ besar menarik I lebih besar untuk P sama dan itu menjadi masalah arus saluran Bab 15 subbab D. Kesalahan umum: menyimpulkan beban induktif tidak memakai daya padahal P-nya kecil tapi bukan nol. Keterkaitan: menjadi inti definisi faktor daya Bab 7 dan motivasi koreksi Buku 6 Bab 1; dampak arus salurannya dihitung Bab 15 subbab D.

</details>

<details>
<summary>D. Daya Rata-Rata pada Beban Resistif Murni dan Reaktif Murni</summary>

**Brief:** Tujuan: pembaca dapat menghitung dan menafsirkan daya rata-rata dua kasus batas beban. Cakupan: kasus resistif φ = 0 sehingga P = VI = I²R = V²/R sebagai konfirmasi hasil Buku 1 Bab 13, kasus reaktif murni φ = ±90 derajat sehingga P = 0 sebagai konfirmasi Buku 1 Bab 14, tafsiran bahwa resistor mengubah energi listrik permanen menjadi kalor sedangkan L dan C hanya meminjam dan mengembalikan, penjelasan mengapa kumparan nyata ber-DCR tetap menyerap P kecil melalui komponen resistifnya merujuk Buku 3 Bab 14, dan latihan menghitung P empat beban campuran dua kasus batas. Kedalaman: empat latihan dengan dua kasus batas dan dua kasus antara. Notasi: R dalam ohm; X dalam ohm bertanda; P watt; φ derajat; DCR disebut sebagai resistansi seri kumparan nyata. Asumsi dan batas: kasus reaktif murni mengandaikan elemen ideal; kumparan dan kapasitor nyata selalu memiliki komponen resistif kecil. Kesalahan umum: menghitung P induktor nyata sebagai nol penuh padahal DCR-nya menyerap daya dan menjadi panas. Keterkaitan: menyambung Buku 1 Bab 13-14 dan Buku 3 Bab 14; daya elemen ideal dihitung rinci pada Bab 8, Bab 9, dan Bab 10.

</details>

<details>
<summary>E. Contoh Perhitungan Daya Rata-Rata dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan daya rata-rata beban nyata dari data pelat nama maupun hasil analisis. Cakupan: kasus motor kecil 220 volt menarik 4 ampere dengan faktor sudut φ = 53,13 derajat tertinggal; perhitungan P = 220 × 4 × cos 53,13° = 528 watt; pemeriksaan silang melalui impedansi beban Z = 55 ∠ 53,13° ohm sehingga P = I²R dengan R = 33 ohm memberi 528 watt juga; perhitungan energi pemakaian 8 jam menjadi 4,22 kWh sebagai pratinjau Bab 15; perbandingan dengan beban resistif 4 ampere yang menyerap 880 watt untuk menegaskan peran φ; dan latihan menghitung P tiga beban berbeda data. Kedalaman: satu kasus penuh dua jalur pemeriksaan dan tiga latihan mandiri. Notasi: V dan I efektif; cos 53,13° = 0,6 eksplisit; R ohm dari Z; P watt; energi kWh dinyatakan sebagai P kali jam. Asumsi dan batas: motor dimodelkan R-L seri; model motor nyata lebih rumit milik berkas Mesin Listrik; tarif tidak dihitung di sini. Kesalahan umum: memakai 4 ampere sebagai arus DC lalu menghitung P = VI = 880 watt tanpa faktor cos φ. Keterkaitan: merangkum Bab 1 dan Bab 2; energi kWh-nya menjadi inti studi kasus Bab 15 dan cos φ-nya dibakukan Bab 7.

</details>

</details>

<details>
<summary><strong>Bab 3: Daya Aktif P dan Satuan Watt</strong></summary>

**Fokus bab:** Membakukan daya aktif sebagai besaran bernama dengan rumus, satuan, dimensi, dan peran penagihannya.

**Capaian bab:** Pembaca mampu mendefinisikan P, menghitungnya dari tiga jalur data berbeda, dan menjelaskan mengapa P yang ditagih sebagai energi.

**Batas bab:** Definisi dan perhitungan P; Q milik Bab 4; S milik Bab 5; tarif rinci di luar cakupan seri.

<details>
<summary>A. Definisi Daya Aktif sebagai Komponen yang Benar-Benar Bekerja</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan daya aktif secara operasional dan konseptual. Cakupan: definisi operasional P sebagai rata-rata periode dari p(t) hasil Bab 2 subbab A, definisi konseptual sebagai laju energi yang berubah bentuk permanen menjadi kalor, cahaya, atau kerja mekanik, pembedaan tegas dari komponen yang kembali ke sumber tiap periode, contoh mengenali bagian aktif pada tiga peralatan yaitu kalor setrika, cahaya lampu, dan mekanik pompa, serta penulisan tiga rumus setara P = VI cos φ = I²R = V²/R untuk beban dengan R bagian resistif Z. Kedalaman: definisi dua jalur dengan tiga contoh peralatan dan tiga rumus setara beserta syarat pakainya. Notasi: P dalam watt; R adalah komponen resistif impedansi bukan besar |Z|; syarat tiap rumus dinyatakan eksplisit. Asumsi dan batas: definisi mengandaikan tunak sinusoidal; untuk gelombang terdistorsi P tetap rata-rata p(t) tetapi rumus VI cos φ tidak langsung berlaku dan itu milik Buku 11 Bab 5. Kesalahan umum: memakai P = V²/R dengan V jatuh pada |Z| penuh alih-alih pada R saja. Keterkaitan: memakai Bab 2; pasangan Q dan S-nya Bab 4 dan Bab 5; versi nonsinusoidalnya Buku 11 Bab 5.

</details>

<details>
<summary>B. Satuan Watt dan Dimensi Daya Aktif</summary>

**Brief:** Tujuan: pembaca dapat menyatakan satuan dan dimensi daya aktif serta awalan praktisnya. Cakupan: definisi watt sebagai joule per sekon dan kesetaraannya dengan volt kali ampere untuk bagian aktif, penelusuran dimensi dari P = VI cos φ dengan cos φ tak bersatuan, awalan praktis kilowatt dan megawatt dengan faktor pangkat sepuluh, pembedaan penamaan watt untuk P melawan VA untuk S dan var untuk Q yang rinciannya Bab 4 dan Bab 5, contoh mengonversi tiga nilai daya antar awalan, dan latihan konversi lima nilai. Kedalaman: lima latihan konversi dengan penelusuran dimensi satu kali. Notasi: W, kW, MW dengan faktor 10³ dan 10⁶; joule dan sekon sebagai satuan dasar; cos φ dinyatakan tak bersatuan. Asumsi dan batas: kesetaraan volt-ampere dan watt hanya untuk daya aktif; hasil kali VI umum adalah VA bukan watt. Kesalahan umum: menulis satuan P sebagai VA pada laporan teknis sehingga jenis dayanya kabur. Keterkaitan: menyambung disiplin satuan Buku 1 Bab 4 subbab F; pembedaan tiga satuan daya lengkap pada Bab 5 subbab B dan segitiga Bab 6.

</details>

<details>
<summary>C. Menghitung P dari Tegangan, Arus, dan Faktor Daya Efektif</summary>

**Brief:** Tujuan: pembaca dapat menghitung P dari ketiga jalur data yang lazim tersedia di lapangan. Cakupan: jalur pertama dari V, I, dan cos φ langsung, jalur kedua dari arus dan resistansi beban P = I²R bila Z diketahui, jalur ketiga dari daya kompleks yang bagian realnya P sesuai pratinjau Bab 11, contoh menghitung P satu beban melalui ketiga jalur dengan hasil wajib identik, pemilihan jalur sesuai data yang tersedia sebagai aturan praktis, dan latihan menghitung P tiga beban berbeda jalur data. Kedalaman: satu contoh tiga jalur dengan verifikasi kesamaan hasil dan tiga latihan. Notasi: V volt dan I ampere efektif; cos φ tak bersatuan; R ohm sebagai Re(Z); P watt; ketiga jalur dinomori. Asumsi dan batas: ketiga jalur setara hanya untuk sinusoidal; cos φ jalur pertama wajib diketahui sudutnya atau dihitung dari Z. Kesalahan umum: mencampur data yaitu memakai V efektif dengan I puncak sehingga P berlebih √2 kali. Keterkaitan: memakai Bab 2 dan impedansi Buku 3; jalur ketiga dibakukan pada daya kompleks Bab 11 subbab B.

</details>

<details>
<summary>D. Daya Aktif sebagai Besaran yang Ditagih pada Energi Listrik</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa energi yang ditagih berasal dari P bukan dari S atau Q. Cakupan: hubungan energi W = P t dengan W dalam joule atau kilowatt-jam untuk P dalam kilowatt dan t dalam jam, alasan fisis bahwa hanya energi yang berubah bentuk permanen yang dihitung sebagai pemakaian, penjelasan bahwa kWh meter rumah mengukur integral P terhadap waktu, catatan bahwa pelanggan industri besar sering juga ditagih komponen reaktif atau kVA maksimum sebagai kebijakan tarif yang rinciannya di luar cakupan seri, contoh menghitung energi dan biaya bulanan sederhana satu beban dengan tarif rupiah per kWh sebagai angka contoh, dan latihan menghitung energi tiga beban. Kedalaman: tiga latihan energi dengan satu contoh biaya berrupiah. Notasi: W energi dalam kWh dibedakan dari watt dengan penulisan jelas; P kilowatt; t jam; tarif rupiah per kWh sebagai angka contoh yang perlu verifikasi tarif berlaku. Asumsi dan batas: model penagihan disederhanakan pada kWh aktif; struktur tarif nyata berblok dan multiguna di luar cakupan. Kesalahan umum: menghitung tagihan dari S dalam kVA sehingga tagihan tertaksir terlalu besar untuk beban berfaktor daya rendah. Keterkaitan: memakai Bab 2 dan Bab 3; perhitungan energi bulanan penuh menjadi studi kasus Bab 15 dan peran Q pada penagihan industri menjadi motivasi Buku 6.

</details>

<details>
<summary>E. Contoh Perhitungan P pada Beban dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan daya aktif lengkap satu beban nyata dengan pemeriksaan berlapis. Cakupan: kasus pemanas air 220 volt dengan elemen resistif 48,4 ohm; perhitungan arus efektif 4,55 ampere; perhitungan P melalui tiga jalur yaitu VI, I²R, dan V²/R dengan hasil wajib sama sekitar 1000 watt; perhitungan energi pemakaian 2 jam per hari selama 30 hari menjadi 60 kWh; penafsiran faktor daya satu karena beban resistif murni; dan latihan menghitung P dan energi dua beban lain yaitu motor kecil dan lampu. Kedalaman: satu kasus penuh lima langkah dan dua latihan mandiri. Notasi: R ohm; I ampere efektif; P watt dan kilowatt; energi kWh; sudut φ = 0 dinyatakan untuk beban resistif. Asumsi dan batas: elemen pemanas dianggap resistansi tetap padahal nilainya berubah dengan suhu dan catatan ini merujuk sifat nyata Buku 3 Bab 14; angka 1000 watt dipilih bulat agar latihan bersih. Kesalahan umum: menghitung energi sebagai P kali menit tanpa mengonversi ke jam sehingga kWh salah 60 kali. Keterkaitan: merangkum Bab 3; kasus motor kecil dengan φ bukan nol menjadi pembanding Bab 7 dan energi bulanannya pola Bab 15.

</details>

</details>

<details>
<summary><strong>Bab 4: Daya Reaktif Q dan Satuan Var</strong></summary>

**Fokus bab:** Membakukan daya reaktif sebagai amplitudo pertukaran energi dengan satuan dan tanda yang tegas.

**Capaian bab:** Pembaca mampu mendefinisikan Q, menghitungnya, menetapkan tandanya untuk beban induktif dan kapasitif, dan menjelaskan peran pembangkitan medannya.

**Batas bab:** Definisi dan perhitungan Q pada sinusoidal; perbaikan Q milik Buku 6; Q nonsinusoidal milik Buku 11.

<details>
<summary>A. Definisi Daya Reaktif sebagai Komponen Pertukaran Energi</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan daya reaktif dari suku quadratur penguraian p(t). Cakupan: definisi Q sebagai amplitudo suku VI sin φ sin 2ωt dari Bab 1 subbab B yaitu komponen daya yang berdenyut simetris dengan rata-rata nol, tafsiran Q sebagai laju maksimum pertukaran energi antara sumber dan medan penyimpan beban, penegasan bahwa Q bukan daya yang hilang melainkan daya yang bolak-balik, contoh mengenali pertukaran pada kumparan motor yang membangun medan magnet tiap setengah periode, dan latihan menghitung Q tiga beban dari V, I, dan φ. Kedalaman: tiga latihan perhitungan dengan satu paragraf tafsiran per kasus. Notasi: Q = VI sin φ dalam var; φ derajat; sin φ positif untuk tertinggal dan negatif untuk mendahului sesuai Bab 2 subbab C dan tanda di subbab C bab ini. Asumsi dan batas: definisi sinusoidal; pada gelombang terdistorsi Q menjadi bagian dari persoalan daya nonsinusoidal Buku 11 Bab 5. Kesalahan umum: menyebut Q sebagai daya terbuang padahal energinya kembali ke sumber setiap setengah periode denyut. Keterkaitan: memakai Bab 1 subbab B dan D; tanda dan satuannya subbab B dan C; perannya di segitiga daya Bab 6.

</details>

<details>
<summary>B. Satuan Var dan Alasan Namanya Berbeda dari Watt</summary>

**Brief:** Tujuan: pembaca dapat memakai satuan var dengan benar dan menjelaskan mengapa ia dibedakan dari watt. Cakupan: asal nama var dari volt-ampere reactive sebagai kesepakatan penamaan internasional, alasan pembedaan yaitu Q tidak melakukan kerja netto sehingga menyebutnya watt menyesatkan, dimensi Q yang secara fisika sama dengan watt yaitu joule per sekon tetapi dibedakan secara kesepakatan penamaan, awalan kilovar dan megavar, contoh menuliskan hasil perhitungan tiga beban dengan satuan yang tepat P watt dan Q var, dan latihan memberi satuan pada enam nilai daya campuran. Kedalaman: enam latihan penyatuan dengan penjelasan nama satu paragraf. Notasi: var ditulis huruf kecil sesuai kebiasaan baku; kvar dengan faktor 10³; P dan Q selalu berbeda satuan penamaan. Asumsi dan batas: secara analisis dimensi var setara watt; pembedaan murni semantik-teknis dan dipertahankan agar laporan tidak ambigu. Kesalahan umum: menuliskan Q = 500 watt pada laporan sehingga jenis daya kabur bagi pembaca. Keterkaitan: menyambung pembedaan satuan Bab 3 subbab B; satuan ketiga VA untuk S menjadi Bab 5 subbab B.

</details>

<details>
<summary>C. Tanda Q Positif untuk Beban Induktif dan Negatif untuk Kapasitif</summary>

**Brief:** Tujuan: pembaca dapat menetapkan tanda Q sesuai sifat beban dan memakai konvensinya konsisten. Cakupan: konvensi Q positif untuk beban induktif dengan arus tertinggal karena sin φ positif, Q negatif untuk beban kapasitif dengan arus mendahului karena sin φ negatif, kesesuaian konvensi ini dengan tanda reaktansi X_L positif dan X_C negatif dari Buku 1 Bab 12 sehingga Q = I²X mengikuti tanda X, tafsiran bahwa beban kapasitif menyuntikkan daya reaktif ke jaringan yaitu menyerap Q negatif, contoh menetapkan tanda Q empat beban berbeda sifat, dan latihan menentukan tanda dan nilai Q lima kasus. Kedalaman: lima latihan tanda dan nilai dengan konsistensi dua rumus diperiksa. Notasi: Q var bertanda; φ derajat bertanda; Q = VI sin φ = I²X dinyatakan sebagai pasangan setara; X ohm bertanda. Asumsi dan batas: konvensi tanda ini mengikat seluruh seri dan sama dengan konvensi daya reaktif pada berkas Sistem Tenaga Listrik; sumber yang menyatakan Q kapasitor positif ada di literatur dan perbedaan itu ditandai agar pembaca waspada. Kesalahan umum: memberi Q kapasitor tanda positif lalu menjumlahkannya dengan Q induktor sehingga kompensasi saling meniadakan hilang dari hitungan. Keterkaitan: memakai konvensi Buku 1 Bab 12 dan sifat Bab 12 Buku 3; tanda Q ini menjadi dasar koreksi faktor daya Buku 6 dan arah aliran reaktif Buku 10.

</details>

<details>
<summary>D. Peran Q dalam Membangkitkan Medan Magnet dan Medan Listrik</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa beban tetap membutuhkan Q meski Q tidak melakukan kerja netto. Cakupan: penjelasan bahwa medan magnet motor dan transformator hanya ada selama arus mengalir sehingga energi medan harus dipinjam dari jaringan tiap siklus, penjelasan serupa untuk medan listrik kapasitor, tafsiran Q sebagai ukuran kapasitas pembangkitan medan bukan konsumsi energi, contoh kuantitatif energi maksimum tersimpan pada kumparan 0,1 H berarus 4 ampere puncak yaitu ½LI² sekitar 1,6 joule yang dipertukarkan 100 kali per sekon, akibat praktis bahwa jaringan tanpa pasokan Q tidak dapat menyalakan mesin-mesin bermedan, dan latihan menghitung energi pertukaran dua elemen. Kedalaman: dua latihan energi dengan satu paragraf tafsiran kebutuhan Q sistem. Notasi: L henry; I puncak ampere dengan konversi dari efektif dinyatakan; energi joule; laju pertukaran 2f = 100 Hz. Asumsi dan batas: perhitungan energi elemen ideal; perhitungan rinci siklus energi milik Bab 9 subbab D dan Bab 10 subbab D. Kesalahan umum: menyimpulkan Q tidak penting karena rata-ratanya nol padahal tanpanya medan tidak terbangun. Keterkaitan: menjadi pratinjau Bab 9 dan Bab 10; kebutuhan Q sistem ini menjadi motivasi kompensator Buku 6 Bab 8 dan Buku 11 Bab 13.

</details>

<details>
<summary>E. Contoh Perhitungan Q pada Beban dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan Q lengkap dengan tanda dan pemeriksaan silangnya. Cakupan: kasus motor kecil 220 volt 4 ampere dengan φ = 53,13 derajat tertinggal; perhitungan Q = VI sin φ = 220 × 4 × 0,8 = 704 var positif; pemeriksaan silang melalui reaktansi beban X = |Z| sin φ = 55 × 0,8 = 44 ohm sehingga Q = I²X = 16 × 44 = 704 var juga; pembandingan dengan P = 528 watt dari Bab 2 subbab E sebagai pasangan; perhitungan kasus kapasitor 50 µF pada 220 volt yang Q-nya negatif sekitar −152 var; dan latihan menghitung Q tiga beban dengan tanda. Kedalaman: satu kasus dua jalur pemeriksaan ditambah satu kasus kapasitif dan tiga latihan. Notasi: sin 53,13° = 0,8 eksplisit; Q var bertanda; X ohm; kasus kapasitor memakai X_C = −1/(ωC) sekitar −63,7 ohm. Asumsi dan batas: motor model R-L seri; Q kapasitor negatif menandakan arah pertukaran berlawanan sesuai konvensi subbab C. Kesalahan umum: melaporkan Q tanpa tanda sehingga sifat beban tidak terbaca. Keterkaitan: memakai Bab 2 subbab E sebagai pasangan P; tanda dan besar Q ini menjadi bahan segitiga daya Bab 6 dan sasaran koreksi Buku 6 Bab 5.

</details>

</details>

<details>
<summary><strong>Bab 5: Daya Semu S dan Satuan VA</strong></summary>

**Fokus bab:** Membakukan daya semu sebagai hasil kali kapasitas tegangan-arus beserta peran penamaannya.

**Capaian bab:** Pembaca mampu menghitung S, menjelaskan satuan VA untuk penamaan kapasitas, dan menghubungkannya dengan kapasitas penghantar dan transformator.

**Batas bab:** Definisi dan pemakaian S sinusoidal; pembebanan transformator nyata milik Buku 9 dan berkas Transformator; S nonsinusoidal milik Buku 11.

<details>
<summary>A. Definisi Daya Semu sebagai Hasil Kali Tegangan dan Arus Efektif</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan dan menghitung daya semu dari besaran terminal. Cakupan: definisi S = VI sebagai hasil kali nilai efektif tegangan dan arus tanpa faktor sudut, kedudukan S sebagai kapasitas daya yang harus disediakan sumber agar V dan I tersebut terwujud, hubungan S sebagai sisi miring yang memuat P dan Q yang dibuktikan Bab 6, contoh menghitung S motor Bab 4 subbab E yaitu 220 × 4 = 880 VA dengan P hanya 528 watt, tafsiran selisih sebagai kapasitas yang dipakai bergantian oleh pertukaran reaktif, dan latihan menghitung S empat beban. Kedalaman: empat latihan perhitungan dengan satu tafsiran selisih S dan P. Notasi: S dalam VA; V volt dan I ampere efektif; perbandingan P/S diperkenalkan sebagai pratinjau faktor daya Bab 7. Asumsi dan batas: definisi berlaku sinusoidal; pada terdistorsi S tetap VI tetapi hubungannya dengan P dan Q menjadi lebih rumit milik Buku 11 Bab 5. Kesalahan umum: menyebut S dalam watt sehingga kapasitas tertukar dengan konsumsi. Keterkaitan: memakai Bab 2 dan Bab 4; hubungan Pythagoras-nya Bab 6 subbab C dan penamaan kapasitas subbab B dan D.

</details>

<details>
<summary>B. Satuan Volt-Ampere dan Pemakaiannya untuk Penamaan Kapasitas</summary>

**Brief:** Tujuan: pembaca dapat memakai VA dan kVA sebagai satuan kapasitas dan membedakannya dari watt. Cakupan: alasan penamaan VA yaitu hasil kali langsung dua besaran ukur tanpa faktor sudut, awalan kVA dan MVA dengan faktor pangkat sepuluh, kebiasaan industri menamai kapasitas perangkat dalam VA karena arus yang menentukan ukuran fisik, contoh membaca tiga pelat nama yaitu UPS 1200 VA, transformator 10 kVA, dan generator 5 kVA beserta makna arusnya pada 220 volt, konversi VA ke arus untuk pemilihan penghantar sebagai pemakaian tersering, dan latihan mengonversi lima pelat nama VA ke arus. Kedalaman: lima latihan konversi VA ke arus dengan satu pembacaan pelat nama penuh. Notasi: S dalam VA dan kVA; arus hasil dalam ampere efektif; tegangan nominal dinyatakan per perangkat. Asumsi dan batas: arus dari S/V mengandaikan satu fasa; rumus tiga fasa berbeda dan milik Buku 10 Bab 5. Kesalahan umum: memilih penghantar dari watt beban padahal yang memanaskan penghantar adalah arus yaitu S. Keterkaitan: menyambung satuan Bab 3 subbab B dan Bab 4 subbab B; pemilihan penghantar dari arus menjadi praktik Buku 6 dan berkas Instalasi; pelat nama transformator menjadi Buku 9.

</details>

<details>
<summary>C. Hubungan S dengan Kapasitas Penghantar dan Transformator</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa kapasitas infrastruktur dinyatakan dalam S bukan P. Cakupan: alasan bahwa pemanasan penghantar dan inti transformator ditentukan arus dan tegangan yaitu S tanpa memandang komposisi P dan Q-nya, contoh transformator 10 kVA yang dapat melayani 10 kW beban berfaktor daya satu tetapi hanya 6 kW beban berfaktor daya 0,6 meski keduanya sama-sama 10 kVA, akibat bahwa faktor daya rendah membuang kapasitas infrastruktur, ilustrasi angka kapasitas terpakai dan terbuang pada dua faktor daya, dan latihan menghitung daya aktif maksimum yang dapat dilayani satu transformator pada tiga faktor daya. Kedalaman: tiga latihan kapasitas dengan satu ilustrasi pembandingan dua faktor daya. Notasi: S kVA sebagai kapasitas tetap; P = S cos φ sebagai bagian terpakai; faktor daya sebagai pengali kapasitas dinyatakan eksplisit. Asumsi dan batas: transformator dianggap ideal untuk ilustrasi; batas panas dan rugi nyata milik Buku 9 dan berkas Transformator. Kesalahan umum: menambah beban aktif pada transformator yang sudah penuh kVA-nya dengan alasan watt-nya masih kurang. Keterkaitan: memakai Bab 5 subbab A dan B; pemborosan kapasitas ini menjadi argumen inti perbaikan faktor daya Buku 6 Bab 1 dan Bab 2.

</details>

<details>
<summary>D. Alasan Perangkat Dinilai dalam VA, Bukan Watt</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan logika penilaian VA pada perangkat yang arusnya menentukan ukuran. Cakupan: senarai perangkat bernilai VA yaitu transformator, UPS, stabilizer, generator kecil, dan kabel melalui ampacity-nya, alasan umum bahwa rugi dan batas panas perangkat bergantung arus sementara P bergantung faktor daya beban yang tidak diketahui pabrikan, contoh UPS 1200 VA yang pada beban berfaktor daya 0,6 hanya dapat memberi 720 watt, praktik ganda penamaan VA dan watt pada UPS modern sebagai informasi dua batas, dan latihan menilai kapasitas tiga perangkat untuk beban tertentu. Kedalaman: tiga latihan penilaian kapasitas dengan penjelasan dua batas pada satu perangkat. Notasi: S VA sebagai batas arus; P watt sebagai batas sekunder bila dinyatakan; faktor daya beban sebagai peubah yang membuat P tak pasti. Asumsi dan batas: penamaan ganda VA dan watt pada perangkat modern disinggung sebagai praktik pasar; angka contoh perlu verifikasi spesifikasi produk tertentu. Kesalahan umum: membeli UPS berdasarkan watt total peralatan tanpa memeriksa VA dan faktor daya beban. Keterkaitan: memakai subbab B dan C; pemilihan UPS dan kapasitas menjadi pertimbangan praktis Buku 6 Bab 9 dan Buku 12.

</details>

<details>
<summary>E. Contoh Perhitungan S dan Pemaknaan Kapasitas dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan kapasitas lengkap satu instalasi kecil dan menafsirkan kelonggarannya. Cakupan: kasus bengkel kecil dengan beban terpasang motor 1,5 kVA faktor daya 0,75, pemanas 1 kVA faktor daya 1, dan penerangan 0,5 kVA faktor daya 0,9; perhitungan S total sebagai jumlah kVA karena dianggap satu fasa dan serempak; perhitungan P dan Q tiap beban lalu totalnya; perhitungan faktor daya gabungan dari P total dibagi S total daya; pemilihan kapasitas sumber dan penghantar dari S dengan kelonggaran 20 persen; dan latihan menghitung kapasitas dua instalasi berbeda komposisi. Kedalaman: satu kasus penuh lima langkah dan dua latihan mandiri. Notasi: S kVA per beban dan total; P kW dan Q kvar per beban; faktor daya gabungan tak bersatuan dua desimal; kelonggaran persen. Asumsi dan batas: penjumlahan S aritmetik mengandaikan keserempakan penuh yang konservatif; penjumlahan daya kompleks yang lebih teliti menjadi Bab 13 subbab C. Kesalahan umum: menjumlahkan P beban lalu membagi dengan tegangan untuk memilih penghantar padahal arusnya ditentukan S. Keterkaitan: memakai Bab 3 sampai Bab 5; penjumlahan teliti menjadi Bab 13 dan kasus kapasitas layanan menjadi Buku 6 Bab 9 subbab E.

</details>

</details>
<details>
<summary><strong>Bab 6: Segitiga Daya dan Sudut Daya</strong></summary>

**Fokus bab:** Menyatukan P, Q, dan S ke dalam satu geometri segitiga daya beserta sudut dayanya.

**Capaian bab:** Pembaca mampu menyusun segitiga daya, membaca hubungan Pythagoras, dan menentukan besaran daya dari dua data yang diketahui.

**Batas bab:** Segitiga daya sinusoidal satu beban atau gabungan yang sudah dijumlahkan benar; penjumlahan daya lintas beban milik Bab 13.

<details>
<summary>A. Menyusun Segitiga Daya dari P, Q, dan S</summary>

**Brief:** Tujuan: pembaca dapat menyusun segitiga daya dari tiga besaran hasil perhitungan. Cakupan: konstruksi segitiga dengan sisi mendatar P, sisi tegak Q bertanda, dan sisi miring S, prosedur gambar tiga langkah menentukan skala lalu menempatkan P dan Q lalu menutup dengan S, contoh menyusun segitiga motor P = 528 watt dan Q = 704 var sehingga S = 880 VA, kemiripan bentuk dengan segitiga impedansi Buku 3 Bab 5 subbab E yang skalanya berbeda yaitu ohm melawan VA, dan latihan menggambar segitiga tiga beban berbeda data. Kedalaman: tiga latihan gambar berskala dengan pembacaan S dari gambar sebagai verifikasi. Notasi: P watt mendatar, Q var tegak bertanda, S VA miring; skala dinyatakan watt per sentimeter; sudut φ di antara P dan S. Asumsi dan batas: segitiga hanya sahih untuk P, Q, S satu beban atau gabungan yang dijumlahkan secara daya kompleks; menggambar segitiga dari jumlah aritmetik S per cabang tidak sah dan menjadi peringatan Bab 13. Kesalahan umum: menggambar Q tanpa tanda sehingga segitiga kapasitif dan induktif tak terbedakan. Keterkaitan: memakai Bab 3 sampai Bab 5; sudutnya menjadi faktor daya Bab 7 dan kembarannya segitiga impedansi Buku 3 Bab 5.

</details>

<details>
<summary>B. Sudut Daya φ sebagai Sudut antara P dan S</summary>

**Brief:** Tujuan: pembaca dapat membaca dan menghitung sudut daya serta menghubungkannya dengan sudut impedansi. Cakupan: definisi φ sebagai sudut antara sisi P dan sisi S dengan cos φ = P/S dan tan φ = Q/P, kesamaan numerik φ daya dengan φ impedansi beban yang sama karena keduanya berasal dari selisih fasa tegangan-arus yang sama, contoh menghitung φ motor dari P dan Q yaitu arctan(704/528) = 53,13 derajat, penegasan tanda φ mengikuti tanda Q, dan latihan menghitung φ empat beban dari pasangan P dan Q. Kedalaman: empat latihan perhitungan sudut dengan tanda. Notasi: φ derajat; cos φ dan tan φ dari sisi segitiga; kesamaan φ daya dan φ impedansi dinyatakan eksplisit sekali sebagai penjembatan dua buku. Asumsi dan batas: kesamaan sudut berlaku untuk beban yang sama pada frekuensi kerja; untuk gabungan beban sudut hasil adalah sudut ekivalen dari jumlah daya kompleks. Kesalahan umum: menghitung cos φ dari P/S lalu melaporkan φ tanpa tanda sehingga sifat beban hilang. Keterkaitan: menyambung sudut impedansi Buku 3 Bab 5 subbab D; φ ini menjadi faktor daya Bab 7 dan sudut pada daya kompleks Bab 11.

</details>

<details>
<summary>C. Hubungan Pythagoras antara P, Q, dan S</summary>

**Brief:** Tujuan: pembaca dapat memakai hubungan S² = P² + Q² untuk menemukan besaran ketiga dari dua data. Cakupan: pernyataan hubungan Pythagoras segitiga daya, tiga susunan pemakaiannya yaitu mencari S dari P dan Q, mencari Q dari S dan P, dan mencari P dari S dan Q, contoh mencari Q transformator 10 kVA yang melayani P = 8 kW sehingga Q = 6 kvar, catatan bahwa susunan kedua inilah yang menjadi alat ukur kapasitas sisa infrastruktur, dan latihan menyelesaikan enam kasus tiga data dua dicari satu. Kedalaman: enam latihan dengan variasi besaran yang dicari. Notasi: P watt atau kW, Q var atau kvar, S VA atau kVA dengan satuan konsisten per kasus; akar kuadrat ditulis √ polos. Asumsi dan batas: hubungan berlaku sinusoidal; pada beban nonsinusoidal muncul suku daya distorsi sehingga S² = P² + Q² + D² yang menjadi milik Buku 11 Bab 5. Kesalahan umum: memakai Pythagoras pada P dan Q dua beban berbeda yang belum dijumlahkan benar. Keterkaitan: memakai Bab 3 sampai Bab 5; versi nonsinusoidalnya Buku 11 Bab 5 dan pemakaian kapasitas sisa menjadi Buku 6 Bab 2.

</details>

<details>
<summary>D. Menggambar Segitiga Daya untuk Beban Induktif dan Kapasitif</summary>

**Brief:** Tujuan: pembaca dapat menggambar kedua orientasi segitiga daya dan menafsirkan perbedaannya. Cakupan: segitiga induktif dengan Q ke atas dan φ positif sebagai kasus beban motor dan transformator, segitiga kapasitif dengan Q ke bawah dan φ negatif sebagai kasus bank kapasitor dan kabel panjang, penggambaran kedua segitika berdampingan dari data S sama untuk memperlihatkan cermin, tafsiran bahwa penjumlahan beban induktif dan kapasitif terjadi pada Q yang saling mengurangi, dan latihan menggambar tiga pasang segitiga dari data campuran. Kedalaman: tiga latihan gambar pasangan dengan satu tafsiran pengurangan Q. Notasi: arah Q atas positif bawah negatif; φ derajat bertanda; skala sama untuk kedua segitiga dalam satu gambar pasangan. Asumsi dan batas: penggambaran mengandaikan beban sudah dinyatakan P dan Q-nya; kasus campuran banyak beban dijumlahkan lebih dahulu di Bab 13. Kesalahan umum: menggambar segitiga kapasitif dengan Q ke atas karena terbiasa pola induktif. Keterkaitan: memakai tanda Q Bab 4 subbab C; pengurangan Q inilah prinsip koreksi faktor daya Buku 6 Bab 4 dan kompensasi Buku 6 Bab 8.

</details>

<details>
<summary>E. Contoh Menentukan Besaran Daya dari Segitiga dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan kasus penentuan besaran daya lengkap melalui segitiga dari data lapangan yang tidak lengkap. Cakupan: kasus beban terukur 220 volt dan 6 ampere dengan P terukur 1000 watt dari wattmeter; perhitungan S = 1320 VA; perhitungan cos φ = 1000/1320 sekitar 0,758; perhitungan φ sekitar 40,7 derajat; perhitungan Q dari Pythagoras sekitar 862 var positif; penggambaran segitiga hasil; penyimpulan beban bersifat induktif; dan latihan menentukan besaran daya tiga set data ukur berbeda. Kedalaman: satu kasus penuh enam langkah dengan gambar dan tiga latihan mandiri. Notasi: data ukur dinyatakan efektif; P watt dari alat, S VA dan Q var hasil hitung; cos φ tiga desimal dan φ satu desimal derajat. Asumsi dan batas: data ukur dianggap sinusoidal dan alat dianggap ideal; ketidakpastian pengukuran nyata menjadi Buku 12 dan berkas Pengukuran Listrik. Kesalahan umum: menghitung Q = VI sin φ dengan φ dari cos φ tanpa memeriksa kuadran sehingga tanda Q bisa salah pada beban kapasitif. Keterkaitan: memakai Bab 6 subbab B dan C serta Bab 7 subbab E; kasus data ukur ini menjadi pola identifikasi beban pada Buku 6 Bab 3 dan Buku 12 Bab 6.

</details>

</details>

<details>
<summary><strong>Bab 7: Faktor Daya dan Istilah Tertinggal serta Mendahului</strong></summary>

**Fokus bab:** Membakukan faktor daya beserta istilah sifatnya dan keterampilan menghitungnya dari berbagai data.

**Capaian bab:** Pembaca mampu mendefinisikan cos φ, menetapkan istilah tertinggal atau mendahului, dan menghitung faktor daya dari data Z, P-S, maupun ukur.

**Batas bab:** Definisi dan perhitungan faktor daya sinusoidal; metode perbaikannya milik Buku 6 seluruhnya.

<details>
<summary>A. Definisi Faktor Daya sebagai Kosinus Sudut Daya</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan faktor daya dan menjelaskan maknanya sebagai rasio pemanfaatan kapasitas. Cakupan: definisi cos φ = P/S sebagai rasio daya aktif terhadap daya semu, tafsiran sebagai ukuran seberapa efektif arus yang mengalir diubah menjadi kerja, rentang nilai 0 sampai 1 dengan kasus batas resistif murni dan reaktif murni, penjelasan bahwa faktor daya bukan efisiensi perangkat meskipun sering tertukar dalam percakapan, contoh menghitung faktor daya tiga beban dari pasangan P dan S, dan latihan menghitung faktor daya empat kasus. Kedalaman: empat latihan perhitungan dengan satu pembedaan tegas faktor daya melawan efisiensi. Notasi: cos φ tak bersatuan dua atau tiga desimal; P watt dan S VA konsisten satuan; istilah faktor daya dipakai penuh pada kemunculan pertama lalu boleh disingkat. Asumsi dan batas: definisi sinusoidal; pada beban terdistorsi faktor daya total memuat faktor distorsi yang menjadi Buku 11 Bab 7. Kesalahan umum: menyamakan faktor daya 0,8 dengan efisiensi 80 persen padahal efisiensi membandingkan keluaran dan masukan daya aktif. Keterkaitan: memakai Bab 2 subbab C dan Bab 6; versi terdistorsinya Buku 11 Bab 7 dan perbaikannya Buku 6.

</details>

<details>
<summary>B. Faktor Daya Tertinggal untuk Beban Induktif</summary>

**Brief:** Tujuan: pembaca dapat menetapkan istilah tertinggal dan mengenali penyebabnya pada beban induktif. Cakupan: definisi tertinggal atau lagging sebagai keadaan arus tertinggal dari tegangan yaitu φ positif dan Q positif, daftar beban penyebab yang lazim yaitu motor induksi, transformator, ballast lampu, dan kumparan kontaktor, contoh membaca pelat nama motor cos φ 0,85 tertinggal lalu menghitung P dan Q pada S tertentu, penjelasan mengapa istilah ini penting pada laporan dan pelat nama karena menentukan arah koreksi nanti, dan latihan mengidentifikasi lima beban tertinggal beserta faktor dayanya. Kedalaman: lima latihan identifikasi dengan satu perhitungan pelat nama penuh. Notasi: istilah tertinggal dipakai konsisten dan kata lagging disebut sekali sebagai padanan pelat nama; cos φ dua desimal; Q var positif. Asumsi dan batas: identifikasi dari pelat nama mengandaikan beban bekerja pada kondisi ternama; motor ringan terbebani sebagian memiliki faktor daya lebih rendah yang menjadi catatan Buku 6 Bab 3. Kesalahan umum: melaporkan faktor daya tanpa sifatnya sehingga perancang koreksi tidak tahu jenis kompensasi yang dibutuhkan. Keterkaitan: memakai Bab 4 subbab C dan Bab 6 subbab D; koreksi beban tertinggal menjadi isi utama Buku 6 Bab 4 dan Bab 5.

</details>

<details>
<summary>C. Faktor Daya Mendahului untuk Beban Kapasitif</summary>

**Brief:** Tujuan: pembaca dapat menetapkan istilah mendahului dan mengenali situasinya pada beban kapasitif. Cakupan: definisi mendahului atau leading sebagai keadaan arus mendahului tegangan yaitu φ negatif dan Q negatif, daftar penyebab yaitu bank kapasitor, kabel panjang tanpa beban, kapasitor internal lampu, dan beban yang terkoreksi berlebih, contoh membaca data kapasitor koreksi sebagai penyumbang faktor daya mendahului pada jaringan, penjelasan situasi koreksi berlebih sebagai kondisi yang justru merugikan dan menjadi topik reaktor Buku 11, dan latihan mengidentifikasi empat situasi mendahului. Kedalaman: empat latihan identifikasi dengan satu pembahasan koreksi berlebih. Notasi: istilah mendahului konsisten dan leading disebut sekali sebagai padanan; cos φ dilaporkan positif karena kosinus fungsi genap sehingga sifat wajib dinyatakan terpisah dengan kata tertinggal atau mendahului. Asumsi dan batas: cos φ saja tidak membedakan sifat sehingga pelaporan wajib berpasangan dengan istilah sifatnya; ini penegasan yang sering dilupakan. Kesalahan umum: melaporkan cos φ = 0,9 tanpa sifat pada beban yang ternyata terkoreksi berlebih. Keterkaitan: memakai Bab 4 subbab C; koreksi berlebih dan penanganannya dengan reaktor menjadi Buku 6 Bab 12 dan Buku 11 Bab 13.

</details>

<details>
<summary>D. Faktor Daya Satu untuk Beban Resistif Murni</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan kondisi faktor daya satu dan makna praktisnya. Cakupan: definisi cos φ = 1 saat φ = 0 dengan Q = 0 dan S = P, contoh beban yang mendekatinya yaitu pemanas, setrika, dan lampu pijar, penjelasan bahwa faktor daya satu adalah sasaran koreksi karena arus saluran minimum untuk P tertentu, contoh perhitungan arus pemanas 1000 watt pada 220 volt yaitu 4,55 ampere seluruhnya arus berguna, catatan bahwa sasaran praktik industri sering 0,95 sampai 0,99 bukan tepat satu untuk menghindari resonansi dengan kapasitor koreksi yang rinciannya Buku 6, dan latihan menghitung arus tiga beban faktor daya satu. Kedalaman: tiga latihan arus dengan satu catatan sasaran praktis. Notasi: cos φ = 1; Q = 0 var dinyatakan eksplisit; arus ampere efektif; sasaran 0,95 sampai 0,99 disebut sebagai praktik yang perlu verifikasi ketentuan setempat. Asumsi dan batas: beban resistif murni ideal; pemanas nyata memiliki induktansi kecil yang biasanya diabaikan. Kesalahan umum: mengejar faktor daya tepat satu dengan kapasitor besar tanpa menyadari risiko resonansi dengan induktansi jaringan. Keterkaitan: memakai Bab 2 subbab D; sasaran koreksi dan risiko resonansi menjadi Buku 6 Bab 4 dan Buku 11 Bab 13 subbab B.

</details>

<details>
<summary>E. Menghitung Faktor Daya dari Data Tegangan, Arus, dan Daya</summary>

**Brief:** Tujuan: pembaca dapat menghitung faktor daya dari tiga jenis data lapangan yang lazim. Cakupan: jalur dari impedansi yaitu cos φ = R/|Z|, jalur dari daya yaitu cos φ = P/S atau P/(VI), jalur dari sudut ukur langsung antara v dan i bila alat memberikannya, contoh menghitung faktor daya satu beban melalui ketiga jalur dengan hasil wajib sama, aturan pelaporan berpasangan nilai dan sifat tertinggal atau mendahului, dan latihan menghitung faktor daya lima beban berbeda jenis data. Kedalaman: lima latihan lintas jalur dengan pelaporan berpasangan. Notasi: R dan |Z| ohm; P watt; V volt dan I ampere; cos φ tiga desimal; sifat dinyatakan kata. Asumsi dan batas: ketiga jalur setara untuk sinusoidal; bila hasil berbeda, data tidak konsisten dan wajib ditelusuri sebelum dipakai. Kesalahan umum: mengambil cos φ dari R/|Z| rangkaian yang bukan beban yang dimaksud misalnya dari impedansi saluran. Keterkaitan: merangkum Bab 6 dan Bab 7; keterampilan tiga jalur ini menjadi alat diagnosis Buku 6 Bab 3 dan pengukuran faktor daya Buku 12 Bab 6.

</details>

</details>

<details>
<summary><strong>Bab 8: Daya pada Resistor: Seluruhnya Menjadi Kalor</strong></summary>

**Fokus bab:** Memantapkan perhitungan daya resistor dalam nilai efektif beserta bentuk gelombang dayanya.

**Capaian bab:** Pembaca mampu menghitung P resistor dari tiga rumus setara, menjelaskan Q nol, dan membaca bentuk gelombang dayanya.

**Batas bab:** Resistor ideal; model resistor nyata dan peringkat daya milik Buku 3 Bab 14 dan lembar data pabrikan.

<details>
<summary>A. Perhitungan P = I²R dan P = V²/R dalam Nilai Efektif</summary>

**Brief:** Tujuan: pembaca dapat menghitung daya resistor dengan ketiga rumus setara secara benar dalam nilai efektif. Cakupan: ketiga rumus P = VI = I²R = V²/R dengan syarat V dan I adalah besaran efektif dan V adalah tegangan jatuh pada R itu sendiri, contoh menghitung daya pemanas 48,4 ohm pada 220 volt melalui tiga jalur dengan hasil sama 1000 watt, peringatan bahwa pada beban berimpedansi rumus V²/|Z| salah karena yang bekerja hanya R, pemilihan rumus sesuai data tersedia sebagai aturan cepat, dan latihan menghitung P empat resistor berbeda data. Kedalaman: satu contoh tiga jalur dan empat latihan mandiri. Notasi: R ohm; V volt dan I ampere efektif; P watt; kondisi V jatuh pada R dinyatakan per kasus. Asumsi dan batas: resistor linier; R pemanas nyata naik dengan suhu sehingga daya hitung nominal berbeda dari keadaan panas dan dingin yang dirujuk Buku 3 Bab 14. Kesalahan umum: memakai V sumber penuh pada rumus V²/R padahal R hanya bagian dari impedansi seri. Keterkaitan: memakai Bab 3 dan nilai efektif Buku 1 Bab 9; perbandingan dengan beban reaktif menjadi Bab 9 dan Bab 10.

</details>

<details>
<summary>B. Daya Reaktif Resistor yang Selalu Bernilai Nol</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa Q resistor selalu nol dari dua sudut pandang. Cakupan: penjelasan dari sudut fasa yaitu v dan i resistor sefasa sehingga φ = 0 dan sin φ = 0, penjelasan dari sudut energi yaitu resistor tidak menyimpan energi dalam medan sehingga tidak ada yang dapat dikembalikan, konfirmasi dari bentuk p(t) resistor yang seluruhnya positif dari Buku 1 Bab 13, penulisan pasangan P = I²R dan Q = 0 sebagai laporan lengkap daya resistor, dan latihan menyatakan P dan Q empat resistor. Kedalaman: empat latihan pasangan P dan Q dengan penjelasan dua sudut pandang satu paragraf. Notasi: Q = 0 var ditulis eksplisit bukan dihilangkan agar laporan lengkap; φ = 0 derajat. Asumsi dan batas: resistor ideal; resistor nyata berfrekuensi tinggi memiliki reaktansi parasitik kecil yang menjadi Buku 3 Bab 14 subbab C. Kesalahan umum: tidak melaporkan Q nol sehingga pembaca mengira Q belum dihitung. Keterkaitan: memakai Bab 4 subbab C dan Buku 1 Bab 13; kontrasnya Q bukan nol pada Bab 9 dan Bab 10.

</details>

<details>
<summary>C. Bentuk Gelombang Daya Resistor dan Nilai Rata-Ratanya</summary>

**Brief:** Tujuan: pembaca dapat mensketsa bentuk gelombang daya resistor dan menghubungkan geometrinya dengan P. Cakupan: ciri p_R(t) = 2P cos²(ωt) atau bentuk setara P(1 + cos 2ωt) yang beralas nol dan berpuncak 2P, frekuensi denyut 2ω sesuai Bab 1 subbab C, hubungan nilai rata-rata sama dengan P dan nilai puncak sama dengan 2P, sketsa satu periode denyut dengan patokan puncak dan rata-rata, dan latihan mensketsa p_R(t) tiga resistor berbeda daya. Kedalaman: tiga latihan sketsa berskala patokan. Notasi: P watt sebagai tinggi rata-rata; puncak 2P; sumbu waktu milisekon; sumbu daya watt. Asumsi dan batas: sketsa memakai patokan bukan plot titik; plot presisi menjadi latihan Buku 12. Kesalahan umum: menggambar puncak pada P bukan 2P sehingga energi per periode tergambarkan setengahnya. Keterkaitan: memakai Buku 1 Bab 13 subbab B dan Bab 1 subbab C buku ini; perbandingan puncak dan rata-rata menjadi subbab D.

</details>

<details>
<summary>D. Perbandingan Perhitungan Puncak dan Puncak ke Puncak Daya</summary>

**Brief:** Tujuan: pembaca dapat membedakan nilai puncak, puncak ke puncak, dan rata-rata pada gelombang daya serta memilih yang relevan. Cakupan: perhitungan puncak p_R yaitu 2P dan puncak ke puncaknya juga 2P karena gelombang tidak menembus negatif, perbandingan dengan p(t) beban reaktif murni yang berpuncak ke puncak 2Q karena simetris positif negatif, penjelasan bahwa spesifikasi komponen seperti peringkat resistor memakai daya rata-rata bukan puncak, contoh numerik resistor 1000 watt dengan puncak sesaat 2000 watt yang tidak merusak karena inersia termal, dan latihan menentukan puncak dan rata-rata tiga gelombang daya. Kedalaman: tiga latihan dengan satu penjelasan inersia termal singkat. Notasi: p puncak dan p rata-rata dalam watt; inersia termal disebut kualitatif tanpa konstanta waktu; periode denyut 10 milisekon pada 50 Hz. Asumsi dan batas: inersia termal membuat suhu mengikuti daya rata-rata selama periode denyut jauh lebih pendek daripada konstanta waktu panas; untuk pensakelaran cepat milik berkas Elektronika Daya. Kesalahan umum: memilih resistor berperingkat 2000 watt karena melihat puncak sesaat sehingga biaya berlebih. Keterkaitan: memakai subbab C dan Bab 1 subbab F; peringkat daya komponen menjadi pertimbangan Buku 3 Bab 14 subbab D dan pemilihan komponen Buku 6.

</details>

<details>
<summary>E. Contoh Perhitungan Daya Resistor dengan Angka Nyata dan Satuan</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan daya resistor lengkap sebagai latihan baku bersatuan tertib. Cakupan: kasus elemen pemanas 220 volt 1000 watt yang resistansi kerjanya dihitung 48,4 ohm; arus efektif 4,55 ampere; daya sesaat puncak 2000 watt; energi pemakaian 3 jam menjadi 3 kWh; biaya dengan tarif contoh rupiah per kWh yang perlu verifikasi tarif berlaku; pemilihan peringkat resistor dengan kelonggaran dan catatan bahwa pemanas nyata peringkatnya tepat 1000 watt karena dirancang demikian; dan latihan menghitung tiga elemen pemanas berbeda daya. Kedalaman: satu kasus penuh enam langkah dan tiga latihan mandiri. Notasi: seluruh besaran efektif; energi kWh; biaya rupiah sebagai angka contoh; kelonggaran peringkat dinyatakan persen. Asumsi dan batas: tarif contoh bukan data komersial; struktur tarif nyata di luar cakupan seri sesuai batas buku. Kesalahan umum: menghitung energi dengan arus kali tegangan kali jam tanpa menyadari hasilnya VA-jam bukan Wh bila beban bukan resistif. Keterkaitan: merangkum Bab 8; perhitungan energi dan biaya polanya menjadi studi kasus Bab 15 subbab C.

</details>

</details>

<details>
<summary><strong>Bab 9: Daya pada Induktor: Penyimpanan dan Pengembalian Energi</strong></summary>

**Fokus bab:** Memantapkan daya reaktif induktor dan siklus energi medan magnetnya.

**Capaian bab:** Pembaca mampu menjelaskan P nol pada induktor ideal, menghitung Q = I²X_L, dan menghitung energi tersimpan maksimum.

**Batas bab:** Induktor ideal; DCR kumparan nyata milik Buku 3 Bab 14; energi pada sistem berkopling milik Buku 9.

<details>
<summary>A. Daya Aktif Induktor Ideal yang Bernilai Nol</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan P = 0 pada induktor ideal dari tiga sudut pandang yang saling mengukuhkan. Cakupan: penjelasan dari sudut fasa yaitu tegangan mendahului arus 90 derajat sehingga cos φ = 0, penjelasan dari sudut energi yaitu energi yang disimpan separuh periode dikembalikan seluruhnya pada separuh berikutnya, penjelasan dari sudut impedansi yaitu Z_L murni imajiner sehingga tidak ada bagian resistif penyerap daya, konfirmasi dari p_L(t) yang simetris positif negatif pada Buku 1 Bab 14, dan latihan menyatakan P dan Q tiga induktor. Kedalaman: tiga latihan dengan penjelasan tiga sudut pandang satu paragraf. Notasi: P = 0 watt ditulis eksplisit; φ = 90 derajat; Z_L = jX_L ohm murni imajiner. Asumsi dan batas: induktor ideal; kumparan nyata dengan DCR menyerap P = I²R_DCR yang dihitung terpisah sesuai Buku 3 Bab 14 subbab A. Kesalahan umum: menghitung rugi kumparan nyata sebagai nol karena mengingat P induktor nol. Keterkaitan: memakai Buku 1 Bab 14 dan Buku 3 Bab 3; versi kapasitornya Bab 10 dan gabungan R-L nyata menjadi latihan Bab 13.

</details>

<details>
<summary>B. Daya Reaktif Induktor Q = I²X_L</summary>

**Brief:** Tujuan: pembaca dapat menghitung Q induktor dari dua rumus setara dan menetapkan tandanya. Cakupan: rumus Q_L = VI = I²X_L = V²/X_L dengan V tegangan jatuh pada induktor, tanda positif sesuai konvensi Bab 4 subbab C karena X_L positif, contoh menghitung Q ballast 0,1 H berarus 2 ampere pada 50 Hz yaitu 4 × 31,4 sekitar 126 var, hubungan Q_L dengan amplitudo pertukaran energi subbab D, dan latihan menghitung Q empat induktor berbeda data. Kedalaman: satu contoh penuh dan empat latihan mandiri. Notasi: X_L = ωL ohm positif; I ampere efektif; Q var positif; V volt jatuh pada L. Asumsi dan batas: rumus sinusoidal tunak; pada arus terdistorsi Q per harmonisa dihitung terpisah milik Buku 11. Kesalahan umum: memakai V sumber penuh padahal induktor hanya bagian dari impedansi seri. Keterkaitan: memakai Bab 4 dan impedansi Buku 3 Bab 3; pasangan Q_C negatifnya Bab 10 subbab B dan kompensasi keduanya Buku 6.

</details>

<details>
<summary>C. Siklus Penyimpanan dan Pengembalian Energi Medan Magnet</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan siklus energi induktor per periode denyut daya. Cakupan: urutan empat tahap yaitu arus naik energi medan terbangun menyerap daya positif, arus puncak energi maksimum dan daya sesaat nol, arus turun energi dikembalikan dengan daya negatif, dan arus nol energi kosong, frekuensi siklus 2f = 100 Hz sehingga siklus terjadi seratus kali per sekon, penghubungan tahap dengan bentuk p_L(t) simetris Buku 1 Bab 14, penjelasan bahwa pengembalian penuh inilah sebab P nol, dan latihan mengurutkan tahap untuk tiga titik waktu terpilih. Kedalaman: tiga latihan pengurutan tahap dengan pembacaan tanda p(t). Notasi: energi medan W = ½Li² joule dengan i arus sesaat; tahap dinomori 1 sampai 4; waktu dalam milisekon pada 50 Hz. Asumsi dan batas: siklus mengandaikan induktor ideal tanpa rugi; inti nyata memiliki rugi histeresis yang membuat pengembalian tidak penuh dan itu milik berkas Transformator dan Mesin Listrik. Kesalahan umum: mengira energi medan hilang saat arus nol padahal tepat saat itu seluruhnya sudah kembali ke sumber. Keterkaitan: memakai Buku 1 Bab 14 subbab E; kuantifikasi energi maksimumnya subbab D dan analogi kapasitornya Bab 10 subbab C.

</details>

<details>
<summary>D. Energi Maksimum yang Tersimpan dalam Satu Periode</summary>

**Brief:** Tujuan: pembaca dapat menghitung energi puncak yang dipertukarkan induktor dan menghubungkannya dengan Q. Cakupan: rumus W_maks = ½L I_puncak² = ½L(√2 I)² = L I² dengan I efektif, contoh menghitung W_maks ballast subbab B yaitu 0,1 × 4 = 0,4 joule, hubungan Q = ω W_maks sebagai tafsiran daya reaktif sebagai frekuensi kali energi puncak yang dinyatakan tanpa penurunan formal, contoh memeriksa hubungan pada ballast yaitu 100π × 0,4 sekitar 126 var cocok, dan latihan menghitung W_maks dan memeriksa hubungan Q tiga induktor. Kedalaman: tiga latihan dengan pemeriksaan hubungan Q = ωW_maks tiap kasus. Notasi: W joule; I efektif ampere dengan konversi puncak eksplisit; ω rad/s; Q var. Asumsi dan batas: hubungan Q = ωW_maks berlaku untuk elemen reaktif murni sinusoidal; penurunannya dari integral milik berkas Analisis Rangkaian Listrik atau fisika medan. Kesalahan umum: memakai arus efektif pada ½Li² tanpa kuadrat faktor √2 sehingga W_maks kurang dua kali. Keterkaitan: memakai Bab 9 subbab B dan C; energi kapasitor pasangannya Bab 10 subbab D dan energi kopling dua kumparan Buku 9 Bab 3.

</details>

<details>
<summary>E. Contoh Perhitungan Daya Induktor dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan daya induktor lengkap termasuk versi kumparan nyata. Cakupan: kasus ballast lampu 0,1 H dengan DCR 10 ohm pada 220 volt 50 Hz seri dengan lampu yang dimodelkan resistif 200 ohm; perhitungan Z total 210 + j31,4 ohm; arus efektif sekitar 1,03 ampere; daya aktif pada DCR sekitar 10,6 watt dan pada lampu sekitar 212 watt; daya reaktif induktor sekitar 33 var; faktor daya total; dan perbandingan dengan kasus induktor ideal tanpa DCR untuk menegaskan peran model nyata. Kedalaman: satu kasus penuh tujuh langkah dengan dua versi model. Notasi: impedansi ohm kartesius; arus ampere; P watt per elemen; Q var; cos φ tiga desimal tertinggal. Asumsi dan batas: DCR dimasukkan sesuai Buku 3 Bab 14 subbab A; lampu dimodelkan resistif murni sebagai penyederhanaan. Kesalahan umum: menghitung Q dari arus dan X_L lalu melapor itu rugi padahal rugi hanya P pada DCR. Keterkaitan: merangkum Bab 9; model nyata dari Buku 3 Bab 14; gabungan beban begini dijumlahkan dayanya pada Bab 13.

</details>

</details>

<details>
<summary><strong>Bab 10: Daya pada Kapasitor: Penyimpanan dan Pengembalian Energi</strong></summary>

**Fokus bab:** Memantapkan daya reaktif kapasitor bertanda negatif dan perannya sebagai sumber reaktif lokal.

**Capaian bab:** Pembaca mampu menjelaskan P nol pada kapasitor ideal, menghitung Q_C negatif, dan menafsirkan peran kompensasi lokalnya.

**Batas bab:** Kapasitor ideal; ESR dan batas arus ripple milik Buku 3 Bab 14; aplikasi bank kapasitor milik Buku 6.

<details>
<summary>A. Daya Aktif Kapasitor Ideal yang Bernilai Nol</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan P = 0 pada kapasitor ideal dengan pola penjelasan cermin induktor. Cakupan: penjelasan dari sudut fasa yaitu arus mendahului tegangan 90 derajat sehingga cos φ = 0, penjelasan dari sudut energi yaitu energi medan listrik dikembalikan penuh tiap setengah periode, penjelasan dari sudut impedansi yaitu Z_C murni imajiner negatif, konfirmasi dari p_C(t) simetris pada Buku 1 Bab 14 subbab C, catatan kapasitor nyata dengan ESR menyerap P kecil yang menjadi panas dan umur, dan latihan menyatakan P dan Q tiga kapasitor. Kedalaman: tiga latihan dengan penjelasan cermin satu paragraf. Notasi: P = 0 watt eksplisit; φ = −90 derajat; Z_C = −jX_C ohm dengan X_C besar positif dalam notasi |X_C| bila perlu dibedakan dari tanda konvensi. Asumsi dan batas: kapasitor ideal tanpa bocor; arus bocor nyata membuat P kecil tak nol yang menjadi lembar data pabrikan. Kesalahan umum: mengira kapasitor tidak pernah panas padahal ESR dan ripple membuatnya panas pada aplikasi daya. Keterkaitan: cermin Bab 9 subbab A dan memakai Buku 1 Bab 14; versi nyata dengan ESR menjadi Buku 3 Bab 14 subbab B dan snubber Buku 6 Bab 12.

</details>

<details>
<summary>B. Daya Reaktif Kapasitor Q = −I²/(ωC)</summary>

**Brief:** Tujuan: pembaca dapat menghitung Q kapasitor dengan tanda negatif yang benar dari beberapa rumus setara. Cakupan: rumus Q_C = −V I = −I²/(ωC) = −V²ωC dengan V tegangan jatuh pada kapasitor, tanda negatif sesuai konvensi Bab 4 subbab C karena X_C negatif, contoh menghitung Q kapasitor 50 µF pada 220 volt 50 Hz yaitu sekitar −152 var, penegasan penulisan Q_C = I²X_C dengan X_C bertanda sebagai bentuk paling aman yang otomatis benar, dan latihan menghitung Q empat kapasitor berbeda data. Kedalaman: satu contoh penuh dan empat latihan mandiri. Notasi: X_C = −1/(ωC) ohm negatif; C farad hasil konversi mikrofarad eksplisit; Q var negatif; bentuk I²X_C dinyatakan sebagai bentuk baku. Asumsi dan batas: sinusoidal tunak; pada tegangan terdistorsi kontribusi harmonisa ke Q kapasitor naik kuadratik terhadap orde dan menjadi Buku 11 Bab 9. Kesalahan umum: melaporkan |Q_C| positif lalu menjumlahkannya dengan Q_L sehingga kompensasi hilang. Keterkaitan: memakai Bab 4 dan Buku 3 Bab 4; pasangan Q_L Bab 9 subbab B; penjumlahan bertanda menjadi Bab 13 dan koreksi Buku 6 Bab 5.

</details>

<details>
<summary>C. Siklus Penyimpanan dan Pengembalian Energi Medan Listrik</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan siklus energi kapasitor per periode denyut sebagai cermin siklus induktor. Cakupan: urutan empat tahap yaitu tegangan naik medan listrik terbangun dengan arus pengisian dan daya positif, tegangan puncak energi maksimum dan arus nol, tegangan turun energi dikembalikan dengan arus berbalik dan daya negatif, tegangan nol energi kosong, frekuensi siklus 100 Hz, perbandingan fasa siklus kapasitor terhadap induktor yang saling berlawanan seperempat periode sehingga keduanya dapat saling menanggung bila digabung, dan latihan mengurutkan tahap tiga titik waktu. Kedalaman: tiga latihan pengurutan dengan satu pembahasan saling menanggung L dan C. Notasi: energi medan W = ½Cv² joule dengan v tegangan sesaat; tahap dinomori; pergeseran seperempat periode dinyatakan 90 derajat atau 5 milisekon pada 50 Hz. Asumsi dan batas: kapasitor ideal; pembahasan gabungan L-C di sini kualitatif dan kuantitatifnya menjadi resonansi Buku 7. Kesalahan umum: menyatakan arus nol saat tegangan nol padahal saat itu arus justru maksimum. Keterkaitan: cermin Bab 9 subbab C; saling menanggung L-C menjadi dasar resonansi Buku 7 Bab 2 dan kompensasi reaktif Buku 6.

</details>

<details>
<summary>D. Peran Kapasitor sebagai Sumber Daya Reaktif Lokal</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa kapasitor disebut menyuplai daya reaktif meskipun ia beban pasif. Cakupan: tafsiran Q_C negatif sebagai penyuntikan reaktif ke jaringan yaitu jaringan tidak perlu mengirim energi medan bolak-balik ke lokasi kapasitor, gambaran arus reaktif yang bersirkulasi lokal antara kapasitor dan induktor terdekat alih-alih bolak-balik jauh ke pembangkit, analogi tangki air lokal untuk menggambarkan penyimpanan setempat, contoh kualitatif motor dan kapasitor berdampingan yang saling menanggung Q, dan latihan menafsirkan tiga konfigurasi penempatan kapasitor. Kedalaman: tiga latihan tafsiran konfigurasi dengan satu analogi. Notasi: arah Q dinyatakan panah pada sketsa konfigurasi; istilah sumber reaktif lokal didefinisikan pada kemunculan pertama. Asumsi dan batas: gambaran lokal berlaku bila kapasitor dekat beban induktif; penempatan jauh di hulu tetap mengurangi arus saluran tetapi tidak menghilangkan sirkulasi lokal. Kesalahan umum: mengira kapasitor membangkitkan energi padahal ia hanya mempertukarkan energi medan yang sudah ada di sistem. Keterkaitan: memakai Bab 4 subbab D dan Bab 10 subbab C; peran ini menjadi prinsip kerja koreksi faktor daya Buku 6 Bab 4 dan bank kapasitor Buku 6 Bab 5.

</details>

<details>
<summary>E. Contoh Perhitungan Daya Kapasitor dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan daya kapasitor lengkap termasuk pengaruh ESR versi nyata. Cakupan: kasus kapasitor koreksi 50 µF pada 220 volt 50 Hz; perhitungan X_C sekitar −63,7 ohm; arus efektif sekitar 3,45 ampere mendahului; Q_C sekitar −152 var; P nol untuk model ideal; perhitungan ulang dengan ESR 0,5 ohm yang menambah P = I²ESR sekitar 6 watt dan menggeser sudut dari −90 menjadi sekitar −89,5 derajat; penilaian dampak ESR terhadap panas dan umur kapasitor; dan latihan menghitung daya tiga kapasitor berbeda. Kedalaman: satu kasus dua versi model penuh dan tiga latihan mandiri. Notasi: arus ampere mendahului; Q var negatif; P watt dari ESR; ESR ohm; sudut derajat dua model dibandingkan. Asumsi dan batas: ESR contoh 0,5 ohm realistis untuk kapasitor film kecil; nilai produk tertentu perlu verifikasi lembar data; batas arus ripple kontinu menjadi pertimbangan panas yang rinciannya Buku 3 Bab 14 subbab B. Kesalahan umum: mengabaikan 6 watt ESR pada bank kapasitor besar yang total panasnya menjadi signifikan. Keterkaitan: merangkum Bab 10 dan memakai Buku 3 Bab 14; kapasitor ini menjadi unit dasar bank koreksi Buku 6 Bab 5 dan sasaran arus harmonisa Buku 11 Bab 9.

</details>

</details>
<details>
<summary><strong>Bab 11: Daya Kompleks S = V I* dan Perhitungannya</strong></summary>

**Fokus bab:** Membakukan daya kompleks sebagai alat hitung tunggal yang memuat P dan Q sekaligus.

**Capaian bab:** Pembaca mampu menghitung daya kompleks dari fasor tegangan dan konjugat arus maupun dari impedansi, dan membaca bagian real dan imajinernya.

**Batas bab:** Daya kompleks satu pintu sinusoidal; kekekalannya dalam rangkaian milik Bab 12; nonsinusoidal milik Buku 11.

<details>
<summary>A. Definisi Daya Kompleks dengan Fasor Tegangan dan Konjugat Fasor Arus (menyambung Buku 2 Bab 7)</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan daya kompleks dan menurunkan bentuknya dari fasor. Cakupan: definisi S = V I* dengan V fasor tegangan efektif, I* konjugat fasor arus efektif, dan S dalam VA kompleks, penurunan singkat bahwa hasil kalinya menghasilkan VI cos φ + j VI sin φ sesuai identitas konjugat Buku 2 Bab 7, penegasan bahwa S bukan fasor karena tidak mewakili gelombang waktu melainkan pasangan besaran P dan Q, contoh menghitung S motor 220 ∠ 0° V dan 4 ∠ −53,13° A menjadi 880 ∠ 53,13° VA yaitu 528 + j704 VA, dan latihan menghitung S tiga beban. Kedalaman: satu contoh penuh dan tiga latihan mandiri. Notasi: S VA kompleks ditulis P + jQ; konjugat ditandai bintang yang didefinisikan pada kemunculan pertama; sudut S sama dengan φ. Asumsi dan batas: definisi memakai fasor efektif sesuai kesepakatan seri Buku 2 Bab 10; dengan fasor puncak rumusnya memuat faktor setengah yang tidak dipakai seri ini. Kesalahan umum: memakai I tanpa konjugat sehingga sudut S terbalik tandanya dan Q tertukar sifat. Keterkaitan: menyambung konjugat Buku 2 Bab 7 dan Bab 4 subbab C; bagian real dan imajinernya subbab B dan kekekalannya Bab 12.

</details>

<details>
<summary>B. Bagian Real sebagai Daya Aktif dan Bagian Imajiner sebagai Daya Reaktif</summary>

**Brief:** Tujuan: pembaca dapat membaca P dan Q dari daya kompleks dan menyusun laporan daya satu baris. Cakupan: identitas P = Re(S) dalam watt dan Q = Im(S) dalam var dengan tanda Q mengikuti konvensi Bab 4 subbab C, format laporan daya satu baris S = P + jQ sebagai kebiasaan penulisan teknik, contoh membaca P dan Q dari tiga hasil S berbeda termasuk kasus Q negatif, hubungan |S| = √(P² + Q²) sebagai konfirmasi Pythagoras Bab 6, dan latihan melaporkan P, Q, dan |S| dari empat daya kompleks. Kedalaman: empat latihan pelaporan satu baris lengkap. Notasi: Re dan Im sebagai operator bagian real dan imajiner; S VA, P watt, Q var; |S| sebagai modulus dinyatakan VA. Asumsi dan batas: pelaporan satu baris mengandaikan frekuensi kerja diketahui karena Z tersirat padanya; frekuensi dicatat di kepala laporan. Kesalahan umum: melaporkan Q tanpa tanda dari S yang bagian imajinernya negatif. Keterkaitan: memakai Bab 3, Bab 4, dan Bab 6; format satu baris ini menjadi bahasa kerja kekekalan Bab 12 dan beban gabungan Bab 13.

</details>

<details>
<summary>C. Pentingnya Memilih Konjugat Arus yang Benar dalam Rumus S</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan alasan konjugat dalam rumus S dan mendeteksi kesalahan tanda Q karenanya. Cakupan: penjelasan bahwa konjugat membuat sudut hasil kali sama dengan selisih fasa tegangan dikurangi arus yaitu φ yang menjadi argumen cos φ dan sin φ, demonstrasi numerik menghitung S dengan dan tanpa konjugat untuk motor Bab 11 subbab A lalu membandingkan Q hasilnya yaitu +704 var melawan −704 var, aturan periksa cepat yaitu Q positif wajib berpasangan dengan beban tertinggal, contoh mendiagnosis satu laporan daya yang tandanya terbalik, dan latihan menghitung S benar dan salah konjugat untuk tiga beban. Kedalaman: tiga latihan pasangan benar-salah dengan diagnosis tanda. Notasi: I* ditulis eksplisit tiap kemunculan rumus; selisih fasa φ = sudut V − sudut I dinyatakan sebagai isi konjugat. Asumsi dan batas: aturan periksa cepat mengandaikan sifat beban diketahui independen misalnya dari jenis elemen; bila tidak diketahui, sifat dibaca dari Z. Kesalahan umum: menghafal S = VI* tanpa memahami bahwa tanpanyya Q kapasitor akan tertulis positif. Keterkaitan: memakai konjugat Buku 2 Bab 7 dan tanda Q Bab 4 subbab C; diagnosis tanda ini menjadi salah satu butir periksa Bab 14 Buku 4 pola yang sama.

</details>

<details>
<summary>D. Menghitung S dari Impedansi Beban melalui S = I²Z</summary>

**Brief:** Tujuan: pembaca dapat menghitung daya kompleks langsung dari arus dan impedansi tanpa fasor tegangan. Cakupan: penurunan S = V I* = (Z I) I* = I² Z dengan I² = |I|² karena I kali konjugatnya adalah kuadrat modulus, akibat praktis bahwa P = |I|²R dan Q = |I|²X mengikuti tanda X otomatis sesuai konvensi reaktansi bertanda, contoh menghitung S beban Z = 30 + j40 ohm berarus 4 ampere menjadi 480 + j640 VA, perbandingan hasil dengan jalur S = V I* sebagai verifikasi, dan latihan menghitung S empat impedansi berbeda dengan arus diketahui. Kedalaman: satu contoh dua jalur dan empat latihan mandiri. Notasi: |I|² ampere kuadrat; Z ohm kartesius; S VA dalam P + jQ; kesamaan X bertanda dan Q bertanda dinyatakan eksplisit. Asumsi dan batas: rumus memakai arus yang benar-benar mengalir pada Z yang dimaksud; salah pasang arus dan impedansi adalah galat tersering. Kesalahan umum: memakai |Z| alih-alih Z sehingga Q hilang dari hasil. Keterkaitan: memakai konvensi reaktansi Buku 1 Bab 12 dan V-7 yang diulang Buku 3 Bab 5 subbab A; jalur ini paling praktis untuk verifikasi daya per elemen pada Bab 12 dan Bab 13.

</details>

<details>
<summary>E. Contoh Perhitungan Daya Kompleks dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan daya kompleks satu beban nyata melalui tiga jalur yang saling memeriksa. Cakupan: kasus beban 20 + j15 ohm pada 220 volt 50 Hz; perhitungan arus 220/(25 ∠ 36,87°) = 8,8 ∠ −36,87° A; jalur pertama S = V I* = 1936 ∠ 36,87° VA; jalur kedua S = |I|²Z = 77,44 × (20 + j15) = 1548,8 + j1161,6 VA; pemeriksaan kedua jalur yang wajib identik; pembacaan P sekitar 1549 watt, Q sekitar 1162 var, |S| = 1936 VA, dan cos φ = 0,8 tertinggal; dan latihan menghitung daya kompleks tiga beban berbeda. Kedalaman: satu kasus tiga jalur penuh dengan verifikasi silang dan tiga latihan. Notasi: Z ohm; arus ampere efektif; S VA polar dan kartesius berpasangan; P watt dan Q var hasil pembacaan; cos φ tiga desimal dengan sifat. Asumsi dan batas: beban R-L seri model motor kecil; ketiga jalur setara hanya bila arus dan tegangan yang dipakai milik pasangan elemen yang sama. Kesalahan umum: mencampur arus total dengan impedansi satu cabang pada rangkaian gabungan. Keterkaitan: merangkum Bab 11; daya per elemen rangkaian gabungan menjadi Bab 13 dan kekekalan totalnya Bab 12.

</details>

</details>

<details>
<summary><strong>Bab 12: Kekekalan Daya Kompleks dalam Rangkaian</strong></summary>

**Fokus bab:** Menetapkan kekekalan daya kompleks sebagai hukum pemeriksaan dan alat verifikasi analisis rangkaian.

**Capaian bab:** Pembaca mampu menyatakan kekekalan P dan Q terpisah, menyusun neraca daya, dan memakainya menemukan galat analisis.

**Batas bab:** Kekekalan pada rangkaian sinusoidal linier; neraca daya sistem tenaga skala besar milik berkas Sistem Tenaga Listrik.

<details>
<summary>A. Pernyataan Kekekalan: Jumlah Daya Kompleks Sumber dan Beban Bernilai Nol</summary>

**Brief:** Tujuan: pembaca dapat menyatakan teorema kekekalan daya kompleks dan syarat berlakunya. Cakupan: pernyataan bahwa pada rangkaian linier tunak jumlah daya kompleks yang dibangkitkan seluruh sumber sama dengan jumlah daya kompleks yang diserap seluruh elemen, bentuk neraca ΣS_sumber = ΣS_beban dengan perjanjian tanda daya dibangkitkan dan diserap dinyatakan sekali di awal, alasan kekekalan dari berlakunya Kirchhoff pada fasor yang dinyatakan kualitatif tanpa penurunan formal milik berkas Analisis Rangkaian Listrik, contoh neraca sederhana satu sumber dua beban dengan angka bulat, dan latihan menyusun neraca tiga rangkaian kecil. Kedalaman: satu contoh neraca penuh dan tiga latihan penyusunan. Notasi: S VA kompleks per elemen; tanda positif diserap dan negatif dibangkitkan dinyatakan sebagai kesepakatan; neraca ditulis sebagai persamaan satu baris. Asumsi dan batas: kekekalan berlaku eksak untuk fasor; ketidakcocokan numerik hanya dari pembulatan dan ketidakcocokan besar pasti galat hitung. Kesalahan umum: memasukkan daya semu aritmetik total beban ke sisi sumber tanpa menjumlahkan kompleks. Keterkaitan: memakai Bab 11 dan Kirchhoff Buku 4 Bab 1; pemakaian neraca sebagai verifikasi menjadi subbab C dan praktik wajib Buku 4 Bab 14 subbab B.

</details>

<details>
<summary>B. Kekekalan Daya Aktif dan Daya Reaktif secara Terpisah</summary>

**Brief:** Tujuan: pembaca dapat memisahkan neraca kompleks menjadi dua neraca skalar yang lebih mudah diperiksa. Cakupan: akibat langsung bahwa kesamaan bilangan kompleks berarti kesamaan bagian real dan imajiner sehingga ΣP_sumber = ΣP_beban dan ΣQ_sumber = ΣQ_beban berlaku terpisah, makna fisis neraca P sebagai kekekalan energi yang berubah bentuk dan neraca Q sebagai keseimbangan pertukaran medan, contoh memeriksa kedua neraca pada kasus subbab A secara terpisah, keuntungan pemeriksaan terpisah yaitu galat R terdeteksi dari neraca P dan galat X dari neraca Q, dan latihan memeriksa dua neraca untuk tiga rangkaian. Kedalaman: tiga latihan pemeriksaan ganda dengan penunjukan neraca mana yang gagal bila ada. Notasi: P watt dan Q var per elemen dalam dua senarai terpisah; selisih neraca dilaporkan watt dan var bukan persen saja. Asumsi dan batas: pemisahan sah karena P dan Q ortogonal secara aljabar kompleks; pada sistem tiga fasa neraca berlaku per fasa dan total yang menjadi Buku 10. Kesalahan umum: memeriksa hanya neraca P lalu menyimpulkan analisis benar padahal Q bisa timpang. Keterkaitan: memakai Bab 11 subbab B; diagnosis neraca gagal menjadi subbab E dan neraca tiga fasa Buku 10 Bab 12.

</details>

<details>
<summary>C. Memakai Kekekalan Daya sebagai Alat Verifikasi Hasil Analisis</summary>

**Brief:** Tujuan: pembaca dapat memasukkan neraca daya sebagai lapisan verifikasi standar setelah node atau mesh. Cakupan: posisi neraca daya dalam lapisan verifikasi yaitu setelah Kirchhoff independen dan sebagai pemeriksa silang terkuat karena melibatkan seluruh elemen sekaligus, prosedur menyusun neraca dari hasil arus cabang yaitu hitung S per elemen melalui |I|²Z lalu jumlahkan dan bandingkan dengan S sumber, kriteria penerimaan selisih sebesar pembulatan, contoh menjalankan neraca pada hasil mesh jaringan dua loop Buku 4 Bab 15, dan latihan memverifikasi satu hasil analisis dengan neraca daya. Kedalaman: satu contoh verifikasi neraca penuh dan satu latihan mandiri. Notasi: S per elemen VA kompleks dari arus hasil analisis; S sumber dari V sumber kali konjugat arus yang keluar dari terminal positifnya; selisih neraca dalam VA. Asumsi dan batas: verifikasi neraca mengandaikan arus cabang sudah diturunkan benar dari solusi; bila arus cabang salah turunan, neraca dapat lolos semu dan lapisan Kirchhoff tetap diperlukan. Kesalahan umum: menghitung S sumber dengan arus cabang alih-alih arus yang benar-benar keluar dari sumber. Keterkaitan: memakai Bab 12 Buku 4 pola verifikasi dan subbab A-B bab ini; menjadi verifikasi daya penuh yang dijanjikan Buku 4 Bab 14 subbab B.

</details>

<details>
<summary>D. Contoh Pemeriksaan Kekekalan Daya pada Rangkaian Dua Beban</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan pemeriksaan neraca daya lengkap pada rangkaian dua beban paralel. Cakupan: kasus sumber 220 ∠ 0° V melayani beban satu Z₁ = 20 + j15 ohm dan beban dua Z₂ = 40 ohm paralel; perhitungan arus tiap cabang dan arus total; S₁ = |I₁|²Z₁ sekitar 1549 + j1162 VA; S₂ = |I₂|²Z₂ sekitar 1210 + j0 VA; S total beban sekitar 2759 + j1162 VA; S sumber = V kali konjugat arus total yang dihitung dan dibandingkan; kedua neraca P dan Q dinyatakan lolos dengan selisih pembulatan; dan latihan menyusun neraca rangkaian dua beban berbeda. Kedalaman: satu contoh neraca penuh tujuh langkah dan satu latihan mandiri. Notasi: arus ampere; S VA kartesius; neraca ditulis dua baris P dan Q; selisih dalam VA dan persen. Asumsi dan batas: kasus paralel dipilih agar tegangan kedua beban sama dan arus mudah; kasus seri dikerjakan pada Bab 13 subbab A. Kesalahan umum: menjumlahkan |S₁| + |S₂| secara aritmetik lalu membandingkan dengan |S sumber| yang kebetulan hampir cocok sehingga galat Q lolos. Keterkaitan: memakai Bab 11 subbab D dan menjadi latihan neraca sebelum beban gabungan Bab 13; pola sama dipakai tiga fasa Buku 10 Bab 12.

</details>

<details>
<summary>E. Kesalahan yang Terungkap dari Ketidakseimbangan Daya Kompleks</summary>

**Brief:** Tujuan: pembaca dapat mendiagnosis jenis galat analisis dari pola ketidakseimbangan neraca daya. Cakupan: katalog empat pola gagal beserta tersangka utamanya yaitu neraca P timpang padahal Q seimbang menandakan galat pada suku resistif atau arus cabang R, neraca Q timpang padahal P seimbang menandakan galat tanda reaktansi atau konjugat, kedua neraca timpang sebanding menandakan arus total atau tegangan sumber salah, dan neraca timpang hanya sebesar pembulatan yang berarti lolos, contoh mendiagnosis satu kasus Q timpang yang ternyata dari X_C tertulis positif, tindakan koreksi dan hitung ulang parsial, dan latihan mendiagnosis tiga pola neraca gagal. Kedalaman: tiga latihan diagnosis dengan tindakan koreksi tiap kasus. Notasi: pola gagal dinyatakan sebagai pasangan status neraca P dan Q; tersangka dirujuk ke bab alat yang relevan; selisih pembulatan dibedakan dari selisih sistematis melalui besarnya. Asumsi dan batas: katalog mengandaikan penyusunan neraca sendiri sudah benar; neraca yang disusun salah mendiagnosis palsu dan diperiksa lebih dahulu. Kesalahan umum: mengoreksi banyak langkah sekaligus setelah neraca gagal sehingga galat baru masuk. Keterkaitan: memakai katalog galat Buku 4 Bab 14 subbab D; diagnosis ini menutup budaya verifikasi Buku 4 dan menjadi prasyarat studi kasus Bab 15.

</details>

</details>

<details>
<summary><strong>Bab 13: Perhitungan Daya pada Beban Gabungan Seri dan Paralel</strong></summary>

**Fokus bab:** Menetapkan aturan penjumlahan daya kompleks untuk gabungan beban dan penentuan faktor daya gabungan.

**Capaian bab:** Pembaca mampu menjumlahkan daya kompleks beban seri maupun paralel, membaginya per cabang, dan menentukan faktor daya hasil gabungan.

**Batas bab:** Gabungan beban linier sinusoidal; gabungan dengan kapasitor koreksi terencana milik Buku 6; nonsinusoidal milik Buku 11.

<details>
<summary>A. Daya Total sebagai Jumlah Daya Tiap Beban pada Gabungan Seri</summary>

**Brief:** Tujuan: pembaca dapat menghitung daya total gabungan seri melalui penjumlahan daya kompleks per elemen. Cakupan: aturan S_total = S₁ + S₂ + ... dengan tiap S_k = |I|²Z_k karena arus seri sama, contoh dua beban seri Z₁ = 20 + j15 ohm dan Z₂ = 10 − j5 ohm berarus 4 ampere yang S totalnya 480 + j160 VA, pemeriksaan bahwa S_total juga sama dengan |I|²Z_total sebagai jalur cepat, penjelasan bahwa P dan Q masing-masing jumlah aljabar biasa karena arus sama, dan latihan menghitung daya total tiga gabungan seri. Kedalaman: satu contoh dua jalur dan tiga latihan mandiri. Notasi: I ampere efektif sama seluruh elemen; Z ohm kartesius; S VA dalam P + jQ; Z_total sebagai pembanding jalur cepat. Asumsi dan batas: jalur cepat |I|²Z_total sah hanya untuk seri penuh; untuk gabungan campuran pembagian per cabang wajib seperti subbab C. Kesalahan umum: menjumlahkan |S| per beban secara aritmetik pada gabungan yang Q-nya berlawanan tanda. Keterkaitan: memakai Bab 11 subbab D dan seri Buku 3 Bab 7; versi paralelnya subbab B dan neraca pemeriksanya Bab 12.

</details>

<details>
<summary>B. Daya Total sebagai Jumlah Daya Tiap Cabang pada Gabungan Paralel</summary>

**Brief:** Tujuan: pembaca dapat menghitung daya total gabungan paralel melalui penjumlahan daya kompleks per cabang. Cakupan: aturan S_total = ΣS_k dengan tiap S_k = V²/Y_k* atau |I_k|²Z_k karena tegangan paralel sama, contoh dua cabang paralel dari Bab 12 subbab D yang S totalnya 2759 + j1162 VA sebagai penjumlahan kompleks bukan aritmetik, penegasan bahwa |S_total| umumnya lebih kecil daripada Σ|S_k| karena Q berlawanan saling mengurangi, perhitungan faktor daya gabungan dari P_total/|S_total| yang berbeda dari rata-rata faktor daya cabang, dan latihan menghitung daya total tiga gabungan paralel. Kedalaman: satu contoh penuh dengan perbandingan jumlah kompleks melawan aritmetik dan tiga latihan. Notasi: V volt efektif sama; S_k VA kompleks; Y_k* konjugat admitansi diperkenalkan sekali dengan definisi; |S_total| VA. Asumsi dan batas: penjumlahan wajib kompleks; kasus Q cabang yang saling meniadakan justru paling sering salah bila dijumlah aritmetik. Kesalahan umum: merata-ratakan cos φ cabang untuk mendapat cos φ gabungan padahal yang benar dari perbandingan P_total dan |S_total|. Keterkaitan: memakai Bab 12 subbab D dan paralel Buku 3 Bab 8; faktor daya gabungan menjadi subbab D dan dasar perhitungan koreksi Buku 6 Bab 5.

</details>

<details>
<summary>C. Pembagian Daya Kompleks per Cabang lalu Penjumlahannya</summary>

**Brief:** Tujuan: pembaca dapat menjalankan prosedur umum pembagian dan penjumlahan daya untuk gabungan campuran. Cakupan: prosedur empat langkah yaitu selesaikan rangkaian untuk arus dan tegangan tiap elemen dengan alat Buku 3 dan Buku 4, hitung S_k tiap elemen melalui |I_k|²Z_k, jumlahkan kompleks per kelompok dan total, periksa dengan neraca daya Bab 12, contoh gabungan campuran seri-paralel tiga elemen yang daya per elemennya dihitung lalu dijumlahkan dan diverifikasi terhadap S sumber, dan latihan satu gabungan campuran empat elemen. Kedalaman: satu contoh penuh empat langkah dengan verifikasi neraca dan satu latihan mandiri. Notasi: S per elemen VA kartesius; kelompok ditandai; neraca sebagai langkah keempat wajib bukan pilihan. Asumsi dan batas: prosedur mengandaikan analisis rangkaian sudah benar; daya adalah lapisan sesudah analisis bukan pengganti. Kesalahan umum: menghitung S elemen dari tegangan sumber penuh padahal jatuh tegangan elemen hanya sebagian. Keterkaitan: memakai Buku 4 seluruhnya sebagai alat dan Bab 11 subbab D; contoh campurannya menjadi bahan studi kasus Bab 15 dan pembebanan transformator Buku 9.

</details>

<details>
<summary>D. Menentukan Faktor Daya Gabungan dari Hasil Penjumlahan</summary>

**Brief:** Tujuan: pembaca dapat menentukan faktor daya gabungan yang benar dari hasil penjumlahan daya kompleks. Cakupan: rumus cos φ gabungan = P_total/|S_total| dengan sifat tertinggal atau mendahului dibaca dari tanda Q_total, contoh gabungan motor Q positif dan kapasitor Q negatif yang faktor dayanya membaik dari 0,75 menjadi 0,9 sebagai pratinjau kuantitatif koreksi, penjelasan mengapa faktor daya gabungan bukan rata-rata faktor daya cabang dengan contoh angka penyesatnya, prosedur pelaporan cos φ gabungan selalu berpasangan sifatnya, dan latihan menentukan faktor daya gabungan tiga kasus. Kedalaman: tiga latihan dengan satu demonstrasi sesatnya rata-rata faktor daya. Notasi: P_total watt dan |S_total| VA; Q_total var bertanda sebagai penentu sifat; cos φ gabungan tiga desimal. Asumsi dan batas: perhitungan mengandaikan semua beban pada tegangan dan frekuensi sama; gabungan lintas frekuensi menuntut pemisahan Bab 9 Buku 4 pola. Kesalahan umum: merata-ratakan cos φ cabang berbobot sama sehingga cabang kecil menyeret hasil. Keterkaitan: memakai subbab B dan C serta Bab 7; perbaikan angka 0,75 ke 0,9 ini dihitung terencana pada Buku 6 Bab 4 dan Bab 5.

</details>

<details>
<summary>E. Contoh Lengkap Beban Gabungan dengan Angka Nyata dan Pemeriksaan</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan kasus beban gabungan lengkap dari analisis rangkaian sampai neraca daya. Cakupan: kasus bengkel kecil satu fasa 220 volt 50 Hz dengan motor 20 + j15 ohm, pemanas 40 ohm, dan lampu 60 − j80 ohm semuanya paralel; arus tiap cabang; daya kompleks tiap cabang; S total dan faktor daya gabungan sekitar 0,86 tertinggal; arus total dan perbandingannya dengan kasus tanpa lampu kapasitif untuk memperlihatkan efek perbaikan alami; neraca daya terhadap S sumber sebagai verifikasi; dan simpulan kesiapan data ini untuk keputusan koreksi. Kedalaman: satu kasus penuh tujuh langkah dengan neraca dan satu perbandingan skenario. Notasi: impedansi ohm; arus ampere; S VA kartesius per cabang; cos φ gabungan tiga desimal dengan sifat; skenario pembanding dinyatakan eksplisit. Asumsi dan batas: model lampu dengan reaktansi kapasitif mewakili lampu berkorektor internal; angka dipilih agar hasil bersih dan realisme urutan kedua. Kesalahan umum: menghitung arus total sebagai jumlah aritmetik besar arus cabang. Keterkaitan: merangkum Bab 11 sampai Bab 13 dan memakai jaringan studi kasus Buku 4 Bab 15; kasus ini menjadi titik masuk koreksi terencana Buku 6 Bab 5 dan pembebanan saluran Buku 6 Bab 9.

</details>

</details>

<details>
<summary><strong>Bab 14: Pengantar Pembacaan Wattmeter Satu Fasa</strong></summary>

**Fokus bab:** Pengantar prinsip wattmeter satu fasa sehingga pembaca tahu apa yang dibaca alat dan batas pengantar ini.

**Capaian bab:** Pembaca mampu menjelaskan prinsip elektrodinamik secara ringkas, menyambungkan kumparan dengan benar, dan membaca P dari alat.

**Batas bab:** Prinsip dan pembacaan dasar; aspek praktis lengkap, kalibrasi, dan ketidakpastian milik Buku 12 Bab 6 dan berkas Pengukuran Listrik.

<details>
<summary>A. Prinsip Kerja Wattmeter Tipe Elektrodinamik secara Ringkas</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan prinsip wattmeter elektrodinamik satu paragraf tanpa rincian konstruksi. Cakupan: gagasan bahwa simpangan jarum sebanding dengan hasil kali arus kumparan arus dan arus kumparan tegangan sehingga rata-rata simpangannya sebanding dengan VI cos φ, alasan mekanis bahwa inersia sistem jarum merata-ratakan torsi denyut 100 Hz secara alami, catatan bahwa wattmeter digital modern mengalikan sampel v dan i lalu merata-ratakan secara numerik dengan hasil prinsip sama, penegasan bahwa yang diukur alat selalu daya aktif bukan daya semu, dan rujukan konstruksi rinci ke berkas Pengukuran Listrik. Kedalaman: penjelasan prinsip dua paragraf tanpa perhitungan. Notasi: torsi sebanding i_kali i_v dinyatakan kualitatif; P = VI cos φ sebagai besaran terukur; tidak ada simbol konstruksi. Asumsi dan batas: penjelasan berhenti pada prinsip; kesalahan kelas alat, beban frekuensi tinggi, dan konsumsi sendiri kumparan menjadi Buku 12 Bab 6. Kesalahan umum: mengira wattmeter membaca VA karena tersambung ke V dan I sekaligus. Keterkaitan: memakai definisi P Bab 3; penyambungan kumparan subbab B dan batas pengantar subbab E.

</details>

<details>
<summary>B. Kumparan Arus dan Kumparan Tegangan serta Cara Penyambungannya</summary>

**Brief:** Tujuan: pembaca dapat mengenali dua kumparan wattmeter dan menyambungkannya dengan polaritas benar secara konsep. Cakupan: kumparan arus yang disambung seri dengan beban dan kumparan tegangan yang disambung paralel ke beban, terminal bertanda polaritas yang lazim ditulis sebagai tanda plus atau titik pada kedua kumparan, aturan penyambungan bahwa kedua terminal bertanda wajib menghadap sisi sumber agar simpangan positif untuk beban penyerap daya, gambaran penyambungan sebagai deskripsi kalimat karena gambar menjadi Buku 12, akibat sambungan terbalik yaitu pembacaan negatif atau jarum menyimpang ke kiri, dan latihan menilai empat deskripsi sambungan benar atau salah. Kedalaman: empat latihan penilaian sambungan dengan alasan polaritas. Notasi: terminal bertanda disebut terminal polaritas; kumparan arus dan kumparan tegangan dipakai konsisten; arah simpangan positif didefinisikan untuk beban menyerap. Asumsi dan batas: pengantar konsep; prosedur keselamatan dan batas arus tegangan alat milik Buku 12 Bab 6 dan berkas Keselamatan Kerja Kelistrikan. Kesalahan umum: menyambung kumparan tegangan ke sisi beban yang salah sehingga yang terukur daya beban ditambah rugi kumparan arus atau sebaliknya. Keterkaitan: memakai prinsip subbab A dan definisi daya aktif Bab 3 buku ini; pembacaan hasilnya subbab C dan kesalahan tanda subbab D.

</details>

<details>
<summary>C. Apa yang Sebenarnya Dibaca Wattmeter: P = V I cos φ</summary>

**Brief:** Tujuan: pembaca dapat menyatakan dengan tepat besaran yang dibaca wattmeter beserta V dan I miliknya. Cakupan: pernyataan bahwa wattmeter membaca P = V_kumparan_tegangan × I_kumparan_arus × cos φ antara keduanya, penegasan bahwa V dan I dalam rumus alat adalah besaran yang benar-benar dilihat kumparan bukan sembarang V dan I rangkaian, contoh kasus wattmeter mengukur daya motor sehingga bacaannya P motor termasuk rugi DCR tetapi bukan rugi saluran di hulu titik sambung, kasus penempatan untuk mengukur rugi saluran dengan menyambung kumparan tegangan di sisi yang tepat, dan latihan menentukan apa yang terbaca pada empat penempatan berbeda. Kedalaman: empat latihan penempatan dengan pernyataan besaran terbaca per kasus. Notasi: P watt terbaca; titik sambung kumparan tegangan dinyatakan relatif terhadap beban dan saluran; φ adalah sudut antara V dan I yang dilihat alat. Asumsi dan batas: konsumsi sendiri kumparan diabaikan pada pengantar; koreksinya menjadi Buku 12 Bab 6 subbab D. Kesalahan umum: menganggap bacaan wattmeter selalu sama dengan P beban tanpa memeriksa apa yang dilihat kumparan tegangannya. Keterkaitan: memakai Bab 3 subbab C; penempatan alat untuk berbagai tujuan menjadi praktik Buku 12 Bab 6 dan pengukuran energi Bab 15 pola pikirnya.

</details>

<details>
<summary>D. Kesalahan Penyambungan yang Membuat Pembacaan Salah Tanda</summary>

**Brief:** Tujuan: pembaca dapat mendiagnosis pembacaan negatif atau menyimpang salah arah dari pola penyambungannya. Cakupan: katalog tiga penyebab pembacaan salah tanda yaitu terminal polaritas kumparan arus terbalik, terminal polaritas kumparan tegangan terbalik, dan keduanya terbalik sekaligus yang justru membaca positif kembali tetapi mengukur simpangan fasa yang salah, penjelasan kasus faktor daya sangat rendah yang membuat bacaan kecil dan rawan salah tafsir tanda, tindakan membalik sakelar polaritas bila alat memilikinya lalu mencatatnya sebagai bacaan negatif, dan latihan mendiagnosis tiga kasus pembacaan aneh. Kedalaman: tiga latihan diagnosis dengan tindakan per kasus. Notasi: bacaan negatif dinyatakan sebagai informasi arah daya bukan kerusakan; sakelar polaritas disebut sebagai fitur alat yang rinciannya Buku 12. Asumsi dan batas: katalog untuk satu fasa; penyambungan wattmeter pada tiga fasa memiliki aturan sendiri milik Buku 10 Bab 12 dan Bab 13. Kesalahan umum: menyimpulkan alat rusak padahal polaritas sambungan yang terbalik. Keterkaitan: memakai subbab B dan C; diagnosis alat praktis menjadi Buku 12 Bab 6 dan pengukuran daya tiga fasa Buku 10 Bab 13.

</details>

<details>
<summary>E. Batas Pengantar: Aspek Praktis Lengkap Dimiliki Buku 12 Bab 6</summary>

**Brief:** Tujuan: pembaca dapat mengetahui dengan tegas apa yang belum dibahas di sini dan di mana melanjutkannya. Cakupan: senarai aspek yang sengaja tidak dibahas yaitu pemilihan kelas dan rentang alat, kesalahan konsumsi sendiri dan kompensasinya, pengukuran daya dengan transformator alat, keselamatan penyambungan pada jaringan hidup, kalibrasi dan ketidakpastian, serta pembacaan pada beban terdistorsi, rujukan tiap butir ke Buku 12 Bab 6 atau berkas Pengukuran Listrik dan berkas Keselamatan Kerja Kelistrikan, alasan pembatasan agar buku daya tetap fokus pada besaran bukan alat, dan latihan memetakan lima kebutuhan pengukuran ke berkas rujukannya. Kedalaman: lima latihan pemetaan kebutuhan ke rujukan. Notasi: tidak ada simbol baru; senarai rujukan ditulis dengan nomor buku dan bab eksplisit. Asumsi dan batas: pengantar ini cukup untuk memahami studi kasus Bab 15 yang datanya dianggap sudah terukur benar; praktik mengukur sendiri menuntut Buku 12 lebih dahulu. Kesalahan umum: membeli dan menyambung wattmeter berdasar pengantar ini saja tanpa membaca aspek praktis dan keselamatan. Keterkaitan: menutup Bab 14 dan mengarah ke Buku 12 Bab 6; pembacaan wattmeter tiga fasa menjadi Buku 10 Bab 12 dan Bab 13.

</details>

</details>

<details>
<summary><strong>Bab 15: Studi Kasus: Perhitungan Tagihan Energi Beban Satu Fasa dengan Angka Nyata</strong></summary>

**Fokus bab:** Workshop terpadu menghitung arus, daya, energi bulanan, dan peran faktor daya untuk beban rumah tangga nyata.

**Capaian bab:** Pembaca mampu menyusun perhitungan tagihan energi lengkap dari data beban sampai pemeriksaan kewajaran.

**Batas bab:** Satu fasa sinusoidal dengan tarif contoh; tarif komersial rinci dan tiga fasa di luar cakupan; perbaikan faktor daya milik Buku 6.

<details>
<summary>A. Deskripsi Beban Rumah Tangga dan Data Daya Terukurnya</summary>

**Brief:** Tujuan: pembaca dapat menerjemahkan daftar peralatan rumah tangga menjadi data kerja berdaya terukur. Cakupan: kasus rumah dengan lampu 10 × 12 watt total 120 watt faktor daya 0,9, kulkas 150 watt faktor daya 0,7 pemakaian 8 jam, pompa air 400 watt faktor daya 0,8 pemakaian 1 jam, setrika 800 watt faktor daya 1 pemakaian 1 jam, dan pendingin ruangan 900 watt faktor daya 0,85 pemakaian 6 jam; penyusunan data sebagai senarai bernomor P, cos φ, dan jam per hari; perhitungan Q tiap beban dari P dan cos φ; pencatatan asumsi pemakaian serempak dan tidak; dan pemeriksaan kelengkapan data sebelum menghitung. Kedalaman: satu penerjemahan data penuh lima beban dengan perhitungan Q pendahuluan. Notasi: P watt; cos φ dua desimal; jam per hari; Q var dari tan φ = √(1/cos²φ − 1); data disusun senarai bernomor. Asumsi dan batas: angka daya adalah tipikal produk dan untuk rumah tertentu perlu verifikasi pelat nama; profil jam pemakaian adalah skenario latihan bukan data survei. Kesalahan umum: lupa bahwa kulkas bersiklus sehingga jam menyala kompresor lebih kecil daripada jam tersambung. Keterkaitan: memakai Bab 3, Bab 6, dan Bab 7; data ini menjadi masukan seluruh subbab berikut dan pola kasusnya menjadi Buku 6 Bab 9.

</details>

<details>
<summary>B. Menghitung Arus Efektif dan Daya Semu Total Beban</summary>

**Brief:** Tujuan: pembaca dapat menghitung S total dan arus saluran dari data beban rumah tangga. Cakupan: perhitungan S tiap beban dari P dan cos φ; penjumlahan P total sekitar 2370 watt bila seluruh beban puncak serempak dan skenario realistis sekitar 1500 watt; penjumlahan Q total bertanda; perhitungan |S_total| dari Pythagoras; perhitungan arus total pada 220 volt; penentuan faktor daya gabungan; pemilihan rating pengaman dan penghantar dari arus dengan kelonggaran sebagai rujukan Buku 6 dan berkas Instalasi; dan latihan menghitung dua variasi komposisi beban. Kedalaman: satu kasus dua skenario penuh dengan arus dan faktor daya tiap skenario. Notasi: S VA per beban dan total; P watt; Q var; arus ampere efektif; kelonggaran pengaman persen sebagai rujukan bukan ketentuan. Asumsi dan batas: skenario serempak penuh adalah batas atas konservatif untuk pemilihan pengaman; rating standar penghantar dan pengaman perlu verifikasi ketentuan instalasi setempat. Kesalahan umum: menjumlahkan S aritmetik antar beban yang Q-nya berbeda tanda. Keterkaitan: memakai Bab 5, Bab 6, dan Bab 13; arus hasil menjadi bahan subbab D dan pemilihan pengaman rinci milik Buku 6 Bab 9.

</details>

<details>
<summary>C. Menghitung Energi Kilowatt-Jam selama Satu Bulan Pemakaian</summary>

**Brief:** Tujuan: pembaca dapat menghitung energi bulanan dari profil pemakaian harian dan menaksir biayanya. Cakupan: perhitungan energi harian tiap beban sebagai P kali jam dibagi 1000 dalam kWh; penjumlahan energi harian dan bulanan 30 hari; contoh hasil energi bulanan skenario realistis sekitar 200 sampai 250 kWh untuk profil kasus; perhitungan biaya dengan tarif contoh rupiah per kWh yang perlu verifikasi tarif berlaku; pembedaan tegas bahwa energi yang ditagih berasal dari P bukan S sesuai Bab 3 subbab D; dan latihan menghitung energi bulanan dua profil berbeda. Kedalaman: dua latihan profil penuh dengan satu perhitungan biaya contoh. Notasi: energi kWh dua desimal; jam per hari per beban; tarif rupiah per kWh sebagai angka contoh; bulan 30 hari dinyatakan. Asumsi dan batas: profil pemakaian konstan antar hari sebagai penyederhanaan; tarif berblok dan waktu pakai tidak dimodelkan karena di luar cakupan. Kesalahan umum: menghitung energi dari S sehingga kWh tertagih tertaksir lebih besar daripada kenyataan. Keterkaitan: memakai Bab 3 subbab D dan data subbab A; peran faktor daya pada sisi arus bukan pada kWh menjadi subbab D.

</details>

<details>
<summary>D. Menyelidiki Peran Faktor Daya dalam Pembebanan Arus Saluran</summary>

**Brief:** Tujuan: pembaca dapat menunjukkan dengan angka bahwa faktor daya rendah membebani arus saluran meski tagihan kWh rumah tangga tidak berubah. Cakupan: perbandingan arus untuk P yang sama pada cos φ 0,7 dan 0,95 yaitu 9,7 ampere melawan 7,2 ampere pada 1500 watt 220 volt, perhitungan rugi saluran I²R dengan R saluran contoh 0,5 ohm untuk kedua kasus sehingga rugi turun dari sekitar 47 watt menjadi sekitar 26 watt, penjelasan bahwa pelanggan rumah tangga umumnya tidak ditagih Q tetapi kerugian tetap terjadi di jaringan utilitas, akibat kumulatif skala banyak pelanggan sebagai motivasi program koreksi, dan latihan membandingkan arus dan rugi untuk tiga faktor daya. Kedalaman: tiga latihan perbandingan dengan satu pembahasan skala sistem. Notasi: arus ampere; R saluran ohm sebagai angka contoh; rugi watt; perbandingan dinyatakan persen penurunan. Asumsi dan batas: R saluran 0,5 ohm adalah contoh pedagogis bukan data instalasi nyata; kebijakan penagihan reaktif berbeda per utilitas dan perlu verifikasi ketentuan setempat. Kesalahan umum: menyimpulkan rumah tangga rugi uang langsung dari faktor daya rendah padahal yang rugi adalah sisi jaringan dan kapasitas. Keterkaitan: memakai Bab 2 subbab C dan Bab 7; motivasi angka ini menjadi pembuka Buku 6 Bab 1 dan perhitungan koreksinya Buku 6 Bab 5.

</details>

<details>
<summary>E. Menyusun Hasil Perhitungan Lengkap dengan Satuan</summary>

**Brief:** Tujuan: pembaca dapat menyajikan seluruh hasil studi kasus sebagai laporan perhitungan yang rapi dan beralur. Cakupan: struktur laporan lima bagian yaitu data beban, daya dan arus, energi dan biaya, perbandingan faktor daya, dan simpulan serta rekomendasi; penyajian hasil tiap subbab sebelumnya ke dalam struktur itu dengan satuan pada setiap angka; penulisan rekomendasi kualitatif misalnya mempertimbangkan koreksi bila arus mendekati batas pengaman; penandaan angka contoh dan asumsi secara terbuka di bagian data; dan latihan menyusun laporan dari hasil perhitungan profil berbeda. Kedalaman: satu penyusunan laporan penuh dari bahan subbab A sampai D dan satu latihan mandiri. Notasi: setiap angka membawa satuan; angka contoh ditandai frasa perlu verifikasi; rekomendasi dibedakan dari hasil hitung dengan kata pengantar yang jelas. Asumsi dan batas: laporan latihan ini tingkat rumah tangga; laporan industri memuat penagihan reaktif dan harmonisa yang menjadi Buku 6 dan Buku 11. Kesalahan umum: menyajikan angka tanpa asumsi sehingga pembaca mengira semuanya data terukur. Keterkaitan: merangkum Bab 15 subbab A sampai D; format laporan ini menjadi pola laporan perhitungan Buku 6 Bab 9 dan Buku 10.

</details>

<details>
<summary>F. Memeriksa Kewajaran Seluruh Hasil dengan Penaksiran Cepat</summary>

**Brief:** Tujuan: pembaca dapat menutup studi kasus dengan lapisan pemeriksaan kewajaran yang cepat dan mandiri. Cakupan: penaksiran cepat energi harian yaitu jumlah daya rata-rata sekitar 600 watt kali 24 jam sekitar 14 kWh yang konsisten dengan hasil rinci sekitar 8 sampai 9 kWh per hari untuk profil kasus, penaksiran arus yaitu P total dibagi V memberi orde 7 ampere yang cocok dengan hasil, penaksiran faktor daya gabungan harus di antara faktor daya cabang terendah dan tertinggi, pemeriksaan satuan dan orde tiap angka laporan, tindakan bila penaksiran menyimpang jauh yaitu kembali ke subbab penyebab, dan latihan menaksir kewajaran dua laporan hasil. Kedalaman: dua latihan penaksiran dengan satu penyimpangan tersisip untuk ditemukan. Notasi: penaksiran dinyatakan orde besar dengan pembulatan kasar yang sah; hasil rinci dibandingkan sebagai rasio bukan selisih. Asumsi dan batas: penaksiran tidak menggantikan perhitungan melainkan memeriksa plausibilitas; penyimpangan di bawah 30 persen umumnya wajar dari pembulatan profil. Kesalahan umum: menolak hasil rinci yang benar karena penaksirannya sendiri yang salah hitung. Keterkaitan: memakai pola kewajaran Buku 4 Bab 14 subbab A; menutup Buku 5 dan menjadi kebiasaan wajib setiap studi kasus buku-buku berikutnya.

</details>

</details>

</details>
<details>
<summary><strong>Buku 6: Faktor Daya, Perbaikan Faktor Daya, dan Efisiensi Penyaluran</strong></summary>

**Fokus:** Dampak faktor daya rendah pada penyaluran energi, prinsip dan perhitungan koreksi kapasitor paralel, pemilihan target dan titik pemasangan, risiko resonansi dan harmonisa pada kapasitor koreksi, koreksi bertahap dan otomatis, evaluasi ekonomi sederhana, keselamatan pelepasan muatan, serta gambaran standar dan regulasi.

**Posisi dalam seri:** Buku keenam dari dua belas dan buku aplikasi pertama yang memakai bahasa daya Buku 5 pada masalah nyata efisiensi distribusi; motivasinya muncul kembali pada reaktor detuned Buku 11 dan penerapan tiga fasanya pada Buku 10.

**Prasyarat:** Buku 5 seluruhnya khususnya daya reaktif dan tandanya Bab 4, segitiga daya Bab 6, faktor daya Bab 7, dan beban gabungan Bab 13; reaktansi kapasitif Buku 3 Bab 4; jatuh tegangan pembagi fasorial Buku 3 Bab 10 subbab E.

**Jalur inti dan pengayaan:** Bab 1 sampai Bab 10 jalur inti prinsip, perhitungan, dan penerapan; Bab 11 sampai Bab 13 pengayaan penting tentang risiko, ekonomi, dan keselamatan yang wajib dibaca perencana; Bab 14 gambaran regulasi yang menuntut penelusuran mandiri; Bab 15 studi kasus industri berangka.

**Capaian pembelajaran:** Pembaca mampu menjelaskan dampak faktor daya rendah terhadap arus, rugi, dan kapasitas; menghitung daya reaktif kompensasi dan kapasitansi bank; memilih target dan titik pemasangan yang ekonomis; memeriksa risiko resonansi dan arus lebih harmonisa pada kapasitor; merancang konsep bank bertahap dengan pengendalinya; melakukan evaluasi ekonomi waktu balik modal sederhana; serta menerapkan prosedur keselamatan minimum pekerjaan kapasitor.

**Batas cakupan:** Aliran daya sistem besar dan stabilitas milik berkas Sistem Tenaga Listrik; tarif listrik komersial rinci di luar cakupan seri; standar dan regulasi disebut sebagai gambaran dengan penandaan perlu verifikasi; resonansi di buku ini khusus risiko pada kapasitor koreksi karena teori resonansinya milik Buku 7; harmonisa di buku ini khusus dampaknya pada kapasitor karena analisis lengkapnya milik Buku 11; prosedur keselamatan rinci milik berkas Keselamatan Kerja Kelistrikan; kompensator statis dan filter aktif milik berkas Elektronika Daya; perhitungan bank tiga fasa penuh milik Buku 10.

<details>
<summary><strong>Bab 1: Dampak Faktor Daya Rendah bagi Sistem Distribusi</strong></summary>

**Fokus bab:** Menunjukkan dengan angka mengapa faktor daya rendah merugikan dari sisi pembangkit sampai titik beban.

**Capaian bab:** Pembaca mampu menjelaskan rantai dampak arus reaktif terhadap beban ganda infrastruktur, rugi tegangan, dan kapasitas, didukung contoh perbandingan angka.

**Batas bab:** Dampak kualitatif dan kuantitatif dasar; hubungan kapasitas rinci Bab 2 dan rugi rinci Bab 3.

<details>
<summary>A. Definisi Operasional Faktor Daya Rendah pada Beban Industri</summary>

**Brief:** Tujuan: pembaca dapat memakai definisi operasional faktor daya rendah sebagai titik tolak kuantitatif buku ini. Cakupan: definisi cos φ rendah sebagai keadaan P jauh lebih kecil daripada S sehingga arus yang mengalir melebihi kebutuhan kerja berguna, angka acuan pedagogis bahwa cos φ di bawah sekitar 0,8 tertinggal lazim disebut rendah untuk beban industri dengan catatan batas resmi bergantung regulasi setempat yang perlu verifikasi, penyebab umum yaitu dominasi motor induksi dan transformator yang terbebani sebagian, contoh mengenali ciri beban berfaktor daya rendah dari pelat nama dan pengukuran, dan latihan mengklasifikasikan lima beban sebagai rendah atau wajar. Kedalaman: lima latihan klasifikasi dengan alasan per beban. Notasi: cos φ dua desimal; istilah tertinggal selalu menyertai angka; ambang 0,8 dinyatakan sebagai angka pedagogis bukan ketentuan. Asumsi dan batas: klasifikasi dari pelat nama mengandaikan beban bekerja dekat kondisi ternama; beban ringan membuat faktor daya lebih rendah lagi yang menjadi catatan Bab 3 Buku 5. Kesalahan umum: menyebut faktor daya rendah sebagai pemborosan energi pada kWh meter rumah padahal yang boros adalah kapasitas dan rugi jaringan. Keterkaitan: memakai definisi faktor daya Buku 5 Bab 7; rantai dampaknya menjadi subbab B sampai E dan motivasi koreksi Bab 4 buku ini.

</details>

<details>
<summary>B. Mengapa Beban Induktif Menarik Arus Lebih Besar pada Daya Sama</summary>

**Brief:** Tujuan: pembaca dapat menurunkan dan menafsirkan hubungan I = P/(V cos φ) sebagai akar seluruh masalah faktor daya. Cakupan: penurunan hubungan dari P = VI cos φ bahwa untuk P dan V tetap arus berbanding terbalik dengan cos φ, contoh numerik beban 10 kW pada 220 volt yang menarik 59,1 ampere pada cos φ 0,77 terhadap 45,5 ampere pada cos φ 1, tafsiran bahwa tambahan arus adalah arus reaktif yang tidak menghasilkan kerja di beban tetapi tetap memanaskan seluruh rantai penyaluran, penjelasan bahwa arus besar ini yang memaksa semua peralatan hilir dan hulu berukuran lebih besar, dan latihan menghitung arus tiga beban pada dua faktor daya. Kedalaman: satu contoh perbandingan penuh dan tiga latihan arus. Notasi: P watt atau kW konsisten; V volt; I ampere efektif; cos φ dua desimal; selisih arus dinyatakan ampere dan persen. Asumsi dan batas: contoh satu fasa 220 volt; rumus tiga fasa dengan faktor √3 menjadi Buku 10 Bab 5 dan pola penalarannya sama. Kesalahan umum: mengira arus reaktif tidak nyata karena tidak tercatat di kWh meter padahal arus itu nyata mengalir dan memanaskan penghantar. Keterkaitan: memakai Buku 5 Bab 2 subbab C dan Bab 7; hubungan ini menjadi alat hitung utama Bab 2 subbab D dan seluruh perhitungan koreksi Bab 4 sampai Bab 7.

</details>

<details>
<summary>C. Beban Ganda pada Pembangkit, Jaringan, dan Transformator</summary>

**Brief:** Tujuan: pembaca dapat merunut dampak arus reaktif ke setiap mata rantai sistem penyaluran. Cakupan: penelusuran berurutan bahwa arus yang sama mengalir melalui penghantar layanan, transformator distribusi, penyulang, dan belitan generator sehingga setiap mata rantai wajib berkapasitas arus total bukan hanya arus berguna, konsep pembebanan peralatan oleh S bukan P sesuai Buku 5 Bab 5 subbab C, contoh kapasitas transformator 100 kVA yang pada cos φ 0,7 hanya menyalurkan 70 kW berguna, akibat investasi infrastruktur membengkak untuk mengangkut daya yang tidak dipakai bekerja, dan latihan menghitung kapasitas terpakai dan terbuang tiga transformator. Kedalaman: tiga latihan kapasitas dengan penelusuran rantai dampak satu paragraf per mata rantai. Notasi: S kVA sebagai kapasitas; P kW berguna; selisih dinyatakan kVA dan persen; mata rantai dinomori dari beban ke sumber. Asumsi dan batas: penelusuran berhenti pada konsep kapasitas; perhitungan aliran daya dan susut teknis sistem utilitas milik berkas Sistem Tenaga Listrik. Kesalahan umum: menganggap masalah faktor daya berhenti di meter pelanggan padahal bebannya dipikul seluruh rantai. Keterkaitan: memakai Buku 5 Bab 5 subbab C dan D; pembebasan kapasitas setelah koreksi dihitung Bab 2 subbab E dan menjadi argumen ekonomi Bab 12.

</details>

<details>
<summary>D. Rugi Tegangan Saluran yang Membesar akibat Arus Reaktif</summary>

**Brief:** Tujuan: pembaca dapat menghitung dan menafsirkan pembesaran jatuh tegangan akibat komponen arus reaktif. Cakupan: hubungan jatuh tegangan saluran yang kira-kira sebanding dengan R I cos φ + X I sin φ sebagai bentuk praktis satu fasa yang dinyatakan dengan penjelasan tiap suku, peran arus reaktif melalui suku X I sin φ yang pada saluran berreaktansi justru dominan, contoh menghitung jatuh tegangan untuk beban 10 kW cos φ 0,7 terhadap cos φ 0,95 pada saluran R = 0,4 ohm dan X = 0,6 ohm, akibat tegangan layanan turun di bawah batas dan peralatan bekerja tidak optimal, dan latihan menghitung jatuh tegangan tiga kasus. Kedalaman: satu contoh perbandingan penuh dan tiga latihan. Notasi: R dan X saluran ohm; I ampere dari subbab B; jatuh tegangan volt dan persen terhadap 220; bentuk hampiran dinyatakan sebagai hampiran yang sah untuk jatuh tegangan kecil. Asumsi dan batas: hampiran mengandaikan sudut jatuh tegangan kecil; perhitungan jatuh tegangan eksak memakai fasor penuh pola Buku 3 Bab 10 subbab E; batas persen jatuh tegangan yang diizinkan perlu verifikasi standar setempat. Kesalahan umum: menghitung jatuh tegangan hanya dari R I padahal pada saluran udara X sering lebih besar daripada R. Keterkaitan: memakai jatuh tegangan Buku 3 Bab 10 subbab E dan arus subbab B; perbaikan tegangan setelah koreksi menjadi salah satu manfaat pada Bab 12 dan studi kasus Bab 15.

</details>

<details>
<summary>E. Contoh Angka Perbandingan Arus pada Dua Faktor Daya Berbeda</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan satu contoh angka utuh yang merangkum seluruh dampak bab ini. Cakupan: kasus beban industri kecil 22 kW pada 220 volt satu fasa dengan cos φ awal 0,7 tertinggal; perhitungan arus 142,9 ampere; perhitungan arus pada cos φ tujuan 0,95 yaitu 105,3 ampere; penurunan arus 26 persen; perhitungan rugi saluran R = 0,3 ohm sebelum dan sesudah yaitu sekitar 6,1 kW melawan 3,3 kW; perhitungan kapasitas transformator yang terpakai sebelum dan sesudah; dan simpulan satu paragraf yang menautkan semua angka ke dampak subbab B sampai D. Kedalaman: satu kasus penuh enam langkah dengan satuan tiap angka. Notasi: P kW dan watt konsisten; arus ampere efektif; rugi watt dan kW; kapasitas kVA; penurunan dinyatakan persen. Asumsi dan batas: beban 22 kW pada satu fasa 220 volt adalah kasus pedagogis yang arusnya besar; industri nyata memakai tiga fasa dan perhitungan identiknya per fasa menjadi Buku 10; angka rugi memakai R contoh. Kesalahan umum: membandingkan arus tanpa menyebut P tetap sehingga perbandingan kehilangan maknanya. Keterkaitan: merangkum Bab 1; angka kasus ini dilanjutkan ke perhitungan kapasitor Bab 5, evaluasi rugi Bab 3, dan ekonomi Bab 12.

</details>

</details>

<details>
<summary><strong>Bab 2: Hubungan Faktor Daya, Arus Saluran, dan Kapasitas Terpasang</strong></summary>

**Fokus bab:** Mengkuantifikasi hubungan faktor daya dengan arus saluran dan kapasitas infrastruktur serta manfaat pembebasan kapasitas.

**Capaian bab:** Pembaca mampu memakai I = P/(V cos φ), menghitung kapasitas VA yang terpakai daya reaktif, dan menghitung kapasitas terbebas setelah koreksi.

**Batas bab:** Hubungan kuantitatif satu fasa; versi tiga fasa milik Buku 10; aliran daya sistem milik berkas Sistem Tenaga Listrik.

<details>
<summary>A. Arus Saluran Berbanding Terbalik dengan Faktor Daya pada P Tetap</summary>

**Brief:** Tujuan: pembaca dapat menguasai hubungan perbandingan terbalik arus terhadap faktor daya sebagai alat taksir cepat. Cakupan: pernyataan hubungan I ∝ 1/cos φ pada P dan V tetap dari penurunan Bab 1 subbab B, tabel dilarang sehingga disajikan senarai nilai cos φ 1; 0,95; 0,85; 0,7; 0,6 dengan faktor pembesaran arusnya masing-masing 1; 1,05; 1,18; 1,43; 1,67, pemakaian senarai sebagai alat taksir tanpa kalkulator, contoh menaksir arus beban 10 kW pada cos φ 0,7 melalui pembesaran 1,43 kali arus pada cos φ 1, dan latihan menaksir dan menghitung eksak empat kasus untuk membandingkan. Kedalaman: empat latihan taksiran dengan konfirmasi perhitungan eksak. Notasi: faktor pembesaran 1/cos φ tak bersatuan dua desimal; arus ampere; P dan V tetap dinyatakan sebagai syarat. Asumsi dan batas: senarai faktor berlaku selama P dan V tetap; perubahan tegangan layanan ikut mengubah arus dan di luar taksiran ini. Kesalahan umum: memakai faktor pembesaran untuk membandingkan dua beban berbeda P. Keterkaitan: memakai Bab 1 subbab B; faktor pembesaran ini dipakai cepat pada Bab 3 subbab B untuk rugi dan Bab 12 untuk penghematan.

</details>

<details>
<summary>B. Kapasitas VA Transformator yang Terpakai oleh Daya Reaktif</summary>

**Brief:** Tujuan: pembaca dapat menghitung bagian kapasitas transformator yang habis mengangkut daya reaktif. Cakupan: konsep bahwa S transformator terbagi menjadi P berguna dan Q yang hanya bolak-balik sesuai segitiga daya Buku 5 Bab 6, perhitungan kapasitas terpakai oleh Q sebagai selisih S dan P atau langsung dari Q, contoh transformator 100 kVA melayani beban cos φ 0,7 yaitu P = 70 kW dan Q = 71,4 kvar sehingga lebih dari separuh kapasitasnya sibuk mengangkut reaktif, tafsiran bahwa koreksi ke 0,95 menurunkan Q menjadi sekitar 23 kvar dan membebaskan kapasitas, dan latihan menghitung pembagian kapasitas tiga transformator berbeda cos φ beban. Kedalaman: tiga latihan pembagian kapasitas dengan tafsiran satu kalimat per kasus. Notasi: S kVA; P kW; Q kvar bertanda positif untuk tertinggal; pembagian dinyatakan persen kapasitas. Asumsi dan batas: transformator ideal tanpa rugi; pembebanan nyata dibatasi juga oleh suhu dan rugi yang menjadi Buku 9 dan berkas Transformator. Kesalahan umum: menjumlahkan P beban baru ke kapasitas kVA tersisa tanpa menghitung cos φ gabungannya. Keterkaitan: memakai Buku 5 Bab 5 subbab C dan Bab 6; kapasitas terbebasa dihitung subbab C dan E; pembebanan transformator nyata menjadi Buku 9.

</details>

<details>
<summary>C. Penurunan Jumlah Beban Baru yang Dapat Dilayani</summary>

**Brief:** Tujuan: pembaca dapat menghitung berapa beban tambahan yang gagal dilayani akibat kapasitas termakan daya reaktif. Cakupan: konsep bahwa kapasitas arus yang tersisa menentukan beban baru yang dapat disambung, contoh kuantitatif transformator 100 kVA yang sudah melayani 70 kW pada cos φ 0,7 lalu dihitung sisa kapasitas arusnya, perhitungan beban baru maksimum yang dapat masuk sebelum koreksi dan sesudah koreksi ke 0,95 dengan P beban lama tetap, selisihnya sebagai kapasitas terbebas dalam kW layanan baru, dan latihan menghitung kapasitas layanan baru tiga kasus. Kedalaman: satu contoh sebelum-sesudah penuh dan tiga latihan mandiri. Notasi: kapasitas dalam kVA dan padanan kW pada cos φ beban baru yang dinyatakan; arus ampere sebagai besaran pembatas fisik; selisih dinyatakan kW dan persen. Asumsi dan batas: beban baru diasumsikan bercos φ sama dengan beban lama kecuali dinyatakan; perhitungan arus tiga fasa milik Buku 10. Kesalahan umum: menolak permohonan penyambungan beban baru padahal koreksi faktor daya dapat membebaskan kapasitas tanpa membeli transformator baru. Keterkaitan: memakai subbab A dan B; kapasitas terbebasa ini menjadi komponen manfaat ekonomi Bab 12 dan studi kasus Bab 15 subbab D.

</details>

<details>
<summary>D. Hubungan Kuantitatif I = P/(V cos φ) dan Pemakaiannya</summary>

**Brief:** Tujuan: pembaca dapat memakai rumus arus sebagai alat kerja harian perhitungan faktor daya dalam tiga arah. Cakupan: susunan pertama menghitung arus dari P, V, dan cos φ, susunan kedua menghitung cos φ dari P, V, dan I hasil pengukuran, susunan ketiga menghitung P dari V, I, dan cos φ, contoh tiap susunan pada kasus beban 22 kW Bab 1 subbab E, penegasan bahwa susunan kedua adalah cara lapangan menentukan faktor daya dari data meter, dan latihan menyelesaikan enam soal tiga susunan. Kedalaman: enam latihan lintas susunan dengan kunci. Notasi: P watt; V volt; I ampere; cos φ tiga desimal pada hasil ukur; satuan konsisten per susunan. Asumsi dan batas: rumus satu fasa sinusoidal; tiga fasa memakai √3 V_L I_L yang menjadi Buku 10 Bab 5 dan pola pemakaiannya sama. Kesalahan umum: memakai susunan kedua pada data alat yang mengukur S langsung lalu melaporkan cos φ = P/S tanpa memeriksa satuannya kW terhadap kVA. Keterkaitan: memakai Bab 1 subbab B dan Buku 5 Bab 7 subbab E; susunan kedua menjadi alat ukur cos φ lapangan pada Bab 7 subbab A dan Buku 12 Bab 6.

</details>

<details>
<summary>E. Contoh Perhitungan Kapasitas Terbebas setelah Perbaikan dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan kapasitas terbebas lengkap sebagai bahan keputusan investasi. Cakupan: kasus pabrik kecil dengan transformator 160 kVA melayani beban 100 kW pada cos φ 0,72 tertinggal; perhitungan S terpakai sekitar 139 kVA dan sisa kapasitas sekitar 21 kVA; rencana penambahan mesin 30 kW yang tidak muat; perhitungan koreksi ke 0,95 yang menurunkan Q dari sekitar 105 kvar ke sekitar 33 kvar sehingga S terpakai turun ke sekitar 105 kVA; kapasitas terbebas sekitar 55 kVA yang kini memuat mesin baru; dan simpulan bahwa koreksi menunda investasi transformator baru. Kedalaman: satu kasus penuh enam langkah dengan perbandingan sebelum-sesudah. Notasi: S dan Q dalam kVA dan kvar; P kW; kapasitas terbebas dinyatakan kVA dan padanan kW layanan; angka dibulatkan wajar dua desimal. Asumsi dan batas: beban baru diasumsikan bercos φ 0,85 dan diperhitungkan dalam kapasitas; perhitungan rinci pembebanan transformator termasuk suhu milik Buku 9 dan praktik perlu verifikasi panduan pembebanan pabrikan. Kesalahan umum: menghitung kapasitas terbebas dari selisih cos φ langsung tanpa melalui S dan Q. Keterkaitan: memakai subbab B dan C serta segitiga Buku 5 Bab 6; angka koreksi ini dihitung kapasitornya pada Bab 5 dan dievaluasi ekonominya Bab 12 dan Bab 15.

</details>

</details>

<details>
<summary><strong>Bab 3: Rugi I²R pada Penghantar akibat Arus Reaktif</strong></summary>

**Fokus bab:** Mengkuantifikasi rugi tembaga yang ditimbulkan arus reaktif dan penghematannya setelah koreksi.

**Capaian bab:** Pembaca mampu menghitung rugi sebelum dan sesudah koreksi, menyatakan indikator persen rugi, dan menghitung penghematan energi.

**Batas bab:** Rugi I²R penghantar; rugi inti transformator dan rugi korona di luar cakupan; susut sistem utilitas milik berkas Sistem Tenaga Listrik.

<details>
<summary>A. Mekanisme Rugi Tembaga pada Penghantar Saluran</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mekanisme fisis rugi tembaga dan mengapa arus reaktif ikut membayarnya. Cakupan: penjelasan bahwa setiap arus yang mengalir pada resistansi penghantar menghasilkan panas I²R tanpa membedakan asal fasanya, penegasan bahwa penghantar tidak tahu mana arus berguna dan mana arus reaktif sehingga keduanya menyumbang rugi, identifikasi lokasi rugi yaitu penghantar layanan, belitan transformator, dan penyulang, contoh menghitung rugi pada satu segmen penghantar berarus campuran, dan latihan menghitung rugi tiga segmen berbeda arus dan resistansi. Kedalaman: tiga latihan perhitungan rugi dengan penjelasan mekanisme dua paragraf. Notasi: R ohm per segmen; I ampere efektif total; rugi watt dan kW; lokasi rugi dinomori dari beban ke sumber. Asumsi dan batas: R dianggap konstan terhadap suhu untuk latihan; kenaikan R tembaga dengan suhu disinggung sebagai koreksi kecil yang rinciannya milik lembar data dan Buku 3 Bab 14. Kesalahan umum: menghitung rugi hanya dari arus aktif P/V padahal yang mengalir adalah arus total. Keterkaitan: memakai arus Bab 1 subbab B dan hukum pemanasan Buku 1 Bab 13; pertumbuhan kuadratnya subbab B dan perbandingan sebelum-sesudah subbab C.

</details>

<details>
<summary>B. Rugi yang Tumbuh dengan Kuadrat Arus dan Konsekuensinya</summary>

**Brief:** Tujuan: pembaca dapat memanfaatkan sifat kuadratik rugi untuk menaksir dampak perubahan faktor daya secara cepat. Cakupan: pernyataan bahwa rugi berbanding kuadrat arus sehingga membandingkan dua keadaan cukup dengan kuadrat perbandingan arusnya, pemakaian faktor pembesaran 1/cos φ dari Bab 2 subbab A sehingga rugi membesar sebanding 1/cos²φ, contoh taksiran cepat bahwa penurunan cos φ dari 0,95 ke 0,7 memperbesar rugi penghantar sekitar 1,85 kali, konsekuensi bahwa perbaikan kecil cos φ di daerah tinggi memberi penghematan rugi yang tidak proporsional besarnya, dan latihan menaksir rasio rugi empat perubahan faktor daya. Kedalaman: empat latihan taksiran rasio dengan satu konfirmasi perhitungan eksak. Notasi: rasio rugi tak bersatuan; 1/cos²φ dinyatakan sebagai faktor kuadrat; persen kenaikan rugi dilaporkan. Asumsi dan batas: taksiran mengandaikan P, V, dan R tetap; perubahan beban aktif menuntut perhitungan ulang penuh. Kesalahan umum: menaksir penghematan linier terhadap kenaikan cos φ padahal hubungannya kuadratik terbalik. Keterkaitan: memakai Bab 2 subbab A dan Bab 3 subbab A; taksiran kuadrat ini menjadi alat argumen ekonomi Bab 12 dan pemeriksaan cepat Bab 15 subbab D.

</details>

<details>
<summary>C. Menghitung Rugi sebelum dan sesudah Perbaikan Faktor Daya</summary>

**Brief:** Tujuan: pembaca dapat menghitung pasangan rugi sebelum dan sesudah koreksi beserta selisih penghematannya. Cakupan: prosedur menghitung arus awal dari P dan cos φ awal, arus akhir dari cos φ tujuan, rugi awal dan akhir melalui I²R pada resistansi rantai yang dinyatakan, selisih sebagai penghematan daya dalam watt dan energi dalam kWh per periode, contoh kasus Bab 1 subbab E dengan R = 0,3 ohm yang rugi awalnya sekitar 6,1 kW turun ke sekitar 3,3 kW sehingga hemat sekitar 2,8 kW, dan latihan menghitung pasangan rugi tiga kasus. Kedalaman: satu contoh penuh dan tiga latihan mandiri. Notasi: rugi watt dan kW; penghematan dinyatakan kW dan persen terhadap rugi awal; R rantai dinyatakan titik batasnya dari mana ke mana. Asumsi dan batas: penghematan dihitung pada P beban tetap; bila koreksi disertai perubahan beban, perhitungan wajib diulang per keadaan. Kesalahan umum: mengklaim seluruh rugi awal hilang padahal koreksi ke 0,95 pun masih menyisakan arus dan rugi. Keterkaitan: memakai subbab A dan B serta arus Bab 2 subbab D; penghematan kW ini menjadi energi kWh pada subbab penghematan Bab 12 subbab B.

</details>

<details>
<summary>D. Persentase Rugi terhadap Daya Terkirim sebagai Indikator</summary>

**Brief:** Tujuan: pembaca dapat memakai indikator persen rugi untuk menilai kesehatan penyaluran dan membandingkan kasus. Cakupan: definisi indikator sebagai rugi dibagi daya terkirim kali seratus persen, contoh menghitung indikator untuk kasus subbab C yaitu sekitar 27,7 persen sebelum koreksi terhadap 15 persen sesudah yang keduanya tinggi karena R contoh besar, angka pembanding bahwa distribusi nyata yang sehat beroperasi pada persen rugi jauh lebih kecil dan angka pastinya bervariasi per sistem yang perlu verifikasi data utilitas setempat, pemakaian indikator untuk membandingkan beberapa penyulang atau periode, dan latihan menghitung indikator empat kasus. Kedalaman: empat latihan indikator dengan satu pembahasan pembanding. Notasi: persen rugi dua desimal; daya terkirim adalah P beban ditambah rugi atau P di pangkal yang dinyatakan pilihannya; perbandingan antar kasus memakai definisi yang sama. Asumsi dan batas: angka contoh sengaja besar agar efek terlihat; kesimpulan untuk sistem nyata menuntut data R dan beban sebenarnya. Kesalahan umum: membandingkan indikator antar sistem dengan definisi pembilang atau penyebut berbeda. Keterkaitan: memakai subbab C; indikator ini menjadi metrik laporan pada Bab 12 dan Bab 15 serta metrik susut pada berkas Sistem Tenaga Listrik.

</details>

<details>
<summary>E. Contoh Perhitungan Penghematan Rugi dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan penghematan rugi lengkap sampai nilai energi dan uang tahunan. Cakupan: kasus pabrik Bab 2 subbab E dengan beban 100 kW cos φ 0,72 dikoreksi ke 0,95; arus sebelum sekitar 630 ampere dan sesudah sekitar 476 ampere pada 220 volt satu fasa ekuivalen per fasa; resistansi rantai layanan 0,05 ohm; rugi sebelum sekitar 19,8 kW dan sesudah sekitar 11,3 kW; penghematan 8,5 kW; energi tahunan dengan 6000 jam operasi sekitar 51.000 kWh; nilai uang dengan tarif contoh rupiah per kWh yang perlu verifikasi; dan simpulan kelayakan sebagai pintu evaluasi Bab 12. Kedalaman: satu kasus penuh tujuh langkah dengan satuan tiap angka. Notasi: arus ampere; rugi dan hemat kW; energi kWh; jam operasi per tahun; tarif rupiah contoh ditandai. Asumsi dan batas: resistansi 0,05 ohm adalah angka contoh untuk layanan besar satu fasa ekuivalen; sistem tiga fasa nyata dihitung per fasa dengan pola sama dan totalnya menjadi Buku 10; jam operasi dianggap seragam. Kesalahan umum: mengalikan penghematan kW dengan 8760 jam padahal jam operasi beban lebih kecil. Keterkaitan: merangkum Bab 1 sampai Bab 3; angka penghematan ini menjadi masukan waktu balik modal Bab 12 subbab D dan studi kasus Bab 15 subbab D dan E.

</details>

</details>

<details>
<summary><strong>Bab 4: Prinsip Kerja Koreksi Kapasitor Paralel</strong></summary>

**Fokus bab:** Menetapkan prinsip kompensasi daya reaktif oleh kapasitor paralel beserta efeknya pada arus dan segitiga daya.

**Capaian bab:** Pembaca mampu menjelaskan prinsip kompensasi Q, menggambarkan skema pemasangan, dan menunjukkan efek koreksi pada arus saluran.

**Batas bab:** Prinsip dan gambaran skema; perhitungan kapasitansi milik Bab 5; titik pemasangan rinci milik Bab 6.

<details>
<summary>A. Kapasitor sebagai Sumber Daya Reaktif Lokal bagi Beban Induktif</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan prinsip kompensasi dari sudut pandang pertukaran energi lokal. Cakupan: pengulangan singkat bahwa beban induktif meminjam energi medan dari jaringan tiap setengah periode sesuai Buku 5 Bab 9 dan kapasitor justru menyimpan energi saat tegangan memuncak sesuai Buku 5 Bab 10, kunci prinsip bahwa siklus energi keduanya berselisih seperempat periode sehingga energi yang dibutuhkan induktor dapat dipasok kapasitor di sebelahnya, gambaran bahwa jaringan di hulu hanya perlu memasok selisihnya, istilah kompensasi reaktif atau penyediaan Q lokal yang didefinisikan pada kemunculan pertama, dan latihan menjelaskan prinsip dalam tiga kalimat untuk dua konfigurasi berbeda. Kedalaman: dua latihan penjelasan singkat dengan satu gambaran urutan siklus energi. Notasi: Q_L var positif dan Q_C var negatif sesuai konvensi Buku 5 Bab 4 subbab C; selisih Q netto sebagai yang ditarik dari jaringan. Asumsi dan batas: gambaran mengandaikan kapasitor terpasang dekat beban induktif; pemasangan jauh mengurangi manfaat lokalnya yang menjadi pertimbangan Bab 6 subbab A. Kesalahan umum: membayangkan kapasitor menghasilkan energi baru padahal ia hanya mempertukarkan energi medan secara lokal. Keterkaitan: memakai Buku 5 Bab 9 subbab C dan Bab 10 subbab D; kompensasi aljabarnya subbab B dan ukuran kapasitornya Bab 5.

</details>

<details>
<summary>B. Kompensasi Q Beban oleh Q Kapasitor secara Aljabar</summary>

**Brief:** Tujuan: pembaca dapat menghitung kompensasi sebagai penjumlahan aljabar daya reaktif bertanda. Cakupan: penulisan Q_netto = Q_L + Q_C dengan Q_C negatif sehingga kompensasi adalah pengurangan besar, contoh beban Q_L = 105 kvar dikompensasi kapasitor Q_C = −72 kvar sehingga Q_netto = 33 kvar, perhitungan cos φ baru dari P dan Q_netto melalui segitiga daya Buku 5 Bab 6, penegasan bahwa P beban tidak berubah oleh kapasitor ideal sehingga perbaikan cos φ seluruhnya dari sisi Q, dan latihan menghitung Q_netto dan cos φ baru empat kasus kompensasi. Kedalaman: empat latihan dengan perhitungan cos φ hasil per kasus. Notasi: Q kvar bertanda; P kW tetap; cos φ hasil tiga desimal dengan sifat tertinggal atau mendahului bila Q_netto negatif. Asumsi dan batas: kapasitor ideal tanpa rugi; kasus Q_netto negatif berarti koreksi berlebih yang risikonya menjadi Bab 8. Kesalahan umum: mengurangi besar Q tanpa tanda lalu melaporkan cos φ baru tanpa sifat. Keterkaitan: memakai tanda Q Buku 5 Bab 4 subbab C dan segitiga Bab 6; perhitungan target Q_C dari cos φ tujuan menjadi Bab 5 subbab A dan Bab 7 subbab B.

</details>

<details>
<summary>C. Skema Pemasangan Kapasitor Paralel terhadap Beban</summary>

**Brief:** Tujuan: pembaca dapat menggambarkan secara verbal skema pemasangan kapasitor paralel beserta titik sambungnya. Cakupan: deskripsi skema dasar yaitu bank kapasitor disambung paralel dengan beban di sisi yang sama terhadap titik pengukuran, posisi pengaman dan sakelar bank di antara titik sambung dan kapasitor, posisi titik pengukuran energi yang tetap di hulu sehingga melihat hasil kompensasi, variasi penempatan di terminal beban langsung, di panel kelompok, atau terpusat di panel utama sebagai pratinjau pilihan Bab 6, deskripsi memakai kalimat karena gambar kerja menjadi Buku 12 dan praktik instalasi, dan latihan menyusun deskripsi skema untuk dua variasi penempatan. Kedalaman: dua latihan deskripsi skema dengan penyebutan urutan komponen dari sumber ke kapasitor. Notasi: komponen dinamai konsisten yaitu pengaman, sakelar atau kontaktor, bank kapasitor, dan resistansi pelepasan muatan yang terakhir disebut sebagai pratinjau Bab 13; titik pengukuran dinyatakan relatif terhadap bank. Asumsi dan batas: skema konseptual satu fasa; skema tiga fasa dengan bank delta atau bintang menjadi Buku 10 dan praktik instalasi. Kesalahan umum: menempatkan titik pengukuran di hilir bank sehingga energi kapasitor ikut terukur sebagai beban. Keterkaitan: memakai prinsip subbab A dan B; pilihan titik pemasangan rinci Bab 6 subbab A dan perlengkapan penyertanya Bab 6 subbab C serta Bab 13.

</details>

<details>
<summary>D. Efek Koreksi terhadap Arus Saluran di Hulu Titik Pemasangan</summary>

**Brief:** Tujuan: pembaca dapat menunjukkan dan menghitung efek koreksi pada arus saluran dan membedakannya dari arus beban. Cakupan: penjelasan bahwa arus beban sendiri tidak berubah karena tegangan dan impedansinya tetap, arus saluran di hulu bank yang mengecil karena komponen reaktifnya kini dipasok lokal, contoh menghitung arus saluran kasus subbab B dari 630 ampere turun ke sekitar 476 ampere sementara arus cabang beban tetap, penegasan bahwa manfaat koreksi dinikmati rangkaian di hulu titik pasang yaitu penghantar, pengaman, dan transformator, konsekuensi bahwa koreksi di hilir suatu segmen tidak meringankan segmen di hilir titik pasang, dan latihan menghitung arus hulu tiga konfigurasi penempatan. Kedalaman: tiga latihan konfigurasi dengan pernyataan segmen mana yang diuntungkan tiap kasus. Notasi: arus saluran dan arus beban dibedakan lambang I_s dan I_b; sudut arus saluran mengecil mendekati nol dinyatakan derajat. Asumsi dan batas: perhitungan mengandaikan tegangan titik beban tetap; pada kenyataan kenaikan tegangan kecil terjadi akibat turunnya jatuh tegangan dan efek orde kedua ini dicatat tanpa dihitung. Kesalahan umum: mengklaim arus motor turun setelah koreksi padahal yang turun adalah arus saluran hulunya. Keterkaitan: memakai arus Bab 1 subbab B dan Bab 2 subbab D; pilihan titik pasang agar segmen target diuntungkan menjadi Bab 6 subbab A dan verifikasi hasilnya Bab 15 subbab D.

</details>

<details>
<summary>E. Gambaran Perbaikan Segitiga Daya sebelum dan sesudah Koreksi</summary>

**Brief:** Tujuan: pembaca dapat menggambarkan dan membaca transformasi segitiga daya akibat koreksi kapasitor. Cakupan: sketsa verbal segitiga sebelum koreksi dengan P tetap dan Q_L besar sehingga S panjang dan φ lebar, sketsa sesudah koreksi dengan Q_netto kecil sehingga S memendek mendekati P dan φ menyempit, vektor Q_C yang digambar ke bawah melawan Q_L sebagai visualisasi kompensasi, hubungan pengecilan S dengan pembebasan kapasitas Bab 2 dan pengecilan arus subbab D, dan latihan menggambar pasangan segitiga tiga kasus berbeda tingkat kompensasi. Kedalaman: tiga latihan gambar pasangan segitiga berskala. Notasi: P kW mendatar; Q kvar tegak bertanda; S kVA miring; φ derajat; skala dinyatakan kvar per sentimeter. Asumsi dan batas: gambar pasangan wajib memakai skala sama agar pengecilan S terlihat proporsional; kasus kompensasi berlebih membuat Q_netto negatif dan segitiga mencerminkan yang menjadi Bab 8. Kesalahan umum: menggambar S mengecil dengan P ikut mengecil padahal P beban tetap. Keterkaitan: memakai segitiga daya Buku 5 Bab 6 subbab A dan D; pasangan segitiga ini menjadi alat laporan Bab 7 subbab E dan Bab 15 subbab F.

</details>

</details>

<details>
<summary><strong>Bab 5: Menghitung Kapasitansi Koreksi dari Daya Reaktif yang Dikompensasi</strong></summary>

**Fokus bab:** Menghitung besar kapasitor koreksi dari target kompensasi dengan rumus yang diturunkan dan satuan tertib.

**Capaian bab:** Pembaca mampu menghitung Q_c target, menurunkan dan memakai C = Q_c/(ωV²), memilih tegangan nominal, dan mengonversi ke farad.

**Batas bab:** Kapasitansi satu fasa sinusoidal 50 Hz; bank tiga fasa dan sambungan delta milik Buku 10; harmonisa pada kapasitor milik Bab 11.

<details>
<summary>A. Menghitung Q_c Target dari Selisih Faktor Daya Awal dan Tujuan</summary>

**Brief:** Tujuan: pembaca dapat menghitung daya reaktif kompensasi yang dibutuhkan dari dua faktor daya. Cakupan: penurunan Q_c = P(tan φ₁ − tan φ₂) dari selisih dua segitiga daya dengan φ₁ kondisi awal dan φ₂ kondisi tujuan, contoh menghitung Q_c beban 100 kW dari cos φ 0,72 ke 0,95 yaitu 100 × (0,96 − 0,33) sekitar 63 kvar dengan tan dari cos melalui identitas tan φ = √(1 − cos²φ)/cos φ, pemeriksaan hasil melalui Q_L awal dikurangi Q_netto akhir sebagai jalur kedua, catatan bahwa P yang dipakai adalah daya aktif total yang akan dikompensasi, dan latihan menghitung Q_c empat pasang faktor daya. Kedalaman: satu contoh dua jalur dan empat latihan mandiri. Notasi: cos φ₁ dan cos φ₂ dua desimal; tan φ tiga desimal dari identitas; Q_c kvar positif sebagai besar kompensasi; P kW. Asumsi dan batas: rumus mengandaikan P tetap selama koreksi; beban yang berubah-ubah menuntut koreksi bertahap Bab 10. Kesalahan umum: memakai selisih cos φ langsung alih-alih selisih tan φ sehingga Q_c salah. Keterkaitan: memakai segitiga Buku 5 Bab 6 dan Bab 4 subbab B buku ini; Q_c hasil menjadi masukan rumus kapasitansi subbab B dan pemilihan bank Bab 10.

</details>

<details>
<summary>B. Rumus C = Q_c/(ωV²) dan Penurunannya dari Q = V²ωC</summary>

**Brief:** Tujuan: pembaca dapat menurunkan sendiri rumus kapasitansi koreksi sehingga memakainya dengan paham. Cakupan: titik tolak daya reaktif kapasitor |Q_C| = V²ωC dari Buku 5 Bab 10 subbab B, penyusunan ulang menjadi C = Q_c/(ωV²) dengan Q_c dalam var, V volt kerja kapasitor, dan ω = 2πf, contoh menghitung C untuk Q_c = 63 kvar pada 220 volt 50 Hz yaitu sekitar 4135 µF, penegasan bahwa V dalam rumus adalah tegangan titik pemasangan bukan tegangan nominal sistem bila berbeda, dan latihan menghitung C tiga target kompensasi. Kedalaman: satu contoh penurunan dan perhitungan penuh diikuti tiga latihan. Notasi: C farad dan mikrofarad hasil konversi; ω rad/s; V volt efektif; Q_c var sebelum masuk rumus dengan konversi kvar ke var eksplisit. Asumsi dan batas: rumus satu fasa; bank tiga fasa dengan sambungan bintang atau delta memiliki tegangan kerja per kapasitor berbeda dan menjadi Buku 10. Kesalahan umum: memasukkan Q_c dalam kvar tanpa konversi ke var sehingga C salah seribu kali. Keterkaitan: memakai Buku 5 Bab 10 subbab B dan konversi satuan Buku 3 Bab 13 subbab C; hasil C dipilih tegangan nominalnya subbab C dan direalisasikan bertahap Bab 10.

</details>

<details>
<summary>C. Pemilihan Tegangan Kerja Nominal Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat memilih tegangan nominal kapasitor koreksi yang aman terhadap kondisi operasi. Cakupan: aturan bahwa tegangan nominal kapasitor wajib sekurang-kurangnya sama dengan tegangan titik pemasangan termasuk kemungkinan kenaikannya, pertimbangan kenaikan tegangan akibat efek koreksi sendiri dan variasi tegangan jaringan, praktik memilih kelas tegangan satu tingkat di atas nominal misalnya 230 volt atau 250 volt untuk jaringan 220 volt sebagai gambaran yang perlu verifikasi katalog pabrikan, konsekuensi pemilihan tegangan nominal lebih tinggi yaitu kapasitansi efektif turun pada tegangan kerja sehingga keluaran var-nya perlu dihitung ulang, dan latihan memilih tegangan nominal tiga kasus titik pemasangan. Kedalaman: tiga latihan pemilihan dengan satu perhitungan ulang keluaran var akibat kelas tegangan lebih tinggi. Notasi: tegangan nominal dan tegangan kerja dalam volt; keluaran var aktual dihitung dengan (V kerja/V nominal)² kali var ternama sebagai hubungan kuadrat yang dinyatakan eksplisit. Asumsi dan batas: kelas tegangan baku mengikuti katalog pabrikan yang perlu verifikasi; perhitungan derasi tegangan lebih rinci menjadi lembar data dan Buku 3 Bab 14 subbab D. Kesalahan umum: memasang kapasitor bernominal tepat 220 volt pada titik yang tegangannya sering naik sehingga umur kapasitor pendek. Keterkaitan: memakai subbab B dan sifat kapasitor Buku 3 Bab 14 subbab B; pemilihan ini menjadi bagian spesifikasi bank Bab 10 dan Bab 15 subbab F.

</details>

<details>
<summary>D. Konversi Q_c dalam Var menjadi Kapasitansi dalam Farad</summary>

**Brief:** Tujuan: pembaca dapat melaksanakan rantai konversi satuan kompensasi tanpa galat orde besar. Cakupan: rantai konversi berurutan yaitu kvar ke var kali 10³, hasil farad ke mikrofarad kali 10⁶, penulisan contoh numerik penuh 63 kvar menjadi 63.000 var lalu C = 63.000/(100π × 220²) sekitar 0,004135 F yaitu 4135 µF, pemeriksaan dimensi satuan var dibagi radian per sekon kali volt kuadrat menghasilkan farad, praktik menyatakan hasil dalam mikrofarad untuk komunikasi teknisi dan dalam kvar untuk komunikasi perencana, dan latihan mengonversi empat pasangan Q_c dan C. Kedalaman: empat latihan konversi dengan satu pemeriksaan dimensi eksplisit. Notasi: faktor 10³ dan 10⁶ ditulis eksplisit tiap konversi; ω = 100π rad/s pada 50 Hz; hasil dua bentuk farad dan mikrofarad. Asumsi dan batas: konversi mengandaikan frekuensi 50 Hz; pada 60 Hz kapasitansi untuk Q_c sama lebih kecil dan perhitungannya tinggal mengganti ω. Kesalahan umum: melaporkan kapasitansi dalam farad mentah 0,004135 tanpa bentuk mikrofarad sehingga sulit dicocokkan ke katalog. Keterkaitan: memakai disiplin satuan Buku 3 Bab 13 subbab C; hasil konversi menjadi spesifikasi bank Bab 10 subbab E dan studi kasus Bab 15 subbab B.

</details>

<details>
<summary>E. Contoh Lengkap Perhitungan Kapasitansi 50 Hz dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan kapasitor koreksi lengkap dari data beban sampai spesifikasi komponen. Cakupan: kasus bengkel 22 kW cos φ 0,77 tertinggal pada 220 volt 50 Hz dengan target 0,95; perhitungan P dan Q awal; perhitungan Q_c sekitar 11 kvar melalui selisih tan; perhitungan C sekitar 720 µF melalui rumus subbab B; pemilihan tegangan nominal kelas 250 volt dan perhitungan ulang keluaran var pada 220 volt kerja sekitar 8,5 kvar sehingga perlu penyesuaian langkah atau menerima keluaran lebih kecil; perhitungan arus kapasitor sekitar 38,6 ampere mendahului pada tegangan kerja; dan simpulan spesifikasi bank untuk Bab 10. Kedalaman: satu kasus penuh tujuh langkah dengan keputusan tegangan nominal dan arus kapasitor. Notasi: Q_c var dan kvar; C mikrofarad; arus kapasitor ampere dengan sifat mendahului; tegangan nominal dan kerja dibedakan tegas. Asumsi dan batas: kasus satu fasa pedagogis; arus kapasitor 38 ampere menuntut pengaman dan penghantar cabang sendiri yang rinciannya Bab 6 subbab C; kata kunci spesifikasi disusun untuk bank bertahap Bab 10. Kesalahan umum: mengabaikan efek pemilihan kelas tegangan lebih tinggi sehingga bank terkirim menghasilkan var lebih kecil daripada rencana. Keterkaitan: merangkum Bab 4 dan Bab 5; spesifikasi ini menjadi masukan konfigurasi bank Bab 10 subbab E, pemeriksaan resonansi Bab 9, dan studi kasus Bab 15 subbab B.

</details>

</details>
<details>
<summary><strong>Bab 6: Pemasangan Kapasitor Paralel pada Terminal Beban</strong></summary>

**Fokus bab:** Memilih titik pemasangan dan perlengkapan penyerta bank kapasitor beserta gambaran arus inrush dan keselamatannya.

**Capaian bab:** Pembaca mampu memilih pola pemasangan terpusat, kelompok, atau per beban dengan alasan teknis, serta menyebut perlengkapan wajib penyerta bank.

**Batas bab:** Pemilihan titik dan perlengkapan secara konsep; prosedur keselamatan rinci milik Bab 13 dan berkas Keselamatan Kerja Kelistrikan; kendali otomatis milik Bab 10.

<details>
<summary>A. Memilih Titik Pemasangan: Terpusat, per Kelompok, atau per Beban</summary>

**Brief:** Tujuan: pembaca dapat memilih pola pemasangan bank kapasitor sesuai struktur beban dan jaringan. Cakupan: tiga pola yaitu terpusat di panel utama dengan satu bank untuk seluruh beban, per kelompok di panel cabang untuk beberapa beban sejenis, dan per beban langsung di terminal motor besar, kriteria pemilihan yaitu sebaran beban, faktor pemakaian beban yang berubah-ubah, panjang penghantar cabang, dan biaya, kelebihan pola terpusat yaitu satu titik kendali dan investasi lebih kecil serta kelemahannya yaitu rugi cabang hilir tidak terkoreksi, kelebihan pola per beban yaitu kompensasi paling tepat dan dapat ikut tersakelar bersama motor serta kelemahannya yaitu biaya per kvar lebih tinggi, dan latihan memilih pola untuk tiga denah beban. Kedalaman: tiga latihan pemilihan pola dengan alasan dua kriteria per kasus. Notasi: pola dinamai konsisten terpusat, kelompok, dan per beban; titik pemasangan dinyatakan relatif terhadap titik pengukuran dan segmen penghantar. Asumsi dan batas: pemilihan bersifat teknis-ekonomi konseptual; perhitungan rinci per segmen memakai alat Bab 3 dan detail instalasi milik praktik dan Buku 10. Kesalahan umum: memasang terpusat lalu mengharapkan rugi penghantar cabang panjang ikut turun padahal koreksi hanya meringankan hulu titik pasang. Keterkaitan: memakai efek hulu Bab 4 subbab D; arus inrush dan perlengkapan subbab B dan C; pola per beban motor menjadi praktik lazim yang rinciannya perlu verifikasi panduan pabrikan.

</details>

<details>
<summary>B. Pertimbangan Arus Inrush saat Kapasitor Pertama Kali Ditegangi</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan arus inrush kapasitor dan menyebut cara membatasinya secara konsep. Cakupan: mekanisme inrush yaitu kapasitor kosong muatan tampak sebagai hubung singkat sesaat saat disakelar sehingga arus puncak awal dibatasi hanya oleh impedansi loop yang sangat kecil, orde arus inrush yang dapat mencapai puluhan kali arus nominal kapasitor sebagai gambaran kualitatif yang perlu verifikasi perhitungan loop nyata, dampak pada kontak sakelar yaitu keausan dan kemungkinan las titik kontak, cara pembatasan konseptual yaitu reaktor seri, resistansi pratumpuk, atau sakelar khusus kapasitor, kaitan dengan penumpukan saat bank bertahap menyala berurutan sebagai pratinjau Bab 10, dan latihan menyebutkan dua cara pembatasan untuk tiga kasus pemasangan. Kedalaman: tiga latihan penyebutan cara dengan penjelasan mekanisme satu paragraf. Notasi: arus inrush dinyatakan sebagai kelipatan arus nominal tanpa angka pasti karena bergantung impedansi loop; impedansi loop disebut sebagai penentu besarnya. Asumsi dan batas: perhitungan puncak inrush menuntut data impedansi loop dan titik sakelar yang rinciannya milik praktik instalasi dan berkas Elektronika Daya untuk sakelar statis; di sini cukup kesadaran adanya fenomena dan arah penanganannya. Kesalahan umum: menyakelar bank besar dengan kontaktor umum tanpa pertimbangan inrush sehingga kontak cepat rusak. Keterkaitan: memakai sifat kapasitor Buku 5 Bab 10 dan penyalaan Buku 1 Bab 14 konsep transien singkat; reaktor pembatas menjadi pintu reaktor detuned Buku 11 Bab 13 dan bank bertahap Bab 10 buku ini.

</details>

<details>
<summary>C. Perlengkapan Penyerta: Pengaman, Sakelar, dan Resistansi Pelepasan Muatan</summary>

**Brief:** Tujuan: pembaca dapat menyebutkan dan menjelaskan fungsi tiap perlengkapan wajib penyerta bank kapasitor. Cakupan: senarai perlengkapan yaitu pengaman arus lebih dedicated untuk bank karena arus kapasitor mendahului dan peka terhadap inrush dan harmonisa, sakelar atau kontaktor kelas kapasitor, resistansi pelepasan muatan untuk menurunkan tegangan sisa setelah diputus, pengendali bila bank bertahap sesuai Bab 10, dan penghantar bercukup arus dengan kelonggaran, penjelasan fungsi satu kalimat per perlengkapan, penegasan bahwa nilai setelan dan pemilihan tipe rinci mengikuti standar instalasi dan katalog yang perlu verifikasi, dan latihan melengkapi daftar perlengkapan untuk dua skema pemasangan. Kedalaman: dua latihan kelengkapan daftar dengan fungsi per butir. Notasi: perlengkapan dinamai konsisten; istilah dedicated diganti khusus pada penulisan yaitu pengaman khusus bank; kelas kapasitor sebagai penanda kontaktor disebut eksplisit. Asumsi dan batas: daftar bersifat konseptual minimum; persyaratan instalasi resmi setempat wajib dirujuk dan perlu verifikasi standar yang berlaku. Kesalahan umum: memakai pengaman umum tanpa memperhitungkan arus nominal kapasitor dan inrush sehingga pengaman trip nuisance atau sebaliknya kurang melindungi. Keterkaitan: memakai arus kapasitor Bab 5 subbab E; resistansi pelepasan menjadi topik keselamatan Bab 13 subbab B dan pengendali menjadi Bab 10.

</details>

<details>
<summary>D. Gambaran Aspek Keselamatan Pelepasan Muatan (rujukan berkas Keselamatan Kerja Kelistrikan)</summary>

**Brief:** Tujuan: pembaca dapat menyadari bahaya energi tersimpan kapasitor koreksi dan mengetahui di mana prosedur rincinya. Cakupan: pernyataan bahaya bahwa bank kapasitor menyimpan energi yang dapat mempertahankan tegangan berbahaya beberapa saat setelah diputus dari sumber, gambaran bahwa energi tersimpan W = ½CV² per unit dapat berupa joule yang cukup menimbulkan kejutan berbahaya, rujukan tegas bahwa prosedur rinci pelepasan muatan, waktu tunggu, alat ukur verifikasi, dan alat pelindung diri milik berkas Keselamatan Kerja Kelistrikan, ringkasan tiga prinsip minimum yaitu anggap selalu bertegangan, tunggu waktu pelepasan, dan verifikasi dengan alat sebelum menyentuh, dan latihan mengurutkan tiga prinsip menjadi prosedur mini. Kedalaman: satu latihan pengurutan dengan penjelasan bahaya dua paragraf. Notasi: W joule; C farad; V volt; waktu tunggu disebut tanpa angka pasti karena bergantung resistansi pelepasan yang dihitung Bab 13 subbab B. Asumsi dan batas: buku ini hanya memberi gambaran sadar bahaya; pekerjaan nyata pada bank kapasitor wajib mengikuti berkas Keselamatan Kerja Kelistrikan dan prosedur resmi setempat. Kesalahan umum: menyentuh terminal bank segera setelah pemutusan karena mengira sudah mati. Keterkaitan: menjadi pratinjau Bab 13 seluruhnya; energi kapasitor dari Buku 5 Bab 10 subbab D; prosedur rinci milik berkas Keselamatan Kerja Kelistrikan pada kategori yang sama.

</details>

<details>
<summary>E. Contoh Skema Pemasangan Kapasitor pada Panel Beban Industri</summary>

**Brief:** Tujuan: pembaca dapat menyusun deskripsi skema pemasangan lengkap satu panel industri kecil dari titik pengukuran sampai bank. Cakupan: kasus panel utama bengkel dengan titik pengukuran di hulu, busbar beban, dua kelompok beban yaitu mesin produksi bermotor dan penerangan, bank terpusat 25 kvar bertahap dua langkah di panel utama, satu bank per beban 5 kvar di terminal motor besar 15 kW, perlengkapan tiap bank sesuai subbab C, urutan deskripsi dari sumber ke setiap bank beserta titik sadap pengendali faktor daya, dan latihan menyusun skema untuk panel berbeda susunan beban. Kedalaman: satu skema penuh tujuh komponen dan satu latihan mandiri. Notasi: kapasitas bank kvar; langkah bank dinyatakan jumlah dan besar tiap langkah; titik sadap pengukuran dinyatakan posisinya terhadap busbar. Asumsi dan batas: skema konseptual satu garis yang digambarkan dengan kalimat; gambar satu garis formal menjadi praktik instalasi dan Buku 10 untuk tiga fasa; pilihan kombinasi terpusat dan per beban adalah salah satu opsi sah. Kesalahan umum: menempatkan bank per beban dan terpusat tanpa koordinasi sehingga total kompensasi berlebih saat motor besar mati. Keterkaitan: memakai pola subbab A dan perlengkapan subbab C; koordinasi langkah menjadi kendali Bab 10 dan risiko kelebihan kompensasi Bab 8.

</details>

</details>

<details>
<summary><strong>Bab 7: Menentukan Target Koreksi dari cos φ Awal ke cos φ Tujuan</strong></summary>

**Fokus bab:** Menetapkan cara memilih target koreksi yang realistis dan menghitung kebutuhan Q_c dari selisih sudut daya.

**Capaian bab:** Pembaca mampu memilih target ekonomis, menghitung Q_c per langkah target, dan menilai biaya target berlebihan.

**Batas bab:** Pemilihan target dan perhitungan Q_c; realisasi kapasitor milik Bab 5 dan Bab 10; batas regulasi resmi perlu verifikasi dokumen setempat.

<details>
<summary>A. Memilih Target Faktor Daya yang Realistis dan Ekonomis</summary>

**Brief:** Tujuan: pembaca dapat memilih target koreksi dengan menimbang manfaat, biaya, dan risiko. Cakupan: prinsip bahwa manfaat tiap kenaikan cos φ mengecil saat mendekati satu karena arus dan rugi berubah kuadratik sementara biaya kapasitor tumbuh hampir linier terhadap Q_c, pertimbangan target praktis yaitu cukup di atas ambang regulasi dan di bawah wilayah rawan koreksi berlebih, gambaran praktik umum industri menarget sekitar 0,9 sampai 0,98 tertinggal yang angkanya bervariasi dan perlu verifikasi ketentuan serta kebiasaan setempat, pertimbangan beban yang berubah-ubah sehingga target tinggi rawan menjadi leading saat beban turun, dan latihan memilih target tiga profil beban berbeda kestabilannya. Kedalaman: tiga latihan pemilihan target dengan alasan manfaat-biaya-risiko per kasus. Notasi: cos φ target dua desimal dengan sifat tertinggal dinyatakan; manfaat dinyatakan arah perubahan arus dan rugi bukan angka sampai dihitung subbab berikutnya. Asumsi dan batas: pilihan target bersifat keputusan teknik-ekonomi; angka ambang resmi bergantung regulasi utilitas setempat dan dirujuk ke Bab 14. Kesalahan umum: menarget cos φ = 1 persis sehingga beban ringan sedikit saja langsung membuat sistem leading. Keterkaitan: memakai sifat kuadratik Bab 3 subbab B; perhitungan Q_c per target subbab B dan risiko leading Bab 8.

</details>

<details>
<summary>B. Menghitung Daya Reaktif Kapasitor Q_c dari Selisih Sudut Daya</summary>

**Brief:** Tujuan: pembaca dapat menghitung Q_c untuk pasangan awal-tujuan mana pun sebagai keterampilan inti perencanaan bank. Cakupan: pengulangan terapan rumus Q_c = P(tan φ₁ − tan φ₂) dari Bab 5 subbab A kini sebagai alat iterasi target, contoh menghitung Q_c beban 100 kW dari 0,72 ke tiga target berjenjang 0,85, 0,95, dan 0,98 yaitu sekitar 37, 63, dan 72 kvar, pengamatan bahwa kenaikan dari 0,95 ke 0,98 menambah 9 kvar kapasitor untuk manfaat arus yang kecil, penyajian pilihan sebagai senarai bernomor target dengan Q_c dan taksiran manfaatnya, dan latihan menghitung Q_c berjenjang untuk dua beban berbeda. Kedalaman: dua latihan berjenjang tiga target dengan satu pembahasan marginal. Notasi: tan φ dari cos φ melalui identitas yang dinyatakan sekali; Q_c kvar; manfaat arus dinyatakan persen dari Bab 2 subbab A. Asumsi dan batas: perhitungan mengandaikan P tetap dan beban sinusoidal; kandungan harmonisa mengubah pertimbangan dan menjadi Bab 11. Kesalahan umum: membeli kapasitor untuk target tertinggi tanpa menghitung manfaat marginal tiap langkah. Keterkaitan: memakai Bab 5 subbab A dan faktor Bab 2 subbab A; hasil berjenjang ini menjadi dasar pembagian langkah bank Bab 10 dan evaluasi ekonomi Bab 12.

</details>

<details>
<summary>C. Efek Pemilihan Target Berlebihan terhadap Ukuran Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat mengkuantifikasi pembengkakan ukuran bank akibat target yang terlalu ambisius. Cakupan: perhitungan perbandingan ukuran bank untuk target 0,95 terhadap 0,99 pada beban 100 kW cos φ awal 0,72 yaitu sekitar 63 kvar melawan sekitar 84 kvar atau membengkak sekitar 33 persen, penjelasan bahwa tambahan 21 kvar hampir tidak mengurangi arus tetapi menambah biaya, risiko teknis target dekat satu yaitu sensitivitas leading saat beban turun dan kemungkinan resonansi yang digeser frekuensinya sesuai Bab 9, ilustrasi wilayah target wajar sebagai rentang bukan titik, dan latihan menghitung pembengkakan bank dua pasang target. Kedalaman: dua latihan perhitungan pembengkakan dengan pernyataan risiko per kasus. Notasi: Q_c kvar per target; pembengkakan dinyatakan persen; rentang wajar dinyatakan sebagai rentang cos φ. Asumsi dan batas: angka contoh sinusoidal tanpa harmonisa; pada beban terdistorsi target tinggi memperbesar risiko resonansi dengan harmonisa rendah yang analisisnya Bab 9 dan Bab 11. Kesalahan umum: mengejar angka cos φ tertinggi pada laporan tanpa memeriksa profil beban minimum harian. Keterkaitan: memakai subbab B; risiko leading menjadi Bab 8 dan pergeseran resonansi Bab 9; keputusan ekonominya Bab 12 subbab A.

</details>

<details>
<summary>D. Target Umum 0,95 Tertinggal dan Alasan Praktisnya (perlu verifikasi regulasi setempat)</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa angka 0,95 tertinggal lazim dijadikan target kerja sambil sadar statusnya sebagai gambaran. Cakupan: alasan praktis pemilihan 0,95 yaitu jauh di atas ambang denda kebanyakan skema tarif sehingga aman dari penalti, masih tertinggal sehingga tidak rawan leading saat beban turun, dan manfaat arusnya sudah menangkap hampir seluruh penghematan yang tersedia sesuai kurva marginal subbab B, penegasan bahwa angka ambang resmi berbeda per utilitas dan per negara sehingga wajib perlu verifikasi regulasi setempat sebelum dipakai sebagai dasar kontrak, contoh membandingkan Q_c dan manfaat arus target 0,9 terhadap 0,95 sebagai dasar pilihan, dan latihan memberi alasan target untuk dua profil pelanggan berbeda. Kedalaman: dua latihan pemberian alasan dengan satu perbandingan angka. Notasi: cos φ 0,95 dengan sifat tertinggal; ambang regulasi disebut tanpa angka pasti dan ditandai perlu verifikasi; manfaat arus persen. Asumsi dan batas: seluruh isi subbab adalah gambaran praktik bukan kutipan regulasi; dokumen resmi ditelusuri dengan cara Bab 14 subbab E. Kesalahan umum: mengutip 0,95 sebagai ketentuan hukum tanpa verifikasi dokumen setempat. Keterkaitan: memakai subbab A sampai C; penelusuran regulasi menjadi Bab 14; target terpilih menjadi masukan Q_c Bab 5 dan konfigurasi bank Bab 10.

</details>

<details>
<summary>E. Contoh Perhitungan Langkah Target Koreksi dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perencanaan target lengkap dari pengukuran awal sampai spesifikasi Q_c final. Cakupan: kasus pabrik dengan pengukuran P = 180 kW, I = 1000 ampere pada 220 volt satu fasa ekuivalen sehingga cos φ terukur sekitar 0,82 tertinggal melalui susunan kedua rumus Bab 2 subbab D; pemilihan target 0,95 tertinggal dengan alasan subbab D; perhitungan Q_c sekitar 62 kvar; pemeriksaan sensitivitas dengan menghitung cos φ hasil bila beban turun 40 persen sementara bank tetap menyala sehingga menjadi leading dan perlunya langkah kendali Bab 10; keputusan akhir spesifikasi Q_c 62 kvar dengan kendali bertahap; dan latihan merencanakan target dua kasus pengukuran berbeda. Kedalaman: satu kasus penuh lima langkah termasuk uji sensitivitas dan dua latihan. Notasi: data ukur P kW, I ampere, V volt; cos φ terukur tiga desimal; Q_c kvar; skenario beban turun dinyatakan persen. Asumsi dan batas: kasus satu fasa ekuivalen pedagogis; tiga fasa nyata memakai pola sama per fasa dan menjadi Buku 10; uji sensitivitas menunjukkan perlunya kendali otomatis bukan alasan membatalkan koreksi. Kesalahan umum: merencanakan bank tetap tanpa uji sensitivitas beban minimum. Keterkaitan: merangkum Bab 7 dengan alat Bab 2 dan Bab 5; kondisi leading hasil sensitivitas menjadi Bab 8 dan solusi bertahapnya Bab 10.

</details>

</details>

<details>
<summary><strong>Bab 8: Koreksi Berlebihan dan Risiko Faktor Daya Mendahului</strong></summary>

**Fokus bab:** Mengenali kondisi koreksi berlebih, dampaknya pada tegangan dan peralatan, serta cara mendeteksi dan menghindarinya.

**Capaian bab:** Pembaca mampu mendefinisikan overcompensation, menjelaskan risiko leading bagi tegangan dan generator, dan mendeteksinya dari alat ukur.

**Batas bab:** Konsep dan deteksi koreksi berlebih; stabilitas sistem besar milik berkas Sistem Tenaga Listrik; kendali pencegahan milik Bab 10.

<details>
<summary>A. Definisi Koreksi Berlebihan (Overcompensation) dan Penyebabnya</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan koreksi berlebih dan mendaftar penyebabnya pada operasi nyata. Cakupan: definisi overcompensation sebagai keadaan Q_C melebihi Q_L sehingga Q_netto negatif dan beban gabungan bersifat kapasitif, istilah Indonesia koreksi berlebih dinyatakan sebagai padanan pada kemunculan pertama, senarai empat penyebab yaitu bank tetap menyala saat beban induktif turun, perencanaan target terlalu dekat satu sesuai Bab 7 subbab C, langkah bank yang terlalu kasar sehingga satu langkah melewati titik seimbang, dan kegagalan pengendali melepas langkah, contoh skenario harian pabrik yang beban siangnya penuh dan malamnya ringan dengan bank tetap, dan latihan mengidentifikasi penyebab pada empat skenario. Kedalaman: empat latihan identifikasi penyebab dengan satu skenario harian dibahas penuh. Notasi: Q_netto kvar bertanda negatif sebagai penanda; cos φ hasil dilaporkan dengan sifat mendahului; skenario dinyatakan profil beban terhadap waktu. Asumsi dan batas: definisi pada titik pengukuran yang sama dengan bank; leading lokal di satu cabang tidak selalu berarti leading di titik ukur utama. Kesalahan umum: mengira koreksi berlebih hanya akibat salah hitung padahal penyebab tersering adalah perubahan beban terhadap waktu. Keterkaitan: memakai tanda Q Buku 5 Bab 4 subbab C; penyebab langkah kasar diselesaikan Bab 10 dan deteksi alat subbab D.

</details>

<details>
<summary>B. Dampak Beban Menjadi Kapasitif terhadap Tegangan dan Arus</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dampak koreksi berlebih pada tegangan titik beban dan arus saluran. Cakupan: penjelasan bahwa arus kapasitif yang mengalir melalui reaktansi saluran menaikkan tegangan di titik beban sesuai suku X I sin φ dengan sin φ kini negatif yang menaikkan V beban, contoh angka kenaikan tegangan untuk kasus Bab 7 subbab E saat beban ringan dengan bank penuh, dampak pada peralatan yaitu tegangan berlebih mempercepat penuaan isolasi dan membuat lampu serta elektronika bekerja di luar rentang, arus saluran yang tetap besar karena komponen reaktif kini berlawanan arah tetapi besar, dan latihan menghitung kenaikan tegangan dua kasus koreksi berlebih. Kedalaman: dua latihan perhitungan kenaikan tegangan dengan tafsiran dampaknya. Notasi: V naik dinyatakan volt dan persen terhadap nominal; X saluran ohm; I kapasitif ampere; tanda suku tegangan dijelaskan melalui arah fasor. Asumsi dan batas: perhitungan memakai hampiran jatuh tegangan Bab 1 subbab D dengan tanda yang kini berbalik; kenaikan tegangan sistem besar melibatkan regulasi utilitas dan milik berkas Sistem Tenaga Listrik. Kesalahan umum: mengira leading selalu menghemat karena arus tampak kecil padahal tegangan naik dan rugi tetap ada. Keterkaitan: memakai Bab 1 subbab D dan segitiga daya; dampak penuaan isolasi merujuk Buku 3 Bab 14 dan berkas Keselamatan; pencegahannya Bab 10 subbab B.

</details>

<details>
<summary>C. Risiko bagi Generator dan Stabilitas Tegangan Lokal</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan secara konsep risiko koreksi berlebih bagi sumber pembangkit dan tegangan lokal. Cakupan: gambaran bahwa generator sinkron yang melayani beban kapasitif berlebihan mengalami penguatan berlebih dan risiko kehilangan kendali tegangan yang dijelaskan kualitatif tanpa analisis mesin rinci, fenomena kenaikan tegangan lokal yang dapat menular ke pelanggan lain pada jaringan yang sama, risiko resonansi yang makin dekat frekuensinya ke harmonisa rendah saat kapasitansi besar tersambung sesuai pratinjau Bab 9, penegasan bahwa analisis stabilitas dan mesin rinci milik berkas Sistem Tenaga Listrik dan berkas Mesin Listrik, dan latihan menyebutkan tiga risiko leading pada dua skala yaitu instalasi dan jaringan lokal. Kedalaman: dua latihan penyebutan risiko per skala dengan penjelasan konsep dua paragraf. Notasi: istilah penguatan berlebih dan stabilitas tegangan didefinisikan satu kalimat masing-masing; skala dinyatakan instalasi terhadap jaringan lokal. Asumsi dan batas: seluruh isi kualitatif sebagai gambaran sadar risiko; perhitungan stabilitas di luar cakupan seri dan dirujuk eksplisit. Kesalahan umum: memasang bank besar di ujung jaringan lemah tanpa memeriksa dampak tegangan ke tetangga. Keterkaitan: memakai subbab B; risiko resonansi menjadi Bab 9; batas sistem besar tetap milik berkas Sistem Tenaga Listrik dan mesin milik berkas Mesin Listrik.

</details>

<details>
<summary>D. Mendeteksi Kondisi Mendahului dari Pembacaan Alat Ukur</summary>

**Brief:** Tujuan: pembaca dapat mengenali koreksi berlebih dari pola pembacaan alat ukur lapangan. Cakupan: senarai tanda deteksi yaitu faktor daya meter atau pengendali menampilkan indikator leading, varmeter membaca negatif atau kvar mengalir ke arah sumber, ammeter kapasitor cabang tetap tinggi saat beban ringan, dan tegangan titik beban terbaca naik di atas nominal saat beban turun, contoh membaca tampilan pengendali faktor daya dengan indikator C-K-W atau kapasitif yang lazim sebagai gambaran yang perlu verifikasi antarmuka produk, prosedur respons cepat yaitu melepas langkah bank manual lalu menyelidiki pengendali, dan latihan mendiagnosis kondisi leading dari empat set pembacaan. Kedalaman: empat latihan diagnosis dari data bacaan dengan respons per kasus. Notasi: tanda bacaan dinyatakan arah dan tanda misalnya Q negatif; istilah leading dan kapasitif dipakai bergantian dengan konsisten. Asumsi dan batas: deteksi dari alat pengukur mengandaikan alat tersambung benar; kesalahan sambung alat dapat menampilkan tanda palsu yang pemeriksaannya Buku 12 Bab 6. Kesalahan umum: mengabaikan kenaikan tegangan malam hari sebagai gejala karena tidak menghubungkannya dengan bank yang tetap menyala. Keterkaitan: memakai subbab A sampai C; respons pelepasan langkah menjadi logika pengendali Bab 10 subbab B dan C.

</details>

<details>
<summary>E. Contoh Angka Kondisi Overcompensation dan Cara Menghindarinya</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan satu kasus koreksi berlebih berangka lengkap dari gejala sampai tindakan pencegahan. Cakupan: kasus pabrik Bab 7 subbab E dengan bank tetap 62 kvar yang pada beban malam 60 kW menjadi Q_netto negatif karena Q_L malam hanya sekitar 26 kvar; perhitungan cos φ malam sekitar 0,92 mendahului; perhitungan kenaikan tegangan titik beban sekitar 4 sampai 5 volt melalui suku reaktif; perhitungan rugi saluran malam yang justru naik terhadap kondisi terkoreksi wajar; tiga tindakan pencegahan yaitu bank bertahap dengan pengendali, setelan pelepasan langkah pada cos φ tujuan, dan penjadwalan pelepasan saat beban ringan; dan latihan menganalisis kasus leading berbeda profil. Kedalaman: satu kasus penuh lima langkah dengan tiga tindakan pencegahan dan satu latihan. Notasi: Q kvar bertanda per keadaan siang dan malam; cos φ dengan sifat; kenaikan tegangan volt; rugi watt perbandingan dua keadaan. Asumsi dan batas: profil beban malam adalah skenario latihan; pencegahan ketiga bersifat operasional dan bergantung prosedur setempat. Kesalahan umum: menambah kapasitor untuk memperbaiki cos φ malam yang leading sehingga kondisi makin parah. Keterkaitan: merangkum Bab 7 dan Bab 8; bank bertahap dan pengendalinya menjadi Bab 10; kasus ini diulang sebagai bagian pemeriksaan studi kasus Bab 15 subbab C.

</details>

</details>

<details>
<summary><strong>Bab 9: Risiko Resonansi antara Kapasitor Koreksi dan Induktansi Jaringan</strong></summary>

**Fokus bab:** Mengenali dan memeriksa risiko resonansi paralel antara bank kapasitor dan induktansi sumber atau penghantar.

**Capaian bab:** Pembaca mampu menghitung frekuensi resonansi yang mungkin, menjelaskan amplifikasi harmonisa, dan memeriksa risiko untuk satu konfigurasi bank.

**Batas bab:** Pemeriksaan risiko khusus kapasitor koreksi; teori resonansi lengkap milik Buku 7 Bab 8; analisis harmonisa lengkap milik Buku 11; mitigasi reaktor detuned dirujuk ke Buku 11 Bab 13.

<details>
<summary>A. Induktansi Sumber dan Penghantar sebagai Pasangan Resonansi Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat mengidentifikasi pasangan L-C tak sengaja yang terbentuk oleh pemasangan bank kapasitor. Cakupan: penjelasan bahwa jaringan di hulu titik pasang memiliki induktansi bocor transformator dan penghantar yang tidak nol, pemasangan kapasitor menciptakan rangkaian resonansi paralel antara L jaringan dan C bank yang tidak diinginkan, gambaran titik resonansi sebagai frekuensi di mana impedansi jaringan terhadap kapasitor menjadi sangat besar sehingga tegangan dan arus pada frekuensi itu teramplifikasi, penegasan bahwa pada 50 Hz murni efeknya kecil dan bahaya muncul ketika ada harmonisa dari beban elektronik dan motor yang frekuensanya mendekati titik resonansi, dan latihan mengidentifikasi pasangan L-C pada tiga konfigurasi pemasangan. Kedalaman: tiga latihan identifikasi dengan penjelasan mekanisme dua paragraf. Notasi: L jaringan dinyatakan sebagai induktansi ekivalen hulu termasuk bocor transformator; C bank dalam farad atau sebagai Q_c kvar yang setara; titik resonansi disebut frekuensi atau orde harmonisa. Asumsi dan batas: identifikasi kualitatif; perhitungan angka subbab B; teori resonansi paralel lengkap tidak diulang dan milik Buku 7 Bab 8. Kesalahan umum: menganggap jaringan sebagai sumber tegangan ideal tanpa impedansi sehingga risiko resonansi tak terlihat. Keterkaitan: memakai reaktansi Buku 3 Bab 3 dan Bab 4; perhitungan frekuensi subbab B dan teori lengkapnya Buku 7 Bab 8 sesuai rujukan kerangka.

</details>

<details>
<summary>B. Menghitung Frekuensi Resonansi Paralel yang Mungkin Terjadi</summary>

**Brief:** Tujuan: pembaca dapat menghitung frekuensi atau orde harmonisa resonansi dari data jaringan dan bank. Cakupan: rumus f_r = 1/(2π√(LC)) dengan L induktansi ekivalen hulu dan C kapasitansi bank sebagai pratinjau hasil Buku 7 Bab 8, bentuk praktis menggunakan rasio daya hubung singkat yaitu orde resonansi h_r ≈ √(S_sc/Q_c) dengan S_sc daya hubung singkat titik pasang dan Q_c kapasitas bank yang bentuknya dinyatakan sebagai hampiran lazim dan penurunannya milik Buku 7 dan Buku 11, contoh menghitung orde resonansi untuk S_sc = 10 MVA dan Q_c = 100 kvar yaitu √100 = orde 10 sekitar 500 Hz, tafsiran bahaya bila orde resonansi jatuh dekat harmonisa kuat beban misalnya orde 5 pada 250 Hz, dan latihan menghitung orde resonansi tiga pasangan S_sc dan Q_c. Kedalaman: satu contoh penuh dengan tafsiran dan tiga latihan. Notasi: S_sc dalam MVA atau kVA konsisten dengan Q_c; h_r tak bersatuan sebagai kelipatan 50 Hz; f_r = h_r × 50 Hz; bentuk hampiran dinyatakan sebagai estimasi perencanaan. Asumsi dan batas: rumus mengandaikan jaringan hulu direpresentasi satu L ekivalen; data S_sc diperoleh dari utilitas atau perhitungan yang perlu verifikasi; bentuk eksak dan penurunannya milik Buku 7 Bab 8. Kesalahan umum: merencanakan bank besar tanpa menghitung orde resonansi sehingga tanpa sadar menempatkannya di orde 5 yang kaya harmonisa. Keterkaitan: memakai Bab 9 subbab A; hasil orde ini dibandingkan dengan spektrum harmonisa beban pada subbab C dan mitigasi reaktor menjadi Buku 11 Bab 13.

</details>

<details>
<summary>C. Amplifikasi Tegangan dan Arus ketika Resonansi Terpicu Harmonisa</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mekanisme dan besarnya bahaya ketika harmonisa mendekati titik resonansi. Cakupan: mekanisme bahwa pada orde resonansi impedansi paralel L-C memuncak sehingga arus harmonisa kecil dari beban menghasilkan tegangan harmonisa besar di busbar, mekanisme kedua bahwa kapasitor berimpedansi turun terhadap orde tinggi sesuai Bab 11 subbab A sehingga menyedot arus harmonisa yang memanaskannya, gambaran faktor amplifikasi yang dapat berlipat-lipat tergantung redaman jaringan sebagai kualitatif dengan penandaan bahwa angka pastinya memerlukan analisis harmonisa Buku 11, gejala lapangan yaitu kapasitor panas, pengaman sering trip, dan kedip atau distorsi tegangan, dan latihan mencocokkan tiga set gejala dengan mekanisme pemicunya. Kedalaman: tiga latihan pencocokan gejala dengan penjelasan mekanisme dua jalur. Notasi: amplifikasi dinyatakan arah dan sebab bukan angka; orde harmonisa sebagai h × 50 Hz; impedansi kapasitor terhadap orde h dinyatakan turun faktor h. Asumsi dan batas: kuantifikasi amplifikasi memerlukan impedansi jaringan per orde dan menjadi Buku 11 Bab 8 dan Bab 9; di sini kesadaran mekanisme dan gejala. Kesalahan umum: menyalahkan kualitas kapasitor atas panas yang sebenarnya akibat resonansi sistem. Keterkaitan: memakai subbab B; arus kapasitor terdistorsi dihitung pada Bab 11 subbab B dan E; mitigasi reaktor detuned menjadi Buku 11 Bab 13.

</details>

<details>
<summary>D. Kaitan dengan Teori Resonansi Paralel (rujukan Buku 7 Bab 8)</summary>

**Brief:** Tujuan: pembaca dapat memetakan konsep resonansi buku ini ke teori lengkapnya di Buku 7 sehingga belajar lanjut terarah. Cakupan: peta konsep yaitu titik resonansi paralel dan impedansi maksimum milik Buku 7 Bab 8, faktor kualitas Q faktor dan selektivitas yang menentukan tajamnya puncak resonansi milik Buku 7 Bab 9, redaman jaringan sebagai kebalikan faktor kualitas dalam bahasa sistem daya, pernyataan bahwa buku ini memakai hasilnya saja yaitu rumus orde resonansi dan sifat puncak impedansi, contoh soal yang sama dibaca dengan dua bahasa yaitu bahasa kapasitor koreksi di sini dan bahasa rangkaian tertala di Buku 7, dan latihan memetakan lima konsep bab ini ke bab rujukan Buku 7. Kedalaman: lima latihan pemetaan konsep dengan satu contoh dua bahasa. Notasi: istilah kunci didaftarkan berpasangan titik resonansi terhadap frekuensi resonansi dan redaman terhadap kebalikan faktor kualitas; rujukan dinyatakan buku dan bab eksplisit. Asumsi dan batas: pemetaan konseptual tanpa penurunan; pembaca yang memerlukan teori penuh diarahkan membaca Buku 7 Bab 8 dan Bab 9 sebelum Buku 11. Kesalahan umum: mencoba menurunkan sendiri faktor amplifikasi tanpa alat faktor kualitas lalu memperoleh angka yang menyesatkan. Keterkaitan: menjembatani ke Buku 7 Bab 8 dan Bab 9; penerapan lanjutan pada analisis harmonisa menjadi Buku 11 Bab 8 dan mitigasinya Buku 11 Bab 13.

</details>

<details>
<summary>E. Contoh Pemeriksaan Risiko Resonansi dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menjalankan pemeriksaan risiko resonansi lengkap untuk satu rencana pemasangan bank. Cakupan: kasus rencana bank 62 kvar dari Bab 7 subbab E pada titik dengan daya hubung singkat 4 MVA; perhitungan orde resonansi sekitar √(4000/62) ≈ 8 yaitu sekitar 400 Hz; penilaian posisi orde 8 terhadap harmonisa khas beban yaitu orde 3, 5, dan 7 sehingga orde 8 relatif aman dari harmonisa kuat tetapi berdekatan dengan orde 7 perlu diwaspadai; perhitungan ulang bila bank dikembangkan ke 100 kvar sehingga orde turun ke sekitar 6,3 yang makin dekat orde 5 dan 7; keputusan menambahkan margin atau merencanakan reaktor detuned dengan rujukan Buku 11 Bab 13; dan latihan memeriksa risiko dua rencana bank berbeda. Kedalaman: satu kasus penuh lima langkah dengan keputusan beralasan dan dua latihan. Notasi: S_sc kVA; Q_c kvar; orde resonansi satu desimal; harmonisa khas disebut ordenya; keputusan dinyatakan pilihannya beserta syarat. Asumsi dan batas: S_sc 4 MVA angka contoh yang perlu verifikasi data utilitas; penilaian harmonisa khas bersifat gambaran dan spektrum nyata diukur sesuai Buku 11 dan Buku 12. Kesalahan umum: memeriksa resonansi hanya untuk ukuran bank hari ini tanpa memperhitungkan rencana pengembangan bank. Keterkaitan: memakai subbab B dan C; keputusan reaktor menjadi Buku 11 Bab 13; pemeriksaan ini diulang sebagai langkah wajib studi kasus Bab 15 subbab C.

</details>

</details>

<details>
<summary><strong>Bab 10: Koreksi Bertahap dan Koreksi Otomatis</strong></summary>

**Fokus bab:** Merancang konsep bank kapasitor bertahap dengan pengendali otomatis agar koreksi mengikuti beban.

**Capaian bab:** Pembaca mampu menjelaskan alasan langkah, menyusun pembagian langkah bank, dan menala setelan dasar pengendali faktor daya.

**Batas bab:** Konsep dan konfigurasi kendali; detail produk pengendali perlu verifikasi manual pabrikan; proteksi rinci milik Bab 13 dan berkas terkait.

<details>
<summary>A. Alasan Koreksi Dibagi Menjadi Beberapa Langkah Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa bank praktis dibagi beberapa langkah alih-alih satu kapasitas tetap. Cakupan: alasan pertama beban industri berubah terhadap waktu sehingga Q_c optimal ikut berubah dan bank tetap akan berlebih atau kurang pada sebagian waktu sesuai Bab 8 subbab A, alasan kedua resolusi koreksi yaitu langkah kecil memungkinkan cos φ dijaga dekat target tanpa melewati titik seimbang, alasan ketiga keandalan yaitu bank dapat terus beroperasi sebagian saat satu langkah bermasalah, alasan keempat inrush dan transisi sakelar yang lebih terkendali per langkah kecil, contoh pembagian bank 60 kvar menjadi langkah 15-15-30 atau 10-10-10-10-10-10 dengan pertimbangan resolusi dan jumlah sakelar, dan latihan membagi dua kapasitas bank menjadi langkah. Kedalaman: dua latihan pembagian langkah dengan alasan resolusi dan keandalan. Notasi: kapasitas langkah kvar; pola pembagian ditulis sebagai senarai jumlah langkah; resolusi dinyatakan sebagai langkah terkecil terhadap Q_c total. Asumsi dan batas: pembagian mengandaikan tiap langkah punya sakelar dan pengaman sendiri yang biayanya menjadi pertimbangan Bab 12; kombinasi langkah memakai deret yang memungkinkan banyak tingkat tanpa sakelar sebanyak tingkat. Kesalahan umum: memakai satu langkah besar sehingga tiap penyakelaran melompat jauh melewati target. Keterkaitan: memakai Bab 8 subbab A dan perhitungan Q_c Bab 7; logika penyakelaran langkah subbab B dan penalaan pengendali subbab D.

</details>

<details>
<summary>B. Bank Kapasitor Bertahap dan Logika Pengendalinya</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan struktur bank bertahap dan logika dasar pengendali yang mengelolanya. Cakupan: struktur bank yaitu beberapa kelompok kapasitor dengan sakelar sendiri yang tersambung paralel pada busbar yang sama, logika dasar pengendali yaitu mengukur cos φ atau Q di titik sadap lalu menyakelar langkah masuk bila beban induktif kurang terkompensasi dan melepas langkah bila berlebih, prinsip antrean giliran penyakelaran agar umur kontak merata yaitu langkah yang paling lama mati disakelar lebih dahulu sebagai gambaran praktik umum, pertimbangan urutan dan tunda waktu agar tidak terjadi berburu yaitu langkah masuk dan keluar berulang cepat, dan latihan menyusun urutan logika untuk satu skenario perubahan beban harian. Kedalaman: satu latihan urutan logika dengan skenario beban tiga periode. Notasi: langkah dinamai K1, K2, dan seterusnya; status masuk atau keluar; titik sadap dinyatakan posisinya; tunda waktu dalam sekon sebagai parameter. Asumsi dan batas: logika dijelaskan konseptual; implementasi relai atau mikroprosesor produk tertentu perlu verifikasi manual pabrikan. Kesalahan umum: menala tunda waktu terlalu pendek sehingga bank berburu dan kontak cepat aus. Keterkaitan: memakai alasan langkah subbab A dan deteksi leading Bab 8 subbab D; penalaan parameter subbab D dan konfigurasi angka subbab E.

</details>

<details>
<summary>C. Pengendali Faktor Daya Otomatis Berbasis Relai atau Mikroprosesor</summary>

**Brief:** Tujuan: pembaca dapat mengenal dua keluarga pengendali faktor daya dan fungsi dasarnya tanpa masuk ke detail produk. Cakupan: gambaran pengendali elektromekanis berbasis relai sebagai teknologi lama yang sederhana dan pengendali mikroprosesor sebagai standar kini dengan tampilan dan parameter yang dapat disetel, fungsi dasar yang wajib ada pada keduanya yaitu pengukuran cos φ atau Q, keluaran kontak penyakelar langkah, dan indikator keadaan, fitur tambahan pengendali modern yaitu tampilan harmonisa atau alarm suhu sebagai gambaran yang perlu verifikasi kemampuan produk, posisi titik sadap pengukuran yang menentukan apa yang dikendalikan sesuai prinsip Bab 4 subbab D, dan latihan mencocokkan empat kebutuhan kendali dengan fitur pengendali. Kedalaman: empat latihan pencocokan kebutuhan dan fitur dengan penjelasan dua keluarga satu paragraf. Notasi: keluarga pengendali dinamai konsisten; fungsi dan fitur dibedakan tegas; titik sadap dinyatakan relatif terhadap bank dan beban. Asumsi dan batas: tidak menyebut merek atau model; kemampuan produk tertentu selalu perlu verifikasi manualnya. Kesalahan umum: menyadap pengukuran di sisi yang salah sehingga pengendali mengoreksi besaran yang tidak dilihat titik pengukuran energi. Keterkaitan: memakai logika subbab B; penalaan parameternya subbab D; pemilihan perangkat praktis menjadi pertimbangan Buku 12 dan praktik instalasi.

</details>

<details>
<summary>D. Penalaan Target, Langkah (Step), dan Tunda Waktu pada Pengendali</summary>

**Brief:** Tujuan: pembaca dapat menala tiga parameter dasar pengendali dengan alasan tiap nilai. Cakupan: parameter target cos φ yang disetel sedikit di bawah target perencanaan misalnya 0,93 untuk rencana 0,95 agar pengendali memiliki pita mati dan tidak berburu, parameter langkah yaitu kapasitas kvar tiap keluaran yang wajib cocok dengan bank fisik terpasang, parameter tunda waktu masuk dan keluar yang memberi jarak antar penyakelaran misalnya puluhan detik sebagai gambaran orde yang perlu verifikasi praktik, konsep pita mati atau histeresis yaitu rentang cos φ yang diterima tanpa aksi, dan latihan menala tiga parameter untuk konfigurasi bank subbab A. Kedalaman: satu latihan penalaan penuh dengan alasan per parameter. Notasi: target cos φ dua desimal; langkah kvar; tunda waktu sekon dengan kata orde; pita mati dinyatakan sebagai rentang cos φ. Asumsi dan batas: nilai contoh adalah orde praktis bukan setelan baku; manual pengendali tertentu selalu menjadi acuan final dan perlu verifikasi. Kesalahan umum: menyamakan kapasitas langkah di pengendali dengan nilai yang tidak sama dengan bank fisik sehingga kendali salah hitung Q. Keterkaitan: memakai subbab A sampai C; hasil penalaan diverifikasi pada komisioning yang polanya menjadi Bab 15 subbab F dan pengukuran Buku 12.

</details>

<details>
<summary>E. Contoh Konfigurasi Bank Kapasitor Bertahap dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyusun konfigurasi lengkap bank bertahap dari kebutuhan Q_c sampai tabel langkah dan setelan pengendali. Cakupan: kasus kebutuhan Q_c 62 kvar dari Bab 7 subbab E dengan beban berubah 40 sampai 100 persen; konfigurasi usulan empat langkah 8-16-16-22 kvar yang resolusi terkecilnya 8 kvar cukup halus terhadap perubahan beban; perhitungan tingkat kompensasi yang dapat dicapai dari kombinasi langkah; setelan pengendali target 0,93, kapasitas langkah terkecil 8 kvar, tunda waktu 30 sekon sebagai orde contoh, dan pita mati 0,02; pemeriksaan kondisi beban minimum 40 persen bahwa langkah terkecil tidak membuat leading; dan latihan mengonfigurasi bank untuk dua kebutuhan Q_c berbeda. Kedalaman: satu konfigurasi penuh enam langkah dengan uji beban minimum dan dua latihan. Notasi: langkah kvar dalam senarai; tingkat kombinasi dinyatakan jumlah tingkat efektif; setelan pengendali sebagai senarai parameter bernilai; uji beban minimum dinyatakan Q_L minimum terhadap langkah terkecil. Asumsi dan batas: kombinasi langkah tidak selalu menghasilkan setiap tingkat kvar sehingga resolusi efektif dinyatakan apa adanya; angka setelan adalah contoh orde yang perlu verifikasi manual produk. Kesalahan umum: memilih langkah pertama terlalu besar sehingga pada beban minimum satu langkah pun sudah overcompensation. Keterkaitan: merangkum Bab 10 dengan masukan Bab 5 dan Bab 7; konfigurasi ini menjadi bagian rekomendasi studi kasus Bab 15 subbab F.

</details>

</details>
<details>
<summary><strong>Bab 11: Pengaruh Harmonisa terhadap Kapasitor Koreksi</strong></summary>

**Fokus bab:** Mengenali mengapa kapasitor koreksi peka terhadap harmonisa dan menghitung akibat arus lebihnya secara pengantar.

**Capaian bab:** Pembaca mampu menjelaskan impedansi kapasitor yang turun per orde, menghitung arus efektif kapasitor pada kondisi harmonisa sederhana, dan menyadari perlunya reaktor pelindung.

**Batas bab:** Dampak harmonisa pada kapasitor saja; analisis harmonisa lengkap milik Buku 11; reaktor detuned rinci milik Buku 11 Bab 13; mitigasi aktif milik berkas Elektronika Daya.

<details>
<summary>A. Impedansi Kapasitor yang Menurun pada Orde Harmonisa Tinggi</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan kepekaan kapasitor terhadap harmonisa dari sifat impedansinya. Cakupan: sifat |Z_C| = 1/(hωC) yang turun berbanding terbalik dengan orde h sehingga kapasitor tampak makin seperti hubung singkat bagi harmonisa tinggi, akibat kapasitor menjadi jalur termurah bagi arus harmonisa di seluruh jaringan, contoh numerik impedansi kapasitor 50 µF pada orde 1, 5, dan 7 yaitu sekitar 63,7 ohm turun ke 12,7 dan 9,1 ohm, penegasan bahwa sifat ini kebalikan dari induktor yang impedansinya naik per orde, dan latihan menghitung impedansi kapasitor pada empat orde. Kedalaman: empat latihan perhitungan dengan satu perbandingan arah terhadap induktor. Notasi: h orde tak bersatuan; f_h = h × 50 Hz; |Z_C| ohm; ω dasar 100π rad/s. Asumsi dan batas: perhitungan per orde mengandaikan sinusoidal murni tiap orde; penjumlahan efek lintas orde memakai akar jumlah kuadrat subbab B dan teori lengkapnya Buku 11. Kesalahan umum: menganggap kapasitor menghambat harmonisa seperti halnya frekuensi dasar karena terbiasa konteks filter lolos bawah. Keterkaitan: memakai Buku 3 Bab 4 subbab C dan E; arus lebih akibatnya subbab B dan konsep penyaring harmonisanya milik Buku 11 Bab 9 dan Buku 8.

</details>

<details>
<summary>B. Arus Lebih pada Kapasitor akibat Kandungan Harmonisa</summary>

**Brief:** Tujuan: pembaca dapat menghitung arus efektif kapasitor pada tegangan terdistorsi sederhana dan menilai kelebihannya. Cakupan: aturan arus efektif total kapasitor sebagai akar jumlah kuadrat arus per orde yaitu I_C = √(Σ I_h²) dengan I_h = V_h/|Z_C(h)| sesuai prinsip Buku 4 Bab 9 subbab D, contoh tegangan dengan 5 persen harmonisa orde 5 dan 3 persen orde 7 yang menghasilkan arus kapasitor sekitar 1,2 sampai 1,3 kali arus dasar, perbandingan dengan batas arus kontinu kapasitor yang lazim sekitar 1,3 sampai 1,43 kali nominal sebagai gambaran yang perlu verifikasi standar produk, kesimpulan bahwa distorsi sedang pun sudah memakan hampir seluruh kelonggaran arus kapasitor, dan latihan menghitung I_C dua spektrum sederhana. Kedalaman: dua latihan perhitungan arus efektif dengan penilaian terhadap batas gambaran. Notasi: V_h persen terhadap dasar lalu dikonversi volt; I_h ampere per orde; I_C efektif ampere; batas dinyatakan kelipatan nominal dengan penanda perlu verifikasi. Asumsi dan batas: spektrum contoh hanya dua orde; spektrum nyata diukur dan dianalisis dengan alat Buku 11 dan Buku 12; resonansi dapat melipatgandakan V_h dan itu menjadi Bab 9. Kesalahan umum: menghitung arus kapasitor hanya dari tegangan dasar sehingga panas nyata tak terjelaskan. Keterkaitan: memakai Bab 9 subbab C dan prinsip efektif Buku 4 Bab 9; pemanasan akibatnya subbab C dan reaktor pelindung subbab D serta Buku 11 Bab 13.

</details>

<details>
<summary>C. Pemanasan Berlebih dan Percepatan Penuaan Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat menghubungkan arus lebih harmonisa dengan umur kapasitor melalui mekanisme panas. Cakupan: mekanisme bahwa rugi kapasitor tumbuh dengan kuadrat arus melalui ESR sesuai Buku 3 Bab 14 subbab B sehingga arus 1,3 kali nominal memberi rugi panas sekitar 1,7 kali, hubungan kenaikan suhu dengan percepatan penuaan dielektrik sebagai gambaran kualitatif bahwa umur isolasi turun tajam tiap kenaikan suhu beberapa derajat dengan angka pastinya milik lembar data pabrikan dan perlu verifikasi, gejala lapangan yaitu bodi kapasitor panas, pengaman thermal trip, dan kapasitansi turun terukur, akibat ekonomi penggantian bank lebih awal, dan latihan menaksir kenaikan rugi untuk tiga tingkat arus lebih. Kedalaman: tiga latihan taksiran rugi kuadratik dengan pembahasan gejala satu paragraf. Notasi: rugi dinyatakan kelipatan dari rugi arus dasar; suhu disebut tanpa angka batas pasti karena produk tertentu perlu verifikasi; arus lebih sebagai kelipatan nominal. Asumsi dan batas: hubungan Arrhenius penuaan isolasi disebut kualitatif; model umur rinci milik lembar data pabrikan dan bidang material isolasi. Kesalahan umum: menyalahkan mutu kapasitor atas kegagalan yang penyebabnya spektrum harmonisa jaringan. Keterkaitan: memakai ESR Buku 3 Bab 14 dan arus subbab B; diagnosis spektrum menjadi Buku 11 Bab 8 dan pengukuran panas menjadi Buku 12.

</details>

<details>
<summary>D. Gambaran Reaktor Seri sebagai Pelindung Kapasitor (rujukan Buku 11 Bab 13)</summary>

**Brief:** Tujuan: pembaca dapat mengenal konsep reaktor seri pelindung kapasitor dan mengetahui di mana rinciannya. Cakupan: gagasan memasang induktor seri dengan kapasitor sehingga cabang menjadi induktif pada orde harmonisa tinggi dan berhenti menyedot arus harmonisa, konsep frekuensi penalaan reaktor detuned yaitu pasangan L dan C dipilih agar resonansi cabang berada di bawah harmonisa kuat pertama misalnya sekitar 189 Hz untuk rasio 7 persen agar orde 5 pada 250 Hz tidak lagi disedot cabang sebagai gambaran yang penurunannya milik Buku 11 Bab 13, efek samping positif yaitu pergeseran titik resonansi jaringan Bab 9 menjauhi orde berbahaya, efek yang wajib diperiksa yaitu kenaikan tegangan kerja kapasitor karena reaktor sehingga kelas tegangannya naik, rujukan tegas perhitungan dan pemilihan rinci ke Buku 11 Bab 13, dan latihan menyatakan alasan pemasangan reaktor untuk dua kasus spektrum. Kedalaman: dua latihan penyataan alasan dengan penjelasan konsep dua paragraf. Notasi: rasio penalaan dinyatakan persen sebagai gambaran; f penalaan hertz; kenaikan tegangan kapasitor dinyatakan arah tanpa angka rinci. Asumsi dan batas: subbab ini gambaran sadar solusi bukan panduan perancangan; seluruh perhitungan menjadi Buku 11 Bab 13 sesuai rujukan kerangka. Kesalahan umum: memasang reaktor tanpa menaikkan kelas tegangan kapasitor sehingga kapasitor bekerja di atas nominalnya. Keterkaitan: memakai Bab 9 dan subbab A sampai C; penurunan f_t = f/√(rasio) dan pasangan 7 persen orde 5 menjadi Buku 11 Bab 13 subbab B sesuai revisi kerangka V-4.

</details>

<details>
<summary>E. Contoh Perhitungan Arus Kapasitor pada Kondisi Harmonisa dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan arus kapasitor terdistorsi lengkap dengan penilaian kelayakan. Cakupan: kasus bank 25 kvar 220 volt pada busbar dengan tegangan dasar 220 volt plus harmonisa orde 5 sebesar 6 persen dan orde 7 sebesar 4 persen; arus dasar kapasitor sekitar 65,6 ampere; arus orde 5 yaitu V₅/|Z_C(5)| sekitar 19,7 ampere; arus orde 7 sekitar 18,3 ampere; arus efektif total √(65,6² + 19,7² + 18,3²) sekitar 71 ampere atau 1,08 kali nominal; penilaian terhadap batas gambaran 1,3 kali yaitu masih aman tetapi kelonggaran tinggal sedikit; dan rekomendasi memantau spektrum bila beban elektronik bertambah. Kedalaman: satu kasus penuh enam langkah dengan penilaian dan rekomendasi. Notasi: V_h volt dari persen eksplisit; |Z_C(h)| ohm per orde; I_h dan I_C ampere efektif; rasio terhadap nominal dua desimal. Asumsi dan batas: tanpa resonansi yaitu V_h dianggap sama dengan spektrum sumber; bila orde resonansi Bab 9 dekat orde 5 atau 7 maka V_h teramplifikasi dan perhitungan ini konservatif ke arah tidak aman sehingga analisis Buku 11 wajib. Kesalahan umum: menjumlahkan arus per orde secara aritmetik sehingga total tertaksir berlebih. Keterkaitan: merangkum Bab 11 dengan alat Bab 9 dan Buku 4 Bab 9; kasus dengan reaktor pelindung dihitung di Buku 11 Bab 13 dan pengukuran spektrumnya Buku 12 Bab 9.

</details>

</details>

<details>
<summary><strong>Bab 12: Evaluasi Ekonomi Sederhana Penghematan Rugi</strong></summary>

**Fokus bab:** Menyusun evaluasi ekonomi koreksi faktor daya dari komponen biaya sampai waktu balik modal.

**Capaian bab:** Pembaca mampu mengidentifikasi komponen biaya, menghitung penghematan energi, mengestimasi investasi, dan menghitung waktu balik modal sederhana.

**Batas bab:** Evaluasi sederhana arus tunai tanpa diskonto; analisis finansial lengkap dan tarif komersial rinci di luar cakupan seri.

<details>
<summary>A. Mengidentifikasi Komponen Biaya yang Dipengaruhi Faktor Daya</summary>

**Brief:** Tujuan: pembaca dapat mendaftar komponen biaya yang bergerak oleh faktor daya sebelum menghitung apa pun. Cakupan: senarai komponen yaitu denda atau tarif reaktif bila cos φ di bawah ambang utilitas yang skemanya gambaran dan perlu verifikasi ketentuan setempat, biaya energi rugi I²R yang turun setelah koreksi sesuai Bab 3, biaya kapasitas yaitu kemungkinan penundaan upgrade transformator atau penambahan daya tersambung sesuai Bab 2 subbab C, biaya pemeliharaan dan umur peralatan yang membaik karena arus dan panas turun, dan biaya investasi bank kapasitor beserta pengendali dan pemasangannya sebagai sisi pengeluaran, penegasan pemisahan komponen yang masuk perhitungan kuantitatif dan yang dicatat kualitatif, dan latihan mengklasifikasikan enam item biaya ke dalam kategori penghematan atau pengeluaran. Kedalaman: enam latihan klasifikasi dengan penandaan kuantitatif atau kualitatif. Notasi: komponen dinamai konsisten dan dirujuk ke bab perhitungannya; mata uang rupiah untuk contoh dengan penandaan angka contoh. Asumsi dan batas: struktur tarif dan denda sangat bergantung utilitas dan regulasi sehingga seluruh butir tarif ditandai perlu verifikasi Bab 14. Kesalahan umum: menghitung hanya denda yang hilang padahal penghematan rugi dan kapasitas sering lebih besar untuk industri. Keterkaitan: memakai Bab 2 dan Bab 3; komponen kuantitatif dihitung subbab B dan C lalu digabung subbab D.

</details>

<details>
<summary>B. Menghitung Penghematan Energi Kilowatt-Jam dari Rugi yang Turun</summary>

**Brief:** Tujuan: pembaca dapat mengubah penghematan daya rugi menjadi energi dan nilai uang tahunan. Cakupan: alur perhitungan penghematan kW dari Bab 3 subbab C dikali jam operasi tahunan menjadi kWh dikali tarif rupiah per kWh menjadi penghematan rupiah tahunan, contoh kasus Bab 3 subbab E dengan penghematan 8,5 kW dan 6000 jam operasi yaitu 51.000 kWh per tahun lalu dikalikan tarif contoh yang perlu verifikasi, kehati-hatian bahwa jam operasi rugi adalah jam beban mengalir bukan jam kalender, komponen tambahan penghematan denda reaktif bila ada sebagai rupiah terpisah yang datanya dari utilitas, dan latihan menghitung penghematan tahunan tiga profil operasi. Kedalaman: tiga latihan perhitungan tahunan dengan pemisahan komponen rugi dan denda. Notasi: penghematan kW, jam per tahun, kWh, dan rupiah per tahun berurutan; tarif contoh ditandai; komponen dipisah baris. Asumsi dan batas: tarif dianggap tetap sepanjang tahun tanpa struktur blok waktu; tarif nyata berblok membuat perhitungan rinci yang di luar cakupan. Kesalahan umum: memakai 8760 jam kalender untuk beban yang hanya beroperasi satu giliran. Keterkaitan: memakai Bab 3 subbab C dan E; komponen ini menjadi pembilang waktu balik modal subbab D dan bagian laporan Bab 15 subbab E.

</details>

<details>
<summary>C. Estimasi Biaya Investasi Bank Kapasitor dan Umur Pakainya</summary>

**Brief:** Tujuan: pembaca dapat menyusun estimasi investasi bank kapasitor lengkap dengan komponen dan umur pakainya. Cakupan: komponen investasi yaitu harga bank per kvar, pengendali faktor daya, panel dan pengaman, kabel dan pemasangan, serta komisioning, gambaran orde harga per kvar yang sangat bervariasi per pasar dan waktu sehingga wajib perlu verifikasi penawaran terkini dan tidak ditulis angka pasti di sini, umur pakai kapasitor daya sebagai gambaran 8 sampai 15 tahun bergantung suhu dan harmonisa yang perlu verifikasi lembar data, praktik meminta beberapa penawaran dan mencatat asumsi kurs bila komponen impor, dan latihan menyusun struktur estimasi untuk dua ukuran bank tanpa mengisi angka pasar. Kedalaman: dua latihan penyusunan struktur estimasi dengan daftar komponen lengkap. Notasi: komponen biaya sebagai senarai bernomor; umur tahun sebagai rentang gambaran; tidak ada angka rupiah pasti karena variasi pasar dan penanda perlu verifikasi dipasang eksplisit. Asumsi dan batas: subbab sengaja tidak memberi angka harga agar tidak menyesatkan; angka nyata diambil dari penawaran yang berlaku saat evaluasi. Kesalahan umum: memakai harga lama atau harga luar negeri tanpa penyesuaian sehingga waktu balik modal tampak terlalu pendek. Keterkaitan: memakai spesifikasi bank Bab 10 subbab E; komponen ini menjadi penyebut waktu balik modal subbab D dan bagian investasi Bab 15 subbab E.

</details>

<details>
<summary>D. Perhitungan Waktu Balik Modal secara Sederhana</summary>

**Brief:** Tujuan: pembaca dapat menghitung waktu balik modal sederhana dan menafsirkan hasilnya untuk keputusan. Cakupan: rumus waktu balik modal sebagai investasi dibagi penghematan tahunan tanpa diskonto sebagai evaluasi orde pertama, contoh dengan investasi angka contoh dan penghematan dari subbab B yang menghasilkan waktu balik dalam tahun, kriteria penilaian umum bahwa proyek konservasi energi dengan balik modal di bawah umur pakai layak dipertimbangkan lanjut ke analisis lebih rinci, penyebutan keterbatasan metode sederhana yaitu mengabaikan nilai waktu uang, biaya pemeliharaan, dan penurunan kinerja sehingga keputusan final memerlukan analisis yang lebih lengkap di luar cakupan seri, dan latihan menghitung waktu balik tiga kasus. Kedalaman: tiga latihan perhitungan dengan satu pembahasan keterbatasan. Notasi: investasi rupiah; penghematan rupiah per tahun; waktu balik tahun satu desimal; umur pakai tahun dari subbab C sebagai pembanding. Asumsi dan batas: metode tanpa diskonto dinyatakan eksplisit sebagai penyederhanaan; angka investasi dalam latihan adalah angka contoh bukan harga pasar. Kesalahan umum: membandingkan waktu balik dengan umur kalender proyek bukan umur pakai komponen terlemah yaitu kapasitor. Keterkaitan: memakai subbab B dan C; perhitungan ini menjadi puncak evaluasi Bab 15 subbab E dan dasar rekomendasi subbab F.

</details>

<details>
<summary>E. Contoh Evaluasi Ekonomi Koreksi dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan satu evaluasi ekonomi utuh dari data teknis sampai kalimat rekomendasi. Cakupan: kasus pabrik Bab 3 subbab E dengan penghematan rugi 8,5 kW, 6000 jam operasi, tarif contoh sehingga penghematan energi rupiah tahunan dihitung dengan angka contoh yang ditandai, ditambah penghindaran denda reaktif angka contoh; investasi bank 62 kvar dengan komponen subbab C diisi angka contoh seragam untuk latihan; perhitungan waktu balik modal sekitar 1 sampai 2 tahun pada angka contoh; penilaian terhadap umur pakai 10 tahun sehingga layak; penyusunan kalimat rekomendasi tiga baris yang memisahkan fakta hitungan dari asumsi contoh; dan latihan mengulang evaluasi dengan satu parameter diubah. Kedalaman: satu evaluasi penuh enam langkah dengan pernyataan asumsi eksplisit dan satu latihan sensitivitas. Notasi: seluruh angka rupiah ditandai angka contoh latihan; satuan konsisten kW, kWh, rupiah, tahun; rekomendasi dibedakan dari hasil hitung dengan format kalimat. Asumsi dan batas: semua nilai uang adalah pedagogis; evaluasi nyata wajib memakai penawaran dan tarif berlaku yang perlu verifikasi. Kesalahan umum: menyajikan angka contoh sebagai estimasi pasar dalam dokumen sungguhan. Keterkaitan: merangkum Bab 12 dengan masukan Bab 3; evaluasi yang sama diulang pada data studi kasus Bab 15 subbab E sebagai latihan puncak.

</details>

</details>

<details>
<summary><strong>Bab 13: Aspek Keselamatan dan Pelepasan Muatan Kapasitor Koreksi</strong></summary>

**Fokus bab:** Membekali kesadaran dan prosedur minimum keselamatan bekerja pada bank kapasitor, khususnya energi tersimpan.

**Capaian bab:** Pembaca mampu menjelaskan bahaya tegangan sisa, menghitung orde waktu pelepasan, dan menjalankan daftar periksa keselamatan minimum.

**Batas bab:** Kesadaran dan prosedur minimum; prosedur keselamatan kerja rinci dan resmi milik berkas Keselamatan Kerja Kelistrikan.

<details>
<summary>A. Bahaya Energi Tersimpan pada Kapasitor yang Baru Diputus</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa bank kapasitor tetap berbahaya setelah diputus dari sumber. Cakupan: mekanisme bahwa kapasitor menyimpan energi W = ½CV² dan memutus sumber tidak menghilangkan muatan yang sudah tersimpan, tegangan sisa dapat bertahan pada nilai puncak saat pemutusan yaitu sekitar 311 volt untuk sistem 220 volt efektif, contoh menghitung energi tersimpan bank 25 kvar 220 volt yang ekuivalen kapasitansinya sekitar 1650 µF sehingga W sekitar 80 joule sebagai orde yang mampu menimbulkan cedera serius, perbandingan kualitatif bahwa puluhan joule pada tegangan ratusan volt berbahaya bagi tubuh manusia, dan rujukan tegas bahwa rincian fisiologis dan prosedur pertolongan milik berkas Keselamatan Kerja Kelistrikan, dan latihan menghitung energi tersimpan tiga bank berbeda kapasitas. Kedalaman: tiga latihan energi dengan satu pembahasan bahaya dua paragraf. Notasi: C farad dari konversi kvar dan volt melalui rumus Bab 5; V volt puncak dari efektif dengan faktor √2; W joule. Asumsi dan batas: perhitungan mengandaikan pemutusan pada puncak tegangan sebagai kasus terburuk; bank dengan resistansi pelepasan internal meluruh sendiri dengan waktu yang dihitung subbab B. Kesalahan umum: menganggap bank aman lima detik setelah breaker terbuka. Keterkaitan: memakai energi kapasitor Buku 5 Bab 10 subbab D dan rumus Bab 5 buku ini; waktu pelepasan subbab B dan prosedur rinci milik berkas Keselamatan Kerja Kelistrikan.

</details>

<details>
<summary>B. Resistansi Pelepasan Muatan dan Waktu Tunggu yang Aman</summary>

**Brief:** Tujuan: pembaca dapat menghitung orde waktu pelepasan muatan dan menetapkan waktu tunggu minimum. Cakupan: fungsi resistansi pelepasan yang dipasang permanen paralel dengan bank untuk menurunkan tegangan sisa dalam waktu tertentu setelah pemutusan, model peluruhan eksponensial v(t) = V₀ e^(−t/RC) dengan konstanta waktu τ = RC sebagai gambaran yang penurunan rincinya milik berkas rangkaian transien, contoh menghitung waktu turun dari 311 volt ke bawah 50 volt untuk bank dengan C sekitar 1650 µF dan R pelepasan 100 kiloohm yaitu sekitar 3τ atau 0,5 detik secara orde namun standar produk sering mensyaratkan waktu lebih panjang yang perlu verifikasi, praktik menetapkan waktu tunggu kerja beberapa menit sebagai margin berlapis di luar perhitungan, dan latihan menghitung waktu tunggu dua nilai R pelepasan. Kedalaman: dua latihan peluruhan dengan pembahasan margin berlapis. Notasi: τ = RC sekon; R kiloohm; C mikrofarad dengan konversi eksplisit; batas tegangan aman 50 volt disebut sebagai gambaran batas sentuh yang perlu verifikasi standar setempat. Asumsi dan batas: model RC murni mengabaikan induktansi dan rekatapan pengaman; angka batas aman dan waktu tunggu resmi mengikuti standar keselamatan setempat. Kesalahan umum: menghitung waktu tunggu hanya 3τ lalu bekerja tanpa verifikasi tegangan nol. Keterkaitan: memakai subbab A; verifikasi tegangan menjadi subbab C dan model transien lengkap milik berkas rangkaian orde satu di luar cakupan seri.

</details>

<details>
<summary>C. Prosedur Verifikasi Tidak Ada Tegangan sebelum Menyentuh</summary>

**Brief:** Tujuan: pembaca dapat menjalankan langkah verifikasi tegangan nol sebagai syarat mutlak sebelum menyentuh bagian bank. Cakupan: urutan konsep yaitu putus dan kunci sumber, tunggu waktu pelepasan subbab B, verifikasi tidak ada tegangan dengan alat ukur yang tepat pada setiap fasa ke fasa dan fasa ke bumi pada sisi kerja, uji alat verifikasi sebelum dan sesudah pemakaian pada sumber dikenal untuk memastikan alat tidak rusak, dan hanya setelah semua itu pekerjaan boleh dimulai dengan tetap memasang pembumian kerja bila prosedur setempat mensyaratkan, penegasan bahwa gambaran ini bukan pengganti prosedur resmi dan seluruh rincian milik berkas Keselamatan Kerja Kelistrikan, dan latihan mengurutkan enam langkah prosedur verifikasi. Kedalaman: satu latihan pengurutan enam langkah dengan penjelasan alasan tiap langkah. Notasi: langkah dinomori; istilah pembumian kerja didefinisikan satu kalimat; alat verifikasi disebut tanpa merek. Asumsi dan batas: urutan bersifat konsep minimum; prosedur resmi setempat dan izin kerja selalu mengikat dan perlu verifikasi. Kesalahan umum: memverifikasi hanya satu pasangan terminal lalu menganggap seluruh bank mati. Keterkaitan: memakai subbab B; daftar periksa minimum subbab E; prosedur lengkap dan resmi milik berkas Keselamatan Kerja Kelistrikan.

</details>

<details>
<summary>D. Batas Cakupan: Prosedur Rinci Milik Berkas Keselamatan Kerja Kelistrikan</summary>

**Brief:** Tujuan: pembaca dapat mengetahui dengan tegas batas buku ini dalam topik keselamatan dan memetakan keperluan lanjutnya. Cakupan: senarai topik yang sengaja tidak dibahas yaitu klasifikasi bahaya busur listrik, alat pelindung diri per kelas tegangan, prosedur izin kerja dan penguncian-penandaan rinci, pertolongan pertama sengatan listrik, kompetensi dan sertifikasi pekerja, dan regulasi keselamatan kerja nasional, rujukan tiap topik ke berkas Keselamatan Kerja Kelistrikan dengan pernyataan bahwa berkas itu pemilik sah seluruh prosedur resmi, alasan pembatasan yaitu keselamatan menuntut dokumen prosedural utuh bukan pengantar yang terpotong, dan latihan memetakan lima kebutuhan kerja ke berkas rujukannya. Kedalaman: lima latihan pemetaan dengan penjelasan batas dua paragraf. Notasi: topik keselamatan dinamai dengan istilah Indonesia baku; penguncian-penandaan disebut sebagai padanan prosedur lockout-tagout satu kali untuk pencarian rujukan. Asumsi dan batas: tidak ada prosedur keselamatan yang boleh dijalankan hanya bermodal bab ini; bab ini hanya membangun kesadaran dan arah rujukan. Kesalahan umum: menganggap pengetahuan pengantar cukup untuk memimpin pekerjaan bertegangan. Keterkaitan: menutup subbab A sampai C dengan pagar rujukan; berkas Keselamatan Kerja Kelistrikan berada pada kategori yang sama dalam direktori blueprint ini.

</details>

<details>
<summary>E. Daftar Periksa Keselamatan Minimum untuk Pekerjaan Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat menyusun dan memakai daftar periksa keselamatan minimum sebagai kebiasaan kerja. Cakupan: daftar periksa tujuh butir sebagai senarai bernomor yaitu pastikan kompetensi dan izin, putus dan kunci sumber, verifikasi alat ukur sebelum pakai, tunggu waktu pelepasan, verifikasi tegangan nol semua pasangan terminal, pasang pembumian kerja bila disyaratkan, dan catat setiap langkah pada formulir kerja, latihan menyusun daftar periksa versi pribadi dari tujuh butir tersebut dengan kolom verifikasi, penegasan bahwa daftar minimum tidak menggantikan prosedur resmi subbab D, kebiasaan meninjau ulang daftar setelah setiap pekerjaan sebagai umpan balik, dan latihan menilai tiga cuplikan laporan kerja terhadap daftar periksa. Kedalaman: dua latihan yaitu penyusunan daftar pribadi dan penilaian tiga laporan. Notasi: butir dinomori 1 sampai 7; kolom verifikasi dinyatakan ada atau tidak beserta paraf; tidak ada simbol teknik lain. Asumsi dan batas: daftar berlaku untuk pekerjaan bank kapasitor tegangan rendah instalasi; tegangan menengah dan tinggi menuntut prosedur tambahan milik berkas Keselamatan Kerja Kelistrikan. Kesalahan umum: mencontreng daftar tanpa benar-benar menjalankan butirnya yaitu formalisme yang justru berbahaya. Keterkaitan: merangkum Bab 13; daftar ini menjadi bagian rencana kerja studi kasus Bab 15 subbab F dan kebiasaan verifikasi Buku 12.

</details>

</details>

<details>
<summary><strong>Bab 14: Gambaran Standar dan Aturan Faktor Daya</strong></summary>

**Fokus bab:** Memberi peta lanskap regulasi faktor daya dan keterampilan menelusuri dokumen resmi yang berlaku.

**Capaian bab:** Pembaca mampu menggambarkan jenis ketentuan yang lazim ada, menyadari status gambaran seluruh isinya, dan menelusuri dokumen regulasi terkini secara mandiri.

**Batas bab:** Gambaran dan cara penelusuran; tidak ada satu pun angka atau ketentuan di bab ini yang boleh dikutip sebagai aturan resmi tanpa verifikasi dokumen sumber.

<details>
<summary>A. Ketentuan Umum Batas Faktor Daya Minimum Pelanggan (perlu verifikasi dokumen resmi)</summary>

**Brief:** Tujuan: pembaca dapat mengenali bentuk ketentuan batas faktor daya minimum yang lazim ada tanpa mengutip angka sebagai aturan. Cakupan: gambaran bahwa perjanjian jual beli tenaga listrik lazim memuat batas cos φ minimum pelanggan misalnya pada orde 0,85 tertinggal dengan angka pasti berbeda per golongan tarif dan per negara yang seluruhnya perlu verifikasi dokumen resmi, bentuk ketentuan biasanya disertai periode pengukuran dan pengecualian golongan tertentu, konsekuensi umum pelanggaran batas yaitu pengenaan biaya reaktif sesuai subbab B, cara membaca ketentuan yaitu temukan dokumen tarif berlaku lalu periksa pasal faktor dayanya, dan latihan menyusun tiga pertanyaan penelusuran untuk menemukan angka resmi yang berlaku bagi satu golongan pelanggan. Kedalaman: tiga latihan penyusunan pertanyaan penelusuran dengan penjelasan bentuk ketentuan dua paragraf. Notasi: angka disebut sebagai orde gambaran dengan penanda perlu verifikasi pada setiap kemunculan; istilah golongan tarif dipakai generik tanpa nama produk regulasi. Asumsi dan batas: seluruh isi subbab gambaran umum lintas yurisdiksi bukan pernyataan aturan Indonesia yang berlaku hari ini; dokumen resmi ditelusuri melalui subbab E. Kesalahan umum: menulis angka gambaran ke dalam dokumen kontrak atau laporan resmi. Keterkaitan: memakai konsep cos φ Bab 7; skema biaya pelanggarannya subbab B dan cara penelusuran dokumennya subbab E.

</details>

<details>
<summary>B. Gambaran Skema Tarif Reaktif dan Denda Faktor Daya</summary>

**Brief:** Tujuan: pembaca dapat mengenali bentuk-bentuk skema pembiayaan daya reaktif yang lazim dipakai utilitas. Cakupan: gambaran tiga bentuk skema yaitu biaya kvarh atau kVAh berlebih di atas ambang, denda persentase dari tagihan aktif bila cos φ rata-rata di bawah batas, dan tarif ganda aktif-reaktif terpisah untuk pelanggan besar, penjelasan bahwa bentuk apa pun tujuannya sama yaitu membuat pelanggan menanggung biaya arus reaktif yang dihasilkannya, catatan bahwa pelanggan rumah tangga kecil umumnya tidak dikenakan skema reaktif sehingga masalahnya adalah rugi dan kapasitas sistem, penegasan bahwa angka ambang dan tarif seluruhnya perlu verifikasi dokumen tarif berlaku, dan latihan mengklasifikasikan tiga cuplikan klausul tarif ke bentuk skemanya. Kedalaman: tiga latihan klasifikasi skema dengan penjelasan tujuan satu paragraf. Notasi: bentuk skema dinamai konsisten; satuan kvarh dan kVAh disebut sebagai satuan penagihan reaktif pada kemunculan pertama; tidak ada angka tarif. Asumsi dan batas: cuplikan klausul dalam latihan adalah karangan pedagogis; klausul nyata diperoleh dari dokumen tarif yang ditelusuri subbab E. Kesalahan umum: menjanjikan penghematan denda kepada pelanggan rumah tangga yang sebenarnya tidak terkena skema reaktif. Keterkaitan: memakai subbab A; komponen denda ini masuk evaluasi ekonomi Bab 12 subbab B sebagai penghematan penghindaran.

</details>

<details>
<summary>C. Standar Kualitas Daya yang Menyentuh Aspek Faktor Daya (perlu verifikasi)</summary>

**Brief:** Tujuan: pembaca dapat memetakan hubungan faktor daya dengan dokumen standar kualitas daya secara umum. Cakupan: gambaran bahwa standar kualitas daya mengatur antara lain batas tegangan, frekuensi, harmonisa, dan ketidakseimbangan yang beberapa pasalnya beririsan dengan praktik koreksi faktor daya misalnya batas harmonisa yang membatasi pula pemasangan kapasitor polos, pengenalan bahwa standar internasional dan nasional ada berlapis dan nomor serta edisi yang berlaku perlu verifikasi karena selalu diperbarui, hubungan dengan buku ini yaitu risiko resonansi Bab 9 dan harmonisa Bab 11 adalah alasan mengapa standar kualitas daya wajib dibaca sebelum memasang bank besar, cara membaca standar yaitu mulai dari daftar isi lalu cari kata kunci faktor daya dan kapasitor, dan latihan menyusun tiga kata kunci penelusuran standar untuk satu rencana pemasangan. Kedalaman: tiga latihan kata kunci dengan penjelasan lapisan standar dua paragraf. Notasi: standar disebut generik tanpa nomor karena nomor berlaku perlu verifikasi; kata kunci sebagai istilah pencarian. Asumsi dan batas: tidak ada nomor standar yang dikutip agar tidak menyesatkan dengan edisi kedaluwarsa; penomoran ditelusuri melalui subbab E. Kesalahan umum: merujuk nomor standar dari ingatan atau dari dokumen lama tanpa memeriksa edisi berlaku. Keterkaitan: memakai Bab 9 dan Bab 11 sebagai konteks teknis; cara penelusuran dokumen subbab E; pengukuran kualitas dayanya Buku 12 dan analisisnya Buku 11.

</details>

<details>
<summary>D. Posisi Aturan Lokal PLN dan Regulator Energi (perlu verifikasi dokumen terkini)</summary>

**Brief:** Tujuan: pembaca dapat menempatkan hierarki dokumen aturan faktor daya di Indonesia secara umum tanpa mengutip isinya. Cakupan: gambaran hierarki bahwa regulasi sektor ketenagalistrikan diterbitkan regulator, ketentuan tarif dan mutu layanan ditetapkan pemerintah berdasarkan usulan utilitas negara, dan aturan teknis sambungan serta perjanjian jual beli diterbitkan utilitas yaitu PLN sebagai gambaran posisi bukan kutipan isi, penjelasan bahwa angka faktor daya minimum dan skema reaktif bagi pelanggan Indonesia berada pada lapisan tarif dan perjanjian tersebut sehingga dokumen itulah yang wajib ditemukan, penegasan perlu verifikasi dokumen terkini karena edisi berubah seiring waktu, larangan mengutip bab ini sebagai sumber ketentuan, dan latihan menyusun jalur penelusuran tiga lapis untuk satu pertanyaan ketentuan. Kedalaman: satu latihan jalur penelusuran tiga lapis dengan penjelasan hierarki dua paragraf. Notasi: lapisan dokumen dinamai regulator, pemerintah, dan utilitas; nama PLN disebut sebagai utilitas negara yang posisinya gambaran. Asumsi dan batas: hierarki bersifat gambaran umum struktur regulasi; isi tiap dokumen tidak dikutip sama sekali dan wajib ditelusuri sendiri. Kesalahan umum: menyandarkan keputusan investasi pada gambaran hierarki tanpa membuka dokumen tarif yang berlaku. Keterkaitan: memakai subbab A sampai C bab ini; keterampilan penelusuran konkretnya menjadi Bab 14 subbab E dan catatan sumbernya dipakai laporan Bab 15 subbab F.

</details>

<details>
<summary>E. Cara Menelusuri Dokumen Regulasi yang Berlaku saat Ini</summary>

**Brief:** Tujuan: pembaca dapat menjalankan prosedur penelusuran dokumen regulasi terkini secara mandiri dan terverifikasi. Cakupan: prosedur lima langkah yaitu identifikasi jenis dokumen yang dibutuhkan dari subbab A sampai D, cari di situs resmi penerbitnya yaitu regulator dan utilitas, periksa tanggal penetapan dan status berlaku pada dokumen, unduh dan baca pasal yang relevan dengan mencatat nomor dan tanggalnya, dan konfirmasi ke layanan pelanggan resmi bila meragukan, kebiasaan mencatat sumber dengan lengkap yaitu nama dokumen, nomor, tanggal, dan pasal agar temuan dapat diaudit ulang, peringatan terhadap sumber sekunder seperti blog dan dokumen salinan yang mungkin kedaluwarsa, dan latihan menerapkan prosedur untuk menemukan ketentuan faktor daya bagi satu golongan pelanggan fiktif sebagai skenario. Kedalaman: satu latihan skenario penelusuran lima langkah dengan format catatan sumber. Notasi: catatan sumber berformat nama, nomor, tanggal, pasal; tidak ada tautan atau angka ketentuan di buku ini. Asumsi dan batas: latihan bersifat skenario karena isi dokumen berubah; hasil penelusuran nyata selalu perlu verifikasi silang ke penerbit resmi. Kesalahan umum: mengutip dokumen turunan tanpa memeriksa apakah dokumen induknya masih berlaku. Keterkaitan: menutup Bab 14 dan menjadi keterampilan wajib untuk seluruh penanda perlu verifikasi di seri ini; hasil penelusuran menjadi lampiran laporan studi kasus Bab 15 subbab F.

</details>

</details>

<details>
<summary><strong>Bab 15: Studi Kasus Perbaikan Faktor Daya Beban Industri dengan Angka Nyata</strong></summary>

**Fokus bab:** Workshop terpadu memperbaiki faktor daya satu pabrik kecil dari data awal sampai rekomendasi bertahap dan rencana verifikasi.

**Capaian bab:** Pembaca mampu menjalankan proyek koreksi lengkap secara hitungan termasuk pemeriksaan risiko dan evaluasi ekonomi.

**Batas bab:** Satu fasa ekuivalen pedagogis sinusoidal dengan harmonisa diperiksa terpisah; versi tiga fasa penuh milik Buku 10; angka uang adalah contoh.

<details>
<summary>A. Data Pabrik: Daya Aktif, Faktor Daya Awal, dan Tegangan Suplai</summary>

**Brief:** Tujuan: pembaca dapat menerima dan menata data awal proyek koreksi sebagai dasar seluruh langkah berikut. Cakupan: kasus pabrik pengolahan kecil dengan P = 150 kW pada cos φ 0,70 tertinggal, suplai digambarkan satu fasa ekuivalen 220 volt untuk pedagogi dengan catatan pabrik nyata tiga fasa dan perhitungan per fasanya identik polanya milik Buku 10, jam operasi 5000 jam per tahun, resistansi rantai layanan 0,04 ohm, daya hubung singkat titik pasang 3 MVA, dan profil beban minimum malam 40 persen; penataan data sebagai senarai bernomor besaran dan nilai; perhitungan besaran turunan awal yaitu S sekitar 214 kVA, Q sekitar 150 kvar, dan arus sekitar 974 ampere; dan pemeriksaan kelengkapan data terhadap kebutuhan langkah B sampai F. Kedalaman: satu penataan data penuh dengan tiga besaran turunan dan satu daftar periksa kelengkapan. Notasi: P kW; S kVA; Q kvar; arus ampere; jam per tahun; ohm; MVA; profil beban persen terhadap puncak. Asumsi dan batas: gambaran satu fasa ekuivalen dinyatakan eksplisit sebagai penyederhanaan pedagogis; angka uang dan tarif pada subbab E adalah contoh latihan. Kesalahan umum: mulai menghitung Q_c sebelum data profil beban minimum tersedia padahal itu penentu langkah bank. Keterkaitan: memakai rumus dasar Bab 2 subbab D; data ini menjadi masukan seluruh subbab berikut dan merangkum kebutuhan data Bab 7 dan Bab 9.

</details>

<details>
<summary>B. Menghitung Q_c Target dan Kapasitansi Bank Kapasitor yang Diperlukan</summary>

**Brief:** Tujuan: pembaca dapat menghitung kebutuhan kompensasi dan kapasitansi bank dari data subbab A. Cakupan: pemilihan target 0,95 tertinggal dengan alasan Bab 7 subbab D; perhitungan Q_c = 150 × (tan 45,6° − tan 18,2°) sekitar 150 × (1,02 − 0,33) sekitar 104 kvar; perhitungan arus setelah koreksi sekitar 689 ampere dari I = P/(V cos φ); perhitungan kapasitansi total per fasa ekuivalen C = Q_c/(ωV²) sekitar 6800 µF; keputusan membagi menjadi bank bertahap enam langkah mengikuti pola Bab 10 subbab E dengan langkah terkecil cukup halus untuk beban minimum 40 persen; uji beban minimum yaitu Q_L malam sekitar 60 kvar sehingga langkah terkecil 12 kvar tidak menyebabkan leading; dan latihan mengulang perhitungan untuk target 0,90. Kedalaman: satu kasus penuh enam langkah dengan uji beban minimum dan satu latihan variasi target. Notasi: tan φ dari cos φ melalui identitas yang dinyatakan; Q_c kvar; C mikrofarad; arus ampere; langkah kvar dalam senarai. Asumsi dan batas: perhitungan sinusoidal; dampak harmonisa pada ukuran dan jenis bank diperiksa subbab C sebelum spesifikasi final. Kesalahan umum: menetapkan bank tetap 104 kvar tanpa uji beban minimum sehingga malam hari leading. Keterkaitan: memakai Bab 5 dan Bab 7; hasil uji resonansi dan harmonisa subbab C dapat mengubah spesifikasi menjadi bank dengan reaktor.

</details>

<details>
<summary>C. Memeriksa Risiko Resonansi dan Arus Lebih Harmonisa</summary>

**Brief:** Tujuan: pembaca dapat menjalankan pemeriksaan risiko ganda sebelum spesifikasi bank dinyatakan final. Cakupan: perhitungan orde resonansi dengan S_sc = 3000 kVA dan Q_c = 104 kvar yaitu √(3000/104) sekitar 5,4 yang jatuh sangat dekat harmonisa orde 5 pada 250 Hz yaitu temuan kritis; penjelasan bahwa kedekatan ini akan mengamplifikasi tegangan dan arus harmonisa sesuai Bab 9 subbab C; evaluasi opsi yaitu memecah bank ke beberapa titik pasang sehingga Q_c per titik lebih kecil dan orde resonansinya naik, atau memasang reaktor detuned rasio 7 persen dengan rujukan perhitungan ke Buku 11 Bab 13, perhitungan arus kapasitor pada spektrum contoh subbab Bab 11 subbab E yang dengan amplifikasi menjadi tidak dapat diterima; dan keputusan rekomendasi bank dengan reaktor detuned. Kedalaman: satu kasus pemeriksaan penuh lima langkah dengan keputusan beralasan. Notasi: orde resonansi satu desimal; S_sc kVA; Q_c kvar; rasio reaktor persen sebagai gambaran merujuk Buku 11; arus kapasitor kelipatan nominal. Asumsi dan batas: S_sc angka contoh perlu verifikasi data utilitas; keputusan reaktor menuntut perhitungan rinci Buku 11 Bab 13 yang tidak diulang di sini. Kesalahan umum: melanjutkan spesifikasi bank polos karena perhitungan Q_c sudah benar padahal pemeriksaan resonansi gagal. Keterkaitan: memakai Bab 9 subbab B dan E serta Bab 11 subbab B sampai D; rekomendasi reaktor menjadi bagian laporan subbab F dan perhitungannya Buku 11 Bab 13.

</details>

<details>
<summary>D. Menghitung Penurunan Arus Saluran dan Penghematan Rugi</summary>

**Brief:** Tujuan: pembaca dapat menghitung manfaat arus dan rugi dari koreksi sebagai komponen ekonomi utama. Cakupan: penurunan arus dari 974 ke 689 ampere atau sekitar 29 persen; perhitungan rugi sebelum yaitu I²R = 974² × 0,04 sekitar 38,0 kW dan sesudah sekitar 19,0 kW; penghematan rugi sekitar 19 kW; perhitungan energi hemat tahunan 19 × 5000 jam = 95.000 kWh; pemeriksaan indikator persen rugi terhadap P sebelum sekitar 25 persen yang tinggi karena R contoh besar dan sesudah sekitar 12,5 persen; catatan bahwa pembebasan kapasitas transformator dari Bab 2 subbab E dihitung terpisah sebagai manfaat non-energi; dan latihan menghitung manfaat untuk profil data berbeda. Kedalaman: satu kasus penuh enam langkah dan satu latihan mandiri. Notasi: arus ampere; rugi dan hemat kW; energi kWh; persen rugi dua desimal; kapasitas kVA disebut terpisah. Asumsi dan batas: R contoh 0,04 ohm membuat persen rugi tinggi secara pedagogis; angka nyata sistem distribusi lebih kecil dan perlu verifikasi data lapangan. Kesalahan umum: menggandakan penghematan dengan menghitung energi yang sama sebagai penghematan tagihan dan kapasitas sekaligus. Keterkaitan: memakai Bab 3 dan Bab 2; angka penghematan ini menjadi masukan evaluasi subbab E.

</details>

<details>
<summary>E. Evaluasi Ekonomi: Investasi, Penghematan, dan Waktu Balik Modal</summary>

**Brief:** Tujuan: pembaca dapat menyusun evaluasi ekonomi studi kasus lengkap dengan pemisahan tegas angka contoh dari metode. Cakupan: komponen penghematan yaitu energi rugi 95.000 kWh per tahun dikali tarif contoh yang ditandai angka latihan misalnya menghasilkan nilai rupiah contoh, ditambah penghindaran denda reaktif angka contoh, ditambah nilai tunda upgrade kapasitas yang dicatat kualitatif; komponen investasi yaitu bank 104 kvar dengan reaktor detuned yang biaya per kvar-nya lebih tinggi daripada bank polos sebagai catatan arah tanpa angka pasar, ditambah panel, pengendali, pemasangan, dan komisioning dengan seluruh angka rupiah sebagai contoh latihan; perhitungan waktu balik modal sederhana investasi dibagi penghematan tahunan; penilaian terhadap umur pakai 10 tahun; dan pernyataan sensitivitas bahwa kenaikan tarif atau jam operasi memperpendek balik modal. Kedalaman: satu evaluasi penuh lima langkah dengan pernyataan status angka contoh di setiap butir uang. Notasi: rupiah per tahun dan rupiah investasi sebagai angka contoh bertanda; waktu balik tahun satu desimal; komponen dipisah baris penghematan dan pengeluaran. Asumsi dan batas: semua angka uang pedagogis; evaluasi nyata wajib memakai penawaran dan tarif berlaku sesuai Bab 12 subbab C dan Bab 14. Kesalahan umum: menghapus tanda angka contoh saat menyalin evaluasi ke dokumen sungguhan. Keterkaitan: memakai Bab 12 seluruhnya dan hasil subbab D; hasil evaluasi menjadi bahan rekomendasi subbab F.

</details>

<details>
<summary>F. Menyusun Rekomendasi Koreksi Bertahap dan Rencana Verifikasinya</summary>

**Brief:** Tujuan: pembaca dapat menutup studi kasus dengan dokumen rekomendasi dan rencana verifikasi yang dapat dijalankan. Cakupan: struktur rekomendasi enam butir yaitu spesifikasi bank 104 kvar bertahap enam langkah dengan reaktor detuned rasio 7 persen yang perhitungannya merujuk Buku 11 Bab 13, titik pemasangan kombinasi terpusat dan per beban motor besar sesuai Bab 6 subbab A, setelan pengendali target 0,93 dengan pita mati dan tunda waktu dari Bab 10 subbab D, daftar perlengkapan dan keselamatan dari Bab 6 subbab C dan Bab 13 subbab E, ringkasan manfaat arus, rugi, energi, dan kapasitas dari subbab D, dan rencana verifikasi setelah komisioning yaitu pengukuran cos φ dan arus per keadaan beban, pemeriksaan spektrum harmonisa, dan pemantauan suhu kapasitor dengan rujukan alat ke Buku 12; latihan menyusun rekomendasi untuk profil pabrik berbeda. Kedalaman: satu penyusunan rekomendasi penuh enam butir dengan rencana verifikasi tiga kegiatan dan satu latihan. Notasi: butir rekomendasi dinomori; parameter setelan disebut dengan nilainya dari bab sumber; kegiatan verifikasi dinyatakan besaran yang diukur dan alatnya secara rujukan. Asumsi dan batas: rekomendasi bersifat hitungan di atas kertas; pelaksanaan menuntut survei lapangan, penawaran, dan izin kerja yang sah. Kesalahan umum: menyerahkan rekomendasi tanpa rencana verifikasi sehingga keberhasilan koreksi tidak pernah terkonfirmasi. Keterkaitan: merangkum Buku 6 seluruhnya; verifikasi pengukuran menjadi Buku 12, perhitungan reaktor Buku 11 Bab 13, dan versi tiga fasa pabrik nyata Buku 10.

</details>

</details>

</details>
<details>
<summary><strong>Buku 7: Resonansi dan Rangkaian Tertala</strong></summary>

**Fokus:** Fenomena resonansi pada rangkaian RLC seri dan paralel: frekuensi resonansi, faktor kualitas, lebar pita, selektivitas, tegangan lebih, resonansi dengan rugi kumparan, rangkaian penalaan, serta bahaya dan peredaman resonansi pada sistem tenaga.

**Posisi dalam seri:** Buku ketujuh dari dua belas; memadukan bahasa impedansi dan admitansi Buku 3 dengan analisis jaringan Buku 4 menjadi fenomena bergantung frekuensi, prasyarat langsung filter Buku 8, dan pelengkap konteks daya untuk risiko resonansi kapasitor koreksi Buku 6 Bab 9 serta resonansi harmonisa Buku 11.

**Prasyarat:** Buku 3 seluruhnya khususnya reaktansi dan perilakunya terhadap frekuensi Bab 3 dan Bab 4, admitansi Bab 6, gabungan seri-paralel Bab 7 sampai Bab 9, dan model elemen nyata Bab 14; Buku 4 untuk analisis jaringan; konsep daya reaktif dan energi tersimpan Buku 5 Bab 9 dan Bab 10; aljabar kompleks Buku 2.

**Jalur inti dan pengayaan:** Bab 1 sampai Bab 11 jalur inti fenomena dan karakteristik; Bab 12 penerapan penalaan dengan pagar batas yang tegas; Bab 13 dan Bab 14 wajib bagi praktisi sistem tenaga; Bab 15 studi kasus perancangan berangka.

**Capaian pembelajaran:** Pembaca mampu menghitung frekuensi resonansi dan faktor kualitas untuk rangkaian seri maupun paralel termasuk pengaruh rugi kumparan, menurunkan lebar pita dan menilai selektivitas, mengevaluasi risiko tegangan lebih saat resonansi, merancang rangkaian tertala untuk spesifikasi frekuensi tengah dan lebar pita, serta mengidentifikasi dan meredam resonansi yang tidak diinginkan pada instalasi tenaga.

**Batas cakupan:** Fungsi alih, diagram Bode, dan filter bertingkat milik Buku 8; resonansi dalam konteks pemilihan kapasitor koreksi telah dibahas Buku 6 Bab 9 dan buku ini melengkapi teorinya; resonansi dalam konteks harmonisa sistem milik Buku 11; penerapan radio rinci di luar cakupan seri sehingga Bab 12 dibatasi hanya pada rangkaian tertala sebagai beban dan kopling, pemilihan L dan C variabel, rentang penalaan, dan selektivitas, bukan front-end radio frekuensi, pencampur frekuensi, penguat frekuensi antara, antena, atau rantai penerima lengkap.

<details>
<summary><strong>Bab 1: Fenomena Resonansi dalam Rangkaian RLC</strong></summary>

**Fokus bab:** Membangun gambaran fenomena resonansi dari sisi reaktansi, energi, dan analogi sebelum rumus diperkenalkan.

**Capaian bab:** Pembaca mampu mendefinisikan resonansi, menjelaskan pertukaran energi L-C, memakai analogi massa-pegas, dan membedakan resonansi seri serta paralel.

**Batas bab:** Gambaran fenomena; syarat dan rumus resonansi milik Bab 2 dan Bab 8; faktor kualitas milik Bab 5 dan Bab 9.

<details>
<summary>A. Definisi Resonansi sebagai Kondisi Reaktansi Total Bernilai Nol</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan resonansi dari kondisi reaktansi dan mengenalinya pada data impedansi. Cakupan: definisi resonansi seri sebagai keadaan X_L + X_C = 0 sehingga impedansi total menjadi resistif murni, akibat langsung yaitu tegangan dan arus sefasa yang menjadi ciri terukur resonansi, pengaitan dengan keadaan X total nol yang telah disiapkan Buku 3 Bab 12 subbab C, pernyataan bahwa definisi paralel yang setara adalah B total nol dan ditunda ke Bab 8, contoh mengenali resonansi dari tiga data impedansi pada frekuensi berbeda, dan latihan mengidentifikasi kondisi resonan pada empat data. Kedalaman: empat latihan identifikasi dengan alasan per data. Notasi: X_L dan X_C ohm bertanda sesuai konvensi Buku 1 Bab 12; Z = R + jX dengan X = 0 sebagai penanda; sudut 0 derajat sebagai ciri fasa. Asumsi dan batas: definisi berlaku untuk rangkaian linier pada satu frekuensi; resonansi pada gelombang tak sinusoidal berkaitan dengan harmonisa dan menjadi Buku 11. Kesalahan umum: mengira resonansi berarti arus maksimum padahal pada paralel justru impedansi maksimum dan arus sumber minimum. Keterkaitan: memakai Buku 3 Bab 5 subbab B dan Bab 12 subbab C; penurunan syaratnya Bab 2 subbab A dan versi paralel Bab 8 subbab A.

</details>

<details>
<summary>B. Pertukaran Energi antara Induktor dan Kapasitor saat Resonansi</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan resonansi sebagai pertukaran energi penuh antara dua penyimpan. Cakupan: mekanisme bahwa saat energi medan magnet induktor maksimum maka energi medan listrik kapasitor nol dan sebaliknya sesuai siklus Buku 5 Bab 9 subbab C dan Bab 10 subbab C yang berselisih seperempat periode, akibat pada resonansi bahwa daya reaktif keduanya saling meniadakan persis sehingga sumber hanya memasok daya aktif rugi R, gambaran sumber yang melihat rangkaian seolah murni resistif, contoh kuantitatif kecil energi berpindah antara L = 0,1 H dan C = 100 µF pada kondisi resonan, dan latihan menjelaskan urutan empat tahap pertukaran energi. Kedalaman: satu contoh kuantitatif kecil dan satu latihan urutan tahap. Notasi: W joule pada L dan C; tahap dinamai dari keadaan arus dan tegangan elemen; Q_L dan Q_C var yang saling meniadakan dinyatakan bertanda. Asumsi dan batas: gambaran mengandaikan rugi kecil; dengan rugi besar pertukaran tidak sempurna dan sebagian energi tetap diambil sumber tiap siklus yang kuantifikasinya Bab 5. Kesalahan umum: membayangkan energi hilang saat berpindah padahal pada elemen ideal ia utuh berganti bentuk. Keterkaitan: memakai energi elemen Buku 5 Bab 9 dan Bab 10; kuantifikasi kualitas pertukaran menjadi faktor kualitas Bab 5 subbab A.

</details>

<details>
<summary>C. Gambaran Analogi Mekanis Sistem Massa-Pegas untuk Resonansi</summary>

**Brief:** Tujuan: pembaca dapat memakai analogi mekanis untuk membangun intuisi resonansi dan batas pemakaiannya. Cakupan: pasangan analogi yaitu massa sebagai induktansi, kekakuan pegas sebagai kebalikan kapasitansi, gesekan viscous sebagai resistansi, gaya dorong sebagai sumber, dan kecepatan sebagai arus, fenomena resonansi mekanis yaitu amplitudo terbesar saat frekuensi dorong sama dengan frekuensi alami, contoh sehari-hari mendorong ayunan pada waktu yang tepat sebagai resonansi, pernyataan batas analogi bahwa ia alat intuisi bukan alat hitung sehingga seluruh perhitungan tetap dengan rumus listrik, dan latihan memasangkan lima besaran mekanis dengan besaran listriknya. Kedalaman: lima latihan pemasangan analogi dengan pernyataan batas satu paragraf. Notasi: pasangan analogi dinyatakan sebagai senarai berpasangan; tidak ada simbol mekanis formal karena analogi tidak dipakai menghitung. Asumsi dan batas: analogi berlaku untuk sistem linier kedua pihak; gesekan statis dan saturasi tidak memiliki pasangan yang rapi. Kesalahan umum: menurunkan rumus resonansi dari analogi lalu membawa konstanta mekanis ke perhitungan listrik. Keterkaitan: menjadi jembatan intuisi bagi Bab 2 dan Bab 5; analogi yang sama lazim dipakai pada berkas Mekanika di kategori FISIKA sebagai rujukan silang konsep tanpa salin isi.

</details>

<details>
<summary>D. Dua Jenis Rangkaian Resonansi: Seri dan Paralel</summary>

**Brief:** Tujuan: pembaca dapat membedakan dua jenis resonansi dari struktur dan perilaku makronya. Cakupan: pengenalan resonansi seri yaitu L dan C terseri dengan arus sama dan impedansi minimum, pengenalan resonansi paralel yaitu L dan C berparalel dengan tegangan sama dan admitansi minimum, perlawanan perilaku makro kedua jenis yaitu arus maksimum melawan arus sumber minimum, pratinjau bahwa faktor kualitas dan lebar pita memiliki padanan di kedua jenis dengan rumus berbeda, contoh mengenali jenis dari dua gambar rangkaian sederhana, dan latihan mengklasifikasikan lima topologi RLC. Kedalaman: lima latihan klasifikasi dengan pernyataan ciri makro per topologi. Notasi: istilah seri dan paralel merujuk kedudukan L dan C satu sama lain bukan terhadap sumber; ciri impedansi minimum dan admitansi minimum dinyatakan berpasangan. Asumsi dan batas: klasifikasi untuk topologi dasar; topologi campuran dapat bersifat seri pada satu frekuensi dan paralel pada frekuensi lain yang analisisnya memakai alat Buku 4. Kesalahan umum: mengklasifikasikan dari letak sumber padahal yang menentukan adalah hubungan L terhadap C. Keterkaitan: menjadi peta isi Bab 2 sampai Bab 7 untuk seri dan Bab 8 sampai Bab 10 untuk paralel; perbandingan sistematis keduanya Bab 11.

</details>

<details>
<summary>E. Contoh Gejala Resonansi yang Dapat Diamati di Laboratorium</summary>

**Brief:** Tujuan: pembaca dapat mengenali gejala resonansi dari pengamatan laboratorium sederhana sebelum teori rincinya. Cakupan: senarai lima gejala teramati yaitu arus sumber memuncak pada satu frekuensi untuk rangkaian seri, tegangan L atau C jauh melampaui tegangan sumber, pergeseran fasa tegangan-arus melewati nol tepat di frekuensi puncak, lampu indikator pada cabang resonan paralel yang redup saat frekuensi resonansi karena arus sumber minimum, dan perubahan tajam perilaku terhadap perubahan kecil frekuensi di sekitar puncak, gambaran prosedur pengamatan menyapu frekuensi pembangkit sinyal sambil mencatat arus, penegasan bahwa aspek alat dan prosedur ukur rinci milik Buku 12, dan latihan memprediksi gejala untuk dua konfigurasi sebelum praktikum. Kedalaman: dua latihan prediksi gejala dengan gambaran prosedur satu paragraf. Notasi: gejala dinyatakan besaran yang diamati dan arah perubahannya; frekuensi sapuan dalam hertz; tidak ada angka pasti karena bergantung komponen praktikum. Asumsi dan batas: pengamatan mengandaikan pembangkit sinyal dan alat ukur tersedia; keselamatan praktikum tegangan rendah tetap mengikuti aturan laboratorium dan berkas Keselamatan Kerja Kelistrikan. Kesalahan umum: menyapu frekuensi terlalu kasar sehingga puncak resonansi tajam terlewat di antara dua titik ukur. Keterkaitan: menjadi motivator empiris Bab 2 sampai Bab 6; prosedur ukur dan sapuan frekuensi sistematis menjadi Buku 12 Bab 5 dan pengukuran respons frekuensi Buku 12.

</details>

</details>

<details>
<summary><strong>Bab 2: Syarat Resonansi Seri ω₀ = 1/√(LC)</strong></summary>

**Fokus bab:** Menurunkan syarat dan rumus frekuensi resonansi seri serta cara memasukinya dari tiga arah.

**Capaian bab:** Pembaca mampu menurunkan f₀ = 1/(2π√(LC)), menganalisis ketergantungan pada L dan C, dan menghitung frekuensi resonansi berangka.

**Batas bab:** Syarat resonansi seri ideal; pengaruh rugi kumparan pada frekuensi milik Bab 10; resonansi paralel milik Bab 8.

<details>
<summary>A. Menurunkan Syarat X_L = X_C dari Persamaan Impedansi Seri</summary>

**Brief:** Tujuan: pembaca dapat menurunkan sendiri syarat resonansi seri dari persamaan impedansi. Cakupan: titik tolak Z = R + j(ωL − 1/(ωC)) dari gabungan seri Buku 3 Bab 5 dan Bab 7, argumen bahwa resonansi didefinisikan sebagai sudut impedansi nol sehingga bagian imajiner wajib nol, penyusunan ωL = 1/(ωC) sebagai syarat resonansi, penyelesaian aljabar menjadi ω₀² = 1/(LC) lalu ω₀ = 1/√(LC), pemeriksaan satuan bahwa henry kali farad menghasilkan sekon kuadrat, dan latihan menurunkan syarat yang sama untuk dua susunan elemen berbeda. Kedalaman: penurunan lima baris dengan pemeriksaan dimensi dan dua latihan. Notasi: ω₀ rad/s dibedakan dari ω kerja umum; L henry dan C farad; pemeriksaan dimensi H × F = s² ditulis eksplisit. Asumsi dan batas: penurunan mengandaikan L dan C ideal dan tetap terhadap frekuensi; komponen nyata dengan parasitik menggeser hasil yang menjadi Bab 10. Kesalahan umum: menulis ω₀ = 1/(LC) tanpa akar karena terburu-buru aljabar. Keterkaitan: memakai impedansi Buku 3 Bab 3 dan Bab 4; hasil ω₀ menjadi rumus f₀ subbab B dan bahan faktor kualitas Bab 5.

</details>

<details>
<summary>B. Rumus Frekuensi Resonansi f₀ = 1/(2π√(LC)) dan Satuan Setiap Besaran</summary>

**Brief:** Tujuan: pembaca dapat memakai rumus frekuensi resonansi dengan satuan tertib dalam dua arah. Cakupan: konversi ω₀ ke f₀ = ω₀/(2π) = 1/(2π√(LC)), penegasan satuan baku L dalam henry, C dalam farad, dan f₀ dalam hertz dengan konversi awal mH dan µF sebagai langkah wajib, contoh menghitung f₀ untuk L = 0,1 H dan C = 100 µF yaitu 1/(2π√(10⁻⁵)) sekitar 50,3 Hz yang sengaja dekat frekuensi jaringan, arah balik menghitung L atau C dari f₀ yang diminta sebagai persiapan perancangan, dan latihan menghitung f₀ empat pasangan L dan C. Kedalaman: empat latihan dua arah dengan konversi satuan eksplisit tiap butir. Notasi: f₀ hertz; L henry hasil konversi; C farad hasil konversi; faktor 2π ditulis eksplisit tidak dibulatkan lebih awal. Asumsi dan batas: rumus untuk rangkaian seri ideal; pada paralel ideal rumus sama dan pada paralel dengan rugi sedikit bergeser yang menjadi Bab 8 dan Bab 10. Kesalahan umum: memasukkan C dalam mikrofarad tanpa konversi sehingga f₀ salah seribu kali akarnya. Keterkaitan: memakai subbab A dan disiplin konversi Buku 3 Bab 13 subbab C; pemakaian balik untuk perancangan menjadi Bab 15 subbab C dan penalaan Bab 12.

</details>

<details>
<summary>C. Ketergantungan ω₀ pada Nilai L dan C Secara Terpisah</summary>

**Brief:** Tujuan: pembaca dapat menalar pengaruh perubahan tiap komponen terhadap frekuensi resonansi tanpa menghitung ulang penuh. Cakupan: sifat akar bahwa ω₀ berbanding terbalik dengan √L dan dengan √C, akibat praktis bahwa melipatduakan L menurunkan f₀ faktor 1/√2 sekitar 0,707 kali, simetri peran L dan C dalam rumus sehingga keduanya alat penala yang setara arah, contoh menghitung f₀ untuk satu L dengan tiga nilai C yang berbedaorde, dan latihan menaksir perubahan f₀ untuk empat modifikasi komponen. Kedalaman: empat latihan taksiran dengan satu konfirmasi perhitungan eksak. Notasi: faktor perubahan dinyatakan √2 dan 1/√2 dengan nilai desimalnya; f₀ hasil dalam hertz; orde C dinyatakan dalam pangkat sepuluh. Asumsi dan batas: penalaran mengandaikan perubahan satu komponen pada satu waktu; perubahan bersamaan dihitung langsung dari rumus. Kesalahan umum: menyimpulkan melipatduakan C melipatduakan f₀ padahal hubungannya akar terbalik. Keterkaitan: memakai subbab B; penalaran ini menjadi alat seleksi komponen penalaan Bab 12 subbab A dan sensitivitas toleransi Bab 15 subbab E.

</details>

<details>
<summary>D. Resonansi dapat Dimasuki dari Tiga Arah: Mengubah f, L, atau C</summary>

**Brief:** Tujuan: pembaca dapat mengenali tiga cara mencapai kondisi resonan dan konteks pemakaian masing-masing. Cakupan: arah pertama mengubah frekuensi sumber dengan L dan C tetap sebagai cara laboratorium untuk mencari f₀, arah kedua mengubah C dengan kapasitor variabel sebagai cara penalaan penerima radio sesuai pratinjau Bab 12, arah ketiga mengubah L dengan inti bergeser sebagai cara penalaan presisi dan contoh penerapan induktor variabel, contoh identifikasi arah yang dipakai pada tiga situasi berbeda yaitu pengukuran laboratorium, penalaan radio, dan penalaan reaktor daya, dan latihan mencocokkan tiga skenario dengan arah resonansinya. Kedalaman: tiga latihan pencocokan skenario dengan alasan per kasus. Notasi: tiga arah dinamai konsisten ubah-f, ubah-C, dan ubah-L; komponen variabel disebut kapasitor variabel dan induktor variabel dengan simbol C(tuna) dihindari dan cukup nama. Asumsi dan batas: pada sistem tenaga frekuensi tetap 50 Hz sehingga resonansi hanya bisa dimasuki dari arah L dan C atau muncul tak sengaja dari kombinasi jaringan yang menjadi Bab 13. Kesalahan umum: di sistem daya mengira resonansi dapat dihindari dengan mengubah frekuensi padahal frekuensi jaringan tetap. Keterkaitan: memakai subbab B dan C; arah ubah-C dan ubah-L menjadi prinsip penalaan Bab 12 subbab A; resonansi tak sengaja sistem daya menjadi Bab 13 dan Bab 14.

</details>

<details>
<summary>E. Contoh Perhitungan Frekuensi Resonansi dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan resonansi seri lengkap pada dua konteks frekuensi berbeda. Cakupan: konteks pertama frekuensi jaringan dengan L = 0,05 H dan C = 200 µF yang f₀-nya dihitung sekitar 50,3 Hz lalu dinilai kedekatannya dengan 50 Hz sebagai kondisi berbahaya pada pemasangan kapasitor koreksi merujuk Buku 6 Bab 9; konteks kedua frekuensi penalaan tengah dengan L = 1 mH dan C = 253 pF yang f₀-nya sekitar 10 kHz sebagai contoh rangkaian tertala; perhitungan X_L dan X_C pada masing-masing f₀ sebagai verifikasi keduanya sama besar; perhitungan impedansi total yang tinggal R; dan latihan menghitung f₀ dan verifikasi reaktansi untuk tiga pasangan komponen. Kedalaman: dua konteks penuh dengan verifikasi reaktansi dan tiga latihan. Notasi: L dalam henry dan milihenry, C dalam farad, mikrofarad, dan pikofarad dengan konversi pangkat sepuluh eksplisit; f₀ hertz; X ohm sebagai verifikasi kesamaan. Asumsi dan batas: komponen ideal; konteks pertama sengaja dipilih dekat 50 Hz untuk menyambung kesadaran risiko resonansi jaringan Buku 6 Bab 9. Kesalahan umum: lupa mengonversi 253 pF menjadi 2,53 × 10⁻¹⁰ F sehingga f₀ meleset jauh. Keterkaitan: memakai subbab B sampai D; konteks pertama menyambung Buku 6 Bab 9 subbab E dan konteks kedua menjadi bahan Bab 12 dan Bab 15.

</details>

</details>

<details>
<summary><strong>Bab 3: Impedansi Minimum dan Arus Maksimum pada Resonansi Seri</strong></summary>

**Fokus bab:** Menetapkan perilaku impedansi, arus, dan tegangan elemen tepat pada resonansi seri beserta bentuk kurva di sekitarnya.

**Capaian bab:** Pembaca mampu menghitung Z, I, dan tegangan elemen pada resonansi serta menjelaskan bentuk kurva arus terhadap frekuensi.

**Batas bab:** Perilaku amplitudo pada resonansi seri; tegangan lebih rinci milik Bab 4; kurva sebagai fungsi alih formal milik Buku 8.

<details>
<summary>A. Impedansi yang Menyusut Menjadi Resistansi Murni R</summary>

**Brief:** Tujuan: pembaca dapat menghitung dan menafsirkan impedansi rangkaian seri tepat pada resonansi. Cakupan: pernyataan Z(ω₀) = R karena suku reaktif saling menghapus persis, penafsiran bahwa pada resonansi rangkaian berperilaku seperti resistor murni sebesar R berapa pun nilai L dan C-nya, contoh menghitung Z untuk R = 10 ohm dengan L dan C dari Bab 2 subbab E pada 50,3 Hz yaitu tepat 10 ∠ 0° ohm, catatan bahwa di luar resonansi |Z| tumbuh cepat ke kedua arah frekuensi sebagai pratinjau subbab D, dan latihan menghitung Z pada resonansi dan pada dua frekuensi geser untuk tiga rangkaian. Kedalaman: tiga latihan tiga titik frekuensi dengan perbandingan |Z|. Notasi: Z ohm kartesius dan polar; sudut 0 derajat pada resonansi dinyatakan eksplisit; frekuensi geser dinyatakan persen terhadap f₀. Asumsi dan batas: R adalah seluruh resistansi rangkaian termasuk DCR kumparan nyata sesuai Buku 3 Bab 14 subbab A; bila DCR diabaikan hasil terlalu optimistis. Kesalahan umum: memasukkan |X_L| + |X_C| sebagai impedansi pada resonansi padahal keduanya saling meniadakan bertanda. Keterkaitan: memakai syarat Bab 2 subbab A; arus maksimumnya subbab B dan tegangan elemennya Bab 4.

</details>

<details>
<summary>B. Arus Rangkaian yang Mencapai Nilai Maksimum I = V/R</summary>

**Brief:** Tujuan: pembaca dapat menghitung arus resonansi dan membuktikan bahwa itu nilai maksimum yang mungkin untuk rangkaian tersebut. Cakupan: perhitungan I(ω₀) = V/R sebagai arus terbesar karena |Z| terkecil, argumen bahwa |Z| = √(R² + X²) ≥ R untuk semua frekuensi sehingga I ≤ V/R selalu, contoh menghitung arus resonansi 220 volt pada R = 10 ohm yaitu 22 ampere terhadap arus pada frekuensi geser 10 persen yang jauh lebih kecil, penafsiran bahaya arus besar pada rangkaian tertala berdaya yang pengamannya wajib memperhitungkannya, dan latihan menghitung arus resonansi dan arus geser tiga rangkaian. Kedalaman: tiga latihan dengan satu perbandingan geseran 10 persen. Notasi: I ampere efektif; V volt; R ohm; geseran frekuensi dinyatakan persen; perbandingan arus dinyatakan rasio. Asumsi dan batas: arus maksimum berlaku untuk sumber tegangan tetap amplitudonya terhadap frekuensi; pembangkit nyata dapat berbeda dan dicatat sebagai asumsi. Kesalahan umum: menghitung arus resonansi dengan |Z| pada frekuensi kerja biasa karena lupa rangkaian sedang tertala. Keterkaitan: memakai subbab A dan hukum Ohm fasorial Buku 3 Bab 1; kurva arus terhadap frekuensi subbab D dan risiko tegangan elemennya Bab 4.

</details>

<details>
<summary>C. Tegangan Resistor yang Menyamai Tegangan Sumber saat Resonansi</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan pembagian tegangan pada resonansi seri dan kedudukan tegangan resistor. Cakupan: pernyataan bahwa pada resonansi seluruh tegangan sumber jatuh pada R karena V_L dan V_C saling meniadakan fasorial, verifikasi melalui pembagi tegangan Buku 3 Bab 10 bahwa V_R = V sumber tepat, catatan bahwa V_L dan V_C masing-masing dapat sangat besar meski jumlahnya nol yang menjadi isi Bab 4, contoh menghitung ketiga tegangan elemen rangkaian subbab B pada resonansi dengan R = 10 ohm, X_L = X_C = 31,5 ohm sehingga V_L dan V_C masing-masing sekitar 693 volt melawan sumber 220 volt, dan latihan menghitung tegangan elemen tiga rangkaian resonan. Kedalaman: tiga latihan tegangan elemen dengan satu contoh tegangan besar dibahas pengantarnya. Notasi: tegangan elemen volt efektif bersudut; V_L = +j X_L I dan V_C = −j X_C I ditulis sebagai fasor yang jumlahnya nol; perbandingan terhadap sumber dinyatakan kelipatan. Asumsi dan batas: contoh menunjukkan tegangan elemen melampaui sumber secara sah; isolasi komponen wajib dipilih untuk tegangan elemen bukan tegangan sumber yang rinciannya Bab 4 subbab C. Kesalahan umum: mengukur tegangan L dan C yang besar lalu menyimpulkan rangkaian salah padahal itu sifat resonansi. Keterkaitan: memakai pembagi Buku 3 Bab 10 dan arus subbab B; kelipatan tegangan ini dikuantifikasi sebagai faktor kualitas Bab 4 subbab B dan Bab 5.

</details>

<details>
<summary>D. Bentuk Kurva Arus terhadap Frekuensi di Sekitar Resonansi</summary>

**Brief:** Tujuan: pembaca dapat menggambarkan dan membaca bentuk kurva arus terhadap frekuensi rangkaian seri. Cakupan: ciri kurva yaitu puncak tunggal di f₀ setinggi V/R, simetri kira-kira untuk Q tinggi dengan sayap yang turun menuju V/|X| di kedua arah, perilaku sayap yaitu kapasitif di bawah f₀ dengan arus naik perlahan dan induktif di atas f₀, pengaruh R terhadap ketajaman bahwa R kecil memberi puncak tajam dan R besar puncak landai sebagai pratinjau Q, sketsa dua kurva R berbeda pada satu sumbu sebagai gambaran verbal karena plot presisi milik Buku 8 dan Buku 12, dan latihan mensketsa kurva untuk tiga nilai R. Kedalaman: tiga latihan sketsa dengan patokan tinggi puncak dan lebar kualitatif. Notasi: sumbu frekuensi hertz dan sumbu arus ampere; patokan titik puncak V/R dan titik sayap dinyatakan; sifat kapasitif dan induktif per sisi ditandai. Asumsi dan batas: sketsa kualitatif berpatokan; analisis kurva sebagai fungsi alih dengan diagram formal menjadi Buku 8 Bab 4 dan Bab 5. Kesalahan umum: menggambar kurva simetris sempurna terhadap sumbu linear padahal simetri mendekati hanya pada skala rasio frekuensi f/f₀. Keterkaitan: memakai subbab A sampai C; ketajaman kurva dikuantifikasi sebagai Q pada Bab 5 dan lebar pita Bab 6.

</details>

<details>
<summary>E. Contoh Perhitungan Arus Resonansi dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan lengkap perilaku resonansi seri satu rangkaian nyata. Cakupan: kasus rangkaian tertala R = 5 ohm termasuk DCR kumparan, L = 25 mH, C = 10,1 µF dengan sumber 10 volt efektif yang frekuensinya dapat disapu; perhitungan f₀ sekitar 10 kHz; impedansi pada resonansi 5 ∠ 0° ohm; arus puncak 2 ampere; tegangan L dan C pada resonansi yaitu X_L = X_C sekitar 15,7 ohm sehingga masing-masing sekitar 31,4 volt atau 3,1 kali sumber; perhitungan arus pada 9 kHz dan 11 kHz sebagai dua titik sayap; dan simpulan bentuk kurva dari ketiga titik. Kedalaman: satu kasus penuh tujuh langkah dengan satuan tiap angka. Notasi: L milihenry dan C mikrofarad dikonversi eksplisit; f₀ hertz dan kilohertz; arus ampere; tegangan elemen volt dengan kelipatan terhadap sumber. Asumsi dan batas: DCR sudah termasuk dalam R; kapasitor dianggap tanpa ESR yang pengaruhnya kecil pada contoh ini dan menjadi Bab 10 bila signifikan. Kesalahan umum: melaporkan arus resonansi tanpa menghitung tegangan elemen sehingga risiko isolasi tak terlihat. Keterkaitan: merangkum Bab 2 dan Bab 3; kelipatan 3,1 kali menjadi faktor kualitas yang dibakukan Bab 5 subbab D dan risiko tegangannya Bab 4.

</details>

</details>

<details>
<summary><strong>Bab 4: Tegangan Lebih pada Induktor dan Kapasitor saat Resonansi Seri</strong></summary>

**Fokus bab:** Mengkuantifikasi dan mengelola risiko tegangan lebih elemen L dan C pada resonansi seri melalui faktor kualitas.

**Capaian bab:** Pembaca mampu menghitung tegangan lebih melalui Q, menilai risiko isolasi, dan mengambil langkah pencegahan pada rancangan.

**Batas bab:** Tegangan lebih resonansi seri sinusoidal; surja petir dan transien bukan topik buku ini; penguatan pada paralel milik Bab 8 dan Bab 9.

<details>
<summary>A. Tegangan L dan C yang Saling Meniadakan namun Dapat Sangat Besar</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan paradoks tegangan elemen besar dengan jumlah nol pada resonansi seri. Cakupan: penjelasan fasorial bahwa V_L dan V_C berlawanan arah persis 180 derajat sehingga jumlahnya nol sementara masing-masing besarnya Q kali tegangan sumber, penegasan bahwa jumlah nol berbicara tentang sumber sedangkan tiap elemen tetap mengalami tegangan besarnya sendiri, contoh angka dari Bab 3 subbab C dengan 693 volt pada masing-masing L dan C dari sumber 220 volt, akibat praktis bahwa setiap elemen wajib dinilai isolasinya terhadap tegangan elemennya sendiri, dan latihan menghitung tegangan elemen tiga rangkaian resonan dengan Q berbeda. Kedalaman: tiga latihan tegangan elemen dengan pernyataan selisih fasa 180 derajat. Notasi: V_L dan V_C volt efektif; selisih fasa dinyatakan derajat; kelipatan terhadap sumber diperkenalkan sebagai pratinjau Q subbab B. Asumsi dan batas: penjelasan sinusoidal tunak; saat penyalaan pertama dapat terjadi transien melebihi nilai tunak yang menjadi catatan praktis dan milik berkas transien. Kesalahan umum: memilih kapasitor bertegangan kerja sama dengan tegangan sumber pada rangkaian tertala. Keterkaitan: memakai Bab 3 subbab C; kuantifikasi kelipatan menjadi subbab B dan Bab 5; risiko isolasi subbab C.

</details>

<details>
<summary>B. Mekanisme Penguatan Tegangan melalui Faktor Kualitas Q</summary>

**Brief:** Tujuan: pembaca dapat menurunkan hubungan tegangan lebih dengan faktor kualitas sebagai mekanisme penguatan. Cakupan: penurunan bahwa |V_L| = X_L I = X_L V/R = (ω₀L/R) V sehingga kelipatannya adalah ω₀L/R yang didefinisikan sebagai Q, kesamaan kelipatan untuk kapasitor karena X_C = X_L pada resonansi, penamaan Q sebagai faktor kualitas yang definisi energinya dibakukan Bab 5 subbab A, contoh menghitung Q = 3,14 dan tegangan elemen 31,4 volt untuk kasus Bab 3 subbab E, tafsiran mekanisme bahwa sumber mengisi energi kecil tiap siklus tetapi energi berputar besar di antara L dan C, dan latihan menghitung Q dan tegangan lebih tiga rangkaian. Kedalaman: penurunan tiga baris dan tiga latihan. Notasi: Q tak bersatuan; |V_L| = Q V dinyatakan sebagai hubungan kunci; ω₀L/R dan 1/(ω₀CR) setara pada resonansi. Asumsi dan batas: hubungan eksak pada resonansi seri; sedikit di luar resonansi kelipatannya berkurang dan kurva tegangan elemen puncaknya bergeser untuk Q rendah yang dicatat sebagai hal lanjutan tanpa dihitung. Kesalahan umum: memakai Q untuk menaksir tegangan elemen jauh dari resonansi. Keterkaitan: memakai Bab 3 dan menjadi definisi operasional Q yang energinya Bab 5 subbab A; tegangan lebih paralel padanannya Bab 8 subbab C.

</details>

<details>
<summary>C. Risiko Tegangan Lebih terhadap Isolasi Komponen</summary>

**Brief:** Tujuan: pembaca dapat menilai risiko tegangan lebih terhadap komponen dan menetapkan spesifikasi tegangan kerja yang aman. Cakupan: jenis kerusakan akibat tegangan melebihi peringkat yaitu tembus dielektrik kapasitor dan lapisan antar lilitan induktor, aturan spesifikasi bahwa tegangan kerja komponen sekurang-kurangnya Q kali tegangan sumber ditambah margin keamanan, contoh memilih tegangan kerja kapasitor untuk kasus Q = 3,1 dan sumber 220 volt yaitu minimum sekitar 700 volt sehingga kelas 1000 volt wajar dengan margin, gambaran bahwa penuaan dielektrik dipercepat oleh tegangan dan suhu sebagai proses kumulatif, rujukan rincian dielektrik ke berkas material dan Buku 3 Bab 14 subbab B, dan latihan menetapkan kelas tegangan tiga kasus Q berbeda. Kedalaman: tiga latihan spesifikasi dengan margin dinyatakan persen. Notasi: Q kali V dalam volt; kelas tegangan baku disebut sebagai pilihan katalog yang perlu verifikasi ketersediaan; margin dinyatakan persen di atas hasil kali Q V. Asumsi dan batas: perhitungan untuk sinusoidal tunak; adanya harmonisa menambah tegangan puncak nyata yang menjadi pertimbangan Buku 11. Kesalahan umum: memilih kapasitor kelas 400 volt untuk rangkaian Q tinggi bersumber 220 volt karena hanya melihat tegangan sumber. Keterkaitan: memakai subbab B dan ESR Buku 3 Bab 14; langkah pencegahannya subbab E dan verifikasi tegangan puncak nyata dengan osiloskop menjadi Buku 12 Bab 3.

</details>

<details>
<summary>D. Contoh Bahaya Tegangan Lebih dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan rekonstruksi satu kejadian kegagalan isolasi akibat resonansi sebagai pelajaran angka. Cakupan: kasus rangkaian tertala laboratorium dengan sumber 30 volt, L = 10 mH, C = 1 µF, dan R total hanya 1 ohm dari DCR kumparan dan penghantar; perhitungan f₀ sekitar 15,9 kHz; perhitungan Q = ω₀L/R sekitar 100; tegangan L dan C tunak sekitar 3000 volt dari sumber 30 volt; penjelasan bahwa kapasitor polipropilena kelas 400 volt di rangkaian itu tembus dan kumparan berselisih lilitan rusak; identifikasi akar masalah yaitu mengabaikan Q dalam spesifikasi tegangan kerja; dan latihan menghitung tegangan elemen untuk tiga variasi R. Kedalaman: satu kasus rekonstruksi penuh enam langkah dan tiga latihan variasi. Notasi: Q tak bersatuan; tegangan elemen volt; kelas tegangan kapasitor volt; R ohm sebagai satu-satunya peredam. Asumsi dan batas: kasus rekonstruksi pedagogis dengan angka bulat; kejadian nyata memiliki rincian yang perlu verifikasi laporan kegagalan masing-masing. Kesalahan umum: menganggap sumber tegangan rendah selalu aman padahal Q dapat melipatnya ratusan kali. Keterkaitan: memakai subbab A sampai C; pencegahan sistematisnya subbab E; pengukuran Q dan tegangan elemen secara aman menjadi Buku 12 Bab 5.

</details>

<details>
<summary>E. Langkah Pencegahan Tegangan Lebih pada Rancangan Rangkaian Tertala</summary>

**Brief:** Tujuan: pembaca dapat menerapkan senarai pencegahan tegangan lebih sejak tahap rancangan. Cakupan: senarai lima langkah yaitu hitung Q rancangan sebelum memilih komponen, pilih tegangan kerja komponen sekurang-kurangnya Q kali tegangan sumber dengan margin subbab C, pertimbangkan menambah R peredam bila Q boleh dikorbankan sesuai pertukaran dengan selektivitas Bab 7 subbab D, batasi tegangan sumber atau pakai pembagi bila Q terpaksa tinggi, dan verifikasi tegangan elemen dengan pengukuran pada prototipe sebelum produksi, contoh menerapkan senarai pada kasus subbab D yang dirancang ulang dengan Q turun menjadi 20 melalui R seri tambahan 4 ohm, diskusi konsekuensi selektivitas yang melebar sebagai harga peredaman, dan latihan merancang ulang dua rangkaian ber-Q tinggi. Kedalaman: dua latihan perancangan ulang dengan pernyataan harga selektivitas tiap kasus. Notasi: Q rancangan dan Q hasil peredaman dinyatakan berpasangan; R tambahan ohm; konsekuensi lebar pita dirujuk ke Bab 6 subbab C. Asumsi dan batas: penambahan R menurunkan efisiensi rangkaian tertala; untuk aplikasi daya rugi tambahan dihitung sebagai panas sesuai Bab 3 Buku 5 pola. Kesalahan umum: meredam Q tanpa memeriksa bahwa selektivitas yang dibutuhkan aplikasi masih terpenuhi. Keterkaitan: merangkum Bab 4; pertukaran Q-selektivitas menjadi Bab 7 dan lebar pita Bab 6; verifikasi prototipe menjadi Buku 12 Bab 5 dan Bab 11.

</details>

</details>

<details>
<summary><strong>Bab 5: Faktor Kualitas Q pada Rangkaian Resonansi Seri</strong></summary>

**Fokus bab:** Membakukan faktor kualitas dari sisi energi dan rumus, beserta makna ketajaman rangkaian.

**Capaian bab:** Pembaca mampu menghitung Q dari energi maupun dari komponen, menafsirkan Q tinggi dan rendah, dan menghubungkannya dengan tegangan lebih.

**Batas bab:** Q rangkaian seri; Q paralel milik Bab 9; Q sebagai parameter fungsi alih formal milik Buku 8.

<details>
<summary>A. Definisi Q sebagai Rasio Energi Tersimpan terhadap Energi Terdesipasi</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan faktor kualitas dari perbandingan energi yang mendasari seluruh rumusnya. Cakupan: definisi Q = 2π kali energi maksimum tersimpan dibagi energi terdesipasi per periode sebagai definisi umum yang berlaku lintas sistem resonan, penafsiran bahwa Q tinggi berarti energi berputar banyak kali sebelum habis terdesipasi, penurunan singkat bahwa definisi ini menghasilkan Q = ω₀L/R untuk rangkaian seri yang dinyatakan sebagai hasil dengan rincian penurunan milik berkas Analisis Rangkaian Listrik atau Buku 8, contoh menghitung Q dari energi untuk kasus Bab 3 subbab E yaitu energi tersimpan LI² sekitar 0,5 joule dan desipasi per periode I²R T sekitar 0,0004 joule, dan latihan menghitung Q dari energi dua rangkaian. Kedalaman: satu contoh perhitungan energi penuh dan dua latihan. Notasi: energi joule; periode T = 1/f₀ sekon; Q tak bersatuan; definisi 2π ditulis eksplisit pada kemunculan pertama. Asumsi dan batas: definisi energi paling umum tetapi jarang dipakai hitung harian; rumus komponen subbab B adalah jalur praktisnya. Kesalahan umum: lupa faktor 2π pada definisi energi sehingga Q hasil energi berbeda 6,28 kali dari Q rumus. Keterkaitan: memakai energi Buku 5 Bab 9 subbab D; rumus praktisnya subbab B dan makna ketajamannya subbab C.

</details>

<details>
<summary>B. Rumus Q = ω₀L/R = 1/(ω₀CR) untuk Rangkaian Seri</summary>

**Brief:** Tujuan: pembaca dapat menghitung Q rangkaian seri dari nilai komponen dengan kedua bentuk rumus yang setara. Cakupan: pernyataan kedua bentuk rumus dan kesetaraannya karena ω₀L = 1/(ω₀C) pada resonansi, prosedur menghitung Q tiga langkah yaitu cari f₀, hitung X_L pada f₀, bagi dengan R total, penegasan bahwa R adalah seluruh resistansi seri termasuk DCR dan resistansi penghantar serta keluaran sumber bila relevan, contoh menghitung Q kasus Bab 3 subbab E melalui kedua bentuk dengan hasil sama 3,14, dan latihan menghitung Q empat rangkaian termasuk satu dengan R sumber yang diperdebatkan masuk atau tidak. Kedalaman: empat latihan dengan satu pembahasan R mana yang dihitung. Notasi: Q tak bersatuan dua desimal; ω₀ rad/s; R ohm total seri; kesetaraan kedua bentuk diperiksa per latihan. Asumsi dan batas: R sumber masuk perhitungan bila sumber dipandang bagian rangkaian resonan; keputusan ini dinyatakan eksplisit sebagai asumsi per kasus. Kesalahan umum: memakai R beban saja dan melupakan DCR sehingga Q tertaksir jauh lebih tinggi daripada kenyataan. Keterkaitan: memakai Bab 2 subbab B dan DCR Buku 3 Bab 14 subbab A; Q hasil menjadi tegangan lebih Bab 4 subbab B dan lebar pita Bab 6.

</details>

<details>
<summary>C. Makna Q Tinggi: Rangkaian Tajam dan Rugi Kecil</summary>

**Brief:** Tujuan: pembaca dapat menafsirkan nilai Q sebagai gambaran ketajaman dan efisiensi rangkaian resonan. Cakupan: tafsiran Q tinggi yaitu puncak kurva tajam, lebar pita sempit, tegangan lebih besar, dan rugi relatif kecil, tafsiran Q rendah yaitu puncak landai, lebar pita lebar, dan rangkaian lebih toleran terhadap geseran frekuensi, contoh perbandingan dua rangkaian dengan Q = 100 dan Q = 5 pada f₀ sama yang lebar pitanya berbeda 20 kali sebagai pratinjau Bab 6, panduan kasar rentang Q aplikasi yaitu Q besar untuk penalaan selektif dan Q kecil untuk peredam dan penala lebar, dan latihan menafsirkan empat nilai Q ke dalam kalimat sifat rangkaian. Kedalaman: empat latihan tafsiran dengan satu perbandingan kuantitatif. Notasi: Q sebagai bilangan tak bersatuan; lebar pita disebut arah perbandingannya tanpa angka sampai Bab 6; rentang aplikasi dinyatakan kualitatif. Asumsi dan batas: tafsiran mengandaikan rangkaian seri; pada paralel makna Q serupa tetapi rumus dan perilaku arus berbeda yang menjadi Bab 9. Kesalahan umum: mengejar Q setinggi mungkin tanpa memeriksa bahwa tegangan lebih dan kepekaan toleransi ikut membesar. Keterkaitan: memakai subbab A dan B; kuantifikasi ketajaman menjadi Bab 6 dan pertukaran aplikasinya Bab 7; kepekaan toleransi Q tinggi menjadi Bab 15 subbab E.

</details>

<details>
<summary>D. Hubungan Q dengan Tegangan Lebih pada L dan C</summary>

**Brief:** Tujuan: pembaca dapat memakai Q sebagai faktor pengali tegangan elemen dan alat periksa rancangan. Cakupan: pengulangan terapan |V_L| = |V_C| = Q V dari Bab 4 subbab B kini sebagai alat periksa dua arah yaitu dari Q ke tegangan elemen dan dari batas tegangan elemen ke Q maksimum yang diizinkan, contoh menentukan Q maksimum agar tegangan kapasitor kelas 1000 volt tidak terlampaui pada sumber 220 volt yaitu Q ≤ 4,5 dengan margin nol, perhitungan komponen yang memenuhi Q tersebut melalui pemilihan R, penegasan bahwa periksa ini wajib sebelum rangkaian dienergikan, dan latihan menghitung Q maksimum tiga kasus batas tegangan. Kedalaman: tiga latihan perancangan balik dari batas tegangan ke Q dan R. Notasi: Q maksimum dinyatakan pertidaksamaan; V volt efektif; R ohm hasil pilihan; margin disebut sebagai faktor keamanan yang dinyatakan eksplisit bila dipakai. Asumsi dan batas: perhitungan tunak sinusoidal; tegangan transien penyalaan dapat sesaat melampaui tunak sehingga margin praktis dianjurkan dan besarnya pertimbangan perancang. Kesalahan umum: menetapkan R hanya dari kebutuhan selektivitas tanpa memeriksa batas tegangan elemen. Keterkaitan: memakai Bab 4 subbab B dan C; perancangan dua arah ini menjadi langkah verifikasi Bab 15 subbab D.

</details>

<details>
<summary>E. Contoh Perhitungan Q dengan Angka Nyata dan Interpretasinya</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan Q lengkap satu rangkaian nyata beserta seluruh tafsirannya. Cakupan: kasus kumparan penala L = 200 µH dengan DCR 5 ohm dan kapasitor C = 126,6 pF pada rangkaian tertala penerima contoh; perhitungan f₀ sekitar 1 MHz; perhitungan X_L sekitar 1257 ohm; Q = 1257/5 sekitar 251 yang sangat tinggi; tegangan lebih elemen pada sumber 1 mV yaitu sekitar 0,25 volt yang aman karena level sinyal kecil; tafsiran bahwa Q tinggi memberi selektivitas tajam yang diinginkan penerima tetapi peka terhadap toleransi dan rugi tambahan beban; catatan bahwa pembebanan oleh tahap berikutnya menurunkan Q efektif yang konsepnya Bab 9 subbab D; dan latihan menghitung Q dan tafsirannya untuk tiga kumparan berbeda. Kedalaman: satu kasus penuh tujuh langkah dengan tafsiran dan tiga latihan. Notasi: L mikrohenry dan C pikofarad dikonversi eksplisit; f₀ hertz dan megahertz; Q tanpa satuan; tegangan elemen volt pada level miliVolt sumber. Asumsi dan batas: kasus level sinyal kecil sehingga bahaya tegangan lebih tidak relevan dan yang relevan adalah selektivitas; pada level daya kesimpulan terbalik sesuai Bab 4. Kesalahan umum: memuji Q 251 tanpa mencatat bahwa pembebanan nyata akan menurunkannya drastis. Keterkaitan: merangkum Bab 2 sampai Bab 5; pembebanan menjadi Bab 9 subbab D dan aplikasi penerima dengan pagar batas menjadi Bab 12.

</details>

</details>
<details>
<summary><strong>Bab 6: Lebar Pita dan Frekuensi Setengah Daya</strong></summary>

**Fokus bab:** Mengkuantifikasi ketajaman resonansi melalui lebar pita dan titik setengah daya beserta hubungannya dengan Q.

**Capaian bab:** Pembaca mampu menghitung frekuensi setengah daya, lebar pita dari f₀ dan Q, dan menafsirkan sempit-lebarnya pita.

**Batas bab:** Lebar pita rangkaian resonan tunggal; respons desibel dan Bode formal milik Buku 8 Bab 4 dan Bab 5.

<details>
<summary>A. Definisi Lebar Pita BW = f₂ − f₁ pada Titik Setengah Daya</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan lebar pita melalui dua frekuensi batas daya. Cakupan: definisi f₁ dan f₂ sebagai frekuensi bawah dan atas tempat daya yang diserap rangkaian turun menjadi separuh daya resonansinya, definisi lebar pita BW = f₂ − f₁ dalam hertz, alasan memakai patokan daya bukan arus karena daya besaran yang terdesipasi nyata, hubungan arus pada titik setengah daya yaitu 1/√2 kali arus puncak yang diturunkan dari P = I²R, contoh menghitung BW untuk puncak tajam dengan f₁ = 9,5 kHz dan f₂ = 10,5 kHz, dan latihan menentukan BW dari empat pasang frekuensi batas. Kedalaman: empat latihan dengan satu penurunan hubungan arus 0,707. Notasi: f₀, f₁, f₂ dalam hertz; BW hertz; faktor 1/√2 ≈ 0,707 dinyatakan sebagai patokan arus setengah daya. Asumsi dan batas: definisi untuk puncak resonansi tunggal; rangkaian bertingkat memiliki BW gabungan yang berbeda dan menjadi Buku 8 Bab 12. Kesalahan umum: mengukur BW pada titik arus setengah puncak yaitu 0,5 yang bukan patokan daya. Keterkaitan: memakai kurva arus Bab 3 subbab D; patokan −3 dB-nya subbab B dan hubungan Q subbab C.

</details>

<details>
<summary>B. Titik Setengah Daya sebagai Titik −3 dB (rujukan Buku 8 Bab 4)</summary>

**Brief:** Tujuan: pembaca dapat menghubungkan patokan setengah daya dengan bahasa desibel yang dipakai luas. Cakupan: pengenalan desibel sebagai 10 kali logaritma rasio daya sehingga rasio 0,5 menjadi sekitar −3 dB, pernyataan bahwa titik setengah daya dan titik −3 dB adalah satu titik yang sama dengan dua bahasa, pratinjau bahwa skala desibel menjadi bahasa baku respons frekuensi dan diagram Bode di Buku 8 Bab 4, contoh menghitung dB untuk tiga rasio daya yaitu 1, 0,5, dan 0,1 sebagai latihan logaritma, penegasan bahwa untuk rasio tegangan atau arus pada impedansi sama faktornya menjadi 20 kali logaritma sehingga 0,707 juga −3 dB, dan latihan mengonversi empat rasio ke dB. Kedalaman: empat latihan konversi dB dengan penjelasan dua faktor 10 dan 20. Notasi: dB didefinisikan pada kemunculan pertama; logaritma basis 10; rasio daya dan rasio amplitudo dibedakan tegas. Asumsi dan batas: konversi dB di sini alat baca silang; pemakaian sistematis pada diagram milik Buku 8 Bab 4 dan Bab 5 sesuai rujukan kerangka. Kesalahan umum: memakai faktor 20 untuk rasio daya sehingga semua angka dB-nya dua kali. Keterkaitan: memakai subbab A; bahasa dB penuh menjadi Buku 8 Bab 4; pembacaan kurva −3 dB pada alat ukur menjadi Buku 12.

</details>

<details>
<summary>C. Rumus BW = f₀/Q dan Ketergantungannya pada Q</summary>

**Brief:** Tujuan: pembaca dapat menghitung lebar pita dari frekuensi resonansi dan faktor kualitas. Cakupan: pernyataan rumus BW = f₀/Q sebagai hasil analisis rangkaian seri yang diterima tanpa penurunan penuh karena penurunannya memakai aljabar kurva dan menjadi bagian Buku 8, contoh menghitung BW untuk f₀ = 10 kHz dan Q = 20 yaitu 500 Hz, contoh kedua Q = 100 dengan f₀ sama yaitu BW 100 Hz sebagai penegas kepekaan Q, penafsiran bahwa Q tinggi berarti pita sempit dan selektivitas tajam, pemeriksaan konsistensi dengan definisi energi Q subbab Bab 5 sebagai dua wajah besaran yang sama, dan latihan menghitung BW empat pasangan f₀ dan Q. Kedalaman: empat latihan dengan satu pembahasan konsistensi definisi. Notasi: BW hertz; f₀ hertz; Q tak bersatuan; rasio f₀/BW = Q dinyatakan sebagai bentuk lain rumus. Asumsi dan batas: rumus eksak untuk rangkaian seri Q cukup tinggi; untuk Q sangat rendah di bawah sekitar 5 titik setengah daya tidak lagi simetris dan rumus menjadi hampiran yang ditandai. Kesalahan umum: memakai BW = Q/f₀ karena tertukar susunan. Keterkaitan: memakai Bab 5 dan definisi subbab A; selektivitas turunannya Bab 7 dan rancangan lebar pita menjadi Bab 15 subbab A.

</details>

<details>
<summary>D. Menghitung Frekuensi Batas Bawah dan Atas dari f₀ dan BW</summary>

**Brief:** Tujuan: pembaca dapat menentukan kedua frekuensi batas dari data f₀ dan Q untuk keperluan rancangan dan ukur. Cakupan: pendekatan simetris untuk Q tinggi yaitu f₁ ≈ f₀ − BW/2 dan f₂ ≈ f₀ + BW/2, bentuk eksak melalui simetri geometris f₁f₂ = f₀² untuk Q berapa pun yang dinyatakan sebagai hasil dengan catatan penurunannya milik Buku 8, contoh menghitung f₁ dan f₂ untuk f₀ = 1 MHz dan Q = 251 dari Bab 5 subbab E yaitu BW sekitar 3,98 kHz sehingga batasnya sekitar 998,0 dan 1002,0 kHz, perbandingan hasil pendekatan dan eksak yang hampir identik untuk Q tinggi, dan latihan menghitung batas untuk tiga kasus termasuk satu Q rendah yang selisih keduanya tampak. Kedalaman: tiga latihan dengan satu perbandingan pendekatan terhadap eksak. Notasi: f₁ dan f₂ hertz atau kilohertz konsisten dengan f₀; BW dari rumus subbab C; simetri geometris dinyatakan f₁f₂ = f₀². Asumsi dan batas: untuk Q rendah bentuk eksak wajib dipakai; kesalahan memakai pendekatan pada Q rendah menjadi butir latihan. Kesalahan umum: menempatkan f₀ tepat di tengah aritmetik f₁ dan f₂ pada Q rendah sehingga batas atas salah. Keterkaitan: memakai subbab C; batas-batas ini menjadi spesifikasi pemisahan stasiun Bab 12 subbab C dan verifikasi rancangan Bab 15 subbab D.

</details>

<details>
<summary>E. Contoh Perhitungan Lebar Pita dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan lebar pita lengkap satu rangkaian nyata dari komponen sampai batas frekuensi. Cakupan: kasus rangkaian Bab 3 subbab E dengan R = 5 ohm, L = 25 mH, C = 10,1 µF, f₀ sekitar 10 kHz, dan Q sekitar 3,14; perhitungan BW = f₀/Q sekitar 3,18 kHz; perhitungan f₁ dan f₂ melalui bentuk eksak yaitu sekitar 8,5 dan 11,7 kHz; pengamatan bahwa Q rendah memberi pita lebar dan batas yang tidak simetris aritmetik; verifikasi bahwa pada f₁ dan f₂ arus benar 0,707 kali arus puncak dengan menghitung impedansi pada kedua frekuensi; dan tafsiran rangkaian ini cocok untuk penala lebar bukan pemisah saluran sempit. Kedalaman: satu kasus penuh enam langkah dengan verifikasi arus 0,707 eksplisit. Notasi: impedansi pada f₁ dan f₂ dihitung ohm dengan sudut; arus rasio 0,707 diperiksa dua desimal; BW dan batas dalam kilohertz. Asumsi dan batas: verifikasi memakai impedansi eksak per frekuensi sesuai alat Buku 3; bentuk kurva penuh digambar pada Buku 8 dan Buku 12. Kesalahan umum: memverifikasi titik batas dengan rumus BW tanpa menghitung impedansi sehingga verifikasi berputar. Keterkaitan: merangkum Bab 3 sampai Bab 6; kasus Q rendah ini menjadi pembanding rancangan Q tinggi pada Bab 15 dan evaluasi selektivitas Bab 7.

</details>

</details>

<details>
<summary><strong>Bab 7: Selektivitas Rangkaian Tertala</strong></summary>

**Fokus bab:** Menetapkan selektivitas sebagai ukuran kemampuan memisahkan frekuensi dan pertukarannya dengan lebar sinyal.

**Capaian bab:** Pembaca mampu menilai selektivitas dari Q dan BW, menjelaskan pertukaran rancangan, dan membandingkan dua rancangan tertala.

**Batas bab:** Selektivitas rangkaian tunggal; rantai filter bertingkat milik Buku 8; aplikasi radio rinci dibatasi pagar V-5.

<details>
<summary>A. Definisi Selektivitas sebagai Kemampuan Memisahkan Frekuensi</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan selektivitas secara operasional dari bentuk kurva respons. Cakupan: definisi selektivitas sebagai kemampuan rangkaian meneruskan frekuensi yang diinginkan sambil menolak frekuensi berdekatan, ukuran operasional yaitu perbandingan respons pada f₀ terhadap respons pada frekuensi pengganggu tertentu, gambaran kurva Q tinggi yang menolak tetangga dekat secara kuat terhadap kurva Q rendah yang meneruskannya, contoh menyatakan selektivitas dua rangkaian sebagai rasio arus pada frekuensi pengganggu 10 persen di atas f₀, dan latihan menilai selektivitas empat kurva gambaran verbal. Kedalaman: empat latihan penilaian dengan satu contoh rasio penolakan. Notasi: selektivitas dinyatakan rasio atau dB memakai bahasa subbab Bab 6 B; frekuensi pengganggu dinyatakan persen atau hertz terhadap f₀. Asumsi dan batas: penilaian satu frekuensi pengganggu; penolakan spektrum penuh memerlukan analisis filter Buku 8. Kesalahan umum: menyamakan selektivitas dengan sensitivitas yaitu kemampuan menangkap sinyal lemah yang merupakan konsep penerima berbeda dan di luar pagar cakupan buku ini. Keterkaitan: memakai kurva Bab 3 subbab D dan BW Bab 6; hubungan terbalik dengan BW subbab B dan peran Q subbab C.

</details>

<details>
<summary>B. Hubungan Terbalik antara Selektivitas dan Lebar Pita</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa selektivitas dan lebar pita tidak dapat dimaksimalkan bersamaan. Cakupan: pernyataan hubungan bahwa meningkatkan selektivitas berarti menyempitkan BW melalui Q yang lebih tinggi, konsekuensi bahwa sinyal yang lebarnya melebihi BW akan terpotong komponennya sehingga terdistorsi, contoh sinyal informasi yang menempati pita beberapa kilohertz di sekitar pembawa yang memerlukan BW cukup lebar agar isi informasinya lolos, gambaran pertukaran sebagai dua ujung tali yang ditarik berlawanan, dan latihan menilai kebutuhan BW untuk tiga jenis sinyal gambaran. Kedalaman: tiga latihan penilaian kebutuhan pita dengan penjelasan pertukaran dua paragraf. Notasi: BW hertz dibandingkan lebar spektrum sinyal yang dinyatakan hertz; istilah pembawa dan pita samping disebut sekali kualitatif karena rinciannya di luar pagar V-5. Asumsi dan batas: pembahasan sinyal terbatas pada konsep lebarnya pita; modulasi dan demodulasi rinci tidak dibahas sesuai batas buku dan pagar V-5. Kesalahan umum: memilih Q setinggi mungkin untuk sinyal lebar sehingga informasi sisi pita terpotong. Keterkaitan: memakai Bab 6 subbab C; pertukaran ini menjadi inti subbab D dan pertimbangan rancangan Bab 12 dan Bab 15.

</details>

<details>
<summary>C. Peran Q dalam Menentukan Ketajaman Selektivitas</summary>

**Brief:** Tujuan: pembaca dapat memakai Q sebagai tombol rancangan selektivitas dan menghitung konsekuensinya. Cakupan: rantai pengaruh bahwa Q menentukan BW melalui rumus Bab 6 subbab C dan BW menentukan pemisahan frekuensi terkecil yang masih terbedakan, contoh kuantitatif dua rancangan Q = 50 dan Q = 200 pada f₀ = 1 MHz yang BW-nya 20 kHz dan 5 kHz sehingga pemisahan stasiun minimum yang aman berbeda, konsekuensi lain Q tinggi yaitu tegangan lebih besar sesuai Bab 4 dan kepekaan toleransi serta beban sesuai Bab 9 subbab D, panduan memilih Q dari kebutuhan pemisahan ditambah margin, dan latihan menentukan Q minimum untuk tiga skenario pemisahan frekuensi. Kedalaman: tiga latihan penentuan Q dengan margin dinyatakan. Notasi: pemisahan frekuensi dalam kilohertz; Q hasil dinyatakan bilangan bulat praktis; margin persen terhadap BW. Asumsi dan batas: perhitungan menganggap satu pengganggu dominan; banyak pengganggu memerlukan evaluasi spektral yang menjadi Buku 8 dan Buku 11. Kesalahan umum: menetapkan Q dari satu angka pemisahan tanpa margin sehingga geseran f₀ komponen menelan tetangga. Keterkaitan: memakai Bab 5 dan Bab 6; Q terpilih diwujudkan melalui komponen pada Bab 15 subbab C dan kepekaannya diperiksa subbab E bab itu.

</details>

<details>
<summary>D. Pertukaran (Trade-off) antara Selektivitas dan Lebar Sinyal yang Lolos</summary>

**Brief:** Tujuan: pembaca dapat merumuskan keputusan pertukaran selektivitas-lebar sinyal sebagai kriteria rancangan eksplisit. Cakupan: perumusan kriteria bahwa BW rancangan wajib sedikit lebih lebar daripada lebar spektrum sinyal yang diinginkan dan sedikit lebih sempit daripada jarak ke pengganggu terdekat, contoh kasus sinyal lebar 8 kHz dengan pengganggu di 20 kHz sehingga BW target sekitar 10 sampai 12 kHz yang menghasilkan Q sekitar 80 sampai 100 pada f₀ 100 kHz, konsekuensi biaya Q pilihan yaitu tegangan lebih dan toleransi yang diperiksa dengan Bab 4 subbab D dan Bab 5 subbab E, gambaran solusi bertingkat yaitu dua rangkaian Q sedang berantai memberi kemiringan penolakan lebih curam yang teorinya milik Buku 8 Bab 12, dan latihan merumuskan kriteria BW untuk dua skenario sinyal. Kedalaman: dua latihan perumusan kriteria dengan satu perhitungan Q hasilnya. Notasi: lebar sinyal dan jarak pengganggu dalam kilohertz; BW target sebagai rentang bukan satu angka; Q hasil dibulatkan ke nilai praktis. Asumsi dan batas: solusi bertingkat hanya disebut sebagai arah lanjut karena analisis kaskade milik Buku 8 sesuai batas buku ini. Kesalahan umum: memilih BW sama persis dengan lebar sinyal sehingga komponen tepi spektrum terpotong. Keterkaitan: merangkum subbab A sampai C; kriteria ini menjadi langkah spesifikasi Bab 15 subbab A dan pemisahan stasiun Bab 12 subbab C.

</details>

<details>
<summary>E. Contoh Evaluasi Selektivitas Dua Rancangan Rangkaian Tertala</summary>

**Brief:** Tujuan: pembaca dapat menjalankan evaluasi pembanding dua rancangan tertala terhadap kebutuhan pemisahan yang ditetapkan. Cakupan: kasus kebutuhan memisahkan dua sumber 1 MHz dan 1,02 MHz dengan sinyal diinginkan lebar sekitar 5 kHz; rancangan A ber-Q 100 dengan BW 10 kHz; rancangan B ber-Q 250 dengan BW 4 kHz; evaluasi tiap rancangan terhadap dua kriteria yaitu pengganggu pada 2 persen geser tertolak berapa dB dan sinyal 5 kHz lolos utuh atau terpotong; temuan bahwa rancangan A kurang menolak tetangga dan rancangan B memotong tepi sinyal sehingga keputusan memilih Q sekitar 150 sampai 200 dengan BW 5 sampai 6,7 kHz; perhitungan tegangan lebih rancangan terpilih; dan latihan mengevaluasi dua rancangan untuk skenario pemisahan berbeda. Kedalaman: satu evaluasi penuh dua rancangan dengan keputusan beralasan dan satu latihan. Notasi: penolakan dinyatakan dB melalui rasio impedansi atau arus pada frekuensi pengganggu; BW kilohertz; Q tanpa satuan; tegangan lebih kelipatan. Asumsi dan batas: evaluasi dua titik frekuensi sebagai penyederhanaan; evaluasi spektral penuh memakai kurva yang menjadi Buku 8 dan pengukuran Buku 12. Kesalahan umum: memutuskan hanya dari satu kriteria sehingga rancangan lolos di satu sisi dan gagal di sisi lain. Keterkaitan: merangkum Bab 5 sampai Bab 7; pola evaluasi dua kriteria ini menjadi kerangka Bab 15 subbab B dan D.

</details>

</details>

<details>
<summary><strong>Bab 8: Resonansi Paralel dan Admitansi Minimum</strong></summary>

**Fokus bab:** Menetapkan resonansi paralel ideal melalui admitansi minimum, impedansi maksimum, dan arus beredar.

**Capaian bab:** Pembaca mampu menghitung kondisi resonansi paralel ideal, impedansi maksimumnya, dan menjelaskan arus sirkulasi internal.

**Batas bab:** Paralel ideal tanpa rugi; rugi kumparan nyata milik Bab 10; fungsi admitansi terhadap frekuensi formal milik Buku 8.

<details>
<summary>A. Syarat Resonansi Paralel Ideal: B_C = B_L dan Admitansi Minimum</summary>

**Brief:** Tujuan: pembaca dapat menurunkan syarat resonansi paralel ideal dari admitansi cabang. Cakupan: titik tolak admitansi total Y = 1/R + j(B_C + B_L) dengan B_C = ωC positif dan B_L = −1/(ωL) negatif sesuai tanda suseptansi Buku 3 Bab 6 subbab C, argumen bahwa admitansi minimum tercapai saat B_C + B_L = 0, penyelesaian menjadi ω₀ = 1/√(LC) yaitu rumus yang sama dengan seri untuk kasus ideal, penegasan bahwa kesamaan rumus ini khusus paralel ideal tanpa rugi dan akan bergeser bila rugi masuk sesuai Bab 10, contoh menghitung f₀ untuk L = 10 mH dan C = 100 nF paralel yaitu sekitar 5,03 kHz, dan latihan menghitung syarat dan f₀ tiga pasangan paralel. Kedalaman: penurunan empat baris dan tiga latihan. Notasi: B siemens bertanda; ω₀ rad/s dan f₀ hertz; L dan C dikonversi ke satuan pokok eksplisit. Asumsi dan batas: ideal berarti cabang L tanpa resistansi; penyimpangan nyata menjadi Bab 10 dan batas keberlakuan dinyatakan di sana. Kesalahan umum: memakai syarat B total nol untuk rangkaian paralel dengan rugi lalu heran frekuensinya bergeser. Keterkaitan: memakai admitansi Buku 3 Bab 6; pergeseran akibat rugi Bab 10 subbab B dan perbandingan dengan seri Bab 11 subbab A.

</details>

<details>
<summary>B. Impedansi Maksimum pada Frekuensi Resonansi Paralel</summary>

**Brief:** Tujuan: pembaca dapat menghitung impedansi rangkaian paralel pada resonansi dan menafsirkan maksimumnya. Cakupan: pernyataan bahwa pada B total nol admitansi tinggal konduktansi sehingga Z maksimum dan bersifat resistif, kasus ideal cabang L dan C murni dengan hanya R beban paralel bahwa Z resonansi sama dengan R tersebut, contoh menghitung Z pada f₀ untuk rangkaian paralel dengan R = 1 kiloohm yaitu 1000 ∠ 0° ohm dan membandingkannya dengan Z pada frekuensi geser yang lebih kecil, penafsiran bahwa rangkaian paralel menolak arus pada f₀ kebalikan seri yang meneruskannya, dan latihan menghitung Z resonansi dan Z geser tiga rangkaian. Kedalaman: tiga latihan dua titik frekuensi dengan perbandingan. Notasi: Z ohm polar; geseran dinyatakan persen; R beban paralel ohm sebagai penentu Z resonansi ideal. Asumsi dan batas: Z maksimum = R hanya untuk model ideal; dengan rugi kumparan nilai dan sudutnya bergeser sesuai Bab 10 subbab C. Kesalahan umum: menghitung Z paralel ideal sebagai tak hingga lalu bingung saat ada R beban; keduanya kasus berbeda yang dibedakan eksplisit. Keterkaitan: memakai subbab A dan admitansi Buku 3 Bab 8; perilaku arus sumbernya subbab C dan aplikasi beban penguatnya Bab 12 subbab D.

</details>

<details>
<summary>C. Arus Sumber Minimum sementara Arus internal L dan C Beredar Besar</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan dan menghitung fenomena arus beredar yang melampaui arus sumber pada resonansi paralel. Cakupan: perhitungan bahwa arus cabang I_C = V/X_C dan I_L = V/X_L sama besar berlawanan fasa sehingga saling meniadakan di simpul sumber, akibat arus sumber hanya memasok arus R yaitu minimum, contoh angka rangkaian R = 1 kiloohm dengan X_L = X_C = 100 ohm pada f₀ sehingga arus cabang 10 kali arus sumber, penafsiran bahwa energi berosilasi di dalam loop L-C dan sumber hanya mengganti rugi, kaitan bahwa rasio arus beredar terhadap arus sumber adalah Q paralel yang dibakukan Bab 9 subbab A, dan latihan menghitung arus cabang dan sumber tiga rangkaian paralel. Kedalaman: tiga latihan dengan satu pembahasan rasio 10 kali. Notasi: arus cabang dan arus sumber ampere efektif; rasio beredar dinyatakan kelipatan; fasor arus cabang dinyatakan berlawanan 180 derajat. Asumsi dan batas: fenomena arus besar internal menuntut spesifikasi komponen cabang yang memadai meski arus sumber kecil; ini kebalikan pelajaran tegangan lebih seri Bab 4. Kesalahan umum: memilih penghantar cabang berdasarkan arus sumber sehingga cabang L-C kepanasan. Keterkaitan: memakai Bab 3 subbab C versi paralel; rasionya menjadi Q Bab 9 subbab A; julukan rangkaiannya subbab D.

</details>

<details>
<summary>D. Julukan Rangkaian Tank karena Arus yang Berputar di Dalamnya</summary>

**Brief:** Tujuan: pembaca dapat memahami dan memakai istilah rangkaian tank beserta konotasi praktisnya. Cakupan: asal julukan yaitu arus beredar yang berputar di dalam loop L-C seperti cairan berputar dalam tangki yang istilah Inggrisnya tank circuit dan padanan Indonesia rangkaian tank atau rangkaian tangki dinyatakan pada kemunculan pertama, makna praktis bahwa tank menyimpan energi osilasi dan melepaskannya perlahan sesuai Q-nya, pemakaian istilah di literatur dan lembar data sehingga pembaca mengenalinya, contoh menyebutkan tiga konteks pemakaian istilah yaitu osilator, penala penerima, dan bank kapasitor jaringan yang analoginya arus reaktif beredar Buku 6, dan latihan menjelaskan julukan dalam tiga kalimat sebagai pemantapan. Kedalaman: satu latihan penjelasan dengan tiga konteks pemakaian istilah. Notasi: istilah rangkaian tank didefinisikan eksplisit; konteks disebut tanpa rincian karena osilator milik berkas Elektronika Analog. Asumsi dan batas: analogi bank kapasitor jaringan disebut sebagai kemiripan konsep arus beredar bukan kesamaan rangkaian; resonansi jaringan yang berbahaya dibahas Bab 13. Kesalahan umum: mengira rangkaian tank adalah jenis komponen padahal julukan topologi. Keterkaitan: memakai subbab C; Q sebagai ukuran mutu penyimpanan tank menjadi Bab 9; osilator sebagai penerapan dirujuk ke berkas Elektronika Analog.

</details>

<details>
<summary>E. Contoh Perhitungan Resonansi Paralel Ideal dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan resonansi paralel ideal lengkap dari komponen sampai arus cabang. Cakupan: kasus tank dengan L = 10 mH, C = 100 nF, dan R beban paralel 1 kiloohm didorong sumber arus 1 mA efektif variabel frekuensi; perhitungan f₀ sekitar 5,03 kHz; perhitungan X_L = X_C pada f₀ sekitar 316 ohm; impedansi tank pada f₀ yaitu 1000 ohm resistif; tegangan tank pada f₀ yaitu 1 volt maksimum; arus cabang L dan C sekitar 3,16 mA yaitu 3,16 kali arus sumber; verifikasi arus cabang saling meniadakan di simpul; dan simpulan perilaku maksimum tegangan pada resonansi paralel. Kedalaman: satu kasus penuh tujuh langkah dengan verifikasi simpul. Notasi: sumber arus mA; tegangan tank volt; X ohm; arus cabang mA dengan rasio terhadap sumber; verifikasi fasor dinyatakan kartesius. Asumsi dan batas: cabang L ideal tanpa rugi; versi dengan DCR dihitung ulang pada Bab 10 subbab E sebagai kelanjutan kasus ini. Kesalahan umum: menghitung tegangan tank dari pembagi arus tanpa menyadari Z maksimum tepat di f₀. Keterkaitan: merangkum Bab 8; kasus ini diulang dengan rugi pada Bab 10 subbab E dan menjadi tank contoh Bab 12 subbab D.

</details>

</details>

<details>
<summary><strong>Bab 9: Faktor Kualitas pada Resonansi Paralel</strong></summary>

**Fokus bab:** Membakukan Q paralel dari rasio arus beredar beserta pengaruh resistansi beban.

**Capaian bab:** Pembaca mampu menghitung Q paralel, membandingkannya dengan Q seri, dan memperhitungkan pembebanan terhadap Q efektif.

**Batas bab:** Q paralel ideal dan terbebani resistif; model rugi lengkap milik Bab 10; Q dalam fungsi alih milik Buku 8.

<details>
<summary>A. Definisi Q Paralel sebagai Rasio Arus Beredar terhadap Arus Sumber</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan Q paralel dari arus beredar dan menghitungnya. Cakupan: definisi Q paralel sebagai rasio arus beredar di cabang L atau C terhadap arus sumber pada resonansi, kesetaraannya dengan definisi energi 2π kali energi tersimpan dibagi desipasi per periode yang dinyatakan sebagai hasil dengan penurunan milik berkas Analisis Rangkaian Listrik, contoh menghitung Q = 3,16/1 = 3,16 untuk kasus Bab 8 subbab E, catatan bahwa definisi arus beredar ini cermin definisi tegangan lebih pada seri Bab 4 subbab B, dan latihan menghitung Q paralel tiga rangkaian dari arus cabang dan sumbernya. Kedalaman: tiga latihan dengan satu pembahasan cermin seri-paralel. Notasi: Q tak bersatuan; arus beredar dan arus sumber ampere atau mA konsisten; rasio dinyatakan dua desimal. Asumsi dan batas: definisi mengandaikan resonansi tepat dan cabang ideal; dengan rugi dan geseran frekuensi nilai efektifnya Bab 10. Kesalahan umum: menghitung Q paralel dengan rumus Q seri ω₀L/R karena tertukar struktur. Keterkaitan: memakai Bab 8 subbab C; rumus praktisnya subbab B dan perbandingan kedua Q subbab C.

</details>

<details>
<summary>B. Rumus Q = R/(ω₀L) untuk Rangkaian Paralel Ideal</summary>

**Brief:** Tujuan: pembaca dapat menghitung Q paralel langsung dari komponen dengan rumus dan memahami kebalikannya terhadap seri. Cakupan: pernyataan rumus Q = R/(ω₀L) = ω₀CR untuk paralel ideal dengan R resistansi paralel total, penjelasan mengapa Q paralel naik dengan R besar sedangkan Q seri naik dengan R kecil sebagai konsekuensi struktur, contoh menghitung Q kasus Bab 8 subbab E melalui rumus yaitu 1000/316 sekitar 3,16 yang cocok dengan definisi arus, pemeriksaan konsistensi dua jalur sebagai kebiasaan verifikasi, dan latihan menghitung Q paralel empat rangkaian berbeda R. Kedalaman: empat latihan dengan satu verifikasi dua jalur. Notasi: R ohm paralel; ω₀L ohm; Q tak bersatuan; kesetaraan bentuk ω₀CR dinyatakan dan diperiksa satuan. Asumsi dan batas: R adalah gabungan paralel seluruh resistansi termasuk resistansi beban dan rugi yang dikonversi ke bentuk paralel; dengan rugi kumparan seri konversinya menjadi Bab 10. Kesalahan umum: memasukkan R seri kumparan ke rumus paralel tanpa konversi. Keterkaitan: memakai subbab A; konversi rugi seri ke paralel Bab 10 subbab C dan pembebanan subbab D.

</details>

<details>
<summary>C. Perbandingan Perilaku Q Seri dan Q Paralel</summary>

**Brief:** Tujuan: pembaca dapat menyusun dan memakai perbandingan sistematis Q kedua struktur tanpa tertukar. Cakupan: perbandingan berpasangan yang disajikan sebagai senarai karena tabel dilarang yaitu rumus Q seri ω₀L/R melawan Q paralel R/(ω₀L), efek memperbesar R yaitu Q seri turun melawan Q paralel naik, besaran yang diperkuat saat resonansi yaitu tegangan elemen pada seri melawan arus cabang pada paralel, impedansi pada resonansi yaitu minimum R melawan maksimum R, dan arus sumber yaitu maksimum melawan minimum, latihan mengisi sepuluh sel perbandingan dari ingatan sebagai drill, dan contoh mendiagnosis satu kesalahan tukar rumus pada cuplikan perhitungan. Kedalaman: sepuluh latihan pengisian pasangan dan satu diagnosis kesalahan. Notasi: pasangan dinyatakan konsisten urutan seri dahulu; rumus ditulis dengan simbol yang sama L, C, R, ω₀ agar kontrasnya tampak. Asumsi dan batas: perbandingan untuk struktur dasar masing-masing; struktur hibrida dianalisis dari definisi bukan dari hafalan pasangan. Kesalahan umum: menghafal pasangan tanpa memahami alasan struktur sehingga kasus hibrida dijawab salah. Keterkaitan: merangkum Bab 4, Bab 5, Bab 8, dan Bab 9; perbandingan ini menjadi isi Bab 11 subbab A dan B dalam bentuk lebih lengkap.

</details>

<details>
<summary>D. Pengaruh Resistansi Beban terhadap Q Efektif</summary>

**Brief:** Tujuan: pembaca dapat menghitung penurunan Q akibat pembebanan dan memperhitungkannya sejak rancangan. Cakupan: mekanisme bahwa beban resistif yang tersambung paralel dengan tank menggabungkan diri menjadi R total lebih kecil sehingga Q efektif turun sesuai rumus subbab B, contoh tank Q = 50 tanpa beban yang jatuh ke Q = 10 setelah dibebani resistansi setara seperlima R tank, konsekuensi rancangan yaitu selektivitas nyata di papan rangkaian jauh lebih buruk daripada di atas kertas, praktik memperhitungkan resistansi keluaran tahap penggerak dan resistansi masukan tahap berikut sejak awal sebagai konsep yang rinciannya milik berkas Elektronika Analog, dan latihan menghitung Q terbebani tiga kasus. Kedalaman: tiga latihan Q terbebani dengan satu pembahasan konsekuensi rancangan. Notasi: R tank dan R beban ohm digabung paralel melalui rumus Buku 3 Bab 8; Q tanpa beban dan terbebani dinyatakan berpasangan. Asumsi dan batas: pembebanan dimodelkan resistif murni; beban reaktif menggeser juga f₀ yang analisisnya gabungan Bab 10 dan buku ini. Kesalahan umum: merancang Q tinggi di kertas lalu heran selektivitas hilang setelah dirakit karena pembebanan. Keterkaitan: memakai rumus subbab B dan paralel Buku 3 Bab 8; konsekuensinya pada rancangan penerima menjadi Bab 12 subbab D dan verifikasi rakitan Bab 15 subbab D.

</details>

<details>
<summary>E. Contoh Perhitungan Q Paralel dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan Q paralel lengkap tanpa dan dengan beban. Cakupan: kasus tank L = 10 mH, C = 100 nF dengan rugi kumparan diabaikan dahulu dan R tank 10 kiloohm; perhitungan f₀ sekitar 5,03 kHz dan X_L sekitar 316 ohm; Q tanpa beban = 10000/316 sekitar 31,6; BW sekitar 159 Hz; pemasangan beban 2,5 kiloohm paralel sehingga R total 2 kiloohm; Q efektif turun menjadi sekitar 6,3 dan BW melebar menjadi sekitar 800 Hz; perbandingan selektivitas sebelum dan sesudah beban dalam dB penolakan pada satu frekuensi pengganggu; dan simpulan pentingnya memperhitungkan beban. Kedalaman: satu kasus penuh tujuh langkah dengan perbandingan selektivitas. Notasi: R kiloohm dan ohm konsisten; Q dua desimal; BW hertz; penolakan dB dihitung dari rasio impedansi pada frekuensi pengganggu. Asumsi dan batas: rugi kumparan sengaja diabaikan di kasus ini dan dimasukkan pada versi Bab 10 subbab E sebagai kelanjutan; sumber dianggap arus ideal. Kesalahan umum: melaporkan Q 31,6 sebagai spesifikasi padahal dalam rangkaian nyata Q efektifnya 6,3. Keterkaitan: memakai Bab 8 subbab E sebagai dasar kasus; versi dengan rugi kumparan Bab 10 subbab E dan tank terbebani ini menjadi model Bab 12 subbab D.

</details>

</details>

<details>
<summary><strong>Bab 10: Resonansi pada Rangkaian dengan Rugi Kumparan</strong></summary>

**Fokus bab:** Memasukkan rugi nyata kumparan ke analisis resonansi paralel beserta pergeseran dan batas pendekatan yang diakibatkannya.

**Capaian bab:** Pembaca mampu memodelkan kumparan nyata, menghitung pergeseran frekuensi resonansi, impedansi resonansi nyata, dan menilai keberlakuan pendekatan Q tinggi.

**Batas bab:** Rugi kumparan sebagai R seri; rugi dielektrik kapasitor disinggung setara; model frekuensi tinggi lanjut milik Buku 3 Bab 14 subbab C.

<details>
<summary>A. Model Nyata Kumparan: Induktansi dengan Resistansi Seri (menyambung Buku 3 Bab 14)</summary>

**Brief:** Tujuan: pembaca dapat menyusun model kumparan nyata sebagai dasar analisis resonansi yang realistis. Cakupan: pengulangan terapan model Z_kumparan = R_s + jωL dari Buku 3 Bab 14 subbab A dengan R_s yaitu DCR, alasan mengapa rugi kumparan dominan terhadap rugi kapasitor pada kebanyakan rangkaian tertala sehingga kapasitor sering boleh dianggap ideal sebagai penyederhanaan beralasan, konsekuensi bahwa cabang L-C paralel kini memuat R_s yang mengubah syarat resonansi dan impedansi maksimum, contoh menyatakan model untuk kumparan 10 mH dengan DCR 5 ohm pada kasus tank, dan latihan menyusun model tiga kumparan berbeda data lembar. Kedalaman: tiga latihan penyusunan model dari data DCR dan L. Notasi: R_s ohm sebagai lambang rugi seri kumparan yang didefinisikan pada kemunculan pertama; L henry; cabang dinyatakan sebagai Z seri R_s dan L lalu paralel dengan C. Asumsi dan batas: model orde pertama tanpa kapasitansi antar lilitan; batas frekuensi tinggi model milik Buku 3 Bab 14 subbab C. Kesalahan umum: menggambar R_s paralel dengan L padahal posisi serinya yang sesuai fisis kawat. Keterkaitan: menyambung Buku 3 Bab 14 subbab A; akibat R_s pada resonansi menjadi subbab B sampai D bab ini.

</details>

<details>
<summary>B. Pergeseran Frekuensi Resonansi akibat Rugi Kumparan</summary>

**Brief:** Tujuan: pembaca dapat menghitung frekuensi resonansi paralel nyata yang bergeser dari nilai ideal. Cakupan: pernyataan hasil bahwa dengan R_s pada cabang induktif syarat admitansi imajiner nol memberi ω_r = √(1/(LC) − (R_s/L)²) sebagai hasil yang diterima dengan penurunan aljabar admitansi yang ditunjukkan kerangkanya satu langkah, pengamatan bahwa frekuensi resonansi nyata sedikit lebih rendah daripada ideal dan hanya berbeda nyata bila R_s besar relatif terhadap ω₀L, contoh menghitung pergeseran untuk tank 10 mH, 100 nF, R_s = 5 ohm yang bergeser dari 5,03 kHz menjadi sekitar 5,02 kHz yaitu di bawah 0,3 persen, kriteria praktis bahwa untuk Q kumparan di atas sekitar 20 pergeseran boleh diabaikan, dan latihan menghitung pergeseran tiga kasus R_s berbeda. Kedalaman: tiga latihan dengan satu penilaian kelayakan abaian per kasus. Notasi: ω_r rad/s hasil nyata dibedakan dari ω₀ ideal; Q kumparan didefinisikan ω₀L/R_s pada kemunculan pertama; pergeseran dinyatakan persen. Asumsi dan batas: rumus untuk model R_s seri L paralel C; definisi frekuensi resonansi sendiri beragam menurut kriteria sudut nol atau impedansi maksimum murni yang selisihnya kecil untuk Q tinggi dan dicatat. Kesalahan umum: selalu memakai rumus ideal pada kumparan Q rendah sehingga hasil melenceng tanpa disadari. Keterkaitan: memakai model kumparan nyata subbab A yang menyambung Buku 3 Bab 14 subbab A; kriteria abaian Q tinggi menjadi subbab D bab ini dan impedansi resonansinya subbab C.

</details>

<details>
<summary>C. Impedansi Resonansi Paralel Nyata yang Tidak Lagi Tak Hingga</summary>

**Brief:** Tujuan: pembaca dapat menghitung impedansi maksimum tank nyata melalui konversi seri-paralel. Cakupan: prosedur mengonversi cabang seri R_s dan L menjadi bentuk paralel ekivalen R_p dan L_p melalui hubungan R_p ≈ R_s(1 + Q_k²) untuk Q_k cukup tinggi sebagai hampiran baku yang dinyatakan batasnya, akibat bahwa impedansi resonansi tank nyata berhingga yaitu gabungan R_p dengan R beban paralel lain, contoh menghitung R_p untuk R_s = 5 ohm dan Q_k = 31,6 sehingga R_p sekitar 5 kiloohm yang menjelaskan mengapa tank ideal 10 kiloohm pada Bab 9 subbab E secara nyata tinggal separuhnya, penegasan bahwa rugi kumparanlah yang membatasi Z resonansi bukan hanya beban luar, dan latihan menghitung R_p dan Z resonansi tiga kasus. Kedalaman: tiga latihan konversi dengan satu pembahasan pencocokan kasus Bab 9. Notasi: R_s dan R_p ohm; Q_k = ω₀L/R_s tak bersatuan; hampiran dinyatakan sah untuk Q_k di atas sekitar 10; Z resonansi ohm resistif. Asumsi dan batas: hampiran konversi untuk Q_k tinggi; konversi eksak memakai aljabar admitansi penuh yang ditugaskan sebagai latihan lanjut merujuk Buku 4. Kesalahan umum: menjumlahkan R_s langsung dengan R beban paralel karena tertukar topologi. Keterkaitan: memakai konversi seri-paralel Buku 3 Bab 9 pola dan Buku 4 Bab 12 konsep; hasilnya menjadi Q efektif Bab 9 subbab D versi rugi dan contoh subbab E.

</details>

<details>
<summary>D. Pendekatan Q Tinggi dan Batas Keberlakuannya</summary>

**Brief:** Tujuan: pembaca dapat mengetahui kapan seluruh penyederhanaan bab ini sah dan kapan wajib kembali ke aljabar penuh. Cakupan: senarai tiga penyederhanaan yang lahir dari asumsi Q tinggi yaitu f_r ≈ f₀, R_p ≈ R_s Q_k², dan simetri kurva sekitar resonansi, pernyataan batas praktis bahwa ketiganya baik untuk Q_k di atas sekitar 10 dan meragukan di bawah 5, contoh kasus Q_k = 3,16 dari Bab 8 subbab E yang berada di wilayah meragukan sehingga perhitungan idealnya menyimpang terukur, prosedur fallback yaitu hitung admitansi total secara aljabar kompleks penuh dengan alat Buku 3 Bab 6 dan Buku 4, dan latihan mengklasifikasikan empat kasus ke wilayah Q tinggi atau rendah beserta jalur hitung yang tepat. Kedalaman: empat latihan klasifikasi dengan penunjukan jalur hitung. Notasi: Q_k tanpa satuan sebagai penentu wilayah; batas 10 dan 5 dinyatakan sebagai pedoman praktis bukan angka tajam; fallback dinamai jalur aljabar penuh. Asumsi dan batas: pedoman wilayah berlaku untuk tank paralel RLC; untuk seri penyederhanaan lain berlaku sesuai Bab 6 subbab C. Kesalahan umum: memakai semua rumus Q tinggi pada tank rugi besar lalu menyalahkan rumusnya padahal asumsinya yang dilanggar. Keterkaitan: merangkum asumsi subbab A sampai C; jalur aljabar penuh memakai Buku 3 Bab 6; kesadaran asumsi ini menjadi budaya pemeriksaan model Buku 12 Bab 12.

</details>

<details>
<summary>E. Contoh Perhitungan Resonansi dengan Rugi dan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan analisis tank nyata lengkap dan membandingkannya dengan versi idealnya. Cakupan: kasus kelanjutan Bab 8 subbab E dengan L = 10 mH, C = 100 nF, R_s = 5 ohm, sumber arus 1 mA, tanpa R beban luar; perhitungan Q_k = ω₀L/R_s sekitar 63 yang ternyata tinggi sehingga pendekatan sah; perhitungan R_p sekitar 5 × 63² sekitar 19,8 kiloohm; impedansi resonansi nyata sekitar 19,8 kiloohm terhadap ideal tak hingga; tegangan tank pada f_r sekitar 19,8 volt; perhitungan f_r bergeser kecil dari 5,03 ke sekitar 5,029 kHz; arus cabang L sekitar 3,2 mA dan cabang C serupa dengan selisih kecil memasok rugi; dan perbandingan ringkas dengan hasil ideal Bab 8 subbab E. Kedalaman: satu kasus penuh tujuh langkah dengan perbandingan ideal-nyata. Notasi: R_p dan Z resonansi ohm atau kiloohm; tegangan tank volt; f_r hertz lima angka berarti; arus cabang mA. Asumsi dan batas: tanpa R beban luar agar kontras rugi kumparan murni terlihat; penambahan beban mengikuti pola Bab 9 subbab D. Kesalahan umum: menyimpulkan tank ideal menghasilkan tegangan tak hingga dari sumber arus lalu menganggap model ideal selalu lebih aman padahal justru menyesatkan. Keterkaitan: merangkum Bab 10 dengan dasar Bab 8; tank nyata ini menjadi model pembanding Bab 11 dan bahan komponen nyata Bab 15 subbab C.

</details>

</details>
<details>
<summary><strong>Bab 11: Perbandingan Resonansi Seri dan Paralel serta Penerapannya</strong></summary>

**Fokus bab:** Mengonsolidasikan seluruh perbandingan kedua resonansi dan memetakan penerapannya.

**Capaian bab:** Pembaca mampu membandingkan perilaku kedua resonansi secara sistematis, memilih jenis sesuai fungsi, dan mengidentifikasi jenis dari data terukur.

**Batas bab:** Konsolidasi isi bab terdahulu buku ini; penerapan rinci masing-masing menjadi bab penerapannya sendiri.

<details>
<summary>A. Perbandingan Perilaku Impedansi Kedua Jenis Resonansi</summary>

**Brief:** Tujuan: pembaca dapat menyusun perbandingan impedansi kedua resonansi sebagai peta ringkas. Cakupan: pasangan kontras yang disajikan senarai yaitu impedansi pada f₀ minimum R melawan maksimum R, sifat impedansi di bawah f₀ kapasitif untuk seri dan induktif untuk paralel, sifat di atas f₀ berkebalikan, kemiringan perubahan terhadap frekuensi yang tajam di sekitar f₀ pada keduanya, dan rumus f₀ yang sama untuk ideal tetapi berbeda syaratnya dengan rugi, contoh membaca tiga data impedansi-frekuensi lalu menyimpulkan jenis rangkaiannya, dan latihan mengklasifikasikan empat data set. Kedalaman: empat latihan klasifikasi dari data impedansi. Notasi: Z ohm dengan sudut; arah sifat kapasitif dan induktif per wilayah frekuensi dinyatakan konsisten; data set berupa pasangan frekuensi dan |Z|. Asumsi dan batas: klasifikasi dari data mengandaikan pengukuran pada cukup titik frekuensi; tiga titik minimum di sekitar dugaan f₀. Kesalahan umum: menyimpulkan jenis hanya dari satu titik di f₀ padahal sisi-sisi frekuensilah pembeda kuatnya. Keterkaitan: merangkum Bab 2, Bab 3, Bab 8, dan Bab 10; versi arus-tegangannya subbab B dan identifikasi terukur menjadi subbab E serta prosedur ukur Buku 12.

</details>

<details>
<summary>B. Perbandingan Perilaku Arus dan Tegangan saat Resonansi</summary>

**Brief:** Tujuan: pembaca dapat menyusun perbandingan arus-tegangan kedua resonansi dan mengenali cermin gandanya. Cakupan: pasangan kontras senarai yaitu arus sumber maksimum melawan minimum, besaran internal yang diperkuat yaitu tegangan L dan C melawan arus cabang L dan C, faktor pengali yang sama-sama Q, dan sumber tegangan sebagai penggerak alami seri melawan sumber arus sebagai penggerak alami paralel, penjelasan dualitas sebagai alasan kedua struktur saling mencerminkan yang konsep dualnya disebut kualitatif merujuk Buku 4 Bab 13, contoh menghitung besaran internal kedua struktur untuk Q = 10 dengan sumber 10 volt dan 10 mA berpasangan, dan latihan mengisi delapan sel kontras dari ingatan. Kedalaman: delapan latihan pengisian dan satu contoh berpasangan. Notasi: pasangan seri-paralel dinyatakan berurutan konsisten; arus mA dan tegangan volt; Q pengali bersama. Asumsi dan batas: dualitas eksak untuk struktur ideal; dengan rugi dualitasnya menjadi hampiran konversi Bab 10 subbab C. Kesalahan umum: mengharapkan arus cabang paralel besar saat didorong sumber tegangan ideal padahal itu wilayah seri. Keterkaitan: memakai Bab 3, Bab 4, Bab 8, dan Bab 9; dualitas jaringan menjadi Buku 4 Bab 13; pemilihan jenis per fungsi subbab C.

</details>

<details>
<summary>C. Memilih Jenis Resonansi sesuai Fungsi Rangkaian</summary>

**Brief:** Tujuan: pembaca dapat memilih topologi resonansi dari daftar fungsi yang dibutuhkan rangkaian. Cakupan: aturan pilih fungsi-ke-topologi yaitu penerusan selektif satu frekuensi dari sumber tegangan memakai seri karena Z minimum meneruskan, penolakan satu frekuensi atau penyerapan arus minimum memakai paralel karena Z maksimum memblokir, penyimpanan energi osilasi dengan pembebanan arus memakai tank paralel, dan pengali tegangan elemen memakai seri ber-Q tinggi, contoh menerapkan aturan pada tiga kebutuhan yaitu melewatkan nada penala, menolak frekuensi gangguan tunggal, dan membangkitkan osilasi yang ketiganya menunjuk topologi berbeda, rujukan bahwa penerapan trap penolak frekuensi pada sistem daya menjadi Bab 14 subbab B, dan latihan memilih topologi empat kebutuhan. Kedalaman: empat latihan pemilihan dengan alasan satu kalimat per kasus. Notasi: topologi dinamai seri dan paralel atau tank konsisten; fungsi dinyatakan kata kerja penerusan, penolakan, penyimpanan, penguatan tegangan. Asumsi dan batas: aturan untuk satu fungsi dominan; kebutuhan gabungan seperti penerusan sekaligus penolakan memerlukan rangkaian bertingkat milik Buku 8. Kesalahan umum: memilih seri untuk fungsi penolakan karena mengira resonansi selalu meneruskan. Keterkaitan: merangkum Bab 3 sampai Bab 10; peta penerapannya subbab D; keputusan topologi menjadi langkah Bab 15 subbab B.

</details>

<details>
<summary>D. Peta Penerapan: Penalaan, Penyaringan, dan Penguatan Selektif</summary>

**Brief:** Tujuan: pembaca dapat menempatkan ketiga keluarga penerapan resonansi pada satu peta beserta pagar cakupannya. Cakupan: keluarga pertama penalaan yaitu mencocokkan f₀ dengan frekuensi kerja yang diinginkan yang rincian radio-nya Bab 12 dengan pagar batas tegas; keluarga kedua penyaringan yaitu trap dan penyerap frekuensi pengganggu tunggal yang versi sistem dayanya Bab 14 dan versi filter umumnya Buku 8; keluarga ketiga penguatan selektif yaitu beban tank pada penguat agar hanya frekuensi tertala yang mendapat impedansi besar yang konsepnya Bab 12 subbab D dan rinciannya milik berkas Elektronika Analog, contoh menyebut satu produk tiap keluarga secara kualitatif, dan latihan memasangkan lima deskripsi kebutuhan dengan keluarganya. Kedalaman: lima latihan pemasangan keluarga penerapan. Notasi: tiga keluarga dinamai konsisten penalaan, penyaringan, penguatan selektif; pagar cakupan tiap keluarga dinyatakan satu klausa. Asumsi dan batas: peta bersifat penunjuk arah bukan rincian; tiap panah keluar buku ditandai berkas tujuannya sesuai batas lintas-berkas. Kesalahan umum: menarik rincian penerapan dari peta padahal peta hanya penunjuk bab dan berkas. Keterkaitan: merangkum seluruh buku; penalaan Bab 12, penyaringan daya Bab 14, filter umum Buku 8, penguat berkas Elektronika Analog; latihan identifikasi subbab E.

</details>

<details>
<summary>E. Latihan Identifikasi Jenis Resonansi dari Karakteristik Terukur</summary>

**Brief:** Tujuan: pembaca dapat mengidentifikasi jenis resonansi dan parameternya dari data pengukuran laboratorium. Cakupan: prosedur identifikasi empat langkah yaitu sapu frekuensi dan catat arus sumber, cari frekuensi arus ekstrem, periksa jenis ekstrem maksimum atau minimum, dan hitung Q dari BW titik 0,707; kasus pertama data arus memuncak 200 mA di 1 kHz dari sumber 10 volt dengan sayap 0,707 di 950 dan 1050 Hz yang teridentifikasi seri R = 50 ohm dan Q = 10; kasus kedua data arus sumber minimum 1 mA di 5 kHz dengan cabang 20 mA yang teridentifikasi tank Q = 20; latihan mandiri tiga data set tanpa kunci penuh; dan rujukan alat sapuan frekuensi ke Buku 12. Kedalaman: dua kasus terpecahkan penuh dan tiga latihan mandiri. Notasi: arus mA dan tegangan volt; f₀ dan BW hertz; Q dan R hasil dua angka berarti; pola data dinyatakan senarai titik bukan tabel. Asumsi dan batas: identifikasi mengandaikan pengukuran sinusoidal tunak dan sumber ideal; impedansi sumber nyata menggeser hasil yang dicatat sebagai koreksi lanjutan. Kesalahan umum: menyimpulkan paralel dari arus minimum tanpa memeriksa arus cabang sehingga bisa tertukar dengan seri jauh dari resonansi. Keterkaitan: merangkum Bab 11 dengan alat Bab 3, Bab 6, Bab 8, dan Bab 9; prosedur ukur sapuan menjadi Buku 12 Bab 5; kasus tank menjadi bahan Bab 12 subbab D.

</details>

</details>

<details>
<summary><strong>Bab 12: Rangkaian Penalaan dan Aplikasinya pada Penerima Radio</strong></summary>

**Fokus bab:** Prinsip penalaan frekuensi dengan komponen variabel dalam pagar cakupan yang tegas: hanya rangkaian tertala sebagai beban dan kopling, pemilihan L dan C variabel, rentang penalaan, serta selektivitas.

**Capaian bab:** Pembaca mampu menjelaskan prinsip penalaan, menghitung rentang penalaan dari komponen variabel, dan menilai pemisahan stasiun melalui selektivitas.

**Batas bab:** Sesuai putusan verifikasi, bab ini HANYA membahas rangkaian tertala sebagai beban atau kopling, pemilihan induktor dan kapasitor variabel, rentang penalaan, dan selektivitas pemisahan saluran; front-end radio frekuensi, pencampur frekuensi, penguat frekuensi antara, antena, dan rantai penerima lengkap TIDAK dibahas dan berada di luar cakupan seri ini; pembebanan tank mengikuti Bab 9 subbab D.

<details>
<summary>A. Prinsip Penalaan dengan Kapasitor Variabel atau Induktor Variabel</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan prinsip penalaan frekuensi melalui komponen variabel dan memilih jenisnya. Cakupan: prinsip bahwa mengubah C atau L menggeser f₀ sesuai arah Bab 2 subbab D sehingga rangkaian dapat dicocokkan ke frekuensi kerja yang diinginkan, pengenalan kapasitor variabel yaitu pelat berputar dengan kapasitansi berubah menurut sudut putar dan rentang khasnya puluhan sampai ratusan pikofarad yang perlu verifikasi lembar data, pengenalan induktor variabel yaitu inti ferit yang digeser keluar-masuk kumparan untuk perubahan halus, perbandingan pemilihan yaitu kapasitor variabel untuk penalaan lebar dan mudah, induktor variabel untuk trim presisi, dan latihan memilih jenis penala untuk tiga kebutuhan rentang. Kedalaman: tiga latihan pemilihan dengan alasan per kasus. Notasi: C variabel dinyatakan rentang C_min sampai C_max pikofarad; pergeseran inti dinyatakan arah dan efek L; f₀ hasil dari rumus Bab 2 subbab B. Asumsi dan batas: pembahasan komponen sebagai alat penala f₀; rangkaian penerima tempat komponen itu bekerja tidak dibahas sesuai pagar batas bab. Kesalahan umum: menganggap kapasitor variabel mengubah juga tegangan kerjanya padahal kelas tegangannya tetap dan wajib diperiksa terpisah. Keterkaitan: memakai Bab 2 subbab C dan D; perhitungan rentang menjadi subbab E; selektivitas hasil penalaan subbab C.

</details>

<details>
<summary>B. Menala Rangkaian ke Stasiun: Mencocokkan f₀ dengan Frekuensi Pembawa</summary>

**Brief:** Tujuan: pembaca dapat menghitung kedudukan penala untuk frekuensi pembawa yang dituju. Cakupan: konsep frekuensi pembawa sebagai gelombang sinusoidal utama suatu siaran yang frekuensinya ditetapkan regulator dalam pita siaran dan dinyatakan kualitatif tanpa angka alokasi karena rinciannya perlu verifikasi regulasi setempat, prosedur menala yaitu pilih kombinasi L tetap dan C putar sehingga f₀ = 1/(2π√(LC)) sama dengan frekuensi pembawa yang dituju, contoh menghitung C yang diperlukan untuk pembawa 1 MHz dengan L = 200 µH yaitu sekitar 126,6 pF yang cocok dengan kasus Bab 5 subbab E, arah balik menghitung kedudukan C untuk pembawa 800 kHz pada L sama yaitu sekitar 198 pF, dan latihan menghitung C penala untuk empat frekuensi pembawa. Kedalaman: empat latihan dengan satu pembahasan arah balik. Notasi: frekuensi pembawa kilohertz atau megahertz; C pikofarad hasil perhitungan; L mikrohenry tetap. Asumsi dan batas: kecocokan f₀ tepat ke pembawa adalah penyederhanaan; kebutuhan melewatkan pita informasi di sekitar pembawa ditangani selektivitas subbab C dan lebar pita Bab 6; alokasi kanal dan regulasi siaran tidak dibahas. Kesalahan umum: menala f₀ ke tepi pita informasi sehingga isinya terpotong separuh. Keterkaitan: memakai Bab 2 subbab B dan Bab 5 subbab E; kebutuhan BW sinyalnya Bab 6 subbab D; perwujudan komponen subbab A.

</details>

<details>
<summary>C. Peran Selektivitas dalam Memisahkan Stasiun yang Berdekatan</summary>

**Brief:** Tujuan: pembaca dapat menilai kemampuan rangkaian penala memisahkan dua stasiun berdekatan. Cakupan: pernyataan masalah bahwa dua pembawa berjarak beberapa puluh kilohertz menuntut BW tank cukup sempit untuk menolak yang tak dituju namun cukup lebar untuk pita informasi stasiun yang dituju, contoh evaluasi tank Q = 251 pada f₀ = 1 MHz dengan BW sekitar 4 kHz yang menolak pembawa di 1,02 MHz sekitar 34 dB melalui perhitungan rasio impedansi, penilaian bahwa Q terbebani nyata sekitar 10 sampai 50 akibat pembebanan Bab 9 subbab D sehingga penolakan praktisnya lebih rendah dan wajib dihitung dari Q efektif, kriteria pemisahan aman yaitu jarak pengganggu sekurang-kurangnya dua kali BW efektif, dan latihan menilai pemisahan tiga pasang stasiun dengan Q efektif berbeda. Kedalaman: tiga latihan penilaian dengan satu perhitungan penolakan dB. Notasi: jarak stasiun kilohertz; BW efektif dari Q terbebani; penolakan dB dari rasio impedansi pada frekuensi pengganggu; Q efektif dinyatakan sumbernya Bab 9 subbab D. Asumsi dan batas: evaluasi dua stasiun sebagai model; lingkungan spektrum ramai memerlukan analisis filter yang menjadi Buku 8. Kesalahan umum: menilai pemisahan dari Q tanpa beban sehingga hasil terlalu optimistis. Keterkaitan: memakai Bab 7 dan Bab 9 subbab D; angka penolakan menjadi bahan spesifikasi Bab 15 subbab A.

</details>

<details>
<summary>D. Rangkaian Penala Sederhana sebagai Beban Penguat</summary>

**Brief:** Tujuan: pembaca dapat menganalisis tank tertala dalam peran yang masih dalam pagar cakupan yaitu sebagai beban atau kopling selektif. Cakupan: konsep bahwa tank yang dipasang sebagai impedansi beban memberi impedansi maksimum hanya pada f₀ sehingga hanya frekuensi itu yang berkembang besar pada simpul keluaran sesuai prinsip Bab 8 subbab B, contoh menghitung tegangan simpul keluaran tank Bab 9 subbab E yaitu 1 volt pada f₀ terhadap sekitar 0,3 volt pada frekuensi geser 20 persen dengan sumber arus 1 mA, penegasan pagar bahwa analisis penguat transistor atau op-amp yang mengelilingi tank adalah milik berkas Elektronika Analog dan buku ini berhenti pada impedansi beban yang dilihat penguat, konsep kopling antar tank sebagai pemindah energi selektif yang disebut kualitatif karena analisis gandeng milik Buku 3 Bab 15 pola dan Buku 4, dan latihan menghitung impedansi beban tank pada tiga frekuensi. Kedalaman: tiga latihan impedansi beban dengan satu contoh tegangan simpul. Notasi: Z beban ohm dengan sudut; tegangan simpul volt dari hasil kali sumber arus dan Z; geseran frekuensi persen. Asumsi dan batas: penguat dimodelkan sumber arus ideal agar fokus pada tank; model penguat nyata milik Elektronika Analog sesuai pagar batas bab. Kesalahan umum: menganalisis penguatan transistor di dalam buku ini sehingga melampaui pagar V-5. Keterkaitan: memakai Bab 8 subbab B dan Bab 9 subbab E; pagar batas ditegaskan di metadata bab; konsep beban selektif menjadi salah satu keluarga peta Bab 11 subbab D.

</details>

<details>
<summary>E. Contoh Perhitungan Rentang Penalaan dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat merancang rentang penalaan lengkap dari spesifikasi pita frekuensi ke komponen variabel. Cakupan: kasus penala dengan pita yang diminta 800 kHz sampai 1,6 MHz memakai L tetap dan kapasitor variabel; rasio frekuensi 2 menuntut rasio kapasitansi 4 karena f₀ berbanding 1/√C; pemilihan C_min = 50 pF dan C_max = 200 pF sebagai kandidat yang rasionya tepat 4; perhitungan L yang memenuhi yaitu dari f maksimum L = 1/(4π²f²C_min) sekitar 248 µH dan pemeriksaan f minimum dengan C_max menghasilkan sekitar 800 kHz yang cocok; penyesuaian ke nilai baku 250 µH dan perhitungan ulang kedua ujung rentang yaitu sekitar 805 kHz sampai 1,61 MHz; penilaian selisih terhadap spesifikasi; dan latihan merancang rentang penala dua pita berbeda. Kedalaman: satu kasus penuh enam langkah dengan nilai baku dan dua latihan. Notasi: f kilohertz dan megahertz; C pikofarad; L mikrohenry; rasio dinyatakan pangkat karena hubungan akar. Asumsi dan batas: L dianggap tetap dan bebas rugi besar; Q penalaan nyata dan selektivitas hasilnya mengikuti Bab 12 subbab C; pita di luar contoh tidak diklaim sebagai alokasi resmi. Kesalahan umum: melupakan hubungan kuadrat sehingga memilih rasio C = 2 untuk rasio f = 2. Keterkaitan: memakai Bab 2 subbab B dan C; komponen variabelnya subbab A; verifikasi selektivitas rentang terpilih menjadi pola Bab 15 subbab D.

</details>

</details>

<details>
<summary><strong>Bab 13: Bahaya Resonansi pada Sistem Tenaga Listrik</strong></summary>

**Fokus bab:** Mekanisme resonansi yang tidak diinginkan pada sistem tenaga antara induktansi jaringan, kapasitor, dan harmonisa beban.

**Capaian bab:** Pembaca mampu menjelaskan pasangan L-C jaringan, mekanisme ferroresonansi, pemicuan harmonisa, dan menghitung frekuensi resonansi jaringan sederhana.

**Batas bab:** Perhitungan orde resonansi sederhana; analisis harmonisa spektral penuh milik Buku 11; pengaman dan koordinasi milik berkas Proteksi dan Pengaman Listrik.

<details>
<summary>A. Sumber Induktansi Jaringan yang Berpasangan dengan Bank Kapasitor</summary>

**Brief:** Tujuan: pembaca dapat mengidentifikasi pasangan resonan tersembunyi antara jaringan dan kapasitor koreksi. Cakupan: penjelasan bahwa setiap titik pemasangan kapasitor melihat induktansi sumber yaitu gabungan transformator dan impedansi jaringan hulu sehingga pasangan L-C terbentuk otomatis tanpa dirancang, pernyataan bahwa orde resonansi h_r ≈ √(S_sc/Q_c) dari Buku 6 Bab 9 subbab E adalah cara cepat menaksir frekuensi resonansinya, contoh taksiran S_sc = 3 MVA dan Q_c = 104 kvar yang h_r-nya sekitar 5,4 yaitu 270 Hz dan dekat harmonisa ke-5, penegasan bahwa resonansi jaringan bukan gangguan eksotis melainkan konsekuensi pasti pemasangan kapasitor yang wajib diperiksa, dan latihan menghitung h_r untuk tiga pasangan S_sc dan Q_c. Kedalaman: tiga latihan taksiran dengan satu pembahasan kedekatan harmonisa ke-5. Notasi: S_sc daya hubung singkat VA; Q_c var; h_r orde tanpa satuan; frekuensi resonansi = h_r dikali 50 Hz dinyatakan eksplisit. Asumsi dan batas: taksiran mengandaikan jaringan hulu dominan induktif; kapasitansi kabel panjang menambah pasangan resonansi lain yang dicatat sebagai faktor tambahan. Kesalahan umum: menganggap risiko selesai karena kapasitor dipasang jauh dari beban nonlinier padahal resonansi terlihat dari titik pemasangan ke hulu. Keterkaitan: memakai Buku 6 Bab 9 subbab E; pemicuan harmonisanya subbab C dan analisis penuh Buku 11 Bab 12; peredamannya Bab 14.

</details>

<details>
<summary>B. Mekanisme Ferroresonansi dengan Transformator dan Kapasitansi Jaringan</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mekanisme ferroresonansi dan membedakannya dari resonansi linier. Cakupan: penjelasan bahwa ferroresonansi melibatkan induktansi inti transformator yang jenuh sehingga L tidak tetap melainkan bergantung arus, pasangan fisisnya yaitu transformator tanpa beban atau ringan berhadapan dengan kapasitansi kabel atau kapasitor kopling, gejala khasnya yaitu tegangan lebih yang bertahan dan tak sinusoidal, lonjakan arus, dengung, dan panas yang dapat merusak transformator dan arrester, pemicu umum yaitu penyakelaran satu fasa pada jaringan tiga fasa atau kehilangan tanah yang situasinya dirujuk ke berkas Proteksi dan Pengaman Listrik, dan latihan menjelaskan tiga gejala dan menelusuri kemungkinan pemicunya. Kedalaman: tiga latihan gejala-pemicu dengan pembedaan linier-nonlinier. Notasi: istilah ferroresonansi didefinisikan pada kemunculan pertama; saturasi inti dirujuk ke Buku 11 atau berkas Transformator; tidak ada rumus karena nonlinier. Asumsi dan batas: analisis kuantitatif ferroresonansi memerlukan simulasi nonlinier dan di luar cakupan; buku ini memberi pengenalan mekanisme dan kesadaran risiko. Kesalahan umum: menerapkan rumus f₀ = 1/(2π√(LC)) pada ferroresonansi padahal L-nya berubah-ubah selama kejadian. Keterkaitan: memakai konsep saturasi Buku 11 dan berkas Transformator; pemicu penyakelaran dirujuk berkas Proteksi dan Pengaman Listrik; pencegahan umumnya Bab 14.

</details>

<details>
<summary>C. Resonansi yang Terpicu Harmonisa Beban Nonlinier (rujukan Buku 11 Bab 12)</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan bagaimana harmonisa beban nonlinier menemukan frekuensi resonansi jaringan. Cakupan: mekanisme bahwa beban nonlinier menyuntik arus harmonisa spektrum luas dan setiap komponen yang frekuensinya dekat h_r jaringan diperkuat Q rangkaian sesuai prinsip Bab 5 dan Bab 8, akibat pada kapasitor yaitu arus riak harmonisa menambah panas dan memperpendek umur karena rugi dielektrik dan I²R yang kuantifikasi spektralnya milik Buku 11 Bab 12 dan Bab 13, akibat pada tegangan yaitu distorsi tegangan bus yang dapat mengganggu peralatan elektronik lain, contoh kualitatif bank kapasitor di pabrik dengan penyearah besar yang h_r-nya jatuh di orde 5, rujukan tegas analisis lengkap ke Buku 11, dan latihan mengurutkan rantai sebab-akibat lima mata rantai. Kedalaman: satu latihan rantai lima mata rantai dengan dua rujukan kuantifikasi. Notasi: harmonisa dinyatakan orde h dan frekuensi h kali 50 Hz; h_r dari subbab A; penguatan dinyatakan Q kali tanpa angka spektral penuh. Asumsi dan batas: buku ini hanya mekanisme pemicuan; perhitungan spektral arus harmonisa per orde dan standar batas menjadi Buku 11 sesuai rujukan kerangka. Kesalahan umum: menyalahkan kapasitor sebagai sumber harmonisa padahal kapasitor justru korban yang memperbesar arus harmonisa yang sudah ada. Keterkaitan: memakai subbab A; analisis penuh Buku 11 Bab 12; pencegahan reaktor detuned menjadi Bab 14 subbab B dan Buku 6 Bab 11.

</details>

<details>
<summary>D. Gejala Tegangan Lebih dan Arus Lebih yang Merusak Peralatan</summary>

**Brief:** Tujuan: pembaca dapat mengenali gejala kerusakan akibat resonansi jaringan dan menghubungkannya dengan mekanisme buku ini. Cakupan: senarai empat gejala merusak yaitu tegangan lebih pada bus yang melampaui kelas isolasi peralatan sesuai mekanisme Bab 4 versi jaringan, arus lebih pada kapasitor yang melampaui arus riak maksimumnya dan memicu jebolnya unit, kerja pengaman yang tidak diharapkan karena arus besar terdeteksi sebagai gangguan, dan panas serta dengung reaktor atau transformator, penjelasan bahwa penguatan Q jaringan yang rendah sekalipun dapat berbahaya karena tegangan dasar sistem tenaga sudah tinggi, penegasan rujukan koordinasi pengaman ke berkas Proteksi dan Pengaman Listrik dan keselamatan kerja ke berkas Keselamatan Kerja Kelistrikan, dan latihan memasangkan empat gejala dengan mekanisme dan peralatan korbannya. Kedalaman: empat latihan pemasangan gejala-mekanisme-korban. Notasi: tegangan lebih dinyatakan persen terhadap nominal; arus kapasitor dinyatakan rasio terhadap arus nominalnya; Q jaringan tanpa satuan. Asumsi dan batas: angka batas peralatan mengikuti lembar data masing-masing dan perlu verifikasi; pembahasan tidak mencakup desain pengaman. Kesalahan umum: mengira resonansi jaringan selalu menghasilkan angka Q raksasa padahal Q rendah dengan tegangan dasar tinggi sudah cukup merusak. Keterkaitan: memakai Bab 4 subbab C pola dan subbab A sampai C bab ini; rujukan pengaman dan keselamatan ke berkas masing-masing; pencegahannya Bab 14.

</details>

<details>
<summary>E. Studi Kasus Sederhana Perhitungan Frekuensi Resonansi Jaringan</summary>

**Brief:** Tujuan: pembaca dapat menghitung frekuensi resonansi satu konfigurasi jaringan sederhana dan menilai risikonya. Cakupan: kasus gardu 20 kV dengan transformator 1 MVA yang impedansi hubung singkatnya 5 persen sehingga S_sc di sisi 20 kV sekitar 20 MVA, rencana pemasangan bank kapasitor 400 kvar untuk koreksi faktor daya sesuai pola Buku 6 Bab 10; perhitungan h_r = √(20000/400) sekitar 7,1 yaitu 354 Hz; penilaian terhadap spektrum harmonisa khas beban yaitu dekat orde 7 yang lazim dari beban enam denyut; diskusi pilihan mitigasi yaitu geser ukuran bank menjadi dua langkah 200 kvar yang h_r-nya naik ke sekitar 10, atau pasang reaktor detuned rasio 7 persen yang menggeser cabang ke bawah orde 5 sesuai Buku 6 Bab 11; keputusan memilih reaktor detuned dengan alasan; dan latihan menghitung h_r untuk tiga ukuran bank berbeda. Kedalaman: satu kasus penuh enam langkah dengan keputusan mitigasi dan tiga latihan. Notasi: S_sc MVA dari perhitungan S_trafo dibagi persen impedansi dinyatakan langkahnya; Q_c kvar; h_r dua angka berarti; frekuensi resonansi = h_r × 50 Hz. Asumsi dan batas: model satu sumber induktif dominan; kabel dan kapasitansi lain diabaikan dan dinyatakan; spektrum harmonisa nyata wajib diukur sesuai Bab 14 subbab D. Kesalahan umum: menghitung S_sc tanpa membagi persen impedansi sehingga h_r tertaksir terlalu rendah. Keterkaitan: memakai Buku 6 Bab 9, Bab 10, dan Bab 11; mitigasi reaktor rinciannya Bab 14 subbab B; pengukuran harmonisa pra-pemasangan Bab 14 subbab D dan Buku 11.

</details>

</details>

<details>
<summary><strong>Bab 14: Cara Menghindari dan Meredam Resonansi yang Tidak Diinginkan</strong></summary>

**Fokus bab:** Strategi pencegahan dan peredaman resonansi jaringan melalui penempatan frekuensi, redaman, dan pembagian langkah kapasitor.

**Capaian bab:** Pembaca mampu menerapkan lima strategi mitigasi resonansi dan menyusun daftar periksa perencanaan.

**Batas bab:** Strategi tingkat perencanaan; spesifikasi rinci reaktor detuned milik Buku 6 Bab 11; analisis spektral milik Buku 11.

<details>
<summary>A. Menjauhkan Frekuensi Resonansi dari Harmonisa Dominan Beban</summary>

**Brief:** Tujuan: pembaca dapat memakai penempatan frekuensi sebagai strategi mitigasi pertama. Cakupan: prinsip bahwa bahaya terjadi bila h_r jatuh dekat orde harmonisa yang amplitudonya besar sehingga strategi dasarnya menggeser h_r menjauh dari orde dominan, daftar orde dominan lazim beban nonlinier yaitu orde 3, 5, dan 7 yang keberadaannya per instalasi wajib diukur bukan diandaikan, cara menggeser h_r yaitu ubah Q_c atau ubah titik pemasangan yang mengubah S_sc terlihat sesuai rumus subbab Bab 13 A, contoh menggeser h_r dari 5,4 ke 3,0 dengan melipatkan Q_c dan penilaian bahwa 3,0 justru dekat orde 3 sehingga contoh menunjukkan pergeseran wajib dua arah dinilai, dan latihan mengevaluasi tiga rencana ukuran bank terhadap tiga kandidat orde dominan. Kedalaman: tiga latihan evaluasi penempatan dengan penilaian dua arah. Notasi: h_r orde tanpa satuan; orde harmonisa bilangan bulat; frekuensi = orde × 50 Hz dinyatakan; margin aman dinyatakan selisih orde. Asumsi dan batas: orde dominan per instalasi perlu verifikasi pengukuran; buku ini tidak menetapkan spektrum baku. Kesalahan umum: menggeser h_r ke satu arah tanpa memeriksa orde di arah sebaliknya sehingga keluar dari orde 5 masuk orde 3. Keterkaitan: memakai Bab 13 subbab A dan E; ukuran bank bertahap subbab C; pengukuran spektrum subbab D dan Buku 11 Bab 12.

</details>

<details>
<summary>B. Menambahkan Resistansi atau Reaktor untuk Meredam Q</summary>

**Brief:** Tujuan: pembaca dapat memilih antara peredaman resistif dan penalaan detuned dengan reaktor. Cakupan: opsi pertama menambah resistansi pada cabang kapasitor untuk menurunkan Q jaringan sehingga puncak resonansi landai dengan harga rugi daya tetap yang dihitung dengan pola Buku 5 Bab 3, opsi kedua memasang reaktor seri dengan kapasitor yang menggeser frekuensi cabang menjadi di bawah orde harmonisa dominan sehingga cabang bersifat induktif pada orde tersebut dan tidak beresonansi dengannya yaitu reaktor detuned yang konsep dan pemilihan rasio 7 persen atau 14 persen telah dibahas Buku 6 Bab 11 subbab B dan C, perbandingan kedua opsi yaitu redaman lawan penggeseran dengan rugi panas masing-masing, contoh memilih opsi untuk kasus Bab 13 subbab E, dan latihan memilih opsi untuk tiga skenario. Kedalaman: tiga latihan pemilihan dengan pernyataan harga rugi per opsi. Notasi: Q jaringan tanpa satuan; rasio detuned persen terhadap reaktansi kapasitor pada 50 Hz merujuk Buku 6 Bab 11; rugi watt sebagai harga dinyatakan rumus arahnya. Asumsi dan batas: spesifikasi rinci reaktor termasuk tegangan dan arus pada frekuensi harmonisa milik Buku 6 Bab 11 dan lembar data pabrikan yang perlu verifikasi; perancangan filter aktif milik berkas Elektronika Daya. Kesalahan umum: memasang reaktor tanpa menghitung ulang tegangan kapasitor yang naik karena pembagian tegangan induktif-kapasitif. Keterkaitan: memakai Buku 6 Bab 11 dan Bab 13 subbab E; peredaman Q konsepnya Bab 4 subbab E versi sistem; strategi pembagian langkah subbab C.

</details>

<details>
<summary>C. Membagi Bank Kapasitor Menjadi Beberapa Langkah (rujukan Buku 6 Bab 10)</summary>

**Brief:** Tujuan: pembaca dapat memakai pembagian langkah bank sebagai alat geser resonansi sekaligus kendali daya reaktif. Cakupan: prinsip bahwa setiap kombinasi langkah yang masuk memberi Q_c berbeda sehingga h_r berbeda dan satu ukuran tunggal menciptakan satu h_r tetap yang bisa sial, keuntungan ganda pembagian yaitu penalaan daya reaktif sesuai kebutuhan beban sesuai Buku 6 Bab 10 subbab B dan penyebaran h_r sehingga tidak ada satu titik resonansi yang selalu aktif, konsekuensi transien setiap penyakelaran langkah yaitu arus masuk dan tegangan lebih sesaat yang analisisnya dirujuk Buku 6 Bab 10 subbab D dan berkas transien, contoh skema dua langkah 200 + 200 kvar dari kasus Bab 13 subbab E dengan h_r per kombinasi yaitu 7,1 untuk satu langkah dan 5,0 untuk dua langkah masuk, dan latihan merancang pembagian tiga langkah untuk kebutuhan 600 kvar. Kedalaman: satu latihan perancangan tiga langkah dengan h_r per kombinasi. Notasi: ukuran langkah kvar; h_r per kombinasi dihitung dengan rumus Bab 13 subbab A; jumlah kombinasi dinyatakan bilangan. Asumsi dan batas: analisis hanya h_r statis per kombinasi; transien penyakelaran dan kendali otomatisnya milik Buku 6 Bab 10 dan berkas Proteksi dan Pengaman Listrik. Kesalahan umum: membagi langkah tanpa menghitung h_r tiap kombinasi sehingga satu kombinasi tetap jatuh di orde berbahaya. Keterkaitan: memakai Buku 6 Bab 10; h_r dari Bab 13 subbab A; strategi lengkap digabung pada daftar periksa subbab E.

</details>

<details>
<summary>D. Survei Harmonisa sebelum Memasang Kapasitor Besar</summary>

**Brief:** Tujuan: pembaca dapat menyusun kerangka survei harmonisa pra-pemasangan sebagai syarat mitigasi yang benar. Cakupan: alasan bahwa seluruh strategi subbab A sampai C memerlukan data spektrum nyata bukan dugaan, butir minimum survei yaitu pengukuran spektrum arus dan tegangan di titik pemasangan pada berbagai pola beban termasuk beban puncak nonlinier, identifikasi orde dominan dan amplitudonya, perhitungan h_r calon dari data S_sc dan Q_c rencana, penilaian kedekatan h_r dengan orde terukur beserta margin, rujukan alat ukur harmonisa dan prosedurnya ke Buku 12 dan teori spektral ke Buku 11 Bab 2 dan Bab 3, pernyataan bahwa angka batas distorsi yang diizinkan mengikuti regulasi setempat dan perlu verifikasi, dan latihan menyusun urutan tujuh langkah survei. Kedalaman: satu latihan urutan tujuh langkah dengan rujukan alat per langkah. Notasi: spektrum dinyatakan daftar orde dan amplitudo persen; h_r orde; margin dinyatakan selisih orde dan persen. Asumsi dan batas: buku ini memberi kerangka survei bukan standar batas; nilai ambang distorsi dan kewajiban hukum menjadi Buku 6 Bab 14 dan Buku 11 Bab 14. Kesalahan umum: melakukan survei sekali pada beban ringan lalu menyimpulkan aman padahal pola harmonisa berubah menurut beban. Keterkaitan: memakai Buku 6 Bab 14 pola survei; pengukuran rinci Buku 12; teori Fourier Buku 11 Bab 2; hasilnya menjadi masukan daftar periksa subbab E.

</details>

<details>
<summary>E. Daftar Periksa Pencegahan Resonansi pada Perencanaan Instalasi</summary>

**Brief:** Tujuan: pembaca dapat memakai dan menyesuaikan daftar periksa pencegahan resonansi pada dokumen perencanaan. Cakupan: daftar sepuluh butir yang disajikan sebagai senarai bernomor karena tabel dilarang yaitu kumpulkan S_sc titik pemasangan, hitung h_r untuk setiap kandidat ukuran bank, ukur atau perkirakan orde harmonisa dominan, pastikan margin h_r terhadap orde dominan, pertimbangkan reaktor detuned bila margin tipis, rancang pembagian langkah beserta h_r tiap kombinasi, periksa tegangan kapasitor termasuk kondisi reaktor seri, periksa arus riak maksimum kapasitor terhadap spektrum terukur, tetapkan titik ukur dan pantau berkala pasca-pemasangan, dan dokumentasikan seluruh asumsi beserta status perlu verifikasinya; contoh penerapan daftar pada kasus Bab 13 subbab E yang menunjukkan butir mana yang memutuskan reaktor detuned; dan latihan menerapkan daftar pada skenario bank 300 kvar baru. Kedalaman: satu latihan penerapan sepuluh butir dengan keluaran keputusan. Notasi: butir dinyatakan kalimat perintah terukur; angka hasil per butir memakai notasi bab-bab sebelumnya. Asumsi dan batas: daftar bersifat kerangka minimum yang wajib disesuaikan kondisi instalasi dan regulasi setempat; butir berstatus perlu verifikasi ditandai eksplisit dalam dokumentasi. Kesalahan umum: mencentang butir tanpa mencatat angka dan sumber datanya sehingga keputusan tak tertelusur. Keterkaitan: merangkum Bab 13 dan Bab 14; dokumentasi asumsi mengikuti pola Buku 6 Bab 14 subbab D dan Bab 15 subbab F; laporan perencanaan menjadi praktik Buku 12 Bab 12.

</details>

</details>

<details>
<summary><strong>Bab 15: Studi Kasus: Merancang Rangkaian Tertala pada Frekuensi Tertentu</strong></summary>

**Fokus bab:** Perancangan rangkaian tertala lengkap berangka dari spesifikasi sampai sensitivitas sebagai rangkuman terapan seluruh buku.

**Capaian bab:** Pembaca mampu menyusun spesifikasi, memilih topologi, menghitung L C R, memverifikasi Q BW dan tegangan lebih, menganalisis sensitivitas toleransi, dan mendokumentasikan rancangan.

**Batas bab:** Perancangan rangkaian tertala tunggal; filter bertingkat milik Buku 8; penerapan radio rinci di luar pagar V-5; kasus daya resonansi jaringan telah di Bab 13 dan Bab 14.

<details>
<summary>A. Spesifikasi Rancangan: Frekuensi Tengah dan Lebar Pita yang Diminta</summary>

**Brief:** Tujuan: pembaca dapat merumuskan spesifikasi rangkaian tertala secara terukur sebagai titik tolak perancangan. Cakupan: kasus studi yaitu rancangan rangkaian penala untuk melewatkan sinyal berpusat 455 kHz dengan lebar pita diminta sekitar 9 kHz dan penolakan sekurang-kurangnya 20 dB pada 470 kHz yaitu 15 kHz dari pusat dengan level sumber arus 1 mA dan beban yang akan dipasang resistansi 20 kiloohm, penafsiran setiap butir spesifikasi ke besaran rancangan yaitu f₀, BW, Q efektif minimum, dan Z yang dilihat beban, penetapan asumsi awal yaitu topologi tank paralel karena fungsi penerusan selektif dengan sumber arus sesuai kriteria Bab 11 subbab C, penandaan butir yang belum pasti sebagai perlu verifikasi terhadap kebutuhan pemakai, dan latihan merumuskan spesifikasi untuk dua kasus frekuensi berbeda. Kedalaman: dua latihan perumusan spesifikasi empat besaran. Notasi: f₀ dan BW serta jarak pengganggu kilohertz; penolakan dB; Q efektif tanpa satuan; resistansi beban kiloohm. Asumsi dan batas: angka 455 kHz dipilih sebagai frekuensi contoh pedagogis dan bukan klaim alokasi atau standar yang berlaku; pemenuhan regulasi frekuensi perlu verifikasi setempat. Kesalahan umum: menulis spesifikasi hanya f₀ tanpa BW dan penolakan sehingga rancangan tak terverifikasi. Keterkaitan: memakai kriteria Bab 7 subbab D dan Bab 11 subbab C; perhitungannya subbab B sampai D; dokumentasinya subbab F.

</details>

<details>
<summary>B. Memilih Topologi Seri atau Paralel beserta Alasannya</summary>

**Brief:** Tujuan: pembaca dapat memutuskan topologi resonansi dari spesifikasi dengan alasan yang dapat diaudit. Cakupan: penilaian kandidat seri yaitu cocok bila sumber tegangan dan dibutuhkan arus maksimum pada f₀ namun tegangan elemen Q kali sumber menuntut peringkat isolasi sesuai Bab 4, penilaian kandidat paralel yaitu cocok untuk sumber arus dan beban resistansi tinggi karena Z maksimum mengembangkan tegangan selektif pada simpul sesuai Bab 8 subbab B dan Bab 12 subbab D, keputusan kasus yaitu tank paralel karena sumber arus 1 mA dan beban 20 kiloohm sehingga tegangan simpul selektif langsung terpakai beban, pencatatan konsekuensi pilihan yaitu pembebanan akan menurunkan Q sesuai Bab 9 subbab D sehingga Q rancangan wajib dihitung dengan beban terpasang, dan latihan memilih topologi untuk tiga spesifikasi berbeda. Kedalaman: tiga latihan keputusan topologi dengan alasan dua kalimat. Notasi: kandidat dinamai seri dan tank paralel konsisten; kriteria dinyatakan pasangan jenis sumber dan besaran keluaran; Q rancangan dibedakan dari Q komponen. Asumsi dan batas: keputusan untuk satu tahap tertala tunggal; kebutuhan kemiringan penolakan lebih curam mengarah ke bertingkat yang menjadi Buku 8 Bab 12. Kesalahan umum: memilih topologi dari kebiasaan bukan dari jenis sumber dan besaran yang dibutuhkan beban. Keterkaitan: memakai Bab 11 subbab C; angka keputusannya menjadi subbab C; beban dan Q efektif Bab 9 subbab D.

</details>

<details>
<summary>C. Menghitung Nilai L, C, dan R yang Memenuhi Spesifikasi dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menghitung komponen tank yang memenuhi spesifikasi termasuk memperhitungkan beban dan rugi. Cakupan: langkah pertama menetapkan Q efektif dari BW yaitu Q = f₀/BW = 455/9 sekitar 50,6; langkah kedua menghitung R paralel total yang diperlukan dari hubungan BW dengan komponen yaitu R_total = Q × ω₀L sehingga perlu satu persamaan tambahan yaitu pilihan L; langkah ketiga memilih L = 1 mH sebagai nilai praktis lalu menghitung C = 1/(4π²f₀²L) sekitar 121,5 pF; langkah keempat menghitung ω₀L sekitar 2859 ohm sehingga R_total perlu sekitar 144,7 kiloohm; langkah kelima karena beban 20 kiloohm jauh lebih kecil dari kebutuhan, diputuskan R_total tidak tercapai dengan pembebanan langsung sehingga spesifikasi BW 9 kHz menuntut penyangga atau beban yang lebih tinggi dan dicatat sebagai temuan rancangan; langkah keenam menghitung DCR kumparan maksimum yang masih diizinkan agar Q kumparan tidak merosot; dan latihan mengulang perhitungan untuk L pilihan berbeda. Kedalaman: satu kasus enam langkah dengan temuan ketidaklayakan dan satu latihan. Notasi: L milihenry, C pikofarad, R kiloohm, ω₀L ohm, Q tanpa satuan; tiap langkah menyebut rumus sumbernya. Asumsi dan batas: temuan bahwa beban 20 kiloohm membatasi Q efektif pada sekitar 7 sehingga BW melebar menjadi sekitar 65 kHz adalah bagian sah dari hasil perancangan dan diteruskan ke subbab D; penyangga aktif sebagai solusi dirujuk ke berkas Elektronika Analog. Kesalahan umum: memaksakan Q = 50 di atas kertas dengan mengabaikan bahwa R paralel total didominasi beban nyata. Keterkaitan: memakai rumus Bab 2, Bab 6 subbab C, dan Bab 9 subbab B dan D; temuan diverifikasi subbab D; pilihan L dan C baku diperiksa subbab E.

</details>

<details>
<summary>D. Memverifikasi Q, Lebar Pita, dan Tegangan Lebih Hasil Rancangan</summary>

**Brief:** Tujuan: pembaca dapat menjalankan verifikasi terstruktur atas rancangan termasuk mengakui hasil yang tidak memenuhi spesifikasi. Cakupan: verifikasi Q efektif dengan beban terpasang yaitu R_total = gabungan 20 kiloohm beban dan rugi kumparan terkonversi sekitar 2 kiloohm dari DCR 1,4 ohm melalui pola Bab 10 subbab C sehingga R_total sekitar 1,8 kiloohm dan Q efektif = 1800/2859 sekitar 0,63 yang ternyata sangat rendah, perhitungan BW nyata = f₀/Q sekitar 722 kHz yang jauh melampaui 9 kHz sehingga rancangan GAGAL memenuhi spesifikasi dalam konfigurasi ini, verifikasi tegangan simpul maksimum yaitu 1 mA × 1,8 kiloohm = 1,8 volt yang aman, perumusan tiga jalur perbaikan yaitu naikkan L untuk memperbesar ω₀L, naikkan resistansi beban melalui penyangga, atau terima BW lebar dengan merevisi spesifikasi, dan latihan memverifikasi satu rancangan alternatif dengan L = 10 mH. Kedalaman: satu verifikasi penuh dengan putusan gagal beralasan dan satu latihan alternatif. Notasi: R hasil konversi ohm; Q efektif dua desimal; BW kilohertz; tegangan simpul volt; putusan dinyatakan GAGAL atau LULUS eksplisit. Asumsi dan batas: putusan gagal adalah hasil yang sah dan wajib terdokumentasi bukan disembunyikan; verifikasi pengukuran pada prototipe menjadi Buku 12 Bab 5 dan Bab 11. Kesalahan umum: melaporkan rancangan lulus padahal Q efektif dengan beban hanya 0,63 karena verifikasi memakai Q tanpa beban. Keterkaitan: memakai Bab 9 subbab D, Bab 10 subbab C, dan Bab 6; jalur perbaikan menjadi subbab E dan F; pola verifikasi jujur mengikuti Buku 12 Bab 12.

</details>

<details>
<summary>E. Analisis Sensitivitas Rancangan terhadap Toleransi Komponen</summary>

**Brief:** Tujuan: pembaca dapat menilai kepekaan f₀ dan Q terhadap toleransi komponen dan memilih kelas toleransi yang memadai. Cakupan: penurunan kepekaan bahwa geseran relatif f₀ akibat geseran L dan C adalah setengah geseran relatifnya masing-masing karena f₀ ∝ 1/√(LC), contoh angka toleransi 10 persen pada C menggeser f₀ sekitar 5 persen yaitu 22,8 kHz pada 455 kHz yang dibandingkan dengan BW diminta 9 kHz sehingga jelas melampaui dan menuntut toleransi ketat atau trimmer, sensitivitas Q terhadap DCR yaitu Q kumparan berbanding terbalik R_s sehingga variasi DCR 20 persen antar produksi menggeser Q efektif sesuai rumus Bab 9, strategi praktis yaitu komponen seleksi kelas 2 persen sampai 5 persen untuk C penala, kapasitor trimmer paralel kecil untuk penyetelan akhir, dan kumparan dengan DCR terukur bukan terkira, dan latihan menghitung geseran f₀ untuk empat kombinasi toleransi. Kedalaman: empat latihan sensitivitas dengan satu strategi kelas toleransi. Notasi: geseran dinyatakan persen dan kilohertz; toleransi persen; hubungan akar dinyatakan f₀ ∝ 1/√(LC); trimmer didefinisikan kapasitor variabel kecil penyetelan halus. Asumsi dan batas: analisis sensitivitas orde pertama di sekitar titik rancangan; variasi besar dianalisis ulang penuh dari rumus bukan dari kepekaan linear. Kesalahan umum: memilih toleransi komponen dari harga termurah lalu menyalahkan rangkaian saat f₀ melenceng dua kali BW. Keterkaitan: memakai Bab 2 subbab C, Bab 5 subbab E, dan Bab 10; kepekaan menjadi bahan keputusan akhir subbab F; pengukuran f₀ prototipe menjadi Buku 12 Bab 5.

</details>

<details>
<summary>F. Menyusun Ringkasan Rancangan dan Batas Keberlakuannya</summary>

**Brief:** Tujuan: pembaca dapat mendokumentasikan hasil perancangan termasuk kegagalan, asumsi, dan batas keberlakuan secara tertelusur. Cakupan: butir wajib ringkasan yaitu spesifikasi awal dari subbab A, keputusan topologi dan alasannya dari subbab B, nilai komponen terpilih beserta nilai bakunya, hasil verifikasi termasuk putusan GAGAL pada konfigurasi langsung dari subbab D, jalur perbaikan yang dipilih yaitu menaikkan L ke 10 mH dan memakai penyangga dengan Q efektif hasil hitung ulang, analisis sensitivitas dan kelas toleransi terpilih dari subbab E, daftar asumsi beserta status perlu verifikasinya termasuk klaim frekuensi contoh bukan alokasi resmi, dan batas keberlakuan yaitu berlaku untuk sumber arus 1 mA dan beban melalui penyangga serta tidak berlaku bila beban langsung dipasang; latihan menyusun ringkasan tujuh butir untuk rancangan alternatif L = 10 mH. Kedalaman: satu latihan ringkasan tujuh butir dengan putusan akhir. Notasi: butir ringkasan dinyatakan senarai bernomor; angka merujuk hasil subbab terdahulu; status asumsi ditandai perlu verifikasi eksplisit. Asumsi dan batas: dokumentasi mengikuti pola laporan Buku 6 Bab 14 subbab D dan pengukuran konfirmasi Buku 12 Bab 12; tanpa pengukuran prototipe ringkasan berstatus rancangan belum terverifikasi lapangan. Kesalahan umum: menulis ringkasan yang hanya memuat hasil sukses sehingga jejak keputusan dan asumsi hilang. Keterkaitan: merangkum subbab A sampai E bab ini; pola dokumentasi dari Buku 6 Bab 14; pengukuran konfirmasi Buku 12; buku ini ditutup simpulan setelah subbab ini.

</details>

</details>

**Simpulan buku:** Resonansi adalah kondisi reaktansi total nol yang pada rangkaian seri menampilkan impedansi minimum dengan arus maksimum dan tegangan elemen Q kali sumber, sedangkan pada rangkaian paralel menampilkan admitansi minimum dengan tegangan simpul maksimum dan arus cabang beredar Q kali arus sumber. Frekuensi resonansi ideal kedua struktur sama yaitu f₀ = 1/(2π√(LC)) dan dapat dimasuki dari arah frekuensi, induktansi, atau kapasitansi. Faktor kualitas Q menghubungkan energi, tegangan lebih, dan lebar pita melalui BW = f₀/Q sehingga menentukan selektivitas beserta seluruh pertukarannya dengan lebar sinyal. Rugi kumparan menggeser frekuensi resonansi paralel dan membatasi impedansi maksimumnya melalui konversi R_p ≈ R_s(1 + Q_k²), dan seluruh pendekatan Q tinggi memiliki batas keberlakuan yang wajib dinyatakan. Pada sisi terapan, rangkaian tertala bekerja sebagai penala dan beban selektif dalam pagar cakupan yang tegas, sedangkan pada sistem tenaga resonansi muncul sebagai bahaya ketika induktansi jaringan berpasangan dengan bank kapasitor dan harmonisa beban menemukannya, yang mitigasinya melalui penempatan h_r, reaktor detuned, pembagian langkah, dan survei harmonisa. Studi kasus perancangan menunjukkan alur lengkap dari spesifikasi sampai dokumentasi termasuk putusan gagal yang terverifikasi. Buku 8 akan membakukan seluruh perilaku bergantung frekuensi ini ke dalam bahasa fungsi alih dan diagram Bode.

</details>
<details>
<summary><strong>Buku 8: Respons Frekuensi, Fungsi Alih, dan Filter Pasif</strong></summary>

**Fokus:** Respons frekuensi rangkaian pasif melalui fungsi alih H(jω): magnitudo dan fasa, desibel, frekuensi cut-off, diagram Bode asimtotik dan terkoreksi, empat jenis filter pasif lolos bawah, lolos atas, lolos pita, dan tolak pita, orde dan roll-off kaskade, filter tangga, impedansi masukan-keluaran, efek pembebanan, serta aplikasi penyaringan riak dan kopling sinyal.

**Posisi dalam seri:** Buku kedelapan dari dua belas; membakukan perilaku bergantung frekuensi yang telah ditemui di Buku 3 dan resonansi Buku 7 ke dalam bahasa fungsi alih dan diagram Bode, serta menjadi dasar analisis penyaringan harmonisa Buku 11.

**Prasyarat:** Buku 3 seluruhnya khususnya impedansi Bab 3 dan Bab 4, pembagi tegangan fasorial Bab 10, admitansi Bab 6, dan gabungan impedansi Bab 7 sampai Bab 9; Buku 7 seluruhnya khususnya resonansi Bab 2 dan Bab 8, faktor kualitas Bab 5 dan Bab 9, serta lebar pita Bab 6; Buku 2 untuk aljabar kompleks; Buku 4 untuk reduksi jaringan dua terminal.

**Jalur inti dan pengayaan:** Bab 1 sampai Bab 7 jalur inti bahasa respons frekuensi dan Bode; Bab 8 sampai Bab 11 empat filter pasif dasar; Bab 12 dan Bab 13 orde, kaskade, dan tangga; Bab 14 pembebanan; Bab 15 studi kasus aplikasi.

**Capaian pembelajaran:** Pembaca mampu menyusun H(jω) rangkaian pasif dari topologinya, menghitung magnitudo dan fasa pada frekuensi berapa pun, menyatakan gain dalam desibel, menggambar dan memverifikasi diagram Bode, merancang filter lolos bawah, lolos atas, lolos pita, dan tolak pita untuk spesifikasi cut-off atau lebar pita, memperkirakan efek pembebanan dan kaskade, serta menerapkan filter pasif untuk penyaringan riak dan kopling sinyal.

**Batas cakupan:** HANYA filter pasif RLC; filter aktif, op-amp, dan filter orde tinggi aktif milik berkas Elektronika Analog; konsep desibel dan Bode di buku ini untuk rangkaian pasif; aplikasi penolakan pita pada sistem tenaga dengan harmonisa milik Buku 11 Bab 12; perancangan penapis riak catu daya dibatasi sebagai filter pasif penyaring riak, bukan perancangan penyearah, pemilihan dioda, atau regulasi tegangan yang seluruhnya milik berkas Elektronika Daya.

<details>
<summary><strong>Bab 1: Konsep Respons Frekuensi Rangkaian AC</strong></summary>

**Fokus bab:** Membangun gagasan bahwa respons rangkaian berubah terhadap frekuensi dan cara mengamatinya.

**Capaian bab:** Pembaca mampu menjelaskan sebab perubahan respons, mendefinisikan respons frekuensi, dan menggambarkan pengukurannya titik demi titik.

**Batas bab:** Konsep dan pengamatan; bahasa formal fungsi alih milik Bab 2 dan pengukuran rinci milik Buku 12.

<details>
<summary>A. Mengapa Perilaku Rangkaian Berubah terhadap Frekuensi Sumber</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan akar fisis mengapa rangkaian yang sama berperilaku berbeda pada frekuensi berbeda. Cakupan: sebab dasar yaitu reaktansi L dan C bergantung frekuensi sehingga impedansi total rangkaian berubah; akibat pada pembagi tegangan bahwa pembagian keluaran bergeser mengikuti perubahan reaktansi; contoh kontras kapasitor yang tampak terbuka pada frekuensi rendah dan hampir hubung singkat pada frekuensi tinggi; contoh kontras induktor yang berkebalikan; pernyataan bahwa rangkaian murni resistif tidak berubah terhadap frekuensi sebagai pembanding; dan latihan memprediksi arah perubahan arus untuk empat rangkaian pada frekuensi naik. Kedalaman: empat latihan prediksi arah dengan alasan satu kalimat. Notasi: frekuensi dalam hertz; reaktansi ohm dinyatakan arah perubahannya terhadap frekuensi; istilah bergantung frekuensi didefinisikan pada kemunculan pertama. Asumsi dan batas: komponen dianggap ideal dan nilainya tetap terhadap frekuensi; penyimpangan komponen nyata menjadi Buku 3 Bab 14 subbab C. Kesalahan umum: mengira perubahan respons berasal dari sumber padahal sumber hanya diubah frekuensinya dan amplitudonya tetap. Keterkaitan: memakai Buku 3 Bab 3 dan Bab 4; kuantifikasi reaktansi subbab B dan definisi formalnya subbab D.

</details>

<details>
<summary>B. Reaktansi L dan C sebagai Fungsi Frekuensi (menyambung Buku 3 Bab 3-4)</summary>

**Brief:** Tujuan: pembaca dapat menyatakan dan membaca kedua reaktansi sebagai fungsi frekuensi. Cakupan: pernyataan ulang X_L = ωL yang naik linear terhadap frekuensi dari Buku 3 Bab 3; pernyataan ulang X_C = 1/(ωC) yang turun hiperbolik dari Buku 3 Bab 4; titik temu keduanya pada ω₀ = 1/√(LC) yang menyambung Buku 7 Bab 2; contoh menghitung kedua reaktansi untuk L = 10 mH dan C = 1 µF pada 50 Hz, 5 kHz, dan 500 kHz sebagai tiga titik rentang lebar; gambaran bahwa seluruh analisis buku ini berdiri di atas dua kurva ini; dan latihan menghitung dan membandingkan X_L terhadap X_C pada empat frekuensi. Kedalaman: empat latihan perbandingan dengan satu contoh tiga titik lengkap. Notasi: ω rad/s dan f hertz dinyatakan bergantian dengan faktor 2π eksplisit; X ohm; pangkat sepuluh untuk rentang frekuensi lebar. Asumsi dan batas: rumus untuk komponen ideal linier; induktor dengan inti feromagnetik dapat berubah L-nya terhadap arus yang menjadi catatan Buku 7 Bab 13 subbab B. Kesalahan umum: membandingkan X_L dan X_C pada satu frekuensi lalu menyimpulkan mana yang selalu dominan padahal perbandingannya bersilang di ω₀. Keterkaitan: menyambung Buku 3 Bab 3 dan Bab 4 serta Buku 7 Bab 2; pemakaiannya dalam fungsi alih menjadi Bab 2 subbab C.

</details>

<details>
<summary>C. Contoh Nyata Perubahan Respons: Kopling Audio dan Riak Catu Daya</summary>

**Brief:** Tujuan: pembaca dapat mengenali dua contoh sehari-hari rangkaian yang berperannya justru karena respons frekuensinya. Cakupan: contoh pertama kopling audio yaitu kapasitor seri yang meneruskan sinyal suara tetapi memblokir komponen searah sehingga tingkat penguat tidak saling mengganggu biasnya; contoh kedua riak catu daya yaitu sisa gelombang frekuensi tinggi pada keluaran penyearah yang ditekan oleh kapasitor paralel ke bumi sehingga beban menerima tegangan hampir searah; penjelasan bahwa kedua contoh adalah filter lolos atas dan lolos bawah yang dianalisis penuh di Bab 9 dan Bab 8; pernyataan pagar bahwa perancangan penyearah dan regulasinya milik berkas Elektronika Daya dan buku ini hanya melihat sisi penyaringannya; dan latihan mengidentifikasi jenis penyaringan pada empat situasi. Kedalaman: empat latihan identifikasi dengan penjelasan dua contoh satu paragraf masing-masing. Notasi: istilah riak didefinisikan sebagai komponen bolak-balik sisa pada tegangan yang dimaksudkan searah; frekuensi riak dinyatakan kelipatan frekuensi jaringan tanpa rincian penyearah. Asumsi dan batas: gambaran kualitatif; angka perancangan kedua aplikasi menjadi Bab 15 subbab A dan B. Kesalahan umum: menganggap kapasitor kopling bocor arus searah besar padahal arus searah tunaknya nol setelah kapasitor termuati. Keterkaitan: menjadi motivator Bab 8 dan Bab 9; aplikasi lengkapnya Bab 15; pagar penyearah menuju berkas Elektronika Daya.

</details>

<details>
<summary>D. Definisi Respons Frekuensi sebagai Fungsi Magnitudo dan Fasa</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan respons frekuensi secara lengkap sebagai dua fungsi terpisah. Cakupan: definisi respons frekuensi sebagai gambaran keluaran rangkaian terhadap masukan sinusoidal pada setiap frekuensi; pernyataan bahwa gambaran lengkap memerlukan dua fungsi yaitu magnitudo sebagai rasio amplitudo keluaran-masukan dan fasa sebagai selisih sudut keduanya; alasan keduanya wajib karena rasio fasor memang besaran kompleks bermagnitudo dan bersudut sesuai Buku 2; contoh menyatakan respons satu rangkaian pada tiga frekuensi sebagai pasangan magnitudo dan sudut; pengenalan istilah respons magnitudo dan respons fasa yang dipakai konsisten seluruh buku; dan latihan menuliskan pasangan respons dari empat data fasor. Kedalaman: empat latihan pasangan magnitudo-fasa dari fasor keluaran dan masukan. Notasi: magnitudo tanpa satuan sebagai rasio; fasa derajat atau radian dinyatakan konsisten; pasangan ditulis sebagai rasio dan sudut merujuk bentuk polar Buku 2. Asumsi dan batas: definisi untuk masukan sinusoidal tunak; respons terhadap gelombang tak sinusoidal memerlukan dekomposisi yang menjadi Buku 11 Bab 2. Kesalahan umum: melaporkan respons hanya magnitudo sehingga informasi pergeseran fasa hilang. Keterkaitan: memakai bentuk polar Buku 2; perumusan fungsionalnya menjadi H(jω) Bab 2 subbab A dan perhitungan keduanya Bab 3.

</details>

<details>
<summary>E. Cara Mengukur Respons Frekuensi Titik demi Titik di Laboratorium</summary>

**Brief:** Tujuan: pembaca dapat menggambarkan prosedur pengukuran respons frekuensi titik demi titik. Cakupan: susunan dasar yaitu pembangkit sinyal beramplitudo tetap yang dimasukkan ke rangkaian dengan keluaran dibaca osiloskop atau milivoltmeter; prosedur sapuan yaitu tetapkan amplitudo masukan, ubah frekuensi langkah demi langkah, catat rasio keluaran-masukan dan selisih fasa tiap titik; pemilihan langkah frekuensi yang rapat di sekitar dugaan cut-off dan renggang di luarnya; catatan praktis bahwa amplitudo masukan wajib dipantau karena keluaran pembangkit sendiri dapat berubah terhadap frekuensi; rujukan alat, kalibrasi, dan prosedur rinci ke Buku 12; dan latihan menyusun rencana sapuan sepuluh titik untuk dugaan cut-off 1 kHz. Kedalaman: satu latihan rencana sapuan dengan alasan kerapatan titik. Notasi: frekuensi titik dalam hertz; rasio keluaran-masukan tanpa satuan; selisih fasa derajat; langkah sapuan dinyatakan rasio antar titik. Asumsi dan batas: pengukuran sinusoidal tunak pada amplitudo kecil agar komponen tetap linier; aspek keselamatan praktikum mengikuti berkas Keselamatan Kerja Kelistrikan. Kesalahan umum: tidak memantau amplitudo masukan selama sapuan sehingga rasio yang dihitung tercemar perubahan sumber. Keterkaitan: memakai definisi subbab D; pembanding hasil ukur dengan hitungan menjadi Bab 7 subbab E; prosedur alat rinci menjadi Buku 12 Bab 5.

</details>

</details>

<details>
<summary><strong>Bab 2: Fungsi Alih H(jω) dan Makna Fisisnya</strong></summary>

**Fokus bab:** Merumuskan fungsi alih sebagai rasio fasor dan menyusunnya dari topologi rangkaian pasif.

**Capaian bab:** Pembaca mampu mendefinisikan H(jω), memilih besaran keluaran, menyusunnya dari pembagi tegangan, dan mengenal bentuk umum rasio polinom.

**Batas bab:** Fungsi alih rangkaian pasif linier; sistem berumpan balik dan aktif milik berkas Elektronika Analog; transien bukan topik fungsi alih tunak ini.

<details>
<summary>A. Definisi Fungsi Alih sebagai Rasio Fasor Keluaran terhadap Masukan</summary>

**Brief:** Tujuan: pembaca dapat mendefinisikan fungsi alih dan memahami cakupan maknanya. Cakupan: definisi H(jω) = V_keluaran/V_masukan sebagai rasio fasor pada frekuensi yang sama; penjelasan bahwa H bukan rasio amplitudo saja melainkan fasor lengkap sehingga memuat magnitudo dan fasa sekaligus; penegasan bahwa definisi berlaku dalam kondisi tunak sinusoidal dan rangkaian linier; contoh menghitung H pada satu frekuensi dari data fasor keluaran 3 ∠ −45° volt dan masukan 10 ∠ 0° volt yaitu 0,3 ∠ −45°; perkenalan notasi jω sebagai penanda ketergantungan frekuensi; dan latihan menghitung H dari empat pasangan fasor. Kedalaman: empat latihan rasio fasor dengan hasil polar. Notasi: H(jω) tanpa satuan untuk rasio tegangan; j unit imajiner sesuai Buku 2; bentuk polar hasil dipertahankan agar fasa terlihat. Asumsi dan batas: linier dan tunak; pada rangkaian dengan sumber terkendali atau umpan balik definisi tetap sama tetapi penyusunannya mengikuti analisis Buku 4. Kesalahan umum: membagi hanya amplitudo lalu melaporkan H tanpa sudut. Keterkaitan: memakai aljabar fasor Buku 2; respons magnitudo dan fasa yang diwadahi definisi subbab Bab 1 D diuraikan Bab 3.

</details>

<details>
<summary>B. Memilih Besaran Keluaran: Tegangan, Arus, atau Impedansi</summary>

**Brief:** Tujuan: pembaca dapat menyadari bahwa H bergantung pilihan besaran dan titik keluaran sehingga wajib dinyatakan. Cakupan: pernyataan bahwa satu rangkaian memiliki banyak fungsi alih tergantung simpul keluaran yang dipilih; tiga jenis besaran keluaran yaitu tegangan simpul, arus cabang, dan untuk kasus tertentu impedansi yang dilihat terminal; contoh rangkaian RC seri yang memberi tiga H berbeda yaitu tegangan kapasitor, tegangan resistor, dan arus rangkaian terhadap tegangan sumber; penegasan kebiasaan menuliskan definisi keluaran setiap kali H disebut agar taksa hilang; dan latihan menuliskan tiga H berbeda untuk satu rangkaian RL seri. Kedalaman: satu latihan tiga fungsi alih untuk satu rangkaian. Notasi: H diberi indeks atau keterangan keluarannya seperti H_VC untuk tegangan kapasitor yang didefinisikan pada kemunculan pertama; fasor arus dan tegangan dibedakan tegas. Asumsi dan batas: seluruh pilihan sah selama dinyatakan; perbandingan antar pilihan hanya bermakna pada masukan yang sama. Kesalahan umum: membandingkan angka dua H dari keluaran berbeda lalu menyimpulkan rangkaian salah hitung. Keterkaitan: memakai Bab 1 subbab D; penyusunan H per pilihan menjadi subbab C dan contoh Bab 2 subbab E.

</details>

<details>
<summary>C. Menyusun H(jω) dari Pembagi Tegangan Fasorial (menyambung Buku 3 Bab 10)</summary>

**Brief:** Tujuan: pembaca dapat menyusun H(jω) langsung dari aturan pembagi tegangan fasorial. Cakupan: pola umum bahwa untuk keluaran pada impedansi Z₂ dari seri Z₁ dan Z₂ berlaku H = Z₂/(Z₁ + Z₂) sebagai lanjutan langsung Buku 3 Bab 10; penerapan pada RC dengan keluaran kapasitor yaitu H = (1/(jωC))/(R + 1/(jωC)); penyederhanaan aljabar menjadi H = 1/(1 + jωRC) sebagai bentuk yang dipakai seluruh buku; penerapan pada RL dengan keluaran resistor yaitu H = R/(R + jωL); penegasan bahwa seluruh filter orde satu Bab 8 dan Bab 9 lahir dari dua pola ini; dan latihan menyusun H untuk tiga kombinasi keluaran berbeda. Kedalaman: tiga latihan penyusunan dengan penyederhanaan aljabar penuh. Notasi: Z ohm kompleks; hasil H dinyatakan sebagai fungsi jω yang diringkas; konstanta RC dan L/R diberi nama waktu tunda dan ditunda pemakaiannya ke Bab 5. Asumsi dan batas: pola pembagi untuk dua impedansi terseri; rangkaian lebih rumit direduksi dahulu dengan alat Buku 3 Bab 9 atau Buku 4. Kesalahan umum: menulis H = Z₂/Z₁ karena tertukar dengan perbandingan tegangan-arus. Keterkaitan: menyambung Buku 3 Bab 10; bentuk hasilnya diolah Bab 3 dan contoh lengkap subbab E.

</details>

<details>
<summary>D. Bentuk Umum Fungsi Alih sebagai Rasio Polinom dalam jω</summary>

**Brief:** Tujuan: pembaca dapat mengenali struktur umum H sebagai rasio polinom dan menyebut unsur-unsurnya. Cakupan: pernyataan bentuk umum H(jω) = N(jω)/D(jω) dengan N dan D polinom dalam jω; pengenalan nama unsur yaitu nol sebagai akar pembilang dan kutub sebagai akar penyebut yang keduanya boleh disebut sebagai konsep pengenal tanpa teknik pencarian akar karena analisis kutub-nol penuh berada di luar cakupan pasif dasar; hubungan jumlah elemen penyimpan energi independen dengan orde polinom penyebut sebagai pratinjau Bab 12 subbab A; contoh menyatakan H = 1/(1 + jωRC) sebagai orde satu tanpa nol dan H rangkaian RLC seri Bab 10 sebagai orde dua; dan latihan menyatakan orde dan keberadaan nol untuk tiga fungsi alih. Kedalaman: tiga latihan klasifikasi orde dan nol. Notasi: N dan D polinom; orde dinyatakan bilangan bulat = pangkat tertinggi jω penyebut; nol dan kutub didefinisikan satu kalimat pada kemunculan pertama. Asumsi dan batas: pengenalan konsep saja; perancangan memakai kutub-nol secara grafis dan filter aktif orde tinggi milik berkas Elektronika Analog sesuai batas buku. Kesalahan umum: menyebut orde dari jumlah komponen padahal yang menentukan elemen penyimpan energi independen. Keterkaitan: memakai subbab C; orde dan roll-off menjadi Bab 12; contoh orde dua menjadi Bab 10 subbab C.

</details>

<details>
<summary>E. Contoh Menyusun H(jω) Rangkaian RC dan RL Sederhana</summary>

**Brief:** Tujuan: pembaca dapat menjalankan penyusunan H(jω) lengkap dua rangkaian dasar sebagai pola kerja. Cakupan: kasus RC seri R = 1 kiloohm dan C = 100 nF dengan keluaran kapasitor yang disusun menjadi H = 1/(1 + jωRC) dengan RC = 10⁻⁴ s; evaluasi H pada 50 Hz yaitu hampir 1 ∠ 0°; pada 1592 Hz yaitu 0,707 ∠ −45° yang dikenali sebagai titik cut-off Bab 5; dan pada 100 kHz yaitu sekitar 0,016 ∠ −89°; kasus RL seri R = 100 ohm dan L = 10 mH dengan keluaran resistor H = R/(R + jωL) dengan L/R = 10⁻⁴ s dan cut-off pada frekuensi yang sama 1592 Hz; pengamatan bahwa kedua rangkaian berbagi konstanta waktu sama namun berperilaku berlawanan terhadap frekuensi; dan latihan menyusun dan mengevaluasi H untuk dua rangkaian lain. Kedalaman: dua latihan penyusunan dengan evaluasi tiga frekuensi. Notasi: RC dan L/R sekon; frekuensi evaluasi hertz; H hasil polar tiga angka berarti; titik 0,707 ditandai sebagai pratinjau Bab 5. Asumsi dan batas: komponen ideal; evaluasi hanya tiga titik sebagai contoh dan bukan kurva penuh yang menjadi Bab 6 dan Bab 7. Kesalahan umum: mengevaluasi H dengan memasukkan f tanpa mengalikan 2π ke ω. Keterkaitan: memakai subbab C dan D; angka 1592 Hz dan 0,707 menjadi bahan Bab 5 subbab C dan kurva Bode Bab 6 subbab E.

</details>

</details>

<details>
<summary><strong>Bab 3: Magnitudo dan Fasa Fungsi Alih</strong></summary>

**Fokus bab:** Menghitung dan menafsirkan dua wajah fungsi alih yaitu magnitudo dan fasa.

**Capaian bab:** Pembaca mampu menghitung |H| dan sudut H dari bentuk kartesius serta menafsirkan keduanya sebagai penguatan dan pergeseran waktu.

**Batas bab:** Perhitungan tunak sinusoidal; interpretasi fasa pada gelombang kompleks menjadi Buku 11.

<details>
<summary>A. Menghitung |H(jω)| dari Bentuk Kartesius Fungsi Alih</summary>

**Brief:** Tujuan: pembaca dapat menghitung magnitudo fungsi alih dengan dua jalur yang konsisten. Cakupan: jalur pertama untuk H = N/D memakai |H| = |N|/|D| dengan |D| = √(bagian real kuadrat ditambah bagian imajiner kuadrat) sesuai Buku 2; penerapan pada H = 1/(1 + jωRC) yang memberi |H| = 1/√(1 + (ωRC)²); jalur kedua evaluasi numerik langsung pada frekuensi tertentu; contoh menghitung |H| rangkaian RC Bab 2 subbab E pada 1592 Hz yaitu 1/√2 sekitar 0,707; pemeriksaan kewajaran bahwa |H| filter pasif tanpa sumber terkendali tidak pernah melampaui 1 untuk rasio tegangan pembagi; dan latihan menghitung |H| empat frekuensi untuk rangkaian yang sama. Kedalaman: empat latihan dengan satu pemeriksaan kewajaran. Notasi: |H| tanpa satuan; ωRC tanpa satuan sebagai frekuensi ternormalisasi yang disebut sekali; akar kuadrat ditulis √ polos. Asumsi dan batas: kewajaran |H| ≤ 1 khusus pembagi pasif; rangkaian resonan seri dapat memberi tegangan elemen Q kali sumber sesuai Buku 7 Bab 4 yang bukan pelanggaran karena itu tegangan elemen bukan rasio pembagi ke keluaran yang sama. Kesalahan umum: mengabaikan kuadrat pada suku ωRC sehingga magnitudo salah pada frekuensi jauh dari cut-off. Keterkaitan: memakai modulus Buku 2 dan H dari Bab 2 subbab C; sudut pasangannya subbab B dan tafsirannya subbab C.

</details>

<details>
<summary>B. Menghitung Sudut H(jω) melalui Arcus Tangens Komponennya</summary>

**Brief:** Tujuan: pembaca dapat menghitung fasa fungsi alih dan menjaga kuadrannya benar. Cakupan: aturan bahwa sudut rasio adalah sudut pembilang dikurangi sudut penyebut; penerapan pada H = 1/(1 + jωRC) yang memberi sudut H = −arctan(ωRC); contoh menghitung sudut pada tiga frekuensi yaitu hampir 0°, −45° di cut-off, dan mendekati −90° jauh di atasnya; penegasan pemakaian arcus tangens dengan perhatian kuadran sesuai Buku 2 subbab konversi polar; latihan menghitung sudut H untuk empat frekuensi termasuk satu kasus H RL keluaran resistor yang sudutnya juga negatif; dan catatan bahwa fasa H negatif berarti keluaran tertinggal masukan. Kedalaman: empat latihan sudut dengan satu catatan arah tafsir. Notasi: sudut derajat; arctan dinyatakan sebagai arcus tangens pada kemunculan pertama; tanda negatif fasa didefinisikan sebagai keluaran tertinggal. Asumsi dan batas: perhitungan pada sinusoidal tunak; pergeseran fasa dekat cut-off filter mengubah bentuk gelombang majemuk yang menjadi perhatian Buku 11 Bab 3. Kesalahan umum: menghitung arctan dari komponen tanpa tanda sehingga sudut melompat kuadran. Keterkaitan: memakai Buku 2 konversi kartesius-polar; magnitudo pasangannya subbab A; fasa sebagai waktu tunda subbab D.

</details>

<details>
<summary>C. Interpretasi Magnitudo sebagai Penguatan atau Pelemahan</summary>

**Brief:** Tujuan: pembaca dapat menafsirkan angka |H| ke dalam bahasa penguatan dan pelemahan yang benar untuk rangkaian pasif. Cakupan: tafsiran |H| &gt; 1 sebagai penguatan amplitudo dan |H| &lt; 1 sebagai pelemahan atau atenuasi yang didefinisikan pada kemunculan pertama; pernyataan bahwa filter pasif pembagi hanya dapat melemahkan yaitu |H| ≤ 1 sehingga istilah penguatan pada pasif berarti penguatan relatif terhadap frekuensi lain; contoh menafsirkan |H| = 0,707 di cut-off sebagai pelemahan 3 dB yang bahasanya Bab 4; kontras dengan rangkaian resonan seri yang tegangan elemennya dapat Q kali sumber sesuai Buku 7 Bab 4 sebagai penguatan internal bukan pelanggaran kekekalan energi karena dayanya tetap dari sumber; dan latihan menafsirkan lima nilai |H|. Kedalaman: lima latihan tafsiran dengan satu pembahasan kontras resonansi. Notasi: atenuasi dinyatakan rasio dan pratinjau dB; |H| tiga desimal; penguatan relatif dinyatakan terhadap nilai maksimum kurva. Asumsi dan batas: tafsiran untuk amplitudo sinusoidal tunggal; efek pada bentuk gelombang majemuk menjadi Buku 11. Kesalahan umum: menyebut filter pasif memperkuat sinyal karena melihat tegangan elemen resonan besar. Keterkaitan: memakai subbab A; bahasa dB-nya Bab 4; kontras resonansi dari Buku 7 Bab 4 subbab B.

</details>

<details>
<summary>D. Interpretasi Fasa sebagai Pergeseran Waktu Keluaran</summary>

**Brief:** Tujuan: pembaca dapat menerjemahkan sudut H menjadi pergeseran waktu yang terukur. Cakupan: hubungan bahwa fasa φ derajat pada frekuensi f setara tunda waktu t = φ/(360 f) sekon; contoh menghitung tunda untuk φ = −45° pada 1592 Hz yaitu sekitar 78,5 µs; catatan bahwa tunda setara ini bergantung frekuensi sehingga filter pasif orde satu bukan penunda murni; pengenalan konsep bahwa ketidakseragaman tunda terhadap frekuensi mendistorsi gelombang majemuk yang analisisnya milik Buku 11 Bab 3; contoh membaca tunda pada dua frekuensi berbeda dari kurva fasa yang sama; dan latihan menghitung tunda setara empat pasangan fasa-frekuensi. Kedalaman: empat latihan konversi fasa ke waktu. Notasi: φ derajat; t mikrodetik atau milidetik sesuai orde; rumus t = φ/(360 f) dinyatakan eksplisit pada kemunculan pertama. Asumsi dan batas: tunda setara bermakna untuk satu komponen sinusoidal; untuk sinyal lebar pita wajib diperiksa variasi tunda terhadap frekuensi. Kesalahan umum: memakai tunda di satu frekuensi untuk seluruh spektrum sinyal. Keterkaitan: memakai subbab B; variasi fasa terhadap frekuensi menjadi kurva Bab 7; distorsi fasa gelombang majemuk Buku 11 Bab 3.

</details>

<details>
<summary>E. Contoh Perhitungan Magnitudo dan Fasa pada Tiga Frekuensi Berbeda</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan evaluasi lengkap H pada tiga wilayah frekuensi satu filter. Cakupan: kasus filter RC lolos bawah Bab 2 subbab E dengan cut-off 1592 Hz; evaluasi pada 159 Hz yaitu |H| sekitar 0,995 dan sudut sekitar −5,7° sebagai wilayah lolos; pada 1592 Hz yaitu 0,707 dan −45° sebagai titik cut-off; pada 15,92 kHz yaitu sekitar 0,0995 dan −84,3° sebagai wilayah redam; penyajian ketiga titik sebagai pasangan magnitudo-fasa dalam senarai; pengamatan pola bahwa magnitudo turun sepuluh kali tiap sepuluh kali frekuensi jauh di atas cut-off sebagai pratinjau roll-off Bab 12; dan latihan mengevaluasi tiga titik untuk filter RL pembanding. Kedalaman: satu latihan tiga titik pembanding dengan pengenalan pola penurunan. Notasi: rasio frekuensi terhadap cut-off dinyatakan 0,1×, 1×, dan 10×; |H| tiga angka berarti; sudut satu desimal; pola 10 kali disebut kualitatif sebelum Bab 12. Asumsi dan batas: tiga titik bukan kurva; penggambaran kurva penuh menjadi Bab 6 dan Bab 7. Kesalahan umum: menyimpulkan pola penurunan dari titik dekat cut-off padahal pola sepuluh kali baru berlaku jauh di atasnya. Keterkaitan: memakai subbab A sampai D; polanya dibakukan sebagai −20 dB per dekade Bab 12 subbab B; kurva lengkap Bab 6 subbab E.

</details>

</details>

<details>
<summary><strong>Bab 4: Desibel dan Gain Logaritmik</strong></summary>

**Fokus bab:** Bahasa desibel untuk gain: definisi, rumus tegangan, patokan −3 dB, dan kemudahan kaskade.

**Capaian bab:** Pembaca mampu mengonversi gain linier ke dB dan sebaliknya, memakai patokan −3 dB, dan menjumlahkan gain kaskade dalam dB.

**Batas bab:** dB untuk rangkaian pasif buku ini; level daya absolut dBm dan sejenisnya hanya disebut sebagai perluasan.

<details>
<summary>A. Definisi Decibel sebagai Skala Logaritmik Rasio Daya</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan asal-usul desibel dari rasio daya dan alasan pemakaiannya. Cakupan: definisi desibel sebagai sepersepuluh bel yaitu sepuluh kali logaritma basis sepuluh rasio dua daya; alasan historis dan praktis yaitu telinga menangkap rasio bukan selisih dan rentang gain sistem nyata mencakup banyak orde besaran; contoh tiga rasio daya yaitu 2, 10, dan 100 yang menjadi sekitar 3 dB, 10 dB, dan 20 dB; pengenalan bahwa dB selalu rasio sehingga tak bersatuan dan memerlukan rujukan yang jelas; perluasan level absolut seperti dBm yang dirujuk satu kalimat sebagai di luar cakupan buku; dan latihan mengonversi empat rasio daya ke dB. Kedalaman: empat latihan konversi daya dengan logaritma ditulis langkahnya. Notasi: dB didefinisikan eksplisit; log basis 10; rasio daya tanpa satuan; angka 3 dB untuk rasio 2 dinyatakan sebagai hampiran 3,01. Asumsi dan batas: definisi daya pada impedansi sama; kasus impedansi berbeda memakai rumus tegangan subbab B dengan syarat yang dinyatakan di sana. Kesalahan umum: menulis dB sebagai satuan absolut sehingga 20 dB dilaporkan tanpa menyebut rasio terhadap apa. Keterkaitan: memakai logaritma Buku 2; rumus tegangannya subbab B; patokan cut-off subbab C.

</details>

<details>
<summary>B. Rumus Gain Tegangan dalam dB: 20 log |H|</summary>

**Brief:** Tujuan: pembaca dapat memakai rumus gain tegangan dB dan menjelaskan faktor 20-nya. Cakupan: penurunan singkat bahwa pada impedansi sama daya sebanding tegangan kuadrat sehingga 10 log(V₂²/V₁²) menjadi 20 log(V₂/V₁); pernyataan rumus gain = 20 log |H(jω)| dB; contoh menghitung gain untuk |H| = 1 yaitu 0 dB, 0,707 yaitu sekitar −3 dB, 0,1 yaitu −20 dB, dan 0,01 yaitu −40 dB; penegasan tanda bahwa gain negatif dB berarti pelemahan; catatan syarat impedansi sama agar faktor 20 sah dan bahwa dalam praktik filter rasio tegangan tetap dilaporkan 20 log sebagai konvensi; dan latihan mengonversi lima |H| ke dB. Kedalaman: lima latihan konversi dengan penurunan faktor 20 dua baris. Notasi: |H| tanpa satuan; gain dB dengan tanda; pasangan baku 0,707 ↔ −3 dB dan 0,1 ↔ −20 dB dihafalkan sebagai patokan. Asumsi dan batas: konvensi 20 log untuk rasio tegangan dipakai konsisten seluruh buku; untuk rasio arus berlaku sama pada impedansi sama. Kesalahan umum: memakai 10 log untuk rasio tegangan sehingga seluruh angka dB-nya separuh. Keterkaitan: memakai subbab A dan magnitudo Bab 3 subbab A; patokan −3 dB subbab C; kaskade dB subbab D.

</details>

<details>
<summary>C. Titik −3 dB sebagai Patokan Frekuensi Cut-off</summary>

**Brief:** Tujuan: pembaca dapat menyatukan tiga bahasa titik cut-off yaitu 0,707, setengah daya, dan −3 dB. Cakupan: pernyataan bahwa |H| = 0,707 dari maksimum, daya separuh, dan gain −3 dB adalah tiga sebutan satu titik yang sama; hubungan dengan titik setengah daya resonansi Buku 7 Bab 6 subbab A dan B; definisi frekuensi cut-off f_c sebagai frekuensi tempat gain turun 3 dB dari nilai pita lolosnya; contoh menyatakan cut-off 1592 Hz filter Bab 3 subbab E dalam ketiga bahasa; catatan bahwa untuk filter dengan gain pita lolos bukan 1 patokannya relatif terhadap gain pita lolos tersebut; dan latihan menyatakan empat titik cut-off dalam ketiga bahasa. Kedalaman: empat latihan penyatuan tiga bahasa. Notasi: 0,707 = 1/√2 dinyatakan eksak √; −3 dB hampiran dari −3,01; f_c hertz. Asumsi dan batas: patokan 3 dB konvensi baku; definisi lain seperti 1 dB atau 60 dB dipakai pada spesifikasi tertentu dan wajib dinyatakan bila muncul. Kesalahan umum: mencari titik gain absolut −3 dB pada filter yang pita lolosnya sudah −6 dB. Keterkaitan: menyambung Buku 7 Bab 6 subbab B; perhitungan f_c menjadi Bab 5; penampilan titik pada kurva Bab 6 subbab C.

</details>

<details>
<summary>D. Kemudahan Membaca Kaskade Filter sebagai Penjumlahan dB</summary>

**Brief:** Tujuan: pembaca dapat menghitung gain total kaskade melalui penjumlahan dB dan mengenal syaratnya. Cakupan: sifat logaritma bahwa gain total kaskade adalah jumlah gain dB tiap tingkat selama tingkat-tingkatnya tidak saling membebani; contoh kaskade dua tingkat −20 dB dan −6 dB yang totalnya −26 dB terhadap perkalian linier 0,1 × 0,5 = 0,05 yang ekuivalen; peringatan bahwa syarat tidak saling membebani jarang terpenuhi pada filter pasif sehingga hasil jumlah hanyalah taksiran pertama yang koreksinya menjadi Bab 12 subbab C dan Bab 14; contoh kuantitatif kecil pergeseran hasil akibat pembebanan yang dihitung ulang dengan impedansi; dan latihan menjumlahkan gain tiga tingkat lalu menilai keabsahannya. Kedalaman: dua latihan penjumlahan dengan satu penilaian syarat pembebanan. Notasi: gain tingkat dB dengan indeks; gain total dB; rasio linier pembanding tiga desimal. Asumsi dan batas: penjumlahan eksak hanya untuk tingkat terisolasi atau aktif; kaskade pasif wajib diverifikasi dengan H gabungan yang prosedurnya Bab 12 subbab C. Kesalahan umum: menjumlahkan dB dua filter pasif tersambung langsung lalu melaporkan hasil sebagai spesifikasi. Keterkaitan: memakai subbab B; efek pembebanan kaskade Bab 12 subbab C dan Bab 14 subbab C; contoh kaskade nyata Bab 13 subbab B.

</details>

<details>
<summary>E. Latihan Konversi Gain Linier dan dB dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat melatih konversi dua arah linier-dB sampai lancar sebagai alat kerja harian. Cakupan: senarai enam latihan konversi linier ke dB yaitu |H| = 2, 1, 0,707, 0,5, 0,1, dan 0,032 dengan hasil 6 dB, 0 dB, −3 dB, −6 dB, −20 dB, dan sekitar −30 dB; senarai empat latihan dB ke linier yaitu −3 dB, −20 dB, −40 dB, dan −60 dB dengan hasil 0,707, 0,1, 0,01, dan 0,001; pengenalan pola bahwa tiap −20 dB adalah faktor sepuluh; catatan bahwa |H| = 2 di latihan pertama menandakan rangkaian dengan sumber terkendali karena pasif pembagi tak mungkin melampaui 1; dan drill tambahan lima konversi cepat tanpa kunci penuh. Kedalaman: sepuluh latihan terpecahkan dan lima drill mandiri. Notasi: dB satu desimal; linier tiga angka berarti; pola faktor sepuluh dinyatakan eksplisit. Asumsi dan batas: latihan memakai log basis 10; nilai seperti 0,032 dipilih agar hasilnya bulat −30 dB sebagai anchor hafalan. Kesalahan umum: menghafal pasangan tanpa bisa menurunkan sehingga nilai tak lazim seperti −7 dB gagal dikonversi. Keterkaitan: merangkum subbab A sampai D; kelancaran konversi ini dipakai Bab 6, Bab 7, Bab 12, dan Bab 13 serta pengukuran respons Buku 12.

</details>

</details>

<details>
<summary><strong>Bab 5: Frekuensi Cut-off dan Titik Setengah Daya</strong></summary>

**Fokus bab:** Menghitung frekuensi cut-off filter orde satu RC dan RL serta makna setengah dayanya.

**Capaian bab:** Pembaca mampu menghitung f_c dari komponen, merancang komponen dari f_c target, dan memperhitungkan pengaruh beban.

**Batas bab:** Cut-off orde satu; cut-off filter orde dua dan bertingkat dibahas pada bab filternya masing-masing.

<details>
<summary>A. Definisi Frekuensi Cut-off pada Magnitudo 0,707 dari Nilai Maksimum</summary>

**Brief:** Tujuan: pembaca dapat menetapkan definisi cut-off secara operasional dari kurva magnitudo. Cakupan: definisi f_c sebagai frekuensi tempat |H| turun menjadi 0,707 kali nilai maksimum pita lolosnya; penegasan bahwa maksimum pita lolos filter pasif orde satu adalah 1 sehingga f_c adalah tempat |H| = 0,707 mutlak; prosedur operasional menemukannya pada data ukur yaitu interpolasi antara dua titik sapuan yang mengapit 0,707; contoh menemukan f_c dari empat titik data ukur hipotetis dengan interpolasi linier sederhana; pernyataan bahwa definisi ini identik dengan titik setengah daya subbab B dan −3 dB Bab 4 subbab C; dan latihan menentukan f_c dari dua data set sapuan. Kedalaman: dua latihan interpolasi data sapuan. Notasi: f_c hertz; |H| tiga desimal; interpolasi dinyatakan linier sebagai hampiran yang memadai untuk langkah sapuan rapat. Asumsi dan batas: definisi untuk kurva monoton turun atau naik satu arah; kurva lolos pita memiliki dua cut-off yang menjadi Bab 10 subbab B. Kesalahan umum: mengambil titik data terdekat 0,707 tanpa interpolasi sehingga f_c melompat sebesar langkah sapuan. Keterkaitan: memakai Bab 3 subbab A dan Bab 4 subbab C; maknanya subbab B; rumus perhitungannya subbab C dan D.

</details>

<details>
<summary>B. Makna Setengah Daya pada Titik Cut-off</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa titik 0,707 disebut titik setengah daya dan konsekuensinya. Cakupan: penurunan bahwa daya pada beban sebanding tegangan kuadrat sehingga 0,707² = 0,5 yaitu separuh daya pita lolos; penyatuan dengan bahasa resonansi Buku 7 Bab 6 subbab A bahwa titik setengah daya adalah patokan universal lebar pita; konsekuensi praktis bahwa di f_c separuh daya terserap dan separuh terpantul atau tertahan sehingga titik itu batas wajar pita berguna; contoh menghitung daya pada beban 1 kiloohm untuk |H| = 1 dan 0,707 dengan masukan 10 volt yaitu 100 mW dan 50 mW; pernyataan bahwa untuk filter lolos pita daya total dalam pita dihitung dengan integrasi spektral yang menjadi Buku 11; dan latihan menghitung daya beban tiga titik kurva. Kedalaman: tiga latihan daya dengan satu penurunan kuadrat. Notasi: daya watt atau miliwatt; tegangan volt efektif; hubungan 0,707² = 0,5 ditulis eksplisit. Asumsi dan batas: beban resistif tetap; daya pada reaktansi tidak terdesipasi sehingga pernyataan setengah daya merujuk daya ke beban resistif. Kesalahan umum: menerapkan makna setengah daya pada keluaran reaktansi murni yang dayanya nol di semua frekuensi. Keterkaitan: memakai subbab A dan Buku 7 Bab 6; lebar pita filter lolos pita Bab 10 subbab B; desibel dayanya Bab 4 subbab A.

</details>

<details>
<summary>C. Menghitung Frekuensi Cut-off Filter RC: f_c = 1/(2πRC)</summary>

**Brief:** Tujuan: pembaca dapat menghitung dan merancang frekuensi cut-off filter RC dua arah. Cakupan: penurunan f_c dari syarat |H| = 1/√2 pada H = 1/(1 + jωRC) yang terpenuhi saat ωRC = 1 sehingga f_c = 1/(2πRC); pengenalan konstanta waktu τ = RC sekon dan hubungan f_c = 1/(2πτ); contoh dua arah yaitu menghitung f_c untuk R = 1 kiloohm dan C = 100 nF yang menghasilkan 1592 Hz dan merancang C untuk f_c = 100 Hz dengan R tetap yaitu sekitar 1,59 µF; penegasan disiplin konversi satuan µF dan nF ke farad; dan latihan dua arah untuk empat pasangan spesifikasi. Kedalaman: empat latihan dua arah dengan konversi satuan eksplisit. Notasi: τ = RC sekon didefinisikan pada kemunculan pertama; R ohm; C farad hasil konversi; f_c hertz. Asumsi dan batas: rumus untuk RC ideal tanpa beban; dengan beban resistif paralel pada C nilai R efektif berubah sesuai subbab E. Kesalahan umum: memakai f_c = 1/(RC) tanpa 2π sehingga hasil 6,28 kali terlalu tinggi. Keterkaitan: memakai H dari Bab 2 subbab C; pengaruh beban subbab E; perancangan filter lengkap Bab 8 subbab D.

</details>

<details>
<summary>D. Menghitung Frekuensi Cut-off Filter RL dan Ketergantungannya pada Beban</summary>

**Brief:** Tujuan: pembaca dapat menghitung cut-off filter RL dan menilai pengaruh resistansi beban terhadapnya. Cakupan: penurunan f_c = R/(2πL) dari H = R/(R + jωL) dengan syarat ωL = R; pengenalan konstanta waktu τ = L/R sebagai padanan RC; contoh menghitung f_c untuk R = 100 ohm dan L = 10 mH yaitu sekitar 1592 Hz yang kebetulan sama dengan kasus RC sebagai pembanding; analisis pengaruh beban bahwa pada filter RL keluaran resistor beban yang paralel dengan R memperkecil R efektif sehingga f_c turun; contoh kuantitatif beban 100 ohm paralel membuat R efektif 50 ohm dan f_c turun menjadi sekitar 796 Hz; dan latihan menghitung f_c RL tanpa dan dengan beban untuk tiga kasus. Kedalaman: tiga latihan berpasangan tanpa-dengan beban. Notasi: τ = L/R sekon; R efektif hasil paralel dinyatakan rumus Buku 3 Bab 8; f_c hertz dua angka berarti. Asumsi dan batas: beban dimodelkan resistif murni; beban reaktif menambah kompleksitas yang mengikuti pola Buku 7 Bab 10. Kesalahan umum: menghitung f_c RL dengan R rancangan lalu heran hasil ukur bergeser karena beban terpasang. Keterkaitan: memakai subbab C pola dan pembagi Bab 2 subbab C; impedansi keluaran dan pembebanan sistematis Bab 14; perancangan RL Bab 8 subbab A.

</details>

<details>
<summary>E. Contoh Perhitungan Frekuensi Cut-off dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perancangan cut-off lengkap satu kebutuhan nyata dengan komponen baku. Cakupan: kasus kebutuhan menyaring riak 100 Hz pada keluaran catu daya pedagogis dengan beban 1 kiloohm sambil meneruskan komponen searah; pemilihan filter lolos bawah RC dengan f_c target 16 Hz agar riak 100 Hz teredam sekitar 16 dB sesuai pola Bab 3 subbab E; perhitungan C = 1/(2π f_c R) sekitar 9,9 µF lalu pembulatan ke nilai baku 10 µF; perhitungan ulang f_c nyata dengan C baku yaitu sekitar 15,9 Hz; verifikasi atenuasi pada 100 Hz yaitu |H| = 1/√(1 + (100/15,9)²) sekitar 0,157 atau −16 dB; catatan bahwa perancangan penyearah sumber riaknya milik berkas Elektronika Daya dan bab ini hanya menetapkan penyaringnya; dan latihan merancang dua filter cut-off lain dengan komponen baku. Kedalaman: dua latihan perancangan dengan pembulatan nilai baku. Notasi: f_c dan frekuensi riak hertz; C mikrofarad baku; atenuasi dB dan rasio; R kiloohm. Asumsi dan batas: beban 1 kiloohm dianggap tetap dan mendominasi; bila beban berubah f_c efektif bergeser sesuai subbab E bab ini dan Bab 14. Kesalahan umum: menetapkan f_c tepat di frekuensi riak sehingga atenuasinya hanya −3 dB dan riak masih 70 persen. Keterkaitan: merangkum subbab C sampai D; aplikasi riak lengkap Bab 15 subbab A; pagar penyearah menuju berkas Elektronika Daya dan harmonisa Buku 11 Bab 12.

</details>

</details>
<details>
<summary><strong>Bab 6: Diagram Bode Magnitudo Asimtotik</strong></summary>

**Fokus bab:** Teknik menggambar kurva magnitudo dalam dB terhadap frekuensi logaritmik melalui asimtot.

**Capaian bab:** Pembaca mampu menggambar Bode magnitudo asimtotik untuk kutub dan nol sederhana serta membaca cut-off dan gain darinya.

**Batas bab:** Asimtot magnitudo orde satu dan dua sederhana; koreksi titik presisi milik Bab 7; Bode sistem aktif milik berkas Elektronika Analog.

<details>
<summary>A. Sumbu Logaritmik Frekuensi dan Sumbu dB pada Diagram Bode</summary>

**Brief:** Tujuan: pembaca dapat menyiapkan dan membaca sumbu diagram Bode. Cakupan: definisi diagram Bode sebagai pasangan kurva magnitudo dB dan fasa derajat terhadap frekuensi bersumbu logaritmik; alasan sumbu logaritmik yaitu rentang frekuensi praktis mencakup banyak dekade dan kemiringan asimtot menjadi garis lurus; pengenalan satuan sumbu yaitu dekade sebagai faktor sepuluh dan oktaf sebagai faktor dua; contoh menempatkan 100 Hz, 1 kHz, 10 kHz, dan 100 kHz pada sumbu dekade yang sama; pernyataan bahwa karena sumbu dB kurva perkalian menjadi penjumlahan garis; dan latihan menempatkan enam frekuensi pada sumbu gambar verbal. Kedalaman: satu latihan penempatan sumbu dengan penjelasan dekade-oktaf. Notasi: sumbu dinyatakan log₁₀(f) hertz; gain dB; dekade dan oktaf didefinisikan pada kemunculan pertama. Asumsi dan batas: gambar dalam buku disajikan sebagai gambaran verbal berangka karena plot grafik penuh menjadi praktik Buku 12 dengan alat ukur. Kesalahan umum: menempatkan frekuensi berjarak sama untuk 100 Hz dan 150 Hz padahal jarak logaritmiknya jauh lebih rapat daripada ke 1 kHz. Keterkaitan: memakai dB Bab 4; penggambaran asimtot subbab B dan C; verifikasi titik nyata Bab 7 subbab E.

</details>

<details>
<summary>B. Asimtot Datar dan Asimtot Miring serta Titik Beloknya</summary>

**Brief:** Tujuan: pembaca dapat mengenal anatomi kurva Bode magnitudo yaitu dua asimtot dan satu titik belok. Cakupan: anatomi filter lolos bawah orde satu yaitu asimtot datar 0 dB di bawah f_c dan asimtot miring turun di atasnya yang bertemu di titik belok f_c; makna kemiringan sebagai laju perubahan gain per dekade yang untuk orde satu adalah −20 dB per dekade; anatomi lolos atas sebagai cermin yaitu miring naik +20 dB per dekade di bawah f_c lalu datar; contoh membaca tiga titik pada asimtot lolos bawah yaitu di f_c gain −3 dB sebenarnya namun asimtot menyebut 0 dB yang selisihnya dikoreksi Bab 7 subbab C; pengenalan bahwa tiap kutub menambah satu titik belok turun dan tiap nol menambah titik belok naik; dan latihan mensketsa anatomi empat fungsi alih sederhana. Kedalaman: empat latihan sketsa anatomi dengan penamaan titik belok. Notasi: kemiringan dB per dekade; f_c hertz sebagai titik belok; kutub dan nol memakai definisi Bab 2 subbab D. Asumsi dan batas: anatomi untuk faktor orde satu; faktor orde dua ber-Q memberi puncak atau lembah di sekitar belokan yang disebut di Bab 10. Kesalahan umum: menggambar belokan sebagai patahan di −3 dB padahal asimtot bertemu di 0 dB dan koreksilah yang memberi −3 dB. Keterkaitan: memakai Bab 5; kemiringan per kutub dibakukan Bab 12 subbab B; koreksi titik belok Bab 7 subbab B dan C.

</details>

<details>
<summary>C. Menggambar Asimtot Magnitudo untuk Kutub dan Nol Sederhana</summary>

**Brief:** Tujuan: pembaca dapat menggambar asimtot tiap faktor dan menjumlahkannya menjadi kurva gabungan. Cakupan: aturan per faktor yaitu konstanta K memberi garis datar 20 log K, kutub di ω_c memberi belok turun −20 dB per dekade mulai ω_c, dan nol di ω_z memberi belok naik +20 dB per dekade; prosedur menggambar tiga langkah yaitu datar hingga belokan pertama, terapkan kemiringan tiap belokan berurutan, lanjutkan ke ujung rentang; contoh menggambar asimtot H = 1/(1 + jωRC) dengan belokan tunggal di 1592 Hz; contoh kedua fungsi pembawa nol yaitu H = jωRC/(1 + jωRC) dari filter lolos atas Bab 9 yang berawal −20 dB per dekade lalu datar; dan latihan menggambar asimtot tiga fungsi alih campuran. Kedalaman: tiga latihan gambar asimtot dengan urutan belokan dinyatakan. Notasi: kemiringan kumulatif dB per dekade dinyatakan per wilayah; ω_c dan ω_z rad/s atau f c dan f z hertz konsisten; K tanpa satuan. Asumsi dan batas: prosedur asimtotik; belokan berimpit atau berdekatan menghasilkan transisi yang perlu perhitungan titik per Bab 7 subbab E. Kesalahan umum: menerapkan kemiringan sebelum frekuensi belokan faktor yang bersangkutan. Keterkaitan: memakai subbab B; faktor lolos atas menjadi Bab 9 subbab C; kaskade sebagai penjumlahan kemiringan Bab 12 subbab C.

</details>

<details>
<summary>D. Membaca Frekuensi Cut-off dan Gain Langsung dari Diagram</summary>

**Brief:** Tujuan: pembaca dapat mengekstrak informasi rancangan langsung dari diagram Bode yang sudah tergambar. Cakupan: prosedur membaca f_c sebagai frekuensi titik belok tempat kemiringan berubah; prosedur membaca gain pita lolos sebagai nilai datar sebelum belokan pertama; pembacaan atenuasi pada frekuensi tertentu dengan menghitung jarak dekade dari f_c dikali kemiringan; contoh membaca atenuasi pada 15,92 kHz untuk kasus subbab C yaitu satu dekade di atas f_c sehingga sekitar −20 dB asimtotik terhadap −20,7 dB hitungan eksak Bab 3 subbab E; pembacaan terbalik yaitu menentukan frekuensi tempat atenuasi mencapai −40 dB; dan latihan membaca empat besaran dari dua diagram gambaran verbal. Kedalaman: empat latihan pembacaan dengan satu verifikasi silang angka eksak. Notasi: jarak dekade dinyatakan log₁₀(f/f_c); atenuasi dB; hasil asimtotik ditandai sebagai hampiran terhadap eksak. Asumsi dan batas: pembacaan asimtotik meleset maksimum sekitar 3 dB di sekitar belokan sesuai Bab 7 subbab C; untuk keputusan spesifikasi angka eksak wajib dihitung. Kesalahan umum: melaporkan angka asimtotik dekat f_c sebagai hasil presisi. Keterkaitan: memakai subbab C; koreksinya Bab 7 subbab B dan C; verifikasi eksaknya Bab 3 subbab E dan pengukuran Buku 12.

</details>

<details>
<summary>E. Latihan Menggambar Diagram Bode Magnitudo Filter RC dan RL</summary>

**Brief:** Tujuan: pembaca dapat melatih penggambaran Bode magnitudo dua filter dasar sampai prosedurnya otomatis. Cakupan: latihan pertama filter RC lolos bawah Bab 5 subbab C dengan f_c = 1592 Hz yaitu datar 0 dB lalu −20 dB per dekade dengan titik periksa −20 dB di 15,92 kHz dan −40 dB di 159,2 kHz; latihan kedua filter RL lolos atas yaitu keluaran induktor dengan f_c sama yang cermin yaitu naik dari −20 dB per dekade di bawah f_c menjadi datar; penyusunan kedua sketsa berpasangan untuk memperlihatkan sifat komplementer RC dan RL; checklist mandiri lima butir yaitu sumbu, belokan, kemiringan, titik periksa, dan label f_c; dan latihan mandiri ketiga untuk filter RC dengan f_c = 100 Hz dari Bab 5 subbab C. Kedalaman: tiga latihan gambar lengkap dengan checklist lima butir. Notasi: titik periksa dinyatakan pasangan frekuensi dan dB; kemiringan per wilayah; checklist disebut senarai bukan tabel. Asumsi dan batas: sketsa asimtotik tanpa koreksi; versi terkoreksi menjadi Bab 7 subbab D. Kesalahan umum: lupa menandai titik periksa sehingga kemiringan gambar tak terverifikasi. Keterkaitan: merangkum Bab 6 dengan bahan Bab 5; versi fasa dan koreksi Bab 7; perbandingan roll-off kaskade Bab 12 subbab E.

</details>

</details>

<details>
<summary><strong>Bab 7: Diagram Bode Fasa dan Koreksi Asimtot</strong></summary>

**Fokus bab:** Kurva fasa kutub sederhana, koreksi asimtot terhadap nilai eksak, dan verifikasi diagram dengan perhitungan titik.

**Capaian bab:** Pembaca mampu menggambar Bode fasa, menerapkan koreksi di sekitar cut-off, dan memverifikasi diagram dengan angka eksak.

**Batas bab:** Koreksi untuk faktor orde satu; puncak fasa orde dua ber-Q tinggi disebut kualitatif di Bab 10.

<details>
<summary>A. Kurva Fasa untuk Kutub Sederhana: Transisi 0 ke −90 Derajat</summary>

**Brief:** Tujuan: pembaca dapat menggambar dan menafsirkan kurva fasa kutub sederhana. Cakupan: bentuk kurva fasa H = 1/(1 + jωRC) yaitu mulai 0° jauh di bawah f_c, tepat −45° di f_c, dan menuju −90° jauh di atasnya sesuai angka Bab 3 subbab B; transisi efektif terjadi antara 0,1 f_c dan 10 f_c sebagai aturan praktis penggambaran; cermin untuk nol sederhana yaitu transisi 0° ke +90° pada filter lolos atas; contoh tiga titik patokan penggambaran yaitu −5,7°, −45°, dan −84,3° dari Bab 3 subbab E; pernyataan bahwa fasa turun berarti keluaran makin tertinggal yang tunda waktunya Bab 3 subbab D; dan latihan mensketsa kurva fasa untuk kutub dan nol sederhana. Kedalaman: dua latihan sketsa dengan tiga titik patokan masing-masing. Notasi: fasa derajat; sumbu frekuensi logaritmik sama dengan Bab 6; titik patokan 0,1 f_c, f_c, dan 10 f_c dinyatakan eksplisit. Asumsi dan batas: aturan 0,1 sampai 10 f_c adalah konvensi gambar; nilai eksak di luar rentang itu kecil namun tak persis nol. Kesalahan umum: menggambar fasa berubah patah tepat di f_c dari 0 ke −90 padahal transisinya gradual dua dekade. Keterkaitan: memakai angka Bab 3 subbab B dan E; koreksi asimtot subbab B; penggabungan dengan magnitudo subbab D.

</details>

<details>
<summary>B. Koreksi Nilai Sebenarnya terhadap Asimtot di Sekitar Frekuensi Cut-off</summary>

**Brief:** Tujuan: pembaca dapat mengoreksi gambar asimtotik menjadi kurva halus yang mendekati nilai eksak. Cakupan: pernyataan masalah bahwa asimtot magnitudo patah di f_c sedangkan kurva eksaknya halus; nilai koreksi baku yaitu tepat di f_c kurva eksak 3 dB di bawah pertemuan asimtot dan pada 0,5 f_c serta 2 f_c koreksinya sekitar 1 dB; prosedur menggambar terkoreksi yaitu gambar asimtot lalu turunkan titik f_c sebesar 3 dB dan bulatkan patahan dengan panduan koreksi; contoh mengoreksi sketsa Bab 6 subbab E latihan pertama pada tiga titik pandunya; pernyataan bahwa koreksi fasa tidak diperlukan karena aturan transisi subbab A sudah mendekati eksak; dan latihan mengoreksi dua sketsa asimtotik. Kedalaman: dua latihan koreksi dengan tiga titik panduan. Notasi: koreksi dB dinyatakan negatif terhadap asimtot; titik panduan 0,5 f_c, f_c, dan 2 f_c; hasil eksak pembanding dari rumus Bab 3 subbab A. Asumsi dan batas: nilai koreksi 3 dB dan 1 dB khusus faktor orde satu terisolasi; faktor berdekatan saling mengisi sehingga koreksi gabungan wajib dihitung titik per titik. Kesalahan umum: menerapkan koreksi 3 dB pada setiap titik gambar bukan hanya di sekitar belokan. Keterkaitan: memakai Bab 6 subbab B; kesalahan maksimum asimtot subbab C; verifikasi eksak subbab E.

</details>

<details>
<summary>C. Kesalahan Asimtot Magnitudo Terbesar pada Titik Cut-off (±3 dB)</summary>

**Brief:** Tujuan: pembaca dapat menyatakan batas kesalahan metode asimtotik dan kapan metode itu cukup. Cakupan: pernyataan bahwa kesalahan terbesar asimtot magnitudo orde satu terjadi tepat di f_c dan besarnya 3 dB yaitu faktor 0,707 terhadap 1; perhitungan pembanding pada 2 f_c yaitu eksak −6,99 dB terhadap asimtot −6 dB sehingga kesalahan tinggal 1 dB; kesimpulan praktis bahwa asimtot memadai untuk membaca perilaku jauh dari belokan dan wajib dikoreksi atau dihitung eksak di sekitarnya; implikasi rancangan bahwa spesifikasi yang jatuh dekat f_c tidak boleh diputuskan dari gambar saja; contoh keputusan rancangan Bab 5 subbab E yang atenuasi 100 Hz-nya jauh di atas f_c sehingga angka asimtotik cukup; dan latihan menilai kelayakan asimtot untuk empat titik spesifikasi. Kedalaman: empat latihan penilaian kelayakan dengan alasan jarak ke f_c. Notasi: kesalahan dB terhadap eksak; jarak dinyatakan rasio f/f_c; eksak tiga angka berarti sebagai pembanding. Asumsi dan batas: batas 3 dB untuk satu faktor orde satu; kombinasi faktor dianalisis per kasus dengan perhitungan titik. Kesalahan umum: memakai gambar asimtotik untuk membuktikan pemenuhan spesifikasi tepat di cut-off. Keterkaitan: memakai subbab B; perhitungan eksak Bab 3; disiplin verifikasi menjadi subbab E dan praktik ukur Buku 12 Bab 11.

</details>

<details>
<summary>D. Menggambar Bode Lengkap Magnitudo dan Fasa untuk Satu Rangkaian</summary>

**Brief:** Tujuan: pembaca dapat menjalankan prosedur lengkap menggambar kedua kurva Bode satu rangkaian dari nol sampai selesai. Cakupan: prosedur enam langkah yaitu tulis H(jω) dari topologi sesuai Bab 2 subbab C, tentukan f_c, gambar sumbu logaritmik dan dB, gambar asimtot magnitudo dan koreksi 3 dB di f_c, gambar fasa dengan tiga titik patokan transisi, dan beri label f_c beserta gain pita lolos; penerapan penuh pada filter RC lolos bawah R = 10 kiloohm dan C = 10 nF yang f_c-nya 1592 Hz; pembacaan hasil yaitu atenuasi 50 Hz sekitar 0 dB dan 50 kHz sekitar −30 dB serta fasa dari 0° ke −90°; penafsiran rangkaian sebagai penyaring komponen frekuensi tinggi; dan latihan menjalankan prosedur untuk filter RL lolos atas. Kedalaman: satu penerapan penuh enam langkah dan satu latihan. Notasi: f_c hertz; titik label dinyatakan pasangan frekuensi dan dB serta derajat; komponen kiloohm dan nanofarad dikonversi eksplisit. Asumsi dan batas: prosedur untuk satu faktor belokan; rangkaian dua belokan mengikuti urutan Bab 6 subbab C diperluas. Kesalahan umum: menggambar fasa tanpa magnitudo sehingga diagram tidak lengkap sebagai alat baca. Keterkaitan: merangkum Bab 6 dan Bab 7 subbab A sampai C; verifikasi angkanya subbab E; aplikasi pembacaan menjadi Bab 8 sampai Bab 11.

</details>

<details>
<summary>E. Verifikasi Diagram Bode dengan Perhitungan Titik per Titik</summary>

**Brief:** Tujuan: pembaca dapat memverifikasi gambar Bode melalui perhitungan eksak pada titik-titik terpilih. Cakupan: prinsip bahwa gambar adalah alat baca dan angka eksak dari rumus adalah kebenarannya sehingga setiap diagram wajib diuji silang; pemilihan titik verifikasi minimum yaitu 0,1 f_c, f_c, dan 10 f_c ditambah dua titik jauh; contoh memverifikasi diagram subbab D pada lima titik dengan rumus Bab 3 subbab A dan B yaitu |H| = 1/√(1 + (f/f_c)²) dan sudut = −arctan(f/f_c); penilaian selisih gambar terhadap eksak yang wajar bila di bawah 1 dB di luar belokan; kaitan dengan verifikasi hasil ukur laboratorium Bab 1 subbab E yang prosedurnya sama; dan latihan memverifikasi empat titik satu diagram lolos atas. Kedalaman: satu latihan verifikasi empat titik dengan kriteria selisih wajar. Notasi: titik verifikasi dinyatakan rasio f/f_c; |H| eksak tiga desimal; sudut satu desimal; selisih dB sebagai kriteria. Asumsi dan batas: verifikasi rumus mengandaikan komponen ideal; selisih ukur nyata terhadap rumus memuat juga toleransi komponen dan alat yang penanganannya Buku 12. Kesalahan umum: memverifikasi hanya di f_c sehingga kesalahan kemiringan jauh dari belokan tak terdeteksi. Keterkaitan: memakai Bab 3 dan subbab D; pola verifikasi sama untuk data ukur Bab 1 subbab E dan Buku 12 Bab 5; kedisiplinan verifikasi menjadi budaya Bab 15 subbab F.

</details>

</details>

<details>
<summary><strong>Bab 8: Filter Lolos Bawah Pasif</strong></summary>

**Fokus bab:** Filter lolos bawah RC dan RL: topologi, respons, persamaan, perancangan cut-off, dan pengaruh beban.

**Capaian bab:** Pembaca mampu merancang filter lolos bawah orde satu untuk cut-off target dan memperhitungkan pembebanan.

**Batas bab:** Orde satu pasif; kaskade orde dua menjadi Bab 12; filter aktif milik berkas Elektronika Analog.

<details>
<summary>A. Topologi RC dan RL Lolos Bawah serta Cara Kerjanya</summary>

**Brief:** Tujuan: pembaca dapat menyusun kedua topologi lolos bawah dan menjelaskan cara kerja masing-masing. Cakupan: topologi RC yaitu R seri diikuti C paralel ke bumi dengan keluaran pada C; cara kerja bahwa pada frekuensi rendah X_C besar sehingga hampir seluruh tegangan jatuh pada C dan pada frekuensi tinggi X_C kecil sehingga keluaran terhubungkan singkat ke bumi; topologi RL yaitu L seri diikuti R dengan keluaran pada R; cara kerja bahwa pada frekuensi rendah X_L kecil sehingga masukan hampir utuh ke R dan pada frekuensi tinggi X_L besar sehingga masukan tertahan L; pernyataan kesamaan fungsi meski elemen bertukar peran; dan latihan menggambar susunan dan memilih topologi untuk tiga kebutuhan. Kedalaman: tiga latihan pilihan topologi dengan alasan cara kerja. Notasi: susunan dinyatakan urutan elemen dari sumber ke bumi karena gambar skematik diganti deskripsi verbal; X_L dan X_C ohm sebagai alasan; keluaran dinamai simpul keluaran. Asumsi dan batas: topologi orde satu tanpa beban; pengaruh beban subbab E dan orde tinggi Bab 12. Kesalahan umum: menukar posisi keluaran sehingga RC menjadi lolos atas tanpa disadari. Keterkaitan: memakai reaktansi Bab 1 subbab B; persamaannya subbab C; perancangan subbab D dan pembanding lolos atas Bab 9.

</details>

<details>
<summary>B. Respons Frekuensi: Lolos di Bawah Cut-off dan Lemah di Atasnya</summary>

**Brief:** Tujuan: pembaca dapat menggambarkan dan membaca respons lolos bawah pada tiga wilayah frekuensi. Cakupan: wilayah lolos yaitu di bawah f_c dengan |H| mendekati 1 dan fasa mendekati 0°; wilayah transisi yaitu sekitar f_c dengan |H| = 0,707 dan fasa −45°; wilayah redam yaitu di atas f_c dengan penurunan −20 dB per dekade dan fasa menuju −90°; contoh angka tiga wilayah untuk f_c = 1592 Hz memakai titik 159 Hz, 1592 Hz, dan 15,92 kHz dari Bab 3 subbab E; penafsiran aplikasi yaitu komponen frekuensi rendah diteruskan dan tinggi dibuang sehingga cocok untuk riak dan derau; pengenalan istilah pita lolos dan pita redam yang dipakai konsisten; dan latihan mengisi besaran tiga wilayah untuk dua cut-off berbeda. Kedalaman: dua latihan tiga wilayah dengan angka eksak. Notasi: wilayah dinamai lolos, transisi, dan redam; |H| tiga desimal; fasa derajat; kemiringan dB per dekade. Asumsi dan batas: respons untuk orde satu; wilayah redam yang lebih curam memerlukan orde dua Bab 12 subbab B. Kesalahan umum: mengharapkan |H| tepat 1 di seluruh pita lolos padahal sudah turun halus sejak jauh di bawah f_c meski kecil. Keterkaitan: memakai angka Bab 3 subbab E; gambarnya Bab 6 subbab E; perancangan wilayah redam menjadi Bab 15 subbab A.

</details>

<details>
<summary>C. Persamaan |H(jω)| dan Fasa Filter Lolos Bawah Orde Satu</summary>

**Brief:** Tujuan: pembaca dapat menulis dan memakai kedua persamaan lolos bawah sebagai alat kerja. Cakupan: pernyataan H = 1/(1 + jωRC) dari Bab 2 subbab C dengan bentuk setara RL yaitu H = 1/(1 + jωL/R); magnitudo |H| = 1/√(1 + (ωRC)²) dan fasa −arctan(ωRC) yang dikumpulkan sebagai pasangan persamaan baku; pengenalan penulangan normalisasi x = f/f_c sehingga |H| = 1/√(1 + x²) yang berlaku untuk semua lolos bawah orde satu; contoh memakai bentuk normalisasi untuk menghitung |H| pada x = 0,2; 1; dan 5; pernyataan bahwa seluruh angka Bab 3 subbab E lahir dari pasangan ini; dan latihan menghitung |H| dan fasa untuk empat nilai x. Kedalaman: empat latihan bentuk normalisasi. Notasi: x = f/f_c tanpa satuan didefinisikan pada kemunculan pertama; |H| tiga desimal; fasa satu desimal; pasangan persamaan disebut persamaan baku lolos bawah. Asumsi dan batas: bentuk normalisasi khusus orde satu; orde dua memiliki parameter Q tambahan yang menjadi Bab 10. Kesalahan umum: memasukkan ωRC tanpa memeriksa bahwa untuk RL penggantinya ωL/R. Keterkaitan: memakai Bab 2 subbab C dan Bab 3; bentuk normalisasi dipakai Bab 6 subbab D dan verifikasi Bab 7 subbab E; padanan lolos atas Bab 9 subbab C.

</details>

<details>
<summary>D. Merancang Nilai R dan C Filter Lolos Bawah untuk Frekuensi Cut-off Target</summary>

**Brief:** Tujuan: pembaca dapat menjalankan prosedur perancangan komponen dari target cut-off. Cakupan: prosedur empat langkah yaitu tetapkan f_c, pilih salah satu R atau C berdasarkan ketersediaan dan impedansi sistem, hitung pasangannya dari C = 1/(2π f_c R) atau R = 1/(2π f_c C), dan bulatkan ke nilai baku lalu hitung ulang f_c nyata; pertimbangan pemilihan bahwa C besar mahal dan bervolume sehingga R sering diperbesar dahulu; contoh merancang f_c = 5 kHz dengan memilih C = 10 nF baku sehingga R = 1/(2π × 5000 × 10⁻⁸) sekitar 3,18 kiloohm dibulatkan 3,3 kiloohm dan f_c nyata sekitar 4,82 kHz; penilaian selisih 3,6 persen terhadap target sebagai konsekuensi pembulatan yang lazim; dan latihan merancang tiga cut-off dengan komponen baku. Kedalaman: tiga latihan perancangan dengan pembulatan baku dan f_c nyata. Notasi: f_c target dan nyata hertz; R kiloohm; C nanofarad atau mikrofarad baku; selisih persen terhadap target. Asumsi dan batas: perancangan tanpa beban; setelah beban dikenal f_c efektif wajib diperiksa ulang sesuai subbab E dan Bab 14. Kesalahan umum: melaporkan f_c target sebagai hasil padahal komponen baku menggesernya. Keterkaitan: memakai rumus Bab 5 subbab C; pengaruh beban subbab E; contoh terapan riak Bab 15 subbab A dan studi kasus penuh Bab 15 subbab E.

</details>

<details>
<summary>E. Pengaruh Impedansi Beban terhadap Frekuensi Cut-off Efektif</summary>

**Brief:** Tujuan: pembaca dapat menghitung pergeseran cut-off akibat beban resistif dan merancang dengan memperhitungkannya. Cakupan: mekanisme bahwa beban R_beban paralel dengan C membuat R efektif pembagi menjadi gabungan paralel R dan R_beban sehingga f_c naik karena R efektif mengecil; contoh kuantitatif filter subbab D dengan R = 3,3 kiloohm dibebani 10 kiloohm sehingga R efektif sekitar 2,48 kiloohm dan f_c naik dari 4,82 kHz menjadi sekitar 6,44 kHz; akibat kedua yaitu gain pita lolos turun dari 1 menjadi R_beban/(R + R_beban) sekitar 0,75 atau −2,5 dB; strategi rancangan yaitu pilih R jauh lebih kecil dari R_beban atau hitung sejak awal dengan R efektif; rujukan analisis sistematis impedansi keluaran ke Bab 14; dan latihan menghitung f_c efektif dan gain pita lolos untuk tiga beban berbeda. Kedalaman: tiga latihan berpasangan f_c efektif dan gain. Notasi: R_beban dan R efektif kiloohm; f_c efektif hertz; gain pita lolos rasio dan dB. Asumsi dan batas: beban resistif tetap; beban yang berubah-ubah membuat f_c bergeser dinamis dan penanganannya penyangga aktif milik berkas Elektronika Analog. Kesalahan umum: merancang tanpa beban lalu memasang beban dan menyalahkan rumusnya. Keterkaitan: memakai paralel Buku 3 Bab 8 dan Bab 5 subbab D pola RL; analisis umum Bab 14 subbab C; praktik pengukuran berbeban Buku 12 Bab 5.

</details>

<details>
<summary>F. Contoh Perancangan Filter Lolos Bawah dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan satu perancangan lolos bawah utuh dari kebutuhan sampai verifikasi. Cakupan: kasus kebutuhan menekan riak 100 Hz sebesar sekurang-kurangnya 20 dB pada beban 100 kiloohm dari sumber tegangan; pemilihan f_c = 10 Hz agar 100 Hz berjarak satu dekade sehingga atenuasi asimtotik −20 dB terpenuhi; perhitungan dengan memilih R = 10 kiloohm maka C = 1/(2π × 10 × 10⁴) sekitar 1,59 µF dibulatkan 2,2 µF baku dan f_c nyata sekitar 7,2 Hz; verifikasi atenuasi eksak pada 100 Hz yaitu |H| = 1/√(1 + (100/7,2)²) sekitar 0,072 atau −22,9 dB yang melampaui syarat; pemeriksaan pengaruh beban 100 kiloohm yaitu R efektif 9,1 kiloohm dan f_c efektif 7,9 Hz sehingga atenuasi tetap −22 dB dan simpulan aman; catatan pagar bahwa sumber riak penyearah tidak dirancang di sini dan milik berkas Elektronika Daya; dan latihan merancang satu kasus serupa dengan syarat 30 dB. Kedalaman: satu kasus penuh enam langkah dan satu latihan. Notasi: atenuasi dB dan rasio; f_c hertz; komponen kiloohm dan mikrofarad baku; jarak dekade dinyatakan logaritmik. Asumsi dan batas: beban 100 kiloohm konstan; verifikasi eksak memakai rumus subbab C bukan asimtot karena spesifikasi dekat syarat. Kesalahan umum: berhenti di atenuasi asimtotik −20 dB tanpa verifikasi eksak padahal tepat di batas syarat. Keterkaitan: merangkum Bab 8; pola verifikasi sama untuk Bab 15 subbab F; pagar penyearah ke berkas Elektronika Daya dan harmonisa Buku 11 Bab 12.

</details>

</details>

<details>
<summary><strong>Bab 9: Filter Lolos Atas Pasif</strong></summary>

**Fokus bab:** Filter lolos atas RC dan RL: topologi, respons, persamaan, perancangan, dan aplikasi kopling serta pemblokiran DC.

**Capaian bab:** Pembaca mampu merancang filter lolos atas untuk cut-off target dan menjelaskan fungsinya sebagai kopling sinyal.

**Batas bab:** Orde satu pasif; bias tingkat penguat sekitar kopling milik berkas Elektronika Analog.

<details>
<summary>A. Topologi RC dan RL Lolos Atas serta Cara Kerjanya</summary>

**Brief:** Tujuan: pembaca dapat menyusun kedua topologi lolos atas sebagai cermin lolos bawah. Cakupan: topologi RC lolos atas yaitu C seri diikuti R paralel ke bumi dengan keluaran pada R sebagai cermin pertukaran posisi Bab 8 subbab A; cara kerja bahwa pada frekuensi tinggi X_C kecil sehingga masukan hampir utuh ke R dan pada frekuensi rendah X_C besar sehingga masukan tertahan C; topologi RL lolos atas yaitu R seri diikuti L dengan keluaran pada L; cara kerja kebalikan RL lolos bawah bahwa X_L besar pada frekuensi tinggi sehingga keluaran L besar; pernyataan dualitas bahwa menukar peran L dan C mengubah lolos bawah menjadi lolos atas; dan latihan memilih topologi untuk tiga kebutuhan pembuangan frekuensi rendah. Kedalaman: tiga latihan pilihan dengan alasan cara kerja satu kalimat. Notasi: susunan dinyatakan urutan elemen verbal; X ohm sebagai alasan; istilah cermin dan dualitas dipakai konsisten dengan Bab 8. Asumsi dan batas: topologi orde satu tanpa beban; pembebanan mengikuti pola subbab Bab 8 E yang cermin. Kesalahan umum: memasang keluaran pada elemen seri sehingga topologi kembali menjadi lolos bawah. Keterkaitan: memakai Bab 8 subbab A sebagai cermin; persamaan subbab C; aplikasi kopling subbab E.

</details>

<details>
<summary>B. Respons Frekuensi: Lemah di Bawah Cut-off dan Lolos di Atasnya</summary>

**Brief:** Tujuan: pembaca dapat menggambarkan respons lolos atas tiga wilayah sebagai cermin lolos bawah. Cakupan: wilayah redam di bawah f_c dengan kenaikan +20 dB per dekade ke arah atas; wilayah transisi di f_c dengan |H| = 0,707 dan fasa +45° yang positif karena keluaran mendahului; wilayah lolos di atas f_c dengan |H| mendekati 1 dan fasa menuju 0°; contoh angka untuk f_c = 15,9 Hz dengan titik 1,59 Hz yaitu |H| sekitar 0,0995 dan +84,3°, lalu 15,9 Hz yaitu 0,707 dan +45°, lalu 159 Hz yaitu sekitar 0,995 dan +5,7°; penafsiran aplikasi yaitu komponen searah dan frekuensi sangat rendah diblokir dan sinyal bolak-balik diteruskan; dan latihan mengisi tiga wilayah untuk dua cut-off berbeda. Kedalaman: dua latihan tiga wilayah dengan fasa bertanda benar. Notasi: fasa positif berarti keluaran mendahului masukan dinyatakan eksplisit; |H| tiga desimal; kemiringan +20 dB per dekade di wilayah redam. Asumsi dan batas: respons sinusoidal tunak; komponen searah murni adalah frekuensi nol yang |H|-nya persis nol untuk RC lolos atas. Kesalahan umum: menulis fasa lolos atas negatif karena terbiasa pola lolos bawah. Keterkaitan: memakai cermin Bab 8 subbab B; persamaannya subbab C; aplikasi kopling subbab E dan Bab 15 subbab B.

</details>

<details>
<summary>C. Persamaan |H(jω)| dan Fasa Filter Lolos Atas Orde Satu</summary>

**Brief:** Tujuan: pembaca dapat menulis pasangan persamaan lolos atas dan bentuk normalisasinya. Cakupan: pernyataan H = jωRC/(1 + jωRC) dari Bab 2 subbab D dengan bentuk RL setara H = jωL/R/(1 + jωL/R); magnitudo |H| = x/√(1 + x²) dengan x = f/f_c dan fasa = 90° − arctan(x) yang ekuivalen +arctan(1/x); pemeriksaan batas bahwa x → 0 memberi |H| → 0 dan x → ∞ memberi |H| → 1 sebagai verifikasi kewajaran; contoh menghitung |H| dan fasa pada x = 0,1; 1; dan 10 yaitu 0,0995 dan +84,3°; 0,707 dan +45°; 0,995 dan +5,7° yang cocok dengan subbab B; dan latihan menghitung empat nilai x. Kedalaman: empat latihan dengan pemeriksaan dua batas. Notasi: x = f/f_c tanpa satuan sama dengan Bab 8 subbab C; fasa derajat bertanda positif; pasangan persamaan disebut persamaan baku lolos atas. Asumsi dan batas: orde satu; komponen searah tepat x = 0 di luar jangkauan rumus sebagai limit yang dinyatakan. Kesalahan umum: memakai |H| = 1/√(1 + x²) pola lolos bawah sehingga seluruh kurvanya terbalik salah. Keterkaitan: memakai Bab 8 subbab C sebagai cermin; angka subbab B terverifikasi; gambar Bode-nya Bab 6 subbab C dan aplikasi subbab E.

</details>

<details>
<summary>D. Merancang Nilai R dan C Filter Lolos Atas untuk Frekuensi Cut-off Target</summary>

**Brief:** Tujuan: pembaca dapat merancang komponen lolos atas dengan prosedur yang sama namun pertimbangan berbeda. Cakupan: prosedur empat langkah sama dengan Bab 8 subbab D memakai f_c = 1/(2πRC); pertimbangan khas lolos atas yaitu R dipilih tidak terlalu kecil agar tidak membebani sumber dan C tidak terlalu besar secara fisik; contoh merancang kopling audio dengan f_c = 20 Hz agar seluruh pita dengar lolos dan memilih R = 10 kiloohm sehingga C = 1/(2π × 20 × 10⁴) sekitar 0,8 µF dibulatkan 1 µF baku dengan f_c nyata sekitar 15,9 Hz; verifikasi bahwa pada 20 Hz pelemahan hanya sekitar −1,9 dB dan fasa +50° yang dinilai dampaknya pada audio secara kualitatif; dan latihan merancang tiga cut-off lolos atas dengan komponen baku. Kedalaman: tiga latihan dengan satu verifikasi titik pita dengar. Notasi: f_c hertz; R kiloohm; C mikrofarad baku; pelemahan dB dan fasa derajat pada frekuensi periksa. Asumsi dan batas: perancangan tanpa beban; R di sini sering justru resistansi masukan tingkat berikut sehingga pembebanan sudah termasuk bila nilainya diketahui yang prosedurnya subbab Bab 8 E pola. Kesalahan umum: memilih f_c tepat di tepi pita yang ingin diloloskan sehingga tepi itu terpotong 3 dB. Keterkaitan: memakai Bab 5 subbab C dan Bab 8 subbab D pola; aplikasi kopling subbab E; perancangan audio lengkap Bab 15 subbab B dan C.

</details>

<details>
<summary>E. Pemakaian sebagai Kopling Sinyal dan Pemblokir Komponen DC</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan fungsi ganda lolos atas sebagai kopling antar tingkat dan pemblokir komponen searah. Cakupan: fungsi pemblokir bahwa kapasitor seri meneruskan bolak-balik dan menahan searah sehingga beda potensial searah antar tingkat tidak saling mengganggu; fungsi kopling bahwa sinyal bolak-balik berpindah antar tingkat dengan pelemahan terkendali di atas f_c; konsekuensi rancangan yaitu f_c kopling wajib cukup di bawah frekuensi sinyal terendah yang ingin diteruskan agar pelemahan dan geseran fasa kecil; contoh bahwa kopling audio subbab D dengan f_c 15,9 Hz melemahkan nada 20 Hz hanya −1,9 dB; peringatan bahwa untuk sinyal persegi atau denyut yang kaya frekuensi rendah f_c terlalu tinggi mendistorsi bentuk karena komponen frekuensi rendahnya terpotong yang analisis spektralnya milik Buku 11 Bab 2; rujukan bahwa titik kerja searah tingkat penguat milik berkas Elektronika Analog; dan latihan menilai kelayakan f_c untuk tiga jenis sinyal. Kedalaman: tiga latihan penilaian dengan alasan spektral kualitatif. Notasi: istilah komponen searah dan komponen bolak-balik dipakai konsisten; pelemahan dB pada frekuensi sinyal terendah; distorsi disebut kualitatif tanpa angka Fourier. Asumsi dan batas: pagar tegas bahwa perancangan bias dan penguat tidak dibahas di buku ini; hanya peran filter pasifnya. Kesalahan umum: memakai f_c kopling 100 Hz untuk sinyal audio sehingga nada bas terpotong nyata. Keterkaitan: memakai subbab C dan D; aplikasi pembagi audio Bab 15 subbab C; spektrum sinyal persegi Buku 11 Bab 2; penguat berkas Elektronika Analog.

</details>

<details>
<summary>F. Contoh Perancangan Filter Lolos Atas dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan perancangan lolos atas utuh dengan verifikasi titik-titik kritis. Cakupan: kasus kopling antara dua tingkat dengan resistansi masukan tingkat berikut 47 kiloohm yang merangkap sebagai R filter; sinyal terendah yang wajib lolos 30 Hz dengan pelemahan maksimum 1 dB; perhitungan C dari syarat |H| ≥ 0,891 yaitu −1 dB pada 30 Hz yang memberi f_c maksimum sekitar 15,4 Hz melalui penyelesaian x/√(1 + x²) = 0,891; pemilihan C baku 220 nF sehingga f_c = 1/(2π × 220 × 10⁻⁹ × 47 × 10³) sekitar 15,4 Hz tepat di batas lalu dievaluasi ulang dengan C baku 330 nF yang memberi f_c sekitar 10,3 Hz dan pelemahan 30 Hz hanya −0,6 dB; keputusan memilih 330 nF dengan alasan margin; verifikasi fasa pada 30 Hz sekitar +19° yang dinilai kecil; dan latihan merancang kopling dengan syarat 0,5 dB. Kedalaman: satu kasus penuh enam langkah dan satu latihan. Notasi: pelemahan dB dikonversi ke |H| eksplisit; C nanofarad baku; f_c hertz tiga angka; fasa derajat. Asumsi dan batas: R filter adalah resistansi masukan tingkat berikut sehingga tidak ada pembebanan tambahan; bila ada resistor seri sumber perhitungan wajib diulang dengan pembagi. Kesalahan umum: menghitung C dari f_c = frekuensi sinyal terendah sehingga di frekuensi itu pelemahan justru 3 dB. Keterkaitan: memakai subbab C sampai E; pola keputusan margin sama dengan Bab 8 subbab F; aplikasi audio Bab 15 subbab B dan C.

</details>

</details>

<details>
<summary><strong>Bab 10: Filter Lolos Pita Pasif</strong></summary>

**Fokus bab:** Filter lolos pita dari rangkaian resonansi seri: parameter rancangan f₀, BW, Q, persamaan, dan perancangan komponen.

**Capaian bab:** Pembaca mampu menyusun H(jω) RLC seri keluaran resistor dan merancang L, C, R untuk f₀ dan BW target.

**Batas bab:** Lolos pita orde dua pasif; versi aktif dan bertingkat milik berkas Elektronika Analog dan Buku 8 tidak membahas op-amp.

<details>
<summary>A. Konstruksi Lolos Pita dari Rangkaian Resonansi Seri (menyambung Buku 7 Bab 2)</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan mengapa RLC seri dengan keluaran resistor berperilaku sebagai lolos pita. Cakupan: konstruksi yaitu R, L, dan C terseri dengan keluaran diambil pada R; mekanisme bahwa pada f₀ impedansi total minimum R sehingga arus maksimum dan tegangan keluaran R maksimum sesuai Buku 7 Bab 3; mekanisme menjauh dari f₀ yaitu reaktansi total membesar sehingga arus dan keluaran turun di kedua arah; kontras dengan lolos bawah dan atas yang hanya melemah satu arah; pernyataan bahwa pelebaran dan penyempitan pita dikendalikan Q sesuai Buku 7 Bab 6; contoh menyebut tiga titik frekuensi dan arah keluarannya; dan latihan mengurutkan besar keluaran pada lima frekuensi sekitar f₀. Kedalaman: satu latihan urutan keluaran lima frekuensi. Notasi: f₀ hertz; keluaran dinyatakan |H| relatif; arah naik-turun terhadap f₀ dinyatakan eksplisit. Asumsi dan batas: sumber tegangan ideal; impedansi sumber nyata menambah R yang menggeser Q sesuai Bab 14. Kesalahan umum: mengira keluaran pada L atau C juga lolos pita padahal keduanya memberi bentuk berbeda yang justru dipakai Bab 11. Keterkaitan: menyambung Buku 7 Bab 2 dan Bab 3; parameter rancangan subbab B; persamaan subbab C.

</details>

<details>
<summary>B. Frekuensi Tengah, Lebar Pita, dan Q sebagai Parameter Rancangan</summary>

**Brief:** Tujuan: pembaca dapat menyatakan spesifikasi lolos pita dalam tiga parameter dan hubungan antaranya. Cakupan: definisi frekuensi tengah f₀ sebagai puncak respons yang untuk Q tinggi berhimpit dengan 1/(2π√(LC)); definisi lebar pita BW = f₂ − f₁ pada titik 0,707 sesuai Buku 7 Bab 6 subbab A; hubungan BW = f₀/Q dan Q = ω₀L/R yang dikumpulkan sebagai tiga persamaan rancangan; contoh menyatakan spesifikasi f₀ = 455 kHz dan BW = 9 kHz yang memberi Q = 50,6 sama dengan angka Bab 7 Bab 15 subbab A sebagai kesinambungan; pernyataan bahwa dua cut-off memberi pita sedangkan satu cut-off pada Bab 8 dan 9 memberi setengah bidang; dan latihan menurunkan parameter ketiga dari dua yang diketahui untuk empat kasus. Kedalaman: empat latihan hubungan tiga parameter. Notasi: f₀ dan BW kilohertz atau hertz konsisten; Q tanpa satuan dua desimal; f₁ dan f₂ dari bentuk eksak Buku 7 Bab 6 subbab D bila Q rendah. Asumsi dan batas: hubungan BW = f₀/Q hampiran Q tinggi sesuai catatan Buku 7 Bab 6 subbab C; Q di bawah sekitar 5 pakai bentuk eksak. Kesalahan umum: menyamakan f₀ dengan tengah aritmetik f₁ dan f₂ pada Q rendah. Keterkaitan: memakai Buku 7 Bab 6; perancangan komponennya subbab D; contoh berangka Bab 7 Bab 15 subbab A disambung di sini.

</details>

<details>
<summary>C. Persamaan Fungsi Alih RLC Seri dengan Keluaran pada Resistor</summary>

**Brief:** Tujuan: pembaca dapat menyusun dan membaca fungsi alih lolos pita orde dua. Cakupan: penurunan H = R/(R + jωL + 1/(jωC)) dari pembagi tegangan Bab 2 subbab C; penyusunan ulang ke bentuk baku H = (jω R/L)/((jω)² + jω(R/L) + 1/(LC)) sebagai rasio polinom orde dua sesuai Bab 2 subbab D; identifikasi parameter yaitu ω₀² = 1/(LC) dan R/L = ω₀/Q dari bentuk baku; pemeriksaan di ω₀ bahwa suku imajiner penyebut hilang dan H = 1; contoh mengevaluasi |H| pada ω = 0,5 ω₀ dan 2 ω₀ untuk Q = 10 yang keduanya sekitar 0,44 dan 0,89 sebagai gambaran asimetri; dan latihan menyusun bentuk baku untuk dua set komponen. Kedalaman: dua latihan penyusunan bentuk baku dengan evaluasi dua titik. Notasi: bentuk baku ditulis dengan (jω) eksplisit; ω₀ rad/s; Q dari R/L dan ω₀ dinyatakan turunannya; |H| tiga desimal. Asumsi dan batas: penurunan untuk RLC seri ideal; rugi kumparan nyata menambah R sesuai Buku 7 Bab 10 yang prosedurnya sama dengan mengganti R total. Kesalahan umum: membaca Q dari R/L tanpa mengalikan ω₀ sehingga satuannya tidak cocok. Keterkaitan: memakai Bab 2 subbab C dan D; parameter subbab B; perancangan balik subbab D; cermin tolak pita Bab 11 subbab C.

</details>

<details>
<summary>D. Merancang R, L, dan C untuk Frekuensi Tengah dan Lebar Pita Target</summary>

**Brief:** Tujuan: pembaca dapat menjalankan perancangan tiga komponen dari spesifikasi f₀ dan BW. Cakupan: prosedur empat langkah yaitu hitung Q = f₀/BW, pilih L berdasarkan ketersediaan dan Q kumparan, hitung C = 1/(4π²f₀²L), dan hitung R = ω₀L/Q untuk mendapatkan BW yang diminta; contoh merancang f₀ = 455 kHz dan BW = 9 kHz dengan memilih L = 1 mH sehingga C sekitar 121,5 pF dibulatkan 120 pF baku dan R = 2π × 455 × 10³ × 10⁻³/50,6 sekitar 56,5 kiloohm; pemeriksaan ulang f₀ dengan C baku yaitu sekitar 458 kHz dan penilaian selisih 0,7 persen; catatan bahwa R sebesar itu praktis diwujudkan sebagai resistansi beban atau keluaran sumber bukan resistor diskrit tersendiri; dan latihan merancang dua spesifikasi f₀ dan BW berbeda. Kedalaman: dua latihan perancangan penuh dengan pembulatan baku. Notasi: L milihenry atau mikrohenry; C pikofarad; R kiloohm; f₀ dan BW kilohertz; selisih persen terhadap target. Asumsi dan batas: DCR kumparan nyata harus jauh di bawah R rancangan agar Q tercapai yang pemeriksaannya mengikuti Buku 7 Bab 10 subbab C; bila tidak, Q efektif turun dan BW melebar. Kesalahan umum: memilih L sembarang tanpa memeriksa bahwa DCR-nya sendiri sudah melampaui R rancangan. Keterkaitan: memakai subbab B dan C serta Buku 7 Bab 10; contoh lengkap berangka subbab E; verifikasi rancangan Bab 15 subbab F.

</details>

<details>
<summary>E. Contoh Perancangan Filter Lolos Pita dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan perancangan lolos pita utuh dari spesifikasi sampai verifikasi respons. Cakupan: kasus menyaring nada uji 1 kHz dengan pita 100 Hz dari campuran yang mengandung komponen 50 Hz dan 5 kHz; spesifikasi f₀ = 1 kHz dan BW = 100 Hz sehingga Q = 10; pemilihan L = 100 mH lalu C = 1/(4π² × 10⁶ × 0,1) sekitar 253 nF dibulatkan 250 nF dan f₀ nyata sekitar 1,007 kHz; perhitungan R = ω₀L/Q = 2π × 1007 × 63 = sekitar 63 ohm; verifikasi atenuasi komponen pengganggu yaitu pada 50 Hz |H| sekitar 0,094 atau −20,5 dB dan pada 5 kHz sekitar 0,48 atau −6,4 dB; temuan bahwa pengganggu 5 kHz hanya teredam 6,4 dB karena jaraknya baru setengah dekade sehingga dinilai apakah cukup untuk kebutuhan atau perlu tahap kedua yang konsep kaskadenya Bab 12; keputusan menerima dengan catatan; dan latihan memverifikasi dua frekuensi pengganggu lain. Kedalaman: satu kasus penuh tujuh langkah dengan keputusan beralasan dan satu latihan. Notasi: L milihenry; C nanofarad; R ohm; atenuasi dB per pengganggu; jarak oktaf dan dekade dinyatakan. Asumsi dan batas: simetri asimetris kurva Q = 10 diperhitungkan dengan evaluasi eksak bukan asimtot; keputusan tahap kedua hanya dirujuk ke Bab 12 tanpa dirancang di sini. Kesalahan umum: menjanjikan penolakan seragam untuk pengganggu dekat dan jauh padahal atenuasi bergantung jarak dalam satuan dekade. Keterkaitan: merangkum Bab 10; kaskade perbaikan Bab 12 subbab C; pola verifikasi eksak Bab 7 subbab E; cermin perancangan notch Bab 11 subbab D.

</details>

</details>
<details>
<summary><strong>Bab 11: Filter Tolak Pita Pasif</strong></summary>

**Fokus bab:** Filter tolak pita dan notch dari resonansi paralel: konstruksi, kedalaman notch, persamaan, dan perancangan penolak frekuensi tertentu.

**Capaian bab:** Pembaca mampu menyusun fungsi alih tolak pita, menilai kedalaman notch, dan merancang penolak frekuensi pengganggu tunggal.

**Batas bab:** Tolak pita pasif orde dua; trap daya sistem harmonisa aplikasinya Buku 11 Bab 12; notch aktif milik berkas Elektronika Analog.

<details>
<summary>A. Konstruksi Tolak Pita dari Rangkaian Resonansi Paralel (menyambung Buku 7 Bab 8)</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan konstruksi tolak pita dari tank paralel sebagai cermin lolos pita. Cakupan: konstruksi pertama yaitu tank L-C paralel disisipkan seri pada jalur sinyal sehingga pada f₀ impedansinya maksimum dan sinyal tertahan sesuai Buku 7 Bab 8 subbab B; konstruksi kedua yaitu tank dipasang paralel ke bumi pada pembagi sehingga pada f₀ keluaran terhubungkan ke jalur impedansi besar dan ditarik ke bawah; kontras dengan lolos pita Bab 10 subbab A bahwa elemen dan titik keluarannya bertukar peran; pernyataan bahwa kedua konstruksi memberi kurva berbentuk lembah di sekitar f₀; contoh menyebut aplikasi penolakan dengung yang rinciannya subbab D; dan latihan memilih konstruksi untuk tiga kebutuhan penolakan. Kedalaman: tiga latihan pilihan konstruksi dengan alasan. Notasi: f₀ hertz; konstruksi dinamai tank seri dan tank shunt konsisten; impedansi maksimum tank ohm sebagai alasan. Asumsi dan batas: tank dengan rugi nyata memiliki notch lebih dangkal sesuai subbab C; tank ideal tanpa rugi memberi notch tak hingga yang tidak fisis. Kesalahan umum: memasang tank shunt tanpa resistor seri pembatas sehingga di luar f₀ sinyal ikut terbebani berat. Keterkaitan: menyambung Buku 7 Bab 8; kedalaman notch subbab C; perancangan subbab D dan aplikasi daya Buku 11 Bab 12.

</details>

<details>
<summary>B. Notch sebagai Pelemahan Tajam pada Satu Frekuensi Sempit</summary>

**Brief:** Tujuan: pembaca dapat membedakan notch sempit dari tolak pita lebar dan memilihnya sesuai kebutuhan. Cakupan: definisi notch sebagai lembah pelemahan sangat tajam pada frekuensi tunggal dengan lebar sempit yang dikendalikan Q tinggi; definisi tolak pita sebagai lembah lebih lebar untuk menolak seluruh rentang frekuensi; hubungan bahwa keduanya satu keluarga dengan Q sebagai tombol lebar yaitu BW = f₀/Q sama seperti Bab 10 subbab B; contoh kebutuhan notch yaitu penolakan dengung 50 Hz tunggal dan contoh kebutuhan tolak pita yaitu membuang seluruh pita menengah pengganggu; pertimbangan bahwa notch sangat sempit rentan geseran f₀ komponen sehingga toleransi wajib ketat sesuai pola Buku 7 Bab 15 subbab E; dan latihan mengklasifikasikan empat kebutuhan ke notch atau tolak pita. Kedalaman: empat latihan klasifikasi dengan Q penentu. Notasi: BW hertz; Q penentu lebar dinyatakan hubungannya; istilah notch didefinisikan pada kemunculan pertama sebagai padanan takik sempit. Asumsi dan batas: klasifikasi untuk pengganggu frekuensi tunggal atau pita; pengganggu spektrum luas memerlukan kombinasi filter yang menjadi Bab 12 dan Bab 13. Kesalahan umum: memilih notch Q = 500 untuk pengganggu yang ternyata bergeser beberapa hertz sehingga penolakannya meleset. Keterkaitan: memakai Bab 10 subbab B; kerentanan toleransi Buku 7 Bab 15 subbab E; perancangan subbab D dan persamaan subbab C.

</details>

<details>
<summary>C. Persamaan Fungsi Alih dan Kedalaman Notch</summary>

**Brief:** Tujuan: pembaca dapat menyusun fungsi alih tolak pita dan menghitung kedalaman notch akibat rugi. Cakupan: penyusunan H untuk konstruksi tank shunt dengan resistor seri R₁ dan tank paralel Z_t yaitu H = Z_t/(R₁ + Z_t) memakai pembagi Bab 2 subbab C; perilaku di f₀ bahwa Z_t maksimum sehingga |H| mendekati 1 untuk konstruksi seri penyisip dan mendekati minimum untuk shunt bergantung topologi yang dinyatakan tegas per konstruksi; pernyataan kedalaman notch bahwa untuk tank ideal dengan rugi nol pelemahan di f₀ tak hingga secara teori namun dengan rugi kumparan nyata kedalaman terbatas yaitu ditentukan rasio R₁ terhadap impedansi resonansi tank R_p dari Buku 7 Bab 10 subbab C; contoh menghitung kedalaman untuk R₁ = 1 kiloohm dan R_p = 20 kiloohm yaitu |H| minimum sekitar 0,048 atau −26 dB bukan tak hingga; dan latihan menghitung kedalaman notch tiga kombinasi R₁ dan R_p. Kedalaman: tiga latihan kedalaman dengan satu pembahasan tank ideal versus nyata. Notasi: Z_t ohm kompleks; R_p kiloohm dari konversi rugi; kedalaman dB dan rasio; konstruksi dinyatakan eksplisit sebelum angka. Asumsi dan batas: contoh untuk konstruksi pembagi seri-tank shunt; konstruksi penyisip seri kedalamannya ditentukan pembebanan sisi keluaran yang prosedurnya Bab 14. Kesalahan umum: menjanjikan notch tak hingga pada rancangan padahal DCR kumparan membatasinya. Keterkaitan: memakai Buku 7 Bab 10 subbab C dan Bab 2 subbab C; perancangan subbab D; pembebanan Bab 14 subbab C.

</details>

<details>
<summary>D. Merancang Penolak Frekuensi Tertentu, misalnya Dengung 50 Hz</summary>

**Brief:** Tujuan: pembaca dapat merancang notch penolak dengung jaringan dengan komponen nyata. Cakupan: kasus menolak dengung 50 Hz pada jalur sinyal ukur dengan impedansi sumber 1 kiloohm; perhitungan f₀ = 50 Hz menuntut LC = 1/(4π² × 2500) sekitar 1,01 × 10⁻⁵; pemilihan L = 10 H sebagai induktor inti besar yang realistis untuk frekuensi rendah lalu C = 1,01 µF dibulatkan 1 µF baku dan f₀ nyata sekitar 50,3 Hz; pemeriksaan DCR kumparan induktor besar yang khas beberapa ratus ohm sehingga R_p nyata terbatas dan kedalaman notch dihitung ulang dari pola subbab C menjadi sekitar −20 dB; penilaian bahwa kedalaman itu cukup untuk mengurangi dengung 100 kali tegangan menjadi sekitar 10 kali; pertimbangan praktis bahwa induktor 10 H besar dan mahal sehingga alternatif notch aktif dirujuk ke berkas Elektronika Analog sebagai di luar buku ini; dan latihan merancang notch 150 Hz untuk harmonisa ketiga. Kedalaman: satu kasus penuh enam langkah dan satu latihan harmonisa. Notasi: L henry; C mikrofarad; DCR ohm; kedalaman dB; frekuensi harmonisa = orde × 50 Hz. Asumsi dan batas: latihan harmonisa 150 Hz hanya penolakan frekuensi tunggal pasif; analisis spektral harmonisa sistem menjadi Buku 11 dan trap daya Buku 11 Bab 12. Kesalahan umum: merancang notch 50 Hz dengan L kecil dan C raksasa tanpa memeriksa ketersediaan dan DCR-nya. Keterkaitan: memakai subbab B dan C; trap daya sistem Buku 11 Bab 12; notch aktif berkas Elektronika Analog; toleransi f₀ pola Buku 7 Bab 15 subbab E.

</details>

<details>
<summary>E. Contoh Perancangan Filter Tolak Pita dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan perancangan tolak pita lebar utuh sebagai pembanding notch sempit. Cakupan: kasus menolak pita 800 Hz sampai 1250 Hz yaitu pita pengganggu nada tengah pada jalur sinyal audio dengan sumber 10 kiloohm; spesifikasi dinyatakan sebagai f₀ tengah geometris √(800 × 1250) = 1000 Hz dan BW = 450 Hz sehingga Q = 2,2 yaitu rendah dan sengaja karena pita lebar; pemilihan konstruksi tank seri disisipkan dengan L = 100 mH lalu C = 1/(4π² × 10⁶ × 0,1) sekitar 253 nF dibulatkan 250 nF; perhitungan R total untuk Q = 2,2 yaitu R = ω₀L/Q = 628/2,2 sekitar 285 ohm yang diwujudkan DCR kumparan ditambah resistor seri; verifikasi eksak |H| pada 800 Hz dan 1250 Hz melalui bentuk baku Bab 10 subbab C pola dual yaitu keduanya sekitar 0,7 terhadap pita lolos dan di f₀ sekitar 0,09 atau −21 dB; penilaian bentuk lembah lebar yang sesuai spesifikasi; dan latihan merancang tolak pita 100 sampai 200 Hz. Kedalaman: satu kasus penuh enam langkah dan satu latihan. Notasi: f₀ tengah geometris dinyatakan rumusnya; BW hertz; Q rendah 2,2 dua desimal; |H| tiga titik verifikasi. Asumsi dan batas: Q rendah sehingga BW = f₀/Q dipakai dengan bentuk eksak verifikasi karena hampiran simetris meleset; rugi kumparan sudah termasuk dalam R total. Kesalahan umum: mengejar Q tinggi untuk spesifikasi pita lebar sehingga lembahnya terlalu sempit dan tepi spesifikasi lolos. Keterkaitan: merangkum Bab 11 dengan alat Bab 10 subbab C; kontras notch subbab B; verifikasi eksak pola Bab 7 subbab E; aplikasi audio Bab 15 subbab C.

</details>

</details>

<details>
<summary><strong>Bab 12: Orde Filter dan Kemiringan Roll-off</strong></summary>

**Fokus bab:** Hubungan orde filter dengan kemiringan roll-off dan perilaku kaskade dua filter pasif.

**Capaian bab:** Pembaca mampu menentukan orde dari topologi, menyatakan roll-off dB per dekade, dan menganalisis kaskade dengan efek pembebanan.

**Batas bab:** Kaskade pasif orde satu dan dua; filter aktif orde tinggi milik berkas Elektronika Analog sesuai batas buku.

<details>
<summary>A. Definisi Orde Filter dari Jumlah Elemen Penyimpan Energi</summary>

**Brief:** Tujuan: pembaca dapat menentukan orde filter dari topologinya. Cakupan: definisi orde sebagai jumlah elemen penyimpan energi independen yaitu L dan C yang keadaan awalnya bebas; contoh bahwa RC dan RL orde satu, RLC seri atau paralel orde dua, dan tangga LC berulang berorde sebanyak elemennya; penjelasan independen yaitu dua kapasitor yang selalu bertegangan sama dihitung satu karena tidak bebas; hubungan orde dengan pangkat tertinggi jω pada penyebut H sesuai Bab 2 subbab D; pernyataan bahwa orde menentukan jumlah titik belok maksimum pada Bode; dan latihan menentukan orde lima topologi. Kedalaman: lima latihan penentuan orde dengan alasan independensi. Notasi: orde bilangan bulat; elemen penyimpan energi L dan C dihitung eksplisit; pangkat penyebut sebagai pemeriksaan silang. Asumsi dan batas: definisi untuk rangkaian pasif linier; sumber terkendali dapat mengubah orde tampak yang analisisnya milik Buku 4 dan berkas Elektronika Analog. Kesalahan umum: menghitung semua L dan C tanpa memeriksa independensi sehingga orde tertaksir terlalu tinggi. Keterkaitan: memakai Bab 2 subbab D; roll-off per orde subbab B; kaskade sebagai penambah orde subbab C.

</details>

<details>
<summary>B. Roll-off Orde Satu −20 dB per Dekade dan Orde Dua −40 dB per Dekade</summary>

**Brief:** Tujuan: pembaca dapat menyatakan dan memakai kemiringan roll-off baku tiap orde. Cakupan: pernyataan roll-off orde satu −20 dB per dekade dari pola Bab 3 subbab E dan orde dua −40 dB per dekade sebagai kelipatannya; penjelasan bahwa tiap kutub menyumbang −20 dB per dekade di atas frekuensi belokannya sesuai Bab 6 subbab C; padanan oktaf yaitu sekitar −6 dB per oktaf untuk orde satu dan −12 dB per oktaf untuk orde dua; contoh menghitung atenuasi 2 dekade di atas f_c untuk kedua orde yaitu −40 dB melawan −80 dB; penafsiran bahwa orde dua mencapai penolakan sama dengan jarak setengahnya dalam dekade; dan latihan menghitung roll-off dan atenuasi empat kasus. Kedalaman: empat latihan dengan padanan oktaf. Notasi: roll-off dB per dekade dan dB per oktaf dinyatakan berpasangan; jarak dekade log₁₀(f/f_c); atenuasi kumulatif dB. Asumsi dan batas: kemiringan penuh baru tercapai jauh dari belokan; di sekitar f_c berlaku koreksi Bab 7 subbab B dan C. Kesalahan umum: memakai −40 dB per dekade sudah sejak f_c padahal antara belokan pertama dan kedua kemiringannya bertahap. Keterkaitan: memakai Bab 6 subbab C dan Bab 7 subbab C; perbandingan rancangan subbab E; kaskade pembentuk orde dua subbab C.

</details>

<details>
<summary>C. Mengkaskade Dua Filter Orde Satu dan Efek Saling Membebani</summary>

**Brief:** Tujuan: pembaca dapat menganalisis kaskade dua filter pasif dengan memperhitungkan saling pembebanan. Cakupan: harapan naif bahwa kaskade dua RC identik memberi −40 dB per dekade dan H total kuadrat H satuan; kenyataan bahwa tingkat kedua membebani tingkat pertama sehingga H total bukan kuadrat dan wajib dihitung dari impedansi gabungan; prosedur benar yaitu tulis satu H untuk seluruh rangkaian dengan analisis simpul atau reduksi Buku 3 Bab 9 dan Buku 4, bukan mengalikan H terpisah; contoh kuantitatif dua RC dengan R = 10 kiloohm dan C = 10 nF yang cut-off efektifnya bergeser dan gain pita tengah turun terhadap harapan kuadrat; strategi meminimalkan pembebanan yaitu buat impedansi tingkat kedua jauh lebih besar dari tingkat pertama atau pakai penyangga aktif yang dirujuk ke berkas Elektronika Analog; dan latihan menghitung H total kaskade RC-RC dengan analisis simpul. Kedalaman: satu latihan analisis simpul kaskade penuh. Notasi: H total dinyatakan fungsi jω hasil analisis; pergeseran cut-off dinyatakan persen terhadap satuan; impedansi tingkat ohm. Asumsi dan batas: kaskade pasif selalu saling membebani kecuali dirancang berimpedansi timpang; penyangga aktif solusi terbaik namun di luar batas buku. Kesalahan umum: mengalikan dua H satuan lalu melaporkan roll-off −40 dB per dekade dengan cut-off tak bergeser. Keterkaitan: memakai Bab 4 subbab D syarat kaskade dan reduksi Buku 3 Bab 9; efek umum pembebanan Bab 14; contoh perbandingan subbab E.

</details>

<details>
<summary>D. Batas Cakupan: Filter Aktif Orde Tinggi Milik Berkas Elektronika Analog</summary>

**Brief:** Tujuan: pembaca dapat mengetahui dengan tegas mengapa dan di mana pembahasan filter aktif berhenti di buku ini. Cakupan: pernyataan batas bahwa kaskade pasif orde tinggi praktis buntu karena saling pembebanan subbab C dan rugi sisip sehingga solusi nyata di industri adalah filter aktif dengan op-amp yang mengisolasi tingkat dan memberi gain; penegasan bahwa op-amp, topologi Sallen-Key, filter aktif orde tinggi, dan sintesisnya berada di berkas Elektronika Analog dan tidak dibahas di seri buku ini; apa yang tetap milik buku ini yaitu seluruh bahasa H(jω), dB, Bode, dan konsep orde yang justru dipakai berkas tersebut; contoh satu kalimat pembeda yaitu filter pasif tidak dapat memberi |H| &gt; 1 sedangkan aktif dapat; dan latihan mengklasifikasikan lima kebutuhan ke buku ini atau berkas Elektronika Analog. Kedalaman: lima latihan klasifikasi cakupan. Notasi: istilah op-amp dan Sallen-Key disebut sebagai penanda berkas tujuan tanpa rincian; |H| &gt; 1 ditulis dengan entitas &gt; sesuai konvensi. Asumsi dan batas: pagar cakupan ini mengikat seluruh buku; rujukan silang diberikan agar pembaca tahu arah lanjutnya. Kesalahan umum: mencoba merancang filter aktif di dalam cakupan buku ini sehingga melampaui batas seri. Keterkaitan: memakai Bab 2 dan Bab 4 sebagai bekal lintas berkas; pembebanan subbab C sebagai alasan batas; aplikasi pasif tetap Bab 13 dan Bab 15.

</details>

<details>
<summary>E. Contoh Perbandingan Roll-off Dua Rancangan dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat membandingkan dua rancangan penyaring melalui angka roll-off dan biaya masing-masing. Cakupan: kasus kebutuhan atenuasi sekurang-kurangnya 40 dB pada 10 kHz dari cut-off 1 kHz; rancangan pertama orde satu RC yang butuh jarak 2 dekade sehingga hanya mencapai −40 dB tepat di 100 kHz dan gagal di 10 kHz yang baru −20 dB; rancangan kedua kaskade dua RC dengan analisis simpul subbab C yang mencapai sekitar −32 dB di 10 kHz dengan pembebanan diperhitungkan dan masih kurang; rancangan ketiga RLC lolos bawah orde dua dengan Q sekitar 0,707 yang mencapai −40 dB di 10 kHz; perbandingan biaya yaitu orde dua pasif butuh induktor yang besar dan ber-DCR melawan RC yang murah; keputusan memilih orde dua RLC dengan catatan induktor atau menerima filter aktif di luar buku; dan latihan menilai satu kebutuhan atenuasi lain terhadap tiga rancangan. Kedalaman: satu latihan penilaian tiga rancangan. Notasi: atenuasi dB eksak dari rumus per rancangan; jarak dekade dinyatakan; Q orde dua 0,707 disebut sebagai respons datar maksimal tanpa puncak. Asumsi dan batas: angka kaskade memakai H gabungan hasil analisis bukan kuadrat naif; orde dua RLC dihitung dari bentuk baku Bab 10 subbab C pola dual. Kesalahan umum: membandingkan rancangan memakai asumsi kuadrat naif sehingga kaskade tampak setara RLC. Keterkaitan: merangkum subbab A sampai C; bentuk baku Bab 10 subbab C; keputusan komponen nyata Bab 15 subbab D.

</details>

</details>

<details>
<summary><strong>Bab 13: Filter Tangga (Ladder) Sederhana dan Atenuasinya</strong></summary>

**Fokus bab:** Filter tangga RC berulang: topologi, atenuasi bertingkat, efek pembebanan antarbagian, dan penerapan sebagai penapis riak pasif.

**Capaian bab:** Pembaca mampu menghitung atenuasi total filter tangga, meminimalkan saling pembebanan, dan merancang penapis riak sederhana.

**Batas bab:** Sesuai putusan verifikasi, subbab penerapan catu daya di bab ini HANYA membahas filter pasif penyaring riak; perancangan penyearah, pemilihan dioda, dan regulasi tegangan TIDAK dibahas dan milik berkas Elektronika Daya; analisis harmonisa sistem milik Buku 11.

<details>
<summary>A. Topologi Tangga RC Berulang dan Perilakunya</summary>

**Brief:** Tujuan: pembaca dapat mengenal struktur filter tangga dan perilaku umum yang membedakannya dari kaskade terpisah. Cakupan: deskripsi struktur yaitu rangkaian seri resistor dan shunt kapasitor yang diulang beberapa bagian menyerupai tangga; perilaku umum bahwa tiap bagian menambah kemiringan dan atenuasi total tumbuh lebih cepat daripada satu bagian; penegasan perbedaan mendasar dari kaskade terpisah yaitu bagian-bagian tangga saling membebani secara erat sehingga tidak dapat dihitung sebagai perkalian H bebas; pengenalan sebutan filter tangga RC dan padanan LC yang induktif untuk arus besar; contoh menyebut jumlah bagian dua dan tiga sebagai kasus yang dianalisis bab ini; dan latihan menggambar verbal struktur tangga tiga bagian beserta titik keluarannya. Kedalaman: satu latihan deskripsi struktur dengan penamaan bagian. Notasi: bagian tangga dinamai bagian 1, 2, dan 3 dari sumber; R dan C per bagian boleh berbeda nilai dinyatakan indeks; struktur verbal karena skema gambar tidak dipakai. Asumsi dan batas: tangga linier pasif; jumlah bagian lebih dari tiga mengikuti pola analisis yang sama namun aljabarnya panjang dan biasa dibantu simulasi yang disebut sebagai praktik lanjut. Kesalahan umum: menganalisis tangga sebagai kaskade H terpisah sehingga atenuasi total tertaksir jauh terlalu besar. Keterkaitan: memakai Bab 12 subbab C sebagai peringatan pembebanan; perhitungan benar subbab B; penerapan riak subbab D.

</details>

<details>
<summary>B. Menghitung Atenuasi Total melalui Fungsi Alih Bertingkat</summary>

**Brief:** Tujuan: pembaca dapat menghitung atenuasi total tangga dengan analisis rangkaian utuh. Cakupan: prosedur benar yaitu perlakukan seluruh tangga sebagai satu rangkaian dan tulis H total dengan analisis simpul berantai atau reduksi bertahap dari ujung keluaran ke sumber memakai impedansi gabungan Buku 3 Bab 9; contoh tangga dua bagian dengan R dan C sama yang H totalnya dihitung pada satu frekuensi tinggi sehingga atenuasinya mendekati −40 dB per dekade kuadratik namun dengan konstanta yang tergeser pembebanan; pemeriksaan hasil dengan menghitung impedansi masuk tiap simpul dari belakang ke depan sebagai verifikasi bertahap; pernyataan bahwa untuk frekuensi jauh di atas cut-off tiap bagian atenuasi total mendekati jumlah dB bagian sebagai limit asimtotik; contoh angka limit untuk tiga bagian yaitu −60 dB per dekade; dan latihan menghitung atenuasi tangga dua bagian pada satu frekuensi. Kedalaman: satu latihan analisis berantai penuh. Notasi: H total fungsi jω; impedansi simpul ohm dihitung dari belakang; atenuasi dB; limit asimtotik dinyatakan syaratnya. Asumsi dan batas: perhitungan eksak per frekuensi; bentuk kurva penuh digambar titik per titik mengikuti Bab 7 subbab E. Kesalahan umum: menjumlahkan dB bagian pada frekuensi dekat cut-off di mana syarat limit belum berlaku. Keterkaitan: memakai reduksi Buku 3 Bab 9 dan Bab 12 subbab C; efek pembebanan subbab C; penerapan subbab D dan contoh angka subbab E.

</details>

<details>
<summary>C. Efek Pembebanan Antarbagian dan Cara Meminimalkannya</summary>

**Brief:** Tujuan: pembaca dapat mengenali dan mengurangi saling pembebanan antarbagian tangga. Cakupan: mekanisme bahwa kapasitor shunt bagian berikut menjadi beban bagi resistor seri bagian sebelumnya sehingga tegangan simpul turun dan cut-off efektif bergeser; kuantifikasi bahwa untuk R dan C identik pergeseran dan penurunan gain tiap sambungan signifikan sesuai contoh subbab B; cara meminimalkan pertama yaitu taper impedansi yaitu buat R bagian berikut makin besar atau C makin kecil ke arah keluaran sehingga beban ringan; cara kedua yaitu menerima pembebanan dan menghitung tangga sebagai kesatuan yang justru lazim pada perancangan nyata; cara ketiga penyangga aktif antarbagian yang dirujuk ke berkas Elektronika Analog sesuai pagar Bab 12 subbab D; dan latihan menilai tiga susunan R bertangga dari sisi pembebanan. Kedalaman: tiga latihan penilaian susunan taper. Notasi: taper dinyatakan arah perubahan R dan C per bagian; pergeseran cut-off persen; penyangga disebut sebagai konsep rujukan tanpa rincian. Asumsi dan batas: taper mengurangi pembebanan namun menaikkan impedansi keluaran yang konsekuensinya Bab 14 subbab B; tidak ada solusi pasif tanpa kompromi. Kesalahan umum: memakai R dan C identik lalu menganalisis dengan H perkalian bebas sehingga hasil meleset dua arah. Keterkaitan: memakai Bab 12 subbab C dan Bab 14; taper diterapkan pada contoh subbab E; penyangga berkas Elektronika Analog.

</details>

<details>
<summary>D. Merancang Penapis Riak Catu Daya Sederhana (rujukan Buku 11 untuk harmonisa sistem)</summary>

**Brief:** Tujuan: pembaca dapat merancang penapis riak pasif sederhana pada keluaran catu daya dalam pagar cakupan yang tegas. Cakupan: pagar tegas sesuai putusan verifikasi bahwa subbab ini HANYA merancang filter pasif penyaring riak sedangkan perancangan penyearah, pemilihan dioda, dan regulasi tegangan adalah milik berkas Elektronika Daya dan tidak dibahas di sini; kasus merancang penapis tangga RC dua bagian untuk menekan riak 100 Hz pada beban 10 kiloohm dengan target atenuasi 40 dB; pemilihan f_c bagian sekitar 10 Hz melalui R = 10 kiloohm dan C = 1,6 µF per bagian dengan taper R bagian kedua 100 kiloohm dan C 160 nF agar pembebanan ringan; perhitungan atenuasi total pada 100 Hz dengan analisis subbab B yaitu sekitar −38 dB lalu penyesuaian C ke 2,2 µF sehingga target tercapai sekitar −41 dB; catatan bahwa arus beban besar membuat RC tidak efisien karena jatuh tegangan searah pada R sehingga untuk daya besar dipakai tangga LC yang tegangan searahnya hampir tak terpengaruh; rujukan bahwa riak sebagai harmonisa dan analisis spektralnya milik Buku 11 Bab 2 dan dampak sistemnya Buku 11 Bab 12; dan latihan merancang penapis LC sederhana untuk beban arus lebih besar. Kedalaman: satu latihan perancangan LC dengan alasan pemilihan. Notasi: riak hertz kelipatan frekuensi jaringan; atenuasi dB; jatuh tegangan searah pada R dinyatakan I_beban × R; L henry untuk tangga LC. Asumsi dan batas: keluaran penyearah dianggap sumber riak yang sudah ada tanpa dirancang di sini; regulasi tegangan dan pemilihan dioda tegas di luar pagar. Kesalahan umum: memilih RC untuk beban arus besar tanpa menghitung jatuh tegangan searah pada R. Keterkaitan: memakai subbab A sampai C; pagar penyearah ke berkas Elektronika Daya; harmonisa riak Buku 11 Bab 2 dan Bab 12; aplikasi penyaringan Bab 15 subbab A.

</details>

<details>
<summary>E. Contoh Perhitungan Atenuasi Filter Tangga dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan perhitungan atenuasi satu tangga nyata dan membandingkannya dengan taksiran naif. Cakupan: kasus tangga tiga bagian R = 10 kiloohm dan C = 10 nF identik dengan beban 100 kiloohm pada frekuensi uji 10 kHz; perhitungan eksak dengan reduksi dari belakang yaitu impedansi simpul ketiga sekitar 9,2 kiloohm paralel reaktansi, dilanjutkan simpul kedua dan pertama sehingga H total diperoleh; hasil eksak atenuasi sekitar −48 dB; taksiran naif tiga bagian bebas yaitu 3 × −20 dB = −60 dB sehingga taksiran meleset 12 dB karena pembebanan; pembahasan sumber selisih yaitu impedansi antar simpul yang sebanding bukan timpang; perancangan ulang cepat dengan taper R = 10, 33, 100 kiloohm yang mengurangi selisih menjadi sekitar 3 dB; dan latihan menghitung atenuasi eksak tangga dua bagian bertaper. Kedalaman: satu latihan eksak dengan pembanding naif. Notasi: impedansi simpul kiloohm; atenuasi dB eksak dan naif dibandingkan eksplisit; taper dinyatakan deret R. Asumsi dan batas: frekuensi uji tunggal; kurva penuh memerlukan sapuan perhitungan atau ukur yang menjadi Buku 12 Bab 5. Kesalahan umum: memakai taksiran naif untuk keputusan spesifikasi sehingga margin rancangan semu. Keterkaitan: merangkum Bab 13; pembebanan Bab 12 subbab C dan Bab 14; disiplin verifikasi eksak Bab 7 subbab E.

</details>

</details>

<details>
<summary><strong>Bab 14: Impedansi Masukan, Impedansi Keluaran, dan Efek Pembebanan</strong></summary>

**Fokus bab:** Dua impedansi terminal filter pasif dan konsekuensi pembebanan terhadap gain serta cut-off.

**Capaian bab:** Pembaca mampu menghitung impedansi masukan dan keluaran filter, menilai efek pembebanan, dan menerapkan syarat perpindahan sinyal yang baik.

**Batas bab:** Impedansi terminal pasif; model parameter jaringan dua pintu lengkap dan teorema perpindahan daya maksimum menjadi Buku 4 dan Buku 9.

<details>
<summary>A. Definisi Impedansi Masukan dan Cara Menghitungnya dari Terminal</summary>

**Brief:** Tujuan: pembaca dapat menghitung impedansi masukan filter dari terminal masukannya. Cakupan: definisi Z_masuk sebagai impedansi yang terlihat di terminal masukan dengan seluruh unsur rangkaian di belakangnya ikut terhitung; prosedur menghitung yaitu reduksi bertahap dari ujung keluaran ke sumber memakai gabungan seri-paralel Buku 3 Bab 7 sampai Bab 9 dengan beban terpasang termasuk di dalamnya; contoh menghitung Z_masuk filter RC lolos bawah pada frekuensi rendah yaitu mendekati R dan pada frekuensi tinggi yaitu mendekati nol karena C menghubungsingkatkan; pernyataan bahwa Z_masuk bergantung frekuensi sehingga wajib disebut pada frekuensi kerja yang dimaksud; pengaruh Z_masuk kecil terhadap sumber yaitu membebani sumber dan menurunkan tegangan yang sampai ke filter; dan latihan menghitung Z_masuk tiga filter pada dua frekuensi. Kedalaman: tiga latihan dua frekuensi dengan reduksi dinyatakan langkahnya. Notasi: Z_masuk ohm kompleks dengan sudut; reduksi dari belakang ke depan sebagai prosedur baku; frekuensi evaluasi dinyatakan eksplisit. Asumsi dan batas: perhitungan dengan beban terpasang; tanpa beban hasilnya berbeda dan keduanya wajib dibedakan dalam laporan rancangan. Kesalahan umum: menghitung Z_masuk tanpa beban lalu memakainya untuk menilai pembebanan sumber pada kondisi terpasang. Keterkaitan: memakai Buku 3 Bab 7 sampai Bab 9; impedansi pasangannya subbab B; efek pembebanan subbab C.

</details>

<details>
<summary>B. Definisi Impedansi Keluaran Filter Pasif dan Ketergantungannya pada Frekuensi</summary>

**Brief:** Tujuan: pembaca dapat menentukan impedansi keluaran filter dan memahami akibatnya bagi beban. Cakupan: definisi Z_keluar sebagai impedansi yang terlihat dari terminal keluaran ke arah filter dengan sumber masukan dinolkan yaitu sumber tegangan diganti hubung singkat dan sumber arus dibuka sesuai prosedur Buku 4; contoh menghitung Z_keluar filter RC lolos bawah yaitu gabungan paralel R dan X_C sehingga pada frekuensi rendah mendekati R dan pada frekuensi tinggi mendekati nol; contoh lolos atas yang Z_keluar-nya paralel R dengan rangkaian seri sumber dan C; pernyataan bahwa Z_keluar yang berubah terhadap frekuensi membuat pembagian tegangan ke beban juga berubah dan inilah akar pergeseran kurva akibat pembebanan; kaitan dengan taper tangga Bab 13 subbab C bahwa impedansi keluaran besar adalah harga taper; dan latihan menghitung Z_keluar tiga filter pada dua frekuensi. Kedalaman: tiga latihan dengan penolakan sumber dinyatakan prosedurnya. Notasi: Z_keluar ohm; penolakan sumber didefinisikan pada kemunculan pertama; gabungan paralel dinyatakan rumus Buku 3 Bab 8. Asumsi dan batas: prosedur linier berlaku untuk pasif; untuk rangkaian dengan sumber terkendali prosedurnya mengikuti Buku 4 Bab 8 dan Buku 9. Kesalahan umum: lupa menolkan sumber sehingga Z_keluar terhitung salah besar. Keterkaitan: memakai Buku 4 prosedur terminal dan Buku 3 Bab 8; efek pada beban subbab C; syarat perpindahan subbab D.

</details>

<details>
<summary>C. Efek Pembebanan: Pergeseran Gain dan Frekuensi Cut-off</summary>

**Brief:** Tujuan: pembaca dapat mengkuantifikasi dua efek pembebanan yaitu turunnya gain dan bergesernya cut-off. Cakupan: efek pertama gain pita lolos turun menjadi pembagi Z_keluar dengan R_beban sesuai pola Bab 8 subbab E; efek kedua cut-off bergeser karena R efektif dalam konstanta waktu berubah menjadi gabungan sumber, filter, dan beban; contoh kuantitatif terpadu filter RC R = 10 kiloohm dengan sumber berimpedansi 2 kiloohm dan beban 20 kiloohm yaitu gain pita lolos 20/(12 + 20 × 12/32) sekitar 0,86 dan f_c bergeser dari 1592 Hz menjadi sekitar 1975 Hz karena R efektif paralel turun; prosedur rancangan benar yaitu hitung ulang H lengkap dengan sumber dan beban bukan tambahkan koreksi pada H tanpa beban; pernyataan bahwa seluruh contoh berbeban di bab-bab sebelumnya mengikuti prosedur ini; dan latihan menghitung kedua efek untuk tiga kombinasi sumber dan beban. Kedalaman: tiga latihan terpadu dua efek. Notasi: R efektif ohm gabungan dinyatakan rumusnya; gain rasio dan dB; pergeseran f_c hertz dan persen. Asumsi dan batas: sumber dan beban resistif; komponen reaktif keduanya menggeser juga fasa dan wajib masuk perhitungan penuh. Kesalahan umum: mengoreksi hanya gain tanpa cut-off sehingga kurva rancangan salah bentuk. Keterkaitan: memakai Bab 8 subbab E dan subbab A-B bab ini; penerapan pada tangga Bab 13 subbab C; syarat desain subbab D.

</details>

<details>
<summary>D. Syarat Perpindahan Sinyal yang Baik antar Tingkat Rangkaian</summary>

**Brief:** Tujuan: pembaca dapat menerapkan aturan praktis impedansi untuk sambungan antar tingkat yang baik. Cakupan: aturan praktis pertama yaitu Z_keluar tingkat penggerak jauh lebih kecil dari Z_masuk tingkat berikut agar gain hampir utuh dan cut-off tak bergeser; angka pedoman rasio sekurang-kurangnya satu berbanding sepuluh sebagai titik awal yang statusnya pedoman bukan hukum; aturan kedua untuk pengukuran yaitu impedansi alat ukur wajib jauh lebih besar dari impedansi rangkaian yang diukur agar pengukuran tidak mengubah yang diukur yang rinciannya Buku 12 Bab 2; kontras dengan perpindahan daya maksimum yang justru menuntut kesamaan impedansi dan menjadi topik Buku 9 sehingga dua tujuan ini tidak boleh tertukar; contoh menilai tiga sambungan tingkat baik atau buruk menurut aturan rasio; dan latihan menilai empat sambungan. Kedalaman: empat latihan penilaian dengan aturan yang dipakai disebut. Notasi: rasio impedansi dinyatakan penggerak terhadap berikut; pedoman satu berbanding sepuluh dinyatakan sebagai aturan praktis; daya maksimum disebut sebagai tujuan berbeda. Asumsi dan batas: aturan untuk sinyal tegangan; untuk daya dan antena berlaku konjugat yang menjadi Buku 9 dan di luar buku ini. Kesalahan umum: mengejar perpindahan daya maksimum pada sambungan sinyal tegangan sehingga gain justru anjlok. Keterkaitan: memakai subbab A sampai C; kontras daya maksimum Buku 9; impedansi alat ukur Buku 12 Bab 2; penerapan pada rancangan Bab 15.

</details>

<details>
<summary>E. Contoh Perhitungan Efek Pembebanan dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyelesaikan analisis pembebanan penuh satu rantai dua filter. Cakupan: kasus filter lolos bawah RC f_c 1,6 kHz diikuti filter lolos atas RC f_c 20 Hz yang dirangkai langsung tanpa penyangga; langkah pertama menghitung Z_keluar lolos bawah pada frekuensi audio tengah 1 kHz yaitu paralel 10 kiloohm dengan X_C sekitar 15,9 kiloohm sehingga sekitar 6,1 kiloohm; langkah kedua Z_masuk lolos atas pada 1 kHz yaitu 1 kiloohm seri X_C 15,9 kiloohm sehingga sekitar 16 kiloohm; penilaian rasio 6,1 terhadap 16 yaitu sekitar 1 berbanding 2,6 yang melanggar pedoman 1 berbanding 10 sehingga sambungan buruk; perhitungan H total eksak dengan analisis simpul yang menunjukkan gain tengah sekitar 0,72 bukan hampir 1 dan kedua cut-off bergeser; rekomendasi perbaikan yaitu naikkan R lolos atas menjadi 100 kiloohm dengan C disesuaikan sehingga f_c tetap dan rasio menjadi sekitar 1 berbanding 100; dan latihan menganalisis satu rantai lain. Kedalaman: satu kasus penuh enam langkah dan satu latihan. Notasi: impedansi kiloohm pada frekuensi evaluasi dinyatakan; rasio pembebanan angka; gain eksak tiga desimal. Asumsi dan batas: evaluasi pada 1 kHz sebagai frekuensi tengah audio; analisis penuh semua frekuensi mengikuti kurva yang digambar titik per titik. Kesalahan umum: menilai sambungan hanya dari jenis filter tanpa menghitung impedansi pada frekuensi kerja. Keterkaitan: merangkum Bab 14 dengan bahan Bab 8 dan Bab 9; perbaikan menjadi pola rancangan Bab 15 subbab E; penyangga aktif dirujuk berkas Elektronika Analog.

</details>

</details>

<details>
<summary><strong>Bab 15: Aplikasi Filter Pasif: Penyaringan Riak dan Kopling Sinyal</strong></summary>

**Fokus bab:** Studi kasus aplikasi: penyaringan riak, kopling kapasitif, pembagi jalur audio, kriteria pemilihan topologi, dan verifikasi rancangan.

**Capaian bab:** Pembaca mampu merancang filter pasif untuk kebutuhan nyata, memilih topologi beralasan, dan memverifikasi rancangan titik per titik.

**Batas bab:** Aplikasi pasif dalam pagar batas buku; penguat dan penyearah milik berkas Elektronika Analog dan Elektronika Daya; analisis harmonisa milik Buku 11.

<details>
<summary>A. Menyaring Riak Penyearah dengan Filter Lolos Bawah (gambaran; analisis harmonisa milik Buku 11)</summary>

**Brief:** Tujuan: pembaca dapat merancang penyaring riak lolos bawah sebagai aplikasi dengan pagar cakupan yang jelas. Cakupan: pagar bahwa yang dirancang hanya filter pasifnya sedangkan penyearah penghasil riak milik berkas Elektronika Daya dan dekomposisi spektral riak sebagai deret harmonisa milik Buku 11 Bab 2; model kerja yaitu riak dianggap komponen sinusoidal pada kelipatan frekuensi jaringan yang amplitudonya data masukan; kasus menyaring riak 100 Hz sebesar −30 dB pada beban 47 kiloohm dengan memilih f_c = 10 Hz; perhitungan RC yaitu R = 10 kiloohm dan C = 1,59 µF dibulatkan 2,2 µF dengan f_c nyata 7,2 Hz; verifikasi atenuasi 100 Hz sekitar −22,9 dB yang kurang sehingga dinaikkan ke tangga dua bagian pola Bab 13 subbab D yang mencapai −41 dB; pemeriksaan jatuh tegangan searah pada R total untuk arus beban 1 mA yaitu sekitar 22 volt sehingga disimpulkan RC tak layak untuk beban ini dan dipilih LC; dan latihan memilih RC atau LC untuk dua arus beban. Kedalaman: dua latihan pemilihan dengan perhitungan jatuh tegangan. Notasi: riak hertz dan dB target; jatuh tegangan searah = I × R volt; L henry untuk LC; data riak sebagai masukan dinyatakan. Asumsi dan batas: amplitudo riak masukan dianggap diketahui dari pengukuran atau lembar data; perhitungan penyearahnya tegas di luar buku. Kesalahan umum: merancang RC untuk beban arus besar tanpa memeriksa jatuh tegangan searah. Keterkaitan: memakai Bab 13 subbab D dan Bab 5 subbab E; harmonisa riak Buku 11 Bab 2; penyearah berkas Elektronika Daya; kopling subbab B.

</details>

<details>
<summary>B. Kopling Antar Tingkat dengan Kapasitor Seri sebagai Lolos Atas</summary>

**Brief:** Tujuan: pembaca dapat merancang kapasitor kopling antar tingkat dengan kriteria frekuensi terendah sinyal. Cakupan: model yaitu kapasitor seri dengan resistansi masukan tingkat berikut sebagai filter lolos atas Bab 9 subbab E; kriteria rancangan yaitu f_c cukup di bawah frekuensi sinyal terendah agar pelemahan dan geseran fasa kecil dengan pedoman f_c sepersepuluh frekuensi terendah sebagai titik awal; kasus sinyal audio terendah 100 Hz pada resistansi masukan 47 kiloohm sehingga f_c target 10 Hz dan C = 1/(2π × 10 × 47 × 10³) sekitar 339 nF dibulatkan 470 nF baku; verifikasi pelemahan pada 100 Hz yaitu sekitar −0,5 dB dan fasa sekitar +5,7° yang dinilai tak terdengar untuk audio mono; pemeriksaan akibat kapasitor kopling terhadap transien penyalaan yaitu muatan awal yang disebut kualitatif dan rinciannya milik berkas transien; dan latihan merancang kopling untuk tiga pasangan frekuensi dan resistansi. Kedalaman: tiga latihan dengan verifikasi dB dan fasa. Notasi: C nanofarad atau mikrofarad baku; f_c dan frekuensi sinyal hertz; pelemahan dB; fasa derajat; pedoman sepersepuluh dinyatakan aturan praktis. Asumsi dan batas: resistansi masukan dianggap tetap terhadap frekuensi yang untuk transistor nyata tidak selalu benar dan menjadi catatan berkas Elektronika Analog. Kesalahan umum: memilih C dari harga terkecil yang tersedia lalu kehilangan nada rendah tanpa menyadari sebabnya. Keterkaitan: memakai Bab 9 subbab D sampai F; pembagi audio subbab C; verifikasi akhir subbab F.

</details>

<details>
<summary>C. Memisahkan Jalur Frekuensi pada Pembagi Sinyal Audio (gambaran; penguat milik Elektronika Analog)</summary>

**Brief:** Tujuan: pembaca dapat menjelaskan prinsip pembagi jalur frekuensi pasif dan merancang titik pisahnya. Cakupan: pagar bahwa penguat tiap jalur dan rancangan pengeras suara lengkap milik berkas Elektronika Analog dan berkas terkait sedangkan buku ini membahas filter pembaginya; prinsip yaitu satu sumber audio dipecah oleh lolos bawah untuk jalur nada rendah dan lolos atas untuk jalur nada tinggi dengan titik pisah frekuensi tunggal; kasus titik pisah 3 kHz dengan beban resistif pengganti 8 ohm per jalur; perhitungan L dan C untuk orde dua sederhana yaitu L = R/(2π × 3000) sekitar 424 µH dan C = 1/(2π × 3000 × 8) sekitar 6,6 µF; catatan bahwa beban pengeras suara nyata tidak resistif rata terhadap frekuensi sehingga titik pisah bergeser dan rancangan sejati memerlukan impedansi terukur yang statusnya perlu verifikasi per unit; pernyataan bahwa pembagi daya besar memakai induktor inti udara berarus besar yang rugi DCR-nya wajib masuk hitungan sesuai Buku 3 Bab 14; dan latihan menghitung L dan C untuk dua titik pisah lain. Kedalaman: dua latihan dengan catatan beban nyata. Notasi: titik pisah hertz; L mikrohenry atau milihenry; C mikrofarad; R beban ohm. Asumsi dan batas: beban resistif 8 ohm sebagai penyederhanaan pedagogis yang dinyatakan eksplisit; respons pengeras suara dan akustik di luar cakupan seri. Kesalahan umum: merancang pembagi dari rumus beban resistif lalu memasang pada pengeras suara nyata tanpa mengukur impedansinya. Keterkaitan: memakai Bab 8 dan Bab 9; model elemen nyata Buku 3 Bab 14; penguat dan akustik berkas Elektronika Analog; verifikasi subbab F.

</details>

<details>
<summary>D. Kriteria Memilih Topologi Filter untuk Kebutuhan Tertentu</summary>

**Brief:** Tujuan: pembaca dapat memakai kriteria pemilihan topologi sebagai pohon keputusan rancangan. Cakupan: kriteria berurutan yang disajikan senarai karena tabel dilarang yaitu pertama tentukan wilayah frekuensi yang ingin dilewatkan atau ditolak, kedua tentukan kemiringan roll-off yang dibutuhkan dari jarak dan atenuasi spesifikasi sesuai Bab 12 subbab E, ketiga periksa arus dan tegangan kerja karena daya besar menuntut LC dan sinyal kecil cukup RC, keempat periksa impedansi sumber dan beban untuk efek pembebanan Bab 14, dan kelima pilih orde dan topologi lalu verifikasi eksak; contoh penerapan kriteria pada tiga kebutuhan yaitu riak catu daya, kopling audio, dan penolak dengung yang masing-masing menunjuk LC tangga, RC lolos atas, dan notch; pernyataan bahwa kebutuhan gain atau cut-off sangat tajam mengarah ke filter aktif di luar buku; dan latihan menjalankan kriteria untuk empat kebutuhan. Kedalaman: empat latihan pohon keputusan dengan hasil topologi. Notasi: lima kriteria dinyatakan berurutan dan dirujuk babnya masing-masing; hasil pemilihan dinyatakan nama topologi. Asumsi dan batas: kriteria untuk pasif; bila langkah keempat gagal berulang kali karena pembebanan maka solusi penyangga aktif dirujuk ke berkas Elektronika Analog. Kesalahan umum: memulai dari topologi favorit baru mencari pembenaran spesifikasi. Keterkaitan: merangkum Bab 8 sampai Bab 14; penerapan pada kasus buku ini subbab A sampai C; studi kasus penuh subbab E.

</details>

<details>
<summary>E. Contoh Perancangan Aplikasi Filter dengan Angka Nyata</summary>

**Brief:** Tujuan: pembaca dapat menyaksikan satu perancangan aplikasi utuh yang menjalankan seluruh kriteria subbab D. Cakupan: kasus menyaring keluaran sensor suhu yang sinyalnya di bawah 5 Hz sementara derau jala 50 Hz dan harmonisanya mengganggu dengan sumber sensor 100 kiloohm dan beban pengukur 1 megaohm; kriteria pertama wilayah lolos bawah 5 Hz dengan penolakan 50 Hz; kriteria kedua atenuasi 50 Hz diminta 40 dB sehingga jarak satu dekade menuntut orde dua; kriteria ketiga arus mikroampere sehingga RC layak tanpa LC besar; kriteria keempat sumber 100 kiloohm sudah menjadi R filter dan beban 1 megaohm memenuhi rasio pembebanan baik; perancangan yaitu dua bagian RC dengan R = 100 kiloohm sumber dan C bagian pertama 33 nF serta bagian kedua dengan R tambahan 100 kiloohm dan C 33 nF yang f_c-nya sekitar 48 Hz lalu dianalisis eksak; hasil analisis simpul atenuasi 50 Hz sekitar −17 dB yang gagal karena f_c terlalu tinggi lalu dirancang ulang dengan f_c = 5 Hz memakai C = 330 nF sehingga atenuasi 50 Hz eksak sekitar −39 dB dan diputuskan cukup dengan margin spesifikasi 40 dB dinyatakan belum penuh serta dicatat perlu tahap ketiga atau revisi spesifikasi; dan latihan meneruskan rancangan ke tahap ketiga. Kedalaman: satu kasus penuh dengan iterasi gagal-rancang ulang dan satu latihan. Notasi: frekuensi sinyal dan derau hertz; C nanofarad; atenuasi dB eksak; putusan margin dinyatakan jujur. Asumsi dan batas: derau 50 Hz dimodelkan sinusoidal tunggal; harmonisa dan derau lebar pita penanganannya Buku 11 Bab 2. Kesalahan umum: menerima hasil iterasi pertama tanpa verifikasi eksak sehingga spesifikasi 40 dB diklaim palsu. Keterkaitan: merangkum Bab 5, Bab 12, Bab 13, dan Bab 14; verifikasi lengkapnya subbab F; pengukuran prototipe Buku 12 Bab 5 dan Bab 11.

</details>

<details>
<summary>F. Verifikasi Rancangan melalui Perhitungan Titik Respons Frekuensi</summary>

**Brief:** Tujuan: pembaca dapat menyusun laporan verifikasi rancangan filter sebagai penutup studi kasus. Cakupan: prosedur verifikasi lima titik baku yaitu 0,1 kali f_c, f_c, frekuensi spesifikasi, 10 kali f_c, dan satu titik jauh; penerapan pada rancangan subbab E yaitu titik 0,5 Hz gain sekitar −0,2 dB, 5 Hz sekitar −3 dB, 50 Hz sekitar −39 dB memenuhi atau tidak spesifikasi dinilai eksplisit, 500 Hz sekitar −79 dB, dan 5 kHz sekitar −119 dB; penyusunan kesimpulan verifikasi yang menyatakan status lulus, lulus dengan catatan, atau gagal beserta butir yang perlu verifikasi seperti toleransi kapasitor dan impedansi beban nyata; penegasan bahwa verifikasi hitung wajib dilanjutkan verifikasi ukur pada prototipe dengan prosedur Bab 1 subbab E dan alat Buku 12; kebiasaan mendokumentasikan asumsi dan angka mengikuti pola Buku 7 Bab 15 subbab F; dan latihan menyusun laporan verifikasi untuk rancangan subbab C pembagi audio. Kedalaman: satu latihan laporan verifikasi lima titik. Notasi: titik verifikasi dinyatakan rasio terhadap f_c; gain dB per titik; status putusan tiga nilai baku; butir perlu verifikasi ditandai eksplisit. Asumsi dan batas: verifikasi hitung memakai komponen ideal bernilai baku; selisih ukur-akibat toleransi menjadi bagian laporan sebagai butir terbuka. Kesalahan umum: menulis laporan lulus tanpa melampirkan angka titik sehingga putusan tak tertelusur. Keterkaitan: merangkum Bab 15 dan seluruh buku; pola dokumentasi Buku 7 Bab 15 subbab F; pengukuran Buku 12; buku ini ditutup simpulan setelah subbab ini.

</details>

</details>

**Simpulan buku:** Respons frekuensi rangkaian pasif dijelaskan lengkap oleh fungsi alih H(jω) yang memuat magnitudo sebagai rasio amplitudo dan fasa sebagai pergeseran sudut. Bahasa desibel mengubah perkalian menjadi penjumlahan dan patokan −3 dB menyatukan titik cut-off dengan titik setengah daya resonansi. Diagram Bode menyajikan kurva melalui asimtot lurus −20 dB per dekade tiap kutub dengan koreksi 3 dB di titik belok, dan setiap gambar wajib diverifikasi dengan perhitungan titik per titik. Empat filter pasif dasar lahir dari dua elemen penyimpan energi: lolos bawah dan lolos atas orde satu dari RC atau RL, lolos pita dari resonansi seri, dan tolak pita dari resonansi paralel, masing-masing dengan prosedur rancangan dari spesifikasi frekuensi. Orde filter menentukan kemiringan roll-off, namun kaskade dan tangga pasif saling membebani sehingga analisisnya wajib sebagai rangkaian utuh, dan batas ini pula yang memisahkan wilayah buku ini dari filter aktif milik berkas Elektronika Analog. Impedansi masukan dan keluaran menjelaskan seluruh efek pembebanan dan menuntun syarat sambungan antar tingkat. Seluruh alat ini berujung pada aplikasi nyata penyaringan riak, kopling sinyal, dan pembagi jalur frekuensi yang rancangannya ditutup dengan verifikasi eksak dan dokumentasi asumsi. Buku 9 akan membawa analisis rangkaian ke kawasan frekuensi dengan alat transformasi yang lebih umum.

</details>
