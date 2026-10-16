# -*- coding: utf-8 -*-
"""Field Brief Buku 02 Bab 5-6 - 100 field (2 bab x 5 subbab x 10 label).

Judul bab dan subbab disalin dari INDEKS_B02_RANCANGAN_EKSEKUTOR.md Bagian 4
(blok sha256 2590c6e27e14a03eba4e667d33eb5a5a1960e60a992cf51010aaebd36cc886e4).

ANGKA dihitung python3 2026-10-17, tidak ditebak:
  Bab 5: f(x) = x + 3 untuk x < 0, f(x) = 1 untuk 0 <= x < 2, f(x) = 2x - 3 untuk
    x >= 2 memberi f(-2) = 1, f(-1) = 2, f(0) = 1, f(1) = 1, f(2) = 1, f(3) = 3,
    f(4) = 5; lantai floor(-1,5) = -2, floor(-0,5) = -1, floor(0,5) = 0,
    floor(2,9) = 2, floor(3) = 3.
  Bab 6: y = x pangkat 2 - 4 memberi 0, -3, -4, -3, 0 pada x = -2, -1, 0, 1, 2;
    y = x pangkat 3 memberi -8, -1, 0, 1, 8; lantai pada 0, 0,5, 1, 1,5, 2 memberi
    anak tangga 0, 0, 1, 1, 2.

ANGGARAN R1: Bab 5 satu rujukan maju (5E ke Bab 18 buku ini, berfrasa
`didefinisikan pada`); Bab 6 tanpa rujukan maju. Kaidah K-1: tiap Keterkaitan
tepat dua rujukan, satu internal dan satu keluar.
"""

