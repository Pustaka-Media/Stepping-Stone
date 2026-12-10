# -*- coding: utf-8 -*-
"""bab39_c13.py — Bab 13 Buku 39: Kekonvergenan Seragam Deret Fungsi dan Akibatnya."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §9.2 deret fungsi dan uji Weierstrass."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §6.4 deret fungsi."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Series of Functions*, uji Weierstrass dan turunan per suku."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 deret pangkat."

BAB = bab(
    "Kekonvergenan Seragam Deret Fungsi dan Akibatnya",
    "Bab ini menunjukkan kapan deret fungsi mempertahankan kekontinuan dan dapat diturunkan per suku, dengan syarat-syarat yang "
    "dinyatakan tegas.",
    "Pembahasan dibatasi pada deret fungsi yang konvergen seragam dan deret pangkat sederhana. Deret Fourier tidak dibahas.",
    s(
        "Dari barisan ke deret fungsi",
        "Pembaca mampu memindahkan hasil barisan fungsi ke deret fungsi.",
        ["Jumlah bagian sebagai barisan", "Keseragaman jumlah bagian", "Kesimpulan"],
        "Deret fungsi adalah barisan jumlah bagiannya. Karena itu kekonvergenan seragam deret fungsi berarti kekonvergenan seragam "
        "barisan jumlah bagiannya, dan hasil bab sebelumnya dapat dipindahkan.",
        "Susun barisan jumlah bagiannya, periksa keseragamannya, lalu pindahkan hasil yang berlaku.",
        "Contoh: deret pangkat dengan koefisien mengecil cepat memberi jumlah bagian yang konvergen seragam. Latihan: tulis jumlah "
        "bagian ketiga untuk deret satu per dua pangkat n kali fungsi pangkat n.",
        "Pembahasan tidak membahas deret fungsi bernilai vektor; deret bernilai real dipakai.",
        "Subbab ini melanjutkan barisan fungsi Bab 11 dan menjadi jembatan.",
        "Memeriksa keseragaman tiap suku, padahal keseragaman yang diperlukan pada jumlah bagiannya.",
        S3,
    ),
    s(
        "Uji Weierstrass",
        "Pembaca mampu memakai uji Weierstrass untuk membuktikan keseragaman.",
        ["Batas suku", "Deret bilangan konvergen", "Keseragaman"],
        "Uji Weierstrass menyatakan bahwa bila setiap suku deret fungsi dibatasi oleh suku deret bilangan yang konvergen, maka "
        "deret fungsinya konvergen seragam.",
        "Cari batas tiap sukunya, tunjukkan deret batasnya konvergen, lalu simpulkan keseragamannya.",
        "Contoh: deret fungsi dengan suku dibatasi satu per dua pangkat n konvergen seragam karena deret batasnya konvergen. "
        "Latihan: periksa syarat uji untuk deret dengan batas satu per n kuadrat.",
        "Pembahasan tidak membahas uji lain seperti uji Dirichlet; uji Weierstrass dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat utama.",
        "Memakai batas yang bergantung pada titik sehingga keseragamannya tidak terbukti.",
        S1,
    ),
    s(
        "Kekontinuan jumlah deret",
        "Pembaca mampu membuktikan bahwa jumlah deret seragam fungsi kontinu tetap kontinu.",
        ["Suku kontinu", "Keseragaman", "Pemindahan limit"],
        "Bila setiap suku deret fungsi kontinu dan deretnya konvergen seragam, jumlahnya kontinu. Kesimpulan itu diperoleh dengan "
        "memindahkan limit ke dalam jumlah memakai keseragaman.",
        "Periksa kekontinuan tiap sukunya, periksa keseragamannya, lalu pindahkan limitnya ke dalam jumlah.",
        "Contoh: jumlah deret pangkat yang konvergen seragam pada selang tertutup di dalam jari-jarinya tetap kontinu. Latihan: "
        "periksa kekontinuan jumlah deret yang konvergen seragam pada selang nol sampai satu.",
        "Pembahasan tidak membahas kekontinuan pada titik ujung jari-jari; selang tertutup di dalamnya dipakai.",
        "Subbab ini melanjutkan Subbab B dan kekontinuan Bab 11.",
        "Memindahkan limit ke dalam jumlah tanpa memeriksa keseragamannya.",
        S2,
    ),
    s(
        "Turunan per suku dan syaratnya",
        "Pembaca mampu menyatakan syarat yang membolehkan turunan per suku.",
        ["Keseragaman turunan", "Konvergensi di satu titik", "Hipotesis selang"],
        "Turunan per suku dibolehkan bila deret turunannya konvergen seragam pada selang dan deret aslinya konvergen di paling "
        "sedikit satu titik. Kedua syarat itu perlu dinyatakan bersama hipotesis selangnya.",
        "Periksa keseragaman deret turunannya, periksa konvergensi di satu titik, lalu simpulkan turunan per sukunya.",
        "Contoh: deret pangkat dapat diturunkan per suku di dalam jari-jari kekonvergenannya. Latihan: periksa syarat turunan per "
        "suku untuk deret dengan suku fungsi pangkat n dibagi n kuadrat.",
        "Pembahasan tidak membahas syarat yang lebih lemah; syarat baku dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi hasil kedua.",
        "Menurunkan per suku hanya dengan alasan deret aslinya konvergen seragam, tanpa memeriksa deret turunannya.",
        S4,
    ),
    s(
        "Integral per suku",
        "Pembaca mampu menjelaskan syarat pengintegralan per suku.",
        ["Keseragaman deret", "Suku kontinu", "Penukaran limit dan integral"],
        "Pengintegralan per suku dibolehkan bila deretnya konvergen seragam dan setiap sukunya kontinu. Keseragaman itulah yang "
        "membolehkan penukaran urutan limit dan integral.",
        "Periksa keseragamannya, periksa kekontinuan sukunya, lalu tukar urutan limit dan integralnya.",
        "Contoh: deret pangkat dapat diintegralkan per suku di dalam jari-jarinya sehingga diperoleh deret antiturunannya. Latihan: "
        "tentukan syarat untuk mengintegralkan deret satu per n kuadrat kali fungsi pangkat n.",
        "Pembahasan tidak membahas integral tak wajar; integral pada selang tertutup dipakai.",
        "Subbab ini menutup Bab 13 dan menyambung ke integrabilitas Riemann Bab 14.",
        "Menukar urutan limit dan integral tanpa memeriksa keseragamannya.",
        S1,
    ),
)
