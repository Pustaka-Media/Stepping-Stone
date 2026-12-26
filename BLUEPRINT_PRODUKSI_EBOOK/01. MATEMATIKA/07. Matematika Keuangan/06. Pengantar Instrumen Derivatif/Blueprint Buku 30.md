<h1>Pengantar Black-Scholes: Rumus dan Delta Hedging</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> pengantar Black-Scholes - rumus sebagai hasil pakai, delta hedging secara kualitatif, dan bahan input volatilitas; kalkulus stokastik serta penurunan PDE opsi menjadi milik jenjang lanjut, model binomial menjadi milik Buku 29, strategi beserta paritas menjadi milik Buku 27 dan Buku 28, metode numerik simulasi menjadi milik jenjang lanjut di luar cakupan repo ini.</p>

<details>
<summary><h2>Bab 1: Gagasan model waktu kontinu dan asumsi Black-Scholes</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara pandang waktu kontinu dan asumsi yang mendasari model Black-Scholes. Pembaca akan mengenali lima masukan model serta memahami bahwa hasil rumus bergantung pada seberapa sesuai asumsi tersebut dengan kondisi pasar.</p>

<details>
<summary><h3>A. Dari pohon binomial rapat menuju harga kontinu</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan hubungan intuitif antara model harga bertahap dan model waktu kontinu. Fokusnya adalah gagasan limit, bukan penurunan matematis.</p>
<h4>Tujuan</h4>
<p>Memahami bahwa model waktu kontinu dapat dipandang sebagai pendekatan ketika interval perubahan harga dalam suatu model bertahap dibuat semakin rapat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam model bertahap, harga saham hanya berubah pada waktu-waktu tertentu.</li>
<li>Pohon binomial menggambarkan kemungkinan harga naik atau turun pada setiap langkah.</li>
<li>Ketika jumlah langkah meningkat dan panjang tiap langkah mengecil, kerangka bertahap dapat mendekati kerangka waktu kontinu.</li>
<li>Black-Scholes menggunakan kerangka waktu kontinu untuk menghasilkan rumus harga opsi dalam kondisi tertentu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><em>S</em> menyatakan harga saham saat ini, <em>T</em> waktu hingga jatuh tempo dalam tahun, dan <em>N</em> jumlah langkah waktu pada model bertahap. Dalam pendekatan limit, jumlah langkah bertambah sementara panjang setiap langkah menyusut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gagasan limit dapat ditulis secara konseptual sebagai \(N \to \infty\) dan \(\Delta t = T/N \to 0\). Notasi ini menyatakan arah pendekatan, bukan prosedur untuk menghitung harga opsi secara langsung. Rumus Black-Scholes merupakan hasil pakai dalam kerangka model kontinu; penurunan matematisnya berada di luar cakupan buku ini.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika masa hingga jatuh tempo adalah \(T=1\) tahun dan suatu model memakai \(N=12\) langkah, panjang setiap langkah adalah \(\Delta t=1/12\) tahun. Jika langkah ditambah menjadi \(N=252\), panjangnya menjadi \(\Delta t=1/252\) tahun. <strong>Jawaban:</strong> Langkah model menjadi lebih rapat, tetapi contoh ini sendiri belum menghitung harga opsi atau membuktikan konvergensi. <strong>Latihan inti:</strong> Hitung \(\Delta t\) untuk \(T=0{,}5\) tahun dan \(N=126\) langkah, lalu jelaskan arti hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas model binomial sebagai metode penetapan harga, pemilihan parameter pohon, atau prosedur konvergensi. Model binomial dibahas dalam Buku 29. Kalkulus stokastik dan penurunan persamaan diferensial parsial opsi termasuk jenjang lanjut.</p>
<h4>Keterkaitan</h4>
<p>Hull memperkenalkan model harga opsi dan kerangka Black-Scholes dalam pembahasan derivatif [S1]. Bab ini menggunakan intuisi waktu kontinu sebagai jembatan menuju pengenalan rumus, bukan sebagai pengganti pembahasan model binomial di Buku 29.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap model kontinu berarti harga saham berubah secara mulus dan dapat diketahui setiap saat.</li>
<li>Mengira penambahan langkah pada pohon dengan sendirinya membuat semua asumsi pasar menjadi benar.</li>
<li>Menyamakan gagasan limit dengan metode numerik simulasi, yang berada di luar cakupan buku ini.</li>
</ul>
</details>

