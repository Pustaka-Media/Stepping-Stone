# -*- coding: utf-8 -*-
"""bab02_c15.py — Bab 15 Buku 02: Membangun persamaan fungsi dari grafiknya."""

from _umum import bab, s

BAB = bab(
    "Membangun persamaan fungsi dari grafiknya",
    "Arah kerja bab ini terbalik dari menggambar, yaitu membaca sebuah gambar lalu menuliskan "
    "aturan yang menghasilkannya dengan memilih fungsi dasar beserta transformasinya, dan titik "
    "kunci gambar dipakai sebagai penentu besar tiap transformasi, dan aturan yang diperoleh "
    "wajib diuji pada titik yang tidak dipakai saat menyusunnya, dan dua aturan berbeda yang "
    "gambarnya sama pada sebuah selang terbatas dihadirkan untuk menegaskan bahwa persamaan dari "
    "gambar hanya sah pada selang tempat gambar itu diberikan. Perilaku grafik berupa akar, "
    "multiplisitas, dan ujung kurva tuntas di Buku 01 Bab 20.",
    s(
        "Memilih fungsi dasar dari bentuk keseluruhan sebuah gambar",
        "Melatih memilih fungsi dasar yang bentuknya paling cocok dengan bentuk keseluruhan sebuah "
        "gambar, yaitu keputusan pertama dalam menyusun persamaan dari grafik sebelum konstanta "
        "transformasi apa pun dibaca",
        [
            "Daftar bentuk dasar yang tersedia yaitu garis, parabola, nilai mutlak, akar, dan gelombang",
            "Ciri pembeda tiap bentuk dari siluetnya",
            "Penolakan bentuk dasar yang ujung-ujungnya tidak sesuai dengan gambar",
        ],
        "Fungsi dasar adalah aturan baku yang gambarnya dikenal bentuknya, dan memilih fungsi dasar "
        "berarti menentukan keluarga bentuk yang akan ditransformasikan sampai berimpit dengan gambar "
        "yang diberikan. gambar bertitik terendah (2, −1) dan melalui (0, 7) dikenali sebagai "
        "parabola; gambar bertitik sudut (−1, 3) dikenali sebagai nilai mutlak; gambar bertitik awal "
        "(4, 0) yang naik melambat dikenali sebagai akar; ketiganya dibedakan dari siluetnya.",
        "Pertama amati siluet gambar dan catat ciri utamanya misalnya satu titik terendah dengan dua "
        "cabang yang simetris, lalu cocokkan ciri itu dengan daftar bentuk dasar sehingga terpilih "
        "parabola y = x², kemudian tolak dua calon lain yaitu nilai mutlak karena cabangnya lurus dan "
        "akar karena tidak simetris, selanjutnya tandai titik kuncinya yaitu (2, −1), dan simpulkan "
        "fungsi dasar yang akan ditransformasikan",
        "Contoh: Contoh pertama memilih parabola untuk gambar bertitik terendah (2, −1) yang berlaku "
        "untuk x real karena kedua cabangnya lengkung dan simetris; contoh kedua memilih nilai mutlak "
        "untuk gambar bertitik sudut (−1, 3) yang berlaku untuk x real karena kedua cabangnya garis "
        "lurus yang bertemu patah. Latihan: pilih fungsi dasar untuk gambar yang berbentuk V dengan "
        "titik sudut (1, −2).",
        "Pemilihan dilakukan dari siluet gambar tanpa titik bertanda, sedangkan gambar yang siluetnya "
        "dapat ditiru dua bentuk dasar dinyatakan memerlukan titik kunci pada subbab berikutnya. "
        "Gambar yang dibaca adalah gambar satu fungsi dasar yang ditransformasikan, sedangkan "
        "perilaku ujung kurva polinomial beserta multiplisitas akarnya tidak dibahas di sini karena "
        "tuntas di: Buku 01 Bab 20.",
        "Mengenali fungsi dasar di dalam sebuah rumus majemuk yang didefinisikan pada Bab 19 buku ini "
        "dari arah yang berlawanan, sedangkan bentuk parabola beserta titik baliknya diberikan di "
        "Buku 01 Bab 9",
        "Memilih fungsi dasar dari satu titik yang tampak tanpa memeriksa bentuk kedua cabangnya; "
        "mempertahankan parabola untuk gambar yang cabangnya lurus karena titik terendahnya kebetulan "
        "sama; memilih bentuk dasar yang ujung-ujungnya naik padahal gambar yang diberikan kedua "
        "ujungnya turun",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "membangun persamaan dari grafik.",
    ),
    s(
        "Titik kunci sebagai penentu besar tiap transformasi",
        "Menetapkan titik kunci sebagai penentu besar tiap transformasi, yaitu titik terendah, titik "
        "sudut, titik awal, dan titik potong yang letaknya pada gambar memberi langsung kedua "
        "pergeseran dan petunjuk skalanya",
        [
            "Pembacaan kedua pergeseran dari perpindahan titik kunci terhadap titik kunci fungsi dasar",
            "Pembacaan skala dari satu titik biasa sesudah titik kuncinya ditempatkan",
            "Kebutuhan sedikitnya dua titik terbaca untuk menentukan tiga konstanta",
        ],
        "Titik kunci adalah titik pada gambar yang padanannya pada fungsi dasar diketahui pasti, "
        "sehingga perpindahan titik itu mengukur pergeseran dan ketinggiannya sesudah ditempatkan "
        "mengukur skala. gambar bertitik terendah (2, −1) memberi pergeseran kanan 2 dan turun 1 dari "
        "titik dasar (0, 0); titik (0, 7) memberi skala dari 7 − (−1) = 8 dibagi nilai dasar 4 = 2; "
        "titik (4, 7) menjadi penguji cadangan.",
        "Pertama baca titik terendah gambar yaitu (2, −1) dan bandingkan dengan titik terendah dasar "
        "(0, 0) sehingga pergeserannya kanan 2 dan turun 1, lalu ambil titik biasa (0, 7) dan hitung "
        "ketinggiannya di atas titik terendah yaitu 8, kemudian bagi dengan nilai fungsi dasar pada "
        "masukan yang sudah digeser yaitu (0 − 2)² = 4 sehingga skalanya 2, selanjutnya tuliskan "
        "calon aturannya, dan simpulkan bahwa tiga konstanta ditentukan oleh dua titik",
        "Contoh: Contoh pertama menentukan pergeseran kanan 2 dan turun 1 serta skala 2 yang berlaku "
        "untuk x real dari titik (2, −1) dan (0, 7); contoh kedua menentukan pergeseran kiri 1 dan "
        "naik 3 serta skala 2 yang berlaku untuk x real dari titik sudut (−1, 3) dan titik (1, 7) "
        "pada gambar nilai mutlak. Latihan: tentukan besar pergeseran dan skala dari titik (2, −1) "
        "dan titik (0, 7) pada parabola.",
        "Titik kunci yang dibaca berkoordinat bulat atau setengah, sedangkan titik kunci yang tidak "
        "bertanda dibaca dengan kalibrasi sumbu dan ketelitiannya dinyatakan sebagai perkiraan. "
        "Gambar mempunyai titik kunci yang terlihat jelas dan satu titik biasa yang bertanda, "
        "sedangkan pembacaan skala sebuah sumbu dari dua titik bertanda tidak dibahas di sini karena "
        "tuntas di: Bab 2 buku ini pada kalibrasi pembacaan grafik.",
        "Titik kunci sebagai penentu besar tiap transformasi pada sebuah gelombang dikerjakan di Bab "
        "14 buku ini, sedangkan titik balik sebuah parabola beserta cara menemukannya dari rumus "
        "diberikan di Buku 01 Bab 9",
        "Menentukan skala dari ketinggian mutlak sebuah titik tanpa mengurangkan ketinggian titik "
        "kuncinya; memakai titik kunci kedua yang sebenarnya menyimpan informasi yang sama sehingga "
        "skalanya tetap tidak tentu; membaca pergeseran mendatar dari titik potong sumbu yang sudah "
        "ikut berpindah karena skala",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "membangun persamaan dari grafik.",
    ),
    s(
        "Menyusun sebuah aturan dari fungsi dasar dan transformasinya",
        "Melatih menyusun sebuah aturan lengkap dari fungsi dasar dan transformasinya, yaitu "
        "menuliskan bentuk gabungan yang huruf-hurufnya sudah terisi oleh bacaan titik kunci lalu "
        "menyatakannya sebagai jawaban yang siap diuji",
        [
            "Penulisan bentuk a kali fungsi dasar dari masukan kurang c ditambah d",
            "Urutan mengisi keempat huruf dari bacaan gambar",
            "Tanda negatif untuk pencerminan",
            "Penulisan domain hasil dari titik awal atau lubang yang tampak",
        ],
        "Aturan hasil susunan adalah bentuk gabungan yang seluruh konstantanya sudah ditentukan dari "
        "gambar, dan aturan itu merupakan dugaan terbaik sampai ia diuji pada titik yang tidak "
        "dipakai saat menyusunnya. dari titik terendah (2, −1) dan skala 2 tersusun y = 2(x − 2)² − "
        "1; nilainya 7 pada x = 0, 1 pada x = 1, 1 pada x = 3, dan 7 pada x = 4; fungsi dasarnya x² "
        "dengan a = 2, c = 2, dan d = −1.",
        "Pertama tuliskan kerangka bentuknya yaitu y = a(x − c)² + d untuk fungsi dasar parabola, "
        "lalu isi c = 2 dan d = −1 dari titik terendah (2, −1), kemudian isi a = 2 dari titik (0, 7) "
        "dengan hitungan (7 + 1) dibagi (0 − 2)² = 2, selanjutnya tuliskan aturan lengkapnya y = 2(x "
        "− 2)² − 1, dan simpulkan dengan memeriksa nilai 1 pada x = 1 dan x = 3",
        "Contoh: Contoh pertama menyusun y = 2(x − 2)² − 1 yang berlaku untuk x real dari parabola "
        "bertitik terendah (2, −1) dan titik (0, 7); contoh kedua menyusun y = 2|x + 1| + 3 yang "
        "berlaku untuk x real dari gambar nilai mutlak bertitik sudut (−1, 3) dan titik (1, 7) lalu "
        "memeriksa nilai 5 pada x = 0. Latihan: susun rumus parabola berpuncak (1, −2) yang melalui "
        "(0, 1).",
        "Aturan yang disusun memuat sampai tiga transformasi, sedangkan aturan yang memerlukan skala "
        "mendatar pada gambar bukan gelombang dinyatakan dengan faktor pada masukan secara eksplisit. "
        "Fungsi dasar dan ketiga konstanta sudah terbaca dari dua subbab sebelumnya, sedangkan "
        "menguji aturan yang diperoleh pada titik yang tidak dipakai tidak dibahas di sini karena "
        "tuntas di: Subbab D di bab ini.",
        "Urutan baku penerapan beberapa transformasi sekaligus dikerjakan di Bab 11 buku ini, "
        "sedangkan bentuk umum parabola dalam kedudukan titik terendahnya diberikan di Buku 01 Bab 9",
        "Menuliskan pergeseran mendatar dengan tanda yang searah dengan perpindahan titik kuncinya; "
        "menempatkan skala di dalam kurung masukan padahal yang terbaca adalah skala pada keluaran; "
        "berhenti pada kerangka bentuk tanpa mengisi seluruh hurufnya sehingga aturan belum dapat "
        "diuji",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "membangun persamaan dari grafik.",
    ),
    s(
        "Menguji aturan yang diperoleh pada titik yang tidak dipakai",
        "Menegaskan bahwa aturan yang disusun dari sebuah gambar wajib diuji pada titik yang tidak "
        "dipakai saat menyusunnya, karena dua titik yang dipakai selalu cocok dengan aturan yang "
        "memang dibangun dari kedua titik itu",
        [
            "Pemilihan titik penguji ketiga yang tidak ikut menentukan konstanta",
            "Perhitungan nilai aturan pada titik itu",
            "Pembandingan dengan gambar, dan keputusan menerima, memperbaiki skala",
            "Mengganti fungsi dasar bila pengujian gagal",
        ],
        "Titik penguji adalah titik pada gambar yang tidak dipakai untuk menentukan konstanta aturan, "
        "dan pengujian lulus bila nilai aturan pada titik itu sama dengan ketinggian gambar di titik "
        "tersebut. aturan y = 2(x − 2)² − 1 disusun dari (2, −1) dan (0, 7); titik penguji (4, 7) "
        "memberi 2(4 − 2)² − 1 = 7 yang cocok; titik penguji (1, 1) memberi 2(1) − 1 = 1 yang juga "
        "cocok; calon penolak y = (x − 2)² − 1 memberi 3 pada x = 4.",
        "Pertama pilih titik pada gambar yang belum dipakai yaitu (4, 7), lalu hitung nilai aturan "
        "tersusun di sana sehingga 2(4 − 2)² − 1 = 7, kemudian bandingkan dengan ketinggian gambar "
        "pada masukan yang sama yaitu 7, selanjutnya ulangi pada titik (1, 1) sebagai penguji kedua, "
        "dan simpulkan bahwa aturan diterima karena kedua pengujian cocok tanpa mengubah konstanta",
        "Contoh: Contoh pertama menguji y = 2(x − 2)² − 1 yang berlaku untuk x real pada titik (4, 7) "
        "dan memperoleh nilai 7 yang sama dengan gambar; contoh kedua menguji y = 2|x + 1| + 3 yang "
        "berlaku untuk x real pada titik (2, 9) dan memperoleh 2(3) + 3 = 9 yang cocok dengan gambar "
        "nilai mutlaknya. Latihan: uji rumus y = 3(x − 1)² − 2 pada x = 3 lalu bandingkan dengan "
        "gambar.",
        "Pengujian dilakukan pada satu atau dua titik tambahan yang bertanda jelas, sedangkan "
        "kegagalan pengujian yang berasal dari ketelitian bacaan gambar dibedakan dari kegagalan "
        "karena fungsi dasar yang salah. Gambar memuat titik ketiga yang terbaca dengan pasti, "
        "sedangkan gambar yang hanya memuat dua titik terbaca dinyatakan belum dapat diuji dan "
        "aturannya berstatus dugaan di subbab ini tanpa delegasi ke bab lain karena tidak ada materi "
        "yang didelegasikan.",
        "Menyusun sebuah aturan dari fungsi dasar dan transformasinya dikerjakan di Subbab C di bab "
        "ini, sedangkan galat penyederhanaan yang mengubah bentuk sebuah grafik diberikan di Buku 01 "
        "Bab 7",
        "Menguji aturan pada titik yang dipakai menyusunnya lalu menyatakan aturan itu terbukti "
        "benar; mengganti konstanta sesudah pengujian gagal tanpa memeriksa apakah fungsi dasarnya "
        "yang salah; memakai titik penguji yang letaknya dibaca kira-kira lalu menolak aturan yang "
        "sebenarnya benar",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "membangun persamaan dari grafik.",
    ),
    s(
        "Kasus batas: dua aturan berbeda yang gambarnya sama pada selang terbatas",
        "Menghadirkan dua aturan berbeda yang gambarnya sama pada sebuah selang terbatas, sehingga "
        "persamaan yang disusun dari gambar hanya sah pada selang tempat gambar itu diberikan dan "
        "tidak boleh diperpanjang tanpa keterangan",
        [
            "Satu gambar pada selang tertutup yang ditiru oleh parabola dan oleh aturan sepotong",
            "Nilai kedua aturan yang mulai berbeda di luar selang",
            "Kewajiban menuliskan selang bersama aturan hasil",
            "Gambar yang terpotong sebagai keterangan yang hilang",
        ],
        "Dua aturan disebut sama pada sebuah selang bila keduanya memberi nilai yang sama untuk "
        "setiap masukan pada selang itu, dan kesamaan itu tidak mengatakan apa pun tentang nilai "
        "keduanya di luar selang tersebut. pada 0 ≤ x ≤ 2 aturan y = 2(x − 2)² − 1 memberi 7, 1, 1 "
        "untuk x = 0, 1, 2; aturan sepotong yang datar pada ujungnya memberi nilai yang sama pada "
        "ketiga titik itu tetapi memberi 1 pada x = 4 padahal aturan pertama memberi 7; selisih di "
        "luar selang adalah 6.",
        "Pertama hitung aturan pertama pada tiga titik di dalam selang yaitu 7 pada x = 0, 1 pada x = "
        "1, dan 1 pada x = 2, lalu hitung aturan peniru pada ketiga titik yang sama dan catat "
        "kesamaannya, kemudian hitung keduanya pada x = 4 di luar selang sehingga diperoleh 7 melawan "
        "1, selanjutnya tuliskan selang keberlakuan bersama aturan yang dipilih, dan simpulkan bahwa "
        "gambar terpotong tidak menentukan aturan di luar potongannya",
        "Contoh: Contoh pertama membandingkan y = 2(x − 2)² − 1 dengan aturan peniru yang datar yang "
        "berlaku untuk 0 ≤ x ≤ 2 dan menunjukkan keduanya sama di dalam selang tetapi berbeda 6 "
        "satuan pada x = 4; contoh kedua membandingkan dua aturan gelombang yang berimpit pada satu "
        "periode yang berlaku untuk 0 ≤ x ≤ 6 tetapi berbeda pada periode berikutnya karena "
        "periodenya tidak sama. Latihan: jelaskan mengapa dua aturan berbeda dapat menghasilkan "
        "gambar yang sama pada selang terbatas.",
        "Kesamaan pada selang ditunjukkan dengan membandingkan nilai pada tiga titik di dalam selang "
        "dan satu titik di luarnya, sedangkan pembuktian kesamaan pada seluruh selang dinyatakan dari "
        "bentuk ruasnya. Selang gambar dinyatakan atau terbaca dari ujung gambar yang terpotong, "
        "sedangkan kecocokan bentuk pada sebaran titik pengamatan beserta batas keberlakuannya tidak "
        "dibahas di sini karena tuntas di: Bab 21 buku ini yang didefinisikan pada bab pencocokan "
        "bentuk grafik pada sebaran titik.",
        "Pencocokan bentuk grafik pada sebaran titik pengamatan yang didefinisikan pada Bab 21 buku "
        "ini menjadi lanjutan keadaan gambar terpotong ini, sedangkan penulisan sebuah aturan "
        "sepotong yang dapat meniru gambar pada satu selang diberikan di Buku 01 Bab 18",
        "Memperpanjang aturan hasil susunan ke luar selang gambar tanpa menuliskan batas "
        "keberlakuannya; menyatakan dua aturan sama karena gambarnya berimpit pada gambar yang "
        "terpotong; memilih aturan yang lebih rumit tanpa alasan padahal gambar yang tersedia tidak "
        "membedakan keduanya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "membangun persamaan dari grafik.",
    ),
)
