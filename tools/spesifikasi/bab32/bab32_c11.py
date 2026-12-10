# -*- coding: utf-8 -*-
"""bab32_c11.py — Bab 11 Buku 32: Menghitung Limit dan Pendekatan Nilai melalui Deret Taylor."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 pemakaian deret untuk limit."
S2 = "Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh limit dengan ekspansi deret."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 limit lewat ekspansi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh limit (e^x − 1)/x dan sejenisnya."

BAB = bab(
    "Menghitung Limit dan Pendekatan Nilai melalui Deret Taylor",
    "Bab ini memakai deret Taylor untuk menghitung limit bentuk tak tentu dan menaksir nilai, terutama ketika aturan "
    "L'Hôpital menuntut turunan berulang.",
    "Deret dipakai sampai orde yang menyingkap bentuk tak tentunya. Memotong terlalu awal menyisakan bentuk tak tentu, "
    "sedangkan memotong terlalu jauh menambah pekerjaan tanpa manfaat.",
    s(
        "Prinsip memilih orde pada limit",
        "Pembaca mampu memilih orde ekspansi yang menyingkap bentuk tak tentu pada limit.",
        ["Orde terkecil yang muncul", "Penghapusan bentuk tak tentu", "Pemeriksaan sisa"],
        "Ekspansi dipakai sampai orde pertama yang tidak saling menghapus pada pembilang dan penyebut. Orde itu adalah "
        "orde terendah yang masih tersisa setelah penyederhanaan.",
        "Ekspansikan setiap bagian sampai dua suku pertama yang tidak nol, sederhanakan, lalu hitung limitnya.",
        "Contoh: (e^x − 1 − x)/x² memberi (x²/2 + ...)/x² sehingga limitnya 1/2. Latihan: hitung "
        "(sin x − x)/x³.",
        "Pembahasan tidak memakai notasi sisa besar; cukup dituliskan bahwa suku berikutnya menuju nol setelah dibagi "
        "pangkat yang sesuai.",
        "Subbab ini melanjutkan deret dasar Bab 3 dan menjadi prinsip utama bab ini.",
        "Memotong ekspansi pada orde yang masih saling menghapus sehingga limitnya tidak terlihat.",
        S2,
    ),
    s(
        "Limit dengan penyebut berpangkat",
        "Pembaca mampu menghitung limit yang penyebutnya berpangkat dengan ekspansi pembilang.",
        ["Ekspansi pembilang", "Pembagian pangkat", "Hasil limit"],
        "Bila penyebutnya berpangkat n, pembilang diekspansikan sampai orde n. Suku-suku berorde lebih rendah saling "
        "menghapus, dan limitnya ditentukan koefisien suku berorde n.",
        "Ekspansikan pembilang, buang suku yang menghapus, bagi dengan penyebutnya, lalu baca limitnya dari koefisien.",
        "Contoh: (1 − cos x)/x² memberi (x²/2 − ...)/x² sehingga limitnya 1/2. Latihan: hitung (1 − cos x)/x⁴ sampai "
        "dua suku.",
        "Pembahasan tidak menuntut penulisan sisa; cukup ditandai suku yang dibuang.",
        "Subbab ini melanjutkan Subbab A dan menjadi bentuk latihan paling umum.",
        "Membagi dengan penyebut sebelum membuang suku yang menghapus.",
        S1,
    ),
    s(
        "Limit dengan selisih dua ekspansi",
        "Pembaca mampu menangani limit yang memuat selisih dua fungsi yang keduanya diekspansikan.",
        ["Ekspansi kedua fungsi", "Pengurangan suku sejenis", "Orde tersisa"],
        "Pada limit berbentuk selisih, kedua fungsi diekspansikan pada orde yang sama lalu dikurangkan. Suku yang sama "
        "hilang sehingga orde pertama yang tersisa menentukan hasilnya.",
        "Ekspansikan keduanya, kurangkan, tentukan orde yang tersisa, lalu hitung limitnya.",
        "Contoh: (e^x − e^{−x} − 2x)/x³ memberi (2x³/6 + ...)/x³ sehingga limitnya 1/3. Latihan: hitung "
        "(sin x − x + x³/6)/x⁵.",
        "Pembahasan tidak menuntut ekspansi lebih dari lima suku; contoh dipilih agar ordenya terlihat cepat.",
        "Subbab ini melanjutkan Subbab A dan menjadi bentuk tersulit pada bab ini.",
        "Mengurangkan dua ekspansi dengan orde berbeda sehingga selisihnya tidak seimbang.",
        S3,
    ),
    s(
        "Membandingkan dengan aturan L'Hôpital",
        "Pembaca mampu menjelaskan kapan deret lebih hemat daripada aturan L'Hôpital.",
        ["Turunan berulang", "Ekspansi sekali jalan", "Pilihan cara"],
        "Aturan L'Hôpital menuntut turunan berulang yang dapat menjadi rumit, sedangkan ekspansi deret memberi hasil "
        "dalam satu langkah. Untuk fungsi dengan deret yang sudah dikenal, ekspansi biasanya lebih hemat.",
        "Periksa apakah deret fungsinya sudah dikenal, bila ya pakai ekspansi, bila tidak pertimbangkan L'Hôpital.",
        "Contoh: (tan x − x)/x³ lebih mudah dengan ekspansi tan x = x + x³/3 + ... yang memberi limit 1/3. Latihan: "
        "hitung (arctan x − x)/x³.",
        "Pembahasan tidak melarang L'Hôpital; keduanya sah dan pemilihan didasarkan pada kehematan.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi pembanding cara.",
        "Memakai L'Hôpital berulang pada bentuk yang ekspansinya sudah tersedia.",
        S4,
    ),
    s(
        "Menaksir nilai fungsi dari hasil limit",
        "Pembaca mampu memakai ekspansi untuk menaksir nilai fungsi di sekitar titik limit.",
        ["Ekspansi di sekitar titik", "Beberapa suku", "Perbandingan dengan nilai acuan"],
        "Ekspansi di sekitar titik juga memberi taksiran nilai di titik terdekat. Ketelitiannya meningkat dengan "
        "penambahan suku, dan deret yang dipakai sama dengan deret Taylor biasa.",
        "Tentukan titiknya, ekspansikan di sekitar titik itu, jumlahkan beberapa suku, lalu bandingkan dengan nilai acuan.",
        "Contoh: sin(0,2) ≈ 0,2 − 0,008/6 = 0,198667 dengan nilai acuan 0,198669. Latihan: taksir tan(0,1) dengan tiga "
        "suku.",
        "Pembahasan tidak menyertakan batas galat; batas galat sudah dibahas pada Bab 7 dan Bab 8.",
        "Subbab ini menutup Bab 11 dan menyambung ke deret komposisi Bab 12.",
        "Memakai ekspansi yang pusatnya jauh dari titik yang ingin ditaksir.",
        S2,
    ),
)
