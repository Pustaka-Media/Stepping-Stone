# -*- coding: utf-8 -*-
"""bab34_c11.py — Bab 11 Buku 34: Fenomena Gibbs pada Pendekatan Deret Terpotong."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, gejala lonjakan pada deret terpotong di dekat loncatan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 catatan pendekatan fungsi berloncatan."
S3 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, contoh deret terpotong gelombang persegi."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 gagasan sisa untuk membandingkan penyimpangan."

BAB = bab(
    "Fenomena Gibbs pada Pendekatan Deret Terpotong",
    "Bab ini menelaah lonjakan yang muncul ketika deret Fourier terpotong dipakai mendekati fungsi berloncatan, beserta "
    "akibat praktisnya.",
    "Pembahasan bersifat pengukuran dan penafsiran. Penurunan nilai lonjakan secara analitis tidak dilakukan.",
    s(
        "Apa yang dimaksud fenomena Gibbs",
        "Pembaca mampu menjelaskan apa yang dimaksud fenomena Gibbs dan kapan gejalanya muncul.",
        ["Lonjakan di dekat loncatan", "Deret terpotong", "Tidak hilang dengan menambah suku"],
        "Fenomena Gibbs adalah lonjakan deret terpotong melebihi nilai fungsi di dekat titik loncatan. Lonjakan itu menyempit "
        "ketika jumlah suku ditambah, tetapi tingginya tidak mengecil.",
        "Amati deret terpotong di sekitar loncatan, ukur nilai puncaknya, lalu bandingkan untuk dua jumlah suku berbeda.",
        "Contoh: gelombang persegi dengan 101 suku mencapai 1,1784 di dekat loncatan, sedangkan nilai fungsinya 1. Latihan: "
        "ukur puncak dengan 21 suku.",
        "Pembahasan tidak membahas nama lain gejala ini; istilah yang dipakai adalah fenomena Gibbs.",
        "Subbab ini melanjutkan perilaku di titik ketidaklanjutan Bab 7 dan menjadi nama gejalanya.",
        "Menganggap lonjakan sebagai kesalahan perhitungan yang dapat dihilangkan.",
        S1,
    ),
    s(
        "Mengukur lonjakan pada beberapa jumlah suku",
        "Pembaca mampu menyusun tabel lonjakan untuk beberapa jumlah suku.",
        ["Jumlah suku", "Nilai puncak", "Lebar lonjakan"],
        "Tabel lonjakan memuat jumlah suku, nilai puncak, dan lebar daerah yang terpengaruh. Tabel itu memperlihatkan bahwa "
        "tinggi puncak menuju nilai tetap sedangkan lebarnya menyusut.",
        "Hitung deret terpotong pada beberapa jumlah suku, catat puncak dan lebarnya, lalu susun tabelnya.",
        "Contoh: puncak 1,1784 dan lebar 0,05 untuk 101 suku, sedangkan lebar 0,4 untuk 11 suku. Latihan: lengkapi tabel "
        "untuk 51 suku.",
        "Pembahasan tidak memakai perangkat lunak; perhitungan dilakukan pada beberapa titik terpilih.",
        "Subbab ini melanjutkan Subbab A dan menjadi bukti gejala.",
        "Mengukur puncak pada jarak yang terlalu jauh sehingga lonjakannya tidak terlihat.",
        S3,
    ),
    s(
        "Batas nilai lonjakan",
        "Pembaca mampu menyebutkan batas nilai lonjakan relatif terhadap tinggi loncatan.",
        ["Nisbah tetap", "Kira-kira 1,179", "Tidak bergantung jumlah suku"],
        "Nilai puncak deret terpotong menuju kira-kira 1,179 kali tinggi loncatan, berapa pun jumlah sukunya. Angka itu "
        "disebut konstanta Gibbs dan tidak berubah dengan penambahan suku.",
        "Bagi nilai puncak dengan tinggi loncatan, bandingkan hasilnya untuk beberapa jumlah suku, lalu simpulkan "
        "ketetapannya.",
        "Contoh: puncak 1,1784 pada loncatan berukuran 2 memberi nisbah 1,089 terhadap setengah loncatan dan 1,1784 terhadap "
        "loncatan penuh. Latihan: hitung nisbah untuk loncatan berukuran 4.",
        "Pembahasan tidak menurunkan konstanta Gibbs; nilainya disebut sebagai hasil pengukuran.",
        "Subbab ini melanjutkan Subbab B dan menjadi angka penting bab ini.",
        "Menganggap nisbah lonjakan bergantung pada jumlah suku yang dipakai.",
        S2,
    ),
    s(
        "Akibat praktis pada penaksiran nilai",
        "Pembaca mampu menjelaskan akibat lonjakan pada penaksiran nilai fungsi.",
        ["Titik dekat loncatan", "Kelebihan taksiran", "Pilihan jumlah suku"],
        "Di dekat loncatan, deret terpotong memberi taksiran yang melebihi nilai fungsi. Karena itu penaksiran nilai di "
        "daerah sempit itu perlu dihindari atau diberi catatan.",
        "Tentukan jarak titik ke loncatan, periksa apakah lonjakan masih terasa, lalu pilih jumlah suku atau pindah titik "
        "pengamatan.",
        "Contoh: pada jarak 0,02 dari loncatan, deret 101 suku masih melebihi nilai fungsi. Latihan: tentukan jarak aman untuk "
        "ketelitian 0,01.",
        "Pembahasan tidak menyediakan rumus jarak aman; jarak ditentukan lewat percobaan.",
        "Subbab ini melanjutkan Subbab C dan menjadi peringatan pemakaian.",
        "Memakai deret terpotong untuk menaksir nilai tepat di dekat loncatan lalu menyalahkan rumus koefisien.",
        S4,
    ),
    s(
        "Membedakan lonjakan dari kesalahan koefisien",
        "Pembaca mampu membedakan lonjakan Gibbs dari kesalahan perhitungan koefisien.",
        ["Pola lonjakan", "Penyimpangan menyeluruh", "Pemeriksaan Parseval"],
        "Lonjakan Gibbs hanya terbatas di dekat loncatan, sedangkan kesalahan koefisien menimbulkan penyimpangan menyeluruh. "
        "Pemeriksaan Parseval membantu membedakan keduanya.",
        "Periksa letak penyimpangan, periksa Parseval, lalu simpulkan apakah gejalanya Gibbs atau kesalahan koefisien.",
        "Penyimpangan yang hanya muncul di dekat loncatan menandakan gejala Gibbs, sedangkan penyimpangan yang menyebar di "
        "seluruh selang menandakan koefisien yang keliru. Latihan: tentukan jenis penyimpangan pada satu hasil pilihan.",
        "Pembahasan tidak membahas gejala lain seperti kesalahan pembulatan; dua jenis itu dianggap cukup.",
        "Subbab ini menutup Bab 11 dan menyambung ke kesalahan umum Bab 12.",
        "Mengubah nilai koefisien untuk menghilangkan lonjakan sehingga deretnya justru salah.",
        S2,
    ),
)
