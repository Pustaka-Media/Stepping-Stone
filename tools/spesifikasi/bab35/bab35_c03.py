# -*- coding: utf-8 -*-
"""bab35_c03.py — Bab 3 Buku 35: Solusi Eksponensial: Pertumbuhan dan Peluruhan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 model pertumbuhan dan peluruhan eksponensial."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 persamaan diferensial pertumbuhan dan peluruhan."
S3 = "Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh populasi dan peluruhan zat."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, penyelesaian y' = ky dengan nilai awal."

BAB = bab(
    "Solusi Eksponensial: Pertumbuhan dan Peluruhan",
    "Bab ini menyelesaikan persamaan laju sebanding dengan besaran itu sendiri, lalu memakai penyelesaiannya pada "
    "pertumbuhan populasi, peluruhan zat radioaktif, dan bunga majemuk.",
    "Pembahasan dibatasi pada laju sebanding dengan besaran, tanpa batas daya tampung. Model dengan batas itu dibahas pada "
    "Bab 4.",
    s(
        "Menyelesaikan y′ = ky",
        "Pembaca mampu menyelesaikan persamaan laju sebanding besaran beserta nilai awalnya.",
        ["Pemisahan peubah", "Konstanta integrasi", "Penentuan konstanta"],
        "Persamaan y' = ky diselesaikan dengan memisahkan peubah sehingga muncul bentuk logaritma, lalu dieksponensialkan. "
        "Nilai awal menentukan konstanta yang tersisa.",
        "Pisahkan peubah, integrasikan kedua ruas, eksponensialkan, lalu tentukan konstanta dari nilai awal.",
        "Contoh: y' = 3y dengan y(0) = 2 memberi y = 2e^{3t}, sehingga y(1) = 40,171. Latihan: selesaikan y' = 0,5y dengan "
        "y(0) = 4.",
        "Pembahasan tidak membahas penyelesaian dengan deret; pemisahan peubah dianggap cukup.",
        "Subbab ini melanjutkan formulasi model Bab 2 dan menjadi rumus dasar bab ini.",
        "Menambahkan konstanta integrasi setelah eksponensialkan sehingga bentuk jawabannya keliru.",
        S4,
    ),
    s(
        "Tetapan laju dan waktu ganda",
        "Pembaca mampu menafsirkan tetapan laju dan menghitung waktu ganda.",
        ["Tanda tetapan laju", "Waktu ganda", "Hubungan dengan laju persen"],
        "Tetapan laju positip menandakan pertumbuhan dan tetapan negatif menandakan peluruhan. Waktu ganda adalah lama waktu "
        "agar besaran berlipat dua, yang hanya bergantung pada tetapan laju.",
        "Tentukan tanda tetapan, hitung waktu ganda sebagai logaritma dua dibagi tetapan, lalu tafsirkan hasilnya.",
        "Contoh: laju 5 persen per tahun memberi waktu ganda sekitar 13,86 tahun. Latihan: hitung waktu ganda untuk laju 8 "
        "persen per tahun.",
        "Pembahasan tidak membahas laju yang berubah terhadap waktu; tetapan laju dianggap tetap.",
        "Subbab ini melanjutkan Subbab A dan menjadi tafsiran praktis.",
        "Menganggap waktu ganda bergantung pada besaran awal, padahal tidak.",
        S3,
    ),
    s(
        "Peluruhan radioaktif dan waktu paruh",
        "Pembaca mampu memakai waktu paruh untuk menentukan tetapan peluruhan.",
        ["Waktu paruh", "Tetapan negatif", "Sisa setelah selang tertentu"],
        "Waktu paruh adalah lama waktu agar separuh zat meluruh. Dari waktu paruh, tetapan peluruhan dihitung sebagai "
        "logaritma dua dibagi waktu paruh.",
        "Tentukan waktu paruh, hitung tetapan peluruhannya, lalu hitung sisa zat pada waktu yang ditanyakan.",
        "Contoh: karbon-14 berwaktu paruh 5730 tahun memberi tetapan 0,00012097 per tahun dan sisa 29,83 persen setelah 10000 "
        "tahun. Latihan: hitung sisa setelah 20000 tahun.",
        "Pembahasan tidak membahas rantai peluruhan berantai; satu zat dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi contoh peluruhan baku.",
        "Memakai tanda positif pada tetapan peluruhan sehingga zatnya bertambah.",
        S1,
    ),
    s(
        "Bunga majemuk kontinu",
        "Pembaca mampu menghubungkan bunga majemuk kontinu dengan persamaan diferensial.",
        ["Laju bunga", "Perbandingan dengan bunga tahunan", "Nilai setelah t tahun"],
        "Bunga majemuk kontinu mengandaikan bunga ditambahkan setiap saat sehingga saldo memenuhi S' = rS. Penyelesaiannya "
        "adalah eksponensial, dan nilainya lebih tinggi daripada bunga tahunan pada laju yang sama.",
        "Tentukan laju dan saldo awal, selesaikan S' = rS, lalu bandingkan hasilnya dengan bunga tahunan.",
        "Contoh: saldo 1000 dengan laju 6 persen kontinu menjadi 1061,84 setelah satu tahun, sedangkan bunga tahunan memberi "
        "1060. Latihan: hitung untuk laju 10 persen.",
        "Pembahasan tidak membahas bunga majemuk bulanan secara rinci; hanya dua bentuk dibandingkan.",
        "Subbab ini melanjutkan Subbab A dan menjadi penerapan keuangan sederhana.",
        "Memakai rumus bunga tahunan untuk kasus kontinu sehingga hasilnya sedikit terlalu kecil.",
        S2,
    ),
    s(
        "Memeriksa jawaban model eksponensial",
        "Pembaca mampu memeriksa jawaban model eksponensial dengan turunan dan nilai awal.",
        ["Substitusi ke persamaan", "Pemeriksaan nilai awal", "Pemeriksaan tanda"],
        "Jawaban model diperiksa dengan menurunkan kembali fungsinya dan mensubstitusikannya ke persamaan, lalu memeriksa "
        "nilai awalnya. Pemeriksaan tanda memastikan arah pertumbuhan atau peluruhan benar.",
        "Turunkan jawaban, substitusikan, periksa nilai awal, lalu periksa tanda tetapan lajunya.",
        "Contoh: y = 2e^{3t} memberi y' = 6e^{3t} = 3y dan y(0) = 2 sehingga jawabannya benar. Latihan: periksa jawaban "
        "y = 4e^{0,5t}.",
        "Pembahasan tidak membahas pemeriksaan dengan data; pemeriksaan aljabar dianggap cukup.",
        "Subbab ini menutup Bab 3 dan menyambung ke model logistik Bab 4.",
        "Memeriksa nilai awal saja tanpa memeriksa apakah persamaannya dipenuhi.",
        S3,
    ),
)