<details>
<summary><h3>B. Asumsi pasar efisien, tanpa dividen, dan tanpa arbitrase</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan sejumlah asumsi penyederhanaan yang membantu menjelaskan konteks pemakaian rumus Black-Scholes. Asumsi tersebut perlu dibaca sebagai kondisi model, bukan sebagai gambaran sempurna semua pasar.</p>
<h4>Tujuan</h4>
<p>Mengenali peran asumsi pasar efisien, saham tanpa dividen, dan tidak adanya arbitrase dalam kerangka dasar Black-Scholes.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pasar yang efisien dalam konteks model berarti informasi yang relevan tercermin dalam harga tanpa peluang keuntungan bebas risiko yang bertahan.</li>
<li>Asumsi tanpa dividen menyederhanakan hubungan antara harga saham dan opsi selama masa kontrak.</li>
<li>Asumsi tanpa arbitrase menyatakan bahwa tidak tersedia strategi yang menghasilkan keuntungan pasti tanpa risiko dan tanpa modal bersih.</li>
<li>Asumsi lain yang lazim dalam kerangka dasar mencakup suku bunga dan volatilitas yang konstan selama umur opsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><em>r</em> adalah suku bunga bebas risiko majemuk kontinu dalam model, sedangkan <em>q</em> dapat menyatakan tingkat imbal hasil dividen kontinu dalam model yang diperluas. Untuk saham tanpa dividen, digunakan \(q=0\). Istilah “bebas arbitrase” merujuk pada tidak adanya peluang arbitrase dalam kerangka asumsi model.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam rumus dasar untuk opsi atas saham tanpa dividen, suku bunga bebas risiko masuk melalui faktor diskonto \(e^{-rT}\), sementara tidak ada pengurang dividen. Rumus ini tidak menjamin bahwa pasar nyata selalu efisien atau bebas arbitrase; ia menunjukkan harga model di bawah asumsi yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika \(r=0{,}05\) per tahun dan \(T=1\) tahun, faktor diskonto kontinu adalah \(e^{-rT}=e^{-0{,}05}\approx0{,}95123\). <strong>Jawaban:</strong> Nilai satu unit mata uang yang diterima setahun lagi setara dengan sekitar \(0{,}95123\) unit saat ini menurut tingkat diskonto tersebut. <strong>Latihan inti:</strong> Hitung faktor diskonto untuk \(r=0{,}04\) dan \(T=0{,}5\) tahun, lalu jelaskan mengapa faktor itu tidak menyatakan harga opsi dengan sendirinya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas pembuktian teorema arbitrase, pembentukan strategi, atau paritas opsi. Strategi dan paritas menjadi materi Buku 27 dan Buku 28. Saham yang membayar dividen memerlukan penyesuaian model dan bukan kasus dasar tanpa dividen.</p>
<h4>Keterkaitan</h4>
<p>Hull membahas asumsi dan penggunaan model Black-Scholes dalam konteks pasar derivatif [S1]. McDonald juga menguraikan kerangka penetapan harga derivatif dan hubungan asumsi model dengan pasar [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap istilah pasar efisien berarti harga selalu benar atau tidak pernah berubah tajam.</li>
<li>Menganggap “tanpa arbitrase” berarti semua investasi aman atau menghasilkan keuntungan.</li>
<li>Menerapkan rumus dasar tanpa dividen pada saham yang membayar dividen tanpa mempertimbangkan penyesuaian yang sesuai.</li>
<li>Menganggap suku bunga dan volatilitas konstan sebagai fakta pasar, bukan asumsi model.</li>
</ul>
</details>

<details>
<summary><h3>C. Distribusi lognormal harga saham sebagai kerangka kerja</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan gagasan bahwa model Black-Scholes menggambarkan harga saham sebagai besaran positif dengan distribusi lognormal pada waktu mendatang. Penjelasan berfokus pada makna dan implikasi dasar, tanpa kalkulus stokastik.</p>
<h4>Tujuan</h4>
<p>Memahami mengapa distribusi lognormal digunakan untuk menggambarkan harga saham dalam kerangka Black-Scholes serta membedakannya dari distribusi perubahan harga yang normal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Harga saham tidak dapat bernilai negatif dalam kerangka model dasar.</li>
<li>Logaritma rasio harga pada dua waktu menjadi pusat kerangka distribusi model.</li>
<li>Distribusi lognormal memiliki rentang nilai positif dan dapat memiliki kemencengan ke kanan.</li>
<li>Volatilitas mengatur tingkat penyebaran hasil harga yang mungkin menurut model.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><em>S</em> adalah harga saham saat ini dan \(S_T\) adalah harga saham pada waktu jatuh tempo <em>T</em>. Dalam model dasar, \(S_T\) berdistribusi lognormal, sehingga \(\ln(S_T)\) memiliki distribusi normal dalam kerangka asumsi model. \(\ln\) menyatakan logaritma natural.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara umum, distribusi lognormal berarti \(\ln(S_T)\) mengikuti suatu distribusi normal, sedangkan \(S_T\) tetap positif. Rumus ini menyatakan jenis distribusi, bukan ramalan pasti harga pada jatuh tempo. Rincian proses acak yang mendasarinya dan penurunan model berada di luar cakupan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika harga saham berubah dari 100 menjadi 110, rasio harganya adalah \(110/100=1{,}1\), dan logaritma natural rasionya adalah \(\ln(1{,}1)\approx0{,}09531\). <strong>Jawaban:</strong> Perubahan logaritmiknya sekitar \(0{,}09531\); angka ini menggambarkan perubahan relatif pada skala logaritmik, bukan prediksi bahwa harga akan mencapai 110. <strong>Latihan inti:</strong> Untuk perubahan harga dari 100 menjadi 90, hitung rasio harga dan logaritma natural rasionya, lalu bandingkan tanda hasilnya dengan contoh.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak mengajarkan distribusi probabilitas secara mendalam, kalkulus stokastik, atau derivasi distribusi harga saham. Simulasi distribusi dan metode numerik termasuk jenjang lanjut di luar cakupan repo ini.</p>
<h4>Keterkaitan</h4>
<p>Hull menjelaskan kerangka distribusi harga saham yang digunakan dalam model Black-Scholes [S1]. McDonald memberikan landasan tambahan mengenai model harga aset dan distribusi dalam pasar derivatif [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengatakan harga saham berdistribusi normal ketika kerangka Black-Scholes dasar menggunakan distribusi lognormal untuk harga.</li>
<li>Menyimpulkan bahwa harga pada masa mendatang pasti mengikuti satu nilai yang ditentukan model.</li>
<li>Mengartikan volatilitas sebagai arah perubahan harga; volatilitas menggambarkan penyebaran, bukan arah.</li>
</ul>
</details>

<details>
<summary><h3>D. Daftar lima masukan utama model Black-Scholes</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan lima masukan yang diperlukan untuk rumus dasar harga opsi beli Eropa atas saham tanpa dividen. Pembaca diajak membedakan data pasar yang diamati dari asumsi atau estimasi yang dimasukkan ke model.</p>
<h4>Tujuan</h4>
<p>Mengenali lima masukan utama dan memahami fungsi masing-masing sebelum menggunakan rumus Black-Scholes sebagai hasil pakai.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>S</em>: harga saham saat ini.</li>
<li><em>K</em>: harga pelaksanaan opsi.</li>
<li><em>T</em>: waktu hingga jatuh tempo, dinyatakan dalam tahun.</li>
<li><em>r</em>: suku bunga bebas risiko yang sesuai dengan jangka waktu opsi, dinyatakan dengan konvensi majemuk kontinu.</li>
<li><em>σ</em>: volatilitas tahunan harga saham, dinyatakan sebagai desimal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(N(x)\) menyatakan fungsi distribusi kumulatif normal baku pada nilai <em>x</em>. Harga opsi beli Eropa dinyatakan dengan <em>c</em>. Rumus dasar mengasumsikan tidak ada dividen selama umur opsi; dividen bukan masukan keenam dalam daftar lima masukan untuk bentuk dasar ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung \(d_1=[\ln(S/K)+(r+\sigma^2/2)T]/(\sigma\sqrt{T})\) dan \(d_2=d_1-\sigma\sqrt{T}\). Kemudian hitung \(c=S N(d_1)-K e^{-rT}N(d_2)\). Gunakan satuan yang konsisten: suku bunga dan volatilitas tahunan, waktu dalam tahun, serta tingkat volatilitas dalam bentuk desimal. Ini adalah rumus hasil pakai, bukan penurunan matematis.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk \(S=100\), \(K=100\), \(T=1\), \(r=0{,}05\), dan \(\sigma=0{,}20\), diperoleh \(d_1=0{,}35\) dan \(d_2=0{,}15\). Dengan \(N(0{,}35)\approx0{,}63683\) dan \(N(0{,}15)\approx0{,}55962\), harga opsi beli adalah sekitar \(100(0{,}63683)-100e^{-0{,}05}(0{,}55962)=10{,}45\). <strong>Jawaban:</strong> Harga model opsi beli Eropa sekitar 10,45 satuan mata uang per saham. <strong>Latihan inti:</strong> Sebutkan lima masukan pada contoh dan jelaskan masukan mana yang biasanya perlu diestimasi, bukan sekadar dibaca langsung dari harga saham.</p>
<h4>Batas Cakupan</h4>
<p>Rumus yang ditampilkan berlaku untuk opsi beli Eropa atas saham tanpa dividen dalam asumsi Black-Scholes dasar. Perluasan untuk dividen, opsi jenis lain, maupun penurunan rumus tidak menjadi fokus subbab ini. Metode numerik simulasi berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Rumus dan masukan Black-Scholes dibahas dalam literatur derivatif, termasuk Hull [S1] dan McDonald [S2]. Konsep nilai waktu dan bunga dapat dikaitkan dengan landasan teori bunga dalam Kellison [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Memasukkan volatilitas 20 alih-alih \(0{,}20\) ketika volatilitas dinyatakan sebagai desimal.</li>
<li>Mencampur satuan waktu, misalnya memasukkan \(T\) dalam bulan tanpa mengubahnya menjadi tahun.</li>
<li>Menggunakan suku bunga dengan konvensi yang tidak sesuai dengan konvensi rumus.</li>
<li>Menganggap harga model pasti sama dengan harga transaksi pasar.</li>
</ul>
</details>

<details>
<summary><h3>E. Kapan asumsi dasar perlu diwaspadai pada praktik pasar</h3></summary>
<p><strong>Brief:</strong> Subbab ini mengajak pembaca menilai batas penggunaan model dasar dalam praktik. Tujuannya bukan menolak model, melainkan mengenali keadaan ketika asumsi dan masukan perlu diperiksa dengan lebih cermat.</p>
<h4>Tujuan</h4>
<p>Mengenali kondisi pasar yang dapat membuat hasil Black-Scholes dasar berbeda dari harga atau risiko yang diamati dalam praktik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Volatilitas yang diasumsikan konstan dapat berbeda dari volatilitas yang berubah menurut waktu atau kondisi pasar.</li>
<li>Harga opsi pasar dapat menunjukkan volatilitas tersirat yang berbeda untuk harga pelaksanaan atau jatuh tempo yang berlainan.</li>
<li>Dividen, biaya transaksi, selisih harga beli dan jual, serta keterbatasan perdagangan dapat menyulitkan penerapan asumsi ideal.</li>
<li>Guncangan pasar dan perubahan likuiditas dapat membuat masukan model tidak stabil.</li>
<li>Delta hedging bergantung pada penyesuaian posisi dan tidak menghapus seluruh risiko dalam praktik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><em>Volatilitas historis</em> diestimasi dari perubahan harga masa lalu. <em>Volatilitas tersirat</em> adalah nilai volatilitas yang membuat harga model sesuai dengan harga opsi pasar, dengan masukan model lain dianggap diketahui. Keduanya merupakan bahan untuk analisis, bukan jaminan atas volatilitas yang akan terjadi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara kualitatif, evaluasi model dapat dilakukan dengan memeriksa kualitas dan kesesuaian lima masukan, membandingkan hasil model dengan harga pasar, serta meninjau apakah asumsi tanpa dividen dan volatilitas konstan cukup masuk akal untuk kasus yang dinilai. Delta hedging adalah pendekatan pengelolaan risiko yang menyesuaikan posisi saham terhadap perubahan sensitivitas harga opsi; pendekatan ini tidak menjamin risiko nol dan bukan strategi yang dibahas secara operasional dalam bab ini.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan dua estimasi volatilitas untuk saham yang sama adalah 20% dan 30% per tahun. Dalam rumus dasar, keduanya harus dimasukkan sebagai \(0{,}20\) dan \(0{,}30\), bukan sebagai 20 dan 30. <strong>Jawaban:</strong> Perbedaan masukan tersebut menunjukkan bahwa estimasi volatilitas dapat menjadi sumber perbedaan hasil model; contoh ini tidak menetapkan besarnya perubahan harga opsi. <strong>Latihan inti:</strong> Sebutkan dua alasan mengapa volatilitas historis dan volatilitas tersirat dapat berbeda, lalu jelaskan mengapa kedua angka itu tidak menjamin volatilitas masa depan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas penyusunan strategi opsi, paritas, atau prosedur hedging terperinci. Strategi dan paritas menjadi materi Buku 27 dan Buku 28. Model binomial menjadi materi Buku 29. Metode simulasi numerik serta pembahasan lanjutan tentang kalkulus stokastik dan penurunan PDE berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Hull membahas penggunaan model opsi dan keterbatasan asumsi dalam konteks pasar derivatif [S1]. McDonald membahas penetapan harga derivatif serta variasi asumsi dan masukan yang relevan dalam praktik [S2]. Untuk konsep nilai waktu yang terkait dengan tingkat bunga, pembaca dapat merujuk Kellison [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap hasil model sebagai harga pasar yang pasti atau sebagai rekomendasi transaksi.</li>
<li>Menganggap volatilitas historis atau tersirat sebagai prediksi yang terjamin.</li>
<li>Menganggap delta hedging menghilangkan semua risiko tanpa biaya atau kebutuhan penyesuaian.</li>
<li>Mengabaikan dividen dan friksi pasar ketika menafsirkan hasil model dasar.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 2: Rumus harga opsi beli Eropa Black-Scholes</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan rumus Black-Scholes untuk opsi beli Eropa atas saham tanpa dividen, cara menghitung dan membaca komponennya, serta pemeriksaan kewajaran hasil. Semua contoh menggunakan satuan waktu yang konsisten dan menganggap parameter diketahui.</p>

<details>
<summary><h3>A. Bentuk tertutup rumus opsi beli dan arti suku N(d1) serta N(d2)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyajikan rumus harga opsi beli Eropa Black-Scholes dan menjelaskan peran dua nilai fungsi distribusi normal kumulatif standar di dalamnya.</p>
<h4>Tujuan</h4>
<p>Memahami bentuk tertutup rumus dan membedakan arti \(N(d_1)\) dari \(N(d_2)\), tanpa menurunkan rumus melalui kalkulus stokastik atau persamaan diferensial parsial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus untuk opsi beli Eropa atas saham tanpa dividen.</li>
<li>Arti harga saham, harga kesepakatan, suku bunga bebas risiko, volatilitas, dan waktu hingga jatuh tempo.</li>
<li>Fungsi distribusi normal kumulatif standar.</li>
<li>Perbedaan peran \(N(d_1)\) dan \(N(d_2)\).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(S_0\) adalah harga saham saat ini, \(K\) harga kesepakatan, \(r\) suku bunga bebas risiko majemuk kontinu, \(\sigma\) volatilitas tahunan, dan \(T\) waktu hingga jatuh tempo dalam tahun. Harga opsi beli Eropa dinyatakan sebagai \(C_0\). Fungsi \(N(x)\) adalah probabilitas kumulatif distribusi normal standar hingga nilai \(x\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk saham tanpa dividen, rumus Black-Scholes adalah:</p>
<p>\[
C_0=S_0N(d_1)-Ke^{-rT}N(d_2)
\]</p>
<p>dengan:</p>
<p>\[
d_1=\frac{\ln(S_0/K)+(r+\sigma^2/2)T}{\sigma\sqrt{T}},
\qquad
d_2=d_1-\sigma\sqrt{T}
\]</p>
<p>Suku \(N(d_1)\) berkaitan dengan delta opsi beli dalam model ini, yakni \( \Delta=N(d_1)\). Suku \(N(d_2)\) adalah probabilitas risiko-netral bahwa opsi berakhir dalam keadaan bernilai positif, berdasarkan asumsi model. Nilai itu bukan ramalan probabilitas dunia nyata bahwa harga saham akan melampaui \(K\).</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\) tahun. Diperoleh \(d_1=0{,}35\), \(d_2=0{,}15\), \(N(d_1)\approx0{,}6368\), dan \(N(d_2)\approx0{,}5596\). <strong>Jawaban:</strong> \(C_0\approx100(0{,}6368)-100e^{-0{,}05}(0{,}5596)\approx10{,}45\). <strong>Latihan inti:</strong> Jelaskan mengapa \(N(d_1)\) dan \(N(d_2)\) tidak boleh dipertukarkan dalam rumus harga.</p>
<h4>Batas Cakupan</h4>
<p>Rumus ini dibahas sebagai alat hitung untuk opsi beli Eropa atas saham tanpa dividen. Penurunan rumus, kalkulus stokastik, dan penurunan persamaan diferensial parsial dibahas pada jenjang lanjut. Opsi dengan dividen dan produk yang lebih kompleks berada di luar cakupan contoh ini.</p>
<h4>Keterkaitan</h4>
<p>Rumus dan interpretasi komponennya dibahas dalam literatur pasar derivatif, termasuk Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap \(N(d_2)\) sebagai probabilitas dunia nyata tanpa kualifikasi.</li>
<li>Menghilangkan faktor pendiskontoan \(e^{-rT}\) pada harga kesepakatan.</li>
<li>Menggunakan rumus opsi beli untuk opsi jual tanpa penyesuaian.</li>
</ul>
</details>

<details>
<summary><h3>B. Menghitung d1 dan d2 langkah demi langkah dengan disiplin satuan</h3></summary>
<p><strong>Brief:</strong> Subbab ini memberi prosedur penghitungan \(d_1\) dan \(d_2\), dengan perhatian khusus pada satuan waktu, tingkat bunga, dan volatilitas.</p>
<h4>Tujuan</h4>
<p>Menghitung \(d_1\) dan \(d_2\) secara konsisten serta mengenali bagaimana ketidakcocokan satuan dapat mengubah hasil harga opsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengubahan sisa waktu menjadi tahun.</li>
<li>Penyamaan basis tahunan untuk \(r\) dan \(\sigma\).</li>
<li>Urutan menghitung logaritma, suku varians, \(d_1\), dan \(d_2\).</li>
<li>Pemeriksaan hubungan \(d_1-d_2=\sigma\sqrt{T}\).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volatilitas \(\sigma\) dinyatakan sebagai simpangan baku tahunan, bukan varians. Karena itu, \(\sigma^2\) adalah varians tahunan. Jika jatuh tempo tinggal enam bulan, gunakan \(T=0{,}5\) tahun, bukan \(T=6\).</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Nyatakan sisa waktu dalam tahun sesuai konvensi yang digunakan.</li>
<li>Pastikan suku bunga kontinu dan volatilitas sama-sama berbasis tahunan.</li>
<li>Hitung \(\ln(S_0/K)\) dan \((r+\sigma^2/2)T\).</li>
<li>Jumlahkan kedua suku, lalu bagi dengan \(\sigma\sqrt{T}\) untuk memperoleh \(d_1\).</li>
<li>Hitung \(d_2=d_1-\sigma\sqrt{T}\).</li>
</ol>
<p>Besaran \(d_1\) dan \(d_2\) tidak berdimensi. Jika data suku bunga menggunakan konvensi pemajemukan berbeda, jangan langsung mencampurnya dengan rumus yang mengasumsikan pemajemukan kontinu.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan \(S_0=100\), \(K=95\), \(r=0{,}04\) per tahun, \(\sigma=0{,}25\) per tahun, dan waktu tiga bulan, sehingga \(T=0{,}25\). Maka \(\ln(100/95)\approx0{,}05129\), \((0{,}04+0{,}25^2/2)(0{,}25)=0{,}01781\), dan \(\sigma\sqrt{T}=0{,}125\). <strong>Jawaban:</strong> \(d_1\approx0{,}5528\) dan \(d_2\approx0{,}4278\). <strong>Latihan inti:</strong> Hitung kembali kedua nilai tersebut jika waktu jatuh tempo ditulis dalam hari, lalu nyatakan konvensi jumlah hari yang dipakai.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur mengasumsikan parameter tetap selama umur opsi dan masukan yang sudah disesuaikan dengan konvensi model. Pemodelan volatilitas yang berubah-ubah dan pengolahan kurva suku bunga tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Penggunaan parameter, konvensi waktu, dan rumus harga opsi dibahas dalam teks derivatif seperti Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Memasukkan tiga bulan sebagai \(T=3\), bukan sebagai bagian dari satu tahun.</li>
<li>Memasukkan varians sebagai volatilitas, atau sebaliknya.</li>
<li>Menghitung \(d_2\) dengan tanda yang salah; selalu berlaku \(d_2=d_1-\sigma\sqrt{T}\).</li>
<li>Mencampur tingkat bunga dengan basis waktu yang tidak konsisten.</li>
</ul>
</details>

<details>
<summary><h3>C. Membaca tabel fungsi distribusi normal kumulatif standar</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan cara memperoleh \(N(d_1)\) dan \(N(d_2)\) dari tabel normal standar serta cara menangani nilai yang berada di antara entri tabel.</p>
<h4>Tujuan</h4>
<p>Membaca tabel distribusi normal kumulatif secara benar dan menggunakan nilainya untuk melanjutkan penghitungan harga opsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna luas kumulatif di sebelah kiri suatu nilai.</li>
<li>Penempatan tanda desimal dalam pencarian baris dan kolom tabel.</li>
<li>Penggunaan simetri distribusi normal.</li>
<li>Pembulatan dan interpolasi sederhana.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika \(Z\) berdistribusi normal standar, maka \(N(x)=P(Z\leq x)\). Nilai fungsi berada di antara nol dan satu. Tabel dapat menyajikan probabilitas kumulatif dari sisi kiri atau luas dari nol hingga \(x\); pembaca perlu memeriksa keterangan tabel sebelum menggunakannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tabel kumulatif sisi kiri, cari \(x\) pada baris dan kolom yang sesuai. Sebagai contoh, \(0{,}35\) biasanya ditemukan dengan baris \(0{,}3\) dan kolom \(0{,}05\). Untuk nilai negatif, gunakan simetri:</p>
<p>\[
N(-x)=1-N(x)
\]</p>
<p>Jika tabel memberi nilai hanya pada dua angka desimal, pembulatan atau interpolasi dapat digunakan, tetapi hasil harga opsi sebaiknya tidak dilaporkan dengan ketelitian melebihi ketelitian input.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Tabel normal standar memberikan \(N(0{,}35)\approx0{,}6368\) dan \(N(0{,}15)\approx0{,}5596\). <strong>Jawaban:</strong> Untuk \(d_1=0{,}35\) dan \(d_2=0{,}15\), gunakan masing-masing nilai tersebut pada dua suku rumus Black-Scholes. Di samping itu, \(N(-0{,}35)\approx1-0{,}6368=0{,}3632\). <strong>Latihan inti:</strong> Gunakan tabel yang tersedia untuk mencari \(N(0{,}42)\), lalu tentukan \(N(-0{,}42)\) dengan simetri.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya adalah penggunaan tabel untuk rumus harga, bukan pembahasan teori distribusi secara mendalam. Algoritme komputasi fungsi normal dan metode simulasi numerik berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Distribusi normal dan penggunaannya dalam penilaian derivatif dibahas dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Membaca tabel luas dari nol hingga \(x\) seolah-olah tabel itu memberi probabilitas kumulatif dari sisi kiri.</li>
<li>Mengabaikan tanda negatif pada \(d_1\) atau \(d_2\).</li>
<li>Menganggap probabilitas kumulatif sama dengan kepadatan normal.</li>
<li>Melaporkan hasil dengan terlalu banyak angka desimal setelah memakai tabel terbatas.</li>
</ul>
</details>

<details>
<summary><h3>D. Intuisi ekonomi harga opsi beli sebagai saham dikurangi pinjaman</h3></summary>
<p><strong>Brief:</strong> Subbab ini memberikan cara membaca rumus sebagai nilai saham yang dibobot, dikurangi nilai kini harga kesepakatan yang juga dibobot.</p>
<h4>Tujuan</h4>
<p>Membangun intuisi ekonomi mengenai dua komponen dalam harga opsi beli Black-Scholes, tanpa mengembangkan strategi perdagangan atau hubungan paritas opsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Suku \(S_0N(d_1)\) sebagai komponen saham tertimbang dalam rumus.</li>
<li>Suku \(Ke^{-rT}N(d_2)\) sebagai komponen harga kesepakatan yang didiskontokan dan tertimbang.</li>
<li>Perbedaan antara nilai kini harga kesepakatan dan harga kesepakatan saat jatuh tempo.</li>
<li>Peran asumsi model pada interpretasi ekonomi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai \(Ke^{-rT}\) adalah nilai kini dari jumlah \(K\) yang dibayar pada waktu jatuh tempo, dengan asumsi suku bunga bebas risiko kontinu \(r\) konstan. Dua suku dalam rumus bukan transaksi pinjaman dan pembelian saham yang berdiri sendiri, melainkan komponen matematis dari harga model.</p>
<h4>Rumus &amp; prosedur</h4>
<p>\[
C_0=\underbrace{S_0N(d_1)}_{\text{komponen saham tertimbang}}
-\underbrace{Ke^{-rT}N(d_2)}_{\text{komponen kesepakatan tertimbang}}
\]</p>
<p>Secara intuitif, opsi beli memberi hak membeli saham pada \(K\) saat jatuh tempo. Rumus menyeimbangkan nilai saham yang relevan dalam model dengan biaya kesepakatan yang didiskontokan. Ungkapan “saham dikurangi pinjaman” hanya merupakan intuisi ringkas untuk membaca dua suku tersebut, bukan resep strategi perdagangan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk \(S_0=100\), \(K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\), komponen pertama sekitar \(100(0{,}6368)=63{,}68\). Komponen kedua sekitar \(100e^{-0{,}05}(0{,}5596)=53{,}23\). <strong>Jawaban:</strong> Selisihnya sekitar \(10{,}45\), yaitu harga opsi model. <strong>Latihan inti:</strong> Terangkan mengapa komponen kedua memakai \(Ke^{-rT}\), bukan \(K\).</p>
<h4>Batas Cakupan</h4>
<p>Penjelasan ini hanya membantu membaca rumus. Strategi opsi, konstruksi portofolio, dan paritas opsi merupakan materi Buku 27 dan Buku 28. Model binomial merupakan materi Buku 29.</p>
<h4>Keterkaitan</h4>
<p>Interpretasi rumus harga dan komponennya sejalan dengan pembahasan pasar derivatif dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap komponen rumus secara otomatis sebagai instruksi transaksi.</li>
<li>Menyebut \(Ke^{-rT}\) sebagai harga kesepakatan pada tanggal jatuh tempo; itu adalah nilai kininya.</li>
<li>Mengabaikan bobot \(N(d_1)\) dan \(N(d_2)\) saat menjelaskan selisih kedua komponen.</li>
</ul>
</details>

<details>
<summary><h3>E. Verifikasi batas bawah dan batas atas harga opsi beli</h3></summary>
<p><strong>Brief:</strong> Subbab ini menunjukkan pemeriksaan batas sederhana yang dapat digunakan untuk menilai apakah hasil perhitungan harga opsi beli masuk akal.</p>
<h4>Tujuan</h4>
<p>Memeriksa bahwa harga hasil rumus memenuhi batas bawah dan batas atas dasar untuk opsi beli Eropa atas saham tanpa dividen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas bawah yang berasal dari nilai kini keuntungan bersih yang dijamin oleh hubungan pembayaran.</li>
<li>Batas atas berupa harga saham saat ini.</li>
<li>Pengaruh suku bunga positif terhadap nilai kini harga kesepakatan.</li>
<li>Penggunaan batas sebagai pemeriksaan, bukan sebagai pengganti rumus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Harga opsi beli \(C_0\) adalah harga saat ini untuk hak membeli satu unit saham pada harga kesepakatan \(K\) saat jatuh tempo. Untuk opsi Eropa pada saham tanpa dividen, batas standar yang digunakan di sini mengasumsikan \(r\geq0\), \(T\geq0\), dan tidak adanya friksi pasar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas bawah dan batas atas adalah:</p>
<p>\[
\max(S_0-Ke^{-rT},0)\leq C_0\leq S_0
\]</p>
<p>Langkah pemeriksaan: hitung \(Ke^{-rT}\), ambil nilai terbesar antara \(S_0-Ke^{-rT}\) dan nol untuk batas bawah, lalu pastikan harga opsi berada di antara batas bawah dan \(S_0\). Ketidaksesuaian dapat menandakan kesalahan input, satuan, atau penghitungan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(K=110\), \(r=0{,}05\), dan \(T=1\). Nilai kini harga kesepakatan adalah \(110e^{-0{,}05}\approx104{,}64\), sehingga batas bawahnya \(\max(100-104{,}64,0)=0\), dan batas atasnya \(100\). <strong>Jawaban:</strong> Harga opsi yang memenuhi batas harus berada antara \(0\) dan \(100\), termasuk kedua batas. <strong>Latihan inti:</strong> Periksa batas untuk \(S_0=120\), \(K=100\), \(r=0{,}04\), dan \(T=0{,}5\).</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini berlaku pada kerangka yang dinyatakan, yaitu opsi beli Eropa atas saham tanpa dividen dengan suku bunga nonnegatif. Perluasan batas untuk aset dengan dividen atau asumsi pasar lain tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Batas harga opsi dan penilaian derivatif dibahas dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menggunakan \(K\) sebagai pengganti nilai kini \(Ke^{-rT}\) pada batas bawah.</li>
<li>Mengira batas bawah selalu positif; jika opsi berada jauh di luar uang, batas bawah dapat nol.</li>
<li>Menganggap batas sebagai harga tepat, bukan rentang pemeriksaan.</li>
</ul>
</details>

<details>
<summary><h3>F. Contoh terhitung harga opsi beli saham tanpa dividen</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkai penghitungan parameter, pembacaan fungsi normal, penerapan rumus, dan verifikasi batas dalam satu contoh utuh.</p>
<h4>Tujuan</h4>
<p>Menghitung harga opsi beli Eropa saham tanpa dividen dari awal hingga pemeriksaan hasil, dengan menyajikan pembulatan secara transparan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mencatat data dan satuan.</li>
<li>Menghitung \(d_1\) dan \(d_2\).</li>
<li>Mencari \(N(d_1)\) dan \(N(d_2)\).</li>
<li>Memasukkan nilai ke rumus lalu memeriksa batas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan \(S_0=100\) satuan mata uang per saham, \(K=100\) satuan mata uang per saham, \(r=0{,}05\) per tahun dengan pemajemukan kontinu, \(\sigma=0{,}20\) per tahun, dan \(T=1\) tahun. Harga opsi dihitung per saham.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Hitung \(d_1=[\ln(100/100)+(0{,}05+0{,}20^2/2)(1)]/(0{,}20\sqrt{1})=0{,}35\).</li>
<li>Hitung \(d_2=0{,}35-0{,}20\sqrt{1}=0{,}15\).</li>
<li>Gunakan \(N(0{,}35)\approx0{,}6368\) dan \(N(0{,}15)\approx0{,}5596\).</li>
<li>Masukkan nilai ke rumus \(C_0=S_0N(d_1)-Ke^{-rT}N(d_2)\).</li>
<li>Bandingkan hasil dengan batas bawah \(\max(S_0-Ke^{-rT},0)\) dan batas atas \(S_0\).</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan data di atas, \(C_0=100(0{,}6368)-100e^{-0{,}05}(0{,}5596)\). Karena \(e^{-0{,}05}\approx0{,}95123\), hasilnya sekitar \(63{,}68-53{,}23=10{,}45\). <strong>Jawaban:</strong> Harga model opsi beli adalah sekitar \(10{,}45\) satuan mata uang per saham. Batas bawahnya \(\max(100-95{,}12,0)\approx4{,}88\), sedangkan batas atasnya \(100\), sehingga hasil memenuhi batas. <strong>Latihan inti:</strong> Ulangi prosedur untuk \(S_0=105\), \(K=100\), \(r=0{,}03\), \(\sigma=0{,}25\), dan \(T=0{,}5\) tahun.</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini adalah penilaian berdasarkan parameter yang diberikan, bukan rekomendasi investasi atau ramalan harga. Tidak mencakup dividen, biaya transaksi, metode numerik simulasi, atau penyesuaian volatilitas sepanjang waktu. Metode simulasi numerik termasuk materi jenjang lanjut di luar cakupan repo ini.</p>
<h4>Keterkaitan</h4>
<p>Penerapan rumus Black-Scholes pada opsi dan interpretasi hasil berkaitan dengan pembahasan Hull [S1] serta McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Membulatkan \(d_1\) dan \(d_2\) terlalu dini sehingga harga akhir berubah.</li>
<li>Keliru memakai \(T\) dalam satuan bulan atau hari tanpa mengubahnya menjadi tahun.</li>
<li>Menggunakan tabel normal yang tidak sesuai dengan definisi kumulatif yang dibutuhkan.</li>
<li>Tidak memeriksa hasil terhadap batas harga dasar.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 3: Rumus harga opsi jual Eropa Black-Scholes</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan rumus Black-Scholes untuk opsi jual Eropa, cara membaca notasinya, dan pemeriksaan hasil dengan paritas put-call. Contoh menggunakan opsi atas saham tanpa dividen dan tidak mencakup penurunan matematis model.</p>

<details>
<summary><h3>A. Bentuk tertutup rumus opsi jual menggunakan N(-d1) dan N(-d2)</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan rumus harga opsi jual Eropa Black-Scholes dan arti setiap masukannya. Rumus disajikan sebagai alat hitung, bukan sebagai hasil penurunan matematis.</p>
<h4>Tujuan</h4>
<p>Setelah mempelajari bagian ini, pembaca dapat mengenali rumus harga opsi jual Eropa, menentukan nilai \(d_1\) dan \(d_2\), serta membedakan komponen harga yang berkaitan dengan saham dan harga pelaksanaan.</p>
<h4>Poin bahasan</h4>
<p>Rumus menggabungkan harga saham saat ini, harga pelaksanaan, waktu hingga jatuh tempo, tingkat bunga bebas risiko, dan volatilitas. Untuk saham tanpa dividen, harga opsi jual Eropa adalah \(p=Ke^{-rT}N(-d_2)-SN(-d_1)\).</p>
<h4>Definisi &amp; notasi</h4>
<p>\(p\) adalah harga opsi jual Eropa; \(S\) adalah harga saham saat ini; \(K\) adalah harga pelaksanaan; \(T\) adalah waktu hingga jatuh tempo dalam tahun; \(r\) adalah tingkat bunga bebas risiko majemuk kontinu; \(\sigma\) adalah volatilitas tahunan; dan \(N(x)\) adalah fungsi distribusi kumulatif normal baku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung \(d_1=\frac{\ln(S/K)+(r+\frac{1}{2}\sigma^2)T}{\sigma\sqrt{T}}\) dan \(d_2=d_1-\sigma\sqrt{T}\). Setelah itu, hitung \(N(-d_1)\) dan \(N(-d_2)\), lalu masukkan hasilnya ke rumus \(p=Ke^{-rT}N(-d_2)-SN(-d_1)\). Rumus ini mengasumsikan saham tidak membayar dividen selama masa opsi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S=100\), \(K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\) tahun. Diperoleh \(d_1=0{,}35\), \(d_2=0{,}15\), \(N(-d_1)\approx0{,}3632\), dan \(N(-d_2)\approx0{,}4404\). <strong>Jawaban:</strong> \(p\approx100e^{-0{,}05}(0{,}4404)-100(0{,}3632)\approx5{,}57\). <strong>Latihan inti:</strong> Ulangi perhitungan dengan volatilitas \(0{,}25\), sementara masukan lainnya tetap.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menurunkan persamaan Black-Scholes dari kalkulus stokastik atau persamaan diferensial parsial. Model saham dengan dividen kontinu dan metode numerik simulasi juga tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Rumus dan asumsi model Black-Scholes untuk opsi dibahas dalam [S1] dan [S2]. Pembahasan tingkat bunga dan nilai waktu uang dapat dilengkapi dengan [S4].</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah menukar \(d_1\) dengan \(d_2\), menghilangkan faktor diskonto \(e^{-rT}\), atau memakai waktu dalam hari tanpa mengubahnya menjadi tahun secara konsisten.</p>
</details>

<details>
<summary><h3>B. Keterkaitan simetri distribusi normal N(-x) = 1 - N(x)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan hubungan antara peluang normal baku di sisi kiri dan kanan nol. Identitas tersebut membantu memeriksa nilai fungsi distribusi yang digunakan dalam rumus opsi jual.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengubah \(N(-x)\) menjadi \(1-N(x)\) dan menggunakan hubungan itu untuk memeriksa perhitungan probabilitas pada rumus Black-Scholes.</p>
<h4>Poin bahasan</h4>
<p>Distribusi normal baku simetris terhadap nol. Karena itu, luas di sebelah kiri \(-x\) sama dengan luas di sebelah kanan \(x\), untuk setiap bilangan real \(x\).</p>
<h4>Definisi &amp; notasi</h4>
<p>\(N(x)\) menyatakan peluang kumulatif normal baku hingga titik \(x\), yaitu \(N(x)=P(Z\leq x)\), dengan \(Z\) berdistribusi normal baku. Simetri distribusi menghasilkan identitas \(N(-x)=1-N(x)\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika tabel atau kalkulator hanya menyediakan \(N(x)\) untuk \(x\) positif, cari nilai tersebut lalu hitung komplemennya: \(N(-x)=1-N(x)\). Sebagai contoh, jika \(N(0{,}35)\approx0{,}6368\), maka \(N(-0{,}35)\approx1-0{,}6368=0{,}3632\).</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk \(x=0{,}15\), nilai \(N(0{,}15)\approx0{,}5596\). <strong>Jawaban:</strong> \(N(-0{,}15)=1-0{,}5596\approx0{,}4404\). <strong>Latihan inti:</strong> Gunakan nilai \(N(0{,}35)\approx0{,}6368\) untuk memperoleh \(N(-0{,}35)\).</p>
<h4>Batas Cakupan</h4>
<p>Identitas ini berlaku untuk distribusi normal baku dan bukan metode untuk menghitung seluruh kemungkinan distribusi hasil investasi. Pembahasan distribusi selain normal tidak termasuk dalam subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Fungsi distribusi normal dalam rumus opsi dan penggunaannya pada model Black-Scholes dibahas dalam [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan \(N(-x)\) dengan \(-N(x)\). Nilai fungsi distribusi merupakan peluang antara nol dan satu, sedangkan identitas yang benar menggunakan komplemen \(1-N(x)\).</p>
</details>

<details>
<summary><h3>C. Pemeriksaan silang harga opsi jual lewat paritas put-call (rujuk Buku 27)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menunjukkan cara memeriksa harga opsi jual dengan paritas put-call untuk opsi Eropa. Pembahasan strategi dan uraian lengkap paritas menjadi materi Buku 27.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan hubungan paritas put-call sebagai pemeriksaan silang atas hasil rumus Black-Scholes untuk opsi jual.</p>
<h4>Poin bahasan</h4>
<p>Untuk opsi Eropa atas saham tanpa dividen, dengan harga pelaksanaan dan jatuh tempo yang sama, harga opsi beli dan opsi jual terkait melalui nilai saham dan nilai kini harga pelaksanaan. Kedua cara hitung seharusnya memberikan hasil yang konsisten, selain selisih pembulatan.</p>
<h4>Definisi &amp; notasi</h4>
<p>\(c\) adalah harga opsi beli Eropa dan \(p\) adalah harga opsi jual Eropa. \(S\), \(K\), \(r\), dan \(T\) memiliki arti yang sama seperti pada Subbab A. Paritasnya adalah \(c-p=S-Ke^{-rT}\), atau \(p=c-S+Ke^{-rT}\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa hasil, gunakan harga opsi beli yang sesuai, kemudian hitung \(p=c-S+Ke^{-rT}\). Pastikan opsi beli dan opsi jual memiliki saham acuan, harga pelaksanaan, dan tanggal jatuh tempo yang sama serta asumsi tanpa dividen yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan \(S=100\), \(K=100\), \(r=0{,}05\), \(T=1\), dan harga opsi beli Black-Scholes \(c\approx10{,}4506\), nilai kini harga pelaksanaan adalah \(Ke^{-rT}\approx95{,}1229\). <strong>Jawaban:</strong> \(p\approx10{,}4506-100+95{,}1229=5{,}5735\), yang konsisten dengan hasil rumus opsi jual setelah pembulatan. <strong>Latihan inti:</strong> Periksa hasil jika harga opsi beli yang digunakan adalah \(10{,}45\), dengan masukan lainnya tetap.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini menggunakan paritas hanya sebagai pemeriksaan silang. Penjelasan strategi yang membentuk paritas dan pembahasan lanjutannya menjadi cakupan Buku 27, sedangkan strategi opsi lainnya berada di luar bab ini.</p>
<h4>Keterkaitan</h4>
<p>Hubungan put-call dan asumsi yang mendasarinya dibahas dalam [S1] dan [S2]. Untuk urutan pembelajaran dalam seri ini, pembahasan lengkap dirujuk ke Buku 27.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang umum adalah membandingkan opsi dengan harga pelaksanaan atau jatuh tempo berbeda, menggunakan harga pelaksanaan tanpa diskonto, atau mencampur harga opsi yang mengacu pada asumsi dividen berbeda.</p>
</details>

<details>
<summary><h3>D. Mengapa opsi jual Eropa dapat bernilai di bawah nilai intrinsiknya</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan nilai intrinsik dari harga opsi jual Eropa. Perbedaan utamanya berkaitan dengan hak pelaksanaan yang hanya dapat digunakan pada tanggal jatuh tempo.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa harga opsi jual Eropa bisa lebih rendah daripada nilai intrinsik \(K-S\) ketika opsi berada dalam kondisi in-the-money sebelum jatuh tempo.</p>
<h4>Poin bahasan</h4>
<p>Nilai intrinsik \(K-S\) menggambarkan selisih jika opsi dapat dilaksanakan saat itu juga. Pemegang opsi jual Eropa tidak memiliki hak untuk melaksanakannya sebelum jatuh tempo. Untuk suku bunga positif, harga pelaksanaan yang baru diterima pada masa mendatang memiliki nilai kini yang lebih rendah daripada \(K\).</p>
<h4>Definisi &amp; notasi</h4>
<p>Nilai intrinsik opsi jual pada saat ini adalah \(\max(K-S,0)\). Harga opsi jual Eropa adalah nilai pasar opsi dengan pelaksanaan hanya pada jatuh tempo. Untuk saham tanpa dividen dan \(r\geq0\), batas bawahnya adalah \(\max(Ke^{-rT}-S,0)\), yang dapat lebih rendah daripada \(\max(K-S,0)\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan nilai intrinsik \(\max(K-S,0)\) dengan nilai kini harga pelaksanaan \(Ke^{-rT}\). Jika \(S\lt K\) dan \(r\gt0\), maka \(Ke^{-rT}\lt K\). Oleh sebab itu, harga opsi jual Eropa yang memenuhi batas bawah model tidak harus mencapai nilai intrinsik saat ini.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan \(S=80\), \(K=100\), \(r=0{,}05\), dan \(T=1\). Nilai intrinsiknya adalah \(100-80=20\), sedangkan \(Ke^{-rT}\approx95{,}12\), sehingga batas bawahnya sekitar \(95{,}12-80=15{,}12\). <strong>Jawaban:</strong> Batas bawah sekitar \(15{,}12\) lebih rendah daripada nilai intrinsik \(20\); hal ini konsisten dengan hak pelaksanaan opsi Eropa yang baru tersedia saat jatuh tempo. <strong>Latihan inti:</strong> Bandingkan nilai intrinsik dan batas bawah jika \(S=90\), dengan \(K\), \(r\), dan \(T\) tetap.</p>
<h4>Batas Cakupan</h4>
<p>Penjelasan ini bersifat konseptual dan menggunakan asumsi saham tanpa dividen serta tingkat bunga nonnegatif. Pembahasan kebijakan pelaksanaan dan strategi opsi tidak termasuk dalam cakupan subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Batas harga opsi dan faktor nilai waktu dibahas dalam [S1] dan [S2]. Konsep nilai kini pembayaran mendatang juga berkaitan dengan prinsip nilai waktu uang dalam [S4].</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap nilai intrinsik sebagai batas bawah wajib bagi harga setiap opsi Eropa. Nilai intrinsik menunjukkan hasil pelaksanaan seketika, sedangkan opsi Eropa tidak dapat dilaksanakan sebelum tanggal jatuh tempo.</p>
</details>

<details>
<summary><h3>E. Contoh terhitung harga opsi jual saham tanpa dividen</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum penerapan rumus pada satu contoh saham tanpa dividen. Contoh menggunakan masukan yang sama dengan Subbab A agar hasilnya dapat diperiksa melalui simetri normal dan paritas put-call.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun perhitungan harga opsi jual Eropa secara berurutan, dari masukan model hingga pembulatan hasil akhir.</p>
<h4>Poin bahasan</h4>
<p>Prosedur mencakup pemeriksaan satuan masukan, penghitungan \(d_1\) dan \(d_2\), pencarian nilai distribusi normal, penerapan diskonto, dan pemeriksaan kewajaran hasil. Harga yang diperoleh merupakan hasil model berdasarkan asumsi masukan, bukan jaminan harga transaksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan \(S=100\), \(K=100\), \(r=0{,}05\) per tahun, \(\sigma=0{,}20\) per tahun, dan \(T=1\) tahun. Saham diasumsikan tidak membayar dividen; \(p\) adalah harga opsi jual Eropa yang hendak dihitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama, hitung \(d_1=0{,}35\) dan \(d_2=0{,}15\). Selanjutnya gunakan \(N(-d_1)\approx0{,}3632\), \(N(-d_2)\approx0{,}4404\), dan \(e^{-0{,}05}\approx0{,}9512\). Terakhir, masukkan nilai tersebut ke \(p=Ke^{-rT}N(-d_2)-SN(-d_1)\).</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan masukan di atas, \(p\approx100(0{,}9512)(0{,}4404)-100(0{,}3632)\). <strong>Jawaban:</strong> Harga opsi jual Eropa sekitar \(5{,}57\) per saham, dengan perbedaan kecil bergantung pada ketelitian angka fungsi normal yang digunakan. <strong>Latihan inti:</strong> Hitung kembali harga opsi jika \(K=105\), sementara \(S=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\).</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini tidak menghitung volatilitas dari data pasar dan tidak membahas simulasi, metode numerik, atau penurunan rumus. Penggunaan harga pasar aktual memerlukan pemeriksaan asumsi dan kualitas input secara terpisah.</p>
<h4>Keterkaitan</h4>
<p>Contoh penerapan model opsi dan pembahasan inputnya dapat dibandingkan dengan [S1] dan [S2]. Konsep diskonto yang digunakan juga terkait dengan [S4].</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah membulatkan \(d_1\) dan \(d_2\) terlalu awal, mencampur persentase dengan desimal, atau menganggap hasil per saham otomatis sama dengan nilai kontrak tanpa memperhitungkan pengali kontrak.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Peran volatilitas historis dan volatilitas tersirat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membaca volatilitas historis dan volatilitas tersirat sebagai bahan input dalam pengantar Black-Scholes. Fokusnya adalah pengukuran dan interpretasi dasar, bukan penurunan model atau strategi perdagangan.</p>

<details>
<summary><h3>A. Volatilitas sebagai simpangan baku tahunan log-return</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami volatilitas sebagai ukuran sebaran log-return dan membedakan simpangan baku per periode dari volatilitas tahunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Log-return mengukur perubahan harga secara logaritmik.</li>
<li>Volatilitas historis dihitung dari sebaran log-return selama suatu jendela pengamatan.</li>
<li>Hasil pengukuran bergantung pada frekuensi data dan panjang jendela yang dipilih.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika harga aset pada waktu ke-\(t\) adalah \(S_t\), log-return antara dua pengamatan berurutan didefinisikan sebagai \(r_t=\ln(S_t/S_{t-1})\). Simpangan baku sampel log-return adalah \(s_r\). Jika data harian memiliki \(m\) pengamatan per tahun, estimasi volatilitas tahunan yang lazim digunakan adalah \(\sigma_{\text{tahunan}}=s_r\sqrt{m}\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk \(n\) log-return, hitung rata-rata \(\bar r=(1/n)\sum_{i=1}^{n}r_i\), lalu simpangan baku sampel \(s_r=\sqrt{\sum_{i=1}^{n}(r_i-\bar r)^2/(n-1)}\). Kalikan hasilnya dengan akar jumlah periode pengamatan dalam setahun untuk memperoleh estimasi tahunan. Konvensi umum untuk data harian adalah \(m=252\), tetapi jumlah ini merupakan asumsi kalender pasar, bukan konstanta universal.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Harga aset berubah dari 100 menjadi 102, lalu menjadi 99. Dua log-return-nya adalah \(\ln(102/100)\approx0{,}019803\) dan \(\ln(99/102)\approx-0{,}029853\). Simpangan baku sampelnya sekitar \(0{,}03511\), atau 3,511% per periode. <strong>Jawaban:</strong> Jika kedua return itu dianggap sebagai data harian dan digunakan 252 hari per tahun, estimasi tahunan adalah \(0{,}03511\sqrt{252}\approx0{,}5574\), atau 55,74%. Angka tersebut hanya ilustrasi dari sampel yang sangat kecil, bukan estimasi yang andal. <strong>Latihan inti:</strong> Hitung log-return dari harga 50 menjadi 51, lalu jelaskan mengapa satu return saja belum cukup untuk menghitung simpangan baku sampel.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas kalkulus stokastik, proses harga kontinu, atau penurunan persamaan diferensial parsial Black-Scholes. Estimasi volatilitas historis disajikan sebagai pengukuran statistik dasar.</p>
<h4>Keterkaitan</h4>
<p>Volatilitas merupakan salah satu input penting dalam penilaian opsi Black-Scholes, sedangkan definisi dan penggunaan parameter model dibahas dalam literatur derivatif seperti Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap simpangan baku return harian sudah merupakan volatilitas tahunan.</li>
<li>Mencampur return sederhana dengan log-return tanpa menyebutkan pilihan tersebut.</li>
<li>Menganggap hasil dari sampel pendek sebagai gambaran pasti volatilitas masa depan.</li>
</ul>
</details>

<details>
<summary><h3>B. Konversi volatilitas harian, mingguan, dan bulanan ke basis tahunan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi volatilitas yang dihitung pada frekuensi harian, mingguan, atau bulanan ke basis tahunan menggunakan asumsi penskalaan yang konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konversi umum menggunakan akar dari jumlah periode dalam setahun.</li>
<li>Konversi mengasumsikan return antarkala tidak memiliki korelasi yang mengubah aturan penskalaan sederhana.</li>
<li>Jumlah periode tahunan harus dinyatakan, khususnya untuk data harian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(\sigma_p\) adalah simpangan baku return untuk satu periode dan terdapat \(m\) periode sejenis dalam setahun. Volatilitas tahunan yang diperkirakan dengan aturan akar waktu adalah \(\sigma_{\text{tahunan}}=\sigma_p\sqrt{m}\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk data harian, konvensi yang umum adalah \(\sigma_{\text{tahunan}}=\sigma_{\text{harian}}\sqrt{252}\). Untuk data mingguan dapat digunakan \(\sigma_{\text{mingguan}}\sqrt{52}\), dan untuk data bulanan \(\sigma_{\text{bulanan}}\sqrt{12}\). Pastikan semua volatilitas dimasukkan sebagai angka desimal sebelum perhitungan, atau gunakan persen secara konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika volatilitas harian adalah 1,2%, maka estimasi tahunan dengan 252 hari perdagangan adalah \(1{,}2\%\sqrt{252}\approx19{,}05\%\). Jika volatilitas mingguan adalah 2%, estimasi tahunan dengan 52 minggu adalah \(2\%\sqrt{52}\approx14{,}42\%\). Jika volatilitas bulanan adalah 5%, estimasi tahunan dengan 12 bulan adalah \(5\%\sqrt{12}\approx17{,}32\%\). <strong>Jawaban:</strong> Ketiga hasil tersebut masing-masing sekitar 19,05%, 14,42%, dan 17,32% per tahun. <strong>Latihan inti:</strong> Konversikan volatilitas harian 0,8% ke basis tahunan dengan asumsi 252 hari perdagangan.</p>
<h4>Batas Cakupan</h4>
<p>Aturan akar waktu adalah pendekatan yang mengandalkan asumsi tertentu tentang perilaku return. Bab ini tidak mengembangkan model korelasi serial atau metode estimasi yang lebih kompleks.</p>
<h4>Keterkaitan</h4>
<p>Penggunaan parameter tahunan perlu konsisten dengan satuan waktu jatuh tempo dalam model opsi. Konvensi waktu dan tingkat bunga dalam penilaian instrumen keuangan dibahas dalam Hull [S1] dan Kellison [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengalikan volatilitas per periode dengan jumlah periode, bukan dengan akar jumlah periode.</li>
<li>Menggunakan 365 untuk data harian tanpa menjelaskan bahwa data tersebut mencakup hari kalender, bukan hari perdagangan.</li>
<li>Mencampur volatilitas dalam persen dengan volatilitas dalam desimal di tengah perhitungan.</li>
</ul>
</details>

<details>
<summary><h3>C. Pengaruh kenaikan volatilitas terhadap nilai opsi beli dan opsi jual</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan secara kualitatif mengapa kenaikan volatilitas, dengan input lain tetap, meningkatkan nilai opsi beli dan opsi jual dalam kerangka Black-Scholes.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Opsi memberi hak, bukan kewajiban, untuk bertransaksi pada harga pelaksanaan.</li>
<li>Potensi keuntungan pemegang opsi dapat meningkat ketika sebaran kemungkinan harga aset melebar.</li>
<li>Pengaruh ini berlaku dengan input lain tetap dan tidak menyatakan bahwa harga opsi selalu naik di pasar nyata.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Opsi beli memberi hak untuk membeli aset pada harga pelaksanaan \(K\), sedangkan opsi jual memberi hak untuk menjual aset pada harga pelaksanaan \(K\). Volatilitas \(\sigma\) menggambarkan besarnya ketidakpastian perubahan harga aset dalam model. Untuk opsi Eropa pada aset tanpa dividen, sensitivitas nilai opsi terhadap volatilitas disebut vega; nilainya positif dalam model Black-Scholes untuk opsi beli maupun opsi jual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam perbandingan konseptual, pertahankan harga aset \(S\), harga pelaksanaan \(K\), waktu jatuh tempo \(T\), tingkat bunga \(r\), dan asumsi dividen tetap. Naikkan hanya \(\sigma\), lalu bandingkan nilai opsi. Dalam model Black-Scholes standar, kenaikan \(\sigma\) meningkatkan nilai opsi beli dan opsi jual Eropa, dengan input lainnya tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk opsi Eropa pada aset tanpa dividen dengan \(S=100\), \(K=100\), \(T=1\) tahun, dan \(r=5\%\), rumus Black-Scholes memberi nilai opsi beli sekitar 10,45 dan opsi jual sekitar 5,57 saat \(\sigma=20\%\). Saat volatilitas dinaikkan menjadi 30% dengan input lain tetap, nilainya menjadi sekitar 14,23 untuk opsi beli dan 9,35 untuk opsi jual. <strong>Jawaban:</strong> Kedua nilai opsi meningkat ketika volatilitas naik dari 20% menjadi 30%. <strong>Latihan inti:</strong> Jelaskan secara kualitatif mengapa pemegang opsi dapat memperoleh manfaat dari rentang kemungkinan harga yang lebih lebar, sementara kerugian pemegang opsi terbatas pada premi yang dibayar.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas strategi opsi, kombinasi posisi, atau paritas opsi. Materi strategi dan paritas menjadi cakupan Buku 27 dan Buku 28.</p>
<h4>Keterkaitan</h4>
<p>Hubungan antara volatilitas dan nilai opsi merupakan bagian dari interpretasi parameter model Black-Scholes yang dibahas dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menyimpulkan bahwa kenaikan volatilitas selalu berarti harga pasar opsi pasti naik, tanpa mempertimbangkan perubahan input lain.</li>
<li>Menganggap kenaikan volatilitas menguntungkan pembeli maupun penjual opsi secara sama.</li>
<li>Menyamakan volatilitas dengan arah pergerakan harga. Volatilitas mengukur besarnya perubahan, bukan arah perubahan.</li>
</ul>
</details>

<details>
<summary><h3>D. Konsep volatilitas tersirat dari harga pasar opsi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami volatilitas tersirat sebagai nilai volatilitas yang membuat harga model sesuai dengan harga pasar opsi, setelah input lainnya ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Harga pasar opsi dapat digunakan untuk mencari nilai volatilitas yang tersirat dalam harga tersebut.</li>
<li>Volatilitas tersirat bergantung pada model dan input lain yang digunakan.</li>
<li>Nilai ini bukan pengukuran langsung atas volatilitas yang pasti terjadi pada masa depan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volatilitas tersirat, ditulis \(\sigma_{\text{imp}}\), adalah nilai \(\sigma\) yang memenuhi persamaan \(V_{\text{model}}(\sigma)=V_{\text{pasar}}\). \(V_{\text{model}}\) adalah nilai opsi menurut model yang dipilih, sedangkan \(V_{\text{pasar}}\) adalah harga opsi yang diamati. Dalam contoh Black-Scholes, input selain volatilitas, seperti \(S\), \(K\), \(T\), dan \(r\), perlu ditetapkan terlebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan spesifikasi opsi dan input model lainnya, lalu masukkan harga pasar opsi sebagai target. Volatilitas tersirat adalah nilai \(\sigma\) yang membuat nilai model sama dengan harga target. Persamaan ini umumnya tidak diselesaikan dengan mengisolasi \(\sigma\) secara langsung; dalam praktik, perangkat lunak mencari nilai yang sesuai. Penjelasan ini bersifat pengantar dan tidak membahas metode numerik secara rinci.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk opsi beli Eropa tanpa dividen dengan \(S=100\), \(K=100\), \(T=1\) tahun, dan \(r=5\%\), harga Black-Scholes sekitar 10,45 saat volatilitas yang dimasukkan adalah 20%. Jika harga pasar opsi tersebut sekitar 10,45 dan input lainnya sama dengan asumsi model, volatilitas tersiratnya sekitar 20%. <strong>Jawaban:</strong> Volatilitas tersirat diperkirakan sekitar 20% per tahun berdasarkan input dan harga yang disebutkan. <strong>Latihan inti:</strong> Sebutkan input selain volatilitas yang harus ditentukan sebelum mencari volatilitas tersirat suatu opsi.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas algoritme pencarian akar, metode numerik lanjutan, atau simulasi. Metode numerik simulasi termasuk jenjang lanjut di luar cakupan repo ini.</p>
<h4>Keterkaitan</h4>
<p>Volatilitas tersirat menghubungkan harga opsi yang diamati dengan parameter model. Pembahasan harga opsi dan input model dapat ditemukan dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengartikan volatilitas tersirat sebagai ramalan pasti tentang volatilitas masa depan.</li>
<li>Membandingkan volatilitas tersirat dari opsi berbeda tanpa memeriksa jatuh tempo, harga pelaksanaan, atau spesifikasi asetnya.</li>
<li>Menganggap hasilnya bebas model, padahal perhitungan bergantung pada model dan asumsi input yang dipakai.</li>
</ul>
</details>

<details>
<summary><h3>E. Mengapa kurva volatilitas tersirat membentuk smile atau skew</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa volatilitas tersirat yang dihitung dari harga opsi dapat berbeda menurut harga pelaksanaan dan membentuk pola smile atau skew.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam versi dasar Black-Scholes, satu volatilitas yang sama sering digunakan untuk berbagai harga pelaksanaan dan jatuh tempo.</li>
<li>Data pasar dapat menunjukkan volatilitas tersirat yang berbeda untuk opsi dengan karakteristik berbeda.</li>
<li>Bentuk kurva dapat mencerminkan distribusi risiko yang tidak tertangkap sepenuhnya oleh asumsi sederhana model.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva volatilitas tersirat menggambarkan nilai \(\sigma_{\text{imp}}\) untuk opsi-opsi dengan karakteristik tertentu. Smile merujuk pada pola ketika volatilitas tersirat relatif lebih tinggi di sisi harga pelaksanaan yang jauh dari harga aset saat ini dibandingkan di sekitar harga pelaksanaan yang mendekati harga aset. Skew merujuk pada pola miring, ketika volatilitas tersirat cenderung berubah berbeda antara opsi dengan harga pelaksanaan lebih rendah dan lebih tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan kurva, hitung atau amati volatilitas tersirat opsi dengan aset acuan, tanggal pengamatan, dan jatuh tempo yang sama, tetapi harga pelaksanaan yang berbeda. Gambarkan volatilitas tersirat terhadap harga pelaksanaan atau moneyness. Bentuk kurva yang teramati dapat dipengaruhi oleh permintaan dan penawaran, kekhawatiran terhadap pergerakan ekstrem, serta perbedaan karakteristik risiko antaropsi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan pada satu waktu dan satu jatuh tempo, volatilitas tersirat opsi dengan harga pelaksanaan 90, 100, dan 110 masing-masing adalah 25%, 20%, dan 22%. <strong>Jawaban:</strong> Nilai yang lebih tinggi pada harga pelaksanaan 90 daripada 100, disertai kenaikan pada 110, membentuk pola yang menyerupai smile yang tidak simetris. Angka ini merupakan contoh pola kurva, bukan klaim tentang kuotasi pasar tertentu. <strong>Latihan inti:</strong> Jelaskan perbedaan pola smile dan skew, lalu sebutkan dua alasan umum mengapa volatilitas tersirat dapat berbeda antarharga pelaksanaan.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas strategi perdagangan berdasarkan kurva volatilitas, paritas opsi, atau teknik pemodelan permukaan volatilitas. Strategi dan paritas menjadi cakupan Buku 27 dan Buku 28.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan volatilitas tersirat menurut harga pelaksanaan menunjukkan keterbatasan penggunaan satu angka volatilitas untuk semua opsi. Pembahasan karakteristik harga dan risiko opsi dapat dirujuk pada Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap setiap aset atau pasar selalu memiliki bentuk kurva yang sama.</li>
<li>Menyimpulkan bahwa smile atau skew menunjukkan arah harga aset yang pasti.</li>
<li>Membandingkan kurva dari tanggal atau jatuh tempo berbeda seolah-olah semua inputnya sebanding.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 5: Peran waktu jatuh tempo dan peluruhan waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menyatakan waktu jatuh tempo dalam tahun dan bagaimana sisa waktu memengaruhi nilai opsi. Pembahasan menggunakan rumus Black-Scholes sebagai alat pakai, tanpa menurunkan modelnya.</p>

<details>
<summary><h3>A. Konvensi perhitungan waktu T dalam tahun (ACT/365 vs 252 hari bursa)</h3></summary>
<p><strong>Brief:</strong> Memilih konvensi waktu yang sesuai dan konsisten penting karena T menjadi masukan langsung dalam rumus Black-Scholes.</p>
<h4>Tujuan</h4>
<p>Memahami bahwa T menyatakan waktu hingga jatuh tempo dalam satuan tahun, bukan sekadar jumlah hari atau bulan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>ACT/365 menghitung selisih tanggal kalender aktual dan membaginya dengan 365.</li>
<li>Konvensi 252 hari bursa lazim menggunakan jumlah hari perdagangan tersisa dibagi 252.</li>
<li>Konvensi waktu harus sesuai dengan konvensi yang digunakan untuk parameter lain dan praktik pasar yang dianalisis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>T adalah waktu hingga jatuh tempo dalam tahun. Misalkan \(D_c\) adalah jumlah hari kalender aktual dan \(D_b\) adalah jumlah hari bursa tersisa. Dengan ACT/365, \(T=D_c/365\); dengan basis 252 hari bursa, \(T=D_b/252\).</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Tentukan tanggal valuasi dan tanggal jatuh tempo.</li>
<li>Hitung hari kalender aktual atau hari bursa, sesuai konvensi yang dipilih.</li>
<li>Bagikan jumlah hari tersebut dengan 365 atau 252, lalu catat konvensinya.</li>
<li>Gunakan nilai T yang sama secara konsisten saat memasukkan waktu ke rumus.</li>
</ol>
<p>Kedua konvensi tidak selalu menghasilkan nilai T yang sama. Perbedaan ini dapat memengaruhi hasil perhitungan opsi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ada 30 hari kalender aktual dan 21 hari bursa hingga jatuh tempo. ACT/365 menghasilkan \(30/365 \approx 0{,}08219\) tahun, sedangkan basis 252 hari bursa menghasilkan \(21/252 \approx 0{,}08333\) tahun. <strong>Jawaban:</strong> Kedua cara memberi estimasi waktu yang berdekatan, tetapi tidak identik. <strong>Latihan inti:</strong> Hitung T dengan kedua konvensi jika tersisa 45 hari kalender dan 32 hari bursa.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini memperkenalkan konvensi waktu sebagai masukan model. Penetapan konvensi pasar yang mengikat untuk produk tertentu harus merujuk pada dokumentasi produk atau praktik yang relevan.</p>
<h4>Keterkaitan</h4>
<p>Waktu hingga jatuh tempo merupakan salah satu masukan dalam rumus Black-Scholes sebagaimana dibahas dalam pengantar penilaian opsi [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap hari kalender dan hari bursa dapat dipertukarkan begitu saja.</li>
<li>Mengubah jumlah hari menjadi tahun dengan pembagi yang tidak sesuai konvensi.</li>
<li>Menggunakan konvensi T yang berbeda dari asumsi perhitungan tanpa menyatakannya.</li>
</ul>
</details>

<details>
<summary><h3>B. Dampak perpanjangan waktu jatuh tempo terhadap nilai waktu opsi</h3></summary>
<p><strong>Brief:</strong> Sisa waktu yang lebih panjang umumnya memberi harga aset lebih banyak waktu untuk bergerak, sehingga dapat menambah nilai waktu opsi. Besar dampaknya bergantung pada jenis opsi dan masukan model lainnya.</p>
<h4>Tujuan</h4>
<p>Menjelaskan secara intuitif hubungan antara waktu hingga jatuh tempo dan nilai opsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai opsi dapat dipandang sebagai gabungan nilai intrinsik dan nilai waktu.</li>
<li>Untuk opsi beli dan opsi jual standar tanpa arus kas khusus, memperpanjang jatuh tempo umumnya tidak menurunkan nilai opsi dalam kerangka asumsi Black-Scholes yang sama.</li>
<li>Nilai waktu bukan jumlah hari yang tersisa, melainkan bagian harga opsi yang terkait dengan kemungkinan hasil di masa depan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai intrinsik opsi beli adalah \(\max(S-K,0)\), sedangkan nilai intrinsik opsi jual adalah \(\max(K-S,0)\). Di sini, S adalah harga aset acuan dan K adalah harga strike. Nilai waktu adalah selisih antara harga opsi dan nilai intrinsiknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan pengaruh waktu, pertahankan S, K, volatilitas, suku bunga, dan asumsi arus kas tetap. Ubah hanya T, kemudian bandingkan nilai opsi yang dihasilkan. Opsi beli Eropa tanpa dividen dapat dihitung dengan rumus Black-Scholes \(C=S N(d_1)-K e^{-rT}N(d_2)\), dengan \(d_1=[\ln(S/K)+(r+\sigma^2/2)T]/(\sigma\sqrt{T})\) dan \(d_2=d_1-\sigma\sqrt{T}\). N adalah fungsi distribusi normal baku kumulatif.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk opsi beli Eropa tanpa dividen dengan \(S=K=100\), \(r=0\), dan \(\sigma=0{,}20\), rumus Black-Scholes memberi nilai sekitar 7,97 saat \(T=1\) tahun dan 3,99 saat \(T=0{,}25\) tahun. <strong>Jawaban:</strong> Dalam contoh ini, jatuh tempo yang lebih panjang menghasilkan harga opsi lebih tinggi, sementara nilai intrinsiknya saat ini nol. <strong>Latihan inti:</strong> Jelaskan faktor apa saja yang harus dijaga tetap ketika membandingkan dua nilai tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan opsi beli Eropa tanpa dividen. Bab ini tidak menurunkan rumus Black-Scholes atau membahas penyesuaian model untuk fitur kontrak yang berbeda.</p>
<h4>Keterkaitan</h4>
<p>Komponen waktu dan volatilitas dalam rumus Black-Scholes dibahas sebagai bagian dari penilaian opsi dalam [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menyimpulkan bahwa opsi dengan jatuh tempo lebih panjang selalu berharga lebih mahal tanpa menyebut jenis kontrak dan asumsi perbandingannya.</li>
<li>Menyamakan nilai waktu dengan nilai intrinsik.</li>
<li>Mengubah T sekaligus mengubah volatilitas atau masukan lain, lalu mengaitkan seluruh perubahan harga hanya dengan waktu.</li>
</ul>
</details>

<details>
<summary><h3>C. Perilaku harga opsi mendekati kedaluwarsa untuk ITM, ATM, dan OTM</h3></summary>
<p><strong>Brief:</strong> Ketika waktu tersisa semakin sedikit, ketidakpastian mengenai posisi harga aset terhadap strike semakin berkurang. Hasil akhirnya berbeda bagi opsi in-the-money, at-the-money, dan out-of-the-money.</p>
<h4>Tujuan</h4>
<p>Mengenali perilaku umum harga opsi saat mendekati jatuh tempo menurut posisi harga aset acuan terhadap strike.</p>
<h4>Poin bahasan</h4>
<ul>
<li>ITM berarti opsi memiliki nilai intrinsik positif pada saat itu.</li>
<li>ATM berarti harga aset acuan berada di sekitar strike.</li>
<li>OTM berarti opsi tidak memiliki nilai intrinsik pada saat itu.</li>
<li>Pada jatuh tempo, nilai opsi ditentukan oleh hasil kontrak saat itu; nilai waktu tersisa menjadi nol.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk opsi beli, ITM jika \(S \gt K\), ATM jika S berada di sekitar K, dan OTM jika \(S \lt K\). Untuk opsi jual, ITM jika \(S \lt K\), ATM jika S berada di sekitar K, dan OTM jika \(S \gt K\). Posisi ini dapat berubah sebelum jatuh tempo karena harga aset acuan bergerak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada jatuh tempo, nilai opsi beli adalah \(\max(S-K,0)\), sedangkan nilai opsi jual adalah \(\max(K-S,0)\). Ketika jatuh tempo semakin dekat, nilai opsi cenderung semakin dipengaruhi oleh nilai hasil jatuh tempo tersebut. Opsi ATM dapat mengalami perubahan nilai yang tajam jika harga aset bergerak melewati strike.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saat jatuh tempo, untuk opsi beli dengan \(K=100\), jika \(S=110\), nilainya \(10\); jika \(S=100\), nilainya \(0\); jika \(S=90\), nilainya \(0\). <strong>Jawaban:</strong> Ketiga keadaan masing-masing merupakan ITM, ATM, dan OTM untuk opsi beli. <strong>Latihan inti:</strong> Tentukan nilai jatuh tempo opsi jual dengan \(K=100\) ketika harga aset acuan masing-masing 110, 100, dan 90.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini menjelaskan posisi opsi dan hasil saat jatuh tempo. Bab ini tidak membahas strategi perdagangan, paritas opsi, atau cara mengelola posisi menjelang kedaluwarsa.</p>
<h4>Keterkaitan</h4>
<p>Definisi nilai opsi dan hasil kontrak saat jatuh tempo dapat dilihat dalam pembahasan pasar derivatif [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap label ITM, ATM, atau OTM sebagai keadaan tetap hingga jatuh tempo.</li>
<li>Menganggap opsi OTM saat ini pasti akan tetap OTM.</li>
<li>Menyebut harga opsi sama dengan nilai intrinsik sebelum jatuh tempo, padahal opsi masih dapat memiliki nilai waktu.</li>
</ul>
</details>

<details>
<summary><h3>D. Konsep theta secara kualitatif sebagai biaya waktu posisi beli</h3></summary>
<p><strong>Brief:</strong> Theta menggambarkan perubahan nilai opsi terkait berlalunya waktu, dengan faktor lain dianggap tetap. Untuk posisi beli, peluruhan waktu sering dipahami sebagai biaya mempertahankan opsi.</p>
<h4>Tujuan</h4>
<p>Memahami arti theta secara kualitatif tanpa menganggapnya sebagai prediksi pasti atas perubahan harga opsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Theta mengukur sensitivitas teoritis nilai opsi terhadap waktu.</li>
<li>Dalam banyak keadaan, opsi yang dibeli mengalami peluruhan nilai waktu saat waktu berlalu, jika faktor lain tetap.</li>
<li>Peluruhan waktu tidak selalu berlangsung dengan laju yang sama sepanjang masa opsi.</li>
<li>Perubahan harga aset dan volatilitas dapat mengimbangi atau memperbesar dampak waktu pada harga aktual.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Theta kerap dinyatakan sebagai \(\partial V/\partial t\), yaitu perubahan nilai opsi V terhadap waktu kalender t, dengan masukan lain dianggap tetap. Beberapa sistem menyajikan theta per hari atau dengan tanda yang mengikuti definisi perangkat lunaknya, sehingga konvensi tampilannya perlu diperiksa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara konseptual, bandingkan nilai model pada dua waktu valuasi yang berdekatan dengan harga aset acuan, volatilitas, suku bunga, dan masukan lain dipertahankan. Selisih nilai menggambarkan pengaruh waktu menurut asumsi model tersebut. Jangan menyamakan perubahan harga aktual dengan theta saja.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada contoh opsi beli ATM tanpa dividen dengan \(S=K=100\), \(r=0\), dan \(\sigma=0{,}20\), nilai model sekitar 3,99 untuk \(T=0{,}25\) tahun dan 3,71 untuk \(T=0{,}24\) tahun. <strong>Jawaban:</strong> Dengan masukan lain tetap, pengurangan waktu 0,01 tahun menurunkan nilai model sekitar 0,28. Ini adalah ilustrasi perubahan model, bukan nilai theta harian universal. <strong>Latihan inti:</strong> Sebutkan dua masukan yang harus dipertahankan tetap agar perubahan tersebut dapat dikaitkan dengan waktu.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menurunkan rumus theta maupun membahas strategi lindung nilai berdasarkan theta. Nilai theta bergantung pada jenis opsi, kondisi pasar, dan konvensi penyajian.</p>
<h4>Keterkaitan</h4>
<p>Sensitivitas nilai opsi terhadap masukan model, termasuk waktu, merupakan bagian dari pembahasan opsi dalam [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap theta sebagai besaran tetap dari hari ke hari.</li>
<li>Menganggap theta menjamin perubahan harga aktual, padahal harga aset dan volatilitas juga dapat berubah.</li>
<li>Membandingkan nilai theta dari sumber berbeda tanpa memeriksa satuan waktu dan konvensi tandanya.</li>
</ul>
</details>

<details>
<summary><h3>E. Perbandingan opsi jangka pendek dan jangka panjang pada nilai strike sama</h3></summary>
<p><strong>Brief:</strong> Strike yang sama tidak berarti dua opsi memiliki harga yang sama. Sisa waktu merupakan salah satu penyebab utama perbedaan, bersama dengan harga aset, volatilitas, suku bunga, dan ketentuan kontrak.</p>
<h4>Tujuan</h4>
<p>Membandingkan opsi jangka pendek dan jangka panjang secara terstruktur ketika keduanya memiliki strike yang sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Opsi jangka panjang memberi lebih banyak waktu bagi harga aset untuk bergerak.</li>
<li>Dalam asumsi standar yang sama, tambahan waktu umumnya mendukung nilai opsi beli maupun opsi jual.</li>
<li>Perbandingan yang adil mensyaratkan masukan dan ketentuan kontrak lain yang sebanding.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Opsi jangka pendek memiliki T yang lebih kecil daripada opsi jangka panjang. Untuk perbandingan ini, K dijaga sama; S, volatilitas, suku bunga, jenis opsi, dan asumsi arus kas juga perlu dijaga tetap agar pengaruh waktu dapat diamati.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung masing-masing opsi menggunakan rumus yang sesuai dan T yang berbeda. Untuk opsi beli Eropa tanpa dividen, gunakan rumus Black-Scholes dengan masukan yang sama kecuali T. Bandingkan harga opsi serta nilai intrinsiknya untuk mengidentifikasi perbedaan nilai waktu.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan \(S=K=100\), \(r=0\), dan \(\sigma=0{,}20\), opsi beli Eropa tanpa dividen bernilai sekitar 3,99 pada \(T=0{,}25\) tahun dan sekitar 7,97 pada \(T=1\) tahun menurut Black-Scholes. <strong>Jawaban:</strong> Dalam perbandingan ini, opsi jangka panjang memiliki nilai model lebih tinggi karena memiliki waktu lebih panjang hingga jatuh tempo. <strong>Latihan inti:</strong> Ulangi perbandingan secara konseptual untuk opsi jual dan jelaskan asumsi yang harus sama.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas pemilihan jatuh tempo untuk strategi, penggabungan posisi, atau perbandingan imbal hasil investasi.</p>
<h4>Keterkaitan</h4>
<p>Pembahasan penilaian opsi berdasarkan waktu dan masukan model tersedia dalam [S1] dan [S2]. Konsep nilai waktu juga terkait dengan prinsip nilai waktu uang dalam [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Membandingkan dua opsi dengan strike sama tetapi volatilitas atau tanggal valuasi berbeda, lalu mengaitkan seluruh selisih harga dengan T.</li>
<li>Menganggap harga opsi jangka panjang pasti lebih tinggi tanpa memperhatikan jenis opsi, fitur kontrak, dan asumsi yang digunakan.</li>
<li>Menyamakan selisih harga dengan keuntungan yang pasti akan terealisasi.</li>
</ul>
</details>

<details>
<summary><h3>F. Kesalahan umum menginput T dalam bulan atau hari tanpa konversi</h3></summary>
<p><strong>Brief:</strong> Rumus Black-Scholes menggunakan T dalam tahun. Memasukkan angka bulan atau hari secara langsung, seolah-olah angka tersebut sudah dalam tahun, dapat menghasilkan penilaian yang keliru.</p>
<h4>Tujuan</h4>
<p>Mengenali dan mencegah kesalahan satuan saat memasukkan waktu hingga jatuh tempo.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Enam bulan bukan \(T=6\), melainkan umumnya sekitar \(T=0{,}5\) tahun.</li>
<li>Jumlah hari harus dibagi dengan basis hari yang dipilih.</li>
<li>Kesalahan satuan dapat mengubah secara besar nilai yang melibatkan T dan \(\sqrt{T}\).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>T adalah durasi hingga jatuh tempo yang dinyatakan dalam tahun menurut konvensi terpilih. Untuk konversi sederhana, bulan kalender dapat dinyatakan sebagai bagian dari 12 bulan; untuk perhitungan berbasis tanggal, gunakan konvensi hari yang relevan, seperti ACT/365 atau basis 252 hari bursa.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Catat satuan data waktu yang tersedia, misalnya bulan, hari kalender, atau hari bursa.</li>
<li>Konversikan durasi tersebut ke tahun dengan konvensi yang ditetapkan.</li>
<li>Periksa kembali nilai T sebelum memasukkannya ke rumus.</li>
<li>Pastikan tidak ada langkah berikutnya yang mengonversi T untuk kedua kalinya.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jatuh tempo enam bulan lagi dapat dinyatakan secara sederhana sebagai \(T=6/12=0{,}5\) tahun. Jika ada 180 hari kalender dan digunakan ACT/365, maka \(T=180/365 \approx 0{,}49315\) tahun. <strong>Jawaban:</strong> Menginput \(T=6\) untuk opsi enam bulan berarti menggunakan satuan yang keliru; nilai yang tepat bergantung pada konvensi dan tanggal yang dipakai. <strong>Latihan inti:</strong> Ubah 90 hari kalender menjadi T dengan ACT/365, lalu jelaskan mengapa hasilnya tidak persis \(0{,}25\) tahun.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini membahas konversi dasar ke satuan tahun. Metode numerik untuk simulasi dan prosedur komputasi lanjutan berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Penetapan waktu sebagai masukan model terkait dengan konvensi perhitungan bunga dan nilai waktu uang [S3] dan [S4], serta penerapan penilaian opsi dalam [S1].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Memasukkan enam sebagai T karena waktu tersedia dalam bulan.</li>
<li>Memasukkan jumlah hari secara langsung tanpa membaginya dengan basis hari.</li>
<li>Mencampur hari kalender dengan hari bursa dalam satu konversi.</li>
<li>Membulatkan T terlalu awal atau mengonversinya dua kali.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 6: Peran tingkat bunga bebas risiko dan imbal hasil dividen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana tingkat bunga bebas risiko dan imbal hasil dividen kontinu masuk ke dalam rumus Black-Scholes sebagai input. Pembahasan berfokus pada konvensi, arah pengaruh, dan contoh hitungan, bukan pada penurunan matematis model.</p>

<details>
<summary><h3>A. Konvensi bunga majemuk kontinu r pada rumus Black-Scholes</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami arti tingkat bunga bebas risiko \(r\) dalam rumus Black-Scholes dan membedakan konvensi majemuk kontinu dari konvensi bunga lain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam rumus Black-Scholes, \(r\) dinyatakan sebagai tingkat bunga bebas risiko dengan konvensi majemuk kontinu.</li>
<li>Untuk jangka waktu \(T\), faktor diskonto kontinu adalah \(e^{-rT}\).</li>
<li>Konvensi bunga yang digunakan untuk input harus sesuai dengan konvensi rumus; tingkat efektif tahunan tidak boleh langsung diperlakukan sebagai \(r\) kontinu tanpa konversi.</li>
<li>Pada contoh pengantar, \(r\) dianggap konstan sepanjang umur opsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li>\(r\): tingkat bunga bebas risiko tahunan dengan pemajemukan kontinu.</li>
<li>\(T\): waktu hingga jatuh tempo, dinyatakan dalam tahun.</li>
<li>\(e^{-rT}\): faktor diskonto kontinu untuk pembayaran sebesar satu satuan mata uang pada waktu \(T\).</li>
<li>\(K\): harga pelaksanaan opsi.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Nilai kini pembayaran tetap \(K\) pada waktu \(T\), menggunakan tingkat kontinu \(r\), adalah:</p>
<p>\[
Ke^{-rT}
\]</p>
<p>Dalam rumus Black-Scholes tanpa dividen, faktor tersebut muncul pada komponen harga pelaksanaan. Prosedur penggunaan yang aman adalah memastikan satuan \(r\) dan \(T\) konsisten, lalu memakai faktor diskonto \(e^{-rT}\). Jika tingkat yang tersedia menggunakan konvensi lain, konversikan terlebih dahulu.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk \(K=100\), \(r=0{,}05\) per tahun secara kontinu, dan \(T=2\) tahun, nilai kini harga pelaksanaan adalah \(100e^{-0{,}05(2)}=90{,}4837\). <strong>Jawaban:</strong> Faktor diskontonya sekitar \(0{,}904837\), sehingga nilai kininya sekitar 90,48. <strong>Latihan inti:</strong> Hitung nilai kini \(K=120\) untuk \(r=0{,}04\) dan \(T=1{,}5\) tahun dengan konvensi kontinu.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menggunakan tingkat bunga sebagai input rumus dan tidak membahas model struktur waktu suku bunga, ketidakpastian suku bunga, atau penurunan persamaan diferensial parsial opsi.</p>
<h4>Keterkaitan</h4>
<p>Konvensi tingkat bunga dan penerapannya pada penilaian derivatif dibahas dalam rujukan pengantar opsi dan derivatif, termasuk Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap \(r\) dalam rumus Black-Scholes otomatis sama dengan tingkat bunga efektif tahunan yang dikutip oleh bank atau pasar.</li>
<li>Mencampur satuan waktu, misalnya memasukkan \(T\) dalam bulan tanpa mengubah satuan tingkat tahunan.</li>
<li>Menggunakan \(e^{rT}\) sebagai faktor diskonto, padahal pembayaran masa depan didiskontokan dengan \(e^{-rT}\).</li>
</ul>
</details>

<details>
<summary><h3>B. Konversi bunga efektif tahunan menjadi bunga majemuk kontinu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi tingkat bunga efektif tahunan menjadi tingkat bunga kontinu yang sesuai dengan konvensi rumus Black-Scholes.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tingkat efektif tahunan mengukur pertumbuhan selama satu tahun setelah pemajemukan tahunan.</li>
<li>Tingkat kontinu \(r\) memberikan faktor pertumbuhan \(e^r\) selama satu tahun.</li>
<li>Kesetaraan kedua konvensi menghasilkan hubungan logaritmik antara tingkat efektif tahunan dan tingkat kontinu.</li>
<li>Konversi ini berlaku untuk tingkat efektif tahunan yang dinyatakan sebagai bilangan desimal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li>\(i_{\mathrm{eff}}\): tingkat bunga efektif tahunan.</li>
<li>\(r\): tingkat bunga majemuk kontinu tahunan.</li>
<li>\(\ln(x)\): logaritma natural dari \(x\).</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Samakan faktor pertumbuhan satu tahun pada kedua konvensi:</p>
<p>\[
1+i_{\mathrm{eff}}=e^r
\]</p>
<p>Dengan mengambil logaritma natural, diperoleh:</p>
<p>\[
r=\ln(1+i_{\mathrm{eff}})
\]</p>
<p>Prosedur: ubah persentase menjadi desimal, tambahkan satu, lalu ambil logaritma natural. Sebaliknya, tingkat efektif tahunan yang setara dengan \(r\) kontinu adalah \(i_{\mathrm{eff}}=e^r-1\).</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk tingkat efektif tahunan \(i_{\mathrm{eff}}=5\%=0{,}05\), tingkat kontinu yang setara adalah \(r=\ln(1{,}05)=0{,}0487902\), atau sekitar \(4{,}8790\%\) per tahun. <strong>Jawaban:</strong> Masukan \(r\) ke rumus Black-Scholes adalah sekitar \(0{,}0487902\), bukan \(0{,}05\). <strong>Latihan inti:</strong> Konversikan tingkat efektif tahunan \(6\%\) menjadi tingkat majemuk kontinu dan bulatkan hasilnya hingga empat angka desimal dalam satuan persen.</p>
<h4>Batas Cakupan</h4>
<p>Konversi ini tidak menentukan apakah suatu tingkat pasar benar-benar bebas risiko atau cocok untuk mata uang dan tenor tertentu. Pemilihan input pasar memerlukan pertimbangan data dan konteks yang terpisah.</p>
<h4>Keterkaitan</h4>
<p>Hubungan antara tingkat efektif dan konvensi pemajemukan merupakan materi dasar matematika keuangan; pembahasan bunga dan konversi tingkat dapat dirujuk pada Kellison [S4] serta Broverman [S3].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menggunakan \(r=i_{\mathrm{eff}}\) tanpa konversi.</li>
<li>Menerapkan logaritma natural pada angka persen, bukan pada \(1+i_{\mathrm{eff}}\) dalam bentuk desimal.</li>
<li>Menggunakan rumus konversi yang tidak sesuai, seperti membagi tingkat efektif dengan jumlah periode pemajemukan, padahal yang diminta adalah konvensi kontinu.</li>
</ul>
</details>

<details>
<summary><h3>C. Dampak kenaikan suku bunga terhadap harga opsi beli dan opsi jual</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arah pengaruh perubahan tingkat bunga bebas risiko terhadap harga opsi beli dan opsi jual dalam kerangka Black-Scholes, dengan input lain tetap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk opsi beli, kenaikan \(r\) cenderung menaikkan harga opsi.</li>
<li>Untuk opsi jual, kenaikan \(r\) cenderung menurunkan harga opsi.</li>
<li>Penjelasan intuitifnya terkait nilai kini harga pelaksanaan: ketika \(r\) naik, nilai kini \(K\) turun.</li>
<li>Arah pengaruh ini merupakan sensitivitas model dengan asumsi input lain, termasuk harga saham, volatilitas, waktu, dan dividen, tidak berubah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li>\(C\): harga opsi beli Eropa.</li>
<li>\(P\): harga opsi jual Eropa.</li>
<li>\(S_0\): harga saham saat ini.</li>
<li>\(K\): harga pelaksanaan.</li>
<li>\(r\): tingkat bunga bebas risiko majemuk kontinu.</li>
<li>\(\sigma\): volatilitas tahunan saham.</li>
<li>\(T\): waktu hingga jatuh tempo dalam tahun.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk saham tanpa dividen, rumus Black-Scholes adalah:</p>
<p>\[
C=S_0N(d_1)-Ke^{-rT}N(d_2)
\]</p>
<p>\[
P=Ke^{-rT}N(-d_2)-S_0N(-d_1)
\]</p>
<p>dengan:</p>
<p>\[
d_1=\frac{\ln(S_0/K)+(r+\sigma^2/2)T}{\sigma\sqrt{T}},
\qquad
d_2=d_1-\sigma\sqrt{T}
\]</p>
<p>Karena \(r\) yang lebih tinggi menurunkan \(Ke^{-rT}\), nilai opsi beli cenderung naik dan nilai opsi jual cenderung turun. Rumus juga mengubah \(d_1\) dan \(d_2\), sehingga perubahan harga tidak hanya berasal dari faktor diskonto.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(K=100\), \(T=1\), \(\sigma=0{,}20\), dan tanpa dividen. Pada \(r=0{,}05\), \(d_1=0{,}35\) dan \(d_2=0{,}15\), sehingga harga Black-Scholes sekitar \(C=10{,}45\) dan \(P=5{,}57\). Jika \(r\) dinaikkan menjadi \(0{,}06\), dengan input lain tetap, hasilnya sekitar \(C=10{,}97\) dan \(P=5{,}18\). <strong>Jawaban:</strong> Dalam contoh ini, kenaikan suku bunga menaikkan harga opsi beli dan menurunkan harga opsi jual. <strong>Latihan inti:</strong> Dengan parameter yang sama, jelaskan secara kualitatif arah perubahan kedua harga opsi jika \(r\) turun dari \(0{,}05\) menjadi \(0{,}04\).</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini tidak membahas strategi perdagangan untuk memanfaatkan perubahan suku bunga, paritas opsi, atau lindung nilai dinamis. Arah sensitivitas disampaikan sebagai sifat model dengan input lain tetap, bukan sebagai jaminan perubahan harga pasar.</p>
<h4>Keterkaitan</h4>
<p>Sensitivitas harga opsi terhadap tingkat bunga dan penggunaan rumus Black-Scholes dibahas dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menyimpulkan bahwa kenaikan \(r\) menaikkan harga semua jenis opsi.</li>
<li>Mengubah \(r\) sekaligus input lain, lalu mengaitkan seluruh perubahan harga hanya pada suku bunga.</li>
<li>Mengabaikan bahwa \(r\) memengaruhi \(d_1\) dan \(d_2\), selain memengaruhi faktor diskonto.</li>
</ul>
</details>

<details>
<summary><h3>D. Penyesuaian dividen kontinu q (model Merton) sebagai hasil pakai</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan bentuk Black-Scholes-Merton untuk opsi pada saham yang memberikan imbal hasil dividen kontinu, tanpa menurunkan modelnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>\(q\) menyatakan imbal hasil dividen kontinu tahunan.</li>
<li>Dalam rumus, harga saham saat ini dan harga pelaksanaan yang didiskontokan memperoleh faktor yang berbeda.</li>
<li>Opsi beli dan opsi jual sama-sama menyesuaikan komponen yang terkait dengan saham melalui \(e^{-qT}\).</li>
<li>Untuk \(q=0\), rumus kembali ke bentuk Black-Scholes untuk saham tanpa dividen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li>\(q\): imbal hasil dividen kontinu tahunan.</li>
<li>\(S_0\): harga saham saat ini.</li>
<li>\(r\): tingkat bunga bebas risiko majemuk kontinu.</li>
<li>\(\sigma\): volatilitas tahunan saham.</li>
<li>\(T\): waktu hingga jatuh tempo dalam tahun.</li>
<li>\(N(x)\): fungsi distribusi kumulatif normal baku pada \(x\).</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk Black-Scholes-Merton untuk opsi Eropa dengan imbal hasil dividen kontinu adalah:</p>
<p>\[
C=S_0e^{-qT}N(d_1)-Ke^{-rT}N(d_2)
\]</p>
<p>\[
P=Ke^{-rT}N(-d_2)-S_0e^{-qT}N(-d_1)
\]</p>
<p>dengan:</p>
<p>\[
d_1=\frac{\ln(S_0/K)+(r-q+\sigma^2/2)T}{\sigma\sqrt{T}},
\qquad
d_2=d_1-\sigma\sqrt{T}
\]</p>
<p>Prosedur penggunaan: tetapkan \(q\) sebagai tingkat tahunan kontinu, masukkan \(r\), \(q\), dan \(T\) dalam satuan yang konsisten, hitung \(d_1\) dan \(d_2\), lalu evaluasi rumus harga opsi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika \(q=0\), maka \(e^{-qT}=1\), sehingga faktor saham dalam rumus menjadi \(S_0\), sama seperti pada rumus tanpa dividen. <strong>Jawaban:</strong> Dengan \(q=0\), bentuk rumus Black-Scholes-Merton kembali ke bentuk tanpa dividen. <strong>Latihan inti:</strong> Untuk \(q=0{,}02\) dan \(T=1{,}5\), hitung faktor \(e^{-qT}\) yang mengalikan \(S_0\).</p>
<h4>Batas Cakupan</h4>
<p>Rumus ini memperlakukan dividen sebagai imbal hasil kontinu yang konstan. Dividen tunai diskret, perubahan jadwal dividen, dan estimasi proses dividen tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Penyesuaian imbal hasil dividen kontinu pada model Black-Scholes-Merton merupakan bagian dari pembahasan penilaian opsi pada Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengurangi \(q\) dari harga saham \(S_0\) secara langsung, bukan menggunakan faktor \(e^{-qT}\) dalam rumus.</li>
<li>Menggunakan \(r+q\) pada \(d_1\), padahal suku yang digunakan adalah \(r-q\).</li>
<li>Mengabaikan \(q\) pada komponen \(S_0e^{-qT}\), tetapi tetap memasukkannya ke \(d_1\) dan \(d_2\).</li>
</ul>
</details>

<details>
<summary><h3>E. Contoh pengaruh dividen kontinu terhadap d1, d2, dan harga opsi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung dan membandingkan \(d_1\), \(d_2\), serta harga opsi ketika imbal hasil dividen kontinu berubah, sementara input lain tetap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam rumus, \(q\) mengurangi suku \(r\) pada pembilang \(d_1\).</li>
<li>Perubahan \(d_1\) mengubah \(d_2\), karena \(d_2=d_1-\sigma\sqrt{T}\).</li>
<li>Faktor \(e^{-qT}\) juga mengubah komponen harga saham dalam harga opsi.</li>
<li>Untuk contoh dengan input lain tetap, kenaikan \(q\) cenderung menurunkan harga opsi beli dan menaikkan harga opsi jual.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li>\(d_1\) dan \(d_2\): besaran antara dalam rumus Black-Scholes-Merton.</li>
<li>\(C\): harga opsi beli Eropa.</li>
<li>\(P\): harga opsi jual Eropa.</li>
<li>\(S_0\), \(K\), \(r\), \(q\), \(\sigma\), dan \(T\): masing-masing harga saham saat ini, harga pelaksanaan, tingkat bunga kontinu, imbal hasil dividen kontinu, volatilitas, dan waktu hingga jatuh tempo.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rumus:</p>
<p>\[
d_1=\frac{\ln(S_0/K)+(r-q+\sigma^2/2)T}{\sigma\sqrt{T}},
\qquad
d_2=d_1-\sigma\sqrt{T}
\]</p>
<p>\[
C=S_0e^{-qT}N(d_1)-Ke^{-rT}N(d_2)
\]</p>
<p>\[
P=Ke^{-rT}N(-d_2)-S_0e^{-qT}N(-d_1)
\]</p>
<p>Untuk membandingkan dampak \(q\), pertahankan \(S_0\), \(K\), \(r\), \(\sigma\), dan \(T\), lalu hitung ulang \(d_1\), \(d_2\), serta harga opsi untuk setiap nilai \(q\).</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\). Jika \(q=0\), diperoleh \(d_1=0{,}35\), \(d_2=0{,}15\), dan \(C\) sekitar \(10{,}45\). Jika \(q=0{,}02\), diperoleh \(d_1=0{,}25\), \(d_2=0{,}05\); dengan \(N(0{,}25)\) sekitar \(0{,}5987\), \(N(0{,}05)\) sekitar \(0{,}5199\), \(e^{-0{,}02}\) sekitar \(0{,}9802\), dan \(e^{-0{,}05}\) sekitar \(0{,}9512\), harga opsi beli sekitar \(9{,}23\). <strong>Jawaban:</strong> Kenaikan \(q\) dari \(0\) menjadi \(0{,}02\) menurunkan \(d_1\), \(d_2\), dan harga opsi beli pada contoh ini. <strong>Latihan inti:</strong> Dengan input yang sama, hitung harga opsi jual saat \(q=0{,}02\), lalu bandingkan secara kualitatif dengan harga opsi jual saat \(q=0\).</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai rumus sebagai alat hitung dan tidak membahas penurunan teoretisnya. Estimasi \(q\) dari data pasar, penanganan dividen diskret, kalkulus stokastik, penurunan PDE, metode numerik simulasi, serta strategi perdagangan berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Contoh penggunaan imbal hasil dividen dalam rumus penilaian opsi berkaitan dengan pembahasan Black-Scholes-Merton pada Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengubah \(q\) dalam \(d_1\) tetapi lupa mengubah faktor \(e^{-qT}\) pada harga opsi.</li>
<li>Menggunakan \(d_2=d_1+\sigma\sqrt{T}\), bukan \(d_2=d_1-\sigma\sqrt{T}\).</li>
<li>Menganggap perubahan \(q\) hanya mengubah harga opsi secara langsung, tanpa menyadari bahwa \(d_1\) dan \(d_2\) juga berubah.</li>
<li>Membulatkan nilai antara terlalu dini sehingga hasil akhir bergeser.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 7: Delta opsi sebagai ukuran kepekaan arah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas delta sebagai ukuran perubahan harga opsi ketika harga saham berubah, serta cara membaca dan menjumlahkan delta pada posisi opsi. Rumus dan contoh menggunakan kerangka Black-Scholes untuk opsi Eropa atas saham tanpa dividen, kecuali dinyatakan lain.</p>

<details>
<summary><h3>A. Arti delta opsi beli N(d1) dan rentang nilainya 0 hingga 1</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan delta opsi beli sebagai kepekaan harga opsi terhadap perubahan kecil harga saham. Dalam kerangka Black-Scholes untuk opsi beli Eropa atas saham tanpa dividen, delta dinyatakan dengan \(N(d_1)\) dan bernilai antara 0 dan 1.</p>
<h4>Tujuan</h4>
<p>Memahami makna delta opsi beli, mengenali rumusnya dalam model Black-Scholes, dan menafsirkan batas nilainya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta mengukur perubahan harga opsi untuk perubahan kecil harga saham, dengan faktor lain dianggap tetap.</li>
<li>Untuk opsi beli Eropa tanpa dividen, delta Black-Scholes adalah \(N(d_1)\).</li>
<li>Karena \(N(d_1)\) merupakan fungsi distribusi kumulatif normal baku, nilainya berada antara 0 dan 1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Delta opsi beli, ditulis \(\Delta_c\), adalah turunan parsial harga opsi beli \(C\) terhadap harga saham \(S\), yaitu \(\Delta_c=\frac{\partial C}{\partial S}\). Dalam model Black-Scholes, \(N(x)\) menyatakan fungsi distribusi kumulatif normal baku, sedangkan \(d_1\) menggabungkan harga saham, harga pelaksanaan, waktu hingga jatuh tempo, suku bunga, dan volatilitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk saham tanpa dividen, dengan suku bunga majemuk kontinu \(r\), volatilitas tahunan \(\sigma\), dan waktu hingga jatuh tempo \(T\) dalam tahun:</p>
<p>\[
d_1=\frac{\ln(S/K)+(r+\sigma^2/2)T}{\sigma\sqrt{T}},\qquad
\Delta_c=N(d_1),\qquad 0\lt\Delta_c\lt1.
\]</p>
<p>Hitung \(d_1\) menggunakan input yang sama dengan penilaian Black-Scholes, lalu evaluasi \(N(d_1)\). Nilai delta merupakan sensitivitas lokal pada kondisi input saat itu, bukan rasio tetap untuk semua perubahan harga saham.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S=100\), \(K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\). Maka \(d_1=(0+0{,}05+0{,}02)/0{,}20=0{,}35\), sehingga \(N(0{,}35)\approx0{,}6368\). <strong>Jawaban:</strong> Delta opsi beli sekitar \(0{,}6368\), yang berarti kenaikan kecil harga saham sebesar 1 satuan berkaitan dengan kenaikan harga opsi sekitar 0,6368 satuan, jika input lain tetap. <strong>Latihan inti:</strong> Hitung delta opsi beli untuk input yang sama, tetapi dengan \(S=105\).</p>
<h4>Batas Cakupan</h4>
<p>Rumus di atas berlaku dalam asumsi Black-Scholes yang sesuai, termasuk opsi Eropa dan saham tanpa dividen. Penyesuaian delta untuk dividen dan pengembangan matematis model tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Delta merupakan salah satu ukuran kepekaan yang dibahas dalam literatur derivatif dan digunakan bersama rumus penilaian opsi Black-Scholes [S1], [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap delta sebagai probabilitas pasti bahwa opsi akan berakhir menguntungkan. Delta bukan jaminan hasil akhir.</li>
<li>Menganggap delta tetap ketika harga saham berubah. Delta dapat berubah karena perubahan harga saham maupun faktor lain.</li>
<li>Menggunakan \(N(d_1)\) untuk delta opsi jual. Dalam kerangka ini, delta opsi jual memiliki rumus berbeda.</li>
</ul>
</details>

<details>
<summary><h3>B. Arti delta opsi jual N(d1) - 1 dan rentang nilainya -1 hingga 0</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan delta opsi jual dalam Black-Scholes untuk opsi Eropa atas saham tanpa dividen. Delta tersebut bernilai negatif, dengan rentang antara -1 dan 0, sehingga harga opsi jual umumnya bergerak berlawanan arah dengan harga saham.</p>
<h4>Tujuan</h4>
<p>Mengenali rumus delta opsi jual dan menjelaskan makna tanda negatif serta rentang nilainya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta opsi jual adalah sensitivitas harga opsi jual terhadap harga saham.</li>
<li>Dalam kerangka yang digunakan, delta opsi jual sama dengan \(N(d_1)-1\).</li>
<li>Nilai negatif menunjukkan bahwa kenaikan kecil harga saham berkaitan dengan penurunan harga opsi jual, dengan faktor lain tetap.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Delta opsi jual, ditulis \(\Delta_p\), adalah turunan parsial harga opsi jual \(P\) terhadap harga saham \(S\), yaitu \(\Delta_p=\frac{\partial P}{\partial S}\). Notasi \(N(d_1)\) mengikuti definisi fungsi distribusi kumulatif normal baku pada subbab sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk opsi jual Eropa atas saham tanpa dividen:</p>
<p>\[
\Delta_p=N(d_1)-1,\qquad -1\lt\Delta_p\lt0.
\]</p>
<p>Hitung \(d_1\) dengan input yang sesuai, evaluasi \(N(d_1)\), lalu kurangi hasilnya dari 1. Tanda delta tetap negatif dalam kerangka ini.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan \(S=100\), \(K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\), sehingga \(d_1=0{,}35\) dan \(N(d_1)\approx0{,}6368\). <strong>Jawaban:</strong> Delta opsi jual adalah \(0{,}6368-1=-0{,}3632\). Kenaikan kecil harga saham sebesar 1 satuan berkaitan dengan penurunan harga opsi jual sekitar 0,3632 satuan, jika input lain tetap. <strong>Latihan inti:</strong> Untuk nilai \(N(d_1)=0{,}80\), tentukan delta opsi jual dan jelaskan tandanya.</p>
<h4>Batas Cakupan</h4>
<p>Rumus ini dibatasi pada kerangka Black-Scholes untuk opsi jual Eropa atas saham tanpa dividen. Opsi Amerika dan perlakuan dividen tidak dikembangkan dalam subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Delta opsi jual melengkapi ukuran sensitivitas opsi beli dan merupakan bagian dari pembahasan karakteristik opsi dalam teks derivatif [S1], [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menghilangkan tanda negatif saat menafsirkan delta opsi jual.</li>
<li>Mengartikan besar delta sebagai perubahan harga opsi yang persis untuk pergeseran saham berukuran besar.</li>
<li>Menganggap delta opsi jual selalu sama dengan negatif delta opsi beli pada semua keadaan. Hubungannya bergantung pada kerangka dan asumsi yang digunakan.</li>
</ul>
</details>

<details>
<summary><h3>C. Hubungan posisi uang opsi (ITM, ATM, OTM) dengan besar delta</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghubungkan posisi uang opsi dengan besar delta. Hubungan tersebut membantu membentuk intuisi, tetapi delta juga dipengaruhi waktu hingga jatuh tempo, volatilitas, suku bunga, dan asumsi model.</p>
<h4>Tujuan</h4>
<p>Menjelaskan kecenderungan besar delta opsi beli dan opsi jual ketika opsi berada dalam posisi ITM, ATM, atau OTM.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Opsi beli ITM cenderung memiliki delta mendekati 1, sedangkan opsi beli OTM cenderung memiliki delta mendekati 0.</li>
<li>Opsi jual ITM cenderung memiliki delta mendekati -1, sedangkan opsi jual OTM cenderung memiliki delta mendekati 0.</li>
<li>Opsi ATM sering memiliki delta yang berada di antara nilai ekstrem tersebut, tetapi tidak selalu tepat 0,5 atau -0,5.</li>
<li>Posisi uang mengacu pada hubungan harga saham saat ini dengan harga pelaksanaan, bukan pada keuntungan bersih setelah premi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ITM (in the money) berarti opsi beli memiliki \(S\gt K\), atau opsi jual memiliki \(S\lt K\). ATM (at the money) berarti \(S\) berada dekat \(K\). OTM (out of the money) berarti opsi beli memiliki \(S\lt K\), atau opsi jual memiliki \(S\gt K\). Istilah “besar delta” pada opsi jual merujuk pada nilai absolut \(|\Delta_p|\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(\Delta_c=N(d_1)\) dan \(\Delta_p=N(d_1)-1\), lalu tafsirkan tanda serta besar delta. Untuk opsi beli, nilai delta berada antara 0 dan 1; untuk opsi jual, nilainya berada antara -1 dan 0. Posisi uang memberi petunjuk kecenderungan, bukan nilai delta yang dapat ditentukan tanpa input model lainnya.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dalam contoh \(S=100\), \(K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\), opsi berada dekat ATM. Hasilnya adalah delta beli sekitar \(0{,}6368\) dan delta jual sekitar \(-0{,}3632\). <strong>Jawaban:</strong> Kedua nilai tersebut tidak tepat \(0{,}5\) dan \(-0{,}5\), antara lain karena \(d_1\) dipengaruhi suku bunga dan volatilitas selain posisi relatif \(S\) terhadap \(K\). <strong>Latihan inti:</strong> Jelaskan kecenderungan delta opsi beli dan jual ketika harga saham jauh di atas harga pelaksanaan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini bersifat kualitatif dan tidak menyajikan tabel delta untuk seluruh kombinasi input. Penentuan nilai tertentu memerlukan perhitungan berdasarkan model dan asumsi yang dinyatakan.</p>
<h4>Keterkaitan</h4>
<p>Hubungan antara posisi uang, waktu, volatilitas, dan sensitivitas opsi dibahas dalam literatur pasar derivatif [S1], [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menyamakan opsi ATM dengan delta yang selalu tepat 0,5 untuk opsi beli.</li>
<li>Menganggap status ITM berarti opsi pasti menghasilkan laba setelah premi diperhitungkan.</li>
<li>Membandingkan delta opsi jual tanpa memperhatikan bahwa tandanya negatif; gunakan nilai absolut bila yang dibandingkan adalah besar sensitivitas.</li>
</ul>
</details>

<details>
<summary><h3>D. Aproksimasi perubahan harga opsi untuk pergeseran harga saham kecil</h3></summary>
<p><strong>Brief:</strong> Delta dapat digunakan untuk memperkirakan perubahan harga opsi akibat perubahan kecil harga saham. Perkiraan ini merupakan pendekatan lokal di sekitar kondisi awal, bukan hasil yang dijamin sama dengan perubahan harga opsi sebenarnya.</p>
<h4>Tujuan</h4>
<p>Menggunakan delta untuk menghitung pendekatan perubahan harga opsi ketika harga saham bergeser sedikit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perkiraan linear mengalikan delta dengan perubahan harga saham.</li>
<li>Tanda delta menentukan arah perkiraan perubahan harga opsi.</li>
<li>Perkiraan makin perlu ditafsirkan hati-hati ketika pergeseran harga saham membesar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(\Delta S\) adalah perubahan harga saham, sedangkan \(\Delta C\) dan \(\Delta P\) masing-masing adalah perkiraan perubahan harga opsi beli dan opsi jual. Delta yang digunakan adalah delta pada titik awal perhitungan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pergeseran kecil harga saham, pendekatan linear adalah:</p>
<p>\[
\Delta C\approx\Delta_c\,\Delta S,\qquad
\Delta P\approx\Delta_p\,\Delta S.
\]</p>
<p>Kalikan delta saat ini dengan perubahan harga saham yang diasumsikan. Hasilnya memperkirakan perubahan harga opsi, bukan harga opsi baru secara tepat.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika delta opsi beli \(0{,}6368\) dan harga saham naik 1 satuan, maka \(\Delta C\approx0{,}6368\times1=0{,}6368\). <strong>Jawaban:</strong> Perkiraan kenaikan harga opsi beli adalah sekitar 0,6368 satuan. <strong>Latihan inti:</strong> Dengan delta opsi jual \(-0{,}3632\), perkirakan perubahan harga opsi jika harga saham turun 0,50 satuan.</p>
<h4>Batas Cakupan</h4>
<p>Perkiraan ini mengisolasi perubahan harga saham dengan faktor lain dianggap tetap. Perubahan volatilitas, waktu, suku bunga, dan faktor lain tidak dimasukkan ke dalam perkiraan linear sederhana tersebut.</p>
<h4>Keterkaitan</h4>
<p>Penggunaan delta untuk mengukur sensitivitas lokal harga opsi merupakan penerapan praktis konsep sensitivitas dalam literatur derivatif [S1], [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap tanda \(\Delta S\) tidak berpengaruh. Penurunan harga saham berarti \(\Delta S\) bernilai negatif.</li>
<li>Menggunakan delta opsi beli untuk memperkirakan perubahan harga opsi jual, atau sebaliknya.</li>
<li>Menyebut perkiraan linear sebagai perubahan harga yang pasti.</li>
</ul>
</details>

<details>
<summary><h3>E. Delta sebagai indeks posisi portofolio multi-kontrak</h3></summary>
<p><strong>Brief:</strong> Delta posisi portofolio dapat dihitung dengan menjumlahkan kontribusi delta dari setiap posisi, setelah memperhitungkan jumlah kontrak dan ukuran kontrak. Nilai gabungan ini merangkum kepekaan arah portofolio terhadap perubahan kecil harga saham.</p>
<h4>Tujuan</h4>
<p>Menghitung delta gabungan posisi yang terdiri atas beberapa kontrak opsi dan memahami cara menafsirkan nilainya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Posisi beli kontrak berkontribusi dengan tanda positif sesuai delta opsi; posisi jual kontrak membalik tanda kontribusinya.</li>
<li>Jumlah kontrak dan pengali kontrak harus diperhitungkan.</li>
<li>Delta gabungan menunjukkan perkiraan kepekaan lokal portofolio, bukan ukuran seluruh risiko portofolio.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(n_i\) menyatakan jumlah kontrak pada posisi ke-\(i\), dengan tanda positif untuk posisi beli dan negatif untuk posisi jual. \(m_i\) adalah jumlah unit saham yang diwakili setiap kontrak, dan \(\Delta_i\) adalah delta per unit opsi. Delta portofolio dalam unit saham setara dinyatakan sebagai \(\Delta_{\text{port}}=\sum_i n_i m_i\Delta_i\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk portofolio berisi beberapa posisi opsi atas saham yang sama:</p>
<p>\[
\Delta_{\text{port}}=\sum_i n_i m_i\Delta_i.
\]</p>
<p>Tentukan tanda posisi, kalikan jumlah kontrak dengan pengali kontrak dan delta per unit, lalu jumlahkan semua kontribusi. Jika portofolio juga memiliki saham, jumlah saham tersebut dapat ditambahkan sebagai kontribusi delta saham sebesar satu per saham.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Seorang investor memegang 2 kontrak opsi beli dengan delta \(0{,}60\), 1 kontrak opsi jual dengan delta \(-0{,}40\), dan setiap kontrak mewakili 100 saham. <strong>Jawaban:</strong> Delta gabungan adalah \(2\times100\times0{,}60+1\times100\times(-0{,}40)=80\) unit saham setara. <strong>Latihan inti:</strong> Hitung delta gabungan jika investor menjual 1 kontrak opsi beli dengan delta \(0{,}60\), sementara posisi lainnya tetap.</p>
<h4>Batas Cakupan</h4>
<p>Penghitungan ini menggabungkan sensitivitas terhadap harga saham pada satu titik waktu dan satu set input. Pembahasan strategi lindung nilai, penyesuaian portofolio, dan pengelolaan risiko yang lebih luas tidak disajikan di sini.</p>
<h4>Keterkaitan</h4>
<p>Delta dan sensitivitas posisi opsi digunakan dalam pengukuran eksposur portofolio derivatif sebagaimana dibahas dalam teks derivatif [S1], [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengabaikan tanda posisi jual, sehingga kontribusi delta opsi yang dijual tidak dibalik.</li>
<li>Lupa mengalikan delta per unit dengan jumlah kontrak dan pengali kontrak.</li>
<li>Menganggap delta gabungan sebagai ukuran lengkap risiko, padahal ukuran ini hanya merangkum sensitivitas terhadap perubahan kecil harga saham pada kondisi saat itu.</li>
</ul>
</details>

<details>
<summary><h3>F. Keterbatasan aproksimasi linier saat pergerakan harga saham besar</h3></summary>
<p><strong>Brief:</strong> Aproksimasi linear berdasarkan delta menganggap sensitivitas di sekitar titik awal dapat digunakan untuk memperkirakan perubahan harga opsi. Ketika pergerakan harga saham besar, delta dapat berubah sehingga hasil perkiraan menyimpang dari perubahan harga opsi sebenarnya.</p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa pendekatan delta saja memiliki keterbatasan untuk pergerakan harga saham yang besar dan mengenali akibatnya bagi interpretasi perkiraan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta berubah ketika harga saham berubah.</li>
<li>Aproksimasi linear menggunakan delta awal dan tidak memperbarui sensitivitas sepanjang pergerakan.</li>
<li>Selisih antara perkiraan linear dan perubahan sebenarnya dapat membesar ketika pergerakan harga saham lebih besar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aproksimasi linear adalah perkiraan perubahan harga opsi dengan mengalikan delta awal dan \(\Delta S\). Perubahan harga opsi sebenarnya juga dipengaruhi bentuk hubungan harga opsi terhadap harga saham; karena itu, kemiringan lokal yang digunakan oleh delta awal tidak selalu mewakili seluruh rentang pergerakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk perkiraan dasar, gunakan:</p>
<p>\[
\Delta V\approx\Delta\,\Delta S.
\]</p>
<p>Gunakan rumus tersebut sebagai perkiraan lokal dan nyatakan asumsi bahwa input lain tetap. Untuk pergerakan yang tidak kecil, jangan menyajikan hasilnya sebagai perubahan pasti; penilaian yang lebih teliti berada di luar cakupan bab ini.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika delta awal opsi beli \(0{,}6368\) dan harga saham naik 10 satuan, perkiraan linear adalah \(0{,}6368\times10=6{,}368\) satuan. <strong>Jawaban:</strong> Nilai 6,368 adalah perkiraan berdasarkan delta awal saja; nilai tersebut tidak menjamin perubahan harga opsi sebenarnya karena delta dapat berubah selama harga saham bergerak. <strong>Latihan inti:</strong> Jelaskan mengapa memperbarui delta setelah perubahan harga saham dapat menghasilkan perkiraan berbeda dari penggunaan delta awal untuk seluruh pergerakan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas keterbatasan secara kualitatif. Pengembangan pendekatan orde lebih tinggi dan metode numerik untuk menghitung ulang nilai opsi tidak dibahas dalam bab ini.</p>
<h4>Keterkaitan</h4>
<p>Pembahasan sensitivitas harga opsi dan perubahan ukuran sensitivitas seiring perubahan kondisi pasar merupakan bagian dari analisis risiko derivatif [S1], [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menggunakan delta awal untuk pergerakan besar tanpa menyebut bahwa hasilnya hanya perkiraan.</li>
<li>Menganggap selisih antara perkiraan dan hasil aktual selalu disebabkan kesalahan aritmetika. Perbedaan dapat muncul karena pendekatan linear memang memiliki keterbatasan.</li>
<li>Mengabaikan perubahan faktor lain ketika membandingkan perkiraan dengan perubahan harga opsi yang diamati.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 8: Lindung nilai delta (delta hedging) secara konseptual</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara memahami dan menghitung lindung nilai delta secara awal, terutama dari sudut pandang penerbit opsi. Delta adalah ukuran sensitivitas harga opsi terhadap perubahan kecil harga saham, bukan jaminan bahwa risiko hilang sepenuhnya.</p>

<details>
<summary><h3>A. Tujuan membentuk portofolio netral delta bagi penerbit opsi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan alasan penerbit opsi menggunakan saham untuk mengimbangi sensitivitas nilai kewajiban opsi terhadap perubahan harga saham.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penerbit opsi dapat memiliki kewajiban yang nilainya berubah ketika harga saham berubah.</li>
<li>Delta mengukur perubahan perkiraan nilai opsi untuk perubahan kecil pada harga saham, dengan faktor lain dianggap tetap.</li>
<li>Posisi saham dapat dipadukan dengan posisi opsi agar delta gabungan mendekati nol.</li>
<li>Netral delta hanya menggambarkan sensitivitas lokal pada saat pengukuran, bukan penghapusan seluruh risiko.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Delta opsi ditulis \(\Delta_{\text{opsi}}\). Delta saham biasa per lembar adalah 1. Delta portofolio gabungan adalah jumlah delta semua posisi, setelah memperhitungkan arah posisi dan jumlah unitnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk posisi yang dinyatakan dalam unit sebanding, delta gabungan dapat ditulis sebagai \(\Delta_{\text{gabungan}}=\Delta_{\text{opsi}}+\Delta_{\text{saham}}\). Tujuan awal lindung nilai adalah memilih posisi saham sehingga \(\Delta_{\text{gabungan}}\) mendekati 0. Untuk kewajiban opsi penerbit, hitung dahulu delta posisi opsi, lalu pilih posisi saham dengan delta yang berlawanan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Penerbit memiliki kewajiban setara satu opsi beli dengan delta \(+0{,}60\) pada skala satu opsi per lembar saham. <strong>Jawaban:</strong> Kewajiban itu memiliki sensitivitas positif \(+0{,}60\); posisi saham jual sebesar 0,60 lembar pada skala yang sama menghasilkan delta gabungan \(+0{,}60-0{,}60=0\). <strong>Latihan inti:</strong> Jika delta kewajiban opsi adalah \(+0{,}35\), tentukan delta posisi saham yang mengimbanginya.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini bersifat konseptual dan tidak menurunkan rumus delta dari persamaan diferensial. Netral delta tidak berarti portofolio bebas dari perubahan volatilitas, waktu, suku bunga, atau risiko perubahan harga yang lebih besar.</p>
<h4>Keterkaitan</h4>
<p>Konsep delta dan penggunaan saham untuk mengimbangi sensitivitas opsi dibahas dalam pengantar pengelolaan risiko opsi, antara lain oleh Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap netral delta berarti tidak ada risiko.</li>
<li>Mengabaikan apakah posisi opsi merupakan kewajiban penerbit atau aset pemegang opsi.</li>
<li>Menganggap delta tetap meskipun harga saham dan waktu berubah.</li>
</ul>
</details>

<details>
<summary><h3>B. Menentukan jumlah lembar saham untuk menetralkan posisi opsi jual atau beli</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan cara menentukan arah dan jumlah saham yang diperlukan untuk mengimbangi delta suatu posisi opsi beli atau opsi jual.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta opsi beli umumnya positif bagi posisi beli opsi beli.</li>
<li>Delta opsi jual umumnya negatif bagi posisi beli opsi jual.</li>
<li>Posisi jual opsi membalik tanda delta dari posisi beli opsi yang sama.</li>
<li>Jumlah saham penyeimbang ditentukan dengan menjumlahkan delta posisi opsi dan delta saham.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan \(\Delta_c\) untuk delta opsi beli dan \(\Delta_p\) untuk delta opsi jual pada posisi beli. Banyaknya saham dinyatakan dengan \(n_S\): nilai positif berarti membeli saham, sedangkan nilai negatif berarti menjual atau mengambil posisi jual saham.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk satu posisi opsi yang delta totalnya \(\Delta_{\text{posisi opsi}}\), jumlah saham penyeimbang secara konseptual adalah \(n_S=-\Delta_{\text{posisi opsi}}\). Untuk beberapa posisi opsi, jumlahkan dahulu deltanya, termasuk tanda posisi beli atau jual, kemudian pilih \(n_S\) agar \(\Delta_{\text{gabungan}}=\Delta_{\text{posisi opsi}}+n_S=0\). Untuk opsi jual beli saham standar tanpa dividen, delta opsi beli berada di antara 0 dan 1, sedangkan delta opsi jual berada di antara -1 dan 0.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Posisi beli satu opsi jual memiliki delta \(-0{,}40\) pada skala satu opsi per lembar saham. <strong>Jawaban:</strong> Untuk menetralkan delta tersebut, diperlukan posisi beli \(0{,}40\) lembar saham pada skala yang sama, sehingga \(-0{,}40+0{,}40=0\). <strong>Latihan inti:</strong> Jika penerbit menjual opsi beli dengan delta posisi kewajiban \(-0{,}72\), tentukan arah posisi saham yang dibutuhkan untuk mengimbangi delta kewajiban tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Rumus jumlah saham ini merupakan hubungan delta awal yang disederhanakan. Penerapan nyata perlu memperhitungkan ukuran kontrak, jumlah kontrak, biaya transaksi, dan perubahan delta dari waktu ke waktu.</p>
<h4>Keterkaitan</h4>
<p>Konvensi tanda delta opsi beli dan opsi jual serta penggunaannya dalam lindung nilai dijelaskan dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menggunakan tanda delta opsi beli untuk opsi jual tanpa memeriksa arah posisinya.</li>
<li>Membalik tanda lagi padahal delta posisi sudah dihitung sebagai posisi jual.</li>
<li>Menyamakan delta per opsi dengan jumlah lembar saham untuk kontrak yang memiliki pengganda.</li>
</ul>
</details>

<details>
<summary><h3>C. Pengaruh pengganda kontrak (contract multiplier) dalam lindung nilai nyata</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa delta per lembar saham perlu disesuaikan dengan jumlah kontrak dan pengganda kontrak sebelum menghitung posisi saham nyata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta model biasanya dinyatakan untuk satu unit opsi yang mendasari sejumlah saham tertentu.</li>
<li>Pengganda kontrak menyatakan jumlah unit saham yang diwakili oleh satu kontrak.</li>
<li>Delta total kontrak diperoleh dengan mengalikan delta per unit, jumlah kontrak, dan pengganda.</li>
<li>Delta saham per lembar tetap 1, sehingga hasil penghitungan dapat dinyatakan sebagai jumlah lembar saham.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(\Delta_{\text{unit}}\) adalah delta per unit opsi, \(M\) adalah pengganda kontrak dalam lembar saham per kontrak, dan \(N\) adalah jumlah kontrak. Delta total posisi opsi adalah \(\Delta_{\text{total}}=N\times M\times\Delta_{\text{unit}}\), dengan tanda delta mengikuti arah posisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung delta per unit terlebih dahulu. Kalikan hasilnya dengan pengganda kontrak dan jumlah kontrak untuk memperoleh delta total dalam ekuivalen lembar saham. Pilih posisi saham sebesar kebalikan delta total tersebut. Pengganda yang digunakan harus sesuai dengan spesifikasi instrumen yang sebenarnya.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Satu kontrak dengan pengganda 100 saham memiliki delta opsi beli \(+0{,}55\) bagi pemegang kontrak. <strong>Jawaban:</strong> Delta kontrak adalah \(100\times0{,}55=+55\) ekuivalen lembar saham; posisi pemegang kontrak memerlukan jual 55 lembar saham untuk mengimbangi delta awalnya. <strong>Latihan inti:</strong> Hitung delta total dua kontrak, masing-masing dengan pengganda 100 dan delta per unit \(-0{,}30\), lalu tentukan posisi saham penyeimbang.</p>
<h4>Batas Cakupan</h4>
<p>Nilai pengganda 100 digunakan hanya sebagai contoh hitung. Pengganda dan ketentuan kontrak dapat berbeda menurut instrumen dan pasar, sehingga spesifikasi kontrak perlu diperiksa sebelum melakukan penghitungan nyata.</p>
<h4>Keterkaitan</h4>
<p>Penggunaan ukuran kontrak dan sensitivitas opsi dalam pengelolaan posisi derivatif dibahas dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Lupa mengalikan delta per unit dengan pengganda kontrak.</li>
<li>Mengalikan dengan jumlah kontrak tetapi mengabaikan arah posisi beli atau jual.</li>
<li>Menganggap semua kontrak selalu mewakili 100 lembar saham.</li>
</ul>
</details>

<details>
<summary><h3>D. Arti tanda positif dan negatif pada delta portofolio gabungan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membantu pembaca menafsirkan tanda delta portofolio sebagai petunjuk arah sensitivitas awal terhadap perubahan harga saham.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta positif menunjukkan nilai portofolio cenderung meningkat ketika harga saham naik sedikit, dengan faktor lain dianggap tetap.</li>
<li>Delta negatif menunjukkan nilai portofolio cenderung menurun ketika harga saham naik sedikit, dengan faktor lain dianggap tetap.</li>
<li>Delta nol menunjukkan sensitivitas orde pertama terhadap perubahan kecil harga saham telah diimbangi pada titik pengukuran.</li>
<li>Tanda delta bukan ukuran keuntungan pasti dan tidak menggambarkan seluruh risiko portofolio.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk nilai portofolio \(V\) dan harga saham \(S\), delta portofolio secara konseptual adalah sensitivitas \(V\) terhadap \(S\), ditulis \(\Delta_{\text{portofolio}}\). Interpretasi tanda berlaku dengan asumsi faktor lain, seperti volatilitas dan waktu, tidak berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan perubahan nilai untuk perubahan kecil harga saham dapat ditulis \(\Delta V\approx\Delta_{\text{portofolio}}\times\Delta S\). Jika \(\Delta_{\text{portofolio}}\gt0\), kenaikan kecil \(S\) berkaitan dengan kenaikan perkiraan \(V\); jika \(\Delta_{\text{portofolio}}\lt0\), arah perkiraan perubahan \(V\) berlawanan. Jika delta gabungan mendekati nol, perubahan orde pertama tersebut diperkirakan kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Portofolio memiliki delta \(+40\) ekuivalen lembar saham dan harga saham naik 1 satuan harga. <strong>Jawaban:</strong> Perubahan nilai yang diperkirakan secara lokal sekitar \(+40\times1=+40\) satuan nilai, dengan asumsi faktor lain tetap. <strong>Latihan inti:</strong> Tafsirkan arah perkiraan perubahan nilai jika delta portofolio \(-25\) dan harga saham naik 2 satuan harga.</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan ini merupakan perkiraan lokal, bukan prediksi tepat untuk perubahan besar. Delta dapat berubah ketika harga saham bergerak, dan faktor lain juga dapat memengaruhi nilai portofolio.</p>
<h4>Keterkaitan</h4>
<p>Interpretasi sensitivitas opsi dan penggunaan delta sebagai ukuran risiko dibahas dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap delta positif menjamin portofolio selalu untung ketika saham naik.</li>
<li>Mengartikan delta nol sebagai nilai portofolio tidak dapat berubah.</li>
<li>Menggunakan perkiraan lokal untuk menyimpulkan perubahan nilai akibat pergerakan harga yang besar.</li>
</ul>
</details>

<details>
<summary><h3>E. Contoh terhitung lindung nilai delta awal satu kontrak opsi beli</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan delta opsi beli, pengganda kontrak, arah posisi penerbit, dan jumlah saham penyeimbang dalam satu contoh hitung awal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta opsi beli dapat dihitung dari input model Black-Scholes dalam kondisi asumsi tertentu.</li>
<li>Delta pemegang opsi beli dan delta kewajiban penerbit opsi beli memiliki tanda berlawanan.</li>
<li>Pengganda kontrak mengubah delta per unit menjadi sensitivitas seluruh kontrak.</li>
<li>Posisi saham penyeimbang berlawanan tanda dengan delta posisi opsi yang hendak dilindungi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam contoh ini, \(S_0\) adalah harga saham saat ini, \(K\) adalah harga pelaksanaan, \(r\) adalah suku bunga bebas risiko majemuk kontinu, \(q\) adalah imbal hasil dividen kontinu, \(\sigma\) adalah volatilitas tahunan, dan \(T\) adalah waktu jatuh tempo dalam tahun. Untuk opsi beli Eropa, \(d_1=[\ln(S_0/K)+(r-q+\sigma^2/2)T]/(\sigma\sqrt{T})\), sedangkan delta pemegang opsi adalah \(e^{-qT}N(d_1)\), dengan \(N\) fungsi distribusi kumulatif normal baku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung \(d_1\), lalu cari \(N(d_1)\) dari tabel atau kalkulator distribusi normal. Kalikan delta per unit dengan pengganda kontrak dan jumlah kontrak. Untuk penerbit yang menjual opsi, delta posisi opsi bernilai negatif dari delta pemegang opsi; beli saham sejumlah nilai absolut delta total untuk mengimbangi sensitivitas awal tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pertimbangkan satu opsi beli Eropa dengan \(S_0=100\), \(K=100\), \(r=0{,}05\), \(q=0\), \(\sigma=0{,}20\), dan \(T=1\) tahun. Maka \(d_1=[\ln(1)+(0{,}05+0{,}20^2/2)\times1]/(0{,}20\sqrt{1})=0{,}35\), dan \(N(0{,}35)\approx0{,}6368\). Dengan pengganda kontrak 100 saham, delta pemegang satu kontrak sekitar \(+63{,}68\) lembar ekuivalen. <strong>Jawaban:</strong> Penerbit yang menjual satu kontrak memiliki delta sekitar \(-63{,}68\) lembar ekuivalen, sehingga pembelian sekitar 63,68 lembar saham menghasilkan delta gabungan awal mendekati nol. <strong>Latihan inti:</strong> Dengan input yang sama, tentukan delta pemegang satu kontrak jika penggandanya 50 saham, lalu nyatakan jumlah saham yang secara konseptual dibeli penerbit untuk mengimbangi delta kewajibannya.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan opsi beli Eropa, asumsi Black-Scholes, dan parameter yang dinyatakan secara eksplisit. Perhitungan menunjukkan lindung nilai awal saja. Penyesuaian berikutnya, biaya transaksi, kemungkinan keterbatasan jumlah lembar saham, serta lindung nilai terhadap risiko selain delta tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Rumus opsi beli Eropa dan delta dalam kerangka Black-Scholes dibahas oleh Hull [S1] dan McDonald [S2]. Penghitungan faktor suku bunga dan nilai waktu juga berkaitan dengan dasar teori bunga dalam Kellison [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menggunakan delta pemegang opsi sebagai delta kewajiban penerbit tanpa membalik tanda.</li>
<li>Mengabaikan pengganda kontrak 100 saham dalam contoh.</li>
<li>Menganggap hasil 63,68 lembar sebagai instruksi perdagangan yang selalu dapat dilaksanakan tepat, tanpa mempertimbangkan ketentuan pasar dan jumlah saham yang dapat diperdagangkan.</li>
<li>Menganggap lindung nilai awal tetap netral setelah harga saham atau waktu berubah.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 9: Penyesuaian lindung nilai berkala (rebalancing)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa lindung nilai delta perlu diperiksa dan disesuaikan ketika harga saham atau waktu berubah. Contoh berfokus pada keputusan praktis untuk posisi short call, tanpa membahas kalkulus stokastik atau penurunan model.</p>

<details>
<summary><h3>A. Mengapa delta berubah setiap kali harga saham atau waktu bergeser</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami bahwa delta opsi bukan angka tetap. Perubahan harga saham dan berlalunya waktu dapat mengubah jumlah saham yang diperlukan untuk mengimbangi sensitivitas harga opsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta mengukur perkiraan perubahan harga opsi untuk perubahan kecil pada harga saham, dengan faktor lain dianggap tetap.</li>
<li>Untuk call, delta umumnya meningkat ketika harga saham naik dan menurun ketika harga saham turun.</li>
<li>Delta juga dapat berubah seiring waktu menuju jatuh tempo, meskipun harga saham tidak bergerak.</li>
<li>Perubahan volatilitas dan suku bunga juga dapat memengaruhi delta.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Delta call ditulis \(\Delta_c\). Dalam kerangka Black-Scholes untuk call Eropa tanpa dividen, \(\Delta_c=N(d_1)\), dengan \(N\) sebagai fungsi distribusi kumulatif normal baku. Delta berada di antara 0 dan 1. Rumus ini menghasilkan ukuran sensitivitas berdasarkan asumsi model, bukan jaminan perubahan harga yang tepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk posisi short satu call, jumlah saham yang secara lokal mengimbangi sensitivitas harga opsi adalah sekitar \(\Delta_c\) saham untuk setiap satu unit opsi, dengan asumsi ukuran kontrak satu saham. Dalam praktik, kontrak opsi biasanya mewakili sejumlah saham tertentu, sehingga jumlah saham lindung nilai perlu disesuaikan dengan pengali kontrak.</p>
<ol>
<li>Periksa delta terkini dari model atau sumber harga yang digunakan.</li>
<li>Kalikan delta dengan jumlah opsi dan pengali kontrak untuk memperoleh sasaran jumlah saham.</li>
<li>Bandingkan sasaran tersebut dengan posisi saham yang sudah dimiliki.</li>
<li>Tinjau kembali ketika harga, waktu, volatilitas, atau kondisi posisi berubah.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan satu call mewakili satu saham dan delta modelnya 0,60. Untuk mengimbangi sensitivitas lokal posisi short satu call, sasaran awalnya adalah memegang 0,60 saham. Jika kontrak mewakili 100 saham, sasaran yang setara adalah 60 saham. <strong>Jawaban:</strong> Kedua jumlah tersebut konsisten setelah memperhitungkan pengali kontrak. <strong>Latihan inti:</strong> Jika delta berubah dari 0,60 menjadi 0,68 untuk kontrak berpengali 100, berapa saham tambahan yang diperlukan untuk mencapai sasaran lindung nilai terbaru?</p>
<h4>Batas Cakupan</h4>
<p>Bab ini menggunakan delta sebagai ukuran sensitivitas praktis. Penurunan matematis Black-Scholes dan pembahasan lengkap faktor-faktor yang memengaruhi seluruh ukuran sensitivitas berada di luar cakupan pengantar ini.</p>
<h4>Keterkaitan</h4>
<p>Konsep delta sebagai ukuran sensitivitas dan penggunaannya dalam lindung nilai dibahas dalam literatur derivatif, termasuk Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap delta tetap sama sampai opsi jatuh tempo.</li>
<li>Mengira delta merupakan probabilitas pasti opsi berakhir menguntungkan.</li>
<li>Melupakan pengali kontrak ketika mengubah delta menjadi jumlah saham.</li>
<li>Menganggap penyesuaian delta menghilangkan seluruh risiko posisi.</li>
</ul>
</details>

<details>
<summary><h3>B. Logika membeli saham saat naik dan menjual saat turun pada short call</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arah penyesuaian saham untuk mengimbangi posisi short call ketika delta call berubah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Posisi short call memiliki sensitivitas negatif terhadap kenaikan harga saham.</li>
<li>Saham yang dipegang sebagai lindung nilai memberi sensitivitas positif terhadap harga saham.</li>
<li>Ketika harga naik, delta call umumnya naik sehingga jumlah saham lindung nilai perlu ditambah.</li>
<li>Ketika harga turun, delta call umumnya turun sehingga sebagian saham lindung nilai dapat dijual.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan investor short \(n\) call dengan pengali kontrak \(m\). Sasaran saham untuk lindung nilai delta sederhana adalah \(H=n\,m\,\Delta_c\). Perubahan sasaran, bukan semata-mata perubahan harga saham, menentukan penyesuaian jumlah saham.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Hitung sasaran saham berdasarkan delta terkini.</li>
<li>Bandingkan dengan jumlah saham yang telah dimiliki.</li>
<li>Jika sasaran baru lebih besar, beli selisih saham; jika lebih kecil, jual selisihnya.</li>
<li>Catat harga pelaksanaan transaksi serta biaya yang terkait.</li>
</ol>
<p>Logika ini bersifat lokal: saham membantu mengimbangi perubahan kecil pada nilai call di sekitar keadaan saat ini. Penyesuaian tidak memastikan portofolio netral terhadap semua perubahan harga atau waktu.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor short satu call dengan pengali 100 dan delta 0,60, serta memegang 60 saham. Setelah harga saham naik, delta call menjadi 0,68. Sasaran baru adalah \(0,68 \times 100=68\) saham, sehingga investor membeli 8 saham. <strong>Jawaban:</strong> Setelah pembelian, posisi mencapai sasaran 68 saham. <strong>Latihan inti:</strong> Jika delta kemudian turun menjadi 0,52, berapa saham yang perlu dijual dari posisi 68 saham untuk kembali ke sasaran?</p>
<h4>Batas Cakupan</h4>
<p>Contoh mengasumsikan satu posisi call dan satu saham sebagai instrumen lindung nilai, serta mengabaikan dividen, biaya pendanaan, pajak, dan kendala jumlah saham pecahan.</p>
<h4>Keterkaitan</h4>
<p>Penerapan delta untuk mengelola eksposur opsi merupakan bagian dari pembahasan lindung nilai dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Membeli saham hanya karena harga saham naik, tanpa memeriksa perubahan delta dan sasaran posisi.</li>
<li>Menggunakan arah penyesuaian yang terbalik: pada short call, kenaikan delta biasanya menuntut pembelian saham tambahan.</li>
<li>Mengira jumlah saham yang dibeli akan selalu sama dengan perubahan harga saham.</li>
<li>Mengabaikan ukuran kontrak saat menghitung jumlah saham.</li>
</ul>
</details>

<details>
<summary><h3>C. Biaya transaksi dan dilema frekuensi penyesuaian harian vs mingguan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menimbang manfaat penyesuaian yang lebih sering terhadap biaya, beban operasional, dan risiko bahwa delta berubah di antara waktu pemeriksaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyesuaian harian dapat membuat posisi lebih dekat dengan sasaran delta pada waktu pemeriksaan.</li>
<li>Penyesuaian lebih sering biasanya meningkatkan jumlah transaksi dan biaya terkait.</li>
<li>Penyesuaian mingguan dapat mengurangi aktivitas transaksi, tetapi posisi dapat menyimpang lebih lama dari sasaran.</li>
<li>Tidak ada frekuensi yang selalu tepat untuk setiap investor dan kondisi pasar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya transaksi mencakup komisi dan biaya lain yang timbul saat membeli atau menjual saham. Selisih harga beli dan jual serta dampak pelaksanaan transaksi juga dapat memengaruhi hasil. Frekuensi penyesuaian adalah seberapa sering posisi diperiksa dan, bila perlu, diubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan sederhana biaya komisi proporsional dapat ditulis sebagai:</p>
<p>\(\text{biaya transaksi} \approx \text{nilai transaksi} \times \text{tarif biaya}\)</p>
<p>Untuk menilai jadwal penyesuaian, tetapkan waktu pemeriksaan, ambang penyimpangan delta yang dapat diterima, dan perkiraan biaya sebelum transaksi. Periksa juga apakah kondisi pasar atau ukuran posisi memerlukan peninjauan di luar jadwal rutin.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli 8 saham pada harga Rp100.000 per saham. Dengan asumsi komisi 0,1% dari nilai transaksi, nilai transaksi adalah Rp800.000 dan komisinya Rp800. <strong>Jawaban:</strong> Komisi untuk pembelian itu adalah Rp800, belum termasuk biaya lain yang mungkin berlaku. <strong>Latihan inti:</strong> Hitung komisi dengan tarif yang sama jika penyesuaian mingguan memerlukan transaksi 20 saham pada harga Rp100.000 per saham.</p>
<h4>Batas Cakupan</h4>
<p>Contoh biaya hanya menggunakan komisi proporsional untuk ilustrasi. Bab ini tidak menetapkan frekuensi optimal dan tidak memberikan rekomendasi perdagangan; keputusan aktual bergantung pada biaya, sasaran risiko, likuiditas, dan aturan yang berlaku.</p>
<h4>Keterkaitan</h4>
<p>Pembahasan pengelolaan posisi derivatif dan pertimbangan praktik lindung nilai dapat ditelusuri dalam Hull [S1] serta McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap penyesuaian harian selalu lebih baik karena lebih sering.</li>
<li>Membandingkan frekuensi tanpa memperhitungkan jumlah dan nilai transaksi.</li>
<li>Mengabaikan selisih harga beli dan jual serta biaya pelaksanaan.</li>
<li>Menganggap biaya transaksi sebagai satu-satunya sumber risiko penyesuaian.</li>
</ul>
</details>

<details>
<summary><h3>D. Dampak lonjakan harga mendadak (gap risk) terhadap portofolio hedged</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami bahwa lindung nilai delta yang sesuai sebelum lonjakan harga dapat menjadi tidak sesuai sesudahnya, terutama ketika penyesuaian hanya dilakukan secara berkala.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gap risk adalah risiko perubahan harga yang mendadak sehingga tidak ada kesempatan praktis untuk menyesuaikan posisi secara bertahap pada setiap tingkat harga di antaranya.</li>
<li>Delta dapat berubah ketika harga melonjak.</li>
<li>Saham lindung nilai yang jumlahnya ditetapkan sebelum lonjakan mungkin tidak lagi sesuai dengan delta terbaru.</li>
<li>Lindung nilai delta mengurangi sensitivitas lokal, tetapi tidak meniadakan seluruh risiko pergerakan harga.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gap risk merujuk pada risiko yang timbul saat harga bergerak secara diskret atau melompat antara dua waktu pengamatan. Penyimpangan lindung nilai adalah selisih antara jumlah saham yang dimiliki dan jumlah saham sasaran setelah perubahan kondisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk posisi short call, bandingkan jumlah saham yang telah dimiliki dengan sasaran baru \(H=n\,m\,\Delta_c\). Selisih sasaran tersebut menunjukkan kekurangan atau kelebihan saham menurut delta terbaru. Perhitungan ini tidak mengukur seluruh kerugian portofolio akibat lonjakan.</p>
<p>Jika harga melonjak di antara waktu pemeriksaan, catat perubahan posisi opsi dan saham, perbarui delta dengan asumsi model yang digunakan, lalu tentukan apakah penyesuaian dapat dilakukan dengan mempertimbangkan biaya dan kondisi pasar.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor short satu call berpengali 100 dan memegang 60 saham ketika delta call 0,60. Harga kemudian melonjak dan delta model berubah menjadi 0,75. Sasaran baru adalah 75 saham, sehingga posisi kekurangan 15 saham dibandingkan sasaran delta terbaru. <strong>Jawaban:</strong> Jika dapat dan diputuskan untuk menyesuaikan, investor perlu membeli 15 saham untuk mencapai sasaran baru. <strong>Latihan inti:</strong> Jika delta setelah lonjakan menjadi 0,50, berapa saham yang perlu dijual dari posisi 60 saham untuk mencapai sasaran terbaru?</p>
<h4>Batas Cakupan</h4>
<p>Contoh hanya menunjukkan selisih sasaran saham. Contoh ini tidak menghitung laba-rugi opsi, dampak volatilitas, biaya transaksi, maupun besarnya kerugian gap portofolio.</p>
<h4>Keterkaitan</h4>
<p>Risiko lindung nilai dan keterbatasan ukuran sensitivitas dalam pengelolaan opsi dibahas dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap posisi yang netral delta sebelum lonjakan akan tetap netral sesudahnya.</li>
<li>Mengira istilah “hedged” berarti risiko portofolio telah dihapus.</li>
<li>Mengabaikan waktu antara dua pemeriksaan posisi.</li>
<li>Menganggap penyesuaian setelah gap dapat membatalkan dampak harga yang sudah terjadi.</li>
</ul>
</details>

<details>
<summary><h3>E. Simulasi naratif tiga hari penyesuaian delta tanpa rumus stokastik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan langkah pemeriksaan delta, penghitungan sasaran saham, dan keputusan membeli atau menjual saham dalam contoh sederhana tiga hari.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Posisi awal: investor short satu call dan memegang saham sebagai lindung nilai.</li>
<li>Pada setiap hari, delta baru dibandingkan dengan jumlah saham yang ada.</li>
<li>Transaksi dilakukan untuk mendekati sasaran baru, bukan untuk memastikan hasil investasi tertentu.</li>
<li>Contoh mengabaikan biaya dan kendala pasar agar aritmetika perubahan jumlah saham terlihat jelas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Anggap satu call memiliki pengali kontrak 100. Sasaran saham dihitung sebagai delta dikalikan 100. Angka delta berikut merupakan nilai ilustratif dari model atau sumber harga, bukan hasil penghitungan ulang harga opsi dalam simulasi ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan prosedur berikut untuk setiap hari: catat delta, kalikan dengan pengali kontrak, bandingkan hasilnya dengan jumlah saham yang dipegang, lalu hitung transaksi yang diperlukan. Pembelian berarti sasaran baru melebihi jumlah saham saat ini; penjualan berarti sasaran baru lebih kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada hari pertama, delta adalah 0,60 sehingga investor memegang sasaran 60 saham. Pada hari kedua, harga saham naik dan delta berubah menjadi 0,68; investor membeli 8 saham sehingga jumlahnya menjadi 68. Pada hari ketiga, harga saham turun dan delta berubah menjadi 0,52; sasaran menjadi 52 saham sehingga investor menjual 16 saham. <strong>Jawaban:</strong> Transaksi hari kedua adalah membeli 8 saham, sedangkan transaksi hari ketiga adalah menjual 16 saham. <strong>Latihan inti:</strong> Jika pada hari keempat delta menjadi 0,57, berapa saham yang perlu dibeli atau dijual dari posisi terakhir?</p>
<h4>Batas Cakupan</h4>
<p>Simulasi hanya mengikuti penyesuaian jumlah saham selama tiga hari. Simulasi ini tidak memodelkan jalur harga, menghitung harga opsi, memasukkan biaya transaksi, atau menggunakan metode numerik maupun kalkulus stokastik.</p>
<h4>Keterkaitan</h4>
<p>Pembahasan delta dan praktik penyesuaian lindung nilai opsi dapat dibandingkan dengan uraian dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menghitung transaksi hari ini berdasarkan perubahan delta dari hari pertama saja, bukan dari jumlah saham yang benar-benar dimiliki saat ini.</li>
<li>Menjual 16 saham pada hari ketiga tanpa terlebih dahulu menghitung sasaran 52 saham.</li>
<li>Menganggap nilai delta ilustratif dalam contoh berlaku untuk semua call dan semua kondisi pasar.</li>
<li>Menyimpulkan bahwa rangkaian transaksi sederhana ini menjamin laba atau menghapus risiko.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 10: Tabel masukan dan sensitivitas harga opsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara menyusun dan membaca tabel harga opsi dengan rumus Black-Scholes, termasuk perubahan akibat spot, volatilitas, dan waktu tersisa. Contoh menggunakan parameter yang dinyatakan secara eksplisit; angka harga dibulatkan agar mudah dibaca.</p>

<details>
<summary><h3>A. Menyusun tabel sensitivitas harga opsi terhadap spot S dan volatilitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tabel yang memperlihatkan bagaimana premi opsi berubah ketika harga aset acuan \(S\) dan volatilitas \(\sigma\) diubah, sementara input lain dipertahankan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tentukan kontrak, jenis opsi, harga kesepakatan, jatuh tempo, suku bunga, dan asumsi dividen.</li>
<li>Ubah satu input pada satu waktu agar pengaruhnya dapat dibaca dengan jelas.</li>
<li>Gunakan satuan dan pembulatan yang konsisten pada seluruh tabel.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p \(>S\) adalah harga spot aset acuan, \(K\) harga kesepakatan, \(T\) waktu tersisa dalam tahun, \(r\) suku bunga kontinu, dan \(\sigma\) volatilitas tahunan. Untuk opsi Eropa tanpa dividen, harga call Black-Scholes adalah \(C=S N(d_1)-K e^{-rT}N(d_2)\), dengan \(d_1=[\ln(S/K)+(r+\sigma^2/2)T]/(\sigma\sqrt{T})\) dan \(d_2=d_1-\sigma\sqrt{T}\).</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Tetapkan nilai dasar seluruh input dan catat asumsi model.</li>
<li>Buat rentang nilai \(S\) dan \(\sigma\) yang relevan dengan tujuan analisis.</li>
<li>Hitung harga opsi pada setiap pasangan input menggunakan rumus Black-Scholes.</li>
<li>Bandingkan setiap sel dengan harga pada skenario dasar, bukan hanya dengan sel di sebelahnya.</li>
</ol>
<p>Untuk opsi put, gunakan \(P=K e^{-rT}N(-d_2)-S N(-d_1)\). Tabel ini adalah analisis sensitivitas, bukan ramalan harga pasar.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Opsi call Eropa tanpa dividen memiliki \(S=100\), \(K=100\), \(T=1\), \(r=0{,}05\), dan \(\sigma=0{,}20\). Rumus Black-Scholes menghasilkan \(d_1=0{,}35\), \(d_2=0{,}15\), dan premi sekitar 10,45. <strong>Jawaban:</strong> Untuk input tersebut, premi call sekitar 10,45 per unit aset. <strong>Latihan inti:</strong> Pertahankan seluruh input, lalu buat tabel untuk \(S=95,100,105\) dan \(\sigma=0{,}15,0{,}20,0{,}25\); jelaskan arah perubahan premi.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini menggunakan rumus Black-Scholes sebagai alat pakai. Penurunan matematis rumus, kalkulus stokastik, dan metode numerik simulasi berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Rumus dan interpretasi sensitivitas opsi dibahas dalam konteks pasar derivatif oleh Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengubah \(S\) dan \(\sigma\) sekaligus, lalu menganggap perubahan premi disebabkan oleh satu faktor saja.</li>
<li>Mencampur volatilitas tahunan dengan waktu dalam satuan selain tahun tanpa konversi.</li>
<li>Menganggap hasil tabel sebagai harga pasti, padahal hasil bergantung pada asumsi model dan input.</li>
</ul>
</details>

<details>
<summary><h3>B. Membaca perubahan premi ketika waktu T berkurang secara bertahap</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana premi opsi berubah ketika waktu menuju jatuh tempo berkurang, dengan tetap memperhatikan jenis opsi dan kondisi pasar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bandingkan harga opsi pada beberapa nilai \(T\) dengan input lain tetap.</li>
<li>Kenali bahwa nilai waktu biasanya menyusut saat jatuh tempo mendekat.</li>
<li>Jangan menyimpulkan bahwa premi call dan put selalu turun secara monoton ketika \(T\) berkurang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p \(>Waktu \(T\) dinyatakan dalam tahun. Nilai intrinsik call adalah \(\max(S-K,0)\), sedangkan nilai intrinsik put adalah \(\max(K-S,0)\). Selisih antara premi dan nilai intrinsik sering disebut nilai waktu.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Tetapkan \(S,K,r,\sigma\), jenis opsi, dan asumsi dividen.</li>
<li>Hitung premi untuk beberapa waktu, misalnya \(T=1\), \(T=0{,}5\), dan \(T=0{,}1\).</li>
<li>Bandingkan premi dengan nilai intrinsik pada setiap waktu.</li>
<li>Nyatakan bahwa perubahan bunga, dividen, atau harga spot dapat memengaruhi perbandingan antarwaktu.</li>
</ol>
<p>Pada opsi call tanpa dividen, dengan input lain tetap dan \(r\) tidak negatif, nilai opsi umumnya tidak menurun ketika \(T\) diperpanjang. Untuk opsi yang memiliki dividen atau suku bunga berbeda, hubungan waktu perlu ditafsirkan berdasarkan seluruh input.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk call tanpa dividen dengan \(S=K=100\), \(r=0{,}05\), dan \(\sigma=0{,}20\), harga Black-Scholes sekitar 10,45 saat \(T=1\) dan sekitar 6,89 saat \(T=0{,}5\). <strong>Jawaban:</strong> Dalam contoh ini, premi berkurang sekitar 3,56 ketika waktu tersisa turun dari satu tahun menjadi setengah tahun, dengan input lain tetap. <strong>Latihan inti:</strong> Buat tabel harga untuk \(T=1\), \(0{,}75\), \(0{,}5\), dan \(0{,}25\), lalu bedakan perubahan premi dari perubahan nilai intrinsik.</p>
<h4>Batas Cakupan</h4>
<p>Uraian ini tidak membahas penurunan matematis theta maupun strategi perdagangan berdasarkan peluruhan waktu. Strategi opsi dibahas dalam Buku 27 dan Buku 28.</p>
<h4>Keterkaitan</h4>
<p>Hubungan waktu jatuh tempo, nilai opsi, dan sensitivitas dijelaskan dalam pembahasan opsi pada Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menyatakan bahwa semua opsi pasti kehilangan nilai dengan laju yang sama saat jatuh tempo mendekat.</li>
<li>Membandingkan dua tanggal ketika \(S\), volatilitas, atau suku bunga juga berubah tanpa mencatat perubahan tersebut.</li>
<li>Menyamakan premi opsi dengan nilai intrinsik.</li>
</ul>
</details>

<details>
<summary><h3>C. Membandingkan elastisitas harga opsi OTM versus ITM</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membantu pembaca membandingkan perubahan persentase premi opsi dengan perubahan persentase harga aset acuan untuk opsi out-of-the-money (OTM) dan in-the-money (ITM).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Elastisitas mengukur sensitivitas persentase premi terhadap perubahan persentase spot.</li>
<li>Opsi OTM dapat memiliki premi kecil sehingga perubahan nominal kecil tampak besar dalam persentase.</li>
<li>Perbandingan harus menggunakan jenis opsi, jatuh tempo, dan asumsi yang sepadan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p \(>\)OTM berarti opsi belum memiliki nilai intrinsik positif saat ini; ITM berarti memiliki nilai intrinsik positif. Elastisitas call, dalam pendekatan berbasis delta, adalah \(\Omega_C=\Delta_C S/C\), dengan \(\Delta_C\) sebagai delta call dan \(C\) sebagai premi call. Untuk put, elastisitas bertanda dapat ditulis \(\Omega_P=\Delta_P S/P\).</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Hitung premi dan delta untuk opsi yang dibandingkan.</li>
<li>Gunakan elastisitas \(\Omega=\Delta S/V\), dengan \(V\) sebagai premi opsi.</li>
<li>Tafsirkan nilai absolut elastisitas sebagai perkiraan perubahan persentase premi untuk perubahan persentase kecil pada spot.</li>
<li>Berikan konteks: perkiraan ini bersifat lokal dan menganggap input lain tetap.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada call ATM dengan \(S=100\), \(K=100\), \(T=1\), \(r=0{,}05\), dan \(\sigma=0{,}20\), premi sekitar 10,45 dan delta sekitar 0,637. Elastisitasnya sekitar \(0{,}637\times100/10{,}45=6{,}10\). <strong>Jawaban:</strong> Di sekitar input tersebut, kenaikan spot 1% diperkirakan berkaitan dengan kenaikan premi call sekitar 6,1%, jika faktor lain tetap dan perubahan cukup kecil. <strong>Latihan inti:</strong> Hitung elastisitas untuk call OTM dan ITM dengan jatuh tempo serta volatilitas yang sama, lalu jelaskan pengaruh perbedaan besar premi.</p>
<h4>Batas Cakupan</h4>
<p>Elastisitas bukan jaminan perubahan aktual untuk pergerakan spot yang besar. Pembahasan ini tidak mencakup strategi posisi opsi atau paritas sebagai alat strategi.</p>
<h4>Keterkaitan</h4>
<p>Delta dan ukuran sensitivitas opsi dibahas dalam rujukan derivatif Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Membandingkan elastisitas tanpa menyamakan tenor dan asumsi volatilitas.</li>
<li>Mengabaikan bahwa premi OTM yang kecil dapat membuat elastisitas tampak sangat besar.</li>
<li>Menganggap elastisitas lokal berlaku tetap untuk perubahan spot yang besar.</li>
</ul>
</details>

<details>
<summary><h3>D. Memeriksa konsistensi hasil tabel menggunakan uji paritas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa apakah harga call dan put Eropa dalam tabel konsisten dengan hubungan put-call parity di bawah asumsi yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gunakan pasangan call dan put dengan aset acuan, strike, dan jatuh tempo yang sama.</li>
<li>Pastikan asumsi dividen dan tingkat bunga tercatat.</li>
<li>Gunakan selisih kecil sebagai pemeriksaan pembulatan, bukan sebagai bukti bahwa input pasar pasti benar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk opsi Eropa tanpa dividen, put-call parity adalah \(C+K e^{-rT}=P+S\), atau \(C-P=S-K e^{-rT}\). \(C\) adalah harga call dan \(P\) harga put.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Ambil \(C\), \(P\), \(S\), \(K\), \(r\), dan \(T\) dari skenario yang sama.</li>
<li>Hitung kedua sisi persamaan paritas.</li>
<li>Bandingkan hasilnya sebelum dan sesudah pembulatan.</li>
<li>Jika tidak cocok, periksa perbedaan asumsi, input, jenis opsi, dan pembulatan.</li>
</ol>
<p>Untuk aset dengan dividen kontinu \(q\), bentuk yang sesuai adalah \(C+K e^{-rT}=P+S e^{-qT}\). Jangan memakai bentuk tanpa dividen ketika asumsi dividen tidak terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan \(S=100\), \(K=100\), \(r=0{,}05\), \(T=1\), dan tanpa dividen, \(K e^{-rT}\) sekitar 95,12. Harga Black-Scholes call sekitar 10,45 dan put sekitar 5,57. Maka \(C-P\) sekitar 4,88, sama dengan \(S-K e^{-rT}\) sekitar 4,88 setelah pembulatan. <strong>Jawaban:</strong> Pasangan harga tersebut konsisten dengan put-call parity tanpa dividen. <strong>Latihan inti:</strong> Uji pasangan harga call dan put lain dari tabel dengan parameter yang sama, lalu laporkan selisih akibat pembulatan.</p>
<h4>Batas Cakupan</h4>
<p>Uji paritas di sini digunakan sebagai pemeriksaan konsistensi harga. Pembahasan strategi berbasis paritas menjadi bagian Buku 27 dan Buku 28.</p>
<h4>Keterkaitan</h4>
<p>Hubungan paritas opsi dan penerapannya dalam pasar derivatif dibahas oleh Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menguji call dan put dengan strike atau jatuh tempo berbeda.</li>
<li>Menggunakan suku bunga sederhana pada satu sisi dan penggandaan kontinu pada sisi lain.</li>
<li>Mengabaikan dividen atau selisih pembulatan pada angka yang ditampilkan.</li>
</ul>
</details>

<details>
<summary><h3>E. Menentukan kisaran harga wajar berdasarkan skenario optimis dan pesimis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan rentang harga indikatif yang mencerminkan beberapa asumsi volatilitas dan spot, bukan satu angka yang memberi kesan kepastian berlebihan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan skenario dasar, optimis, dan pesimis beserta input yang berbeda.</li>
<li>Nyatakan sudut pandang skenario, misalnya optimistis bagi pemegang call.</li>
<li>Hindari menyebut rentang model sebagai rentang jaminan hasil pasar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Harga indikatif adalah nilai hasil model berdasarkan input tertentu. Skenario optimis dan pesimis adalah himpunan asumsi yang dipilih untuk analisis, bukan probabilitas atau ramalan otomatis.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Tentukan rentang spot dan volatilitas yang masuk akal untuk tujuan analisis.</li>
<li>Tetapkan \(K,T,r\), dan asumsi dividen secara konsisten.</li>
<li>Hitung harga pada setiap skenario menggunakan rumus Black-Scholes.</li>
<li>Tampilkan input bersama harga agar pembaca dapat menilai sumber perbedaannya.</li>
</ol>
<p>Bagi call, spot dan volatilitas yang lebih tinggi umumnya meningkatkan nilai model, dengan input lain tetap. Untuk put, arah sensitivitas terhadap spot berlawanan, sedangkan volatilitas yang lebih tinggi umumnya meningkatkan nilai model.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk call ATM tanpa dividen dengan \(S=K=100\), \(T=1\), dan \(r=0{,}05\), harga pada volatilitas 20% sekitar 10,45. Sebagai skenario volatilitas yang lebih tinggi, pada \(\sigma=25\%\) harga sekitar 12,34. <strong>Jawaban:</strong> Dalam pasangan skenario ini, kenaikan volatilitas dari 20% menjadi 25% menaikkan harga model sekitar 1,89, sementara input lain tetap. <strong>Latihan inti:</strong> Susun tiga skenario volatilitas untuk kontrak yang sama dan tuliskan alasan pemilihan setiap asumsi.</p>
<h4>Batas Cakupan</h4>
<p>Rentang skenario tidak mencakup estimasi probabilitas, kalibrasi volatilitas tersirat, atau peramalan pasar. Metode simulasi numerik berada di luar cakupan jenjang pengantar ini.</p>
<h4>Keterkaitan</h4>
<p>Penilaian opsi berdasarkan input pasar dan sensitivitas terhadap volatilitas dibahas dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Melabeli skenario sebagai optimis tanpa menyatakan dari sudut pandang siapa.</li>
<li>Mengubah beberapa input tanpa mencatat kontribusi masing-masing perubahan.</li>
<li>Menyebut kisaran hasil model sebagai harga wajar universal atau kepastian nilai transaksi.</li>
</ul>
</details>

<details>
<summary><h3>F. Penyajian tabel keputusan untuk pembaca non-kuantitatif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah hasil perhitungan menjadi tabel ringkas yang membantu pembaca non-kuantitatif memahami asumsi, arah perubahan premi, dan batas interpretasinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tampilkan nama skenario, perubahan input, premi model, dan interpretasi singkat.</li>
<li>Gunakan satuan, jumlah desimal, dan istilah yang konsisten.</li>
<li>Sertakan asumsi penting, termasuk jenis opsi dan ada atau tidaknya dividen.</li>
<li>Pisahkan hasil hitung dari komentar atau keputusan pembaca.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel keputusan adalah ringkasan perbandingan skenario, bukan rekomendasi transaksi. Label “naik” atau “turun” merujuk pada perubahan terhadap skenario dasar dengan input lain tetap, kecuali dinyatakan berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Gunakan hasil perhitungan yang telah diperiksa dengan input dan satuan yang jelas.</li>
<li>Susun kolom untuk skenario, spot, volatilitas, waktu, premi, dan pesan utama.</li>
<li>Gunakan catatan kaki untuk asumsi model dan aturan pembulatan.</li>
<li>Hindari menampilkan angka presisi berlebihan jika inputnya sendiri hanya perkiraan.</li>
</ol>
<p>Contoh format ringkas: “Dasar: premi model 10,45; volatilitas lebih tinggi: premi model 12,34; interpretasi: opsi lebih bernilai dalam skenario volatilitas tinggi, dengan input lain tetap.”</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk call ATM tanpa dividen dengan \(S=K=100\), \(T=1\), dan \(r=0{,}05\), premi model sekitar 10,45 pada volatilitas 20% dan sekitar 12,34 pada volatilitas 25%. <strong>Jawaban:</strong> Tabel non-kuantitatif dapat menyatakan bahwa skenario volatilitas lebih tinggi menghasilkan premi model sekitar 1,89 lebih besar, tanpa menyebutnya sebagai kepastian harga pasar. <strong>Latihan inti:</strong> Sajikan dua hasil tersebut dalam tabel dua baris, lalu tambahkan kolom asumsi dan interpretasi yang dapat dipahami pembaca umum.</p>
<h4>Batas Cakupan</h4>
<p>Tabel keputusan tidak menggantikan penilaian risiko atau saran keuangan. Bab ini tidak menyajikan rekomendasi strategi, yang menjadi bahasan Buku 27 dan Buku 28.</p>
<h4>Keterkaitan</h4>
<p>Penyajian input dan nilai opsi dalam konteks pasar derivatif dapat dirujuk pada Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menghilangkan asumsi sehingga pembaca tidak dapat menafsirkan angka.</li>
<li>Menyajikan terlalu banyak angka desimal dan istilah tanpa penjelasan.</li>
<li>Menyamakan harga model dengan harga transaksi yang pasti tersedia.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 11: Kepekaan selain delta: gamma, vega, theta, dan rho secara kualitatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan empat Greek yang melengkapi delta sebagai ukuran kepekaan harga opsi terhadap perubahan faktor pasar. Pembahasan berfokus pada makna, penggunaan, dan batas interpretasinya, bukan pada penurunan matematis.</p>

<details>
<summary><h3>A. Gamma sebagai kelengkungan dan kecepatan perubahan delta</h3></summary>
<p><strong>Brief:</strong> Gamma menunjukkan seberapa cepat delta berubah ketika harga aset acuan bergerak. Gamma membantu menjelaskan mengapa respons harga opsi tidak selalu linear.</p>
<h4>Tujuan</h4>
<p>Memahami gamma sebagai ukuran kelengkungan harga opsi terhadap harga aset acuan dan sebagai ukuran perubahan delta.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta mengukur perubahan harga opsi untuk perubahan kecil harga aset acuan.</li>
<li>Gamma mengukur perubahan delta untuk perubahan kecil harga aset acuan.</li>
<li>Gamma positif menunjukkan kelengkungan ke atas; gamma negatif menunjukkan kelengkungan ke bawah.</li>
<li>Gamma opsi call dan put Eropa dengan aset acuan, strike, jatuh tempo, dan parameter yang sama bernilai sama dalam kerangka Black-Scholes standar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gamma, yang ditulis \(\Gamma\), adalah turunan kedua harga opsi \(V\) terhadap harga aset acuan \(S\), atau setara dengan turunan delta terhadap \(S\). Satuannya menunjukkan perubahan delta untuk perubahan satu unit harga aset acuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Definisi matematisnya adalah \(\Gamma=\frac{\partial^2 V}{\partial S^2}=\frac{\partial \Delta}{\partial S}\). Untuk perubahan kecil, pendekatan lokalnya dapat ditulis \(\Delta V\approx\Delta\,\Delta S+\frac{1}{2}\Gamma(\Delta S)^2\). Rumus pendekatan ini membantu menggambarkan kontribusi kelengkungan, tetapi tidak menggantikan penilaian ulang opsi ketika pergerakan besar terjadi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk opsi call Eropa tanpa dividen dalam model Black-Scholes, ambil \(S=100\), volatilitas tahunan \(\sigma=0{,}20\), waktu tersisa \(T=1\) tahun, dan \(d_1=0\). Dengan \(\phi(0)=0{,}398942\), gamma adalah \(\Gamma=\frac{\phi(d_1)}{S\sigma\sqrt{T}}=\frac{0{,}398942}{100(0{,}20)(1)}\approx0{,}01995\). <strong>Jawaban:</strong> Secara lokal, kenaikan \(S\) sebesar 1 unit menaikkan delta sekitar 0,01995. <strong>Latihan inti:</strong> Jelaskan mengapa pendekatan perubahan delta ini makin tidak andal bila perubahan harga aset acuan besar.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menurunkan gamma melalui kalkulus stokastik atau persamaan diferensial parsial. Gamma yang dijelaskan adalah ukuran lokal dalam kerangka harga opsi, bukan jaminan bahwa hubungan harga dan delta tetap konstan untuk pergerakan besar.</p>
<h4>Keterkaitan</h4>
<p>Gamma melengkapi delta dalam membaca perubahan sensitivitas opsi terhadap harga aset acuan. Hubungan Greek dan penerapannya dalam pengelolaan risiko opsi dibahas dalam konteks yang lebih luas oleh Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap gamma sebagai perubahan harga opsi, padahal gamma mengukur perubahan delta.</li>
<li>Menganggap gamma tetap sama pada semua tingkat harga aset acuan dan semua waktu tersisa.</li>
<li>Mengabaikan bahwa pendekatan berbasis gamma merupakan pendekatan lokal.</li>
</ul>
</details>

<details>
<summary><h3>B. Vega sebagai kepekaan harga opsi terhadap perubahan volatilitas tersirat</h3></summary>
<p><strong>Brief:</strong> Vega mengukur perubahan harga opsi ketika volatilitas yang digunakan dalam penilaian berubah. Ukuran ini membantu memisahkan risiko volatilitas dari risiko pergerakan harga aset acuan.</p>
<h4>Tujuan</h4>
<p>Memahami makna vega, satuannya, dan perbedaan antara perubahan volatilitas dalam bentuk desimal dengan perubahan dalam poin persentase.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Volatilitas adalah ukuran penyebaran atau besarnya perubahan harga aset acuan yang diperkirakan.</li>
<li>Volatilitas tersirat adalah volatilitas yang diperoleh dengan mencocokkan harga opsi pasar dengan suatu model.</li>
<li>Untuk opsi vanilla standar, vega opsi call dan put Eropa umumnya positif dalam model Black-Scholes.</li>
<li>Vega bukan ukuran perubahan harga akibat pergerakan harga aset acuan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Vega, yang kerap ditulis \(\nu\), adalah sensitivitas harga opsi \(V\) terhadap volatilitas \(\sigma\), yaitu \(\nu=\frac{\partial V}{\partial \sigma}\). Dalam rumus Black-Scholes, \(\sigma\) biasanya dinyatakan sebagai desimal tahunan. Karena itu, perlu diperiksa apakah vega dilaporkan untuk perubahan volatilitas sebesar 1,00 atau satu poin persentase sebesar 0,01.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk call atau put Eropa standar dalam model Black-Scholes, vega adalah \(\nu=S\phi(d_1)\sqrt{T}\), dengan \(S\) sebagai harga aset acuan, \(T\) sebagai waktu tersisa dalam tahun, dan \(\phi\) sebagai fungsi kepadatan normal standar. Perkiraan perubahan nilai untuk perubahan kecil volatilitas adalah \(\Delta V\approx\nu\,\Delta\sigma\). Jika vega diberikan per perubahan 1,00, dampak perubahan satu poin persentase dihitung dengan mengalikan vega dengan 0,01.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk \(S=100\), \(T=1\) tahun, dan \(d_1=0\), diperoleh \(\nu=100\phi(0)\sqrt{1}\approx39{,}894\) per perubahan volatilitas 1,00. Untuk kenaikan volatilitas sebesar satu poin persentase, \(\Delta\sigma=0{,}01\), perkiraan kenaikan harga opsi adalah \(39{,}894(0{,}01)\approx0{,}399\). <strong>Jawaban:</strong> Perkiraan perubahan harga opsi adalah sekitar 0,399 satuan harga. <strong>Latihan inti:</strong> Hitung perkiraan dampak penurunan volatilitas sebesar dua poin persentase dengan vega yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan perubahan kecil dan vega lokal. Bab ini tidak membahas kalibrasi volatilitas tersirat dari seluruh permukaan volatilitas atau metode numerik untuk menilai ulang opsi.</p>
<h4>Keterkaitan</h4>
<p>Volatilitas merupakan input penting dalam penilaian opsi, sedangkan vega merangkum sensitivitas hasil model terhadap input tersebut. Penjelasan opsi dan parameter penilaiannya tersedia dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengalikan vega per perubahan 1,00 dengan 1 untuk perubahan satu poin persentase.</li>
<li>Menganggap volatilitas tersirat sebagai jaminan volatilitas aktual pada masa depan.</li>
<li>Menyamakan vega dengan delta, padahal keduanya merujuk pada input yang berbeda.</li>
</ul>
</details>

<details>
<summary><h3>C. Theta sebagai laju peluruhan nilai waktu seiring berjalannya hari</h3></summary>
<p><strong>Brief:</strong> Theta mengukur perubahan harga opsi seiring berkurangnya waktu menuju jatuh tempo, dengan faktor lain dianggap tetap. Tanda theta perlu dibaca sesuai posisi opsi dan kondisi model.</p>
<h4>Tujuan</h4>
<p>Memahami theta sebagai sensitivitas terhadap waktu tersisa dan mengenali cara membaca satuan waktunya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Opsi memiliki waktu tersisa yang dapat memengaruhi nilainya.</li>
<li>Theta sering dilaporkan sebagai perubahan nilai per tahun atau per hari.</li>
<li>Pemegang opsi long sering menghadapi peluruhan nilai waktu, tetapi tanda dan besarnya theta bergantung pada jenis opsi dan kondisi pasar.</li>
<li>Perhitungan theta biasanya menahan faktor lain tetap, bukan menggambarkan seluruh perubahan pasar yang terjadi dalam sehari.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Theta, yang ditulis \(\Theta\), lazim didefinisikan sebagai sensitivitas harga opsi terhadap berlalunya waktu, dengan parameter lain dipertahankan. Jika \(T\) menyatakan waktu tersisa menuju jatuh tempo, definisi turunan terhadap waktu kalender berlawanan tanda dengan turunan terhadap \(T\). Karena konvensi penyajian dapat berbeda, satuan dan definisi yang digunakan perlu diperiksa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan lokal perubahan nilai adalah \(\Delta V\approx\Theta\,\Delta t\), jika theta dinyatakan terhadap waktu kalender. Untuk mengubah theta tahunan menjadi perkiraan harian, pembagian dengan 365 dapat digunakan sebagai konvensi sederhana, dengan catatan konvensi hari yang dipakai penyedia data mungkin berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk call Eropa tanpa dividen dengan \(S=K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\) tahun, \(d_1=0{,}35\) dan \(d_2=0{,}15\). Dengan \(\phi(0{,}35)\approx0{,}37524\), \(N(0{,}15)\approx0{,}55962\), dan \(e^{-0{,}05}\approx0{,}95123\), theta terhadap waktu kalender adalah \(-\frac{S\phi(d_1)\sigma}{2\sqrt{T}}-rKe^{-rT}N(d_2)\approx-6{,}41\) per tahun, atau sekitar \(-6{,}41/365\approx-0{,}0176\) per hari. <strong>Jawaban:</strong> Dengan asumsi faktor lain tetap dan konvensi 365 hari, nilai opsi diperkirakan turun sekitar 0,0176 per hari. <strong>Latihan inti:</strong> Terangkan mengapa perubahan harga aktual dalam sehari belum tentu sama dengan theta harian tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai call tanpa dividen dan asumsi model Black-Scholes. Pembahasan tidak menguraikan penurunan theta atau konvensi kalender yang digunakan oleh masing-masing sistem perdagangan.</p>
<h4>Keterkaitan</h4>
<p>Theta menghubungkan nilai opsi dengan waktu tersisa, salah satu unsur utama dalam model penilaian opsi. Referensi pembahasan opsi dan sifat nilainya antara lain Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap theta sebagai prediksi pasti perubahan harga opsi dari satu hari ke hari berikutnya.</li>
<li>Mengabaikan perbedaan satuan tahunan dan harian.</li>
<li>Menganggap theta selalu negatif untuk semua opsi dan semua kondisi.</li>
</ul>
</details>

<details>
<summary><h3>D. Rho sebagai kepekaan harga opsi terhadap perubahan suku bunga bebas risiko</h3></summary>
<p><strong>Brief:</strong> Rho mengukur sensitivitas harga opsi terhadap perubahan suku bunga bebas risiko dalam model. Dampaknya bergantung pada jenis opsi, waktu tersisa, dan asumsi penilaian.</p>
<h4>Tujuan</h4>
<p>Memahami rho sebagai ukuran sensitivitas terhadap suku bunga dan membedakan dampak perubahan satu poin persentase dari perubahan 1,00.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Suku bunga memengaruhi nilai kini arus kas dan hubungan harga forward dengan harga aset acuan.</li>
<li>Dalam model Black-Scholes standar tanpa dividen, rho call umumnya positif dan rho put umumnya negatif.</li>
<li>Rho sering dilaporkan sebagai dampak perubahan suku bunga sebesar satu poin persentase.</li>
<li>Pengaruh suku bunga dapat berbeda ketika asumsi model atau karakteristik kontrak berubah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rho, yang ditulis \(\rho\), adalah sensitivitas harga opsi \(V\) terhadap suku bunga bebas risiko \(r\), yaitu \(\rho=\frac{\partial V}{\partial r}\). Bila \(r\) dinyatakan sebagai desimal, perubahan satu poin persentase berarti \(\Delta r=0{,}01\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk call Eropa tanpa dividen dalam model Black-Scholes, \(\rho_{\text{call}}=KT e^{-rT}N(d_2)\). Untuk put Eropa tanpa dividen, \(\rho_{\text{put}}=-KT e^{-rT}N(-d_2)\). Perkiraan perubahan nilai untuk perubahan kecil suku bunga adalah \(\Delta V\approx\rho\,\Delta r\). Pastikan apakah angka rho yang dilaporkan berlaku untuk perubahan suku bunga 1,00 atau 0,01.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk call Eropa tanpa dividen dengan \(K=100\), \(T=1\), \(r=0{,}05\), dan \(d_2=0{,}15\), gunakan \(N(0{,}15)\approx0{,}55962\) dan \(e^{-0{,}05}\approx0{,}95123\). Maka \(\rho_{\text{call}}=100(1)(0{,}95123)(0{,}55962)\approx53{,}24\) per perubahan suku bunga 1,00. Untuk kenaikan satu poin persentase, perkiraan dampaknya adalah \(53{,}24(0{,}01)\approx0{,}532\). <strong>Jawaban:</strong> Dalam asumsi model tersebut, nilai call diperkirakan naik sekitar 0,532. <strong>Latihan inti:</strong> Gunakan perubahan suku bunga yang sama untuk menentukan arah perkiraan dampak pada rho put.</p>
<h4>Batas Cakupan</h4>
<p>Contoh membatasi pembahasan pada opsi Eropa tanpa dividen dalam model Black-Scholes. Bab ini tidak membahas kurva suku bunga, kontrak dengan tanggal arus kas khusus, atau dampak perubahan suku bunga terhadap volatilitas dan faktor pasar lain.</p>
<h4>Keterkaitan</h4>
<p>Rho berkaitan dengan pengaruh tingkat bunga terhadap penilaian arus kas dan instrumen derivatif. Dasar teori bunga dapat ditelusuri dalam Kellison [S4], sedangkan penerapannya pada opsi dibahas dalam Hull [S1].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menerapkan rho per perubahan 1,00 pada perubahan suku bunga satu poin persentase tanpa mengalikan dengan 0,01.</li>
<li>Menganggap tanda rho call dan put selalu sama.</li>
<li>Menganggap rho mengukur sensitivitas terhadap perubahan harga aset acuan.</li>
</ul>
</details>

<details>
<summary><h3>E. Peta risiko empat Greek utama untuk pembeli vs penjual opsi</h3></summary>
<p><strong>Brief:</strong> Peta Greek membantu merangkum faktor yang dapat mengubah nilai posisi opsi. Tanda sensitivitas posisi penjual biasanya berlawanan dengan tanda sensitivitas posisi pembeli untuk kontrak yang sama.</p>
<h4>Tujuan</h4>
<p>Mengintegrasikan gamma, vega, theta, dan rho serta membandingkan kecenderungan sensitivitas posisi long dan short.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Greek adalah ukuran sensitivitas lokal, bukan ramalan tunggal tentang keuntungan atau kerugian.</li>
<li>Posisi long opsi memiliki sensitivitas yang berlawanan tanda dengan posisi short opsi pada kontrak yang sama.</li>
<li>Gamma dan vega untuk opsi vanilla standar umumnya positif bagi pembeli opsi.</li>
<li>Theta dan rho bergantung pada karakteristik opsi, posisi, serta asumsi model.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam peta ini, posisi long berarti membeli opsi dan posisi short berarti menjual opsi yang sama. Delta mengukur sensitivitas terhadap harga aset acuan, sedangkan gamma, vega, theta, dan rho masing-masing mengukur perubahan delta terhadap harga aset acuan, sensitivitas terhadap volatilitas, sensitivitas terhadap waktu, dan sensitivitas terhadap suku bunga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk perubahan kecil, perubahan nilai posisi dapat diperkirakan dengan \(\Delta V\approx\Delta\,\Delta S+\frac{1}{2}\Gamma(\Delta S)^2+\nu\,\Delta\sigma+\Theta\,\Delta t+\rho\,\Delta r\). Rumus ini merupakan pendekatan lokal; komponennya tidak selalu bergerak sendiri-sendiri dalam kondisi pasar nyata. Untuk posisi short atas opsi yang sama, tanda sensitivitas kontraktual berbalik dibandingkan dengan posisi long.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Abaikan perubahan delta, volatilitas, waktu, dan suku bunga, lalu gunakan call dengan delta \(0{,}60\) dan gamma \(0{,}02\). Untuk kenaikan harga aset acuan sebesar 1 unit, pendekatan delta dan gamma memberi \(\Delta V\approx0{,}60(1)+\frac{1}{2}(0{,}02)(1)^2=0{,}61\) bagi posisi long satu kontrak dengan pengali satu. <strong>Jawaban:</strong> Perkiraan perubahan nilai adalah 0,61; untuk posisi short atas opsi yang sama, perkiraan perubahannya \(-0{,}61\). <strong>Latihan inti:</strong> Jelaskan bagaimana perubahan volatilitas dapat menambah atau mengurangi perubahan nilai yang diperkirakan dalam contoh tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Peta ini bersifat kualitatif dan tidak menggantikan evaluasi risiko portofolio. Delta hedging hanya diperkenalkan secara kualitatif dalam buku ini; strategi opsi dan paritas dibahas dalam Buku 27 dan Buku 28, model binomial dalam Buku 29, sedangkan kalkulus stokastik, penurunan PDE, dan metode numerik simulasi berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Pembacaan Greek secara bersama-sama membantu menghubungkan input model, harga opsi, dan pengelolaan risiko. Penjelasan risiko dan Greek dapat dibandingkan dengan Hull [S1] serta McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap tanda Greek berdiri sendiri tanpa mempertimbangkan apakah posisi long atau short.</li>
<li>Menganggap satu Greek dapat menjelaskan seluruh perubahan harga opsi.</li>
<li>Menganggap pendekatan perubahan kecil tetap akurat untuk pergerakan besar atau perubahan banyak input sekaligus.</li>
<li>Menyamakan delta hedging dengan penghilangan seluruh risiko opsi.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum penggunaan model Black-Scholes</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesalahan yang dapat membuat hasil Black-Scholes tampak presisi, tetapi tidak sesuai dengan instrumen atau asumsi yang digunakan. Fokusnya adalah mengenali batas model, memeriksa konsistensi input, dan mengaudit hasil sebelum dipakai.</p>

<details>
<summary><h3>A. Kekeliruan memakai rumus opsi Eropa untuk menilai opsi Amerika berdividen</h3></summary>
<p><strong>Brief:</strong> Rumus Black-Scholes standar untuk opsi saham tanpa dividen ditujukan bagi opsi Eropa, yang hanya dapat dieksekusi pada saat jatuh tempo. Menggunakannya langsung untuk opsi Amerika atas saham yang membayar dividen dapat mengabaikan nilai hak eksekusi lebih awal.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan opsi Eropa dan Amerika, mengenali pengaruh dividen terhadap keputusan eksekusi, serta menjelaskan mengapa rumus Black-Scholes standar tidak selalu cocok untuk opsi Amerika berdividen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Opsi Eropa hanya dapat dieksekusi pada tanggal jatuh tempo, sedangkan opsi Amerika dapat dieksekusi kapan saja sampai tanggal tersebut.</li>
<li>Dividen dapat memengaruhi nilai saham dan insentif untuk mengeksekusi opsi lebih awal.</li>
<li>Untuk opsi call atas saham tanpa dividen, eksekusi lebih awal umumnya tidak menguntungkan dalam kondisi standar. Adanya dividen dapat mengubah pertimbangan tersebut.</li>
<li>Harga Black-Scholes untuk opsi Eropa dapat menjadi acuan pembanding, tetapi bukan otomatis nilai yang tepat bagi opsi Amerika berdividen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(S\) adalah harga saham saat ini, \(K\) harga pelaksanaan, \(T\) waktu sampai jatuh tempo dalam tahun, \(r\) suku bunga bebas risiko tahunan, dan \(\sigma\) volatilitas tahunan. \(C_E\) dan \(P_E\) masing-masing menyatakan harga call dan put Eropa. Opsi Amerika memiliki hak eksekusi lebih awal; \(q\) dapat digunakan untuk menyatakan tingkat hasil dividen kontinu dalam model yang memasukkannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus Black-Scholes standar untuk call Eropa tanpa dividen adalah \(C_E=S N(d_1)-K e^{-rT}N(d_2)\), dengan \(d_1=[\ln(S/K)+(r+\sigma^2/2)T]/(\sigma\sqrt{T})\) dan \(d_2=d_1-\sigma\sqrt{T}\). Rumus ini tidak memuat jadwal dividen maupun hak eksekusi lebih awal.</p>
<ol>
<li>Periksa gaya eksekusi kontrak: Eropa atau Amerika.</li>
<li>Periksa apakah saham membayar dividen selama masa opsi, termasuk tanggal dan besarnya pembayaran.</li>
<li>Jangan menyamakan hasil rumus Eropa standar dengan nilai opsi Amerika berdividen. Gunakan metode penilaian yang sesuai dengan spesifikasi kontrak atau minta penilaian pada jenjang yang relevan.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan \(S=100\), \(K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\), tanpa dividen. Rumus call Eropa memberi \(d_1=0{,}35\), \(d_2=0{,}15\), dan \(C_E\) sekitar \(10{,}45\). Hasil ini adalah nilai untuk kontrak Eropa dengan asumsi tersebut, bukan penilaian otomatis bagi call Amerika atas saham yang membayar dividen. <strong>Jawaban:</strong> Angka \(10{,}45\) hanya dapat ditafsirkan sebagai harga model call Eropa tanpa dividen pada input yang diberikan; jadwal dividen dan hak eksekusi awal belum tercakup. <strong>Latihan inti:</strong> Sebutkan informasi kontrak tambahan yang harus diperiksa sebelum menilai call Amerika atas saham yang membayar dividen.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menguraikan metode penilaian opsi Amerika secara numerik maupun keputusan eksekusi optimal. Model binomial dibahas dalam Buku 29. Strategi opsi dan paritas dibahas dalam Buku 27 dan Buku 28.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan gaya eksekusi dan pengaruh dividen merupakan bagian dari pembahasan kontrak opsi dan penilaian derivatif [S1] [S2]. Bab ini menggunakannya untuk mengingatkan pembaca agar mencocokkan rumus dengan spesifikasi instrumen.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap semua opsi saham dapat dinilai dengan rumus Eropa tanpa memeriksa gaya eksekusinya.</li>
<li>Mengabaikan tanggal dan jumlah dividen yang jatuh selama umur opsi.</li>
<li>Menyebut harga hasil rumus sebagai nilai pasti, padahal asumsi model dan karakter kontrak belum cocok.</li>
</ul>
</details>

<details>
<summary><h3>B. Salah tafsir N(d2) sebagai peluang pasar objektif di dunia nyata</h3></summary>
<p><strong>Brief:</strong> Dalam rumus Black-Scholes, \(N(d_2)\) berkaitan dengan peluang berakhirnya opsi call dalam keadaan menguntungkan di bawah ukuran probabilitas netral risiko dan asumsi model. Nilai itu bukan ramalan peluang objektif bahwa harga saham akan melampaui harga pelaksanaan di dunia nyata.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan perbedaan probabilitas netral risiko dan probabilitas dunia nyata serta menghindari penggunaan \(N(d_2)\) sebagai ramalan langsung tentang frekuensi hasil pasar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>\(N(x)\) adalah fungsi distribusi kumulatif normal baku pada nilai \(x\).</li>
<li>Di dalam rumus Black-Scholes, \(N(d_2)\) muncul dalam komponen nilai kini harga pelaksanaan call Eropa.</li>
<li>Interpretasi probabilitas model terkait dengan ukuran netral risiko, bukan estimasi frekuensi kejadian berdasarkan keyakinan atau data historis dunia nyata.</li>
<li>Probabilitas dunia nyata memerlukan asumsi tentang perilaku hasil saham yang tidak disediakan hanya oleh rumus Black-Scholes.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(d_1\) dan \(d_2\) adalah besaran yang dihitung dari harga saham, harga pelaksanaan, suku bunga, volatilitas, dan waktu. \(N(d_2)\) adalah nilai fungsi distribusi kumulatif normal baku pada \(d_2\). Ukuran netral risiko adalah kerangka probabilitas yang digunakan untuk penilaian tanpa arbitrase, bukan klaim bahwa investor bersikap netral risiko.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk call Eropa tanpa dividen, \(C_E=S N(d_1)-K e^{-rT}N(d_2)\). Dalam kerangka model, \(N(d_2)\) dapat dihubungkan dengan peluang netral risiko opsi berakhir di atas harga pelaksanaan, dengan asumsi yang mendasari model berlaku. Jangan mengganti label “peluang netral risiko model” dengan “peluang objektif dunia nyata”.</p>
<ol>
<li>Hitung \(d_2\) dari input yang konsisten.</li>
<li>Evaluasi \(N(d_2)\) menggunakan fungsi distribusi normal baku.</li>
<li>Nyatakan secara eksplisit kerangka probabilitas dan asumsi saat menafsirkan hasil.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk \(S=100\), \(K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\), diperoleh \(d_2=0{,}15\) dan \(N(d_2)\) sekitar \(0{,}5596\). <strong>Jawaban:</strong> Nilai tersebut dapat dibaca sebagai peluang netral risiko model sekitar \(55{,}96\%\) untuk call berakhir di atas harga pelaksanaan, dengan asumsi Black-Scholes; nilai itu bukan pernyataan bahwa peluang objektif dunia nyata tepat sebesar \(55{,}96\%\). <strong>Latihan inti:</strong> Tuliskan satu kalimat yang membedakan interpretasi \(N(d_2)\) sebagai peluang model dari peluang dunia nyata.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak mengestimasi distribusi probabilitas dunia nyata atau membahas pengujian statistik ramalan. Fokusnya adalah membedakan makna probabilitas dalam penilaian model dari ramalan empiris.</p>
<h4>Keterkaitan</h4>
<p>Penggunaan ukuran netral risiko dan interpretasi komponen rumus opsi dibahas dalam literatur penilaian derivatif [S1] [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menyebut \(N(d_2)\) sebagai peluang objektif tanpa menjelaskan asumsi model.</li>
<li>Menganggap ukuran netral risiko menyatakan bahwa investor di dunia nyata tidak memiliki preferensi risiko.</li>
<li>Menyamakan peluang berakhir di atas harga pelaksanaan dengan peluang memperoleh laba bersih setelah premi dan biaya.</li>
</ul>
</details>

<details>
<summary><h3>C. Ketidakkonsistenan basis tahunan antara r, volatilitas, dan T</h3></summary>
<p><strong>Brief:</strong> Suku bunga, volatilitas, dan waktu harus dinyatakan pada basis yang saling sesuai. Memasukkan suku bunga dan volatilitas tahunan bersama waktu dalam hari tanpa konversi dapat menghasilkan harga yang keliru meskipun perhitungan aritmetiknya benar.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa satuan input model, mengonversi waktu ke tahun sesuai konvensi yang dipilih, dan menghindari pencampuran basis tahunan, bulanan, atau harian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Volatilitas \(\sigma\) dalam rumus lazimnya dinyatakan sebagai volatilitas tahunan.</li>
<li>Suku bunga \(r\) dan waktu \(T\) harus memakai konvensi yang konsisten dengan pemajemukan dan pengutipan suku bunga.</li>
<li>Jika jatuh tempo dinyatakan dalam hari, hari tersebut perlu dikonversi menjadi tahun dengan konvensi yang dinyatakan.</li>
<li>Volatilitas biasanya diskalakan dengan akar waktu, bukan secara linear terhadap waktu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(r\) adalah suku bunga tahunan dalam bentuk desimal, \(\sigma\) adalah volatilitas tahunan dalam bentuk desimal, dan \(T\) adalah waktu dalam tahun. Sebagai contoh, \(5\%\) ditulis \(0{,}05\), sedangkan \(20\%\) ditulis \(0{,}20\). Konvensi jumlah hari per tahun, misalnya 365 atau 252 hari perdagangan, harus dipilih sesuai jenis data dan kebijakan penghitungan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Besaran waktu dalam rumus mencakup \(rT\), \(\sigma\sqrt{T}\), dan \(\sigma^2T\). Jika jangka waktu adalah \(n\) hari kalender dengan konvensi 365 hari per tahun, gunakan \(T=n/365\). Jika input volatilitas tahunan berasal dari volatilitas harian, konversi yang lazim di bawah asumsi penskalaan akar waktu adalah \(\sigma_{\text{tahunan}}=\sigma_{\text{harian}}\sqrt{m}\), dengan \(m\) jumlah periode harian yang digunakan per tahun.</p>
<ol>
<li>Catat satuan dan konvensi setiap input sebelum menghitung.</li>
<li>Ubah waktu ke tahun, lalu pastikan \(r\) dan \(\sigma\) konsisten dengan basis tersebut.</li>
<li>Periksa kembali apakah persentase sudah diubah menjadi desimal.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika jatuh tempo adalah 182 hari kalender dan digunakan konvensi 365 hari, maka \(T=182/365\), sekitar \(0{,}4986\) tahun. Dengan \(r=0{,}05\) dan \(\sigma=0{,}20\), untuk \(S=K=100\) diperoleh \(d_1\) sekitar \(0{,}247\) dan \(d_2\) sekitar \(0{,}106\). <strong>Jawaban:</strong> Input waktu yang tepat adalah sekitar \(0{,}4986\) tahun, bukan 182 tahun atau 182 tanpa satuan. <strong>Latihan inti:</strong> Ubah jatuh tempo 90 hari menjadi tahun dengan konvensi 365 hari dan jelaskan satuan \(r\), \(\sigma\), serta \(T\) yang akan digunakan.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan satu konvensi hari universal untuk seluruh pasar. Pengguna harus mengikuti ketentuan instrumen, sumber data, atau standar operasional yang berlaku.</p>
<h4>Keterkaitan</h4>
<p>Konsep suku bunga, pemajemukan, dan konsistensi periode terkait dengan teori bunga dan matematika keuangan [S3] [S4], sedangkan penerapannya pada opsi dibahas dalam [S1] [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Memasukkan 90 hari sebagai \(T=90\) saat \(r\) dan \(\sigma\) dinyatakan per tahun.</li>
<li>Menggunakan angka \(20\) untuk volatilitas \(20\%\), bukan \(0{,}20\).</li>
<li>Mengubah waktu tetapi tidak menyesuaikan basis volatilitas atau suku bunga.</li>
<li>Mengabaikan konvensi hari yang dipakai untuk menghitung waktu jatuh tempo.</li>
</ul>
</details>

<details>
<summary><h3>D. Mengabaikan biaya transaksi, pajak, dan spread bid-ask</h3></summary>
<p><strong>Brief:</strong> Harga model adalah hasil berdasarkan input dan asumsi tertentu, bukan jaminan bahwa transaksi dapat dilakukan pada harga tersebut. Spread bid-ask, biaya transaksi, dan pajak dapat mengubah hasil ekonomi bersih secara material.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan harga model dari harga transaksi dan mengidentifikasi komponen biaya yang perlu dipertimbangkan sebelum menilai hasil ekonomi suatu transaksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Harga model dapat berbeda dari harga bid dan ask yang benar-benar tersedia.</li>
<li>Spread bid-ask menimbulkan biaya implisit, terutama ketika transaksi segera dilakukan.</li>
<li>Komisi, biaya bursa, dan biaya lain dapat mengurangi hasil bersih.</li>
<li>Pajak bergantung pada yurisdiksi, jenis instrumen, status pelaku, dan perlakuan pajak yang berlaku.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bid adalah harga yang bersedia dibayar pembeli; ask adalah harga yang diminta penjual. Spread adalah selisih antara ask dan bid. Biaya transaksi eksplisit meliputi, misalnya, komisi dan pungutan yang dibebankan. Hasil bersih adalah hasil setelah biaya dan kewajiban relevan diperhitungkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebagai pemeriksaan sederhana, spread per unit adalah \(\text{ask}-\text{bid}\). Jika membeli pada ask dan menjual pada bid, dampak spread per unit dapat mendekati selisih tersebut, sebelum mempertimbangkan perubahan harga, biaya lain, dan pajak.</p>
<ol>
<li>Catat harga model serta bid dan ask yang dapat diamati pada waktu yang sama.</li>
<li>Tambahkan biaya eksplisit yang relevan dan periksa ketentuan pajak dengan sumber yang berwenang.</li>
<li>Bandingkan hasil bruto dan hasil setelah komponen biaya yang dapat dihitung.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebuah opsi memiliki bid \(4{,}80\) dan ask \(5{,}20\). Spread per kontrak untuk satu unit opsi adalah \(5{,}20-4{,}80=0{,}40\). Jika model menghasilkan harga \(5{,}00\), nilai tersebut berada di tengah spread, tetapi belum tentu merupakan harga transaksi yang tersedia. <strong>Jawaban:</strong> Spread adalah \(0{,}40\) per unit opsi; komisi dan pajak belum termasuk. <strong>Latihan inti:</strong> Buat daftar biaya eksplisit dan implisit yang harus diperiksa sebelum membandingkan harga model dengan harga transaksi.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak memberikan nasihat pajak, perhitungan pajak khusus yurisdiksi, atau estimasi biaya transaksi untuk instrumen tertentu. Nilai biaya harus diperoleh dari ketentuan pasar dan penyedia jasa yang relevan.</p>
<h4>Keterkaitan</h4>
<p>Pembahasan pasar derivatif dan harga instrumen menyediakan konteks untuk membedakan nilai model dari harga pasar [S1] [S2]. Perhitungan nilai waktu uang dan tingkat bunga juga berhubungan dengan dasar matematika keuangan [S3] [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap harga model pasti dapat dieksekusi sebagai harga transaksi.</li>
<li>Mengabaikan bahwa pembelian dan penjualan segera dapat terjadi pada sisi spread yang berbeda.</li>
<li>Menghitung hasil bruto lalu menyebutnya hasil bersih tanpa mengurangi biaya yang relevan.</li>
<li>Mengasumsikan perlakuan pajak sama bagi semua pelaku dan semua instrumen.</li>
</ul>
</details>

<details>
<summary><h3>E. Daftar periksa audit cepat sebelum memakai hasil hitungan model</h3></summary>
<p><strong>Brief:</strong> Audit singkat sebelum menggunakan hasil model membantu menemukan ketidakcocokan kontrak, input, satuan, dan interpretasi. Daftar periksa ini bukan jaminan bahwa model sempurna, tetapi dapat mengurangi kesalahan penggunaan yang mudah dicegah.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu melakukan pemeriksaan sistematis atas jenis opsi, input, konsistensi satuan, asumsi, dan interpretasi keluaran sebelum mengutip atau menggunakan hasil Black-Scholes.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pastikan rumus sesuai dengan gaya opsi dan perlakuan dividen.</li>
<li>Pastikan harga saham, harga pelaksanaan, suku bunga, volatilitas, waktu, dan satuannya benar.</li>
<li>Periksa apakah input berasal dari waktu pengamatan yang sebanding dan masih relevan.</li>
<li>Bedakan hasil model dari harga transaksi dan peluang dunia nyata.</li>
<li>Catat asumsi serta batas penggunaan hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit input adalah pemeriksaan terhadap sumber, satuan, dan kesesuaian data yang dimasukkan. Audit model adalah pemeriksaan apakah asumsi dan bentuk rumus sesuai dengan kontrak. Audit interpretasi adalah pemeriksaan apakah keluaran dijelaskan dengan makna yang tepat dan tidak diklaim lebih jauh daripada yang didukung model.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan daftar periksa berikut sebelum memakai hasil:</p>
<ol>
<li><strong>Kontrak:</strong> Apakah opsi call atau put, Eropa atau Amerika, dan apakah ada dividen?</li>
<li><strong>Harga:</strong> Apakah \(S\) dan \(K\) merujuk pada aset, satuan, dan waktu pengamatan yang benar?</li>
<li><strong>Waktu:</strong> Apakah \(T\) dinyatakan dalam tahun dengan konvensi yang dicatat?</li>
<li><strong>Suku bunga:</strong> Apakah \(r\) merupakan input yang sesuai dengan tenor dan konvensi model?</li>
<li><strong>Volatilitas:</strong> Apakah \(\sigma\) dinyatakan sebagai desimal tahunan dan sumber atau periodenya diketahui?</li>
<li><strong>Asumsi:</strong> Apakah asumsi model yang relevan telah dinyatakan dan keterbatasannya dipahami?</li>
<li><strong>Pasar:</strong> Apakah bid-ask, biaya transaksi, dan pajak telah dipertimbangkan secara terpisah?</li>
<li><strong>Interpretasi:</strong> Apakah \(N(d_2)\) dijelaskan sebagai besaran dalam kerangka netral risiko model, bukan peluang objektif dunia nyata?</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk kontrak call Eropa tanpa dividen dengan \(S=100\), \(K=100\), \(r=0{,}05\), \(\sigma=0{,}20\), dan \(T=1\), diperoleh \(d_1=0{,}35\), \(d_2=0{,}15\), dan harga model sekitar \(10{,}45\). Jika kontrak yang sebenarnya adalah opsi Amerika atas saham berdividen, penggunaan hasil tersebut gagal pada pemeriksaan jenis kontrak, walaupun perhitungannya benar untuk input yang disebutkan. <strong>Jawaban:</strong> Hasil sekitar \(10{,}45\) tidak boleh langsung dipakai sebagai nilai kontrak yang berbeda spesifikasi; audit meminta penyesuaian metode atau penilaian yang sesuai. <strong>Latihan inti:</strong> Terapkan delapan butir daftar periksa pada sebuah opsi pilihan Anda dan tandai input atau asumsi yang belum dapat diverifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Daftar periksa ini merupakan alat audit pengantar, bukan prosedur validasi kuantitatif lengkap. Kalkulus stokastik, penurunan PDE, dan metode numerik simulasi berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Daftar periksa merangkum penggunaan rumus dan asumsi penilaian opsi yang dibahas dalam [S1] dan [S2]. Pemeriksaan satuan waktu serta suku bunga juga selaras dengan dasar teori bunga dan matematika keuangan [S3] [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap hasil yang keluar dari kalkulator atau lembar kerja pasti benar tanpa memeriksa input.</li>
<li>Tidak mencatat sumber dan waktu pengambilan data volatilitas maupun harga.</li>
<li>Menyamakan ketepatan aritmetika dengan kesesuaian model terhadap kontrak.</li>
<li>Menggunakan hasil tanpa menyebut asumsi, biaya, atau keterbatasannya.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan terpandu menghitung harga opsi beli</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembaca menghitung harga opsi beli Eropa dengan rumus Black-Scholes menggunakan beberapa kombinasi harga saham, strike, waktu, dan volatilitas. Hasil hitung dipakai untuk memahami nilai opsi dan kebutuhan modal, bukan sebagai rekomendasi transaksi.</p>

<details>
<summary><h3>A. Menilai opsi beli ATM dengan volatilitas moderat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung harga opsi beli at-the-money (ATM), yaitu opsi dengan harga saham dan strike yang sama, serta memahami peran waktu dan volatilitas moderat.</p>
<h4>Poin bahasan</h4>
<p>Contoh menggunakan opsi Eropa tanpa dividen. Harga opsi dihitung sebagai nilai kini ekspektasian berdasarkan asumsi model, bukan sebagai kepastian hasil pasar.</p>
<h4>Definisi &amp; notasi</h4>
<p>\(S_0\) adalah harga saham saat ini; \(K\) adalah strike; \(T\) adalah waktu jatuh tempo dalam tahun; \(r\) adalah suku bunga bebas risiko kontinu; \(\sigma\) adalah volatilitas tahunan; dan \(N(x)\) adalah fungsi distribusi kumulatif normal baku. Untuk opsi ATM, \(S_0=K\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(d_1=[\ln(S_0/K)+(r+\sigma^2/2)T]/(\sigma\sqrt{T})\), \(d_2=d_1-\sigma\sqrt{T}\), dan \(C=S_0N(d_1)-Ke^{-rT}N(d_2)\). Masukkan input dalam satuan yang konsisten, hitung \(d_1\) dan \(d_2\), lalu evaluasi fungsi normal kumulatif.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(K=100\), \(T=1\), \(r=0{,}04\), dan \(\sigma=0{,}20\). Diperoleh \(d_1=0{,}30\), \(d_2=0{,}10\), \(N(d_1)\approx0{,}6179\), dan \(N(d_2)\approx0{,}5398\). <strong>Jawaban:</strong> \(C\approx100(0{,}6179)-100e^{-0{,}04}(0{,}5398)\approx9{,}93\) per saham. <strong>Latihan inti:</strong> Hitung kembali harga opsi jika volatilitas turun menjadi \(0{,}15\), dengan input lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini membahas penggunaan rumus sebagai hasil pakai. Penurunan PDE opsi dan kalkulus stokastik berada di jenjang lanjut.</p>
<h4>Keterkaitan</h4>
<p>Rumus Black-Scholes dan asumsi dasarnya dibahas dalam [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ATM berarti harga opsi sama dengan nilai intrinsik. Untuk opsi ATM, nilai intrinsiknya nol, tetapi harga opsi dapat positif karena masih ada waktu dan ketidakpastian hingga jatuh tempo.</p>
</details>

<details>
<summary><h3>B. Menilai opsi beli ITM jangka pendek</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung harga opsi beli in-the-money (ITM) dengan waktu tersisa yang relatif pendek dan membedakan nilai intrinsik dari premi total.</p>
<h4>Poin bahasan</h4>
<p>Opsi beli ITM memiliki \(S_0\) di atas \(K\). Harga model mencakup nilai intrinsik dan nilai waktu, dengan hasil yang bergantung pada seluruh input model.</p>
<h4>Definisi &amp; notasi</h4>
<p>Nilai intrinsik opsi beli adalah \(\max(S_0-K,0)\). Nilai waktu adalah bagian harga opsi di atas nilai intrinsik. Notasi lain mengikuti subbab A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rumus \(d_1\), \(d_2\), dan \(C\) yang sama seperti pada subbab A. Nyatakan jatuh tempo pendek sebagai pecahan tahun, misalnya tiga bulan sebagai \(T=0{,}25\).</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=105\), \(K=100\), \(T=0{,}25\), \(r=0{,}03\), dan \(\sigma=0{,}25\). Diperoleh \(d_1\approx0{,}5128\), \(d_2\approx0{,}3878\), \(N(d_1)\approx0{,}6960\), dan \(N(d_2)\approx0{,}6509\). <strong>Jawaban:</strong> Rumus Black-Scholes menghasilkan \(C\approx8{,}5\) per saham; nilai intrinsiknya \(5\), sehingga terdapat nilai waktu sekitar \(3{,}5\). <strong>Latihan inti:</strong> Pertahankan input lain dan hitung harga opsi ketika waktu tersisa menjadi satu bulan.</p>
<h4>Batas Cakupan</h4>
<p>Contoh mengasumsikan opsi Eropa dan tidak memasukkan dividen. Perlakuan atas dividen dan fitur kontrak lain memerlukan input atau model yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan antara nilai intrinsik, nilai waktu, dan harga opsi selaras dengan pembahasan pasar derivatif dalam [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan selisih \(S_0-K\) dengan harga opsi. Selisih itu hanya nilai intrinsik dan tidak mencakup nilai waktu.</p>
</details>

<details>
<summary><h3>C. Menilai opsi beli OTM jangka panjang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung harga opsi beli out-of-the-money (OTM) dengan jatuh tempo lebih panjang dan melihat bagaimana peluang pergerakan selama periode tersebut tercermin dalam harga model.</p>
<h4>Poin bahasan</h4>
<p>Opsi beli OTM memiliki \(S_0\) di bawah \(K\), sehingga nilai intrinsiknya nol. Opsi masih dapat memiliki harga positif karena waktu dan volatilitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>OTM untuk opsi beli berarti \(S_0\lt K\). \(T\) diukur dalam tahun; misalnya dua tahun dinyatakan sebagai \(T=2\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung \(d_1\) dan \(d_2\) menggunakan \(T\) penuh, lalu evaluasi \(C=S_0N(d_1)-Ke^{-rT}N(d_2)\). Pastikan faktor diskonto memakai waktu jatuh tempo yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(K=110\), \(T=2\), \(r=0{,}04\), dan \(\sigma=0{,}30\). Diperoleh \(d_1\approx0{,}1761\), \(d_2\approx-0{,}2482\), \(N(d_1)\approx0{,}5699\), dan \(N(d_2)\approx0{,}4020\). <strong>Jawaban:</strong> \(C\approx100(0{,}5699)-110e^{-0{,}08}(0{,}4020)\approx16{,}2\) per saham. Nilai intrinsiknya nol, sehingga harga model terutama merupakan nilai waktu. <strong>Latihan inti:</strong> Hitung harga opsi dengan strike yang sama dan jatuh tempo satu tahun.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak memodelkan perubahan volatilitas sepanjang waktu atau distribusi hasil yang berbeda dari asumsi Black-Scholes.</p>
<h4>Keterkaitan</h4>
<p>Interpretasi harga opsi dan peran input model dibahas dalam [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<p>Menganggap opsi OTM tidak bernilai karena nilai intrinsiknya nol. Nilai intrinsik nol tidak berarti harga opsi nol sebelum jatuh tempo.</p>
</details>

<details>
<summary><h3>D. Membandingkan dua opsi beli dengan strike berbeda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan harga dua opsi beli dengan strike berbeda sambil mempertahankan input lain tetap sama.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan terkendali membantu mengisolasi pengaruh strike. Harga model tidak hanya berubah karena strike, tetapi juga karena waktu, suku bunga, volatilitas, dan harga saham.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan \(C(K)\) untuk menandai harga opsi beli dengan strike \(K\). Semua input selain strike dijaga tetap pada contoh ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap strike, hitung ulang \(d_1\), \(d_2\), dan \(C\). Jangan memakai nilai \(d_1\) atau \(d_2\) dari strike pertama untuk strike kedua.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(T=1\), \(r=0{,}03\), dan \(\sigma=0{,}25\). Untuk \(K=95\), diperoleh \(d_1\approx0{,}3302\), \(d_2\approx0{,}0802\), dan \(C\approx13{,}9\). Untuk \(K=105\), diperoleh \(d_1\approx0{,}0498\), \(d_2\approx-0{,}2002\), dan \(C\approx9{,}1\). <strong>Jawaban:</strong> Opsi dengan strike \(95\) memiliki harga model lebih tinggi daripada opsi dengan strike \(105\), dengan input lain sama. <strong>Latihan inti:</strong> Hitung dan bandingkan harga opsi untuk strike \(100\) menggunakan input yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini hanya membahas harga dua opsi secara terpisah. Strategi yang menggabungkan beberapa opsi dan paritas opsi berada di Buku 27 dan Buku 28.</p>
<h4>Keterkaitan</h4>
<p>Hubungan karakteristik opsi dengan input kontrak dibahas dalam [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan opsi dengan strike berbeda tetapi juga jatuh tempo atau volatilitas berbeda, lalu menganggap selisih harga hanya disebabkan oleh strike.</p>
</details>

<details>
<summary><h3>E. Memeriksa sensitivitas opsi beli terhadap lonjakan volatilitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa perubahan harga model ketika volatilitas dinaikkan, dengan input lain tetap sama.</p>
<h4>Poin bahasan</h4>
<p>Untuk opsi beli Eropa tanpa dividen, kenaikan volatilitas umumnya menaikkan harga model, karena pemegang opsi dapat memperoleh manfaat dari kenaikan harga tetapi kerugian saat jatuh tempo terbatas pada premi yang dibayar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sensitivitas harga opsi terhadap volatilitas sering disebut vega. Dalam latihan ini, perbandingan harga sebelum dan sesudah perubahan volatilitas cukup untuk melihat arah serta besarnya perubahan pada dua titik input.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung \(C\) dua kali dengan nilai \(\sigma\) berbeda dan input lain tetap. Selisih kedua harga adalah perubahan model untuk perubahan volatilitas yang diuji, bukan ukuran sensitivitas konstan untuk semua tingkat volatilitas.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=K=100\), \(T=1\), dan \(r=0{,}02\). Pada \(\sigma=0{,}20\), harga model sekitar \(8{,}92\); pada \(\sigma=0{,}40\), harganya sekitar \(16{,}68\). <strong>Jawaban:</strong> Kenaikan volatilitas sebesar \(0{,}20\) menaikkan harga model sekitar \(7{,}76\) per saham pada input ini. <strong>Latihan inti:</strong> Hitung harga opsi pada \(\sigma=0{,}30\), lalu bandingkan hasilnya dengan kedua harga tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Latihan ini mengubah volatilitas sebagai input, tetapi tidak membahas metode estimasi volatilitas tersirat atau pemodelan volatilitas berubah-ubah.</p>
<h4>Keterkaitan</h4>
<p>Peran volatilitas dan sensitivitas opsi dibahas dalam [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan bahwa perubahan harga opsi akan selalu linear terhadap perubahan volatilitas. Hubungan tersebut tidak harus linear dan bergantung pada input lainnya.</p>
</details>

<details>
<summary><h3>F. Menafsirkan hasil hitung ke dalam keputusan alokasi modal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah harga per saham menjadi kebutuhan modal ilustratif dan mengidentifikasi informasi yang perlu dipertimbangkan sebelum membuat keputusan alokasi.</p>
<h4>Poin bahasan</h4>
<p>Harga model per saham perlu dikalikan dengan jumlah saham yang dicakup kontrak. Premi adalah biaya awal pembeli opsi, tetapi keputusan alokasi juga perlu mempertimbangkan ukuran posisi, biaya transaksi, likuiditas, dan risiko asumsi model.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(m\) adalah pengali kontrak dan \(n\) adalah jumlah kontrak. Untuk kontrak standar dengan pengali \(m=100\), perkiraan premi total sebelum biaya adalah \(Cmn\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil harga opsi model per saham dari perhitungan, kalikan dengan pengali kontrak dan jumlah kontrak, lalu bandingkan kebutuhan dana tersebut dengan batas alokasi yang ditetapkan. Model bukan jaminan bahwa harga pasar akan sama.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika harga model adalah \(9{,}93\) per saham, satu kontrak dengan pengali \(100\) memiliki perkiraan premi \(9{,}93\times100=993\) satuan mata uang sebelum biaya. <strong>Jawaban:</strong> Untuk dua kontrak, perkiraan preminya \(1.986\) satuan mata uang. Bagi pembeli yang memegang opsi hingga kedaluwarsa, kerugian maksimum atas posisi opsi tersebut adalah premi yang dibayar, dengan mengabaikan biaya. <strong>Latihan inti:</strong> Dengan batas alokasi \(1.500\) satuan mata uang dan premi yang sama, tentukan jumlah kontrak bulat yang tidak melampaui batas tersebut sebelum biaya.</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini merupakan ilustrasi aritmetika, bukan nasihat investasi atau rekomendasi ukuran posisi. Strategi opsi dan paritas dibahas di Buku 27 dan Buku 28; simulasi numerik berada di jenjang lanjut di luar cakupan repo ini.</p>
<h4>Keterkaitan</h4>
<p>Penerapan harga opsi dan karakteristik kontrak dibahas dalam [S1] dan [S2]. Penggunaan nilai waktu dalam perhitungan finansial juga terkait dengan konsep nilai waktu uang dalam [S4].</p>
<h4>Kesalahan umum</h4>
<p>Menganggap harga model sebagai harga transaksi yang pasti, atau lupa mengalikan harga per saham dengan pengali kontrak. Periksa spesifikasi kontrak dan biaya yang berlaku sebelum menafsirkan kebutuhan modal.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan terpandu menghitung harga opsi jual</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penghitungan harga opsi jual Eropa dengan rumus Black-Scholes, lalu menafsirkan dampak perubahan input utama. Contoh memakai angka ilustratif untuk tujuan belajar, bukan kuotasi atau rekomendasi transaksi.</p>

<details>
<summary><h3>A. Menilai opsi jual ATM dan memeriksa simetri terhadap call</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghitung put at-the-money (ATM) ketika harga saham sama dengan harga pelaksanaan, lalu membandingkannya dengan call pada parameter yang sama. Perbandingan menunjukkan bahwa kesamaan ATM tidak berarti harga put dan call sama.</p>
<h4>Tujuan</h4>
<p>Menghitung harga put ATM menggunakan rumus Black-Scholes dan memeriksa hubungan harga put dengan call melalui paritas put-call.</p>
<h4>Poin bahasan</h4>
<ul>
<li>ATM berarti harga saham saat ini sama dengan harga pelaksanaan.</li>
<li>Rumus menghasilkan harga teoretis berdasarkan input yang ditentukan.</li>
<li>Put dan call dengan input sama terkait melalui paritas put-call, bukan melalui kesamaan harga.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(S_0\) adalah harga saham saat ini, \(K\) harga pelaksanaan, \(T\) waktu hingga jatuh tempo dalam tahun, \(r\) suku bunga bebas risiko kontinu, \(q\) imbal hasil dividen kontinu, dan \(\sigma\) volatilitas tahunan. \(N(x)\) adalah fungsi distribusi kumulatif normal baku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk opsi Eropa dengan dividen kontinu:</p>
<p>\(d_1=\frac{\ln(S_0/K)+(r-q+\sigma^2/2)T}{\sigma\sqrt{T}}\), \(d_2=d_1-\sigma\sqrt{T}\).</p>
<p>Harga put adalah \(P=Ke^{-rT}N(-d_2)-S_0e^{-qT}N(-d_1)\). Harga call adalah \(C=S_0e^{-qT}N(d_1)-Ke^{-rT}N(d_2)\). Paritasnya: \(C-P=S_0e^{-qT}-Ke^{-rT}\). Masukkan input, hitung \(d_1\) dan \(d_2\), lalu evaluasi nilai fungsi normal.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=K=100\), \(T=1\), \(r=0{,}05\), \(q=0\), dan \(\sigma=0{,}20\). Diperoleh \(d_1=0{,}35\), \(d_2=0{,}15\), \(N(d_1)\approx0{,}6368\), dan \(N(d_2)\approx0{,}5596\). Harga call sekitar 10,45 dan harga put sekitar 5,57. Selisih call-put sekitar 4,88, sama dengan \(100-100e^{-0{,}05}\). <strong>Jawaban:</strong> Put ATM bernilai sekitar 5,57, bukan sama dengan call ATM; perbedaan konsisten dengan paritas put-call. <strong>Latihan inti:</strong> Ulangi penghitungan dengan volatilitas 25% dan jelaskan perubahan harga put serta call.</p>
<h4>Batas Cakupan</h4>
<p>Penghitungan mengasumsikan opsi Eropa dan input Black-Scholes yang diberikan. Penurunan matematis model dan pembahasan paritas secara strategi berada di luar cakupan subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Rumus harga opsi dan hubungan put-call dibahas dalam rujukan derivatif seperti Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap opsi ATM harus memiliki harga put dan call yang sama.</li>
<li>Menggunakan \(N(d_2)\) sebagai pengganti \(N(-d_2)\) dalam rumus put.</li>
<li>Mencampur suku bunga tahunan dengan waktu yang bukan dalam satuan tahun.</li>
</ul>
</details>

<details>
<summary><h3>B. Menilai opsi jual OTM sebagai perlindungan portofolio saham</h3></summary>
<p><strong>Brief:</strong> Put out-of-the-money (OTM) memiliki harga pelaksanaan di bawah harga saham saat ini. Contoh memperlihatkan cara memperoleh harga teoretis put OTM dan menempatkannya sebagai biaya perlindungan, tanpa membahas strategi perdagangan secara rinci.</p>
<h4>Tujuan</h4>
<p>Menghitung harga put OTM dan memahami bahwa premi opsi merupakan biaya perlindungan yang dibayar pemegang opsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Put OTM memenuhi \(K \lt S_0\).</li>
<li>Nilai intrinsik put saat ini adalah nol ketika \(S_0\) melebihi \(K\), tetapi opsi tetap dapat memiliki nilai waktu.</li>
<li>Premi put tidak sama dengan kerugian maksimum portofolio saham.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan notasi \(S_0\), \(K\), \(T\), \(r\), \(q\), \(\sigma\), \(d_1\), \(d_2\), dan \(N(x)\) seperti pada Subbab A. Put OTM berarti \(S_0 \gt K\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung \(d_1\) dan \(d_2\), lalu gunakan \(P=Ke^{-rT}N(-d_2)-S_0e^{-qT}N(-d_1)\). Untuk menafsirkan biaya perlindungan pada satu saham, bandingkan premi per saham dengan jumlah saham yang diasumsikan dilindungi. Perhatikan juga ukuran kontrak, yang dapat berbeda antarproduk.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil \(S_0=100\), \(K=90\), \(T=0{,}5\), \(r=0{,}04\), \(q=0\), dan \(\sigma=0{,}25\). Diperoleh \(d_1\approx0{,}7977\) dan \(d_2\approx0{,}6209\). Dengan \(N(-d_1)\approx0{,}2126\) dan \(N(-d_2)\approx0{,}2674\), harga put sekitar 2,33 per saham. <strong>Jawaban:</strong> Put OTM tersebut memiliki premi teoretis sekitar 2,33 per saham meskipun nilai intrinsiknya saat ini nol. <strong>Latihan inti:</strong> Hitung ulang premi jika harga pelaksanaan menjadi 95, dengan input lain tetap, lalu jelaskan mengapa premi perlindungan berubah.</p>
<h4>Batas Cakupan</h4>
<p>Contoh hanya menjelaskan penilaian satu put dan interpretasi premi secara kualitatif. Pemilihan strategi, konstruksi posisi, serta analisis paritas dibahas dalam Buku 27 dan Buku 28.</p>
<h4>Keterkaitan</h4>
<p>Penilaian opsi dan peran input model dibahas dalam Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menyimpulkan bahwa put OTM tidak bernilai karena nilai intrinsiknya nol.</li>
<li>Menganggap premi put otomatis menghilangkan seluruh risiko portofolio.</li>
<li>Mengabaikan satuan premi dan ukuran kontrak saat mengaitkannya dengan jumlah saham.</li>
</ul>
</details>

<details>
<summary><h3>C. Menghitung dampak penurunan suku bunga pada harga put</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan harga put sebelum dan sesudah suku bunga bebas risiko diturunkan, sementara input lainnya tetap. Perbandingan terkontrol membantu memisahkan dampak perubahan suku bunga dari dampak perubahan faktor lain.</p>
<h4>Tujuan</h4>
<p>Menghitung perubahan harga put akibat penurunan suku bunga pada contoh Black-Scholes sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Suku bunga memengaruhi nilai kini harga pelaksanaan melalui faktor \(e^{-rT}\).</li>
<li>Dalam contoh tanpa dividen, penurunan suku bunga menaikkan harga put, dengan input lain tetap.</li>
<li>Hasil perbandingan berlaku untuk parameter dan asumsi contoh, bukan sebagai jaminan untuk setiap kondisi pasar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selain notasi sebelumnya, \(r_1\) dan \(r_2\) menandai dua tingkat suku bunga yang dibandingkan. Semua input selain \(r\) dipertahankan sama agar perubahan harga dapat dikaitkan dengan suku bunga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap tingkat suku bunga, hitung ulang \(d_1\) dan \(d_2\), kemudian gunakan \(P=Ke^{-rT}N(-d_2)-S_0e^{-qT}N(-d_1)\). Selisih dampak adalah \(P(r_2)-P(r_1)\). Jangan hanya mengubah faktor diskonto sambil membiarkan \(d_1\) dan \(d_2\) tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan \(S_0=K=100\), \(T=1\), \(\sigma=0{,}20\), dan \(q=0\). Pada \(r=0{,}05\), harga put sekitar 5,57. Turunkan suku bunga menjadi \(r=0{,}03\): \(d_1=0{,}25\), \(d_2=0{,}05\), dan harga put sekitar 6,46. <strong>Jawaban:</strong> Harga put naik sekitar 0,89, dari 5,57 menjadi 6,46, dengan input lain tetap. <strong>Latihan inti:</strong> Ulangi perbandingan untuk \(r=0{,}04\) dan \(r=0{,}02\), lalu laporkan perubahan premi.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menganggap suku bunga kontinu dan konstan untuk periode opsi. Penetapan kurva suku bunga pasar dan pengaruhnya terhadap produk nyata tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Penggunaan suku bunga dan faktor diskonto dalam penilaian derivatif dapat dirujuk pada Hull [S1], McDonald [S2], dan Kellison [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengubah suku bunga tanpa menghitung ulang \(d_1\) dan \(d_2\).</li>
<li>Mengira penurunan suku bunga selalu mengubah harga put dengan jumlah yang sama, terlepas dari input lain.</li>
<li>Mencampur suku bunga diskret dengan rumus yang memakai pemajemukan kontinu.</li>
</ul>
</details>

<details>
<summary><h3>D. Menghitung dampak dividen kontinu terhadap kenaikan harga put</h3></summary>
<p><strong>Brief:</strong> Subbab ini menambahkan imbal hasil dividen kontinu ke penghitungan dan membandingkan hasilnya dengan kasus tanpa dividen. Perubahan dihitung dengan menjaga input lain tetap agar dampak \(q\) terlihat jelas.</p>
<h4>Tujuan</h4>
<p>Menggunakan versi rumus Black-Scholes dengan dividen kontinu dan menjelaskan secara kualitatif mengapa kenaikan \(q\) dapat menaikkan harga put.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dividen kontinu dimasukkan sebagai imbal hasil \(q\) dalam model.</li>
<li>Faktor \(e^{-qT}\) muncul pada komponen harga saham dalam rumus opsi.</li>
<li>Perbandingan yang sah mengubah \(q\) saja, bukan beberapa input sekaligus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(q\) adalah imbal hasil dividen kontinu tahunan. Dalam model ini, \(q\) memengaruhi \(d_1\), \(d_2\), dan nilai kini komponen saham. Asumsi dividen kontinu merupakan penyederhanaan untuk mewakili imbal hasil dividen selama umur opsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(d_1=\frac{\ln(S_0/K)+(r-q+\sigma^2/2)T}{\sigma\sqrt{T}}\), \(d_2=d_1-\sigma\sqrt{T}\), dan \(P=Ke^{-rT}N(-d_2)-S_0e^{-qT}N(-d_1)\). Hitung harga untuk \(q=0\) dan \(q\) yang ditentukan dengan input lainnya sama, lalu bandingkan hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan \(S_0=K=100\), \(T=1\), \(r=0{,}05\), dan \(\sigma=0{,}20\). Untuk \(q=0\), harga put sekitar 5,57. Untuk \(q=0{,}02\), diperoleh \(d_1=0{,}25\), \(d_2=0{,}05\), dan harga put sekitar 6,32. <strong>Jawaban:</strong> Dalam contoh ini, kenaikan imbal hasil dividen kontinu dari 0% menjadi 2% menaikkan harga put sekitar 0,75. <strong>Latihan inti:</strong> Hitung harga put untuk \(q=0{,}01\) dengan parameter lain tetap dan bandingkan dengan kedua hasil tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan dividen kontinu konstan. Pemodelan dividen tunai terjadwal dan penyesuaian model yang lebih lanjut berada di luar cakupan pengantar ini.</p>
<h4>Keterkaitan</h4>
<p>Rumus Black-Scholes dengan imbal hasil dividen dibahas dalam teks derivatif seperti Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menghilangkan \(q\) dari \(d_1\) tetapi tetap memasukkannya dalam faktor \(e^{-qT}\).</li>
<li>Mengartikan \(q\) sebagai jumlah dividen tunai, bukan imbal hasil kontinu.</li>
<li>Menyimpulkan besarnya perubahan harga tanpa menghitung ulang komponen rumus.</li>
</ul>
</details>

<details>
<summary><h3>E. Latihan verifikasi harga put terhadap premi kuotasi pasar</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa cara membandingkan hasil model dengan premi kuotasi sebagai latihan verifikasi. Angka kuotasi yang dipakai bersifat hipotetis, sehingga contoh tidak menyatakan harga pasar aktual.</p>
<h4>Tujuan</h4>
<p>Membandingkan estimasi Black-Scholes dengan premi kuotasi yang diberikan serta mengidentifikasi input yang perlu diperiksa jika hasilnya berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan hanya bermakna jika aset acuan, harga pelaksanaan, jatuh tempo, dan satuan premi cocok.</li>
<li>Kuotasi pasar dapat berupa bid dan ask; titik tengahnya dapat digunakan sebagai pembanding sederhana, bukan sebagai harga transaksi yang dijamin.</li>
<li>Perbedaan antara model dan kuotasi tidak dengan sendirinya membuktikan adanya kesalahan pasar atau model.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Premi model adalah hasil rumus untuk input tertentu. Premi kuotasi adalah harga yang diamati atau diberikan sebagai pembanding. Selisih absolut adalah premi kuotasi dikurangi premi model. Selisih persentase dapat dihitung relatif terhadap premi model, jika premi model tidak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung harga put model dengan rumus Black-Scholes sesuai input. Cocokkan spesifikasi opsi dengan kuotasi, lalu hitung selisih \(P_{\text{kuotasi}}-P_{\text{model}}\). Untuk persentase selisih, gunakan \(100\frac{P_{\text{kuotasi}}-P_{\text{model}}}{P_{\text{model}}}\%\). Tinjau kembali input dan satuan sebelum menafsirkan selisih.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk opsi pada Subbab A, harga model sekitar 5,57. Misalkan premi kuotasi ilustratif adalah 5,80 per saham. Selisihnya sekitar \(5{,}80-5{,}57=0{,}23\), atau sekitar 4,1% dari harga model. <strong>Jawaban:</strong> Kuotasi ilustratif tersebut sekitar 0,23 per saham lebih tinggi daripada estimasi model; perbandingan ini belum memperhitungkan bid-ask, biaya transaksi, atau ketidakpastian input. <strong>Latihan inti:</strong> Jika bid hipotetis 5,65 dan ask hipotetis 5,95, hitung titik tengahnya dan bandingkan dengan premi model 5,57.</p>
<h4>Batas Cakupan</h4>
<p>Contoh bukan rekomendasi membeli atau menjual opsi dan tidak menggunakan data pasar aktual. Metode numerik simulasi dan pemodelan lebih lanjut berada di luar cakupan repo ini.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan model dan harga opsi pasar serta pembahasan input penilaian dapat ditelusuri pada Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Membandingkan opsi dengan jatuh tempo atau harga pelaksanaan yang berbeda.</li>
<li>Mencampur premi per saham dengan nilai kontrak penuh.</li>
<li>Memperlakukan kuotasi hipotetis atau titik tengah bid-ask sebagai harga transaksi yang pasti.</li>
<li>Mengabaikan ketepatan input volatilitas, suku bunga, dan dividen.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 15: Studi kasus menaksir volatilitas tersirat secara praktis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara menaksir volatilitas tersirat dengan mencocokkan harga opsi pasar dan harga model Black-Scholes. Pembahasan berfokus pada interpretasi hasil, bukan pada penurunan matematis model.</p>

<details>
<summary><h3>A. Prinsip pencocokan harga pasar dengan harga model melalui coba-coba terarah</h3></summary>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memahami bahwa volatilitas tersirat adalah nilai volatilitas yang, jika dimasukkan ke model Black-Scholes bersama input lain yang ditetapkan, menghasilkan harga model yang sama atau mendekati harga opsi di pasar.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Harga pasar menjadi sasaran pencocokan, sedangkan volatilitas menjadi input yang dicari.</li>
<li>Input selain volatilitas harus ditentukan terlebih dahulu, termasuk harga aset acuan, harga pelaksanaan, waktu hingga jatuh tempo, suku bunga, dan dividen atau hasil kontinu jika relevan.</li>
<li>Untuk opsi beli Eropa standar, dengan input lain tetap, kenaikan volatilitas umumnya menaikkan harga model.</li>
<li>Harga pasar yang dipakai sebaiknya mencerminkan transaksi yang dapat dilakukan. Spread bid-ask dan waktu pengamatan dapat memengaruhi hasil.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>\(C_{\mathrm{pasar}}\) adalah harga pasar opsi beli dan \(C_{\mathrm{BS}}(\sigma)\) adalah harga opsi beli menurut Black-Scholes pada volatilitas \(\sigma\). Volatilitas tersirat, \(\sigma_{\mathrm{imp}}\), adalah nilai yang dicari agar \(C_{\mathrm{BS}}(\sigma_{\mathrm{imp}})\) sama atau cukup dekat dengan \(C_{\mathrm{pasar}}\). Volatilitas dinyatakan sebagai tingkat tahunan dalam desimal, sehingga 20% ditulis sebagai \(0{,}20\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk opsi beli Eropa dengan hasil kontinu \(q\), rumus harga yang digunakan sebagai alat hitung adalah:</p>
<p>\[
C_{\mathrm{BS}}=S_0e^{-qT}N(d_1)-Ke^{-rT}N(d_2)
\]</p>
<p>\[
d_1=\frac{\ln(S_0/K)+(r-q+\sigma^2/2)T}{\sigma\sqrt{T}},
\qquad
d_2=d_1-\sigma\sqrt{T}
\]</p>
<p>Di sini \(S_0\) adalah harga aset acuan saat ini, \(K\) adalah harga pelaksanaan, \(T\) adalah waktu hingga jatuh tempo dalam tahun, \(r\) adalah suku bunga kontinu, dan \(N\) adalah fungsi distribusi kumulatif normal baku. Prosedur praktisnya: tetapkan input pasar selain volatilitas, hitung harga model pada suatu tebakan volatilitas, bandingkan dengan harga pasar, lalu naikkan atau turunkan tebakan sesuai arah selisih. Ulangi hingga selisih harga cukup kecil untuk tujuan analisis.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan \(S_0=100\), \(K=100\), \(r=5\%\), \(q=0\), \(T=1\) tahun, dan harga pasar opsi beli \(10{,}45\). Dengan \(\sigma=20\%\), diperoleh \(d_1=0{,}35\), \(d_2=0{,}15\), serta harga Black-Scholes sekitar \(10{,}45\). <strong>Jawaban:</strong> Volatilitas tersiratnya sekitar 20% per tahun, berdasarkan input dan pembulatan tersebut. <strong>Latihan inti:</strong> Ulangi pencocokan jika harga pasar opsi yang sama adalah 12,00. Jelaskan apakah tebakan volatilitas perlu dinaikkan atau diturunkan.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini memakai rumus Black-Scholes sebagai alat hitung dan tidak menurunkan rumusnya. Hasil pencocokan bukan jaminan bahwa harga pasar akan bergerak sesuai model; ia hanya menyatakan volatilitas yang konsisten dengan harga dan input yang dipilih.</p>

<h4>Keterkaitan</h4>
<p>Rumus opsi dan peran input Black-Scholes dibahas dalam [S1] dan [S2]. Untuk penjelasan umum tentang faktor nilai waktu dan tingkat bunga, lihat [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap volatilitas tersirat sebagai angka yang diamati langsung, bukan hasil pencocokan model.</li>
<li>Mencampur volatilitas tahunan dengan waktu dalam satuan hari tanpa konvensi konversi yang konsisten.</li>
<li>Mengubah beberapa input sekaligus sehingga tidak jelas faktor mana yang menghasilkan perubahan harga model.</li>
<li>Mengabaikan spread bid-ask atau memakai harga lama yang tidak lagi mewakili kondisi pasar.</li>
</ul>
</details>

<details>
<summary><h3>B. Mempersempit rentang pencarian volatilitas tersirat (metode bagi dua intuitif)</h3></summary>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan metode bagi dua secara intuitif untuk mempersempit rentang volatilitas yang menghasilkan harga model di bawah dan di atas harga pasar.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Mulai dengan batas bawah dan batas atas volatilitas yang masuk akal.</li>
<li>Hitung harga model pada titik tengah rentang.</li>
<li>Bandingkan harga model titik tengah dengan harga pasar, lalu pertahankan bagian rentang yang masih mengurung sasaran.</li>
<li>Metode ini mudah dijelaskan, tetapi memerlukan harga model yang bergerak teratur terhadap volatilitas pada rentang yang digunakan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>\(\sigma_L\) adalah batas bawah dan \(\sigma_U\) batas atas rentang pencarian. Titik tengahnya adalah \(\sigma_M=(\sigma_L+\sigma_U)/2\). Selisih pencocokan dapat ditulis \(f(\sigma)=C_{\mathrm{BS}}(\sigma)-C_{\mathrm{pasar}}\). Rentang mengurung solusi jika nilai \(f\) pada kedua batas memiliki tanda berlawanan atau salah satunya sama dengan nol.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk opsi beli standar, jika \(C_{\mathrm{BS}}(\sigma_M)\) lebih rendah daripada harga pasar, dan harga model meningkat terhadap volatilitas, solusi berada di antara \(\sigma_M\) dan \(\sigma_U\). Jika harga model titik tengah lebih tinggi daripada harga pasar, solusi berada di antara \(\sigma_L\) dan \(\sigma_M\). Teruskan pembagian rentang sampai lebar rentang atau selisih harga memenuhi ketelitian yang dibutuhkan. Setiap langkah mengurangi lebar rentang menjadi separuh.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan input \(S_0=100\), \(K=100\), \(r=5\%\), \(q=0\), \(T=1\), dan \(C_{\mathrm{pasar}}=11{,}00\). Pada \(\sigma=20\%\), harga model sekitar \(10{,}45\); pada \(\sigma=30\%\), sekitar \(14{,}23\). Titik tengah pertama adalah 25%, yang menghasilkan harga sekitar \(12{,}34\), lebih tinggi daripada sasaran. <strong>Jawaban:</strong> Rentang berikutnya adalah 20% sampai 25%. Titik tengahnya 22,5%, dengan harga sekitar \(11{,}39\), sehingga rentang berikutnya menjadi 20% sampai 22,5%. Pencarian lebih lanjut memberi nilai sekitar 21,5% untuk harga sasaran 11,00, dengan perbedaan kecil akibat pembulatan. <strong>Latihan inti:</strong> Lanjutkan satu langkah bagi dua dari rentang 20% sampai 22,5%, lalu tentukan rentang baru berdasarkan perbandingan harga model dengan 11,00.</p>

<h4>Batas Cakupan</h4>
<p>Contoh memakai pendekatan numerik sederhana dan angka harga yang dibulatkan. Metode bagi dua di sini dijelaskan sebagai prosedur pencarian, bukan sebagai pembahasan algoritme numerik umum atau implementasi perangkat lunak.</p>

<h4>Keterkaitan</h4>
<p>Hubungan monoton antara volatilitas dan nilai opsi serta penggunaan volatilitas tersirat sebagai input pasar dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<ul>
<li>Memilih rentang awal yang tidak mengurung solusi.</li>
<li>Menganggap titik tengah sebagai jawaban akhir sebelum memeriksa harga modelnya.</li>
<li>Mengubah batas yang salah setelah membandingkan harga titik tengah dengan sasaran.</li>
<li>Melaporkan ketelitian desimal berlebihan meskipun harga pasar dan input hanya diketahui secara kasar.</li>
</ul>
</details>

<details>
<summary><h3>C. Membandingkan volatilitas tersirat antar jatuh tempo (term structure)</h3></summary>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membaca pola volatilitas tersirat untuk opsi dengan jatuh tempo berbeda sebagai struktur waktu volatilitas tersirat, sambil memperhatikan keseragaman karakteristik opsi yang dibandingkan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Volatilitas tersirat dapat berbeda antar jatuh tempo meskipun aset acuannya sama.</li>
<li>Perbandingan yang lebih bermakna memakai opsi dengan harga pelaksanaan dan jenis yang sebanding, serta kuotasi yang diambil pada waktu yang sama.</li>
<li>Kurva yang naik, turun, atau memiliki tonjolan pada jatuh tempo tertentu dapat mencerminkan ekspektasi dan permintaan pasar yang berbeda menurut horizon.</li>
<li>Struktur waktu volatilitas tersirat bukan ramalan pasti atas volatilitas terealisasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Struktur waktu volatilitas tersirat adalah kumpulan nilai \(\sigma_{\mathrm{imp}}(T)\) yang ditaksir untuk berbagai waktu jatuh tempo \(T\). Istilah “term structure” merujuk pada pola nilai tersebut terhadap jatuh tempo, bukan pada satu volatilitas yang berlaku untuk semua horizon.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap jatuh tempo, cocokkan harga opsi pasar dengan harga Black-Scholes memakai input yang sesuai untuk jatuh tempo itu. Catat pasangan \((T,\sigma_{\mathrm{imp}}(T))\). Sebelum membandingkan, periksa konsistensi jenis opsi, tingkat kedekatan harga pelaksanaan terhadap harga aset acuan, waktu pengamatan, suku bunga, dan perlakuan dividen. Tafsirkan pola sebagai deskripsi harga pasar pada saat pengamatan, bukan sebagai kepastian mengenai masa depan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan hasil pencocokan untuk opsi dengan karakteristik yang sebanding pada satu tanggal pengamatan adalah 18% untuk jatuh tempo 1 bulan, 22% untuk 3 bulan, dan 20% untuk 6 bulan. <strong>Jawaban:</strong> Kurva naik dari 1 ke 3 bulan lalu turun pada 6 bulan. Ini menunjukkan bahwa harga pasar pada saat itu menyiratkan volatilitas relatif lebih tinggi untuk horizon 3 bulan dibandingkan dua jatuh tempo lainnya, tetapi tidak membuktikan volatilitas terealisasi pasti mengikuti pola tersebut. <strong>Latihan inti:</strong> Sebutkan dua faktor pembanding yang perlu diperiksa sebelum menyimpulkan bahwa perbedaan angka tersebut benar-benar mencerminkan pola jatuh tempo.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini membahas pembacaan deskriptif struktur waktu volatilitas tersirat. Pemodelan permukaan volatilitas, kalibrasi lintas opsi, dan metode numerik untuk membentuk kurva berada di luar cakupan.</p>

<h4>Keterkaitan</h4>
<p>Pembahasan volatilitas tersirat dan perbedaan karakteristik opsi menurut jatuh tempo dapat dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<ul>
<li>Membandingkan opsi dengan tingkat kedekatan harga pelaksanaan yang sangat berbeda tanpa memberi catatan.</li>
<li>Membandingkan kuotasi yang diambil pada waktu pasar berbeda.</li>
<li>Menganggap setiap kenaikan volatilitas tersirat menurut jatuh tempo sebagai prediksi langsung bahwa volatilitas aktual akan meningkat.</li>
<li>Mengabaikan spread bid-ask yang dapat membuat perbedaan kecil antartaksiran tidak bermakna.</li>
</ul>
</details>

<details>
<summary><h3>D. Membedakan mahal-murah opsi berbasis volatilitas tersirat vs historis</h3></summary>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan volatilitas tersirat yang diturunkan dari harga opsi dengan volatilitas historis yang dihitung dari pergerakan harga aset acuan, serta memahami keterbatasan perbandingannya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Volatilitas tersirat adalah ukuran yang konsisten dengan harga opsi pasar dan model yang dipakai.</li>
<li>Volatilitas historis merangkum variasi imbal hasil yang telah terjadi selama jendela pengamatan tertentu.</li>
<li>Perbandingan keduanya dapat memberi konteks, tetapi tidak secara otomatis menetapkan bahwa opsi terlalu mahal atau terlalu murah.</li>
<li>Hasil bergantung pada pilihan periode historis, frekuensi data, model, serta kondisi pasar saat ini.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>\(\sigma_{\mathrm{imp}}\) menyatakan volatilitas tersirat. \(\sigma_{\mathrm{hist}}\) menyatakan estimasi volatilitas historis yang dianualisasi. Untuk imbal hasil log harian \(u_i=\ln(S_i/S_{i-1})\), estimasi simpangan baku sampel harian adalah \(s=\sqrt{\sum_{i=1}^{n}(u_i-\bar{u})^2/(n-1)}\). Dengan \(m\) pengamatan per tahun, estimasi tahunan yang lazim adalah \(s\sqrt{m}\), berdasarkan konvensi dan asumsi yang dipilih.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung atau ambil estimasi volatilitas historis dengan jendela dan frekuensi yang dinyatakan secara jelas. Bandingkan dengan volatilitas tersirat untuk opsi yang relevan, dengan memperhatikan jatuh tempo dan karakteristik opsi. Jika \(\sigma_{\mathrm{imp}}\) lebih tinggi daripada \(\sigma_{\mathrm{hist}}\), opsi dapat disebut memiliki volatilitas tersirat lebih tinggi daripada ukuran historis yang dipilih. Sebutan itu adalah perbandingan relatif, bukan kesimpulan valuasi yang pasti.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika volatilitas tersirat opsi 24% dan volatilitas historis tahunan dari jendela yang dipilih 18%, selisihnya adalah 6 poin persentase. Rasio keduanya adalah \(24/18=1{,}33\), atau sekitar 1,33 kali. <strong>Jawaban:</strong> Opsi memiliki volatilitas tersirat yang lebih tinggi daripada estimasi historis tersebut. Perbandingan ini saja belum cukup untuk menyatakan opsi mahal secara menyeluruh karena periode historis, risiko ke depan, dan harga opsi relatif terhadap kebutuhan analisis juga penting. <strong>Latihan inti:</strong> Jelaskan bagaimana kesimpulan perbandingan dapat berubah jika jendela historis diperpanjang hingga mencakup periode pasar yang sangat tenang.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ini bersifat edukatif dan bukan rekomendasi transaksi. Pembahasan tidak menetapkan ambang universal untuk menyebut opsi mahal atau murah dan tidak menghitung hasil strategi opsi.</p>

<h4>Keterkaitan</h4>
<p>Perbedaan volatilitas yang digunakan dalam penilaian opsi dan pengukuran berbasis data pasar dibahas dalam konteks derivatif pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap volatilitas historis sebagai ramalan yang pasti untuk volatilitas mendatang.</li>
<li>Membandingkan angka tahunan dengan angka harian tanpa konversi yang konsisten.</li>
<li>Menyimpulkan opsi terlalu mahal hanya karena volatilitas tersirat lebih tinggi daripada volatilitas historis.</li>
<li>Tidak menyebutkan jendela data yang digunakan untuk menghitung volatilitas historis.</li>
</ul>
</details>

<details>
<summary><h3>E. Menyusun kesimpulan valuasi singkat dari pembacaan pasar</h3></summary>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyusun ringkasan valuasi yang singkat, terukur, dan transparan berdasarkan harga pasar opsi, volatilitas tersirat, perbandingan jatuh tempo, dan konteks volatilitas historis.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan tanggal atau waktu pengamatan serta harga pasar opsi yang dipakai.</li>
<li>Sebutkan input utama model dan hasil volatilitas tersirat dengan satuan yang jelas.</li>
<li>Jika membandingkan beberapa jatuh tempo atau volatilitas historis, tuliskan periode dan dasar perbandingannya.</li>
<li>Nyatakan keterbatasan penting, seperti spread bid-ask, pembulatan, atau asumsi model.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Ringkasan valuasi adalah catatan singkat yang memisahkan fakta pengamatan, hasil model, dan interpretasi. Fakta pengamatan mencakup harga dan tanggal; hasil model mencakup volatilitas tersirat; interpretasi menjelaskan arti relatifnya tanpa mengubah taksiran menjadi kepastian.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun kesimpulan dengan urutan berikut: (1) identifikasi opsi dan waktu pengamatan, (2) tuliskan input Black-Scholes yang penting, (3) laporkan volatilitas tersirat hasil pencocokan, (4) bandingkan dengan jatuh tempo lain atau volatilitas historis bila tersedia, dan (5) tutup dengan batas interpretasi. Gunakan kata seperti “menyiratkan”, “lebih tinggi daripada pembanding”, atau “berdasarkan input yang digunakan” agar tingkat kepastian tetap proporsional.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk opsi beli dengan \(S_0=100\), \(K=100\), \(r=5\%\), \(q=0\), dan \(T=1\) tahun, harga pasar 11,00 menghasilkan volatilitas tersirat sekitar 21,5% melalui pencocokan Black-Scholes. Jika estimasi historis yang dipilih adalah 18%, selisihnya sekitar 3,5 poin persentase. <strong>Jawaban:</strong> Kesimpulan singkat yang wajar ialah: “Pada waktu pengamatan, harga pasar opsi konsisten dengan volatilitas tersirat sekitar 21,5% per tahun berdasarkan input Black-Scholes yang dicantumkan. Angka ini sekitar 3,5 poin persentase di atas estimasi historis 18% untuk jendela yang dipilih; perbandingan tersebut tidak dengan sendirinya membuktikan bahwa opsi terlalu mahal.” <strong>Latihan inti:</strong> Tambahkan satu kalimat batasan yang menyebutkan dampak spread bid-ask atau ketidakpastian pemilihan jendela historis.</p>

<h4>Batas Cakupan</h4>
<p>Kesimpulan bab ini adalah ringkasan analitis atas input dan harga yang diamati, bukan saran investasi. Strategi opsi dan paritas opsi berada di Buku 27 dan Buku 28; model binomial berada di Buku 29. Kalkulus stokastik, penurunan PDE opsi, dan metode numerik simulasi dibahas pada jenjang lanjut di luar cakupan buku ini.</p>

<h4>Keterkaitan</h4>
<p>Penggunaan model Black-Scholes dan interpretasi faktor harga opsi dirujuk pada [S1] dan [S2]. Konsep tingkat bunga yang mendasari input suku bunga dapat ditinjau dalam [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<ul>
<li>Menyajikan hasil volatilitas tersirat tanpa mencantumkan input atau jatuh tempo.</li>
<li>Mencampur fakta harga pasar dengan interpretasi tanpa membedakannya.</li>
<li>Menggunakan kata “pasti” untuk menjelaskan hubungan antara volatilitas tersirat dan volatilitas yang akan terealisasi.</li>
<li>Mengabaikan ketidakpastian akibat kuotasi, pembulatan, serta pilihan model.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 16: Batas model Black-Scholes dan realitas pasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan Black-Scholes sebagai model acuan yang berguna, tetapi tidak sebagai gambaran lengkap tentang semua keadaan pasar. Pembahasan menyoroti risiko yang tidak terwakili dengan baik oleh asumsi model dan menunjukkan kapan analisis lanjutan diperlukan.</p>

<details>
<summary><h3>A. Fenomena ekor tebal (fat tails) dan lonjakan harga ekstrem</h3></summary>
<p><strong>Brief:</strong> Model Black-Scholes mengasumsikan perubahan harga logaritmik berdistribusi normal dalam kerangka modelnya. Data pasar dapat memperlihatkan pergerakan ekstrem yang lebih sering daripada perkiraan distribusi normal, serta lonjakan harga yang tidak menyerupai perubahan kontinu kecil.</p>
<h4>Tujuan</h4>
<p>Menjelaskan makna ekor tebal dan lonjakan harga ekstrem, serta memahami mengapa asumsi distribusi normal perlu diperlakukan sebagai penyederhanaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ekor tebal berarti peluang hasil yang sangat jauh dari nilai tengah dapat lebih besar daripada yang diperkirakan oleh distribusi normal dengan parameter yang sama.</li>
<li>Lonjakan harga dapat terjadi karena berita, pengumuman, gangguan pasar, atau perubahan mendadak pada ekspektasi pelaku pasar.</li>
<li>Harga opsi yang diamati dapat menyiratkan volatilitas berbeda untuk strike atau jatuh tempo berbeda. Pola ini menunjukkan bahwa satu volatilitas konstan tidak selalu cocok dengan seluruh pasar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(R\) adalah imbal hasil logaritmik selama selang waktu tertentu, \(S_t\) harga aset pada waktu \(t\), dan \(\sigma\) volatilitas tahunan. Imbal hasil logaritmik didefinisikan sebagai \(R=\ln(S_{t+\Delta t}/S_t)\). Dalam model Black-Scholes, sebaran imbal hasil dibentuk oleh asumsi proses model yang menghasilkan distribusi lognormal untuk harga aset pada waktu mendatang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk perubahan harian dengan volatilitas tahunan \(\sigma\), pendekatan simpangan baku harian adalah \(\sigma_{\text{hari}}\approx \sigma/\sqrt{252}\), jika diasumsikan ada 252 hari perdagangan dalam setahun. Sebagai gambaran pembanding, peluang normal dua sisi untuk pergerakan lebih dari tiga simpangan baku sekitar 0,27%. Angka ini adalah acuan distribusi normal, bukan jaminan atau ramalan peluang pasar yang sebenarnya.</p>
<p>Prosedur pembacaan: tentukan horizon pengamatan, bandingkan frekuensi pergerakan ekstrem pada data dengan acuan model, lalu nyatakan dengan jelas bahwa perbandingan historis tidak otomatis memprediksi kejadian berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika volatilitas tahunan 20% dan digunakan 252 hari perdagangan, perkiraan simpangan baku harian adalah \(0{,}20/\sqrt{252}\approx0{,}0126\), atau sekitar 1,26%. Tiga kali nilai tersebut sekitar 3,78%. <strong>Jawaban:</strong> Pergerakan harian sekitar 3,78% setara dengan tiga simpangan baku menurut pendekatan ini, tetapi peluang aktualnya dapat berbeda dan tidak dapat disimpulkan hanya dari asumsi model. <strong>Latihan inti:</strong> Hitung perkiraan simpangan baku harian untuk volatilitas tahunan 30%, kemudian jelaskan mengapa hasilnya bukan batas maksimum perubahan harga.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas estimasi distribusi ekor tebal, teori nilai ekstrem, proses lompatan, atau teknik simulasi. Topik tersebut memerlukan perangkat statistik dan model lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Hull membahas asumsi Black-Scholes dan pola volatilitas opsi yang diamati di pasar [S1]. McDonald juga menyediakan landasan mengenai harga derivatif dan perilaku harga yang mendasari pemodelan opsi [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap pergerakan ekstrem mustahil hanya karena model normal memberi peluang kecil.</li>
<li>Menyebut pergerakan yang melebihi tiga simpangan baku sebagai bukti tunggal bahwa model selalu gagal.</li>
<li>Menyamakan volatilitas historis dengan peluang pasti untuk kejadian mendatang.</li>
</ul>
</details>

<details>
<summary><h3>B. Volatilitas stokastik dan perubahan rezim pasar saat krisis</h3></summary>
<p><strong>Brief:</strong> Black-Scholes standar menggunakan volatilitas konstan sepanjang umur opsi. Dalam praktik, volatilitas berubah dari waktu ke waktu dan dapat meningkat tajam ketika kondisi pasar bergeser, terutama saat krisis.</p>
<h4>Tujuan</h4>
<p>Memahami perbedaan antara volatilitas konstan dalam model dasar dan volatilitas yang berubah dalam pasar, tanpa masuk ke penurunan model stokastik lanjutan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Volatilitas historis dihitung dari perubahan harga masa lalu, sedangkan volatilitas tersirat diperoleh dari harga opsi melalui suatu model.</li>
<li>Volatilitas dapat berkelompok: periode dengan perubahan besar cenderung diikuti periode yang juga bergejolak.</li>
<li>Perubahan rezim dapat mengubah tingkat volatilitas, korelasi, likuiditas, dan perilaku pelaku pasar secara bersamaan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volatilitas \(\sigma\) adalah ukuran skala perubahan harga dalam suatu horizon. Volatilitas stokastik merujuk pada kerangka ketika tingkat volatilitas itu sendiri berubah secara acak menurut waktu. Istilah perubahan rezim digunakan secara deskriptif untuk peralihan kondisi pasar, misalnya dari keadaan relatif tenang ke keadaan bergejolak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk imbal hasil logaritmik harian \(r_i\), salah satu estimasi sederhana volatilitas historis tahunan adalah \(s_{\text{tahunan}}=s_{\text{harian}}\sqrt{252}\), dengan \(s_{\text{harian}}\) sebagai simpangan baku sampel. Rumus ini merangkum data historis menurut jendela yang dipilih; hasilnya bergantung pada panjang jendela dan tidak dengan sendirinya mengantisipasi perubahan rezim.</p>
<p>Prosedur pengantar: sebutkan sumber volatilitas, jendela pengamatan, satuan waktu, dan keterbatasan estimasi sebelum membandingkannya dengan volatilitas tersirat.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika simpangan baku harian sampel adalah 1,5%, estimasi tahunan dengan 252 hari perdagangan adalah \(0{,}015\sqrt{252}\approx0{,}2381\), atau sekitar 23,81%. <strong>Jawaban:</strong> Angka tersebut adalah estimasi historis tahunan berdasarkan asumsi penskalaan akar waktu, bukan volatilitas yang dijamin berlaku pada periode berikutnya. <strong>Latihan inti:</strong> Jika simpangan baku harian 2%, hitung estimasi tahunan dengan konvensi 252 hari dan jelaskan dampak penggunaan jendela data yang lebih pendek.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menurunkan model volatilitas stokastik, model rezim Markov, atau model volatilitas lokal. Penurunan matematis dan teknik kalibrasinya termasuk materi lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Hull membahas volatilitas tersirat dan pola volatilitas opsi sebagai bagian dari penggunaan model opsi [S1]. McDonald membahas dasar pasar derivatif serta konsep yang diperlukan untuk menempatkan volatilitas dalam penilaian opsi [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap estimasi volatilitas historis sebagai ramalan yang pasti.</li>
<li>Menggunakan angka volatilitas tanpa menyebut horizon dan satuannya.</li>
<li>Menganggap volatilitas tersirat sebagai ukuran murni ekspektasi, padahal harga opsi juga dipengaruhi faktor pasar lain.</li>
</ul>
</details>

<details>
<summary><h3>C. Keterbatasan likuiditas dan batasan penjualan kosong (short selling)</h3></summary>
<p><strong>Brief:</strong> Rumus harga dalam model ideal tidak memasukkan seluruh biaya dan kendala transaksi. Spread bid-ask, kedalaman pasar, biaya pendanaan, serta keterbatasan meminjam aset dapat menghalangi pelaksanaan lindung nilai seperti yang diasumsikan model.</p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana likuiditas dan kendala short selling membuat harga serta lindung nilai aktual berbeda dari perhitungan ideal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Harga bid dan ask dapat berbeda; transaksi yang dilakukan segera dapat menimbulkan biaya terhadap harga tengah yang dikutip.</li>
<li>Likuiditas dapat menurun saat pasar tertekan, sehingga transaksi besar berpotensi memengaruhi harga.</li>
<li>Short selling dapat memerlukan peminjaman aset, jaminan, dan kepatuhan terhadap aturan yang berlaku. Aset pinjaman juga dapat ditarik kembali atau menjadi mahal untuk dipinjam.</li>
<li>Biaya transaksi dan kendala operasional dapat membuat penyesuaian lindung nilai tidak berlangsung mulus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bid adalah harga yang bersedia dibayar pembeli, sedangkan ask adalah harga yang diminta penjual. Spread bid-ask adalah selisih antara ask dan bid. Short selling adalah penjualan aset yang dipinjam dengan kewajiban untuk mengembalikannya. Delta hedge adalah upaya mengurangi sensitivitas posisi opsi terhadap perubahan kecil harga aset acuan melalui posisi pada aset tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kuotasi bid \(B\) dan ask \(A\), spread absolut adalah \(A-B\), sedangkan titik tengah kuotasi adalah \((A+B)/2\). Jika harga tengah dipakai sebagai patokan, biaya eksekusi untuk membeli pada ask atau menjual pada bid dapat berbeda dari hasil perhitungan yang mengasumsikan transaksi tanpa biaya.</p>
<p>Dalam penilaian pelaksanaan lindung nilai, catat ukuran posisi, harga bid-ask, ketersediaan aset pinjaman, kebutuhan jaminan, dan kemungkinan perubahan biaya. Langkah ini merupakan pemeriksaan praktis, bukan model lengkap biaya transaksi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Suatu aset memiliki bid 99,90 dan ask 100,10. Spread-nya adalah \(100{,}10-99{,}90=0{,}20\), sementara titik tengahnya 100,00. <strong>Jawaban:</strong> Pembelian segera pada ask berada 0,10 di atas titik tengah per unit, sebelum memperhitungkan biaya lain atau dampak ukuran transaksi. <strong>Latihan inti:</strong> Hitung spread dan titik tengah jika bid 49,80 dan ask 50,20, lalu jelaskan mengapa titik tengah belum tentu merupakan harga yang dapat dieksekusi.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menguraikan model biaya transaksi, mikrostruktur pasar, kebutuhan agunan secara rinci, maupun aturan short selling di yurisdiksi tertentu. Penerapan nyata harus mengikuti ketentuan pasar dan lembaga yang relevan.</p>
<h4>Keterkaitan</h4>
<p>Hull membahas praktik pasar opsi dan kendala yang relevan bagi penggunaan lindung nilai [S1]. McDonald memberikan konteks mengenai pasar derivatif dan transaksi instrumen keuangan [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap harga tengah selalu dapat diperdagangkan.</li>
<li>Mengasumsikan aset selalu tersedia untuk dipinjam dan biaya pinjamannya tetap.</li>
<li>Menganggap perubahan delta dapat dilindung nilai tanpa biaya, jeda waktu, atau risiko eksekusi.</li>
</ul>
</details>

<details>
<summary><h3>D. Mengapa praktisi tetap memakai Black-Scholes sebagai bahasa kuotasi</h3></summary>
<p><strong>Brief:</strong> Walaupun asumsi modelnya tidak sepenuhnya menggambarkan pasar, Black-Scholes tetap menyediakan kerangka bersama untuk menyampaikan harga opsi, volatilitas tersirat, dan sensitivitas. Penggunaannya sebagai bahasa kuotasi tidak berarti semua asumsi model dianggap benar secara harfiah.</p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi Black-Scholes sebagai standar komunikasi pasar dan alat pembanding yang praktis, bukan sebagai deskripsi sempurna tentang dunia nyata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Volatilitas tersirat mengubah harga opsi yang diamati menjadi angka yang mudah dibandingkan dalam kerangka model.</li>
<li>Delta dan sensitivitas lain memberi bahasa ringkas untuk membahas paparan harga opsi terhadap perubahan faktor pasar.</li>
<li>Kuotasi yang memakai model sama memudahkan komunikasi, sementara perbedaan asumsi dan kondisi kontrak tetap perlu dinyatakan.</li>
<li>Harga aktual transaksi, volatilitas tersirat, dan nilai model adalah konsep yang berkaitan tetapi tidak identik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volatilitas tersirat adalah nilai \(\sigma\) yang membuat harga dari rumus model sesuai dengan harga opsi yang dijadikan masukan, dengan parameter lain ditetapkan. \(N(x)\) menyatakan fungsi distribusi kumulatif normal baku. Untuk opsi beli Eropa tanpa dividen, delta model Black-Scholes adalah \(N(d_1)\), dengan \(d_1=[\ln(S/K)+(r+\sigma^2/2)T]/(\sigma\sqrt{T})\). \(S\) adalah harga aset, \(K\) harga pelaksanaan, \(r\) suku bunga kontinu, dan \(T\) waktu hingga jatuh tempo dalam tahun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Harga opsi beli Eropa tanpa dividen dalam Black-Scholes adalah \(C=S N(d_1)-K e^{-rT}N(d_2)\), dengan \(d_2=d_1-\sigma\sqrt{T}\). Untuk mengubah harga opsi menjadi volatilitas tersirat, masukkan harga pasar dan parameter kontrak, kemudian cari nilai \(\sigma\) yang menyetarakan harga model dengan harga tersebut. Pencarian nilai ini dalam praktik menggunakan prosedur komputasi; langkah numeriknya tidak dibahas di sini.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk opsi beli Eropa tanpa dividen dengan \(S=100\), \(K=100\), \(r=5\%\), \(\sigma=20\%\), dan \(T=1\) tahun, rumus Black-Scholes menghasilkan \(d_1=0{,}35\) dan \(d_2=0{,}15\). Hasil hitungnya sekitar \(C=10{,}45\) dan delta \(N(0{,}35)\approx0{,}6368\). <strong>Jawaban:</strong> Dalam model, perubahan kecil sebesar 1 unit pada \(S\) berkaitan dengan perubahan harga opsi sekitar 0,6368 unit, dengan faktor lain tetap. <strong>Latihan inti:</strong> Ulangi pembacaan delta untuk posisi opsi beli yang sama, tetapi jelaskan secara kualitatif mengapa delta bukan rasio lindung nilai yang tetap sepanjang waktu.</p>
<h4>Batas Cakupan</h4>
<p>Rumus contoh mengasumsikan opsi beli Eropa tanpa dividen dan parameter yang sesuai dengan bentuk dasar model. Penyesuaian untuk fitur kontrak atau aset lain tidak dibahas secara menyeluruh dalam subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Hull menjelaskan penggunaan Black-Scholes, volatilitas tersirat, dan sensitivitas opsi dalam praktik [S1]. McDonald juga menyajikan kerangka penilaian opsi yang menjadi dasar pemakaian model sebagai bahasa kuotasi [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap kecocokan harga melalui volatilitas tersirat membuktikan asumsi model benar.</li>
<li>Membandingkan volatilitas tersirat tanpa menyamakan jenis opsi, strike, jatuh tempo, dan konvensi kuotasi.</li>
<li>Menganggap delta sebagai perubahan harga opsi yang tetap untuk setiap perubahan harga aset.</li>
</ul>
</details>

<details>
<summary><h3>E. Kaitan model dengan kebutuhan manajemen risiko tingkat lanjut</h3></summary>
<p><strong>Brief:</strong> Delta hedging mengurangi paparan lokal terhadap perubahan kecil harga aset, tetapi tidak menghapus seluruh risiko. Risiko volatilitas, perubahan besar harga, ketidaklikuidan, dan kesalahan model dapat tetap ada, sehingga manajemen risiko memerlukan pandangan yang lebih luas.</p>
<h4>Tujuan</h4>
<p>Mengenali peran delta sebagai satu ukuran risiko dan memahami mengapa pengendalian risiko opsi tidak dapat mengandalkan delta saja.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta berubah ketika harga aset, waktu, atau volatilitas berubah, sehingga lindung nilai perlu dipantau dan mungkin disesuaikan.</li>
<li>Gamma mengukur perubahan delta terhadap harga aset; paparan gamma berkaitan dengan perubahan efektivitas lindung nilai ketika harga bergerak.</li>
<li>Vega menggambarkan sensitivitas harga opsi terhadap volatilitas, sedangkan theta mengukur perubahan nilai terhadap berjalannya waktu dalam kerangka tertentu.</li>
<li>Risiko pelaksanaan, likuiditas, dan parameter model perlu dipertimbangkan bersama risiko sensitivitas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Delta adalah sensitivitas lokal harga opsi terhadap harga aset acuan. Gamma adalah sensitivitas delta terhadap harga aset. Vega adalah sensitivitas harga opsi terhadap perubahan volatilitas, dan theta adalah sensitivitas terhadap berjalannya waktu dengan konvensi tanda yang bergantung pada definisi yang digunakan. Sensitivitas ini membantu merangkum risiko, tetapi bukan ukuran lengkap dari seluruh kemungkinan kerugian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk portofolio dengan nilai \(V\), delta portofolio dapat dipahami sebagai \(\Delta_V=\partial V/\partial S\). Secara lokal, perubahan kecil nilai portofolio dapat diperkirakan dengan \(\Delta V\approx\Delta_V\Delta S\), jika perubahan faktor lain dan kelengkungan diabaikan. Perkiraan ini tidak andal untuk perubahan besar atau keadaan ketika asumsi lokal tidak memadai.</p>
<p>Prosedur pengantar: identifikasi paparan delta, tandai risiko lain yang tidak dicakup, tetapkan frekuensi pemantauan, dan tinjau kembali asumsi serta kemampuan eksekusi lindung nilai.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Portofolio mempunyai delta \(+40\) unit terhadap aset acuan. Jika harga aset naik 0,50 unit dan faktor lain diabaikan, pendekatan lokal memperkirakan perubahan nilai sekitar \(40\times0{,}50=20\) unit. <strong>Jawaban:</strong> Perkiraan lokalnya adalah kenaikan sekitar 20 unit, tetapi hasil aktual dapat berbeda karena delta berubah dan faktor risiko lain berpengaruh. <strong>Latihan inti:</strong> Jika delta portofolio \(-25\) dan harga aset naik 0,40 unit, hitung perubahan nilai lokal serta sebutkan dua risiko yang tidak tercakup oleh perhitungan itu.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas sistem pengukuran risiko lengkap, stress testing kuantitatif, pengelolaan agunan, atau metode numerik. Pembahasan lanjutan diperlukan untuk menerapkan kerangka manajemen risiko pada portofolio nyata.</p>
<h4>Keterkaitan</h4>
<p>Hull membahas delta, sensitivitas opsi, dan lindung nilai dalam konteks pasar derivatif [S1]. McDonald memberi dasar konseptual mengenai karakteristik kontrak derivatif dan ukuran risiko harga [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap posisi delta-netral bebas risiko.</li>
<li>Menganggap pendekatan lokal tetap akurat untuk perubahan harga besar.</li>
<li>Mengabaikan biaya, frekuensi penyesuaian, atau risiko model saat menilai efektivitas lindung nilai.</li>
</ul>
</details>

<details>
<summary><h3>F. Catatan batas cakupan: kapan beralih ke referensi lanjutan</h3></summary>
<p><strong>Brief:</strong> Bab ini sengaja berfokus pada rumus Black-Scholes sebagai hasil pakai, pemahaman kualitatif delta hedging, dan bahan input volatilitas. Pembaca perlu beralih ke rujukan lanjutan apabila ingin mempelajari dasar matematis model, metode alternatif, atau pelaksanaan pengukuran risiko yang lebih mendalam.</p>
<h4>Tujuan</h4>
<p>Menegaskan batas materi buku dan membantu pembaca memilih arah belajar berikutnya tanpa mencampurkan materi pengantar dengan topik yang telah ditempatkan di buku atau jenjang lain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kalkulus stokastik dan penurunan persamaan diferensial parsial opsi termasuk jenjang lanjut.</li>
<li>Model binomial merupakan materi Buku 29.</li>
<li>Strategi opsi dan paritas merupakan materi Buku 27 dan Buku 28.</li>
<li>Metode numerik simulasi berada pada jenjang lanjut di luar cakupan repo ini.</li>
<li>Pembahasan bab ini tidak menggantikan dokumentasi kontrak, data pasar, atau penilaian profesional untuk keputusan keuangan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Istilah “hasil pakai” dalam buku ini berarti rumus diperkenalkan sebagai alat hitung dengan parameter dan asumsi yang dinyatakan, tanpa menurunkan rumus dari kalkulus stokastik. “Batas cakupan” berarti topik yang sengaja dialihkan ke rujukan atau jenjang lain, bukan topik yang tidak penting.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rumus Black-Scholes hanya setelah memeriksa jenis opsi, harga aset, strike, waktu hingga jatuh tempo, suku bunga, dividen bila relevan, serta sumber dan satuan volatilitas. Jika pertanyaan membutuhkan penurunan model, pemodelan volatilitas yang berubah, analisis strategi dan paritas, atau simulasi, identifikasi kebutuhan tersebut lalu lanjutkan ke materi yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Opsi dengan jatuh tempo 6 bulan memiliki \(T=0{,}5\) tahun apabila konvensi waktu tahunan digunakan. <strong>Jawaban:</strong> Nilai \(T\) tersebut merupakan masukan waktu dalam tahun untuk rumus, dengan asumsi konvensi hari dan kalender yang konsisten. <strong>Latihan inti:</strong> Susun daftar masukan yang perlu diperiksa sebelum menggunakan Black-Scholes untuk opsi beli Eropa, lalu tandai pertanyaan mana yang memerlukan materi lanjutan.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak memuat kalkulus stokastik, penurunan persamaan diferensial parsial, model binomial, strategi beserta paritas, atau metode numerik simulasi. Model binomial dialihkan ke Buku 29; strategi dan paritas dialihkan ke Buku 27 dan Buku 28; penurunan matematis dan simulasi menjadi materi jenjang lanjut di luar cakupan repo ini.</p>
<h4>Keterkaitan</h4>
<p>Hull [S1] dan McDonald [S2] merupakan rujukan utama untuk pembahasan opsi dan model Black-Scholes. Broverman [S3] dan Kellison [S4] dapat membantu pembaca memperkuat landasan matematika keuangan dan teori suku bunga yang mendukung pemahaman parameter model.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap rumus pengantar berlaku tanpa memeriksa jenis opsi dan asumsi yang menyertainya.</li>
<li>Mencampurkan materi yang dialihkan ke Buku 27, Buku 28, atau Buku 29 ke dalam cakupan bab ini.</li>
<li>Menganggap hasil model sebagai harga transaksi atau rekomendasi keputusan tanpa mempertimbangkan kondisi pasar dan tujuan pengguna.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 17: Integrasi harga teoritis dan delta dalam keputusan kontrak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan premi opsi, delta, dan estimasi perubahan nilai jangka pendek untuk membantu membaca kontrak secara terstruktur. Contoh bersifat edukatif, bukan rekomendasi transaksi.</p>

<details>
<summary><h3>A. Membaca kuotasi premi dan delta secara bersamaan pada rantai opsi</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperlihatkan cara membaca premi dan delta sebagai dua informasi yang saling melengkapi saat membandingkan kontrak opsi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi premi per saham, harga kesepakatan, tanggal jatuh tempo, dan delta pada satu baris rantai opsi, lalu menjelaskan arti praktisnya secara terpisah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Premi adalah harga opsi yang dikutip, umumnya per saham untuk opsi saham standar di Amerika Serikat. Spesifikasi kontrak dan pengali harus diperiksa karena dapat berbeda.</li>
<li>Delta mengukur perkiraan perubahan nilai opsi untuk perubahan kecil pada harga aset acuan, dengan faktor lain dianggap tetap.</li>
<li>Harga kesepakatan dan jatuh tempo membantu membedakan kontrak yang memiliki premi atau delta berbeda.</li>
<li>Kuotasi yang tampak murah tidak otomatis lebih sesuai: delta, sisa waktu, volatilitas tersirat, dan spesifikasi kontrak juga relevan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(S\) adalah harga saham; \(K\) adalah harga kesepakatan; \(T\) adalah waktu hingga jatuh tempo dalam tahun; \(C\) adalah premi call per saham; \(P\) adalah premi put per saham; dan \(\Delta\) adalah delta opsi. Untuk call, delta biasanya positif; untuk put, delta biasanya negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Catat simbol aset, tanggal kuotasi, \(S\), \(K\), tanggal jatuh tempo, premi bid dan ask, serta delta.</li>
<li>Pastikan apakah premi dikutip per saham atau per kontrak. Untuk kontrak dengan pengali 100, premi kontrak sebelum biaya adalah premi per saham dikalikan 100.</li>
<li>Baca delta sebagai perkiraan lokal perubahan premi per saham untuk perubahan satu unit harga saham, bukan sebagai jaminan atau ramalan arah.</li>
<li>Bandingkan kontrak hanya setelah tanggal kuotasi, spesifikasi kontrak, dan satuan nilainya dipastikan sebanding.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebuah call dikutip pada premi \(4{,}20\) per saham dengan delta \(0{,}60\). Jika pengali kontraknya 100, premi indikatif per kontrak sebelum biaya adalah \(4{,}20 \times 100 = 420\). <strong>Jawaban:</strong> Kuotasi menunjukkan premi \(420\) per kontrak dan sensitivitas lokal sekitar \(0{,}60\) per saham untuk perubahan satu unit harga saham, dengan faktor lain tetap. <strong>Latihan inti:</strong> Catat premi, delta, pengali, dan tanggal jatuh tempo dari dua baris rantai opsi, lalu jelaskan mengapa keduanya tidak dapat dibandingkan hanya dari besar premi.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada pembacaan kuotasi. Penurunan rumus Black-Scholes, strategi opsi, paritas put-call, dan mekanisme pasar yang lebih rinci dibahas di luar subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Notasi dan interpretasi kontrak opsi sejalan dengan pengantar pasar derivatif pada Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap premi per saham sama dengan premi per kontrak.</li>
<li>Menganggap delta sebagai probabilitas pasti opsi berakhir untung.</li>
<li>Membandingkan delta tanpa memperhatikan apakah kontrak berupa call atau put.</li>
<li>Mengabaikan bid-ask spread, tanggal kuotasi, atau spesifikasi kontrak.</li>
</ul>
</details>

<details>
<summary><h3>B. Menaksir rasio eksposur saham setara (share equivalent exposure)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menggunakan delta dan pengali kontrak untuk menaksir eksposur saham setara secara lokal, tanpa menyamakan eksposur tersebut dengan kepemilikan saham.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung estimasi eksposur saham setara dari jumlah kontrak, delta, dan pengali kontrak serta memahami keterbatasan estimasi itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta per kontrak adalah delta per saham dikalikan pengali kontrak.</li>
<li>Eksposur gabungan bergantung pada jumlah kontrak dan arah posisi, yakni long atau short.</li>
<li>Hasilnya adalah pendekatan sensitivitas harga lokal, bukan jumlah saham yang dimiliki atau ukuran risiko menyeluruh.</li>
<li>Delta dapat berubah ketika harga saham, sisa waktu, atau volatilitas berubah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(n\) adalah jumlah kontrak bertanda, positif untuk posisi long dan negatif untuk posisi short; \(m\) adalah pengali kontrak; \(\Delta\) adalah delta per saham; dan \(E\) adalah eksposur saham setara bertanda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rumus \(E = n \times m \times \Delta\). Untuk portofolio dengan beberapa kontrak, jumlahkan kontribusi setiap posisi: \(E_{\text{total}} = \sum_i n_i m_i \Delta_i\).</p>
<ol>
<li>Pastikan jumlah kontrak dan arah posisi.</li>
<li>Pastikan pengali kontrak dari spesifikasi yang berlaku.</li>
<li>Kalikan jumlah kontrak, pengali, dan delta untuk setiap posisi.</li>
<li>Jumlahkan hasil bertanda untuk memperoleh estimasi eksposur bersih.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor memegang dua kontrak call long dengan delta \(0{,}60\) per saham dan pengali 100. Maka \(E = 2 \times 100 \times 0{,}60 = 120\) saham setara. <strong>Jawaban:</strong> Posisi tersebut memiliki sensitivitas harga lokal yang kira-kira sebanding dengan 120 saham untuk perubahan kecil pada harga saham, dengan faktor lain tetap. <strong>Latihan inti:</strong> Hitung eksposur bertanda dari satu kontrak call long ber-delta \(0{,}45\) dan satu kontrak put long ber-delta \(-0{,}35\), masing-masing dengan pengali 100.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini hanya menaksir sensitivitas delta. Pengukuran risiko yang memperhitungkan perubahan delta, volatilitas, likuiditas, dan skenario ekstrem memerlukan analisis lebih lanjut.</p>
<h4>Keterkaitan</h4>
<p>Penggunaan sensitivitas opsi dan pengali kontrak sebagai alat interpretasi risiko pengantar dapat dirujuk pada Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menghilangkan tanda negatif delta put saat menghitung posisi.</li>
<li>Menganggap 120 saham setara berarti opsi identik dengan memegang 120 saham.</li>
<li>Mengabaikan pengali kontrak atau menganggap pengali selalu sama.</li>
<li>Menganggap eksposur delta tetap sepanjang umur opsi.</li>
</ul>
</details>

<details>
<summary><h3>C. Menghitung skenario untung-rugi jangka pendek berbasis delta dan theta</h3></summary>
<p><strong>Brief:</strong> Subbab ini menunjukkan pendekatan orde pertama untuk mengilustrasikan perubahan nilai opsi dalam skenario singkat menggunakan delta dan theta.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung estimasi perubahan nilai opsi untuk perubahan kecil harga saham dan berlalunya waktu, serta menyebutkan komponen penting yang diabaikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta menghubungkan perubahan kecil harga saham dengan perubahan nilai opsi.</li>
<li>Theta menggambarkan sensitivitas nilai opsi terhadap berlalunya waktu berdasarkan konvensi tanda dan satuan yang digunakan.</li>
<li>Estimasi delta-theta bersifat pendekatan, bukan perhitungan untung-rugi pasti.</li>
<li>Perubahan volatilitas, gamma, biaya transaksi, dan perubahan parameter lain dapat menyebabkan hasil aktual berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(\Delta V\) adalah perkiraan perubahan nilai opsi per saham; \(\Delta\) adalah delta; \(\Delta S\) adalah perubahan harga saham; \(\Theta_{\text{hari}}\) adalah theta per hari; dan \(d\) adalah jumlah hari yang digunakan sesuai konvensi sumber theta.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan sederhana, gunakan \(\Delta V \approx \Delta \times \Delta S + \Theta_{\text{hari}} \times d\). Untuk posisi \(n\) kontrak dengan pengali \(m\), perkiraan perubahan nilai posisi adalah \(n \times m \times \Delta V\).</p>
<ol>
<li>Catat delta dan theta beserta satuannya pada saat awal skenario.</li>
<li>Tentukan perubahan harga saham dan jumlah hari dalam skenario.</li>
<li>Hitung kontribusi delta dan theta secara terpisah, lalu jumlahkan.</li>
<li>Kalikan perubahan per saham dengan jumlah kontrak bertanda dan pengalinya.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dua call long memiliki delta awal \(0{,}60\), theta \(-0{,}04\) per saham per hari, dan pengali 100. Dalam tiga hari, harga saham naik \(1{,}50\). Estimasi perubahan per saham adalah \(0{,}60 \times 1{,}50 + (-0{,}04 \times 3) = 0{,}78\). Perubahan nilai posisi diperkirakan \(2 \times 100 \times 0{,}78 = 156\), sebelum biaya. <strong>Jawaban:</strong> Estimasi kenaikan nilai posisi adalah 156 dalam satuan mata uang kuotasi, dengan asumsi pendekatan dan satuan theta tersebut berlaku. <strong>Latihan inti:</strong> Ulangi perhitungan jika harga saham turun \(0{,}50\) dalam dua hari dengan delta dan theta yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Ini adalah pendekatan lokal yang mengabaikan gamma dan perubahan volatilitas tersirat. Pembahasan kalkulus stokastik, penurunan PDE, serta metode numerik dan simulasi termasuk jenjang lanjut di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Delta dan theta sebagai ukuran sensitivitas opsi dibahas dalam referensi derivatif pengantar, termasuk Hull [S1] dan McDonald [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menggunakan theta tahunan seolah-olah theta harian tanpa konversi satuan.</li>
<li>Menganggap theta selalu negatif untuk setiap posisi dan setiap konvensi penyajian.</li>
<li>Menganggap estimasi delta-theta sebagai hasil transaksi aktual.</li>
<li>Mengabaikan pengali kontrak, jumlah posisi, dan biaya transaksi.</li>
</ul>
</details>

<details>
<summary><h3>D. Menjaga disiplin ukuran posisi saat volatilitas tersirat berubah</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan mengapa perubahan volatilitas tersirat dapat mengubah harga dan sensitivitas opsi, sehingga ukuran posisi sebaiknya ditinjau kembali secara disiplin.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun pemeriksaan dasar sebelum mempertahankan atau mengubah ukuran posisi ketika volatilitas tersirat berubah, tanpa mengandalkan satu ukuran risiko saja.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Volatilitas tersirat adalah input yang tercermin dalam harga opsi menurut model dan konvensi tertentu, bukan jaminan volatilitas masa depan.</li>
<li>Perubahan volatilitas tersirat dapat memengaruhi premi dan delta, dengan besarnya pengaruh yang bergantung pada kontrak dan kondisi pasar.</li>
<li>Ukuran posisi perlu ditinjau bersama eksposur delta, premi berisiko, likuiditas, dan kemampuan menanggung kerugian.</li>
<li>Harga teoritis model merupakan titik acuan berbasis asumsi, bukan kuotasi yang menjamin transaksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(\sigma_{\text{imp}}\) adalah volatilitas tersirat; \(V_{\text{model}}\) adalah nilai hasil model; dan \(\nu\) adalah sensitivitas nilai opsi terhadap volatilitas, yang sering disebut vega. Nilai dan satuan sensitivitas harus dibaca sesuai sumber kuotasi.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Catat volatilitas tersirat, premi, delta, tanggal pengamatan, serta sumber kuotasi.</li>
<li>Bandingkan perubahan volatilitas tersirat dan perubahan premi pada kontrak yang sama, tanpa menyimpulkan bahwa satu perubahan menjadi penyebab tunggal perubahan lainnya.</li>
<li>Hitung ulang eksposur delta menggunakan kuotasi terkini apabila data tersedia.</li>
<li>Tetapkan batas posisi dan kerugian yang dapat ditanggung sebelum menambah, mengurangi, atau mempertahankan kontrak.</li>
</ol>
<p>Untuk perubahan kecil, hubungan lokal dapat ditulis secara konseptual sebagai \(\Delta V \approx \Delta \Delta S + \nu \Delta \sigma\), dengan asumsi faktor lain tetap. Ini bukan model lengkap untuk semua perubahan pasar.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebuah opsi memiliki delta \(0{,}50\) dan vega \(0{,}12\) per saham untuk perubahan volatilitas tersirat sebesar satu poin persentase, menurut konvensi kuotasi yang digunakan. Jika volatilitas tersirat naik dua poin persentase dan harga saham tetap, pendekatan vega memberi perubahan \(0{,}12 \times 2 = 0{,}24\) per saham. <strong>Jawaban:</strong> Estimasi kontribusi perubahan volatilitas adalah kenaikan \(0{,}24\) per saham, dengan faktor lain tetap; hasil aktual dapat berbeda. <strong>Latihan inti:</strong> Tuliskan tiga hal yang perlu diverifikasi sebelum menggunakan angka vega dari platform kuotasi untuk meninjau ukuran posisi.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak merumuskan strategi perdagangan atau aturan ukuran posisi universal. Pembahasan strategi dan paritas berada pada Buku 27 dan Buku 28, sedangkan metode numerik simulasi termasuk jenjang lanjut di luar cakupan ini.</p>
<h4>Keterkaitan</h4>
<p>Peran volatilitas dan sensitivitas harga opsi dapat ditinjau melalui Hull [S1] dan McDonald [S2]. Untuk konteks nilai waktu dan tingkat bunga, lihat juga Kellison [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap volatilitas tersirat sebagai ramalan pasti atas volatilitas yang akan terjadi.</li>
<li>Membandingkan vega tanpa memeriksa satuan perubahan volatilitas.</li>
<li>Mengubah ukuran posisi hanya karena satu input model berubah.</li>
<li>Mengabaikan spread, likuiditas, dan risiko kerugian yang mungkin terjadi.</li>
</ul>
</details>

<details>
<summary><h3>E. Menyusun lembar ringkasan kontrak opsi satu halaman</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum informasi kontrak, harga teoritis, delta, dan pemeriksaan risiko dalam format satu halaman agar asumsi dan sumber data mudah ditinjau.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang lembar ringkasan kontrak yang mencatat input, hasil, satuan, dan batas interpretasi secara ringkas serta dapat diperiksa ulang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identitas kontrak: aset acuan, jenis opsi, harga kesepakatan, jatuh tempo, dan pengali.</li>
<li>Data pasar: waktu pengamatan, harga saham, bid-ask, premi, dan sumber kuotasi.</li>
<li>Input model: suku bunga, waktu tersisa, volatilitas yang digunakan, dan asumsi relevan lainnya.</li>
<li>Hasil dan sensitivitas: harga teoritis, delta, theta, eksposur saham setara, dan skenario delta-theta.</li>
<li>Catatan keterbatasan: data yang belum diverifikasi, biaya yang belum dimasukkan, serta asumsi yang tidak menggambarkan hasil pasti.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(C_{\text{BS}}\) dan \(P_{\text{BS}}\) adalah nilai teoritis call dan put dari model Black-Scholes dalam kerangka asumsi model. \(S\), \(K\), \(T\), \(r\), dan \(\sigma\) masing-masing menyatakan harga saham, harga kesepakatan, waktu hingga jatuh tempo, tingkat bunga, dan volatilitas yang digunakan.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Isi identitas kontrak dan waktu pengamatan terlebih dahulu.</li>
<li>Catat input model berikut sumber dan satuannya, termasuk konvensi waktu dan tingkat bunga.</li>
<li>Catat premi pasar dan nilai teoritis secara terpisah. Tandai bahwa nilai teoritis bergantung pada input serta asumsi model.</li>
<li>Catat delta, theta, dan eksposur saham setara dengan rumus serta arah posisi.</li>
<li>Tambahkan satu skenario delta-theta, biaya yang belum diperhitungkan, dan tanggal peninjauan berikutnya.</li>
</ol>
<p>Untuk call tanpa dividen dalam bentuk standar, salah satu rumus Black-Scholes adalah \(C_{\text{BS}} = S N(d_1) - K e^{-rT}N(d_2)\), dengan \(d_1 = [\ln(S/K) + (r + \sigma^2/2)T]/(\sigma\sqrt{T})\) dan \(d_2 = d_1 - \sigma\sqrt{T}\). Rumus ini merupakan hasil pakai dalam kondisi asumsi model yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk dua kontrak dengan pengali 100 dan delta \(0{,}60\), eksposur saham setaranya adalah \(2 \times 100 \times 0{,}60 = 120\) saham. Angka ini merupakan hasil aritmetika dari input yang diberikan, bukan ramalan kinerja. <strong>Jawaban:</strong> Lembar ringkasan mencatat eksposur sebesar 120 saham setara, beserta tanggal dan sumber delta agar angka tersebut dapat ditinjau ulang. <strong>Latihan inti:</strong> Buat templat satu halaman dengan kolom identitas kontrak, input, premi pasar, nilai teoritis, sensitivitas, skenario, dan keterbatasan.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini menggunakan rumus Black-Scholes sebagai hasil pakai dan tidak menurunkan PDE atau membahas kalkulus stokastik. Model binomial dibahas di Buku 29, strategi dan paritas di Buku 27 dan Buku 28, sedangkan metode numerik simulasi berada pada jenjang lanjut di luar cakupan ini.</p>
<h4>Keterkaitan</h4>
<p>Rumus, input, dan sensitivitas opsi dapat ditelaah lebih lanjut melalui Hull [S1], McDonald [S2], dan Broverman [S3]. Pembahasan tingkat bunga dan faktor waktu juga berkaitan dengan Kellison [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Tidak mencatat tanggal dan waktu pengambilan data.</li>
<li>Mencampur premi pasar dan nilai teoritis dalam satu kolom tanpa label.</li>
<li>Menghilangkan satuan input atau konvensi tahunan dan harian.</li>
<li>Menyajikan hasil model tanpa mencantumkan asumsi dan keterbatasannya.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus laporan lindung nilai opsi satu kuartal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelaah laporan ilustratif lindung nilai mingguan untuk posisi opsi beli selama satu kuartal. Angka digunakan untuk menjelaskan cara membaca profil posisi, mencatat penyesuaian delta, dan mengevaluasi keterbatasan hasil lindung nilai.</p>

<details>
<summary><h3>A. Membedah profil posisi awal dan mandat lindung nilai</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan posisi awal, asumsi penilaian, dan sasaran lindung nilai sebelum menilai hasil laporan. Pembaca harus dapat membedakan nilai opsi dari kebutuhan saham untuk lindung nilai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kasus menggunakan posisi short atas 100 opsi beli Eropa, masing-masing mewakili satu saham, dengan harga saham awal 100 dan harga pelaksanaan 100.</li>
<li>Jatuh tempo berada tiga bulan setelah tanggal penilaian. Tingkat bunga bebas risiko tahunan kontinu diasumsikan 4%, dividen nol, dan volatilitas tahunan 20%.</li>
<li>Mandatnya adalah mengurangi paparan perubahan harga saham melalui penyesuaian posisi saham setiap minggu, bukan menjamin laba atau menghapus seluruh risiko.</li>
<li>Konvensi tanda harus dinyatakan: delta opsi beli bernilai positif; posisi short opsi memiliki delta negatif; saham yang dibeli sebagai lindung nilai memiliki delta positif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(S_0\) adalah harga saham awal, \(K\) harga pelaksanaan, \(T\) waktu hingga jatuh tempo dalam tahun, \(r\) tingkat bunga kontinu, \(q\) tingkat dividen kontinu, dan \(\sigma\) volatilitas tahunan. \(N(x)\) adalah fungsi distribusi kumulatif normal baku. Delta menyatakan perubahan teoretis nilai opsi untuk perubahan kecil harga saham, dengan faktor lain tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk opsi beli Eropa tanpa dividen dalam model Black-Scholes:</p>
<p>\(d_1=\frac{\ln(S_0/K)+(r+\sigma^2/2)T}{\sigma\sqrt{T}}\), \(d_2=d_1-\sigma\sqrt{T}\)</p>
<p>\(C=S_0N(d_1)-Ke^{-rT}N(d_2)\), dan delta opsi beli adalah \(\Delta_C=N(d_1)\). Untuk posisi short sebanyak \(n\) opsi, delta posisi opsi adalah \(-n\Delta_C\). Jumlah saham sasaran untuk lindung nilai delta-netral adalah \(n\Delta_C\), dengan asumsi setiap opsi mewakili satu saham.</p>
<p>Langkah awal: pastikan spesifikasi kontrak, hitung nilai dan delta per opsi, kalikan delta dengan jumlah kontrak, lalu catat posisi saham awal dan aturan penyesuaian.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan \(S_0=K=100\), \(T=0.25\), \(r=0.04\), \(q=0\), dan \(\sigma=0.20\), diperoleh \(d_1=0.15\), \(d_2=−0.05\), serta \(N(d_1)\) sekitar 0.5596. Harga opsi sekitar \(100(0.5596)-100e^{-0.01}(0.4801)=8.83\). <strong>Jawaban:</strong> Delta posisi short 100 opsi sekitar −55.96; pembelian sekitar 55.96 saham membuat delta awal mendekati nol. Nilai dan jumlah saham dibulatkan untuk pelaporan. <strong>Latihan inti:</strong> Hitung kembali delta-netral jika jumlah opsi short menjadi 80, dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Kasus ini menggunakan rumus Black-Scholes sebagai alat hitung yang sudah diberikan. Penurunan persamaan diferensial parsial, kalkulus stokastik, serta pembahasan kontrak dengan spesifikasi yang lebih rumit tidak termasuk dalam bab ini.</p>
<h4>Keterkaitan</h4>
<p>Uraian rumus, asumsi, serta penggunaan delta merujuk pada pengantar opsi dan model Black-Scholes dalam [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengabaikan tanda negatif pada posisi short opsi.</li>
<li>Menganggap delta-netral berarti posisi bebas risiko untuk seluruh periode.</li>
<li>Mencampur waktu dalam bulan dengan waktu tahunan ketika memasukkan \(T\) ke rumus.</li>
<li>Tidak memeriksa jumlah saham yang diwakili setiap kontrak.</li>
</ul>
</details>

<details>
<summary><h3>B. Melacak riwayat penyesuaian delta mingguan pada lembar kerja</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun jejak audit sederhana yang menunjukkan bagaimana perubahan harga saham dan sisa waktu hingga jatuh tempo memengaruhi delta sasaran serta jumlah saham lindung nilai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kolom minimum lembar kerja mencakup tanggal, harga saham, waktu tersisa, volatilitas yang digunakan, delta per opsi, jumlah saham sasaran, transaksi saham, dan saldo kas.</li>
<li>Transaksi saham mingguan adalah selisih antara jumlah saham sasaran baru dan jumlah saham yang sudah dimiliki.</li>
<li>Kontrak opsi tetap berjumlah 100 dalam contoh; perubahan delta berasal dari perubahan kondisi pasar dan waktu tersisa.</li>
<li>Catat apakah harga, volatilitas, dan delta merupakan nilai penutupan, nilai intrahari, atau nilai dari sumber lain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(h_t\) adalah jumlah saham lindung nilai setelah penyesuaian pada minggu \(t\). \(n\) adalah jumlah opsi short, dan \(\Delta_t\) adalah delta opsi beli per unit pada waktu tersebut. Untuk lindung nilai delta-netral, sasaran saham adalah \(h_t=n\Delta_t\). Transaksi minggu itu adalah \(h_t-h_{t-1}\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada setiap tanggal pengamatan, hitung ulang \(T_t\), lalu gunakan harga saham dan asumsi volatilitas yang tercatat untuk memperoleh \(\Delta_t\). Hitung \(h_t=n\Delta_t\), bandingkan dengan saldo saham sebelumnya, dan catat pembelian atau penjualan. Untuk laporan yang lebih lengkap, rekam pula kas yang timbul dari transaksi saham dan bunga atas saldo kas sesuai konvensi yang dipilih.</p>
<p>Salah satu lintasan ilustratif menggunakan harga saham 102, 98, 101, dan 105 pada empat pemeriksaan mingguan. Dengan volatilitas tetap 20% dan parameter kasus sebelumnya, delta yang dibulatkan masing-masing sekitar 0.637, 0.467, 0.597, dan 0.761.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada pemeriksaan pertama, delta sekitar 0.637 untuk 100 opsi short mengarah pada sasaran sekitar 63.7 saham. Dari posisi awal 55.96 saham, penyesuaiannya sekitar membeli 7.7 saham. Pada pemeriksaan kedua, sasaran sekitar 46.7 saham, sehingga dari 63.7 saham sebelumnya perlu menjual sekitar 17.0 saham. <strong>Jawaban:</strong> Perubahan jumlah saham mengikuti perubahan delta, bukan perubahan jumlah kontrak. <strong>Latihan inti:</strong> Gunakan delta sekitar 0.597 pada pemeriksaan ketiga untuk menghitung sasaran saham serta transaksi dari sasaran pemeriksaan kedua.</p>
<h4>Batas Cakupan</h4>
<p>Angka delta mingguan merupakan nilai ilustratif yang dibulatkan, bukan kutipan pasar atau rekonstruksi perdagangan aktual. Penghitungan arus kas lengkap, bunga kas harian, biaya transaksi terperinci, dan simulasi jalur harga bukan fokus bab ini.</p>
<h4>Keterkaitan</h4>
<p>Penggunaan delta untuk memahami sensitivitas dan penyesuaian posisi dibahas dalam materi opsi pada [S1] dan [S2]. Dasar pengukuran waktu dan tingkat bunga juga berkaitan dengan [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengubah sasaran saham tanpa mengurangkan posisi saham yang sudah ada.</li>
<li>Menggunakan delta posisi short sebagai sasaran saham tanpa membalik tanda.</li>
<li>Menggunakan sisa waktu yang tidak sesuai dengan tanggal pengamatan.</li>
<li>Membulatkan setiap angka terlalu dini sehingga selisih transaksi akhir menjadi tidak konsisten.</li>
</ul>
</details>

<details>
<summary><h3>C. Mengevaluasi selisih hasil hedged akibat gamma dan pergeseran volatilitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa lindung nilai yang dimulai dalam keadaan delta-netral masih dapat menghasilkan selisih antara hasil aktual dan hasil yang diharapkan. Fokusnya adalah intuisi gamma, volatilitas, dan frekuensi penyesuaian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Delta berubah ketika harga saham berubah; gamma menggambarkan perubahan delta terhadap perubahan harga saham.</li>
<li>Penyesuaian hanya dilakukan mingguan, sehingga posisi dapat tidak netral di antara tanggal pengamatan.</li>
<li>Perubahan volatilitas memengaruhi nilai opsi dan, umumnya, delta opsi; volatilitas aktual yang berbeda dari asumsi dapat mengubah kebutuhan saham.</li>
<li>Biaya transaksi, selisih harga beli-jual, pembulatan, dan kesalahan waktu pencatatan juga dapat menyumbang selisih hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gamma adalah sensitivitas delta terhadap harga saham, yaitu perubahan delta untuk perubahan kecil \(S\), dengan faktor lain tetap. Vega adalah sensitivitas nilai opsi terhadap perubahan volatilitas. Istilah “hasil hedged” di sini berarti hasil posisi opsi bersama saham lindung nilai dan arus kas terkait, bukan jaminan hasil tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk perubahan kecil selama interval pendek, perubahan nilai opsi dapat dipahami secara kualitatif melalui pendekatan \(dC \approx \Delta\,dS+\frac{1}{2}\Gamma(dS)^2+\text{Vega}\,d\sigma\), dengan pengaruh waktu dan faktor lain belum ditampilkan. Rumus ini menjelaskan sensitivitas, bukan prosedur simulasi atau ramalan hasil.</p>
<p>Evaluasi laporan dengan membandingkan delta sasaran terhadap delta aktual antarpenyesuaian, memeriksa perubahan volatilitas yang dipakai, lalu memisahkan selisih yang dapat dijelaskan dari harga saham, volatilitas, waktu, biaya, dan pencatatan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebagai ilustrasi sensitivitas lokal, jika gamma suatu opsi adalah 0.020 per satuan harga dan harga saham naik 2, pendekatan perubahan delta adalah \(0.020\times2=0.040\). Untuk 100 opsi, perubahan delta agregat sekitar 4 saham dalam nilai absolut, sebelum memperhitungkan perubahan lain. <strong>Jawaban:</strong> Penyesuaian mingguan yang tidak dilakukan tepat saat harga bergerak dapat meninggalkan paparan sementara; angka ini hanya pendekatan lokal, bukan hasil akhir laporan. <strong>Latihan inti:</strong> Jelaskan bagaimana kesimpulan berubah jika volatilitas tersirat naik, sementara harga saham dan waktu dianggap tetap.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menurunkan rumus gamma atau vega, tidak menguraikan kalkulus stokastik, dan tidak melakukan simulasi numerik jalur harga. Analisisnya bersifat kualitatif dan menggunakan sensitivitas sebagai alat penjelas.</p>
<h4>Keterkaitan</h4>
<p>Penjelasan sensitivitas opsi serta risiko yang tersisa dalam lindung nilai dinamis dapat ditelusuri pada [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap delta-netral pada awal minggu tetap delta-netral setelah harga bergerak.</li>
<li>Mengaitkan seluruh selisih hasil hanya dengan gamma tanpa memeriksa volatilitas, waktu, biaya, dan data.</li>
<li>Menganggap perubahan delta kecil sebagai ukuran langsung laba atau rugi.</li>
<li>Menyamakan volatilitas tersirat yang digunakan untuk penilaian dengan volatilitas aktual yang terjadi.</li>
</ul>
</details>

<details>
<summary><h3>D. Memeriksa kewajaran asumsi suku bunga, dividen, dan waktu yang dipakai</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa apakah input model dan konvensi waktu dalam laporan konsisten dengan kontrak serta tanggal penilaian. Input yang tidak konsisten dapat mengubah nilai opsi dan delta.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tingkat bunga harus memiliki basis waktu dan konvensi pemajemukan yang jelas serta sesuai dengan jangka waktu opsi.</li>
<li>Asumsi dividen nol harus dinilai terhadap jadwal dividen yang relevan selama umur opsi.</li>
<li>Waktu hingga jatuh tempo perlu dihitung dari tanggal penilaian ke tanggal kedaluwarsa berdasarkan konvensi hari yang dinyatakan.</li>
<li>Nilai input harus dicatat bersama sumber dan waktu pengambilannya agar perhitungan dapat diulang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>\(r\) adalah tingkat bunga kontinu yang dimasukkan ke rumus, \(q\) adalah tingkat dividen kontinu, dan \(T\) adalah waktu tersisa dalam tahun. Tingkat kontinu tidak boleh langsung dipertukarkan dengan tingkat tahunan efektif tanpa konversi yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk opsi beli dengan imbal hasil dividen kontinu, rumus Black-Scholes yang relevan adalah \(C=S_0e^{-qT}N(d_1)-Ke^{-rT}N(d_2)\), dengan \(d_1=\frac{\ln(S_0/K)+(r-q+\sigma^2/2)T}{\sigma\sqrt{T}}\) dan \(d_2=d_1-\sigma\sqrt{T}\). Delta terhadap harga saham adalah \(e^{-qT}N(d_1)\).</p>
<p>Prosedur pemeriksaan: cocokkan tanggal dan zona waktu, hitung sisa waktu dalam satuan tahun menurut konvensi yang dinyatakan, konfirmasi dasar tingkat bunga, periksa jadwal dividen, lalu hitung ulang nilai dan delta untuk melihat besarnya dampak input.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan \(r=0.04\) kontinu dan \(T=0.25\), faktor diskonto untuk harga pelaksanaan adalah \(e^{-0.04\times0.25}=e^{-0.01}\), sekitar 0.99005. <strong>Jawaban:</strong> Nilai kini harga pelaksanaan 100 sekitar 99.005. Jika laporan memakai 0.04 sebagai tingkat bulanan, inputnya tidak lagi mewakili asumsi 4% tahunan yang dinyatakan. <strong>Latihan inti:</strong> Sebutkan pemeriksaan data yang diperlukan sebelum mempertahankan asumsi \(q=0\) untuk satu kuartal.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini tidak membahas konstruksi kurva imbal hasil, penentuan tingkat pendanaan perusahaan, maupun pemodelan dividen diskret secara terperinci. Tujuannya adalah konsistensi input untuk contoh pengantar.</p>
<h4>Keterkaitan</h4>
<p>Konsep nilai waktu uang dan pemajemukan berkaitan dengan [S4], sedangkan penerapan tingkat bunga dan dividen pada opsi dibahas dalam [S1] dan [S2].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Memasukkan tingkat tahunan seolah-olah merupakan tingkat bulanan atau harian.</li>
<li>Menghitung waktu tersisa dalam hari tetapi memasukkannya langsung sebagai tahun.</li>
<li>Mengabaikan dividen yang tanggal relevannya jatuh sebelum opsi kedaluwarsa.</li>
<li>Mengubah konvensi waktu di tengah laporan tanpa menandai dampaknya.</li>
</ul>
</details>

<details>
<summary><h3>E. Menulis kesimpulan dan rekomendasi perbaikan kebijakan lindung nilai</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah hasil pemeriksaan laporan menjadi kesimpulan yang dapat diaudit dan rekomendasi kebijakan yang realistis. Rekomendasi harus menyebutkan sasaran, kendala, dan risiko yang tetap ada.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ringkas posisi awal, asumsi model, frekuensi penyesuaian, dan perubahan terbesar pada saham lindung nilai.</li>
<li>Jelaskan bahwa delta hedging mengurangi paparan arah harga saham secara lokal, tetapi tidak menghapus gamma, volatilitas, risiko kesenjangan harga, atau biaya.</li>
<li>Tetapkan aturan pencatatan: waktu pengamatan, sumber data, presisi angka, persetujuan perubahan parameter, dan rekonsiliasi transaksi.</li>
<li>Evaluasi frekuensi penyesuaian dengan mempertimbangkan biaya, kapasitas operasional, dan toleransi risiko; jangan menjanjikan bahwa penyesuaian lebih sering selalu lebih baik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kebijakan lindung nilai adalah seperangkat aturan yang menetapkan kapan delta dihitung, bagaimana sasaran saham ditentukan, kapan posisi disesuaikan, serta bagaimana hasil dan pengecualian dilaporkan. Rekonsiliasi membandingkan transaksi yang tercatat dengan saldo posisi dan arus kas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan aturan dasar \(h_t=n\Delta_t\) untuk sasaran saham pada tanggal penyesuaian. Laporan kemudian mencatat transaksi \(h_t-h_{t-1}\), asumsi input, dan alasan setiap penyimpangan dari sasaran. Kesimpulan sebaiknya memisahkan: hasil pengukuran, sumber ketidakpastian, dan tindakan perbaikan.</p>
<p>Rekomendasi kebijakan dapat meliputi penetapan jadwal penghitungan yang konsisten, ambang penyesuaian yang disetujui, batas toleransi paparan, serta pemeriksaan independen atas data dan tanda posisi. Ambang dan batas harus ditentukan oleh mandat organisasi, bukan disimpulkan dari satu contoh.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jika sasaran saham awal sekitar 55.96 dan posisi dibulatkan menjadi 56 saham, selisih awal hanya sekitar 0.04 saham berdasarkan delta model. <strong>Jawaban:</strong> Pembulatan tersebut kecil dalam contoh, tetapi laporan tetap perlu mencatat aturan pembulatan dan menilai apakah biaya transaksi membuat perdagangan pecahan atau penyesuaian sangat kecil tidak praktis. <strong>Latihan inti:</strong> Tulis dua rekomendasi yang memperbaiki keterlacakan laporan tanpa mengklaim bahwa risiko opsi telah dihapus.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan kebijakan investasi atau batas risiko untuk lembaga tertentu. Strategi opsi, paritas put-beli, dan kombinasi posisi dibahas dalam Buku 27 dan Buku 28; model binomial menjadi materi Buku 29. Metode simulasi numerik serta materi lanjutan berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Prinsip pengelolaan dan pelaporan risiko opsi dapat dikaitkan dengan [S1] dan [S2]. Dasar tingkat bunga untuk memahami arus kas dan nilai waktu juga relevan dengan [S3] dan [S4].</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menyimpulkan keberhasilan hanya dari posisi delta pada tanggal awal atau akhir.</li>
<li>Memberi rekomendasi menaikkan frekuensi penyesuaian tanpa mempertimbangkan biaya dan kendala operasional.</li>
<li>Menyajikan angka ilustratif sebagai hasil perdagangan aktual.</li>
<li>Mencampur rekomendasi kebijakan dengan kepastian tentang laba masa depan.</li>
</ul>
</details>
</details>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
  <li><strong>[S1]</strong> Hull, J. C. (2022). <em>Options, Futures, and Other Derivatives</em> (11th ed.). Pearson. ISBN 978-0-13-693997-9.</li>
  <li><strong>[S2]</strong> McDonald, R. L. (2013). <em>Derivatives Markets</em> (3rd ed.). Pearson. ISBN 978-0-321-54308-0.</li>
  <li><strong>[S3]</strong> Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (7th ed.). ACTEX Learning. ISBN 978-1-63588-221-6.</li>
  <li><strong>[S4]</strong> Kellison, S. G. (2009). <em>The Theory of Interest</em> (3rd ed.). McGraw-Hill/Irwin. ISBN 978-0-07-338244-9.</li>
</ul>
