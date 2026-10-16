# SAMPEL ACAK 10 PERSEN FIELD BUKU 03 - RONDE 12

Dibangun oleh `buat_sampel_acak.py` (amar A-11 laporan audit enam lensa ronde 12).
Sampel ini untuk spot-check Q8 Auditor; isi field disalin apa adanya dari spec
produksi supaya yang diuji adalah teks yang sesungguhnya terpakai.

- Sumber populasi : `calc_b3.json`
- Populasi        : 850 field Brief TERISI pada 17 bab
- Benih           : 20261018 (ditetapkan dari tanggal, bukan dari jam)
- Jumlah terpilih : 85 field = round(850 x 10/100)
- Cara mengulang  : `python3 buat_sampel_acak.py 3 20261018`
- Catatan         : bab terisi 17, bab kosong 0, subbab terisi 85, subbab kosong 0

Sebaran sampel per bab: Bab 1 = 4, Bab 2 = 11, Bab 3 = 5, Bab 4 = 2, Bab 5 = 8, Bab 6 = 2, Bab 7 = 3, Bab 9 = 1, Bab 10 = 4, Bab 11 = 8, Bab 12 = 9, Bab 13 = 4, Bab 14 = 3, Bab 15 = 6, Bab 16 = 6, Bab 17 = 9

## B3/1A [Tujuan] - 160 karakter

Menumbuhkan gagasan limit dari kebutuhan mengukur kemiringan garis singgung kurva y = x² di titik (2; 4) ketika garis sekan diputar mendekati titik singgung itu

## B3/1D [Kedalaman] - 197 karakter

Pembatalan faktor dilakukan secara aljabar penuh dengan syarat domain dituliskan eksplisit, sedangkan penamaan resmi titik lubang sebagai salah satu jenis keterputusan tidak diberikan di subbab ini

## B3/1D [Tujuan] - 173 karakter

Menunjukkan bahwa ketiadaan nilai fungsi di satu titik tidak menghalangi keberadaan limit, sekaligus melatih penulisan syarat domain setiap kali sebuah bentuk disederhanakan

## B3/1E [Istilah dan definisi] - 184 karakter

Limit bersama adalah nilai L yang dituju oleh dua fungsi berbeda ketika x mendekati titik yang sama, dan kesamaan limit tidak menyiratkan kesamaan fungsi maupun kesamaan nilai di titik

## B3/2A [Contoh penerapan] - 262 karakter

Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan L = 5 yang berlaku untuk semua x real sehingga tantangan ε = 0,1 dijawab δ = 0,05; contoh kedua memakai g(x) = x² di a = 2 dengan L = 4 yang berlaku untuk x pada selang [1; 3] sehingga ε = 0,1 dijawab δ = 0,02

## B3/2A [Keterkaitan] - 145 karakter

Bab 1 buku ini menyiapkan intuisi pendekatannya, sedangkan tafsir |x − a| sebagai jarak dua titik pada garis bilangan dijelaskan di Buku 01 Bab 2

## B3/2A [Tujuan] - 165 karakter

Membongkar kalimat definisi limit menjadi urutan kuantornya agar pembaca tahu mana yang dipilih lebih dulu dan mana yang tidak boleh bergantung pada pilihan tersebut

## B3/2B [Notasi] - 118 karakter

0 < |x − a| < δ setara dengan a − δ < x < a + δ dan x ≠ a, sedangkan |f(x) − L| < ε setara dengan L − ε < f(x) < L + ε

## B3/2B [Persamaan atau metode] - 244 karakter

pertama uraikan |x − a| < δ menjadi −δ < x − a < δ, lalu tambahkan a pada ketiga ruas sehingga a − δ < x < a + δ, kemudian sisihkan x = a karena syarat 0 < |x − a|, selanjutnya uji ujung selang dengan δ = 0,05 di a = 1 yang memberi (0,95; 1,05)

## B3/2C [Contoh penerapan] - 335 karakter

Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan ε = 0,1 yang memberi δ = 0,05 serta berlaku untuk semua x real sehingga x = 1,04 menghasilkan f = 5,08 dengan selisih 0,08; contoh kedua memakai g(x) = x² di a = 2 dengan ε = 0,1 yang memberi δ = 0,02 serta berlaku untuk x pada selang [1; 3] sehingga x = 2,019 menghasilkan 4,076361

