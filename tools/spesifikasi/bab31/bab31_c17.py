# -*- coding: utf-8 -*-
"""bab31_c17.py — Bab 17 Buku 31: Aplikasi: Menjumlahkan Deret Terpotong dan Membaca Hasilnya."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 penerapan deret pangkat pada penjumlahan terpotong."
S2 = "Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh penjumlahan deret terpotong."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 penjumlahan suku demi suku untuk nilai fungsi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh perhitungan nilai fungsi lewat beberapa suku."

BAB = bab(
    "Aplikasi: Menjumlahkan Deret Terpotong dan Membaca Hasilnya",
    "Bab ini memakai deret pangkat untuk menghitung nilai fungsi pada titik tertentu dengan jumlah suku terbatas, lalu "
    "membaca ketelitian hasilnya.",
    "Batas galat yang dipakai hanya batas kasar dari deret geometri pembanding. Batas galat sisa Taylor yang lebih tajam "
    "menjadi isi Buku 32 Bab 7.",
    s(
        "Menghitung nilai fungsi dari beberapa suku",
        "Pembaca mampu menghitung nilai fungsi pada satu titik lewat deret terpotong.",
        ["Substitusi nilai x", "Jumlah beberapa suku", "Perbandingan dengan nilai acuan"],
        "Nilai fungsi pada titik di dalam radius dapat dihitung dengan menjumlahkan beberapa suku deretnya. Ketelitiannya "
        "bergantung pada besar suku yang dibuang.",
        "Substitusikan x, hitung suku-suku berurutan, jumlahkan sampai suku yang cukup kecil, lalu bandingkan hasilnya.",
        "Contoh: 1/(1 − 0,1) dihitung lewat 1 + 0,1 + 0,01 + 0,001 = 1,111 dan nilai acuannya 1,1111. Latihan: hitung "
        "1/(1 + 0,2) dengan empat suku.",
        "Pembahasan tidak menuntut ketelitian lebih dari empat angka; cukup beberapa suku pertama.",
        "Subbab ini melanjutkan fungsi geometri Bab 7 dan menjadi contoh penerapan pertama bab ini.",
        "Memakai deret di luar radiusnya sehingga hasilnya menyimpang jauh.",
        S2,
    ),
    s(
        "Batas galat lewat deret geometri pembanding",
        "Pembaca mampu membatasi galat penjumlahan terpotong dengan deret geometri.",
        ["Suku pertama yang dibuang", "Rasio pembanding", "Batas galat"],
        "Bila suku-suku setelah pemotongan dibatasi oleh deret geometri dengan rasio kurang dari 1, jumlah sisanya "
        "dibatasi oleh rumus jumlah geometri itu.",
        "Tentukan suku pertama sisa, tentukan rasionya, hitung batas jumlah geometrinya, lalu tuliskan batas galatnya.",
        "Contoh: pada 1/(1 − 0,1) sisa setelah empat suku dibatasi 0,0001/0,9 ≈ 0,00011. Latihan: batasi galat untuk "
        "1/(1 + 0,2) dengan empat suku.",
        "Pembahasan tidak memakai batas sisa Taylor; batas geometri dianggap cukup untuk contoh pada bab ini.",
        "Subbab ini melanjutkan Subbab A dan menjadi dasar pembacaan hasil pada Subbab D.",
        "Memakai suku terakhir sebagai batas galat tanpa memperhitungkan seluruh sisa.",
        S1,
    ),
    s(
        "Memilih banyak suku untuk ketelitian tertentu",
        "Pembaca mampu menentukan banyak suku yang diperlukan agar ketelitian yang diminta tercapai.",
        ["Toleransi yang diminta", "Batas galat", "Banyak suku minimum"],
        "Banyak suku ditentukan dengan menyelesaikan ketaksamaan antara batas galat dan toleransi. Karena batas galat "
        "menurun seperti pangkat rasio, penambahan suku menurunkan galat dengan cepat.",
        "Tetapkan toleransi, tulis batas galat sebagai fungsi banyak suku, selesaikan ketaksamaannya, lalu bulatkan ke atas.",
        "Contoh: untuk 1/(1 − 0,1) toleransi 10⁻⁶ memerlukan enam suku. Latihan: tentukan banyak suku untuk toleransi "
        "10⁻⁴ pada 1/(1 + 0,3).",
        "Pembahasan tidak membahas deret yang suku-sukunya tidak menurun secara monoton.",
        "Subbab ini melanjutkan Subbab B dan menjadi keterampilan inti bab ini.",
        "Menghentikan penjumlahan saat suku terlihat kecil tanpa membandingkan dengan toleransi.",
        S3,
    ),
    s(
        "Membaca hasil dan menafsirkan angkanya",
        "Pembaca mampu menafsirkan hasil penjumlahan terpotong beserta ketelitiannya.",
        ["Angka yang dapat dipercaya", "Pembulatan yang sesuai", "Penulisan hasil"],
        "Hasil penjumlahan terpotong hanya dapat dipercaya sampai angka tertentu sesuai batas galatnya. Menuliskan lebih "
        "banyak angka daripada yang dijamin termasuk menyesatkan.",
        "Hitung batas galatnya, tentukan angka pertama yang tidak dijamin, lalu tulis hasil sampai angka sebelumnya.",
        "Contoh: hasil 1,111 dengan galat di bawah 0,0002 ditulis 1,111 saja. Latihan: tulis hasil 1/(1 + 0,2) sampai "
        "angka yang dijamin.",
        "Pembahasan tidak membahas aturan pembulatan formal; cukup angka yang dijamin oleh batas galat.",
        "Subbab ini melanjutkan Subbab B dan C dan menjadi contoh pada latihan Bab 19.",
        "Menuliskan enam angka di belakang koma padahal galatnya di atas 10⁻³.",
        S4,
    ),
    s(
        "Kesalahan lazim pada penjumlahan terpotong",
        "Pembaca mampu mengenali kekeliruan yang sering muncul pada penjumlahan deret terpotong.",
        ["Memakai x di luar radius", "Mengabaikan tanda suku", "Membandingkan dengan deret salah"],
        "Kekeliruan tersering adalah memakai nilai x di luar radius dan mengabaikan tanda suku berganti yang memengaruhi "
        "arah galat. Keduanya menghasilkan angka yang tampak wajar tetapi salah.",
        "Periksa posisi x terhadap radius, catat tanda suku, lalu bandingkan hasilnya dengan batas galat.",
        "Contoh: 1/(1 − x) di x = 1,5 tidak dapat dihitung lewat deretnya. Latihan: periksa keabsahan pemakaian deret "
        "1/(1 + x) di x = 2.",
        "Pembahasan tidak membahas deret dengan radius nol; contoh dibatasi pada deret beradius positif.",
        "Subbab ini menutup Bab 17 dan menyambung ke integrasi lewat deret Bab 18.",
        "Menjumlahkan deret di luar radius lalu menyebut hasilnya sebagai nilai fungsi.",
        S2,
    ),
)
