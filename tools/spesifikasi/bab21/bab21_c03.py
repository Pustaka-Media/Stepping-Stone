# -*- coding: utf-8 -*-
"""bab21_c03.py — Bab 3 Buku 21: Evaluasi dengan Parameter dan Penggantian Variabel."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 evaluasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 penilaian integral garis."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Line Integrals*, bagian perhitungan dengan parameter."

BAB = bab(
    "Evaluasi dengan Parameter dan Penggantian Variabel",
    "Bab ini menilai integral garis dengan mensubstitusikan parameter kurva beserta batasnya.",
    "Tanpa pemilihan parameterisasi yang rumit; parameter selalu diberikan atau dipilih dari bentuk baku.",
    s(
        "Memilih parameterisasi yang tepat",
        "Pembaca mampu memilih parameterisasi, lalu menjelaskan pengaruhnya pada panjang turunannya.",
        [
            "Parameterisasi ruas garis dan lingkaran",
            "Pengaruh parameterisasi pada ‖r′(t)‖",
            "Contoh ruas dari (0, 1) ke (2, 3)",
        ],
        "Parameterisasi menentukan bentuk turunan dan panjangnya. Parameterisasi yang tepat membuat unsurnya sederhana tanpa "
        "mengubah nilai integralnya.",
        "Pertama kenali bentuk kurvanya, lalu pilih parameterisasi bakunya, kemudian hitung turunannya, misalnya ruas dari "
        "(0, 1) ke (2, 3).",
        "Contoh: ruas dari (0, 1) ke (2, 3) ditulis r(t) = (2t, 1 + 2t) dengan 0 ≤ t ≤ 1 dan ‖r′‖ = 2√2. Latihan: "
        "parameterisasi ruas dari (1, 1) ke (4, 5).",
        "Pembahasan tidak membahas parameterisasi yang mempercepat tempuh secara tidak seragam; bentuknya tetap sah tetapi "
        "kurang ringkas.",
        "Subbab ini memakai kurva parametrik Bab 1 dan garis lurus Buku 01 Bab 9.",
        "Memakai parameter t yang langsung berupa koordinat, sehingga unsur ds-nya menjadi rumit.",
        S1,
    ),
    s(
        "Penilaian integral pada ruas garis",
        "Pembaca mampu menilai integral pada ruas garis, lalu memeriksanya dengan panjang ruasnya.",
        [
            "Parameterisasi ruas dengan satu arah",
            "Unsur ds konstan sepanjang ruas",
            "Contoh f(x, y) = x + 2y pada ruas (0, 0) ke (2, 1)",
        ],
        "Pada ruas garis, panjang turunannya konstan sehingga unsurnya dapat dikeluarkan dari integral. Penilaiannya menjadi "
        "integral fungsi parameter dikali panjang ruas.",
        "Pertama parameterisasi ruasnya, lalu keluarkan ‖r′‖, kemudian integralkan, misalnya f = x + 2y pada ruas (0, 0) ke "
        "(2, 1).",
        "Contoh: integral x + 2y pada ruas (0, 0) ke (2, 1) bernilai √5·2 = 2√5 ≈ 4,47. Latihan: hitung integral x + y pada "
        "ruas yang sama.",
        "Pembahasan tidak membahas ruas yang arahnya berlawanan; arah tidak memengaruhi integral skalar.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 2.",
        "Mengeluarkan ‖r′‖ padahal bentuknya bergantung parameter, sehingga hasilnya salah.",
        S2,
    ),
    s(
        "Penilaian integral pada lingkaran",
        "Pembaca mampu menilai integral pada lingkaran, lalu memakai identitas sudut untuk menyelesaikannya.",
        [
            "Parameterisasi lingkaran berjari-jari a",
            "Unsur ds = a dt",
            "Contoh f(x, y) = x² pada lingkaran satuan",
        ],
        "Pada lingkaran berjari-jari a, unsur ds bernilai a dt sehingga konstan. Integrannya sering memerlukan identitas sudut "
        "ganda untuk diselesaikan.",
        "Pertama parameterisasi lingkarannya, lalu keluarkan a, kemudian integralkan dengan identitas sudut, misalnya f = x² "
        "pada lingkaran satuan.",
        "Contoh: integral x² pada lingkaran satuan bernilai π karena ∫₀²π cos² t dt = π. Latihan: hitung integral y² pada "
        "lingkaran yang sama.",
        "Pembahasan tidak membahas lingkaran yang berpusat di luar titik asal; bentuknya memakai parameterisasi bergeser.",
        "Subbab ini memakai Subbab A dan identitas sudut ganda Buku 02 Bab 6.",
        "Mengintegralkan cos² t sepanjang 2π sebagai nol, padahal nilainya π.",
        S3,
    ),
    s(
        "Penggantian peubah pada integral garis",
        "Pembaca mampu melakukan penggantian peubah, lalu memastikan batas dan unsurnya ikut berubah.",
        [
            "Penggantian parameter yang naik monoton",
            "Batas baru hasil penggantian",
            "Contoh t = 2u pada ruas satuan",
        ],
        "Penggantian peubah pada integral garis menuntut penyesuaian batas parameter dan unsurnya. Nilai integralnya tetap "
        "sama bila penggantiannya naik monoton.",
        "Pertama tentukan penggantiannya, lalu sesuaikan batasnya, kemudian hitung unsurnya, misalnya t = 2u pada ruas satuan.",
        "Contoh: penggantian t = 2u pada ruas satuan menghasilkan batas 0 ≤ u ≤ 1/2 dengan nilai integral yang tetap. Latihan: "
        "kerjakan penggantian t = u + 1 pada kurva yang sama.",
        "Pembahasan tidak membahas penggantian yang menurun; bentuk itu membalik orientasi tetapi tidak mengubah nilai integral "
        "skalar.",
        "Subbab ini memakai parameterisasi ulang Bab 1 dan substitusi Buku 11 Bab 2.",
        "Mengganti parameternya tanpa menyesuaikan batasnya, sehingga nilai integralnya berubah.",
        S1,
    ),
    s(
        "Pemeriksaan hasil dengan kasus simetris",
        "Pembaca mampu memeriksa hasil dengan kasus simetris, lalu menjelaskan hasil yang seharusnya nol.",
        [
            "Integran ganjil pada lingkaran penuh",
            "Pemeriksaan pada seperempat lingkaran",
            "Contoh f(x, y) = x pada lingkaran satuan",
        ],
        "Integran ganjil yang diintegralkan sepanjang lingkaran penuh memberi hasil nol. Hasil bukan nol menandakan batas "
        "parameternya tidak penuh atau integrannya salah.",
        "Pertama periksa simetri integrannya, lalu periksa batas parameternya, kemudian simpulkan hasilnya, misalnya f = x pada "
        "lingkaran satuan.",
        "Contoh: integral x pada lingkaran satuan bernilai nol, sedangkan pada seperempat lingkaran bernilai 1. Latihan: "
        "periksa integral x y pada lingkaran satuan.",
        "Pembahasan tidak membahas simetri terhadap garis miring; pemeriksaan memakai sumbu koordinat.",
        "Subbab ini memakai Subbab C dan simetri Buku 19 Bab 6.",
        "Menerima hasil bukan nol pada integran ganjil karena perhitungan integralnya panjang.",
        S2,
    ),
    s(
        "Kasus batas: kurva yang menempuh dirinya sendiri",
        "Pembaca mampu mengenali kurva yang menempuh dirinya sendiri, lalu membagi integralnya per lintasan.",
        [
            "Kurva dengan dua lintasan bertumpuk",
            "Penjumlahan integral tiap lintasan",
            "Contoh ruas bolak-balik",
        ],
        "Kurva yang menempuh dirinya sendiri memiliki panjang yang terhitung dua kali. Integralnya harus dihitung per lintasan "
        "agar hasilnya tidak berlipat.",
        "Pertama kenali lintasannya, lalu pecah batas parameternya, kemudian jumlahkan hasilnya, misalnya ruas bolak-balik.",
        "Contoh: ruas dari (0, 0) ke (1, 0) lalu kembali memiliki integral f = 1 sebesar 2, bukan 0. Latihan: hitung integral "
        "x pada lintasan bolak-balik yang sama.",
        "Pembahasan tidak membahas kurva yang menempuh dirinya sendiri tak berhingga kali; bentuk itu tidak muncul pada contoh.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian evaluasi.",
        "Menganggap integralnya nol karena titik awal dan akhir berimpit, padahal panjang lintasannya berlipat.",
        S3,
    ),
)