## B3/2C [Keterkaitan] - 167 karakter

Subbab B di bab ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan penyederhanaan |2x − 2| menjadi 2|x − 1| memakai sifat nilai mutlak dari Buku 01 Bab 2

## B3/2D [Cakupan] - 147 karakter

Strategi kerja mundur dari kesimpulan ke syarat, pemilihan delta dalam bentuk rumus, dan penulisan pembuktian sebagai paragraf deduktif yang runtut

## B3/2E [Kedalaman] - 166 karakter

Kegagalan ditunjukkan dengan angka eksplisit dan bukan dengan argumen abstrak, sedangkan penyusunan taksonomi jenis kegagalan pembuktian tidak dilakukan di subbab ini

## B3/2E [Kesalahan umum] - 240 karakter

menganggap satu contoh epsilon yang berhasil sebagai bukti untuk semua epsilon; memperbesar delta agar tampak mencakup lebih banyak x tanpa memeriksa ulang targetnya; menyalahkan fungsi yang diuji padahal yang keliru adalah pilihan deltanya

## B3/2E [Keterkaitan] - 147 karakter

Subbab D di bab ini menuntut bukti yang berlaku umum, sedangkan identitas |x² − 4| = |x + 2||x − 2| yang dipakai di sini berasal dari Buku 01 Bab 2

## B3/3A [Notasi] - 125 karakter

(a − δ; a) untuk wilayah kiri, (a; a + δ) untuk wilayah kanan, dan (a − δ; a + δ) tanpa titik a untuk lingkungan berlubangnya

## B3/3B [Contoh penerapan] - 226 karakter

Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan ⌊0,99⌋ = 0 lalu ⌊1,01⌋ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi 100 dan x = −0,01 memberi −100

## B3/3B [Istilah dan definisi] - 156 karakter

Limit kiri adalah nilai L yang didekati f(x) ketika x menuju a dari arah x < a, dan limit kanan adalah nilai yang didekati ketika x menuju a dari arah x > a

## B3/3B [Kesalahan umum] - 260 karakter

menuliskan limit kiri dengan notasi x → a tanpa superskrip sehingga arah pendekatannya hilang; menganggap ⌊1⌋ = 1 sebagai nilai limit kanan padahal yang dibutuhkan adalah nilai di sekitar titik; menyamakan limit satu sisi dengan nilai fungsi tepat di titik itu

## B3/3C [Keterkaitan] - 151 karakter

Subbab B di bab ini menyediakan notasi satu sisinya, sedangkan penelaahan perilaku ujung kurva dari suku berderajat tertinggi dibahas di Buku 01 Bab 20

## B3/4C [Persamaan atau metode] - 362 karakter

pertama ambil himpunan pendekatan x = 1/(2πk) sehingga 1/x = 2πk dan sin(1/x) = 0 untuk k = 1 lalu 2 lalu 3 dengan x = 0,159155 lalu 0,079577 lalu 0,053052, kemudian ambil himpunan pendekatan x = 1/(π/2 + 2πk) sehingga sin(1/x) = 1 untuk k = 1 lalu 2 lalu 3 dengan x = 0,127324 lalu 0,070736 lalu 0,048971, selanjutnya simpulkan 0 ≠ 1 sehingga limitnya tidak ada

## B3/4E [Tujuan] - 180 karakter

Memperlihatkan sebuah fungsi yang limitnya ada tepat di satu titik dan tidak ada di titik lain manapun, sehingga pembaca tidak mengira limit selalu tersedia di sebagian besar titik

## B3/5A [Kedalaman] - 157 karakter

Dua bentuk pecahan dikerjakan sampai nilainya diperoleh, sedangkan aturan hasil bagi limit yang membenarkan langkah pembatalan tidak diturunkan di subbab ini

## B3/5A [Notasi] - 136 karakter

f(x) = (x² − 4)/(x − 2) dengan x ≠ 2; g(x) = (x² − x − 6)/(x − 3) dengan x ≠ 3; bentuk sederhananya dituliskan setelah pembatalan faktor

## B3/5A [Persamaan atau metode] - 314 karakter

