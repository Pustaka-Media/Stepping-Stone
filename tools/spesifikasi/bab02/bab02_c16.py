# -*- coding: utf-8 -*-
"""bab02_c16.py — Bab 16 Buku 02: Menjumlahkan dan mengalikan grafik secara titik demi titik."""

from _umum import bab, s

BAB = bab(
    "Menjumlahkan dan mengalikan grafik secara titik demi titik",
    "Operasi aljabar pada dua fungsi dibaca langsung dari kedua grafiknya dengan menjumlahkan dan "
    "mengalikan tinggi kedua kurva pada tiap masukan yang sama tanpa menurunkan rumus apa pun, "
    "domain hasil operasi ditetapkan sebagai irisan domain kedua penyusunnya, dan sketsa hasil "
    "operasi dibangun dari masukan-masukan yang menentukan bentuknya, dengan kesimpulan hasil "
    "kali menyentuh nol bersama dibatasi pada dua faktor yang masing-masing berubah tanda atau "
    "polinomial dengan jumlah multiplisitas genap — lawan contoh f = x dan g = x² menghasilkan fg "
    "= x³ yang tetap memotong sumbu — sehingga kasus batasnya tetap dibaca dari perpindahan tanda "
    "kedua penyusun. Operasi aljabar fungsi beserta dekomposisinya secara simbolik tuntas di Buku "
    "01 Bab 13.",
    s(
        "Menjumlahkan tinggi dua kurva pada tiap masukan yang sama",
        "Melatih menjumlahkan tinggi dua kurva pada tiap masukan yang sama langsung dari kedua "
        "grafiknya, sehingga sketsa kurva jumlah diperoleh dengan menambahkan ketinggian titik demi "
        "titik tanpa menurunkan rumus apa pun",
        [
            "Pembacaan dua ketinggian pada satu garis tegak yang sama",
            "Penjumlahan bertanda dengan memperhatikan kurva yang berada di bawah sumbu",
            "Titik tempat jumlahnya nol karena kedua tinggi berlawanan",
            "Sketsa hasil dari lima sampai enam masukan",
        ],
        "Kurva jumlah adalah kurva yang ketinggiannya pada tiap masukan sama dengan jumlah ketinggian "
        "kedua kurva penyusun pada masukan itu, dan kurva itu hanya ada pada masukan yang termasuk "
        "domain kedua penyusunnya. f(x) = x dan g(x) = x² pada x = 2 memberi 2 dan 4 sehingga "
        "jumlahnya 6; pada x = 0 memberi 0 dan 0 sehingga jumlahnya 0; pada x = −1 memberi −1 dan 1 "
        "sehingga jumlahnya 0; titik sketsa jumlahnya (2, 6), (0, 0), dan (−1, 0).",
        "Pertama tarik garis tegak pada masukan yang dipilih misalnya x = 2, lalu baca ketinggian "
        "kedua kurva di sana yaitu 2 dan 4, kemudian jumlahkan dengan tandanya sehingga 2 + 4 = 6 dan "
        "catat titik (2, 6), selanjutnya ulangi pada x = −1 yang memberi −1 + 1 = 0 dan pada x = 0 "
        "yang memberi 0, dan simpulkan bahwa kurva jumlah melewati ketiga titik itu",
        "Contoh: Contoh pertama menjumlahkan f(x) = x dan g(x) = x² pada x = 2 yang berlaku untuk x "
        "real dan memperoleh ketinggian 6; contoh kedua menjumlahkan kurva yang tingginya 5 dengan "
        "kurva yang tingginya −2 pada masukan yang sama yang berlaku untuk masukan pada irisan domain "
        "keduanya dan memperoleh ketinggian 3. Latihan: jumlahkan f(x) = 2x dan g(x) = x² pada x = 3.",
        "Penjumlahan dibaca pada pasangan garis dan parabola dengan ketinggian bulat, sedangkan kurva "
        "jumlah yang memerlukan banyak titik karena bentuknya berbelok dinyatakan cukup disketsa dari "
        "titik tempat kedua kurva berpotongan. Kedua kurva digambar pada bidang dan skala yang sama, "
        "sedangkan operasi aljabar fungsi beserta dekomposisinya secara simbolik tidak dibahas di "
        "sini karena tuntas di: Buku 01 Bab 13.",
        "Komposisi fungsi sebagai operasi dua tahap yang berbeda dari penjumlahan titik demi titik "
        "dikerjakan di Bab 12 buku ini, sedangkan operasi aljabar pada dua fungsi beserta domain "
        "irisannya diberikan di Buku 01 Bab 13",
        "Menjumlahkan ketinggian dua kurva yang dibaca pada dua masukan yang berbeda; mengabaikan "
        "tanda ketinggian kurva yang berada di bawah sumbu sehingga jumlahnya terlalu besar; "
        "menggambar kurva jumlah pada masukan yang hanya termasuk domain salah satu penyusunnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 penjumlahan grafik.",
    ),
    s(
        "Mengalikan tinggi dua kurva dan titik tempat hasilnya nol",
        "Melatih mengalikan tinggi dua kurva pada tiap masukan yang sama dan mengenali titik tempat "
        "hasil kalinya nol, yaitu tepat pada masukan tempat sedikitnya satu kurva penyusun menyentuh "
        "sumbu masukan",
        [
            "Perkalian dua ketinggian bertanda beserta tanda hasilnya",
            "Titik nol hasil kali dari akar kedua penyusun",
            "Perubahan tanda hasil kali di antara dua akar yang berurutan",
            "Sketsa hasil kali dari titik-titik yang terbaca",
        ],
        "Kurva hasil kali adalah kurva yang ketinggiannya pada tiap masukan sama dengan hasil kali "
        "ketinggian kedua kurva penyusun pada masukan itu, dan kurva itu bernilai nol tepat pada "
        "masukan yang membuat salah satu penyusunnya nol. (x − 1)(x + 1) = x² − 1 memberi 8 pada x = "
        "3, 0 pada x = −1 dan x = 1, serta −1 pada x = 0; tanda hasilnya negatif pada −1 < x < 1 dan "
        "positif di luar selang itu; titik sketsanya (3, 8), (0, −1), dan (1, 0).",
        "Pertama baca ketinggian kedua garis pada masukan yang dipilih yaitu pada x = 3 memberi 2 dan "
        "4, lalu kalikan dengan tandanya sehingga 2 dikali 4 = 8, kemudian cari akar kedua penyusun "
        "yaitu x = 1 dan x = −1 sebagai titik nol hasil kali, selanjutnya tentukan tanda hasil kali "
        "pada x = 0 yaitu (negatif) dikali (positif) = negatif, dan simpulkan bahwa sketsa hasil kali "
        "turun ke bawah sumbu di antara kedua akar",
        "Contoh: Contoh pertama mengalikan garis x − 1 dan x + 1 pada x = 3 yang berlaku untuk x real "
        "dan memperoleh 8 dengan titik nol pada −1 dan 1; contoh kedua mengalikan kurva yang "
        "tingginya 3 dengan kurva yang tingginya −2 pada masukan yang sama yang berlaku untuk masukan "
        "pada irisan domain keduanya dan memperoleh ketinggian −6. Latihan: tentukan titik nol hasil "
        "kali (x − 2)(x + 3).",
        "Hasil kali dibaca pada pasangan dua garis yang akarnya berbeda, sedangkan hasil kali yang "
        "kedua penyusunnya lengkung dinyatakan bentuknya dari tanda dan titik nolnya tanpa ketinggian "
        "yang teliti. Kedua kurva digambar pada skala yang sama dan akarnya terbaca dari titik "
        "potongnya dengan sumbu, sedangkan perkalian dua fungsi secara simbolik beserta "
        "pemfaktorannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 13.",
        "Menjumlahkan tinggi dua kurva pada tiap masukan yang sama dikerjakan di Subbab A di bab ini, "
        "sedangkan pemfaktoran sebuah bentuk kuadrat beserta akarnya diberikan di Buku 01 Bab 5–6",
        "Menjumlahkan akar kedua penyusun untuk memperoleh akar hasil kali padahal hasil kali nol "
        "bila salah satu faktornya nol; mengabaikan tanda kedua ketinggian sehingga hasil kali dua "
        "ketinggian negatif dinyatakan negatif; menggambar hasil kali sebagai garis lurus karena "
        "kedua penyusunnya masing-masing garis lurus",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 penjumlahan grafik.",
    ),
    s(
        "Domain hasil operasi sebagai irisan kedua domain penyusunnya",
        "Menetapkan domain hasil sebuah operasi grafik sebagai irisan domain kedua penyusunnya, "
        "karena sebuah jumlah atau hasil kali hanya terbaca pada masukan yang mempunyai ketinggian "
        "pada kedua kurva sekaligus",
        [
            "Pembacaan domain tiap penyusun dari ujung dan lubang gambarnya",
            "Pengambilan irisan kedua domain itu",
            "Masukan yang gugur karena hanya dilayani satu kurva",
            "Penulisan domain hasil dalam notasi selang",
        ],
        "Irisan dua domain adalah himpunan masukan yang termasuk kedua domain itu sekaligus, dan "
        "domain hasil operasi adalah irisan tersebut karena di luar irisan itu salah satu ketinggian "
        "yang diperlukan tidak ada. penyusun pertama berdomain x ≥ 0 dan penyusun kedua berdomain x ≤ "
        "4 sehingga hasil operasinya berdomain 0 ≤ x ≤ 4; masukan 5 gugur; masukan −1 gugur; bila "
        "penyusun kedua berlubang pada x = 2 maka hasil operasi juga berlubang pada x = 2.",
        "Pertama baca domain penyusun pertama dari gambarnya yaitu x ≥ 0, lalu baca domain penyusun "
        "kedua yaitu x ≤ 4, kemudian ambil masukan yang memenuhi keduanya sehingga diperoleh 0 ≤ x ≤ "
        "4, selanjutnya uji masukan 5 dan −1 yang masing-masing hanya memenuhi satu syarat, dan "
        "simpulkan bahwa kedua masukan itu tidak mempunyai titik pada kurva hasil operasi",
        "Contoh: Contoh pertama mengambil irisan domain kurva akar x ≥ 0 dengan kurva yang berujung "
        "pada x = 4 yang berlaku untuk 0 ≤ x ≤ 4 dan memperoleh lima masukan bulat yang terbaca; "
        "contoh kedua mengambil irisan domain kurva berlubang pada x = 2 dengan kurva garis penuh "
        "yang berlaku untuk x ≠ 2 dan menyatakan hasil operasinya ikut berlubang pada x = 2. Latihan: "
        "tentukan domain jumlah f(x) = √x dan g(x) = √(4 − x).",
        "Domain penyusun yang dibaca berupa selang dengan satu ujung terbuka dan satu titik yang "
        "dikecualikan, sedangkan penyelesaian pertidaksamaan untuk domain sebuah rumus operasi "
        "diserahkan kepada buku prasyarat. Domain tiap penyusun terbaca dari gambarnya tanpa rumus, "
        "sedangkan domain komposisi yang syaratnya berurutan dan bukan irisan sederhana tidak dibahas "
        "di sini karena tuntas di: Bab 12 buku ini pada komposisi fungsi.",
        "Domain komposisi dari irisan domain dan range kedua penyusunnya dikerjakan di Bab 12 buku "
        "ini dengan syarat yang berurutan, sedangkan pengertian domain sebuah pemetaan beserta "
        "notasinya diberikan di Buku 01 Bab 11",
        "Menuliskan domain hasil operasi sebagai gabungan domain kedua penyusun sehingga masukan yang "
        "hanya dilayani satu kurva ikut digambar; melupakan lubang salah satu penyusun karena kurva "
        "pasangannya menerus pada masukan itu; membaca domain dari rumus yang diingat dan bukan dari "
        "gambar yang diberikan",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 penjumlahan grafik.",
    ),
    s(
        "Membuat sketsa hasil operasi tanpa menurunkan rumusnya",
        "Melatih membuat sketsa hasil sebuah operasi grafik tanpa menurunkan rumusnya, yaitu dengan "
        "memilih masukan yang menentukan bentuknya seperti akar, titik potong kedua kurva, dan ujung "
        "domain lalu menghubungkan titik-titik hasilnya",
        [
            "Pemilihan masukan kunci dari akar dan titik potong kedua penyusun",
            "Perhitungan ketinggian hasil pada masukan itu",
            "Penentuan tanda hasil di antara dua masukan kunci",
            "Pelukisan sketsa yang hanya menuntut bentuk dan bukan ketelitian ketinggian",
        ],
        "Sketsa hasil operasi adalah gambar kasar kurva jumlah atau kurva hasil kali yang benar pada "
        "titik nol, tanda, dan ujung domainnya, meskipun ketinggiannya di antara titik-titik itu "
        "hanya perkiraan. untuk jumlah f(x) = x dan g(x) = x² titik kuncinya (0, 0), (−1, 0), dan (2, "
        "6); untuk hasil kali (x − 1)(x + 1) titik kuncinya (−1, 0), (0, −1), (1, 0), dan (3, 8); "
        "tanda jumlah pada x = −2 adalah −2 + 4 = 2.",
        "Pertama kumpulkan masukan kunci yaitu akar kedua penyusun dan titik potong keduanya misalnya "
        "−1, 0, dan 1 untuk hasil kali dua garis, lalu hitung ketinggian hasil pada tiap masukan "
        "kunci dengan (x − 1)(x + 1) = x² − 1 sehingga diperoleh 0 pada x = −1, −1 pada x = 0, dan 0 "
        "pada x = 1, kemudian tentukan tanda hasil pada selang di antaranya yaitu negatif pada −1 < x "
        "< 1, selanjutnya lukis sketsa yang melewati ketiga titik itu dan naik di luar kedua akar, "
        "dan simpulkan bahwa bentuk hasil operasi terbaca tanpa rumusnya",
        "Contoh: Contoh pertama membuat sketsa jumlah f(x) = x dan g(x) = x² yang berlaku untuk x "
        "real dari titik (0, 0), (−1, 0), dan (2, 6); contoh kedua membuat sketsa hasil kali (x − "
        "1)(x + 1) yang berlaku untuk x real dari titik (−1, 0), (0, −1), dan (3, 8) dengan arah naik "
        "pada kedua ujungnya. Latihan: sketsa jumlah f(x) = x dan g(x) = −x² pada tiga titik acuan.",
        "Sketsa dibuat dari empat sampai enam masukan kunci untuk jumlah dan hasil kali dua kurva "
        "sederhana, sedangkan sketsa yang memerlukan titik tertinggi hasil operasi dinyatakan perlu "
        "satu titik tambahan di antara dua akar. Kedua kurva penyusun digambar pada satu bidang "
        "dengan skala yang sama, sedangkan memeriksa sebuah sketsa dengan beberapa titik uji sesudah "
        "sketsa selesai tidak dibahas di sini karena tuntas di: Bab 19 buku ini yang didefinisikan "
        "pada bab sketsa gabungan dari rumus ke gambar.",
        "Membuat sketsa hasil operasi tanpa rumus berpijak pada pembacaan domain irisan di Subbab C "
        "di bab ini, sedangkan operasi aljabar pada dua fungsi yang menjadi dasar hitungan titiknya "
        "diberikan di Buku 01 Bab 13",
        "Memilih masukan berurutan berjarak sama dan bukan masukan kunci sehingga titik nol hasil "
        "operasi terlewat; menghubungkan titik hasil dengan ruas lurus padahal tanda hasil berubah di "
        "antara dua titik itu; menggambar sketsa hasil operasi melewati ujung domain irisan yang "
        "sudah ditentukan",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 penjumlahan grafik.",
    ),
    s(
        "Kasus batas: hasil kali dua kurva yang keduanya menuju nol di titik yang sama",
        "Menguji hasil kali dua kurva yang keduanya menuju nol pada titik yang sama, yaitu keadaan "
        "ketika hasil kalinya jauh lebih kecil daripada masing-masing penyusunnya di dekat titik itu "
        "dan menyentuh sumbu dengan cara yang lebih rata",
        [
            "Perbandingan ketinggian hasil kali dengan ketinggian kedua penyusun di dekat akar bersamanya",
            "Tanda hasil kali pada kedua sisi akar bersama",
            "Kurva yang menyentuh sumbu tanpa memotongnya",
            "Pembedaan akar bersama dari akar tunggal salah satu penyusun",
        ],
        "Akar bersama adalah masukan yang membuat kedua kurva penyusun bernilai nol sekaligus, dan di "
        "sekitar akar bersama itu hasil kalinya adalah hasil kali dua bilangan kecil sehingga "
        "nilainya jauh lebih kecil dari keduanya. pada x = 1,1 kedua garis bernilai 0,1 dan 0,1 "
        "sehingga hasil kalinya 0,01; pada x = 0,9 keduanya −0,1 sehingga hasil kalinya 0,01 juga; "
        "hasil kali (x − 1)² memberi 1 pada x = 0 dan x = 2 serta 0 pada x = 1 dan tidak pernah "
        "negatif.",
        "Pertama cari akar bersama kedua penyusun yaitu x = 1 untuk garis x − 1 dan garis yang sama, "
        "lalu baca ketinggian keduanya pada x = 1,1 yaitu 0,1 dan 0,1, kemudian kalikan sehingga "
        "diperoleh 0,01 yang sepuluh kali lebih kecil dari tiap penyusun, selanjutnya ulangi pada x = "
        "0,9 yang memberi (−0,1) dikali (−0,1) = 0,01, dan simpulkan bahwa hasil kali menyentuh sumbu "
        "pada akar bersama tanpa berpindah tanda",
        "Contoh: Contoh pertama menghitung hasil kali dua garis yang sama-sama nol pada x = 1 yang "
        "berlaku untuk x real dan memperoleh 0,01 pada x = 1,1 serta pada x = 0,9; contoh kedua "
        "membandingkan hasil kali itu dengan hasil kali satu garis dan kurva yang tidak nol di sana "
        "yang berlaku untuk x real dan memperoleh perubahan tanda pada akar yang sama. Latihan: "
        "hitung hasil kali (x − 1)(x − 1) pada x = 1,1 dan x = 0,9.",
        "Kedua penyusun dibaca sebagai garis yang melalui titik yang sama pada sumbu, sedangkan laju "
        "menuju nol dinyatakan dengan perbandingan angka dan bukan dengan limit. Kedua penyusun "
        "melalui akar yang sama dan terbaca ketinggiannya di dekat akar itu, sedangkan pemakaian "
        "grafik sebagai alat periksa hasil numerik dan aljabar tidak dibahas di sini karena tuntas "
        "di: Bab 20 buku ini yang didefinisikan pada bab grafik sebagai alat periksa hasil.",
        "Grafik sebagai alat periksa hasil numerik dan aljabar yang didefinisikan pada Bab 20 buku "
        "ini menjadi tempat perilaku akar bersama ini dipakai memeriksa, sedangkan pemfaktoran sebuah "
        "bentuk kuadrat beserta akarnya diberikan di Buku 01 Bab 5–6",
        "Menyatakan hasil kali dua kurva yang menuju nol ikut menuju nol dengan kecepatan yang sama "
        "seperti penyusunnya; menggambar hasil kali memotong sumbu pada akar bersama padahal kedua "
        "faktornya berpindah tanda bersamaan; menganggap akar bersama tidak terlihat pada hasil kali "
        "karena tidak ada perpindahan tanda di sana",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 penjumlahan grafik.",
    ),
)
