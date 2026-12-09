# -*- coding: utf-8 -*-
"""bab34_c09.py — Bab 9 Buku 34: Perpindahan Sumbu Fungsi dan Pengaruhnya pada Deret."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 deret Fourier pada selang tidak simetris."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, pergeseran titik awal selang."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh selang 0 sampai 2L."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 substitusi pergeseran pada integral."

BAB = bab(
    "Perpindahan Sumbu Fungsi dan Pengaruhnya pada Deret",
    "Bab ini membahas fungsi yang ditentukan pada selang tidak simetris, serta cara menyesuaikan rumus koefisien agar tetap "
    "dapat dipakai.",
    "Pembahasan dibatasi pada pergeseran titik awal selang. Perubahan skala sumbu sudah dibahas pada Bab 4 dan tidak diulang.",
    s(
        "Selang tidak simetris dan akibatnya",
        "Pembaca mampu menjelaskan mengapa selang tidak simetris menuntut penyesuaian.",
        ["Batas a sampai b", "Titik tengah selang", "Rumus yang berubah"],
        "Rumus koefisien yang diturunkan pada selang simetris memakai batas −L sampai L. Bila selangnya bergeser menjadi a "
        "sampai b, titik tengahnya berpindah sehingga argumen gelombangnya harus disesuaikan.",
        "Tentukan titik tengah selang, hitung L sebagai setengah panjangnya, lalu susun argumen gelombang terhadap titik "
        "tengah itu.",
        "Contoh: selang 0 sampai 2 memiliki titik tengah 1 dan L = 1 sehingga argumennya nπ(x − 1). Latihan: tentukan titik "
        "tengah selang 1 sampai 5.",
        "Pembahasan tidak membahas selang dengan panjang tak berhingga; panjang selang dianggap berhingga.",
        "Subbab ini melanjutkan periode umum Bab 4 dan menjadi dasar bab ini.",
        "Memakai rumus selang simetris pada selang bergeser sehingga letak harmoniknya melenceng.",
        S3,
    ),
    s(
        "Substitusi pergeseran",
        "Pembaca mampu memakai substitusi pergeseran agar rumus lama dapat dipakai.",
        ["Peubah baru t", "Batas simetris", "Pengembalian peubah"],
        "Dengan substitusi t = x − c, selang a sampai b berubah menjadi selang simetris di sekitar nol. Deret dihitung dalam "
        "t, lalu peubahnya dikembalikan ke x.",
        "Tetapkan c, susun substitusi, hitung deret dalam t, lalu ganti t dengan x − c pada hasil akhir.",
        "Contoh: selang 0 sampai 2 dengan c = 1 memberi selang −1 sampai 1 dalam t. Latihan: kerjakan substitusi untuk selang "
        "2 sampai 6.",
        "Pembahasan tidak membahas pergeseran pada fungsi yang juga diskalakan; hanya pergeseran yang dibahas.",
        "Subbab ini melanjutkan Subbab A dan menjadi jalan pintas perhitungan.",
        "Lupa mengembalikan peubah sehingga deret akhirnya masih dinyatakan dalam t.",
        S4,
    ),
    s(
        "Pengaruh pergeseran pada suku tetap",
        "Pembaca mampu menjelaskan bagaimana pergeseran mempengaruhi suku tetap deret.",
        ["Nilai rata-rata fungsi", "Ketidakubahan rata-rata", "Perubahan bentuk deret"],
        "Pergeseran sumbu tidak mengubah nilai rata-rata fungsi pada satu periode, sehingga suku tetapnya tetap. Yang berubah "
        "adalah bentuk suku-suku lain karena argumennya bergeser.",
        "Hitung rata-rata fungsi sebelum dan sesudah pergeseran, bandingkan, lalu periksa perubahan bentuk suku lainnya.",
        "Contoh: fungsi x pada 0 sampai 2 memiliki rata-rata 1 baik dihitung langsung maupun setelah pergeseran. Latihan: "
        "periksa rata-rata fungsi 2x pada selang yang sama.",
        "Pembahasan tidak membahas pergeseran yang disertai perubahan tinggi fungsi; tinggi dianggap tetap.",
        "Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan hasil.",
        "Mengubah suku tetap setiap kali selang digeser sehingga rata-ratanya salah.",
        S2,
    ),
    s(
        "Contoh fungsi pada selang bergeser",
        "Pembaca mampu menghitung deret fungsi pada selang bergeser secara lengkap.",
        ["Fungsi pada 0 sampai 2", "Suku tetap 1", "Koefisien kosinus"],
        "Fungsi x pada selang 0 sampai 2 memberi suku tetap 1 dan koefisien kosinus yang lenyap karena fungsi ganjil terhadap "
        "titik tengah setelah pergeseran. Deretnya hanya memuat suku tetap dan sinus.",
        "Geser fungsi ke titik tengah, periksa paritasnya, lalu hitung koefisien yang tersisa.",
        "Contoh: setelah pergeseran, fungsi x − 1 bersifat ganjil pada −1 sampai 1 sehingga deretnya hanya sinus. Latihan: "
        "hitung koefisien sinus keduanya.",
        "Pembahasan tidak membahas fungsi yang tidak simetris terhadap titik tengah; contoh diambil dari fungsi linear.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi contoh baku.",
        "Menghitung koefisien kosinus untuk fungsi yang sudah menjadi ganjil setelah pergeseran.",
        S1,
    ),
    s(
        "Kesalahan lazim pada selang bergeser",
        "Pembaca mampu mengenali kekeliruan yang sering muncul pada selang bergeser.",
        ["Batas yang tertukar", "Titik tengah yang salah", "Argumen yang keliru"],
        "Kekeliruan lazim pada selang bergeser adalah memakai titik tengah yang salah, memasang batas terbalik, dan "
        "mempertahankan argumen nx. Ketiganya menghasilkan deret yang tidak mewakili fungsi.",
        "Periksa titik tengah, periksa urutan batas, periksa argumen gelombang, lalu hitung ulang bila ada yang keliru.",
        "Contoh: memakai argumen nx pada selang 0 sampai 2 membuat harmoniknya dua kali terlalu rapat. Latihan: perbaiki satu "
        "perhitungan yang memakai argumen keliru.",
        "Pembahasan tidak membahas pemeriksaan otomatis; pemeriksaan manual pada tiga hal itu dianggap cukup.",
        "Subbab ini menutup Bab 9 dan menyambung ke identitas Parseval Bab 10.",
        "Mempertahankan argumen lama karena rumusnya sudah dihafal tanpa memeriksa selangnya.",
        S3,
    ),
)