pertama faktorkan pembilang menjadi (x − 2)(x + 2), lalu batalkan faktor (x − 2) dengan syarat x ≠ 2 sehingga f(x) = x + 2, kemudian substitusikan x = 2 yang memberi 4, selanjutnya ulangi pada g dengan faktorisasi (x − 3)(x + 2) sehingga g(x) = x + 2 untuk x ≠ 3 dengan g(2,9) = 4,9 lalu g(3,1) = 5,1 yang menuju 5

## B3/5B [Contoh penerapan] - 276 karakter

Contoh pertama memakai (√x − 2)/(x − 4) yang berlaku untuk x ≥ 0 dan x ≠ 4 dengan x = 4,01 memberi 0,249844 dan x = 3,99 memberi 0,250156; contoh kedua memakai (√(1 + x) − 1)/x yang berlaku untuk x > −1 dan x ≠ 0 dengan x = 0,01 memberi 0,498756 dan x = 0,001 memberi 0,499875

## B3/5C [Asumsi dan batas] - 239 karakter

Akar pangkat tiga terdefinisi untuk semua bilangan real sehingga tidak ada pembatasan tanda, sedangkan pola selisih dan jumlah pangkat tinggi tidak dibahas di sini karena tuntas di: Buku 01 Bab 6 pada pola selisih dan jumlah pangkat tinggi

## B3/5C [Contoh penerapan] - 243 karakter

Contoh pertama memakai (∛x − 2)/(x − 8) yang berlaku untuk x ≠ 8 dengan x = 8,01 memberi 0,083299 dan x = 7,99 memberi 0,083368; contoh kedua memakai rumus 1/(3∛a²) dengan a = 8 yang berlaku untuk setiap a ≠ 0 sehingga hasilnya 1/12 = 0,083333

## B3/5D [Istilah dan definisi] - 153 karakter

Limit baku trigonometri adalah lim x → 0 sin x / x = 1 dan lim x → 0 (1 − cos x)/x² = 1/2, dan keduanya menjadi sasaran bentuk setelah manipulasi aljabar

## B3/5E [Persamaan atau metode] - 446 karakter

pertama faktorkan penyebut menjadi (x − 1)(x + 1)(x − 3), lalu batalkan faktor (x² − 1) dengan syarat x ≠ 1 dan x ≠ −1 sehingga p(x) = (x + 2)/(x − 3), kemudian bandingkan domainnya yaitu p menolak x = −1, x = 1, dan x = 3 sedangkan q hanya menolak x = 3, selanjutnya substitusikan x = 1 pada q yang memberi 3/(−2) = −1,5 dan x = −1 yang memberi 1/(−4) = −0,25, dan uji dengan x = 1,01 yang memberi −1,512563 lalu x = −1,01 yang memberi −0,246883

## B3/6B [Kedalaman] - 147 karakter

Dua pasangan penjepit dibandingkan pada satu fungsi sasaran, sedangkan penentuan limit fungsi rasional di tak hingga tidak diturunkan di subbab ini

## B3/6C [Keterkaitan] - 136 karakter

Subbab A di bab ini menyediakan bentuk teoremanya, sedangkan panjang busur s = rθ dan luas juring lingkaran dijelaskan di Buku 01 Bab 15

## B3/7A [Cakupan] - 178 karakter

Susunan penjepit kosinus di kiri dan konstanta satu di kanan, limit kedua ujungnya, penerapan teorema apit pada fungsi tengah, dan perluasan hasilnya ke x negatif lewat kegenapan

## B3/7D [Contoh penerapan] - 305 karakter

Contoh pertama memakai (1 − cos 4x)/x² yang berlaku untuk x ≠ 0 dengan x = 0,05 sehingga hasilnya 7,97336886 dan menuju 8; contoh kedua memakai sudut dalam derajat yaitu sin x° / x yang berlaku pada satuan derajat dengan x = 0,1 sehingga hasilnya 0,01745328 menuju π/180 = 0,01745329 dan bukan menuju satu

## B3/7E [Persamaan atau metode] - 347 karakter

pertama periksa sinc(0) yang memberi sin 0 dibagi 0 sehingga tidak terdefinisi, lalu hitung limitnya memakai bentuk baku pertama dan peroleh 1, kemudian tetapkan sinc(0) = 1 sebagai nilai pengganti, selanjutnya ukur galatnya pada x = 0,2 yang memberi 1 − 0,99334665 = 0,00665335, dan simpulkan galat itu mengecil menjadi 0,00006667 ketika x = 0,02

