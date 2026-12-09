# -*- coding: utf-8 -*-
"""bab16_c17.py — Bab 17 Buku 16: Latihan Terpadu Turunan Parsial Orde Satu dan Orde Dua."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Latihan Terpadu Turunan Parsial Orde Satu dan Orde Dua",
    "Bab ini menggabungkan turunan orde satu dan orde dua dalam satu kumpulan soal berjenjang. Setiap butir meminta "
    "beberapa turunan sekaligus, dan pemeriksaannya dilakukan pada satu titik yang sama.",
    "Tanpa soal optimasi dan tanpa turunan berarah; kedua jenis soal itu menjadi bahan Buku 17 dan Buku 18.",
    s(
        "Latihan orde satu pada polinomial dua peubah",
        "Pembaca mampu menghitung kedua turunan parsial orde satu polinomial dua peubah, lalu memeriksanya di satu titik.",
        [
            "Penurunan suku demi suku",
            "Substitusi titik setelah penurunan",
            "Contoh f(x, y) = x³y² − 2xy + 5",
        ],
        "Polinomial dua peubah diturunkan suku demi suku dengan mengunci peubah lain. Pemeriksaan dilakukan dengan "
        "memasukkan satu titik yang mudah dihitung.",
        "Pertama turunkan terhadap x, lalu terhadap y, kemudian substitusikan titiknya, misalnya x³y² − 2xy memberi "
        "f_x = 3x²y² − 2y.",
        "Contoh: f(x, y) = x³y² − 2xy + 5 memberi f_x = 3x²y² − 2y dan f_y = 2x³y − 2x, sehingga di (1, 1) nilainya 1 "
        "dan 0. "
        "Latihan: hitung f_x dan f_y dari 2x²y³ + x di (1, 2).",
        "Pembahasan tidak membahas polinomial berderajat lebih dari empat; derajat itu sudah cukup melatih seluruh aturan.",
        "Subbab ini memakai aturan dasar Bab 3.",
        "Menurunkan konstanta 5 menjadi 5 lagi, padahal turunannya nol.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 latihan orde satu.",
    ),
    s(
        "Latihan orde satu pada hasil kali dan hasil bagi",
        "Pembaca mampu menghitung turunan parsial fungsi hasil kali dan hasil bagi, lalu menyederhanakan hasilnya.",
        [
            "Aturan hasil kali pada dua faktor",
            "Aturan hasil bagi dengan penyebut tak nol",
            "Contoh f(x, y) = (x + 2y)(x − y)",
        ],
        "Soal hasil kali dan hasil bagi memerlukan aturan khusus sebelum penyederhanaan. Penyederhanaan akhir dipakai "
        "memeriksa apakah bentuknya sudah paling ringkas.",
        "Pertama tandai pembilang dan penyebut atau kedua faktornya, lalu terapkan aturannya, kemudian sederhanakan, "
        "misalnya (x + 2y)(x − y) memberi 2x + y terhadap x.",
        "Contoh: f(x, y) = (x + 2y)(x − y) memberi f_x = 2x + y dan f_y = x − 4y. Latihan: hitung f_x dari (x² + y)/(x − y).",
        "Pembahasan tidak membahas penyederhanaan dengan pemfaktoran tingkat lanjut; hasil cukup ditulis sederhana.",
        "Subbab ini memakai aturan hasil kali dan hasil bagi Bab 3.",
        "Menurunkan kedua faktor sekaligus, sehingga hasilnya kelebihan suku.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 latihan aturan hasil kali.",
    ),
    s(
        "Latihan orde dua dan turunan campuran",
        "Pembaca mampu menghitung turunan orde dua termasuk turunan campuran, lalu memeriksa kekomutannya.",
        [
            "Empat turunan orde dua",
            "Pemeriksaan kesamaan f_xy dan f_yx",
            "Contoh f(x, y) = x³y + xy²",
        ],
        "Fungsi dua peubah yang mulus memiliki empat turunan orde dua, dengan dua di antaranya turunan campuran yang "
        "seharusnya sama. Pemeriksaan kekomutan menjadi bagian dari latihan.",
        "Pertama hitung turunan orde satu, lalu turunkan sekali lagi, kemudian bandingkan kedua turunan campuran, misalnya "
        "x³y + xy² memberi f_xx = 6xy.",
        "Contoh: f(x, y) = x³y + xy² memberi f_xx = 6xy, f_yy = 2x, dan f_xy = 3x² + 2y. Latihan: hitung keempat turunan "
        "orde dua dari x²y².",
        "Pembahasan tidak membahas turunan orde tiga; pembahasan dibatasi pada orde dua.",
        "Subbab ini memakai orde dua Bab 5.",
        "Menukar urutan pada turunan campuran lalu menganggap hasilnya berbeda, padahal fungsinya mulus.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 latihan orde dua.",
    ),
    s(
        "Latihan campuran orde satu dan diferensial total",
        "Pembaca mampu menggabungkan turunan orde satu dengan diferensial total dalam satu butir, lalu menafsirkan "
        "hasilnya.",
        [
            "Turunan parsial sebagai koefisien diferensial",
            "Penaksiran perubahan pada satu titik",
            "Contoh f(x, y) = x²y dengan perubahan kecil",
        ],
        "Butir campuran meminta turunan parsial lebih dahulu, lalu memakainya sebagai koefisien diferensial total. Hasil "
        "akhir ditafsirkan sebagai taksiran perubahan.",
        "Pertama hitung kedua turunan parsial, lalu susun diferensial totalnya, kemudian taksir perubahannya, misalnya "
        "x²y memberi 2xy dx + x² dy.",
        "Contoh: f(x, y) = x²y di (2, 3) dengan dx = 0,1 dan dy = 0,1 berubah dengan taksiran 1,6. Latihan: taksir "
        "perubahan xy² di (1, 2) dengan dx = 0,2 dan dy = 0,1.",
        "Pembahasan tidak membahas penyimpangan taksiran; penyimpangan itu dibahas pada Bab 7.",
        "Subbab ini memakai diferensial total Bab 7 dan Subbab A.",
        "Memakai turunan parsial yang salah titik, sehingga koefisiennya tidak sesuai.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 latihan campuran.",
    ),
    s(
        "Latihan berjenjang dengan pemeriksaan seragam",
        "Pembaca mampu mengerjakan satu set soal berjenjang dengan pemeriksaan seragam, lalu mencatat jenis kekeliruan "
        "yang paling sering muncul.",
        [
            "Jenjang soal dari mudah ke sulit",
            "Pemeriksaan seragam di satu titik",
            "Contoh empat soal dengan titik uji sama",
        ],
        "Soal berjenjang disusun dari yang paling sederhana ke yang paling rumit, dengan satu titik uji yang sama untuk "
        "seluruh butir. Pemeriksaan seragam memudahkan pembandingan hasil.",
        "Pertama kerjakan butir termudah, lalu naik ke butir yang lebih rumit, kemudian periksa semuanya di titik yang "
        "sama, misalnya titik (1, 1) untuk seluruh butir.",
        "Contoh: empat butir tentang x²y, xy², x²y², dan x³y diperiksa di titik (1, 1) yang memberi nilai turunan 2, 1, 2, "
        "dan 3. Latihan: periksa f_x dari xy³ di titik (1, 1).",
        "Pembahasan tidak membahas penilaian otomatis; pemeriksaan dikerjakan sendiri dengan satu titik uji.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu.",
        "Memakai titik uji berbeda pada tiap butir, sehingga hasilnya tidak dapat dibandingkan.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 latihan berjenjang.",
    ),
)
