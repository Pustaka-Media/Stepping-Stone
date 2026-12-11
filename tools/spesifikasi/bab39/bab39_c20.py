# -*- coding: utf-8 -*-
"""bab39_c20.py — Bab 20 Buku 39: Latihan Pembuktian: Deret dan Integrabilitas."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan deret dan integral."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), latihan §2.7 dan §7.2."
S3 = "MIT OpenCourseWare 18.100A, *Problem Sets*, latihan kriteria keterintegralkan."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), latihan deret dan integral."

BAB = bab(
    "Latihan Pembuktian: Deret dan Integrabilitas",
    "Bab ini melatih pembuktian kekonvergenan deret dan keterintegralkan fungsi dengan kriteria yang sudah dibuktikan pada bab "
    "sebelumnya.",
    "Pembahasan dibatasi pada deret bilangan real dan fungsi terbatas pada selang tertutup. Integral tak wajar tidak dibahas.",
    s(
        "Bukti kekonvergenan dengan perbandingan",
        "Pembaca mampu membuktikan kekonvergenan deret dengan perbandingan.",
        ["Deret pembanding", "Ketaksamaan suku", "Kesimpulan"],
        "Pembuktian kekonvergenan dengan perbandingan menuntut deret pembanding yang kekonvergenannya sudah diketahui, lalu "
        "ketaksamaan suku yang menunjukkan suku deret lebih kecil daripada suku pembandingnya.",
        "Pilih deret pembanding, tunjukkan ketaksamaannya, lalu simpulkan kekonvergenan deretnya.",
        "Contoh: deret satu per n kuadrat dikurangi n berhingga jumlahnya dan dapat dibandingkan dengan deret satu per n kuadrat "
        "yang berjumlah sekitar 1,6449. Latihan: buktikan kekonvergenan deret satu per n pangkat tiga ditambah satu.",
        "Pembahasan tidak membahas deret dengan suku berganti tanda; deret positif dipakai.",
        "Subbab ini melanjutkan deret Bab 12 dan menjadi pola pertama.",
        "Membandingkan dengan deret yang lebih kecil sehingga kesimpulannya terbalik.",
        S1,
    ),
    s(
        "Bukti divergen deret harmonik",
        "Pembaca mampu membuktikan bahwa deret harmonik divergen.",
        ["Pengelompokan suku", "Batas bawah", "Pertumbuhan"],
        "Divergensi deret harmonik dibuktikan dengan mengelompokkan sukunya menjadi blok dengan jumlah tetap di atas setengah. "
        "Karena jumlahnya tumbuh tanpa batas, deretnya divergen.",
        "Kelompokkan sukunya, tunjukkan tiap blok berjumlah paling sedikit setengah, lalu simpulkan divergensinya.",
        "Contoh: jumlah sepuluh suku pertama deret harmonik sekitar 2,9290 dan terus tumbuh perlahan. Latihan: buktikan bahwa jumlah "
        "seratus suku pertama melebihi lima.",
        "Pembahasan tidak membahas laju pertumbuhan secara rinci; divergensinya yang dibuktikan.",
        "Subbab ini melanjutkan Subbab A dan syarat perlu Bab 12.",
        "Menyimpulkan divergensi dari suku yang tidak menuju nol, padahal suku harmonik menuju nol.",
        S2,
    ),
    s(
        "Bukti kekonvergenan mutlak",
        "Pembaca mampu membuktikan bahwa deret konvergen mutlak.",
        ["Nilai mutlak suku", "Perbandingan", "Kebergantian"],
        "Kekonvergenan mutlak dibuktikan dengan menunjukkan deret nilai mutlaknya konvergen. Setelah itu kebergantian suku "
        "dibolehkan tanpa mengubah nilai jumlahnya.",
        "Susun deret nilai mutlaknya, buktikan kekonvergenannya, lalu simpulkan kebergantian sukunya.",
        "Contoh: deret berganti tanda satu per n kuadrat konvergen mutlak sehingga pengaturan ulang sukunya tidak mengubah nilainya. "
        "Latihan: buktikan kekonvergenan mutlak deret satu per n faktorial.",
        "Pembahasan tidak membahas teorema pengaturan ulang secara rinci; kebergantian dipakai sebagai akibat.",
        "Subbab ini melanjutkan Subbab A dan kekonvergenan mutlak Bab 12.",
        "Menyimpulkan kekonvergenan mutlak dari konvergensi deret berganti tandanya.",
        S3,
    ),
    s(
        "Bukti keterintegralkan dengan kriteria",
        "Pembaca mampu membuktikan keterintegralkan fungsi dengan kriteria epsilon.",
        ["Partisi yang dipilih", "Selisih jumlah", "Kesimpulan"],
        "Keterintegralkan dibuktikan dengan memilih partisi yang membuat selisih jumlah atas dan bawahnya kurang dari epsilon. "
        "Pemilihan partisi biasanya memanfaatkan keteraturan fungsi seperti kemonotonan.",
        "Ambil epsilon, pilih partisi yang sesuai, hitung selisih jumlahnya, lalu simpulkan keterintegralkannya.",
        "Contoh: fungsi monoton pada selang tertutup memenuhi kriteria dengan partisi terbagi rata yang cukup halus. Latihan: "
        "buktikan keterintegralkan fungsi tangga sederhana.",
        "Pembahasan tidak membahas fungsi dengan titik ketidakkontinuan tak hingga; kelas sederhana dipakai.",
        "Subbab ini melanjutkan kriteria Bab 14 dan menjadi pola kedua.",
        "Memilih partisi untuk satu epsilon lalu menyimpulkan berlaku untuk semua epsilon.",
        S4,
    ),
    s(
        "Hubungan deret dan integral",
        "Pembaca mampu menghubungkan deret dengan integral untuk menaksir jumlah.",
        ["Perbandingan integral", "Taksiran sisa", "Pemeriksaan"],
        "Jumlah deret dengan suku menurun dapat ditaksir dengan integral fungsi yang bersesuaian. Taksiran itu memberi batas atas "
        "dan bawah bagi sisa deretnya.",
        "Susun integral pembandingnya, taksir sisanya, lalu periksa batas atas dan bawahnya.",
        "Contoh: sisa deret satu per n kuadrat setelah sepuluh suku terletak di antara integral berikutnya. Latihan: taksir sisa "
        "deret satu per n pangkat tiga.",
        "Pembahasan tidak membahas uji integral secara formal; taksiran sisa dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta integral Bab 14.",
        "Memakai integral fungsi yang tidak menurun sehingga taksirannya tidak sah.",
        S1,
    ),
    s(
        "Pemeriksaan bukti deret dan integral",
        "Pembaca mampu memeriksa bukti deret dan integral secara sistematis.",
        ["Rujukan teorema", "Syarat terpenuhi", "Kesimpulan sesuai"],
        "Pemeriksaan bukti mencakup rujukan teorema yang tepat, pemenuhan seluruh syaratnya, dan kesesuaian kesimpulan dengan yang "
        "hendak dibuktikan. Ketiganya menangkap kekeliruan yang sering muncul.",
        "Periksa rujukannya, periksa syaratnya, lalu bandingkan kesimpulannya dengan klaimnya.",
        "Contoh: memakai uji perbandingan pada deret dengan suku negatif tidak sah tanpa memeriksa tandanya. Latihan: periksa bukti "
        "Latihan Subbab A dengan daftar ini.",
        "Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat; pemeriksaan tangan dilatih.",
        "Subbab ini menutup Bab 20 dan menyambung ke tinjauan rantai Bab 21.",
        "Menerima bukti yang menyimpulkan lebih banyak daripada yang dijamin teoremanya.",
        S2,
    ),
)
