# -*- coding: utf-8 -*-
"""bab34_c01.py — Bab 1 Buku 34: Pengantar Gagasan Fourier: Mengapa Sin dan Cos?"""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 catatan pendekatan fungsi dengan polinomial dan fungsi periodik."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 gelombang sinus dan kosinus sebagai fungsi periodik dasar."
S3 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, pengantar bentuk deret Fourier trigonometri."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, motivasi penguraian sinyal menjadi gelombang dasar."

BAB = bab(
    "Pengantar Gagasan Fourier: Mengapa Sin dan Cos?",
    "Bab ini memperkenalkan gagasan bahwa fungsi periodik dapat diuraikan menjadi jumlah gelombang sinus dan kosinus "
    "sederhana, serta menjelaskan mengapa kedua fungsi itu yang dipilih.",
    "Pembahasan bersifat pengantar dan belum menghitung koefisien. Rumus koefisien baru muncul pada Bab 3.",
    s(
        "Fungsi periodik dan gelombang dasar",
        "Pembaca mampu menjelaskan ciri fungsi periodik dan mengenali gelombang dasar penyusunnya.",
        ["Periode", "Amplitudo", "Gelombang sinus dan kosinus"],
        "Fungsi periodik mengulang nilainya setiap satu periode. Gelombang sinus dan kosinus adalah fungsi periodik paling "
        "sederhana, dengan periode 2π untuk bentuk dasarnya, sehingga dipakai sebagai bahan penyusun.",
        "Tentukan periode fungsi, periksa pengulangan nilainya, lalu bandingkan dengan gelombang dasar yang periodenya sama.",
        "Contoh: gelombang persegi bernilai 1 dan −1 berganti setiap setengah periode memiliki periode 2π. Latihan: tentukan "
        "periode gelombang gigi gergaji yang berulang setiap 4 satuan.",
        "Pembahasan tidak membahas fungsi periodik tak kontinu secara formal; contoh diambil dari gelombang yang mudah "
        "digambar.",
        "Subbab ini melanjutkan deret Taylor Buku 32 dan membuka cara pendekatan yang berbeda.",
        "Menganggap semua fungsi periodik harus mulus agar dapat diuraikan.",
        S4,
    ),
    s(
        "Mengapa bukan polinomial",
        "Pembaca mampu menjelaskan keterbatasan polinomial untuk fungsi periodik.",
        ["Polinomial tidak periodik", "Pertumbuhan di luar selang", "Kebutuhan pengulangan"],
        "Polinomial tidak periodik kecuali polinomial konstan, sehingga tidak dapat mengikuti pengulangan fungsi periodik di "
        "seluruh sumbu. Gelombang sinus dan kosinus sudah periodik sejak awal.",
        "Periksa apakah fungsi yang ditangani periodik, bila ya pilih bahan penyusun yang periodik pula.",
        "Contoh: hampiran Taylor untuk gelombang persegi hanya baik di dekat satu titik dan tidak mengulang di periode "
        "berikutnya. Latihan: jelaskan mengapa hal itu terjadi.",
        "Pembahasan tidak menyatakan polinomial tak berguna; polinomial tetap dipakai untuk fungsi tak periodik.",
        "Subbab ini melanjutkan Subbab A dan menjelaskan pilihan bahan penyusun.",
        "Memakai deret Taylor untuk fungsi periodik lalu mengharapkan pengulangan di luar selang.",
        S1,
    ),
    s(
        "Gagasan superposisi gelombang",
        "Pembaca mampu menjelaskan bagaimana penjumlahan beberapa gelombang membentuk gelombang lain.",
        ["Penjumlahan gelombang", "Amplitudo tiap komponen", "Bentuk hasil"],
        "Superposisi berarti penjumlahan nilai beberapa gelombang di setiap titik; harmonik adalah gelombang yang "
        "frekuensinya kelipatan bulat frekuensi dasar; deret Fourier adalah penjumlahan seluruh harmonik berbobot.",
        "Pilih beberapa gelombang, tentukan amplitudonya, jumlahkan nilainya di setiap titik, lalu gambar hasilnya.",
        "Contoh: sin x ditambah sepertiga sin 3x menghasilkan gelombang yang mulai menyerupai persegi. Latihan: tambahkan "
        "seperlima sin 5x dan amati perubahannya.",
        "Pembahasan tidak membahas pemilihan amplitudo secara sistematis; hal itu menjadi urusan Bab 3.",
        "Subbab ini melanjutkan Subbab A dan menjadi inti gagasan Fourier.",
        "Menjumlahkan gelombang dengan periode berbeda tanpa menyamakan periodenya lebih dahulu.",
        S3,
    ),
    s(
        "Harmonik dan kelipatan frekuensi dasar",
        "Pembaca mampu mengenali harmonik dan menjelaskan hubungannya dengan frekuensi dasar.",
        ["Frekuensi dasar", "Harmonik kedua dan ketiga", "Nisbah bilangan bulat"],
        "Harmonik adalah gelombang yang frekuensinya kelipatan bulat frekuensi dasar. Nisbah bilangan bulat itulah yang "
        "menjamin jumlah seluruh harmonik tetap periodik dengan periode dasar.",
        "Tentukan frekuensi dasar, hitung kelipatan bulatnya, lalu periksa apakah jumlahnya masih periodik dengan periode "
        "dasar.",
        "Contoh: bila dasar memiliki periode 2π, harmoniknya adalah sin 2x, sin 3x, dan seterusnya. Latihan: sebutkan tiga "
        "harmonik pertama untuk periode dasar π.",
        "Pembahasan tidak membahas nada musik secara rinci; tafsiran akustik muncul pada Bab 16.",
        "Subbab ini melanjutkan Subbab C dan menjadi alasan bentuk bilangan bulat pada indeks.",
        "Memakai kelipatan yang bukan bilangan bulat sehingga hasilnya tidak periodik dengan periode dasar.",
        S2,
    ),
    s(
        "Bentuk umum deret Fourier trigonometri",
        "Pembaca mampu menuliskan bentuk umum deret Fourier trigonometri beserta arti tiap sukunya.",
        ["Suku tetap", "Suku kosinus", "Suku sinus"],
        "Bentuk umum deret Fourier memuat satu suku tetap, deret kosinus, dan deret sinus. Suku tetap mewakili nilai rata-rata "
        "fungsi, sedangkan kedua deret lain mewakili variasi di sekitar rata-rata itu.",
        "Tulis bentuk umumnya, tandai suku tetap dan kedua deret, lalu hubungkan tiap bagian dengan sifat fungsi yang "
        "diwakilinya.",
        "Contoh: untuk fungsi yang rata-ratanya 2, suku tetapnya bernilai 2. Latihan: tulis bentuk umum untuk fungsi dengan "
        "rata-rata nol.",
        "Pembahasan tidak membahas bentuk kompleks; bentuk itu dibahas pada Bab 18.",
        "Subbab ini merangkum Subbab A sampai D dan menyambung ke bab ortogonalitas.",
        "Menukar letak suku sinus dan kosinus sehingga rumus koefisien keliru.",
        S3,
    ),
)
