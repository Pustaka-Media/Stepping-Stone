# -*- coding: utf-8 -*-
"""bab12_c04.py — Bab 4 Buku 12: Uji Pangkat p dan Perilaku di Ujung."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Uji Pangkat p dan Perilaku di Ujung",
    "Bab ini menetapkan patokan pertama untuk menilai kekonvergenan tanpa menghitung integralnya. Patokan itu dibaca "
    "dari orde pangkat integran di dekat ujung selang.",
    s(
        "Uji pangkat p pada batas tak hingga",
        "Pembaca mampu menerapkan uji pangkat p pada batas tak berhingga, lalu menyimpulkan status integral dari nilai p.",
        [
            "Bentuk ∫₁^∞ dx/x^p",
            "Konvergen untuk p lebih besar dari 1",
            "Contoh p = 0,5, 1, dan 1,5",
        ],
        "Pada batas tak berhingga, bentuk 1/x^p konvergen tepat ketika p lebih besar dari satu. Nilai p menjadi patokan "
        "cepat tanpa mencari antiturunan.",
        "Pertama tuliskan integran sebagai pangkat, lalu baca nilai p, kemudian simpulkan statusnya, misalnya dx/x^{1,5}.",
        "Contoh: ∫₁^∞ dx/x^{1,5} = 2, sedangkan ∫₁^∞ dx/x divergen. Latihan: tentukan status ∫₁^∞ dx/x^{0,5}.",
        "Pembahasan tidak membahas pembuktian uji ini; pembuktiannya memakai penilaian langsung antiturunan.",
        "Subbab ini memakai Bab 2 Subbab A dan menjadi patokan pertama.",
        "Memakai patokan p lebih besar dari nol, sehingga bentuk divergen dianggap konvergen.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 uji pangkat p.",
    ),
    s(
        "Uji pangkat p pada singularitas ujung",
        "Pembaca mampu menerapkan uji pangkat p pada singularitas ujung, lalu membedakan batas nilai p dari kasus batas "
        "tak berhingga.",
        [
            "Bentuk ∫₀¹ dx/x^p",
            "Konvergen untuk p lebih kecil dari 1",
            "Contoh p = 0,5, 1, dan 1,5",
        ],
        "Pada singularitas di ujung bawah, bentuk 1/x^p konvergen tepat ketika p lebih kecil dari satu. Arah "
        "pertidaksamaannya terbalik dibanding kasus batas tak berhingga.",
        "Pertama tentukan jenis kejanggalannya, lalu baca nilai p, kemudian simpulkan dengan arah yang benar, misalnya "
        "dx/x^{1,5} di dekat nol.",
        "Contoh: ∫₀¹ dx/x^{0,5} = 2 konvergen, sedangkan ∫₀¹ dx/x^{1,5} divergen. Latihan: tentukan status "
        "∫₀¹ dx/x^{0,8}.",
        "Pembahasan tidak membahas singularitas di ujung atas; bentuk itu setara dengan ujung bawah setelah pencerminan.",
        "Subbab ini memakai Subbab A dan Bab 3 Subbab B.",
        "Memakai arah pertidaksamaan yang sama untuk kedua jenis kejanggalan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 uji pangkat pada singularitas.",
    ),
    s(
        "Membaca orde dari bentuk yang tidak tampak berpangkat",
        "Pembaca mampu menaksir orde pangkat integran dari bentuk yang tidak tertulis sebagai pangkat, lalu memakai "
        "patokan uji.",
        [
            "Penulisan akar sebagai pangkat pecahan",
            "Perilaku gabungan pembilang dan penyebut",
            "Contoh 1/√(x³ + 1) di dekat nol",
        ],
        "Sebagian integran tidak tampak berpangkat walaupun perilakunya setara dengan pangkat tertentu. Penulisan akar "
        "sebagai pangkat pecahan memperlihatkan ordenya.",
        "Pertama tulis ulang bentuknya, lalu taksir orde di ujung, kemudian terapkan patokannya, misalnya "
        "1/√(x³ + 1).",
        "Contoh: 1/√(x³ + 1) berperilaku seperti 1 di dekat nol sehingga integralnya konvergen. Latihan: taksir orde "
        "1/√(x + 1) di dekat nol.",
        "Pembahasan tidak membahas taksiran melalui deret; deret menjadi bahan Buku 32.",
        "Subbab ini memakai Subbab B dan menjadi keterampilan taksiran.",
        "Membaca pangkat tertinggi penyebut tanpa memperhatikan perilaku di titik kejanggalan.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 taksiran orde.",
    ),
    s(
        "Pangkat p yang bergantung pada parameter",
        "Pembaca mampu menentukan nilai parameter yang membuat integral konvergen, lalu menyatakan batasnya.",
        [
            "Pertidaksamaan pada parameter",
            "Pemeriksaan kasus batas p = 1",
            "Contoh ∫₁^∞ x^{−p} dx",
        ],
        "Sebagian soal menanyakan nilai parameter yang membuat integral konvergen. Pertidaksamaan dari uji pangkat "
        "langsung memberi jawabannya, termasuk pengecualian pada p = 1.",
        "Pertama tentukan jenis kejanggalannya, lalu susun pertidaksamaannya, kemudian periksa kasus batasnya, misalnya "
        "x^{−p}.",
        "Contoh: ∫₁^∞ x^{−p} dx konvergen bila p lebih besar dari 1, dan divergen pada p = 1. Latihan: tentukan syarat p "
        "untuk ∫₀¹ x^{−p} dx.",
        "Pembahasan tidak membahas parameter yang muncul pada batas integral; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan B dan menjadi latihan parameter.",
        "Melupakan pemeriksaan kasus batas, sehingga nilai p yang membuat integral divergen ikut diterima.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 parameter pada uji pangkat.",
    ),
    s(
        "Membandingkan dua uji pangkat pada satu soal",
        "Pembaca mampu memilih arah uji pangkat yang sesuai ketika soal memuat kejanggalan di kedua ujung, lalu "
        "menyusun dua kesimpulan terpisah.",
        [
            "Contoh ∫₀^∞ dx/x^p",
            "Dua syarat yang harus berlaku bersama",
            "Irisan kedua syarat sebagai jawaban",
        ],
        "Integral pada selang (0, ∞) dinilai dengan dua syarat pangkat yang harus berlaku bersama. Jawabannya adalah "
        "irisan kedua syarat itu, bukan salah satunya.",
        "Pertama tentukan syarat di nol, lalu tentukan syarat di tak hingga, kemudian iriskan keduanya, misalnya "
        "dx/x^p pada (0, ∞).",
        "Contoh: ∫₀^∞ dx/x^p konvergen hanya bila p lebih kecil dari 1 dan lebih besar dari 1 sekaligus, sehingga tidak "
        "ada nilai p yang memenuhi. Latihan: tentukan syarat untuk ∫₀^∞ x^{−p} e^{−x} dx.",
        "Pembahasan tidak membahas fungsi gamma; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan B dan menjadi latihan penggabungan syarat.",
        "Mengambil salah satu syarat saja, sehingga integral yang divergen di salah satu ujung dinyatakan konvergen.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 dua ujung kejanggalan.",
    ),
    s(
        "Kasus batas: perilaku yang bukan pangkat murni",
        "Pembaca mampu mengenali perilaku di ujung yang bukan pangkat murni, lalu menyatakan bahwa uji pangkat tidak "
        "langsung berlaku.",
        [
            "Contoh 1/(x ln x) dan e^{−x}/x",
            "Kebutuhan uji perbandingan",
            "Batas berlakunya uji pangkat",
        ],
        "Uji pangkat hanya membaca orde pangkat murni. Pada perilaku yang melibatkan logaritma atau eksponen, patokan itu "
        "tidak langsung berlaku dan uji perbandingan diperlukan.",
        "Pertama periksa apakah perilakunya berbentuk pangkat murni, lalu beralih ke uji lain bila tidak, kemudian "
        "simpulkan, misalnya 1/(x ln x).",
        "Contoh: ∫₂^∞ dx/(x ln x) divergen walaupun ordenya tampak seperti pangkat satu, karena logaritma memperlambat "
        "peluruhannya. Latihan: periksa ∫₂^∞ dx/(x ln²x).",
        "Pembahasan tidak membahas uji integral untuk deret; bentuk itu menjadi bahan Buku 30.",
        "Subbab ini menutup Bab 4 dan menjadi jembatan ke Bab 5.",
        "Memakai uji pangkat pada perilaku yang memuat logaritma, sehingga kesimpulannya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 batas uji pangkat.",
    ),
)
