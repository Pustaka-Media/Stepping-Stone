# -*- coding: utf-8 -*-
"""bab29_c24.py — Bab 24 Buku 29: Studi Kasus: Menganalisis dan Membuktikan Kekonvergenan Barisan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 soal analisis barisan gabungan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, himpunan soal pembuktian kekonvergenan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 soal terapan barisan."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Sequences*, soal pembuktian bertingkat."

BAB = bab(
    "Studi Kasus: Menganalisis dan Membuktikan Kekonvergenan Barisan",
    "Bab ini menutup Buku 29 dengan lima kasus yang masing-masing menuntut penggabungan beberapa alat: pengenalan "
    "bentuk, dugaan nilai, bukti, dan penafsiran hasil.",
    "Setiap kasus disajikan sebagai masalah lengkap dengan pertanyaan bertingkat. Penyelesaian tidak diberikan utuh; "
    "yang disediakan adalah langkah kerja dan pemeriksaan.",
    s(
        "Kasus nisbah polinomial berderajat sama",
        "Pembaca mampu menganalisis barisan rasional lengkap dengan dugaan, bukti, dan periksa numerik.",
        ["Dugaan dari koefisien terdepan", "Bukti dengan pembagian pangkat", "Pemeriksaan tabel"],
        "Pada barisan rasional berderajat sama, limitnya adalah nisbah koefisien terdepan. Bukti singkatnya memakai "
        "pembagian pangkat tertinggi, dan hasilnya diperiksa dengan tabel.",
        "Tebak dari koefisien, bagi pangkat tertinggi, hitung limit tiap suku, lalu periksa dengan tabel pada dua indeks.",
        "Contoh: (6n² − 5n + 2)/(3n² + n − 7) → 2; pada n = 10 nilainya 1,77 dan pada n = 100 nilainya 1,977. Latihan: "
        "kerjakan hal yang sama untuk (4n² + n)/(2n² − 3n).",
        "Pembahasan tidak memakai L'Hôpital karena pembagian pangkat sudah cukup dan lebih ringkas.",
        "Subbab ini menggabungkan Bab 6, Bab 8, dan Bab 18 dalam satu kasus.",
        "Menebak limit dari nilai tabel yang belum stabil sehingga dugaan awalnya keliru.",
        S1,
    ),
    s(
        "Kasus selisih akar berderajat dua",
        "Pembaca mampu menyelesaikan barisan selisih akar dengan rasionalisasi dan memeriksa hasilnya secara numerik.",
        ["Bentuk sekawan", "Penyederhanaan penyebut", "Nilai limit pecahan"],
        "Selisih akar berderajat dua diselesaikan dengan mengalikan bentuk sekawan, sehingga penyebutnya memuat jumlah "
        "akar yang tumbuh seperti n. Limitnya adalah nisbah koefisien yang tersisa.",
        "Kalikan bentuk sekawan, sederhanakan, bagi pangkat tertinggi, lalu hitung limit serta periksa dengan tabel.",
        "Contoh: √(n² + 5n) − n = 5n/(√(n² + 5n) + n) → 5/2 = 2,5. Latihan: hitung limit √(9n² + 4n) − 3n.",
        "Pembahasan tidak memakai ekspansi binomial untuk akar; pendekatan itu masuk Buku 32 Bab 5.",
        "Subbab ini menggabungkan Bab 5 Subbab C dan Bab 14 Subbab C.",
        "Menghapus akar dengan menjumlahkan sehingga bentuk sekawannya tidak terbentuk.",
        S2,
    ),
    s(
        "Kasus barisan rekursif dengan titik tetap",
        "Pembaca mampu menganalisis barisan rekursif dari syarat awal sampai nilai limitnya.",
        ["Pemeriksaan kemonotonan", "Jaminan keberadaan", "Penyelesaian titik tetap"],
        "Analisis barisan rekursif berjalan berurutan: tentukan arah barisan, tunjukkan keterbatasannya, jamin "
        "keberadaan limit, lalu selesaikan titik tetapnya dan pilih akar yang sah.",
        "Hitung beberapa suku, tentukan arahnya, tunjukkan batas, sebut teorema, lalu selesaikan L = f(L).",
        "Contoh: a_1 = 3 dan a_{n+1} = (a_n + 6)/2 memberi 3; 4,5; 5,25; 5,625 sehingga menuju 6 karena L = (L + 6)/2. "
        "Latihan: selesaikan b_1 = 1 dan b_{n+1} = (b_n + 8)/3.",
        "Pembahasan tidak menuntut bukti kemonotonan formal; cukup ditunjukkan arahnya lewat beberapa langkah pertama.",
        "Subbab ini menggabungkan Bab 4, Bab 9, dan Bab 15.",
        "Menentukan nilai limit tanpa lebih dahulu menjamin bahwa limitnya ada.",
        S4,
    ),
    s(
        "Kasus bentuk satu pangkat tak hingga",
        "Pembaca mampu menganalisis barisan berpangkatan dengan logaritma dan menafsirkan hasilnya.",
        ["Pengenalan bentuk 1^∞", "Logaritma suku umum", "Hasil berbentuk e^L"],
        "Barisan (1 + k/n)^{cn} berbentuk 1^∞ dan diselesaikan lewat logaritma, sehingga hasilnya e^{kc}. Analisis "
        "lengkapnya memuat pemeriksaan bentuk, perhitungan limit logaritma, dan pengembalian lewat eksponen.",
        "Sebut bentuknya, ambil logaritma, sederhanakan, hitung limitnya, lalu kembalikan hasilnya lewat eksponen.",
        "Contoh: (1 + 2/n)^{3n} → e⁶ ≈ 403,4; pada n = 1000 nilainya 402,6. Latihan: tentukan limit "
        "(1 + 1/(2n))^{4n}.",
        "Pembahasan tidak membahas bentuk 0⁰ dan ∞⁰ secara terpisah; keduanya diselesaikan lewat logaritma yang sama.",
        "Subbab ini menggabungkan Bab 4 Subbab E, Bab 10 Subbab C, dan Bab 14 Subbab D.",
        "Melupakan pengembalian lewat eksponen sehingga nilai limitnya ditulis sebagai pangkat logaritma.",
        S3,
    ),
    s(
        "Kasus penolakan kekonvergenan",
        "Pembaca mampu menolak kekonvergenan dengan bukti yang paling ringkas dan sahih.",
        ["Pemisahan sub-barisan", "Ketakterbatasan", "Pemilihan bukti terpendek"],
        "Penolakan kekonvergenan paling ringkas dilakukan dengan dua sub-barisan berbeda limit atau dengan menunjukkan "
        "suku yang melewati setiap batas. Pemilihan cara bergantung pada bentuk barisan.",
        "Periksa bentuknya, pilih cara penolakan, susun dua sub-barisan atau tunjukkan ketakterbatasan, lalu simpulkan.",
        "Contoh: barisan (−1)^n (2 + 1/n) ditolak lewat sub-barisan yang menuju 2 dan −2. Latihan: tolak kekonvergenan "
        "barisan (−1)^n n/(n + 1).",
        "Pembahasan tidak memakai ciri Cauchy untuk penolakan; alat itu hanya diperkenalkan pada Bab 12.",
        "Subbab ini menggabungkan Bab 2 Subbab D dan Bab 12 Subbab B.",
        "Menyimpulkan divergensi dari satu sub-barisan tanpa menunjukkan sub-barisan pembandingnya.",
        S1,
    ),
    s(
        "Kasus pertumbuhan bercampur",
        "Pembaca mampu menganalisis barisan yang memuat pangkat dan eksponen sekaligus, beserta alasannya.",
        ["Tangga pertumbuhan", "Uji rasio", "Penafsiran hasil"],
        "Pada barisan bercampur, pemenang pertumbuhan menentukan limitnya. Uji rasio dipakai untuk memastikan arahnya, "
        "dan hasilnya ditafsirkan sebagai dominasi salah satu jenis pertumbuhan.",
        "Kenali jenis yang muncul, bandingkan menurut tangga, bila perlu hitung rasio, lalu simpulkan arahnya beserta alasannya.",
        "Contoh: n⁴/2^n → 0 dengan n = 10 memberi 9,77 dan n = 20 memberi 0,0095. Latihan: tentukan arah "
        "(1,2)^n/n³ dan jelaskan alasannya.",
        "Pembahasan tidak memakai aproksimasi Stirling; tangga pertumbuhan sudah cukup.",
        "Subbab ini menggabungkan Bab 7 Subbab C dan Bab 8 Subbab A sampai D.",
        "Menentukan arah dari satu nilai besar pada n kecil tanpa memeriksa rasio pertumbuhannya.",
        S2,
    ),
    s(
        "Menyusun laporan analisis barisan",
        "Pembaca mampu menuliskan hasil analisis satu barisan dalam bentuk laporan singkat yang dapat diperiksa.",
        ["Struktur laporan", "Alasan tiap langkah", "Kesimpulan dan batasnya"],
        "Laporan analisis memuat bentuk barisan, dugaan, alat yang dipakai beserta syaratnya, hasil, dan pemeriksaan. "
        "Struktur ini membuat kesalahan mudah ditemukan.",
        "Tulis bentuk barisan, dugaan, alat dan syaratnya, hasil, pemeriksaan numerik, lalu kesimpulan yang sesuai.",
        "Contoh: laporan untuk (3n + 1)/(n + 2) memuat dugaan 3, bukti dengan pembagian, tabel pada n = 100, dan "
        "kesimpulan limit 3. Latihan: susun laporan untuk barisan pilihan sendiri.",
        "Pembahasan tidak mengatur format baku; urutan isi yang menjadi acuan.",
        "Subbab ini menutup Bab 24 dan merangkum seluruh Buku 29.",
        "Menuliskan hasil tanpa menyebut alat dan syarat sehingga laporan tidak dapat diperiksa ulang.",
        S3,
    ),
)
