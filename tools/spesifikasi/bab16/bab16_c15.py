# -*- coding: utf-8 -*-
"""bab16_c15.py — Bab 15 Buku 16: Kesalahan Umum Turunan Parsial dan Diferensial Total."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Kesalahan Umum Turunan Parsial dan Diferensial Total",
    "Bab ini menghimpun kekeliruan yang paling sering muncul pada turunan parsial dan diferensial total. Setiap "
    "kekeliruan disertai pemeriksa sederhana agar dapat ditemukan sebelum jawaban dikumpulkan.",
    "Tanpa pembahasan kekeliruan pada integral lipat dan medan vektor; kekeliruan itu dibahas pada Buku 19 sampai "
    "Buku 21.",
    s(
        "Mengunci peubah yang seharusnya bergerak",
        "Pembaca mampu menemukan kekeliruan penguncian peubah, lalu memperbaikinya dengan menyebut arah turunannya.",
        [
            "Arah turunan yang tidak sesuai lambang",
            "Peubah yang dikunci berubah tanpa disadari",
            "Contoh ∂/∂x dari x²y yang ditulis 2xy²",
        ],
        "Kekeliruan penguncian muncul bila peubah yang seharusnya bergerak justru dikunci, atau sebaliknya. Lambang "
        "turunan menunjukkan peubah mana yang bergerak.",
        "Pertama periksa lambangnya, lalu tentukan peubah yang bergerak, kemudian turunkan ulang suku demi suku, misalnya "
        "x²y terhadap x memberi 2xy.",
        "Contoh: ∂/∂x dari x²y adalah 2xy, bukan 2xy², karena y dikunci sebagai pengali. Latihan: tentukan ∂/∂y dari "
        "x²y + y³.",
        "Pembahasan tidak membahas kekeliruan notasi turunan total; pembahasan dibatasi pada lambang parsial.",
        "Subbab ini memakai turunan parsial Bab 2 dan aturan dasar Bab 3.",
        "Menurunkan peubah yang dikunci, sehingga muncul pangkat yang tidak seharusnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 kekeliruan penguncian "
        "peubah.",
    ),
    s(
        "Mencampur notasi turunan parsial dan total",
        "Pembaca mampu membedakan notasi turunan parsial dari turunan total, lalu memilih notasi yang sesuai dengan "
        "pertanyaannya.",
        [
            "Lambang ∂ untuk satu arah",
            "Lambang d untuk satu peubah saja",
            "Contoh dz/dt pada z = x(t)y",
        ],
        "Lambang ∂ dipakai untuk turunan terhadap satu peubah dengan peubah lain dikunci. Lambang d dipakai bila fungsi "
        "hanya bergantung pada satu peubah, termasuk setelah substitusi.",
        "Pertama periksa berapa peubah yang memengaruhi fungsi, lalu pilih lambangnya, kemudian tulis hasilnya, misalnya "
        "z = xy dengan x = x(t) memerlukan dz/dt.",
        "Contoh: z = xy dengan x bergantung t menuliskan dz/dt = y x'(t) dan bukan ∂z/∂t yang tidak bermakna. Latihan: "
        "tentukan lambang yang tepat untuk laju C terhadap waktu bila kedua peubahnya bergantung waktu.",
        "Pembahasan tidak membahas notasi turunan tingkat tinggi secara rinci; notasi itu hanya disebut sebagai perluasan.",
        "Subbab ini memakai aturan rantai Bab 9 dan notasi turunan Bab 5.",
        "Memakai lambang ∂ pada fungsi satu peubah, sehingga arti lambangnya menjadi kabur.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 kekeliruan notasi.",
    ),
    s(
        "Menjumlahkan galat tanpa nilai mutlak",
        "Pembaca mampu menemukan kekeliruan penjumlahan galat tanpa nilai mutlak, lalu memperbaikinya dengan batas "
        "terburuk.",
        [
            "Sumbangan galat yang dapat saling meniadakan",
            "Nilai mutlak sebagai batas terburuk",
            "Contoh luas p q dengan galat berlawanan tanda",
        ],
        "Galat hasil harus dijumlahkan dengan nilai mutlak agar sumbangannya tidak saling meniadakan. Penjumlahan tanpa "
        "nilai mutlak memberi batas yang terlalu kecil.",
        "Pertama periksa apakah nilai mutlak dipakai, lalu jumlahkan sumbangan tiap peubah, kemudian bandingkan dengan "
        "perubahan sebenarnya, misalnya luas p q memberi q Δp + p Δq.",
        "Contoh: luas 4 × 5 dengan galat 0,1 pada tiap sisi memiliki batas galat 0,9, bukan 0,1 karena suku berlawanan "
        "tanda. Latihan: hitung batas galat volume 2 × 3 × 4 dengan galat 0,1.",
        "Pembahasan tidak membahas galat yang saling bergantung secara statistik; seluruh galat dibaca sebagai batas.",
        "Subbab ini memakai propagasi galat Bab 8 dan nilai mutlak Buku 01 Bab 2.",
        "Menganggap galat berlawanan tanda saling meniadakan, sehingga batas galat dilaporkan terlalu kecil.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 kekeliruan nilai mutlak "
        "galat.",
    ),
    s(
        "Menyimpulkan keterdiferensialan dari turunan parsial",
        "Pembaca mampu menemukan kekeliruan penyimpulan keterdiferensialan, lalu memperbaikinya dengan pemeriksaan sisa.",
        [
            "Turunan parsial sebagai syarat lemah",
            "Pemeriksaan sisa terhadap jarak",
            "Contoh xy/(x² + y²) di titik asal",
        ],
        "Keberadaan turunan parsial tidak menjamin keterdiferensialan penuh. Pemeriksaan tambahan berupa batas sisa "
        "terhadap jarak diperlukan sebelum menyimpulkan.",
        "Pertama periksa turunan parsialnya, lalu periksa batas sisanya, kemudian simpulkan, misalnya xy/(x² + y²) gagal "
        "pada langkah kedua.",
        "Contoh: f(x, y) = xy/(x² + y²) memiliki kedua turunan parsial nol di titik asal tetapi tidak terdiferensialkan "
        "penuh di sana. Latihan: periksa keterdiferensialan x²y/(x² + y²) di titik asal.",
        "Pembahasan tidak membahas bukti formal keterdiferensialan; pemeriksaan memakai batas sisa.",
        "Subbab ini memakai keterdiferensialan Bab 13 dan ketakterturunan Bab 6.",
        "Menganggap turunan parsial yang ada sudah cukup, sehingga pendekatan linear dipakai pada fungsi yang tidak sah.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 kekeliruan keterdiferensialan.",
    ),
    s(
        "Daftar periksa sebelum jawaban dikumpulkan",
        "Pembaca mampu menjalankan daftar periksa akhir, lalu memutuskan apakah jawaban turunan sudah layak dikumpulkan.",
        [
            "Pemeriksaan arah, lambang, dan tanda",
            "Pemeriksaan dengan nilai di satu titik",
            "Contoh daftar periksa empat butir",
        ],
        "Daftar periksa akhir memuat empat butir: arah turunan, lambang, tanda, dan satu nilai pembanding di titik uji. "
        "Keempatnya menangkap sebagian besar kekeliruan pada bab ini.",
        "Pertama periksa arahnya, lalu lambangnya, kemudian tandanya, dan terakhir nilai di satu titik, misalnya 2xy di "
        "(1, 2) bernilai 4.",
        "Contoh: hasil ∂/∂x dari x²y adalah 2xy yang di (1, 2) bernilai 4, sesuai hasil bagi selisih kecil. Latihan: "
        "jalankan daftar periksa pada ∂/∂y dari x²y + y³.",
        "Pembahasan tidak membahas penilaian jawaban secara formal; daftar periksa dipakai sendiri oleh pembaca.",
        "Subbab ini memakai seluruh bab dan menutup rangkaian kesalahan umum.",
        "Melampaui daftar periksa karena jawaban tampak wajar, sehingga kekeliruan tanda tetap lolos.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 daftar periksa turunan.",
    ),
)
