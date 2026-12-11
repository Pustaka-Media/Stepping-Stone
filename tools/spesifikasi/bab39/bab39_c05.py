# -*- coding: utf-8 -*-
"""bab39_c05.py — Bab 5 Buku 39: Kekontinuan, Selang Bersarang, dan Teorema-Teorema Dasar."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §5.3 teorema nilai antara dan nilai ekstrem."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §4.5 teorema nilai antara."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Continuous Functions on Intervals*, teorema nilai ekstrem."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 teorema kekontinuan."

BAB = bab(
    "Kekontinuan, Selang Bersarang, dan Teorema-Teorema Dasar",
    "Bab ini menurunkan jaminan selang bersarang menjadi teorema dasar kekontinuan, yaitu teorema nilai antara, teorema nilai "
    "ekstrem, dan kekontinuan seragam pada selang tertutup.",
    "Pembahasan dibatasi pada tiga teorema itu beserta statusnya, yaitu mana yang dibuktikan dan mana yang diterima dari bab "
    "sebelumnya. Perluasan ke fungsi bernilai vektor tidak dibahas.",
    s(
        "Definisi kekontinuan pada selang",
        "Pembaca mampu menyatakan definisi kekontinuan pada selang tertutup.",
        ["Kontinu di tiap titik", "Titik ujung", "Prasyarat titik limit"],
        "Fungsi disebut kontinu pada selang tertutup bila ia kontinu di setiap titik dalamnya dan memenuhi syarat sepihak di "
        "kedua titik ujungnya.",
        "Periksa kekontinuan di titik dalam, lalu periksa syarat sepihak di titik ujungnya.",
        "Contoh: fungsi akar kontinu pada selang tertutup dari nol sampai satu karena syarat sepihaknya terpenuhi di nol. Latihan: "
        "periksa kekontinuan fungsi satu per x pada selang tertutup yang memuat nol.",
        "Pembahasan tidak membahas kekontinuan pada himpunan yang bukan selang; selang tertutup dipakai.",
        "Subbab ini melanjutkan definisi limit Bab 3 dan menjadi prasyarat teorema.",
        "Memeriksa kekontinuan di titik dalam saja sehingga syarat di titik ujungnya terlewat.",
        S1,
    ),
    s(
        "Teorema nilai antara",
        "Pembaca mampu membuktikan teorema nilai antara dengan selang bersarang.",
        ["Dua nilai berbeda", "Nilai di antaranya", "Bagi dua selang"],
        "Teorema nilai antara menyatakan bahwa fungsi kontinu pada selang tertutup mengambil setiap nilai di antara nilai di kedua "
        "ujungnya. Pembuktiannya memakai pembagian selang berulang sehingga diperoleh selang bersarang.",
        "Ambil nilai sasaran, bagi dua selangnya berulang, pilih bagian yang memuat perubahan tanda, lalu gunakan titik "
        "persekutuannya.",
        "Contoh: fungsi pangkat tiga dikurangi fungsi dikurangi satu bernilai negatif di satu dan positif di dua sehingga akarnya "
        "terletak di antaranya. Latihan: tunjukkan akar fungsi pangkat tiga dikurangi dua berada di antara satu dan dua.",
        "Pembahasan tidak membahas kekontinuan yang gagal di satu titik; fungsi kontinu pada seluruh selang dipakai.",
        "Subbab ini melanjutkan Subbab A dan jaminan selang bersarang Bab 4.",
        "Menggunakan teorema nilai antara pada fungsi yang tidak kontinu sehingga kesimpulannya tidak sah.",
        S2,
    ),
    s(
        "Teorema nilai ekstrem",
        "Pembaca mampu membuktikan teorema nilai ekstrem beserta syaratnya.",
        ["Terbatas", "Mencapai maksimum", "Mencapai minimum"],
        "Teorema nilai ekstrem menyatakan bahwa fungsi kontinu pada selang tertutup terbatas dan mencapai nilai terbesar serta "
        "terkecilnya di dalam selang itu. Kedua syarat, yaitu kontinu dan selang tertutup terbatas, diperlukan.",
        "Tunjukkan keterbatasannya, tunjukkan pencapaian nilai terbesarnya, lalu lakukan hal yang sama untuk nilai terkecil.",
        "Contoh: fungsi satu per x tidak mencapai maksimum pada selang terbuka nol sampai satu sehingga syarat selang tertutup "
        "diperlukan. Latihan: tentukan nilai terbesar fungsi kuadrat pada selang tertutup dari nol sampai dua.",
        "Pembahasan tidak membahas fungsi yang tidak terbatas; fungsi kontinu pada selang tertutup dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi teorema kedua.",
        "Menyimpulkan adanya nilai terbesar dari gambar grafik tanpa memeriksa syarat selang tertutupnya.",
        S3,
    ),
    s(
        "Kekontinuan seragam pada selang tertutup",
        "Pembaca mampu menjelaskan kekontinuan seragam dan teorema Heine-Cantor.",
        ["Satu delta untuk semua titik", "Selang tertutup", "Perbandingan dengan kekontinuan biasa"],
        "Kekontinuan seragam menuntut satu delta yang berlaku untuk semua titik pada selang, tidak bergantung pada titiknya. Pada "
        "selang tertutup terbatas, setiap fungsi kontinu otomatis kontinu seragam.",
        "Bandingkan kedua definisinya, periksa ketergantungan delta pada titik, lalu gunakan teorema pada selang tertutup.",
        "Contoh: fungsi satu per x kontinu tetapi tidak kontinu seragam pada selang terbuka nol sampai satu. Latihan: periksa "
        "kekontinuan seragam fungsi kuadrat pada selang tertutup dari nol sampai dua.",
        "Pembahasan tidak membahas modulus kekontinuan; definisi dan teoremanya dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi teorema ketiga.",
        "Menganggap kekontinuan biasa sudah cukup untuk menjamin kekontinuan seragam pada selang terbuka.",
        S4,
    ),
    s(
        "Status dan ketergantungan teorema",
        "Pembaca mampu menyatakan status tiap teorema beserta ketergantungannya.",
        ["Yang dibuktikan", "Yang diterima", "Urutan ketergantungan"],
        "Teorema nilai antara dan teorema nilai ekstrem dibuktikan pada bab ini dengan memakai kelengkapan dan selang bersarang. "
        "Kelengkapan sendiri diterima dari Bab 1 sebagai aksioma hasil konstruksi.",
        "Daftar teoremanya, tandai statusnya, lalu susun urutan ketergantungannya.",
        "Contoh: teorema nilai antara bergantung pada kelengkapan dan jaminan selang bersarang. Latihan: susun urutan "
        "ketergantungan untuk teorema nilai ekstrem.",
        "Pembahasan tidak membahas seluruh rantai bukti secara rinci; status dan urutannya yang dicatat.",
        "Subbab ini menutup Bab 5 dan menyambung ke aturan mengerut Bab 6.",
        "Menyebut teorema sebagai aksioma sehingga urutan ketergantungannya kabur.",
        S2,
    ),
)
