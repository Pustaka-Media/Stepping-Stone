# SAMPEL ACAK 10 PERSEN FIELD BUKU 04 - RONDE 12

Dibangun oleh `buat_sampel_acak.py` (amar A-11 laporan audit enam lensa ronde 12).
Sampel ini untuk spot-check Q8 Auditor; isi field disalin apa adanya dari spec
produksi supaya yang diuji adalah teks yang sesungguhnya terpakai.

- Sumber populasi : `calc_b4.json`
- Populasi        : 850 field Brief TERISI pada 17 bab
- Benih           : 20261018 (ditetapkan dari tanggal, bukan dari jam)
- Jumlah terpilih : 85 field = round(850 x 10/100)
- Cara mengulang  : `python3 buat_sampel_acak.py 4 20261018`
- Catatan         : bab terisi 17, bab kosong 0, subbab terisi 85, subbab kosong 0

Sebaran sampel per bab: Bab 1 = 4, Bab 2 = 11, Bab 3 = 5, Bab 4 = 2, Bab 5 = 8, Bab 6 = 2, Bab 7 = 3, Bab 9 = 1, Bab 10 = 4, Bab 11 = 8, Bab 12 = 9, Bab 13 = 4, Bab 14 = 3, Bab 15 = 6, Bab 16 = 6, Bab 17 = 9

## B4/1A [Tujuan] - 183 karakter

Pembaca mampu menyusun hasil bagi beda hingga dari sebuah fungsi pada selang yang diberikan dan menafsirkan nilainya sebagai kemiringan garis sekan yang menghubungkan dua titik kurva.

## B4/1D [Kedalaman] - 200 karakter

Persamaan garis singgung disusun hanya bila kemiringannya sudah dihitung dari definisi; teknik garis singgung dan garis normal untuk kurva umum ditunda ke bab garis singgung dan garis normal buku ini.

## B4/1D [Tujuan] - 186 karakter

Pembaca mampu menafsirkan nilai turunan pada satu titik sebagai kemiringan garis singgung kurva dan sebagai laju perubahan sesaat, serta menyusun persamaan garis singgung dari nilai itu.

## B4/1E [Istilah dan definisi] - 171 karakter

Titik sudut tajam adalah titik pada grafik tempat arah kurva berubah mendadak; turunan sepihak adalah limit hasil bagi beda hingga yang h-nya menuju 0 dari satu arah saja.

## B4/2A [Contoh penerapan] - 207 karakter

Contoh pertama: f(x) = x^4 pada domain semua bilangan real memberi f'(x) = 4x^3 sehingga f'(1) = 4; contoh kedua: f(x) = x^2 memberi f'(−2) = −4, dan kedua hasil berlaku pada seluruh domain pangkat bulatnya.

## B4/2A [Keterkaitan] - 147 karakter

Pola yang sama dijalankan untuk fungsi akar pada Subbab B di bab ini, sedangkan penguraian pangkat yang dipakai di sini dilatih pada Buku 01 Bab 4.

## B4/2A [Tujuan] - 183 karakter

Pembaca mampu menurunkan fungsi pangkat bulat dari definisi limit dengan menguraikan (x+h) berpangkat n, lalu membaca pola hasilnya sebagai aturan pangkat untuk pangkat bulat positif.

## B4/2B [Notasi] - 149 karakter

Fungsi ditulis f(x) = √x dengan domain x ≥ 0, hasil bagi beda hingga ditulis (√(x+h) − √x) / h, dan turunannya ditulis f'(x) = 1 / (2√x) untuk x > 0.

## B4/2B [Persamaan atau metode] - 186 karakter

Pertama kalikan hasil bagi dengan sekawan (√(x+h) + √x) / (√(x+h) + √x) sehingga pembilang menjadi (x + h) − x = h, lalu coret h dan masukkan h = 0, sehingga diperoleh f'(x) = 1 / (2√x).

## B4/2C [Contoh penerapan] - 241 karakter

Contoh pertama: f(x) = x^(1/3) pada domain semua bilangan real memberi f'(8) = 1 / (3 · 4) = 1/12 karena akar kubik dari 8 adalah 2; contoh kedua: f(x) = x^(−2) pada x = 1 memberi f'(1) = −2, dan keduanya berlaku pada titik yang disebut itu.

## B4/2C [Keterkaitan] - 146 karakter

Kasus pangkat negatif diteruskan secara khusus pada Subbab D di bab ini, sedangkan pembacaan domain fungsi pangkatnya dilatih pada Buku 01 Bab 17.

