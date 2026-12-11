# -*- coding: utf-8 -*-
"""bab37_c07.py — Bab 7 Buku 37: Kestabilan Keseimbangan: Menarik, Menolak, dan Pelana."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Equilibrium Solutions*, penamaan kestabilan titik keseimbangan."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan kestabilan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan kestabilan kualitatif."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Stability of Critical Points*, istilah stabil, tak stabil, dan pelana."

BAB = bab(
    "Kestabilan Keseimbangan: Menarik, Menolak, dan Pelana",
    "Bab ini menilai kecenderungan solusi di sekitar titik keseimbangan dan memberi nama kestabilannya sebagai dasar membaca "
    "model.",
    "Pembahasan dibatasi pada klasifikasi kualitatif. Perhitungan nilai karakteristik secara rinci menjadi urusan Bab 9 dan "
    "Bab 10.",
    s(
        "Arti kestabilan pada sistem",
        "Pembaca mampu menjelaskan arti kestabilan titik keseimbangan pada sistem.",
        ["Gangguan kecil", "Kembali atau menjauh", "Bukan soal besar gangguan"],
        "Titik keseimbangan disebut stabil bila solusi yang mulai dekat dengannya tetap dekat, dan stabil asimtotik bila solusi "
        "itu menuju titik tersebut. Kestabilan membahas gangguan kecil, bukan gangguan besar.",
        "Ambil titik awal dekat keseimbangan, ikuti trajektorinya, lalu bandingkan jaraknya terhadap titik itu.",
        "Contoh: sistem x' = −x dan y' = −y memiliki titik asal yang stabil asimtotik karena semua lintasan menuju ke sana. "
        "Latihan: tentukan sifat titik asal untuk x' = x dan y' = y.",
        "Pembahasan tidak membahas kestabilan terhadap gangguan parameter; gangguan keadaan yang dipakai.",
        "Subbab ini melanjutkan titik keseimbangan Bab 6 dan menjadi dasar istilah.",
        "Menyimpulkan kestabilan dari satu lintasan yang kebetulan menuju titik.",
        S4,
    ),
    s(
        "Keseimbangan menarik",
        "Pembaca mampu mengenali keseimbangan menarik beserta bentuk lintasannya.",
        ["Menuju titik", "Simpul atau spiral", "Daerah tarikan"],
        "Keseimbangan menarik ditandai oleh lintasan di sekitarnya yang menuju titik itu, baik lurus menuju simpul maupun "
        "berputar menuju spiral. Daerah yang lintasannya menuju titik disebut daerah tarikannya.",
        "Periksa arah lintasan di beberapa titik sekitar, tentukan bentuknya, lalu tandai daerah tarikannya.",
        "Contoh: sistem dengan lintasan berputar menuju titik asal memberi spiral menarik. Latihan: tentukan bentuk tarikan untuk "
        "x' = −2x dan y' = −y.",
        "Pembahasan tidak membahas batas daerah tarikan secara rinci; contoh sederhana dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi golongan pertama.",
        "Menyebut keseimbangan menarik padahal lintasan di satu arah justru menjauh.",
        S1,
    ),
    s(
        "Keseimbangan menolak",
        "Pembaca mampu mengenali keseimbangan menolak.",
        ["Menjauhi titik", "Arah waktu", "Kebalikan keseimbangan menarik",
        ],
        "Keseimbangan menolak ditandai oleh lintasan di sekitarnya yang menjauh bila waktu bertambah. Bila arah waktu dibalik, "
        "keseimbangan menolak berperilaku seperti keseimbangan menarik.",
        "Periksa arah lintasan di sekitar titik, bandingkan dengan arah waktu, lalu simpulkan sifatnya.",
        "Contoh: sistem x' = x dan y' = y memiliki titik asal yang menolak semua lintasan. Latihan: tentukan sifat titik asal "
        "untuk x' = 2x dan y' = 3y.",
        "Pembahasan tidak membahas keseimbangan yang menolak pada satu arah saja; kasus pelana dibahas terpisah.",
        "Subbab ini melanjutkan Subbab B dan menjadi golongan kedua.",
        "Menyimpulkan keseimbangan menolak karena lintasan tampak menjauh pada gambar yang arah waktunya tidak ditandai.",
        S3,
    ),
    s(
        "Keseimbangan pelana",
        "Pembaca mampu mengenali keseimbangan pelana dan menjelaskan perilaku campurannya.",
        ["Satu arah masuk", "Satu arah keluar", "Lintasan mendekat lalu menjauh"],
        "Pada keseimbangan pelana, ada satu arah yang lintasannya menuju titik dan satu arah lain yang menjauh. Lintasan lain "
        "mendekat dahulu lalu berbelok menjauh sehingga titik itu tidak menarik maupun menolak secara keseluruhan.",
        "Cari arah masuk dan arah keluarnya, gambar lintasan di antaranya, lalu simpulkan sifat campurannya.",
        "Contoh: sistem x' = x dan y' = −y memberi pelana dengan arah masuk pada sumbu y dan arah keluar pada sumbu x. Latihan: "
        "tentukan arah masuk dan keluar untuk x' = 2x dan y' = −3y.",
        "Pembahasan tidak membahas pelana pada sistem nonlinear yang lebih rumit; contoh linear dipakai.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi golongan ketiga.",
        "Menamai pelana sebagai keseimbangan menolak karena sebagian lintasan menjauh.",
        S2,
    ),
    s(
        "Membaca kestabilan pada model terapan",
        "Pembaca mampu menafsirkan kestabilan bagi keberlangsungan model terapan.",
        ["Keseimbangan bertahan", "Keseimbangan rapuh", "Keputusan tafsiran"],
        "Keseimbangan yang menarik menandakan keadaan yang bertahan terhadap gangguan kecil, sedangkan keseimbangan pelana "
        "menandakan keadaan rapuh. Tafsiran itu dipakai untuk menilai keberlangsungan model, bukan untuk meramalkan nilai "
        "persisnya.",
        "Tentukan sifat keseimbangannya, hubungkan dengan keberlangsungan keadaan, lalu susun tafsirannya beserta batasnya.",
        "Contoh: keseimbangan hidup bersama yang menarik menandakan kedua populasi dapat bertahan. Latihan: tafsirkan "
        "keseimbangan pelana pada model dua populasi.",
        "Pembahasan tidak membahas keputusan pengelolaan; tafsiran pada batas model yang dipakai.",
        "Subbab ini menutup Bab 7 dan menyambung ke besaran konservasi Bab 8.",
        "Menyimpulkan keadaan akan bertahan hanya karena titik keseimbangannya ada, tanpa memeriksa sifatnya.",
        S1,
    ),
)
