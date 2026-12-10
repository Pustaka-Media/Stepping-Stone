# -*- coding: utf-8 -*-
"""bab17_c05.py — Bab 5 Buku 17: Bidang Singgung Permukaan Grafik dan Persamaannya."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 bidang singgung."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 bidang singgung grafik."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 bidang singgung."

BAB = bab(
    "Bidang Singgung Permukaan Grafik dan Persamaannya",
    "Bab ini menyusun persamaan bidang singgung permukaan z = f(x, y) dari turunan parsial di titik singgung. Bidang "
    "itu dipakai sebagai pengganti permukaan di sekitar titik kerja.",
    "Tanpa pembahasan bidang singgung pada permukaan implisit dan tanpa rumus galat; keduanya menjadi bahan Bab 6 dan "
    "Bab 14.",
    s(
        "Persamaan bidang singgung dari turunan parsial",
        "Pembaca mampu menyusun persamaan bidang singgung permukaan grafik, lalu memeriksanya dengan titik singgung.",
        [
            "Bentuk z = f(a, b) + f_x (x − a) + f_y (y − b)",
            "Pemeriksaan dengan titik singgung",
            "Contoh f(x, y) = x² + y² di (1, 2)",
        ],
        "Bidang singgung permukaan z = f(x, y) di titik (a, b) memiliki persamaan z sama dengan nilai fungsi ditambah "
        "kedua turunan parsial dikali selisih koordinatnya.",
        "Pertama hitung nilai fungsi dan kedua turunan parsial di titik itu, lalu susun persamaannya, kemudian periksa "
        "dengan titik singgungnya, misalnya x² + y² di (1, 2) memberi z = 2x + 4y − 5.",
        "Contoh: f(x, y) = x² + y² di (1, 2) memiliki bidang singgung z = 2x + 4y − 5, yang di (1, 2) bernilai 5. Latihan: "
        "susun bidang singgung f(x, y) = xy di (2, 3).",
        "Pembahasan tidak membahas bidang singgung di titik yang tidak terdiferensialkan; titik seperti itu dibahas pada "
        "Bab 11.",
        "Subbab ini memakai turunan parsial Buku 16 Bab 3 dan permukaan grafik Bab 5 Buku 15.",
        "Melupakan nilai fungsi pada ruas kanan, sehingga bidangnya bergeser ke titik asal.",
        S1,
    ),
    s(
        "Membaca kemiringan bidang singgung",
        "Pembaca mampu membaca kemiringan bidang singgung pada dua arah, lalu menghubungkannya dengan turunan parsial.",
        [
            "Kemiringan pada arah x dan y",
            "Kesamaan kemiringan dengan turunan parsial",
            "Contoh bidang z = 2x + 4y − 5",
        ],
        "Kemiringan bidang singgung pada arah x sama dengan turunan parsial terhadap x di titik itu, dan pada arah y sama "
        "dengan turunan parsial terhadap y.",
        "Pertama baca koefisien x dan y pada persamaan bidang, lalu bandingkan dengan turunan parsialnya, kemudian "
        "simpulkan, misalnya koefisien 2 dan 4.",
        "Contoh: bidang z = 2x + 4y − 5 memiliki kemiringan 2 pada arah x dan 4 pada arah y, sesuai turunan parsial f di "
        "(1, 2). Latihan: baca kemiringan bidang singgung f(x, y) = xy di (2, 3).",
        "Pembahasan tidak membahas arah kemiringan miring; arah itu dihitung dengan turunan berarah Bab 3.",
        "Subbab ini memakai Subbab A dan turunan berarah Bab 3.",
        "Membaca kemiringan dari konstanta ruas kanan, padahal konstanta itu hanya menggeser bidang.",
        S2,
    ),
    s(
        "Membandingkan bidang singgung dengan permukaan",
        "Pembaca mampu membandingkan nilai bidang singgung dengan nilai permukaan di sekitar titik, lalu menjelaskan arah "
        "penyimpangannya.",
        [
            "Kesamaan nilai di titik singgung",
            "Penyimpangan yang membesar menjauh dari titik",
            "Contoh f(x, y) = x² + y² di sekitar (1, 2)",
        ],
        "Bidang singgung berimpit dengan permukaan di titik singgung dan menyimpang semakin jauh di titik lain. Pada "
        "permukaan yang melengkung ke atas, bidang singgungnya berada di bawah permukaan.",
        "Pertama pilih satu titik di dekat titik singgung, lalu bandingkan nilai bidang dan nilai permukaan, kemudian "
        "jelaskan arah penyimpangannya, misalnya x² + y² memberi bidang di bawah permukaan.",
        "Contoh: f(x, y) = x² + y² di sekitar (1, 2) bernilai 5 di titik singgung, sedangkan bidang singgungnya bernilai "
        "4,8 di (1,1; 1,9). Latihan: bandingkan nilai bidang singgung dan permukaan xy di (2,1; 3,1).",
        "Pembahasan tidak membahas galat secara terukur; ukuran galat menjadi bahan Bab 14.",
        "Subbab ini memakai Subbab A dan pendekatan linear Buku 16 Bab 7.",
        "Menganggap bidang singgung berimpit dengan permukaan di semua titik, padahal hanya di titik singgung.",
        S3,
    ),
    s(
        "Bidang singgung pada permukaan datar dan bola",
        "Pembaca mampu menyusun bidang singgung pada permukaan datar dan pada belahan bola, lalu membedakan keduanya.",
        [
            "Bidang singgung bidang datar sebagai bidang itu sendiri",
            "Bidang singgung belahan bola yang miring",
            "Contoh z = 3x + 2y dan z = √(9 − x² − y²)",
        ],
        "Pada permukaan datar, bidang singgungnya berimpit dengan permukaan itu sendiri. Pada belahan bola, bidang "
        "singgungnya miring dan hanya menyentuh di satu titik.",
        "Pertama tentukan titik singgungnya, lalu hitung turunan parsialnya, kemudian susun persamaannya, misalnya belahan "
        "bola di (0, 0) memberi bidang mendatar.",
        "Contoh: permukaan z = √(9 − x² − y²) di titik (0, 0, 3) memiliki bidang singgung z = 3 yang mendatar. Latihan: "
        "susun bidang singgung z = 3x + 2y di (1, 1).",
        "Pembahasan tidak membahas bidang singgung di tepi belahan bola; di tepi itu turunan parsialnya tidak terdefinisi.",
        "Subbab ini memakai Subbab A dan bola Bab 2 Buku 15.",
        "Menyusun bidang singgung belahan bola sebagai bidang mendatar di setiap titik, padahal kemiringannya berubah.",
        S1,
    ),
    s(
        "Kasus batas: bidang singgung tegak dan tidak ada",
        "Pembaca mampu menentukan kapan bidang singgung tegak atau tidak ada, lalu menjelaskan sebabnya dari turunan "
        "parsial.",
        [
            "Turunan parsial yang membesar tanpa batas",
            "Permukaan yang tidak dapat ditulis sebagai grafik di titik itu",
            "Contoh z = √(9 − x² − y²) di tepi",
        ],
        "Bidang singgung tegak muncul bila kemiringannya membesar tanpa batas, dan bidang singgung tidak ada bila "
        "turunannya tidak terdefinisi. Kedua keadaan itu terjadi di tepi atau sudut permukaan.",
        "Pertama periksa turunan parsialnya di titik itu, lalu periksa apakah nilainya berhingga, kemudian simpulkan, "
        "misalnya tepi belahan bola memberi turunan tak hingga.",
        "Contoh: permukaan z = √(9 − x² − y²) memiliki kemiringan yang membesar tanpa batas di tepi x² + y² = 9, sehingga "
        "bidang singgungnya tegak. Latihan: periksa bidang singgung z = √x di titik (0, 0).",
        "Pembahasan tidak memakai bentuk implisit untuk menangani titik tegak; bentuk itu menjadi bahan Bab 6.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian bidang singgung grafik.",
        "Memaksa rumus bidang singgung pada titik dengan turunan tak hingga, sehingga hasilnya tidak bermakna.",
        S2,
    ),
)