BRIEF = {
5: {
"A": {
 "Tujuan": "Menetapkan bentuk umum sebuah fungsi sepotong sebagai daftar aturan yang masing-masing berlaku pada selangnya sendiri, lengkap dengan cara membaca syarat selang sebelum aturan mana pun dipakai menghitung",
 "Cakupan": "Penulisan aturan berganti dengan kurung kurawal, arti tiap baris aturan beserta selangnya, kewajiban selang-selang itu tidak tumpang tindih, dan cara memilih baris yang benar untuk satu masukan yang diberikan",
 "Kedalaman": "Bentuk umum dibahas pada fungsi tiga bagian dengan batas selang bilangan bulat, dan pembuktian bahwa gabungan selangnya menutupi seluruh domain tidak diformalkan di subbab ini",
 "Istilah dan definisi": "Fungsi sepotong adalah fungsi yang aturannya berganti dari satu selang ke selang lain, sedangkan titik ganti adalah batas tempat satu baris aturan berhenti berlaku dan baris berikutnya mulai berlaku",
 "Notasi": "f(x) = x + 3 untuk x < 0; f(x) = 1 untuk 0 ≤ x < 2; f(x) = 2x − 3 untuk x ≥ 2; titik gantinya x = 0 dan x = 2; nilai ujungnya f(0) = 1 dan f(2) = 1",
 "Persamaan atau metode": "pertama baca syarat selang tiap baris sebelum menyentuh rumusnya, lalu tentukan baris yang memuat masukan yang diberikan, kemudian hitung dengan baris itu saja misalnya f(3) = 2(3) − 3 = 3 dan f(−1) = −1 + 3 = 2, selanjutnya periksa nilai pada titik ganti yaitu f(0) = 1 dan f(2) = 1, dan simpulkan bahwa satu masukan selalu dikerjakan oleh tepat satu baris",
 "Asumsi dan batas": "Selang tiap baris dinyatakan dengan ketaksamaan sederhana dan titik gantinya berhingga banyaknya, sedangkan penulisan nilai mutlak sebagai aturan sepotong tidak dibahas di sini karena tuntas di: Buku 01 Bab 18",
 "Contoh penerapan": "Contoh pertama menghitung f(−2) = 1 dan f(1) = 1 untuk fungsi tiga bagian di atas yang berlaku untuk setiap x real; contoh kedua memakai aturan biaya parkir 5000 untuk jam pertama dan 3000 per jam berikutnya yang berlaku untuk lama parkir positif, sehingga dua jam pertama menelan 5000 dan jam ketiga menambahnya menjadi 8000",
 "Kesalahan umum": "memakai baris aturan tanpa membaca syarat selangnya lebih dulu sehingga masukan negatif dikerjakan rumus selang positif; menggabungkan dua baris pada satu masukan yang sama karena selangnya ditulis tumpang tindih; menganggap titik ganti otomatis milik kedua baris yang bertemu di titik itu",
 "Keterkaitan": "Aturan yang berbeda per selang sebagai bahan dasar bentuk ini diberikan di Buku 01 Bab 18, sedangkan cara menggambar tiap bagiannya pada selangnya sendiri dikerjakan di Subbab B di bab ini",
},
"B": {
 "Tujuan": "Melatih menggambar tiap bagian sebuah fungsi sepotong hanya pada selang tempat bagian itu berlaku, sehingga tidak ada ruas kurva yang digambar melampaui wilayah kekuasaan aturannya sendiri",
 "Cakupan": "Urutan menggambar bagian demi bagian, pemotongan ruas kurva tepat pada titik ganti, pemakaian nilai ujung tiap bagian sebagai penanda mulai dan berhenti, dan pemeriksaan bahwa gambar gabungannya tidak memuat ruas ganda",
 "Kedalaman": "Penggambaran dikerjakan pada bagian garis lurus dan satu bagian datar, sedangkan bagian berbentuk kurva lengkung digambar dengan titik ujung dan satu titik tengah tanpa analisis bentuk lebih jauh",
 "Istilah dan definisi": "Ruas gambar adalah potongan kurva yang berasal dari satu baris aturan, dan ruas itu hanya sah digambar pada selang barisnya, sedangkan di luar selang itu kurva yang sama tidak mempunyai arti bagi fungsi sepotongnya",
 "Notasi": "bagian pertama y = x + 3 pada x < 0 berakhir menuju titik (0, 3) yang tidak diikutkan; bagian datar y = 1 pada 0 ≤ x < 2; bagian ketiga y = 2x − 3 mulai dari titik penuh (2, 1)",
 "Persamaan atau metode": "pertama hitung nilai ujung tiap bagian yaitu menuju 3 dari kiri pada x = 0 dan tepat 1 pada x = 2, lalu gambar bagian pertama hanya untuk x < 0 dan berhenti sebelum titik (0, 3), kemudian gambar bagian datar dari (0, 1) sampai sebelum (2, 1), selanjutnya gambar bagian ketiga mulai dari (2, 1) ke kanan, dan simpulkan bahwa gambar gabungan tidak memuat satu pun ruas di luar selangnya",
 "Asumsi dan batas": "Tiap bagian adalah garis lurus atau kurva yang sudah dikenal bentuk dasarnya, sedangkan penandaan lingkaran terbuka dan penuh sebagai lambang resmi sebuah cacat gambar tidak dibahas di sini karena tuntas di: Buku 02 Bab 18 pada penandaan lubang dan loncatan",
 "Contoh penerapan": "Contoh pertama menggambar f(x) = x + 3 untuk x < 0, f(x) = 1 untuk 0 ≤ x < 2, dan f(x) = 2x − 3 untuk x ≥ 2 yang berlaku untuk x real dan memperlihatkan loncatan turun dari ketinggian 3 ke ketinggian 1 pada x = 0; contoh kedua menggambar aturan dua bagian y = 4 − x untuk x ≤ 1 dan y = 2x untuk x > 1 yang berlaku untuk x real dengan nilai sambung 3 pada x = 1 dari kedua sisi",
 "Kesalahan umum": "memperpanjang ruas sebuah bagian melewati titik gantinya karena kurvanya tampak belum selesai; menggambar kedua bagian sampai titik ganti yang sama tanpa memeriksa nilai mana yang benar-benar dicapai; menghubungkan ujung dua bagian dengan ruas tegak buatan yang tidak berasal dari aturan mana pun",
 "Keterkaitan": "Lambang lingkaran terbuka dan penuh dibakukan pada Bab 18 buku ini yang didefinisikan pada bab penandaan lubang dan loncatan itu, sedangkan penggolongan loncatan sebagai diskontinuitas digarap di Buku 03 Bab 10",
},
"C": {
 "Tujuan": "Menegaskan bahwa pada titik ganti hanya satu nilai yang menjadi milik fungsi, sehingga ujung yang diikutkan dan ujung yang ditinggalkan wajib dibedakan baik pada aturan tertulis maupun pada gambarnya",
 "Cakupan": "Arti tanda sama dengan pada syarat selang, pasangan lingkaran penuh dan lingkaran terbuka pada satu masukan yang sama, akibatnya pada nilai fungsi di titik ganti, dan cara memeriksa keikutsertaan dari aturan tertulis",
 "Kedalaman": "Keikutsertaan dibahas pada titik ganti tunggal dan ganda dengan nilai yang berbeda, sedangkan penggolongan resmi akibatnya bagi kekontinuan diserahkan seluruhnya kepada buku tentang limit",
 "Istilah dan definisi": "Ujung yang diikutkan adalah ujung selang yang nilai fungsinya benar-benar dicapai dan digambar sebagai titik penuh, sedangkan ujung yang ditinggalkan adalah ujung yang hanya didekati dan digambar sebagai lingkaran terbuka",
 "Notasi": "pada x = 0 nilai yang dicapai f(0) = 1 dari baris datar; nilai yang ditinggalkan adalah limit kiri 3 dari baris x + 3; pada x = 2 nilai yang dicapai f(2) = 1 dari baris 2x − 3",
 "Persamaan atau metode": "pertama cari baris yang syarat selangnya memuat tanda sama dengan pada titik ganti, lalu hitung nilai baris itu sehingga f(0) = 1 dan f(2) = 1, kemudian hitung nilai baris tetangganya pada titik yang sama yaitu 0 + 3 = 3 untuk perbandingan, selanjutnya tandai nilai pertama sebagai titik penuh dan nilai kedua sebagai lingkaran terbuka, dan simpulkan bahwa fungsi hanya mempunyai satu nilai pada titik gantinya",
 "Asumsi dan batas": "Titik ganti yang dibahas mempunyai tepat dua baris yang bertemu, sedangkan penggolongan loncatan sebagai satu jenis diskontinuitas tidak dibahas di sini karena tuntas di: Buku 03 Bab 10",
 "Contoh penerapan": "Contoh pertama menentukan f(0) = 1 pada fungsi tiga bagian Bab ini yang berlaku untuk x real, bukan 3, karena baris datar memuat tanda sama dengan; contoh kedua memakai aturan y = x untuk x < 1 dan y = 5 untuk x ≥ 1 yang berlaku untuk x real, sehingga nilai pada titik ganti adalah 5 dan angka 1 hanya menjadi lingkaran terbuka",
 "Kesalahan umum": "menganggap nilai fungsi pada titik ganti adalah nilai baris yang gambarnya tampak lebih panjang; menandai kedua ujung pada satu masukan sebagai titik penuh sehingga gambarnya memberi dua nilai; menulis syarat selang tanpa tanda sama dengan di baris mana pun sehingga titik gantinya hilang dari domain",
 "Keterkaitan": "Ujung terbuka dan ujung tertutup pada pembacaan sebuah selang dikerjakan di Bab 3 buku ini, sedangkan akibat keikutsertaan ujung bagi kekontinuan satu titik digarap di Buku 03 Bab 9",
},
"D": {
 "Tujuan": "Melatih arah kerja sebaliknya yaitu menuliskan aturan sepotong dari sebuah gambar yang diberikan, dengan membaca tiap ruasnya beserta selang dan keikutsertaan ujungnya satu demi satu",
 "Cakupan": "Pembacaan kemiringan dan titik potong tiap ruas garis dari gambarnya, penentuan selang tiap ruas dari letak ujungnya, penulisan syarat selang yang setia pada lingkaran penuh dan terbuka, dan pemeriksaan ulang dengan menggambar kembali",
 "Kedalaman": "Gambar yang dibaca terdiri atas ruas garis lurus dan ruas datar, sedangkan ruas lengkung dibaca hanya bila bentuk dasarnya dikenali dari bab transformasi yang sudah lewat",
 "Istilah dan definisi": "Menulis aturan dari gambar berarti menerjemahkan tiap ruas yang tampak menjadi satu baris rumus beserta selangnya, dan hasil terjemahan itu benar hanya bila gambar ulang dari aturan tertulisnya sama dengan gambar asal",
 "Notasi": "ruas kiri pada gambar terbaca y = x + 3 untuk x < 0; ruas tengah terbaca y = 1 untuk 0 ≤ x < 2; ruas kanan terbaca y = 2x − 3 untuk x ≥ 2 dengan titik penuh di (2, 1)",
 "Persamaan atau metode": "pertama pisahkan gambar menjadi ruas-ruas pada titik gantinya yaitu x = 0 dan x = 2, lalu baca kemiringan dan potong sumbu tiap ruas sehingga ruas kiri memberi y = x + 3 dan ruas kanan memberi y = 2x − 3, kemudian tuliskan selang tiap ruas lengkap dengan tanda sama dengan pada baris pemilik titik ganti, selanjutnya gambar kembali aturan tertulis itu dan bandingkan titik demi titik, dan simpulkan bahwa terjemahan diterima hanya bila kedua gambar berimpit",
 "Asumsi dan batas": "Ruas pada gambar berupa garis lurus yang kemiringannya terbaca dari dua titik bertanda jelas, sedangkan penyusunan persamaan sebuah gelombang dari gambarnya tidak dibahas di sini karena tuntas di: Buku 02 Bab 14 pada transformasi grafik trigonometri",
 "Contoh penerapan": "Contoh pertama menuliskan aturan tiga bagian dari gambar beruas x + 3, datar 1, dan 2x − 3 yang berlaku untuk x real lalu memeriksanya pada x = 3 yang memberi 3; contoh kedua membaca gambar dua ruas y = 4 − x untuk x ≤ 1 dan y = 2x untuk x > 1 yang berlaku untuk x real dan memeriksa titik sambungnya yang sama-sama memberi 3",
 "Kesalahan umum": "membaca kemiringan dari gambar tanpa memeriksa skala kedua sumbu sehingga nilai kemiringannya keliru; menuliskan selang dari letak ruas tetapi lupa menyalin keikutsertaan ujungnya; menerima aturan tertulis tanpa menggambarnya kembali sehingga ruas yang tertukar selang tidak ketahuan",
 "Keterkaitan": "Kalibrasi skala sumbu sebelum sebuah gambar dibaca dikerjakan di Bab 2 buku ini, sedangkan pemilihan fungsi dasar dari bentuk keseluruhan sebuah gambar digarap di Buku 02 Bab 15 pada pembangunan persamaan dari grafik",
},
"E": {
 "Tujuan": "Memperlihatkan fungsi lantai sebagai aturan sepotong yang banyak bagiannya tidak berhingga, sehingga cara menggambar dan membacanya tidak dapat berhenti pada daftar baris yang ditulis satu demi satu",
 "Cakupan": "Definisi lantai sebagai bilangan bulat terbesar yang tidak melampaui masukannya, daftar nilai pada masukan bulat dan bukan bulat, bentuk anak tangga yang dihasilkannya, dan keikutsertaan ujung kiri tiap anak tangga",
 "Kedalaman": "Fungsi lantai digambar pada selang terbatas dengan anak tangga yang terhitung, sedangkan pembuktian sifat aljabar lantai dan pemakaiannya pada kekontinuan diserahkan kepada buku lain",
 "Istilah dan definisi": "Fungsi lantai memasangkan setiap bilangan real dengan bilangan bulat terbesar yang tidak lebih besar daripadanya, dan akibatnya nilainya tetap pada tiap selang satuan lalu melompat tepat pada tiap bilangan bulat",
 "Notasi": "floor(−1,5) = −2; floor(−0,5) = −1; floor(0,5) = 0; floor(2,9) = 2; floor(3) = 3; anak tangganya y = 0 pada 0 ≤ x < 1 dan y = 1 pada 1 ≤ x < 2",
 "Persamaan atau metode": "pertama cari bilangan bulat terbesar yang tidak melampaui masukan sehingga floor(2,9) = 2 dan floor(−0,5) = −1, lalu daftar nilai pada tiap selang satuan dari 0 sampai 3, kemudian gambar tiap nilai sebagai ruas datar yang ujung kirinya penuh dan ujung kanannya terbuka, selanjutnya periksa loncatan pada tiap bilangan bulat yaitu dari 0 ke 1 pada x = 1, dan simpulkan bahwa daftar barisnya tidak pernah selesai ditulis",
 "Asumsi dan batas": "Masukan yang digambar dibatasi pada selang yang memuat beberapa anak tangga saja, sedangkan akibat anak tangga itu pada kekontinuan dan limit satu sisi tidak dibahas di sini karena tuntas di: Buku 03 Bab 3 dan Buku 03 Bab 10",
 "Contoh penerapan": "Contoh pertama menggambar fungsi lantai pada selang −2 sampai 3 yang berlaku untuk x real dan menunjukkan nilai −2, −1, 0, 1, 2, serta 3 pada anak tangganya; contoh kedua memakai tarif angkutan 7000 per kilometer yang dibulatkan ke atas bagi jarak 2,3 kilometer yang berlaku untuk jarak positif, sehingga yang dibayar adalah tarif 3 kilometer yaitu 21000",
 "Kesalahan umum": "menganggap floor(−0,5) sama dengan 0 padahal bilangan bulat terbesar yang tidak melampauinya adalah −1; menggambar anak tangga dengan ujung kanan penuh sehingga satu masukan bulat tampak mempunyai dua nilai; menghubungkan ujung anak tangga yang berurutan dengan ruas miring buatan",
 "Keterkaitan": "Bentuk tangga sebagai gambar yang dibaca dari tinggi dan letak anak tangganya yang didefinisikan pada Bab 6 buku ini, sedangkan penulisan nilai mutlak sebagai aturan sepotong yang menjadi pembanding bentuk ini diberikan di Buku 01 Bab 18",
},
},
6: {
"A": {
 "Tujuan": "Melatih mengenali simetri sebuah kurva terhadap sumbu tegak langsung dari gambarnya, yaitu keadaan ketika separuh kiri kurva adalah cermin separuh kanannya sehingga satu separuh menentukan separuh lainnya",
 "Cakupan": "Uji lipat pada gambar terhadap sumbu tegak, pasangan titik cermin yang tingginya sama, syarat nilai yang sama pada masukan berlawanan tanda, dan beda antara simetri gambar dengan kebetulan bentuk yang mirip",
 "Kedalaman": "Pengenalan dilakukan pada parabola dan kurva nilai mutlak yang sudah dikenal, sedangkan uji aljabar ke-genap-an sebuah aturan tidak diulang karena sudah tuntas di buku prasyarat",
 "Istilah dan definisi": "Kurva simetris terhadap sumbu tegak adalah kurva yang berimpit dengan dirinya sendiri sesudah dicerminkan pada sumbu itu, sehingga tiap titik pada kurva mempunyai pasangan cermin dengan tinggi yang sama",
 "Notasi": "y = x² − 4 memberi nilai −3 pada x = −1 dan pada x = 1; nilai −4 pada x = 0; nilai 0 pada x = −2 dan pada x = 2; pasangan cerminnya (−1, −3) dan (1, −3)",
 "Persamaan atau metode": "pertama pilih beberapa masukan berlawanan tanda yaitu −2, −1, 1, dan 2, lalu hitung nilainya dengan y = x² − 4 sehingga y(−2) = 0, y(−1) = −3, y(1) = −3, dan y(2) = 0, kemudian bandingkan tiap pasangan dan catat bahwa tingginya selalu sama, selanjutnya nyatakan pasangan titiknya sebagai cermin terhadap sumbu tegak, dan simpulkan bahwa separuh kanan kurva menentukan separuh kirinya",
 "Asumsi dan batas": "Kurva yang diuji digambar pada selang yang simetris terhadap sumbu tegak, sedangkan uji aljabar sifat genap dan ganjil sebuah fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 14",
 "Contoh penerapan": "Contoh pertama menguji y = x² − 4 pada x dari −2 sampai 2 yang berlaku untuk x real dan menemukan pasangan nilai yang sama pada masukan berlawanan tanda; contoh kedua menguji y = x² + 3x pada x = −1 yang memberi −2 dan pada x = 1 yang memberi 4 yang berlaku untuk x real, sehingga kurva kedua dinyatakan tidak simetris terhadap sumbu tegak",
 "Kesalahan umum": "menyatakan sebuah kurva simetris hanya karena bentuknya tampak seimbang tanpa memeriksa satu pasangan titik pun; membandingkan nilai pada masukan yang tidak berlawanan tanda sehingga kesimpulan simetrinya tidak berdasar; menganggap titik terendah kurva otomatis terletak pada sumbu tegak tanpa memeriksa pasangan cerminnya",
 "Keterkaitan": "Sifat genap sebuah fungsi sebagai uji aljabar bagi simetri ini diberikan di Buku 01 Bab 14, sedangkan pencerminan terhadap sumbu tegak sebagai sebuah transformasi yang didefinisikan pada Bab 13 buku ini",
},
"B": {
 "Tujuan": "Melatih mengenali simetri terhadap titik asal, yaitu keadaan ketika kurva yang diputar setengah putaran mengelilingi titik asal berimpit dengan kurva semula sehingga tanda masukan dan keluaran sama-sama berbalik",
 "Cakupan": "Uji putar pada gambar terhadap titik asal, pasangan titik yang berlawanan tanda pada kedua koordinatnya, syarat nilai berlawanan pada masukan berlawanan, dan bedanya dengan simetri terhadap sumbu tegak",
 "Kedalaman": "Pengenalan dilakukan pada kurva pangkat tiga dan garis lurus lewat titik asal, sedangkan akibat simetri titik asal pada integral atau luas tidak dibicarakan sama sekali di buku ini",
 "Istilah dan definisi": "Kurva simetris terhadap titik asal adalah kurva yang berimpit dengan dirinya sesudah diputar 180 derajat mengelilingi titik asal, sehingga tiap titik (x, y) pada kurva disertai titik (−x, −y) yang juga pada kurva",
 "Notasi": "y = x³ memberi −8 pada x = −2, −1 pada x = −1, 0 pada x = 0, 1 pada x = 1, dan 8 pada x = 2; pasangan berlawanan tandanya (−2, −8) dan (2, 8)",
 "Persamaan atau metode": "pertama hitung nilai pada masukan berlawanan tanda dengan y = x³ yaitu y(−2) = −8, y(−1) = −1, y(1) = 1, dan y(2) = 8, lalu periksa bahwa tiap nilai berbalik tanda bersamaan dengan baliknya tanda masukan, kemudian nyatakan pasangan titiknya sebagai pasangan putar terhadap titik asal, selanjutnya bedakan hasilnya dengan uji sumbu tegak yang menuntut tinggi yang sama, dan simpulkan jenis simetri yang dimiliki kurva itu",
 "Asumsi dan batas": "Kurva yang diuji melalui titik asal dan digambar pada selang yang simetris, sedangkan uji aljabar sifat ganjil sebuah fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 14",
 "Contoh penerapan": "Contoh pertama menguji y = x³ pada x dari −2 sampai 2 yang berlaku untuk x real dan menemukan nilai yang berbalik tanda pada masukan berlawanan; contoh kedua menguji y = x³ + 1 pada x = −1 yang memberi 0 dan pada x = 1 yang memberi 2 yang berlaku untuk x real, sehingga pergeseran tegak sebesar 1 itu merusak simetri terhadap titik asal",
 "Kesalahan umum": "menyamakan simetri titik asal dengan simetri sumbu tegak karena keduanya memakai masukan berlawanan tanda; memeriksa balik tanda masukan saja tanpa memeriksa balik tanda keluarannya; menyatakan kurva yang tidak melalui titik asal tetap dapat simetris terhadap titik asal tanpa memeriksa pasangan titiknya",
 "Keterkaitan": "Sifat ganjil sebuah fungsi sebagai uji aljabar bagi simetri ini diberikan di Buku 01 Bab 14, sedangkan nilai mutlak pada masukan yang melipat kurva ke satu sisi yang didefinisikan pada Bab 13 buku ini",
},
"C": {
 "Tujuan": "Menghemat pekerjaan melukis dengan menggambar separuh kurva saja lalu memperoleh separuh lainnya dari simetri yang sudah dikenali, lengkap dengan pemeriksaan satu titik cermin sebagai penguji kebenaran lipatan itu",
 "Cakupan": "Pemilihan separuh yang digambar lebih dulu, langkah mencerminkan titik demi titik terhadap sumbu simetrinya, penandaan titik pada sumbu simetri yang tidak berpindah, dan pemeriksaan silang satu titik hasil cerminan",
 "Kedalaman": "Pelukisan dikerjakan pada kurva yang simetrinya sudah dipastikan oleh dua subbab sebelumnya, dan separuh yang digambar berasal dari tabel kecil berisi empat sampai lima titik",
 "Istilah dan definisi": "Separuh kurva adalah bagian kurva pada satu sisi sumbu simetri, dan separuh cerminnya adalah bayangan bagian itu pada sisi lain, sehingga kurva utuh adalah gabungan separuh asal, separuh cermin, dan titik pada sumbunya",
 "Notasi": "separuh kanan y = x² − 4 pada 0 ≤ x ≤ 2 memuat (0, −4), (1, −3), dan (2, 0); cerminnya memuat (−1, −3) dan (−2, 0); titik (0, −4) terletak pada sumbu simetri",
 "Persamaan atau metode": "pertama hitung separuh kanan pada x = 0, 1, dan 2 sehingga diperoleh −4, −3, dan 0, lalu cerminkan tiap titik dengan membalik tanda koordinat pertamanya sehingga (1, −3) menjadi (−1, −3) dan (2, 0) menjadi (−2, 0), kemudian gambar kedua separuh dalam satu bidang, selanjutnya uji satu titik cermin dengan aturan asalnya yaitu (−1)² − 4 = −3, dan simpulkan bahwa kurva utuh diperoleh tanpa menghitung separuh kiri",
 "Asumsi dan batas": "Simetri kurva sudah dipastikan lebih dulu dan sumbu simetrinya adalah sumbu tegak, sedangkan melukis kurva yang sumbu simetrinya bukan sumbu tegak tidak dibahas di sini karena tuntas di: Subbab E di bab ini pada kasus batas garis tegak lain",
 "Contoh penerapan": "Contoh pertama melukis y = x² − 4 pada selang −2 sampai 2 yang berlaku untuk x real dari separuh kanan (0, −4), (1, −3), dan (2, 0) beserta cerminnya; contoh kedua melukis y = |x| − 1 pada selang −3 sampai 3 yang berlaku untuk x real dari separuh kanan (0, −1), (1, 0), dan (3, 2) beserta cerminnya (−3, 2)",
 "Kesalahan umum": "mencerminkan titik dengan membalik tanda koordinat keduanya sehingga hasilnya adalah cermin titik asal dan bukan cermin sumbu tegak; menggambar ulang separuh kiri dari tabel baru padahal simetrinya sudah memberi separuh itu secara cuma-cuma; melupakan titik yang terletak pada sumbu simetri sehingga kurva tampak terputus di tengah",
 "Keterkaitan": "Simetri terhadap sumbu tegak yang menjadi dasar pelukisan ini dikerjakan di Subbab A di bab ini, sedangkan bentuk parabola beserta titik baliknya yang menjadi contoh utama pelukisan diberikan di Buku 01 Bab 8",
},
"D": {
 "Tujuan": "Melatih membaca sebuah grafik tangga dari tinggi tiap anak tangganya dan letak lompatan di antara anak tangga itu, termasuk menentukan nilai pada masukan yang tepat berada pada sebuah lompatan",
 "Cakupan": "Pembacaan tinggi anak tangga sebagai nilai fungsi pada satu selang satuan, letak lompatan pada bilangan bulat, keikutsertaan ujung kiri tiap anak tangga, dan penulisan domain serta range yang terbaca dari bentuk tangganya",
 "Kedalaman": "Grafik tangga yang dibaca berasal dari fungsi lantai pada selang terbatas, sedangkan fungsi langit-langit dan pembulatan ke bulat terdekat hanya disebut sebagai pembanding bentuk tanpa digambar ulang",
 "Istilah dan definisi": "Anak tangga adalah ruas datar sebuah grafik tangga yang tingginya tetap pada satu selang, sedangkan lompatan adalah kenaikan tegak yang terjadi tepat pada batas selang itu dan bukan bagian dari grafiknya",
 "Notasi": "anak tangga y = 0 pada 0 ≤ x < 1; y = 1 pada 1 ≤ x < 2; y = 2 pada 2 ≤ x < 3; tinggi pada x = 1,5 adalah 1; nilai pada x = 2 adalah 2 dan bukan 1",
 "Persamaan atau metode": "pertama baca tinggi anak tangga yang memuat masukan yang ditanyakan sehingga x = 1,5 memberi tinggi 1, lalu periksa keikutsertaan ujung kiri anak tangga berikutnya sehingga x = 2 memberi nilai 2, kemudian daftar seluruh tinggi yang muncul pada selang gambar yaitu 0, 1, dan 2 sebagai range terbaca, selanjutnya nyatakan domainnya sebagai selang gambar yang utuh, dan simpulkan bahwa range sebuah grafik tangga berupa himpunan bilangan bulat terpisah",
 "Asumsi dan batas": "Grafik tangga yang dibaca mempunyai anak tangga berlebar sama dan lompatan sebesar satu satuan, sedangkan penentuan aturan lantai dari sebuah gambar tangga tidak dibahas di sini karena tuntas di: Bab 5 buku ini pada fungsi lantai",
 "Contoh penerapan": "Contoh pertama membaca grafik lantai pada selang 0 sampai 3 yang berlaku untuk x real dan menyatakan nilai 1 pada x = 1,5 serta nilai 2 pada x = 2; contoh kedua membaca tarif parkir bertingkat 4000 untuk jam pertama dan naik 4000 tiap jam berikutnya yang berlaku untuk lama parkir positif, sehingga lama 2,5 jam terbaca pada anak tangga ketiga yaitu 12000",
 "Kesalahan umum": "membaca nilai pada sebuah lompatan dari anak tangga sebelah kiri padahal ujung kirinya yang penuh adalah anak tangga sebelah kanan; menganggap ruas tegak penghubung dua anak tangga sebagai bagian grafik sehingga satu masukan tampak mempunyai banyak nilai; menyatakan range grafik tangga sebagai sebuah selang menerus padahal yang tercapai hanya bilangan bulat tertentu",
 "Keterkaitan": "Fungsi lantai sebagai aturan sepotong dengan tak hingga bagian dikerjakan di Bab 5 buku ini, sedangkan pengertian range sebagai himpunan nilai yang tercapai diberikan di Buku 01 Bab 11",
},
"E": {
 "Tujuan": "Menguji batas alat simetri dengan menghadirkan kurva yang simetris terhadap sebuah garis tegak yang bukan sumbu koordinat, sehingga sumbu lipatnya wajib dicari dari pasangan titiknya dan bukan dibaca dari sumbu yang tersedia",
 "Cakupan": "Penentuan garis lipat dari titik tengah pasangan titik yang tingginya sama, pencerminan terhadap garis tegak x sama dengan sebuah konstanta, akibatnya pada separuh kurva yang digambar, dan syarat dua titik cukup untuk menebak garis lipatnya",
 "Kedalaman": "Garis lipat yang dibahas berbentuk x sama dengan bilangan bulat atau setengah bulat, dan penentuan garis lipat dari rumus kuadrat lewat melengkapkan kuadrat tidak dikerjakan di subbab ini",
 "Istilah dan definisi": "Garis lipat sebuah kurva adalah garis tegak tempat kurva berimpit dengan cerminnya, dan garis itu adalah garis bagi tegak lurus bagi ruas yang menghubungkan dua titik cermin mana pun pada kurva",
 "Notasi": "y = (x − 2)² memberi 4 pada x = 0, 1 pada x = 1, 0 pada x = 2, 1 pada x = 3, dan 4 pada x = 4; garis lipatnya x = 2; pasangan cerminnya (1, 1) dan (3, 1)",
 "Persamaan atau metode": "pertama cari dua titik yang tingginya sama yaitu (1, 1) dan (3, 1), lalu ambil titik tengah masukan keduanya sehingga (1 + 3) dibagi 2 = 2 dan garis lipatnya adalah x = 2, kemudian cerminkan titik (4, 4) terhadap garis itu menjadi (0, 4), selanjutnya uji hasil cermin dengan aturannya yaitu (0 − 2)² = 4, dan simpulkan bahwa sumbu lipat sebuah kurva tidak harus berimpit dengan sumbu koordinat",
 "Asumsi dan batas": "Kurva yang dibahas mempunyai tepat satu garis lipat tegak, sedangkan simetri sebuah kurva terhadap garis miring tidak dibahas di sini karena tuntas di: Buku 01 Bab 9 pada kurva irisan kerucut",
 "Contoh penerapan": "Contoh pertama menentukan garis lipat y = (x − 2)² dari pasangan (1, 1) dan (3, 1) yang berlaku untuk x real sehingga garisnya adalah x = 2; contoh kedua menentukan garis lipat kurva bertitik terendah (5, −1) yang berlaku untuk masukan di sekitar 5 dan memperoleh x = 5 lalu memeriksa pasangan (4, 0) dan (6, 0)",
 "Kesalahan umum": "menganggap setiap parabola simetris terhadap sumbu tegak koordinat sehingga separuh cerminnya dilukis pada tempat yang salah; menentukan garis lipat dari satu titik saja padahal satu titik tidak menentukan cermin mana pun; mencerminkan titik terhadap garis lipat dengan membalik tanda koordinat pertama tanpa mengukur jaraknya ke garis itu",
 "Keterkaitan": "Pergeseran mendatar yang menjelaskan mengapa garis lipat parabola berpindah dari sumbu tegak yang didefinisikan pada Bab 8 buku ini, sedangkan bentuk parabola beserta titik baliknya diberikan di Buku 01 Bab 8",
},
},
}
