# -*- coding: utf-8 -*-
"""bab35_c09.py — Bab 9 Buku 35: Keberadaan dan Keunikan Solusi: Tinjauan."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Intervals of Validity*, pernyataan keberadaan dan keunikan orde satu."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan keberadaan solusi masalah nilai awal."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 catatan keunikan solusi."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, gagasan keberadaan dan keunikan tanpa pembuktian formal."

BAB = bab(
    "Keberadaan dan Keunikan Solusi: Tinjauan",
    "Bab ini meninjau syarat yang menjamin masalah nilai awal memiliki solusi dan bahwa solusi itu tunggal, beserta akibat "
    "praktisnya bagi pekerjaan penyelesaian.",
    "Teorema dinyatakan tanpa pembuktian. Pembuktian formalnya berada di luar cakupan buku ini dan diserahkan pada kajian "
    "persamaan diferensial.",
    s(
        "Pernyataan teorema keberadaan dan keunikan",
        "Pembaca mampu menyebutkan syarat cukup keberadaan dan keunikan solusi masalah nilai awal.",
        ["Kekontinuan f", "Kekontinuan turunan parsial", "Selang jaminan"],
        "Bila f dan turunan parsialnya terhadap y kontinu di sekitar titik awal, masalah nilai awal memiliki solusi tunggal "
        "pada suatu selang di sekitar titik itu. Syarat ini cukup, bukan syarat perlu.",
        "Periksa kekontinuan f dan turunan parsialnya di sekitar titik awal, lalu simpulkan jaminan yang berlaku.",
        "Contoh: y' = x − y memiliki f dan turunan parsialnya kontinu di seluruh bidang sehingga solusinya tunggal di setiap "
        "titik awal. Latihan: periksa syarat itu untuk y' = √y di titik awal nol.",
        "Pembahasan tidak membuktikan teorema; pernyataan dan pemakaiannya yang dibahas.",
        "Subbab ini melanjutkan pembacaan medan Bab 8 dan menjadi jaminan pekerjaan penyelesaian.",
        "Menganggap syarat teorema sebagai syarat perlu sehingga menyimpulkan tidak ada solusi terlalu cepat.",
        S1,
    ),
    s(
        "Titik tempat keunikan gagal",
        "Pembaca mampu mengenali titik tempat keunikan solusi tidak dijamin.",
        ["Turunan parsial tak terbatas", "Pembagian oleh nol", "Contoh akar"],
        "Keunikan tidak dijamin di titik tempat turunan parsial f terhadap y tidak kontinu, misalnya karena pembagian oleh "
        "nol atau akar yang turunannya tak terbatas. Di titik semacam itu, dua solusi berbeda dapat melalui titik yang sama.",
        "Hitung turunan parsial, cari titik tempatnya tidak kontinu, lalu periksa apakah titik awal berada di sana.",
        "Contoh: y' = √y memiliki turunan parsial 1/(2√y) yang tak terbatas di y = 0, sehingga keunikan tidak dijamin di "
        "sana. Latihan: periksa titik awal (0; 1).",
        "Pembahasan tidak membahas contoh dua solusi secara rinci; gejalanya yang ditunjukkan.",
        "Subbab ini melanjutkan Subbab A dan menjadi peringatan praktis.",
        "Menyimpulkan masalah tidak memiliki solusi hanya karena keunikan tidak dijamin.",
        S4,
    ),
    s(
        "Selang jaminan dan selang sebenarnya",
        "Pembaca mampu membedakan selang yang dijamin teorema dari selang tempat jawaban sebenarnya berlaku.",
        ["Selang jaminan", "Selang jawaban", "Perbedaan keduanya"],
        "Teorema menjamin solusi pada suatu selang di sekitar titik awal, tetapi selang itu tidak selalu yang terluas. "
        "Selang sebenarnya ditentukan oleh bentuk jawaban, misalnya oleh titik singular.",
        "Tentukan selang jaminan dari teorema, tentukan selang jawaban dari rumusnya, lalu bandingkan keduanya.",
        "Contoh: y' = y² dengan y(0) = 1 dijamin pada selang kecil, sedangkan jawabannya berlaku sampai t < 1. Latihan: "
        "tentukan selang jawaban untuk y(0) = 0,5.",
        "Pembahasan tidak membahas perluasan selang jaminan; perbandingan dua selang yang ditekankan.",
        "Subbab ini melanjutkan Subbab A dan selang berlaku Bab 5.",
        "Menyebut selang jaminan sebagai selang terluas tempat jawaban berlaku.",
        S2,
    ),
    s(
        "Akibat praktis bagi penyelesaian",
        "Pembaca mampu menjelaskan akibat jaminan keberadaan bagi cara bekerja.",
        ["Kepastian ada solusi", "Pemeriksaan tetap perlu", "Batas penerapan"],
        "Bila syarat terpenuhi, pencarian solusi tidak sia-sia karena solusinya pasti ada dan tunggal. Namun jawaban yang "
        "diperoleh tetap perlu diperiksa, karena jaminan tidak menunjukkan bentuk jawabannya.",
        "Periksa syarat, kerjakan penyelesaian, periksa jawaban, lalu tentukan selang berlakunya.",
        "Contoh: jaminan pada y' = x − y membuat penyelesaian y = x − 1 + 2e^{−x} dapat dipercaya sebagai satu-satunya "
        "solusi. Latihan: periksa jaminan untuk satu masalah pilihan.",
        "Pembahasan tidak membahas persamaan yang tidak memenuhi syarat namun tetap memiliki solusi; kasus itu disebut "
        "sebagai kemungkinan.",
        "Subbab ini melanjutkan Subbab A sampai C dan menyambung ke model terapan Bab 10.",
        "Menganggap jaminan teorema menggantikan pemeriksaan jawaban.",
        S3,
    ),
    s(
        "Memeriksa syarat sebelum memilih metode",
        "Pembaca mampu memeriksa syarat keberadaan sebelum menetapkan metode penyelesaian.",
        ["Titik awal", "Kekontinuan", "Pilihan metode"],
        "Pemeriksaan syarat dilakukan lebih dahulu karena titik awal di daerah yang tidak memenuhi syarat menuntut kehati-"
        "hatian khusus. Di daerah yang memenuhi syarat, metode baku dapat dipakai dengan tenang.",
        "Tandai titik awal, periksa kekontinuan di sekitarnya, lalu pilih metode dan catat selang jaminannya.",
        "Contoh: titik awal pada y = 0 untuk y' = √y menuntut pemeriksaan tambahan sebelum memakai pemisahan peubah. Latihan: "
        "periksa satu titik awal pilihan.",
        "Pembahasan tidak membahas penanganan titik yang tidak memenuhi syarat; hanya pemeriksaannya yang dilatih.",
        "Subbab ini menutup Bab 9 dan menyambung ke model kimia Bab 10.",
        "Langsung memakai metode baku tanpa memeriksa letak titik awalnya.",
        S1,
    ),
)
