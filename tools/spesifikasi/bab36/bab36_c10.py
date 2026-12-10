# -*- coding: utf-8 -*-
"""bab36_c10.py — Bab 10 Buku 36: Getaran Teredam: Akar Kompleks Berpenyusut."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, tiga jenis peredaman."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 getaran teredam."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 model redaman pada pegas-massa."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Damped Vibrations*, peredaman kurang, kritis, dan lebih."

BAB = bab(
    "Getaran Teredam: Akar Kompleks Berpenyusut",
    "Bab ini menambahkan gaya redaman sebanding kecepatan pada model pegas-massa, lalu membedakan tiga jenis perilaku "
    "berdasarkan akar persamaan karakteristiknya.",
    "Pembahasan dibatasi pada redaman linear sebanding kecepatan. Redaman tak linear dan gaya luar tidak dibahas pada bab ini.",
    s(
        "Persamaan dengan gaya redaman",
        "Pembaca mampu menyusun persamaan getaran teredam dari gaya-gaya yang bekerja.",
        ["Gaya redaman sebanding kecepatan", "Tanda negatif", "Persamaan mu″ + γu′ + ku = 0"],
        "Gaya redaman bekerja melawan arah gerak sehingga ditulis −γu'. Persamaan geraknya menjadi mu'' + γu' + ku = 0 dengan "
        "ketiga koefisiennya positif.",
        "Tulis gaya redaman, gabungkan dengan gaya pegas, lalu susun persamaannya beserta tanda yang benar.",
        "Contoh: m = 1, γ = 2, dan k = 5 memberi u'' + 2u' + 5u = 0. Latihan: susun persamaan untuk γ = 4 dan k = 4.",
        "Pembahasan tidak membahas redaman yang bergantung kecepatan kuadrat; redaman linear dipakai.",
        "Subbab ini melanjutkan getaran bebas Bab 9 dan menjadi model getaran kedua.",
        "Menuliskan gaya redaman bertanda positif sehingga energinya bertambah, bukan berkurang.",
        S4,
    ),
    s(
        "Peredaman kurang dan osilasi mengecil",
        "Pembaca mampu mengenali peredaman kurang dan menyusun solusinya.",
        ["Akar kompleks", "Selubung mengecil", "Frekuensi sedikit berubah"],
        "Peredaman kurang terjadi ketika akar karakteristik masih kompleks. Solusinya berosilasi dengan amplitudo yang mengecil "
        "menurut selubung eksponensial.",
        "Hitung diskriminan, bila negatif akarnya kompleks, lalu susun solusi dengan selubung eksponensialnya.",
        "Contoh: u'' + 2u' + 5u = 0 memberi akar −1 ± 2i sehingga solusinya berosilasi dengan selubung e^{−t}. Latihan: "
        "selesaikan u'' + 2u' + 2u = 0.",
        "Pembahasan tidak membahas pergeseran frekuensi secara rinci; frekuensi tetap dibaca dari bagian imajiner.",
        "Subbab ini melanjutkan Subbab A dan akar kompleks Bab 3.",
        "Menganggap amplitudo tetap karena hanya melihat dua puncak berdekatan.",
        S1,
    ),
    s(
        "Peredaman kritis",
        "Pembaca mampu mengenali peredaman kritis dan menyusun solusinya.",
        ["Akar real berulang", "Tanpa osilasi", "Kembali tercepat"],
        "Peredaman kritis terjadi ketika akar karakteristik real dan berulang. Solusinya tidak berosilasi dan kembali ke "
        "kesetimbangan secepat mungkin tanpa melewatinya.",
        "Hitung diskriminan, bila nol akarnya berulang, lalu susun solusi dengan faktor t.",
        "Contoh: u'' + 4u' + 4u = 0 memberi akar −2 berulang sehingga u = (c₁ + c₂t)e^{−2t}. Latihan: selesaikan "
        "u'' + 6u' + 9u = 0.",
        "Pembahasan tidak membahas peredaman kritis pada sistem tak linear; model linear dipakai.",
        "Subbab ini melanjutkan Subbab A dan akar berulang Bab 2.",
        "Menuliskan solusi berosilasi padahal akarnya real berulang.",
        S3,
    ),
    s(
        "Peredaman lebih",
        "Pembaca mampu mengenali peredaman lebih dan menjelaskan perilakunya.",
        ["Akar real berbeda", "Dua peluruhan", "Lambat kembali"],
        "Peredaman lebih terjadi ketika akar karakteristik real dan berbeda. Solusinya meluruh tanpa osilasi, tetapi "
        "kembalinya ke kesetimbangan lebih lambat daripada peredaman kritis.",
        "Hitung diskriminan, bila positif akarnya real berbeda, lalu susun solusi dari dua eksponensial menurun.",
        "Contoh: u'' + 5u' + 4u = 0 memberi akar −1 dan −4 sehingga solusinya meluruh tanpa osilasi. Latihan: selesaikan "
        "u'' + 7u' + 6u = 0.",
        "Pembahasan tidak membahas perbandingan waktu kembali secara rinci; perbandingan kualitatif dipakai.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi kasus ketiga.",
        "Menganggap peredaman lebih selalu kembali lebih cepat karena redamannya lebih besar.",
        S2,
    ),
    s(
        "Membandingkan tiga jenis peredaman",
        "Pembaca mampu membandingkan tiga jenis peredaman pada nilai awal yang sama.",
        ["Bentuk grafik", "Jumlah osilasi", "Waktu kembali"],
        "Ketiga jenis peredaman dibedakan dari bentuk grafiknya: peredaman kurang berosilasi, peredaman kritis kembali tanpa "
        "osilasi, dan peredaman lebih kembali dengan lambat tanpa osilasi.",
        "Hitung akar untuk tiga nilai redaman, gambar grafiknya pada syarat awal sama, lalu bandingkan bentuknya.",
        "Contoh: pada m = 1 dan k = 4, redaman γ = 1 memberi osilasi, γ = 4 memberi peredaman kritis, dan γ = 6 memberi "
        "peredaman lebih. Latihan: tentukan jenis untuk γ = 3.",
        "Pembahasan tidak membahas pemilihan redaman untuk keperluan teknik; perbandingan bentuk yang ditekankan.",
        "Subbab ini menutup Bab 10 dan menyambung ke getaran terdorong Bab 11.",
        "Menyimpulkan jenis peredaman dari besar redaman saja tanpa membandingkannya dengan kekakuan dan massa.",
        S4,
    ),
)
