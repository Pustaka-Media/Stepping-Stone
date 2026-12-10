# -*- coding: utf-8 -*-
"""bab33_c04.py — Bab 4 Buku 33: Metode Titik Tetap dan Kajiannya secara Numerik."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 iterasi titik tetap sebagai pengantar metode akar."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 catatan iterasi berulang."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, contoh iterasi x = g(x) dan konvergensinya."
S4 = "Paul's Online Math Notes, *Calculus I — Newton's Method*, perbandingan dengan iterasi titik tetap."

BAB = bab(
    "Metode Titik Tetap dan Kajiannya secara Numerik",
    "Bab ini membahas iterasi berbentuk x_{n+1} = g(x_n) sebagai cara paling sederhana memperoleh hampiran, sekaligus "
    "menunjukkan mengapa tidak semua penulisan ulang persamaan berhasil.",
    "Syarat konvergensi diperiksa secara numerik lewat pengamatan selisih, bukan lewat pembuktian teoretis. Landasan "
    "formalnya berada di luar cakupan buku ini.",
    s(
        "Menulis ulang persamaan menjadi x = g(x)",
        "Pembaca mampu mengubah persamaan menjadi bentuk titik tetap yang dapat diiterasi.",
        ["Pemindahan suku", "Pemilihan bentuk g(x)", "Kesetaraan akar"],
        "Persamaan f(x) = 0 dapat ditulis ulang menjadi x = g(x) dengan berbagai cara. Setiap penulisan ulang memberi "
        "iterasi berbeda, dan akar persamaan asli tetap menjadi titik tetap g.",
        "Pisahkan satu suku x, susun g(x), lalu periksa bahwa akar persamaan asli memenuhi x = g(x).",
        "Contoh: x² − 2 = 0 dapat ditulis x = (x + 2/x)/2 atau x = 2/x. Latihan: tulis dua bentuk titik tetap untuk "
        "x² − 3 = 0.",
        "Pembahasan tidak membahas semua kemungkinan penulisan ulang; dua bentuk pembanding dianggap cukup.",
        "Subbab ini melanjutkan metode akar Bab 3 dan menjadi dasar Subbab B.",
        "Menuliskan g(x) yang akarnya tidak sama dengan akar persamaan asli.",
        S2,
    ),
    s(
        "Iterasi dan pemeriksaan selisih",
        "Pembaca mampu menjalankan iterasi titik tetap dan memeriksa penyusutan selisihnya.",
        ["Tebakan awal", "Penerapan g berulang", "Selisih antar tebakan"],
        "Iterasi dijalankan dengan menerapkan g berulang kali dari satu tebakan awal. Bila selisih antar tebakan menyusut "
        "menuju nol, iterasinya menuju titik tetap.",
        "Tentukan tebakan, hitung g(x) berulang, catat selisihnya, lalu hentikan ketika selisih di bawah toleransi.",
        "Contoh: untuk g(x) = (x + 2/x)/2 dari 1 diperoleh 1,5; 1,4167; 1,41422 dengan selisih menyusut. Latihan: "
        "jalankan tiga langkah untuk g(x) = 2/x.",
        "Pembahasan tidak menuntut pembuktian konvergensi; pengamatan selisih dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan menjadi inti kajian numerik bab ini.",
        "Menghentikan iterasi setelah jumlah langkah tertentu tanpa memeriksa selisihnya.",
        S3,
    ),
    s(
        "Mengapa satu bentuk berhasil dan yang lain gagal",
        "Pembaca mampu menjelaskan perbedaan keberhasilan dua bentuk titik tetap lewat kemiringan g.",
        ["Kemiringan g di dekat akar", "Penyusutan atau pembesaran selisih", "Contoh dua bentuk"],
        "Iterasi berhasil bila kemiringan g di dekat akar lebih kecil dari satu dalam nilai mutlak, sehingga selisih "
        "menyusut. Bila kemiringannya lebih besar dari satu, selisih justru membesar.",
        "Hitung turunan g di dekat akar, periksa nilai mutlaknya, lalu simpulkan apakah iterasinya akan menyusut.",
        "Contoh: g(x) = (x + 2/x)/2 memiliki kemiringan 0 di √2 sehingga cepat konvergen, sedangkan g(x) = 2/x memiliki "
        "kemiringan −1 sehingga berayun. Latihan: periksa kemiringan bentuk ketiga.",
        "Pembahasan tidak membuktikan syarat kemiringan; syarat dipakai sebagai penjelas gejala yang diamati.",
        "Subbab ini melanjutkan Subbab B dan menjadi penjelasan utama perbedaan hasil.",
        "Menyimpulkan keberhasilan dari dua langkah awal yang kebetulan menyusut.",
        S1,
    ),
    s(
        "Menafsirkan hasil iterasi yang berayun",
        "Pembaca mampu mengenali gejala berayun dan menentukan langkah perbaikan.",
        ["Dua nilai bergantian", "Kemiringan mendekati satu negatif", "Pilihan bentuk lain"],
        "Iterasi berayun bila tebakan bergantian di sekitar akar tanpa menyempit. Gejala ini menandakan kemiringan g "
        "mendekati −1, dan perbaikannya adalah memilih bentuk titik tetap lain.",
        "Amati dua tebakan berurutan, periksa apakah selisihnya tidak menyusut, lalu ganti bentuk g(x).",
        "Contoh: g(x) = 2/x dari 1 memberi 2; 1; 2; 1 sehingga tidak konvergen. Latihan: ganti bentuk agar iterasinya "
        "menyusut.",
        "Pembahasan tidak membahas teknik peredaman; penggantian bentuk dianggap cukup.",
        "Subbab ini melanjutkan Subbab C dan menjadi peringatan praktis bab ini.",
        "Menganggap ayunan sebagai konvergensi karena nilainya tetap dekat akar.",
        S4,
    ),
    s(
        "Membandingkan titik tetap dengan Newton",
        "Pembaca mampu menjelaskan hubungan antara iterasi titik tetap dan metode Newton.",
        ["Newton sebagai bentuk khusus", "Kemiringan nol", "Pilihan praktis"],
        "Metode Newton dapat dipandang sebagai iterasi titik tetap dengan g(x) = x − f(x)/f'(x). Bentuk ini memiliki "
        "kemiringan nol di akar sederhana, sehingga konvergensinya cepat.",
        "Susun g dari rumus Newton, hitung kemiringannya di akar, lalu bandingkan dengan bentuk titik tetap sederhana.",
        "Contoh: untuk x² − 2, bentuk Newton memberi kemiringan 0 di √2. Latihan: periksa kemiringan bentuk Newton untuk "
        "x² − 3.",
        "Pembahasan tidak menuntut penurunan syarat kemiringan; perbandingan dilakukan lewat contoh.",
        "Subbab ini menutup Bab 4 dan menyambung ke perbandingan metode Bab 5.",
        "Menganggap semua iterasi titik tetap sama cepatnya dengan Newton.",
        S2,
    ),
)
