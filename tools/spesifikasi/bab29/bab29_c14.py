# -*- coding: utf-8 -*-
"""bab29_c14.py — Bab 14 Buku 29: Bentuk Tak Tentu pada Limit Barisan dan Pembanding."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 bentuk tak tentu pada barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, contoh bentuk ∞/∞ dan 1^∞ pada barisan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penyelesaian bentuk tak tentu lewat fungsi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh (1 + 1/n)^n dan n^{1/n}."

BAB = bab(
    "Bentuk Tak Tentu pada Limit Barisan dan Pembanding",
    "Bab ini mengelompokkan bentuk tak tentu yang muncul pada barisan, menyediakan langkah penyelesaian tiap bentuk, "
    "dan menegaskan bahwa hasilnya tidak boleh ditebak dari bentuk luarnya.",
    "Setiap bentuk diselesaikan dengan menulis ulang suku umum, bukan dengan menghafal hasil akhir. Aturan yang dipakai "
    "adalah aritmetika limit, apitan, dan jembatan limit fungsi.",
    s(
        "Daftar bentuk tak tentu yang muncul",
        "Pembaca mampu mengenali bentuk tak tentu pada barisan dan menyebutkan penyebabnya.",
        ["Bentuk ∞/∞", "Bentuk ∞ − ∞", "Bentuk 1^∞ dan 0·∞"],
        "Bentuk tak tentu muncul bila aturan aritmetika limit tidak langsung berlaku karena bagian-bagiannya tidak "
        "memiliki limit berhingga. Bentuknya harus ditulis ulang sebelum dihitung.",
        "Hitung limit tiap bagian, kenali bentuk yang muncul, catat bentuknya, lalu pilih cara penulisan ulang yang sesuai.",
        "Contoh: (n + 1)/(n²) bukan bentuk tak tentu karena penyebutnya jelas lebih cepat menuju tak hingga. Latihan: "
        "kenali bentuk limit n(√(n+1) − √n).",
        "Pembahasan hanya memuat bentuk yang muncul pada barisan, bukan seluruh bentuk pada limit fungsi umum.",
        "Subbab ini melanjutkan peringatan Bab 6 Subbab E dan menjadi peta bagi Subbab B sampai E.",
        "Menyebut setiap bentuk yang memuat tak hingga sebagai bentuk tak tentu padahal banyak yang dapat langsung dihitung.",
        S1,
    ),
    s(
        "Bentuk ∞ dibagi ∞ dan 0 dibagi 0",
        "Pembaca mampu menyelesaikan bentuk ∞/∞ dan 0/0 dengan pembagian pangkat tertinggi atau L'Hôpital.",
        ["Bagi pangkat tertinggi", "L'Hôpital lewat fungsi", "Pemeriksaan hasil"],
        "Bentuk ∞/∞ pada barisan rasional diselesaikan dengan membagi pangkat tertinggi. Untuk bentuk yang memuat "
        "logaritma atau eksponen, L'Hôpital lewat jembatan fungsi lebih tepat.",
        "Ubah ke fungsi bila perlu, pilih pembagian atau L'Hôpital, hitung limitnya, lalu periksa apakah hasilnya masuk akal.",
        "Contoh: (ln n)/n → 0 lewat L'Hôpital dan (3n² + n)/(n² − 4) → 3 lewat pembagian. Latihan: tentukan limit "
        "(n − √n)/(2n + 1).",
        "Pembahasan tidak memakai L'Hôpital pada bentuk yang bukan 0/0 atau ∞/∞; syarat itu wajib diperiksa.",
        "Subbab ini melanjutkan Subbab A dan memakai jembatan limit fungsi Bab 10.",
        "Membagi pangkat tertinggi pada bentuk yang memuat faktorial sehingga hasilnya tidak sah.",
        S2,
    ),
    s(
        "Bentuk ∞ dikurangi ∞",
        "Pembaca mampu menulis ulang bentuk ∞ − ∞ menjadi bentuk pecahan yang dapat dihitung.",
        ["Rasionalisasi selisih akar", "Penyamaan penyebut", "Faktorisasi selisih pangkat"],
        "Bentuk ∞ − ∞ diselesaikan dengan menyatukan kedua bagian menjadi satu pecahan. Untuk selisih akar dipakai "
        "bentuk sekawan, untuk selisih pecahan dipakai penyamaan penyebut.",
        "Tulis ulang sebagai satu pecahan, sederhanakan, lalu hitung limitnya dengan aturan biasa.",
        "Contoh: √(n² + n) − n = n/(√(n² + n) + n) → 1/2. Latihan: tentukan limit √(4n² + 3n) − 2n.",
        "Pembahasan tidak memakai ekspansi deret untuk aproksimasi akar; cara itu masuk Buku 32 Bab 5.",
        "Subbab ini melanjutkan Subbab A dan melengkapi bentuk tak tentu dari selisih akar pada Bab 5 Subbab C.",
        "Menghitung selisih dua bentuk tak hingga sebagai nol karena keduanya sama-sama tak hingga.",
        S1,
    ),
    s(
        "Bentuk satu pangkat tak hingga",
        "Pembaca mampu menyelesaikan bentuk 1^∞ dengan logaritma dan mengenali hasil bakunya.",
        ["Ambil logaritma", "Limit logaritma berhingga", "Hasil e^L"],
        "Bentuk 1^∞ muncul pada barisan seperti (1 + k/n)^n. Penyelesaiannya lewat logaritma: limit logaritmanya "
        "berhingga, lalu hasil akhirnya adalah eksponensial dari nilai itu.",
        "Ambil logaritma suku umum, sederhanakan menjadi bentuk 0/0, hitung limitnya, lalu kembalikan lewat eksponen.",
        "Contoh: (1 + 3/n)^n → e³ ≈ 20,09 dan (1 − 2/n)^n → e^(−2) ≈ 0,135. Latihan: tentukan limit (1 + 1/(2n))^{n}.",
        "Pembahasan tidak membedakan bentuk 1^∞ dari bentuk 0^0 secara rinci; keduanya diselesaikan lewat logaritma.",
        "Subbab ini melanjutkan Subbab A dan memakai barisan e pada Bab 4 Subbab E.",
        "Menyimpulkan limit 1 karena pangkalnya menuju 1 tanpa memperhatikan pangkatnya.",
        S4,
    ),
    s(
        "Bentuk nol kali tak hingga",
        "Pembaca mampu mengubah bentuk 0·∞ menjadi bentuk pecahan sebelum dihitung.",
        ["Pindahkan satu faktor ke penyebut", "Pemilihan arah pemindahan", "Pemeriksaan bentuk hasil"],
        "Bentuk 0·∞ diubah menjadi 0/0 atau ∞/∞ dengan memindahkan salah satu faktor ke penyebut. Pemilihan arah "
        "didasarkan pada bentuk mana yang lebih mudah diturunkan.",
        "Tulis hasil kali sebagai pecahan, periksa bentuk barunya, hitung dengan L'Hôpital atau pembagian, lalu simpulkan.",
        "Contoh: (ln n)/n = (1/n)·ln n dibaca sebagai 0·∞ tetapi ditulis sebagai ln n / n sehingga limitnya 0. Latihan: "
        "tentukan limit n · sin(1/n).",
        "Pembahasan tidak memakai deret untuk sin(1/n); pendekatan itu baru dipakai pada Buku 32 Bab 11.",
        "Subbab ini melanjutkan Subbab A dan menyambung ke pemilihan alat pada Subbab F.",
        "Memindahkan faktor ke penyebut tanpa memeriksa bentuk baru yang muncul.",
        S3,
    ),
    s(
        "Memilih cara penyelesaian yang tepat",
        "Pembaca mampu memilih langkah pembuka yang paling ringkas untuk setiap bentuk tak tentu.",
        ["Kenali bentuk lebih dahulu", "Pilih penulisan ulang", "Hindari langkah berlebih"],
        "Keberhasilan penyelesaian bentuk tak tentu bergantung pada pengenalan bentuk dan pemilihan penulisan ulang. "
        "Langkah yang salah membuka bentuk tak tentu baru yang lebih rumit.",
        "Kenali bentuknya, pilih penulisan ulang yang menghasilkan pecahan sederhana, jalankan, lalu periksa apakah "
        "bentuk tak tentunya hilang.",
        "Contoh: untuk √(n² + 3n) − n dipilih bentuk sekawan, bukan L'Hôpital. Latihan: pilih langkah pembuka untuk "
        "n²(1 − cos(1/n)).",
        "Pembahasan tidak menuntut jalur tercepat; yang dinilai kesahihan dan kejelasan alasannya.",
        "Subbab ini menutup Bab 14 dan menjadi bekal latihan bukti pada Bab 15 serta kesalahan umum pada Bab 17.",
        "Menerapkan L'Hôpital berulang pada bentuk yang sebenarnya dapat diselesaikan dengan satu penyederhanaan.",
        S2,
    ),
)
