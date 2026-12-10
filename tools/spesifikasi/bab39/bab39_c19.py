# -*- coding: utf-8 -*-
"""bab39_c19.py — Bab 19 Buku 39: Latihan Pembuktian: Turunan dan Teorema Nilai Rata-Rata."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan turunan dan teorema nilai rata-rata."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), latihan §5.2 dan §5.3."
S3 = "MIT OpenCourseWare 18.100A, *Problem Sets*, latihan teorema Rolle."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), latihan teorema nilai rata-rata."

BAB = bab(
    "Latihan Pembuktian: Turunan dan Teorema Nilai Rata-Rata",
    "Bab ini melatih pembuktian turunan dari definisi serta penerapan teorema Rolle dan teorema nilai rata-rata beserta akibatnya.",
    "Pembahasan dibatasi pada fungsi elementer yang terdiferensiasi. Turunan fungsi implisit dan turunan orde tinggi tidak "
    "dibahas.",
    s(
        "Bukti turunan dari definisi",
        "Pembaca mampu membuktikan turunan fungsi elementer dari definisinya.",
        ["Hasil bagi beda", "Penyederhanaan", "Limit"],
        "Pembuktian turunan dimulai dengan menyusun hasil bagi beda, lalu menyederhanakannya sehingga limitnya dapat dihitung "
        "tanpa bentuk tak tentu.",
        "Susun hasil bagi bedanya, sederhanakan dengan aljabar, hitung limitnya, lalu tulis hasilnya.",
        "Contoh: turunan fungsi kuadrat di titik dua diperoleh dari hasil bagi beda yang tereduksi menjadi empat. Latihan: buktikan "
        "turunan fungsi kebalikan dari definisinya.",
        "Pembahasan tidak membahas fungsi yang turunannya hanya ada di sebagian titik; fungsi elementer dipakai.",
        "Subbab ini melanjutkan definisi turunan Bab 9 dan menjadi pola pertama.",
        "Membagi dengan jarak yang menuju nol tanpa mengambil limitnya sehingga hasilnya tidak sah.",
        S1,
    ),
    s(
        "Penerapan teorema Rolle",
        "Pembaca mampu menerapkan teorema Rolle pada fungsi konkret.",
        ["Ketiga syarat", "Titik turunan nol", "Pemeriksaan"],
        "Penerapan teorema Rolle menuntut pemeriksaan ketiga syaratnya: kontinu pada selang tertutup, terdiferensiasi di dalamnya, "
        "dan bernilai sama di kedua ujung. Setelah itu titik dengan turunan nol dapat dicari.",
        "Periksa ketiga syaratnya, tentukan titik dengan turunan nol, lalu periksa letaknya di dalam selang.",
        "Contoh: fungsi yang bernilai nol di nol dan di dua memiliki titik turunan nol di satu. Latihan: tentukan titik itu untuk "
        "fungsi yang bernilai sama di satu dan tiga.",
        "Pembahasan tidak membahas fungsi dengan turunan tak hingga; fungsi terdiferensiasi dipakai.",
        "Subbab ini melanjutkan teorema Rolle Bab 10 dan menjadi penerapan.",
        "Mencari titik turunan nol tanpa memeriksa syarat nilai sama di kedua ujung.",
        S3,
    ),
    s(
        "Penerapan teorema nilai rata-rata",
        "Pembaca mampu menerapkan teorema nilai rata-rata untuk menaksir perubahan fungsi.",
        ["Laju rata-rata", "Titik dengan laju sesaat sama", "Taksiran"],
        "Teorema nilai rata-rata menyatakan bahwa laju sesaat di suatu titik sama dengan laju rata-rata pada selangnya. Akibatnya "
        "perubahan fungsi dapat ditaksir dari batas turunannya.",
        "Hitung laju rata-ratanya, cari titik dengan laju sesaat sama, lalu pakai batas turunannya untuk menaksir perubahan.",
        "Contoh: fungsi dengan turunan paling besar dua pada selang panjang satu berubah paling banyak dua. Latihan: taksir "
        "perubahan fungsi dengan turunan paling besar lima pada selang panjang dua.",
        "Pembahasan tidak membahas teorema Taylor; taksiran orde satu dipakai.",
        "Subbab ini melanjutkan Subbab B dan teorema nilai rata-rata Bab 10.",
        "Menggunakan batas turunan di satu titik untuk seluruh selang sehingga taksirannya tidak sah.",
        S2,
    ),
    s(
        "Akibat kemonotonan dan ketaksamaan",
        "Pembaca mampu memakai akibat teorema nilai rata-rata untuk membuktikan ketaksamaan.",
        ["Tanda turunan", "Nilai di satu titik", "Ketaksamaan"],
        "Ketaksamaan antara dua fungsi dibuktikan dengan memeriksa tanda selisihnya melalui turunannya. Bila turunan selisihnya "
        "bertanda tertentu dan nilainya nol di satu titik, ketaksamaannya berlaku.",
        "Susun selisih kedua fungsinya, periksa tanda turunannya, periksa nilai di satu titik, lalu simpulkan ketaksamaannya.",
        "Contoh: fungsi eksponensial melebihi satu ditambah peubahnya untuk peubah positif, dibuktikan dari tanda turunan "
        "selisihnya. Latihan: buktikan ketaksamaan serupa untuk fungsi logaritma.",
        "Pembahasan tidak membahas ketaksamaan yang berganti tanda; ketaksamaan pada satu selang dipakai.",
        "Subbab ini melanjutkan Subbab C dan akibat kemonotonan Bab 10.",
        "Memeriksa tanda turunan tanpa memeriksa nilai selisih di satu titik sehingga konstantanya tidak tertentu.",
        S4,
    ),
    s(
        "Pemeriksaan bukti turunan",
        "Pembaca mampu memeriksa bukti turunan dan teorema nilai rata-rata secara sistematis.",
        ["Definisi dipakai", "Syarat teorema", "Pemeriksaan hasil"],
        "Pemeriksaan bukti turunan mencakup penggunaan definisi yang tepat, pemeriksaan syarat teorema, dan pemeriksaan hasil "
        "terhadap nilai yang sudah diketahui. Ketiganya menangkap kekeliruan yang sering muncul.",
        "Periksa definisi yang dipakai, periksa syarat teoremanya, lalu bandingkan hasilnya dengan nilai yang diketahui.",
        "Contoh: memakai teorema nilai rata-rata pada fungsi yang tidak kontinu di satu titik tidak sah. Latihan: periksa bukti "
        "Latihan Subbab C dengan daftar ini.",
        "Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat; pemeriksaan tangan dilatih.",
        "Subbab ini menutup Bab 19 dan menyambung ke latihan deret Bab 20.",
        "Menerima bukti yang memakai teorema tanpa memeriksa seluruh syaratnya.",
        S1,
    ),
)
