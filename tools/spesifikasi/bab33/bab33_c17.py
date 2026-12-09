# -*- coding: utf-8 -*-
"""bab33_c17.py — Bab 17 Buku 33: Latihan Terpadu Turunan dan Interpolasi."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 soal selisih terhingga dan interpolasi."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 dan §9.2 latihan turunan hampiran."
S3 = "MIT OpenCourseWare 18.01SC, *Problem Set: Numerical Methods*, soal taksiran turunan dari tabel."
S4 = "Paul's Online Math Notes, *Calculus I — Derivatives*, latihan selisih maju, mundur, dan tengah."

BAB = bab(
    "Latihan Terpadu Turunan dan Interpolasi",
    "Bab ini melatih taksiran turunan dan interpolasi dalam rangkaian soal berjenjang, termasuk soal yang menuntut pemilihan "
    "bentuk selisih dan pemilihan derajat polinomial.",
    "Semua soal dikerjakan dari tabel nilai atau rumus sederhana. Galat ditaksir dengan perbandingan terhadap nilai eksak "
    "atau dengan taksiran orde yang telah dipelajari.",
    s(
        "Menaksir turunan dari tabel nilai",
        "Pembaca mampu memilih bentuk selisih yang sesuai dengan posisi titik pada tabel.",
        ["Titik dalam dan titik ujung", "Ketersediaan dua sisi", "Perhitungan laju"],
        "Titik dalam tabel dapat memakai selisih tengah yang lebih teliti, sedangkan titik ujung hanya dapat memakai selisih "
        "satu sisi. Pemilihan itu menentukan besarnya galat.",
        "Tentukan posisi titik, pilih bentuk selisih, hitung, lalu sebutkan orde galat yang melekat pada bentuk itu.",
        "Contoh: tabel dengan jarak 0,5 memberi taksiran selisih tengah 1,0017 di titik dalam dan selisih maju 1,0517 di "
        "titik ujung untuk e^x. Latihan: hitung untuk titik lain pada tabel yang sama.",
        "Pembahasan tidak menuntut pemeriksaan kemonotonan data; data dianggap teratur.",
        "Subbab ini melanjutkan selisih terhingga Bab 9 dan Bab 10 dalam bentuk latihan.",
        "Memakai selisih tengah pada titik ujung sehingga memerlukan nilai di luar tabel.",
        S3,
    ),
    s(
        "Membandingkan taksiran turunan dengan nilai eksak",
        "Pembaca mampu menilai mutu taksiran turunan dengan membandingkannya pada nilai eksak.",
        ["Nilai eksak pembanding", "Galat mutlak", "Kesesuaian dengan taksiran orde"],
        "Mutu taksiran dinilai dari galat mutlaknya dan dari kesesuaiannya dengan taksiran orde yang diharapkan. Bila galat "
        "jauh lebih besar dari taksiran orde, ada kesalahan perhitungan.",
        "Hitung taksiran, hitung galatnya, bandingkan dengan taksiran orde, lalu simpulkan mutunya.",
        "Contoh: pada e^x di 0 dengan h = 0,1 selisih tengah memberi galat 0,00167, sesuai dengan taksiran h²/6 = 0,00167. "
        "Latihan: periksa kesesuaian itu untuk h = 0,05.",
        "Pembahasan tidak membahas uji signifikansi; kesesuaian orde dipakai sebagai pemeriksaan.",
        "Subbab ini melanjutkan Subbab A dan menjadi pemeriksaan mandiri.",
        "Menganggap galat kecil selalu berarti rumus yang dipakai sudah benar.",
        S4,
    ),
    s(
        "Soal interpolasi dengan dua titik",
        "Pembaca mampu menyelesaikan soal interpolasi linear dan menaksir galatnya.",
        ["Dua titik pengapit", "Persamaan garis", "Batas galat kasar"],
        "Interpolasi linear dipakai bila data hanya dua titik atau bila perubahan fungsi hampir seragam. Galatnya ditaksir "
        "dari selisih terhadap nilai sebenarnya bila tersedia.",
        "Pilih dua titik pengapit, susun garisnya, hitung nilai, lalu taksir galatnya.",
        "Contoh: dari tabel sin 30 dan 45 derajat, sin 40 derajat ditaksir 0,6381 sedangkan nilai sebenarnya 0,6428. Latihan: "
        "taksir sin 35 derajat.",
        "Pembahasan tidak membahas pemilihan titik secara optimum; titik pengapit terdekat dipakai.",
        "Subbab ini melanjutkan interpolasi Bab 11 dalam bentuk latihan.",
        "Memakai dua titik yang keduanya di satu sisi nilai yang dicari.",
        S1,
    ),
    s(
        "Soal interpolasi dengan tiga titik",
        "Pembaca mampu mencocokkan parabola pada tiga titik dan menghitung taksiran yang lebih teliti.",
        ["Tiga titik", "Penyelesaian koefisien", "Perbandingan hasil"],
        "Interpolasi kuadratik menuntut penyelesaian tiga koefisien dari tiga titik. Hasilnya dibandingkan dengan interpolasi "
        "linear pada titik yang sama untuk menunjukkan perbaikan.",
        "Susun tiga persamaan, selesaikan koefisiennya, hitung nilai, lalu bandingkan dengan hasil interpolasi linear.",
        "Contoh: tiga titik (0; 1), (1; 2), dan (2; 5) memberi parabola x² + 1, sehingga nilai di 1,5 tepat 3,25. Latihan: "
        "cocokkan parabola pada tiga titik lain dan bandingkan.",
        "Pembahasan tidak membahas interpolasi kubik; tiga titik dianggap cukup untuk latihan.",
        "Subbab ini melanjutkan Subbab C dan menunjukkan perbaikan ketelitian.",
        "Menyelesaikan koefisien tanpa memeriksa apakah parabola yang diperoleh benar-benar melalui ketiga titik.",
        S2,
    ),
    s(
        "Soal gabungan: turunan dari hasil interpolasi",
        "Pembaca mampu menaksir turunan dengan lebih dahulu menyusun polinomial interpolasi.",
        ["Polinomial pencocok", "Turunan polinomial", "Tafsiran hasil"],
        "Turunan dapat ditaksir dengan menyusun polinomial interpolasi lebih dahulu, lalu menurunkan polinomial itu. Cara ini "
        "berguna ketika data tersedia pada beberapa titik berjarak sama.",
        "Cocokkan polinomial, turunkan, hitung di titik yang diminta, lalu bandingkan dengan taksiran selisih.",
        "Contoh: parabola melalui (0; 1), (1; 2), (2; 5) memiliki turunan 2x, sehingga di 1,5 turunannya 3. Latihan: "
        "bandingkan dengan selisih tengah dari data yang sama.",
        "Pembahasan tidak membahas galat turunan hasil interpolasi secara formal; perbandingan hasil dipakai.",
        "Subbab ini menggabungkan Bab 9 dan Bab 11 dalam satu soal.",
        "Menurunkan polinomial yang tidak melalui titik data karena koefisiennya salah.",
        S3,
    ),
    s(
        "Soal mandiri: memilih bentuk taksiran",
        "Pembaca mampu memilih bentuk taksiran turunan atau interpolasi untuk soal baru.",
        ["Pembacaan data", "Pemilihan bentuk", "Penyajian bersama galat"],
        "Soal mandiri menuntut pemilihan bentuk berdasarkan data yang tersedia dan ketelitian yang diminta. Penyajiannya "
        "selalu menyertakan taksiran galat.",
        "Baca data, tentukan bentuk taksiran, hitung, lalu sajikan hasil bersama taksiran galatnya.",
        "Contoh: data berjarak sama pada lima titik menuntut selisih tengah di tiga titik dalam dan selisih satu sisi di dua "
        "titik ujung. Latihan: susun tabel taksiran untuk seluruh titik.",
        "Pembahasan tidak menyediakan kunci tunggal; ketepatan alasan yang dinilai.",
        "Subbab ini menutup Bab 17 dan menyambung ke kesalahan umum Bab 18.",
        "Memakai satu bentuk taksiran untuk semua titik tanpa memeriksa posisinya.",
        S4,
    ),
)
