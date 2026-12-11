# -*- coding: utf-8 -*-
"""bab16_c04.py — Bab 4 Buku 16: Turunan Parsial Fungsi Berpangkat Variabel."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Turunan Parsial Fungsi Berpangkat Variabel",
    "Bab ini menurunkan fungsi yang berbentuk u pangkat v, yaitu pangkat yang bergantung pada peubah. Logaritma dipakai "
    "sebagai jembatan agar aturan pangkat dan aturan hasil kali dapat dipakai bersama.",
    "Tanpa pembahasan fungsi berpangkat variabel yang bernilai negatif pada basisnya; seluruh contoh memakai basis "
    "positif agar logaritma terdefinisi.",
    s(
        "Bentuk u pangkat v dan syarat basis positif",
        "Pembaca mampu mengenali bentuk u pangkat v, lalu menyebutkan syarat yang membuatnya dapat diturunkan dengan "
        "logaritma.",
        [
            "Basis dan pangkat yang keduanya bergantung peubah",
            "Syarat basis positif",
            "Contoh x^y dan (x² + 1)^y",
        ],
        "Fungsi berpangkat variabel berbentuk u^v dengan u dan v keduanya bergantung pada peubah. Penurunan dengan "
        "logaritma mensyaratkan basis u bernilai positif.",
        "Pertama periksa basis dan pangkatnya, lalu pastikan basisnya positif, kemudian siapkan bentuk logaritmanya, "
        "misalnya x^y memerlukan x > 0.",
        "Contoh: x^y dan (x² + 1)^y keduanya berbentuk u pangkat v dengan basis positif untuk x > 0. Latihan: sebutkan "
        "syarat basis pada (2x − 1)^y.",
        "Pembahasan tidak membahas penurunan tanpa logaritma untuk basis negatif; bentuk itu ditandai di luar cakupan.",
        "Subbab ini memakai aturan pangkat Bab 3 dan logaritma Buku 06.",
        "Memakai aturan pangkat biasa pada pangkat variabel, sehingga hasilnya kehilangan suku logaritma.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 pangkat variabel.",
    ),
    s(
        "Logaritma sebagai jembatan penurunan",
        "Pembaca mampu menurunkan u pangkat v dengan mengambil logaritma lebih dahulu, lalu menyusun hasil akhirnya.",
        [
            "Pengambilan logaritma pada kedua ruas",
            "Penurunan implisit setelah logaritma",
            "Contoh f(x, y) = x^y",
        ],
        "Mengambil logaritma mengubah pangkat menjadi hasil kali, sehingga aturan hasil kali dapat dipakai. Setelah "
        "diturunkan, hasilnya dikalikan kembali dengan fungsi asalnya.",
        "Pertama ambil logaritma, lalu turunkan terhadap peubah yang diminta, kemudian kalikan dengan fungsi asalnya, "
        "misalnya x^y terhadap x memberi x^y · (y/x).",
        "Contoh: f(x, y) = x^y memberi ∂f/∂x = y x^(y−1) dan ∂f/∂y = x^y ln x. Latihan: hitung ∂f/∂y dari f(x, y) = "
        "(x² + 1)^y.",
        "Pembahasan tidak memakai diferensial logaritma secara formal; langkahnya ditulis sebagai penurunan biasa setelah "
        "pengambilan logaritma.",
        "Subbab ini memakai Subbab A dan aturan hasil kali Bab 3.",
        "Lupa mengalikan kembali dengan fungsi asalnya, sehingga hasilnya kehilangan faktor x^y.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 penurunan dengan logaritma.",
    ),
    s(
        "Turunan parsial terhadap pangkat dan terhadap basis",
        "Pembaca mampu membedakan hasil penurunan terhadap basis dari hasil penurunan terhadap pangkat, lalu "
        "menjelaskan sebab perbedaannya.",
        [
            "Penurunan terhadap basis memakai aturan pangkat",
            "Penurunan terhadap pangkat memakai logaritma",
            "Contoh x^y pada kedua arah",
        ],
        "Penurunan terhadap basis memakai aturan pangkat biasa karena pangkatnya dianggap tetap. Penurunan terhadap "
        "pangkat memakai logaritma karena basisnya dianggap tetap.",
        "Pertama tentukan peubah yang bergerak, lalu pilih aturannya, kemudian tulis hasilnya, misalnya x^y terhadap x "
        "memberi y x^(y−1) dan terhadap y memberi x^y ln x.",
        "Contoh: pada f(x, y) = x^y, turunan terhadap x adalah y x^(y−1) dan turunan terhadap y adalah x^y ln x. Latihan: "
        "tentukan kedua turunan parsial dari 2^y x.",
        "Pembahasan tidak membahas fungsi berpangkat variabel yang basisnya juga memuat pangkat; bentuk itu disusun "
        "bertahap dengan logaritma.",
        "Subbab ini memakai Subbab B dan aturan pangkat Bab 3.",
        "Memakai aturan yang sama untuk kedua arah, sehingga salah satu hasilnya keliru.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 dua arah pangkat "
        "variabel.",
    ),
    s(
        "Pemeriksaan hasil dengan nilai di satu titik",
        "Pembaca mampu memeriksa hasil turunan pangkat variabel dengan menghitung nilai di satu titik, lalu membandingkan "
        "dengan hasil bagi selisih.",
        [
            "Substitusi titik setelah penurunan",
            "Perbandingan dengan hasil bagi selisih kecil",
            "Contoh x^y di titik (2, 3)",
        ],
        "Hasil turunan pangkat variabel diperiksa dengan memasukkan satu titik yang mudah dihitung. Nilainya harus dekat "
        "dengan hasil bagi selisih yang dihitung pada titik yang sama.",
        "Pertama substitusikan titiknya, lalu hitung hasil bagi selisih kecil, kemudian bandingkan keduanya, misalnya "
        "x^y terhadap y di (2, 3) bernilai 8 ln 2 ≈ 5,55.",
        "Contoh: f(x, y) = x^y di (2, 3) memberi ∂f/∂y = 8 ln 2 ≈ 5,55, dan hasil bagi selisih dengan h = 0,01 mendekati "
        "nilai itu. Latihan: hitung ∂f/∂x di titik yang sama.",
        "Pembahasan tidak membahas ketelitian pemeriksaan; satu titik dengan h kecil sudah cukup.",
        "Subbab ini memakai Subbab B dan C serta pemeriksaan hasil Bab 2.",
        "Memakai titik dengan basis nol atau negatif, sehingga nilai logaritmanya tidak terdefinisi.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.2 pemeriksaan turunan pangkat variabel.",
    ),
    s(
        "Kasus batas: pangkat variabel dengan basis satu",
        "Pembaca mampu menangani pangkat variabel yang basisnya bernilai satu, lalu menjelaskan hasil turunannya.",
        [
            "Basis satu yang membuat fungsi bernilai tetap",
            "Turunan fungsi tetap sebagai nol",
            "Contoh 1^y dan (cos²x + sin²x)^y",
        ],
        "Basis yang bernilai satu membuat fungsi berpangkat variabel bernilai tetap, sehingga turunannya nol terhadap "
        "setiap peubah. Bentuk itu perlu dikenali sebelum logaritma dipakai.",
        "Pertama periksa apakah basisnya bernilai satu, lalu simpulkan fungsinya tetap, kemudian tulis turunannya nol, "
        "misalnya 1^y bernilai tetap 1.",
        "Contoh: 1^y bernilai 1 untuk setiap y sehingga turunannya nol, dan (cos²x + sin²x)^y juga bernilai 1. Latihan: "
        "tentukan turunan (2 − 1)^y terhadap y.",
        "Pembahasan tidak membahas basis yang berubah tanda; seluruh contoh memakai basis positif atau bernilai satu.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian pangkat variabel.",
        "Memakai rumus logaritma pada basis satu, sehingga muncul hasil yang tidak nol padahal fungsinya tetap.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 kasus tepi pangkat variabel.",
    ),
)
