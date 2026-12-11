# -*- coding: utf-8 -*-
"""bab36_c12.py — Bab 12 Buku 36: Rangkaian RLC dan Analoginya dengan Pegas-Massa."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — RLC Circuits*, rangkaian seri dan persamaan muatannya."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 rangkaian listrik."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 model rangkaian seri RLC."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: RLC Circuits*, kesetaraan rangkaian listrik dengan sistem mekanis."

BAB = bab(
    "Rangkaian RLC dan Analoginya dengan Pegas-Massa",
    "Bab ini menunjukkan bahwa rangkaian seri RLC dan sistem pegas-massa memiliki persamaan yang sama bentuknya, sehingga "
    "seluruh hasil getaran dapat dipindahkan ke rangkaian listrik.",
    "Pembahasan dibatasi pada rangkaian seri dengan komponen linear dan sumber tegangan tetap bentuknya. Rangkaian paralel "
    "dan sumber berubah bentuk tidak dibahas.",
    s(
        "Menurunkan persamaan rangkaian seri RLC",
        "Pembaca mampu menurunkan persamaan muatan pada rangkaian seri RLC.",
        ["Hukum Kirchhoff", "Tegangan induktor dan kapasitor", "Persamaan muatan"],
        "Hukum Kirchhoff pada rangkaian seri menyatakan jumlah tegangan sama dengan sumbernya. Dengan arus sebagai turunan "
        "muatan, persamaannya menjadi LQ'' + RQ' + Q/C = E(t).",
        "Tulis tegangan tiap komponen, gunakan I = Q', jumlahkan menurut Kirchhoff, lalu susun persamaannya.",
        "Contoh: L = 1, R = 2, dan C = 1/5 memberi Q'' + 2Q' + 5Q = E(t). Latihan: susun persamaan untuk L = 2, R = 4, dan "
        "C = 1/4.",
        "Pembahasan tidak membahas rangkaian berarus searah mantap; sumber bolak-balik yang dipakai.",
        "Subbab ini melanjutkan persamaan getaran teredam Bab 10 dan menjadi model rangkaian.",
        "Memakai arus sebagai peubah tanpa menghubungkannya dengan turunan muatan sehingga persamaannya salah orde.",
        S4,
    ),
    s(
        "Padanan besaran listrik dan mekanis",
        "Pembaca mampu memetakan besaran listrik ke besaran mekanis yang sepadan.",
        ["Induktansi dan massa", "Hambatan dan redaman", "Kapasitansi dan kekakuan"],
        "Induktansi sepadan dengan massa, hambatan sepadan dengan koefisien redaman, dan kebalikan kapasitansi sepadan dengan "
        "kekakuan pegas. Muatan sepadan dengan simpangan dan arus sepadan dengan kecepatan.",
        "Susun tabel padanan, cocokkan tiap koefisien, lalu pindahkan hasil getaran ke rangkaian.",
        "Contoh: L = 1 sepadan dengan m = 1, R = 2 sepadan dengan γ = 2, dan 1/C = 5 sepadan dengan k = 5. Latihan: tentukan "
        "padanan untuk C = 1/9.",
        "Pembahasan tidak membahas pemetaan energi secara rinci; padanan besaran yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi jembatan antara dua model.",
        "Memadankan kapasitansi langsung dengan kekakuan, bukan kebalikannya.",
        S1,
    ),
    s(
        "Frekuensi alami rangkaian",
        "Pembaca mampu menghitung frekuensi alami rangkaian tanpa hambatan.",
        ["Akar 1/(LC)", "Periode listrik", "Pengaruh hambatan"],
        "Tanpa hambatan, frekuensi alami rangkaian adalah akar dari 1/(LC). Hambatan tidak mengubah frekuensi alami, tetapi "
        "meredam osilasinya.",
        "Hitung 1/(LC), ambil akarnya, lalu bandingkan dengan frekuensi alami padanan mekanisnya.",
        "Contoh: L = 1 dan C = 1/4 memberi frekuensi alami 2. Latihan: hitung frekuensi alami untuk L = 4 dan C = 1/16.",
        "Pembahasan tidak membahas frekuensi resonansi rangkaian paralel; rangkaian seri dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta meniru frekuensi alami Bab 9.",
        "Menggunakan LC, bukan 1/(LC), sehingga satuannya tidak sesuai.",
        S3,
    ),
    s(
        "Tiga jenis tanggapan rangkaian",
        "Pembaca mampu mengklasifikasikan tanggapan rangkaian seperti klasifikasi peredaman.",
        ["Diskriminan", "Tanggapan berosilasi", "Tanggapan tanpa osilasi"],
        "Klasifikasi tanggapan rangkaian mengikuti klasifikasi peredaman: akar kompleks memberi tanggapan berosilasi, akar "
        "real berulang memberi tanggapan kritis, dan akar real berbeda memberi tanggapan lambat tanpa osilasi.",
        "Hitung diskriminan persamaan karakteristiknya, tentukan jenis akarnya, lalu namai tanggapannya.",
        "Contoh: Q'' + 2Q' + 5Q = 0 memberi akar −1 ± 2i sehingga tanggapannya berosilasi. Latihan: klasifikasikan "
        "Q'' + 6Q' + 9Q = 0.",
        "Pembahasan tidak membahas peredaman pada rangkaian dengan inti besi; komponen dianggap linear.",
        "Subbab ini melanjutkan Subbab A dan tiga jenis peredaman Bab 10.",
        "Menganggap hambatan besar selalu mempercepat tanggapan, padahal dapat memperlambatnya.",
        S2,
    ),
    s(
        "Tanggapan rangkaian terhadap sumber berosilasi",
        "Pembaca mampu menghitung tanggapan tetap rangkaian terhadap sumber sinus.",
        ["Tebakan sinus-kosinus", "Amplitudo bergantung frekuensi", "Resonansi listrik"],
        "Sumber tegangan sinus menghasilkan tanggapan tetap berbentuk sinus-kosinus dengan frekuensi yang sama. Amplitudonya "
        "membesar ketika frekuensi sumber mendekati frekuensi alami.",
        "Tebak tanggapan sinus-kosinus, selesaikan koefisiennya, lalu hitung amplitudo gabungannya.",
        "Contoh: Q'' + 2Q' + 5Q = 3 cos 2t memiliki tanggapan tetap berfrekuensi 2 yang lebih besar daripada tanggapan pada "
        "frekuensi 1. Latihan: bandingkan amplitudo untuk sumber cos t.",
        "Pembahasan tidak membahas impedansi kompleks; metode koefisien tak tentu yang dipakai.",
        "Subbab ini melanjutkan Subbab C dan tanggapan tetap Bab 11.",
        "Menganggap frekuensi tanggapan berbeda dari frekuensi sumbernya.",
        S1,
    ),
    s(
        "Memindahkan hasil antara dua model",
        "Pembaca mampu memindahkan hasil perhitungan dari satu model ke model lainnya.",
        ["Peta besaran", "Peta hasil", "Pemeriksaan satuan"],
        "Karena persamaannya sama bentuknya, setiap hasil pada model mekanis dapat dipindahkan ke rangkaian melalui peta "
        "besaran. Pemeriksaan satuan memastikan pemetaan dilakukan dengan benar.",
        "Petakan besaran, pindahkan hasilnya, lalu periksa satuannya dan bandingkan dengan perhitungan langsung.",
        "Contoh: peredaman kritis pada m = 1 dan k = 4 terjadi pada γ = 4, sehingga padanannya R = 4 untuk L = 1 dan C = 1/4. "
        "Latihan: pindahkan hasil frekuensi alami 3 ke nilai L dan C.",
        "Pembahasan tidak membahas rangkaian nyata dengan resistansi dalam sumber; model ideal dipakai.",
        "Subbab ini menutup Bab 12 dan menyambung ke kestabilan Bab 13.",
        "Memindahkan hasil tanpa memeriksa satuan sehingga nilai yang diperoleh tidak bermakna.",
        S3,
    ),
)
