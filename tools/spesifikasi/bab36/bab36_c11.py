# -*- coding: utf-8 -*-
"""bab36_c11.py — Bab 11 Buku 36: Osilasi Terdorong dan Resonansi."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, getaran terdorong dan resonansi."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 getaran terdorong."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.7 gaya luar berosilasi pada pegas-massa."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Forced Oscillations*, amplitudo paksa dan resonansi."

BAB = bab(
    "Osilasi Terdorong dan Resonansi",
    "Bab ini menambahkan gaya luar berosilasi pada model getaran, lalu membedakan tanggapan sesaat dan tanggapan tetap, "
    "termasuk keadaan resonansi.",
    "Pembahasan dibatasi pada gaya luar berbentuk sinus atau kosinus dengan frekuensi tetap. Gaya luar yang berubah bentuk "
    "tidak dibahas.",
    s(
        "Persamaan dengan gaya luar berosilasi",
        "Pembaca mampu menyusun persamaan getaran terdorong dengan gaya luar sinus.",
        ["Gaya luar F(t)", "Bentuk persamaan", "Amplitudo gaya"],
        "Gaya luar ditambahkan pada ruas kanan sehingga persamaannya menjadi mu'' + γu' + ku = F(t). Bila gayanya sinus, ruas "
        "kanan memuat sinus dengan amplitudo dan frekuensi tertentu.",
        "Tulis gaya luarnya, tambahkan pada ruas kanan, lalu tandai amplitudo dan frekuensinya.",
        "Contoh: u'' + 2u' + 5u = 3 cos 2t memiliki gaya luar beramplitudo 3 dan berfrekuensi 2. Latihan: susun persamaan "
        "untuk gaya 5 sin t pada model yang sama.",
        "Pembahasan tidak membahas gaya luar yang diberikan sebagai data numerik; bentuk sinus dipakai.",
        "Subbab ini melanjutkan getaran teredam Bab 10 dan menjadi model getaran ketiga.",
        "Menambahkan gaya luar pada ruas kiri sehingga tandanya berbalik.",
        S1,
    ),
    s(
        "Tanggapan sesaat dan tanggapan tetap",
        "Pembaca mampu membedakan tanggapan sesaat dari tanggapan tetap.",
        ["Solusi homogen", "Solusi khusus", "Perilaku jangka panjang"],
        "Solusi lengkap terdiri atas tanggapan sesaat dari solusi homogen dan tanggapan tetap dari solusi khusus. Pada sistem "
        "teredam, tanggapan sesaat meluruh sehingga jangka panjangnya ditentukan tanggapan tetap.",
        "Tentukan solusi homogen, tentukan solusi khusus, lalu periksa mana yang bertahan untuk waktu besar.",
        "Contoh: pada u'' + 2u' + 5u = 3 cos 2t, suku homogen meluruh sedangkan suku kosinus berfrekuensi 2 bertahan. Latihan: "
        "tentukan tanggapan tetap untuk gaya 5 sin t.",
        "Pembahasan tidak membahas sistem tanpa redaman secara terpisah pada subbab ini; redaman dianggap ada.",
        "Subbab ini melanjutkan Subbab A dan menjadi kerangka pembacaan.",
        "Menganggap tanggapan sesaat bertahan selamanya sehingga perilaku jangka panjangnya keliru.",
        S3,
    ),
    s(
        "Amplitudo tanggapan tetap",
        "Pembaca mampu menghitung amplitudo tanggapan tetap dan menjelaskan pengaruh frekuensi gaya.",
        ["Penyebut bergantung frekuensi", "Puncak amplitudo", "Frekuensi puncak"],
        "Amplitudo tanggapan tetap bergantung pada frekuensi gaya melalui penyebut yang memuat selisih kuadrat frekuensi. "
        "Amplitudo terbesar terjadi pada frekuensi yang mendekati frekuensi alami.",
        "Substitusikan tebakan sinus-kosinus, selesaikan koefisiennya, lalu hitung amplitudo gabungannya pada beberapa "
        "frekuensi.",
        "Contoh: pada model tanpa redaman dengan frekuensi alami 2, amplitudo membesar ketika frekuensi gaya mendekati 2. "
        "Latihan: bandingkan amplitudo pada frekuensi 1 dan 1,5.",
        "Pembahasan tidak menurunkan rumus amplitudo secara umum; perhitungan per kasus dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi inti pembacaan getaran terdorong.",
        "Menganggap amplitudo terbesar terjadi pada frekuensi nol.",
        S2,
    ),
    s(
        "Resonansi dan pertumbuhan amplitudo",
        "Pembaca mampu menjelaskan resonansi dan akibatnya pada sistem tanpa redaman.",
        ["Frekuensi gaya sama dengan alami", "Pengali t", "Pertumbuhan tanpa batas"],
        "Resonansi terjadi ketika frekuensi gaya sama dengan frekuensi alami. Pada sistem tanpa redaman, amplitudonya tumbuh "
        "tanpa batas karena solusi khususnya memuat faktor t.",
        "Bandingkan frekuensi gaya dengan frekuensi alami, bila sama periksa pengali t pada solusi khusus, lalu simpulkan "
        "pertumbuhan amplitudonya.",
        "Contoh: u'' + 4u = sin 2t memiliki solusi khusus yang memuat t cos 2t sehingga amplitudonya tumbuh. Latihan: tentukan "
        "frekuensi resonansi untuk u'' + 9u = F(t).",
        "Pembahasan tidak membahas peredaman sebagai pembatas amplitudo resonansi; hal itu disebut sebagai catatan.",
        "Subbab ini melanjutkan Subbab C dan menjadi gejala khas getaran terdorong.",
        "Menganggap amplitudo resonansi tetap karena hanya memeriksa satu waktu.",
        S4,
    ),
    s(
        "Pengaruh redaman pada resonansi",
        "Pembaca mampu menjelaskan bagaimana redaman membatasi amplitudo resonansi.",
        ["Pembatas amplitudo", "Pergeseran puncak", "Pemilihan redaman"],
        "Pada sistem teredam, amplitudo resonansi tidak tumbuh tanpa batas karena redaman menyerap energi. Puncaknya juga "
        "bergeser sedikit ke frekuensi yang lebih rendah.",
        "Bandingkan amplitudo pada beberapa nilai redaman, catat puncaknya, lalu simpulkan pengaruh redaman.",
        "Contoh: pada model dengan redaman, amplitudo pada frekuensi alami tetap berhingga meskipun lebih besar daripada "
        "frekuensi lain. Latihan: bandingkan puncak untuk dua nilai redaman.",
        "Pembahasan tidak membahas peredaman optimal secara rinci; perbandingan kualitatif dipakai.",
        "Subbab ini menutup Bab 11 dan menyambung ke rangkaian RLC Bab 12.",
        "Menganggap redaman menghilangkan resonansi sepenuhnya.",
        S1,
    ),
)
