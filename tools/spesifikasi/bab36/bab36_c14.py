# -*- coding: utf-8 -*-
"""bab36_c14.py — Bab 14 Buku 36: Aplikasi Teknik: Sistem Mekanis dan Struktural."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, penerapan model getaran pada sistem nyata."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 penerapan teknik."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 penerapan model orde dua."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Applications*, pemodelan redaman pada struktur dan mesin."

BAB = bab(
    "Aplikasi Teknik: Sistem Mekanis dan Struktural",
    "Bab ini memindahkan model getaran ke persoalan teknik sederhana, mulai dari pemilihan parameter sampai pembacaan hasil "
    "bagi keputusan perancangan.",
    "Pembahasan dibatasi pada model satu derajat kebebasan dengan parameter tetap. Struktur berderajat banyak dan bahan tak "
    "linear tidak dibahas.",
    s(
        "Dari spesifikasi menjadi model",
        "Pembaca mampu menyusun model getaran dari spesifikasi teknik yang diberikan.",
        ["Data massa dan kekakuan", "Redaman terukur", "Penyederhanaan"],
        "Spesifikasi teknik biasanya memberi massa, kekakuan, dan redaman terukur. Model disusun dengan menetapkan satu "
        "koordinat simpangan dan mengabaikan hal yang tidak berpengaruh besar.",
        "Kumpulkan data, tetapkan koordinat, tuliskan asumsi penyederhanaan, lalu susun persamaannya.",
        "Contoh: sebuah mesin bermassa 1 satuan pada penopang berkekakuan 4 dan peredam 2 memberi u'' + 2u' + 4u = 0. Latihan: "
        "susun model untuk massa 2 dan kekakuan 8.",
        "Pembahasan tidak membahas ketidakpastian parameter secara rinci; nilai tunggal dipakai.",
        "Subbab ini melanjutkan model getaran Bab 9 sampai Bab 11 dan menjadi langkah pertama aplikasi.",
        "Memasukkan berat sebagai suku tetap karena simpangan tidak diukur dari titik setimbang.",
        S1,
    ),
    s(
        "Memilih redaman untuk perancangan",
        "Pembaca mampu memilih nilai redaman agar sistem kembali tanpa osilasi berlebih.",
        ["Peredaman kritis", "Nisbah redaman", "Batas praktis"],
        "Perancang biasanya menginginkan sistem kembali ke kesetimbangan tanpa osilasi berlebih. Nilai redaman kritis menjadi "
        "acuan, sedangkan nilai nyata dipilih sedikit di bawah atau di atasnya sesuai keperluan.",
        "Hitung redaman kritis dari massa dan kekakuan, bandingkan dengan redaman tersedia, lalu pilih nilai yang sesuai.",
        "Contoh: pada m = 1 dan k = 4, redaman kritis adalah 4 sehingga redaman 3 memberi osilasi kecil. Latihan: tentukan "
        "redaman kritis untuk m = 2 dan k = 8.",
        "Pembahasan tidak membahas biaya peredam; pemilihan dibatasi pada perilaku solusinya.",
        "Subbab ini melanjutkan tiga jenis peredaman Bab 10 dan Subbab A.",
        "Menganggap redaman terbesar selalu pilihan terbaik bagi perancangan.",
        S2,
    ),
    s(
        "Balok dan lendutan sebagai persamaan orde empat",
        "Pembaca mampu mengenali lendutan balok sebagai persamaan orde empat dengan syarat batas.",
        ["Lendutan dan turunannya", "Syarat batas", "Beban terbagi"],
        "Lendutan balok memenuhi persamaan orde empat yang menghubungkan turunan keempat lendutan dengan beban terbagi. "
        "Penyelesaiannya menuntut empat syarat batas, bukan syarat awal.",
        "Tulis persamaan lendutannya, tentukan syarat batas di kedua ujung, lalu integrasikan bertahap.",
        "Contoh: balok dengan beban seragam dan kedua ujung ditumpu sederhana memiliki lendutan nol di kedua ujung. Latihan: "
        "sebutkan syarat batas untuk ujung terjepit.",
        "Pembahasan tidak menyelesaikan lendutan secara penuh; kerangka persamaan dan syarat batasnya yang ditunjukkan.",
        "Subbab ini melanjutkan Subbab A dan memperluas orde persamaan pada konteks teknik.",
        "Memakai syarat awal pada masalah lendutan sehingga empat syaratnya tidak terpenuhi dengan benar.",
        S4,
    ),
    s(
        "Membaca hasil model bagi keputusan",
        "Pembaca mampu menafsirkan hasil model menjadi keputusan perancangan.",
        ["Amplitudo terukur", "Batas aman", "Peringatan resonansi"],
        "Hasil model dibaca sebagai amplitudo dan waktu kembali. Bila amplitudo melampaui batas aman atau frekuensi kerja "
        "mendekati frekuensi alami, perancangan perlu diubah.",
        "Hitung amplitudo dan waktu kembalinya, bandingkan dengan batas, lalu tetapkan apakah parameter perlu diubah.",
        "Contoh: amplitudo 2 satuan melampaui batas 1,5 sehingga kekakuan perlu dinaikkan. Latihan: tentukan keputusan bila "
        "frekuensi kerja 1,9 dan frekuensi alami 2.",
        "Pembahasan tidak membahas faktor keamanan menurut standar; batas dipakai sebagai angka contoh.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi penutup alur aplikasi.",
        "Membaca amplitudo pada satu waktu saja tanpa memeriksa puncaknya.",
        S3,
    ),
    s(
        "Verifikasi model terhadap data",
        "Pembaca mampu memverifikasi model dengan data pengamatan.",
        ["Data simpangan", "Pencocokan parameter", "Sisa yang besar"],
        "Verifikasi dilakukan dengan membandingkan solusi model terhadap data simpangan. Bila selisihnya besar dan berpola, "
        "asumsi model perlu ditinjau, bukan hanya parameternya.",
        "Bandingkan solusi dengan data, hitung selisihnya, lalu telusuri apakah selisih itu berpola atau acak.",
        "Contoh: solusi model yang meluruh lebih cepat daripada data menandakan redaman terukur terlalu besar. Latihan: "
        "tentukan dugaan bila data berosilasi lebih lambat daripada model.",
        "Pembahasan tidak membahas metode kuadrat terkecil; pencocokan manual dipakai.",
        "Subbab ini melanjutkan Subbab A sampai D dan menjadi pemeriksaan mutu model.",
        "Mengubah parameter berulang kali tanpa memeriksa apakah asumsinya yang keliru.",
        S1,
    ),
    s(
        "Menyusun laporan singkat hasil",
        "Pembaca mampu menyusun laporan singkat berisi model, hasil, dan tafsirannya.",
        ["Struktur laporan", "Angka penting", "Pernyataan batas"],
        "Laporan singkat memuat model beserta asumsinya, hasil perhitungan, dan tafsiran yang menyebut batas keberlakuannya. "
        "Angka disajikan secukupnya agar tidak menyesatkan.",
        "Tulis model dan asumsi, sajikan hasil utama, beri tafsiran, lalu sebutkan batas keberlakuannya.",
        "Contoh: laporan memuat u'' + 2u' + 4u = 0, amplitudo 0,8 satuan, dan catatan bahwa model satu derajat kebebasan. "
        "Latihan: susun kerangka laporan untuk model dengan redaman kritis.",
        "Pembahasan tidak membahas format laporan menurut lembaga tertentu; kerangka umum dipakai.",
        "Subbab ini menutup Bab 14 dan menyambung ke kesalahan umum Bab 15.",
        "Menyajikan hasil tanpa menyebut asumsi sehingga tafsirannya terdengar lebih pasti daripada seharusnya.",
        S2,
    ),
)