## B4/2D [Cakupan] - 159 karakter

Hasil bagi beda hingga untuk f(x) = 1/x, penyamaan penyebut x(x+h) pada pembilang, pencoretan faktor h, dan rumus turunan −1/x^2 beserta titik pengecualiannya.

## B4/2E [Kedalaman] - 156 karakter

Analisis berhenti pada kesimpulan garis singgung tegak; penggolongan lengkap titik tempat turunan tidak ada dikerjakan pada bab keterdiferensialan buku ini.

## B4/2E [Kesalahan umum] - 159 karakter

Pembaca menulis f'(0) = tak hingga seolah tak hingga adalah bilangan turunan yang sah; pembaca memakai rumus 1/(2√x) pada x = 0 tanpa menyadari penyebutnya nol

## B4/2E [Keterkaitan] - 182 karakter

Kasus ujung domain ini menjadi satu golongan pada telaah keterdiferensialan yang didefinisikan pada Bab 12 buku ini, sedangkan gambar grafik akarnya sudah dilukis pada Buku 02 Bab 2.

## B4/3A [Notasi] - 151 karakter

Turunan jumlah ditulis (f + g)' = f' + g', kelipatan ditulis (c f)' = c f' dengan c konstan, dan turunan tiap suku ditulis sendiri sebelum dijumlahkan.

## B4/3B [Contoh penerapan] - 226 karakter

Contoh pertama: f(x) = (2x + 1)(x^2 − 3) pada domain semua bilangan real memberi f'(2) = 24 + 4 − 6 = 22; contoh kedua: g(x) = x · √x pada domain x > 0 memberi g'(4) = 1,5 · 2 = 3, dan hasil kali berlaku pada kedua contoh itu.

## B4/3B [Istilah dan definisi] - 190 karakter

Aturan hasil kali adalah rumus turunan perkalian dua fungsi yang menyatakan turunannya sama dengan turunan faktor pertama kali faktor kedua ditambah faktor pertama kali turunan faktor kedua.

## B4/3B [Kesalahan umum] - 215 karakter

Pembaca menurunkan hasil kali dengan mengalikan kedua turunan faktor seperti aturan untuk hasil bagi terbalik; pembaca menurunkan faktor kedua tetapi lupa mengali faktor pertama yang belum diturunkan pada suku kedua

## B4/3C [Keterkaitan] - 156 karakter

Tafsiran ini menjelaskan bentuk aturan pada Subbab B di bab ini, sedangkan gagasan orde suku yang lenyap sejalan dengan pembahasan limit pada Buku 03 Bab 5.

## B4/4C [Persamaan atau metode] - 204 karakter

Pertama turunkan fungsi dan selesaikan f'(x) = 0, lalu nilai f pada akar yang diperoleh dan tulis garis singgungnya y = f(a), misalnya y = x^3 − 3x memberi f'(x) = 3x^2 − 3 = 0 sehingga x = 1 atau x = −1.

## B4/4E [Tujuan] - 199 karakter

Pembaca mampu menangani titik singgung yang garis singgungnya tegak dengan menyatakan persamaannya sebagai garis vertikal, dan mengenali titik yang tidak mempunyai garis singgung tunggal sama sekali.

## B4/5A [Kedalaman] - 166 karakter

Aturan dibangun dari aturan hasil kali dan turunan 1/x yang sudah dikenal; pembuktian lengkapnya cukup ditelusuri garis besarnya dan tidak menjadi latihan tersendiri.

## B4/5A [Notasi] - 170 karakter

Pembilang ditulis u dan penyebut ditulis v sehingga rumusnya terbaca (u/v)' = (u' v − u v') / v^2, dan penyebut hasil selalu ditulis v^2 tanpa pernah diturunkan terpisah.

## B4/5A [Persamaan atau metode] - 191 karakter

Pertama tetapkan u = x^2 + 1 dan v = x − 2, lalu hitung u' = 2x dan v' = 1, kemudian susun (u/v)' = (u' v − u v') / v^2 = (2x(x − 2) − (x^2 + 1)) / (x − 2)^2 sehingga pada x = 3 diperoleh −4.

## B4/5B [Contoh penerapan] - 230 karakter

Contoh pertama: f(x) = (x^2 + 1)/(x − 2) pada domain x ≠ 2 mempunyai turunan (x^2 − 4x − 1)/(x − 2)^2; contoh kedua: g(x) = (x − 1)/(x + 3) pada domain x ≠ −3 memberi g'(0) = 4/9, dan langkah kerja yang sama berlaku pada keduanya.

