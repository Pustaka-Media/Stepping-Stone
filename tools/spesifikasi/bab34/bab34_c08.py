# -*- coding: utf-8 -*-
"""bab34_c08.py — Bab 8 Buku 34: Ekstensi Ganjil dan Genap (Deret Setengah Periode)."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 deret setengah periode untuk fungsi pada 0 sampai π."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, ekstensi ganjil dan genap pada deret setengah periode."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 integral pada setengah selang."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh deret kosinus setengah periode untuk fungsi linear."

BAB = bab(
    "Ekstensi Ganjil dan Genap (Deret Setengah Periode)",
    "Bab ini menunjukkan cara menguraikan fungsi yang hanya ditentukan pada setengah selang dengan memperpanjangnya secara "
    "ganjil atau genap, sehingga diperoleh deret sinus saja atau kosinus saja.",
    "Fungsi dianggap ditentukan pada selang 0 sampai L. Pemilihan jenis ekstensi menentukan bentuk deret, dan pilihan itu "
    "bukan hasil perhitungan melainkan keputusan pemodelan.",
    s(
        "Mengapa ekstensi diperlukan",
        "Pembaca mampu menjelaskan alasan ekstensi setengah periode.",
        ["Fungsi pada setengah selang", "Kebutuhan periode penuh", "Kebebasan memilih"],
        "Deret Fourier menuntut fungsi terdefinisi pada satu periode penuh. Bila fungsi hanya diketahui pada setengah selang, "
        "nilainya di setengah lainnya ditentukan sendiri melalui ekstensi.",
        "Periksa selang tempat fungsi ditentukan, tentukan jenis ekstensi, lalu susun fungsi pada periode penuh.",
        "Contoh: fungsi x pada 0 sampai π dapat diperpanjang secara genap menjadi |x| pada −π sampai π. Latihan: perpanjang "
        "fungsi yang sama secara ganjil.",
        "Pembahasan tidak menjamin ekstensi yang dipilih sesuai dengan gejala fisis; pilihan diserahkan pada pemodel.",
        "Subbab ini melanjutkan deret ganjil dan genap Bab 5 dan menjadi dasar ekstensi.",
        "Memakai deret periode penuh pada data setengah selang lalu mengisi kekosongan dengan tebakan sembarang.",
        S2,
    ),
    s(
        "Ekstensi genap dan deret kosinus",
        "Pembaca mampu menyusun deret kosinus setengah periode.",
        ["Perpanjangan genap", "Koefisien kosinus", "Faktor dua"],
        "Ekstensi genap membuat fungsi menjadi genap sehingga deretnya hanya memuat kosinus. Karena fungsi asli hanya "
        "didefinisikan pada setengah selang, integral koefisiennya dihitung dari 0 sampai L lalu digandakan.",
        "Perpanjang secara genap, hitung suku tetap dan koefisien kosinus dari 0 sampai L, gandakan, lalu tulis deretnya.",
        "Contoh: fungsi x pada 0 sampai π diperpanjang genap menghasilkan deret kosinus dengan suku tetap π/2. Latihan: "
        "hitung koefisien kosinus pertamanya.",
        "Pembahasan tidak membahas ekstensi genap pada selang tidak simetris; selang 0 sampai L dianggap baku.",
        "Subbab ini melanjutkan Subbab A dan menjadi salah satu pilihan ekstensi.",
        "Lupa menggandakan integral sehingga seluruh koefisien menjadi separuh nilai yang benar.",
        S1,
    ),
    s(
        "Ekstensi ganjil dan deret sinus",
        "Pembaca mampu menyusun deret sinus setengah periode.",
        ["Perpanjangan ganjil", "Koefisien sinus", "Nilai nol di titik asal"],
        "Ekstensi ganjil membuat fungsi menjadi ganjil sehingga deretnya hanya memuat sinus. Deret itu selalu bernilai nol di "
        "titik asal dan di titik nol periode, berbeda dari nilai fungsi aslinya bila fungsi tidak nol di sana.",
        "Perpanjang secara ganjil, hitung koefisien sinus dari 0 sampai L, gandakan, lalu tulis deretnya.",
        "Contoh: fungsi 1 pada 0 sampai π diperpanjang ganjil menghasilkan deret sinus dengan koefisien 4/(nπ) untuk n ganjil. "
        "Latihan: hitung koefisien sinus kedua.",
        "Pembahasan tidak membahas ketidaksesuaian nilai di titik ujung; hal itu diperlakukan sebagai loncatan.",
        "Subbab ini melanjutkan Subbab B dan menjadi pilihan ekstensi kedua.",
        "Mengharapkan deret sinus bernilai 1 di titik asal, padahal deretnya selalu nol di sana.",
        S3,
    ),
    s(
        "Memilih jenis ekstensi sesuai keperluan",
        "Pembaca mampu memilih jenis ekstensi berdasarkan perilaku yang diinginkan di titik ujung.",
        ["Perilaku di titik nol", "Perilaku di titik L", "Kemulusan hasil"],
        "Ekstensi genap memberi deret yang menerus di titik nol dengan turunan nol, sedangkan ekstensi ganjil memberi deret "
        "yang bernilai nol di titik nol. Pilihan ditentukan oleh perilaku yang diharapkan di titik ujung.",
        "Tentukan nilai yang diharapkan di titik ujung, pilih ekstensi yang sesuai, lalu periksa kemulusan deret yang "
        "dihasilkan.",
        "Contoh: fungsi yang harus bernilai nol di titik asal lebih baik diperpanjang ganjil. Latihan: tentukan pilihan untuk "
        "fungsi yang harus mendatar di titik asal.",
        "Pembahasan tidak membahas ekstensi campuran; hanya dua jenis ekstensi yang dibahas.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi patokan pemilihan.",
        "Memilih ekstensi hanya karena perhitungannya lebih mudah tanpa memeriksa perilaku di titik ujung.",
        S4,
    ),
    s(
        "Perbandingan hasil kedua ekstensi",
        "Pembaca mampu membandingkan deret dari kedua ekstensi pada selang asalnya.",
        ["Kesamaan di dalam selang", "Perbedaan di luar selang", "Jumlah suku yang diperlukan"],
        "Kedua ekstensi memberi nilai yang sama di dalam selang asal, tetapi berbeda di luarnya. Jumlah suku yang diperlukan "
        "juga berbeda karena kemulusan deretnya berbeda di titik ujung.",
        "Hitung kedua deret pada beberapa titik di dalam selang, bandingkan, lalu periksa perilakunya di luar selang.",
        "Contoh: pada selang 0 sampai π keduanya mendekati x, tetapi di luar selang yang satu menerus dan yang lain meloncat. "
        "Latihan: bandingkan jumlah suku untuk mencapai ketelitian 0,01.",
        "Pembahasan tidak membahas kecepatan konvergensi secara formal; perbandingan jumlah suku dipakai sebagai gambaran.",
        "Subbab ini melanjutkan Subbab D dan menyambung ke pergeseran sumbu Bab 9.",
        "Memakai deret di luar selang asal lalu mengira nilainya tetap benar.",
        S2,
    ),
    s(
        "Menerapkan ekstensi pada data pengukuran",
        "Pembaca mampu menerapkan ekstensi setengah periode pada data yang hanya tersedia pada setengah selang.",
        ["Data setengah selang", "Pilihan ekstensi", "Tafsiran hasil"],
        "Data yang hanya tersedia pada setengah selang dapat diuraikan dengan deret setengah periode. Pilihan ekstensi "
        "menentukan tafsiran hasil di luar selang data.",
        "Susun data, pilih ekstensi yang sesuai dengan gejala, hitung koefisiennya, lalu tafsirkan hasilnya.",
        "Contoh: data suhu harian pada siang hari dapat diperpanjang genap untuk memperoleh deret kosinus. Latihan: tentukan "
        "ekstensi untuk data yang harus bernilai nol di awal pengamatan.",
        "Pembahasan tidak membahas data berderau; data dianggap cukup teratur.",
        "Subbab ini menutup Bab 8 setelah perbandingan kedua ekstensi.",
        "Memilih ekstensi tanpa mempertimbangkan tafsiran fisis di luar selang data.",
        S1,
    ),
)
