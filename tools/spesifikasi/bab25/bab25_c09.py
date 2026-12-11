# -*- coding: utf-8 -*-
"""bab25_c09.py — Bab 9 Buku 25: Aplikasi Gravitasi, Pegas, dan Potensial Listrik."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 penerapan potensial."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 potensial fisika."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Physical Potentials*."

BAB = bab(
    "Aplikasi: Gravitasi, Pegas, dan Potensial Listrik",
    "Bab ini menerapkan potensial skalar pada tiga sistem gaya yang paling lazim.",
    "Tanpa penurunan hukum fisika dari prinsip pertama; bentuk medan dipakai sebagai titik tolak.",
    s(
        "Potensial gravitasi dekat permukaan",
        "Pembaca mampu menghitung potensial, lalu memakainya untuk kerja angkat.",
        ["Medan ⟨0, −m g⟩", "Potensial m g y", "Contoh massa 2 kg dengan g = 10"],
        "Potensial gravitasi dekat permukaan berbentuk m g y dengan acuan di ketinggian nol. Kerja angkat sama dengan kenaikan "
        "potensial itu.",
        "Pertama tuliskan medannya, lalu cari potensialnya, kemudian hitung selisihnya, misalnya massa 2 kg dengan g = 10.",
        "Contoh: benda 2 kg yang naik 3 m mengalami kenaikan potensial 60 joule. Latihan: hitung untuk kenaikan 5 m pada massa "
        "1,5 kg.",
        "Pembahasan tidak membahas perubahan g terhadap ketinggian; g dianggap tetap.",
        "Subbab ini memakai Subbab A Bab 8 dan kerja gravitasi Buku 24 Bab 6.",
        "Menukar tanda potensial sehingga kerja angkat menjadi negatif.",
        S1,
    ),
    s(
        "Potensial pegas",
        "Pembaca mampu menurunkan potensial pegas, lalu menghitung kerja pelepasan.",
        ["Potensial −k x²/2 atau k x²/2", "Pilihan acuan di titik setimbang", "Contoh k = 2 dan x = 3"],
        "Potensial pegas berbentuk kuadrat simpangan sehingga simetris terhadap titik setimbang. Kerja pelepasan dari simpangan x "
        "ke nol sama dengan energi yang tersimpan.",
        "Pertama pilih acuan di titik setimbang, lalu tuliskan potensialnya, kemudian hitung selisihnya, misalnya k = 2 dan x = 3.",
        "Contoh: pegas k = 2 pada simpangan 3 menyimpan energi 9 joule. Latihan: hitung energi pada simpangan 4 dengan k = 3.",
        "Pembahasan tidak membahas pegas tak linear; contoh memakai pegas linear.",
        "Subbab ini memakai Subbab B Bab 7 dan kerja pegas Buku 24 Bab 6.",
        "Menuliskan potensial pegas berpangkat satu sehingga energinya salah.",
        S2,
    ),
    s(
        "Potensial listrik satu muatan titik",
        "Pembaca mampu menghitung potensial, lalu menjelaskan tandanya untuk muatan berbeda.",
        ["Potensial k q/r", "Tanda mengikuti muatan", "Contoh muatan positif dan negatif"],
        "Potensial listrik satu muatan titik berbentuk k q/r dengan acuan di tak hingga. Tandanya mengikuti tanda muatan sumbernya "
        "sehingga muatan negatif memberi potensial negatif.",
        "Pertama tentukan muatannya, lalu hitung potensialnya pada jarak tertentu, kemudian periksa tandanya, misalnya muatan positif "
        "dan negatif.",
        "Contoh: muatan positif memberi potensial 9 volt pada jarak tertentu bila k q/r = 9. Latihan: tentukan tanda potensial muatan "
        "negatif pada jarak yang sama.",
        "Pembahasan tidak membahas superposisi beberapa muatan; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab D Bab 7 dan medan kebalikan jarak Buku 23 Bab 8.",
        "Membuang tanda muatan sehingga potensial negatif ditulis positif.",
        S3,
    ),
    s(
        "Medan gravitasi Newton dan potensialnya",
        "Pembaca mampu menurunkan potensial, lalu menghitung kerja jatuh.",
        ["Medan −G M r̂/r²", "Potensial −G M/r", "Contoh kerja jatuh dari jarak jauh"],
        "Medan gravitasi Newton berbentuk −G M r̂/r² dan potensialnya −G M/r dengan acuan di tak hingga. Kerja medan saat benda jatuh "
        "sama dengan penurunan potensialnya.",
        "Pertama tuliskan potensialnya, lalu hitung nilainya di kedua jarak, kemudian kurangkan, misalnya kerja jatuh dari jarak "
        "jauh.",
        "Contoh: potensial −G M/r bernilai nol di tak hingga dan negatif di jarak berhingga sehingga jatuh menurunkan potensial. "
        "Latihan: hitung selisih potensial antara r = 2R dan r = R.",
        "Pembahasan tidak membahas energi orbit; perhitungannya dibatasi pada selisih potensial.",
        "Subbab ini memakai Subbab C dan Subbab D Bab 7.",
        "Menghilangkan tanda negatif pada potensial gravitasi.",
        S1,
    ),
    s(
        "Kasus batas: potensial gabungan beberapa sumber",
        "Pembaca mampu menjumlahkan potensial, lalu menjelaskan mengapa penjumlahannya skalar.",
        ["Penjumlahan skalar potensial", "Titik dengan potensial nol", "Contoh dua muatan berlawanan"],
        "Potensial dari beberapa sumber dijumlahkan secara skalar, bukan vektor, karena potensial adalah besaran skalar. Penjumlahan "
        "itu memudahkan pencarian titik dengan potensial nol.",
        "Pertama hitung potensial tiap sumber, lalu jumlahkan secara aljabar, kemudian cari titik nolnya, misalnya dua muatan "
        "berlawanan.",
        "Contoh: dua muatan sama besar berlawanan tanda memberi potensial nol pada bidang pembagi tegak lurus. Latihan: tentukan "
        "potensial di titik tengah dua muatan positif sama besar.",
        "Pembahasan tidak membahas medan resultan pada kasus itu; pembahasannya dibatasi pada potensial.",
        "Subbab ini memakai Subbab C dan Subbab A sampai D serta menutup rangkaian aplikasi.",
        "Menjumlahkan potensial secara vektor sehingga hasilnya salah arah.",
        S2,
    ),
)