## B4/5C [Asumsi dan batas] - 144 karakter

Pencoretan faktor hanya sah bila faktor itu tidak nol; perilaku grafik di sekitar lubang tidak dibahas di sini karena tuntas di: Buku 01 Bab 21.

## B4/5C [Contoh penerapan] - 272 karakter

Contoh pertama: f(x) = (x^2 − 4)/(x − 2) pada domain x ≠ 2 berurunan 1 pada x = 3 lewat kedua jalan; contoh kedua: bentuk sederhananya x + 2 tampak berurunan 1 juga pada x = 2, tetapi titik itu tidak termasuk domain asal dan kesimpulan itu tidak berlaku untuk fungsi asal.

## B4/5D [Istilah dan definisi] - 215 karakter

Hasil bagi berkomposisi adalah hasil bagi yang pembilang atau penyebutnya sendiri merupakan fungsi komposisi; bahan turunan adalah turunan bagian komposisi yang dihitung lebih dulu sebelum aturan hasil bagi disusun.

## B4/5E [Persamaan atau metode] - 263 karakter

Pertama periksa keberadaan fungsi pada titiknya dan temukan f(2) tidak terdefinisi karena penyebut = 0, lalu simpulkan turunan = limit hasil bagi beda hingga tidak dapat disusun pada titik itu, kemudian nyatakan f'(2) tidak ada walaupun bentuk sederhananya x + 2.

## B4/6B [Kedalaman] - 122 karakter

Tangen dikerjakan penuh; fungsi trigonometri sisanya dinyatakan rumusnya dan dipakai tanpa pembuktian ulang satu per satu.

## B4/6C [Keterkaitan] - 154 karakter

Invers keluarga ini, yaitu logaritma, diturunkan pada Subbab D di bab ini, sedangkan aturan rantai yang dipakai untuk basis a dibangun pada Buku 04 Bab 3.

## B4/7A [Cakupan] - 156 karakter

Kurva parametrik x = x(t) dan y = y(t), rumus dy/dx = (dy/dt) / (dx/dt), dan penafsiran kemiringan sebagai laju tegak per laju mendatar pada saat yang sama.

## B4/7D [Contoh penerapan] - 285 karakter

Contoh pertama: balon bola berjari-jari 3 yang mengembang dengan dr/dt = 0,5 pada domain waktu pengisian mempunyai laju volume 18 pi; contoh kedua: kubus bersisi 2 yang memuai 0,25 per detik mempunyai laju volume 3 · 4 · 0,25 = 3, dan langkah pemodelan yang sama berlaku pada keduanya.

## B4/7E [Persamaan atau metode] - 208 karakter

Pertama hitung dx/dt = 2(t − 1) dan temukan nilainya = 0 pada t = 1, lalu periksa dy/dt = 2 yang tidak nol pada t yang sama, kemudian simpulkan garis singgungnya adalah garis tegak x = 0 melalui titik (0, 1).

## B4/9E [Cakupan] - 175 karakter

Kasus batas penyebut turunan implisit bernilai nol pada titik (5, 0) lingkaran, garis singgung tegak x = 5 sebagai kesimpulan, dan pembedaan dari titik yang kemiringannya nol.

## B4/10B [Kesalahan umum] - 174 karakter

Pembaca menulis turunan arccosinus sama dengan turunan arcsinus tanpa tanda negatif; pembaca memakai rumus arcsinus pada x = 1 yang penyebutnya nol dan berada di ujung domain

## B4/10C [Tujuan] - 175 karakter

Pembaca mampu menurunkan fungsi akar sebagai invers fungsi pangkat dengan teorema invers, dan menunjukkan kesesuaiannya dengan rumus turunan akar yang diperoleh dari definisi.

## B4/10D [Notasi] - 118 karakter

Domain arcsinus ditulis [−1, 1] sedangkan domain turunannya ditulis (−1, 1), dan range arcsinus ditulis [−pi/2, pi/2].

## B4/10E [Asumsi dan batas] - 150 karakter

Kesimpulan memakai syarat teorema invers yang menuntut turunan asal tidak nol; tidak ada materi yang didelegasikan dari subbab kasus batas invers ini.

## B4/11A [Kedalaman] - 130 karakter

Pengenalan masalah ditetapkan di sini; teknik penyelesaian logaritmiknya dikerjakan langkah demi langkah pada Subbab B di bab ini.

