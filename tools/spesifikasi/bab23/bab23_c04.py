# -*- coding: utf-8 -*-
"""bab23_c04.py — Bab 4 Buku 23: Divergensi pada Pola Medan Khas."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 contoh divergensi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 divergensi pola medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Divergence of Standard Fields*."

BAB = bab(
    "Divergensi pada Medan Seragam, Radial, dan Sirkular",
    "Bab ini menghitung divergensi tiga pola medan khas untuk memperkuat interpretasi geometrisnya.",
    "Tanpa divergensi medan dengan fungsi jarak sembarang; contoh dibatasi pangkat bulat sederhana.",
    s(
        "Divergensi medan seragam",
        "Pembaca mampu menghitung divergensi medan seragam, lalu menjelaskan hasilnya nol.",
        ["Komponen tetap sehingga turunannya nol", "Tidak ada sumber maupun serapan", "Contoh F = ⟨2, −3, 5⟩"],
        "Medan seragam memiliki komponen tetap sehingga seluruh turunan parsialnya nol. Karena itu divergensinya nol dan medan itu "
        "tidak memiliki sumber maupun serapan.",
        "Pertama periksa ketetapan komponennya, lalu turunkan, kemudian simpulkan hasilnya nol, misalnya F = ⟨2, −3, 5⟩.",
        "Contoh: F = ⟨2, −3, 5⟩ berdivergensi 0 + 0 + 0 = 0. Latihan: hitung divergensi F = ⟨−1, 0, 7⟩.",
        "Pembahasan tidak membahas medan yang seragam hanya pada satu daerah; contoh memakai medan seragam menyeluruh.",
        "Subbab ini memakai divergensi Bab 2 dan medan seragam Buku 22 Bab 10.",
        "Menganggap medan seragam berdivergensi positif karena panahnya panjang, padahal turunannya nol.",
        S1,
    ),
    s(
        "Divergensi medan radial berpangkat satu",
        "Pembaca mampu menghitung divergensi medan radial, lalu menghubungkannya dengan dimensi ruang.",
        ["div r = 3 pada ruang", "div r = 2 pada bidang", "Contoh F = ⟨x, y, z⟩"],
        "Medan radial r = ⟨x, y, z⟩ berdivergensi 3 pada ruang tiga dimensi dan 2 pada bidang. Angka itu sama dengan banyaknya "
        "komponen yang menyumbang.",
        "Pertama turunkan setiap komponen terhadap peubah posisinya, lalu jumlahkan, kemudian bandingkan dengan dimensinya, "
        "misalnya F = ⟨x, y, z⟩.",
        "Contoh: F = ⟨x, y, z⟩ berdivergensi 3, sedangkan bentuk bidangnya ⟨x, y⟩ berdivergensi 2. Latihan: hitung divergensi "
        "F = ⟨2x, 2y, 2z⟩.",
        "Pembahasan tidak membahas medan radial pada ruang berdimensi lebih dari tiga; dimensi yang dipakai dua dan tiga.",
        "Subbab ini memakai Subbab A dan medan radial Buku 22 Bab 13.",
        "Menjumlahkan hanya dua suku, sehingga hasilnya 2 padahal ruangnya tiga dimensi.",
        S2,
    ),
    s(
        "Divergensi medan radial berpangkat negatif",
        "Pembaca mampu menghitung divergensi medan kebalikan kuadrat, lalu menjelaskan hasil nol di luar pusat.",
        ["Bentuk r/r³", "div = 0 untuk r bukan nol", "Contoh medan gaya kebalikan kuadrat"],
        "Medan r/r³ berdivergensi nol di setiap titik kecuali pusatnya. Hasil itu menjadi contoh penting medan yang bersumber "
        "hanya di satu titik.",
        "Pertama tuliskan komponennya, lalu turunkan dengan aturan hasil bagi, kemudian jumlahkan dan sederhanakan, misalnya medan "
        "kebalikan kuadrat.",
        "Contoh: F = ⟨x, y, z⟩/r³ berdivergensi nol untuk r bukan nol. Latihan: periksa divergensi F = ⟨x, y⟩/r² pada bidang.",
        "Pembahasan tidak membahas nilai divergensi di titik pusat; titik itu dikecualikan dari daerah asal medan.",
        "Subbab ini memakai Subbab B dan aturan hasil bagi Buku 04 Bab 6.",
        "Menganggap divergensi medan kebalikan kuadrat positif di mana-mana karena panahnya menjauhi pusat.",
        S3,
    ),
    s(
        "Divergensi medan sirkular",
        "Pembaca mampu menghitung divergensi medan sirkular, lalu menjelaskan hasilnya nol.",
        ["Komponen silang tanpa suku searah", "div = 0 meskipun medan berputar", "Contoh F = ⟨−y, x⟩"],
        "Medan sirkular memiliki komponen yang saling silang sehingga divergensinya nol. Medan itu berputar tanpa menjadi sumber "
        "maupun serapan.",
        "Pertama turunkan komponen pertamanya terhadap x, lalu komponen keduanya terhadap y, kemudian jumlahkan, misalnya "
        "F = ⟨−y, x⟩.",
        "Contoh: F = ⟨−y, x⟩ berdivergensi 0 + 0 = 0 meskipun medannya berputar. Latihan: hitung divergensi F = ⟨−2y, 2x⟩.",
        "Pembahasan tidak membahas medan sirkular dengan komponen tambahan searah; bentuk itu diuji pada latihan Bab 16.",
        "Subbab ini memakai Subbab A dan medan sirkular Buku 22 Bab 13.",
        "Menyimpulkan medan berputar selalu berdivergensi besar, padahal hasilnya nol.",
        S1,
    ),
    s(
        "Tabel pembanding tiga pola",
        "Pembaca mampu membandingkan tiga pola, lalu memakai tabelnya untuk menebak hasil hitung.",
        ["Tabel pola dan divergensinya", "Penebakan hasil sebelum menghitung", "Contoh tiga pola sekaligus"],
        "Tabel pembanding memuat pola medan beserta divergensinya. Tabel itu dipakai untuk menebak hasil sebelum menghitung penuh "
        "sehingga kekeliruan tanda cepat terlihat.",
        "Pertama kenali polanya, lalu tebak divergensinya dari tabel, kemudian hitung untuk memastikan, misalnya tiga pola "
        "sekaligus.",
        "Contoh: pola seragam berdivergensi 0, radial berpangkat satu 3, dan sirkular 0. Latihan: tebak divergensi medan "
        "⟨3x, 3y, 3z⟩ sebelum menghitung.",
        "Pembahasan tidak membahas pola medan gabungan; bentuk itu diperiksa pada bab latihan.",
        "Subbab ini memakai Subbab A sampai D dan menjadi rujukan Bab 16.",
        "Menggunakan tabel untuk pola yang komponennya berbeda pangkat, sehingga tebakannya tidak berlaku.",
        S2,
    ),
    s(
        "Kasus batas: medan yang menyerupai radial tetapi bukan",
        "Pembaca mampu membedakan medan radial sejati, lalu menghindari penerapan rumus yang keliru.",
        ["Komponen yang tidak sebanding jarak", "Uji kesebandingan komponen", "Contoh F = ⟨x², y², 0⟩"],
        "Sebagian medan tampak memancar tetapi komponennya tidak sebanding jarak, sehingga tidak termasuk radial sejati. Rumus "
        "divergensi radial tidak berlaku untuk medan seperti itu.",
        "Pertama periksa kesebandingan komponennya terhadap jarak, lalu tentukan jenisnya, kemudian hitung divergensinya langsung, "
        "misalnya F = ⟨x², y², 0⟩.",
        "Contoh: F = ⟨x², y², 0⟩ bukan radial sejati karena komponennya kuadrat, dan divergensinya 2x + 2y, bukan 3. Latihan: "
        "periksa F = ⟨2x, 2y, 0⟩.",
        "Pembahasan tidak membahas medan yang radial hanya pada satu lingkaran; contoh memakai medan menyeluruh.",
        "Subbab ini memakai Subbab B dan menutup rangkaian pola medan.",
        "Memakai hasil divergensi radial 3 pada medan yang komponennya tidak sebanding jarak.",
        S3,
    ),
)
