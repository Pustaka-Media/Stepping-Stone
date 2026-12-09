# -*- coding: utf-8 -*-
"""bab19_c08.py — Bab 8 Buku 19: Perubahan Variabel dan Faktor Jacobian (Pendahuluan)."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.9 perubahan peubah."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.7 perubahan peubah dan Jacobian."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.3: Change of Variables*, bagian Jacobian."

BAB = bab(
    "Perubahan Variabel dan Faktor Jacobian (Pendahuluan)",
    "Bab ini memperkenalkan penggantian peubah dua dimensi dengan faktor Jacobian, dengan khusus kutub di Buku 20.",
    "Koordinat kutub, silinder, dan bola beserta faktor pengalinya menjadi milik Buku 20; bab ini hanya membahas "
    "penggantian peubah umum dua dimensi.",
    s(
        "Peta penggantian peubah dan wilayah bayangannya",
        "Pembaca mampu menyusun peta penggantian peubah, lalu menentukan wilayah bayangannya di bidang baru.",
        [
            "Peta (u, v) menjadi (x, y)",
            "Wilayah bayangan hasil penggantian",
            "Contoh x = u + v, y = u − v pada persegi satuan",
        ],
        "Penggantian peubah memetakan wilayah di bidang u v ke wilayah di bidang x y. Wilayah bayangannya ditentukan dengan "
        "menyelesaikan peta itu terhadap peubah barunya pada setiap sisi wilayah asal.",
        "Pertama tuliskan petanya, lalu tentukan bayangan setiap sisi wilayahnya, kemudian periksa sudut-sudutnya, misalnya "
        "x = u + v dan y = u − v pada persegi satuan.",
        "Contoh: peta x = u + v, y = u − v mengubah persegi 0 ≤ u, v ≤ 1 menjadi belah ketupat dengan titik (0, 0), (1, 1), "
        "(2, 0), dan (1, −1). Latihan: tentukan bayangan titik (0, 1) pada peta yang sama.",
        "Pembahasan tidak membahas peta yang tidak satu-satu; syarat itu hanya disebutkan sebagai prasyarat.",
        "Subbab ini memakai grafik fungsi dua peubah Buku 15 Bab 3 dan transformasi Buku 02 Bab 2.",
        "Menentukan wilayah bayangan dari satu titik saja, sehingga bentuk wilayah barunya tidak terbaca.",
        S1,
    ),
    s(
        "Jacobian sebagai faktor pengubah luas",
        "Pembaca mampu menghitung Jacobian penggantian, lalu menjelaskan perannya sebagai faktor pengubah luas.",
        [
            "Determinan matriks turunan parsial",
            "Nilai mutlak Jacobian sebagai faktor luas",
            "Contoh x = u + v, y = u − v memberi Jacobian −2",
        ],
        "Jacobian adalah determinan matriks turunan parsial peta penggantian. Nilai mutlaknya menyatakan berapa kali luas "
        "diperbesar atau diperkecil oleh peta itu.",
        "Pertama hitung keempat turunan parsialnya, lalu susun determinannya, kemudian ambil nilai mutlaknya, misalnya "
        "x = u + v dan y = u − v.",
        "Contoh: peta x = u + v, y = u − v memiliki Jacobian −2 sehingga luasnya membesar 2 kali. Latihan: hitung Jacobian "
        "peta x = 2u, y = 3v.",
        "Pembahasan tidak membahas Jacobian yang berubah tanda di dalam wilayah; nilai mutlaknya tetap dipakai.",
        "Subbab ini memakai determinan Buku 01 Bab 8 dan turunan parsial Buku 16 Bab 2.",
        "Memakai Jacobian bertanda lalu melaporkan luas negatif, padahal luas selalu positif.",
        S2,
    ),
    s(
        "Rumus perubahan peubah pada integral lipat",
        "Pembaca mampu memakai rumus perubahan peubah, lalu memindahkan integran dan unsur luasnya ke peubah baru.",
        [
            "Integran dinyatakan dalam peubah baru",
            "Unsur luas dikali nilai mutlak Jacobian",
            "Contoh x y pada belah ketupat",
        ],
        "Rumus perubahan peubah mengganti integran dengan bentuk peubah barunya dan mengganti unsur luas dengan nilai "
        "mutlak Jacobian dikali unsur luas baru. Kedua penggantian itu harus dikerjakan bersama.",
        "Pertama nyatakan integrannya pada peubah baru, lalu kalikan dengan nilai mutlak Jacobiannya, kemudian tuliskan "
        "batas barunya, misalnya x y pada peta x = u + v dan y = u − v.",
        "Contoh: integran x y pada peta x = u + v dan y = u − v menjadi (u² − v²), lalu dikali 2 dengan batas persegi "
        "satuan. Latihan: ubah integran x² − y² pada peta yang sama.",
        "Pembahasan tidak membahas pemilihan peta yang paling hemat; peta diberikan pada setiap contoh.",
        "Subbab ini memakai Subbab A dan B serta integrasi berurutan Bab 2.",
        "Mengganti integrannya tanpa mengalikan unsur luas, sehingga hasilnya tidak sesuai.",
        S3,
    ),
    s(
        "Memilih penggantian yang mempermudah batas",
        "Pembaca mampu memilih penggantian yang mempermudah batas, lalu membandingkannya dengan batas semula.",
        [
            "Batas miring yang menjadi batas datar",
            "Pemeriksaan bentuk wilayah setelah penggantian",
            "Contoh u = x + y, v = x − y pada belah ketupat",
        ],
        "Penggantian dipilih agar batas miring berubah menjadi batas datar. Pilihan yang tepat membuat batas integralnya "
        "konstan pada kedua arah.",
        "Pertama periksa sisi miring wilayahnya, lalu susun penggantian yang meluruskannya, kemudian periksa batas barunya, "
        "misalnya u = x + y dan v = x − y.",
        "Contoh: penggantian u = x + y dan v = x − y mengubah belah ketupat |x| + |y| ≤ 1 menjadi persegi 0 ≤ u, v ≤ 1 pada "
        "kuadran pertama. Latihan: pilih penggantian untuk wilayah 0 ≤ x + y ≤ 2.",
        "Pembahasan tidak membahas penggantian yang membuat batas menjadi lengkung; pilihan seperti itu dihindari.",
        "Subbab ini memakai Subbab A dan wilayah tipe I Bab 4.",
        "Memilih penggantian yang membuat batas justru lebih rumit, sehingga perhitungannya bertambah panjang.",
        S1,
    ),
    s(
        "Pemeriksaan hasil dengan luas wilayah",
        "Pembaca mampu memeriksa hasil perubahan peubah dengan luas wilayah, lalu mencocokkan faktor pengalinya.",
        [
            "Perbandingan luas wilayah asal dan bayangan",
            "Pemeriksaan melalui integran tetap 1",
            "Contoh persegi satuan menjadi belah ketupat berluas 2",
        ],
        "Perubahan peubah diuji dengan integran tetap 1, karena hasilnya harus sama dengan luas wilayah aslinya. Pemeriksaan "
        "itu sekaligus menguji kebenaran faktor Jacobian yang dipakai.",
        "Pertama hitung luas wilayah aslinya, lalu hitung luas bayangannya dikali Jacobian, kemudian bandingkan, misalnya "
        "persegi satuan berluas 1 dan belah ketupat berluas 2.",
        "Contoh: persegi satuan berluas 1 dipetakan ke belah ketupat berluas 2 dengan Jacobian 2, dan hasil 2·(1/2) = 1 "
        "sesuai. Latihan: periksa peta x = 2u, y = 3v pada persegi satuan.",
        "Pembahasan tidak membahas pemeriksaan galat numerik; pemeriksaan dilakukan dengan luas eksak.",
        "Subbab ini memakai Subbab B dan luas wilayah Bab 7.",
        "Membandingkan luas tanpa mengalikan Jacobian, sehingga hasilnya tampak tidak sama.",
        S2,
    ),
    s(
        "Kasus batas: Jacobian nol pada sebagian wilayah",
        "Pembaca mampu mengenali Jacobian nol, lalu menjelaskan akibatnya bagi penggantian peubah.",
        [
            "Jacobian nol di sepanjang garis",
            "Peta yang tidak satu-satu di sana",
            "Contoh x = u², y = v",
        ],
        "Jacobian yang bernilai nol menandakan peta tidak satu-satu di titik itu, sehingga luas wilayahnya mengecil menjadi "
        "nol. Penggantian seperti itu tidak sah pada seluruh wilayah, tetapi masih dapat dipakai pada bagian yang Jacobiannya "
        "tidak nol.",
        "Pertama hitung Jacobiannya, lalu cari tempat nilainya nol, kemudian batasi wilayahnya, misalnya x = u², y = v "
        "dengan Jacobian 2u.",
        "Contoh: peta x = u², y = v memiliki Jacobian 2u yang nol di u = 0, sehingga wilayah dibatasi pada u > 0. Latihan: "
        "periksa Jacobian peta x = u v, y = u.",
        "Pembahasan tidak membahas penanganan titik singular secara formal; titik itu hanya dikecualikan.",
        "Subbab ini memakai Subbab B dan menutup rangkaian penggantian peubah.",
        "Memakai penggantian yang Jacobiannya nol di tengah wilayah, sehingga sebagian wilayahnya hilang.",
        S3,
    ),
)
