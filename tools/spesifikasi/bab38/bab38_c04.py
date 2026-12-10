# -*- coding: utf-8 -*-
"""bab38_c04.py — Bab 4 Buku 38: Persamaan Euler-Lagrange untuk F(x, y, y')."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 catatan turunan fungsional."
S2 = "MIT OpenCourseWare 18.03SC, *Notes: Euler-Lagrange Equation*, penurunan persamaan Euler-Lagrange."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan turunan parsial campuran."
S4 = "Paul's Online Math Notes, *Calculus — Partial Derivatives*, turunan parsial yang dipakai pada penurunan."

BAB = bab(
    "Persamaan Euler-Lagrange untuk F(x, y, y')",
    "Bab ini menurunkan persamaan diferensial orde dua yang harus dipenuhi fungsi optimal melalui variasi kecil dan integral "
    "parsial per bagian.",
    "Pembahasan dibatasi pada pembobot yang bergantung pada x, y, dan turunan pertamanya. Pembobot dengan turunan kedua dibahas "
    "pada Bab 11.",
    s(
        "Variasi dan turunan fungsional",
        "Pembaca mampu menyusun variasi kecil dan menurunkan fungsionalnya terhadap parameter variasi.",
        ["Parameter variasi", "Turunan terhadap parameter", "Nilai di parameter nol"],
        "Fungsi pembanding ditulis sebagai y ditambah parameter variasi dikali fungsi variasi. Nilai fungsionalnya menjadi fungsi "
        "parameter itu, dan syarat stasioner menuntut turunannya nol pada parameter nol.",
        "Tulis fungsi pembandingnya, susun nilai fungsionalnya, turunkan terhadap parameternya, lalu evaluasi di parameter nol.",
        "Contoh: variasi y + εη membuat panjang busur menjadi fungsi ε yang harus stasioner di ε = 0. Latihan: susun bentuk yang "
        "sama untuk pembobot y² + turunan kuadrat.",
        "Pembahasan tidak membahas turunan fungsional secara abstrak; parameter variasi dipakai.",
        "Subbab ini melanjutkan variasi kecil Bab 2 dan menjadi langkah pertama penurunan.",
        "Menuntut turunan terhadap parameter bernilai nol untuk semua nilai parameter, bukan hanya di nol.",
        S2,
    ),
    s(
        "Integral parsial dan hilangnya suku batas",
        "Pembaca mampu menerapkan integral parsial dan menjelaskan mengapa suku batasnya hilang.",
        ["Integral parsial", "Suku batas", "Variasi lenyap di ujung"],
        "Penurunan memuat suku yang harus diintegralkan secara parsial agar turunan fungsi variasi tidak muncul. Suku batas yang "
        "muncul lenyap karena variasi bernilai nol di kedua ujung.",
        "Terapkan integral parsial, tandai suku batasnya, lalu hilangkan dengan alasan variasi lenyap di ujung.",
        "Contoh: suku turunan variasi diintegralkan secara parsial sehingga tersisa suku batas yang bernilai nol. Latihan: "
        "tentukan suku batas untuk masalah dengan ujung bebas.",
        "Pembahasan tidak membahas kasus ujung bebas secara rinci; suku batas dianggap lenyap.",
        "Subbab ini melanjutkan Subbab A dan menjadi langkah kunci penurunan.",
        "Menghilangkan suku batas tanpa alasan sehingga penurunannya tidak sah.",
        S1,
    ),
    s(
        "Bentuk akhir persamaan Euler-Lagrange",
        "Pembaca mampu menuliskan persamaan Euler-Lagrange dan menjelaskan arti tiap sukunya.",
        ["Turunan parsial terhadap y", "Turunan total terhadap x", "Turunan parsial terhadap y′"],
        "Bentuk akhirnya menyatakan bahwa turunan total dari turunan parsial pembobot terhadap turunan fungsi sama dengan turunan "
        "parsialnya terhadap fungsi itu. Persamaan itu merupakan syarat perlu bagi fungsi optimal.",
        "Tulis persamaannya, jelaskan tiap sukunya, lalu periksa apakah fungsi yang dicurigai memenuhinya.",
        "Contoh: untuk pembobot akar satu tambah kuadrat turunan, persamaannya tereduksi menjadi turunan kedua fungsi nol. "
        "Latihan: tulis persamaannya untuk pembobot y² ditambah kuadrat turunan.",
        "Pembahasan menekankan bahwa persamaan ini syarat perlu, bukan syarat cukup.",
        "Subbab ini melanjutkan Subbab B dan menjadi hasil utama bab.",
        "Menukar posisi turunan total dan turunan parsial sehingga persamaannya salah.",
        S2,
    ),
    s(
        "Menerapkan persamaan pada contoh",
        "Pembaca mampu menerapkan persamaan Euler-Lagrange pada dua contoh baku.",
        ["Contoh panjang busur", "Contoh pembobot kuadratik", "Penyelesaian"],
        "Penerapan pada panjang busur memberi persamaan turunan kedua nol dengan jawaban garis lurus. Penerapan pada pembobot "
        "kuadratik memberi persamaan linear orde dua yang jawabannya fungsi hiperbolik.",
        "Hitung turunan parsialnya, susun persamaannya, selesaikan, lalu sesuaikan dengan syarat batas.",
        "Contoh: pembobot turunan kuadrat ditambah fungsi kuadrat dengan syarat nol di nol dan satu di satu memberi sinus "
        "hiperbolik. Latihan: kerjakan contoh itu dengan nilai ujung yang berbeda.",
        "Pembahasan tidak membahas penyelesaian persamaan yang tak linear; contoh linear dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi latihan penerapan.",
        "Menyelesaikan persamaannya tanpa menerapkan syarat batas sehingga konstantanya tidak tertentu.",
        S3,
    ),
    s(
        "Memeriksa hasil dengan substitusi",
        "Pembaca mampu memeriksa hasil Euler-Lagrange dengan substitusi balik.",
        ["Substitusi ke persamaan", "Pemeriksaan syarat batas", "Nilai fungsional"],
        "Pemeriksaan dilakukan dengan mensubstitusikan jawabannya ke persamaan Euler-Lagrange, memeriksa syarat batasnya, dan "
        "membandingkan nilai fungsionalnya dengan kandidat lain.",
        "Substitusikan jawabannya, periksa syarat batasnya, hitung nilai fungsionalnya, lalu bandingkan dengan kandidat lain.",
        "Contoh: jawaban sinus hiperbolik memberi nilai fungsional sekitar 1,3130, lebih kecil daripada garis lurus yang memberi "
        "1,3333. Latihan: bandingkan dengan kandidat kubik.",
        "Pembahasan tidak membahas pembuktian minimum secara menyeluruh; perbandingan nilai dipakai.",
        "Subbab ini menutup Bab 4 dan menyambung ke identitas Beltrami Bab 5.",
        "Menerima jawaban karena memenuhi persamaan tanpa memeriksa syarat batasnya.",
        S4,
    ),
)
