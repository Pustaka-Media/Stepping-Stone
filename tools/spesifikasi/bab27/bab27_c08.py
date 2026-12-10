# -*- coding: utf-8 -*-
"""bab27_c08.py — Bab 8 Buku 27: Evaluasi pada Permukaan Parametrik."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 permukaan parametrik."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan parametrik."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Parametric Surfaces*."

BAB = bab(
    "Evaluasi pada Permukaan Parametrik",
    "Bab ini menilai integral permukaan pada parameterisasi dua peubah beserta normalnya.",
    "Tanpa pembahasan parameterisasi tiga peubah; permukaan selalu dinyatakan dengan dua parameter.",
    s(
        "Parameterisasi dan vektor normal dari turunan",
        "Pembaca mampu menyusun normal, lalu memilih arahnya.",
        ["Dua vektor turunan parameter", "Hasil kali silang sebagai normal", "Contoh bidang miring"],
        "Vektor normal permukaan parametrik diperoleh dari hasil kali silang kedua turunan parameternya. Arahnya kemudian dipilih agar "
        "sesuai dengan arah batasnya.",
        "Pertama hitung kedua turunan parameternya, lalu hitung hasil kali silangnya, kemudian pilih arahnya, misalnya bidang miring.",
        "Contoh: parameterisasi bidang miring dengan dua parameter linear memberi normal tetap. Latihan: susun normal untuk "
        "parameterisasi (u, v, u v).",
        "Pembahasan tidak membahas permukaan dengan parameterisasi tak halus; contoh selalu halus.",
        "Subbab ini memakai Subbab A Bab 7 dan parameterisasi Buku 21 Bab 6.",
        "Memakai salah satu turunan parameter sebagai normal.",
        S1,
    ),
    s(
        "Unsur luas permukaan parametrik",
        "Pembaca mampu menghitung unsur luas, lalu menyusun integralnya.",
        ["Panjang hasil kali silang", "Integral atas daerah parameter", "Contoh tabung"],
        "Unsur luas permukaan parametrik sama dengan panjang hasil kali silang kedua turunan parameternya dikali unsur luas daerah "
        "parameter. Panjang itu menggantikan faktor akar pada kasus grafik.",
        "Pertama hitung hasil kali silangnya, lalu hitung panjangnya, kemudian susun integral atas daerah parameternya, misalnya "
        "tabung.",
        "Contoh: parameterisasi tabung memberi unsur luas jari-jari kali tinggi parameter. Latihan: susun unsur luas untuk bola "
        "berjari-jari 2.",
        "Pembahasan tidak membahas permukaan dengan hasil kali silang nol; bentuk itu menandakan parameterisasi gagal.",
        "Subbab ini memakai Subbab A dan unsur luas Buku 21 Bab 6.",
        "Menghilangkan panjang hasil kali silang sehingga hasilnya salah satuan.",
        S2,
    ),
    s(
        "Contoh bola dan tabung",
        "Pembaca mampu menyusun parameterisasi, lalu menghitung integrannya.",
        ["Koordinat bola dan silinder", "Normal sejajar posisi pada bola", "Contoh setengah bola"],
        "Bola dan tabung memiliki parameterisasi baku yang normalnya sederhana. Normal itu mempermudah hasil kali titik dengan curl "
        "medan.",
        "Pertama pilih parameterisasi bakunya, lalu tentukan normalnya, kemudian hitung hasil kali titiknya, misalnya setengah bola.",
        "Contoh: setengah bola berjari-jari 2 memiliki normal sejajar vektor posisi sehingga hasil kali titiknya sederhana. Latihan: "
        "tentukan normal tabung berjari-jari 3.",
        "Pembahasan tidak membahas permukaan dari irisan bola dan bidang; bentuk itu dipecah lebih dulu.",
        "Subbab ini memakai Subbab A dan koordinat bola Buku 20 Bab 4.",
        "Menukar sudut kutub dan sudut azimut pada parameterisasi bola.",
        S3,
    ),
    s(
        "Pemilihan parameterisasi yang meringankan",
        "Pembaca mampu membandingkan parameterisasi, lalu memilih yang paling ringan.",
        ["Parameterisasi datar dan lengkung", "Pilihan sesuai bentuk permukaan", "Contoh dua parameterisasi"],
        "Parameterisasi dipilih menurut bentuk permukaannya agar turunannya sederhana. Pada bidang datar, parameterisasi linear "
        "biasanya paling ringan.",
        "Pertama kenali bentuk permukaannya, lalu susun dua kandidat parameterisasi, kemudian pilih yang paling sederhana, misalnya dua "
        "parameterisasi.",
        "Contoh: bidang miring lebih ringan dengan parameterisasi linear daripada parameterisasi sudut. Latihan: pilih parameterisasi "
        "untuk permukaan berbentuk kerucut.",
        "Pembahasan tidak membahas parameterisasi alternatif yang rumit; pilihan dibatasi dua bentuk baku.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 5.",
        "Memakai parameterisasi sudut untuk bidang datar sehingga turunannya rumit.",
        S1,
    ),
    s(
        "Kasus batas: parameterisasi yang membalik orientasi",
        "Pembaca mampu memeriksa orientasi, lalu membalik tanda hasilnya.",
        ["Urutan parameter menentukan arah normal", "Gejala tanda berlawanan", "Contoh dua urutan parameter"],
        "Menukar urutan parameter membalik arah normal sehingga tanda hasil integral permukaan berubah. Orientasi itu diperiksa "
        "terhadap arah batas soal.",
        "Pertama periksa urutan parameternya, lalu tentukan arah normalnya, kemudian sesuaikan tandanya, misalnya dua urutan "
        "parameter.",
        "Contoh: menukar u dan v pada parameterisasi cakram membalik tanda hasil. Latihan: tentukan tanda hasil untuk urutan yang "
        "dibalik.",
        "Pembahasan tidak membahas orientasi pada permukaan terpecah; bentuk itu ada pada Bab 2.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian permukaan parametrik.",
        "Menukar urutan parameter tanpa memeriksa arah normalnya.",
        S2,
    ),
)
