# -*- coding: utf-8 -*-
"""bab22_c14.py — Bab 14 Buku 22: Aplikasi Medan dalam Fisika."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 penerapan medan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 penerapan medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Fields in Physics*."

BAB = bab(
    "Aplikasi Medan dalam Fisika: Gaya dan Kecepatan",
    "Bab ini memakai medan untuk menerangkan gaya kontak dan aliran kecepatan dalam konteks nyata.",
    "Tanpa hukum fisika lanjutan; yang dipakai hanya pemodelan medan dari data sederhana.",
    s(
        "Medan gravitasi sebagai medan radial",
        "Pembaca mampu menuliskan medan gravitasi, lalu memeriksa arahnya terhadap pusat massa.",
        ["Arah menuju pusat massa", "Besar sebanding kebalikan kuadrat jarak", "Contoh dua massa titik"],
        "Medan gravitasi di sekitar satu massa titik mengarah ke pusat massa itu dengan besar sebanding kebalikan kuadrat "
        "jaraknya. Bentuknya medan radial yang menuju pusat.",
        "Pertama tentukan pusat massanya, lalu tuliskan arahnya, kemudian hitung besarnya pada satu jarak, misalnya dua massa "
        "titik.",
        "Contoh: pada jarak 2 dari pusat bermassa 8, besar medan gravitasi sebanding 8/4 = 2 satuan. Latihan: hitung "
        "perbandingan besar medan pada jarak 1 dan 3.",
        "Pembahasan tidak membahas medan gravitasi banyak massa secara rinci; penjumlahannya hanya disebut sebagai superposisi.",
        "Subbab ini memakai medan radial Bab 13 dan hukum gravitasi Buku 14 Bab 1.",
        "Menggambar medan gravitasi menjauhi pusat massa, padahal arahnya menuju pusat.",
        S1,
    ),
    s(
        "Medan listrik dan prinsip superposisi",
        "Pembaca mampu menyusun medan listrik dua muatan, lalu menjumlahkannya secara vektor.",
        ["Arah menjauhi muatan positif", "Superposisi dua medan", "Contoh dua muatan berlawanan tanda"],
        "Medan listrik dari muatan positif mengarah menjauhi muatan itu, sedangkan dari muatan negatif menuju muatan itu. Medan "
        "gabungan diperoleh dengan menjumlahkan vektor medan tiap muatan.",
        "Pertama hitung medan tiap muatan pada titik yang ditinjau, lalu jumlahkan secara vektor, kemudian periksa arah "
        "gabungannya, misalnya dua muatan berlawanan tanda.",
        "Contoh: pada titik tengah dua muatan sama besar berlawanan tanda, kedua medan searah sehingga gabungannya berlipat dua. "
        "Latihan: tentukan arah gabungan bila kedua muatan positif.",
        "Pembahasan tidak membahas potensial listrik; pembahasannya ada pada cabang Fisika.",
        "Subbab ini memakai Subbab A dan penjumlahan medan Bab 9.",
        "Menjumlahkan besar medan tanpa memperhatikan arahnya, sehingga hasil gabungannya terlalu besar.",
        S2,
    ),
    s(
        "Medan kecepatan pada aliran sederhana",
        "Pembaca mampu memodelkan aliran sederhana, lalu memeriksa pola garis alirnya.",
        ["Aliran seragam", "Aliran di antara dua plat", "Contoh aliran bergeser"],
        "Aliran sederhana dimodelkan dengan medan kecepatan yang komponennya bergantung pada satu arah. Pola garis alirnya "
        "mengikuti bentuk komponen itu.",
        "Pertama tentukan komponen kecepatannya, lalu periksa ketergantungannya pada posisi, kemudian gambar garis alirnya, "
        "misalnya aliran di antara dua plat.",
        "Contoh: aliran ⟨y, 0⟩ di antara plat y = 0 dan y = 1 bergerak paling cepat di dekat plat atas. Latihan: gambarkan garis "
        "alir aliran ⟨0, x⟩.",
        "Pembahasan tidak membahas kekentalan dan tekanan fluida; model dibatasi pada medan kecepatan yang diberikan.",
        "Subbab ini memakai medan kecepatan Bab 6 dan garis alir Bab 7.",
        "Menganggap besar kecepatan tetap pada seluruh penampang aliran, padahal komponennya bergantung posisi.",
        S3,
    ),
    s(
        "Verifikasi dimensi pada model medan",
        "Pembaca mampu memeriksa satuan model medan, lalu menolak model yang satuannya tidak konsisten.",
        ["Satuan tiap komponen", "Konsistensi dengan besaran fisis", "Contoh medan gaya dan medan kecepatan"],
        "Setiap komponen medan harus memiliki satuan yang sama dengan besaran fisis yang diwakilinya. Model yang satuannya tidak "
        "konsisten tidak dapat dipakai.",
        "Pertama tentukan satuan besaran yang dimodelkan, lalu periksa satuan tiap komponennya, kemudian tolak model yang tidak "
        "sesuai, misalnya medan gaya dan medan kecepatan.",
        "Contoh: medan gaya harus bersatuan newton pada ketiga komponennya, bukan campuran newton dan meter. Latihan: periksa "
        "satuan medan kecepatan ⟨2t, 0⟩.",
        "Pembahasan tidak membahas analisis dimensi lanjutan; pemeriksaan dibatasi pada kesamaan satuan komponen.",
        "Subbab ini memakai Subbab A sampai C dan tafsir laju Bab 5.",
        "Mencampur satuan pada komponen berbeda, sehingga modelnya tidak bermakna fisis.",
        S1,
    ),
    s(
        "Kasus batas: medan yang berubah terhadap waktu",
        "Pembaca mampu mengenali medan bergantung waktu, lalu menjelaskan mengapa di luar cakupan buku ini.",
        ["Peubah t pada komponen medan", "Perbedaan dengan medan tunak", "Contoh medan ⟨t x, 0⟩"],
        "Medan yang komponennya memuat waktu berubah di setiap titik seiring waktu. Buku ini membahas medan tunak, sehingga "
        "medan bergantung waktu hanya dikenali bentuknya.",
        "Pertama periksa apakah komponennya memuat t, lalu tentukan jenis medannya, kemudian catat batas cakupannya, misalnya "
        "⟨t x, 0⟩.",
        "Contoh: medan ⟨t x, 0⟩ berubah besar dan arahnya seiring waktu meskipun titiknya tetap. Latihan: tentukan jenis medan "
        "⟨x, t⟩.",
        "Pembahasan tidak membahas aliran tak tunak; bentuk itu hanya dikenali tanpa dihitung.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian penerapan medan.",
        "Memakai rumus medan tunak pada medan bergantung waktu, sehingga hasilnya tidak berlaku.",
        S2,
    ),
)
