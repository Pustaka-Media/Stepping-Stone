# -*- coding: utf-8 -*-
"""bab27_c10.py — Bab 10 Buku 27: Aplikasi Sirkulasi pada Medan Fluida."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 aplikasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 penerapan aliran."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Circulation Applications of Stokes*."

BAB = bab(
    "Aplikasi Sirkulasi pada Medan Fluida Sederhana",
    "Bab ini membaca sirkulasi sepanjang lintasan tertutup dari putaran lokal di dalam permukaannya.",
    "Tanpa penyelesaian persamaan gerak fluida; medan kecepatan diberikan sebagai titik tolak.",
    s(
        "Sirkulasi ruang dari putaran permukaan",
        "Pembaca mampu menghubungkan keduanya, lalu menafsirkan hasilnya.",
        ["Putaran lokal pada permukaan", "Sirkulasi sepanjang batas", "Contoh medan putar tegak"],
        "Sirkulasi sepanjang lintasan ruang merupakan penjumlahan putaran lokal pada permukaan yang dibentanginya. Tafsir itu "
        "memperluas gagasan sirkulasi bidang ke lintasan ruang.",
        "Pertama hitung putaran lokalnya, lalu integralkan atas permukaannya, kemudian bandingkan dengan sirkulasi batasnya, misalnya "
        "medan putar tegak.",
        "Contoh: medan ⟨−y, x, 0⟩ pada cakram mendatar di z = 2 memberi sirkulasi 2π. Latihan: hitung untuk cakram berjari-jari 3.",
        "Pembahasan tidak membahas medan aliran tiga dimensi yang rumit; contoh memakai medan sederhana.",
        "Subbab ini memakai Subbab A Bab 3 dan sirkulasi Buku 24 Bab 8.",
        "Menganggap sirkulasi ruang bergantung panjang lintasannya saja.",
        S1,
    ),
    s(
        "Medan dengan putaran searah sumbu tertentu",
        "Pembaca mampu memilih permukaan, lalu menghitung sirkulasi paling ringan.",
        ["Curl searah satu sumbu", "Permukaan tegak lurus sumbu itu", "Contoh medan berputar terhadap sumbu z"],
        "Medan yang curl-nya searah satu sumbu paling ringan dihitung pada permukaan yang tegak lurus sumbu itu. Pada permukaan "
        "semacam itu hanya satu komponen curl yang berperan.",
        "Pertama hitung curl-nya, lalu pilih permukaan tegak lurusnya, kemudian hitung sirkulasinya, misalnya medan berputar terhadap "
        "sumbu z.",
        "Contoh: medan ⟨−y, x, 0⟩ pada cakram mendatar memakai komponen z curl saja. Latihan: pilih permukaan untuk medan "
        "⟨0, −z, y⟩.",
        "Pembahasan tidak membahas medan dengan curl berarah berubah; bentuk itu dipecah pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 9.",
        "Memilih permukaan yang sejajar curl sehingga integrannya nol.",
        S2,
    ),
    s(
        "Pembacaan pusaran dan aliran translasi",
        "Pembaca mampu membedakan keduanya, lalu menjelaskan hasil sirkulasinya.",
        ["Pusaran memberi sirkulasi bukan nol", "Translasi memberi sirkulasi nol", "Contoh dua medan"],
        "Aliran berpusar memberi sirkulasi bukan nol pada lintasan yang mengelilingi pusatnya, sedangkan aliran translasi memberi "
        "sirkulasi nol. Perbedaan itu menjadi ciri pembacaan medan.",
        "Pertama hitung curl-nya, lalu pilih lintasan pengelilingnya, kemudian hitung sirkulasinya, misalnya dua medan berbeda.",
        "Contoh: medan ⟨−y, x, 0⟩ memberi sirkulasi 2π, sedangkan medan seragam memberi 0. Latihan: hitung medan ⟨−2y, 2x, 0⟩.",
        "Pembahasan tidak membahas aliran dengan pusaran ganda; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab B serta Subbab A Bab 6.",
        "Menyimpulkan aliran berpusar dari medan yang hanya tampak berbelok.",
        S3,
    ),
    s(
        "Sirkulasi pada lintasan di bidang miring",
        "Pembaca mampu memilih permukaan, lalu menghitung sirkulasi pada bidang miring.",
        ["Bidang miring sebagai penutup", "Faktor proyeksi pada lintasan", "Contoh segitiga ruang"],
        "Lintasan pada bidang miring dibentangi oleh bidang itu sendiri sehingga perhitungannya ringkas. Faktor proyeksi bidang "
        "memengaruhi besarnya hasil.",
        "Pertama susun bidang penutupnya, lalu hitung normal dan faktornya, kemudian hitung sirkulasinya, misalnya segitiga ruang.",
        "Contoh: segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) dengan medan berputar terhadap sumbu z memberi hasil yang dapat dihitung "
        "melalui bidangnya. Latihan: tentukan faktor proyeksi bidang 2x + y + z = 2.",
        "Pembahasan tidak membahas lintasan yang tidak planar; bentuk itu ada pada Bab 7 dan Bab 8.",
        "Subbab ini memakai Subbab A Bab 9 dan Subbab B.",
        "Menghilangkan faktor proyeksi bidang miring.",
        S1,
    ),
    s(
        "Kasus batas: sirkulasi nol pada aliran berputar ruang",
        "Pembaca mampu menjelaskan hasil nol, lalu memilih permukaan yang memperlihatkannya.",
        ["Putaran yang tegak lurus normal", "Hasil nol pada permukaan tertentu", "Contoh medan berputar mendatar"],
        "Sirkulasi dapat nol meski aliran berputar, bila curl-nya tegak lurus normal permukaan yang dipilih. Keadaan itu dikenali dari "
        "hasil kali titik yang lenyap.",
        "Pertama hitung curl-nya, lalu bandingkan dengan normalnya, kemudian tafsirkan hasilnya, misalnya medan berputar mendatar.",
        "Contoh: medan ⟨−y, x, 0⟩ pada permukaan tegak memberi sirkulasi nol karena curl tegak lurus normalnya. Latihan: periksa "
        "medan serupa pada permukaan miring.",
        "Pembahasan tidak membahas pemilihan permukaan yang menyesatkan; bentuk itu ada pada Bab 12.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi sirkulasi.",
        "Menyimpulkan aliran tidak berputar karena satu permukaan memberi hasil nol.",
        S2,
    ),
)