## B3/9E [Cakupan] - 192 karakter

Aturan fungsi Thomae pada pecahan bentuk paling sederhana, nilainya di titik rasional dan di titik irasional, alasan kekontinuannya di titik irasional, dan sebab kegagalannya di titik rasional

## B3/10B [Kesalahan umum] - 277 karakter

mengevaluasi titik pergantian dengan aturan wilayah sebelah kiri padahal syaratnya memuat wilayah kanan; menghitung kedua limit satu sisi dari aturan yang sama sehingga loncatannya tampak nol; menuliskan syarat wilayah yang tumpang tindih sehingga nilai fungsinya menjadi ganda

## B3/10C [Tujuan] - 170 karakter

Membedakan dua perkara yang sering tertukar, yaitu fungsi yang tetap kontinu di sebuah titik tetapi kemiringannya meloncat di titik itu sehingga grafiknya membentuk sudut

## B3/10D [Notasi] - 150 karakter

letak loncatan fungsi lantai dari 2x ditulis pada kelipatan 0,5; ukuran tiap loncatannya ditulis sebagai selisih dua nilai utuh yang berurutan yaitu 1

## B3/10E [Asumsi dan batas] - 174 karakter

Nilai mutlak dipakai untuk menuliskan fungsi ini dalam satu rumus, dan sifat nilai mutlak sebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2

## B3/11A [Kedalaman] - 145 karakter

Hukum diterima sebagai pernyataan jadi lalu dipakai untuk menghitung, sedangkan bukti epsilon-delta atas tiap hukum tidak diulang pada subbab ini

## B3/11A [Kesalahan umum] - 264 karakter

memakai hukum jumlah pada bentuk yang salah satu bagiannya tidak memiliki limit; menjumlahkan limit bagian tanpa memeriksa apakah keduanya berupa bilangan hingga; memecah bentuk menjadi bagian yang justru lebih rumit sehingga hukumnya tidak menyederhanakan apa pun

## B3/11B [Istilah dan definisi] - 199 karakter

Hukum hasil bagi menyatakan limit sebuah pecahan sama dengan pecahan dari kedua limitnya; penyebut lenyap berarti limit penyebutnya nol; bentuk yang tersisa sesudah kegagalan itu menuntut teknik lain

## B3/11B [Notasi] - 172 karakter

hukumnya ditulis lim f/g = lim f dibagi lim g dengan syarat lim g ≠ 0; kegagalan syaratnya ditandai oleh lim g = 0; keadaan pembilang yang juga nol disebut bentuk tak tentu

## B3/11C [Notasi] - 150 karakter

bentuknya ditulis lim f(g(x)) ketika x menuju a; syarat sahnya adalah f kontinu di L dengan L = lim g(x); bila syaratnya gagal maka lim f(g(x)) ≠ f(L)

## B3/11C [Tujuan] - 164 karakter

Menetapkan kapan sebuah nilai limit boleh disubstitusikan langsung ke fungsi luar, yaitu hanya bila fungsi luar itu kontinu di titik yang menjadi limit fungsi dalam

## B3/11D [Cakupan] - 158 karakter

Tanda bahwa substitusi langsung akan gagal, tiga teknik penyederhanaan yang tersedia, urutan pemakaiannya, dan pemeriksaan ulang syarat sesudah penyederhanaan

## B3/11D [Tujuan] - 166 karakter

Melatih alur kerja yang benar pada bentuk yang substitusi langsungnya gagal, yaitu memecah atau menyederhanakan bentuknya lebih dulu lalu mengulang pemeriksaan syarat

## B3/12A [Kedalaman] - 147 karakter

Pengenalan pola dikerjakan sampai pembaca dapat menuliskan pernyataannya dengan notasi yang benar, tanpa definisi epsilon untuk keadaan tanpa batas

## B3/12A [Kesalahan umum] - 236 karakter

menulis tak hingga sebagai sebuah bilangan lalu mengoperasikannya seperti bilangan biasa; menyimpulkan limitnya tanpa batas hanya karena penyebutnya nol tanpa memeriksa pembilangnya; lupa memeriksa tanda sehingga arah membesarnya keliru

