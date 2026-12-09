# -*- coding: utf-8 -*-
"""bab17_c10.py — Bab 10 Buku 17: Aplikasi Turunan Berarah dalam Fisika dan Ekonomi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 aplikasi turunan berarah."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 aplikasi gradien."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 aplikasi turunan berarah."

BAB = bab(
    "Aplikasi Turunan Berarah dalam Fisika dan Ekonomi",
    "Bab ini menerapkan turunan berarah pada medan suhu, medan potensial, dan fungsi biaya bermasukan banyak. Setiap "
    "kasus dibaca sebagai rumus, diturunkan pada arah yang diminta, lalu ditafsirkan dengan satuannya.",
    "Tanpa pembahasan persamaan medan fisika dan tanpa optimasi berkendala; kedua hal itu di luar cakupan bab ini.",
    s(
        "Medan suhu dan arah perubahan tercepat",
        "Pembaca mampu menentukan arah perubahan suhu tercepat pada pelat, lalu menafsirkan lajunya dengan satuan.",
        [
            "Suhu sebagai fungsi dua posisi",
            "Arah perubahan tercepat sebagai gradien",
            "Contoh T(x, y) = 100 − x² − 4y²",
        ],
        "Pada medan suhu, arah perubahan tercepat ditentukan oleh gradien suhunya. Besar lajunya adalah norma gradien itu, "
        "dan satuannya derajat per satuan panjang.",
        "Pertama susun gradien suhunya, lalu tentukan arahnya, kemudian hitung normanya, misalnya T = 100 − x² − 4y² di "
        "(1, 1) memberi (−2, −8).",
        "Contoh: T(x, y) = 100 − x² − 4y² di (1, 1) memiliki ∇T = (−2, −8), sehingga suhu turun tercepat pada arah "
        "(−0,24; −0,97). Latihan: tentukan arah penurunan suhu tercepat di (2, 1).",
        "Pembahasan tidak membahas perpindahan panas dan konduksi; seluruh kasus dibatasi pada pembacaan gradien.",
        "Subbab ini memakai gradien Bab 1 dan turunan berarah Bab 3.",
        "Menyebut arah gradien sebagai arah panas mengalir, padahal panas mengalir berlawanan gradien.",
        S1,
    ),
    s(
        "Medan potensial dan gaya",
        "Pembaca mampu membaca medan potensial melalui gradiennya, lalu menyimpulkan arah gaya yang bekerja.",
        [
            "Potensial sebagai fungsi tiga posisi",
            "Arah gaya berlawanan gradien potensial",
            "Contoh V(x, y, z) = x² + y² + z²",
        ],
        "Medan potensial memberi arah gaya melalui gradiennya, dengan gaya bergerak berlawanan arah gradien potensial. "
        "Pembacaan itu memakai gradien tiga komponen.",
        "Pertama hitung gradien potensialnya, lalu balik tandanya untuk arah gaya, kemudian tafsirkan, misalnya "
        "V = x² + y² + z² memberi gaya menuju titik asal.",
        "Contoh: V(x, y, z) = x² + y² + z² memiliki ∇V = (2x, 2y, 2z), sehingga gaya berarah menuju titik asal. Latihan: "
        "tentukan arah gaya pada V = x² + 4y² + z² di (1, 1, 1).",
        "Pembahasan tidak membahas hukum Newton dan energi mekanik; tafsir dibatasi pada arah gradien.",
        "Subbab ini memakai Subbab A dan gradien tiga komponen Bab 9.",
        "Menyebut gaya searah gradien potensial, sehingga arahnya terbalik.",
        S2,
    ),
    s(
        "Fungsi biaya bermasukan banyak",
        "Pembaca mampu menghitung turunan berarah fungsi biaya bermasukan banyak, lalu menafsirkan hasilnya sebagai laju "
        "biaya.",
        [
            "Biaya sebagai fungsi beberapa masukan",
            "Arah perubahan masukan yang diberikan",
            "Contoh C(x, y) = 4x + 6y + 0,5xy",
        ],
        "Fungsi biaya bermasukan banyak dihitung turunan berarahnya pada arah perubahan masukan yang diberikan. Hasilnya "
        "menyatakan laju biaya per satuan panjang perubahan masukan itu.",
        "Pertama hitung gradien biayanya, lalu normalkan arah perubahannya, kemudian kalikan titik keduanya, misalnya "
        "C = 4x + 6y + 0,5xy di (20, 10) memberi (9, 16).",
        "Contoh: C(x, y) = 4x + 6y + 0,5xy di (20, 10) memiliki gradien (9, 16), sehingga pada arah (0,6; 0,8) laju "
        "biayanya 18,2. Latihan: hitung laju biaya pada arah (1, 0) di titik yang sama.",
        "Pembahasan tidak membahas pemilihan arah yang paling murah; pemilihan itu memerlukan optimasi Buku 18.",
        "Subbab ini memakai Subbab A dan tafsir laju Buku 16 Bab 19.",
        "Menjumlahkan kedua komponen gradien tanpa menormalkan arah, sehingga lajunya tidak sesuai arah.",
        S3,
    ),
    s(
        "Arah perubahan dengan laju nol pada model",
        "Pembaca mampu menentukan arah perubahan yang membuat laju model nol, lalu menafsirkannya sebagai arah tanpa "
        "perubahan biaya.",
        [
            "Arah tegak lurus gradien",
            "Tafsir laju nol pada model biaya",
            "Contoh C(x, y) = 4x + 6y + 0,5xy di (20, 10)",
        ],
        "Arah dengan laju nol adalah arah tegak lurus gradien model. Pada model biaya, arah itu menyatakan pergeseran "
        "masukan yang tidak mengubah biaya secara lokal.",
        "Pertama hitung gradien modelnya, lalu susun vektor tegak lurusnya, kemudian periksa lajunya, misalnya (9, 16) "
        "memberi arah (0,87; −0,49).",
        "Contoh: pada C(x, y) = 4x + 6y + 0,5xy di (20, 10), arah (16, −9) yang dinormalkan memberi laju biaya nol. "
        "Latihan: tentukan arah laju nol pada C(x, y) = 3x + 5y di titik mana pun.",
        "Pembahasan tidak membahas arah nol pada seluruh domain; hasil itu hanya berlaku lokal di satu titik.",
        "Subbab ini memakai Subbab C dan turunan berarah nol Bab 4.",
        "Menyimpulkan laju nol berlaku untuk semua titik, padahal arahnya bergantung titik.",
        S1,
    ),
    s(
        "Kasus batas: model yang tidak dapat diturunkan di satu titik",
        "Pembaca mampu mengenali model yang tidak dapat diturunkan di satu titik, lalu memilih cara membaca yang tetap "
        "sah.",
        [
            "Sudut tajam pada model biaya bertingkat",
            "Pembacaan pada titik di sekitar sudut",
            "Contoh biaya dengan potongan harga",
        ],
        "Sebagian model memiliki sudut tajam akibat potongan harga atau batas kapasitas. Di titik sudut itu gradiennya "
        "tidak terdefinisi, sehingga pembacaan dilakukan pada titik di sekitarnya.",
        "Pertama periksa apakah modelnya mulus di titik itu, lalu pilih titik di sekitarnya bila tidak, kemudian tafsirkan "
        "hasilnya, misalnya potongan harga menimbulkan sudut.",
        "Contoh: biaya dengan potongan harga di atas 100 unit memiliki sudut tajam di 100 unit, sehingga lajunya dibaca "
        "terpisah di 99 dan 101 unit. Latihan: sebutkan dua titik baca untuk model dengan batas kapasitas 50 unit.",
        "Pembahasan tidak membahas turunan sepihak secara formal; pembacaan dilakukan pada titik di kedua sisi sudut.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi turunan berarah.",
        "Memaksa menghitung gradien di titik sudut, sehingga hasilnya tidak bermakna.",
        S2,
    ),
)
