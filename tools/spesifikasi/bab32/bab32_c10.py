# -*- coding: utf-8 -*-
"""bab32_c10.py — Bab 10 Buku 32: Contoh Fungsi dengan Turunan Semua Orde Nol yang Bukan Nol."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 catatan fungsi dengan deret Taylor nol."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 contoh tandingan pada representasi Taylor."
S3 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, catatan keterbatasan representasi Taylor."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh fungsi yang tidak analitik di satu titik."

BAB = bab(
    "Contoh Fungsi dengan Turunan Semua Orde Nol yang Bukan Nol",
    "Bab ini menyajikan contoh tandingan yang menunjukkan batas tegas antara koefisien Taylor dan kesetaraan fungsi "
    "dengan deretnya.",
    "Contoh disajikan secara deskriptif, bukan sebagai latihan menghitung turunan rumit. Tujuannya memahami mengapa "
    "syarat sisa menuju nol tidak boleh dilewati.",
    s(
        "Bentuk fungsi tandingan",
        "Pembaca mampu menjelaskan bentuk fungsi yang semua turunannya nol di satu titik.",
        ["Nilai nol di pusat", "Turunan nol semua orde", "Nilai positif di luar pusat"],
        "Fungsi tandingan bernilai nol di pusat, dan semua turunannya di pusat juga nol karena faktor eksponensial "
        "menekan pertumbuhannya lebih cepat daripada pangkat mana pun. Di titik lain fungsinya positif.",
        "Periksa nilai di pusat, periksa bentuk turunannya, lalu tunjukkan nilainya di titik lain.",
        "Contoh: fungsi yang menyerupai e^{−1/x²} untuk x ≠ 0 dan bernilai 0 di x = 0 memiliki semua turunan nol di pusat. "
        "Latihan: jelaskan mengapa nilainya positif di x = 0,1.",
        "Pembahasan tidak menuntut perhitungan turunan orde tinggi fungsi itu; hasilnya dinyatakan sebagai sifat yang "
        "sudah dikenal.",
        "Subbab ini melanjutkan peringatan Bab 9 dan menjadi inti contoh tandingan.",
        "Menyimpulkan fungsi yang semua turunannya nol di pusat berarti fungsi nol di mana-mana.",
        S2,
    ),
    s(
        "Deret Taylor yang dihasilkan",
        "Pembaca mampu menuliskan deret Taylor fungsi tandingan dan membandingkannya dengan fungsi aslinya.",
        ["Semua koefisien nol", "Deret nol", "Fungsi tidak nol"],
        "Karena semua turunan di pusat bernilai nol, deret Taylor fungsi tandingan seluruhnya nol. Deret itu sama dengan "
        "fungsi hanya di pusat, bukan di sekitarnya.",
        "Tulis koefisiennya, susun deretnya, lalu bandingkan nilainya dengan fungsi di titik lain.",
        "Contoh: deretnya 0 + 0x + 0x² + ... yang bernilai nol di setiap x, sedangkan fungsinya positif di x = 0,1. "
        "Latihan: bandingkan keduanya di x = 0,5.",
        "Pembahasan tidak membahas kekonvergenan deret nol; deret nol konvergen ke nol di semua titik.",
        "Subbab ini melanjutkan Subbab A dan menjadi akibat langsung dari sifat turunannya.",
        "Menyimpulkan deretnya mewakili fungsi karena deretnya konvergen.",
        S1,
    ),
    s(
        "Mengapa ketunggalan koefisien tidak dilanggar",
        "Pembaca mampu menjelaskan bahwa contoh tandingan tidak bertentangan dengan ketunggalan koefisien.",
        ["Ketunggalan berlaku bila deret ada", "Syarat representasi", "Dua hal berbeda"],
        "Ketunggalan koefisien berlaku bila fungsi memang memiliki deret pangkat yang mewakilinya. Fungsi tandingan tidak "
        "memiliki representasi seperti itu di pusatnya, sehingga ketunggalan tidak berlaku di sana.",
        "Pisahkan pertanyaan keberadaan representasi dari pertanyaan ketunggalan koefisien, lalu simpulkan keduanya.",
        "Contoh: fungsi tandingan tidak memiliki deret pangkat yang mewakilinya di pusat, jadi ketunggalan tidak dibahas. "
        "Latihan: jelaskan bedanya dengan 1/(1 − x).",
        "Pembahasan tidak membahas bukti ketunggalan; bukti itu dirujuk pada Buku 31 Bab 9.",
        "Subbab ini melanjutkan Subbab B dan mencegah kesalahpahaman teoretis.",
        "Menganggap ketunggalan koefisien menjamin keberadaan representasi.",
        S3,
    ),
    s(
        "Istilah analitik dan batasnya",
        "Pembaca mampu menjelaskan bahwa fungsi tandingan tidak analitik di pusatnya.",
        ["Semua turunan ada", "Analitik menuntut lebih", "Kesimpulan istilah"],
        "Fungsi tandingan memiliki semua turunan di pusat, tetapi tidak analitik di sana karena deret Taylor-nya tidak "
        "mewakili fungsi pada lingkungan titik itu. Semua turunan ada tidak berarti analitik.",
        "Periksa keberadaan turunan, periksa representasi deretnya, lalu simpulkan sifat analitiknya.",
        "Contoh: fungsi tandingan memiliki turunan semua orde namun tidak analitik di pusat. Latihan: bandingkan dengan "
        "e^x yang analitik di semua titik.",
        "Pembahasan tidak masuk ke definisi analitik kompleks; istilah dipakai dalam arti real.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi penegasan istilah Bab 9.",
        "Menyamakan keberadaan semua turunan dengan sifat analitik.",
        S4,
    ),
    s(
        "Pelajaran untuk pemakaian aproksimasi",
        "Pembaca mampu menjelaskan akibat praktis contoh tandingan pada pemakaian aproksimasi Taylor.",
        ["Pemeriksaan sisa tetap perlu", "Fungsi elementer aman", "Kewaspadaan pada fungsi khusus"],
        "Contoh tandingan menunjukkan bahwa pemeriksaan sisa tidak boleh dilewati. Untuk fungsi elementer, sisa biasanya "
        "menuju nol, tetapi untuk fungsi yang didefinisikan khusus, hal itu harus diperiksa.",
        "Periksa jenis fungsinya, tentukan apakah sisa menuju nol, lalu gunakan aproksimasi hanya bila syaratnya jelas.",
        "Contoh: aproksimasi e^x aman karena sisanya menuju nol, sedangkan fungsi tandingan tidak. Latihan: jelaskan "
        "langkah pemeriksaan yang diperlukan pada fungsi baru.",
        "Pembahasan tidak menyusun daftar fungsi khusus; cukup satu contoh tandingan sebagai peringatan.",
        "Subbab ini menutup Bab 10 dan menyambung ke pemakaian deret untuk limit Bab 11.",
        "Memakai aproksimasi Taylor pada fungsi tanpa memeriksa syarat representasinya.",
        S2,
    ),
    s(
        "Fungsi tandingan yang bernilai nol di sekitar satu titik",
        "Pembaca mampu menjelaskan mengapa fungsi yang nol pada suatu selang tetap memiliki deret Taylor trivial.",
        ["Nilai nol pada selang", "Turunan semuanya nol", "Deret yang lenyap"],
        "Fungsi yang bernilai nol pada seluruh selang di sekitar satu titik memiliki semua turunan nol di titik itu, sehingga "
        "deret Taylor-nya lenyap. Deret itu benar di titik pusatnya, tetapi tidak mewakili fungsi di luar titik tersebut.",
        "Periksa nilai fungsi pada selang, periksa turunannya di titik pusat, lalu bandingkan deret dengan fungsi di titik "
        "lain.",
        "Contoh: fungsi yang bernilai nol untuk x ≤ 0 dan e^{−1/x²} untuk x > 0 memiliki seluruh turunan nol di titik asal. "
        "Latihan: jelaskan mengapa deretnya tidak mewakili fungsi di x = 0,1.",
        "Pembahasan tidak menurunkan bentuk fungsi secara penuh; sifat nolnya dipakai sebagai penjelas.",
        "Subbab ini melanjutkan Subbab A sampai D dan menjadi contoh kedua fungsi tandingan.",
        "Menyimpulkan deret Taylor selalu mewakili fungsi karena koefisiennya terdefinisi.",
        S2,
    ),
)
