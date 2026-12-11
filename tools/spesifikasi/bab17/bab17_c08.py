# -*- coding: utf-8 -*-
"""bab17_c08.py — Bab 8 Buku 17: Vektor Normal Permukaan dan Garis Normal Tegak."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 garis normal."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 vektor normal."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 normal permukaan."

BAB = bab(
    "Vektor Normal Permukaan dan Garis Normal Tegak",
    "Bab ini membentuk vektor normal dari turunan parsial, lalu menuliskan garis normal yang tegak lurus permukaan. "
    "Bentuk vektor normal ini dibatasi pada permukaan nonsingular tempat gradien ruang tidak nol.",
    "Tanpa pembahasan kelengkungan permukaan dan tanpa garis normal pada titik singular; keduanya di luar cakupan buku "
    "ini.",
    s(
        "Vektor normal permukaan grafik",
        "Pembaca mampu menyusun vektor normal permukaan grafik, lalu memeriksanya tegak lurus bidang singgung.",
        [
            "Bentuk (−f_x, −f_y, 1) sebagai vektor normal",
            "Pemeriksaan tegak lurus dengan bidang singgung",
            "Contoh z = x² + y² di (1, 2)",
        ],
        "Vektor normal permukaan z = f(x, y) memiliki komponen (−f_x, −f_y, 1) atau kelipatannya. Vektor itu tegak lurus "
        "bidang singgung di titik yang sama.",
        "Pertama hitung kedua turunan parsialnya, lalu susun vektornya, kemudian periksa dengan perkalian titik terhadap "
        "arah bidang, misalnya x² + y² di (1, 2) memberi (−2, −4, 1).",
        "Contoh: permukaan z = x² + y² di (1, 2) memiliki normal (−2, −4, 1), yang tegak lurus arah (1, 0, 2) pada "
        "bidang singgung. Latihan: susun normal permukaan z = xy di (2, 3).",
        "Pembahasan tidak membahas pemilihan tanda normal; kedua arah normal sama-sama sah karena hanya arahnya yang "
        "dibutuhkan.",
        "Subbab ini memakai bidang singgung Bab 5 dan vektor dasar Bab 1.",
        "Menukar urutan komponen normal sehingga arahnya tidak lagi tegak lurus permukaan.",
        S1,
    ),
    s(
        "Vektor normal permukaan implisit",
        "Pembaca mampu menyusun vektor normal permukaan implisit, lalu memeriksanya dengan bidang singgungnya.",
        [
            "Gradien ruang sebagai vektor normal",
            "Pemeriksaan dengan persamaan bidang singgung",
            "Contoh bola x² + y² + z² = 9 di (1, 2, 2)",
        ],
        "Pada permukaan implisit, gradien ruang langsung menjadi vektor normalnya. Komponennya sama dengan koefisien "
        "bidang singgung di titik itu.",
        "Pertama tulis F = 0, lalu hitung gradien ruangnya, kemudian bandingkan dengan koefisien bidang singgung, misalnya "
        "bola di (1, 2, 2) memberi (2, 4, 4).",
        "Contoh: bola x² + y² + z² = 9 di (1, 2, 2) memiliki normal (2, 4, 4), yang sebanding dengan koefisien bidang "
        "singgung x + 2y + 2z = 9. Latihan: susun normal permukaan x y z = 6 di (1, 2, 3).",
        "Pembahasan tidak membahas normal permukaan di titik singular; titik itu dibahas pada Bab 6 Subbab E.",
        "Subbab ini memakai gradien ruang Bab 6 dan bidang singgung implisit Bab 6 Subbab B.",
        "Memakai nilai F sebagai komponen normal, padahal komponennya turunan parsial F.",
        S2,
    ),
    s(
        "Menuliskan persamaan garis normal",
        "Pembaca mampu menuliskan persamaan garis normal permukaan, lalu memeriksanya melalui titik singgung.",
        [
            "Garis normal melalui titik singgung dengan arah normal",
            "Pemeriksaan dengan substitusi titik",
            "Contoh bola x² + y² + z² = 9 di (1, 2, 2)",
        ],
        "Garis normal adalah garis yang melalui titik singgung dengan arah vektor normal permukaan. Persamaannya ditulis "
        "sebagai perbandingan selisih koordinat terhadap komponen normal.",
        "Pertama hitung vektor normalnya, lalu susun perbandingan koordinatnya, kemudian periksa titik singgungnya, "
        "misalnya (1, 2, 2) dengan normal (1, 2, 2) memberi garis radial.",
        "Contoh: garis normal bola x² + y² + z² = 9 di (1, 2, 2) berarah (1, 2, 2) sehingga melalui pusat bola. Latihan: "
        "tuliskan garis normal permukaan z = x² + y² di (1, 2).",
        "Pembahasan tidak memakai bentuk parameter garis normal; persamaan ditulis sebagai perbandingan selisih koordinat.",
        "Subbab ini memakai Subbab A dan B serta garis dalam ruang Bab 13 Buku 15.",
        "Menuliskan garis normal dengan arah bidang singgung, sehingga garisnya terletak pada bidang.",
        S3,
    ),
    s(
        "Menghitung jarak titik ke permukaan sepanjang garis normal",
        "Pembaca mampu menghitung jarak sebuah titik ke permukaan sepanjang garis normal, lalu menafsirkan hasilnya.",
        [
            "Jarak sepanjang garis normal",
            "Penggunaan jarak titik ke bidang singgung sebagai pendekatan",
            "Contoh bola berjari-jari 3 dan titik (2, 2, 1)",
        ],
        "Jarak sepanjang garis normal dari sebuah titik ke permukaan didekati oleh jarak titik itu ke bidang singgung. "
        "Pendekatan itu makin tepat bila titiknya makin dekat ke permukaan.",
        "Pertama susun bidang singgungnya, lalu hitung jarak titik ke bidang itu, kemudian tafsirkan hasilnya, misalnya "
        "titik di dalam bola memberi jarak positif ke bidang singgung.",
        "Contoh: jarak titik (2, 2, 1) ke bidang singgung bola x² + y² + z² = 9 di (1, 2, 2) adalah 1/3. Latihan: hitung "
        "jarak titik (0, 0, 0) ke bidang singgung bola yang sama di (3, 0, 0).",
        "Pembahasan tidak menghitung jarak sesungguhnya ke permukaan lengkung; jarak itu memerlukan optimasi pada Buku 18.",
        "Subbab ini memakai Subbab B dan jarak titik ke bidang Bab 14 Buku 15.",
        "Menyebut jarak ke bidang singgung sebagai jarak ke permukaan untuk titik yang jauh, padahal keduanya berbeda.",
        S1,
    ),
    s(
        "Kasus batas: normal nol pada permukaan singular",
        "Pembaca mampu menentukan titik dengan vektor normal nol, lalu menjelaskan akibatnya bagi garis normal.",
        [
            "Gradien ruang nol pada titik singular",
            "Garis normal yang tidak terdefinisi",
            "Contoh kerucut di puncaknya",
        ],
        "Vektor normal permukaan implisit sama dengan gradien ruangnya. Bila gradien itu nol, vektor normalnya nol dan "
        "garis normal tidak terdefinisi di titik tersebut.",
        "Pertama hitung gradien ruangnya, lalu cari titik yang membuatnya nol, kemudian simpulkan, misalnya kerucut "
        "memberi puncak di titik asal.",
        "Contoh: kerucut z² = x² + y² memiliki gradien ruang nol di titik asal, sehingga garis normalnya tidak terdefinisi "
        "di sana. Latihan: periksa normal silinder x² + z² = 9 di (0, 0, 0).",
        "Pembahasan tidak membahas normal sepihak di titik singular; pembahasan dibatasi pada pernyataan tidak terdefinisi.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian normal permukaan.",
        "Membagi dengan normal nol lalu melaporkan garis normal tertentu, padahal arahnya tidak terdefinisi.",
        S2,
    ),
)