## B3/12B [Keterkaitan] - 194 karakter

Pemisahan pendekatan menjadi dua arah ini memakai pengertian yang sama dengan Bab 3 buku ini, sedangkan penafsiran selisih dua nilai sebagai jarak pada garis bilangan dijelaskan di Buku 01 Bab 2

## B3/12B [Tujuan] - 157 karakter

Menunjukkan bahwa perilaku tanpa batas di sebuah titik dapat berbeda arah pada sisi kiri dan sisi kanan, sehingga pernyataannya wajib dipisah untuk tiap arah

## B3/12C [Kesalahan umum] - 255 karakter

membagi hanya penyebutnya oleh suku dominan lalu membiarkan pembilangnya utuh; menyimpulkan hasilnya nol setiap kali pembaginya membesar tanpa memeriksa suku yang tersisa; keliru menentukan derajat tertinggi karena terpaku pada koefisien yang paling besar

## B3/12D [Cakupan] - 169 karakter

Ciri sebuah bentuk selisih akar, perkalian dengan sekawan sebagai jalan keluarnya, penyederhanaan yang menghasilkan pecahan, dan penerapan teknik suku dominan sesudahnya

## B3/12D [Keterkaitan] - 204 karakter

Rasionalisasi dengan sekawan yang menjadi kunci bentuk ini adalah teknik yang sama dengan Bab 5 buku ini, sedangkan sekawan kuadrat dan pola selisih kuadrat untuk merasionalkan dijelaskan di Buku 01 Bab 4

## B3/12D [Persamaan atau metode] - 273 karakter

pertama tuliskan bentuk selisih akarnya, lalu kalikan pembilang dan penyebut dengan sekawannya, kemudian sederhanakan hasil kalinya sehingga akarnya hilang, selanjutnya bagi tiap suku dengan suku dominan pada penyebut yang baru, dan simpulkan nilai akhirnya yaitu lim = 1/2

## B3/12E [Asumsi dan batas] - 150 karakter

Sifat periodik sinus yang membuat ayunannya berulang diterima sebagai bahan baca, dan sifat itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 14

## B3/13A [Kedalaman] - 125 karakter

Penularan dipakai sampai kekontinuan sebuah polinomial dinyatakan, tanpa bukti epsilon-delta atas sifat penularan itu sendiri

## B3/13C [Cakupan] - 153 karakter

Bunyi sifat penularan pada komposisi, letak syarat pada fungsi luar, contoh komposisi yang sah, dan contoh yang gagal karena fungsi luarnya tidak kontinu

## B3/13D [Kedalaman] - 159 karakter

Penyusunan daftar dikerjakan sampai domain kekontinuan sebuah fungsi majemuk dapat dinyatakan, tanpa penurunan kekontinuan fungsi trigonometri dari definisinya

## B3/13E [Tujuan] - 161 karakter

Membedakan dua akibat yang sangat berbeda dari lenyapnya sebuah penyebut, yaitu lubang yang masih dapat dihapus dan perilaku tanpa batas yang tidak dapat dihapus

## B3/14A [Persamaan atau metode] - 411 karakter

pertama ambil dua titik sembarang a dan b di selang yang diuji dengan syarat a < b, lalu bentuk selisih f(b) − f(a), kemudian faktorkan atau sederhanakan selisih itu sampai tandanya terbaca, selanjutnya nyatakan kesimpulannya sebagai f(b) − f(a) ≥ 0 untuk fungsi naik atau f(b) − f(a) ≤ 0 untuk fungsi turun, dan uji ulang apakah tanda itu berlaku untuk setiap pasangan titik sebelum menyimpulkan kemonotonannya

## B3/14E [Contoh penerapan] - 361 karakter

Contoh pertama menghitung floor(x) pada selang [0; 5] di c = 3 dengan limit kiri 2, limit kanan 3, dan nilai fungsinya 3 sehingga loncatannya berukuran 1; contoh kedua menghitung floor(x)/2 untuk x ≥ 0 pada selang yang sama di c = 3 dengan limit kiri 1 dan limit kanan 1,5 sehingga loncatannya berukuran 0,5 dan keterbatasannya tetap terjaga oleh batas atas 2,5

