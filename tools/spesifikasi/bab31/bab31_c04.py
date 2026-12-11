# -*- coding: utf-8 -*-
"""bab31_c04.py — Bab 4 Buku 31: Sifat Dasar dan Operasi Penjumlahan Deret Pangkat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 operasi deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series and Functions*, penjumlahan dan penggeseran indeks."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 operasi aljabar deret pangkat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh penjumlahan dua deret pangkat."

BAB = bab(
    "Sifat Dasar dan Operasi Penjumlahan Deret Pangkat",
    "Bab ini membahas penjumlahan, pengurangan, dan perkalian konstanta pada deret pangkat, termasuk syarat agar "
    "hasilnya sahih.",
    "Semua operasi berlaku di dalam irisan daerah kekonvergenan kedua deret. Radius hasil operasi tidak pernah lebih "
    "besar daripada radius terkecil di antara keduanya.",
    s(
        "Penjumlahan dua deret pangkat",
        "Pembaca mampu menjumlahkan dua deret pangkat setelah menyamakan indeksnya.",
        ["Penyamaan indeks", "Penjumlahan koefisien", "Irisan daerah"],
        "Dua deret pangkat dapat dijumlahkan suku demi suku setelah indeks dan pangkatnya sama. Daerah kekonvergenan "
        "hasilnya paling sedikit adalah irisan daerah kedua deret asalnya.",
        "Samakan indeks, jumlahkan koefisien suku berpangkat sama, tulis hasilnya, lalu tentukan irisan daerahnya.",
        "Contoh: ∑ x^k + ∑ x^k/2^k = ∑ (1 + 1/2^k) x^k dengan daerah |x| < 1. Latihan: jumlahkan ∑ x^k dan "
        "∑ x^k/3^k.",
        "Pembahasan tidak membahas penjumlahkan deret dengan pusat berbeda; pusatnya disamakan lebih dahulu.",
        "Subbab ini melanjutkan interval konvergensi Bab 3 dan menjadi dasar Subbab B sampai F.",
        "Menjumlahkan koefisien dari suku yang pangkatnya tidak sama.",
        S2,
    ),
    s(
        "Penggeseran indeks sebelum penjumlahan",
        "Pembaca mampu menggeser indeks agar dua deret pangkat dapat dijumlahkan.",
        ["Pergeseran satu langkah", "Penyesuaian pangkat dan koefisien", "Pemeriksaan suku pertama"],
        "Deret yang indeks awalnya berbeda tidak dapat langsung dijumlahkan. Salah satunya digeser sehingga pangkat dan "
        "koefisiennya sejajar.",
        "Pilih deret yang digeser, sesuaikan koefisien dan pangkatnya, periksa dua suku pertama, lalu jumlahkan.",
        "Contoh: ∑ dari k=1 x^k/k digeser menjadi ∑ dari k=0 x^{k+1}/(k+1). Latihan: geser ∑ dari k=2 x^k agar sejajar "
        "dengan ∑ dari k=0 x^k.",
        "Pembahasan tidak memakai pergeseran yang mengubah pusat deret; hanya indeks yang digeser.",
        "Subbab ini melanjutkan Subbab A dan menjadi keterampilan wajib pada operasi turunan Bab 6.",
        "Menggeser indeks tanpa menyesuaikan pangkat sehingga pasangannya tidak sejajar.",
        S3,
    ),
    s(
        "Perkalian dengan konstanta dan pengurangan",
        "Pembaca mampu mengalikan deret pangkat dengan konstanta dan mengurangkannya dari deret lain.",
        ["Perkalian koefisien", "Pengurangan suku sejenis", "Daerah yang tetap"],
        "Perkalian dengan konstanta hanya mengubah koefisien, sedangkan pengurangan dilakukan pada koefisien deret yang "
        "sudah sejajar. Daerah kekonvergenannya tidak berubah karena operasi ini.",
        "Kalikan koefisien atau kurangkan koefisien sejenis, tulis hasilnya, lalu pastikan daerahnya tetap.",
        "Contoh: 3∑ x^k − ∑ x^k/2^k = ∑ (3 − 1/2^k) x^k dengan daerah |x| < 1. Latihan: hitung 2∑ x^k − ∑ x^k/4^k.",
        "Pembahasan tidak membahas pengurangan deret dengan pusat berbeda; pusat disamakan lebih dahulu.",
        "Subbab ini melanjutkan Subbab A dan B dan menjadi bekal perkalian deret Bab 5.",
        "Mengubah daerah kekonvergenan padahal operasi hanya menyangkut koefisien.",
        S1,
    ),
    s(
        "Irisan daerah kekonvergenan",
        "Pembaca mampu menentukan daerah hasil operasi dari daerah kedua deret asal.",
        ["Irisan dua selang", "Radius terkecil", "Kemungkinan penyempitan"],
        "Daerah hasil penjumlahan adalah irisan kedua daerah, dan radiusnya tidak pernah melebihi radius terkecil. "
        "Irisan ini dapat lebih sempit daripada masing-masing daerah.",
        "Tentukan daerah kedua deret, hitung irisannya, lalu tulis daerah hasil beserta alasannya.",
        "Contoh: deret dengan R = 1 dan R = 3 berjumlah pada |x| < 1. Latihan: tentukan daerah hasil untuk deret "
        "dengan R = 2 dan R = 5.",
        "Pembahasan tidak membahas kemungkinan pelebaran daerah; operasi penjumlahan tidak melebarkannya.",
        "Subbab ini melanjutkan Subbab A dan menjadi syarat keabsahan pada Subbab E.",
        "Mengambil radius terbesar sebagai radius hasil penjumlahan.",
        S4,
    ),
    s(
        "Keabsahan operasi di titik batas",
        "Pembaca mampu menjelaskan mengapa operasi di titik batas memerlukan pemeriksaan tersendiri.",
        ["Titik batas bukan jaminan", "Pemeriksaan terpisah", "Contoh berbeda hasil"],
        "Operasi yang sah di dalam radius belum tentu sah di titik batas. Di titik batas, konvergensi masing-masing "
        "deret harus diperiksa ulang sebelum operasinya dipakai.",
        "Periksa kekonvergenan tiap deret di titik batas, bila keduanya konvergen baru operasinya dipakai.",
        "Contoh: dua deret dapat konvergen di x = 1 secara terpisah tetapi hasil penjumlahannya perlu diperiksa ulang. "
        "Latihan: periksa titik batas untuk penjumlahan pada Subbab A.",
        "Pembahasan tidak memakai teorema penukaran limit; pemeriksaan langsung dianggap cukup.",
        "Subbab ini melanjutkan Subbab D dan menjadi peringatan pada Bab 13.",
        "Memakai hasil operasi di titik batas tanpa memeriksa konvergensi kedua deretnya.",
        S2,
    ),
    s(
        "Menyusun deret baru dari deret yang dikenal",
        "Pembaca mampu membentuk deret pangkat baru dari deret geometri dengan operasi dasar.",
        ["Basis deret geometri", "Operasi koefisien", "Pemeriksaan dua suku"],
        "Sebagian besar deret pangkat pada buku ini dibentuk dari deret geometri lewat operasi dasar. Cara ini lebih "
        "hemat daripada menentukan koefisien satu per satu.",
        "Mulai dari deret geometri, terapkan operasi yang diinginkan, sesuaikan indeks, lalu periksa dua suku pertamanya.",
        "Contoh: dari ∑ x^k diperoleh ∑ (x^k − x^{k+1}) = 1 yang merupakan deret teleskopik. Latihan: bentuk "
        "∑ (1 + k) x^k dari deret geometri.",
        "Pembahasan tidak memakai turunan atau integral pada subbab ini; keduanya dibahas pada Bab 6.",
        "Subbab ini menutup Bab 4 dan menyambung ke perkalian deret Bab 5.",
        "Membentuk deret baru tanpa memeriksa ulang dua suku pertamanya.",
        S3,
    ),
)
