# -*- coding: utf-8 -*-
"""bab12_c07.py — Bab 7 Buku 12: Urutan Pertumbuhan Eksponensial, Pangkat, dan Logaritma."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Urutan Pertumbuhan Eksponensial, Pangkat, dan Logaritma",
    "Bab ini menyusun urutan pertumbuhan fungsi di ujung selang. Urutan itu menjelaskan mengapa sebagian integral "
    "konvergen walau integrannya lambat mengecil, dan sebagian lain divergen walau tampak kecil.",
    s(
        "Urutan pertumbuhan di tak hingga",
        "Pembaca mampu mengurutkan laju pertumbuhan logaritma, pangkat, dan eksponen, lalu memakainya untuk menaksir "
        "perilaku integran.",
        [
            "Logaritma paling lambat, eksponen paling cepat",
            "Pangkat di antara keduanya",
            "Contoh ln x, x, dan eˣ",
        ],
        "Di tak berhingga, logaritma tumbuh paling lambat, pangkat di tengah, dan eksponen paling cepat. Urutan itu "
        "menentukan suku mana yang menentukan perilaku integran.",
        "Pertama bandingkan jenis fungsinya, lalu tentukan suku yang dominan, kemudian taksir perilakunya, misalnya "
        "ln x, x, dan eˣ.",
        "Contoh: x³ tumbuh lebih cepat daripada ln¹⁰x, dan eˣ tumbuh lebih cepat daripada x¹⁰⁰. Latihan: urutkan "
        "√x, (ln x)³, dan e^{0,1x}.",
        "Pembahasan tidak membuktikan urutan itu secara formal; pembuktiannya memakai aturan L'Hôpital berulang.",
        "Subbab ini memakai Buku 04 Bab 9 dan menjadi dasar bab ini.",
        "Mengurutkan berdasarkan nilai pada x kecil, padahal urutan yang dimaksud berlaku di tak berhingga.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 urutan pertumbuhan.",
    ),
    s(
        "Integran dengan eksponen yang meredam pangkat",
        "Pembaca mampu menunjukkan bahwa faktor eksponen negatif meredam pertumbuhan pangkat, lalu menyimpulkan "
        "kekonvergenan integralnya.",
        [
            "Bentuk xⁿ e^{−x}",
            "Peran eksponen dalam meredam",
            "Contoh ∫₀^∞ x e^{−x} dx",
        ],
        "Faktor eksponen negatif meredam pertumbuhan pangkat apa pun di tak berhingga. Akibatnya integral berbentuk "
        "xⁿ e^{−x} selalu konvergen, berapa pun pangkatnya.",
        "Pertama kenali faktor peredamnya, lalu pilih jalan penilaian, kemudian simpulkan, misalnya x e^{−x}.",
        "Contoh: ∫₀^∞ x e^{−x} dx = 1. Latihan: hitung ∫₀^∞ x² e^{−x} dx.",
        "Pembahasan tidak membahas fungsi gamma secara rinci; bentuk umumnya di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan Bab 6 Subbab D.",
        "Menyimpulkan divergen karena pangkatnya besar, tanpa memperhitungkan faktor peredamnya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 faktor peredam eksponen.",
    ),
    s(
        "Integran dengan logaritma yang memperlambat",
        "Pembaca mampu menunjukkan bahwa faktor logaritma memperlambat peluruhan, lalu menjelaskan akibatnya pada "
        "kekonvergenan.",
        [
            "Bentuk 1/(x ln x)",
            "Logaritma memperlambat peluruhan",
            "Contoh 1/(x ln²x)",
        ],
        "Faktor logaritma pada penyebut memperlambat peluruhan integran. Akibatnya sebagian bentuk yang tampak seperti "
        "pangkat satu justru divergen, sedangkan bentuk dengan pangkat logaritma lebih tinggi konvergen.",
        "Pertama periksa keberadaan faktor logaritma, lalu taksir peluruhannya, kemudian simpulkan, misalnya "
        "1/(x ln x).",
        "Contoh: ∫₂^∞ dx/(x ln x) divergen, sedangkan ∫₂^∞ dx/(x ln²x) konvergen ke 1/ln 2. Latihan: tentukan status "
        "∫₂^∞ dx/(x ln³x).",
        "Pembahasan tidak membahas uji integral untuk deret; bentuk itu menjadi bahan Buku 30.",
        "Subbab ini memakai Subbab A dan Bab 4 Subbab E.",
        "Mengabaikan faktor logaritma pada penyebut, sehingga bentuk yang divergen dinyatakan konvergen.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 logaritma pada penyebut.",
    ),
    s(
        "Perbandingan dengan eksponen yang menyempit",
        "Pembaca mampu menilai integral dengan eksponen negatif berpangkat, lalu membedakannya dari eksponen linear.",
        [
            "Contoh e^{−x²} dan e^{−x}",
            "Eksponen berpangkat menyempit lebih cepat",
            "Kekonvergenan keduanya",
        ],
        "Eksponen negatif berpangkat menyempit jauh lebih cepat daripada eksponen linear. Kedua bentuk konvergen, tetapi "
        "jalannya penilaian berbeda karena antiturunannya tidak selalu tersedia.",
        "Pertama kenali bentuk eksponennya, lalu pilih jalan penilaian atau perbandingan, kemudian simpulkan, misalnya "
        "e^{−x²}.",
        "Contoh: ∫₀^∞ e^{−x²} dx berhingga walaupun antiturunannya bukan fungsi dasar. Latihan: bandingkan "
        "∫₁^∞ e^{−x²} dx dengan ∫₁^∞ e^{−x} dx.",
        "Pembahasan tidak membahas nilai eksak integral Gauss; nilai itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan menjadi latihan perbandingan.",
        "Menyimpulkan divergen karena antiturunannya tidak tersedia, padahal integralnya berhingga.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 eksponen berpangkat.",
    ),
    s(
        "Kasus batas: gabungan yang memerlukan dua patokan",
        "Pembaca mampu menilai integran yang memuat dua jenis fungsi sekaligus, lalu memilih patokan yang menentukan.",
        [
            "Contoh x e^{−√x} dan ln x/√x",
            "Patokan mana yang dominan",
            "Penyusunan pembanding yang sesuai",
        ],
        "Integran gabungan memerlukan pemilihan patokan yang dominan. Patokan yang dipilih harus yang menentukan perilaku "
        "di ujung, bukan yang tampak paling rumit.",
        "Pertama urutkan jenis fungsinya, lalu pilih patokan dominan, kemudian susun pembandingnya, misalnya "
        "x e^{−√x}.",
        "Contoh: x e^{−√x} konvergen karena faktor eksponen meredam pertumbuhan pangkat. Latihan: tentukan status "
        "∫₁^∞ ln x/x² dx.",
        "Pembahasan tidak membahas taksiran melalui substitusi; bentuk itu menjadi bahan Bab 11.",
        "Subbab ini menutup Bab 7 dan menjadi latihan pemilihan patokan.",
        "Memilih patokan dari fungsi yang paling rumit, padahal yang menentukan justru fungsi yang paling sederhana.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 patokan dominan.",
    ),
)