## B3/14E [Istilah dan definisi] - 261 karakter

Fungsi lantai adalah fungsi yang memetakan x ke bilangan bulat terbesar yang tidak melebihi x; titik loncat adalah titik tempat limit kiri dan limit kanannya berbeda; banyaknya loncatan pada selang [0; 5] sama dengan banyaknya bilangan bulat di dalam selang itu

## B3/15A [Istilah dan definisi] - 245 karakter

Akar bersarang adalah bentuk yang memuat akar dari dirinya sendiri; pecahan bersusun adalah pecahan yang penyebutnya memuat pecahan serupa; relasi berulang ordo pertama adalah aturan yang menentukan suku berikutnya dari satu suku sebelumnya saja

## B3/15A [Persamaan atau metode] - 419 karakter

pertama tulis bentuknya sampai sejumlah tingkat yang terhingga, lalu hitung nilainya dari tingkat paling dalam ke luar, kemudian bandingkan hasilnya dengan nilai bentuk yang tingkatnya ditambah satu, selanjutnya nyatakan aturan pengulangannya sebagai x berikutnya = f(x) sehingga bentuk semula adalah titik tetap dari f, dan uji ulang apakah aturan itu menghasilkan nilai yang semakin mendekati sebuah bilangan tertentu

## B3/15C [Keterkaitan] - 193 karakter

Kemonotonan yang menjamin selang ini mengecil searah adalah kriteria yang dibangun pada Bab 14 buku ini, sedangkan pengertian baris nilai yang menuju satu bilangan dituntaskan di Buku 26 Bab 10

## B3/15C [Persamaan atau metode] - 482 karakter

pertama hitung dua perkiraan berurutan dari aturan pengulangannya, lalu tentukan mana yang lebih kecil dan mana yang lebih besar dengan memeriksa kemonotonan pengulangannya, kemudian bentuk selang yang kedua ujungnya adalah kedua perkiraan itu dan hitung panjangnya sebagai b − a = selisih keduanya, selanjutnya bandingkan panjang selang tersebut dengan ketelitian yang diminta, dan nyatakan pengulangannya boleh dihentikan bila panjang selangnya sudah tidak melebihi ketelitian itu

## B3/15D [Notasi] - 234 karakter

sebuah siklus berperiode dua ditulis sebagai baris nilai 2 lalu 0,5 lalu 2, pelarian ditulis |x| > M untuk setiap M yang diberikan, dan kegagalan kekonvergenan dinyatakan dengan menyebut bahwa baris nilainya tidak menuju satu bilangan

## B3/15E [Keterkaitan] - 220 karakter

Kemonotonan pengulangan ini yang membuat selang penjagaannya mengecil searah dijamin oleh kriteria pada Bab 14 buku ini, sedangkan operasi akar dan pangkat yang dipakai untuk menyaring akarnya disediakan di Buku 01 Bab 4

## B3/16A [Kedalaman] - 169 karakter

Perbedaan ini ditunjukkan lewat dua selang yang isinya hampir sama sehingga pembaca dapat menyebut titik pencapaiannya atau menunjukkan bahwa titik semacam itu tidak ada

## B3/16A [Tujuan] - 226 karakter

Membedakan sebuah bilangan yang hanya membatasi nilai sebuah fungsi dari bilangan yang benar-benar dicapai sebagai nilai fungsi, sebab keduanya sering disamakan padahal yang kedua menuntut adanya titik tempat nilai itu terjadi

## B3/16B [Asumsi dan batas] - 148 karakter

Teorema ini diterima tanpa pembuktian dari sifat kelengkapan bilangan real, dan pembuktian itu tidak dibahas di sini karena tuntas di: Buku 35 Bab 3

## B3/16C [Tujuan] - 220 karakter

Memperkenalkan kekontinuan seragam sebagai kekontinuan yang satu deltanya berlaku untuk seluruh titik di selang itu sekaligus, dan membedakannya dari kekontinuan titik demi titik yang deltanya boleh berbeda di tiap titik

## B3/16E [Cakupan] - 217 karakter

Perilaku 1/x pada selang (0; 1] yang tidak terbatas di atas, nilai terkecil yang tetap dicapai di ujung kanannya, arti kasus ini bagi kedua syarat teorema, dan perbandingannya dengan selang yang ditutup di kedua ujung

