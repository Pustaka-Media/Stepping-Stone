# -*- coding: utf-8 -*-
"""bab37_c14.py — Bab 14 Buku 37: Sistem Non-Homogen dan Masukan Luar."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Nonhomogeneous Systems*, bentuk x' = Ax + g(t) dan penyelesaiannya."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan masukan luar."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan sistem dengan suku bebas."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Forced Systems*, tanggapan tetap dan keseimbangan bergeser."

BAB = bab(
    "Sistem Non-Homogen dan Masukan Luar",
    "Bab ini menangani sistem dengan suku bebas berupa masukan luar dan menunjukkan bagaimana keseimbangannya bergeser.",
    "Pembahasan dibatasi pada masukan luar yang tetap atau berbentuk sederhana. Masukan berubah bentuk secara umum tidak "
    "dibahas.",
    s(
        "Bentuk sistem non-homogen",
        "Pembaca mampu mengenali bentuk sistem non-homogen dan suku bebasnya.",
        ["Suku bebas g(t)", "Masukan luar", "Perbedaan dengan homogen"],
        "Sistem non-homogen memuat suku bebas yang tidak bergantung pada peubah keadaannya, biasanya mewakili masukan luar. "
        "Sistem homogen tidak memiliki suku semacam itu.",
        "Tulis sistemnya, pisahkan suku yang bergantung peubah dan yang tidak, lalu tandai suku bebasnya.",
        "Contoh: x' = −x + 1 dan y' = −2y + 4 memiliki suku bebas tetap 1 dan 4. Latihan: tandai suku bebas pada sistem "
        "x' = x + y + t.",
        "Pembahasan tidak membahas suku bebas yang bergantung pada peubah; bentuk bebas dipakai.",
        "Subbab ini melanjutkan sistem homogen Bab 10 dan membuka sistem terdorong.",
        "Memasukkan suku bebas sebagai bagian matriks sehingga sistemnya tetap dianggap homogen.",
        S4,
    ),
    s(
        "Keseimbangan baru dan pergeserannya",
        "Pembaca mampu menentukan keseimbangan baru sistem non-homogen.",
        ["Turunan nol", "Pergeseran titik", "Penyelesaian aljabar"],
        "Sistem non-homogen memiliki keseimbangan baru yang diperoleh dengan menetapkan turunannya nol. Keseimbangan itu "
        "umumnya bergeser dari titik asal menuju titik yang ditentukan suku bebasnya.",
        "Tetapkan kedua turunan nol, selesaikan sistem aljabarnya, lalu bandingkan letaknya dengan titik asal.",
        "Contoh: x' = −x + 1 dan y' = −2y + 4 memiliki keseimbangan di (1, 2). Latihan: tentukan keseimbangan untuk suku bebas 2 "
        "dan 6.",
        "Pembahasan tidak membahas keseimbangan yang tidak tunggal; matriks tak singular dipakai.",
        "Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6.",
        "Menganggap keseimbangan tetap di titik asal meskipun ada suku bebas.",
        S1,
    ),
    s(
        "Tanggapan tetap dan tanggapan sesaat",
        "Pembaca mampu memisahkan tanggapan tetap dari tanggapan sesaat pada sistem non-homogen.",
        ["Solusi homogen", "Solusi khusus", "Perilaku jangka panjang"],
        "Solusi sistem non-homogen terdiri atas solusi homogen yang meluruh dan solusi khusus yang tetap. Untuk waktu besar, "
        "solusi didominasi solusi khususnya.",
        "Tentukan solusi homogennya, tentukan solusi khususnya, lalu periksa mana yang bertahan.",
        "Contoh: pada x' = −x + 1 dan y' = −2y + 4, solusi khususnya tetap di (1, 2) sedangkan suku homogennya meluruh. Latihan: "
        "tentukan tanggapan tetap untuk masukan tetap 3.",
        "Pembahasan tidak membahas sistem yang tidak stabil; sistem stabil dipakai agar tanggapan tetapnya bermakna.",
        "Subbab ini melanjutkan Subbab B dan tanggapan tetap Buku 36 Bab 11.",
        "Menganggap tanggapan sesaat bertahan sehingga nilai akhirnya keliru.",
        S3,
    ),
    s(
        "Masukan luar yang berosilasi",
        "Pembaca mampu menangani masukan luar berosilasi pada sistem.",
        ["Suku sinus", "Tebakan berpasangan", "Resonansi sistem"],
        "Masukan berosilasi menuntut tebakan berpasangan pada solusi khususnya. Bila frekuensi masukannya sama dengan frekuensi "
        "sistem, amplitudo tanggapannya membesar seperti pada resonansi.",
        "Tulis tebakan berpasangannya, cocokkan koefisiennya, lalu periksa apakah frekuensinya berimpit dengan frekuensi "
        "sistem.",
        "Contoh: masukan cos t pada sistem dengan frekuensi 1 menuntut tebakan berfaktor t. Latihan: tentukan tebakan untuk "
        "masukan cos 2t.",
        "Pembahasan tidak membahas masukan dengan beberapa frekuensi; satu frekuensi dipakai.",
        "Subbab ini melanjutkan Subbab C dan gaya trigonometri Buku 36 Bab 6.",
        "Menebak satu suku sinus saja pada solusi khusus sehingga suku kosinusnya hilang.",
        S2,
    ),
    s(
        "Menafsirkan pengaruh masukan luar",
        "Pembaca mampu menafsirkan pengaruh masukan luar pada model terapan.",
        ["Keseimbangan bergeser", "Masukan tetap", "Batas model"],
        "Pada model terapan, masukan luar seperti penambahan populasi atau aliran masuk menggeser keseimbangan. Besarnya "
        "pergeseran bergantung pada masukan dan koefisien sistemnya.",
        "Tentukan keseimbangan barunya, bandingkan dengan keseimbangan lama, lalu tafsirkan pergeserannya.",
        "Contoh: aliran masuk tetap 1 satuan pada dua tangki menggeser keseimbangan konsentrasinya. Latihan: tafsirkan pergeseran "
        "bila aliran masuknya dua kali lebih besar.",
        "Pembahasan tidak membahas masukan yang berubah karena tanggapan sistemnya sendiri; masukan bebas dipakai.",
        "Subbab ini menutup Bab 14 dan menyambung ke kesalahan umum Bab 15.",
        "Menafsirkan pergeseran keseimbangan tanpa menyebut besarnya masukan.",
        S1,
    ),
)
