# -*- coding: utf-8 -*-
"""bab18_c08.py — Bab 8 Buku 18: Pengali Lagrange: Satu Kendala."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 pengali Lagrange."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 metode Lagrange."
S3 = "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §10.8 pengali Lagrange."

BAB = bab(
    "Pengali Lagrange: Satu Kendala",
    "Bab ini membangun persamaan gradien f = pengali kali gradien g dan menyelesaikan sistemnya. Bab ini pemilik "
    "lengkap metode Lagrange beserta sistem gradien kendalanya. Lagrange menghasilkan kandidat ketika gradien "
    "kendala independen, sementara optimasi akhir tetap menuntut pemeriksaan nilai, orde dua, dan batas.",
    "Tanpa pembahasan kendala ganda; bentuk itu dibahas pada Bab 9, dan kegagalan syarat kendala dibahas pada Bab 11.",
    s(
        "Persamaan gradien dan pengali",
        "Pembaca mampu menyusun persamaan gradien bersamaan untuk satu kendala, lalu menyebutkan arti pengalinya.",
        [
            "Bentuk ∇f = λ ∇g",
            "Tiga persamaan dengan tiga bilangan tak diketahui",
            "Contoh f(x, y) = x² + y² dengan x + y = 4",
        ],
        "Metode pengali Lagrange menyatakan bahwa gradien fungsi sasaran sejajar gradien kendala di titik kandidat. "
        "Persamaannya ditulis ∇f = λ ∇g dengan λ sebagai pengali.",
        "Pertama susun kedua gradiennya, lalu tuliskan persamaan komponennya beserta kendalanya, kemudian selesaikan "
        "sistemnya, misalnya x² + y² dengan x + y = 4 memberi (2, 2).",
        "Contoh: f(x, y) = x² + y² dengan kendala x + y = 4 memiliki kandidat (2, 2) dengan λ = 4. Latihan: cari kandidat "
        "f(x, y) = x² + y² dengan x + y = 6.",
        "Pembahasan tidak membahas syarat independensi gradien kendala; syarat itu dinyatakan pada Subbab E.",
        "Subbab ini memakai gradien Buku 17 Bab 1 dan kendala Buku 16 Bab 11.",
        "Menghilangkan pengali lebih awal sehingga sistemnya kehilangan satu persamaan.",
        S1,
    ),
    s(
        "Menyelesaikan sistem tiga persamaan",
        "Pembaca mampu menyelesaikan sistem tiga persamaan metode Lagrange, lalu memeriksa jawabannya pada kendala.",
        [
            "Dua persamaan gradien dan satu persamaan kendala",
            "Eliminasi pengali dengan pembagian",
            "Contoh f(x, y) = x y dengan x + y = 10",
        ],
        "Sistem metode Lagrange terdiri atas dua persamaan gradien dan satu persamaan kendala. Pengali dieliminasi dengan "
        "membagi kedua persamaan gradien, lalu kendalanya dipakai menyelesaikan peubah.",
        "Pertama bagi kedua persamaan gradien untuk mengeliminasi pengali, lalu gunakan kendalanya, kemudian periksa "
        "jawabannya, misalnya xy dengan x + y = 10 memberi (5, 5).",
        "Contoh: f(x, y) = x y dengan kendala x + y = 10 memiliki kandidat (5, 5) dengan λ = 5. Latihan: cari kandidat "
        "f(x, y) = x y dengan 2x + y = 12.",
        "Pembahasan tidak membahas sistem yang menghasilkan lebih dari dua kandidat; seluruh contoh dibatasi pada satu "
        "kandidat positif.",
        "Subbab ini memakai Subbab A dan sistem persamaan Buku 01 Bab 6.",
        "Membagi tanpa memeriksa kemungkinan komponen nol, sehingga satu kandidat terlewat.",
        S2,
    ),
    s(
        "Menafsirkan nilai pengali",
        "Pembaca mampu menafsirkan nilai pengali, lalu menjelaskan artinya bagi perubahan kendala.",
        [
            "Pengali sebagai laju nilai optimum terhadap kendala",
            "Tafsir tanda dan besar pengali",
            "Contoh f(x, y) = x y dengan x + y = 10",
        ],
        "Nilai pengali menyatakan laju perubahan nilai optimum terhadap perubahan konstanta kendala. Besarnya menunjukkan "
        "seberapa peka nilai optimum pada kendala itu.",
        "Pertama tentukan nilai pengalinya, lalu tafsirkan besar dan tandanya, kemudian hubungkan dengan perubahan kendala, "
        "misalnya λ = 5 berarti menambah satu satuan kendala menaikkan nilai optimum sekitar 5.",
        "Contoh: pada f(x, y) = x y dengan x + y = 10, λ = 5 berarti menaikkan kendala menjadi 11 menaikkan hasil optimum "
        "sekitar 5. Latihan: tafsirkan λ = 3 pada sebuah masalah terbatas.",
        "Pembahasan tidak membahas tafsir ekonomi secara formal; tafsir dibatasi pada perubahan nilai optimum.",
        "Subbab ini memakai Subbab B dan tafsir laju Buku 16 Bab 19.",
        "Menafsirkan pengali sebagai nilai optimum itu sendiri, padahal pengali adalah laju perubahannya.",
        S3,
    ),
    s(
        "Memeriksa kandidat dengan nilai fungsi",
        "Pembaca mampu memeriksa kandidat Lagrange dengan nilai fungsi, lalu memilih kandidat terbaik.",
        [
            "Nilai fungsi di setiap kandidat",
            "Perbandingan untuk memilih optimum",
            "Contoh dua kandidat pada kendala lingkaran",
        ],
        "Metode Lagrange hanya memberi kandidat, sehingga pemilihan optimum dilakukan dengan membandingkan nilai fungsinya. "
        "Kandidat dengan nilai terbesar atau terkecil menjadi jawabannya.",
        "Pertama hitung nilai fungsi di tiap kandidat, lalu bandingkan, kemudian pilih yang sesuai, misalnya dua kandidat "
        "pada lingkaran memberi nilai 1 dan −1.",
        "Contoh: f(x, y) = x y pada kendala x² + y² = 2 memiliki kandidat (1, 1) dan (−1, −1) dengan nilai 1, serta (1, −1) "
        "dan (−1, 1) dengan nilai −1. Latihan: bandingkan nilai kedua kandidat f(x, y) = x + y pada x² + y² = 2.",
        "Pembahasan tidak memakai uji orde kedua berkendala; pemilihan dilakukan dengan perbandingan nilai.",
        "Subbab ini memakai Subbab B dan nilai ekstrem Bab 1.",
        "Memilih kandidat pertama yang ditemukan tanpa membandingkan nilainya.",
        S1,
    ),
    s(
        "Kasus batas: kendala dengan gradien nol",
        "Pembaca mampu mengenali kendala yang gradiennya nol di satu titik, lalu menjelaskan akibatnya bagi metode "
        "Lagrange.",
        [
            "Gradien kendala nol di titik kandidat",
            "Syarat independensi yang gagal",
            "Contoh kendala x² + y² = 0",
        ],
        "Metode Lagrange memerlukan gradien kendala yang tidak nol di titik kandidat. Bila gradiennya nol, persamaan "
        "∇f = λ ∇g tidak memberi informasi dan kandidat harus diperiksa terpisah.",
        "Pertama hitung gradien kendalanya, lalu periksa apakah nol di titik itu, kemudian periksa titiknya secara "
        "terpisah, misalnya x² + y² = 0 hanya berisi titik asal.",
        "Contoh: kendala x² + y² = 0 hanya berisi titik asal sehingga gradiennya nol, dan masalahnya diselesaikan dengan "
        "memeriksa titik itu langsung. Latihan: periksa kendala x² = 0.",
        "Pembahasan tidak membahas teori kendala singular secara penuh; kasus itu hanya ditandai dan diperiksa langsung.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian satu kendala.",
        "Menerapkan persamaan gradien pada kendala dengan gradien nol, sehingga diperoleh persamaan yang tidak bermakna.",
        S2,
    ),
)
