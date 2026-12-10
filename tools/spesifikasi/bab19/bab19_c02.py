# -*- coding: utf-8 -*-
"""bab19_c02.py — Bab 2 Buku 19: Evaluasi dengan Integrasi Berurutan dan Batas Konstan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 integral berurutan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 integral berulang pada persegi panjang."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Iterated Integrals*."

BAB = bab(
    "Evaluasi dengan Integrasi Berurutan dan Batas Konstan",
    "Bab ini menilai integral lipat dua dengan mengintegrasikan bertahap terhadap tiap peubah.",
    "Tanpa batas yang bergantung peubah dan tanpa pertukaran urutan; keduanya dibahas pada Bab 3 dan Bab 5.",
    s(
        "Integral dalam dan integral luar",
        "Pembaca mampu membedakan integral dalam dari integral luar, lalu menyebutkan peubah yang dibekukan pada tiap tahap.",
        [
            "Integral dalam terhadap satu peubah",
            "Peubah lain diperlakukan sebagai tetapan",
            "Contoh integral x y terhadap y lalu x",
        ],
        "Integral berurutan dikerjakan dari dalam ke luar. Pada integral dalam, peubah integrasinya bergerak sedangkan "
        "peubah lain diperlakukan sebagai tetapan.",
        "Pertama kerjakan integral dalam dengan membekukan peubah lain, lalu masukkan hasilnya ke integral luar, kemudian "
        "evaluasi, misalnya x y pada persegi satuan.",
        "Contoh: pada persegi 0 ≤ x, y ≤ 1, integral x y terhadap y memberi x/2, lalu terhadap x memberi 1/4. Latihan: "
        "hitung integral x + y pada persegi yang sama.",
        "Pembahasan tidak membahas integran yang tidak memiliki antiturunan dasar; kasus itu masuk Bab 5.",
        "Subbab ini memakai integral tentu Buku 10 Bab 2 dan turunan parsial Buku 16 Bab 2.",
        "Mengintegralkan kedua peubah sekaligus, sehingga hasilnya kehilangan satu tahap evaluasi.",
        S1,
    ),
    s(
        "Batas konstan pada persegi panjang",
        "Pembaca mampu memasang batas konstan pada persegi panjang, lalu mengevaluasi hasilnya secara berurutan.",
        [
            "Batas dalam berupa konstanta",
            "Batas luar juga berupa konstanta",
            "Contoh x² y pada 0 ≤ x ≤ 2, 0 ≤ y ≤ 3",
        ],
        "Pada persegi panjang, kedua batas berupa konstanta sehingga urutan pengerjaan bebas. Hasil integral dalam menjadi "
        "fungsi satu peubah yang kemudian diintegralkan pada batas luarnya.",
        "Pertama pasang batas dalam, lalu evaluasi pada batas itu, kemudian pasang batas luar, misalnya x² y pada "
        "0 ≤ x ≤ 2 dan 0 ≤ y ≤ 3.",
        "Contoh: x² y pada 0 ≤ x ≤ 2 dan 0 ≤ y ≤ 3 bernilai (8/3)·(9/2) = 12. Latihan: hitung x y² pada persegi yang sama.",
        "Pembahasan tidak membahas persegi panjang yang batasnya tak hingga; bentuk itu menjadi integral tak wajar.",
        "Subbab ini memakai batas integral tentu Buku 10 Bab 2.",
        "Menukar batas ke peubah yang salah, sehingga hasil evaluasinya tidak bermakna.",
        S2,
    ),
    s(
        "Memisahkan integran yang berbentuk hasil kali",
        "Pembaca mampu memisahkan integran hasil kali dua fungsi satu peubah, lalu mengevaluasi kedua integral terpisah.",
        [
            "Bentuk f(x) g(y) pada persegi",
            "Pemisahan menjadi dua integral tentu",
            "Contoh x² y³ pada persegi satuan",
        ],
        "Pada persegi panjang, integran berbentuk hasil kali fungsi satu peubah dapat dipisah menjadi hasil kali dua "
        "integral tentu. Pemisahan itu hanya berlaku bila batasnya konstan.",
        "Pertama pisahkan faktornya, lalu integralkan masing-masing, kemudian kalikan hasilnya, misalnya x² y³ pada persegi "
        "satuan memberi (1/3)(1/4).",
        "Contoh: x² y³ pada 0 ≤ x, y ≤ 1 bernilai 1/12 setelah dipisah menjadi dua integral. Latihan: hitung x y² pada "
        "persegi 0 ≤ x ≤ 2, 0 ≤ y ≤ 1 dengan cara pemisahan.",
        "Pembahasan tidak membahas pemisahan pada batas bergantung peubah; bentuk itu harus dikerjakan berurutan.",
        "Subbab ini memakai Subbab A dan kelinearan Subbab D Bab 1.",
        "Memisahkan integral pada wilayah yang batasnya bergantung peubah, sehingga hasilnya keliru.",
        S3,
    ),
    s(
        "Urutan pengerjaan dan penulisan dA",
        "Pembaca mampu memilih urutan pengerjaan, lalu menuliskan dA sesuai urutan yang dipakai.",
        [
            "Penulisan dx dy dan dy dx",
            "Kesesuaian urutan dengan lambang diferensial",
            "Contoh menuliskan ulang satu integral",
        ],
        "Lambang dA pada integral lipat dua dapat ditulis dx dy atau dy dx sesuai urutan pengerjaan. Urutan lambang harus "
        "sesuai urutan integral, mulai dari yang paling dalam.",
        "Pertama tetapkan urutan yang dipilih, lalu tulis lambang diferensialnya dari dalam ke luar, kemudian evaluasi, "
        "misalnya dy dx berarti y lebih dahulu.",
        "Contoh: pada persegi satuan, penulisan dy dx dan dx dy memberi nilai yang sama 1/4 untuk integran x y. Latihan: "
        "tuliskan ulang integral x² y pada persegi 0 ≤ x, y ≤ 2 dengan urutan berlawanan.",
        "Pembahasan tidak membahas pertukaran urutan pada batas bergantung peubah; syaratnya dibahas pada Bab 5.",
        "Subbab ini memakai notasi diferensial Buku 09 Bab 1.",
        "Menuliskan dx dy tetapi mengevaluasi terhadap y lebih dahulu, sehingga pembacaannya bertentangan.",
        S1,
    ),
    s(
        "Pemeriksaan hasil dengan taksiran kasar",
        "Pembaca mampu memeriksa hasil integral berurutan dengan taksiran kasar, lalu memperbaiki hasil yang menyimpang.",
        [
            "Taksiran dari nilai terkecil dan terbesar integran",
            "Perbandingan hasil dengan luas wilayah",
            "Contoh x y pada persegi satuan dengan hasil 0,25",
        ],
        "Hasil integral berurutan diperiksa dengan mengalikan luas wilayah dengan nilai integran terkecil dan terbesarnya. "
        "Hasil yang berada di luar selang itu pasti salah.",
        "Pertama tentukan nilai terkecil dan terbesar integran, lalu kalikan dengan luas wilayah, kemudian bandingkan, "
        "misalnya x y pada persegi satuan terletak antara 0 dan 1.",
        "Contoh: hasil 0,25 untuk x y pada persegi satuan masuk akal karena terletak antara 0 dan 1. Latihan: periksa hasil "
        "2,5 untuk integran 4 − x − y pada persegi 0 ≤ x, y ≤ 1.",
        "Pembahasan tidak membahas batas galat yang ketat; taksiran dipakai hanya sebagai pemeriksa kasar.",
        "Subbab ini memakai ketaksamaan Subbab D Bab 1.",
        "Menerima hasil di luar selang taksiran karena langkah aljabarnya tampak rapi.",
        S2,
    ),
    s(
        "Kasus batas: batas yang tertukar pada persegi",
        "Pembaca mampu mengenali batas tertukar, lalu memperbaikinya tanpa mengubah nilainya pada persegi.",
        [
            "Batas luar dan dalam yang tertukar",
            "Akibatnya pada persegi dan pada wilayah lain",
            "Contoh batas 0 sampai 3 untuk x pada persegi 0 ≤ x ≤ 2",
        ],
        "Pada persegi panjang, menukar batas luar dan dalam menghasilkan nilai berbeda karena batas itu milik peubah yang "
        "berbeda. Kekeliruan itu dikenali dari ketidaksesuaian batas dengan peubahnya.",
        "Pertama periksa peubah tiap batas, lalu cocokkan dengan lambang diferensialnya, kemudian perbaiki, misalnya batas "
        "0 sampai 2 hanya untuk x.",
        "Contoh: pada persegi 0 ≤ x ≤ 2 dan 0 ≤ y ≤ 3, menukar batas y menjadi 0 sampai 2 mengubah hasil 12 menjadi 16/3 ≈ "
        "5,33. "
        "Latihan: hitung dampak penukaran pada integran x² y.",
        "Pembahasan tidak membahas batas yang memang bergantung peubah; kekeliruan itu dibahas pada Bab 15.",
        "Subbab ini memakai Subbab B dan menutup rangkaian batas konstan.",
        "Menganggap batas luar dan dalam dapat ditukar bebas, sehingga nilai integralnya berubah.",
        S3,
    ),
)
