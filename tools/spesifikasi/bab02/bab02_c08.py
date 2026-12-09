# -*- coding: utf-8 -*-
"""bab02_c08.py — Bab 8 Buku 02: Pergeseran mendatar: menambah konstanta pada masukan."""

from _umum import bab, s

BAB = bab(
    "Pergeseran mendatar: menambah konstanta pada masukan",
    "Mengganti masukan dengan masukan yang dikurangi sebuah konstanta memindahkan kurva ke arah "
    "mendatar, dan bab ini menegaskan alasan arah perpindahan itu berlawanan dengan tanda yang "
    "tertulis di dalam kurung, dan pembaca dilatih menggambar hasil pergeseran dari grafik "
    "dasarnya dan memakai pergeseran mendatar bersama pergeseran tegak pada satu kurva, dan pada "
    "fungsi yang domainnya tidak utuh, lubang dan ujung domainnya ikut berpindah bersama kurvanya "
    "dan tidak boleh digambar tertutup. Penyelesaian persamaan dan pertidaksamaan yang mendasari "
    "penggantian masukan tuntas di Buku 01 Bab 2.",
    s(
        "Pengaruh penggantian masukan terhadap letak tiap titik sebuah kurva",
        "Menetapkan bahwa mengganti masukan x dengan x kurang konstanta memindahkan setiap titik "
        "kurva sejauh konstanta itu ke arah mendatar, karena masukan yang lebih besar kini diperlukan "
        "untuk memperoleh keluaran yang sama seperti semula",
        [
            "Pengaruh penggantian masukan pada koordinat pertama tiap titik",
            "Perubahan persamaan dari y sama dengan f(x) menjadi y sama dengan f(x kurang konstanta)",
            "Perpindahan titik terendah sebuah parabola sebagai penanda arahnya",
        ],
        "Pergeseran mendatar adalah pemindahan seluruh kurva sejajar sumbu masukan tanpa mengubah "
        "bentuknya, dan titik padanannya pada kurva hasil mempunyai keluaran yang sama dengan titik "
        "asal tetapi masukan yang bergeser. y = x² menjadi y = (x − 2)²; titik (0, 0) berpindah ke "
        "(2, 0); titik (−1, 1) berpindah ke (1, 1); titik (2, 4) berpindah ke (4, 4); nilai (x − 2)² "
        "pada x = 0, 1, 2, 3, 4 adalah 4, 1, 0, 1, 4.",
        "Pertama ambil titik (0, 0) pada y = x² yang diperoleh dari masukan 0, lalu cari masukan pada "
        "aturan baru yang memberi keluaran 0 yaitu (x − 2)² = 0 sehingga x = 2, kemudian catat titik "
        "padanannya (2, 0) dan ulangi untuk (2, 4) yang berpindah ke (4, 4), selanjutnya nyatakan "
        "perpindahannya sebagai sejauh 2 ke kanan, dan simpulkan bahwa keluaran lama dicapai pada "
        "masukan yang lebih besar",
        "Contoh: Contoh pertama menggeser y = x² ke kanan 2 satuan yang berlaku untuk x real sehingga "
        "titik terendahnya berpindah dari (0, 0) ke (2, 0); contoh kedua menggeser y = akar(x) ke "
        "kanan 4 satuan yang berlaku untuk x ≥ 4 sehingga titik awalnya berpindah dari (0, 0) ke (4, "
        "0) dan nilai pada x = 8 menjadi 2. Latihan: geser y = x² ke kiri 3 satuan lalu sebutkan "
        "titik terendah yang baru.",
        "Pergeseran dibahas pada parabola dan kurva akar dengan konstanta bulat, sedangkan alasan "
        "arahnya ditunjukkan dengan membandingkan titik demi titik dan bukan dengan manipulasi "
        "pertidaksamaan domain. Konstanta yang dikurangkan dari masukan berupa bilangan real tetap, "
        "sedangkan penentuan domain alami sebuah aturan dari syarat penyebut dan akar tidak dibahas "
        "di sini karena tuntas di: Buku 01 Bab 11.",
        "Pergeseran tegak sebagai bandingan arah perpindahan kurva dikerjakan di Bab 7 buku ini, "
        "sedangkan domain sebuah fungsi akar yang ikut bergeser bersama kurvanya diberikan di Buku 01 "
        "Bab 11",
        "Mengira y sama dengan f(x kurang 2) bergeser ke kiri karena tandanya negatif padahal titik "
        "terendahnya berpindah ke kanan; memindahkan keluaran bukannya masukan sehingga kurva naik "
        "bukannya bergeser menyamping; mengganti masukan tetapi membiarkan titik terendah pada "
        "masukan semula saat menggambarnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 pergeseran mendatar.",
    ),
    s(
        "Alasan arah pergeseran berlawanan dengan tanda konstantanya",
        "Menjelaskan alasan arah pergeseran mendatar berlawanan dengan tanda yang tertulis pada "
        "masukan, yaitu karena keluaran lama hanya dapat diperoleh kembali bila masukan digeser "
        "berlawanan dari pengurangan yang dilakukan di dalam aturan",
        [
            "Pembacaan tanda di dalam kurung masukan",
            "Penelusuran satu keluaran tetap dari aturan asal ke aturan baru",
            "Perbandingan dengan pergeseran tegak yang tandanya searah",
            "Cara memeriksa arah dengan satu titik uji sebelum menggambar",
        ],
        "Tanda tertulis pada masukan adalah tanda operasi di dalam kurung yang memuat masukan, "
        "sedangkan arah pergeseran adalah perpindahan titik-titik kurva pada bidang, dan keduanya "
        "berlawanan untuk pergeseran mendatar. y = (x − 2)² bergeser ke kanan 2; y = (x + 3)² "
        "bergeser ke kiri 3 dengan titik terendah (−3, 0); y = (x + 3)² − 1 bertitik terendah (−3, "
        "−1); titik uji (0, 4) pada kurva pertama berasal dari titik asal (−2, 4).",
        "Pertama tulis tanda tertulisnya yaitu kurang 2 pada (x − 2)², lalu selesaikan (x − 2)² = 0 "
        "untuk menemukan masukan pembuat nolnya yaitu x = 2, kemudian bandingkan dengan titik "
        "terendah asal (0, 0) sehingga perpindahannya ke kanan 2, selanjutnya periksa titik (4, 4) "
        "yang berasal dari (2, 4), dan simpulkan bahwa arah pergeseran berlawanan dengan tanda "
        "tertulis pada masukan",
        "Contoh: Contoh pertama membaca y = (x + 3)² yang berlaku untuk x real sebagai pergeseran ke "
        "kiri 3 karena titik terendahnya berada di (−3, 0); contoh kedua membaca y = (x − 5)² yang "
        "berlaku untuk x real sebagai pergeseran ke kanan 5 lalu memeriksanya dengan nilai pada x = 5 "
        "yang memberi 0 dan pada x = 7 yang memberi 4. Latihan: jelaskan mengapa y = (x + 2)² "
        "bergeser ke kiri dan bukan ke kanan.",
        "Alasan diberikan melalui penelusuran titik dan bukan melalui definisi transformasi fungsi "
        "secara umum, dan pergeseran yang konstantanya negatif dibahas sebagai kasus berlawanan dari "
        "yang positif. Aturan yang dibahas memuat masukan dalam satu kurung tunggal tanpa perkalian "
        "tambahan, sedangkan gabungan pergeseran mendatar dengan skala mendatar tidak dibahas di sini "
        "karena tuntas di: Bab 10 buku ini yang didefinisikan pada bab skala mendatar grafik.",
        "Arah dan besar pergeseran yang dibaca dari tanda konstanta pada pergeseran tegak dikerjakan "
        "di Bab 7 buku ini, sedangkan titik balik sebuah parabola beserta letaknya diberikan di Buku "
        "01 Bab 9",
        "Membaca arah pergeseran mendatar sama seperti pergeseran tegak sehingga tanda kurang dibaca "
        "sebagai perpindahan ke kiri; memeriksa arah dari satu titik yang keluarannya berubah "
        "sehingga titik itu bukan padanan yang sah; menyatakan y sama dengan (x tambah 3) bergeser ke "
        "kanan karena melihat tanda tambah tanpa menelusuri titik terendahnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 pergeseran mendatar.",
    ),
    s(
        "Menggambar grafik yang digeser mendatar dari grafik dasarnya",
        "Melatih menggambar grafik hasil pergeseran mendatar langsung dari grafik dasarnya dengan "
        "memindahkan titik-titik kunci sejauh konstanta yang tertulis, tanpa membangun tabel nilai "
        "baru untuk seluruh kurva hasil",
        [
            "Pemindahan titik terendah, titik awal",
            "Titik potong sebagai jangkar gambar",
            "Pelukisan ulang bentuk asal melalui jangkar yang berpindah",
            "Perubahan domain yang terbaca dari titik awal hasil",
            "Pemeriksaan satu titik uji",
        ],
        "Jangkar gambar adalah titik kunci yang dipindahkan lebih dulu untuk menempatkan seluruh "
        "kurva hasil pada bidang, dan kurva hasil adalah bayangan kurva asal yang tiap titiknya "
        "bergeser sejarak yang sama ke arah mendatar. kurva asal y = akar(x) bertitik awal (0, 0) dan "
        "melalui (4, 2); hasil geser y = akar(x − 4) bertitik awal (4, 0) dan melalui (8, 2); domain "
        "berubah dari x ≥ 0 menjadi x ≥ 4.",
        "Pertama tandai titik awal kurva asal yaitu (0, 0) pada y = akar(x), lalu geser titik itu ke "
        "kanan 4 sehingga menjadi (4, 0), kemudian lukis cabang kurva yang sama melalui (8, 2) dan "
        "(5, 1), selanjutnya tulis domain hasilnya yaitu x ≥ 4 dari titik awal baru, dan simpulkan "
        "bahwa gambar selesai tanpa satu pun titik dihitung dari awal",
        "Contoh: Contoh pertama menggambar y = (x − 2)² yang berlaku untuk x real dengan memindahkan "
        "titik terendah (0, 0) ke (2, 0) lalu melukis parabola yang sama melalui (4, 4); contoh kedua "
        "menggambar y = |x + 1| yang berlaku untuk x real dengan memindahkan titik sudut (0, 0) ke "
        "(−1, 0) dan memeriksa titik (2, 3). Latihan: gambar y = (x − 3)² dari grafik dasar y = x² "
        "dengan satu titik acuan.",
        "Pelukisan dikerjakan pada parabola, kurva akar, dan kurva nilai mutlak, sedangkan jangkar "
        "sebuah kurva yang titik kuncinya tidak tampak dicari lebih dulu dari separuh tabel kecil. "
        "Bentuk kurva asal dikenal dan titik kuncinya tampak pada gambarnya, sedangkan penentuan "
        "domain hasil operasi dua fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 13.",
        "Menggambar grafik yang digeser tegak tanpa menghitung ulang titiknya dikerjakan di Bab 7 "
        "buku ini, sedangkan arti nilai mutlak sebagai jarak yang menentukan titik sudut contoh kedua "
        "diberikan di Buku 01 Bab 2",
        "Memindahkan titik kunci tetapi mempertahankan domain lama pada gambar hasil sehingga kurva "
        "akar tampak mulai dari tempat yang salah; menggambar kurva hasil dengan lebar yang berbeda "
        "padahal pergeseran tidak mengubah bentuk; menggeser sebagian titik ke kanan dan sebagian "
        "lain ke kiri karena membaca tanda tertulisnya secara tidak konsisten",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 pergeseran mendatar.",
    ),
    s(
        "Pergeseran mendatar dan pergeseran tegak yang dipakai bersamaan",
        "Melatih memakai pergeseran mendatar dan pergeseran tegak bersamaan pada satu kurva, dengan "
        "membaca perpindahan titik kuncinya sebagai gabungan satu langkah menyamping dan satu langkah "
        "tegak yang tidak saling mengganggu",
        [
            "Pembacaan bentuk keluaran sama dengan f(x kurang a) tambah b",
            "Perpindahan titik kunci sejauh a menyamping dan b tegak",
            "Penulisan titik kunci hasil dari kedua konstanta sekaligus",
            "Pemeriksaan titik uji pada kurva gabungan",
        ],
        "Pergeseran gabungan adalah pemindahan kurva yang terdiri atas satu pergeseran mendatar dan "
        "satu pergeseran tegak, dan titik kunci hasilnya diperoleh dengan menerapkan kedua "
        "perpindahan itu pada titik kunci asal dalam urutan mana pun. y = (x − 2)² + 3 bertitik "
        "terendah (2, 3); nilai pada x = 0, 1, 2, 3, 4 adalah 7, 4, 3, 4, 7; y = (x + 3)² − 1 "
        "bertitik terendah (−3, −1) dan memberi 3 pada x = −1.",
        "Pertama baca konstanta di dalam kurung yaitu kurang 2 yang berarti ke kanan 2, lalu baca "
        "konstanta di luar yaitu tambah 3 yang berarti naik 3, kemudian terapkan keduanya pada titik "
        "terendah asal (0, 0) sehingga diperoleh (2, 3), selanjutnya uji titik (4, 7) dengan (4 − 2)² "
        "+ 3 = 7, dan simpulkan bahwa titik kunci hasil ditentukan oleh kedua konstanta sekaligus",
        "Contoh: Contoh pertama menggambar y = (x − 2)² + 3 yang berlaku untuk x real dari titik "
        "terendah (2, 3) dan memeriksa nilai 7 pada x = 0; contoh kedua menggambar y = |x + 2| − 1 "
        "yang berlaku untuk x real dari titik sudut (−2, −1) dan memeriksa nilai 2 pada x = 1 serta "
        "nilai 0 pada x = −3. Latihan: gambar y = (x + 1)² − 2 lalu sebutkan titik terendahnya.",
        "Gabungan dibahas pada parabola dan kurva nilai mutlak dengan dua konstanta bulat, sedangkan "
        "urutan resmi penerapan banyak transformasi sekaligus dibakukan pada bab gabungan berikutnya. "
        "Kedua konstanta berupa bilangan tetap dan kurva dasarnya mempunyai titik kunci yang tunggal, "
        "sedangkan urutan baku penerapan beberapa transformasi sekaligus tidak dibahas di sini karena "
        "tuntas di: Bab 11 buku ini yang didefinisikan pada bab gabungan transformasi dan urutannya.",
        "Urutan baku penerapan beberapa transformasi sekaligus yang didefinisikan pada Bab 11 buku "
        "ini menjadi tempat gabungan ini dibakukan, sedangkan bentuk parabola beserta titik baliknya "
        "diberikan di Buku 01 Bab 9",
        "Menerapkan konstanta luar pada masukan dan konstanta dalam pada keluaran sehingga kedua arah "
        "perpindahan tertukar; memindahkan titik kunci hanya menyamping lalu menggambar kurva hasil "
        "pada ketinggian asal; membaca titik terendah gabungan sebagai (2, −3) karena tanda konstanta "
        "luar dibalik mengikuti kebiasaan mendatar",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 pergeseran mendatar.",
    ),
    s(
        "Kasus batas: pergeseran mendatar pada fungsi yang domainnya tidak utuh",
        "Menguji pergeseran mendatar pada fungsi yang domainnya tidak utuh, yaitu keadaan ketika "
        "kurva yang bergeser membawa serta lubang dan ujung domainnya sehingga gambar hasil tidak "
        "boleh digambar menerus melewati bagian yang hilang itu",
        [
            "Perpindahan titik awal sebuah kurva akar dan lubang sebuah fungsi rasional bersama kurvanya",
            "Penulisan domain hasil dari domain asal yang digeser",
            "Keadaan kurva yang bergeser sampai sebagian gambarnya keluar dari selang yang sedang "
            "ditampilkan",
        ],
        "Domain tidak utuh adalah domain yang tidak memuat seluruh bilangan real, misalnya karena "
        "sebuah titik dikecualikan atau karena masukan dibatasi dari bawah, dan pergeseran mendatar "
        "memindahkan kekurangan itu sejauh pergeserannya. y = akar(x) berdomain x ≥ 0 menjadi y = "
        "akar(x − 4) berdomain x ≥ 4; fungsi (x² − 1) dibagi (x − 1) berdomain x ≠ 1; hasil gesernya "
        "(x − 3) pada aturan yang digeser 2 satuan berdomain x ≠ 3.",
        "Pertama tuliskan domain asal yaitu x ≥ 0 untuk y = akar(x) dan x ≠ 1 untuk aturan berlubang, "
        "lalu tambahkan besar pergeseran pada tiap batas domain sehingga menjadi x ≥ 4 dan x ≠ 3, "
        "kemudian gambar kurva hasil hanya pada domain barunya, selanjutnya periksa bahwa titik awal "
        "berpindah dari (0, 0) ke (4, 0) dan lubang dari x = 1 ke x = 3, dan simpulkan bahwa "
        "kekurangan domain ikut berpindah bersama kurvanya",
        "Contoh: Contoh pertama menggeser y = akar(x) ke kanan 4 satuan yang berlaku untuk x ≥ 4 "
        "sehingga titik awalnya menjadi (4, 0) dan nilai pada x = 8 adalah 2; contoh kedua menggeser "
        "kurva berlubang pada x = 1 sejauh 2 satuan ke kanan yang berlaku untuk x ≠ 3 sehingga "
        "lubangnya berpindah ke x = 3 sedangkan nilai pada x = 4 tetap terbaca dari aturan yang "
        "digeser. Latihan: tentukan domain y = √(x − 3) beserta titik awalnya.",
        "Domain tidak utuh yang dibahas berupa selang setengah terbuka dan satu titik yang "
        "dikecualikan, sedangkan penggolongan titik hilang itu sebagai lubang terhapuskan diserahkan "
        "kepada buku prasyarat dan buku limit. Pergeseran yang dipakai murni mendatar tanpa skala "
        "yang mengubah lebar domain, sedangkan penandaan lubang dengan lingkaran terbuka sebagai "
        "lambang resmi tidak dibahas di sini karena tuntas di: Buku 02 Bab 18 pada penandaan lubang "
        "dan loncatan.",
        "Fungsi rasional dan titik lubang terhapuskan yang menjadi contoh kedua diberikan di Buku 01 "
        "Bab 21, sedangkan pembacaan domain langsung dari sebuah gambar dikerjakan di Bab 3 buku ini",
        "Menggambar kurva hasil menerus melewati lubang yang sudah berpindah karena mengira "
        "pergeseran menutup kekurangan domain; menuliskan domain hasil sama dengan domain asal "
        "padahal seluruh kurva sudah berpindah tempat; menggeser kurva tetapi membiarkan titik "
        "awalnya pada masukan lama sehingga domain tertulis dan gambar tidak cocok",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 pergeseran mendatar.",
    ),
)