## B4/11A [Kesalahan umum] - 211 karakter

Pembaca menerapkan aturan pangkat karena melihat pangkat di atas basis yang memuat x; pembaca menerapkan aturan eksponensial karena melihat bentuk pangkat, dan kedua jalan itu sama-sama kehilangan satu perubahan

## B4/11B [Istilah dan definisi] - 183 karakter

Diferensiasi logaritmik adalah penurunan tidak langsung dengan menurunkan logaritma alami fungsi terlebih dahulu; turunan logaritmik adalah hasil y'/y yang diperoleh dari langkah itu.

## B4/11B [Notasi] - 119 karakter

Langkahnya ditulis ln y = x ln x, hasilnya ditulis y' / y = ln x + 1, dan jawaban akhirnya ditulis y' = x^x (ln x + 1).

## B4/11C [Notasi] - 164 karakter

Fungsi contoh ditulis y = (x + 1)^2 (x + 2)^3, logaritmanya ditulis ln y = 2 ln(x + 1) + 3 ln(x + 2), dan turunan logaritmanya ditulis y'/y = 2/(x + 1) + 3/(x + 2).

## B4/11C [Tujuan] - 168 karakter

Pembaca mampu memakai diferensiasi logaritmik untuk menurunkan hasil kali dan hasil bagi yang faktornya banyak, dengan mengubah perkalian menjadi penjumlahan logaritma.

## B4/11D [Cakupan] - 166 karakter

Pembandingan dua jalan pada fungsi yang sama, tolok ukur kepraktisan berdasarkan banyak faktor berpangkat, dan keadaan wajib logaritmik bila pangkatnya memuat peubah.

## B4/11D [Tujuan] - 193 karakter

Pembaca mampu memutuskan kapan diferensiasi logaritmik lebih hemat daripada aturan hasil kali dan hasil bagi langsung, dengan membaca banyak faktor dan adanya pangkat peubah pada bentuk fungsi.

## B4/12A [Kedalaman] - 122 karakter

Pembuktian ditulis penuh dalam bentuk ringkas; syarat kekontinuan yang dipakai adalah kekontinuan satu titik dari Buku 03.

## B4/12A [Kesalahan umum] - 168 karakter

Pembaca membalik teorema dan menyimpulkan fungsi kontinu pasti terturunkan; pembaca menganggap contoh nilai mutlak menyangkal teorema padahal ia menyangkal kebalikannya

## B4/12B [Keterkaitan] - 155 karakter

Dua keadaan sepihak yang tidak sama digolongkan bentuknya pada Subbab C di bab ini, sedangkan kasus titik sudut pertamanya sudah muncul pada Buku 04 Bab 1.

## B4/12B [Tujuan] - 155 karakter

Pembaca mampu menghitung turunan sepihak dari kiri dan dari kanan pada satu titik dan memakai kesamaannya sebagai syarat keberadaan turunan pada titik itu.

## B4/12C [Kesalahan umum] - 200 karakter

Pembaca menyebut semua titik berturunan tak hingga sebagai garis singgung tegak tanpa memeriksa tanda kedua arah; pembaca menggolongkan titik sudut sebagai diskontinu padahal fungsinya kontinu di sana

## B4/12D [Cakupan] - 187 karakter

Urutan pemeriksaan tiga langkah untuk ketakterturunan, penerapan pada fungsi sepotong yang sambungannya diperiksa, dan penulisan kesimpulan yang menyebut langkah tempat kegagalan terjadi.

## B4/12D [Keterkaitan] - 174 karakter

Urutan ini dipakai untuk menurunkan fungsi sepotong yang didefinisikan pada Bab 14 buku ini, sedangkan syarat titik sambungnya dirumuskan dari kekontinuan pada Buku 03 Bab 9.

## B4/12D [Persamaan atau metode] - 255 karakter

Pertama periksa f(a) ada dan hitung limitnya untuk memastikan limit = f(a), lalu hitung turunan sepihak kiri dan kanan pada titik itu, kemudian simpulkan terturunkan hanya bila ketiga langkah lolos dan golongkan kegagalannya menurut langkah yang berhenti.

## B4/12E [Asumsi dan batas] - 143 karakter

Pengapitan memakai fakta sinus terbatas antara −1 dan 1; teorema apit sebagai alat limit tidak dibahas di sini karena tuntas di: Buku 03 Bab 6.

## B4/13A [Kedalaman] - 136 karakter

