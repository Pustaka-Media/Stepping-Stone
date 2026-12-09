# -*- coding: utf-8 -*-
"""bab14_c04.py — Bab 4 Buku 14: Kerja pada Gerak Satu Dimensi dan Kaitan Energi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kerja pada Gerak Satu Dimensi dan Kaitan Energi",
    "Bab ini menghubungkan kerja dengan perubahan energi. Hubungan itu memberi pemeriksaan bebas terhadap hasil integral, "
    "karena energi awal dan akhir dapat dihitung tanpa integral.",
    s(
        "Kerja total dan perubahan energi kinetik",
        "Pembaca mampu menjelaskan hubungan kerja total dengan perubahan energi kinetik, lalu memakainya untuk menaksir "
        "hasil.",
        [
            "Energi kinetik ½mv²",
            "Kerja total sebagai perubahan energi kinetik",
            "Contoh benda 2 kg dari 1 m/s ke 3 m/s",
        ],
        "Kerja total pada benda sama dengan perubahan energi kinetiknya. Hubungan itu memberi jalan pemeriksaan tanpa "
        "mengulang integral gayanya.",
        "Pertama hitung energi kinetik awal, lalu hitung energi kinetik akhir, kemudian selisihnya menjadi kerja total, "
        "misalnya benda 2 kg.",
        "Contoh: benda 2 kg yang naik dari 1 m/s ke 3 m/s menerima kerja total 8 J. Latihan: hitung kerja total benda 4 kg "
        "dari 2 m/s ke 5 m/s.",
        "Pembahasan tidak membahas arah gerak dua dimensi; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Bab 2 Subbab C dan menjadi jembatan ke energi.",
        "Menyamakan kerja dengan energi kinetik akhir, padahal yang dipakai adalah selisihnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 teorema kerja-energi.",
    ),
    s(
        "Kerja oleh resultan gaya yang bergantung pada posisi",
        "Pembaca mampu menghitung kerja resultan gaya yang bergantung pada posisi, lalu membandingkannya dengan perubahan "
        "energi.",
        [
            "Gaya resultan dari beberapa gaya",
            "Integral gaya resultan",
            "Contoh gaya total 4 + 2x pada [0, 2]",
        ],
        "Kerja dihitung dari integral gaya resultan, yaitu jumlah seluruh gaya yang bekerja. Membandingkan hasilnya dengan "
        "perubahan energi kinetik memeriksa apakah gaya yang diperhitungkan sudah lengkap.",
        "Pertama susun gaya resultannya, lalu integralkan, kemudian bandingkan dengan perubahan energi, misalnya "
        "4 + 2x.",
        "Contoh: gaya resultan 4 + 2x pada [0, 2] memberi kerja 12 J. Latihan: hitung kerja gaya 6 + 3x pada [0, 2].",
        "Pembahasan tidak membahas gaya gesek yang bergantung pada kecepatan; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan Bab 2 Subbab C.",
        "Mengintegralkan hanya satu gaya, sehingga hasilnya tidak sesuai perubahan energinya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.4 kerja resultan.",
    ),
    s(
        "Kerja melawan gravitasi pada gerak tegak",
        "Pembaca mampu menghitung kerja melawan gravitasi, lalu memeriksanya dengan perubahan energi potensial.",
        [
            "Gaya berat mg yang tetap",
            "Energi potensial mgh",
            "Contoh benda 5 kg diangkat 2 m",
        ],
        "Gaya berat bersifat tetap pada ketinggian kecil, sehingga kerja melawan gravitasi sama dengan perubahan energi "
        "potensial. Pada ketinggian besar, gaya berat berubah dan integral diperlukan.",
        "Pertama tentukan gaya beratnya, lalu kalikan dengan ketinggiannya, kemudian periksa dengan energi potensial, "
        "misalnya benda 5 kg diangkat 2 m.",
        "Contoh: mengangkat benda 5 kg setinggi 2 m memerlukan kerja 98 J dengan g = 9,8 m/s². Latihan: hitung kerja "
        "mengangkat benda 3 kg setinggi 4 m.",
        "Pembahasan tidak membahas perubahan g terhadap ketinggian; bentuk itu memerlukan model gravitasi umum.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan potensial.",
        "Menghilangkan g pada gaya berat, sehingga kerja yang dilaporkan terlalu kecil sebesar faktor 9,8.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 kerja melawan gravitasi.",
    ),
    s(
        "Membaca grafik gaya terhadap posisi",
        "Pembaca mampu membaca kerja dari grafik gaya terhadap posisi, lalu memeriksa hasil integral dengan luas daerah.",
        [
            "Kerja sebagai luas di bawah grafik gaya",
            "Daerah di bawah sumbu sebagai kerja negatif",
            "Contoh grafik gaya berbentuk segitiga",
        ],
        "Kerja sama dengan luas bertanda di bawah grafik gaya terhadap posisi. Pembacaan itu memberi pemeriksaan cepat "
        "untuk gaya yang grafiknya sederhana.",
        "Pertama baca bentuk grafiknya, lalu hitung luasnya, kemudian periksa tandanya, misalnya grafik berbentuk segitiga.",
        "Contoh: gaya yang naik linear dari 0 N ke 10 N sepanjang 4 m memberi kerja 20 J. Latihan: baca kerja dari grafik "
        "gaya tetap 6 N sepanjang 5 m dengan satu bagian negatif.",
        "Pembahasan tidak membahas pembacaan grafik berskala tidak seragam; bentuk itu jarang dan harus diperiksa lebih "
        "dahulu.",
        "Subbab ini memakai Subbab A sampai C dan Buku 10 Bab 13.",
        "Menghitung luas tanpa tanda, sehingga kerja negatif ikut dijumlahkan sebagai positif.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 grafik gaya.",
    ),
    s(
        "Kasus batas: gaya yang bergantung pada kecepatan",
        "Pembaca mampu mengenali gaya yang bergantung pada kecepatan, lalu menyatakan bahwa integral terhadap posisi tidak "
        "langsung berlaku.",
        [
            "Gaya hambat yang sebanding kecepatan",
            "Kebutuhan hubungan antara posisi dan kecepatan",
            "Pernyataan batas cakupan",
        ],
        "Gaya yang bergantung pada kecepatan tidak dapat diintegralkan langsung terhadap posisi tanpa hubungan antara "
        "keduanya. Tanpa hubungan itu, modelnya berada di luar cakupan buku ini.",
        "Pertama periksa peubah gayanya, lalu cari hubungan posisi dan kecepatan, kemudian putuskan cakupannya, misalnya "
        "gaya hambat.",
        "Contoh: gaya hambat yang sebanding kecepatan memerlukan persamaan gerak untuk diintegralkan. Latihan: tentukan "
        "peubah gaya pada gaya 3v².",
        "Pembahasan tidak membahas persamaan diferensial gerak; bentuk itu menjadi bahan Buku 35.",
        "Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 15.",
        "Mengintegralkan gaya berpeubah kecepatan terhadap posisi, sehingga hasilnya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 gaya berkecepatan.",
    ),
)