## B3/16E [Keterkaitan] - 183 karakter

Perilaku hasil bagi yang penyebutnya menuju nol sudah diuraikan pada Bab 12 buku ini, sedangkan pembacaan grafik sebuah fungsi yang meledak di ujung selang dikerjakan di Buku 06 Bab 8

## B3/17A [Cakupan] - 443 karakter

Empat ciri bentuk yang paling menentukan yaitu nilai fungsi di titik tujuannya, perilaku penyebutnya, ada tidaknya osilasi, dan kepotongan definisinya; cabang keputusan bagi tiap ciri; teknik yang ditunjuk setiap cabang termasuk hukum aljabar limit dan limit komposisi untuk bentuk yang terpisah menjadi beberapa bagian serta bentuk berulang dan bersarang untuk aturan yang dibangun berkali-kali; dan urutan pemeriksaan yang menghemat hitungan

## B3/17A [Contoh penerapan] - 393 karakter

Contoh pertama membaca bentuk (x² − 9)/(x − 3) di titik 3 sebagai cabang pembilang dan penyebut sama-sama nol sehingga alatnya adalah faktorisasi yang memberi limit 6, berlaku untuk setiap x ≠ 3; contoh kedua membaca bentuk 1/(x − 3) di titik 3 sebagai cabang penyebut nol dengan pembilang tidak nol sehingga alatnya adalah perilaku tak hingga yang memberi 10 dari x = 3,1 dan −10 dari x = 2,9

## B3/17A [Notasi] - 217 karakter

cabang pertama ditulis f(c) terdefinisi atau tidak, cabang kedua ditulis penyebutnya nol atau tidak, cabang ketiga ditulis nilainya berosilasi atau menetap, dan cabang keempat ditulis definisinya tunggal atau terpecah

## B3/17B [Asumsi dan batas] - 233 karakter

Penulisan klaim ini mengandaikan pembaca sudah memilih teknik yang benar dari peta keputusan, dan alat untuk menolak sebuah klaim lewat ingkaran definisi sudah tersedia pada Bab 2 buku ini sehingga tidak ada materi yang didelegasikan

## B3/17B [Tujuan] - 202 karakter

Menetapkan bentuk penulisan sebuah klaim limit yang sah, yaitu klaim yang menyebut titik tujuannya, arah pendekatannya, nilainya, dan syarat keberlakuannya sehingga klaim itu dapat diuji oleh orang lain

## B3/17D [Kesalahan umum] - 294 karakter

menolak sebuah klaim tanpa menyebut syarat yang dilanggarnya sehingga penolakannya tidak dapat dipakai ulang; memakai contoh penyanggah yang sebenarnya tidak memenuhi anggapan klaimnya; memperbaiki sebuah klaim dengan menambahkan syarat yang terlalu kuat sehingga klaimnya menjadi tidak berguna

## B3/17E [Kedalaman] - 159 karakter

Kasus ini dikerjakan sampai kedua pernyataannya terbukti dengan satu apitan dan satu pasangan nilai, tanpa membahas ukuran atau teori himpunan yang lebih dalam

## B3/17E [Persamaan atau metode] - 531 karakter

pertama tunjukkan bahwa di setiap selang sekitar sebuah titik ada bilangan rasional dan ada bilangan irasional sehingga D(x) mengambil nilai 1 dan nilai 0 bergantian, lalu simpulkan D(x) tidak memiliki limit di titik mana pun, kemudian bentuk versi berskalanya dan apit dengan −|x| ≤ x × D(x) ≤ |x| yang kedua pengapitnya menuju 0, selanjutnya terapkan teorema apit untuk menyimpulkan limit x × D(x) sama dengan 0 di titik 0, dan uji ulang kesimpulan itu dengan menghitung nilainya pada satu titik rasional dan satu titik irasional

## B3/17E [Tujuan] - 247 karakter

Menutup buku ini dengan sebuah fungsi yang gabungan dua sifatnya tampak bertentangan, yaitu fungsi Dirichlet yang tidak memiliki limit di mana pun namun sesudah dikalikan x menjadi memiliki limit nol, sehingga pembaca melihat kekuatan teorema apit