Gagasan diferensial ditetapkan; pemakaiannya untuk menaksir nilai fungsi dikerjakan pada Subbab B di bab ini sebagai aproksimasi linear.

## B4/13C [Cakupan] - 180 karakter

Galat aproksimasi sebagai nilai sebenarnya dikurangi taksiran, taksiran berlebih pada fungsi cekung ke bawah, dan taksiran kurang pada fungsi cekung ke atas di sekitar titik pusat.

## B4/13D [Kedalaman] - 137 karakter

Latihan dibatasi pada akar dan pangkat sederhana; penaksiran fungsi transenden mengikuti pola yang sama dan tidak dilatih khusus di sini.

## B4/13E [Tujuan] - 179 karakter

Pembaca mampu menunjukkan bagaimana aproksimasi linear memburuk bila dipakai jauh dari titik pusatnya, dengan membandingkan taksiran dan nilai sebenarnya pada jarak yang membesar.

## B4/14A [Persamaan atau metode] - 291 karakter

Pertama pisahkan fungsi menurut cabangnya, lalu turunkan aturan tiap cabang pada selang terbukanya sehingga f'(x) = 2x pada cabang pertama dan f'(x) = 4 pada cabang kedua, kemudian tulis hasil gabungannya sebagai fungsi sepotong dengan titik sambung x = 2 yang diberi tanda belum diputuskan.

## B4/14E [Contoh penerapan] - 314 karakter

Contoh pertama: f(x) = x^2 untuk x ≤ 1 dan 3x − 2 untuk x > 1 pada domain semua bilangan real kontinu di 1 tetapi tidak terturunkan di sana; contoh kedua: pasangan cabang x^2 dan 4x − 4 pada titik 2 pada Subbab B justru terturunkan, dan perbedaan nasib kedua sambungan itu berlaku dari kesamaan turunan sepihaknya.

## B4/14E [Istilah dan definisi] - 196 karakter

Loncatan turunan adalah ketidakseimbangan nilai turunan sepihak pada titik yang nilai fungsinya sendiri bertemu; sambungan kontinu adalah titik sambung tempat kedua cabang memberi nilai yang sama.

## B4/15A [Istilah dan definisi] - 158 karakter

Teorema Rolle adalah pernyataan bahwa fungsi yang kontinu dan terturunkan dengan nilai ujung sama pasti mempunyai titik dalam yang garis singgungnya mendatar.

## B4/15A [Persamaan atau metode] - 253 karakter

Pertama periksa f(a) = f(b) beserta kekontinuan dan keterdiferensialannya, lalu turunkan f dan selesaikan f'(x) = 0, kemudian periksa akar yang diperoleh berada pada selang terbuka, misalnya f(x) = x^2 − 4x + 3 memberi f'(x) = 2x − 4 = 0 sehingga c = 2.

## B4/15C [Keterkaitan] - 153 karakter

Teorema yang menopangnya dibangun pada Subbab B di bab ini, sedangkan pemakaian nilai ekstrem yang menjadi alat buktinya dikembangkan pada Buku 05 Bab 3.

## B4/15C [Persamaan atau metode] - 229 karakter

Pertama bentuk selisih h(x) = f(x) − g(x) dan turunkan menjadi h'(x) = f'(x) − g'(x) = 0, lalu terapkan akibat teorema nilai rata-rata sehingga h konstan, kemudian periksa contoh f(x) = x^2 dan g(x) = x^2 + 7 yang selisihnya = 7.

## B4/15D [Notasi] - 134 karakter

Batasnya ditulis |f'(x)| ≤ M untuk semua x pada [a, b], akibatnya ditulis |f(b) − f(a)| ≤ M (b − a), dan panjang selang ditulis b − a.

## B4/15E [Keterkaitan] - 154 karakter

Kegagalan syarat ini melengkapi urutan pemeriksaan pada Bab 12 buku ini, sedangkan klasifikasi diskontinuitas contoh kedua ditetapkan pada Buku 03 Bab 10.

## B4/16A [Kedalaman] - 125 karakter

Pembacaan dilatih pada fungsi dua dan tiga lapis; perhitungan lengkapnya dikerjakan pada subbab-subbab sesudahnya di bab ini.

## B4/16A [Tujuan] - 158 karakter

Pembaca mampu membaca struktur terluar sebuah fungsi majemuk dan menyebut aturan pertama yang harus diterapkan, sebelum menyentuh bagian dalamnya sama sekali.

## B4/16B [Asumsi dan batas] - 141 karakter

