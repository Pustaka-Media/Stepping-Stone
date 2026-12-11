# -*- coding: utf-8 -*-
"""bab16_c18.py — Bab 18 Buku 16: Pendahuluan Kebutuhan Turunan Kedua untuk Optimasi."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Pendahuluan Kebutuhan Turunan Kedua untuk Optimasi",
    "Bab ini menunjukkan mengapa turunan kedua dibutuhkan untuk menilai bentuk permukaan, sebagai persiapan Buku 18. "
    "Turunan orde satu hanya menemukan titik calon, sedangkan turunan orde dua menentukan jenisnya.",
    "Tanpa uji turunan kedua secara penuh dan tanpa optimasi berkendala; kedua alat itu dibangun pada Buku 18.",
    s(
        "Titik calon dari turunan pertama yang nol",
        "Pembaca mampu menemukan titik calon ekstrem dari turunan parsial yang bernilai nol, lalu menyebutkan bahwa "
        "jenisnya belum diketahui.",
        [
            "Syarat f_x = 0 dan f_y = 0",
            "Titik calon belum tentu ekstrem",
            "Contoh f(x, y) = x² + y² di titik asal",
        ],
        "Titik calon ekstrem adalah titik tempat kedua turunan parsial orde satu bernilai nol. Titik itu baru calon, "
        "sehingga jenisnya belum dapat disimpulkan tanpa alat tambahan.",
        "Pertama cari titik yang membuat kedua turunan parsial nol, lalu kumpulkan sebagai calon, kemudian periksa jenisnya "
        "dengan alat lain, misalnya x² + y² memberi calon di titik asal.",
        "Contoh: f(x, y) = x² + y² memiliki f_x = 2x dan f_y = 2y yang nol di titik asal, sehingga titik asal menjadi "
        "calon. Latihan: cari titik calon f(x, y) = x² + 4y².",
        "Pembahasan tidak memakai istilah titik kritis secara formal; istilah titik calon dipakai agar jelas.",
        "Subbab ini memakai turunan parsial Bab 3 dan bentuk permukaan Bab 5 Buku 15.",
        "Menyimpulkan titik calon sebagai titik terendah tanpa memeriksa bentuk permukaannya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 titik kritis.",
    ),
    s(
        "Mengapa turunan pertama saja tidak cukup",
        "Pembaca mampu menunjukkan dua permukaan berbeda yang memiliki titik calon sama, lalu menjelaskan bahwa jenisnya "
        "berbeda.",
        [
            "Dua permukaan dengan calon di titik asal",
            "Jenis berbeda: lembah dan pelana",
            "Contoh x² + y² dan x² − y²",
        ],
        "Dua fungsi berbeda dapat memiliki titik calon yang sama tetapi jenisnya berbeda. Karena itu turunan pertama saja "
        "tidak cukup untuk menentukan jenis titik ekstrem.",
        "Pertama cari titik calon kedua fungsi, lalu bandingkan bentuk permukaannya, kemudian simpulkan perbedaannya, "
        "misalnya x² + y² memberi lembah dan x² − y² memberi pelana.",
        "Contoh: f(x, y) = x² + y² dan g(x, y) = x² − y² sama-sama memiliki calon di titik asal, tetapi yang pertama lembah "
        "dan yang kedua pelana. Latihan: bandingkan jenis calon pada x² + 2y² dan −x² − y².",
        "Pembahasan tidak memakai uji turunan kedua secara penuh; uji itu menjadi bahan Subbab C dan Buku 18.",
        "Subbab ini memakai Subbab A dan permukaan pelana Bab 9 Buku 15.",
        "Menganggap setiap titik calon sebagai titik terendah karena turunannya nol.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 titik kritis dan jenisnya.",
    ),
    s(
        "Peran turunan kedua dalam menilai jenis titik",
        "Pembaca mampu menjelaskan peran turunan kedua dalam menilai jenis titik calon, lalu memakainya pada satu contoh.",
        [
            "Turunan kedua positif sebagai lembah",
            "Turunan kedua berlawanan tanda sebagai pelana",
            "Contoh f(x, y) = x² + y² dan x² − y²",
        ],
        "Turunan kedua terhadap satu arah menyatakan kecekungan permukaan pada arah itu. Kombinasi tanda turunan kedua "
        "pada dua arah menentukan apakah titik calon berupa lembah, bukit, atau pelana.",
        "Pertama hitung kedua turunan kedua, lalu periksa tandanya, kemudian simpulkan jenisnya, misalnya x² + y² memberi "
        "keduanya positif sehingga lembah.",
        "Contoh: f(x, y) = x² + y² memiliki f_xx = 2 dan f_yy = 2 sehingga titik asal lembah, sedangkan x² − y² memiliki "
        "tanda berlawanan sehingga pelana. Latihan: nilai jenis calon pada −x² − y².",
        "Pembahasan tidak membahas bentuk uji lengkap dengan suku campuran; suku itu menjadi bahan Buku 18.",
        "Subbab ini memakai Subbab B dan turunan orde dua Bab 5.",
        "Memeriksa tanda satu turunan kedua saja, padahal arah lain dapat memberi tanda berlawanan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 uji turunan kedua.",
    ),
    s(
        "Membaca jenis titik dari penampang potong",
        "Pembaca mampu menilai jenis titik calon dari bentuk penampang potong, lalu menyimpulkan tanpa menghitung turunan "
        "kedua.",
        [
            "Penampang sejajar sumbu koordinat",
            "Bentuk potongan sebagai penanda lembah atau pelana",
            "Contoh x² + y² dan x² − y² di titik asal",
        ],
        "Penampang potong permukaan melalui titik calon memperlihatkan bentuk lembah, bukit, atau pelana. Pembacaan itu "
        "menjadi pemeriksa hasil sebelum uji turunan kedua dipakai.",
        "Pertama potong permukaan melalui titik calon pada dua arah, lalu bandingkan bentuknya, kemudian simpulkan jenis "
        "titiknya, misalnya x² + y² memberi parabola terbuka ke atas pada kedua arah.",
        "Contoh: f(x, y) = x² + y² memberi parabola terbuka ke atas pada kedua penampang sehingga titik asal lembah, "
        "sedangkan x² − y² memberi satu terbuka ke atas dan satu ke bawah. Latihan: nilai jenis titik asal pada −x² − 4y².",
        "Pembahasan tidak memakai penampang miring; penampang sejajar sumbu sudah cukup untuk membedakan tiga jenis titik.",
        "Subbab ini memakai Subbab B dan C serta penampang potong Bab 6 Buku 15.",
        "Memakai satu penampang saja, sehingga permukaan pelana tampak sebagai lembah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.5 penampang dan jenis titik.",
    ),
    s(
        "Menyiapkan pertanyaan untuk Buku 18",
        "Pembaca mampu menyusun pertanyaan yang belum terjawab bab ini, lalu menyebutkan alat penjawabnya di Buku 18.",
        [
            "Pertanyaan tentang jenis titik calon",
            "Pertanyaan tentang nilai terbesar pada daerah terbatas",
            "Alat penjawab: uji turunan kedua dan pengali Lagrange",
        ],
        "Bab ini meninggalkan dua pertanyaan: bagaimana menilai jenis titik calon secara sistematis, dan bagaimana mencari "
        "nilai terbesar pada daerah terbatas. Keduanya dijawab pada Buku 18.",
        "Pertama kumpulkan pertanyaan yang belum terjawab, lalu pasangkan dengan alat penjawabnya, kemudian catat urutan "
        "pembahasannya, misalnya uji turunan kedua lalu pengali Lagrange.",
        "Contoh: pertanyaan tentang jenis titik calon dijawab uji turunan kedua, sedangkan nilai terbesar pada kurva "
        "batas dijawab pengali Lagrange. Latihan: sebutkan alat untuk mencari nilai terbesar pada cakram tertutup.",
        "Pembahasan tidak menjawab pertanyaan itu di bab ini; seluruhnya dicatat sebagai persiapan Buku 18.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian pendahuluan optimasi.",
        "Menganggap pertanyaan jenis titik sudah terjawab oleh tanda turunan pertama, sehingga persiapan Buku 18 terlewat.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 persiapan optimasi.",
    ),
)
