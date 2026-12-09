# -*- coding: utf-8 -*-
"""bab07_c09.py — Bab 9 Buku 07: Turunan Fungsi Invers melalui Aturan Rantai."""

from _umum import bab, s

BAB = bab(
    "Turunan Fungsi Invers melalui Aturan Rantai",
    "Bab ini menurunkan rumus turunan invers umum dari persamaan f(g(x)) = x dan membuktikannya lewat "
    "aturan rantai. Rumus itu menjadi induk bagi seluruh turunan invers yang dibahas pada bab-bab "
    "berikutnya, termasuk invers trigonometri.",
    s(
        "Persamaan f(g(x)) = x sebagai titik tolak",
        "Pembaca mampu memakai persamaan f(g(x)) = x untuk menurunkan hubungan antara turunan fungsi dan "
        "turunan inversnya.",
        [
            "Sifat saling membatalkan antara f dan g = f⁻¹",
            "Penurunan kedua ruas terhadap x dengan aturan rantai",
            "Contoh f(x) = x³ dan g(x) = ∛x",
        ],
        "Persamaan f(g(x)) = x menyatakan bahwa fungsi dan inversnya saling membatalkan. Turunannya "
        "menghasilkan hubungan antara f′ dan g′ yang berlaku di setiap titik dalam domain.",
        "Pertama tulis persamaan f(g(x)) = x, lalu turunkan kedua ruas terhadap x sehingga muncul f′(g(x))·"
        "g′(x) = 1, kemudian selesaikan g′(x), misalnya f(x) = x³ memberi 3g(x)² g′(x) = 1.",
        "Contoh: untuk f(x) = x³ dan g(x) = ∛x diperoleh 3x^{2/3} g′(x) = 1 sehingga g′(x) = (1/3)x^{−2/3}. "
        "Latihan: tentukan g′ untuk f(x) = x⁵ dengan cara yang sama.",
        "Pembahasan tidak mengulang pembuktian aturan rantai yang sudah dibahas pada Buku 04 Bab 3; di sini "
        "aturan itu dipakai sebagai alat penurunan.",
        "Subbab ini memakai syarat invers Bab 2 Subbab A dan menjadi dasar Subbab B sampai E.",
        "Menurunkan f(g(x)) = x sebagai f′(g′(x)) = 1, sehingga faktor turunan fungsi dalam hilang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 turunan "
        "fungsi invers melalui aturan rantai.",
    ),
    s(
        "Rumus turunan invers umum",
        "Pembaca mampu menuliskan rumus turunan invers umum beserta syarat keberlakuannya, lalu memakainya "
        "pada contoh sederhana.",
        [
            "Rumus g′(x) = 1/f′(g(x)) dengan g = f⁻¹",
            "Syarat f′(g(x)) tidak nol agar rumus berlaku",
            "Contoh turunan ∛x dan turunan √(x + 2) yang diperoleh dari rumus itu",
        ],
        "Rumus turunan invers menyatakan bahwa turunan invers di x sama dengan kebalikan turunan fungsi asal "
        "di titik pasangannya, yaitu g′(x) = 1/f′(g(x)). Rumus ini menuntut f′ tidak nol di titik itu.",
        "Pertama hitung f′, lalu tentukan titik pasangan g(x), kemudian hitung kebalikan f′ di titik itu, "
        "misalnya untuk f(x) = x³ rumusnya memberi g′(x) = 1/(3g(x)²) = (1/3)x^{−2/3}.",
        "Contoh: untuk f(x) = x² pada [0, ∞) diperoleh g′(x) = 1/(2√x), dan untuk f(x) = √(x + 2) diperoleh "
        "turunan inversnya 2x. Latihan: pakai rumus itu untuk f(x) = 2x + 1.",
        "Pembahasan tidak membuktikan rumus sekali lagi melalui limit; pembuktian melalui aturan rantai "
        "sudah cukup, dan pembuktian sifat invers yang lebih umum menjadi isi Bab 17.",
        "Subbab ini memakai Subbab A dan menjadi induk rumus pada Bab 10 serta Bab 11.",
        "Menerapkan rumus dengan memasukkan x langsung ke f′, bukan ke g(x), sehingga nilai turunannya "
        "berada di titik yang salah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 rumus turunan fungsi invers.",
    ),
    s(
        "Membaca rumus melalui kemiringan yang bersesuaian",
        "Pembaca mampu menjelaskan rumus turunan invers sebagai hubungan kemiringan pada dua titik yang "
        "bercermin, lalu memakainya untuk menaksir kemiringan invers dari grafik.",
        [
            "Hubungan kemiringan di titik (a, b) pada f dan di (b, a) pada f⁻¹",
            "Kemiringan yang saling berkebalikan, termasuk keadaan kemiringan nol",
            "Contoh kemiringan f(x) = x² di (2, 4) dan kemiringan inversnya di (4, 2)",
        ],
        "Kemiringan bersesuaian adalah pasangan kemiringan pada titik yang saling bertukar koordinat. "
        "Kemiringan invers di (b, a) sama dengan kebalikan kemiringan f di (a, b).",
        "Pertama tentukan titik pada grafik f beserta kemiringannya, lalu tukar koordinatnya, kemudian "
        "hitung kebalikan kemiringan itu, misalnya f(x) = x² berkemiringan 4 di (2, 4) sehingga inversnya "
        "berkemiringan 1/4 di (4, 2).",
        "Contoh: f(x) = x³ berkemiringan 3 di (1, 1) sehingga inversnya berkemiringan 1/3 di titik yang "
        "sama. Latihan: tentukan kemiringan invers f(x) = √x di titik (2, 4) dengan cara ini.",
        "Pembacaan ini hanya memberi hubungan kemiringan, bukan rumus turunan; rumusnya tetap diperoleh dari "
        "Subbab B.",
        "Subbab ini memberi tafsiran geometri bagi Subbab B dan menjadi bahan pemeriksaan Bab 21.",
        "Menuliskan kemiringan invers sama dengan negatif kemiringan asal, padahal hubungannya adalah "
        "kebalikan, bukan lawan tanda.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.3 hubungan kemiringan fungsi dan "
        "inversnya.",
    ),
    s(
        "Turunan invers pada titik dengan kemiringan nol",
        "Pembaca mampu menunjukkan apa yang terjadi pada turunan invers ketika kemiringan fungsi asalnya "
        "nol, lalu menghubungkannya dengan garis singgung tegak.",
        [
            "Kemiringan asal nol yang membuat kebalikannya tidak berhingga",
            "Contoh f(x) = x² di (0, 0) yang inversnya bergaris singgung tegak di titik asal",
            "Kesimpulan bahwa invers tidak terturunkan di titik itu",
        ],
        "Kemiringan nol pada fungsi asal berarti garis singgungnya mendatar. Inversnya di titik pasangan "
        "menjadi tegak, sehingga turunannya tidak berhingga dan tidak terdefinisi di titik itu.",
        "Pertama cari titik tempat f′ = 0, lalu tentukan titik pasangannya pada invers, kemudian simpulkan "
        "sifatnya, misalnya f(x) = x² mempunyai f′(0) = 0 sehingga inversnya bergaris singgung tegak di "
        "titik asal.",
        "Contoh: invers x² pada [0, ∞), yaitu √x, tidak terturunkan di x = 0 karena garis singgungnya tegak. "
        "Latihan: tentukan titik tempat invers x³ tidak terturunkan.",
        "Pembahasan berhenti pada penetapan keadaan itu; perilaku invers di titik ujung dan asimtotnya "
        "dibahas pada Bab 19.",
        "Subbab ini memakai Subbab B dan Bab 3 Subbab A, lalu menjadi bahan Bab 19.",
        "Menyimpulkan invers tidak ada di titik dengan kemiringan nol, padahal inversnya tetap ada tetapi "
        "tidak terturunkan di sana.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 turunan "
        "invers di titik dengan kemiringan nol.",
    ),
    s(
        "Kasus batas: fungsi yang tidak satu-satu sehingga rumus invers tidak berlaku",
        "Pembaca mampu menunjukkan keadaan ketika rumus turunan invers tidak dapat diterapkan, lalu "
        "menjelaskan cara memperbaikinya dengan pembatasan domain.",
        [
            "Penerapan rumus pada fungsi tidak satu-satu sebagai sumber kesalahan",
            "Perbaikan melalui pemilihan satu cabang",
            "Contoh f(x) = x² pada seluruh garis bilangan",
        ],
        "Rumus turunan invers hanya berlaku bila fungsinya satu-satu pada domain yang dibahas. Pada fungsi "
        "tidak satu-satu rumus itu hanya berlaku per cabang, dan cabangnya harus disebut lebih dahulu.",
        "Pertama periksa ketersediaan invers melalui uji garis mendatar, lalu bila gagal batasi domainnya, "
        "kemudian terapkan rumus pada cabang terpilih, misalnya x² dibatasi pada [0, ∞) sebelum rumusnya "
        "dipakai.",
        "Contoh: rumus invers untuk x² pada seluruh garis bilangan tidak bermakna karena dua cabang memberi "
        "turunan berlawanan tanda, sedangkan pada [0, ∞) hasilnya tunggal. Latihan: tentukan dua hasil "
        "berbeda bila rumus invers dipakai pada x² tanpa pembatasan.",
        "Pembahasan tidak mengulang pemeriksaan satu-satu yang sudah dibahas pada Bab 2; di sini "
        "penekanannya pada akibatnya bagi keberlakuan rumus turunan.",
        "Subbab ini menutup Bab 9 dan menyiapkan penerapannya pada Bab 10 serta Bab 11.",
        "Memakai rumus invers tanpa memeriksa syarat satu-satu, sehingga hasilnya hanya mewakili satu cabang "
        "yang tidak disebutkan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 keberlakuan rumus turunan invers.",
    ),
)