Setiap lapisan wajib terturunkan pada titik bayangannya masing-masing; tidak ada materi yang didelegasikan dari subbab sarang tiga lapis ini.

## B4/16C [Tujuan] - 202 karakter

Pembaca mampu menurunkan hasil bagi yang pembilang dan penyebutnya masing-masing fungsi komposisi dengan menggabungkan aturan hasil bagi sebagai rangka luar dan aturan rantai sebagai isi tiap bagiannya.

## B4/16E [Cakupan] - 197 karakter

Kasus batas penyamaran bentuk: x^2 yang tunduk aturan pangkat, 2^x yang tunduk aturan eksponensial, dan x^x yang menuntut diferensiasi logaritmik, beserta satu tolok ukur membaca mana yang konstan.

## B4/16E [Keterkaitan] - 176 karakter

Tolok ukur ini menjadi pemeriksaan pertama yang didefinisikan pada Bab 17 buku ini, sedangkan diferensiasi logaritmik yang menjadi jalan ketiganya dibangun pada Buku 04 Bab 11.

## B4/17A [Cakupan] - 778 karakter

Penurunan fungsi majemuk campuran yang meliput seluruh kelompok konsep wajib buku ini: definisi turunan sebagai limit hasil bagi beda hingga, turunan fungsi pangkat dan fungsi akar dari definisi, aturan penjumlahan dan aturan hasil kali, aturan rantai untuk fungsi komposisi, persamaan garis singgung dan garis normal, aturan hasil bagi dan turunan fungsi rasional, turunan fungsi trigonometri dalam radian, turunan fungsi eksponensial dan logaritma, turunan kurva parametrik, laju berkaitan antarbesaran, turunan tingkat tinggi dan pola berulang, diferensiasi implisit, turunan fungsi invers, diferensiasi logaritmik berpangkat peubah, keterdiferensialan dan turunan sepihak, diferensial dan aproksimasi linear, serta teorema nilai rata-rata dan strategi diferensiasi gabungan.

## B4/17A [Contoh penerapan] - 324 karakter

Contoh pertama: y = (x^2 + 1) e^x pada domain semua bilangan real mempunyai y'(0) = 1 dari peta hasil kali dua keluarga; contoh kedua: y = sin(x^2 + 1) pada domain yang sama mempunyai y'(0) = 0 karena faktor 2x pada aturan rantainya bernilai nol di sana, dan penyusunan peta sebelum hitungan itu berlaku pada kedua campuran.

## B4/17A [Notasi] - 161 karakter

Fungsi contoh ditulis y = (x^2 + 1) e^x dengan struktur terluar hasil kali, dan peta aturannya ditulis hasil kali lalu pangkat dan eksponensial pada tiap faktor.

## B4/17B [Asumsi dan batas] - 160 karakter

Pemeriksaan kewajaran tidak membuktikan kebenaran, hanya menolak hasil yang mustahil; tidak ada materi yang didelegasikan dari subbab pemeriksaan kewajaran ini.

## B4/17B [Tujuan] - 188 karakter

Pembaca mampu memeriksa kewajaran hasil turunan yang diperolehnya lewat pemeriksaan tanda pada satu titik uji dan pemeriksaan orde besar kemiringan, sebelum hasil itu dipakai lebih lanjut.

## B4/17D [Kesalahan umum] - 207 karakter

Pembaca memakai satu alat yang paling dikuasai untuk semua bagian soal tanpa membaca cara besaran disajikan; pembaca membaca kemiringan grafik sebagai nilai fungsi karena tertukar antara kurva dan turunannya

## B4/17E [Kedalaman] - 109 karakter

Satu campuran dibedah; campuran dengan titik gagal pada hasil bagi atau akar mengikuti penelusuran yang sama.

## B4/17E [Persamaan atau metode] - 329 karakter

Pertama periksa tiap penyusun pada titik x = 0 dan temukan |x| tidak terturunkan di sana sedangkan e^x terturunkan, lalu buka cabang berdasarkan tanda x dan turunkan menjadi kemiringan kiri = −1 serta kemiringan kanan = 1 pada titik itu, kemudian simpulkan y tidak terturunkan di x = 0 karena kedua kemiringan sepihaknya berbeda.

## B4/17E [Tujuan] - 166 karakter

Pembaca mampu menyimpulkan ketakterturunan sebuah fungsi majemuk campuran pada satu titik domainnya dengan menelusuri titik tempat satu penyusunnya tidak terturunkan.
