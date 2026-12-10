# -*- coding: utf-8 -*-
"""bab08_c10.py — Bab 10 Buku 08: Konsekuensi MVT: Fungsi Konstan dan Sifat Monoton."""

from _umum import bab, s

BAB = bab(
    "Konsekuensi MVT: Fungsi Konstan dan Sifat Monoton",
    "Bab ini menyimpulkan bahwa turunan dua fungsi yang sama pada suatu selang hanya menjamin selisih konstan di "
    "selang itu, dan bahwa kesamaan nilai di satu titik cukup untuk membuat kedua fungsi sama persis. Sifat yang "
    "sama juga menjadi dasar membuktikan kenaikan atau penurunan fungsi pada selangnya.",
    s(
        "Turunan nol berarti fungsi konstan",
        "Pembaca mampu membuktikan bahwa fungsi yang turunannya nol pada sebuah selang bernilai konstan di selang "
        "itu, lalu memakai hasilnya pada selang yang tidak terhubung.",
        [
            "Pembuktian melalui f(b) − f(a) = f′(c)(b − a) = 0",
            "Peran selang yang terhubung pada kesimpulan",
            "Contoh f(x) = 5 yang konstan pada seluruh garis bilangan",
        ],
        "Fungsi konstan adalah fungsi yang nilainya tidak berubah. Turunan nol pada selang terhubung menjamin sifat "
        "itu, karena selisih nilai di dua titik sembarang selalu nol.",
        "Pertama ambil dua titik sembarang di selang, lalu terapkan teorema nilai rata-rata, kemudian simpulkan "
        "selisihnya nol, misalnya f′(x) = 0 pada (−∞, ∞) memberi f(x) = f(0) untuk semua x.",
        "Contoh: bila f′(x) = 0 pada [2, 7] dan f(3) = 4, maka f(x) = 4 untuk seluruh x di selang itu. Latihan: "
        "tentukan bentuk f bila f′(x) = 0 pada (−3, 3) dan f(0) = −2.",
        "Pembahasan tidak membahas selang yang tidak terhubung; pada selang semacam itu fungsi hanya konstan per "
        "penggal, dan keadaan itu dibahas pada Subbab D.",
        "Subbab ini memakai teorema nilai rata-rata Bab 6 dan menjadi dasar Subbab B sampai E.",
        "Menyimpulkan fungsi konstan pada seluruh garis bilangan dari turunan nol pada satu selang saja.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.2 konsekuensi "
        "teorema nilai rata-rata.",
    ),
    s(
        "Dua fungsi dengan turunan sama berbeda oleh tetapan",
        "Pembaca mampu membuktikan bahwa dua fungsi yang turunannya sama pada satu selang hanya berbeda oleh "
        "tetapan, lalu menetapkan tetapan itu dari satu nilai.",
        [
            "Penerapan hasil turunan nol pada fungsi selisih",
            "Penetapan tetapan melalui satu titik yang diketahui",
            "Contoh f′(x) = 2x dan g′(x) = 2x dengan f(0) = 1, g(0) = 4",
        ],
        "Selisih konstan adalah keadaan ketika dua fungsi berbeda dengan nilai yang tetap di seluruh selang. "
        "Keadaan itu terjadi bila turunan keduanya sama di selang tersebut.",
        "Pertama susun fungsi selisih, lalu tunjukkan turunannya nol, kemudian tetapkan tetapannya dari satu titik, "
        "misalnya f(x) = x² + 1 dan g(x) = x² + 4 berselisih 3.",
        "Contoh: bila f′(x) = g′(x) = 2x pada (−∞, ∞) dengan f(0) = 1 dan g(0) = 4, maka f(x) = x² + 1 dan g(x) = "
        "x² + 4. Latihan: tentukan f bila f′(x) = 3x² dan f(1) = 5.",
        "Pembahasan tidak membahas penetapan tetapan melalui dua titik yang saling bertentangan; keadaan itu hanya "
        "berarti datanya tidak konsisten dan tidak dibahas lebih jauh.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Menyimpulkan dua fungsi sama karena turunannya sama, padahal keduanya masih dapat berbeda tetapan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 dua antiturunan berbeda tetapan.",
    ),
    s(
        "Sifat monoton dari tanda turunan",
        "Pembaca mampu membuktikan bahwa turunan positif pada selang menjamin fungsi naik tegas pada selang itu, "
        "lalu memakai hasilnya untuk membandingkan nilai.",
        [
            "Bukti melalui f(b) − f(a) = f′(c)(b − a) > 0",
            "Kasus turunan tidak negatif dengan titik nol terpisah",
            "Contoh f(x) = x³ + x yang naik tegas",
        ],
        "Naik tegas berarti f(b) > f(a) untuk setiap b > a pada selang. Sifat itu dijamin oleh turunan positif, dan "
        "juga oleh turunan tidak negatif yang hanya nol di titik terpisah.",
        "Pertama periksa tanda turunan pada selang, lalu terapkan teorema nilai rata-rata, kemudian simpulkan arah "
        "fungsinya, misalnya f(x) = x³ + x memberi f′ = 3x² + 1 > 0 sehingga naik tegas.",
        "Contoh: f(x) = x³ naik tegas pada seluruh garis bilangan walaupun f′(0) = 0, karena turunannya positif di "
        "semua titik lain. Latihan: buktikan x + sin x naik tegas.",
        "Pembahasan tidak mengulang pemeriksaan kemonotonan melalui tabel tanda yang sudah dibahas pada Buku 06 Bab "
        "3; di sini yang ditambahkan adalah pembuktiannya.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab D serta E.",
        "Menyimpulkan fungsi tidak naik karena turunannya nol di satu titik, padahal fungsi dapat naik tegas.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 uji kemonotonan "
        "dengan turunan.",
    ),
    s(
        "Selang yang tidak terhubung dan kesimpulan per penggal",
        "Pembaca mampu menjelaskan mengapa kesimpulan konstan dan monoton hanya berlaku per penggal pada selang "
        "yang tidak terhubung, lalu menyusun kesimpulan yang benar.",
        [
            "Contoh f(x) = 1/x yang turunannya negatif pada dua penggal terpisah",
            "Kesimpulan per penggal tanpa penggabungan",
            "Pemeriksaan nilai di kedua penggal sebagai pembanding",
        ],
        "Penggal adalah bagian selang yang terhubung. Pada selang yang tidak terhubung, turunan yang sama hanya "
        "menjamin kesimpulan di dalam setiap penggal, bukan di antara penggal.",
        "Pertama pecah selang pada titik terlarangnya, lalu simpulkan sifat per penggal, kemudian bandingkan nilai "
        "antar penggal secara terpisah, misalnya 1/x turun pada (−∞, 0) dan pada (0, ∞) secara terpisah.",
        "Contoh: f(x) = 1/x mempunyai f′ = −1/x² < 0 di kedua penggalnya, tetapi f(−1) = −1 < f(1) = 1 sehingga "
        "tidak turun pada seluruh domainnya. Latihan: periksa kesimpulan monoton untuk f(x) = 1/x².",
        "Pembahasan tidak mengulang penggolongan titik terlarang yang sudah dibahas pada Buku 06 Bab 8; di sini "
        "penekanannya pada bentuk kesimpulan yang sah.",
        "Subbab ini memakai Bab 9 Subbab A dan menjadi bahan Subbab E.",
        "Menggabungkan kesimpulan dua penggal, sehingga fungsi seperti 1/x disebut turun pada seluruh domainnya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 kesimpulan monoton per penggal.",
    ),
    s(
        "Kasus batas: fungsi yang turunannya nol di tak hingga banyak titik",
        "Pembaca mampu menunjukkan fungsi yang turunannya nol di tak hingga banyak titik tetapi tetap naik tegas, "
        "lalu menjelaskan mengapa kesimpulan monoton tetap berlaku.",
        [
            "Contoh fungsi dengan turunan nol di setiap titik tertentu yang terpisah",
            "Syarat agar kesimpulan naik tegas tetap berlaku",
            "Contoh f(x) = x + sin x dengan f′ nol di setiap 2kπ + π",
        ],
        "Turunan nol di tak hingga banyak titik tidak membatalkan kemonotonan selama titik-titik itu terpisah dan "
        "tidak membentuk selang. Kesimpulan naik tegas tetap berlaku bila turunannya tidak negatif di antara "
        "titik-titik itu.",
        "Pertama periksa tanda turunan di antara titik nolnya, lalu pastikan titik nolnya tidak membentuk selang, "
        "kemudian simpulkan kemonotonannya, misalnya x + sin x mempunyai f′ = 1 + cos x ≥ 0 yang nol di titik "
        "terpisah.",
        "Contoh: f(x) = x + sin x naik tegas karena antara dua titik nol turunannya positif, dan titik nolnya "
        "berjarak 2π. Latihan: periksa kemonotonan f(x) = 2x + sin 2x.",
        "Pembahasan berhenti pada pemeriksaan titik nol terpisah; fungsi yang turunannya nol pada satu selang penuh "
        "justru konstan di selang itu dan tidak naik tegas.",
        "Subbab ini menutup Bab 10 dan menegaskan bahwa titik nol turunan tidak selalu membatalkan kemonotonan.",
        "Menyimpulkan fungsi tidak monoton karena turunannya nol di banyak titik, padahal titik-titik itu hanya "
        "terpisah dan tidak membentuk selang.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 turunan nol pada titik terpisah.",
    ),
)
