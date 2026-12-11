# -*- coding: utf-8 -*-
"""bab38_c08.py — Bab 8 Buku 38: Transversalitas dan Ujung yang Bebas."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Notes: Natural Boundary Conditions*, syarat ujung bebas dan transversalitas."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan syarat batas alami."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan masalah nilai batas."
S4 = "Paul's Online Math Notes, *Differential Equations — Boundary Value Problems*, syarat batas pada persamaan orde dua."

BAB = bab(
    "Transversalitas dan Ujung yang Bebas",
    "Bab ini menangani masalah variasi yang ujungnya tidak terikat, sehingga syarat tambahan muncul dari variasi di ujung itu.",
    "Pembahasan dibatasi pada satu ujung bebas dengan ujung lainnya terikat. Ujung yang bebas bergerak sepanjang kurva tertentu "
    "hanya disinggung sebagai catatan.",
    s(
        "Mengapa ujung bebas menuntut syarat tambahan",
        "Pembaca mampu menjelaskan mengapa ujung bebas menuntut syarat tambahan.",
        ["Suku batas tidak hilang", "Syarat alami", "Jumlah syarat"],
        "Pada masalah dengan ujung bebas, variasi di ujung itu tidak harus lenyap sehingga suku batasnya tidak hilang dengan "
        "sendirinya. Suku batas itu memberi syarat tambahan yang disebut syarat alami.",
        "Tandai ujung yang bebas, periksa suku batasnya, lalu susun syarat tambahan yang muncul.",
        "Contoh: masalah panjang busur dengan satu ujung bebas menuntut turunan fungsinya nol di ujung itu. Latihan: tentukan "
        "syarat untuk masalah dengan kedua ujung bebas.",
        "Pembahasan tidak membahas ujung bebas yang terletak pada kurva; ujung bebas pada garis vertikal dipakai.",
        "Subbab ini melanjutkan suku batas Bab 4 dan menjadi gagasan utama bab.",
        "Memakai syarat batas biasa pada ujung bebas sehingga syaratnya berlebihan.",
        S1,
    ),
    s(
        "Syarat alami pada ujung bebas",
        "Pembaca mampu menurunkan syarat alami pada ujung bebas.",
        ["Turunan parsial di ujung", "Nilai nol", "Tafsiran"],
        "Syarat alami menyatakan bahwa turunan parsial pembobot terhadap turunan fungsi bernilai nol di ujung yang bebas. Syarat "
        "itu menggantikan penetapan nilai fungsi di ujung tersebut.",
        "Ambil suku batasnya, tuntut suku itu lenyap, lalu tuliskan syarat yang diperoleh.",
        "Contoh: pada masalah panjang busur, syarat alami menuntut turunan fungsi bernilai nol di ujung bebas sehingga lintasannya "
        "mendatar di sana. Latihan: turunkan syarat alami untuk pembobot fungsi kuadrat ditambah turunan kuadrat.",
        "Pembahasan tidak membahas ujung bebas dengan pembobot yang lenyap; kasus wajar dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi hasil utama bab.",
        "Menyamakan syarat alami dengan syarat batas biasa sehingga nilainya keliru.",
        S2,
    ),
    s(
        "Transversalitas pada ujung yang bergerak",
        "Pembaca mampu menjelaskan gagasan transversalitas pada ujung yang bergerak.",
        ["Ujung sepanjang kurva", "Arah lintasan", "Sudut potong"],
        "Bila ujung bebas dibatasi bergerak sepanjang suatu kurva, syarat tambahannya memuat arah kurva itu. Syarat semacam itu "
        "disebut syarat transversalitas dan biasanya menyatakan bahwa lintasan optimal memotong kurva itu tegak lurus.",
        "Tentukan kurva tempat ujung bergerak, susun suku batasnya, lalu tafsirkan syarat yang diperoleh sebagai sudut potong.",
        "Contoh: masalah terpendek dari titik ke kurva diselesaikan oleh lintasan yang memotong kurva itu tegak lurus. Latihan: "
        "tentukan arah potong bila kurvanya berupa garis miring.",
        "Pembahasan tidak membahas kurva yang tidak dapat ditulis sebagai fungsi; bentuk sederhana dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi perluasan syarat alami.",
        "Mengabaikan arah kurva sehingga syarat alaminya dipakai apa adanya.",
        S4,
    ),
    s(
        "Menyelesaikan masalah dengan ujung bebas",
        "Pembaca mampu menyelesaikan masalah variasi dengan satu ujung bebas.",
        ["Solusi umum", "Syarat batas terikat", "Syarat alami"],
        "Penyelesaian menuntut penerapan syarat batas di ujung terikat dan syarat alami di ujung bebas. Kedua syarat itu dipakai "
        "untuk menentukan kedua konstantanya.",
        "Tulis solusi umumnya, terapkan syarat di ujung terikat, terapkan syarat alami, lalu tentukan konstantanya.",
        "Contoh: masalah dengan ujung terikat di nol dan ujung bebas di satu memberi lintasan mendatar dengan kemiringan nol di "
        "ujung bebas. Latihan: selesaikan masalah serupa dengan ujung bebas di dua.",
        "Pembahasan tidak membahas kasus dengan dua ujung bebas sekaligus; satu ujung bebas dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi latihan penerapan.",
        "Memakai dua syarat batas biasa sehingga syarat alaminya terlewat.",
        S3,
    ),
    s(
        "Menafsirkan hasil ujung bebas",
        "Pembaca mampu menafsirkan hasil masalah dengan ujung bebas.",
        ["Kemiringan di ujung", "Bentuk lintasan", "Batas tafsiran"],
        "Hasil masalah dengan ujung bebas biasanya berupa lintasan yang mendatar atau memotong tegak lurus di ujung itu. Tafsiran "
        "itu dibatasi oleh asumsi bahwa ujungnya benar-benar bebas.",
        "Baca kemiringan di ujungnya, hubungkan dengan bentuk lintasan, lalu sebutkan batas asumsinya.",
        "Contoh: lintasan mendatar di ujung bebas menandakan tidak ada keuntungan mengubah kemiringan di titik itu. Latihan: "
        "tafsirkan hasil untuk ujung bebas pada kurva miring.",
        "Pembahasan tidak membahas ujung yang bebas tetapi terbatas oleh rintangan; kasus bebas dipakai.",
        "Subbab ini menutup Bab 8 dan menyambung ke kendala integral Bab 9.",
        "Menafsirkan kemiringan nol sebagai tanda lintasan terpendek secara umum.",
        S1,
    ),
)
