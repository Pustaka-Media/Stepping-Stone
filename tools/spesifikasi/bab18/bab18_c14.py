# -*- coding: utf-8 -*-
"""bab18_c14.py — Bab 14 Buku 18: Optimasi Fungsi Tiga Peubah dan Sistem Kendala."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 tiga peubah."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 tiga peubah."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 optimasi tiga peubah."

BAB = bab(
    "Optimasi Fungsi Tiga Peubah dan Sistem Kendala",
    "Bab ini memperluas seluruh alat ke fungsi ruang dan sistem kendala yang lebih besar.",
    "Tanpa pembahasan optimasi berdimensi umum; fungsi tiga peubah dibahas dengan matriks Hessian 3×3 dan uji principal "
    "minor.",
    s(
        "Titik kritis fungsi tiga peubah",
        "Pembaca mampu menentukan titik kritis fungsi tiga peubah, lalu memeriksa gradiennya nol pada ketiga komponen.",
        [
            "Gradien tiga komponen yang harus nol",
            "Sistem tiga persamaan linear",
            "Contoh f(x, y, z) = x² + y² + z² − 2x − 4y − 6z",
        ],
        "Titik kritis fungsi tiga peubah adalah titik yang gradiennya nol pada ketiga komponennya. Ketiga persamaan itu "
        "diselesaikan sekaligus.",
        "Pertama hitung ketiga turunan parsialnya, lalu nolkan ketiganya, kemudian selesaikan sistemnya, misalnya "
        "2x − 2 = 0, 2y − 4 = 0, dan 2z − 6 = 0.",
        "Contoh: f(x, y, z) = x² + y² + z² − 2x − 4y − 6z memiliki titik kritis (1, 2, 3) dengan nilai −14. Latihan: "
        "tentukan titik kritis f = x² + y² + z² − 4x.",
        "Pembahasan tidak membahas titik kritis yang membentuk kurva; seluruh contoh memiliki titik kritis tunggal.",
        "Subbab ini memakai kondisi kritis Bab 3 dan turunan parsial Buku 16 Bab 2.",
        "Menentukan titik kritis dari dua komponen saja, sehingga komponen ketiganya terlewat.",
        S1,
    ),
    s(
        "Matriks Hessian 3×3 dan principal minor",
        "Pembaca mampu menyusun matriks Hessian 3×3, lalu menentukan jenis titik kritisnya dengan principal minor.",
        [
            "Susunan turunan kedua 3×3",
            "Tiga principal minor berurutan",
            "Contoh f(x, y, z) = x² + y² + z²",
        ],
        "Jenis titik kritis fungsi tiga peubah ditentukan dari tanda principal minor matriks Hessiannya. Bila ketiganya "
        "positif, titiknya minimum; bila polanya berganti tanda, titiknya bukan ekstrem.",
        "Pertama susun matriks Hessiannya, lalu hitung ketiga principal minornya, kemudian simpulkan jenisnya, misalnya "
        "Hessian 2I memberi minor 2, 4, dan 8.",
        "Contoh: f(x, y, z) = x² + y² + z² memiliki Hessian 2I dengan principal minor 2, 4, dan 8 sehingga titik asalnya "
        "minimum. Latihan: periksa f = x² + y² − z² dengan cara yang sama.",
        "Pembahasan tidak membahas nilai eigen; pemeriksaan dibatasi pada principal minor berurutan.",
        "Subbab ini memakai Hessian Bab 4 dan determinan Buku 01 Bab 8.",
        "Memeriksa hanya minor pertama, sehingga arah negatif pada sumbu ketiga terlewat.",
        S2,
    ),
    s(
        "Kasus pelana pada fungsi tiga peubah",
        "Pembaca mampu mengenali titik pelana pada fungsi tiga peubah, lalu menjelaskan mengapa titik itu bukan ekstrem.",
        [
            "Tanda principal minor yang berganti",
            "Arah naik dan arah turun di sekitar titik",
            "Contoh f(x, y, z) = x² + y² − z²",
        ],
        "Titik pelana fungsi tiga peubah memiliki arah naik dan arah turun sekaligus, sehingga bukan ekstrem. Tanda "
        "principal minor yang berganti menunjukkan keadaan itu.",
        "Pertama periksa tanda principal minornya, lalu cari arah naik dan turunnya, kemudian simpulkan, misalnya "
        "x² + y² − z² turun searah sumbu z.",
        "Contoh: f(x, y, z) = x² + y² − z² memiliki titik kritis di asal yang merupakan pelana, karena nilainya naik "
        "searah x dan turun searah z. Latihan: periksa f = x² + y² − 4z².",
        "Pembahasan tidak membahas pelana dengan arah miring; contoh dibatasi pada arah sumbu.",
        "Subbab ini memakai Subbab A dan B serta kasus tak pasti Bab 5.",
        "Menyebut titik pelana sebagai minimum karena dua komponennya positif.",
        S3,
    ),
    s(
        "Sistem dua kendala pada fungsi tiga peubah",
        "Pembaca mampu menyelesaikan sistem dua kendala pada fungsi tiga peubah, lalu memeriksa hasilnya pada kedua "
        "kendala.",
        [
            "Dua pengali untuk tiga peubah",
            "Lima persamaan yang diselesaikan bersama",
            "Contoh f(x, y, z) = x² + y² + z² dengan x + y = 1 dan y + z = 1",
        ],
        "Sistem dua kendala pada fungsi tiga peubah diselesaikan dengan dua pengali. Banyaknya persamaan selalu sama "
        "dengan banyaknya bilangan tak diketahui.",
        "Pertama tulis ∇f = λ ∇g + μ ∇h, lalu tambahkan kedua kendalanya, kemudian selesaikan sistemnya, misalnya "
        "x² + y² + z² dengan x + y = 1 dan y + z = 1 memberi (1/3, 2/3, 1/3).",
        "Contoh: f(x, y, z) = x² + y² + z² dengan kendala x + y = 1 dan y + z = 1 memiliki kandidat (1/3, 2/3, 1/3) dengan "
        "nilai 2/3. Latihan: periksa kandidat itu pada kedua kendalanya.",
        "Pembahasan tidak membahas tiga kendala; pola dua kendala dianggap cukup sebagai gambaran.",
        "Subbab ini memakai pengali dua kendala Bab 9 dan gradien ruang Buku 17 Bab 9.",
        "Menuliskan satu pengali saja, sehingga sistemnya kekurangan satu persamaan.",
        S1,
    ),
    s(
        "Perbandingan dengan penyelesaian substitusi",
        "Pembaca mampu membandingkan penyelesaian Lagrange dengan substitusi, lalu memilih cara yang lebih ringkas.",
        [
            "Substitusi kendala linear ke fungsi sasaran",
            "Penyelesaian Lagrange sebagai pembanding",
            "Contoh f(x, y, z) = x² + y² + z² dengan dua kendala linear",
        ],
        "Kendala linear pada fungsi tiga peubah dapat disubstitusikan sehingga masalahnya turun menjadi satu peubah. "
        "Penyelesaian Lagrange memberi hasil yang sama dengan langkah lebih panjang.",
        "Pertama nyatakan dua peubah dari kendalanya, lalu substitusikan ke fungsi sasarannya, kemudian bandingkan dengan "
        "hasil Lagrange, misalnya x = 1 − y dan z = 1 − y.",
        "Contoh: pada f(x, y, z) = x² + y² + z² dengan x + y = 1 dan y + z = 1, substitusi memberi 3y² − 4y + 2 dengan "
        "minimum di y = 2/3. Latihan: periksa hasil substitusi itu dengan metode Lagrange.",
        "Pembahasan tidak membahas kendala tak linear yang sulit disubstitusi; kasus itu tetap memakai Lagrange.",
        "Subbab ini memakai metode substitusi Bab 7 dan Subbab D.",
        "Mensubstitusikan hanya satu kendala, sehingga fungsi sasarannya masih memuat tiga peubah.",
        S2,
    ),
    s(
        "Kasus batas: kandidat pada perpotongan kendala",
        "Pembaca mampu memeriksa kandidat pada perpotongan kendala, lalu memastikan pengali keduanya bermakna.",
        [
            "Titik potong dua permukaan kendala",
            "Pemeriksaan gradien kendala yang sejajar",
            "Contoh kendala x + y = 1 dan 2x + 2y = 2",
        ],
        "Dua kendala yang berpotongan pada satu titik memberi kandidat tunggal tanpa perlu menyelesaikan sistem panjang. "
        "Bila gradiennya sejajar, perpotongannya bukan titik melainkan kosong atau seluruh bidang.",
        "Pertama periksa gradien kedua kendalanya, lalu tentukan bentuk perpotongannya, kemudian nilai fungsinya, misalnya "
        "kendala sejajar tidak berpotongan.",
        "Contoh: kendala x + y = 1 dan 2x + 2y = 2 berimpit, sehingga perpotongannya berupa garis dan kandidatnya harus "
        "dicari dengan satu kendala saja. Latihan: periksa kendala x + y = 1 dan x − y = 0.",
        "Pembahasan tidak membahas tiga permukaan yang berpotongan di satu titik; bentuk itu disebut sebagai perluasan.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian tiga peubah.",
        "Menyelesaikan sistem dua pengali pada kendala sejajar, sehingga penyelesaiannya tidak ada.",
        S3,
    ),
)
