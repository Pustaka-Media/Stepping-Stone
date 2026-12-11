# -*- coding: utf-8 -*-
"""bab17_c14.py — Bab 14 Buku 17: Estimasi Nilai Permukaan di Sekitar Titik Kerja."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 galat linearisasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 sisa hampiran."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 estimasi nilai."

BAB = bab(
    "Estimasi Nilai Permukaan di Sekitar Titik Kerja",
    "Bab ini melatih memperkirakan nilai permukaan pada titik dekat dengan galat yang wajar. Perkiraan dibatasi pada "
    "linearisasi di titik kerja, dan galatnya diukur terhadap nilai sebenarnya di titik yang sama.",
    "Tanpa rumus sisa Hessian secara penuh; sisa hanya dipakai sebagai batas praktis yang dihitung dari selisih nilai, "
    "sedangkan bentuk Hessian menjadi bahan Buku 18.",
    s(
        "Perkiraan linear dan galatnya",
        "Pembaca mampu menghitung perkiraan linear beserta galatnya, lalu menyatakan hasilnya dengan batas galat.",
        [
            "Perkiraan linear di titik kerja",
            "Galat sebagai selisih nilai sebenarnya",
            "Contoh f(x, y) = x² + y² di (1,1; 1,9)",
        ],
        "Galat perkiraan linear adalah selisih antara nilai sebenarnya dan nilai perkiraan. Hasilnya dinyatakan sebagai "
        "nilai perkiraan beserta besar galatnya.",
        "Pertama hitung perkiraannya, lalu hitung nilai sebenarnya, kemudian kurangkan untuk memperoleh galatnya, misalnya "
        "x² + y² memberi 4,8 dan galat 0,02.",
        "Contoh: f(x, y) = x² + y² di (1,1; 1,9) diperkirakan 4,8 dengan galat 0,02 terhadap nilai sebenarnya 4,82. "
        "Latihan: hitung perkiraan dan galat untuk f(x, y) = xy di (2,1; 3,1) dengan titik kerja (2, 3).",
        "Pembahasan tidak membuktikan batas galat secara formal; galat dihitung langsung dari selisih nilai.",
        "Subbab ini memakai linearisasi Bab 7 dan pemeriksaan nilai Bab 5.",
        "Menuliskan galat tanpa tanda, padahal tanda galat menunjukkan arah penyimpangan.",
        S1,
    ),
    s(
        "Batas galat dari jarak titik ke titik kerja",
        "Pembaca mampu menaksir batas galat dari jarak titik ke titik kerja, lalu menjelaskan hubungan keduanya.",
        [
            "Jarak titik ke titik kerja",
            "Batas galat yang membesar sebanding jarak",
            "Contoh jarak 0,1 dan 0,5 pada f(x, y) = x² + y²",
        ],
        "Batas galat perkiraan linear membesar sebanding jarak titik ke titik kerja. Makin jauh titiknya, makin besar "
        "kemungkinan penyimpangan.",
        "Pertama hitung jarak titik ke titik kerja, lalu hitung galat sebenarnya, kemudian bandingkan keduanya, misalnya "
        "jarak 0,5 memberi galat jauh lebih besar daripada jarak 0,1.",
        "Contoh: pada f(x, y) = x² + y² dengan titik kerja (1, 2), titik berjarak 0,1 memberi galat 0,02 sedangkan titik "
        "berjarak 0,5 memberi galat 0,25. Latihan: bandingkan galat untuk jarak 0,2 dan 0,4.",
        "Pembahasan tidak memakai konstanta pembanding tetap; batas galat hanya dinyatakan membesar sebanding jarak.",
        "Subbab ini memakai Subbab A dan jarak ruang Bab 3 Buku 15.",
        "Menganggap galat tetap untuk semua jarak, sehingga titik yang jauh diperkirakan terlalu tepat.",
        S2,
    ),
    s(
        "Memilih titik kerja untuk galat terkecil",
        "Pembaca mampu memilih titik kerja yang memberi galat lebih kecil, lalu memeriksanya dengan satu hitungan.",
        [
            "Titik kerja terdekat sebagai pilihan utama",
            "Perbandingan galat dua titik kerja",
            "Contoh titik kerja (2, 3) dan (2, 2,5)",
        ],
        "Titik kerja yang lebih dekat ke titik sasaran umumnya memberi galat lebih kecil. Pemeriksaannya dilakukan dengan "
        "membandingkan galat dari dua titik kerja berbeda.",
        "Pertama pilih dua titik kerja, lalu hitung galat masing-masing, kemudian pilih yang lebih kecil, misalnya (2,3) "
        "memberi galat lebih kecil daripada (2, 2,5) untuk sasaran (2,1; 3,1).",
        "Contoh: untuk sasaran (2,1; 3,1) pada f(x, y) = xy, titik kerja (2, 3) memberi galat 0,01 sedangkan (2, 2,5) "
        "memberi galat lebih besar. Latihan: bandingkan galat titik kerja (1, 1) dan (2, 2) untuk sasaran (1,5; 1,5).",
        "Pembahasan tidak membahas pemilihan titik kerja secara sistematis; pemilihan dilakukan dengan perbandingan dua "
        "pilihan.",
        "Subbab ini memakai Subbab A dan pemilihan titik kerja Bab 7.",
        "Memilih titik kerja yang jauh tetapi angkanya bulat, sehingga galatnya besar.",
        S3,
    ),
    s(
        "Membandingkan estimasi linear dengan diferensial total",
        "Pembaca mampu membandingkan hasil estimasi linear dengan diferensial total, lalu menjelaskan mengapa keduanya "
        "sama.",
        [
            "Kesamaan koefisien kedua cara",
            "Pemeriksaan satu titik sebagai bukti",
            "Contoh f(x, y) = xy di (2, 3)",
        ],
        "Estimasi linear dan diferensial total memakai koefisien yang sama, yaitu turunan parsial di titik kerja. Karena "
        "itu hasil keduanya identik bila titik dan perubahannya sama.",
        "Pertama hitung estimasi linearnya, lalu hitung diferensial totalnya, kemudian bandingkan hasilnya, misalnya xy di "
        "(2, 3) memberi 6,5 pada kedua cara.",
        "Contoh: pada f(x, y) = xy di titik kerja (2, 3) dengan perubahan 0,1 pada tiap peubah, kedua cara memberi 6,5. "
        "Latihan: bandingkan kedua cara untuk f(x, y) = x² + y² di (1, 1) dengan perubahan 0,1.",
        "Pembahasan tidak membahas perbedaan penulisan; keduanya hanya berbeda dalam cara menyusun suku.",
        "Subbab ini memakai Subbab A dan diferensial total Buku 16 Bab 7.",
        "Menganggap kedua cara berbeda karena penulisannya berbeda, sehingga hasilnya dibandingkan secara keliru.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 estimasi dan diferensial.",
    ),
    s(
        "Menyatakan hasil estimasi secara jujur",
        "Pembaca mampu menyatakan hasil estimasi beserta batas galatnya, lalu menjelaskan arti batas itu bagi pembaca "
        "hasil.",
        [
            "Penulisan hasil beserta batas galat",
            "Batas galat sebagai jaminan penyimpangan",
            "Contoh 4,8 dengan batas 0,05",
        ],
        "Hasil estimasi dinyatakan sebagai nilai perkiraan beserta batas galatnya. Batas itu menjamin penyimpangan tidak "
        "melebihi nilai yang disebutkan selama titiknya berada dalam jarak yang dipakai.",
        "Pertama hitung perkiraannya, lalu tentukan batas galatnya, kemudian tuliskan keduanya, misalnya 4,8 dengan batas "
        "0,05.",
        "Contoh: perkiraan 4,8 dengan batas galat 0,05 menyatakan nilai sebenarnya berada antara 4,75 dan 4,85. Latihan: "
        "tuliskan pernyataan serupa untuk perkiraan 6,5 dengan batas 0,1.",
        "Pembahasan tidak membahas penulisan angka penting secara rinci; batas galat sudah memberi gambaran ketelitian.",
        "Subbab ini memakai Subbab A sampai C dan menutup rangkaian estimasi nilai.",
        "Menuliskan perkiraan tanpa batas galat, sehingga pembaca hasil tidak tahu ketelitiannya.",
        S1,
    ),
)
