# -*- coding: utf-8 -*-
"""Field Brief Buku 02 Bab 15-16 - 100 field.

Judul dari INDEKS_B02_RANCANGAN_EKSEKUTOR.md Bagian 4 (blok sha256 2590c6e2...).

ANGKA dihitung python3 2026-10-17:
  Bab 15: parabola bertitik terendah (2, -1) dengan nilai 7 pada x = 0 memberi
    a = 2 sehingga y = 2(x - 2)^2 - 1, yang memberi 1 pada x = 1 dan x = 3;
    pengujian pada titik yang tidak dipakai memakai x = 4 yang memberi 7.
  Bab 16: f(x) = x dan g(x) = x^2 pada x = 2 memberi jumlah 6 dan kali 8;
    (x - 1)(x + 1) = x^2 - 1 memberi 8 pada x = 3 dan 0 pada x = -1 serta x = 1;
    hasil kali dua kurva yang keduanya menuju nol dibaca dari tanda keduanya.

ANGGARAN R1: Bab 15 satu maju (15E ke Bab 21 buku ini, berfrasa); Bab 16 satu
maju (16E ke Bab 20 buku ini, berfrasa). K-1: tiap Keterkaitan tepat dua rujukan.
"""

BRIEF = {
15: {
"A": {
 "Tujuan": "Melatih memilih fungsi dasar yang bentuknya paling cocok dengan bentuk keseluruhan sebuah gambar, yaitu keputusan pertama dalam menyusun persamaan dari grafik sebelum konstanta transformasi apa pun dibaca",
 "Cakupan": "Daftar bentuk dasar yang tersedia yaitu garis, parabola, nilai mutlak, akar, dan gelombang, ciri pembeda tiap bentuk dari siluetnya, dan penolakan bentuk dasar yang ujung-ujungnya tidak sesuai dengan gambar",
 "Kedalaman": "Pemilihan dilakukan dari siluet gambar tanpa titik bertanda, sedangkan gambar yang siluetnya dapat ditiru dua bentuk dasar dinyatakan memerlukan titik kunci pada subbab berikutnya",
 "Istilah dan definisi": "Fungsi dasar adalah aturan baku yang gambarnya dikenal bentuknya, dan memilih fungsi dasar berarti menentukan keluarga bentuk yang akan ditransformasikan sampai berimpit dengan gambar yang diberikan",
 "Notasi": "gambar bertitik terendah (2, −1) dan melalui (0, 7) dikenali sebagai parabola; gambar bertitik sudut (−1, 3) dikenali sebagai nilai mutlak; gambar bertitik awal (4, 0) yang naik melambat dikenali sebagai akar; ketiganya dibedakan dari siluetnya",
 "Persamaan atau metode": "pertama amati siluet gambar dan catat ciri utamanya misalnya satu titik terendah dengan dua cabang yang simetris, lalu cocokkan ciri itu dengan daftar bentuk dasar sehingga terpilih parabola y = x², kemudian tolak dua calon lain yaitu nilai mutlak karena cabangnya lurus dan akar karena tidak simetris, selanjutnya tandai titik kuncinya yaitu (2, −1), dan simpulkan fungsi dasar yang akan ditransformasikan",
 "Asumsi dan batas": "Gambar yang dibaca adalah gambar satu fungsi dasar yang ditransformasikan, sedangkan perilaku ujung kurva polinomial beserta multiplisitas akarnya tidak dibahas di sini karena tuntas di: Buku 01 Bab 20",
 "Contoh penerapan": "Contoh pertama memilih parabola untuk gambar bertitik terendah (2, −1) yang berlaku untuk x real karena kedua cabangnya lengkung dan simetris; contoh kedua memilih nilai mutlak untuk gambar bertitik sudut (−1, 3) yang berlaku untuk x real karena kedua cabangnya garis lurus yang bertemu patah",
 "Kesalahan umum": "memilih fungsi dasar dari satu titik yang tampak tanpa memeriksa bentuk kedua cabangnya; mempertahankan parabola untuk gambar yang cabangnya lurus karena titik terendahnya kebetulan sama; memilih bentuk dasar yang ujung-ujungnya naik padahal gambar yang diberikan kedua ujungnya turun",
 "Keterkaitan": "Mengenali fungsi dasar di dalam sebuah rumus majemuk yang didefinisikan pada Bab 19 buku ini dari arah yang berlawanan, sedangkan bentuk parabola beserta titik baliknya diberikan di Buku 01 Bab 8",
},
"B": {
 "Tujuan": "Menetapkan titik kunci sebagai penentu besar tiap transformasi, yaitu titik terendah, titik sudut, titik awal, dan titik potong yang letaknya pada gambar memberi langsung kedua pergeseran dan petunjuk skalanya",
 "Cakupan": "Pembacaan kedua pergeseran dari perpindahan titik kunci terhadap titik kunci fungsi dasar, pembacaan skala dari satu titik biasa sesudah titik kuncinya ditempatkan, dan kebutuhan sedikitnya dua titik terbaca untuk menentukan tiga konstanta",
 "Kedalaman": "Titik kunci yang dibaca berkoordinat bulat atau setengah, sedangkan titik kunci yang tidak bertanda dibaca dengan kalibrasi sumbu dan ketelitiannya dinyatakan sebagai perkiraan",
 "Istilah dan definisi": "Titik kunci adalah titik pada gambar yang padanannya pada fungsi dasar diketahui pasti, sehingga perpindahan titik itu mengukur pergeseran dan ketinggiannya sesudah ditempatkan mengukur skala",
 "Notasi": "gambar bertitik terendah (2, −1) memberi pergeseran kanan 2 dan turun 1 dari titik dasar (0, 0); titik (0, 7) memberi skala dari 7 − (−1) = 8 dibagi nilai dasar 4 = 2; titik (4, 7) menjadi penguji cadangan",
 "Persamaan atau metode": "pertama baca titik terendah gambar yaitu (2, −1) dan bandingkan dengan titik terendah dasar (0, 0) sehingga pergeserannya kanan 2 dan turun 1, lalu ambil titik biasa (0, 7) dan hitung ketinggiannya di atas titik terendah yaitu 8, kemudian bagi dengan nilai fungsi dasar pada masukan yang sudah digeser yaitu (0 − 2)² = 4 sehingga skalanya 2, selanjutnya tuliskan calon aturannya, dan simpulkan bahwa tiga konstanta ditentukan oleh dua titik",
 "Asumsi dan batas": "Gambar mempunyai titik kunci yang terlihat jelas dan satu titik biasa yang bertanda, sedangkan pembacaan skala sebuah sumbu dari dua titik bertanda tidak dibahas di sini karena tuntas di: Bab 2 buku ini pada kalibrasi pembacaan grafik",
 "Contoh penerapan": "Contoh pertama menentukan pergeseran kanan 2 dan turun 1 serta skala 2 yang berlaku untuk x real dari titik (2, −1) dan (0, 7); contoh kedua menentukan pergeseran kiri 1 dan naik 3 serta skala 2 yang berlaku untuk x real dari titik sudut (−1, 3) dan titik (1, 7) pada gambar nilai mutlak",
 "Kesalahan umum": "menentukan skala dari ketinggian mutlak sebuah titik tanpa mengurangkan ketinggian titik kuncinya; memakai titik kunci kedua yang sebenarnya menyimpan informasi yang sama sehingga skalanya tetap tidak tentu; membaca pergeseran mendatar dari titik potong sumbu yang sudah ikut berpindah karena skala",
 "Keterkaitan": "Titik kunci sebagai penentu besar tiap transformasi pada sebuah gelombang dikerjakan di Bab 14 buku ini, sedangkan titik balik sebuah parabola beserta cara menemukannya dari rumus diberikan di Buku 01 Bab 8",
},
"C": {
 "Tujuan": "Melatih menyusun sebuah aturan lengkap dari fungsi dasar dan transformasinya, yaitu menuliskan bentuk gabungan yang huruf-hurufnya sudah terisi oleh bacaan titik kunci lalu menyatakannya sebagai jawaban yang siap diuji",
 "Cakupan": "Penulisan bentuk a kali fungsi dasar dari masukan kurang c ditambah d, urutan mengisi keempat huruf dari bacaan gambar, tanda negatif untuk pencerminan, dan penulisan domain hasil dari titik awal atau lubang yang tampak",
 "Kedalaman": "Aturan yang disusun memuat sampai tiga transformasi, sedangkan aturan yang memerlukan skala mendatar pada gambar bukan gelombang dinyatakan dengan faktor pada masukan secara eksplisit",
 "Istilah dan definisi": "Aturan hasil susunan adalah bentuk gabungan yang seluruh konstantanya sudah ditentukan dari gambar, dan aturan itu merupakan dugaan terbaik sampai ia diuji pada titik yang tidak dipakai saat menyusunnya",
 "Notasi": "dari titik terendah (2, −1) dan skala 2 tersusun y = 2(x − 2)² − 1; nilainya 7 pada x = 0, 1 pada x = 1, 1 pada x = 3, dan 7 pada x = 4; fungsi dasarnya x² dengan a = 2, c = 2, dan d = −1",
 "Persamaan atau metode": "pertama tuliskan kerangka bentuknya yaitu y = a(x − c)² + d untuk fungsi dasar parabola, lalu isi c = 2 dan d = −1 dari titik terendah (2, −1), kemudian isi a = 2 dari titik (0, 7) dengan hitungan (7 + 1) dibagi (0 − 2)² = 2, selanjutnya tuliskan aturan lengkapnya y = 2(x − 2)² − 1, dan simpulkan dengan memeriksa nilai 1 pada x = 1 dan x = 3",
 "Asumsi dan batas": "Fungsi dasar dan ketiga konstanta sudah terbaca dari dua subbab sebelumnya, sedangkan menguji aturan yang diperoleh pada titik yang tidak dipakai tidak dibahas di sini karena tuntas di: Subbab D di bab ini",
 "Contoh penerapan": "Contoh pertama menyusun y = 2(x − 2)² − 1 yang berlaku untuk x real dari parabola bertitik terendah (2, −1) dan titik (0, 7); contoh kedua menyusun y = 2|x + 1| + 3 yang berlaku untuk x real dari gambar nilai mutlak bertitik sudut (−1, 3) dan titik (1, 7) lalu memeriksa nilai 5 pada x = 0",
 "Kesalahan umum": "menuliskan pergeseran mendatar dengan tanda yang searah dengan perpindahan titik kuncinya; menempatkan skala di dalam kurung masukan padahal yang terbaca adalah skala pada keluaran; berhenti pada kerangka bentuk tanpa mengisi seluruh hurufnya sehingga aturan belum dapat diuji",
 "Keterkaitan": "Urutan baku penerapan beberapa transformasi sekaligus dikerjakan di Bab 11 buku ini, sedangkan bentuk umum parabola dalam kedudukan titik terendahnya diberikan di Buku 01 Bab 8",
},
"D": {
 "Tujuan": "Menegaskan bahwa aturan yang disusun dari sebuah gambar wajib diuji pada titik yang tidak dipakai saat menyusunnya, karena dua titik yang dipakai selalu cocok dengan aturan yang memang dibangun dari kedua titik itu",
 "Cakupan": "Pemilihan titik penguji ketiga yang tidak ikut menentukan konstanta, perhitungan nilai aturan pada titik itu, pembandingan dengan gambar, dan keputusan menerima, memperbaiki skala, atau mengganti fungsi dasar bila pengujian gagal",
 "Kedalaman": "Pengujian dilakukan pada satu atau dua titik tambahan yang bertanda jelas, sedangkan kegagalan pengujian yang berasal dari ketelitian bacaan gambar dibedakan dari kegagalan karena fungsi dasar yang salah",
 "Istilah dan definisi": "Titik penguji adalah titik pada gambar yang tidak dipakai untuk menentukan konstanta aturan, dan pengujian lulus bila nilai aturan pada titik itu sama dengan ketinggian gambar di titik tersebut",
 "Notasi": "aturan y = 2(x − 2)² − 1 disusun dari (2, −1) dan (0, 7); titik penguji (4, 7) memberi 2(4 − 2)² − 1 = 7 yang cocok; titik penguji (1, 1) memberi 2(1) − 1 = 1 yang juga cocok; calon penolak y = (x − 2)² − 1 memberi 3 pada x = 4",
 "Persamaan atau metode": "pertama pilih titik pada gambar yang belum dipakai yaitu (4, 7), lalu hitung nilai aturan tersusun di sana sehingga 2(4 − 2)² − 1 = 7, kemudian bandingkan dengan ketinggian gambar pada masukan yang sama yaitu 7, selanjutnya ulangi pada titik (1, 1) sebagai penguji kedua, dan simpulkan bahwa aturan diterima karena kedua pengujian cocok tanpa mengubah konstanta",
 "Asumsi dan batas": "Gambar memuat titik ketiga yang terbaca dengan pasti, sedangkan gambar yang hanya memuat dua titik terbaca dinyatakan belum dapat diuji dan aturannya berstatus dugaan di subbab ini tanpa delegasi ke bab lain karena tidak ada materi yang didelegasikan",
 "Contoh penerapan": "Contoh pertama menguji y = 2(x − 2)² − 1 yang berlaku untuk x real pada titik (4, 7) dan memperoleh nilai 7 yang sama dengan gambar; contoh kedua menguji y = 2|x + 1| + 3 yang berlaku untuk x real pada titik (2, 9) dan memperoleh 2(3) + 3 = 9 yang cocok dengan gambar nilai mutlaknya",
 "Kesalahan umum": "menguji aturan pada titik yang dipakai menyusunnya lalu menyatakan aturan itu terbukti benar; mengganti konstanta sesudah pengujian gagal tanpa memeriksa apakah fungsi dasarnya yang salah; memakai titik penguji yang letaknya dibaca kira-kira lalu menolak aturan yang sebenarnya benar",
 "Keterkaitan": "Menyusun sebuah aturan dari fungsi dasar dan transformasinya dikerjakan di Subbab C di bab ini, sedangkan galat penyederhanaan yang mengubah bentuk sebuah grafik diberikan di Buku 01 Bab 7",
},
"E": {
 "Tujuan": "Menghadirkan dua aturan berbeda yang gambarnya sama pada sebuah selang terbatas, sehingga persamaan yang disusun dari gambar hanya sah pada selang tempat gambar itu diberikan dan tidak boleh diperpanjang tanpa keterangan",
 "Cakupan": "Satu gambar pada selang tertutup yang ditiru oleh parabola dan oleh aturan sepotong, nilai kedua aturan yang mulai berbeda di luar selang, kewajiban menuliskan selang bersama aturan hasil, dan gambar yang terpotong sebagai keterangan yang hilang",
 "Kedalaman": "Kesamaan pada selang ditunjukkan dengan membandingkan nilai pada tiga titik di dalam selang dan satu titik di luarnya, sedangkan pembuktian kesamaan pada seluruh selang dinyatakan dari bentuk ruasnya",
 "Istilah dan definisi": "Dua aturan disebut sama pada sebuah selang bila keduanya memberi nilai yang sama untuk setiap masukan pada selang itu, dan kesamaan itu tidak mengatakan apa pun tentang nilai keduanya di luar selang tersebut",
 "Notasi": "pada 0 ≤ x ≤ 2 aturan y = 2(x − 2)² − 1 memberi 7, 1, 1 untuk x = 0, 1, 2; aturan sepotong yang datar pada ujungnya memberi nilai yang sama pada ketiga titik itu tetapi memberi 1 pada x = 4 padahal aturan pertama memberi 7; selisih di luar selang adalah 6",
 "Persamaan atau metode": "pertama hitung aturan pertama pada tiga titik di dalam selang yaitu 7 pada x = 0, 1 pada x = 1, dan 1 pada x = 2, lalu hitung aturan peniru pada ketiga titik yang sama dan catat kesamaannya, kemudian hitung keduanya pada x = 4 di luar selang sehingga diperoleh 7 melawan 1, selanjutnya tuliskan selang keberlakuan bersama aturan yang dipilih, dan simpulkan bahwa gambar terpotong tidak menentukan aturan di luar potongannya",
 "Asumsi dan batas": "Selang gambar dinyatakan atau terbaca dari ujung gambar yang terpotong, sedangkan kecocokan bentuk pada sebaran titik pengamatan beserta batas keberlakuannya tidak dibahas di sini karena tuntas di: Bab 21 buku ini yang didefinisikan pada bab pencocokan bentuk grafik pada sebaran titik",
 "Contoh penerapan": "Contoh pertama membandingkan y = 2(x − 2)² − 1 dengan aturan peniru yang datar yang berlaku untuk 0 ≤ x ≤ 2 dan menunjukkan keduanya sama di dalam selang tetapi berbeda 6 satuan pada x = 4; contoh kedua membandingkan dua aturan gelombang yang berimpit pada satu periode yang berlaku untuk 0 ≤ x ≤ 6 tetapi berbeda pada periode berikutnya karena periodenya tidak sama",
 "Kesalahan umum": "memperpanjang aturan hasil susunan ke luar selang gambar tanpa menuliskan batas keberlakuannya; menyatakan dua aturan sama karena gambarnya berimpit pada gambar yang terpotong; memilih aturan yang lebih rumit tanpa alasan padahal gambar yang tersedia tidak membedakan keduanya",
 "Keterkaitan": "Pencocokan bentuk grafik pada sebaran titik pengamatan yang didefinisikan pada Bab 21 buku ini menjadi lanjutan keadaan gambar terpotong ini, sedangkan penulisan sebuah aturan sepotong yang dapat meniru gambar pada satu selang diberikan di Buku 01 Bab 18",
},
},
16: {
"A": {
 "Tujuan": "Melatih menjumlahkan tinggi dua kurva pada tiap masukan yang sama langsung dari kedua grafiknya, sehingga sketsa kurva jumlah diperoleh dengan menambahkan ketinggian titik demi titik tanpa menurunkan rumus apa pun",
 "Cakupan": "Pembacaan dua ketinggian pada satu garis tegak yang sama, penjumlahan bertanda dengan memperhatikan kurva yang berada di bawah sumbu, titik tempat jumlahnya nol karena kedua tinggi berlawanan, dan sketsa hasil dari lima sampai enam masukan",
 "Kedalaman": "Penjumlahan dibaca pada pasangan garis dan parabola dengan ketinggian bulat, sedangkan kurva jumlah yang memerlukan banyak titik karena bentuknya berbelok dinyatakan cukup disketsa dari titik tempat kedua kurva berpotongan",
 "Istilah dan definisi": "Kurva jumlah adalah kurva yang ketinggiannya pada tiap masukan sama dengan jumlah ketinggian kedua kurva penyusun pada masukan itu, dan kurva itu hanya ada pada masukan yang termasuk domain kedua penyusunnya",
 "Notasi": "f(x) = x dan g(x) = x² pada x = 2 memberi 2 dan 4 sehingga jumlahnya 6; pada x = 0 memberi 0 dan 0 sehingga jumlahnya 0; pada x = −1 memberi −1 dan 1 sehingga jumlahnya 0; titik sketsa jumlahnya (2, 6), (0, 0), dan (−1, 0)",
 "Persamaan atau metode": "pertama tarik garis tegak pada masukan yang dipilih misalnya x = 2, lalu baca ketinggian kedua kurva di sana yaitu 2 dan 4, kemudian jumlahkan dengan tandanya sehingga 2 + 4 = 6 dan catat titik (2, 6), selanjutnya ulangi pada x = −1 yang memberi −1 + 1 = 0 dan pada x = 0 yang memberi 0, dan simpulkan bahwa kurva jumlah melewati ketiga titik itu",
 "Asumsi dan batas": "Kedua kurva digambar pada bidang dan skala yang sama, sedangkan operasi aljabar fungsi beserta dekomposisinya secara simbolik tidak dibahas di sini karena tuntas di: Buku 01 Bab 13",
 "Contoh penerapan": "Contoh pertama menjumlahkan f(x) = x dan g(x) = x² pada x = 2 yang berlaku untuk x real dan memperoleh ketinggian 6; contoh kedua menjumlahkan kurva yang tingginya 5 dengan kurva yang tingginya −2 pada masukan yang sama yang berlaku untuk masukan pada irisan domain keduanya dan memperoleh ketinggian 3",
 "Kesalahan umum": "menjumlahkan ketinggian dua kurva yang dibaca pada dua masukan yang berbeda; mengabaikan tanda ketinggian kurva yang berada di bawah sumbu sehingga jumlahnya terlalu besar; menggambar kurva jumlah pada masukan yang hanya termasuk domain salah satu penyusunnya",
 "Keterkaitan": "Komposisi fungsi sebagai operasi dua tahap yang berbeda dari penjumlahan titik demi titik dikerjakan di Bab 12 buku ini, sedangkan operasi aljabar pada dua fungsi beserta domain irisannya diberikan di Buku 01 Bab 13",
},
"B": {
 "Tujuan": "Melatih mengalikan tinggi dua kurva pada tiap masukan yang sama dan mengenali titik tempat hasil kalinya nol, yaitu tepat pada masukan tempat sedikitnya satu kurva penyusun menyentuh sumbu masukan",
 "Cakupan": "Perkalian dua ketinggian bertanda beserta tanda hasilnya, titik nol hasil kali dari akar kedua penyusun, perubahan tanda hasil kali di antara dua akar yang berurutan, dan sketsa hasil kali dari titik-titik yang terbaca",
 "Kedalaman": "Hasil kali dibaca pada pasangan dua garis yang akarnya berbeda, sedangkan hasil kali yang kedua penyusunnya lengkung dinyatakan bentuknya dari tanda dan titik nolnya tanpa ketinggian yang teliti",
 "Istilah dan definisi": "Kurva hasil kali adalah kurva yang ketinggiannya pada tiap masukan sama dengan hasil kali ketinggian kedua kurva penyusun pada masukan itu, dan kurva itu bernilai nol tepat pada masukan yang membuat salah satu penyusunnya nol",
 "Notasi": "(x − 1)(x + 1) = x² − 1 memberi 8 pada x = 3, 0 pada x = −1 dan x = 1, serta −1 pada x = 0; tanda hasilnya negatif pada −1 < x < 1 dan positif di luar selang itu; titik sketsanya (3, 8), (0, −1), dan (1, 0)",
 "Persamaan atau metode": "pertama baca ketinggian kedua garis pada masukan yang dipilih yaitu pada x = 3 memberi 2 dan 4, lalu kalikan dengan tandanya sehingga 2 dikali 4 = 8, kemudian cari akar kedua penyusun yaitu x = 1 dan x = −1 sebagai titik nol hasil kali, selanjutnya tentukan tanda hasil kali pada x = 0 yaitu (negatif) dikali (positif) = negatif, dan simpulkan bahwa sketsa hasil kali turun ke bawah sumbu di antara kedua akar",
 "Asumsi dan batas": "Kedua kurva digambar pada skala yang sama dan akarnya terbaca dari titik potongnya dengan sumbu, sedangkan perkalian dua fungsi secara simbolik beserta pemfaktorannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 13",
 "Contoh penerapan": "Contoh pertama mengalikan garis x − 1 dan x + 1 pada x = 3 yang berlaku untuk x real dan memperoleh 8 dengan titik nol pada −1 dan 1; contoh kedua mengalikan kurva yang tingginya 3 dengan kurva yang tingginya −2 pada masukan yang sama yang berlaku untuk masukan pada irisan domain keduanya dan memperoleh ketinggian −6",
 "Kesalahan umum": "menjumlahkan akar kedua penyusun untuk memperoleh akar hasil kali padahal hasil kali nol bila salah satu faktornya nol; mengabaikan tanda kedua ketinggian sehingga hasil kali dua ketinggian negatif dinyatakan negatif; menggambar hasil kali sebagai garis lurus karena kedua penyusunnya masing-masing garis lurus",
 "Keterkaitan": "Menjumlahkan tinggi dua kurva pada tiap masukan yang sama dikerjakan di Subbab A di bab ini, sedangkan pemfaktoran sebuah bentuk kuadrat beserta akarnya diberikan di Buku 01 Bab 7",
},
"C": {
 "Tujuan": "Menetapkan domain hasil sebuah operasi grafik sebagai irisan domain kedua penyusunnya, karena sebuah jumlah atau hasil kali hanya terbaca pada masukan yang mempunyai ketinggian pada kedua kurva sekaligus",
 "Cakupan": "Pembacaan domain tiap penyusun dari ujung dan lubang gambarnya, pengambilan irisan kedua domain itu, masukan yang gugur karena hanya dilayani satu kurva, dan penulisan domain hasil dalam notasi selang",
 "Kedalaman": "Domain penyusun yang dibaca berupa selang dengan satu ujung terbuka dan satu titik yang dikecualikan, sedangkan penyelesaian pertidaksamaan untuk domain sebuah rumus operasi diserahkan kepada buku prasyarat",
 "Istilah dan definisi": "Irisan dua domain adalah himpunan masukan yang termasuk kedua domain itu sekaligus, dan domain hasil operasi adalah irisan tersebut karena di luar irisan itu salah satu ketinggian yang diperlukan tidak ada",
 "Notasi": "penyusun pertama berdomain x ≥ 0 dan penyusun kedua berdomain x ≤ 4 sehingga hasil operasinya berdomain 0 ≤ x ≤ 4; masukan 5 gugur; masukan −1 gugur; bila penyusun kedua berlubang pada x = 2 maka hasil operasi juga berlubang pada x = 2",
 "Persamaan atau metode": "pertama baca domain penyusun pertama dari gambarnya yaitu x ≥ 0, lalu baca domain penyusun kedua yaitu x ≤ 4, kemudian ambil masukan yang memenuhi keduanya sehingga diperoleh 0 ≤ x ≤ 4, selanjutnya uji masukan 5 dan −1 yang masing-masing hanya memenuhi satu syarat, dan simpulkan bahwa kedua masukan itu tidak mempunyai titik pada kurva hasil operasi",
 "Asumsi dan batas": "Domain tiap penyusun terbaca dari gambarnya tanpa rumus, sedangkan domain komposisi yang syaratnya berurutan dan bukan irisan sederhana tidak dibahas di sini karena tuntas di: Bab 12 buku ini pada komposisi fungsi",
 "Contoh penerapan": "Contoh pertama mengambil irisan domain kurva akar x ≥ 0 dengan kurva yang berujung pada x = 4 yang berlaku untuk 0 ≤ x ≤ 4 dan memperoleh lima masukan bulat yang terbaca; contoh kedua mengambil irisan domain kurva berlubang pada x = 2 dengan kurva garis penuh yang berlaku untuk x ≠ 2 dan menyatakan hasil operasinya ikut berlubang pada x = 2",
 "Kesalahan umum": "menuliskan domain hasil operasi sebagai gabungan domain kedua penyusun sehingga masukan yang hanya dilayani satu kurva ikut digambar; melupakan lubang salah satu penyusun karena kurva pasangannya menerus pada masukan itu; membaca domain dari rumus yang diingat dan bukan dari gambar yang diberikan",
 "Keterkaitan": "Domain komposisi dari irisan domain dan range kedua penyusunnya dikerjakan di Bab 12 buku ini dengan syarat yang berurutan, sedangkan pengertian domain sebuah pemetaan beserta notasinya diberikan di Buku 01 Bab 11",
},
"D": {
 "Tujuan": "Melatih membuat sketsa hasil sebuah operasi grafik tanpa menurunkan rumusnya, yaitu dengan memilih masukan yang menentukan bentuknya seperti akar, titik potong kedua kurva, dan ujung domain lalu menghubungkan titik-titik hasilnya",
 "Cakupan": "Pemilihan masukan kunci dari akar dan titik potong kedua penyusun, perhitungan ketinggian hasil pada masukan itu, penentuan tanda hasil di antara dua masukan kunci, dan pelukisan sketsa yang hanya menuntut bentuk dan bukan ketelitian ketinggian",
 "Kedalaman": "Sketsa dibuat dari empat sampai enam masukan kunci untuk jumlah dan hasil kali dua kurva sederhana, sedangkan sketsa yang memerlukan titik tertinggi hasil operasi dinyatakan perlu satu titik tambahan di antara dua akar",
 "Istilah dan definisi": "Sketsa hasil operasi adalah gambar kasar kurva jumlah atau kurva hasil kali yang benar pada titik nol, tanda, dan ujung domainnya, meskipun ketinggiannya di antara titik-titik itu hanya perkiraan",
 "Notasi": "untuk jumlah f(x) = x dan g(x) = x² titik kuncinya (0, 0), (−1, 0), dan (2, 6); untuk hasil kali (x − 1)(x + 1) titik kuncinya (−1, 0), (0, −1), (1, 0), dan (3, 8); tanda jumlah pada x = −2 adalah −2 + 4 = 2",
 "Persamaan atau metode": "pertama kumpulkan masukan kunci yaitu akar kedua penyusun dan titik potong keduanya misalnya −1, 0, dan 1 untuk hasil kali dua garis, lalu hitung ketinggian hasil pada tiap masukan kunci dengan (x − 1)(x + 1) = x² − 1 sehingga diperoleh 0 pada x = −1, −1 pada x = 0, dan 0 pada x = 1, kemudian tentukan tanda hasil pada selang di antaranya yaitu negatif pada −1 < x < 1, selanjutnya lukis sketsa yang melewati ketiga titik itu dan naik di luar kedua akar, dan simpulkan bahwa bentuk hasil operasi terbaca tanpa rumusnya",
 "Asumsi dan batas": "Kedua kurva penyusun digambar pada satu bidang dengan skala yang sama, sedangkan memeriksa sebuah sketsa dengan beberapa titik uji sesudah sketsa selesai tidak dibahas di sini karena tuntas di: Bab 19 buku ini yang didefinisikan pada bab sketsa gabungan dari rumus ke gambar",
 "Contoh penerapan": "Contoh pertama membuat sketsa jumlah f(x) = x dan g(x) = x² yang berlaku untuk x real dari titik (0, 0), (−1, 0), dan (2, 6); contoh kedua membuat sketsa hasil kali (x − 1)(x + 1) yang berlaku untuk x real dari titik (−1, 0), (0, −1), dan (3, 8) dengan arah naik pada kedua ujungnya",
 "Kesalahan umum": "memilih masukan berurutan berjarak sama dan bukan masukan kunci sehingga titik nol hasil operasi terlewat; menghubungkan titik hasil dengan ruas lurus padahal tanda hasil berubah di antara dua titik itu; menggambar sketsa hasil operasi melewati ujung domain irisan yang sudah ditentukan",
 "Keterkaitan": "Membuat sketsa hasil operasi tanpa rumus berpijak pada pembacaan domain irisan di Subbab C di bab ini, sedangkan operasi aljabar pada dua fungsi yang menjadi dasar hitungan titiknya diberikan di Buku 01 Bab 13",
},
"E": {
 "Tujuan": "Menguji hasil kali dua kurva yang keduanya menuju nol pada titik yang sama, yaitu keadaan ketika hasil kalinya jauh lebih kecil daripada masing-masing penyusunnya di dekat titik itu dan menyentuh sumbu dengan cara yang lebih rata",
 "Cakupan": "Perbandingan ketinggian hasil kali dengan ketinggian kedua penyusun di dekat akar bersamanya, tanda hasil kali pada kedua sisi akar bersama, kurva yang menyentuh sumbu tanpa memotongnya, dan pembedaan akar bersama dari akar tunggal salah satu penyusun",
 "Kedalaman": "Kedua penyusun dibaca sebagai garis yang melalui titik yang sama pada sumbu, sedangkan laju menuju nol dinyatakan dengan perbandingan angka dan bukan dengan limit",
 "Istilah dan definisi": "Akar bersama adalah masukan yang membuat kedua kurva penyusun bernilai nol sekaligus, dan di sekitar akar bersama itu hasil kalinya adalah hasil kali dua bilangan kecil sehingga nilainya jauh lebih kecil dari keduanya",
 "Notasi": "pada x = 1,1 kedua garis bernilai 0,1 dan 0,1 sehingga hasil kalinya 0,01; pada x = 0,9 keduanya −0,1 sehingga hasil kalinya 0,01 juga; hasil kali (x − 1)² memberi 1 pada x = 0 dan x = 2 serta 0 pada x = 1 dan tidak pernah negatif",
 "Persamaan atau metode": "pertama cari akar bersama kedua penyusun yaitu x = 1 untuk garis x − 1 dan garis yang sama, lalu baca ketinggian keduanya pada x = 1,1 yaitu 0,1 dan 0,1, kemudian kalikan sehingga diperoleh 0,01 yang sepuluh kali lebih kecil dari tiap penyusun, selanjutnya ulangi pada x = 0,9 yang memberi (−0,1) dikali (−0,1) = 0,01, dan simpulkan bahwa hasil kali menyentuh sumbu pada akar bersama tanpa berpindah tanda",
 "Asumsi dan batas": "Kedua penyusun melalui akar yang sama dan terbaca ketinggiannya di dekat akar itu, sedangkan pemakaian grafik sebagai alat periksa hasil numerik dan aljabar tidak dibahas di sini karena tuntas di: Bab 20 buku ini yang didefinisikan pada bab grafik sebagai alat periksa hasil",
 "Contoh penerapan": "Contoh pertama menghitung hasil kali dua garis yang sama-sama nol pada x = 1 yang berlaku untuk x real dan memperoleh 0,01 pada x = 1,1 serta pada x = 0,9; contoh kedua membandingkan hasil kali itu dengan hasil kali satu garis dan kurva yang tidak nol di sana yang berlaku untuk x real dan memperoleh perubahan tanda pada akar yang sama",
 "Kesalahan umum": "menyatakan hasil kali dua kurva yang menuju nol ikut menuju nol dengan kecepatan yang sama seperti penyusunnya; menggambar hasil kali memotong sumbu pada akar bersama padahal kedua faktornya berpindah tanda bersamaan; menganggap akar bersama tidak terlihat pada hasil kali karena tidak ada perpindahan tanda di sana",
 "Keterkaitan": "Grafik sebagai alat periksa hasil numerik dan aljabar yang didefinisikan pada Bab 20 buku ini menjadi tempat perilaku akar bersama ini dipakai memeriksa, sedangkan pemfaktoran sebuah bentuk kuadrat beserta akarnya diberikan di Buku 01 Bab 7",
},
},
}
